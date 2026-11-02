"""psi_ref.wav: ~10 s clean Kokoro hm_psi narration (line 17 sentence 2 + line 12, old wording, speed 1.0, from calib/) joined with
0.35 s room tone. It is the voice reference for candidate B (Chatterbox voice transfer from a synthetic voice)."""
import numpy as np, soundfile as sf, sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H))
from alib import trim, room_tone, level
parts = []
for f in ["L17s1_sp100", "L12s0_sp100"]:
    x, sr = sf.read(H / "calib/calib" / f"{f}.wav", dtype="float32"); x, _ = level(trim(x, sr), sr)
    parts += [x, room_tone(int(0.35 * sr), sr, -60, 3)]
y = np.concatenate(parts[:-1]); y = y + room_tone(len(y), sr, -60, 4)
sf.write(H / "psi_ref.wav", y, sr, subtype="PCM_16"); print(len(y) / sr, "s")
