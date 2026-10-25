"""Cut the chosen YouTube Audio Library tracks (sound/candidates/) into slot-ready cues for v5.
Re-cuts are phrase-aware (joins only on the beat grid, at the best harmonic match, with short
equal-power cross-fades) and keep each track's own ending. Nobody listened; the choices are by
measurement (see candidates_report.json and README "Library candidates").

    /data/gpfs/projects/punim0406/anaconda3/envs/node22/bin/python prepare_library.py
    -> music/library/<SLOT>_<slug>.wav (48 kHz stereo 24-bit, -23 LUFS-I, exactly the slot length,
       leading silence where the music starts after the slot edge) + .mp3 + library_report.json

Slots (start/end anchors) are read from music_slots_v5.json (and music_slots_final.json for the FINAL
climb cue), the files mix.py uses, so the cuts and the mix agree. Recipes:
  CLIMB    The Road To Mordor (E minor/Phrygian, 152.0 bpm). Time-stretched to 150 bpm with
           Rubber Band (R3 engine, pitch kept), so its beat falls on every tick of the 75 bpm
           queue clock (K03). Intro + build kept, the middle plateau cut out on the beat grid,
           and its own final hit lands in the pause after "The rule worked, for the people who
           obeyed it." The 75 bpm clock then has the summit decision to itself.
  STORM    Viral Dirge (G minor bass dirge, 89 % of its energy below 150 Hz, out of the voice band).
           The bass entry lands where the reverse swell R03 ends, on "Then the storm arrived in
           full". It runs four 8-second bass cycles, then dies away over the last cycle into
           Lopsang's words (where the B-flat-minor pad D06 takes over).
  LOPSANG  Love's Aftermath (D minor, no highs, very slow). Its opening and its own final phrase
           and ending are joined at the best harmonic match. It sits on the D-minor pad D10 under
           "And Lopsang Jangbu? ... He left a two-month-old child."
"""
import json
import subprocess
import sys
from pathlib import Path

import librosa
import numpy as np
import pyloudnorm as pyln
import soundfile as sf
from scipy import signal

HERE = Path(__file__).resolve().parent
SOUND = HERE.parent
sys.path.insert(0, str(SOUND))
import cues as cuemod  # noqa: E402
import timings  # noqa: E402

SR = 48000
CAND = SOUND / "candidates"
OUT = HERE / "library"
TMP = HERE / "_lib_tmp"
RB = "/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin/rubberband"
FF = "/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/lib/python3.9/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2"
CFG = json.loads((HERE / "music_slots_v5.json").read_text())  # v5 slot spans (the cuts are made against these)
W, ROWS, VER = timings.load()
TL = timings.Timeline(ROWS, timings.wav_seconds(W))
CUES = {r["cue_id"]: r for r in __import__("csv").DictReader(open(SOUND / "cue_sheet.csv"))}


def A(spec):
    t = cuemod.A(*spec).resolve(TL)[0]
    if t is None:
        raise KeyError(spec)
    return t


def span(slot):
    s = CFG["slots"][slot]
    return A(s["start"]), A(s["end"])


def load(name):
    x, sr = sf.read(CAND / name, dtype="float64", always_2d=True)
    if sr != SR:
        x = signal.resample_poly(x, SR // np.gcd(SR, sr), sr // np.gcd(SR, sr), axis=0)
    return x


_CH = {}


def chroma(x, t0, t1):
    """Mean CQT chroma of x over [t0, t1] (whole-track chroma computed once per array)."""
    key = id(x)
    if key not in _CH:
        y = librosa.resample(x.mean(1), orig_sr=SR, target_sr=22050)
        _CH[key] = librosa.feature.chroma_cqt(y=y, sr=22050, hop_length=1024)
    C = _CH[key]
    fps = 22050 / 1024
    c = C[:, max(0, int(t0 * fps)):max(int(t0 * fps) + 1, int(t1 * fps))].mean(1)
    return c / (np.linalg.norm(c) + 1e-9)


def rms_db(x, t0, t1):
    seg = x[max(0, int(t0 * SR)):int(t1 * SR)]
    return 10 * np.log10(np.mean(seg ** 2) + 1e-12)


def join(a, b, xf):
    """Equal-power cross-fade of a's tail into b's head over xf seconds."""
    n = int(xf * SR)
    t = np.linspace(0, np.pi / 2, n)[:, None]
    return np.concatenate([a[:-n], a[-n:] * np.cos(t) + b[:n] * np.sin(t), b[n:]])


def onsets(x, t0, t1, lo=None, hi=None):
    y = librosa.resample(x[int(t0 * SR):int(t1 * SR)].mean(1), orig_sr=SR, target_sr=22050)
    S = np.abs(librosa.stft(y, n_fft=2048, hop_length=256))
    if lo or hi:
        f = librosa.fft_frequencies(sr=22050, n_fft=2048)
        S = S[(f >= (lo or 0)) & (f < (hi or 1e9))]
    env = librosa.onset.onset_strength(S=librosa.amplitude_to_db(S), sr=22050, hop_length=256)
    t = librosa.frames_to_time(np.arange(len(env)), sr=22050, hop_length=256) + t0
    return t, env


def peaking(f0, gain_db, q):
    A_ = 10 ** (gain_db / 40)
    w0 = 2 * np.pi * f0 / SR
    al = np.sin(w0) / (2 * q)
    b = np.array([1 + al * A_, -2 * np.cos(w0), 1 - al * A_])
    a = np.array([1 + al / A_, -2 * np.cos(w0), 1 - al / A_])
    return b / a[0], a / a[0]


def master(x, n, fin=0.0, fout=0.0, lead=0):
    """Same voice-pocket treatment as the score: HPF 30 Hz, -3 dB at 2.5 kHz, -1.5 dB at 250 Hz;
    exact slot length (lead = leading silence in samples), fades, -23 LUFS-I, <= -3 dBTP."""
    x = signal.sosfilt(signal.butter(2, 30, "highpass", fs=SR, output="sos"), x, axis=0)
    for f0, g, q in ((2500, -3.0, 0.8), (250, -1.5, 1.0)):
        b, a = peaking(f0, g, q)
        x = signal.lfilter(b, a, x, axis=0)
    x = np.concatenate([np.zeros((lead, 2)), x])[:n]
    x = np.concatenate([x, np.zeros((n - len(x), 2))])
    g = np.ones(n)
    if fin:
        k = int(fin * SR)
        g[lead:lead + k] = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, k))
    if fout:
        k = int(fout * SR)
        g[-k:] *= 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, k))
    x *= g[:, None]
    L = pyln.Meter(SR).integrated_loudness(x)
    x *= 10 ** ((-23.0 - L) / 20)
    tp = 20 * np.log10(np.max(np.abs(signal.resample_poly(x, 4, 1, axis=0))) + 1e-12)
    if tp > -3.0:
        x *= 10 ** ((-3.0 - tp) / 20)
    return x


def write(slot, slug, x, info):
    OUT.mkdir(exist_ok=True)
    p = OUT / f"{slot}_{slug}.wav"
    sf.write(p, x.astype(np.float32), SR, subtype="PCM_24")
    subprocess.run([FF, "-hide_banner", "-loglevel", "error", "-nostdin", "-y", "-i", str(p), "-c:a", "libmp3lame", "-b:a", "256k",
                    str(p.with_suffix(".mp3"))], check=True)
    info.update(file=str(p.relative_to(SOUND)), seconds=round(len(x) / SR, 3),
                lufs_i=round(float(pyln.Meter(SR).integrated_loudness(x)), 2))
    return info


# ----------------------------------------------------------------------------- recipes
def climb():
    s0, s1 = span("MUS_CLIMB")
    src = CAND / "The Road To Mordor - Ezra Lipp.mp3"
    TMP.mkdir(exist_ok=True)
    wav_in, wav_st = TMP / "mordor.wav", TMP / "mordor_150.wav"
    sf.write(wav_in, load(src.name) * 0.5, SR, subtype="FLOAT")   # -6 dB headroom: the stretch can overshoot
    # measured beat: 0.39469 s (152.02 bpm), fitted over 306 beats; stretch to exactly 0.4 s (150 bpm)
    y, sr = librosa.load(src, sr=22050)
    oenv = librosa.onset.onset_strength(y=y, sr=sr, hop_length=256)
    _, b = librosa.beat.beat_track(onset_envelope=oenv, sr=sr, hop_length=256, start_bpm=152)
    bt = librosa.frames_to_time(b, sr=sr, hop_length=256)
    per, g0 = np.polyfit(np.arange(len(bt)), bt, 1)
    ratio = 0.4 / per
    subprocess.run([RB, "-3", "-q", "-t", f"{ratio:.6f}", str(wav_in), str(wav_st)], check=True)
    x, _ = sf.read(wav_st, dtype="float64", always_2d=True)
    g0 *= ratio                                   # stretched grid: beat i at g0 + 0.4 i
    # the track's own final hit: strongest onset after its last drop (orig ~121-126 s)
    t, env = onsets(x, 120 * ratio, 127.5 * ratio)
    h = t[np.argmax(env)]
    jh = int(round((h - g0) / 0.4))
    h_grid = g0 + 0.4 * jh
    # lock to the queue clock: a beat must fall on every K03 tick (75 bpm = every 2nd beat at 150)
    k03 = float(CUES["K03"]["start_s"])
    want_hit = (A(["The rule worked, for the people who obeyed it", "e", 0.0]) + A(["At one-seventeen", "s", 0.0])) / 2
    best = None
    for kk in range(0, 4):                        # T0 = time of file 0, within ~1.6 s of the slot start
        T0 = k03 - g0 - 0.8 * np.ceil((k03 - g0 - s0) / 0.8) + 0.8 * kk
        if T0 < s0:
            continue
        for D in range(4, 400, 4):                # beats removed, whole bars of the beat-tracker grid
            land = T0 + h_grid - 0.4 * D
            if abs(land - want_hit) > 0.45:
                continue
            for jx in range(int((30 * ratio - g0) / 0.4), int((80 * ratio - g0) / 0.4)):
                jy = jx + D
                tx, ty = g0 + 0.4 * jx, g0 + 0.4 * jy
                if ty > h_grid - 6:
                    continue
                sim = float(chroma(x, tx - 3.2, tx) @ chroma(x, ty, ty + 3.2))
                lev = abs(rms_db(x, tx - 1.6, tx) - rms_db(x, ty, ty + 1.6))
                score = sim - 0.03 * lev - 0.05 * abs(land - want_hit)
                if best is None or score > best[0]:
                    best = (score, T0, D, jx, jy, tx, ty, land, sim, lev)
    score, T0, D, jx, jy, tx, ty, land, sim, lev = best
    xf = 0.12
    a = x[: int((tx + xf / 2) * SR)]
    bseg = x[int((ty - xf / 2) * SR):]
    y_ = join(a, bseg, xf)
    lead = int(round((T0 - s0) * SR))
    n = int(round((s1 - s0) * SR))
    out = master(y_, n, fin=0.0, fout=1.2, lead=lead)
    return "MUS_CLIMB", "road_to_mordor", out, dict(
        source=src.name, tempo_src_bpm=round(60 / per, 2), stretch_ratio=round(ratio, 5), engine="Rubber Band R3, pitch preserved",
        file_starts_at_s=round(T0, 3), cut_track_s=[round(tx / ratio, 2), round(ty / ratio, 2)], beats_removed=D,
        join_chroma_similarity=round(sim, 3), join_level_step_db=round(lev, 1), own_final_hit_at_s=round(land, 2),
        tick_lock=f"beats on K03 ticks (K03 starts {k03:.3f}); every 2nd beat = one 75 bpm tick")


def storm():
    s0, s1 = span("MUS_STORM")
    src = "Viral Dirge - Ryan Stasik.mp3"
    x = load(src)
    t, env = onsets(x, 12.0, 18.0, hi=200)
    e = t[np.argmax(env)]                        # the bass entry
    land = float(CUES["R03"]["end_s"])            # the reverse swell's end = "Then the storm arrived in full"
    T0 = land - e                                 # time of file 0
    # bass cycle (C-Bb-G, 4 bars at 117.5 bpm) from the beat grid
    y, sr = librosa.load(CAND / src, sr=22050, offset=e, duration=60)
    oenv = librosa.onset.onset_strength(y=y, sr=sr, hop_length=256)
    _, b = librosa.beat.beat_track(onset_envelope=oenv, sr=sr, hop_length=256)
    per = float(np.median(np.diff(librosa.frames_to_time(b, sr=sr, hop_length=256))))
    cycle = 16 * per
    k = int((s1 - land - 6.0) / cycle)            # whole cycles at full level (at least 6 s left to die away)
    fade_start = land + k * cycle                  # from a cycle boundary, the rest dies away
    pre = 0.9                                     # a breath of the intro before the entry
    start_in_file = e - pre
    lead = int(round((land - pre - s0) * SR))
    seg = x[int(start_in_file * SR):]
    n = int(round((s1 - s0) * SR))
    out = master(seg, n, fin=0.6, fout=s1 - fade_start, lead=lead)
    return "MUS_STORM", "viral_dirge", out, dict(
        source=src, bass_entry_in_track_s=round(e, 2), bass_entry_lands_at_s=round(land, 3), beat_s=round(per, 4),
        bass_cycle_s=round(cycle, 2), cycles_full=k, dies_away_from_s=round(fade_start, 2))


def lopsang():
    s0, s1 = span("MUS_LOPSANG")
    src = "Love's Aftermath - Asher Fulero.mp3"
    x = load(src)
    dur = len(x) / SR
    # end of the track's own ending: where it falls 40 dB under its body
    L = np.array([rms_db(x, t, t + 1) for t in range(0, int(dur) - 1)])
    end_t = float(np.flatnonzero(L > np.median(L) - 40)[-1] + 1)
    n = int(round((s1 - s0) * SR))
    child = A(["He left a two-month-old child", "e", 0.0]) - s0
    best = None
    xf = 1.6
    for y0 in np.arange(96.0, 116.0, 0.25):           # start of the final phrase taken from the track
        tail_len = end_t - y0
        x_len = (n / SR) - tail_len + xf               # opening length so the ending finishes at the slot end
        if not 4.0 <= x_len <= 16.0:
            continue
        # land a clear onset of the final phrase after "child": prefer one within 0.2-1.5 s after the word
        t, env = onsets(x, y0, min(end_t, y0 + 25))
        pk = t[signal.find_peaks(env, height=np.percentile(env, 92))[0]]
        rel = (pk - y0) + x_len - xf                   # slot time of those onsets
        after = rel[(rel > child + 0.2) & (rel < child + 1.5)]
        sim = float(chroma(x, x_len - 3, x_len) @ chroma(x, y0, y0 + 3))
        lev = abs(rms_db(x, x_len - 1.5, x_len) - rms_db(x, y0, y0 + 1.5))
        score = sim - 0.03 * lev + (0.05 if len(after) else 0.0)
        if best is None or score > best[0]:
            best = (score, y0, x_len, sim, lev, len(after) > 0)
    _, y0, x_len, sim, lev, hit = best
    a = x[: int(x_len * SR)]
    bseg = x[int(y0 * SR): int(end_t * SR)]
    y_ = join(a, bseg, xf)
    out = master(y_, n, fin=1.5, fout=1.0, lead=0)
    return "MUS_LOPSANG", "loves_aftermath", out, dict(
        source=src, opening_s=[0.0, round(x_len, 2)], final_phrase_s=[round(y0, 2), round(end_t, 2)], crossfade_s=xf,
        join_chroma_similarity=round(sim, 3), join_level_step_db=round(lev, 1), onset_after_child=bool(hit))


def climb_final(v5_info):
    """FINAL: the same tick-locked Mordor cue as v5, but entering on "Whatever the reason, the ropes
    weren't ready." (so the "Not all of them would come back down" hook lands bare). It is sliced from
    the v5 file at the same level per moment (the mix gain is 2 dB lower, in music_slots_final.json),
    with a 1.5 s fade-in that completes exactly on a 75 bpm tick-grid beat (the K03 grid)."""
    cfg = json.loads((HERE / "music_slots_final.json").read_text())["slots"]["MUS_CLIMB"]
    s0_v5 = span("MUS_CLIMB")[0]
    s0, s1 = A(cfg["start"]), A(cfg["end"])
    x, _ = sf.read(SOUND / v5_info["file"], dtype="float64", always_2d=True)
    k03 = float(CUES["K03"]["start_s"])
    beat = k03 - 0.8 * np.floor((k03 - (s0 + 1.45)) / 0.8)   # first tick-grid beat >= anchor + 1.45 s
    while beat - 0.8 >= s0 + 1.45:
        beat -= 0.8
    out = x[int(round((s0 - s0_v5) * SR)): int(round((s0 - s0_v5) * SR)) + int(round((s1 - s0) * SR))].copy()
    k = int(round((beat - s0) * SR))
    out[:k] *= (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, k)))[:, None]
    return "MUS_CLIMB", "final_road_to_mordor", out, dict(
        source=v5_info["source"], derived_from=v5_info["file"], slot_start_s=round(s0, 3), fade_in_ends_on_tick_beat_s=round(beat, 3),
        own_final_hit_at_s=v5_info["own_final_hit_at_s"], note="level per moment identical to v5; mix gain -2 dB vs v5")


def main():
    rep = {}
    for fn in (climb, storm, lopsang):
        slot, slug, x, info = fn()
        rep[slot] = write(slot, slug, x, info)
        print(slot, json.dumps(rep[slot]))
    if (HERE / "music_slots_final.json").exists():
        slot, slug, x, info = climb_final(dict(rep["MUS_CLIMB"]))
        sl = slot + "_final"
        p = OUT / f"{slot}_{slug}.wav"
        sf.write(p, x.astype(np.float32), SR, subtype="PCM_24")
        subprocess.run([FF, "-hide_banner", "-loglevel", "error", "-nostdin", "-y", "-i", str(p), "-c:a", "libmp3lame", "-b:a", "256k",
                        str(p.with_suffix(".mp3"))], check=True)
        info.update(file=str(p.relative_to(SOUND)), seconds=round(len(x) / SR, 3))
        rep[sl] = info
        print(sl, json.dumps(info))
    (HERE / "library_report.json").write_text(json.dumps(rep, indent=1))
    for p in TMP.glob("*"):
        p.unlink()
    TMP.rmdir() if TMP.exists() else None


if __name__ == "__main__":
    main()
