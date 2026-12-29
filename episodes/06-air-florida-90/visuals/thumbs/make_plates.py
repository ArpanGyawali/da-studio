"""Episode 06 thumbnail plates: film grade, light, falling snow and grain on our own frames and one real photograph.
Run: python -I make_plates.py SRC_DIR OUT_DIR   (SRC_DIR holds A.png, C.png, E.png from flow/, and usace_7239.jpg)
A  AI_02_HAND_REACHES at 5.6 s     KEEP IT?         (illustration)
B  usace_7239, US Army Corps       4 WARNINGS       (real photograph, January 1982, public domain: cropped and graded only,
                                                     nothing added to it, no snow)
C  AI_20_RING_SLIPS at 5.45 s      CAN'T HOLD ON    (illustration)
E  AI_07_ROPE_TO_WRECK at 4.15 s   spare            (illustration)
"""
import sys, pathlib
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G

W, H = 1920, 1080
Y, X = np.mgrid[0:H, 0:W].astype(np.float32); U, V = X / W, Y / H
lum = lambda a: a @ np.array([.2126, .7152, .0722], np.float32)
def blur(a, s): return np.stack([G(a[..., i], s) for i in range(3)], -1)
def load(p, box):  # box in fractions of the source: left, top, width; height follows 16:9
    m = Image.open(p).convert("RGB"); w, h = m.size; l, t, k = box; cw = k * w; ch = cw * 9 / 16
    assert t * h + ch <= h + 1 and l * w + cw <= w + 1, "crop leaves the picture"
    return np.asarray(m.resize((W, H), Image.LANCZOS, box=(l * w, t * h, l * w + cw, min(h, t * h + ch))), np.float32) / 255
def ell(cx, cy, rx, ry, p=2.0): return np.exp(-(((U - cx) / rx) ** 2 + ((V - cy) / ry) ** 2) ** (p / 2))
def sharpen(a, s=2.2, k=.6): return a + k * (a - blur(a, s))
def clarity(a, s=45, k=.35): return a + k * (lum(a) - G(lum(a), s))[..., None]
def curve(a, c=1.25, piv=.42): a = np.clip(a, 0, 1.4); return piv * (a / piv) ** c * (a < piv) + (1 - (1 - piv) * (np.clip(1 - a, 0, 1) / (1 - piv)) ** c) * (a >= piv)
def tone(a, sh, hi, k): l = np.clip(lum(a), 0, 1)[..., None]; return a + k * ((1 - l) ** 2 * np.array(sh, np.float32) + l ** 2 * np.array(hi, np.float32))
def sat(a, k): l = lum(a)[..., None]; return l + (a - l) * (k if np.isscalar(k) else k[..., None])
def screen(a, b): return 1 - (1 - np.clip(a, 0, 1)) * (1 - np.clip(b, 0, 1))
def skin(a):  # soft mask of warm skin and wool, so hands keep their colour while the river goes cold
    r, g, b = a[..., 0], a[..., 1], a[..., 2]; return G(np.clip(((r - np.maximum(g, b)) - .045) / .1, 0, 1), 3)
def snow(a, seed, n=170, wind=.9):
    r = np.random.default_rng(seed); lay = np.zeros((H, W), np.float32)
    for size, cnt, op in ((1.6, n, .5), (4.0, n // 4, .42), (13., 11, .3)):
        t = np.zeros((H, W), np.float32)
        for _ in range(cnt):
            x, y = r.uniform(0, W), r.uniform(0, H); L = size * r.uniform(2, 5)
            for s in np.linspace(0, 1, 9): t[int(np.clip(y + s * L, 0, H - 1)), int(np.clip(x - s * L * wind, 0, W - 1))] += r.uniform(.6, 1)
        t = G(t, size); lay += op * np.clip(t / (np.percentile(t[t > t.max() * .05], 90) + 1e-6), 0, 1)
    return screen(a, lay[..., None] * np.array([.86, .93, 1.], np.float32))
def finish(a, seed, vig=.5, bloom=.22, grain=.026, centre=(.5, .5)):
    hi = np.clip(a - .72, 0, 1); a = screen(a, blur(hi, 26) * np.array([1.25, 1., .85], np.float32) * bloom * 3)
    d = np.sqrt(((U - centre[0]) / .78) ** 2 + ((V - centre[1]) / .74) ** 2); a = a * (1 - vig * np.clip(d - .45, 0, 1) ** 1.5)[..., None]
    g = G(np.random.default_rng(seed).normal(0, 1, (H, W)).astype(np.float32), .8); g /= g.std(); l = np.clip(lum(a), 0, 1)
    return np.clip(a + (g * grain * (1 - .6 * l))[..., None], 0, 1)
def save(a, o): Image.fromarray((a * 255 + .5).astype(np.uint8)).save(o, quality=95, subsampling=0)

def A(s):
    a = load(s / "A.png", (0, 0, 1)); m = skin(a); a = clarity(sharpen(a), k=.45)
    ring = ell(.50, .62, .34, .30, 3)
    cold = tone(sat(a, .6), (-.03, .045, .12), (-.06, .0, .075), 1.) * (.66 + .62 * ring)[..., None]
    cold = cold * (1 - .45 * np.clip(1 - V / .42, 0, 1))[..., None]               # storm sky and far ice go down, words sit there
    warm = sat(a, 1.08) * np.array([1.12, 1.03, .93], np.float32)
    a = cold * (1 - m[..., None]) + warm * m[..., None]
    a = curve(a, 1.32, .40)
    key = ell(.80, .30, .42, .5)[..., None] * np.clip(lum(a), 0, 1)[..., None]    # one warm light, from where the rope comes
    a = screen(a, key * np.array([.60, .36, .12], np.float32))
    return finish(snow(a, 6), 1, .55, centre=(.5, .58))
def B(s):
    a = load(s / "usace_7239.jpg", (.012, .235, .66)); a = clarity(sharpen(a, 1.8, .7), k=.4)
    blue = np.clip((a[..., 2] - a[..., 0] - .05) / .2, 0, 1); green = np.clip((a[..., 1] - np.maximum(a[..., 0], a[..., 2]) - .03) / .15, 0, 1)
    c = G(np.clip(blue + green, 0, 1), 2.5); fin = ell(.74, .52, .30, .42, 3)
    a = sat(a, .92 + .75 * c * fin); a = tone(a, (-.02, .025, .07), (.05, .01, -.05), 1.)
    a = a * (.60 + .58 * fin)[..., None]; a = curve(a, 1.3, .42)
    a = screen(a, (np.clip(1 - V / .34, 0, 1) ** 1.3)[..., None] * np.array([.34, .13, .02], np.float32))
    return finish(a, 2, .6, centre=(.68, .52))
def C(s):
    a = load(s / "C.png", (.0, .02, .98)); m = np.clip(skin(a) * (V > .40), 0, 1); m = G(m, 1.5)
    far = 1 / (1 + np.exp((V - .37) / .018)); a = a * (1 - far[..., None]) + blur(a, 5.5) * far[..., None]   # bank out of focus
    a = clarity(sharpen(a, 2.4, .7), k=.45)
    cold = tone(sat(a, .45), (-.03, .045, .13), (-.07, .0, .085), 1.) * (.80 + .45 * ell(.60, .50, .34, .2, 2))[..., None]
    cold = cold * (1 - .22 * far)[..., None]
    warm = sat(a, 1.1) * np.array([1.12, 1.03, .93], np.float32)
    a = curve(cold * (1 - m[..., None]) + warm * m[..., None], 1.34, .40)
    a = screen(a, ell(.66, .46, .30, .30)[..., None] * np.clip(lum(a), 0, 1)[..., None] * np.array([.55, .34, .12], np.float32))
    return finish(snow(a, 9), 3, .6, centre=(.5, .6))
def E(s):
    a = load(s / "E.png", (0, 0, 1)); m = skin(a) * (U > .2); a = clarity(sharpen(a, 2.4, .7), k=.4)
    cold = tone(sat(a, .75), (-.02, .02, .07), (.03, .01, -.02), 1.) * (.66 + .5 * ell(.72, .55, .32, .5, 3))[..., None]
    a = curve(cold * (1 - m[..., None]) + sat(a, 1.08) * np.array([1.12, 1.03, .93], np.float32) * m[..., None], 1.3, .40)
    a = screen(a, ell(.95, .12, .5, .6)[..., None] * np.clip(lum(a), 0, 1)[..., None] * np.array([.55, .32, .10], np.float32))
    return finish(snow(a, 12), 4, .55, centre=(.6, .55))

if __name__ == "__main__":
    s, o = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); o.mkdir(parents=True, exist_ok=True)
    for n in (sys.argv[3] if len(sys.argv) > 3 else "ABCE"): save(globals()[n](s), o / f"plate_{n}.jpg"); print(n, "done", flush=True)
