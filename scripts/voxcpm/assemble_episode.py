"""Join the picked lines of a whole episode into one narration track with the pause plan, and write a timeline.
Gap after a line: default 0.6 s; "BEAT n" / "HOLD n" -> n + 0.6 s; "PAUSE" -> 1.6 s.
Usage: python assemble_episode.py LINES_FILE PICKS_DIR PAUSES_CSV OUT.wav [--column proposed|current]
"""
import argparse, csv, pathlib, re
import numpy as np, soundfile as sf

ap = argparse.ArgumentParser(); ap.add_argument("lines"); ap.add_argument("picks"); ap.add_argument("pauses"); ap.add_argument("out")
ap.add_argument("--column", default="proposed"); ap.add_argument("--default", type=float, default=0.6)
a = ap.parse_args()
ids = [l.split("|", 1)[0] for l in pathlib.Path(a.lines).read_text(encoding="utf-8-sig").splitlines() if l and not l.startswith("#")]
plan = {r["id"]: r[a.column] for r in csv.DictReader(open(a.pauses, encoding="utf-8"))}

def gap(spec):
    if not spec:
        return a.default
    if "PAUSE" in spec:
        return 1.6
    m = re.findall(r"(?:BEAT|HOLD) ([\d.]+)", spec.split("(")[0]) or re.findall(r"(?:BEAT|HOLD) ([\d.]+)", spec)
    return sum(float(x) for x in m) + a.default if m else a.default

parts, rows, t, sr = [], [], 0.0, None
for i in ids:
    w, s = sf.read(pathlib.Path(a.picks) / f"{i}.wav", dtype="float32")
    w = w if w.ndim == 1 else w.mean(1); sr = sr or s
    g = gap(plan.get(i, ""))
    rows.append({"id": i, "start": round(t, 2), "end": round(t + len(w) / sr, 2), "gap_after": round(g, 2)})
    parts += [w, np.zeros(int(g * sr), dtype="float32")]; t += len(w) / sr + g
y = np.concatenate(parts)
y *= min(1.0, 0.89 / max(1e-6, np.abs(y).max()))
sf.write(a.out, y, sr)
with open(pathlib.Path(a.out).with_suffix(".timeline.csv"), "w", newline="") as fh:
    wr = csv.DictWriter(fh, fieldnames=list(rows[0])); wr.writeheader(); wr.writerows(rows)
print(a.out, f"{int(t // 60)}:{t % 60:04.1f}")
