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
prev = json.load(open(HERE / "takes_hi.json")) if (HERE / "takes_hi.json").exists() else {}
for lid, text in H.NEW.items():
    if lid in prev and prev[lid].get("take", "").startswith(lid + "_s") and (HERE / f"{lid}.wav").exists():
        out[lid] = prev[lid]   # already picked (and trimmed): keep
        continue
    rows = []
    for f in sorted(H.TAKES.glob(f"{lid}_s*.wav")):
        heard, ws = asr(f)
        rows.append({"f": f, "heard": heard, "words": ws, "cer": cer(text, heard), "dur": dur(f)})
        print(lid, f.name, round(rows[-1]["cer"], 3), round(rows[-1]["dur"], 2), heard, flush=True)
    med = statistics.median(r["dur"] for r in rows)
    best = sorted(rows, key=lambda r: (round(r["cer"], 2), abs(r["dur"] - med)))[0]
    dst = HERE / f"{lid}.wav"
    # trim the take's edges (-45 dB, 50 ms before / 120 ms after) and shift its word times
    with wave.open(str(best["f"])) as w:
        sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768
    e = np.convolve(np.abs(x), np.ones(int(0.01 * sr)) / int(0.01 * sr), "same")
    idx = np.where(e > 10 ** (-45 / 20))[0]
    a, b = max(0, idx[0] - int(0.05 * sr)), min(len(x), idx[-1] + int(0.12 * sr))
    y = x[a:b].copy()
    n = int(0.01 * sr)
    y[:n] *= np.linspace(0, 1, n)
    y[-n:] *= np.linspace(1, 0, n)
    with wave.open(str(dst), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
    off = a / sr
    best["dur"] = len(y) / sr
    best["words"] = [{**w, "s": max(0.0, w["s"] - off), "e": max(0.05, w["e"] - off)} for w in best["words"]]
    out[lid] = {"file": f"../voice_hi/{lid}.wav", "take": best["f"].stem, "dur": round(best["dur"], 3), "cer": round(best["cer"], 3),
                "heard": best["heard"], "words": [{"s": w["s"], "e": w["e"]} for w in best["words"]], "text": text}
TEXT.update(H.PARTIAL)
for lid in list(H.REUSE) + list(H.PARTIAL):
    if lid in prev and prev[lid].get("take") == "dub stem":
        out[lid] = prev[lid]
        continue
    f = HERE / f"{lid}.wav"
    heard, ws = asr(f)
    out[lid] = {"file": f"../voice_hi/{lid}.wav", "take": "dub stem", "dur": round(dur(f), 3), "cer": round(cer(TEXT[lid], heard), 3),
                "heard": heard, "words": [{"s": w["s"], "e": w["e"]} for w in ws], "text": TEXT[lid]}
    print(lid, "reuse", out[lid]["cer"], heard, flush=True)
(HERE / "takes_hi.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
for k, v in out.items():
    print(f"{k}: {v['take']}  {v['dur']:.2f} s  CER {v['cer']:.3f}  heard: {v['heard']}")
