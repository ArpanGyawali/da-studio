"""Episode 02 mix: cue sheet + score + narration master -> stems, M&E, full mix (-14 LUFS, <= -1 dBTP), previews,
measurements.  Runs on a compute node (about 8 GB RAM): sbatch mix.slurm [args]

    $PY mix.py                  # rebuild cue_sheet.csv from cues.py, then mix (tag v1)
    $PY mix.py --keep-cues      # use cue_sheet.csv as it is (hand edits survive)
    $PY mix.py --tag v2

Reuses episode 01's mix code where it can (episodes/01-everest-1996/sound/mix.py, imported, not copied): the
dialogue chain's compressor, ducking curves, foley chain, carve, voice guard, music guard, BS.1770 meters, the
look-ahead limiter and the true-peak check.

Signal flow
  narration master (24 kHz mono, narration + her WEF clips + -60 dBFS room bed) -> 48 kHz -> split by the
  timeline's WEF rows:
    narration -> HPF 60 -> leveller 2:1 -> compressor 4:1 -> -16 LUFS -> peak limiter   (episode 01's chain)
    her WEF clips -> ARCHIVE treatment: band-limit 170 Hz-6 kHz, +2 dB at 1.6 kHz, a touch of saturation, a small
                  room (RT60 0.5 s, 20 % wet), a faint hiss bed inside each clip -> 1.5 dB under the narration
  voice = narration + WEF (sidechain for every duck and guard)
  cues -> ambience / sfx (foley, radio, stings, pulse, rumble) / music; beds duck -12 dB, foley -4 dB + 9 dB voice
  guard, music -10 dB (200 ms attack, 500 ms release) + 20 dB voice guard (intelligibility first)
  gates (G01 signal-drop dropout, G02 the fall's HOLD): every stem and the narration bed -> digital zero
  sum -> one gain to -14 LUFS-I -> limiter (ceiling lowered until true peak <= -1 dBTP, 4x oversampled)
Outputs: BULK/mix/ep02_mix_<tag>.wav (48 kHz 24-bit) + .mp3; BULK/stems/ep02_{narration,wef,music,sfx,ambience}_<tag>.flac
and ep02_ME_<tag>.flac (music + effects, no narration, no WEF) + ep02_ME_wef_<tag>.flac (M&E + her archive voice);
preview/ep02_preview_<tag>.mp3 (+ the three passages); markers_<tag>.csv and measure_<tag>.json here.
"""
import csv
import importlib.util
import json
import subprocess
import sys
import zlib
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy import signal

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cues as cuemod  # noqa: E402
import narr02  # noqa: E402
from narr02 import Timeline  # noqa: E402

# episode 01's mix.py imports its own `cues` and `timings` by name: load it with its folder first on the path,
# then put this episode's `cues` back
_spec = importlib.util.spec_from_file_location("ep01_mix", cuemod.EP01 / "mix.py")
sys.path.insert(0, str(cuemod.EP01))
_ours = sys.modules.pop("cues")
m1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m1)
sys.modules["ep01_cues"] = sys.modules.pop("cues")
sys.modules["cues"] = _ours
sys.path.remove(str(cuemod.EP01))

SR = 48000
FR = m1.FR
BULK = cuemod.BULK
OUT_MIX, OUT_STEMS, PREV = BULK / "mix", BULK / "stems", HERE / "preview"
TARGET_LUFS, TARGET_TP = -14.0, -1.0
MUSIC_DUCK_DB, MUSIC_GUARD_DB = -10.0, 20.0
STEM_OF = {"ambience": "ambience", "foley": "sfx", "radio": "sfx", "sting": "sfx", "sfx": "sfx", "music": "music"}
m1.FOLEY_FX["heli_far"] = dict(hpf=60, lpf=1800, eq=[(110, 2.0, 0.9)], snap=0.0, ratio=2.0, bands=[(60, 200), (700, 1800)])


# ----------------------------------------------------------------------------- io
_cache = {}


def load(f, fx=""):
    if (f, fx) in _cache:
        return _cache[(f, fx)]
    x, sr = sf.read(str(cuemod.path(f)), dtype="float32", always_2d=True)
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
    elif f.startswith("rec/"):
        L = m1.integrated(m1.block_ms(x))
        if np.isfinite(L):
            x = x * np.float32(10 ** ((-23.0 - L) / 20))
        x = signal.sosfilt(signal.butter(2, 40, "highpass", fs=SR, output="sos"), x, axis=0).astype(np.float32)
    _cache[(f, fx)] = x
    return x


def render_cue(c, n_total, duck):
    """Episode 01's render_cue with this episode's file roots."""
    m1.load = load
    return m1.render_cue(c, n_total, duck)


# ----------------------------------------------------------------------------- dialogue
def split_master(tl):
    x, sr = sf.read(str(tl.wav), dtype="float32", always_2d=True)
    x = x.mean(1)
    if sr != SR:
        g = np.gcd(SR, sr)
        x = signal.resample_poly(x, SR // g, sr // g).astype(np.float32)
    m = np.zeros(len(x), np.float32)
    rows = tl.rows
    for i, r in enumerate(rows):
        if not r["wef"]:
            continue
        prev_end = rows[i - 1]["end"] if i else 0.0
        nxt = rows[i + 1]["start"] if i + 1 < len(rows) else len(x) / SR
        a = max(r["start"] - 0.3, (prev_end + r["start"]) / 2)
        b = min(r["end"] + 0.4, (r["end"] + nxt) / 2)
        m[int(a * SR):int(b * SR)] = 1.0
    k = int(0.02 * SR)
    m = np.convolve(m, np.ones(k) / k, "same").astype(np.float32)
    return x * (1 - m), x * m, m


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
    return y[:, 0]


def archive_chain(w, mask, narr_lufs=-16.0):
    """Her WEF voice as the past: band-limited, a little saturated, in a small room, with a faint hiss bed."""
    rng = np.random.default_rng(2018)
    y = w.astype(np.float64)
    y = signal.sosfilt(signal.butter(4, 170, "highpass", fs=SR, output="sos"), y)
    y = signal.sosfilt(signal.butter(4, 6000, "lowpass", fs=SR, output="sos"), y)
    b, a = m1.peaking(1600, 2.0, 0.9)
    y = signal.lfilter(b, a, y)
    pk = np.max(np.abs(y)) + 1e-9
    y = np.tanh(1.6 * y / pk) / np.tanh(1.6) * pk
    n_ir = int(0.6 * SR)
    t = np.arange(n_ir) / SR
    ir = rng.standard_normal(n_ir) * np.exp(-6.9 * t / 0.5)
    ir = signal.sosfilt(signal.butter(2, 3500, "lowpass", fs=SR, output="sos"), ir)
    ir = np.concatenate([np.zeros(int(0.008 * SR)), ir])
    ir /= np.sqrt(np.sum(ir ** 2))
    wet = signal.fftconvolve(y, ir)[: len(y)]
    y = y + 0.32 * wet
    act = y[mask > 0.5]
    L = m1.integrated(m1.block_ms(act[:, None])) if len(act) else -70
    y *= 10 ** ((narr_lufs - 1.5 - L) / 20)
    hiss = signal.sosfilt(signal.butter(2, [400, 7000], "bandpass", fs=SR, output="sos"), rng.standard_normal(len(y)))
    hiss *= 10 ** (-60 / 20) / (np.std(hiss) + 1e-12)
    y = y + hiss * mask
    y = m1.limiter(y.astype(np.float32)[:, None], -4.0, release=0.08)[0][:, 0]
    STATS["wef_archive"] = dict(band="170 Hz - 6 kHz (24 dB/oct)", presence="+2 dB at 1.6 kHz", saturation="tanh drive 1.6",
                                room="RT60 0.5 s, 32 % wet", hiss="-60 dBFS RMS inside the clips", level_vs_narration_db=-1.5)
    return y.astype(np.float32)


STATS = {}


# ----------------------------------------------------------------------------- main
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


def main(argv):
    tag = argv[argv.index("--tag") + 1] if "--tag" in argv else "v1"
    if "--keep-cues" in argv:
        rows = list(csv.DictReader(open(HERE / "cue_sheet.csv")))
        tl = Timeline()
        keys = json.loads((HERE / "key_times.json").read_text())
    else:
        rows, tl, keys = cuemod.build()
    for d in (OUT_MIX, OUT_STEMS, PREV):
        d.mkdir(parents=True, exist_ok=True)
    n_total = int(round(keys["END"] * SR))   # = edit/edl.json programmeEnd when the EDL exists
    narr, wef, wmask = split_master(tl)
    pad = lambda a: np.concatenate([a, np.zeros(max(0, n_total - len(a)), np.float32)])[:n_total]
    narr, wef, wmask = pad(narration_chain(narr)), pad(wef), pad(wmask)
    wef = archive_chain(wef, wmask)
    voice = narr + wef
    duck, speech = m1.duck_curve(voice)
    print(f"master {tl.total:.2f} s, mix {n_total / SR:.2f} s, speech {speech.mean() * 100:.0f} %")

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
            spans.append((c, s, seg))
        else:
            stems[STEM_OF[c["layer"]]][s:s + len(seg)] += seg
    _cache.clear()
    stems["drones"] = np.zeros((n_total, 2), np.float32)      # carve() expects it
    m1.carve(stems, spans)
    del stems["drones"], spans
    guard = m1.voice_guard(foley, voice, speech)
    foley, foley_gr = m1.limiter(foley, -8.0, release=0.08)
    stems["sfx"] += foley
    del foley
    mguard = m1.music_guard(stems["music"], voice, speech, MUSIC_GUARD_DB)
    g = gate_curve(n_total, [c for c in rows if c["layer"] == "gate"])
    for k in stems:
        stems[k] *= g[:, None]
    narr *= g
    wef *= g
    voice = narr + wef
    print(f"foley guard {guard:.1f} dB, music guard {mguard:.1f} dB")

    mix = np.stack([voice, voice], 1) + stems["ambience"] + stems["sfx"] + stems["music"]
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
    wef *= gt
    print(f"pre-master {L0:.2f} LUFS, gain {20 * np.log10(gain * makeup):+.2f} dB, ceiling {ceiling:.2f}, GR {red:.1f} dB -> {L1:.2f} LUFS, {tp:.2f} dBTP")

    # ------------------------------------------------------------------ measurements
    rep = dict(tag=tag, narration=str(tl.wav), timeline=str(narr02.TIMELINE), mix_seconds=round(n_total / SR, 3),
               mix=dict(lufs_i=round(L1, 2), true_peak_dbtp=round(tp, 2), limiter_ceiling_dbfs=round(ceiling, 2),
                        limiter_max_gr_db=round(float(red), 2), master_gain_db=round(20 * np.log10(gain * makeup), 2),
                        clipped_samples=int(np.sum(np.abs(mix) >= 0.9999))),
               dialog=STATS, guards=dict(foley_voice_guard_max_cut_db=round(guard, 1), foley_bus_limiter_gr_db=round(float(foley_gr), 1),
                                         music_voice_guard_max_cut_db=round(mguard, 1), music_duck_db=MUSIC_DUCK_DB, music_guard_db=MUSIC_GUARD_DB),
               stems={}, sections={}, windows={})
    me = stems["music"] + stems["sfx"] + stems["ambience"]
    for name, x in (("narration", narr[:, None]), ("wef", wef[:, None]), ("music", stems["music"]), ("sfx", stems["sfx"]),
                    ("ambience", stems["ambience"]), ("ME", me)):
        b = m1.block_ms(x)
        rep["stems"][name] = dict(lufs_i=round(float(m1.integrated(b)), 2), true_peak_dbtp=round(float(m1.true_peak(x)), 2),
                                  max_short_term=round(float(np.max(m1.lufs_windows(b, 30))), 2))
    mv, mm, mo = momentary(voice), momentary(stems["music"]), momentary(me)
    # v3: the intelligibility band. Voice vs music, both band-passed 1-4 kHz (consonants), same 400 ms windows.
    bp = signal.butter(4, [1000, 4000], "bandpass", fs=SR, output="sos")
    mvb = momentary(signal.sosfilt(bp, voice).astype(np.float32))
    mmb = momentary(signal.sosfilt(bp, stems["music"].mean(1)).astype(np.float32))
    mob = momentary(signal.sosfilt(bp, me.mean(1)).astype(np.float32))
    nb = len(mv)
    sp_blk = np.interp(np.arange(nb + 3) / 10 * FR, np.arange(len(speech)), speech.astype(float)) > 0.5
    cs = np.concatenate([[0], np.cumsum(sp_blk)])
    frac4 = (cs[4:] - cs[:-4])[:nb] / 4
    vmed = float(np.median(mv[(frac4 >= 1) & np.isfinite(mv) & (mv > -40)]))
    for sec, a, b in tl.section_spans():
        sel = np.zeros(nb, bool)
        sel[int(a * 10):max(int(a * 10) + 1, int(b * 10) - 3)] = True
        w = sel & (frac4 >= 1.0) & np.isfinite(mv) & (mv >= vmed - 6.0)
        d_m = (mv - mm)[w & (mm > -70)]
        d_o = (mv - mo)[w & (mo > -70)]
        d_b = (mvb - mmb)[w & (mmb > -80)]
        d_bo = (mvb - mob)[w & (mob > -80)]
        music_frac = float(np.mean(mm[sel] > -60)) if sel.any() else 0.0
        rep["sections"][sec] = dict(
            span_s=[round(a, 1), round(b, 1)], music_present_pct=round(100 * music_frac),
            speech_to_music_db=dict(median=round(float(np.median(d_m)), 1), p10_closest=round(float(np.percentile(d_m, 10)), 1),
                                    min=round(float(d_m.min()), 1)) if len(d_m) > 3 else "no music under words",
            speech_to_all_other_db=dict(median=round(float(np.median(d_o)), 1), p10_closest=round(float(np.percentile(d_o, 10)), 1),
                                        min=round(float(d_o.min()), 1)) if len(d_o) > 3 else None,
            speech_to_music_1_4kHz_db=dict(median=round(float(np.median(d_b)), 1), p10_closest=round(float(np.percentile(d_b, 10)), 1),
                                           min=round(float(d_b.min()), 1)) if len(d_b) > 3 else "no music under words",
            speech_to_all_other_1_4kHz_db=dict(median=round(float(np.median(d_bo)), 1), p10_closest=round(float(np.percentile(d_bo, 10)), 1))
            if len(d_bo) > 3 else None,
            windows=int(w.sum()))
    allw = (frac4 >= 1.0) & np.isfinite(mv) & (mv >= vmed - 6.0)
    d_all = (mv - mm)[allw & (mm > -70)]
    d_allb = (mvb - mmb)[allw & (mmb > -80)]
    rep["speech_to_music_1_4kHz_while_a_word_sounds_db"] = dict(median=round(float(np.median(d_allb)), 1), p5=round(float(np.percentile(d_allb, 5)), 1),
                                                                min=round(float(d_allb.min()), 1), windows=int(len(d_allb)))
    rep["speech_to_music_while_a_word_sounds_db"] = dict(median=round(float(np.median(d_all)), 1), p5=round(float(np.percentile(d_all, 5)), 1),
                                                         min=round(float(d_all.min()), 1), windows=int(len(d_all)),
                                                         definition=f"400 ms windows fully inside speech with the voice within 6 dB of its median ({vmed:.1f} LUFS-M)")

    def win(name, a, b, what="mix"):
        x = mix[int(a * SR):int(b * SR)]
        pk = float(np.max(np.abs(x))) if len(x) else 0.0
        mm_ = momentary(x)
        rep["windows"][name] = dict(start_s=round(a, 3), end_s=round(b, 3), mix_peak=("digital silence" if pk == 0 else round(20 * np.log10(pk), 1)),
                                    mix_momentary_max_lufs=round(float(np.max(mm_)), 1) if len(mm_) and np.isfinite(np.max(mm_)) else None)
    win("THE FALL: speck -> end of HOLD (G02)", keys["SPECK"] + 0.004, keys["HOLD_END"] - 0.004)
    win("signal-drop dropout (G01)", keys["SD"] + 0.424, keys["SD"] + 0.946)
    win("room tone under Morrison's words (f01-f06)", tl.by_id["f01"]["start"], tl.by_id["f06"]["end"])
    rep["windows"]["room tone under Morrison's words (f01-f06)"]["music_stem_peak"] = (
        "digital silence" if not np.any(stems["music"][int(tl.by_id["f01"]["start"] * SR):int(tl.by_id["f06"]["end"] * SR)]) else "MUSIC PRESENT")
    win("BEAT after 'Anup is unconscious.'", tl.by_id["a11"]["end"] + 0.15, tl.by_id["a12"]["start"] - 0.1)
    win("her last WEF line (no music)", tl.by_id["o09"]["start"], tl.by_id["o09"]["end"])
    o9 = (int(tl.by_id["o09"]["start"] * SR), int(tl.by_id["o09"]["end"] * SR))
    rep["windows"]["her last WEF line (no music)"]["music_stem_peak"] = ("digital silence" if not np.any(stems["music"][o9[0]:o9[1]])
                                                                          else round(20 * np.log10(np.max(np.abs(stems["music"][o9[0]:o9[1]]))), 1))
    bed = stems["sfx"] + stems["ambience"]
    st_bed = m1.lufs_windows(m1.block_ms(bed), 30)
    frac30 = (cs[30:] - cs[:-30])[:len(st_bed)] / 30
    sel30 = np.where(frac30 >= 0.7, st_bed, -np.inf)
    i30 = int(np.argmax(sel30))
    rep["beds_under_speech_max_short_term_lufs"] = dict(max=round(float(sel30[i30]), 2), window_s=[i30 / 10, i30 / 10 + 3],
                                                       p95=round(float(np.percentile(st_bed[frac30 >= 0.7], 95)), 2), rule="<= -20 LUFS-S (episode 01)")

    # ------------------------------------------------------------------ write
    wav = OUT_MIX / f"ep02_mix_{tag}.wav"
    sf.write(wav, np.clip(mix, -1, 1), SR, subtype="PCM_24")
    m1.mp3(wav, OUT_MIX / f"ep02_mix_{tag}.mp3")
    st = {"narration": np.stack([narr, narr], 1), "wef": np.stack([wef, wef], 1), "music": stems["music"], "sfx": stems["sfx"],
          "ambience": stems["ambience"], "ME": me, "ME_wef": me + np.stack([wef, wef], 1)}
    for k, x in st.items():
        sf.write(OUT_STEMS / f"ep02_{k}_{tag}.flac", np.clip(x, -1, 1), SR, subtype="PCM_24")
    # previews: cold open + signal drop; summit morning -> the silence; the Anup Rai scene
    T = lambda lid, e="s", o=0.0: tl.by_id[lid]["start" if e == "s" else "end"] + o
    P = [("1_cold_open_signal_drop", [(0.0, T("s01", "s", 3.5))]),
         ("2_summit_morning_to_silence", [(T("t14", "s", -1.5), T("t21", "e", 0.6)), (T("k12", "s", -1.0), T("f04", "e", 2.6))]),
         ("3_anup_rai", [(T("a01", "s", -1.6), T("a13", "e", 3.0))])]
    xf = int(0.8 * SR)
    w = np.linspace(0, 1, xf, dtype=np.float32)[:, None]
    allp = []
    rep["previews"] = {}
    for name, segs in P:
        prev = None
        for a, b in segs:
            seg = mix[int(a * SR):int(b * SR)]
            prev = seg.copy() if prev is None else np.concatenate([prev[:-xf], prev[-xf:] * (1 - w) + seg[:xf] * w, seg[xf:]])
        tmp = OUT_MIX / f"_prev_{name}.wav"
        sf.write(tmp, prev, SR, subtype="PCM_24")
        m1.mp3(tmp, PREV / f"ep02_preview_{tag}_{name}.mp3")
        tmp.unlink()
        rep["previews"][name] = dict(seconds=round(len(prev) / SR, 1), source_spans=[[round(a, 2), round(b, 2)] for a, b in segs])
        allp += [prev, np.zeros((int(1.5 * SR), 2), np.float32)]
    tmp = OUT_MIX / "_prev_all.wav"
    sf.write(tmp, np.concatenate(allp[:-1]), SR, subtype="PCM_24")
    m1.mp3(tmp, PREV / f"ep02_preview_{tag}.mp3")
    tmp.unlink()
    with open(HERE / f"markers_{tag}.csv", "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["timecode_30fps", "start_s", "end_s", "cue", "sync", "note"])
        for c in rows:
            if c["layer"] in ("music", "gate", "sting", "radio") or c["cue_id"] in ("PU01", "FL01", "FL14", "FL16", "SX01", "RM01"):
                wr.writerow([m1.tc(float(c["start_s"])), c["start_s"], c["end_s"], f"{c['cue_id']} {c['layer'].upper()}", c["sync"], c["why"]])
    rep["outputs"] = [str(wav), str(OUT_MIX / f"ep02_mix_{tag}.mp3")] + [str(OUT_STEMS / f"ep02_{k}_{tag}.flac") for k in st] + \
        [str(p) for p in sorted(PREV.glob(f"ep02_preview_{tag}*.mp3"))]
    (HERE / f"measure_{tag}.json").write_text(json.dumps(rep, indent=1))
    print(json.dumps({k: rep[k] for k in ("mix", "stems", "windows", "speech_to_music_while_a_word_sounds_db", "speech_to_music_1_4kHz_while_a_word_sounds_db", "beds_under_speech_max_short_term_lufs")}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
