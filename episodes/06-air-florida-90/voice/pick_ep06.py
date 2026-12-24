"""Pick the best take of every ep06 part from the cleaned seed folders (the ep04 rule, scripts/voxcpm/pick_takes.py):
fewest ASR word errors (faster-whisper medium.en), tie -> the livelier take (larger pitch spread).
Flat lines (cockpit words, very short lines) reverse the tie-break: among the cleanest takes the FLATTER one wins, and of two
equally flat the lower-pitched (the script asks for flat, unhurried, slightly lower, never acted).
Writes OUT/<part>.wav, OUT/picks.csv (the chosen take) and OUT/takes.csv (every take, so lines where all takes are
poor can be listed). Usage: python pick_ep06.py LINES_PARTS OUT DIR1 DIR2 [...]   env DEVICE=cpu|cuda
"""
import csv, os, pathlib, re, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "scripts"))
from faster_whisper import WhisperModel
from voice_spread import measure

RADIO = {"c05", "c08", "c11", "t11", "f02", "f04", "f05", "w26", "r03"}
lines_file, out, dirs = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), [pathlib.Path(d) for d in sys.argv[3:]]
out.mkdir(parents=True, exist_ok=True)
lines = [l.split("|", 1) for l in lines_file.read_text(encoding="utf-8-sig").splitlines() if l and not l.startswith("#")]
SAME = {"atcheson": "atchison", "acheson": "atchison", "atchinson": "atchison", "alistair": "alastair", "alister": "alastair",
        "alasdair": "alastair", "ogdon": "ogden", "per": "percent", "cent": "", "ok": "okay", "metres": "meters",
        "kilometres": "kilometers", "millimetre": "millimeter", "aeroplane": "airplane", "tyres": "tires",
        "programme": "program", "mayday": "mayday", "didcott": "didcot", "8ds": "eight ds", "takeoff": "take off",
        "copilot": "co pilot", "halfway": "half way", "airfield": "air field", "storeman": "store man",
        "windscreen": "wind screen", "signoff": "sign off", "firefighters": "fire fighters", "frostbite": "frost bite",
        "overtime": "over time", "tonnes": "tons", "tonne": "ton", "onto": "on to", "km": "kilometers",
        "kilometer": "kilometers", "catalog": "catalogue", "countryside": "country side", "doorway": "door way", "minus": "minus",
        "naw": "no", "nah": "no", "stylie": "stiley", "styley": "stiley", "stile": "stiley", "olean": "olian",
        "moustache": "mustache", "grey": "gray", "mic": "mike", "riverbank": "river bank",
        "takeoffs": "take offs"}
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def words(n):
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("" if n % 10 == 0 else " " + ONES[n % 10])
    if n < 1000: return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " " + words(n % 100))
    if 1100 <= n < 2000 and n % 100: return words(n // 100) + " " + words(n % 100)
    return words(n // 1000) + " thousand" + ("" if n % 1000 == 0 else " " + words(n % 1000))


def norm(s):
    s = s.lower().replace("-", " ").replace(",", "").replace("%", " percent").replace("'", "").replace("\u2019", "")
    s = s.replace("111s", "one elevens").replace("111", "one eleven")
    s = s.replace("5390", "five three nine zero").replace("1.8", "one point eight").replace("2/3", "two thirds")
    s = re.sub(r"(\d{1,2}):(\d\d)", lambda m: words(int(m[1])) + " " + words(int(m[2])), s)
    s = re.sub(r"(\d+)(st|nd|rd|th)\b", lambda m: {"10": "tenth"}.get(m[1], m[0]), s)
    s = re.sub(r"\d+", lambda m: words(int(m.group())), s)
    toks = []
    for w in re.sub(r"[^a-z' ]", " ", s).split():
        toks += SAME.get(w, w).split()
    return [w for w in toks if w != "and"]


def edits(r, h):
    d = list(range(len(h) + 1))
    for i, a in enumerate(r, 1):
        p, d[0] = d[0], i
        for j, b in enumerate(h, 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (a != b))
    return d[len(h)]


dev = os.environ.get("DEVICE", "cuda")
model = WhisperModel("medium.en", device=dev, compute_type="float16" if dev == "cuda" else "int8")
picks, takes = [], []
for pid, text in lines:
    radio = pid.split(".")[0] in RADIO
    best = None
    for d in dirs:
        f = d / f"{pid}.wav"
        if not f.exists():
            continue
        segs, _ = model.transcribe(str(f), language="en", beam_size=5)
        hyp = " ".join(s.text for s in segs).strip()
        e = edits(norm(text), norm(hyp))
        m = measure(str(f))
        sp, med = m.get("pitch_spread_st", 0.0), m.get("median_hz", m.get("pitch_median_hz", 0.0))
        takes.append({"part": pid, "take": d.name, "errors": e, "spread_st": round(sp, 2), "median_hz": round(med or 0, 1), "heard": hyp})
        key = (e, round(sp, 1), med or 0) if radio else (e, -sp)
        if best is None or key < best[0]:
            best = (key, d.name, f, hyp, e, sp)
    if best is None:
        print("MISSING", pid, flush=True); continue
    shutil.copy(best[2], out / f"{pid}.wav")
    picks.append({"part": pid, "take": best[1], "errors": best[4], "spread_st": round(best[5], 2),
                  "flag": "CHECK" if best[4] > 0 else "", "heard": best[3]})
    print(pid, best[1], best[4], round(best[5], 2), flush=True)
for name, rows in (("picks.csv", picks), ("takes.csv", takes)):
    with open(out / name, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print("CHECK:", [r["part"] for r in picks if r["flag"]])
# Parts where EVERY take has word errors: listen to these (often a spelling the word check does not know) or re-render.
rep = [f"{len(picks)} parts picked from {len(dirs)} take folders; parts where every take has word errors: "
       f"{sum(1 for r in picks if r['flag'])}", ""]
want = dict(lines)
for r in picks:
    if r["flag"]:
        rep.append(f"{r['part']}  script: {want[r['part']]}")
        rep += [f"    {t['take']}: {t['errors']} errors, heard: {t['heard']}" for t in takes if t["part"] == r["part"]]
(out / "report.txt").write_text("\n".join(rep) + "\n", encoding="utf-8")
