"""Write the pilot's phrase texts (direction.py) back into ../lines_hi.py for lines 1-20 and log before/after.
Idempotent: the 'before' text always comes from lines_hi_before_pilot.py (the copy taken before the pilot)."""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
from direction import LINES
src = (H.parent / "lines_hi.py").read_text(encoding="utf-8").splitlines(keepends=True)
ns = {}; exec((H / "lines_hi_before_pilot.py").read_text(encoding="utf-8"), ns); BEFORE = ns["HI"]
log = ["# Wording changes, dub lines 1-20 (Hindi pilot)\n\n",
       "Made to fit each line inside its English slot at a natural pace (Kokoro hm_psi, speed <= 1.10). ",
       "No new facts; no on-screen fact dropped. Punctuation added only to mark breath points.\n\n",
       "| # | Before | After | Why |\n|---|---|---|---|\n"]
WHY = {1: "'दोपहर के' dropped to fit 3.7 s ('afternoon' is no longer spoken here; it is said in line 15, and the cold-open picture is the summit at 2:10 — creator to confirm this is acceptable); 1996 said as 'सन छियानवे' (normal spoken Hindi)",
       4: "'अब बज चुके हैं' -> 'और अब' (room for the pause before 'दो बजकर दस')", 5: "said as one phrase, no comma (the 2 s scripted pause after it carries the weight)",
       8: "'अगले' dropped; 'की जान जा चुकी होगी' -> 'मर चुके होंगे' (= 'will be dead', as in English and line 9); 'की भी' -> 'भी'",
       12: "unchanged words; breath-point comma only", 14: "two sentences joined with a comma", 
       3: "verbless documentary form; 'हमारा' and 'नीचे' dropped (meaning 'turn back' kept)",
       6: "'कहीं' dropped; 'दोबारा' -> 'फिर'; 'इस पहाड़ पर' -> 'यहाँ'; 'उन्हें' dropped", 7: "the fallback already noted in the CSV",
       9: "'उसके' and 'इस पहाड़ पर' dropped (the mountain is on screen; hook pace needs room)",
       10: "'कुछ' and 'और' dropped; 'वो फ़ैसला क्यों लिया' -> 'वो क्यों किया'; ends with '?' (direct question)",
       11: "'उन्नीस सौ छियानवे' -> 'सन छियानवे' (bare 'छियानवे' was heard as '96th/6th' in the ASR back-translation), '1990 से 95' said as 'नब्बे से पंचानवे'; 'चोटी पर' -> 'चोटी'",
       15: "'था' dropped, 'ये वक़्त' -> 'ये', 'क़रीब' -> 'पास' (as line 3), 'लौट पड़ेंगे' -> 'लौटेंगे'", 16: "'नीचे' dropped ('back down alive' = 'ज़िंदा लौटना')",
       17: "'इस नियम की चुभन' -> 'ये चुभन' (the rule is the previous line), 'अच्छी तरह' -> 'ख़ूब'", 18: "'उन्नीस सौ पंचानवे' -> 'सन पंचानवे'; 'देरी' -> 'देर'",
       19: "'उन्होंने' dropped (subject carried from the first sentence)"}
out = []
for l in src:
    m = re.match(r"^(\(.*\)),\s+# (\d+)\s*$", l)
    if m and int(m.group(2)) in LINES:
        import ast
        n = int(m.group(2)); hi, note = ast.literal_eval(m.group(1)); new = " ".join(p for p, _, _ in LINES[n])
        if "Pilot:" not in note:
            note = (note + " " if note else "") + "Pilot: phrase-directed; see pilot/wording_changes.md."
        l = f"({new!r}, {note!r}),  # {n}\n"
    out.append(l)
(H.parent / "lines_hi.py").write_text("".join(out), encoding="utf-8")
ns = {}; exec((H.parent / "lines_hi.py").read_text(encoding="utf-8"), ns)
for n in LINES:
    b, a = BEFORE[n - 1][0], ns["HI"][n - 1][0]
    assert a == " ".join(p for p, _, _ in LINES[n]), n
    if b != a:
        log.append(f"| {n} | {b} | {a} | {WHY.get(n, 'breath-point punctuation only')} |\n")
(H / "wording_changes.md").write_text("".join(log), encoding="utf-8")
print("ok", sum(1 for x in log if x.startswith("| ") and x[2].isdigit()), "lines changed")
