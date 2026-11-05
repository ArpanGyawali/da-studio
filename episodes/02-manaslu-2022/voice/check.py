"""Word check of every take (studio .venv: faster-whisper small.en from ~/.cache/huggingface, HF_HUB_OFFLINE=1). Writes s<seed>.asr.json.
Usage: python check.py A [B C]

Same approach as episode 01's slicecheck.py (reused: its words() normaliser), with this episode's glossary and
spellings: each take is transcribed on its own, with a names prompt, and compared word by word with the script
line. Respelled names (Hillary, Anoop Rye, ...) map back to the script spelling (lines.SAME). Also stores word
timestamps, so build.py can see a spurious extra word after the line ("...the fall. Yeah!").
"""
import difflib
import json
import sys

sys.path.insert(0, "/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/voice_test")
import slicecheck as sc  # noqa: E402

import lines as L  # noqa: E402

sc.SAME.update(L.SAME)


def compare(text, heard):
    want, got = sc.words(text), sc.words(heard)
    ops = [o for o in difflib.SequenceMatcher(a=want, b=got, autojunk=False).get_opcodes() if o[0] != "equal"]
    diff = [f"{' '.join(want[i1:i2]) or '-'} -> {' '.join(got[j1:j2]) or '-'}" for _, i1, i2, j1, j2 in ops]
    tail_extra = bool(ops) and ops[-1][0] == "insert" and ops[-1][1] == len(want)
    return len(ops), diff, tail_extra


def main():
    from faster_whisper import WhisperModel
    model = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=8)
    n = 0
    for v in sys.argv[1:]:
        for p in sorted((L.BULK / "takes" / v).glob("*/s*.wav")):
            out = p.with_suffix(".asr.json")
            if out.exists():
                continue
            meta = json.loads(p.with_suffix(".json").read_text())
            segs, _ = model.transcribe(str(p), beam_size=5, language="en", initial_prompt=L.GLOSSARY,
                                       condition_on_previous_text=False, vad_filter=False, word_timestamps=True)
            segs = list(segs)
            heard = " ".join(s.text.strip() for s in segs)
            words = [[w.word.strip(), round(w.start, 2), round(w.end, 2), round(w.probability, 2)]
                     for s in segs for w in (s.words or [])]
            nd, diff, tail = compare(meta["text"], heard)
            out.write_text(json.dumps({"heard": heard, "n_diff": nd, "diff": diff, "tail_extra": tail,
                                       "words": words}, indent=1))
            n += 1
            if nd:
                print(f"{v} {meta['id']} s{meta['seed']}: {'; '.join(diff)}", flush=True)
    print(f"checked {n} takes")


if __name__ == "__main__":
    main()
