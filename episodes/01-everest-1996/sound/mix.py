"""Auto-mix for episode 01: cue sheet -> stems + full mix with the narration, mastered for YouTube.

    PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python
    $PY mix.py                 # rebuild cue_sheet.csv from cues.py, render everything (v2 narration if present)
    $PY mix.py --keep-cues     # use cue_sheet.csv as it is (hand edits survive)
    $PY mix.py --v1 --dev      # v1 narration, listening mp3 + measurements only (no wav / stems;
                               # its cue sheet goes to mix/cue_sheet_dev.csv)
    $PY mix.py --keep-cues --tag v4_score --music --preview score
    $PY mix.py --narr v3 --cues mix/cue_sheet_v6.csv --tag v6 --music --preview final
                               # v6: narration v3, cue sheet rebuilt into its own file (cue_sheet.csv untouched),
                               # 21 s tail (cues.TAIL); --tail 8 reproduces the tail of the mixes up to FINAL
                               # v4: the music slots filled from music/music_slots.json (the original
                               # score by default); without --music the mix is v3 exactly

Outputs (mix/):
    ep01_mix_<tag>.wav (48 kHz 16-bit stereo, dithered) + .mp3 (256 kbps)
    ep01_preview90_<tag>.mp3   cold open + the storm turn, 90 s
    stems/ep01_<stem>_<tag>.flac   dialog, ambience, drones, sfx, foley, and music (--music) or
                                   music_placeholder (silent; slots in markers)
    ep01_preview120_<tag>.mp3  (--preview score) ~2 min: setup (MUS1), Jan Arnold -> MUS3, names -> end (MUS4)
    markers_<tag>.csv          music slots and key moments with timecodes (30 fps)
    measure_<tag>.json         loudness / true peak / ducking / silence-window report

Signal flow: narration -> HPF 60 Hz -> -16 LUFS. Every cue: file (looped if needed) x fades x
(gain + ramp) x ducking. Ducking = sidechain from the narration: 10 ms RMS frames above -45 dBFS
(+150 ms hold, 120 ms look-ahead) -> 0..1 curve smoothed with 300 ms attack / 1 s release; each
cue drops by its duck_db times that curve. Sum -> one gain to -14 LUFS integrated -> look-ahead
peak limiter (ceiling adjusted until true peak <= -1 dBTP, 4x oversampled check). Stems carry the
same master gain (not the limiter), so stems summed at 0 dB = the mix before limiting.
"""
import csv
import json
import zlib
import subprocess
import sys
from pathlib import Path

import numpy as np
import pyloudnorm as pyln
import soundfile as sf
from scipy import signal
from scipy.ndimage import maximum_filter1d, minimum_filter1d

import cues as cuemod
import timings

SR = 48000
HERE = Path(__file__).resolve().parent
OUT = HERE / "mix"
FF = "/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/lib/python3.9/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2"
DIALOG_LUFS = -16.0
TARGET_LUFS = -14.0
TARGET_TP = -1.0
FR = 100  # duck-curve frames per second
STEMS = {"foley": "foley", "ambience": "ambience", "drone": "drones", "sfx": "sfx", "impact": "sfx", "radio": "sfx", "music": "music_placeholder"}


# ----------------------------------------------------------------------------- io
_cache = {}


def load(path, fx=""):
    if (path, fx) in _cache:
        return _cache[(path, fx)]
    x, sr = sf.read(HERE / path, dtype="float32", always_2d=True)
    if x.shape[1] == 1:
        x = np.repeat(x, 2, 1)
    x = x[:, :2]
    if sr != SR:
        g = np.gcd(SR, sr)
        x = signal.resample_poly(x, SR // g, sr // g, axis=0).astype(np.float32)
    if fx:
        x = foley_chain(x, fx)
    elif "sfx/rec/" in path:  # downloaded recordings: level-match to the library (-23 LUFS), cap peaks
        L = pyln.Meter(SR).integrated_loudness(x.astype(np.float64))
        if np.isfinite(L):
            x = x * np.float32(10 ** ((-23.0 - L) / 20))
        pk = np.max(np.abs(x))
        if pk > 0.89:
            x *= np.float32(0.89 / pk)
        x = signal.sosfilt(signal.butter(2, 40, "highpass", fs=SR, output="sos"), x, axis=0).astype(np.float32)
    _cache[(path, fx)] = x
    return x


# ----------------------------------------------------------------------------- foley (v3)
FOLEY_FX = {  # hpf Hz, peaking EQ [(Hz, dB, Q)], transient snap, compression ratio, carve bands
    "breath": dict(hpf=110, eq=[(1400, 3.0, 0.9), (220, -2.0, 1.0)], snap=0.0, ratio=2.5, bands=[(300, 3000)]),
    "steps": dict(hpf=70, eq=[(3500, 4.0, 0.8), (180, 2.0, 1.0)], snap=0.8, ratio=3.0, bands=[(2000, 6000)], thump=True),
    "metal": dict(hpf=280, eq=[(5000, 4.0, 0.8)], snap=0.6, ratio=2.0, bands=[(3000, 8000)]),
    "fabric": dict(hpf=90, eq=[(2500, 3.0, 0.8)], snap=0.5, ratio=2.5, bands=[(1500, 5000)]),
    "ice": dict(hpf=60, eq=[(3000, 3.0, 0.8)], snap=0.6, ratio=2.0, bands=[(1500, 6000)]),
    "heli": dict(hpf=30, eq=[(80, 3.0, 0.9), (1800, 2.0, 0.9)], snap=0.3, ratio=2.0, bands=[(40, 120), (1000, 3000)]),
    "paper": dict(hpf=200, eq=[(4000, 2.0, 0.8)], snap=0.3, ratio=2.0, bands=[(2000, 7000)]),
}
FOLEY_ACTIVE_LUFS = -18.0   # recordings normalised on their ACTIVE loudness (90th pct momentary), beds sit at -23
CARVE_BAND_DB, CARVE_BROAD_DB = 6.0, 2.5
GUARD_DB = 9.0              # foley stays >= this far under the voice while words are spoken
FOLEY_BUS_CEIL_DB = -8.0    # foley bus peak limiter (pre-master): snap without eating the master's headroom
GUARD_EVENTS = []

# music (v4): slots filled from music/music_slots.json
MUSIC_CFG = HERE / "music" / "music_slots.json"
MUSIC_GUARD_EVENTS = []
MUSIC_SLOT_SPANS = []


def peaking(f0, gain_db, q):
    A_ = 10 ** (gain_db / 40)
    w0 = 2 * np.pi * f0 / SR
    al = np.sin(w0) / (2 * q)
    b = np.array([1 + al * A_, -2 * np.cos(w0), 1 - al * A_])
    a = np.array([1 + al / A_, -2 * np.cos(w0), 1 - al / A_])
    return b / a[0], a / a[0]


def onepole(x, ms):
    a = np.exp(-1 / (SR * ms / 1000))
    return signal.lfilter([1 - a], [1, -a], x, axis=0)


def foley_chain(x, fx):
    """Close-mic foley treatment: HPF -> presence EQ -> downward expander (cleans the quiet
    previews' noise floor) -> transient snap -> compression -> active-loudness normalise."""
    p = FOLEY_FX[fx]
    x = signal.sosfilt(signal.butter(2, p["hpf"], "highpass", fs=SR, output="sos"), x.astype(np.float64), axis=0)
    for f0, g, q in p["eq"]:
        b, a = peaking(f0, g, q)
        x = signal.lfilter(b, a, x, axis=0)
    mono = x.mean(1)
    blk = 480  # 10 ms
    nb = len(mono) // blk
    lvl = 10 * np.log10((mono[: nb * blk].reshape(nb, blk) ** 2).mean(1) + 1e-14)
    act = lvl[lvl > -70]
    p90 = np.percentile(act, 90) if len(act) else -30
    gexp = -np.clip((p90 - 30) - lvl, 0, 12)                       # expander: up to -12 dB below p90-30
    gexp = signal.lfilter([0.15], [1, -0.85], gexp)
    x = x * (10 ** (np.interp(np.arange(len(mono)) / blk, np.arange(nb) + 0.5, gexp) / 20))[:, None]
    if p["snap"] > 0:
        a_ = np.abs(x.mean(1))
        fast, slow = onepole(a_, 2.0), onepole(a_, 40.0)
        g = np.clip(fast / (slow + 1e-6), 1.0, 2.2) ** p["snap"]
        x = x * g[:, None]
    g2, _ = compressor_gain(x.mean(1).astype(np.float32), p90 - 4.0, p["ratio"], 5, 120, 10)
    x = x * g2[:, None]
    b = block_ms(x)
    m = lufs_windows(b, 4)
    m = m[m > -70]
    if len(m):
        x = x * 10 ** ((FOLEY_ACTIVE_LUFS - np.percentile(m, 90)) / 20)
    return x.astype(np.float32)


def thumps(seg, seed):
    """Double footsteps with a synthesised low crunch for weight: one thump per detected onset."""
    rng = np.random.default_rng(seed)
    a_ = np.abs(seg.mean(1))
    fast, slow = onepole(a_, 3.0), onepole(a_, 120.0)
    on = (fast > 2.5 * slow) & (fast > np.max(fast) * 10 ** (-24 / 20))
    idx = np.flatnonzero(on[1:] & ~on[:-1]) + 1
    out = np.zeros_like(seg)
    last = -10 ** 9
    m = int(0.09 * SR)
    t = np.arange(m) / SR
    for i in idx:
        if i - last < int(0.22 * SR) or i + m >= len(seg):
            continue
        last = i
        nz = signal.sosfilt(signal.butter(2, rng.uniform(500, 900), "lowpass", fs=SR, output="sos"), rng.standard_normal(m))
        th = (nz * 0.6 * np.exp(-t / 0.035) + np.sin(2 * np.pi * rng.uniform(65, 90) * t) * np.exp(-t / 0.045)) * np.minimum(1, t / 0.003)
        amp = fast[i] * rng.uniform(0.9, 1.3) * 1.4
        out[i:i + m] += (th * amp)[:, None].astype(np.float32)
    return out


def compressor_gain(x, thr_db, ratio, att_ms, rel_ms, win_ms, blk=48):
    """Feed-forward compressor on 1 ms blocks: RMS over win_ms, gain smoothed with attack/release.
    Returns per-sample linear gain."""
    nb = int(np.ceil(len(x) / blk))
    xx = np.concatenate([x, np.zeros(nb * blk - len(x), np.float32)]).reshape(nb, blk)
    ms = (xx.astype(np.float64) ** 2).mean(1)
    w = max(1, int(win_ms))
    ms = np.convolve(ms, np.ones(w) / w, "same")
    lvl = 10 * np.log10(ms + 1e-12)
    want = -np.maximum(0.0, lvl - thr_db) * (1 - 1 / ratio)
    a_att, a_rel = np.exp(-1 / max(att_ms, 0.1)), np.exp(-1 / rel_ms)
    g = np.empty(nb)
    v = 0.0
    for i in range(nb):
        a = a_att if want[i] < v else a_rel
        v = a * v + (1 - a) * want[i]
        g[i] = v
    return (10 ** (np.interp(np.arange(len(x)) / blk, np.arange(nb) + 0.5, g) / 20)).astype(np.float32), g


def load_narration(wav):
    """Dialogue chain: HPF 60 Hz -> slow leveller (2:1 over 400 ms, evens out the TTS's loud
    suspense lines) -> fast compressor (4:1 over 5 ms, tames syllable peaks) -> -16 LUFS."""
    x, sr = sf.read(wav, dtype="float32", always_2d=True)
    x = x.mean(1)
    if sr != SR:
        g = np.gcd(SR, sr)
        x = signal.resample_poly(x, SR // g, sr // g).astype(np.float32)
    x = signal.sosfilt(signal.butter(2, 60, "highpass", fs=SR, output="sos"), x).astype(np.float32)
    blk = 48
    nb = len(x) // blk
    r = 10 * np.log10((x[: nb * blk].reshape(nb, blk).astype(np.float64) ** 2).mean(1) + 1e-12)
    ref = np.median(r[r > -45])  # typical speech level (1 ms RMS, speech blocks)
    if PIN_DIALOG:                # --pin-master: the pinned mix's speech reference and loudness (both global measures)
        ref = PIN_DIALOG["dialog_ref"]
    DIALOG_EXACT["dialog_ref"] = float(ref)
    g1, gl = compressor_gain(x, ref + 4.0, 2.0, 150, 800, 400)
    x = x * g1
    g2, gc = compressor_gain(x, ref + 9.0, 4.0, 2, 60, 5)
    x = x * g2
    L = pyln.Meter(SR).integrated_loudness(np.stack([x, x], 1).astype(np.float64))
    if PIN_DIALOG:
        L = PIN_DIALOG["dialog_lufs"]
    DIALOG_EXACT["dialog_lufs"] = float(L)
    x = x * np.float32(10 ** ((DIALOG_LUFS - L) / 20))
    x, gl3 = limiter(x[:, None], -3.5, release=0.08)  # dialogue peak limiter (master adds ~+2 dB)
    x = x[:, 0]
    L = DIALOG_LUFS + 0 * L
    DIALOG_STATS.update(dialog_limiter_max_gr_db=round(float(gl3), 1), speech_ref_dbfs=round(float(ref), 1), leveller_max_gr_db=round(float(gl.min()), 1),
                        compressor_max_gr_db=round(float(gc.min()), 1))
    return x


DIALOG_STATS = {}
DIALOG_EXACT = {}   # exact dialog-chain globals of the last load_narration() (written to master_exact_<tag>.json)
PIN_DIALOG = None   # set by --pin-master (only when the pinned json has them)


# ----------------------------------------------------------------------------- ducking
def duck_curve(voice):
    hop = SR // FR
    n = len(voice) // hop
    rms = np.sqrt(np.mean(voice[: n * hop].reshape(n, hop) ** 2, 1) + 1e-12)
    act = (20 * np.log10(rms) > -45.0).astype(np.float64)
    act = np.convolve(act, np.ones(15), "full")[:n] > 0           # 150 ms hold
    act = np.roll(act.astype(np.float64), -12)                    # 120 ms look-ahead
    act[-12:] = 0
    d = np.zeros(n)
    a_att, a_rel = np.exp(-1 / (0.3 * FR)), np.exp(-1 / (1.0 * FR))
    v = 0.0
    for i in range(n):
        tgt = act[i]
        a = a_att if tgt > v else a_rel
        v = a * v + (1 - a) * tgt
        d[i] = v
    return d, act > 0


def fade_curve(n, fin, fout):
    g = np.ones(n, np.float32)
    ni, no = min(n, int(fin * SR)), min(n, int(fout * SR))
    if ni > 1:
        g[:ni] *= (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, ni))).astype(np.float32)
    if no > 1:
        g[-no:] *= (0.5 + 0.5 * np.cos(np.linspace(0, np.pi, no))).astype(np.float32)
    return g


def render_cue(c, n_total, duck):
    s, e = int(float(c["start_s"]) * SR), int(float(c["end_s"]) * SR)
    e = min(e, n_total)
    if e <= s or not c["file"]:
        return None, s
    fx = c.get("fx", "") or ""
    x = load(c["file"], fx)
    off = int(float(c["file_offset_s"]) * SR) % len(x) if c["loop"] == "yes" else int(float(c["file_offset_s"]) * SR)
    n = e - s
    r0, r1 = float(c.get("rate_start") or 1), float(c.get("rate_end") or 1)
    if abs(r0 - 1) > 1e-4 or abs(r1 - 1) > 1e-4:  # varispeed read (tempo + pitch), loops wrap
        pos = off + np.concatenate([[0], np.cumsum(np.linspace(r0, r1, n - 1))])
        if c["loop"] == "yes":
            pos = pos % len(x)
        else:
            pos = pos[pos < len(x) - 1]
            n = len(pos)
        i0 = pos.astype(np.int64)
        fr = (pos - i0).astype(np.float32)[:, None]
        seg = x[i0] * (1 - fr) + x[np.minimum(i0 + 1, len(x) - 1)] * fr
    elif c["loop"] == "yes":
        reps = int(np.ceil((off + n) / len(x))) + 1
        seg = np.concatenate([x] * reps)[off:off + n] if reps > 1 else x[off:off + n]
    else:
        seg = x[off:off + n]
        n = len(seg)
    if n < 2:
        return None, s
    if fx and FOLEY_FX[fx].get("thump"):
        seg = seg + thumps(seg, zlib.crc32(c["cue_id"].encode())) * np.float32(0.7)
    pan = float(c.get("pan") or 0)
    if fx:  # close-mic: narrow the image, then pan
        mid, side = (seg[:, 0] + seg[:, 1]) / 2, (seg[:, 0] - seg[:, 1]) / 2
        th = (pan + 1) * np.pi / 4
        seg = np.stack([mid * np.cos(th) * np.sqrt(2) + 0.5 * side, mid * np.sin(th) * np.sqrt(2) - 0.5 * side], 1).astype(np.float32)
    g_db = float(c["gain_db"]) + float(c["ramp_db"]) * np.linspace(0, 1, n, dtype=np.float32)
    dd = float(c["duck_db"])
    if dd != 0.0:
        t = (s + np.arange(n)) / SR * FR
        g_db = g_db + dd * np.interp(t, np.arange(len(duck)), duck).astype(np.float32)
    g = (10 ** (g_db / 20)).astype(np.float32) * fade_curve(n, float(c["fade_in_s"]), float(c["fade_out_s"]))
    return seg[:n] * g[:, None], s


# ----------------------------------------------------------------------------- loudness / peaks
KB1 = ([1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585])
KB2 = ([1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621])


def block_ms(x, hop=SR // 10, chunk=SR * 60):
    """K-weighted mean square per 100 ms block, summed over channels (BS.1770)."""
    if x.ndim == 1:
        x = x[:, None]
    nb = len(x) // hop
    out = np.zeros(nb)
    for c in range(x.shape[1]):
        z1 = signal.lfilter_zi(*KB1) * 0
        z2 = signal.lfilter_zi(*KB2) * 0
        acc = []
        for i in range(0, len(x), chunk):
            y, z1 = signal.lfilter(KB1[0], KB1[1], x[i:i + chunk, c].astype(np.float64), zi=z1)
            y, z2 = signal.lfilter(KB2[0], KB2[1], y, zi=z2)
            acc.append(y * y)
        y2 = np.concatenate(acc)[: nb * hop]
        out += y2.reshape(nb, hop).mean(1) * (1 if x.shape[1] > 1 else 2)  # mono counted as dual-mono
    return out


def lufs_windows(bms, win_blocks):
    cs = np.concatenate([[0], np.cumsum(bms)])
    m = (cs[win_blocks:] - cs[:-win_blocks]) / win_blocks
    return -0.691 + 10 * np.log10(m + 1e-20)  # value i = window ending at block i+win-1


def integrated(bms):
    m = lufs_windows(bms, 4)
    pw = 10 ** ((m + 0.691) / 10)
    g = pw[m > -70]
    if len(g) == 0:
        return -np.inf
    rel = -0.691 + 10 * np.log10(g.mean()) - 10
    g2 = pw[(m > -70) & (m > rel)]
    return -0.691 + 10 * np.log10(g2.mean())


def true_peak(x, chunk=SR * 30):
    pk = 0.0
    for c in range(x.shape[1]):
        for i in range(0, len(x), chunk):
            seg = x[max(0, i - 64): i + chunk + 64, c].astype(np.float64)
            pk = max(pk, np.max(np.abs(signal.resample_poly(seg, 4, 1))))
    return 20 * np.log10(pk + 1e-12)


def limiter(x, ceiling_db, release=0.12, la_ms=3.0):
    blk = 48  # 1 ms blocks
    ceil = 10 ** (ceiling_db / 20)
    pk = np.max(np.abs(x), 1)
    nb = int(np.ceil(len(x) / blk))
    pk = np.concatenate([pk, np.zeros(nb * blk - len(pk))]).reshape(nb, blk).max(1)
    req = np.minimum(1.0, ceil / np.maximum(pk, 1e-9))
    la = int(la_ms)
    req = minimum_filter1d(req, size=2 * la + 1, origin=0)  # covers +-la blocks
    g = np.empty(nb)
    r = np.exp(-1 / (release * 1000))
    v = 1.0
    for i in range(nb):
        v = min(req[i], 1 - (1 - v) * r)
        g[i] = v
    g = np.convolve(minimum_filter1d(g, size=2 * la + 1), np.ones(la) / la, "same")
    gs = np.interp(np.arange(len(x)) / blk, np.arange(nb) + 0.5, g).astype(np.float32)
    return x * gs[:, None], 20 * np.log10(g.min())


def write_wav16(p, x):
    rng = np.random.default_rng(0)
    d = ((rng.random(x.shape, np.float32) - rng.random(x.shape, np.float32)) / 32768.0).astype(np.float32)
    sf.write(p, np.clip(x + d, -1, 1), SR, subtype="PCM_16")


def mp3(src, dst, extra=()):
    subprocess.run([FF, "-hide_banner", "-loglevel", "error", "-nostdin", "-y", *extra, "-i", str(src),
                    "-c:a", "libmp3lame", "-b:a", "256k", str(dst)], check=True)


def tc(t, fps=30):
    f = int(round(t * fps))
    return f"{f // (3600 * fps):02d}:{f // (60 * fps) % 60:02d}:{f // fps % 60:02d}:{f % fps:02d}"


# ----------------------------------------------------------------------------- main
def carve(stems, spans):
    """Unmask foley: while a foley cue sounds, dip the beds (ambience + drones) in that cue's key
    band(s) by up to CARVE_BAND_DB and broadband by CARVE_BROAD_DB, following the cue's envelope."""
    for c, s, seg in spans:
        fx = c.get("fx", "")
        if not fx:
            continue
        n = len(seg)
        a_ = np.sqrt(onepole(seg.mean(1).astype(np.float64) ** 2, 20.0))
        ref = np.percentile(a_[a_ > 1e-6], 90) if np.any(a_ > 1e-6) else 1.0
        env = np.clip(a_ / (ref + 1e-9), 0, 1)
        env = np.maximum(onepole(env, 120.0), env * 0.6)
        for k in ("ambience", "drones"):
            st = stems[k][s:s + n].astype(np.float64)
            if not np.any(st):
                continue
            for lo, hi in FOLEY_FX[fx]["bands"]:
                bp = signal.sosfiltfilt(signal.butter(2, [lo, hi], "bandpass", fs=SR, output="sos"), st, axis=0)
                st = st - bp * (1 - 10 ** (-CARVE_BAND_DB * env / 20))[:, None]
            st *= (10 ** (-CARVE_BROAD_DB * env / 20))[:, None]
            stems[k][s:s + n] = st.astype(np.float32)


def voice_guard(foley, voice, speech):
    """Keep foley >= GUARD_DB under the voice (momentary, K-weighted) wherever words are spoken."""
    hop = SR // 10
    bf, bv = block_ms(foley), block_ms(voice[:, None])
    mf, mv = lufs_windows(bf, 4), lufs_windows(bv, 4)
    nb = len(mf)
    sp = np.interp(np.arange(nb) / 10 * FR + 20, np.arange(len(speech)), speech.astype(float)) > 0.5
    excess = np.where(sp & (mf > -60), mf - (mv - GUARD_DB), 0.0)
    gdb = -np.clip(excess, 0, 30)
    gdb = minimum_filter1d(gdb, 7)              # cover the whole 400 ms window either side
    out = np.empty_like(gdb)
    v = 0.0
    for i, g in enumerate(gdb):
        v = g if g < v else v + (g - v) * 0.25   # instant down, ~400 ms back up
        out[i] = v
    for i in np.flatnonzero((out < -4) & (np.r_[0, out[:-1]] >= -4)):
        GUARD_EVENTS.append(dict(t_s=round((i + 2) / 10, 1), max_cut_db=round(float(out[i:i + 30].min()), 1)))
    gs = 10 ** (np.interp(np.arange(len(foley)) / hop, np.arange(nb) + 2.0, out) / 20)
    foley *= gs.astype(np.float32)[:, None]
    return float(out.min()) if len(out) else 0.0


def music_guard(music, voice, speech, guard_db):
    """Keep the music >= guard_db under the voice (momentary, K-weighted) wherever words are spoken.
    Cuts at once, recovers over about 0.8 s, so the music still rises in the gaps."""
    hop = SR // 10
    bm, bv = block_ms(music), block_ms(voice[:, None])
    mm, mv = lufs_windows(bm, 4), lufs_windows(bv, 4)
    mv = maximum_filter1d(mv, 11)  # voice level peak-held over +-0.5 s: no cuts in the troughs between syllables
    nb = len(mm)
    sp = np.interp(np.arange(nb) / 10 * FR + 20, np.arange(len(speech)), speech.astype(float)) > 0.5
    excess = np.where(sp & (mm > -70), mm - (mv - guard_db), 0.0)
    gdb = minimum_filter1d(-np.clip(excess, 0, 30), 7)
    out = np.empty_like(gdb)
    v = 0.0
    for i, g in enumerate(gdb):
        v = g if g < v else v + (g - v) * 0.12
        out[i] = v
    for i in np.flatnonzero((out < -2) & (np.r_[0, out[:-1]] >= -2)):
        MUSIC_GUARD_EVENTS.append(dict(t_s=round((i + 2) / 10, 1), max_cut_db=round(float(out[i:i + 30].min()), 1)))
    music *= (10 ** (np.interp(np.arange(len(music)) / hop, np.arange(nb) + 2.0, out) / 20)).astype(np.float32)[:, None]
    return float(out.min()) if len(out) else 0.0


def music_duck_curve(speech, att_s, rel_s):
    """The music's own sidechain: same speech detection as duck_curve, but a faster release so the
    music rises in the ~1 s gaps between lines."""
    a_att, a_rel = np.exp(-1 / (att_s * FR)), np.exp(-1 / (rel_s * FR))
    d = np.zeros(len(speech))
    v = 0.0
    for i, tgt in enumerate(speech.astype(np.float64)):
        a = a_att if tgt > v else a_rel
        v = a * v + (1 - a) * tgt
        d[i] = v
    return d


def render_music(cue_rows, n_total, duck, voice, speech, tl):
    """Place each slot's file (music_slots.json) on its MUSn span: gain x fades x ducking, then mute the
    no-music zones and apply the voice guard."""
    cfg = json.loads(MUSIC_CFG.read_text())
    MUSIC_SLOT_SPANS.clear()
    duck = music_duck_curve(speech, float(cfg.get("duck_attack_s", 0.3)), float(cfg.get("duck_release_s", 1.0)))
    out = np.zeros((n_total, 2), np.float32)
    info, spans = {}, []
    rows = {c["cue_id"]: c for c in cue_rows if c["layer"] == "music"}
    for cid, sl in cfg["slots"].items():
        if not sl.get("file"):
            continue
        if "start" in sl:   # v5 library slots carry their own narration anchors
            a, b = cuemod.A(*sl["start"]).resolve(tl)[0], cuemod.A(*sl["end"]).resolve(tl)[0]
            if a is None or b is None:
                print(f"music: {cid} anchors not found, skipped")
                continue
        elif cid in rows:
            a, b = float(rows[cid]["start_s"]), float(rows[cid]["end_s"])
        else:
            continue
        c = dict(cue_id=cid)
        s, e = int(a * SR), min(n_total, int(b * SR))
        MUSIC_SLOT_SPANS.append((cid, s / SR, e / SR, sl.get("source", "original score")))
        x = load(sl["file"])
        off = int(float(sl.get("offset_s", 0)) * SR)
        n = e - s
        seg = x[off:off + n]
        if sl.get("loop") and 0 < len(seg) < n:
            seg = np.concatenate([seg] + [x] * int(np.ceil((n - len(seg)) / len(x))))[:n]
        if len(seg) < n:
            seg = np.concatenate([seg, np.zeros((n - len(seg), 2), np.float32)])
        dd = float(sl.get("duck_db", cfg["duck_db"]))
        t = (s + np.arange(n)) / SR * FR
        g_db = float(sl["gain_db"]) + dd * np.interp(t, np.arange(len(duck)), duck).astype(np.float32)
        g = (10 ** (g_db / 20)).astype(np.float32) * fade_curve(n, float(sl.get("fade_in_s", 0)), float(sl.get("fade_out_s", 0)))
        out[s:e] += seg * g[:, None]
        spans.append((s, e))
        info[c["cue_id"]] = dict(file=sl["file"], start_s=round(s / SR, 3), end_s=round(e / SR, 3), slot_seconds=round(n / SR, 3),
                                 file_seconds=round(len(x) / SR, 3), gain_db=float(sl["gain_db"]), duck_db=dd)
    zones = []
    ramp = int(0.25 * SR)
    for z in cfg.get("no_music_zones", []):
        a, b = cuemod.A(*z["start"]).resolve(tl)[0], cuemod.A(*z["end"]).resolve(tl)[0]
        if a is None or b is None:
            continue
        i0, i1 = int(a * SR), int(b * SR)
        g = np.ones(n_total, np.float32)
        g[i0:i1] = 0
        g[max(0, i0 - ramp):i0] = np.linspace(1, 0, i0 - max(0, i0 - ramp))
        g[i1:i1 + ramp] = np.linspace(0, 1, len(g[i1:i1 + ramp]))
        out *= g[:, None]
        zones.append((z["name"], a, b))
    gmin = music_guard(out, voice, speech, float(cfg["guard_db"]))
    return out, info, spans, zones, gmin, cfg


def band_levels(x):
    f, p = signal.welch(x.astype(np.float64), SR, nperseg=8192)
    return {str(fc): float(10 * np.log10(p[(f >= fc / np.sqrt(2)) & (f < fc * np.sqrt(2))].sum() + 1e-20))
            for fc in (63, 125, 250, 500, 1000, 2000, 4000, 8000)}


PREVIEWS = {
    "story": None,
    "foley": [("Whatever the reason, the ropes weren't ready", "s", -1.0, "an hour is everything", "e", 2.5),
              ("There were full bottles waiting", "s", -1.5, "From his camp on a nearby peak", "s", 0.5),
              ("Then the storm arrived in full", "s", -3.0, "waiting for a gap in the storm", "e", 1.0),
              ("On May the thirteenth", "s", -1.0, "Weathers lost his right hand", "e", 1.5)],
    "score": [("In the spring of 1996", "s", -2.5, "One of his clients knew exactly", "s", 3.0),       # MUS1 + motif hint
              ("Please don't worry too much", "s", -0.3, "India now plans to bring him home", "e", 2.5),  # no music under the call -> MUS3
              ("Ngawang Topche", "s", -0.6, "__end__", "", 0.0)],                                       # MUS4 names -> resolution
    "final": [("Not all of them would come back down", "s", -2.5, "Not all of them would come back down", "e", 2.3),   # the hook, bare
              ("Whatever the reason, the ropes weren't ready", "s", -2.0, "At one-seventeen", "s", 4.0),       # Mordor in, tick-locked, its ending, clock takes over
              ("Then the storm arrived in full", "s", -2.5, "Higher up, Scott Fischer had collapsed", "s", 2.0)],  # Viral Dirge under the storm
    "library": [("Whatever the reason, the ropes weren't ready", "s", -1.5, "At one-seventeen", "s", 5.0),  # Mordor: queue clock lock, own ending, clock takes over
                ("Andy Harris was never found", "s", -1.0, "Higher up, Scott Fischer had collapsed", "s", 4.0),  # Viral Dirge under the storm
                ("Weathers lost his right hand", "s", -1.0, "Three of Rob Hall's clients turned around", "s", 4.0)],  # Love's Aftermath, Lopsang
}


def music_report(stems, voice, speech, sp_blk, frac4, frac30, b_bed, info, spans, zones, gmin, cfg, n_total):
    """v4 checks: music vs voice during words and in the gaps, beds+music under speech, no-music zones,
    and the spectral balance of the music against the dialog while words are spoken."""
    nb = len(sp_blk)
    in_slot = np.zeros(nb, bool)
    for s, e in spans:
        in_slot[s // (SR // 10): e // (SR // 10)] = True
    b_mus = block_ms(stems["music"])
    mm = lufs_windows(b_mus, 4)
    mv = lufs_windows(block_ms(voice[:, None]), 4)
    slot4 = in_slot[:len(mm)] & in_slot[3:3 + len(mm)]
    act = slot4 & np.isfinite(mm) & (mm > -70)
    words = act & (frac4 >= 1.0) & np.isfinite(mv)
    gaps = act & (frac4 == 0.0)
    d = (mm - mv)[words]
    vmed = float(np.median(mv[words & (mv > -40)]))
    loud = words & (mv >= vmed - 6.0)          # windows where a word is actually sounding
    dl = (mm - mv)[loud]
    st_all = lufs_windows(b_bed + b_mus, 30)[frac30 >= 0.7]
    st_mus = lufs_windows(b_mus, 30)
    per = {}
    for cid, (s, e) in zip(info, spans):
        i0, i1 = s // (SR // 10), e // (SR // 10) - 4
        sel = np.zeros(len(mm), bool)
        sel[i0:i1] = True
        w, g = words & sel, gaps & sel
        per[cid] = dict(info[cid], music_minus_voice_in_words_db=dict(median=round(float(np.median((mm - mv)[w])), 1) if w.any() else None,
                                                                      max=round(float(np.max((mm - mv)[w])), 1) if w.any() else None),
                        music_momentary_median_in_words_lufs=round(float(np.median(mm[w])), 1) if w.any() else None,
                        music_momentary_median_in_gaps_lufs=round(float(np.median(mm[g])), 1) if g.any() else None,
                        music_momentary_max_lufs=round(float(np.max(mm[sel & act])), 1) if (sel & act).any() else None)
    zr = {}
    for name, a, b in zones:
        seg = stems["music"][int(a * SR): int(b * SR)]
        pk = float(np.max(np.abs(seg))) if len(seg) else 0.0
        zr[name] = dict(start_s=round(a, 2), end_s=round(b, 2), music_peak_dbfs=round(20 * np.log10(pk), 1) if pk > 0 else "digital silence")
    # spectrum while words are spoken inside the slots (10 ms frames)
    fr = np.zeros(len(speech), bool)
    for s, e in spans:
        fr[s // (SR // FR): e // (SR // FR)] = True
    fr &= speech
    idx = np.flatnonzero(fr)
    hop = SR // FR
    sm = np.concatenate([stems["music"][i * hop:(i + 1) * hop].mean(1) for i in idx]) if len(idx) else np.zeros(1)
    sv = np.concatenate([voice[i * hop:(i + 1) * hop] for i in idx]) if len(idx) else np.zeros(1)
    lm, lv = band_levels(sm), band_levels(sv)
    return dict(
        config=str(MUSIC_CFG.relative_to(HERE)), duck_db=cfg["duck_db"], guard_db=cfg["guard_db"], slots=per,
        music_minus_voice_during_words_db=dict(median=round(float(np.median(d)), 1), p5=round(float(np.percentile(d, 5)), 1),
                                               p95=round(float(np.percentile(d, 95)), 1), max=round(float(d.max()), 1),
                                               windows=int(len(d)), windows_closer_than_18db=int(np.sum(d > -18.0)),
                                               rule="about 18-22 dB under the voice during words; never closer than 18 dB"),
        music_minus_voice_while_a_word_sounds_db=dict(
            median=round(float(np.median(dl)), 1), p95=round(float(np.percentile(dl, 95)), 1), max=round(float(dl.max()), 1),
            windows=int(len(dl)), windows_closer_than_18db=int(np.sum(dl > -18.0)),
            definition=f"400 ms windows fully inside speech with the voice within 6 dB of its median ({vmed:.1f} LUFS-M); "
                       "the all-speech-windows figure above also counts word tails where the voice itself is quiet"),
        music_momentary_median_in_words_lufs=round(float(np.median(mm[words])), 1),
        music_momentary_median_in_gaps_lufs=round(float(np.median(mm[gaps])), 1) if gaps.any() else None,
        rise_in_gaps_db=round(float(np.median(mm[gaps]) - np.median(mm[words])), 1) if gaps.any() else None,
        music_short_term_max_lufs=round(float(np.max(st_mus)), 1),
        beds_plus_music_under_speech=dict(max_short_term_lufs=round(float(st_all.max()), 2), rule="<= -20 LUFS-S",
                                          pass_=bool(st_all.max() <= -20.0)),
        no_music_zones=zr,
        guard_max_reduction_db=round(gmin, 1), guard_events_over_2db=MUSIC_GUARD_EVENTS,
        music_minus_dialog_by_octave_during_words_db={k: round(lm[k] - lv[k], 1) for k in lm},
        note="the music level per band relative to the dialog while words are spoken (stems after the master gain)")


def main(argv):
    force_v1, dev, keep, music = "--v1" in argv, "--dev" in argv, "--keep-cues" in argv, "--music" in argv
    if "--narr" in argv:     # narration version (default v2)
        timings.NARR = argv[argv.index("--narr") + 1]
    if "--tail" in argv:     # seconds after the last word (default cues.TAIL)
        cuemod.TAIL = float(argv[argv.index("--tail") + 1])
    cues_csv = HERE / argv[argv.index("--cues") + 1] if "--cues" in argv else HERE / "cue_sheet.csv"
    if "--music-config" in argv:  # e.g. music/music_slots_v4.json (score only) for A/B
        global MUSIC_CFG
        MUSIC_CFG = HERE / argv[argv.index("--music-config") + 1]
    if keep:
        wav, rows, ver = timings.load(force_v1)
        tl = timings.Timeline(rows, timings.wav_seconds(wav))
        cue_rows = list(csv.DictReader(open(cues_csv)))
    else:
        # dev / v1 runs never overwrite the real cue sheet
        out = cues_csv if not (dev or force_v1) else OUT / "cue_sheet_dev.csv"
        OUT.mkdir(exist_ok=True)
        cue_rows, tl, wav, ver = cuemod.build(force_v1, out)
    tag = ver + ("dev" if dev else "")
    if "--tag" in argv:
        tag = argv[argv.index("--tag") + 1]
    preview = argv[argv.index("--preview") + 1] if "--preview" in argv else "story"
    OUT.mkdir(exist_ok=True)
    if "--pin-master" in argv:
        global PIN_DIALOG
        _pj = json.loads((OUT / f"master_exact_{argv[argv.index('--pin-master') + 1]}.json").read_text())
        PIN_DIALOG = _pj if "dialog_ref" in _pj else None
    voice = load_narration(wav)
    n_total = int((tl.total + cuemod.TAIL) * SR)
    voice = np.concatenate([voice, np.zeros(max(0, n_total - len(voice)), np.float32)])[:n_total]
    duck, speech = duck_curve(voice)
    print(f"narration {ver}: {tl.total:.1f} s, mix {n_total / SR:.1f} s; speech frames {speech.mean() * 100:.0f} %")

    stems = {k: np.zeros((n_total, 2), np.float32) for k in ("ambience", "drones", "sfx", "foley")}
    foley_spans = []
    for c in cue_rows:
        if c["layer"] == "music":
            continue
        seg, s = render_cue(c, n_total, duck)
        if seg is not None:
            stems[STEMS[c["layer"]]][s:s + len(seg)] += seg
            if c["layer"] == "foley":
                foley_spans.append((c, s, seg))
    _cache.clear()
    carve(stems, foley_spans)
    del foley_spans
    guard_db = voice_guard(stems["foley"], voice, speech)
    stems["foley"], foley_gr = limiter(stems["foley"], FOLEY_BUS_CEIL_DB, release=0.08)
    print(f"foley: {sum(1 for c in cue_rows if c['layer'] == 'foley')} cues; voice guard max {guard_db:.1f} dB")
    if music:
        stems["music"], music_info, music_spans, music_zones, music_gmin, music_cfg = render_music(cue_rows, n_total, duck, voice, speech, tl)
        _cache.clear()
        print(f"music ({MUSIC_CFG.name}): {list(music_info)}; guard max {music_gmin:.1f} dB")

    mix = np.stack([voice, voice], 1)
    for k in stems:
        mix += stems[k]
    L0 = integrated(block_ms(mix))
    gain = 10 ** ((TARGET_LUFS - L0) / 20)
    # --pin-master <tag>: reuse another mix's exact master gain, limiter ceiling and make-up (mix/master_exact_<tag>.json),
    # so a narration change confined to one line leaves every other sample of the mix identical (v10 vs v9)
    pin = json.loads((OUT / f"master_exact_{argv[argv.index('--pin-master') + 1]}.json").read_text()) if "--pin-master" in argv else None
    if pin:
        gain = pin["gain"]
    mix *= np.float32(gain)
    for k in stems:
        stems[k] *= np.float32(gain)
    voice *= np.float32(gain)
    print(f"pre-master {L0:.2f} LUFS -> gain {20 * np.log10(gain):+.2f} dB")
    ceiling, red, makeup = TARGET_TP - 0.5, 0.0, 1.0
    for _ in range(0 if pin else 8):
        lim, red = limiter(mix * np.float32(makeup), ceiling)
        tp = true_peak(lim)
        if tp > TARGET_TP:
            ceiling -= (tp - TARGET_TP) + 0.1
            continue
        L1 = integrated(block_ms(lim))
        if L1 >= TARGET_TP - 99 and abs(L1 - TARGET_LUFS) <= 0.1:
            break
        makeup *= 10 ** ((TARGET_LUFS - L1) / 20)  # limiting cost a little loudness: make it up
    if pin:
        ceiling, makeup = pin["ceiling"], pin["makeup"]
        lim, red = limiter(mix * np.float32(makeup), ceiling)
        tp, L1 = true_peak(lim), integrated(block_ms(lim))
    (OUT / f"master_exact_{tag}.json").write_text(json.dumps(dict(gain=float(gain), makeup=float(makeup), ceiling=float(ceiling), **DIALOG_EXACT,
                                                                  pinned_from=argv[argv.index("--pin-master") + 1] if pin else None)))
    mix = lim
    del lim
    if makeup != 1.0:
        for k in stems:
            stems[k] *= np.float32(makeup)
        voice *= np.float32(makeup)
        gain *= makeup
    print(f"limiter ceiling {ceiling:.2f} dBFS, max gain reduction {red:.1f} dB, mix {L1:.2f} LUFS, TP {tp:.2f} dBTP")

    # ------------------------------------------------------------- measurements
    hopb = 10  # blocks per second (100 ms)
    nb = n_total // (SR // 10)
    sp_blk = np.interp(np.arange(nb) / hopb * FR, np.arange(len(speech)), speech.astype(float)) > 0.5
    bed = stems["ambience"] + stems["drones"] + stems["sfx"]  # beds = everything but dialog and foley
    b_bed = block_ms(bed)
    mom_bed = lufs_windows(b_bed, 4)       # index i -> window blocks [i, i+4)
    st_bed = lufs_windows(b_bed, 30)
    cs = np.concatenate([[0], np.cumsum(sp_blk)])
    frac30 = (cs[30:] - cs[:-30]) / 30
    frac4 = (cs[4:] - cs[:-4]) / 4
    st_under = st_bed[frac30 >= 0.7]
    mom_sp = mom_bed[frac4 >= 1.0]
    mom_gap = mom_bed[frac4 == 0.0]
    report = dict(narration=ver, narration_file=str(wav), mix_seconds=round(n_total / SR, 2),
                  mix=dict(lufs_i=round(L1, 2), true_peak_dbtp=round(tp, 2), limiter_ceiling_dbfs=round(ceiling, 2),
                           max_gain_reduction_db=round(red, 2), master_gain_db=round(20 * np.log10(gain), 2),
                           clipped_samples=int(np.sum(np.abs(mix) >= 0.9999))),
                  stems={}, under_speech={}, silence_windows={})
    del bed
    for name in ("dialog", "ambience", "drones", "sfx", "foley") + (("music",) if music else ()):
        x = voice[:, None] if name == "dialog" else stems[name]
        b = block_ms(x)
        report["stems"][name] = dict(lufs_i=round(integrated(b), 2), true_peak_dbtp=round(true_peak(x), 2),
                                     max_short_term=round(float(np.max(lufs_windows(b, 30))), 2))
        if name != "dialog":
            st = lufs_windows(b, 30)[frac30 >= 0.7]
            report["under_speech"][name] = dict(max_short_term_lufs=round(float(st.max()), 2))
    starts = np.array([float(c["start_s"]) for c in cue_rows])
    ends = np.array([float(c["end_s"]) for c in cue_rows])
    idx = np.where((frac30 >= 0.7) & (st_bed > -22.0))[0]
    offenders, last = [], -99
    for i in idx[np.argsort(-st_bed[idx])]:
        if all(abs(i - j) > 30 for j in [o[0] for o in offenders]) and len(offenders) < 8:
            t0, t1 = i / 10, (i + 30) / 10
            act = [c["cue_id"] for c, a0, a1 in zip(cue_rows, starts, ends) if a0 < t1 and a1 > t0 and c["layer"] != "music"]
            offenders.append((i, dict(window_s=f"{t0:.1f}-{t1:.1f}", bed_short_term_lufs=round(float(st_bed[i]), 1), cues=act)))
    duck_sp = duck[speech]
    report["under_speech"]["all_beds"] = dict(
        max_short_term_lufs=round(float(st_under.max()), 2), median_short_term_lufs=round(float(np.median(st_under)), 2),
        rule="<= -20 LUFS-S", pass_=bool(st_under.max() <= -20.0),
        momentary_median_in_speech=round(float(np.median(mom_sp[np.isfinite(mom_sp)])), 2),
        momentary_median_in_gaps=round(float(np.median(mom_gap[np.isfinite(mom_gap) & (mom_gap > -70)])), 2),
        duck_curve_mean_in_speech=round(float(duck_sp.mean()), 3),
        duck_depth_db_in_speech={"ambience": round(-12 * float(duck_sp.mean()), 1), "drones": round(-10 * float(duck_sp.mean()), 1),
                                 "ticks/sfx": round(-4 * float(duck_sp.mean()), 1)})
    report["under_speech"]["loudest_windows_over_-22"] = [o[1] for o in offenders]
    report["dialog_chain"] = DIALOG_STATS
    # foley (v3): vs beds while it plays, vs the voice while words are spoken
    mf = lufs_windows(block_ms(stems["foley"]), 4)
    mv = lufs_windows(block_ms(voice[:, None]), 4)
    act = np.isfinite(mf) & (mf > -45)
    if act.any():
        d_bed = (mf - mom_bed)[act & np.isfinite(mom_bed)]
        sp_act = act & (frac4 >= 1.0) & np.isfinite(mv)
        d_v = (mf - mv)[sp_act]
        gap_act = act & (frac4 == 0.0)
        report["foley"] = dict(
            cues=sum(1 for c in cue_rows if c["layer"] == "foley"),
            momentary_max_lufs=round(float(mf[act].max()), 1),
            momentary_median_active_lufs=round(float(np.median(mf[act])), 1),
            momentary_median_in_gaps_lufs=round(float(np.median(mf[gap_act])), 1) if gap_act.any() else None,
            foley_minus_beds_db=dict(median=round(float(np.median(d_bed)), 1), p10=round(float(np.percentile(d_bed, 10)), 1),
                                     p90=round(float(np.percentile(d_bed, 90)), 1)),
            foley_minus_dialog_during_speech_db=dict(
                median=round(float(np.median(d_v)), 1) if len(d_v) else None,
                p95=round(float(np.percentile(d_v, 95)), 1) if len(d_v) else None,
                max=round(float(d_v.max()), 1) if len(d_v) else None,
                windows=int(len(d_v)), windows_over_minus8=int(np.sum(d_v > -8.0)), rule="<= -8 dB"),
            voice_guard_max_reduction_db=round(guard_db, 1),
            voice_guard_events_over_4db=[dict(e, cues=[c["cue_id"] for c in cue_rows if c["layer"] == "foley"
                                                       and float(c["start_s"]) <= e["t_s"] + 1 and float(c["end_s"]) >= e["t_s"] - 1])
                                         for e in GUARD_EVENTS],
            foley_bus_limiter_max_gr_db=round(float(foley_gr), 1),
            carve=f"beds dip up to {CARVE_BAND_DB} dB in the foley band + {CARVE_BROAD_DB} dB broadband, following each foley cue")
    if music:
        report["music"] = music_report(stems, voice, speech, sp_blk, frac4, frac30, b_bed, music_info, music_spans,
                                       music_zones, music_gmin, music_cfg, n_total)
    # silence windows: the non-dialog level where the design asks for (near) silence
    def win(name, a, b):
        sa, sb = a.resolve(tl)[0], b.resolve(tl)[0]
        if sa is None or sb is None:
            return
        i0, i1 = int(sa * 10), max(int(sa * 10) + 4, int(sb * 10) - 4)
        m = mom_bed[i0:i1]
        report["silence_windows"][name] = dict(start_s=round(sa, 2), end_s=round(sb, 2),
                                               bed_momentary_max_lufs=round(float(m.max()), 1),
                                               bed_momentary_median_lufs=round(float(np.median(m)), 1))
    A, M = cuemod.A, cuemod.M
    win("before/under 'Beck Weathers stood up'", A("They made the call almost anyone", "e", 1.5), A("He walked into camp", "s", 0.0))
    win("Jan Arnold call (hiss only)", A("At six-twenty that evening", "s", 0.0), A("Please don't worry too much", "e", 0.0))
    win("dead stop 'It's now two-ten' (impact tail only)", A("It's now two-ten", "s", 0.5), A("And somewhere below him", "s", -1.5))
    win("dead stop 'So he waited'", A("So he waited", "s", 0.1), A("After three o'clock", "s", -0.4))
    win("'They weren't.' (impact only)", A("They weren't", "s", 0.0), A("From his camp on a nearby peak", "s", -0.6))
    win("mid-roll 1 break", M(1, "s", 0.3), M(1, "e", -0.3))
    win("pause before 'What would you have done?'", A("Or you can wait", "e", 0.45), A("What would you have done", "s", 0.0))

    # ------------------------------------------------------------- write
    mix_wav = OUT / f"ep01_mix_{tag}.wav"
    write_wav16(mix_wav, mix)
    mp3(mix_wav, OUT / f"ep01_mix_{tag}.mp3")
    xf = int(0.8 * SR)
    w = np.linspace(0, 1, xf, dtype=np.float32)[:, None]
    if PREVIEWS.get(preview):  # foley-focused preview: listed moments joined with short cross-fades
        prev = None
        for p1, e1, o1, p2, e2, o2 in PREVIEWS[preview]:
            t0 = A(p1, e1, o1).resolve(tl)[0]
            t1 = n_total / SR if p2 == "__end__" else A(p2, e2, o2).resolve(tl)[0]
            seg = mix[int(t0 * SR): int(t1 * SR)]
            prev = seg if prev is None else np.concatenate([prev[:-xf], prev[-xf:] * (1 - w) + seg[:xf] * w, seg[xf:]])
    else:  # 90 s preview: cold open + the storm turn
        st_a = A("Then the storm arrived in full", "s", -4.0).resolve(tl)[0]
        co_end = A("Including Rob Hall himself", "e", 3.0).resolve(tl)[0]
        a = mix[: int(co_end * SR)]
        b = mix[int(st_a * SR): int(st_a * SR) + int((90 - co_end) * SR)]
        prev = np.concatenate([a[:-xf], a[-xf:] * (1 - w) + b[:xf] * w, b[xf:]])
    report["preview_seconds"] = round(len(prev) / SR, 1)
    pv = OUT / f"_preview_{tag}.wav"
    write_wav16(pv, prev)
    mp3(pv, OUT / (f"ep01_preview120_{tag}.mp3" if preview in ("score", "library") else f"ep01_preview90_{tag}.mp3"))
    pv.unlink()
    if dev:
        mix_wav.unlink()
    else:
        sd = OUT / "stems"
        sd.mkdir(exist_ok=True)
        sf.write(sd / f"ep01_dialog_{tag}.flac", np.clip(np.stack([voice, voice], 1), -1, 1), SR, subtype="PCM_16")
        for k in ("ambience", "drones", "sfx", "foley"):
            sf.write(sd / f"ep01_{k}_{tag}.flac", np.clip(stems[k], -1, 1), SR, subtype="PCM_16")
        if music:
            sf.write(sd / f"ep01_music_{tag}.flac", np.clip(stems["music"], -1, 1), SR, subtype="PCM_16")
        else:
            sf.write(sd / f"ep01_music_placeholder_{tag}.flac", np.zeros((n_total, 2), np.int16), SR, subtype="PCM_16")
    with open(OUT / f"markers_{tag}.csv", "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["timecode_30fps", "start_s", "end_s", "marker", "note"])
        for c in cue_rows:
            if c["layer"] == "music" or c["layer"] == "impact" or c["cue_id"] in ("K01", "K06", "K09", "R02", "R04", "RC10", "A10"):
                wr.writerow([tc(float(c["start_s"])), c["start_s"], c["end_s"], f"{c['cue_id']} {c['layer'].upper()}", c["why"] + (" | " + c["notes"] if c["notes"] else "")])
        for cid, a, b, src in MUSIC_SLOT_SPANS if music else []:  # the music actually placed (score and library)
            wr.writerow([tc(a), f"{a:.3f}", f"{b:.3f}", f"{cid} MUSIC PLACED", src])
    report["outputs"] = sorted(str(p.relative_to(HERE)) for p in OUT.rglob(f"*{tag}*"))
    (OUT / f"measure_{tag}.json").write_text(json.dumps(report, indent=2))
    print(json.dumps({k: report[k] for k in ("mix", "stems", "under_speech", "silence_windows", "foley", "music") if k in report}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
