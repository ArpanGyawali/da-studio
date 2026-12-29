"""Voices only, in script order, one file per Short, for the creator's ear: listen_shorts.py TAKES_DIR OUT_DIR"""
import glob, pathlib, re, subprocess, sys
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
H = pathlib.Path(__file__).resolve().parent; D, O = map(pathlib.Path, sys.argv[1:3]); O.mkdir(parents=True, exist_ok=True); SR = 48000
FF = sorted(glob.glob(r"E:\Arpan_yt_std\tools\third_party\voice_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg*.exe"))[0]
NAME = {1: "the_rope", 2: "the_cord", 3: "the_warning", 4: "the_office_worker", 5: "the_vest"}
def load(f):
    y, sr = sf.read(f); y = resample_poly(y, SR, sr) if sr != SR else y
    e = np.abs(y); a = y[e > np.percentile(e, 95) * .1]; y = y * (.09 / np.sqrt((a ** 2).mean())); return y * min(1, .89 / np.abs(y).max())   # same speech level for every voice
t = (H.parent / "SHORTS_SCRIPTS.md").read_text("utf-8")
for n, b in re.findall(r"^## (\d)\. (.+?)(?=^## |\Z)", t, re.S | re.M):
    k = r = 0; out = []; gap = lambda s: out.append(np.zeros(int(s * SR)))
    for l in b.splitlines():
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if "(silence" in l: gap(1)
        if "(no words)" in l: gap(2)
        for x in c[:2]:
            if x in ("N", "CO-PILOT", "CAPTAIN"): k += 1; out.append(load(D / "lines" / f"s{n}-{k:02d}.wav")); gap(.2)
            elif x.startswith("REAL"): r += 1; out.append(load(D / "real" / (f"s2-real{r}.wav" if n == "2" else "s4-real.wav"))); gap(.3)
    w = D / f"listen_{n}.wav"; y = np.concatenate(out); sf.write(w, y, SR); m = O / f"short_{n}_{NAME[int(n)]}_voices.mp3"
    subprocess.run([FF, "-y", "-v", "error", "-i", str(w), "-b:a", "160k", str(m)], check=True); print(m.name, k, "lines,", r, "real,", round(len(y) / SR, 1), "s")
