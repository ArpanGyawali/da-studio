"""script.md -> voice/lines.csv + voice/recording_copy.md + voice/lines_en.txt (+ lines_en_parts.txt).
Run: python voice/build_copy.py   (stdlib only). Re-run after any script.md wording change.

- lines.csv / recording_copy.md: one row per script id, cues stripped, numbers as spoken words.
- lines_en.txt: id|text, the same rows (the reference copy; subtitles and the Hindi adaptation key on these ids).
- lines_en_parts.txt: the VoxCPM2 input. A line with a [PAUSE]/[BEAT n] INSIDE it is split there into parts
  (c08 -> c08.1, c08.2) so the planned silence is exact; TTS respellings applied. assemble_ep05.py joins the parts
  back into one timeline row per id.
- Variants: k20, k21, k22, k20x are the v4 lines (Ogden's recollection, [VERIFY S15]); k20f, k21f, k22f are the
  fallback from the script comment (they replace k20, k21, k22 AND k20x). a11 ([VERIFY S15]) has the fallback a11f.
  z01 (the subscribe line) is the last take, separate and swappable.
"""
import csv, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "script.md"

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
RESPELL = {"Málaga": "Malaga"}                      # TTS input only
SKIP = set()
RADIO = {"c05", "d02", "k16", "d04", "d15"}         # flat, unhurried, slightly lower; never acted
FALLBACK = {"k20x": [("k20f", "And they keep holding."),
                     ("k21f", "Later tellings give them a reason: a body let go might hit the wing, or an engine."),
                     ("k22f", "The official report gives no reason. It records what they believed. And what they did.")],
            # a11 fallback: only what The Telegraph (S6) supports (creator, 14 Dec 2026)
            "a11": [("a11f", "Nigel Ogden went back to work.")]}
MOODS = {"1": "cold", "2": "setup", "3": "tense", "4": "night", "5": "tense", "6": "tense", "7": "aftermath", "8": "close"}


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
    t = t.replace("Flight 5390", "Flight five three nine zero")
    t = re.sub(r"\b(\d{1,2}):(\d{2})\b", lambda m: words(int(m[1])) + " " + ("oh " + ONES[int(m[2])] if int(m[2]) < 10 else below100(int(m[2]))), t)
    t = re.sub(r"\b(20[012]\d|19\d\d)\b", lambda m: year(int(m[1])) if int(m[1]) < 2000 else words(int(m[1])), t)
    t = re.sub(r"\b\d+\b", lambda m: words(int(m[0])), t)
    return t


REF = re.compile(r"\s*\((?:[SRM]\d+)[^()]*\)")            # (S1) (S1, S7) (S1; on screen: "...") (R5)
SEC = re.compile(r"^## (?:(\d+)\. )?(.*?)(?: \(.*?\))?(?: · chapter.*)?$")
LINE = re.compile(r"^> \*\*([a-z]\d\d[a-z]?)\*\*(?: `[\d:]+`)? (.*)$")
INNER = re.compile(r"\s*\[(PAUSE|BEAT)(?:\s+([\d.]+)\s*s)?\]\s*")
AFTER = re.compile(r"\[(PAUSE|BEAT|HOLD|MIDROLL)(?:\s+([\d.]+)\s*s?)?[^\]]*\]")


def main():
    rows, sec, mood, cur, started, pending = [], "", "", None, False, []
    for raw in SCRIPT.read_text(encoding="utf-8").splitlines():
        if raw.startswith("## Chapters"):
            break
        m = SEC.match(raw)
        if m and (m[1] or raw.startswith("## Close")):
            num = m[1] or "8"
            sec, mood, started = f"{num} {m[2]}", MOODS.get(num, "setup"), True
            continue
        m = LINE.match(raw)
        if m and started:
            t = re.sub(r"<!--.*?-->", "", m[2])
            t = re.sub(r"\s*\[VERIFY[^\]]*\]", "", t)
            t = REF.sub("", t).strip()
            inner = [k + (f" {n}" if n else "") for k, n in INNER.findall(t)]
            parts = [spoken(p.strip()) for p in INNER.split(t)[::3]] if inner else [spoken(t)]
            cue = pending + (["RADIO"] if m[1] in RADIO else [])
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

    out = ["# Recording copy: British Airways Flight 5390 (episode 05), English narration", "",
           "Generated by `build_copy.py` from `../script.md` v4 (cues and source tags stripped; numbers written as spoken).",
           "Do not hand-edit; edit `script.md` and re-run. The planned pauses are in `../pauses.csv` (`../PAUSE_REVIEW.md`).", "",
           "- Cue column: RADIO = flat, unhurried, slightly lower, never acted (radio filter is added in the mix);",
           "  LOW = lower and slower (once only); QUESTION = the closing question; FALLBACK = see below.",
           "- `inside` = a planned silence inside the line: the line is recorded in two parts, split at that point.",
           "- **Two variants of k20–k22 are both recorded.** v4: k20, k21, k22, k20x (Ogden's recollection, still",
           "  [VERIFY S15]). Fallback: k20f, k21f, k22f (replace k20, k21, k22 and k20x). Only one set goes in the film.",
           "- **a11 is also recorded twice:** a11 (v4 track, the creator's wording, still [VERIFY S15]) and a11f (the fully",
           "  sourced track: only what The Telegraph supports). See `../factcheck.md`.",
           "- z01 (the subscribe line) is the last take, separate and swappable. There is no spoken next-episode tease.",
           "- The flight number is spoken \"five three nine zero\"; on screen it stays \"BA 5390\".", ""]
    last = None
    for r in rows:
        if r["sec"] != last:
            out += ["", f"## {r['sec']} · mood: {r['mood']}", "", "| id | cue | text | inside | after |", "| --- | --- | --- | --- | --- |"]
            last = r["sec"]
        out.append(f"| {r['id']} | {r['cue']} | {' // '.join(r['parts'])} | {r['inner_s']} | {r['after_s']} |")
    (HERE / "recording_copy.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    nw = sum(len(r["text"].split()) for r in rows if r["cue"] != "FALLBACK")
    print(len(rows), "lines;", len(part_lines), "parts;", nw, "spoken words (v4 variant)")
    for r in rows:
        if re.search(r"\d", r["text"]):
            print("DIGITS LEFT:", r["id"], r["text"])


main()
