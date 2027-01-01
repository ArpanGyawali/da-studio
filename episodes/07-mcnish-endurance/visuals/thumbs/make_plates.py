"""Episode 07 thumbnail plates, 1920 x 1080. python -I make_plates.py   -> remotion/public/episodes/07/thumbs/plate_{A,B,C}.jpg (not in git)
A: one man against the line (AI clip 4, an illustration). B: the boat and the rope, the film's first frame (AI clip 1, an illustration).
C: the real photograph, Hurley 1915, from the 1919 book: cropped, toned, plain sky added above; the men and the boat are not altered.
"""
from pathlib import Path
import av, numpy as np
from PIL import Image, ImageFilter
E = Path(__file__).resolve().parents[2]; PUB = E.parents[1] / "remotion/public/episodes/07"; OUT = PUB / "thumbs"; OUT.mkdir(exist_ok=True)
W, H = 1920, 1080
def grab(clip, t):
    with av.open(str(E / f"flow/{clip}.mp4")) as c:
        for f in c.decode(video=0):
            if f.time >= t: return f.to_image().convert("RGB")
def arr(im): return np.asarray(im).astype(float) / 255
def save(f, n): Image.fromarray((np.clip(f, 0, 1) * 255).astype("uint8")).filter(ImageFilter.UnsharpMask(2, 40, 3)).save(OUT / f"plate_{n}.jpg", quality=95)
yy, xx = np.mgrid[0:H, 0:W]
def edge(k): return 1 - k * np.clip(np.hypot((xx - W / 2) / W, (yy - H / 2) / H) * 1.5 - .45, 0, 1)[..., None]
def film(f, sky=.45, gain=1.06):
    """Deeper sky, a little contrast, a little warmth on what is already warm, darker corners."""
    f = np.clip((f - .5) * gain + .5, 0, 1); blue = np.clip((f[..., 2] - f[..., 0]) * 3, 0, 1)[..., None] * np.clip(1 - yy / (H * .62), 0, 1)[..., None]
    f = f * (1 - blue * sky * np.array([.95, .72, .45])); warm = np.clip((f[..., 0] - f[..., 2]) * 5, 0, 1)[..., None]
    return f * (1 + warm * np.array([.20, .09, -.03])) * edge(.34)

save(film(arr(grab("AI_04_LINE_WAITS", .4))), "A")
save(film(arr(grab("AI_01_ROPE_DROPS", .1))), "B")

p = Image.open(PUB / "photos/s1919_165.jpg").convert("L").crop((60, 20, 2015, 1030)); s = W / p.width; p = p.resize((W, int(p.height * s)), Image.LANCZOS); g = arr(p); e = H - g.shape[0]
if e > 0: g = np.concatenate([np.full((e, W), np.median(g[:60])), g])
g = np.clip((g[-H:] - .06) * 1.06, 0, 1) ** 1.25; top = np.clip(1 - yy / 620, 0, 1)[..., None]
ink, paper = np.array([.02, .04, .07]), np.array([.97, .95, .90]); cold = np.array([.20, .38, .56])
save((ink + (paper * (1 - top) + cold * top - ink) * g[..., None]) * edge(.3), "C"); print("plates done")
