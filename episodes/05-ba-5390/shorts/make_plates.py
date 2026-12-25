"""Ep05 Shorts A-C: the two sharp opening pictures, brought to life. High-resolution creator stills -> vertical moving plates.

    python -I make_plates.py [roof] [inside]     -> ../flow/cut/PLATE_<NAME>.mp4 (1188x2112 = 10 % margin for shake; not in git)
    python -I make_plates.py roof_vertical captain_inside -> PLATE_<NAME>_HQ.mp4: two original clips, enhanced

Nothing is generated: the still itself is bent. Cloth, tie and hair ripple (small travelling waves under soft masks), the
body and arms are buffeted a few pixels, cloud streaks run past behind and thin vapour in front. Camera shake and push are
added in Remotion (Short05.tsx, picture kind "plate").
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter

EP = Path(__file__).resolve().parent.parent
FF = r"E:\Arpan_yt_std\tools\third_party\voice_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
W, H, FPS, SECS = 1188, 2112, 30, 6.0
STILLS = EP / "flow/stills"

# waves: (x, y, radius, amp_x, amp_y, Hz, phase, wave length px or 0 = the whole patch moves together) in still pixels
PLATES = {
    "roof": dict(
        src="Gemini_Generated_Image_02e1a348e58259d1.jpeg", x0=628, y0=-150, scale=1.485, contrast=1.13, sat=1.18, bright=0.97,
        waves=[(1216, 482, 34, 3, 9, 4.3, 0.0, 70), (1172, 434, 34, 2, 5, 4.3, 0.9, 70), (1262, 400, 46, 3, 5, 6.1, 0.4, 36),
               (916, 450, 40, 3, 6, 5.2, 1.0, 60), (996, 498, 44, 2, 5, 4.7, 2.0, 60), (1160, 520, 40, 2, 5, 5.6, 0.5, 50),
               (1070, 352, 36, 2, 4, 5.0, 1.7, 45), (1130, 330, 100, 4, 5, 1.1, 0.0, 0), (1020, 440, 130, 2, 4, 0.8, 1.2, 0)],
        # sky only (loose outline of the aircraft and the man, kept clear of both)
        sky=[(0, -400), (2688, -400), (2688, 420), (1330, 405), (1310, 330), (1210, 300), (1150, 285), (1100, 235), (1040, 250), (1010, 330), (860, 420), (730, 530), (560, 700), (0, 900)],
        haze=0.5, vapour=0.2, fill="reflect"),
    "inside": dict(
        src="THUMB_inside_window.jpg", x0=636, y0=-250, scale=1.76, contrast=1.1, sat=1.2, bright=1.02,
        waves=[(1010, 165, 34, 5, 5, 5.7, 0.0, 40), (1120, 165, 38, 5, 5, 5.1, 0.8, 44), (1205, 205, 36, 4, 4, 6.0, 1.9, 36),
               (1080, 430, 60, 4, 6, 4.4, 0.3, 60), (960, 480, 70, 3, 5, 4.9, 1.4, 64), (1260, 400, 80, 3, 5, 4.1, 2.2, 70),
               (1120, 330, 95, 5, 4, 0.9, 0.0, 0), (790, 270, 110, 3, 5, 1.3, 1.0, 0), (920, 800, 100, 2, 2, 1.7, 0.4, 0)],
        sky=[(565, 105), (1330, 30), (1455, 490), (1250, 530), (745, 660)],
        haze=0.1, vapour=0.0, fill="dark"),
}


def streaks(rng, w, h, sx, sy, thr):
    n = gaussian_filter(rng.standard_normal((h, w)), (sy, sx), mode="wrap")
    n = (n - n.mean()) / n.std()
    return np.clip((n - thr) / 2.2, 0, 1).astype(np.float32)


def build(name: str) -> None:
    p = PLATES[name]
    im = Image.open(STILLS / p["src"]).convert("RGB")
    s = p["scale"]
    a = np.asarray(im, np.float32) / 255
    top = -p["y0"] if p["y0"] < 0 else 0
    if p["fill"] == "reflect":  # more sky above the picture
        ext = a[1:top + 61][::-1].copy()
        ext = gaussian_filter(ext, (18, 18, 0))
        w = np.linspace(0, 1, 60, dtype=np.float32)[:, None, None]
        a = np.concatenate([ext[:top], a])
        a[top:top + 60] = a[top:top + 60] * w + gaussian_filter(a[top:top + 160], (18, 18, 0))[:60] * (1 - w)
    else:  # the dark window frame runs on into the dark
        base = np.array([0.012, 0.016, 0.022], np.float32)
        a = np.concatenate([np.broadcast_to(base, (top, a.shape[1], 3)), a]).copy()
        w = (np.linspace(0, 1, 46, dtype=np.float32) ** 1.4)[:, None, None]
        a[top:top + 46] = a[top:top + 46] * w + base * (1 - w)
        a = np.concatenate([a, np.broadcast_to(base, (300, a.shape[1], 3))])
        k = top + im.height
        a[k - 60:k] = a[k - 60:k] * w[:1] * 0 + a[k - 60:k] * np.linspace(1, 0, 60, dtype=np.float32)[:, None, None] + base * np.linspace(0, 1, 60, dtype=np.float32)[:, None, None]
    # grade, then a light unsharp so the enlargement stays crisp
    g = a.mean(axis=2, keepdims=True)
    a = np.clip(((g + (a - g) * p["sat"]) - 0.5) * p["contrast"] + 0.5, 0, 1) * p["bright"]
    a = np.clip(a + 0.45 * (a - gaussian_filter(a, (1.3, 1.3, 0))), 0, 1)
    src = torch.from_numpy(a.transpose(2, 0, 1))[None].float()
    sh, sw = a.shape[:2]

    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon([((x - p["x0"]) * s, (y - p["y0"]) * s) for x, y in p["sky"]], fill=255)
    sky = np.asarray(m.filter(ImageFilter.GaussianBlur(16)), np.float32) / 255

    rng = np.random.default_rng(5390)
    TW = 2400
    far = streaks(rng, TW, H, 150, 9, 0.3)
    near = streaks(rng, TW, H, 260, 3, 1.1)

    Q = 4  # the bend is smooth: work it out on a quarter grid and enlarge it
    yy, xx = (np.mgrid[0:H // Q, 0:W // Q].astype(np.float32) + 0.5) * Q - 0.5
    X, Y = xx / s + p["x0"], yy / s + p["y0"]
    masks = [np.exp(-((X - w[0]) ** 2 + (Y - w[1]) ** 2) / (2 * w[2] ** 2)) for w in p["waves"]]
    out = EP / "flow/cut" / f"PLATE_{name.upper()}.mp4"
    enc = subprocess.Popen([FF, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-crf", "11", "-preset", "medium", "-pix_fmt", "yuv420p",
                            "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    n = int(SECS * FPS)
    for f in range(n):
        t = f / FPS
        dx, dy = np.zeros_like(X), np.zeros_like(X)
        for (cx, cy, r, ax, ay, hz, ph, wl), mk in zip(p["waves"], masks):
            arg = 2 * np.pi * (hz * t) + ph
            if wl:
                arg = arg - 2 * np.pi * (X - cx) / wl
                dx += mk * ax * 0.5 * np.sin(arg * 1.0 + 1.1)
                dy += mk * ay * 0.5 * np.sin(arg)
            else:  # an irregular buffet, not a pendulum
                dx += mk * ax * (0.6 * np.sin(arg) + 0.4 * np.sin(arg * 2.7 + 1))
                dy += mk * ay * (0.6 * np.sin(arg * 1.3 + 2) + 0.4 * np.sin(arg * 3.1))
        gx = (X - dx) / (sw - 1) * 2 - 1
        gy = (Y - dy - p["y0"]) / (sh - 1) * 2 - 1
        grid = F.interpolate(torch.from_numpy(np.stack([gx, gy]))[None].float(), size=(H, W), mode="bicubic", align_corners=False).permute(0, 2, 3, 1)
        o = F.grid_sample(src, grid, mode="bicubic", padding_mode="border", align_corners=True)[0].numpy().transpose(1, 2, 0)
        o = np.clip(o, 0, 1)
        hz1 = np.roll(far, int(t * 1500), axis=1)[:, :W] * sky * p["haze"]
        o = o + (1 - o) * hz1[..., None]
        if p["vapour"]:
            v = np.roll(near, int(t * 3600), axis=1)[:, :W] * p["vapour"]
            o = o + (1 - o) * v[..., None]
        enc.stdin.write((np.clip(o, 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())
    enc.stdin.close()
    enc.wait()
    print(name, "->", out, n, "frames")


# The creator's original openers, enhanced: light denoise, Lanczos enlargement, sharpening, a touch of grain.
ENHANCE = {
    "roof_vertical": ("AI_CLIP_22_ROOF_VERTICAL_a.mp4", "hqdn3d=1.2:1:4:4,scale=1188:2098:flags=lanczos+accurate_rnd,unsharp=7:7:0.85:5:5:0,"
                      "cas=0.5,eq=contrast=1.05:brightness=0.012:saturation=1.1,noise=alls=4:allf=t"),
    "captain_inside": ("AI_CLIP_02_CAPTAIN_INSIDE_a.mp4", "crop=608:1080:919:0,hqdn3d=1:1:3:3,scale=1188:2110:flags=lanczos+accurate_rnd,"
                       "unsharp=7:7:0.8:5:5:0,cas=0.45,eq=contrast=1.06:brightness=0.012:saturation=1.08,noise=alls=4:allf=t"),
}


def enhance(name: str) -> None:
    src, vf = ENHANCE[name]
    out = EP / "flow/cut" / f"PLATE_{name.upper()}_HQ.mp4"
    subprocess.run([FF, "-y", "-v", "error", "-i", str(EP / "flow/cut" / src), "-an", "-vf", vf, "-c:v", "libx264", "-crf", "12",
                    "-preset", "medium", "-pix_fmt", "yuv420p", str(out)], check=True)
    print(name, "->", out)


if __name__ == "__main__":
    for nm in sys.argv[1:] or [*PLATES, *ENHANCE]:
        (build if nm in PLATES else enhance)(nm)
