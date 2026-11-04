"""Full Hindi mix: the Hindi dialogue timeline + the v9 ambience/drones/sfx/foley/music stems (no English dialogue).
Dialogue: sound/mix.py's dialogue chain (HPF, leveller, compressor, -16 LUFS, peak limiter), then matched to the
English v9 dialogue stem's integrated loudness. Master: one gain to -14 LUFS integrated, then mix.py's look-ahead
limiter with the ceiling lowered until true peak <= -1 dBTP (as v9). Length = the v9 mix = the master, sample-exact.
Outputs: ../ep01_mix_hi.wav (48 kHz 16-bit stereo), ../ep01_mix_hi.m4a (AAC 256k), ../ep01_dialog_hi.flac (dialogue
stem at mix level), ../mix_hi_measure.json"""
import json, os, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf, pyloudnorm as pyln
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
from common import DATA, EP, DUB, FINAL, MIXV
# v10 (5 Nov 2026) options, for a one-line change that must leave the rest of the mix sample-identical:
#   HI_MIXV=v9 HI_DIALOG=<wav> HI_OUT=<dir>   rebuild another version elsewhere (here: the v9 Hindi mix, to capture its values)
#   HI_PIN=<json>                            reuse that mix's exact global measures (dialog chain reference/loudness,
#                                            loudness match, master gain, limiter ceiling/make-up) instead of re-measuring
MIXV = os.environ.get("HI_MIXV", MIXV)
OUTD = Path(os.environ.get("HI_OUT", DUB))
PIN = json.loads(Path(os.environ["HI_PIN"]).read_text()) if os.environ.get("HI_PIN") else None
EXACT = {}
assert FINAL, "narration v6 / mix v9 not READY"
sys.path.insert(0, str(EP / "sound"))
import mix as M
FF = "/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2"
MASTER = EP.parents[1] / "renders/01-everest-1996/Ep01-Episode_master.mp4"
SR = M.SR
stem = lambda k: sf.read(EP / f"sound/mix/stems/ep01_{k}_{MIXV}.flac", dtype="float32", always_2d=True)[0]
ref_info = sf.info(EP / f"sound/mix/ep01_mix_{MIXV}.wav"); n = ref_info.frames
if PIN:
    M.PIN_DIALOG = PIN
voice = M.load_narration(os.environ.get("HI_DIALOG", str(DATA / "dub_hi_dialog_24k.wav")))
EXACT.update(M.DIALOG_EXACT)
voice = np.concatenate([voice, np.zeros(max(0, n - len(voice)), np.float32)])[:n]
meter = pyln.Meter(SR)
eng = stem("dialog"); L_eng = meter.integrated_loudness(eng.astype(np.float64)); del eng
L_hi = meter.integrated_loudness(np.stack([voice, voice], 1).astype(np.float64))
if PIN:
    L_eng, L_hi = PIN["L_eng"], PIN["L_hi"]
EXACT.update(L_eng=float(L_eng), L_hi=float(L_hi))
voice *= np.float32(10 ** ((L_eng - L_hi) / 20))
mix = np.stack([voice, voice], 1)
for k in ("ambience", "drones", "sfx", "foley", "music"):
    mix += stem(k)
L0 = M.integrated(M.block_ms(mix)); g = 10 ** ((M.TARGET_LUFS - L0) / 20)
if PIN:
    g = PIN["g"]
mix *= np.float32(g); voice *= np.float32(g)
ceiling, makeup = M.TARGET_TP - 0.5, 1.0
for _ in range(0 if PIN else 10):
    lim, red = M.limiter(mix * np.float32(makeup), ceiling)
    tp = M.true_peak(lim)
    if tp > M.TARGET_TP:
        ceiling -= (tp - M.TARGET_TP) + 0.1; continue
    L1 = M.integrated(M.block_ms(lim))
    if abs(L1 - M.TARGET_LUFS) <= 0.1:
        break
    makeup *= 10 ** ((M.TARGET_LUFS - L1) / 20)
if PIN:
    ceiling, makeup = PIN["ceiling"], PIN["makeup"]
    lim, red = M.limiter(mix * np.float32(makeup), ceiling); tp = M.true_peak(lim); L1 = M.integrated(M.block_ms(lim))
EXACT.update(g=float(g), ceiling=float(ceiling), makeup=float(makeup))
(OUTD / "mix_hi_master_exact.json").write_text(json.dumps(EXACT))
voice *= np.float32(makeup)
wav = OUTD / "ep01_mix_hi.wav"
M.write_wav16(wav, lim)
sf.write(OUTD / "ep01_dialog_hi.flac", voice, SR, subtype="PCM_16")
subprocess.run([FF, "-v", "error", "-y", "-i", wav, "-c:a", "aac", "-b:a", "256k", OUTD / "ep01_mix_hi.m4a"], check=True)
def ffdur(p, sel):
    r = subprocess.run([FF, "-i", str(p), "-map", sel, "-c", "copy", "-f", "null", "-"], capture_output=True, text=True).stderr
    import re
    t = re.findall(r"time=(\d+):(\d+):([\d.]+)", r)[-1]
    return int(t[0]) * 3600 + int(t[1]) * 60 + float(t[2])
ebu = subprocess.run([FF, "-i", str(wav), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
import re
rep = dict(samples=len(lim), seconds=len(lim) / SR, v9_samples=n, equal_length=len(lim) == n,
           english_dialog_stem_lufs=round(L_eng, 2), mix_lufs=round(float(L1), 2), true_peak_dbtp=round(float(tp), 2),
           limiter_ceiling_dbfs=round(ceiling, 2), limiter_max_gr_db=round(float(red), 1), dialog_chain=M.DIALOG_STATS,
           ffmpeg_ebur128_I=re.findall(r"I:\s+(-?[\d.]+) LUFS", ebu)[-1], ffmpeg_true_peak=re.findall(r"Peak:\s+(-?[\d.]+) dBFS", ebu)[-1],
           m4a_seconds=ffdur(OUTD / "ep01_mix_hi.m4a", "0:a"), v9_mix_seconds=n / SR)
rep.update(mix_version=MIXV, pinned=bool(PIN))
json.dump(rep, open(OUTD / "mix_hi_measure.json", "w"), indent=1)
print(rep)
