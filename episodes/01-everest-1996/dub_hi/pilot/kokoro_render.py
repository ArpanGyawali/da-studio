"""Render a list of phrases with Kokoro hm_psi. Usage: kokoro_render.py job.json
job = {"out_dir": ..., "items": [{"id", "text" | "ps", "speed", "flap"?: bool, "ipa"?: bool}]}
Writes <out_dir>/<id>.wav (24 kHz) and <out_dir>/<id>.json (phonemes, duration, speed, gen time, token durations)."""
import json, sys, time
from pathlib import Path
import numpy as np, soundfile as sf, torch
sys.path.insert(0, str(Path(__file__).resolve().parent))
from kokoro import KModel, KPipeline
from pron import g2p
OLD = "/data/gpfs/projects/punim0401/Arpan/wap-std/envs/hf_cache/hub/models--hexgrad--Kokoro-82M/snapshots/f3ff3571791e39611d31c381e3a41a3af07b4987"
VOICE = "/data/gpfs/projects/punim0406/hf_cache_da/hub/models--hexgrad--Kokoro-82M/snapshots/f3ff3571791e39611d31c381e3a41a3af07b4987/voices/hm_psi.pt"
job = json.load(open(sys.argv[1]))
out = Path(job["out_dir"]); out.mkdir(parents=True, exist_ok=True)
torch.set_num_threads(int(job.get("threads", 8)))
model = KModel(repo_id="hexgrad/Kokoro-82M", config=f"{OLD}/config.json", model=f"{OLD}/kokoro-v1_0.pth").eval()
pipe = KPipeline(lang_code="h", repo_id="hexgrad/Kokoro-82M", model=model)
pack = pipe.load_voice(VOICE)
for it in job["items"]:
    if it.get("skip_existing") and (out / f"{it['id']}.wav").exists():
        continue
    ps, notes = (it["ps"], []) if "ps" in it else g2p(it["text"], it.get("flap", True), it.get("ipa", True))
    t = time.time()
    with torch.no_grad():
        o = KPipeline.infer(model, ps, pack, it["speed"])
    x = o.audio.cpu().numpy().flatten()
    dt = time.time() - t
    sf.write(out / f"{it['id']}.wav", x, 24000, subtype="PCM_16")
    tok = [p for p in ps if model.vocab.get(p) is not None]
    dur = o.pred_dur.cpu().numpy().tolist() if o.pred_dur is not None else []
    meta = {**{k: v for k, v in it.items()}, "ps": ps, "g2p_notes": notes, "audio_s": round(len(x) / 24000, 3), "gen_s": round(dt, 3),
            "tok_dur_frames": list(zip(["<s>"] + tok + ["</s>"], dur))}
    json.dump(meta, open(out / f"{it['id']}.json", "w"), ensure_ascii=False)
    print(it["id"], meta["audio_s"], "s", round(dt, 2), "s gen", flush=True)
