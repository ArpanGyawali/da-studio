"""Dialogue guard on the M&E of a premaster part set: where the voice is less than TARGET dB above the background,
turn the background down (max MAXCUT dB), smoothly, only while words sound. Writes mix_<out>_* and me_<out>_*."""
import sys, glob, os, numpy as np, soundfile as sf
from scipy.signal import lfilter
from scipy.ndimage import maximum_filter1d, uniform_filter1d

P = r"E:\Arpan_yt_extra\da-studio\episodes\04-koepcke-lansa-508\sound\bulk\mix\parts"
SRC, OUT = sys.argv[1], sys.argv[2]
TARGET = float(sys.argv[3]) if len(sys.argv) > 3 else 10.0
MAXCUT = float(sys.argv[4]) if len(sys.argv) > 4 else 12.0
SR, HOP, WIN = 48000, 0.05, 0.4
B1, A1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
B2, A2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
kw = lambda x: lfilter(B2, A2, lfilter(B1, A1, x, axis=0), axis=0)

def mom(x):
    p = (x ** 2).sum(axis=1); w, h = int(WIN * SR), int(HOP * SR)
    c = np.concatenate([[0], np.cumsum(p)]); idx = np.arange(0, len(p) - w, h)
    return -0.691 + 10 * np.log10((c[idx + w] - c[idx]) / w + 1e-12), idx + w // 2

tot = []
for f in sorted(glob.glob(os.path.join(P, f"mix_{SRC}_*.wav"))):
    mix, _ = sf.read(f, dtype="float32"); me, _ = sf.read(f.replace("mix_", "me_", 1), dtype="float32")
    nr = mix - me
    S, c = mom(kw(nr)); M, _ = mom(kw(me))
    cut = np.where(S > -30, np.clip(TARGET - (S - M), 0, MAXCUT), 0.0)
    cut = maximum_filter1d(cut, int(0.5 / HOP))            # hold over the phrase (+-0.25 s)
    cut = uniform_filter1d(cut, int(0.3 / HOP))            # smooth ramps
    g = 10 ** (-np.interp(np.arange(len(me)), c, cut) / 20).astype(np.float32)
    me2 = me * g[:, None]
    tag = os.path.basename(f).replace(f"mix_{SRC}_", "")
    sf.write(os.path.join(P, f"mix_{OUT}_{tag}"), nr + me2, SR, subtype="FLOAT")
    sf.write(os.path.join(P, f"me_{OUT}_{tag}"), me2, SR, subtype="FLOAT")
    k = cut > 0.5
    tot.append(k.mean())
    print(tag, f"guard active {k.mean()*100:.1f}% of part, max cut {cut.max():.1f} dB")

