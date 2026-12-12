"""Amendment A2 (POST-OUTCOME, exploratory): compare the Triangle with the comparison boxes inside matched
distance-to-US-land bands, because MISLE ship-casualty reporting falls off with distance from US land.
Also: C1 Hatteras re-run on open-coast water only (bays and sounds removed). Writes results/a2_strata.json."""
import json, numpy as np, pandas as pd, geopandas as gpd, pyproj, rasterio, shapely
from shapely.ops import unary_union
from shapely.geometry import box, Polygon
from rasterio.windows import from_bounds
from scipy import stats
from pathlib import Path
import statsmodels.api as sm
R = Path(__file__).resolve().parents[1]
import sys; sys.path.insert(0, str(R/"src"))
from build import LAEA, WGS, lproj, port_discs
from analyze import exact_rr, Y0, Y1

BANDS = [0, 50, 150, 300, 500, 750, 1000, 1600]   # km from US land (USA, PR, USVI)

def main():
    units = gpd.read_file(R/"data/units.gpkg")
    land = gpd.read_file(R/"data_raw/ne/ne_10m_land.shp").to_crs(LAEA)
    cty = gpd.read_file(R/"data_raw/ne/ne_10m_admin_0_countries.shp")
    DOM = box(*lproj(-98, 10), *lproj(-50, 47)).buffer(1e6)
    land_u = unary_union(land.clip(DOM).geometry.values)
    us_u = unary_union(cty[cty.ADM0_A3.isin(["USA", "PRI", "VIR"])].to_crs(LAEA).clip(DOM).geometry.values)
    ports = port_discs(land_u)
    rings = {}
    prev = None
    for lo, hi in zip(BANDS[:-1], BANDS[1:]):
        outer = us_u.buffer(hi * 1e3, 64)
        inner = us_u.buffer(lo * 1e3, 64) if lo > 0 else us_u
        rings[f"{lo}-{hi}"] = outer.difference(inner)
    rows = []
    for _, u in units.iterrows():
        g = u.geometry.difference(ports)
        for b, rg in rings.items():
            gg = g.intersection(rg)
            if not gg.is_empty and gg.area > 1e6:
                rows.append(dict(unit=u.unit_id, band=b, T=u.unit_id == "TRI", geometry=gg))
    cells = gpd.GeoDataFrame(rows, crs=LAEA)
    # exposure (Halpern mean 2003-13, expm1) per cell
    moll = pyproj.CRS.from_proj4("+proj=moll +lon_0=0 +x_0=0 +y_0=0 +ellps=WGS84 +units=m")
    g2m = pyproj.Transformer.from_crs(WGS, moll, always_xy=True); m2l = pyproj.Transformer.from_crs(moll, LAEA, always_xy=True)
    lons = np.r_[np.linspace(-100, -50, 200), np.full(200, -50), np.linspace(-50, -100, 200), np.full(200, -100)]
    lats = np.r_[np.full(200, 5), np.linspace(5, 50, 200), np.full(200, 50), np.linspace(50, 5, 200)]
    mx, my = g2m.transform(lons, lats)
    acc = np.zeros(len(cells)); X = Y = None
    for yr in [2003] + list(range(2003, 2014)):
        with rasterio.open(R/f"data_raw/halpern/shipping_{yr}_raw.tif") as s:
            w = from_bounds(mx.min(), my.min(), mx.max(), my.max(), s.transform).round_offsets().round_lengths()
            a = s.read(1, window=w); tr = s.window_transform(w)
        a = np.where(np.isfinite(a) & (a > 0) & (a < 1e300), a, 0.0)
        rr, cc = np.nonzero(a); v = np.expm1(a[rr, cc])
        X, Y = m2l.transform(tr.c + (cc + .5) * tr.a, tr.f + (rr + .5) * tr.e)
        for i, g in enumerate(cells.geometry):
            shapely.prepare(g); acc[i] += v[shapely.contains_xy(g, X, Y)].sum()
    cells["E"] = acc / 12
    # events
    e = pd.read_csv(R/"data/events_primary.csv", parse_dates=["dt"])
    e = e[(e.dt.dt.year >= Y0) & (e.dt.dt.year <= Y1)]
    x, y = lproj(e.lon.values, e.lat.values)
    pts = gpd.GeoDataFrame(e[["activity_id", "E1ship", "E2"]], geometry=gpd.points_from_xy(x, y), crs=LAEA)
    j = gpd.sjoin(pts, cells.reset_index()[["index", "geometry"]], predicate="within", how="inner")
    out = {"bands_km": BANDS}; pieces = {}
    for ep, mask in [("E1ship", j.E1ship), ("E1all", np.ones(len(j), bool)), ("E2", j.E2)]:
        n = j[mask.values if hasattr(mask, "values") else mask].groupby("index").size()
        c = cells.copy(); c["y"] = n.reindex(c.index, fill_value=0).values
        pieces[ep] = c["y"].values
        tab = c.groupby(["band", "T"]).agg(y=("y", "sum"), E=("E", "sum"), nunits=("unit", "nunique")).reset_index()
        per = {}
        num = den = 0.0; var_terms = []
        for b in rings:
            t = tab[(tab.band == b) & tab["T"]]; o = tab[(tab.band == b) & ~tab["T"]]
            if len(t) == 0 or len(o) == 0 or t.E.iloc[0] <= 0 or o.E.iloc[0] <= 0: continue
            y1, e1, y0, e0 = int(t.y.iloc[0]), float(t.E.iloc[0]), int(o.y.iloc[0]), float(o.E.iloc[0])
            per[b] = dict(T_n=y1, T_E=e1, boxes_n=y0, boxes_E=e0, boxes_units=int(o.nunits.iloc[0]),
                          **{k: v for k, v in exact_rr(y1, e1, y0, e0).items() if k in ("RR", "CI95", "p_one_sided")}) if y0 + y1 > 0 else dict(T_n=y1, boxes_n=y0)
            # Mantel-Haenszel rate ratio (Greenland & Robins variance)
            Tt = e1 + e0
            num += y1 * e0 / Tt; den += y0 * e1 / Tt
            var_terms.append(((y1 + y0) * e1 * e0 / Tt**2, y1 * e0 / Tt, y0 * e1 / Tt))
        rr_mh = num / den if den > 0 else np.nan
        V = sum(a for a, _, _ in var_terms) / (num * den) if num > 0 and den > 0 else np.nan
        ci = [float(np.exp(np.log(rr_mh) - 1.96 * np.sqrt(V))), float(np.exp(np.log(rr_mh) + 1.96 * np.sqrt(V)))] if np.isfinite(V) else None
        # NB GLM on (unit x band) cells with band fixed effects: allows box-to-box overdispersion within band
        c2 = c[c.E > 0].copy()
        Xd = pd.get_dummies(c2.band, drop_first=True, dtype=float); Xd.insert(0, "T", c2["T"].astype(float)); Xd.insert(0, "const", 1.0)
        try:
            m = sm.NegativeBinomial(c2.y.values, Xd.values, offset=np.log(c2.E.values)).fit(disp=0, maxiter=500, method="bfgs")
            b, se = m.params[1], m.bse[1]
            nb = dict(RR=float(np.exp(b)), CI95=[float(np.exp(b - 1.96 * se)), float(np.exp(b + 1.96 * se))], alpha=float(m.params[-1]))
        except Exception as ex:
            nb = dict(error=str(ex))
        out[ep] = dict(per_band=per, MH_RR=float(rr_mh), MH_CI95=ci, NB_band_FE=nb)
    pt = cells.drop(columns="geometry").copy()
    for k, v in pieces.items(): pt[f"y_{k}"] = v
    pt.to_csv(R/"results/a2_pieces.csv", index=False)
    # C1 Hatteras on open-coast water: strip of ocean within 100 km of US land, 5-100 km from land and
    # seaward of the shoreline (bays and sounds removed by dropping water within 5 km of land and any piece
    # not connected to the open sea)
    strip = us_u.buffer(100e3).difference(land_u.buffer(5e3))
    from shapely.geometry import MultiPolygon
    parts = list(strip.geoms) if isinstance(strip, MultiPolygon) else [strip]
    seaward = max(parts, key=lambda p: p.area)
    def latband(a, b):
        lons_ = np.linspace(-80, -74, 200); ring = [(lo, a) for lo in lons_] + [(lo, b) for lo in lons_[::-1]]
        return shapely.transform(Polygon(ring), lambda xy: np.column_stack(lproj(xy[:, 0], xy[:, 1])))
    # Chesapeake Bay and Albemarle/Pamlico Sounds: water west of the barrier/bay-mouth line
    chesa = shapely.transform(Polygon([(-75.97, 37.12), (-76.0, 36.93), (-77.5, 36.9), (-77.5, 39.7), (-75.9, 39.7)]), lambda xy: np.column_stack(lproj(xy[:, 0], xy[:, 1])))
    sounds = shapely.transform(Polygon([(-75.75, 36.2), (-75.5, 35.6), (-75.6, 35.2), (-75.8, 35.12), (-76.1, 35.0), (-76.5, 34.7), (-77.5, 34.7), (-77.5, 36.6), (-75.9, 36.6)]), lambda xy: np.column_stack(lproj(xy[:, 0], xy[:, 1])))
    c1 = {}
    for nm, (a, b) in {"H": (34.5, 36.0), "N": (36.0, 37.5), "S": (33.0, 34.5)}.items():
        c1[nm] = seaward.intersection(latband(a, b)).difference(ports).difference(chesa).difference(sounds)
    c1g = gpd.GeoDataFrame(dict(region=list(c1)), geometry=list(c1.values()), crs=LAEA)
    E = {}
    for i, g in enumerate(c1g.geometry):
        shapely.prepare(g); tot = 0.0
        for yr in [2003] + list(range(2003, 2014)):
            with rasterio.open(R/f"data_raw/halpern/shipping_{yr}_raw.tif") as s:
                gb = shapely.transform(g, lambda xy: np.column_stack(pyproj.Transformer.from_crs(LAEA, moll, always_xy=True).transform(xy[:, 0], xy[:, 1]))).bounds
                pad = 5 * s.res[0]   # v2 (A3): pad the window so edge cells are not clipped
                w = from_bounds(gb[0] - pad, gb[1] - pad, gb[2] + pad, gb[3] + pad, s.transform).round_offsets(op="floor").round_lengths(op="ceil")
                a = s.read(1, window=w); tr = s.window_transform(w)
            a = np.where(np.isfinite(a) & (a > 0) & (a < 1e300), a, 0.0); rr, cc = np.nonzero(a)
            Xc, Yc = m2l.transform(tr.c + (cc + .5) * tr.a, tr.f + (rr + .5) * tr.e)
            tot += np.expm1(a[rr, cc])[shapely.contains_xy(g, Xc, Yc)].sum()
        E[c1g.region[i]] = tot / 12
    jj = gpd.sjoin(pts, c1g, predicate="within")
    res_c1 = {}
    for ep in ["E1ship", "E1all"]:
        z = jj if ep == "E1all" else jj[jj.E1ship]
        n = z.region.value_counts()
        r = exact_rr(n.get("H", 0), E["H"], n.get("N", 0) + n.get("S", 0), E["N"] + E["S"])
        r["by_region"] = {k: dict(n=int(n.get(k, 0)), E=float(E[k])) for k in ["N", "H", "S"]}
        r["PASS_rule"] = bool(r["RR"] > 1 and r["p_one_sided"] < 0.05)
        res_c1[ep] = r
    out["C1_open_coast"] = res_c1
    json.dump(out, open(R/"results/a2_strata.json", "w"), indent=1, default=float)
    for ep in ["E1ship", "E1all", "E2"]:
        o = out[ep]; print(ep, "MH", round(o["MH_RR"], 2), o["MH_CI95"], "NB", o["NB_band_FE"])
        for b, v in o["per_band"].items(): print("   ", b, v.get("T_n"), v.get("boxes_n"), v.get("boxes_units"), round(v.get("RR", np.nan), 2) if "RR" in v else "")
    print(json.dumps(res_c1, indent=1, default=float))

if __name__ == "__main__":
    main()
