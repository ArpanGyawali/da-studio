#!/usr/bin/env python3
"""Narration track + sound bed + master for each Short (reads timelines/<slug>.json).

    PY=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin/python
    $PY mix_shorts.py [slug ...]          -> /data/gpfs/projects/punim0406/da_shorts/audio/<slug>_{voice,mix}.wav
                                            + timelines/<slug>_mix.json (measurements, join list)

Narration: every REUSE line is a sample-exact slice of the v6 narration WAV, every NEW line its chosen
take (voice/takes.json), level-matched. Each piece goes onto a continuous room-tone bed (cut from the
narration's own pauses) with 12 ms equal-power fades, so no join is a hard cut to digital silence.
Bed: the episode's own SFX library (sound/sfx/gen) and score/library cues (sound/music), placed by the
timeline's "bed" list, each ducked under the voice by its duck_db. Master: -14 LUFS integrated,
true peak <= -1.6 dBTP in the WAV, so the AAC file stays <= -1 dBTP (4x oversampled look-ahead limiter). 48 kHz stereo 24-bit.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np
import pyloudnorm as pyln
import soundfile as sf
from scipy import signal

HERE = Path(__file__).resolve().parent
EP = HERE.parent
SOUND = EP / "sound"
PUBLIC = EP.parent.parent / "remotion" / "public"
OUT = Path("/data/gpfs/projects/punim0406/da_shorts/audio")
SR = 48000
FADE = 0.012


def load(path: Path, sr=SR):
    x, r = sf.read(str(path), dtype="float64", always_2d=True)
    if r != sr:
        g = np.gcd(r, sr)
        x = signal.resample_poly(x, sr // g, r // g, axis=0)
    return x


def mono(x):
    return x.mean(axis=1)


def ep_fade(n, rising=True):
    t = np.linspace(0, np.pi / 2, n)
    return np.sin(t) if rising else np.cos(t)


def room_tone(narr, timings_csv, need):
    """Concatenate the quiet middles of the narration's inserted pauses (equal-power crossfades)."""
    pieces = []
    for r in csv.DictReader(open(timings_csv)):
        if r["kind"] == "pause_inserted" and float(r["duration_s"]) >= 1.0:
            a, b = float(r["start_s"]) + 0.25, float(r["end_s"]) - 0.25
            seg = narr[int(a * SR):int(b * SR)]
            if len(seg) > SR // 2 and np.sqrt(np.mean(seg ** 2)) < 10 ** (-50 / 20):
                pieces.append(seg)
        if sum(len(p) for p in pieces) > need + SR:
            break
    xf = int(0.05 * SR)
    out = pieces[0]
    for p in pieces[1:]:
        out = np.concatenate([out[:-xf], out[-xf:] * ep_fade(xf, False) + p[:xf] * ep_fade(xf, True), p[xf:]])
    while len(out) < need:
        out = np.concatenate([out, out])
    return out[:need]


def trim_take(x, thr_db=-42.0, pad=0.05):
    env = np.abs(x)
    win = int(0.01 * SR)
    sm = np.convolve(env, np.ones(win) / win, mode="same")
    idx = np.where(sm > 10 ** (thr_db / 20))[0]
    a = max(0, idx[0] - int(pad * SR))
    b = min(len(x), idx[-1] + int(pad * SR))
    return x[a:b]


def speech_rms_db(x):
    fr = int(0.03 * SR)
    n = len(x) // fr
    e = np.sqrt(np.mean(x[: n * fr].reshape(n, fr) ** 2, axis=1) + 1e-12)
    e = e[e > 10 ** (-45 / 20)]
    return 20 * np.log10(np.mean(e)) if len(e) else -99.0


def build_voice(tl, narr, timings_csv, ref_db):
    n = int((tl["duration"] + 0.05) * SR)
    track = room_tone(narr, timings_csv, n)
    joins = []
    f = int(FADE * SR)
    for a in tl["audio"]:
        if a["kind"] == "REUSE":
            piece = narr[int(round(a["srcIn"] * SR)):int(round(a["srcOut"] * SR))].copy()
        else:
            piece = mono(load(HERE / "voice" / a["file"]))
            piece *= 10 ** ((ref_db - speech_rms_db(piece)) / 20)
        at = int(round(a["at"] * SR))
        piece = piece[: max(0, n - at)]
        L = len(piece)
        # equal-power crossfade: room tone -> piece -> room tone
        g = np.ones(L)
        fo = int(a.get("fadeOut", FADE) * SR)
        fi = int(a.get("fadeIn", FADE) * SR)
        g[:fi] = ep_fade(fi, True)
        g[-fo:] = ep_fade(fo, False)
        bed = track[at:at + L]
        track[at:at + L] = bed * np.sqrt(np.clip(1 - g ** 2, 0, 1)) + piece * g
        joins.append({"seg": a["seg"], "kind": a["kind"], "at": round(a["at"], 3), "end": round(a["at"] + L / SR, 3)})
    return track, joins


def voice_envelope(v):
    win = int(0.05 * SR)
    e = np.sqrt(np.convolve(v ** 2, np.ones(win) / win, mode="same"))
    active = (e > 10 ** (-40 / 20)).astype(float)
    # hold 250 ms, then smooth: attack ~60 ms, release ~350 ms
    active = np.maximum.accumulate(active) * 0 + active
    hold = int(0.25 * SR)
    active = np.convolve(active, np.ones(hold), mode="same") > 0
    k = int(0.12 * SR)
    return np.convolve(active.astype(float), np.hanning(k) / np.hanning(k).sum(), mode="same")


def resolve(file):
    for base in (SOUND / "sfx" / "gen", SOUND / "music" / "score", SOUND / "music" / "library", SOUND):
        p = base / file
        if p.exists():
            return p
    raise SystemExit(f"bed file not found: {file}")


def tick_track(b, n, venv):
    """The signature 2:10 clock (sound/sfx/gen clock_tick_01-04, as K09) with a low heartbeat:
    steady at r0 ticks/s, then from accelFrom an eased acceleration to r1 at the end, the heart
    rising with it (rate and level). Ends hard at `end`."""
    ticks = [mono(load(resolve(f"clock_tick_0{k}.flac"))) for k in (1, 2, 3, 4)]
    heart = mono(load(resolve("pulse_heart_55bpm.flac")))
    beat = heart[: int(1.09 * SR)]  # one lub-dub of the 55 bpm loop
    a, e, af = b["start"], b["end"], b.get("accelFrom", b["end"])
    r0, r1 = b.get("r0", 1.0), b.get("r1", 3.6)
    out = np.zeros(n)

    def rate(t, lo, hi):
        if t < af:
            return lo
        p = min(1.0, (t - af) / max(0.01, e - af))
        return lo + (hi - lo) * (p * p * (3 - 2 * p))

    def lift(t):
        return 0.0 if t < af else min(1.0, (t - af) / max(0.01, e - af))

    t, k = a, 0
    while t < e - 0.02:
        x = ticks[k % 2] * 10 ** ((b.get("gain", -8) + 4 * lift(t)) / 20)
        i = int(t * SR)
        L = min(len(x), int(e * SR) - i)
        out[i:i + L] += x[:L]
        t += 1.0 / rate(t, r0, r1)
        k += 1
    if b.get("heart", True):
        t = a + 0.5
        while t < e - 0.05:
            x = beat * 10 ** ((b.get("heartGain", -10) + 6 * lift(t)) / 20)
            i = int(t * SR)
            L = min(len(x), int(e * SR) - i)
            out[i:i + L] += x[:L]
            t += 1.0 / rate(t, 0.9, 1.9)
    duck = 10 ** (-b.get("duck_db", 0) / 20)
    out *= 1 - (1 - duck) * venv[:n]
    return np.repeat(out[:, None], 2, axis=1)


def interp_keys(keys, t, col):
    """Piecewise-linear value of column `col` of keys [[t, v1, v2, ...], ...] at time t (held at the ends)."""
    ts = [k[0] for k in keys]
    vs = [k[col] if len(k) > col else keys[0][col] for k in keys]
    return float(np.interp(t, ts, vs))


def pulse_track(b, n, venv):
    """A repeating one-shot motif (a heartbeat lub-dub, one breath of the oxygen-mask loop, ...) cut from
    an episode SFX file: events placed by integrating a piecewise-linear rate, each at its own gain and
    playback speed (keys [[t, rate/s, gain dB, speed], ...]). An event that would overlap the next is cut
    there with a 120 ms fade. Ends hard at `end` (the cut into silence)."""
    src = mono(load(resolve(b["sample"])))
    a0, a1 = b.get("slice", [0, len(src) / SR])
    ev = src[int(a0 * SR):int(a1 * SR)]
    keys = b["keys"]
    a, e = b["start"], b["end"]
    out = np.zeros(n)
    t = a
    while t < e - 0.05:
        rate = interp_keys(keys, t, 1)
        g = 10 ** (interp_keys(keys, t, 2) / 20)
        sp = interp_keys(keys, t, 3) if len(keys[0]) > 3 else 1.0
        x = ev if abs(sp - 1) < 1e-3 else signal.resample(ev, int(len(ev) / sp))
        nxt = t + 1.0 / rate
        L = min(len(x), int((min(nxt, e) - t) * SR) + int(0.12 * SR), int(e * SR) - int(t * SR))
        x = x[:L].copy()
        if L < len(ev):
            f = min(L, int(0.12 * SR))
            x[-f:] *= ep_fade(f, False)
        i = int(t * SR)
        out[i:i + L] += x * g
        t = nxt
    duck = 10 ** (-b.get("duck_db", 0) / 20)
    out *= 1 - (1 - duck) * venv[:n]
    return np.repeat(out[:, None], 2, axis=1)


def build_bed(tl, venv):
    n = int((tl["duration"] + 0.05) * SR)
    out = np.zeros((n, 2))
    for b in tl.get("bed", []):
        if b["file"] == "@ticks":
            out += tick_track(b, n, venv)
            continue
        if b["file"] == "@pulse":
            out += pulse_track(b, n, venv)
            continue
        x = load(resolve(b["file"]))
        if x.shape[1] == 1:
            x = np.repeat(x, 2, axis=1)
        x = x[int(b.get("offset", 0) * SR):]
        a = int(b["start"] * SR)
        end = b["end"]
        L = (int(end * SR) - a) if end is not None else len(x)
        L = min(L, n - a)
        if L <= 0:
            continue
        if len(x) < L:
            if b.get("loop", True):
                x = np.concatenate([x] * (L // len(x) + 1))
            else:
                L = len(x)
        seg = x[:L] * 10 ** (b.get("gain", 0) / 20)
        fi, fo = int(b.get("fade_in", 0.05) * SR), int(b.get("fade_out", 0.15) * SR)
        g = np.ones(L)
        if fi:
            g[:min(fi, L)] = ep_fade(min(fi, L), True)
        if fo:
            g[-min(fo, L):] = np.minimum(g[-min(fo, L):], ep_fade(min(fo, L), False))
        if "ramp" in b:  # a build: gain (dB, relative to `gain`) follows [[t, dB], ...] linearly
            tt = (a + np.arange(L)) / SR
            g = g * 10 ** (np.interp(tt, [k[0] for k in b["ramp"]], [k[1] for k in b["ramp"]]) / 20)
        duck = 10 ** (-b.get("duck_db", 0) / 20)
        g = g * (1 - (1 - duck) * venv[a:a + L])
        out[a:a + L] += seg * g[:, None]
    return out


def true_peak_limit(x, ceiling_db=-1.0):
    ceil = 10 ** (ceiling_db / 20)
    up = signal.resample_poly(x, 4, 1, axis=0)
    pk = np.abs(up).max(axis=1)
    pk = pk.reshape(-1, 4).max(axis=1)[: len(x)]
    need = np.minimum(1.0, ceil * 0.985 / np.maximum(pk, 1e-9))
    # look-ahead 5 ms min filter, then smooth (attack instant via min, release 80 ms)
    la = int(0.005 * SR)
    from scipy.ndimage import minimum_filter1d
    g = minimum_filter1d(need, size=2 * la + 1)
    rel = np.exp(-1 / (0.08 * SR))
    sm = np.empty_like(g)
    cur = 1.0
    for i, v in enumerate(g):
        cur = v if v < cur else v + (cur - v) * rel
        sm[i] = cur
    sm = minimum_filter1d(sm, size=la)
    return x * sm[:, None]


def measure(x):
    meter = pyln.Meter(SR)
    lufs = meter.integrated_loudness(x)
    up = signal.resample_poly(x, 4, 1, axis=0)
    tp = 20 * np.log10(np.abs(up).max() + 1e-12)
    return lufs, tp


def main():
    spec = json.load(open(HERE / "shorts_spec.json"))
    narr_path = PUBLIC / spec["narration"]
    narr = mono(load(narr_path))
    timings_csv = EP / spec["timings"]
    # reference level: the reused narration's own speech level
    ref_db = speech_rms_db(narr[int(60 * SR):int(200 * SR)])
    OUT.mkdir(parents=True, exist_ok=True)
    slugs = sys.argv[1:] or [s["slug"] for s in spec["shorts"]]
    for slug in slugs:
        tl = json.load(open(HERE / "timelines" / f"{slug}.json"))
        voice, joins = build_voice(tl, narr, timings_csv, ref_db)
        venv = voice_envelope(voice)
        bed = build_bed(tl, venv)
        mix = bed + voice[:, None] * np.array([1.0, 1.0])
        # silence windows: everything (voice, room tone, bed) goes to digital zero, 5 ms fades
        for a, b in tl.get("silence", []):
            i0, i1 = int(a * SR), int(b * SR)
            f = int(0.005 * SR)
            mix[i0 - f:i0] *= np.linspace(1, 0, f)[:, None]
            mix[i0:i1] = 0
            mix[i1:i1 + f] *= np.linspace(0, 1, f)[:, None]
            voice[i0:i1] = 0
        v_l, _ = measure(np.repeat(voice[:, None], 2, axis=1))
        b_l, _ = measure(bed)
        lufs, _ = measure(mix)
        for _ in range(3):  # gain to -14, limit, re-measure (limiting lowers loudness a little)
            mix = mix * 10 ** ((-14.0 - lufs) / 20)
            mix = true_peak_limit(mix, -1.6)  # headroom: AAC encoding adds ~0.3 dB of true peak
            lufs, tp = measure(mix)
            if abs(lufs + 14.0) < 0.15:
                break
        # exactly the picture's length (whole frames), so the mux needs no padding
        n = int(round(np.ceil(tl["duration"] * tl["fps"] - 1e-6) / tl["fps"] * SR))
        if len(mix) < n:
            mix = np.concatenate([mix, np.zeros((n - len(mix), 2))])
            voice = np.concatenate([voice, np.zeros(n - len(voice))])
        mix = mix[:n]
        sf.write(str(OUT / f"{slug}_voice.wav"), voice[:n], SR, subtype="PCM_24")
        sf.write(str(OUT / f"{slug}_mix.wav"), mix, SR, subtype="PCM_24")
        lufs, tp = measure(mix)
        rep = {"slug": slug, "seconds": round(n / SR, 3), "lufs_i": round(lufs, 2), "true_peak_dbtp": round(tp, 2),
               "voice_ref_db": round(ref_db, 2), "bed_minus_voice_lu": round(b_l - v_l, 1), "joins": joins}
        (HERE / "timelines" / f"{slug}_mix.json").write_text(json.dumps(rep, indent=1) + "\n")
        print(f"{slug}: {n / SR:.2f} s  {lufs:.2f} LUFS  TP {tp:.2f} dBTP  bed {b_l - v_l:+.1f} LU vs voice")


if __name__ == "__main__":
    main()
