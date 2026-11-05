"""Episode 02 narration timeline for the sound design (absolute seconds), from the A+ master.

    $PY narr02.py            # print the rows

Source: ../voice/full/timeline_AP.csv (one row per line: start/end = first/last audible sample of the
line, gap_after, after_cue in {-, ~, PAUSE, BEAT n, HOLD n, MIDROLL, NAME, END, ¶}, wef True/False)
and the master /data/gpfs/projects/punim0406/da_render/ep02_voice/full/ep02_narration_master_fx.wav
(24 kHz mono; narration + her WEF clips + a -60 dBFS room-tone bed).

Re-read on every run, so a re-rendered line (names, wording) re-times every cue anchored to it.
Anchors: A(phrase or line id, edge "s"/"e", offset). A line id ("k15") is exact; a phrase inside a
line is placed by character position (good to a few hundred ms).
"""
import csv
import re
import sys
from pathlib import Path

import soundfile as sf

HERE = Path(__file__).resolve().parent
EP = HERE.parent
TIMELINE = EP / "voice" / "full" / "timeline_AP.csv"
MASTER = Path("/data/gpfs/projects/punim0406/da_render/ep02_voice/full/ep02_narration_master_fx.wav")


def norm(s):
    s = s.lower().replace("’", "'").replace("…", " ")
    s = re.sub(r"[^a-z0-9' ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


class Timeline:
    def __init__(self, path=TIMELINE, wav=MASTER):
        self.rows = []
        for r in csv.DictReader(open(path, newline="")):
            self.rows.append(dict(id=r["id"], section=r["section"], start=float(r["start"]), end=float(r["end"]),
                                  gap=float(r["gap_after"]), cue=r["after_cue"], wef=r["wef"] == "True", text=r["text"]))
        self.rows.sort(key=lambda r: r["start"])
        self.by_id = {r["id"]: r for r in self.rows}
        self.wav = wav
        self.total = sf.info(str(wav)).duration
        self.lines = [r for r in self.rows if not r["wef"]]
        self.wefs = [r for r in self.rows if r["wef"]]

    def find(self, phrase, nth=1):
        if phrase in self.by_id:
            r = self.by_id[phrase]
            return r["start"], r["end"]
        p = norm(phrase)
        hits = []
        for r in self.rows:
            t = norm(r["text"])
            i = t.find(p)
            while i >= 0:
                d = r["end"] - r["start"]
                hits.append((r["start"] + d * i / max(1, len(t)), r["start"] + d * (i + len(p)) / max(1, len(t)), r))
                i = t.find(p, i + 1)
        if len(hits) < nth:
            return None
        s, e, r = hits[nth - 1]
        if norm(r["text"]).startswith(p) or abs(s - r["start"]) < 0.25:
            s = r["start"]
        if norm(r["text"]).endswith(p) or abs(e - r["end"]) < 0.25:
            e = r["end"]
        return s, e

    def gap_after(self, lid):
        """(end of line, start of the next line)."""
        i = self.rows.index(self.by_id[lid])
        nxt = self.rows[i + 1]["start"] if i + 1 < len(self.rows) else self.total
        return self.by_id[lid]["end"], nxt

    def midrolls(self):
        return [(r["end"], r["end"] + r["gap"]) for r in self.rows if r["cue"] == "MIDROLL"]

    def section_spans(self):
        out, order = {}, []
        for r in self.rows:
            if r["section"] not in out:
                order.append(r["section"])
                out[r["section"]] = [r["start"], r["end"]]
            out[r["section"]][1] = r["end"]
        return [(s, *out[s]) for s in order]


class A:
    def __init__(self, phrase, edge="s", offset=0.0, nth=1):
        self.phrase, self.edge, self.offset, self.nth = phrase, edge, offset, nth

    def __repr__(self):
        o = f"{self.offset:+.2f}" if self.offset else ""
        return f'"{self.phrase[:36]}"@{self.edge}{o}'

    def resolve(self, tl):
        r = tl.find(self.phrase, self.nth)
        if r is None:
            return None
        return (r[0] if self.edge == "s" else r[1]) + self.offset


class T(A):
    """Absolute time, or T("end", x) = end of the master + x."""
    def __init__(self, t, offset=0.0):
        self.t, self.offset = t, offset

    def __repr__(self):
        return f"t={self.t}{self.offset:+g}"

    def resolve(self, tl):
        return (tl.total if self.t == "end" else self.t) + self.offset


if __name__ == "__main__":
    tl = Timeline()
    print(f"{tl.wav.name}: {tl.total:.2f} s, {len(tl.rows)} rows, {len(tl.wefs)} WEF clips")
    for r in tl.rows:
        print(f"{r['id']:5s} {r['start']:8.2f} {r['end']:8.2f} {r['cue']:8s} {'WEF ' if r['wef'] else ''}{r['text'][:70]}")
    if "--sections" in sys.argv:
        for s, a, b in tl.section_spans():
            print(f"{a:8.2f} {b:8.2f} {s}")
