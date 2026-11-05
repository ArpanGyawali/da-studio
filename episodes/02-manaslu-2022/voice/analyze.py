"""Prosody and artefact measures for every take (chatterbox env: librosa; CPU). Writes s<seed>.pros.json beside
each take. Usage: python analyze.py A [B C]

Per take: speech span (first/last sample above -45 dBFS, as tts.py's gap rule), articulation rate (wpm over that
span), f0 median / spread (std, semitones) / range (p95-p5) by pYIN, end lift (last 0.35 s of voicing against the
line median, semitones: + = rising end), speech level (dBFS of 10 ms frames within 30 dB of the loudest), loudness
spread (std of 100 ms frame levels while voiced), peak, clipped samples, longest inner silence, unvoiced energy
before the first / after the last voiced frame (breaths, gasps, trailing noise).
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

import lines as L


def read(p):
    import wave
    with wave.open(str(p)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0, w.getframerate()


def measure(p):
    import librosa
    x, sr = read(p)
    meta = json.loads(p.with_suffix(".json").read_text())
    nw = len(meta["text"].replace("—", " ").split())
    loud = np.nonzero(np.abs(x) > 10 ** (-45 / 20))[0]
    a, b = (loud[0], loud[-1]) if loud.size else (0, len(x) - 1)
    span = (b - a) / sr
    y = librosa.resample(x, orig_sr=sr, target_sr=16000)
    hop = 160
    f0, vf, _ = librosa.pyin(y, fmin=60, fmax=320, sr=16000, frame_length=1024, hop_length=hop)
    ok = vf & ~np.isnan(f0)
    out = {"span_s": round(span, 3), "words": nw, "wpm": round(nw / max(span, 0.2) * 60, 1),
           "peak": round(float(np.max(np.abs(x))), 4), "clipped": int(np.sum(np.abs(x) > 0.985))}
    fr = int(0.01 * sr)
    n = len(x) // fr
    rms = np.sqrt((x[: n * fr].reshape(n, fr) ** 2).mean(1) + 1e-12)
    db = 20 * np.log10(rms)
    keep = rms > rms.max() * 10 ** (-30 / 20)
    out["level_db"] = round(float(20 * np.log10(np.sqrt((rms[keep] ** 2).mean()))), 2)
    sil = db < -45
    run = best = 0
    for i in range(int(a // fr), int(b // fr)):
        run = run + 1 if sil[i] else 0
        best = max(best, run)
    out["max_inner_sil_s"] = round(best * 0.01, 2)
    if ok.sum() >= 5:
        f = f0[ok]
        st = 12 * np.log2(f / np.median(f))
        t = np.nonzero(ok)[0] * hop / 16000
        tail = st[t >= t[-1] - 0.35]
        out.update({"f0_med": round(float(np.median(f)), 1), "f0_spread": round(float(np.std(st)), 2),
                    "f0_range": round(float(np.percentile(st, 95) - np.percentile(st, 5)), 2),
                    "end_lift": round(float(np.median(tail)), 2)})
        # 100 ms loudness while voiced
        w = int(0.1 * sr)
        m = len(x) // w
        l100 = 20 * np.log10(np.sqrt((x[: m * w].reshape(m, w) ** 2).mean(1) + 1e-12))
        vt = np.unique((t / 0.1).astype(int))
        vt = vt[vt < m]
        out["loud_spread"] = round(float(np.std(l100[vt])), 2) if vt.size > 2 else 0.0
        first_v, last_v = t[0], t[-1]
        def unvoiced_energy(s0, s1):
            seg = x[int(max(s0, 0) * sr): int(max(s1, 0) * sr)]
            if seg.size < fr:
                return 0.0
            k = len(seg) // fr
            e = 20 * np.log10(np.sqrt((seg[: k * fr].reshape(k, fr) ** 2).mean(1) + 1e-12))
            return round(float(np.sum(e > out["level_db"] - 22) * 0.01), 2)
        out["head_noise_s"] = unvoiced_energy(a / sr, first_v - 0.03)
        out["tail_noise_s"] = unvoiced_energy(last_v + 0.08, b / sr)
    else:
        out.update({"f0_med": None, "f0_spread": None, "f0_range": None, "end_lift": None, "loud_spread": None,
                    "head_noise_s": None, "tail_noise_s": None})
    p.with_suffix(".pros.json").write_text(json.dumps(out, indent=1))
    return p.name


def main():
    todo = []
    for v in sys.argv[1:]:
        for p in sorted((L.BULK / "takes" / v).glob("*/s*.wav")):
            if not p.with_suffix(".pros.json").exists():
                todo.append(p)
    if todo:                       # warm numba's cache in this process first (parallel first compiles crashed
        measure(todo.pop(0))       # the pool on some sapphire nodes: BrokenProcessPool)
    try:
        with ProcessPoolExecutor(8) as ex:
            for i, _ in enumerate(ex.map(measure, todo, chunksize=4)):
                if i % 50 == 0:
                    print(f"{i}/{len(todo)}", flush=True)
    except Exception as e:         # fall back to one process for whatever is left
        print(f"pool failed ({e!r}); finishing sequentially", flush=True)
        for p in todo:
            if not p.with_suffix(".pros.json").exists():
                measure(p)
    print(f"measured {len(todo)} takes")


if __name__ == "__main__":
    main()
