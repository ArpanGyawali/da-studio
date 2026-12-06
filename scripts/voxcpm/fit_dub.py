"""Fit a dub (Hindi) onto the English narration's timeline, so one picture edit serves both audio tracks.
Each dub line starts where its English line starts. If it is too long for its slot (until the next English line):
  1. it may start up to EARLY s before its English line, if the previous dub line has ended;
  2. it is sped up (pitch kept, ffmpeg atempo) up to MAX_RATE;
  3. whatever still does not fit pushes the next line late; lines that push it more than LATE_OK are flagged
     "SHORTEN" with the seconds to cut (to fix with shorter wording + a re-render).
The output has exactly the English file's length. CPU only.
Usage: python fit_dub.py EN_TIMELINE.csv EN.wav DUB_LINES_DIR OUT.wav [--max-rate 1.10]
Writes OUT.wav and OUT.fit.csv (id, en_start, dub_start, dub_len, rate, late_next, flag, cut_s).
"""
import argparse, csv, pathlib, subprocess, tempfile
import numpy as np, soundfile as sf, imageio_ffmpeg

ap = argparse.ArgumentParser()
ap.add_argument("timeline"); ap.add_argument("en_wav"); ap.add_argument("dub_dir"); ap.add_argument("out")
ap.add_argument("--max-rate", type=float, default=1.10)
ap.add_argument("--early", type=float, default=0.30)
ap.add_argument("--min-gap", type=float, default=0.25)
ap.add_argument("--late-ok", type=float, default=0.30)
a = ap.parse_args()
FF = imageio_ffmpeg.get_ffmpeg_exe()

en = list(csv.DictReader(open(a.timeline, encoding="utf-8")))
en_len = sf.info(a.en_wav).duration
dub_dir = pathlib.Path(a.dub_dir)

def speed_up(wav, sr, rate):
    with tempfile.TemporaryDirectory() as td:
        i, o = pathlib.Path(td) / "i.wav", pathlib.Path(td) / "o.wav"
        sf.write(i, wav, sr)
        subprocess.run([FF, "-y", "-loglevel", "error", "-i", str(i), "-filter:a", f"atempo={rate:.4f}", str(o)], check=True)
        w, _ = sf.read(o)
        return w

sr = sf.info(next(iter(dub_dir.glob("*.wav")))).samplerate
out = np.zeros(int(en_len * sr) + sr)
rows, prev_end = [], 0.0
for k, r in enumerate(en):
    wav, s = sf.read(dub_dir / f"{r['id']}.wav")
    assert s == sr
    if wav.ndim > 1:
        wav = wav.mean(axis=1)
    en_start = float(r["start"])
    nxt = float(en[k + 1]["start"]) if k + 1 < len(en) else en_len - 0.2
    start = max(prev_end + a.min_gap, en_start - a.early)
    if start > en_start:                      # we are late from the previous line: no early start
        start = max(prev_end + a.min_gap, en_start)
    avail = nxt - a.min_gap - start
    dur = len(wav) / sr
    rate = 1.0
    if dur > avail:
        rate = min(dur / max(avail, 0.1), a.max_rate)
        if rate > 1.005:
            wav = speed_up(wav, sr, rate)
    dur2 = len(wav) / sr
    end = start + dur2
    late_next = max(0.0, end + a.min_gap - nxt)
    i0 = int(start * sr)
    out[i0:i0 + len(wav)] += wav
    prev_end = end
    cut = round(late_next * rate, 2) if late_next > a.late_ok else 0.0   # seconds of original speech to cut
    rows.append({"id": r["id"], "en_start": round(en_start, 2), "dub_start": round(start, 2), "dub_len": round(dur2, 2),
                 "rate": round(rate, 3), "late_next": round(late_next, 2),
                 "flag": "SHORTEN" if cut else ("SPED" if rate > 1.005 else ""), "cut_s": cut})

out = out[:int(en_len * sr)]
pk = np.abs(out).max()
if pk > 0.98:
    out *= 0.98 / pk
sf.write(a.out, out, sr)
with open(pathlib.Path(a.out).with_suffix(".fit.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
sped = sum(1 for x in rows if x["rate"] > 1.005); short = [x for x in rows if x["flag"] == "SHORTEN"]
print(f"{a.out}: {len(out)/sr:.1f}s (English {en_len:.1f}s) | as is {len(rows)-sped} | sped up {sped} "
      f"(max {max(x['rate'] for x in rows):.2f}) | SHORTEN {len(short)}: {[x['id'] for x in short]}")
