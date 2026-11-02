"""Per-Short review sheets from review-shorts.mjs stills: row pairs of the upload look and the Shorts-UI preview,
each frame labelled with its time and what is on screen (review_times.json).
    /data/gpfs/projects/punim0406/anaconda3/envs/node22/bin/python review_sheets.py <reviewDir>
Writes <reviewDir>/<id>_review.jpg.
"""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

d = Path(sys.argv[1])
times = json.load(open(d / "review_times.json"))
W, H, COLS = 270, 480, 8
try:
    font = ImageFont.truetype("DejaVuSans-Bold.ttf", 15)
except OSError:
    font = ImageFont.load_default()
for sid, ts in times.items():
    keys = sorted(ts, key=float)
    rows = -(-len(keys) // COLS)
    sheet = Image.new("RGB", (COLS * (W + 6), rows * 2 * (H + 46)), "white")
    dr = ImageDraw.Draw(sheet)
    for i, t in enumerate(keys):
        col, row = i % COLS, i // COLS
        tag = f"{sid}_t{float(t):04.1f}"
        for k, suf in enumerate(["", "_ui"]):
            f = d / f"{tag}{suf}.{'png' if suf == '' else 'jpg'}"
            if not f.exists():
                continue
            x, y = col * (W + 6), (row * 2 + k) * (H + 46)
            sheet.paste(Image.open(f).convert("RGB").resize((W, H)), (x, y + 44))
            label = f"{t}s{' UI' if suf else ''}: " + "; ".join(ts[t])
            dr.text((x + 3, y + 2), label[:34], fill="black", font=font)
            dr.text((x + 3, y + 22), label[34:68], fill="black", font=font)
    sheet.save(d / f"{sid}_review.jpg", quality=85)
    print(d / f"{sid}_review.jpg", len(keys), "frames")
