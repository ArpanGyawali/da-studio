"""Post-process rendered lines (any model): trim silence at the start/end, shorten long pauses INSIDE a line, and
normalise loudness so every line and every voice sits at the same level. Planned pauses (BEAT/HOLD) are added later by
the edit/assembly, so capping the model's own pauses here doesn't remove them.
Usage: python clean_lines.py IN_DIR OUT_DIR [--max-pause 0.45] [--target -20]
  --target is the speech RMS level in dBFS (about -16 LUFS once mixed; peaks kept under -1 dBFS).
"""
import argparse, pathlib
import numpy as np, soundfile as sf

ap = argparse.ArgumentParser(); ap.add_argument("inp"); ap.add_argument("out")
ap.add_argument("--max-pause", type=float, default=0.45); ap.add_argument("--target", type=float, default=-20.0)
a = ap.parse_args()
out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
for f in sorted(pathlib.Path(a.inp).glob("*.wav")):
    w, sr = sf.read(f, dtype="float32"); w = w if w.ndim == 1 else w.mean(1)
    hop = int(0.01 * sr); n = len(w) // hop
    db = 20 * np.log10(np.maximum(np.sqrt((w[: n * hop].reshape(n, hop) ** 2).mean(1)), 1e-7))
    voiced = db[db > -60]
    thr = (np.median(voiced) - 25) if len(voiced) else -50
    on = db > thr
    if not on.any():
        continue
    first, last = np.argmax(on), n - 1 - np.argmax(on[::-1])
    keep, run = [], []
    pad = int(0.05 / 0.01)                                   # keep 50 ms around speech
    for i in range(max(0, first - pad), min(n, last + pad + 1)):
        if on[i] or i < first or i > last:
            if run:                                          # end of an inner pause: keep at most max_pause of it
                m = int(a.max_pause / 0.01)
                keep += run if len(run) <= m else run[: m // 2] + run[-(m - m // 2):]
                run = []
            keep.append(i)
        else:
            run.append(i)
    y = np.concatenate([w[i * hop:(i + 1) * hop] for i in keep])
    speech = y[np.abs(y) > 1e-3]
    y = y * (10 ** (a.target / 20) / max(1e-6, np.sqrt(np.mean(speech ** 2))))
    y = y * min(1.0, 0.89 / max(1e-6, np.abs(y).max()))
    sf.write(out / f.name, y, sr)
print("cleaned ->", out)
