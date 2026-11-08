"""Prosody features per take (new in episode 02; chatterbox env, CPU): pitch level and range, loudness movement.
Used by assemble_full.py to steer take choice by mood. Cached in DATA/asr/prosody.json.
f0 by librosa.yin (65-400 Hz) on 10 ms frames, voiced = frames within 30 dB of the loudest and a stable f0."""
import glob, json, os
from multiprocessing import Pool
from pathlib import Path
import numpy as np, soundfile as sf, librosa
DATA = Path("/data/gpfs/projects/punim0406/da_dub_hi/ep02")
def feat(f):
    x, sr = sf.read(f, dtype="float32")
    x = librosa.resample(x, orig_sr=sr, target_sr=16000); sr = 16000
    h = 160
    f0 = librosa.yin(x, fmin=65, fmax=400, sr=sr, frame_length=1024, hop_length=h)
    rms = librosa.feature.rms(y=x, frame_length=1024, hop_length=h)[0]
    db = 20 * np.log10(rms + 1e-9)
    n = min(len(f0), len(db)); f0, db = f0[:n], db[:n]
    act = db > db.max() - 30
    st = 12 * np.log2(f0 / 100.0)
    ok = act & np.r_[False, np.abs(np.diff(st)) < 1.5]
    v = st[ok]
    if len(v) < 10:
        return os.path.basename(f), dict(f0_med=None, f0_range=None, dyn_db=None)
    a = db[act]
    return os.path.basename(f), dict(f0_med=round(float(np.median(v)), 2), f0_range=round(float(np.percentile(v, 90) - np.percentile(v, 10)), 2),
                                     dyn_db=round(float(np.percentile(a, 90) - np.percentile(a, 10)), 2))
if __name__ == "__main__":
    cp = DATA / "asr/prosody.json"; cache = json.load(open(cp)) if cp.exists() else {}
    files = [f for f in sorted(glob.glob(str(DATA / "takes/*.wav"))) if os.path.basename(f) not in cache]
    print(len(files), "new takes", flush=True)
    with Pool(int(os.environ.get("WORKERS", 16))) as p:
        for k, v in p.imap_unordered(feat, files, chunksize=8):
            cache[k] = v
    json.dump(cache, open(cp, "w"))
    print(len(cache), "cached")
