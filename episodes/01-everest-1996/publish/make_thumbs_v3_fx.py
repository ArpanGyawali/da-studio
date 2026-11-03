"""Thumbnails v3 (episode 01): raster effects that must sit exactly on a photographed surface.

Writes RGBA PNGs to remotion/public/episodes/01/thumbs/v3fx/ (read by remotion/src/Thumbs/ThumbsV3.tsx).

Watch dial (watch_gemini.jpg, AI-generated, 2752x1536). The watch is photographed at an angle, so the
dial is a perspective-projected circle: screen-vertical 30 degrees is NOT 1 o'clock. We fit a homography
H (dial plane -> image) to the 12 printed hour markers (unit circle, 12 at the top, x to 3 o'clock),
RMS error about 5 px on a ~700 px dial, and draw everything in the dial's own plane:
  - the "late" wedge: from the 1 PM index radius clockwise to the hour hand (the hands are NOT repainted;
    dark hand pixels are cut out of the wedge so the hands stay on top);
  - for the "fusion" cover, a glass fracture running from near the pivot out through the 1 PM index:
    it IS the wedge's 1 PM edge.
Measured hands (fit frame, deg from the fit's "12"): short wide hand ~30, thin hand 35, long hand 48.
Creator's reading (3 Nov 2026): the fit's "12" marker is the 1 PM index and the short wide hand is the
hour hand at 2:10, so the wedge covers fit 0 -> 30 deg (1 PM -> hour hand, clockwise).

Run (node22 env):  python episodes/01-everest-1996/publish/make_thumbs_v3_fx.py
"""

import json
import math
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

REPO = Path(__file__).resolve().parents[3]
THUMBS = REPO / "remotion/public/episodes/01/thumbs"
OUT = THUMBS / "v3fx"

# Hour-marker centres measured on watch_gemini.jpg (source px); fitted below.
MARKERS = {
    12: (1360, 465), 1: (1539, 501), 2: (1680, 605), 3: (1763, 741), 4: (1730, 870),
    5: (1618, 968), 6: (1458, 1005), 7: (1287.3, 969.9), 8: (1141.8, 873.9), 9: (1050, 738),
    10: (1075, 595), 11: (1181.4, 488.3),
}
CROP = (940, 380, 1890, 1080)  # dial region written out (source px)
SS = 4  # supersampling for anti-aliased drawing
# Dial reading (creator's correction, 3 Nov 2026 pass 2): the dial is printed rotated, so the marker the
# fit labels "12" is the creator's 1 PM index and the short wide hand (fit angle ~30 deg) is the hour hand
# at 2:10. Angles below stay in the fit's frame ("12" = 0 deg). The wedge runs CLOCKWISE from the 1 PM index
# to the hour hand: fit 0 -> 30 deg.
WEDGE_FROM, WEDGE_TO = 0.0, 30.0  # dial degrees (fit frame): 1 PM index -> hour hand centreline


def fit_h():
    rows = []
    for h, (x, y) in MARKERS.items():
        a = math.radians(h * 30)
        X, Y = math.sin(a), -math.cos(a)
        rows += [[X, Y, 1, 0, 0, 0, -x * X, -x * Y, -x], [0, 0, 0, X, Y, 1, -y * X, -y * Y, -y]]
    _, _, vt = np.linalg.svd(np.array(rows, float))
    H = vt[-1].reshape(3, 3)
    return H / H[2, 2]


H = fit_h()


def P(deg, r):
    """Dial polar (deg from 12 clockwise, radius in marker-ring units) -> crop px * SS."""
    a = math.radians(deg)
    v = H @ np.array([math.sin(a) * r, -math.cos(a) * r, 1.0])
    return ((v[0] / v[2] - CROP[0]) * SS, (v[1] / v[2] - CROP[1]) * SS)


def src(deg, r):
    a = math.radians(deg)
    v = H @ np.array([math.sin(a) * r, -math.cos(a) * r, 1.0])
    return [round(float(v[0] / v[2]), 1), round(float(v[1] / v[2]), 1)]


def wedge_layer(r_out=1.08):
    w, h = CROP[2] - CROP[0], CROP[3] - CROP[1]
    img = Image.new("L", (w * SS, h * SS), 0)
    d = ImageDraw.Draw(img)
    pts = [P(0, 0)] + [P(WEDGE_FROM + (WEDGE_TO - WEDGE_FROM) * t / 40, r_out) for t in range(41)]
    d.polygon(pts, fill=255)
    a = img.resize((w, h), Image.LANCZOS)
    # Radial falloff: stronger near the rim (the "time" piles up at the edge), lighter at the hub.
    yy, xx = np.mgrid[0:h, 0:w]
    Hi = np.linalg.inv(H)
    v = np.tensordot(Hi, np.stack([xx + CROP[0], yy + CROP[1], np.ones_like(xx)]), axes=1)
    rr = np.hypot(v[0] / v[2], v[1] / v[2])
    fall = np.clip(0.55 + 0.45 * rr, 0, 1)
    # Keep the hands (and hub) on top: cut dark pixels out of the wedge.
    lum = np.asarray(Image.open(THUMBS / "watch_gemini.jpg").convert("L").crop(CROP), float)
    hand = np.clip((lum - 70) / 70, 0, 1)  # 0 on the black hands, 1 on the white dial
    alpha = np.asarray(a, float) / 255 * fall * hand
    return alpha


def fill_rgba(alpha, rgb, opacity):
    h, w = alpha.shape
    out = np.zeros((h, w, 4), np.uint8)
    out[..., 0], out[..., 1], out[..., 2] = rgb
    out[..., 3] = np.clip(alpha * opacity * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def edge_line(deg, r0, r1, width, rgb, alpha=255):
    w, h = CROP[2] - CROP[0], CROP[3] - CROP[1]
    img = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.line([P(deg, r0), P(deg, r1)], fill=rgb + (alpha,), width=int(width * SS))
    return img.resize((w, h), Image.LANCZOS)


def fracture(seed=7):
    """A glass fracture along the 1 PM radius (r 0.12 -> 1.17), readable at phone size: a bright white
    core with a thin dark edge (so it reads on the white dial), a few tapered branches and a soft
    refraction highlight. It is the wedge's 1 PM edge; no other cracks. Never drawn over the hands."""
    rnd = random.Random(seed)
    w, h = CROP[2] - CROP[0], CROP[3] - CROP[1]
    pts, r = [(WEDGE_FROM, 0.12)], 0.12
    while r < 1.12:
        r += rnd.uniform(0.04, 0.075)
        pts.append((WEDGE_FROM + rnd.uniform(-0.8, 0.8) * (0.6 + r) * (1 if r < 0.9 else 0.5), r))
    pts.append((WEDGE_FROM - 0.3, 1.18))
    main = [P(a, r) for a, r in pts]
    branches = []  # (polyline, width scale): short tapered branches leaving the main line at 25-45 deg

    def Pc(X, Y):
        v = H @ np.array([X, Y, 1.0])
        return ((v[0] / v[2] - CROP[0]) * SS, (v[1] / v[2] - CROP[1]) * SS)

    for i, sgn in ((4, 1), (7, -1), (10, 1), (13, -1)):
        if i >= len(pts) - 2:
            continue
        a0, r0 = pts[i]
        th = math.radians(a0)
        X, Y = math.sin(th) * r0, -math.cos(th) * r0
        seg = [Pc(X, Y)]
        ang = th + sgn * math.radians(rnd.uniform(25, 45))
        for k in range(2):
            L = rnd.uniform(0.045, 0.075) * (1 if k == 0 else 0.7)
            X, Y = X + math.sin(ang) * L, Y - math.cos(ang) * L
            seg.append(Pc(X, Y))
            ang += sgn * math.radians(rnd.uniform(-12, 18))
        branches.append((seg, 1.0))
    big = (w * SS, h * SS)

    def draw(layer, dx, dy, rgba, wmain, wbr):
        d = ImageDraw.Draw(layer)
        d.line([(x + dx, y + dy) for x, y in main], fill=rgba, width=int(wmain * SS), joint="curve")
        for seg, k in branches:
            d.line([(x + dx, y + dy) for x, y in seg], fill=rgba[:3] + (int(rgba[3] * (0.85 if k == 1 else 0.7)),),
                   width=max(1, int(wbr * k * SS)), joint="curve")

    shade = Image.new("RGBA", big, (0, 0, 0, 0))
    draw(shade, 2.5 * SS, 4 * SS, (10, 14, 24, 180), 9, 6)
    shade = shade.filter(ImageFilter.GaussianBlur(3 * SS))
    edge = Image.new("RGBA", big, (0, 0, 0, 0))
    draw(edge, 0, 0, (16, 20, 32, 240), 11, 7.5)
    glow = Image.new("RGBA", big, (0, 0, 0, 0))
    draw(glow, 0, 0, (200, 235, 255, 210), 18, 11)
    glow = glow.filter(ImageFilter.GaussianBlur(5 * SS))
    core = Image.new("RGBA", big, (0, 0, 0, 0))
    draw(core, 0, 0, (255, 255, 255, 255), 5.5, 3.6)
    spec = Image.new("RGBA", big, (0, 0, 0, 0))  # refraction: a cyan-white sliver offset to one side
    d = ImageDraw.Draw(spec)
    d.line([(x - 4 * SS, y - 2 * SS) for x, y in main[2:-3]], fill=(190, 240, 255, 120), width=int(1.6 * SS), joint="curve")
    out = Image.new("RGBA", big, (0, 0, 0, 0))
    for layer in (shade, glow, edge, core, spec):
        out = Image.alpha_composite(out, layer)
    out = out.resize((w, h), Image.LANCZOS)
    # keep the hands on top: no crack over dark hand pixels
    lum = np.asarray(Image.open(THUMBS / "watch_gemini.jpg").convert("L").crop(CROP), float)
    keep = np.clip((lum - 70) / 70, 0, 1)
    a = np.asarray(out, float)
    a[..., 3] *= keep
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    alpha = wedge_layer()
    wedge = fill_rgba(alpha, (255, 52, 40), 0.62)
    # Soft red glow just inside the wedge (depth), plus a crisp rule edge on the 1 o'clock radius.
    glow = fill_rgba(np.asarray(Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10)), float) / 255,
                     (255, 70, 50), 0.35)
    base = Image.alpha_composite(glow, wedge)

    rule_edge = edge_line(WEDGE_FROM, 0.12, 1.12, 4, (255, 74, 61))
    wedge_only = Image.alpha_composite(base, rule_edge)
    wedge_only.save(OUT / "watch_wedge.png")

    fusion = Image.alpha_composite(base, fracture())
    fusion.save(OUT / "watch_fusion.png")

    anchors = {
        "crop": CROP,
        "pivot": src(0, 0),
        "one_in": src(WEDGE_FROM, 0.9),
        "one_out": src(WEDGE_FROM, 1.1),
        "one_label": src(WEDGE_FROM, 1.32),
        "arc_mid": src((WEDGE_FROM + WEDGE_TO) / 2, 1.06),
        "arc_from": src(WEDGE_FROM, 1.06),
        "arc_to": src(WEDGE_TO, 1.06),
        "H": H.tolist(),
    }
    (OUT / "watch_anchors.json").write_text(json.dumps(anchors, indent=1))
    print(json.dumps({k: v for k, v in anchors.items() if k != "H"}))


if __name__ == "__main__":
    main()
