"""QA of the World Bank/IMF density layers (amendment A1). Writes results/wb_density_qa.json."""
import json, numpy as np, rasterio, geopandas as gpd, pyproj, shapely
from pathlib import Path
R = Path(__file__).resolve().parents[1]
out = {}
for f in ["shipdensity_global", "ShipDensity_Commercial1", "ShipDensity_Fishing1", "ShipDensity_Passenger1", "ShipDensity_Leisure1", "ShipDensity_OilGas1"]:
    a = rasterio.open(R/f"data_raw/ais/{f}_crop.tif").read(1)
    v = a[(a > 0) & (a < 2147483647)]
    h, e = np.histogram(np.log10(v), bins=np.arange(0, 8.5, 0.5))
    out[f] = dict(log10_bins=e.tolist(), counts=h.tolist(), share_of_sum_from_cells_gt_1e4=float(v[v > 1e4].sum() / v.sum()))
a = rasterio.open(R/"data_raw/ais/shipdensity_global_crop.tif"); g = a.read(1); tr = a.transform
units = gpd.read_file(R/"data/units.gpkg")
inv = pyproj.Transformer.from_crs(units.crs, "EPSG:4326", always_xy=True)
fwd = pyproj.Transformer.from_crs("EPSG:4326", units.crs, always_xy=True)
rows, cols = np.nonzero(g > 0)
lon = tr.c + (cols + .5) * tr.a; lat = tr.f + (rows + .5) * tr.e
X, Y = fwd.transform(lon, lat); val = g[rows, cols].astype(float)
per = {}
for _, u in units.iterrows():
    shapely.prepare(u.geometry)
    m = shapely.contains_xy(u.geometry, X, Y)
    s = val[m]; per[u.unit_id] = dict(n_cells=int(m.sum()), share_gt_1e4=float(s[s > 1e4].sum() / s.sum()) if s.sum() else None)
sh = [p["share_gt_1e4"] for p in per.values() if p["share_gt_1e4"] is not None]
out["per_unit_global_share_from_cells_gt_1e4"] = dict(min=min(sh), median=float(np.median(sh)), TRI=per["TRI"]["share_gt_1e4"])
json.dump(out, open(R/"results/wb_density_qa.json", "w"), indent=1)
print(json.dumps({k: v.get("share_of_sum_from_cells_gt_1e4", v) for k, v in out.items()}, indent=1))
