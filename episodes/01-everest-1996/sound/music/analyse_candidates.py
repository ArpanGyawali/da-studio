"""Measure the YouTube Audio Library candidates (sound/candidates/*.mp3) for the music decisions.
Nobody listened: these are numbers, not ears.

    /data/gpfs/projects/punim0406/anaconda3/envs/node22/bin/python analyse_candidates.py
    -> music/candidates_report.json (+ a summary on stdout)

Per track: loudness (integrated, short-term curve, where it builds and peaks), key / tonal centre
(Krumhansl-Schmuckler on CQT chroma, overall and per 15 s), tuning offset from A440, tempo and beat
stability, percussion (onset strength in the high band and kick band, HPSS percussive share),
spectral balance (octave bands, the 150 Hz-4 kHz share and its frame-to-frame busyness), stereo width
(side/mid, L/R correlation), and a crude melodic-voice flag (pyin voiced fraction with 4-7 Hz vibrato in
the 150-1000 Hz harmonic part; a flag to check by ear, not a vocal detector).
"""
import json
import sys
from pathlib import Path

import librosa
import numpy as np
import pyloudnorm as pyln

HERE = Path(__file__).resolve().parent
CAND = HERE.parent / "candidates"
NAMES = "C C# D D# E F F# G G# A A# B".split()
KS_MAJ = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
KS_MIN = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])


def key_of(ch):
    best = None
    for k in range(12):
        for mode, prof in (("major", KS_MAJ), ("minor", KS_MIN)):
            r = np.corrcoef(ch, np.roll(prof, k))[0, 1]
            if best is None or r > best[0]:
                best = (r, k, mode)
    return best


def rel_to_E(k, mode):
    """Semitones from the track's tonic to E (signed, smallest)."""
    d = (4 - k) % 12
    return d - 12 if d > 6 else d


def analyse(p):
    y, sr = librosa.load(p, sr=44100, mono=False)
    L = pyln.Meter(sr).integrated_loudness(y.T)
    mono = y.mean(0)
    dur = len(mono) / sr
    # short-term loudness every 1 s (3 s windows)
    meter = pyln.Meter(sr, block_size=0.4)
    st = []
    for t in range(0, int(dur) - 3):
        seg = y[:, t * sr:(t + 3) * sr].T
        v = meter.integrated_loudness(seg) if np.any(seg) else -70
        st.append(round(float(max(v, -70)), 1))
    st = np.array(st)
    # chroma / key
    y22 = librosa.resample(mono, orig_sr=sr, target_sr=22050)
    tun = float(librosa.estimate_tuning(y=y22, sr=22050))
    C = librosa.feature.chroma_cqt(y=y22, sr=22050, tuning=tun, hop_length=2048)
    r, k, mode = key_of(C.mean(1))
    seg_keys = []
    fps = 22050 / 2048
    for t0 in np.arange(0, dur - 5, 15):
        a, b = int(t0 * fps), int(min(dur, t0 + 15) * fps)
        rr, kk, mm = key_of(C[:, a:b].mean(1))
        seg_keys.append(f"{int(t0)}s:{NAMES[kk]}{'m' if mm == 'minor' else ''}")
    top = np.argsort(-C.mean(1))[:5]
    # tempo
    oenv = librosa.onset.onset_strength(y=y22, sr=22050, hop_length=512)
    tempo = float(np.atleast_1d(librosa.feature.tempo(onset_envelope=oenv, sr=22050, hop_length=512))[0])
    tg = librosa.feature.tempogram(onset_envelope=oenv, sr=22050, hop_length=512, win_length=384)
    tg_mean = tg.mean(1)
    clarity = float(tg_mean[1:].max() / (tg_mean[1:].mean() + 1e-9))
    win_t = []
    for t0 in np.arange(0, dur - 20, 20):
        a, b = int(t0 * 22050 / 512), int((t0 + 20) * 22050 / 512)
        win_t.append(float(np.atleast_1d(librosa.feature.tempo(onset_envelope=oenv[a:b], sr=22050, hop_length=512))[0]))
    _, beats = librosa.beat.beat_track(onset_envelope=oenv, sr=22050, hop_length=512)
    bt = librosa.frames_to_time(beats, sr=22050, hop_length=512)
    ibi = np.diff(bt)
    beat_cv = float(np.std(ibi) / np.mean(ibi)) if len(ibi) > 4 else None
    # percussion
    H, P = librosa.effects.hpss(y22)
    perc_share = float(np.sum(P ** 2) / (np.sum(H ** 2) + np.sum(P ** 2) + 1e-12))
    S = np.abs(librosa.stft(y22, n_fft=2048, hop_length=512))
    f = librosa.fft_frequencies(sr=22050, n_fft=2048)
    def flux(lo, hi):
        sel = (f >= lo) & (f < hi)
        X = np.log1p(100 * S[sel])
        d = np.maximum(0, np.diff(X, axis=1)).mean(0)
        return d
    hf, kick = flux(2500, 10000), flux(40, 120)
    hf_pk = float(np.percentile(hf, 99) / (np.median(hf) + 1e-9))
    kick_pk = float(np.percentile(kick, 99) / (np.median(kick) + 1e-9))
    # spectral balance, busyness 150-4k
    P2 = (S ** 2).mean(1)
    bands = {}
    for fc in (31.5, 63, 125, 250, 500, 1000, 2000, 4000, 8000):
        sel = (f >= fc / np.sqrt(2)) & (f < fc * np.sqrt(2))
        bands[str(fc)] = P2[sel].sum()
    tot = sum(bands.values())
    bands = {k_: round(float(100 * v / tot), 1) for k_, v in bands.items()}
    sel = (f >= 150) & (f < 4000)
    share_voice = float(P2[sel].sum() / tot * 100)
    busy = float(np.mean(flux(150, 4000)))
    centroid = float(np.median(librosa.feature.spectral_centroid(S=S, sr=22050)))
    # stereo
    Lc, Rc = y[0], y[1]
    mid, side = (Lc + Rc) / 2, (Lc - Rc) / 2
    width = float(np.sqrt(np.mean(side ** 2) / (np.mean(mid ** 2) + 1e-12)))
    corr = float(np.corrcoef(Lc, Rc)[0, 1])
    # melodic-voice flag (harmonic part, 150-1000 Hz)
    h16 = librosa.resample(H, orig_sr=22050, target_sr=16000)
    f0, vf, vp = librosa.pyin(h16, fmin=150, fmax=1000, sr=16000, frame_length=2048, hop_length=512)
    voiced = float(np.mean(vf))
    vib = 0.0
    if voiced > 0.05:
        cents = 1200 * np.log2(np.nan_to_num(f0, nan=1.0) / 440)
        fr = 16000 / 512
        n = int(fr * 1.0)
        hits, tot_w = 0, 0
        for i in range(0, len(cents) - n, n // 2):
            w = vf[i:i + n]
            if w.mean() < 0.9:
                continue
            c = cents[i:i + n] - np.convolve(cents[i:i + n], np.ones(9) / 9, "same")
            sp = np.abs(np.fft.rfft(c * np.hanning(n)))
            fq = np.fft.rfftfreq(n, 1 / fr)
            tot_w += 1
            if sp[(fq >= 4) & (fq <= 7.5)].max() > 2.5 * np.median(sp[1:]) and np.std(c) > 15:
                hits += 1
        vib = hits / tot_w if tot_w else 0.0
    # per-15 s sections: loudness, percussive share, centroid, low (<150) / voice band (150-4k) / air (>4k) shares
    sections = []
    Sp = np.abs(librosa.stft(P, n_fft=2048, hop_length=512)) ** 2
    Sh = np.abs(librosa.stft(H, n_fft=2048, hop_length=512)) ** 2
    fr = 22050 / 512
    for t0 in np.arange(0, dur - 5, 15):
        a, b = int(t0 * fr), int(min(dur, t0 + 15) * fr)
        pw = (S[:, a:b] ** 2).mean(1)
        tt = pw.sum() + 1e-20
        sections.append(dict(t=int(t0), st=round(float(np.mean(st[int(t0):int(t0) + 15])) if len(st[int(t0):int(t0) + 15]) else -70, 1),
                             perc=round(float(Sp[:, a:b].sum() / (Sp[:, a:b].sum() + Sh[:, a:b].sum() + 1e-20)), 2),
                             low=round(float(pw[f < 150].sum() / tt * 100)), voice=round(float(pw[(f >= 150) & (f < 4000)].sum() / tt * 100)),
                             air=round(float(pw[f >= 4000].sum() / tt * 100), 1),
                             hf_on=round(float(np.mean(hf[a:b])), 3), kick_on=round(float(np.mean(kick[a:b])), 3)))
    # build/peak structure (10 s means of short-term loudness)
    blocks = [round(float(np.mean(st[i:i + 10])), 1) for i in range(0, len(st), 10)]
    pk = int(np.argmax(st)) if len(st) else 0
    first_loud = int(np.argmax(st > np.max(st) - 6)) if len(st) else 0
    return dict(
        file=p.name, seconds=round(dur, 2), lufs_i=round(float(L), 1),
        short_term_10s=blocks, peak_short_term=dict(t_s=pk, lufs=float(st[pk]) if len(st) else None),
        reaches_within_6db_of_peak_at_s=first_loud, dynamic_range_st_p95_p10=round(float(np.percentile(st, 95) - np.percentile(st, 10)), 1),
        key=f"{NAMES[k]} {mode}", key_corr=round(float(r), 2), semitones_tonic_to_E=rel_to_E(k, mode),
        chroma_top5=[NAMES[i] for i in top], keys_per_15s=seg_keys, tuning_offset_cents=round(100 * tun, 1),
        tempo_bpm=round(tempo, 1), tempo_per_20s=[round(t, 1) for t in win_t], tempo_clarity=round(clarity, 2),
        beat_interval_cv=round(beat_cv, 3) if beat_cv is not None else None,
        percussive_energy_share=round(perc_share, 3), hf_transient_peakiness=round(hf_pk, 1), kick_band_peakiness=round(kick_pk, 1),
        octave_band_pct=bands, share_150_4k_pct=round(share_voice, 1), busyness_150_4k=round(busy, 3),
        spectral_centroid_hz=round(centroid), stereo_side_mid=round(width, 2), lr_correlation=round(corr, 2),
        melodic_voiced_fraction=round(voiced, 2), vibrato_window_fraction=round(vib, 2),
        sections_15s=sections, short_term_curve_1s=st.tolist())


def main():
    out = {}
    files = sorted(CAND.glob("*.mp3"))
    for p in files:
        a = analyse(p)
        out[p.stem] = a
        print(f"\n== {p.stem}  {a['seconds']} s  {a['lufs_i']} LUFS  key {a['key']} (r {a['key_corr']}, {a['semitones_tonic_to_E']:+d} st to E, tuning {a['tuning_offset_cents']:+.0f} c)")
        print(f"   chroma {a['chroma_top5']}  keys/15s {a['keys_per_15s']}")
        print(f"   tempo {a['tempo_bpm']} (per 20s {a['tempo_per_20s']}) clarity {a['tempo_clarity']} beat CV {a['beat_interval_cv']}")
        print(f"   perc share {a['percussive_energy_share']} hf-peaky {a['hf_transient_peakiness']} kick-peaky {a['kick_band_peakiness']}")
        print(f"   bands {a['octave_band_pct']}  150-4k {a['share_150_4k_pct']}%  busy {a['busyness_150_4k']}  centroid {a['spectral_centroid_hz']}")
        print(f"   stereo side/mid {a['stereo_side_mid']} corr {a['lr_correlation']}  voiced {a['melodic_voiced_fraction']} vibrato {a['vibrato_window_fraction']}")
        for x in a["sections_15s"]:
            print(f"     {x}")
        print(f"   ST 10s {a['short_term_10s']}  peak {a['peak_short_term']}  DR {a['dynamic_range_st_p95_p10']}")
    (HERE / "candidates_report.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
