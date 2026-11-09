"""GPU: 8 takes per NEW Hindi line with the dub's exact model, reference and settings (chatterbox env)."""
import json, random, sys
from pathlib import Path
import numpy as np, soundfile as sf, torch
sys.path.insert(0, "/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/02-manaslu-2022/dub_hi/full")
from common import CKPT, REF, GEN, tts_text   # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lines_hi as H   # noqa: E402
from chatterbox.mtl_tts import ChatterboxMultilingualTTS   # noqa: E402
m = ChatterboxMultilingualTTS.from_local(CKPT, "cuda")
m.prepare_conditionals(str(REF), exaggeration=GEN["exaggeration"])
H.TAKES.mkdir(parents=True, exist_ok=True)
for lid, text in H.NEW.items():
    for sd in H.SEEDS:
        f = H.TAKES / f"{lid}_s{sd}.wav"
        if f.exists():
            continue
        random.seed(sd); np.random.seed(sd); torch.manual_seed(sd); torch.cuda.manual_seed_all(sd)
        w = m.generate(tts_text(text), language_id="hi", **GEN)
        sf.write(f, w.squeeze().numpy(), m.sr, subtype="PCM_16")
        f.with_suffix(".json").write_text(json.dumps({"id": lid, "seed": sd, "text": text, "tts": tts_text(text), **GEN, "ref": str(REF)}, ensure_ascii=False))
        print(lid, sd, flush=True)
