"""Episode 04 mix: cue sheet + score + narration -> stems, M&E, full mix (-14 LUFS-I, <= -1 dBTP), previews, measurements.

    $PY mix.py                                   # rebuild cue_sheet.csv (cues.py) from the newest timeline, then mix (tag v1)
    $PY mix.py --narr v3 --tag v3                # timeline_en_v3.csv + ep04_en_v3.wav
    $PY mix.py --wav X.wav --timeline Y.csv      # any narration + its timeline
    $PY mix.py --keep-cues                       # use cue_sheet.csv as it is (hand edits survive; it must match the timeline)
    $PY mix.py --span 150 260 --tag t            # mix only a window (a local check on a small machine): preview/ only
    sbatch mix.slurm --narr v3 --tag v3          # Spartan (the full mix needs about 8 GB RAM)

Reuses episode 01's mix code by import (episodes/01-everest-1996/sound/mix.py, as episode 02 does): BS.1770 meters,
compressor gain, duck curve, render_cue, foley chain, carve, foley voice guard, music guard, look-ahead limiter, true
peak, mp3. Episode 02's narration chain, ducking numbers, gates and mastering loop are re-used below.

Signal flow
  narration wav (48 kHz mono) -> HPF 60 -> leveller 2:1 at ref+4 -> compressor 4:1 at ref+9 -> -16 LUFS -> limiter -3.5
  cues -> ambience / sfx (foley + sfx + stings) / music
    beds duck -10 dB under words; foley -4 dB + the 9 dB voice guard; sfx -6 dB
    music -10 dB (200 ms attack / 500 ms release) + a 20 dB voice guard (intelligibility first)
  gates G01-G04 (the black after the fall, the silence after the reveal, the Rewind's breath, the memorial):
    every stem AND the narration -> digital zero (3 ms ramps)
  sum -> one gain to -14 LUFS-I -> limiter, ceiling lowered until true peak <= -1 dBTP (4x oversampled)
Outputs
  BULK/mix/ep04_mix_<tag>.wav (48 kHz 24-bit, exactly programmeEnd long) + .mp3
  BULK/stems/ep04_{narration,music,sfx,ambience,ME}_<tag>.flac (24-bit; the stems sum to the mix before the master limiter)
    ME = music + sfx + ambience, ducked against the English voice (as episode 02). For a Hindi mix, run this script with
    --wav <hindi wav> (and its timeline when it is not timed to the English one): the ducking then follows the Hindi voice.
    No limiter on the ME: put -1 dBTP on the dub bus.
  preview/ep04_preview_<tag>*.mp3, markers_<tag>.csv, measure_<tag>.json (here)
"""
import csv
import ctypes
import importlib.util
import json
import os
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy import signal

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cues as cuemod  # noqa: E402
from narr04 import BULK, REPO, Timeline  # noqa: E402

EP01 = REPO / "episodes" / "01-everest-1996" / "sound"
# episode 01's mix.py imports its own `cues` and `timings` by name: load it with its folder first on the path, then put
# this episode's `cues` back (as episode 02 does)
_spec = importlib.util.spec_from_file_location("ep01_mix", EP01 / "mix.py")
sys.path.insert(0, str(EP01))
_ours = sys.modules.pop("cues")
m1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m1)
sys.modules["ep01_cues"] = sys.modules.pop("cues")
sys.modules["cues"] = _ours
sys.path.remove(str(EP01))

SR = 48000
FR = m1.FR
OUT_MIX, OUT_STEMS, PREV = BULK / "mix", BULK / "stems", HERE / "preview"
TARGET_LUFS, TARGET_TP = -14.0, -1.0
MUSIC_DUCK_DB, MUSIC_GUARD_DB = -10.0, 20.0
STEM_OF = {"ambience": "ambience", "foley": "sfx", "sting": "sfx", "sfx": "sfx", "music": "music"}
_win_ff = Path(r"E:\Arpan_yt_std\tools\third_party\voice_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe")
if os.environ.get("DA_FFMPEG"):
    m1.FF = os.environ["DA_FFMPEG"]
elif not Path(m1.FF).exists() and _win_ff.exists():
    m1.FF = str(_win_ff)
# episode 04's close-mic presets (same keys as episode 01's FOLEY_FX; lpf is applied in load())
m1.FOLEY_FX["bird"] = dict(hpf=300, eq=[(2000, 1.5, 0.9)], snap=0.0, ratio=1.5, bands=[(600, 3000)])
m1.FOLEY_FX["voices"] = dict(hpf=220, lpf=2600, eq=[(900, 2.0, 0.8)], snap=0.0, ratio=2.0, bands=[(300, 2000)])
FULL_MIX_GB = 7.0
STATS = {}


# ----------------------------------------------------------------------------- io
def free_gb():
    try:
        if os.name == "nt":
            class MS(ctypes.Structure):
                _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong), ("ullTotalPhys", ctypes.c_ulonglong),
                            ("ullAvailPhys", ctypes.c_ulonglong), ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                            ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong), ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
            ms = MS()
            ms.dwLength = ctypes.sizeof(MS)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(ms))
            return ms.ullAvailPhys / 2 ** 30
        for ln in open("/proc/meminfo"):
            if ln.startswith("MemAvailable"):
                return int(ln.split()[1]) / 2 ** 20
    except Exception:
        pass
    return float("inf")


_cache = {}


def load(f, fx=""):
    if (f, fx) in _cache:
        return _cache[(f, fx)]
    p = cuemod.path(f)
    if not p.exists():
        raise SystemExit(f"missing audio: {p}  (run make_sfx.py for gen/, music/compose_score.py for score/)")
    x, sr = sf.read(str(p), dtype="float32", always_2d=True)
    if x.shape[1] == 1:
        x = np.repeat(x, 2, 1)
    x = x[:, :2]
    if sr != SR:
        g = np.gcd(SR, sr)
        x = signal.resample_poly(x, SR // g, sr // g, axis=0).astype(np.float32)
    if fx:
        lp = m1.FOLEY_FX[fx].get("lpf")
        x = m1.foley_chain(x, fx)
        if lp:
            x = signal.sosfilt(signal.butter(4, lp, "lowpass", fs=SR, output="sos"), x, axis=0).astype(np.float32)
    _cache[(f, fx)] = x
    return x


def render_cue(c, n_total, duck):
    """Episode 01's render_cue with this episode's file roots; a pan on a cue without fx is an equal-power balance."""
    m1.load = load
    seg, s = m1.render_cue(c, n_total, duck)
    pan = float(c.get("pan") or 0)
    if seg is not None and pan and not c.get("fx"):
        th = (pan + 1) * np.pi / 4
        seg = seg * np.array([np.cos(th), np.sin(th)], np.float32) * np.float32(np.sqrt(2))
    return seg, s


def window_rows(rows, a, b):
    """The cue sheet re-timed to the window [a, b) (for --span): cues are cut at the edges, file offsets follow."""
    out = []
    for c in rows:
        s, e = float(c["start_s"]), float(c["end_s"])
        if e <= a or s >= b:
            continue
        c = dict(c)
        cut = max(0.0, a - s)
        if cut and c["layer"] != "gate":
            c["file_offset_s"] = f"{float(c['file_offset_s']) + cut * float(c.get('rate_start') or 1):.4f}"
            c["fade_in_s"] = f"{max(0.0, float(c['fade_in_s']) - cut):.3f}"
            c["gain_db"] = f"{float(c['gain_db']) + float(c['ramp_db']) * cut / max(1e-6, e - s):.3f}"
            c["ramp_db"] = f"{float(c['ramp_db']) * (e - max(s, a)) / max(1e-6, e - s):.3f}"
        c["start_s"], c["end_s"] = f"{max(s, a) - a:.4f}", f"{min(e, b) - a:.4f}"
        out.append(c)
    return out


# ----------------------------------------------------------------------------- narration
def narration_chain(x):
    x = signal.sosfilt(signal.butter(2, 60, "highpass", fs=SR, output="sos"), x).astype(np.float32)
    blk = 48
    nb = len(x) // blk
    r = 10 * np.log10((x[: nb * blk].reshape(nb, blk).astype(np.float64) ** 2).mean(1) + 1e-12)
    ref = float(np.median(r[r > -45]))
    g1, gl = m1.compressor_gain(x, ref + 4.0, 2.0, 150, 800, 400)
    x = x * g1
    g2, gc = m1.compressor_gain(x, ref + 9.0, 4.0, 2, 60, 5)
    x = x * g2
    L = m1.integrated(m1.block_ms(x[:, None]))
    x = x * np.float32(10 ** ((-16.0 - L) / 20))
    y, gl3 = m1.limiter(x[:, None], -3.5, release=0.08)
    STATS["dialog_chain"] = dict(speech_ref_dbfs=round(ref, 1), leveller_max_gr_db=round(float(gl.min()), 1),
                                 compressor_max_gr_db=round(float(gc.min()), 1), limiter_max_gr_db=round(float(gl3), 1))
    return y[:, 0].astype(np.float32)


def load_narration(wav):
    x, sr = sf.read(str(wav), dtype="float32", always_2d=True)
    x = x.mean(1)
    if sr != SR:
        g = np.gcd(SR, sr)
        x = signal.resample_poly(x, SR // g, sr // g).astype(np.float32)
    return narration_chain(x)


def gate_curve(n, rows):
    g = np.ones(n, np.float32)
    r = int(0.003 * SR)
    for c in rows:
        a, b = int(float(c["start_s"]) * SR), int(float(c["end_s"]) * SR)
        g[a:b] = 0.0
        g[max(0, a - r):a] = np.minimum(g[max(0, a - r):a], np.linspace(1, 0, a - max(0, a - r)))
        g[b:b + r] = np.minimum(g[b:b + r], np.linspace(0, 1, len(g[b:b + r])))
    return g


def momentary(x):
    return m1.lufs_windows(m1.block_ms(x if x.ndim == 2 else x[:, None]), 4)


# ----------------------------------------------------------------------------- main
def main(argv):
    tag = argv[argv.index("--tag") + 1] if "--tag" in argv else "v1"
    span = (float(argv[argv.index("--span") + 1]), float(argv[argv.index("--span") + 2])) if "--span" in argv else None
    if "--keep-cues" in argv:
        rows = list(csv.DictReader(open(HERE / "cue_sheet.csv", encoding="utf-8")))
        tl = Timeline(argv=argv)
        keys = json.loads((HERE / "key_times.json").read_text(encoding="utf-8"))
    else:
        rows, tl, keys = cuemod.build(argv=argv)
    for w in tl.warnings:
        print("WARNING:", w)
    if tl.wav is None or not tl.wav.exists():
        raise SystemExit(f"narration wav not found for {tl.path.name}: pass --wav")
    end = float(keys["END"])
    a0, a1 = span if span else (0.0, end)
    a1 = min(a1, end)
    need = FULL_MIX_GB * (a1 - a0) / end
    if free_gb() < need and "--force" not in argv:
        raise SystemExit(f"about {need:.1f} GB RAM needed, {free_gb():.1f} GB free: use --span A B for a window, "
                         f"sbatch mix.slurm on Spartan, or --force")
    if span:
        rows = window_rows(rows, a0, a1)
    for d in (OUT_MIX, OUT_STEMS, PREV):
        d.mkdir(parents=True, exist_ok=True)
    n_total = int(round((a1 - a0) * SR))   # full mix: = edit/edl.json programmeEnd (Episode04's length)
    narr = load_narration(tl.wav)[int(a0 * SR):]
    narr = np.concatenate([narr, np.zeros(max(0, n_total - len(narr)), np.float32)])[:n_total]
    duck, speech = m1.duck_curve(narr)
    print(f"narration {tl.total:.2f} s ({tl.wav.name}), mix {a0:.2f}-{a1:.2f} s ({n_total / SR:.2f} s), speech {speech.mean() * 100:.0f} %")

    stems = {k: np.zeros((n_total, 2), np.float32) for k in ("ambience", "sfx", "music")}
    foley = np.zeros((n_total, 2), np.float32)
    spans = []
    mduck = m1.music_duck_curve(speech, 0.2, 0.5)
    for c in rows:
        if c["layer"] == "gate":
            continue
        if c["layer"] == "music":
            c = dict(c, duck_db="0")
            seg, s = render_cue(c, n_total, duck)
            if seg is None:
                continue
            t = (s + np.arange(len(seg))) / SR * FR
            seg = seg * (10 ** (MUSIC_DUCK_DB * np.interp(t, np.arange(len(mduck)), mduck) / 20)).astype(np.float32)[:, None]
            stems["music"][s:s + len(seg)] += seg
            continue
        seg, s = render_cue(c, n_total, duck)
        if seg is None:
            continue
        if c["layer"] == "foley":
            foley[s:s + len(seg)] += seg
            if c.get("fx"):
                spans.append((c, s, seg))
        else:
            stems[STEM_OF[c["layer"]]][s:s + len(seg)] += seg
    _cache.clear()
    stems["drones"] = np.zeros((n_total, 2), np.float32)      # carve() expects it
    m1.carve(stems, spans)
    del stems["drones"], spans
    guard = m1.voice_guard(foley, narr, speech)
    foley, foley_gr = m1.limiter(foley, -8.0, release=0.08)
    stems["sfx"] += foley
    del foley
    mguard = m1.music_guard(stems["music"], narr, speech, MUSIC_GUARD_DB)
    g = gate_curve(n_total, [c for c in rows if c["layer"] == "gate"])
    for k in stems:
        stems[k] *= g[:, None]
    narr *= g
    print(f"foley guard {guard:.1f} dB, music guard {mguard:.1f} dB")

    mix = np.stack([narr, narr], 1) + stems["ambience"] + stems["sfx"] + stems["music"]
    if span and "--premaster" in argv:
        # Small-machine full mix: write this window un-mastered; master_parts.py joins the windows and masters once.
        # Cut windows in narration pauses / gates so stateful processing (limiters, ducking) meets no sound at the seam.
        parts = BULK / "mix" / "parts"
        parts.mkdir(parents=True, exist_ok=True)
        stem_id = f"{tag}_{a0:08.2f}"
        sf.write(str(parts / f"mix_{stem_id}.wav"), mix, SR, subtype="FLOAT")
        sf.write(str(parts / f"me_{stem_id}.wav"), stems["music"] + stems["sfx"] + stems["ambience"], SR, subtype="FLOAT")
        print(f"pre-master part {a0:.2f}-{a1:.2f} s -> {parts}")
        return
    L0 = m1.integrated(m1.block_ms(mix))
    gain = 10 ** ((TARGET_LUFS - L0) / 20)
    mix *= np.float32(gain)
    ceiling, makeup = TARGET_TP - 0.5, 1.0
    for _ in range(10):
        lim, red = m1.limiter(mix * np.float32(makeup), ceiling)
        tp = m1.true_peak(lim)
        if tp > TARGET_TP:
            ceiling -= (tp - TARGET_TP) + 0.1
            continue
        L1 = m1.integrated(m1.block_ms(lim))
        if abs(L1 - TARGET_LUFS) <= 0.05:
            break
        makeup *= 10 ** ((TARGET_LUFS - L1) / 20)
    mix = lim
    del lim
    gt = np.float32(gain * makeup)
    for k in stems:
        stems[k] *= gt
    narr *= gt
    print(f"pre-master {L0:.2f} LUFS, gain {20 * np.log10(gain * makeup):+.2f} dB, ceiling {ceiling:.2f}, GR {red:.1f} dB -> {L1:.2f} LUFS, {tp:.2f} dBTP")

    # ------------------------------------------------------------------ measurements
    rep = dict(tag=tag, narration=str(tl.wav), timeline=str(tl.path), edl_in_step=tl.edl_ok, warnings=tl.warnings,
               span_s=[a0, a1], mix_seconds=round(n_total / SR, 3), programme_end_s=end,
               mix=dict(lufs_i=round(L1, 2), true_peak_dbtp=round(tp, 2), limiter_ceiling_dbfs=round(ceiling, 2),
                        limiter_max_gr_db=round(float(red), 2), master_gain_db=round(20 * np.log10(gain * makeup), 2),
                        clipped_samples=int(np.sum(np.abs(mix) >= 0.9999))),
               dialog=STATS, guards=dict(foley_voice_guard_max_cut_db=round(guard, 1), foley_bus_limiter_gr_db=round(float(foley_gr), 1),
                                         music_voice_guard_max_cut_db=round(mguard, 1), music_duck_db=MUSIC_DUCK_DB, music_guard_db=MUSIC_GUARD_DB),
               stems={}, sections={}, windows={})
    me = stems["music"] + stems["sfx"] + stems["ambience"]
    for name, x in (("narration", narr[:, None]), ("music", stems["music"]), ("sfx", stems["sfx"]), ("ambience", stems["ambience"]), ("ME", me)):
        b = m1.block_ms(x)
        rep["stems"][name] = dict(lufs_i=round(float(m1.integrated(b)), 2), true_peak_dbtp=round(float(m1.true_peak(x)), 2),
                                  max_short_term=round(float(np.max(m1.lufs_windows(b, 30))), 2))
    mv, mm, mo = momentary(narr), momentary(stems["music"]), momentary(me)
    bp = signal.butter(4, [1000, 4000], "bandpass", fs=SR, output="sos")      # the consonant band
    mvb = momentary(signal.sosfilt(bp, narr).astype(np.float32))
    mmb = momentary(signal.sosfilt(bp, stems["music"].mean(1)).astype(np.float32))
    nb = len(mv)
    sp_blk = np.interp(np.arange(nb + 3) / 10 * FR, np.arange(len(speech)), speech.astype(float)) > 0.5
    cs = np.concatenate([[0], np.cumsum(sp_blk)])
    frac4 = (cs[4:] - cs[:-4])[:nb] / 4
    vsel = (frac4 >= 1) & np.isfinite(mv) & (mv > -40)
    vmed = float(np.median(mv[vsel])) if vsel.any() else -20.0
    st = lambda d: dict(median=round(float(np.median(d)), 1), p10_closest=round(float(np.percentile(d, 10)), 1), min=round(float(d.min()), 1))
    for sec, a, b in tl.section_spans():
        a, b = max(a, a0) - a0, min(b, a1) - a0
        if b - a < 1.0:
            continue
        sel = np.zeros(nb, bool)
        sel[int(a * 10):max(int(a * 10) + 1, int(b * 10) - 3)] = True
        w = sel & (frac4 >= 1.0) & np.isfinite(mv) & (mv >= vmed - 6.0)
        d_m, d_o, d_b = (mv - mm)[w & (mm > -70)], (mv - mo)[w & (mo > -70)], (mvb - mmb)[w & (mmb > -80)]
        rep["sections"][sec] = dict(span_s=[round(a + a0, 1), round(b + a0, 1)], music_present_pct=round(100 * float(np.mean(mm[sel] > -60))),
                                    speech_to_music_db=st(d_m) if len(d_m) > 3 else "no music under words",
                                    speech_to_all_other_db=st(d_o) if len(d_o) > 3 else None,
                                    speech_to_music_1_4kHz_db=st(d_b) if len(d_b) > 3 else "no music under words", windows=int(w.sum()))
    allw = (frac4 >= 1.0) & np.isfinite(mv) & (mv >= vmed - 6.0)
    d_all, d_allb = (mv - mm)[allw & (mm > -70)], (mvb - mmb)[allw & (mmb > -80)]
    if len(d_all) > 3:
        rep["speech_to_music_while_a_word_sounds_db"] = dict(st(d_all), p5=round(float(np.percentile(d_all, 5)), 1), windows=int(len(d_all)),
                                                             definition=f"400 ms windows fully inside speech, voice within 6 dB of its median ({vmed:.1f} LUFS-M)")
    if len(d_allb) > 3:
        rep["speech_to_music_1_4kHz_while_a_word_sounds_db"] = dict(st(d_allb), p5=round(float(np.percentile(d_allb, 5)), 1), windows=int(len(d_allb)))

    T = lambda lid, e="s", o=0.0: tl.by_id[lid]["start" if e == "s" else "end"] + o

    def win(name, a, b, music_check=False):
        a, b = max(a, a0) - a0, min(b, a1) - a0
        if b - a <= 0.01:
            return
        i0, i1 = int(a * SR), int(b * SR)
        x = mix[i0:i1]
        pk = float(np.max(np.abs(x))) if len(x) else 0.0
        mm_ = momentary(x)
        rep["windows"][name] = dict(start_s=round(a + a0, 3), end_s=round(b + a0, 3), mix_peak=("digital silence" if pk == 0 else round(20 * np.log10(pk), 1)),
                                    mix_momentary_max_lufs=round(float(np.max(mm_)), 1) if len(mm_) and np.isfinite(np.max(mm_)) else None)
        if music_check:
            mpk = float(np.max(np.abs(stems["music"][i0:i1])))
            rep["windows"][name]["music_stem_peak"] = "digital silence" if mpk == 0 else round(20 * np.log10(mpk), 1)
    for c in rows:
        if c["layer"] == "gate":
            s, e = float(c["start_s"]) + a0, float(c["end_s"]) + a0
            win(f"{c['cue_id']} gate: {c['why'][:60]}", s + 0.004, e - 0.004)
    win("cold open storm (no music)", 0.0, keys["COLD_CUT"], True)
    win("the fall: break-up -> black (no music)", keys["BREAK"], keys["DARK"], True)
    win("planes passing (t05-t08)", keys["PLANES"] - 1.0, T("t08", "e", 0.6), True)
    win("the hoatzin call (h01b-h02)", keys["CALL"] - 0.5, T("h02", "e", 1.5))
    win("voices in the rain (w03-w05)", T("w03", "s"), T("w05", "e"), True)
    win("the Rewind (#101)", keys["LAND"] - 4.6, keys["LAND"] + 1.0)
    win("close + memorial (no music)", keys["LAND"], keys["MEMORIAL_END"], True)
    bed = stems["sfx"] + stems["ambience"]
    st_bed = m1.lufs_windows(m1.block_ms(bed), 30)
    frac30 = (cs[30:] - cs[:-30])[:len(st_bed)] / 30
    sel30 = np.where(frac30 >= 0.7, st_bed, -np.inf)
    if np.isfinite(sel30).any():
        i30 = int(np.argmax(sel30))
        rep["beds_under_speech_max_short_term_lufs"] = dict(max=round(float(sel30[i30]), 2), window_s=[a0 + i30 / 10, a0 + i30 / 10 + 3],
                                                           p95=round(float(np.percentile(st_bed[frac30 >= 0.7], 95)), 2), rule="<= -20 LUFS-S (episode 01)")
    del bed

    # ------------------------------------------------------------------ write
    if span:
        name = f"ep04_span_{int(a0)}_{int(a1)}_{tag}"
        wav = PREV / f"{name}.wav"
        sf.write(wav, np.clip(mix, -1, 1), SR, subtype="PCM_24")
        m1.mp3(wav, PREV / f"{name}.mp3")
        rep["outputs"] = [str(wav), str(PREV / f"{name}.mp3")]
        rep["note"] = "a window only: the loudness is normalised over the window, not the programme"
        (HERE / f"measure_{name}.json").write_text(json.dumps(rep, indent=1), encoding="utf-8")
        print(json.dumps({k: rep.get(k) for k in ("mix", "windows", "speech_to_music_while_a_word_sounds_db", "beds_under_speech_max_short_term_lufs")}, indent=1))
        return
    wav = OUT_MIX / f"ep04_mix_{tag}.wav"
    sf.write(wav, np.clip(mix, -1, 1), SR, subtype="PCM_24")
    m1.mp3(wav, OUT_MIX / f"ep04_mix_{tag}.mp3")
    out = {"narration": None, "music": stems["music"], "sfx": stems["sfx"], "ambience": stems["ambience"], "ME": me}
    for k, x in out.items():
        sf.write(OUT_STEMS / f"ep04_{k}_{tag}.flac", np.clip(np.stack([narr, narr], 1) if x is None else x, -1, 1), SR, subtype="PCM_24")
    P = [("1_cold_open_title", [(0.0, T("p03", "e", 6.0))]),
         ("2_flight_fall_wake", [(T("s18", "s", -1.5), T("f07", "e", 3.0))]),
         ("3_planes_and_the_bird", [(T("t05", "s", -2.0), T("t08", "e", 1.0)), (T("h01", "s", -1.5), T("h03", "s", 1.0))]),
         ("4_voices_in_the_rain", [(T("w03", "s", -3.0), T("w07", "e", 2.0))]),
         ("5_reveal_rewind_memorial", [(T("a10", "s", -2.0), T("a13", "s", 3.0)), (keys["LAND"] - 8.0, min(end, T(tl.rows[-1]["id"], "e", 4.0)))])]
    xf = int(0.8 * SR)
    wv = np.linspace(0, 1, xf, dtype=np.float32)[:, None]
    allp = []
    rep["previews"] = {}
    for name, segs in P:
        prev = None
        for a, b in segs:
            seg = mix[int(a * SR):int(b * SR)]
            prev = seg.copy() if prev is None else np.concatenate([prev[:-xf], prev[-xf:] * (1 - wv) + seg[:xf] * wv, seg[xf:]])
        tmp = OUT_MIX / f"_prev_{name}.wav"
        sf.write(tmp, prev, SR, subtype="PCM_24")
        m1.mp3(tmp, PREV / f"ep04_preview_{tag}_{name}.mp3")
        tmp.unlink()
        rep["previews"][name] = dict(seconds=round(len(prev) / SR, 1), source_spans=[[round(a, 2), round(b, 2)] for a, b in segs])
        allp += [prev, np.zeros((int(1.5 * SR), 2), np.float32)]
    tmp = OUT_MIX / "_prev_all.wav"
    sf.write(tmp, np.concatenate(allp[:-1]), SR, subtype="PCM_24")
    m1.mp3(tmp, PREV / f"ep04_preview_{tag}.mp3")
    tmp.unlink()
    with open(HERE / f"markers_{tag}.csv", "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(["timecode_30fps", "start_s", "end_s", "cue", "sync", "note"])
        for c in rows:
            if c["layer"] in ("music", "gate", "sting") or c["cue_id"] in ("SX08", "SX09", "SX10", "SX12", "FL08", "FL15", "FL17", "SX20"):
                wr.writerow([m1.tc(float(c["start_s"])), c["start_s"], c["end_s"], f"{c['cue_id']} {c['layer'].upper()}", c["sync"], c["why"]])
    rep["outputs"] = [str(wav), str(OUT_MIX / f"ep04_mix_{tag}.mp3")] + [str(OUT_STEMS / f"ep04_{k}_{tag}.flac") for k in out] + \
        [str(p) for p in sorted(PREV.glob(f"ep04_preview_{tag}*.mp3"))]
    (HERE / f"measure_{tag}.json").write_text(json.dumps(rep, indent=1), encoding="utf-8")
    print(json.dumps({k: rep.get(k) for k in ("mix", "stems", "windows", "speech_to_music_while_a_word_sounds_db",
                                               "speech_to_music_1_4kHz_while_a_word_sounds_db", "beds_under_speech_max_short_term_lufs")}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
