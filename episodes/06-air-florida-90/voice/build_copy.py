"""script.md -> voice/lines.csv, recording_copy.md, lines_en.txt, lines_en_parts.txt and pauses.csv.
Run: python voice/build_copy.py   Re-run after any script.md wording change. Adapted from ep05; one variant only.
A line with a [PAUSE] inside it is split into parts (o13.1, o13.2) so the silence is exact.
"""
import csv, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "script.md"

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
RESPELL = {}                      # TTS input only
SKIP = set()
RADIO = {"c05", "c08", "c11", "t11", "f02", "f04", "f05", "w26", "r03"}   # cockpit words and very short lines: flat, never acted; four takes each
FALLBACK = {}
MOODS = {"1": "tense", "2": "tense", "3": "setup", "4": "tense", "5": "cold", "6": "tense", "7": "aftermath", "8": "aftermath", "9": "aftermath", "10": "close"}


def below100(n):
    return ONES[n] if n < 20 else TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else "")


def words(n):
    if n < 100:
        return below100(n)
    if n < 1000:
        h, r = divmod(n, 100)
        return ONES[h] + " hundred" + (" and " + below100(r) if r else "")
    th, r = divmod(n, 1000)
    return words(th) + " thousand" + ((" and " + below100(r) if r < 100 else " " + words(r)) if r else "")


def year(n):
    a, b = divmod(n, 100)
    return below100(a) + " " + (below100(b) if b >= 10 else ("oh " + ONES[b] if b else "hundred"))


def spoken(t):
    t = t.replace("2014", "twenty fourteen").replace("2025", "twenty twenty-five")   # not "two thousand and"
    t = re.sub(r"\b(\d{1,2}):(\d{2})\b", lambda m: words(int(m[1])) + " " + ("oh " + ONES[int(m[2])] if int(m[2]) < 10 else below100(int(m[2]))), t)
    t = re.sub(r"\b(20[012]\d|19\d\d)\b", lambda m: year(int(m[1])) if int(m[1]) < 2000 else words(int(m[1])), t)
    t = re.sub(r"\b\d+\b", lambda m: words(int(m[0])), t)
    return t


REF = re.compile(r"\s*\((?:[SRM]\d+|inference|question|framing)[^()]*\)")            # (S1) (S1, S7) (S1; on screen: "...") (R5)
SEC = re.compile(r"^## (?:(\d+)\. )?(.*?)(?: \(.*?\))?(?: · chapter.*)?$")
LINE = re.compile(r"^> \*\*([a-z]\d\d[a-z]?)\*\*(?: `[\d:]+`)? (.*)$")
INNER = re.compile(r"\s*\[(PAUSE|BEAT)(?:\s+([\d.]+)\s*s)?\]\s*")
AFTER = re.compile(r"\[(PAUSE|BEAT|HOLD|MIDROLL)(?:\s+([\d.]+)\s*s?)?[^\]]*\]")


def main():
    rows, sec, mood, cur, started, pending = [], "", "", None, False, []
    for raw in SCRIPT.read_text(encoding="utf-8").splitlines():
        if raw.startswith("## Narration direction"):
            break
        m = SEC.match(raw)
        if m and (m[1] or raw.startswith("## Close")):
            num = m[1] or "10"
            sec, mood, started = f"{num} {m[2]}", MOODS.get(num, "setup"), True
            continue
        m = LINE.match(raw)
        if m and started:
            t = re.sub(r"<!--.*?-->", "", m[2])
            t = re.sub(r"\s*\[VERIFY[^\]]*\]", "", t)
            t = REF.sub("", t).strip()
            pending += re.findall(r"\[(LOW|QUESTION)\]", t)
            t = re.sub(r"\s*\[(?:LOW|QUESTION)\]\s*", " ", t).strip()
            inner = [k + (f" {n}" if n else "") for k, n in INNER.findall(t)]
            parts = [spoken(p.strip()) for p in INNER.split(t)[::3]] if inner else [spoken(t)]
            cue = pending + (["FLAT"] if m[1] in RADIO else [])
            pending = []
            cur = {"id": m[1], "sec": sec, "mood": mood, "cue": " ".join(cue), "raw": INNER.sub(" ", t),
                   "parts": parts, "inner": inner, "after": []}
            if m[1] not in SKIP:
                rows.append(cur)
            if m[1] in FALLBACK:
                for fid, ftxt in FALLBACK[m[1]]:
                    rows.append({"id": fid, "sec": sec, "mood": mood, "cue": "FALLBACK", "raw": ftxt, "parts": [ftxt],
                                 "inner": [], "after": ["BEAT 1.5"] if fid == "k22f" else []})
            continue
        if started and raw.startswith("["):
            pending += re.findall(r"\[(LOW|QUESTION)\]", raw)      # delivery cue for the NEXT line
            if cur:
                for kind, n in AFTER.findall(raw):
                    cur["after"].append(kind + (f" {n}" if n else ""))
    for r in rows:
        r["text"] = " ".join(r["parts"])
        r["after_s"] = " ".join(f"[{a}]" for a in r["after"])
        r["inner_s"] = " ".join(f"[{a}]" for a in r["inner"])

    def tts(s):
        for k, v in RESPELL.items():
            s = s.replace(k, v)
        return s

    with open(HERE / "lines.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "text", "cue", "pause_inside", "pause_after", "section", "script_text"])
        for r in rows:
            w.writerow([r["id"], r["text"], r["cue"], r["inner_s"], r["after_s"], r["sec"], r["raw"]])
    (HERE / "lines_en.txt").write_text("".join(f"{r['id']}|{r['text']}\n" for r in rows), encoding="utf-8")
    part_lines = []
    for r in rows:
        if len(r["parts"]) == 1:
            part_lines.append(f"{r['id']}|{tts(r['parts'][0])}")
        else:
            part_lines += [f"{r['id']}.{k}|{tts(p)}" for k, p in enumerate(r["parts"], 1)]
    (HERE / "lines_en_parts.txt").write_text("\n".join(part_lines) + "\n", encoding="utf-8")

    out = ["# Recording copy: Air Florida Flight 90 (episode 06), English narration", "",
           "Generated by `build_copy.py` from `../script.md` v2, approved 24 Dec 2026 (cues and source tags stripped; numbers written as spoken).",
           "Do not hand-edit; edit `script.md` and re-run. The planned pauses are in `../pauses.csv`.", "",
           "- Cue column: FLAT = quiet and even, never acted (the cockpit words and the shortest lines); LOW = once only; QUESTION = the question.",
           "- `inside` = a planned silence inside the line, recorded in two parts.",
           "- There is no spoken subscribe line in this episode.", ""]
    last = None
    for r in rows:
        if r["sec"] != last:
            out += ["", f"## {r['sec']} · mood: {r['mood']}", "", "| id | cue | text | inside | after |", "| --- | --- | --- | --- | --- |"]
            last = r["sec"]
        out.append(f"| {r['id']} | {r['cue']} | {' // '.join(r['parts'])} | {r['inner_s']} | {r['after_s']} |")
    (HERE / "recording_copy.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    # the pause plan: what the script marks, plus the extra room the pictures need
    EXTRA = {"o04": ("BEAT 0.4", "title rides over the moving river"), "o16": ("BEAT 0.6", "sting; cut into the take-off roll"),
             "f07": ("BEAT 1", "ice closes; mid-roll point"), "s15": ("BEAT 0.8", "rotor grows; mid-roll point"),
             "g07": ("HOLD 2", "74 lights: 73 go grey, one stays; mid-roll point"), "r05": ("BEAT 1", "empty river; music out"),
             "a04": ("HOLD 2.5", "the Rewind, no words under it"), "n21": ("BEAT 1", "the rope leaves the hand")}
    with open(HERE.parent / "pauses.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "where", "current", "proposed", "on_screen", "verdict"])
        for r in rows:
            for k in r["inner"]:
                w.writerow([r["id"], "inside", k, k, "", "keep: recorded in two parts"])
            now = " + ".join(x for x in r["after"] if x != "MIDROLL")
            if r["id"] in EXTRA:
                w.writerow([r["id"], "after", now, EXTRA[r["id"]][0], EXTRA[r["id"]][1], "set for the picture"])
            elif now:
                w.writerow([r["id"], "after", now, now, "see script.md cue", "keep: the picture moves"])
    nw = sum(len(r["text"].split()) for r in rows if r["cue"] != "FALLBACK")
    print(len(rows), "lines;", len(part_lines), "parts;", nw, "spoken words")
    for r in rows:
        if re.search(r"\d", r["text"]):
            print("DIGITS LEFT:", r["id"], r["text"])


main()
