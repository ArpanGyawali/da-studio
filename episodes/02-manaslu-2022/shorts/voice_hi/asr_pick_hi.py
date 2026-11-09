"""Hindi word check + pick (studio .venv: faster-whisper small, language "hi", as the dub's asr_full.py).
NEW takes: the lowest character error rate (punctuation and nukta-insensitive), then the length nearest the takes'
median; REUSE pieces (cut from the dub stem) are transcribed for their word times only.
Writes takes_hi.json (file, dur, words[{s,e}], cer, heard) for build_shorts.py."""
import json, re, statistics, sys, unicodedata, wave
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lines_hi as H
from faster_whisper import WhisperModel
HERE = Path(__file__).resolve().parent
TEXT = {**H.NEW}
for r in __import__("csv").DictReader(open(HERE.parents[1] / "dub_hi" / "dub_lines_hi.csv")):
    if r["id"] in H.REUSE:
        TEXT[r["id"]] = r["hindi"]


def norm(t):
    t = unicodedata.normalize("NFC", t).replace("़", "")
    return re.sub(r"[^ऀ-ॿ0-9a-z]", "", t.lower())


def cer(a, b):
    a, b = norm(a), norm(b)
    d = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, cb in enumerate(b, 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (ca != cb))
    return d[len(b)] / max(1, len(a))


def dur(f):
    with wave.open(str(f)) as w:
        return w.getnframes() / w.getframerate()


m = WhisperModel("/data/gpfs/projects/punim0406/hf_cache_da/hub/models--Systran--faster-whisper-small/snapshots/536b0662742c02347bc0e980a01041f333bce120", device="cpu", compute_type="int8")  # the dub's model


def asr(f):
    segs, _ = m.transcribe(str(f), language="hi", beam_size=5, word_timestamps=True, condition_on_previous_text=False)
    segs = list(segs)
    return " ".join(s.text.strip() for s in segs), [{"s": round(w.start, 3), "e": round(w.end, 3), "w": w.word.strip()} for s in segs for w in (s.words or [])]


out = {}
for lid, text in H.NEW.items():
    rows = []
    for f in sorted(H.TAKES.glob(f"{lid}_s*.wav")):
        heard, ws = asr(f)
        rows.append({"f": f, "heard": heard, "words": ws, "cer": cer(text, heard), "dur": dur(f)})
        print(lid, f.name, round(rows[-1]["cer"], 3), round(rows[-1]["dur"], 2), heard, flush=True)
    med = statistics.median(r["dur"] for r in rows)
    best = sorted(rows, key=lambda r: (round(r["cer"], 2), abs(r["dur"] - med)))[0]
    dst = HERE / f"{lid}.wav"
    dst.write_bytes(best["f"].read_bytes())
    out[lid] = {"file": f"../voice_hi/{lid}.wav", "take": best["f"].stem, "dur": round(best["dur"], 3), "cer": round(best["cer"], 3),
                "heard": best["heard"], "words": [{"s": w["s"], "e": w["e"]} for w in best["words"]], "text": text}
for lid in H.REUSE:
    f = HERE / f"{lid}.wav"
    heard, ws = asr(f)
    out[lid] = {"file": f"../voice_hi/{lid}.wav", "take": "dub stem", "dur": round(dur(f), 3), "cer": round(cer(TEXT[lid], heard), 3),
                "heard": heard, "words": [{"s": w["s"], "e": w["e"]} for w in ws], "text": TEXT[lid]}
    print(lid, "reuse", out[lid]["cer"], heard, flush=True)
(HERE / "takes_hi.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
for k, v in out.items():
    print(f"{k}: {v['take']}  {v['dur']:.2f} s  CER {v['cer']:.3f}  heard: {v['heard']}")
