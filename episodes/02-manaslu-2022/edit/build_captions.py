"""Episode 02 English captions (captions_en.srt), timed to the PROGRAMME (edit v5 master), not the raw narration.

    WAP=/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/bin/python
    $WAP build_captions.py           # needs words_master_v5.json (sbatch master_words.slurm); PyAV + numpy

Text: every line of voice/full/timeline_AP.csv (narration + Hilaree Nelson's WEF clips), in script.md's written form
(years, clock times and camp numbers as digits; real spellings, never the TTS respellings of recording_copy.md).
Timing: the edit is anchored to timeline_AP.csv (build_edl_v5.py T/W), so each line's words are looked up in a
Whisper transcript of the v5 master inside the line's window and every cue starts on its first word and ends on its
last word (+0.2 s tail, at least 1.0 s where the gap allows, never overlapping). Splits as in episode 01: at most 2
lines of 42 characters, at sentence/clause breaks, and here also at most 6 s per cue. A drift audit is printed.

Whisper puts the start of a word that follows a pause at the end of the previous word (up to ~1 s early here), so
word edges are refined on the narration stem (voice/full/ep02_narration_AP.mp3, which includes the WEF clips): it
sits at lag 0.00 s in the v5 master (envelope cross-correlation at 5/60/200/400/600/800/950 s, r 0.66-0.96).
A word start that falls in silence moves forward to the voice onset; a word end in silence moves back to the last
voiced frame; an end inside voice extends to the end of that voiced run (<= 0.3 s).
"""
from __future__ import annotations

import csv
import difflib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent
LINES = list(csv.DictReader(open(EP / "voice/full/timeline_AP.csv")))
MW = json.loads((HERE / "words_stem_v5.json").read_text())       # Whisper on the clean narration stem (primary)
MASTER = json.loads((HERE / "words_master_v5.json").read_text())  # Whisper on the v5 master (independent check)
EDL = json.loads((HERE / "edl.json").read_text())
NARR = EP / "voice/full/ep02_narration_AP.mp3"


def _envelope_db(path, sr=16000, hop=160):
    import av
    import numpy as np
    c = av.open(str(path))
    rs = av.AudioResampler(format="s16", layout="mono", rate=sr)
    buf = []
    for f in c.decode(c.streams.audio[0]):
        buf += [g.to_ndarray().ravel() for g in rs.resample(f)]
    buf += [g.to_ndarray().ravel() for g in rs.resample(None)]
    x = np.concatenate(buf).astype(np.float32) / 32768
    n = len(x) // hop
    return 20 * np.log10(np.sqrt((x[: n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-6)


DB = _envelope_db(NARR)
THR = -40.0  # dB; the stem's silence floor is about -50 dB, WEF room tone about -30 to -45


def voiced(t: float) -> bool:
    i = int(round(t * 100))
    return 0 <= i < len(DB) and DB[max(0, i - 1): i + 2].max() > THR


def onset_after(t: float, limit: float) -> float | None:
    i, j = int(round(t * 100)), int(round(limit * 100))
    for k in range(i, min(j, len(DB) - 3)):
        if (DB[k: k + 3] > THR).all():
            return k / 100
    return None


def offset_before(t: float, limit: float) -> float | None:
    i, j = int(round(t * 100)), int(round(limit * 100))
    for k in range(min(i, len(DB) - 1), max(j, 2), -1):
        if (DB[k - 2: k + 1] > THR).all():
            return (k + 1) / 100
    return None


def run_end(t: float, maxext: float = 0.3) -> float:
    k = int(round(t * 100))
    j = k
    while j < min(len(DB), k + int(maxext * 100)) and DB[j: j + 3].max() > THR:
        j += 1
    return j / 100


def refine(st, en):
    st, en = list(st), list(en)
    for k in range(len(st)):
        # a pause (>= 150 ms of silence) between Whisper's start and end: the word begins after it
        i0, i1, quiet, last_gap_end = int(round(st[k] * 100)), int(round((en[k] + 0.15) * 100)), 0, None
        for q in range(i0, min(i1, len(DB))):
            quiet = quiet + 1 if DB[q] <= THR else 0
            if quiet >= 15:
                last_gap_end = q
        if last_gap_end is not None:
            o = onset_after(last_gap_end / 100, en[k] + 0.4)
            if o is not None:
                st[k] = o
        elif not voiced(st[k]):
            o = onset_after(st[k], en[k] + 0.15)
            if o is not None:
                st[k] = o
        if not voiced(en[k] - 0.02):
            o = offset_before(en[k], st[k] + 0.05)
            if o is not None:
                en[k] = o
        else:  # Whisper often cuts the last sound short: extend to the end of the voiced run, never past the next word
            room = (st[k + 1] - en[k]) if k + 1 < len(st) else 0.3
            if room > 0.02:
                en[k] = run_end(en[k], min(0.3, room))
    return st, en

# Written form (script.md v5.5). Quotes follow script.md's checked wording/punctuation.
FIX = [
    (r"twenty twenty-one", "2021"), (r"twenty twenty-two", "2022"), (r"twenty twenty-three", "2023"),
    (r"twenty twenty-six", "2026"), (r"twenty twenty\b", "2020"), (r"twenty eighteen", "2018"),
    (r"twenty thirteen", "2013"), (r"twenty fourteen", "2014"), (r"twenty nineteen", "2019"),
    (r"nineteen seventy-six", "1976"),
    (r"ten forty-two", "10:42"), (r"eight twenty-eight", "8:28"), (r"eleven thirty", "11:30"),
    (r"four thirty-two", "4:32"),
    (r"Camp One", "Camp 1"), (r"Camp Two", "Camp 2"), (r"Camp Three", "Camp 3"), (r"Camp Four", "Camp 4"),
    (r"C three to C four", "C3 to C4"),
    (r"seven hundred and fifteen", "715"), (r"eight thousand feet of air", "8,000 feet of air"),
    (r"for fifteen days", "for 15 days"), (r"thirty-four-year-old", "34-year-old"),
    (r"cold and wind, with a plan", "cold and wind with a plan"), (r"I skied first, and after", "I skied first and after"),
    # TTS respellings, in case any reach the timeline text
    (r"Passung Neema", "Pasang Nima"), (r"Sunkhuwasabha", "Sankhuwasabha"), (r"Shamonee", "Chamonix"),
    (r"Anoop Rye", "Anup Rai"), (r"\bAnoop\b", "Anup"),
]
# Hand-picked phrase breaks where the automatic split reads badly: break AFTER these words (in order).
FORCE = {
    "c01": ["2022,"], "s05": ["2014"], "l07": ["four"], "n07": ["this:", "deeper"], "a14": ["reported", "helicopters,"],
    "w12": ["Manaslu?"], "s09": ["again,"], "s10": ["2023,"], "w01": ["October,", "Sherpa,"], "w03": ["Rai,"], "d18": ["said"],
}
NOBREAK = {"North Face"}  # word pairs never split across the two lines
SPEAKER_FIRST = {"c00": "Hilaree Nelson: "}  # her voice opens the episode before she is named


def fix(t: str) -> str:
    for a, b in FIX:
        t = re.sub(a, b, t)
    return t


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


def wrap2(text: str, width: int = 42) -> list[str] | None:
    words, lines_, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) <= width:
            cur = f"{cur} {w}".strip()
        else:
            lines_.append(cur)
            cur = w
    lines_.append(cur)
    if len(lines_) > 2:
        return None
    if len(lines_) == 2:  # balance, preferring a break after punctuation
        best = None
        for k in range(1, len(words)):
            a, b = " ".join(words[:k]), " ".join(words[k:])
            if len(a) <= width and len(b) <= width:
                sc = abs(len(a) - len(b)) - (12 if re.search(r"[,.;:?!…]$", words[k - 1]) else 0) \
                    + (25 if words[k - 1].lower() in ("the", "a", "an", "of", "to", "and", "on", "in", "at", "her", "his") else 0) \
                    + (60 if " ".join(words[k - 1: k + 1]) in NOBREAK else 0) \
                    + (30 if words[k - 1][:1].isupper() and words[k][:1].isupper() and not re.search(r"[,.;:?!…]$", words[k - 1]) else 0)
                if best is None or sc < best[0]:
                    best = (sc, [a, b])
        return best[1] if best else lines_
    return lines_


# master words -> per timeline line (window = the line's span on the programme)
def words_in(a: float, b: float, src=None) -> list[dict]:
    return [w for w in (MW if src is None else src) if a - 0.35 <= (w["s"] + w["e"]) / 2 <= b + 0.35]


def _match(words, ws):
    st = [None] * len(words)
    en = [None] * len(words)
    sm = difflib.SequenceMatcher(None, [_norm(w) for w in words], [_norm(w["w"]) for w in ws], autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
            for k in range(i2 - i1):
                st[i1 + k], en[i1 + k] = ws[j1 + k]["s"], ws[j1 + k]["e"]
        elif tag == "replace" and j2 > j1:
            st[i1], en[i2 - 1] = ws[j1]["s"], ws[j2 - 1]["e"]
    return st, en


def align(words: list[str], ws: list[dict], wm: list[dict], a: float, b: float):
    """(start, end) per caption word: the stem transcript first, the master transcript where the stem missed a word
    (Whisper skipped "Everest Chronicle later" on the stem, for one), interpolation for the rest."""
    n = len(words)
    st, en = _match(words, ws)
    sm_, em_ = _match(words, wm)
    for k in range(n):
        if sm_[k] is not None:  # the earlier of the two starts; refine() moves a start that sits in silence
            st[k] = sm_[k] if st[k] is None else min(st[k], sm_[k])
        if en[k] is None and em_[k] is not None:
            en[k] = em_[k]
    if st[0] is None:
        st[0] = a
    if en[-1] is None:
        en[-1] = b
    known = [(i, t) for i, t in enumerate(st) if t is not None] + [(n, en[-1])]
    for (i0, t0), (i1, t1) in zip(known, known[1:]):
        for k in range(i0 + 1, i1):
            st[k] = t0 + (t1 - t0) * (k - i0) / (i1 - i0)
    for k in range(n):
        if en[k] is None:
            en[k] = st[k + 1] if k + 1 < n else b
    for k in range(1, n):
        st[k] = max(st[k], st[k - 1])
    for k in range(n):
        en[k] = max(en[k], st[k] + 0.05)
    return st, en


def split_cues(words, st, en):
    text = " ".join(words)
    if wrap2(text) and (en[-1] - st[0]) <= 6.0:
        return [(st[0], en[-1], text, en[0])]
    if len(words) < 4:
        return [(st[0], en[-1], text, en[0])]

    def score(k):
        w = words[k]
        return 3 if re.search(r"[.?!…][\"”]?$", w) else 2 if re.search(r"[,;:—][\"”]?$", w) else 0

    best = None
    for k in range(len(words) - 1):
        left, right = " ".join(words[: k + 1]), " ".join(words[k + 1:])
        if len(left) < 10 or len(right) < 8:
            continue
        fits = (1 if wrap2(left) else 0) + (1 if wrap2(right) else 0)
        durs = (en[k] - st[0] <= 6.0) + (en[-1] - st[k + 1] <= 6.0)
        nxt = words[k + 1].lower().strip('"“')
        soft = 40 if nxt in ("that", "and", "but", "or", "who", "which", "when", "while", "because", "so", "if",
                             "with", "then", "from", "after", "before", "as") else 0
        weak = -80 if words[k].lower() in ("the", "a", "an", "of", "to", "his", "her", "their", "on", "in", "at",
                                           "and", "for", "from", "with", "by") else 0
        gap = min(60, (st[k + 1] - en[k]) * 200)  # a real pause in the voice is a good place
        short = -400 * ((en[k] - st[0] < 1.2) + (en[-1] - st[k + 1] < 1.2))  # no flash cues
        sc = fits * 500 + durs * 300 + score(k) * 100 + soft + weak + gap + short - abs(len(left) - len(right)) * 0.5
        if best is None or sc > best[0]:
            best = (sc, k)
    k = best[1] if best else len(words) // 2 - 1
    return split_cues(words[: k + 1], st[: k + 1], en[: k + 1]) + split_cues(words[k + 1:], st[k + 1:], en[k + 1:])


RAW = []
cues = []  # [start, end, text, line_id, first_word_start, last_word_end]
audit = []
for r in LINES:
    a, b = float(r["start"]), float(r["end"])
    text = SPEAKER_FIRST.get(r["id"], "") + fix(r["text"])
    wl = text.split()
    ws = words_in(a, b)
    lab = 2 if r["id"] in SPEAKER_FIRST else 0  # "Hilaree Nelson:" is not spoken
    st0, en0 = align(wl[lab:], ws, words_in(a, b, MASTER), a, b)
    if not ws:  # Whisper heard nothing (the memorial names under music): the voiced run inside the line
        o = onset_after(a - 0.3, b) or a
        e = offset_before(b + 0.3, o) or b
        st0, en0 = [o] * len(st0), [e] * len(en0)
    st, en = refine(st0, en0)
    RAW.append((r["id"], st0[0], st[0], en0[-1], en[-1]))
    st, en = [st[0]] * lab + st, [st[0]] * lab + en
    if not ws:
        audit.append(f"{r['id']}: NO master words in {a:.2f}-{b:.2f}")
    parts, k0 = [], 0
    for brk in FORCE.get(r["id"], []):
        k = wl.index(brk, k0)
        parts.append((k0, k + 1))
        k0 = k + 1
    parts.append((k0, len(wl)))
    pieces = [x for i0, i1 in parts for x in split_cues(wl[i0:i1], st[i0:i1], en[i0:i1])]
    for ca, cb, ct, e0 in pieces:
        cues.append([ca, cb, ct, r["id"], e0, cb])  # [start, end, text, line, first word end, last word end]

TAIL, MIN = 0.2, 1.0
for i, c in enumerate(cues):
    nxt = cues[i + 1][0] if i + 1 < len(cues) else c[1] + 3
    c[1] = min(max(c[1] + TAIL, c[0] + MIN), nxt - 0.04, c[0] + 6.0)


def ts(t: float) -> str:
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


srt = []
for i, (a, b, t, *_rest) in enumerate(cues, 1):
    srt.append(f"{i}\n{ts(a)} --> {ts(b)}\n" + "\n".join(wrap2(t) or [t]) + "\n")
(HERE / "captions_en.srt").write_text("\n".join(srt))
(HERE / "captions_en_cues.json").write_text(json.dumps(
    [{"n": i, "start": round(c[0], 3), "end": round(c[1], 3), "text": c[2], "line": c[3]} for i, c in enumerate(cues, 1)],
    indent=1, ensure_ascii=False))

# ---- checks -------------------------------------------------------------------
probs, sdr, edr, tdr = [], [], [], []
first_of_line = {}
for i, c in enumerate(cues, 1):
    first_of_line.setdefault(c[3], i)
for i, c in enumerate(cues, 1):
    lines_ = wrap2(c[2]) or [c[2]]
    if len(lines_) > 2 or max(len(x) for x in lines_) > 42:
        probs.append(f"cue {i}: layout {lines_}")
    d = c[1] - c[0]
    if d > 6.0 + 1e-6 or d < 1.0 - 1e-6:
        probs.append(f"cue {i}: duration {d:.2f} s ({c[2]!r})")
    if i > 1 and c[0] < cues[i - 2][1]:
        probs.append(f"cue {i}: overlaps previous")
    # independent of Whisper: the voice in the stem (= programme) must start within 0.25 s of the cue start
    o = onset_after(c[0] - 0.25, c[1])
    if o is not None and not voiced(c[0] - 0.3):  # cue begins after a pause: measure against the onset
        sdr.append((abs(o - c[0]), i))
    # ... and the last voiced frame of the cue's words must be within 0.25 s before its end (unless held for 1 s min)
    lastv = offset_before(c[5] + 0.3, c[0])
    if lastv is not None:
        late = c[1] - lastv
        if c[1] - c[0] > MIN + 1e-3 and c[1] < (cues[i][0] - 0.05 if i < len(cues) else 1e9):
            edr.append((abs(late - TAIL) if late >= 0 else abs(late), i))
    if first_of_line[c[3]] == i:  # vs the TTS placement in timeline_AP.csv (what the edit is anchored to)
        lt = next(r for r in LINES if r["id"] == c[3])
        tdr.append((abs(c[0] - float(lt["start"])), i, c[3]))
for name, arr in (("start vs voice onset", sdr), ("end vs last voice (beyond the 0.2 s tail)", edr), ("line start vs timeline_AP (info)", tdr)):
    arr.sort(reverse=True)
    print(f"{name}: n={len(arr)} max {arr[0][0]:.3f} s (cue {arr[0][1]}); >0.25 s: {[x[1] for x in arr if x[0] > 0.25]}")
# master check (independent): Whisper on the v5 master. Its starts after a pause are unreliable (it puts them at the
# previous word's end), so compare word ENDS: the first and last word of every cue, master vs caption timing.
mdr, nomatch = [], []
for i, c in enumerate(cues, 1):
    ws_ = c[2].replace("Hilaree Nelson: ", "", 1).split()
    for word, t in ((ws_[0], c[4]), (ws_[-1], c[5])):
        wn = _norm(word)
        near = [w for w in MASTER if abs(w["e"] - t) < 1.2 and difflib.SequenceMatcher(None, _norm(w["w"]), wn).ratio() >= 0.6]
        if not near:
            nomatch.append((i, word))
            continue
        w = min(near, key=lambda w: abs(w["e"] - t))
        mdr.append((round(abs(w["e"] - t), 3), i, word, round(w["e"], 2), round(t, 2)))
mdr.sort(reverse=True)
print(f"master Whisper word ends vs caption word ends: n={len(mdr)}, max {mdr[0][0]:.2f} s; > 0.25 s:",
      [x for x in mdr if x[0] > 0.25])
print(f"  words the master transcript did not catch ({len(nomatch)}):", nomatch)
raw = sorted(((abs(r[2] - r[1]), r[0]) for r in RAW), reverse=True)
print("raw Whisper first-word start vs refined: max", f"{raw[0][0]:.2f} s ({raw[0][1]}); lines moved > 0.25 s:",
      sum(1 for x in raw if x[0] > 0.25))
print(len(cues), "cues;", len(LINES), "lines")
print("\n".join(audit + probs) or "no problems")
import os
if os.environ.get("DBG"):
    for n in map(int, os.environ["DBG"].split(",")):
        c = cues[n - 1]
        lt = next(r for r in LINES if r["id"] == c[3])
        a = float(lt["start"])
        rw = next(x for x in RAW if x[0] == c[3])
        print(n, c[3], f"cue {c[0]:.2f}-{c[1]:.2f} tl {a:.2f}-{float(lt['end']):.2f} rawWh {rw[1]:.2f}", c[2][:50])
        print("   ", " ".join(f"{DB[k]:.0f}" for k in range(int(a * 100) - 60, int(a * 100) + 120, 5)))
        print("   ", [(w["w"], w["s"]) for w in words_in(a - 1, a + 1.5)])
if os.environ.get("DBG2"):
    for n in map(int, os.environ["DBG2"].split(",")):
        c = cues[n - 1]
        print(n, f"{c[0]:.2f}-{c[1]:.2f} e0={c[4]:.2f} eL={c[5]:.2f}", c[2])
        print("  stem  ", [(w["w"], w["s"], w["e"]) for w in MW if c[0] - 0.6 < w["s"] < c[0] + 1.6])
        print("  master", [(w["w"], w["s"], w["e"]) for w in MASTER if c[0] - 0.6 < w["s"] < c[0] + 1.6])
        print("  db    ", " ".join(f"{DB[k]:.0f}" for k in range(int(c[0] * 100) - 50, int(c[0] * 100) + 150, 5)))
