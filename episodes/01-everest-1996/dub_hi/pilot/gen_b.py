"""Candidate B raw takes: Chatterbox Multilingual (hi), voice reference psi_ref.wav (synthetic Kokoro hm_psi, no
real person), every phrase of direction.LINES x SEEDS -> phr_b/raw/LNN_pK_sSEED.wav + phr_b/raw/timing.json.
Env ONLY=3,4 limits to those lines."""
import json, os, random, sys, time
from pathlib import Path
import numpy as np, soundfile as sf, torch
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H))
from direction import LINES
from pron import text_fix
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
CKPT = "/data/gpfs/projects/punim0406/hf_cache_da/hub/models--ResembleAI--chatterbox/snapshots/5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18"
SEEDS = [int(s) for s in os.environ.get("SEEDS", "7 1007 2007").split()]
EXAG, CFG, TEMP = float(os.environ.get("EXAG", 0.55)), float(os.environ.get("CFG", 0.5)), 0.75
only = {int(x) for x in os.environ["ONLY"].split(",")} if os.environ.get("ONLY") else None
m = ChatterboxMultilingualTTS.from_local(CKPT, "cuda")
m.prepare_conditionals(str(H / "psi_ref.wav"), exaggeration=EXAG)
out = H / "phr_b/raw"; out.mkdir(parents=True, exist_ok=True)
tj = out / "timing.json"; timing = json.load(open(tj)) if tj.exists() else {}
for n, phrases in LINES.items():
    if only and n not in only:
        continue
    for i, (p, tag, _) in enumerate(phrases):
        text = text_fix(p).replace("'", "").strip()
        for sd in SEEDS:
            random.seed(sd); np.random.seed(sd); torch.manual_seed(sd); torch.cuda.manual_seed_all(sd)
            t = time.time()
            w = m.generate(text, language_id="hi", exaggeration=EXAG, cfg_weight=CFG, temperature=TEMP)
            torch.cuda.synchronize(); dt = time.time() - t
            x = w.squeeze().numpy(); f = f"L{n:02d}_p{i}_s{sd}.wav"
            sf.write(out / f, x, m.sr, subtype="PCM_16")
            timing[f] = dict(text=text, tag=tag, seed=sd, gen_s=round(dt, 2), audio_s=round(len(x) / m.sr, 2), exaggeration=EXAG, cfg_weight=CFG, temperature=TEMP)
            print(f, timing[f]["audio_s"], "s in", timing[f]["gen_s"], flush=True)
json.dump(timing, open(tj, "w"), ensure_ascii=False, indent=1)
