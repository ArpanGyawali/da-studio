"""Kokoro-82M Hindi (lang 'h', espeak-ng hi G2P) voice tests. Model from wap-std cache (read-only), voices from punim0406."""
import json, time
from pathlib import Path
import numpy as np, soundfile as sf, torch
from kokoro import KModel, KPipeline
HERE = Path(__file__).resolve().parent
OLD = "/data/gpfs/projects/punim0401/Arpan/wap-std/envs/hf_cache/hub/models--hexgrad--Kokoro-82M/snapshots/f3ff3571791e39611d31c381e3a41a3af07b4987"
NEW = "/data/gpfs/projects/punim0406/hf_cache_da/hub/models--hexgrad--Kokoro-82M/snapshots/f3ff3571791e39611d31c381e3a41a3af07b4987"
lines = json.load(open(HERE / "lines_hi.json"))
extra = HERE / "lines_dub.json"
if extra.exists():
    lines.update({k: v for k, v in json.load(open(extra)).items() if not k.startswith("_")})
import os
if os.environ.get("ONLY"): lines = {k: v for k, v in lines.items() if k in os.environ["ONLY"].split(",")}
dev = "cuda" if torch.cuda.is_available() else "cpu"
model = KModel(repo_id="hexgrad/Kokoro-82M", config=f"{OLD}/config.json", model=f"{OLD}/kokoro-v1_0.pth").to(dev).eval()
pipe = KPipeline(lang_code="h", repo_id="hexgrad/Kokoro-82M", model=model)
SPEEDS = {1: 0.90, 2: 1.00}
timing = {}
for v in ["hm_omega", "hm_psi"]:
    for lid, text in lines.items():
        for take, sp in SPEEDS.items():
            t = time.time()
            parts, phon = [], []
            for r in pipe(text, voice=f"{NEW}/voices/{v}.pt", speed=sp, split_pattern=None):
                parts.append(r.audio.cpu().numpy().flatten()); phon.append(r.phonemes)
            dt = time.time() - t
            x = np.concatenate(parts)
            out = HERE / "raw" / f"kokoro_{v}_{lid}_t{take}.wav"
            sf.write(out, x, 24000, subtype="PCM_16")
            timing[out.name] = {"gen_s": round(dt, 2), "audio_s": round(len(x) / 24000, 2), "speed": sp, "phonemes": " | ".join(phon)}
            print(out.name, timing[out.name]["audio_s"], "s in", round(dt, 2), "s", flush=True)
json.dump(timing, open(HERE / "raw" / f"timing_kokoro{os.environ.get('ONLY','')}.json", "w"), indent=1, ensure_ascii=False)
