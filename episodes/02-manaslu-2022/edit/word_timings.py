"""Word-level timings for the episode 02 narration (for cuts and kinetic type that land on a word).

Transcribes voice/full/ep02_narration_AP.mp3 with faster-whisper (small.en, word timestamps) and assigns each
recognised word to the timeline_AP.csv line whose span contains it. Word times are stored RELATIVE to the line
start, so a re-rendered line elsewhere (which shifts later lines) does not invalidate them: build_edl.py adds the
line's current start. Re-run only when a line's own audio changes.

    sbatch word_timings.slurm            # ~3 min on 8 CPUs -> words_AP.json = {line_id: [{w, s, e}]}
"""
import csv
import json
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent
AUDIO = EP / "voice/full/ep02_narration_AP.mp3"
CSV = EP / "voice/full/timeline_AP.csv"
OUT = HERE / "words_AP.json"

from faster_whisper import WhisperModel  # noqa: E402

lines = list(csv.DictReader(open(CSV)))
model = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=int(os.environ.get("OMP_NUM_THREADS", "4")))
segs, _ = model.transcribe(str(AUDIO), word_timestamps=True, beam_size=5, vad_filter=False, condition_on_previous_text=False)
words = [{"w": w.word.strip(), "s": w.start, "e": w.end} for s in segs for w in (s.words or [])]
out = {}
for r in lines:
    a, b = float(r["start"]), float(r["end"])
    mine = [w for w in words if a - 0.25 <= (w["s"] + w["e"]) / 2 <= b + 0.25]
    out[r["id"]] = {"start": a, "end": b, "text": r["text"],
                    "words": [{"w": w["w"], "s": round(w["s"] - a, 3), "e": round(w["e"] - a, 3)} for w in mine]}
print(len(words), "words;", sum(1 for o in out.values() if not o["words"]), "lines without words")
OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False))
