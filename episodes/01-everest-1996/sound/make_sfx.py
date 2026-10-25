"""Procedural SFX library for Decision Altitude (channel-owned, generated in code, seeded).

    PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python
    $PY make_sfx.py                 # everything -> sfx/gen/*.flac + sfx/gen/manifest.csv
    $PY make_sfx.py wind tick       # only the families whose name starts with these words
    $PY make_sfx.py --list          # list families

Every sound is 48 kHz stereo FLAC (16-bit, TPDF dither). Beds and loops are normalised to
-23 LUFS integrated; one-shots (ticks, squelches, impacts, risers) to -1 dBFS sample peak, so
the gain column in cue_sheet.csv is comparable between files. Loops are seamless: noise beds
are generated longer and cross-faded tail-into-head; tonal parts use integer cycles per loop.

Techniques: time-varying spectral shaping of white noise (STFT multiply, random phase is
preserved), smooth random control curves (PCHIP through random points), gust envelopes,
independent noise per channel blended with a common source (stereo decorrelation), damped
modal synthesis (ticks), additive band-limited oscillators with slow beating (drones/pads),
and a synthetic stereo reverb (decaying filtered noise IR).
"""
import csv
import sys
from pathlib import Path

import numpy as np
import pyloudnorm as pyln
import soundfile as sf
from scipy import signal
from scipy.interpolate import PchipInterpolator

SR = 48000
HERE = Path(__file__).resolve().parent
OUT = HERE / "sfx" / "gen"
BED_LUFS = -23.0
ONESHOT_PEAK_DB = -1.0
MANIFEST = []


# ----------------------------------------------------------------------------- helpers
def secs(n):
    return int(round(n * SR))


def ctrl(n, rate_hz, rng, lo=0.0, hi=1.0):
    """Smooth random control curve of n samples, new random point every 1/rate_hz s."""
    npts = max(4, int(n / SR * rate_hz) + 4)
    pts = rng.uniform(lo, hi, npts)
    xp = np.linspace(0, n, npts)
    return PchipInterpolator(xp, pts)(np.arange(n)).astype(np.float32)


def ctrl_frames(nfr, frame_rate, rate_hz, rng, lo=0.0, hi=1.0):
    npts = max(4, int(nfr / frame_rate * rate_hz) + 4)
    pts = rng.uniform(lo, hi, npts)
    return PchipInterpolator(np.linspace(0, nfr, npts), pts)(np.arange(nfr))


def raised(n, kind="in"):
    w = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, max(n, 1)))
    return w if kind == "in" else w[::-1]


def gust_curve(nfr, frame_rate, rng, base=0.3, drift=0.15, rate_per_min=4.0, amp=(0.3, 0.7),
               attack=(0.8, 3.0), hold=(0.0, 2.0), decay=(2.0, 6.0)):
    """Wind intensity per STFT frame: drifting base + random gust events."""
    dur = nfr / frame_rate
    I = base + drift * (ctrl_frames(nfr, frame_rate, 0.08, rng, -1, 1))
    t = 0.0
    while True:
        t += rng.exponential(60.0 / rate_per_min)
        if t >= dur:
            break
        a, h, d = rng.uniform(*attack), rng.uniform(*hold), rng.uniform(*decay)
        A = rng.uniform(*amp)
        i0 = int(t * frame_rate)
        shape = np.concatenate([raised(int(a * frame_rate), "in"), np.ones(int(h * frame_rate)),
                                raised(int(d * frame_rate), "out") ** 1.5])
        i1 = min(nfr, i0 + len(shape))
        I[i0:i1] += A * shape[: i1 - i0]
    return np.clip(I, 0.0, None)


def softclip(x, drive=1.0):
    return np.tanh(drive * x) / np.tanh(drive)


def sos_filter(x, kind, f, order=4):
    sos = signal.butter(order, f, btype=kind, fs=SR, output="sos")
    return signal.sosfilt(sos, x, axis=0)


def periodic_filter(x, kind, f, order=4):
    """Filter a loop as if it repeated forever (tile 3x, keep the middle): no seam click."""
    n = len(x)
    return sos_filter(np.concatenate([x, x, x]), kind, f, order)[n:2 * n]


def reverb_ir(seconds, rng, hf_decay=2.5, predelay=0.012, density_lp=9000):
    """Stereo IR: exponentially decaying noise, highs decay hf_decay x faster (RT60 = seconds)."""
    n = secs(seconds)
    t = np.arange(n) / SR
    out = np.zeros((n, 2), np.float32)
    for c in range(2):
        nz = rng.standard_normal(n)
        lo = sos_filter(nz, "lowpass", 1800, 2)
        hi = nz - lo
        env_lo = np.exp(-6.9 * t / seconds)
        env_hi = np.exp(-6.9 * hf_decay * t / seconds)
        ir = lo * env_lo + 0.6 * hi * env_hi
        ir = sos_filter(ir, "lowpass", density_lp, 2)
        pd = secs(predelay + 0.004 * c)
        ir = np.concatenate([np.zeros(pd), ir])[:n]
        out[:, c] = ir
    return out / np.sqrt(np.sum(out ** 2) / 2)


def convolve_st(x, ir):
    """x mono (n,) or stereo (n,2) with stereo IR -> stereo, length n + len(ir) - 1."""
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    return np.stack([signal.fftconvolve(x[:, c], ir[:, c]) for c in range(2)], 1)


def loop_xfade(x, n_loop, n_x):
    """x has n_loop + n_x samples; cross-fade the tail into the head (equal power)."""
    out = x[:n_loop].copy()
    w = np.sin(np.linspace(0, np.pi / 2, n_x))[:, None] if x.ndim == 2 else np.sin(np.linspace(0, np.pi / 2, n_x))
    out[:n_x] = x[:n_x] * w + x[n_loop:n_loop + n_x] * np.cos(np.arcsin(np.clip(w, 0, 1)))
    return out


def wrap_tail(buf, n_loop):
    """Fold anything past n_loop back onto the start (for event-based loops)."""
    out = buf[:n_loop].copy()
    k = n_loop
    while k < len(buf):
        seg = buf[k:k + n_loop]
        out[:len(seg)] += seg
        k += n_loop
    return out


def stft_shape(noises, gain_fn, nfft=8192, hop=2048):
    """noises: list of mono white-noise arrays (same length). gain_fn(f, t, X_list) -> output
    complex spectrum. Returns time signal of the same length."""
    n = len(noises[0])
    Xs = []
    for x in noises:
        f, t, X = signal.stft(x.astype(np.float32), SR, nperseg=nfft, noverlap=nfft - hop, boundary="zeros")
        Xs.append(X.astype(np.complex64))
    Y = gain_fn(f, t, Xs)
    _, y = signal.istft(Y, SR, nperseg=nfft, noverlap=nfft - hop, boundary=True)
    return y[:n].astype(np.float32)


def lufs(x):
    meter = pyln.Meter(SR)
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    return meter.integrated_loudness(x.astype(np.float64))


def norm_lufs(x, target=BED_LUFS):
    L = lufs(x)
    y = x * 10 ** ((target - L) / 20)
    pk = np.max(np.abs(y))
    if pk > 0.89:  # keep headroom on very peaky beds
        y *= 0.89 / pk
    return y


def norm_peak(x, db=ONESHOT_PEAK_DB):
    return x * (10 ** (db / 20) / max(1e-9, np.max(np.abs(x))))


def fade(x, fin=0.0, fout=0.0):
    x = x.copy()
    if fin > 0:
        n = secs(fin)
        x[:n] *= raised(n, "in")[:, None] if x.ndim == 2 else raised(n, "in")
    if fout > 0:
        n = secs(fout)
        x[-n:] *= raised(n, "out")[:, None] if x.ndim == 2 else raised(n, "out")
    return x


def write(name, x, family, desc, seed, loop=False, mode="bed"):
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    x = norm_lufs(x) if mode == "bed" else norm_peak(x)
    rng = np.random.default_rng(12345)
    d = (rng.random(x.shape) - rng.random(x.shape)) / 32768.0  # TPDF dither, 16-bit
    y = np.clip(x + d, -1, 1).astype(np.float32)
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / f"{name}.flac"
    sf.write(p, y, SR, subtype="PCM_16")
    L = lufs(y) if len(y) > SR * 0.5 else float("nan")
    pk = 20 * np.log10(np.max(np.abs(y)) + 1e-12)
    MANIFEST.append(dict(file=f"sfx/gen/{p.name}", family=family, seconds=f"{len(y) / SR:.2f}",
                         lufs_i=f"{L:.1f}", peak_dbfs=f"{pk:.1f}", loop="yes" if loop else "no",
                         seed=seed, description=desc))
    print(f"  {p.name:42s} {len(y) / SR:6.1f}s  {L:6.1f} LUFS  peak {pk:5.1f} dBFS")


# ----------------------------------------------------------------------------- wind
WIND_PRESETS = {
    #            base drift gust/min gust amp     body Hz (calm..max)  whistle  hiss  rumble flutter
    "calm":  dict(base=0.18, drift=0.08, rate=3.0, amp=(0.10, 0.30), body=(170, 420), whistle=0.12, hiss=0.25, rumble=0.6, flutter=0.0),
    "gusty": dict(base=0.32, drift=0.12, rate=6.0, amp=(0.30, 0.75), body=(210, 540), whistle=0.45, hiss=0.5, rumble=0.9, flutter=0.25),
    "storm": dict(base=0.78, drift=0.12, rate=9.0, amp=(0.20, 0.60), body=(250, 640), whistle=1.0, hiss=0.9, rumble=1.2, flutter=0.6),
    "silence": dict(base=0.10, drift=0.05, rate=1.5, amp=(0.04, 0.12), body=(160, 300), whistle=0.0, hiss=0.0, rumble=0.7, flutter=0.0),
}


def wind(seconds, rng, p, intensity_override=None, loop=True):
    n_x = secs(6.0) if loop else 0
    n = secs(seconds) + n_x
    nfft, hop = 8192, 1024
    nfr = n // hop + 1 + 8
    fr = SR / hop
    I = gust_curve(nfr, fr, rng, base=p["base"], drift=p["drift"], rate_per_min=p["rate"], amp=p["amp"])
    if intensity_override is not None:
        I = intensity_override(nfr, fr, I)
    # whistle resonances: centre freq drifts slowly and rises with intensity
    n_res = 4
    res_f = [ctrl_frames(nfr, fr, 0.05, rng, 420, 1250) for _ in range(n_res)]
    res_w = [rng.uniform(5, 16) for _ in range(n_res)]
    res_gate = [np.clip(ctrl_frames(nfr, fr, 0.12, rng, -0.6, 1.0), 0, 1) for _ in range(n_res)]
    flutter = ctrl_frames(nfr, fr, 7.0, rng, -1, 1)
    noise = [rng.standard_normal(n) for _ in range(3)]  # common, L, R
    chans = []
    for ch in range(2):
        # gust moves across the image: small delay + independent wobble per channel
        lag = int(rng.uniform(0.0, 0.18) * fr)
        Ic = np.roll(I, lag if ch else 0) * (1 + 0.12 * ctrl_frames(nfr, fr, 0.3, rng, -1, 1))
        Ic = np.clip(Ic, 0, None)

        def gain(f, t, Xs, Ic=Ic, ch=ch):
            T = Xs[0].shape[1]
            Iv = Ic[:T][None, :]
            ff = f[:, None]
            lf = np.log2(np.maximum(ff, 10.0))
            fc = p["body"][0] + (p["body"][1] - p["body"][0]) * np.clip(Iv, 0, 1.3)
            body = np.exp(-0.5 * ((lf - np.log2(fc)) / 1.5) ** 2) * (Iv ** 1.5)
            fl = 1 + p["flutter"] * flutter[:T][None, :] * np.clip(Iv - 0.3, 0, 1)
            rumble = p["rumble"] / (1 + (ff / 140.0) ** 2.5) * (Iv ** 2) * fl
            hiss = p["hiss"] * 0.18 * (1 / (1 + (2600.0 / np.maximum(ff, 1)) ** 4)) * (Iv ** 2.2) * fl
            whistle = np.zeros_like(body)
            if p["whistle"] > 0:
                for k in range(n_res):
                    fk = res_f[k][:T] * (0.85 + 0.35 * np.clip(Ic[:T], 0, 1.3))
                    amp = p["whistle"] * 1.1 * (np.clip(Ic[:T] - 0.35, 0, None) ** 1.6) * res_gate[k][:T]
                    whistle += amp[None, :] * np.exp(-0.5 * ((ff - fk[None, :]) / res_w[k]) ** 2)
            hc = 1 / (1 + (ff / 11000.0) ** 6)  # air absorption
            pow_ = (body ** 2 + rumble ** 2 + hiss ** 2) * hc
            G_dif = np.sqrt(pow_).astype(np.float32)
            G_wh = whistle.astype(np.float32)
            Xc, Xi = Xs[0], Xs[1 + ch]
            # low end shares a common source (centred), highs are decorrelated (wide)
            wc = (1 / (1 + (ff / 250.0) ** 2)).astype(np.float32)
            Xmix = np.sqrt(0.55 * wc) * Xc + np.sqrt(1 - 0.55 * wc) * Xi
            return G_dif * Xmix + G_wh * Xi

        chans.append(stft_shape(noise, gain, nfft, hop))
    x = np.stack(chans, 1)
    x = sos_filter(x, "highpass", 22, 2)
    return loop_xfade(x, secs(seconds), n_x) if loop else x[: secs(seconds)]


def fam_wind():
    for kind, nvar in (("calm", 2), ("gusty", 2), ("storm", 2)):
        for v in range(1, nvar + 1):
            seed = 100 + 10 * list(WIND_PRESETS).index(kind) + v
            rng = np.random.default_rng(seed)
            x = wind(75, rng, WIND_PRESETS[kind])
            write(f"wind_{kind}_{v:02d}", x, "wind", f"{kind} high-mountain wind, seamless 75 s loop", seed, loop=True)
    for v in range(1, 3):
        seed = 150 + v
        rng = np.random.default_rng(seed)

        def dying(nfr, fr, I):
            t = np.arange(nfr) / nfr
            env = np.clip(1 - t * 1.08, 0, 1) ** 1.7  # storm -> nothing over ~92% of the file
            return I * env * 1.25 + 0.003

        x = wind(80, rng, WIND_PRESETS["storm"], dying, loop=False)
        x = fade(x, 0.5, 6.0)
        write(f"wind_dying_{v:02d}", x, "wind", "storm wind dying away to near silence, 80 s, not a loop", seed)


def fam_silence():
    seed = 160
    rng = np.random.default_rng(seed)
    n = secs(60) + secs(4)
    pink = []
    for c in range(2):
        w = rng.standard_normal(n)
        b, a = [0.049922035, -0.095993537, 0.050612699, -0.004408786], [1, -2.494956002, 2.017265875, -0.522189400]
        x = signal.lfilter(b, a, w)
        x = sos_filter(x, "lowpass", 1400, 2)
        x = sos_filter(x, "highpass", 35, 2)
        x *= 1 + 0.08 * ctrl(n, 0.1, rng, -1, 1)
        pink.append(x)
    x = loop_xfade(np.stack(pink, 1), secs(60), secs(4))
    write("roomtone_01", x, "room", "neutral room tone (dark pink noise, no hum), 60 s loop", seed, loop=True)
    for v in range(1, 3):
        seed = 170 + v
        x = wind(60, np.random.default_rng(seed), WIND_PRESETS["silence"])
        x = periodic_filter(x, "lowpass", 900, 2)  # no tonal, no high content: "tinnitus-free" air
        write(f"altitude_silence_{v:02d}", x, "room", "high-altitude near-silence: faint low air movement only, 60 s loop", seed, loop=True)


# ----------------------------------------------------------------------------- radio
def radio_band(x, rng, grit=2.0):
    x = sos_filter(x, "bandpass", [380, 2900], 4)
    x = softclip(x / (np.max(np.abs(x)) + 1e-9) * grit, 1.0)
    return sos_filter(x, "bandpass", [300, 3400], 2)


def fam_radio():
    seed = 200
    rng = np.random.default_rng(seed)
    for v in range(1, 5):
        # key-up: short click + rising burst of static that settles into a quiet carrier
        d = rng.uniform(0.18, 0.32)
        n = secs(d + 0.25)
        t = np.arange(n) / SR
        nz = rng.standard_normal(n)
        env = np.minimum(1, t / 0.006) * (0.25 + 0.75 * np.exp(-np.maximum(0, t - 0.02) / (d * 0.35)))
        env *= np.clip((d + 0.25 - t) / 0.05, 0, 1)
        x = radio_band(nz * env, rng, 3.0) * env
        click = np.zeros(n)
        click[secs(0.002)] = 1.0
        click = sos_filter(click, "bandpass", [900, 4500], 2) * 6
        x = x + click
        st = np.stack([x, np.roll(x, 7) * 0.96], 1)
        write(f"radio_squelch_open_{v:02d}", fade(st, 0, 0.03), "radio", "radio key-up: click + static burst", seed, mode="oneshot")
    for v in range(1, 5):
        # squelch tail: the 'kssshh' when the far end un-keys
        d = rng.uniform(0.22, 0.45)
        n = secs(d + 0.05)
        t = np.arange(n) / SR
        nz = rng.standard_normal(n)
        env = np.minimum(1, t / 0.003) * np.exp(-t / (d * 0.45))
        x = radio_band(nz, rng, 4.0) * env
        click = np.zeros(n)
        click[secs(d * rng.uniform(0.7, 0.95))] = 0.6
        x += sos_filter(click, "bandpass", [700, 3000], 2) * 4
        st = np.stack([x, np.roll(x, 5) * 0.95], 1)
        write(f"radio_squelch_close_{v:02d}", fade(st, 0, 0.02), "radio", "radio squelch tail on un-key", seed, mode="oneshot")
    for v in range(1, 3):
        s2 = 210 + v
        r2 = np.random.default_rng(s2)
        L = 30
        n = secs(L + 3)
        chans = []
        for c in range(2):
            nz = r2.standard_normal(n)
            fadeamp = 0.55 + 0.45 * ctrl(n, 3.0, r2, -1, 1)  # multipath flutter
            base = radio_band(nz, r2, 1.6) * fadeamp
            imp = np.zeros(n)
            k = r2.poisson(6 * (L + 3))
            imp[r2.integers(0, n, k)] = r2.exponential(1.0, k) * r2.choice([-1, 1], k)
            crack = sos_filter(imp, "bandpass", [600, 5000], 2) * 0.9
            chans.append(base + crack)
        x = np.stack(chans, 1)
        x[:, 1] = 0.7 * x[:, 1] + 0.3 * x[:, 0]
        x = loop_xfade(x, secs(L), secs(3))
        write(f"radio_static_bed_{v:02d}", x, "radio", "radio static bed (band-limited hiss, flutter, light crackle), 30 s loop", s2, loop=True)
    for v in range(1, 4):
        s3 = 220 + v
        r3 = np.random.default_rng(s3)
        L = r3.uniform(6, 10)
        n = secs(L)
        imp = np.zeros(n)
        t = 0.2
        while t < L - 0.5:
            bl = r3.uniform(0.15, 1.2)
            rate = r3.uniform(40, 180)
            k = r3.poisson(rate * bl)
            pos = secs(t) + r3.integers(0, secs(bl), k)
            imp[pos] += r3.exponential(1.0, k) * r3.choice([-1, 1], k)
            t += bl + r3.exponential(0.8)
        crack = sos_filter(imp, "bandpass", [500, 6000], 2)
        burst_env = np.convolve(np.abs(imp) > 0, np.ones(secs(0.08)) / secs(0.08), "same")
        hiss = radio_band(r3.standard_normal(n), r3, 2.0) * np.clip(burst_env * 4, 0, 1) * 0.25
        x = crack + hiss
        st = np.stack([x, np.roll(x, 11)], 1)
        write(f"radio_crackle_bursts_{v:02d}", fade(st, 0.01, 0.1), "radio", "intermittent radio crackle bursts", s3, mode="oneshot")


# ----------------------------------------------------------------------------- clock tick (signature)
def tick_one(rng, pitch=1.0, weight=1.0, stop=False):
    n = secs(0.45)
    t = np.arange(n) / SR
    click = rng.standard_normal(n) * np.exp(-t / 0.0007)
    click = sos_filter(click, "highpass", 1800, 2) * 0.9
    modes = [(162, 0.050, 1.0), (391, 0.030, 0.55), (1093, 0.013, 0.42), (2620, 0.006, 0.30), (4870, 0.0028, 0.18)]
    body = np.zeros(n)
    for f, tau, a in modes:
        ph = rng.uniform(0, 2 * np.pi)
        body += a * np.sin(2 * np.pi * f * pitch * t + ph) * np.exp(-t / (tau * (1.25 if stop else 1)))
    body *= np.minimum(1, t / 0.0004)
    fsub = 62 * pitch * (1 + 0.25 * np.exp(-t / 0.01))
    sub = (0.9 if not stop else 1.5) * weight * np.sin(2 * np.pi * np.cumsum(fsub) / SR) * np.exp(-t / (0.055 if not stop else 0.11))
    x = click + 0.55 * body + sub
    x = softclip(x * 0.8, 1.3)
    return x


_TICK_IR = None


def tick_room(x):
    global _TICK_IR
    if _TICK_IR is None:
        _TICK_IR = reverb_ir(0.35, np.random.default_rng(301), hf_decay=2.0, predelay=0.004)
    wet = convolve_st(x, _TICK_IR)
    dry = np.stack([x, x], 1)
    dry = np.concatenate([dry, np.zeros((len(wet) - len(dry), 2))])
    return dry + 0.10 * wet


def place(buf, x, at):
    i = max(0, int(round(at * SR)))
    j = min(len(buf), i + len(x))
    if j > i:
        buf[i:j] += x[: j - i]


def fam_tick():
    seed = 300
    rng = np.random.default_rng(seed)
    singles = []
    for v, (p, w) in enumerate([(1.0, 1.0), (0.94, 0.95), (1.03, 1.05), (0.9, 1.15)], 1):
        x = tick_room(tick_one(rng, p, w))
        singles.append(x)
        write(f"clock_tick_{v:02d}", x[: secs(0.6)], "tick", "single deep mechanical tick (tick/tock variants)", seed, mode="oneshot")
    for bpm in (60, 75, 90):
        beats = {60: 32, 75: 40, 90: 48}[bpm]
        per = 60.0 / bpm
        L = beats * per
        buf = np.zeros((secs(L) + secs(1.0), 2))
        r = np.random.default_rng(310 + bpm)
        for b in range(beats):
            x = tick_room(tick_one(r, 1.0 if b % 2 == 0 else 0.94, 1.0 if b % 2 == 0 else 0.92))
            place(buf, x * (1 - 0.04 * r.random()), b * per + r.normal(0, 0.0007))
        x = wrap_tail(buf, secs(L))
        write(f"clock_tick_loop_{bpm:03d}bpm", x, "tick", f"tick loop {bpm} bpm, {beats} beats, seamless", 310 + bpm, loop=True)
    for v, (dur, b0, b1) in enumerate([(12.0, 60, 190), (20.0, 60, 200), (8.0, 75, 180), (16.0, 90, 210)], 1):
        r = np.random.default_rng(330 + v)
        buf = np.zeros((secs(dur) + secs(2.5), 2))
        t, b = 0.0, 0
        times = []
        while t < dur:
            times.append(t)
            frac = t / dur
            bpm = b0 * (b1 / b0) ** (frac ** 1.6)
            t += 60.0 / bpm
        for k, tt in enumerate(times[:-1]):
            gain = 0.7 + 0.3 * (tt / dur)
            x = tick_room(tick_one(r, 1.0 if k % 2 == 0 else 0.94, 1.0))
            place(buf, x * gain, tt)
        # dead stop: one heavy final tick on the last beat, then nothing
        place(buf, tick_room(tick_one(r, 0.86, 1.3, stop=True)) * 1.05, times[-1])
        x = buf[: secs(times[-1] + 0.6)]
        x = fade(x, 0, 0.12)
        write(f"clock_tick_accel_stop_{v:02d}", x, "tick",
              f"accelerating ticks {b0}->{b1} bpm over {dur:.0f} s, heavy last tick at {times[-1]:.2f} s then dead stop", 330 + v, mode="oneshot")
        MANIFEST[-1]["description"] += f" [stop_at={times[-1]:.3f}]"


# ----------------------------------------------------------------------------- drones / pads / pulse
def osc_saw(f, t, fmax=4000, phase=0.0):
    x = np.zeros_like(t)
    k = 1
    while k * f < fmax and k < 60:
        x += np.sin(2 * np.pi * k * f * t + phase * k) / k * (1 - (k * f / fmax) ** 2)
        k += 1
    return x


def q(f, L):
    """Quantise to integer cycles per loop length."""
    return round(f * L) / L


def fam_drone():
    L = 60.0
    n = secs(L)
    t = np.arange(n) / SR
    for v, (f0, beat) in enumerate([(41.2, 0.35), (36.7, 0.25)], 1):
        seed = 400 + v
        rng = np.random.default_rng(seed)
        f0 = q(f0, L)
        fb = q(f0 + beat, L)
        chans = []
        for c in range(2):
            ph = rng.uniform(0, 2 * np.pi, 8)
            x = 1.0 * np.sin(2 * np.pi * f0 * t + ph[0]) + 0.8 * np.sin(2 * np.pi * fb * t + ph[1])
            x += 0.45 * np.sin(2 * np.pi * q(2 * f0, L) * t + ph[2]) + 0.35 * np.sin(2 * np.pi * q(2 * f0 + 0.21, L) * t + ph[3])
            x += 0.18 * np.sin(2 * np.pi * q(3 * f0 * 1.0007, L) * t + ph[4])
            sw = 0.5 + 0.5 * np.sin(2 * np.pi * (2 / L) * t + ph[5])     # slow swell (2 per loop)
            x = softclip(x * (0.6 + 0.5 * sw), 1.6)                      # harmonics so TV speakers hear it
            saw = osc_saw(q(2 * f0, L), t, 900, ph[6]) + osc_saw(q(2 * f0 + 0.13 + 0.05 * c, L), t, 900, ph[7])
            x = x + 0.12 * saw * (0.4 + 0.6 * (0.5 + 0.5 * np.sin(2 * np.pi * (3 / L) * t + c)))
            chans.append(x)
        x = np.stack(chans, 1)
        # breathing noise band 90-300 Hz (cross-faded so it loops)
        nz = np.stack([rng.standard_normal(n + secs(4)) for _ in range(2)], 1)
        nz = sos_filter(nz, "bandpass", [90, 320], 2)
        nz = loop_xfade(nz, n, secs(4)) * (0.5 + 0.5 * np.sin(2 * np.pi * (1 / L) * t))[:, None]
        x = x / np.max(np.abs(x)) + 0.35 * nz / np.max(np.abs(nz))
        x = periodic_filter(x, "lowpass", 1200, 2)
        x = periodic_filter(x, "highpass", 25, 2)
        write(f"drone_tension_{v:02d}", x, "drone", f"low tension drone, {f0:.1f} Hz with {beat} Hz beating, 60 s loop", seed, loop=True)
    chords = [[36.71, 73.42, 110.0, 146.83, 174.61, 329.63], [29.14, 58.27, 87.31, 138.59, 174.61, 261.63]]
    for v, notes in enumerate(chords, 1):
        seed = 420 + v
        rng = np.random.default_rng(seed)
        chans = []
        for c in range(2):
            x = np.zeros(n)
            for i, f in enumerate(notes):
                for det in (-5, 0, 5):
                    fd = q(f * 2 ** ((det + rng.uniform(-1, 1) + (2 if c else -2)) / 1200), L)
                    amp = (1.0 if i < 2 else 0.6 if i < 5 else 0.25) * (0.8 if det else 1.0)
                    x += amp * osc_saw(fd, t, 2500, rng.uniform(0, 2 * np.pi))
            chans.append(x)
        x = np.stack(chans, 1)
        # slow moving low-pass: STFT gain with cutoff 250..800 Hz (period L/2 -> loops)
        cut = lambda tt: 250 * (800 / 250) ** (0.5 + 0.5 * np.sin(2 * np.pi * (2 / L) * tt - 1.0))
        xs = []
        for c in range(2):
            ext = np.concatenate([x[:, c]] * 3)  # periodic: shape 3 copies, keep the middle
            def g(f, tt, Xs):
                fc = cut(tt)[None, :]
                return (1 / np.sqrt(1 + (f[:, None] / fc) ** 6)).astype(np.float32) * Xs[0]
            xs.append(stft_shape([ext], g, 4096, 1024)[n:2 * n])
        x = np.stack(xs, 1)
        x *= (0.75 + 0.25 * np.sin(2 * np.pi * (1 / L) * t))[:, None]
        write(f"pad_dark_{v:02d}", x, "drone", "dark minor pad, slow filter movement, 60 s loop", seed, loop=True)


def heartbeat(rng, weight=1.0):
    n = secs(0.7)
    t = np.arange(n) / SR
    def thump(f0, f1, tau, a):
        f = f1 + (f0 - f1) * np.exp(-t / 0.03)
        return a * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t / 0.004) * np.exp(-t / tau)
    lub = thump(78, 46, 0.075, 1.0)
    dub = np.roll(thump(92, 54, 0.06, 0.65), secs(0.29))
    dub[: secs(0.29)] = 0
    x = (lub + dub) * weight
    x += 0.05 * sos_filter(rng.standard_normal(n), "lowpass", 400, 2) * (np.exp(-t / 0.05) + np.roll(np.exp(-t / 0.05), secs(0.29)))
    return softclip(x * 1.4, 1.8)


def fam_pulse():
    seed = 440
    rng = np.random.default_rng(seed)
    ir = reverb_ir(1.2, rng, hf_decay=3.0)
    L = 60.0
    per = 60.0 / 55
    buf = np.zeros((secs(L) + secs(3), 2))
    def wet_beat(h):
        return np.concatenate([np.stack([h, h], 1), np.zeros((len(ir) - 1, 2))]) + 0.15 * convolve_st(h, ir)

    for b in range(55):
        place(buf, wet_beat(heartbeat(rng, 1 - 0.05 * rng.random())), b * per)
    x = wrap_tail(buf, secs(L))
    x = sos_filter(x, "lowpass", 900, 2)
    write("pulse_heart_55bpm", x, "pulse", "heartbeat-like low pulse, 55 bpm, 60 s loop", seed, loop=True)
    # slowing: 60 -> 30 bpm and fading, for the hypothermia lens (heart slows to half)
    rng = np.random.default_rng(seed + 1)
    dur = 50.0
    buf = np.zeros((secs(dur) + secs(5), 2))
    t = 0.0
    while t < dur:
        frac = t / dur
        bpm = 60 * (0.5 ** frac)
        h = heartbeat(rng, (1 - 0.6 * frac))
        place(buf, wet_beat(h), t)
        t += 60.0 / bpm
    x = sos_filter(buf[: secs(t + 1.5)], "lowpass", 900, 2)
    write("pulse_heart_slowing", fade(x, 0, 1.0), "pulse", "heartbeat slowing 60 -> 30 bpm and fading over 50 s", seed + 1, mode="oneshot")


# ----------------------------------------------------------------------------- risers / impacts / swells
def fam_riser():
    for v, dur in enumerate((3.0, 5.0, 8.0), 1):
        seed = 500 + v
        rng = np.random.default_rng(seed)
        n = secs(dur)
        t = np.arange(n) / SR
        u = t / dur
        env = (10 ** (-36 * (1 - u) ** 1.5 / 20))
        chans = []
        nz = [rng.standard_normal(n) for _ in range(3)]
        for c in range(2):
            def g(f, tt, Xs, c=c):
                uu = np.clip(tt / dur, 0, 1)[None, :]
                fc = 180 * (7000 / 180) ** (uu ** 1.3)
                bw = 1.6 - 0.9 * uu
                lf = np.log2(np.maximum(f[:, None], 10))
                G = np.exp(-0.5 * ((lf - np.log2(fc)) / bw) ** 2).astype(np.float32)
                return G * (0.5 * Xs[0] + 0.87 * Xs[1 + c])
            sweep = stft_shape(nz, g, 2048, 256)
            fg = 55 * 2 ** (2 * u ** 1.4)
            trem = 0.6 + 0.4 * np.sin(2 * np.pi * np.cumsum(2 + 14 * u ** 2) / SR)
            tone = softclip((np.sin(2 * np.pi * np.cumsum(fg) / SR) + 0.5 * np.sin(2 * np.pi * np.cumsum(fg * 2.003 + c * 0.4) / SR)) * 1.3, 1.5) * trem
            air = sos_filter(nz[1 + c], "highpass", 5000, 2) * u ** 4
            chans.append(sweep / (np.std(sweep) + 1e-9) * 0.25 + 0.35 * tone + 0.6 * air)
        x = np.stack(chans, 1) * env[:, None]
        x = fade(x, 0.05, 0.012)
        write(f"riser_{int(dur):02d}s", x, "riser", f"{dur:.0f} s riser (noise sweep + glide + tremolo), hard end on the beat", seed, mode="oneshot")


def impact(rng, f0=95, f1=32, tau=0.9, soft=False, tail=3.5):
    n = secs(tail + 1)
    t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t / 0.12)
    att = np.minimum(1, t / (0.025 if soft else 0.002))
    sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * att * np.exp(-t / tau)
    sub = softclip(sub * 1.5, 1.4)
    thud = 0 if soft else sos_filter(rng.standard_normal(n) * np.exp(-t / 0.035), "lowpass", 380, 2) * 1.2
    body = sub + thud
    ir = reverb_ir(tail, rng, hf_decay=3.5, predelay=0.02, density_lp=3000)
    wet = convolve_st(body, ir)[:n]
    x = np.stack([body, body], 1) + (0.22 if not soft else 0.35) * wet
    return fade(x, 0, 0.5)


def fam_impact():
    for v, (f0, f1, tau, tail) in enumerate([(95, 32, 0.9, 3.5), (120, 38, 0.7, 3.0), (80, 28, 1.3, 4.5)], 1):
        seed = 520 + v
        x = impact(np.random.default_rng(seed), f0, f1, tau, False, tail)
        write(f"impact_sub_{v:02d}", x, "impact", "sub boom / impact with dark tail", seed, mode="oneshot")
    seed = 530
    x = impact(np.random.default_rng(seed), 70, 30, 1.6, True, 5.0)
    write("impact_soft_01", x, "impact", "soft distant low boom, no transient (for respectful moments)", seed, mode="oneshot")
    for v, dur in enumerate((3.0, 5.0), 1):
        seed = 540 + v
        rng = np.random.default_rng(seed)
        n = secs(0.25)
        t = np.arange(n) / SR
        hit = rng.standard_normal(n) * np.exp(-t / 0.04)
        hit = sos_filter(hit, "bandpass", [120, 6000], 2) + np.sin(2 * np.pi * 70 * t) * np.exp(-t / 0.1)
        ir = reverb_ir(dur + 1.0, rng, hf_decay=1.6, predelay=0.0)
        wet = convolve_st(hit, ir)[: secs(dur)]
        x = wet[::-1]
        x = fade(x, 0.2, 0.03)
        write(f"reverse_swell_{v:02d}", x, "riser", f"{dur:.0f} s reverse reverb swell, peak at the very end", seed, mode="oneshot")


# ----------------------------------------------------------------------------- oxygen / tent
def fam_oxygen():
    seed = 600
    rng = np.random.default_rng(seed)
    L = 30.0
    cycles = []
    while sum(cycles) < L:
        cycles.append(rng.uniform(2.9, 3.6))
    cycles = np.array(cycles[:-1]) if sum(cycles[:-1]) > L - 3.6 else np.array(cycles)
    cycles *= L / cycles.sum()
    buf = np.zeros((secs(L) + secs(4), 2))

    def click(level, fc):
        n = secs(0.03)
        im = np.zeros(n)
        im[1] = 1
        b, a = signal.iirpeak(fc, 12, fs=SR)
        return signal.lfilter(b, a, im) * level

    t0 = 0.0
    for cyc in cycles:
        ins, exs = cyc * 0.42, cyc * 0.45
        n_i, n_e = secs(ins), secs(exs)
        ti = np.arange(n_i) / SR
        env_i = np.minimum(1, ti / 0.06) * np.clip((ins - ti) / 0.15, 0, 1) * (0.8 + 0.2 * np.sin(np.pi * ti / ins))
        hiss = sos_filter(rng.standard_normal(n_i), "bandpass", [1500, 7000], 3) * env_i
        hiss *= 1 + 0.15 * sos_filter(rng.standard_normal(n_i), "lowpass", 30, 2) * 10
        breath_in = sos_filter(rng.standard_normal(n_i), "bandpass", [250, 1300], 2) * env_i * 0.7
        te = np.arange(n_e) / SR
        env_e = np.minimum(1, te / 0.1) * np.exp(-te / (exs * 0.45))
        flap = 1 + 0.6 * np.sin(2 * np.pi * rng.uniform(24, 38) * te)
        breath_out = sos_filter(rng.standard_normal(n_e), "bandpass", [200, 1500], 2) * env_e * flap * 0.9
        seg_i = 0.55 * hiss + breath_in
        ci = click(0.9, rng.uniform(2600, 3400))
        seg_i[: len(ci)] += ci
        ce = click(0.5, rng.uniform(1600, 2100))
        k = secs(t0 + ins + 0.08)
        place(buf, np.stack([seg_i, seg_i * 0.92], 1), t0)
        place(buf, np.stack([breath_out * 0.95, breath_out], 1), t0 + ins + 0.08)
        place(buf, np.stack([ce, ce], 1), t0 + ins + 0.06)
        t0 += cyc
    x = wrap_tail(buf, secs(L))
    write("oxygen_regulator_breath_loop_01", x, "oxygen",
          "synthesised oxygen-mask breathing: demand-valve click + hiss on inhale, valve flutter on exhale, ~19 breaths/min, 30 s loop", seed, loop=True)
    for v in range(1, 4):
        n = secs(0.25)
        x = np.zeros(n)
        x[: secs(0.03)] += click(1.0, 2800 + 300 * v)
        x[secs(0.012):secs(0.012) + secs(0.03)] += click(0.4, 1300 + 200 * v)
        hs = sos_filter(rng.standard_normal(n), "bandpass", [2000, 8000], 2) * np.exp(-np.arange(n) / SR / 0.05) * 0.15
        write(f"oxygen_click_{v:02d}", np.stack([x + hs, x + hs], 1), "oxygen", "regulator / valve click with a short hiss", seed, mode="oneshot")


def fam_tent():
    for v in range(1, 3):
        seed = 650 + v
        rng = np.random.default_rng(seed)
        L = 30.0
        n = secs(L + 3)
        chans = []
        I = ctrl(n, 0.3, rng, 0.2, 1.0)
        for c in range(2):
            out = np.zeros(n)
            t = 0.0
            while t < L + 3 - 0.1:
                i = secs(t)
                inten = I[min(i, n - 1)]
                rate = 4 + 14 * inten
                dur = rng.uniform(0.012, 0.045)
                m = secs(dur)
                tt = np.arange(m) / SR
                burst = rng.standard_normal(m) * np.exp(-tt / (dur * 0.35)) * rng.uniform(0.3, 1.0) * inten
                if rng.random() < 0.06 * inten:  # taut snap
                    burst[: secs(0.003)] += rng.standard_normal(secs(0.003)) * 1.6
                place(out, burst, t)
                t += rng.exponential(1 / rate) + 0.015
            bright = ctrl(n, 2.0, rng, 1800, 5500)
            lo = sos_filter(out, "bandpass", [180, 1600], 2)
            hi = sos_filter(out, "bandpass", [1600, 6000], 2) * (bright / 5500)
            chans.append(lo + 0.7 * hi)
        x = np.stack(chans, 1)
        x[:, 1] = 0.75 * x[:, 1] + 0.25 * x[:, 0]
        x = loop_xfade(x, secs(L), secs(3))
        bed = wind(L, np.random.default_rng(seed + 100), WIND_PRESETS["gusty"])
        x = x / np.sqrt(np.mean(x ** 2)) + 0.5 * bed / np.sqrt(np.mean(bed ** 2))
        write(f"tent_flap_{v:02d}", x, "tent", "synthesised tent fabric flapping in gusty wind (flaps + taut snaps), 30 s loop", seed, loop=True)


def fam_foleygen():
    """Paper map (finger tracing, a few page handlings) and gentle prayer-flag flutter."""
    seed = 700
    rng = np.random.default_rng(seed)
    L = 8.0
    n = secs(L)
    t = np.arange(n) / SR
    env = np.zeros(n)
    tt = 0.3
    while tt < L - 0.8:  # finger strokes: 0.3-1.1 s slides with soft attack
        d = rng.uniform(0.3, 1.1)
        i0, i1 = secs(tt), secs(tt + d)
        env[i0:i1] += np.sin(np.linspace(0, np.pi, i1 - i0)) ** 1.5 * rng.uniform(0.4, 1.0)
        tt += d + rng.uniform(0.15, 0.7)
    slide = sos_filter(rng.standard_normal(n), "bandpass", [900, 7000], 2) * env
    slide *= 1 + 0.4 * sos_filter(rng.standard_normal(n), "lowpass", 40, 2) * 8
    crk = np.zeros(n)
    k = rng.poisson(14 * L)
    crk[rng.integers(0, n, k)] = rng.exponential(1.0, k) * rng.choice([-1, 1], k)
    crk = sos_filter(crk, "bandpass", [1500, 9000], 2) * (0.3 + env)
    # two page handlings (low 'whump' + crinkle burst)
    for at in (rng.uniform(0.5, 2.0), rng.uniform(5.0, 6.5)):
        m = secs(0.5)
        tm = np.arange(m) / SR
        burst = sos_filter(rng.standard_normal(m), "bandpass", [300, 5000], 2) * np.exp(-tm / 0.12) * 1.6
        place(slide, burst, at)
    x = slide + 0.5 * crk
    st = np.stack([x, 0.85 * x + 0.15 * np.roll(x, 31)], 1)
    write("paper_map_01", fade(st, 0.05, 0.3), "foley", "paper map: finger slides, crinkles, two page handlings, 8 s", seed, mode="oneshot")
    seed = 710
    rng = np.random.default_rng(seed)
    L = 30.0
    n = secs(L + 3)
    I = ctrl(n, 0.4, rng, 0.3, 1.0)
    chans = []
    for c in range(2):
        rate = 7 + 6 * I
        ph = np.cumsum(rate) / SR * 2 * np.pi + rng.uniform(0, 6)
        am = (0.5 + 0.5 * np.sin(ph)) ** 3 * I
        nz = sos_filter(rng.standard_normal(n), "bandpass", [350, 4500], 2)
        x = nz * am
        snaps = np.zeros(n)
        k = rng.poisson(0.6 * (L + 3))
        snaps[rng.integers(0, n, k)] = rng.uniform(0.5, 1.2, k)
        x += sos_filter(snaps, "bandpass", [800, 6000], 2) * 2.0
        chans.append(x)
    x = np.stack(chans, 1)
    x[:, 1] = 0.7 * x[:, 1] + 0.3 * x[:, 0]
    x = loop_xfade(x, secs(L), secs(3))
    write("flag_flutter_01", x, "foley", "gentle prayer-flag cloth flutter (7-13 Hz flaps, rare soft snaps), 30 s loop", seed, loop=True)


def fam_ptt():
    """1996 VHF handheld: push-to-talk key and unkey clicks (plastic switch + relay tick through
    the radio band), and brief carrier chirps (heterodyne blip on key-up). No beeps, no voices."""
    seed = 230
    rng = np.random.default_rng(seed)

    def switch(level, fc1, fc2, n_ms=40):
        n = secs(n_ms / 1000)
        t = np.arange(n) / SR
        im = np.zeros(n)
        im[1] = 1.0
        im[secs(rng.uniform(0.003, 0.007))] = rng.uniform(0.4, 0.7)  # double contact
        b1, a1 = signal.iirpeak(fc1, 8, fs=SR)
        b2, a2 = signal.iirpeak(fc2, 5, fs=SR)
        x = signal.lfilter(b1, a1, im) + 0.6 * signal.lfilter(b2, a2, im)
        x += sos_filter(rng.standard_normal(n) * np.exp(-t / 0.002), "highpass", 2500, 2) * 0.15
        return x * level

    for v in range(1, 7):
        k = switch(1.0, rng.uniform(2200, 3200), rng.uniform(4500, 6500))
        # key-up: switch, then 60-120 ms of open-carrier rush rising in
        n = secs(rng.uniform(0.06, 0.12))
        tt = np.arange(n) / SR
        rush = radio_band(rng.standard_normal(n), rng, 2.0) * np.minimum(1, tt / 0.02) * 0.18
        x = np.concatenate([k, rush])
        write(f"radio_ptt_key_{v:02d}", np.stack([x, np.roll(x, 3)], 1), "radio", "push-to-talk key-up click + short carrier rush", seed, mode="oneshot")
    for v in range(1, 7):
        k = switch(0.8, rng.uniform(1800, 2600), rng.uniform(4000, 6000))
        n = secs(rng.uniform(0.12, 0.22))
        tt = np.arange(n) / SR
        tail = radio_band(rng.standard_normal(n), rng, 3.5) * np.exp(-tt / 0.06) * 0.6
        x = np.concatenate([k, tail])
        write(f"radio_ptt_unkey_{v:02d}", fade(np.stack([x, np.roll(x, 4)], 1), 0, 0.01), "radio",
              "unkey click + short squelch tail", seed, mode="oneshot")
    for v in range(1, 4):
        n = secs(rng.uniform(0.06, 0.11))
        tt = np.arange(n) / SR
        f = rng.uniform(900, 1400) + rng.uniform(-300, 300) * tt / tt[-1]
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / tt[-1]) ** 0.5
        x = radio_band(x + 0.15 * rng.standard_normal(n), rng, 1.5)
        write(f"radio_carrier_chirp_{v:02d}", np.stack([x, x], 1), "radio", "brief carrier chirp (heterodyne blip)", seed, mode="oneshot")


def fam_satphone():
    """Base-camp satellite patch: soft two-tone connection beep, and a hollow narrow-band line
    hiss with a faint echo and digital warble. Meant to sit very low."""
    seed = 240
    rng = np.random.default_rng(seed)
    parts = []
    for f, d in ((697.0, 0.11), (0, 0.06), (1209.0, 0.11)):
        n = secs(d)
        tt = np.arange(n) / SR
        parts.append(np.sin(2 * np.pi * f * tt) * np.sin(np.pi * tt / d) ** 0.3 if f else np.zeros(n))
    beep = np.concatenate(parts + [np.zeros(secs(0.3))])
    beep = sos_filter(beep + 0.01 * rng.standard_normal(len(beep)), "bandpass", [300, 3400], 4)
    echo = np.zeros_like(beep)
    dl = secs(0.032)
    echo[dl:] = beep[:-dl] * 0.3
    x = beep + echo
    write("satphone_patch_beep_01", np.stack([x, x], 1), "radio", "satellite patch: soft two-tone connection beep with line echo", seed, mode="oneshot")
    L = 20.0
    n = secs(L + 2)
    chans = []
    for c in range(2):
        nz = sos_filter(rng.standard_normal(n), "bandpass", [300, 3400], 4)
        wob = 1 + 0.25 * ctrl(n, 6.0, rng, -1, 1)          # digital warble
        y = nz * wob
        d = secs(0.031)
        z = y.copy()
        z[d:] += 0.35 * y[:-d]                                 # hollow: comb echo
        drop = np.ones(n)
        for _ in range(rng.integers(2, 5)):                    # brief codec dropouts
            i = rng.integers(0, n - secs(0.1))
            drop[i:i + secs(rng.uniform(0.02, 0.06))] = 0.35
        drop = np.convolve(drop, np.ones(secs(0.005)) / secs(0.005), "same")
        chans.append(z * drop)
    x = np.stack(chans, 1)
    x[:, 1] = 0.8 * x[:, 0] + 0.2 * x[:, 1]
    x = loop_xfade(x, secs(L), secs(2))
    write("satphone_line_hiss_01", x, "radio", "satellite phone line: narrow-band hollow hiss, faint warble and echo, 20 s loop", seed, loop=True)


FAMILIES = {"wind": fam_wind, "silence": fam_silence, "radio": fam_radio, "tick": fam_tick, "drone": fam_drone,
            "pulse": fam_pulse, "riser": fam_riser, "impact": fam_impact, "oxygen": fam_oxygen, "tent": fam_tent, "foleygen": fam_foleygen, "ptt": fam_ptt, "satphone": fam_satphone}


def main(argv):
    if "--list" in argv:
        print(" ".join(FAMILIES))
        return
    want = [a for a in argv if not a.startswith("-")] or list(FAMILIES)
    man = OUT / "manifest.csv"
    for name in want:
        print(f"[{name}]")
        FAMILIES[name]()
    rows = {r["file"]: r for r in (csv.DictReader(open(man)) if man.exists() else [])}
    rows.update({r["file"]: r for r in MANIFEST})
    rows = [r for k, r in sorted(rows.items()) if (HERE / k).exists()]
    with open(man, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(MANIFEST[0].keys()))
        w.writeheader()
        w.writerows(rows)
    tot = sum(p.stat().st_size for p in OUT.glob("*.flac"))
    print(f"library: {len(list(OUT.glob('*.flac')))} files, {tot / 1e6:.1f} MB")


if __name__ == "__main__":
    main(sys.argv[1:])
