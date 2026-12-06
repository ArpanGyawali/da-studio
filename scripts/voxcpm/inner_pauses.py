"""List the pauses INSIDE each rendered line (same silence rule as clean_lines.py).
Usage: python inner_pauses.py LINE_DIR [--min 0.15]
"""
import argparse, pathlib
import numpy as np, soundfile as sf

ap = argparse.ArgumentParser(); ap.add_argument("inp"); ap.add_argument("--min", type=float, default=0.15)
a = ap.parse_args()
allp = []
for f in sorted(pathlib.Path(a.inp).glob("*.wav")):
    w, sr = sf.read(f, dtype="float32"); w = w if w.ndim == 1 else w.mean(1)
    hop = int(0.01 * sr); n = len(w) // hop
    db = 20 * np.log10(np.maximum(np.sqrt((w[: n * hop].reshape(n, hop) ** 2).mean(1)), 1e-7))
    voiced = db[db > -60]; thr = (np.median(voiced) - 25) if len(voiced) else -50
    on = db > thr; idx = np.flatnonzero(on)
    if not len(idx):
        continue
    first, last = idx[0], idx[-1]
    pauses, run = [], 0
    for i in range(first, last + 1):
        if on[i]:
            if run * 0.01 >= a.min:
                pauses.append((round(i * 0.01 - run * 0.01, 2), round(run * 0.01, 2)))
            run = 0
        else:
            run += 1
    allp += [p[1] for p in pauses]
    print(f"{f.stem:5s} lead {first*0.01:.2f}s tail {(n-1-last)*0.01:.2f}s  inner:",
          ", ".join(f"{d:.2f}s@{t:.1f}" for t, d in pauses) or "-")
if allp:
    print(f"inner pauses: n={len(allp)} median {np.median(allp):.2f}s max {max(allp):.2f}s")
