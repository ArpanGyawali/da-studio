"""Episode 05 mix, first pass (v1): narration + library music + beds + effects -> one stereo master.

    $PY -I mix05.py                 # writes bulk/mix/ep05_mix_v1.wav, cue_sheet.csv, mix_report.txt

Every cue is anchored to a narration line id from voice/timeline_en_v1.csv, never to programme time.
Design: SOUND_PLAN.md (clicks, wind, radio cards, silences, gates). Music: Scott Buckley, CC BY 4.0 (see sources.md).
No real radio recording is used: the radio lines are the narrator through radio_filter.py.
Phrase anchors are estimated from the position of the words in the line (no word timings yet).
"""
import csv
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import pyloudnorm as pyln
import soundfile as sf
from scipy import signal
from scipy.ndimage import minimum_filter1d, uniform_filter1d

HERE = Path(__file__).resolve().parent
EP = HERE.parent
sys.path.insert(0, str(HERE))
import radio_filter  # noqa: E402

SR = 48000
GEN = HERE / "bulk" / "sfx_gen"
MUS = HERE / "bulk" / "music_lib"
VID = HERE / "bulk" / "vidiq_lib"
OUT = HERE / "bulk" / "mix"
FFMPEG = os.environ.get("FFMPEG", str(EP.parents[1] / "remotion/node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe"))
PROGRAMME_END = 866.7  # the Remotion cut (edit/edl.json programmeEnd)
N = int(PROGRAMME_END * SR)
VOICE_LUFS, MASTER_LUFS, CEILING_DB = -16.0, -14.0, -2.0

# ---------- timeline ----------
TL = {r["id"]: (float(r["start"]), float(r["end"])) for r in csv.DictReader(open(EP / "voice/timeline_en_v1.csv", encoding="utf8"))}
TEXT = dict(l.rstrip("\n").split("|", 1) for l in open(EP / "voice/lines_en.txt", encoding="utf8") if "|" in l)


# Language of the narration. MIX_LANG=hi swaps only the voice (voice/ep05_hi_v2.wav, fitted to the English line
# starts): every cue stays on the English timeline, so the Hindi mix is in sync with the same picture. Only what
# follows the spoken words themselves (radio treatment, radio static and squelch, ducking) uses the Hindi line times.
LANG = os.environ.get("MIX_LANG", "en")
if LANG == "hi":
    VOICE_FILE, OUT_NAME, REPORT, CUE_SHEET = "voice/ep05_hi_v2.wav", "ep05_mix_hi_v1.wav", "mix_report_hi.txt", "cue_sheet_hi.csv"
    VTL = {r["id"]: (float(r["dub_start"]), float(r["dub_start"]) + float(r["dub_len"])) for r in csv.DictReader(open(EP / "voice/fit_hi_v2.csv", encoding="utf8"))}
    VTEXT = dict(l.rstrip("\n").split("|", 1) for l in open(EP / "voice/lines_hi.txt", encoding="utf-8-sig") if "|" in l and not l.startswith("#"))
    K09_QUOTE = "\"आपको मेरी आवाज़ कैसी आ रही है?\""
    assert set(VTL) == set(TL), sorted(set(VTL) ^ set(TL))
else:
    VOICE_FILE, OUT_NAME, REPORT, CUE_SHEET = "voice/ep05_en_v1.wav", "ep05_mix_v1.wav", "mix_report.txt", "cue_sheet.csv"
    VTL, VTEXT, K09_QUOTE = TL, TEXT, "How do you read?"


def VPH(i, words, edge="s", off=0.0):
    """Like PH, on the narration actually used (its own line times and text)."""
    t = VTEXT[i]
    k = t.index(words) + (len(words) if edge == "e" else 0)
    s, e = VTL[i]
    return s + (e - s) * k / len(t) + off


def snap_pause(v, t, lo, hi, reach=0.9):
    """Move an estimated phrase edge to the middle of the nearest pause in the voice (within reach s), if there is one."""
    a, b = int(max(lo, t - reach) * SR), int(min(hi, t + reach) * SR)
    w = int(0.02 * SR)
    seg = np.abs(v[a:b])
    if len(seg) < 4 * w:
        return t
    env = uniform_filter1d(seg, w)[::w]
    quiet = env < 0.06 * np.max(np.abs(v[int(lo * SR): int(hi * SR)]))
    best, run = None, None
    for k, q in enumerate(list(quiet) + [False]):
        if q and run is None:
            run = k
        elif not q and run is not None:
            if k - run >= 6:  # a pause of at least 0.12 s
                mid = (a + (run + k) / 2 * w) / SR
                if best is None or abs(mid - t) < abs(best - t):
                    best = mid
            run = None
    return t if best is None else best


def T(i, edge="s", off=0.0):
    return TL[i][0 if edge == "s" else 1] + off


def PH(i, words, edge="s", off=0.0):
    """Estimated time of a phrase inside line i (by character position)."""
    t = TEXT[i]
    k = t.index(words) + (len(words) if edge == "e" else 0)
    s, e = TL[i]
    return s + (e - s) * k / len(t) + off


# ---------- helpers ----------
def db(x):
    return 10 ** (x / 20)


def load(path, start=0.0, dur=None):
    """Any audio -> float32 stereo at SR. mp3 goes through ffmpeg (only the part needed)."""
    path = Path(path)
    if path.suffix == ".mp3":
        tmp = Path(tempfile.gettempdir()) / f"mix05_{path.stem}_{int(start * 10)}.wav"
        cmd = [FFMPEG, "-y", "-v", "error", "-ss", f"{start}", "-i", str(path)] + (["-t", f"{dur}"] if dur else []) + ["-ar", str(SR), "-ac", "2", str(tmp)]
        subprocess.run(cmd, check=True)
        x, _ = sf.read(tmp, dtype="float32", always_2d=True)
        tmp.unlink()
        return x
    x, sr = sf.read(path, dtype="float32", always_2d=True, start=int(start * SR), frames=int(dur * SR) if dur else -1)
    assert sr == SR, path
    return x if x.shape[1] == 2 else np.repeat(x, 2, axis=1)


def lufs(x):
    if len(x) < SR:
        x = np.concatenate([x, np.zeros((SR - len(x), x.shape[1]), x.dtype)])
    v = pyln.Meter(SR).integrated_loudness(x.astype(np.float64))
    return v if np.isfinite(v) else -70.0


def loop(x, n, xf=1.0):
    k = int(xf * SR)
    out = x.copy()
    w = np.linspace(0, 1, k, dtype=np.float32)[:, None]
    while len(out) < n:
        out = np.concatenate([out[:-k], out[-k:] * (1 - w) + x[:k] * w, x[k:]])
    return out[:n]


def fades(x, fin, fout):
    x = x.copy()
    a, b = min(int(fin * SR), len(x)), min(int(fout * SR), len(x))
    if a > 0:
        x[:a] *= np.linspace(0, 1, a, dtype=np.float32)[:, None] ** 2 if fin > 0.05 else np.linspace(0, 1, a, dtype=np.float32)[:, None]
    if b > 0:
        x[-b:] *= np.linspace(1, 0, b, dtype=np.float32)[:, None]
    return x


CUES = []


def put(bus, x, t, cid, name, level, why):
    i = int(round(t * SR))
    if i < 0:
        x, i = x[-i:], 0
    x = x[: max(0, N - i)]
    bus[i:i + len(x)] += x
    CUES.append(dict(id=cid, file=name, start=round(t, 2), end=round(t + len(x) / SR, 2), level=level, why=why))


# ---------- narration ----------
print("narration ...")
v, sr = sf.read(EP / VOICE_FILE, dtype="float64")
assert sr == SR
if v.ndim == 2:
    v = v.mean(axis=1)
v = signal.sosfiltfilt(signal.butter(2, 60, "hp", fs=SR, output="sos"), v)
RADIO = [("c05", None), ("d02", None), ("k16", None), ("d04", None), ("d15", None), ("k09", (K09_QUOTE,))]
radio_spans = []
for i, part in RADIO:
    if part is None:
        s, e = VTL[i][0] - 0.03, VTL[i][1] + 0.05
    elif LANG == "en":
        s, e = PH(i, part[0], "s", -0.25), PH(i, part[0], "e", 0.35)
    else:  # the quoted words sit between two pauses of the line: find them in the audio
        s = snap_pause(v, VPH(i, part[0], "s"), *VTL[i]) - 0.05
        e = snap_pause(v, VPH(i, part[0], "e"), *VTL[i]) + 0.05
        print(f"  radio quote in {i}: {s:.2f}-{e:.2f} (line {VTL[i][0]:.2f}-{VTL[i][1]:.2f}, by text {VPH(i, part[0], 's'):.2f}-{VPH(i, part[0], 'e'):.2f})")
    v = radio_filter.treat(v, SR, max(0, s), e)
    radio_spans.append((i, max(0, s), e))
v *= db(VOICE_LUFS - pyln.Meter(SR).integrated_loudness(v))
voice = np.zeros(N, np.float32)
voice[: min(N, len(v))] = v[:N]
del v

# speaking mask (1 while a line is spoken), smoothed: drives the ducking
mask = np.zeros(N, np.float32)
for s, e in VTL.values():
    mask[int(max(0, s - 0.12) * SR): int((e + 0.18) * SR)] = 1
mask = uniform_filter1d(mask, int(0.35 * SR))
radio_mask = np.zeros(N, np.float32)
for _, s, e in radio_spans:
    radio_mask[int(s * SR): int(e * SR)] = 1
radio_mask = uniform_filter1d(radio_mask, int(0.2 * SR))

music = np.zeros((N, 2), np.float32)
beds = np.zeros((N, 2), np.float32)
fx = np.zeros((N, 2), np.float32)

# ---------- music (Scott Buckley, CC BY 4.0) ----------
# (id, file, source offset s, start, end, un-ducked LUFS, fade in, fade out, why)
MUSIC = [
    ("MUS1", "sb_shemovedmountains.mp3", 0.0, T("p01", "s", -0.3), T("x01", "s", -0.2), -27, 0.8, 4.0, "the people on board; the calm before"),
    ("MUS3", "sb_decoherence.mp3", 130.0, T("x13", "s", -0.3), T("x18", "e", 0.6), -25, 2.0, 3.5, "the dive; nobody knows why"),
    ("MUS4", "sb_intervention_nomelody.mp3", 20.0, T("n01", "s", 0.0), T("n14", "s", -0.2), -28, 2.5, 2.5, "the hangar night, no theme yet"),
    ("MUS5", "sb_intervention.mp3", 20.0, T("n18", "s", 0.0), T("l08", "e", 2.0), -27, 2.5, 5.0, "he trusts his own bolt; runs to the next night"),
    ("MUS7", "Katabasis_I.mp3", 10.0, T("k03", "s", -0.3), T("d02", "s", -0.1), -24, 3.0, 2.5, "arms failing; low strings under the wind"),
    ("MUS8", "Katabasis_I.mp3", 230.0, T("k18", "s", 0.0), T("d06", "s", -0.2), -24, 3.0, 3.0, "they keep holding"),
    ("MUS10", "Permafrost.mp3", 130.0, T("d09", "s", -0.2), T("d04", "s", -0.3), -24, 1.5, 2.5, "he is alive"),
    ("MUS11", "TheLongDark.mp3", 60.0, T("a01", "s", -0.6), T("a14", "s", -0.3), -27, 3.0, 4.0, "aftermath"),
    ("MUS12", "sb_shemovedmountains.mp3", 312.7 - (PROGRAMME_END - T("z01", "s", -0.3)), T("z01", "s", -0.3), PROGRAMME_END, -24, 2.0, 0.5, "end screen: the first music returns and ends on its own"),
]
print("music ...")
for cid, f, off, s, e, tgt, fin, fout, why in MUSIC:
    x = load(MUS / f, off, e - s)
    g = min(tgt - lufs(x), 8.0)
    put(music, fades(x * db(g), fin, fout), s, cid, f, f"{tgt} LUFS", why)

# tacets inside the music: fade to nothing and back
def tacet(a, b, ramp=0.5):
    i, j, k = int(a * SR), int(b * SR), int(ramp * SR)
    music[i - k:i] *= np.linspace(1, 0, k, dtype=np.float32)[:, None]
    music[i:j] = 0
    music[j:j + k] *= np.linspace(0, 1, k, dtype=np.float32)[:, None]


CLICK_C = T("p03", "e", 0.6)
tacet(CLICK_C - 0.45, CLICK_C + 0.75, 0.4)                 # click (c): music ducks to nothing for 1.2 s
tacet(T("n27", "s", -0.5), T("n28", "e", 0.8), 0.5)       # the bolts tighten and slip: no music
music *= db(-7 * mask)[:, None]

# ---------- beds ----------
print("beds ...")


def bed(cid, f, s, e, tgt, fin, fout, why, bus=beds):
    x = load(GEN / f)
    x = loop(x, int((e - s) * SR))
    put(bus, fades(x * db(tgt - lufs(x[: 30 * SR])), fin, fout), s, cid, f, f"{tgt} LUFS", why)


def varied(f, n, rates=(1.0, 0.89, 1.07, 0.94, 1.12, 0.84)):
    """A long layer from a short library loop: each pass at a different speed, so its gust pattern never repeats exactly."""
    x = load(VID / f)
    out, k, i = x.copy(), int(1.5 * SR), 1
    w = np.linspace(0, 1, k, dtype=np.float32)[:, None]
    while len(out) < n:
        y = signal.resample_poly(x, 100, int(round(100 * rates[i % len(rates)])), axis=0).astype(np.float32)
        out = np.concatenate([out[:-k], out[-k:] * (1 - w) + y[:k] * w, y[k:]])
        i += 1
    return out[:n]


def layer(cid, f, s, e, tgt, fin, fout, why, bus):
    x = varied(f, int((e - s) * SR))
    put(bus, fades(x * db(tgt - lufs(x[: 30 * SR])), fin, fout), s, cid, f, f"{tgt} LUFS", why)


BANG = T("x02", "s", -0.25)
TOUCH = T("d13", "s", -0.6)
wind = np.zeros((N, 2), np.float32)
bed("A01", "wind_cockpit_high_01.flac", 0.0, T("c08", "e", 0.0), -25, 0.3, 0.005, "wind preview, cut dead on the last word", wind)
bed("A02", "wind_cockpit_high_01.flac", BANG + 0.2, T("n01", "s", 0.0), -20, 0.05, T("n01", "s") - T("x18", "s"), "the window is gone; pulled down over x18", wind)
bed("A03a", "wind_cockpit_high_01.flac", T("k01", "s", -0.4), T("k02", "s", 6.0), -21, 0.005, 6.0, "hard cut back to the cockpit", wind)
bed("A03b", "wind_cockpit_mid_01.flac", T("k02", "s", 0.0), T("k14", "s", 6.0), -23, 6.0, 6.0, "slower, lower", wind)
bed("A03c", "wind_cockpit_low_01.flac", T("k14", "s", 0.0), TOUCH + 6.5, -24, 6.0, 5.5, "approach; ends with the reverse thrust", wind)
bed("A03d", "wind_cold_thin_01.flac", T("c07", "s", 0.0), T("c07", "e", 1.6), -30, 1.0, 1.5, "minus seventeen", wind)
# the creator's pick (vidIQ "blizzard howl"): the howl on top of the bed where the wind is at its worst. It is a 9.5 s
# mono loop with 13 dB gusts, so it is a layer at varied speeds, not the bed itself.
layer("A01h", "nature-blizzard-howl-0729.wav", 0.0, T("c08", "e", 0.0), -29, 0.3, 0.005, "howl on the preview", wind)
layer("A02h", "nature-blizzard-howl-0729.wav", BANG + 0.25, T("x13", "s", 2.0), -25, 0.1, 5.0, "howl from the bang to the dive", wind)
layer("A03h", "nature-blizzard-howl-0729.wav", T("k01", "s", -0.4), T("k03", "s", 0.0), -27, 0.005, 6.0, "howl on the hard cut back", wind)
wind *= db(-6 * mask - 4 * radio_mask)[:, None]
beds += wind
del wind

tone = np.zeros((N, 2), np.float32)
layer("F02", "foley-airplane-cabin-cruise-0842.wav", T("s05", "s", 0.0), BANG, -35, 3.0, 0.005, "the cabin before the bang (vidIQ library, the creator's pick)", tone)
bed("F02b", "cabin_jet_01.flac", T("s05", "s", 0.0), BANG, -40, 3.0, 0.005, "stereo width under the mono cabin loop", tone)
bed("A04", "roomtone_hangar_01.flac", T("n01", "s", 0.0), T("n14", "s", 0.0), -40, 2.0, 0.5, "hangar", tone)
bed("A05", "roomtone_store_01.flac", T("n14", "s", 0.0), T("n18", "s", 0.0), -36, 0.3, 0.8, "the stores: no music", tone)
bed("A05b", "strip_light_01.flac", T("n14", "s", 0.0), T("n18", "s", 0.0), -42, 0.3, 0.8, "strip light", tone)
bed("A04b", "roomtone_hangar_01.flac", T("n18", "s", 0.0), T("l08", "e", 1.5), -42, 1.0, 2.0, "hangar", tone)
bed("A06", "roomtone_store_01.flac", T("n21", "e", 0.0), T("n24b", "e", 0.0), -40, 1.0, 1.0, "second store, nobody in it", tone)
bed("A08", "radar_room_01.flac", T("k09", "s", 0.0), T("k10", "e", 0.3), -36, 0.8, 1.0, "the controller's room", tone)
bed("A11", "roomtone_store_01.flac", T("e03", "s", -0.6), T("e06", "e", 0.0), -36, 0.6, 0.02, "the stores, close", tone)
bed("F01", "ep04_air_floor_04.flac", T("c08", "e", 1.0), PROGRAMME_END, -52, 1.0, 1.0, "air floor: never dead air outside the gates", tone)
tone *= db(-4 * mask)[:, None]
beds += tone
del tone

# radio static under the radio words only
for k, (i, s, e) in enumerate(radio_spans):
    x = load(GEN / "radio_static_bed_01.flac", 0, e - s)
    put(beds, fades(x * db(-40 - lufs(x)), 0.02, 0.02), s, f"R{k + 1}s", "radio_static_bed_01.flac", "-22 under the words", f"radio card {i}")

# ---------- one-shots (level = peak dBFS before the master) ----------
print("effects ...")


def hit(cid, f, t, peak, why, fout=0.0, dur=None, bus=fx, src=None, rate=1.0):
    x = load((src or GEN) / f)
    if rate != 1.0:
        x = signal.resample_poly(x, 100, int(round(100 * rate)), axis=0).astype(np.float32)
    if dur:
        x = x[: int(dur * SR)]
    x = x * db(peak) / (np.max(np.abs(x)) + 1e-9)
    put(bus, fades(x, 0, fout) if fout else x, t, cid, f, f"{peak} dBFS pk", why)


# the click motif: exactly six
hit("CL-a", "click-appliance-toggle-single-on-click-2453.wav", T("c08", "e", 0.35), -5, "click (a): in silence after 'They do not let go'", src=VID)
hit("CL-b", "click-appliance-toggle-single-on-click-2453.wav", PH("c03", "were holding", "s"), -7, "click (b): the 84th dot", src=VID)
hit("CL-c", "click-appliance-toggle-single-on-click-2453.wav", CLICK_C, -7, "click (c): 'Once.'", src=VID)
hit("SX14", "bolt_turn_01.flac", PH("n27", "They turn", "s", -0.1), -14, "they turn")
hit("CL-d", "click-appliance-toggle-single-on-click-2453.wav", T("n27", "e", 0.05), -5, "click (d): 'tighten'", src=VID)
SLIP = PH("n28", "So they slip.", "e", 0.1)
hit("SX15", "thread_ride_01.flac", SLIP, -12, "the thread rides over")
hit("CL-e", "click-appliance-toggle-single-on-click-2453.wav", SLIP + 1.25, -6, "click (e): the wrong double click, first", src=VID)
hit("CL-e2", "click-appliance-toggle-single-on-click-2453.wav", SLIP + 1.25 + 0.17, -9, "click (e): second, lower and softer: it has slipped", src=VID, rate=0.82)
hit("CL-f", "click-appliance-toggle-single-on-click-2453.wav", T("e06", "e", 1.2), -5, "click (f): inside the last silence", src=VID)

# the flight
hit("SX01", "cutlery_01.flac", T("s08", "s", 2.0), -24, "breakfast")
hit("SX02", "bang_01.flac", BANG, -1, "THE BANG: the loudest sound in the film")
hit("SX02b", "boom-explosive-impact-01.wav", BANG + 0.045, -3, "sharp front edge on the bang (vidIQ library), lined up with its peak", src=VID)
hit("SX02c", "ep04_sub_hit_soft_01.flac", BANG, -8, "weight under the bang")
hit("SX04", "decomp_rush_01.flac", BANG + 0.08, -6, "the air leaves")
hit("SX04b", "wind_gust_tear_01.flac", BANG + 0.2, -8, "tear")
hit("SX03", "trolley_rattle_01.flac", BANG + 0.5, -14, "cabin rattle")
hit("SX05", "ap_tone_01.flac", PH("x10", "switches off", "s"), -16, "autopilot disconnect (generated tone, not a recording)")
hit("SX18", "cloth_snap_01.flac", PH("d08", "kicking", "s"), -12, "the legs move")
hit("SX18b", "cloth_snap_02.flac", PH("d08", "kicking", "s", 0.38), -14, "again")
hit("SX19", "gear_clunks_01.flac", PH("d03", "landing gear", "e", 0.05), -12, "gear down")
for k, i in enumerate(("d05", "d05b", "d05c")):
    hit(f"P{k + 1}", "pulse_low_01.flac", T(i, "s", -0.15), -12, "distance call pulse")
hit("SX20", "tyres_touch_01.flac", TOUCH, -7, "wheels touch")
hit("SX21", "reverse_thrust_01.flac", TOUCH + 1.9, -11, "reverse thrust", fout=3.0)

# radio cards: squelch open before, close after; crackle in the gap after d04
for k, (i, s, e) in enumerate(radio_spans):
    hit(f"R{k + 1}o", f"radio_squelch_open_0{k % 3 + 1}.flac", s - 0.12, -16, f"radio card {i}: open")
    hit(f"R{k + 1}c", f"radio_squelch_close_0{k % 3 + 1}.flac", e - 0.05, -16, f"radio card {i}: close")
hit("R5x", "radio_crackle_01.flac", T("d04", "e", 0.25), -22, "empty channel after 'all the help I can get'", fout=0.4, dur=T("d05", "s") - T("d04", "e") - 0.5)

# the hangar night
hit("SX06", "tool_metal_01.flac", T("n04", "e", 0.05), -24, "work going on")
hit("SX07", "paper_slide_01.flac", PH("n11", "manual", "s"), -22, "the manual")
hit("SX06b", "tool_metal_02.flac", PH("n12", "Some are worn", "s"), -24, "old bolts out")
hit("SX09", "bolt_drawer_01.flac", PH("n13", "a drawer", "s", -0.6), -18, "the drawer")
hit("SX10", "van_drive_01.flac", T("n21", "s", 0.2), -20, "across the airfield", fout=1.5, dur=T("n21", "e") - T("n21", "s") + 0.6)
hit("SX11", "carousel_drawer_01.flac", T("n22", "s", 0.2), -20, "the carousel")
hit("SX12", "bolt_fingers_01.flac", PH("n24", "rolls them", "s"), -18, "rolled between the fingers")
hit("SX16", "speedbrace_01.flac", PH("n25", "go into", "s"), -20, "eighty-four go in")
hit("SX17", "bolt_cloth_01.flac", PH("n25", "The last six", "s", 0.3), -20, "old bolts put back")
hit("SX06c", "tool_metal_03.flac", T("n29", "s", 1.2), -24, "stretched across the nose")
hit("SX08", "paper_slide_02.flac", PH("n33", "signs", "s", 0.2), -20, "signed off")

# the end
# a gate never opens on a word: in Hindi these two lines end about 0.2 s after the English ones
G1 = (max(T("e02", "e"), VTL["e02"][1]) + 0.05, T("e02", "e", 0.45))
G4 = (max(T("e06", "e"), VTL["e06"][1]) + 0.05, T("e06", "e", 3.05))
hit("ST02", "rewind_05.flac", G1[1], -14, "back to the stores", dur=T("e03", "s") - G1[1] - 0.1, fout=0.3)
hit("SX22", "hangar_door_01.flac", T("e03", "s", -0.8), -22, "the stores, again", fout=2.0, dur=5.0)
fx *= db(-3 * mask)[:, None]

# ---------- gates: digital zero (G4 keeps only click f) ----------
click_f = int(T("e06", "e", 1.2) * SR)
keep = fx[click_f: click_f + int(0.3 * SR)].copy()
dead = [(T("c08", "e", 0.02), T("c08", "e", 0.33), "S1 before click (a)")] + [(G1[0], G1[1], "G1"), (G4[0], G4[1], "G4")]
for a, b, _ in dead:
    for bus in (music, beds, fx):
        bus[int(a * SR): int(b * SR)] = 0
fx[click_f: click_f + len(keep)] = keep
# nothing but the click for 0.4 s before and 0.8 s after click (a)
beds[int(T("c08", "e", 0.0) * SR): int(T("c08", "e", 1.0) * SR)] = 0

# ---------- sum, master ----------
print("master ...")
mix = music + beds + fx
mix += voice[:, None]
stems = {}
meter = pyln.Meter(SR)
for name, b in (("voice", np.repeat(voice[:, None], 2, 1)), ("music", music), ("beds", beds), ("fx", fx)):
    stems[name] = meter.integrated_loudness(b.astype(np.float64)) if name != "voice" else VOICE_LUFS


def limit(x, ceil_db):
    c = db(ceil_db)
    pk = np.max(np.abs(x), axis=1)
    g = np.minimum(1.0, c / np.maximum(pk, 1e-9)).astype(np.float32)
    w = int(0.006 * SR)
    g = uniform_filter1d(minimum_filter1d(g, 2 * w + 1), w)
    g = np.minimum(g, minimum_filter1d(g, 3))
    return x * g[:, None]


for _ in range(3):
    mix *= db(MASTER_LUFS - meter.integrated_loudness(mix.astype(np.float64)))
    mix = limit(mix, CEILING_DB)
L = meter.integrated_loudness(mix.astype(np.float64))
tp = 20 * np.log10(max(np.max(np.abs(signal.resample_poly(mix[i:i + 60 * SR].astype(np.float64), 4, 1, axis=0))) for i in range(0, N, 60 * SR)))


def win_lufs(x, a, b):
    seg = x[int(a * SR): int(b * SR)]
    seg = seg if seg.ndim == 2 else np.repeat(seg[:, None], 2, 1)
    return meter.integrated_loudness(seg.astype(np.float64))


def pk(x, a, b):
    return 20 * np.log10(np.max(np.abs(x[int(a * SR): int(b * SR)])) + 1e-9)


OUT.mkdir(parents=True, exist_ok=True)
sf.write(OUT / OUT_NAME, mix, SR, subtype="PCM_24")
rep = [
    f"{OUT_NAME}  {N / SR:.1f} s",
    f"integrated loudness {L:.2f} LUFS (target {MASTER_LUFS}); true peak {tp:.2f} dBTP (limit -1.0)",
    "stems before the master (LUFS): " + ", ".join(f"{k} {val:.1f}" for k, val in stems.items()),
    f"voice vs (music+beds+fx) in the flight, k03-k13: voice {win_lufs(voice, T('k03'), T('k13', 'e')):.1f}, rest {win_lufs(music + beds + fx, T('k03'), T('k13', 'e')):.1f} LUFS",
    f"voice vs rest right after the bang, x03-x12: voice {win_lufs(voice, T('x03'), T('x12', 'e')):.1f}, rest {win_lufs(music + beds + fx, T('x03'), T('x12', 'e')):.1f} LUFS",
    f"voice vs rest in the hangar, n18-n25: voice {win_lufs(voice, T('n18'), T('n25', 'e')):.1f}, rest {win_lufs(music + beds + fx, T('n18'), T('n25', 'e')):.1f} LUFS",
    f"peak at the bang {pk(mix, BANG, BANG + 1):.1f} dBFS; loudest other second: " + max(((pk(mix, s, s + 1), s) for s in range(0, int(PROGRAMME_END) - 1) if abs(s - BANG) > 2), key=lambda p: p[0]).__repr__(),
    "gates (peak dBFS, -180 = digital zero): " + ", ".join(f"{n} {pk(mix, a + 0.01, b - 0.01):.0f}" for a, b, n in dead[:2]) + f", G4 before the click {pk(mix, G4[0] + 0.01, T('e06', 'e', 1.15)):.0f}",
    f"cues: {len(CUES)}; clicks: {sum(c['id'].startswith('CL-') and not c['id'].endswith('2') for c in CUES)}",
]
(HERE / REPORT).write_text("\n".join(rep) + "\n", encoding="utf8")
with open(HERE / CUE_SHEET, "w", newline="", encoding="utf8") as fh:
    w = csv.DictWriter(fh, fieldnames=["id", "file", "start", "end", "level", "why"])
    w.writeheader()
    w.writerows(sorted(CUES, key=lambda c: c["start"]))
print("\n".join(rep))
