"""Join the pre-master windows from `mix.py --span A B --premaster --tag T` and master the whole programme once
(same loop as mix.py: -14 LUFS-I, <= -1 dBTP). For a full mix on a machine without ~7 GB free RAM.
Usage: python master_parts.py --tag T [--pad P]
Render each window P seconds past every seam on both sides (mix.py --span seam-P seam+P ...); the joins are then linear
crossfades over the overlap, where both windows hold the same sound, so no click at a seam.
Writes BULK/mix/ep04_mix_<T>.wav + .mp3 and BULK/stems/ep04_ME_<T>.flac (gain only, no limiter: -1 dBTP on the dub bus).
No per-stem files: run the full mix.py (Spartan) for stems.
"""
import subprocess
import sys

import numpy as np
import soundfile as sf

import mix as mx

tag = sys.argv[sys.argv.index("--tag") + 1]
parts = mx.BULK / "mix" / "parts"
files = sorted(parts.glob(f"mix_{tag}_*.wav"), key=lambda p: float(p.stem.rsplit("_", 1)[1]))
if not files:
    raise SystemExit(f"no parts for tag {tag} in {parts}")
PAD = float(sys.argv[sys.argv.index("--pad") + 1]) if "--pad" in sys.argv else 0.0


def join(fs):
    """Windows rendered overlapping by PAD on each side of a seam: linear crossfade over the 2*PAD overlap."""
    out = sf.read(str(fs[0]), dtype="float32", always_2d=True)[0]
    n = int(round(2 * PAD * mx.SR))
    for f in fs[1:]:
        x = sf.read(str(f), dtype="float32", always_2d=True)[0]
        if n:
            w = np.linspace(0, 1, n, dtype=np.float32)[:, None]
            out[-n:] = out[-n:] * (1 - w) + x[:n] * w
            x = x[n:]
        out = np.concatenate([out, x])
    return out


mix = join(files)
print(f"{len(files)} parts, {len(mix) / mx.SR:.2f} s")
m1 = mx.m1
L0 = m1.integrated(m1.block_ms(mix))
gain = 10 ** ((mx.TARGET_LUFS - L0) / 20)
mix *= np.float32(gain)
ceiling, makeup = mx.TARGET_TP - 0.5, 1.0
for _ in range(10):
    lim, red = m1.limiter(mix * np.float32(makeup), ceiling)
    tp = m1.true_peak(lim)
    if tp > mx.TARGET_TP:
        ceiling -= (tp - mx.TARGET_TP) + 0.1
        continue
    L1 = m1.integrated(m1.block_ms(lim))
    if abs(L1 - mx.TARGET_LUFS) <= 0.05:
        break
    makeup *= 10 ** ((mx.TARGET_LUFS - L1) / 20)
del mix
print(f"pre-master {L0:.2f} LUFS, gain {20 * np.log10(gain * makeup):+.2f} dB, ceiling {ceiling:.2f}, GR {red:.1f} dB -> {L1:.2f} LUFS, {tp:.2f} dBTP")
out = mx.OUT_MIX / f"ep04_mix_{tag}.wav"
sf.write(str(out), lim, mx.SR, subtype="PCM_24")
del lim
subprocess.run([m1.FF, "-y", "-loglevel", "error", "-i", str(out), "-b:a", "256k", str(out.with_suffix(".mp3"))], check=True)
me = join([parts / f.name.replace("mix_", "me_", 1) for f in files])
mx.OUT_STEMS.mkdir(parents=True, exist_ok=True)
sf.write(str(mx.OUT_STEMS / f"ep04_ME_{tag}.flac"), me * np.float32(gain * makeup), mx.SR, subtype="PCM_24")
print("wrote", out, "+ mp3, ME flac")
