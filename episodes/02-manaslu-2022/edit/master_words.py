"""Whisper word times for the captions, in programme seconds.

    sbatch master_words.slurm          -> words_master_v5.json (the v5 master: music + sfx under the voice)
    sbatch master_words.slurm stem     -> words_stem_v5.json   (voice/full/ep02_narration_AP.mp3, lag 0 in the master)
"""
import sys
import json
import os
from pathlib import Path

from faster_whisper import WhisperModel

HERE = Path(__file__).resolve().parent
STEM = len(sys.argv) > 1 and sys.argv[1] == "stem"
SRC = str(HERE.parent / "voice/full/ep02_narration_AP.mp3") if STEM else \
    "/data/gpfs/projects/punim0406/da_render/ep02_edit/v5/Ep02-Episode_v5_1080p_mix_v5.mp4"
model = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=int(os.environ.get("OMP_NUM_THREADS", "4")))
segs, _ = model.transcribe(SRC, word_timestamps=True, beam_size=5, vad_filter=False, condition_on_previous_text=False)
words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in (s.words or [])]
(HERE / ("words_stem_v5.json" if STEM else "words_master_v5.json")).write_text(json.dumps(words, indent=0, ensure_ascii=False))
print(len(words), "words")
