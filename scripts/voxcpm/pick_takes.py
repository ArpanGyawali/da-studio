"""Pick the best take of every line from several cleaned seed folders.
Best = fewest word errors (faster-whisper medium.en); tie -> the livelier take (pitch spread, voice_spread.measure).
Writes OUT/<line>.wav (copies) and OUT/picks.csv; lines where even the best take has word errors are marked CHECK.
Usage: python pick_takes.py LINES_FILE OUT DIR1 DIR2 [...]   (run with the voice_env interpreter, PATH incl. torch/lib)
"""
import csv, os, pathlib, re, shutil, sys, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from faster_whisper import WhisperModel
from voice_spread import measure

LANG = os.environ.get("LANG_PICK", "en")   # "hi": multilingual whisper + character error rate
lines_file, out, dirs = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), [pathlib.Path(d) for d in sys.argv[3:]]
out.mkdir(parents=True, exist_ok=True)
lines = [l.split("|", 1) for l in lines_file.read_text(encoding="utf-8-sig").splitlines() if l and not l.startswith("#")]
SAME = {"julianne": "juliane", "juliana": "juliane", "kepka": "koepcke", "mareea": "maria", "maria": "maria",
        "lahnsa": "lansa", "wahtseen": "hoatzin", "wahtseens": "hoatzins", "watsin": "hoatzin", "watsins": "hoatzins",
        "pookalpa": "pucallpa", "pucalpa": "pucallpa", "pangwahna": "panguana", "pangwana": "panguana",
        "shebohnya": "shebonya", "koosko": "cusco", "cuzco": "cusco", "kusco": "cusco", "vilhelm": "wilhelm",
        "ok": "okay", "dr": "doctor", "lancer": "lansa", "lanza": "lansa", "lanser": "lansa",
        "shabonya": "shebonya", "shebonia": "shebonya",
        "fiveth": "fifth", "twelveth": "twelfth", "oneth": "first", "twoth": "second", "threeth": "third"}
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()

def words(n):
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("" if n % 10 == 0 else " " + ONES[n % 10])
    if n < 1000: return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " and " + words(n % 100))
    if 1100 <= n < 2000 and n % 100: return words(n // 100) + " " + words(n % 100)   # years: 1971
    return words(n // 1000) + " thousand" + ("" if n % 1000 == 0 else " " + words(n % 1000))

def norm(s):
    s = s.lower().replace("-", " ").replace(",", "")
    s = re.sub(r"\d+", lambda m: words(int(m.group())), s)
    s = re.sub(r"(\w+)(st|nd|rd|th)\b", r"\1\2", s)
    return [SAME.get(w, w) for w in re.sub(r"[^a-z' ]", " ", s).split() if w not in ("and",)]

def norm_hi(s):
    s = unicodedata.normalize("NFC", s).replace("\u093c", "").replace("\u0901", "\u0902")  # drop nukta; chandrabindu -> anusvara
    return [c for c in s if unicodedata.category(c)[0] in "LM"]                         # letters and vowel signs only

def edits(r, h):
    d = list(range(len(h) + 1))
    for i, a in enumerate(r, 1):
        p, d[0] = d[0], i
        for j, b in enumerate(h, 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (a != b))
    return d[len(h)]

dev = os.environ.get("DEVICE", "cuda")
model = WhisperModel("medium" if LANG == "hi" else "medium.en", device=dev, compute_type="float16" if dev == "cuda" else "int8")
rows = []
for lid, text in lines:
    best = None
    for d in dirs:
        f = d / f"{lid}.wav"
        if not f.exists():
            continue
        segs, _ = model.transcribe(str(f), language=LANG, beam_size=5)
        hyp = " ".join(s.text for s in segs).strip()
        if LANG == "hi":   # character error rate in 5% steps; whisper spells Hindi names loosely
            r = norm_hi(text); e = round(edits(r, norm_hi(hyp)) / max(len(r), 1) * 20) / 20
        else:
            e = edits(norm(text), norm(hyp))
        sp = measure(str(f)).get("pitch_spread_st", 0.0)  # very short lines have no pitch score
        cand = (e, -sp, d.name, f, hyp)
        best = cand if best is None or cand[:2] < best[:2] else best
    if best is None:
        continue
    shutil.copy(best[3], out / f"{lid}.wav")
    rows.append({"id": lid, "take": best[2], "errors": best[0], "spread_st": round(-best[1], 2),
                 "flag": "CHECK" if best[0] > (0.15 if LANG == "hi" else 0) else "", "heard": best[4]})
    print(lid, best[2], best[0], round(-best[1], 2), flush=True)
with open(out / "picks.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print("CHECK:", [r["id"] for r in rows if r["flag"]])
