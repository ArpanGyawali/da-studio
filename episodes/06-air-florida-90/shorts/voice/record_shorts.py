"""Ep06 Shorts voices. The approved words come straight from ../SHORTS_SCRIPTS.md, one passage per voice and Short.
  python record_shorts.py plan             -> lines_shorts.txt (id|voice|words)
  python record_shorts.py record DIR [passage ids]   (one paid request per passage; finished ones are skipped)
  python record_shorts.py cut DIR LINES_DIR [ids]    (one wav per line, and a word check -> heard_shorts.csv)
"""
import csv, difflib, os, pathlib, re, subprocess, sys
H = pathlib.Path(__file__).resolve().parent; TTS = H.parents[1] / "voice" / "gemini_tts.py"
VOICE = {"N": ("Algenib", "Low, close and grave documentary narrator, urgent and intense, brisk pace with short pauses, never theatrical"),
         "CO-PILOT": ("Iapetus", "A young American airline pilot in a cockpit, quiet and uneasy, plain and restrained, like reading a transcript, never theatrical"),
         "CAPTAIN": ("Alnilam", "An American airline captain in a cockpit, calm, short and matter-of-fact, like reading a transcript, never theatrical")}
MANUAL = {"copilot": [(0, 0), (110, 197), (303, 452), (665, 742), (782, 938), (1017, 1017)]}   # he pauses after "Ah", so set by hand (1/100 s)
def lines():
    t = (H.parent / "SHORTS_SCRIPTS.md").read_text("utf-8"); out = []
    for n, b in re.findall(r"^## (\d)\. (.+?)(?=^## |\Z)", t, re.S | re.M):
        k = 0
        for l in b.splitlines():
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            for i, x in enumerate(c[:2]):
                if x in VOICE: k += 1; out.append((f"s{n}-{k:02d}", x, c[i + 1].replace('"', "")))   # quotation marks were once read aloud
    return out
L = lines(); P = {}
for i, v, x in L: P.setdefault((f"p{i[1]}" if v == "N" else v.lower().replace("-", ""), v), []).append((i, x))
if sys.argv[1] in ("plan", "record"):
    (H / "lines_shorts.txt").write_text("".join(f"{i}|{v}|{x}\n" for i, v, x in L), "utf-8", newline="\n")
    print(len(L), "lines,", len(P), "passages,", sum(len(x.split()) for _, _, x in L), "words")
if sys.argv[1] == "record":
    D = pathlib.Path(sys.argv[2]); D.mkdir(parents=True, exist_ok=True); (D / "passages.txt").write_text("".join(f"{k}|{' '.join(x for _, x in g)}\n" for (k, _), g in P.items()), "utf-8")
    for (k, v), _ in P.items():
        if (sys.argv[3:] and k not in sys.argv[3:]) or (D / f"{k}.wav").exists(): continue
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", str(TTS), str(D), "--lines", str(D / "passages.txt"), "--only", k, "--voice", VOICE[v][0], "--style", VOICE[v][1]])
        if r.returncode: sys.exit(r.returncode)
if sys.argv[1] == "cut":
    import numpy as np, soundfile as sf
    from faster_whisper import WhisperModel
    D, O = map(pathlib.Path, sys.argv[2:4]); O.mkdir(parents=True, exist_ok=True); dev = os.environ.get("DEVICE", "cpu")
    m = WhisperModel(os.environ.get("MODEL", "medium.en"), device=dev, compute_type="float16" if dev == "cuda" else "int8", cpu_threads=4)
    norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower()); rows = []
    for (k, v), g in P.items():
        f = D / f"{k}.wav"
        if not f.exists() or (sys.argv[4:] and k not in sys.argv[4:]): continue
        y, sr = sf.read(f, dtype="float32"); hop = int(.01 * sr)
        W = [w for s in m.transcribe(str(f), beam_size=5, word_timestamps=True, condition_on_previous_text=False)[0] for w in s.words]
        ref = [(a, norm(w)) for a, (_, x) in enumerate(g) for w in x.split() if norm(w)]; hyp = [norm(w.word) for w in W]
        first, last = {}, {}
        for a, b, n in difflib.SequenceMatcher(None, [r for _, r in ref], hyp, False).get_matching_blocks():
            for j in range(n): q = ref[a + j][0]; first.setdefault(q, W[b + j].start); last[q] = W[b + j].end
        e = np.array([np.sqrt((y[i:i + 2 * hop] ** 2).mean()) for i in range(0, len(y) - 2 * hop, hop)]); q = e < np.percentile(e, 95) * .04
        run, sil = 0, []
        for i, z in enumerate(np.append(q, False)):
            if z: run += 1
            else:
                if run >= 12: sil.append((i - run, i))
                run = 0
        cuts = MANUAL.get(k) or [(0, next((b for a, b in sil if a == 0), 0))]
        for a in range(0, 0 if k in MANUAL else len(g) - 1):   # the pause nearest to the border the words give, longer pauses preferred
            t = 50 * (last.get(a, first.get(a + 1, 0)) + first.get(a + 1, last.get(a, 0)))
            cuts.append(min(sil, key=lambda s: abs((s[0] + s[1]) / 2 - t) - .5 * (s[1] - s[0])))
        if k not in MANUAL: cuts.append(next(((a, b) for a, b in sil if b >= len(e) - 1), (len(e), len(e))))
        assert all(a[1] < b[0] for a, b in zip(cuts, cuts[1:])), (k, cuts)
        for (i, x), a, b in zip(g, cuts, cuts[1:]):
            s = y[max(0, a[1] * hop - int(.04 * sr)):b[0] * hop + int(.1 * sr)]; sf.write(O / f"{i}.wav", s, sr); rows.append([i, v, round(len(s) / sr, 2), x])
        print(k, round(len(y) / sr, 1), "s, shortest pause at a cut", min([(b - a) * 10 for a, b in cuts[1:-1]] or [0]), "ms", flush=True)
    for r in rows:   # each cut line heard again on its own
        h = " ".join(s.text.strip() for s in m.transcribe(str(O / f"{r[0]}.wav"), beam_size=5, condition_on_previous_text=False)[0]); a, b = [[norm(w) for w in s.split() if norm(w)] for s in (r[3], h)]
        ok = a == b; r += [h, "ok" if ok else "READ"]
        if not ok: print(f"READ {r[0]}\n  script: {r[3]}\n  heard:  {h}", flush=True)
    rows.sort(); w = csv.writer(open(H / f"heard_shorts{sys.argv[4] if sys.argv[4:] else str()}.csv", "w", newline="", encoding="utf-8")); w.writerow(["id", "voice", "seconds", "script", "heard", "check"]); w.writerows(rows)
    print(len(rows), "of", len(L), "lines;", sum(r[5] == "ok" for r in rows), "exact")
    for n in "12345": print("Short", n, round(sum(r[2] for r in rows if r[0][1] == n), 1), "s of new voice")
