"""Pick one Chatterbox take per phrase: Hindi Whisper char error vs the phrase text, plus a penalty when the
take's length is far from candidate A's phrase (catches runaway or clipped takes). Writes phr_b/select.json."""
import json, math, re, sys
from pathlib import Path
import numpy as np
from faster_whisper.audio import decode_audio
from faster_whisper import WhisperModel
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H))
from asr_lines import norm, ed, M
from alib import trim
plan = json.load(open(H / "plan_a.json"))["lines"]
timing = json.load(open(H / "phr_b/raw/timing.json"))
m = WhisperModel(M, device="cpu", compute_type="int8", cpu_threads=8)
sel = {}
cp = H / "phr_b/asr_cache.json"; cache = json.load(open(cp)) if cp.exists() else {}
for f, t in sorted(timing.items()):
    n, i = map(int, re.match(r"L(\d+)_p(\d+)_s", f).groups())
    pa = plan[str(n)]["phrases"][i]
    x = decode_audio(str(H / "phr_b/raw" / f), sampling_rate=16000); d = len(trim(x, 16000)) / 16000
    ck = f"{f}|{t['text']}|{t['gen_s']}"
    if ck not in cache:
        cache[ck] = " ".join(s.text.strip() for s in m.transcribe(str(H / "phr_b/raw" / f), language="hi", beam_size=5, condition_on_previous_text=False)[0])
    hyp = cache[ck]
    r, h = "".join(norm(t["text"])), "".join(norm(hyp))
    cer = ed(r, h) / max(1, len(r)); ratio = d / pa["dur"]
    cost = cer + 0.5 * abs(math.log(ratio)) + (1.0 if not 0.6 < ratio < 1.7 else 0.0)
    key = f"L{n:02d}_p{i}"
    print(f, round(cer, 3), round(ratio, 2), hyp, flush=True)
    if key not in sel or cost < sel[key]["cost"]:
        sel[key] = dict(file=f, seed=t["seed"], cer=round(cer, 3), ratio=round(ratio, 3), cost=round(cost, 3), hyp=hyp, text=t["text"])
json.dump(sel, open(H / "phr_b/select.json", "w"), ensure_ascii=False, indent=1)
json.dump(cache, open(cp, "w"), ensure_ascii=False, indent=0)
print("mean chosen cer", round(np.mean([v["cer"] for v in sel.values()]), 3))
