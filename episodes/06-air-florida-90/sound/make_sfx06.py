"""Episode 06 effects, made in code (seeded, owned by the channel): rotor, river, ice, jet, column shaker, phone, splashes.
    $PY -I make_sfx06.py        -> bulk/sfx_gen/*.flac (48 kHz stereo, not in git), sfx_manifest.csv
Nothing here is or imitates a recording of the real event: no real warning sound, radio call or voice.
"""
import csv
from pathlib import Path
import numpy as np, soundfile as sf
from scipy import signal

SR = 48000
HERE = Path(__file__).resolve().parent
OUT = HERE / "bulk" / "sfx_gen"; OUT.mkdir(parents=True, exist_ok=True)
MAN = []


def flt(x, kind, f, o=2):
    return signal.sosfilt(signal.butter(o, f, kind, fs=SR, output="sos"), x, axis=0)


def nz(r, n): return r.standard_normal((n, 2))


def slow(r, n, hz, lo, hi):
    """A slow random curve between lo and hi."""
    k = max(4, int(n / SR * hz) + 3)
    return np.interp(np.linspace(0, k - 1, n), np.arange(k), r.uniform(lo, hi, k))[:, None]


def events(n, at, kernels, gains):
    y = np.zeros((n, 2))
    for i, (t, g) in enumerate(zip(at, gains)):
        k = kernels[i % len(kernels)]; a = int(t * SR); b = min(n, a + len(k))
        if 0 <= a < b: y[a:b] += k[: b - a] * g
    return y


def write(name, x, desc, peak=-6.0):
    x = np.asarray(x, float); x = x if x.ndim == 2 else np.repeat(x[:, None], 2, 1)
    x = x * 10 ** (peak / 20) / (np.abs(x).max() + 1e-9)
    sf.write(OUT / f"{name}.flac", x, SR, subtype="PCM_24")
    MAN.append((f"{name}.flac", round(len(x) / SR, 2), round(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9), 1), desc))


def blade(r, bright):
    n = int(.12 * SR); t = np.arange(n) / SR
    thump = np.sin(2 * np.pi * (62 * t + 18 * np.exp(-t / .02) * .02)) * np.exp(-t / .032)
    air = flt(nz(r, n), "band", [180, 1500 if bright else 500]) * (np.exp(-t / .018) * (1 - np.exp(-t / .002)))[:, None]
    return thump[:, None] * [1, .92] + air * (1.1 if bright else .5)


def rotor(seed, dur, bright, rate=None):
    """Two-blade light helicopter: about 13 blade passes a second, turbine hiss behind."""
    r = np.random.default_rng(seed); n = int(dur * SR)
    rt = np.full(n, 13.1) if rate is None else rate(np.arange(n) / SR)
    ph = np.cumsum(rt) / SR; at = np.searchsorted(ph, np.arange(1, int(ph[-1]))) / SR
    y = events(n, at + r.normal(0, .0012, len(at)), [blade(r, bright) for _ in range(6)], r.uniform(.85, 1.1, len(at)) * (np.interp(at, np.arange(n) / SR, rt) / 13.1) ** .7)
    t = np.arange(n) / SR
    y += flt(nz(r, n), "band", [900, 4200]) * (.05 if bright else .008) * (rt / 13.1)[:, None] ** 2
    y += (np.sin(2 * np.pi * np.cumsum(rt / 13.1 * 172) / SR) * .03)[:, None]
    y *= 1 + .12 * np.sin(2 * np.pi * .23 * t + 1)[:, None]
    return y if bright else flt(y, "low", 420)


def main():
    write("rotor_near_01", rotor(601, 24, True), "helicopter close, loop")
    write("rotor_far_01", rotor(602, 24, False), "helicopter far off, loop")
    write("rotor_start_01", rotor(603, 9, True, lambda t: 1.6 + 11.5 * np.clip(t / 6.5, 0, 1) ** 1.6), "rotor starting to turn")
    r = np.random.default_rng(610); n = 30 * SR
    # river: slow lapping between slabs, small bubbles
    lap = flt(nz(r, n), "band", [160, 900]) * slow(r, n, 1.4, .1, 1) ** 2 + flt(nz(r, n), "band", [900, 3200]) * slow(r, n, 2.2, 0, .5) ** 3
    bub = []
    for _ in range(14):
        m = int(r.uniform(.03, .08) * SR); t = np.arange(m) / SR; f = r.uniform(420, 1300)
        b = np.sin(2 * np.pi * (f * t + f * 2.5 * t * t)) * np.exp(-t / (m / SR / 4)); p = r.uniform(.25, .75); bub.append(np.stack([b * (1 - p), b * p], 1))
    at = np.sort(r.uniform(0, 29.5, 70)); lap = lap / lap.std() * .1 + events(n, at, bub, r.uniform(.04, .22, 70))
    write("river_ice_01", lap, "dark water lapping between ice slabs, loop")
    for k in range(3):  # ice groan
        r = np.random.default_rng(620 + k); m = int(2.6 * SR); t = np.arange(m) / SR
        f = (170 - 25 * k) * np.exp(-t * .55) + 6 * np.sin(2 * np.pi * 3.1 * t); s = signal.sawtooth(2 * np.pi * np.cumsum(f) / SR) * (r.random(m) > .3)
        y = flt(s[:, None] * [1, .8], "band", [110, 1100]) * (np.sin(np.pi * np.clip(t / 2.6, 0, 1)) ** 1.5 * (.4 + .6 * slow(r, m, 9, 0, 1)[:, 0]))[:, None]
        write(f"ice_groan_0{k + 1}", y, "ice moving")
    for k, (d, w) in enumerate(((1.1, 1.0), (1.4, 1.5), (.8, .5))):
        r = np.random.default_rng(630 + k); m = int((d + .8) * SR); t = np.arange(m) / SR
        y = flt(nz(r, m), "band", [280, 5200]) * (np.exp(-t / (.13 * d)) + .25 * np.exp(-((t - .28) / .12) ** 2))[:, None]
        y += (np.sin(2 * np.pi * (70 * t + 2 * np.exp(-t / .03))) * np.exp(-t / .07) * 1.6 * w)[:, None]
        y += events(m, .15 + np.sort(r.exponential(.25, 26)), bub, r.uniform(.05, .3, 26)); write(f"splash_0{k + 1}", y, "something drops into cold water")
    r = np.random.default_rng(640); m = 8 * SR
    write("underwater_01", flt(nz(r, m), "low", 240, 4) * slow(r, m, 1, .5, 1) * 3 + events(m, np.sort(r.uniform(0, 7.5, 60)), bub, r.uniform(.02, .12, 60)), "under the surface")
    # jet
    r = np.random.default_rng(650); n = 30 * SR; t = np.arange(n) / SR
    ro = flt(nz(r, n), "low", 700, 1) * 1.0 + flt(nz(r, n), "band", [35, 130]) * 2.2 + flt(nz(r, n), "band", [1500, 5000]) * .10
    wh = sum(np.sin(2 * np.pi * (f * t + .6 * np.sin(2 * np.pi * .3 * t + f))) * a for f, a in ((1180, .02), (1186, .018), (2360, .008), (196, .05)))
    write("jet_roar_01", ro / ro.std() * .16 * slow(r, n, .8, .85, 1) + wh[:, None], "old narrow jet at power, heard from the cabin, loop")
    r = np.random.default_rng(651); m = int(.16 * SR); t = np.arange(m) / SR
    th = [np.sin(2 * np.pi * f * t)[:, None] * np.exp(-t / .03)[:, None] * [1, .9] + flt(nz(r, m), "band", [80, 700]) * np.exp(-t / .02)[:, None] * .6 for f in (58, 66, 51)]
    iv = 1.1 * np.exp(-np.arange(140) * .035) + .16; at = np.cumsum(iv); at = at[at < 39]
    write("runway_bumps_01", events(40 * SR, at, th, r.uniform(.5, 1, len(at))), "wheels over runway joints, getting faster")
    r = np.random.default_rng(655); m = int(.045 * SR); t = np.arange(m) / SR
    ks = [sum(np.sin(2 * np.pi * f * r.uniform(.97, 1.03) * t) * a * np.exp(-t / d) for f, a, d in ((140, 1, .018), (430, .7, .012), (1150, .35, .007), (2600, .15, .004)))[:, None] * [1, .95] for _ in range(7)]
    at = np.arange(0, 11.9, 1 / 23.0); write("column_shake_01", events(12 * SR, at + r.normal(0, .002, len(at)) + .003, ks, r.uniform(.7, 1, len(at))), "the control column shaking (made, not the real warning)")
    # small things
    r = np.random.default_rng(660); m = int(4.6 * SR); t = np.arange(m) / SR; ring = np.zeros(m)
    for s in np.arange(0, 1.7, 1 / 22):
        k = t >= s; u = t[k] - s; g = 1 if int(round(s * 22)) % 2 else 0
        ring[k] += sum(np.sin(2 * np.pi * f * u) * a for f, a in (((1430, 1), (2890, .5), (4610, .2)) if g else ((1180, 1), (2410, .5), (3920, .2)))) * np.exp(-u / .22) * .3
    write("phone_ring_01", ring, "desk phone with a bell, one ring")
    r = np.random.default_rng(661); m = int(.03 * SR); t = np.arange(m) / SR
    fl = [(flt(nz(r, m), "band", [700, 5200]) * np.exp(-t / .003)[:, None] + (np.sin(2 * np.pi * f * t) * np.exp(-t / .006))[:, None] * .5) for f in (640, 760, 900, 580)]
    write("flap_board_01", events(int(1.3 * SR), np.sort(r.beta(1.3, 1.8, 90) * 1.15), fl, r.uniform(.3, 1, 90)), "airport flap board turning")
    write("tick_01", events(int(.2 * SR), [0], [np.sin(2 * np.pi * 1050 * t)[:, None] * np.exp(-t / .004)[:, None] * [1, 1] + flt(nz(r, m), "high", 2500) * np.exp(-t / .0012)[:, None] * .5], [1]), "one soft tick")
    r = np.random.default_rng(662); at = np.sort(np.concatenate([r.uniform(0, 1.9, 160), r.normal(1.3, .12, 120)])); m = int(.012 * SR); t = np.arange(m) / SR
    cr = [flt(nz(r, m), "high", f) * np.exp(-t / .0015)[:, None] for f in (1800, 2600, 3500, 4500)]
    write("plastic_tear_01", events(int(2.2 * SR), np.clip(at, 0, 2.1), cr, r.gamma(1.2, .3, len(at))), "a plastic packet pulled at, then torn")
    r = np.random.default_rng(663); m = int(1.0 * SR); t = np.arange(m) / SR
    y = flt(nz(r, m), "band", [500, 7000]) * (np.exp(-t / .006) + .22 * np.exp(-((t - .09) / .05) ** 2))[:, None] + (np.sin(2 * np.pi * (130 * t - 40 * t * t)) * np.exp(-t / .08) * .6)[:, None]
    write("line_snap_01", y, "a loaded rope lets go")
    r = np.random.default_rng(664); m = int(1.8 * SR); t = np.arange(m) / SR; at = np.cumsum(r.gamma(4, .0065, 90)); at = at[at < 1.7]
    k = [np.sin(2 * np.pi * f * t[:900])[:, None] * np.exp(-t[:900] / .004)[:, None] * [1, .9] for f in (310, 380, 455)]
    write("rope_creak_01", events(m, at, k, np.sin(np.pi * at / 1.75) * r.uniform(.5, 1, len(at))), "a rope takes weight")
    r = np.random.default_rng(665); m = int(4 * SR); t = np.arange(m) / SR; at = np.sort(r.uniform(0, 3.6, 220) ** 1.0)
    write("frost_01", events(m, at, [c * .6 for c in cr], r.gamma(1, .25, 220) * (at / 3.6)), "ice closing over a small hole")
    with open(HERE / "sfx_manifest.csv", "w", newline="", encoding="utf8") as fh:
        w = csv.writer(fh); w.writerow(["file", "seconds", "rms_db", "what"]); w.writerows(MAN)
    print(len(MAN), "files"); print("\n".join(f"{a} {b}s rms {c}" for a, b, c, _ in MAN))


main()
