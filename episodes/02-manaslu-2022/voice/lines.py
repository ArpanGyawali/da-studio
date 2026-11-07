"""Episode 02 narration: recording copy parser, pilot passages, delivery variants and gap rules.

Pure Python (no torch): imported by gen.py (chatterbox env), check.py (studio .venv) and build.py.
    python lines.py            # prints the passages and the timing sheet -> timing_sheet.csv
"""
import csv
import random
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
COPY = HERE / "recording_copy.md"
BULK = Path("/data/gpfs/projects/punim0406/da_render/ep02_voice")
REF = Path("/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/voice_test/"
           "refs/ref_am_onyx.wav")                     # synthetic Kokoro am_onyx clip (ep01 pick); never a clone
WEF_SRC = Path("/data/gpfs/projects/punim0406/da_media/ep02/wef_hilaree_failure.webm")

# --------------------------------------------------------------------------- recording copy

SEC = re.compile(r"^##\s+(?P<num>[\w.]+)\s+(?P<title>.*?)\s+·\s+mood:\s+(?P<mood>\w+)")
ROW = re.compile(r"^\|\s*(?P<id>[a-z]\d\d[a-z]?)\s*\|(?P<cue>[^|]*)\|(?P<text>[^|]*)\|(?P<after>[^|]*)\|\s*$")
WEFCUT = re.compile(r"\[WEF CLIP ([\d:.]+)[–-]([\d:.]+)(?: \+ ([\d:.]+)[–-]([\d:.]+))?\]")


def _secs(t):
    m, s = t.split(":")
    return int(m) * 60 + float(s)


def parse(path=COPY):
    """-> list of dicts: id, section, mood, cues (set), text (as in the copy), after (str), wef (cut list)."""
    rows, sec, mood = [], None, None
    for line in path.read_text().splitlines():
        m = SEC.match(line)
        if m:
            sec, mood = m["title"], m["mood"]
            continue
        m = ROW.match(line)
        if not m:
            continue
        cues = set(m["cue"].split())
        text = m["text"].strip().replace(" † ", " ").replace("†", "")
        r = {"id": m["id"], "section": sec, "mood": mood, "cues": cues, "text": text, "after": m["after"].strip()}
        if "WEF" in cues:
            w = WEFCUT.search(text)
            cuts = [(_secs(w[1]), _secs(w[2]))] + ([(_secs(w[3]), _secs(w[4]))] if w[3] else [])
            r["wef"] = cuts
            r["text"] = WEFCUT.sub("", text).strip().strip('"')
        rows.append(r)
    return rows


# --------------------------------------------------------------------------- what the model reads

RESPELL = [  # (script spelling, TTS input): see the pronunciation list in recording_copy.md
    ("Hilaree", "Hillary"), ("Sankhuwasabha", "Sunkhuwasabha"), ("Yukta", "Yookta"),
    ("Pur Bahadur", "Poor Bahadur"), ("Namgye", "Namgyay"), ("Yulha Nurbu", "Yoolha Noorboo"),
    ("Dawa Chhiring", "Dahwa Chiring"), ("Kantipur", "Kantipoor"), ("Swayambhunath", "Swayambhoo-nath"),
    ("Pam Dorjee", "Pahm Dorjee"), ("Gelje", "Geljay"), ("Pasang Nima", "Passung Neema"),
    ("Dawa Chettar", "Dahwa Chettar"), ("Elite Exped", "Elite Ex-ped"), ("Hkakabo Razi", "Kakahbo Rahzee"),
    ("Papsura", "Pahpsoora"), ("Lhotse", "Lohtsay"), ("Anup", "Anoop"), (" Rai", " Rye"),
    ("Jost Kobusch", "Yost Kobush"), ("Chamonix", "Shamonee"), ("Dhruba Jyoti Guha", "Drooba Jyotee Gooha"),
    ("Fursemba", "Foorsemba"), ("Nirmal Purja", "Neermal Poorja"),
]


# Per-line TTS input overrides. w08b (N3): with the nickname in quote marks every take paused after "Yukta"
# ("Pur Bahadur Yukta, | Gurung from Laprak"), so the model gets it without the marks.
TTS_OVERRIDE = {"w08b": "Poor Bahadur Yookta Gurung, from Laprak, kept climbing."}


def tts_text(text, raw=False):
    t = text
    if raw:
        return t
    for a, b in RESPELL:
        t = t.replace(a, b)
    t = t.replace("…", "...").replace("‘", "'").replace("’", "'")
    return t


# Whisper hears the respellings; these map its spellings back to the script words for the word check.
SAME = {"hillary": "hilaree", "hillary's": "hilaree", "anoop": "anup", "rye": "rai", "ray": "rai",
        "kobush": "kobusch", "kobusch's": "kobusch", "kantipoor": "kantipur", "kantipur's": "kantipur",
        "dorji": "dorjee", "dorje": "dorjee", "gelje": "gelje", "geljay": "gelje", "gelge": "gelje",
        "neema": "nima", "chetar": "chettar", "chetter": "chettar", "chhettar": "chettar", "dahwa": "dawa",
        "exped": "exped", "expeds": "exped", "lotse": "lhotse", "lhotsay": "lhotse", "lohtsay": "lhotse",
        "sankhuwasabha": "sankhuwasabha", "meters": "metres", "eleven30": "eleven thirty",
        "okay": "ok", "colour": "color", "c3": "c three", "c4": "c four", "pam": "pam", "pahm": "pam",
        "hilary": "hilaree", "lulita": "lalita", "lolita": "lalita", "pasung": "pasang", "hillery": "hilaree", "nelson's": "nelsons", "morrison's": "morrisons"}

GLOSSARY = ("Hilaree Nelson, Jim Morrison, Manaslu, Camp Three, Camp Four, Elite Exped, Pam Dorjee, Karma Gelje, "
            "Pasang Nima, Dawa Chettar, Sherpa, Lhotse, Everest, Anup Rai, Sankhuwasabha, Jost Kobusch, Buddha, "
            "Kantipur, Everest Chronicle, Alan Arnette, corniced, knife-edge, Telluride, Chamonix, Papsura, "
            "Hkakabo Razi, Mount Tyree, Myanmar, Laprak, Gorkha, Pur Bahadur Gurung, Yukta, Kristin Harila, "
            "Palden Namgye, Yulha Nurbu, Pemba Sharwa, Ian McCammon, Himalayan Database, Kathmandu Post, "
            "Swayambhunath, Dawa Chhiring Sherpa, Lalita Rai, Thomson Reuters Foundation, Broad Peak, Nirmal Purja, "
            "Dhruba Jyoti Guha, Fursemba Sherpa, Decision Altitude.")

# --------------------------------------------------------------------------- pilot passages

PASSAGES = {
    "p1_cold_open": ("c00", "p02"),
    "p2_turn_to_fall": ("t01", "f05"),
    "p3_anup_rai": ("a01", "a19"),
}


def passage(name, rows=None):
    rows = rows or parse()
    ids = [r["id"] for r in rows]
    a, b = PASSAGES[name]
    return rows[ids.index(a): ids.index(b) + 1]


def pilot_rows():
    rows = parse()
    return [r for p in PASSAGES for r in passage(p, rows)]


# --------------------------------------------------------------------------- delivery variants
# Per mood: exaggeration, cfg_weight, temperature, target articulation rate (words per minute of speech,
# edge to edge of the line), phrase gap range (s), paragraph gap (s). Tags adjust these (TAGS).
# A = episode 01 s3 (calm 0.66/0.25/0.75, suspense 0.76/0.22/0.75, fixed tempo 0.92, gaps 0.6-0.85 / 1.1).

TENSE_MOODS_A = {"cold", "tension", "turn", "dp2", "fall"}
A_CALM, A_SUSP = (0.66, 0.25, 0.75), (0.76, 0.22, 0.75)

MOODS = {
    "B": {  # dramatic contrast: hotter tension, faster lean-in, real slowdowns, more air in the turn and fall
        "cold":     (0.80, 0.22, 0.78, 168, (0.55, 0.75), 1.2),
        "promise":  (0.78, 0.24, 0.78, 170, (0.50, 0.70), 1.2),
        "setup":    (0.60, 0.35, 0.75, 182, (0.45, 0.60), 0.95),
        "intrigue": (0.70, 0.28, 0.78, 176, (0.50, 0.65), 1.0),
        "dp1":      (0.55, 0.32, 0.72, 165, (0.65, 0.85), 1.1),
        "tension":  (0.84, 0.22, 0.80, 182, (0.40, 0.55), 1.1),
        "lens":     (0.58, 0.38, 0.75, 180, (0.45, 0.60), 0.95),
        "turn":     (0.82, 0.22, 0.80, 174, (0.75, 0.95), 1.3),
        "dp2":      (0.86, 0.22, 0.80, 182, (0.45, 0.60), 1.1),
        "fall":     (0.50, 0.18, 0.68, 128, (1.30, 1.60), 1.8),
        "samehour": (0.78, 0.24, 0.78, 174, (0.55, 0.70), 1.1),
        "anup":     (0.55, 0.30, 0.72, 166, (0.65, 0.85), 1.2),
        "sober":    (0.55, 0.32, 0.72, 165, (0.60, 0.80), 1.1),
        "close":    (0.48, 0.28, 0.70, 140, (0.90, 1.20), 1.5),
        "memorial": (0.45, 0.28, 0.68, 135, (0.90, 1.10), 1.5),
    },
    "C": {  # intimate close-mic storyteller: low exaggeration everywhere, slower, longer gaps, closer fx
        "cold":     (0.64, 0.26, 0.74, 160, (0.75, 0.95), 1.3),
        "promise":  (0.62, 0.26, 0.74, 160, (0.75, 0.95), 1.3),
        "setup":    (0.52, 0.32, 0.70, 162, (0.70, 0.90), 1.25),
        "intrigue": (0.56, 0.30, 0.72, 162, (0.70, 0.90), 1.25),
        "dp1":      (0.50, 0.32, 0.70, 155, (0.75, 0.95), 1.3),
        "tension":  (0.64, 0.26, 0.74, 166, (0.70, 0.90), 1.3),
        "lens":     (0.52, 0.34, 0.70, 164, (0.70, 0.90), 1.25),
        "turn":     (0.64, 0.26, 0.74, 162, (1.00, 1.20), 1.5),
        "dp2":      (0.66, 0.26, 0.74, 166, (0.75, 0.95), 1.3),
        "fall":     (0.42, 0.20, 0.62, 122, (1.40, 1.70), 1.9),
        "samehour": (0.62, 0.28, 0.72, 162, (0.75, 0.95), 1.3),
        "anup":     (0.48, 0.30, 0.68, 150, (0.90, 1.10), 1.4),
        "sober":    (0.50, 0.32, 0.70, 155, (0.75, 0.95), 1.3),
        "close":    (0.42, 0.26, 0.65, 132, (1.00, 1.30), 1.6),
        "memorial": (0.40, 0.26, 0.65, 128, (1.00, 1.30), 1.6),
    },
}
TAGS = {  # (exaggeration delta or None, absolute cfg or None, absolute temperature or None, wpm abs/None, wpm delta)
    "B": {"LIFT": (+0.12, 0.25, None, None, 0), "SLOW": (0.0, 0.18, None, 130, 0),
          "LOW": ("=0.42", 0.18, 0.65, 122, 0), "QUESTION": ("=0.55", 0.28, None, 130, 0),
          "QUOTE": (-0.08, None, None, None, -8), "FLAT": ("=0.35", 0.30, 0.60, 140, 0),
          "NAME": ("=0.50", 0.30, None, 128, 0)},
    "C": {"LIFT": (+0.10, 0.26, None, None, 0), "SLOW": (0.0, 0.20, None, 125, 0),
          "LOW": ("=0.38", 0.20, 0.62, 118, 0), "QUESTION": ("=0.50", 0.28, None, 125, 0),
          "QUOTE": (-0.05, None, None, None, -6), "FLAT": ("=0.32", 0.30, 0.60, 135, 0),
          "NAME": ("=0.45", 0.30, None, 125, 0)},
}
A_GAPS = ((0.60, 0.85), 1.1)
A_TEMPO = 0.92
TEMPO_RANGE = (0.80, 1.04)        # B/C: atempo = target / measured rate, clamped (pitch unchanged)
FX = {"AP": (2.5, -1.5, -22.0, 0.35),  # low shelf dB @150 Hz, de-harsh dB @3.5 kHz, room wet dB, RT60 s (ep01 fx.py)
    "A": (2.5, -1.5, -22.0, 0.35), "B": (2.5, -1.5, -22.0, 0.35), "C": (3.5, -2.0, -28.0, 0.25)}
LEVEL = {"LOW": -2.0, "FLAT": -1.0}   # B/C: speech level offset (dB) for these tags against the passage median


def mood_of(r):
    return "tension" if "TENSE" in r["cues"] else r["mood"]


def params(r, v):
    """-> dict exaggeration, cfg_weight, temperature, target_wpm, delivery label."""
    if v == "AP":
        p = params(r, "A")
        base = r.get("alt_of", r["id"])
        if base in AP_OVERRIDE and AP_ROUND2:
            p["exaggeration"], p["cfg_weight"], p["temperature"] = AP_OVERRIDE[base]
            p["delivery"] += "+r2"
        elif base in AP_REVEAL:
            p["exaggeration"], p["cfg_weight"], p["temperature"] = AP_REVEAL[base]
            p["delivery"] += "+reveal"
        elif ap_target(r):
            p["cfg_weight"] = AP_SLOW_CFG
            p["delivery"] += "+slow"
        p["target_wpm"] = ap_target(r)
        return p
    if v == "A":
        susp = mood_of(r) in TENSE_MOODS_A or r["cues"] & {"LIFT", "LOW", "SLOW", "QUESTION"}
        e, c, t = A_SUSP if susp else A_CALM
        return {"exaggeration": e, "cfg_weight": c, "temperature": t, "target_wpm": None,
                "delivery": "suspense" if susp else "calm"}
    e, c, t, w, _, _ = MOODS[v][mood_of(r)]
    for tag in sorted(r["cues"] & set(TAGS[v])):
        de, cc, tt, ww, dw = TAGS[v][tag]
        e = float(de[1:]) if isinstance(de, str) else min(0.95, e + de)
        c = cc if cc is not None else c
        t = tt if tt is not None else t
        w = ww if ww is not None else w + dw
    return {"exaggeration": round(e, 3), "cfg_weight": c, "temperature": t, "target_wpm": w,
            "delivery": "+".join([mood_of(r)] + sorted(r["cues"] - {"TENSE"})) }


def seeds_for(r, rnd=0):
    """Takes per line: 4, or 6 for short lines, names, quotes and tagged lines ([TAKES 4] in the script)."""
    if r.get("alt_of", r["id"]) in AP_REVEAL:
        return [7 + rnd * 100000 + 1000 * i for i in range(8)]
    n = 6 if (len(r["text"].split()) <= 4 or r["cues"] & {"QUOTE", "LIFT", "LOW", "SLOW", "QUESTION", "NAME", "FLAT"}) else 4
    base = 7 + rnd * 100000
    return [base + 1000 * i for i in range(n)]


def gap_after(r, v, nxt, rng):
    """Quiet (s) between the end of r's audible speech and the next line's; None at the end of a passage."""
    a = r["after"]
    if v in ("A", "AP"):
        (g0, g1), para = A_GAPS
    else:
        _, _, _, _, (g0, g1), para = MOODS[v][mood_of(r)]
    if a == "":
        return rng.uniform(g0, g1)
    if a == "¶":
        return para
    if a == "PAUSE":
        return para + 0.5
    if a == "~":
        return rng.uniform(0.25, 0.35)
    if a == "ROLL":
        return rng.uniform(0.12, 0.18)
    if a == "NAME":
        return {"A": 1.0, "AP": 1.0, "B": 0.8, "C": 1.0}[v]
    if a.startswith("BEAT"):
        return float(a.split()[1])
    if a.startswith("HOLD"):
        return float(a.split()[1]) + 1.0
    if a == "MIDROLL":
        return 2.0
    return 1.5   # END: title card / section end


MUSIC = {  # music / room cues for the edit, by the line they follow (from script.md v5.2)
    "c00": "[ROOM: high-altitude wind] under the WEF clip", "p02": "[STING] title card",
    "r13": "section end", "u03": "[DROP MUSIC] [ROOM: wind] before the turn",
    "t14": "[MUSIC IN: pulse]", "k14": "music: low sub-bass pad only",
    "k15": "[DROP MUSIC] at the speck; [HOLD 3 s] total silence", "f04": "[HOLD 2 s] empty face, room tone only",
    "f06": "[STING] split map; [MUSIC IN: tension]", "w02": "", "q10": "[MUSIC IN: sorrow]",
    "w14": "[DROP MUSIC] [ROOM: wind]", "x14": "[HOLD 3 s] wind only; comment card",
    "o09": "[HOLD 4 s] fade on the ridge; wind only, no music", "d25": "[MIDROLL] 1", "z02": "[MIDROLL] 3",
    "o05": "names hold together >=3 s on screen"}


def timing_sheet(path=HERE / "timing_sheet.csv"):
    rows = parse()
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "section", "mood", "cues", "after_cue", "quiet_A_s", "quiet_B_s", "quiet_C_s", "music_or_edit",
                    "text"])
        for i, r in enumerate(rows):
            nxt = rows[i + 1] if i + 1 < len(rows) else None
            q = []
            for v in "ABC":
                if r["after"] == "":
                    g = (A_GAPS[0] if v == "A" else MOODS[v][mood_of(r)][4])
                    q.append(f"{g[0]:.2f}-{g[1]:.2f}")
                else:
                    q.append(f"{gap_after(r, v, nxt, random.Random(0)):.2f}" if r["after"] != "~" else "0.25-0.35")
            w.writerow([r["id"], r["section"], mood_of(r), " ".join(sorted(r["cues"])), r["after"] or "-", *q,
                        MUSIC.get(r["id"], ""), r["text"]])
    return path


if __name__ == "__main__":
    rows = parse()
    words = sum(len(r["text"].split()) for r in rows if "WEF" not in r["cues"])
    print(f"{len(rows)} rows, {words} spoken words (WEF clips excluded)")
    for p in PASSAGES:
        ps = passage(p, rows)
        print(p, len(ps), "rows", sum(len(r["text"].split()) for r in ps if "WEF" not in r["cues"]), "words")
    print(timing_sheet())


# --------------------------------------------------------------------------- names check (variant "N")
# Every name in the pronunciation list, read once (A's calm delivery), for a human listen before the full render.
NAMES_CHECK = ["Manaslu.", "Laprak, in Gorkha.", "Sankhuwasabha.", "Yukta.", "Pur Bahadur Gurung.", "Palden Namgye.",
               "Yulha Nurbu.", "Pemba Sharwa.", "Dawa Chhiring Sherpa.", "Kantipur.", "Swayambhunath.", "Pam Dorjee.",
               "Karma Gelje.", "Pasang Nima.", "Dawa Chettar.", "Elite Exped.", "Hkakabo Razi.", "Papsura.", "Lhotse.",
               "Hilaree Nelson.", "Anup Rai.", "Lalita Rai.", "Jost Kobusch.", "Chamonix."]


def names_rows():
    return [{"id": f"v{i + 1:02d}", "section": "names", "mood": "setup", "cues": {"NAME"}, "text": t, "after": "NAME"}
            for i, t in enumerate(NAMES_CHECK)]


# --------------------------------------------------------------------------- names check v2 (variant "N2")
# Labelled alternatives for the names the creator flagged (5 Nov): each line = "Option N. <respelling>."
NAMES_V2 = [
    ("Pasang Nima", ["Pasang Neema", "Pah-sung Neema", "Passung Neema", "Pahsung Neema", "Pasung Neema"]),
    ("Sankhuwasabha", ["Sankhuwa-sabha", "Sankhuwasabha", "Sunkhuwasabha", "Sankhoowasabha", "Sunkoowasabha"]),
    ("Anup Rai", ["Anoop Rye", "Uh-noop Rye", "Unoop Rye"]),
    ("Lalita Rai", ["Lalita Rye", "Luh-li-taa Rye", "Lulitah Rye", "Luhleetah Rye"]),
    ("Chamonix", ["Shamonee", "Sha-mo-nee", "Shah-moh-nee", "Chamonix"]),
]
NUM = ["one", "two", "three", "four", "five"]


def names_v2_rows():
    out = []
    for g, (name, alts) in enumerate(NAMES_V2):
        for k, alt in enumerate(alts):
            out.append({"id": f"w{g}{k}", "section": name, "mood": "setup", "cues": {"NAME"}, "after": "NAME",
                        "text": f"Option {NUM[k]}. {alt}.", "raw": True})
    return out


def all_rows():
    """Every row of the recording copy plus the alternates (full render, variant AP)."""
    return parse() + alt_rows()


# Wording alternates awaiting creator approval (5 Nov). Rendered beside the current lines; the default join uses the
# current script wording. Each alternate replaces the listed row ids in the same slot with the same gap after it.
ALTERNATES = {}   # all four tweaks approved and merged into the copy (script v5.3, 5 Nov)


def alt_rows():
    base = {r["id"]: r for r in parse()}
    out = []
    for rid, alts in ALTERNATES.items():
        for aid, text, after in alts:
            r = dict(base[rid])
            r.update({"id": aid, "text": text, "alt_of": rid, "cues": set(base[rid]["cues"])})
            out.append(r)
    return out


# --------------------------------------------------------------------------- A+ (full render, creator pick 5 Nov)
# A exactly (calm 0.66/0.25/0.75, suspense 0.76/0.22/0.75, tempo 0.92, gaps 0.6-0.85 / 1.1) plus:
#  - [SLOW]/[LOW]/[QUESTION] and fall lines really slow: lower cfg at generation, tempo down to 0.78 and
#    B's in-line pause widening at a lighter setting, aiming at AP_SLOW_WPM (line span);
#  - four key reveal lines get 8 takes, a little more exaggeration, and the take with the widest pitch and
#    loudness movement wins.
AP_SLOW_WPM = {"SLOW": 132, "LOW": 126, "QUESTION": 128, "fall": 135}
AP_SLOW_CFG = 0.18
import os  # noqa: E402
AP_ROUND2 = os.environ.get("AP_ROUND2") == "1"   # set by gen.slurm callers for the round-2 rerolls only
AP_REVEAL = {"d22": (0.85, 0.22, 0.75), "f04": (0.66, 0.18, 0.72), "a11": (0.78, 0.22, 0.75), "x14": (0.80, 0.22, 0.75)}
AP_WIDEN = {",": 0.28, ":": 0.32, ";": 0.32, ".": 0.32, "…": 0.42}   # [SLOW]/[LOW]/fall/QUESTION lines only


# Round-2 takes (rnd 2) for lines whose round-1 takes were too fast even at the tempo floor: lower cfg slows
# Chatterbox's own pace. d22 also gets a pace target (round 1 ran 282 wpm on a five-word reveal).
AP_OVERRIDE = {"p02": (0.62, 0.12, 0.72), "f03": (0.72, 0.12, 0.75), "f06": (0.72, 0.12, 0.75),
               "d22": (0.80, 0.15, 0.75)}
AP_TARGET_EXTRA = {"d22": 150, "k12a": 135, "t05a": 160}   # t05a: the four fixers as one line, ~3 s (v5.5)   # k12a = N1 (v5.4), "taut, quiet, ~135 wpm"
AP_MAX_WPM = 190     # any other line: tempo eases a take faster than this (after 0.92) down to it, not below 0.84


def ap_target(r):
    if "ASIS" in r["cues"]:
        return None
    if r["id"] in AP_TARGET_EXTRA:
        return AP_TARGET_EXTRA[r["id"]]
    for tag in ("LOW", "SLOW", "QUESTION"):
        if tag in r["cues"]:
            return AP_SLOW_WPM[tag]
    return AP_SLOW_WPM["fall"] if r["mood"] == "fall" else None
