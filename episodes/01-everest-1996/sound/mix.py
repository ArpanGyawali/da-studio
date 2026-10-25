"""Auto-mix for episode 01: cue sheet -> stems + full mix with the narration, mastered for YouTube.

    PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python
    $PY mix.py                 # rebuild cue_sheet.csv from cues.py, render everything (v2 narration if present)
    $PY mix.py --keep-cues     # use cue_sheet.csv as it is (hand edits survive)
    $PY mix.py --v1 --dev      # v1 narration, listening mp3 + measurements only (no wav / stems;
                               # its cue sheet goes to mix/cue_sheet_dev.csv)

Outputs (mix/):
    ep01_mix_<tag>.wav (48 kHz 16-bit stereo, dithered) + .mp3 (256 kbps)
    ep01_preview90_<tag>.mp3   cold open + the storm turn, 90 s
    stems/ep01_<stem>_<tag>.flac   dialog, ambience, drones, sfx, music_placeholder (silent; slots in markers)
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
import subprocess
import sys
from pathlib import Path

import numpy as np
import pyloudnorm as pyln
import soundfile as sf
from scipy import signal
from scipy.ndimage import minimum_filter1d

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
STEMS = {"ambience": "ambience", "drone": "drones", "sfx": "sfx", "impact": "sfx", "radio": "sfx", "music": "music_placeholder"}


# ----------------------------------------------------------------------------- io
_cache = {}


def load(path):
    if path in _cache:
        return _cache[path]
    x, sr = sf.read(HERE / path, dtype="float32", always_2d=True)
    if x.shape[1] == 1:
        x = np.repeat(x, 2, 1)
    x = x[:, :2]
    if sr != SR:
        g = np.gcd(SR, sr)
        x = signal.resample_poly(x, SR // g, sr // g, axis=0).astype(np.float32)
    if "sfx/rec/" in path:  # downloaded recordings: level-match to the library (-23 LUFS), cap peaks
        L = pyln.Meter(SR).integrated_loudness(x.astype(np.float64))
        if np.isfinite(L):
            x = x * np.float32(10 ** ((-23.0 - L) / 20))
        pk = np.max(np.abs(x))
        if pk > 0.89:
            x *= np.float32(0.89 / pk)
        x = signal.sosfilt(signal.butter(2, 40, "highpass", fs=SR, output="sos"), x, axis=0).astype(np.float32)
    _cache[path] = x
    return x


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
    g1, gl = compressor_gain(x, ref + 4.0, 2.0, 150, 800, 400)
    x = x * g1
    g2, gc = compressor_gain(x, ref + 9.0, 4.0, 2, 60, 5)
    x = x * g2
    L = pyln.Meter(SR).integrated_loudness(np.stack([x, x], 1).astype(np.float64))
    x = x * np.float32(10 ** ((DIALOG_LUFS - L) / 20))
    x, gl3 = limiter(x[:, None], -3.5, release=0.08)  # dialogue peak limiter (master adds ~+2 dB)
    x = x[:, 0]
    L = DIALOG_LUFS + 0 * L
    DIALOG_STATS.update(dialog_limiter_max_gr_db=round(float(gl3), 1), speech_ref_dbfs=round(float(ref), 1), leveller_max_gr_db=round(float(gl.min()), 1),
                        compressor_max_gr_db=round(float(gc.min()), 1))
    return x


DIALOG_STATS = {}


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
    x = load(c["file"])
    off = int(float(c["file_offset_s"]) * SR) % len(x) if c["loop"] == "yes" else int(float(c["file_offset_s"]) * SR)
    n = e - s
    if c["loop"] == "yes":
        reps = int(np.ceil((off + n) / len(x))) + 1
        seg = np.concatenate([x] * reps)[off:off + n] if reps > 1 else x[off:off + n]
    else:
        seg = x[off:off + n]
        n = len(seg)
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
def main(argv):
    force_v1, dev, keep = "--v1" in argv, "--dev" in argv, "--keep-cues" in argv
    if keep:
        wav, rows, ver = timings.load(force_v1)
        tl = timings.Timeline(rows, timings.wav_seconds(wav))
        cue_rows = list(csv.DictReader(open(HERE / "cue_sheet.csv")))
    else:
        # dev / v1 runs never overwrite the real cue sheet
        out = HERE / "cue_sheet.csv" if not (dev or force_v1) else OUT / "cue_sheet_dev.csv"
        OUT.mkdir(exist_ok=True)
        cue_rows, tl, wav, ver = cuemod.build(force_v1, out)
    tag = ver + ("dev" if dev else "")
    OUT.mkdir(exist_ok=True)
    voice = load_narration(wav)
    n_total = int((tl.total + cuemod.TAIL) * SR)
    voice = np.concatenate([voice, np.zeros(max(0, n_total - len(voice)), np.float32)])[:n_total]
    duck, speech = duck_curve(voice)
    print(f"narration {ver}: {tl.total:.1f} s, mix {n_total / SR:.1f} s; speech frames {speech.mean() * 100:.0f} %")

    stems = {k: np.zeros((n_total, 2), np.float32) for k in ("ambience", "drones", "sfx")}
    for c in cue_rows:
        if c["layer"] == "music":
            continue
        seg, s = render_cue(c, n_total, duck)
        if seg is not None:
            stems[STEMS[c["layer"]]][s:s + len(seg)] += seg
    _cache.clear()

    mix = np.stack([voice, voice], 1)
    for k in stems:
        mix += stems[k]
    L0 = integrated(block_ms(mix))
    gain = 10 ** ((TARGET_LUFS - L0) / 20)
    mix *= np.float32(gain)
    for k in stems:
        stems[k] *= np.float32(gain)
    voice *= np.float32(gain)
    print(f"pre-master {L0:.2f} LUFS -> gain {20 * np.log10(gain):+.2f} dB")
    ceiling, red, makeup = TARGET_TP - 0.5, 0.0, 1.0
    for _ in range(8):
        lim, red = limiter(mix * np.float32(makeup), ceiling)
        tp = true_peak(lim)
        if tp > TARGET_TP:
            ceiling -= (tp - TARGET_TP) + 0.1
            continue
        L1 = integrated(block_ms(lim))
        if L1 >= TARGET_TP - 99 and abs(L1 - TARGET_LUFS) <= 0.1:
            break
        makeup *= 10 ** ((TARGET_LUFS - L1) / 20)  # limiting cost a little loudness: make it up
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
    bed = stems["ambience"] + stems["drones"] + stems["sfx"]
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
    for name in ("dialog", "ambience", "drones", "sfx"):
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
    # 90 s preview: cold open + the storm turn
    st_a = A("Then the storm arrived in full", "s", -4.0).resolve(tl)[0]
    co_end = A("Including Rob Hall himself", "e", 3.0).resolve(tl)[0]
    a = mix[: int(co_end * SR)]
    b = mix[int(st_a * SR): int(st_a * SR) + int((90 - co_end) * SR)]
    xf = int(1.0 * SR)
    w = np.linspace(0, 1, xf, dtype=np.float32)[:, None]
    prev = np.concatenate([a[:-xf], a[-xf:] * (1 - w) + b[:xf] * w, b[xf:]])
    pv = OUT / f"_preview_{tag}.wav"
    write_wav16(pv, prev)
    mp3(pv, OUT / f"ep01_preview90_{tag}.mp3")
    pv.unlink()
    if dev:
        mix_wav.unlink()
    else:
        sd = OUT / "stems"
        sd.mkdir(exist_ok=True)
        sf.write(sd / f"ep01_dialog_{tag}.flac", np.clip(np.stack([voice, voice], 1), -1, 1), SR, subtype="PCM_16")
        for k in ("ambience", "drones", "sfx"):
            sf.write(sd / f"ep01_{k}_{tag}.flac", np.clip(stems[k], -1, 1), SR, subtype="PCM_16")
        sf.write(sd / f"ep01_music_placeholder_{tag}.flac", np.zeros((n_total, 2), np.int16), SR, subtype="PCM_16")
    with open(OUT / f"markers_{tag}.csv", "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["timecode_30fps", "start_s", "end_s", "marker", "note"])
        for c in cue_rows:
            if c["layer"] == "music" or c["layer"] == "impact" or c["cue_id"] in ("K01", "K06", "K09", "R02", "R04", "RC10", "A10"):
                wr.writerow([tc(float(c["start_s"])), c["start_s"], c["end_s"], f"{c['cue_id']} {c['layer'].upper()}", c["why"] + (" | " + c["notes"] if c["notes"] else "")])
    report["outputs"] = sorted(str(p.relative_to(HERE)) for p in OUT.rglob(f"*{tag}*"))
    (OUT / f"measure_{tag}.json").write_text(json.dumps(report, indent=2))
    print(json.dumps({k: report[k] for k in ("mix", "stems", "under_speech", "silence_windows")}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
