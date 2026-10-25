"""Find the silence at a sentence break INSIDE a chunk (run with the wap-studio .venv python, HF_HUB_OFFLINE=1).

    W=/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio
    HF_HUB_OFFLINE=1 $W/.venv/bin/python v2_words.py      # -> full_v2/inchunk_breaks.json

The v2 pause map puts pauses after sentences that sit inside one Chatterbox chunk (e.g. "It's now
two-ten." in "It's now two-ten. Seventy minutes past the deadline."). tts_lines.csv only has chunk
times, so each such chunk is transcribed with word timestamps (faster-whisper small.en); the break
is the longest quiet run (10 ms frames below -48 dBFS RMS) between the last word of the sentence and
the first word of the next. Writes {key: {section, idx, after, quiet_start, quiet_end}} in section
seconds. Reads full_story/ only.
"""
import csv
import json
import re
import tempfile
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SR = 24000
THR = -48.0

# (section, chunk idx, sentence after which to break) -- matched by text
BREAKS = [
    ("01_cold_open", 3, "It's now two-ten."),
    ("05_turn", 0, "By four o'clock, snow was falling."),
    ("06_triage", 10, "They let Weathers and Namba be."),
    ("08_aftermath", 21, "His body was not found."),
    ("09_close", 5, "He waited."),
    ("09_close", 19, "Ang Dorje."),
    ("09_close", 21, "Kami."),
    ("09_close", 23, "Tenzing."),
    ("09_close", 23, "Tenzing. Arita."),
    ("09_close", 25, "Lopsang Jangbu."),
    ("09_close", 27, "Tashi Tshering."),
    ("09_close", 29, "Ngawang Sya Kya."),
    ("09_close", 29, "Ngawang Sya Kya. Ngawang Tendi."),
    ("08_aftermath", 18, "And Lopsang Jangbu?"),
]


def read(p):
    with wave.open(str(p)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0


def frames_db(x, hop=0.005, win=0.01):
    h, w = int(hop * SR), int(win * SR)
    n = max(0, (len(x) - w) // h)
    idx = np.arange(n)[:, None] * h + np.arange(w)
    return 20 * np.log10(np.sqrt((x[idx] ** 2).mean(1)) + 1e-12), hop


def latest_lines():
    out = {}
    for r in csv.DictReader(open(HERE / "full_story/tts_lines.csv", newline="")):
        if r["kind"] == "line":
            out[(r["section"], int(r["idx"]))] = r
    return out


def nwords(text):
    return len(re.findall(r"[A-Za-z0-9']+", text.replace("-", " ")))


def main():
    from faster_whisper import WhisperModel
    model = WhisperModel("small.en", device="cpu", compute_type="int8")
    lines = latest_lines()
    res = {}
    cache = {}
    for sec, idx, upto in BREAKS:
        r = lines[(sec, idx)]
        assert r["text"].startswith(upto), (sec, idx, r["text"])
        x = cache.setdefault(sec, read(HERE / f"full_story/{sec}.wav"))
        s, e = float(r["start"]) - 0.1, float(r["end"]) + 0.1
        seg = x[int(s * SR):int(e * SR)]
        with tempfile.NamedTemporaryFile(suffix=".wav") as tf:
            with wave.open(tf.name, "wb") as w:
                w.setnchannels(1), w.setsampwidth(2), w.setframerate(SR)
                w.writeframes((seg * 32767).astype("<i2").tobytes())
            segs, _ = model.transcribe(tf.name, beam_size=5, language="en", word_timestamps=True,
                                       condition_on_previous_text=False, vad_filter=False,
                                       initial_prompt="Ang Dorje, Lhakpa Chhiri, Kami, Ngawang Norbu, Tenzing, "
                                       "Arita, Chuldum, Lopsang Jangbu, Ngawang Topche, Tashi Tshering, "
                                       "Ngawang Dorje, Ngawang Sya Kya, Ngawang Tendi, Big Pemba.")
            words = [wd for sg in segs for wd in sg.words]
        k = nwords(upto)                       # words in the sentence(s) before the break
        # whisper may merge/split words (names); use the word whose text ends the sentence when possible
        heard = [w.word.strip() for w in words]
        # the word that completes the first k script words; whisper may split/merge a word ("o 'clock"),
        # so prefer a word ending in . , ? ! whose running count is within one of k
        acc, cands, kth = 0, [], len(words) - 1
        for i, w in enumerate(heard):
            acc += max(1, nwords(w))
            if acc >= k and kth == len(words) - 1:
                kth = i
            if abs(acc - k) <= 1 and w.endswith((".", ",", "?", "!")) and i < len(words) - 1:
                cands.append((abs(acc - k), i))
        cut = min(cands)[1] if cands else kth
        a = words[cut].end + s
        b = words[cut + 1].start + s if cut + 1 < len(words) else a + 0.6
        lo, hi = a - 0.25, b + 0.25
        db, hop = frames_db(x[int(lo * SR):int(hi * SR)])
        quiet = db < THR
        best, run0 = (0, 0, 0), None
        for j, q in enumerate(list(quiet) + [False]):
            if q and run0 is None:
                run0 = j
            if not q and run0 is not None:
                if j - run0 > best[0]:
                    best = (j - run0, run0, j)
                run0 = None
        qs, qe = lo + best[1] * hop + 0.005, lo + best[2] * hop + 0.005   # frame centres
        key = f"{sec}|{idx}|{upto}"
        res[key] = dict(section=sec, idx=idx, after=upto, quiet_start=round(qs, 3), quiet_end=round(qe, 3),
                        whisper_break=[round(a, 3), round(b, 3)], heard=" ".join(heard))
        print(f"{key}: quiet {qs:.3f}-{qe:.3f} ({qe - qs:.2f} s); whisper {a:.2f}/{b:.2f}; {' '.join(heard)}")
    out = HERE / "full_v2"
    out.mkdir(exist_ok=True)
    (out / "inchunk_breaks.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
