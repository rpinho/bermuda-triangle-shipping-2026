"""Build events and exposures per frozen FREEZE.txt sections 3-5.
Outputs data/events.csv (one row per qualifying activity), data/exposure.csv (unit x variant exposures),
data/regions.gpkg (control regions). Run: nice -n 15 .venv/bin/python src/build.py"""
import numpy as np, pandas as pd, geopandas as gpd, pyproj, rasterio
from shapely.geometry import Point, box
from shapely.ops import unary_union
from shapely import transform as stransform
from pathlib import Path
R = Path(__file__).resolve().parents[1]
LAEA = pyproj.CRS.from_proj4("+proj=laea +lat_0=30 +lon_0=-75 +datum=WGS84 +units=m")
WGS = pyproj.CRS.from_epsg(4326)
fwd = pyproj.Transformer.from_crs(WGS, LAEA, always_xy=True)

PORTS = {"Boston": (42.35, -70.95), "Narragansett": (41.45, -71.38), "Portland ME": (43.65, -70.23),
 "New York": (40.458, -73.83), "Delaware Bay": (38.80, -75.05), "Chesapeake": (36.97, -76.00),
 "Cape Fear": (33.85, -78.00), "Charleston": (32.75, -79.82), "Savannah": (32.03, -80.85),
 "Jacksonville": (30.40, -81.38), "Port Canaveral": (28.41, -80.60), "Port Everglades": (26.09, -80.11),
 "Miami": (25.76, -80.13), "Key West": (24.55, -81.80), "Tampa Bay": (27.60, -82.75), "Mobile": (30.22, -88.05),
 "Southwest Pass": (28.93, -89.43), "Sabine Pass": (29.68, -93.83), "Galveston": (29.33, -94.70),
 "Corpus Christi": (27.83, -97.05), "San Juan": (18.47, -66.11), "Ponce": (17.97, -66.62),
 "St Thomas": (18.33, -64.93), "Nassau": (25.08, -77.35), "Freeport": (26.52, -78.77), "Hamilton": (32.38, -64.68)}
CASUALTY_ROLE = "Involved in a Marine Casualty"
LOSS_STATUS = {"Actual Total Loss", "Total Constructive Loss: Salvaged", "Total Constructive Loss: Unsalvaged"}
LOSS_EVENTS = {"Sinking", "Capsize", "Abandonment"}
CLASS_MAP = {**{c: "commercial" for c in ["General Dry Cargo Ship", "Bulk Carrier", "Tank Ship", "Ro-Ro Cargo Ship",
             "Refrigerated Cargo Ship", "Towing Vessel", "Offshore", "Research Ship"]},
             "Fishing Vessel": "fishing", "Passenger Ship": "passenger", "Recreational": "recreational"}
SHIP_SERVICES = {"Freight Ship", "Tank Ship"}
SPEED_KN = {"commercial": 12, "passenger": 15, "fishing": 5, "leisure": 6, "other": 10}

def lproj(lon, lat):
    return fwd.transform(lon, lat)

def port_discs(land_u):
    discs = [Point(*lproj(lo, la)).buffer(25e3, 256) for la, lo in PORTS.values()]
    return unary_union(discs).difference(land_u)

def load_events():
    cols = ("activity_id case_id timeline_dt fk_d_vessel vessel_id vin vessel_name vessel_service vessel_class "
            "vessel_type vessel_subtype flag_desc role waterway event_type event_class event_subclass damage_status "
            "lat lon").split()
    d = pd.read_csv(R/"data_raw/misle/MisleVslEvents.txt", sep="\t", header=None, names=cols, dtype=str,
                    encoding="latin1", quoting=3)
    d["row"] = np.arange(len(d))
    d["lat"] = pd.to_numeric(d.lat, errors="coerce"); d["lon"] = pd.to_numeric(d.lon, errors="coerce")
    d["dt"] = pd.to_datetime(d.timeline_dt.str[:19], errors="coerce")
    q = d[(d.role == CASUALTY_ROLE) & (d.event_type != "Damage to the Environment")].copy()
    # E2 flags at activity level (any vessel / any qualifying event)
    loss_act = set(d.loc[d.damage_status.isin(LOSS_STATUS), "activity_id"]) | set(q.loc[q.event_type.isin(LOSS_EVENTS), "activity_id"])
    q["valid"] = q.lat.notna() & q.lon.notna() & (q.lat != 0) & (q.lon != 0)
    out = {}
    for variant in ["primary", "signflip"]:
        z = q.copy()
        if variant == "signflip":
            m = (z.lon >= 55) & (z.lon <= 98)
            z.loc[m, "lon"] = -z.loc[m, "lon"]
        z = z[z.valid & (z.lon < 0)]
        z = z.sort_values(["activity_id", "dt", "row"], na_position="last").groupby("activity_id", as_index=False).first()
        z["E2"] = z.activity_id.isin(loss_act)
        z["cls"] = z.vessel_class.map(CLASS_MAP).fillna("other")
        z["E1ship"] = z.vessel_service.isin(SHIP_SERVICES)   # amendment A1: primary endpoint
        out[variant] = z[["activity_id", "dt", "lat", "lon", "event_type", "vessel_class", "vessel_service", "cls", "damage_status", "E2", "E1ship"]]
    return out

def assign(ev, polys):
    """polys: GeoDataFrame with 'region' column in LAEA. returns region per event (first match) or NaN."""
    x, y = lproj(ev.lon.values, ev.lat.values)
    pts = gpd.GeoDataFrame(ev[["activity_id"]].copy(), geometry=gpd.points_from_xy(x, y), crs=LAEA)
    j = gpd.sjoin(pts, polys[["region", "geometry"]], how="left", predicate="within")
    j = j[~j.index.duplicated(keep="first")]
    return j["region"].values

def raster_sums(polys, layers):
    """Sum each AIS layer over cells whose centre lies in each polygon. Returns DataFrame region x layer."""
    res = {}
    with rasterio.open(layers["global"]) as src:
        tr = src.transform; H, W = src.height, src.width
    inv = pyproj.Transformer.from_crs(LAEA, WGS, always_xy=True)
    arrays = {}
    for k, p in layers.items():
        with rasterio.open(p) as s:
            a = s.read(1).astype(np.int64)
            a[a == s.nodata] = 0; a[a < 0] = 0
            arrays[k] = a
    for _, r in polys.iterrows():
        g = r.geometry
        if g.is_empty:
            res[r.region] = {k: 0 for k in layers}; continue
        gw = stransform(g, lambda xy: np.column_stack(inv.transform(xy[:, 0], xy[:, 1])))
        minx, miny, maxx, maxy = gw.bounds
        c0 = max(0, int(np.floor((minx - tr.c) / tr.a))); c1 = min(W, int(np.ceil((maxx - tr.c) / tr.a)) + 1)
        r0 = max(0, int(np.floor((maxy - tr.f) / tr.e))); r1 = min(H, int(np.ceil((miny - tr.f) / tr.e)) + 1)
        if c1 <= c0 or r1 <= r0:
            res[r.region] = {k: 0 for k in layers}; continue
        cols = np.arange(c0, c1); rows = np.arange(r0, r1)
        lon = tr.c + (cols + 0.5) * tr.a; lat = tr.f + (rows + 0.5) * tr.e
        LO, LA = np.meshgrid(lon, lat)
        # only test cells that carry any traffic
        sub = {k: a[r0:r1, c0:c1] for k, a in arrays.items()}
        nz = sub["global"] > 0
        X, Y = fwd.transform(LO[nz], LA[nz])
        inside = np.zeros(nz.sum(), bool)
        import shapely
        shapely.prepare(g)
        inside = shapely.contains_xy(g, X, Y)
        res[r.region] = {k: int(s[nz][inside].sum()) for k, s in sub.items()}
    return pd.DataFrame(res).T

def halpern_sums(regs):
    """Amendment A1: per-region sums of Halpern et al. 2019 shipping raw rasters (Mollweide, equal-area cells)."""
    import shapely
    moll = pyproj.CRS.from_proj4("+proj=moll +lon_0=0 +x_0=0 +y_0=0 +ellps=WGS84 +units=m")
    g2m = pyproj.Transformer.from_crs(WGS, moll, always_xy=True)
    m2l = pyproj.Transformer.from_crs(moll, LAEA, always_xy=True)
    lons = np.r_[np.linspace(-100, -50, 200), np.full(200, -50), np.linspace(-50, -100, 200), np.full(200, -100)]
    lats = np.r_[np.full(200, 5), np.linspace(5, 50, 200), np.full(200, 50), np.linspace(50, 5, 200)]
    mx, my = g2m.transform(lons, lats)
    from rasterio.windows import from_bounds
    res = {}
    for yr in range(2003, 2014):
        with rasterio.open(R/f"data_raw/halpern/shipping_{yr}_raw.tif") as s:
            w = from_bounds(mx.min(), my.min(), mx.max(), my.max(), s.transform).round_offsets().round_lengths()
            a = s.read(1, window=w); tr = s.window_transform(w)
        a = np.where(np.isfinite(a) & (a > 0) & (a < 1e300), a, 0.0)
        rr, cc = np.nonzero(a)
        X, Y = m2l.transform(tr.c + (cc + .5) * tr.a, tr.f + (rr + .5) * tr.e)
        lv = a[rr, cc]; v = np.expm1(lv)   # KNB 'raw' files hold log(x+1) of the adjusted intensity (see A1)
        for _, r in regs.iterrows():
            g = r.geometry; shapely.prepare(g); m = shapely.contains_xy(g, X, Y)
            res.setdefault((r.region, r.variant), {})[f"ship_{yr}"] = float(v[m].sum())
            res[(r.region, r.variant)][f"shiplog_{yr}"] = float(lv[m].sum())
        print("halpern", yr, flush=True)
    df = pd.DataFrame(res).T; df.index.names = ["region", "variant"]; df = df.reset_index()
    yc = [f"ship_{y}" for y in range(2003, 2014)]
    # 2002 shares the 2003 layer: mean over the 12 casualty years 2002-13
    df["ship"] = (df["ship_2003"] + df[yc].sum(axis=1)) / 12
    df["ship_0913"] = df[[f"ship_{y}" for y in range(2009, 2014)]].mean(axis=1)
    lc = [f"shiplog_{y}" for y in range(2003, 2014)]
    df["ship_lin"] = (df["shiplog_2003"] + df[lc].sum(axis=1)) / 12   # sensitivity: values summed untransformed
    return df

def main():
    units = gpd.read_file(R/"data/units.gpkg")
    land = gpd.read_file(R/"data_raw/ne/ne_10m_land.shp").to_crs(LAEA)
    cty = gpd.read_file(R/"data_raw/ne/ne_10m_admin_0_countries.shp")
    DOM = box(*lproj(-98, 10), *lproj(-50, 47)).buffer(1e6)
    land_u = unary_union(land.clip(DOM).geometry.values)
    us_u = unary_union(cty[cty.ADM0_A3.isin(["USA", "PRI", "VIR"])].to_crs(LAEA).clip(DOM).geometry.values)
    ports = port_discs(land_u)
    cov = us_u.buffer(1.0e6).difference(land_u)

    regs = []
    for _, u in units.iterrows():
        regs.append(dict(region=u.unit_id, variant="ports_removed", geometry=u.geometry.difference(ports)))
        regs.append(dict(region=u.unit_id, variant="ports_kept", geometry=u.geometry))
    # controls
    strip = us_u.buffer(100e3).difference(land_u).intersection(box(*lproj(-80, 30), *lproj(-74, 40)).buffer(2e5))
    lonband = None
    def latband(a, b):
        # lat band between a and b, lon -80..-74, built in geographic then projected densely
        from shapely.geometry import Polygon
        lons = np.linspace(-80, -74, 200); ring = [(lo, a) for lo in lons] + [(lo, b) for lo in lons[::-1]]
        return stransform(Polygon(ring), lambda xy: np.column_stack(fwd.transform(xy[:, 0], xy[:, 1])))
    for name, (a, b) in {"C1_H": (34.5, 36.0), "C1_N": (36.0, 37.5), "C1_S": (33.0, 34.5)}.items():
        regs.append(dict(region=name, variant="c1", geometry=strip.intersection(latband(a, b)).difference(ports)))
    regs.append(dict(region="C3_ports", variant="c3", geometry=ports.intersection(cov)))
    allunits = unary_union(units.geometry.values)
    regs.append(dict(region="C3_rest", variant="c3", geometry=allunits.difference(ports)))
    regs = gpd.GeoDataFrame(regs, crs=LAEA)
    regs.to_file(R/"data/regions.gpkg", driver="GPKG")

    layers = {k: next((R/"data_raw/ais").glob(p)) for k, p in
              {"global": "shipdensity_global_crop.tif", "commercial": "ShipDensity_Commercial1_crop.tif",
               "fishing": "ShipDensity_Fishing1_crop.tif", "passenger": "ShipDensity_Passenger1_crop.tif",
               "leisure": "ShipDensity_Leisure1_crop.tif", "oilgas": "ShipDensity_OilGas1_crop.tif"}.items()}
    expo = []
    for v, g in regs.groupby("variant"):
        s = raster_sums(g.reset_index(drop=True), layers); s["variant"] = v; s.index.name = "region"
        expo.append(s.reset_index())
    expo = pd.concat(expo)
    expo["other"] = (expo["global"] - expo[["commercial", "fishing", "passenger", "leisure", "oilgas"]].sum(axis=1)).clip(lower=0)
    expo["hours"] = expo["global"] - expo["oilgas"]
    expo["km"] = 1.852 * sum(expo[c] * SPEED_KN[c] for c in SPEED_KN)
    for c in ["commercial", "fishing", "passenger", "leisure"]:
        expo[f"km_{c}"] = 1.852 * expo[c] * SPEED_KN[c]
    expo = expo.merge(halpern_sums(regs), on=["region", "variant"], how="left")
    expo.to_csv(R/"data/exposure.csv", index=False)

    ev = load_events()
    for name, e in ev.items():
        for v, g in regs.groupby("variant"):
            e[f"reg_{v}"] = assign(e, g.reset_index(drop=True))
        e.to_csv(R/f"data/events_{name}.csv", index=False)
        print(name, len(e))
    print("built")

if __name__ == "__main__":
    main()
