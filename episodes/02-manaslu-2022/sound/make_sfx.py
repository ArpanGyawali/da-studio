"""Episode 02 SFX: new procedural sounds for Manaslu 2022, generated in code (seeded, channel-owned).

    PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python
    $PY make_sfx.py               # every family -> BULK/sfx_gen/*.flac + sfx_manifest.csv (here)
    $PY make_sfx.py radio sting   # only these families

Reuses episode 01's generator helpers (episodes/01-everest-1996/sound/make_sfx.py: the wind model, radio
band, heartbeat, reverb IR, loudness normalising) and adds what this story needs:

  wind     five altitude beds (75 s loops) that thicken with height: base camp -> slope -> high -> summit
           ridge, plus a lonely close/memorial wind. New seeds and presets, so they never repeat episode 01.
  radio    THE MOTIF. signal_drop (static burst + hard dropout to digital zero + faint re-acquire),
           crackle_hard (for "Anup is unconscious"), transmission_distant (45 s loop of far-off,
           unintelligible keyed transmissions: synthetic formant babble, no words exist in it).
  foley    crampons (slow altitude pace, single climber and a group), rope running through a carabiner,
           carabiner gate clicks, ski-binding click-in, shovel in snow.
  pulse    pulse_build: heartbeat-like low pulse, 50 -> 66 bpm and -14 -> 0 dB over 115 s (summit morning).
  sting    the two [STING]s: title card (cold harmonics) and split map (two slab cracks, left then right).
  rumble   distant avalanche rumble (no crack: heard from far away).

Beds/loops are -23 LUFS integrated, one-shots -1 dBFS peak (as episode 01). Sync points (where the hit is)
are in the manifest description as "sync=<s>". Files are 48 kHz stereo FLAC 16-bit.
"""
import csv
import importlib.util
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
EP01 = HERE.parents[1] / "01-everest-1996" / "sound"
GEN = Path("/data/gpfs/projects/punim0406/da_render/ep02_sound/sfx_gen")
MANIFEST_CSV = HERE / "sfx_manifest.csv"

_spec = importlib.util.spec_from_file_location("ep01_make_sfx", EP01 / "make_sfx.py")
m1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m1)
SR = m1.SR
secs, ctrl, sos, fade, place = m1.secs, m1.ctrl, m1.sos_filter, m1.fade, m1.place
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
    print(f"  {p.name:40s} {len(y) / SR:6.1f}s {L:6.1f} LUFS peak {pk:5.1f}")


def modes(t, freqs, decays, amps, rng=None, detune=0.0):
    x = np.zeros_like(t)
    for f, d, a in zip(freqs, decays, amps):
        if rng is not None and detune:
            f *= 1 + rng.normal(0, detune)
        x += a * np.sin(2 * np.pi * f * t + (rng.uniform(0, 6) if rng is not None else 0)) * np.exp(-t / d)
    return x


def pan(x, p):
    th = (p + 1) * np.pi / 4
    return np.stack([x * np.cos(th), x * np.sin(th)], 1) * np.sqrt(2)


# ----------------------------------------------------------------------------- wind (thickens with altitude)
WIND = {  # name: preset (same fields as episode 01's WIND_PRESETS), seed
    "bc":     (dict(base=0.22, drift=0.08, rate=3.5, amp=(0.12, 0.35), body=(160, 400), whistle=0.10, hiss=0.30, rumble=0.60, flutter=0.05), 2201),
    "slope":  (dict(base=0.30, drift=0.10, rate=5.0, amp=(0.25, 0.60), body=(200, 500), whistle=0.30, hiss=0.45, rumble=0.80, flutter=0.15), 2202),
    "high":   (dict(base=0.45, drift=0.12, rate=7.0, amp=(0.30, 0.70), body=(230, 600), whistle=0.70, hiss=0.70, rumble=1.00, flutter=0.35), 2203),
    "summit": (dict(base=0.62, drift=0.12, rate=8.0, amp=(0.25, 0.65), body=(260, 680), whistle=0.95, hiss=0.85, rumble=1.05, flutter=0.50), 2204),
    "close":  (dict(base=0.20, drift=0.07, rate=2.5, amp=(0.10, 0.30), body=(150, 380), whistle=0.18, hiss=0.25, rumble=0.55, flutter=0.00), 2205),
}


def fam_wind():
    for name, (p, seed) in WIND.items():
        x = m1.wind(75, np.random.default_rng(seed), p)
        write(f"wind_{name}_01", x, "wind", f"ep02 altitude wind '{name}', seamless 75 s loop", seed, loop=True)


# ----------------------------------------------------------------------------- radio (the motif)
def static_burst(n, rng, grit=4.0):
    return m1.radio_band(rng.standard_normal(n), rng, grit)


def click(rng, n_ms=6, hp=1800):
    n = secs(n_ms / 1000)
    t = np.arange(n) / SR
    return sos(rng.standard_normal(n) * np.exp(-t / 0.0015), "highpass", hp, 2) * 0.9


def fam_radio():
    # signal drop: burst 0-0.42 s (stutter + decimation growing), hard cut, digital zero 0.42-0.95, faint re-acquire
    for v in (1, 2):
        seed = 2300 + v
        rng = np.random.default_rng(seed)
        L, cut, back = 1.7, 0.42 + 0.04 * (v - 1), 0.95
        n = secs(L)
        t = np.arange(n) / SR
        x = np.zeros(n)
        nb = secs(cut)
        burst = static_burst(nb, rng, 4.5)
        u = np.arange(nb) / nb
        env = (0.55 + 0.45 * u) * np.minimum(1, np.arange(nb) / secs(0.004))
        gate = np.ones(nb)                                   # stutter: chunks drop out more often toward the cut
        i = 0
        while i < nb:
            ln = secs(rng.uniform(0.012, 0.045))
            if rng.random() < 0.15 + 0.55 * (i / nb):
                gate[i:i + ln] = rng.uniform(0.0, 0.25)
            i += ln + secs(rng.uniform(0.01, 0.03))
        gate = sos(gate, "lowpass", 400, 1)
        hold = np.maximum(1, (1 + 18 * u ** 2).astype(int))   # sample-and-hold decimation grows
        idx = (np.arange(nb) // hold) * hold
        crushed = burst[idx]
        crushed = np.round(crushed * (64 - 56 * u)) / (64 - 56 * u)
        het = 0.18 * np.sin(2 * np.pi * np.cumsum(1900 - 1300 * u) / SR)
        x[:nb] = (crushed * env * gate + het * env) * 0.9
        x[: secs(0.006)] += click(rng)[: secs(0.006)]
        x[nb - secs(0.002): nb] *= np.linspace(1, 0, secs(0.002))
        x[nb:secs(back)] = 0.0
        nr = n - secs(back)
        tr = np.arange(nr) / SR
        re = static_burst(nr, rng, 1.5) * 0.06 * np.sin(np.pi * np.clip(tr / (L - back), 0, 1)) ** 2
        x[secs(back):] = re
        st = np.stack([x, 0.9 * x + 0.1 * np.roll(x, 17)], 1)
        write(f"radio_signal_drop_{v:02d}", st, "radio",
              f"signal drop: static burst with stutter and decimation, HARD CUT at {cut:.2f} s to digital zero until {back:.2f} s, "
              f"faint re-acquire after [sync=0.0 cut={cut:.2f} back={back:.2f}]", seed, mode="oneshot")
    # hard crackle: dense crackle + squelch burst, sharp attack, abrupt close
    seed = 2310
    rng = np.random.default_rng(seed)
    L = 0.85
    n = secs(L)
    t = np.arange(n) / SR
    imp = np.zeros(n)
    k = rng.poisson(420 * L)
    imp[rng.integers(0, n, k)] = rng.exponential(1.0, k) * rng.choice([-1, 1], k)
    crack = m1.radio_band(imp * 6 + 0.25 * rng.standard_normal(n), rng, 5.0)
    env = np.minimum(1, t / 0.003) * (0.45 + 0.55 * np.exp(-t / 0.12)) * np.clip((L - t) / 0.01, 0, 1)
    x = crack * env
    x[: secs(0.006)] += click(rng, 6, 1200)[: secs(0.006)] * 1.4
    write("radio_crackle_hard_01", np.stack([x, x], 1), "radio", "hard radio crackle burst, sharp attack, abrupt squelch close [sync=0.0]", seed, mode="oneshot")
    # distant transmissions: static bed + keyed bursts of unintelligible formant babble, far away
    seed = 2320
    rng = np.random.default_rng(seed)
    L = 45.0
    n = secs(L + 3)
    bed = static_burst(n, rng, 1.2) * 0.05
    voice = np.zeros(n)
    VOW = [(730, 1090, 2440), (270, 2290, 3010), (530, 1840, 2480), (570, 840, 2410), (440, 1020, 2240), (300, 870, 2240)]
    tt = rng.uniform(0.5, 2.0)
    keys = []
    while tt < L - 2:
        d = rng.uniform(2.0, 5.0)
        i0, m = secs(tt), secs(d)
        tm = np.arange(m) / SR
        f0 = rng.uniform(95, 140) * (1 + 0.12 * np.sin(2 * np.pi * rng.uniform(0.2, 0.5) * tm + rng.uniform(0, 6))) * (1 - 0.1 * tm / d)
        ph = np.cumsum(f0) / SR
        src = (np.mod(ph, 1.0) < 0.12).astype(float) * 1.0 + 0.04 * rng.standard_normal(m)   # glottal-ish pulses
        syl = np.zeros(m)
        out = np.zeros(m)
        s = 0.0
        while s < d:
            sd = rng.uniform(0.14, 0.26)
            a, b = secs(s), min(m, secs(s + sd))
            w = np.sin(np.linspace(0, np.pi, b - a)) ** 1.2 * rng.uniform(0.4, 1.0) * (rng.random() > 0.12)
            syl[a:b] = w
            F = VOW[rng.integers(len(VOW))]
            seg = np.zeros(b - a)
            for fk, bw in zip(F, (90, 120, 160)):
                seg += sos(src[a:b], "bandpass", [max(80, fk - bw), fk + bw], 2)
            out[a:b] = seg * w
            s += sd
        out = m1.radio_band(out, rng, 3.0) * 0.6 + static_burst(m, rng, 2.0) * 0.12
        out *= np.minimum(1, tm / 0.01) * np.clip((d - tm) / 0.02, 0, 1)
        out[: secs(0.006)] += click(rng)[: secs(0.006)] * 0.8
        voice[i0:i0 + m] += out[: n - i0]
        keys.append(round(tt, 1))
        tt += d + rng.uniform(4.0, 9.0)
    x = bed + voice
    x = sos(x, "lowpass", 2600, 2)
    ir = m1.reverb_ir(1.8, rng, hf_decay=2.5, predelay=0.03)
    st = 0.45 * np.stack([x, x], 1) + 0.9 * m1.convolve_st(x, ir)[:n]
    st = m1.loop_xfade(st, secs(L), secs(3))
    write("radio_transmission_distant_01", st, "radio",
          f"distant keyed transmissions across camp: static + unintelligible synthetic formant babble (no words), reverb, 45 s loop; keys at {keys}", seed, loop=True)


# ----------------------------------------------------------------------------- foley
def crampon_step(rng, weight=1.0):
    n = secs(0.45)
    t = np.arange(n) / SR
    x = sos(rng.standard_normal(n), "lowpass", rng.uniform(700, 1100), 2) * np.exp(-t / 0.025) * 0.9      # sole on hard snow
    x += np.sin(2 * np.pi * rng.uniform(70, 95) * t) * np.minimum(1, t / 0.002) * np.exp(-t / 0.035) * 0.6
    pts = np.zeros(n)
    for _ in range(rng.integers(8, 13)):                                                                  # crampon points bite
        at = secs(rng.uniform(0.002, 0.04))
        m = secs(0.03)
        tm = np.arange(m) / SR
        tink = modes(tm, rng.uniform(3500, 9000, 3), rng.uniform(0.002, 0.008, 3), rng.uniform(0.2, 0.6, 3), rng)
        pts[at:at + m] += tink[: n - at] * rng.uniform(0.3, 1.0)
    crunch = np.zeros(n)
    k = rng.poisson(250 * 0.12)
    crunch[secs(0.004) + rng.integers(0, secs(0.12), k)] = rng.exponential(1.0, k) * rng.choice([-1, 1], k)
    crunch = sos(crunch, "bandpass", [1500, 6500], 2) * 3.0
    scrape = sos(rng.standard_normal(n), "bandpass", [2200, 7500], 2) * np.exp(-np.maximum(0, t - 0.05) / 0.03) * (t > 0.05) * 0.25
    return (x + 0.7 * pts + crunch + scrape) * weight


def walk(rng, L, period=(1.1, 1.6), walkers=1, spread=0.5):
    buf = np.zeros((secs(L + 3), 2))
    for wk in range(walkers):
        tt = rng.uniform(0, period[1])
        p = (wk - (walkers - 1) / 2) * spread / max(1, walkers - 1) * 2 if walkers > 1 else 0.0
        far = 1.0 if wk == 0 else rng.uniform(0.35, 0.7)
        while tt < L:
            s = crampon_step(rng, far * rng.uniform(0.75, 1.05))
            if far < 1:
                s = sos(s, "lowpass", 5000, 2)
            place(buf, pan(s, np.clip(p + rng.normal(0, 0.05), -1, 1)), tt)
            tt += rng.uniform(*period)
    return m1.wrap_tail(buf, secs(L))


def rope_zip(rng, d):
    n = secs(d + 0.6)
    t = np.arange(n) / SR
    speed = np.clip(np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.7 + 0.15 * rng.standard_normal(1), 0, None)
    speed = sos(speed + 0.2 * sos(rng.standard_normal(n), "lowpass", 8, 1) * (t < d), "lowpass", 20, 1)
    braid = 1 + 0.6 * np.sin(2 * np.pi * np.cumsum(30 + 50 * speed) / SR)                              # braid texture
    fr = sos(rng.standard_normal(n), "bandpass", [700, 5200], 2) * speed * braid * (t < d + 0.05)
    clk = np.zeros(n)
    for at, a in ((0.0, 1.0), (d + rng.uniform(0.0, 0.08), 0.6)):
        i = secs(at)
        m = secs(0.35)
        tm = np.arange(m) / SR
        ring = modes(tm, [2150, 3870, 5210, 7400], [0.12, 0.08, 0.05, 0.03], [0.5, 0.35, 0.25, 0.15], rng, 0.02)
        ring[: secs(0.002)] += rng.standard_normal(secs(0.002)) * 0.8
        clk[i:i + m] += ring[: n - i] * a
    return fr * 0.8 + clk


def gate_click(rng):
    n = secs(0.3)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for at, a in ((0.0, 1.0), (rng.uniform(0.018, 0.032), 0.55)):
        i = secs(at)
        tm = t[: n - i]
        c = sos(rng.standard_normal(len(tm)) * np.exp(-tm / 0.0012), "highpass", 2000, 2)
        c += modes(tm, rng.uniform([2600, 4300, 6600], [3000, 4900, 7200]), [0.09, 0.06, 0.035], [0.35, 0.25, 0.15], rng)
        x[i:] += c * a
    return x


def binding(rng):
    n = secs(0.9)
    t = np.arange(n) / SR
    x = np.zeros(n)
    toe = sos(rng.standard_normal(n), "bandpass", [300, 1500], 2) * np.exp(-t / 0.03) * 0.8                 # toe pins engage
    toe += np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.04) * 0.4
    x += toe
    for at, a in ((0.23, 1.0), (0.252, 0.7)):                                                               # heel latch snaps
        i = secs(at)
        tm = t[: n - i]
        s = sos(rng.standard_normal(len(tm)) * np.exp(-tm / 0.0015), "highpass", 1200, 2) * 1.2
        s += modes(tm, [1820, 3310, 5480, 7900], [0.12, 0.08, 0.05, 0.03], [0.5, 0.35, 0.22, 0.1], rng, 0.01)
        s += np.sin(2 * np.pi * 120 * tm) * np.exp(-tm / 0.05) * 0.7                                         # ski on snow
        x[i:] += s * a
    crunch = sos(rng.standard_normal(n), "bandpass", [900, 5000], 2) * np.exp(-np.abs(t - 0.24) / 0.05) * 0.25
    return x + crunch


def shovel(rng, L=7.0):
    n = secs(L)
    x = np.zeros(n)
    tt = 0.2
    while tt < L - 1.2:
        m = secs(1.0)
        tm = np.arange(m) / SR
        scr = sos(rng.standard_normal(m), "bandpass", [1000, 5000], 2) * np.sin(np.pi * np.clip(tm / 0.32, 0, 1)) * (tm < 0.32)
        cr = np.zeros(m)
        k = rng.poisson(60)
        cr[rng.integers(0, secs(0.3), k)] = rng.exponential(1, k) * rng.choice([-1, 1], k)
        cr = sos(cr, "bandpass", [600, 4000], 2) * 2
        throw = sos(rng.standard_normal(m), "lowpass", 900, 2) * np.exp(-np.abs(tm - 0.55) / 0.08) * 0.5
        land = sos(rng.standard_normal(m), "lowpass", 500, 2) * np.exp(-np.maximum(0, tm - 0.8) / 0.06) * (tm > 0.8) * 0.6
        seg = scr * 0.6 + cr + throw + land
        x[secs(tt):secs(tt) + m] += seg[: n - secs(tt)] * rng.uniform(0.7, 1.0)
        tt += rng.uniform(1.4, 2.1)
    return x


def fam_foley():
    seed = 2400
    rng = np.random.default_rng(seed)
    write("crampons_walk_slow_01", walk(rng, 40.0, (1.2, 1.8), 1), "foley",
          "synthesised crampons on hard snow/ice, one climber at altitude pace (~40 steps/min), 40 s loop", seed, loop=True)
    rng = np.random.default_rng(seed + 1)
    write("crampons_walk_group_01", walk(rng, 40.0, (1.0, 1.6), 4, 0.6), "foley",
          "synthesised crampons, four climbers staggered and panned (rope team), 40 s loop", seed + 1, loop=True)
    for v, d in enumerate((0.9, 1.3, 1.7), 1):
        rng = np.random.default_rng(seed + 10 + v)
        write(f"rope_carabiner_{v:02d}", np.stack([rope_zip(rng, d)] * 2, 1), "foley",
              f"rope running through a carabiner, {d:.1f} s pull, clink at start and settle [sync=0.0]", seed + 10 + v, mode="oneshot")
    for v in (1, 2, 3):
        rng = np.random.default_rng(seed + 20 + v)
        write(f"carabiner_click_{v:02d}", np.stack([gate_click(rng)] * 2, 1), "foley", "carabiner gate snap + close [sync=0.0]", seed + 20 + v, mode="oneshot")
    for v in (1, 2):
        rng = np.random.default_rng(seed + 30 + v)
        write(f"ski_binding_{v:02d}", np.stack([binding(rng)] * 2, 1), "foley",
              "ski boot clicks into a touring binding: toe pins, heel latch snap at 0.23 s [sync=0.23]", seed + 30 + v, mode="oneshot")
    rng = np.random.default_rng(seed + 40)
    x = shovel(rng)
    write("shovel_snow_01", np.stack([x, 0.9 * x + 0.1 * np.roll(x, 23)], 1), "foley", "avalanche shovel digging snow, ~4 scoops, 7 s", seed + 40, mode="oneshot")


# ----------------------------------------------------------------------------- pulse
def fam_pulse():
    seed = 2500
    rng = np.random.default_rng(seed)
    ir = m1.reverb_ir(1.2, rng, hf_decay=3.0)
    dur = 115.0
    buf = np.zeros((secs(dur) + secs(4), 2))
    t = 0.0
    while t < dur:
        u = t / dur
        bpm = 50 + 16 * u ** 1.6
        g = 10 ** ((-14 + 14 * u ** 1.3) / 20)
        h = m1.heartbeat(rng, g * (1 - 0.05 * rng.random()))
        place(buf, np.concatenate([np.stack([h, h], 1), np.zeros((len(ir) - 1, 2))]) + 0.15 * m1.convolve_st(h, ir), t)
        t += 60.0 / bpm
    x = sos(buf[: secs(dur + 2)], "lowpass", 900, 2)
    write("pulse_build_01", x, "pulse", "heartbeat-like low pulse building 50 -> 66 bpm and -14 -> 0 dB over 115 s (summit morning)", seed, mode="oneshot")


# ----------------------------------------------------------------------------- stings
def fam_sting():
    # title: reverse bowed-metal swell (1.2 s) -> sub hit on D -> cold high harmonics on D ringing out
    seed = 2600
    rng = np.random.default_rng(seed)
    hit, L = 1.2, 6.5
    n = secs(L)
    t = np.arange(n) / SR
    x = np.zeros((n, 2))
    m = secs(3.0)
    tm = np.arange(m) / SR
    bowed = modes(tm, [587.3 * 1.0, 587.3 * 2.76, 587.3 * 5.40, 880 * 1.0], [1.4, 0.9, 0.6, 1.2], [0.5, 0.3, 0.15, 0.3], rng, 0.003)
    bowed *= np.minimum(1, tm / 0.05)
    wet = m1.convolve_st(bowed, m1.reverb_ir(2.5, rng, hf_decay=1.8, predelay=0.0))[:m]
    rev = (wet[::-1] * np.linspace(0, 1, m)[:, None] ** 2)[-secs(hit):]
    x[:secs(hit)] += rev / (np.max(np.abs(rev)) + 1e-9) * 0.5
    i = secs(hit)
    th = t[: n - i]
    f = 36.71 + (72 - 36.71) * np.exp(-th / 0.09)
    sub = m1.softclip(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, th / 0.003) * np.exp(-th / 1.3) * 1.4, 1.5)
    thud = sos(rng.standard_normal(len(th)) * np.exp(-th / 0.03), "lowpass", 300, 2)
    harm = np.zeros((len(th), 2))
    for fq, dcy, a, p in ((1174.7, 3.6, 0.20, -0.4), (1760.0, 3.0, 0.14, 0.35), (2349.3, 2.4, 0.09, -0.2), (2637.0, 2.0, 0.07, 0.5)):
        tone = np.sin(2 * np.pi * fq * (1 + rng.normal(0, 0.0006)) * th) * (1 + 0.15 * np.sin(2 * np.pi * rng.uniform(0.3, 0.8) * th))
        harm += pan(tone * np.minimum(1, th / 0.02) * np.exp(-th / dcy) * a, p)
    body = np.stack([sub + thud * 0.8] * 2, 1) + harm
    body += 0.25 * m1.convolve_st(body.mean(1), m1.reverb_ir(3.5, rng, hf_decay=2.5))[: len(th)]
    x[i:] += body
    write("sting_title_01", fade(x, 0.0, 0.8), "sting", f"title sting: reverse bowed-metal swell, sub hit on D, cold D/A harmonics ring 4 s [sync={hit}]", seed, mode="oneshot")
    # split map: two slab cracks (left, then right 0.14 s later, lower and duller), sub, low D drone tail
    seed = 2610
    rng = np.random.default_rng(seed)
    hit, L = 0.6, 6.0
    n = secs(L)
    t = np.arange(n) / SR
    x = np.zeros((n, 2))
    m = secs(1.5)
    tm = np.arange(m) / SR
    pre = sos(rng.standard_normal(m), "bandpass", [300, 3000], 2) * np.exp(-tm / 0.25)
    pre = m1.convolve_st(pre, m1.reverb_ir(1.5, rng, hf_decay=1.6, predelay=0.0))[:m][::-1]
    pre = pre[-secs(hit):] * np.linspace(0, 1, secs(hit))[:, None] ** 3
    x[:secs(hit)] += pre / (np.max(np.abs(pre)) + 1e-9) * 0.35
    for dt, p, lp, a in ((0.0, -0.65, 6000, 1.0), (0.14, 0.65, 1800, 0.7)):
        i = secs(hit + dt)
        th = t[: n - i]
        crack = sos(rng.standard_normal(len(th)) * np.exp(-th / 0.008), "bandpass", [200, lp], 2) * 1.6
        whumpf = np.sin(2 * np.pi * (60 + 40 * np.exp(-th / 0.05)) * th) * np.minimum(1, th / 0.004) * np.exp(-th / 0.15) * 0.8
        hitx = crack + whumpf
        x[i:] += pan(hitx, p) * a + 0.3 * m1.convolve_st(hitx, m1.reverb_ir(2.5, rng, hf_decay=2.0))[: len(th)] * a
    i = secs(hit)
    th = t[: n - i]
    sub = m1.softclip(np.sin(2 * np.pi * np.cumsum(36.71 + 30 * np.exp(-th / 0.12)) / SR) * np.exp(-th / 1.6) * 1.3, 1.4)
    drone = (np.sin(2 * np.pi * 73.42 * th) + 0.5 * np.sin(2 * np.pi * 110.0 * th)) * np.minimum(1, th / 0.6) * np.exp(-th / 2.5) * 0.25
    x[i:] += np.stack([sub + drone] * 2, 1)
    write("sting_split_01", fade(x, 0.0, 1.0), "sting", f"split-map sting: two slab cracks L then R (+0.14 s), sub hit, low D tail [sync={hit}]", seed, mode="oneshot")


# ----------------------------------------------------------------------------- rumble
def fam_rumble():
    seed = 2700
    rng = np.random.default_rng(seed)
    L = 14.0
    n = secs(L)
    t = np.arange(n) / SR
    env = np.clip(t / 2.5, 0, 1) ** 1.5 * np.where(t < 6.5, 1.0, np.exp(-(t - 6.5) / 2.8))
    chans = []
    for c in range(2):
        lo = sos(rng.standard_normal(n), "lowpass", 120, 4) * 3.0
        mid = sos(rng.standard_normal(n), "bandpass", [200, 900], 2) * 0.35
        hiss = sos(rng.standard_normal(n), "highpass", 3000, 2) * 0.05 * np.clip((t - 3.0) / 3.0, 0, 1)
        mod = 1 + 0.35 * sos(rng.standard_normal(n), "lowpass", 3, 1) * 30
        chans.append((lo + mid) * env * np.clip(mod, 0.3, 2.0) + hiss * env)
    x = np.stack(chans, 1)
    x = sos(x, "lowpass", 2500, 2)
    x += 0.4 * m1.convolve_st(x.mean(1), m1.reverb_ir(3.0, rng, hf_decay=2.5))[:n]
    write("avalanche_rumble_distant_01", fade(x, 0.3, 2.0), "rumble", "distant avalanche rumble, rises over 2.5 s, no crack (far away), 14 s [sync=0.0]", seed, mode="oneshot")


FAMILIES = {"wind": fam_wind, "radio": fam_radio, "foley": fam_foley, "pulse": fam_pulse, "sting": fam_sting, "rumble": fam_rumble}


def main(argv):
    want = [a for a in argv if not a.startswith("-")] or list(FAMILIES)
    for name in want:
        print(f"[{name}]")
        FAMILIES[name]()
    rows = {r["file"]: r for r in (csv.DictReader(open(MANIFEST_CSV)) if MANIFEST_CSV.exists() else [])}
    rows.update({r["file"]: r for r in MANIFEST})
    rows = [r for k, r in sorted(rows.items()) if (GEN / Path(k).name).exists()]
    with open(MANIFEST_CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(MANIFEST[0].keys()))
        w.writeheader()
        w.writerows(rows)
    tot = sum(p.stat().st_size for p in GEN.glob("*.flac"))
    print(f"library: {len(list(GEN.glob('*.flac')))} files, {tot / 1e6:.1f} MB")


if __name__ == "__main__":
    main(sys.argv[1:])
