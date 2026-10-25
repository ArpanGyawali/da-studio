"""Original score for episode 01 (Everest 1996): four cues, MUS1-MUS4, composed in code and owned by
the channel. Nothing here imitates or quotes an existing piece.

    PY=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin/python   # mido + fluidsynth live here
    $PY compose_score.py            # all four cues
    $PY compose_score.py MUS3       # one cue

Pipeline (seeded, so the same code gives the same files):
  1. Slots: MUS1-MUS4 and the lens-1 tick (K07) come from ../../cue_sheet.csv, so the cues follow
     the narration if it is re-timed. Swells, motif notes and chord changes are anchored to narration
     gaps through timings.py (the same phrase anchors cues.py uses).
  2. Notes -> one MIDI file per part (midi/MUSn_<part>.mid) plus a multi-track MUSn.mid for a DAW.
     Humanised: per-note timing (sd 8-20 ms), velocity and length jitter, rolled piano chords,
     sustain pedal (CC64) changes on the harmony, string swells on CC11.
  3. Each part is rendered dry by FluidSynth with MuseScore_General.sf2 (MIT; piano samples public
     domain), plus two synthesised layers for MUS2 (sub pulse, air pad).
  4. Per cue: part gains -> synthetic stereo hall (convolution) -> HPF 30 Hz -> "voice pocket" EQ
     (-3 dB at 2.5 kHz, -1.5 dB at 250 Hz) -> gentle 2:1 compression -> musical fades ->
     -23 LUFS integrated (like the library beds), true peak <= -3 dBTP -> exactly the slot length.
  Outputs: MUSn_<slug>.wav (48 kHz stereo 24-bit), MUSn_<slug>.mp3 (256 kbps), score_report.json.

THE LEITMOTIF ("the way down"): tonic - fifth up - step down - minor third down - step down to tonic.
In E: E4 B4 A4 F#4 E4. Intervals +7, -2, -3, -2 semitones. Rhythm at 60 bpm: eighth pickup, dotted
quarter, eighth, quarter, half (the long fifth is the summit, the three falling steps the descent).
  hint     (MUS1): first three notes only, ends on the 4th degree (a question)
  broken   (MUS3): first four notes scattered across the gaps between lines, the tonic never arrives
  complete (MUS4): all five, harmonised C - D - E major (bVI - bVII - I), the resolution
"""
import csv
import json
import shutil
import subprocess
import sys
import zlib
from collections import defaultdict
from pathlib import Path

import mido
import numpy as np
import pyloudnorm as pyln
import soundfile as sf
from scipy import signal

HERE = Path(__file__).resolve().parent
SOUND = HERE.parents[1]
REPO = SOUND.parents[2]
sys.path.insert(0, str(SOUND))
import timings  # noqa: E402

SR = 48000
SEED = 1996
SF2 = REPO / "data" / "raw" / "soundfonts" / "MuseScore_General.sf2"
ENV_BIN = Path("/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin")
FLUID = str(ENV_BIN / "fluidsynth") if (ENV_BIN / "fluidsynth").exists() else shutil.which("fluidsynth")
FF = "/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/lib/python3.9/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2"
CUE_LUFS, CUE_TP = -23.0, -3.0
MIDI_DIR = HERE / "midi"
TMP = HERE / "_render"

# GM programs (MuseScore_General): 0 Grand Piano (public-domain samples), 42 Cello, 43 Contrabass,
# 45 Pizzicato strings, 49 Slow strings (FluidR3, MIT). pan = CC10.
PARTS = {"piano": dict(prog=0, pan=58), "strings": dict(prog=49, pan=72), "cello": dict(prog=42, pan=50),
         "bass": dict(prog=43, pan=64), "pizz": dict(prog=45, pan=44)}
HUMAN_SD = {"piano": 0.008, "strings": 0.020, "cello": 0.015, "bass": 0.015, "pizz": 0.010}

# the leitmotif in beats (60 bpm = seconds): (onset, length, semitones above the tonic)
MOTIF = [(0.0, 0.5, 0), (0.5, 1.5, 7), (2.0, 0.5, 5), (2.5, 1.0, 2), (3.5, 2.5, 0)]


def mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12)


# ----------------------------------------------------------------------------- slots + anchors
def load_slots():
    rows = {r["cue_id"]: r for r in csv.DictReader(open(SOUND / "cue_sheet.csv"))}
    slots = {k: (float(rows[k]["start_s"]), float(rows[k]["end_s"])) for k in ("MUS1", "MUS2", "MUS3", "MUS4")}
    k07 = float(rows["K07"]["start_s"]) if "K07" in rows else None
    return slots, k07


WAV, ROWS, VER = timings.load()
TL = timings.Timeline(ROWS, timings.wav_seconds(WAV))


def at(phrase, edge="s", off=0.0, after=None):
    """Time where `phrase` starts/ends (+off); with `after`, the first occurrence starting at or after it."""
    n = 1
    while True:
        r = TL.find(phrase, n)
        if r is None:
            raise KeyError(f"anchor not found in narration: {phrase!r}")
        if after is None or r[0] >= after - 1e-6:
            return (r[0] if edge == "s" else r[1]) + off
        n += 1


def speech_in(t0, t1):
    return [(r["start"], r["end"]) for r in TL.lines if r["end"] > t0 and r["start"] < t1]


def gaps_in(t0, t1, min_len=0.45):
    """Pauses between lines inside [t0, t1] (absolute s)."""
    sp = speech_in(t0, t1)
    out, last = [], t0
    for s, e in sp:
        if s - last >= min_len:
            out.append((last, s))
        last = max(last, e)
    if t1 - last >= min_len:
        out.append((last, t1))
    return out


# ----------------------------------------------------------------------------- score model
class Score:
    def __init__(self, name, slug, start, length, bpm, seed):
        self.name, self.slug, self.t0, self.length, self.bpm = name, slug, start, length, bpm
        self.notes = defaultdict(list)    # part -> [(t, dur, pitch, vel)]
        self.ccs = defaultdict(list)      # part -> [(t, cc, value)]
        self.rng = np.random.default_rng(seed)
        self.synth = {}                   # numpy layers: name -> stereo array
        self.marks = []                   # (rel_s, what) for the report

    def rel(self, t_abs):
        return t_abs - self.t0

    def note(self, part, t, dur, pitch, vel, human=True):
        if human:
            t += float(np.clip(self.rng.normal(0, HUMAN_SD[part]), -0.03, 0.03))
            vel += int(self.rng.integers(-4, 5))
            dur *= float(self.rng.uniform(0.96, 1.04))
        t = max(0.0, t)
        dur = min(dur, self.length - t)
        if dur > 0.02:
            self.notes[part].append((t, dur, int(pitch), int(np.clip(vel, 1, 127))))

    def chord(self, part, t, dur, pitches, vel, roll=0.0):
        for i, p in enumerate(sorted(pitches)):
            r = roll * i * float(self.rng.uniform(0.7, 1.3)) if roll else 0.0
            self.note(part, t + r, dur - r, p, vel - (2 if i and part == "piano" else 0))

    def cc(self, part, t, num, val):
        self.ccs[part].append((max(0.0, t), num, int(np.clip(val, 0, 127))))

    def ramp(self, part, keys, num=11, rate=20):
        """Piecewise-linear controller curve from keyframes [(t, value)], sent at `rate` Hz."""
        keys = sorted(keys)
        ts = np.arange(keys[0][0], keys[-1][0] + 1e-9, 1 / rate)
        vs = np.interp(ts, [k[0] for k in keys], [k[1] for k in keys])
        last = None
        for t, v in zip(ts, vs):
            v = int(round(v))
            if v != last:
                self.cc(part, t, num, v)
                last = v

    def pedal(self, changes, end):
        """Sustain pedal: down at the first time, a quick re-pedal (lift 70 ms) at each later change."""
        self.cc("piano", changes[0], 64, 127)
        for t in changes[1:]:
            self.cc("piano", t - 0.07, 64, 0)
            self.cc("piano", t, 64, 127)
        self.cc("piano", end, 64, 0)

    def motif(self, t, tonic, vel, upto=5, stretch=1.0, spacing=None, part="piano"):
        """Leitmotif from time t; `upto` notes; `spacing` = explicit onsets (broken form)."""
        for i, (on, ln, iv) in enumerate(MOTIF[:upto]):
            ts = spacing[i] if spacing else t + on * stretch
            ln2 = ln * stretch * (1.6 if spacing else 1.0)
            self.note(part, ts, ln2, tonic + iv, vel + (6 if iv == 7 else 0) - (4 if i == 0 else 0))
            self.marks.append((round(ts, 2), f"motif note {i + 1} ({['E', 'B', 'A', 'F#', 'E'][i]})"))


# ----------------------------------------------------------------------------- numpy synth layers
def sub_pulse(length, hits, seed):
    """Soft sub thumps (root in octave 1, plus octave) with a slight pitch drop: the 'minimal pulse'."""
    rng = np.random.default_rng(seed)
    out = np.zeros(int(round(length * SR)))
    m = int(0.9 * SR)
    tt = np.arange(m) / SR
    for t, f, a in hits:
        i = int(t * SR)
        if i + m > len(out):
            continue
        f0 = f * (1.0 + 0.06 * np.exp(-tt / 0.03))
        ph = 2 * np.pi * np.cumsum(f0) / SR
        env = np.minimum(1, tt / 0.012) * np.exp(-tt / 0.28)
        x = (np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)) * env
        out[i:i + m] += np.tanh(1.6 * x) / 1.6 * a * rng.uniform(0.92, 1.05)
    return np.stack([out, out], 1)


def air_pad(length, chords, seed, cutoff=420.0):
    """Detuned band-limited saws on chord tones, low-passed and breathing slowly; chords cross-fade.
    chords: [(t0, t1, [midi...])]."""
    rng = np.random.default_rng(seed)
    n = int(round(length * SR))
    t = np.arange(n) / SR
    out = np.zeros((n, 2))
    for c0, c1, pitches in chords:
        i0, i1 = int(max(0, c0 - 1.5) * SR), min(n, int((c1 + 1.5) * SR))
        tt = t[i0:i1]
        env = np.clip((tt - (c0 - 1.5)) / 3.0, 0, 1) * np.clip(((c1 + 1.5) - tt) / 3.0, 0, 1)
        env = 0.5 - 0.5 * np.cos(np.pi * env)
        for p in pitches:
            f = mtof(p)
            for ch in range(2):
                for det in (-0.07, 0.07):
                    ff = f * 2 ** ((det + rng.normal(0, 0.01)) / 12)
                    ph0 = rng.uniform(0, 2 * np.pi)
                    x = np.zeros(len(tt))
                    for h in range(1, int(min(24, 2400 / ff)) + 1):
                        x += np.sin(2 * np.pi * h * ff * tt + h * ph0) / h
                    out[i0:i1, ch] += x * env / len(pitches)
    sos = signal.butter(2, cutoff, "lowpass", fs=SR, output="sos")
    out = signal.sosfiltfilt(sos, out, axis=0)
    lfo = 0.8 + 0.2 * np.sin(2 * np.pi * t / 9.0 + rng.uniform(0, 6))
    return out * lfo[:, None]


# ----------------------------------------------------------------------------- the four cues
def compose_mus1(s0, s1):
    """Setup: E dorian, 75 bpm, slow pulse; low strings + sparse piano; motif HINTED twice."""
    L = s1 - s0
    sc = Score("MUS1", "setup", s0, L, 75, SEED + 1)
    bar = 3.2
    org = -1.6  # bar grid: downbeats fall in the gaps after 'Stick to it.', 'get back down alive.', 'cut his fee'

    def db(k):
        return org + bar * k

    V = {  # bass, cello, strings (soft, high), piano droplet tones
        "Em9": ([28], [40, 47], [71, 78], [76, 78, 79, 83]),
        "Cmaj7": ([36], [43, 52], [71, 76], [76, 79, 83, 74]),
        "D69": ([38], [45, 54], [69, 76], [74, 76, 78, 81]),
        "Em": ([28], [40, 47], [67, 71], [76, 79, 83, 78]),
        "Am9": ([33], [45, 52], [67, 71], [72, 76, 79, 83]),
        "Em7": ([28], [40, 47], [67, 74], [74, 76, 79, 83]),
    }
    sec = [(0.0, "Em9"), (db(10), "Cmaj7"), (db(13), "D69"), (db(15), "Em"), (db(18), "Cmaj7"), (db(21), "Am9"),
           (db(25), "Em"), (db(29), "Cmaj7"), (db(31), "D69"), (db(33), "Em7")]
    ends = [s[0] for s in sec[1:]] + [L - 2.6]
    for (t, name), e in zip(sec, ends):
        b, c, st, _ = V[name]
        for p in b:
            sc.note("bass", t, e - t + 0.15, p, 48)
        sc.chord("cello", t, e - t + 0.15, c, 52)
        sc.chord("strings", t, e - t + 0.25, st, 44)
        sc.marks.append((round(t, 2), f"chord {name}"))
    # slow pulse: piano root (octave 2) on every downbeat; pizz on beat 3 from the second team on
    roots = {"Em9": 40, "Cmaj7": 36, "D69": 38, "Em": 40, "Am9": 45, "Em7": 40}

    def chord_at(t):
        cur = sec[0][1]
        for t0, nm in sec:
            if t >= t0 - 1e-6:
                cur = nm
        return cur

    k = 1
    while db(k) < L - 5.5:
        t = db(k)
        sc.note("piano", t, 2.6, roots[chord_at(t)], 33 if k % 2 else 29)
        if t >= db(25):
            r = roots[chord_at(t)]
            sc.note("pizz", t + 1.6, 0.5, r - 12 if r >= 40 else r, 40)
        k += 1
    # motif hints in the two gaps: after "get back down alive." and after "two thousand dollars."
    hints = []
    for ph in ("The trick is to get back down alive", "about two thousand dollars"):
        g = sc.rel(at(ph, "e"))
        q = 0.4
        tp = org + np.ceil((g + 0.25 - org) / q) * q   # pickup on the first 8th >= 0.25 s into the gap
        hints.append(tp)
        sc.motif(tp, 76, 40, upto=3, stretch=0.8)  # E5 B5 A5 at 75 bpm (beat = 0.8 s)
    # piano droplets: one soft high note in each other gap (call and response with the narrator)
    rng = sc.rng
    for g0, g1 in gaps_in(s0, s1, 0.5):
        t = sc.rel(g0) + 0.18
        if any(abs(t - h) < 2.0 for h in hints) or t > L - 4 or t < 0.3:
            continue
        sc.note("piano", t, 2.4, int(rng.choice(V[chord_at(t)][3])), int(rng.integers(30, 40)))
        sc.marks.append((round(t, 2), "piano droplet in gap"))
    # pedal: down from the start, re-pedal on every downbeat
    sc.pedal([0.05] + [db(k) for k in range(1, 40) if 0.2 < db(k) < L - 4.0], L - 1.0)
    # dynamics: fade-in, a lift on each hint, decrescendo to the end
    for part in ("strings", "cello", "bass"):
        base = {"strings": 72, "cello": 80, "bass": 78}[part]
        keys = [(0.0, 20), (6.0, base)]
        for h in hints:
            keys += [(h - 2.0, base), (h + 0.8, base + 14), (h + 4.5, base)]
        keys += [(db(33), base), (L - 2.5, 18), (L, 0)]
        sc.ramp(part, keys)
    return sc


def compose_mus2(s0, s1, k07):
    """Lens 1: E minor, 60 bpm locked to the clock tick; a B4 anchor ostinato, sub pulse, air pad."""
    L = s1 - s0
    sc = Score("MUS2", "lens1", s0, L, 60, SEED + 2)
    beat0 = (k07 - s0) % 1.0 if k07 else 0.35   # tick phase inside the slot
    tick_bar = sc.rel(k07) if k07 else 35.35
    dn = tick_bar - 4 * np.floor(tick_bar / 4)      # first downbeat (the tick bar is a downbeat)
    while dn - 4 > -4:
        dn -= 4

    def bt(bar, b=0.0):
        return dn + 4 * bar + b

    tick_k = int(round((tick_bar - dn) / 4))
    # chords per bar index (bar 0 = first downbeat >= 0 after shifting back)
    prog = {}
    plan = [(-1, "Em9"), (0, "Em9"), (1, "Em9"), (2, "Cmaj7"), (3, "Em9"), (4, "Am9"), (5, "Am9"), (6, "Cmaj7"),
            (7, "Bsus4"), (8, "Em9"), (9, "Em9"), (10, "Am9"), (11, "Am9"), (12, "Cmaj7"), (13, "Bsus4"),
            (14, "G"), (15, "Cmaj7"), (16, "Em7"), (17, "Em7")]
    shift = tick_k - 8
    for b, nm in plan:
        prog[b + shift] = nm
    OST = {"Em9": [78, 76, 79], "Cmaj7": [76, 79, 74], "Am9": [76, 72, 79], "Bsus4": [76, 78, 76],
           "G": [74, 79, 78], "Em7": [74, 79, 76]}
    ROOT = {"Em9": 28, "Cmaj7": 36, "Am9": 33, "Bsus4": 35, "G": 31, "Em7": 28}
    CEL = {"Em9": [40, 47], "Cmaj7": [36, 43], "Am9": [45, 52], "Bsus4": [35, 42], "G": [43, 50], "Em7": [40, 47]}
    STR = {"Em9": [71, 78], "Cmaj7": [71, 76], "Am9": [72, 76], "Bsus4": [71, 76], "G": [71, 74], "Em7": [74, 79]}
    bars = sorted(prog)
    swell_t = sc.rel(at("That's when good people keep going", "e"))
    swell_beat = dn + np.ceil(swell_t + 0.3 - dn)  # first beat >= 0.3 s into the pause
    hits, pad = [], []
    for b in bars:
        nm = prog[b]
        t0, t1 = bt(b), bt(b + 1)
        if t1 <= 0 or t0 >= L:
            continue
        rel_tick = b - tick_k
        # ostinato (B4 anchor + moving upper note); density follows the argument
        if rel_tick <= -8:
            pattern = "quarters"
        elif rel_tick in (0,):
            pattern = "offbeats"
        elif rel_tick == 1:
            pattern = "offbeats_then_full"
        elif rel_tick >= 7:
            pattern = "quarters" if rel_tick == 7 else "sparse"
        elif rel_tick == -1:
            pattern = "quarters"
        else:
            pattern = "eighths"
        up = OST[nm]
        for i in range(8):
            t = t0 + 0.5 * i
            if t < 0.3 or t > L - 3.6:
                continue
            on_beat = i % 2 == 0
            if pattern == "quarters" and not on_beat:
                continue
            if pattern == "sparse" and i not in (0, 3):
                continue
            if pattern == "offbeats" and on_beat:
                continue
            if pattern == "offbeats_then_full" and on_beat and t < swell_beat:
                continue
            p = 71 if on_beat else up[(i // 2) % 3]
            v = (25 if on_beat else 30) + (4 if i == 0 else 0)
            sc.note("piano", t, 0.38 if pattern != "sparse" else 0.9, p, v)
        # cello + bass from bar 1, strings from bar 4 (soft, high)
        hold = (swell_beat - t0 + 0.1) if rel_tick == 1 else 4.15   # the swell chord takes over mid-bar
        if rel_tick >= -7:
            sc.chord("cello", t0, hold, CEL[nm], 50)
        if rel_tick >= -4:
            sc.chord("strings", t0, hold + 0.05, STR[nm], 40)
        if -7 <= rel_tick and not (0 <= rel_tick <= 1) and rel_tick < 9:
            for bb in (0, 2):
                tb = t0 + bb
                if 0.3 < tb < L - 4:
                    hits.append((tb, mtof(ROOT[nm] + (12 if ROOT[nm] < 28 else 0)), 0.9 if bb == 0 else 0.65))
        pad.append((max(0, t0), min(L, t1), [ROOT[nm] + 12, ROOT[nm] + 19]))
        sc.marks.append((round(t0, 2), f"bar {b - tick_k:+d} rel. tick bar: {nm} ({pattern})"))
    # the swell: crescendo across "That's when good people keep going" into a new chord in the pause
    nxt = bt(tick_k + 2) - swell_beat + 0.15
    sc.chord("strings", swell_beat, nxt, [67, 74, 76], 52)
    sc.chord("cello", swell_beat, nxt, [36, 43], 56)
    sc.marks.append((round(swell_beat, 2), "swell lands in the pause after 'keep going' (C add9, on the last tick)"))
    for part in ("strings", "cello"):
        base = 70 if part == "strings" else 78
        sc.ramp(part, [(0, 30), (8, base), (swell_beat - 1.6, base - 6), (swell_beat, base + 22), (swell_beat + 3.5, base),
                       (L - 3.5, base - 4), (L - 0.3, 10)])
    sc.synth["sub"] = sub_pulse(L, hits, SEED + 22)
    sc.synth["pad"] = air_pad(L, pad, SEED + 23)
    sc.marks.append((round(tick_bar, 2), "tick bar: music thins to off-beats, no sub pulse"))
    return sc


def compose_mus3(s0, s1):
    """The eight who died: E minor, rubato ~60 bpm; solo cello, high fragile piano; the motif BROKEN."""
    L = s1 - s0
    sc = Score("MUS3", "eight", s0, L, 60, SEED + 3)
    # motif notes 1-4 scattered: E5 + B5 in the opening pause, A5 and F#5 in the next two gaps
    t_a = sc.rel(at("They had radioed that they'd reached the top", "s")) - 0.6   # in the pause before it
    t_f = sc.rel(at("None of them came down", "e")) + 0.2
    sc.motif(0, 76, 36, upto=4, spacing=[0.22, 0.62, t_a, t_f])
    sc.pedal([0.15, t_a - 0.05, t_f - 0.05, sc.rel(at("Dorje Morup is still on the mountain", "s")) - 0.4], L - 1.5)
    # cello line, low and long: G2 -> F#2 -> E2, a fifth E2-B2 (the motif's first interval) in the gap
    # after the eight names, then E2 under 'bring him home'
    t_names_end = sc.rel(at("and the three Indian climbers", "e"))
    t_home = sc.rel(at("India now plans to bring him home", "e"))
    t_eight = sc.rel(at("In two days, eight people died", "s"))
    line = [(0.5, t_a + 0.3, 43, 54), (t_a + 0.3, t_f + 0.4, 42, 50), (t_f + 0.4, t_names_end + 0.15, 40, 52),
            (t_names_end + 0.15, t_home + 0.1, 47, 48), (t_home + 0.12, L - 0.8, 40, 46)]
    for a, b, p, v in line:
        sc.note("cello", a, b - a + 0.1, p, v)
    sc.marks.append((round(t_names_end + 0.15, 2), "cello E2-B2 rising fifth in the gap after the eight names"))
    sc.marks.append((round(t_home + 0.12, 2), "cello settles on E2 after 'bring him home'; piano answers with B4, not the tonic"))
    sc.note("piano", t_home + 0.2, 4.0, 71, 30)
    # a high string halo: Em -> Cmaj7 -> Am(add9) -> Em, almost inaudible
    halo = [(0.0, t_a, [71, 76]), (t_a, t_f, [71, 76]), (t_f, t_eight + 4.0, [72, 76]), (t_eight + 4.0, L - 1.0, [71, 76])]
    for a, b, ps in halo:
        sc.chord("strings", a, b - a + 0.2, ps, 36)
    for part, base in (("strings", 62), ("cello", 84)):
        sc.ramp(part, [(0, 10), (3.0, base), (t_names_end - 1, base + 6), (t_names_end + 1.5, base), (L - 3.0, base - 10), (L - 0.4, 0)])
    return sc


def compose_mus4(s0, s1):
    """Sherpa names + credits: G major / E, 60 bpm rubato; warm strings, piano in the name pauses;
    the motif COMPLETE at the very end, resolving to E major."""
    L = s1 - s0
    sc = Score("MUS4", "names", s0, L, 60, SEED + 4)
    A = lambda ph, edge="s": at(ph, edge, after=s0)  # "Ang Dorje" etc. also occur earlier in the story
    V = {  # bass, cello, strings
        "Cmaj7": ([36], [43, 52], [64, 67, 71]),
        "G/B": ([35], [43, 50], [62, 67, 71]),
        "Am7": ([33], [45, 52], [64, 67, 72]),
        "Em7": ([28], [40, 47], [67, 71, 74]),
        "Dsus2": ([38], [45, 50], [64, 69, 74]),
        "D": ([38], [45, 50], [66, 69, 74]),
        "G": ([31], [43, 50], [62, 67, 71]),
        "E": ([28, 40], [40, 47], [64, 68, 71, 78]),
    }
    a_resp = sc.rel(A("For him, it was a matter of respect", "s")) - 0.3
    a_resp_e = sc.rel(A("For him, it was a matter of respect", "e")) + 0.15
    a_head = sc.rel(A("Not just the climbers whose stories became famous", "e")) + 0.15
    a_poss = sc.rel(A("The people who made the climb possible", "e")) + 0.15
    a_sher = sc.rel(A("Hall's and Scott Fischer's", "e")) + 0.12
    a_norbu = sc.rel(A("Ngawang Norbu", "e")) + 0.1
    a_chul = sc.rel(A("Chuldum", "e")) + 0.1
    a_tashi = sc.rel(A("Tashi Tshering", "e")) + 0.1
    a_sya = sc.rel(A("Ngawang Sya Kya", "e")) + 0.1
    a_pemba = sc.rel(A("Big Pemba", "e")) + 0.12
    a_foot = sc.rel(A("Not footnotes", "e")) + 0.15
    a_matt = sc.rel(A("People who mattered", "e")) + 0.12
    a_last = sc.rel(A("deserve to be remembered", "e"))
    sec = [(0.0, "Cmaj7"), (a_resp, "G/B"), (a_resp_e, "Am7"), (a_head, "Em7"), (a_poss, "Dsus2"), (a_poss + 3.0, "D"),
           (a_sher, "Cmaj7"), (a_norbu, "G/B"), (a_chul, "Am7"), (a_tashi, "Em7"), (a_sya, "Dsus2"), (a_sya + 1.6, "D"),
           (a_pemba, "G"), (a_foot, "Em7"), (a_matt, "Am7")]
    # the complete motif after the last word: pickup, then B over C, A + F# over D, E over E major
    tm = a_last + 0.3
    st = 1.0  # beat = 1 s, with a small ritardando on the last two notes
    on = [tm, tm + 0.5 * st, tm + 2.0 * st, tm + 2.55 * st, tm + 3.65 * st]
    sec += [(on[1], "Cmaj7"), (on[2], "D"), (on[4], "E")]
    ends = [s[0] for s in sec[1:]] + [L - 0.5]
    for (t, name), e in zip(sec, ends):
        b, c, s_ = V[name]
        for p in b:
            sc.note("bass", t, e - t + 0.2, p, 46)
        sc.chord("cello", t, e - t + 0.2, c, 50)
        sc.chord("strings", t, e - t + 0.3, s_, 48)
        sc.marks.append((round(t, 2), f"chord {name}"))
    for i, (o, ln, iv) in enumerate(MOTIF):
        sc.note("piano", on[i], (ln + 0.6) if i < 4 else L - on[i] - 0.3, 64 + iv, [34, 46, 40, 38, 42][i])
        sc.marks.append((round(on[i], 2), f"motif complete, note {i + 1}"))
    # left hand under the motif
    sc.chord("piano", on[1], 1.6, [36, 43, 52], 30, roll=0.03)
    sc.chord("piano", on[2], 1.7, [38, 45, 54], 30, roll=0.03)
    sc.chord("piano", on[4], L - on[4] - 0.3, [28, 40, 47, 56], 34, roll=0.04)
    # soft high piano notes in every other pause between the names, and a chord after the last name
    names = ["Ang Dorje", "Lhakpa Chhiri", "Kami", "Ngawang Norbu", "Tenzing", "Arita", "Chuldum", "Lopsang Jangbu",
             "Ngawang Topche", "Tashi Tshering", "Ngawang Dorje", "Ngawang Sya Kya", "Ngawang Tendi"]
    tones = [79, 76, 74, 71, 76, 79, 74]
    j = 0
    for i, nm in enumerate(names):
        if i % 2 == 0:
            t = sc.rel(A(nm, "e")) + 0.15
            sc.note("piano", t, 1.8, tones[j % len(tones)], 30)
            sc.marks.append((round(t, 2), f"piano note after '{nm}'"))
            j += 1
    sc.chord("piano", a_pemba + 0.05, 2.6, [55, 59, 62, 67], 32, roll=0.05)
    sc.marks.append((round(a_pemba, 2), "partial resolution to G after the last name, string swell"))
    pedal = sorted({0.1, a_sher, a_norbu, a_chul, a_tashi, a_sya, a_pemba, a_foot, a_matt, on[1], on[2], on[4]})
    sc.pedal(pedal, L - 0.2)
    for part, base in (("strings", 74), ("cello", 80), ("bass", 76)):
        sc.ramp(part, [(0, 15), (4, base), (a_sher - 1.0, base), (a_sher + 0.7, base + 16), (a_sher + 4.0, base - 4),
                       (a_pemba - 0.8, base - 4), (a_pemba + 0.8, base + 18), (a_pemba + 4.5, base), (a_last, base - 2),
                       (on[4], base + 10), (L - 3.0, base + 2), (L - 0.3, 0)])
    return sc


# ----------------------------------------------------------------------------- MIDI + render
def write_midi(sc, parts, path):
    tpb = 480
    mf = mido.MidiFile(type=1, ticks_per_beat=tpb)
    meta = mido.MidiTrack()
    meta.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(sc.bpm), time=0))
    meta.append(mido.MetaMessage("time_signature", numerator=4, denominator=4, time=0))
    meta.append(mido.MetaMessage("track_name", name=f"{sc.name} {sc.slug} (Decision Altitude, original)", time=0))
    mf.tracks.append(meta)
    tick = lambda t: int(round(t * sc.bpm / 60 * tpb))
    for ch, part in enumerate(parts):
        ch = ch if ch < 9 else ch + 1
        tr = mido.MidiTrack()
        tr.append(mido.MetaMessage("track_name", name=part, time=0))
        ev = [(0, 0, mido.Message("program_change", channel=ch, program=PARTS[part]["prog"])),
              (0, 0, mido.Message("control_change", channel=ch, control=7, value=100)),
              (0, 0, mido.Message("control_change", channel=ch, control=10, value=PARTS[part]["pan"])),
              (0, 0, mido.Message("control_change", channel=ch, control=91, value=0)),
              (0, 0, mido.Message("control_change", channel=ch, control=93, value=0))]
        if part != "piano":
            ev.append((0, 0, mido.Message("control_change", channel=ch, control=11, value=100)))
        for t, num, v in sc.ccs[part]:
            ev.append((tick(t), 1, mido.Message("control_change", channel=ch, control=num, value=v)))
        sounding = {}  # same pitch re-struck while still held: end the old note first (else its note-off kills the new one)
        notes = []
        for t, d, p, v in sorted(sc.notes[part]):
            if p in sounding and notes[sounding[p]][0] + notes[sounding[p]][1] > t:
                o = notes[sounding[p]]
                notes[sounding[p]] = (o[0], max(0.01, t - o[0] - 0.005), o[2], o[3])
            sounding[p] = len(notes)
            notes.append((t, d, p, v))
        for t, d, p, v in notes:
            ev.append((tick(t), 2, mido.Message("note_on", channel=ch, note=p, velocity=v)))
            ev.append((tick(t + d), 0, mido.Message("note_off", channel=ch, note=p, velocity=0)))
        ev.sort(key=lambda e: (e[0], e[1]))
        last = 0
        for tk, _, m in ev:
            tr.append(m.copy(time=tk - last))
            last = tk
        tr.append(mido.MetaMessage("end_of_track", time=max(0, tick(sc.length + 2.5) - last)))
        mf.tracks.append(tr)
    mf.save(path)


def render_part(sc, part):
    mid = MIDI_DIR / f"{sc.name}_{part}.mid"
    write_midi(sc, [part], mid)
    out = TMP / f"{sc.name}_{part}.wav"
    subprocess.run([FLUID, "-ni", "-q", "-g", "0.5", "-r", str(SR), "-O", "float", "-T", "wav", "-F", str(out),
                    "-o", "synth.reverb.active=0", "-o", "synth.chorus.active=0", "-o", "synth.polyphony=256",
                    str(SF2), str(mid)], check=True)
    x, sr = sf.read(out, dtype="float64", always_2d=True)
    assert sr == SR
    out.unlink()
    n = int(round(sc.length * SR))
    return np.concatenate([x, np.zeros((max(0, n - len(x)), 2))])[:n]


def hall_ir(rt60, seed, predelay=0.022):
    """Synthetic stereo hall: early reflections + decorrelated noise tail; highs decay faster."""
    rng = np.random.default_rng(seed)
    n = int(rt60 * 1.25 * SR)
    t = np.arange(n) / SR
    ir = np.zeros((n, 2))
    bands = [(None, 400, 1.15), (400, 3000, 1.0), (3000, None, 0.55)]
    for ch in range(2):
        nz = rng.standard_normal(n)
        acc = np.zeros(n)
        for lo, hi, k in bands:
            if lo is None:
                sos = signal.butter(2, hi, "lowpass", fs=SR, output="sos")
            elif hi is None:
                sos = signal.butter(2, lo, "highpass", fs=SR, output="sos")
            else:
                sos = signal.butter(2, [lo, hi], "bandpass", fs=SR, output="sos")
            acc += signal.sosfilt(sos, nz) * np.exp(-6.91 * t / (rt60 * k))
        acc *= np.minimum(1, t / 0.06)  # tail builds up after the early reflections
        for d, g in [(0.011, 0.5), (0.019, 0.38), (0.027, 0.3), (0.041, 0.22), (0.053, 0.18), (0.067, 0.12)]:
            i = int((d + rng.uniform(-0.003, 0.003)) * SR)
            acc[i] += g * (1 if rng.random() > 0.3 else -1) * 6
        ir[:, ch] = acc
    ir = np.concatenate([np.zeros((int(predelay * SR), 2)), ir])
    return ir / np.sqrt(np.sum(ir ** 2) / 2)


def peaking(f0, gain_db, q):
    A_ = 10 ** (gain_db / 40)
    w0 = 2 * np.pi * f0 / SR
    al = np.sin(w0) / (2 * q)
    b = np.array([1 + al * A_, -2 * np.cos(w0), 1 - al * A_])
    a = np.array([1 + al / A_, -2 * np.cos(w0), 1 - al / A_])
    return b / a[0], a / a[0]


def compress(x, ratio=2.0, att=0.03, rel=0.4, knee_pct=88):
    blk = 48
    m = x.mean(1)
    nb = len(m) // blk
    lv = 10 * np.log10((m[: nb * blk].reshape(nb, blk) ** 2).mean(1) + 1e-14)
    lv = np.convolve(lv, np.ones(50) / 50, "same")  # 50 ms RMS
    act = lv[lv > -70]
    thr = np.percentile(act, knee_pct) if len(act) else -30
    want = -np.maximum(0, lv - thr) * (1 - 1 / ratio)
    aa, ar = np.exp(-1 / (att * 1000)), np.exp(-1 / (rel * 1000))
    g = np.empty(nb)
    v = 0.0
    for i in range(nb):
        a = aa if want[i] < v else ar
        v = a * v + (1 - a) * want[i]
        g[i] = v
    gs = 10 ** (np.interp(np.arange(len(m)) / blk, np.arange(nb) + 0.5, g) / 20)
    return x * gs[:, None], float(g.min())


def true_peak(x):
    return 20 * np.log10(np.max(np.abs(signal.resample_poly(x, 4, 1, axis=0))) + 1e-12)


def fade(n, fin, fout):
    g = np.ones(n)
    a, b = int(fin * SR), int(fout * SR)
    if a > 1:
        g[:a] = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, a))
    if b > 1:
        g[-b:] *= 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, b))
    return g


MIXES = {  # per cue: part gains (dB, after each part is normalised to -23 LUFS), reverb sends, RT60, fades
    "MUS1": dict(gain=dict(strings=-2.0, cello=-3.0, bass=-5.0, piano=-3.5, pizz=-9.0), rt60=2.6, fin=2.5, fout=2.8),
    "MUS2": dict(gain=dict(piano=-2.0, cello=-4.5, strings=-5.0, sub=-6.0, pad=-9.0), rt60=2.0, fin=1.6, fout=2.6),
    "MUS3": dict(gain=dict(piano=-1.0, cello=-1.5, strings=-9.0), rt60=3.4, fin=0.15, fout=2.6),
    "MUS4": dict(gain=dict(strings=-1.5, cello=-4.0, bass=-6.0, piano=-2.0), rt60=3.0, fin=2.0, fout=2.4),
}
SEND = dict(piano=0.42, strings=0.33, cello=0.26, bass=0.10, pizz=0.25, sub=0.0, pad=0.25)


def octave_bands(x):
    """Share of energy (%) in octave bands, mono sum."""
    m = x.mean(1)
    f, p = signal.welch(m, SR, nperseg=8192)
    out = {}
    for fc in (31.5, 63, 125, 250, 500, 1000, 2000, 4000, 8000, 16000):
        sel = (f >= fc / np.sqrt(2)) & (f < fc * np.sqrt(2))
        out[str(fc)] = float(p[sel].sum())
    tot = sum(out.values()) + 1e-30
    return {k: round(100 * v / tot, 2) for k, v in out.items()}


def build(sc):
    meter = pyln.Meter(SR)
    n = int(round(sc.length * SR))
    cfg = MIXES[sc.name]
    parts = [p for p in PARTS if sc.notes[p]]
    write_midi(sc, parts, MIDI_DIR / f"{sc.name}.mid")
    layers = {p: render_part(sc, p) for p in parts}
    layers.update({k: v[:n] for k, v in sc.synth.items()})
    dry, wet_in = np.zeros((n, 2)), np.zeros((n, 2))
    stats = {}
    for p, x in layers.items():
        L = meter.integrated_loudness(x)
        g = 10 ** ((-23.0 + cfg["gain"].get(p, -6.0) - L) / 20) if np.isfinite(L) else 0.0
        stats[p] = dict(notes=len(sc.notes.get(p, [])), raw_lufs=round(float(L), 1), gain_db=cfg["gain"].get(p, -6.0))
        dry += x * g
        wet_in += x * g * SEND.get(p, 0.2)
    ir = hall_ir(cfg["rt60"], SEED + zlib.crc32(sc.name.encode()) % 1000)
    wet = np.stack([signal.fftconvolve(wet_in[:, c], ir[:, c])[:n] for c in range(2)], 1)
    x = dry + wet * 0.55
    x = signal.sosfilt(signal.butter(2, 30, "highpass", fs=SR, output="sos"), x, axis=0)
    for f0, gdb, q in ((2500, -3.0, 0.8), (250, -1.5, 1.0)):   # voice pocket
        b, a = peaking(f0, gdb, q)
        x = signal.lfilter(b, a, x, axis=0)
    x, gr = compress(x, 2.0)
    x *= fade(n, cfg["fin"], cfg["fout"])[:, None]
    L = meter.integrated_loudness(x)
    x *= 10 ** ((CUE_LUFS - L) / 20)
    tp = true_peak(x)
    if tp > CUE_TP:
        x *= 10 ** ((CUE_TP - tp) / 20)
    L2, tp2 = meter.integrated_loudness(x), true_peak(x)
    wav = HERE / f"{sc.name}_{sc.slug}.wav"
    sf.write(wav, x.astype(np.float32), SR, subtype="PCM_24")
    subprocess.run([FF, "-hide_banner", "-loglevel", "error", "-nostdin", "-y", "-i", str(wav), "-c:a", "libmp3lame",
                    "-b:a", "256k", str(wav.with_suffix(".mp3"))], check=True)
    # short-term loudness range inside the cue (3 s windows)
    st = []
    for i in range(0, n - 3 * SR, SR // 2):
        v = meter.integrated_loudness(x[i:i + 3 * SR]) if np.any(x[i:i + 3 * SR]) else -np.inf
        st.append(v)
    st = np.array([v for v in st if np.isfinite(v) and v > -70])
    return dict(file=wav.name, slot_start_s=round(sc.t0, 3), seconds=round(n / SR, 3), samples=n, bpm=sc.bpm,
                lufs_i=round(float(L2), 2), true_peak_dbtp=round(float(tp2), 2), compressor_max_gr_db=round(gr, 1),
                short_term_p10_p95=[round(float(np.percentile(st, 10)), 1), round(float(np.percentile(st, 95)), 1)] if len(st) else None,
                octave_band_energy_pct=octave_bands(x), parts=stats, marks=sorted(sc.marks))


def main(argv):
    if not SF2.exists():
        sys.exit(f"missing SoundFont {SF2} (see README: Score)")
    MIDI_DIR.mkdir(exist_ok=True)
    TMP.mkdir(exist_ok=True)
    slots, k07 = load_slots()
    makers = {"MUS1": lambda: compose_mus1(*slots["MUS1"]), "MUS2": lambda: compose_mus2(*slots["MUS2"], k07),
              "MUS3": lambda: compose_mus3(*slots["MUS3"]), "MUS4": lambda: compose_mus4(*slots["MUS4"])}
    todo = [a for a in argv if a in makers] or list(makers)
    rp = HERE / "score_report.json"
    report = json.loads(rp.read_text()) if rp.exists() else {}
    report["_about"] = dict(narration=VER, soundfont=f"{SF2.name} v0.2 (MIT; Grand Piano samples public domain)",
                            fluidsynth=subprocess.run([FLUID, "--version"], capture_output=True, text=True).stdout.split("\n")[0],
                            seed=SEED, cue_target=f"{CUE_LUFS} LUFS-I, <= {CUE_TP} dBTP", motif="E B A F# E (+7 -2 -3 -2)")
    for k in todo:
        sc = makers[k]()
        r = build(sc)
        report[k] = r
        print(f"{k}: {r['seconds']} s, {r['lufs_i']} LUFS, {r['true_peak_dbtp']} dBTP, parts {list(r['parts'])}")
    rp.write_text(json.dumps(report, indent=1))
    shutil.rmtree(TMP, ignore_errors=True)


if __name__ == "__main__":
    main(sys.argv[1:])
