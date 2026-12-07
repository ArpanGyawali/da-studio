"""Episode 04 narration timeline for the sound design: line ids -> absolute seconds, re-read on every run.

    $PY narr04.py                      # print the timeline it would use (newest voice/timeline_en_v*.csv)
    $PY narr04.py --narr v3            # a given version
    $PY narr04.py --timeline X.csv --wav Y.wav

Every cue in this folder is anchored to a line id (start or end + offset), never to a programme time, so a re-render
(v3 adds f06b, t15b, w03b) re-times everything. Anchors may name alternatives: L(("t15b", "t15"), "e") = the end of t15b
if that line exists, else the end of t15 (so the same design runs on v2 and v3).

Inputs
  ../voice/timeline_en_<v>.csv   id,start,end,gap_after   (start/end = first/last audible sample of the line)
  ../voice/lines_en.txt          id|text                  (text for the few phrase anchors; character position)
  narration wav                  --wav, else env DA04_WAV, else the first of
                                 ../../../remotion/public/episodes/04/voice/ep04_en_<v>.wav  (laptop junction)
                                 ../voice/ep04_en_<v>.wav, BULK/voice/ep04_en_<v>.wav           (Spartan copies)
  ../edit/edl.json               picture hits by shots.md row (H("101")); used only when the EDL was built from the
                                 same narration (its narrationEnd matches), otherwise the narration fallback is used
"""
import csv
import json
import os
import re
import sys
from pathlib import Path

import soundfile as sf

HERE = Path(__file__).resolve().parent
EP = HERE.parent
REPO = HERE.parents[2]
VOICE = EP / "voice"
EDL = EP / "edit" / "edl.json"
SPARTAN_BULK = Path("/data/gpfs/projects/punim0406/da_render/ep04_sound")
BULK = Path(os.environ["DA04_BULK"]) if os.environ.get("DA04_BULK") else (SPARTAN_BULK if SPARTAN_BULK.parent.exists() else HERE / "bulk")


def _arg(name, argv=None):
    argv = sys.argv if argv is None else argv
    return argv[argv.index(name) + 1] if name in argv else None


def newest_version():
    vs = sorted(VOICE.glob("timeline_en_v*.csv"), key=lambda p: int(re.sub(r"\D", "", p.stem.split("_v")[-1]) or 0))
    if not vs:
        raise SystemExit(f"no timeline_en_v*.csv in {VOICE}")
    return vs[-1].stem.split("_")[-1]


def narration_paths(argv=None):
    """(timeline csv, wav, version) from --timeline/--wav/--narr, env DA04_TIMELINE/DA04_WAV/DA04_NARR, or the newest."""
    ver = _arg("--narr", argv) or os.environ.get("DA04_NARR") or newest_version()
    tl = Path(_arg("--timeline", argv) or os.environ.get("DA04_TIMELINE") or VOICE / f"timeline_en_{ver}.csv")
    wav = _arg("--wav", argv) or os.environ.get("DA04_WAV")
    if not wav:
        for c in (REPO / "remotion" / "public" / "episodes" / "04" / "voice" / f"ep04_en_{ver}.wav",
                  VOICE / f"ep04_en_{ver}.wav", BULK / "voice" / f"ep04_en_{ver}.wav"):
            if c.exists():
                wav = c
                break
    return tl, (Path(wav) if wav else None), ver


def norm(s):
    s = s.lower().replace("’", "'").replace("…", " ")
    s = re.sub(r"[^a-z0-9' ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


class Timeline:
    def __init__(self, path=None, wav=None, argv=None):
        p, w, ver = narration_paths(argv)
        self.path, self.wav, self.version = Path(path or p), Path(wav) if wav else w, ver
        self.rows = []
        for r in csv.DictReader(open(self.path, newline="", encoding="utf-8")):
            self.rows.append(dict(id=r["id"], start=float(r["start"]), end=float(r["end"]), gap=float(r.get("gap_after") or 0), text=""))
        self.rows.sort(key=lambda r: r["start"])
        self.by_id = {r["id"]: r for r in self.rows}
        lt = VOICE / "lines_en.txt"
        if lt.exists():
            for ln in lt.read_text(encoding="utf-8").splitlines():
                if "|" in ln:
                    i, txt = ln.split("|", 1)
                    if i in self.by_id:
                        self.by_id[i]["text"] = txt
        self.narration_end = max(r["end"] for r in self.rows)
        self.total = sf.info(str(self.wav)).duration if self.wav and self.wav.exists() else self.narration_end + 3.6
        self.edl = json.loads(EDL.read_text(encoding="utf-8")) if EDL.exists() else None
        self.edl_ok = bool(self.edl) and abs(float(self.edl.get("narrationEnd", -1)) - self.narration_end) < 0.05
        self.warnings = []
        if self.edl and not self.edl_ok:
            self.warnings.append(f"edit/edl.json was built from another narration (narrationEnd {self.edl.get('narrationEnd')} vs "
                                 f"{self.narration_end:.2f}): picture hits fall back to narration anchors; re-run build_edl.py")

    def first(self, ids):
        for i in ((ids,) if isinstance(ids, str) else ids):
            if i in self.by_id:
                return self.by_id[i]
        return None

    def nxt(self, lid):
        i = self.rows.index(self.by_id[lid])
        return self.rows[i + 1] if i + 1 < len(self.rows) else None

    def gap_after(self, ids):
        """(end of the line, start of the next line)."""
        r = self.first(ids)
        n = self.nxt(r["id"])
        return r["end"], (n["start"] if n else r["end"] + r["gap"])

    def phrase(self, lid, phrase, edge="s"):
        r = self.by_id[lid]
        t, p = norm(r["text"]), norm(phrase)
        i = t.find(p)
        if i < 0:
            raise KeyError(f"{lid}: phrase {phrase!r} not in {r['text']!r}")
        j = i + (len(p) if edge == "e" else 0)
        return r["start"] + (r["end"] - r["start"]) * j / max(1, len(t))

    def programme_end(self):
        if self.edl_ok:
            return float(self.edl["programmeEnd"])
        z = self.by_id[self.rows[-1]["id"]]
        return z["end"] + 4.6 + 20.0      # last line + 0.5 s + the 4.1 s black/quote card + the 20 s end screen (edit v1)

    def shot(self, row):
        if not self.edl_ok:
            return None
        for s in self.edl["shots"]:
            if str(s.get("row")) == str(row):
                return s
        return None

    def section_spans(self):
        """Sections for the measurements: the script's chapters, by first line id present."""
        marks = [("Cold open", "c01"), ("Promise + title", "p01"), ("Setup", "s01"), ("Re-hook: the boat", "r01"),
                 ("Lima, the warning", "s11"), ("The flight", "s18"), ("The fall", "f01"), ("Waking", "f06"),
                 ("DP1: Christmas morning", "d01"), ("Lens", "l02"), ("The walk, the planes", "t01"), ("The vultures", "t10"),
                 ("Abandonment", "t12"), ("The bird", "h01"), ("The river", "h09"), ("The boat", "b01"), ("The shelter", "b11"),
                 ("Voices in the rain", "w03"), ("The forest workers", "w01"), ("Downriver, subscribe", "w13"),
                 ("Her father", "a01"), ("The airline", "a18"), ("The wreck", "a04"), ("Her mother", "a24"),
                 ("Close: the question", "e01"), ("Memorial", "m01"), ("Coda", "z02")]
        marks = [(n, self.by_id[i]["start"]) for n, i in marks if i in self.by_id]
        out = []
        for k, (n, a) in enumerate(marks):
            b = marks[k + 1][1] if k + 1 < len(marks) else self.narration_end
            out.append((n, a, b))
        return out


class A:
    """Anchor: line id (or tuple of alternatives), edge 's'/'e', offset; phrase= places a phrase inside the line."""
    def __init__(self, ids, edge="s", offset=0.0, phrase=None):
        self.ids, self.edge, self.offset, self.phrase_ = ids, edge, offset, phrase

    def __repr__(self):
        i = self.ids if isinstance(self.ids, str) else "|".join(self.ids)
        p = f'"{self.phrase_[:24]}"' if self.phrase_ else ""
        o = f"{self.offset:+.2f}" if self.offset else ""
        return f"{i}{p}@{self.edge}{o}"

    def resolve(self, tl):
        r = tl.first(self.ids)
        if r is None:
            return None
        if self.phrase_:
            return tl.phrase(r["id"], self.phrase_, self.edge) + self.offset
        return (r["start"] if self.edge == "s" else r["end"]) + self.offset


class G(A):
    """The end of the pause after a line (= the next line's start) + offset."""
    def __init__(self, ids, offset=0.0):
        super().__init__(ids, "s", offset)

    def __repr__(self):
        return f"gap({self.ids if isinstance(self.ids, str) else '|'.join(self.ids)}){self.offset:+.2f}"

    def resolve(self, tl):
        r = tl.first(self.ids)
        return None if r is None else tl.gap_after(r["id"])[1] + self.offset


class H(A):
    """A picture hit: the start (or end) of the first shot of a shots.md row in edit/edl.json, + offset; when the EDL is
    stale or lacks the row, the narration fallback anchor is used instead."""
    def __init__(self, row, edge="s", offset=0.0, fallback=None):
        self.row, self.edge, self.offset, self.fallback = row, edge, offset, fallback

    def __repr__(self):
        return f"shot#{self.row}@{self.edge}{self.offset:+.2f} (else {self.fallback!r})"

    def resolve(self, tl):
        s = tl.shot(self.row)
        if s is None:
            return self.fallback.resolve(tl) if self.fallback else None
        return (float(s["start"]) if self.edge == "s" else float(s["end"])) + self.offset


class T(A):
    """Absolute programme time (only for the programme end and the very start)."""
    def __init__(self, t, offset=0.0):
        self.t, self.offset = t, offset

    def __repr__(self):
        return f"t={self.t}{self.offset:+g}"

    def resolve(self, tl):
        return {"end": tl.programme_end(), "narr_end": tl.narration_end}.get(self.t, self.t) + self.offset


if __name__ == "__main__":
    tl = Timeline()
    print(f"{tl.path.name} ({tl.version}): {len(tl.rows)} lines, narration ends {tl.narration_end:.2f} s; wav {tl.wav} "
          f"({tl.total:.2f} s); programme end {tl.programme_end():.2f} s; EDL in step: {tl.edl_ok}")
    for w in tl.warnings:
        print("WARNING:", w)
    if "--rows" in sys.argv:
        for r in tl.rows:
            print(f"{r['id']:5s} {r['start']:8.2f} {r['end']:8.2f} {r['gap']:4.1f}  {r['text'][:80]}")
