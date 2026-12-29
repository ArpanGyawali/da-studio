"""Single-line retakes the creator asked for (30 Dec 2026): retake_shorts.py TAKES_DIR [ids]. One paid request a line; the old take is kept as <id>_old.wav."""
import pathlib, subprocess, sys
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
H = pathlib.Path(__file__).resolve().parent; D = pathlib.Path(sys.argv[1]); R = D / "retakes"; R.mkdir(exist_ok=True)
JOBS = {"s3-11": ("Iapetus", "Anti-ice.", "A young American airline pilot reading one checklist item aloud, slow and very clearly pronounced: AN-tie, then ICE with a crisp S sound at the end; plain, never theatrical"),
        "s5-08": ("Algenib", "Then a helicopter comes. The rope reaches a man beside her.", "Low, close and grave documentary narrator, urgent and intense, brisk pace with short pauses, never theatrical; every word clearly separated, no linking between words")}
ids = sys.argv[2:] or list(JOBS); m = [(n, WhisperModel(n, device="cpu", compute_type="int8", cpu_threads=8)) for n in ("medium.en", "small.en")]
for i in ids:
    voice, text, style = JOBS[i]; (R / "lines.txt").write_text(f"{i}|{text}\n", "utf-8")
    if subprocess.run([sys.executable, "-I", "-X", "utf8", str(H.parents[1] / "voice" / "gemini_tts.py"), str(R), "--lines", str(R / "lines.txt"), "--voice", voice, "--style", style]).returncode: sys.exit(1)
    y, sr = sf.read(R / f"{i}.wav"); h = sr // 100; e = np.array([np.sqrt((y[q:q + h] ** 2).mean()) for q in range(0, len(y) - h, h)]); on = np.where(e > np.percentile(e, 95) * .04)[0]
    y = y[max(0, on[0] - 4) * h:(on[-1] + 10) * h]; f = D / "lines" / f"{i}.wav"; o = f.with_name(f"{i}_old.wav")
    if not o.exists(): f.rename(o)
    sf.write(f, y, sr); print(i, round(len(y) / sr, 2), "s; script:", text)
    for n, w in m: print("  ", n, "|", "".join(s.text for s in w.transcribe(str(f), beam_size=5, condition_on_previous_text=False)[0]), flush=True)
