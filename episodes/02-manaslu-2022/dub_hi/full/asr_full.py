"""ASR + signal QC for every take in DATA/takes (cached in DATA/asr/cache.json). Run in wap-studio .venv.
Per take: Hindi Whisper text, last-word end, trimmed speech span, longest inner silence, peak/active level."""
import glob, json, os, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
DATA = Path("/data/gpfs/projects/punim0406/da_dub_hi/ep02")
M = "/data/gpfs/projects/punim0406/hf_cache_da/hub/models--Systran--faster-whisper-small/snapshots/536b0662742c02347bc0e980a01041f333bce120"
def qc(x, sr=16000):
    h = sr // 100; n = len(x) // h
    d = 10 * np.log10((x[: n * h].reshape(n, h) ** 2).mean(1) + 1e-12)
    on = np.where(d > d.max() - 35)[0]
    a, b = on[0], on[-1] + 1
    seg = d[a:b] > d.max() - 40
    gaps, run = [], 0
    for v in seg:
        run = 0 if v else run + 1; gaps.append(run)
    act = d[a:b][d[a:b] > d.max() - 30]
    return dict(t0=a / 100, t1=b / 100, span=(b - a) / 100, max_sil=max(gaps) / 100 if gaps else 0, peak_db=float(d.max()),
                act_db=float(10 * np.log10(np.mean(10 ** (act / 10)))))
def work(files):
    from faster_whisper import WhisperModel
    from faster_whisper.audio import decode_audio
    dev = os.environ.get("DEVICE", "cpu")
    m = WhisperModel(M, device=dev, compute_type="int8_float16" if dev == "cuda" else "int8", cpu_threads=int(os.environ.get("THREADS", 8)))
    out = {}
    for f in files:
        x = decode_audio(f, sampling_rate=16000)
        segs, _ = m.transcribe(x, language="hi", beam_size=5, condition_on_previous_text=False, word_timestamps=True)
        segs = list(segs)
        words = [w for s in segs for w in (s.words or [])]
        out[os.path.basename(f)] = dict(hyp=" ".join(s.text.strip() for s in segs), last_word_end=words[-1].end if words else 0.0,
                                        first_word_start=words[0].start if words else 0.0, n_words=len(words), **qc(x))
    return out
if __name__ == "__main__":
    cp = DATA / "asr/cache.json"; cache = json.load(open(cp)) if cp.exists() else {}
    files = [f for f in sorted(glob.glob(str(DATA / "takes/*.wav"))) if os.path.basename(f) not in cache]
    W = int(os.environ.get("WORKERS", 4)); print(len(files), "new takes", flush=True)
    for i in range(0, len(files), 400):
        chunk = files[i:i + 400]
        with Pool(W) as p:
            for r in p.map(work, [chunk[j::W] for j in range(W)]):
                cache.update(r)
        json.dump(cache, open(cp, "w"), ensure_ascii=False)
        print(len(cache), "cached", flush=True)
