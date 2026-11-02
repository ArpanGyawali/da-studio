"""Apply wording changes for the full dub to ../lines_hi.py and write ../wording_changes_full.md.

CHANGES: line -> (new Hindi, reason). The 'before' text is the line as it stood before the full-dub pass
(backup in DATA/backup/lines_hi_before_full.py, renumbered for the v5/v6 insertions). Idempotent.
Lines 1-20 were already tightened in the pilot (pilot/wording_changes.md); they are listed again here.
"""
import ast, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
from common import DATA, DUB

CHANGES = {
    53: ("पर इस इंतज़ार में, कुछ और बदल रहा था। कुछ ऐसा, जो दिखता नहीं।",
         "'के बीच' -> 'में' (B needed 1.06x)"),
    66: ("हर एपिसोड में, ऐसे एक फ़ैसले पर रुकते हैं। सब्सक्राइब कीजिए, अगली बार साथ रहिए।",
         "B needed 1.20x: 'हम' and 'ही' dropped (subject implied); 'ताकि अगली बार भी आप साथ हों' -> 'अगली बार साथ रहिए' (same warm ask, shorter)"),
    119: ("'हाय, मेरी जान,' वो बोले। 'उम्मीद है, गर्म बिस्तर में दुबकी हो।'",
          "B needed 1.13x: 'उन्होंने कहा' -> 'वो बोले'; 'तुम' dropped (implied)"),
    120: ("आख़िरी शब्द: 'तुमसे प्यार करता हूँ। चैन से सोना, मेरी जान।'",
          "B needed 1.16x: 'थे' and 'मैं' dropped (both implied); 'मेरी जान' kept (echoes line 119)"),
    148: ("Decision Altitude पर अगली बार: लुक्ला, रनवे जहाँ दूसरा मौक़ा नहीं। सब्सक्राइब कीजिए, ताकि अगले फ़ैसले पर आप साथ हों।",
          "B needed 1.10x: 'वो', 'मिलता' and 'भी' dropped ('लुक्ला, रनवे जहाँ दूसरा मौक़ा नहीं')"),
    153: ("एवरेस्ट छोड़ने से पहले, ये हैं दोनों टीमों के क्लाइंबिंग शेरपा: हॉल की, और स्कॉट फ़िशर की।",
          "B needed 1.06x: opening 'तो' dropped"),
    169: ("वो, जो वहाँ थे। वो, जो मायने रखते थे।",
          "B needed 1.17x: 'वो लोग' -> 'वो' twice (line 170 keeps 'और वो लोग', so the triple still builds)"),
}

def numbered_before():
    ns = {}; exec((DATA / "backup/lines_hi_before_full.py").read_text(encoding="utf-8"), ns)
    old = [t for t, _ in ns["HI"]]                  # 167 lines (v4 numbering)
    new = old[:145] + [None] + old[145:]            # v5: outro inserted as 146
    new = new[:65] + [None, None] + new[65:]        # v6: lens-1 subscribe beat inserted as 66 + 67
    return {i + 1: t for i, t in enumerate(new)}

def main():
    src = (DUB / "lines_hi.py").read_text(encoding="utf-8").splitlines(keepends=True)
    out = []
    for l in src:
        m = re.match(r"^(\(.*\)),\s+# (\d+)\s*$", l)
        if m and int(m.group(2)) in CHANGES:
            n = int(m.group(2)); hi, note = ast.literal_eval(m.group(1)); new, why = CHANGES[n]
            if "Full dub:" not in note:
                note = (note + " " if note else "") + "Full dub: tightened (wording_changes_full.md)."
            l = f"({new!r}, {note!r}),  # {n}\n"
        out.append(l)
    (DUB / "lines_hi.py").write_text("".join(out), encoding="utf-8")
    ns = {}; exec((DUB / "lines_hi.py").read_text(encoding="utf-8"), ns); NOW = [t for t, _ in ns["HI"]]
    before = numbered_before()
    pilot = (DUB / "pilot/wording_changes.md").read_text(encoding="utf-8")
    pilot_rows = {int(m.group(1)): m.group(0) for m in re.finditer(r"^\| (\d+) \|.*\|$", pilot, re.M)}
    log = ["# Wording changes, full Hindi dub (voice B)\n\n",
           "Every change made so that voice B's *natural* length fits the slot (stretch only as a last resort, within 0.92-1.08). ",
           "No new facts; no on-screen fact dropped. Lines 1-20 were tightened in the pilot (same table as `pilot/wording_changes.md`). ",
           "Lines 66, 67 and 148 are new (English v6 / v5 additions).\n\n",
           "| # | Before | After | Why |\n|---|---|---|---|\n"]
    for n in range(1, len(NOW) + 1):
        if n in pilot_rows and n <= 20:
            log.append(pilot_rows[n] + "\n"); continue
        b = before.get(n)
        if b is None:
            why = {66: "v6 mid-episode subscribe beat (end of Lens 1). Starting point 'हर एपिसोड में, हम ऐसे ही एक फ़ैसले पर रुकते हैं। सब्सक्राइब कीजिए, ताकि अगले फ़ैसले के वक़्त आप भी साथ हों।' -> 'हम', 'ही', 'ताकि ... आप भी ... हों' dropped to fit B's natural pace (6.2 s slot); 'every episode' kept",
                   67: "v6: 'Now, back to the mountain.' (its own English line and cue)",
                   148: "v5 outro. Subtitle version 'Decision Altitude पर अगली बार: लुक्ला, वो रनवे जहाँ दूसरा मौक़ा नहीं मिलता। सब्सक्राइब कीजिए, ताकि अगले फ़ैसले के वक़्त आप भी वहाँ हों।' -> 'वो', 'मिलता', 'के वक़्त', 'भी' dropped, 'वहाँ हों' -> 'साथ हों' to fit; channel name kept in English"}.get(n, "new line")
            log.append(f"| {n} | (new line) | {NOW[n - 1]} | {why} |\n")
        elif b != NOW[n - 1]:
            log.append(f"| {n} | {b} | {NOW[n - 1]} | {CHANGES.get(n, (None, 'see lines_hi.py note'))[1]} |\n")
    (DUB / "wording_changes_full.md").write_text("".join(log), encoding="utf-8")
    print("changed lines:", sorted(CHANGES), "log rows:", sum(1 for x in log if x.startswith("| ") and x[2].isdigit()))

if __name__ == "__main__":
    main()
