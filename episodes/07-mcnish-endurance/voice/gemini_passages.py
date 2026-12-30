"""Record the narration in longer passages with Gemini TTS, then cut each back into one wav per part (same names as before).
  python gemini_passages.py plan                      -> passages_en.txt
  python gemini_passages.py record PASSAGE_DIR [--only 1-1,3-2]     (one API request per passage; finished ones are skipped)
  python gemini_passages.py cut PASSAGE_DIR PARTS_DIR [--only 1-1]  (needs faster-whisper; prints anything that needs an ear)
"""
import csv, difflib, pathlib, re, subprocess, sys
H = pathlib.Path(__file__).resolve().parent
MAX = 165   # words, about 70 s
parts = [l.split("|", 1) for l in (H / "lines_en_parts.txt").read_text(encoding="utf-8").splitlines() if "|" in l]
sec = {r["id"]: r["section"].split()[0] for r in csv.DictReader(open(H / "lines.csv", encoding="utf-8"))}   # chapter number: m08 and m09 sit in chapter 4
of = lambda i: sec[i.split(".")[0]]
nw = lambda s: len(s.split())
def plan():
    out = []
    for ch in dict.fromkeys(of(i) for i, _ in parts):
        ps = [(i, x) for i, x in parts if of(i) == ch]; k = -(-sum(nw(x) for _, x in ps) // MAX); goal = sum(nw(x) for _, x in ps) / k
        g, w, n = [], 0, 1
        for j, (i, x) in enumerate(ps):
            g.append((i, x)); w += nw(x)
            nxt = ps[j + 1][0].split(".")[0] if j + 1 < len(ps) else None
            if nxt is None or (n < k and w >= goal * n - 6 and nxt != i.split(".")[0]):
                out.append((f"{ch}-{n}", g)); g = []; n += 1
    return out
def only():
    return set(sys.argv[sys.argv.index("--only") + 1].split(",")) if "--only" in sys.argv else set()
P = plan(); cmd = sys.argv[1]
if cmd in ("plan", "record"):
    (H / "passages_en.txt").write_text("".join(f"{k}|{' '.join(x for _, x in g)}\n" for k, g in P), encoding="utf-8", newline="\n")
    assert [q for _, g in P for q in g] == [tuple(q) for q in parts]
    if cmd == "plan":
        for k, g in P: print(k, g[0][0], "to", g[-1][0], sum(nw(x) for _, x in g), "words")
        print(len(P), "passages,", len(parts), "parts")
    else:
        a = [sys.executable, "-I", "-X", "utf8", str(H / "gemini_tts.py"), sys.argv[2], "--lines", str(H / "passages_en.txt")]
        sys.exit(subprocess.run(a + (["--only", ",".join(only())] if only() else [])).returncode)
else:
    import numpy as np, soundfile as sf
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4)
    src, dst = pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3]); dst.mkdir(parents=True, exist_ok=True)
    key = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
    for k, g in P:
        f = src / f"{k}.wav"
        if (only() and k not in only()) or not f.exists(): continue
        y, sr = sf.read(f, dtype="float32")
        W = [w for s in m.transcribe(str(f), language="en", beam_size=3, word_timestamps=True)[0] for w in s.words]
        ref = [(key(w), n) for n, (_, x) in enumerate(g) for w in x.split()]
        at = {}
        for b in difflib.SequenceMatcher(None, [r[0] for r in ref], [key(w.word) for w in W], autojunk=False).get_matching_blocks():
            for q in range(b.size): at[b.a + q] = b.b + q
        hop = int(.01 * sr); e = np.array([np.sqrt((y[i:i + 2 * hop] ** 2).mean()) for i in range(0, len(y) - 2 * hop, hop)])
        cuts = [0]
        for n in range(1, len(g)):
            c = next(i for i, r in enumerate(ref) if r[1] == n)
            L = next((i for i in range(c - 1, -1, -1) if i in at), None); R = next((i for i in range(c, len(ref)) if i in at), None)
            lo = W[at[L]].start + .1 if L is not None else 0; hi = W[at[R]].end if R is not None else len(y) / sr
            a, b = int(lo * 100), min(int(hi * 100), len(e)); quiet = e[a:b] < max(e.max() * .02, 1e-4)
            best, run = (0, (a + b) // 2), 0
            for i, qv in enumerate(quiet):
                run = run + 1 if qv else 0
                if run > best[0]: best = (run, a + i - run // 2)
            miss = (c - 1 - L if L is not None else 9) + (R - c if R is not None else 9)
            if best[0] < 12 or miss > 2: print(f"LISTEN {k}: cut before {g[n][0]} (silence {best[0] * 10} ms, {miss} unmatched words beside it)")
            cuts.append(best[1] * hop)
        cuts.append(len(y)); assert cuts == sorted(set(cuts)), (k, cuts)
        for n, (i, _) in enumerate(g): sf.write(dst / f"{i}.wav", y[cuts[n]:cuts[n + 1]], sr)
        print(k, len(g), "parts cut", flush=True)
