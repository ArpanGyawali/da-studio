"""Start and end of every spoken word, for captions and cuts: words_shorts.py TAKES_DIR [1 2 ...]  -> words_shorts.csv
The words are ours (lines_shorts.txt); Whisper gives only the times. Where it hears a different number of words, times are shared out by letters."""
import csv, difflib, pathlib, re, sys
import soundfile as sf
from faster_whisper import WhisperModel
H = pathlib.Path(__file__).resolve().parent; D = pathlib.Path(sys.argv[1]); only = sys.argv[2:]
out = H / "words_shorts.csv"; keep = [r for r in csv.DictReader(open(out, encoding="utf8"))] if out.exists() else []
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
m = WhisperModel("medium.en", device="cpu", compute_type="int8", cpu_threads=6); new = []
for l in "\n".join((H / x).read_text("utf-8") for x in ("lines_shorts.txt", "lines_real.txt")).splitlines():
    if l.count("|") < 2: continue
    i, _, text = l.split("|", 2)
    if only and i[1] not in only and i not in only: continue
    f = D / ("real" if "real" in i else "lines") / f"{i}.wav"; W = text.split(); n = sf.info(f).duration
    seg, _ = m.transcribe(str(f), beam_size=5, word_timestamps=True, condition_on_previous_text=False, initial_prompt=text)
    G = [w for s in seg for w in s.words]; T = [None] * len(W)
    for a, b, k in difflib.SequenceMatcher(None, [norm(w) for w in W], [norm(g.word) for g in G], autojunk=False).get_matching_blocks():
        for q in range(k): T[a + q] = (G[b + q].start, G[b + q].end)
    q = 0; miss = T.count(None)
    while q < len(W):
        if T[q]: q += 1; continue
        e = q
        while e < len(W) and not T[e]: e += 1
        a = T[q - 1][1] if q else 0.; b = T[e][0] if e < len(W) else n; L = [len(w) + 1 for w in W[q:e]]; t = a
        for k, c in enumerate(L): u = t + (b - a) * c / sum(L); T[q + k] = (t, u); t = u
        q = e
    new += [dict(id=i, k=k, word=w, start=round(max(0, s), 3), end=round(min(n, e), 3)) for k, (w, (s, e)) in enumerate(zip(W, T))]
    print(i, f"{n:.2f} s", "all matched" if not miss else f"{miss} shared out", " ".join(f"{w}@{s:.2f}" for w, (s, e) in zip(W, T)), flush=True)
ids = {r["id"] for r in new}; rows = sorted([r for r in keep if r["id"] not in ids] + new, key=lambda r: (r["id"], int(r["k"])))
with open(out, "w", newline="", encoding="utf8") as fh: w = csv.DictWriter(fh, fieldnames=["id", "k", "word", "start", "end"]); w.writeheader(); w.writerows(rows)
