"""Transcribe every reused narration piece of each Short's finished voice track on its own (its placed span
+-0.1 s) and compare with the words it should contain, so a clipped word at a partial-line cut shows up.
NEW lines are checked once recorded (placeholders are skipped).
    HF_HUB_OFFLINE=1 /data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/bin/python join_check.py
"""
import difflib, json, sys, tempfile, wave
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "01-everest-1996" / "voice_test"))
from slicecheck import words  # noqa: E402
from faster_whisper import WhisperModel
HERE = Path(__file__).resolve().parent
A = Path("/data/gpfs/projects/punim0406/da_shorts/ep02/audio")
GLOSS = ("Hilaree Nelson, Manaslu, Jim Morrison, Anup Rai, Jost Kobusch, Himalayan Database, Camp Three, C3, C4, "
         "Sankhuwasabha, Kantipur, Sherpa.")
# Whisper's usual mishearings of unchanged lines (not join errors): spoken numbers vs digits, names.
SAME = {"10": "ten", "42": "fortytwo", "1000": "thousand", "13": "thirteen", "400": "four hundred"}
model = WhisperModel("small.en", device="cpu", compute_type="int8")
report, bad = {}, 0
for tlp in sorted((HERE / "timelines").glob("s?_*.json")):
    if tlp.stem.endswith("_mix") or tlp.stem.endswith("_hi"):
        continue  # the Hindi Short is word-checked in Hindi by voice_hi/asr_pick_hi.py
    tl = json.load(open(tlp))
    with wave.open(str(A / f"{tl['slug']}_voice.wav")) as w:  # 24-bit mono
        sr, raw = w.getframerate(), w.readframes(w.getnframes())
    b = np.frombuffer(raw, np.uint8).reshape(-1, 3)
    x = (b[:, 0].astype(np.int32) | (b[:, 1].astype(np.int32) << 8) | (b[:, 2].astype(np.int32) << 16))
    x = np.where(x >= 1 << 23, x - (1 << 24), x).astype(np.float64) / (1 << 23)
    rows = []
    for a in tl["audio"]:
        if a["kind"] != "REUSE" and not a.get("file"):
            continue  # an unrecorded placeholder
        end = a["at"] + (a["srcOut"] - a["srcIn"] if a["kind"] == "REUSE" else a["dur"])
        s0, s1 = max(0, int((a["at"] - 0.1) * sr)), int((end + 0.1) * sr)
        with tempfile.NamedTemporaryFile(suffix=".wav") as tf:
            with wave.open(tf.name, "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
                w.writeframes((np.clip(x[s0:s1], -1, 1) * 32767).astype(np.int16).tobytes())
            segs, _ = model.transcribe(tf.name, beam_size=5, language="en", initial_prompt=GLOSS,
                                       condition_on_previous_text=False, vad_filter=False)
            heard = " ".join(s.text.strip() for s in segs)
        want, got = words(a["text"]), words(heard)
        ok = want == got
        bad += not ok
        diff = [f"{' '.join(want[i1:i2]) or '-'} -> {' '.join(got[j1:j2]) or '-'}"
                for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=want, b=got, autojunk=False).get_opcodes() if op != "equal"]
        first_last = (got[:1], got[-1:])
        rows.append({"seg": a["seg"], "kind": a["kind"], "line": a.get("line"), "ok": ok, "heard": heard, "diff": diff,
                     "first_last_ok": bool(got) and got[0] == want[0] and got[-1] == want[-1]})
        print(f"{tl['slug']:14} {a['seg']:5} {'OK  ' if ok else 'DIFF'} {heard}" + (f"   [{'; '.join(diff)}]" if diff else ""))
    report[tl["slug"]] = rows
(HERE / "timelines" / "join_check.json").write_text(json.dumps(report, indent=1, ensure_ascii=False) + "\n")
print("pieces that differ:", bad)
