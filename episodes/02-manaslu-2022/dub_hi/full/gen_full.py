"""Render Chatterbox takes for every phrase of the plan (episode 01's gen_full.py; seeds per mood).
env ONLY="c01,f02" (ids), EXTRA_SEEDS="6007 7007" (added to every phrase of ONLY), SHARD=i/n (array split), TAG=index name.
Takes: DATA/takes/<key>_s<seed>.wav ; index: DATA/takes/index_<TAG>.json {file: {text, key, seed, gen_s, audio_s, settings}}"""
import json, os, random, sys, time
from pathlib import Path
import numpy as np, soundfile as sf, torch
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, CKPT, REF, GEN, SEEDS, tts_text, key
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
only = set(os.environ["ONLY"].split(",")) if os.environ.get("ONLY") else None
extra = [int(s) for s in os.environ.get("EXTRA_SEEDS", "").split()]
plan = json.load(open(DATA / "plan_model.json"))
jobs = []          # (text, seeds)
seen = {}
for lid, r in plan.items():
    if only and lid not in only:
        continue
    for p, tag, _ in r["phrases"]:
        t = tts_text(p)
        sd = SEEDS[r["mood"]] + extra
        if t in seen:
            seen[t] = sorted(set(seen[t]) | set(sd))
        else:
            seen[t] = list(sd)
TESTS = os.environ.get("TESTS")          # name-variant tests: file with one phrase per line
if TESTS:
    for l in open(TESTS, encoding="utf-8"):
        if l.strip():
            seen.setdefault(l.strip(), [int(x) for x in os.environ.get("TEST_SEEDS", "7 1007 2007").split()])
jobs = sorted(seen.items())
if os.environ.get("SHARD"):
    i, n = map(int, os.environ["SHARD"].split("/"))
    jobs = jobs[i::n]
m = ChatterboxMultilingualTTS.from_local(CKPT, "cuda")
m.prepare_conditionals(str(REF), exaggeration=GEN["exaggeration"])
out = DATA / "takes"; out.mkdir(parents=True, exist_ok=True)
idx_p = out / f"index_{os.environ.get('TAG', 'main')}.json"
idx = json.load(open(idx_p)) if idx_p.exists() else {}
t0 = time.time(); done = 0
for t, seeds in jobs:
    k = key(t)
    for sd in seeds:
        f = f"{k}_s{sd}.wav"
        if (out / f).exists():
            idx.setdefault(f, dict(text=t, key=k, seed=sd, **GEN))
            continue
        random.seed(sd); np.random.seed(sd); torch.manual_seed(sd); torch.cuda.manual_seed_all(sd)
        a = time.time()
        w = m.generate(t, language_id="hi", **GEN)
        torch.cuda.synchronize()
        x = w.squeeze().numpy()
        sf.write(out / f, x, m.sr, subtype="PCM_16")
        idx[f] = dict(text=t, key=k, seed=sd, gen_s=round(time.time() - a, 2), audio_s=round(len(x) / m.sr, 2), **GEN)
        done += 1
        if done % 25 == 0:
            json.dump(idx, open(idx_p, "w"), ensure_ascii=False)
            print(f"{done} takes, {time.time() - t0:.0f} s", flush=True)
json.dump(idx, open(idx_p, "w"), ensure_ascii=False)
print(f"done: {done} new takes in {time.time() - t0:.0f} s; {len(jobs)} phrases")
