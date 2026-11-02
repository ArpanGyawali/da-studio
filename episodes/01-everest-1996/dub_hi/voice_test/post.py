"""raw/*.wav -> trimmed (+ tempo 0.92 for Chatterbox, as English onyx s3) -> -16 LUFS / -1.5 dBTP WAV + MP3
(the English narration's listening level), plus compare/<candidate>_compare.mp3 (a, b, c take 1, 1 s gaps).
Run in the wap-std chatterbox env (numpy, soundfile, librosa); ffmpeg from wap-studio's imageio-ffmpeg."""
import glob, json, re, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf, librosa
HERE = Path(__file__).resolve().parent
FF = sorted(glob.glob("/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/lib/python3*/site-packages/imageio_ffmpeg/binaries/ffmpeg*"))[-1]
TEMPO = {"cb_": 0.92}
def ff(*a):
    return subprocess.run([FF, "-hide_banner", "-nostdin", "-y", *map(str, a)], capture_output=True, text=True).stderr
def lufs(p):
    return json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", ff("-i", p, "-af", "loudnorm=print_format=json", "-f", "null", "-"), re.S).group(0))
def norm(src, stem):
    m = lufs(src)
    af = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    ff("-i", src, "-af", af, "-ar", 44100, "-ac", 1, "-c:a", "pcm_s16le", HERE / f"{stem}.wav")
    ff("-i", HERE / f"{stem}.wav", "-c:a", "libmp3lame", "-b:a", "192k", HERE / f"{stem}.mp3")
    return float(lufs(HERE / f"{stem}.mp3")["input_i"])
tmp = HERE / "raw" / "proc"; tmp.mkdir(exist_ok=True)
info = {}
for p in sorted((HERE / "raw").glob("*.wav")):
    y, sr = sf.read(p)
    _, (a, b) = librosa.effects.trim(y, top_db=40)
    pad = int(0.15 * sr)
    y = np.concatenate([np.zeros(pad), y[max(0, a - int(0.03 * sr)):min(len(y), b + int(0.05 * sr))], np.zeros(pad)])
    q = tmp / p.name; sf.write(q, y, sr, subtype="PCM_16")
    tempo = next((t for k, t in TEMPO.items() if p.name.startswith(k)), 1.0)
    if tempo != 1.0:
        q2 = tmp / f"tempo_{p.name}"; ff("-i", q, "-af", f"atempo={tempo}", "-c:a", "pcm_s16le", q2); q = q2
    stem = p.stem.replace("_t1", "_take1").replace("_t2", "_take2")
    out_l = norm(q, stem)
    yy, s2 = librosa.load(HERE / f"{stem}.wav", sr=None)
    f0, vf, _ = librosa.pyin(yy, fmin=60, fmax=400, sr=s2)
    info[stem] = {"final_s": round(len(yy) / s2, 2), "tempo": tempo, "mp3_lufs": round(out_l, 1),
                  "f0_median_hz": round(float(np.nanmedian(f0)), 1)}
    print(stem, info[stem], flush=True)
# combined comparisons: take 1 of a, b, c (and any dub lines) with 1 s gaps
(HERE / "compare").mkdir(exist_ok=True)
cands = sorted({re.sub(r"_d?[abc]_take\d$", "", s) for s in info})
for c, ids, suf in [(c, i, s) for c in cands for i, s in ((["a", "b", "c"], "compare"), (["da", "db", "dc"], "compare_dubscript"))]:
    if not (HERE / f"{c}_{ids[0]}_take1.wav").exists():
        continue
    parts = []
    for lid in ids:
        y, sr = sf.read(HERE / f"{c}_{lid}_take1.wav")
        parts += [y, np.zeros(sr)]
    x = np.concatenate(parts[:-1]); q = tmp / f"{c}_{suf}.wav"; sf.write(q, x, sr, subtype="PCM_16")
    ff("-i", q, "-c:a", "libmp3lame", "-b:a", "192k", HERE / "compare" / f"{c}_{suf}.mp3")
    print(suf, c, round(len(x) / sr, 1), "s")
json.dump(info, open(HERE / "raw" / "post_info.json", "w"), indent=1)
