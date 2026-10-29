"""Narration timing table (absolute seconds) for the sound design, from v2 or v1 narration.

    $PY timings.py            # print the table it would use (v2 if present, else v1)
    $PY timings.py --v1       # force v1
    $PY timings.py --narr v3  # another narration version: full_v3/FULL_everest_1996_story_v3.wav + timings_v3.csv
                              # (cues.py / mix.py take the same --narr flag; env DA_NARR works too)

v2: voice_test/full_v2/FULL_everest_1996_story_v2.wav + timings_v2.csv (absolute start/end per
    line + pause / mid-roll rows). Column names are matched loosely (start/start_s, end/end_s,
    text/spoken, kind/type).
v1: voice_test/full_story/FULL_everest_1996_story.wav. tts_lines.csv holds per-section times
    (the newest run of each section is the spliced one); sections are joined in file order with
    1.2 s of room tone between them (finish.py), so absolute = offset(section) + time.

Every row: dict(section, kind in {line, pause, midroll}, text, start, end). Anchors look up a
phrase inside a row's text; a phrase in the middle of a long row gets a time proportional to its
character position (good to a few hundred ms; v2 rows are single sentences, so exact there).
"""
import csv
import os
import re
import sys
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent
VT = EP / "voice_test"
NARR = os.environ.get("DA_NARR", "v2")   # narration version (v2, v3, ...); set by --narr in cues.py / mix.py


def narr_paths(ver):
    d = VT / f"full_{ver}"
    return d / f"FULL_everest_1996_story_{ver}.wav", d / f"timings_{ver}.csv"


V2_WAV, V2_CSV = narr_paths("v2")
V1_DIR = VT / "full_story"
V1_WAV = V1_DIR / "FULL_everest_1996_story.wav"
SECTION_GAP = 1.2


def norm(s):
    s = s.lower().replace("’", "'").replace("coll", "col")
    s = re.sub(r"[^a-z0-9' ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def wav_seconds(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


def load_v1():
    runs = {}
    for r in csv.DictReader(open(V1_DIR / "tts_lines.csv", newline="")):
        sec = r["section"]
        if r["idx"] == "0":
            runs[sec] = []
        runs.setdefault(sec, []).append(r)
    rows, off = [], 0.0
    sections = sorted(p.stem for p in V1_DIR.glob("0*_*.wav"))
    for sec in sections:
        for r in runs[sec]:
            kind = "pause" if r["kind"] == "pause" else "line"
            rows.append(dict(section=sec, kind=kind, text=r["text"] if kind == "line" else "",
                             start=off + float(r["start"]), end=off + float(r["end"])))
        off += wav_seconds(V1_DIR / f"{sec}.wav") + SECTION_GAP
    _mark_midrolls(rows)
    return V1_WAV, rows, "v1"


def _pick(r, *names):
    for n in names:
        for k in r:
            if k and k.strip().lower() == n:
                return r[k]
    return None


def load_v2(ver="v2"):
    wav, csv_path = narr_paths(ver)
    rows = []
    for r in csv.DictReader(open(csv_path, newline="")):
        st, en = _pick(r, "start", "start_s", "abs_start", "t0"), _pick(r, "end", "end_s", "abs_end", "t1")
        if st in (None, "") or en in (None, ""):
            continue
        kind = (_pick(r, "kind", "type") or "line").lower()
        text = _pick(r, "text", "spoken", "line") or ""
        if "mid" in kind or "mid-roll" in text.lower() or "midroll" in text.lower():
            kind = "midroll"
        elif "pause" in kind or "gap" in kind or "silence" in kind:
            kind = "pause"
        else:
            kind = "line"
        rows.append(dict(section=_pick(r, "section") or "", kind=kind, text=text if kind == "line" else "",
                         start=float(st), end=float(en)))
    rows.sort(key=lambda r: r["start"])
    if not any(r["kind"] == "midroll" for r in rows):
        _mark_midrolls(rows)
    return wav, rows, ver


def _mark_midrolls(rows):
    """[MID-ROLL] is a 2-second pause at the end of 03_climb and of 05_turn."""
    for sec in ("03_climb", "05_turn"):
        cand = [r for r in rows if r["section"] == sec]
        if not cand:
            continue
        if cand[-1]["kind"] == "pause":
            cand[-1]["kind"] = "midroll"
        else:  # spliced sections lost their trailing pause row: use the gap to the next line
            nxt = [r for r in rows if r["start"] > cand[-1]["end"] and r["kind"] == "line"]
            end = nxt[0]["start"] if nxt else cand[-1]["end"] + 2.0
            rows.insert(rows.index(cand[-1]) + 1, dict(section=sec, kind="midroll", text="",
                                                       start=cand[-1]["end"], end=end))


def load(force_v1=False, ver=None):
    ver = ver or NARR
    wav, csv_path = narr_paths(ver)
    if not force_v1 and wav.exists() and csv_path.exists():
        return load_v2(ver)
    if ver != "v2":
        raise FileNotFoundError(f"narration {ver}: {wav} / {csv_path}")
    return load_v1()


class Timeline:
    def __init__(self, rows, total, wav=None):
        self.rows = rows
        self.total = total
        self.lines = [r for r in rows if r["kind"] == "line"]
        self.wav, self._db = wav, None

    def onset_near(self, t, win=0.4, min_quiet=0.15, thr=-45.0):
        """Nearest speech onset to t (+-win s) that follows at least min_quiet s of quiet (10 ms frames
        below thr dBFS, tts.py's speech-edge level), or None. Needs the narration wav."""
        if self.wav is None:
            return None
        if self._db is None:
            import numpy as np
            import soundfile as sf
            x, sr = sf.read(str(self.wav), dtype="float32", always_2d=True)
            x = x[:, 0]
            h = sr // 100
            fr = x[: len(x) // h * h].reshape(-1, h)
            self._db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-12)
        db, q = self._db, int(round(min_quiet * 100))
        best = None
        for i in range(max(q, int((t - win) * 100)), min(len(db), int((t + win) * 100) + 1)):
            if db[i] >= thr and (db[i - q:i] < thr).all() and (best is None or abs(i / 100 - t) < abs(best - t)):
                best = i / 100
        return best

    def find(self, phrase, nth=1):
        """(start, end) of phrase; nth occurrence over the whole narration."""
        p = norm(phrase)
        hits = []
        for r in self.lines:
            t = norm(r["text"])
            i = t.find(p)
            while i >= 0:
                d = r["end"] - r["start"]
                hits.append((r["start"] + d * i / max(1, len(t)), r["start"] + d * (i + len(p)) / max(1, len(t)), r))
                i = t.find(p, i + 1)
        if len(hits) < nth:
            return None
        s, e, r = hits[nth - 1]
        # snap to the row edges when the phrase starts / ends the row
        if norm(r["text"]).startswith(p) or abs(s - r["start"]) < 0.25:
            s = r["start"]
        if norm(r["text"]).endswith(p) or abs(e - r["end"]) < 0.25:
            e = r["end"]
        return s, e

    def midroll(self, k):
        m = [r for r in self.rows if r["kind"] == "midroll"]
        return (m[k - 1]["start"], m[k - 1]["end"]) if len(m) >= k else None

    def speech_mask_intervals(self):
        return [(r["start"], r["end"]) for r in self.lines]


if __name__ == "__main__":
    if "--narr" in sys.argv:
        NARR = sys.argv[sys.argv.index("--narr") + 1]
    wav, rows, ver = load("--v1" in sys.argv)
    print(ver, wav, f"{wav_seconds(wav):.2f} s")
    for r in rows:
        print(f"{r['start']:8.2f} {r['end']:8.2f} {r['kind']:7s} {r['section']:13s} {r['text'][:90]}")
