"""Render narration lines with Gemini TTS, as an alternative to VoxCPM2. One wav per part, same names as the Spartan kit,
so pick_ep07.py and assemble_ep07.py work on either. The key is read from GEMINI_PAID_KEY (Windows
user variable), else GEMINI_API_KEY or da-studio/.env (free), never printed. Record once; use --only for lines that fail a check.
Usage: python gemini_tts.py OUT_DIR --voice Algenib [--only o01,o02] [--style "..."] [--model gemini-3.8-flash-tts]
Request shape: https://aistudio.google.com/docs/speech-generation (read 24 Dec 2026). Existing files are skipped.
"""
import argparse, base64, json, os, pathlib, sys, time, urllib.error, urllib.request
HERE = pathlib.Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument("out"); ap.add_argument("--voice", default="Algenib"); ap.add_argument("--only", default="")
ap.add_argument("--model", default="gemini-3.8-flash-tts")
ap.add_argument("--style", default="", help="replaces the chapter style below")
ap.add_argument("--base", default="", help="replaces the shared base below, keeps the chapter moods")
ap.add_argument("--lines", default="", help="lines file; gemini_passages.py passes its own")
a = ap.parse_args()
# One base for the whole film, a few words per chapter: a changed style moved the pitch by two semitones in the test.
BASE = a.base or "Low, close and grave documentary narrator, unhurried, never theatrical"
MOOD = {"1": "controlled urgency", "2": "tension held underneath", "3": "steady, with quiet dread", "4": "dry and thoughtful", "5": "spare and cold", "6": "quiet and close",
        "7": "quiet urgency", "8": "slower, plain, letting the words do the work", "9": "fair and thoughtful, taking no side", "10": "gentle and restrained", "11": "slow and direct, to one person"}
import csv
ROWS = {r["id"]: r for r in csv.DictReader(open(HERE / "lines.csv", encoding="utf-8"))}
def style_for(pid, text):
    if a.style: return a.style
    q = "; read the quoted words plainly, without acting and without an accent" if '"' in text else ""
    ch = pid.split("-")[0] if "-" in pid else ROWS[pid.split(".")[0]]["section"].split()[0]
    return a.style or f"{BASE}; {MOOD[ch]}{q}"
key = os.environ.get("GEMINI_PAID_KEY", "")
if not key and os.name == "nt":   # the creator's Windows user variable; a program opened before it was set does not see it
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
            key = winreg.QueryValueEx(k, "GEMINI_PAID_KEY")[0].strip()
    except OSError:
        pass
print("key:", "paid" if key else "GEMINI_API_KEY (free)", flush=True)
key = key or os.environ.get("GEMINI_API_KEY", "")
env = HERE.parents[2] / ".env"
if not key and env.exists():
    for l in env.read_text(encoding="utf-8-sig").splitlines():
        if l.strip().startswith("GEMINI_API_KEY="):
            key = l.split("=", 1)[1].strip().strip("\"'")
if not key:
    sys.exit("No GEMINI_API_KEY in the environment or in da-studio/.env")
only = {x for x in a.only.split(",") if x}
out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
for line in (pathlib.Path(a.lines) if a.lines else HERE / "lines_en_parts.txt").read_text(encoding="utf-8").splitlines():
    if "|" not in line:
        continue
    pid, text = line.split("|", 1)
    f = out / f"{pid}.wav"
    if (only and pid not in only and pid.split(".")[0] not in only) or f.exists():
        continue
    body = {"model": a.model,
            "input": [{"type": "user_input", "content": [{"type": "text", "text": text,
                       "annotations": [{"type": "speech_metadata", "style": style_for(pid, text)}]}]}],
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
