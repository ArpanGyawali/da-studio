#!/usr/bin/env python3
"""Text contrast check for the Shorts review stills (remotion/scripts/review-shorts.mjs).

    /data/gpfs/projects/punim0406/anaconda3/envs/node22/bin/python contrast_check.py <reviewDir>

For every still pair <id>_t<sec>.png (with text) and <id>_t<sec>_bg.png (same frame, no text):
  1. text regions = pixels the text layers changed (|with - without| > 24), dilated, split into
     connected components (each one is a caption box, chip, title line group, card...); regions
     whose change is weak and diffuse (video-decode noise, a full-frame dimming overlay) are skipped;
  2. inside each region, the glyphs are the pixels the text changed most AND that stand apart in
     luminance: Otsu on the with-text luminance splits the region into two classes, and the class
     that differs more from the no-text frame is the glyph class;
  3. WCAG contrast ratio = (L_glyph + 0.05) / (L_surround + 0.05) (or inverse), from the median
     relative luminance of the glyph class and of the rest of the region (chip, box, scrimmed
     picture, shadow);
  4. pass: >= 4.5 for small text, >= 3.0 for large text (glyph rows >= 60 px tall, i.e. >= ~84 px type).
Writes <reviewDir>/contrast_report.json and prints failures (with the region box) and a summary.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage


def rel_lum(rgb):
    c = rgb / 255.0
    c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


def otsu(v):
    hist, edges = np.histogram(v, bins=64)
    w = hist.cumsum()
    m = (hist * (edges[:-1] + edges[1:]) / 2).cumsum()
    tot_w, tot_m = w[-1], m[-1]
    best, thr = -1, edges[32]
    for i in range(1, 63):
        w0, w1 = w[i], tot_w - w[i]
        if w0 == 0 or w1 == 0:
            continue
        m0, m1 = m[i] / w0, (tot_m - m[i]) / w1
        b = w0 * w1 * (m0 - m1) ** 2
        if b > best:
            best, thr = b, edges[i + 1]
    return thr


def check(a_path, b_path):
    a = np.asarray(Image.open(a_path).convert("RGB")).astype(float)
    b = np.asarray(Image.open(b_path).convert("RGB")).astype(float)
    diff = np.abs(a - b).sum(axis=2)
    mask = ndimage.binary_dilation(diff > 24, iterations=6)
    lab, n = ndimage.label(mask)
    la = rel_lum(a)
    out = []
    for i, sl in enumerate(ndimage.find_objects(lab), start=1):
        reg = lab[sl] == i
        if reg.sum() < 1500:
            continue
        L = la[sl][reg]
        d = diff[sl][reg]
        t = otsu(L)
        hi, lo = L > t, L <= t
        if hi.sum() < 50 or lo.sum() < 50:
            continue
        glyph_hi = d[hi].mean() >= d[lo].mean()
        # not text: decoder noise or a full-frame dimming overlay (weak, diffuse change)
        if (d > 120).sum() < 200 or max(d[hi].mean(), d[lo].mean()) < 60:
            continue
        g, s = (L[hi], L[lo]) if glyph_hi else (L[lo], L[hi])
        lg, ls = np.median(g), np.median(s)
        ratio = (max(lg, ls) + 0.05) / (min(lg, ls) + 0.05)
        # glyph height: rows of the region that contain glyph pixels
        gmask = np.zeros(reg.shape, bool)
        gm = (la[sl] > t) if glyph_hi else (la[sl] <= t)
        gmask = reg & gm
        rows = np.where(gmask.any(axis=1))[0]
        h = int(rows[-1] - rows[0] + 1) if len(rows) else 0
        large = h >= 60 and gmask.sum() > 4000
        need = 3.0 if large else 4.5
        out.append({"box": [sl[1].start, sl[0].start, sl[1].stop, sl[0].stop], "ratio": round(float(ratio), 2),
                    "need": need, "pass": bool(ratio >= need), "glyph_lum": round(float(lg), 3),
                    "surround_lum": round(float(ls), 3)})
    return out


def main():
    d = Path(sys.argv[1])
    times = json.load(open(d / "review_times.json")) if (d / "review_times.json").exists() else {}
    report, fails, total = {}, 0, 0
    for a in sorted(d.glob("Ep01-Short-*_t*.png")):
        if a.stem.endswith("_bg"):
            continue
        b = a.with_name(a.stem + "_bg.png")
        if not b.exists():
            continue
        regs = check(a, b)
        report[a.stem] = regs
        for r in regs:
            total += 1
            if not r["pass"]:
                fails += 1
                sid, t = a.stem.split("_t")
                what = times.get(sid, {}).get(f"{float(t):.1f}", [])
                print(f"FAIL {a.stem} box={r['box']} ratio={r['ratio']} need={r['need']}  ({'; '.join(what)})")
    (d / "contrast_report.json").write_text(json.dumps(report, indent=1) + "\n")
    print(f"{total} text regions checked on {len(report)} frames, {fails} below the WCAG threshold")


if __name__ == "__main__":
    main()
