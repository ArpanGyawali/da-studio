"""Size fit (<2 MB) and contact sheet for thumbnails v3: full-size row + small-size checks (TV/phone feed sizes).

Long: full (640 wide), 246x138 (suggested-video card), 160x90 (phone feed worst case).
Shorts: 270x480 (Shorts shelf), 1:1 centre crop, 16:9 centre crop (search/channel page).
Run (node22 env): python episodes/01-everest-1996/publish/make_contact_sheet_v3.py
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parents[3]
D = REPO / "renders/01-everest-1996/thumbs_v3"
LONG = ["Thumb3-A-seventy", "Thumb3-B-wait", "Thumb3-C-toolate"]
SHORT = ["ShortCover3-rule-wedge", "ShortCover3-rule-fusion", "ShortCover3-tanks",
         "ShortCover3-leftfordead", "ShortCover3-lopsang"]
BG, FG, PAD = (18, 20, 26), (220, 225, 232), 24
try:
    FONT = ImageFont.truetype("DejaVuSans-Bold.ttf", 20)
except OSError:
    FONT = ImageFont.load_default()


def fit_size(limit=1.95e6):
    """YouTube's cap is 2 MB. Photo PNGs at 1080x1920 run ~3 MB, so those are re-saved as a
    256-colour palette PNG (octree + Floyd-Steinberg; the dither hides in the grain layer)."""
    for p in [*(D / f"{n}.png" for n in LONG + SHORT)]:
        if p.stat().st_size > limit:
            im = Image.open(p).convert("RGB")
            q = im.quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.FLOYDSTEINBERG)
            q.save(p, optimize=True)


def main():
    fit_size()
    W = 3 * 640 + 4 * PAD
    rows_h = 40 + 360 + PAD + 138 + 24 + 40 + 480 + PAD + 270 + PAD + 152 + 40
    sheet = Image.new("RGB", (max(W, 5 * 290 + 6 * PAD), rows_h), BG)
    d = ImageDraw.Draw(sheet)
    y = 10
    d.text((PAD, y), "LONG (Test & Compare): full / 246x138 / 160x90", fill=FG, font=FONT)
    y += 30
    for i, n in enumerate(LONG):
        im = Image.open(D / f"{n}.png").convert("RGB")
        x = PAD + i * (640 + PAD)
        sheet.paste(im.resize((640, 360), Image.LANCZOS), (x, y))
        d.text((x, y + 362), n, fill=FG, font=FONT)
        sheet.paste(im.resize((246, 138), Image.LANCZOS), (x, y + 360 + PAD + 10))
        sheet.paste(im.resize((160, 90), Image.LANCZOS), (x + 246 + PAD, y + 360 + PAD + 10))
    y += 360 + PAD + 138 + 24
    d.text((PAD, y), "SHORTS covers: 270x480 / 1:1 centre crop (270) / 16:9 centre crop (270x152)", fill=FG, font=FONT)
    y += 34
    for i, n in enumerate(SHORT):
        im = Image.open(D / f"{n}.png").convert("RGB")
        x = PAD + i * (290 + PAD)
        sheet.paste(im.resize((270, 480), Image.LANCZOS), (x, y))
        sq = im.crop((0, 420, 1080, 1500)).resize((270, 270), Image.LANCZOS)
        sheet.paste(sq, (x, y + 480 + PAD))
        wide = im.crop((0, 657, 1080, 1264)).resize((270, 152), Image.LANCZOS)
        sheet.paste(wide, (x, y + 480 + PAD + 270 + PAD))
        d.text((x, y + 480 + 2 * PAD + 270 + 152 + 4), n.replace("ShortCover3-", ""), fill=FG, font=FONT)
    sheet.save(D / "contact_sheet.png", optimize=True)
    for p in sorted(D.glob("*.png")):
        print(f"{p.name}: {p.stat().st_size / 1e6:.2f} MB, {Image.open(p).size}")


if __name__ == "__main__":
    main()
