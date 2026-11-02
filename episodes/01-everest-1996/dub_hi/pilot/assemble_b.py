"""Candidate B assembly: the chosen Chatterbox take of each phrase, trimmed, levelled, and time-scaled (ffmpeg
atempo, pitch kept) toward candidate A's phrase length (factor clamped 0.87-1.15), laid out with A's pauses.
If a line is still longer than its window: pauses squeezed to their minimum, then a uniform extra tempo up to 1.12.
Outputs lines_b/LNN.wav, phr_b/LNN_pK.wav, plan_b.json, dub_B_timeline.wav"""
import json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, soundfile as sf
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H))
from alib import trim, fade, level, room_tone
from direction import GAPS, LINES
FF = "/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2"
SR = 24000
plan_a = json.load(open(H / "plan_a.json"))["lines"]
sel = json.load(open(H / "phr_b/select.json"))
def atempo(x, f):
    if abs(f - 1) < 0.005:
        return x
    with tempfile.TemporaryDirectory() as d:
        a, b = Path(d) / "a.wav", Path(d) / "b.wav"
        sf.write(a, x, SR, subtype="FLOAT")
        subprocess.run([FF, "-v", "error", "-y", "-i", a, "-af", f"atempo={f:.4f}", "-c:a", "pcm_f32le", b], check=True)
        return sf.read(b, dtype="float32")[0]
plan, T = {}, None
for n, phrases in LINES.items():
    pa = plan_a[str(n)]; win = pa["win"]
    raw = []
    for i in range(len(phrases)):
        s = sel[f"L{n:02d}_p{i}"]
        x, sr = sf.read(H / "phr_b/raw" / s["file"], dtype="float32"); assert sr == SR
        raw.append(trim(x, SR))
    tgt = [r["dur"] for r in pa["phrases"]]
    base = [float(np.clip(len(x) / SR / t, 0.87, 1.15)) for x, t in zip(raw, tgt)]
    gnom = [r["gap_after"] for r in pa["phrases"]]
    gmin = [GAPS[g][1] if i < len(phrases) - 1 else 0.0 for i, (_, _, g) in enumerate(phrases)]
    for extra in np.arange(1.0, 1.1201, 0.02):
        for gs in (1.0, 0.5, 0.0):
            gaps = [mn + (nm - mn) * gs if nm > 0 else 0.0 for nm, mn in zip(gnom, gmin)]
            total = sum(len(x) / SR / (b * extra) for x, b in zip(raw, base)) + sum(gaps)
            if total <= win:
                break
        if total <= win:
            break
    parts, rows, pos = [], [], 0.0
    for i, (x, b, gp) in enumerate(zip(raw, base, gaps)):
        y = atempo(x, b * extra); y, gain = level(y, SR); y = fade(y, SR)
        sf.write(H / "phr_b" / f"L{n:02d}_p{i}.wav", y, SR, subtype="PCM_16")
        rows.append(dict(i=i, text=phrases[i][0], tag=phrases[i][1], take=sel[f"L{n:02d}_p{i}"]["file"], tempo=round(b * extra, 3), start=round(pos, 3),
                         dur=round(len(y) / SR, 3), gap_after=round(gp, 3)))
        parts += [y, np.zeros(int(gp * SR), np.float32)]; pos += len(y) / SR + gp
    line = np.concatenate(parts).astype(np.float32)
    sf.write(H / "lines_b" / f"L{n:02d}.wav", line, SR, subtype="PCM_16")
    tot = len(line) / SR
    plan[n] = dict(n=n, start=pa["start"], win=win, total=round(tot, 3), slack=round(win - tot, 3), fits=tot <= win + 0.02, extra_tempo=round(float(extra), 2), phrases=rows)
    print(f"L{n:02d} win {win:.2f} total {tot:.2f} {'OK' if tot <= win + 0.02 else 'OVER'} extra {extra:.2f} tempos {[r['tempo'] for r in rows]}")
from windows import windows
T = windows(max(LINES))[-1]["next"] + 0.5   # same length as candidate A's timeline
tl = room_tone(int(T * SR), SR, -60.0, seed=7)
for n, p in plan.items():
    y, _ = sf.read(H / "lines_b" / f"L{n:02d}.wav", dtype="float32"); a = int(p["start"] * SR); tl[a:a + len(y)] += y
sf.write(H / "dub_B_timeline.wav", tl, SR, subtype="PCM_16")
json.dump(dict(engine="chatterbox multilingual, ref psi_ref.wav", lines=plan), open(H / "plan_b.json", "w"), ensure_ascii=False, indent=1)
print("fits", sum(p["fits"] for p in plan.values()), "/", len(plan))
