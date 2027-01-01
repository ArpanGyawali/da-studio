"""Expressive retakes, asked for by the creator on 31 Dec 2026: same words, same voice, more feeling where the story needs it.
  python expressive.py record OUT_DIR [--only x05]   one paid request per passage; finished ones are skipped
  python expressive.py cut OUT_DIR PARTS_DIR          one wav per line, same names as before
"""
import pathlib, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
H = pathlib.Path(__file__).resolve().parent
T = dict(l.split("|", 1) for l in (H / "lines_en_parts.txt").read_text(encoding="utf-8").splitlines() if "|" in l)
B = "Low, close, warm documentary narrator, telling a true story he deeply cares about; expressive and human, natural pauses, never shouting; "
Q = "; quoted words in the same voice, felt but with no accent"
X = {
 "x01": ("o01 o02 o03 o04", "tense and gripping from the first word; a hard, quiet stop on 'He says no'; then genuinely wondering who is right"),
 "x02": ("o09 o10 o11 o12 o13", "danger rising; slower and lower, as if this could end them all; real worry"),
 "x03": ("t03 t04 t05", "alarm as the water pours in, then growing admiration and exhaustion"),
 "x04": ("c04 c05 c06 c07", "cold and official for Shackleton's words, then real sadness held back; tender and hurt on the diary line" + Q),
 "x05": ("e04 e05 e06 e07 e08", "hopeful, then suspense on the question, then a small warm smile at the word Yes" + Q),
 "x06": ("v05 v06 v07 v08 v09", "exhausted relief at the line of clear sky, then slow horror as he understands; awe and fear, breathless effort; then, very softly, relief on 'She lives'"),
 "x07": ("l05 l06 l07 l08", "hushed and serious; quiet weight and trust on 'I am leaving you in charge of this party'; quiet astonishment at the name" + Q),
 "x08": ("l15 l16 l17", "strain of waiting, then real joy and relief that all are alive; then the voice falls, slow and mournful for the three who died"),
 "x09": ("d02 d03 d04 d05 d06", "disbelief underneath; each name given its own weight; quiet hurt on 'And Harry McNish'; a puzzled, honest 'Why?'"),
 "x10": ("w01 w02 w04 w06 w07 w08", "deep compassion, sorrowful and gentle; 'Shackleton killed my cat' broken and quiet, an old man's hurt; then thoughtful" + Q),
 "x11": ("w09 w10 w11 w12 w13", "respectful and moved; a gentle, warm smile at the bronze cat; quiet pride at the medal"),
 "x13": ("o21 o22 o23 o24 o25 o26 o27 o28 o29 o30 o31 o32 o33", "urgent and gripping from the very first word; a shock on 'lets go'; hard and quiet on 'He says no'; a real, pressing question; then a confident promise of a great story, warm and weighty; then danger rising, lower and tighter; real worry by the end"),
 "x12": ("z01 z02 z03 z04 z05", "intimate, speaking to one person; torn between the two men; feeling builds, then a slow, sincere last question"),
}
X = {k: ([i for i in ids.split() if i in T], s) for k, (ids, s) in X.items()}
if __name__ == "__main__":
    cmd, out = sys.argv[1], pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    only = set(sys.argv[sys.argv.index("--only") + 1].split(",")) if "--only" in sys.argv else set(X)
    lf = out / "passages.txt"; lf.write_text("".join(f"{k}|{' '.join(T[i] for i in ids)}\n" for k, (ids, _) in X.items()), encoding="utf-8", newline="\n")
    if cmd == "record":
        def go(k):
            r = subprocess.run([sys.executable, "-I", "-X", "utf8", str(H / "gemini_tts.py"), str(out), "--lines", str(lf), "--only", k, "--style", B + X[k][1]], capture_output=True, text=True)
            return (r.stdout + r.stderr).strip().replace("\n", " ")
        with ThreadPoolExecutor(4) as p:
            for s in p.map(go, sorted(only)): print(s, flush=True)