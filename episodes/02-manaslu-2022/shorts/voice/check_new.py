"""Word check of every finished take (studio .venv, faster-whisper small.en): transcribed alone, compared with the
line (episode 01's slicecheck normaliser, ep02's name map), with word timestamps for the captions -> _fin.asr.json."""
import difflib
import json
import sys

sys.path.insert(0, "/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/voice_test")
sys.path.insert(0, "/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/02-manaslu-2022/voice")
import slicecheck as sc  # noqa: E402
import lines as L  # noqa: E402
import new_lines as N  # noqa: E402

sc.SAME.update(L.SAME)
sc.SAME.update({"345": "three hundred and fortyfive", "2022": "twenty twentytwo", "26": "twentysix"})


def main():
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en", device="cpu", compute_type="int8")
    for lid, text, tts, _ in N.LINES:
        for fin in sorted((N.TAKES / lid).glob("s*_fin.wav")):
            out = fin.with_suffix(".asr.json")
            if out.exists():
                continue
            segs, _ = m.transcribe(str(fin), beam_size=5, language="en", word_timestamps=True,
                                   initial_prompt="Manaslu, Everest, Hilaree Nelson.", condition_on_previous_text=False)
            segs = list(segs)
            heard = " ".join(s.text.strip() for s in segs)
            ws = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in (s.words or [])]
            want, got = sc.words(tts or text), sc.words(heard)
            ops = [o for o in difflib.SequenceMatcher(a=want, b=got, autojunk=False).get_opcodes() if o[0] != "equal"]
            diff = [f"{' '.join(want[i1:i2]) or '-'} -> {' '.join(got[j1:j2]) or '-'}" for _, i1, i2, j1, j2 in ops]
            out.write_text(json.dumps({"heard": heard, "n_diff": len(ops), "diff": diff, "words": ws}, indent=1))
            print(lid, fin.stem, len(ops), heard, diff, flush=True)


if __name__ == "__main__":
    main()
