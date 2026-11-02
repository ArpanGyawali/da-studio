"""Render Chatterbox takes for every phrase of the plan (or a subset).
env SEEDS="7 1007", ONLY="3,16" (line numbers), PLAN=path (default DATA/plan_model.json), TAG=name for the index file.
Takes: DATA/takes/<key>_s<seed>.wav ; index: DATA/takes/index_<TAG>.json {file: {text, key, seed, gen_s, audio_s, settings}}"""
import json, os, random, sys, time
from pathlib import Path
import numpy as np, soundfile as sf, torch
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, CKPT, REF, GEN, tts_text, key
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
SEEDS = [int(s) for s in os.environ.get("SEEDS", "7 1007 2007 3007").split()]
only = {int(x) for x in os.environ["ONLY"].split(",")} if os.environ.get("ONLY") else None
plan = json.load(open(os.environ.get("PLAN", DATA / "plan_model.json")))
texts = []
for n, r in sorted(plan.items(), key=lambda kv: int(kv[0])):
    if only and int(n) not in only:
        continue
    for p, tag, _ in r["phrases"]:
        t = tts_text(p)
        if t not in texts:
            texts.append(t)
m = ChatterboxMultilingualTTS.from_local(CKPT, "cuda")
m.prepare_conditionals(str(REF), exaggeration=GEN["exaggeration"])
out = DATA / "takes"; out.mkdir(parents=True, exist_ok=True)
idx_p = out / f"index_{os.environ.get('TAG', 'main')}.json"
idx = json.load(open(idx_p)) if idx_p.exists() else {}
t0 = time.time(); done = 0
for t in texts:
    k = key(t)
    for sd in SEEDS:
        f = f"{k}_s{sd}.wav"
        if (out / f).exists():
            continue
        random.seed(sd); np.random.seed(sd); torch.manual_seed(sd); torch.cuda.manual_seed_all(sd)
        a = time.time()
        w = m.generate(t, language_id="hi", **GEN)
        torch.cuda.synchronize()
        x = w.squeeze().numpy()
        sf.write(out / f, x, m.sr, subtype="PCM_16")
        idx[f] = dict(text=t, key=k, seed=sd, gen_s=round(time.time() - a, 2), audio_s=round(len(x) / m.sr, 2), **GEN)
        done += 1
        if done % 20 == 0:
            json.dump(idx, open(idx_p, "w"), ensure_ascii=False)
            print(f"{done} takes, {time.time() - t0:.0f} s", flush=True)
json.dump(idx, open(idx_p, "w"), ensure_ascii=False)
print(f"done: {done} new takes in {time.time() - t0:.0f} s; {len(texts)} phrases")
