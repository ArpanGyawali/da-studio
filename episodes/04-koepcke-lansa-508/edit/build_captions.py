"""Episode 04 subtitles: captions_en.srt (English) and captions_hi.srt (Hindi), timed to the final programme.

    python -I build_captions.py            # voice_env: numpy, soundfile

The programme's narration is ep04_en_v3.wav placed at 0 (edl.json "audio"; narrationEnd 862.78 = the last line's end in
voice/timeline_en_v3.csv), so programme time = timeline time.

English text: voice/lines_en.txt (what is spoken), turned into written form (script.md spellings; TTS respellings such
as "Julianne Kepka" undone; years and flight number as digits). Timing: each line's Whisper words (words_en_v3.json,
relative to the line start) + the line start, refined on the narration stem (mix_v6 - me_v6 premaster parts): a word
start in silence moves to the voice onset, a word end in silence back to the last voiced frame.

Hindi text: voice/lines_hi.txt (the dub script). Timing: the Hindi line's voiced run inside its placement
(voice/hindi_fit3.csv dub_start + dub_len), found on the Hindi narration stem (mix_hi8 - me_hi8); a line too long for
one cue is split at a punctuation mark or word boundary placed in proportion to the text, then snapped to the nearest
pause in the voice.

Cue rules (as episodes 01-02): at most 2 lines of 42 visible characters, 1.0-6.0 s, +0.2 s tail, never overlapping.
"""
from __future__ import annotations

import csv
import difflib
import glob
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
EP = HERE.parent
PARTS = EP / "sound/bulk/mix/parts"
HOP = 0.01
WIDTH, MAXD, MIND, TAIL = 42, 6.0, 1.0, 0.2


def read_lines(p):
    return dict(ln.split("|", 1) for ln in p.read_text(encoding="utf-8").splitlines() if "|" in ln and not ln.startswith("#"))


TL = list(csv.DictReader(open(EP / "voice/timeline_en_v3.csv", encoding="utf-8")))
EN = read_lines(EP / "voice/lines_en.txt")
HI = read_lines(EP / "voice/lines_hi.txt")
FIT = {r["id"]: r for r in csv.DictReader(open(EP / "voice/hindi_fit3.csv", encoding="utf-8"))}
WORDS = json.loads((HERE / "words_en_v3.json").read_text(encoding="utf-8"))


# ---- narration envelopes from the premaster parts (mix - me) -----------------------------------------------------
def envelope(tag: str) -> np.ndarray:
    total = 900.0
    env = np.full(int(total / HOP), -120.0)
    for f in sorted(glob.glob(str(PARTS / f"mix_{tag}_*.wav"))):
        t0 = float(os.path.basename(f).split("_")[-1][:-4])
        mix, sr = sf.read(f, dtype="float32")
        me, _ = sf.read(f.replace("mix_", "me_"), dtype="float32")
        x = (mix - me).mean(axis=1) if mix.ndim == 2 else mix - me
        h = int(HOP * sr)
        n = len(x) // h
        db = 20 * np.log10(np.sqrt((x[: n * h].reshape(n, h) ** 2).mean(1)) + 1e-7)
        i0 = int(round(t0 / HOP))
        seg = env[i0: i0 + n]
        env[i0: i0 + len(seg)] = np.maximum(seg, db[: len(seg)])
    return env


class Voice:
    def __init__(self, env: np.ndarray):
        self.db = env
        speech = env[env > -60]
        self.thr = float(np.percentile(speech, 50) - 22) if len(speech) else -45.0

    def on(self, t):
        i = int(round(t / HOP))
        return 0 <= i < len(self.db) and self.db[max(0, i - 1): i + 2].max() > self.thr

    def onset_after(self, t, limit):
        for k in range(int(round(t / HOP)), min(int(round(limit / HOP)), len(self.db) - 3)):
            if (self.db[k: k + 3] > self.thr).all():
                return k * HOP
        return None

    def offset_before(self, t, limit):
        for k in range(min(int(round(t / HOP)), len(self.db) - 1), max(int(round(limit / HOP)), 2), -1):
            if (self.db[k - 2: k + 1] > self.thr).all():
                return (k + 1) * HOP
        return None

    def pauses(self, a, b, min_len=0.12):
        """Centres of silent runs (>= min_len) inside [a, b]."""
        out, run = [], 0
        i0, i1 = int(round(a / HOP)), int(round(b / HOP))
        for k in range(i0, min(i1, len(self.db))):
            if self.db[k] <= self.thr:
                run += 1
            else:
                if run * HOP >= min_len:
                    out.append((k - run / 2) * HOP)
                run = 0
        return out


# ---- text -------------------------------------------------------------------------------------------------------
FIX = [
    (r"Julianne Kepka", "Juliane Koepcke"), (r"Mareea Kepka", "Maria Koepcke"), (r"\bJulianne\b", "Juliane"),
    (r"\bMareea\b", "Maria"), (r"Hans Vilhelm", "Hans-Wilhelm"), (r"Pangwahna", "Panguana"),
    (r"\bwahtseens\b", "hoatzins"), (r"\bWahtseens\b", "Hoatzins"), (r"\bwahtseen\b", "hoatzin"),
    (r"\bLahnsa\b", "LANSA"), (r"Pookalpa", "Pucallpa"), (r"Koosko", "Cusco"), (r"Shebohnya", "Shebonya"),
    (r"Doctor Juliane", "Dr Juliane"),
    (r"nineteen seventy-one", "1971"), (r"nineteen seventy-two", "1972"), (r"nineteen sixty-eight", "1968"),
    (r"Flight five hundred and eight", "Flight 508"),
]


def fix(t: str) -> str:
    for a, b in FIX:
        t = re.sub(a, b, t)
    return t


def vis(s: str) -> int:  # visible width: Devanagari combining marks not counted
    return sum(1 for ch in s if unicodedata.category(ch) != "Mn")


def wrap2(text: str, width: int = WIDTH):
    words = text.split()
    if vis(text) <= width:
        return [text]
    best = None
    for k in range(1, len(words)):
        a, b = " ".join(words[:k]), " ".join(words[k:])
        if vis(a) <= width and vis(b) <= width:
            sc = abs(vis(a) - vis(b)) - (12 if re.search(r"[,.;:?!…।\"”]$", words[k - 1]) else 0) \
                + (25 if words[k - 1].lower() in ("the", "a", "an", "of", "to", "and", "on", "in", "at", "her", "his") else 0)
            if best is None or sc < best[0]:
                best = (sc, [a, b])
    return best[1] if best else None


def _norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


# ---- English ----------------------------------------------------------------------------------------------------
def en_cues(V: Voice):
    cues = []
    for r in TL:
        lid, a, b = r["id"], float(r["start"]), float(r["end"])
        spoken = EN[lid].split()
        ws = WORDS.get(lid, {}).get("words", [])
        st, en = [None] * len(spoken), [None] * len(spoken)
        sm = difflib.SequenceMatcher(None, [_norm(w) for w in spoken], [_norm(w["w"]) for w in ws], autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
                for k in range(i2 - i1):
                    st[i1 + k], en[i1 + k] = a + ws[j1 + k]["s"], a + ws[j1 + k]["e"]
            elif tag == "replace" and j2 > j1:
                st[i1], en[i2 - 1] = a + ws[j1]["s"], a + ws[j2 - 1]["e"]
        n = len(spoken)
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
        # refine edges on the narration stem
        for k in range(n):
            if not V.on(st[k]):
                o = V.onset_after(st[k], en[k] + 0.15)
                if o is not None:
                    st[k] = o
            if not V.on(en[k] - 0.02):
                o = V.offset_before(en[k], st[k] + 0.05)
                if o is not None:
                    en[k] = o
        for k in range(1, n):
            st[k] = max(st[k], st[k - 1])
            en[k] = max(en[k], st[k] + 0.05)
        for ca, cb, words in split_en(spoken, st, en):
            cues.append([ca, cb, fix(" ".join(words)), lid])
    return cues


PROTECT = [p for p, _ in FIX if " " in p]


def split_en(words, st, en):
    text = fix(" ".join(words))
    if wrap2(text) and en[-1] - st[0] <= MAXD:
        return [(st[0], en[-1], words)]
    if len(words) < 4:
        return [(st[0], en[-1], words)]
    joined = " ".join(words)
    bad = set()  # no break inside a phrase that FIX rewrites
    for p in PROTECT:
        for m in re.finditer(p, joined):
            k0 = len(joined[: m.start()].split())
            k1 = k0 + len(m.group(0).split()) - 1
            bad.update(range(k0, k1))
    best = None
    for k in range(len(words) - 1):
        if k in bad:
            continue
        left, right = fix(" ".join(words[: k + 1])), fix(" ".join(words[k + 1:]))
        if len(left) < 10 or len(right) < 8:
            continue
        fits = bool(wrap2(left)) + bool(wrap2(right))
        durs = (en[k] - st[0] <= MAXD) + (en[-1] - st[k + 1] <= MAXD)
        w = words[k]
        punct = 3 if re.search(r"[.?!…][\"”]?$", w) else 2 if re.search(r"[,;:—][\"”]?$", w) else 0
        nxt = words[k + 1].lower().strip('"“')
        soft = 40 if nxt in ("that", "and", "but", "or", "who", "which", "when", "while", "because", "so", "if",
                             "with", "then", "from", "after", "before", "as") else 0
        weak = -80 if w.lower() in ("the", "a", "an", "of", "to", "his", "her", "their", "on", "in", "at",
                                    "and", "for", "from", "with", "by") else 0
        gap = min(60, (st[k + 1] - en[k]) * 200)
        short = -400 * ((en[k] - st[0] < 1.2) + (en[-1] - st[k + 1] < 1.2))
        sc = fits * 500 + durs * 300 + punct * 100 + soft + weak + gap + short - abs(len(left) - len(right)) * 0.5
        if best is None or sc > best[0]:
            best = (sc, k)
    k = best[1] if best else len(words) // 2 - 1
    return split_en(words[: k + 1], st[: k + 1], en[: k + 1]) + split_en(words[k + 1:], st[k + 1:], en[k + 1:])


# ---- Hindi ------------------------------------------------------------------------------------------------------
def hi_chunks(text: str) -> list[str]:
    """Split a Hindi line into pieces that each fit 2 x 42: sentences first, then clauses, then words."""
    if wrap2(text):
        return [text]
    for pat in (r"(?<=[।?!])\s+", r"(?<=[,;:])\s+"):
        parts = [p for p in re.split(pat, text) if p]
        if len(parts) > 1:
            # greedy merge of neighbours while they still fit
            out = []
            for p in parts:
                if out and vis(out[-1] + " " + p) <= WIDTH + 8:  # merge only short neighbours (~one line)
                    out[-1] += " " + p
                else:
                    out.append(p)
            res = []
            for p in out:
                res += hi_chunks(p)
            return res
    w = text.split()
    k = len(w) // 2
    return hi_chunks(" ".join(w[:k])) + hi_chunks(" ".join(w[k:]))


def hi_cues(V: Voice):
    cues = []
    for r in TL:
        lid = r["id"]
        if lid not in HI or lid not in FIT:
            print("HI missing", lid)
            continue
        a = float(FIT[lid]["dub_start"])
        b = a + float(FIT[lid]["dub_len"])
        s = max(0.0, V.onset_after(max(0.0, a - 0.3), b) or a)
        e = V.offset_before(b + 0.3, s) or b
        text = HI[lid].strip()
        pieces = hi_chunks(text)
        # also split pieces whose share of time is over MAXD
        total = sum(vis(p) for p in pieces)
        bounds, acc = [s], 0
        for p in pieces[:-1]:
            acc += vis(p)
            guess = s + (e - s) * acc / total
            ps = [x for x in V.pauses(s + 0.5, e - 0.5) if abs(x - guess) < 1.0]
            bounds.append(min(ps, key=lambda x: abs(x - guess)) if ps else guess)
        bounds.append(e)
        for p, ca, cb in zip(pieces, bounds, bounds[1:]):
            if cb - ca > MAXD and len(p.split()) > 3:  # long piece: halve at the pause nearest the middle
                w = p.split()
                half = vis(p) / 2
                cands = range(1, len(w))
                # prefer a break after punctuation, then the word boundary nearest the middle of the text
                k = min(cands, key=lambda k: abs(vis(" ".join(w[:k])) - half)
                        - (0.6 * half if re.search(r"[,;:।?!\"”]$", w[k - 1]) else 0))
                mid = ca + (cb - ca) * vis(" ".join(w[:k])) / vis(p)
                ps = [x for x in V.pauses(ca + 0.5, cb - 0.5) if abs(x - mid) < 1.0]
                mid = min(ps, key=lambda x: abs(x - mid)) if ps else mid
                cues.append([ca, mid, " ".join(w[:k]), lid])
                cues.append([mid, cb, " ".join(w[k:]), lid])
            else:
                cues.append([ca, cb, p, lid])
    return cues


# ---- output -----------------------------------------------------------------------------------------------------
def finish(cues):
    cues.sort(key=lambda c: c[0])
    for i, c in enumerate(cues):
        nxt = cues[i + 1][0] if i + 1 < len(cues) else c[1] + 3
        c[1] = min(max(c[1] + TAIL, c[0] + MIND), nxt - 0.04, c[0] + MAXD)
    return cues


def ts(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def write(cues, name):
    out = []
    for i, (a, b, t, _l) in enumerate(cues, 1):
        out.append(f"{i}\n{ts(a)} --> {ts(b)}\n" + "\n".join(wrap2(t) or [t]) + "\n")
    (HERE / name).write_text("\n".join(out), encoding="utf-8")


def report(cues, name):
    probs = []
    for i, (a, b, t, lid) in enumerate(cues, 1):
        ln = wrap2(t) or [t]
        if len(ln) > 2 or max(vis(x) for x in ln) > WIDTH:
            probs.append(f"cue {i} ({lid}): layout {ln}")
        if b - a > MAXD + 1e-6 or b - a < MIND - 0.3:
            probs.append(f"cue {i} ({lid}): duration {b - a:.2f}")
        if i > 1 and a < cues[i - 2][1]:
            probs.append(f"cue {i}: overlap")
    print(f"{name}: {len(cues)} cues; " + ("no layout/duration problems" if not probs else f"{len(probs)} problems"))
    for p in probs:
        print("  ", p)


if __name__ == "__main__":
    VE = Voice(envelope("v6"))
    VH = Voice(envelope("hi8"))
    en = finish(en_cues(VE))
    hi = finish(hi_cues(VH))
    write(en, "captions_en.srt")
    write(hi, "captions_hi.srt")
    report(en, "captions_en.srt")
    report(hi, "captions_hi.srt")
    # voice check: every cue must start within 0.3 s of voice (independent of Whisper)
    for name, cues, V in (("EN", en, VE), ("HI", hi, VH)):
        late = []
        for i, (a, b, t, lid) in enumerate(cues, 1):
            o = V.onset_after(a - 0.3, b)
            if o is None:
                late.append((i, lid, "no voice"))
            elif abs(o - a) > 0.3 and not V.on(a):
                late.append((i, lid, round(o - a, 2)))
        print(f"{name} cue start vs voice onset, off by > 0.3 s: {late or 'none'}")
