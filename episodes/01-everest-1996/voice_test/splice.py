"""Assemble a section from several takes, chunk by chunk (run with the wap-std chatterbox env's python).

    PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python
    $PY splice.py 03_climb takes/r2 takes/r1 takes/r3 [--force 25=takes/r1 ...] [--out full_story]

Why: tools/tts.py --reroll regenerates the whole section and puts every unlisted chunk back on its
base seed, so fixes from one reroll round are lost in the next. Each run is therefore kept as a take
folder (its <section>.wav + tts_lines.csv + slicecheck.json from slicecheck.py). For every chunk this
picks the take with the fewest word differences (ties: the earlier folder on the command line;
--force idx=folder overrides after listening), cuts each take at the middle of the room-tone gap
on both sides of the chunk, and joins the pieces with 15 ms crossfades. Gaps and scripted pauses
keep their lengths (half of each gap comes from each neighbour, and pauses are identical in every
take). Writes <out>/<section>.wav, appends the chosen chunks with their new times to <out>/tts_lines.csv
(so slicecheck.py can re-check the result) and the choice per chunk to <out>/splice_log.csv.
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np

from finish import SR, read, write

XF = int(0.015 * SR)


def latest_run(folder, sec):
    """Rows (kind=line) of the newest run of `sec` in folder/tts_lines.csv."""
    runs = []
    for r in csv.DictReader(open(Path(folder) / "tts_lines.csv", newline="")):
        if r["section"] != sec:
            continue
        if int(r["idx"]) == 0:
            runs.append([])
        runs[-1].append(r)
    return {int(r["idx"]): r for r in runs[-1] if r["kind"] == "line"}


def cuts(rows, n):
    """{idx: (cut_in, cut_out)} in samples: middle of the gap before / after each line."""
    ids = sorted(rows)
    out = {}
    for k, i in enumerate(ids):
        s, e = float(rows[i]["start"]), float(rows[i]["end"])
        a = 0 if k == 0 else (float(rows[ids[k - 1]]["end"]) + s) / 2
        b = n / SR if k == len(ids) - 1 else (e + float(rows[ids[k + 1]]["start"])) / 2
        out[i] = (int(a * SR), int(b * SR))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("section")
    ap.add_argument("takes", nargs="+")
    ap.add_argument("--force", action="append", default=[], help="idx=folder")
    ap.add_argument("--out", default="full_story")
    a = ap.parse_args()
    sec = a.section
    takes = {}
    for t in a.takes:
        x = read(Path(t) / f"{sec}.wav")
        rows = latest_run(t, sec)
        score = json.loads((Path(t) / "slicecheck.json").read_text()).get(sec, {})
        takes[t] = dict(x=x, rows=rows, cut=cuts(rows, len(x)), score={int(k): v for k, v in score.items()})
    ids = sorted(takes[a.takes[0]]["rows"])
    for t in a.takes:
        assert sorted(takes[t]["rows"]) == ids, f"{t}: different chunks"
        for i in ids:
            assert takes[t]["rows"][i]["text"] == takes[a.takes[0]]["rows"][i]["text"], f"{t} [{i}]: other text"
    force = dict(f.split("=") for f in a.force)
    pieces, log, rows, pos = [], [], [], 0
    for i in ids:
        if str(i) in force:
            t = force[str(i)]
        else:
            t = min(a.takes, key=lambda t: (takes[t]["score"].get(i, [99])[0], a.takes.index(t)))
        c0, c1 = takes[t]["cut"][i]
        seg = takes[t]["x"][c0:c1].copy()
        if pieces:
            fade = np.linspace(0, 1, XF)
            prev = pieces[-1]
            seg[:XF] = seg[:XF] * fade + prev[-XF:] * (1 - fade)
            pieces[-1] = prev[:-XF]
            pos -= XF
        r = dict(takes[t]["rows"][i])
        shift = (pos - c0) / SR
        r["start"], r["end"] = f"{float(r['start']) + shift:.2f}", f"{float(r['end']) + shift:.2f}"
        rows.append(r)
        pos += len(seg)
        pieces.append(seg)
        sc = takes[t]["score"].get(i, ["?", ""])
        log.append((sec, i, t, sc[0], sc[1]))
        print(f"{sec} [{i:02d}] <- {t}  (diffs {sc[0]})")
    y = np.concatenate(pieces)
    out = Path(a.out) / f"{sec}.wav"
    write(out, y)
    with open(Path(a.out) / "splice_log.csv", "a", newline="") as f:
        csv.writer(f).writerows(log)
    with open(Path(a.out) / "tts_lines.csv", "a", newline="") as f:     # new times, read by slicecheck.py
        csv.DictWriter(f, fieldnames=list(rows[0])).writerows(rows)
    print(f"{out}: {len(y) / SR:.1f} s")


if __name__ == "__main__":
    main()
