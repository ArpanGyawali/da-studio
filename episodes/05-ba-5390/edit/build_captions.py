"""Ep05 English subtitles for YouTube: voice/timeline_en_v1.parts.csv + voice/lines_en_parts.txt -> edit/captions_en.srt

The text is the spoken script in written form (digits restored). Each narration part becomes one or more cues of at most
2 lines x 42 characters; a part that needs several cues is split at sentence ends and commas, and timed by character
position inside the part (there are no word timings for this episode). Cues last 1-6 s and never overlap.

    python -I build_captions.py
"""
import csv
import re
from pathlib import Path

EP = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent / "captions_en.srt"
MAXC, MAXL = 42, 2

TEXT = {}
for ln in (EP / "voice/lines_en_parts.txt").read_text(encoding="utf-8-sig").splitlines():
    if "|" in ln and not ln.startswith("#"):
        i, t = ln.split("|", 1)
        TEXT[i] = t.strip()

# spoken form -> written form (subtitles only)
WRITTEN = [
    ("the tenth of June, nineteen ninety", "10 June 1990"),
    ("nineteen ninety", "1990"),
    ("two thousand and five", "2005"),
    ("two thousand and one", "2001"),
    ("five three nine zero", "5390"),
    ("eight thirty-eight", "08:38"),
    ("eight thirty-three", "08:33"),
    ("eight fifty-five", "08:55"),
    ("one point eight", "1.8"),
    ("thirty per cent", "30 per cent"),
    ("\"", "\u201c"),  # replaced pairwise below
]


def written(t: str) -> str:
    for a, b in WRITTEN[:-1]:
        t = t.replace(a, b).replace(a.capitalize(), b)
    out, open_ = [], True
    for ch in t:
        if ch == '"':
            out.append("\u201c" if open_ else "\u201d")
            open_ = not open_
        else:
            out.append(ch)
    return "".join(out)


def chunks(t: str) -> list[str]:
    """Split a part into cue texts of at most MAXC * MAXL characters, at sentence ends first, then commas, then words."""
    if len(t) <= MAXC * MAXL:
        return [t]
    for pat in (r"(?<=[.?!\u201d])\s+", r"(?<=[,;:])\s+", r"\s+"):
        bits = re.split(pat, t)
        if len(bits) < 2:
            continue
        out, cur = [], ""
        for b in bits:
            if cur and len(cur) + 1 + len(b) > MAXC * MAXL:
                out.append(cur)
                cur = b
            else:
                cur = f"{cur} {b}".strip()
        out.append(cur)
        if all(len(x) <= MAXC * MAXL for x in out):
            return out
    return [t]


def wrap(t: str) -> str:
    if len(t) <= MAXC:
        return t
    words, best = t.split(), None
    for k in range(1, len(words)):
        a, b = " ".join(words[:k]), " ".join(words[k:])
        if max(len(a), len(b)) <= MAXC or best is None or max(len(a), len(b)) < best[3]:
            score = abs(len(a) - len(b)) - (6 if re.search(r"[.,;:?!]$", a) else 0)
            if best is None or max(len(a), len(b)) < best[3] or (max(len(a), len(b)) <= MAXC and score < best[0]):
                best = (score, a, b, max(len(a), len(b)))
    return f"{best[1]}\n{best[2]}" if best else t


def ts(x: float) -> str:
    ms = int(round(x * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


cues = []
for r in csv.DictReader(open(EP / "voice/timeline_en_v1.parts.csv", encoding="utf-8")):
    t = written(TEXT[r["part"]])
    s, e = float(r["start"]), float(r["end"])
    parts = chunks(t)
    tot = sum(len(p) for p in parts)
    acc = s
    for p in parts:
        d = (e - s) * len(p) / tot
        cues.append([acc, acc + d, wrap(p)])
        acc += d
# hold each cue a little past its last word, never into the next one; at least 1 s where there is room
for k, c in enumerate(cues):
    nxt = cues[k + 1][0] if k + 1 < len(cues) else c[1] + 2
    c[1] = min(nxt - 0.04, max(c[1] + 0.35, c[0] + 1.0))
    c[1] = min(c[1], c[0] + 6.0)

OUT.write_text("\n".join(f"{k}\n{ts(a)} --> {ts(b)}\n{t}\n" for k, (a, b, t) in enumerate(cues, 1)), encoding="utf-8")
longest = max(len(l) for c in cues for l in c[2].split("\n"))
print(f"{len(cues)} cues -> {OUT.name}; longest line {longest} chars; 3 lines: {sum(c[2].count(chr(10)) > 1 for c in cues)}; shortest {min(b - a for a, b, _ in cues):.2f} s")
