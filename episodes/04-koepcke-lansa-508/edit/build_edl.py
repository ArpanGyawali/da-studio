"""Build the episode 04 (LANSA 508 / Juliane Koepcke) edit decision list, chapters and the readable table.

    python build_edl.py          # -> edl.json, edl_table.md, chapters.txt (+ an audit on stdout)

EDIT v1 (7 Dec 2026), forked in spirit from episodes/02-manaslu-2022/edit/build_edl_v5.py (same edl.json schema, read by
remotion/src/Ep04Edit/Episode04.tsx, composition "Ep04-Episode"). Narration: VoxCPM2 English take ep04_en_v2 (14:09),
timeline in ../voice/timeline_en_v2.csv; the Hindi dub (ep04_hi_fit2) keeps the same line starts, so one cut serves both.

Every cut and overlay is anchored to a narration line id (T) or to a phrase inside it (W). Nothing is typed in as a
programme time (playbook §1). There are no Whisper word times for this take yet, so W() places a phrase by its character
position in the line (reported as FALLBACK in the audit); run word timings on Spartan and drop words_en_v2.json here for
exact cues.

Inputs written by other passes (missing ones become labelled placeholders, never a crash):
- ../visuals/ep04_props.json  composition id -> {component, props, seconds, type}   (Remotion cards, maps, quotes)
- media_index.json             key -> {file, kind, seconds, w, h, credit, caption} (stills, AI clips, stock, sfx)

Rules carried (shots.md v3 + CLAUDE.md, 7 Dec 2026): each AI clip once, except the five callbacks in flow/prompts.md;
stills <= 2 uses, >= 90 s apart; "Reconstruction" on the first AI shot of every run (held >= 3 s); stock is illustrative
(no place caption); no photo of her at 17; clean frame (no credits on screen).
"""
from __future__ import annotations

import csv
import difflib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent
TIMELINE = EP / "voice/timeline_en_v3.csv"
LINES = EP / "voice/lines_en.txt"
WORDS = HERE / "words_en_v3.json"
PROPS_FILE = EP / "visuals/ep04_props.json"
MEDIA_FILE = HERE / "media_index.json"
FPS = 30
END_SCREEN = 20.0
AUDIO = "episodes/04/voice/ep04_en_v3.wav"

# ---------------------------------------------------------------------------
# Narration anchors
# ---------------------------------------------------------------------------
TL = {r["id"]: r for r in csv.DictReader(open(TIMELINE, encoding="utf-8"))}
for ln in LINES.read_text(encoding="utf-8").splitlines():
    if "|" in ln:
        i, txt = ln.split("|", 1)
        if i in TL:
            TL[i]["text"] = txt
WJ = json.loads(WORDS.read_text(encoding="utf-8")) if WORDS.exists() else {}
FALLBACKS: list[str] = []


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


def T(i: str, edge: str = "s", off: float = 0.0) -> float:
    r = TL[i]
    return round(float(r["start"] if edge == "s" else r["end"]) + off, 3)


def W(i: str, phrase: str, edge: str = "s", off: float = 0.0) -> float:
    """Time of a phrase inside line i: Whisper words when present, else its character position in the line."""
    r = TL[i]
    a, b = float(r["start"]), float(r["end"])
    wj = WJ.get(i)
    if wj and wj.get("words"):
        target = [_norm(t) for t in phrase.split() if _norm(t)]
        ws = wj["words"]
        toks = [_norm(w["w"]) for w in ws]
        best, bi = 0.0, -1
        for j in range(len(toks) - len(target) + 1):
            sc = sum(difflib.SequenceMatcher(None, toks[j + q], t).ratio() for q, t in enumerate(target)) / len(target)
            if sc > best:
                best, bi = sc, j
        if best >= 0.7:
            w0, w1 = ws[bi], ws[bi + len(target) - 1]
            return round(a + (w0["s"] if edge == "s" else w1["e"]) + off, 3)
    txt = r.get("text", "")
    j = txt.lower().find(phrase.lower())
    if j < 0:
        raise SystemExit(f"anchor {i}/{phrase!r}: not found in the line text")
    FALLBACKS.append(f"{i}/{phrase}")
    if edge == "e":
        j += len(phrase)
    return round(a + (b - a) * j / max(1, len(txt)) + off, 3)


NARRATION_END = max(float(r["end"]) for r in TL.values())

# ---------------------------------------------------------------------------
# Assets
# ---------------------------------------------------------------------------
PROPS = json.loads(PROPS_FILE.read_text(encoding="utf-8")) if PROPS_FILE.exists() else {}
MEDIA = json.loads(MEDIA_FILE.read_text(encoding="utf-8")) if MEDIA_FILE.exists() else {}

# AI clip lengths (flow/CLIP_REVIEW.md) when media_index.json has no entry yet; usable in-range [a, b] seconds.
AI_LEN = {"CANOPY_FALL": 10.0, "CABIN_STORM": 12.0, "SEAT_ROW_FOREST": 10.0, "TRICKLE": 12.0, "CREEK_WALK": 7.9,
          "SANDAL_STEP": 7.9, "SANDAL_STOP": 7.9, "PLANE_CANOPY": 7.9, "THICKET": 6.0, "RIVER_OPEN": 7.9,
          "RIVER_DRIFT": 7.9, "BOAT_BANK1": 12.0, "BOAT_BANK2": 12.0, "BOAT_CLOSE": 7.9, "SHELTER_A": 7.9, "SHELTER_B": 7.9,
          "MEN_ARRIVE": 12.0, "MEN_BOARD": 3.5, "MEN_UNDER_ROOF": 12.0,
          # v3 faceless-figure clips (creator 7 Dec); usable ends checked frame by frame (face readable after these)
          "SEAT_FALL": 7.93, "BANK_STAGGER": 7.93, "WOUND_FUEL": 7.93, "SHELTER_WAIT": 7.93, "EYE_CLOSE": 7.93,
          "RIVER_FACE": 7.93}
AI_DESC = {
    "CANOPY_FALL": "POV straight down into a storm-dark canopy, cloud tearing past",
    "CABIN_STORM": "1970s cabin from behind two seat backs; parcels fall; flash on the wing",
    "SEAT_ROW_FOREST": "An empty row of three seats upside down under lianas, rain",
    "TRICKLE": "Macro: a thin trickle of clear water over roots and leaves",
    "CREEK_WALK": "Low tracking just above a shallow forest creek",
    "SANDAL_STEP": "One foot, one white sandal, taps then steps into brown water",
    "SANDAL_STOP": "The sandal steps through the creek, then stops dead; the other foot bare",
    "PLANE_CANOPY": "Up through a canopy gap: a twin-engine plane passes far above, gone",
    "THICKET": "POV pushing through dense thicket toward light",
    "RIVER_OPEN": "The forest opens onto a wide brown river, open grey sky",
    "RIVER_DRIFT": "Eye level on a broad brown river, banks passing",
    "BOAT_BANK1": "The same boat, the other take: on the beach in rain, slow push",
    "BOAT_BANK2": "A long wooden boat with an outboard on a sand beach at dusk, shelter above",
    "BOAT_CLOSE": "Close: wet wooden stern and an old outboard motor in rain",
    "SHELTER_A": "Inside the palm-roofed shelter at dusk: an outboard motor, then a fuel can",
    "SHELTER_B": "The shelter at night from the riverbank, a low warm glow",
    "MEN_ARRIVE": "Through heavy rain: three dark silhouettes at the clearing's edge",
    "MEN_BOARD": "From behind: two men climb into a small high-wing plane by a river",
    "MEN_UNDER_ROOF": "The men under the roof edge, deeply out of focus, warm glow",
    "SEAT_FALL": "Her row of three seats falling through storm cloud, hair over her face",
    "BANK_STAGGER": "From the side, she staggers up the sand and catches the boat, head down",
    "WOUND_FUEL": "Close from behind her shoulder: the can tips over her arm, her fist clenches",
    "SHELTER_WAIT": "From behind, she sits against a post in the shelter, rain curtain, fast river",
    "EYE_CLOSE": "Extreme close-up of one swollen eye opening to a slit in the rain",
    "RIVER_FACE": "Her broken reflection in the brown river, then her hands cup the water",
}
# Takes rejected in flow/CLIP_REVIEW.md: shown as a placeholder until the new take is indexed.
REJECTED: set[str] = set()
# Clips that may appear twice (flow/prompts.md reuse table); CABIN_STORM is one clip split by a map.
CALLBACKS = {"CANOPY_FALL", "RIVER_OPEN", "BOAT_BANK2", "BOAT_CLOSE", "TRICKLE", "CABIN_STORM"}

# ---------------------------------------------------------------------------
# Builders
# ---------------------------------------------------------------------------
SHOTS: list[dict] = []
OVERLAYS: list[dict] = []
DIPS: list[dict] = []
CHAPTERS: list[tuple[float, str]] = []
MISSING: list[str] = []


def kbd(kb):
    return {"from": list(kb[0]), "to": list(kb[1])}


def _shot(kind: str, start: float, row: str, note: str, **kw) -> dict:
    s = {"id": "", "row": row, "note": note, "start": round(start, 3), "end": None, "kind": kind}
    s.update({k: v for k, v in kw.items() if v is not None})
    SHOTS.append(s)
    return s


def placeholder(start, key, row, note, desc, source="real"):
    """A slot whose media or card is not built yet: a labelled placeholder card (MediaShotView with no file)."""
    MISSING.append(f"{row}: {key} ({desc})")
    return _shot("media", start, row, "PLACEHOLDER: " + note, source=source, key=key, desc=desc)


def comp(start, cid, row, note, over=None, offset=0.0, rate=1.0, push=None, xfade=None):
    p = PROPS.get(cid)
    if not p:
        return placeholder(start, cid, row, note, f"Remotion card to build: {cid}")
    return _shot("comp", start, row, note, composition=cid, component=p["component"], _over=over or {}, offset=offset,
                 rate=rate, push=push, xfade=xfade)


def flow(start, clip, row, note, trim=0.0, rate=1.0, grade=None, flt=2.0, xfade=None, zoom=None, upto=None):
    """upto = last source second this placement may use (keeps a later placement of the same clip fresh)."""
    m = MEDIA.get(f"AI_{clip}")
    if (m is not None and not m.get("file")) or (m is None and clip in REJECTED):
        s = placeholder(start, f"AI_{clip}", row, note, AI_DESC.get(clip, clip), source="real")
        s["_ai"] = clip
        return s
    file = m["file"] if m else f"episodes/04/flow/AI_CLIP_{clip}.mp4"
    secs = (m or {}).get("seconds") or AI_LEN.get(clip, 8.0)
    if upto:
        secs = min(secs, upto)
    return _shot("flow", start, row, note, clip=clip, desc=AI_DESC.get(clip, clip), file=file, trim=trim, rate=rate,
                 _rate0=rate, _len=secs, float=flt, grade=grade, xfade=xfade, zoom=zoom)


def still(start, key, row, note, kb=((1.04, 0, 1), (1.11, 0, -1)), grade="dusk", label=None, portrait=None, xfade=None,
          nolabel=False):
    m = MEDIA.get(key)
    if not m or not m.get("file"):
        return placeholder(start, key, row, note, f"still {key}")
    cap = None if nolabel else (label if label is not None else (m.get("caption") or None))
    s = _shot("media", start, row, note, source="real", key=key, desc=key, file=m["file"], isVideo=False, kb=kbd(kb),
              grade=grade, label=cap, xfade=xfade, _src=key)
    if portrait:
        s["portrait"] = portrait
    return s


def stock(start, key, row, note, trim=0.0, grade="dusk", xfade=None):
    """Free stock video: illustrative only, never a place caption."""
    m = MEDIA.get(key)
    if not m or not m.get("file"):
        return placeholder(start, key, row, note, f"stock clip {key}")
    return _shot("media", start, row, note, source="real", key=key, desc=key, file=m["file"], isVideo=True, trim=trim,
                 grade=grade, xfade=xfade, _srcSecs=m.get("seconds"))


def black(start, note, row="—"):
    return _shot("black", start, row, note, variant="black")


def ovl(start, end, cid, note, over=None, offset=0.0):
    p = PROPS.get(cid)
    if not p:
        MISSING.append(f"overlay {cid} ({note})")
        return
    OVERLAYS.append({"kind": "comp", "id": "", "start": round(start, 3), "end": round(end, 3), "composition": cid,
                     "component": p["component"], "_over": over or {}, "offset": offset, "note": note})


def quote(row, start, end, note):
    ovl(start, end, f"Ep04-Quote-{row}", note)


def tag(row, start, end, note):
    ovl(start, end, f"Ep04-Tag-{row}", note)


def water(state, start, end, note):
    ovl(start, end, "Ep04-Waterline", f"water line: {state} · {note}", {"state": state})


def hard(s, why=""):
    s["cut"] = why or True
    return s


def dip(at, reason, out=0.4, hold=0.1, inn=0.4):
    DIPS.append({"at": round(at, 3), "out": out, "hold": hold, "in": inn, "reason": reason})


def chapter(t, title):
    CHAPTERS.append((round(t, 3), title))


# ===========================================================================
# THE CUT (row numbers = shots.md v3)
# ===========================================================================

# ---- Cold open -------------------------------------------------------------
chapter(0.0, "Christmas Eve, 1971")
flow(0.0, "CANOPY_FALL", "1", "Cold open: POV down into the storm canopy (use 1/2; callback at #34); first 6 s, slowed (dreamlike)", rate=0.9, upto=6.0)
# v3: c02 'still belted to her row of seats' -> SEAT_FALL (0-3.6 s only: her face shows from ~4.4 s, and the end turns to pine)
flow(T("c02", "s", -0.1), "SEAT_FALL", "1b", "c02 'still belted to her row of seats': her seat row falling, hair over her face (0-3.6 s)", upto=3.6)
flow(W("c02", "Of the ninety-two", off=-0.3), "CANOPY_FALL", "1c", "CANOPY_FALL resumes (same placement as #1, source 6 s on) under 92 ON BOARD", trim=6.0)
dip(0.0, "fade up from black", out=0.0, hold=0.0, inn=0.8)
tag("1", T("c01", "s", 1.0), T("c02", "s", -0.2), "her account, 1972")
# Hook (creator 7 Dec): typed date stamp + an altitude counter that freezes at the cut; G1 at the fall resumes from it.
_hook_end = T("c03", "s", -0.1)
ovl(0.0, _hook_end, "Ep04-ColdOpenHook", "Cold-open hook: date stamp + altitude counter, freezes at the cut",
    over={"freezeAt": round(_hook_end - 0.3, 2), "durationSeconds": round(_hook_end, 2)})
ovl(W("c02", "Of the ninety-two", off=-0.15), W("c02", "Of the ninety-two", off=4.25), "Ep04-OneOf92",
    "G4: 92 ON BOARD -> 1 CAME HOME, word by word (holds 4.4 s: build + 2.5 s rule)")
comp(T("c03", "s", -0.1), "Ep04-Card-3", "3", "'Two nights ago… graduation ball': Lima · 22 December 1971, no picture of her")
stock(T("c05", "s", -0.1), "STOCK_95", "5", "'I saw trees below me…': canopy from above, drained and slow (stock, illustrative; CANOPY_FALL is kept whole for #1 and #34)", trim=0.0, grade="mono")
quote("5", T("c05", "s", 0.3), T("c06", "s", -0.1), "'I thought I was dreaming' · Juliane Koepcke, 1972")
hard(black(T("c06"), "'She was not dreaming.' Hard cut to black, wind stops", row="6"), "into silence")
comp(T("c07", "s", -0.2), "Ep04-Map-6b", "6b", "'Her parents taught her…' the 1951 topo sheet fades up dark; tiny x + blue thread")
still(T("p01", "s", -0.1), "M12a", "7", "'Her name is Juliane Koepcke': the adult photo, 2019, B&W (use 1/2)",
      kb=((1.0, 0, 0), (1.05, 0, 0)), grade="bw", label="Juliane Koepcke, 2019", portrait="center")
comp(T("p02", "s", -0.2), "Ep04-Trial-TerrainFlyIn", "8", "T3 tilted push to crash area (approx.) + Panguana (replaces the planned fly-in)")
# Title from the start of p03 (creator, 7 Dec: the title was too short to read and the Hindi note never showed): ~5.3 s,
# the "Audio also in Hindi" note appears at 2.0 s. T3 gives up the time.
comp(T("p03", "s", -0.1), "Ep04-Title", "10", "Title under 'She will have to choose…': DECISION ALTITUDE · LANSA 508, 1971 + 'Audio also in Hindi'")

# ---- Taught by the forest --------------------------------------------------
chapter(T("s01", "s", -0.2), "Taught by the forest")
# Permission-pending photos (M20-M25, Panguana and Wings of Hope, asked Dec 2026): in the swap list, edit/README.md.
still(T("s01", "s", -0.2), "M21", "11", "'German zoologists… Peru': Maria and Hans-Wilhelm Koepcke at work in the Lima museum, c. 1955 (PERMISSION PENDING; M10 kept for #82)",
      kb=((1.0, 0, 0), (1.04, 0, 0)), grade="bw", portrait="center")  # near-square: shown whole, framed, so both faces stay in
still(T("s02", "s", -0.1), "M16", "12", "'Maria… birds': Koepcke's hermit (use 1/2; only the Maria half, creator 7 Dec: was 10 s)", grade="warm",
      label="Koepcke's hermit, named after Maria Koepcke")
still(W("s02", "Her father", off=-0.3), "M06c", "12b", "'Her father, Hans-Wilhelm, studied the forest': Panguana forest, 2004",
      kb=((1.04, 0, 0), (1.1, 0, -1)), grade="warm", nolabel=True)
still(W("s04", "built a research station", off=-0.3), "M05", "13", "'a research station': Panguana, 1971 (framed, small file)",
      kb=((1.0, 0, 0), (1.04, 0, 0)), grade="warm", label="Panguana, 1971", portrait="center")
still(T("s05", "s", -0.1), "M06g", "14", "'the forest was her school': Lupuna tree, Panguana 2004", kb=((1.04, 0, 2), (1.12, 0, -2)),
      label="Panguana, 2004")
comp(T("s06", "s", -0.1), "Ep04-Map-15", "15", "The father's rule: stream -> bigger stream -> river on the topo sheet (a diagram, not her route)")
still(T("s08", "s", -0.1), "M17b", "17-18", "'the birds, and their calls' -> 'You will hear it again': hoatzin, push to the eye (use 1/2)",
      kb=((1.04, 0, 0), (1.5, -4, 3)), grade="dusk", label="Hoatzin, Peru")
flow(T("r01", "s", -0.1), "RIVER_OPEN", "19", "Flash-forward: 'she will reach a river' (use 1/2; kept at #73)")
tag("19", T("r01", "s", 0.8), T("r02", "s", -0.2), "her tenth day… the eleventh, in a 2024 interview")
flow(T("r02", "s", -0.1), "BOAT_CLOSE", "20", "'a boat, with a motor' (use 1/2; bookend at #102b)")
flow(T("r03", "s"), "BOAT_CLOSE", "20", "'She will not take it.' freeze + drain", trim=3.0, rate=0.15, grade="mono")

# ---- The flight ------------------------------------------------------------
chapter(T("s11", "s", -0.2), "The last seats on LANSA")
comp(T("s11", "s", -0.2), "Ep04-Calendar", "22", "Calendar strip 19-20 Dec plan -> 22 ball -> 23 graduation -> 24 flight")
comp(T("s13", "s", -0.1), "Ep04-Board", "23", "Departure board: four FULL, one LANSA · PUCALLPA (no logo)")
still(T("s15", "s", -0.1), "M14b", "24", "The father's warning over a parked Electra, B&W; caption 'a Lockheed Electra'",
      kb=((1.05, 0, 0), (1.12, 1, 0)), grade="bw", label="A Lockheed Electra")
quote("24", W("s15", "Please don't fly", off=-0.2), T("s16", "e", 0.3), "'Any other airline but not Lansa' · her recollection, 2012")
black(T("s17", "s", -0.1), "'I think it will be OK.' dark ground for the quote", row="26")
quote("26", T("s17", "s", 0.2), T("s18", "s", -0.1), "Maria Koepcke, as Juliane recalls")
still(T("s18", "s", -0.1), "M15", "27", "'leaves hours late': a real LANSA Electra in the airline's colours (GFDL, creator approved 7 Dec; replaces the generic M13), framed",
      kb=((1.32, 0, 0), (1.4, 0, 0)), grade="dusk", label="A LANSA Electra, 1968", portrait="center")  # wide strip: scaled up to fill the frame's width
flow(T("s19", "s", -0.1), "CABIN_STORM", "28", "Window seat, her mother beside her: cabin from behind the seats (0-3.5 s of the clip)")
comp(T("s20", "s", -0.1), "Ep04-MapFlight", "29", "Lima -> Pucallpa (approximate route), storm cell, ~15 MIN FROM LANDING")
flow(T("s21", "s", -0.1), "CABIN_STORM", "30", "Presents fall, lightning, the flash on the wing (rest of the clip, one placement split by the map)", trim=3.5)
black(T("s23", "s", -0.1), "'Now it's all over.'", row="32")
quote("32", T("s23", "s", 0.3), T("f01", "s", -0.2), "Maria Koepcke, as Juliane recalls")
tag("32", T("s23", "s", 0.8), T("f01", "s", -0.2), "remembered in several ways")

# ---- The fall --------------------------------------------------------------
chapter(T("f01", "s", -0.1), "The fall")
hard(black(T("f01", "s", -0.1), "'breaks apart in the air': no picture of a break-up; black, low sound, wind", row="33"), "black")
hard(flow(T("f02", "s", -0.1), "CANOPY_FALL", "34", "The canopy POV again, faster (callback 2/2: 'we are back where we started')", trim=2.0,
          rate=1.25), "the fall")
ovl(T("f02", "s", -0.1), T("f02", "s", 3.9), "Ep04-AltitudeDrop", "G1: ~3,000 m -> CANOPY, never arrives; cut on its end")
hard(black(T("f02", "s", 3.9), "cut to black on G1's end; 'My eyes were streaming…'", row="35"), "G1 cut")
quote("35", W("f04", "My eyes were streaming", off=-0.3), T("f05", "s", -0.1), "'my eyes were streaming' · Juliane, 1972")
black(T("f05", "s", -0.1), "BLACK: 'Everything went dark after that.' said on black; 1.25 s digital silence (sound gate G01)", row="35b")
stock(T("f05", "e", 1.33), "STOCK_36", "36", "Soft-eyes wake: a defocused rainforest floor fades up, rain on leaves; sound first", grade="night", xfade=1.5)
flow(W("f06b", "empty seats", off=-0.1), "SEAT_ROW_FOREST", "37", "f06b 'Imagine opening your eyes under a row of empty seats' -> 'upside down beneath the triple seat' F1: the empty seat row under lianas")
tag("37", T("f07", "s", 1.0), T("f08", "s", -0.7), "how long she lay there: her accounts differ")
# Creator 7 Dec: the macro leaf here was weak. Now her POV from the forest floor (blur, swollen left eye, heartbeat,
# double vision) with three stamps timed to the words of f09; they fade before f10.
# Creator 8 Dec: the seat row held too long; the POV now starts on f08 'It is still light.' (3:28).
_ip0 = T("f08", "s", -0.6)
comp(_ip0, "Ep04-InjuryPOV", "39", "Collarbone, eye, glasses: her POV from the forest floor + three stamps (nothing of her body)",
     over={"stamps": [{"key": "Collarbone", "value": "Broken", "at": round(W("f09", "collarbone is broken") - _ip0 + 0.4, 2)},
                      {"key": "One eye", "value": "Swollen shut", "at": round(W("f09", "One eye is swollen") - _ip0 + 0.3, 2)},
                      {"key": "Glasses", "value": "Gone", "at": round(W("f09", "Her glasses are gone") - _ip0 + 0.4, 2)}],
           "stampsOut": round(T("f10", "s", -0.6) - _ip0, 2),
           "durationSeconds": round(T("f11", "s", -0.1) - _ip0 + 0.6, 2)})
# v3: a 3 s cut-in to EYE_CLOSE on 'One eye is swollen shut', then the POV resumes where it would have been (offset)
_ec0 = W("f09", "One eye is swollen", off=-0.15)
flow(_ec0, "EYE_CLOSE", "39e", "f09 'One eye is swollen shut': one swollen eye opens to a slit and closes (no recognisable face)", trim=0.6, upto=3.6, zoom=1.15)  # zoom crops the other eye's inner corner at the right edge
comp(_ec0 + 3.0, "Ep04-InjuryPOV", "39c", "InjuryPOV resumes after the eye cut-in (stamps persist)", offset=round(_ec0 + 3.0 - _ip0, 3),
     over=next(s for s in SHOTS if s["row"] == "39")["_over"])
still(T("f11", "s", -0.1), "M06b", "40", "'a bendy part of a tree': lianas, Panguana forest 2004, slow tilt down",
      kb=((1.1, 0, -4), (1.1, 0, 4)), label="Panguana forest, 2004")
stock(T("f12", "s", -0.1), "STOCK_64", "41", "Darkened canopy texture for 'The plane had left me' (canopy-gap clip, late part; #64 uses its start ~3 min later)", trim=18.0, grade="night")
quote("41", W("f12", "I hadn't left the plane", off=-0.3), T("d01", "s", -0.1), "'The plane had left me' · Juliane, 2021")

# ---- Alone at the wreck ----------------------------------------------------
chapter(T("d01", "s", -0.2), "Alone at the wreck")
comp(T("d01", "s", -0.2), "Ep04-Map-44", "44", "Searching for her mother: crash area (approx.), a faint ellipse on 'miles of forest'")
stock(T("d03", "s", -0.1), "STOCK_45", "45", "'these frogs and these birds': a frog on a leaf, macro (no caption)", grade="dusk")
comp(T("d04", "s", -0.1), "Ep04-Map-46", "46", "'about fifty kilometres away… nobody lives here': line crash zone -> Panguana")
tag("46", T("d04", "s", 1.0), T("d06", "s", -0.2), "~30 miles / ~50 km")
stock(T("d06", "s", -0.1), "STOCK_47", "47", "'the night beside the seats': banana leaves in heavy rain, B&W, darkened to night", grade="night")
stock(T("d07", "s", -0.1), "STOCK_48", "48", "'Christmas Day. The rain stops.': first light, mist over the canopy", grade="warm", xfade=1.2)
comp(T("d08", "s", -0.1), "Ep04-CanopySection", "49", "G2 canopy section: WRECK -> water line -> SEARCH PLANE + CANOPY, the roof closes")
stock(T("d12", "s", -0.1), "STOCK_36", "50", "Darkened forest under 'probably would have stayed' (2nd placement, ~100 s after #36)", trim=20.0, grade="night")
quote("50", W("d12", "probably would have stayed", off=-0.3), T("d14", "s", -0.1), "Juliane, 2010")
flow(T("d14", "s", -0.1), "TRICKLE", "51", "'Only a trickle': macro water over roots (use 1/2; callback under the last line)")
water("A TRICKLE", W("d14", "Only a trickle", off=-0.2), T("l02", "s", -0.2), "the line appears")

# ---- The plan made before ---------------------------------------------------
chapter(T("l02", "s", -0.2), "A plan made before")
comp(T("l02", "s", -0.2), "Ep04-Lens-53", "53", "Lens card: Research: John Leach, survival psychology (2004-2005)")
flow(T("d16", "s", -0.1), "CREEK_WALK", "54", "'starts to walk beside the water': low tracking above the creek")
comp(T("l05", "s", -0.1), "Ep04-Lens-55", "55", "Two-step card: PLAN MADE BEFORE -> USED IN THE CRISIS")
comp(T("l07", "s", -0.1), "Ep04-Map-56", "56", "The three-line diagram returns over her creek; arrow downstream ('a direction')")
flow(T("t01", "s", -0.1), "SANDAL_STEP", "57", "One sandal taps the ground ahead (v2, punch-in crop: one foot only)")
comp(T("t02", "s", -0.1), "Ep04-Sweets", "58", "Thirty dots; four fade per beat for three beats")
tag("58", T("t02", "s", 1.0), T("t04", "s", -0.2), "her account, 2024")
stock(T("t04", "s", -0.1), "STOCK_68", "60", "'The trickle joins a bigger stream': the jungle creek, first part", grade="dusk")
water("A CREEK", T("t04", "s", 0.2), T("t05", "s", -0.2), "the line thickens")

# ---- The planes ------------------------------------------------------------
chapter(T("t05", "s", -0.2), "The planes stop coming")
flow(T("t05", "s", -0.2), "PLANE_CANOPY", "61", "'she hears planes… like a roof': a twin-engine passes far above the gap, gone")
still(T("t08", "s", -0.1), "M07c", "62", "'We could see nothing' over a dark canopy still (Lupuna 2008)", kb=((1.06, 0, 2), (1.12, 0, -1)),
      grade="night", nolabel=True)
quote("62", T("t08", "s", 0.3), T("t10", "s", -0.1), "a searcher, as she reported it, 1973")
still(T("t10", "s", -0.1), "M19b", "63", "King vultures: a wild king vulture, Peru; nothing else", label="A king vulture")
stock(T("t11", "s", -0.1), "STOCK_64", "64", "t11 HOLD: empty forest, white sky through a gap (strangers, not her mother)", grade="mono")
stock(T("t13", "s", -0.1), "STOCK_65", "65", "'she cannot hear them at all': tree tops under a flat grey sky, engine sound fades", grade="mono")
quote("66", W("t14", "not fear", off=-0.3), T("t15", "s", -0.1), "'a boundless feeling of abandonment' · Juliane, 2021")
comp(T("t15", "e", -0.6), "Ep04-MapBeat-Alone", "66b", "G3a chapter pause: her amber marker alone on the creek, crash area (approx.) behind")

# ---- The bird ---------------------------------------------------------------
chapter(T("h01", "s", -0.2), "The bird call")
stock(T("h01", "s", -0.2), "STOCK_68", "68", "'Only the creek': low along the creek again, later part, darker", trim=14.0, grade="night")
flow(T("h01b", "e", 0.2), "SANDAL_STOP", "69", "h01b HOLD -> 'She stops.' HOLD: the sandal stops dead; the call off-screen left",
     trim=1.0)  # v3 plants the foot at ~2.2 s: trim 1 s so the stop lands on "She stops." (h02 at +0.4 s)
still(T("h03", "s", -0.1), "M18", "70", "'Hoatzins… her mother had taught her': hoatzin above the Río Napo", label="A hoatzin", portrait="center",
      kb=((1.0, 0, 0), (1.05, 0, 0)))
comp(T("h05", "s", -0.1), "Ep04-Map-71", "71", "Mini-map large: the creek, the sound ring; on h06 a dashed line hesitates toward the ring")
ovl(T("h06", "s", -0.05), T("h06", "e", 0.5), "Ep04-Trial-TwoLessons", "T1 (trial): FATHER · follow the water / MOTHER · the hoatzin's call")
flow(T("h08", "s", -0.1), "THICKET", "72", "'pushes through the trees, towards the sound': POV through the thicket (0-6 s only)")
water("A SOUND", T("h08", "s", 0.2), T("h09", "s", -0.1), "dashed, off the water")
flow(T("h09", "s", -0.1), "RIVER_OPEN", "73", "'She is standing at a river.' The promise kept: the same picture as r01 (callback 2/2)", trim=0.5)
water("THE RIVER", T("h09", "s", 0.4), T("h10", "s", -0.1), "the river")
still(T("h10", "s", -0.1), "M20", "74", "'Her mother gave her the river': Juliane and her mother in a dugout on the Yuyapichis, 1969 (PERMISSION PENDING; was M17c)",
      kb=((1.03, 0, 0), (1.09, 0, 0)), grade="bw")
flow(T("h11", "s", -0.1), "RIVER_DRIFT", "75", "'she swims, and lets the current carry her': eye level on the river")
comp(T("h12", "s", -0.1), "Ep04-MapBeat-SearchOff", "76", "G3b: her marker on the river; SEARCH AREA fades on 'called off'")

# ---- The boat ---------------------------------------------------------------
chapter(T("b01", "s", -0.2), "The boat")
# Creator 8 Dec: the clip jumps at ~1.5 s and ~4 s (looks like a glitch); keep one continuous part: 4.1-7.6 s, cupped
# hands over the wide river (the river behind is the line's "grows wider").
flow(T("b01", "s", -0.2), "RIVER_FACE", "77", "'the river grows wider' (day 10): her cupped hands over the wide brown river (one continuous part, 4.1-7.6 s; v3, was STOCK_77)", trim=4.1, upto=7.6)
tag("77", T("b01", "s", 0.5), T("b02", "s", -0.1), "her tenth day… the eleventh, in a 2024 interview")
flow(T("b02", "s", -0.1), "BOAT_BANK2", "77b", "'Something is on the bank.' -> 'A boat.' (the focus pull is in the clip's first seconds; 0-3.35 s, slowed)", upto=3.35)
flow(T("b04", "s", -0.1), "SHELTER_A", "79", "'a shelter… an outboard motor… And fuel.': the pan lands on the fuel can")
flow(T("b07", "s", -0.1), "BANK_STAGGER", "80", "'She can hardly stand… maggots in the wound': she staggers up the sand and catches the boat, head down (0-4.9 s; face from ~5 s; no wound shown)", upto=4.9)
still(T("b08", "s", -0.1), "M09b", "80a", "'the river runs fast': Río Pachitea, 2014, darkened",
      kb=((1.04, 0, 0), (1.12, 0, 1)), grade="night", label="Río Pachitea, 2014")
flow(T("b08", "e", 0.3), "BOAT_BANK2", "80b", "b08 HOLD -> 'There is a boat… But it belongs to someone else.' (same placement as #77b, 3.35-6.35 s)", trim=3.35, upto=6.35)
# Creator 8 Dec: from ~6.5 s drops fall into one spot mid-frame (abnormal); the boat now stops at 6.2 s and the rain
# macro takes over earlier, under 'But it belongs to someone else.'
stock(T("b09", "e", -1.35), "STOCK_80c", "80c", "rain on a brown river surface, macro: 'But it belongs to someone else.' + HOLD", grade="dusk")
flow(T("b11", "s", -0.1), "WOUND_FUEL", "83", "'treating their dog's wound with fuel… she does the same': the can tips over her arm, her fist clenches (no wound shown; v3, was M08)", trim=0.3)
comp(T("b12", "s", -0.1), "Ep04-Map-83b", "83b", "Mini-map: her shelter on the Shebonya, fast-flow arrows on the river below")
still(T("b14", "s", -0.1), "M10", "82", "'it was someone else's' over the Pachitea c. 1912, darkened (use 2/2, ~9 min after #11)",
      kb=((1.1, 0, 0), (1.16, 0, 0)), grade="night", nolabel=True)
quote("82", W("b14", "I didn't want to take the boat", off=-0.3), T("b16", "s", -0.1), "Juliane, 1972")
stock(T("b16", "s", -0.1), "STOCK_84", "84", "'the rain comes down hard… She cannot know when.' + HOLD: rain off a thatch roof edge, no music", grade="dusk")

# ---- The men ----------------------------------------------------------------
chapter(T("w03", "s", -0.2), "Voices in the rain")
flow(T("w03b", "s", -0.1), "SHELTER_WAIT", "84b", "w03b 'how would you have felt, hearing a human voice?': from behind, she sits against the post in the rain (0-3.3 s; profile readable from ~3.7 s)", upto=3.3)
black(W("w03b", "human voice", off=0.1), "BLACK: the question ends in the dark; the voices come out of it (MEN_ARRIVE on w04)", row="84c")
flow(T("w04", "s", -0.3), "MEN_ARRIVE", "85", "'like angels': three silhouettes appear in the rain (clip starts on w04, figures at ~2 s)", trim=0.5)
stock(T("w05", "s", -0.1), "STOCK_86", "86", "'they see her… a water spirit': the river at dusk (illustrative)", grade="dusk")
tag("86", T("w05", "s", 0.8), T("w06", "s", -0.2), "three men (1973) · five (2024)")
quote("86", W("w06", "water spirit", off=-0.6), T("w01", "s", -0.1), "'they thought she was the water goddess' · La República, 2012 (translated)")
comp(T("w01", "s", -0.1), "Ep04-Map-86b", "86b", "Map: the Shebonya labelled, the forest workers' camp; Río Pachitea below")
flow(T("w07", "s", -0.1), "MEN_UNDER_ROOF", "87", "'the choice is theirs… they wait for her': the men under the roof edge, warm glow (no blur: creator, 7 Dec, the AI faces are not real people)")
still(T("w11", "s", -0.1), "M07e", "88", "Dark night ground for 'everything they had'", grade="night", nolabel=True)
quote("88", T("w11", "s", 0.2), T("w12", "s", -0.1), "'everything they had' · Juliane, 1972; cassava flour · sugar · salt")
flow(T("w12", "s", -0.1), "SHELTER_B", "88b", "'They help her clean the wound.': the shelter at night, a low glow; no figure")
comp(T("w13", "s", -0.1), "Ep04-Map-89", "89", "Shebonya -> Río Pachitea -> Tournavista")
water("THE PACHITEA", W("w13", "down the river", off=-0.2), W("w13", "This time", off=-0.1), "the big river")
water("FOUND", W("w13", "This time", off=-0.1), T("w14", "s", -0.2), "the line stops, then fades")
still(T("w14", "s", -0.1), "M23", "90", "'Were her parents' lessons enough?' over Panguana station today, 2019 (PERMISSION PENDING; was the M06c 2004 spare)",
      kb=((1.04, 0, 0), (1.1, 0, -1)), grade="dusk")
quote("90", W("w15", "it would not have been possible", off=-0.3), T("w14b", "s", -0.1), "Juliane, 2018 (translated)")
still(T("w14b", "s", -0.1), "M08", "90b", "'Nobody could plan that.' Río Yuyapichis, a different crop, held still (use 2/2)",
      kb=((1.35, -8, 4), (1.37, -8, 4)), grade="dusk", label="Río Yuyapichis, 2012")
still(T("u01", "s", -0.1), "M07a", "76b", "Subscribe line over a slow canopy still (Panguana camp 2008)", grade="dusk", nolabel=True)
ovl(T("u01", "s", 0.3), T("u01", "e", 0.4), "Ep04-Subscribe", "One real decision. Every episode. + Subscribe")

# ---- Rescue and search -------------------------------------------------------
chapter(T("a01", "s", -0.2), "The search")
comp(T("a01", "s", -0.2), "Ep04-Map-91", "91", "Small plane Tournavista -> Pucallpa; pilot: Jerrie Cobb")
stock(T("a02", "s", -0.1), "STOCK_91b", "91b", "'she sees her father' BEAT: slow warm light through leaves; no picture of him", grade="warm", xfade=1.0)
quote("92", W("a03", "There are, clearly", off=-0.3), T("a18", "s", -0.1), "Hans-Wilhelm Koepcke, 1972 (a longer card, held >= 4 s)")
comp(T("a18", "s", -0.1), "Ep04-Card-98", "98", "Typed card: LANSA Electra · Cusco · 1970 · 1 survived · poor maintenance -> 1972: licence lost")
comp(T("a23", "s", -0.1), "Ep04-Card-100", "100", "Official report on Flight 508: not public")
comp(T("a04", "s", -0.1), "Ep04-Map-44", "44r", "'other people had lived through the crash': the crash zone map returns (comp reuse, not a still)")
still(T("a04", "e", 0.1), "M24", "93w", "'A mission pilot…': Bob Weninger by a wing (Wings of Hope archive, small: framed; PERMISSION PENDING)",
      kb=((2.6, 0, 0), (2.75, 0, 0)), grade="bw", portrait="center")  # 225 px original: scaled up inside the frame
flow(W("a05", "to fly with him", off=-0.6), "MEN_BOARD", "93a", "'asked the men… to fly with him': the plane's side, engine starting (4-7.9 s; creator 7 Dec: the opening's floating door looked wrong)", trim=4.0)
comp(T("a06", "s", -0.1), "Ep04-Map-93", "93", "Plane backtracks her route low over the map; Bob Weninger, Wings of Hope")
quote("93", W("a06", "great fear of airplanes", off=-0.3), T("a07", "e", 0.2), "'great fear of airplanes' · FAA Aviation News, 1972")
comp(T("a09", "s", -0.1), "Ep04-Map-94", "94", "Day after day: three search-plane icons cross the canopy, find nothing")
comp(T("a10", "s", -0.1), "Ep04-Map-95", "95", "Shelter -> flight path -> a glint -> HOLD -> '5 min flying' ring with the crash zone inside")
quote("95", W("a11", "just five minutes", off=-0.3), T("a13", "s", -0.1), "'just five minutes' flying time' · ICAO Bulletin, 1972")
# 'no sign of life' lands on the one real piece of the plane we can show: a door said to be from 508, reused in a wall
# near the Carretera Marginal (Commons, 2004; creator's pick M01, 7 Dec). Slow push onto the door only, B&W.
still(T("a13", "s", -0.1), "M01", "96a", "'no sign of life': a door said to be from Flight 508, reused in a wall (photo 2004); push onto the door only",
      kb=((1.8, 23.0, 5.8), (2.0, 25.6, 6.5)), grade="bw", label="Said to be a door of Flight 508 · photo, 2004")
stock(T("a14", "s", -0.1), "STOCK_95", "96", "'at least twelve… died before anyone reached them': distant aerial canopy, illustrative (never the site); no music (from 8 s: #5 used its start)", trim=8.0, grade="mono")
tag("96", T("a14", "s", 0.2), T("a14", "e", 0.4), "a searcher's estimate, in her 1973 account")
still(T("a15", "s", -0.1), "M25", "96m", "'They died before anyone reached them.' + HOLD 3: the Alas de Esperanza memorial Pucallpa built for the victims, 1972 (small: framed; PERMISSION PENDING)",
      kb=((2.05, 0, 0), (2.15, 0, 0)), grade="bw", portrait="center")
comp(T("a24", "s", -0.1), "Ep04-Map-96b", "96b", "'called for her mother': the crash zone alone, very dark, fading")
# Creator 7 Dec: the hummingbird held too long (14 s). Now: a17 on the night forest, the bird only on a17b, then the
# rest of the HOLD on black (silence).
still(T("a17", "s", -0.1), "M07e", "97a", "'She was found on the twelfth of January.' dark night forest (use 2/2, ~3 min after #88)",
      kb=((1.04, 0, 0), (1.08, 0, 0)), grade="night", nolabel=True)
still(T("a17b", "s", -0.1), "M16", "97", "'a hummingbird carries her name' (use 2/2, ~12 min after #12)",
      kb=((1.04, 0, 0), (1.1, 0, -1)), grade="dusk", label="Koepcke's hermit")
black(T("a17b", "e", 2.0), "HOLD: silence on black before the question", row="97b")

# ---- The question -----------------------------------------------------------
chapter(T("e01", "s", -0.2), "Would you take it?")
rw = stock(T("e01", "s", -0.1), "RW_REWIND", "101", "The Rewind (make_rewind.ps1): #87 -> #79 -> #73 -> #61 -> #51 -> #37 backwards, landing on the boat (#77b)", grade=None)
rw["_ai"] = True  # AI footage: carries the Reconstruction tag for the run it starts
flow(T("e02", "s", -0.1), "BOAT_BANK1", "102", "'You are seventeen… There is a boat in front of you.' The same boat, the other take (no repeated footage), slow push")
ovl(T("e02", "s", 0.2), T("e04", "e", 0.6), "Ep04-Trial-JourneyStrip-3", "T2 (trial, 3 stops): CRASH -> RIVER -> FOUND")
flow(T("e05", "s", -0.1), "BOAT_CLOSE", "102b", "'But it belongs to someone else. Would you take it?' the motor and stern, frozen (bookend of #20)",
     trim=4.0, rate=0.12)
ovl(T("e06", "e", 0.2), T("m01", "s", -0.6), "Ep04-Comment", "What would you have done? Take the boat, or leave it?")
hard(comp(T("m01", "s", -0.3), "Ep04-Remembrance", "105", "Memorial: white on black, silent, HOLD 5"), "memorial")
still(T("z02", "s", -0.1), "M22", "107", "'Doctor Juliane Diller': with her husband Erich at Panguana, 2023, colour (PERMISSION PENDING; was M12b)",
      kb=((1.03, 0, 0), (1.08, 0, -1)), grade="warm", label="Juliane and Erich Diller, Panguana, 2023")
flow(T("z05", "s", -0.1), "TRICKLE", "109", "'I survived because I knew it': the trickle returns (callback 2/2)", trim=5.0, rate=0.8)
water("FADING", T("z05", "s", 0.3), T("z05", "e", 0.5), "one last fading trickle")
black(T("z05", "e", 0.5), "After the last line: black, then the quote card; the trickle sound, then silence", row="110")
quote("110", T("z05", "e", 0.6), T("z05", "e", 4.4), "'I survived because I knew it' · Juliane Koepcke, 2013 (translated)")
END_FROM = T("z05", "e", 4.6)
_shot("endscreen", END_FROM, "—", "End screen, neutral channel layout (no next-episode teaser)",
      props={"brand": "DECISION ALTITUDE", "leftLabel": "Watch next", "rightLabel": "Recommended for you", "rightTitle": "",
             "showGuides": False},
      teaserDesc="", teaserFrom=0.0, teaserSeconds=0.0, noTeaser=True)
dip(END_FROM, "fade to the end screen", out=1.2, hold=0.1, inn=0.6)

# ===========================================================================
# Resolve: contiguous shots, durations, rates, transitions, ids
# ===========================================================================
SHOTS.sort(key=lambda s: s["start"])
PROGRAMME_END = round(END_FROM + END_SCREEN, 3)
for i, s in enumerate(SHOTS):
    s["id"] = f"s{i + 1:03d}"
    s["end"] = round(SHOTS[i + 1]["start"], 3) if i + 1 < len(SHOTS) else PROGRAMME_END
    s["seconds"] = round(s["end"] - s["start"], 3)
problems: list[str] = []

for prev, s in zip(SHOTS, SHOTS[1:]):
    if s.get("xfade") is not None or s.get("cut") or "endscreen" in (s["kind"], prev["kind"]) or "black" in (s["kind"], prev["kind"]):
        continue
    x = 0.5 if "comp" in (s["kind"], prev["kind"]) else 0.6
    x = min(x, round(prev["seconds"] * 0.35, 2), round(s["seconds"] * 0.35, 2))
    if x >= 0.3:
        s["xfade"] = x
for prev, s in zip(SHOTS, SHOTS[1:]):
    if s.get("xfade"):
        prev["_tail"] = s["xfade"]

for s in SHOTS:
    tail = s.pop("_tail", 0.0)
    if s["kind"] == "comp":
        p = PROPS[s["composition"]]
        s["compSeconds"] = round(s["seconds"] * s["rate"] + s["offset"], 3)
        props = dict(p.get("props", {}))
        props.update(s.pop("_over"))
        props["durationSeconds"] = round(max(1.0, s["compSeconds"]), 3)
        s["props"] = props
    elif s["kind"] == "flow":
        avail = s.pop("_len") - s["trim"]
        need = (s["seconds"] + tail) * s.pop("_rate0")
        if need > avail + 0.05:
            k = max(0.55, avail / (s["seconds"] + tail))
            if k < s["rate"]:
                s["rate"] = round(k, 3)
            if avail / (s["seconds"] + tail) < 0.55:
                problems.append(f"{s['id']} #{s['row']} AI {s['clip']}: {avail:.1f} s of clip for {s['seconds'] + tail:.1f} s (holds its last frame)")
            elif s["rate"] < 0.8 and s["rate"] < s.get("_req", 1.0):
                problems.append(f"{s['id']} #{s['row']} AI {s['clip']}: slowed to {s['rate']}x to fill the slot")
        s["ramp"] = [{"at": 0, "rate": s["rate"]}]
        s["sourceSeconds"] = round(s["trim"] + (s["seconds"] + tail) * s["rate"], 2)
    elif s["kind"] == "media" and s.get("isVideo"):
        secs = s.pop("_srcSecs", None)
        if secs:
            avail = secs - s.get("trim", 0.0)
            s["rate"] = round(max(0.5, min(1.0, avail / (s["seconds"] + tail))), 3)
            if avail / (s["seconds"] + tail) < 0.75:
                problems.append(f"{s['id']} #{s['row']} {s['key']}: slowed to {s['rate']} ({avail:.1f} s for {s['seconds']:.1f} s)")
    s.pop("_srcSecs", None)
    s.pop("_rate0", None)
    s.pop("_len", None)

# "Reconstruction" on the first AI shot of every run (an AI shot after a non-AI shot), held >= 3 s.
prev_ai = False
for s in SHOTS:
    ai = s["kind"] == "flow" or bool(s.get("_ai"))
    if ai and not prev_ai:
        s["recon"] = True
        if s["seconds"] < 3.0:
            problems.append(f"{s['id']} #{s['row']}: Reconstruction tag only {s['seconds']:.1f} s (rule: >= 3 s)")
    prev_ai = ai
    s.pop("_ai", None)

# The water-line mini-map and the Reconstruction tag share the bottom-left corner: the map waits for the tag (3.5 s).
RECON_SECONDS = 3.5
for o in OVERLAYS:
    if o["composition"] != "Ep04-Waterline":
        continue
    for s in SHOTS:
        if s.get("recon") and s["start"] - 0.01 <= o["start"] < s["start"] + RECON_SECONDS:
            o["start"] = round(min(s["start"] + RECON_SECONDS + 0.2, o["end"] - 1.5), 3)
            o["note"] += " (waits for the Reconstruction tag)"

OVERLAYS.sort(key=lambda o: o["start"])
for i, o in enumerate(OVERLAYS):
    o["id"] = f"o{i + 1:03d}"
    props = dict(PROPS[o["composition"]].get("props", {}))
    props.update(o.pop("_over"))
    props["durationSeconds"] = round(max(1.0, o["end"] - o["start"] + o["offset"]), 3)
    o["props"] = props

src_of = {s["id"]: s.pop("_src", None) for s in SHOTS}

edl = {"episode": "04-koepcke-lansa-508", "fps": FPS, "narrationEnd": NARRATION_END, "endScreenSeconds": END_SCREEN,
       "programmeEnd": PROGRAMME_END, "audio": AUDIO, "shots": SHOTS, "overlays": OVERLAYS, "dips": DIPS, "signals": [],
       "leaks": [], "chapters": [{"t": t, "title": n} for t, n in CHAPTERS]}
(HERE / "edl.json").write_text(json.dumps(edl, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


# ===========================================================================
# Chapters, table, audit
# ===========================================================================
def mmss(t: float) -> str:
    t = max(0.0, t)
    return f"{int(t // 60)}:{t % 60:04.1f}"


ch = sorted(CHAPTERS)
for (a, _), (b, n) in zip(ch, ch[1:]):
    if b - a < 10:
        raise SystemExit(f"chapters closer than 10 s: {n}")
(HERE / "chapters.txt").write_text("\n".join(f"{int(t // 60)}:{int(t % 60):02d} {n}" for t, n in ch) + "\n", encoding="utf-8")

# AI use counts: each clip once, callbacks twice (a placement split across lines counts once: same row prefix).
ai_rows: dict[str, set] = {}
for s in SHOTS:
    if s["kind"] == "flow":
        ai_rows.setdefault(s["clip"], set()).add(s["row"].rstrip("b") if s["clip"] == "BOAT_BANK2" and s["row"] == "80b" else s["row"])
for clip, rows in ai_rows.items():
    rows = {("77b" if r in ("77b", "80") else r) for r in rows}
    if clip == "CANOPY_FALL":
        rows = {("1" if r in ("1", "1c", "5") else r) for r in rows}
    if clip == "CABIN_STORM":
        rows = {"28"}
    lim = 2 if clip in CALLBACKS else 1
    if len(rows) > lim:
        problems.append(f"AI {clip} used {len(rows)}x ({', '.join(sorted(rows))}); limit {lim}")
# Stills: <= 2 uses, >= 90 s apart (a crop of the same file is the same photo).
uses: dict[str, list[float]] = {}
for s in SHOTS:
    k = src_of.get(s["id"])
    if k:
        uses.setdefault(k, []).append(s["start"])
for k, ts in uses.items():
    if len(ts) > 2:
        problems.append(f"still {k} used {len(ts)}x")
    if len(ts) == 2 and ts[1] - ts[0] < 90:
        problems.append(f"still {k}: second use only {ts[1] - ts[0]:.0f} s after the first")
for s in SHOTS:
    if s["seconds"] < 1.2 and s["kind"] not in ("black", "endscreen") and not s.get("cut"):
        problems.append(f"{s['id']} #{s['row']}: only {s['seconds']:.2f} s on screen")
ai_secs = sum(s["seconds"] for s in SHOTS if s["kind"] == "flow")

rows_md = ["| id | start | len | row | kind | source | note |", "| --- | --- | --- | --- | --- | --- | --- |"]
for s in SHOTS:
    src = s.get("composition") or s.get("clip") or s.get("key") or s.get("variant") or ""
    rows_md.append(f"| {s['id']} | {mmss(s['start'])} | {s['seconds']:.1f} | {s['row']} | {s['kind']} | {src} | {s['note']} |")
ov_md = ["| id | start | end | composition | note |", "| --- | --- | --- | --- | --- |"]
for o in OVERLAYS:
    ov_md.append(f"| {o['id']} | {mmss(o['start'])} | {mmss(o['end'])} | {o['composition']} | {o['note']} |")
audit = [f"- Programme {mmss(PROGRAMME_END)} (narration {mmss(NARRATION_END)} + {END_SCREEN:.0f} s end screen), "
         f"{len(SHOTS)} shots, {len(OVERLAYS)} overlays, AI on screen {ai_secs:.0f} s ({ai_secs / 60:.1f} min)",
         f"- Placeholders / missing ({len(MISSING)}): " + ("; ".join(MISSING) if MISSING else "none"),
         f"- Phrase anchors placed by character position (no word times yet): {len(FALLBACKS)}",
         f"- Problems ({len(problems)}):"] + [f"  - {p}" for p in problems]
(HERE / "edl_table.md").write_text(
    "# Ep04 edit v1: the cut (written by build_edl.py; do not edit by hand)\n\n## Audit\n" + "\n".join(audit)
    + "\n\n## Shots\n" + "\n".join(rows_md) + "\n\n## Overlays\n" + "\n".join(ov_md) + "\n\n## Chapters\n"
    + "\n".join(f"- {int(t // 60)}:{int(t % 60):02d} {n}" for t, n in ch) + "\n", encoding="utf-8")
print("\n".join(audit))
