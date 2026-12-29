"""Hindi: record in the same passages as the English narration, then cut each back into one wav per line id.
  python gemini_passages_hi.py plan                             -> passages_hi.txt
  python gemini_passages_hi.py record DIR [--only o-1]          (one paid request per passage; finished ones are skipped)
  python gemini_passages_hi.py cut DIR LINES_DIR [--only o-1]   (by the pauses and each line's length; then run hear_lines_hi.py)
"""
import difflib, os, pathlib, subprocess, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
rd = lambda f: [tuple(l.split("|", 1)) for l in (H / f).read_text(encoding="utf-8-sig").splitlines() if "|" in l and l[0] != "#"]
hi, en = rd("lines_hi.txt"), dict(rd("lines_en.txt")); MAX = 165
MOVE = {"t10": 1, "w02": -1}   # line id: start it this many pauses later (+) or earlier (-); found by hear_lines_hi.py
BASE = "Low, close and grave Hindi documentary narrator, natural spoken Hindi at a brisk, steady pace with short pauses, never theatrical"
def plan():   # the English passage rule, on line ids
    out = []
    for ch in dict.fromkeys(i[0] for i, _ in hi):
        ps = [(i, x) for i, x in hi if i[0] == ch]; nw = lambda i: len(en[i].split())
        k = -(-sum(nw(i) for i, _ in ps) // MAX); goal = sum(nw(i) for i, _ in ps) / k; g, w, n = [], 0, 1
        for j, (i, x) in enumerate(ps):
            g.append((i, x)); w += nw(i)
            if j + 1 == len(ps) or (n < k and w >= goal * n - 6):
                out.append((f"{ch}-{n}", g)); g = []; n += 1
    assert [q for _, g in out for q in g] == hi
    return out
only = set(sys.argv[sys.argv.index("--only") + 1].split(",")) if "--only" in sys.argv else set()
P = plan(); cmd = sys.argv[1]
if cmd in ("plan", "record"):
    (H / "passages_hi.txt").write_text("".join(f"{k}|{' '.join(x for _, x in g)}\n" for k, g in P), encoding="utf-8", newline="\n")
    if cmd == "plan":
        for k, g in P: print(k, g[0][0], "to", g[-1][0], sum(len(x) for _, x in g), "characters")
        print(len(P), "passages,", len(hi), "lines")
    else:
        a = [sys.executable, "-I", "-X", "utf8", str(H / "gemini_tts.py"), sys.argv[2], "--lines", str(H / "passages_hi.txt"), "--base", BASE]
        sys.exit(subprocess.run(a + (["--only", ",".join(sorted(only))] if only else [])).returncode)
else:   # whisper's word times looped on long Hindi passages, so: choose the pauses that give every line its expected share of speech
    import numpy as np, soundfile as sf
    src, dst = pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3]); dst.mkdir(parents=True, exist_ok=True)
    def syl(t):
        t = unicodedata.normalize("NFC", t)
        return sum("\u0904" <= x <= "\u0914" or "\u0915" <= x <= "\u0939" or "\u0958" <= x <= "\u095f" for x in t) - t.count("\u094d")
    for k, g in P:
        f = src / f"{k}.wav"
        if (only and k not in only) or not f.exists(): continue
        y, sr = sf.read(f, dtype="float32"); hop = int(.01 * sr)
        e = np.array([np.sqrt((y[i:i + 2 * hop] ** 2).mean()) for i in range(0, len(y) - 2 * hop, hop)]); q = e < max(np.percentile(e, 95) * .04, 1e-4)
        run, sil = 0, []
        for i, z in enumerate(np.append(q, False)):
            if z: run += 1
            else:
                if run >= 12: sil.append((i - run, i))
                run = 0
        first = sil[0][1] if sil and sil[0][0] == 0 else 0; last = sil[-1][0] if sil and sil[-1][1] >= len(e) - 1 else len(e)
        sil = [s for s in sil if s[0] > first and s[1] < last]; sp = np.concatenate([[0], np.cumsum(~q)])
        pts = [(first, first)] + sil + [(last, last)]; want = np.array([syl(x) for _, x in g], float); want *= (sp[last] - sp[first]) / want.sum()
        INF = 1e9; n = len(g); cost = np.full((n + 1, len(pts)), INF); back = np.zeros((n + 1, len(pts)), int); cost[0, 0] = 0
        for a in range(1, n + 1):
            for j in range(a, len(pts)):
                if a == n and j != len(pts) - 1: continue
                for p in range(a - 1, j):
                    if cost[a - 1, p] >= INF: continue
                    got = sp[pts[j][0]] - sp[pts[p][1]]; c = cost[a - 1, p] + (np.log((got + 15) / (want[a - 1] + 15)) * 4) ** 2 - min(pts[j][1] - pts[j][0], 90) / 30
                    if c < cost[a, j]: cost[a, j] = c; back[a, j] = p
        path = [len(pts) - 1]
        for a in range(n, 0, -1): path.append(back[a, path[-1]])
        path = path[::-1]
        for a, (i, _) in enumerate(g): path[a] += MOVE.get(i, 0)
        for (i, _), a, b, w in zip(g, path, path[1:], want):   # 40 ms of quiet before, 100 ms after
            s, z = max(0, pts[a][1] * hop - int(.04 * sr)), min(len(y), pts[b][0] * hop + int(.1 * sr)); sf.write(dst / f"{i}.wav", y[s:z], sr)
            r = (sp[pts[b][0]] - sp[pts[a][1]]) / w
            if not .7 < r < 1.4: print(f"LOOK {i}: {r:.2f} of the expected length")
        print(k, n, "lines, shortest pause at a cut", min((pts[j][1] - pts[j][0]) * 10 for j in path[1:-1]), "ms", flush=True)
