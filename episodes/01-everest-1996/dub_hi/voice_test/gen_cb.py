"""Chatterbox Multilingual (hi) voice tests. Weights: punim0406 HF cache (offline). Writes raw/*.wav + raw/timing_cb${ONLY}.json."""
import json, random, sys, time
from pathlib import Path
import numpy as np, soundfile as sf, torch
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
HERE = Path(__file__).resolve().parent
CKPT = "/data/gpfs/projects/punim0406/hf_cache_da/hub/models--ResembleAI--chatterbox/snapshots/5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18"
ONYX = "/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/voice_test/refs/ref_am_onyx.wav"
lines = json.load(open(HERE / "lines_hi.json"))
extra = HERE / "lines_dub.json"   # the dub script's own versions, if present
if extra.exists():
    lines.update({k: v for k, v in json.load(open(extra)).items() if not k.startswith("_")})
import os
if os.environ.get("ONLY"): lines = {k: v for k, v in lines.items() if k in os.environ["ONLY"].split(",")}
# name: (reference or None = built-in default voice, exaggeration, cfg_weight, temperature)
CANDS = {
    "cb_onyx":        (ONYX, 0.66, 0.25, 0.75),   # English "calm" onyx s3 settings
    "cb_default":     (None, 0.66, 0.25, 0.75),   # MTL built-in voice, same settings
    "cb_onyx_cfg0":   (ONYX, 0.50, 0.00, 0.75),   # Resemble's advice for cross-language refs: cfg 0 cuts accent transfer
    "cb_onyx_x05c05": (ONYX, 0.50, 0.50, 0.75),   # model defaults for exaggeration / cfg
}
SEEDS = {1: 7, 2: 1007}
dev = "cuda" if torch.cuda.is_available() else "cpu"
t0 = time.time(); m = ChatterboxMultilingualTTS.from_local(CKPT, dev); print(f"loaded in {time.time()-t0:.0f}s on {dev}", flush=True)
default_conds = m.conds
timing = {}
for name, (ref, ex, cfg, temp) in CANDS.items():
    if ref is None:
        m.conds = default_conds
    for lid, text in lines.items():
        for take, seed in SEEDS.items():
            random.seed(seed); np.random.seed(seed); torch.manual_seed(seed); torch.cuda.manual_seed_all(seed)
            t = time.time()
            wav = m.generate(text, language_id="hi", audio_prompt_path=ref, exaggeration=ex, cfg_weight=cfg, temperature=temp)
            if dev == "cuda": torch.cuda.synchronize()
            dt = time.time() - t
            x = wav.squeeze().numpy()
            out = HERE / "raw" / f"{name}_{lid}_t{take}.wav"
            sf.write(out, x, m.sr, subtype="PCM_16")
            timing[out.name] = {"gen_s": round(dt, 2), "audio_s": round(len(x) / m.sr, 2), "seed": seed,
                                "ref": ref, "exaggeration": ex, "cfg_weight": cfg, "temperature": temp}
            print(out.name, timing[out.name]["audio_s"], "s audio in", round(dt, 1), "s", flush=True)
json.dump(timing, open(HERE / "raw" / f"timing_cb{os.environ.get('ONLY','')}.json", "w"), indent=1, ensure_ascii=False)
