"""Check every v3 cut join by ear-proxy (run with the wap-studio .venv python, HF_HUB_OFFLINE=1).

    HF_HUB_OFFLINE=1 $W/.venv/bin/python v3_joincheck.py      # -> logs/v3_joincheck.txt (printed)

For each cut/wcut row of full_v3/insertions_v3.csv: transcribes the region around the join (the line
before through the line after, +-0.12 s) with faster-whisper small.en word timestamps; measures the
pause at the join (last 10 ms frame above -45 dBFS before the join to the first one after, tts.py's
speech-edge level) and the RMS in 30 ms windows either side of each join sample; and reports the
peak sample-to-sample step at the join (a click shows up as a jump well above its neighbours).
"""
import csv
import tempfile
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SR = 24000
D = HERE / "full_v3"


def read(p):
    with wave.open(str(p)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0


def db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


def edges(x, t, look=1.5, thr=-45.0):
    """(last loud frame end before t, first loud frame start after t) in seconds."""
    h = int(0.01 * SR)
    i = int(t * SR)
    a = i
    while a - h > 0 and db(x[a - h:a]) < thr and i - a < look * SR:
        a -= h
    b = i
    while b + h < len(x) and db(x[b:b + h]) < thr and b - i < look * SR:
        b += h
    return a / SR, b / SR


def main():
    from faster_whisper import WhisperModel
    model = WhisperModel("small.en", device="cpu", compute_type="int8")
    lines = list(csv.DictReader(open(D / "tts_lines.csv", newline="")))
    for r in csv.DictReader(open(D / "insertions_v3.csv", newline="")):
        if r["kind"] not in ("cut", "wcut"):
            continue
        if r["kind"] == "cut" and r["section"] not in ("07_lens2", "08_aftermath"):   # the v3 cuts (v2 cuts: README)
            continue
        sec = r["section"]
        x = read(D / f"{sec}.wav")
        j0 = float(r["at_s_section"])
        joins = [j0] if r["kind"] == "cut" else [j0, j0 + float(r["inserted_s"])]
        sl = [q for q in lines if q["section"] == sec]
        if r["kind"] == "wcut":
            q = [q for q in sl if float(q["start"]) <= j0 <= float(q["end"])][0]
            s, e = float(q["start"]) - 0.12, float(q["end"]) + 0.12
        else:
            prev = [q for q in sl if float(q["end"]) <= j0][-1]
            nxt = [q for q in sl if float(q["start"]) >= j0][0]
            s, e = float(prev["start"]) - 0.12, float(nxt["end"]) + 0.12
        seg = x[int(s * SR):int(e * SR)]
        with tempfile.NamedTemporaryFile(suffix=".wav") as tf:
            with wave.open(tf.name, "wb") as w:
                w.setnchannels(1), w.setsampwidth(2), w.setframerate(SR)
                w.writeframes((seg * 32767).astype("<i2").tobytes())
            segs, _ = model.transcribe(tf.name, beam_size=5, language="en", word_timestamps=True,
                                       condition_on_previous_text=False, vad_filter=False)
            words = [w for g in segs for w in g.words]
        print(f"== {sec} {r['kind']} at {j0:.3f} s (section) / {float(r['at_s_full']):.3f} s (FULL); removed {r['removed_s']} s,"
              f" inserted {r['inserted_s']} s\n   removed: {r['removed_text']}")
        print("   heard: " + " ".join(w.word.strip() for w in words))
        near = [w for w in words if abs((w.start + s) - j0) < 1.5 or abs((w.end + s) - j0) < 1.5]
        print("   words near the join: " + "  ".join(f"{w.word.strip()}[{w.start + s:.2f}-{w.end + s:.2f}]" for w in near))
        a, b = edges(x, j0)
        print(f"   pause at the join (speech edges, -45 dBFS): {a:.3f} -> {b:.3f} = {b - a:.3f} s")
        for t in joins:
            i = int(round(t * SR))
            n = int(0.03 * SR)
            d = np.abs(np.diff(x[i - 240:i + 240]))
            print(f"   join {t:.3f}: RMS 30 ms before {db(x[i - n:i]):.1f} dBFS, after {db(x[i:i + n]):.1f} dBFS; "
                  f"max |step| +-10 ms {d.max():.4f} (median {np.median(d):.4f})")


if __name__ == "__main__":
    main()
