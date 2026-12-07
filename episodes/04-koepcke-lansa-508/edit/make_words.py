"""Word timings for the W() anchors in build_edl.py: Whisper word timestamps per picked line, relative to the line start.
Usage: python make_words.py PICKS_DIR LINES_FILE OUT.json [--model small.en] [--device cpu]
Each picked line wav is placed whole at its timeline start by assemble_episode.py, so times inside the wav are times
inside the line. Output: {"<line id>": {"words": [{"w": "word", "s": 0.12, "e": 0.40}, ...]}, ...}
"""
import json
import sys
from pathlib import Path

from faster_whisper import WhisperModel

args = sys.argv[1:]
opt = {"--model": "small.en", "--device": "cpu"}
for k in list(opt):
    if k in args:
        i = args.index(k)
        opt[k] = args[i + 1]
        del args[i:i + 2]
picks, lines_file, out = Path(args[0]), Path(args[1]), Path(args[2])

ids = [ln.split("|", 1)[0] for ln in lines_file.read_text(encoding="utf-8").splitlines() if "|" in ln]
texts = dict(ln.split("|", 1) for ln in lines_file.read_text(encoding="utf-8").splitlines() if "|" in ln)
model = WhisperModel(opt["--model"], device=opt["--device"], compute_type="int8" if opt["--device"] == "cpu" else "float16")
res = {}
for i in ids:
    wav = picks / f"{i}.wav"
    if not wav.exists():
        continue
    segs, _ = model.transcribe(str(wav), word_timestamps=True, beam_size=5, initial_prompt=texts[i])
    words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]
    res[i] = {"words": words}
    print(i, len(words), flush=True)
out.write_text(json.dumps(res, ensure_ascii=False, indent=0), encoding="utf-8")
print("wrote", out, len(res), "lines")
