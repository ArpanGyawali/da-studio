"""ASR (faster-whisper small, hi, beam 5, CPU) for a list of wavs: asr_files.py out.json f1.wav f2.wav ..."""
import json, sys
from faster_whisper import WhisperModel
M = "/data/gpfs/projects/punim0406/hf_cache_da/hub/models--Systran--faster-whisper-small/snapshots/536b0662742c02347bc0e980a01041f333bce120"
m = WhisperModel(M, device="cpu", compute_type="int8", cpu_threads=8)
res = {}
for f in sys.argv[2:]:
    segs, _ = m.transcribe(f, language=__import__("os").environ.get("LANG_ASR","hi"), beam_size=5, condition_on_previous_text=False)
    res[f] = " ".join(s.text.strip() for s in segs); print(f.split("/")[-1], "|", res[f], flush=True)
json.dump(res, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
