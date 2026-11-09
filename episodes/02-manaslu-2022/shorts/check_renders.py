"""Check the five episode 02 upload files: duration and streams, loudness/true peak of the encoded audio, a contact sheet
of 8 frames plus a loop strip (last 3 frames | first frame) per Short, written next to the videos.
    /data/gpfs/projects/punim0406/anaconda3/envs/node22/bin/python check_renders.py
"""
import json, re, subprocess, tempfile
from pathlib import Path
import numpy as np, pyloudnorm as pyln, soundfile as sf
from PIL import Image
from scipy import signal
FF = "/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2"
D = Path("/data/gpfs/projects/punim0406/da_shorts/ep02")
HERE = Path(__file__).resolve().parent
res = {}
for v in sorted((D / "final").glob("Ep02-Short-*.mp4")):
    info = subprocess.run([FF, "-hide_banner", "-i", str(v)], capture_output=True, text=True).stderr
    dur = re.search(r"Duration: (\d+):(\d+):([\d.]+)", info)
    secs = int(dur[1]) * 3600 + int(dur[2]) * 60 + float(dur[3])
    vs = re.search(r"Video: (\w+).*?, (\d+)x(\d+).*?, ([\d.]+) fps", info)
    a = re.search(r"Audio: (\w+).*?, (\d+) Hz, ([\w.]+)", info)
    with tempfile.TemporaryDirectory() as td:
        wav = f"{td}/a.wav"
        subprocess.run([FF, "-v", "error", "-i", str(v), "-vn", "-ac", "2", "-ar", "48000", wav], check=True)
        x, sr = sf.read(wav)
        lufs = pyln.Meter(sr).integrated_loudness(x)
        tp = 20 * np.log10(np.abs(signal.resample_poly(x, 4, 1, axis=0)).max())
        first_sound = np.argmax(np.abs(x).max(axis=1) > 10 ** (-40 / 20)) / sr
        # 8 evenly spaced frames + loop strip
        ts = [0.0, 1.0, 3.0] + [3.0 + (secs - 5.5) * k / 5 for k in range(1, 5)] + [secs - 2.0, secs - 1.0, secs - 0.1]
        ims = []
        for i, t in enumerate(ts):
            p = f"{td}/f{i}.png"
            subprocess.run([FF, "-v", "error", "-ss", f"{t:.3f}", "-i", str(v), "-frames:v", "1", "-vf", "scale=360:640", p], check=True)
            ims.append(Image.open(p).convert("RGB"))
        loop = []
        for i, t in enumerate([secs - 0.30, secs - 0.15, secs - 0.04, 0.0]):
            p = f"{td}/l{i}.png"
            subprocess.run([FF, "-v", "error", "-ss", f"{max(0, t):.3f}", "-i", str(v), "-frames:v", "1", "-vf", "scale=270:480", p], check=True)
            loop.append(Image.open(p).convert("RGB"))
    sheet = Image.new("RGB", (5 * 370, 2 * 650), "white")
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % 5) * 370, (i // 5) * 650))
    sheet.save(D / "review" / f"{v.stem}_sheet.jpg", quality=82)
    strip = Image.new("RGB", (4 * 280, 480), "white")
    for i, im in enumerate(loop):
        strip.paste(im, (i * 280, 0))
    strip.save(D / "review" / f"{v.stem}_loop.jpg", quality=82)
    res[v.stem] = {"seconds": round(secs, 3), "video": vs.groups() if vs else None, "audio": a.groups() if a else None,
                   "lufs_i": round(float(lufs), 2), "true_peak_dbtp": round(float(tp), 2), "first_sound_s": round(float(first_sound), 3)}
    print(v.stem, res[v.stem])
(HERE / "timelines" / "render_check.json").write_text(json.dumps(res, indent=1) + "\n")
