"""Episode 05 (BA 5390) SFX: every sound in SOUND_PLAN.md that is not a finished recording, generated in code (seeded,
owned by the channel), plus copies of the two episode 04 files that fit.  -> BULK/sfx_gen/*.flac + sfx_manifest.csv (here)

    $PY make_sfx.py                   # every family (about 2 min on the laptop, CPU only)
    $PY make_sfx.py motif hangar      # only these families

Same method as episodes 01, 02 and 04: their generator helpers are imported, not copied (episode 01: wind model,
impact, reverb IR, loop cross-fade, loudness, radio band; episode 02: modes, pan, the tape stop). Nothing here is a
recording of a real aircraft, a real radio call or a real voice. The radio "voice" treatment is radio_filter.py.

Families
  motif    THE CLICK (one torque-limiting screwdriver cam-over) and the same click doubled and wrong
  wind     the cockpit wind in three heights (one continuous bed in the mix: high -> mid -> low), the cold thin layer,
           the 1.3 s decompression rush, the gust that tears the reply away
  cabin    One-Eleven cabin in the climb (rear jets, no propellers), galley cutlery, THE BANG, the rattle after it,
           the autopilot-off tone (generic), three gear clunks (generic), a cloth snap, tyres touching, reverse thrust
  hangar   strip light, hangar and stores room tone, tools on metal, bolts in a drawer, the carousel and its drawer,
           a bolt between fingers, the speedbrace, a bolt turning in a nut, the thread riding over, a bolt on cloth,
           the paper slide, the van, a distant hangar door
  radio    static bed, squelch open/close, crackle, a soft radar sweep (all synthetic; no voice in any of them)
  stings   the Rewind (the wind bed wound back, no click), the low pulse for the range calls
  reuse    copies of episode 04's air floor and soft sub hit (procedural, owned by the channel)

Beds/loops are -23 LUFS integrated, one-shots -1 dBFS peak (as episodes 01, 02 and 04). Sync points are in the manifest
as "sync=<s>". 48 kHz stereo FLAC 16-bit.
"""
import csv
import importlib.util
import os
import shutil
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy import signal

HERE = Path(__file__).resolve().parent
EP = HERE.parent
EP01 = HERE.parents[1] / "01-everest-1996" / "sound"
EP02 = HERE.parents[1] / "02-manaslu-2022" / "sound"
EP04_GEN = HERE.parents[1] / "04-koepcke-lansa-508" / "sound" / "bulk" / "sfx_gen"
SPARTAN_BULK = Path("/data/gpfs/projects/punim0406/da_render/ep05_sound")
BULK = Path(os.environ["DA05_BULK"]) if os.environ.get("DA05_BULK") else (SPARTAN_BULK if SPARTAN_BULK.parent.exists() else HERE / "bulk")
GEN = BULK / "sfx_gen"
MANIFEST_CSV = HERE / "sfx_manifest.csv"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m1 = _load("ep01_make_sfx", EP01 / "make_sfx.py")
m2 = _load("ep02_make_sfx", EP02 / "make_sfx.py")
m5 = _load("ep02_make_sfx_v5", EP02 / "make_sfx_v5.py")
SR = m1.SR
secs, sos, fade, place = m1.secs, m1.sos_filter, m1.fade, m1.place
modes, pan = m2.modes, m2.pan
MANIFEST = []


def write(name, x, family, desc, seed, loop=False, mode="bed"):
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    x = m1.norm_lufs(x) if mode == "bed" else m1.norm_peak(x)
    rng = np.random.default_rng(12345)
    d = (rng.random(x.shape) - rng.random(x.shape)) / 32768.0
    y = np.clip(x + d, -1, 1).astype(np.float32)
    GEN.mkdir(parents=True, exist_ok=True)
    p = GEN / f"{name}.flac"
    sf.write(p, y, SR, subtype="PCM_16")
    L = m1.lufs(y) if len(y) > SR * 0.5 else float("nan")
    pk = 20 * np.log10(np.max(np.abs(y)) + 1e-12)
    MANIFEST.append(dict(file=f"gen/{p.name}", family=family, seconds=f"{len(y) / SR:.2f}", lufs_i=f"{L:.1f}",
                         peak_dbfs=f"{pk:.1f}", loop="yes" if loop else "no", seed=seed, description=desc))
    print(f"  {p.name:32s} {len(y) / SR:6.1f}s {L:6.1f} LUFS peak {pk:5.1f}")


def tarr(dur):
    n = secs(dur)
    return n, np.arange(n) / SR


def room(x, rng, rt=0.6, wet=0.25, hf=2.5):
    ir = m1.reverb_ir(rt, rng, hf_decay=hf)
    st = np.stack([x, x], 1) if x.ndim == 1 else x
    st = np.concatenate([st, np.zeros((secs(rt * 0.6), 2))])
    return st + wet * m1.convolve_st(st.mean(1), ir)[: len(st)]


def loop_bed(make, seconds, xf=4.0):
    x = make(secs(seconds + xf))
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    return m1.loop_xfade(x, secs(seconds), secs(xf))


def steel(rng, dur, f0, spread=(1.0, 2.3, 3.9, 5.4, 7.7, 9.6), tau=0.05, tilt=0.8, tick=0.5):
    """A small steel part struck: inharmonic partials, the high ones dying first, and a sub-millisecond contact tick."""
    n, t = tarr(dur)
    fr = [f0 * r * (1 + rng.normal(0, 0.01)) for r in spread]
    fr = [f for f in fr if f < 20000]
    dc = [tau / (r ** 0.9) for r in spread][: len(fr)]
    am = [1.0 / (r ** tilt) for r in spread][: len(fr)]
    body = modes(t, fr, dc, am, rng) * np.minimum(1, t / 0.0002)
    tk = sos(rng.standard_normal(n) * np.exp(-t / 0.0006), "highpass", 3000, 2)
    return body + tick * tk


def stick_slip(rng, L, rate0, rate1, freqs, decays, amps):
    n, t = tarr(L)
    rate = rate0 + (rate1 - rate0) * (t / L)
    ph = np.cumsum(rate) / SR
    pulses = np.zeros(n)
    idx = np.flatnonzero(np.diff(np.floor(ph)) > 0)
    pulses[idx] = rng.uniform(0.4, 1.0, len(idx))
    out = np.zeros(n)
    for f, d, a in zip(freqs, decays, amps):
        b, aa = signal.iirpeak(f, max(2.0, f * np.pi * d), fs=SR)
        out += signal.lfilter(b, aa, pulses) * a
    return out * np.sin(np.pi * np.clip(t / L, 0, 1)) ** 0.5


# ----------------------------------------------------------------------------- motif: the click
def one_click(rng, pitch=1.0, weight=1.0):
    """A torque-limiting screwdriver camming over: the clutch balls drop into the next detent. Two contacts 9 ms apart
    (ride-up release, then the seat), a hard small steel ring, a short handle knock. Dry and close; no room."""
    n, t = tarr(0.22)
    x = np.zeros(n)
    a = steel(rng, 0.05, 3100 * pitch, tau=0.006, tilt=0.6, tick=0.9)
    b = steel(rng, 0.12, 2350 * pitch, tau=0.013, tilt=0.9, tick=0.6)
    place(x, 0.55 * a, 0.004)
    place(x, 1.0 * b, 0.013)
    knock = np.sin(2 * np.pi * 410 * pitch * t + 0.3) * np.exp(-t / 0.012) * np.minimum(1, t / 0.0005)
    place(x, 0.35 * weight * knock[: secs(0.1)], 0.013)
    return m1.softclip(x / np.max(np.abs(x)) * 1.1, 1.2)


def fam_motif():
    rng = np.random.default_rng(5501)
    c = one_click(rng)
    st = np.stack([c, c], 1)                                        # dead centre: it must survive a phone speaker
    write("click_01", fade(st, 0, 0.02), "motif",
          "THE CLICK: one torque-limiting screwdriver cam-over, dry and close (procedural stand-in for a recorded click) [sync=0.013]",
          5501, mode="oneshot")
    # (e) the same click, doubled and wrong: the first lands early and soft, the second 70 ms later a semitone and a
    # half flat, with a short scrape of thread between them (the cam riding over a bolt that is not gripping)
    rng = np.random.default_rng(5501)
    c1 = one_click(rng)
    rng = np.random.default_rng(5501)
    c2 = one_click(rng, pitch=2 ** (-1.5 / 12), weight=1.3)
    n, t = tarr(0.42)
    x = np.zeros(n)
    place(x, 0.8 * c1, 0.0)
    scr = sos(np.random.default_rng(5502).standard_normal(secs(0.06)), "bandpass", [1500, 5200], 2)
    scr *= np.sin(np.linspace(0, np.pi, len(scr))) ** 2
    place(x, 0.10 * scr, 0.022)
    place(x, 1.0 * c2, 0.083 - 0.013)
    st = np.stack([x, x], 1)
    write("click_double_wrong_01", fade(st, 0, 0.02), "motif",
          "click (e): the same click doubled, the second 70 ms late and 1.5 semitones flat, a thread scrape between [sync=0.013]",
          5502, mode="oneshot")


# ----------------------------------------------------------------------------- wind (the cockpit, bang -> touchdown)
def cockpit_wind(seed, seconds, preset, buffet, hole, hole_f):
    """Episode 01's wind model driven hard, plus what an open windscreen frame adds: a low buffet beating on the cabin
    (Helmholtz-like thump, a few Hz) and a narrow roar where the air tears over the frame edge."""
    rng = np.random.default_rng(seed)
    x = m1.wind(seconds, rng, preset)
    n = len(x)
    xf = secs(4.0)

    def extra(m):
        t = np.arange(m) / SR
        beat = 0.55 + 0.45 * np.sin(2 * np.pi * np.cumsum(7.0 + 3.0 * m1.ctrl(m, 0.3, rng, -1, 1)) / SR)
        buf = sos(rng.standard_normal(m), "lowpass", 75, 4) * beat * (0.6 + 0.4 * m1.ctrl(m, 0.5, rng))
        edge = sos(rng.standard_normal(m), "bandpass", [hole_f * 0.75, hole_f * 1.35], 2) * (0.5 + 0.5 * m1.ctrl(m, 1.2, rng))
        del t
        return np.stack([buf, edge], 1)

    e = m1.loop_xfade(extra(n + xf), n, xf)
    s = np.std(x) + 1e-9
    buf = e[:, 0] / (np.std(e[:, 0]) + 1e-9) * s * buffet
    edge = e[:, 1] / (np.std(e[:, 1]) + 1e-9) * s * hole
    return x + np.stack([buf + edge, buf + np.roll(edge, 700)], 1)


def fam_wind():
    hi = dict(base=0.95, drift=0.10, rate=10.0, amp=(0.15, 0.45), body=(300, 760), whistle=0.55, hiss=1.15, rumble=1.5, flutter=0.75)
    md = dict(base=0.70, drift=0.10, rate=7.0, amp=(0.15, 0.40), body=(250, 620), whistle=0.40, hiss=0.85, rumble=1.2, flutter=0.5)
    lo = dict(base=0.46, drift=0.08, rate=5.0, amp=(0.10, 0.30), body=(210, 500), whistle=0.22, hiss=0.55, rumble=0.9, flutter=0.3)
    write("wind_cockpit_high_01", cockpit_wind(5510, 60, hi, 0.9, 0.55, 1500), "wind",
          "cockpit wind, 17,300 ft at over 600 km/h through the open frame: roar, hard low buffet, edge tear; seamless 60 s loop",
          5510, loop=True)
    write("wind_cockpit_mid_01", cockpit_wind(5511, 60, md, 0.6, 0.4, 1200), "wind",
          "cockpit wind, level at 10,000 ft and slowed: the same wind, less roar, slower buffet; seamless 60 s loop", 5511, loop=True)
    write("wind_cockpit_low_01", cockpit_wind(5512, 60, lo, 0.35, 0.25, 950), "wind",
          "cockpit wind, below 4,000 ft on the approach: thinner, lower, steadier; seamless 60 s loop", 5512, loop=True)
    rng = np.random.default_rng(5513)
    x = m1.wind(14, rng, dict(m1.WIND_PRESETS["gusty"], whistle=0.9, hiss=0.8, rumble=0.1, body=(600, 1400)), loop=False)
    write("wind_cold_thin_01", fade(sos(x, "highpass", 700, 2), 1.5, 3.0), "wind",
          "thin, high, cold wind layer for the minus-seventeen beat (sits on the main bed), 14 s", 5513)
    # the 1.3 s rush: cabin air leaving through the frame
    rng = np.random.default_rng(5514)
    n, t = tarr(2.2)
    env = np.minimum(1, t / 0.03) * np.exp(-np.maximum(0, t - 0.25) / 0.38)
    fc = 5200 * np.exp(-t / 0.5) + 500
    nz = rng.standard_normal(n)
    y = np.zeros(n)
    blk = secs(0.02)
    zi = None
    for i in range(0, n, blk):                                  # a falling low-pass, block by block (state carried)
        so = signal.butter(2, min(fc[i], 20000), "lowpass", fs=SR, output="sos")
        if zi is None:
            zi = signal.sosfilt_zi(so) * 0
        y[i:i + blk], zi = signal.sosfilt(so, nz[i:i + blk], zi=zi)
    y = sos(y, "highpass", 90, 2) * env
    write("decomp_rush_01", fade(m5.stereo(y, 0.3, 4), 0, 0.3), "wind",
          "the rush: cabin air leaving through the frame, 1.3 s then gone [sync=0.0]", 5514, mode="oneshot")
    rng = np.random.default_rng(5515)
    n, t = tarr(1.4)
    g = sos(rng.standard_normal(n), "bandpass", [350, 3800], 2) * np.exp(-((t - 0.45) / 0.22) ** 2)
    g += sos(rng.standard_normal(n), "lowpass", 120, 2) * np.exp(-((t - 0.5) / 0.3) ** 2) * 2.0
    write("wind_gust_tear_01", pan(g, -0.2) + pan(np.roll(g, secs(0.05)), 0.6) * 0.6, "wind",
          "one hard gust that tears the reply text away [sync=0.45]", 5515, mode="oneshot")


# ----------------------------------------------------------------------------- cabin
def fam_cabin():
    rng = np.random.default_rng(5520)

    def cabin(n):
        t = np.arange(n) / SR
        rum = sos(rng.standard_normal(n), "lowpass", 140, 2) * (0.85 + 0.15 * m1.ctrl(n, 0.3, rng))
        air = sos(rng.standard_normal(n), "bandpass", [300, 2600], 1) * 0.16 * (0.9 + 0.1 * m1.ctrl(n, 0.2, rng))
        # two rear-mounted jets: a soft low tone each, beating slowly, far behind the listener
        f1, f2 = 118.0, 118.0 * 1.006
        tone = 0.05 * (np.sin(2 * np.pi * f1 * t) + np.sin(2 * np.pi * f2 * t + 1.0)) + 0.012 * np.sin(2 * np.pi * 2 * f1 * t)
        whine = 0.004 * np.sin(2 * np.pi * 2950 * t + 3 * np.sin(2 * np.pi * 0.11 * t))
        air2 = sos(rng.standard_normal(n), "bandpass", [300, 2600], 1) * 0.16
        return np.stack([rum + air + tone + whine, np.roll(rum, 300) + air2 + tone + whine], 1)
    write("cabin_jet_01", loop_bed(cabin, 40), "cabin",
          "One-Eleven cabin in the climb: two rear jets as a low rumble and a slow beat, airflow; no propellers; 40 s loop", 5520, loop=True)
    # galley cutlery: a few light steel and china touches
    rng = np.random.default_rng(5521)
    n, t = tarr(4.0)
    x = np.zeros(n)
    for at, f0, a, ta in ((0.15, 2900, 0.7, 0.05), (0.42, 3600, 0.5, 0.04), (0.50, 2500, 0.35, 0.06), (1.55, 1900, 0.8, 0.09),
                          (1.63, 4100, 0.3, 0.03), (2.60, 3300, 0.6, 0.05), (2.71, 2700, 0.4, 0.05), (3.20, 1450, 0.5, 0.11)):
        place(x, a * steel(rng, 0.35, f0, tau=ta, tick=0.3), at)
    write("cutlery_01", room(x, rng, 0.35, 0.15), "cabin", "galley: cutlery and china, a few light touches over 4 s [sync=0.15]", 5521, mode="oneshot")
    # THE BANG: dry, very short, very loud; the pressure leaves behind it (the wind bed takes over from 0.2 s)
    rng = np.random.default_rng(5522)
    n, t = tarr(1.6)
    t0 = 0.05
    tt = np.maximum(0, t - t0)
    on = (t >= t0)
    crack = sos(rng.standard_normal(n), "bandpass", [700, 7000], 2) * np.exp(-tt / 0.012) * on
    f = 46 + 110 * np.exp(-tt / 0.02)
    thump = np.sin(2 * np.pi * np.cumsum(f * on) / SR) * np.exp(-tt / 0.11) * on
    body = sos(rng.standard_normal(n), "bandpass", [90, 600], 2) * np.exp(-tt / 0.05) * on
    whoosh = sos(rng.standard_normal(n), "bandpass", [250, 3200], 2) * np.minimum(1, tt / 0.03) * np.exp(-tt / 0.16) * on
    x = m1.softclip(0.9 * thump + 2.6 * crack + 1.6 * body, 1.6) + 0.5 * whoosh      # the crack and body carry it on small speakers
    st = np.stack([x, np.roll(x, 3)], 1)
    st += 0.06 * m1.convolve_st(x, m1.reverb_ir(0.25, rng, hf_decay=3.0, predelay=0.002))[:n]      # a cabin, not a hall
    write("bang_01", fade(st, 0, 0.25), "cabin",
          "THE BANG: a dry, very short thump and crack at 0.05 s, the pressure whoosh behind it; the loudest sound of the film [sync=0.05]",
          5522, mode="oneshot")
    # the rattle after it: trolley, cutlery, a tray going over
    rng = np.random.default_rng(5523)
    n, t = tarr(2.4)
    x = np.zeros(n)
    k = 0.0
    while k < 1.7:
        place(x, rng.uniform(0.3, 1.0) * np.exp(-k / 0.9) * steel(rng, 0.25, rng.uniform(1300, 4800), tau=rng.uniform(0.02, 0.07), tick=0.4), k)
        k += rng.exponential(0.055)
    x += stick_slip(rng, 2.4, 28, 9, [310, 760, 1500], [0.03, 0.02, 0.012], [1.0, 0.5, 0.25])[:n] * 0.5
    write("trolley_rattle_01", room(x, rng, 0.3, 0.15), "cabin", "after the bang: trolley and cutlery thrown about, 1.7 s dying [sync=0.0]", 5523, mode="oneshot")
    # autopilot off: ONE generic warning tone (not a BAC recording, not modelled on one)
    n, t = tarr(0.75)
    tone = (np.sin(2 * np.pi * 1320 * t) + 0.35 * np.sin(2 * np.pi * 2640 * t)) * np.minimum(1, t / 0.006) * np.clip((0.62 - t) / 0.05, 0, 1)
    write("ap_tone_01", room(sos(tone, "bandpass", [500, 4000], 2), np.random.default_rng(5524), 0.2, 0.08), "cabin",
          "one generic warning tone as AUTOPILOT OFF lights (a plain tone; not a real BAC warning) [sync=0.0]", 5524, mode="oneshot")
    # three soft clunks (gear lamps)
    rng = np.random.default_rng(5525)
    n, t = tarr(2.6)
    x = np.zeros(n)
    for at, a in ((0.1, 0.9), (0.95, 1.0), (1.7, 0.85)):
        m, tm = tarr(0.5)
        cl = np.sin(2 * np.pi * (68 + 40 * np.exp(-tm / 0.02)) * tm) * np.exp(-tm / 0.09)
        cl = 0.5 * cl + sos(rng.standard_normal(m) * np.exp(-tm / 0.025), "bandpass", [180, 1400], 2) * 2.2 + 0.25 * steel(rng, 0.5, 520, tau=0.03, tick=0.1)
        place(x, a * cl, at)
    write("gear_clunks_01", room(x, rng, 0.3, 0.12), "cabin", "three soft low clunks as the gear locks (generic) [sync=0.1, 0.95, 1.7]", 5525, mode="oneshot")
    # cloth snap (the kick): trouser cloth cracking in the wind, twice
    for v, seed in ((1, 5526), (2, 5527)):
        rng = np.random.default_rng(seed)
        n, t = tarr(0.5)
        sn = sos(rng.standard_normal(n), "bandpass", [600, 6500], 2) * np.exp(-t / 0.018) * np.minimum(1, t / 0.001)
        sn += sos(rng.standard_normal(n), "bandpass", [120, 500], 2) * np.exp(-t / 0.05) * 0.8
        write(f"cloth_snap_{v:02d}", np.stack([sn, sn], 1), "cabin", "a sharp snap of cloth in the wind (the kick) [sync=0.0]", seed, mode="oneshot")
    # tyres: main wheels chirp (two, 0.12 s apart), nose wheel at 1.6 s, runway rumble under
    rng = np.random.default_rng(5528)
    n, t = tarr(7.0)
    x = np.zeros(n)
    for at, a, f0 in ((0.30, 1.0, 1250), (0.42, 0.85, 1150), (1.60, 0.45, 1500)):
        m, tm = tarr(0.45)
        fch = f0 * (1 - 0.35 * tm / 0.45)
        ch = np.sin(2 * np.pi * np.cumsum(fch) / SR + 2.5 * sos(rng.standard_normal(m), "lowpass", 300, 2))
        ch = (0.5 * ch + sos(rng.standard_normal(m), "bandpass", [700, 3500], 2) * 0.8) * np.minimum(1, tm / 0.004) * np.exp(-tm / 0.11)
        thud = np.sin(2 * np.pi * 55 * tm) * np.exp(-tm / 0.08) * 1.2
        place(x, a * (ch + thud), at)
    rr = sos(rng.standard_normal(n), "lowpass", 220, 2) * 3.0 + sos(rng.standard_normal(n), "bandpass", [200, 1400], 1) * 0.35
    renv = np.clip((t - 0.3) / 0.25, 0, 1) * np.exp(-np.maximum(0, t - 1.2) / 2.6)
    x += rr * renv * 0.5 * (0.8 + 0.2 * np.sin(2 * np.pi * 11 * t))
    write("tyres_touch_01", fade(m5.stereo(x, 0.3, 6), 0.0, 1.0), "cabin",
          "touchdown: two main-wheel chirps at 0.30 s, the nose wheel at 1.6 s, runway rumble dying over 6 s [sync=0.30]", 5528, mode="oneshot")
    # reverse thrust: a roar that swells for 1.2 s, holds 3 s, and dies to nothing
    rng = np.random.default_rng(5529)
    n, t = tarr(9.0)
    env = np.interp(t, [0, 1.2, 4.2, 8.0, 9.0], [0, 1.0, 0.9, 0.06, 0])
    roar = sos(rng.standard_normal(n), "bandpass", [70, 1800], 1) + 2.0 * sos(rng.standard_normal(n), "lowpass", 160, 2)
    roar *= 0.85 + 0.15 * m1.ctrl(n, 6.0, rng)
    whine = 0.03 * np.sin(2 * np.pi * np.cumsum(1900 + 900 * env) / SR)
    x = (roar / np.std(roar) * 0.3 + whine) * env
    write("reverse_thrust_01", fade(m5.stereo(x, 0.4, 7), 0.0, 0.8), "cabin",
          "reverse thrust: a jet roar that swells in 1.2 s, holds, and dies away by 8 s; then quiet [sync=0.0]", 5529, mode="oneshot")


# ----------------------------------------------------------------------------- hangar and stores (the night shift)
def strip_light(rng, n, level=1.0):
    """A fluorescent strip light on 50 Hz mains: the ballast hums at 100 Hz with odd-ish harmonics, the tube fizzes
    faintly in 100 Hz bursts. No flicker clicks (that would read as a fault)."""
    t = np.arange(n) / SR
    hum = sum(a * np.sin(2 * np.pi * 100 * k * t + ph) for k, a, ph in ((1, 0.6, 0), (2, 0.55, 1.1), (3, 0.5, 2.0), (4, 0.3, 0.4), (5, 0.28, 2.7), (6, 0.14, 0.9), (7, 0.16, 1.9), (9, 0.1, 0.2), (11, 0.07, 2.2), (13, 0.05, 1.3)))
    hum = hum * (1 + 0.02 * m1.ctrl(n, 0.2, rng, -1, 1)) + 0.1 * np.sin(2 * np.pi * 50 * t)      # harmonics up to 1.3 kHz: it must read on a phone
    fizz = sos(rng.standard_normal(n), "bandpass", [2500, 9000], 2) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 50 * t))) ** 3
    return level * (0.2 * hum + 0.06 * fizz)


def fam_hangar():
    rng = np.random.default_rng(5530)
    write("strip_light_01", loop_bed(lambda n: np.stack([strip_light(rng, n), strip_light(rng, n) * 0.92], 1), 40), "hangar",
          "a fluorescent strip light: 100 Hz ballast hum, faint tube fizz; 40 s loop", 5530, loop=True)
    rng = np.random.default_rng(5531)

    def store(n):
        air = sos(rng.standard_normal((n, 2)), "lowpass", 500, 2) * 0.55 * (0.9 + 0.1 * m1.ctrl(n, 0.1, rng))[:, None]
        hi = sos(rng.standard_normal((n, 2)), "bandpass", [800, 5000], 1) * 0.012
        sl = strip_light(rng, n, 0.55)
        return air + hi + np.stack([sl, sl * 0.9], 1)
    write("roomtone_store_01", loop_bed(store, 40), "hangar",
          "the stores: a small hard room, close air, the strip light overhead; nothing else; 40 s loop", 5531, loop=True)
    rng = np.random.default_rng(5532)

    def hangar(n):
        air = sos(rng.standard_normal((n, 2)), "lowpass", 180, 2) * (0.8 + 0.2 * m1.ctrl(n, 0.08, rng))[:, None]
        mid = sos(rng.standard_normal((n, 2)), "bandpass", [200, 1600], 1) * 0.05 * (0.6 + 0.4 * m1.ctrl(n, 0.15, rng))[:, None]
        sl = strip_light(rng, n, 0.12)                               # many lights, far overhead
        ev = np.zeros(n)                                             # a far metal tick now and then, lost in the space
        k = 3.0
        while k < n / SR - 3:
            place(ev, rng.uniform(0.15, 0.4) * steel(rng, 0.6, rng.uniform(500, 1800), tau=0.12, tick=0.1), k)
            k += rng.uniform(9, 17)
        wet = m1.convolve_st(ev, m1.reverb_ir(3.2, rng, hf_decay=2.2, predelay=0.06))[:n] * 0.5
        return air + mid + np.stack([sl, sl], 1) + wet * 0.2
    write("roomtone_hangar_01", loop_bed(hangar, 60), "hangar",
          "the hangar at night: a very large still space, far lights, a far metal tick now and then; no rain, no wind; 60 s loop", 5532, loop=True)
    # tools on metal: three one-shots, heard across the hangar
    for v, seed, f0, hits in ((1, 5533, 820, ((0.0, 1.0), (0.11, 0.45), (0.19, 0.25))),          # a spanner set down on a steel bench
                              (2, 5534, 2300, ((0.0, 0.8), (0.05, 0.5))),                          # a socket dropped in a tray
                              (3, 5535, 1400, ((0.0, 0.6), (0.3, 1.0), (0.37, 0.4)))):             # a tool picked up, knocked, put back
        rng = np.random.default_rng(seed)
        n, t = tarr(1.0)
        x = np.zeros(n)
        for at, a in hits:
            place(x, a * steel(rng, 0.6, f0 * rng.uniform(0.9, 1.15), tau=0.11, tick=0.5), at)
            place(x, a * 0.7 * np.sin(2 * np.pi * 180 * np.arange(secs(0.15)) / SR) * np.exp(-np.arange(secs(0.15)) / SR / 0.03), at)
        write(f"tool_metal_{v:02d}", room(x, rng, 1.8, 0.35, 2.0), "hangar", "a tool on metal in the hangar, with the space around it [sync=0.0]", seed, mode="oneshot")
    # four bolts rattling in a nearly empty drawer
    rng = np.random.default_rng(5536)
    n, t = tarr(1.8)
    x = np.zeros(n)
    sl = sos(rng.standard_normal(n), "bandpass", [180, 900], 2) * np.exp(-((t - 0.3) / 0.22) ** 2)          # the drawer runs out
    for at in (0.42, 0.47, 0.55, 0.60, 0.74, 0.83, 1.02, 1.15):
        place(x, rng.uniform(0.4, 1.0) * np.exp(-(at - 0.42) / 0.5) * steel(rng, 0.2, rng.uniform(3200, 5200), tau=0.02, tick=0.7), at)
        place(x, 0.5 * np.exp(-(at - 0.42) / 0.5) * steel(rng, 0.2, rng.uniform(600, 900), tau=0.03, tick=0.0), at)   # the tin drawer answers
    write("bolt_drawer_01", room(x + 0.5 * sl, rng, 0.35, 0.15), "hangar",
          "a drawer pulled out; four small bolts roll and rattle in it; it should hold fifty [sync=0.42]", 5536, mode="oneshot")
    # the parts carousel turning, then a drawer sliding out
    rng = np.random.default_rng(5537)
    n, t = tarr(3.4)
    turn = sos(rng.standard_normal(n), "bandpass", [120, 700], 2) * np.interp(t, [0, 0.3, 1.6, 2.0, 3.4], [0, 1, 0.8, 0, 0])
    turn *= 0.7 + 0.3 * np.sin(2 * np.pi * 3.1 * t)
    turn += stick_slip(rng, 3.4, 9, 5, [520, 1300], [0.03, 0.015], [0.6, 0.3]) * (t < 2.0) * 0.6
    slide = sos(rng.standard_normal(n), "bandpass", [250, 2200], 2) * np.exp(-((t - 2.55) / 0.22) ** 2) * 0.9
    x = turn + slide
    place(x, 0.6 * steel(rng, 0.2, 700, tau=0.04), 2.02)                                                # it stops on its detent
    place(x, 0.7 * steel(rng, 0.2, 950, tau=0.03), 2.92)                                                # the drawer reaches its stop
    write("carousel_drawer_01", room(x, rng, 0.4, 0.18), "hangar", "a parts carousel turns and stops at 2.0 s; a drawer slides out [sync=0.0]", 5537, mode="oneshot")
    # two bolts rolled between finger and thumb: the faintest steel on steel
    rng = np.random.default_rng(5538)
    n, t = tarr(2.2)
    x = np.zeros(n)
    for at in np.cumsum(rng.uniform(0.09, 0.3, 11)):
        if at < 2.0:
            place(x, rng.uniform(0.3, 1.0) * steel(rng, 0.12, rng.uniform(5200, 7600), tau=0.008, tick=0.4), at)
    x += sos(rng.standard_normal(n), "bandpass", [3000, 9000], 2) * 0.03 * (0.5 + 0.5 * m1.ctrl(n, 4, rng))
    write("bolt_fingers_01", fade(np.stack([x, x], 1), 0.05, 0.2), "hangar",
          "two bolts rolled together between finger and thumb: faint steel on steel, 2 s [sync=0.0]", 5538, mode="oneshot")
    # the speedbrace: a crank handle driving a bit, four turns, each a soft scrape with the bit shifting in the recess
    rng = np.random.default_rng(5539)
    n, t = tarr(3.2)
    x = np.zeros(n)
    for i in range(4):
        m, tm = tarr(0.55)
        sc = sos(rng.standard_normal(m), "bandpass", [900, 4200], 2) * np.sin(np.pi * tm / 0.55) ** 1.5
        sc *= 0.6 + 0.4 * np.sin(2 * np.pi * 24 * tm)
        place(x, sc * 0.5, 0.1 + i * 0.72)
        place(x, 0.35 * steel(rng, 0.1, rng.uniform(2600, 3400), tau=0.01), 0.1 + i * 0.72 + 0.5)
    write("speedbrace_01", room(x, rng, 0.5, 0.15), "hangar", "the speedbrace: four turns of the crank, the bit working in the bolt head [sync=0.1]", 5539, mode="oneshot")
    # a bolt running down in its nut: threads, rising a little as it seats (the click follows in the mix)
    rng = np.random.default_rng(5540)
    x = stick_slip(rng, 1.3, 60, 22, [1900, 4300, 6800], [0.006, 0.004, 0.003], [1.0, 0.6, 0.3])
    x += sos(rng.standard_normal(len(x)), "bandpass", [1500, 6000], 2) * 0.08 * np.linspace(1, 0.4, len(x))
    write("bolt_turn_01", fade(np.stack([x, x], 1), 0.02, 0.05), "hangar",
          "a bolt running down in its nut, slowing as it seats, 1.3 s; click (d) lands just after [sync=1.3 = end]", 5540, mode="oneshot")
    # the thread riding over: the same run-down, then the crests jump (three quick slips, each lower)
    rng = np.random.default_rng(5541)
    a = stick_slip(rng, 0.9, 60, 26, [1900, 4300, 6800], [0.006, 0.004, 0.003], [1.0, 0.6, 0.3])
    n, t = tarr(1.5)
    x = np.zeros(n)
    place(x, a, 0.0)
    for at, f0, am in ((0.93, 1500, 1.0), (1.05, 1320, 0.8), (1.15, 1180, 0.6)):
        m, tm = tarr(0.09)
        sl = sos(rng.standard_normal(m), "bandpass", [f0 * 0.7, f0 * 2.6], 2) * np.exp(-tm / 0.02)
        place(x, am * (0.9 * sl + 0.7 * steel(rng, 0.09, f0, tau=0.012, tick=0.3)), at)
    write("thread_ride_01", fade(np.stack([x, x], 1), 0.02, 0.08), "hangar",
          "the thread riding over: the bolt runs down, then slips three times, each lower (0.93, 1.05, 1.15 s); click (e) follows [sync=0.93]",
          5541, mode="oneshot")
    # one bolt set down on cloth
    rng = np.random.default_rng(5542)
    n, t = tarr(0.5)
    x = sos(rng.standard_normal(n), "lowpass", 900, 2) * np.exp(-t / 0.02) * np.minimum(1, t / 0.002)
    x += 0.12 * steel(rng, 0.5, 3900, tau=0.006, tick=0.1) + 0.6 * np.sin(2 * np.pi * 140 * t) * np.exp(-t / 0.03)
    write("bolt_cloth_01", np.stack([x, x], 1), "hangar", "one bolt set down on a cloth: a soft, damped tap [sync=0.0]", 5542, mode="oneshot")
    # paper slide (each bolt head arriving in the on-screen build)
    for v, seed, d in ((1, 5543, 0.42), (2, 5544, 0.5)):
        rng = np.random.default_rng(seed)
        n, t = tarr(d + 0.1)
        g = np.abs(sos(rng.standard_normal(n), "lowpass", 90, 2))
        s = sos(rng.standard_normal(n), "bandpass", [1400, 7500], 2) * np.interp(t, [0, 0.04, d * 0.6, d, d + 0.1], [0, 1, 0.6, 0.15, 0]) * (0.4 + 0.6 * g / g.max())
        s += sos(rng.standard_normal(n), "bandpass", [300, 1100], 2) * np.exp(-((t - d) / 0.02) ** 2) * 0.5       # it stops
        write(f"paper_slide_{v:02d}", np.stack([s, s], 1), "hangar", "a card sliding in over paper and stopping [sync=0.0]", seed, mode="oneshot")
    # the van: a small diesel van across the airfield at night, heard from inside (start, drive, stop)
    rng = np.random.default_rng(5545)
    n, t = tarr(12.0)
    rpm = np.interp(t, [0, 0.6, 1.2, 3.5, 4.0, 7.5, 9.5, 10.8, 12], [0, 900, 850, 2100, 1500, 2000, 1100, 850, 0])
    ph = 2 * np.pi * np.cumsum(rpm / 60 * 2) / SR                                                     # four-cylinder firing = 2 x rev
    eng = sum(a * np.sin(k * ph + p) for k, a, p in ((0.5, 0.35, 0.3), (1, 1.0, 0), (2, 0.5, 1.0), (3, 0.28, 2.0), (4, 0.15, 0.7)))
    knock = sos(rng.standard_normal(n), "bandpass", [700, 2600], 2) * (0.5 + 0.5 * np.sign(np.sin(ph))) * 0.8   # diesel clatter on each firing
    eng = sos(eng + knock, "lowpass", 1400, 2) * (rpm > 0)
    tyre = sos(rng.standard_normal(n), "bandpass", [150, 1100], 1) * np.interp(t, [0, 1.3, 3.5, 9.5, 10.8, 12], [0, 0, 1, 0.8, 0, 0]) * 0.5
    env = np.interp(t, [0, 0.5, 10.8, 11.5, 12], [0, 1, 1, 0.5, 0])
    x = (eng / (np.std(eng) + 1e-9) * 0.25 + tyre) * env
    write("van_drive_01", fade(m5.stereo(x, 0.25, 8), 0.05, 0.4), "hangar",
          "a small diesel van: pulls away at 1.2 s, crosses the airfield, slows and stops at 10.8 s; heard from inside (synthetic sketch) [sync=1.2]",
          5545, mode="oneshot")
    # a distant hangar door: a long low roll on its track and a far clank, in a huge space
    rng = np.random.default_rng(5546)
    n, t = tarr(5.0)
    roll = sos(rng.standard_normal(n), "lowpass", 200, 2) * np.interp(t, [0, 0.6, 3.0, 3.6, 5.0], [0, 1, 0.9, 0, 0]) * (0.7 + 0.3 * np.sin(2 * np.pi * 2.3 * t))
    x = roll * 2.0
    place(x, 0.5 * steel(rng, 0.9, 210, tau=0.25, tick=0.1), 3.55)
    wet = m1.convolve_st(x, m1.reverb_ir(3.5, rng, hf_decay=2.5, predelay=0.08))
    write("hangar_door_01", fade(sos(wet, "lowpass", 1800, 2), 0.3, 1.5), "hangar",
          "a hangar door rolling shut far away, the clank at 3.55 s, all of it in the room's echo [sync=0.0]", 5546, mode="oneshot")


# ----------------------------------------------------------------------------- radio (no voice in any of these)
def fam_radio():
    rng = np.random.default_rng(5550)
    L = 30
    n = secs(L + 3)
    ch = []
    for c in range(2):
        base = m1.radio_band(rng.standard_normal(n), rng, 1.6) * (0.6 + 0.4 * m1.ctrl(n, 2.0, rng, -1, 1))
        imp = np.zeros(n)
        k = rng.poisson(3 * (L + 3))
        imp[rng.integers(0, n, k)] = rng.exponential(1.0, k) * rng.choice([-1, 1], k)
        ch.append(base + sos(imp, "bandpass", [600, 5000], 2) * 0.7)
    x = np.stack(ch, 1)
    x[:, 1] = 0.7 * x[:, 1] + 0.3 * x[:, 0]
    write("radio_static_bed_01", m1.loop_xfade(x, secs(L), secs(3)), "radio",
          "VHF static bed under every radio card: band-limited hiss, slow flutter, a light crackle; 30 s loop", 5550, loop=True)
    for v in (1, 2, 3):
        rng = np.random.default_rng(5550 + v)
        d = rng.uniform(0.16, 0.26)
        n, t = tarr(d + 0.2)
        env = np.minimum(1, t / 0.005) * (0.25 + 0.75 * np.exp(-np.maximum(0, t - 0.02) / (d * 0.35))) * np.clip((d + 0.2 - t) / 0.05, 0, 1)
        x = m1.radio_band(rng.standard_normal(n) * env, rng, 3.0) * env
        ck = np.zeros(n)
        ck[secs(0.002)] = 1.0
        x = x + sos(ck, "bandpass", [900, 4500], 2) * 6
        write(f"radio_squelch_open_{v:02d}", fade(np.stack([x, x], 1), 0, 0.03), "radio",
              "a transmission opens: key click and a short burst of static [sync=0.0]", 5550 + v, mode="oneshot")
    for v in (1, 2, 3):
        rng = np.random.default_rng(5553 + v)
        d = rng.uniform(0.2, 0.34)
        n, t = tarr(d + 0.05)
        x = m1.radio_band(rng.standard_normal(n), rng, 4.0) * np.minimum(1, t / 0.003) * np.exp(-t / (d * 0.45))
        write(f"radio_squelch_close_{v:02d}", fade(np.stack([x, x], 1), 0, 0.02), "radio",
              "a transmission closes: the squelch tail [sync=0.0]", 5553 + v, mode="oneshot")
    rng = np.random.default_rng(5557)
    L = 9.0
    n, t = tarr(L)
    imp = np.zeros(n)
    k = 0.2
    while k < L - 0.5:
        bl = rng.uniform(0.15, 1.0)
        m = rng.poisson(rng.uniform(40, 150) * bl)
        imp[secs(k) + rng.integers(0, secs(bl), m)] += rng.exponential(1.0, m) * rng.choice([-1, 1], m)
        k += bl + rng.exponential(0.7)
    crack = sos(imp, "bandpass", [500, 6000], 2)
    benv = np.convolve(np.abs(imp) > 0, np.ones(secs(0.08)) / secs(0.08), "same")
    x = crack + m1.radio_band(rng.standard_normal(n), rng, 2.0) * np.clip(benv * 4, 0, 1) * 0.25
    write("radio_crackle_01", fade(np.stack([x, x], 1), 0.01, 0.1), "radio",
          "radio crackle in bursts, 9 s (the talk-down) [sync=0.0]", 5557, mode="oneshot")
    # radar room: one soft low tone per sweep (4 s), a quiet equipment air under it. No chatter: see SOUND_PLAN.md
    rng = np.random.default_rng(5558)

    def air(n):
        a = sos(rng.standard_normal((n, 2)), "lowpass", 400, 2) * 0.5
        return a + sos(rng.standard_normal((n, 2)), "bandpass", [900, 3500], 1) * 0.02
    x = loop_bed(air, 16, xf=2.0)
    n, t = tarr(16)
    tm = np.mod(t, 4.0)                                             # 660 Hz and 150 Hz both close their cycles at 16 s
    ping = (np.sin(2 * np.pi * 660 * t) + 0.3 * np.sin(2 * np.pi * 1320 * t)) * np.minimum(1, tm / 0.01) * np.exp(-tm / 0.5) * 0.08
    fan = 0.03 * np.sin(2 * np.pi * 150 * t)
    x = x + np.stack([fan + ping, fan + ping * 0.8], 1)
    write("radar_room_01", x, "radio",
          "the radar room: quiet equipment air and one soft tone per sweep, every 4 s; 16 s loop (cut on a sweep)", 5558, loop=True)


# ----------------------------------------------------------------------------- stings
def fam_stings():
    # THE REWIND: the cockpit wind wound back. Built from the wind bed only: no click (the six clicks are fixed), no
    # tape tone. The bed is reversed and its speed climbs (0.6x -> 3.2x), with reel flutter; it lands on a soft stop.
    rng = np.random.default_rng(5560)
    src = cockpit_wind(5510, 12, dict(base=0.95, drift=0.10, rate=10.0, amp=(0.15, 0.45), body=(300, 760), whistle=0.55, hiss=1.15,
                                      rumble=1.5, flutter=0.75), 0.9, 0.55, 1500)[::-1]
    dur = 3.0
    n, t = tarr(dur)
    k = t / dur
    rate = 0.6 + 2.6 * k ** 1.6
    pos = np.cumsum(rate) * (1 + 0.03 * np.sin(2 * np.pi * 7.5 * t))
    pos = np.clip(pos, 0, len(src) - 2)
    i = pos.astype(int)
    fr = (pos - i)[:, None]
    y = src[i] * (1 - fr) + src[i + 1] * fr
    y *= (0.75 + 0.25 * np.sign(np.sin(2 * np.pi * (5 + 26 * k) * t)))[:, None]                     # the reels' chop
    y *= np.interp(t, [0, 0.08, dur - 0.16, dur - 0.04, dur], [0, 0.7, 1.0, 0.3, 0])[:, None]
    stop = sos(rng.standard_normal(n), "lowpass", 700, 2) * np.exp(-np.clip(t - (dur - 0.1), 0, None) / 0.03) * (t >= dur - 0.1)
    y = y / np.max(np.abs(y)) + 0.6 * np.stack([stop, stop], 1) / (np.max(np.abs(stop)) + 1e-9)
    write("rewind_05", y, "stings",
          f"THE REWIND: the cockpit wind wound back, speeding up over 3 s, a soft stop at {dur - 0.1:.2f} s; no click, no tape tone [sync={dur - 0.1:.2f}]",
          5560, mode="oneshot")
    rng = np.random.default_rng(5561)
    x = m1.impact(rng, 62, 36.7, 1.1, True, 3.0)
    n, t = len(x), np.arange(len(x)) / SR                           # D2 and D3 above the sub, so the pulse exists on small speakers
    up = (0.30 * np.sin(2 * np.pi * 73.42 * t) + 0.14 * np.sin(2 * np.pi * 146.83 * t + 0.6)) * np.minimum(1, t / 0.03) * np.exp(-t / 0.7)
    x = x / np.max(np.abs(x)) + np.stack([up, up], 1)
    write("pulse_low_01", fade(x, 0, 0.5), "stings",
          "one low pulse (D), soft, no transient: one per range call (seven, five, four) [sync=0.0]", 5561, mode="oneshot")


# ----------------------------------------------------------------------------- reuse (episode 04, procedural, on disk)
REUSE = (("air_floor_04", "air", "yes", 4403, "faint low air floor so a quiet is never dead (episode 04 file, procedural); 60 s loop"),
         ("sub_hit_soft_01", "stings", "no", 4472, "soft low boom, no transient (episode 04 file, procedural): under the title card [sync=0.0]"))


def fam_reuse():
    GEN.mkdir(parents=True, exist_ok=True)
    for name, family, loop, seed, desc in REUSE:
        src = EP04_GEN / f"{name}.flac"
        if not src.exists():
            print(f"  (missing {src}: run episode 04's make_sfx.py air stings)")
            continue
        dst = GEN / f"ep04_{name}.flac"
        shutil.copyfile(src, dst)
        y, _ = sf.read(str(dst), dtype="float32", always_2d=True)
        L = m1.lufs(y)
        pk = 20 * np.log10(np.max(np.abs(y)) + 1e-12)
        MANIFEST.append(dict(file=f"gen/{dst.name}", family=family, seconds=f"{len(y) / SR:.2f}", lufs_i=f"{L:.1f}",
                             peak_dbfs=f"{pk:.1f}", loop=loop, seed=seed, description=desc))
        print(f"  {dst.name:32s} {len(y) / SR:6.1f}s {L:6.1f} LUFS peak {pk:5.1f}  (copy)")


FAMILIES = {"motif": fam_motif, "wind": fam_wind, "cabin": fam_cabin, "hangar": fam_hangar, "radio": fam_radio,
            "stings": fam_stings, "reuse": fam_reuse}


def main(argv):
    want = [a for a in argv if not a.startswith("-")] or list(FAMILIES)
    for name in want:
        print(f"[{name}]")
        FAMILIES[name]()
    rows = {r["file"]: r for r in (csv.DictReader(open(MANIFEST_CSV, encoding="utf-8")) if MANIFEST_CSV.exists() else [])}
    rows.update({r["file"]: r for r in MANIFEST})
    rows = [r for k, r in sorted(rows.items()) if (GEN / Path(k).name).exists()]
    if rows:
        with open(MANIFEST_CSV, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
    tot = sum(p.stat().st_size for p in GEN.glob("*.flac"))
    print(f"library: {len(list(GEN.glob('*.flac')))} files, {tot / 1e6:.1f} MB in {GEN}")


if __name__ == "__main__":
    main(sys.argv[1:])
