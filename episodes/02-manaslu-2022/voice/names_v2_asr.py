"""Names check v2: Whisper WITHOUT the names prompt (studio .venv, HF_HUB_OFFLINE=1), so its spelling shows how the
name actually sounds to an English ear (the prompted check nudges it to the script spelling).
Writes s<seed>.np.json beside each takes/N2 take."""
import json

import lines as L


def main():
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=8)
    for p in sorted((L.BULK / "takes" / "N2").glob("*/s*.wav")):
        if p.name.count(".") > 1 or p.with_suffix(".np.json").exists():
            continue
        segs, _ = m.transcribe(str(p), beam_size=5, language="en", condition_on_previous_text=False)
        p.with_suffix(".np.json").write_text(json.dumps({"heard": " ".join(s.text.strip() for s in segs)}))
    print("done")


if __name__ == "__main__":
    main()
