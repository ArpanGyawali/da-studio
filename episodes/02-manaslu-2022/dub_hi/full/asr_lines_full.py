"""ASR check of every assembled line (DATA/lines/LNNN.wav): Hindi Whisper word accuracy and char error vs
the line text, plus an English-mode pass (a rough back-translation). Writes asr_lines_full.json. wap-studio .venv."""
import json, os, re, sys, unicodedata
from multiprocessing import Pool
from pathlib import Path
H = Path(__file__).resolve().parent
DATA = Path("/data/gpfs/projects/punim0406/da_dub_hi/ep02")
M = "/data/gpfs/projects/punim0406/hf_cache_da/hub/models--Systran--faster-whisper-small/snapshots/536b0662742c02347bc0e980a01041f333bce120"
DIG = {"1996": "उन्नीस सौ छियानवे", "96": "छियानवे", "95": "पंचानवे", "90": "नब्बे", "65,000": "पैंसठ हज़ार", "330": "तीन सौ तीस"}
def words(s):
    s = unicodedata.normalize("NFC", s); s = re.sub(r"[A-Za-z]+", " ", s)
    for k, v in DIG.items(): s = s.replace(k, f" {v} ")
    s = re.sub(r"\d", " ", s).replace("़", "").replace("ँ", "ं").replace("ङ", "ं")
    return re.sub(r"[^\w\s]", " ", s).split()
def ed(a, b):
    d = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        p, d[0] = d[0], i
        for j in range(1, len(b) + 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (a[i - 1] != b[j - 1]))
    return d[len(b)]
def work(items):
    from faster_whisper import WhisperModel
    dev = os.environ.get("DEVICE", "cpu")
    m = WhisperModel(M, device=dev, compute_type="int8_float16" if dev == "cuda" else "int8", cpu_threads=int(os.environ.get("THREADS", 8))); out = {}
    for n, text in items:
        f = str(DATA / "lines" / f"{n}.wav")
        hi = " ".join(s.text.strip() for s in m.transcribe(f, language="hi", beam_size=5, condition_on_previous_text=False)[0])
        en = " ".join(s.text.strip() for s in m.transcribe(f, language="en", beam_size=5, condition_on_previous_text=False)[0])
        r, h = words(text.replace("Decision Altitude", "").replace("…", " ")), words(hi)
        out[n] = dict(text=text, hi=hi, en=en, word_acc=round(1 - ed(r, h) / max(1, len(r)), 3),
                      cer=round(ed("".join(r), "".join(h)) / max(1, len("".join(r))), 3))
    return out
if __name__ == "__main__":
    plan = json.load(open(H / "plan_full.json"))
    items = [(n, p["text"].replace("'", "")) for n, p in plan.items() if "phrases" in p]
    only = set(sys.argv[1:])
    if only: items = [x for x in items if x[0] in only]
    cp = H / "asr_lines_full.json"; res = json.load(open(cp)) if cp.exists() else {}
    mt = lambda n: os.path.getmtime(DATA / "lines" / f"{n}.wav")
    items = [x for x in items if x[0] not in res or res[x[0]].get("mtime") != mt(x[0]) or res[x[0]].get("text") != x[1]]
    print(len(items), "lines to transcribe", flush=True)
    W = int(os.environ.get("WORKERS", 4))
    with Pool(W) as p:
        for r in p.map(work, [items[i::W] for i in range(W)]):
            for n, v in r.items():
                v["mtime"] = mt(n); res[n] = v
    json.dump(res, open(cp, "w"), ensure_ascii=False, indent=1)
    keep = {n for n, _ in [(n, p["text"]) for n, p in plan.items() if "phrases" in p]}
    res = {n: v for n, v in res.items() if n in keep}
    json.dump(res, open(cp, "w"), ensure_ascii=False, indent=1)
    v = [x for x in res.values()]
    print("lines", len(v), "mean word acc", round(sum(x["word_acc"] for x in v) / len(v), 3), "mean cer", round(sum(x["cer"] for x in v) / len(v), 3))
