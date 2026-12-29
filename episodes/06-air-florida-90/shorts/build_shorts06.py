"""Episode 06 Shorts: one spec -> timeline for the picture + finished mix.   python -I -X utf8 build_shorts06.py TAKES_DIR [1 ...]
Everything hangs on a line id or on a spoken word (voice/words_shorts.csv), never on a typed time.
Writes timelines/s<N>.json (committed) and public/episodes/06/shorts/s<N>.wav (not committed). Method: sound/mix06.py."""
import csv, glob, json, pathlib, subprocess, sys, tempfile
import numpy as np, pyloudnorm as pyln, soundfile as sf
from scipy import signal
from scipy.ndimage import minimum_filter1d, uniform_filter1d

H = pathlib.Path(__file__).resolve().parent; EP = H.parent; REPO = EP.parents[1]; TAKES = pathlib.Path(sys.argv[1]); SR = 48000
GEN = EP / "sound/bulk/sfx_gen"; E5 = REPO / "episodes/05-ba-5390/sound/bulk"; PUB = REPO / "remotion/public/episodes/06"
FF = sorted(glob.glob(r"E:\Arpan_yt_std\tools\third_party\voice_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg*.exe"))[0]
TEXT = {l.split("|", 2)[0]: l.rstrip("\n").split("|", 2)[2] for l in open(H / "voice/lines_shorts.txt", encoding="utf8") if l.count("|") >= 2}
WORDS = {}
for r in csv.DictReader(open(H / "voice/words_shorts.csv", encoding="utf8")): WORDS.setdefault(r["id"], []).append((r["word"], float(r["start"]), float(r["end"])))
db = lambda x: 10 ** (x / 20); meter = pyln.Meter(SR)


def read(f, start=0., dur=None):
    f = pathlib.Path(f)
    if f.suffix == ".mp3":
        t = pathlib.Path(tempfile.gettempdir()) / f"s06_{f.stem}.wav"
        subprocess.run([FF, "-y", "-v", "error", "-ss", str(start), "-i", str(f), "-t", str(dur), "-ar", str(SR), "-ac", "2", str(t)], check=True); f = t
    x, sr = sf.read(f, dtype="float64", always_2d=True)
    if sr != SR: x = signal.resample_poly(x, SR, sr, axis=0)
    return np.repeat(x, 2, 1) if x.shape[1] == 1 else x


def lufs(x):
    if len(x) < SR: x = np.concatenate([x, np.zeros((SR - len(x), 2))])
    v = meter.integrated_loudness(x); return v if np.isfinite(v) else -70.


def fades(x, a, b):
    x = x.copy(); a, b = min(int(a * SR), len(x)), min(int(b * SR), len(x))
    if a: x[:a] *= np.linspace(0, 1, a)[:, None]
    if b: x[-b:] *= np.linspace(1, 0, b)[:, None]
    return x


class Short:
    def __init__(s, n, lines, tail):  # lines: (id, gap before)
        s.n, s.at, t = n, {}, 0.
        for i, g in lines: t += g; d = sf.info(TAKES / f"lines/{i}.wav").duration; s.at[i] = (round(t, 3), round(t + d, 3)); t += d
        s.end = round((t + tail) * 30) / 30; s.N = int(round(s.end * SR)); s.pics, s.overs, s.cuts, s.music, s.beds, s.hits, s.gates, s.capbreak = [], [], [], [], [], [], [], {}

    def S(s, i, off=0.): return s.at[i][0] + off
    def E(s, i, off=0.): return s.at[i][1] + off
    def W(s, i, word, off=0.): return s.at[i][0] + next(a for w, a, _ in WORDS[i] if w.lower().startswith(word.lower())) + off

    def pic(s, t, **k): s.pics.append(dict(t0=t, **k))
    def over(s, a, b, **k): s.overs.append(dict(t0=round(a, 3), dur=round(b - a, 3), **k))

    def captions(s):
        out = []
        for i, (a, _) in s.at.items():
            g = []
            for k, (w, x, y) in enumerate(WORDS[i]):
                g.append(dict(w=w, s=round(a + x, 3), e=round(a + y, 3)))
                last = k == len(WORDS[i]) - 1; stop = w[-1] in ".?!" or (w[-1] in ",:;" and len(g) > 1)
                if last or stop or len(g) >= 4 and len(WORDS[i]) - k - 1 >= 2 or sum(len(q["w"]) + 1 for q in g) > 24: out.append(g); g = []
        c = [dict(s=round(g[0]["s"] - .04, 3), e=round(g[-1]["e"] + .22, 3), words=g) for g in out]
        for p, q in zip(c, c[1:]): p["e"] = q["s"] if q["s"] - p["e"] < .25 else p["e"]
        return c

    def timeline(s):
        s.pics.sort(key=lambda p: p["t0"]); F = lambda t: round(round(t * 30) / 30, 4)
        for p, q in zip(s.pics, s.pics[1:] + [dict(t0=s.end)]): p["t0"] = F(p["t0"]); p["dur"] = round(F(q["t0"]) - p["t0"], 4)
        tl = dict(id=f"Ep06-Short-{s.n}", fps=30, duration=s.end, pics=s.pics, overs=s.overs, captions=s.captions(), audio=f"episodes/06/shorts/s{s.n}.wav")
        (H / "timelines").mkdir(exist_ok=True); (H / f"timelines/s{s.n}.json").write_text(json.dumps(tl, indent=1, ensure_ascii=False) + "\n", "utf-8")
        print(f"Short {s.n}: {s.end:.2f} s, {len(s.pics)} pictures, longest {max(p['dur'] for p in s.pics):.2f} s, average {s.end / len(s.pics):.2f} s")

    def mix(s):
        voice, mus, bed, fx = (np.zeros((s.N, 2)) for _ in range(4)); mask = np.zeros(s.N)

        def put(bus, x, t): i = max(0, int(t * SR)); x = x[:max(0, s.N - i)]; bus[i:i + len(x)] += x
        for i, (a, b) in s.at.items():
            x = read(TAKES / f"lines/{i}.wav"); x = signal.sosfiltfilt(signal.butter(2, 60, "hp", fs=SR, output="sos"), x, axis=0)
            e = np.abs(x); v = x[e > np.percentile(e, 95) * .1]; x *= .11 / np.sqrt((v ** 2).mean()); put(voice, fades(x, .004, .02), a); mask[int(max(0, a - .1) * SR):int((b + .12) * SR)] = 1
        mask = uniform_filter1d(mask, int(.25 * SR))[:, None]
        for f, off, a, b, lv, fi, fo in s.music: x = read(E5 / f"music_lib/{f}.mp3", off, b - a); put(mus, fades(x * db(lv - lufs(x)), fi, fo), a)
        for f, a, b, lv, fi, fo, env in s.beds:
            p = GEN / f"{f}.flac"; x = read(p if p.exists() else E5 / f"sfx_gen/{f}.flac"); x = x * db(lv - lufs(x)); n = int((b - a) * SR); x = np.concatenate([x] * (n // len(x) + 1))[:n]
            if env: x *= db(np.interp(np.arange(n) / SR + a, *zip(*env)))[:, None]
            put(bed, fades(x, fi, fo), a)
        for f, t, pk, dur in s.hits:
            p = GEN / f"{f}.flac"; x = read(p if p.exists() else E5 / f"sfx_gen/{f}.flac"); x = x[:int(dur * SR)] if dur else x; put(fx, fades(x * db(pk) / np.abs(x).max(), 0, .08), t)
        mus *= db(1 - 7 * mask); bed *= db(-5 * mask); fx *= db(-3 * mask)
        for a, b in s.gates:
            A, B, k = int(a * SR), int(b * SR), int(.01 * SR)
            for x in (mus, bed, fx): x[A - k:A] *= np.linspace(1, 0, k)[:, None]; x[A:B] = 0
        rest = mus + bed + fx; y = rest + voice; c = db(-2)
        for _ in range(4):
            y = y * db(-14 - meter.integrated_loudness(y)); g = np.minimum(1, c / np.maximum(np.abs(y).max(1), 1e-9)); w = int(.006 * SR)
            y *= np.minimum(uniform_filter1d(minimum_filter1d(g, 2 * w + 1), w), minimum_filter1d(g, 3))[:, None]
        (PUB / "shorts").mkdir(exist_ok=True); sf.write(PUB / f"shorts/s{s.n}.wav", y, SR, subtype="PCM_24")
        tp = 20 * np.log10(np.abs(signal.resample_poly(y, 4, 1, axis=0)).max()); rms = lambda x: 10 * np.log10((signal.sosfilt(signal.butter(2, 200, "hp", fs=SR, output="sos"), x.mean(1)) ** 2).mean() + 1e-12)
        gap = {i: round(rms(voice[int(a * SR):int(b * SR)]) - rms(rest[int(a * SR):int(b * SR)]), 1) for i, (a, b) in s.at.items()}
        print(f"  mix {meter.integrated_loudness(y):.2f} LUFS, true peak {tp:.2f} dBTP; voice over the rest, dB: {gap}; silence peak {[round(20 * np.log10(np.abs(y[int((a + .02) * SR):int((b - .02) * SR)]).max() + 1e-9)) for a, b in s.gates]}")
        fr = np.abs(y[:int(.034 * SR)]).max(); print(f"  first frame peak {20 * np.log10(fr + 1e-9):.0f} dBFS; background by 2 s:", " ".join(f"{10 * np.log10((rest[t * SR:(t + 2) * SR] ** 2).mean() + 1e-12):.0f}" for t in range(0, int(s.end) - 1, 2)))


# 3D: the tall render when it exists, else a crop of the film's shot (draft only)
def d3(tall, film, x, start, tin=0.):
    f = f"d3/tall_{tall}.mp4"
    if (PUB / f).exists(): return dict(clip=f, vert=True, tag="Model, not to scale", **{"in": tin})
    print("  (film crop for now:", tall + ")"); return dict(clip=f"d3/{film}.mp4", x=x, tag="Model, not to scale", **{"in": start})


ai = lambda f, i, **k: dict(clip=f"flow/{f}.mp4", tag="Reconstruction", **{"in": i}, **k)
SITE = "The recovery, January 1982 · U.S. Army Corps of Engineers"


def short1():
    s = Short(1, [("s1-01", 0), ("s1-02", .12), ("s1-03", .2), ("s1-04", .16), ("s1-05", .2), ("s1-06", .12), ("s1-07", .22), ("s1-08", 1.12), ("s1-09", .55), ("s1-10", .3)], .42)
    S, E, W = s.S, s.E, s.W
    cut = [W("s1-01", "It", -.32), W("s1-01", "He", -.3)]
    s.pic(0, **ai("AI_02_HAND_REACHES", 5.2, x=.47, push=[1.0, 1.07]))
    s.pic(cut[0], photo="photos/usace_7239.jpg", w=2400, h=1590, x=.56, y=.55, zoom=1.12, push=[1.0, 1.08])
    s.pic(cut[1], photo="flow/stills/THUMB_main_frozen_wreck.png", w=1344, h=756, x=.505, y=.5, zoom=1.0, push=[1.02, 1.16], tag="Reconstruction")
    s.pic(S("s1-02", -.06), photo="photos/usace_7244.jpg", w=2400, h=1932, x=.74, y=.5, zoom=1.22, push=[1.08, 1.0])
    s.pic(W("s1-02", "Six", .3), **d3("reveal", "river_reveal", .42, 1.2))
    s.pic(W("s1-02", "There", -.25), clip="clips/clip_wusa_hover.mp4", real=True, x=.47, **{"in": .1})
    s.pic(S("s1-03", -.12), **ai("AI_05_HANDS_NUMB", 8.4, x=.24, push=[1.0, 1.12]))
    s.pic(S("s1-04", -.1), **ai("AI_08_HAND_OFF", 1.2, x=.47, band=1.5, push=[1.0, 1.06]))
    s.pic(W("s1-04", "she", -.1), **d3("away1", "rescue_away1", .45, 1.6, .5))
    s.pic(S("s1-05", -.1), clip="clips/clip_cbs_heli_bridge.mp4", real=True, x=.5, **{"in": .3})
    s.pic(W("s1-05", "rope", -.32), **d3("ropein", "rescue_ropein", .45, 3.4))
    s.pic(S("s1-06", -.06), **d3("pass2", "rescue_pass2", .3, 3.1, .2))
    s.pic(S("s1-07", -.1), **d3("bank5", "rescue_bank5", .5, .3))
    s.pic(W("s1-07", "Now", -.2), **d3("ringrest", "rescue_ringrest", .55, 11))
    s.pic(W("s1-07", "pilot", -.35), **d3("lowone", "rescue_low", .5, 2.2))
    hush = E("s1-07", .06)
    s.pic(hush, **d3("gone", "river_gone", .3, .8))
    s.pic(S("s1-08", -.03), clip="clips/clip_cbs_empty_ring.mp4", real=True, x=.5, **{"in": .5})
    s.pic(S("s1-09", -.12), **ai("AI_04_ROPE_SWINGS", 4.5, x=.5))
    s.pic(S("s1-10", -.12), **d3("yourope", "rescue_yourope", .5, 0))
    P = [round(round(p["t0"] * 30) / 30, 4) for p in s.pics] + [s.end]
    s.over(0, P[1], title=["HE GAVE", "IT AWAY"], y=300)
    s.over(P[1], P[2], stamp=["TRUE STORY", "FLIGHT 90 · 1982"], y=380); s.over(P[1], P[2], real="REAL PHOTO", src=SITE)
    s.over(P[3], P[4], real="REAL PHOTO", src=SITE)
    s.over(P[4] + .1, P[5], count="6", unit="ALIVE")
    s.over(P[5], P[6], real="REAL FILM", src="13 January 1982 · WUSA9"); s.over(W("s1-02", "one", -.05), P[6], big="1 HELICOPTER", y=330)
    s.over(P[6] + .15, P[7], count="34°F", unit="WATER · 1°C")
    s.over(P[7], P[9], note="By the accounts we have"); s.over(P[11], P[12], note="By the accounts we have")
    s.over(P[9], P[10], real="REAL FILM", src="13 January 1982 · CBS News")
    s.over(W("s1-06", "gives", -.05), P[12], big="AGAIN", y=350)
    s.over(P[12] + .1, P[13], count="5", unit="ON THE BANK"); s.over(W("s1-07", "only", -.1), P[14], count="1", unit="LEFT")
    s.over(P[16], P[17], real="REAL FILM", src="13 January 1982 · CBS News")
    s.over(P[17], P[18], end="From the official report and rescuers' accounts")
    s.over(W("s1-10", "Do", -.04), s.end, title=["DO YOU", "PASS IT ON?"], y=290)
    s.over(P[18] + .1, s.end, endmark="Air Florida Flight 90, the whole story")
    back = S("s1-08", -.02)
    s.music = [("Katabasis_I", 40, 0, hush, -23, .02, .02), ("sb_intervention_nomelody", 0, S("s1-08"), s.end, -27, .8, .25)]
    s.beds = [("rotor_near_01", 0, hush, -25, .01, .01, [(0, 1), (P[1], -6), (P[4], -6), (P[5], 0), (P[6], -1), (P[6] + .1, -12), (P[8], -8), (P[9], -2), (P[11], -5), (P[12], -5), (P[13], -9), (P[14], -4), (hush, 7)]),
              ("river_ice_01", 0, hush, -31, .01, .01, None), ("wind_cold_thin_01", S("s1-08"), s.end, -33, .4, .2, None), ("river_ice_01", S("s1-08"), s.end, -33, .4, .2, None), ("rotor_far_01", P[18] - .2, s.end, -27, .8, .02, None)]
    s.hits = [("splash_01", 0, -7, None), ("ep04_sub_hit_soft_01", P[1], -6, None), ("splash_03", P[2] + .1, -16, None), ("ep04_sub_hit_soft_01", P[3], -10, None), ("ice_groan_01", P[6], -13, None), ("rope_creak_01", P[7], -13, None),
              ("splash_02", P[8] + .1, -15, None), ("splash_01", P[10] + .5, -13, None), ("rope_creak_01", P[11] + .1, -17, None), ("ep04_sub_hit_soft_01", W("s1-07", "only", -.1), -10, None), ("ice_groan_03", P[14], -15, None),
              ("rope_creak_01", P[17] + .1, -17, None), ("splash_01", P[18] + 1.9, -10, None)]
    s.gates = [(hush, back)]
    return s


for n in sys.argv[2:] or ["1"]:
    s = {"1": short1}[n](); s.timeline(); s.mix()
    for p in s.pics: print(f"  {p['t0']:6.2f} {p['dur']:5.2f}  {p.get('clip') or p.get('photo')}")
