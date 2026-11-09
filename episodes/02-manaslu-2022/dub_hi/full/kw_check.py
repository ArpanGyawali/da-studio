"""Key-word check (added 10 Nov 2026 after the creator heard c04's 'ख़तरनाक' as 'ऊँची'): for every take whose text
contains 'ख़तरनाक' (or the plain-ख spelling the voice is now given), Hindi Whisper (word timestamps) must hear the
word itself (closest spelling to खतरनाक, word by word), and an English pass of the same take should contain 'danger'.
Writes DATA/asr/keyword.json {file: {kw, heard, sim, prob, dur, hyp, en, en_dangerous}}. wap-studio .venv, CPU pool."""
import difflib, glob, json, os, re, unicodedata
from multiprocessing import Pool
from pathlib import Path
DATA = Path("/data/gpfs/projects/punim0406/da_dub_hi/ep02")
M = "/data/gpfs/projects/punim0406/hf_cache_da/hub/models--Systran--faster-whisper-small/snapshots/536b0662742c02347bc0e980a01041f333bce120"
KW = "खतरनाक"
def n(s): return re.sub(r"[\s,।?!.:;'\"\-]", "", unicodedata.normalize("NFC", s).replace("़", ""))
def work(items):
    from faster_whisper import WhisperModel
    m = WhisperModel(M, device="cpu", compute_type="int8", cpu_threads=int(os.environ.get("THREADS", 4)))
    out = {}
    for f, text in items:
        p = str(DATA / "takes" / f)
        segs, _ = m.transcribe(p, language="hi", beam_size=5, condition_on_previous_text=False, word_timestamps=True, max_new_tokens=120)
        words = [w for s in segs for w in (s.words or [])]
        best = None
        for w in words:
            hw = n(w.word)
            if hw[:1] in "खक" and len(hw) >= 3:
                sim = difflib.SequenceMatcher(None, hw, KW).ratio()
                if sim >= 0.6:
                    c = dict(sim=round(sim, 2), prob=round(w.probability, 3), dur=round(w.end - w.start, 2), heard=w.word.strip())
                    if best is None or (c["sim"], c["prob"]) > (best["sim"], best["prob"]):
                        best = c
        en = " ".join(x.text.strip() for x in m.transcribe(p, language="en", beam_size=1, condition_on_previous_text=False, max_new_tokens=80)[0])
        out[f] = dict(kw=KW, text=text, hyp=" ".join(w.word.strip() for w in words), en=en, en_dangerous=bool(re.search(r"(?i)danger", en)),
                      **(best or dict(sim=0.0, prob=0.0, dur=0.0, heard="")))
    return out
if __name__ == "__main__":
    idx = {}
    for p in glob.glob(str(DATA / "takes/index_*.json")): idx.update(json.load(open(p)))
    items = [(f, v["text"]) for f, v in sorted(idx.items()) if (DATA / "takes" / f).exists() and n(KW) in n(v["text"])]
    W = int(os.environ.get("WORKERS", 8)); res = {}
    with Pool(W) as pool:
        for r in pool.map(work, [items[i::W] for i in range(W)]):
            res.update(r)
    json.dump(res, open(DATA / "asr/keyword.json", "w"), ensure_ascii=False, indent=1)
    for f, v in sorted(res.items(), key=lambda kv: (kv[1]["text"], -kv[1]["sim"], -kv[1]["prob"])):
        print(f"{'EN' if v['en_dangerous'] else '--'} {v['sim']:.2f} {v['prob']:.2f} {v['dur']:.2f} {f} | {v['text'][:30]} | {v['heard']} | {v['en'][:70]}")
