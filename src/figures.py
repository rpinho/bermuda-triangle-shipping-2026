"""Figures: fig1 map of ship-casualty rate per unit; fig2 Triangle vs boxes by distance band."""
import json, numpy as np, pandas as pd, geopandas as gpd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
from pathlib import Path
R = Path(__file__).resolve().parents[1]
u = gpd.read_file(R/"data/units.gpkg")
reg = gpd.read_file(R/"data/regions.gpkg"); reg = reg[reg.variant == "ports_removed"][["region", "geometry"]]
u = u.drop(columns="geometry").merge(reg, left_on="unit_id", right_on="region"); u = gpd.GeoDataFrame(u, geometry="geometry", crs=reg.crs)
d = pd.read_csv(R/"results/unit_totals_primary.csv")
u = u.merge(d[["unit", "y", "E"]], left_on="unit_id", right_on="unit")
u["rate"] = u.y / (u.E * 12) * 1e6   # 12-year count over 12 years of mean annual exposure (the model offset)
land = gpd.read_file(R/"data_raw/ne/ne_10m_land.shp").to_crs(u.crs).cx[-3.5e6:3.5e6, -3e6:3e6]
fig, ax = plt.subplots(figsize=(9, 8))
land.plot(ax=ax, color="#d9d9d9", lw=0)
b = u[u.kind == "box"]
b[b.y == 0].plot(ax=ax, facecolor="white", edgecolor="#999", lw=.4, hatch="..")
nz = b[b.y > 0]
nz.plot(ax=ax, column="rate", cmap="viridis", norm=LogNorm(0.01, 3), edgecolor="#555", lw=.4, legend=True,
        legend_kwds={"label": "recorded ship casualties per 10^6 track-index units (2002-13)", "shrink": .6})
t = u[u.kind == "triangle"]
t.plot(ax=ax, column="rate", cmap="viridis", norm=LogNorm(0.01, 3), edgecolor="red", lw=2, alpha=.85)
ax.set_xlim(-2.6e6, 2.3e6); ax.set_ylim(-2.3e6, 2.2e6); ax.set_xticks([]); ax.set_yticks([])
ax.set_title("Recorded ship casualties per unit of shipping-intensity index: Triangle (red) vs 79 boxes\n"
             "hatched = none recorded; 25 km port-approach discs removed (white holes)", fontsize=10)
fig.tight_layout(); fig.savefig(R/"results/fig1_rate_map.png", dpi=130)

a2 = json.load(open(R/"results/a2_strata.json"))["E1ship"]["per_band"]
bands = [k for k, v in a2.items() if "RR" in v]
fig, ax = plt.subplots(figsize=(8, 4.2))
for i, k in enumerate(bands):
    v = a2[k]; lo, hi = v["CI95"]; rr = v["RR"]
    ax.plot([i, i], [max(lo, 0.01), min(hi, 100)], color="k")
    if lo < 0.01: ax.plot(i, 0.01, "v", color="k", ms=5)      # lower limit below the axis
    if rr <= 0: ax.plot(i, 0.01, "o", mfc="white", mec="k"); ax.text(i + .12, 0.011, "RR=0", fontsize=7)
    else: ax.plot(i, rr, "o", color="C3" if rr > 1 else "C0")
    ax.text(i, 30, f"T {v['T_n']}\nbox {v['boxes_n']}", ha="center", fontsize=7)
ax.axhline(1, color="grey", ls="--"); ax.set_yscale("log"); ax.set_ylim(0.008, 100)
ax.set_xticks(range(len(bands))); ax.set_xticklabels([f"{k} km" for k in bands], fontsize=8)
ax.set_ylabel("rate ratio, Triangle / boxes"); ax.set_xlabel("distance from US land (band)")
o = json.load(open(R/"results/a2_strata.json"))["E1ship"]
ax.set_title(f"Exploratory, post-outcome (A2): distance-matched rate ratio of recorded ship casualties\nMantel-Haenszel {o['MH_RR']:.2f} "
             f"[{o['MH_CI95'][0]:.2f}, {o['MH_CI95'][1]:.2f}]; NB with band effects {o['NB_band_FE']['RR']:.2f} "
             f"[{o['NB_band_FE']['CI95'][0]:.2f}, {o['NB_band_FE']['CI95'][1]:.2f}]", fontsize=9)
fig.tight_layout(); fig.savefig(R/"results/fig2_distance_bands.png", dpi=130)
print("ok")
