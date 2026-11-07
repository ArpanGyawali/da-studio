"""Original score for episode 02 (Manaslu 2022): twelve cues, MUS1-MUS12, composed in code and owned by the
channel. Nothing here imitates or quotes an existing piece.

    PY=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin/python   # mido + fluidsynth live here
    $PY compose_score.py            # all cues   (needs ../cue_sheet.csv: run ../cues.py first)
    $PY compose_score.py MUS6 MUS8  # some cues

Same pipeline as episode 01 (episodes/01-everest-1996/sound/music/score/compose_score.py, whose Score model,
MIDI writer, FluidSynth renderer, hall and compressor are imported, not copied): notes in Python, anchored to
the narration's pauses -> MIDI per part (music/midi/) -> FluidSynth + MuseScore_General.sf2 (MIT; piano samples
public domain) -> numpy synth layers -> hall -> voice-pocket EQ -> 2:1 compression -> fades -> target LUFS ->
exactly the slot length. WAVs go to BULK/score (48 kHz stereo 24-bit), MP3s for listening beside them.

KEY: D minor / F major (the relative major), A = 440 Hz, so the D1 sub sits at 36.71 Hz like episode 01's D drone.

THEMES
  cold "Manaslu" theme  D5 G5 A5 . G5 D5   (+5 +2, -2 -5): an ascent that stops and falls back. Played by a
                        synthesised "glass" layer (pure sine partials, like string harmonics) over a D1 sub.
                        It only speaks in the narrator's pauses.
  warm human theme      F major, stepwise, hymn-like: A G F_ | G A C_ | A G F D | E F_  (cello, then piano;
                        in sorrow it turns to D minor: A G F_ | G A Bb_ | A G F D | E D_). For the Nepali
                        workers: the fixers, Anup Rai, Lalita Rai, Yukta Gurung. Diatonic and plain on purpose:
                        no drones-and-flute "exotic" colour, no pentatonic cliche.
  channel motif         "the way down" (episode 01): tonic, fifth up, step, third, step down to the tonic.
                        Here in D (D5 A5 G5 E5 D5), complete once, in the memorial, resolving to D major.
"""
import csv
import importlib.util
import json
import shutil
import subprocess
import sys
import zlib
from pathlib import Path

import numpy as np
import pyloudnorm as pyln
import soundfile as sf
from scipy import signal

HERE = Path(__file__).resolve().parent
SOUND = HERE.parent
REPO = SOUND.parents[2]
EP01_SCORE = REPO / "episodes" / "01-everest-1996" / "sound" / "music" / "score" / "compose_score.py"
BULK = Path("/data/gpfs/projects/punim0406/da_render/ep02_sound/score")
sys.path.insert(0, str(SOUND))
from narr02 import Timeline  # noqa: E402

_spec = importlib.util.spec_from_file_location("ep01_compose", EP01_SCORE)
cs1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cs1)
cs1.MIDI_DIR = HERE / "midi"
cs1.TMP = BULK / "_render"
cs1.PARTS.update({"ensemble": dict(prog=48, pan=60), "trem": dict(prog=44, pan=66), "harp": dict(prog=46, pan=40),
                  "vibes": dict(prog=11, pan=84), "clar": dict(prog=71, pan=74), "violin": dict(prog=40, pan=76)})
cs1.HUMAN_SD.update({"ensemble": 0.02, "trem": 0.015, "harp": 0.006, "vibes": 0.006, "clar": 0.012, "violin": 0.015})
Score, mtof = cs1.Score, cs1.mtof

SR = 48000
SEED = 2022
TL = Timeline()
FF = cs1.FF

# ----------------------------------------------------------------------------- narration anchors
def at(key, edge="s", off=0.0):
    r = TL.find(key)
    if r is None:
        raise KeyError(key)
    return (r[0] if edge == "s" else r[1]) + off


def gaps_in(t0, t1, min_len=0.45):
    out, last = [], t0
    for r in TL.rows:
        if r["end"] <= t0 or r["start"] >= t1:
            continue
        if r["start"] - last >= min_len:
            out.append((last, r["start"]))
        last = max(last, r["end"])
    if t1 - last >= min_len:
        out.append((last, t1))
    return out


def gap_after(lid):
    return TL.gap_after(lid)


def load_slots():
    rows = {r["cue_id"]: r for r in csv.DictReader(open(SOUND / "cue_sheet.csv")) if r["layer"] == "music"}
    return {k: (float(r["start_s"]), float(r["end_s"]), Path(r["file"]).stem) for k, r in rows.items()}


# ----------------------------------------------------------------------------- harmony (D minor / F major)
V = {   # bass (contrabass), cello pair, slow strings (high, soft), ensemble (mid), glass colour tones
    "Dm9":    dict(b=[26], c=[38, 45], s=[69, 76], e=[57, 62, 65], g=[81, 88]),
    "Dm":     dict(b=[26], c=[38, 45], s=[65, 69], e=[57, 62, 65], g=[74, 81]),
    "Dsus2":  dict(b=[26], c=[38, 45], s=[64, 69], e=[57, 62, 64], g=[76, 81]),
    "D":      dict(b=[26], c=[38, 45], s=[66, 69], e=[57, 62, 66], g=[78, 81]),
    "Bbmaj7": dict(b=[34], c=[34, 41], s=[69, 74], e=[57, 62, 65], g=[81, 86]),
    "Bb#11":  dict(b=[34], c=[34, 41], s=[64, 69], e=[57, 62, 64], g=[76, 81]),
    "Gm9":    dict(b=[31], c=[31, 38], s=[69, 74], e=[58, 62, 65], g=[81, 86]),
    "Gm/D":   dict(b=[26], c=[38, 43], s=[67, 70], e=[55, 62, 67], g=[79, 86]),
    "Fmaj7":  dict(b=[29], c=[41, 48], s=[69, 76], e=[57, 60, 64], g=[81, 88]),
    "F":      dict(b=[29], c=[41, 48], s=[65, 72], e=[57, 60, 65], g=[77, 84]),
    "F/A":    dict(b=[33], c=[45, 53], s=[65, 72], e=[57, 60, 65], g=[77, 84]),
    "C/E":    dict(b=[28], c=[40, 48], s=[67, 72], e=[55, 60, 64], g=[79, 84]),
    "Csus2":  dict(b=[36], c=[36, 43], s=[67, 74], e=[55, 60, 62], g=[79, 86]),
    "Asus4":  dict(b=[33], c=[33, 40], s=[69, 74], e=[57, 62, 64], g=[81, 86]),
    "Ebmaj7": dict(b=[27], c=[39, 46], s=[67, 74], e=[55, 58, 62], g=[79, 86]),
    "Eb/D":   dict(b=[26], c=[39, 46], s=[67, 70], e=[55, 58, 63], g=[79, 82]),
    "Dm(no3)": dict(b=[26], c=[38, 45], s=[62, 69], e=[50, 57, 62], g=[74, 81]),
}
COLD = [(0.0, 1.0, 74), (1.0, 1.0, 79), (2.0, 3.0, 81), (5.0, 1.0, 79), (6.0, 4.0, 74)]       # beats; D5 G5 A5_ G5 D5_
WARM = [[(0.55, 69), (0.55, 67), (2.2, 65)], [(0.55, 67), (0.55, 69), (2.2, 72)],
        [(0.55, 69), (0.55, 67), (0.8, 65), (1.4, 62)], [(0.55, 64), (2.6, 65)]]               # F major phrases
SORROW = [[(0.6, 69), (0.6, 67), (2.4, 65)], [(0.6, 67), (0.6, 69), (2.4, 70)],
          [(0.6, 69), (0.6, 67), (0.9, 65), (1.6, 62)], [(0.6, 64), (2.8, 62)]]               # D minor
WAYDOWN = [(0.0, 0.5, 0), (0.5, 1.5, 7), (2.0, 0.5, 5), (2.5, 1.0, 2), (3.5, 2.5, 0)]           # channel motif


def chords(sc, plan, end, parts=("bass", "cello", "strings"), vel=None, roll=0.0):
    """plan: [(t_rel, chord name)]; each chord holds to the next change (+ overlap)."""
    vel = vel or {}
    ts = [p[0] for p in plan[1:]] + [end]
    for (t, nm), e in zip(plan, ts):
        v = V[nm]
        for part in parts:
            key = {"bass": "b", "cello": "c", "strings": "s", "ensemble": "e", "trem": "c"}[part]
            sc.chord(part, t, e - t + 0.25, v[key], vel.get(part, 46), roll)
        sc.marks.append((round(t, 2), f"chord {nm}"))


def phrase(sc, part, t, notes, vel, transpose=0, hold_last=None):
    """notes: [(dur, pitch)] played from t; the last note may be held longer (sustains softly under speech)."""
    for i, (d, p) in enumerate(notes):
        last = i == len(notes) - 1
        sc.note(part, t, (hold_last if (last and hold_last) else d) + 0.05, p + transpose, vel - (3 if i else 0))
        t += d
    return t


def phrases_in_gaps(sc, part, phrases, gaps, vel, transpose=0, lead=0.12, hold=None, label="theme"):
    """One phrase per narration gap (rel times), in order; returns the start times used."""
    used = []
    for ph, (g0, g1) in zip(phrases, gaps):
        t = g0 + lead
        phrase(sc, part, t, ph, vel, transpose, hold)
        used.append(t)
        sc.marks.append((round(t, 2), f"{label} phrase {len(used)}"))
    return used


def cold_notes(t, beat=1.07, upto=5, start=0):
    return [(t + (on - COLD[start][0]) * beat, ln * beat, p) for on, ln, p in COLD[start:upto]]


# ----------------------------------------------------------------------------- numpy layers
def glass(length, notes, seed, bright=0.25):
    """Pure, cold 'harmonics': sine + a little 2nd/3rd partial, two voices 3 cents apart, slow attack,
    long release, gentle vibrato; each note placed in the stereo field. notes: [(t, dur, midi, amp)]."""
    rng = np.random.default_rng(seed)
    n = int(round(length * SR))
    out = np.zeros((n, 2))
    for t, d, m, a in notes:
        i0 = int(max(0, t) * SR)
        rel = 1.8
        k = min(n - i0, int((d + rel) * SR))
        if k <= 0:
            continue
        tt = np.arange(k) / SR
        f = mtof(m)
        vib = 1 + 0.0015 * np.sin(2 * np.pi * rng.uniform(4.2, 5.2) * tt) * np.clip(tt / 1.2, 0, 1)
        env = np.clip(tt / 0.35, 0, 1) ** 1.5 * np.where(tt < d, 1.0, np.exp(-(tt - d) / (rel / 4)))
        x = np.zeros(k)
        for det in (-0.0017, 0.0017):
            ph = 2 * np.pi * np.cumsum(f * (1 + det) * vib) / SR + rng.uniform(0, 6)
            x += np.sin(ph) + bright * np.sin(2 * ph) + 0.3 * bright * np.sin(3 * ph)
        p = rng.uniform(-0.5, 0.5)
        th = (p + 1) * np.pi / 4
        out[i0:i0 + k, 0] += x * env * a * np.cos(th)
        out[i0:i0 + k, 1] += x * env * a * np.sin(th)
    return out


def subpad(length, segs, seed, fifth=0.35):
    """Sub drone on the root (octave 1) + a soft fifth and octave, saturated a little so a TV speaker hears its
    harmonics; slow breathing; segments cross-fade. segs: [(t0, t1, midi_root, amp)]."""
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


# ----------------------------------------------------------------------------- the cues
def mus1(s0, s1):
    """Cold open + promise: D1 sub, contrabass pedal, the cold theme in the pauses, a string swell that is cut by the title sting."""
    L = s1 - s0
    sc = Score("MUS1", "coldopen", s0, L, 56, SEED + 1)
    hit = sc.rel(at("p02", "e", 0.22))        # the title sting's hit (cues.py STING1)
    sc.synth["sub"] = subpad(L, [(0.0, hit, 26, 1.0)], SEED + 11)
    sc.note("bass", 1.5, hit - 1.5, 38, 40)
    g = []
    a, b = gap_after("c07")                    # 1.6 s pause after "clicked into her skis"
    g += cold_notes(sc.rel(a) + 0.25, 0.75, 3)                      # D G A_ (the A rings under "So what changed")
    a2, _ = gap_after("c08")
    g += [(sc.rel(a2) + 0.15, 1.2, 79, 0), (sc.rel(a2) + 0.85, 5.0, 74, 0)]   # G D: falls back
    sc.synth["glass"] = glass(L, [(t, d, p, 0.10) for t, d, p, *_ in g], SEED + 12)
    sc.marks += [(round(t, 2), f"cold theme note {p}") for t, d, p, *_ in g]
    p1 = sc.rel(at("p01a", "s")) - 0.3
    plan = [(p1, "Dm9"), (sc.rel(gap_after("p01a")[0]) + 0.1, "Bbmaj7"), (sc.rel(gap_after("p01b")[0]) + 0.1, "Gm9"),
            (sc.rel(at("before this morning is over", "e")) + 0.2, "Asus4")]
    chords(sc, plan, hit + 0.05, parts=("strings", "cello"), vel={"strings": 40, "cello": 44})
    for part, base in (("strings", 70), ("cello", 76)):
        sc.ramp(part, [(p1, 0), (p1 + 3.0, base), (hit - 2.2, base), (hit - 0.05, base + 30), (hit + 0.05, 0)])
    sc.ramp("bass", [(0, 0), (4.0, 70), (hit - 2.0, 74), (hit - 0.05, 100), (hit + 0.05, 0)])
    sc.end_at = hit + 0.06
    return sc


def mus2(s0, s1):
    """Setup ('air'): airy F-major strings and piano droplets in the pauses; strings only under her WEF clip;
    then the re-hook: a D1 sub, the cold theme in full across three pauses around 'Mountain of the Spirit'."""
    L = s1 - s0
    sc = Score("MUS2", "setup", s0, L, 66, SEED + 2)
    rh = sc.rel(at("r01", "s")) - 0.4
    wef0, wef1 = sc.rel(at("s08", "s")) - 0.3, sc.rel(at("s08", "e")) + 0.3
    plan = [(0.0, "Fmaj7"), (sc.rel(at("s03", "s")) - 0.4, "C/E"), (sc.rel(at("s04", "s")) - 0.4, "Dm9"),
            (sc.rel(at("s07", "s")) - 0.3, "Bbmaj7"), (wef1 + 0.2, "F/A"), (sc.rel(at("s10", "s")) - 0.3, "Csus2"),
            (rh, "Dm9"), (sc.rel(at("r04", "s")) - 0.3, "Bbmaj7"), (sc.rel(at("r06", "s")) - 0.3, "Gm9"),
            (sc.rel(at("r07", "e")) + 0.2, "Asus4"), (sc.rel(at("r08", "s")) - 0.3, "Dm")]
    chords(sc, plan, L - 1.5, parts=("strings", "cello"), vel={"strings": 40, "cello": 40})
    chords(sc, [(rh, "Dm9"), (sc.rel(at("r04", "s")) - 0.3, "Bbmaj7"), (sc.rel(at("r06", "s")) - 0.3, "Gm9"),
                (sc.rel(at("r07", "e")) + 0.2, "Asus4"), (sc.rel(at("r08", "s")) - 0.3, "Dm")], L - 1.5, parts=("bass",), vel={"bass": 40})
    sc.synth["sub"] = subpad(L, [(rh, L - 1.0, 26, 0.7)], SEED + 21)
    rng = sc.rng
    drops = {"Fmaj7": [77, 81, 84, 76], "C/E": [76, 79, 84], "Dm9": [76, 77, 81], "Bbmaj7": [77, 81, 74], "F/A": [77, 81, 84],
             "Csus2": [74, 79, 81], "Dm": [74, 77, 81], "Gm9": [74, 79, 81], "Asus4": [76, 81]}

    def chord_at(t):
        cur = plan[0][1]
        for t0, nm in plan:
            if t >= t0 - 1e-6:
                cur = nm
        return cur
    k = 0
    for g0, g1 in gaps_in(s0, s0 + rh, 0.55):         # piano droplets: a soft high note answers the narrator
        t = sc.rel(g0) + 0.15
        if wef0 - 1 < t < wef1 or t < 0.5:
            continue
        k += 1
        if k % 2 == 0:
            sc.note("piano", t, 2.2, int(rng.choice(drops[chord_at(t)])), int(rng.integers(30, 38)))
    # the cold theme in full across the re-hook pauses (glass), D G | A_ | G D_
    gs = [sc.rel(gap_after(x)[0]) for x in ("r01", "r02", "r03")]
    notes = [(gs[0] + 0.12, 0.7, 74), (gs[0] + 0.5, 3.0, 79), (gs[1] + 0.12, 5.5, 81), (gs[2] + 0.12, 0.8, 79), (gs[2] + 0.55, 6.0, 74)]
    sc.synth["glass"] = glass(L, [(t, d, p, 0.10) for t, d, p in notes], SEED + 22)
    sc.marks += [(round(t, 2), f"cold theme {p}") for t, d, p in notes]
    sc.pedal([0.1] + [p[0] for p in plan[1:7]], rh)
    for part, base in (("strings", 70), ("cello", 70), ("bass", 70)):
        keys = [(0, 0 if part != "strings" else 10), (4.0, base), (wef0, base), (wef0 + 1.0, base - 14), (wef1, base - 14), (wef1 + 1.5, base),
                (rh - 1.0, base - 6), (rh + 2.0, base + 4), (L - 4.0, base), (L - 0.5, 0)]
        sc.ramp(part, keys)
    return sc


def mus3(s0, s1):
    """The rope fixers: the warm human theme, first statement, solo cello in the pauses over soft ensemble."""
    L = s1 - s0
    sc = Score("MUS3", "fixers", s0, L, 60, SEED + 3)
    gs = [(sc.rel(a), sc.rel(b)) for a, b in (gap_after("r09"), gap_after("r10"), gap_after("r11"), gap_after("r12"))]
    plan = [(0.0, "F"), (gs[0][0] + 0.1, "C/E"), (gs[1][0] + 0.1, "Dm"), (gs[2][0] + 0.1, "Bbmaj7"), (gs[3][0] + 0.1, "F")]
    chords(sc, plan, L - 0.6, parts=("ensemble", "bass"), vel={"ensemble": 40, "bass": 38})
    phrases_in_gaps(sc, "cello", WARM, gs, 58, transpose=-12, hold=3.2, label="warm theme (cello)")
    for part, base in (("ensemble", 72), ("bass", 66), ("cello", 92)):
        sc.ramp(part, [(0, 0), (2.5, base), (gs[3][0], base), (gs[3][0] + 0.6, base + 6), (L - 1.4, base - 30), (L - 0.3, 0)])
    return sc


def mus4(s0, s1):
    """Base camp, looking up: a slow build (pizz D pedal, cello rising line, cold theme fragment); STOP dead in
    the BEAT before 'And she goes back up'; a low Bb#11 under the line; unresolved Asus4 into mid-roll 1."""
    L = s1 - s0
    sc = Score("MUS4", "lookingup", s0, L, 50, SEED + 4)
    stop = sc.rel(at("d21", "e", 0.08))
    back = sc.rel(at("d22", "s", -0.02))
    look = sc.rel(at("d17", "s"))
    plan = [(0.0, "Dm"), (sc.rel(at("d16", "s")) - 0.3, "Fmaj7"), (look - 0.3, "Dm9"), (sc.rel(at("d19", "s")) - 0.3, "Bbmaj7"),
            (sc.rel(at("d20", "s")) - 0.3, "Gm9"), (sc.rel(at("d21", "s")) - 0.3, "Asus4")]
    chords(sc, plan, stop, parts=("strings", "cello", "bass"), vel={"strings": 42, "cello": 46, "bass": 44})
    t = look
    while t < stop - 0.4:                                 # pizz pulse on D, quickening
        sc.note("pizz", t, 0.4, 38, 52 + int(10 * (t - look) / (stop - look)))
        t += 1.25 - 0.45 * (t - look) / (stop - look)
    g17 = sc.rel(gap_after("d17")[0])
    sc.synth["glass"] = glass(L, [(g17 + 0.1, 0.6, 74, 0.09), (g17 + 0.45, 4.0, 79, 0.09), (sc.rel(gap_after("d19")[0]) + 0.1, 4.0, 81, 0.09)], SEED + 41)
    sc.marks += [(round(stop, 2), "STOP: silence in the BEAT"), (round(back, 2), "re-entry on 'And she goes back up'")]
    # after: low Bb#11 under d22-d23, tremolo rising under the hook, Asus4 into the mid-roll
    after = [(back, "Bb#11"), (sc.rel(at("d24", "s")) - 0.3, "Gm/D"), (sc.rel(at("d25", "s")) - 0.2, "Asus4")]
    chords(sc, after, L - 0.3, parts=("cello", "bass", "strings"), vel={"cello": 54, "bass": 50, "strings": 44})
    sc.chord("trem", sc.rel(at("d24", "s")), L - sc.rel(at("d24", "s")) - 0.3, [45, 52], 44)
    sc.synth["sub"] = subpad(L, [(back, L - 0.5, 26, 0.9)], SEED + 42)
    for part, base in (("strings", 66), ("cello", 70), ("bass", 70), ("pizz", 90)):
        sc.ramp(part, [(0, 0), (3.0, base - 6), (look, base - 4), (stop - 0.6, base + 22), (stop - 0.02, base + 24), (stop, 0),
                       (back - 0.01, 0), (back, base + 4), (L - 2.5, base + 10), (L - 0.3, 0)])
    sc.ramp("trem", [(0, 0), (sc.rel(at("d24", "s")), 30), (L - 1.5, 90), (L - 0.3, 0)])
    sc.cut = [(stop, back)]                                # hard silence window (applied after the reverb)
    return sc


def mus5(s0, s1):
    """Lens 1, light and curious: pizzicato walking in D dorian at 84 bpm, vibraphone chords on the bar,
    piano answers in the short pauses ('A slope they knew. And other people nearby.'). Turns dark on 'back to Camp 3'."""
    L = s1 - s0
    sc = Score("MUS5", "lens1", s0, L, 84, SEED + 5)
    beat = 60 / 84
    turn = sc.rel(at("u03", "s")) - 0.3
    bars = [("Dm", [38, 45, 50, 53]), ("Gm/D", [43, 50, 46, 50]), ("Bbmaj7", [46, 53, 50, 45]), ("Csus2", [48, 43, 50, 55])]
    vib = {"Dm": [62, 65, 69, 72], "Gm/D": [62, 67, 70, 74], "Bbmaj7": [62, 65, 69, 70], "Csus2": [60, 62, 67, 69]}
    t, k = 0.6, 0
    while t < turn - 4 * beat:
        nm, walk = bars[(k // 2) % 4]
        for i, p in enumerate(walk):
            sc.note("pizz", t + i * beat, beat * 0.7, p, 54 if i == 0 else 46)
        if k % 2 == 0:
            sc.chord("vibes", t, 8 * beat, vib[nm], 34, roll=0.02)
        t += 4 * beat
        k += 1
    for lid, notes in (("l04", [(0.3, 81), (0.9, 77)]), ("l05", [(0.3, 79), (1.0, 74)]), ("l09", [(0.4, 76)]), ("l10", [(0.4, 74)])):  # v5.5: l12/l13 cut
        g = sc.rel(gap_after(lid)[0]) + 0.1
        phrase(sc, "piano", g, notes, 40)
    swell = sc.rel(gap_after("l11")[0])  # v5.5: was l13 (cut)
    sc.chord("strings", swell, turn - swell + 0.5, [65, 69, 74], 40)
    sc.synth["sub"] = subpad(L, [(turn, L, 26, 0.8)], SEED + 51)
    sc.synth["glass"] = glass(L, [(turn + 0.2, L - turn, 81, 0.08)], SEED + 52)
    for part, base in (("pizz", 80), ("vibes", 70), ("strings", 60)):
        sc.ramp(part, [(0, 0), (2.0, base), (turn - 1.0, base), (turn, base - 40), (L - 0.3, 0)])
    sc.marks.append((round(turn, 2), "turn: pizz out, D sub + A glass ('Now, back to Camp Three')"))
    return sc


def mus6(s0, s1):
    """Summit morning ([MUSIC IN: pulse]): no meter (the heartbeat SFX is the pulse). D1 sub growing, faint high
    string harmonics, the cold theme in the summit pauses; DP2 low strings Dm -> Bb -> Gm -> Eb (unclipping);
    from 'Morrison later wrote down' only the low sub pad (D + A); cut dead at the speck (no fade)."""
    L = s1 - s0
    sc = Score("MUS6", "summit", s0, L, 56, SEED + 6)
    k13 = sc.rel(at("k13", "s")) - 0.4
    wef0, wef1 = sc.rel(at("k08", "s")) - 0.3, sc.rel(at("k08", "e")) + 0.3
    sc.synth["sub"] = subpad(L, [(0.0, L + 2, 26, 0.9)], SEED + 61, fifth=0.5)
    top = sc.rel(at("t16", "s"))
    sc.chord("strings", top, k13 - top, [81, 86], 30)
    g = [sc.rel(gap_after(x)[0]) for x in ("t16", "t17", "t19", "t20")]
    notes = [(g[0] + 0.1, 0.5, 74), (g[0] + 0.4, 2.5, 79), (g[1] + 0.12, 4.5, 81), (g[2] + 0.1, 0.7, 79), (g[2] + 0.5, 5.0, 74),
             (g[3] + 0.15, 0.6, 74), (g[3] + 0.45, 0.6, 79), (g[3] + 0.8, 4.0, 81)]
    dp = sc.rel(at("k01", "s")) - 0.4
    plan = [(dp, "Dm(no3)"), (sc.rel(gap_after("k04")[0]) + 0.1, "Bbmaj7"), (sc.rel(gap_after("k06")[0]) + 0.1, "Gm/D"),
            (wef1, "Gm9"), (sc.rel(gap_after("k11")[0]) + 0.05, "Ebmaj7")]
    chords(sc, plan, k13, parts=("cello", "bass", "strings"), vel={"cello": 44, "bass": 42, "strings": 36})
    notes += [(sc.rel(gap_after("k01")[0]) + 0.1, 3.0, 81), (wef0 + 0.3, wef1 - wef0, 86)]
    sc.synth["glass"] = glass(L, [(t, d, p, 0.085) for t, d, p in notes], SEED + 62)
    sc.marks += [(round(t, 2), f"glass {p}") for t, d, p in notes] + [(round(k13, 2), "low sub pad only from here")]
    for part, base in (("cello", 72), ("bass", 70)):
        sc.ramp(part, [(0, 0), (dp, 0), (dp + 2.5, base), (wef0, base), (wef0 + 0.8, base - 18), (wef1, base - 18),
                       (wef1 + 1.5, base + 4), (k13 - 2.5, base + 8), (k13, 0)])
    sc.ramp("strings", [(top, 0), (top + 3.0, 56), (dp, 56), (dp + 2.5, 64), (k13 - 2.5, 72), (k13, 0)])
    sc.hard_end = True
    sc.sub_boost = (k13, L)          # the sub pad comes up a little where everything else has gone
    return sc


def mus7(s0, s1):
    """The same hour ([MUSIC IN: tension]): from the sting's hit, low tremolo D/A, a cello semitone figure D-Eb-D
    every ~2.4 s, Dm(no3) -> Eb/D -> Dm -> Gm/D; under 'He talks about weight' a heavy figure: low piano + bass
    octaves in each pause; fades as Anup Rai's scene begins."""
    L = s1 - s0
    sc = Score("MUS7", "tension", s0, L, 50, SEED + 7)
    plan = [(0.0, "Dm(no3)"), (sc.rel(at("h03", "s")) - 0.3, "Eb/D"), (sc.rel(at("h05", "s")) - 0.3, "Dm(no3)"),
            (sc.rel(at("h08", "s")) - 0.4, "Gm/D"), (sc.rel(at("h11", "s")) - 0.3, "Dm(no3)")]
    chords(sc, plan, L - 0.8, parts=("trem", "bass"), vel={"trem": 48, "bass": 44})
    t = 1.2
    w0 = sc.rel(at("h08", "s")) - 0.4
    while t < w0 - 1.0:
        sc.note("cello", t, 0.9, 50, 50)
        sc.note("cello", t + 0.9, 0.9, 51, 54)
        sc.note("cello", t + 1.8, 1.4, 50, 48)
        t += 4.8
    for lid in ("h08", "h09", "h10", "h11", "h12"):
        a, b = gap_after(lid)
        if b - a > 0.25:
            sc.chord("piano", sc.rel(a) + 0.06, 2.2, [26, 38], 46 if lid != "h12" else 54)
    sc.synth["sub"] = subpad(L, [(0.0, L, 26, 0.6)], SEED + 71)
    sc.pedal([0.1, w0], L - 0.5)
    for part, base in (("trem", 70), ("bass", 66), ("cello", 74)):
        sc.ramp(part, [(0, 40), (2.0, base), (w0, base), (w0 + 2, base - 10), (L - 3.0, base - 4), (L - 0.4, 0)])
    return sc


def mus8(s0, s1):
    """Anup Rai as he lived: the warm theme, complete, piano melody over cello and soft ensemble; thins to
    strings under the helicopters; gone before the crackle."""
    L = s1 - s0
    sc = Score("MUS8", "anup", s0, L, 60, SEED + 8)
    gs = [(sc.rel(a), sc.rel(b)) for a, b in (gap_after("a01"), gap_after("a02"), gap_after("a03"), gap_after("a04"))]
    plan = [(0.0, "F"), (gs[0][0] + 0.1, "C/E"), (gs[1][0] + 0.1, "Dm"), (gs[2][0] + 0.1, "Bbmaj7"), (gs[3][0] + 0.1, "F/A"),
            (sc.rel(at("a07", "s")) - 0.3, "Dm"), (sc.rel(at("a09", "s")) - 0.2, "Bbmaj7"), (sc.rel(at("a10", "s")) - 0.3, "Gm9")]
    chords(sc, plan, L - 0.2, parts=("ensemble", "bass"), vel={"ensemble": 40, "bass": 38})
    chords(sc, plan[:5], gs[3][1], parts=("cello",), vel={"cello": 42})
    phrases_in_gaps(sc, "piano", WARM, gs, 44, transpose=0, hold=2.6, label="warm theme (piano)")
    heli = sc.rel(at("a05", "s"))
    sc.pedal([0.1] + [p[0] for p in plan[1:5]], heli)
    for part, base in (("ensemble", 70), ("bass", 64), ("cello", 70)):
        sc.ramp(part, [(0, 0), (2.5, base), (heli, base), (heli + 2.0, base - 12), (L - 2.5, base - 14), (L - 0.05, 0)])
    return sc


def mus9(s0, s1):
    """After 'Anup Rai dies on the mountain': the warm theme turned to D minor (cello), soft strings; at the
    mid-roll hook a cold A and a Bb#11 left hanging."""
    L = s1 - s0
    sc = Score("MUS9", "anup2", s0, L, 56, SEED + 9)
    gs = [(sc.rel(a), sc.rel(b)) for a, b in (gap_after("a14"), gap_after("a16"), gap_after("a17"), gap_after("a19"))]
    hook = sc.rel(at("z01", "s")) - 0.4
    plan = [(0.0, "Dm"), (gs[0][0] + 0.1, "Bbmaj7"), (gs[1][0] + 0.1, "Gm9"), (gs[2][0] + 0.1, "Dm"), (gs[3][0] + 0.1, "F/A"),
            (hook, "Gm/D"), (sc.rel(gap_after("z01")[0]) + 0.1, "Bb#11")]
    chords(sc, plan, L - 0.3, parts=("strings", "bass"), vel={"strings": 40, "bass": 40})
    phrases_in_gaps(sc, "cello", SORROW, gs, 56, transpose=-12, hold=3.0, label="warm theme in sorrow (cello)")
    sc.synth["glass"] = glass(L, [(sc.rel(gap_after("z01")[0]) + 0.15, L, 81, 0.07)], SEED + 91)
    for part, base in (("strings", 66), ("bass", 62), ("cello", 88)):
        sc.ramp(part, [(0, 0), (3.0, base), (L - 2.0, base), (L - 0.3, 0)])
    return sc


def mus10(s0, s1):
    """Lens 2, light and curious in another colour: harp arpeggios at 72 bpm, clarinet fragments in the pauses,
    piano; darkens at 'one group is missing'; F/A at the end."""
    L = s1 - s0
    sc = Score("MUS10", "lens2", s0, L, 72, SEED + 10)
    beat = 60 / 72
    miss = sc.rel(at("n08", "s")) - 0.3
    end2 = sc.rel(at("n10", "s")) - 0.3
    seq = [("F", [53, 60, 65, 69, 72, 69, 65, 60]), ("C/E", [52, 60, 64, 67, 72, 67, 64, 60]),
           ("Dm", [50, 57, 62, 65, 69, 65, 62, 57]), ("Bbmaj7", [46, 53, 57, 62, 65, 62, 57, 53])]
    dark = [("Dm", [50, 57, 62, 65, 69, 65, 62, 57]), ("Bb#11", [46, 53, 57, 64, 69, 64, 57, 53])]
    t, k = 0.5, 0
    while t < L - 3.0:
        s = seq if (t < miss or t >= end2) else dark
        nm, arp = s[k % len(s)]
        for i, p in enumerate(arp):
            sc.note("harp", t + i * beat / 2, beat * 1.5, p, 44 if i == 0 else 36)
        sc.note("bass", t, 4 * beat, V[nm]["b"][0] + 12, 36)
        t += 4 * beat
        k += 1
    for lid, notes in (("n02", [(0.35, 74), (1.0, 72)]),  # v5.5: n01 cut
                       ("n03", [(0.35, 69), (0.35, 72), (1.2, 77)]),
                       ("n06", [(0.35, 76), (1.2, 72)]), ("n10", [(0.4, 69), (1.4, 65)])):
        phrase(sc, "clar", sc.rel(gap_after(lid)[0]) + 0.1, notes, 50, hold_last=1.6)
    sc.chord("strings", miss, end2 - miss, [62, 69], 36)
    for part, base in (("harp", 82), ("bass", 64), ("clar", 80)):
        sc.ramp(part, [(0, 0), (2.0, base), (miss, base), (miss + 1.5, base - 14), (end2, base - 14), (end2 + 1.5, base), (L - 2.5, base - 10), (L - 0.3, 0)])
    return sc


def mus11(s0, s1):
    """What changed ([MUSIC IN: sorrow]): cello on the cold theme in D minor; the warm theme (piano) for Lalita
    Rai and Yukta Gurung; one piano note after 'He was thirty-seven.'; the cold theme on glass for 2026."""
    L = s1 - s0
    sc = Score("MUS11", "sorrow", s0, L, 56, SEED + 11)
    # v5.4 (edit v3): w02, w05-w08 and w11 are gone; N3 (w08b) and N4 (w12) are new.
    lal = sc.rel(at("w03", "s")) - 0.4
    yuk = sc.rel(at("w08b", "s")) - 0.4
    y37 = sc.rel(gap_after("w10")[0])
    m26 = sc.rel(at("w12", "s")) - 0.4
    plan = [(0.0, "Dm"), (sc.rel(gap_after("w01")[0]) + 0.1, "Bbmaj7"), (lal, "F/A"), (sc.rel(gap_after("w04")[0]) + 0.1, "Bbmaj7"),
            (yuk, "F"), (sc.rel(at("w09", "s")) - 0.3, "Dm"), (y37 + 0.1, "Bbmaj7"),
            (m26, "Dm9"), (sc.rel(at("w13", "s")) - 0.3, "Gm9"), (sc.rel(at("w14", "s")) - 0.3, "Dm")]
    chords(sc, plan, L - 0.5, parts=("strings", "bass"), vel={"strings": 40, "bass": 40})
    g1 = sc.rel(gap_after("w01")[0])
    phrase(sc, "cello", g1 + 0.1, [(0.8, 62), (0.8, 67), (4.0, 69)], 56)            # the cold theme, low, in sorrow
    gs = [(sc.rel(a), sc.rel(b)) for a, b in (gap_after("w04"), gap_after("w08b"), gap_after("w09"))]
    phrases_in_gaps(sc, "piano", WARM, gs, 40, hold=2.6, label="warm theme (Lalita Rai, Yukta Gurung)")
    sc.note("piano", y37 + 0.15, 3.0, 62, 36)
    gl = [sc.rel(gap_after(x)[0]) for x in ("w12", "w13")]
    sc.synth["glass"] = glass(L, [(gl[0] + 0.1, 0.6, 74, 0.08), (gl[0] + 0.4, 3.0, 79, 0.08), (gl[1] + 0.1, 0.7, 81, 0.08),
                                  (gl[1] + 0.5, L - gl[1] - 1.0, 74, 0.08)], SEED + 111)
    sc.synth["sub"] = subpad(L, [(m26, L, 26, 0.6)], SEED + 112)
    sc.pedal([lal] + [p[0] for p in plan[3:7]], m26)
    for part, base in (("strings", 66), ("bass", 62), ("cello", 84)):
        sc.ramp(part, [(0, 0), (3.0, base), (L - 3.0, base - 4), (L - 0.3, 0)])
    return sc


def mus12(s0, s1):
    """Memorial: warm strings; a soft piano note after each name; the channel motif complete in D across the
    last pauses, resolving to D major in the pause before her voice; out before her WEF line."""
    L = s1 - s0
    sc = Score("MUS12", "memorial", s0, L, 60, SEED + 12)
    names = [sc.rel(gap_after(x)[0]) for x in ("o03", "o04", "o05")]
    fin = sc.rel(at("o08", "s")) - 0.05
    plan = [(0.0, "F"), (sc.rel(at("o02", "s")) - 0.3, "C/E"), (names[0] - 1.5, "Dm"), (names[2] + 0.05, "Bbmaj7"),
            (sc.rel(at("o06", "s")) - 0.1, "Gm9"), (sc.rel(at("o07", "s")) - 0.1, "Asus4"), (fin, "D")]
    chords(sc, plan, L - 0.1, parts=("ensemble", "cello", "bass"), vel={"ensemble": 44, "cello": 44, "bass": 40})
    for t, p in zip(names, (77, 74, 69)):
        sc.note("piano", t + 0.12, 2.0, p, 36)
    # the way down, complete: D5 (pickup) A5 in the gap after the names, G5 under 'Alongside them', E5 under
    # 'the climbers who dug', D5 + D major from 'and the pilots' through the pause before her voice
    on = [names[2] + 0.5, names[2] + 0.85, sc.rel(at("o06", "s")) + 0.05, sc.rel(at("o07", "s")) + 0.05, fin]
    for (o, ln, iv), t, v in zip(WAYDOWN, on, (34, 42, 36, 36, 40)):
        sc.note("piano", t, 2.4 if iv else L - t - 0.2, 62 + iv + 12, v)
        sc.marks.append((round(t, 2), f"channel motif note {62 + iv + 12}"))
    sc.chord("piano", fin, L - fin - 0.1, [38, 45, 54, 57], 32, roll=0.04)
    sc.pedal([0.1, names[0] - 1.5, names[2] + 0.05, fin], L - 0.1)
    for part, base in (("ensemble", 72), ("cello", 70), ("bass", 64)):
        sc.ramp(part, [(0, 0), (3.0, base), (names[2], base + 6), (fin - 0.5, base + 2), (fin + 0.3, base + 10), (L - 1.3, base - 10), (L - 0.05, 0)])
    return sc


MAKERS = {"MUS1": mus1, "MUS2": mus2, "MUS3": mus3, "MUS4": mus4, "MUS5": mus5, "MUS6": mus6, "MUS7": mus7, "MUS8": mus8,
          "MUS9": mus9, "MUS10": mus10, "MUS11": mus11, "MUS12": mus12}
MIXES = {   # part gains (dB, after each part is normalised), hall RT60, fades, cue loudness
    "MUS1": dict(gain=dict(sub=-3, glass=-6, strings=-3, cello=-4, bass=-6), rt60=3.0, fin=2.5, fout=0.03, lufs=-24.0),
    "MUS2": dict(gain=dict(strings=-2, cello=-4, bass=-7, piano=-4, glass=-6, sub=-8), rt60=2.8, fin=2.5, fout=2.5, lufs=-24.0),
    "MUS3": dict(gain=dict(cello=-1, ensemble=-4, bass=-8), rt60=2.6, fin=1.5, fout=1.6, lufs=-23.0),
    "MUS4": dict(gain=dict(strings=-3, cello=-3, bass=-6, pizz=-5, glass=-7, trem=-6, sub=-7), rt60=2.2, fin=2.0, fout=1.8, lufs=-24.0),
    "MUS5": dict(gain=dict(pizz=-2, vibes=-5, piano=-3, strings=-6, sub=-8, glass=-8), rt60=2.0, fin=1.5, fout=0.8, lufs=-24.5),
    "MUS6": dict(gain=dict(sub=-2, glass=-6, strings=-7, cello=-4, bass=-6), rt60=3.2, fin=3.0, fout=0.0, lufs=-24.0),
    "MUS7": dict(gain=dict(trem=-2, bass=-5, cello=-3, piano=-5, sub=-6), rt60=2.6, fin=0.05, fout=2.5, lufs=-24.0),
    "MUS8": dict(gain=dict(piano=-1, cello=-4, ensemble=-4, bass=-8), rt60=2.6, fin=2.0, fout=1.5, lufs=-23.5),
    "MUS9": dict(gain=dict(cello=-1, strings=-4, bass=-7, glass=-7), rt60=3.0, fin=2.0, fout=1.6, lufs=-24.0),
    "MUS10": dict(gain=dict(harp=-2, clar=-3, bass=-7, strings=-6), rt60=2.2, fin=1.5, fout=2.5, lufs=-24.5),
    "MUS11": dict(gain=dict(cello=-2, piano=-2, strings=-4, bass=-7, glass=-6, sub=-8), rt60=3.0, fin=2.0, fout=2.6, lufs=-23.5),
    "MUS12": dict(gain=dict(ensemble=-2, cello=-4, bass=-7, piano=-1), rt60=3.2, fin=2.0, fout=1.4, lufs=-23.0),
}
SEND = dict(piano=0.42, strings=0.33, cello=0.26, bass=0.10, pizz=0.25, ensemble=0.33, trem=0.25, harp=0.35, vibes=0.35,
            clar=0.3, violin=0.3, glass=0.5, sub=0.0)


def build(sc):
    meter = pyln.Meter(SR)
    n = int(round(sc.length * SR))
    cfg = MIXES[sc.name]
    parts = [p for p in cs1.PARTS if sc.notes[p]]
    cs1.write_midi(sc, parts, cs1.MIDI_DIR / f"{sc.name}.mid")
    layers = {p: cs1.render_part(sc, p) for p in parts}
    layers.update({k: v[:n] for k, v in sc.synth.items()})
    dry, wet_in = np.zeros((n, 2)), np.zeros((n, 2))
    stats = {}
    for p, x in layers.items():
        x = np.concatenate([x, np.zeros((max(0, n - len(x)), 2))])[:n]
        if p == "sub" and getattr(sc, "sub_boost", None):
            a, b = sc.sub_boost
            gcurve = np.ones(n)
            i0 = int(a * SR)
            gcurve[i0:] = 10 ** (np.clip((np.arange(n - i0) / SR) / 3.0, 0, 1) * 4 / 20)
            x = x * gcurve[:, None]
        L = meter.integrated_loudness(x)
        g = 10 ** ((-23.0 + cfg["gain"].get(p, -6.0) - L) / 20) if np.isfinite(L) else 0.0
        stats[p] = dict(notes=len(sc.notes.get(p, [])), raw_lufs=round(float(L), 1), gain_db=cfg["gain"].get(p, -6.0))
        dry += x * g
        wet_in += x * g * SEND.get(p, 0.2)
    ir = cs1.hall_ir(cfg["rt60"], SEED + zlib.crc32(sc.name.encode()) % 1000)
    wet = np.stack([signal.fftconvolve(wet_in[:, c], ir[:, c])[:n] for c in range(2)], 1)
    x = dry + wet * 0.55
    x = signal.sosfilt(signal.butter(2, 28, "highpass", fs=SR, output="sos"), x, axis=0)
    for f0, gdb, q in ((2500, -5.5, 0.7), (1500, -3.0, 0.8), (250, -1.5, 1.0)):   # voice pocket (v3: deeper in 1-4 kHz)
        b, a = cs1.peaking(f0, gdb, q)
        x = signal.lfilter(b, a, x, axis=0)
    x, gr = cs1.compress(x, 2.0)
    for a, b in getattr(sc, "cut", []):                 # hard silence windows (MUS4's BEAT): after the hall, so nothing rings
        i0, i1 = int(a * SR), int(b * SR)
        r = int(0.012 * SR)
        x[i0:i1] = 0
        x[i0 - r:i0] *= np.linspace(1, 0, r)[:, None]
        x[i1:i1 + r] *= np.linspace(0, 1, r)[:, None]
    end = getattr(sc, "end_at", None)
    if end:                                             # MUS1: cut at the sting
        i = int(end * SR)
        x[i:] = 0
        x[i - int(0.03 * SR):i] *= np.linspace(1, 0, int(0.03 * SR))[:, None]
    fout = 0.012 if getattr(sc, "hard_end", False) else cfg["fout"]
    x *= cs1.fade(n, cfg["fin"], fout)[:, None]
    L = meter.integrated_loudness(x)
    x *= 10 ** ((cfg["lufs"] - L) / 20)
    tp = cs1.true_peak(x)
    if tp > -3.0:
        x *= 10 ** ((-3.0 - tp) / 20)
    L2, tp2 = meter.integrated_loudness(x), cs1.true_peak(x)
    BULK.mkdir(parents=True, exist_ok=True)
    wav = BULK / f"{sc.name}_{sc.slug}.wav"
    sf.write(wav, x.astype(np.float32), SR, subtype="PCM_24")
    subprocess.run([FF, "-hide_banner", "-loglevel", "error", "-nostdin", "-y", "-i", str(wav), "-c:a", "libmp3lame",
                    "-b:a", "192k", str(wav.with_suffix(".mp3"))], check=True)
    return dict(file=str(wav), slot_start_s=round(sc.t0, 3), seconds=round(n / SR, 3), samples=n, lufs_i=round(float(L2), 2),
                true_peak_dbtp=round(float(tp2), 2), compressor_max_gr_db=round(gr, 1),
                octave_band_energy_pct=cs1.octave_bands(x), parts=stats, marks=sorted(sc.marks))


def main(argv):
    if not cs1.SF2.exists():
        sys.exit(f"missing SoundFont {cs1.SF2}")
    cs1.MIDI_DIR.mkdir(exist_ok=True)
    cs1.TMP.mkdir(parents=True, exist_ok=True)
    slots = load_slots()
    todo = [a for a in argv if a in MAKERS] or list(MAKERS)
    rp = HERE / "score_report.json"
    report = json.loads(rp.read_text()) if rp.exists() else {}
    report["_about"] = dict(narration=str(TL.wav), soundfont=f"{cs1.SF2.name} v0.2 (MIT; Grand Piano samples public domain)",
                            seed=SEED, key="D minor / F major", themes="cold D G A_ G D_; warm F major hymn line; channel motif D A G E D")
    for k in todo:
        s0, s1, stem = slots[k]
        sc = MAKERS[k](s0, s1)
        assert f"{sc.name}_{sc.slug}" == stem, (sc.name, sc.slug, stem)
        r = build(sc)
        report[k] = r
        print(f"{k}: {r['seconds']} s, {r['lufs_i']} LUFS, {r['true_peak_dbtp']} dBTP, parts {list(r['parts'])}")
    rp.write_text(json.dumps(report, indent=1))
    shutil.rmtree(cs1.TMP, ignore_errors=True)


if __name__ == "__main__":
    main(sys.argv[1:])
