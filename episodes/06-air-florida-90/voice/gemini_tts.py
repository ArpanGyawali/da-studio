"""Render narration lines with Gemini TTS, as an alternative to VoxCPM2. One wav per part, same names as the Spartan kit,
so pick_ep06.py and assemble_ep06.py work on either. The key is read from GEMINI_API_KEY or da-studio/.env, never printed.
Usage: python gemini_tts.py OUT_DIR --voice Charon [--only o01,o02] [--style "..."] [--model gemini-3.8-flash-tts]
Request shape: https://aistudio.google.com/docs/speech-generation (read 24 Dec 2026). Existing files are skipped.
"""
import argparse, base64, json, os, pathlib, sys, time, urllib.error, urllib.request
HERE = pathlib.Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument("out"); ap.add_argument("--voice", default="Charon"); ap.add_argument("--only", default="")
ap.add_argument("--model", default="gemini-3.8-flash-tts")
ap.add_argument("--style", default="calm, low, restrained documentary narrator; unhurried; never theatrical")
a = ap.parse_args()
key = os.environ.get("GEMINI_API_KEY", "")
env = HERE.parents[2] / ".env"
if not key and env.exists():
    for l in env.read_text(encoding="utf-8-sig").splitlines():
        if l.strip().startswith("GEMINI_API_KEY="):
            key = l.split("=", 1)[1].strip().strip("\"'")
if not key:
    sys.exit("No GEMINI_API_KEY in the environment or in da-studio/.env")
only = {x for x in a.only.split(",") if x}
out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
for line in (HERE / "lines_en_parts.txt").read_text(encoding="utf-8").splitlines():
    if "|" not in line:
        continue
    pid, text = line.split("|", 1)
    f = out / f"{pid}.wav"
    if (only and pid not in only and pid.split(".")[0] not in only) or f.exists():
        continue
    body = {"model": a.model,
            "input": [{"type": "user_input", "content": [{"type": "text", "text": text,
                       "annotations": [{"type": "speech_metadata", "style": a.style}]}]}],
            "response_format": {"type": "audio"}, "generation_config": {"speech_config": [{"voice": a.voice}]}}
    req = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/interactions", json.dumps(body).encode(),
                                 {"Content-Type": "application/json", "x-goog-api-key": key})
    for n in range(4):
        try:
            r = json.load(urllib.request.urlopen(req, timeout=120)); break
        except urllib.error.HTTPError as e:
            msg = e.read().decode("utf-8", "replace")[:300].replace(key, "***")
            if e.code in (429, 500, 503) and n < 3:
                time.sleep(15 * (n + 1)); continue
            sys.exit(f"{pid}: HTTP {e.code} {msg}")
    audio = [c["data"] for s in r.get("steps", []) for c in s.get("content", []) if c.get("type") == "audio"]
    if not audio:
        sys.exit(f"{pid}: no audio in the reply")
    f.write_bytes(base64.b64decode(audio[0])); print(pid, a.voice, flush=True)
