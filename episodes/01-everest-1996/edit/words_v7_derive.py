"""words_v7.json = words_v6.json with the one changed line (the closing line) re-transcribed from narration v7.
Every other line of v7 is sample-identical to v6 at the same time (voice_test/full_v7/untouched_vs_v6.csv), so their
word times carry over unchanged."""
import csv, json
from pathlib import Path
from faster_whisper import WhisperModel
from faster_whisper.audio import decode_audio
EP = Path("/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996")
v6 = json.load(open(EP / "edit/words_v6.json"))
rows = [r for r in csv.DictReader(open(EP / "voice_test/full_v7/timings_v7.csv")) if r["kind"] == "line"]
assert len(rows) == len(v6)
out = []
m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=8)
x = decode_audio(str(EP / "voice_test/full_v7/FULL_everest_1996_story_v7.wav"), sampling_rate=16000)
for r, w in zip(rows, v6):
    s, e = float(r["start_s"]), float(r["end_s"])
    if r["line"] == w["line"]:
        assert abs(s - w["start"]) < 1e-6 and abs(e - w["end"]) < 1e-6, r["line"]
        out.append(w); continue
    a = s - 0.1
    segs, _ = m.transcribe(x[int(a * 16000):int((e + 0.1) * 16000)], language="en", word_timestamps=True, beam_size=5,
                           initial_prompt="Next on Decision Altitude: Manaslu, 2022, the ski down from the top.")
    words = [dict(w=ww.word.strip(), s=float(round(max(s, a + ww.start), 2)), e=float(round(a + ww.end, 2))) for sg in segs for ww in sg.words]
    print(r["line"]); print(" ".join(q["w"] for q in words), words[0], words[-1])
    out.append(dict(line=r["line"], start=s, end=e, words=words))
json.dump(out, open(EP / "edit/words_v7.json", "w"), indent=1)
