"""Episode 04 SFX: every sound the cue sheet needs that is not a finished recording, generated in code (seeded, owned by
the channel), plus loop-ready copies of the free-licence recordings in ../footage/sfx (Mixkit Free License, and the
xeno-canto XC1198671 hoatzin, CC0).  -> BULK/sfx_gen/*.flac + sfx_manifest.csv (here)

    $PY make_sfx.py                   # every family (~3-5 min on the laptop)
    $PY make_sfx.py water engines     # only these families

Reuses episode 01's generator helpers (episodes/01-everest-1996/sound/make_sfx.py: wind model, impact, reverb IR,
loop cross-fade, loudness) and episode 02's (modes, pan, the formant babble idea, the tape rewind), imported, not copied.

Families
  air      storm air at altitude (cold open), the fall's rising rush, air floor, canopy air, Lima room tone
  storm    far/close thunder, lightning on the wing, turbulence buffets, the Electra cabin drone, parcels falling,
           the break-up (metal shriek, the bang, decompression roar)
  forest   frog chorus, rain on a palm roof, fire crackle, wingbeats (king vultures), thicket brush, steps (leaf litter,
           wet sand, mud, planks), sandal taps
  water    THE WATER MOTIF: trickle -> creek -> wide river; fast river; drips on metal
  objects  seat-frame creak, seat-belt buckle, fuel can, fuel cap
  engines  search planes passing over the canopy (Doppler), the faint last plane, the small mission plane (far, start,
           low pass), the outboard motor (two pulls, catches, carries her away)
  people   voices in the rain (unintelligible synthetic formant babble, never words)
  stings   title sting on C, the glint, a soft sub hit, the tension drone, the Rewind (tape wind-back + the river reversed)
  ext      loop-ready copies of the Mixkit beds (rain, night insects, day birds, river life) and three hoatzin calls cut
           from XC1198671 (the calls sit at 86-94 s of that file; the rest is quiet background)

Beds/loops are -23 LUFS integrated, one-shots -1 dBFS peak (as episodes 01 and 02). Sync points are in the manifest as
"sync=<s>". 48 kHz stereo FLAC 16-bit.
"""
import csv
import importlib.util
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy import signal

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from narr04 import BULK, EP  # noqa: E402

EP01 = HERE.parents[1] / "01-everest-1996" / "sound"
EP02 = HERE.parents[1] / "02-manaslu-2022" / "sound"
GEN = BULK / "sfx_gen"
EXT = EP / "footage" / "sfx"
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


def env_ad(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)


def burst(rng, dur, lo, hi, a=0.002, d=0.03, order=2):
    n = secs(dur)
    return sos(rng.standard_normal(n), "bandpass", [lo, hi], order) * env_ad(n, a, d)


def room(x, rng, rt=0.6, wet=0.25, hf=2.5):
    ir = m1.reverb_ir(rt, rng, hf_decay=hf)
    st = np.stack([x, x], 1) if x.ndim == 1 else x
    return st + wet * m1.convolve_st(st.mean(1), ir)[: len(st)]


def loop_bed(make, seconds, xf=4.0):
    """make(n_samples) -> mono/stereo signal; returns a seamless loop of `seconds`."""
    x = make(secs(seconds + xf))
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    return m1.loop_xfade(x, secs(seconds), secs(xf))


def real_rec(fname, a=None, b=None, hp=None, lp=None):
    """creator 8 Dec (3): real CC0 field recordings in place of synthesis where it matters. Returns stereo (a mono source is
    widened with a 15 ms decorrelation), trimmed to [a, b] s and filtered; None if the file is not in footage/sfx."""
    p = EXT / fname
    if not p.exists():
        print(f"  (missing {p}: synth used)")
        return None
    x = read48(p)
    if x.ndim == 1 or x.shape[1] == 1:
        x = x.reshape(-1)
        x = np.stack([x, np.roll(x, secs(0.015))], 1)
    x = x[secs(a or 0.0): secs(b) if b else None]
    if hp:
        x = m1.sos_filter(x, "highpass", hp, 2)
    if lp:
        x = m1.sos_filter(x, "lowpass", lp, 2)
    return x


def real_loop(fname, a, b, keep, xf=5.0, **kw):
    x = real_rec(fname, a, b, **kw)
    return None if x is None else m1.loop_xfade(x, secs(keep), secs(xf))


def doppler_engine(rng, L, tc, h, v, tone_fn, bright=1.0, far_lp=900, near_lp=6000):
    """A source passing overhead: closest at tc s, height h m, speed v m/s. tone_fn(phase_rate_scale) builds the dry engine
    from a per-sample Doppler factor. Distance sets level (1/r) and a darker tone (air absorption + canopy)."""
    n = secs(L)
    t = np.arange(n) / SR
    x = v * (t - tc)
    r = np.sqrt(x ** 2 + h ** 2)
    vr = v * x / r                                        # radial speed (positive = receding)
    dop = 343.0 / (343.0 + vr)
    delay = r / 343.0
    dry = tone_fn(dop, n)
    dry = np.interp(t - (delay - delay.min()), t, dry, left=0.0)
    near = (h / r)
    lo = sos(dry, "lowpass", far_lp, 2)
    hi = sos(dry, "lowpass", near_lp, 2)
    w = np.clip(near ** 1.5 * bright, 0, 1)
    y = (lo * (1 - w) + hi * w) * near
    side = np.tanh(x / (h * 1.5))                          # crosses the image overhead
    return np.stack([y * np.sqrt(0.5 * (1 - 0.6 * side)), y * np.sqrt(0.5 * (1 + 0.6 * side))], 1)


def prop_tone(f_blade, engines=2, detune=0.004, harm=(1, 0.6, 0.4, 0.25, 0.15, 0.1), rough=0.35, seed=0):
    rng = np.random.default_rng(seed)

    def fn(dop, n):
        out = np.zeros(n)
        for e in range(engines):
            f = f_blade * (1 + rng.normal(0, detune)) * dop * (1 + 0.004 * m1.ctrl(n, 0.3, rng, -1, 1))
            ph = 2 * np.pi * np.cumsum(f) / SR + rng.uniform(0, 6)
            for k, a in enumerate(harm, 1):
                out += a * np.sin(k * ph + rng.uniform(0, 6))
        nz = sos(rng.standard_normal(n), "bandpass", [120, 2500], 2) * rough * (1 + 0.5 * np.sin(np.cumsum(f_blade * dop) * 2 * np.pi / SR))
        return out / engines + nz
    return fn


# ----------------------------------------------------------------------------- air
def fam_air():
    storm = dict(base=0.72, drift=0.14, rate=8.0, amp=(0.25, 0.70), body=(230, 620), whistle=0.85, hiss=0.85, rumble=1.45, flutter=0.55)
    rng = np.random.default_rng(4401)
    x = m1.wind(60, rng, storm)
    roar = loop_bed(lambda n: sos(rng.standard_normal(n), "lowpass", 90, 4) * (0.6 + 0.4 * m1.ctrl(n, 0.4, rng)), 60)
    write("storm_air_01", x + 0.6 * roar / (np.std(roar) + 1e-9) * np.std(x), "air",
          "cold open: high-altitude storm air, cloud tearing past, deep cloud roar; seamless 60 s loop", 4401, loop=True)
    rng = np.random.default_rng(4402)
    ramp = lambda nfr, fr, I: 0.45 + 1.0 * np.clip(np.arange(nfr) / nfr, 0, 1) ** 1.2 + 0.25 * (I - I.mean())
    x = m1.wind(22, rng, dict(storm, flutter=0.8, whistle=1.0), intensity_override=ramp, loop=False)
    n = len(x)
    t = np.arange(n) / SR
    buff = sos(rng.standard_normal(n), "lowpass", 160, 2) * (0.6 + 0.4 * np.sin(2 * np.pi * (3 + 4 * t / 22) * t)) * (t / 22)
    write("fall_rush_01", fade(x + 0.8 * np.stack([buff] * 2, 1) * np.std(x) / (np.std(buff) + 1e-9), 0.3, 0.05), "air",
          "the fall: air rushing past, rising and roughening over 22 s (low buffeting grows)", 4402)
    rng = np.random.default_rng(4403)
    write("air_floor_04", m1.wind(60, rng, m1.WIND_PRESETS["silence"]), "air", "faint low air floor, seamless 60 s loop", 4403, loop=True)
    rng = np.random.default_rng(4404)
    x = m1.wind(45, rng, dict(m1.WIND_PRESETS["calm"], whistle=0.05, hiss=0.35))
    write("air_canopy_01", sos(x, "highpass", 180, 2), "air", "high thin air over a canopy (the reveal's aftermath), 45 s loop", 4404, loop=True)
    rng = np.random.default_rng(4405)

    def lima(n):
        t = np.arange(n) / SR
        hum = 0.02 * (np.sin(2 * np.pi * 60 * t) + 0.4 * np.sin(2 * np.pi * 120 * t))
        pink = sos(rng.standard_normal(n), "lowpass", 700, 2) * 0.25
        traffic = sos(rng.standard_normal(n), "bandpass", [80, 900], 2) * (0.3 + 0.7 * m1.ctrl(n, 0.12, rng)) * 0.6
        return np.stack([hum + pink + traffic, hum + pink * 0.95 + np.roll(traffic, 900)], 1)
    write("roomtone_lima_01", loop_bed(lima, 40), "air", "Lima 1971: a quiet room, far traffic swells, faint mains hum; 40 s loop", 4405, loop=True)


# ----------------------------------------------------------------------------- storm
def thunder(rng, L, crack=False, lp=500):
    n = secs(L)
    t = np.arange(n) / SR
    x = np.zeros(n)
    k = int(rng.integers(25, 45))
    for _ in range(k):
        at = rng.gamma(2.0, L / 9)
        if at > L - 0.5:
            continue
        d = rng.uniform(0.15, 0.9)
        b = sos(rng.standard_normal(secs(d)), "lowpass", rng.uniform(lp * 0.4, lp), 2) * np.sin(np.linspace(0, np.pi, secs(d))) ** 2
        i = secs(at)
        x[i:i + len(b)] += b[: n - i] * rng.uniform(0.3, 1.0)
    x += sos(rng.standard_normal(n), "lowpass", 70, 4) * 2.0 * np.clip(t / 0.6, 0, 1) * np.exp(-t / (L / 3))
    if crack:
        c = np.zeros(n)
        m = secs(0.09)
        imp = np.zeros(m)
        kk = rng.poisson(60)
        imp[rng.integers(0, m, kk)] = rng.exponential(1, kk) * rng.choice([-1, 1], kk)
        c[secs(0.05):secs(0.05) + m] = sos(imp, "highpass", 300, 2) * 6
        c += sos(rng.standard_normal(n), "highpass", 1200, 2) * env_ad(n, 0.002, 0.05) * 0.8 * (t >= 0.05)
        x = x * np.clip((t - 0.05) / 0.2, 0, 1) + c
    st = room(x, rng, 2.5, 0.5, 2.0)
    return fade(st, 0.0, 1.0)


def fam_storm():
    for v, (L, lp) in enumerate(((7.0, 500), (9.0, 380)), 1):
        rng = np.random.default_rng(4410 + v)
        write(f"thunder_far_{v:02d}", thunder(rng, L, False, lp), "storm", f"distant rolling thunder, {L:.0f} s [sync=0.0]", 4410 + v, mode="oneshot")
    rng = np.random.default_rng(4413)
    write("thunder_close_01", thunder(rng, 6.0, True, 900), "storm", "close thunder: a crack at 0.05 s, then the roll [sync=0.05]", 4413, mode="oneshot")
    # creator 8 Dec (2): thunder_close_01's crack is a few sparse clicks (-37 LUFS), lost under wind and the limiter.
    # A real close strike: a dense crackling rip (0.3 s), a white sizzle, a chest boom sweeping down, then the roll.
    for v in (1, 2):
        rng = np.random.default_rng(4420 + v)
        L = 6.0
        n = secs(L)
        t = np.arange(n) / SR
        imp = np.zeros(n)
        k = rng.poisson(4000 * 0.32)
        pos = (rng.gamma(1.3, 0.06, k) * SR).astype(int)
        pos = pos[pos < secs(0.5)]
        imp[pos] = rng.exponential(1, len(pos)) * rng.choice([-1, 1], len(pos))
        rip = sos(sos(imp, "highpass", 400, 2), "lowpass", 7000, 2) * 2.2
        sizzle = sos(rng.standard_normal(n), "highpass", 1000, 2) * env_ad(n, 0.002, 0.14) * 0.9
        f = 75 * np.exp(-t / 0.25) + 32
        boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_ad(n, 0.004, 0.7) * 1.4
        boom += sos(rng.standard_normal(n), "lowpass", 160, 4) * env_ad(n, 0.01, 0.9) * 2.5
        roll = thunder(rng, L, False, 750)[:, 0] * np.clip((t - 0.25) / 0.4, 0, 1) * 1.2
        x = rip + sizzle + boom + roll[:n]
        write(f"thunder_crack_{v:02d}", fade(room(x, rng, 1.8, 0.4, 1.5), 0.0, 1.2), "storm",
              "close lightning strike: dense crackling rip + sizzle + boom, then the roll [sync=0.0]", 4420 + v, mode="oneshot")
    # lightning on the wing: electric tear + flash + fuselage ring
    rng = np.random.default_rng(4414)
    n = secs(3.0)
    t = np.arange(n) / SR
    imp = np.zeros(n)
    k = rng.poisson(900 * 0.05)
    imp[secs(0.03) + rng.integers(0, secs(0.05), k)] = rng.exponential(1, k) * rng.choice([-1, 1], k)
    tear = sos(imp, "highpass", 600, 2) * 5
    flash = sos(rng.standard_normal(n), "highpass", 900, 2) * env_ad(n, 0.001, 0.09) * (t >= 0.03) * 1.2
    thud = np.sin(2 * np.pi * (40 + 60 * np.exp(-t / 0.05)) * t) * env_ad(n, 0.002, 0.25) * (t >= 0.03)
    ring = modes(t, [318, 811, 1530, 2470], [0.6, 0.4, 0.25, 0.15], [0.3, 0.25, 0.15, 0.08], rng) * (t >= 0.03)
    write("lightning_wing_01", room(tear + flash + thud + ring, rng, 1.2, 0.35), "storm",
          "lightning strike seen from the cabin: electric tear, white flash, low thud, the hull rings [sync=0.03]", 4414, mode="oneshot")
    # turbulence: buffets + airframe rattles + creaks, 30 s loop
    rng = np.random.default_rng(4415)
    L = 30.0
    buf = np.zeros((secs(L + 3), 2))
    tt = 0.2
    while tt < L:
        d = rng.uniform(0.25, 0.7)
        m = secs(d + 0.4)
        tm = np.arange(m) / SR
        bump = np.sin(2 * np.pi * rng.uniform(32, 70) * tm) * np.minimum(1, tm / 0.02) * np.exp(-tm / (d / 2)) * rng.uniform(0.5, 1.0)
        bump += sos(rng.standard_normal(m), "lowpass", 250, 2) * np.exp(-tm / (d / 2.5)) * 0.6
        rat = sos(rng.standard_normal(m), "bandpass", [900, 4200], 2) * np.exp(-tm / 0.18) * (np.sin(2 * np.pi * rng.uniform(18, 35) * tm) > 0.3) * 0.35
        place(buf, pan(bump + rat, rng.uniform(-0.4, 0.4)), tt)
        if rng.random() < 0.25:
            cr = modes(tm, rng.uniform([300, 900, 1700], [500, 1200, 2300]), [0.15, 0.1, 0.06], [0.2, 0.12, 0.06], rng)
            place(buf, pan(cr * (np.sin(2 * np.pi * 25 * tm) > 0), rng.uniform(-0.7, 0.7)), tt + rng.uniform(0, 0.3))
        tt += rng.exponential(0.7) + 0.15
    write("turbulence_01", m1.wrap_tail(buf, secs(L)), "storm", "turbulence: hull buffets, airframe rattles, creaks; 30 s loop", 4415, loop=True)
    # Electra cabin drone: four turboprops (blade pass ~68 Hz) beating, airflow, faint cabin rattle
    rng = np.random.default_rng(4416)

    def cabin(n):
        t = np.arange(n) / SR
        out = np.zeros(n)
        for f in (67.8, 68.1, 68.4, 68.9):
            ph = 2 * np.pi * f * t + rng.uniform(0, 6)
            out += np.sin(ph) + 0.55 * np.sin(2 * ph + 1) + 0.3 * np.sin(3 * ph + 2) + 0.12 * np.sin(5 * ph)
        air = sos(rng.standard_normal(n), "lowpass", 650, 2) * 1.8
        hiss = sos(rng.standard_normal(n), "bandpass", [1500, 5000], 2) * 0.12
        rat = sos(rng.standard_normal(n), "bandpass", [1800, 3500], 2) * np.clip(m1.ctrl(n, 2.0, rng, -1, 1), 0, 1) ** 4 * 0.4
        return np.stack([out * 0.25 + air + hiss + rat, out * 0.25 + np.roll(air, 300) + hiss + np.roll(rat, 700)], 1)
    write("cabin_drone_01", loop_bed(cabin, 40), "storm", "1970s turboprop cabin: four props beating (~68 Hz), airflow, rattle; 40 s loop", 4416, loop=True)
    # parcels falling: paper rustle slides + three thuds
    rng = np.random.default_rng(4417)
    n = secs(2.2)
    x = np.zeros(n)
    for at, a in ((0.1, 1.0), (0.42, 0.7), (0.78, 0.85), (1.15, 0.5)):
        th = burst(rng, 0.25, 90, 700, 0.002, 0.04) * 1.4 + np.sin(2 * np.pi * rng.uniform(120, 180) * np.arange(secs(0.25)) / SR) * env_ad(secs(0.25), 0.002, 0.05)
        x[secs(at):secs(at) + len(th)] += th * a
        ru = burst(rng, 0.35, 2000, 6500, 0.02, 0.12) * 0.5
        i = secs(max(0, at - 0.15))
        x[i:i + len(ru)] += ru
    write("parcels_fall_01", room(x, rng, 0.5, 0.2), "storm", "wrapped parcels slide and thud from the racks [sync=0.1]", 4417, mode="oneshot")
    # the break-up: shriek 0-0.25, BANG at 0.25, decompression roar, debris
    rng = np.random.default_rng(4418)
    L = 6.5
    n = secs(L)
    t = np.arange(n) / SR
    pre = t < 0.25
    shriek = np.zeros(n)
    for f0 in (740, 1130, 1670, 2390):
        f = f0 * (1 + 0.25 * np.clip(t / 0.25, 0, 1)) * (1 + 0.01 * np.sin(2 * np.pi * 37 * t))
        shriek += np.sin(2 * np.pi * np.cumsum(f) / SR) * (np.sin(2 * np.pi * 61 * t) > -0.2)
    shriek *= np.clip(t / 0.25, 0, 1) ** 2 * pre * 0.35
    bang = m1.impact(rng, 120, 30, 1.3, False, 3.0)[:, 0]
    bang = np.concatenate([np.zeros(secs(0.25)), bang])[:n]
    if len(bang) < n:
        bang = np.concatenate([bang, np.zeros(n - len(bang))])
    blast = sos(rng.standard_normal(n), "lowpass", 4000, 2) * (t >= 0.25) * np.exp(-np.maximum(0, t - 0.25) / 0.5) * 1.6
    roar = sos(rng.standard_normal(n), "bandpass", [80, 1600], 2) * (t >= 0.25) * np.clip((t - 0.25) / 0.1, 0, 1) * np.exp(-np.maximum(0, t - 0.6) / 2.5) * 1.2
    rip = sos(rng.standard_normal(n), "bandpass", [500, 3500], 2) * (np.sin(2 * np.pi * 45 * t) > 0) * (t >= 0.22) * np.exp(-np.maximum(0, t - 0.22) / 0.35) * 0.9
    deb = np.zeros(n)
    for _ in range(40):
        at = 0.3 + rng.exponential(0.6)
        if at > L - 0.5:
            continue
        m = secs(0.12)
        tm = np.arange(m) / SR
        c = modes(tm, rng.uniform(900, 6000, 3), rng.uniform(0.01, 0.05, 3), rng.uniform(0.2, 0.7, 3), rng)
        deb[secs(at):secs(at) + m] += c * np.exp(-at / 1.5)
    x = shriek + bang * 1.3 + blast + roar + rip + deb * 0.6
    write("breakup_01", fade(room(x, rng, 1.5, 0.3), 0.0, 1.5), "storm",
          "the break-up: metal shriek, the BANG at 0.25 s, decompression blast and roar, tearing, debris [sync=0.25]", 4418, mode="oneshot")


# ----------------------------------------------------------------------------- water (the motif)
def bubbles(rng, n, rate, f_lo, f_hi, tau=(0.004, 0.02), amp=(0.2, 1.0)):
    x = np.zeros(n)
    k = rng.poisson(rate * n / SR)
    for _ in range(k):
        f0 = np.exp(rng.uniform(np.log(f_lo), np.log(f_hi)))
        tc = rng.uniform(*tau)
        m = secs(tc * 6)
        tm = np.arange(m) / SR
        f = f0 * (1 + 2.5 * tm / (tc * 6))                       # pitch rises as the bubble closes
        b = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tm / tc) * rng.uniform(*amp)
        i = int(rng.integers(0, n - m))
        x[i:i + m] += b
    return x


def water(rng, seconds, rate, f_lo, f_hi, noise_band, noise_amp, surge=0.3, bub_amp=1.0):
    def mk(n):
        ch = []
        nz0 = rng.standard_normal(n)
        sw = 1 + surge * m1.ctrl(n, 0.25, rng, -1, 1)
        for c in range(2):
            bub = bubbles(rng, n, rate / 2, f_lo, f_hi) * bub_amp
            nz = sos(0.6 * nz0 + 0.8 * rng.standard_normal(n), "bandpass", noise_band, 2) * noise_amp
            ch.append((bub + nz) * sw)
        return np.stack(ch, 1)
    return loop_bed(mk, seconds)


def fam_water():
    # creator 8 Dec (3): the water motif's first two steps are now real recordings (BigSoundBank, Joseph Sardin, CC0)
    x = real_loop("ep04_trickle_BSB0864.wav", 2.0, 77.0, 70.0, hp=150)
    if x is not None:
        write("trickle_01", x, "water", "THE WATER MOTIF 1: a small brook, real (BigSoundBank #864 'Brooklet', J. Sardin, CC0); seamless 70 s loop", 0, loop=True)
    else:
        rng = np.random.default_rng(4420)
        write("trickle_01", water(rng, 45, 70, 1400, 5200, [1200, 7000], 0.05, 0.25), "water",
              "THE WATER MOTIF 1: a thin trickle over roots (small bright bubbles), 45 s loop", 4420, loop=True)
    x = real_loop("ep04_creek_BSB1354.wav", 2.0, 102.0, 95.0, hp=60)
    if x is not None:
        write("creek_01", x, "water", "THE WATER MOTIF 2: a forest stream, real (BigSoundBank #1354 'Small Stream #4', J. Sardin, CC0); seamless 95 s loop", 0, loop=True)
    else:
        rng = np.random.default_rng(4421)
        write("creek_01", water(rng, 45, 260, 500, 4200, [250, 6000], 0.18, 0.3), "water",
              "THE WATER MOTIF 2: a forest creek, shallow and busy, 45 s loop", 4421, loop=True)
    rng = np.random.default_rng(4422)

    def river(n):
        t = np.arange(n) / SR
        ch = []
        for c in range(2):
            pink = sos(rng.standard_normal(n), "lowpass", 2600, 2) + 0.5 * sos(rng.standard_normal(n), "lowpass", 300, 2)
            mod = 1 + 0.25 * m1.ctrl(n, 0.15, rng, -1, 1) + 0.1 * m1.ctrl(n, 1.5, rng, -1, 1)
            ch.append(pink * mod * 0.7 + bubbles(rng, n, 45, 200, 1500) * 0.6 + sos(rng.standard_normal(n), "highpass", 4000, 2) * 0.05)
        return np.stack(ch, 1)
    write("river_wide_01", loop_bed(river, 60), "water", "THE WATER MOTIF 3: a wide brown river, body and surge, 60 s loop", 4422, loop=True)
    rng = np.random.default_rng(4423)
    write("river_fast_01", water(rng, 45, 400, 300, 3500, [200, 9000], 0.6, 0.45, 0.8), "water",
          "fast river (re-hook): rushing broadband water, many bubbles, surges; 45 s loop", 4423, loop=True)
    rng = np.random.default_rng(4424)
    n = secs(3.0)
    x = np.zeros(n)
    for at in (0.08, 0.9, 1.55, 2.3):
        m = secs(0.25)
        tm = np.arange(m) / SR
        d = modes(tm, rng.uniform([1100, 2600, 4400], [1300, 3100, 5000]), [0.07, 0.05, 0.03], [0.5, 0.35, 0.2], rng)
        d += sos(rng.standard_normal(m), "highpass", 2500, 2) * np.exp(-tm / 0.004) * 0.6
        x[secs(at):secs(at) + m] += d * rng.uniform(0.5, 1.0)
    write("drips_metal_01", room(x, rng, 0.6, 0.25), "water", "a few raindrops tick on a metal motor cowling [sync=0.08]", 4424, mode="oneshot")


# ----------------------------------------------------------------------------- forest
def frog_chorus(rng, n):
    out = np.zeros((n, 2))
    t_all = np.arange(n) / SR
    for k in range(11):
        kind = rng.choice(["pulse", "croak", "tink"], p=[0.45, 0.25, 0.3])
        p = rng.uniform(-0.9, 0.9)
        dist = rng.uniform(0.25, 1.0)
        tt = rng.uniform(0, 3)
        period = rng.uniform(0.9, 3.5)
        while tt < n / SR - 1:
            if kind == "pulse":
                d = rng.uniform(0.2, 0.6)
                m = secs(d)
                tm = np.arange(m) / SR
                car = np.sin(2 * np.pi * rng.uniform(1600, 3400) * tm)
                am = (np.sin(2 * np.pi * rng.uniform(25, 60) * tm) > 0.2).astype(float)
                call = car * sos(am, "lowpass", 300, 1) * np.sin(np.pi * tm / d)
            elif kind == "croak":
                d = rng.uniform(0.12, 0.3)
                m = secs(d)
                tm = np.arange(m) / SR
                f = rng.uniform(280, 600) * (1 - 0.25 * tm / d)
                call = np.tanh(3 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.sin(np.pi * tm / d) ** 0.5 * (np.sin(2 * np.pi * 70 * tm) > -0.5)
                call = sos(call, "bandpass", [200, 2500], 2)
            else:
                d = 0.06
                m = secs(d)
                tm = np.arange(m) / SR
                call = np.sin(2 * np.pi * rng.uniform(2200, 4200) * (1 + 0.3 * tm / d) * tm) * np.exp(-tm / 0.015)
            i = secs(tt)
            seg = call * dist * rng.uniform(0.6, 1.0)
            if dist < 0.5:
                seg = sos(seg, "lowpass", 2500, 2)
            j = min(n, i + len(seg))
            out[i:j] += pan(seg[: j - i], p)
            tt += period * rng.uniform(0.7, 1.3)
    return out


def step(rng, kind, weight=1.0):
    n = secs(0.5)
    t = np.arange(n) / SR
    thud = sos(rng.standard_normal(n), "lowpass", 300, 2) * env_ad(n, 0.004, 0.04) * 0.8
    if kind == "leaves":
        imp = np.zeros(n)
        k = rng.poisson(90 * 0.12)
        imp[secs(0.01) + rng.integers(0, secs(0.12), k)] = rng.exponential(1, k) * rng.choice([-1, 1], k)
        top = sos(imp, "bandpass", [900, 6500], 2) * 2.5 + sos(rng.standard_normal(n), "bandpass", [1500, 6000], 2) * env_ad(n, 0.01, 0.06) * 0.3
    elif kind == "sand":
        top = sos(rng.standard_normal(n), "bandpass", [400, 1800], 2) * env_ad(n, 0.01, 0.07) * (0.6 + 0.4 * np.sin(2 * np.pi * 90 * t)) * 0.7
    elif kind == "mud":
        top = sos(rng.standard_normal(n), "bandpass", [200, 1400], 2) * env_ad(n, 0.015, 0.09) * (np.sin(2 * np.pi * 55 * t) > 0) * 0.9
        top += bubbles(rng, n, 60, 250, 900, (0.005, 0.02)) * 0.4
    elif kind == "wood":
        top = modes(t, rng.uniform([160, 410, 900], [200, 470, 1050]), [0.12, 0.08, 0.04], [0.6, 0.35, 0.15], rng) * np.minimum(1, t / 0.003)
    else:  # tap: a rubber sole slapping leaf litter
        top = sos(rng.standard_normal(n), "bandpass", [700, 4500], 2) * env_ad(n, 0.001, 0.02) * 1.2
    return (thud + top) * weight


def walk(rng, kind, L, period, walkers=1):
    buf = np.zeros((secs(L + 2), 2))
    for wk in range(walkers):
        tt = rng.uniform(0, period[1])
        far = 1.0 if wk == 0 else rng.uniform(0.5, 0.8)
        p = 0.0 if walkers == 1 else (-0.3 + 0.6 * wk / max(1, walkers - 1))
        while tt < L:
            place(buf, pan(step(rng, kind, far * rng.uniform(0.75, 1.05)), np.clip(p + rng.normal(0, 0.05), -1, 1)), tt)
            tt += rng.uniform(*period)
    return m1.wrap_tail(buf, secs(L))


def fam_forest():
    rng = np.random.default_rng(4430)
    x = real_loop("ep04_frogs_BSB0997.wav", 1.0, 88.0, 80.0, hp=250)   # hp: the waterfall's low end behind the pond
    if x is not None:            # creator 8 Dec (3): real chorus (BigSoundBank #997 'Frogs #1', J. Sardin, CC0)
        write("frogs_01", x, "forest", "frog chorus, real (BigSoundBank #997 'Frogs #1', J. Sardin, CC0); seamless 80 s loop", 0, loop=True)
    else:
        write("frogs_01", loop_bed(lambda n: frog_chorus(rng, n), 45), "forest",
              "rainforest frog chorus (pulsed trills, low croaks, tinks; 11 callers, panned and distanced), 45 s loop", 4430, loop=True)
    rng = np.random.default_rng(4431)

    def roof(n):
        ch = []
        for c in range(2):
            x = sos(rng.standard_normal(n), "bandpass", [350, 5000], 2) * 0.25
            k = rng.poisson(350 * n / SR)
            imp = np.zeros(n)
            imp[rng.integers(0, n, k)] = rng.exponential(1, k)
            x += sos(imp, "bandpass", [600, 4000], 2) * 1.5
            k2 = rng.poisson(3.0 * n / SR)
            for i in rng.integers(0, n - secs(0.3), k2):
                m = secs(0.3)
                tm = np.arange(m) / SR
                x[i:i + m] += np.sin(2 * np.pi * rng.uniform(180, 380) * tm) * np.exp(-tm / 0.04) * rng.uniform(0.3, 0.8)
            x += bubbles(rng, n, 25, 600, 2500) * 0.3
            ch.append(x)
        return np.stack(ch, 1)
    write("rain_roof_01", loop_bed(roof, 50), "forest", "rain on a palm-thatch roof: patter, heavy drips, run-off; 50 s loop", 4431, loop=True)
    rng = np.random.default_rng(4432)

    def fire(n):
        x = sos(rng.standard_normal(n), "lowpass", 400, 2) * 0.15 * (1 + 0.4 * m1.ctrl(n, 1.0, rng, -1, 1))
        k = rng.poisson(6 * n / SR)
        for i in rng.integers(0, n - secs(0.05), k):
            m = secs(0.04)
            x[i:i + m] += sos(rng.standard_normal(m), "bandpass", [700, 6000], 2) * np.exp(-np.arange(m) / SR / 0.004) * rng.exponential(0.8)
        return x
    write("fire_crackle_01", loop_bed(fire, 30), "forest", "a small fire: soft flame hiss and pops; 30 s loop", 4432, loop=True)
    rng = np.random.default_rng(4433)
    n = secs(2.4)
    x = np.zeros(n)
    for i, at in enumerate((0.0, 0.33, 0.7, 1.12, 1.6)):
        m = secs(0.3)
        tm = np.arange(m) / SR
        wh = sos(rng.standard_normal(m), "bandpass", [70, 420], 2) * np.sin(np.pi * np.clip(tm / 0.22, 0, 1)) ** 2 * 1.5
        fe = sos(rng.standard_normal(m), "bandpass", [1500, 6000], 2) * np.sin(np.pi * np.clip(tm / 0.22, 0, 1)) ** 4 * 0.25
        x[secs(at):secs(at) + m] += (wh + fe) * (0.85 ** i)
    write("wing_flaps_01", room(x, rng, 0.9, 0.25), "forest", "heavy wingbeats, a large bird lifting away [sync=0.0]", 4433, mode="oneshot")
    rng = np.random.default_rng(4434)
    n = secs(5.5)
    t = np.arange(n) / SR
    x = np.zeros(n)
    tt = 0.05
    while tt < 4.8:
        d = rng.uniform(0.3, 0.8)
        m = secs(d)
        tm = np.arange(m) / SR
        r = sos(rng.standard_normal(m), "bandpass", [1200, 7000], 2) * np.sin(np.pi * tm / d) ** 1.5 * (0.5 + 0.5 * (np.sin(2 * np.pi * rng.uniform(8, 20) * tm) > 0))
        r += sos(rng.standard_normal(m), "bandpass", [200, 1200], 2) * np.sin(np.pi * tm / d) ** 2 * 0.4
        x[secs(tt):secs(tt) + m] += r * rng.uniform(0.5, 1.0)
        if rng.random() < 0.35:
            sn = burst(rng, 0.05, 2000, 6000, 0.0005, 0.006) * 2.0
            i = secs(tt + rng.uniform(0, d))
            x[i:i + len(sn)] += sn[: n - i]
        tt += d * rng.uniform(0.5, 0.9)
    write("thicket_01", fade(room(x, rng, 0.5, 0.15), 0.05, 0.6), "forest", "pushing through a thicket: leaves brush past, a twig snaps, ~5 s [sync=0.0]", 4434, mode="oneshot")
    for name, kind, period, walkers, L, seed in (("steps_leaves_01", "leaves", (1.15, 1.6), 1, 30.0, 4435),
                                                ("steps_sand_01", "sand", (1.3, 1.8), 1, 30.0, 4436),
                                                ("steps_mud_01", "mud", (0.55, 0.85), 3, 16.0, 4437)):
        rng = np.random.default_rng(seed)
        write(name, walk(rng, kind, L, period, walkers), "forest", f"steps: {kind}, {walkers} walker(s), {L:.0f} s loop", seed, loop=True)
    rng = np.random.default_rng(4438)
    n = secs(1.6)
    x = np.zeros((n, 2))
    for at in (0.0, 0.62):
        place(x, pan(step(rng, "wood", 1.0), -0.1), at)
    write("wood_steps_01", x, "forest", "two steps onto a plank floor [sync=0.0]", 4438, mode="oneshot")
    rng = np.random.default_rng(4439)
    n = secs(1.7)
    x = np.zeros((n, 2))
    for at, a in ((0.0, 1.0), (0.42, 0.85), (0.86, 0.9)):
        place(x, pan(step(rng, "tap", a), 0.1), at)
    write("sandal_taps_01", x, "forest", "one sandal taps the leaf litter ahead, three times [sync=0.0]", 4439, mode="oneshot")


# ----------------------------------------------------------------------------- objects
def stick_slip(rng, L, rate0, rate1, freqs, decays, amps):
    n = secs(L)
    t = np.arange(n) / SR
    rate = rate0 + (rate1 - rate0) * (t / L)
    ph = np.cumsum(rate) / SR
    pulses = np.zeros(n)
    idx = np.flatnonzero(np.diff(np.floor(ph)) > 0)
    pulses[idx] = rng.uniform(0.4, 1.0, len(idx))
    out = np.zeros(n)
    for f, d, a in zip(freqs, decays, amps):
        b, aa = signal.iirpeak(f, max(2.0, f * np.pi * d), fs=SR)     # Q from the decay time (bandwidth ~ 1/(pi d))
        out += signal.lfilter(b, aa, pulses) * a
    return out * np.sin(np.pi * np.clip(t / L, 0, 1)) ** 0.5


def fam_objects():
    rng = np.random.default_rng(4440)
    x = stick_slip(rng, 1.6, 14, 38, [430, 1120, 2210, 3400], [0.05, 0.03, 0.02, 0.015], [1.0, 0.6, 0.3, 0.15])
    x += sos(rng.standard_normal(len(x)), "bandpass", [140, 420], 2) * np.sin(np.pi * np.linspace(0, 1, len(x))) * 0.15
    write("seat_creak_01", room(x, rng, 0.8, 0.3), "objects", "a metal seat frame creaks under its own weight, ~1.6 s [sync=0.0]", 4440, mode="oneshot")
    rng = np.random.default_rng(4441)
    n = secs(0.9)
    t = np.arange(n) / SR
    x = sos(rng.standard_normal(n), "bandpass", [900, 4000], 2) * np.exp(-np.abs(t - 0.1) / 0.06) * 0.3
    for at, a in ((0.05, 1.0), (0.16, 0.6), (0.24, 0.45), (0.37, 0.3)):
        m = secs(0.2)
        tm = np.arange(m) / SR
        x[secs(at):secs(at) + m] += modes(tm, rng.uniform([1900, 3200, 5300], [2300, 3700, 5900]), [0.05, 0.035, 0.02], [0.5, 0.35, 0.2], rng) * a
    write("belt_buckle_01", room(x, rng, 0.5, 0.2), "objects", "a seat-belt buckle rattles against the frame [sync=0.05]", 4441, mode="oneshot")
    rng = np.random.default_rng(4442)
    n = secs(1.8)
    t = np.arange(n) / SR
    knock = modes(t, [380, 920, 1650, 2700], [0.18, 0.12, 0.07, 0.04], [0.6, 0.4, 0.2, 0.1], rng) * np.minimum(1, t / 0.002)
    slosh = bubbles(rng, n, 90, 140, 600, (0.008, 0.03)) * np.exp(-np.abs(t - 0.5) / 0.3) * 0.6
    slosh += sos(rng.standard_normal(n), "lowpass", 600, 2) * np.exp(-np.abs(t - 0.45) / 0.2) * 0.25
    write("fuel_can_01", room(knock + slosh, rng, 0.6, 0.25), "objects", "a metal fuel can: hollow knock, then a slosh [sync=0.0]", 4442, mode="oneshot")
    rng = np.random.default_rng(4443)
    x = stick_slip(rng, 0.45, 45, 70, [1800, 3900], [0.02, 0.01], [1.0, 0.4])
    x = np.concatenate([x, np.zeros(secs(0.3))])
    x[secs(0.47):secs(0.47) + secs(0.1)] += modes(np.arange(secs(0.1)) / SR, [2600, 5100], [0.02, 0.01], [0.5, 0.3], rng)
    write("fuel_cap_01", room(x, rng, 0.5, 0.2), "objects", "a fuel can's cap squeaks open, a thread click [sync=0.0]", 4443, mode="oneshot")


# ----------------------------------------------------------------------------- engines
def fam_engines():
    for name, seed, L, tc, h, v, fb, eng, gain in (("plane_pass_01", 4450, 18.0, 7.5, 650, 75, 92, 2, 1.0),
                                                   ("plane_pass_02", 4451, 14.0, 4.0, 1300, 80, 88, 2, 1.0),
                                                   ("plane_far_01", 4452, 12.0, 3.0, 2200, 80, 90, 2, 1.0)):
        rng = np.random.default_rng(seed)
        x = doppler_engine(rng, L, tc, h, v, prop_tone(fb, eng, seed=seed), 1.0, 700, 4000)
        x = room(x, rng, 1.6, 0.35, 2.0)
        if name == "plane_far_01":
            t = np.arange(len(x)) / SR
            x *= np.clip((9.5 - t) / 6.0, 0, 1)[:, None] ** 1.5          # fades to nothing
        write(name, fade(x, 0.8, 1.5), "engines", f"twin-engine search plane passing over the canopy, closest at {tc} s (h {h} m) [sync={tc}]", seed, mode="oneshot")
    rng = np.random.default_rng(4453)
    single = lambda seed: prop_tone(80, 1, 0.0, (1, 0.7, 0.5, 0.35, 0.25, 0.18, 0.12), 0.5, seed)
    x = room(doppler_engine(rng, 12.0, 5.0, 900, 60, single(4453), 1.0, 700, 3500), rng, 1.6, 0.35)
    real_far = real_rec("ep04_smallplane_away_BSB0501.wav", lp=3000)
    if real_far is not None:     # creator 8 Dec (3): real (BigSoundBank #501 'Small airplane moving away', J. Sardin, CC0)
        write("smallplane_far_01", fade(real_far, 1.5, 2.0), "engines",
              "small single-engine plane moving away, real, darkened (BigSoundBank #501, CC0) [sync=0.0]", 0, mode="oneshot")
    else:
        write("smallplane_far_01", fade(x, 1.0, 2.0), "engines", "small single-engine plane, far pass [sync=5.0]", 4453, mode="oneshot")
    real_pass = real_rec("ep04_smallplane_pass_BSB2478.wav", hp=40)
    if real_pass is not None:    # real (BigSoundBank #2478 'Passage of Small Propeller Plane', J. Sardin, CC0); closest ~6.5 s
        write("smallplane_pass_01", fade(real_pass, 0.3, 1.5), "engines",
              "small plane passing low, real (BigSoundBank #2478, CC0), closest at 6.5 s [sync=6.5]", 0, mode="oneshot")
    else:
        rng = np.random.default_rng(4454)
        x = room(doppler_engine(rng, 12.0, 4.5, 140, 55, single(4454), 1.3, 1200, 7000), rng, 1.2, 0.25)
        write("smallplane_pass_01", fade(x, 0.6, 1.5), "engines", "small plane passing LOW over the canopy, closest at 4.5 s [sync=4.5]", 4454, mode="oneshot")
    # start: starter whine, coughs, catches, idle -> run-up
    rng = np.random.default_rng(4455)
    L = 7.5
    n = secs(L)
    t = np.arange(n) / SR
    whine = np.sin(2 * np.pi * np.cumsum(300 + 600 * np.clip(t / 1.2, 0, 1)) / SR)
    whine = np.sign(whine) * np.abs(whine) ** 0.5 * (t < 1.5) * np.clip(t / 0.1, 0, 1) * 0.25
    x = whine.copy()
    for at in (0.9, 1.25, 1.5):
        b = m1.impact(rng, 90, 40, 0.15, False, 0.4)[:, 0][: secs(0.5)]
        x[secs(at):secs(at) + len(b)] += b * 0.8
    run = np.clip((t - 1.7) / 0.3, 0, 1)
    rpm = 12 + 18 * np.clip((t - 4.5) / 2.0, 0, 1)                    # firing groups per second
    fire_ph = np.cumsum(rpm) / SR
    pulses = (np.diff(np.floor(fire_ph), prepend=0) > 0).astype(float)
    pul = signal.lfilter(*signal.butter(2, 300, "lowpass", fs=SR), pulses) * 30
    prop = np.sin(2 * np.pi * np.cumsum(rpm * 2.6) / SR)
    x += (np.tanh(pul) * 0.7 + prop * 0.4 + sos(rng.standard_normal(n), "bandpass", [100, 1800], 2) * 0.3) * run
    write("smallplane_start_01", fade(room(x, rng, 0.9, 0.2), 0.0, 1.0), "engines",
          "small plane start: starter whine, three coughs, catches at 1.7 s, idle, run-up [sync=0.0]", 4455, mode="oneshot")
    # outboard: pull 1 (sputters), pull 2 catches, runs, carries away
    rng = np.random.default_rng(4456)
    L = 24.0
    n = secs(L)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for at, d in ((0.0, 0.55), (1.4, 0.6)):
        m = secs(d + 0.2)
        tm = np.arange(m) / SR
        cord = sos(rng.standard_normal(m), "bandpass", [600, 4000], 2) * np.sin(np.pi * np.clip(tm / d, 0, 1)) * (1 + np.sin(2 * np.pi * (40 + 120 * tm) * tm))
        x[secs(at):secs(at) + m] += cord * 0.6
    for at in (0.4, 0.55, 0.62):
        b = burst(rng, 0.08, 80, 900, 0.001, 0.02) * 1.5
        x[secs(at):secs(at) + len(b)] += b
    run = np.clip((t - 2.0) / 0.15, 0, 1)
    rate = 55 + 30 * np.clip((t - 3.0) / 1.5, 0, 1) + 3 * m1.ctrl(n, 2.0, rng, -1, 1)
    pulses = (np.diff(np.floor(np.cumsum(rate) / SR), prepend=0) > 0).astype(float)
    eng = np.tanh(signal.lfilter(*signal.butter(2, 1800, "lowpass", fs=SR), pulses) * 40) * 0.6
    eng += sos(rng.standard_normal(n), "bandpass", [150, 3000], 2) * 0.25
    splash = sos(rng.standard_normal(n), "bandpass", [300, 5000], 2) * np.clip((t - 4.0) / 1.0, 0, 1) * 0.25
    away = np.where(t < 11, 1.0, np.exp(-(t - 11) / 5.0))
    y = (eng + splash) * run * away
    y = sos(y, "lowpass", 6000, 2) * (t < 11) + sos(y, "lowpass", 1800, 2) * (t >= 11)
    write("outboard_run_01", fade(room(x + y, rng, 1.0, 0.25), 0.0, 2.0), "engines",
          "outboard motor: a failed pull, a second pull catches at 2.0 s, runs, revs, carries away from 11 s [sync=0.0]", 4456, mode="oneshot")


# ----------------------------------------------------------------------------- people
def fam_people():
    rng = np.random.default_rng(4460)
    L = 20.0
    n = secs(L + 2)
    VOW = [(730, 1090, 2440), (270, 2290, 3010), (530, 1840, 2480), (570, 840, 2410), (440, 1020, 2240), (300, 870, 2240)]
    out = np.zeros((n, 2))
    for v, (f0b, p, t0) in enumerate(((105, -0.35, 0.3), (128, 0.1, 1.6), (142, 0.4, 3.2))):
        tt = t0
        while tt < L - 1.5:
            d = rng.uniform(0.8, 2.4)
            call = rng.random() < 0.3                                     # a raised, calling phrase
            m = secs(d)
            tm = np.arange(m) / SR
            f0 = f0b * (1.35 if call else 1.0) * (1 + 0.1 * np.sin(2 * np.pi * rng.uniform(0.3, 0.8) * tm + rng.uniform(0, 6))) * (1 - 0.08 * tm / d)
            src = (np.mod(np.cumsum(f0) / SR, 1.0) < 0.14).astype(float) + 0.03 * rng.standard_normal(m)
            seg = np.zeros(m)
            s = 0.0
            while s < d:
                sd = rng.uniform(0.15, 0.32) * (1.8 if call else 1.0)
                a, b = secs(s), min(m, secs(s + sd))
                w = np.sin(np.linspace(0, np.pi, b - a)) ** 1.2 * rng.uniform(0.5, 1.0) * (rng.random() > 0.15)
                F = VOW[rng.integers(len(VOW))]
                y = np.zeros(b - a)
                for fk, bw in zip(F, (90, 120, 170)):
                    y += sos(src[a:b], "bandpass", [max(80, fk - bw), fk + bw], 2)
                seg[a:b] = y * w
                s += sd
            closer = np.clip((tt - 8.0) / 8.0, 0, 1)                      # second half: nearer, brighter
            seg = sos(seg, "lowpass", 1400 + 1800 * closer, 2) * (0.45 + 0.55 * closer) * (1.4 if call else 1.0)
            i = secs(tt)
            out[i:i + m] += pan(seg[: n - i], p + rng.normal(0, 0.08))
            tt += d + rng.uniform(0.6, 2.5)
    ir = m1.reverb_ir(1.4, rng, hf_decay=2.5, predelay=0.03)
    x = 0.6 * out + 0.7 * m1.convolve_st(out.mean(1), ir)[:n]
    write("voices_rain_01", fade(x[: secs(L)], 0.3, 1.0), "people",
          "voices in the rain: three men talking and calling, far then nearer from ~8 s; synthetic formant babble, no words exist in it [sync=0.0]",
          4460, mode="oneshot")


# ----------------------------------------------------------------------------- stings
def fam_stings():
    C1 = 32.703
    rng = np.random.default_rng(4470)
    hit, L = 1.2, 6.5
    n = secs(L)
    t = np.arange(n) / SR
    x = np.zeros((n, 2))
    m = secs(3.0)
    tm = np.arange(m) / SR
    bowed = modes(tm, [261.6, 261.6 * 2.76, 392.0, 523.3], [1.4, 0.9, 1.2, 0.8], [0.5, 0.25, 0.35, 0.2], rng, 0.003) * np.minimum(1, tm / 0.05)
    wet = m1.convolve_st(bowed, m1.reverb_ir(2.5, rng, hf_decay=1.8, predelay=0.0))[:m]
    rev = (wet[::-1] * np.linspace(0, 1, m)[:, None] ** 2)[-secs(hit):]
    x[:secs(hit)] += rev / (np.max(np.abs(rev)) + 1e-9) * 0.5
    th = t[: n - secs(hit)]
    f = C1 * 2 + (C1 * 4 - C1 * 2) * np.exp(-th / 0.09)
    sub = m1.softclip(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, th / 0.003) * np.exp(-th / 1.4) * 1.4, 1.5)
    thud = sos(rng.standard_normal(len(th)) * np.exp(-th / 0.03), "lowpass", 300, 2)
    harm = np.zeros((len(th), 2))
    for fq, dcy, a, p in ((130.8, 3.8, 0.22, -0.3), (196.0, 3.2, 0.16, 0.3), (261.6, 2.6, 0.10, -0.1), (311.1, 2.2, 0.07, 0.4)):
        tone = sum(np.sin(2 * np.pi * fq * k * (1 + rng.normal(0, 0.0008)) * th) / k for k in (1, 2, 3)) * (1 + 0.12 * np.sin(2 * np.pi * rng.uniform(4, 6) * th))
        harm += pan(tone * np.minimum(1, th / 0.04) * np.exp(-th / dcy) * a, p)
    body = np.stack([sub + thud * 0.8] * 2, 1) + harm
    body += 0.25 * m1.convolve_st(body.mean(1), m1.reverb_ir(3.5, rng, hf_decay=2.5))[: len(th)]
    x[secs(hit):] += body
    write("sting_title_04", fade(x, 0.0, 0.8), "stings", f"title sting: reverse bowed swell, sub hit on C, low C minor string harmonics [sync={hit}]", 4470, mode="oneshot")
    rng = np.random.default_rng(4471)
    n = secs(2.5)
    t = np.arange(n) / SR
    g = modes(t, [2637, 3951, 5274, 7040, 9400], [1.2, 0.9, 0.6, 0.4, 0.25], [0.4, 0.3, 0.2, 0.12, 0.06], rng, 0.001) * np.minimum(1, (t - 0.02).clip(0) / 0.004) * (t >= 0.02)
    write("glint_01", fade(room(g, rng, 2.0, 0.4, 1.5), 0.0, 0.6), "stings", "a high glint (sunlight on metal) [sync=0.02]", 4471, mode="oneshot")
    rng = np.random.default_rng(4472)
    write("sub_hit_soft_01", m1.impact(rng, 70, 32, 1.4, True, 4.0), "stings", "soft low boom, no transient [sync=0.0]", 4472, mode="oneshot")
    rng = np.random.default_rng(4473)

    def drone(n):
        t = np.arange(n) / SR
        x = 0.9 * np.sin(2 * np.pi * C1 * t) + 0.6 * np.sin(2 * np.pi * C1 * 2 * t + 1)
        x += 0.25 * (np.sin(2 * np.pi * 65.41 * 1.003 * t) + np.sin(2 * np.pi * 69.30 * t + 2))     # C2 / Db2 rub, slow beats
        x = m1.softclip(x * 0.9, 1.3)
        air = sos(rng.standard_normal(n), "bandpass", [180, 900], 2) * (0.5 + 0.5 * m1.ctrl(n, 0.2, rng)) * 0.25
        hi = sum(np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) for f in (1046.5, 1108.7)) * 0.015 * (0.5 + 0.5 * m1.ctrl(n, 0.15, rng))
        return np.stack([x + air + hi, x + np.roll(air, 1500) + hi], 1)
    write("tension_drone_01", loop_bed(drone, 30), "stings", "tension drone: C sub, a C/Db rub, moving low air, faint high cluster; 30 s loop", 4473, loop=True)
    # THE REWIND: tape wind-back (episode 02's generator, new seed and length) + the river reversed, rising to a trickle
    rng = np.random.default_rng(4474)
    dur = 4.6
    tape = m5.tape_rewind(seed=404, dur=dur)
    n = len(tape)
    t = np.arange(n) / SR
    rv = water(rng, 8.0, 260, 500, 4200, [250, 6000], 0.4, 0.3)[: n, 0][::-1]
    lo = sos(rv, "lowpass", 1200, 2)
    hi = sos(rv, "highpass", 2500, 2) + bubbles(rng, n, 140, 1800, 6000) * 0.5
    k = np.clip(t / (dur - 0.2), 0, 1)
    wat = (lo * (1 - k) + hi * k) * (0.3 + 0.7 * k) * (t < dur - 0.12)
    wat = wat / (np.max(np.abs(wat)) + 1e-9)
    x = 0.75 * tape + 0.55 * wat
    write("rewind_04", m5.stereo(x, width=0.3, seed=5), "stings",
          f"THE REWIND: tape wind-back + the river reversed rising to a trickle; clunk on the landing at {dur - 0.12:.2f} s [sync={dur - 0.12:.2f}]",
          4474, mode="oneshot")


# ----------------------------------------------------------------------------- ext (free-licence recordings, loop-ready)
def read48(p):
    x, sr = sf.read(str(p), dtype="float64", always_2d=True)
    x = x[:, :2] if x.shape[1] > 1 else np.repeat(x, 2, 1)
    if sr != SR:
        g = np.gcd(SR, sr)
        x = signal.resample_poly(x, SR // g, sr // g, axis=0)
    return x


def fam_ext():
    for name, src, keep, desc in (("mx_rain_01", "mixkit_1247.wav", 300, "rain ambience (Mixkit 1247, Mixkit Free License)"),
                                  ("mx_insects_night_01", "mixkit_2414.wav", 78, "night forest insects (Mixkit 2414, Mixkit Free License)"),
                                  ("mx_birds_day_01", "mixkit_2434.wav", 55, "jungle birds by day (Mixkit 2434, Mixkit Free License)"),
                                  ("mx_river_life_01", "mixkit_2456.wav", 115, "river wildlife (Mixkit 2456, Mixkit Free License)")):
        p = EXT / src
        if not p.exists():
            print(f"  (missing {p}: skipped {name})")
            continue
        x = read48(p)
        x = m1.sos_filter(x, "highpass", 35, 2)
        keep = min(keep, len(x) / SR - 5.0)
        write(name, m1.loop_xfade(x[: secs(keep + 5.0)], secs(keep), secs(5.0)), "ext", desc + f", seamless {keep:.0f} s loop", 0, loop=True)
    # Creator 8 Dec: the old source (XC1198671) has a boat engine under the calls and a voice-like sweep at ~92 s, and
    # it read as "people talking". Now XC251282 (Niels Krabbe, Río Napo, Ecuador, 2003; CC BY-SA 4.0, via Wikimedia
    # Commons): a pair's clean wheezing calls. High-passed at 450 Hz (a low wind/hum band sits under them).
    p = EXT / "ep04_hoatzin_XC251282.wav"
    if not p.exists():
        print(f"  (missing {p}: hoatzin calls skipped)")
        return
    x = read48(p).mean(1)
    x = m1.sos_filter(x, "highpass", 450, 4)
    rng = np.random.default_rng(4480)
    lim = lambda y: np.tanh(y / (np.percentile(np.abs(y), 99.7) * 2.5 + 1e-9))          # tame the odd handling click
    CR = "XC251282, Niels Krabbe, CC BY-SA 4.0"

    def cut(a, b, fi=0.08, fo=0.4):
        return fade(np.stack([lim(x[secs(a):secs(b)])] * 2, 1), fi, fo)
    write("hoatzin_near_01", cut(24.2, 27.7), "ext", f"hoatzin calls, near: a run of wheezing calls ({CR}) [sync=0.0]", 0, mode="oneshot")
    far = cut(0.5, 4.4)
    far = m1.sos_filter(far, "lowpass", 3200, 2)
    far = far + 0.45 * m1.convolve_st(far.mean(1), m1.reverb_ir(1.8, rng, hf_decay=2.2, predelay=0.04))[: len(far)]
    write("hoatzin_far_01", far, "ext", f"hoatzin calls, far off: low-passed + forest reverb ({CR}) [sync=0.0]", 0, mode="oneshot")
    write("hoatzin_plant_01", cut(13.3, 15.0, 0.05, 0.5), "ext", f"hoatzin calls, clean ({CR}) [sync=0.0]", 0, mode="oneshot")


# ----------------------------------------------------------------------------- body (creator 8 Dec: flies, her breath)
def _breath(rng, dur, lo, hi, bright=0.0, shape=1.5, trem=0.0):
    """One breath: shaped noise through two broad formant bands; `bright` tilts it up over the breath (an inhale)."""
    n = secs(dur)
    t = np.linspace(0, 1, n)
    e = np.sin(np.pi * t) ** shape * (1 + trem * np.sin(2 * np.pi * rng.uniform(6, 9) * t * dur))
    w = rng.standard_normal(n)
    a = sos(w, "bandpass", [lo, hi], 2)
    b = sos(w, "bandpass", [hi * 1.4, hi * 2.6], 2) * (0.25 + bright * t)
    return (a + b) * e


def fam_body():
    rng = np.random.default_rng(4490)
    # ragged, labouring breath: irregular inhale/exhale pairs, the odd catch (double inhale); 16 s loop
    def strain(n):
        out = np.zeros(n)
        tt = 0.2
        while tt < n / SR - 2.0:
            i = secs(tt)
            di, de = rng.uniform(0.4, 0.65), rng.uniform(0.5, 0.85)
            inh = _breath(rng, di, 700, 1600, bright=0.6, shape=1.2)
            if rng.random() < 0.25:                                   # a catch: the inhale breaks in two
                k = len(inh) // 2
                inh[k - secs(0.05):k + secs(0.05)] *= 0.1
            exh = _breath(rng, de, 380, 1100, shape=1.8, trem=0.25 if rng.random() < 0.4 else 0.0)
            out[i:i + len(inh)] += inh * rng.uniform(0.7, 1.0)
            j = i + len(inh) + secs(rng.uniform(0.02, 0.12))
            out[j:j + len(exh)] += exh * rng.uniform(0.8, 1.1)
            tt = j / SR + de + rng.uniform(0.15, 0.6)
        return room(out, rng, 0.35, 0.12)
    write("breath_strain_01", loop_bed(strain, 16), "body", "her breath, labouring: ragged inhale/exhale, the odd catch; no voice; 16 s loop", 4490, loop=True)
    # pain: a sharp inhale through the teeth, held, then a shaking exhale
    n = secs(3.0)
    x = np.zeros(n)
    hiss = _breath(rng, 0.38, 2600, 5200, bright=0.3, shape=0.8)
    x[secs(0.05):secs(0.05) + len(hiss)] += hiss * 1.2
    ex = _breath(rng, 1.4, 380, 1200, shape=1.4, trem=0.6)
    x[secs(1.1):secs(1.1) + len(ex)] += ex * 0.8
    write("breath_pain_01", fade(room(x, rng, 0.3, 0.1), 0.0, 0.3), "body", "pain: a sharp inhale through the teeth (0.05 s), held, a shaking exhale [sync=0.05]", 4491, mode="oneshot")
    # waking: two shaky, shallow breaths
    n = secs(4.0)
    x = np.zeros(n)
    for t0 in (0.1, 1.9):
        a = _breath(rng, 0.55, 650, 1500, bright=0.5, shape=1.1, trem=0.5)
        b = _breath(rng, 0.9, 380, 1000, shape=1.6, trem=0.4)
        i = secs(t0)
        x[i:i + len(a)] += a
        x[i + len(a) + secs(0.08):i + len(a) + secs(0.08) + len(b)] += b * 0.9
    write("breath_wake_01", fade(room(x, rng, 0.3, 0.1), 0.0, 0.4), "body", "waking: two shaky, shallow breaths [sync=0.1]", 4492, mode="oneshot")
    # effort: one pushed exhale (standing up), a breath of voice in it, no vowel
    n = secs(1.6)
    t = np.arange(n) / SR
    ex = np.zeros(n)
    e = _breath(rng, 0.9, 350, 1000, shape=0.9)
    ex[secs(0.1):secs(0.1) + len(e)] += e
    f0 = 95 * (1 - 0.15 * t)
    fry = (np.mod(np.cumsum(f0) / SR, 1.0) < 0.08).astype(float)
    fry = sos(fry, "bandpass", [300, 900], 2) * np.exp(-((t - 0.45) / 0.22) ** 2) * 0.12
    write("breath_effort_01", fade(room(ex + fry, rng, 0.3, 0.1), 0.0, 0.3), "body", "effort: one pushed exhale as she gets up [sync=0.1]", 4493, mode="oneshot")
    # flies: three, each a buzzing wingbeat tone that wanders, comes close and goes, lands now and then; 14 s loop
    def flies(n):
        t = np.arange(n) / SR
        out = np.zeros((n, 2))
        for k in range(3):
            f0 = rng.uniform(170, 230) * (1 + 0.05 * m1.ctrl(n, 1.5, rng)) * (1 + 0.012 * np.sin(2 * np.pi * rng.uniform(15, 25) * t))
            ph = np.cumsum(f0) / SR
            tone = sum(np.sin(2 * np.pi * h * ph + rng.uniform(0, 6)) / h ** 0.9 for h in range(1, 14))
            tone = sos(tone, "lowpass", 4200, 2)
            dist = 0.5 + 0.5 * m1.ctrl(n, 0.35, rng)                 # 0 far .. 1 close
            land = (m1.ctrl(n, 0.12, rng) > -0.55).astype(float)      # sometimes it lands and stops
            land = sos(land, "lowpass", 8, 1)
            amp = (0.15 + 0.85 * dist ** 2) * land
            p = np.clip(m1.ctrl(n, 0.25, rng) * 0.8, -0.9, 0.9)
            out[:, 0] += tone * amp * np.sqrt((1 - p) / 2)
            out[:, 1] += tone * amp * np.sqrt((1 + p) / 2)
        return out
    # creator 8 Dec (3): the synthesized flies "sound like a high speed bike or jet". Now a real field recording:
    # BigSoundBank #822 "Many flies" (Joseph Sardin, outdoor, ME66; CC0). The densest steady stretch (44-58 s), high-
    # passed at 120 Hz (wind/rumble), a 12 ms decorrelation for width; the synth stays only as a fallback.
    p = EXT / "ep04_flies_BSB0822.wav"
    if p.exists():
        x = read48(p)
        x = x.mean(1) if x.ndim == 2 else x
        x = m1.sos_filter(x, "highpass", 120, 4)
        seg = x[secs(44.0):secs(58.0)]
        st = np.stack([seg, np.roll(seg, secs(0.012))], 1)
        write("flies_01", m1.loop_xfade(st, secs(10.0), secs(4.0)), "body",
              "flies, real: a swarm buzzing close (BigSoundBank #822 'Many flies', Joseph Sardin, CC0); seamless 10 s loop", 0, loop=True)
        seg2 = m1.sos_filter(x[secs(20.0):secs(34.0)], "lowpass", 5000, 2)
        st2 = np.stack([seg2, np.roll(seg2, secs(0.012))], 1)
        write("flies_02", m1.loop_xfade(st2, secs(10.0), secs(4.0)), "body",
              "flies, real, sparser: one or two passing (BigSoundBank #822, CC0); seamless 10 s loop", 0, loop=True)
    else:
        print(f"  (missing {p}: synth flies used)")
        write("flies_01", loop_bed(flies, 14), "body", "flies: three buzzing, wandering close and away, landing now and then; 14 s loop", 4494, loop=True)


FAMILIES = {"air": fam_air, "storm": fam_storm, "water": fam_water, "forest": fam_forest, "objects": fam_objects,
            "engines": fam_engines, "people": fam_people, "stings": fam_stings, "ext": fam_ext, "body": fam_body}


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
