"""Ep06 Hindi subtitles for YouTube: voice/fit_hi_v1.csv + voice/lines_hi.txt -> edit/captions_hi.srt

The Hindi dub is fitted to the English narration timeline, and the narration starts at 0:00 of the film (the same
as captions_en.srt), so the fitted times are film times. Each line becomes one or more cues of at most 2 lines of
about 40 visible characters (vowel signs and other combining marks are not counted); a line that needs several
cues is split at sentence ends (।), then commas, then spaces, and timed by its share of the characters. Text is
only ever broken at a space, so a conjunct or a matra is never split. Cues last 1-6 s and never overlap.

    python -I build_captions_hi.py
"""
import csv
import re
import unicodedata
from pathlib import Path

EP = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent / "captions_hi.srt"
MAXC, MAXL = 40, 2
CUE = MAXC * MAXL - 8   # room so that a cue always wraps into two lines of at most MAXC

TEXT = {}
for ln in (EP / "voice/lines_hi.txt").read_text(encoding="utf-8-sig").splitlines():
    if "|" in ln and not ln.startswith("#"):
        i, t = ln.split("|", 1)
        TEXT[i] = t.strip()

WRITTEN = [("फ़्लाइट नब्बे", "फ़्लाइट 90"), ("उन्नीस सौ बयासी", "1982"), ("उन्नीस सौ तिरासी", "1983"), ("दो हज़ार चौदह", "2014"), ("दो हज़ार पच्चीस", "2025"), ("एक सौ बीस नॉट", "120 नॉट"), ("अस्सी नॉट", "80 नॉट"), ("एफ़ बी आई", "FBI"), ("बानवे प्रतिशत", "92 प्रतिशत")]   # spoken form -> written form (subtitles only)


def vis(t: str) -> int:
    """Visible width: combining marks (matras, virama, nukta, anusvara) take no column of their own."""
    return sum(1 for ch in t if unicodedata.category(ch) not in ("Mn", "Mc"))


def written(t: str) -> str:
    for a, b in WRITTEN:
        t = t.replace(a, b)
    out, open_ = [], True
    for ch in t:
        if ch == '"':
            out.append("\u201c" if open_ else "\u201d")
            open_ = not open_
        else:
            out.append(ch)
    return "".join(out)


def chunks(t: str) -> list[str]:
    if vis(t) <= CUE:
        return [t]
    for pat in (r"(?<=[\u0964?!\u201d])\s+", r"(?<=[,;:])\s+", r"\s+"):
        bits = re.split(pat, t)
        if len(bits) < 2:
            continue
        out, cur = [], ""
        for b in bits:
            if cur and vis(cur) + 1 + vis(b) > CUE:
                out.append(cur)
                cur = b
            else:
                cur = f"{cur} {b}".strip()
        out.append(cur)
        if all(vis(x) <= CUE for x in out):
            return out
    return [t]


def wrap(t: str) -> str:
    if vis(t) <= MAXC:
        return t
    words, best = t.split(), None
    for k in range(1, len(words)):
        a, b = " ".join(words[:k]), " ".join(words[k:])
        m = max(vis(a), vis(b))
        score = (m > MAXC, abs(vis(a) - vis(b)) - (14 if re.search(r"[\u0964?!]$", a) else 8 if a.endswith((",", ";", ":")) else 0), m)
        if best is None or score < best[0]:
            best = (score, a, b)
    return f"{best[1]}\n{best[2]}"


def ts(x: float) -> str:
    ms = int(round(x * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


cues = []
for r in csv.DictReader(open(EP / "voice/fit_hi_v1.csv", encoding="utf-8")):
    t = written(TEXT[r["id"]])
    s = float(r["dub_start"])
    e = s + float(r["dub_len"])
    parts = chunks(t)
    tot = sum(vis(p) for p in parts)
    acc = s
    for p in parts:
        d = (e - s) * vis(p) / tot
        cues.append([acc, acc + d, wrap(p)])
        acc += d
for k, c in enumerate(cues):
    nxt = cues[k + 1][0] if k + 1 < len(cues) else c[1] + 2
    c[1] = min(nxt - 0.04, max(c[1] + 0.35, c[0] + 1.0))
    c[1] = min(c[1], c[0] + 6.0)

OUT.write_text("\n".join(f"{k}\n{ts(a)} --> {ts(b)}\n{t}\n" for k, (a, b, t) in enumerate(cues, 1)), encoding="utf-8", newline="\n")
longest = max(vis(l) for c in cues for l in c[2].split("\n"))
over = sum(c[1] > cues[k + 1][0] for k, c in enumerate(cues[:-1]))
print(f"{len(cues)} cues -> {OUT.name}; longest line {longest}; 3-line cues {sum(c[2].count(chr(10)) > 1 for c in cues)}; "
      f"overlaps {over}; shortest {min(b - a for a, b, _ in cues):.2f} s; last cue {ts(cues[-1][0])} --> {ts(cues[-1][1])}; "
      f"BOM {OUT.read_bytes()[:3] == bytes([0xEF, 0xBB, 0xBF])}")
