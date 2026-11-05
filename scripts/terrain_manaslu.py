"""Real-terrain plates for episode 02 (Manaslu): oblique 2.5D render from open DEM data.

Data: AWS Open Data "Terrain Tiles" (terrarium PNG encoding; Mapzen/Linux Foundation;
underlying sources incl. SRTM, NASA/USGS). Credit goes in the pinned comment, not on screen.

    python scripts/terrain_manaslu.py fetch          # tiles -> DEM cache (punim0406)
    python scripts/terrain_manaslu.py render split   # plate JPG + projected points JSON

Outputs
- DEM cache:  /data/gpfs/projects/punim0406/da_media/ep02/terrain/manaslu_z{Z}.npz
- Plates:     remotion/public/episodes/02/terrain/<view>.jpg  (+ <view>.json screen points)

The renderer is a vectorised "voxel space" ray-march: for every screen column it marches
from near to far, projects the terrain height, and keeps the nearest surface per row.
Shading: Lambert hillshade (sun from the south-east, late morning), altitude-based snow,
distance haze. Palette is the ep02 cold ice-blue (docs: episodes/02-manaslu-2022/visuals/style.md).

Positions printed on the plate are only (a) the summit (well-known coordinates) and
(b) altitude contours from the DEM (e.g. the 6,800-7,450 m band between C3 and C4,
heights from S61). No unsourced camp coordinates are placed on the terrain.
"""
from __future__ import annotations

import io
import json
import math
import sys
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

REPO = Path(__file__).resolve().parents[1]
CACHE = Path("/data/gpfs/projects/punim0406/da_media/ep02/terrain")
PLATES = REPO / "remotion" / "public" / "episodes" / "02" / "terrain"
Z = 13
SUMMIT = (28.5497, 84.5597)  # Manaslu main summit, lat/lon (WGS84)
# Bounding box around the massif (lat/lon). About 26 x 24 km.
BBOX = dict(lat0=28.44, lat1=28.67, lon0=84.43, lon1=84.70)
URL = "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"


def tile_xy(lat: float, lon: float, z: int) -> tuple[float, float]:
    n = 2 ** z
    x = (lon + 180.0) / 360.0 * n
    r = math.radians(lat)
    y = (1.0 - math.log(math.tan(r) + 1.0 / math.cos(r)) / math.pi) / 2.0 * n
    return x, y


def fetch() -> None:
    CACHE.mkdir(parents=True, exist_ok=True)
    x0, y0 = tile_xy(BBOX["lat1"], BBOX["lon0"], Z)
    x1, y1 = tile_xy(BBOX["lat0"], BBOX["lon1"], Z)
    xs = range(int(x0), int(x1) + 1)
    ys = range(int(y0), int(y1) + 1)
    rows = []
    for ty in ys:
        row = []
        for tx in xs:
            req = urllib.request.Request(
                URL.format(z=Z, x=tx, y=ty),
                headers={"User-Agent": "DecisionAltitude/1.0 (documentary research)"},
            )
            png = urllib.request.urlopen(req, timeout=60).read()
            a = np.asarray(Image.open(io.BytesIO(png)).convert("RGB")).astype(np.float32)
            row.append(a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768)
        rows.append(np.hstack(row))
    dem = np.vstack(rows).astype(np.float32)
    np.savez_compressed(
        CACHE / f"manaslu_z{Z}.npz",
        dem=dem,
        x0=int(x0),
        y0=int(y0),
        z=Z,
    )
    print("DEM", dem.shape, "min", dem.min(), "max", dem.max())


def load():
    d = np.load(CACHE / f"manaslu_z{Z}.npz")
    return d["dem"], int(d["x0"]), int(d["y0"])


def latlon_to_px(lat, lon, x0, y0):
    tx, ty = tile_xy(lat, lon, Z)
    return (tx - x0) * 256, (ty - y0) * 256  # column, row in the DEM mosaic


# ---------------------------------------------------------------------------
# Views. Camera in DEM-pixel space (x = column east, y = row south), height in m.
# metres per DEM pixel at this latitude:
# ---------------------------------------------------------------------------
def m_per_px(lat):
    return 40075016.686 * math.cos(math.radians(lat)) / (2 ** Z * 256)


VIEWS = {
    # Looking west-south-west at the summit from the east/north-east (the normal-route
    # side), so the NE face and the summit pyramid read; south lies to the left.
    "split": dict(az=250.0, dist_km=17.0, cam_alt=9800.0, pitch=-0.20, fov=38.0),
    # Same side, closer, for the summit ridge.
    "summit": dict(az=245.0, dist_km=9.5, cam_alt=9300.0, pitch=-0.12, fov=34.0),
}

W, H = 1920, 1080
SKY_TOP = np.array([10, 17, 28], np.float32)
SKY_HOR = np.array([46, 66, 90], np.float32)


def render(view: str, scale: int = 1) -> None:
    dem, x0, y0 = load()
    mpp = m_per_px(SUMMIT[0])
    v = VIEWS[view]
    sx, sy = summit_px(dem, x0, y0)
    # Camera position: back from the summit, opposite the look direction.
    az = math.radians(v["az"])  # look direction, degrees clockwise from north
    dirx, diry = math.sin(az), -math.cos(az)  # east, south(+row)
    dist_px = v["dist_km"] * 1000 / mpp
    cx, cy = sx - dirx * dist_px, sy - diry * dist_px
    ch = v["cam_alt"]
    w, h = W * scale, H * scale
    fov = math.radians(v["fov"])
    focal = (w / 2) / math.tan(fov / 2)
    horizon = h / 2 + v["pitch"] * focal

    # Hillshade + colour per DEM pixel.
    from scipy.ndimage import gaussian_filter
    gy, gx = np.gradient(gaussian_filter(dem, 1.0), mpp)
    sun_az, sun_el = math.radians(125), math.radians(32)
    lx = math.sin(sun_az) * math.cos(sun_el)
    ly = -math.cos(sun_az) * math.cos(sun_el)
    lz = math.sin(sun_el)
    nz = 1.0 / np.sqrt(gx ** 2 + gy ** 2 + 1)
    shade = np.clip((-gx * lx - gy * ly + lz) * nz, 0, 1)
    snow = np.clip((dem - 4700) / 900, 0, 1) * np.clip(1 - np.hypot(gx, gy) / 2.2, 0.15, 1)
    rock = np.stack([60, 66, 74], -1).astype(np.float32)
    ice = np.stack([214, 228, 240], -1).astype(np.float32)
    base = rock * (1 - snow[..., None]) + ice * snow[..., None]
    lit = base * (0.10 + 1.08 * shade[..., None] ** 1.25)
    # Cold grade: pull toward ice-blue in the shadows.
    shadow_tint = np.array([30, 52, 80], np.float32)
    lit = lit * 0.82 + shadow_tint * (1 - shade[..., None]) * 0.35
    col = np.clip(lit, 0, 255)

    # Heights for the ray-march: lightly smoothed (z13 tiles carry SRTM noise).
    dem = gaussian_filter(dem, 0.8)
    rows, cols = dem.shape
    # Ray directions per screen column.
    xs = (np.arange(w) - w / 2) / focal
    right = (math.cos(az), math.sin(az))  # perpendicular (east-ish for az=0)
    rdx = dirx + xs * right[0]
    rdy = diry + xs * right[1]
    norm = np.sqrt(rdx ** 2 + rdy ** 2)
    rdx, rdy = rdx / norm, rdy / norm
    # Depth steps (DEM pixels): sub-pixel spacing so steep faces don't streak.
    zmax = dist_px * 2.2
    steps = np.concatenate([np.linspace(2, 80, 300), np.geomspace(80, zmax, v.get("nsteps", 7000))])
    ns = len(steps)
    YS = np.full((ns, w), np.inf, np.float32)
    CI = np.zeros((ns, w), np.int32)  # flat index into col, -1 = off-map
    HZ = np.zeros(ns, np.float32)
    for i, d in enumerate(steps):
        px = cx + rdx * d
        py = cy + rdy * d
        ok = (px >= 0) & (px < cols - 1) & (py >= 0) & (py < rows - 1)
        ix = np.clip(px.astype(int), 0, cols - 2)
        iy = np.clip(py.astype(int), 0, rows - 2)
        fx, fy = px - ix, py - iy
        hh = (
            dem[iy, ix] * (1 - fx) * (1 - fy)
            + dem[iy, ix + 1] * fx * (1 - fy)
            + dem[iy + 1, ix] * (1 - fx) * fy
            + dem[iy + 1, ix + 1] * fx * fy
        )
        depth_m = d * mpp / np.sqrt(1 + xs ** 2)
        ys = horizon - (hh - ch) / depth_m * focal
        YS[i] = np.where(ok, ys, np.inf)
        CI[i] = np.round(py).astype(np.int32).clip(0, rows - 1) * cols + np.round(px).astype(np.int32).clip(0, cols - 1)
        HZ[i] = np.clip((d * mpp) / (v["dist_km"] * 1000 * 2.4), 0, 0.75)
    img = np.zeros((h, w, 3), np.float32)
    t = np.clip(np.arange(h) / max(horizon, 1), 0, 1)[:, None]
    img[:] = (SKY_TOP * (1 - t) + SKY_HOR * t)[:, None, :]
    haze_col = np.array([70, 92, 118], np.float32)
    colf = col.reshape(-1, 3)
    rowsidx = np.arange(h, dtype=np.float32) + 0.5
    for x in range(w):
        ym = np.minimum.accumulate(YS[:, x])  # non-increasing
        # first step whose running-min top is above row r
        k = np.searchsorted(-ym, -rowsidx, side="left")
        hit = k < ns
        kk = np.minimum(k, ns - 1)
        c = colf[CI[kk, x]]
        hz = HZ[kk][:, None]
        c = c * (1 - hz) + haze_col * hz
        img[hit, x] = c[hit]
    out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    if scale > 1:
        out = out.resize((W, H), Image.LANCZOS)
    out = out.filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
    PLATES.mkdir(parents=True, exist_ok=True)
    out.save(PLATES / f"{view}.jpg", quality=88)

    # Project key points to screen coordinates (1920x1080).
    def project(lat, lon, alt):
        ppx, ppy = latlon_to_px(lat, lon, x0, y0)
        vx, vy = ppx - cx, ppy - cy
        fwd = vx * dirx + vy * diry
        side = vx * right[0] + vy * right[1]
        sxp = w / 2 + side / fwd * focal
        syp = horizon - (alt - ch) / (fwd * mpp) * focal
        return [float(round(sxp / scale, 1)), float(round(syp / scale, 1))]

    def project_px(ppx, ppy, alt):
        vx, vy = ppx - cx, ppy - cy
        fwd = vx * dirx + vy * diry
        side = vx * right[0] + vy * right[1]
        return [round((w / 2 + side / fwd * focal) / scale, 1), round((horizon - (alt - ch) / (fwd * mpp) * focal) / scale, 1)]

    pts = {"summit": project_px(sx, sy, float(dem[int(sy), int(sx)]))}
    # Point on the summit ridge at ~8,150 m: the summit itself at DEM resolution.
    pts["ridge_8150"] = pts["summit"]
    # The C3-C4 band (6,800-7,450 m) on the normal-route side: the DEM cells between
    # those contours within the NE sector of the summit, as screen points (sparse).
    band = band_points(dem, x0, y0, 6800, 7450, sector=(0, 110))
    pts["band_c3c4"] = [project(la, lo, al) for la, lo, al in band]
    # A representative ~7,000 m point in that band (median screen position).
    b7 = band_points(dem, x0, y0, 6950, 7050, sector=(20, 90))
    p7 = [project(la, lo, al) for la, lo, al in b7]
    if p7:
        arr = np.array(p7)
        med = np.median(arr, axis=0)
        k = int(np.argmin(((arr - med) ** 2).sum(1)))
        pts["avalanche_7000"] = [float(p7[k][0]), float(p7[k][1])]
    # General "south side" direction: a point 1.2 km due south of the summit, 600 m lower.
    spx, spy = sx, sy + 1200 / mpp
    pts["south_hint"] = project_px(spx, spy, float(dem[int(spy), int(spx)]))
    meta = dict(
        view=view,
        camera=v,
        dem="AWS Terrain Tiles (terrarium), zoom %d, ~%.0f m/px" % (Z, mpp),
        points=pts,
    )
    (PLATES / f"{view}.json").write_text(json.dumps(meta, indent=1))
    print("wrote", PLATES / f"{view}.jpg", "summit at", pts["summit"], "7000 at", pts.get("avalanche_7000"))


def summit_px(dem, x0, y0, r=40):
    c, rr = latlon_to_px(*SUMMIT, x0, y0)
    c, rr = int(round(c)), int(round(rr))
    win = dem[rr - r : rr + r, c - r : c + r]
    j, i = np.unravel_index(win.argmax(), win.shape)
    return float(c - r + i), float(rr - r + j)


def dem_at(dem, lat, lon, x0, y0):
    c, r = latlon_to_px(lat, lon, x0, y0)
    return dem[int(round(r)), int(round(c))]


def band_points(dem, x0, y0, lo, hi, sector=(0, 360), step=6):
    sc, sr = summit_px(dem, x0, y0)
    rr, cc = np.mgrid[0 : dem.shape[0] : step, 0 : dem.shape[1] : step]
    hh = dem[rr, cc]
    ang = (np.degrees(np.arctan2(cc - sc, -(rr - sr))) + 360) % 360  # bearing from summit
    dist = np.hypot(cc - sc, rr - sr)
    m = (hh >= lo) & (hh <= hi) & (ang >= sector[0]) & (ang <= sector[1]) & (dist < 400)
    out = []
    n = 2 ** Z * 256
    for r, c, a in zip(rr[m], cc[m], hh[m]):
        lon = (x0 * 256 + c) / n * 360 - 180
        yy = (y0 * 256 + r) / n
        lat = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * yy))))
        out.append((lat, lon, float(a)))
    return out


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "fetch"
    if cmd == "fetch":
        fetch()
    elif cmd == "render":
        render(sys.argv[2] if len(sys.argv) > 2 else "split", int(sys.argv[3]) if len(sys.argv) > 3 else 1)


# ---------------------------------------------------------------------------
# Top-down shaded relief (the plate the split map and route map tilt in 3D).
#   python scripts/terrain_manaslu.py relief
# -> relief.jpg (colour relief + faint 250 m contours), band_c3c4.png (alpha layer:
#    6,800-7,450 m on the normal-route side, NE of the summit), relief.json (pixel
#    coordinates of the summit and band centroid in the plate, metres per plate pixel).
# ---------------------------------------------------------------------------
COP = CACHE / "cop_N28_E084.tif"  # Copernicus DEM GLO-30, tile N28 E084 (AWS open data)


def cop_crop(half_km: float, pm: float):
    """Square-pixel crop (pm metres/px) of the Copernicus tile centred on the summit."""
    from scipy.ndimage import zoom

    a = np.asarray(Image.open(COP)).astype(np.float32)
    dy = 1 / 3600 * 111320.0
    dx = dy * math.cos(math.radians(SUMMIT[0]))
    r = int(round((29 - SUMMIT[0]) * 3600))
    c = int(round((SUMMIT[1] - 84) * 3600))
    w = a[r - 15 : r + 15, c - 15 : c + 15]
    j, i = np.unravel_index(w.argmax(), w.shape)
    r, c = r - 15 + j, c - 15 + i  # snap to the DEM's highest cell
    hr, hc = int(half_km * 1000 / dy), int(half_km * 1000 / dx)
    crop = a[r - hr : r + hr, c - hc : c + hc]
    z = zoom(crop, (dy / pm, dx / pm), order=3)
    return z, pm, hc * dx / pm, hr * dy / pm


def relief(half_km: float = 7.5, up: int = 3) -> None:
    from scipy.ndimage import gaussian_filter, zoom

    # Copernicus GLO-30 (no SRTM void-fill plateaus near the summit).
    d, pm, scx, scy = cop_crop(half_km, pm=7.5 / up * 2)
    c0 = r0 = 0
    sx, sy = scx, scy
    up = 1
    gy, gx = np.gradient(d, pm)
    sun_az, sun_el = math.radians(315), math.radians(38)  # cartographic NW light
    lx, ly, lz = math.sin(sun_az) * math.cos(sun_el), -math.cos(sun_az) * math.cos(sun_el), math.sin(sun_el)
    nz = 1 / np.sqrt(gx ** 2 + gy ** 2 + 1)
    shade = np.clip((-gx * lx - gy * ly + lz) * nz, 0, 1)
    # Multi-directional softening (second light from the SE, weaker).
    l2 = (math.sin(math.radians(135)) * 0.7, -math.cos(math.radians(135)) * 0.7, 0.7)
    shade2 = np.clip((-gx * l2[0] - gy * l2[1] + l2[2]) * nz, 0, 1)
    sh = 0.75 * shade + 0.25 * shade2
    t = np.clip((d - 3500) / (8000 - 3500), 0, 1)[..., None]
    low = np.array([14, 26, 42], np.float32)
    mid = np.array([58, 86, 116], np.float32)
    high = np.array([226, 236, 245], np.float32)
    base = np.where(t < 0.45, low + (mid - low) * (t / 0.45), mid + (high - mid) * ((t - 0.45) / 0.55))
    img = base * (0.18 + 0.95 * sh[..., None] ** 1.1)
    # Faint contours every 250 m, stronger every 1,000 m.
    frac = (d % 250) / 250
    edge = np.minimum(frac, 1 - frac) * 250 / (np.hypot(gx, gy) * pm + 1e-3)
    line = np.clip(1 - edge / 1.2, 0, 1)
    major = ((d % 1000) < 250) | ((d % 1000) > 750)
    img = img * (1 - 0.10 * line[..., None]) + np.array([200, 225, 245]) * (0.06 * line * (1 + major))[..., None]
    img = np.clip(img, 0, 255).astype(np.uint8)
    PLATES.mkdir(parents=True, exist_ok=True)
    Image.fromarray(img).save(PLATES / "relief.jpg", quality=88)
    # Band layer.
    hh, ww = d.shape
    yy, xx = np.mgrid[0:hh, 0:ww]
    scx, scy = (sx - c0) * up, (sy - r0) * up
    bearing = (np.degrees(np.arctan2(xx - scx, -(yy - scy))) + 360) % 360
    inband = np.clip((d - 6800) / 40, 0, 1) * np.clip((7450 - d) / 40, 0, 1)
    sector = np.clip((bearing - 0) / 15, 0, 1) * np.clip((120 - bearing) / 15, 0, 1)
    near = np.clip((2600 - np.hypot(xx - scx, yy - scy) * pm) / 600, 0, 1)
    a = gaussian_filter(inband * sector * near, 6)
    rgba = np.zeros((hh, ww, 4), np.uint8)
    rgba[..., :3] = (143, 195, 232)
    rgba[..., 3] = np.clip(a * 255, 0, 255).astype(np.uint8)
    Image.fromarray(rgba).save(PLATES / "band_c3c4.png", optimize=True)
    m = a > 0.5
    cy_b, cx_b = (float(yy[m].mean()), float(xx[m].mean())) if m.any() else (scy, scx)
    # ~7,000 m point nearest the band centroid.
    mask7 = (np.abs(d - 7000) < 30) & (a > 0.5)
    if mask7.any():
        dd = (yy[mask7] - cy_b) ** 2 + (xx[mask7] - cx_b) ** 2
        k = int(np.argmin(dd))
        p7 = [float(xx[mask7][k]), float(yy[mask7][k])]
    else:
        p7 = [cx_b, cy_b]
    meta = dict(
        size=[ww, hh],
        metres_per_px=pm,
        summit=[float(scx), float(scy)],
        summit_dem_m=float(d[int(scy), int(scx)]),
        band_centroid=[cx_b, cy_b],
        avalanche_7000=p7,
        north="up",
        dem="Copernicus DEM GLO-30 (ESA/Airbus, AWS open data); %.1f km square around the summit" % (2 * half_km),
    )
    (PLATES / "relief.json").write_text(json.dumps(meta, indent=1))
    print(meta)


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "relief":
    relief()
