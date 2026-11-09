"""Finish every raw take like the A+ master (chatterbox env, CPU): tempo 0.92, eased down so the line is not faster
than 190 wpm (tempo >= 0.84; full.py / lines.AP_MAX_WPM), then the episode's fx (build.polish(x, "A")). Measures
rate, pYIN f0 median / spread and the end lift (last 0.35 s against the median, semitones) -> s<seed>_fin.wav + .pros.json."""
import json
import sys
from pathlib import Path

import numpy as np

V = "/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/02-manaslu-2022/voice"
sys.path.insert(0, V)
import build as B  # noqa: E402
import new_lines as N  # noqa: E402


def pros(x, sr, nwords):
    import librosa
    loud = np.nonzero(np.abs(x) > 10 ** (-45 / 20))[0]
    span = (loud[-1] - loud[0]) / sr if loud.size else len(x) / sr
    y = librosa.resample(x, orig_sr=sr, target_sr=16000)
    f0, vf, _ = librosa.pyin(y, fmin=60, fmax=320, sr=16000, frame_length=1024, hop_length=160)
    ok = vf & ~np.isnan(f0)
    f = f0[ok]
    med = float(np.median(f)) if f.size else 0.0
    st = 12 * np.log2(f / med) if f.size else np.array([0.0])
    idx = np.nonzero(ok)[0]
    tail = f0[idx[idx >= idx[-1] - 35]] if idx.size else np.array([med])
    lift = float(np.median(12 * np.log2(tail / med))) if med else 0.0
    return {"span_s": round(span, 3), "wpm": round(nwords / max(span, 0.2) * 60, 1), "f0_med": round(med, 1),
            "f0_spread_st": round(float(np.std(st)), 2), "f0_range_st": round(float(np.percentile(st, 95) - np.percentile(st, 5)), 2),
            "end_lift_st": round(lift, 2)}


def main():
    for lid, text, tts, deliv in N.LINES:
        nwords = len((tts or text).replace("-", " ").split())
        for raw in sorted((N.TAKES / lid).glob("s*[0-9].wav")):
            fin = raw.with_name(raw.stem + "_fin.wav")
            if fin.exists():
                continue
            x = B.read(raw)
            p0 = pros(x, B.SR, nwords)
            if deliv == "slow":
                tempo = max(0.80, min(0.92, N.SLOW_TARGET / max(1.0, p0["wpm"])))
            else:
                tempo = max(0.84, min(0.92, 190 / max(1.0, p0["wpm"])))
            y = B.polish(B.atempo(x, tempo), "A")
            y = B.fade(y)
            B.write(fin, y.astype(np.float32))
            p = pros(y, B.SR, nwords)
            p.update({"raw_wpm": p0["wpm"], "tempo": round(tempo, 3), "dur": round(len(y) / B.SR, 3)})
            fin.with_suffix(".pros.json").write_text(json.dumps(p, indent=1))
            print(lid, raw.stem, p, flush=True)


if __name__ == "__main__":
    main()
