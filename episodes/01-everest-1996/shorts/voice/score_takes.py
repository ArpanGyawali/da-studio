"""Measure every take of the Shorts NEW lines (no ears): speech length and rate, level, pitch spread
(semitones, p10-p90 of voiced f0: lower = calmer), the largest internal pause, and the final pitch move
(last voiced 0.3 s vs line median; for the question). Compared with the reused narration around it.
    /data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python score_takes.py
"""
import glob, json, os, sys
import numpy as np, librosa, soundfile as sf
T = "/data/gpfs/projects/punim0406/da_shorts/voice/" + (sys.argv[1] if len(sys.argv) > 1 else "takes")
NAMES = sys.argv[2].split(",") if len(sys.argv) > 2 else ["n2", "n3a", "n3b", "n4"]
SR = 24000
def stats(y):
    e = librosa.feature.rms(y=y, frame_length=480, hop_length=240)[0]
    on = np.where(e > 10 ** (-38 / 20))[0]
    a, b = on[0], on[-1]
    sp = y[a * 240:(b + 1) * 240]
    act = e[a:b + 1] > 10 ** (-38 / 20)
    # longest internal run of quiet frames
    runs, cur = [], 0
    for v in act:
        cur = 0 if v else cur + 1
        runs.append(cur)
    gap = max(runs) * 0.01
    f0, vf, _ = librosa.pyin(sp, fmin=60, fmax=300, sr=SR, frame_length=1024, hop_length=240)
    f = f0[vf & ~np.isnan(f0)]
    st = 12 * np.log2(f / np.median(f))
    lastv = 12 * np.log2(np.nanmedian(f0[-int(0.3 * 100):][~np.isnan(f0[-30:])]) / np.median(f)) if np.any(~np.isnan(f0[-30:])) else 0
    lvl = 20 * np.log10(np.sqrt(np.mean(sp ** 2)) + 1e-9)
    return dict(dur=round(len(sp) / SR, 2), lvl=round(lvl, 1), spread=round(float(np.percentile(st, 90) - np.percentile(st, 10)), 2),
                maxgap=round(gap, 2), end_st=round(float(lastv), 2), f0=round(float(np.median(f)), 1))
out = {}
for d in sorted(glob.glob(f"{T}/s*")):
    chk = json.load(open(f"{d}/slicecheck.json")) if os.path.exists(f"{d}/slicecheck.json") else {}
    for n in NAMES:
        y, _ = librosa.load(f"{d}/{n}.wav", sr=SR)
        s = stats(y)
        s["match"] = bool(chk.get(n)) and all(v[0] == 0 for v in chk.get(n, {}).values())
        out.setdefault(n, {})[os.path.basename(d)] = s
# reference: the narration's own lines at the hooks
ref, _ = librosa.load("/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/voice_test/full_v6/FULL_everest_1996_story_v6.wav", sr=SR, offset=17.7, duration=31.4)
print("ref cold open:", stats(ref))
for n, d in out.items():
    print(n)
    for k, s in d.items():
        print(f"  {k:6} {s}")
json.dump(out, open(T + "_scores.json", "w"), indent=1)
