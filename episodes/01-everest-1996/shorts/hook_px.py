"""Measure the hook headline type size in review stills: rows/cols of amber+red fill pixels in the top band, cap height
of the first line / 0.727 (Inter cap height) = font px.  python hook_px.py <reviewDir> [t=01.0]"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
d = Path(sys.argv[1]); t = sys.argv[2] if len(sys.argv) > 2 else "01.0"
for f in sorted(d.glob(f"Ep01-Short-*_t{t}.png")):
    a = np.asarray(Image.open(f).convert("RGB")).astype(int)[330:900]
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    col = (r > 200) & (b < 110) & (g < 200) & (r - b > 120)
    rows = np.where(col.sum(1) > 6)[0]
    runs, start = [], rows[0]
    for i in range(1, len(rows)):
        if rows[i] != rows[i - 1] + 1:
            runs.append((start, rows[i - 1])); start = rows[i]
    runs.append((start, rows[-1]))
    runs = [x for x in runs if x[1] - x[0] > 40]
    cols = np.where(col.any(0))[0]
    print(f.stem, "lines", len(runs), "cap px", [x[1] - x[0] + 1 for x in runs], "font px ~",
          [round((x[1] - x[0] + 1) / 0.727) for x in runs], "x", cols.min(), "-", cols.max(), "y", runs[0][0] + 330, "-", runs[-1][1] + 330)
# hook block extent (headline + sub-line): rows where the text layers change the frame, below the pill/tag rows
for f in sorted(d.glob(f"Ep01-Short-*_t{t}.png")):
    a = np.asarray(Image.open(f).convert("RGB")).astype(int)
    b = np.asarray(Image.open(f.with_name(f.stem + "_bg.png")).convert("RGB")).astype(int)
    diff = (np.abs(a - b).sum(2) > 60)[:1150]
    rows = np.where(diff[:, 24:1056].sum(1) > 20)[0]
    rows = rows[rows > 346]
    bot = rows.max() if len(rows) else 0
    print(f.stem, f"hook block bottom y={bot} ({bot / 1920 * 100:.1f} % of frame height)")
