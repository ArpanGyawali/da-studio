#!/usr/bin/env python3
"""Narration track + sound bed + master for each episode 02 Short (reads timelines/<slug>.json).

    PY=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin/python
    $PY mix_shorts.py [slug ...]   -> /data/gpfs/projects/punim0406/da_shorts/ep02/audio/<slug>_{voice,mix}.wav
                                      + timelines/<slug>_mix.json (measurements, joins)

Voice: every REUSE / WEF piece is a sample-exact slice of the FINAL mix v5 voice stems
(ep02_narration_v5 + ep02_wef_v5: the narration chain and her archive treatment as broadcast; the stems run
on the master's clock, checked: lag 0.00 ms, r 0.86 against the master). NEW lines: their chosen take
(voice/takes.json) once recorded, level-matched; until then a placeholder of room tone only.
Each piece sits on a continuous room-tone bed (cut from the narration master's own pauses) with
equal-power fades (12 ms default), so no join is a hard cut to digital silence.
Bed: the episode's own SFX (da_render/ep02_sound/sfx_gen) and score cues (da_render/ep02_sound/score),
each ducked under the voice by duck_db; "rate" plays a file faster (tape rewind squeezed into the 1 s
flash-forward). Silence windows are digital zero. Master: -14 LUFS integrated, true peak <= -1.6 dBTP in
the WAV (the AAC adds ~0.3 dB), 48 kHz stereo 24-bit.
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
from scipy.ndimage import minimum_filter1d

HERE = Path(__file__).resolve().parent
EP = HERE.parent
SND = Path("/data/gpfs/projects/punim0406/da_render/ep02_sound")
STEMS = [SND / "stems" / "ep02_narration_v5.flac", SND / "stems" / "ep02_wef_v5.flac"]
MASTER = Path("/data/gpfs/projects/punim0406/da_render/ep02_voice/full/ep02_narration_master_fx.wav")
OUT = Path("/data/gpfs/projects/punim0406/da_shorts/ep02/audio")
SR = 48000
FADE = 0.012


def load(path: Path, a: float | None = None, b: float | None = None):
    info = sf.info(str(path))
    start = int(a * info.samplerate) if a is not None else 0
    stop = int(b * info.samplerate) if b is not None else None
    x, r = sf.read(str(path), start=start, stop=stop, dtype="float64", always_2d=True)
    if r != SR:
        g = np.gcd(r, SR)
        x = signal.resample_poly(x, SR // g, r // g, axis=0)
    return x


def mono(x):
    return x.mean(axis=1)


def ep_fade(n, rising=True):
    t = np.linspace(0, np.pi / 2, max(1, n))
    return np.sin(t) if rising else np.cos(t)


_VOICE: dict = {}


def voice_slice(a: float, b: float):
    """Narration + WEF stems (mono) between a and b seconds of the master clock."""
    return sum(mono(load(p, a, b)) for p in STEMS)


def room_tone(need: int):
    """Quiet middles of the master's longer pauses (gaps >= 0.9 s between lines), equal-power joined."""
    rows = list(csv.DictReader(open(EP / "voice" / "full" / "timeline_AP.csv")))
    pieces = []
    for r in rows:
        gap = float(r["gap_after"] or 0)
        if gap >= 0.9:
            a, b = float(r["end"]) + 0.25, float(r["end"]) + gap - 0.25
            seg = mono(load(MASTER, a, b))
            if len(seg) > SR // 3 and np.sqrt(np.mean(seg ** 2)) < 10 ** (-50 / 20):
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


def speech_rms_db(x):
    fr = int(0.03 * SR)
    n = len(x) // fr
    e = np.sqrt(np.mean(x[: n * fr].reshape(n, fr) ** 2, axis=1) + 1e-12)
    e = e[e > 10 ** (-45 / 20)]
    return 20 * np.log10(np.mean(e)) if len(e) else -99.0


def build_voice(tl, ref_db):
    n = int((tl["duration"] + 0.05) * SR)
    track = room_tone(n)
    joins = []
    for a in tl["audio"]:
        if a["kind"] == "REUSE":
            piece = voice_slice(a["srcIn"], a["srcOut"])
        elif a.get("file"):
            piece = mono(load(HERE / "voice" / a["file"]))
            piece *= 10 ** ((ref_db - speech_rms_db(piece)) / 20)
        else:
            joins.append({"seg": a["seg"], "kind": "NEW-placeholder", "at": a["at"], "end": round(a["at"] + a["dur"], 3)})
            continue
        at = int(round(a["at"] * SR))
        piece = piece[: max(0, n - at)]
        L = len(piece)
        g = np.ones(L)
        fi, fo = int(a.get("fadeIn", FADE) * SR), int(a.get("fadeOut", FADE) * SR)
        g[:fi] = ep_fade(fi, True)
        g[-fo:] = ep_fade(fo, False)
        bed = track[at:at + L]
        track[at:at + L] = bed * np.sqrt(np.clip(1 - g ** 2, 0, 1)) + piece * g
        joins.append({"seg": a["seg"], "kind": a["kind"], "at": a["at"], "end": round(a["at"] + L / SR, 3)})
    return track, joins


def voice_envelope(v):
    win = int(0.05 * SR)
    e = np.sqrt(np.convolve(v ** 2, np.ones(win) / win, mode="same"))
    active = (e > 10 ** (-40 / 20)).astype(float)
    active = np.convolve(active, np.ones(int(0.25 * SR)), mode="same") > 0
    k = int(0.12 * SR)
    return np.convolve(active.astype(float), np.hanning(k) / np.hanning(k).sum(), mode="same")


def resolve(file):
    # sfx_gen / score: the episode's own sound; da_shorts/ep02/sfx: Shorts-only sounds cut from them
    # (sig_cue_01.wav = the channel's 0.48 s signature: radio crackle + one heartbeat thump, under every frame-1 hook)
    for base in (SND / "sfx_gen", SND / "score", Path("/data/gpfs/projects/punim0406/da_shorts/ep02/sfx")):
        if (base / file).exists():
            return base / file
    raise SystemExit(f"bed file not found: {file}")


def build_bed(tl, venv, n):
    out = np.zeros((n, 2))
    for b in tl.get("bed", []):
        x = load(resolve(b["file"]))
        if x.shape[1] == 1:
            x = np.repeat(x, 2, axis=1)
        x = x[int(b.get("offset", 0) * SR):]
        if b.get("rate", 1) != 1:
            x = signal.resample(x, int(len(x) / b["rate"]), axis=0)
        a = int(b["start"] * SR)
        L = (int(b["end"] * SR) - a) if b.get("end") is not None else len(x)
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
        if "ramp" in b:
            tt = (a + np.arange(L)) / SR
            g = g * 10 ** (np.interp(tt, [k[0] for k in b["ramp"]], [k[1] for k in b["ramp"]]) / 20)
        duck = 10 ** (-b.get("duck_db", 0) / 20)
        g = g * (1 - (1 - duck) * venv[a:a + L])
        out[a:a + L] += seg * g[:, None]
    return out


def true_peak_limit(x, ceiling_db=-1.6):
    ceil = 10 ** (ceiling_db / 20)
    up = signal.resample_poly(x, 4, 1, axis=0)
    pk = np.abs(up).max(axis=1).reshape(-1, 4).max(axis=1)[: len(x)]
    need = np.minimum(1.0, ceil * 0.985 / np.maximum(pk, 1e-9))
    la = int(0.005 * SR)
    g = minimum_filter1d(need, size=2 * la + 1)
    rel = np.exp(-1 / (0.08 * SR))
    sm = np.empty_like(g)
    cur = 1.0
    for i, v in enumerate(g):
        cur = v if v < cur else v + (cur - v) * rel
        sm[i] = cur
    return x * minimum_filter1d(sm, size=la)[:, None]


def measure(x):
    lufs = pyln.Meter(SR).integrated_loudness(x)
    tp = 20 * np.log10(np.abs(signal.resample_poly(x, 4, 1, axis=0)).max() + 1e-12)
    return lufs, tp


def main():
    spec = json.load(open(HERE / "shorts_spec.json"))
    ref_db = speech_rms_db(voice_slice(400, 520))
    OUT.mkdir(parents=True, exist_ok=True)
    for slug in sys.argv[1:] or [s["slug"] for s in spec["shorts"]]:
        tl = json.load(open(HERE / "timelines" / f"{slug}.json"))
        voice, joins = build_voice(tl, ref_db)
        n = len(voice)
        venv = voice_envelope(voice)
        bed = build_bed(tl, venv, n)
        mix = bed + voice[:, None]
        for a, b in tl.get("silence", []):
            i0, i1, f = int(a * SR), int(b * SR), int(0.005 * SR)
            mix[i0 - f:i0] *= np.linspace(1, 0, f)[:, None]
            mix[i0:i1] = 0
            mix[i1:i1 + f] *= np.linspace(0, 1, f)[:, None]
            voice[i0:i1] = 0
        # speech over bed while a word sounds (400 ms windows), the long mix's own check
        w = int(0.4 * SR)
        sob = []
        for i in range(0, n - w, w):
            vv = np.sqrt(np.mean(voice[i:i + w] ** 2))
            if vv > 10 ** (-32 / 20):
                sob.append(20 * np.log10(vv / (np.sqrt(np.mean(bed[i:i + w] ** 2)) + 1e-9)))
        sob_med = float(np.median(sob)) if sob else 99.0
        sob_p5 = float(np.percentile(sob, 5)) if sob else 99.0
        v_l, _ = measure(np.repeat(voice[:, None], 2, axis=1))
        b_l, _ = measure(bed)
        lufs, _ = measure(mix)
        for _ in range(10):
            mix = true_peak_limit(mix * 10 ** ((-14.0 - lufs) / 20))
            lufs, tp = measure(mix)
            if abs(lufs + 14.0) < 0.1:
                break
        nn = int(round(np.ceil(tl["duration"] * tl["fps"] - 1e-6) / tl["fps"] * SR))
        if len(mix) < nn:
            mix = np.concatenate([mix, np.zeros((nn - len(mix), 2))])
            voice = np.concatenate([voice, np.zeros(nn - len(voice))])
        mix, voice = mix[:nn], voice[:nn]
        sf.write(str(OUT / f"{slug}_voice.wav"), voice, SR, subtype="PCM_24")
        sf.write(str(OUT / f"{slug}_mix.wav"), mix, SR, subtype="PCM_24")
        lufs, tp = measure(mix)
        rep = {"slug": slug, "seconds": round(nn / SR, 3), "lufs_i": round(lufs, 2), "true_peak_dbtp": round(tp, 2),
               "bed_minus_voice_lu": round(b_l - v_l, 1),
               "speech_over_bed_db_median": round(sob_med, 1), "speech_over_bed_db_p5": round(sob_p5, 1), "joins": joins}
        (HERE / "timelines" / f"{slug}_mix.json").write_text(json.dumps(rep, indent=1) + "\n")
        print(f"{slug}: {nn / SR:.2f} s  {lufs:.2f} LUFS  TP {tp:.2f} dBTP  bed {b_l - v_l:+.1f} LU vs voice  speech/bed median {sob_med:.1f} dB p5 {sob_p5:.1f}")


if __name__ == "__main__":
    main()
