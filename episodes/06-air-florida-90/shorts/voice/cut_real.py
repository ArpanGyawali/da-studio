"""Cut the three real recordings for the Shorts (audio stays out of git): cut_real.py OUT_DIR. Borders come from word times, then a quiet spot."""
import glob, pathlib, re, subprocess, sys
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
E = pathlib.Path(__file__).resolve().parents[2] / "footage"; O = pathlib.Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True)
FF = sorted(glob.glob(r"E:\Arpan_yt_std\tools\third_party\voice_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg*.exe"))[0]
U = next((E / "Youtube").glob("Patricia Felch*.mp4")); R = E / "nara_sotu/sotu_1982-01-26_nara26123591.mp4"
JOBS = [("s2-real1", U, 51, 9, "don", "here"), ("s2-real2", U, 15, 9, "he was not connected", "cord"), ("s4-real", R, 2449, 19, "lenny", "safety")]
m = WhisperModel("medium.en", device="cpu", compute_type="int8", cpu_threads=4); n = lambda s: re.sub(r"[^a-z]", "", s.lower())
for k, src, a, d, w0, w1 in JOBS:
    raw = O / f"{k}_raw.wav"; subprocess.run([FF, "-y", "-v", "error", "-ss", str(a), "-i", str(src), "-t", str(d), "-vn", "-ac", "1", "-ar", "48000", str(raw)], check=True)
    W = [w for s in m.transcribe(str(raw), beam_size=5, word_timestamps=True)[0] for w in s.words]; t = [n(w.word) for w in W]; f = w0.split()
    print(k, "heard:", "".join(w.word for w in W), flush=True)
    i = next((i for i in range(len(t)) if t[i:i + len(f)] == f), None); j = next((j for j in range(i or 0, len(t)) if t[j] == w1), None)
    if i is None or j is None: print("  NOT FOUND", t); continue
    y, sr = sf.read(raw); h = sr // 100; e = np.array([np.sqrt((y[q:q + h] ** 2).mean()) for q in range(0, len(y) - h, h)])
    lo, hi = max(0, int(W[i].start * 100) - (45 if k == "s2-real2" else 15)), int(W[i].start * 100) + 6; s = lo + int(e[lo:hi].argmin())
    lo, hi = int(W[j].end * 100) - 5, min(len(e), int(W[j].end * 100) + 25); z = lo + int(e[lo:hi].argmin())
    c = y[s * h:z * h]; r = int(.012 * sr); c[:r] *= np.linspace(0, 1, r); c[-r:] *= np.linspace(1, 0, r); sf.write(O / f"{k}.wav", c, sr)
    back = "".join(x.text for x in m.transcribe(str(O / f"{k}.wav"), beam_size=5)[0])
    print(f"  source {a + s / 100:.2f} to {a + z / 100:.2f} s, {len(c) / sr:.2f} s; alone: {back}", flush=True)
