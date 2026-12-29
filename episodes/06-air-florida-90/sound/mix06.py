"""Episode 06 mix: narration + library music + beds + effects -> one stereo master.
    $PY -I mix06.py       -> bulk/mix/ep06_mix_v1.wav (+ _music, _fx stems), cue_sheet.csv, mix_report.txt
Every cue hangs on a line id or on the measured time of a spoken word (voice/words_en_v1.csv), never on programme time.
Design: SOUND_PLAN.md. Music: Scott Buckley, CC BY 4.0. Method from episode 05 (mix05.py).
"""
import csv, os, subprocess, tempfile
from pathlib import Path
import numpy as np, pyloudnorm as pyln, soundfile as sf
from scipy import signal
from scipy.ndimage import minimum_filter1d, uniform_filter1d

HERE = Path(__file__).resolve().parent; EP = HERE.parent; REPO = EP.parents[1]
SR = 48000
GEN, OUT = HERE / "bulk/sfx_gen", HERE / "bulk/mix"
E5 = REPO / "episodes/05-ba-5390/sound/bulk"; GEN5, MUS = E5 / "sfx_gen", E5 / "music_lib"
FFMPEG = os.environ.get("FFMPEG", str(REPO / "remotion/node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe"))
VOICE_LUFS, MASTER_LUFS, CEILING_DB = -16.0, -14.0, -3.1

rd = lambda p: csv.DictReader(open(EP / "voice" / p, encoding="utf8"))
TL = {r["id"]: (float(r["start"]), float(r["end"]), float(r["gap_after"])) for r in rd("timeline_en_v1.csv")}
TEXT = dict(l.rstrip("\n").split("|", 1) for l in open(EP / "voice/lines_en.txt", encoding="utf8") if "|" in l)
WORDS = {}
for r in rd("words_en_v1.csv"): WORDS.setdefault(r["id"], []).append((int(r["char"]), float(r["start"])))


# MIX_LANG=hi swaps only the voice. Every line starts on its English time, so starts and spoken-word cues stay with the
# picture; a cue on the END of a line waits for whichever language ends later.
LANG = os.environ.get("MIX_LANG", "en"); SUF = "" if LANG == "en" else f"_{LANG}"
VTL = {i: (s, e) for i, (s, e, _) in TL.items()} if LANG == "en" else {r["id"]: (float(r["dub_start"]), float(r["dub_start"]) + float(r["dub_len"])) for r in rd(f"fit_{LANG}_v1.csv")}


def S(i, off=0.0): return TL[i][0] + off
def E(i, off=0.0): return max(TL[i][1], VTL[i][1]) + off
def G(i, off=0.0): return TL[i][1] + TL[i][2] + off


def W(i, words, off=0.0):
    k = TEXT[i].index(words); return [t for c, t in WORDS[i] if c <= k + 1][-1] + off


MEMORIAL = G("e04"); END_SCREEN = MEMORIAL + 5; END = END_SCREEN + 20  # as plan06.ts
N = int(round(END * 30) / 30 * SR)
db = lambda x: 10 ** (x / 20)
meter = pyln.Meter(SR)


def load(path, start=0.0, dur=None):
    path = Path(path)
    if path.suffix == ".mp3":
        tmp = Path(tempfile.gettempdir()) / f"mix06_{path.stem}_{int(start * 10)}.wav"
        subprocess.run([FFMPEG, "-y", "-v", "error", "-ss", f"{start}", "-i", str(path), "-t", f"{dur}", "-ar", str(SR), "-ac", "2", str(tmp)], check=True)
        x, _ = sf.read(tmp, dtype="float32", always_2d=True); tmp.unlink(); return x
    x, sr = sf.read(path, dtype="float32", always_2d=True); assert sr == SR, path
    return x if x.shape[1] == 2 else np.repeat(x, 2, axis=1)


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
v, sr = sf.read(EP / f"voice/ep06_{LANG}_v1.wav", dtype="float64"); v = v if v.ndim == 1 else v.mean(1)
if sr != SR: v = signal.resample_poly(v, SR, sr)
v = signal.sosfiltfilt(signal.butter(2, 60, "hp", fs=SR, output="sos"), v)
v *= db(VOICE_LUFS - meter.integrated_loudness(v))
voice = np.zeros(N, np.float32); voice[:min(N, len(v))] = v[:N]; del v
mask = np.zeros(N, np.float32)
for s, e in VTL.values(): mask[int(max(0, s - .12) * SR): int((e + .18) * SR)] = 1
mask = uniform_filter1d(mask, int(.35 * SR))
music, beds, fx = (np.zeros((N, 2), np.float32) for _ in range(3))

# ---------- music ----------
WHITE = S("f05", -.1) + 1.5  # the picture goes white here
REWIND = G("a04", -3.1)
TITLE = G("o16", -4.1)  # the title card
KAT, DEC, NOM, DARK, PERM, SHE, ANA = "Katabasis_I", "sb_decoherence", "sb_intervention_nomelody", "TheLongDark", "Permafrost", "sb_shemovedmountains", "Anabasis_I"
MUSIC = [  # id, track, source offset, start, end, LUFS before ducking, fade in, fade out, why
    ("M01", KAT, 40, 0.0, G("o13", .1), -24, .03, 1.2, "the rope: tension from the first frame"),
    ("M02", DEC, 126, TITLE, S("c11", -.12), -23, .15, .10, "title card and the take-off run; cut dead before 'I don't know'"),
    ("M03", NOM, 20, S("c13", -.4), E("c16", .8), -28, 2.0, 2.0, "why nobody stopped"),
    ("M04", DARK, 0, W("t01", "That answer", -.2), S("t11", -.15), -26, 2.0, .10, "the snow; cut dead before 'Off'"),
    ("M05", DEC, 350, S("f01", -.2), WHITE, -24, 1.5, .01, "twenty-four seconds"),
    ("M06", KAT, 200, E("s06", .4), E("s14", .6), -26, 3.0, 2.5, "low pulse: she will not be the last"),
    ("M07", KAT, 290, S("w05", -.6), S("w15", -.1), -25, 2.0, 2.0, "over the river"),
    ("M08", DEC, 260, S("w15", -1.2), E("w26", .3), -23, 2.0, .5, "faster: one line, three people"),
    ("M09", PERM, 0, S("g01", -.6), E("g04", .6), -27, 2.5, 2.0, "cold: under the ice, the gauge"),
    ("M10", NOM, 0, S("n01", -.3), E("n11", 1.0), -29, 3.0, 2.5, "thin: the man nobody could name"),
    ("M11", SHE, 0, S("n14", -.3), E("n21", 1.4), -26, 2.5, 3.0, "warm, very low: his name"),
    ("M12", NOM, 95, S("l02", -.3), E("l05", .4), -31, 3.0, 2.5, "the lens, barely there"),
    ("M13", ANA, 0, S("a01", -.3), REWIND, -26, 2.5, .3, "what stayed"),
    ("M14", SHE, 312.7 - (END - END_SCREEN), END_SCREEN, END, -24, 1.5, .5, "end screen"),
]
for cid, f, off, s, e, tgt, fin, fout, why in MUSIC:
    x = load(MUS / f"{f}.mp3", off, e - s); put(music, fades(x * db(min(tgt - lufs(x), 8)), fin, fout), s, cid, f, f"{tgt} LUFS", why)
music *= db(1.5 - 7 * mask)[:, None]


# ---------- beds ----------
def bed(cid, f, s, e, tgt, fin, fout, why, env=None):
    p = GEN / f"{f}.flac"; p = p if p.exists() else GEN5 / f"{f}.flac"
    x = load(p); g = db(tgt - lufs(x)); x = loop(x, int((e - s) * SR)) * g
    if env is not None: x *= db(np.interp(np.arange(len(x)) / SR + s, *zip(*env)))[:, None].astype(np.float32)
    put(tmp, fades(x, fin, fout), s, cid, f, f"{tgt} LUFS", why)


GONE = E("r03", .05); HEAR = W("s15", "Then they hear")
tmp = np.zeros((N, 2), np.float32)  # the rotor: the film's thread
bed("R01", "rotor_near_01", 0.0, G("o13", -.2), -25, .02, 2.2, "first sound of the film", [(0, 1), (S("o11"), 0), (S("o13"), 0), (E("o13"), -6)])
bed("R02", "rotor_far_01", HEAR - .5, S("w01", 2.0), -27, 3.5, 2.5, "'then they hear a helicopter'")
bed("R03", "rotor_near_01", S("w05", -.3), GONE, -27, .8, 1.6, "Eagle One over the river, until he is gone",
    [(S("w05"), 0), (S("w26"), -1), (E("w26", .5), 1), (S("r01"), 2), (E("r01"), 2), (S("r02"), -2), (GONE - 1.2, -6), (GONE, -20)])
bed("R04", "rotor_far_01", S("e01", -.3), E("e04", .9), -27, 2.0, .7, "back at the rope")
tmp *= db(-5 * mask)[:, None]; beds += tmp
tmp = np.zeros((N, 2), np.float32)
JET_END = E("c12", 1.4)
bed("J01", "cabin_jet_01", S("o14", -.3), S("c01", 1.0), -34, .8, 1.5, "on the jet, engines idling")
bed("J02", "jet_roar_01", S("c01", -.6), JET_END, -23, 1.5, 1.6, "the take-off run", [(S("c01"), -4), (S("c10"), 0), (S("c11"), -5), (S("c12"), 1), (E("c12"), 2)])
bed("J03", "jet_roar_01", S("f01", -.8), WHITE, -23, .8, .005, "barely flying", [(S("f01"), 0), (S("f03"), -2), (WHITE, 3)])
bed("W01", "wind_cold_thin_01", 0.0, G("o13"), -36, .3, 1.5, "ice wind")
bed("W08", "wind_cold_thin_01", TITLE, S("c01"), -30, .3, .8, "title card, over the river")
bed("W02", "wind_cold_thin_01", W("t01", "in the snow", -1.5), S("t11", -.1), -36, 2.0, .1, "forty-nine minutes of snow")
bed("W03", "wind_cold_thin_01", S("s01", -1.2), S("w01"), -33, 1.5, 3.0, "over the ice: small sounds only")
bed("W04", "wind_cold_thin_01", S("w05"), GONE, -37, 2.0, .6, "ice wind")
bed("W05", "wind_cold_thin_01", S("r04", -.9), S("g01", 2.0), -34, 1.2, 3.0, "after he is gone")
bed("W06", "wind_cold_thin_01", E("n17"), E("n21", 1.4), -38, 2.0, 2.0, "still water")
bed("W07", "wind_cold_thin_01", S("e01", -.3), MEMORIAL, -34, 1.5, 1.2, "the river again")
bed("I01", "river_ice_01", 0.0, G("o13"), -34, .05, 1.5, "water between the slabs")
bed("I02", "river_ice_01", S("s01", -1.2), S("w01"), -30, 1.5, 2.5, "water between the slabs")
bed("I03", "river_ice_01", S("w08"), GONE, -34, 2.0, .6, "water between the slabs")
bed("I04", "river_ice_01", S("r04", -.9), S("g01"), -32, 1.2, 2.0, "water between the slabs")
bed("I05", "river_ice_01", S("e01", -.3), MEMORIAL, -31, .5, 1.2, "water between the slabs")
bed("U01", "underwater_01", W("w20", "Her hands", .4), S("w21", .3), -29, .6, 1.0, "under water, then air")
bed("P01", "roomtone_store_01", S("w01", .5), S("w04", -.2), -39, 1.5, .6, "the hangar office")
bed("P02", "roomtone_store_01", S("n04", -.3), S("n08"), -40, 1.0, 1.0, "a table; a hospital room")
bed("K01", "column_shake_01", W("f01", "the control", -.1), E("f01", .3), -27, .02, .5, "the control column shakes")
bed("K02", "column_shake_01", S("f03", -.3), WHITE, -31, .6, .005, "and does not stop")
bed("B01", "runway_bumps_01", S("c01", -.3), S("c12", 5.2), -29, 1.0, .05, "wheels on the runway, until they lift")
bed("F01", "ep04_air_floor_04", 0.0, MEMORIAL, -52, 1.0, .5, "air floor: never dead air outside the silences")
tmp *= db(-4 * mask)[:, None]; beds += tmp; del tmp


# ---------- one-shots (peak dBFS before the master) ----------
def hit(cid, f, t, peak, why, fout=0.0, dur=None):
    p = GEN / f"{f}.flac"; p = p if p.exists() else GEN5 / f"{f}.flac"
    x = load(p); x = x[:int(dur * SR)] if dur else x
    put(fx, fades(x * db(peak) / np.abs(x).max(), 0, fout), t, cid, f, f"{peak} dBFS pk", why)


hit("X01", "splash_01", .03, -9, "the ring hits the ice: first frame")
hit("X02", "rope_creak_01", S("o04", .1), -20, "the rope swings")
hit("X04", "splash_03", W("o11", "down again", .5), -16, "the rope, again")
hit("X05", "ice_groan_01", E("o13", -.2), -18, "one man left")
hit("X06", "ep04_sub_hit_soft_01", TITLE, -7, "title card")
AH, T0 = W("c09", '"Ah'), G("c08", -.1)
for k in range(9): hit(f"T{k + 1}", "tick_01", T0 + (AH - T0) * k / 9, -17, "nine seconds")
hit("X07", "ep04_sub_hit_soft_01", E("c11", .1), -10, "I don't know")
hit("X08", "rewind_05", W("t01", "That answer", .3), -22, "the clock runs back", .6, 3.4)
hit("X09", "flap_board_01", S("t02", -.05), -21, "departure board"); hit("X10", "flap_board_01", W("t02", "Snow"), -19, "airport closed")
hit("X11", "ice_groan_02", S("t04", 1.0), -24, "snow on the wing")
hit("X12", "click_01", E("t11", .18), -7, "the switch, alone in silence")
for k, i in enumerate(("s02", "s09", "s12")): hit(f"X13{'abc'[k]}", f"ice_groan_0{k + 1}", S(i, 2.2), -21, "ice moving")
hit("X14", "plastic_tear_01", W("s05", "So they", -.2), -15, "the packet")
hit("X15", "rope_creak_01", W("s09", "Then he", -.2), -18, "Olian's line is at its end")
hit("X16", "phone_ring_01", W("w02", "phone", -.9), -15, "the phone"); hit("X17", "rotor_start_01", E("w04", .05), -13, "he goes", 2.0, 6.0)
hit("X18", "splash_01", W("w08", "It reaches"), -17, "the ring lands"); hit("X19", "rope_creak_01", S("w15", .8), -17, "three people on two lines")
hit("X20", "line_snap_01", S("w17", -.3), -9, "the hold is lost"); hit("X21", "splash_02", S("w17", .05), -9, "back into the water"); hit("X22", "splash_01", S("w17", .6), -11, "both of them")
hit("X23", "splash_03", W("w20", "Her hands", .3), -14, "she goes under"); hit("X24", "splash_02", W("w21", "swims", -.1), -9, "Skutnik goes in")
hit("X25", "splash_03", W("w23", "over his skids"), -16, "skids in the water"); hit("X26", "rope_creak_01", W("w25", '"was his', -.1), -14, "the cord takes weight")
hit("X27", "ice_groan_03", S("r02", -1.4), -15, "the wreckage has moved")
hit("X28", "frost_01", W("g02", "it had blocked", -.6), -20, "the probe ices over")
hit("X29", "ep04_sub_hit_soft_01", E("g05", .2), -12, "he was right")
hit("X30", "paper_slide_01", S("n04", 1.6), -20, "the photograph"); hit("X31", "paper_slide_02", S("n05", 1.1), -20, "pushed away"); hit("X32", "paper_slide_01", S("n14", .3), -22, "the letter")
hit("X33", "rewind_05", REWIND, -12, "the Rewind, back to the rope", .25, 3.0)
hit("X34", "splash_03", W("e01", "into the", .2), -16, "the ring comes down"); hit("X36", "frost_01", S("e03", -.1), -20, "the cold", .6, 2.8); hit("X35", "rope_creak_01", E("e04", 1.2), -17, "the rope swings; nobody answers")
fx *= db(-3 * mask)[:, None]

# ---------- silences: digital zero ----------
GATES = [("white, after 'I know it'", max(WHITE, E("f05", .05)), S("f06", -.12)), ("he is gone", GONE + .0, GONE + 1.7), ("before 'Off'", S("t11", -.05), S("t11", -.01)), ("memorial", MEMORIAL + .1, END_SCREEN)]
for _, a, b in GATES:
    for bus in (music, beds, fx): bus[int(a * SR):int(b * SR)] = 0
for b_ in (int(GATES[0][2] * SR), int(GATES[1][2] * SR)):  # come back softly
    k = int(.5 * SR); w = np.linspace(0, 1, k, dtype=np.float32)[:, None]
    for bus in (music, beds): bus[b_:b_ + k] *= w

# ---------- master ----------
rest = music + beds + fx; mix = rest + voice[:, None]


def limit(x, c):
    g = np.minimum(1, db(c) / np.maximum(np.abs(x).max(1), 1e-9)).astype(np.float32); w = int(.006 * SR)
    return x * np.minimum(uniform_filter1d(minimum_filter1d(g, 2 * w + 1), w), minimum_filter1d(g, 3))[:, None]


for _ in range(3): mix = limit(mix * db(MASTER_LUFS - meter.integrated_loudness(mix.astype(np.float64))), CEILING_DB)
L = meter.integrated_loudness(mix.astype(np.float64))
tp = 20 * np.log10(max(np.abs(signal.resample_poly(mix[i:i + 60 * SR], 4, 1, axis=0)).max() for i in range(0, N, 60 * SR)))
OUT.mkdir(parents=True, exist_ok=True)
sf.write(OUT / f"ep06_mix{SUF}_v1.wav", mix, SR, subtype="PCM_24"); sf.write(OUT / f"ep06_rest{SUF}_v1.wav", np.clip(rest, -1, 1), SR, subtype="PCM_16")

pk = lambda x, a, b: 20 * np.log10(np.abs(x[int(a * SR):int(b * SR)]).max() + 1e-9)
gap = []
for i, (s, e) in VTL.items():  # voice against everything else, line by line
    q = voice[int(s * SR):int(e * SR)]; r = rest[int(s * SR):int(e * SR)].mean(1); lv = lambda z: 10 * np.log10((signal.sosfilt(signal.butter(2, 200, "hp", fs=SR, output="sos"), z) ** 2).mean() + 1e-12)
    gap.append((round(lv(q) - lv(r), 1), i))
gap.sort()
peaks = sorted(((round(pk(mix, t, t + 1), 1), t) for t in range(int(END) - 1)), reverse=True)[:5]
rep = [f"ep06_mix{SUF}_v1.wav {N / SR:.2f} s", f"integrated {L:.2f} LUFS (target -14); true peak {tp:.2f} dBTP (limit -1)",
       "voice over everything else, dB above 200 Hz, closest lines: " + ", ".join(f"{i} {g}" for g, i in gap[:10]) + f"; median {gap[len(gap) // 2][0]}",
       "silences, peak dBFS (-180 = digital zero): " + ", ".join(f"{n} {pk(mix, a + .005, b - .005):.0f} ({b - a:.1f} s)" for n, a, b in GATES),
       f"loudest seconds: {peaks}", f"cues: {len(CUES)}"]
(HERE / f"mix_report{SUF}.txt").write_text("\n".join(rep) + "\n", encoding="utf8")
with open(HERE / f"cue_sheet{SUF}.csv", "w", newline="", encoding="utf8") as fh:
    w = csv.DictWriter(fh, fieldnames=["id", "file", "start", "end", "level", "why"]); w.writeheader(); w.writerows(sorted(CUES, key=lambda c: c["start"]))
print("\n".join(rep))
# level of the background through the film (LUFS-like, 10 s steps)
print("background, dB RMS per 10 s:", " ".join(f"{10 * np.log10((rest[t * SR:(t + 10) * SR] ** 2).mean() + 1e-12):.0f}" for t in range(0, int(END) - 9, 10)))
