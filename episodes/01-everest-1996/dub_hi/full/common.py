"""Shared pieces of the full Hindi dub (voice B: Chatterbox Multilingual 'hi' + synthetic hm_psi reference).

Paths: scripts and plans live here (punim0401); takes, ASR cache, line renders and stems live in
DATA (punim0406), because punim0401 is nearly full.

Phrase direction (same tags and pause kinds as the pilot, pilot/direction.py), applied to all 168 lines:
  * a line is split at sentence ends (। ? !), colons, semicolons and quote boundaries; commas stay
    INSIDE a phrase, so Chatterbox breathes there on its own (each extra phrase costs ~0.35 s);
  * MANUAL (below) overrides the split for dramatic beats (a pause before the key word);
  * the pause between two phrases follows the English v5 pause map where the English breathes at the
    same number of places (edit/words_v5.json), else the nominal value of its kind.
Tags: HOOK (beats, black-screen lines, names), NUM (numbers/times), NARR, QUOTE, ATTR (attribution inside
a quote), Q (question). Stretch (ffmpeg atempo) is a last resort: 1.00 by default, up to STRETCH_MAX[tag];
never slower than 1.00 except a HOOK may be eased to 0.96 when the line has room (never used to fill time).
"""
import csv, json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
DUB = HERE.parent
EP = DUB.parent
DATA = Path("/data/gpfs/projects/punim0406/da_dub_hi")
sys.path.insert(0, str(DUB)); sys.path.insert(0, str(DUB / "pilot"))
from syl import syllables  # noqa: E402

# Final placement is against narration v6 / mix v9 (READY flag written by the English pipeline). Until then
# planning runs on v5 with a provisional 8 s window for the new line 66 ("Every episode, we stop ...").
READY = EP / "voice_test/full_v7/READY"   # v7 (5 Nov 2026): only line 148 changed (Manaslu); see REVIEW.md
FINAL = READY.exists()
TIMINGS = EP / ("voice_test/full_v7/timings_v7.csv" if FINAL else "voice_test/full_v5/timings_v5.csv")
WORDS = EP / ("edit/words_v7.json" if FINAL else "edit/words_v5.json")
MIXV = "v10"
NEW_V6_LINE = 66
REF = DUB / "pilot/psi_ref.wav"          # 10 s synthetic Kokoro hm_psi clip (the approved pilot-B reference)
CKPT = "/data/gpfs/projects/punim0406/hf_cache_da/hub/models--ResembleAI--chatterbox/snapshots/5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18"
GEN = dict(exaggeration=0.55, cfg_weight=0.5, temperature=0.75)   # pilot B settings (creator-approved)
END_OF_NARRATION = 1045.81     # end screen (edl s133: 1036.40 in v5, + the 9.41 s the v6 insert added)
MASTER_S = 1056.55

GAPS = {"c": (0.28, 0.18), "s": (0.50, 0.36), "k": (0.50, 0.35), "q": (0.32, 0.25), "h": (0.70, 0.50),
        "x": (0.45, 0.30), None: (0.0, 0.0)}           # x = colon / semicolon
STRETCH_MAX = {"NARR": 1.08, "NUM": 1.05, "QUOTE": 1.06, "ATTR": 1.08, "Q": 1.03, "HOOK": 1.03}
STRETCH_MIN = 0.92
# B natural length of a phrase (trimmed), fitted on the pilot's chosen takes: d = 0.35 + syl / 5.5 (sd 0.3 s)
def b_dur(text):
    return 0.35 + syllables(text) / 5.5

NUMW = re.compile(r"(दो|तीन|चार|पाँच|छह|सात|आठ|नौ|दस|ग्यारह|बारह|तेरह|पंद्रह|सत्रह|बीस|तेईस|अट्ठाईस|पैंतीस|छत्तीस|"
                  r"सत्तर|उनतालीस|छियालीस|पैंसठ|सौ|हज़ार|बजे|बजकर|साढ़े|सवा|ढाई|छियानवे|पंचानवे|नब्बे|तैंतालीस|तैंतीस|मीटर|फ़ुट|डिग्री)")
ATTRW = re.compile(r"(कहा|बोले|बताया|लिखा|मुताबिक़|शब्दों में)")

# --- manual direction: line -> list of (phrase, tag, gap_after) ; phrases must join (with spaces) to the line text
MANUAL = {
    1: [("दो बजकर दस।", "NUM", "s"), ("दस मई, सन छियानवे।", "NUM", None)],
    3: [("महीने भर से, क्लाइंट्स को एक ही बात:", "NARR", "x"), ("टर्नअराउंड टाइम, एक बजे।", "NUM", "s"),
        ("चोटी कितनी भी पास हो, लौटना है।", "NARR", None)],
    4: [("और अब,", "HOOK", "k"), ("दो बजकर दस।", "HOOK", None)],
    6: [("नीचे एक क्लाइंट है, जिसे हॉल मनाकर फिर लाए, जो यहाँ एक बार नाकाम हो चुके हैं।", "NARR", "s"),
        ("हॉल के सामने दो रास्ते:", "NARR", "k"), ("लौटाएँ, या इंतज़ार करें।", "HOOK", None)],
    8: [("छत्तीस घंटों में, उनकी टीम के चार लोग मर चुके होंगे।", "NARR", "k"), ("ख़ुद रॉब हॉल भी।", "HOOK", None)],
    9: [("तूफ़ान आ रहा है।", "HOOK", "h"), ("थमने तक, आठ लोग मर चुके होंगे।", "HOOK", None)],
    11: [("सन छियानवे के वसंत में, एवरेस्ट पर भरोसे का नाम था,", "NARR", "k"), ("रॉब हॉल।", "NARR", "s"),
         ("पैंतीस साल के न्यूज़ीलैंडर, जो नब्बे से पंचानवे तक, उनतालीस लोगों को चोटी पहुँचा चुके थे।", "NARR", None)],
    13: [("पर असल में क्लाइंट्स पैसा दे रहे थे, उनकी सूझबूझ के लिए।", "NARR", "s"),
         ("और उस सूझबूझ का निचोड़ था,", "NARR", "k"), ("एक नियम।", "HOOK", None)],
    16: [("'इरादा पक्का हो,'", "QUOTE", "c"), ("उन्होंने कहा,", "ATTR", "q"),
         ("'तो कोई भी बेवक़ूफ़ ये पहाड़ चढ़ जाए।", "QUOTE", "s"), ("असली हुनर है,", "QUOTE", "k"), ("ज़िंदा लौटना।'", "HOOK", None)],
}
MANUAL[67] = [("अब, वापस पहाड़ पर।", "HOOK", None)]
HOOK_LINES = set()   # filled from notes / length (see tag_line)

def lines_hi():
    ns = {}
    exec((DUB / "lines_hi.py").read_text(encoding="utf-8"), ns)
    return ns["HI"]

def eng_rows():
    return list(csv.DictReader(open(TIMINGS, encoding="utf-8")))

def windows():
    """Per English line: start, end, next start, window end (rule as pilot/windows.py, v5 timings)."""
    rows = eng_rows(); out = []
    for i, r in enumerate(rows):
        if r["kind"] != "line":
            continue
        st, en = float(r["start_s"]), float(r["end_s"])
        nxt, guard, why, prev_gap = None, 0.25, "next line - 0.25 s", None
        for r2 in rows[i + 1:]:
            if r2["kind"] == "line":
                nxt = float(r2["start_s"]); break
            if r2["kind"].startswith("midroll"):
                guard, why = 1e9, "MID-ROLL follows: ends with the English"
            elif r2["scripted_s"]:
                guard, why = max(guard, float(r2["scripted_s"])), f"scripted {float(r2['scripted_s']):.1f} s pause kept"
            elif "pause-map" in r2["source"] or "hook" in r2["source"] or (r2["kind"].startswith("pause") and float(r2["duration_s"]) >= 1.5):
                guard, why = max(guard, 0.8), "hook/visual pause: >= 0.8 s kept"
        if nxt is None:
            nxt = END_OF_NARRATION
        end = en if guard > 1e8 else max(en, nxt - guard)
        out.append(dict(n=len(out) + 1, start=st, eng_end=en, next=nxt, win_end=round(end, 3), win=round(end - st, 3),
                        why=why, english=r["line"], section=r["section"]))
    if not FINAL:      # provisional slot for the v6 line (planning only; never used for assembly)
        k = NEW_V6_LINE - 1
        out.insert(k, dict(n=0, start=0.0, eng_end=8.0, next=8.25, win_end=8.0, win=8.0, why="PROVISIONAL (v6 not ready)",
                           english="Every episode, we stop at one decision like this. Subscribe, and you'll be there for the next one. Now, back to the mountain.",
                           section="04_lens1"))
        for i, o in enumerate(out):
            o["n"] = i + 1
    return out

def english_gaps(n):
    """English intra-line pauses (>= 0.2 s) of line n, in order."""
    if not FINAL:
        if n == NEW_V6_LINE:
            return []
        n = n - 1 if n > NEW_V6_LINE else n
    w = json.load(open(WORDS))[n - 1]["words"]
    return [round(b["s"] - a["e"], 2) for a, b in zip(w, w[1:]) if b["s"] - a["e"] >= 0.2]

def _split(text):
    """split at sentence ends, colon/semicolon and quote boundaries; returns [(phrase, gapkind_after)]."""
    parts, buf, inq = [], "", False
    i = 0
    while i < len(text):
        ch = text[i]; buf += ch
        if ch == "'":
            if inq:            # closing quote: split only if the quote ended with punctuation and text follows
                inq = False
                j = i + 1
                while j < len(text) and text[j] == " ":
                    j += 1
                if j < len(text) and len(buf) >= 2 and buf[-2] in ",।?!:;":
                    parts.append((buf.strip(), "q")); buf = ""
            else:
                inq = True
                pre = buf[:-1].rstrip()
                if pre and pre[-1] in ",:":        # attribution before the quote ('X ने कहा: '...)
                    parts.append((pre, "q")); buf = "'"
        elif ch in "।?!" :
            parts.append((buf.strip(), "s")); buf = ""
            if i + 1 < len(text) and text[i + 1] == "'":
                parts[-1] = (parts[-1][0] + "'", "s"); i += 1; inq = False
        elif ch in ":;" and not inq:
            parts.append((buf.strip(), "x")); buf = ""
        i += 1
    if buf.strip():
        parts.append((buf.strip(), None))
    parts = [(p.strip(), g) for p, g in parts if p.strip("' ")]
    # glue a fragment that is only punctuation/quote to the previous phrase
    out = []
    for p, g in parts:
        if out and syllables(p) == 0:
            out[-1] = (out[-1][0] + p, g)
        else:
            out.append((p, g))
    if out:
        out[-1] = (out[-1][0], None)
    # very long phrases: split at the comma closest to the middle (Chatterbox stays stable)
    res = []
    for p, g in out:
        while syllables(p) > 34 and "," in p:
            cs = [m.end() for m in re.finditer(",", p)]
            mid = min(cs, key=lambda c: abs(syllables(p[:c]) - syllables(p) / 2))
            if syllables(p[:mid]) < 6 or syllables(p[mid:]) < 6:
                break
            res.append((p[:mid].strip(), "c")); p = p[mid:].strip()
        res.append((p, g))
    return res

def tag_phrase(p, note, line_syl, nphr, inquote):
    if p.rstrip("'").endswith("?"):
        return "Q"
    if inquote:
        return "QUOTE"
    if syllables(p) <= 9 and ATTRW.search(p):
        return "ATTR"
    if re.search(r"(?i)hook|on black|dead stop|typographic|statement card", note) or line_syl <= 10:
        return "HOOK"
    if any(NUMW.fullmatch(w) for w in re.findall(r"[^\s,।?!:;'\-]+", p)):
        return "NUM"
    return "NARR"

def phrases(n, text, note=""):
    if n in MANUAL:
        ph = MANUAL[n]
        assert " ".join(p for p, _, _ in ph) == text, (n, " ".join(p for p, _, _ in ph), text)
        return [list(x) for x in ph]
    sp = _split(text); ls = syllables(text); out = []
    for p, g in sp:
        inq = p.startswith("'") or p.endswith("'")
        t = tag_phrase(p, note, ls, len(sp), inq)
        if g == "s" and t == "HOOK":
            g = "h"
        out.append([p, t, g])
    assert " ".join(p for p, _, _ in out) == text, (n, out, text)
    return out

def gap_plan(n, ph):
    """nominal and minimum pause after each phrase; follows the English pauses when the counts match."""
    eg = english_gaps(n)
    nb = len(ph) - 1
    nom = [GAPS[g][0] for _, _, g in ph[:-1]]
    mn = [GAPS[g][1] for _, _, g in ph[:-1]]
    if nb and len(eg) >= nb:
        big = sorted(sorted(range(len(eg)), key=lambda i: -eg[i])[:nb])   # the nb longest English pauses, in order
        nom = [min(max(eg[i], m), 1.0) for i, m in zip(big, mn)]
    return nom + [0.0], mn + [0.0]

def tts_text(p):
    """text sent to Chatterbox: quotes removed, spelling fixes, Latin channel name in Devanagari."""
    from pron import text_fix
    t = text_fix(p).replace("'", "").strip()
    t = t.replace("Decision Altitude", "डिसिज़न ऑल्टिट्यूड")
    return t

def key(text):
    import hashlib
    return hashlib.sha1(("v1|" + text + json.dumps(GEN, sort_keys=True)).encode()).hexdigest()[:12]
