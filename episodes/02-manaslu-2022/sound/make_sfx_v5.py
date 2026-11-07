"""Episode 02, edit v5 (8 Nov 2026): the two new brand sounds, procedural and seeded (owned by the channel).

    PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python
    $PY make_sfx_v5.py      # -> BULK/sfx_gen/page_turn_01.flac, page_turn_rev_01.flac, tape_rewind_01.flac

- page_turn_01: a soft notebook page turning (the Lens opens): paper crinkle (band-passed noise with grainy
  amplitude modulation), a gentle air "whoosh" and a light settle at the end. ~0.9 s.
- page_turn_rev_01: the same sound reversed (the Lens closes).
- tape_rewind_01: "the Rewind": a tape/radio wind-back, ~3.5 s: a warbling tone whose pitch climbs as the reels
  speed up (with flutter), filtered hiss, faint squeaks, then a soft mechanical clunk on the stop.
"""
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

SR = 48000
OUT = Path("/data/gpfs/projects/punim0406/da_render/ep02_sound/sfx_gen")


def bp(x, lo, hi, order=4):
    return sosfilt(butter(order, [lo, hi], btype="band", fs=SR, output="sos"), x)


def lp(x, hi, order=4):
    return sosfilt(butter(order, hi, btype="low", fs=SR, output="sos"), x)


def norm(x, peak_db=-3.0):
    return x / (np.max(np.abs(x)) + 1e-9) * 10 ** (peak_db / 20)


def stereo(x, width=0.15, seed=0):
    r = np.random.default_rng(seed)
    d = int(SR * 0.0007)
    left = x
    right = np.concatenate([np.zeros(d), x[:-d]]) * (1 - width) + x * width
    return np.stack([left, right + r.normal(0, 1e-5, len(x))], axis=1)


def page_turn(seed=11):
    rng = np.random.default_rng(seed)
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    noise = rng.normal(0, 1, n)
    crinkle = bp(noise, 1800, 7500)
    grains = lp(np.abs(rng.normal(0, 1, n)) ** 3, 60)          # irregular paper grains
    grains /= grains.max()
    env = np.interp(t, [0, 0.05, 0.25, 0.55, 0.9], [0, 1.0, 0.75, 0.35, 0])
    whoosh = bp(noise, 250, 1400) * np.interp(t, [0, 0.15, 0.45, 0.9], [0, 0.6, 0.25, 0])
    settle = bp(rng.normal(0, 1, n), 400, 3000) * np.exp(-((t - 0.62) / 0.03) ** 2) * 0.8
    x = crinkle * env * (0.35 + 0.65 * grains) + whoosh + settle
    return norm(x, -4.0)


def tape_rewind(seed=23, dur=3.5):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    k = t / dur
    f0 = 140 + 1500 * k ** 1.6                                   # the reels speed up
    flutter = 1 + 0.035 * np.sin(2 * np.pi * 7.5 * t) + 0.02 * np.sin(2 * np.pi * 13.1 * t)
    phase = 2 * np.pi * np.cumsum(f0 * flutter) / SR
    tone = 0.55 * np.sin(phase) + 0.25 * np.sin(2 * phase + 0.4) + 0.12 * np.sin(3 * phase + 1.1)
    chatter = bp(rng.normal(0, 1, n), 600, 5200) * (0.25 + 0.35 * k)  # garbled programme rushing past
    chatter *= 0.6 + 0.4 * np.sign(np.sin(2 * np.pi * (6 + 30 * k) * t))
    hiss = bp(rng.normal(0, 1, n), 3000, 11000) * 0.12
    squeak = np.zeros(n)
    for c in (0.9, 2.1, 2.9):
        squeak += np.sin(2 * np.pi * 2400 * t) * np.exp(-((t - c) / 0.04) ** 2) * 0.15
    env = np.interp(t, [0, 0.08, dur - 0.18, dur - 0.05, dur], [0, 1, 1, 0.3, 0])
    x = (tone * 0.5 + chatter + hiss + squeak) * env
    clunk_t = t - (dur - 0.12)
    clunk = lp(rng.normal(0, 1, n), 900) * np.exp(-np.clip(clunk_t, 0, None) / 0.035) * (clunk_t >= 0) * 3.0
    x = x + clunk
    return norm(x, -3.0)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    p = page_turn()
    sf.write(OUT / "page_turn_01.flac", stereo(p, seed=1), SR, subtype="PCM_24")
    sf.write(OUT / "page_turn_rev_01.flac", stereo(p[::-1].copy(), seed=2), SR, subtype="PCM_24")
    sf.write(OUT / "tape_rewind_01.flac", stereo(tape_rewind(), width=0.3, seed=3), SR, subtype="PCM_24")
    for f in ("page_turn_01", "page_turn_rev_01", "tape_rewind_01"):
        print(f, sf.info(OUT / f"{f}.flac").duration)
