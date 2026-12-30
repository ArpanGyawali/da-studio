"""Episode 06 Shorts: one spec -> timeline for the picture + finished mix.   python -I -X utf8 build_shorts06.py TAKES_DIR [1 ...]
Everything hangs on a line id or on a spoken word (voice/words_shorts.csv), never on a typed time.
Writes timelines/s<N>.json (committed) and public/episodes/06/shorts/s<N>.wav (not committed). Method: sound/mix06.py."""
import csv, glob, json, os, pathlib, subprocess, sys, tempfile
import numpy as np, pyloudnorm as pyln, soundfile as sf
from scipy import signal
from scipy.ndimage import minimum_filter1d, uniform_filter1d

H = pathlib.Path(__file__).resolve().parent; EP = H.parent; REPO = EP.parents[1]; TAKES = pathlib.Path(sys.argv[1]); SR = 48000
GEN = EP / "sound/bulk/sfx_gen"; E5 = REPO / "episodes/05-ba-5390/sound/bulk"; PUB = REPO / "remotion/public/episodes/06"
FF = sorted(glob.glob(r"E:\Arpan_yt_std\tools\third_party\voice_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg*.exe"))[0]
TEXT = {l.split("|", 2)[0]: l.rstrip("\n").split("|", 2)[2] for l in open(H / "voice/lines_shorts.txt", encoding="utf8") if l.count("|") >= 2}
WORDS = {}
for r in csv.DictReader(open(H / "voice/words_shorts.csv", encoding="utf8")): WORDS.setdefault(r["id"], []).append((r["word"], float(r["start"]), float(r["end"])))
take = lambda i: TAKES / ("real" if "real" in i else "lines") / f"{i}.wav"; db = lambda x: 10 ** (x / 20); meter = pyln.Meter(SR)


def read(f, start=0., dur=None):
    f = pathlib.Path(f)
    if f.suffix == ".mp3":
        t = pathlib.Path(tempfile.gettempdir()) / f"s06_{os.getpid()}_{f.stem}.wav"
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
        for i, g in lines: t += g; d = sf.info(take(i)).duration; s.at[i] = (round(t, 3), round(t + d, 3)); t += d
        s.end = round((t + tail) * 30) / 30; s.N = int(round(s.end * SR)); s.pics, s.overs, s.cuts, s.music, s.beds, s.hits, s.gates, s.capbreak = [], [], [], [], [], [], [], {}

    def S(s, i, off=0.): return s.at[i][0] + off
    def E(s, i, off=0.): return s.at[i][1] + off
    def W(s, i, word, off=0.):  # the whole word first ("The" is not "There"), then a beginning of one
        L = [(w.lower().strip(".,:;?!"), a) for w, a, _ in WORDS[i]]; k = word.lower(); return s.at[i][0] + next(iter([a for w, a in L if w == k] + [a for w, a in L if w.startswith(k)])) + off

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
            x = read(take(i)); x = signal.sosfiltfilt(signal.butter(2, 60, "hp", fs=SR, output="sos"), x, axis=0)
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
        rest = mus + bed + fx; tp = lambda x: 20 * np.log10(np.abs(signal.resample_poly(x, 4, 1, axis=0)).max())
        for top in (-2, -2.6, -3.2, -3.8):  # lower the ceiling until the true peak is safe
            y = rest + voice; c = db(top)
            for _ in range(4):
                y = y * db(-14 - meter.integrated_loudness(y)); g = np.minimum(1, c / np.maximum(np.abs(y).max(1), 1e-9)); w = int(.006 * SR)
                y *= np.minimum(uniform_filter1d(minimum_filter1d(g, 2 * w + 1), w), minimum_filter1d(g, 3))[:, None]
            if tp(y) < -1.05: break
        (PUB / "shorts").mkdir(exist_ok=True); sf.write(PUB / f"shorts/s{s.n}.wav", y, SR, subtype="PCM_24")
        rms = lambda x: 10 * np.log10((signal.sosfilt(signal.butter(2, 200, "hp", fs=SR, output="sos"), x.mean(1)) ** 2).mean() + 1e-12)
        gap = {i: round(rms(voice[int(a * SR):int(b * SR)]) - rms(rest[int(a * SR):int(b * SR)]), 1) for i, (a, b) in s.at.items()}
        print(f"  mix {meter.integrated_loudness(y):.2f} LUFS, true peak {tp(y):.2f} dBTP; voice over the rest, dB: {gap}; silence peak {[round(20 * np.log10(np.abs(y[int((a + .02) * SR):int((b - .02) * SR)]).max() + 1e-9)) for a, b in s.gates]}")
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


WJLA, CBS, WUSA = "13 January 1982 · Chester Panzer / WJLA", "13 January 1982 · CBS News", "13 January 1982 · WUSA9"
# the burned-in credit line at the top is cropped away; the label names the cameraman instead
wj = lambda f, i, zoom=1.0, y=.56, **k: dict(clip=f"clips/clip_wjla_{f}.mp4", wide=True, src=WJLA, zoom=max(zoom, 1.14), y=max(y, .09 + .5 / max(zoom, 1.14)), **{"in": i}, **k)
cb = lambda f, i, **k: dict(clip=f"clips/clip_cbs_{f}.mp4", real=True, src=CBS, **{"in": i}, **k)
wu = lambda f, i, **k: dict(clip=f"clips/clip_wusa_{f}.mp4", real=True, src=WUSA, **{"in": i}, **k)
us = lambda f, i, **k: dict(clip=f"clips/clip_usher_{f}.mp4", wide=True, src="Don Usher, the pilot · museum interview, 2017", kind="REAL VOICE", x=.47, push=[1.0, 1.03], **{"in": i}, **k)
so = lambda f, i, **k: dict(clip=f"clips/sotu_{f}.mp4", real=True, plain=True, src="26 January 1982 · National Archives", **{"in": i}, **k)
m3 = lambda f, i, x, **k: dict(clip=f"d3/{f}.mp4", x=x, tag="Model, not to scale", **{"in": i}, **k)
ph = lambda f, w, h, src, **k: dict(photo=f"photos/{f}.jpg", w=w, h=h, src=src, kind="REAL PHOTO", **k)


def labels(s):  # every real picture carries its own source, for as long as it is on screen
    P = [round(round(p["t0"] * 30) / 30, 4) for p in s.pics] + [s.end]
    for p, a, b in zip(s.pics, P, P[1:]):
        if "src" in p: s.over(a, b, real=p.pop("kind", "REAL FILM"), src=p.pop("src"))
    return P


def short2():
    s = Short(2, [("s2-01", 0), ("s2-02", .15), ("s2-03", .2), ("s2-04", .2), ("s2-05", .15), ("s2-06", .4), ("s2-real1", .35), ("s2-07", .35), ("s2-08", .25), ("s2-09", .5), ("s2-real2", .3)], 1.3)
    S, E, W = s.S, s.E, s.W
    a, b = W("s2-01", "outside", .35), W("s2-01", "And", -.15)
    s.pic(0, **wj("skids", .9, x=.52, y=.42, zoom=1.35, push=[1.0, 1.08]))
    s.pic(a, **cb("heli_turn", .1, x=.5))
    s.pic(b, **m3("rescue_boots", .4, .5, band=1.6, push=[1.0, 1.12]))
    s.pic(W("s2-02", "woman", -.1), **cb("line_down", .3, x=.45, zoom=1.25, y=.62))
    s.pic(W("s2-02", "She", -.1), **m3("rescue_pullup", 1.5, .42))
    s.pic(S("s2-03", -.1), **cb("heli_front", .1, x=.5))
    s.pic(W("s2-03", "The", -.1), **m3("rescue_descent", 2.6, .42, push=[1.0, 1.15]))
    s.pic(W("s2-03", "almost", -.1), **m3("rescue_skids", 3.3, .52))
    s.pic(S("s2-04", -.1), **wj("windsor_skid", 0, x=.42))
    s.pic(W("s2-04", "right", -.05), **wj("windsor_skid", 1.8, x=.5, y=.55, zoom=1.35))
    s.pic(S("s2-05", -.08), **wj("windsor_skid", 2.9, x=.5, y=.5, zoom=1.05))
    s.pic(S("s2-05", 1.38), **wj("windsor_skid", 4.3, x=.58, y=.6, zoom=1.3))
    s.pic(S("s2-06", -.15), **cb("heli_bridge", .9, x=.5))
    s.pic(S("s2-real1", -.12), **us("feet", 54.69 - 54.3 - .12))
    s.pic(S("s2-07", -.12), **wj("skids", 0, x=.5, y=.72, zoom=1.45, push=[1.0, 1.1]))
    s.pic(S("s2-08", -.1), **wj("skids", 1.5, x=.56, y=.6, zoom=1.1))
    s.pic(W("s2-08", "and", -.05), **cb("heli_turn", 2.3, x=.45))
    s.pic(W("s2-08", "She", .1), **cb("waters_edge", 1.6, x=.3))
    s.pic(S("s2-09", -.2), **wj("skids", .5, x=.5, y=.3, zoom=1.7, push=[1.0, 1.14]))
    s.pic(S("s2-real2", -.15), **us("tied", 17.59 - 17.2 - .15))
    c = W("s2-real2", "but", -.1); s.pic(c, **ai("AI_24_CORD", 2.8, x=.42, push=[1.0, 1.1]))
    P = labels(s)
    s.over(0, P[1], title=["HE IS NOT", "TIED ON"], y=300)
    s.over(P[1], P[2], stamp=["TRUE STORY", "FLIGHT 90 · 1982"], y=300)
    s.over(W("s2-02", "freezing", -.1), P[4], count="34°F", unit="WATER · 1°C")
    s.over(S("s2-05", 1.45), P[12], big="GOT HER", y=300)
    s.over(P[14] + .1, P[15], big="IN THE RIVER", y=300)
    s.over(W("s2-08", "She", .1), P[18], big="SHE LIVED", y=300)
    s.over(P[18] + .1, P[19], big="WHAT HELD HIM?", y=300)
    s.over(c + .1, s.end, title=["ONE HELMET", "CORD"], y=345); s.over(P[20], s.end, note="Sources: the pilot, the official report")
    s.over(s.end - 3., s.end, endmark="Air Florida Flight 90, the whole story")
    q = E("s2-06", .1)
    s.music = [("sb_decoherence", 30, 0, S("s2-06"), -24, .02, .3), ("sb_intervention_nomelody", 20, S("s2-07"), s.end, -26, .4, .25)]
    s.beds = [("rotor_near_01", 0, q, -24, .01, .2, [(0, 2), (P[1], -3), (P[2], -6), (P[6], -4), (P[8], 3), (P[12], 2), (q, -12)]), ("rotor_far_01", q - .1, S("s2-07"), -36, .1, .1, None),
              ("rotor_near_01", S("s2-07", -.15), s.end, -25, .02, .02, [(S("s2-07", -.15), 4), (P[16], 2), (P[18], -4), (P[19], -14), (c, -12), (s.end, 2)]), ("river_ice_01", 0, s.end, -31, .01, .02, None), ("wind_gust_tear_01", 0, q, -34, .01, .3, None)]
    s.hits = [("ep04_sub_hit_soft_01", 0, -6, None), ("ep04_sub_hit_soft_01", b, -8, None), ("ice_groan_01", P[4], -14, None), ("wind_gust_tear_01", P[6], -12, 1.6), ("splash_02", P[8] + .1, -14, None), ("splash_01", P[10] + .3, -11, None),
              ("cloth_snap_01", P[11] + .5, -13, None), ("splash_01", P[14], -7, None), ("splash_03", P[15] + .4, -14, None), ("ep04_sub_hit_soft_01", P[18], -9, None), ("rope_creak_01", c + .1, -13, None), ("ep04_sub_hit_soft_01", c, -6, None)]
    return s


def short3():
    s = Short(3, [("s3-01", 0), ("s3-02", .3), ("s3-03", .2), ("s3-04", .3), ("s3-05", .55), ("s3-06", .3), ("s3-07", .45), ("s3-08", .55), ("s3-09", .35), ("s3-10", .25), ("s3-11", .3), ("s3-12", .25), ("s3-13", 2.35)], 1.15)
    S, E, W = s.S, s.E, s.W
    hit = E("s3-12", 1.75)
    s.pic(0, **ai("AI_13_TAKEOFF_ROLL", .2, x=.6, push=[1.0, 1.1]))
    s.pic(W("s3-01", "bridge", -.45), **ph("usace_7241", 2400, 1932, SITE, x=.3, y=.4, zoom=1.12, push=[1.0, 1.1]))
    s.pic(W("s3-01", "And", -.1), **m3("runway_roll", .3, .56))
    s.pic(W("s3-01", "something", -.3), **m3("gauge_rise", .2, .5, band=1.45, dy=70))
    s.pic(S("s3-02", -.1), **m3("gauge_rise", 1.7, .56, band=1.7, dy=70))
    s.pic(S("s3-03", -.1), **m3("runway_slow", .4, .45))
    s.pic(S("s3-04", -.1), **ai("AI_13_TAKEOFF_ROLL", 5.2, x=.62, push=[1.05, 1.15]))
    s.pic(S("s3-05", -.35), **m3("gauge_rise", .8, .5, band=1.45, dy=70, push=[1.1, 1.3]))
    s.pic(S("s3-06", -.1), **m3("runway_roll", 2.0, .5))
    s.pic(W("s3-06", "Investigators", -.05), **m3("runway_stopoff", 0, .5, push=[1.0, 1.08]))
    s.pic(S("s3-07", -.3), **ai("AI_13_TAKEOFF_ROLL", 8.0, x=.62, push=[1.15, 1.25]))
    s.pic(S("s3-08", -.15), **m3("runway_lift", .4, .55))
    s.pic(S("s3-09", -.1), **m3("gauge_truth", .2, .5, band=1.45, dy=70))
    s.pic(W("s3-09", "Ice", -.1), **m3("detail_probe", 4.1, .43))
    s.pic(W("s3-09", "The", -.1), **m3("gauge_rise", 1.2, .54, band=1.45, dy=70))
    s.pic(W("s3-09", "About", -.1), **m3("gauge_truth", 2.4, .5, band=1.45, dy=70, push=[1.0, 1.12]))
    s.pic(S("s3-10", -.1), **m3("detail_probe", 6.6, .5))
    s.pic(W("s3-10", "Before", -.1), **m3("jets_parked", .5, .5))
    s.pic(S("s3-11", -.1), **m3("detail_switch", 0, .44, band=1.5, y=.3, zoom=1.4))
    s.pic(S("s3-12", -.08), **m3("detail_switch", 1.3, .54, zoom=1.25, y=.62, push=[1.0, 1.15]))
    s.pic(E("s3-12", .25), **m3("rescue_descent", 5.3, .5, push=[1.0, 1.5]))
    s.pic(hit, flat="#F4F7FA")
    s.pic(S("s3-13", -.3), **ph("usace_7239", 2400, 1590, SITE, x=.56, y=.5, zoom=1.12, push=[1.0, 1.1]))
    s.pic(s.end - .6, **ai("AI_13_TAKEOFF_ROLL", 0, x=.6, push=[1.0, 1.02]))
    P = labels(s); z = S("s3-13", -.3)
    # the true times to the impact, from the transcript; between them the clock runs to fit the Short
    K = [(0, 59.99), (S("s3-02"), 56.5), (S("s3-03"), 52.5), (S("s3-04"), 51.2), (S("s3-05"), 42.5), (S("s3-06"), 40.6), (S("s3-07"), 38.5)]
    s.over(0, P[1], clock=K, unit="TO THE BRIDGE", y=335); s.over(P[2], S("s3-08", -.15), clock=[(0, float(np.interp(P[2], *zip(*K))))] + [(t - P[2], v) for t, v in K if t > P[2]], y=335)
    s.over(P[1], P[2], stamp=["TRUE STORY", "FLIGHT 90 · 1982"], y=300)
    cd = [(0, 3.99), (.45, 3.0), (.5, 2.99), (.95, 2.0), (1.0, 1.99), (hit - P[20], 1.0)]; s.over(P[20], hit, clock=cd, y=335)
    s.over(hit, s.end - .6, clock=[(0, 0.)], y=335); s.over(P[22], P[23], note="Source: the official accident report, 1982"); s.over(s.end - .6, s.end, clock=[(0, 59.99), (1, 59.5)], y=335)
    for i, w in (("s3-02", "CO-PILOT"), ("s3-03", "CAPTAIN"), ("s3-04", "CO-PILOT"), ("s3-05", "CO-PILOT"), ("s3-07", "CO-PILOT"), ("s3-11", "CO-PILOT"), ("s3-12", "CAPTAIN")): s.over(S(i, -.08), E(i, .16), who=w, note="Official transcript, read by AI voices")
    s.over(W("s3-03", "There", .1), P[6], big="80 KNOTS", y=620)
    s.over(P[9] + .1, P[10], big="COULD STILL STOP", y=640)
    s.over(P[11] + .05, P[12], big="THEY TAKE OFF", y=330); s.over(P[12] + .05, P[13], big="HE WAS RIGHT", y=330)
    s.over(P[13] + .2, P[14], big="BLOCKED BY ICE", y=330); s.over(P[15] + .1, P[16], big="ABOUT ¼ MISSING", y=330)
    s.over(W("s3-13", "four", -.05), s.end - .6, big="4 TIMES", y=650)
    s.over(s.end - 3., s.end, endmark="Air Florida Flight 90, the whole story")
    s.music = [("Anabasis_I", 60, 0, S("s3-07", -.25), -24, .02, .05), ("Katabasis_I", 60, S("s3-08", -.1), hit, -24, .3, .02), ("sb_intervention_nomelody", 0, z, s.end, -28, .6, .2)]
    dn = S("s3-07", -.25)
    s.beds = [("jet_roar_01", 0, dn, -27, .01, .02, [(0, 2), (P[1], -2), (dn, 3)]), ("runway_bumps_01", 0, dn, -30, .01, .02, None), ("jet_roar_01", S("s3-08", -.15), P[13], -26, .02, .6, None), ("wind_cold_thin_01", P[13], P[20], -34, .3, .2, None),
              ("jet_roar_01", P[20], hit, -22, .05, .01, [(P[20], -6), (hit, 6)]), ("wind_cold_thin_01", z, s.end, -35, .3, .1, None), ("jet_roar_01", s.end - .6, s.end, -26, .2, .01, None)]
    ticks = []; last = 59
    for t in np.arange(0, dn, .03):
        v = int(np.interp(t, *zip(*K)))
        if v < last and (not ticks or t - ticks[-1] > .14): ticks.append(float(t)); last = v
    s.hits = [("tick_01", t, -16, None) for t in ticks] + [("tick_01", P[20] + t, -6, None) for t in (0, .5, 1.0)] + [("ep04_sub_hit_soft_01", 0, -5, None), ("ep04_sub_hit_soft_01", P[1], -7, None), ("frost_01", P[13], -12, None), ("ep04_sub_hit_soft_01", P[12], -8, None),
              ("click_01", E("s3-12", .02), -6, None), ("ep04_sub_hit_soft_01", S("s3-13", -.02), -9, None), ("column_shake_01", P[20], -12, 1.4)]
    s.gates = [(hit, z)]
    return s


def short4():
    s = Short(4, [("s4-01", 0), ("s4-02", .15), ("s4-03", .2), ("s4-04", .2), ("s4-05", .25), ("s4-06", .5), ("s4-07", .4), ("s4-08", .35), ("s4-real", .35), ("s4-09", .35)], .7)
    S, E, W = s.S, s.E, s.W; WH = "26 January 1982 · White House photograph"
    s.pic(0, **ai("AI_20_RING_SLIPS", 2.3, x=.42, push=[1.0, 1.06]))
    s.pic(W("s4-01", "And", -.1), **cb("line_down", .3, x=.45, y=.62, zoom=1.2))
    s.pic(S("s4-02", -.1), **ai("AI_01_ROPE_HITS_ICE", 0, x=.46))
    s.pic(W("s4-02", "She", -.1), **ai("AI_20_RING_SLIPS", 4.1, x=.5, push=[1.05, 1.15]))
    s.pic(S("s4-03", -.1), **cb("bank", .6, x=.42))
    s.pic(W("s4-03", "One", -.1), **cb("waters_edge", .9, x=.4))
    s.pic(W("s4-03", "He", -.1), **cb("waters_edge", 2.6, x=.36, y=.5, zoom=1.45))
    s.pic(S("s4-04", -.06), **cb("bank", 2.4, x=.55, y=.4, zoom=1.35, push=[1.0, 1.12]))
    s.pic(W("s4-04", "boots", -.3), **cb("waters_edge", 3.2, x=.4, y=.62, zoom=1.7, push=[1.0, 1.12]))
    s.pic(S("s4-05", -.12), **wj("skutnik_swims", .1, x=.3, y=.55))
    s.pic(S("s4-06", -.15), **wj("skutnik_swims", 2.4, x=.42, y=.6, zoom=1.25))
    s.pic(S("s4-07", -.12), **wj("skutnik_reaches", 0, x=.53, zoom=1.15))
    s.pic(W("s4-07", "brings", -.3), **wj("skutnik_reaches", 2.2, x=.62, zoom=1.4))
    s.pic(S("s4-08", -.1), **ph("capitol010", 1148, 1616, "January 1982 · Rainer Halama, CC BY-SA 3.0", x=.5, y=.5, push=[1.0, 1.08]))
    s.pic(W("s4-08", "President", -.25), **so("wide", 4.6, x=.5, zoom=1.25, y=.6))
    r = "s4-real"
    s.pic(S(r, -.12), **so("skutnik", 2456.45 - 2456 - .12, x=.5))
    s.pic(W(r, "saw", -.15), **ph("skutnik", 4000, 2637, WH, x=.4, y=.58, zoom=2.1, push=[1.0, 1.06]))
    s.pic(W(r, "helicopter", -.1), **so("skutnik", 0, x=.5, sync=True))
    s.pic(W(r, "dived", -.1), **wj("skutnik_swims", 3.1, x=.52, zoom=1.2))
    s.pic(W(r, "dragged", -.1), **wj("skutnik_reaches", 2.4, x=.62, zoom=1.2))
    s.pic(S("s4-09", -.12), **ph("skutnik", 4000, 2637, WH, x=.4, y=.61, zoom=2.7, push=[1.0, 1.06]))
    s.pic(W("s4-09", "I", -.12), **ai("AI_01_ROPE_HITS_ICE", 5.2, x=.62))
    for p in s.pics:  # the President's lips stay in step after a cutaway
        if p.pop("sync", 0): p["in"] = round(round(p["t0"] * 30) / 30 - S(r) + 2456.45 - 2456, 3)
    P = labels(s)
    s.over(0, P[1], title=["SHE IS", "SLIPPING"], y=300)
    s.over(P[1], P[2], stamp=["TRUE STORY", "FLIGHT 90 · 1982"], y=300)
    s.over(P[6] + .05, P[7], big="OFFICE WORKER", y=300); s.over(P[7], P[8], big="COAT OFF", y=300); s.over(P[8], P[9], big="BOOTS OFF", y=300)
    s.over(S("s4-05", .1), P[10], big="HE GOES IN", y=300); s.over(P[10] + .15, P[11], count="1°C", unit="THE WATER · 34°F")
    s.over(W("s4-07", "alive", -.05), P[13], big="ALIVE", y=300); s.over(P[13] + .1, P[14], count="13", unit="DAYS LATER")
    s.over(P[16], P[17], big="LENNY SKUTNIK", y=300)
    s.over(P[21], s.end, title=["“GLAD TO", "DO IT”"], y=345); s.over(P[21], s.end, note="Sources: 1982 press, National Archives")
    s.over(s.end - 3., s.end, endmark="Air Florida Flight 90, the whole story")
    a, b = S("s4-06", -.3), E("s4-06", .25)
    s.music = [("TheLongDark", 40, 0, S("s4-05", -.05), -24, .02, .1), ("sb_shemovedmountains", 30, S("s4-07", -.1), s.end, -25, .5, .3)]
    s.beds = [("rotor_near_01", 0, a, -27, .01, .1, [(0, 1), (P[4], -5), (P[9], -2), (a, -2)]), ("river_ice_01", 0, a, -29, .01, .1, None), ("underwater_01", a, b, -24, .1, .15, None), ("river_ice_01", b, P[13], -29, .1, .5, None),
              ("rotor_far_01", b, P[13], -29, .1, .6, None), ("river_ice_01", P[20], s.end, -31, .4, .1, None)]
    s.hits = [("splash_02", .1, -9, None), ("ep04_sub_hit_soft_01", 0, -7, None), ("splash_01", P[2] + .15, -10, None), ("ep04_sub_hit_soft_01", P[6], -10, None), ("cloth_snap_01", P[7], -7, None), ("cloth_snap_02", P[8], -7, None),
              ("splash_01", S("s4-05", .45), -4, None), ("pulse_low_01", a + .3, -9, None), ("pulse_low_01", a + 1.3, -9, None), ("splash_03", P[11] + .2, -13, None), ("ep04_sub_hit_soft_01", P[13], -10, None), ("splash_03", P[18] + .2, -16, None)]
    return s


def short5():
    s = Short(5, [("s5-01", 0), ("s5-02", .2), ("s5-03", .2), ("s5-04", .25), ("s5-05", .3), ("s5-06", .3), ("s5-07", .35), ("s5-08", .35), ("s5-09", .2), ("s5-10", .45), ("s5-11", .35)], .6)
    S, E, W = s.S, s.E, s.W
    s.pic(0, **ai("AI_16_VEST_PACKET", .1, x=.5, push=[1.0, 1.08]))
    s.pic(W("s5-01", "One", -.35), **ph("usace_7239", 2400, 1590, SITE, x=.56, y=.55, zoom=1.12))
    s.pic(W("s5-01", "they", -.35), **m3("rescue_vest", .5, .55))
    s.pic(S("s5-02", -.1), **m3("rescue_vest", 4.2, .42, zoom=1.25, y=.55))
    s.pic(W("s5-02", "She", -.1), **m3("rescue_cold", .3, .54))
    s.pic(S("s5-03", -.1), **ai("AI_16_VEST_PACKET", 1.2, x=.5, zoom=1.2, push=[1.0, 1.1]))
    s.pic(W("s5-03", "And", -.1), **ai("AI_05_HANDS_NUMB", 8.4, x=.24, push=[1.0, 1.1]))
    s.pic(S("s5-04", -.1), **ai("AI_16_VEST_PACKET", 4.2, x=.55, push=[1.0, 1.12]))
    s.pic(S("s5-05", -.1), **ai("AI_16_VEST_PACKET", 6.6, x=.56))
    s.pic(W("s5-05", "She", -.1), **m3("rescue_vest", 8.6, .3, zoom=1.35, y=.55))
    s.pic(S("s5-06", -.1), **m3("rescue_gave", .3, .44, zoom=1.15))
    s.pic(W("s5-06", "To", -.1), **m3("rescue_gave", 3.6, .42, zoom=1.7, y=.55, push=[1.0, 1.1]))
    s.pic(S("s5-07", -.12), **m3("rescue_rekindle", 5.4, .4))
    s.pic(S("s5-08", -.12), **wu("hover", .1, x=.47))
    s.pic(W("s5-08", "The", -.2), **m3("rescue_ropein", 3.4, .5))
    s.pic(S("s5-09", -.1), **ai("AI_08_HAND_OFF", 1.0, x=.5, band=1.5, push=[1.0, 1.08]))
    s.pic(S("s5-10", -.25), **wj("on_the_line", 0, x=.55, y=.5))
    s.pic(W("s5-10", "Days", -.15), **wj("carried", .2, x=.6, y=.5))
    s.pic(W("s5-10", "who", -.1), **ai("AI_04_ROPE_SWINGS", 0, x=.5))
    s.pic(S("s5-11", -.15), **m3("rescue_gave", 5.2, .44, zoom=1.35))
    s.pic(S("s5-11", 2.24), **ai("AI_02_HAND_REACHES", 4.7, x=.48))
    P = labels(s)
    s.over(0, P[1], title=["SIX PEOPLE", "ONE VEST"], y=300)
    s.over(P[1], P[2], stamp=["TRUE STORY", "FLIGHT 90 · 1982"], y=380)
    s.over(P[4] + .05, P[5], count="22", unit="YEARS OLD"); s.over(W("s5-04", "With", -.05), P[8], big="WITH TEETH", y=300)
    s.over(P[10] + .1, P[12], title=["SHE GAVE", "IT AWAY"], y=300)
    s.over(P[14], P[16], note="By the accounts we have"); s.over(P[16] + .1, P[17], big="BOTH LIVED", y=300)
    s.over(P[19] + .1, P[20], big="HER VEST", y=300); s.over(P[20] + .05, s.end, big="HIS ROPE", y=345); s.over(P[20], s.end, note="Sources: official report, survivors’ accounts")
    s.over(s.end - 3., s.end, endmark="Air Florida Flight 90, the whole story")
    s.music = [("Permafrost", 40, 0, S("s5-06", -.05), -24, .02, .6), ("sb_shemovedmountains", 60, S("s5-06", -.1), s.end, -25, .6, .3)]
    s.beds = [("river_ice_01", 0, s.end, -28, .01, .05, None), ("wind_cold_thin_01", 0, s.end, -33, .01, .1, None), ("rotor_near_01", S("s5-08", -.6), P[18], -27, .6, .6, [(P[13] - .5, -6), (P[13], 2), (P[15], -5), (P[16], -2), (P[18], -10)])]
    s.hits = [("splash_02", 0, -7, None), ("ep04_sub_hit_soft_01", 0, -7, None), ("ep04_sub_hit_soft_01", P[1], -8, None), ("ice_groan_01", P[3], -14, None), ("cloth_snap_01", P[5] + .1, -16, None), ("ice_groan_03", P[6], -14, None), ("plastic_tear_01", W("s5-04", "tear", 0), -5, None),
              ("splash_03", P[10] + .3, -13, None), ("ep04_sub_hit_soft_01", P[10], -9, None), ("splash_01", P[14] + .7, -13, None), ("rope_creak_01", P[15], -13, None), ("ep04_sub_hit_soft_01", P[16], -10, None), ("splash_03", P[20], -13, None)]
    return s


for n in sys.argv[2:] or ["1", "2", "3", "4", "5"]:
    s = {"1": short1, "2": short2, "3": short3, "4": short4, "5": short5}[n](); s.timeline(); s.mix()
    for p in s.pics: print(f"  {p['t0']:6.2f} {p['dur']:5.2f}  {p.get('clip') or p.get('photo') or p.get('flat')}")
