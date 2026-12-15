"""Episode 05 radio treatment for the transcript lines (c05, d02, k16, d04, d15 and the quoted calls in k09).

NO REAL RADIO RECORDING IS USED IN THIS FILM. We hold the official transcript only. Each radio line is the film's own
synthetic narrator reading the transcript, passed through this filter, under a card that says "transcript". It is never
acted and never presented as the tape. This file only shapes the narrator's own audio.

    $PY radio_filter.py in.wav out.wav            # a whole file
    $PY radio_filter.py in.wav out.wav 12.40 18.95   # only [start, end] s is treated; 30 ms cross-fades at the edges

The chain (built on episode 01's radio_band, imported):
  mono -> band-pass 380-2900 Hz (4th order) -> soft clip (grit 1.6) -> band-pass 300-3400 Hz (2nd order)
       -> +3 dB peak at 1.9 kHz (the words stay clear) -> level matched to the untreated line, then -1.5 dB
The static bed, the squelch open and close and the crackle are separate cues (gen/radio_*.flac), so the mix can lower
them under the words. Grit is kept low on purpose: every word must be understood on a phone.
"""
import importlib.util
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy import signal

HERE = Path(__file__).resolve().parent
EP01 = HERE.parents[1] / "01-everest-1996" / "sound"
GRIT, PRESENCE_HZ, PRESENCE_DB, TRIM_DB, EDGE_S = 1.6, 1900.0, 3.0, -1.5, 0.03


def _m1():
    spec = importlib.util.spec_from_file_location("ep01_make_sfx", EP01 / "make_sfx.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def radio_voice(x, sr, seed=5570):
    """x: mono float array at sr. Returns the treated line, same length, loudness matched to x (RMS) + TRIM_DB."""
    m1 = _m1()
    if sr != m1.SR:
        raise SystemExit(f"radio_filter: {sr} Hz input; the narration master is {m1.SR} Hz")
    y = m1.radio_band(np.asarray(x, np.float64), np.random.default_rng(seed), GRIT)
    w0 = PRESENCE_HZ / (sr / 2)
    a_lin = 10 ** (PRESENCE_DB / 40)
    alpha = np.sin(np.pi * w0) / (2 * 1.0)
    cw = np.cos(np.pi * w0)
    b = np.array([1 + alpha * a_lin, -2 * cw, 1 - alpha * a_lin])
    a = np.array([1 + alpha / a_lin, -2 * cw, 1 - alpha / a_lin])
    y = signal.lfilter(b / a[0], a / a[0], y)
    r_in, r_out = np.sqrt(np.mean(np.square(x)) + 1e-12), np.sqrt(np.mean(np.square(y)) + 1e-12)
    return y * (r_in / r_out) * 10 ** (TRIM_DB / 20)


def treat(x, sr, start=None, end=None):
    if start is None:
        return radio_voice(x, sr)
    i, j = int(start * sr), int(end * sr)
    out = x.copy()
    y = radio_voice(x[i:j], sr)
    n = min(int(EDGE_S * sr), (j - i) // 2)
    w = np.ones(j - i)
    w[:n] = np.linspace(0, 1, n)
    w[-n:] = np.linspace(1, 0, n)
    out[i:j] = x[i:j] * (1 - w) + y * w
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) not in (2, 4):
        raise SystemExit(__doc__)
    x, sr = sf.read(a[0], dtype="float64", always_2d=True)
    y = treat(x.mean(1), sr, *(float(v) for v in a[2:]))
    sf.write(a[1], y, sr, subtype="PCM_24")
    print(f"{a[1]}: {len(y) / sr:.2f} s, peak {20 * np.log10(np.max(np.abs(y)) + 1e-12):.1f} dBFS")
