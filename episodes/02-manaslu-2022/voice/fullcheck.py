"""Word check of the FINISHED full narration (studio .venv, faster-whisper small.en, HF_HUB_OFFLINE=1), line by line
as slicecheck does: each line is cut from BULK/full/ep02_narration_master_fx.wav (+-0.12 s) using full/timeline_AP.csv
and compared with its script text. -> full/fullcheck.txt"""
import csv
import difflib
import re
import sys
import tempfile
import wave

import numpy as np

sys.path.insert(0, "/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/voice_test")
import slicecheck as sc  # noqa: E402

import lines as L  # noqa: E402

sc.SAME.update(L.SAME)
sc.ORD.update({"thirteenth": "thirteen", "fourteenth": "fourteen", "fifteenth": "fifteen", "sixteenth": "sixteen",
               "seventeenth": "seventeen", "eighteenth": "eighteen", "nineteenth": "nineteen"})
sc.SAME.update({"cthree": "c three", "cfour": "c four"})
QUOTE_MARK = re.compile(r"(?<![A-Za-z])'|'(?![A-Za-z])")
ACCEPT = {("t16", "reach -> reached"), ("t16", "ten -> one thousand and"), ("n05", "climbs -> climes"), ("a19", "writer -> rider"), ("k14", "transitioned -> transition")}
NAMES = {"hilaree", "nelson", "manaslu", "lhotse", "exped", "elite", "pam", "dorjee", "karma", "gelje", "pasang",
         "nima", "dawa", "chettar", "anup", "rai", "sankhuwasabha", "jost", "kobusch", "kantipur", "arnette", "alan",
         "telluride", "chamonix", "papsura", "hkakabo", "razi", "tyree", "laprak", "gorkha", "pur", "bahadur", "gurung",
         "yukta", "harila", "harilas", "palden", "namgye", "yulha", "nurbu", "pemba", "sharwa", "mccammon",
         "swayambhunath", "chhiring", "lalita", "nirmal", "purja", "dhruba", "jyoti", "guha", "fursemba", "kristin",
         "myanmar", "sherpa", "morrison", "morrisons"}


CLOCK = re.compile(r"\b(1[0-2])([0-5]\d)\b")      # Whisper "1130" / "1042" = a clock time, not a number


def diffs(rid, text, heard):
    heard = CLOCK.sub(r"\1:\2", heard)
    want, got = sc.words(QUOTE_MARK.sub("", text)), sc.words(QUOTE_MARK.sub("", heard))
    hard, soft = [], []
    for o, a, b, c, d in difflib.SequenceMatcher(a=want, b=got, autojunk=False).get_opcodes():
        if o == "equal":
            continue
        s = f"{' '.join(want[a:b]) or '-'} -> {' '.join(got[c:d]) or '-'}"
        w = want[a:b]
        (soft if (rid, s) in ACCEPT or (w and all(t in NAMES for t in w) and 0 < d - c <= len(w) + 1) else hard).append(s)
    return hard, soft


def main():
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=8)
    only = set(sys.argv[1:])
    log = list(csv.DictReader(open(L.HERE / "full" / "timeline_AP.csv")))
    with wave.open(str(L.BULK / "full" / "ep02_narration_master_fx.wav")) as w:
        sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16)
    out, nbad, heards = [], 0, {}
    for e in log:
        if e["wef"] == "True" or (only and e["id"] not in only):
            continue
        a, b = max(0, int((float(e["start"]) - 0.12) * sr)), int((float(e["end"]) + 0.12) * sr)
        with tempfile.NamedTemporaryFile(suffix=".wav") as tf:
            with wave.open(tf.name, "wb") as w:
                w.setnchannels(1), w.setsampwidth(2), w.setframerate(sr), w.writeframes(x[a:b].tobytes())
            segs, _ = m.transcribe(tf.name, beam_size=5, language="en", initial_prompt=L.GLOSSARY,
                                   condition_on_previous_text=False, vad_filter=False)
            heard = " ".join(s.text.strip() for s in segs)
        heards[e["id"]] = heard
        h, s = diffs(e["id"], e["text"], heard)
        if h:
            nbad += 1
            out.append(f"{e['id']} HARD {'; '.join(h)} | heard: {heard}")
        elif s:
            out.append(f"{e['id']} name/accepted {'; '.join(s)} | heard: {heard}")
        print(out[-1] if (h or s) else f"{e['id']} ok", flush=True)
    n = sum(1 for e in log if e["wef"] != "True")
    head = f"{n} lines checked{' (subset)' if only else ''}; {nbad} with word differences"
    import json
    (L.BULK / "full" / ("fullcheck_heard.json" if not only else "fullcheck_heard_subset.json")).write_text(json.dumps(heards, indent=0))
    (L.HERE / "full" / ("fullcheck.txt" if not only else "fullcheck_subset.txt")).write_text(head + "\n" + "\n".join(out) + "\n")
    print(head)


if __name__ == "__main__":
    main()
