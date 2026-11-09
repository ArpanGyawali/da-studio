"""Shared pieces of the episode 02 Hindi dub (voice B: Chatterbox Multilingual 'hi' + the synthetic hm_psi reference).

Same voice, same settings and same pipeline as episode 01 (episodes/01-everest-1996/dub_hi/full/common.py); the
differences are listed in ../README.md ("What changed versus episode 01"). In short:
  * windows come from the v5.5 timeline cues (BEAT/HOLD/MIDROLL: the scripted silence is never used; PAUSE/END keep
    >= 0.9 s; a paragraph break keeps >= 0.5 s; >= 0.5 s before her own WEF voice);
  * a MOOD per line (LEAN summit morning, FALL, WEIGHT Anup Rai, CLOSE) widens pauses and steers take choice
    (slower, darker takes where the English slows down; livelier ones on the summit morning);
  * more seeds on the intense lines; '…' is a held pause; joins use longer, raised-cosine fades.
Paths: code + plans here (punim0401); takes, ASR cache, line renders in DATA (punim0406).
"""
import csv, json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
DUB = HERE.parent
EP = DUB.parent
REPO = EP.parents[1]
DATA = Path("/data/gpfs/projects/punim0406/da_dub_hi/ep02")
sys.path.insert(0, str(HERE))
from syl import syllables  # noqa: E402

TIMELINE = EP / "voice/full/timeline_AP.csv"           # narration v5.5 = edit v5 programme time (edl.json narrationEnd 991.826)
WORDS = [EP / "edit/words_AP.json", EP / "edit/words_AP_v54.json"]   # English word times, relative to each line
REF = REPO / "episodes/01-everest-1996/dub_hi/pilot/psi_ref.wav"   # the approved pilot-B reference (md5 f2efcafd...)
CKPT = "/data/gpfs/projects/punim0406/hf_cache_da/hub/models--ResembleAI--chatterbox/snapshots/5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18"
GEN = dict(exaggeration=0.55, cfg_weight=0.5, temperature=0.75)   # pilot B settings (creator-approved), unchanged
STEMS = Path("/data/gpfs/projects/punim0406/da_render/ep02_sound/stems")
MIXV = "v5"
PROGRAMME_S = 1016.326
NARRATION_END = 991.826
GATES = [(5.04, 5.57), (569.544, 572.544)]             # G01 signal drop, G02 the fall's silence (cue_sheet.csv)

GAPS = {"c": (0.28, 0.18), "s": (0.50, 0.36), "k": (0.50, 0.35), "q": (0.32, 0.25), "h": (0.70, 0.50),
        "x": (0.45, 0.30), "e": (0.75, 0.50), None: (0.0, 0.0)}           # x = colon/semicolon, e = '…' held pause
STRETCH_MAX = {"NARR": 1.08, "NUM": 1.05, "QUOTE": 1.06, "ATTR": 1.08, "Q": 1.03, "HOOK": 1.03}
STRETCH_MIN = 0.92
def b_dur(text):        # voice B phrase length (with the 80 ms tail kept), refitted on episode 02's chosen takes
    return 0.175 + syllables(text) / 4.73          # (episode 01: 0.35 + syl / 5.5); sd 0.32 s

# ---- moods (by English id). Gap multiplier on the nominal pauses; take preference; seeds.
def _ids(a, b, order):
    i, j = order.index(a), order.index(b)
    return set(order[i:j + 1])
MOOD_GAP = {"NORMAL": 1.0, "LEAN": 1.0, "FALL": 1.4, "WEIGHT": 1.2, "CLOSE": 1.2}
SEEDS = {"NORMAL": [7, 1007, 2007, 3007], "LEAN": [7, 1007, 2007, 3007, 4007, 5007],
         "FALL": [7, 1007, 2007, 3007, 4007, 5007], "WEIGHT": [7, 1007, 2007, 3007, 4007, 5007],
         "CLOSE": [7, 1007, 2007, 3007, 4007, 5007]}

NUMW = re.compile(r"(दो|तीन|चार|पाँच|छह|सात|आठ|नौ|दस|ग्यारह|तेरह|चौदह|पंद्रह|उन्नीस|बीस|इक्कीस|बाईस|तेईस|छब्बीस|अट्ठाईस|"
                  r"बत्तीस|चौंतीस|सैंतीस|बयालीस|पैंतालीस|उनचास|इकहत्तर|छिहत्तर|तिरानवे|सौ|हज़ार|बजे|बजकर|साढ़े|मीटर|फ़ुट|डॉलर)")
ATTRW = re.compile(r"(कहा|बोले|बताया|लिखा|मुताबिक़|शब्दों में|कहते हैं)")

# ---- manual direction: id -> [(phrase, tag, gap_after)] ; phrases must join (with spaces) to the line text
MANUAL = {
    "c01": [("बाईस सितंबर, दो हज़ार बाईस।", "NUM", "s"), ("मनास्लु की ऊँचाई पर, हिलारी नेल्सन ने एक कड़ा फ़ैसला लिया।", "NARR", None)],
    "c06": [("सुबह दस बजकर बयालीस पर, पार्टनर के मुताबिक़, वो असली चोटी पर खड़ी थीं।", "NUM", "s"), ("आठ हज़ार मीटर से ऊपर।", "NUM", None)],
    "c07": [("और फिर,", "HOOK", "k"), ("उन्होंने स्की पहन लीं।", "HOOK", None)],
    "s04": [("पर चोटियाँ, उनकी बस आधी कहानी हैं।", "NARR", "s"), ("बाक़ी आधी है, नाकामी।", "HOOK", None)],
    "c04": [("उन्होंने लिखा, ढलान 'बहुत ही ख़तरनाक' थी।", "HOOK", None)],
    "t18": [("मॉरिसन ने कहा, 'मुश्किल हालात'।", "NARR", None)],
    "w04": [("'कोई कमाई नहीं है, मेरी ज़िंदगी टूट गई है।'", "QUOTE", None)],
    "r13": [("पर बर्फ़ नहीं रुकी।", "HOOK", None)],
    "d22": [("और वो फिर ऊपर चल पड़ती हैं।", "HOOK", None)],
    "t19": [("ठंड। हवा।", "HOOK", None)],
    "h11": [("वो कहते हैं, 'पंद्रह दिन तक, लगातार बर्फ़ गिरी थी।'", "QUOTE", None)],
    "t23": [("पर कैसे?", "Q", None)],
    "f02": [("उनके शब्दों में:", "ATTR", "q"), ("'वो पैरों से उखड़ गईं, और एक तंग बर्फ़ीली ढलान से, नीचे बहती चली गईं।", "QUOTE", "s"),
            ("पहाड़ की…", "QUOTE", "e"), ("दक्षिणी तरफ़।'", "QUOTE", None)],
    "t03": [("उनकी कंपनी एलीट एक्सपेड साफ़ कहती है, बर्फ़ ने 'रस्सी दबाकर, ख़तरनाक बना दी थी'।", "NARR", None)],
    "k06": [("चार साल पहले, ल्होत्से के बाद, उन्होंने कहा था:", "ATTR", "q"),
            ("'हमने ठीक चोटी पर स्की पहनीं। मैं बहुत घबराई हुई थी।'", "QUOTE", None)],
    "a04": [("उन्हें जानने वाले योस्ट कोबुश ने कहा:", "ATTR", "q"),
            ("'हम उन्हें मुस्कुराता बुद्ध कहते थे… कुछ भी उन्हें उदास नहीं कर पाता था।'", "QUOTE", None)],
    "w12": [("और मनास्लु?", "Q", "c"), ("सितंबर दो हज़ार छब्बीस में, कैंप थ्री पर एवलांच में, दो क्लाइंबर्स मारे गए।", "NUM", None)],
    "f04": [("हिलारी नेल्सन…", "HOOK", "e"), ("बच नहीं पातीं।", "HOOK", None)],
    "a11": [("'अनुप बेहोश हैं।'", "HOOK", None)],
    "x12": [("आप लौट सकते हैं।", "HOOK", None)],
    "x14": [("आप क्या करते?", "Q", None)],
    "o03": [("हिलारी नेल्सन।", "HOOK", None)], "o04": [("अनुप राई।", "HOOK", None)], "o05": [("दावा छिरिङ शेर्पा।", "HOOK", None)],
}
CUE_EXACT = {"x05", "x14", "t01", "m01", "u03", "l01", "n02", "q03a", "h01", "a01", "o01"}   # land on the English cue (no early start)

def lines_hi():
    ns = {}
    exec((DUB / "lines_hi.py").read_text(encoding="utf-8"), ns)
    return ns["HI"]

def timeline():
    return list(csv.DictReader(open(TIMELINE, encoding="utf-8")))

def moods():
    ids = [r["id"] for r in timeline()]
    m = {i: "NORMAL" for i in ids}
    for a, b, k in (("t14", "k12a", "LEAN"), ("k13", "f06", "FALL"), ("a01", "a19", "WEIGHT"), ("w03", "w04", "WEIGHT"),
                    ("x01", "x14", "CLOSE"), ("o01", "o08", "CLOSE")):
        for i in _ids(a, b, ids):
            m[i] = k
    return m

GUARD = {"-": 0.25, "~": 0.2, "¶": 0.5, "PAUSE": 0.9, "END": 0.9, "NAME": 0.6}
def windows():
    """Per English (non-WEF) line: start, English end, next start, window end. The Hindi line starts on the English start."""
    rows = timeline(); out = []; M = moods()
    for i, r in enumerate(rows):
        if r["wef"] == "True":
            continue
        st, en = float(r["start"]), float(r["end"])
        nxt = float(rows[i + 1]["start"]) if i + 1 < len(rows) else NARRATION_END
        cue = r["after_cue"]
        if cue.startswith(("BEAT", "HOLD")) or cue == "MIDROLL":
            we, why = en, f"{cue}: the scripted silence is kept (ends with the English)"
        else:
            g = GUARD[cue]; why = f"next line - {g:.2f} s ({cue})"
            if i + 1 < len(rows) and rows[i + 1]["wef"] == "True":
                g = max(g, 0.5); why = f"her WEF voice follows: >= {g:.2f} s kept"
            we = max(en, nxt - g)
        out.append(dict(id=r["id"], n=len(out) + 1, start=st, eng_end=en, next=nxt, win_end=round(we, 3), win=round(we - st, 3),
                        why=why, english=r["text"], section=r["section"], cue=cue, mood=M[r["id"]]))
    return out

_W = None
def english_gaps(lid):
    """English intra-line pauses (>= 0.2 s) of line lid, in order."""
    global _W
    if _W is None:
        _W = {}
        for f in WORDS:
            _W.update(json.load(open(f)))
    w = _W.get(lid, {}).get("words", [])
    return [round(b["s"] - a["e"], 2) for a, b in zip(w, w[1:]) if b["s"] - a["e"] >= 0.2]

def _split(text):
    """split at sentence ends, colon/semicolon, '…' and quote boundaries; returns [(phrase, gapkind_after)]."""
    parts, buf, inq = [], "", False
    i = 0
    while i < len(text):
        ch = text[i]; buf += ch
        if ch == "'":
            if inq:
                inq = False
                j = i + 1
                while j < len(text) and text[j] == " ":
                    j += 1
                if j < len(text) and len(buf) >= 2 and buf[-2] in ",।?!:;":
                    parts.append((buf.strip(), "q")); buf = ""
            else:
                inq = True
                pre = buf[:-1].rstrip()
                if pre and pre[-1] in ",:":
                    parts.append((pre, "q")); buf = "'"
        elif ch in "।?!":
            parts.append((buf.strip(), "s")); buf = ""
            if i + 1 < len(text) and text[i + 1] == "'":
                parts[-1] = (parts[-1][0] + "'", "s"); i += 1; inq = False
        elif ch == "…":
            if i + 1 < len(text) and text[i + 1] == "'":
                buf += "'"; i += 1; inq = False
            parts.append((buf.strip(), "e")); buf = ""
        elif ch in ":;" and not inq:
            parts.append((buf.strip(), "x")); buf = ""
        i += 1
    if buf.strip():
        parts.append((buf.strip(), None))
    parts = [(p.strip(), g) for p, g in parts if p.strip("' ")]
    out = []
    for p, g in parts:
        if out and syllables(p) == 0:
            out[-1] = (out[-1][0] + p, g)
        else:
            out.append((p, g))
    if out:
        out[-1] = (out[-1][0], None)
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

def tag_phrase(p, line_syl, inquote):
    if p.rstrip("'").endswith("?"):
        return "Q"
    if inquote:
        return "QUOTE"
    if syllables(p) <= 9 and ATTRW.search(p):
        return "ATTR"
    if line_syl <= 10:
        return "HOOK"
    if any(NUMW.fullmatch(w) for w in re.findall(r"[^\s,।?!:;'\-…]+", p)):
        return "NUM"
    return "NARR"

def phrases(lid, text):
    if lid in MANUAL:
        ph = MANUAL[lid]
        assert " ".join(p for p, _, _ in ph) == text, (lid, " ".join(p for p, _, _ in ph), text)
        return [list(x) for x in ph]
    sp = _split(text); ls = syllables(text); out = []
    inq = False
    for p, g in sp:
        q = inq or p.startswith("'")
        if p.count("'") % 2 == 1:
            inq = not inq
        t = tag_phrase(p, ls, q or p.endswith("'"))
        if g == "s" and t == "HOOK":
            g = "h"
        out.append([p, t, g])
    assert " ".join(p for p, _, _ in out) == text, (lid, out, text)
    return out

def gap_plan(lid, ph, mood="NORMAL"):
    """nominal and minimum pause after each phrase; follows the English pauses where the counts match; mood widens."""
    eg = english_gaps(lid)
    nb = len(ph) - 1
    nom = [GAPS[g][0] for _, _, g in ph[:-1]]
    mn = [GAPS[g][1] for _, _, g in ph[:-1]]
    if nb and len(eg) >= nb:
        big = sorted(sorted(range(len(eg)), key=lambda i: -eg[i])[:nb])
        nom = [min(max(eg[i], o), 1.2) for i, o in zip(big, nom)]
    k = MOOD_GAP[mood]
    nom = [o * k for o in nom]
    return nom + [0.0], mn + [0.0]

def tts_text(p):
    """text sent to Chatterbox: quotes removed, '…' read as a comma (suspended), channel name in Devanagari."""
    t = p.replace("'", "").replace("…", ",").strip()
    t = t.replace("ख़तरनाक", "खतरनाक")   # 10 Nov: with the nukta the voice blurred it (heard as 'ऊँची' / कतरनात); plain ख as people say it
    t = t.replace("ङ", "ंग")       # the voice reads Nepali ङ as n (Whisper: गुरुन/पासान); ंग gives the velar ending
    t = t.replace("Decision Altitude", "डिसिज़न ऑल्टिट्यूड")
    t = re.sub(r",\s*$", ",", t)
    return t

def key(text):
    import hashlib
    return hashlib.sha1(("v1|" + text + json.dumps(GEN, sort_keys=True)).encode()).hexdigest()[:12]
