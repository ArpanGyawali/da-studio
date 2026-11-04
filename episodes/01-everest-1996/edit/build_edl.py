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
TIMINGS = EP / "voice_test/full_v7/timings_v7.csv"
WORDS = HERE / "words_v7.json"
REGISTRY = json.loads((HERE / "registry.json").read_text())
# Ep01-Profile-SummitDay presets (remotion/src/MountainProfile/presets.ts), exported by
# `node scripts/export-profile-presets.mjs` in remotion/.
PROFILE = json.loads((HERE / "profile_presets.json").read_text())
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
    "manaslu_16x9_teaser": 13.53,  # 5 Nov: slow push on the Manaslu base-camp photo (ffmpeg zoompan), end screen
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
    # Added 2 Nov 2026 (new_photos/CANDIDATES.md; Commons licences checked there). Illustrative only:
    # none shows 1996 or anyone who was there; credits as given in CANDIDATES.md.
    "lhotse_face_climbers": ("photos/lhotse-face-climbers-above-camp3-angelisherpa.jpg", "Climbers on the Lhotse Face above Camp III, 2026 · Photo: AngeliSherpa, CC BY-SA 4.0"),
    "everest_kp_gille": ("photos/everest-from-kala-patthar-gille.jpg", "Everest from Kala Patthar, 2005 · Photo: Uwe Gille, CC BY-SA 3.0"),
    "everest_kp_argenberg": ("photos/everest-from-kala-patthar-argenberg.jpg", "Everest from Kala Patthar, 2009 · Photo: Vyacheslav Argenberg, CC BY 4.0"),
    "basecamp_glacier": ("photos/base-camp-on-khumbu-glacier-sedhai.jpg", "Everest Base Camp on the Khumbu Glacier, 2024 · Photo: Nirojsedhai, CC BY-SA 4.0"),
    "makalu_8500": ("photos/makalu-from-8500m-southeast-ridge-angelisherpa.jpg", "Makalu from about 8,500 m on Everest, 2026 · Photo: AngeliSherpa, CC BY-SA 4.0"),
    "everest_dusk_glow": ("photos/everest-dusk-glow-megaurab09.jpg", "Last light on Everest, 2024 · Photo: Megaurab09, CC BY-SA 4.0"),
    "cwm_everest_lhotse": ("photos/western-cwm-everest-lhotse-6300m-angelisherpa.jpg", "Everest and Lhotse from 6,300 m in the Western Cwm, 2026 · Photo: AngeliSherpa, CC BY-SA 4.0"),
    "everest_aerial": ("photos/everest-aerial-scenic-flight-shankar.jpg", "Everest from a scenic flight, 2019 · Photo: shankar s., CC BY 2.0"),
    "lukla": ("photos/lukla-airport-twin-otter-sapkota.jpg", "Lukla Airport, 2026 · Photo: Nabin K. Sapkota, CC BY-SA 4.0"),
    "manaslu": ("photos/manaslu-pratapgrg.jpg", "Manaslu, 2017 · Photo: Pratapgrg, CC BY-SA 4.0"),
    "southcol_above": ("photos/south-col-from-above-8500m-angelisherpa.jpg", "The South Col and Lhotse from above 8,500 m, 2026 · Photo: AngeliSherpa, CC BY-SA 4.0"),
    "everest_pyramid": ("photos/everest-summit-pyramid-kala-patthar-goutam1962.jpg", "Everest summit pyramid from Kala Patthar · Photo: Goutam1962, CC BY-SA 4.0"),
    "climber_dusk": ("photos/climber-dusk-7800m-angelisherpa.jpg", "A climber near 7,800 m at dusk, 2026 · Photo: AngeliSherpa, CC BY-SA 4.0"),
    "sherpa_trail": ("photos/sherpa-on-trail-to-base-camp-goutam1962.jpg", "A Sherpa on the way to Everest Base Camp · Photo: Goutam1962, CC BY-SA 4.0"),
    "everest_cloud_aerial": ("photos/everest-summit-in-cloud-aerial-calflier.jpg", "Everest with its summit in cloud, from a flight, 2013 · Photo: calflier001, CC BY-SA 2.0"),
    "summit_ridge": ("photos/hillary-step-area-summit-ridge-angelisherpa.jpg", "Everest summit ridge, summit push, 2022 · Photo: AngeliSherpa, CC BY-SA 4.0"),
    "basecamp_pan": ("photos/base-camp-panorama-mckay-savage.jpg", "Everest Base Camp, 2007 · Photo: McKay Savage, CC BY 2.0"),
    "icefall_climbers": ("photos/sherpa-icefall-route-work-angelisherpa.jpg", "Climbers on the Icefall route toward Camp I, 2022 · Photo: AngeliSherpa, CC BY-SA 4.0"),
}
# The 15 Flow/Veo clips (shots.md; prompts in ../flow/VEO_PROMPTS.md). Each clip is placed at
# most twice. A file flow/AI_CLIP_<ID>.mp4 (any case), flow/<id>.mp4 or <id>_take*.mp4 replaces
# the placeholder card. desc = the short description shown on the placeholder.
FLOW = {
    "1": "Summit ridge at 2 pm: wind plume, one anonymous climber in dark grey from behind, standing still",
    "4": "Frosted wristwatch on a down mitten, hands past 2",
    "18": "Night: a line of headlamps snaking up a snow ridge, stars above",
    "18B": "Night: two distant anonymous silhouettes, one supporting the other",
    "38": "Oxygen regulator gauge, needle near empty, frost on the hose",
    "43": "Night whiteout on the col: one headlamp, a distant silhouette",
    "45A": "Night blizzard: anonymous silhouettes crouched together, far away",
    "49A": "Frost-covered VHF radio in a down mitten, transmit light blinking",
    "52": "Dawn on the South Col: torn tent fabric, empty ground, no people",
    "59A": "Empty summit ridge at dusk, long wind plume, no people",
    "HANSEN_95": "Deep snow and late light high on a ridge: a climber turns back (1995), no storm",
    "ROPES_QUEUE": "A queue of anonymous climbers waiting on fixed ropes below a rock step",
    "OXYGEN_BOTTLES": "Two orange oxygen cylinders half-buried in snow, no people",
    "COL_MORNING": "A rescuer from behind, kneeling in fog on the col; no one else visible",
    "WEATHERS_STANDS": "A lone distant silhouette rises and stumbles toward the tents",
}
FLOW_MAX = 8.0  # Veo clips are 8 s: keep each placement at or under this
FLOW_USES_MAX = 2  # house rule: each AI clip at most twice


def flow_file(row: str) -> str | None:
    files = {f.name.lower(): f.name for f in FLOW_DIR.glob("*.mp4")} if FLOW_DIR.exists() else {}
    rid = row.lower()
    for key in (f"ai_clip_{rid}.mp4", f"{rid}.mp4"):
        if key in files:
            return f"episodes/01/flow/{files[key]}"
    takes = sorted(n for k, n in files.items() if k.startswith(f"{rid}_take"))
    return f"episodes/01/flow/{takes[0]}" if takes else None


# Altitudes shown in the story clock: only the two sourced heights (Patterson's map, sources.md).
ALT_SUMMIT = "8,848 m"
ALT_COL = "7,906 m"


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


def photo(start, key, row, note, kb, grade="cold", blizzard=None):
    src, credit = PHOTO[key]
    s = _add(start, row, note, kind="photo", src=f"episodes/01/{src}", credit=credit, kb=kb,
             grade=grade, photo=key)
    if blizzard:
        s["blizzard"] = blizzard
    return s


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


def ovl(start, end, component, props, note="", offset=0.0):
    """Transparent overlay drawn by a component (no Root.tsx composition needed)."""
    OVERLAYS.append({"kind": "comp", "id": f"o{len(OVERLAYS) + 1:03d}", "start": round(start, 3), "end": round(end, 3),
                     "composition": f"(overlay) {component}", "component": component, "props": props,
                     "offset": offset, "note": note})


def research(start, end, text):
    """The ONE short research label a lens point gets on screen (bottom-right)."""
    ovl(start, end, "ResearchLabel", {"text": text}, note="lens research label")


def punch(start, end, text, word_t, attribution, quoted=True, note=""):
    """2-5 punchline words in large serif over the picture, landing on the spoken word.
    The scrim fades in just before the word, so the picture plays clean until then."""
    start = max(start, word_t - 0.7)
    ovl(start, end, "QuoteCard",
        {"style": "punch", "kicker": "", "pages": [text], "emphasis": "", "attribution": attribution, "context": "",
         "sourceNote": "", "holdSeconds": 0, "pageStarts": [round(max(0.0, word_t - start), 2)],
         "background": "none", "quoted": quoted, "scrim": 0.3}, note=note)


def clock(start, end, time, label, end_text=None, altitude=None, turnaround=False):
    """Summit-day story clock (top-left): a fixed, sourced time; hidden by not placing it over cards with clocks."""
    hud(start, end, "Brand-StoryClockHUD",
        {"date": "10 MAY 1996", "fromTime": time, "toTime": time, "tickStart": 0, "tickEnd": 0.1, "label": label,
         "endText": end_text, "altitude": altitude, "turnaroundTime": "13:00" if turnaround else None,
         "turnaroundLabel": "1 pm" if turnaround else None})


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
# Played at 1.2x (offset chosen so the line still drops on "turnaround time"): the +70 counter lands
# ~1.6 s before the dead stop instead of ~0.5 s, so the end state can be read. AI clip 4 before it
# stays whole (creator's regenerated take) and the black dead stop after it stays.
comp(t_one - 0.35, "Ep01-Timeline-ColdOpen", "3", "Timeline cold-open: line drops on 'turnaround time', +70 lands before the dead stop",
     offset=0.2, rate=1.2)
t_stop = 17.62  # K01 tick dead stop / I01 impact (sound/mix/markers_final.csv)
black(t_stop, "—", "Beat of black on the dead stop: 'It's now...'")
comp(A("It's now two-ten", "2", off=-0.05), "Ep01-ClockCard-ColdOpen", "2",
     "Clock card lands on 2:10 as he says it (punchline left to the kinetic type)", offset=1.05,
     props={"punchline": "", "hedge": ""})  # the timeline just before already shows "(some recalled 2 pm)"
black(A("Seventy minutes past the deadline", off=-0.1), "—", "Kinetic: SEVENTY MINUTES PAST THE DEADLINE")
kinetic(A("Seventy minutes past the deadline", off=-0.1), A("And somewhere below him", off=-0.05), [
    {"text": "70 MINUTES", "at": A("Seventy minutes past the deadline", "70"), "size": 190, "y": 340, "color": "red"},
    {"text": "PAST THE DEADLINE", "at": A("Seventy minutes past the deadline", "past"), "size": 54, "y": 590, "font": "data",
     "weight": 600, "spacing": 20, "enter": "rise"},
])
# (AI row 1 is kept to two uses, the cold open and the close: the Hillary Step still now
# holds through "Hall has a choice: turn him around, or wait")
photo(A("And somewhere below him", off=-0.05), "hillary", "39",
      "'somewhere below him is a client... Hall has a choice': the ridge below the summit, one long move",
      kb(1.08, 1.22, 3, 2, 6, -1))
hud(A("And somewhere below him", off=0.2), A("He has spent years", off=-0.35), "Ep01-HUD-ColdOpen", {"altitude": ALT_SUMMIT})
foot(A("He has spent years", off=-0.35), "backpack_approach", "—", "'one of Everest's most careful guides': a loaded climber from behind")
flow(A("Within the next thirty-six hours", off=-0.1), "43", "Flash-forward: the storm, under 'four people on his team will be dead'",
     blizzard=0.35)

# ---- THE PROMISE (narration v4): what this video is, before the title ----
photo(A("A storm is coming", off=-0.4), "northface", "5a",
      "'A storm is coming... eight people will be dead on this mountain': the mountain, dark, snow blowing across",
      kb(1.32, 1.18, 4, -6, 2, -3), grade="night", blizzard=0.45)

# ---- TITLE: lands on the promise ----
t_title = A("This is the story of the one decision", off=-0.25)
comp(t_title, "Ep01-Title", "5", "Title card on 'This is the story of the one decision...'; holds into the first setup line",
     props={"presents": "Presents", "note": "Audio also in Hindi (हिंदी)"})  # only once the Hindi dub is uploaded (playbook §5)
CHAPTERS.append((0.0, "Cold open: 2:10 PM"))

# ---- 2. SETUP ----
# One stat overlay (39 summits, then $65,000) runs over the drone glide and a wide Base Camp still.
foot(A("In the spring of 1996", off=1.1), "trial_establish", "7a",
     "Row 7a: the drone glide toward the peaks; '39' lands on the word")
photo(A("His company, Adventure Consultants", off=-0.1), "basecamp", "8/9",
      "'$65,000 a head': Base Camp wide, slow drift (stat overlay continues)", kb(1.0, 1.08, 0, 0, 2, 1))
ovl(A("In the spring of 1996", "39", off=-0.4), A("What clients were really paying for", "one rule", off=0.05), "StatOverlay",
    {"kicker": "Rob Hall · Adventure Consultants", "joiner": "",
     "items": [{"at": 0.4, "value": 39, "label": "climbers put on the summit, 1990–95", "color": "amber"},
               {"at": A("His company, Adventure Consultants", "$65") - A("In the spring of 1996", "39", off=-0.4),
                "value": 65000, "prefix": "$", "label": "per client", "color": "amber"}]},
    note="Rows 8+9 merged: 39 summits and $65,000 as one overlay (S1)")
t_ch1 = A("What clients were really paying for", "one rule", off=0.05)
chapter(t_ch1, "Ep01-Chapter-1-TheRule", "The Rule", note="Chapter 1 lands on 'one rule'; 'Pick a turnaround time' plays over it")
foot(A("Pick a turnaround time. Stick", edge="e", off=0.1), "map_hands", "9a", "'Hall told his team it would probably be one in the afternoon'",
     rate=0.95)
photo(A("Hall told his team it would probably", "no matter", off=-0.1), "lhotse_face_climbers", "10",
      "'no matter how close they were to the top': climbers on fixed ropes (Lhotse Face, today); Hall's rule lands over it", kb(1.04, 1.14, 0, 0, 2, 2))
punch(A("With enough determination", off=-0.25), A("One of his clients knew", off=-0.15), "GET BACK DOWN ALIVE",
      A("With enough determination", "get back down"), "Rob Hall, as Jon Krakauer reported it", note="Row 10: Hall's rule, punchline only (S1)")
# trial_trail (row 13) is the same drone source as trial_establish: used once, at 5:56 (>3 min away)
photo(A("One of his clients knew", off=-0.1), "everest_kp_gille", "13", "Doug Hansen introduced: the summit he had missed (Everest from Kala Patthar)", kb(1.0, 1.08, 0, 0, 0, 2))
name(A("One of his clients knew", "Doug Hansen", off=-0.05), A("A year earlier, on Hall's 1995", off=-0.4),
     "Doug Hansen", "Client, Hall's team")
comp(A("A year earlier, on Hall's 1995", off=-0.15), "Ep01-RouteMap-Hansen1995", "11", "330 ft short, 1995")
flow(A("Hall had felt sorry for him", off=-0.15), "HANSEN_95", "1995: deep snow, late light, a climber turning back (in place of boudhanath_stupa)")
photo(A("I want to get this thing done", off=-0.25), "everest_kp_argenberg", "12", "Hansen's words over Everest, wide and cold",
      kb(1.04, 1.12, 0, -2, 0, 0))
punch(A("I want to get this thing done", off=-0.25), A("A few minutes' walk down the glacier", off=-0.2), "GET THIS THING DONE",
      A("I want to get this thing done", "get this thing"), "Doug Hansen, to Jon Krakauer, 1996", note="Row 12: punchline only (S1)")
photo(A("A few minutes' walk down the glacier", off=-0.15), "basecamp_glacier", "—", "'a second team, Mountain Madness': tents on the glacier below the Icefall (today)",
      kb(1.06, 1.16, 0, 2, -2, 3))
name(A("A few minutes' walk down the glacier", "Scott Fischer", off=-0.7), A("Its lead Sherpa, the sirdar", off=-0.25),
     "Scott Fischer", "Leader, Mountain Madness")
comp(A("Its lead Sherpa, the sirdar", off=-0.2), "Ep01-Profile-Lopsang", "15", "Lopsang: sirdar, no bottled oxygen, 23")
comp(A("By his own account he was twenty-three", "And for this", off=-0.2), "Ep01-Stat-PayGap", "14", "$65,000 vs about $2,000")
photo(A("Remember his name", "He'll tell", off=0.8), "icefall", "—", "'Remember his name': the Icefall, his route", kb(1.04, 1.15, 0, 3, 2, -1))
name(A("Remember his name", "He'll tell", off=1.0), A("Remember his name", edge="e", off=-0.3), "Lopsang Jangbu Sherpa", "Sirdar, Mountain Madness")
foot(A("Over the next thirty-six hours, Hall would break", off=-0.15), "amadablam_clouds", "16",
     "Re-hook: the weather building", rate=0.9)

# ---- 3. THE CLIMB ----
t_ch2 = A("And near the top, one man", edge="e", off=-0.45)
chapter(t_ch2, "Ep01-Chapter-2-TheClimb", "The Climb", note="Chapter 2; 'At seven in the evening...' starts under it")
photo(A("At seven in the evening", "the wind on the South", off=-0.4), "camp4", "17", "'the wind on the South Col suddenly dropped': dusk at Camp IV",
      kb(1.03, 1.1, 0, 0, -2, 1), grade="dusk")
foot(A("At eleven-thirty-five, Hall's team", off=-0.05), "headlamp_night", "18", "Departure: headlamps and gear at night (real footage)")
hud(A("At eleven-thirty-five, Hall's team", off=0.1), A("Fischer's team followed at midnight", off=-0.45), "Ep01-HUD-Departure",
    {"tickStart": 1.2, "tickEnd": 6.0, "altitude": ALT_COL})
t_33 = A("Fischer's team followed at midnight", off=-0.6)
flow(t_33, "18", "'thirty-three climbers set out': the line of headlamps (in place of the 33 card)")
ovl(A("Fischer's team followed at midnight", "thirty", off=-1.3), A("Not all of them would come back down", off=-0.25), "StatOverlay",
    {"kicker": "South Col, night of 9–10 May", "items": [{"at": 0.3, "value": 33, "label": "climbers set out for the summit", "color": "ice"}]},
    note="Row 20: the 33 counter over AI row 18 (S1)")
black(A("Not all of them would come back down", off=-0.25), "—", "Hook line on black")
keyline("Not all of them would come back down", end=A("The plan depended on ropes", off=-0.1))
comp(A("The plan depended on ropes", off=-0.05), "Ep01-RouteMap-Ascent", "19", "'fix lines on the steep sections': the route draws",
     props={"drawStart": 0.4, "drawEnd": 6.0})
# The route holds ~3.5 s after it finishes drawing; the AI queue takes 'so the climbers behind wouldn't have to wait'.
t_rope = A("The plan depended on ropes", "so the climbers", off=-0.2)
flow(t_rope, "ROPES_QUEUE", "Row 21: the queue below the Hillary Step under 'were meant to go ahead and fix lines... It didn't happen'")
comp(A("We're going to fix line tomorrow", off=-0.3), "Ep01-TwoAccounts-Ropes", "22", "Ang Dorje vs Lopsang: clean split screen, verbatim words",
     props={"variant": "split", "kicker": "", "footer": "",
            # S7 (FRONTLINE, Ang Dorje): "But next morning, he didn't come early."
            "left": {"who": "ANG DORJE", "where": "", "text": "He didn't come early.", "verbatim": True},
            # S5 / S40 (Lopsang's letters, Aug 1996): "Rob Hall's group left 45 minutes ahead of us."
            "right": {"who": "LOPSANG JANGBU", "where": "", "text": "Rob Hall's group left 45 minutes ahead of us.", "verbatim": True}})
foot(A("And he was busy", off=-0.3), "trekkers_queue", "24", "Short-roping / the slope", trim=0.0, rate=0.9)
comp(A("Whatever the reason, the ropes weren't ready", off=-0.05), "Ep01-Stat-NearlyAnHour", "25",
     "Nearly an hour")
foot(A("And on the mountain, an hour is everything", off=-0.1), "iceaxe_silhouette", "—", "'an hour is everything': an axe biting into ice")
foot(A("By half past eleven, three of Hall's clients", off=-0.3), "crampons_fixedrope", "—", "'worried about the pace': crampons on the fixed rope")
t_1130 = A("By half past eleven, three of Hall's clients", "Stuart Hutchison", off=-0.5)
photo(t_1130, "highcamp", "26", "11:30: the summit still far above the camp; Hutchison's words land over it",
      kb(1.07, 1.2, 0, 3, 0, 6))
name(A("By half past eleven, three of Hall's clients", "Stuart Hutchison", off=-0.1), A("Hutchison said later", off=-0.35),
     "Stuart Hutchison", "Client, Hall's team")
punch(A("Hutchison said later", off=-0.2), A("Taske did the arithmetic", off=-0.2), "1 P.M. TURN-AROUND TIME",
      A("Hutchison said later", "one"), "Stuart Hutchison, Hall's client", note="Row 26: punchline only (S1)")
# Summit-day story clock (top-left) from 11:30 am: times only from sourced events (S1, S7, S11).
clock(t_1130, A("Taske did the arithmetic", off=-0.2), "11:30", "Summit day", end_text="~11:30 AM")
comp(A("Taske did the arithmetic", off=-0.2), "Ep01-Timeline-TurnedBack", "27", "Three turned back; 'They all made it home' lands on 'The rule worked'",
     rate=0.9)
foot(A("At one-seventeen, the journalist", off=-0.3), "summit_ridge", "28a", "Krakauer leaves the summit", trim=0.0, rate=0.9)
clock(A("At one-seventeen, the journalist", off=-0.1), A("The rule said one o'clock", off=-0.3), "13:17", "Summit",
      altitude=ALT_SUMMIT, turnaround=True)
name(A("At one-seventeen, the journalist", "Jon Krakauer", off=-0.1), A("The rule said one o'clock", off=-0.4),
     "Jon Krakauer", "Journalist, Hall's client")
# Chapter 3 is folded into the profile (no separate card): the profile opens the chapter with a dip,
# its kicker reads "Chapter 3 · 2:10 PM", and it runs through "Rob Hall was still on top". The clock
# reaches 2:10 on "two-ten", so Hall's marker sits on the summit under "still on top".
t_ch3 = A("The rule said one o'clock", off=-0.3)
_p1 = copy.deepcopy(PROFILE["summitDayPhase1"])
_p1.update({"kicker": "Chapter 3 · 2:10 PM", "holdFrom": round(A("Either way, at two-ten", "2") - t_ch3, 2)})
comp(t_ch3, "Ep01-Profile-SummitDay", "29",
     "Chapter 3 + mountain profile, phase 1: 1 pm lands on 'one o'clock', the hedge on 'heard two', Hall on top at 'two-ten' (carries its own clock)",
     props=_p1)
DIPS.append({"at": round(t_ch3, 3), "out": 0.4, "hold": 0.1, "in": 0.45, "reason": "into Chapter 3 (folded into the profile)"})
CHAPTERS.append((t_ch3, "2:10 PM"))
t_jis = A("At two-thirty, Hall radioed", off=-0.45)
photo(t_jis, "everest", "30", "'just in sight' over the summit; 'Hall had a rule' holds on it (AI row 1 kept to two uses)",
      kb(1.12, 1.24, 2, 4, 3, 7), grade="dusk")
hud(t_jis, A("Hall had a rule. One o'clock", off=-0.15), "Ep01-Radio-JustInSight", {"background": "none"})
hud(A("Hall had a rule. One o'clock", off=0.15), A("And Hall knew it", off=-0.1), "Ep01-HUD-SummitWait",
    {"fromTime": "14:30", "tickStart": 1.0, "tickEnd": 12.0, "altitude": ALT_SUMMIT})
photo(A("But Hansen had been here before", "A year earlier", off=-0.2), "southsummit", "—",
      "'three hundred and thirty feet below this summit'", kb(1.2, 1.32, 2, -3, 4, -5))
comp(A("And Hall knew it", off=-0.1), "Ep01-Timeline-ColdOpen", "31", "+70 and counting under the accelerating tick",
     offset=3.0, rate=1.0)
black(A("So he waited", off=-0.08), "—", "Dead stop: 'So he waited.'")
keyline("So he waited", end=A("After three o'clock, Doug Hansen", off=-0.05), size=96)
comp(A("After three o'clock, Doug Hansen", off=-0.05), "Ep01-Profile-SummitDay", "31",
     "Mountain profile, phase 2: Hansen tops out after 3 pm; 'Hall waited more than an hour' (carries its own clock)",
     props=copy.deepcopy(PROFILE["summitDayPhase2"]))
# (the ISS still runs from "But while Hall waited": no second Ama Dablam)
foot(A("But while Hall waited, something else", off=-0.15), "storm_clouds_dark", "—", "'something else was changing': dark cloud building")
photo(A("The air pressure over Everest", off=-0.2), "iss", "62", "'over Everest': from orbit", kb(1.02, 1.12, 0, 0, 1, 1))

# ---- MID-ROLL 1 ----
t_mr1 = float([r for r in ROWS if r["kind"] == "midroll"][0]["start_s"])
clock(A("But while Hall waited, something else", off=0.1), t_mr1 - 0.5, "15:00", "Summit", end_text="AFTER 3 PM",
      altitude=ALT_SUMMIT, turnaround=True)
dip(t_mr1, out=0.5, hold=0.8, inn=0.0, reason="MID-ROLL 1 (riser hard-ends on the break)")
black(t_mr1, "32", "MID-ROLL 1: black")

# ---- LENS 1 (out of story time: no story clock) ----
t_lens1 = t_mr1 + 0.8
chapter(t_lens1, "Ep01-Lens-PlanContinuation", "Plan continuation", row="33", note="Lens 1 card fades up after the break")
SHOTS[-1]["minSeconds"] = 6.0
foot(A("The answer isn't only about mountains", off=-0.2), "trial_trail", "13",
     "'isn't only about mountains': the drone over the moraine (other section of the trial source, 5 min after trial_establish)")
t_def = A("Safety researchers have a name for it", off=-0.15)
comp(t_def, "Ep01-Statement-Lopsang", "33",
     "Definition card: plan continuation (statement in the lens style)",
     props={"style": "statement", "kicker": "Plan continuation",
            "pages": ["People keep following a plan after the conditions that made it safe have changed."],
            "emphasis": "after the conditions", "sourceNote": "", "holdSeconds": 1},
     page_words=[("Safety researchers have a name for it", "People keep")])
research(t_def, A("Researchers at M-I-T", off=-0.15), "Orasanu & Martin, NASA Ames, 1998")
t_mit = A("Researchers at M-I-T", off=-0.15)
# plane_approach is 30 fps: keep it at >= 0.8x (slower judders); a cloud still takes the rest of the slot.
foot(t_mit, "plane_approach", "35/36", "The take-off, slightly slowed, under the MIT study; the 51% / 15% bars sit over it",
     rate=0.85)
photo(t_mit + (FOOT["plane_approach"] - 0.07) / 0.85, "duskclouds", "36", "Cloud tops, tight crop, under the bars (aviation-neutral sky)",
      kb(1.6, 1.7, 0, -14, 2, -15), grade="night")
ovl(t_mit, A("Close to the goal. Behind the clock", off=-0.2), "BarsOverlay",
    {"kicker": "Storm in the way, near the airport", "title": "Flew into it", "max": 60,
     "bars": [{"at": A("Researchers at M-I-T", "more than 15") - t_mit, "label": "Planes more than 15 minutes late",
               "value": 51, "display": "51%", "color": "red"},
              {"at": A("Planes on schedule") - t_mit, "label": "Planes on schedule", "value": 15, "display": "15%",
               "color": "cold"}]},
    note="Row 36: R2 bars over the plane footage")
research(t_mit, A("Close to the goal. Behind the clock", off=-0.2), "MIT Lincoln Lab study, 1999")
black(A("Close to the goal. Behind the clock", off=-0.2), "—", "Typographic beat: the lens in one line")
keyline("Close to the goal. Behind the clock", end=A("Everest has its own version", off=-0.2), text="Close to the goal. Behind the clock.", size=84)
photo(A("Everest has its own version", off=-0.2), "iss_northcol", "—", "'Everest has its own version of this data'",
      kb(1.04, 1.14, 2, 2, -2, -1))
t_firth = A("Everest has its own version", "A study", off=-0.2)
photo(t_firth, "sunset3", "37", "Row 37: Everest, Lhotse and Makalu, cold and wide; one comparison lands on the words",
      kb(1.04, 1.14, -2, 0, 2, 2))
t_dial = A("Everest has its own version", "one to two", off=-0.6)
t_dial_end = A("None of this makes Hall careless", "The plan", off=-0.5)  # held ~1.5 s into the line
ovl(t_dial, t_dial_end, "StatOverlay",
    {"kicker": "Everest deaths 1921–2006 · median summit time", "joiner": "vs",
     "items": [{"at": 0.6, "display": "1–2 PM", "label": "climbers who died after summiting", "color": "red"},
               {"at": A("Those who survived") - t_dial, "display": "9–10 AM", "label": "climbers who survived", "color": "cold"}]},
    note="Row 37: one bold comparison over the still (R1)")
research(t_dial, t_dial_end, "Firth et al., BMJ 2008")
# (row 4 watch clip runs from "None of this makes Hall careless")
flow(t_dial_end, "4", "'The plan was right when it was made. Each extra minute felt small'")
flow(A("Each extra minute felt small", "And every one", off=-0.2), "38", "'judged by a brain short of oxygen'")
# Subscribe tag (creator-approved, once per episode): top-right, silent, ~4 s at the end of Lens 1,
# ending before the dip into Chapter 4. On screen then: AI row 38 only ("Reconstruction" bottom-left);
# no research label, story clock, radio card or punchline.
# Narration v6 adds the spoken mid-video ask here ("Every episode, we stop at one decision like this. Subscribe...
# Now, back to the mountain."). The wide aerial carries the line and turns us back toward the storm; the tag
# rides the spoken words.
photo(A("Every episode, we stop at one decision", off=-0.25), "everest_aerial", "—",
      "Mid-video subscribe line, then 'Now, back to the mountain': the range from the air, slow push toward the summit",
      kb(1.04, 1.2, 0, 0, 3, -4), grade="cold")
ovl(A("Every episode, we stop at one decision", off=0.3), A("Every episode, we stop at one decision", edge="e", off=0.6), "SubscribeTag", {"line": "One real decision. Every episode.", "cta": "Subscribe"},
    note="subscribe tag (end of Lens 1)")

# ---- 4. THE TURN ----
t_ch4 = A("By four o'clock, snow was falling", off=-0.6)
chapter(t_ch4, "Ep01-Chapter-4-TheStorm", "The Storm", note="Chapter 4; 'By four o'clock, snow was falling' under it")
foot(A("A weather study would later", off=0.75), "blizzard_whiteout", "38a", "Snow falling; 'should have provided a warning'",
     rate=1.0)
clock(A("A weather study would later", off=0.9), A("At around four-fifteen, Hall came", off=-0.2), "16:00", "Snow falling")
t_412 = A("At around four-fifteen, Hall came", off=-0.2)
photo(t_412, "hillary", "39/40", "Above the Hillary Step; Hall's oxygen call lands over it", kb(1.12, 1.28, -3, 3, -7, 5))
t_oxcall = A("At around four-fifteen, Hall came", "Hillary", off=-0.2)
hud(A("At around four-fifteen, Hall came", off=0.1), t_oxcall, "Ep01-HUD-OxygenCall", {"tickStart": 0.6, "tickEnd": 2.0})
hud(t_oxcall, A("There were full bottles waiting", off=-0.15), "Ep01-Radio-Oxygen",
    {"background": "none", "stampNote": "Accounts differ", "context": "reported, not his exact words"})
t_oxy = A("There were full bottles waiting", off=-0.15)
flow(t_oxy, "OXYGEN_BOTTLES", "Row 41: two orange cylinders in the snow at the cache")
photo(t_oxy + 8.0, "makalu_8500", "41", "The view from about 8,500 m (Makalu, cloud sea) under 'the bottles there were empty... They weren't.'",
      kb(1.05, 1.14, 0, 0, -2, 1), grade="cold")
ovl(t_oxy, A("From his camp on a nearby peak", off=-0.3), "OxygenHUD",
    {"calloutAt": 0.5, "callout": "SOUTH SUMMIT CACHE: 2 FULL CYLINDERS",
     "glitchAt": round(A("There were full bottles waiting", "empty") - t_oxy, 2), "glitchText": "REPORTED AS ‘EMPTY’",
     "attribution": "Andy Harris, by radio — according to Krakauer",
     "revealAt": round(A("They weren't") - t_oxy, 2), "revealText": "They weren't."},
    note="Row 41: HUD callout; Harris's report glitches red; 'They weren't.' on the word (S1)")
clock(t_oxy, A("From his camp on a nearby peak", "Hall stayed", off=-0.3), "16:15", "Hall's call for oxygen",
      end_text="4:15 OR 4:31 PM")
flow(A("From his camp on a nearby peak", off=-0.3), "49A", "Cotter's calls: the radio in the mitten")
name(A("From his camp on a nearby peak", "Guy Cotter", off=-0.1), A("From his camp on a nearby peak", "Hall stayed", off=-0.45),
     "Guy Cotter", "Guide, on Pumori by radio")
black(A("From his camp on a nearby peak", "Hall stayed", off=-0.3), "—", "'Hall stayed.' on black")
keyline("From his camp on a nearby peak", start=A("From his camp on a nearby peak", "Hall stayed", off=-0.3),
        end=A("At five-thirty, Lopsang", off=-0.1), text="Hall stayed.", size=96)
photo(A("At five-thirty, Lopsang", off=-0.1), "everest_dusk_glow", "—", "5:30 pm: the last light on Everest", kb(1.1, 1.2, -2, 4, -3, 5), grade="dusk")
hud(A("At five-thirty, Lopsang", off=0.15), A("Lopsang was the last survivor", off=-0.3), "Brand-StoryClockHUD",
    {"date": "10 MAY 1996", "fromTime": "17:30", "toTime": "17:30", "tickStart": 0, "tickEnd": 0, "label": "South Summit",
     "turnaroundTime": None, "turnaroundLabel": None})
foot(A("Lopsang was the last survivor", off=-0.3), "clouds_peak_storm", "—", "'Andy Harris was never found': cloud boiling over a peak")
comp(A("Then the storm arrived in full", off=-0.1), "Ep01-Stat-Wind", "44", "~70 mph", blizzard=0.5, props={"detail": ""})
flow(A("Below, a group of climbers led by", "led by", off=-0.2), "43", "Lost in the whiteout", blizzard=0.35)
t_col = A("Eleven people huddled together", off=-0.4)
comp(t_col, "Ep01-Map-SouthColNight", "45", "South Col schematic; sky clears on the word", blizzard=0.4,
     props={"stormFrom": 0.8, "clearAt": round(A("Eleven people huddled together", "When the sky") - t_col, 2)})
flow(A("Fischer's other guide, Anatoli Boukreev", "who had come", off=-0.8), "45A", "The huddle; Boukreev goes out alone", blizzard=0.35)
name(A("Fischer's other guide, Anatoli Boukreev", "who had come", off=-0.6), A("Two of Hall's clients were left", off=-0.4),
     "Anatoli Boukreev", "Guide, Mountain Madness")
foot(A("Two of Hall's clients were left", off=-0.25), "tent_frost_wind", "—", "Left out on the ice: a tent in the wind (soft upscale: short cut)", blizzard=0.35)
# No person in frame under the Weathers lower third: the col and its tents from far above.
photo(A("Two of Hall's clients were left", "Beck Weathers", off=-0.25), "southcol_above", "—", "Beck Weathers and Yasuko Namba named: the South Col from above (today), night grade, blizzard layer",
      kb(1.08, 1.16, 0, -2, -1, -4), grade="night")
SHOTS[-1]["blizzard"] = 0.45
name(A("Two of Hall's clients were left", "Beck Weathers", off=-0.1), A("Higher up, Scott Fischer had collapsed", off=-0.35),
     "Beck Weathers", "Client, Hall's team")
t_18b = A("Higher up, Scott Fischer had collapsed", off=-0.25)
flow(t_18b, "18B", "'Higher up': two distant silhouettes, one supporting the other, at night")
photo(t_18b + 8.0, "southsummit", "46", "'From the South Summit I physically dragged him': the South Summit at night",
      kb(1.07, 1.18, 3, -2, 1, -4), grade="night")
punch(A("In his own words: \"From the South Summit", off=-0.1), A("The Taiwanese team leader Makalu Gau", off=-0.3), "SAVE HIM OR DIE",
      A("In his own words: \"From the South Summit", "save him or die"), "Lopsang Jangbu Sherpa, letter, August 1996",
      note="Row 46: punchline only (S5, S40)")
photo(A("The Taiwanese team leader Makalu Gau", off=-0.2), "lhotse", "47", "Gau, stranded near them: night on the ridge (not AI row 43 again)",
      kb(1.15, 1.26, 2, 4, 0, 6), grade="night")
SHOTS[-1]["blizzard"] = 0.3
name(A("The Taiwanese team leader Makalu Gau", "Makalu Gau", off=-0.1), A("The Taiwanese team leader Makalu Gau", "shouting", off=-0.25),
     "Makalu Gau", "Leader, Taiwanese team")
punch(A("The Taiwanese team leader Makalu Gau", "shouting", off=-0.25), A("At two-forty-six in the morning", off=-0.2),
      "SCOTT, MOVE, MOVE!", A("The Taiwanese team leader Makalu Gau", "Scott move"), "Makalu Gau, PBS FRONTLINE, 2008",
      note="Row 47: punchline only (S7)")
photo(A("At two-forty-six in the morning", off=-0.2), "pumori", "42", "2:46 am: Cotter's camp on Pumori; the broken call lands over it",
      kb(1.05, 1.2, -2, 2, -4, 4), grade="night")
hud(A("At two-forty-six in the morning", off=0.1), A("At two-forty-six in the morning", "It might", off=-0.35), "Ep01-HUD-Night",
    {"toTime": "02:46", "tickStart": 0, "tickEnd": 0, "label": "Heard on Pumori"})
hud(A("At two-forty-six in the morning", "It might", off=-0.35), A("At four-forty-three, Hall called again", off=-0.15),
    "Ep01-Radio-KeepMoving", {"background": "none"})
photo(A("At four-forty-three, Hall called again", off=-0.15), "startrail", "—", "4:43 am: stars over the Khumbu", kb(1.02, 1.1, 0, 0, 0, 2),
      grade="dusk")
hud(A("At four-forty-three, Hall called again", off=0.0), A("It had taken him more than twelve hours", off=-0.3), "Ep01-HUD-Night",
    {"tickStart": 0.2, "tickEnd": 1.6})
comp(A("It had taken him more than twelve hours", off=-0.3), "Ep01-Stat-12Hours", "48", "12+ hours vs half an hour", blizzard=0.3)
photo(A("When base camp asked about Doug", off=-0.3), "iss", "49", "'Doug's not here': Everest from orbit, at night grade",
      kb(1.25, 1.35, 1, 3, 2, 4), grade="night")
hud(A("When base camp asked about Doug", off=-0.3), A("And at first light, down on the Col", off=-0.2), "Ep01-Radio-DougNotHere",
    {"background": "none"})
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
foot(A("Namba's skin was the colour", off=-0.1), "icicles_macro", "—", "'caked in frost': ice, close")
t_cm = A("Namba's skin was the colour", "Weathers", off=-0.3)
flow(t_cm, "COL_MORNING", "A rescuer from behind, kneeling in fog; 'very near death' lands over it")
punch(A("She was very near death", off=-0.3), A("Hutchison turned to the Sherpas", off=-0.2), "VERY NEAR DEATH",
      A("She was very near death", "very near death"), "Stuart Hutchison, as Jon Krakauer reported it",
      note="Hutchison at the col: punchline only (S1)")
photo(t_cm + 8.0, "highcamp", "—", "'as close to death as a person can be' / the Sherpas' advice: tents below the summit",
      kb(1.12, 1.24, -3, -2, -5, -1), grade="night")
t_lay = A("Hutchison turned to the Sherpas", "where they lay", off=-0.15)
photo(A("As Krakauer reported his reasoning", off=-0.2), "cwm_everest_lhotse", "—", "Lhakpa Chhiri's reasoning: Everest and Lhotse above the Western Cwm in daylight (breaks the dark run)",
      kb(1.04, 1.12, 0, 2, 1, 3), grade="cold")
punch(t_lay, A("Hutchison decided he was right", off=0.4), "WHERE THEY LAY", t_lay + 0.15,
      "Lhakpa Chhiri's advice, as Krakauer reported it", quoted=False,
      note="Lhakpa Chhiri: a paraphrase, no quotation marks (S1)")
photo(A("But understanding that someone is dying", off=-0.2), "iss_northcol", "—", "'Deciding that nothing more can be done'",
      kb(1.15, 1.26, -3, 2, -5, 1), grade="night")
foot(A("Most of the climbers on the Coll were going", "No one had", off=-0.6), "trekkers_setout", "24", "'No one had strength to spare' (other section of the trekkers source, 7 min after the queue)", rate=0.8)
black(A("They let Weathers and Namba be", off=-0.15), "—", "'They let Weathers and Namba be.' on black")
keyline("They let Weathers and Namba be", end=A("Jon Krakauer would later call it", off=-0.1), size=84)
photo(A("Jon Krakauer would later call it", off=-0.15), "lhotse_sunset", "—",
      "'a classic act of triage' ... 'any less devastating': Lhotse at dusk, one long move", kb(1.14, 1.0, -1, 2, 0, 0), grade="dusk")
punch(A("Jon Krakauer would later call it", off=-0.15), A("Nobody doubted the decision", off=-0.2), "A CLASSIC ACT OF TRIAGE",
      A("Jon Krakauer would later call it", "a classic"), "Jon Krakauer, Outside, 1996", note="Triage: punchline only (S1)")

# ---- LENS 2 ----
t_lens2 = A("Mountain-rescue doctors have a scale", off=-0.5)
chapter(t_lens2, "Ep01-Lens-Hypothermia", "When cold looks like death", row="53", note="Lens 2 card (short)")
t_hyp = A("Mountain-rescue doctors have a scale", "At one stage", off=-0.3)
flow(t_hyp, "COL_MORNING", "Rows 53-54: the rescuer in fog under the stages overlay")
photo(t_hyp + 8.0, "pumori", "54", "Dark still under the slowing heart trace", kb(1.3, 1.4, 4, -3, 5, -4), grade="night")
ovl(t_hyp, A("That's why rescue medicine has a rule", off=-0.25), "HypoOverlay",
    {"kicker": "Swiss staging of hypothermia",
     "stages": [{"at": 0.3, "numeral": "III", "text": "Unconscious; vital signs present"},
                {"at": A("At the next, the medical term") - t_hyp, "numeral": "IV", "text": "Apparent death; vital signs absent"}],
     "stagesOut": A("As body temperature falls toward") - t_hyp - 0.2,
     "ecgAt": A("As body temperature falls toward") - t_hyp, "ecgFigure": "~50%", "ecgText": "lower pulse rate at 28 °C"},
    note="Rows 53+54 merged: stages III/IV, then the slowing trace (R7)")
research(t_hyp, A("That's why rescue medicine has a rule", off=-0.25), "Paal et al., 2016")
# Row 55 (183 cases) removed with its narration (v3 cut).
photo(A("That's why rescue medicine has a rule", off=-0.25), "startrail", "55/56", "'warm and dead' over the stars",
      kb(1.2, 1.3, -3, 2, -4, 3), grade="night")
punch(A("That's why rescue medicine has a rule", off=-0.2), A("There were doctors on the Coll", off=-0.2), "UNTIL WARM AND DEAD",
      A("That's why rescue medicine has a rule", "until"), "A rule of rescue medicine · Paal et al., 2016",
      note="Row 56: punchline only (R7)")
flow(A("There were doctors on the Coll", off=-0.2), "52", "'no hospital, no way to warm anyone, and no time'")
flow(A("Late that afternoon, Beck Weathers stood up", off=-0.1), "WEATHERS_STANDS",
     "Row 57: a lone distant silhouette rises and stumbles toward the tents (in place of the statement card)")
keyline("Late that afternoon, Beck Weathers stood up", position="lower", size=76,
        end=A("He walked into camp on his own", edge="e", off=0.2))
# summit_alpenglow is recognisably K2: never under a line about Everest or "the summit", so not used
photo(A("And high above him, Rob Hall was still alive", off=-0.2), "everest_pyramid", "—", "High above him: the summit pyramid, night grade",
      kb(1.1, 1.2, 0, 6, 0, 8), grade="night")
keyline("And high above him, Rob Hall was still alive", position="lower", size=76,
        end=A("And high above him, Rob Hall was still alive", edge="e", off=1.6))

# ---- 6. AFTERMATH ----
t_ch6 = A("On the morning of the eleventh", off=-0.3)
chapter(t_ch6, "Ep01-Chapter-6-Aftermath", "Aftermath", note="Chapter 6")
comp(A("On the morning of the eleventh", "with oxygen", off=-1.1), "Ep01-RouteMap-Rescue", "58", "Stopped 100-200 m short")
photo(A("Hall, on the radio, was still trying", off=0.3), "climber_dusk", "58", "A distant anonymous climber at dusk above the cloud sea (night grade) under the thermos call",
      kb(1.04, 1.12, 2, 0, 3, -1), grade="night")
hud(A("Hall, on the radio, was still trying", off=0.3), A("At six-twenty that evening", off=-0.2), "Ep01-Radio-Thermos",
    {"background": "none"})
photo(A("At six-twenty that evening", off=-0.2), "alpenglow", "59", "6:20 pm: Everest at dusk; the Jan Arnold call over it",
      kb(1.22, 1.34, 9, 7, 11, 8), grade="dusk")
hud(A("At six-twenty that evening", off=0.15), A("Hi, my sweetheart", off=-0.5), "Ep01-HUD-LastCall")
hud(A("Hi, my sweetheart", off=-0.5), A("Nobody heard from Rob Hall again", off=-0.15), "Ep01-Radio-JanArnold",
    {"background": "none", "scrim": 0.5})
flow(A("Nobody heard from Rob Hall again", off=-0.15), "59A", "Empty summit ridge at dusk")
keyline("Nobody heard from Rob Hall again", end=A("On the north side of the mountain", off=0.6), size=84)
photo(A("On the north side of the mountain", "three climbers", off=-0.3), "northface", "60", "North side, Tibet",
      kb(1.03, 1.12, 0, 1, -1, -1))
# The eight names build up into one list, each on its spoken word, and the full list holds (>= 3 s)
# before the cut. The three Indian climbers are not named in this line: Tsewang Smanla and Tsewang
# Paljor land on "the three Indian climbers"; Dorje Morup's row waits for "Dorje Morup is still on the mountain".
t_names = A("In two days, eight people died", off=-0.4)
_nl = "In two days, eight people died"
_name_t = [A(_nl, "Rob Hall"), A(_nl, "Andy Harris"), A(_nl, "Doug"), A(_nl, "Yasuko Namba"), A(_nl, "Scott Fischer"),
           A(_nl, "three"), A("Dorje Morup is still"), A(_nl, "climbers")]
comp(t_names, "Ep01-Names-EightDied", "61",
     "Eight names build into a list, white on black, each on its word; Dorje Morup's lands on 'Dorje Morup is still on the mountain'; the eight hold together",
     props={"layout": "list", "header": "Everest, May 1996", "closing": "",
            "nameAt": [round(max(0.0, t - t_names - 0.15), 2) for t in _name_t]})
comp(A("On May the thirteenth, a pilot", off=-0.15), "Ep01-Map-HelicopterRoute", "63", "The helicopter route")
foot(A("Civilian operators had turned the job down", "He said later", off=-0.3), "heli_airborne", "64", "Helicopter today, slowed about 1.5x", rate=0.7)
name(A("Civilian operators had turned the job down", "He said later", off=0.0), A("There was no place for us to land", off=-0.4),
     "Lt. Col. Madan K.C.", "Pilot, Royal Nepalese Army")
photo(A("There was no place for us to land", off=-0.3), "icefall", "63/65", "Above the Khumbu Icefall: his words, then 'Weathers lost his right hand'",
      kb(1.04, 1.18, 2, -2, -1, 1))
punch(A("There was no place for us to land", off=-0.3), A("Weathers lost his right hand", off=-0.2), "NO PLACE FOR US TO LAND",
      A("There was no place for us to land", "no place"), "Lt. Col. Madan K.C., to CNN, 1996", note="Row 63: punchline only (S23)")
# sherpa_trail shows a man on the moraine (not Lopsang): framed on the peaks above him so no one is in
# shot under Lopsang's lower third.
photo(A("And Lopsang Jangbu?", off=-0.15), "sherpa_trail", "15", "Callback: peaks above the trail to Base Camp (the walker cropped out), his name as a lower third (no portrait exists)",
      kb(1.7, 1.76, -30, 30, -32, 31), grade="cold")
name(A("And Lopsang Jangbu?", off=0.1), A("A month later, on September the twenty-first", off=-0.4),
     "Lopsang Jangbu Sherpa", "Sirdar, Mountain Madness")
photo(A("A month later, on September the twenty-first", off=-0.2), "lhotse", "66", "'an avalanche on the Lhotse Face': the face itself", kb(1.04, 1.16, 0, 2, 0, 4))
comp(A("A month later, on September the twenty-first", "killed him", off=-0.3), "Ep01-Statement-Lopsang", "66", "21 September 1996")
# (the Lopsang statement card holds under "He left a two-month-old child")

# ---- 7. CLOSE ----
# Montage under the recap: picture only, slowed, cross-dissolves; the voice-over is unchanged.
XF = 0.6
flow(A("Three of Rob Hall's clients turned around", off=-0.3), "ROPES_QUEUE", "Montage: the queue, slowed ('three of Hall's clients turned around')",
     rate=0.8)
photo(A("They all made it home", off=-0.3), "basecamp", "27", "Montage: Base Camp at dusk, 'They all made it home'",
      kb(1.0, 1.06, 0, 0, -1, 1), grade="dusk")
SHOTS[-1]["xfade"] = XF
flow(A("For a month, Hall had drilled his team", "Getting up", off=-0.4), "HANSEN_95", "Montage: deep snow, a climber turning back, slowed ('the trick is getting back down')",
     rate=0.8)
SHOTS[-1]["xfade"] = XF
photo(A("But at two-ten P.M., with Doug Hansen", off=-0.25), "sunset3", "68", "Montage: Everest in the last light ('a choice no rule could make for him')",
      kb(1.12, 1.2, 6, 5, 7, 4), grade="dusk")
SHOTS[-1]["xfade"] = XF
flow(A("Turn around. Or wait for the client", off=-0.2), "18B", "Montage: two distant silhouettes, slowed ('Or wait for the client')",
     rate=0.8)
SHOTS[-1]["xfade"] = XF
black(A("He waited.", off=-0.1), "—", "'He waited.' on black")
keyline("He waited.", end=A("And neither man made it home", off=-0.05), size=96)
foot(A("And neither man made it home", off=-0.05), "milkyway_camp", "—", "'And neither man made it home': night sky over a peak")
keyline("And neither man made it home", end=A("So forget what you know", off=-0.1), size=84)
flow(A("So forget what you know", off=-0.1), "1", "'Put yourself on that summit'")
hud(A("It's two-ten P.M. The turnaround", off=-0.05), A("You can go down. Or you can wait", edge="e", off=0.3), "Ep01-HUD-ColdOpen",
    {"altitude": ALT_SUMMIT})
photo(A("It's two-ten P.M. The turnaround", "Clouds are building", off=-0.25), "everest_cloud_aerial", "51",
      "'Clouds are building in the valleys below': Everest's summit in cloud from a flight, cropped to the top band (no wing)",
      kb(1.6, 1.68, 0, 30, -2, 31), grade="dusk")
photo(A("And Doug Hansen is still out there", off=-0.2), "summit_ridge", "39", "'just below you... You can go down. Or you can wait.': the summit ridge, tiny climbers (today)",
      kb(1.02, 1.1, 0, 0, 1, 2))
# K09 reprise: the clock stops dead before the question. Read from the CURRENT mix's marker sheet
# (it was a typed-in 948.43 that only matched narration v2-v5; v6 moved it).
MARKERS = EP / "sound/mix/markers_v10.csv"
t_q = next(float(r.split(",")[2]) for r in MARKERS.read_text().splitlines() if ",K09 " in r)
t_wwyd = min(t_q, A("What would you have done?", off=-0.4))
comp(t_wwyd, "Ep01-Statement-WhatWouldYouDo", "69", "The question, in silence; the comment prompt fades up ~1.5 s after it",
     props={"secondary": "Turn around or wait? Tell us in the comments.",
            # fades up as the spoken question ends (~1.8 s after the question lands on screen), ~2.8 s before the cut
            "secondaryAt": round(A("What would you have done?", edge="e") - t_wwyd, 2)})
CHAPTERS.append((min(t_q, A("What would you have done?", off=-0.4)), "What would you have done?"))
# ---- Closing CTA (narration v5, creator-approved): next episode + subscribe, BEFORE the memorial so it reaches
# the viewers who leave once the story ends. Narration v7 (5 Nov): the next episode is Manaslu, 2022 (was Lukla).
# Manaslu over the line; the subscribe tag lands on "Subscribe".
photo(A("Next on Decision Altitude", off=-0.3), "manaslu", "—", "'Next on Decision Altitude: Manaslu, 2022, the ski down from the top': Manaslu's summit, slow push",
      kb(1.05, 1.17, 0, 1, 0, 3), grade="cold")
# v7: the line ends 0.68 s later than v5's, so the tag now ends 0.85 s after it (971.56), still before the cut to the flags
ovl(A("Next on Decision Altitude", "Subscribe", off=-0.2), A("Next on Decision Altitude", edge="e", off=0.85), "SubscribeTag",
    {"line": "Next episode: Manaslu 2022", "cta": "Subscribe"}, note="closing subscribe tag (over the Manaslu still)")
foot(A("There's one last thing worth remembering", off=-0.2), "flags_slowmo", "67", "Prayer flags (2x slow motion in the grade)", trim=0.0, rate=1.0)
photo(A("For him, it was a matter of respect", off=-0.25), "basecamp_pan", "—", "'guides who made the headlines... climbers whose stories became famous': the camp, slow drift",
      kb(1.12, 1.16, 5, 0, 6, 0))  # framed left of the yak driver at the right edge
foot(A("The people who made the climb possible", off=-0.3), "porters_close", "67a", "'The people who made the climb possible'", rate=0.95)
photo(A("So before we leave Everest", off=0.4), "icefall_climbers", "—", "'the climbing Sherpas of both teams': climbers on the Icefall route (today)", kb(1.0, 1.06, 0, 0, 1, -1))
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
_add(t_end, "—", "End screen with the Manaslu teaser in the 'Next episode' frame", kind="endscreen",
     props=copy.deepcopy(REGISTRY["Brand-EndScreen"]["props"]),
     teaser="episodes/01/footage/manaslu_16x9_teaser.mp4", teaserFrom=1.2, teaserSeconds=FOOT["manaslu_16x9_teaser"])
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
for i, s in enumerate(SHOTS):
    slot = round(s["end"] - s["start"], 3)
    # a cross-dissolve into the next shot keeps this one playing underneath
    play = slot + (SHOTS[i + 1].get("xfade", 0.0) if i + 1 < len(SHOTS) else 0.0)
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
        if play * s["rate"] > avail:  # auto-fit: slow the clip just enough
            s["rate"] = round(avail / play, 3)
            s["note"] += f" (slowed to {s['rate']}x to fill the slot)"
        if s["rate"] < 0.55:
            problems.append(f"{s['id']} {s['clip']}: rate {s['rate']} is too slow for a {slot:.2f} s slot")
    if s["kind"] == "flow" and play * s["rate"] > FLOW_MAX - 0.05:
        s["rate"] = round((FLOW_MAX - 0.05) / play, 3)
        if s["rate"] < 0.8:
            problems.append(f"{s['id']} flow {s['flowRow']}: {slot:.2f} s is long for an 8 s Veo clip")
    s.pop("dip_out_after", None)
    s.pop("minSeconds", None)

# Each AI clip at most twice (house rule), counted over every placement.
from collections import Counter  # noqa: E402
FLOW_USES = Counter(s["flowRow"] for s in SHOTS if s["kind"] == "flow")
for rid, n in FLOW_USES.items():
    if n > FLOW_USES_MAX:
        problems.append(f"AI clip {rid} placed {n} times (max {FLOW_USES_MAX})")
# Graded stock footage: each clip once (creator's rule).
for clip, n in Counter(s["clip"] for s in SHOTS if s["kind"] == "footage").items():
    if n > 1:
        problems.append(f"footage {clip} used {n} times")

# Draw order: cards/scrims first, then the story clock, research labels, names and key lines on top.
TOP = {"StoryClockHUD", "ResearchLabel"}
OVERLAYS.sort(key=lambda o: (1 if o["kind"] in ("name", "keyline") or o.get("component") in TOP else 0, o["start"]))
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
print(f"AI clips: {len(FLOW_USES)} ids, {sum(FLOW_USES.values())} placements")
for rid in FLOW:
    ts_ = ", ".join(mmss(s["start"]) for s in flows if s["flowRow"] == rid)
    print(f"  {rid:16s} x{FLOW_USES.get(rid, 0)}  {ts_}")
print(f"with clip files: {[s['flowRow'] for s in flows if s.get('file')]}")
for p in problems:
    print("  PROBLEM:", p)
