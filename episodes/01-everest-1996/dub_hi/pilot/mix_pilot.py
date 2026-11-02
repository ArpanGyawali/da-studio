"""Pilot mix: Hindi dialogue timeline + the v7 music/SFX/ambience/foley/drone stems (English dialogue left out),
0..T s, dialogue matched to the English v7 dialogue stem's loudness over the same span, master limiter as v7.
Usage: mix_pilot.py A|B   -> pilot_<A|B>_*.wav/.mp3 + .mp4 (picture copied from the master), mix_<A|B>.json"""
import json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf, pyloudnorm as pyln
H = Path(__file__).resolve().parent
EP = H.parents[1]
sys.path.insert(0, str(EP / "sound"))
import mix as M   # sound/mix.py, read-only: dialogue chain, limiter, true peak, loudness blocks
FF = "/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2"
MASTER = EP.parents[1] / "renders/01-everest-1996/Ep01-Episode_master.mp4"
c = sys.argv[1]
NAME = {"A": "pilot_A_kokoro_psi", "B": "pilot_B_chatterbox_psiref"}[c]
SR = M.SR
tl = H / f"dub_{c}_timeline.wav"
T = sf.info(tl).duration
n = int(T * SR)
voice = M.load_narration(str(tl))[:n]                      # HPF 60 -> leveller -> compressor -> -16 LUFS -> peak limiter
stem = lambda k: sf.read(EP / f"sound/mix/stems/ep01_{k}_v7.flac", frames=n, dtype="float32", always_2d=True)[0]
eng = stem("dialog")
meter = pyln.Meter(SR)
L_eng = meter.integrated_loudness(eng.astype(np.float64))
L_hi = meter.integrated_loudness(np.stack([voice, voice], 1).astype(np.float64))
voice = voice * np.float32(10 ** ((L_eng - L_hi) / 20))
beds = sum(stem(k) for k in ("ambience", "drones", "sfx", "foley", "music"))
mix = np.stack([voice, voice], 1) + beds
fo = int(1.0 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]   # the pilot ends mid-scene: 1 s fade
ref_mix = sf.read(EP / "sound/mix/ep01_mix_v7.wav", frames=n, dtype="float32", always_2d=True)[0]
L_ref = meter.integrated_loudness(ref_mix.astype(np.float64))
meas = json.load(open(EP / "sound/mix/measure_v7.json"))
ceiling = meas["mix"]["limiter_ceiling_dbfs"]
lim, red = M.limiter(mix, ceiling)
for _ in range(6):            # same loudness as the English v7 mix over this span, TP <= -1 dBTP
    L = meter.integrated_loudness(lim.astype(np.float64)); tp = M.true_peak(lim)
    if abs(L - L_ref) <= 0.1 and tp <= -1.0:
        break
    mix *= np.float32(10 ** ((L_ref - L) / 20)); lim, red = M.limiter(mix, ceiling - max(0, tp + 1.0))
L = meter.integrated_loudness(lim.astype(np.float64)); tp = M.true_peak(lim)
wav = H / f"{NAME}.wav"
sf.write(wav, lim, SR, subtype="PCM_16")
subprocess.run([FF, "-v", "error", "-y", "-i", wav, "-c:a", "libmp3lame", "-b:a", "256k", H / f"{NAME}.mp3"], check=True)
subprocess.run([FF, "-v", "error", "-y", "-t", f"{T:.3f}", "-i", MASTER, "-i", wav, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "320k", "-t", f"{T:.3f}", "-shortest", H / f"{NAME}.mp4"], check=True)
dlg = np.stack([voice, voice], 1)
rep = dict(span_s=round(T, 2), english_dialog_stem_lufs=round(L_eng, 2), hindi_dialog_lufs=round(meter.integrated_loudness(dlg.astype(np.float64)), 2),
           english_v7_mix_lufs_span=round(L_ref, 2), pilot_mix_lufs=round(L, 2), pilot_true_peak_dbtp=round(float(tp), 2),
           limiter_max_gr_db=round(float(red), 1), dialog_chain=M.DIALOG_STATS)
json.dump(rep, open(H / f"mix_{c}.json", "w"), indent=1); print(rep)
