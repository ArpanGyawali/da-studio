"""Episode 07 mix: narration + library music + beds + effects -> one stereo master.
    $PY -I mix07.py       -> bulk/mix/ep07_mix_v2.wav, cue_sheet.csv, mix_report.txt
Every cue hangs on a line id, on the measured time of a spoken word (voice/words_en_v3.csv) or on a shot of the cut, never on
programme time. Design: SOUND_PLAN.md. Music: Scott Buckley, CC BY 4.0. Method from episode 06 (mix06.py).
"""
import csv, json, subprocess, tempfile
from pathlib import Path
import numpy as np, pyloudnorm as pyln, soundfile as sf
from scipy import signal
from scipy.ndimage import minimum_filter1d, uniform_filter1d
import imageio_ffmpeg

HERE = Path(__file__).resolve().parent; EP = HERE.parent; REPO = EP.parents[1]; EPS = EP.parent
SR = 48000
GEN, OUT = HERE / "bulk/sfx_gen", HERE / "bulk/mix"
GENS = [GEN] + [EPS / p / "sound/bulk/sfx_gen" for p in ("06-air-florida-90", "05-ba-5390", "04-koepcke-lansa-508")]
MUS = EPS / "05-ba-5390/sound/bulk/music_lib"
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
VOICE_LUFS, MASTER_LUFS, CEILING_DB = -16.0, -14.0, -3.1

rd = lambda p: csv.DictReader(open(EP / "voice" / p, encoding="utf8"))
TL = {r["id"]: (float(r["start"]), float(r["end"]), float(r["gap_after"])) for r in rd("timeline_en_v3.csv")}
TEXT = dict(l.rstrip("\n").split("|", 1) for l in open(EP / "voice/lines_en.txt", encoding="utf8") if "|" in l)
WORDS = {}
for r in rd("words_en_v3.csv"): WORDS.setdefault(r["id"], []).append((int(r["char"]), float(r["start"])))
CUT = json.load(open(REPO / "remotion/src/Ep07Edit/cut07.json", encoding="utf8"))


def S(i, off=0.0): return TL[i][0] + off
def E(i, off=0.0): return TL[i][1] + off
def G(i, off=0.0): return TL[i][1] + TL[i][2] + off
def P(i, k, off=0.0): return next(s["from"] for s in CUT["shots"] if s["line"] == i and s["k"] == k) / 30 + off  # start of a shot


def W(i, words, off=0.0):
    k = TEXT[i].index(words); return [t for c, t in WORDS[i] if c <= k + 1][-1] + off


FILM, END = CUT["film"] / 30, CUT["frames"] / 30
N = int(round(END * SR))
db = lambda x: 10 ** (x / 20)
meter = pyln.Meter(SR)


def load(path, start=0.0, dur=None):
    path = Path(path)
    if path.suffix == ".mp3":
        tmp = Path(tempfile.gettempdir()) / f"mix07_{path.stem}_{int(start * 10)}.wav"
        subprocess.run([FFMPEG, "-y", "-v", "error", "-ss", f"{start}", "-i", str(path), "-t", f"{dur}", "-ar", str(SR), "-ac", "2", str(tmp)], check=True)
        x, _ = sf.read(tmp, dtype="float32", always_2d=True); tmp.unlink(); return x
    x, sr = sf.read(path, dtype="float32", always_2d=True); assert sr == SR, path
    return x if x.shape[1] == 2 else np.repeat(x, 2, axis=1)


def find(f): return next(g / f"{f}.flac" for g in GENS if (g / f"{f}.flac").exists())


def lufs(x):
    if len(x) < SR: x = np.concatenate([x, np.zeros((SR - len(x), 2), x.dtype)])
    v = meter.integrated_loudness(x.astype(np.float64)); return v if np.isfinite(v) else -70.0


def loop(x, n, xf=1.0):
    k = int(xf * SR); w = np.linspace(0, 1, k, dtype=np.float32)[:, None]; out = x.copy()
    while len(out) < n: out = np.concatenate([out[:-k], out[-k:] * np.sqrt(1 - w) + x[:k] * np.sqrt(w), x[k:]])
    return out[:n]


def fades(x, fin, fout):
    x = x.copy(); a, b = min(int(fin * SR), len(x)), min(int(fout * SR), len(x))
    if a: x[:a] *= np.linspace(0, 1, a, dtype=np.float32)[:, None] ** (2 if fin > .05 else 1)
    if b: x[-b:] *= np.linspace(1, 0, b, dtype=np.float32)[:, None]
    return x


CUES = []


def put(bus, x, t, cid, name, level, why):
    i = max(0, int(round(t * SR))); x = x[:max(0, N - i)]; bus[i:i + len(x)] += x
    CUES.append(dict(id=cid, file=name, start=round(t, 2), end=round(t + len(x) / SR, 2), level=level, why=why))


# ---------- narration ----------
v, sr = sf.read(EP / "voice/ep07_en_v3.wav" if (EP / "voice/ep07_en_v3.wav").exists() else REPO / "remotion/public/episodes/07/voice/ep07_en_v3.wav", dtype="float64"); v = v if v.ndim == 1 else v.mean(1)
if sr != SR: v = signal.resample_poly(v, SR, sr)
v = signal.sosfiltfilt(signal.butter(2, 60, "hp", fs=SR, output="sos"), v)
v *= db(VOICE_LUFS - meter.integrated_loudness(v))
voice = np.zeros(N, np.float32); voice[:min(N, len(v))] = v[:N]; del v
mask = np.zeros(N, np.float32)
for s, e, _ in TL.values(): mask[int(max(0, s - .12) * SR): int((e + .18) * SR)] = 1
mask = uniform_filter1d(mask, int(.35 * SR))
music, beds, fx = (np.zeros((N, 2), np.float32) for _ in range(3))

# ---------- music ----------
DARK, KAT, DEC, NOM, PERM, SHE, ANA = "TheLongDark", "Katabasis_I", "sb_decoherence", "sb_intervention_nomelody", "Permafrost", "sb_shemovedmountains", "Anabasis_I"
WAVE = E("v06", .3)  # the wave breaks here, in the gap after "the top of a wave"
MUSIC = [  # id, track, source offset, start, end, LUFS before ducking, fade in, fade out, why
    ("M01", KAT, 62, 0.0, E("o29", .12), -24, .03, .08, "the haul, from the first frame; cut dead after 'nobody can give him orders any more'"),
    ("M02", DARK, 4, S("m12", -.5), E("t02", .5), -25, 2.0, 2.0, "he will need this man again; the ship in the ice"),
    ("M03", DEC, 116, S("t03", -.3), E("t08", .5), -24, 1.0, 1.5, "the flood and the wall"),
    ("M04", NOM, 0, S("c01", -.1), E("c04", .1), -29, 1.5, .10, "the cat; cut dead before the shooting"),
    ("M05", ANA, 12, S("b01", -.4), E("b06", .6), -27, 2.5, 2.0, "steady work"),
    ("M06", KAT, 300, S("f01", -.2), E("f05", .5), -27, 2.0, 2.0, "the march"),
    ("M07", PERM, 0, S("p01", -.6), E("p04", .5), -29, 2.5, 2.0, "Patience Camp: cold, waiting"),
    ("M08", NOM, 98, S("e06", -.4), E("e08", .3), -29, 2.5, 1.2, "does he get a place"),
    ("M09", ANA, 236, S("e10", -.4), E("e16", .3), -27, 2.5, 1.8, "the deck, out of almost nothing"),
    ("M10", DEC, 334, S("v05", -.3), E("v06", .05), -25, 7.0, .04, "midnight, rising slowly; cut dead at 'the top of a wave'"),
    ("M11", SHE, 0, S("v10", -.4), E("s01", .5), -26, 2.0, 2.0, "land, and what Shackleton wrote about him"),
    ("M12", PERM, 62, S("l01", -.1), E("l04", .4), -29, 2.0, 2.0, "the wrong side of the island"),
    ("M13", SHE, 142, S("l13", -.3), E("l16", 1.2), -25, 2.0, 2.5, "rescue: the music opens"),
    ("M14", NOM, 18, S("d01", -.1), E("d02", .25), -30, 1.5, .6, "the medal"),
    ("M15", DARK, 36, S("d08", -.3), E("d09", .5), -30, 2.5, 2.0, "the two cases, the same music for both"),
    ("M16", NOM, 60, S("r02", -.3), E("r05", .3), -32, 2.0, 2.0, "the lens, barely there"),
    ("M17", KAT, 258, S("w01", -.2), E("w04", .2), -28, 2.5, .8, "Wellington; gone before his sentence"),
    ("M18", SHE, 42, S("w09", -.3), E("w13", 1.0), -26, 2.5, 2.5, "the funeral, the stone, the other medal"),
    ("M19", SHE, 292.7, FILM, END, -24, 1.5, .5, "end screen"),
]
for cid, f, off, s, e, tgt, fin, fout, why in MUSIC:
    x = load(MUS / f"{f}.mp3", off, e - s); put(music, fades(x * db(min(tgt - lufs(x), 10)), fin, fout), s, cid, f, f"{tgt} LUFS", why)
music *= db(1.5 - 7 * mask)[:, None]


# ---------- beds ----------
def bed(cid, f, s, e, tgt, fin, fout, why, env=None):
    x = load(find(f)); g = db(tgt - lufs(x)); x = loop(x, int((e - s) * SR)) * g
    if env is not None: x *= db(np.interp(np.arange(len(x)) / SR + s, *zip(*env)))[:, None].astype(np.float32)
    put(tmp, fades(x, fin, fout), s, cid, f, f"{tgt} LUFS", why)


STOP = W("o23", "lets go", -.05)
ICE, GALE, SEA, SURF, THIN = "wind_ice_01", "wind_sea_01", "sea_open_01", "surf_01", "wind_cold_thin_01"
tmp = np.zeros((N, 2), np.float32)
bed("H01", "haul_01", 0.0, STOP, -24, .02, .12, "the boat is dragged; stops with him")
bed("H02", "haul_01", S("o24", .05), W("o24", "He says no", -.1), -27, .4, .15, "the order is: keep pulling; stops at his no")
bed("H03", "haul_01", W("m07", "The boats move", -.1), G("m07", -.2), -25, .3, .9, "the boats move again")
bed("H04", "haul_01", S("f02", -.3), W("f03", "says no", -.05), -33, 1.5, .1, "eighteen men, one boat at a time; stops at his no")
bed("W01", ICE, 0.0, E("o29", .2), -33, .05, .5, "wind over the ice")
bed("W02", ICE, E("o29", .05), S("m12", .5), -30, .4, 3.0, "the stand-off: wind, and no music", [(E("o29"), 2), (E("o29", .8), 5), (S("o30"), 0), (E("o33"), 0), (E("o33", 1), 4), (S("m02"), 0), (E("m05"), 0), (E("m05", 1), 4), (S("m06"), 0)])
bed("W03", ICE, S("t01", -.5), E("t02", .5), -36, 1.5, 1.5, "the ship in the ice")
bed("W04", ICE, S("c03"), S("b01", .5), -33, 3.0, 2.0, "after the order; empty snow", [(S("c03"), -4), (E("c05"), 0), (E("c05", .8), 4), (S("c06"), 0)])
bed("W05", ICE, S("f01", -.3), S("f06", 1), -37, 2.0, 2.0, "the march")
bed("W06", THIN, S("p01", -.3), E("p05", .5), -37, 2.0, 1.5, "Patience Camp")
bed("W07", GALE, S("e01", -.3), E("e18", .5), -38, 2.0, 1.0, "Elephant Island", [(S("e01"), 0), (S("e06"), 0), (S("e06", 1), 5), (E("e06"), 3), (S("e09"), 0)])
bed("W08", GALE, S("v01", -.5), E("v08", .02), -31, .8, .01, "a gale in the rigging", [(S("v01"), 0), (S("v02"), -7), (E("v02"), -7), (S("v03"), 0), (S("v05"), 0), (E("v06"), 2), (S("v08"), 0)])
bed("W09", ICE, S("l01", -.3), S("l10", 1.5), -36, 2.0, 2.0, "South Georgia; stays, faint, under the letter", [(S("l05"), 0), (S("l06"), -3), (E("l06", .2), -3), (S("l07"), -8), (E("l08"), -8), (S("l09"), -2)])
bed("B01", "roomtone_store_01", S("m08", -.3), S("p01", .3), -37, 1.0, 1.5, "a quiet room: his book, his diary")
bed("B02", "roomtone_store_01", S("d02", .5), S("d08", 1.0), -37, 1.5, 2.0, "a quiet room: the list")
bed("W12", THIN, W("w04", "a visitor"), S("w09", .5), -37, 2.5, 2.5, "his sentence, and the one from the ice")
bed("W10", THIN, S("l10"), S("l13", 1.0), -36, 2.0, 2.0, "the middle of the night")
bed("W11", ICE, S("z01", -.5), E("z05", .05), -31, .8, .02, "back on the ice; ends with the question", [(S("z01"), 0), (S("z03"), -2), (S("z05"), -2), (E("z05"), -4)])
bed("S01", SEA, S("v01", -.6), E("v08", .02), -27, 1.0, .01, "the open sea", [(S("v01"), 0), (S("v02"), -6), (E("v02"), -6), (S("v03"), 0), (S("v05"), 0), (S("v08"), 2)])
bed("S02", SEA, S("v09", -.05), S("v10", .5), -30, 1.2, 1.0, "she lives")
bed("S03", SURF, W("p06", "they reach", -1.5), E("e16"), -36, 3.0, 2.0, "Elephant Island", [(S("p06"), 2), (E("p07"), 2), (S("e01"), 0), (S("e09"), -4)])
bed("S04", SURF, S("e16"), G("e18"), -30, 2.0, 1.0, "the launch")
bed("S05", SURF, S("v10", -.3), E("v10", 1.5), -31, 1.5, 2.5, "a beach")
bed("S06", SURF, S("l15", -.3), E("l15", .8), -37, 2.0, 2.0, "Elephant Island, still waiting")
bed("C01", "canvas_01", S("v01", -.3), E("v08", .02), -34, .8, .01, "canvas snapping", [(S("v01"), 0), (S("v02"), 3), (S("v05"), 0), (S("v07"), 2)])
bed("L01", "trickle_01", W("t03", "Water", -.3), E("t05", .4), -31, .8, 1.5, "water comes in")
bed("L02", "trickle_01", S("t07", -.3), E("t08"), -35, .8, 1.5, "and keeps coming")
bed("L03", "trickle_01", S("v02", -.2), E("v02", .3), -28, .3, .6, "the deck leaks")
bed("F01", "fire_crackle_01", P("e11", 1, -.3), E("e11", .4), -31, .5, .6, "the blubber fire")
bed("Q01", "river_ice_01", S("w02", -.3), E("w04", .6), -36, 1.5, 1.2, "under the wharf")
bed("N01", "one_note_01", W("l17", "On the other side", -.5), E("l17", .05), -31, .5, .05, "the music thins to one note")
bed("A01", "air_floor_04", 0.0, FILM, -52, 1.0, .5, "air floor: never dead air outside the silences")
tmp *= db(-5 * mask)[:, None]; beds += tmp; del tmp


# ---------- one-shots (peak dBFS before the master) ----------
def hit(cid, f, t, peak, why, fout=0.0, dur=None):
    x = load(find(f)); x = x[:int(dur * SR)] if dur else x
    put(fx, fades(x * db(peak) / np.abs(x).max(), 0, fout), t, cid, f, f"{peak} dBFS pk", why)


# THE HAMMER, the film's motif: heard only when he builds. Four places.
HAM = [("t04", P("t04", 0), (.38, 1.52, 2.66), -11, "the wall in the flooded hold"), ("b04", W("b04", "he raises"), (.1, .85, 1.55, 2.3), -14, "the sides of the boat"),
       ("e13", S("e13"), (.55, 1.15, 1.75, 2.3, 2.85), -14, "the deck"), ("r01", W("r01", "everything", .9), (0,), -15, "everything he built: one blow, far off")]
for a, (i, t0, at, pk, why) in enumerate(HAM):
    for k, t in enumerate(at): hit(f"HAM{a + 1}.{k + 1}", f"hammer_0{k % 4 + 1}", t0 + t, pk - (k % 2), why)
SUB = "ep04_sub_hit_soft_01"
hit("X01", "rope_creak_01", .25, -17, "the rope is tight"); hit("X02", "rope_creak_01", S("o23", .1), -17, "last pull", .1, .8)
hit("X03", "rope_fall_01", P("o23", 1, .85), -11, "the rope is in the snow"); hit("X04", "ice_groan_02", W("o30", "before the ice"), -20, "the ice under them")
hit("X37", "timber_03", P("o21", 1, -.05), -15, "the real ship, breaking"); hit("X38", "ice_crack_01", P("o24", 2, .45), -13, "the bow slams into the ice")
hit("X05", "paper_slide_01", W("m02", "a sheet", -.1), -20, "the contract"); hit("X06", "paper_slide_02", P("m04", 1, .1), -21, "its words")
hit("X07", "rewind_05", S("m14", 1.4), -20, "nine weeks back", .5, 2.6); hit("X08", "timber_03", S("t01", .6), -17, "the ship is squeezed"); hit("X09", "timber_01", W("t03", "the ice twists", -.1), -14, "her stern is twisted")
hit("X10", "timber_02", E("t06", .1), -15, "the wall takes the load"); hit("X11", "timber_03", W("t07", "But the ice", -.2), -15, "the ice keeps coming"); hit("X12", "ice_crack_01", S("t08", -.3), -16, "off the ship")
hit("X13", "saw_01", W("b03", "a saw", -.1), -20, "his tools", .3, 2.6); hit("X14", "timber_02", W("f06", "she has all", -.2), -19, "the boat has opened up")
hit("X15", "paper_slide_02", S("f08", -.3), -21, "one printed copy"); hit("X16", "paper_slide_01", S("f09", -.3), -21, "another")
hit("X17", "ice_crack_01", S("p06", -.35), -11, "the ice opens"); hit("X18", "ice_groan_01", S("p06", 1.6), -21, "and moves")
hit("X19", "big_wave_01", P("e17", 1, 1.3 - 6.0), -19, "the surf throws him", 1.5, 10); hit("X20", "splash_01", P("e17", 1, 1.75), -13, "into the sea")
hit("X21", "frost_01", S("v03", .3), -20, "the spray freezes"); hit("X22", "timber_02", S("v03", 3.6), -21, "she moves like a log")
for k, t in enumerate((1.05, 2.35)): hit(f"X23{'ab'[k]}", f"chip_0{k + 1}", P("v04", 0, t), -13, "chipping the ice off")
hit("X24", "chip_03", W("v04", "straight", -.1), -11, "one slip")
for k, (i, t) in enumerate(((0, .3), (0, 1.5), (1, .85), (1, 1.95))): hit(f"X26{'abcd'[k]}", f"splash_0{k % 3 + 1}", P("v08", i, t), -17, "bailing")
hit("X27", "saw_01", W("l02", "He cuts", -.1), -19, "he cuts off his own work"); hit("X28", "screw_01", W("l03", "through the", -.2), -21, "screws through the soles")
hit("X29", "paper_slide_01", S("l05", .9), -19, "the letter"); hit("X30", "steps_snow_01", S("l12", .5), -23, "he walks with them", 1.5, 9.0)
hit("X31", SUB, E("l07", .15), -14, "'in charge of this party'"); hit("X32", "paper_slide_02", S("d03", -.3), -20, "the list")
hit("X33", SUB, E("d04", .05), -13, "his name"); hit("X34", "paper_slide_01", P("z04", 0, .3), -20, "the list again")
hit("X35", "rewind_05", E("w14", .25), -12, "the Rewind, back to the ice", .25, 3.0); hit("X36", "rope_fall_01", S("z01", 4.25), -14, "he stops, again")
fx *= db(-3 * mask)[:, None]
# the wave goes past the duck: it climbs under his last words, breaks where nobody speaks, and is pushed down for the next line
x = load(find("big_wave_01")); t = WAVE - 6.0 + np.arange(len(x)) / SR
x *= db(np.interp(t, [S("v06"), E("v06"), WAVE, S("v07", -.3), S("v07", .05), S("v07", 6)], [-16, -10, 0, -1, -17, -12]))[:, None].astype(np.float32)
put(fx, x * db(-2.0) / np.abs(x).max(), WAVE - 6.0, "X25", "big_wave_01", "-2 dBFS pk", "THE WAVE: the loudest sound of the film")  # higher than this goes over 0 dB once it is AAC

# ---------- silences: digital zero ----------
GATES = [("black water, before 'She lives'", E("v08", .12), S("v09", -.06)), ("after the three names", E("l17", .12), S("d01", -.12)),
         ("before 'And Harry McNish'", E("d03", .2), S("d04", -.04)), ("the empty line on the list", E("z05", .12), FILM)]
for _, a, b in GATES:
    for bus in (music, beds, fx):
        k = int(.06 * SR); i = int(a * SR); bus[i - k:i] *= np.linspace(1, 0, k, dtype=np.float32)[:, None]; bus[i:int(b * SR)] = 0

# ---------- master ----------
rest = music + beds + fx; mix = rest + voice[:, None]


def limit(x, c):
    g = np.minimum(1, db(c) / np.maximum(np.abs(x).max(1), 1e-9)).astype(np.float32); w = int(.006 * SR)
    return x * np.minimum(uniform_filter1d(minimum_filter1d(g, 2 * w + 1), w), minimum_filter1d(g, 3))[:, None]


CEIL = np.full(N, CEILING_DB, np.float32); CEIL[int((WAVE - .3) * SR):int((WAVE + 1.2) * SR)] = -5.5  # dense noise overshoots by several dB once it is AAC
for _ in range(5): mix = limit(mix * db(MASTER_LUFS - meter.integrated_loudness(mix.astype(np.float64))), CEIL)
L = meter.integrated_loudness(mix.astype(np.float64))
tp = 20 * np.log10(max(np.abs(signal.resample_poly(mix[i:i + 60 * SR], 4, 1, axis=0)).max() for i in range(0, N, 60 * SR)))
OUT.mkdir(parents=True, exist_ok=True)
sf.write(OUT / "ep07_mix_v2.wav", mix, SR, subtype="PCM_24"); sf.write(OUT / "ep07_rest_v2.wav", np.clip(rest, -1, 1), SR, subtype="PCM_16")

pk = lambda x, a, b: 20 * np.log10(np.abs(x[int(a * SR):int(b * SR)]).max() + 1e-9)
hp = signal.butter(2, 200, "hp", fs=SR, output="sos"); lv = lambda z: 10 * np.log10((signal.sosfilt(hp, z) ** 2).mean() + 1e-12)
gap = sorted((round(lv(voice[int(s * SR):int(e * SR)]) - lv(rest[int(s * SR):int(e * SR)].mean(1)), 1), i) for i, (s, e, _) in TL.items())
peaks = sorted(((round(pk(mix, t, t + 1), 1), t) for t in range(int(END) - 1)), reverse=True)[:5]
quiet = [t for t in range(0, int(FILM) - 1) if pk(rest, t, t + 1) < -60]
rep = [f"ep07_mix_v2.wav {N / SR:.2f} s (film {FILM:.2f} + end screen {END - FILM:.2f})", f"integrated {L:.2f} LUFS (target -14); true peak {tp:.2f} dBTP (limit -1)",
       "voice over everything else, dB above 200 Hz, closest lines: " + ", ".join(f"{i} {g}" for g, i in gap[:12]) + f"; median {gap[len(gap) // 2][0]}",
       "silences, peak dBFS (-180 = digital zero): " + ", ".join(f"{n} {pk(mix, a + .005, b - .005):.0f} ({b - a:.1f} s)" for n, a, b in GATES),
       f"the wave, peak {pk(mix, WAVE, WAVE + 1):.1f} dBFS at {WAVE:.1f} s; loudest seconds: {peaks}", f"hammer: {sum(len(h[2]) for h in HAM)} blows in {len(HAM)} places",
       f"cues: {len(CUES)}; seconds with almost nothing under the voice: {quiet}"]
(HERE / "mix_report.txt").write_text("\n".join(rep) + "\n", encoding="utf8")
with open(HERE / "cue_sheet.csv", "w", newline="", encoding="utf8") as fh:
    w = csv.DictWriter(fh, fieldnames=["id", "file", "start", "end", "level", "why"]); w.writeheader(); w.writerows(sorted(CUES, key=lambda c: c["start"]))
print("\n".join(rep))
print("background, dB RMS per 10 s:", " ".join(f"{10 * np.log10((rest[t * SR:(t + 10) * SR] ** 2).mean() + 1e-12):.0f}" for t in range(0, int(END) - 9, 10)))
