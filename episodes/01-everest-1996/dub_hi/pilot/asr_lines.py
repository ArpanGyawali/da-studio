"""ASR check of assembled lines: asr_lines.py a|b. Hindi Whisper small (word acc, char err vs the line text) and
English-mode Whisper (a rough back-translation: shows whether loanwords and names came through)."""
import json, re, sys, unicodedata
from pathlib import Path
from faster_whisper import WhisperModel
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
from direction import LINES
M = "/data/gpfs/projects/punim0406/hf_cache_da/hub/models--Systran--faster-whisper-small/snapshots/536b0662742c02347bc0e980a01041f333bce120"
DIG = {"1996": "उन्नीस सौ छियानवे", "96": "छियानवे", "95": "पंचानवे", "90": "नब्बे", "36": "छत्तीस", "35": "पैंतीस", "39": "उनतालीस", "46": "छियालीस",
       "65,000": "पैंसठ हज़ार", "65000": "पैंसठ हज़ार", "330": "तीन सौ तीस", "70": "सत्तर", "10": "दस", "8": "आठ", "4": "चार", "2": "दो", "1": "एक"}
def norm(s):
    s = unicodedata.normalize("NFC", s)
    for k, v in sorted(DIG.items(), key=lambda kv: -len(kv[0])):
        s = re.sub(rf"(?<![\d.,:]){re.escape(k)}(?![\d,:])", f" {v} ", s)
    s = s.replace("़", "").replace("ँ", "ं")
    return re.sub(r"[^\w\s]", " ", s).split()
def ed(a, b):
    d = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        p, d[0] = d[0], i
        for j in range(1, len(b) + 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (a[i - 1] != b[j - 1]))
    return d[len(b)]
def score(ref, hyp):
    r, h = norm(ref), norm(hyp)
    return 1 - ed(r, h) / len(r), ed("".join(r), "".join(h)) / len("".join(r))
if __name__ == "__main__":
    c = sys.argv[1]
    m = WhisperModel(M, device="cpu", compute_type="int8", cpu_threads=8)
    res = {}
    for n, ph in LINES.items():
        f = H / f"lines_{c}" / f"L{n:02d}.wav"
        ref = " ".join(p for p, _, _ in ph).replace("'", "")
        hi = " ".join(s.text.strip() for s in m.transcribe(str(f), language="hi", beam_size=5, condition_on_previous_text=False)[0])
        en = " ".join(s.text.strip() for s in m.transcribe(str(f), language="en", beam_size=5, condition_on_previous_text=False)[0])
        wa, cer = score(ref, hi)
        res[n] = dict(ref=ref, hi=hi, en=en, word_acc=round(wa, 3), cer=round(cer, 3))
        print(n, round(wa, 2), round(cer, 3), "|", hi, "|", en, flush=True)
    res["mean"] = dict(word_acc=round(sum(r["word_acc"] for r in res.values()) / len(LINES), 3),
                       cer=round(sum(r["cer"] for r in res.values() if isinstance(r, dict) and "cer" in r) / len(LINES), 3))
    print("MEAN", res["mean"])
    json.dump(res, open(H / f"asr_{c}.json", "w"), ensure_ascii=False, indent=1)
