"""Find the silence at a sentence break INSIDE a chunk (run with the wap-studio .venv python, HF_HUB_OFFLINE=1).

    W=/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio
    HF_HUB_OFFLINE=1 $W/.venv/bin/python v2_words.py      # -> full_v2/inchunk_breaks.json
    HF_HUB_OFFLINE=1 $W/.venv/bin/python v2_words.py v3   # -> full_v3/inchunk_breaks.json + word_cuts.json

v3 (30 Oct, creator-approved cuts only) copies the v2 breaks unchanged and adds BREAKS_V3, plus the
mid-sentence WORD_CUTS_V3 (see main_v3).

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
import sys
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


# ---------------------------------------------------------------- v3 (30 Oct): the creator-approved cuts
# Breaks whose sentence word count whisper cannot match ("a hundred" -> "100") name the heard word
# that ends the sentence (anchor). merge: quiet runs split by a blip shorter than this many seconds
# (still below -44 dBFS: a breath tail) count as one run, so the break starts at the real speech edge.
BREAKS_V3 = [
    ("08_aftermath", 1, "The wind stopped them somewhere between a hundred and two hundred metres below him.",
     dict(anchor="him", merge=0.04, blip_db=-44.0)),
]
# Mid-sentence cut: drop the words between two heard anchors: from the first heard `drop_word` after
# `after_word` up to the first heard `resume_word` after that (whisper's punctuation and digit
# spelling vary between runs, so plain words are matched).
WORD_CUTS_V3 = [
    dict(section="05_turn", idx=0, after_word="around", drop_word="the", resume_word="hall",
         keep="At around four-fifteen,", drop="the accounts say four-fifteen or four-thirty-one,",
         resume="Hall came on the radio from above the Hillary Step."),
]
MIN_QUIET = 0.06     # a usable quiet run at a comma; otherwise the cut goes at the dip before the word
# No quiet run: the cut goes at the MINIMUM of the dip between the last dropped word and the resumed
# one. For "...thirty-one, Hall" the dip (6.425-6.48 s, about -37 dBFS, voiced and low: ZCR ~1000/s,
# centroid ~1 kHz, not a fricative "h") is a breathy schwa joining "one" to "Hall". Resuming at its
# left edge (6.425) left an "uh" that whisper heard as "the hole"/"the haul" in 4 of 6 test windows;
# resuming at the minimum (6.445) with v2_build's 25 ms fade-in gave "Hall" in 5 of 6 (logs/v3_wcut_resume_test.txt).


def transcribe(model, x, s, e):
    seg = x[int(s * SR):int(e * SR)]
    with tempfile.NamedTemporaryFile(suffix=".wav") as tf:
        with wave.open(tf.name, "wb") as w:
            w.setnchannels(1), w.setsampwidth(2), w.setframerate(SR)
            w.writeframes((seg * 32767).astype("<i2").tobytes())
        segs, _ = model.transcribe(tf.name, beam_size=5, language="en", word_timestamps=True,
                                   condition_on_previous_text=False, vad_filter=False)
        return [dict(w=w.word.strip(), s=w.start + s, e=w.end + s) for sg in segs for w in sg.words]


def quiet_runs(x, lo, hi, merge=0.0, blip_db=-44.0):
    """[(start, end)] of runs below THR in [lo, hi] (frame centres, as main()); runs split by a blip
    shorter than `merge` s that stays below blip_db are joined."""
    db, hop = frames_db(x[int(lo * SR):int(hi * SR)])
    runs, run0 = [], None
    for j, q in enumerate(list(db < THR) + [False]):
        if q and run0 is None:
            run0 = j
        if not q and run0 is not None:
            runs.append([run0, j])
            run0 = None
    if merge:
        out = []
        for r in runs:
            if out and (r[0] - out[-1][1]) * hop <= merge and db[out[-1][1]:r[0]].max() < blip_db:
                out[-1][1] = r[1]
            else:
                out.append(r)
        runs = out
    return [(lo + a * hop + 0.005, lo + b * hop + 0.005) for a, b in runs]


def main_v3():
    from faster_whisper import WhisperModel
    model = WhisperModel("small.en", device="cpu", compute_type="int8")
    lines = latest_lines()
    res = json.loads((HERE / "full_v2/inchunk_breaks.json").read_text())   # v2 breaks, unchanged
    cache = {}
    for sec, idx, upto, opt in BREAKS_V3:
        r = lines[(sec, idx)]
        assert r["text"].startswith(upto), (sec, idx, r["text"])
        x = cache.setdefault(sec, read(HERE / f"full_story/{sec}.wav"))
        words = transcribe(model, x, float(r["start"]) - 0.1, float(r["end"]) + 0.1)
        heard = [w["w"] for w in words]
        cut = [i for i, w in enumerate(heard) if re.sub(r"[^a-z']", "", w.lower()) == opt["anchor"]][0]
        a, b = words[cut]["e"], words[cut + 1]["s"]
        runs = quiet_runs(x, a - 0.25, b + 0.25, opt.get("merge", 0.0), opt.get("blip_db", -44.0))
        qs, qe = max(runs, key=lambda q: q[1] - q[0])
        key = f"{sec}|{idx}|{upto}"
        res[key] = dict(section=sec, idx=idx, after=upto, quiet_start=round(qs, 3), quiet_end=round(qe, 3),
                        whisper_break=[round(a, 3), round(b, 3)], heard=" ".join(heard), version="v3")
        print(f"{key}: quiet {qs:.3f}-{qe:.3f} ({qe - qs:.2f} s); whisper {a:.2f}/{b:.2f}; {' '.join(heard)}")
    cuts = {}
    for c in WORD_CUTS_V3:
        sec, idx = c["section"], c["idx"]
        r = lines[(sec, idx)]
        assert f"{c['keep']} {c['drop']} {c['resume']}" in r["text"], r["text"]
        x = cache.setdefault(sec, read(HERE / f"full_story/{sec}.wav"))
        words = transcribe(model, x, float(r["start"]) - 0.1, float(r["end"]) + 0.1)
        low = [re.sub(r"[^a-z']", "", w["w"].lower()) for w in words]
        li = next(i for i in range(low.index(c["after_word"]) + 1, len(words)) if low[i] == c["drop_word"]) - 1
        ri = next(i for i in range(li + 1, len(words)) if low[i] == c["resume_word"])
        # left join: the comma pause after the kept words (longest quiet run)
        runs = quiet_runs(x, words[li]["e"] - 0.10, words[li + 2]["s"], merge=0.04)   # up to the 2nd dropped word
        qs1, qe1 = max(runs, key=lambda q: q[1] - q[0])
        # right join: a quiet run before the resume word if there is one, else the dip just after the
        # last dropped word (the speech edge of the resume word's onset)
        lo, hi = words[ri - 1]["e"] - 0.05, words[ri - 1]["e"] + 0.30
        runs = [q for q in quiet_runs(x, lo, hi) if q[1] - q[0] >= MIN_QUIET]
        if runs:
            qs2, qe2 = max(runs, key=lambda q: q[1] - q[0])
            resume_at, how = qe2, "quiet run (-48 dBFS) before the resume word"
        else:
            db, hop = frames_db(x[int(lo * SR):int(hi * SR)])
            jm = int(np.argmin(db))
            resume_at = lo + jm * hop         # start of the quietest 10 ms frame in the dip
            qs2 = qe2 = None
            how = (f"no quiet run >= {MIN_QUIET} s: cut at the minimum of the dip before the resume word "
                   f"({db[jm]:.1f} dBFS at {resume_at:.3f})")
        key = f"{sec}|{idx}|{c['drop']}"
        cuts[key] = dict(c, left_quiet=[round(qs1, 3), round(qe1, 3)], resume_at=round(resume_at, 3),
                         right_quiet=[round(qs2, 3), round(qe2, 3)] if qs2 is not None else None, how=how,
                         words=[[w["w"], round(w["s"], 3), round(w["e"], 3)] for w in words])
        print(f"{key}: left quiet {qs1:.3f}-{qe1:.3f}; resume at {resume_at:.3f} ({how})")
    out = HERE / "full_v3"
    out.mkdir(exist_ok=True)
    (out / "inchunk_breaks.json").write_text(json.dumps(res, indent=1))
    (out / "word_cuts.json").write_text(json.dumps(cuts, indent=1))


if __name__ == "__main__":
    main_v3() if sys.argv[1:] == ["v3"] else main()
