"""Copy the chosen takes of the Shorts NEW lines here (trimmed to speech + 60 ms), and write takes.json
with their length and word times (faster-whisper small.en, word timestamps) for build_shorts.py.
    HF_HUB_OFFLINE=1 /data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/bin/python pick_takes.py
Choices and reasons: README in shorts_scripts.md (Voice section) and take_scores.json on punim0406.
"""
import json, wave
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel
V = Path("/data/gpfs/projects/punim0406/da_shorts/voice")
HERE = Path(__file__).resolve().parent
# line -> (take folder, seed). Round 1 (takes/) 2 Nov; round 2 (takes_r2/) after the script revision; r3, r4 on 3 Nov.
PICK = {"n2": ("takes", "s1007"), "n3a": ("takes", "s1007"), "n3b": ("takes", "s7007"),
        "n2a": ("takes_r2", "s6007"), "n3c": ("takes_r2", "s7007"), "n4a": ("takes_r2", "s4007"),
        "n4b": ("takes_r2", "s3007"), "n4c": ("takes_r2", "s6007"), "n4d": ("takes_r2", "s3007"),
        "n1a": ("takes_r3", "s3007"), "n1b": ("takes_r3", "s7007"),
        # round 4 (3 Nov): dated openers for 2 and 3, replacing n2a / n3c in the spec
        "n2c": ("takes_r4", "s7007"), "n3d": ("takes_r4", "s4007")}
model = WhisperModel("small.en", device="cpu", compute_type="int8")
out = {}
for n, (folder, s) in PICK.items():
    T = V / folder
    with wave.open(str(T / s / f"{n}.wav")) as w:
        sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
    win = int(0.01 * sr)
    sm = np.convolve(np.abs(x) / 32768, np.ones(win) / win, mode="same")
    idx = np.where(sm > 10 ** (-42 / 20))[0]
    a, b = max(0, idx[0] - int(0.06 * sr)), min(len(x), idx[-1] + int(0.06 * sr))
    y = x[a:b].astype(np.int16)
    f = HERE / f"{n}_{s}.wav"
    with wave.open(str(f), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.tobytes())
    segs, _ = model.transcribe(str(f), language="en", word_timestamps=True, beam_size=5,
                               initial_prompt="Yasuko Namba, the South Col, Lopsang Jangbu, Scott Fischer, Doug Hansen, Everest, Sherpa.")
    words = [{"w": wd.word.strip(), "s": round(wd.start, 3), "e": round(wd.end, 3)} for sg in segs for wd in sg.words]
    out[n] = {"file": f.name, "take": s, "dur": round(len(y) / sr, 3), "heard": " ".join(w["w"] for w in words), "words": words}
    print(n, s, out[n]["dur"], out[n]["heard"])
(HERE / "takes.json").write_text(json.dumps(out, indent=1) + "\n")
