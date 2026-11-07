"""Build the episode 02 (Manaslu 2022) edit decision list, chapters and the readable table.

    python3 build_edl.py            # -> edl.json, edl_table.md, chapters.txt (+ an audit on stdout)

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
# The PRIVATE review cut (--review) is pinned to the v2 narration timeline (04:57, = git HEAD) that sound mix v1 was
# made from; the live timeline was re-rendered on 7 Nov 16:43 and no longer matches mix v1.
if "--review" in sys.argv and (HERE / "review_timeline_AP_v2.csv").exists():
    TIMELINE = HERE / "review_timeline_AP_v2.csv"
WORDS = HERE / "words_AP.json"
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


def flow(start, clip, row, note, trim=0.0, ramp=None, flt=2.5, xfade=None, rate=None, bg=None, bgkb=None, bgtag=True):
    if rate is not None and ramp is None:
        ramp = [{"at": 0, "rate": rate}]
    f = None
    for cand in FLOW_DIR.glob("*.mp4"):
        if cand.name.lower() == f"ai_clip_{clip.lower()}.mp4":
            f = f"episodes/02/flow/{cand.name}"
    s = _shot("flow", start, row, note, clip=clip, desc=FLOW[clip], file=f, trim=trim, rate=1.0,
              ramp=ramp, float=flt, xfade=xfade)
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
}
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
    "BG_V01_FLAGS2": ("V01", 5.0), "BG_X04_PEAK": ("X04", 3.5), "RM_P11_SPECK": ("P11", None),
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
         nolabel=False, portrait=None):
    s = media(start, source, key, row, note, desc, label=label)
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
        s["bg"] = bg_of(bg)
    return s


def creator(start, key, row, note, desc, bg=None):
    s = media(start, "creator", key, row, note, desc)
    if bg:
        s["bg"] = bg_of(bg)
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
black(T("c00", "e", 0.46), "Drop-out: black with static while the sound gate is at zero, then the picture re-acquires")
# 7 Nov revision: the cold open shows the real mountain (the Samagaon close-up, the famous summit pyramid),
# not the terrain render (creator: "couldn't figure out what it is"). Small place label on first sight.
photo(T("c01", "s", -0.33), "samagaon", "1a", "'high on Manaslu': the real peak from Samagaon, slow push up to the summit pyramid (use 1/2)",
      ((1.04, 0, 3), (1.13, 0, -1)), grade="dusk", parallax=2.0, haze=0.35, label="Manaslu · 8,163 m", xfade=0.5)
flow(T("c02", "s", -0.2), "TURNBACK_FOG", "2", "'She stopped. And she turned back.' (use 1/2); her words land over it",
     bg="BG_V15_LINE")
punch(W("c04", "too dangerous", off=-0.35), T("c05", "s"), "too dangerous", "Hilaree Nelson, 23 Sep 2022",
      "Row 3: 'too dangerous' on the spoken words, over the darkened clip", base="Ep02-Punch-TooDangerous-ColdOpen")
photo(T("c05", "s"), "camp3", "2b", "'Four days later, she climbed that same slope again': tilt up the slope above Camp 3 (use 1/2)",
      ((1.06, 0, 3), (1.16, 0, -3)), parallax=2.0, haze=0.4, label="Camp 3, Manaslu (2025)")
flow(T("c06", "s", -0.15), "SUMMIT_CREST", "4", "'she stood on the true summit' (use 1/2)", bg="BG_V14_RIDGE")
tags(W("c06", "ten forty-two|10 .42", off=-0.3), T("c07", "s", -0.4),
     [{"text": "10:42", "small": "by Morrison's account", "at": 0.3, "color": "orange"},
      {"text": "8,163 m", "small": "", "at": round(W("c06", "eight thousand|8 ,000") - W("c06", "ten forty-two|10 .42", off=-0.3), 2), "color": "ice"}],
     "Row 5: time and height land on the words")
BIND1 = T("c07", "s", -0.4)
flow(BIND1, "SKI_BINDING", "6", "'And then, she clicked into her skis' (use 1/2): speed ramp to 0.5x on the click",
     ramp=[{"at": 0, "rate": 1.0}, {"at": r(W("c07", "clicked"), BIND1), "rate": 0.5}], flt=1.5,
     bg="BG_V01_SERAC1")
comp(T("c08", "s", -0.25), "Ep02-Text-WhatChanged", "7", "'So what changed in four days?' on mono, wind only",
     over={"lines": [{"text": "So what changed in four days?", "at": 0.3}]})

# ---- Promise ---------------------------------------------------------------
photo(T("p01a", "s", -0.1), "basecamp", "8", "'a second slope break': Manaslu from base camp, slow push with depth (use 1/2)",
      ((1.05, 0, 1), (1.13, 0, -1)), parallax=2.5, haze=0.5)
PV = W("p01a", "did a second", off=-1.2)
comp(PV, "Ep02-Map-SameHour-Preview", "9", "Preview of the split map on the mountain itself (daylight view, wide): two faint markers and the gap; 'Manaslu · 8,163 m' on first sight",
     over={"upper": {"label": "", "sub": "", "altText": "", "alt": 8150, "at": 0.6},
           "lower": {"label": "", "sub": "", "altText": "", "alt": 7000, "at": r(W("p01a", "slope break"), PV)},
           "gapAt": r(W("p01a", "a thousand metres|1 ,000 meters"), PV), "tagAt": 99,
           "persp": persp("preview", ((1.0, 0, 1), (1.07, 0, -1)), peak="Manaslu · 8,163 m", peak_at=0.4)})
creator(T("p01b", "s", 1.4), "F1", "10", "'a life the global headlines barely mentioned': porters/guides from behind (own footage F1)",
        "Porters with loads from behind, Thamel or a Gorkha trail", bg="BG_P19")
real(W("p02", "you will stand", off=-0.2), "RM_CAMP3", "10b", "'you will stand where she stood at Camp 3'",
     "Camp 3 on Manaslu: tents on the snow shelf (real photo/video)", label=None)
TITLE = T("p02", "e", -0.9)
comp(TITLE, "Ep02-Title", "11", "Title + STING; holds into the first setup line")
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
FAIL = T("s03", "e", 0.5)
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
photo(AV, "iss010", "20", "Avalanche share over the ISS view (use 1/2)", ((1.1, 0, 0), (1.18, -2, 1)), grade="ice")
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
real(EA_OUT, "RM_360_2016", "23", "'the Himalayan Database... changed its rule': the 2016 summit video (fore-summit)",
     "2016 summit video, flattened 360 (CC BY): the fore-summit with prayer flags", label="Where most climbers stopped, 2016")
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
flow(T("r13", "s", -0.15), "SNOW_TENTS", "31", "'But the snow did not stop.' (use 1/2)", bg="BG_V01_CAMPWIND")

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
photo(BC2, "basecamp", "34", "'safe at base camp': base camp again, darker (use 2/2); her words as punchlines",
      ((1.14, 3, -1), (1.2, 1, -2)), grade="night", haze=0.3)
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
real(T("d11", "s"), "RM_SKI_LOWER", "38", "'they raced with their Sherpa team': skiers far below on a wet lower glacier (real; replaces AI_SKI_RACE)",
     "Three tiny skiers on a wet lower glacier in mist (illustrative)", label="Illustrative footage")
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
real(T("d17", "s"), "RM_LOOKUP", "40a", "'you don't stop looking up': tilt up from tents to the summit",
     "Looking up at Manaslu from base camp: tents, then the peak (real video or photo)")
SG = T("d17", "e", 0.6)
comp(SG, "Ep02-Signs-Three", "40", "Three signs, each on its line; held through the BEAT",
     over={"items": [{"title": "“finally drying out”", "sub": "the forecaster", "at": r(W("d18", "finally drying out"), SG), "icon": "cloud"},
                     {"title": "A rope to the top", "sub": "the fixers", "at": r(W("d20", "fixed rope"), SG), "icon": "rope"},
                     {"title": "A team on top", "sub": "22 Sep", "at": r(W("d21", "Another team"), SG), "icon": "flag"}]}, push=1.05)
comp(T("d22", "s", -0.2), "Ep02-Text-WhatChanged", "41", "[LIFT] 'And she goes back up.' in orange on mono (her decision)",
     over={"lines": [{"text": "And she goes back up.", "at": 0.2, "color": "orange"}]})
wef(T("d23", "s"), "wide", "41b", "'She left no public words about why': her, silent and distant, on the 2018 stage", push=1.05)
comp(T("d24", "s"), "Ep02-Route-Midroll", "42", "'she is climbing it again': the C3-C4 marker pulses")
comp(T("d25", "s"), "Ep02-Text-WhoElse", "42b", "'who else is on it with her?' -> mid-roll",
     over={"lines": [{"text": "Who else is on it?", "at": 0.4}]})
MR1 = T("d25", "e", 0.5)
black(MR1, "MID-ROLL 1: black", row="MR1")
MIDROLLS.append((MR1, "after 'who else is on it with her?' (restart answers: 'Almost everyone.')"))
flow(T("m01", "s", -0.35), "LINE_C3C4", "43", "'Almost everyone.' The line of load-carriers (use 1/2)", bg="BG_V17_CLIMB2")
real(W("m02", "most other teams", off=-0.2), "RM_C4_TENTS", "43b", "'most other teams had gone up to Camp 4': a crowded high camp (real; trims AI time)",
     "Camp 4 on Manaslu with many tents, autumn (real photo)")

# ---- Lens break 1 (paper) ---------------------------------------------------
chapter(T("l01", "s", -1.0), "Why go back?")
comp(T("l01", "s", -1.0), "Ep02-Lens1-Title", "44", "Lens 1 on paper; research label once")
real(T("l02", "s", -0.1), "RM_BACKCOUNTRY", "45", "'Ian McCammon studied 715 avalanche accidents in the United States'",
     "US backcountry slope with ski tracks, two distant groups (illustrative)", label="Illustrative footage")
LS = T("l02", "e", 0.4)
comp(LS, "Ep02-Lens1-Signs", "46", "Seven signs; the three conditions on 'A slope they knew'; 3 to 4 more on its words",
     over={"conditionsAt": r(T("l04", "s"), LS), "extraAt": r(W("l07", "three to four"), LS)})
real(T("l08", "s"), "RM_BUSY_SLOPE", "46b", "'busy slopes can be a little safer'", "A busy ski slope, many tracks and people far off (illustrative)",
     label="Illustrative footage", bg="BG_V13_CAMP")
real(T("l09", "s", -0.1), "RM_SNOW_LAYERS", "46c", "'It does not tell you about the snow'", "Snow-pit layers, close: a weak layer under new snow (illustrative)",
     label="Illustrative footage", bg="BG_V09_FLAGS")
photo(T("l11", "s", -0.2), "camp2", "47", "'the signs of people were everywhere': Camp 2 again, tight on the climbers among the tents, no faces or logos (use 2/2)",
      ((1.75, -13.7, -10.9), (1.83, -15, -11.5)), label="Camp 2, Manaslu, 19 Sep 2022")
wef(T("l12", "s"), "close", "47b", "'None of this tells us what was in her mind': her, silent, close (black and white)", push=1.06)
creator(T("l13", "s"), "F6", "48", "'what pulls on all of us' + the subscribe line: Kathmandu at dawn (own footage F6)",
        "Kathmandu valley at dawn from a rooftop, first light, the Himalaya on the skyline", bg="BG_X10_KTM")
ovl(W("u02", "Subscribe", off=-1.6), T("u03", "s", 0.2), "Ep02-SubscribeTag", "Row 48: subscribe tag rides the spoken line")

# ---- 4. The turn: 26 September (mono) ---------------------------------------
DATE = T("t01", "s", -1.4)
chapter(DATE, "26 September")
comp(DATE, "Ep02-Date-26Sep", "49", "'The twenty-sixth of September.' Music out, wind only")
ALT = T("t15", "s", -0.6)
signal(T("t15", "s", -0.75), 0.35, 0.35, "radio motif returns: the summit-day altimeter appears (sound RS01 squelch)")
ovl(ALT, T("t20", "s"), "Ep02-Altimeter-SummitDay", "Summit-day instrument: Camp 4, then 10:42 · 8,163 m on the words",
    {"steps": [{"at": 0, "time": "Camp 4", "alt": 7450, "altText": "", "note": ""},
               {"at": r(W("t16", "ten forty-two|10 .42"), ALT), "time": "10:42", "alt": 8163, "altText": "8,163 m", "note": "Morrison's account"}]})
flow(T("t02", "s"), "ROPE_BURIED", "50", "'The rope-fixing team is climbing to the top again': the buried rope (use 1/1)", flt=1.5,
     bg="BG_V01_CLOUDSEA")
BR = W("t03", "had buried", off=-0.45)
comp(BR, "Ep02-Punch-BuriedRope", "51", "Elite Exped's words on mono", over={"ground": "mono", "lines": [{"text": "had buried the rope", "at": 0.35}]})
NF = T("t04", "s")
comp(NF, "Ep02-Names-Fixers", "52", "The four fixers, each name on its word (mono, never over figures)",
     over={"lines": [{"text": "Pam Dorjee Sherpa", "at": r(T("t05", "s"), NF), "size": 72},
                     {"text": "Karma Gelje Sherpa", "at": r(T("t06", "s"), NF), "size": 72},
                     {"text": "Pasang Nima Sherpa", "at": r(T("t07", "s"), NF), "size": 72},
                     {"text": "Dawa Chettar Sherpa", "at": r(T("t08", "s"), NF), "size": 72}]})
flow(T("t09", "s", 0.5), "ANCHOR_BOOTS", "53", "'They fix new ropes': hands drive a fresh anchor (use 1/2; replaces AI_FIXERS_CLIMB)",
     bg="BG_V17_CLIMB")
TR = T("t11", "s", -0.4)
comp(TR, "Ep02-Ridge-TwoRopes", "54", "UP on 'going up', DOWN on 'coming down'",
     over={"at": {"ridge": 0, "pins": 0, "gap": 0, "hedge": 0, "room": 0, "extra": r(W("t11", "going up"), TR), "extra2": r(W("t12", "coming down"), TR)}})
real(W("t12", "coming down", off=3.4), "RM_FIXERS", "54b", "'the people who know these ropes best are rebuilding them'",
     "Rope fixers at work high on a Himalayan peak (real photo; no name card)")
WAT = T("t14", "s")
comp(WAT, "Ep02-Route-Watson", "55", "One guide keeps his team at Camp 3 (note on 'keeps his team')",
     over={"notes": [{"camp": "c3", "text": "One guide keeps his team at Camp 3", "small": "Dave Watson, Furtenbach Adventures",
                      "at": r(W("t14", "one guide"), WAT)}]})
# 7 Nov: was a second orbit crop (unreadable at 7:49); now a real climber on the fixed rope near Manaslu's top.
real(T("t15", "s", -0.6), "RM_P03", "56", "'But higher up...' music in: a climber on the fixed rope near Manaslu's top, 2011 (anonymous; captioned with the year)",
     "", kb=((1.04, 0, 0), (1.1, 1, -2)), grade="ice", haze=0.35)
CR2 = T("t16", "s")
flow(CR2, "SUMMIT_CREST", "57", "'they reach the true summit' (use 2/2): altimeter steps to 10:42 here", bg="BG_X04_PEAK")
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
flow(T("t21", "s"), "RIDGE_PAIR", "59b", "'the prize of the season under her boots': the two on the ridge (use 1/2)", bg="BG_V09_SIL")
BH = T("t22", "s", -0.6)
comp(BH, "Ep02-Ridge-ButHow", "60", "'Now she has to get down. But how?' (no ad here)",
     over={"card": "But how?", "at": {"ridge": 0, "pins": 0, "gap": 0, "hedge": 0, "room": 0, "extra": r(T("t23", "s"), BH), "extra2": 0}})

# ---- 5. Decision point 2 and the fall ----------------------------------------
TW = T("k01", "s")
chapter(TW, "Two ways down")
comp(TW, "Ep02-Ridge-TwoWaysDown", "61", "Two ways down: branch A on k02, branch B on k03",
     over={"at": {"ridge": 0, "pins": 0, "gap": 0, "hedge": 0, "room": 0, "extra": r(T("k02", "s"), TW), "extra2": r(T("k03", "s"), TW)}})
flow(T("k04", "s"), "GOGGLE_RIDGE", "61b", "'Skiing from the very top is the whole point': goggles reflect the ridge (new, DP2 sequence)",
     bg="BG_V01_SIL")
photo(T("k05", "s", -0.2), "lhotse", "62", "'they have done it before... Lhotse': the face, slow push", ((1.05, 0, 1), (1.13, 0, -2)), grade="ice", haze=0.4,
      label="Lhotse")
punch(W("k06", "really nervous", off=-1.0), T("k06", "e", 0.6), "I was really nervous.", "Hilaree Nelson, after skiing Lhotse, 2018", "Row 62",
      base="Ep02-Punch-Nervous")
wef(T("k07", "s"), "k08", "63", "'That same year...' her, then the ropes clip (WEF); punchline on the words",
    punch="all by yourself", punch_word=W("k08", "all by yourself"))
flow(T("k09", "s"), "ANCHOR_BOOTS", "64", "'those ropes are right at her boots. Freshly laid. Anchored in the snow.' (use 2/2)", trim=1.0, rate=0.98,
     bg="BG_V01_JUMAR")
flow(T("k12", "s"), "SKI_TIP_DROP", "64b", "'trading a lifeline for two metal edges': a ski tip over the drop (new, DP2 sequence)",
     bg="BG_X06_DRONE")
flow(T("k13", "s", -0.6), "RIDGE_PAIR", "64c", "'Morrison later wrote down what happened next': skis come off the packs (use 2/2)", trim=3.5,
     bg="BG_V14_CLOUD")
SB = T("k14", "s")
flow(SB, "SKI_BINDING", "65", "'We quickly transitioned...' (use 2/2): ramps to 0.5x on 'from climbing to skiing'", trim=0.5,
     ramp=[{"at": 0, "rate": 1.0}, {"at": r(W("k14", "from climbing to skiing", off=-0.3), SB), "rate": 0.5}], flt=1.5,
     bg="BG_V05_TENTS")
punch(W("k14", "from climbing to skiing", off=-0.35), T("k14", "e", 0.4), "from climbing to skiing", "Jim Morrison", "Row 65 punchline",
      base="Ep02-Quote-Transitioned")
# ---- The fall (7 Nov revision after the creator's review) -----------------------------------------
# Restraint kept, but the eye gets something real: slow, dark-graded real photographs of Manaslu with falling
# snow and spindrift; total silence only in the 3 s HOLD (sound G02); no black stretch longer than 2 s.
comp(T("k15", "s", -0.15), "Ep02-Quote-SkiedFirst", "66", "'I skied first... Hilaree followed…' typed over Manaslu's shadow from ~8,000 m (P02 use 2/2), dark; the music goes to a pad",
     over={"ground": "none", "scrim": 0.42, "lines": [{"text": "Hilaree followed…", "at": r(W("k15", "Hilaree followed"), T("k15", "s", -0.15))}]},
     under=("RM_P02_HIGH", ((1.06, 0, -2), (1.12, 0, -3)), "fall", 0.45))
SPK = T("k15", "e", 0.5)  # = sound G02: total silence from the speck's first frame (3 s HOLD)
flow(SPK, "SPECK", "67", "CLIMAX: the speck, <= 2 s, total silence (used once; never in thumbnail/Shorts/end screen). Until the AI plate exists: a real wide snow face (P11, use 2/2), 'Reconstruction'",
     flt=0, bg="RM_P11_SPECK", bgkb=((1.03, 0, 0), (1.05, 0, 0)), bgtag=False)
speck_file = any(p.name.lower() == "ai_clip_speck.mp4" for p in FLOW_DIR.glob("*.mp4"))
# Dot path on the P11 plate (crop 0.18-1.0 x 0.3-0.92 of the photo): down the snow face below the summit.
ovl(SPK, T("f01", "s", -0.05), "Ep02-Speck-Overlay", "One small dark dot sliding with the snow for 1.8 s, then gone",
    {"appearAt": 0.6, "visibleSeconds": 1.8, "reconstruction": False, "previewPlate": False, "sizePx": 7, "color": "#10161D",
     **({} if speck_file else {"from": [918, 360], "to": [990, 600]})})
real(T("f01", "s", -0.05), "RM_P25", "67b", "'Morrison said she triggered a small avalanche': Manaslu at first light (P25), drained to near-mono, slow push, falling snow",
     "", kb=((1.06, 0, 2), (1.14, 0, 0)), grade="fall", haze=0.6, nolabel=True)
real(T("f02", "s", -0.3), "RM_P10_B", "68", "'swept off her feet... down the south side': the high snow faces (P10 use 2/2), dark, slow push, spindrift; the punchline types over it",
     "", kb=((1.05, 1, 0), (1.13, -1, 1)), grade="fall", haze=0.7, nolabel=True)
ovl(W("f02", "swept off her feet", off=-0.7), T("f02", "e", 0.15), "Ep02-Text-SweptOff", "'swept off her feet' typed on the words, over the real image",
    {"ground": "none", "scrim": 0.38, "lines": [{"text": "swept off her feet", "at": 0.5}]})
black(T("f02", "e", 0.25), "PAUSE after 'south side… of the mountain': near-black, slow snow (< 2 s)", variant="snow")
real(T("f03", "s", -0.1), "RM_P05_FALL", "68b", "'He wrote that she fell over five thousand feet.': the massif above cloud from the air (P05 use 1/2), slow tilt down into the cloud",
     "", kb=((1.1, 0, -4), (1.16, 0, 4)), grade="fall", haze=0.5, nolabel=True)
real(T("f03", "e", 0.05), "RM_P06", "69", "[LOW] 'Hilaree Nelson does not survive the fall.' The empty face (P06, real plate in place of AI FACE_EMPTY), cloud drifting",
     "", kb=((1.05, 0, 0), (1.09, 0, -1)), grade="fall", haze=0.55, nolabel=True)
black(T("f04", "e", 1.0), "HOLD 2: black, 1.9 s (the only full black in the fall)", variant="black")
real(T("f05", "s", -0.1), "RM_FOG_PEAKS", "70", "'Only Morrison has given a full first-hand account': peaks in drifting fog (was an orbit still at night, unreadable)",
     "", grade="fall")
tags(T("f05", "s", 0.2), T("f06", "e"), [{"text": "Morrison's account", "small": "", "at": 0.3, "color": "mist"}], "Row 70")

# ---- 6. The same hour (hero) -------------------------------------------------
SH = T("h01", "s", -1.18)  # = sound STING2 / MUS7 start
chapter(SH, "The same hour")
dip(SH, "into the same hour (after the fall's END gap)", out=0.6, hold=0.15, inn=0.3)
comp(SH, "Ep02-Map-SameHour", "71", "HERO + STING: the split map, sweeping camera; each stick on its words",
     over={"upper": {"label": "Hilaree Nelson", "sub": "late morning", "altText": "~8,150 m", "alt": 8150, "at": r(W("h01", "hers"), SH)},
           "lower": {"label": "Avalanche", "sub": "", "altText": "~7,000 m · Camp 3 to Camp 4", "alt": 7000,
                     "at": r(T("h02", "s"), SH)},
           "gapAt": r(W("h02", "more than a thousand"), SH), "tagAt": 99,
           "persp": persp("hero", ((1.0, 0, 2), (1.1, 1, -1)))})
leak(SH + 0.4, 2.6, "ice", "right", 0.55, "the split-map sting")
LN2 = T("h03", "s")
flow(LN2, "LINE_C3C4", "72", "'Sherpas and climbers are carrying loads' (use 2/2, later section; the map sits between it and the slide)", trim=2.0,
     bg="BG_V13_FACE")
tags(W("h03", "between Camp", off=-0.2), T("h03", "e", 0.5), [{"text": "C3 6,800 m → C4 7,450 m", "small": "", "at": 0.3, "color": "ice"}], "The slope's heights")
MP2 = T("h04", "s", -0.1)
MP2_OFF = 2.5
comp(MP2, "Ep02-Map-SameHour", "71b", "The map again, built: the avalanche time and its spread on 'eleven thirty'",
     over={"upper": {"label": "Hilaree Nelson", "sub": "late morning", "altText": "~8,150 m", "alt": 8150, "at": 0.2},
           "lower": {"label": "Avalanche", "sub": "", "altText": "~7,000 m · Camp 3 to Camp 4", "alt": 7000, "at": 0.4},
           "gapAt": 0.6, "tagAt": round(r(W("h04", "eleven thirty|1130"), MP2) + MP2_OFF, 2),
           "persp": persp("built", ((1.04, -1, 0), (1.1, 0, -1)))}, offset=MP2_OFF)
SR = T("h05", "s")
real(SR, "RM_AVALANCHE", "73", "'More than thirteen people are swept away': a real avalanche cloud, Everest 2022 (real in place of AI_SLOPE_RELEASE)",
     "An avalanche cloud on a Himalayan wall")
ovl(SR + 0.2, T("h07", "s", -0.6), "Ep02-Tags-Swept", "Row 74 tags")
real(T("h07", "s", -0.6), "RM_DIGGING", "74b", "'The climbers nearby start digging': shovel and probe in debris (no people in frame)",
     "Shovel and probe in avalanche debris, no people (illustrative)", label="Illustrative footage", bg="BG_V19_BC")
ovl(W("h07", "digs out", off=-0.3), T("h08", "s", -0.1), "Ep02-LowerThird-Tarso", "Small names line (never over a visible person)")
real(T("h08", "s", -0.1), "RM_BC2022", "74c", "'At base camp, the Kathmandu Post finds...'", "Manaslu base camp, autumn 2022 (real photo)")
real(T("h09", "s"), "RM_DEEP_SNOW", "74d", "'He talks about weight.'", "Deep fresh snow loading a slope, close (real)", label="Illustrative footage",
     bg="BG_V01_SERAC3")
D15 = T("h11", "s")
photo(D15, "iss010", "75", "'15 days' over the range from orbit, darker (use 2/2)", ((1.25, 4, -2), (1.32, 5, -2)), grade="night")
punch(W("h11", "fifteen days|15 days", off=-0.35), T("h12", "e", 0.45), "15 days", "Yukta Gurung, quoted in the Kathmandu Post, 27 Sep 2022",
      "Row 75 punchline (no link drawn to the rope-fixing leader)", base="Ep02-Punch-15Days")

# ---- Anup Rai ----------------------------------------------------------------
AN = T("a01", "s", -0.6)
chapter(AN, "Anup Rai")
comp(AN, "Ep02-Card-AnupRai", "76", "Anup Rai: name on his name, 34 (33), Sankhuwasabha on the words",
     over={"nameAt": r(W("a01", "Anup Rai"), AN),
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
real(T("a05", "s"), "RM_HELI", "78", "'Helicopters are close... the weather will not clear' (real; replaces AI_HELI_CLOUD)",
     "A helicopter on a high pad in thick cloud, rotors still (real footage)", label="Illustrative footage")
real(T("a08", "s"), "RM_CLOUD_VALLEY", "78b", "'One helicopter tries to land... It cannot.'", "Cloud filling a high valley below a base camp (real)")
KP = T("a10", "s")
comp(KP, "Ep02-News-Kantipur", "79", "Kantipur, rebuilt: the Nepali line, then 'Anup is unconscious.' on its spoken words",
     over={"enAt": r(T("a11", "s"), KP), "secondAt": 99})
signal(T("a11", "s", -0.6), 0.55, 0.3, "radio motif: the hard crackle into 'Anup is unconscious.' (sound RC01)")
black(T("a13", "s", -0.1), "'Anup Rai dies on the mountain.' near-black, slow snow (<= 2 s)", variant="snow")
photo(T("a13", "s", 1.9), "range", "79b", "The Everest Chronicle's report over the range at dusk, dark (use 1/2)", ((1.08, 0, 0), (1.14, -1, -1)), grade="night")
punch(W("a14", "died due to", off=-0.35), T("a15", "e", 0.4), "died due to lack of timely rescue", "Everest Chronicle (a newspaper report)",
      "Verbatim from S25; the narration says it is not an official finding", base="Ep02-Punch-LostInPress")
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
black(MR2, "MID-ROLL 2: black", row="MR2")
MIDROLLS.append((MR2, "after 'Why would an expert ski a slope like that at all?' (restart answers at once)"))

# ---- Lens break 2 (paper) ----------------------------------------------------
L2 = T("n01", "s", -0.1)
chapter(L2, "Why ski that?")
comp(L2, "Ep02-Lens2-Title", "83", "Lens 2 on paper; research label once")
EX = T("n02", "s", -0.1)
comp(EX, "Ep02-Lens2-Experience", "84", "Success rises with experience (on n04), death risk flat (on n05)",
     over={"leftAt": r(T("n04", "s"), EX), "rightAt": r(W("n05", "no more"), EX), "footnoteAt": 99})
real(T("n06", "s"), "RM_HARDER", "84b", "'they may choose harder goals'", "A steep, harder face in moving cloud (illustrative)", label="Illustrative footage")
HO = W("n07", "deeper into", off=-1.6)
comp(HO, "Ep02-Punch-HarderObjectives", "85", "Her 2019 words, on ink", over={"ground": "ink", "lines": [{"text": "deeper into harder objectives", "at": 1.25}]})
creator(T("n08", "s"), "F2", "86", "'it left out the hired high-altitude workers': loads packed, hands only (own footage F2)",
        "Loads strapped and weighed in a Kathmandu agency street, hands only", bg="BG_P21")
real(T("n10", "s"), "RM_RIDGE_CLOUD", "86b", "'So the line of too much keeps moving.'", "A high ridge in moving cloud (illustrative)")

# ---- The search --------------------------------------------------------------
QS = T("q01", "s", -0.6)
chapter(QS, "The search")
real(QS, "RM_SAMDO_2022", "87", "'Morrison could not go down the face': Samdo below Manaslu the next morning (real, dated)", "Samdo village, 27 Sep 2022")
real(T("q02", "s"), "RM_SOUTH_FACE", "87b", "'unable to go down the face'", "Manaslu's steep south face (real photo, no people)")
RS = T("q03a", "s")
comp(RS, "Ep02-Route-Search", "88", "Route: the broken slope, their Sherpa team stuck above it (on 'stuck above')",
     over={"notes": [{"camp": "c4", "text": "Their Sherpa team, stuck above it", "small": "", "at": r(W("q03b", "waited at Camp"), RS)}]})
signal(T("q03b", "s", -0.6), 0.3, 0.25, "radio motif: the search transmissions come closer (sound RT02)")
FR = T("q04", "s", 0.4)
comp(FR, "Ep02-Accounts-FirstReports", "89", "First reports: each on its line, none crossed out",
     over={"items": [{"title": "a crevasse", "sub": "Himalayan Times", "at": r(T("q05", "s"), FR), "icon": "none"},
                     {"title": "a ski that “skidded off”", "sub": "her operator", "at": r(T("q06", "s"), FR), "icon": "none"},
                     {"title": "a small avalanche", "sub": "Jim Morrison", "at": r(T("q07", "s"), FR), "icon": "none"}]})
real(T("q08", "s", 0.5), "RM_HELI_FLIGHT", "90", "'a pilot flew Morrison and a Sherpa search team' (real; replaces AI_HELI_CLOUD use 2)",
     "A helicopter flying high above cloud, no people visible (real footage)", label="Illustrative footage")
ovl(W("q08", "a pilot", off=-0.2), T("q09", "s", -0.2), "Ep02-LowerThird-SearchFlight", "Names in small type (not over a person)")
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
comp(WC, "Ep02-Card-DawaChhiring", "92", "2 Oct: Dawa Chhiring Sherpa, on his name; his own photo (B04, B&W) on the right, so the name sits beside him",
     under=("PP_B04", ((1.0, 0, 0), (1.04, 0, -1)), "bw", 0, "right"),
     over={"ground": "none", "scrim": 0.25, "nameAt": r(W("w01", "Dawa Chhiring"), WC), "lines": [{"text": "Avalanche between Camp 1 and Camp 2", "at": r(W("w01", "between Camp One|between Camp 1"), WC)}]})
DT = T("w02", "s")
comp(DT, "Ep02-Dots-77of407", "93", "407 dots; 77 light on 'only seventy-seven'", over={"litAt": r(W("w02", "only seventy|only 77"), DT)})
creator(T("w03", "s", 1.0), "F7", "94", "'Lalita Rai told...' eastern hills or a quiet lane at dusk, no faces (own footage F7)",
        "Eastern-hills terraces at dusk, or a quiet Kathmandu lane; no faces, no houses", bg="BG_V08_ROAD")
punch(W("w04", "my life is broken", off=-0.4), T("w05", "s"), "…my life is broken.", "Lalita Rai, Anup Rai's widow · Thomson Reuters Foundation, Feb 2023",
      "Row 94 punchline", base="Ep02-Punch-LifeBroken")
real(T("w05", "s"), "F8", "95", "'a Nepali guide named Pur Bahadur Yukta Gurung, from Laprak': Gorkha hills (own footage F8)",
        "Laprak village, Gorkha", source="creator")
real(T("w06", "s"), "RM_MORRISON", "96", "'the North Face line Morrison finally skied in 2025': Morrison with the award for that descent (P01; it is him)",
     "Jim Morrison, March 2026")
ovl(T("w06", "s", 0.3), T("w06", "e", 0.5), "Ep02-LowerThird-Watson", "Name card over his own photo", {"name": "Jim Morrison", "role": "March 2026, with the award for the 2025 North Face ski"})
YL = T("w07", "s")
comp(YL, "Ep02-Card-YuktaLater", "95b", "Yukta Gurung, 1989-2026, his words on the spoken quote",
     over={"lines": [{"text": "1989–2026", "at": 1.0, "color": "mist"}, {"text": "“I thought I was dead.”", "at": r(W("w08", "I thought"), YL)}]})
# 7 Nov: the Broad Peak placeholder gives way to the man himself (B05: Elite Exped's photo of him on a summit
# ridge, cropped to face and rope; their flag's logo kept out as far as the crop allows).
real(T("w09", "s"), "PP_B05", "95c", "'he died in an avalanche on Broad Peak in Pakistan': Yukta Gurung on a summit ridge (B05, B&W, contained)", "",
     kb=((1.0, 0, 0), (1.05, 0, -1)), grade="bw", portrait="center")
C26 = T("w11", "s")
comp(C26, "Ep02-Card-2026", "97", "September 2026: two names on their words, then the season closed",
     over={"lines": [{"text": "Dhruba Jyoti Guha", "at": r(W("w12", "Dhruba"), C26), "size": 80},
                     {"text": "Fursemba Sherpa", "at": r(W("w12", "Fursemba"), C26), "size": 80},
                     {"text": "Season closed · 493 permit holders sent home", "at": r(W("w13", "closed"), C26), "size": 46, "color": "ice"}]})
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
flow(T("x05", "s"), "SNOW_TENTS", "98", "'Put yourself at Camp 3 on the 26th' (use 2/2)", trim=0.5, rate=0.98, bg="BG_P17", bgkb=((1.18, -6, 2), (1.24, -7, 1)))
FD = T("x07", "s", -0.2)
comp(FD, "Ep02-Timeline-FourDays", "98d", "'Four days ago... too dangerous': the four days drawn",
     over={"events": [{"pos": 2 / 6, "lane": 1, "text": "“too dangerous”: she turns back", "at": r(W("x07", "too dangerous", off=-0.6), FD), "accent": True},
                      {"pos": 1, "lane": 1, "text": "the same slope, again", "at": r(T("x07", "e", -0.3), FD), "accent": True}],
           "span": {"from": 2 / 6, "to": 1, "label": "four days", "at": 0.4}})
real(T("x09", "s"), "RM_FIXED_ROPES", "98e", "'Fresh ropes are fixed to the top. Almost every other team is climbing.'",
     "Climbers on fixed ropes on Manaslu's upper slopes (real photo; no name card)")
real(T("x11", "s"), "RM_SKIS_PACK", "98f", "'Your skis are strapped to your pack.'", "Skis strapped to a pack, close, at a high camp (real)", bg="BG_X02_END")
flow(T("x12", "s", -0.2), "TURNBACK_FOG", "99", "'You can walk away. Or you can go back up.' (use 2/2, later section)", trim=2.0, bg="BG_V15_LINE")
QQ = T("x14", "s", -0.15)
comp(QQ, "Ep02-Text-Question", "100", "'What would you have done?' then the comment prompt in the 3 s of wind",
     over={"lines": [{"text": "What would you have done?", "at": 0.3}], "noteAt": r(T("x14", "e", 0.9), QQ)})
creator(T("e01", "s"), "F9", "101", "Next episode: the Trishuli valley today (own footage F9; no flood images)",
        "The Trishuli river and valley today, calm water, wide", bg="BG_V08_ROAD2")
ovl(W("e02", "Subscribe", off=-0.5), T("e02", "e", 0.8), "Ep02-SubscribeTag", "Closing subscribe tag", {"line": "Next: a flood, a school, one decision."})
ME = T("o01", "s")
chapter(ME, "Remembering")
comp(ME, "Ep02-Memorial", "102", "Memorial: the three names on their words, hold together; then the people who helped",
     over={"nameAt": [r(T("o03", "s"), ME), r(T("o04", "s"), ME), r(T("o05", "s"), ME)], "closingAt": r(T("o06", "s"), ME)})
wef(T("o09", "s", -0.3), "o09a", "104", "Her last words, first piece: her face (black and white)")
JOIN = T("o09", "s") + 2.267
flow(JOIN, "RIDGE_DUSK", "105", "Second piece of her words over the empty ridge at dusk; crossfade on the hidden WEF join; HOLD 4",
     ramp=[{"at": 0, "rate": 0.8}], flt=1.0, xfade=0.6, bg="RM_P25", bgkb=((1.3, 0, 8), (1.36, 0, 7)))
punch(W("o09", "fine line", off=-0.5), T("o09", "e", 1.5), "a very fine line…", "Hilaree Nelson, 2018", "Row 104 punchline (the '…' marks the cut)",
      base="Ep02-Punch-FineLine")
leak(JOIN + 1.0, 6.0, "warm", "left", 0.4, "the last light")
LAST = T("o09", "e", 4.5)
END_FROM = LAST
_shot("endscreen", END_FROM, "—", "End screen; next episode = Trishuli (own footage F9 in the right slot)",
      props={"brand": "DECISION ALTITUDE", "leftLabel": "Watch next", "rightLabel": "Next episode",
             "rightTitle": "A flood, a school, and one decision", "showGuides": False},
      teaserDesc="Trishuli valley today", teaserFrom=1.2, teaserSeconds=13.5, teaserBg="episodes/02/media/BG_V08_ROAD2.mp4")
dip(END_FROM, "fade to the end screen", out=1.2, hold=0.1, inn=0.6)

# ===========================================================================
# PRIVATE REVIEW CUT (python3 build_edl.py --review -> edl_review.json; never published)
# Swaps in every fetchable item of visuals/permission_kit.md, including items still awaiting permission, so the
# creator can judge them in context. edl.json (the publishable cut) is not touched by this flag.
# Media: review_prep.py -> punim0406/da_media/ep02/review_only/edit (public/episodes/02/review). Each borrowed item
# carries a corner tag (kit ID + owner, or licence + OK); Episode02.tsx burns "REVIEW ONLY · NOT FOR UPLOAD" in.
# ===========================================================================
REVIEW = "--review" in sys.argv
REVIEW_DIR = PUBLIC / "episodes/02/review"
# key -> (tag, honest caption, grade, contained?, kit ID for the audit)
RV = {
    "RV_J1": ("T1-1 · Ask: Jim Morrison", "Hilaree Nelson skis down from Camp 3, Manaslu, Sept 2022", "bw", False),
    "RV_J2": ("T1-1 · Ask: Jim Morrison", "Hilaree Nelson on Manaslu, Sept 2022", "bw", False),
    "RV_J3": ("T1-1 · Ask: Jim Morrison", "Jim Morrison and Hilaree Nelson, Manaslu, Sept 2022", "bw", True),
    "RV_ALT1": ("T1-1 (ALT-1) · Ask: Jim Morrison", "Hilaree Nelson, high on a mountain (where and when: [VERIFY])", "bw", True),
    "RV_ALT4": ("ALT-4 · Ask: Jim Morrison (her own post)", "Hilaree Nelson, Telluride", "bw", True),
    "RV_MACIEL": ("T1-2 · Ask: Fernanda Maciel", "Jim Morrison, Fernanda Maciel and Hilaree Nelson, Manaslu base camp, 2022", "bw", True),
    "RV_PAUDEL": ("T1-4 · Ask: Capt. Surendra Paudel", "", "bw", True),
    "RV_B07": ("T1-4 (B07) · Ask: Simrik Air", "Capt. Surendra Paudel, Simrik Air", "bw", True),
    "RV_SANDIP": ("T1-5 · Ask: Mountaineer Sandip", "Manaslu, 26 Sep 2022 (uploader's title) · 3 YouTube frames, not the clip", "ice", True),
    "RV_ALT7": ("T2-2 (ALT-7) · Ask: Purnima Shrestha", "Manaslu base camp, morning of 26 Sep 2022", "dusk", False),
    "RV_ZGKON": ("T2-3 · Ask: Saila Mingma / THE 8000 FILMS", "The true summit, Manaslu, 2022 · YouTube frame", "dusk", False),
    "RV_MYS": ("T2-3 · Ask: Saila Mingma / THE 8000 FILMS", "Climbers on the true summit, Manaslu, Sept 2022 · YouTube frame", "dusk", True),
    "RV_V37": ("T2-3 · Ask: Saila Mingma / THE 8000 FILMS", "The final crest, Manaslu, 2022 · YouTube frame", "dusk", True),
    "RV_FAKAG": ("T2-3 · Ask: Saila Mingma / THE 8000 FILMS", "Camp 3, Manaslu, 2022, a helicopter far off (date [VERIFY]) · YouTube frame", "dusk", True),
    "RV_7YJ": ("T2-3 · Ask: Saila Mingma / THE 8000 FILMS", "Climbers cross broken snow, Manaslu, 2022 (date, place [VERIFY]) · YouTube frame", "dusk", True),
    "RV_HARILA": ("T2-4 · Ask: Kristin Harila", "Kristin Harila on Manaslu's true summit, 22 Sep 2022", "bw", True),
    "RV_PRINZEE": ("T2-5 (other photo) · Ask: Pasang Rinzee Sherpa", "Manaslu, autumn 2022", "ice", False),
    "RV_TENZI": ("T2-6 (ALT-5) · Ask: Mingma Tenzi Sherpa / Alpine Ascents", "Mingma Tenzi Sherpa, search leader", "bw", False),
    "RV_MAARTEN": ("T2-7 · Ask: Adventure Basecamp (Maarten Storm)", "Manaslu base camp, 24 Sep 2022 · YouTube frame", "dusk", False),
    "RV_ZDDOW": ("T2-7 · Ask: Adventure Basecamp (Maarten Storm)", "A helicopter at Manaslu base camp, 28 Sep 2022 · YouTube frame", "dusk", False),
    "RV_ALT6": ("T2-8 (ALT-6) · Ask: Heli Everest / Tashi Sherpa", "A Heli Everest helicopter on Manaslu, Sept 2022 (date [VERIFY])", "ice", False),
    "RV_TSHERING": ("T2-9 · Ask: Tshering Pande Bhote / NNMGA", "The avalanche slope, Manaslu, Sept 2022 (red circle is the source's)", "ice", False),
    "RV_MINGMAG": ("T2-10 · Ask: Mingma G / Imagine Nepal", "Manaslu's true summit, Sept 2021 · video frame", "dusk", False),
    "RV_PUJA": ("T2-10 · Ask: Mingma G / Imagine Nepal", "The Imagine Nepal team, Manaslu base camp, 2022 · YouTube frame", "dusk", False),
    "RV_HORRELL": ("T3-2 · Ask: Mark Horrell (licence is NC)", "Looking up to Manaslu's summit crown, 2011", "ice", False),
    "RV_GROVES": ("T3-3 · Ask: Jackson Groves", "Near Manaslu's summit, 2021", "ice", True),
    "RV_ROJAS": ("T3-7 · Ask: Warner Rojas", "A queue between seracs below Camp 2, Manaslu, Sept 2022", "ice", True),
    "RV_ADRIANA": ("T3-8 · Ask: Adriana Brownlee", "Manaslu base camp, autumn 2022", "dusk", False),
    "RV_SERRAZ": ("T3-9 · Ask: Bruno Serraz", "A glacier collapse seen from Manaslu base camp, 23 Sep 2022 · 3 YouTube frames", "dusk", False),
    "RV_NGIMA": ("T3-11 · Ask: Ngima Sherpa", "On the rope in deep snow, Manaslu, 2022 (Elite Exped) · YouTube frame", "ice", False),
    "RV_DASWASTI": ("T3-12 · Ask: Da Swasti (Da Lakpa Sherpa)", "Manaslu base camp, 2022 · YouTube frame", "dusk", False),
    "RV_ALT2": ("T3-13 (ALT-2) · Ask: Daniel Hug", "Anup Rai, as captioned by ExplorersWeb ([VERIFY])", "bw", True),
    "RV_FURT_C3": ("T3-14 · Ask: Furtenbach Adventures", "Camp 3, Manaslu, 20 Sep 2022", "dusk", False),
    "RV_FURT_SNOW": ("T3-14 · Ask: Furtenbach Adventures", "Camp 3 in deep snow, Manaslu, 26 Sep 2022", "ice", False),
    "RV_ABIRAL": ("NEW (not in kit) · Ask: Abiral Rai", "", "bw", True),
    "RV_B06": ("T1-8 (B06) · Ask: Elite Exped / Gurung family", "", "bw", True),
    "RV_WSHERPAS": ("NEW (not in kit) · Ask: World Sherpas / Furtemba Sherpa", "Climbers on the fixed ropes, Manaslu, Sept 2022", "ice", False),
    "RV_AAI_PUJA": ("NEW (not in kit) · Ask: Alpine Ascents", "Jim Morrison and Hilaree Nelson at the base camp puja, Sept 2022", "bw", False),
    # On the kit's "Do not request" list; PRIVATE review cut only, at the creator's request (7 Nov), clean seconds only.
    "RV_YLU_SLOPE": ("Permission: Mount Everest 8848.86M (creator, 7 Nov) · screenshot pending", "Manaslu, 26 September 2022", "ice", True),
    "RV_YLU_CYL": ("Permission: Mount Everest 8848.86M (creator, 7 Nov) · screenshot pending", "Manaslu, 26 September 2022", "ice", True),
    # Creator allowance (7 Nov): distant, unidentifiable rescue in progress; no injury, body or victim discernible.
    "RV_TARSO": ("T1-3 · Ask: Gabriel Tarso", "Climbers start digging after the avalanche, Manaslu, 26 Sep 2022", "ice", False),
    "RV_TARSO_POV": ("T1-3 · Ask: Gabriel Tarso · POV, filmer survived", "Gabriel Tarso's own camera, the avalanche, Manaslu, 26 Sep 2022", "ice", False),
    "RV_JULIAN": ("T3-17 · Ask: juliantothewild (date [VERIFY])", "A helicopter lands at Camp 3, Manaslu, 2022 · YouTube frame", "dusk", False),
    "RV_GELBU": ("T2-12 · Ask: Gelbu P Sherpa", "A rescue helicopter at Camp 3 (6,888 m), Manaslu, Sept 2022 · YouTube frame", "ice", True),
    "RV_V20": ("CC BY · OK (WEF)", "Hilaree Nelson (then O'Neill), World Economic Forum, 2018", "bw", False),
    "RV_X08": ("Pexels · OK", "Swayambhunath, Kathmandu", "dusk", False),
}
# Licences of the items already in the publishable cut (real_media.md, people_media.md): the review tag says so.
LIC = {**{f"V{i:02d}": "CC BY" for i in range(1, 21)}, **{f"X{i:02d}": "Pexels" for i in range(1, 11)},
       **{f"P{i:02d}": "CC BY-SA" for i in range(1, 26)}, "P06": "CC BY", "P16": "CC BY", "P21": "CC BY", "P22": "CC0",
       "P24": "CC BY",
       "B01": "T1-1 · Ask: Jim Morrison", "B02": "T1-1 · Ask: Jim Morrison",
       "B03": "T1-6 / T2-11 · Ask: Satori Adventures; Montanari & Lanfri", "B04": "T1-7 · Ask: Seven Summit Treks (family)",
       "B05": "T1-8 · Ask: Elite Exped"}


def lic_tag(src_id: str | None) -> str | None:
    if not src_id:
        return None
    if src_id in PHOTO:
        cr = PHOTO[src_id][1]
        lic = "public domain" if "public domain" in cr else next((x for x in ("CC BY-SA", "CC0", "CC BY") if x in cr), "free")
        return f"{lic} · OK"
    t = LIC.get(src_id)
    if t is None:
        return None
    return t if t.startswith("T") else f"{t} · OK"


# Seconds of each review clip (review_prep.py: YouTube sections, V20, X08).
RV_SECS = {"RV_SANDIP": 13.0, "RV_ZGKON": 12.0, "RV_MYS": 10.0, "RV_V37": 12.0, "RV_FAKAG": 4.5, "RV_MAARTEN": 10.5,
           "RV_ZDDOW": 8.0, "RV_PUJA": 11.0, "RV_SERRAZ": 20.0, "RV_NGIMA": 7.0, "RV_GELBU": 6.0, "RV_YLU_SLOPE": 3.3,
           "RV_YLU_CYL": 3.3, "RV_V20": 6.0, "RV_X08": 6.0, "RV_TARSO": 2.0, "RV_TARSO_POV": 2.85}


def rv_shot(start, key, row, note, kb=None, xfade=None):
    tag, cap, grade, contained = RV[key]
    ext = "mp4" if (REVIEW_DIR / f"{key}.mp4").exists() else "jpg"
    if not (REVIEW_DIR / f"{key}.{ext}").exists():
        raise SystemExit(f"review media {key} missing (run review_prep.py)")
    s = media(start, "real", key, row, note, cap, label=cap or None, xfade=xfade)
    s.update(file=f"episodes/02/review/{key}.{ext}", isVideo=ext == "mp4", realId=key, trim=0.0, reviewTag=tag, grade=grade)
    if ext == "mp4":
        s["_srcSecs"] = RV_SECS.get(key, 6.0)
    else:
        k = kb or (((1.0, 0, 0), (1.03, 0, 0)) if contained else ((1.03, 0, 1), (1.09, 0, -1)))
        s["kb"] = {"from": list(k[0]), "to": list(k[1])}
    return s


def by_row(row: str) -> dict:
    hits = [s for s in SHOTS if s["row"] == row]
    if len(hits) != 1:
        raise SystemExit(f"review: row {row} matches {len(hits)} shots")
    return hits[0]


def swap(row, key, note, kb=None):
    """Replace the shot at `row` (same start, same cross-fade) with a review item."""
    old = by_row(row)
    SHOTS.remove(old)
    return rv_shot(old["start"], key, row, f"REVIEW: {note} (was: {old['note'][:70]})", kb=kb, xfade=old.get("xfade"))


def under_card(row, key, side="right"):
    s = by_row(row)
    s["_over"] = {**s["_over"], "ground": "none", "scrim": 0.25}
    s["under"] = {"file": f"episodes/02/review/{key}.jpg", "srcId": key, "kb": {"from": [1.0, 0, 0], "to": [1.04, 0, -1]},
                  "grade": RV[key][2], "haze": 0, "portrait": side}
    s["reviewTag"] = RV[key][0]
    s["note"] = f"REVIEW: {key} beside the card ({RV[key][0]}); " + s["note"]


if REVIEW:
    # Cold open: the real woman on the real mountain that week, in place of the AI placeholders and the 2025 Camp 3 still.
    swap("2", "RV_J1", "'She stopped. And she turned back.': Hilaree skiing down from Camp 3 the day after she turned back (J1 use 1/2)")
    swap("2b", "RV_J2", "'Four days later, she climbed that same slope again': Hilaree in fresh snow, skis on her pack, that week")
    swap("4", "RV_ALT1", "'she stood on the true summit': ALT-1 (place/date [VERIFY]); 9.5 min from the fall, never near it")
    swap("10b", "RV_FURT_C3", "'you will stand where she stood at Camp 3': Camp 3 on 20 Sep 2022")
    # Setup
    swap("12", "RV_ALT4", "'Hilaree Nelson was forty-nine, and she lived in Telluride': her own selfie at a Telluride trailhead (ALT-4), under her name card")
    # True summit
    swap("23", "RV_MINGMAG", "'the Himalayan Database... changed its rule': the true summit in Sept 2021 (Mingma G's video frame)")
    swap("26", "RV_GROVES", "'a knife-edge without a rope': near the summit, 2021 (Jackson Groves)")
    swap("31", "RV_PRINZEE", "'But the snow did not stop.': Manaslu in snow and fog, autumn 2022 (Pasang Rinzee)")
    # DP1: Harila's summit photo on her line, then the timeline returns built.
    tl = by_row("32")
    tl["nohold"] = True  # it is cut by the Harila photo; the return (32r) carries the hold
    H0, H1 = W("d03", "Harila|Harrell's", off=-0.4), T("d04", "s", -0.5)
    rv_shot(H0, "RV_HARILA", "32h", "REVIEW: 'Kristin Harila's team pushed through to the true summit': her summit photo (T2-4)")
    comp(H1, tl["composition"], "32r", "REVIEW: the 20-22 Sep timeline returns built", over=copy.deepcopy(tl["_over"]),
         offset=round(H1 - tl["start"], 3), push=1.03)
    swap("34", "RV_MAARTEN", "'The next day, safe at base camp': Manaslu base camp, 24 Sep 2022 (her punchlines stay over it)")
    swap("38", "RV_J1", "'they raced with their Sherpa team': Hilaree skiing down from Camp 3, 23 Sep (J1 use 2/2)")
    SHOTS.remove(by_row("39b"))
    rv_shot(T("d13", "s", 0.4), "RV_MACIEL", "39m", "REVIEW: 'They reached base camp... Smiling and laughing': Maciel's selfie with Jim and Hilaree at base camp")
    ovl(T("d14", "s", -0.2), T("d15", "s"), "Ep02-Punch-SmilingLaughing", "REVIEW: the punchline now types over the selfie",
        {"ground": "none", "scrim": 0.45, "lines": [{"text": "Smiling and laughing felt amazing!", "at": 0.3}]})
    rv_shot(T("d16", "s", -0.1), "RV_AAI_PUJA", "39p", "REVIEW: 'She had listened to the mountain, and she was alive.': Jim and Hilaree at the base camp puja (Alpine Ascents)")
    swap("40a", "RV_SERRAZ", "'you don't stop looking up': a glacier collapse seen from base camp, 23 Sep 2022 (three frames)")
    swap("41b", "RV_V20", "'She left no public words about why': her on the WEF Davos panel, 2018, silent, B&W (V20, CC BY)")
    swap("46b", "RV_ROJAS", "'busy slopes can be a little safer': the queue between the seracs, Sept 2022")
    swap("46c", "RV_HORRELL", "'It does not tell you about the snow': the third plateau below the summit crown, 2011")
    swap("47", "RV_ADRIANA", "'the signs of people were everywhere': the huge 2022 base camp")
    # 26 September
    swap("50", "RV_NGIMA", "'The rope-fixing team is climbing to the top again': an Elite Exped climber on the rope in deep snow, 2022")
    swap("56", "RV_V37", "'But higher up, Nelson and Morrison keep climbing': climbers on the final crest rope, 2022 (not them: caption)")
    swap("57", "RV_ZGKON", "'they reach the true summit': the flag on the true summit, 2022 (8K Expeditions climbers, from behind)")
    swap("59b", "RV_MYS", "'the prize of the season under her boots': climbers on the true summit, Sept 2022 (not her: caption)")
    # The same hour
    swap("72", "RV_TSHERING", "'Here, between Camp Three and Camp Four': the avalanche slope (NNMGA photo, red circle from the source)")
    # Creator request (7 Nov): two clean ~3 s windows of ylu2MmB7BWc, review cut only. The hero map is cut by the
    # first one, so its hold is not audited here.
    by_row("71")["nohold"] = True
    rv_shot(W("h02", "another slope breaks|another slope", off=-0.2), "RV_YLU_SLOPE", "71y",
            "REVIEW (creator request): 'another slope breaks': ylu2MmB7BWc 0:37-0:39, slope and cloud, no people (storyboard frames)")
    POV0 = round(W("h02", "another slope breaks|another slope", off=-0.2) + 3.0, 3)
    rv_shot(POV0, "RV_TARSO_POV", "71t", "REVIEW (creator request): just after 'another slope breaks': Tarso's own POV in the slide, UOL 0:09.0-0:11.85, only him in frame")
    by_row("72")["start"] = round(POV0 + 2.85, 3)
    rv_shot(T("h06", "s", -0.8), "RV_YLU_CYL", "74y",
            "REVIEW (creator request): '...swept away. The climbers nearby start digging': ylu2MmB7BWc 0:49-0:51, an oxygen cylinder slides down the slope, no people (storyboard frames)")
    # Tarso (creator re-check 7 Nov): UOL re-edit 0:19.0-0:21.0 only, right after "start digging"; the names line
    # moves after it, onto the people-free underlay (never over unidentified people).
    dg = by_row("74b")
    TN = round(dg["start"] + 2.0, 3)
    rv_shot(dg["start"], "RV_TARSO", "74t", "REVIEW: '...start digging. One of them digs out...': UOL re-edit 0:19-0:21, the dig begins, seen wide")
    dg["start"] = TN
    for o in OVERLAYS:
        if o["composition"] == "Ep02-LowerThird-Tarso":
            o["start"] = round(TN + 0.1, 3)
    swap("73", "RV_SANDIP", "'More than thirteen people are swept away': the 26 Sep release from far off, no people (3 frames of the 16 s clip)")
    swap("74c", "RV_ALT7", "'At base camp, the Kathmandu Post finds...': base camp in cloud, morning of 26 Sep 2022")
    # (RV_7YJ dropped: age-restricted on YouTube, not downloadable; the RM_DEEP_SNOW placeholder stays.)
    under_card("76", "RV_ABIRAL")
    swap("77", "RV_ALT2", "'the smiling Buddha': Daniel Hug's portrait, captioned Anup Rai by ExplorersWeb ([VERIFY])")
    # (RV_JULIAN dropped: in the moving clip the helicopter shot cuts to a person lying in a bag.)
    swap("78", "RV_FAKAG", "'Helicopters are close... Three of them': Camp 3 tents, a helicopter in the distance, 2022")
    rv_shot(T("a07", "s", -0.1), "RV_GELBU", "78g", "REVIEW (allowance 7 Nov): 'But the weather will not clear': a rescue helicopter at Camp 3 in cloud, seen far off")
    swap("78b", "RV_ALT6", "'One helicopter tries to land at base camp. It cannot.': a Heli Everest helicopter in cloud on Manaslu, Sept 2022")
    swap("86", "RV_PUJA", "'it left out the hired high-altitude workers, many of them Sherpas': the Imagine Nepal team, 2022")
    # The search
    swap("87b", "RV_J3", "'He wrote: I did everything I could...': the two of them on Manaslu the week before, over his words")
    swap("90", "RV_PAUDEL", "'a pilot flew Morrison and a Sherpa search team': Capt. Paudel in his cockpit, under his own name card")
    swap("90b", "RV_TENZI", "'They found her.': Mingma Tenzi Sherpa, who led the search (his name in the caption)")
    swap("91", "RV_X08", "'cremated at Swayambhunath': the stupa (Pexels; nothing of a cremation)")
    # What changed
    under_card("95b", "RV_B06")
    swap("97b", "RV_DASWASTI", "'Four years earlier, the season had gone on.': base camp, 2022")
    rv_shot(T("w14", "s", 1.9), "RV_ZDDOW", "97c", "REVIEW: '...the season had gone on.': a helicopter loading at base camp, 28 Sep 2022")
    # Close
    rv_shot(T("x06", "s", -0.2), "RV_FURT_SNOW", "98x", "REVIEW: 'Put yourself at Camp Three on the twenty-sixth': Camp 3 in deep snow that day")
    swap("98e", "RV_WSHERPAS", "'Fresh ropes are fixed to the top': climbers on the fixed ropes, Manaslu, Sept 2022")
    rv_shot(T("o08", "s", -0.1), "RV_B07", "102p", "REVIEW: 'and the pilots who flew in to bring people home': Capt. Paudel's crew portrait (B07)")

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
        s["sourceSeconds"] = round(used + s["trim"], 2)
    if s["kind"] == "media" and s.get("_srcSecs"):
        avail = s.pop("_srcSecs") - s.get("trim", 0.0)
        s["rate"] = round(max(0.6, min(1.0, avail / s["seconds"])), 3)
        if avail / s["seconds"] < 0.8:
            problems_pre.append(f"{s['id']} {s['key']} slowed to {s['rate']} (clip {avail:.1f} s for {s['seconds']:.1f} s)")
    s.pop("_srcSecs", None)
    s.pop("_trim_override", None)
    if s.get("bg"):
        secs = s["bg"].pop("_srcSecs", None)
        if secs:
            s["bg"]["rate"] = round(max(0.5, min(1.0, secs / s["seconds"])), 3)

if REVIEW:
    # Every borrowed item on screen gets a corner tag: kit ID + owner, or its licence + OK.
    for s in SHOTS:
        if s.get("reviewTag"):
            continue
        t = None
        if s["kind"] == "photo":
            t = lic_tag(s["photo"])
        elif s["kind"] == "wef":
            t = "CC BY · OK (WEF)"
        elif s["kind"] == "media" and s.get("file"):
            t = lic_tag(s.get("realId"))
        elif s["kind"] == "endscreen":
            t = "CC BY · OK (teaser underlay)"
        for b in (s.get("bg"), s.get("under")):
            if b and not t:
                t = lic_tag(b.get("srcId"))
                if t and s["kind"] in ("flow", "media"):
                    t += " (underlay)"
        if t:
            s["reviewTag"] = t

OVERLAYS.sort(key=lambda o: o["start"])
for i, o in enumerate(OVERLAYS):
    o["id"] = f"o{i + 1:03d}"
    o["props"] = props_of(o["composition"], o.pop("_over"), o["end"] - o["start"] + o["offset"])

edl = {"episode": "02-manaslu-2022", "fps": FPS, "narrationEnd": NARRATION_END, "endScreenSeconds": END_SCREEN,
       "programmeEnd": PROGRAMME_END, "shots": SHOTS, "overlays": OVERLAYS, "dips": DIPS, "signals": SIGNALS, "leaks": LEAKS,
       "chapters": [{"t": t, "title": n} for t, n in CHAPTERS],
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


rows = ["# Episode 02 edit decision list (generated by build_edl.py; do not edit)", "",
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
rows += [f"- PROBLEM: {p}" for p in problems] or ["- no problems"]
(HERE / ("edl_table_review.md" if REVIEW else "edl_table.md")).write_text("\n".join(rows) + "\n")

print(f"{len(SHOTS)} shots, {len(OVERLAYS)} overlays, {len(SIGNALS)} signal drops, programme {mmss(PROGRAMME_END)} ({PROGRAMME_END:.2f} s)")
print(f"AI: {len(clips)} clips, {ai_time:.0f} s; mid-rolls {[mmss(t) for t, _ in MIDROLLS]}")
print("fallbacks:", FALLBACKS or "none")
for p in problems:
    print("PROBLEM:", p)
