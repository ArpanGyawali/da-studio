"""Per-chunk word check for the storyteller narration (run with the wap-studio .venv python, HF_HUB_OFFLINE=1).

    W=/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio
    HF_HUB_OFFLINE=1 $W/.venv/bin/python slicecheck.py full_story [section ...]
    (also on a takes/rN folder; writes <folder>/slicecheck.json: {section: {idx: [n_diffs, heard]}},
    which splice.py uses to pick a clean take of every chunk)

Unlike tools/tts_check.py (one transcript of the whole file, cut at line times, so a word can drift
across a boundary), every chunk in full_story/tts_lines.csv is cut out on its own (+-0.12 s) and
transcribed by faster-whisper small.en with a glossary prompt (names, places). Whisper's spellings
and number formatting that mean the same spoken words (Hanson/Hansen, 2.10/two-ten, color/colour,
May 10/May tenth, ...) are treated as matches. Prints only chunks that still differ, with the
round file line to re-roll them. Reads wap-studio read-only; writes nothing.
"""
import csv
import difflib
import re
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, "/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/tools")
from tts_text import normalize_for_tts  # noqa: E402

GLOSSARY = ("Rob Hall, Doug Hansen, Scott Fischer, Lopsang Jangbu, Ang Dorje, Lhakpa Chhiri, Makalu Gau, "
            "Madan K. C., Tsewang Smanla, Dorje Morup, Tsewang Paljor, Ngawang Norbu, Ngawang Topche, "
            "Tashi Tshering, Ngawang Sya Kya, Ngawang Tendi, Chuldum, Arita, Jon Krakauer, John Taske, "
            "Lou Kasischke, Neal Beidleman, Anatoli Boukreev, Guy Cotter, Andy Harris, Pumori, Kangshung, "
            "Khumbu, Lhotse, the South Coll, the sirdar.")
SAME = {"hanson": "hansen", "fisher": "fischer", "fisher's": "fischer's", "fishers": "fischer's",
        "color": "colour", "meters": "metres", "judgment": "judgement", "coal": "coll", "call": "coll",
        "col": "coll", "cole": "coll", "john": "jon", "halls": "hall's", "minutes": "minutes'",
        "turnaround": "turn around", "pm": "p m", "mit": "m i t", "kc": "k c", "casey": "k c"}
ORD = {"first": "one", "second": "two", "third": "three", "fourth": "four", "fifth": "five", "sixth": "six",
       "seventh": "seven", "eighth": "eight", "ninth": "nine", "tenth": "ten", "eleventh": "eleven",
       "twelfth": "twelve", "thirteenth": "thirteen", "twentieth": "twenty"}


def words(text):
    t = re.sub(r"(\d)\s*([ap])\.?m\.?\b", r"\1", text, flags=re.I)  # "1pm"/"4.15pm": a/p.m. not compared
    t = re.sub(r"(\d{1,2})\.(\d{2})\b", r"\1:\2", t)            # whisper "2.10" = "two-ten"
    t = re.sub(r"\b(\d+)(st|nd|rd|th)\b", r"\1", t)
    t = normalize_for_tts(t).lower().replace("-", " ").replace("’", "'")
    t = re.sub(r"\ba (hundred|thousand|million)\b", r"one \1", t)
    out = []
    for w in re.findall(r"[a-z0-9']+", t):
        w = ORD.get(w, w)
        out += SAME.get(w, w).split()
    out = [w[:-1] if w.endswith("s'") else w for w in out]          # Weathers' = Weathers
    out = [w.replace("'", "") if w.endswith("'s") else w for w in out]   # Fischer's = Fischers
    return [w for w in out if w not in ("p", "m", "a.m")] # "one P.M." vs "1pm"


def read(p):
    with wave.open(str(p)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16), w.getframerate()


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    d, only = Path(args[0]), set(args[1:])
    from faster_whisper import WhisperModel
    model = WhisperModel("small.en", device="auto", compute_type="int8")
    rows = [r for r in csv.DictReader(open(d / "tts_lines.csv", newline="")) if r["kind"] == "line"]
    latest = {}
    for r in rows:                                   # appended re-runs: keep the newest row per chunk
        latest[(r["section"], r["idx"])] = r
    cache, bad, res = {}, {}, {}
    for (sec, idx), r in sorted(latest.items(), key=lambda k: (k[0][0], int(k[0][1]))):
        if only and sec not in only:
            continue
        if sec not in cache:
            cache[sec] = read(d / f"{sec}.wav")
        x, sr = cache[sec]
        a, b = max(0, int((float(r["start"]) - 0.12) * sr)), int((float(r["end"]) + 0.12) * sr)
        with tempfile.NamedTemporaryFile(suffix=".wav") as tf:
            with wave.open(tf.name, "wb") as w:
                w.setnchannels(1), w.setsampwidth(2), w.setframerate(sr), w.writeframes(x[a:b].tobytes())
            segs, _ = model.transcribe(tf.name, beam_size=5, language="en", initial_prompt=GLOSSARY,
                                       condition_on_previous_text=False, vad_filter=False)
            heard = " ".join(s.text.strip() for s in segs)
        want, got = words(r["text"]), words(heard)
        ops = [o for o in difflib.SequenceMatcher(a=want, b=got, autojunk=False).get_opcodes() if o[0] != "equal"]
        res.setdefault(sec, {})[int(idx)] = [len(ops), heard]
        if want == got:
            continue
        diff = [f"{' '.join(want[i1:i2]) or '-'} -> {' '.join(got[j1:j2]) or '-'}"
                for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=want, b=got, autojunk=False).get_opcodes()
                if op != "equal"]
        bad.setdefault(sec, []).append(int(idx))
        print(f"{sec} [{int(idx):02d}] {'; '.join(diff)}\n      want: {r['text']}\n      got:  {heard}")
    import json
    (d / "slicecheck.json").write_text(json.dumps(res, indent=1))
    print("\nround file lines (section reroll-list):" if bad else "all chunks match")
    for sec, ids in bad.items():
        print(f"{sec} {','.join(map(str, ids))}")


if __name__ == "__main__":
    main()
