"""Join the picked takes of ep05 into one narration track with the pause plan (../pauses.csv, column "proposed").
Same rules as scripts/voxcpm/assemble_episode.py: default gap 0.6 s, BEAT/HOLD n = n + 0.6 s, PAUSE = 1.6 s.
Differences: lines split at an inside pause (c08.1, c08.2) are joined back into ONE timeline row per script id, and
the variant is chosen: --variant v4 (k20, k21, k22, k20x, a11: the lines still marked [VERIFY S15]) or
--variant fallback (k20f, k21f, k22f, a11f: every line fully sourced).
Usage: python assemble_ep05.py PICKS_DIR OUT.wav --variant v4|fallback
Writes OUT.wav, OUT.timeline.csv (id,start,end,gap_after) and OUT.parts.csv (every recorded part).
"""
import argparse, csv, pathlib, re
import numpy as np, soundfile as sf

HERE = pathlib.Path(__file__).resolve().parent
ap = argparse.ArgumentParser(); ap.add_argument("picks"); ap.add_argument("out")
ap.add_argument("--variant", default="v4"); ap.add_argument("--default", type=float, default=0.6)
a = ap.parse_args()
DROP = {"k20f", "k21f", "k22f", "a11f"} if a.variant == "v4" else {"k20", "k21", "k22", "k20x", "a11"}
parts = [l.split("|", 1)[0] for l in (HERE / "lines_en_parts.txt").read_text(encoding="utf-8").splitlines() if l]
parts = [p for p in parts if p.split(".")[0] not in DROP]
plan = {(r["id"], r["where"]): r["proposed"] for r in csv.DictReader(open(HERE.parent / "pauses.csv", encoding="utf-8"))}


def gap(spec):
    if not spec:
        return a.default
    if "PAUSE" in spec:
        return 1.6
    m = re.findall(r"(?:BEAT|HOLD) ([\d.]+)", spec)
    return sum(float(x) for x in m) + a.default if m else a.default


chunks, prow, t, sr = [], [], 0.0, None
for k, p in enumerate(parts):
    w, s = sf.read(pathlib.Path(a.picks) / f"{p}.wav", dtype="float32")
    w = w if w.ndim == 1 else w.mean(1); sr = sr or s
    lid = p.split(".")[0]
    last = k + 1 == len(parts) or parts[k + 1].split(".")[0] != lid
    g = gap(plan.get((lid, "after" if last else "inside"), ""))
    prow.append({"part": p, "id": lid, "start": round(t, 2), "end": round(t + len(w) / sr, 2), "gap_after": round(g, 2)})
    chunks += [w, np.zeros(int(g * sr), dtype="float32")]; t += len(w) / sr + g
y = np.concatenate(chunks)
y *= min(1.0, 0.89 / max(1e-6, np.abs(y).max()))
sf.write(a.out, y, sr)
rows = {}
for r in prow:
    if r["id"] in rows:
        rows[r["id"]].update(end=r["end"], gap_after=r["gap_after"])
    else:
        rows[r["id"]] = {"id": r["id"], "start": r["start"], "end": r["end"], "gap_after": r["gap_after"]}
out = pathlib.Path(a.out)
with open(out.with_suffix(".timeline.csv"), "w", newline="") as fh:
    wr = csv.DictWriter(fh, fieldnames=["id", "start", "end", "gap_after"]); wr.writeheader(); wr.writerows(rows.values())
with open(out.with_suffix(".parts.csv"), "w", newline="") as fh:
    wr = csv.DictWriter(fh, fieldnames=list(prow[0])); wr.writeheader(); wr.writerows(prow)
speech = sum(r["end"] - r["start"] for r in prow)
print(a.out, f"total {int(t // 60)}:{t % 60:04.1f}", f"speech {speech:.0f}s", f"silence {t - speech:.0f}s", f"{len(rows)} lines")
