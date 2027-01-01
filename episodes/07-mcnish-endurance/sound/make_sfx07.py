"""Episode 07 effects, made in code (seeded, owned by the channel): ice wind, the haul, the hammer, the ship's timbers, the sea.
    $PY -I make_sfx07.py        -> bulk/sfx_gen/*.flac (48 kHz stereo, not in git), sfx_manifest.csv
Nothing here is or imitates a recording of the real event. Method and helpers from episode 06.
"""
import csv
from pathlib import Path
import numpy as np, soundfile as sf
from scipy import signal

SR = 48000
HERE = Path(__file__).resolve().parent
OUT = HERE / "bulk" / "sfx_gen"; OUT.mkdir(parents=True, exist_ok=True)
MAN = []


def flt(x, kind, f, o=2): return signal.sosfilt(signal.butter(o, f, kind, fs=SR, output="sos"), x, axis=0)
def nz(r, n): return r.standard_normal((n, 2))
def T(d): return np.arange(int(d * SR)) / SR
def unit(x): return x / (x.std() + 1e-9)


def slow(r, n, hz, lo, hi):
    """A slow random curve between lo and hi."""
    k = max(4, int(n / SR * hz) + 3); x = np.linspace(0, k - 1, n); i = x.astype(int); f = x - i; v = np.append(r.uniform(lo, hi, k), 0)
    return (v[i] + (v[i + 1] - v[i]) * (3 * f * f - 2 * f ** 3))[:, None]


def events(n, at, kernels, gains):
    y = np.zeros((n, 2))
    for i, (t, g) in enumerate(zip(at, gains)):
        k = kernels[i % len(kernels)]; a = int(t * SR); b = min(n, a + len(k))
        if 0 <= a < b: y[a:b] += k[: b - a] * g
    return y


def seamless(x, xf=2.0):
    """Crossfade the end into the start, so the file loops."""
    k = int(xf * SR); w = np.linspace(0, 1, k)[:, None]; y = x[:-k].copy(); y[:k] = x[:k] * np.sqrt(w) + x[-k:] * np.sqrt(1 - w); return y


def write(name, x, desc, peak=-6.0):
    x = np.asarray(x, float); x = x if x.ndim == 2 else np.repeat(x[:, None], 2, 1)
    x = x * 10 ** (peak / 20) / (np.abs(x).max() + 1e-9); sf.write(OUT / f"{name}.flac", x, SR, subtype="PCM_24")
    MAN.append((f"{name}.flac", round(len(x) / SR, 2), round(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9), 1), desc))


def wind(seed, d, body, howl, gust):
    """Broad low body, plus a few narrow bands that rise and fall with the gusts (the howl)."""
    r = np.random.default_rng(seed); n = int(d * SR); g = slow(r, n, gust, .25, 1) ** 1.6
    y = unit(flt(nz(r, n), "band", body)) * (.35 + .65 * g)
    for f in howl: y += unit(flt(nz(r, n), "band", [f * .93, f * 1.07])) * .38 * slow(r, n, gust * 1.3, 0, 1) ** 2 * (.3 + .7 * g)
    return y + unit(flt(nz(r, n), "band", [2500, 7000])) * .07 * g ** 2


def sea(seed, d, period, hiss):
    """Open water: a deep body, and swells that pass with a wash on top."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; y = unit(flt(nz(r, n), "low", 190)) * slow(r, n, .3, .45, 1)
    at = np.cumsum(r.uniform(.75, 1.25, int(d / period) + 4)) * period - period
    for c in at:
        u = t - c; env = np.where(u < 0, np.exp(u / (period * .16)), np.exp(-u / (period * .3))) * r.uniform(.5, 1); p = r.uniform(.3, .7)
        y += (unit(flt(nz(r, n), "band", [220, 1500])) * .8 + unit(flt(nz(r, n), "band", [1500, 6500])) * hiss) * env[:, None] * [1.3 * (1 - p), 1.3 * p]
    return y


def knock(r, modes, d, noise, band):
    t = T(d); y = sum(np.sin(2 * np.pi * f * t) * a * np.exp(-t / tau) for f, a, tau in modes)[:, None] * [1, .93]
    return y + flt(nz(r, len(t)), "band", band) * np.exp(-t / noise)[:, None] * .55


def groan(seed, d, f0, drop, rate):
    """Loaded wood: a stick-slip creak low in the hull, pitched down as it gives."""
    r = np.random.default_rng(seed); t = T(d); n = len(t)
    f = rate * (1 + .5 * slow(r, n, 2.2, -1, 1)[:, 0]) * np.exp(-t * drop); ph = np.cumsum(f) / SR; at = np.searchsorted(ph, np.arange(1, int(ph[-1]))) / SR
    k = [knock(r, [(f0 * m * r.uniform(.97, 1.03), a, tau) for m, a, tau in ((1, 1, .05), (2.3, .6, .03), (4.1, .3, .015), (7.2, .12, .008))], .25, .004, [300, 2600]) for _ in range(5)]
    y = events(n, at, k, r.uniform(.4, 1, len(at))) * (np.sin(np.pi * t / d) ** .8)[:, None]
    y = y + signal.fftconvolve(y, flt(nz(r, int(.9 * SR)), "band", [90, 900]) * np.exp(-T(.9) / .22)[:, None] * .03, axes=0)[:n]  # the hold around it
    return y


def main():
    write("wind_ice_01", seamless(wind(701, 42, [90, 620], (310, 470, 760), .22)), "wind over open ice, loop")
    write("wind_sea_01", seamless(wind(702, 42, [70, 900], (260, 420, 640, 980), .4)), "a gale in the rigging, loop")
    write("sea_open_01", seamless(sea(703, 42, 6.5, .35)), "the open sea from a small boat, loop")
    write("surf_01", seamless(sea(704, 42, 8.5, .6)), "surf on a stony beach, loop")
    # the big wave: a low roar that climbs for six seconds, breaks at 6.0, and drains
    r = np.random.default_rng(705); t = T(17); n = len(t); up = np.clip(t / 6, 0, 1); rise, fall = up ** 3, np.where(t < 6, 0, np.exp(-(t - 6) / 2.6))
    y = unit(flt(nz(r, n), "low", 120, 3)) * (rise * 1.1 + fall * 1.5)[:, None] + unit(flt(nz(r, n), "band", [120, 700])) * (rise ** 2 * .7 + fall * 1.2)[:, None]
    att = np.where(t < 6, 0, 1 - np.exp(-(t - 6) / .05)); y += unit(flt(nz(r, n), "band", [700, 7500])) * (att * (np.exp(-np.maximum(t - 6, 0) / .9) + .25 * np.exp(-np.maximum(t - 6, 0) / 4)) + up ** 8 * .12 * (t < 6))[:, None] * (.7 + .3 * slow(r, n, 9, 0, 1))
    y += (np.sin(2 * np.pi * (38 * t + 6 * np.exp(-np.maximum(t - 6, 0) / .2))) * np.where(t < 6, 0, np.exp(-(t - 6) / .5)) * 3)[:, None]
    y = np.tanh(1.5 * y / np.sqrt((y[6 * SR:int(6.8 * SR)] ** 2).mean()))  # dense, so that it has weight and not only a peak
    write("big_wave_01", y * np.clip((17 - t) / 3, 0, 1)[:, None], "the wave: low roar, breaks at 6.0 s, drains", -1.5)
    # the haul: runners grind in pulls, boots in crusted snow around them
    r = np.random.default_rng(710); n = 20 * SR; t = np.arange(n) / SR; pull = np.clip(np.sin(2 * np.pi * t / 2.0 - .6), 0, 1) ** .6
    gr = [flt(nz(r, int(.02 * SR)), "band", [f, f * 2.6]) * np.exp(-T(.02) / .004)[:, None] for f in (500, 800, 1200, 1900)]; at = np.sort(r.uniform(0, 19.9, 5200)); at = at[pull[(at * SR).astype(int)] > r.random(len(at))]
    y = unit(flt(nz(r, n), "band", [90, 420])) * pull[:, None] * .5 + events(n, at, gr, r.gamma(1.3, .35, len(at))) * .7
    st = []
    for _ in range(6):  # one boot: crust breaks, snow packs
        m = int(.3 * SR); u = np.arange(m) / SR; cr = np.sort(r.beta(1.4, 2.6, 60) * .22); p = r.uniform(.25, .75)
        st.append((events(m, cr, [flt(nz(r, 300), "band", [1200, 6000]) * np.exp(-np.arange(300) / 60)[:, None]], r.gamma(1.5, .3, 60)) + flt(nz(r, m), "band", [150, 900]) * (np.sin(np.pi * np.clip(u / .26, 0, 1)) ** 2)[:, None] * .35) * [2 * (1 - p), 2 * p])
    at = np.concatenate([np.arange(a, 19.7, .5) for a in (.05, .17, .31, .43)]); at = np.clip(at + r.normal(0, .03, len(at)), 0, 19.6)
    write("haul_01", y + events(n, at, st, r.uniform(.3, .8, len(at))), "a boat on a sledge dragged in pulls, boots in crusted snow, 20 s loop")
    at = np.arange(.1, 9.6, .62); at = np.sort(np.concatenate([at, at + .24])) + r.normal(0, .02, 2 * len(at)); write("steps_snow_01", events(10 * SR, at, st, r.uniform(.5, .9, len(at))), "two men walking slowly in snow")
    r = np.random.default_rng(712); m = int(1.1 * SR); u = np.arange(m) / SR
    y = flt(nz(r, m), "band", [70, 420]) * np.exp(-u / .05)[:, None] * 1.5 + (np.sin(2 * np.pi * (75 * u)) * np.exp(-u / .05))[:, None] + events(m, .06 + np.sort(r.exponential(.12, 40)), st, r.uniform(.05, .25, 40)); write("rope_fall_01", y, "a heavy rope lands in snow")
    # THE HAMMER: iron on a nail in thick wood; each strike a little higher as the nail goes home
    for k in range(4):
        r = np.random.default_rng(720 + k); q = 1 + .035 * k
        y = knock(r, [(118, 1.1, .05), (245 * q, .9, .045), (410 * q, .6, .03), (905 * q, .35, .016), (2650 * q, .22, .05), (4180 * q, .12, .03)], .9, .0025, [600, 9000])
        w = np.zeros((int(.9 * SR), 2)); w[::] = flt(nz(r, len(w)), "band", [120, 1400]) * np.exp(-T(.9) / .13)[:, None]; write(f"hammer_0{k + 1}", y + signal.fftconvolve(y, w * .012, axes=0)[:len(y)], "one hammer blow on a nail in thick wood")
    r = np.random.default_rng(726); t = T(3.4); n = len(t); s = np.zeros(n)
    for c, a in ((0, 1), (.62, .6), (1.15, 1), (1.77, .6), (2.3, 1)): s += np.clip(np.sin(np.pi * np.clip((t - c) / .5, 0, 1)), 0, 1) ** .7 * a
    teeth = signal.sawtooth(2 * np.pi * np.cumsum(55 + 60 * np.clip(s, 0, 1)) / SR) * .5 + .5; write("saw_01", flt(nz(r, n), "band", [700, 5200]) * (s * (.35 + .65 * teeth))[:, None] + flt(nz(r, n), "band", [180, 600]) * s[:, None] * .5, "a hand saw in a plank, five strokes")
    for k, a in enumerate(((3.6, 62, .25, 26), (2.8, 84, .4, 34), (4.4, 48, .15, 19))): write(f"timber_0{k + 1}", groan(730 + k, *a), "a ship's timbers under load")
    r = np.random.default_rng(735); m = int(2.4 * SR); u = np.arange(m) / SR; k = [flt(nz(r, 700), "band", [f, f * 3]) * np.exp(-np.arange(700) / 130)[:, None] for f in (700, 1100, 1800)]
    at = np.concatenate([[.02, .05, .11], .2 + np.sort(r.exponential(.4, 26))]); y = events(m, at, k, np.concatenate([[1, .8, .9], r.uniform(.05, .4, 26)])) + (np.sin(2 * np.pi * (58 * u + 3 * np.exp(-u / .05))) * np.exp(-u / .22) * 1.3)[:, None]
    write("ice_crack_01", y + flt(nz(r, m), "band", [80, 500]) * np.exp(-u / .5)[:, None] * .25, "sea ice splits")
    for k in range(3):  # axe on ice
        r = np.random.default_rng(740 + k); m = int(.7 * SR); sh = [(np.sin(2 * np.pi * f * T(.06)) * np.exp(-T(.06) / .01))[:, None] * [p, 1 - p] for f, p in zip(r.uniform(2200, 6500, 8), r.uniform(.2, .8, 8))]
        write(f"chip_0{k + 1}", events(m, [0], [knock(r, [(160, .8, .03), (520, .6, .02), (1900, .5, .012), (3400, .35, .01)], .3, .005, [900, 9000])], [1]) + events(m, .03 + np.sort(r.exponential(.09, 18)), sh, r.uniform(.05, .3, 18)), "an axe chips ice")
    r = np.random.default_rng(745); n = 16 * SR; fl = []
    for _ in range(6):
        m = int(r.uniform(.12, .3) * SR); u = np.arange(m) / SR; fl.append((flt(nz(r, m), "band", [140, 1900]) * (np.sin(np.pi * u / u[-1]) ** .5 * np.exp(-u / .07))[:, None]))
    at = np.sort(r.uniform(0, 15.6, 62)); write("canvas_01", events(n, at, fl, r.gamma(1.6, .3, 62)), "wet canvas snapping in wind, loop")
    r = np.random.default_rng(748); t = T(1.9); n = len(t); e = sum(np.sin(np.pi * np.clip((t - c) / .42, 0, 1)) ** .6 for c in (0, .6, 1.2)); f = 620 + 240 * e + 40 * slow(r, n, 14, -1, 1)[:, 0]
    write("screw_01", flt((signal.sawtooth(2 * np.pi * np.cumsum(f) / SR) * (r.random(n) > .5))[:, None] * [1, .9], "band", [500, 4200]) * e[:, None] * .5 + flt(nz(r, n), "band", [1500, 5000]) * e[:, None] * .12, "a screw driven through thick leather, three turns")
    r = np.random.default_rng(750); t = T(24); n = len(t); y = sum(np.sin(2 * np.pi * (f * t + .15 * np.sin(2 * np.pi * .17 * t + f))) * a for f, a in ((146.83, 1), (147.1, .8), (293.9, .3), (440.2, .08)))
    write("one_note_01", (y * np.clip(t / 4, 0, 1) * np.clip((24 - t) / 5, 0, 1))[:, None] * (1 + .15 * slow(r, n, .3, -1, 1)), "one held low note (D), for the three who died")
    with open(HERE / "sfx_manifest.csv", "w", newline="", encoding="utf8") as fh:
        w = csv.writer(fh); w.writerow(["file", "seconds", "rms_db", "what"]); w.writerows(MAN)
    print(len(MAN), "files"); print("\n".join(f"{a} {b}s rms {c}" for a, b, c, _ in MAN))


main()
