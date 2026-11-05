"""Word check of the FINISHED pilot audio (studio .venv, faster-whisper small.en, HF_HUB_OFFLINE=1). Every line is
cut from the polished file (<passage>_<V>_fx.wav, +-0.12 s, after tempo, pause widening and fx) and transcribed on
its own, as slicecheck does; then the whole MP3 is transcribed once as a cross-check (long-context Whisper drifts
over holds and reads "ten forty-two" as 1042, so only the per-line result decides).
Usage: python joincheck.py  -> pilot/joincheck.txt"""
import difflib
import json
import sys
import tempfile
import wave

import numpy as np

sys.path.insert(0, "/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/voice_test")
import slicecheck as sc  # noqa: E402

import lines as L  # noqa: E402

sc.SAME.update(L.SAME)
import re  # noqa: E402
QUOTE_MARK = re.compile(r"(?<![A-Za-z])'|'(?![A-Za-z])")
ACCEPT = {("t16", "reach -> reached"), ("t02", "fixers -> fixes"), ("t16", "ten -> one thousand and"), ("a19", "writer -> rider")}
NAMES = {"hilaree", "nelson", "manaslu", "lhotse", "exped", "elite", "pam", "dorjee", "karma", "gelje", "pasang",
         "nima", "dawa", "chettar", "anup", "rai", "sankhuwasabha", "jost", "kobusch", "kantipur", "arnette"}


def diffs(rid, text, heard):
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
    only = sys.argv[1:] or list("ABC")
    old = (L.HERE / "pilot" / "joincheck.txt").read_text().split("\n") if only != list("ABC") else []
    keep, out = [], []
    blk = None
    for line in old:                      # keep the other variants' blocks from the last run
        if line and not line.startswith(" "):
            blk = line.split(":")[0][-1]
        if blk and blk not in only and line:
            keep.append(line)
    for p in L.PASSAGES:
        rows = {r["id"]: r for r in L.passage(p)}
        for v in only:
            stem = f"{p}_{v}"
            log = json.loads((L.BULK / "build" / f"{stem}_timeline.json").read_text())
            with wave.open(str(L.BULK / "build" / f"{stem}_fx.wav")) as w:
                sr = w.getframerate()
                x = np.frombuffer(w.readframes(w.getnframes()), np.int16)
            bad, soft = [], []
            for e in log:
                if e["wef"]:
                    continue
                a, b = max(0, int((e["start"] - 0.12) * sr)), int((e["end"] + 0.12) * sr)
                with tempfile.NamedTemporaryFile(suffix=".wav") as tf:
                    with wave.open(tf.name, "wb") as w:
                        w.setnchannels(1), w.setsampwidth(2), w.setframerate(sr), w.writeframes(x[a:b].tobytes())
                    segs, _ = m.transcribe(tf.name, beam_size=5, language="en", initial_prompt=L.GLOSSARY,
                                           condition_on_previous_text=False, vad_filter=False)
                    heard = " ".join(s.text.strip() for s in segs)
                h, s = diffs(e["id"], rows[e["id"]]["text"], heard)
                if h:
                    bad.append(f"    {e['id']} HARD {'; '.join(h)} | heard: {heard}")
                if s:
                    soft.append(f"    {e['id']} name/accepted {'; '.join(s)} | heard: {heard}")
            n = sum(1 for e in log if not e["wef"])
            out.append(f"{stem}: {n} lines, {n - len(bad)} match (names aside), {len(bad)} with word differences")
            out += bad + soft
            print("\n".join(out[-1 - len(bad) - len(soft):]), flush=True)
    (L.HERE / "pilot" / "joincheck.txt").write_text("\n".join(keep + out) + "\n")


if __name__ == "__main__":
    main()
