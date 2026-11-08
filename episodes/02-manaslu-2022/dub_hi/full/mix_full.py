"""Episode 02 Hindi mix: the Hindi dialogue timeline + the v5 M&E with her own WEF voice (ep02_ME_wef_v5.flac).

As episode 01's mix_full.py: the dialogue goes through the episode's own narration chain (sound/mix.py:
narration_chain = HPF 60, leveller 2:1, compressor 4:1, -16 LUFS, peak limiter), is matched to the English v5
narration stem's integrated loudness, summed with the M&E, one gain to -14 LUFS-I, then the look-ahead limiter
with the ceiling lowered until the true peak is <= -1 dBTP. Length = the v5 mix = the programme, sample-exact.
New for episode 02 (intelligibility first):
  * the two picture gates (G01 signal drop, G02 the fall's silence) are applied to the Hindi bed too, so the speck
    stays digital silence;
  * where the Hindi speaks but the English did not (the beds were ducked under the English voice), the M&E is
    ducked by up to 4 dB more (80 ms attack, 350 ms release), never under her WEF voice.
Outputs: DATA/ep02_mix_hi.wav (48 kHz 24-bit stereo, punim0406), ../ep02_mix_hi.m4a (AAC 256k, as episode 01),
DATA/ep02_dialog_hi.flac (dialogue at mix level), ../mix_hi_measure.json"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy import signal
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
from common import DATA, DUB, EP, STEMS, MIXV, GATES
sys.path.insert(0, str(EP / "sound"))
import mix as M                     # episode 02's mix.py (read-only use)
m1 = M.m1
FF = "/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2"
SR = M.SR
EXTRA_DUCK_DB = -4.0

ref = sf.info(STEMS / f"ep02_ME_wef_{MIXV}.flac"); n = ref.frames
x, sr = sf.read(DATA / "dub_hi_dialog_24k.wav", dtype="float32")
x = signal.resample_poly(x, SR // np.gcd(SR, sr), sr // np.gcd(SR, sr)).astype(np.float32)
x = np.concatenate([x, np.zeros(max(0, n - len(x)), np.float32)])[:n]
voice = M.narration_chain(x)
voice = np.concatenate([voice, np.zeros(max(0, n - len(voice)), np.float32)])[:n]
g = M.gate_curve(n, [dict(start_s=a, end_s=b) for a, b in GATES])
voice *= g

eng = sf.read(STEMS / f"ep02_narration_{MIXV}.flac", dtype="float32", always_2d=True)[0]
L_eng = m1.integrated(m1.block_ms(eng))
L_hi = m1.integrated(m1.block_ms(np.stack([voice, voice], 1)))
voice *= np.float32(10 ** ((L_eng - L_hi) / 20))

def activity(mono, thr_rel=-35.0):
    h = SR // 100; k = len(mono) // h
    d = 10 * np.log10((mono[: k * h].reshape(k, h).astype(np.float64) ** 2).mean(1) + 1e-12)
    top = np.percentile(d[d > -80], 99) if np.any(d > -80) else -20
    a = (d > top + thr_rel).astype(np.float32)
    a = np.convolve(a, np.ones(15) / 15, "same") > 0.2          # bridge 150 ms inside words
    return a
a_hi = activity(voice); a_en = activity(eng.mean(1)); del eng
wef = sf.read(STEMS / f"ep02_wef_{MIXV}.flac", dtype="float32", always_2d=True)[0].mean(1)
a_wef = activity(wef, -45.0); del wef
k = min(len(a_hi), len(a_en), len(a_wef))
want = (a_hi[:k] & ~a_en[:k] & ~a_wef[:k]).astype(np.float64)
cur, out = 0.0, np.zeros(k)
for i, v in enumerate(want):                                    # 10 ms steps: attack 80 ms, release 350 ms
    cur += (v - cur) * (1 - np.exp(-1 / (8.0 if v > cur else 35.0)))
    out[i] = cur
duck_db = EXTRA_DUCK_DB * out
gcurve = np.interp(np.arange(n) / SR * 100, np.arange(k), 10 ** (duck_db / 20)).astype(np.float32)
me = sf.read(STEMS / f"ep02_ME_wef_{MIXV}.flac", dtype="float32", always_2d=True)[0]
me *= gcurve[:, None]
mix = np.stack([voice, voice], 1) + me

L0 = m1.integrated(m1.block_ms(mix)); gain = 10 ** ((M.TARGET_LUFS - L0) / 20)
mix *= np.float32(gain); voice *= np.float32(gain); me *= np.float32(gain)
ceiling, makeup = M.TARGET_TP - 0.5, 1.0
for _ in range(12):
    lim, red = m1.limiter(mix * np.float32(makeup), ceiling)
    tp = m1.true_peak(lim)
    if tp > M.TARGET_TP:
        ceiling -= (tp - M.TARGET_TP) + 0.1; continue
    L1 = m1.integrated(m1.block_ms(lim))
    if abs(L1 - M.TARGET_LUFS) <= 0.05:
        break
    makeup *= 10 ** ((M.TARGET_LUFS - L1) / 20)
voice *= np.float32(makeup); me *= np.float32(makeup)
assert len(lim) == n
wav = DATA / "ep02_mix_hi.wav"          # bulky: punim0406
sf.write(wav, lim, SR, subtype="PCM_24")
sf.write(DATA / "ep02_dialog_hi.flac", voice, SR, subtype="PCM_24")
subprocess.run([FF, "-v", "error", "-y", "-i", wav, "-c:a", "aac", "-b:a", "256k", DUB / "ep02_mix_hi.m4a"], check=True)

# intelligibility: Hindi speech over the M&E in 400 ms windows where the Hindi speaks (as sound/README.md)
w = SR * 2 // 5; nb = n // w
def bl(a):
    return 10 * np.log10((a[: nb * w].reshape(nb, w, -1).astype(np.float64) ** 2).mean((1, 2)) + 1e-12)
lv, lm = bl(voice[:, None]), bl(me)
sp = lv > np.percentile(lv, 99) - 20
snr = (lv - lm)[sp]
def ffdur(p):
    r = subprocess.run([FF, "-i", str(p), "-map", "0:a", "-c", "copy", "-f", "null", "-"], capture_output=True, text=True).stderr
    t = re.findall(r"time=(\d+):(\d+):([\d.]+)", r)[-1]
    return int(t[0]) * 3600 + int(t[1]) * 60 + float(t[2])
ebu = subprocess.run([FF, "-i", str(wav), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
gz = [float(np.abs(lim[int(a * SR) + 240:int(b * SR) - 240]).max()) for a, b in GATES]
rep = dict(samples=len(lim), seconds=round(len(lim) / SR, 4), english_v5_mix_samples=n, equal_length=len(lim) == n,
           english_narration_stem_lufs=round(float(L_eng), 2), hindi_dialog_lufs_before_match=round(float(L_hi), 2),
           mix_lufs=round(float(L1), 2), true_peak_dbtp=round(float(tp), 2), limiter_ceiling_dbfs=round(ceiling, 2),
           limiter_max_gr_db=round(float(red), 1), master_gain_db=round(float(20 * np.log10(gain * makeup)), 2),
           dialog_chain=M.STATS.get("dialog_chain"), extra_me_duck_db=EXTRA_DUCK_DB,
           extra_duck_active_s=round(float((out > 0.5).sum()) / 100, 1),
           speech_over_me_db=dict(median=round(float(np.median(snr)), 1), p5=round(float(np.percentile(snr, 5)), 1),
                                  min=round(float(snr.min()), 1), windows=int(len(snr))),
           gates_peak_abs=[round(v, 6) for v in gz],
           ffmpeg_ebur128_I=re.findall(r"I:\s+(-?[\d.]+) LUFS", ebu)[-1], ffmpeg_true_peak=re.findall(r"Peak:\s+(-?[\d.]+) dBFS", ebu)[-1],
           m4a_seconds=ffdur(DUB / "ep02_mix_hi.m4a"), me_stem=f"ep02_ME_wef_{MIXV}.flac")
json.dump(rep, open(DUB / "mix_hi_measure.json", "w"), indent=1)
print(rep)
