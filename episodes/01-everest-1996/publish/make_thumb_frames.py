"""Extract the hero frames for the v2 thumbnails / Shorts covers from the episode's own Veo clips.

Writes JPGs to remotion/public/episodes/01/thumbs/ (read by remotion/src/Thumbs/Thumbs.tsx).

The wristwatch clip (AI_CLIP_4) was meant to show 2:10 but its dial is ambiguous (the short hand sits
nearer 1 than 2, so a still reads "1:10"). `watch_210.jpg` repaints the dial face only (ticks + hands at
exactly 2:10 in the clip's own perspective) and puts the clip's frost back on top with a "lighten" blend.
It stays an AI reconstruction of a watch; nothing about the event changes.

Run (node22 env):  python episodes/01-everest-1996/publish/make_thumb_frames.py
"""

import math
import subprocess
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

REPO = Path(__file__).resolve().parents[3]
FLOW = REPO / "episodes/01-everest-1996/flow"
OUT = REPO / "remotion/public/episodes/01/thumbs"
FF = (
    "/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/"
    "imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2"
)

# clip id -> (time in s, output name)
FRAMES = {
    "4": (4.5, "watch_raw.jpg"),
    "59A": (7.5, "storm_summit.jpg"),
    "45A": (3.2, "night_huddle.jpg"),
    "18B": (5.5, "two_on_slope.jpg"),
    "OXYGEN_BOTTLES": (0.5, "oxygen_bottles.jpg"),
    "52": (5.5, "shredded_tent.jpg"),
}


def grab(clip: str, t: float, name: str) -> Path:
    out = OUT / name
    subprocess.run(
        [FF, "-v", "error", "-y", "-ss", str(t), "-i", str(FLOW / f"AI_CLIP_{clip}.mp4"),
         "-frames:v", "1", "-q:v", "2", str(out)],
        check=True,
    )
    return out


# Dial geometry of AI_CLIP_4 at 4.5 s, measured on the frame (source px):
# centre = hand pivot; R3 = vector to the outer end of the 3 o'clock tick; R6 = to the 6 o'clock tick.
C = (1047.0, 580.0)
R3 = (265.0, 23.0)
R6 = (25.0, 198.0)
SS = 3  # supersampling


def pt(r: float, deg: float, off: float = 0.0):
    """Point at radius r (1 = outer tick end) and clock angle deg (0 = 12, clockwise)."""
    a = math.radians(deg)
    # (s, w) = (toward 3 o'clock, toward 12 o'clock) in the unit dial; off = sideways offset.
    s_, w_ = math.sin(a) * r + math.cos(a) * off, math.cos(a) * r - math.sin(a) * off
    x = C[0] + s_ * R3[0] - w_ * R6[0]
    y = C[1] + s_ * R3[1] - w_ * R6[1]
    return (x * SS, y * SS)


def quad(r0: float, r1: float, deg: float, w0: float, w1: float):
    return [pt(r0, deg, -w0), pt(r1, deg, -w1), pt(r1, deg, w1), pt(r0, deg, w0)]


def fix_watch(src: Path) -> None:
    base = Image.open(src).convert("RGB")
    W, H = base.size
    big = base.resize((W * SS, H * SS), Image.LANCZOS)
    face = big.copy()
    d = ImageDraw.Draw(face)
    # Dial face patch out to r 1.05 (covers the old ticks and the old hands).
    ring = [pt(1.05, a) for a in range(0, 360, 2)]
    mask = Image.new("L", big.size, 0)
    ImageDraw.Draw(mask).polygon(ring, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(2 * SS))
    flat = Image.new("RGB", big.size, (227, 229, 234))
    # gentle shading: darker toward the upper right (as the clip's crystal reflection)
    shade = Image.new("L", big.size, 0)
    ImageDraw.Draw(shade).polygon([pt(1.05, a) for a in range(-10, 120, 2)] + [pt(0.55, a) for a in range(120, -10, -2)], fill=18)
    shade = shade.filter(ImageFilter.GaussianBlur(40 * SS))
    flat = ImageChops.subtract(flat, Image.merge("RGB", (shade, shade, shade)))
    face.paste(flat, (0, 0), mask)
    # Frost back on top (only the bright crystals survive "lighten").
    # Only the bright crystals come back (luma > 238), so no ghost of the old hands survives.
    frost = big.convert("L").point(lambda v: 255 if v > 238 else 0).filter(ImageFilter.GaussianBlur(1.5))
    face = Image.composite(big, face, ImageChops.multiply(frost, mask))
    d = ImageDraw.Draw(face)
    ink = (28, 33, 41)
    # Ticks go on after the frost pass (lighten would erase them); a few crystals sit on top again below.
    for m in range(60):
        deg = m * 6
        if m % 5 == 0:
            w = 0.03 if m == 0 else 0.022
            d.polygon(quad(0.77, 1.0, deg, w, w), fill=ink)
        else:
            d.polygon(quad(0.92, 1.0, deg, 0.006, 0.006), fill=ink)
    # Hands at 2:10: hour = 65 deg, minute = 60 deg. Soft shadow first.
    shadow = Image.new("L", big.size, 0)
    sd = ImageDraw.Draw(shadow)
    hour = quad(-0.12, 0.52, 65, 0.045, 0.02)
    minute = quad(-0.16, 0.86, 60, 0.03, 0.012)
    sd.polygon([(x + 10 * SS, y + 12 * SS) for x, y in hour], fill=120)
    sd.polygon([(x + 10 * SS, y + 12 * SS) for x, y in minute], fill=120)
    shadow = shadow.filter(ImageFilter.GaussianBlur(5 * SS))
    face = Image.composite(Image.new("RGB", big.size, (120, 124, 132)), face, ImageChops.multiply(shadow, mask))
    d = ImageDraw.Draw(face)
    d.polygon(hour, fill=ink)
    d.polygon(minute, fill=ink)
    cx, cy = C[0] * SS, C[1] * SS
    d.ellipse([cx - 14 * SS, cy - 12 * SS, cx + 14 * SS, cy + 12 * SS], fill=ink)
    d.ellipse([cx - 4 * SS, cy - 4 * SS, cx + 4 * SS, cy + 4 * SS], fill=(150, 156, 165))
    out = face.resize((W, H), Image.LANCZOS)
    out.save(OUT / "watch_210.jpg", quality=92)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    paths = {name: grab(c, t, name) for c, (t, name) in FRAMES.items()}
    fix_watch(paths["watch_raw.jpg"])
    (OUT / "watch_raw.jpg").unlink()
    print("wrote", sorted(p.name for p in OUT.iterdir()))
