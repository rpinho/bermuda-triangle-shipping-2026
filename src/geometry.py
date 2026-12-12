"""Build the frozen analysis units. Uses ONLY geography (Natural Earth land, US territory) -- no casualty or AIS data.
Output: data/units.gpkg (LAEA CRS) with unit_id, kind, area_km2, perimeter_km, frac_us200, ocean_frac."""
import geopandas as gpd, numpy as np, pyproj, shapely
from shapely.geometry import Polygon, Point, box
from shapely.ops import transform, unary_union
from pathlib import Path
R = Path(__file__).resolve().parents[1]
LAEA = pyproj.CRS.from_proj4("+proj=laea +lat_0=30 +lon_0=-75 +datum=WGS84 +units=m")
WGS = pyproj.CRS.from_epsg(4326)
to_l = pyproj.Transformer.from_crs(WGS, LAEA, always_xy=True).transform
to_g = pyproj.Transformer.from_crs(LAEA, WGS, always_xy=True).transform

# --- vertices (frozen) ---
MIAMI = (-80.1918, 25.7617); SANJUAN = (-66.1057, 18.4655); BERMUDA = (-64.7505, 32.3078)
def geodesic_poly(pts, n=200):
    g = pyproj.Geod(ellps="WGS84"); out = []
    for a, b in zip(pts, pts[1:] + pts[:1]):
        mids = g.npts(a[0], a[1], b[0], b[1], n); out += [a] + list(mids)
    return Polygon(out)
tri_g = geodesic_poly([MIAMI, SANJUAN, BERMUDA])
tri = transform(to_l, tri_g)

land = gpd.read_file(R/"data_raw/ne/ne_10m_land.shp").to_crs(LAEA)
cty = gpd.read_file(R/"data_raw/ne/ne_10m_admin_0_countries.shp")
us = cty[cty.ADM0_A3.isin(["USA", "PRI", "VIR"])].to_crs(LAEA)
DOM = transform(to_l, box(-98, 10, -50, 47))
land_u = unary_union(land.clip(DOM.buffer(5e5)).geometry.values)
us_u = unary_union(us.clip(DOM.buffer(5e5)).geometry.values)
us200 = us_u.buffer(370400)   # 200 nm
us1000 = us_u.buffer(1.0e6)   # 1000 km coverage zone

# --- equal-area box grid, 300 km squares on LAEA ---
S = 300e3
minx, miny, maxx, maxy = DOM.bounds
rows = []
x0 = np.floor(minx / S) * S; y0 = np.floor(miny / S) * S
for x in np.arange(x0, maxx, S):
    for y in np.arange(y0, maxy, S):
        b = box(x, y, x + S, y + S)
        if not b.intersects(DOM): continue
        if b.intersects(tri): continue                 # must lie fully outside the Triangle
        ocean = b.difference(land_u)
        of = ocean.area / b.area
        if of < 0.5: continue                          # >=50% ocean
        if not us1000.contains(b.centroid): continue   # MISLE coverage zone: centroid within 1000 km of US land
        if not DOM.contains(b.centroid): continue
        rows.append(dict(kind="box", geometry=ocean, ocean_frac=of, cenx=x + S/2, ceny=y + S/2))
units = gpd.GeoDataFrame(rows, crs=LAEA)
units.insert(0, "unit_id", [f"B{i:03d}" for i in range(len(units))])
tri_ocean = tri.difference(land_u)
T = gpd.GeoDataFrame([dict(unit_id="TRI", kind="triangle", geometry=tri_ocean, ocean_frac=tri_ocean.area/tri.area,
                           cenx=tri.centroid.x, ceny=tri.centroid.y)], crs=LAEA)
units = gpd.GeoDataFrame(__import__("pandas").concat([T, units], ignore_index=True), crs=LAEA)
units["area_km2"] = units.geometry.area / 1e6
# mean-chord perimeter uses the convex outline (triangle or square), not the coastline-cut shape
units["outline_perim_km"] = [tri.length/1e3 if k == "triangle" else 4*S/1e3 for k in units.kind]
units["outline_area_km2"] = [tri.area/1e6 if k == "triangle" else S*S/1e6 for k in units.kind]
units["frac_us200"] = [g.intersection(us200).area / g.area for g in units.geometry]
units["dist_us_km"] = [us_u.distance(Point(x, y))/1e3 for x, y in zip(units.cenx, units.ceny)]
(R/"data").mkdir(exist_ok=True)
units.to_file(R/"data/units.gpkg", driver="GPKG")
gpd.GeoDataFrame(geometry=[tri], crs=LAEA).to_crs(WGS).to_file(R/"data/triangle_wgs84.geojson", driver="GeoJSON")
print(units.drop(columns="geometry").round(2).to_string())
print("n boxes", (units.kind == "box").sum(), "triangle area km2", tri.area/1e6, "perim", tri.length/1e3)
