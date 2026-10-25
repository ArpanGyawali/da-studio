"""Build the Episode 01 edit decision list (edl.json), YouTube chapters and captions.

    python3 build_edl.py            # -> edl.json, chapters.txt, captions_en.srt, edl_table.md

Every cut, overlay and dip is anchored to a narration line (and, where it matters, to a
word inside it), found by text in voice_test/full_v2/timings_v2.csv and the word times in
edit/words_v2.json (word_timings.py). A new narration take re-times the whole edit: re-run
word_timings.py (Slurm), then this script, then render.

Inputs:  registry.json (every Ep01-/Brand- composition with its default props; refresh with
         `node scripts/export-registry.mjs` in remotion/ after changing Root.tsx defaults),
         timings_v2.csv, words_v2.json, ../flow/ (Veo clips, optional).
Output:  edl.json is read by remotion/src/Episode/Episode.tsx (composition "Ep01-Episode").

Shots are contiguous: each runs until the next one starts. Times in seconds on the
programme timeline (= narration = mix). The editorial notes beside each shot say why.
"""
from __future__ import annotations

import copy
import csv
import difflib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent
REPO = EP.parent.parent
TIMINGS = EP / "voice_test/full_v2/timings_v2.csv"
WORDS = HERE / "words_v2.json"
REGISTRY = json.loads((HERE / "registry.json").read_text())
FLOW_DIR = EP / "flow"
FPS = 30

# ---------------------------------------------------------------------------
# Narration anchors
# ---------------------------------------------------------------------------
ROWS = list(csv.DictReader(open(TIMINGS)))
LINES = [r for r in ROWS if r["kind"] == "line"]
WORDLINES = json.loads(WORDS.read_text()) if WORDS.exists() else []


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


def line(sub: str) -> dict:
    hits = [r for r in LINES if sub.lower() in r["line"].lower()]
    if len(hits) > 1:
        exact = [r for r in hits if r["line"].strip().lower() == sub.strip().lower()]
        hits = exact or hits
    if len(hits) != 1:
        raise SystemExit(f"anchor {sub!r}: {len(hits)} narration lines match")
    return hits[0]


def _words_for(r: dict) -> list[dict]:
    for w in WORDLINES:
        if abs(w["start"] - float(r["start_s"])) < 0.01 and w["line"] == r["line"]:
            return w["words"]
    return []


def A(sub: str, word: str | None = None, edge: str = "s", off: float = 0.0) -> float:
    """Time of a narration line (edge s/e) or of a word/phrase inside it."""
    r = line(sub)
    a, b = float(r["start_s"]), float(r["end_s"])
    if word is None:
        return round((a if edge == "s" else b) + off, 3)
    target = [_norm(t) for t in word.split()]
    ws = _words_for(r)
    toks = [_norm(w["w"]) for w in ws]
    best, best_i = 0.0, -1
    for i in range(len(toks) - len(target) + 1):
        sc = sum(difflib.SequenceMatcher(None, toks[i + k], t).ratio() for k, t in enumerate(target)) / len(target)
        if sc > best + 1e-9:
            best, best_i = sc, i
    if best >= 0.72:
        w0, w1 = ws[best_i], ws[best_i + len(target) - 1]
        t = w0["s"] if edge == "s" else w1["e"]
        return round(min(max(t, a - 0.05), b + 0.05) + off, 3)
    # Fallback: character position of the phrase in the line text.
    txt = r["line"]
    i = txt.lower().find(word.lower())
    if i < 0:
        raise SystemExit(f"anchor {sub!r}/{word!r}: phrase not found")
    if edge == "e":
        i += len(word)
    return round(a + (b - a) * i / max(1, len(txt)) + off, 3)


def words_of(sub: str, text: str | None = None) -> list[dict]:
    """Word-by-word times for a key line overlay (falls back to an even spread)."""
    r = line(sub)
    text = text or r["line"]
    out_words = text.split()
    ws = _words_for(r)
    toks = [_norm(w["w"]) for w in ws]
    res, j = [], 0
    for k, w in enumerate(out_words):
        n = _norm(w)
        hit = None
        for jj in range(j, len(toks) if k == 0 else min(j + 4, len(toks))):
            if difflib.SequenceMatcher(None, toks[jj], n).ratio() > 0.6:
                hit = jj
                break
        if hit is not None:
            res.append({"text": w, "at": ws[hit]["s"]})
            j = hit + 1
        else:
            a, b = float(r["start_s"]), float(r["end_s"])
            res.append({"text": w, "at": a + (b - a) * k / max(1, len(out_words))})
    return res


NARRATION_END = max(float(r["end_s"]) for r in LINES)

# ---------------------------------------------------------------------------
# Assets
# ---------------------------------------------------------------------------
FOOT = {  # graded Pexels clips (renders/01-everest-1996/footage), seconds
    "trial_establish": 10.03, "trial_trail": 6.0, "map_hands": 4.93,
    "amadablam_clouds": 11.9, "trekkers_queue": 9.33, "trekkers_setout": 4.93,
    "summit_ridge": 7.7, "plane_approach": 9.53, "blizzard_whiteout": 8.0,
    "heli_airborne": 4.43, "flags_slowmo": 10.07, "porters_close": 4.73,
    "lukla_16x9_teaser": 13.53,
    # second batch (graded 25 Oct, footage_edit.py)
    "headlamp_night": 8.93, "clouds_peak_storm": 12.37, "storm_clouds_dark": 8.93,
    "backpack_approach": 10.0, "tent_frost_wind": 4.83, "boudhanath_stupa": 8.0,
    "iceaxe_silhouette": 4.07, "icicles_macro": 3.67, "crampons_fixedrope": 3.07,
    "summit_alpenglow": 6.9, "milkyway_camp": 4.33,
}
FOOT_LABEL = {  # caption required on screen (sources.md / visuals README)
    "amadablam_clouds": "Ama Dablam, Khumbu region",
    "trekkers_queue": "Illustrative footage",
    "trekkers_setout": "Illustrative footage",
    "summit_ridge": "Illustrative footage",
    "heli_airborne": "Helicopter in the Himalaya, today · illustrative",
    "porters_close": "Illustrative footage",
    "headlamp_night": "Illustrative footage",
    "backpack_approach": "Illustrative footage",
    "crampons_fixedrope": "Illustrative footage",
    "iceaxe_silhouette": "Illustrative footage",
    "boudhanath_stupa": "Boudhanath, Kathmandu",
}
# Commons photos in remotion/public/episodes/01/photos (credit lines from sources.md).
PHOTO = {
    "everest": ("photos/south-col-argenberg.jpg", "Everest, 2009 · Photo: © Vyacheslav Argenberg, CC BY 4.0"),
    "icefall": ("photos/khumbu-icefall-gille.jpg", "Khumbu Icefall, 2005 · Photo: Uwe Gille, CC BY-SA 3.0"),
    "hillary": ("photos/hillary-step-debasish.jpg", "Hillary Step, 2010 · Photo: Debasish biswas kolkata, CC BY-SA 4.0"),
    "basecamp": ("photos/base-camp-kala-patthar-goutam1962.jpg", "Everest Base Camp from Kala Patthar · Photo: Goutam1962, CC BY-SA 4.0"),
    "camp4": ("photos/cloud-inversion-camp4-angelisherpa.jpg", "From Camp IV, South Col · Photo: AngeliSherpa, CC BY-SA 4.0"),
    "iss": ("photos/iss-everest-lhotse-nasa.jpg", "Everest and Lhotse from the ISS, 2010 · NASA / JSC (ISS022-E-37302), public domain"),
    "iss_northcol": ("photos/iss-north-col-nasa.jpg", "North Col from the ISS, 2011 · NASA Earth Observatory (ISS026-E-15208), public domain"),
    "northface": ("photos/north-face-rongbuk-galuzzi.jpg", "North Face from Rongbuk, Tibet, 2006 · Photo: Luca Galuzzi - www.galuzzi.it, CC BY-SA 2.5"),
    "southsummit": ("everest-south-summit-goutam1962.jpg", "Everest, South Summit and Yellow Band · Photo: Goutam1962, CC BY-SA 4.0"),
    # Added in the edit (logged in edit/README.md for sources.md)
    "alpenglow": ("photos/everest-alpenglow-nasa.jpg", "Everest at sunset, 2012 · Photo: NASA Goddard Space Flight Center, CC BY 2.0"),
    "lhotse_sunset": ("photos/lhotse-sunset-acenotorious.jpg", "Lhotse South Face at sunset, 2015 · Photo: AceNotorious, CC BY-SA 3.0"),
    "startrail": ("photos/gorakshep-startrail-samdesherpa.jpg", "Star trails over Gorak Shep, 2019 · Photo: Samdesherpa, CC BY-SA 4.0"),
    "duskclouds": ("photos/everest-dusk-clouds-megaurab09.jpg", "Everest above the clouds at dusk · Photo: Megaurab09, CC BY-SA 4.0"),
    "highcamp": ("photos/summit-camp-tirthakanji.jpg", "A high camp below Everest, 2013 · Photo: Tirthakanji, CC BY-SA 3.0"),
    "pumori": ("photos/pumori-clouds-argenberg.jpg", "Pumori in cloud, 2009 · Photo: © Vyacheslav Argenberg, CC BY 4.0"),
    "lhotse": ("photos/lhotse-horrell.jpg", "Lhotse, 2009 · Photo: Mark Horrell, CC BY-SA 3.0"),
    "sunset3": ("photos/everest-lhotse-makalu-sunset-nicholson.jpg", "Everest, Lhotse and Makalu at sunset, 2009 · Photo: Lindsey Nicholson, CC BY 2.0"),
}
# The nine Flow/Veo rows (shots.md); a clip at flow/{row}.mp4 or {row}_take*.mp4 replaces the card.
FLOW = {
    "1": "Summit ridge at 2 pm: wind plume, one anonymous climber from behind, standing still",
    "4": "Frosted wristwatch on a down mitten, hands past 2",
    "18": "Night: a line of headlamps snaking up a snow ridge, stars above",
    "38": "Oxygen regulator gauge, needle near empty, frost on the hose",
    "43": "Night whiteout on the col: one headlamp, a distant silhouette",
    "45a": "Night blizzard: anonymous silhouettes crouched together, far away",
    "49a": "Frost-covered VHF radio in a down mitten, transmit light blinking",
    "52": "Dawn on the South Col: torn tent fabric, empty ground, no people",
    "59a": "Empty summit ridge at dusk, long wind plume, no people",
}
FLOW_MAX = 8.0  # Veo clips are 8 s: keep each placement at or under this


def flow_file(row: str) -> str | None:
    exact = FLOW_DIR / f"{row}.mp4"
    if exact.exists():
        return f"episodes/01/flow/{row}.mp4"
    takes = sorted(FLOW_DIR.glob(f"{row}_take*.mp4"))
    return f"episodes/01/flow/{takes[0].name}" if takes else None


# ---------------------------------------------------------------------------
# Shot constructors (start time first; end = next shot's start)
# ---------------------------------------------------------------------------
SHOTS: list[dict] = []
OVERLAYS: list[dict] = []
DIPS: list[dict] = []
CHAPTERS: list[tuple[float, str]] = []


def _add(start: float, row: str, note: str, **kw) -> dict:
    s = {"id": f"s{len(SHOTS) + 1:03d}", "row": row, "note": note, "start": round(start, 3), "end": None, **kw}
    SHOTS.append(s)
    return s


def comp(start, cid, row, note, offset=0.0, rate=1.0, props=None, page_words=None, blizzard=None):
    reg = REGISTRY[cid]
    p = copy.deepcopy(reg["props"])
    p.update(props or {})
    s = _add(start, row, note, kind="comp", composition=cid, component=reg["component"], props=p,
             offset=offset, rate=rate, compSeconds=None, natural=reg["seconds"], page_words=page_words)
    if blizzard:
        s["blizzard"] = blizzard
    return s


def foot(start, clip, row, note, trim=0.0, rate=1.0, kb=None, blizzard=None, label=True):
    s = _add(start, row, note, kind="footage", src=f"episodes/01/footage/{clip}.mp4", clip=clip,
             trimBefore=trim, rate=rate)
    if kb:
        s["kb"] = kb
    if label and clip in FOOT_LABEL:
        s["label"] = FOOT_LABEL[clip]
    if blizzard:
        s["blizzard"] = blizzard
    return s


def photo(start, key, row, note, kb, grade="cold"):
    src, credit = PHOTO[key]
    return _add(start, row, note, kind="photo", src=f"episodes/01/{src}", credit=credit, kb=kb,
                grade=grade, photo=key)


def flow(start, row, note, rate=1.0, blizzard=None):
    s = _add(start, f"{row}", note, kind="flow", flowRow=row, desc=FLOW[row], rate=rate,
             file=flow_file(row))
    if blizzard:
        s["blizzard"] = blizzard
    return s


def black(start, row, note):
    return _add(start, row, note, kind="black")


def chapter(start, cid, title, row="—", note="chapter card", dip_in=0.4, dip_out=0.3, hold=0.1):
    """Chapter/lens card with a dip to black into it (and a short one out of it)."""
    s = comp(start, cid, row, note)
    DIPS.append({"at": round(start, 3), "out": dip_in, "hold": hold, "in": 0.45, "reason": f"into {title}"})
    s["dip_out_after"] = dip_out
    CHAPTERS.append((start, title))
    return s


# Overlays ------------------------------------------------------------------
def keyline(sub, start=None, end=None, text=None, position="center", size=84, italic=False):
    r = line(sub)
    st = start if start is not None else float(r["start_s"]) - 0.15
    en = end if end is not None else float(r["end_s"]) + 1.2
    OVERLAYS.append({"kind": "keyline", "id": f"k{len(OVERLAYS) + 1:03d}", "start": round(st, 3), "end": round(en, 3),
                     "text": text or r["line"], "words": [{"text": w["text"], "at": round(w["at"] - st, 3)} for w in words_of(sub, text)],
                     "position": position, "size": size, "italic": italic})


def kinetic(start, end, items, scrim=0.0):
    its = []
    for it in items:
        d = {"font": "display", "size": 200, "color": "ice", "y": 380, "weight": 700, "spacing": 0, "enter": "punch"}
        d.update(it)
        d["at"] = round(d["at"] - start, 3)
        d["out"] = round(d.get("out", end) - start, 3)
        its.append(d)
    OVERLAYS.append({"kind": "kinetic", "id": f"k{len(OVERLAYS) + 1:03d}", "start": round(start, 3), "end": round(end, 3),
                     "items": its, "scrim": scrim})


def name(at, end, who, role):
    OVERLAYS.append({"kind": "name", "id": f"n{len(OVERLAYS) + 1:03d}", "start": round(at, 3), "end": round(end, 3),
                     "name": who, "role": role})


def hud(start, end, cid, props=None, offset=0.0):
    reg = REGISTRY[cid]
    p = copy.deepcopy(reg["props"])
    p.update(props or {})
    p["durationSeconds"] = round(end - start + offset, 3)
    OVERLAYS.append({"kind": "comp", "id": f"h{len(OVERLAYS) + 1:03d}", "start": round(start, 3), "end": round(end, 3),
                     "composition": cid, "component": reg["component"], "props": p, "offset": offset})


def dip(at, out=0.5, hold=0.8, inn=0.5, reason=""):
    DIPS.append({"at": round(at, 3), "out": out, "hold": hold, "in": inn, "reason": reason})


KB_IN = {"from": [1.04, 0, 0], "to": [1.14, 0, 0]}


def kb(s0, s1, x0=0.0, y0=0.0, x1=None, y1=None):
    return {"from": [s0, x0, y0], "to": [s1, x0 if x1 is None else x1, y0 if y1 is None else y1]}


# ===========================================================================
# THE CUT
# ===========================================================================

# ---- 1. COLD OPEN (0:00-0:49): a cut every 2-5 s, kinetic type on the words ----
t_210 = A("Two-ten in the afternoon", "2")
flow(0.0, "1", "Cold open: the summit at 2:10; first frame already moving")
kinetic(0.0, A("Rob Hall is standing", edge="s", off=-0.45), [
    {"text": "2:10 PM", "at": max(1.15, t_210), "size": 250, "y": 330, "font": "display", "weight": 700},
    {"text": "10 MAY 1996", "at": A("Two-ten in the afternoon", "May"), "size": 46, "y": 640, "font": "data",
     "weight": 600, "spacing": 18, "color": "amber", "enter": "rise"},
])
photo(A("Rob Hall is standing", off=-0.45), "everest", "1", "'the highest point on Earth': slow push to the summit",
      kb(1.06, 1.2, 0, 2, -2, 6))
name(A("Rob Hall is standing", "Rob"), A("For a month, he's told", off=-0.25), "Rob Hall", "Expedition leader, Adventure Consultants")
flow(A("For a month, he's told", off=-0.15), "4", "Watch past 2 under 'For a month, he's told his clients one thing'")
# Timeline: the turnaround line drops on "one o'clock is our turnaround time", the red band and
# +70 counter run under the accelerating tick and land before the dead stop.
t_one = A("For a month, he's told", "one o'clock")
comp(t_one - 0.35, "Ep01-Timeline-ColdOpen", "3", "Timeline cold-open: line drops on 'turnaround time', +70 lands before the dead stop",
     offset=0.6, rate=0.9)
t_stop = 17.62  # K01 tick dead stop / I01 impact (sound/mix/markers_final.csv)
black(t_stop, "—", "Beat of black on the dead stop: 'It's now...'")
comp(A("It's now two-ten", "2", off=-0.05), "Ep01-ClockCard-ColdOpen", "2",
     "Clock card lands on 2:10 as he says it (punchline left to the kinetic type)", offset=1.05,
     props={"punchline": ""})
black(A("Seventy minutes past the deadline", off=-0.1), "—", "Kinetic: SEVENTY MINUTES PAST THE DEADLINE")
kinetic(A("Seventy minutes past the deadline", off=-0.1), A("And somewhere below him", off=-0.05), [
    {"text": "70 MINUTES", "at": A("Seventy minutes past the deadline", "70"), "size": 190, "y": 340, "color": "red"},
    {"text": "PAST THE DEADLINE", "at": A("Seventy minutes past the deadline", "past"), "size": 54, "y": 590, "font": "data",
     "weight": 600, "spacing": 20, "enter": "rise"},
])
photo(A("And somewhere below him", off=-0.05), "hillary", "39", "'somewhere below him is a client': the ridge below the summit",
      kb(1.05, 1.16, 3, 2, 5, 0))
hud(A("And somewhere below him", off=0.2), A("He has spent years", off=-0.35), "Ep01-HUD-ColdOpen")
flow(A("And somewhere below him", "Hall has a choice", off=-0.3), "1", "'Hall has a choice: turn him around, or wait'")
foot(A("He has spent years", off=-0.35), "backpack_approach", "—", "'one of Everest's most careful guides': a loaded climber from behind")
flow(A("Within the next thirty-six hours", off=-0.1), "43", "Flash-forward: the storm, under 'four people on his team will be dead'",
     blizzard=0.35)

# ---- TITLE: hard cut ----
t_title = A("Within the next thirty-six hours", edge="e", off=0.25)
comp(t_title, "Ep01-Title", "5", "Title card, hard cut from the cold open; holds under the first setup line")
CHAPTERS.append((0.0, "Cold open: 2:10 PM"))

# ---- 2. SETUP ----
# (the title holds under "In the spring of 1996...": the moraine drone is already in the cold open)
foot(A("In the spring of 1996", "He was a", off=-0.1), "trial_establish", "7a", "Row 7a: the drone glide toward the peaks after the title")
comp(A("In the spring of 1996", "between"), "Ep01-Stat-39Summits", "8", "Counter to 39 under 'thirty-nine climbers'")
comp(A("His company, Adventure Consultants", off=-0.1), "Ep01-Stat-65000", "9", "$65,000 a head")
# ($65,000 card holds under "What clients were really paying for was his judgement")
t_ch1 = A("What clients were really paying for", "one rule", off=0.05)
chapter(t_ch1, "Ep01-Chapter-1-TheRule", "The Rule", note="Chapter 1 lands on 'one rule'; 'Pick a turnaround time' plays over it")
foot(A("Pick a turnaround time. Stick", edge="e", off=0.1), "map_hands", "9a", "'Hall told his team it would probably be one in the afternoon'",
     rate=0.95)
photo(A("Hall told his team it would probably", "no matter", off=-0.1), "hillary", "—",
      "'no matter how close they were to the top': climbers just below the summit", kb(1.3, 1.42, -8, 6, -10, 7))
comp(A("With enough determination", off=-0.25), "Ep01-Quote-Hall", "10", "Hall's rule, pages on the spoken sentences",
     page_words=[("With enough determination", None), ("With enough determination", "The trick")])
# trial_trail (row 13) is the same drone source as trial_establish 41 s earlier: a still instead (see footage needs)
photo(A("One of his clients knew", off=-0.1), "southsummit", "13", "Doug Hansen introduced: the summit he had missed", kb(1.0, 1.1, 0, 0, 0, 3))
name(A("One of his clients knew", "Doug Hansen", off=-0.05), A("A year earlier, on Hall's 1995", off=-0.4),
     "Doug Hansen", "Client, Hall's team")
comp(A("A year earlier, on Hall's 1995", off=-0.15), "Ep01-RouteMap-Hansen1995", "11", "330 ft short, 1995")
foot(A("Hall had felt sorry for him", off=-0.15), "boudhanath_stupa", "6", "'He talked Hansen into trying again': back in Kathmandu")
comp(A("I want to get this thing done", off=-0.25), "Ep01-Quote-Hansen", "12", "Hansen's words, synced pages",
     page_words=[("I want to get this thing done", None), ("I want to get this thing done", "I don't want")])
photo(A("A few minutes' walk down the glacier", off=-0.15), "basecamp", "—", "'a second team, Mountain Madness': tents, tighter",
      kb(1.3, 1.42, -6, -6, -9, -7))
name(A("A few minutes' walk down the glacier", "Scott Fischer", off=-0.7), A("Its lead Sherpa, the sirdar", off=-0.25),
     "Scott Fischer", "Leader, Mountain Madness")
comp(A("Its lead Sherpa, the sirdar", off=-0.2), "Ep01-Profile-Lopsang", "15", "Lopsang: sirdar, no bottled oxygen, 23")
comp(A("By his own account he was twenty-three", "And for this", off=-0.2), "Ep01-Stat-PayGap", "14", "$65,000 vs about $2,000")
photo(A("Remember his name", off=-0.35), "icefall", "—", "'Remember his name': the Icefall, his route", kb(1.04, 1.15, 0, 3, 2, -1))
name(A("Remember his name", off=0.0), A("Remember his name", edge="e", off=-0.3), "Lopsang Jangbu Sherpa", "Sirdar, Mountain Madness")
foot(A("Over the next thirty-six hours, Hall would break", off=-0.15), "amadablam_clouds", "16",
     "Re-hook: the weather building", rate=0.9)

# ---- 3. THE CLIMB ----
t_ch2 = A("And near the top, one man", edge="e", off=-0.45)
chapter(t_ch2, "Ep01-Chapter-2-TheClimb", "The Climb", note="Chapter 2; 'At seven in the evening...' starts under it")
photo(A("At seven in the evening", "the wind on the South", off=-0.4), "camp4", "17", "'the wind on the South Col suddenly dropped': dusk at Camp IV",
      kb(1.03, 1.1, 0, 0, -2, 1), grade="dusk")
foot(A("At eleven-thirty-five, Hall's team", off=-0.05), "headlamp_night", "18", "Departure: headlamps and gear at night (real footage in place of AI row 18)")
hud(A("At eleven-thirty-five, Hall's team", off=0.1), A("Fischer's team followed at midnight", off=-0.45), "Ep01-HUD-Departure",
    {"tickStart": 1.2, "tickEnd": 6.0})
comp(A("Fischer's team followed at midnight", off=-0.6), "Ep01-Stat-33Climbers", "20", "33 set out")
black(A("Not all of them would come back down", off=-0.25), "—", "Hook line on black")
keyline("Not all of them would come back down", end=A("The plan depended on ropes", off=-0.1))
comp(A("The plan depended on ropes", off=-0.05), "Ep01-RouteMap-Ascent", "19", "'fix lines on the steep sections': the route draws",
     props={"drawStart": 0.4, "drawEnd": 5.2})
t_rope = A("The plan depended on ropes", "were meant", off=-0.3)
SHOTS[-1]["compSecondsOverride"] = None
comp(t_rope, "Ep01-Diagram-RopePlan", "21", "Rope plan; the line fails on 'It didn't happen that way'",
     props={"failAt": round(A("It didn't happen that way") - t_rope, 2)})
comp(A("We're going to fix line tomorrow", off=-0.3), "Ep01-TwoAccounts-Ropes", "22", "Ang Dorje vs Lopsang")
foot(A("And he was busy", off=-0.3), "trekkers_queue", "24", "Short-roping / the slope", trim=0.0, rate=0.9)
comp(A("Whatever the reason, the ropes weren't ready", "Climbers stacked", off=-0.6), "Ep01-Stat-NearlyAnHour", "25",
     "Nearly an hour")
foot(A("And on the mountain, an hour is everything", off=-0.1), "iceaxe_silhouette", "—", "'an hour is everything': an axe biting into ice")
foot(A("By half past eleven, three of Hall's clients", off=-0.3), "crampons_fixedrope", "—", "'worried about the pace': crampons on the fixed rope")
photo(A("By half past eleven, three of Hall's clients", "Stuart Hutchison", off=-0.5), "highcamp", "—", "11:30: the summit still far above the camp",
      kb(1.04, 1.14, 0, 3, 0, 5))
name(A("By half past eleven, three of Hall's clients", "Stuart Hutchison", off=-0.1), A("Hutchison said later", off=-0.35),
     "Stuart Hutchison", "Client, Hall's team")
comp(A("Hutchison said later", off=-0.2), "Ep01-Quote-Hutchison", "26", "Hutchison: the 1 P.M. turnaround")
comp(A("Taske did the arithmetic", off=-0.2), "Ep01-Timeline-TurnedBack", "27", "Three turned back; 'They all made it home' lands on 'The rule worked'",
     rate=0.9)
foot(A("At one-seventeen, the journalist", off=-0.3), "summit_ridge", "28a", "Krakauer leaves the summit", trim=0.0, rate=0.9)
name(A("At one-seventeen, the journalist", "Jon Krakauer", off=-0.1), A("The rule said one o'clock", off=-0.4),
     "Jon Krakauer", "Journalist, Hall's client")
comp(A("The rule said one o'clock", off=-0.3), "Ep01-Timeline-Full", "29", "Summit clock builds: 1 pm (some heard 2 pm); Hall's marker",
     offset=0.3, rate=1.0)
t_ch3 = A("Either way, at two-ten", off=-0.25)
chapter(t_ch3, "Ep01-Chapter-3-210PM", "2:10 PM", note="Chapter 3 card reads 2:10 PM as he says 'at two-ten, Rob Hall was still on top'")
comp(A("At two-thirty, Hall radioed", off=-0.45), "Ep01-Radio-JustInSight", "30", "'just in sight'")
flow(A("Hall had a rule. One o'clock", off=-0.15), "1", "The man on the summit, waiting")
hud(A("Hall had a rule. One o'clock", off=0.15), A("And Hall knew it", off=-0.1), "Ep01-HUD-SummitWait",
    {"fromTime": "14:30", "tickStart": 1.0, "tickEnd": 12.0})
photo(A("But Hansen had been here before", "A year earlier", off=-0.2), "southsummit", "—",
      "'three hundred and thirty feet below this summit'", kb(1.2, 1.32, 2, -3, 4, -5))
comp(A("And Hall knew it", off=-0.1), "Ep01-Timeline-ColdOpen", "31", "+70 and counting under the accelerating tick",
     offset=3.0, rate=1.0)
black(A("So he waited", off=-0.08), "—", "Dead stop: 'So he waited.'")
keyline("So he waited", end=A("After three o'clock, Doug Hansen", off=-0.05), size=96)
comp(A("After three o'clock, Doug Hansen", off=-0.05), "Ep01-Timeline-Full", "31", "Hansen after 3 pm; 'Hall waited more than an hour'",
     offset=5.2, rate=1.12)
# (the ISS still runs from "But while Hall waited": no second Ama Dablam)
foot(A("But while Hall waited, something else", off=-0.15), "storm_clouds_dark", "—", "'something else was changing': dark cloud building")
photo(A("The air pressure over Everest", off=-0.2), "iss", "62", "'over Everest': from orbit", kb(1.02, 1.12, 0, 0, 1, 1))

# ---- MID-ROLL 1 ----
t_mr1 = float([r for r in ROWS if r["kind"] == "midroll"][0]["start_s"])
dip(t_mr1, out=0.5, hold=0.8, inn=0.0, reason="MID-ROLL 1 (riser hard-ends on the break)")
black(t_mr1, "32", "MID-ROLL 1: black")

# ---- LENS 1 ----
t_lens1 = t_mr1 + 0.8
chapter(t_lens1, "Ep01-Lens-PlanContinuation", "Plan continuation", row="33", note="Lens 1 card fades up after the break")
SHOTS[-1]["minSeconds"] = 6.0
foot(A("The answer isn't only about mountains", off=-0.2), "plane_approach", "35", "Not only mountains: the take-off")
comp(A("Safety researchers have a name for it", "People keep", off=-0.3), "Ep01-Statement-Lopsang", "33",
     "Definition card: plan continuation (statement in the lens style)",
     props={"style": "statement", "kicker": "Plan continuation",
            "pages": ["People keep following a plan after the conditions that made it safe have changed."],
            "emphasis": "after the conditions", "sourceNote": "Sources: Orasanu & Martin, NASA Ames, 1998; Orasanu, Fischer & Davison, IFAC 2002",
            "holdSeconds": 1})
comp(A("Researchers at M-I-T", off=-0.15), "Ep01-Stat-MITStorms", "36", "51% vs 15%")
black(A("Close to the goal. Behind the clock", off=-0.2), "—", "Typographic beat: the lens in one line")
keyline("Close to the goal. Behind the clock", end=A("Everest has its own version", off=-0.2), text="Close to the goal. Behind the clock.", size=84)
photo(A("Everest has its own version", off=-0.2), "iss_northcol", "—", "'Everest has its own version of this data'",
      kb(1.04, 1.14, 2, 2, -2, -1))
comp(A("Everest has its own version", "A study", off=-0.2), "Ep01-Stat-SummitDial", "37", "9-10 am vs 1-2 pm")
# (row 4 watch clip runs from "None of this makes Hall careless")
flow(A("None of this makes Hall careless", off=-0.2), "4", "'The plan was right when it was made. Each extra minute felt small'")
flow(A("Each extra minute felt small", "And every one", off=-0.2), "38", "'judged by a brain short of oxygen'")

# ---- 4. THE TURN ----
t_ch4 = A("By four o'clock, snow was falling", off=-0.6)
chapter(t_ch4, "Ep01-Chapter-4-TheStorm", "The Storm", note="Chapter 4; 'By four o'clock, snow was falling' under it")
foot(A("A weather study would later", off=-0.25), "blizzard_whiteout", "38a", "Snow falling; 'should have provided a warning'",
     rate=1.0)
photo(A("At around four-fifteen, the accounts say", off=-0.2), "hillary", "39", "Above the Hillary Step", kb(1.12, 1.24, -3, 3, -6, 4))
hud(A("At around four-fifteen, the accounts say", off=0.1), A("He and Hansen needed oxygen", off=-0.6), "Ep01-HUD-OxygenCall")
comp(A("He and Hansen needed oxygen", off=-0.6), "Ep01-Radio-Oxygen", "40", "'He and Hansen need oxygen'")
t_oxy = A("There were full bottles waiting", off=-0.15)
comp(t_oxy, "Ep01-Diagram-OxygenCache", "41", "Full bottles; Harris's report; 'They weren't.' on the word",
     props={"callAt": round(A("There were full bottles waiting", "Andy Harris") - t_oxy, 2),
            "revealAt": round(A("They weren't") - t_oxy, 2)})
flow(A("From his camp on a nearby peak", off=-0.3), "49a", "Cotter's calls: the radio in the mitten")
name(A("From his camp on a nearby peak", "Guy Cotter", off=-0.1), A("From his camp on a nearby peak", "Hall stayed", off=-0.45),
     "Guy Cotter", "Guide, on Pumori by radio")
black(A("From his camp on a nearby peak", "Hall stayed", off=-0.3), "—", "'Hall stayed.' on black")
keyline("From his camp on a nearby peak", start=A("From his camp on a nearby peak", "Hall stayed", off=-0.3),
        end=A("At five-thirty, Lopsang", off=-0.1), text="Hall stayed.", size=96)
photo(A("At five-thirty, Lopsang", off=-0.1), "sunset3", "—", "5:30 pm: the last light on Everest", kb(1.1, 1.22, 8, 6, 9, 7), grade="dusk")
hud(A("At five-thirty, Lopsang", off=0.15), A("Lopsang was the last survivor", off=-0.3), "Brand-StoryClockHUD",
    {"date": "10 MAY 1996", "fromTime": "17:30", "toTime": "17:30", "tickStart": 0, "tickEnd": 0, "label": "South Summit",
     "turnaroundTime": None, "turnaroundLabel": None})
foot(A("Lopsang was the last survivor", off=-0.3), "clouds_peak_storm", "—", "'Andy Harris was never found': cloud boiling over a peak")
comp(A("Then the storm arrived in full", off=-0.1), "Ep01-Stat-Wind", "44", "~70 mph", blizzard=0.5)
flow(A("Below, a group of climbers led by", off=-0.2), "43", "Lost in the whiteout", blizzard=0.35)
t_col = A("Eleven people huddled together", off=-0.4)
comp(t_col, "Ep01-Map-SouthColNight", "45", "South Col schematic; sky clears on the word", blizzard=0.4,
     props={"stormFrom": 0.8, "clearAt": round(A("Eleven people huddled together", "When the sky") - t_col, 2)})
flow(A("Fischer's other guide, Anatoli Boukreev", off=-0.2), "45a", "The huddle; Boukreev goes out alone", blizzard=0.35)
name(A("Fischer's other guide, Anatoli Boukreev", "Anatoli Boukreev", off=-0.1), A("Two of Hall's clients were left", off=-0.4),
     "Anatoli Boukreev", "Guide, Mountain Madness")
foot(A("Two of Hall's clients were left", off=-0.25), "tent_frost_wind", "—", "Left out on the ice: a tent in the wind (soft upscale: short cut)", blizzard=0.35)
photo(A("Two of Hall's clients were left", "Beck Weathers", off=-0.25), "camp4", "—", "Beck Weathers and Yasuko Namba named: Camp IV at night, blizzard layer",
      kb(1.15, 1.25, -2, -3, -3, -2), grade="night")
SHOTS[-1]["blizzard"] = 0.45
name(A("Two of Hall's clients were left", "Beck Weathers", off=-0.1), A("Higher up, Scott Fischer had collapsed", off=-0.35),
     "Beck Weathers", "Client, Hall's team")
flow(A("Higher up, Scott Fischer had collapsed", off=-0.25), "18", "'Higher up': headlamps on the ridge at night")
comp(A("In his own words: \"From the South Summit", off=-0.1), "Ep01-Quote-LopsangFischer", "46", "Lopsang's letter, a page per sentence",
     page_words=[("In his own words: \"From the South Summit", "From the South"),
                 ("In his own words: \"From the South Summit", "There I waited"),
                 ("Finally, he threatened me", None)])
flow(A("The Taiwanese team leader Makalu Gau", off=-0.2), "43", "Gau, stranded near them", blizzard=0.35)
name(A("The Taiwanese team leader Makalu Gau", "Makalu Gau", off=-0.1), A("The Taiwanese team leader Makalu Gau", "shouting", off=-0.25),
     "Makalu Gau", "Leader, Taiwanese team")
comp(A("The Taiwanese team leader Makalu Gau", "shouting", off=-0.25), "Ep01-Quote-Gau", "47", "'Scott, move, move!'; held under 'What isn't disputed'")
photo(A("At two-forty-six in the morning", off=-0.2), "pumori", "—", "2:46 am: Cotter's camp on Pumori", kb(1.05, 1.15, -2, 2, -3, 3), grade="night")
hud(A("At two-forty-six in the morning", off=0.1), A("At two-forty-six in the morning", "It might", off=-0.35), "Ep01-HUD-Night",
    {"toTime": "02:46", "tickStart": 0, "tickEnd": 0, "label": "Heard on Pumori"})
comp(A("At two-forty-six in the morning", "It might", off=-0.35), "Ep01-Radio-KeepMoving", "42", "'Keep moving! Keep going!'")
photo(A("At four-forty-three, Hall called again", off=-0.15), "startrail", "—", "4:43 am: stars over the Khumbu", kb(1.02, 1.1, 0, 0, 0, 2),
      grade="dusk")
hud(A("At four-forty-three, Hall called again", off=0.0), A("It had taken him more than twelve hours", off=-0.3), "Ep01-HUD-Night",
    {"tickStart": 0.2, "tickEnd": 1.6})
comp(A("It had taken him more than twelve hours", off=-0.3), "Ep01-Stat-12Hours", "48", "12+ hours vs half an hour", blizzard=0.3)
comp(A("When base camp asked about Doug", off=-0.3), "Ep01-Radio-DougNotHere", "49", "'Doug's not here' (the card carries the words)")
photo(A("And at first light, down on the Col", off=-0.2), "camp4", "51", "Hook into the break: first light from Camp IV",
      kb(1.12, 1.03, 2, 1, 0, 0), grade="dusk")
hud(A("And at first light, down on the Col", off=0.3), A("And at first light, down on the Col", edge="e", off=-0.2),
    "Brand-LowerThird-OpenLoop")
OVERLAYS[-1]["kind"] = "comp"

# ---- MID-ROLL 2 ----
t_mr2 = float([r for r in ROWS if r["kind"] == "midroll"][1]["start_s"])
dip(t_mr2, out=0.5, hold=0.9, inn=0.0, reason="MID-ROLL 2 (riser hard-ends on the break)")
black(t_mr2, "50", "MID-ROLL 2: black")

# ---- 5. FIRST LIGHT: decision point 2 ----
t_ch5 = t_mr2 + 0.9
chapter(t_ch5, "Ep01-Chapter-5-FirstLight", "First Light", note="Chapter 5 after the break")
flow(A("Early that morning, Stuart Hutchison", off=0.1), "52", "Dawn on the col, no people")
photo(A("He found them. Twenty feet apart", off=-0.15), "duskclouds", "—", "'He found them': cold blue light above the clouds, no people",
      kb(1.0, 1.1, 0, 0, 1, 2), grade="dusk")
foot(A("Namba's skin was the colour", "Weathers", off=-0.3), "icicles_macro", "—", "'caked in frost': ice, close")
comp(A("She was very near death", off=-0.3), "Ep01-Quote-Hutchison", "—", "Hutchison's words at the col (new pages, same card)",
     props={"style": "kinetic", "kicker": "The South Col, 11 May",
            "pages": ["She was very near death. I didn't know what to do.",
                      "[Weathers] was as close to death as a person can be and still be breathing."],
            "emphasis": "", "attribution": "Stuart Hutchison",
            "context": "on Yasuko Namba and Beck Weathers, as reported by Jon Krakauer",
            "sourceNote": "Source: Krakauer, Outside, Sept 1996", "holdSeconds": 1},
     page_words=[("She was very near death", None), ("Weathers, he said", "was as close")])
flow(A("Hutchison turned to the Sherpas", off=-0.2), "52", "The col in daylight, no people")
comp(A("As Krakauer reported his reasoning", off=-0.2), "Ep01-Statement-Lopsang", "—",
     "Lhakpa Chhiri's reasoning as Krakauer reported it (statement, not a quote)",
     props={"style": "statement", "kicker": "Lhakpa Chhiri's advice, as Krakauer reported it",
            "pages": ["Even if they could be dragged back to the tents, they would die before they could be carried down.",
                      "Trying would put everyone else on the Col at risk."],
            "emphasis": "", "sourceNote": "Source: Krakauer, Outside, Sept 1996", "holdSeconds": 1},
     page_words=[("As Krakauer reported his reasoning", "even if"), ("As Krakauer reported his reasoning", "and trying")])
photo(A("But understanding that someone is dying", off=-0.2), "iss_northcol", "—", "'Deciding that nothing more can be done'",
      kb(1.15, 1.26, -3, 2, -5, 1), grade="night")
foot(A("Most of the climbers on the Coll were going", "No one had", off=-0.6), "trekkers_setout", "24", "'No one had strength to spare' (other section of the trekkers source, 7 min after the queue)", rate=0.8)
black(A("They let Weathers and Namba be", off=-0.15), "—", "'They let Weathers and Namba be.' on black")
keyline("They let Weathers and Namba be", end=A("Jon Krakauer would later call it", off=-0.1), size=84)
comp(A("Jon Krakauer would later call it", off=-0.15), "Ep01-Quote-Hutchison", "—", "Krakauer: 'a classic act of triage'",
     props={"style": "kinetic", "kicker": "Camp IV, 11 May",
            "pages": ["a classic act of triage", "nobody doubted that it was the correct thing to do"],
            "emphasis": "", "attribution": "Jon Krakauer", "context": "Outside, September 1996",
            "sourceNote": "Source: Krakauer, Outside, Sept 1996", "holdSeconds": 1},
     page_words=[("Jon Krakauer would later call it", None), ("And when Hutchison told the others", "nobody doubted")])
photo(A("Nobody doubted the decision", off=-0.2), "lhotse_sunset", "—", "'any less devastating'", kb(1.08, 1.0, -1, 1, 0, 0), grade="dusk")

# ---- LENS 2 ----
t_lens2 = A("Mountain-rescue doctors have a scale", off=-0.5)
chapter(t_lens2, "Ep01-Lens-Hypothermia", "When cold looks like death", row="53", note="Lens 2 card")
comp(A("Mountain-rescue doctors have a scale", "At one stage", off=-0.3), "Ep01-Hypothermia-Stages", "53", "Stages III / IV")
comp(A("As body temperature falls toward", off=-0.25), "Ep01-Hypothermia-Heart", "54", "Heart slows")
comp(A("And judging how cold someone is", off=-0.25), "Ep01-Stat-183Cases", "55", "183 cases, 51.9%")
comp(A("That's why rescue medicine has a rule", off=-0.2), "Ep01-Quote-WarmAndDead", "56", "'No one is dead until warm and dead'",
     page_words=[("That's why rescue medicine has a rule", "no one is")])
flow(A("There were doctors on the Coll", off=-0.2), "52", "'no hospital, no way to warm anyone, and no time'")
comp(A("Late that afternoon, Beck Weathers stood up", off=-0.1), "Ep01-Statement-WeathersStood", "57",
     "The reveal card holds through 'He walked into camp on his own'")
# summit_alpenglow is recognisably K2: never under a line about Everest or "the summit", so not used
photo(A("And high above him, Rob Hall was still alive", off=-0.2), "everest", "—", "High above him: the summit at night",
      kb(1.22, 1.3, -2, 6, -3, 7), grade="night")
keyline("And high above him, Rob Hall was still alive", position="lower", size=76,
        end=A("And high above him, Rob Hall was still alive", edge="e", off=1.6))

# ---- 6. AFTERMATH ----
t_ch6 = A("On the morning of the eleventh", off=-0.3)
chapter(t_ch6, "Ep01-Chapter-6-Aftermath", "Aftermath", note="Chapter 6")
comp(A("On the morning of the eleventh", "with oxygen", off=-0.3), "Ep01-RouteMap-Rescue", "58", "Stopped 100-200 m short")
comp(A("Hall, on the radio, was still trying", off=-0.3), "Ep01-Radio-Thermos", "58", "'a big thermos of something hot'")
photo(A("At six-twenty that evening", off=-0.2), "alpenglow", "59", "6:20 pm: Everest at dusk", kb(1.05, 1.16, 10, 8, 12, 9), grade="dusk")
hud(A("At six-twenty that evening", off=0.15), A("Hi, my sweetheart", off=-0.5), "Ep01-HUD-LastCall")
comp(A("Hi, my sweetheart", off=-0.5), "Ep01-Radio-JanArnold", "59", "Jan Arnold call, warm, no static")
flow(A("Nobody heard from Rob Hall again", off=-0.15), "59a", "Empty summit ridge at dusk")
keyline("Nobody heard from Rob Hall again", end=A("On the north side of the mountain", off=0.6), size=84)
photo(A("On the north side of the mountain", "three climbers", off=-0.3), "northface", "60", "North side, Tibet",
      kb(1.03, 1.12, 0, 1, -1, -1))
comp(A("In two days, eight people died", off=-0.4), "Ep01-Names-EightDied", "61",
     "Eight names, white on black; Dorje Morup's name lands on 'Dorje Morup is still on the mountain'",
     props={"perNameSeconds": 1.75, "closing": ""})
comp(A("On May the thirteenth, a pilot", off=-0.15), "Ep01-Map-HelicopterRoute", "63", "The helicopter route")
foot(A("Civilian operators had turned the job down", "He said later", off=-0.3), "heli_airborne", "64", "Helicopter today, slowed about 1.5x", rate=0.7)
name(A("Civilian operators had turned the job down", "He said later", off=0.0), A("There was no place for us to land", off=-0.4),
     "Lt. Col. Madan K.C.", "Pilot, Royal Nepalese Army")
comp(A("There was no place for us to land", off=-0.3), "Ep01-Quote-MadanKC", "63", "Madan K.C. in his words")
photo(A("Weathers lost his right hand", off=-0.2), "icefall", "65", "Khumbu Icefall with Lhotse", kb(1.1, 1.02, 2, -2, 0, 0))
comp(A("And Lopsang Jangbu?", off=-0.15), "Ep01-Profile-Lopsang", "15", "Callback: his card returns")
photo(A("A month later, on September the twenty-first", off=-0.2), "lhotse", "66", "'an avalanche on the Lhotse Face': the face itself", kb(1.04, 1.16, 0, 2, 0, 4))
comp(A("A month later, on September the twenty-first", "killed him", off=-0.3), "Ep01-Statement-Lopsang", "66", "21 September 1996")
# (the Lopsang statement card holds under "He left a two-month-old child")

# ---- 7. CLOSE ----
comp(A("Three of Rob Hall's clients turned around", off=-0.3), "Ep01-Timeline-TurnedBack", "27",
     "Callback: they all made it home", offset=1.5, rate=1.1)
comp(A("For a month, Hall had drilled his team", off=-0.25), "Ep01-Quote-Hall", "10", "Callback: Hall's rule, pages on 'Getting up' and 'the trick'",
     page_words=[("For a month, Hall had drilled his team", "Getting up"), ("For a month, Hall had drilled his team", "The trick")])
# (Hall's quote card carries the whole line)
comp(A("But at two-ten P.M., with Doug Hansen", off=-0.25), "Ep01-Timeline-Full", "68", "The full timeline; the orange line holds",
     offset=4.0, rate=1.25)
black(A("He waited.", off=-0.1), "—", "'He waited.' on black")
keyline("He waited.", end=A("And neither man made it home", off=-0.05), size=96)
foot(A("And neither man made it home", off=-0.05), "milkyway_camp", "—", "'And neither man made it home': night sky over a peak")
keyline("And neither man made it home", end=A("So forget what you know", off=-0.1), size=84)
flow(A("So forget what you know", off=-0.1), "1", "'Put yourself on that summit'")
hud(A("It's two-ten P.M. The turnaround", off=-0.05), A("You can go down. Or you can wait", edge="e", off=0.3), "Ep01-HUD-ColdOpen")
photo(A("It's two-ten P.M. The turnaround", "Clouds are building", off=-0.25), "camp4", "51",
      "'Clouds are building in the valleys below': the cloud sea from Camp IV", kb(1.0, 1.08, 0, 2, 1, 0), grade="dusk")
photo(A("And Doug Hansen is still out there", off=-0.2), "hillary", "39", "'just below you... You can go down. Or you can wait.'",
      kb(1.05, 1.18, 0, 0, 3, 3))
t_q = 948.43  # K09 reprise: dead stop before the question (markers_final.csv)
comp(min(t_q, A("What would you have done?", off=-0.4)), "Ep01-Statement-WhatWouldYouDo", "69", "The question, in silence")
CHAPTERS.append((min(t_q, A("What would you have done?", off=-0.4)), "What would you have done?"))
foot(A("There's one last thing worth remembering", off=-0.2), "flags_slowmo", "67", "Prayer flags (2x slow motion in the grade)", trim=0.0, rate=1.0)
photo(A("For him, it was a matter of respect", off=-0.25), "basecamp", "—", "'guides who made the headlines... climbers whose stories became famous': the camp, slow drift",
      kb(1.18, 1.3, 6, -4, 3, -6))
foot(A("The people who made the climb possible", off=-0.3), "porters_close", "67a", "'The people who made the climb possible'", rate=0.95)
photo(A("So before we leave Everest", off=0.4), "icefall", "—", "'the climbing Sherpas of both teams': the Icefall, their route", kb(1.0, 1.1, 0, 2, 1, -1))
t_roll = A("Ang Dorje.") - 2.5
sh = comp(t_roll, "Ep01-SherpaRoll-Credits", "70", "The fourteen names, each as it is spoken; held through the last lines",
          props={"namesOnly": True})
sherpa_names = ["Ang Dorje.", "Lhakpa Chhiri.", "Kami.", "Ngawang Norbu.", "Tenzing.", "Arita.", "Chuldum.", "Lopsang Jangbu.",
                "Ngawang Topche.", "Tashi Tshering.", "Ngawang Dorje.", "Ngawang Sya Kya.", "Ngawang Tendi.", "Big Pemba."]
sh["props"]["nameAt"] = [round(A(n) - t_roll - 0.15, 2) for n in sherpa_names]
sh["props"]["closingAt"] = round(A("Fourteen names. Not background") - t_roll, 2)
CHAPTERS.append((t_roll, "The climbing Sherpas"))
END_PAD = 1.0  # names hold this long after the last word, then the end screen
t_end = NARRATION_END + END_PAD
_add(t_end, "—", "End screen with the Lukla teaser in the 'Next episode' frame", kind="endscreen",
     props=copy.deepcopy(REGISTRY["Brand-EndScreen"]["props"]),
     teaser="episodes/01/footage/lukla_16x9_teaser.mp4", teaserFrom=1.2, teaserSeconds=FOOT["lukla_16x9_teaser"])
dip(t_end, out=0.6, hold=0.15, inn=0.0, reason="into the end screen (it fades up itself)")

# ===========================================================================
# Resolve: ends, durations, time remaps, page syncs, validation
# ===========================================================================
SHOTS.sort(key=lambda s: s["start"])
for i, s in enumerate(SHOTS):
    s["end"] = SHOTS[i + 1]["start"] if i + 1 < len(SHOTS) else round(t_end + 20.0, 3)

# Dips out of chapter cards (short, at the cut after the card).
for i, s in enumerate(SHOTS):
    if s.get("dip_out_after") and i + 1 < len(SHOTS):
        DIPS.append({"at": s["end"], "out": s["dip_out_after"], "hold": 0.0, "in": 0.3, "reason": f"out of {s['composition']}"})

problems: list[str] = []
for s in SHOTS:
    slot = round(s["end"] - s["start"], 3)
    s["seconds"] = slot
    if slot <= 0.2:
        problems.append(f"{s['id']} {s['note']}: slot {slot:.2f} s")
    if s["kind"] == "comp":
        need = s["offset"] + slot * s["rate"]
        cs = round(max(s["natural"], need), 3)
        if s["component"] in ("ChapterCard", "RouteMap"):
            # Cards and map moves fit the slot exactly (the push-in / camera move completes).
            cs = round(max(need, 0.5), 3)
        s["compSeconds"] = cs
        # Long holds on cards get a slow push-in so nothing sits static (maps move themselves).
        if slot >= 11.0 and s["component"] not in ("RouteMap", "SherpaRoll", "NamesOneByOne", "ChapterCard"):
            s["push"] = round(min(1.035, 1 + 0.0022 * slot), 4)
        if "durationSeconds" in s["props"]:
            s["props"]["durationSeconds"] = round(min(cs, 60), 3)
        if s.get("page_words"):
            starts = []
            for sub, w in s["page_words"]:
                t = A(sub, w) if w else A(sub)
                starts.append(round(max(0.0, (t - s["start"] - 0.15) * s["rate"] + s["offset"]), 2))
            s["props"]["pageStarts"] = starts
        s.pop("page_words", None)
        s.pop("natural", None)
        s.pop("compSecondsOverride", None)
    if s["kind"] == "footage":
        avail = FOOT[s["clip"]] - s["trimBefore"] - 0.07
        if slot * s["rate"] > avail:  # auto-fit: slow the clip just enough
            s["rate"] = round(avail / slot, 3)
            s["note"] += f" (slowed to {s['rate']}x to fill the slot)"
        if s["rate"] < 0.55:
            problems.append(f"{s['id']} {s['clip']}: rate {s['rate']} is too slow for a {slot:.2f} s slot")
    if s["kind"] == "flow" and slot * s["rate"] > FLOW_MAX - 0.05:
        s["rate"] = round((FLOW_MAX - 0.05) / slot, 3)
        if s["rate"] < 0.8:
            problems.append(f"{s['id']} flow {s['flowRow']}: {slot:.2f} s is long for an 8 s Veo clip")
    s.pop("dip_out_after", None)
    s.pop("minSeconds", None)

OVERLAYS.sort(key=lambda o: o["start"])
DIPS.sort(key=lambda d: d["at"])
CHAPTERS.sort()

edl = {
    "episode": "01-everest-1996",
    "fps": FPS,
    "narrationEnd": round(NARRATION_END, 3),
    "endScreenSeconds": 20.0,
    "shots": SHOTS,
    "overlays": OVERLAYS,
    "dips": DIPS,
    "chapters": [{"t": round(t, 3), "title": ti} for t, ti in CHAPTERS],
}
(HERE / "edl.json").write_text(json.dumps(edl, indent=1, ensure_ascii=False) + "\n")


# ---------------------------------------------------------------------------
# YouTube chapters (from the cut)
# ---------------------------------------------------------------------------
def mmss(t: float) -> str:
    t = int(t + 0.5) if t > 0 else 0
    return f"{t // 60}:{t % 60:02d}"


ch_lines, last = [], -99.0
for t, ti in CHAPTERS:
    t = 0.0 if not ch_lines else t
    if t - last < 10:
        problems.append(f"chapter {ti!r} only {t - last:.1f} s after the previous one")
    ch_lines.append(f"{mmss(t)} {ti}")
    last = t
(HERE / "chapters.txt").write_text("\n".join(ch_lines) + "\n")

# ---------------------------------------------------------------------------
# Captions: narration text, at most 2 lines of 42 characters, split on the words' times
# ---------------------------------------------------------------------------
FIX = [(r"\bColl\b", "Col"), (r"M-I-T", "MIT"), (r"Madan K\. C\.", "Madan K.C."), (r"\bone P\.M\.", "1 P.M."),
       (r"two-ten P\.M\.", "2:10 p.m."), (r"It's now two-ten\.", "It's now 2:10.")]


def fix(t: str) -> str:
    for a, b in FIX:
        t = re.sub(a, b, t)
    return t


def wrap2(text: str, width: int = 42) -> list[str] | None:
    words, lines_, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) <= width:
            cur = f"{cur} {w}".strip()
        else:
            lines_.append(cur)
            cur = w
    lines_.append(cur)
    if len(lines_) > 2:
        return None
    if len(lines_) == 2:  # balance the two lines
        best = None
        for k in range(1, len(words)):
            a, b = " ".join(words[:k]), " ".join(words[k:])
            if len(a) <= width and len(b) <= width:
                sc = abs(len(a) - len(b))
                if best is None or sc < best[0]:
                    best = (sc, [a, b])
        return best[1] if best else lines_
    return lines_


def word_starts(words: list[str], ws: list[dict], a: float, b: float) -> list[float]:
    """Start time of every caption word, aligned to the recognised words (difflib)."""
    n = len(words)
    times: list[float | None] = [None] * n
    if ws:
        sm = difflib.SequenceMatcher(None, [_norm(w) for w in words], [_norm(w["w"]) for w in ws], autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
                for k in range(i2 - i1):
                    times[i1 + k] = ws[j1 + k]["s"]
            elif tag == "replace" and j2 > j1:
                times[i1] = ws[j1]["s"]
    times[0] = a if times[0] is None else max(a, min(times[0], a + 0.3))
    # fill gaps by character position between known neighbours
    known = [(i, t) for i, t in enumerate(times) if t is not None] + [(n, b)]
    for (i0, t0), (i1, t1) in zip(known, known[1:]):
        for k in range(i0 + 1, i1):
            times[k] = t0 + (t1 - t0) * (k - i0) / (i1 - i0)
    out, last = [], a
    for t in times:  # monotonic
        last = max(last, t)
        out.append(min(last, b))
    return out


def split_cues(words: list[str], times: list[float], a: float, b: float) -> list[tuple[float, float, str]]:
    """Split a narration line into caption cues at sentence/clause breaks, timed by words."""
    text = " ".join(words)
    if wrap2(text) and (b - a) <= 7.0:
        return [(a, b, text)]
    if len(words) < 4:
        return [(a, b, text)]

    def score(k):
        w = words[k]
        return 3 if re.search(r"[.?!][\"”]?$", w) else 2 if re.search(r"[,;:—][\"”]?$", w) else 0

    best = None
    for k in range(len(words) - 1):
        left, right = " ".join(words[: k + 1]), " ".join(words[k + 1:])
        if len(left) < 10 or len(right) < 8:
            continue
        fits = 1 if wrap2(left) else 0
        nxt = words[k + 1].lower().strip('"\u201c')
        soft = 40 if nxt in ("that", "and", "but", "or", "who", "which", "when", "while", "because", "so", "if") else 0
        weak = -80 if words[k].lower() in ("the", "a", "an", "of", "to", "his", "her", "their", "on", "in", "at") else 0
        sc = fits * 1000 + score(k) * 100 + soft + weak - abs(len(left) - len(right)) * 0.5
        if best is None or sc > best[0]:
            best = (sc, k)
    k = best[1] if best else len(words) // 2 - 1
    tsplit = times[k + 1]
    return split_cues(words[: k + 1], times[: k + 1], a, tsplit) + split_cues(words[k + 1:], times[k + 1:], tsplit, b)


cues = []
for r in LINES:
    a, b = float(r["start_s"]), float(r["end_s"])
    wl = fix(r["line"]).split()
    for ca, cb, ct in split_cues(wl, word_starts(wl, _words_for(r), a, b), a, b):
        cues.append([ca, cb, ct])
# readable durations: at least 1.2 s where the gap allows, never overlapping
for i, c in enumerate(cues):
    nxt = cues[i + 1][0] if i + 1 < len(cues) else c[1] + 3
    c[1] = min(max(c[1] + 0.25, c[0] + 1.2), nxt - 0.04)


def ts(t: float) -> str:
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


srt = []
for i, (a, b, t) in enumerate(cues, 1):
    srt.append(f"{i}\n{ts(a)} --> {ts(b)}\n" + "\n".join(wrap2(t) or [t]) + "\n")
(HERE / "captions_en.srt").write_text("\n".join(srt))

# ---------------------------------------------------------------------------
# Human-readable table + checks
# ---------------------------------------------------------------------------
tbl = ["| # | Start | End | Len | Row | Source | Note |", "| --- | --- | --- | --- | --- | --- | --- |"]
for s in SHOTS:
    src = s.get("composition") or s.get("clip") or s.get("photo") or (f"flow {s.get('flowRow')}" if s["kind"] == "flow" else s["kind"])
    tbl.append(f"| {s['id']} | {mmss(s['start'])} ({s['start']:.2f}) | {s['end']:.2f} | {s['seconds']:.1f} | {s['row']} | {src} | {s['note']} |")
(HERE / "edl_table.md").write_text("# Episode 01 edit decision list (generated by build_edl.py; do not edit)\n\n" + "\n".join(tbl) + "\n")

long = [s for s in SHOTS if s["seconds"] > 18 and s["kind"] not in ("endscreen",)]
print(f"{len(SHOTS)} shots, {len(OVERLAYS)} overlays, {len(DIPS)} dips, {len(cues)} caption cues")
print(f"narration ends {NARRATION_END:.2f} s; end screen from {t_end:.2f} s")
for s in long:
    print(f"  long shot: {s['id']} {s['seconds']:.1f} s {s['note']}")
flows = [s for s in SHOTS if s["kind"] == "flow"]
print(f"flow rows placed: {sorted(set(s['flowRow'] for s in flows))}; with clip files: {[s['flowRow'] for s in flows if s.get('file')]}")
for p in problems:
    print("  PROBLEM:", p)
