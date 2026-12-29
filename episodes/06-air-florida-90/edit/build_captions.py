"""Ep06 English subtitles: voice/lines_en.txt + voice/words_en_v1.csv + voice/timeline_en_v1.csv -> edit/captions_en.srt
Text is the spoken script in written form; every cue starts on the measured time of its first word.
At most 2 lines x 42 characters, 1 to 6 s, never overlapping.      python -I -X utf8 build_captions.py
"""
import csv, re
from pathlib import Path

EP = Path(__file__).resolve().parent.parent; OUT = EP / "edit/captions_en.srt"; MAXC, MAXL = 42, 2
WRITTEN = [("nineteen eighty-two", "1982"), ("nineteen eighty-three", "1983"), ("twenty fourteen", "2014"), ("twenty twenty-five", "2025"), ("Flight ninety", "Flight 90"), ("Ninety-two percent", "92 percent")]
rows = lambda p: list(csv.DictReader(open(EP / "voice" / p, encoding="utf-8-sig")))

def quotes(t):  # same length, so word positions still fit
    o, op = "", True
    for c in t:
        if c == '"': o += "\u201c" if op else "\u201d"; op = not op
        else: o += c
    return o.replace("'", "\u2019")
def written(t):
    for a, b in WRITTEN: t = t.replace(a, b)
    return t
def wrap(t):
    if len(t) <= MAXC: return t
    w = t.split(); c = [(" ".join(w[:k]), " ".join(w[k:])) for k in range(1, len(w))]; c = [x for x in c if max(map(len, x)) <= MAXC]
    if not c: return None
    return "\n".join(min(c, key=lambda x: abs(len(x[0]) - len(x[1])) - (9 if re.search(r"[.,;:?!\u201d]$", x[0]) else 0)))
def fits(t): return wrap(written(t)) is not None
def chunks(t):
    """Whole sentences together while they fit; a sentence too long for one cue is cut at a comma, else at the word nearest the middle."""
    out, cur = [], ""
    for s in re.split(r"(?<=[.?!\u201d])\s+(?=[A-Z\u201c0-9])", t):
        if cur and fits(cur + " " + s): cur += " " + s; continue
        if cur: out.append(cur)
        cur = s
        while not fits(cur):
            cut = [m.start() for m in re.finditer(r"(?<=[,;:])\s", cur) if fits(cur[:m.start()])] or [m.start() for m in re.finditer(r"\s", cur) if fits(cur[:m.start()])]
            k = min(cut, key=lambda i: abs(i - len(cur) / 2)); out.append(cur[:k]); cur = cur[k + 1:]
    return out + [cur]
def ts(x): m = int(round(x * 1000)); return f"{m // 3600000:02d}:{m // 60000 % 60:02d}:{m // 1000 % 60:02d},{m % 1000:03d}"

TEXT = dict(l.split("|", 1) for l in (EP / "voice/lines_en.txt").read_text(encoding="utf-8-sig").splitlines() if "|" in l and not l.startswith("#"))
W = {}
for r in rows("words_en_v1.csv"): W.setdefault(r["id"], []).append((int(r["char"]), float(r["start"]), r["word"]))
cues = []
for r in rows("timeline_en_v1.csv"):
    raw = TEXT[r["id"]].strip(); t = quotes(raw); pos = 0
    for c, _, w in W[r["id"]]: assert raw[c:].lstrip('"').startswith(w.strip('"')[:3]), (r["id"], c, w)
    for ch in chunks(t):
        a = t.index(ch, pos); pos = a + len(ch)
        first = min((x for x in W[r["id"]] if x[0] >= a - 1), key=lambda x: x[0])
        nxt = [x[1] for x in W[r["id"]] if x[0] >= pos]
        cues.append([first[1], min(nxt) if nxt else float(r["end"]), wrap(written(ch))])
for k, c in enumerate(cues):
    lim = cues[k + 1][0] - .04 if k + 1 < len(cues) else c[1] + 1.5
    c[1] = min(lim, max(c[1] + .35, c[0] + 1.0), c[0] + 6.0)
OUT.write_text("\n".join(f"{k}\n{ts(a)} --> {ts(b)}\n{t}\n" for k, (a, b, t) in enumerate(cues, 1)), encoding="utf-8", newline="\n")
cps = sorted(((len(t) / (b - a), t.replace("\n", " / ")) for a, b, t in cues), reverse=True)
print(len(cues), "cues; longest line", max(len(l) for c in cues for l in c[2].split("\n")), "; overlaps", sum(cues[i][1] > cues[i + 1][0] for i in range(len(cues) - 1)),
      "; shortest %.2f s" % min(b - a for a, b, _ in cues), "; longest %.2f s" % max(b - a for a, b, _ in cues), "; last ends %.2f" % cues[-1][1])
print("fastest:", [(round(a), b) for a, b in cps[:4]])
