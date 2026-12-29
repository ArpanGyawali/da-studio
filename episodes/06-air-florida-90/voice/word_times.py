"""Measure when each script word is spoken in the finished track, so the cut lands on real words.
Usage: python word_times.py TRACK.wav timeline_en_v1.parts.csv lines_en.txt words_en_v1.csv   (DEVICE=cuda|cpu)
Writes id,char,start,word,matched: char = the word's position in that line's text in lines_en.txt, start = seconds in the track.
Words the recogniser spelled differently are placed between their measured neighbours (matched = 0).
"""
import csv, difflib, os, re, sys
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel

track, parts_csv, lines_txt, out = sys.argv[1:5]
dev = os.environ.get("DEVICE", "cpu")
m = WhisperModel("medium.en", device=dev, compute_type="float16" if dev == "cuda" else "int8")
y, sr = sf.read(track, dtype="float32")
n16 = int(len(y) * 16000 / sr)
y16 = np.interp(np.arange(n16) * (sr / 16000), np.arange(len(y)), np.convolve(y, np.ones(3) / 3, "same")).astype("float32")
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower().replace("’", "'"))
text = dict(l.strip().split("|", 1) for l in open(lines_txt, encoding="utf-8") if "|" in l)
heard, ends = {}, {}
for r in csv.DictReader(open(parts_csv, encoding="utf-8")):
    a, b = float(r["start"]), float(r["end"])
    seg = np.concatenate([y16[int(a * 16000):int(b * 16000)], np.zeros(4800, "float32")])
    ws = [w for s in m.transcribe(seg, language="en", beam_size=5, word_timestamps=True, condition_on_previous_text=False)[0] for w in s.words]
    heard.setdefault(r["id"], []).extend((norm(w.word), a + w.start) for w in ws if norm(w.word))
    ends.setdefault(r["id"], [a, b])[1] = b
rows, poor = [], []
for i, t in text.items():
    if i not in heard: continue
    W = [(k.start(), k.group()) for k in re.finditer(r"\S+", t) if norm(k.group())]
    sm = difflib.SequenceMatcher(None, [norm(w) for _, w in W], [h for h, _ in heard[i]], autojunk=False)
    at = {b.a + k: heard[i][b.b + k][1] for b in sm.get_matching_blocks() for k in range(b.size)}
    at.setdefault(0, ends[i][0])
    xs = sorted(at); cx = [W[k][0] for k in xs] + [len(t)]; ty = [at[k] for k in xs] + [ends[i][1]]
    ty = list(np.maximum.accumulate(ty))
    if len(at) < 0.7 * len(W): poor.append((i, len(at), len(W)))
    for k, (c, w) in enumerate(W):
        rows.append((i, c, round(float(np.interp(c, cx, ty)), 2), w.replace(",", "").replace('"', ""), int(k in at)))
with open(out, "w", newline="", encoding="utf-8") as fh:
    wr = csv.writer(fh); wr.writerow(["id", "char", "start", "word", "matched"]); wr.writerows(rows)
print(f"{len(rows)} words, {sum(r[4] for r in rows)} measured, poor lines: {poor}")
