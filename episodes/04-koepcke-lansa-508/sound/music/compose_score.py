"""Original score for episode 04 (LANSA 508, Juliane Koepcke): fourteen cues, MUS1-MUS14, composed in code and owned by
the channel. Nothing here imitates or quotes an existing piece.

    $PY compose_score.py                 # all cues (needs ../cue_sheet.csv: run ../cues.py first)
    $PY compose_score.py MUS7 MUS13      # some cues
    $PY compose_score.py --synth numpy   # force the built-in synth (default: FluidSynth + a GM SoundFont when both are found)

Same pipeline as episodes 01/02: notes in Python, anchored to the narration's line ids -> one MIDI file per part
(music/midi/) -> FluidSynth + MuseScore_General.sf2 (MIT; Grand Piano samples public domain) -> numpy synth layers ->
hall -> voice-pocket EQ -> 2:1 compression -> fades -> target LUFS -> exactly the slot length -> BULK/score/*.wav (+ mp3).
Episode 01's score module is not imported here (it needs mido and loads episode 01's narration files at import, which
broke episode 02's re-render on 8 Nov); its Score model, hall, compressor and voice pocket are re-implemented below with
the same numbers, and the MIDI writer needs no extra package.

RENDERER
  fluid  FluidSynth binary (DA_FLUIDSYNTH, PATH, or the node22 env on Spartan) + a General MIDI SoundFont (DA_SF2, or
         <repo>/data/raw/soundfonts/MuseScore_General.sf2). This is the production renderer (as episode 02).
  numpy  a built-in additive synth (piano, bowed strings, pizzicato): a SKETCH for timing and level checks when
         FluidSynth or the SoundFont is missing (this laptop, 7 Dec 2026). The MIDI files are the same either way.

KEY: C minor / E-flat major (C1 = 32.70 Hz under everything), a darker key than episode 02's D minor.
PALETTE: low strings (contrabass, cello, slow strings low), pads (a sub pad on C), a sparse piano for the parents'
lessons, a pulse for the walk (pizzicato + a soft low thump like footsteps), tremolo strings for the storm. No music in
the cold open's storm, the fall, the vultures, the boat, her mother's beat, the close or the memorial.
THEMES
  the lessons theme   G4 Bb4 C5_ | Bb4 G4 F4 Eb4_  : the first half rises (her father: find the water, follow it), the
                      second half falls home to E-flat (her mother: the birds). Heard in fragments until the river
                      (h10 "Her father gave her the water. Her mother gave her the river.") where it is complete.
  the walk pulse      C2 . G1 C2 at 72 bpm with a soft thump on 1: the walk (MUS7); it returns as forward motion on the
                      boat (MUS11) and as the search plane retracing her route (MUS13).
"""
import csv
import json
import os
import shutil
import struct
import subprocess
import sys
import zlib
from collections import defaultdict
from pathlib import Path

import numpy as np
import pyloudnorm as pyln
import soundfile as sf
from scipy import signal

HERE = Path(__file__).resolve().parent
SOUND = HERE.parent
REPO = SOUND.parents[2]
sys.path.insert(0, str(SOUND))
from narr04 import BULK, Timeline  # noqa: E402

SR = 48000
SEED = 1971
OUT = BULK / "score"
MIDI_DIR = HERE / "midi"
TMP = OUT / "_render"
SF2 = Path(os.environ.get("DA_SF2") or REPO / "data" / "raw" / "soundfonts" / "MuseScore_General.sf2")
_node22 = Path("/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin/fluidsynth")
FLUID = os.environ.get("DA_FLUIDSYNTH") or (str(_node22) if _node22.exists() else shutil.which("fluidsynth"))
FF_CANDIDATES = [os.environ.get("DA_FFMPEG", ""), r"E:\Arpan_yt_std\tools\third_party\voice_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe",
                 "/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/lib/python3.9/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2"]
FF = next((f for f in FF_CANDIDATES if f and Path(f).exists()), shutil.which("ffmpeg"))
TL = Timeline(argv=sys.argv)

# GM programs (MuseScore_General): 0 Grand Piano, 42 Cello, 43 Contrabass, 44 Tremolo strings, 45 Pizzicato, 48 Strings
# ensemble, 49 Slow strings. pan = CC10.
PARTS = {"piano": dict(prog=0, pan=58), "strings": dict(prog=49, pan=74), "cello": dict(prog=42, pan=50),
         "bass": dict(prog=43, pan=62), "pizz": dict(prog=45, pan=46), "trem": dict(prog=44, pan=68),
         "ensemble": dict(prog=48, pan=60)}
HUMAN_SD = {"piano": 0.008, "strings": 0.02, "cello": 0.015, "bass": 0.015, "pizz": 0.008, "trem": 0.015, "ensemble": 0.02}


def mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12)


# ----------------------------------------------------------------------------- narration anchors
def at(ids, edge="s", off=0.0):
    r = TL.first(ids)
    if r is None:
        raise KeyError(ids)
    return (r["start"] if edge == "s" else r["end"]) + off


def gap(ids):
    """(end of the line, start of the next line), absolute."""
    return TL.gap_after(ids)


def load_slots():
    rows = {r["cue_id"]: r for r in csv.DictReader(open(SOUND / "cue_sheet.csv", encoding="utf-8")) if r["layer"] == "music"}
    return {k: (float(r["start_s"]), float(r["end_s"]), Path(r["file"]).stem) for k, r in rows.items()}


# ----------------------------------------------------------------------------- score model (episode 01's, same API)
class Score:
    def __init__(self, name, slug, start, length, bpm, seed):
        self.name, self.slug, self.t0, self.length, self.bpm = name, slug, start, length, bpm
        self.notes = defaultdict(list)
        self.ccs = defaultdict(list)
        self.rng = np.random.default_rng(seed)
        self.synth = {}
        self.marks = []
        self.cut, self.end_at, self.hard_end = [], None, False

    def rel(self, t_abs):
        return t_abs - self.t0

    def note(self, part, t, dur, pitch, vel, human=True):
        if human:
            t += float(np.clip(self.rng.normal(0, HUMAN_SD[part]), -0.03, 0.03))
            vel += int(self.rng.integers(-3, 4))
            dur *= float(self.rng.uniform(0.97, 1.03))
        t = max(0.0, t)
        dur = min(dur, self.length - t)
        if dur > 0.02:
            self.notes[part].append((t, dur, int(pitch), int(np.clip(vel, 1, 127))))

    def chord(self, part, t, dur, pitches, vel, roll=0.0):
        for i, p in enumerate(sorted(pitches)):
            r = roll * i if roll else 0.0
            self.note(part, t + r, dur - r, p, vel - (2 if i and part == "piano" else 0))

    def cc(self, part, t, num, val):
        self.ccs[part].append((max(0.0, t), num, int(np.clip(val, 0, 127))))

    def ramp(self, part, keys, num=11, rate=20):
        keys = sorted((max(0.0, a), b) for a, b in keys)
        ts = np.arange(keys[0][0], keys[-1][0] + 1e-9, 1 / rate)
        vs = np.interp(ts, [k[0] for k in keys], [k[1] for k in keys])
        last = None
        for t, v in zip(ts, vs):
            v = int(round(v))
            if v != last:
                self.cc(part, t, num, v)
                last = v

    def pedal(self, changes, end):
        self.cc("piano", changes[0], 64, 127)
        for t in changes[1:]:
            self.cc("piano", t - 0.07, 64, 0)
            self.cc("piano", t, 64, 127)
        self.cc("piano", end, 64, 0)


# ----------------------------------------------------------------------------- harmony (C minor / E-flat major)
V = {   # bass (contrabass), cello pair, slow strings (upper), ensemble (mid)
    "Cm":     dict(b=[24], c=[36, 43], s=[63, 67], e=[55, 60, 63]),
    "Cm9":    dict(b=[24], c=[36, 43], s=[62, 67], e=[55, 60, 63]),
    "C5":     dict(b=[24], c=[36, 43], s=[60, 67], e=[48, 55, 60]),
    "Abmaj7": dict(b=[32], c=[32, 39], s=[63, 67], e=[56, 60, 63]),
    "Abadd9": dict(b=[32], c=[32, 39], s=[63, 70], e=[56, 60, 63]),
    "Fm9":    dict(b=[29], c=[29, 36], s=[63, 67], e=[56, 60, 63]),
    "Fm/C":   dict(b=[24], c=[36, 41], s=[60, 65], e=[53, 56, 60]),
    "Eb":     dict(b=[27], c=[39, 46], s=[63, 67], e=[55, 58, 63]),
    "Ebmaj7": dict(b=[27], c=[39, 46], s=[62, 67], e=[55, 58, 62]),
    "Eb/G":   dict(b=[31], c=[43, 51], s=[63, 70], e=[55, 58, 63]),
    "Bb/D":   dict(b=[26], c=[38, 46], s=[62, 65], e=[53, 58, 62]),
    "Bbsus2": dict(b=[34], c=[34, 41], s=[60, 65], e=[53, 58, 60]),
    "Gsus4":  dict(b=[31], c=[31, 38], s=[60, 67], e=[55, 60, 62]),
    "G":      dict(b=[31], c=[31, 38], s=[59, 67], e=[55, 59, 62]),
    "Db/C":   dict(b=[24], c=[37, 44], s=[61, 65], e=[53, 56, 61]),
}
LESSON = [(0.0, 1.0, 67), (1.0, 1.0, 70), (2.0, 2.0, 72), (4.0, 1.0, 70), (5.0, 1.0, 67), (6.0, 1.0, 65), (7.0, 3.0, 63)]
FATHER, MOTHER = LESSON[:3], LESSON[3:]


def chords(sc, plan, end, parts=("bass", "cello", "strings"), vel=None, roll=0.0):
    vel = vel or {}
    ts = [p[0] for p in plan[1:]] + [end]
    for (t, nm), e in zip(plan, ts):
        v = V[nm]
        for part in parts:
            key = {"bass": "b", "cello": "c", "strings": "s", "ensemble": "e", "trem": "c", "piano": "e"}[part]
            sc.chord(part, t, e - t + 0.25, v[key], vel.get(part, 46), roll)
        sc.marks.append((round(t, 2), f"chord {nm}"))


def theme(sc, part, t, notes, vel, beat=0.5, transpose=0, hold_last=None, label="lessons theme"):
    t0 = notes[0][0]
    for i, (on, ln, p) in enumerate(notes):
        last = i == len(notes) - 1
        sc.note(part, t + (on - t0) * beat, (hold_last if (last and hold_last) else ln * beat) + 0.05, p + transpose, vel - (3 if i else 0))
    sc.marks.append((round(t, 2), f"{label} ({part}, {len(notes)} notes)"))
    return t + (notes[-1][0] - t0 + notes[-1][1]) * beat


def pulse(sc, t0, t1, bpm0, bpm1, pattern=((0, 36, 56), (2, 31, 46), (3, 36, 50)), part="pizz", thump=True, label="walk pulse"):
    """The walk pulse: pattern = (eighth index in a 4-eighth group, pitch, vel); tempo glides bpm0 -> bpm1."""
    hits, t = [], t0
    while t < t1 - 0.05:
        bpm = bpm0 + (bpm1 - bpm0) * (t - t0) / max(1e-6, t1 - t0)
        e = 60 / bpm / 2
        for k, p, v in pattern:
            if t + k * e < t1:
                sc.note(part, t + k * e, e * 0.9, p, v)
        hits.append(t)
        t += 4 * e
    if thump:
        sc.synth["thump"] = thumps(sc.length, hits, sc.rng)
    sc.marks.append((round(t0, 2), f"{label} {bpm0}->{bpm1} bpm"))


# ----------------------------------------------------------------------------- numpy layers
def subpad(length, segs, seed, fifth=0.35):
    """Sub drone on the root + soft fifth and octave, a little saturated (so a TV speaker hears it). segs: [(t0, t1, midi, amp)]."""
    rng = np.random.default_rng(seed)
    n = int(round(length * SR))
    t = np.arange(n) / SR
    out = np.zeros(n)
    for t0, t1, m, a in segs:
        i0, i1 = int(max(0, t0 - 1.0) * SR), min(n, int((t1 + 1.0) * SR))
        tt = t[i0:i1]
        env = np.clip((tt - (t0 - 1.0)) / 2.0, 0, 1) * np.clip(((t1 + 1.0) - tt) / 2.0, 0, 1)
        f = mtof(m)
        x = np.sin(2 * np.pi * f * tt) + fifth * np.sin(2 * np.pi * f * 1.5 * tt + 1.0) + 0.25 * np.sin(2 * np.pi * f * 2 * tt + 2.0)
        out[i0:i1] += np.tanh(1.4 * x) / 1.4 * env * a
    out *= 0.85 + 0.15 * np.sin(2 * np.pi * t / 11.0 + rng.uniform(0, 6))
    return np.stack([out, out], 1)


def thumps(length, hits, rng, f0=58, f1=38):
    """Soft low thumps (felt mallet on a low drum, or a footstep): the walk's heartbeat."""
    n = int(round(length * SR))
    out = np.zeros(n)
    m = int(0.6 * SR)
    tm = np.arange(m) / SR
    for i, t in enumerate(hits):
        f = f1 + (f0 - f1) * np.exp(-tm / 0.05)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, tm / 0.006) * np.exp(-tm / 0.22)
        x += signal.sosfilt(signal.butter(2, 220, "lowpass", fs=SR, output="sos"), rng.standard_normal(m)) * np.exp(-tm / 0.03) * 0.3
        a = int(t * SR)
        k = min(m, n - a)
        if k > 0:
            out[a:a + k] += x[:k] * (0.9 + 0.1 * rng.random()) * (1.0 if i % 2 == 0 else 0.8)
    return np.stack([out, out], 1)


# ----------------------------------------------------------------------------- MIDI writer (SMF type 1, no package needed)
def _vlq(n):
    out = [n & 0x7F]
    n >>= 7
    while n:
        out.insert(0, (n & 0x7F) | 0x80)
        n >>= 7
    return bytes(out)


def write_midi(sc, parts, path):
    tpb = 480
    tick = lambda t: int(round(t * sc.bpm / 60 * tpb))
    tracks = []
    tempo = int(round(60_000_000 / sc.bpm))
    name = f"{sc.name} {sc.slug} (Decision Altitude, original)".encode()
    meta = b"\x00\xff\x51\x03" + tempo.to_bytes(3, "big") + b"\x00\xff\x58\x04\x04\x02\x18\x08" + b"\x00\xff\x03" + _vlq(len(name)) + name
    tracks.append(meta + b"\x00\xff\x2f\x00")
    for ch, part in enumerate(parts):
        ch = ch if ch < 9 else ch + 1
        ev = [(0, 0, bytes([0xC0 | ch, PARTS[part]["prog"]])), (0, 0, bytes([0xB0 | ch, 7, 100])),
              (0, 0, bytes([0xB0 | ch, 10, PARTS[part]["pan"]])), (0, 0, bytes([0xB0 | ch, 91, 0])), (0, 0, bytes([0xB0 | ch, 93, 0]))]
        if part != "piano":
            ev.append((0, 0, bytes([0xB0 | ch, 11, 100])))
        for t, num, v in sc.ccs[part]:
            ev.append((tick(t), 1, bytes([0xB0 | ch, num, v])))
        sounding, notes = {}, []
        for t, d, p, v in sorted(sc.notes[part]):
            if p in sounding and notes[sounding[p]][0] + notes[sounding[p]][1] > t:
                o = notes[sounding[p]]
                notes[sounding[p]] = (o[0], max(0.01, t - o[0] - 0.005), o[2], o[3])
            sounding[p] = len(notes)
            notes.append((t, d, p, v))
        for t, d, p, v in notes:
            ev.append((tick(t), 2, bytes([0x90 | ch, p, v])))
            ev.append((tick(t + d), 0, bytes([0x80 | ch, p, 0])))
        ev.sort(key=lambda e: (e[0], e[1]))
        body, last = bytearray(), 0
        nm = part.encode()
        body += b"\x00\xff\x03" + _vlq(len(nm)) + nm
        for tk, _, msg in ev:
            body += _vlq(tk - last) + msg
            last = tk
        body += _vlq(max(0, tick(sc.length + 2.5) - last)) + b"\xff\x2f\x00"
        tracks.append(bytes(body))
    with open(path, "wb") as fh:
        fh.write(b"MThd" + struct.pack(">IHHH", 6, 1, len(tracks), tpb))
        for tr in tracks:
            fh.write(b"MTrk" + struct.pack(">I", len(tr)) + tr)


# ----------------------------------------------------------------------------- renderers
def render_fluid(sc, part):
    mid = MIDI_DIR / f"{sc.name}_{part}.mid"
    write_midi(sc, [part], mid)
    out = TMP / f"{sc.name}_{part}.wav"
    subprocess.run([FLUID, "-ni", "-q", "-g", "0.5", "-r", str(SR), "-O", "float", "-T", "wav", "-F", str(out),
                    "-o", "synth.reverb.active=0", "-o", "synth.chorus.active=0", "-o", "synth.polyphony=256", str(SF2), str(mid)], check=True)
    x, sr = sf.read(out, dtype="float64", always_2d=True)
    out.unlink()
    n = int(round(sc.length * SR))
    return np.concatenate([x, np.zeros((max(0, n - len(x)), 2))])[:n]


BOW = {  # voices, attack, release, vibrato depth, brightness corner (Hz), tremolo
    "strings": (2, 0.40, 0.7, 0.0025, 2600, 0.0), "ensemble": (2, 0.50, 0.8, 0.0022, 2200, 0.0),
    "cello": (2, 0.16, 0.45, 0.0040, 1500, 0.0), "bass": (2, 0.14, 0.40, 0.0030, 800, 0.0),
    "trem": (2, 0.06, 0.30, 0.0025, 2400, 1.0)}


def _expr(sc, part, n):
    ev = sorted((t, v) for t, num, v in sc.ccs[part] if num == 11)
    g = np.full(n, (100 / 127) ** 2 if part != "piano" else 1.0)
    for i, (t, v) in enumerate(ev):
        a = int(t * SR)
        b = int(ev[i + 1][0] * SR) if i + 1 < len(ev) else n
        g[a:b] = (v / 127) ** 2
    return signal.sosfiltfilt(signal.butter(1, 30, "lowpass", fs=SR, output="sos"), g)


def render_numpy(sc, part):
    """SKETCH synth (no SoundFont): additive piano, bowed strings, pizzicato. Same notes/controllers as the MIDI."""
    n = int(round(sc.length * SR))
    out = np.zeros(n)
    rng = np.random.default_rng(zlib.crc32(f"{sc.name}{part}".encode()))
    ped = sorted((t, v) for t, num, v in sc.ccs[part] if num == 64)

    def pedal_up_after(t):
        down = False
        for tt, v in ped:
            if tt <= t:
                down = v >= 64
            elif down and v < 64:
                return tt
        return t if not down else sc.length
    for t, d, p, v in sc.notes[part]:
        f = mtof(p)
        vel = v / 127
        a0 = int(t * SR)
        if part == "piano":
            dur = max(d, pedal_up_after(t + d) - t)
            tau0 = float(np.clip(3.2 * (261.6 / f) ** 0.55, 0.5, 10))
            L = min(dur + 0.3, 6 * tau0 + 0.3, sc.length - t)
            m = int(L * SR)
            tt = np.arange(m) / SR
            x = np.zeros(m)
            K = int(min(12, 9000 // f))
            for k in range(1, K + 1):
                fk = k * f * np.sqrt(1 + 0.0004 * k * k)
                ak = k ** -1.3 * np.exp(-(k - 1) * (1.0 - 0.6 * vel))
                tk = tau0 / (1 + 0.4 * (k - 1))
                ph = rng.uniform(0, 6)
                x += ak * (np.sin(2 * np.pi * fk * tt + ph) + np.sin(2 * np.pi * fk * 1.0004 * tt + ph + 1)) * 0.5 * np.exp(-tt / tk)
            x *= np.minimum(1, tt / 0.003)
            x[tt > dur] *= np.exp(-(tt[tt > dur] - dur) / 0.12)
            hn = int(0.006 * SR)
            x[:hn] += signal.sosfilt(signal.butter(2, [min(2 * f, 8000), min(8 * f, 15000)], "bandpass", fs=SR, output="sos"), rng.standard_normal(hn)) * 0.15 * vel
            x *= vel ** 1.6
        elif part == "pizz":
            L = min(1.6, sc.length - t)
            m = int(L * SR)
            tt = np.arange(m) / SR
            x = np.zeros(m)
            tau = 0.55 * (110 / f) ** 0.4
            for k in range(1, int(min(9, 7000 // f)) + 1):
                x += k ** -1.4 * np.sin(2 * np.pi * k * f * tt + rng.uniform(0, 6)) * np.exp(-tt / (tau / (1 + 0.5 * (k - 1))))
            x *= np.minimum(1, tt / 0.002)
            hn = int(0.004 * SR)
            x[:hn] += rng.standard_normal(hn) * 0.1
            x *= vel ** 1.6
        else:
            voices, att, rel, vib, corner, trem = BOW[part]
            L = min(d + rel, sc.length - t)
            m = int(L * SR)
            tt = np.arange(m) / SR
            x = np.zeros(m)
            K = int(min(10, 7000 // f))
            for vce in range(voices):
                det = 1 + rng.uniform(-1, 1) * 0.0045
                vr = rng.uniform(4.8, 5.8)
                vb = 1 + vib * np.sin(2 * np.pi * vr * tt + rng.uniform(0, 6)) * np.clip((tt - 0.25) / 0.5, 0, 1)
                ph = 2 * np.pi * np.cumsum(f * det * vb) / SR + rng.uniform(0, 6)
                for k in range(1, K + 1):
                    x += (1 / k) / (1 + (k * f / corner) ** 2) * np.sin(k * ph)
            env = np.clip(tt / att, 0, 1) ** 1.5
            env[tt > d] *= np.exp(-(tt[tt > d] - d) / (rel / 3))
            x *= env / voices
            if trem:
                x *= 0.45 + 0.55 * np.abs(np.sin(2 * np.pi * 6.5 * tt + rng.uniform(0, 6)))
            x *= vel ** 1.4
        k = min(len(x), n - a0)
        if k > 0:
            out[a0:a0 + k] += x[:k]
    out *= _expr(sc, part, n)
    th = (PARTS[part]["pan"] / 127) * np.pi / 2
    return np.stack([out * np.cos(th), out * np.sin(th)], 1) * np.sqrt(2)


# ----------------------------------------------------------------------------- the cues
def mus1(s0, s1):
    """After the c06 silence: low strings and sub pad; the theme's rising half after c07 ('taught her how to read this
    forest'); E-flat on 'the one forest on Earth she was ready for'; G (dominant) under 'She will have to choose';
    swell cut by the title sting (hit on C)."""
    L = s1 - s0
    sc = Score("MUS1", "promise", s0, L, 60, SEED + 1)
    hit = sc.rel(at("p03", "e", 0.3))
    sc.synth["sub"] = subpad(L, [(0.0, hit, 24, 0.9)], SEED + 11)
    plan = [(0.2, "Cm9"), (sc.rel(at("c08", "s")) - 0.3, "Abmaj7"), (sc.rel(at("p01", "s")) - 0.3, "Fm9"),
            (sc.rel(at("p02", "s")) - 0.2, "Eb"), (sc.rel(at("p03", "s")) - 0.3, "Gsus4"), (sc.rel(at("p03", "s")) + 2.2, "G")]
    chords(sc, plan, hit + 0.05, parts=("strings", "cello", "bass"), vel={"strings": 40, "cello": 44, "bass": 42})
    theme(sc, "piano", sc.rel(gap("c07")[0]) + 0.05, FATHER, 42, beat=0.42, hold_last=2.5)
    theme(sc, "piano", sc.rel(gap("p02")[0]) + 0.05, MOTHER[:3], 38, beat=0.42, hold_last=1.6, label="lessons theme, falling (unresolved)")
    sc.pedal([0.2, plan[2][0], plan[3][0], plan[4][0]], hit)
    for part, base in (("strings", 66), ("cello", 72), ("bass", 70)):
        sc.ramp(part, [(0, 0), (2.5, base), (hit - 2.5, base + 4), (hit - 0.05, base + 34), (hit + 0.05, 0)])
    sc.end_at = hit + 0.06
    return sc


def mus2(s0, s1):
    """Panguana ('air'): warm E-flat strings; the lessons theme on piano: the rising half for her father's rule (s06-s07),
    the falling half for her mother's birds (s08); cut dead after 'You will hear it again.'"""
    L = s1 - s0
    sc = Score("MUS2", "panguana", s0, L, 60, SEED + 2)
    R = lambda i, o=-0.3: sc.rel(at(i, "s")) + o
    plan = [(0.0, "Ebmaj7"), (R("s02"), "Abmaj7"), (R("s04"), "Cm9"), (R("s05"), "Bb/D"), (R("s06"), "Abadd9"),
            (R("s07"), "Eb/G"), (R("s08"), "Fm9"), (R("s09"), "Abmaj7"), (R("s10"), "Gsus4")]
    chords(sc, plan, L, parts=("strings", "cello"), vel={"strings": 40, "cello": 40})
    chords(sc, plan, L, parts=("bass",), vel={"bass": 36})
    theme(sc, "piano", sc.rel(gap("s06")[0]) + 0.05, FATHER, 40, beat=0.45, hold_last=2.6)
    theme(sc, "piano", sc.rel(gap("s08")[0]) + 0.05, MOTHER, 38, beat=0.45, hold_last=2.4)
    for g0, _ in [gap(x) for x in ("s01", "s02", "s04")]:
        sc.note("piano", sc.rel(g0) + 0.1, 2.0, int(sc.rng.choice([75, 79, 82])), 32)
    sc.pedal([0.1] + [p[0] for p in plan[1:]], L - 0.05)
    for part, base in (("strings", 70), ("cello", 70), ("bass", 66)):
        sc.ramp(part, [(0, 0), (3.0, base), (L - 2.0, base + 4), (L - 0.05, base + 4)])
    sc.hard_end = True
    return sc


def mus3(s0, s1):
    """Lima: a low cello pedal on C, single piano notes in the pauses; a dark cluster swells in the BEAT after 'He had a
    reason.'; a false comfort (A-flat) under 'I think it will be OK.', unresolved into the flight."""
    L = s1 - s0
    sc = Score("MUS3", "warning", s0, L, 60, SEED + 3)
    sc.note("cello", 0.3, L - 0.6, 36, 44)
    sc.note("bass", 0.3, L - 0.6, 24, 38)
    for lid, p in (("s11", 75), ("s12", 74), ("s13", 72), ("s15", 71)):
        sc.note("piano", sc.rel(gap(lid)[0]) + 0.08, 2.4, p, 36)
    r0 = sc.rel(gap("s16")[0])
    sc.chord("strings", r0 - 0.1, sc.rel(at("s17", "s")) - r0 + 0.1, [60, 61, 67], 46)
    sc.chord("strings", sc.rel(at("s17", "s")) - 0.1, L - sc.rel(at("s17", "s")), [63, 68], 34)
    sc.ramp("strings", [(r0 - 0.1, 30), (r0 + 0.8, 96), (sc.rel(at("s17", "s")) - 0.15, 100), (sc.rel(at("s17", "s")), 50), (L - 0.3, 40)])
    sc.ramp("cello", [(0, 0), (2.0, 70), (L - 1.0, 74)])
    sc.ramp("bass", [(0, 0), (2.0, 64), (L - 1.0, 70)])
    sc.marks.append((round(r0, 2), "cluster C-Db-G in the BEAT after 'He had a reason.'"))
    return sc


def mus4(s0, s1):
    """The flight ([MUSIC IN: pulse]): pizzicato + contrabass ostinato on C, quickening 92 -> 116 bpm; tremolo strings from
    'black cloud'; a cello line rising under the storm; a high D-flat rub on 'a bright light on the wing'; cut dead on
    'Now it's all over.'"""
    L = s1 - s0
    sc = Score("MUS4", "flight", s0, L, 100, SEED + 4)
    pulse(sc, 0.3, L, 92, 116, ((0, 36, 58), (1, 36, 44), (2, 31, 52), (3, 36, 48)), thump=False, label="flight ostinato")
    pulse_b = [(t, d, p - 12, v) for t, d, p, v in sc.notes["pizz"][::2]]
    for t, d, p, v in pulse_b:
        sc.note("bass", t, d * 1.5, max(24, p), v - 6, human=False)
    cl = sc.rel(at("s20", "s")) - 0.2
    sc.chord("trem", cl, L - cl, [48, 55], 50)
    line = [48, 50, 51, 53, 55, 56, 55]
    t0 = sc.rel(at("s21", "s")) - 0.2
    step = (L - t0) / len(line)
    for i, p in enumerate(line):
        sc.note("cello", t0 + i * step, step + 0.1, p, 52 + 3 * i)
    w = sc.rel(at("s22", "s"))
    sc.chord("strings", w, L - w, [61, 67, 72], 50)
    sc.synth["sub"] = subpad(L, [(cl, L, 24, 0.8)], SEED + 41)
    sc.ramp("pizz", [(0, 50), (cl, 80), (L - 0.1, 110)])
    sc.ramp("bass", [(0, 40), (cl, 70), (L - 0.1, 100)])
    sc.ramp("trem", [(cl, 20), (L - 0.2, 115)])
    sc.ramp("cello", [(t0, 60), (L - 0.2, 110)])
    sc.ramp("strings", [(w, 40), (L - 0.2, 105)])
    sc.hard_end = True
    return sc


def mus5(s0, s1):
    """Christmas morning ([MUSIC IN: air, very low]): sub pad and very high soft strings; E-flat light on 'Christmas Day';
    after 'Now she has to choose.' only the pad and a cello pedal; the theme's rising half after 'as her father taught her';
    a D-flat rub on 'her mother may still be here'; hope (E-flat maj7) on 'Then she finds water'; out on 'not the only one alive'."""
    L = s1 - s0
    sc = Score("MUS5", "christmas", s0, L, 60, SEED + 5)
    R = lambda i, o=-0.3: sc.rel(at(i, "s")) + o
    sc.synth["sub"] = subpad(L, [(0.0, L, 24, 0.55)], SEED + 51)
    hi = [(0.0, [79]), (R("d03"), [80]), (R("d05"), [77]), (R("d06"), [79]), (R("d07"), [82])]
    for (t, ps), e in zip(hi, [h[0] for h in hi[1:]] + [R("d08")]):
        sc.chord("strings", t, e - t + 0.3, ps, 32)
    choose = R("d08")
    sc.note("cello", choose, R("d14") - choose, 36, 42)
    theme(sc, "piano", sc.rel(gap("d09")[0]) + 0.05, FATHER, 36, beat=0.5, hold_last=2.4)
    sc.chord("strings", R("d11"), R("d12") - R("d11") + 0.3, [61, 65], 34)
    hope = R("d14")
    chords(sc, [(hope, "Ebmaj7"), (R("d15"), "Gsus4")], L - 0.5, parts=("strings", "cello"), vel={"strings": 38, "cello": 40})
    sc.ramp("strings", [(0, 0), (4.0, 60), (choose - 0.5, 60), (choose, 0), (R("d11") - 0.1, 0), (R("d11"), 55), (R("d12"), 0),
                        (hope - 0.05, 0), (hope + 1.5, 66), (L - 1.0, 60), (L - 0.1, 0)])
    sc.ramp("cello", [(choose, 0), (choose + 1.5, 64), (hope + 1.0, 70), (L - 0.1, 0)])
    sc.pedal([sc.rel(gap("d09")[0])], sc.rel(gap("d09")[0]) + 3.0)
    return sc


def mus6(s0, s1):
    """The lens: restrained piano pulse (soft repeated E-flats) over pizzicato roots; the lessons theme complete under 'Her
    father had given her one, years before'; resolves to E-flat in the HOLD."""
    L = s1 - s0
    sc = Score("MUS6", "lens", s0, L, 76, SEED + 6)
    beat = 60 / 76
    l7 = sc.rel(at("l07", "s")) - 0.3
    plan = [(0.0, "Cm"), (sc.rel(at("l03", "s")) - 0.2, "Abmaj7"), (sc.rel(at("d16", "s")) - 0.3, "Fm9"), (sc.rel(at("l05", "s")) - 0.3, "Eb/G"),
            (l7, "Abmaj7"), (l7 + 5.0, "Bbsus2"), (L - 4.0, "Eb")]
    t = 0.4
    while t < l7 - 0.2:
        sc.note("piano", t, beat * 0.45, 75, 30)
        t += beat
    roots = {"Cm": 36, "Abmaj7": 32, "Fm9": 29, "Eb/G": 31, "Bbsus2": 34, "Eb": 27}
    for (t0, nm), t1 in zip(plan, [p[0] for p in plan[1:]] + [L]):
        tt = t0
        while tt < t1 - 0.1:
            sc.note("pizz", tt, beat, roots[nm] + 12, 46)
            tt += 2 * beat
    chords(sc, plan, L - 0.2, parts=("strings",), vel={"strings": 36})
    end = theme(sc, "piano", l7 + 0.4, LESSON, 44, beat=0.62, hold_last=3.5)
    sc.pedal([l7 + 0.4, l7 + 0.4 + 4 * 0.62], L - 0.1)
    sc.ramp("strings", [(0, 0), (3.0, 50), (l7, 56), (l7 + 2.0, 70), (L - 1.0, 64), (L - 0.1, 0)])
    sc.ramp("pizz", [(0, 70), (l7, 74), (end, 40), (L - 0.1, 0)])
    return sc


def mus7(s0, s1):
    """THE WALK ([MUSIC IN: pulse, low]): the walk pulse (pizzicato C . G C + a soft thump like a step) at 72 bpm, a cello
    ostinato, low strings C minor -> A-flat -> F minor -> G; stops dead on 'she hears planes'."""
    L = s1 - s0
    sc = Score("MUS7", "walk", s0, L, 72, SEED + 7)
    pulse(sc, 0.4, L, 72, 76)
    R = lambda i, o=-0.3: sc.rel(at(i, "s")) + o
    plan = [(0.4, "Cm"), (R("t02"), "Abmaj7"), (R("t04"), "Fm/C"), (R("t04") + 2.0, "Gsus4")]
    chords(sc, plan, L, parts=("strings", "cello"), vel={"strings": 36, "cello": 42})
    sc.ramp("strings", [(0, 0), (4.0, 56), (L - 0.05, 66)])
    sc.ramp("cello", [(0, 0), (2.0, 60), (L - 0.05, 72)])
    sc.ramp("pizz", [(0, 70), (L - 0.05, 86)])
    sc.hard_end = True
    return sc


def mus8(s0, s1):
    """Abandoned ([MUSIC IN: air, thin]): one thin high string line (G5, a sigh A-flat - G), a C6 above 'abandonment';
    a low C enters under 'already dead'; rings into the chapter HOLD."""
    L = s1 - s0
    sc = Score("MUS8", "abandoned", s0, L, 60, SEED + 8)
    R = lambda i, o=-0.2: sc.rel(at(i, "s")) + o
    sc.note("strings", 0.2, R("t14") - 0.2, 79, 34)
    sc.note("strings", R("t14"), 2.0, 80, 36)
    sc.note("strings", R("t14") + 2.0, R("t15") - R("t14") - 2.0, 79, 34)
    sc.note("strings", R("t14") + 0.6, R("t15") - R("t14"), 84, 26)
    dead = R("t15")
    sc.chord("strings", dead, L - dead, [72, 79], 32)
    sc.note("cello", dead, L - dead, 36, 46)
    sc.note("bass", dead, L - dead, 24, 42)
    sc.synth["sub"] = subpad(L, [(dead, L, 24, 0.6)], SEED + 81)
    sc.ramp("strings", [(0, 0), (3.0, 56), (L - 2.5, 56), (L - 0.1, 0)])
    sc.ramp("cello", [(dead, 0), (dead + 2.0, 70), (L - 2.5, 66), (L - 0.1, 0)])
    sc.ramp("bass", [(dead, 0), (dead + 2.0, 64), (L - 0.1, 0)])
    return sc


def mus9(s0, s1):
    """The two lessons: soft C minor; her mother's falling half on piano after 'Her mother had taught her'; a D-flat rub on
    'not coming from her creek'; on h06 the cello plays her father's rising half, the piano answers with her mother's;
    a slow swell under 'She leaves the creek', cut on 'towards the sound'."""
    L = s1 - s0
    sc = Score("MUS9", "lessons", s0, L, 60, SEED + 9)
    R = lambda i, o=-0.3: sc.rel(at(i, "s")) + o
    plan = [(0.0, "Cm"), (R("h04"), "Abmaj7"), (R("h05"), "Db/C"), (R("h06"), "Cm9"), (R("h06b"), "Fm9"), (R("h07"), "Db/C"),
            (R("h08"), "Gsus4")]
    chords(sc, plan, L, parts=("strings", "bass"), vel={"strings": 36, "bass": 36})
    theme(sc, "piano", sc.rel(gap("h04")[0]) + 0.05, MOTHER, 38, beat=0.45, hold_last=2.0)
    h6 = TL.by_id["h06"]
    mid = h6["start"] + 0.5 * (h6["end"] - h6["start"])
    theme(sc, "cello", sc.rel(mid) - 0.6, FATHER, 50, beat=0.5, transpose=-12, hold_last=2.0, label="father's half (cello)")
    theme(sc, "piano", sc.rel(gap("h06")[0]) + 0.05, MOTHER, 40, beat=0.45, hold_last=2.0, label="mother's half (piano)")
    sc.pedal([sc.rel(gap("h04")[0]), sc.rel(gap("h06")[0])], L - 0.05)
    sw = R("h08")
    sc.chord("trem", sw, L - sw, [48, 55, 60], 40)
    sc.ramp("strings", [(0, 0), (3.0, 56), (sw, 60), (L - 0.05, 96)])
    sc.ramp("bass", [(0, 0), (3.0, 56), (L - 0.05, 80)])
    sc.ramp("trem", [(sw, 10), (L - 0.05, 100)])
    sc.hard_end = True
    return sc


def mus10(s0, s1):
    """The river: the lessons theme complete and warm (E-flat): the rising half after 'Her father gave her the water',
    the falling half after 'Her mother gave her the river'; flowing piano under 'lets the current carry her'; darkens on
    'the first air search is called off' (C minor -> A-flat -> G sus); fades in the HOLD."""
    L = s1 - s0
    sc = Score("MUS10", "river", s0, L, 60, SEED + 10)
    R = lambda i, o=-0.3: sc.rel(at(i, "s")) + o
    h10 = TL.by_id["h10"]
    half = h10["start"] + 0.48 * (h10["end"] - h10["start"])
    plan = [(0.0, "Eb"), (sc.rel(half), "Abmaj7"), (R("h11"), "Eb/G"), (R("h11") + 2.6, "Bbsus2"), (R("h12"), "Cm"),
            (R("h12") + 2.0, "Abmaj7"), (sc.rel(gap("h12")[0]), "Gsus4")]
    chords(sc, plan, L, parts=("strings", "cello", "bass"), vel={"strings": 42, "cello": 44, "bass": 40})
    theme(sc, "piano", sc.rel(half) - 0.9, FATHER, 44, beat=0.42, hold_last=1.4)
    theme(sc, "piano", sc.rel(gap("h10")[0]) + 0.02, MOTHER, 44, beat=0.45, hold_last=2.6)
    arp = [63, 67, 70, 74, 75, 74, 70, 67]
    t = R("h11") + 0.2
    i = 0
    while t < R("h12") - 0.2:
        sc.note("piano", t, 0.5, arp[i % len(arp)], 30)
        t += 0.3
        i += 1
    sc.pedal([0.1, sc.rel(half), R("h11"), R("h12")], L - 0.1)
    for part, base in (("strings", 70), ("cello", 70), ("bass", 64)):
        sc.ramp(part, [(0, 0), (2.0, base), (R("h12"), base), (L - 2.0, base - 8), (L - 0.1, 0)])
    return sc


def mus11(s0, s1):
    """The forest workers ([MUSIC IN: air, warm for the first time]): ensemble and cello in E-flat; the lessons theme in
    the gap after 'Now they wait for her.'; the walk pulse returns gently as the boat carries her downriver (w13);
    suspended under 'Were her parents' lessons enough?'; resolves on 'Nobody could plan that.'; soft under the subscribe line."""
    L = s1 - s0
    sc = Score("MUS11", "warm", s0, L, 80, SEED + 11)
    R = lambda i, o=-0.3: sc.rel(at(i, "s")) + o
    plan = [(0.0, "Eb"), (R("w09"), "Abmaj7"), (R("w10"), "Bb/D"), (R("w11"), "Cm"), (R("w12"), "Abmaj7"), (R("w13"), "Eb"),
            (R("w13") + 4.0, "Eb/G"), (R("w14"), "Abmaj7"), (R("w15"), "Fm9"), (R("w14b"), "Bbsus2"), (sc.rel(gap("w14b")[0]), "Eb")]
    chords(sc, plan, L, parts=("ensemble", "cello", "bass"), vel={"ensemble": 42, "cello": 44, "bass": 38})
    theme(sc, "piano", sc.rel(gap("w10")[0]) + 0.05, LESSON, 42, beat=0.5, hold_last=3.0)
    pulse(sc, R("w13", 0.2), R("w14", -0.2), 80, 84, ((0, 39, 44), (2, 34, 36), (3, 39, 40)), thump=False, label="the walk pulse, now the boat")
    sc.pedal([sc.rel(gap("w10")[0])], sc.rel(gap("w10")[0]) + 6.0)
    for part, base in (("ensemble", 72), ("cello", 70), ("bass", 62)):
        sc.ramp(part, [(0, 0), (3.0, base), (R("w14"), base + 4), (sc.rel(gap("w14b")[0]), base + 8), (L - 3.0, base - 6), (L - 0.1, 0)])
    sc.ramp("pizz", [(R("w13"), 60), (R("w14"), 60)])
    return sc


def mus12(s0, s1):
    """Her father, then the airline ([MUSIC IN: low]): low strings; the theme (rising half, resolving to E-flat) in the
    BEAT 2 after 'she sees her father'; lighter under the joke; darker for LANSA (C pedal, D-flat rub); unresolved C (no 3rd)
    under 'we cannot tell you why it fell'."""
    L = s1 - s0
    sc = Score("MUS12", "father", s0, L, 60, SEED + 12)
    R = lambda i, o=-0.3: sc.rel(at(i, "s")) + o
    plan = [(0.0, "Ebmaj7"), (R("a02"), "Abmaj7"), (R("a02b"), "Fm9"), (R("a03"), "Abmaj7"), (sc.rel(gap("a03")[0]), "Eb"),
            (R("a18"), "Cm"), (R("a19"), "Db/C"), (R("a22"), "Cm"), (R("a23"), "C5")]
    chords(sc, plan, L, parts=("strings", "cello", "bass"), vel={"strings": 38, "cello": 42, "bass": 38})
    theme(sc, "piano", sc.rel(gap("a02")[0]) + 0.1, FATHER + [(4.0, 3.0, 63)], 40, beat=0.48, hold_last=2.6)
    sc.pedal([sc.rel(gap("a02")[0]) + 0.1], sc.rel(gap("a02")[0]) + 4.0)
    sc.synth["sub"] = subpad(L, [(R("a18"), L, 24, 0.55)], SEED + 121)
    for part, base in (("strings", 64), ("cello", 70), ("bass", 62)):
        sc.ramp(part, [(0, 0), (3.0, base), (R("a18"), base), (R("a18") + 2.0, base + 4), (L - 2.0, base), (L - 0.1, 0)])
    return sc


def mus13(s0, s1):
    """The wreck: the walk pulse returns (callback) as the plane retraces her route, 76 -> 92 bpm; A-flat lift on 'They went
    anyway.'; a D-flat rub on 'found nothing'; tremolo G5 swelling on 'a flash of metal'; full and rising into a hard cut."""
    L = s1 - s0
    sc = Score("MUS13", "search", s0, L, 84, SEED + 13)
    R = lambda i, o=-0.3: sc.rel(at(i, "s")) + o
    pulse(sc, 0.4, L, 76, 92, label="the walk pulse returns (the search)")
    plan = [(0.0, "Cm"), (R("a06"), "Fm/C"), (R("a07"), "Abmaj7"), (R("a08"), "Cm9"), (R("a09"), "Db/C"), (R("a10"), "Cm"),
            (R("a11"), "Gsus4")]
    chords(sc, plan, L, parts=("strings", "cello", "bass"), vel={"strings": 40, "cello": 46, "bass": 42})
    fl = R("a10", 0.0) + 1.0
    sc.chord("trem", fl, L - fl, [79, 84], 44)
    sc.synth["sub"] = subpad(L, [(R("a09"), L, 24, 0.8)], SEED + 131)
    sc.ramp("strings", [(0, 0), (3.0, 56), (R("a09"), 66), (L - 0.05, 100)])
    sc.ramp("cello", [(0, 0), (2.0, 60), (L - 0.05, 100)])
    sc.ramp("bass", [(0, 0), (2.0, 56), (L - 0.05, 96)])
    sc.ramp("trem", [(fl, 10), (L - 0.05, 110)])
    sc.ramp("pizz", [(0, 66), (L - 0.05, 100)])
    sc.hard_end = True
    return sc


def mus14(s0, s1):
    """The coda ([MUSIC IN: air]): piano alone over a low pad, the lessons theme complete one last time, slower;
    resolves to E-flat over a low C (both keys at once); fades; the trickle remains."""
    L = s1 - s0
    sc = Score("MUS14", "coda", s0, L, 60, SEED + 14)
    sc.synth["sub"] = subpad(L, [(0.0, L, 27, 0.45)], SEED + 141, fifth=0.5)
    chords(sc, [(0.0, "Abmaj7"), (sc.rel(at("z05", "s")) - 0.3, "Eb")], L, parts=("strings",), vel={"strings": 34})
    t = theme(sc, "piano", 0.6, FATHER, 40, beat=0.62, hold_last=2.0)
    theme(sc, "piano", max(t + 0.6, sc.rel(at("z05", "s")) + 0.2), MOTHER, 40, beat=0.62, hold_last=4.0)
    sc.chord("piano", L - 4.2, 4.0, [36, 51, 55, 58], 30, roll=0.05)
    sc.pedal([0.5, sc.rel(at("z05", "s")) + 0.2, L - 4.2], L - 0.05)
    sc.ramp("strings", [(0, 0), (3.0, 50), (L - 3.0, 46), (L - 0.1, 0)])
    return sc


MAKERS = {f"MUS{i}": f for i, f in enumerate((mus1, mus2, mus3, mus4, mus5, mus6, mus7, mus8, mus9, mus10, mus11, mus12, mus13, mus14), 1)}
MIXES = {   # part gains (dB, after each part is normalised), hall RT60, fades, cue loudness
    "MUS1": dict(gain=dict(sub=-3, strings=-3, cello=-4, bass=-6, piano=-3), rt60=3.0, fin=2.5, fout=0.03, lufs=-24.0),
    "MUS2": dict(gain=dict(strings=-2, cello=-4, bass=-8, piano=-2), rt60=2.8, fin=2.5, fout=0.03, lufs=-24.0),
    "MUS3": dict(gain=dict(cello=-3, bass=-7, piano=-3, strings=-4), rt60=2.6, fin=1.5, fout=1.0, lufs=-25.0),
    "MUS4": dict(gain=dict(pizz=-3, bass=-5, trem=-3, cello=-4, strings=-6, sub=-6), rt60=2.0, fin=1.0, fout=0.012, lufs=-23.0),
    "MUS5": dict(gain=dict(sub=-4, strings=-5, cello=-4, piano=-3), rt60=3.2, fin=3.0, fout=1.6, lufs=-25.5),
    "MUS6": dict(gain=dict(piano=-2, pizz=-5, strings=-5), rt60=2.4, fin=1.5, fout=1.8, lufs=-25.0),
    "MUS7": dict(gain=dict(pizz=-2, thump=-4, strings=-6, cello=-4), rt60=2.0, fin=1.2, fout=0.012, lufs=-24.0),
    "MUS8": dict(gain=dict(strings=-3, cello=-4, bass=-7, sub=-6), rt60=3.4, fin=2.0, fout=2.5, lufs=-25.5),
    "MUS9": dict(gain=dict(piano=-2, cello=-2, strings=-5, bass=-8, trem=-5), rt60=2.8, fin=1.5, fout=0.012, lufs=-24.5),
    "MUS10": dict(gain=dict(piano=-1, strings=-3, cello=-4, bass=-8), rt60=3.0, fin=1.5, fout=2.5, lufs=-23.5),
    "MUS11": dict(gain=dict(ensemble=-2, cello=-3, bass=-8, piano=-2, pizz=-7), rt60=2.8, fin=2.5, fout=2.6, lufs=-23.5),
    "MUS12": dict(gain=dict(strings=-3, cello=-3, bass=-7, piano=-2, sub=-7), rt60=3.0, fin=2.0, fout=2.0, lufs=-24.5),
    "MUS13": dict(gain=dict(pizz=-2, thump=-4, strings=-4, cello=-4, bass=-6, trem=-4, sub=-6), rt60=2.2, fin=1.2, fout=0.012, lufs=-23.0),
    "MUS14": dict(gain=dict(piano=-1, strings=-6, sub=-7), rt60=3.4, fin=2.0, fout=2.8, lufs=-24.0),
}
SEND = dict(piano=0.42, strings=0.33, cello=0.26, bass=0.10, pizz=0.25, ensemble=0.33, trem=0.25, sub=0.0, thump=0.12)


# ----------------------------------------------------------------------------- mixing helpers (episode 01's numbers)
def hall_ir(rt60, seed, predelay=0.022):
    rng = np.random.default_rng(seed)
    n = int(rt60 * 1.25 * SR)
    t = np.arange(n) / SR
    ir = np.zeros((n, 2))
    for ch in range(2):
        nz = rng.standard_normal(n)
        acc = np.zeros(n)
        for lo, hi, k in ((None, 400, 1.15), (400, 3000, 1.0), (3000, None, 0.55)):
            sos = (signal.butter(2, hi, "lowpass", fs=SR, output="sos") if lo is None else
                   signal.butter(2, lo, "highpass", fs=SR, output="sos") if hi is None else
                   signal.butter(2, [lo, hi], "bandpass", fs=SR, output="sos"))
            acc += signal.sosfilt(sos, nz) * np.exp(-6.91 * t / (rt60 * k))
        acc *= np.minimum(1, t / 0.06)
        for d, g in ((0.011, 0.5), (0.019, 0.38), (0.027, 0.3), (0.041, 0.22), (0.053, 0.18), (0.067, 0.12)):
            acc[int((d + rng.uniform(-0.003, 0.003)) * SR)] += g * (1 if rng.random() > 0.3 else -1) * 6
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
    lv = np.convolve(lv, np.ones(50) / 50, "same")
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
    return x * gs[:, None], float(g.min()) if nb else 0.0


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


def octave_bands(x):
    m = x.mean(1)
    f, p = signal.welch(m, SR, nperseg=8192)
    out = {}
    for fc in (31.5, 63, 125, 250, 500, 1000, 2000, 4000, 8000, 16000):
        sel = (f >= fc / np.sqrt(2)) & (f < fc * np.sqrt(2))
        out[str(fc)] = float(p[sel].sum())
    tot = sum(out.values()) + 1e-30
    return {k: round(100 * v / tot, 2) for k, v in out.items()}


def build(sc, renderer):
    meter = pyln.Meter(SR)
    n = int(round(sc.length * SR))
    cfg = MIXES[sc.name]
    parts = [p for p in PARTS if sc.notes[p]]
    write_midi(sc, parts, MIDI_DIR / f"{sc.name}.mid")
    layers = {}
    for p in parts:
        if renderer == "fluid":
            layers[p] = render_fluid(sc, p)
        else:
            write_midi(sc, [p], MIDI_DIR / f"{sc.name}_{p}.mid")
            layers[p] = render_numpy(sc, p)
    layers.update({k: v[:n] for k, v in sc.synth.items()})
    dry, wet_in = np.zeros((n, 2)), np.zeros((n, 2))
    stats = {}
    for p, x in layers.items():
        x = np.concatenate([x, np.zeros((max(0, n - len(x)), 2))])[:n]
        L = meter.integrated_loudness(x) if np.any(x) else -np.inf
        g = 10 ** ((-23.0 + cfg["gain"].get(p, -6.0) - L) / 20) if np.isfinite(L) else 0.0
        stats[p] = dict(notes=len(sc.notes.get(p, [])), raw_lufs=round(float(L), 1), gain_db=cfg["gain"].get(p, -6.0))
        dry += x * g
        wet_in += x * g * SEND.get(p, 0.2)
    ir = hall_ir(cfg["rt60"], SEED + zlib.crc32(sc.name.encode()) % 1000)
    wet = np.stack([signal.fftconvolve(wet_in[:, c], ir[:, c])[:n] for c in range(2)], 1)
    x = dry + wet * 0.55
    x = signal.sosfilt(signal.butter(2, 28, "highpass", fs=SR, output="sos"), x, axis=0)
    for f0, gdb, q in ((2500, -5.5, 0.7), (1500, -3.0, 0.8), (250, -1.5, 1.0)):   # voice pocket (episode 02 v3)
        b, a = peaking(f0, gdb, q)
        x = signal.lfilter(b, a, x, axis=0)
    x, gr = compress(x, 2.0)
    for a, b in sc.cut:
        i0, i1 = int(a * SR), int(b * SR)
        r = int(0.012 * SR)
        x[i0:i1] = 0
        x[max(0, i0 - r):i0] *= np.linspace(1, 0, i0 - max(0, i0 - r))[:, None]
        x[i1:i1 + r] *= np.linspace(0, 1, len(x[i1:i1 + r]))[:, None]
    if sc.end_at:
        i = int(sc.end_at * SR)
        x[i:] = 0
        x[i - int(0.03 * SR):i] *= np.linspace(1, 0, int(0.03 * SR))[:, None]
    fout = 0.012 if sc.hard_end else cfg["fout"]
    x *= fade(n, cfg["fin"], fout)[:, None]
    L = meter.integrated_loudness(x)
    x *= 10 ** ((cfg["lufs"] - L) / 20)
    tp = true_peak(x)
    if tp > -3.0:
        x *= 10 ** ((-3.0 - tp) / 20)
    L2, tp2 = meter.integrated_loudness(x), true_peak(x)
    OUT.mkdir(parents=True, exist_ok=True)
    wav = OUT / f"{sc.name}_{sc.slug}.wav"
    sf.write(wav, x.astype(np.float32), SR, subtype="PCM_24")
    if FF:
        subprocess.run([FF, "-hide_banner", "-loglevel", "error", "-nostdin", "-y", "-i", str(wav), "-c:a", "libmp3lame",
                        "-b:a", "192k", str(wav.with_suffix(".mp3"))], check=True)
    return dict(file=str(wav), renderer=renderer, slot_start_s=round(sc.t0, 3), seconds=round(n / SR, 3), samples=n,
                lufs_i=round(float(L2), 2), true_peak_dbtp=round(float(tp2), 2), compressor_max_gr_db=round(gr, 1),
                octave_band_energy_pct=octave_bands(x), parts=stats, marks=sorted(sc.marks))


def main(argv):
    want = argv[argv.index("--synth") + 1] if "--synth" in argv else "auto"
    have_fluid = bool(FLUID) and SF2.exists()
    renderer = "fluid" if (want in ("auto", "fluid") and have_fluid) else "numpy"
    if want == "fluid" and not have_fluid:
        sys.exit(f"FluidSynth ({FLUID or 'not found'}) or the SoundFont ({SF2}, exists={SF2.exists()}) is missing")
    print(f"renderer: {renderer}" + ("" if renderer == "fluid" else f"  (SKETCH: FluidSynth={FLUID or 'not found'}, SoundFont {SF2} exists={SF2.exists()})"))
    MIDI_DIR.mkdir(exist_ok=True)
    TMP.mkdir(parents=True, exist_ok=True)
    slots = load_slots()
    todo = [a for a in argv if a in MAKERS] or list(MAKERS)
    rp = HERE / "score_report.json"
    report = json.loads(rp.read_text(encoding="utf-8")) if rp.exists() else {}
    report["_about"] = dict(narration=str(TL.path), wav=str(TL.wav), renderer=renderer, soundfont=str(SF2) if renderer == "fluid" else None,
                            seed=SEED, key="C minor / E-flat major", themes="lessons G Bb C_ | Bb G F Eb_; walk pulse C . G C")
    for k in todo:
        s0, s1, stem = slots[k]
        sc = MAKERS[k](s0, s1)
        assert f"{sc.name}_{sc.slug}" == stem, (sc.name, sc.slug, stem)
        r = build(sc, renderer)
        report[k] = r
        print(f"{k}: {r['seconds']} s, {r['lufs_i']} LUFS, {r['true_peak_dbtp']} dBTP, parts {list(r['parts'])}")
    rp.write_text(json.dumps(report, indent=1), encoding="utf-8")
    shutil.rmtree(TMP, ignore_errors=True)


if __name__ == "__main__":
    main(sys.argv[1:])
