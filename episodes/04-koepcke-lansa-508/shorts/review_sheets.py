"""Contact sheet per Short from the review stills, each tile labelled with its time and the EDL shot under it.

python review_sheets.py <stills_dir>   -> <stills_dir>/sheet_<id>.jpg
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
EDL = json.loads((HERE.parent / "edit/edl.json").read_text(encoding="utf-8"))
d = Path(sys.argv[1])
COLS = 8


def shot_at(prog: float) -> str:
    for s in EDL["shots"]:
        if s["start"] <= prog < s["end"]:
            return f"{s['id']} {s['kind'][:4]}"
    return "?"


for tl_path in sorted((HERE / "timelines").glob("*.json")):
    tl = json.loads(tl_path.read_text(encoding="utf-8"))
    files = sorted(d.glob(f"{tl['id']}_*.jpg"))
    if not files:
        continue
    im0 = Image.open(files[0])
    w, h = im0.size
    rows = (len(files) + COLS - 1) // COLS
    sheet = Image.new("RGB", (COLS * w, rows * (h + 22)), "black")
    dr = ImageDraw.Draw(sheet)
    font = ImageFont.load_default()
    for i, f in enumerate(files):
        t = int(f.stem.split("_")[-1]) / 10
        seg = next((s for s in tl["segments"] if s["t0"] <= t < s["t0"] + s["dur"]), tl["segments"][-1])
        prog = seg["from"] + (t - seg["t0"])
        x, y = (i % COLS) * w, (i // COLS) * (h + 22)
        sheet.paste(Image.open(f), (x, y + 22))
        dr.text((x + 4, y + 4), f"{t:.1f}s  p{prog:.1f}  {shot_at(prog)}", fill="yellow", font=font)
    sheet.save(d / f"sheet_{tl['id']}.jpg", quality=80)
    print(d / f"sheet_{tl['id']}.jpg")
