"""Candidate A: Kokoro hm_psi, phrase-directed. Renders every phrase of direction.LINES, fits each line into
its window (windows.py), assembles lines and a 0..T timeline on room tone.
Outputs: phr_a/LNN_pK.wav (final phrase takes, trimmed, levelled), lines_a/LNN.wav, plan_a.json, dub_A_timeline.wav"""
import json, sys, time
from pathlib import Path
import numpy as np, soundfile as sf, torch
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H)); sys.path.insert(0, str(H.parent))
from direction import LINES, STYLE, GAPS
from windows import windows
from pron import g2p
from alib import trim, fade, level, room_tone
from kokoro import KModel, KPipeline
SR = 24000
OLD = "/data/gpfs/projects/punim0401/Arpan/wap-std/envs/hf_cache/hub/models--hexgrad--Kokoro-82M/snapshots/f3ff3571791e39611d31c381e3a41a3af07b4987"
VOICE = "/data/gpfs/projects/punim0406/hf_cache_da/hub/models--hexgrad--Kokoro-82M/snapshots/f3ff3571791e39611d31c381e3a41a3af07b4987/voices/hm_psi.pt"
torch.set_num_threads(8)
model = KModel(repo_id="hexgrad/Kokoro-82M", config=f"{OLD}/config.json", model=f"{OLD}/kokoro-v1_0.pth").eval()
pipe = KPipeline(lang_code="h", repo_id="hexgrad/Kokoro-82M", model=model)
pack = pipe.load_voice(VOICE)
cache, gen_t, aud_t = {}, 0.0, 0.0
def render(text, speed):
    global gen_t, aud_t
    k = (text, round(speed, 3))
    if k not in cache:
        ps, notes = g2p(text)
        t = time.time()
        with torch.no_grad():
            x = KPipeline.infer(model, ps, pack, speed).audio.cpu().numpy().flatten()
        gen_t += time.time() - t; aud_t += len(x) / SR
        x = trim(x, SR)
        cache[k] = (x, ps, notes)
    return cache[k]
def gap(code, gs):
    nom, mn = GAPS[code]; return mn + (nom - mn) * gs
WIN = {w["n"]: w for w in windows(max(LINES))}
plan, T = {}, WIN[max(LINES)]["next"] + 0.5
for n, phrases in LINES.items():
    w = WIN[n]
    for k in range(0, 40):
        gs = max(0.0, 1 - 0.25 * k)
        sp = [min(STYLE[t][0] + 0.01 * k, STYLE[t][1]) for _, t, _ in phrases]
        xs = [render(p, s) for (p, _, _), s in zip(phrases, sp)]
        gaps = [gap(g, gs) if i < len(phrases) - 1 else 0.0 for i, (_, _, g) in enumerate(phrases)]
        total = sum(len(x[0]) for x in xs) / SR + sum(gaps)
        at_max = all(s >= STYLE[t][1] - 1e-9 for s, (_, t, _) in zip(sp, phrases)) and gs == 0
        if total <= w["win"] or at_max:
            break
    parts, pos, rows = [], 0.0, []
    for i, ((p, t, g), s, (x, ps, notes), gp) in enumerate(zip(phrases, sp, xs, gaps)):
        y, gain = level(x, SR)
        y = fade(y, SR)
        sf.write(H / "phr_a" / f"L{n:02d}_p{i}.wav", y.astype(np.float32), SR, subtype="PCM_16")
        rows.append(dict(i=i, text=p, tag=t, speed=round(s, 3), start=round(pos, 3), dur=round(len(y) / SR, 3), gap_after=round(gp, 3),
                         level_gain_db=round(float(gain), 1), ps=ps, g2p_notes=notes))
        parts += [y, np.zeros(int(gp * SR), np.float32)]
        pos += len(y) / SR + gp
    line = np.concatenate(parts).astype(np.float32)
    sf.write(H / "lines_a" / f"L{n:02d}.wav", line, SR, subtype="PCM_16")
    plan[n] = dict(n=n, start=w["start"], win=w["win"], win_end=w["win_end"], eng_dur=round(w["eng_end"] - w["start"], 3), total=round(total, 3),
                   slack=round(w["win"] - total, 3), fits=total <= w["win"] + 1e-6, gap_scale=gs, step=k, phrases=rows,
                   text=" ".join(p for p, _, _ in phrases), why=w["why"])
    print(f"L{n:02d} win {w['win']:.2f} total {total:.2f} {'OK' if total <= w['win'] else 'OVER'} step {k} gs {gs:.2f} speeds {[round(s,2) for s in sp]}", flush=True)
tl = room_tone(int(T * SR), SR, -60.0, seed=7)
for n, p in plan.items():
    y, _ = sf.read(H / "lines_a" / f"L{n:02d}.wav", dtype="float32")
    a = int(p["start"] * SR); tl[a:a + len(y)] += y
sf.write(H / "dub_A_timeline.wav", tl, SR, subtype="PCM_16")
json.dump(dict(engine="kokoro hm_psi", T=T, gen_s=round(gen_t, 1), audio_s=round(aud_t, 1), lines=plan), open(H / "plan_a.json", "w"), ensure_ascii=False, indent=1)
print(f"rendered {aud_t:.0f} s audio in {gen_t:.0f} s; fits {sum(p['fits'] for p in plan.values())}/{len(plan)}")
