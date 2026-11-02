"""Hindi ASR check with faster-whisper small (multilingual), no prompt, CPU int8. Run in wap-studio .venv, HF offline."""
import json, re, unicodedata, sys
from pathlib import Path
from faster_whisper import WhisperModel
HERE = Path(__file__).resolve().parent
M = "/data/gpfs/projects/punim0406/hf_cache_da/hub/models--Systran--faster-whisper-small/snapshots/536b0662742c02347bc0e980a01041f333bce120"
lines = json.load(open(HERE / "lines_hi.json"))
if (HERE / "lines_dub.json").exists(): lines.update({k: v for k, v in json.load(open(HERE / "lines_dub.json")).items() if not k.startswith("_")})
DIG = {"1996": "उन्नीस सौ छियानवे", "2.10": "दो बजकर दस", "2:10": "दो बजकर दस", "10": "दस", "2": "दो", "1": "एक", "8": "आठ"}
def norm(s):
    s = unicodedata.normalize("NFC", s)
    for k, v in DIG.items(): s = re.sub(rf"(?<![\d.:]){re.escape(k)}(?![\d.:])", f" {v} ", s)
    s = s.replace("़", "").replace("ँ", "ं")   # nukta and chandrabindu spelling variants are not pronunciation errors here
    s = re.sub(r"[^\w\s]", " ", s)
    return s.split()
def wer(r, h):
    d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        p, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (r[i - 1] != h[j - 1]))
    return d[len(h)]
m = WhisperModel(M, device="cpu", compute_type="int8", cpu_threads=8)
res = json.load(open(HERE / "raw" / "asr.json")) if (HERE / "raw" / "asr.json").exists() else {}
for p in [q for q in sorted(HERE.glob("*_take[12].wav")) if q.stem not in res]:
    lid = re.search(r"_([a-z0-9]+)_take\d$", p.stem).group(1)
    segs, _ = m.transcribe(str(p), language="hi", beam_size=5, condition_on_previous_text=False, vad_filter=False)
    hyp = " ".join(s.text.strip() for s in segs)
    r, h = norm(lines[lid]), norm(hyp)
    e = wer(r, h)
    res[p.stem] = {"hyp": hyp, "errors": e, "ref_words": len(r), "word_acc": round(1 - e / len(r), 3)}
    print(p.stem, res[p.stem]["word_acc"], hyp, flush=True)
json.dump(res, open(HERE / "raw" / "asr.json", "w"), indent=1, ensure_ascii=False)
