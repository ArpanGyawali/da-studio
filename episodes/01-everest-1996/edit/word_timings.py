"""Word-level timings for the v2 narration (for kinetic type and overlay sync); `v3` (or any version)
as the first argument reads full_v3/ and writes words_v3.json instead.

Transcribes voice_test/full_v2/FULL_everest_1996_story_v2.wav with faster-whisper (small.en,
word timestamps) and assigns every recognised word to the timings_v2.csv line whose span
contains it. Output: edit/words_v2.json = [{line, start, end, words: [{w, s, e}]}].
Run on a compute node (sbatch word_timings.slurm [v3 [--fill-from v2]]), ~3 min with 8 CPUs:
    HF_HUB_OFFLINE=1 /data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/bin/python word_timings.py [v3]
    python3 word_timings.py v3 --fill-from v2 --fill-only     # only the fill step, on an existing words_v3.json
"""
import csv
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent
ARGS = [a for i, a in enumerate(sys.argv[1:]) if not a.startswith("--") and sys.argv[i] != "--fill-from"]
VER = ARGS[0] if ARGS else "v2"
PREV = sys.argv[sys.argv.index("--fill-from") + 1] if "--fill-from" in sys.argv else None
WAV = EP / f"voice_test/full_{VER}/FULL_everest_1996_story_{VER}.wav"
CSV = EP / f"voice_test/full_{VER}/timings_{VER}.csv"
OUT = HERE / f"words_{VER}.json"


def transcribe():
    from faster_whisper import WhisperModel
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
    print(len(words), "words;", sum(1 for o in out if not o["words"]), "lines without words")
    return out


def fill(out, prev):
    """--fill-from v2: whisper on the whole file sometimes returns no words for a short line (the name
    roll) on one run and not on another. A line left without words gets the previous version's words
    for the same text, shifted to its new start, but only when its length is the same (same audio)."""
    old = {}
    for o in json.loads((HERE / f"words_{prev}.json").read_text()):
        old.setdefault(o["line"], []).append(o)
    n = 0
    for o in out:
        cand = [p for p in old.get(o["line"], []) if p["words"] and abs((p["end"] - p["start"]) - (o["end"] - o["start"])) < 0.002]
        if not o["words"] and cand:
            d = o["start"] - cand[0]["start"]
            o["words"] = [{"w": w["w"], "s": round(w["s"] + d, 3), "e": round(w["e"] + d, 3)} for w in cand[0]["words"]]
            o["filled_from"] = prev
            n += 1
    print(f"filled {n} lines from words_{prev}.json;", sum(1 for o in out if not o["words"]), "lines without words")


out = json.loads(OUT.read_text()) if "--fill-only" in sys.argv else transcribe()
if PREV:
    fill(out, PREV)
OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False))
