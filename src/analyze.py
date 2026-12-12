"""Frozen analysis (FREEZE.txt sections 6-9). Usage: analyze.py controls | main"""
import sys, json, warnings, math
import numpy as np, pandas as pd, statsmodels.api as sm, geopandas as gpd
from scipy import stats
from pathlib import Path
warnings.filterwarnings("ignore")
R = Path(__file__).resolve().parents[1]
OUT = R/"results"; OUT.mkdir(exist_ok=True)
Y0, Y1 = 2002, 2013
SEASON = {12: "DJF", 1: "DJF", 2: "DJF", 3: "MAM", 4: "MAM", 5: "MAM", 6: "JJA", 7: "JJA", 8: "JJA", 9: "SON", 10: "SON", 11: "SON"}
SDAYS = {"DJF": 90.25, "MAM": 92, "JJA": 92, "SON": 91}
CHORD_T = np.pi * 1145170.1753764406 / 4868.693323455728   # km, mean chord of the Triangle outline

def clean(o):
    if isinstance(o, dict): return {k: clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [clean(v) for v in o]
    if isinstance(o, float) and not math.isfinite(o): return None
    return o

def events(name="primary", y0=Y0, y1=Y1):
    e = pd.read_csv(R/f"data/events_{name}.csv", parse_dates=["dt"])
    return e[(e.dt.dt.year >= y0) & (e.dt.dt.year <= y1)].copy()

def expo():
    return pd.read_csv(R/"data/exposure.csv")

def sel(e, endpoint):
    if endpoint == "E1": return e[e.E1ship]          # amendment A1: ship casualties (Freight Ship, Tank Ship)
    if endpoint == "E1all": return e
    if endpoint == "E2": return e[e.E2]
    raise ValueError(endpoint)

def exact_rr(n1, e1, n0, e0):
    """Conditional exact test: given n1+n0, n1 ~ Bin(n, e1/(e1+e0)) under RR=1. One-sided p for RR>1."""
    n = n1 + n0; p0 = e1 / (e1 + e0)
    p = stats.binom.sf(n1 - 1, n, p0)
    rr = (n1 / e1) / (n0 / e0) if n0 > 0 else np.inf
    # exact CI for RR via Clopper-Pearson on the binomial proportion
    lo, hi = stats.beta.ppf(0.025, n1, n0 + 1) if n1 > 0 else 0.0, stats.beta.ppf(0.975, n1 + 1, n0) if n0 > 0 else 1.0
    f = lambda q: (q / (1 - q)) * (e0 / e1)
    return dict(n1=int(n1), exp1=float(e1), n0=int(n0), exp0=float(e0), RR=float(rr), CI95=[float(f(lo)), float(f(hi))], p_one_sided=float(p))

def controls():
    allres = {}
    for ep in ["E1", "E1all"]:
        allres[ep] = controls_one(sel(events(), ep), expo())
    fails = sum(not allres["E1"][k]["PASS"] for k in ["C1_hatteras", "C2_season", "C3_ports"])
    allres["gate"] = "method not validated" if fails >= 2 else ("validated with one control failing" if fails == 1 else "validated")
    allres["gate_basis"] = "primary endpoint E1 (ship casualties), exposure = Halpern 2003-13 mean (amendment A1)"
    json.dump(clean(allres), open(OUT/"controls.json", "w"), indent=2)
    print(json.dumps(clean(allres), indent=2))

def controls_one(e, x, ex="ship"):
    res = {}
    # C1 Hatteras
    c1 = x[x.variant == "c1"].set_index("region")
    n = e.reg_c1.value_counts()
    nH = n.get("C1_H", 0); nNS = n.get("C1_N", 0) + n.get("C1_S", 0)
    res["C1_hatteras"] = exact_rr(nH, c1.loc["C1_H", ex], nNS, c1.loc["C1_N", ex] + c1.loc["C1_S", ex])
    res["C1_hatteras"]["by_region"] = {r: dict(n=int(n.get(r, 0)), exposure=float(c1.loc[r, ex])) for r in ["C1_N", "C1_H", "C1_S"]}
    res["C1_hatteras"]["PASS"] = bool(res["C1_hatteras"]["RR"] > 1 and res["C1_hatteras"]["p_one_sided"] < 0.05)
    # C2 season inside T (ports removed, primary geometry)
    t = e[e.reg_ports_removed == "TRI"].copy()
    idx = pd.period_range(f"{Y0}-01", f"{Y1}-12", freq="M")
    m = t.dt.dt.to_period("M").value_counts().reindex(idx, fill_value=0)
    df = pd.DataFrame({"y": m.values, "month": idx.month, "days": idx.days_in_month})
    df = df[df.month.isin([6, 7, 8, 9, 10, 11, 12, 1, 2])].copy()
    df["hurr"] = df.month.isin(range(6, 12)).astype(float)
    X = sm.add_constant(df[["hurr"]])
    try:
        fit = sm.NegativeBinomial(df.y, X, offset=np.log(df.days)).fit(disp=0, maxiter=200)
        b, se = fit.params["hurr"], fit.bse["hurr"]; alpha = float(fit.params["alpha"])
    except Exception:
        fit = sm.GLM(df.y, X, family=sm.families.Poisson(), offset=np.log(df.days)).fit(); b, se = fit.params["hurr"], fit.bse["hurr"]; alpha = None
    res["C2_season"] = dict(n_hurr=int(df.y[df.hurr == 1].sum()), n_winter=int(df.y[df.hurr == 0].sum()),
                            RR=float(np.exp(b)), CI95=[float(np.exp(b - 1.96 * se)), float(np.exp(b + 1.96 * se))],
                            p_one_sided=float(stats.norm.sf(b / se)), nb_alpha=alpha,
                            per_month_mean={str(k): float(v) for k, v in pd.DataFrame({"y": m.values, "mo": idx.month}).groupby("mo").y.mean().items()})
    nh, nw = res["C2_season"]["n_hurr"], res["C2_season"]["n_winter"]
    dh, dw = float(df.days[df.hurr == 1].sum()), float(df.days[df.hurr == 0].sum())
    res["C2_season"]["conditional_exact_v2"] = exact_rr(nh, dh, nw, dw)
    p = res["C2_season"]["p_one_sided"]
    res["C2_season"]["PASS"] = bool(res["C2_season"]["RR"] > 1 and p is not None and np.isfinite(p) and p < 0.05)
    # C3 ports
    c3 = x[x.variant == "c3"].set_index("region"); n3 = e.reg_c3.value_counts()
    res["C3_ports"] = exact_rr(n3.get("C3_ports", 0), c3.loc["C3_ports", ex], n3.get("C3_rest", 0), c3.loc["C3_rest", ex])
    res["C3_ports"]["PASS"] = bool(res["C3_ports"]["RR"] > 1 and res["C3_ports"]["p_one_sided"] < 0.05)
    return res

def unit_table(e, x, variant, endpoint="E1", cls=None, expcol="ship"):
    u = gpd.read_file(R/"data/units.gpkg").drop(columns="geometry")
    xv = x[x.variant == variant].set_index("region")
    col = f"reg_{variant}"
    ee = sel(e, endpoint)
    if cls: ee = ee[ee.cls == cls]
    ee = ee.assign(season=ee.dt.dt.month.map(SEASON))
    c = ee.groupby([col, "season"]).size()
    rows = []
    for _, r in u.iterrows():
        for s in SDAYS:
            rows.append(dict(unit=r.unit_id, T=float(r.unit_id == "TRI"), season=s, y=int(c.get((r.unit_id, s), 0)),
                             E=float(xv.loc[r.unit_id, expcol]), sfrac=SDAYS[s] / 365.25,
                             logdist=np.log(max(r.dist_us_km, 1.0)), frac200=r.frac_us200))
    d = pd.DataFrame(rows)
    dropped = sorted(d.loc[d.E <= 0, "unit"].unique())
    d = d[d.E > 0].copy()
    d["off"] = np.log(d.E * d.sfrac * (Y1 - Y0 + 1))
    return d, dropped

def nb_fit(y, X, off):
    """NB2 by ML. v2 (amendment A3): several optimisers and starting dispersions; keep the highest finite
    log-likelihood with finite standard errors (v1 used one bfgs->newton path, which stuck at alpha~0 once)."""
    mod = sm.NegativeBinomial(y, X, offset=off)
    best = None
    try:
        p0 = sm.GLM(y, X, family=sm.families.Poisson(), offset=off).fit().params
        p0 = np.asarray(p0)
    except Exception:
        p0 = np.zeros(np.asarray(X).shape[1])
    for a0 in [0.1, 1.0, 5.0]:
        for meth in ["bfgs", "newton", "nm"]:
            try:
                st = np.r_[p0, a0]
                m = mod.fit(start_params=st, disp=0, maxiter=5000 if meth == "nm" else 500, method=meth)
                if meth == "nm":
                    m = mod.fit(start_params=m.params, disp=0, maxiter=500, method="bfgs")
                if not (np.isfinite(m.llf) and np.all(np.isfinite(np.asarray(m.bse)))):
                    continue
                if best is None or m.llf > best.llf + 1e-9:
                    best = m
            except Exception:
                continue
    if best is None:
        raise RuntimeError("NB fit failed")
    return best

def fit_models(d):
    out = {}
    S = pd.get_dummies(d.season, drop_first=True, dtype=float)
    X1 = pd.concat([pd.Series(1.0, index=d.index, name="const"), d[["T"]], S], axis=1)
    m1 = nb_fit(d.y, X1, d.off)
    b, se = m1.params["T"], m1.bse["T"]
    out["M1"] = dict(RR=float(np.exp(b)), CI95=[float(np.exp(b - 1.96 * se)), float(np.exp(b + 1.96 * se))], alpha=float(m1.params["alpha"]), llf=float(m1.llf))
    p1 = sm.GLM(d.y, X1, family=sm.families.Poisson(), offset=d.off).fit()
    out["M1_poisson"] = dict(RR=float(np.exp(p1.params["T"])), CI95=[float(np.exp(p1.params["T"] - 1.96 * p1.bse["T"])), float(np.exp(p1.params["T"] + 1.96 * p1.bse["T"]))])
    du = d.groupby("unit").agg(y=("y", "sum"), E=("E", "first"), T=("T", "first"), logdist=("logdist", "first"), frac200=("frac200", "first")).reset_index()
    du["off"] = np.log(du.E * (Y1 - Y0 + 1))
    Xu = sm.add_constant(du[["T"]])
    mu = nb_fit(du.y, Xu, du.off); bu, seu = mu.params["T"], mu.bse["T"]
    out["M1u"] = dict(RR=float(np.exp(bu)), CI95=[float(np.exp(bu - 1.96 * seu)), float(np.exp(bu + 1.96 * seu))], alpha=float(mu.params["alpha"]), llf=float(mu.llf))
    lo = min(out["M1"]["CI95"][0], out["M1u"]["CI95"][0]); hi = max(out["M1"]["CI95"][1], out["M1u"]["CI95"][1])
    out["conservative_CI95"] = [lo, hi]
    X2 = pd.concat([X1, d[["logdist", "frac200"]]], axis=1)
    try:
        m2 = nb_fit(d.y, X2, d.off); b2, se2 = m2.params["T"], m2.bse["T"]
        out["M2"] = dict(RR=float(np.exp(b2)), CI95=[float(np.exp(b2 - 1.96 * se2)), float(np.exp(b2 + 1.96 * se2))], alpha=float(m2.params["alpha"]), llf=float(m2.llf))
    except Exception as ex:
        out["M2"] = dict(error=str(ex))
    rate = du.y / du.E
    tr = float(rate[du.unit == "TRI"].iloc[0]); br = rate[du.unit != "TRI"]
    out["empirical_percentile_of_T_among_boxes"] = float((br < tr).mean() * 100)
    out["n_T"] = int(du.y[du.unit == "TRI"].iloc[0]); out["n_boxes_total"] = int(du.y[du.unit != "TRI"].sum())
    out["exp_T"] = float(du.E[du.unit == "TRI"].iloc[0]); out["exp_boxes_total"] = float(du.E[du.unit != "TRI"].sum())
    out["n_boxes"] = int((du.unit != "TRI").sum())
    return out, du

def verdict(rr, lo, hi):
    if lo > 1: return "ELEVATED" if rr >= 1.5 else "MILDLY ELEVATED"
    if hi < 1: return "LOWER"
    return "NO DETECTABLE EXCESS" if hi < 2 else "INCONCLUSIVE"

def main():
    x = expo(); res = {}
    def run(key, e, variant="ports_removed", endpoint="E1", cls=None, expcol="ship"):
        d, dropped = unit_table(e, x, variant, endpoint, cls, expcol)
        o, du = fit_models(d); o["dropped_units"] = dropped
        o["verdict"] = verdict(o["M1"]["RR"], *o["conservative_CI95"])
        res[key] = o; return o, du
    e = events()
    o, du = run("PRIMARY_E1ship", e)
    du.to_csv(OUT/"unit_totals_primary.csv", index=False)
    lcl = o["conservative_CI95"][0]
    o["break_even_f_for_LCL_gt_1"] = float(1 / lcl); o["break_even_f_for_RR_1.5"] = float(1.5 / o["M1"]["RR"])
    run("E1all", e, endpoint="E1all")
    run("E2_losses", e, endpoint="E2")
    run("S_years_2009_2013", events(y0=2009), expcol="ship_0913")
    res["S_years_2009_2013"]["note"] = "offset still uses 12 years; RR unaffected (common factor)"
    run("S_ports_kept", e, variant="ports_kept")
    run("S_signflip", events("signflip"))
    run("S_base2011_layer", e, expcol="ship_2011")
    run("S_untransformed_values", e, expcol="ship_lin")
    try: run("explor_passenger_WB", e, endpoint="E1all", cls="passenger", expcol="passenger")
    except Exception as ex: res["explor_passenger_WB"] = dict(error=str(ex))
    json.dump(clean(res), open(OUT/"main.json", "w"), indent=2)
    for k, v in res.items():
        if "M1" in v:
            print(f"{k:24s} RR={v['M1']['RR']:.2f} CI={np.round(v['conservative_CI95'],2)} M2={(v.get('M2',{}).get('RR') or float('nan')):.2f} nT={v['n_T']} pct={v['empirical_percentile_of_T_among_boxes']:.0f} -> {v['verdict']}")
        else: print(k, v)

if __name__ == "__main__":
    {"controls": controls, "main": main}[sys.argv[1]]()
