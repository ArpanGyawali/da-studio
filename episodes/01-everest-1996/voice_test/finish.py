"""Join, MP3 and measure the voice test (run with the wap-std chatterbox env's python: librosa, torch).

    PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python
    $PY finish.py join [folder name]   # full/0*.wav -> full/FULL_everest_1996_voiceA.wav (1.2 s room tone between sections)
    $PY finish.py join full_story FULL_everest_1996_story.wav     # the storyteller narration
    $PY finish.py mp3 F...    # two-pass loudnorm to -16 LUFS / -1.5 dBTP, 44.1 kHz 192 kbps mp3 next to each wav
    $PY finish.py measure F...  # length, words per minute, pitch median/spread (librosa pyin)

Imports wap-studio's tools read-only (ffmpeg binary, room tone); writes only in this folder.
"""
import json
import re
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, "/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/tools")
from tts import ffmpeg_bin, room_tone  # noqa: E402
from tts_text import parse_recording_copy, PAUSE  # noqa: E402

SR = 24000
SECTION_GAP = 1.2


def ff(*a):
    return subprocess.run([ffmpeg_bin(), "-hide_banner", "-nostdin", "-y", *map(str, a)],
                          capture_output=True, text=True).stderr


def read(p):
    with wave.open(str(p)) as w:
        assert w.getframerate() == SR and w.getnchannels() == 1
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0


def write(p, x):
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).round().astype("<i2").tobytes())


def join(folder="full", name="FULL_everest_1996_voiceA.wav"):
    parts = sorted(HERE.glob(f"{folder}/0*_*.wav"))
    gap = room_tone(int(SECTION_GAP * SR), SR, -60.0, seed=99).numpy()
    out = []
    for i, p in enumerate(parts):
        out.append(read(p))
        if i < len(parts) - 1:
            out.append(gap)
    x = np.concatenate(out)
    dst = HERE / folder / name
    write(dst, x)
    print(f"{dst.name}: {len(parts)} sections, {len(x) / SR:.1f} s ({len(x) / SR / 60:.2f} min)")


def lufs(p):
    err = ff("-i", p, "-af", "loudnorm=print_format=json", "-f", "null", "-")
    return json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", err, re.S).group(0))


def mp3(paths):
    for p in map(Path, paths):
        m = lufs(p)
        dst = p.with_suffix(".mp3")
        ff("-i", p, "-af", f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
           f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true",
           "-ar", 44100, "-c:a", "libmp3lame", "-b:a", "192k", dst)
        print(f"{dst.name}: source {float(m['input_i']):.1f} LUFS -> mp3 {float(lufs(dst)['input_i']):.1f} LUFS")


def spoken_words():
    """{section stem: word count} from recording_copy.md (pauses removed)."""
    secs = parse_recording_copy((HERE / "recording_copy.md").read_text())
    return {s.stem: len(PAUSE.sub(" ", " ".join(s.paragraphs)).split()) for s in secs}


def measure(paths):
    import librosa
    words = spoken_words()
    for p in map(Path, paths):
        y, sr = librosa.load(p, sr=None, mono=True)
        secs = len(y) / sr
        stem = p.stem
        n = sum(words.values()) if stem.startswith("FULL") else words.get(stem, words["01_cold_open"])
        f0, voiced, _ = librosa.pyin(y[: sr * 120], fmin=60, fmax=400, sr=sr, frame_length=1024)
        f = f0[voiced & ~np.isnan(f0)]
        st = 12 * np.log2(f / np.median(f))
        print(f"{p.name}: {secs:.1f} s, {n} words, {n / secs * 60:.0f} wpm overall, "
              f"f0 median {np.median(f):.0f} Hz, spread {np.std(st):.2f} st")


if __name__ == "__main__":
    cmd, rest = sys.argv[1], sys.argv[2:]
    {"join": lambda: join(*rest), "mp3": lambda: mp3(rest), "measure": lambda: measure(rest)}[cmd]()
