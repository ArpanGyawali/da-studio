"""Word-level timings for the v2 narration (for kinetic type and overlay sync).

Transcribes voice_test/full_v2/FULL_everest_1996_story_v2.wav with faster-whisper (small.en,
word timestamps) and assigns every recognised word to the timings_v2.csv line whose span
contains it. Output: edit/words_v2.json = [{line, start, end, words: [{w, s, e}]}].
Run on a compute node (sbatch word_timings.slurm), ~3 min with 8 CPUs:
    HF_HUB_OFFLINE=1 /data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/bin/python word_timings.py
"""
import csv
import json
import os
from pathlib import Path

from faster_whisper import WhisperModel

HERE = Path(__file__).resolve().parent
EP = HERE.parent
WAV = EP / "voice_test/full_v2/FULL_everest_1996_story_v2.wav"
CSV = EP / "voice_test/full_v2/timings_v2.csv"

lines = [r for r in csv.DictReader(open(CSV)) if r["kind"] == "line"]
model = WhisperModel("small.en", device="cpu", compute_type="int8",
                     cpu_threads=int(os.environ.get("OMP_NUM_THREADS", "4")))
segs, _ = model.transcribe(str(WAV), word_timestamps=True, beam_size=5,
                           vad_filter=False, condition_on_previous_text=False)
words = []
for s in segs:
    for w in s.words or []:
        words.append({"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)})
out = []
for r in lines:
    a, b = float(r["start_s"]), float(r["end_s"])
    mine = [w for w in words if (w["s"] + w["e"]) / 2 >= a - 0.25 and (w["s"] + w["e"]) / 2 <= b + 0.25]
    out.append({"line": r["line"], "start": a, "end": b, "words": mine})
(HERE / "words_v2.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
print(len(words), "words;", sum(1 for o in out if not o["words"]), "lines without words")
