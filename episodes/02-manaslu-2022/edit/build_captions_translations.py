"""Nepali and Hindi captions from the approved English (captions_en_cues.json): same cue numbers and times.

    python3 build_captions_translations.py   # translations/ne.txt, hi.txt ("N|text", " / " = line break)
                                             # -> captions_ne.srt, captions_hi.srt + a validation printout
Drafts: a native speaker reviews them (captions_ne_review.md, captions_hi_review.md).
"""
import json
import re
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
CUES = json.loads((HERE / "captions_en_cues.json").read_text())
DEV = str.maketrans("०१२३४५६७८९", "0123456789")


def vis(s):  # visible width: combining marks (matras below/above, virama, nukta, anusvara) not counted
    return sum(1 for ch in s if unicodedata.category(ch) != "Mn")


def wrap(text, width=42):
    if " / " in text:
        return [x.strip() for x in text.split(" / ")]
    if vis(text) <= width:
        return [text]
    w = text.split()
    best = min(range(1, len(w)), key=lambda k: abs(vis(" ".join(w[:k])) - vis(" ".join(w[k:]))))
    return [" ".join(w[:best]), " ".join(w[best:])]


def ts(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def nums(s):
    s = s.translate(DEV).replace(",", "")
    return sorted(re.findall(r"\d+(?::\d+)?", s))


for lang in ("ne", "hi"):
    tr = {}
    for ln in (HERE / f"translations/{lang}.txt").read_text(encoding="utf-8").splitlines():
        if ln.strip():
            n, t = ln.split("|", 1)
            tr[int(n)] = unicodedata.normalize("NFC", t.strip())
    assert sorted(tr) == [c["n"] for c in CUES], f"{lang}: cue numbers differ from English"
    out, long_, numdiff = [], [], []
    for c in CUES:
        lines = wrap(tr[c["n"]])
        assert 1 <= len(lines) <= 2 and all(lines), (lang, c["n"], lines)
        for x in lines:
            if vis(x) > 42:
                long_.append((c["n"], vis(x)))
        en_n = nums(c["text"])
        if en_n and en_n != nums(tr[c["n"]]):
            numdiff.append((c["n"], en_n, nums(tr[c["n"]])))
        out.append(f"{c['n']}\n{ts(c['start'])} --> {ts(c['end'])}\n" + "\n".join(lines) + "\n")
    (HERE / f"captions_{lang}.srt").write_text("\n".join(out), encoding="utf-8")
    widest = max(vis(x) for c in CUES for x in wrap(tr[c["n"]]))
    print(f"{lang}: {len(out)} cues; widest line {widest} visible chars; lines > 42: {long_}")
    print(f"  cues whose digits differ from the English (check words-vs-digits only): {numdiff}")
