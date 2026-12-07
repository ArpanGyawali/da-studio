# Shot list: LANSA 508, Christmas Eve 1971: the girl who woke up in the air

Draft v3 (26 Nov 2026, after the external review), keyed to `script.md` draft v3 line IDs. v2 snapshot:
`research/shots_v2.md`; v1: `research/shots_v1.md`.
Times are the script's v3 computed estimates: re-time from the narration (playbook §1, never hard-code). ~112 visuals
over ~15:59 (one per ~8.5 s). **Shot numbers are kept from v1/v2** where the shot survives; new rows carry a letter.
Removed in v3: #9 (p03 creek AI), #31 (AI_WING_FLASH: the flash is now the end of the cabin clip), #36/#39 (AI_POV_SOFT
cut: waking is a sensory insert), #59 (t03 cut), #81 (lens 2 graphic: lens 2 removed by the creator), #106 (z01 Herzog
reworded; no Herzog row).
Mix target: Remotion maps/cards/graphics ~45 % (the 1951 topo sheets are the backbone); Commons stills ~22 %;
AI (Veo) **15 clips, 28 placements, ~2:00 on screen** (budget ≤15 clips, each ≤2 uses, ~2 min); sensory inserts
(free stock/OWN) ~8 %.

**IDs:** M = `visuals/real_media.md`. AI = `AI_<ID>` → `flow/AI_CLIP_<ID>.mp4` (prompts below; move them to
`flow/prompts.md` when the Flow work starts). RG = Remotion graphic (to build in `remotion/src/Ep04/`). OWN = creator.

## Visual modes (v3)
Every shot is tagged with one mode. The edit rotates them so the viewer gets **new visual information every 20–30 s**,
and never sees two AI shots of the same forest stage back to back.

| Mode | Tag | What it is | Rules |
| --- | --- | --- | --- |
| Historical evidence | **H** | Real photos of real places and things (Commons stills M5–M19), the 1951–52 US Army topo sheets (M3/M4), the adult Juliane (M12, 2019), documents | Honest captions with place and year. Never captioned as the event unless it is |
| Reconstruction | **R** | Veo clips (AI_*) | "Reconstruction" label on the first AI shot of every run (any AI shot that follows a non-AI shot), held ≥3 s; also on any AI shot that could be mistaken for a real photo of the event (the wreck reveal #96). Never graded, captioned or cut to look like archive (no film scratches, no 4:3 crop, no date stamps). No figure that is her; no faces; nothing that reads as a body |
| Information graphics | **G** | Remotion maps, the water line, quote cards, tags, the lens card, the remembrance card | Hold ≥ build + 2.5 s (+0.3 s per map label). Every location that is not exact is a soft zone with "approx." |
| Sensory inserts | **S** | Short sound-led details: macro rain, leaves, water, texture; free stock (Pexels/Pixabay/Mixkit) or the creator's own (OWN) | Illustrative only: never captioned as Peru or as the real place. Used for holds where sound replaces narration |

**The forest must evolve** (no run of near-identical rainforest shots). Seven stages, each with its own look:
| Stage | Where | Look | Lines |
| --- | --- | --- | --- |
| F1 Crash forest | the wreck | dark, tangled lianas, rain, green-black, high contrast | f05–d15 |
| F2 Creek understory | the first days | low, ankle height, roots, thin light, small water | d16–t04 |
| F3 Canopy and sky | the planes, the vultures | looking up; gaps; grey, empty sky | t05–t15 |
| F4 Thicket | the bird | dense, close, leaves brushing the lens, no water | h01b–h08 |
| F5 River | the reveal | wide, open, grey light, clear focus (geography) | h09–b01 |
| F6 Bank and shelter | the boat | human-made objects, dusk, rain, wood and metal | b02–b17 |
| F7 Night and people | the men | rain, night, silhouettes at a distance, warm glow | w03–w13 |

**Soft-eyes POV** (out of focus, one side narrowed) only where her limits matter: waking (#36), the bird call (#69),
the first sight of the boat (#77b), the voices (#85). Geography is always wide and clear (r01, h09, maps).
**The water line** changes only at meaningful moments: trickle (d14) → creek (t04) → dashed, she leaves the water (h08)
→ river (h09) → Pachitea (w13) → FOUND: the line stops (w13). One last faint return (z04). Between those moments the
mini-map is hidden.

**Rules applied (CLAUDE.md, playbook §3–4, craft upgrade R5, R11):**
- **Photos of Juliane at 17** (rule loosened 7 Dec 2026, CLAUDE.md): allowed only from a free licence or the family's
  written permission (Panguana request pending); never the *Life*/*Stern*/AP press photos. Until one arrives: Her only image is the adult 2019 set (M12),
  B&W optional, ≤2 uses, ≥90 s apart. **AI figure of her (creator, 7 Dec 2026, loosened so viewers can connect with
  her):** allowed as a faceless figure (from behind, far away, in silhouette, or hands/feet/arm close-ups), labelled
  "Reconstruction", never a recognisable face, never a name card over the figure, never sexualised (covered, filthy
  documentary look), never a resting/lifeless shape. Injuries are implied (shadow, a fly, a flinch, sound), never shown
  in graphic detail: no visible maggots or open wound (respect for a living person; YouTube's graphic-injury limits).
  Still in use: POV and the one-sandal shots (AI_SANDAL_STEP/STOP).
- Never: the wreck with remains, the seat rows the vultures led her to, any recovery image, figures lying still,
  any 1972 press photo, Herzog film frames, the LANSA Electra GFDL photo (M15). The Electra is always a generic SDASM
  photo captioned "a Lockheed Electra" (M13, M14), never "OB-R-941" or "LANSA".
- Clean frame: no credits or source lines on screen (credits → pinned comment). Kept: "Reconstruction" on the first AI
  shot of every run (edit 9, 4 Dec), disputed-fact tags, attributions, one research label for the one lens.
- Stills ≤2 uses, ≥90 s apart (ledger at the end). No day counter (ep03 used one).
- Disclosure: tick YouTube "altered or synthetic content" (AI narrator + realistic Veo clips).

## Recurring Remotion devices (build once, reuse)
| RG | What | Notes |
| --- | --- | --- |
| RG_WATERLINE | Bottom-left mini-map on the 1951 topo sheet (M3/M4, dark grade) + one mono tag line. A thin blue line grows and thickens; a soft running-water sound rises with it | States: "FOLLOWING: A TRICKLE" (d14) → "A CREEK" (t04) → "A SOUND" (line goes dashed, off the water, h08) → "THE RIVER" (h09) → "THE PACHITEA" → "FOUND" (w13: the line stops, then fades). Returns once as a fading trickle (z04). Hidden between states |
| RG_MAP_TREK | Full-frame map on M3 + M4, joined: crash zone (approx.), the creek, the hoatzin turn (a soft zone, not a pin), the Shebonya shelter, Río Pachitea, Tournavista, Puerto Inca, Panguana/Río Yuyapichis | No route line drawn as exact: "her route (approximate)" |
| RG_MAP_FLIGHT | Peru relief (SRTM/Natural Earth, PD): Lima → Pucallpa line, a storm cell, "~15 MIN FROM LANDING" | "approximate route" |
| RG_QUOTE | 2–5-word verbatim punchline + small attribution with the year | translations marked "(translated)" |
| RG_TAG | Small disputed-fact tag, bottom-right | as written in the script |
| RG_LENS | Paper card (forest green), label, one two-step card | Lens 1 only: "PLAN MADE BEFORE" → "USED IN THE CRISIS". (v3: no lens 2 graphic) |
| RG_CARD | Single line card over darkened footage | "Lima · 22 December 1971" (c03), "Official report on Flight 508: not public" (a23) |
| RG_REMEMBRANCE | White on black, silent | "In memory of the 91 people who died on LANSA Flight 508 · 24 December 1971" (wording: creator) |
| RG_COMMENT | Comment prompt card | "What would you have done? Take the boat, or leave it? Tell us in the comments." |

**Graphics from `GRAPHICS_PROPOSAL.md` (built 7 Dec 2026, `remotion/src/Ep04/`, folder `Ep04-Koepcke1971` in Studio).**
Each replaces a weaker planned shot; times in each composition are seconds from its own start, set from the recorded
narration. Trial extras are separate overlays/swaps: switch one off and the planned shot underneath stays.

| G | Row | Composition | Type | On screen (≤3 labels) |
| --- | --- | --- | --- | --- |
| G4 | #1 (c02) | `Ep04-OneOf92` | overlay (alpha) | `92 ON BOARD` → `1 CAME HOME` (amber 1), word by word with the voice |
| G1 | #34 (f02) | `Ep04-AltitudeDrop` | overlay (alpha) | right-edge scale: `~3,000 m` · `CANOPY` · small `estimates vary`; amber marker drops, never reaches the canopy |
| G2 | #49 (d08–d11) | `Ep04-CanopySection` | full frame | side slice of forest: `WRECK` (grey block) → water line → `SEARCH PLANE` + `CANOPY`, the roof closes |
| G3a | #66b (t15 HOLD) | `Ep04-MapBeat-Alone` | full frame (RG_MAP_TREK) | her amber marker on the creek; `crash area (approx.)` |
| G3b | #76 (h12 HOLD) | `Ep04-MapBeat-SearchOff` | full frame (RG_MAP_TREK) | marker on the river; `SEARCH AREA` zone fades on "called off" |
| T1 (trial) | #71 (h06) | `Ep04-Trial-TwoLessons` | overlay (alpha) | `FATHER · follow the water` / `MOTHER · the hoatzin's call` |
| T2 (trial) | #102 (e02–e04) | `Ep04-Trial-JourneyStrip` (5 stops) or `-3` (3 stops) | overlay (alpha) | `CRASH → CREEK → RIVER → HUT → FOUND`; the 5-stop version breaks the ≤3-label rule: judge in the cut |
| T3 (trial) | #8 (p02–p03) | `Ep04-Trial-TerrainFlyIn` | full frame | tilted push to `crash area (approx.)` + `Panguana`; swap for the planned fly-in only if that looks flat |

Map base: until M3/M4 are converted, RG_MAP_TREK draws a schematic placeholder tagged "placeholder map" (positions not
surveyed); swap `MAP_SRC` in `remotion/src/Ep04/compositions.tsx` and re-pin the positions before any final render.

## Shots

| # | Time | Line | Mode | What is on screen | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0:00 | c01–c02 "wakes up in the air… still belted" | R+G | Black → POV straight down into a storm-dark canopy from high, cloud tearing past, slow spin. No seat, no figure. On c02's second sentence: G4 overlay `92 ON BOARD` → `1 CAME HOME` (amber 1), centred, word by word with the voice, fades before c03 | AI_CANOPY_FALL (1/2) + `Ep04-OneOf92` (G4) | Reconstruction · tag "her account, 1972" |
| 3 | 0:10 | c03 "graduation ball" | G | Darkened frame, one small line: "Lima · 22 December 1971" (no picture of her, no dancers) | RG_CARD over dark texture | No |
| 5 | 0:14 | c05 "I saw trees below me…" | R+G | "I thought I was dreaming" · Juliane Koepcke, January 1972, over the canopy clip slowed | RG_QUOTE + AI_CANOPY_FALL (same placement) | Reconstruction |
| 6 | 0:21 | c06 "She was not dreaming." | — | Hard cut to black; wind stops | — | No |
| 6b | 0:23 | c07–c08 "Her parents taught her… what to trust" | H | Black → the 1951 topo sheet fades up, dark; one tiny "x" (crash area, approx.), a thin blue thread beside it; nothing moves | M3/M4 | No |
| 7 | 0:31 | p01 "Her name is Juliane Koepcke…" | H | Juliane Koepcke, 2019, B&W, slow push; caption "Juliane Koepcke, 2019" | M12 (1/2) | No |
| 8 | 0:40 | p02–p03 the paradox; "She will have to choose, again and again, with no one to ask" | G | Relief fly-in to the Pachitea–Yuyapichis area; two soft zones: "crash area (approx.)" and "Panguana", a line between them. *Trial T3:* `Ep04-Trial-TerrainFlyIn` (tilted push) replaces this only if the planned fly-in looks flat | RG_MAP_TREK on M3/M4 | No |
| 10 | 0:50 | p04 + title | G | DECISION ALTITUDE · LANSA 508, 1971 | RG | No |
| 11 | 0:58 | s01 "German zoologists… Peru" | H | Río Pachitea, c. 1912, slow pan; caption "Río Pachitea, c. 1912" | M10 (1/2) | No |
| 12 | 1:03 | s02 "Maria… birds" | H | Koepcke's hermit; caption "Koepcke's hermit, named after Maria Koepcke" | M16 (1/2) | No |
| 13 | 1:10 | s04 "Panguana" | H | Panguana research station, 1971; caption "Panguana, 1971" | M5 (1/1) | No |
| 14 | 1:17 | s05 "the forest was her school" | H | Lupuna tree, Panguana, 2004 | M6 Lupuna-2004-1 (1/1) | No |
| 15 | 1:22 | s06–s07 the father's rule | G | Three blue lines join on the topo sheet: stream → bigger stream → river (diagram, not her route) | RG on M3 | No |
| 16 | 1:30 | s07 (end) | S | Creator's hands tracing a river on a printed 1951 sheet, Kathmandu desk (optional) | OWN | No |
| 17 | 1:35 | s08–s09 the hoatzin | H | Hoatzin, Manu NP, Peru | M17 (1/2) | No |
| 18 | 1:45 | s10 "You will hear it again." | H | Same photo, slow push to the bird's eye; the call only if a free-licence recording is cleared | M17 (same placement) | No |
| 19 | 1:49 | r01 "About ten days from now… a river" | R | Wide and clear: a fast brown river from a high bank, forest walls both sides (geography, not POV) | AI_RIVER_OPEN (1/2) | Reconstruction · tag "her tenth day, as she later reconstructed it · the eleventh, in a 2024 interview" |
| 20 | 1:55 | r02–r03 "a boat, with a motor… She will not take it." | R | Close: the wet wooden stern and the old outboard motor, the fast river behind; freeze, desaturate on r03 | AI_BOAT_CLOSE (1/2) | Reconstruction |
| 22 | 2:05 | s11–s12 Lima, graduation, the booking | G | Calendar strip: 19–20 Dec "Maria's plan" → 22 Dec "ball" → 23 Dec "graduation" → 24 Dec "flight" | RG (S6) | No |
| 23 | 2:18 | s13 "Only one airline still had seats" | G | Departure-board card: four lines "FULL", one line "LANSA · PUCALLPA" (no logo) | RG | No |
| 24 | 2:24 | s15–s16 the father's warning; "He had a reason." | H+G | "Any other airline but not Lansa" · her recollection, 2012, over a Lockheed Electra in a hangar, B&W; caption "a Lockheed Electra" | M14 (1/1) + RG_QUOTE | No |
| 26 | 2:35 | s17 "I think it will be OK." | G | Dark texture; "I think it will be OK" · Maria Koepcke, as Juliane recalls | RG_QUOTE | No |
| 27 | 2:39 | s18 "leaves hours late" | H | A Lockheed Electra in flight; caption "a Lockheed Electra" | M13 (1/1) | No |
| 28 | 2:44 | s19 window seat, her mother beside her | R | 1970s turboprop cabin from behind two seat backs at a window, grey cloud; no faces, no heads | AI_CABIN_STORM (1/2) | Reconstruction |
| 29 | 2:49 | s20 "fifteen minutes before landing" | G | Lima → Pucallpa, approximate line; storm cell; "~15 MIN FROM LANDING" | RG_MAP_FLIGHT | No |
| 30 | 2:54 | s21–s22 presents fall; "a bright light on the wing" | R | Same cabin, later section: parcels slide from the racks, lightning; ends on the oval window, a white flash on the wing (v3: replaces AI_WING_FLASH) | AI_CABIN_STORM (2/2) | Reconstruction |
| 32 | 3:04 | s23 "Now it's all over." | G | Black; "Now it's all over" · Maria Koepcke, as Juliane recalls · tag "remembered in several ways" | RG_QUOTE | No |
| 33 | 3:09 | f01 "breaks apart in the air" | — | No picture of a break-up. Black, a deep low sound, then wind | — | No |
| 34 | 3:12 | f02 "falling, in her row of three seats" | R+G | The canopy POV again, faster spin, then whiteness. G1 overlay: thin altitude scale on the right edge, amber marker drops from `~3,000 m` toward a green `CANOPY` line (small `estimates vary`); cut to white before it arrives | AI_CANOPY_FALL (2/2) + `Ep04-AltitudeDrop` (G1, replaces the tag) | Reconstruction |
| 35 | 3:16 | f04–f05 "My eyes were streaming…" | G | White → black; "my eyes were streaming" · Juliane, 1972 | RG_QUOTE | No |
| 36 | 3:25 | f05 HOLD 4 + f06 "on the forest floor" | S | Soft-eyes: black, then a defocused rainforest floor fades up, right side dark and narrowed, rain drops on leaves; sound first (frogs, insects, rain) | free stock (illustrative), defocused in the edit | No |
| 37 | 3:36 | f07–f08 "upside down beneath the triple seat"; "It is still light." | R | F1: an empty row of three old airliner seats upside down in dense undergrowth under lianas, rain; the only object is the seat row | AI_SEAT_ROW_FOREST (1/2) | Reconstruction · punchline "still tied in by my seat belt" · tag "how long she lay there: her accounts differ" |
| 39 | 3:45 | f09–f10 collarbone, eye, glasses; "Her mother is not there." | S | Macro: leaf litter, rain hitting the forest floor, focus breathing in and out (nothing of her body) | free stock (illustrative) | No |
| 40 | 3:55 | f11–f11b "a bendy part of a tree" | H | Lianas in the Panguana forest, 2004, slow tilt down; caption "Panguana forest, 2004" | M6 Panguana-2004-3 (1/1) | No · punchline "a bendy part of a tree" |
| 41 | 4:06 | f12 "The plane had left me" | G | Darkened canopy texture; "The plane had left me" · Juliane, 2021 | RG_QUOTE | No |
| 44 | 4:15 | d01–d02 searching for her mother; "scattered over miles of forest" | G | No picture of the wreck field. Map: soft "crash area (approx.)" zone; a faint long ellipse drawn on "miles of forest" (S2 ~10 miles) | RG_MAP_TREK | No |
| 45 | 4:25 | d03 "these frogs and these birds" | S | Forest sound up; a frog on a leaf, macro (no species caption, no place caption) | free stock (illustrative) | No |
| 46 | 4:31 | d04–d05 "about fifty kilometres away… nobody lives here" | G | Line crash zone → Panguana, "~50 km" + tag "~30 miles / ~50 km" | RG_MAP_TREK | No |
| 47 | 4:37 | d06 "the night beside the seats" | R | F1: the empty seat row at night, rain | AI_SEAT_ROW_FOREST (2/2) | Reconstruction |
| 48 | 4:41 | d07 "Christmas Day. The rain stops." | S | First light in a rainforest canopy, drops falling, mist | stock (free licence), no place caption | No |
| 49 | 4:46 | d08–d11 "Stay with the wreck… Or follow the water" / "this forest is a roof" | G | G2 canopy cross-section (side slice, navy): on "Stay with the wreck" a plain grey seat-row block + `WRECK`; on "Or follow the water" a blue line runs away along the floor; on "this forest is a roof" a search plane crosses (`SEARCH PLANE`), its dotted view line stops at the treetops, the canopy gaps close (`CANOPY`) and everything below dims. No figure; generic forest, not the site | `Ep04-CanopySection` (G2) | No |
| 50 | 5:06 | d12–d13 "probably would have stayed" | G | Over darkened forest; "probably would have stayed" · Juliane, 2010 | RG_QUOTE | No |
| 51 | 5:16 | d14–d15 "a trickle of water"; "not the only one alive" | R | F1→F2: macro, a trickle of clear water over roots and leaves; hold, music out | AI_TRICKLE (1/2) | Reconstruction · WATERLINE on: "A TRICKLE" |
| 53 | 5:29 | l02–l04 Leach | G | Lens paper card, label "Research: John Leach, survival psychology (2004–2005)" | RG_LENS | No |
| 54 | 5:44 | d16 "starts to walk beside the water" | R | F2: low tracking just above a shallow forest creek, roots and thorny banks | AI_CREEK_WALK (1/2) | Reconstruction |
| 55 | 5:49 | l05 "the plan has to be made before the danger" | G | Two-step card: "PLAN MADE BEFORE" → "USED IN THE CRISIS" | RG_LENS (R3) | No |
| 56 | 5:58 | l07 "Her father had given her one… a direction" | G | The three-line diagram from s07 returns and lies over her creek; an arrow points downstream | RG_MAP_TREK | No |
| 57 | 6:13 | t01 one sandal | R | F2: ankle height, one white sandal taps then steps into shallow brown water; only the foot and sandal in frame | AI_SANDAL_STEP (1/2) | Reconstruction |
| 58 | 6:21 | t02 sweets, about thirty, four a day | G | Thirty small dots; four fade per beat for three beats, then the graphic cuts away (no end day shown) · tag "her account, 2024" | RG (S7) | No |
| 60 | 6:32 | t04 "a bigger stream" | G | Line thickens: "FOLLOWING: A CREEK" | RG_WATERLINE | No |
| 61 | 6:35 | t05–t07 planes; she shouts; "like a roof" | R | F3: up through a gap in the canopy, a twin-engine aircraft passes far above in grey sky, gone | AI_PLANE_CANOPY (1/2) | Reconstruction |
| 62 | 6:47 | t08 "We could see nothing" | G | "We could see nothing" · a searcher, as she reported it, 1973; over a dark canopy still | RG_QUOTE over M7 Lupuna-2008 (1/1) | No |
| 63 | 6:53 | t10–t10b king vultures; "Her mother could be here." | H | King vulture (zoo photo; caption "a king vulture"); nothing else | M19 (1/1) | No |
| 64 | 7:06 | t11 HOLD 4 | H | Empty forest, white sky through a gap (no seat row) | M8 crop or stock (illustrative) | No |
| 65 | 7:17 | t13 "she cannot hear them at all" | R | F3: same canopy gap, now empty sky; engine sound fades to nothing | AI_PLANE_CANOPY (2/2) | Reconstruction |
| 66 | 7:23 | t14–t15 "abandonment"; "already dead" | G | Over the empty sky; "a boundless feeling of abandonment" · Juliane, 2021; then cut to #66b for the t15 HOLD (replaces the slow fade) | RG_QUOTE | No |
| 66b | 7:30 | t15 HOLD 3 (chapter pause) | G | G3a map beat: the route map, her small amber marker alone on the thin creek, the soft `crash area (approx.)` zone behind her; nothing else moves (slow drift only) | `Ep04-MapBeat-Alone` (G3a, RG_MAP_TREK) | No |
| 68 | 7:37 | h01–h01b "Only the creek… the right way" | R | F2: low along the creek again, slower, darker water (the second use is changed in grade: later in the day) | AI_CREEK_WALK (2/2) | Reconstruction |
| 69 | 7:48 | h01b HOLD 4 → h02 "She stops." → HOLD 3 | R+S | Soft-eyes: the sandal stops in the water and stays still; the call comes from off-screen left; a small sound-ring pulses at the frame edge, unexplained | AI_SANDAL_STEP (2/2) | Reconstruction |
| 70 | 7:58 | h03–h04 "Hoatzins… her mother had taught her" | H | Hoatzin above the Río Napo; caption "a hoatzin" | M18 (1/1) | No |
| 71 | 8:06 | h05–h07 "not from her creek… felt completely wrong" | G | Mini-map large: the creek line, the sound ring off to one side; on h06 the line stops and a dashed line hesitates toward the ring. *Trial T1 (removable):* on h06 a split overlay `FATHER · follow the water` / `MOTHER · the hoatzin's call`, then back to the mini-map | RG_WATERLINE (+ `Ep04-Trial-TwoLessons`) | No |
| 72 | 8:30 | h08 + HOLD 3 "pushes through the thicket" | R | F4: POV pushing through dense thicket toward light; leaves brush the lens; no water visible | AI_THICKET (1/1) | Reconstruction · WATERLINE "A SOUND" (dashed) |
| 73 | 8:38 | h09 "She comes out at a river." HOLD 3 | R | F5: the thicket opens onto a wide brown river and open sky; wide, sharp, clear | AI_RIVER_OPEN (2/2) | Reconstruction · WATERLINE "THE RIVER" |
| 74 | 8:44 | h10 "Her father gave her the water…" | H | Hoatzin (M17 second use, ~7 min after #17) | M17 (2/2) | No |
| 75 | 8:49 | h11 "she swims, and lets the current carry her" | R | F5: eye level on the surface of a broad brown river, banks passing | AI_RIVER_DRIFT (1/2) | Reconstruction |
| 76 | 8:54 | h12 "the first air search is called off" + HOLD 2 | G | G3b map beat: her marker now on the river; a pale `SEARCH AREA` zone over the crash zone fades out as "called off" is spoken (replaces the text card) | `Ep04-MapBeat-SearchOff` (G3b, RG_MAP_TREK; S15) | No |
| 76b | 9:01 | u01 subscribe | G | SubscribeTag card ("One real decision. Every episode." + Subscribe) over a slow canopy still | RG + M7 Panguana-Camp-2008-2 (1/2) | No |
| 77 | 9:10 | b01 "Late one afternoon, the river grows wider." | R | F5: the river from the water, wider now, the light lower; banks further apart | AI_RIVER_DRIFT (2/2) | Reconstruction · tag "her tenth day… the eleventh, in a 2024 interview" |
| 77b | 9:13 | b02–b03 "Something is on the bank." BEAT → "A boat." HOLD | R | F6, soft-eyes: a dark shape on a small sand beach, out of focus; on "A boat." the focus pulls slowly in: a long wooden boat with an outboard motor, a shelter on posts above | AI_BOAT_BANK (1/2) | Reconstruction |
| 79 | 9:20 | b04–b06 "a shelter… an outboard motor… And fuel." | R | F6: inside the open palm-roofed shelter at dusk, rain starting on the roof; on the plank floor, an outboard motor; on "fuel", a metal fuel can | AI_SHELTER (1/2) | Reconstruction |
| 80 | 9:26 | b07–b08 "She can hardly stand… the river runs fast" | H | Río Pachitea, 2014, fast water, darkened; caption "Río Pachitea, 2014" (the bigger river downstream; honest caption) | M9 (1/1) | No |
| 80b | 9:35 | b08 HOLD 3 → b09–b10 "There is a boat… But it belongs to someone else." HOLD 2 | R | F6: AI_BOAT_BANK continues, now sharp, rain on the river; no move on b09; a slow push only on b10 | AI_BOAT_BANK (same placement) | Reconstruction |
| 80c | 9:46 | HOLD 3 (freed lens time) | S | Rain on the brown river surface, macro, then cut to the shelter roof | free stock (illustrative) | No |
| 83 | 9:52 | b11 fuel, the dog | H | Río Yuyapichis in flood, 2012, darkened; caption "Río Yuyapichis, 2012" (no wound, no fuel shown) | M8 (1/2) | No |
| 83b | 9:59 | b12–b13 "She sleeps… The next morning, she wants to push on." | G | Mini-map: her shelter on the Shebonya, the river below drawn as fast-flow arrows | RG_MAP_TREK | No |
| 82 | 10:05 | b14–b15 "it was someone else's"; "not sure she could handle it" | H+G | "it was someone else's" · Juliane, 1972, over the Pachitea c. 1912, darkened | M10 (2/2; ~9 min after #11) + RG_QUOTE | No |
| 84 | 10:16 | b16–b17 "the rain comes down hard… if anyone will ever come back" + HOLD 5 | S | Heavy rain running off a palm-thatch roof edge, close; the river grey behind; no music | free stock (illustrative) or OWN | No |
| 85 | 10:32 | w03–w04 voices; "like angels"; HOLD 3 | R | F7, soft-eyes from inside the shelter: a curtain of rain; three dark, out-of-focus silhouettes at the edge of the clearing; faces never visible | AI_MEN_ARRIVE (1/2) | Reconstruction |
| 86 | 10:41 | w05–w06b "they see her… a water spirit… They do not come closer." | G | Over the river at dusk: tag "three men (1973) · five (2024)"; then "they thought she was the water goddess" · La República, 2012 (translated) | RG over free stock river at dusk (illustrative) | No |
| 86b | 10:58 | w01–w02 "forest workers… the Shebonya… rarely came" | G | Map: the Shebonya labelled, a small hut icon "forest workers' camp"; Río Pachitea below | RG_MAP_TREK | No |
| 87 | 11:09 | w07–w10 "they have heard… the choice is theirs… they wait for her" | R | F7: same silhouettes, now under the roof edge, still out of focus, sitting back; warm glow | AI_MEN_ARRIVE (2/2) | Reconstruction |
| 88 | 11:33 | w11 "everything they had" | G | "everything they had" · Juliane, 1972; three small labels appear: cassava flour · sugar · salt | RG_QUOTE | No |
| 88b | 11:39 | w12 + HOLD 2 "They help her clean the wound." | R | F7: the shelter at night from the riverbank, a low glow under the roof; no figure visible. **Match-cut source for #93a** (roof edge and posts) | AI_SHELTER (2/2) | Reconstruction |
| 89 | 11:44 | w13 "down the river by boat… a town" | G | Shebonya → Río Pachitea → Tournavista animates (labels only); WATERLINE "THE PACHITEA" → "FOUND": the line stops, then fades | RG_MAP_TREK + RG_WATERLINE | No |
| 90 | 11:55 | w14–w15 "Was what her parents taught her enough?"; "not possible to survive" | H+G | Over Panguana 2008: "it would not have been possible" · Juliane, 2018 (translated) | M7 Panguana-Camp-2008-2 (2/2; ~3 min after #76b) | No |
| 90b | 12:09 | w14b "something nobody could plan" | H | Río Yuyapichis, 2012, a different crop, held still | M8 (2/2; ~2:17 after #83) | No |
| 91 | 12:19 | a01 "a small plane… Pucallpa" | G | Small plane icon Tournavista → Pucallpa; name tag "pilot: Jerrie Cobb" | RG_MAP_TREK | No |
| 91b | 12:25 | a02–a02b "she sees her father" BEAT 2 | S | Slow, warm light through leaves; long hold, no picture of the father | free stock (illustrative) | No |
| 92 | 12:37 | a03 the father's small joke | G | "disadvantages to teaching one's children not to steal" · Hans-Wilhelm Koepcke, 1972 (allowed as a longer card, hold ≥4 s) | RG_QUOTE | No |
| 98 | 12:49 | a18–a22 the airline (brief) | G | Typed card: "LANSA Electra · Cusco · 1970 · 1 survived · official report: poor maintenance" → "1972: licence lost" | RG (S18, S14) | No |
| 100 | 13:04 | a23 "no official report… we cannot tell you" | G | "Official report on Flight 508: not public" | RG_CARD | No |
| 93a | 13:19 | a05 "asked the men… to fly with him" | R | **Match-cut** from #88b: the wing edge and strut of a small high-wing single-engine plane on a grass strip by a river, two men climbing in, seen from behind, faces not visible | AI_MEN_BOARD (1/1) | Reconstruction |
| 93 | 13:27 | a06–a08 "great fear of airplanes… They went anyway… her trail back" | G | Plane icon backtracks her route low over the map; name tag "Bob Weninger, Wings of Hope"; punchline "great fear of airplanes" · FAA Aviation News, 1972 | RG_MAP_TREK + RG_QUOTE | No |
| 94 | 13:42 | a09 "Day after day, planes had searched" | G | Canopy texture from above; three search-plane icons cross it and find nothing; no number | RG | No |
| 95 | 13:47 | a10–a11 "a flash of metal… five minutes' flying time" (v5 reveal) | G→R | Let the geography explain it, don't over-edit: map, mark the shelter → the flight path draws from it → small plane icon crosses into aerial canopy → a tiny metallic glint through the trees → HOLD 2 → then the ring "5 min flying" around the shelter with the crash zone inside it; punchline "just five minutes' flying time" · ICAO Bulletin, 1972 | RG_MAP_TREK (S27) + aerial canopy (M21) with a graphic glint (no new AI clip) | No |
| 96 | 13:58 | a13–a15 "no sign of life"; the others; HOLD 3 | H | After a HOLD 2: distant, wide view of the canopy where the glint was (metal only if shown, no figures, nothing that reads as remains); hold, no music | M21 satellite or stock aerial (illustrative) | Reconstruction (stock/satellite is illustrative, never the real site) · tag "a searcher's estimate, in her 1973 account" |
| 96b | 14:13 | a24 "Juliane had called for her mother" → a16 | G | The d01 map returns, very dark: only the soft "crash area (approx.)" zone, fading slowly; no wreck, no figure | RG_MAP_TREK | No |
| 97 | 14:28 | a17 "She was found on the twelfth of January." HOLD 5 | H | Koepcke's hermit (M16 second use, ~13 min after #12); silence, no music | M16 (2/2) | No |
| 101 | 14:37 | e01 Rewind cue | — | [REWIND → the riverbank, the boat] key shots backwards in ~3 s: #87 → #79 → #73 → #61 → #51 → #37 → #77b, over the water-rewind sound | (placements above, not new uses) | Reconstruction |
| 102 | 14:49 | e02–e04 "You are seventeen… There is a boat in front of you." | R | F6: the boat on the beach in rain, slow push. *Trial T2 (removable):* bottom journey strip lights `CRASH → CREEK → RIVER → HUT → FOUND` in 4 s (or the 3-stop `-3` version); no days, no dates | AI_BOAT_BANK (2/2) (+ `Ep04-Trial-JourneyStrip`) | Reconstruction |
| 102b | 15:01 | e05–e06 "But it belongs to someone else. Would you take it?" | R+G | Close on the motor and the wet stern, frozen; then the comment card | AI_BOAT_CLOSE (2/2) + RG_COMMENT | Reconstruction |
| 105 | 15:18 | m01 memorial | G | White on black, silent, HOLD 5 | RG_REMEMBRANCE | No |
| 106 | 15:27 | z01 "she stayed away from Peru. Then she came back." | H | Panguana 2004 (station), slow push | M6 Panguana-2004-1 (1/1) | No |
| 107 | 15:33 | z02 "Dr Juliane Diller" | H | Juliane at her decoration, 2019 (second frame of the set), colour | M12 46808728024 (2/2; ~15 min after #7) | No |
| 108 | 15:38 | z03 "more than 2,400 hectares" | G | Panguana zone grows "186 ha → 2,400+ ha" · small "today" (source date in the edit notes: S23, read 26 Nov 2026) | RG_MAP_TREK (S23) | No |
| 109 | 15:44 | z05 "I survived because I knew it" (v6: z04 cut; this shot now runs under z05) | R | F2 returns: the trickle, thinner; WATERLINE returns as a fading trickle | AI_TRICKLE (2/2) | Reconstruction |
| 110 | 15:48 | z05 last line | G | "I survived because I knew it" · Juliane Koepcke, 2013 (translated), over black; the trickle sound, then silence | RG_QUOTE | No |
| 104 | 15:58 | n01 brief next-episode teaser + subscribe (swappable take; v5 order: after memorial + coda) | H+G | 3–4 s quick visual preview of ep05 (TBD, free licence) + subtle SubscribeTag animation → end screen | TBD | No |

Fix-ups: #82 uses M10's second
use (M9 would be <90 s after #80). #90b and #83 share M8 with a different crop (≥90 s apart). Fill the remaining narration
with neighbouring holds; never move narration.

**New-information check (every 20–30 s):** the longest single-shot stretches are #49 (d08–d11, ~20 s: the canopy layer
and the plane icon move), #87 (w07–w10, ~24 s: break with a 3 s RG_QUOTE of "You'd better get a good sleep here" if it
feels long), #71 (h05–h07, ~24 s: the dashed line builds on h06). No AI run of the same forest stage back to back.

## AI clips (15; 28 placements incl. the Rewind landing; ~2:00 on screen)
Prompt rules (playbook §4): start every prompt "Full-frame documentary footage, no border, no on-screen text";
never "35mm film" or any archive look; describe emptiness positively ("deserted", "the only object is…"); never write
"body"; no kneeling; no faces; no figure lying down. Small groups: "three", expect one more → reject if a fourth
appears. FilmLook grade on all (modern, not archive).

| ID | Stage | Prompt (short form) | Uses |
| --- | --- | --- | --- |
| AI_CANOPY_FALL | sky | Looking straight down from high above a storm-dark Amazon rainforest canopy, grey cloud tearing past the lens, slow rotation, rain streaks; only cloud and trees | #1–5, #34 |
| AI_CABIN_STORM | cabin | Interior of a 1970s propeller airliner cabin from behind two seat backs at a window; open overhead racks; wrapped Christmas parcels slide and fall; lightning; the shot ends on the oval window: a propeller engine on the wing in black cloud, a sudden white flash; no faces or heads | #28, #30 |
| AI_SEAT_ROW_FOREST | F1 | A deserted row of three old airliner seats lying upside down in dense rainforest undergrowth under hanging lianas, rain, green-black light; the only object is the empty seat row. Camera low enough to see clearly under and around the seats: open ground and leaves beneath, seat belts hanging open and loose, no clothing, no shapes, nothing beneath or beside the row. Reject any take where a dark shape under the seats could be read as a person | #37, #47 |
| AI_TRICKLE | F1/F2 | Macro: a thin trickle of clear water running over roots and fallen leaves on a rainforest floor | #51, #109 |
| AI_CREEK_WALK | F2 | Low tracking shot just above a shallow forest creek, water at ankle height, roots and thorny banks, thin light; deserted | #54, #68 |
| AI_SANDAL_STEP | F2 | Ankle height, side view: a single white sandal on one foot taps the creek bed, steps into shallow brown water, then stops and stays still; only the foot and sandal in frame | #57, #69 |
| AI_PLANE_CANOPY | F3 | Looking up through a small gap in a rainforest canopy: a twin-engine propeller aircraft passes far above in grey sky and is gone; then the empty sky | #61, #65 |
| AI_THICKET | F4 | Point of view pushing slowly through dense rainforest thicket toward brighter light, leaves brushing the lens, no hands, no water | #72 |
| AI_RIVER_OPEN | F5 | Wide and sharp: dense forest opens onto a wide brown Amazon river under open grey sky, seen from a high bank | #19, #73 |
| AI_RIVER_DRIFT | F5 | Eye level just above the surface of a broad brown river, banks of forest passing slowly; deserted | #75, #77 |
| AI_BOAT_BANK | F6 | A long wooden boat with an old outboard motor clearly visible at the stern, pulled up on a small sand beach of a fast brown forest river at dusk, the river running away into dense forest; a palm-roofed shelter on posts above; light rain; deserted; no figure and no personal objects. Generate a version that starts out of focus and pulls focus (#77b). | #77b/#80b, #102 |
| AI_BOAT_CLOSE | F6 | Close: the wet wooden stern of a long river boat and an old outboard motor, fast brown water just behind, forest edge soft; rain; deserted. | #20, #102b |
| AI_SHELTER | F6/F7 | A simple open shelter with a palm-leaf roof by a forest river. (a) Inside at dusk, rain on the roof; on the plank floor the only objects are an outboard motor and a metal fuel can. (b) The same shelter at night seen from the riverbank, a low warm glow under the roof, no figure visible | #79, #88b |
| AI_MEN_ARRIVE | F7 | Point of view from inside a dark shelter through heavy rain: three dark silhouetted men at the edge of a forest clearing, deeply out of focus, faces never visible; long lens | #85, #87 |
| AI_MEN_BOARD | air | From behind and low: two men in work clothes climb into a small high-wing single-engine plane on a grass strip beside a river, morning; the wing edge and strut frame the top of the shot (to match the shelter's roof edge in #88b); faces not visible | #93a |
Trim order if AI runs long: #68, #77, #87.

## Stills ledger (≤2 uses, ≥90 s apart)
M5 ×1 · M6 (2004-1, 2004-3, Lupuna-2004-1) ×1 each · M7 Camp-2008-2 ×2 (#76b ~9:01, #90 ~11:55) · M7 Lupuna-2008 ×1 ·
M8 ×2 (#83 ~9:52, #90b ~12:09) · M9 ×1 (#80) · M10 ×2 (#11, #82) · M12 ×2 (#7, #107) · M13 ×1 · M14 ×1 ·
M16 ×2 (#12, #97) · M17 ×2 (#17–18, #74) · M18 ×1 · M19 ×1. (M1, the door, is no longer placed.)

## Sound
- Water motif (R5): a thin trickle at d14 → louder at t04 → gone at h08 (only the bird and her steps) → wide river at
  h09 → the boat chapter's river (b01–b10, no music) → reversed for the Rewind → last sound of the story (z05), then
  silence.
- Forest beds and the hoatzin call: **CC0 / CC BY / CC BY-SA only** (no NC xeno-canto files, §D-4). Log each file and
  licence in `sources.md`. If no free hoatzin recording exists, use no named call (h01b–h02 still work on picture + ring).
- The hoatzin call (h01b–h02) comes first, off-screen, with no narration for 4 s; the narration names it only at h03.
- Voices in the rain (w03–w04): low, unclear, never subtitled; no "native" music, no drums, no chant.
- Her mother's beat (a24–a17): no music at all, no swell.
- Holds where sound replaces narration (R11): f05 (4 s), t11 (4 s), h01b (4 s), h02 (3 s), h08 (3 s), b08 (3 s),
  after b10 (3 s, the freed lens time), b17 (5 s), w04 (3 s), a17 (5 s).
