"""Amendment A3 (POST-OUTCOME, referee round 1 requests). Writes results/a3_checks.json.
- S-truncation: primary with 2013 dropped (1,406 vessel events of 2013 were still open in the extract).
- S-position: primary with events whose MISLE waterway name contradicts the position removed (non-Atlantic seas;
  harbour/river/bay-type names more than 50 km from land).
- A2 influence: band heterogeneity, A2 without box B037 (New York Harbor), A2 restricted to bands >= 150 km.
- Triangle descriptives: event types, flags, port-kept counts, total-loss rows."""
import json, re, numpy as np, pandas as pd, geopandas as gpd
from shapely.ops import unary_union
from shapely.geometry import box
import shapely, statsmodels.api as sm
from scipy import stats
from pathlib import Path
import sys
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R/"src"))
from analyze import events, expo, unit_table, fit_models, verdict, clean, nb_fit
from build import LAEA, lproj

COLS = ("activity_id case_id timeline_dt fk_d_vessel vessel_id vin vessel_name vessel_service vessel_class vessel_type "
        "vessel_subtype flag_desc role waterway event_type event_class event_subclass damage_status lat lon").split()
NONATL = re.compile(r"ARABIAN|PACIFIC|INDIAN OCEAN|PERSIAN|MEDITERR|RED SEA|BERING|ALASKA|PUGET|CHINA SEA|JAPAN|SEA OF", re.I)
INSHORE = re.compile(r"HARBOR|HARBOUR|RIVER|\bBAY\b|KILL|CHANNEL|ANCHORAGE|CANAL|INLET|SOUND|\bPORT\b|BAYOU|CREEK|LAKE", re.I)

def raw():
    d = pd.read_csv(R/"data_raw/misle/MisleVslEvents.txt", sep="\t", header=None, names=COLS, dtype=str, encoding="latin1", quoting=3)
    d["activity_id"] = d.activity_id.astype(int)
    return d

def locating(d):
    """v2 (referee R2): the whole locating row per activity, selected as in build.load_events (casualty role, not
    environmental damage, valid western position, earliest time, file order for ties), without column-wise first()."""
    q = d.assign(row=np.arange(len(d)), latn=pd.to_numeric(d.lat, errors="coerce"), lonn=pd.to_numeric(d.lon, errors="coerce"),
                 dtp=pd.to_datetime(d.timeline_dt.str[:19], errors="coerce"))
    q = q[(q.role == "Involved in a Marine Casualty") & (q.event_type != "Damage to the Environment") & q.latn.notna() & q.lonn.notna()
          & (q.latn != 0) & (q.lonn != 0) & (q.lonn < 0)]
    return q.sort_values(["activity_id", "dtp", "row"], na_position="last").drop_duplicates("activity_id").set_index("activity_id")

US = ["UNITED STATES", "UNITED STATES OF AMERICA"]

def main():
    out = {}
    x = expo()
    # S-truncation
    e = events(y1=2012)
    d, _ = unit_table(e, x, "ports_removed"); o, _ = fit_models(d); o["verdict"] = verdict(o["M1"]["RR"], *o["conservative_CI95"])
    o["note"] = "outcome-only: 2013 events dropped, exposure still the 2002-13 mean index (v1 check)"
    out["S_truncation_2002_2012"] = o
    # v2: exposure aligned too (mean of 2003,2003,2004..2012; 2013 layer dropped)
    x2 = x.copy(); x2["ship_0212"] = (2 * x2.ship_2003 + sum(x2[f"ship_{y}"] for y in range(2004, 2013))) / 11
    d, _ = unit_table(e, x2, "ports_removed", expcol="ship_0212"); o, _ = fit_models(d); o["verdict"] = verdict(o["M1"]["RR"], *o["conservative_CI95"])
    o["exp_T_mean_index"] = float(x2[(x2.variant == "ports_removed") & (x2.region == "TRI")].ship_0212.iloc[0])
    o["exp_boxes_mean_index"] = float(x2[(x2.variant == "ports_removed") & (x2.region != "TRI")].ship_0212.sum())
    out["S_truncation_2002_2012_aligned"] = o
    # S-position
    d0 = raw()
    first = locating(d0)
    e = events()
    chk = e.set_index("activity_id")
    out["locating_row_check"] = dict(n_events=int(len(chk)), missing=int((~chk.index.isin(first.index)).sum()),
        service_differs=int((first.reindex(chk.index).vessel_service.fillna("") != chk.vessel_service.fillna("")).sum()),
        position_differs=int((np.abs(first.reindex(chk.index).latn.values - chk.lat.values) > 1e-9).sum()))
    e["waterway"] = e.activity_id.map(first.waterway).fillna("")
    land = gpd.read_file(R/"data_raw/ne/ne_10m_land.shp").to_crs(LAEA)
    land_u = unary_union(land.clip(box(*lproj(-100, 5), *lproj(-50, 50)).buffer(5e5)).geometry.values)
    shapely.prepare(land_u)
    sel = e.reg_ports_removed.notna()
    xs, ys = lproj(e.loc[sel, "lon"].values, e.loc[sel, "lat"].values)
    dist = np.full(len(e), np.nan)
    dist[np.nonzero(sel.values)[0]] = shapely.distance(land_u, shapely.points(xs, ys)) / 1e3
    e["dist_land_km"] = dist
    bad = e.waterway.str.contains(NONATL) | (e.waterway.str.contains(INSHORE) & (e.dist_land_km > 50))
    flagged = e[bad & sel]
    out["S_position_flagged"] = dict(n_flagged_in_units=int(len(flagged)),
                                    n_flagged_ship_T=int((flagged.E1ship & (flagged.reg_ports_removed == "TRI")).sum()),
                                    n_flagged_ship_boxes=int((flagged.E1ship & (flagged.reg_ports_removed != "TRI")).sum()))
    d, _ = unit_table(e[~bad], x, "ports_removed"); o, _ = fit_models(d); o["verdict"] = verdict(o["M1"]["RR"], *o["conservative_CI95"])
    out["S_position_check"] = o
    # A2 influence
    pc = pd.read_csv(R/"results/a2_pieces.csv")
    def a2(p, ycol):
        res = {}
        tab = p.groupby(["band", "T"]).agg(y=(ycol, "sum"), E=("E", "sum")).reset_index()
        num = den = 0.0; vs = 0.0; dev = 0.0; n_b = 0
        for b in sorted(p.band.unique(), key=lambda s: int(s.split("-")[0])):
            t = tab[(tab.band == b) & tab["T"]]; o_ = tab[(tab.band == b) & ~tab["T"]]
            if len(t) == 0 or len(o_) == 0: continue
            y1, e1, y0, e0 = t.y.iloc[0], t.E.iloc[0], o_.y.iloc[0], o_.E.iloc[0]
            Tt = e1 + e0; num += y1 * e0 / Tt; den += y0 * e1 / Tt; vs += (y1 + y0) * e1 * e0 / Tt**2
        rr = num / den
        # heterogeneity: conditional binomial deviance against the common MH ratio
        for b in sorted(p.band.unique()):
            t = tab[(tab.band == b) & tab["T"]]; o_ = tab[(tab.band == b) & ~tab["T"]]
            if len(t) == 0 or len(o_) == 0: continue
            y1, e1, y0, e0 = t.y.iloc[0], t.E.iloc[0], o_.y.iloc[0], o_.E.iloc[0]; n = y1 + y0
            if n == 0: continue
            n_b += 1; pi = rr * e1 / (rr * e1 + e0)
            dev += 2 * ((y1 * np.log(y1 / (n * pi)) if y1 > 0 else 0) + (y0 * np.log(y0 / (n * (1 - pi))) if y0 > 0 else 0))
        V = vs / (num * den)
        res["MH_RR"] = float(rr); res["MH_CI95"] = [float(np.exp(np.log(rr) - 1.96 * np.sqrt(V))), float(np.exp(np.log(rr) + 1.96 * np.sqrt(V)))]
        res["heterogeneity_deviance"] = float(dev); res["df"] = n_b - 1; res["p_nominal"] = float(stats.chi2.sf(dev, n_b - 1))
        q = p[p.E > 0]
        X = pd.get_dummies(q.band, drop_first=True, dtype=float); X.insert(0, "T", q["T"].astype(float)); X.insert(0, "const", 1.0)
        m = nb_fit(q[ycol].values, X.values, np.log(q.E.values)); b_, se = m.params[1], m.bse[1]
        res["NB_band_FE"] = dict(RR=float(np.exp(b_)), CI95=[float(np.exp(b_ - 1.96 * se)), float(np.exp(b_ + 1.96 * se))], alpha=float(m.params[-1]))
        return res
    for ep in ["E1ship", "E1all"]:
        out[f"A2_all_{ep}"] = a2(pc, f"y_{ep}")
        out[f"A2_drop_B037_{ep}"] = a2(pc[pc.unit != "B037"], f"y_{ep}")
        out[f"A2_bands_ge150_{ep}"] = a2(pc[pc.band.str.split("-").str[0].astype(int) >= 150], f"y_{ep}")
    # Triangle descriptives (aggregates only)
    e = events()
    tri = e[(e.reg_ports_removed == "TRI") & e.E1ship]
    fl = first.loc[tri.activity_id]
    us = fl.flag_desc.str.upper().isin(US)
    boxes = e[e.reg_ports_removed.notna() & (e.reg_ports_removed != "TRI") & e.E1ship]
    flb = first.loc[boxes.activity_id]
    kept = e[(e.reg_ports_kept == "TRI")]
    out["triangle_descriptives"] = dict(
        ship_casualties=int(len(tri)), event_types=tri.event_type.value_counts().to_dict(),
        us_flag=int(us.sum()), distinct_vessel_ids=int(fl.vessel_id.nunique()),
        boxes_ship_casualties=int(len(boxes)), boxes_us_flag=int(flb.flag_desc.str.upper().isin(US).sum()),
        ports_kept_ship_casualties=int(kept.E1ship.sum()), ports_kept_E2=int(kept.E2.sum()),
        ports_kept_ship_ATL_rows=int(((kept.damage_status == "Actual Total Loss") & kept.E1ship).sum()),
        ports_kept_any_ATL_rows=int((kept.damage_status == "Actual Total Loss").sum()),
        ports_removed_E2=int(e[(e.reg_ports_removed == "TRI") & e.E2].shape[0]),
        position_flagged_ship_T=out["S_position_flagged"]["n_flagged_ship_T"])
    json.dump(clean(out), open(R/"results/a3_checks.json", "w"), indent=1, default=float)
    for k, v in out.items():
        if "M1" in v: print(k, round(v["M1"]["RR"], 3), [round(c, 3) for c in v["conservative_CI95"]], v["n_T"], v["verdict"])
        elif "MH_RR" in v: print(k, round(v["MH_RR"], 3), [round(c, 3) for c in v["MH_CI95"]], "NB", round(v["NB_band_FE"]["RR"], 3), [round(c, 3) for c in v["NB_band_FE"]["CI95"]], "het", round(v["heterogeneity_deviance"], 2), v["df"])
        else: print(k, v)

if __name__ == "__main__":
    main()
