"""ESTIMATED narration timeline for episode 05, until the real one (voice/timeline_en_v1.csv) exists.

Same rules as voice/assemble_ep05.py, so the estimate has the same shape as the real file:
  - one row per script id (split lines such as c08.1/c08.2 are joined back), variant v4 (k20f-k22f and a11f dropped);
  - each recorded part lasts words / WPS seconds (WPS = 2.6 words a second, about 156 wpm);
  - the gap after each part comes from ../pauses.csv, column "proposed": default 0.6 s, BEAT/HOLD n = n + 0.6 s,
    PAUSE = 1.6 s.
Writes timeline_estimated.csv (id,start,end,gap_after: the real file's columns) and lines05.json (id -> text and
word count, read by the edit to place cues inside a line by character position).

    python -I make_timeline_estimate.py [--wps 2.6]
"""
import argparse
import csv
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
EP = HERE.parent
ap = argparse.ArgumentParser()
ap.add_argument("--wps", type=float, default=2.6)
ap.add_argument("--default", type=float, default=0.6)
a = ap.parse_args()

DROP = {"k20f", "k21f", "k22f", "a11f"}
parts = []
for line in (EP / "voice" / "lines_en_parts.txt").read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    pid, text = line.split("|", 1)
    if pid.split(".")[0] in DROP:
        continue
    parts.append((pid, text.strip()))
plan = {(r["id"], r["where"]): r["proposed"] for r in csv.DictReader(open(EP / "pauses.csv", encoding="utf-8"))}


def gap(spec):
    if not spec:
        return a.default
    if "PAUSE" in spec:
        return 1.6
    m = re.findall(r"(?:BEAT|HOLD) ([\d.]+)", spec)
    return sum(float(x) for x in m) + a.default if m else a.default


def words(text):
    return len([w for w in re.split(r"\s+", re.sub(r"[\"“”]", "", text)) if w])


rows, texts, t = {}, {}, 0.0
for k, (pid, text) in enumerate(parts):
    lid = pid.split(".")[0]
    last = k + 1 == len(parts) or parts[k + 1][0].split(".")[0] != lid
    g = gap(plan.get((lid, "after" if last else "inside"), ""))
    d = max(0.8, words(text) / a.wps)
    if lid in rows:
        rows[lid].update(end=round(t + d, 2), gap_after=round(g, 2))
        texts[lid]["text"] += " " + text
    else:
        rows[lid] = {"id": lid, "start": round(t, 2), "end": round(t + d, 2), "gap_after": round(g, 2)}
        texts[lid] = {"text": text}
    t += d + g
for lid, v in texts.items():
    v["words"] = words(v["text"])

with open(HERE / "timeline_estimated.csv", "w", newline="", encoding="utf-8") as fh:
    wr = csv.DictWriter(fh, fieldnames=["id", "start", "end", "gap_after"])
    wr.writeheader()
    wr.writerows(rows.values())
(HERE / "lines05.json").write_text(json.dumps(texts, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
total = sum(v["words"] for v in texts.values())
print(f"ESTIMATED timeline: {len(rows)} lines, {total} words, narration ends at {int(t // 60)}:{t % 60:04.1f} ({a.wps} words/s)")
