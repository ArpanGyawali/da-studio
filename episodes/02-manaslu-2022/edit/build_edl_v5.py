"""Build the episode 02 (Manaslu 2022) edit decision list, chapters and the readable table. EDIT v5 (8 Nov 2026):
narration v5.5 (16:33): four lens lines cut, the four fixers' names one line, a neutral closing line. New brand
devices: the Lens opens and closes like a notebook (page slides in / away, page sound), and "the Rewind" before the
close. Pasang Rinzee's helicopter larger and brighter. Forked from build_edl_v4.py (kept); v4 notes follow.

    python3 build_edl_v5.py         # -> edl.json, edl_table.md, chapters.txt

EDIT v4 (8 Nov 2026), the
publishable candidate: the creator's 16 Flow/Veo clips placed (best takes), real 2022 media where it beats the AI
(permitted, controlled people-photo set, and permission-requested items under the 8 Nov rule), no placeholder tags
(creator footage still to film plays its real stand-in, captioned), sound re-synced to the clips' actions (the
`hits` field: cues.py reads them). Forked from build_edl_v3.py (kept for history). v3 notes follow.

EDIT v3 (7 Nov 2026):
re-timed to narration v5.4 (16:57), faster setup / true summit / 26 Sep / aftermath, dissolves by default, the
v5.4 fall sequence, the memorial over photos. Forked from build_edl.py while a PRIVATE review cut was being made
there (see README "Edit v3"): this file writes the publishable edl.json; build_edl.py --review still writes
edl_review.json from the v2 timeline.

    python3 build_edl_v4.py         # -> edl.json, edl_table.md, chapters.txt (+ an audit on stdout)

Every cut, overlay, signal drop and dip is anchored to a narration line id in
voice/full/timeline_AP.csv (T) or to a word inside it (W, from words_AP.json, made by word_timings.py).
Nothing is typed in as a programme time (playbook §1). A re-rendered line re-times the whole edit: run this
again. Word times are stored relative to their line, so they survive shifts; a line whose own length changed
falls back to a proportional estimate (reported).

Output edl.json is read by remotion/src/Ep02Edit/Episode02.tsx (composition "Ep02-Episode").
Shots are contiguous: each runs until the next one starts. The note beside each shot says why.
"""
from __future__ import annotations

import copy
import csv
import difflib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent
REPO = EP.parent.parent
TIMELINE = EP / "voice/full/timeline_AP.csv"
WORDS = HERE / "words_AP.json"
# v5.4 lines (k12a, f03b, w08b, the new w12; q02 re-checked): Whisper words for those lines only, kept apart so the
# review cut's words_AP.json (v2 timeline, old w12) is untouched. They override words_AP.json here.
WORDS_V54 = HERE / "words_AP_v54.json"
PROPS = json.loads((EP / "visuals/ep02_props.json").read_text())
FLOW_DIR = EP / "flow"
PUBLIC = REPO / "remotion/public"
FPS = 30
END_SCREEN = 20.0

# ---------------------------------------------------------------------------
# Narration anchors
# ---------------------------------------------------------------------------
TL = {r["id"]: r for r in csv.DictReader(open(TIMELINE))}
WJ = json.loads(WORDS.read_text()) if WORDS.exists() else {}
if WORDS_V54.exists():
    WJ.update(json.loads(WORDS_V54.read_text()))
FALLBACKS: list[str] = []


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


def T(i: str, edge: str = "s", off: float = 0.0) -> float:
    r = TL[i]
    return round(float(r["start"] if edge == "s" else r["end"]) + off, 3)


def W(i: str, phrase: str, edge: str = "s", off: float = 0.0) -> float:
    """Time of a word/phrase inside line i (Whisper words, relative to the line start)."""
    r = TL[i]
    a, b = float(r["start"]), float(r["end"])
    wj = WJ.get(i)
    alts = phrase.split("|")
    phrase = alts[0]
    for alt in alts:
        t = _match(wj, alt, a, b, edge)
        if t is not None:
            return round(t + off, 3)
    return _fallback(i, r, phrase, a, b, edge, off)


def _match(wj, phrase, a, b, edge):
    target = [_norm(t) for t in phrase.split() if _norm(t)]
    if wj and wj["words"]:
        k = (b - a) / max(0.01, wj["end"] - wj["start"])  # 1.0 unless this line was re-rendered
        ws = wj["words"]
        toks = [_norm(w["w"]) for w in ws]
        best, bi = 0.0, -1
        for j in range(len(toks) - len(target) + 1):
            sc = sum(difflib.SequenceMatcher(None, toks[j + q], t).ratio() for q, t in enumerate(target)) / len(target)
            if sc > best + 1e-9:
                best, bi = sc, j
        if best >= 0.7:
            w0, w1 = ws[bi], ws[bi + len(target) - 1]
            t = a + (w0["s"] if edge == "s" else w1["e"]) * k
            return min(max(t, a - 0.05), b + 0.05)
    return None


def _fallback(i, r, phrase, a, b, edge, off):
    txt = r["text"]
    j = txt.lower().find(phrase.lower())
    if j < 0:
        raise SystemExit(f"anchor {i}/{phrase!r}: not found")
    FALLBACKS.append(f"{i}/{phrase}")
    if edge == "e":
        j += len(phrase)
    return round(a + (b - a) * j / max(1, len(txt)) + off, 3)


NARRATION_END = max(float(r["end"]) for r in TL.values())

# ---------------------------------------------------------------------------
# Assets
# ---------------------------------------------------------------------------
# Stills (Commons; credits in visuals/credits.md and the pinned comment, never on screen).
# Resized copies (<= 2880 px) live in punim0406/da_media/ep02/stills_2880 (public/episodes/02/stills).
PHOTO = {
    "basecamp": ("episodes/02/stills/basecamp.jpg", "Mt Manaslu from Manaslu basecamp · Udhabkc, CC BY-SA 4.0"),
    "camp2": ("episodes/02/stills/camp2.jpg", "Camp 2.jpg · Yuwantikatensi, CC BY-SA 4.0"),
    "samagaon": ("episodes/02/stills/samagaon.jpg", "Mount Manaslu close-up from Samagaun · Sunuwargr, CC BY-SA 4.0"),
    "iss010": ("episodes/02/stills/iss010.jpg", "ISS010-E-10635 · NASA JSC, public domain"),
    "climber2021": ("episodes/02/stills/climber2021.jpg", "Climber Summit Manaslu 8163m · Martin (camptocamp), CC BY-SA 3.0"),
    "hellmuth": ("episodes/02/stills/hellmuth.jpg", "Herbert Hellmuth Summit on mt. Manaslu · 8848hehe, CC BY-SA 4.0"),
    "summit2025": ("episodes/02/stills/summit2025.jpg", "Summit of Mt. Mansalu · AngeliSherpa, CC BY-SA 4.0"),
    "camp3": ("episodes/02/stills/camp3.jpg", "Camp 3 of Mt. Manslu · AngeliSherpa, CC BY-SA 4.0"),
    "iss064": ("episodes/02/stills/iss064.jpg", "ISS064-E-12602 · NASA JSC, public domain"),
    "iss008": ("episodes/02/stills/iss008.jpg", "ISS008-E-6343 · NASA JSC, public domain"),
    "range": ("episodes/02/stills/range.jpg", "Manaslu range · Samdesherpa, CC BY-SA 4.0"),
    "samdo": ("episodes/02/stills/samdo.jpg", "Manaslu Circuit, Samagaon to Samdo · Oliver Newbery (Unsplash), CC0"),
    # Episode 01's Commons stills (credits in episodes/01-everest-1996/sources.md; add to ep02's pinned comment).
    "lhotse_sunset": ("episodes/01/photos/lhotse-sunset-acenotorious.jpg", "Lhotse South Face at sunset · AceNotorious, CC BY-SA 3.0"),
    "lhotse": ("episodes/01/photos/lhotse-horrell.jpg", "Lhotse, 2009 · Mark Horrell, CC BY-SA 3.0"),
    "northface": ("episodes/01/photos/north-face-rongbuk-galuzzi.jpg", "North Face from Rongbuk · Luca Galuzzi, CC BY-SA 2.5"),
    "everest": ("episodes/01/photos/everest-from-kala-patthar-gille.jpg", "Everest from Kala Patthar · Uwe Gille, CC BY-SA 3.0"),
}
# Her WEF talk (CC BY 3.0), cut into H.264 clips with handles (punim0406/da_media/ep02/wef_clips,
# public/episodes/02/wef_clips). HANDLE = source second at the clip file's t=0.
WEF_HANDLE = {"c00": 23.5, "s08": 773.5, "k08": 556.0, "o09a": 856.5, "o09b": 862.5,
              "intro": 17.5, "wide": 477.0, "close": 596.0}
# Lip-sync: for a WEF line L, source second = (programme t - start of L) + K. Measured by cross-correlating
# the narration file against the talk's audio (6 Nov 2026, scores 0.96-1.00); o09 is two pieces joined.
WEF_SYNC = {"c00": ("c00", 25.027), "s08": ("s08", 779.725), "k08": ("k08", 562.971),
            "o09a": ("o09", 857.973), "o09b": ("o09", 861.433)}

# The AI clip set (flow/prompts.md, 6 Nov 2026 rewrite: 15 clips; DP2 ski-mountaineer sequence added,
# BC_MIST, SKI_RACE, HELI_CLOUD and FIXERS_CLIMB swapped out). desc = what the placeholder says.
FLOW = {
    "TURNBACK_FOG": "Two faceless climbers in fog on a fixed rope stop, turn, start down",
    "SUMMIT_CREST": "Corniced summit crest, spindrift, two tiny distant silhouettes on top",
    "SKI_BINDING": "Gloved hand, boot clicks into a touring binding on the ridge",
    "FIXERS_NIGHT": "Night storm: three or four headlamps climbing a corniced crest",
    "SNOW_TENTS": "Deserted high camp, tents sagging under heavy snowfall",
    "LINE_C3C4": "A line of faceless climbers with loads on a broad snow slope, from behind",
    "ROPE_BURIED": "Gloved hands pull a buried orange rope out of deep powder",
    "ANCHOR_BOOTS": "Hands drive a fresh snow anchor and clip new rope; boots beside it",
    "RIDGE_PAIR": "Two faceless ski mountaineers on a knife-edge ridge, one ahead, one following",
    "GOGGLE_RIDGE": "Close: mirrored goggles reflect the ridge, breath fogs the mask",
    "SKI_TIP_DROP": "A ski tip edges out over the drop below the ridge, spindrift",
    "SPECK": "Plate: a vast face, loose snow pours down a gully (the speck is added in the edit)",
    "FACE_EMPTY": "The vast deserted face, cloud drifting, wind off the ridge",
    "SLOPE_RELEASE": "A deserted broad slope fractures and slides, powder cloud",
    "RIDGE_DUSK": "The empty summit ridge at dusk, long wind plume, last pink light",
}
# v4: the creator's takes (8 Nov). SPECK: neither take shows a speck (SPECK has a camera tripod in the foreground:
# rejected); SPECK2 is the plate and the Remotion dot is drawn on it. FACE_EMPTY landed as FACE_EMPTY1. TURNBACK_FOG2
# (the pair stop, turn and go down) is the cold open; TURNBACK_FOG (two climbers hesitating on the rope in fog) is
# the B take for the close.
TAKE = {"SPECK": "AI_CLIP_SPECK2.mp4", "FACE_EMPTY": "AI_CLIP_FACE_EMPTY1.mp4", "TURNBACK_FOG2": "AI_CLIP_TURNBACK_FOG2.mp4"}
FLOW["TURNBACK_FOG2"] = FLOW["TURNBACK_FOG"] + " (take 2: the turn)"

# ---------------------------------------------------------------------------
# Composition registry (ids from visuals/ep02_props.json -> component name)
# ---------------------------------------------------------------------------
FACT = {"Ep02-Card-Yukta", "Ep02-Card-AnupRai", "Ep02-Card-DawaChhiring", "Ep02-Card-YuktaLater"}
COLS = {"Ep02-Strip-Failures", "Ep02-Signs-Three", "Ep02-Accounts-FirstReports"}


def component_of(cid: str) -> str:
    pre = [("Ep02-Map-", "TerrainSplit"), ("Ep02-Ridge-", "Ridge"), ("Ep02-Tags-", "TimeTags"),
           ("Ep02-LowerThird-", "Ep02LowerThird"), ("Ep02-Timeline-", "Timeline"), ("Ep02-Route-", "CampLadder"),
           ("Ep02-Label-", "FootageLabel"), ("Ep02-WEF-", "WefFrame")]
    for p, c in pre:
        if cid.startswith(p):
            return c
    fixed = {"Ep02-Altimeter-SummitDay": "Altimeter", "Ep02-Chart-Permits": "Bars", "Ep02-Dots-77of407": "DotsOfTotal",
             "Ep02-News-Kantipur": "NewsCard", "Ep02-Memorial": "Memorial", "Ep02-Speck-Overlay": "SpeckOverlay",
             "Ep02-Place-Manaslu": "PlaceLabel", "Ep02-SubscribeTag": "SubscribeTag", "Ep02-Lens1-Title": "LensTitle",
             "Ep02-Lens2-Title": "LensTitle", "Ep02-Lens1-Signs": "LensSigns", "Ep02-Lens2-Experience": "LensExperience",
             "Ep02-Title": "ChapterCard"}
    if cid in fixed:
        return fixed[cid]
    if cid in FACT:
        return "FactCard"
    if cid in COLS:
        return "Columns"
    return "TextCard"


def props_of(cid: str, over: dict | None, seconds: float) -> dict:
    p = copy.deepcopy(PROPS[cid])
    for k, v in (over or {}).items():
        p[k] = v
    if "durationSeconds" in p or cid != "Ep02-SubscribeTag":
        p["durationSeconds"] = round(max(1.0, seconds), 3)
    if cid == "Ep02-SubscribeTag":
        p.pop("durationSeconds", None)
    return p


# ---------------------------------------------------------------------------
# Builders
# ---------------------------------------------------------------------------
SHOTS: list[dict] = []
OVERLAYS: list[dict] = []
DIPS: list[dict] = []
SIGNALS: list[dict] = []
LEAKS: list[dict] = []
CHAPTERS: list[tuple[float, str]] = []
MIDROLLS: list[tuple[float, str]] = []


def _shot(kind: str, start: float, row: str, note: str, **kw) -> dict:
    s = {"id": "", "row": row, "note": note, "start": round(start, 3), "end": None, "kind": kind}
    s.update({k: v for k, v in kw.items() if v is not None})
    SHOTS.append(s)
    return s


def comp(start, cid, row, note, over=None, offset=0.0, rate=1.0, push=None, label=None, xfade=None, nohold=None, under=None):
    """under = a real still (REAL key) drawn beneath a card whose ground is "none" (darkened footage, playbook §3)."""
    s = _shot("comp", start, row, note, composition=cid, component=component_of(cid), _over=over or {},
              offset=offset, rate=rate, push=push, label=label, xfade=xfade, nohold=nohold)
    if under:
        key, kb, grade, haze, *side = under
        s["under"] = {"file": f"episodes/02/media/{key}.jpg", "srcId": REAL[key][0], "kb": {"from": list(kb[0]), "to": list(kb[1])},
                      "grade": grade, "haze": haze}
        if side:
            s["under"]["portrait"] = side[0]
    return s


def photo(start, key, row, note, kb, grade="ice", parallax=None, haze=None, label=None, rope=None, xfade=None):
    src, credit = PHOTO[key]
    return _shot("photo", start, row, note, src=src, credit=credit, photo=key,
                 kb={"from": list(kb[0]), "to": list(kb[1])}, grade=grade, parallax=parallax, haze=haze,
                 label=label, rope=rope, xfade=xfade)


def _src_elapsed(ramp, t):
    """Seconds of source played t seconds into a shot with this speed ramp."""
    segs = ramp or [{"at": 0, "rate": 1.0}]
    used = 0.0
    for j, g in enumerate(segs):
        nxt = segs[j + 1]["at"] if j + 1 < len(segs) else 1e9
        if t <= g["at"]:
            break
        used += (min(t, nxt) - g["at"]) * g["rate"]
    return used


def flow(start, clip, row, note, trim=0.0, ramp=None, flt=2.5, xfade=None, rate=None, bg=None, bgkb=None, bgtag=True,
         sync=None, hits=(), zoom=None, grade=None):
    """v4: sync=(clip second, programme time) sets the trim so that moment of the clip lands there; hits = [(clip second,
    name)] are written to the EDL as programme times for cues.py (picture-synced sound). zoom crops a baked-in border;
    grade applies a still grade (the speck plate, the empty face)."""
    if rate is not None and ramp is None:
        ramp = [{"at": 0, "rate": rate}]
    if sync:
        trim = round(sync[0] - _src_elapsed(ramp, sync[1] - start), 3)
        if trim < 0:
            raise SystemExit(f"flow {clip} at {start}: sync needs a negative trim ({trim})")
    f = None
    want = TAKE.get(clip, f"ai_clip_{clip.lower()}.mp4").lower()
    for cand in FLOW_DIR.glob("*.mp4"):
        if cand.name.lower() == want:
            f = f"episodes/02/flow/{cand.name}"
    base = "TURNBACK_FOG" if clip == "TURNBACK_FOG2" else clip
    s = _shot("flow", start, row, note, clip=base, take=Path(f).name if f else None, desc=FLOW[clip], file=f, trim=trim, rate=1.0,
              ramp=ramp, float=flt, xfade=xfade, zoom=zoom, grade=grade)
    s["_hits"] = list(hits)
    if not f and bg:
        s["bg"] = bg_of(bg, bgkb)
        s["bgTag"] = bgtag
    return s


PERSP_DIR = PUBLIC / "episodes/02/terrain"


def persp(view, kb, peak=None, peak_at=0.6):
    """Perspective terrain plate (scripts/terrain_manaslu.py persp) for the TerrainSplit compositions."""
    m = json.loads((PERSP_DIR / f"persp_{view}.json").read_text())
    pt = m["points"]
    p = {"src": f"episodes/02/terrain/persp_{view}.jpg", "size": m["size"], "summit": pt["summit"],
         "avalanche": pt["avalanche_7000"], "under": pt["under_summit_7000"], "south": pt["south_hint"],
         "kb": {"from": list(kb[0]), "to": list(kb[1])}}
    if peak:
        p.update(peakLabel=peak, peakLabelAt=peak_at)
    return p


def wef(start, clip, row, note, lower=None, punch=None, punch_word=None, push=None):
    s = _shot("wef", start, row, note, src=f"episodes/02/wef_clips/wef_{clip}.mp4", _wef=clip,
              lowerThird=lower, punch=punch, push=push)
    s["_punch_t"] = punch_word
    return s


def media(start, source, key, row, note, desc, label=None, kb=None, grade=None, xfade=None):
    return _shot("media", start, row, note, source=source, key=key, desc=desc, label=label,
                 kb={"from": list(kb[0]), "to": list(kb[1])} if kb else None, grade=grade, xfade=xfade)


# Real media slotted from visuals/real_media.md (6 Nov 2026), cut to edit clips by the extraction script into
# punim0406/da_media/ep02/media_edit (public/episodes/02/media). key -> (real_media id, seconds of video or None for a
# still, honest caption, trim). Captions say what the item really is (place, year), never "Manaslu 2022" unless it is.
REAL = {
    "RM_CAMP3": ("V05", 9.5, "Camp 2, Manaslu, 2023", 0.0),
    "RM_C4_TENTS": ("V05", 4.6, "Camp 2, Manaslu, 2023", 0.0),
    "RM_SKITOUR": ("X01", 7.0, "Illustrative footage", 0.0),
    "RM_BC_RAIN": ("V06", 9.6, "Manaslu base camp, 2023", 0.0),
    "RM_BC2022": ("V06", 6.0, "Manaslu base camp, 2023", 0.0),
    "RM_CROWD": ("V06", 4.6, "Manaslu base camp, 2023", 0.0),
    "RM_SKI_LOWER": ("X03", 7.0, "Illustrative footage", 0.0),
    "RM_LOOKUP": ("V10", 3.6, "Manaslu, 2020", 0.0),
    "RM_BACKCOUNTRY": ("X02", 7.5, "Illustrative footage", 0.0),
    "RM_FIXERS": ("V01", 6.0, "On the fixed ropes, Manaslu, 2016", 0.0),
    "RM_FIXED_ROPES": ("V01", 5.5, "On the fixed ropes, Manaslu, 2016", 0.0),
    "RM_HELI": ("V12", 7.6, "A helicopter at Everest base camp, 2012", 0.0),
    "RM_CLOUD_VALLEY": ("X07", 6.0, "Illustrative footage", 0.0),
    "RM_TRACKS": ("X04", 4.0, "Nepal Himalaya", 0.0),
    "RM_HARDER": ("X05", 10.0, "Ama Dablam, Nepal", 0.0),
    "RM_RIDGE_CLOUD": ("X06", 8.5, "Lobuche, Nepal", 0.0),
    "RM_HELI_FLIGHT": ("V11", 5.2, "A helicopter over the Khumbu, 2011", 0.0),
    "RM_AVALANCHE": ("V18", 4.8, "An avalanche near Everest base camp, 2022", 0.0),
    "RM_360_2016": ("P11", None, "Manaslu from Samdo, 2019", 0.0),
    "RM_WIND_CREST": ("P02", None, "From near Manaslu's top, 2025", 0.0),
    "RM_SOUTH_FACE": ("P05", None, "The Manaslu massif from the air, 2013", 0.0),
    "RM_SAMDO_2022": ("P07", None, "Samdo, below Manaslu, 27 September 2022", 0.0),
    "RM_MORRISON": ("P01", None, "", 0.0),
    "F8": ("P14", None, "Laprak, Gorkha, 2021", 0.0),
    # 7 Nov 2026 revision (creator's first review): real images for hard-to-read stills, the
    # cold-open mountain and the fall. Crops come from extract_crops.py (a crop is the same photo).
    "RM_P10_A": ("P10", None, "", 0.0),
    "RM_P10_B": ("P10", None, "", 0.0),
    "RM_P25": ("P25", None, "", 0.0),
    "RM_P06": ("P06", None, "", 0.0),
    "RM_P05_FALL": ("P05", None, "", 0.0),
    "RM_P11_SPECK": ("P11", None, "", 0.0),
    "RM_P02_HIGH": ("P02", None, "", 0.0),
    "RM_P13": ("P13", None, "The gateway to Samagaon, Gorkha", 0.0),
    "RM_P03": ("P03", None, "On the fixed rope near Manaslu's top, 2011", 0.0),
    "RM_P08": ("P08", None, "Manaslu valley, 28 September 2022", 0.0),
    "RM_FOG_PEAKS": ("X07", 8.5, "Illustrative footage", 0.0),
    "RM_PUJA": ("V03", 8.5, "Puja ceremony, Manaslu base camp, 2016", 0.0),
    "RM_P09": ("P09", None, "Manaslu circuit, September 2022", 0.0),
    # People (visuals/people_media.md, 7 Nov 2026): Tier B controlled set, B&W, brief, narration over, credited in
    # the pinned comment; one use each. A name card only where the photo is that person.
    "PP_B01": ("B01", None, "Hilaree Nelson, Nepal, 2022", 0.0),
    "PP_B02": ("B02", None, "Jim Morrison and Hilaree Nelson", 0.0),
    "PP_B03": ("B03", None, "Anup Rai with Luca Montanari and Andrea Lanfri, spring 2022", 0.0),
    "PP_B04": ("B04", None, "", 0.0),
    "PP_B05": ("B05", None, "Pur Bahadur \u201cYukta\u201d Gurung", 0.0),
    "RM_CAMP_2016": ("V01", 5.0, "Manaslu, 2016", 0.0),
    "RM_BC_DUSK": ("V02", 3.5, "Manaslu base camp, 2016", 0.0),
    # Edit v3 (7 Nov 2026): more real images for the faster sections and the v5.4 fall / aftermath.
    "RM_V20": ("V20", 7.0, "Hilaree Nelson (then O'Neill), Davos, 2018", 0.0),
    "RM_V01_BCCLOUD": ("V01", 4.2, "Manaslu base camp, 2016", 0.0),
    "RM_TIMANG": ("P26", None, "", 0.0),
    "RM_P12": ("P12", None, "Samagaon, below Manaslu", 0.0),
    "BG_V01_SERAC2": ("V01", 5.0, "Manaslu, 2016", 0.0),
    "BG_V05_TENTS": ("V05", 10.0, "Camp 2, Manaslu, 2023", 0.0),
    # Permitted by the owners (creator, 7 Nov; visuals/permission_kit.md §7). Vertical phone clips, cut to a 16:9 band
    # (Sandip's burnt-in title is outside the band). permitted/ -> media_edit by hand (edit README, "Permitted media").
    "PM_SANDIP": ("PM1", 13.0, "Manaslu, 26 September 2022", 0.0),
    "PM_YLU_SLOPE": ("PM2", 3.2, "Manaslu, 26 September 2022", 0.0),
    "PM_YLU_CYL": ("PM2", 2.9, "Manaslu, 26 September 2022", 0.0),
    # v4 (creator, 8 Nov): two of Jim Morrison's Manaslu 2022 photos join the controlled people set (B&W, once each, never
    # near the fall; "Photo: Jim Morrison"; swap if Jim objects). J3: The North Face logo on his jacket blurred.
    "PP_J1": ("J1", None, "Hilaree Nelson skiing down from Camp 3, Manaslu, Sept 2022", 0.0),
    "PP_J3": ("J3", None, "Jim Morrison and Hilaree Nelson, Manaslu, Sept 2022", 0.0),
    # Anup Rai's own face, captioned by ExplorersWeb ("File image of Anup Rai. Photo: Abiral Rai"): the 8th of the set.
    "PP_ANUP": ("J-ANUP", None, "", 0.0),
    # Permission requested, reply pending (CLAUDE.md, 8 Nov): photos of places/work (no person as subject) and short video
    # seconds from individual creators. Each is in the README pre-publish checklist with its fallback.
    "PD_FURT_C3": ("PD-FURT_C3", None, "Camp 3, Manaslu, 20 Sep 2022", 0.0),
    "PD_FURT_SNOW": ("PD-FURT_SNOW", None, "Deep snow at Camp 3, Manaslu, 26 Sep 2022", 0.0),
    "PD_ROJAS": ("PD-ROJAS", None, "A queue between seracs below Camp 2, Manaslu, Sept 2022", 0.0),
    "PD_WSHERPAS": ("PD-WSHERPAS", None, "Climbers on the fixed ropes, Manaslu, Sept 2022", 0.0),
    "PD_ALT7": ("PD-ALT7", None, "Manaslu base camp, morning of 26 Sep 2022", 0.0),
    "PD_ALT6": ("PD-ALT6", None, "A helicopter on Manaslu, 2022", 0.0),
    "PD_NGIMA": ("PD-NGIMA", 7.0, "On the rope in deep snow, Manaslu, 2022", 0.0),
    "PD_V37": ("PD-V37", 12.0, "The final crest, Manaslu, 2022", 0.0),
    "PD_SERRAZ": ("PD-SERRAZ", 20.0, "A glacier collapse seen from base camp, Manaslu, 23 Sep 2022", 0.0),
    "PD_TARSO": ("PD-TARSO", 2.0, "Climbers start digging, Manaslu, 26 Sep 2022", 0.0),
    "PD_TARSO_POV": ("PD-TARSO_POV", 2.85, "Gabriel Tarso's own camera, Manaslu, 26 Sep 2022", 0.0),
}
# Permission-pending items in this cut (README "Pre-publish checklist"): video seconds are audited (<= ~25 s).
# Pasang Rinzee Sherpa (8 Nov): Instagram screen recordings/screenshots, cropped to the picture only (no Instagram UI),
# on a blurred, darkened fill of themselves (16:9), light grain + slight sharpen, native size. Credit "Video/Photo:
# Pasang Rinzee Sherpa". The helicopter reel is PERMITTED (permissions evidence/T2-5.png; creator watched it: no injured
# person; only seconds 26.0-42.0 are used, nobody carried or lying). The rest: asked, pending.
REAL.update({
    # v5: re-cut larger (scaled to 1500 px high inside the 16:9, top/bottom cropped, action kept), lifted a touch
    # (+0.05 brightness, 1.08 contrast), subtler blurred fill; played without the edit's darker "ice" grade.
    "PRS_HELI_A2": ("PRS-HELI", 7.0, "Manaslu, Sept 2022 · rescue flight", 0.0),
    "PRS_HELI_B2": ("PRS-HELI", 4.5, "Manaslu, Sept 2022 · rescue flight", 0.0),
    "PRS_HELI_C2": ("PRS-HELI", 4.5, "Manaslu, Sept 2022 · rescue flight", 0.0),
    # v5 "the Rewind" (brand signature, playbook §2): the key shots backwards, 3.57 s, made by ffmpeg (README v5):
    # FACE_EMPTY1 -> SPECK2 plate (no dot) -> RIDGE_PAIR -> P02 (near the top) -> FIXERS_NIGHT, reversed at 2.4-4x,
    # with faint scan lines, a 3 px chroma split and grain. AI content 3.0 s (second use of each of those four clips).
    "RW_REWIND": ("REWIND", 3.57, "", 0.0),
    # 10 Nov fix: 'Where most climbers stopped, 2016' had been sitting on P11 (Hendrikz's 2019 photo from Samdo). The 2016
    # 360° summit video (2x14x8000, CC BY, V04) is back under it: reel 41-49 s, the fore-summit pinnacle and the cloud sea,
    # cropped from the flattened 360 (x 660-1860, y 180-855: the camera operator in red is outside the crop).
    "RM_V04_FORESUMMIT": ("V04", 8.0, "Where most climbers stopped, 2016", 0.0),
    "PRS_CAMP_SNOW": ("PRS-CAMP_SNOW", 6.0, "A high camp on Manaslu, September 2022", 0.0),
    "PRS_CAMP1": ("PRS-CAMP1", None, "Camp 1, Manaslu", 0.0),
    "PRS_BC_NIGHT": ("PRS-BC_NIGHT", None, "Manaslu base camp at night", 0.0),
    "PRS_BC_SERAC": ("PRS-BC_SERAC", None, "Manaslu base camp", 0.0),
})
PENDING_VIDEO = {"PRS_CAMP_SNOW", "PD_NGIMA", "PD_V37", "PD_SERRAZ", "PD_TARSO", "PD_TARSO_POV"}
# v4: stand-ins. A slot whose own media does not exist yet (creator footage F1-F9, four real-media gaps) plays its real
# underlay as a captioned real shot (no "to come" tag). key -> honest caption (real_media.md).
STANDIN_CAP = {"BG_X06_DRONE": "Lobuche, Nepal", "BG_P19": "Porters near Lobuche, 2015", "BG_X10_KTM": "Kathmandu", "BG_V09_FLAGS": "Manaslu, 2016",
               "BG_V19_BC": "Everest base camp, 2017", "BG_V01_SERAC3": "Manaslu, 2016", "BG_P21": "Kathmandu, 2015",
               "BG_P24": "Near Swayambhunath, Kathmandu", "BG_V08_ROAD": "On the road west of Kathmandu, 2023",
               "BG_V01_FLAGS2": "Manaslu, 2016", "BG_X02_END": "Illustrative footage", "BG_V13_CAMP": "Camp 2, Everest, 2012",
               "RM_HELI": "A helicopter at Everest base camp, 2012", "BG_V08_ROAD2": "On the road west of Kathmandu, 2023"}
MEDIA_DIR = PUBLIC / "episodes/02/media"

# Real images under the placeholder cards (AI clips to come, creator footage to film, real media still
# being sourced): temporary, so the creator can judge pacing (7 Nov 2026). key -> (source id, seconds of
# video or None for a still). Files: media_edit/<key>.(mp4|jpg) via extract_real_media.sh / extract_crops.py.
BG = {
    "BG_V01_ROPE": ("V01", 9.0), "BG_V14_RIDGE": ("V14", 5.0), "BG_V01_CAMPWIND": ("V01", 6.0),
    "BG_V15_LINE": ("V15", 6.0), "BG_V01_ICE": ("V01", 8.0), "BG_V17_CLIMB": ("V17", 5.0),
    "BG_V09_SIL": ("V09", 2.3), "BG_V01_CAMPWIND2": ("V01", 5.0), "BG_V01_JUMAR": ("V01", 8.0),
    "BG_X06_DRONE": ("X06", 8.0), "BG_V14_CLOUD": ("V14", 6.0), "BG_V05_TENTS": ("V05", 10.0),
    "BG_V17_CLIMB2": ("V17", 6.0), "BG_V01_TENTS": ("V01", 8.0), "BG_V15_FACE": ("V15", 6.0),
    "BG_X10_KTM": ("X10", 14.0), "BG_V08_ROAD": ("V08", 9.0), "BG_V01_FLAGS": ("V01", 7.0),
    "BG_V08_ROAD2": ("V08", 14.0), "BG_V13_CAMP": ("V13", 6.0), "BG_V18_SNOW": ("V18", 6.5),
    "BG_V19_BC": ("V19", 5.0), "BG_V18_BC": ("V18", 6.0), "BG_X02_END": ("X02", 2.7),
    "BG_P17": ("P17", None), "BG_P04": ("P04", None), "BG_P19": ("P19", None), "BG_P21": ("P21", None),
    "BG_P24": ("P24", None), "BG_P22": ("P22", None), "RM_P25": ("P25", None),
    "hellmuth": ("hellmuth", None), "BG_V07_C3": ("V07", 3.5), "BG_V13_FACE": ("V13", 6.0),
    "BG_V09_FLAGS": ("V09", 4.3), "BG_V09_CLOUD": ("V09", 5.0), "BG_V01_SERAC1": ("V01", 5.0),
    "BG_V01_SERAC3": ("V01", 5.0), "BG_V01_CLOUDSEA": ("V01", 3.5), "BG_V01_SIL": ("V01", 5.0),
    "BG_V01_FLAGS2": ("V01", 5.0), "BG_X04_PEAK": ("X04", 3.5), "RM_P11_SPECK": ("P11", None), "RM_HELI": ("V12", 7.6),
}
# Source identity of every still (EDL photo keys + real-media ids) for the use audit: a crop is the same photo.
PHOTO_SRC = {k: k for k in PHOTO}


def bg_of(key, kb=None):
    """A placeholder's real underlay: {file, isVideo, kb, srcId, _srcSecs}."""
    if key in PHOTO:
        return {"file": PHOTO[key][0], "isVideo": False, "srcId": key,
                "kb": {"from": list((kb or ((1.06, 0, 0), (1.12, 0, -1)))[0]), "to": list((kb or ((1.06, 0, 0), (1.12, 0, -1)))[1])}}
    rid, secs = BG[key]
    ext = "mp4" if secs else "jpg"
    if not (MEDIA_DIR / f"{key}.{ext}").exists():
        raise SystemExit(f"placeholder underlay {key}.{ext} missing (run extract_real_media.sh / extract_crops.py)")
    k = kb or ((1.04, 0, 0), (1.1, 0, -1))
    return {"file": f"episodes/02/media/{key}.{ext}", "isVideo": bool(secs), "srcId": rid, "_srcSecs": secs,
            "kb": {"from": list(k[0]), "to": list(k[1])}}


def real(start, key, row, note, desc, label=None, source="real", kb=None, grade=None, parallax=None, haze=None, bg=None,
         nolabel=False, portrait=None, xfade=None):
    s = media(start, source, key, row, note, desc, label=label, xfade=xfade)
    if portrait:
        s["portrait"] = portrait  # "center" | "right": contained photo over its own blurred, darkened copy
    if key in REAL:
        rid, secs, cap, trim = REAL[key]
        ext = "mp4" if secs else "jpg"
        if (MEDIA_DIR / f"{key}.{ext}").exists():
            s.update(file=f"episodes/02/media/{key}.{ext}", isVideo=bool(secs), realId=rid,
                     label=None if nolabel else (label or cap or None), trim=trim, _srcSecs=secs)
            if not secs:
                k = kb or ((1.05, 0, 1), (1.12, 0, -1))
                s["kb"] = {"from": list(k[0]), "to": list(k[1])}
                s["grade"] = grade or "ice"
                if parallax:
                    s["parallax"] = parallax
                if haze:
                    s["haze"] = haze
            elif grade:
                s["grade"] = grade
    if not s.get("file") and bg:
        standin(s, bg)
    return s


def standin(s, bg):
    """v4: the slot's own media is not here yet: its real underlay plays as a captioned real shot."""
    b = bg_of(bg)
    s.update(file=b["file"], isVideo=b["isVideo"], realId=b["srcId"], trim=0.0, label=STANDIN_CAP.get(bg, s.get("label")),
             standin=s["key"], grade="ice")
    if b["isVideo"]:
        s["_srcSecs"] = b["_srcSecs"]
    else:
        s["kb"] = b["kb"]
    s["note"] = f"STAND-IN for {s['key']} ({bg}): " + s["note"]


def creator(start, key, row, note, desc, bg=None):
    s = media(start, "creator", key, row, note, desc)
    if bg:
        standin(s, bg)
    return s


def black(start, note, variant="black", row="—"):
    return _shot("black", start, row, note, variant=variant)


def ovl(start, end, cid, note, over=None, offset=0.0):
    OVERLAYS.append({"kind": "comp", "id": "", "start": round(start, 3), "end": round(end, 3), "composition": cid,
                     "component": component_of(cid), "_over": over or {}, "offset": offset, "note": note})


def punch(start, end, text, attribution, note, size=None, color=None, base="Ep02-Punch-MountainSaidNo", scrim=None):
    line = {"text": text, "at": 0.35}
    if size:
        line["size"] = size
    if color:
        line["color"] = color
    over = {"lines": [line], "attribution": attribution, "attributionAt": 0.9}
    if scrim is not None:
        over["scrim"] = scrim
    ovl(start, end, base, note, over)


def tags(start, end, items, note):
    ovl(start, end, "Ep02-Tags-MorrisonAccount", note, {"tags": items})


def signal(at, dur, strength, reason, black_s=0.0):
    SIGNALS.append({"at": round(at, 3), "dur": dur, "strength": strength, "seed": len(SIGNALS) * 17 + 3,
                    "reason": reason, "black": black_s})


def leak(at, dur, color, side, strength, reason):
    LEAKS.append({"at": round(at, 3), "dur": dur, "color": color, "side": side, "strength": strength, "reason": reason})


def dip(at, reason, out=0.4, hold=0.1, inn=0.4):
    DIPS.append({"at": round(at, 3), "out": out, "hold": hold, "in": inn, "reason": reason})


def chapter(t, title):
    CHAPTERS.append((round(t, 3), title))


def hard(s, why=""):
    """A motivated hard cut into this shot (a reveal, a sting, into silence); everything else dissolves."""
    s["cut"] = why or True
    return s


def r(t, t0):
    return round(t - t0, 3)


# ===========================================================================
# THE CUT
# ===========================================================================

# ---- 1. Cold open --------------------------------------------------------
chapter(0.0, "She said no")
wef(0.0, "c00", "1", "Cold open: her own voice, black and white; lower third once", lower="Hilaree Nelson, 2018")
# Creator idea (6 Nov): the picture breaks up like a radio link failing, on the static burst.
# Synced to sound/cue_sheet.csv: RD01 burst from c00 end + 0.04 s, G01 digital-zero gate 5.04-5.57 (= picture black).
signal(T("c00", "e", 0.04), 0.95, 1.0, "HERO: after her first WEF clip, the radio signal drops (sound RD01 + G01)", black_s=0.53)
hard(black(T("c00", "e", 0.46), "Drop-out: black with static while the sound gate is at zero, then the picture re-acquires"), "signal drop")
# 7 Nov revision: the cold open shows the real mountain (the Samagaon close-up, the famous summit pyramid),
# not the terrain render (creator: "couldn't figure out what it is"). Small place label on first sight.
photo(T("c01", "s", -0.33), "samagaon", "1a", "'high on Manaslu': the real peak from Samagaon, slow push up to the summit pyramid (use 1/2)",
      ((1.04, 0, 3), (1.13, 0, -1)), grade="dusk", parallax=2.0, haze=0.35, label="Manaslu · 8,163 m", xfade=0.5)
flow(T("c02", "s", -0.2), "TURNBACK_FOG2", "2", "'She stopped. And she turned back.' (take 2, use 1/1): the pair stop and turn back down, 0.75x; the turn lands under 'too dangerous'",
     rate=0.75, sync=(3.2, T("c03", "s")), flt=1.5)
punch(W("c04", "too dangerous", off=-0.35), T("c05", "s"), "too dangerous", "Hilaree Nelson, 23 Sep 2022",
      "Row 3: 'too dangerous' on the spoken words, over the darkened clip", base="Ep02-Punch-TooDangerous-ColdOpen")
photo(T("c05", "s"), "camp3", "2b", "'Four days later, she climbed that same slope again': tilt up the slope above Camp 3 (use 1/2)",
      ((1.06, 0, 3), (1.16, 0, -3)), parallax=2.0, haze=0.4, label="Camp 3, Manaslu (2025)")
# v4: no SUMMIT_CREST clip was generated; the goggles reflecting the summit carry 'she stood on the true summit'.
flow(T("c06", "s", -0.15), "GOGGLE_RIDGE", "4", "'she stood on the true summit': frosted goggles reflect the summit, breath in the cold (use 1/2)", rate=0.95)
tags(W("c06", "ten forty-two|10 .42", off=-0.3), T("c07", "s", -0.4),
     [{"text": "10:42", "small": "by Morrison's account", "at": 0.3, "color": "orange"},
      {"text": "8,163 m", "small": "", "at": round(W("c06", "eight thousand|8 ,000") - W("c06", "ten forty-two|10 .42", off=-0.3), 2), "color": "ice"}],
     "Row 5: time and height land on the words")
BIND1 = T("c07", "s", -0.4)
flow(BIND1, "SKI_BINDING", "6", "'And then, she clicked into her skis' (use 1/2): 0.5x from 'clicked'; the heel lever snaps down in the pause after the line (sound FL01 on it)",
     ramp=[{"at": 0, "rate": 1.0}, {"at": r(W("c07", "clicked"), BIND1), "rate": 0.5}], flt=1.5,
     sync=(3.4, T("c07", "e", 0.15)), hits=[(3.4, "binding1")])
hard(comp(T("c08", "s", -0.25), "Ep02-Text-WhatChanged", "7", "'So what changed in four days?' on mono, wind only",
     over={"lines": [{"text": "So what changed in four days?", "at": 0.3}]}), "the question")

# ---- Promise ---------------------------------------------------------------
# v3: the 0.8 s base-camp photo between the question card and the preview map is gone (a glitch-fast cut).
PV = W("p01a", "did a second", off=-1.2)
comp(PV, "Ep02-Map-SameHour-Preview", "9", "Preview of the split map on the mountain itself (daylight view, wide): two faint markers and the gap; 'Manaslu · 8,163 m' on first sight",
     over={"upper": {"label": "", "sub": "", "altText": "", "alt": 8150, "at": 0.6},
           "lower": {"label": "", "sub": "", "altText": "", "alt": 7000, "at": r(W("p01a", "slope break"), PV)},
           "gapAt": r(W("p01a", "a thousand metres|1 ,000 meters"), PV), "tagAt": 99,
           "persp": persp("preview", ((1.0, 0, 1), (1.07, 0, -1)), peak="Manaslu · 8,163 m", peak_at=0.4)})
creator(T("p01b", "s", 1.4), "F1", "10", "'a life the global headlines barely mentioned': porters/guides from behind (own footage F1)",
        "Porters with loads from behind, Thamel or a Gorkha trail", bg="BG_P19")
real(W("p02", "you will stand", off=-0.2), "PD_FURT_C3", "10b", "'you will stand where she stood at Camp 3': Camp 3 on 20 Sep 2022 (Furtenbach Adventures, permission requested)",
     "", kb=((1.03, 0, 1), (1.09, 0, -1)), grade="ice")
TITLE = T("p02", "e", -0.9)
# v4 (creator, 8 Nov): "DECISION ALTITUDE / PRESENTS" as on episode 01's title card (ChapterCard `presents`, same amber
# rule colour the ep02 card already uses). "Audio also in Hindi (हिंदी)" stays off until the Hindi track is uploaded.
hard(comp(TITLE, "Ep02-Title", "11", "Title + STING ('Decision Altitude' / 'Presents' / Manaslu 2022); holds into the first setup line",
          over={"presents": "Presents", "note": "Audio also in Hindi (हिंदी)", "noteAt": 1.2}), "title sting")  # 10 Nov: Hindi dub built (playbook §5); the card is 4.1 s, so the line fades in at 1.2 s (ep01: 2.6)
leak(TITLE + 0.2, 2.4, "ice", "left", 0.5, "title sting")

# ---- 2. Setup ---------------------------------------------------------------
chapter(TITLE, "Hilaree Nelson")
NEL = T("s01", "s", 1.7)
wef(NEL, "intro", "12", "'Hilaree Nelson was forty-nine': her, silent, on the 2018 stage (black and white)")
ovl(NEL + 0.3, T("s02", "s", -0.1), "Ep02-LowerThird-Nelson", "Name card over her own image (it is her)")
real(T("s02", "s", -0.1), "RM_SKITOUR", "13", "'Chamonix... one ski season... six years'", "Ski touring in the Alps, distant skiers (illustrative)",
     label="Illustrative footage")
real(T("s03", "s", -0.15), "PP_B02", "14a", "'she and her partner, Jim Morrison': their own selfie, Nepal (B02, Morrison's Instagram; B&W, contained: low resolution)", "",
     kb=((1.0, 0, 0), (1.05, 0, -1)), grade="bw", portrait="center")
photo(W("s03", "first ski descent", off=-0.7), "lhotse_sunset", "14", "'first ski descent of Lhotse': the face at last light, slow push up",
      ((1.05, 0, 2), (1.14, 0, -2)), grade="dusk", haze=0.3, label="Lhotse")
tags(W("s03", "first ski descent", off=-0.2), T("s03", "e", 0.4), [{"text": "Lhotse · 2018", "small": "first ski descent", "at": 0.3, "color": "ice"}],
     "Lhotse tag on the words")
# v3: 'But her summits are only half of her story, and the other half is failure': her, silent, on the 2018 Davos
# panel (V20, CC BY, B&W like the talk); the failures strip now starts on the first peak's line.
real(T("s03", "e", 0.5), "RM_V20", "14b", "'the other half is failure': her, silent, on the WEF Davos panel, 2018 (V20; B&W)", "", grade="bw")
FAIL = T("s05", "s", -0.35)
comp(FAIL, "Ep02-Strip-Failures", "15", "The other half: three peaks, no summit, each on its name; the two-year break",
     over={"items": [{"title": "Papsura", "sub": "2013 · no summit", "at": r(W("s05", "Papsura"), FAIL), "icon": "peak"},
                     {"title": "Hkakabo Razi", "sub": "2014 · no summit", "at": r(W("s05", "Hkakabo"), FAIL), "icon": "peak"},
                     {"title": "Mount Tyree", "sub": "2020 · no summit", "at": r(W("s05", "Mount Tyree"), FAIL), "icon": "peak"}],
           "footerAt": r(W("s06", "two years"), FAIL)}, push=1.04)
wef(W("s06", "two years", off=3.5), "s08", "16", "'she later said this' then her words (WEF); punchline on the words",
    punch="never wished that we hadn't tried", punch_word=W("s08", "never wished"))
real(T("s09", "s", -0.05), "PP_B01", "17a", "'So in 2022 she was trying again': Hilaree on the walk in, by a mani wall (B01, her own Facebook post; B&W)", "",
     kb=((1.03, 0, 0), (1.09, -1, -1)), grade="bw")
photo(T("s10", "s", -0.1), "northface", "17", "'their biggest plan yet': Everest North Face, slow push up the face",
      ((1.06, 0, 2), (1.15, 1, -2)), grade="ice", haze=0.3)
tags(W("s10", "North Face", off=-0.2), W("s10", "Manaslu", off=-0.6), [{"text": "Everest North Face", "small": "the plan: 2023", "at": 0.3, "color": "orange"}],
     "The plan on the words")
ISS1 = W("s10", "Manaslu", off=-0.6)
photo(ISS1, "iss064", "17b", "'and Manaslu came first': from orbit, push toward the massif (use 1/2)",
      ((1.08, 6, 4), (1.3, 10, 6)), grade="ice")
ovl(ISS1 + 0.2, T("r01", "s", 0.2), "Ep02-Place-Manaslu", "मनास्लु · Manaslu on the orbit view")

# ---- Re-hook and the true summit ----------------------------------------
chapter(T("r01", "s"), "The true summit")
photo(T("r01", "s"), "camp2", "18", "'something to prove': Camp 2, 19 Sep 2022: framed on the tents, the slope and the cloud sea (the man in front and the tent/jacket logos are out of frame) (use 1/2)",
      ((1.37, -30, 6), (1.42, -33, 5)), label="Camp 2, Manaslu, 19 Sep 2022")
photo(T("r02", "s", -0.1), "samagaon", "19", "'Mountain of the Spirit': the peak from Samagaon, layered push (use 1/2)",
      ((1.05, 0, 2), (1.12, 0, 0)), parallax=3.0, haze=0.5)
AV = W("r02", "avalanches", off=-0.35)
# v4: SLOPE_RELEASE (a serac collapses onto a glacier, powder cloud) under the avalanche share; generic, not the event.
flow(AV, "SLOPE_RELEASE", "20", "Avalanche share over a serac collapse and its powder cloud (use 1/1; the rumble SX02 on the break)",
     trim=1.2, flt=1.0, hits=[(2.3, "serac_break")])
ovl(AV, AV + 5.0, "Ep02-Card-AvalancheShare", "Row 20 card on 'avalanches', holds build + 2.5 s",
    {"lines": [{"text": "Avalanches:", "at": 0.3, "size": 64, "color": "mist"},
               {"text": "nearly half of all deaths on Manaslu", "at": 0.8, "size": 84}]})
photo(AV + 5.0, "climber2021", "22", "'almost everyone stopped at a lower point': fore-summit area, 2021 (person: no name card)",
      ((1.04, 0, 0), (1.09, 0, -1)), label="Manaslu, fore-summit area, 2021")
RIDGE = W("r03", "lower point", off=-1.0)
comp(RIDGE, "Ep02-Ridge-TrueSummit", "21", "Ridge diagram: pins, the 6-7 m gap and 'room for two' on the words",
     over={"at": {"ridge": 0.2, "pins": 1.0, "gap": r(W("r04", "six or seven"), RIDGE), "hedge": r(W("r04", "six or seven", off=0.9), RIDGE),
                  "room": r(W("r04", "room"), RIDGE), "extra": 1.6, "extra2": 3.0}})
EA = W("r04", "room", off=3.5)
comp(EA, "Ep02-Timeline-EmptyAutumns", "24", "45 empty autumns; 'Until September 2021' lands",
     over={"span": {"from": 0.04, "to": 0.86, "label": "45 autumns: nobody on top", "at": 0.5},
           "events": [{"pos": 0.86, "lane": -1, "text": "someone stands on it again", "at": r(W("r06", "Until"), EA), "accent": False}],
           "stamp": {"text": "Oct 2021: only the true summit counts", "at": 99}})
EA_OUT = W("r07", "Himalayan Database", off=-0.2)
real(EA_OUT, "RM_V04_FORESUMMIT", "23", "'the Himalayan Database... changed its rule': the 2016 summit video, the fore-summit (V04, 2x14x8000, CC BY)",
     "", grade="ice")
EA2 = W("r07", "only the true summit", off=-1.6)
EA2_OFF = 8.0
comp(EA2, "Ep02-Timeline-EmptyAutumns", "24b", "The rule stamps in on 'only the true summit would count' (timeline returns built)",
     over={"span": {"from": 0.04, "to": 0.86, "label": "45 autumns: nobody on top", "at": 0.5},
           "events": [{"pos": 0.86, "lane": -1, "text": "someone stands on it again", "at": 3.0, "accent": False}],
           "stamp": {"text": "Oct 2021: only the true summit counts", "at": round(EA2_OFF + 1.2, 2)}}, offset=EA2_OFF)
PER = T("r08", "s", -0.2)
comp(PER, "Ep02-Chart-Permits", "25", "Permits: 404 on its word, then 171, then '407 by season end'",
     over={"bars": [{"label": "2021", "value": 171, "display": "171", "at": r(W("r08", "one hundred and seventy-one|171"), PER), "accent": False},
                    {"label": "2022", "value": 404, "display": "404", "at": r(W("r08", "four hundred and four|404"), PER), "accent": True}],
           "tagAt": r(W("r08", "one hundred and seventy-one|171", off=0.9), PER)})
photo(W("r08", "one hundred and seventy-one|171", off=4.6), "hellmuth", "26", "'a knife-edge without a rope': the corniced ridge, layered drift (use 1/2)",
      ((1.06, 2, 0), (1.12, -2, -1)), parallax=2.0, haze=0.6)
YK = T("r10", "s", 0.2)
comp(YK, "Ep02-Card-Yukta", "27", "Yukta Gurung card: name on 'Pur Bahadur', Laprak on its word",
     over={"nameAt": r(W("r10", "Pur Bahadur"), YK), "lines": [{"text": "Laprak, Gorkha", "at": r(W("r10", "Laprak"), YK)}]})
FN = T("r10", "e", 0.45)
flow(FN, "FIXERS_NIGHT", "28", "15 Sep, 8:28 pm: headlamps in the storm (use 1/1), slowed to fit", rate=0.94, bg="BG_P17",
     bgkb=((1.04, 0, 0), (1.1, 0, -1)))
tags(W("r11", "fifteenth|15th", off=-0.2), T("r11", "e", 0.2),
     [{"text": "15 Sep · 8:28 pm", "small": "", "at": 0.3, "color": "ice"},
      {"text": "waist-deep snow", "small": "", "at": r(W("r11", "waist-deep"), W("r11", "fifteenth|15th", off=-0.2)), "color": "mist"}],
     "Row 29 tags on the words")
ROPE = T("r12", "s", -0.6)
photo(ROPE, "summit2025", "30", "'Now a rope ran all the way to the top': the route line draws to the summit crown (use 1/2)",
      ((1.04, 0, 1), (1.08, 0, 0)), rope={"points": [[1, 87], [26, 77.8], [47, 68.5], [58.3, 56.5], [71.9, 41.7], [72.9, 38], [68.8, 29.6]],
                                         "at": 0.5, "secs": 2.6}, label="Manaslu summit from Camp 4 (2025)")
flow(T("r13", "s", -0.15), "SNOW_TENTS", "31", "'But the snow did not stop.' (use 1/1): zoomed 1.1x past the clip's baked-in film border and its numbers", zoom=1.1)

# ---- 3. Decision point 1 -----------------------------------------------------
chapter(T("d01", "s"), "Too dangerous")
TLN = T("d01", "s", 1.6)
comp(TLN, "Ep02-Timeline-20to22Sep", "32", "20-22 Sep: each event lands on its line",
     over={"events": [{"pos": 0, "lane": 1, "text": "up to 3 ft of new snow", "at": max(0.5, r(W("d01", "three feet"), TLN)), "accent": False},
                      {"pos": 1 / 6, "lane": -1, "text": "~120 turn back", "at": r(W("d02", "hundred and twenty|120"), TLN), "accent": False},
                      {"pos": 2 / 6, "lane": 2, "text": "Harila's team: summit after 19 h", "at": r(W("d03", "Harila|Harrell's"), TLN), "accent": False},
                      {"pos": 2 / 6, "lane": -2, "text": "Nelson & Morrison stop, C3–C4", "at": r(T("d04", "s", 0.2), TLN), "accent": True}]},
     push=1.04)
RP = W("d04", "between Camp", off=-0.15)
comp(RP, "Ep02-Route-Pause", "33", "Route: the orange pause marker on 'And they stopped.'",
     over={"drawAt": 0.3, "marker": {"between": ["c3", "c4"], "text": "22 Sep: they stop", "at": r(T("d05", "s"), RP), "pulse": False}})
BC2 = T("d05", "e", 2.9)
real(BC2, "PRS_BC_SERAC", "34", "'safe at base camp': Manaslu base camp below the seracs, two climbers (Pasang Rinzee Sherpa, pending); her words as punchlines",
     "", kb=((1.0, 0, 0), (1.04, 0, -1)), grade="ice")
punch(W("d07", "ended our summit bid", off=-0.35), W("d07", "too dangerous", off=-0.35), "we ended our summit bid",
      "Hilaree Nelson, Instagram, 23 Sep 2022", "Row 34 punchline 1", base="Ep02-Quote-HerPost")
punch(W("d07", "too dangerous", off=-0.35), T("d08", "s"), "too dangerous", "Hilaree Nelson, 23 Sep 2022",
      "Row 34 punchline 2 (orange: her decision)", color="orange", base="Ep02-Punch-TooDangerous")
# 7 Nov: the Samagaon close-up now opens the film, so this beat takes the Birendra Lake panorama (peaks crop, P10).
real(T("d08", "s"), "RM_P10_A", "35", "'the mountain said no': Manaslu's peaks above Birendra Lake, dark, slow push (P10 use 1/2)",
     "", kb=((1.05, 0, 2), (1.12, 0, 0)), grade="night", haze=0.3)
punch(W("d08", "the mountain said no", off=-0.3), T("d09", "s"), "the mountain said no", "Jim Morrison, Sep 2022", "Row 35 punchline")
photo(T("d09", "s"), "camp3", "36", "'She did not feel right on this mountain': Camp 3 (use 2/2, wider, cold)",
      ((1.12, -3, 0), (1.18, -1, -1)), grade="night", haze=0.6, label="Camp 3, Manaslu (2025)")
real(T("d10", "s"), "RM_BC_RAIN", "37", "'sure-footed' line: base camp in rain and mist (real; replaces AI_BC_MIST)",
     "Manaslu base camp in rain and mist, tents and wet prayer flags")
punch(W("d10", "sure-footed", off=-0.9), T("d10", "e", 0.4), "I haven't felt as sure-footed", "Hilaree Nelson, Instagram, 23 Sep 2022",
      "Her words, verbatim (in place of the unspoken 'hopelessly homesick')", base="Ep02-Quote-Homesick")
# v4 (creator, 8 Nov): Jim Morrison's photo of her skiing down from Camp 3 that week (J1; controlled set, B&W, once).
real(T("d11", "s", -0.1), "PP_J1", "38", "'But the same post had joy in it. Skiing down the lower slopes…': Hilaree skiing down from Camp 3, Sept 2022 (J1, Jim Morrison; B&W, contained: 475 px)", "",
     kb=((1.0, 0, 0), (1.05, 0, -1)), grade="bw", portrait="center")
NS = W("d12", "Palden", off=-0.5)
comp(NS, "Ep02-Names-SherpaTeam", "39", "Her Sherpa team, each name on its word (ink ground, never over figures)",
     over={"lines": [{"text": "Palden Namgye", "at": 0.5, "size": 84}, {"text": "Yulha Nurbu", "at": r(W("d12", "Yulha"), NS), "size": 84},
                     {"text": "Pemba Sharwa", "at": r(W("d12", "Pemba"), NS), "size": 84}],
           "attributionAt": r(W("d12", "Pemba", off=0.6), NS)})
SL = T("d14", "s", -0.2)
comp(SL, "Ep02-Punch-SmilingLaughing", "39b", "'Smiling and laughing... felt amazing!' on ink",
     over={"ground": "ink", "lines": [{"text": "Smiling and laughing felt amazing!", "at": 0.3}]})
# 7 Nov: was the Samdo star-trail still (read as a night sky, not a place); now the Samagaon gateway chorten under Manaslu.
real(T("d15", "s"), "RM_P13", "39c", "'The careful veteran had made the hard call': the gateway chorten into Samagaon, Manaslu behind",
     "", kb=((1.05, 1, 1), (1.12, -1, -1)), grade="dusk", parallax=2.0, haze=0.25)
real(T("d16", "s", -0.1), "PRS_BC_NIGHT", "39d", "'She had listened to the mountain, and she was alive.': base camp under the Milky Way (Pasang Rinzee Sherpa, pending)",
     "", kb=((1.0, 0, 0), (1.04, 0, -1)), grade="night")
real(T("d17", "s", -0.1), "PD_SERRAZ", "40a", "'you don't stop looking up': a glacier collapse seen from base camp, 23 Sep 2022 (Bruno Serraz, permission requested)", "", grade="dusk")
SG = T("d17", "e", 0.6)
comp(SG, "Ep02-Signs-Three", "40", "Three signs, each on its line; held through the BEAT",
     over={"items": [{"title": "“finally drying out”", "sub": "the forecaster", "at": r(W("d18", "finally drying out"), SG), "icon": "cloud"},
                     {"title": "A rope to the top", "sub": "the fixers", "at": r(W("d20", "fixed rope"), SG), "icon": "rope"},
                     {"title": "A team on top", "sub": "22 Sep", "at": r(W("d21", "Another team"), SG), "icon": "flag"}]}, push=1.05)
hard(comp(T("d22", "s", -0.2), "Ep02-Text-WhatChanged", "41", "[LIFT] 'And she goes back up.' in orange on mono (her decision)",
     over={"lines": [{"text": "And she goes back up.", "at": 0.2, "color": "orange"}]}), "[LIFT] her decision")
wef(T("d23", "s"), "wide", "41b", "'She left no public words about why': her, silent and distant, on the 2018 stage", push=1.05)
comp(T("d24", "s"), "Ep02-Route-Midroll", "42", "'she is climbing it again': the C3-C4 marker pulses")
comp(T("d25", "s"), "Ep02-Text-WhoElse", "42b", "'who else is on it with her?' -> mid-roll",
     over={"lines": [{"text": "Who else is on it?", "at": 0.4}]})
MR1 = T("d25", "e", 0.5)
hard(black(MR1, "MID-ROLL 1: black", row="MR1"), "mid-roll")
MIDROLLS.append((MR1, "after 'who else is on it with her?' (restart answers: 'Almost everyone.')"))
hard(flow(T("m01", "s", -0.35), "LINE_C3C4", "43", "'Almost everyone.' The line of load-carriers (use 1/2)", bg="BG_V17_CLIMB2"), "restart after the ad")
real(W("m02", "most other teams", off=-0.2), "RM_C4_TENTS", "43b", "'most other teams had gone up to Camp 4': a crowded high camp (real; trims AI time)",
     "Camp 4 on Manaslu with many tents, autumn (real photo)")

# ---- Lens break 1 (paper) ---------------------------------------------------
chapter(T("l01", "s", -1.0), "Why go back?")
# v5: the Lens is a notebook. It opens on "THE LENS" as the paper slides in over the story (page sound), and closes by
# sliding away (page sound reversed) to reveal the story again. Same device in both lenses.
LENS1_IN = T("l01", "s", -1.0)
s_ = comp(LENS1_IN, "Ep02-Lens1-Title", "44", "THE LENS opens: the notebook page slides in over the story (page sound); research label once",
          over={"kicker": "The Lens"}, xfade=0.8)
s_["enter"] = "page"
real(T("l02", "s", -0.1), "RM_BACKCOUNTRY", "45", "'Ian McCammon studied 715 avalanche accidents in the United States'",
     "US backcountry slope with ski tracks, two distant groups (illustrative)", label="Illustrative footage")
LS = T("l02", "e", 0.4)
comp(LS, "Ep02-Lens1-Signs", "46", "Seven signs; the three conditions on 'A slope they knew'; 3 to 4 more on its words",
     over={"conditionsAt": r(T("l04", "s"), LS), "extraAt": r(W("l07", "three to four"), LS)})
real(T("l09", "s", -0.3), "PD_ROJAS", "46b", "'But it tells you about people.': the 2022 queue between the seracs (Warner Rojas, permission requested)", "",
     kb=((1.0, 0, 0), (1.04, 0, -1)), grade="ice")
# v5: 'It does not tell you about the snow.' The signs return built on paper, then the notebook closes onto Manaslu.
LENS1_OUT = T("l11", "s", -0.2)
s_ = comp(T("l10", "s", -0.2), "Ep02-Lens1-Signs", "46c", "'It does not tell you about the snow.' the seven signs return built; THE LENS closes (page slides away, page sound reversed)",
          over={"conditionsAt": 0.0, "extraAt": 0.0}, offset=30.0, xfade=0.5)
s_["exitPage"] = 0.8
real(LENS1_OUT, "PRS_CAMP1", "47", "'the signs of people were everywhere': Camp 1, tents and climbers on the glacier (Pasang Rinzee Sherpa, pending)",
     "", kb=((1.0, 0, 0), (1.05, 0, -1)), grade="ice")
creator(T("u01", "s", -0.3), "F6", "48", "the subscribe line: Kathmandu at dawn (own footage F6)",
        "Kathmandu valley at dawn from a rooftop, first light, the Himalaya on the skyline", bg="BG_X10_KTM")
ovl(W("u02", "Subscribe", off=-1.6), T("u03", "s", 0.2), "Ep02-SubscribeTag", "Row 48: subscribe tag rides the spoken line")

# ---- 4. The turn: 26 September (mono) ---------------------------------------
DATE = T("t01", "s", -1.4)
chapter(DATE, "26 September")
hard(comp(DATE, "Ep02-Date-26Sep", "49", "'The twenty-sixth of September.' Music out, wind only"), "music out")
ALT = T("t15", "s", -0.6)
signal(T("t15", "s", -0.75), 0.35, 0.35, "radio motif returns: the summit-day altimeter appears (sound RS01 squelch)")
ovl(ALT, T("t20", "s"), "Ep02-Altimeter-SummitDay", "Summit-day instrument: Camp 4, then 10:42 · 8,163 m on the words",
    {"steps": [{"at": 0, "time": "Camp 4", "alt": 7450, "altText": "", "note": ""},
               {"at": r(W("t16", "ten forty-two|10 .42"), ALT), "time": "10:42", "alt": 8163, "altText": "8,163 m", "note": "Morrison's account"}]})
# v4: real 2022 footage wins over ROPE_BURIED (not used): an Elite Exped climber on the rope in deep snow (Ngima Sherpa).
real(T("t02", "s", -0.1), "PD_NGIMA", "50", "'The rope-fixing team is climbing to the top again': on the rope in deep snow, 2022 (Ngima Sherpa's video, permission requested)", "", grade="ice")
BR = W("t03", "had buried", off=-0.45)
comp(BR, "Ep02-Punch-BuriedRope", "51", "Elite Exped's words on mono", over={"ground": "mono", "lines": [{"text": "had buried the rope", "at": 0.35}]})
NF = T("t04", "s")
# v5.5: the four names are one 4.09 s line; all four build together as it starts (0.15 s apart), then hold.
comp(NF, "Ep02-Names-Fixers", "52", "The four fixers, built together as the single names line starts (mono, never over figures)",
     over={"lines": [{"text": n, "at": round(r(T("t05a", "s", -0.1), NF) + 0.15 * i, 2), "size": 72}
                     for i, n in enumerate(["Pam Dorjee Sherpa", "Karma Gelje Sherpa", "Pasang Nima Sherpa", "Dawa Chettar Sherpa"])]})
# v5: ANCHOR_BOOTS moves to the close (x11); real fixers footage here instead.
real(T("t09", "s", -0.1), "RM_FIXERS", "53", "'They climb to the top again. They fix new ropes.': fixers at work on the ropes, Manaslu 2016 (V01)",
     "Rope fixers at work high on a Himalayan peak (real; no name card)")
TR = T("t11", "s", -0.4)
comp(TR, "Ep02-Ridge-TwoRopes", "54", "UP on 'going up', DOWN on 'coming down'",
     over={"at": {"ridge": 0, "pins": 0, "gap": 0, "hedge": 0, "room": 0, "extra": r(W("t11", "going up"), TR), "extra2": r(W("t12", "coming down"), TR)}})
real(W("t12", "coming down", off=3.4), "RM_FIXED_ROPES", "54b", "'the people who know these ropes best are rebuilding them': on the fixed ropes, Manaslu 2016 (V01)",
     "Climbers on fixed ropes (real; no name card)")
WAT = T("t14", "s")
comp(WAT, "Ep02-Route-Watson", "55", "One guide keeps his team at Camp 3 (note on 'keeps his team')",
     over={"notes": [{"camp": "c3", "text": "One guide keeps his team at Camp 3", "small": "Dave Watson, Furtenbach Adventures",
                      "at": r(W("t14", "one guide"), WAT)}]})
# 7 Nov: was a second orbit crop (unreadable at 7:49); now a real climber on the fixed rope near Manaslu's top.
# v4 (creator, 8 Nov): 'Nelson and Morrison keep climbing' over the two of them on Manaslu that week (J3; once, B&W).
real(T("t15", "s", -0.6), "PP_J3", "56", "'But higher up, Nelson and Morrison keep climbing…': Jim and Hilaree on Manaslu, Sept 2022 (J3, Jim Morrison; B&W, contained; TNF logo blurred)", "",
     kb=((1.0, 0, 0), (1.05, 0, -1)), grade="bw", portrait="center")
CR2 = T("t16", "s")
real(CR2, "PD_V37", "57", "'they reach the true summit': a climber on Manaslu's final crest above the clouds, 2022 (Saila Mingma's video, permission requested; not them: captioned)", "", grade="ice")
leak(W("t16", "true summit"), 1.8, "warm", "right", 0.3, "the true summit (the one warm mark)")
tags(T("t17", "s", -0.3), T("t20", "s", -0.6),
     [{"text": "10:42", "small": "Morrison", "at": 0.3, "color": "orange"},
      {"text": "11:30", "small": "operator", "at": r(W("t17", "eleven thirty|11 .30"), T("t17", "s", -0.3)), "color": "mist"}],
     "Row 58: both times, sources on screen")
real(T("t17", "s", -0.2), "RM_WIND_CREST", "57b", "'tough conditions. Cold. Wind.'", "Wind tearing spindrift off a high summit crest (real video)",
     label="Illustrative footage")
photo(T("t20", "s"), "summit2025", "59", "'8,000 feet of air below' over the summit crown (use 2/2, tighter)",
      ((1.22, -6, 4), (1.3, -7, 2)), grade="night")
punch(W("t20", "eight thousand|8 ,000", off=-0.3), T("t20", "e", 0.9), "8,000 feet of air below", "an experienced guide, Outside, 27 Sep 2022",
      "Row 59 punchline", base="Ep02-Punch-AirBelow")
# v3: the old 8:14 cluster (a 3 s AI shot squeezed between the summit photo and this diagram) is gone: the ridge
# diagram now carries 'She has the prize of the season under her boots' (her pin on top) into 'But how?'.
BH = T("t21", "s", -0.2)
comp(BH, "Ep02-Ridge-ButHow", "60", "'Now she has to get down. But how?' (no ad here)",
     over={"card": "But how?", "at": {"ridge": 0, "pins": 0, "gap": 0, "hedge": 0, "room": 0, "extra": r(T("t23", "s"), BH), "extra2": 0}})

# ---- 5. Decision point 2 and the fall ----------------------------------------
TW = T("k01", "s")
chapter(TW, "Two ways down")
comp(TW, "Ep02-Ridge-TwoWaysDown", "61", "Two ways down: branch A on k02, branch B on k03",
     over={"at": {"ridge": 0, "pins": 0, "gap": 0, "hedge": 0, "room": 0, "extra": r(T("k02", "s"), TW), "extra2": r(T("k03", "s"), TW)}})
flow(T("k04", "s"), "GOGGLE_RIDGE", "61b", "'Skiing from the very top is the whole point': goggles reflect the summit (use 2/2, later section)", trim=2.9)
photo(T("k05", "s", -0.2), "lhotse", "62", "'they have done it before... Lhotse': the face, slow push", ((1.05, 0, 1), (1.13, 0, -2)), grade="ice", haze=0.4,
      label="Lhotse")
punch(W("k06", "really nervous", off=-1.0), T("k06", "e", 0.6), "I was really nervous.", "Hilaree Nelson, after skiing Lhotse, 2018", "Row 62",
      base="Ep02-Punch-Nervous")
wef(T("k07", "s"), "k08", "63", "'That same year...' her, then the ropes clip (WEF); punchline on the words",
    punch="all by yourself", punch_word=W("k08", "all by yourself"))
flow(T("k09", "s"), "ANCHOR_BOOTS", "64", "'those ropes are right at her boots. Freshly laid. Anchored in the snow.' (use 2/2): the tied rope, the crampon beside it, 0.8x",
     trim=2.3, rate=0.8, hits=[(2.7, "anchor_crampon")])
flow(T("k12", "s"), "SKI_TIP_DROP", "64b", "'trading a lifeline for two metal edges': skis on the knife-edge, the drop on both sides (POV)", trim=0.3)
# v5.4 N1 'Below her skis, the ridge drops away on both sides.' + 'Morrison later wrote down what happened next':
# the two faceless ski mountaineers on the knife-edge, one placement across both lines (was the 8:14 use).
flow(T("k12a", "s", -0.3), "RIDGE_PAIR", "64c", "N1 'Below her skis, the ridge drops away on both sides' -> 'Morrison later wrote down what happened next': the two on the knife-edge, spindrift tearing off the crest (use 1/1)",
     rate=0.95, hits=[(0.0, "pair_cut"), (5.6, "pair_harness")])
SB = T("k14", "s")
flow(SB, "SKI_BINDING", "65", "'We quickly transitioned...' (use 2/2): 0.5x from 'from climbing to skiing'; the lever snaps down mid-quote (FL16 on it)", trim=0.4,
     ramp=[{"at": 0, "rate": 1.0}, {"at": r(W("k14", "from climbing to skiing", off=-0.3), SB), "rate": 0.5}], flt=1.5,
     hits=[(3.4, "binding2")])
punch(W("k14", "from climbing to skiing", off=-0.35), T("k14", "e", 0.4), "from climbing to skiing", "Jim Morrison", "Row 65 punchline",
      base="Ep02-Quote-Transitioned")
# ---- The fall (edit v3, script v5.4: the most intense passage) ---------------------------------------
# Real, dark-graded Manaslu imagery with falling snow and slow moves; minimal text (two of Morrison's phrases);
# the speck <= 2 s in total silence; no black longer than 1.3 s; slow dissolves between the images.
comp(T("k15", "s", -0.15), "Ep02-Quote-SkiedFirst", "66", "'I skied first... Hilaree followed…' typed over Manaslu's shadow from ~8,000 m (P02 use 2/2), dark; the music goes to a pad",
     over={"ground": "none", "scrim": 0.42, "lines": [{"text": "Hilaree followed…", "at": r(W("k15", "Hilaree followed"), T("k15", "s", -0.15))}]},
     under=("RM_P02_HIGH", ((1.06, 0, -2), (1.12, 0, -3)), "fall", 0.45))
SPK = T("k15", "e", 0.5)  # = sound G02: total silence from the speck's first frame (3 s HOLD)
hard(flow(SPK, "SPECK", "67", "CLIMAX: the speck, <= 2 s, total silence (used once; never in thumbnail/Shorts/end screen). AI plate SPECK2 (the vast face; no speck in either take), graded to the fall; the dot is drawn here; 'Reconstruction'",
          flt=0, trim=1.0, grade="fall"), "the speck: into total silence")
# Dot path on the SPECK2 plate (1920x1080, measured at clip 1.5-3.5 s; the camera drifts ~6 px/s left): down the
# sunlit snow face right of the summit ridge, from below the summit to the shoulder; 1.8 s, then gone.
ovl(SPK, T("f01", "s", -0.05), "Ep02-Speck-Overlay", "One small dark dot sliding with the snow for 1.8 s, then gone",
    {"appearAt": 0.6, "visibleSeconds": 1.8, "reconstruction": False, "previewPlate": False, "sizePx": 9, "color": "#06090D",
     "from": [1068, 300], "to": [1128, 468]})
real(T("f01", "s", -0.05), "RM_P25", "67b", "'Morrison said she triggered a small avalanche': Manaslu at first light (P25), drained to near-mono, slow push, falling snow",
     "", kb=((1.06, 0, 2), (1.14, 0, 0)), grade="fall", haze=0.6, nolabel=True)
real(T("f02", "s", -0.3), "RM_P10_B", "68", "'swept off her feet... down the south side': the high snow faces (P10 use 2/2), dark, slow push, spindrift; the punchline types over it",
     "", kb=((1.05, 1, 0), (1.13, -1, 1)), grade="fall", haze=0.7, nolabel=True)
ovl(W("f02", "swept off her feet", off=-0.7), T("f02", "e", 0.15), "Ep02-Text-SweptOff", "'swept off her feet' typed on the words, over the real image",
    {"ground": "none", "scrim": 0.38, "lines": [{"text": "swept off her feet", "at": 0.5}]})
black(T("f02", "e", 0.25), "PAUSE after 'south side… of the mountain': near-black, slow snow (1.2 s)", variant="snow")
real(T("f03", "s", -0.1), "RM_P05_FALL", "68b", "'He wrote that she fell over five thousand feet.': the massif above cloud from the air (P05), slow tilt down into the cloud",
     "", kb=((1.1, 0, -4), (1.16, 0, 4)), grade="fall", haze=0.5, nolabel=True)
# v5.4: Morrison's search sentence moved here from The search.
real(T("q02", "s", -0.3), "RM_FOG_PEAKS", "68c", "MOVED q02 'I did everything I could to locate her... hoped to find her alive': peaks in drifting fog (X07), dark",
     "", grade="fall", nolabel=True)
real(T("f03b", "s", 0.6), "RM_V01_BCCLOUD", "68d", "N2 'About fifteen minutes later, her expedition company gets the call.': base camp under a clouded glacier (V01, 2016); a faint radio in the sound",
     "", grade="fall")
flow(T("f04", "s", -0.9), "FACE_EMPTY", "69", "[LOW] 'Hilaree Nelson does not survive the fall.' The vast empty face, cloud pouring off the ridge (AI FACE_EMPTY1, use 1/1), graded to the fall, 0.85x; holds through HOLD 2 (no black)",
     rate=0.85, flt=0.8, grade="fall")
real(T("f05", "s", -0.1), "RM_TIMANG", "70", "'Only Morrison has given a full first-hand account': Manaslu from Timang, last light drained to grey (P26), slow push",
     "", kb=((1.04, 0, 1), (1.1, 0, -1)), grade="fall", haze=0.4, nolabel=True, xfade=1.2)
tags(T("f05", "s", 0.2), T("f06", "e"), [{"text": "Morrison's account", "small": "", "at": 0.3, "color": "mist"}], "Row 70")

# ---- 6. The same hour (hero) -------------------------------------------------
SH = T("h01", "s", -1.18)  # = sound STING2 / MUS7 start
chapter(SH, "The same hour")
dip(SH, "into the same hour (after the fall's END gap)", out=0.6, hold=0.15, inn=0.3)
# Permitted media (7 Nov): the real 26 Sep 2022 release (Mountaineer Sandip) follows the map on "another slope
# breaks" and carries "Here, between Camp 3 and Camp 4…"; ylu2MmB7BWc's empty slope and the sliding oxygen cylinder
# (Mount Everest 8848.86M) carry "More than thirteen people are swept away" (no people in either section).
SNDP = T("h02", "e", 0.25)
# v5.4: the spoken avalanche times are cut; the hero map now carries the time tag itself (h04 is gone, and with it
# the map's second, "built" appearance).
hard(comp(SH, "Ep02-Map-SameHour", "71", "HERO + STING: the split map, sweeping camera; each stick on its words; the avalanche-time tag (v5.4: not spoken) with the gap",
     over={"upper": {"label": "Hilaree Nelson", "sub": "late morning", "altText": "~8,150 m", "alt": 8150, "at": r(W("h01", "hers"), SH)},
           "lower": {"label": "Avalanche", "sub": "", "altText": "~7,000 m · Camp 3 to Camp 4", "alt": 7000,
                     "at": r(T("h02", "s"), SH)},
           "gapAt": r(W("h02", "more than a thousand"), SH), "tagAt": r(W("h02", "more than a thousand", off=0.2), SH),
           "persp": persp("hero", ((1.0, 0, 2), (1.1, 1, -1)))}), "split-map sting (dip)")
leak(SH + 0.4, 2.6, "ice", "right", 0.55, "the split-map sting")
real(SNDP, "PM_SANDIP", "72", "'…another slope breaks.' -> 'Here, between Camp 3 and Camp 4…': the 26 Sep 2022 release, filmed by Mountaineer Sandip (permitted 7 Nov; no people)",
     "", grade="ice")
tags(W("h03", "between Camp", off=-0.2), T("h03", "e", 0.5), [{"text": "C3 6,800 m → C4 7,450 m", "small": "", "at": 0.3, "color": "ice"}], "The slope's heights")
SR = T("h05", "s", -0.1)
real(SR, "PM_YLU_SLOPE", "73", "'More than thirteen people are swept away': the slope after the release, spindrift, an empty tent (ylu2MmB7BWc ~0:37-0:40, permitted 7 Nov)", "", grade="ice")
ovl(SR + 0.3, T("h07", "s", -0.6), "Ep02-Tags-Swept", "Row 74 tags")
real(T("h06", "s", -0.5), "PM_YLU_CYL", "73b", "'…swept away. The climbers nearby start digging': an oxygen cylinder slides down the slope, no people (ylu2MmB7BWc ~0:49-0:51, permitted 7 Nov)", "", grade="ice")
# v4: Gabriel Tarso's own camera (permission requested; inner picture of UOL's re-edit only, no UOL branding, frames
# checked 7 Nov): the dig begins, seen wide (UOL 0:19.0-0:21.0), then base camp under the names line (never over people).
DG = T("h07", "s", -0.6)
real(DG, "PD_TARSO", "74t", "'…start digging. One of them digs out…': the dig begins, seen wide (Tarso, UOL 0:19-0:21 inner picture; permission requested)", "", grade="ice")

ovl(max(W("h07", "digs out", off=-0.3), DG + 2.6), T("h08", "s", -0.1), "Ep02-LowerThird-Tarso", "Small names line (never over a visible person: starts after the Tarso dig shot)")
real(DG + 2.5, "PD_ALT7", "74c", "'One of them digs out the Sherpa…' (names line over it: no people) -> 'At base camp, the Kathmandu Post finds...': base camp in cloud that morning, 26 Sep 2022 (Purnima Shrestha, permission requested)", "",
     kb=((1.03, 0, 1), (1.09, 0, -1)), grade="ice")
real(T("h09", "s"), "RM_DEEP_SNOW", "74d", "'He talks about weight.'", "Deep fresh snow loading a slope, close (real)", label="Illustrative footage",
     bg="BG_V01_SERAC3")
D15 = T("h11", "s")
photo(D15, "iss010", "75", "'15 days' over the range from orbit, darker (use 1/1)", ((1.25, 4, -2), (1.32, 5, -2)), grade="night")
real(T("h12", "s", -0.3), "PRS_CAMP_SNOW", "75b", "'The area was covered in at least five to six feet of snow…': a high camp on Manaslu buried in snow, Sept 2022 (Pasang Rinzee Sherpa's reel, pending)", "", grade="ice")
# (v3 tried a Camp 2 shot on h12: a man stands in it, under Yukta Gurung's quote: it would read as him. Not used.)
punch(W("h11", "fifteen days|15 days", off=-0.35), T("h12", "e", 0.45), "15 days", "Yukta Gurung, quoted in the Kathmandu Post, 27 Sep 2022",
      "Row 75 punchline (no link drawn to the rope-fixing leader)", base="Ep02-Punch-15Days")

# ---- Anup Rai ----------------------------------------------------------------
AN = T("a01", "s", -0.6)
chapter(AN, "Anup Rai")
comp(AN, "Ep02-Card-AnupRai", "76", "Anup Rai: name on his name, 34 (33), Sankhuwasabha on the words; his own face beside the card (ExplorersWeb 'File image of Anup Rai. Photo: Abiral Rai'; controlled set #8, B&W)",
     under=("PP_ANUP", ((1.0, 0, 0), (1.04, 0, -1)), "bw", 0, "right"),
     over={"ground": "none", "scrim": 0.25, "nameAt": r(W("a01", "Anup Rai"), AN),
           "lines": [{"text": "34", "small": "(some reports: 33)", "at": r(W("a02", "thirty-four|34"), AN)},
                     {"text": "Sankhuwasabha, eastern Nepal", "at": r(W("a02", "Sankhuwasabha"), AN)}]})
EV = T("a03", "s", -0.1)
real(EV, "PP_B03", "76b", "'he stood on top of Everest, for the fourth time': Anup Rai with Montanari and Lanfri, spring 2022 (B03; which man is Anup is [VERIFY], so no name card, the source's caption instead)", "",
     kb=((1.03, 0, 0), (1.08, 0, -1)), grade="bw")
tags(W("a03", "Everest", off=-0.2), T("a03", "e", 0.5), [{"text": "Everest · 13 May 2022", "small": "his 4th summit", "at": 0.3, "color": "ice"}], "HDB-checked")
# 7 Nov: was the Samdo star-trail still again (a near-identical dark still). Not a face: any unnamed Nepali man here would
# read as Anup Rai. A hand with prayer beads on the Manaslu circuit, 24 Sep 2022 (P09).
real(T("a04", "s"), "RM_P09", "77", "'the smiling Buddha': a hand with prayer beads, Manaslu circuit, Sep 2022 (P09; no face)", "",
     kb=((1.05, 0, 0), (1.11, 0, -1)), grade="warm")
punch(W("a04", "smiling Buddha", off=-0.4), T("a04", "e", 1.0), "the smiling Buddha", "Jost Kobusch, climber, on Anup Rai", "Row 77",
      base="Ep02-Punch-SmilingBuddha")
# Permitted 7 Nov: Pasang Rinzee Sherpa's 26-27 Sep helicopter clips (IG stories, no file yet): placeholder over the V12 helicopter.
# v4: Pasang Rinzee Sherpa's permitted helicopter clips have no file yet: a helicopter in cloud on Manaslu, 2022 (Heli Everest /
# Tashi Sherpa photo, permission requested) holds the slot; swap in his clip when it arrives.
real(T("a05", "s"), "PRS_HELI_A2", "78", "'Helicopters are close… Three of them… But the weather will not clear': rescuers in red by a helicopter in the rotor wash and whiteout (Pasang Rinzee Sherpa, permitted; reel 26.0-33.0 s; v5 larger, lifted)", "")
real(T("a08", "s"), "PRS_HELI_B2", "78b", "'One helicopter tries to land at base camp. It cannot.': the helicopter lifts away into the whiteout (reel 33.0-37.5 s)", "")
KP = T("a10", "s")
comp(KP, "Ep02-News-Kantipur", "79", "Kantipur, rebuilt: the Nepali line, then 'Anup is unconscious.' on its spoken words",
     over={"enAt": r(T("a11", "s"), KP), "secondAt": 99})
signal(T("a11", "s", -0.6), 0.55, 0.3, "radio motif: the hard crackle into 'Anup is unconscious.' (sound RC01)")
hard(black(T("a13", "s", -0.1), "'Anup Rai dies on the mountain.' near-black, slow snow (<= 2 s)", variant="snow"), "his death: into near-black")
photo(T("a13", "s", 1.9), "range", "79b", "The Everest Chronicle's report over the range at dusk, dark (use 1/2)", ((1.08, 0, 0), (1.14, -1, -1)), grade="night")
# v5.4: 'That is a newspaper's report, not an official finding.' is no longer spoken: it is the card's note.
ovl(W("a14", "died due to", off=-0.35), T("a14", "e", 0.6), "Ep02-Punch-LostInPress", "Verbatim from S25; v5.4 on-screen tag 'newspaper report, not an official finding'",
    {"lines": [{"text": "died due to lack of timely rescue", "at": 0.35}], "attribution": "Everest Chronicle", "attributionAt": 0.9,
     "note": "newspaper report, not an official finding", "noteAt": 1.6})
comp(T("a16", "s", -0.1), "Ep02-Stat-345", "80", "$345 a month on ink", over={"ground": "ink"})
RET = T("a17", "s", -0.1)
comp(RET, "Ep02-Map-SameHour-Return", "81", "The split map returns (a third framing, from higher and further north-east): 'probably within about an hour'; 'Lost in the press' lands over it",
     over={"closingAt": r(W("a17", "probably within"), RET), "persp": persp("return", ((1.08, -2, 0), (1.13, -1, -1)))})
punch(W("a19", "Lost in the press", off=-0.35), T("a19", "e", 0.9), "Lost in the press", "Alan Arnette, 28 Sep 2022", "Row 81 punchline (darker scrim: one focal point over the map)",
      base="Ep02-Punch-LostInPress", scrim=0.78)
real(T("a19", "e", 0.9), "RM_TRACKS", "81b", "'Many people who hear this story ask one question first.'", "Ski tracks down a steep high face (illustrative)",
     label="Illustrative footage")
comp(T("z02", "s", -0.2), "Ep02-Text-WhySki", "82", "'Why would an expert ski a slope like that at all?' -> mid-roll",
     over={"lines": [{"text": "Why ski a slope like that?", "at": 0.4}]})
MR2 = T("z02", "e", 0.6)
hard(black(MR2, "MID-ROLL 2: black", row="MR2"), "mid-roll")
MIDROLLS.append((MR2, "after 'Why would an expert ski a slope like that at all?' (restart answers at once)"))

# ---- Lens break 2 (paper) ----------------------------------------------------
L2 = T("z02", "e", 1.1)  # v5.5: n01 is cut; the ad black holds 0.5 s, then the notebook slides in over it
chapter(L2, "Why ski that?")
s_ = comp(L2, "Ep02-Lens2-Title", "83", "THE LENS opens after the ad: the page slides in over black (page sound); research label once",
          over={"kicker": "The Lens"}, xfade=0.8)
s_["enter"] = "page"
EX = T("n03", "s", 1.5)
comp(EX, "Ep02-Lens2-Experience", "84", "Success rises with experience (on n04), death risk flat (on n05)",
     over={"leftAt": r(W("n03", "forty years|40 years", off=0.8), EX), "rightAt": r(W("n05", "no more"), EX), "footnoteAt": 99})
real(T("n06", "s"), "RM_HARDER", "84b", "'they may choose harder goals'", "A steep, harder face in moving cloud (illustrative)", label="Illustrative footage")
# v3: was a hard cut from the moving face into this card (old 13:31); now a slow dissolve on 'allowed me'.
HO = W("n07", "allowed me", off=-0.5)
comp(HO, "Ep02-Punch-HarderObjectives", "85", "Her 2019 words, on ink; dissolves in from the face",
     over={"ground": "ink", "lines": [{"text": "deeper into harder objectives", "at": r(W("n07", "harder objectives", off=-1.0), HO)}]}, xfade=0.9)
creator(T("n08", "s"), "F2", "86", "'it left out the hired high-altitude workers': loads packed, hands only (own footage F2)",
        "Loads strapped and weighed in a Kathmandu agency street, hands only", bg="BG_P21")
real(T("n10", "s"), "RM_RIDGE_CLOUD", "86b", "'Skill is real, and it makes hard things possible.'", "A high ridge in moving cloud (illustrative)")
LENS2_OUT = T("q03a", "s", -0.6)
s_ = comp(T("n11", "s", -0.2), "Ep02-Lens2-Experience", "86c", "'So the line of too much keeps moving.' the chart returns built; THE LENS closes (page slides away, page sound reversed) onto Samdo",
          over={"leftAt": 0.0, "rightAt": 0.0, "footnoteAt": 99}, offset=30.0, xfade=0.5)
s_["exitPage"] = 0.8

# ---- The search --------------------------------------------------------------
QS = T("q03a", "s", -0.6)
chapter(QS, "The search")
real(QS, "RM_SAMDO_2022", "87", "'He skied down to base camp': Samdo below Manaslu the next morning (real, dated)", "Samdo village, 27 Sep 2022")
RS = T("q03b", "s", -0.2)
comp(RS, "Ep02-Route-Search", "88", "Route: the broken slope, their Sherpa team stuck above it (on 'waited at Camp Four')",
     over={"notes": [{"camp": "c4", "text": "Their Sherpa team, stuck above it", "small": "", "at": r(W("q03b", "waited at Camp"), RS)}]})
signal(T("q03b", "s", -0.6), 0.3, 0.25, "radio motif: the search transmissions come closer (sound RT02)")
# v5.4: the spoken list is cut; the three first reports appear one at a time on 'did not agree'.
FR = T("q03b", "e", 0.25)
HF = W("q08", "flew", off=0.25)
comp(FR, "Ep02-Accounts-FirstReports", "89", "First reports, one at a time on 'And the first reports did not agree.' (v5.4: not spoken), none crossed out",
     over={"items": [{"title": "a crevasse", "sub": "Himalayan Times", "at": r(T("q04", "s", 0.1), FR), "icon": "none"},
                     {"title": "a ski that “skidded off”", "sub": "her operator", "at": r(T("q04", "s", 0.9), FR), "icon": "none"},
                     {"title": "a small avalanche", "sub": "Jim Morrison", "at": r(T("q04", "s", 1.7), FR), "icon": "none"}]})
real(HF, "PRS_HELI_C2", "90", "'a pilot flew Morrison and a Sherpa search team high onto the mountain': flying above the cloud (Pasang Rinzee Sherpa's reel 37.5-42.0 s, permitted; not that flight: caption says rescue flight)", "")
ovl(HF + 0.2, T("q09", "s", -0.2), "Ep02-LowerThird-SearchFlight", "Names in small type (not over a person)")
SF = T("q09", "s", -0.2)
# 7 Nov: was the terrain render again; now the upper Manaslu valley photographed on 28 September 2022, the day
# she was found (P08). Nothing of the recovery.
real(SF, "RM_P08", "90b", "'They found her.' The upper Manaslu valley, 28 Sep 2022 (P08; a trekker far off, no name card)", "",
     kb=((1.04, 0, 0), (1.08, 0, -1)), grade="dusk")
creator(T("q10", "s"), "F3", "91", "'cremated at Swayambhunath, here in Kathmandu' (own footage F3/F4; nothing of a cremation)",
        "Swayambhunath: the stupa wide at first light, prayer wheels, butter lamps", bg="BG_P24")

# ---- What changed ----------------------------------------------------------
WC = T("w01", "s")
chapter(WC, "What changed")
# v3: 'But the mountain was not finished': the seracs (V01) before his card, so the card lands on 'another avalanche'.
real(WC - 0.1, "BG_V01_SERAC2", "92a", "'But the mountain was not finished': seracs under a blue sky, Manaslu 2016 (V01)", "", grade="ice")
DC = W("w01", "another avalanche", off=-0.3)
comp(DC, "Ep02-Card-DawaChhiring", "92", "2 Oct: Dawa Chhiring Sherpa, on his name; his own photo (B04, B&W) on the right, so the name sits beside him",
     under=("PP_B04", ((1.0, 0, 0), (1.04, 0, -1)), "bw", 0, "right"),
     over={"ground": "none", "scrim": 0.25, "nameAt": r(W("w01", "Dawa Chhiring"), DC), "lines": [{"text": "Avalanche between Camp 1 and Camp 2", "at": r(W("w01", "between Camp One|between Camp 1"), DC)}]})
creator(T("w03", "s", 1.0), "F7", "94", "'Lalita Rai told...' eastern hills or a quiet lane at dusk, no faces (own footage F7)",
        "Eastern-hills terraces at dusk, or a quiet Kathmandu lane; no faces, no houses", bg="BG_V08_ROAD")
punch(W("w04", "my life is broken", off=-0.4), T("w08b", "s", -0.2), "…my life is broken.", "Lalita Rai, Anup Rai's widow · Thomson Reuters Foundation, Feb 2023",
      "Row 94 punchline", base="Ep02-Punch-LifeBroken")
real(T("w08b", "s", -0.15), "F8", "95", "N3 'Pur Bahadur Yukta Gurung, from Laprak, kept climbing.': Laprak village, Gorkha (P14)",
     "Laprak village, Gorkha", source="creator")
# 7 Nov: the Broad Peak placeholder gives way to the man himself (B05: Elite Exped's photo of him on a summit
# ridge, cropped to face and rope; their flag's logo kept out as far as the crop allows). v3: holds through 'He was thirty-seven.'
real(T("w09", "s", -0.1), "PP_B05", "95c", "'he died in an avalanche on Broad Peak in Pakistan... He was thirty-seven.': Yukta Gurung on a summit ridge (B05, B&W, contained)", "",
     kb=((1.0, 0, 0), (1.06, 0, -1)), grade="bw", portrait="center")
C26 = T("w12", "s", -0.1)
comp(C26, "Ep02-Card-2026", "97", "N4 'In September 2026, two climbers died in an avalanche at Camp 3': the two names on screen (not spoken)",
     over={"lines": [{"text": "Dhruba Jyoti Guha", "at": r(W("w12", "two climbers"), C26), "size": 80},
                     {"text": "Fursemba Sherpa", "at": r(W("w12", "two climbers", off=0.8), C26), "size": 80}]})
CR = W("w13", "closed", off=-0.6)
real(CR, "RM_CROWD", "97a", "'the outfitters closed the season, and 493 permit holders went home': base camp (V06, 2023)", "")
tags(CR + 0.3, T("w13", "e", 0.5), [{"text": "Season closed", "small": "493 permit holders sent home", "at": 0.3, "color": "ice"}], "September 2026")
# 7 Nov: RM_CROWD (V06) looked the same as the 4:25 base-camp shot; now base camp at dusk (V02, 2016).
real(T("w14", "s"), "RM_BC_DUSK", "97b", "'Four years earlier, the season had gone on.' Manaslu base camp at dusk, 2016 (V02)", "")

# ---- 7. Close ----------------------------------------------------------------
CL = T("x01", "s")
chapter(CL, "What would you have done?")
wef(CL, "wide", "98a", "'Hilaree Nelson knew how to walk away from a mountain': her, silent and distant on stage (later in the wide clip)", push=1.06)
SHOTS[-1]["_trim_override"] = 4.0
comp(T("x03", "s", -0.2), "Ep02-Route-Pause", "98b", "'She did it on Manaslu on the 22nd': the pause marker, built", offset=3.4)
creator(T("x04", "s"), "F5", "98c", "'if you don't go up for the right reasons...': prayer flags in wind (own footage F5)", "Prayer flags in wind against the hills",
        bg="BG_V01_FLAGS2")
# v5 brand signature, "the Rewind": 'So forget how you know this morning ends.' The key shots run backwards (tape
# rewind / radio wind-back sound), landing on Camp 3 at dawn.
RW = T("x05", "s", -0.15)
hard(real(RW, "RW_REWIND", "98r", "THE REWIND: 'So forget how you know this morning ends.' empty face -> speck plate -> two skiers -> near the top -> the fixers' night crest, all backwards (3.5 s)", "", nolabel=True),
     "the Rewind")
hard(flow(T("x06", "s", -0.15), "SNOW_TENTS", "98", "'Put yourself at Camp Three on the twenty-sixth of September': Camp 3, tents under snow (use 2/2; the Rewind lands here)", zoom=1.1, trim=1.5),
     "the Rewind lands")
FD = T("x07", "s", -0.2)
comp(FD, "Ep02-Timeline-FourDays", "98d", "'Four days ago... too dangerous': the four days drawn",
     over={"events": [{"pos": 2 / 6, "lane": 1, "text": "“too dangerous”: she turns back", "at": r(W("x07", "too dangerous", off=-0.6), FD), "accent": True},
                      {"pos": 1, "lane": 1, "text": "the same slope, again", "at": r(T("x07", "e", -0.3), FD), "accent": True}],
           "span": {"from": 2 / 6, "to": 1, "label": "four days", "at": 0.4}})
real(T("x09", "s"), "PD_WSHERPAS", "98e", "'Fresh ropes are fixed to the top. Almost every other team is climbing.': climbers on the fixed ropes, Sept 2022 (World Sherpas, permission requested)", "",
     kb=((1.0, 0, 0), (1.05, 0, -1)), grade="ice")
flow(T("x11", "s", -0.1), "ANCHOR_BOOTS", "98f", "'Your skis are strapped to your pack.': POV, boots and crampons by the anchor, the ice axe (use 2/2, later section)", trim=4.6)
flow(T("x12", "s", -0.2), "TURNBACK_FOG", "99", "'You can walk away. Or you can go back up.' (take 1, the B take: two climbers hesitate on the rope in fog)", trim=1.5)
QQ = T("x14", "s", -0.15)
hard(comp(QQ, "Ep02-Text-Question", "100", "'What would you have done?' then the comment prompt in the 3 s of wind",
     over={"lines": [{"text": "What would you have done?", "at": 0.3}], "noteAt": r(T("x14", "e", 0.9), QQ)}), "the question")
# v5.5: 'Next on Decision Altitude: another decision that decided everything.' (no Trishuli teaser).
real(T("e01", "s"), "RM_NEXT", "101", "'Next on Decision Altitude: another decision that decided everything.': drone over Lobuche, Nepal (Pexels X06)",
     "", bg="BG_X06_DRONE")
ovl(W("e02", "Subscribe", off=-0.5), T("e02", "e", 0.8), "Ep02-SubscribeTag", "Closing subscribe tag (channel line)")
ME = T("o01", "s")
chapter(ME, "Remembering")
# v5.4 memorial: each name over that person's own photo, B&W, one at a time (Anup Rai over Manaslu country: which man is
# he in B03 is still [VERIFY]); then the three names together with the people who helped; her last words; a slow
# dissolve to the ridge at dusk. No black screen.
real(ME - 0.1, "RM_P06", "102a", "'Before we leave Manaslu, there is one last thing worth remembering.' Manaslu at dawn (P06 use 2/2), B&W like the memorial", "",
     kb=((1.04, 0, 0), (1.09, 0, -1)), grade="bw", haze=0.3, nolabel=True, xfade=1.0)


def memorial_name(t0, t1, name, note):
    # the large lower third (it is that person's own photo; for Anup Rai the picture is a place, not a person)
    ovl(t0, t1, "Ep02-LowerThird-WEF", note, {"name": name, "role": "", "size": "large"})


real(T("o02", "s", -0.1), "PP_B01", "102b", "'Three people lost their lives... Hilaree Nelson.' her own photo by a mani wall (B01 use 2/2), B&W, slow push", "",
     kb=((1.02, 0, 0), (1.09, -1, -1)), grade="bw", nolabel=True, xfade=1.0)
memorial_name(T("o03", "s", -0.3), T("o04", "s", -0.85), "Hilaree Nelson", "Memorial name 1, over her photo")
# v4: his own face (Abiral Rai's file image, captioned as him by ExplorersWeb), not B03 (identity there still [VERIFY]).
real(T("o04", "s", -0.8), "PP_ANUP", "102c", "'Anup Rai.' over his own photo (Abiral Rai's file image; use 2/2), B&W, contained", "",
     kb=((1.0, 0, 0), (1.05, 0, -1)), grade="bw", portrait="center", nolabel=True, xfade=0.8)
memorial_name(T("o04", "s", -0.3), T("o05", "s", -0.15), "Anup Rai", "Memorial name 2, over his own photo")
real(T("o05", "s", -0.1), "PP_B04", "102d", "'Dawa Chhiring Sherpa.' his own photo (B04 use 2/2), B&W, contained", "",
     kb=((1.0, 0, 0), (1.05, 0, -1)), grade="bw", portrait="center", nolabel=True, xfade=0.8)
memorial_name(T("o05", "s", -0.2), T("o06", "s", 0.6), "Dawa Chhiring Sherpa", "Memorial name 3, over his photo")
MN = T("o06", "s", 0.6)
comp(MN, "Ep02-Memorial", "102", "The three names together (>= 3 s), then the people who helped on 'Alongside them…'",
     over={"nameAt": [0.3, 0.6, 0.9], "closingAt": r(W("o06", "Nepali workers", off=-0.2), MN)}, xfade=1.0)
wef(T("o09", "s", -0.3), "o09a", "104", "Her last words, first piece: her face (black and white)")
JOIN = T("o09", "s") + 2.267
flow(JOIN, "RIDGE_DUSK", "105", "Second piece of her words over the empty ridge at dusk (AI RIDGE_DUSK): a SLOW dissolve on the hidden WEF join; HOLD 4",
     ramp=[{"at": 0, "rate": 0.8}], flt=1.0, xfade=1.6)
punch(W("o09", "fine line", off=-0.5), T("o09", "e", 1.5), "a very fine line…", "Hilaree Nelson, 2018", "Row 104 punchline (the '…' marks the cut)",
      base="Ep02-Punch-FineLine")
leak(JOIN + 1.0, 6.0, "warm", "left", 0.4, "the last light")
LAST = T("o09", "e", 4.5)
END_FROM = LAST
_shot("endscreen", END_FROM, "—", "End screen, neutral channel layout (v5.5: no next-episode teaser)",
      props={"brand": "DECISION ALTITUDE", "leftLabel": "Watch next", "rightLabel": "Recommended for you",
             "rightTitle": "", "showGuides": False},
      teaserDesc="", teaserFrom=0.0, teaserSeconds=0.0, noTeaser=True)
dip(END_FROM, "fade to the end screen", out=1.2, hold=0.1, inn=0.6)

REVIEW = False

# ===========================================================================
# Resolve: contiguous shots, props with real durations, ids
# ===========================================================================
SHOTS.sort(key=lambda s: s["start"])
for i, s in enumerate(SHOTS):
    s["id"] = f"s{i + 1:03d}"
    s["end"] = round(SHOTS[i + 1]["start"], 3) if i + 1 < len(SHOTS) else round(END_FROM + END_SCREEN, 3)
    s["seconds"] = round(s["end"] - s["start"], 3)
PROGRAMME_END = round(END_FROM + END_SCREEN, 3)
problems_pre: list[str] = []

# ---- Transitions (edit v3, creator 7 Nov): dissolves by default, hard cuts only where marked hard() --------------
FALL_A, FALL_B = SPK, SH  # the fall: slower dissolves


def is_video(s):
    return s["kind"] in ("flow", "wef") or (s["kind"] == "media" and (s.get("isVideo") or (s.get("bg") or {}).get("isVideo")))


for prev, s in zip(SHOTS, SHOTS[1:]):
    if s.get("xfade") is not None or s.get("cut") or s["kind"] == "endscreen" or prev["kind"] == "endscreen":
        continue
    if prev.get("exitPage"):
        continue  # v5: the Lens page slides away over this shot (no dissolve)
    if s["kind"] == "black" and s.get("variant", "black") == "black":
        continue
    if prev["kind"] == "black" and prev.get("variant", "black") == "black":
        continue
    x = 0.5 if "comp" in (s["kind"], prev["kind"]) or "black" in (s["kind"], prev["kind"]) else 0.6
    if FALL_A < s["start"] < FALL_B:
        x = 0.9
    x = min(x, round(prev["seconds"] * 0.35, 2), round(s["seconds"] * 0.35, 2))
    if x >= 0.3:
        s["xfade"] = x
for prev, s in zip(SHOTS, SHOTS[1:]):
    if s.get("xfade"):
        prev["_tail"] = s["xfade"]

for s in SHOTS:
    if s["kind"] == "comp":
        s["compSeconds"] = round(s["seconds"] * s["rate"] + s["offset"], 3)
        s["props"] = props_of(s["composition"], s.pop("_over"), s["compSeconds"])
    elif s["kind"] == "wef":
        clip = s.pop("_wef")
        handle = WEF_HANDLE[clip]
        if clip in WEF_SYNC:
            line_id, K = WEF_SYNC[clip]
            src = (s["start"] - T(line_id)) + K
        else:
            src = handle + 1.5 + s.pop("_trim_override", 0.0)  # +1.5: past the intro's wipe
        s.pop("_trim_override", None)
        s["trim"] = round(src - handle, 3)
        pt = s.pop("_punch_t")
        if pt is not None:
            s["punchAt"] = round(pt - s["start"] - 0.25, 3)
    elif s["kind"] == "flow":
        segs = s.get("ramp") or [{"at": 0, "rate": 1.0}]
        used = 0.0
        for j, g in enumerate(segs):
            nxt = segs[j + 1]["at"] if j + 1 < len(segs) else s["seconds"]
            used += (nxt - g["at"]) * g["rate"]
        s["sourceSeconds"] = round(used + s["trim"] + s.get("_tail", 0.0) * segs[-1]["rate"], 2)
    if s["kind"] == "media" and s.get("_srcSecs"):
        avail = s.pop("_srcSecs") - s.get("trim", 0.0)
        s["rate"] = round(max(0.6, min(1.0, avail / s["seconds"])), 3)
        if avail / s["seconds"] < (0.7 if s.get("standin") else 0.8):
            problems_pre.append(f"{s['id']} {s['key']} slowed to {s['rate']} (clip {avail:.1f} s for {s['seconds']:.1f} s)")
    s.pop("_srcSecs", None)
    s.pop("_trim_override", None)
    s.pop("_tail", None)
    if s.get("bg"):
        secs = s["bg"].pop("_srcSecs", None)
        if secs:
            s["bg"]["rate"] = round(max(0.5, min(1.0, secs / s["seconds"])), 3)

# A dissolve lengthens the shot before it: keep AI clips inside their 8 s (shorten that dissolve, never below 0.3 s).
for i, s in enumerate(SHOTS[:-1]):
    nx = SHOTS[i + 1]
    if s["kind"] == "flow" and s["sourceSeconds"] > 8.05 and nx.get("xfade"):
        rate_last = (s.get("ramp") or [{"rate": 1.0}])[-1]["rate"]
        over = s["sourceSeconds"] - 8.0
        newx = round(nx["xfade"] - over / rate_last, 2)
        if newx >= 0.3:
            s["sourceSeconds"] = round(s["sourceSeconds"] - (nx["xfade"] - newx) * rate_last, 2)
            nx["xfade"] = newx
    if s["kind"] == "flow" and s["sourceSeconds"] > 8.05:
        # still too long: play it a touch slower (<= 6 %), so the dissolve keeps its length
        k = (8.0 - s["trim"]) / (s["sourceSeconds"] - s["trim"])
        if k >= 0.94:
            s["ramp"] = [{**g, "rate": round(g["rate"] * k, 3)} for g in (s.get("ramp") or [{"at": 0, "rate": 1.0}])]
            s["sourceSeconds"] = 8.0
# v4: picture-synced sound. Each hit (a moment of an AI clip) becomes a programme time in the EDL; cues.py reads them.
HITS: dict[str, float] = {}
for s in SHOTS:
    hs = s.pop("_hits", None)
    if s["kind"] != "flow" or not hs:
        continue
    segs = s.get("ramp") or [{"at": 0, "rate": 1.0}]
    out = []
    for clip_s, name in hs:
        need = clip_s - s["trim"]
        t, used = None, 0.0
        for j, g in enumerate(segs):
            nxt = segs[j + 1]["at"] if j + 1 < len(segs) else s["seconds"] + 2.0
            seg = (nxt - g["at"]) * g["rate"]
            if used + seg >= need - 1e-9:
                t = g["at"] + (need - used) / g["rate"]
                break
            used += seg
        if t is None or t < -0.01 or t > s["seconds"] + 0.01:
            problems_pre.append(f"{s['id']} AI {s['clip']}: hit {name} at clip {clip_s} s is outside the shot")
            continue
        HITS[name] = round(s["start"] + t, 3)
        out.append({"name": name, "clip": clip_s, "t": HITS[name]})
    s["hits"] = out
# v5: picture marks for the new brand sounds (page turn in / reversed out; the Rewind).
for s in SHOTS:
    if s.get("enter") == "page":
        HITS[f"lens_in_{'1' if s['start'] < 600 else '2'}"] = s["start"]
    if s.get("exitPage"):
        HITS[f"lens_out_{'1' if s['start'] < 600 else '2'}"] = s["end"]
    if s["row"] == "98r":
        HITS["rewind"] = s["start"]
        HITS["rewind_land"] = s["end"]
OVERLAYS.sort(key=lambda o: o["start"])
for i, o in enumerate(OVERLAYS):
    o["id"] = f"o{i + 1:03d}"
    o["props"] = props_of(o["composition"], o.pop("_over"), o["end"] - o["start"] + o["offset"])

edl = {"episode": "02-manaslu-2022", "fps": FPS, "narrationEnd": NARRATION_END, "endScreenSeconds": END_SCREEN,
       "programmeEnd": PROGRAMME_END, "shots": SHOTS, "overlays": OVERLAYS, "dips": DIPS, "signals": SIGNALS, "leaks": LEAKS,
       "chapters": [{"t": t, "title": n} for t, n in CHAPTERS], "hits": HITS,
       "midrolls": [{"t": t, "why": w} for t, w in MIDROLLS]}
if REVIEW:
    edl["review"] = True
(HERE / ("edl_review.json" if REVIEW else "edl.json")).write_text(json.dumps(edl, indent=1, ensure_ascii=False) + "\n")


# ===========================================================================
# Chapters, table, audit
# ===========================================================================
def mmss(t: float) -> str:
    t = max(0.0, t)
    return f"{int(t // 60)}:{int(t % 60):02d}"


ch = sorted(CHAPTERS)
for (a, _), (b, n) in zip(ch, ch[1:]):
    if b - a < 10:
        raise SystemExit(f"chapters closer than 10 s: {n}")
if not REVIEW:
    (HERE / "chapters.txt").write_text("\n".join(f"{mmss(t)} {n}" for t, n in ch) + "\n")


def src_of(s):
    k = s["kind"]
    if k == "comp":
        return s["composition"]
    if k == "photo":
        return f"still {s['photo']}"
    if k == "flow":
        return f"AI {s['clip']}" + ("" if s.get("file") else " (placeholder)")
    if k == "wef":
        return f"WEF {Path(s['src']).stem.replace('wef_', '')}"
    if k == "media":
        if s.get("file"):
            return f"REAL {s.get('realId')} ({s['key']})"
        return f"{'REAL' if s['source'] == 'real' else 'CREATOR'} {s['key']} (placeholder)"
    return k


rows = ["# Episode 02 edit decision list, v4 (generated by build_edl_v4.py; do not edit)", "",
        f"Programme {mmss(PROGRAMME_END)} ({PROGRAMME_END:.2f} s): narration ends {NARRATION_END:.2f} s, end screen from {END_FROM:.2f} s.",
        "Mid-rolls: " + "; ".join(f"{mmss(t)} ({t:.2f} s) {w}" for t, w in MIDROLLS), "",
        "| # | Start | End | Len | Row | Source | Note |", "| --- | --- | --- | --- | --- | --- | --- |"]
for s in SHOTS:
    rows.append(f"| {s['id']} | {mmss(s['start'])} ({s['start']:.2f}) | {s['end']:.2f} | {s['seconds']:.1f} | {s['row']} | {src_of(s)} | {s['note']} |")
rows += ["", "## Overlays", "", "| # | Start | End | Composition | Note |", "| --- | --- | --- | --- | --- |"]
for o in OVERLAYS:
    rows.append(f"| {o['id']} | {mmss(o['start'])} ({o['start']:.2f}) | {o['end']:.2f} | {o['composition']} | {o['note']} |")
rows += ["", "## Signal drops, light leaks, dips", ""]
rows += [f"- signal {mmss(g['at'])} ({g['at']:.2f}) {g['dur']} s, strength {g['strength']}: {g['reason']}" for g in SIGNALS]
rows += [f"- leak {mmss(g['at'])} ({g['at']:.2f}) {g['dur']} s, {g['color']}: {g['reason']}" for g in LEAKS]
rows += [f"- dip {mmss(g['at'])} ({g['at']:.2f}): {g['reason']}" for g in DIPS]

# ---- audit ----
problems: list[str] = list(problems_pre)
uses: dict[str, list[float]] = {}
vids: dict[str, list[tuple[float, str]]] = {}
for s in SHOTS:
    if s["kind"] == "photo":
        uses.setdefault(f"still {PHOTO_SRC[s['photo']]}", []).append(s["start"])
    if s["kind"] == "flow":
        uses.setdefault(f"AI {s['clip']}", []).append(s["start"])
    if s["kind"] == "media" and s.get("file"):
        if s.get("isVideo"):
            vids.setdefault(s["realId"], []).append((s["start"], s["key"]))
        else:
            uses.setdefault(f"still {s['realId']}", []).append(s["start"])
    for b in (s.get("bg"), s.get("under")):
        if b:
            if b.get("isVideo"):
                vids.setdefault(b["srcId"], []).append((s["start"], Path(b["file"]).stem + " (placeholder underlay)"))
            else:
                uses.setdefault(f"still {b['srcId']}", []).append(s["start"])
# A real video's different sections are different pictures; the same section (same key) is a repeat:
# at most twice and never within 90 s (playbook stills rule applied to clips).
secs_used: dict[str, list[float]] = {}
for k, ts in vids.items():
    for t, key in ts:
        secs_used.setdefault(key, []).append(t)
for key, ts in secs_used.items():
    ts.sort()
    if len(ts) > 2:
        problems.append(f"clip {key} used {len(ts)} times")
    for a, b in zip(ts, ts[1:]):
        if b - a < 90:
            problems.append(f"clip {key} repeats after {b - a:.0f} s (< 90)")
for k, ts in uses.items():
    if len(ts) > 2:
        problems.append(f"{k} used {len(ts)} times")
    if k.startswith("still") and len(ts) == 2 and ts[1] - ts[0] < 90:
        problems.append(f"{k} reused after {ts[1] - ts[0]:.0f} s (< 90)")
spk = [s for s in SHOTS if s["kind"] == "flow" and s["clip"] == "SPECK"]
if len(spk) != 1:
    problems.append("SPECK must be used exactly once")
ai_time = sum(s["seconds"] for s in SHOTS if s["kind"] == "flow")
clips = sorted({s["clip"] for s in SHOTS if s["kind"] == "flow"})
for s in SHOTS:
    if s["kind"] == "flow" and s["sourceSeconds"] > 8.05:
        problems.append(f"{s['id']} AI {s['clip']} needs {s['sourceSeconds']} s of an 8 s clip")
    if s["kind"] == "black" and s["seconds"] > 2.05 and s["row"] not in ("MR1", "MR2"):
        problems.append(f"{s['id']} black for {s['seconds']:.1f} s (> 2)")
    if s["seconds"] < 0.25 and s["kind"] != "black":
        problems.append(f"{s['id']} is only {s['seconds']} s")
# v3: transitions and short shots (creator 7 Nov: no glitch-fast cuts, no unmotivated hard cut between two clips).
for prev, s in zip(SHOTS, SHOTS[1:]):
    if is_video(prev) and is_video(s) and not s.get("xfade") and not s.get("cut"):
        problems.append(f"{s['id']} hard cut between two video clips at {mmss(s['start'])} ({prev['id']} -> {s['id']}) without a reason")
    if s["seconds"] < 2.5 and s["kind"] not in ("black", "endscreen") and not s.get("cut") and s["row"] not in ("67",):
        problems.append(f"{s['id']} only {s['seconds']:.1f} s at {mmss(s['start'])} (< 2.5 s, unmotivated)")
# Pacing per narration section: new pictures per minute (each shot = one picture; overlays not counted).
SECTIONS: list[tuple[str, float]] = []
for row in TL.values():
    if not SECTIONS or SECTIONS[-1][0] != row["section"]:
        SECTIONS.append((row["section"], float(row["start"])))
PACE = []
for k, (name, a) in enumerate(SECTIONS):
    b = SECTIONS[k + 1][1] if k + 1 < len(SECTIONS) else END_FROM
    n = [x for x in SHOTS if a - 0.8 <= x["start"] < b - 0.8 and x["kind"] != "black"]
    lens = sorted(x["seconds"] for x in n)
    PACE.append((name, a, b, len(n), len(n) / max(0.1, (b - a) / 60), lens[len(lens) // 2] if lens else 0, lens[-1] if lens else 0))
# Holds: info graphics (maps, charts, timelines, columns, ridge) >= last build + 2.5 s on screen.
HOLD_KEYS = ("Ep02-Map-", "Ep02-Ridge-", "Ep02-Timeline-", "Ep02-Chart-", "Ep02-Dots-", "Ep02-Strip-", "Ep02-Signs-",
             "Ep02-Accounts-", "Ep02-Route-", "Ep02-Lens")


def last_build(p: dict) -> float:
    ts = []

    def walk(x):
        if isinstance(x, dict):
            for k, v in x.items():
                if (k == "at" or k.endswith("At")) and isinstance(v, (int, float)) and v < 90:
                    ts.append(float(v))
                else:
                    walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(p)
    return max(ts) if ts else 0.0


for s in SHOTS:
    if s["kind"] == "comp" and s["composition"].startswith(HOLD_KEYS) and not s.get("nohold"):
        lb = last_build(s["props"]) - s["offset"]
        shown = s["seconds"] - max(0.0, lb) - 0.8
        if shown < 2.5 - 0.05:
            problems.append(f"{s['id']} {s['composition']}: holds {shown:.1f} s after its last build (< 2.5)")
for o in OVERLAYS:
    if o["start"] < -0.01 or o["end"] > PROGRAMME_END + 0.01:
        problems.append(f"{o['id']} outside the programme")

rows += ["", "## Audit", "", f"- AI: {len(clips)} clips, {sum(1 for s in SHOTS if s['kind'] == 'flow')} placements, {ai_time:.0f} s on screen "
         f"({mmss(ai_time)}); guide ~2:00 / ~15 clips", f"- Placeholders: real media {sum(1 for s in SHOTS if s['kind'] == 'media' and s['source'] == 'real' and not s.get('file'))} (real media placed: {sum(1 for s in SHOTS if s['kind'] == 'media' and s.get('file'))}), "
         f"creator footage {sum(1 for s in SHOTS if s['kind'] == 'media' and s['source'] == 'creator' and not s.get('file'))}, AI clips without a file "
         f"{sum(1 for s in SHOTS if s['kind'] == 'flow' and not s.get('file'))}",
         "- Use counts (stills by source photo, crops included; AI clips): " + ", ".join(f"{k} x{len(v)}" for k, v in sorted(uses.items())),
         "- Real video sources (sections; each a different part of the source): " + ", ".join(f"{k} x{len(v)}" for k, v in sorted(vids.items())),
         f"- Black / near-black shots: " + ", ".join(f"{s['id']} {s['seconds']:.1f} s" for s in SHOTS if s["kind"] == "black"),
         f"- Word anchors that fell back to a proportional estimate: {', '.join(FALLBACKS) or 'none'}"]
# v4: AI usage per clip (file, placements, seconds on screen) and the permission-pending video seconds.
ai_rows: dict[str, list] = {}
for s in SHOTS:
    if s["kind"] == "flow":
        a = ai_rows.setdefault(s.get("take") or s["clip"], [0, 0.0, []])
        a[0] += 1
        a[1] += s["seconds"]
        a[2].append(mmss(s["start"]))
rows += ["", "## AI clips (file, uses, seconds on screen)", "", "| File | Uses | Seconds | At |", "| --- | --- | --- | --- |"]
rows += [f"| {k} | {v[0]} | {v[1]:.1f} | {', '.join(v[2])} |" for k, v in sorted(ai_rows.items())]
rows += [f"| **Total** | {sum(v[0] for v in ai_rows.values())} | {ai_time:.1f} ({mmss(ai_time)}) | {len(ai_rows)} files |"]
pend = [(s["key"], s["seconds"], s["start"]) for s in SHOTS if s["kind"] == "media" and s.get("key") in PENDING_VIDEO]
pend_s = sum(x[1] for x in pend)
rows += ["", f"Permission-pending video on screen: {pend_s:.1f} s (" + ", ".join(f"{k} {d:.1f} s at {mmss(t)}" for k, d, t in pend) + ")"]
if pend_s > 25.5:
    problems.append(f"permission-pending video {pend_s:.1f} s (> ~25)")
for s in SHOTS:
    if (s["kind"] == "flow" and not s.get("file")) or (s["kind"] == "media" and not s.get("file")):
        problems.append(f"{s['id']} is still a placeholder ({s.get('clip') or s.get('key')})")
rows += ["", "## Pacing (pictures per minute by narration section; dissolves default, hard cuts marked)", "",
         "| Section | From | Pictures | Per min | Median shot | Longest |", "| --- | --- | --- | --- | --- | --- |"]
rows += [f"| {n} | {mmss(a)} | {c} | {pm:.1f} | {md:.1f} s | {mx:.1f} s |" for n, a, b, c, pm, md, mx in PACE]
rows += ["", f"Hard cuts ({sum(1 for x in SHOTS if x.get('cut'))}): " + "; ".join(f"{mmss(x['start'])} {x['cut'] if isinstance(x['cut'], str) else ''}" for x in SHOTS if x.get("cut")),
         f"Dissolves: {sum(1 for x in SHOTS if x.get('xfade'))} of {len(SHOTS) - 1} joins", ""]
rows += [f"- PROBLEM: {p}" for p in problems] or ["- no problems"]
(HERE / ("edl_table_review.md" if REVIEW else "edl_table.md")).write_text("\n".join(rows) + "\n")

print(f"{len(SHOTS)} shots, {len(OVERLAYS)} overlays, {len(SIGNALS)} signal drops, programme {mmss(PROGRAMME_END)} ({PROGRAMME_END:.2f} s)")
print(f"AI: {len(clips)} clips, {ai_time:.0f} s; mid-rolls {[mmss(t) for t, _ in MIDROLLS]}")
print("fallbacks:", FALLBACKS or "none")
print(f"pending video {pend_s:.1f} s; hits: {HITS}")
for k, v in sorted(ai_rows.items()):
    print(f"  AI {k:28s} x{v[0]} {v[1]:5.1f} s  {', '.join(v[2])}")
for n, a, b, c, pm, md, mx in PACE:
    print(f"  {mmss(a):>6} {n[:34]:34s} {c:3d} pics {pm:5.1f}/min median {md:4.1f} s max {mx:4.1f} s")
for p in problems:
    print("PROBLEM:", p)
