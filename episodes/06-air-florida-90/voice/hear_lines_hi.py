"""Hear every Hindi line back (faster-whisper) and compare letters with the script: hear_lines_hi.py LINES_DIR OUT.csv [ids] ; env DEVICE, MODEL.
Digits, Latin words and loose name spellings raise the score without a real mistake: read the flagged lines before deciding."""
import csv, os, pathlib, sys, unicodedata
from faster_whisper import WhisperModel
H = pathlib.Path(__file__).resolve().parent; D = pathlib.Path(sys.argv[1]); ids = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else None
L = [l.split("|", 1) for l in (H / "lines_hi.txt").read_text(encoding="utf-8-sig").splitlines() if "|" in l and l[0] != "#"]
dev = os.environ.get("DEVICE", "cuda"); m = WhisperModel(os.environ.get("MODEL", "medium"), device=dev, compute_type="float16" if dev == "cuda" else "int8")
def n(s):
    s = unicodedata.normalize("NFD", s).replace("\u093c", "").replace("\u0901", "\u0902"); return [c for c in s if unicodedata.category(c)[0] in "LMN"]
def ed(r, h):
    d = list(range(len(h) + 1))
    for i, a in enumerate(r, 1):
        p, d[0] = d[0], i
        for j, b in enumerate(h, 1): p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (a != b))
    return d[-1]
rows = []
for i, t in L:
    if (ids and i not in ids) or not (D / f"{i}.wav").exists(): continue
    s, _ = m.transcribe(str(D / f"{i}.wav"), language="hi", beam_size=5, temperature=0, max_new_tokens=400, condition_on_previous_text=False)
    h = " ".join(x.text.strip() for x in s); e = ed(n(t), n(h)) / max(1, len(n(t))); rows.append(dict(id=i, err=round(e, 2), script=t, heard=h))
    if e > .15: print(f"{i} {e:.2f}\n  script: {t}\n  heard:  {h}", flush=True)
with open(sys.argv[2], "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows), "lines heard,", sum(r["err"] > .15 for r in rows), "to read")
