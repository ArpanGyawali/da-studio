#!/usr/bin/env python3
"""Measure how much a narration's pitch moves, and how it pauses.

Used to compare Chatterbox voice tests (same lines, different settings or reference voice).
Higher pitch spread = more expressive delivery. Compare files with each other, and against a
calibration file (an ep01-03 narration, which measured ~2.8 st in the browser study of 4 Dec 2026;
the expressive competitors measured 3.6-3.9 st). This script uses librosa's pYIN tracker, not the
browser's autocorrelation, so its absolute numbers can differ a little: always run the calibration file too.

Usage:
    python voice_spread.py ep03_narration.mp3 test_a.wav test_b.wav ...
Needs: numpy, librosa (and soundfile / audioread for mp3).
"""
import sys

import numpy as np
import librosa

SR = 22050
HOP = 512                      # ~23 ms per frame
FMIN, FMAX = 70.0, 400.0       # same pitch range as the browser study
PAUSE_MIN_S = 0.2              # a pause = at least 0.2 s with no voice (as in the study)


def runs(mask):
    """(start, length) of each run of True values."""
    out, start = [], None
    for i, m in enumerate(mask):
        if m and start is None:
            start = i
        elif not m and start is not None:
            out.append((start, i - start))
            start = None
    if start is not None:
        out.append((start, len(mask) - start))
    return out


def measure(path):
    y, sr = librosa.load(path, sr=SR, mono=True)
    dur = len(y) / sr
    f0, voiced, _ = librosa.pyin(y, fmin=FMIN, fmax=FMAX, sr=sr, hop_length=HOP)
    f0 = np.where(voiced, f0, np.nan)
    good = ~np.isnan(f0)
    if good.sum() < 50:
        return {"file": path, "error": "too little voiced speech"}
    med = np.nanmedian(f0)
    st = 12 * np.log2(f0 / med)                       # semitones from the median
    spread = float(np.nanstd(st))

    # spread inside 3-second windows (how much the voice moves within a phrase)
    win = int(3.0 * sr / HOP)
    local = []
    for i in range(0, len(st) - win + 1, win):
        seg = st[i:i + win]
        if np.sum(~np.isnan(seg)) >= 20:
            local.append(np.nanstd(seg))
    local_spread = float(np.mean(local)) if local else float("nan")

    # pauses: frames well below the level of voiced speech
    rms = librosa.feature.rms(y=y, hop_length=HOP)[0][: len(st)]
    db = 20 * np.log10(np.maximum(rms, 1e-7))
    speech_level = np.median(db[good[: len(db)]])
    quiet = db < speech_level - 20
    frame_s = HOP / sr
    pauses = [n * frame_s for _, n in runs(quiet) if n * frame_s >= PAUSE_MIN_S]
    minutes = dur / 60
    return {
        "file": path,
        "duration_s": round(dur, 1),
        "pitch_median_hz": round(float(med), 1),
        "pitch_spread_st": round(spread, 2),
        "spread_within_3s_st": round(local_spread, 2),
        "pause_median_s": round(float(np.median(pauses)), 2) if pauses else None,
        "pauses_1s_per_min": round(sum(p >= 1.0 for p in pauses) / minutes, 1) if minutes else None,
        "longest_pause_s": round(max(pauses), 2) if pauses else None,
    }


def main(paths):
    if not paths:
        print(__doc__)
        return 1
    cols = ["pitch_median_hz", "pitch_spread_st", "spread_within_3s_st",
            "pause_median_s", "pauses_1s_per_min", "longest_pause_s", "duration_s"]
    print("file\t" + "\t".join(cols))
    for p in paths:
        r = measure(p)
        if "error" in r:
            print(f"{p}\tERROR: {r['error']}")
            continue
        print(p + "\t" + "\t".join(str(r[c]) for c in cols))
    print("\nTarget for ep04: pitch_spread_st >= 3.3 (competitors 3.6-3.9; ep01-03 ~2.8 in the browser study).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
