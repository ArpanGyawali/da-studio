"""Storyteller polish, non-destructive (run with the wap-std chatterbox env's python).

    PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python
    $PY fx.py X.wav [Y.wav ...]

For each X.wav (left untouched) writes:
  X_dry.mp3  the raw take at -16 LUFS (measured gain, then a -1.5 dBFS peak limiter, 4x oversampled
             in the limiter; plain linear loudnorm stalls near -17 on this dynamic speech), 192 kbps
  X_fx.wav   + low-shelf warmth (+2.5 dB below ~150 Hz), -1.5 dB de-harsh at 3.5 kHz,
             a very light, short synthetic room (RT ~0.35 s, wet -22 dB, 12 ms pre-delay) so it
             still sounds close-mic; 24 kHz mono 16-bit, level not normalised
  X_fx.mp3   X_fx.wav at -16 LUFS the same way
The room is a seeded, decaying, low-passed noise impulse (no third-party IR, nothing downloaded).
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from finish import SR, ff, lufs, read, write  # noqa: E402

EQ = "bass=g=2.5:f=150:w=0.7,equalizer=f=3500:t=q:w=1.2:g=-1.5"
WET_DB, RT60, PREDELAY = -22.0, 0.35, 0.012


def room_ir(sr=SR, seed=3):
    rng = np.random.default_rng(seed)
    n = int(RT60 * sr)
    t = np.arange(n) / sr
    ir = rng.standard_normal(n) * np.exp(-6.91 * t / RT60)          # -60 dB at RT60
    k = int(0.0006 * sr) or 1                                         # soften the top end
    ir = np.convolve(ir, np.ones(k) / k, mode="same")
    ir = np.concatenate([np.zeros(int(PREDELAY * sr)), ir])
    return ir / np.sqrt(np.sum(ir ** 2))


def fx(src):
    src = Path(src)
    with tempfile.TemporaryDirectory() as td:
        eq = Path(td) / "eq.wav"
        err = ff("-i", src, "-af", EQ, "-ac", 1, "-ar", SR, "-c:a", "pcm_s16le", eq)
        if not eq.exists():
            sys.exit(err)
        x = read(eq)
    ir = room_ir()
    n = len(x) + len(ir) - 1
    nfft = 1 << (n - 1).bit_length()
    wet = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)[: len(x)]
    y = x + wet * 10 ** (WET_DB / 20)
    peak = np.max(np.abs(y))
    if peak > 0.98:
        y *= 0.98 / peak
    dst = src.with_name(src.stem + "_fx.wav")
    write(dst, y)
    return dst


def mp3_16(src, dst, target=-16.0):
    for _ in range(2):                                # second pass trims the limiter's loss
        gain = target - float(lufs(src if _ == 0 else dst)["input_i"]) + (0 if _ == 0 else g0)
        g0 = gain
        ff("-i", src, "-af", f"volume={gain:.2f}dB,aresample=96000,alimiter=limit=0.84:attack=3:release=60:level=false,"
           "aresample=44100", "-c:a", "libmp3lame", "-b:a", "192k", dst)
    print(f"{dst.name}: {float(lufs(dst)['input_i']):.1f} LUFS, peak {float(lufs(dst)['input_tp']):.1f} dBTP")


if __name__ == "__main__":
    for p in map(Path, sys.argv[1:]):
        out = fx(p)
        mp3_16(p, p.with_name(p.stem + "_dry.mp3"))
        mp3_16(out, out.with_suffix(".mp3"))
