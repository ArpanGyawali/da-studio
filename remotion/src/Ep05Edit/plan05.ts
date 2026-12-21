// Episode 05 edit plan: every script line (script.md v4, final) with the picture on screen. Pure data.
// Times are never typed: T(id) = a line's start, W(id, "phrase") = a phrase inside it, G(id) = the end of the gap after it.
// Masters (flow/cut, CLIP_REVIEW.md): `in`/`out` are seconds in the cut master; the resolver checks that no clip is on
// screen longer than its clean range at >= minRate, and hands over to `cover` where a clip runs out.
// EDIT_PLAN.md is the readable version of this file (scripts/render-ep05-edit.mjs plan).
import type { At, ChapterPlan, Ctx, OverlayPlan, ShotPlan } from "./resolve";

const T = (id: string, e: "s" | "e" = "s", off = 0): At => (c) => c.T(id, e, off);
const W = (id: string, phrase: string, off = 0): At => (c) => c.W(id, phrase, off);
const G = (id: string, off = 0): At => (c) => c.G(id, off);
type Span = { start: number; end: number };
const r1 = (x: number) => Math.round(x * 10) / 10;
const rel = (c: Ctx, s: Span, at: At) => Math.max(0, Math.round((at(c) - s.start) * 100) / 100);

const STILL = (name: string) => `episodes/05/flow/stills/${name}`;
const S = {
  runwaySeat: STILL("Gemini_Generated_Image_469c7885e6281789.jpeg"), // empty left seat, runway ahead, co-pilot from behind
  anklesClose: STILL("Gemini_Generated_Image_7s7zyx7s7zyx7s7z.jpeg"), // hands on the ankles, close
  overRunway: STILL("Gemini_Generated_Image_993147e0a330df05.jpeg"), // aircraft above the runway
  palm: STILL("Gemini_Generated_Image_9c51d1a96fde0450.jpeg"), // open palm with a bolt, store counter
  captainBack: STILL("Gemini_Generated_Image_b5b62a49ffd35cf2.jpeg"), // the captain from behind, hand at the buckle
  holdWide: STILL("Gemini_Generated_Image_byjv6byjv6byjv6b.jpeg"), // steward in the seat holding the legs, wide
  counter: STILL("Gemini_Generated_Image_ee6e0c1a7dec86e9.jpeg"), // store counter, engineer and storeman (no faces)
  holdSide: STILL("Gemini_Generated_Image_pkuysapkuysapkuy.jpeg"), // steward holding the legs, closer
  platform: STILL("Gemini_Generated_Image_3430549ecde3c2d7.jpeg"), // engineer on the platform at the nose: CROPPED below the head only
  aerial: STILL("CLIP01_still.jpg"), // the aircraft in flight, captain on the roof (tiny)
};

// Shared card helpers ------------------------------------------------------
const AAIB = "AAIB REPORT 1/92 · 1992";
const doc = (text: string, attribution: string) => () => ({
  text,
  attribution,
  style: "long",
  ground: "none",
  scrim: 0,
  quoted: true,
  at: 0.4,
  attributionAt: 1.4,
  tag: null,
  labels: null,
});
const lines = (kicker: string, ls: [string, At | number, ("plain" | "amber" | "dim")?][], size = 72) => (c: Ctx, s: Span) => ({
  kicker,
  lines: ls.map(([text, at, tone]) => ({ text, at: typeof at === "number" ? at : rel(c, s, at), tone: tone ?? "plain" })),
  size,
  ground: "navy",
  scrim: 0,
  numbered: false,
  push: [1, 1.03],
});
const quote = (text: string, attribution: string) => () => ({
  text,
  attribution,
  style: "long",
  ground: "none",
  scrim: 0.7,
  quoted: true,
  at: 0.2,
  attributionAt: 0.9,
  tag: null,
  labels: null,
});

// ---------------------------------------------------------------------------
// SHOTS, in programme order.
// ---------------------------------------------------------------------------
export const SHOTS: ShotPlan[] = [
  // ===== COLD OPEN (0:00 "I believe he is dead") =====
  // Pacing rule for the open: a picture from frame 0, no shot over 4 s before the title.
  { line: "c05", from: () => 0, kind: "clip", master: "05_SEAT_EMPTY_b", out: 4.4, grade: "dark", push: [1.04, 1.0], note: "Empty seat, wind through the frame, darkened; radio card c05 on top" },
  { line: "c05", from: W("c05", "I understand", 0.3), kind: "clip", master: "05_SEAT_EMPTY_b", in: 4.6, grade: "dark", push: [1.0, 1.04], note: "Jump cut, later in the same take: the seat stays empty" },
  { line: "c04", from: T("c04"), kind: "clip", master: "02_CAPTAIN_INSIDE_a", out: 3.0, grade: "dim", note: "Lone pilot at the controls (mirrored: right seat)" },
  { line: "c04", from: W("c04", "He is alone", 0.6), kind: "clip", master: "02_CAPTAIN_INSIDE_a", in: 3.2, grade: "dim", push: [1.22, 1.28], note: "Punch-in on the lone pilot (02_a 3.2-; 06_THROTTLES_b is a modern glass cockpit, not used)" },
  { line: "c06", from: T("c06"), kind: "clip", master: "01_CAPTAIN_ROOF_a", in: 0, out: 2.75, minRate: 0.68, outside: true, note: "The captain out on the roof (01 0.0-2.5)" },
  { line: "c06", from: W("c06", "The cabin crew", -0.2), kind: "clip", master: "19_DOORWAY_a", in: 0.6, grade: "dim", note: "Crew braced in the broken cockpit doorway, backs to camera (new clip; the ankles are saved for c08)" },
  { line: "c08", from: T("c08"), kind: "clip", master: "01_CAPTAIN_ROOF_a", in: 2.8, out: 5.3, outside: true, note: "The captain outside (01 2.8-5.3)" },
  { line: "c08", from: W("c08", "a dead man"), kind: "clip", master: "07_ANKLES_b", in: 0, rate: 1, note: "Strongest: the hands do not let go (07_b 0.0-4.7)" },
  { line: "c08", from: T("c08", "e", 0.15), kind: "black", note: "One beat of black before the bolt" },
  { line: "c01", from: T("c01"), kind: "comp", comp: "Ep05-BoltPhoto-Whole", caption: "AAIB photograph · the bolts · 1990", note: "Real photo M01: the three bolt heads" },
  { line: "c01", from: W("c01", "It began with a bolt"), kind: "comp", comp: "Ep05-BoltPhoto-Thin", caption: "AAIB photograph · 1990", note: "Push in on the thin bolt" },
  {
    line: "c02",
    from: T("c02"),
    kind: "comp",
    comp: "Ep05-BoltPhoto-Gap",
    props: () => ({ from: { x: 413, y: 317, scale: 5.2 }, to: { x: 440, y: 317, scale: 6.2 }, moveAt: 0, moveSeconds: 2, ring: { at: 0.5, drawSeconds: 0.6, text: "0.66 mm", sub: "TOO THIN", labelAt: 0.9 } }),
    caption: "AAIB photograph · 1990",
    note: "The gap round the thin head: 0.66 mm (same line again at n26)",
  },
  { line: "c03", from: T("c03"), kind: "comp", comp: "Ep05-Ninety-C", note: "84 of 90 bolt holes light up" },
  { line: "c03", from: W("c03", "in front of", -0.2), kind: "comp", comp: "Ep05-FlightDeck-1", props: () => ({ drawAt: 0, seatLabels: { left: "CAPTAIN", right: "CO-PILOT", at: 0.2 }, dots: [], galleyLabel: null }), note: "Flight-deck plan: the captain's seat, behind that window" },
  {
    line: "p01",
    from: T("p01"),
    kind: "comp",
    comp: "Ep05-87",
    props: () => ({ fillAt: 0.2, fillSeconds: 1.2, label: { text: "87 ON BOARD", at: 1.1 } }),
    note: "87 figures fill",
  },
  { line: "p02", from: T("p02"), kind: "still", src: S.runwaySeat, ai: true, kb: { from: [1.0, 0.5, 0.5], to: [1.08, 0.42, 0.46] }, grade: "dim", note: "Creator still: empty left seat, the runway ahead, the co-pilot from behind" },
  { line: "p02", from: W("p02", "heading for"), kind: "comp", comp: "Ep05-Map3D-On", offset: 2.5, note: "3D map: on towards Southampton (foreshadows k23)" },
  { line: "p03", from: T("p03"), kind: "comp", comp: "Ep05-Title", note: "Title card: British Airways 5390, 10 June 1990" },
  { line: "p03", from: W("p03", "It was given"), kind: "comp", comp: "Ep05-Sentence-Redacted", props: () => ({ slideAt: 0.1, pulseAt: 0.9 }), note: "The warning, redacted: one sentence, given once" },

  // ===== STRAPS OFF (s01) =====
  { line: "s01", from: T("s01"), kind: "media", key: "M02", desc: "G-BJRT at Birmingham, July 1989 (Rob Hodgkins, CC BY-SA 2.0)", credit: "Photo: Rob Hodgkins · CC BY-SA 2.0", caption: "The aircraft, G-BJRT · Birmingham · 1989", kb: { from: [1.0, 0.5, 0.5], to: [1.06, 0.5, 0.5] }, note: "Real photo M02 + stamp BIRMINGHAM · SUNDAY 10 JUNE 1990" },
  { line: "s02", from: T("s02"), kind: "comp", comp: "Ep05-Map3D-1", note: "3D map: Birmingham to Malaga" },
  { line: "s03", from: T("s03"), kind: "still", src: S.captainBack, ai: true, kb: { from: [1.35, 0.36, 0.3], to: [1.5, 0.33, 0.27] }, grade: "warm", note: "Creator still, tight: the captain's four stripes, from behind (the s06 clip is the wide)" },
  { line: "s04", from: T("s04"), kind: "comp", comp: "Ep05-FlightDeck-1", props: () => ({ dots: [], galleyLabel: null }), note: "Flight-deck plan: CAPTAIN / CO-PILOT seats" },
  { line: "s05", from: T("s05"), kind: "media", key: "M06", desc: "BAC One-Eleven flight deck, museum aircraft (Alan Wilson, CC BY-SA 2.0)", credit: "Photo: Alan Wilson · CC BY-SA 2.0", caption: "A One-Eleven flight deck · museum aircraft", kb: { from: [1.02, 0.5, 0.5], to: [1.1, 0.55, 0.5] }, note: "Real photo M06" },
  { line: "s06", from: T("s06"), kind: "clip", master: "03_HARNESS_a", note: "Shoulder straps off (03 0.0-6.8)" },
  { line: "s07", from: T("s07"), kind: "card", component: "Quote04", props: doc("Quite in order", AAIB), note: "Report quote card: \"quite in order\"" },
  { line: "s08", from: T("s08"), kind: "comp", comp: "Ep05-FlightDeck-1", props: () => ({ seatLabels: null }), note: "Flight-deck plan: behind the door, Nigel Ogden in the galley" },
  { line: "s09", from: T("s09"), kind: "media", key: "M03", desc: "G-BJRT at Gatwick, July 1984 (Andrew Thomas, CC BY-SA 2.0)", credit: "Photo: Andrew Thomas · CC BY-SA 2.0", caption: "G-BJRT, in front · Gatwick · 1984", kb: { from: [1.04, 0.47, 0.56], to: [1.18, 0.43, 0.6] }, note: "Real photo M03: the same aircraft six years earlier" },
  { line: "s10", from: T("s10"), kind: "comp", comp: "Ep05-Ninety-0", note: "The new left windscreen glows" },
  { line: "s11", from: T("s11"), kind: "card", component: "Lines05", props: lines("BEFORE WE GO ON", [["THERE IS NO KNOWN FILM", W("s11", "There is no known")]], 80), note: "Card: there is no known film" },
  {
    line: "s12",
    from: T("s12"),
    kind: "card",
    component: "Lines05",
    props: lines("", [["OUTSIDE THE WINDOW: RECONSTRUCTION", 0.4], ["EVERY WORD ON THE RADIO: REAL", W("s12", "Every word")]], 64),
    note: "Card: what is reconstruction, what is real",
  },

  // ===== IT'S A BOMB (x01) =====
  { line: "x01", from: T("x01"), kind: "comp", comp: "Ep05-Map3D-2", note: "3D map: the climb past Didcot; HUD 16,700 > 17,300 ft" },
  { line: "x02-x03", from: T("x02"), kind: "clip", master: "04_MIST_a", in: 0.6, out: 8.0, note: "Strongest: the bang, white mist (04 0.6-8.0); quote \"My God, it's a bomb\"" },
  {
    line: "x04-x06",
    from: T("x04"),
    kind: "comp",
    comp: "Ep05-Decomp",
    props: (c, s) => ({ streamAt: 0.5, watch: { at: rel(c, s, T("x05")), seconds: 1.3, stopAt: 1.3, text: "1.1–1.5 s" }, force: { at: rel(c, s, T("x06")), text: "≈ 2.4 TONNES" } }),
    note: "Decompression: the stopwatch at x05, the force at x06",
  },
  { line: "c07", from: T("c07"), kind: "clip", master: "04_MIST_a", in: 8.0, grade: "cool", tagSide: "right", cover: { kind: "comp", comp: "Ep05-Map3D-2", offset: 30, grade: "cool", push: [1.0, 1.05], tagSide: "right", note: "cover: the 3D map, held at 17,300 ft (the −17 °C label stays on top)" }, note: "The air streaming past (04 8.0-11.0, the rest of the master) + −17 °C label" },
  { line: "x07-x08", from: T("x07"), kind: "clip", master: "05_SEAT_EMPTY_a", note: "Strongest: his seat is empty (05_a whole)" },
  { line: "x08", from: W("x08", "and the wind", -0.3), kind: "clip", master: "01_CAPTAIN_ROOF_a", in: 2.0, outside: true, note: "Strongest: bent back across the roof (01 2.0-)" },
  { line: "x09", from: T("x09"), kind: "comp", comp: "Ep05-SideCut-1", note: "Side cut: only his legs inside, caught at the column" },
  {
    line: "x10",
    from: T("x10"),
    kind: "comp",
    comp: "Ep05-Attitude",
    props: (c, s) => ({ pitch: { deg: 6, text: "6° DOWN", at: rel(c, s, W("x10", "So the nose")) }, bank: { deg: 25, text: "25° RIGHT", at: rel(c, s, W("x10", "The aircraft rolls")) }, lamp: { text: "AUTOPILOT OFF", at: rel(c, s, W("x10", "The autopilot")) } }),
    note: "Attitude: nose down, roll right, autopilot off",
  },
  { line: "x11", from: T("x11"), kind: "comp", comp: "Ep05-FlightDeck-2", props: (c, s) => ({ door: { state: "closed", fallAt: rel(c, s, W("x11", "breaks away")), label: { text: "RADIO / NAVIGATION CONSOLE", at: rel(c, s, W("x11", "falls across")) } } }), note: "The door falls across the radio panel" },
  {
    line: "x12",
    from: T("x12"),
    kind: "comp",
    comp: "Ep05-FlightDeck-3",
    props: (c, s) => ({
      captain: { at: 0, slipAt: null },
      dots: [{ id: "ogden", text: "OGDEN", from: [960, 742], to: [846, 372], showAt: 0.3, moveAt: rel(c, s, W("x12", "jumped")), moveSeconds: 1.4, hideAt: null, side: "right" }],
      links: [],
    }),
    note: "#36 answer (no bear-hug clip): plan view, Ogden goes over the column to the captain; his words as a quote",
  },
  { line: "x13", from: T("x13"), kind: "comp", comp: "Ep05-Map3D-Drop", props: () => ({ readout: false, chips: [{ text: "THROTTLES CLOSED", at: 2.2, x: 1150, y: 210, quote: false }] }), note: "#37 answer: the dive on the 3D map + HUD (no clean dive clip)" },
  {
    line: "x14",
    from: T("x14"),
    kind: "clip",
    master: "06_THROTTLES_a",
    rate: 1,
    minRate: 0.8,
    cover: { kind: "comp", comp: "Ep05-Map3D-Drop", offset: 30, props: () => ({ readout: false, chips: [] }), push: [1.0, 1.03], note: "cover: the 3D map, levelled at 11,000 ft" },
    note: "The oxygen mask he leaves (06_a, not slowed below 0.8: 0.58 judders)",
  },
  { line: "x15", from: T("x15"), kind: "comp", comp: "Ep05-Map3D-Drop", offset: 30, props: () => ({ readout: false, chips: [] }), grade: "deep", push: [1.03, 1.08], note: "Under the Mayday card: the same map, darkened, still moving" },
  { line: "x16", from: T("x16"), kind: "clip", master: "08_SIDE_WINDOW_a", outside: true, cover: { kind: "still", src: S.aerial, ai: true, outside: true, kb: { from: [1.0, 0.5, 0.5], to: [1.1, 0.42, 0.47] }, grade: "cool", note: "cover: the aircraft in flight, captain on the roof (wide: no face)" }, note: "Through the side window (08_a)" },
  { line: "x17", from: T("x17"), kind: "comp", comp: "Ep05-Ninety-E", note: "The empty frame: why did it go?" },
  { line: "x18", from: T("x18"), kind: "comp", comp: "Ep05-27H-1", note: "Clock runs back 27 hours" },

  // ===== THEY'RE 8Ds (n01) =====
  { line: "n01", from: T("n01"), kind: "clip", master: "09_HANGAR_NIGHT_a", note: "The hangar at night + stamp FRIDAY NIGHT, 8 JUNE 1990" },
  {
    line: "n01-n02",
    from: W("n01", "has spent ten years", -0.2),
    kind: "card",
    component: "Lines05",
    props: lines("THE SHIFT MANAGER · NOT NAMED", [["10 YEARS · ROYAL AIR FORCE", 0.2], ["23 YEARS · BRITISH AIRWAYS", W("n01", "and twenty-three")], ["HIS RECORD: “EXEMPLARY”", T("n02"), "dim"]], 64),
    note: "Card: his service, and the report's word for his record (no name)",
  },
  { line: "n03", from: T("n03"), kind: "card", component: "Lines05", props: lines("", [["FIRST NIGHT SHIFT", 0.3], ["IN ABOUT FIVE WEEKS", 1.0, "dim"]], 76), note: "Card: first night shift in five weeks" },
  { line: "n04", from: T("n04"), kind: "comp", comp: "Ep05-Roster-1", note: "Roster: two away, in early, no meal break" },
  { line: "n07", from: T("n07"), kind: "media", key: "M02", desc: "G-BJRT at Birmingham, July 1989 (2nd use)", credit: "Photo: Rob Hodgkins · CC BY-SA 2.0", caption: "G-BJRT · Birmingham · 1989", kb: { from: [1.8, 0.27, 0.56], to: [2.3, 0.24, 0.55] }, note: "Real photo M02, push towards the nose" },
  { line: "n08-n09", from: T("n08"), kind: "comp", comp: "Ep05-27H-2", note: "Timeline: not needed Saturday, the wash at 07:30" },
  { line: "n10", from: T("n10"), kind: "comp", comp: "Ep05-Roster-2", note: "He walks out of the roster: he will do it himself" },
  { line: "n11", from: T("n11"), kind: "comp", comp: "Ep05-Ninety-1a", note: "Windscreen outline + stamp SAT 9 JUNE 1990 · ~04:00" },
  { line: "n11b", from: T("n11b"), kind: "comp", comp: "Ep05-Fiche", note: "The parts catalogue he does not open" },
  { line: "n12", from: T("n12"), kind: "comp", comp: "Ep05-Ninety-1", note: "90 bolts, some worn" },
  { line: "n13", from: T("n13"), kind: "comp", comp: "Ep05-Airfield-2", note: "Airfield: hangar to the manned store" },
  { line: "n14-n15", from: T("n14"), kind: "clip", master: "10_STORE_COUNTER_a", note: "Store counter: the storeman (10_a)" },
  { line: "n15-n16", from: W("n15", "this windscreen takes"), kind: "comp", comp: "Ep05-Sentence-Reveal", note: "The warning, revealed: \"They're 8Ds in that windscreen\"" },
  { line: "n17", from: T("n17"), kind: "card", component: "Quote04", props: doc("did not press the point", AAIB), note: "Report quote: five words" },
  // n18 in three beats: the old bolt alone; the real photo of an old head; the right one joins, then the "wrong too" reveal.
  { line: "n18", from: T("n18"), kind: "comp", comp: "Ep05-ThreeBolts-1", note: "THE OLD ONE (A211-7D): his reason to trust it" },
  {
    line: "n18",
    from: W("n18", "It came out"),
    kind: "comp",
    comp: "Ep05-BoltPhoto-Whole",
    props: () => ({ from: { x: 587, y: 318, scale: 3.6 }, to: { x: 650, y: 318, scale: 4.6 }, moveAt: 0, moveSeconds: 5, ring: null }), // stays inside the photo (883 px wide)
    caption: "AAIB photograph · an old bolt · 1990",
    note: "Real photo M01: slow move on to an old bolt head, four years in the windscreen",
  },
  { line: "n18-n19", from: W("n18", "So he will copy it"), kind: "comp", comp: "Ep05-ThreeBolts-2", note: "He copies it: THE RIGHT ONE joins" },
  { line: "n19", from: W("n19", "A little too short"), kind: "comp", comp: "Ep05-BoltCompare", note: "The old one: 0.1 in shorter" },
  { line: "n20", from: T("n20"), kind: "comp", comp: "Ep05-Drawer", note: "Drawer: minimum 50, holds 4 or 5" },
  { line: "n21", from: T("n21"), kind: "comp", comp: "Ep05-Airfield-3", note: "Airfield: across to the unmanned store" },
  { line: "n22", from: T("n22"), kind: "clip", master: "11_PIER_CAROUSEL_a", blurAt: W("n22", "No reading glasses"), note: "Unmanned store, poor light; focus goes on \"No reading glasses\"" },
  { line: "n24", from: T("n24"), kind: "clip", master: "12_BOLTS_FINGERS_a", note: "Close behind strongest: two bolts rolled between the fingers (12_a)" },
  { line: "n24b", from: T("n24b"), kind: "comp", comp: "Ep05-ThreeBolts-3", note: "A third kind: THE ONE HE FITTED (amber)" },
  { line: "n25", from: T("n25"), kind: "comp", comp: "Ep05-Ninety-2", props: (c, s) => ({ old: { litAt: rel(c, s, W("n25", "The last six")) } }), note: "84 thin bolts in, the last six old ones at one corner" },
  { line: "n27", from: T("n27"), kind: "comp", comp: "Ep05-BoltNut-1", props: (c, s) => ({ fitAt: 0.2, fitSeconds: 0.8, turnAt: rel(c, s, W("n27", "They turn")), turnSeconds: 1.2, clickAt: rel(c, s, W("n27", "They even seem")) + 0.6, anatomy: null }), note: "Fit, turn, seem to tighten" },
  { line: "n26", from: T("n26"), kind: "comp", comp: "Ep05-BoltPhoto-Gap", caption: "AAIB photograph · 1990", note: "Real photo M01 (2nd use): the 0.66 mm gap" },
  { line: "n28", from: T("n28"), kind: "comp", comp: "Ep05-BoltNut-2", note: "They slip: 15 manual, 20 set, 4.7 average" },
  { line: "n29", from: T("n29"), kind: "clip", master: "13_NOSE_PLATFORM_a", soften: { x: 50, y: 33, r: 19 }, cover: { kind: "still", src: S.platform, ai: true, kb: { from: [2.1, 0.66, 0.74], to: [2.3, 0.64, 0.76] }, grade: "night", note: "cover: creator still cropped to the platform and legs (no head)" }, note: "#60: the wide on the nose platform, head softened" },
  { line: "n29", from: W("n29", "with his left hand", -0.2), kind: "clip", master: "13_NOSE_PLATFORM_b", note: "Hands on the bolt ring (13_b)" },
  { line: "n29", from: W("n29", "He cannot see"), kind: "comp", comp: "Ep05-BoltNut-2", props: () => ({ turnAt: 0.2, slipAt: 0.9, labels: [] }), note: "The slip he cannot see (BoltNut, no labels)" },
  { line: "n30", from: T("n30"), kind: "comp", comp: "Ep05-Pressure", props: (c, s) => ({ labels: { cabin: { text: "CABIN", at: 0.9 }, outside: { text: "OUTSIDE", at: 1.2 }, hold: { text: "BOLTS ONLY", at: rel(c, s, W("n30", "Nothing holds it")) } } }), note: "Bolted from outside: pressure pushes it off, bolts only" },
  { line: "n31-n32", from: T("n31"), kind: "comp", comp: "Ep05-Countersink", props: (c, s) => ({ seen: { text: "HOLES TOO BIG", at: rel(c, s, W("n31", "the holes looked")) }, truth: { text: "BOLT TOO THIN", at: rel(c, s, W("n32", "Not the bolts")) }, pushAt: rel(c, s, T("n32")), research: { text: "Investigators' psychologist, 1992", at: rel(c, s, T("n32", "s", 1.2)) } }), note: "The heads sat deep: he saw it, and took it for the holes" },
  { line: "n33", from: T("n33"), kind: "comp", comp: "Ep05-TechLog", note: "Tech log: windscreen replaced, signed by himself" },

  // ===== WHAT HE SAW (l01) =====
  { line: "l01", from: T("l01"), kind: "card", component: "Lines05", props: lines("", [["HE SAW IT.", 0.2], ["AND HE EXPLAINED IT.", W("l01", "And he explained")]], 84), note: "Card: he saw it, and explained it" },
  { line: "l03", from: T("l03"), kind: "card", component: "Quote04", props: doc("overwhelming contradictory evidence", "Investigators' psychologist · AAIB report 1/92 · 1992"), note: "Report quote (psychologist)" },
  { line: "l04", from: T("l04"), kind: "comp", comp: "Ep05-ShiftRisk", note: "Night shifts: about 30 % higher risk" },
  { line: "l05-l06", from: T("l05"), kind: "clip", master: "14_NEXT_NIGHT_a", in: 1.5, out: 11.5, grade: "cool", note: "The next night, another aircraft, the correct bolts (14_a 1.5-11.5)" },
  { line: "l07", from: T("l07"), kind: "comp", comp: "Ep05-TwoNights", note: "Two nights, two aircraft: he decides they differ" },
  { line: "l08", from: T("l08"), kind: "comp", comp: "Ep05-27H-3", note: "Clock forward to take-off" },

  // ===== HOW DO YOU READ (u01) =====
  { line: "u01", from: T("u01"), kind: "comp", comp: "Ep05-Map3D-u01", note: "3D map: back over Didcot, Sunday morning" },
  { line: "k01-k02", from: T("k01"), kind: "comp", comp: "Ep05-Descent", props: (c, s) => ({ speed: { text: "UP TO 340 KNOTS", at: rel(c, s, W("k01", "more than six hundred")) }, lamp: { text: "AUTOPILOT ON", at: rel(c, s, W("k02", "The autopilot")) } }), note: "The descent to 11,000 ft, autopilot on" },
  {
    line: "k03-k05",
    from: T("k03"),
    kind: "comp",
    comp: "Ep05-FlightDeck-3",
    props: (c, s) => ({
      captain: { at: 0, slipAt: null },
      dots: [
        { id: "ogden", text: "OGDEN", from: [846, 372], to: [960, 742], showAt: 0, moveAt: rel(c, s, W("k05", "takes Ogden's place")), moveSeconds: 1.6, hideAt: rel(c, s, W("k05", "takes Ogden's place", 2.0)), side: "right" },
        { id: "purser", text: "PURSER", from: [960, 640], to: [880, 650], showAt: rel(c, s, T("k04")), moveAt: rel(c, s, T("k04", "s", 0.6)), moveSeconds: 1.4, hideAt: null, side: "right" },
        { id: "no2", text: "No 2 STEWARD", from: [960, 742], to: [846, 372], showAt: rel(c, s, T("k05")), moveAt: rel(c, s, W("k05", "takes Ogden's place", 0.2)), moveSeconds: 1.6, hideAt: null, side: "left" },
      ],
      links: [{ from: [880, 650], to: [770, 672], at: rel(c, s, W("k04", "hooked one arm")), text: "", tone: "ice" }],
    }),
    note: "Plan view: Ogden's arms fail, the purser braces, a second steward takes over",
  },
  { line: "k05-k06", from: W("k05", "And before he can"), kind: "comp", comp: "Ep05-SideCut-2", props: (c, s) => ({ slip: { at: rel(c, s, W("k05", "the captain slides")), text: "6 to 8 inches" } }), note: "Side cut: he slides further out, a hand's length" },
  { line: "k07", from: T("k07"), kind: "clip", master: "20_STRAP_IN_a", grade: "cool", minRate: 0.7, note: "The steward straps himself in: hands on the harness buckle (new clip)" },
  { line: "k08", from: T("k08"), kind: "still", src: S.anklesClose, ai: true, kb: { from: [1.08, 0.5, 0.5], to: [1.0, 0.5, 0.5] }, grade: "cool", note: "Creator still: the hands on the ankles, close" },
  { line: "k09-k10", from: T("k09"), kind: "comp", comp: "Ep05-Sector", note: "Radar sector: HOW DO YOU READ? The controller carries on" },
  { line: "k11", from: T("k11"), kind: "comp", comp: "Ep05-Sector", offset: (c) => c.T("k11") - c.T("k09"), grade: "deep", push: [1.0, 1.06], note: "Under radio card k11: the radar display continues, darkened" },
  { line: "k12-k13", from: T("k12"), kind: "comp", comp: "Ep05-Map3D-Choice", note: "3D map: Gatwick or Southampton; he takes Southampton" },
  { line: "d02-k15", from: T("d02"), kind: "comp", comp: "Ep05-Map3D-Choice", offset: (c) => c.T("d02") - c.T("k12"), grade: "deep", push: [1.0, 1.1], note: "Under radio cards d02 and k15: the Southampton choice map continues, darkened (M09 photo dropped)" },
  { line: "k16", from: T("k16"), kind: "clip", master: "05_SEAT_EMPTY_b", grade: "dark", push: [1.0, 1.05], note: "Callback: the cold-open picture under the same words, \"I believe he is dead\"" },
  { line: "k17", from: T("k17"), kind: "clip", master: "02_CAPTAIN_INSIDE_a", grade: "dark", minRate: 0.7, note: "Callback, darkened: the lone pilot on the radio; arc 12 min on top" },
  { line: "k18", from: T("k18"), kind: "card", component: "Quote04", props: doc("highly improbable", AAIB), note: "Report quote: survival \"highly improbable\"" },
  { line: "k19", from: T("k19"), kind: "clip", master: "21_ARMS_a", grade: "cool", note: "Close: the grip slips on the ankles and locks again (new clip, cropped to the hands)" },
  { line: "k20-k21", from: T("k20"), kind: "still", src: S.holdSide, ai: true, kb: { from: [1.0, 0.5, 0.5], to: [1.1, 0.45, 0.5] }, grade: "dark", note: "Creator still, darkened, under the two Ogden quote cards" },
  { line: "k22", from: T("k22"), kind: "comp", comp: "Ep05-Reason", note: "Official report: what they believed, what they did" },
  { line: "k20x", from: T("k20x"), kind: "clip", master: "07_ANKLES_b", in: 1.0, rate: 1, note: "Callback (planned #84c): they keep holding (07_b 1.0-)" },
  { line: "k23", from: T("k23"), kind: "comp", comp: "Ep05-Map3D-On", note: "3D map: on towards Southampton; HUD 5,500 ft" },

  // ===== ALL THE HELP I CAN GET (k14) =====
  { line: "k14", from: T("k14"), kind: "comp", comp: "Ep05-Runways", note: "Asked for 2,500 m, offered 1,800 m, over landing weight" },
  { line: "d01", from: T("d01"), kind: "comp", comp: "Ep05-Approach-1", note: "Radar track: turned a few degrees at a time" },
  { line: "d06", from: T("d06"), kind: "comp", comp: "Ep05-Approach-2", note: "Closing: 10 to 7 miles, coming down; HUD to final" },
  { line: "d07-d08", from: T("d07"), kind: "clip", master: "15_KICK_a", sync: { src: 2.7, at: W("d07", "something moves"), before: 1 }, rate: 0.78, note: "Strongest: the kick (15_a, 2.7 lands on \"something moves\")" },
  { line: "d09-d10", from: T("d09"), kind: "card", component: "Quote04", props: doc("considerably reassured", AAIB), note: "Report quote: considerably reassured" },
  { line: "d03", from: T("d03"), kind: "still", src: S.runwaySeat, ai: true, kb: { from: [1.1, 0.4, 0.42], to: [1.22, 0.35, 0.4] }, grade: "none", note: "Creator still (2nd use, 11 min after the first): runway ahead + gear/flap lamps" },
  { line: "d12", from: T("d12"), kind: "comp", comp: "Ep05-Final3D", props: (c) => ({ moveSeconds: r1(0.95 * (c.T("d05") - c.T("d12"))) }), note: "Runway 02, 1,723 m: short, heavy, alone (the approach runs on under d04)" },
  { line: "d04", from: T("d04"), kind: "comp", comp: "Ep05-Final3D", offset: (c) => c.T("d04") - c.T("d12"), props: (c) => ({ moveSeconds: r1(0.95 * (c.T("d05") - c.T("d12"))) }), grade: "deep", note: "Under radio card d04: the same approach, still closing, darkened" },
  {
    line: "d05-d05c",
    from: T("d05"),
    kind: "comp",
    comp: "Ep05-Approach-7-5-4",
    props: (c, s) => ({
      rings: [
        { nm: 7, text: "7 MILES", at: 0.1 },
        { nm: 5, text: "5", at: rel(c, s, T("d05b")) },
        { nm: 4, text: "4", at: rel(c, s, T("d05c")) },
      ],
    }),
    note: "Rings: seven, five, four",
  },
  { line: "d11", from: T("d11"), kind: "clip", master: "18_RUNWAY_FRAME_a", push: [1.0, 1.12], note: "Close behind strongest: he can see the runway (18_a, push 100 > 112 %)" },
  { line: "d13", from: T("d13"), kind: "clip", master: "16_LANDING_a", rate: 0.8, minRate: 0.8, cover: { kind: "card", component: "Lines05", props: lines("SOUTHAMPTON · ABOUT 08:55", [["WHEELS STOP", 0.1]], 96), note: "cover: wheels-stop card" }, note: "#95: the touchdown (16_a, 2.3 s clean, at 0.8: 0.5 doubled every frame), then the wheels-stop card" },
  { line: "d14-d15", from: T("d14"), kind: "comp", comp: "Ep05-Map3D-Whole", props: () => ({}), note: "3D map: the whole flight, Birmingham to Southampton; 22 MIN; \"Fantastic approach\"" },

  // ===== NOT A ONE-OFF (a01) =====
  { line: "a01", from: T("a01"), kind: "comp", comp: "Ep05-SideCut-3", note: "#97: side cut, back inside (T1 clip unusable)" },
  { line: "a02", from: T("a02"), kind: "still", src: S.overRunway, ai: true, kb: { from: [1.0, 0.5, 0.55], to: [1.06, 0.48, 0.55] }, grade: "dark", note: "Creator still, darkened: the aircraft at the runway, under \"I want to eat\"" },
  { line: "a03", from: T("a03"), kind: "still", src: S.aerial, ai: true, outside: true, kb: { from: [1.12, 0.44, 0.48], to: [1.22, 0.4, 0.46] }, grade: "warm", note: "Callback still (2nd use): on his back against the roof, he could breathe" },
  { line: "a04", from: T("a04"), kind: "card", component: "Lines05", props: lines("TIM LANCASTER", [["BROKEN BONES. FROSTBITE.", 0.3], ["FIVE MONTHS LATER: FLYING AGAIN", W("a04", "Five months")]], 68), note: "Card: injuries, flying again" },
  { line: "a05", from: T("a05"), kind: "comp", comp: "Ep05-Map3D-Cholsey", note: "3D map: the windscreen found at Cholsey" },
  { line: "a05", from: W("a05", "Eleven bolts"), kind: "comp", comp: "Ep05-Ninety-F", note: "11 bolts still in it" },
  { line: "a06", from: T("a06"), kind: "comp", comp: "Ep05-TorqueTests", note: "Torque tests: slipped again and again" },
  { line: "a07", from: T("a07"), kind: "comp", comp: "Ep05-Fleet", note: "Fleet check: four more with wrong bolts" },
  {
    line: "a08-a09",
    from: T("a08"),
    kind: "card",
    component: "Lines05",
    props: (c, s) => ({
      kicker: "THE REPORT",
      lines: [
        { text: "ONE MAN SIGNED OFF HIS OWN WORK", at: 0.5, tone: "plain" },
        { text: "HIS PRACTICES WERE NOT A ONE-OFF", at: rel(c, s, T("a09")), tone: "plain" },
        { text: "MANAGEMENT DID NOT DIRECTLY MONITOR HIS WORK", at: rel(c, s, W("a09", "And that his managers")), tone: "plain" },
      ],
      size: 56,
      ground: "navy",
      scrim: 0,
      numbered: true,
      push: [1, 1.03],
    }),
    note: "Causes, numbered, one by one",
  },
  { line: "a10", from: T("a10"), kind: "comp", comp: "Ep05-Cues", note: "Missed cues: an explanation for each" },
  { line: "a10b-a10c", from: T("a10b"), kind: "comp", comp: "Ep05-Checks", props: (c, s) => ({ lines: [{ text: "NO SECOND INSPECTION", at: rel(c, s, W("a10b", "no second inspection")), tone: "plain" }, { text: "NO PRESSURE TEST", at: rel(c, s, W("a10b", "no pressure test")), tone: "plain" }, { text: "FIRST TEST: IN THE AIR", at: rel(c, s, T("a10c")), tone: "amber" }] }), note: "No second inspection, no pressure test: first test in the air" },
  {
    line: "a11",
    from: T("a11"),
    kind: "card",
    component: "Lines05",
    props: lines("NIGEL OGDEN", [["RETURNED TO WORK", 0.4], ["RETIRED ON HEALTH GROUNDS", W("a11", "He later retired")], ["2005: NIGHT WATCHMAN", W("a11", "By two thousand")]], 64),
    note: "Card: Ogden afterwards",
  },
  { line: "a12", from: T("a12"), kind: "card", component: "Lines05", props: lines("ALASTAIR ATCHISON", [["COMMENDED BY THE QUEEN", 0.3]], 72), note: "Card: commended by the Queen (London Gazette page M11 when licensed)" },
  { line: "a13", from: T("a13"), kind: "card", component: "Quote04", props: doc("Talk me down all the way. I need all the help I can get.", "Alastair Atchison · radio transcript · 10 June 1990"), note: "His words: the transcript" },
  {
    line: "a14-a16",
    from: T("a14"),
    kind: "comp",
    comp: "Ep05-EmptyFrame",
    props: (c, s) => ({ label: { text: "NO KNOWN PHOTOGRAPH", at: rel(c, s, T("a16")) }, tag: { text: "the familiar image: from a 2005 TV programme", at: rel(c, s, T("a15")) } }),
    note: "The empty frame: no photograph is known",
  },

  // ===== SAY IT TWICE (e01) =====
  { line: "e01", from: T("e01"), kind: "comp", comp: "Ep05-BoltPhoto-Gap", props: () => ({ from: { x: 440, y: 317, scale: 6.2 }, to: { x: 440, y: 317, scale: 6.6 }, moveAt: 0, moveSeconds: 3, ring: { at: 0.1, drawSeconds: 0.5, text: "0.66 mm", sub: "TOO THIN", labelAt: 0.5 } }), caption: "AAIB photograph · 1990", note: "Real photo M01 (3rd use, approved): two-thirds of a millimetre" },
  {
    line: "e02",
    from: T("e02"),
    kind: "rewind",
    segs: [
      { master: "16_LANDING_a", from: 0, to: 2.3 },
      { master: "18_RUNWAY_FRAME_a", from: 2, to: 7 },
      { master: "15_KICK_a", from: 2.4, to: 4.6 },
      { master: "04_MIST_a", from: 0.8, to: 3.2 },
      { master: "14_NEXT_NIGHT_a", from: 3, to: 7 },
      { master: "12_BOLTS_FINGERS_a", from: 2, to: 6 },
      { master: "10_STORE_COUNTER_a", from: 0, to: 4 },
    ],
    note: "Rewind: the story plays backwards to the store counter",
  },
  { line: "e03", from: T("e03"), kind: "still", src: S.counter, ai: true, kb: { from: [1.7, 0.78, 0.7], to: [1.85, 0.8, 0.72] }, grade: "dim", note: "Creator still, tight: your hand on the counter (you are the storeman)" },
  { line: "e04", from: T("e04"), kind: "card", component: "Lines05", props: lines("THE MAN IN FRONT OF YOU", [["RUNS THE SHIFT", 0.2], ["33 YEARS OF SERVICE", W("e04", "He has thirty-three")]], 72), note: "Card: who you are talking to" },
  { line: "e04", from: W("e04", "He is holding"), kind: "clip", master: "10_STORE_COUNTER_a", in: 0, out: 2.5, note: "Callback (planned #104b): the wrong bolt on the counter (10_a 0-2.5)" },
  { line: "e05", from: T("e05"), kind: "clip", master: "17_STORE_POV_a", note: "Your point of view across the counter (17_a)" },
  { line: "e05", from: W("e05", "The job will carry"), kind: "comp", comp: "Ep05-Sentence-Redacted", props: () => ({ slideAt: 0.2, pulseAt: 1.2 }), note: "#113 callback: the warning, redacted again, as in the title" },
  { line: "e06-z01", from: T("e06"), kind: "card", component: "Comment04", ground: "black", props: () => ({ lines: [{ text: "You told him the bolt is wrong. He is your senior, and he has decided.", at: 0.2, small: true }, { text: "Do you say it again?", at: 0.5, small: false }, { text: "Would you push back a second time? Tell us in the comments.", at: 2.0, small: true }], scrim: 0 }), note: "Question card" },
  { line: "end", from: T("z01", "e", 0.8), kind: "card", component: "EndScreen", ground: "black", props: () => ({ brand: "DECISION ALTITUDE", leftLabel: "Watch next", rightLabel: "Recommended for you", rightTitle: "", showGuides: false }), note: "End screen, 20 s" },
];

// ---------------------------------------------------------------------------
// OVERLAYS (alpha graphics over the shots).
// ---------------------------------------------------------------------------
export const OVERLAYS: OverlayPlan[] = [
  { id: "radio-c05", comp: "Ep05-Radio-c05", from: () => 0, to: T("c04"), note: "Radio card c05 (transcript)" },
  { id: "stamp-birmingham", comp: "Ep05-Stamp-Birmingham", from: T("s01"), to: T("s02"), note: "Stamp" },
  { id: "hud-climb", comp: "Ep05-HUD-Climb", from: T("x01"), to: T("x02"), note: "HUD climbing" },
  { id: "quote-bomb", component: "Quote04", from: W("x03", "My God"), to: T("x04"), props: quote("My God, it's a bomb.", "NIGEL OGDEN · HIS LATER ACCOUNT"), note: "Quote" },
  { id: "temp", comp: "Ep05-TempLabel", from: T("c07"), to: T("x07"), note: "−17 °C" },
  { id: "hud-frozen", comp: "Ep05-HUD-Frozen", from: T("c07"), to: T("x09"), note: "HUD frozen at 17,300 ft" },
  { id: "quote-waist", component: "Quote04", from: W("x12", "jumped"), to: T("x13"), props: quote("I jumped over the control column and grabbed him around the waist.", "NIGEL OGDEN · IN HIS OWN WORDS"), note: "Quote" },
  { id: "hud-dive", comp: "Ep05-HUD-Dive", from: T("x13"), to: T("x15"), note: "HUD dive 17,300 > 11,000" },
  { id: "radio-x15", comp: "Ep05-Radio-x15", from: T("x15"), to: T("x16"), note: "Radio card: Mayday" },
  { id: "stamp-hangar", comp: "Ep05-Stamp-Hangar", from: T("n01"), to: W("n01", "has spent ten years", -0.2), note: "Stamp" },
  { id: "hud-fl110", comp: "Ep05-HUD-FL110", from: T("k07"), to: T("k09"), props: (c, s) => ({ keys: [{ at: 0, clock: 30960, alt: 11000, approx: true }, { at: Math.round((s.end - s.start) * 100) / 100, clock: 31140, alt: 11000, approx: true }] }), note: "HUD ~11,000 ft" },
  { id: "radio-k11", comp: "Ep05-Radio-k11", from: T("k11"), to: T("k12"), note: "Radio card k11" },
  { id: "radio-d02", comp: "Ep05-Radio-d02", from: T("d02"), to: T("k15"), note: "Radio card d02" },
  { id: "radio-k16", comp: "Ep05-Radio-k16", from: T("k15"), to: T("k17"), note: "Radio card k15-k16" },
  { id: "arc-12", comp: "Ep05-Arc-12", from: T("k17"), to: T("k18"), note: "Arc 12 min" },
  { id: "quote-k20", comp: "Ep05-Quote-k20", from: W("k20", "We're going"), to: T("k21"), note: "Quote k20" },
  { id: "quote-k21", comp: "Ep05-Quote-k21", from: T("k21"), to: T("k22"), note: "Quote k21" },
  { id: "hud-5500", comp: "Ep05-HUD-5500", from: T("k23"), to: T("k14"), note: "HUD 5,500" },
  { id: "radio-acceptable", comp: "Ep05-Radio-Acceptable", from: W("k14", "And the aircraft"), to: T("d01"), note: "Chip: that is acceptable" },
  { id: "hud-tofinal", comp: "Ep05-HUD-ToFinal", from: T("d06"), to: T("d07"), note: "HUD to final" },
  { id: "hud-kick", comp: "Ep05-HUD-Kick", from: T("d07"), to: T("d09"), note: "HUD through the kick" },
  { id: "gearflap", comp: "Ep05-GearFlap", from: T("d03"), to: T("d12"), note: "Gear and flap lamps" },
  { id: "radio-d04", comp: "Ep05-Radio-d04", from: T("d04"), to: T("d05"), note: "Radio card d04" },
  { id: "hud-land", comp: "Ep05-HUD-Land", from: T("d13"), to: T("d14"), note: "HUD to the ground" },
  { id: "arc-22", comp: "Ep05-Arc-22", from: T("d14"), to: T("d15"), note: "Arc 22 min" },
  { id: "radio-d15", comp: "Ep05-Radio-d15", from: T("d15"), to: T("a01"), note: "Chip: fantastic approach" },
  { id: "quote-a02", comp: "Ep05-Quote-a02", from: W("a02", "I want to eat"), to: T("a03"), note: "Quote a02" },
  { id: "subscribe", component: "SubscribeTag", from: T("z01"), to: T("z01", "e", 0.8), props: () => ({ line: "Subscribe, so you're there for the next decision.", cta: "SUBSCRIBE" }), note: "Subscribe tag" },
];

export const CHAPTERS: ChapterPlan[] = [
  { at: () => 0, n: 0, title: "I believe he is dead" },
  { at: T("s01"), n: 1, title: "Straps off" },
  { at: T("x01"), n: 2, title: "It's a bomb" },
  { at: T("n01"), n: 3, title: "They're 8Ds" },
  { at: T("l01"), n: 4, title: "What he saw" },
  { at: T("u01"), n: 5, title: "How do you read" },
  { at: T("k14"), n: 6, title: "All the help I can get" },
  { at: T("a01"), n: 7, title: "Not a one-off" },
  { at: T("e01"), n: 8, title: "Say it twice" },
];

export const PLAN05 = { shots: SHOTS, overlays: OVERLAYS, chapters: CHAPTERS, endScreenAfter: "z01" };
// Photo slots: drop the licensed file at remotion/public/episodes/05/photos/<key>.jpg and it replaces the placeholder.
export const PHOTO_KEYS = Array.from(new Set(SHOTS.filter((s) => s.kind === "media").map((s) => (s as { key: string }).key)));
export { G };
