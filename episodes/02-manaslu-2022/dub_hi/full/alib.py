"""numpy-only helpers for phrase assembly (works in the kokoro and chatterbox envs)."""
import numpy as np
def frames_db(x, sr, ms=10):
    h = int(sr * ms / 1000); n = len(x) // h
    if n == 0:
        return np.array([-120.0])
    return 10 * np.log10((x[: n * h].reshape(n, h) ** 2).mean(1) + 1e-12)
def trim(x, sr, top_db=35, pre=0.02, post=0.045):
    """cut leading/trailing silence (frames more than top_db under the loudest 10 ms frame)."""
    d = frames_db(x, sr); h = int(sr * 0.01)
    on = np.where(d > d.max() - top_db)[0]
    if len(on) == 0:
        return x
    a = max(0, on[0] * h - int(pre * sr)); b = min(len(x), (on[-1] + 1) * h + int(post * sr))
    return x[a:b]
def fade(x, sr, fin=0.008, fout=0.03):
    x = x.copy(); a, b = int(fin * sr), int(fout * sr)
    if a: x[:a] *= np.linspace(0, 1, a)
    if b: x[-b:] *= np.linspace(1, 0, b)
    return x
def active_rms_db(x, sr):
    d = frames_db(x, sr)
    act = d[d > d.max() - 30]
    return 10 * np.log10(np.mean(10 ** (act / 10)) + 1e-12)
def level(x, sr, target=-20.0, clamp=6.0):
    g = np.clip(target - active_rms_db(x, sr), -clamp, clamp)
    return x * 10 ** (g / 20), g
def room_tone(n, sr, db=-60.0, seed=0):
    """Same recipe as wap-studio tools/tts.py room_tone (pink-ish 1/f noise, rolled off above 7 kHz)."""
    if n <= 0:
        return np.zeros(0, np.float32)
    rng = np.random.default_rng(seed)
    spec = np.fft.rfft(rng.standard_normal(n))
    f = np.fft.rfftfreq(n, 1 / sr)
    shape = 1 / np.sqrt(np.maximum(f, 40.0)); shape = shape / (1 + (f / 7000.0) ** 4)
    bed = np.fft.irfft(spec * shape, n=n)
    return (bed * (10 ** (db / 20) / (np.sqrt((bed ** 2).mean()) + 1e-12))).astype(np.float32)
