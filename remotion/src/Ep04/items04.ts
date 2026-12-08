// Episode 04 (LANSA 508 · Juliane Koepcke): every Remotion graphic, as PURE DATA.
// compositions.tsx registers each one in Studio (folder Ep04-Koepcke1971); registry.ts maps
// `component` to the React component; scripts/render-ep04.mjs reads this file (via esbuild)
// to write visuals/ep04_props.json for the step-5 edit.
//
// Contract: { id: { component, props (JSON, times in seconds from the clip start), seconds,
// type: "overlay" (alpha, ProRes 4444) | "full" (opaque, H.264) } }.
// Wording: verbatim from shots.md (rows in the comments). House rules: clean frame, at most
// three labels on screen, every hold >= build + 2.5 s, places that are not exact are soft
// "approx." zones, her route is never drawn as known.
import { ALT_FROZEN_M, ALT_START_M } from "./altitude";
import { lonLat, PLACES, RIVERS, CREEK_DIAGRAM, TREK_SRC, type LonLat } from "./geo";

export type Item04 = {
  component: string;
  type: "overlay" | "full";
  seconds: number;
  props: Record<string, unknown>;
  folder?: string; // Studio subfolder under Ep04-Koepcke1971
};

const { crash, panguana, shelter, tournavista, pucallpa, lima } = PLACES;
const CRASH_LABEL = "crash area (approx.)";

// ---------------------------------------------------------------------------
// G1–G4 + trials (timed 7 Dec 2026 to ep04_en_v2.wav; placements in remotion_render_notes.md §2b)
// ---------------------------------------------------------------------------
const PLACEHOLDER_RIVERS = [
  { points: [[0.6, 1.02], [0.62, 0.86], [0.6, 0.72], [0.65, 0.55], [0.69, 0.38], [0.73, 0.2], [0.8, -0.02]], width: 9 },
  { points: [[0.34, 0.44], [0.42, 0.46], [0.5, 0.49], [0.58, 0.52], [0.65, 0.55]], width: 5 },
  { points: [[0.18, 0.97], [0.3, 0.92], [0.42, 0.88], [0.52, 0.86], [0.62, 0.86]], width: 5 },
];
const [CX, CY] = lonLat(crash[0], crash[1]);
const [PX, PY] = lonLat(panguana[0], panguana[1]);
const CRASH_ZONE = { x: CX, y: CY, rx: 0.07, ry: 0.09, label: CRASH_LABEL, at: 0 };
const mapBeat = (over: Record<string, unknown>) => ({
  mapSrc: TREK_SRC,
  placeholderRivers: PLACEHOLDER_RIVERS,
  highlights: [],
  crashZone: CRASH_ZONE,
  search: null,
  marker: null,
  labels: [],
  zoom: [1.0, 1.04],
  focus: [0.32, 0.6],
  durationSeconds: 4.5,
  ...over,
});

const GT: Record<string, Item04> = {
  // G4 #1 @ 0:10.4
  "Ep04-OneOf92": {
    component: "OneOf92",
    type: "overlay",
    seconds: 6.0,
    props: {
      lines: [
        { text: "92 ON BOARD", at: 0.25, accent: "" },
        { text: "1 CAME HOME", at: 2.7, accent: "1" },
      ],
      wordStagger: 0.12,
      size: 104,
      durationSeconds: 6.0,
    },
  },
  // G1 #34 @ 2:55.4 (no fade-out: the edit cuts to white)
  "Ep04-AltitudeDrop": {
    component: "AltitudeDrop",
    type: "overlay",
    seconds: 4,
    // counterFrom = the hook's frozen number: G1 opens on it (amber), then resumes counting (~450 m at the cut)
    props: { topText: "~3,000 m", canopyText: "Canopy", note: "estimates vary", labelsAt: 0.2, dropFrom: 0.3, dropTo: 3.9, reach: 0.85, fadeOut: false, counterFrom: ALT_FROZEN_M, counterTop: ALT_START_M, durationSeconds: 4 },
  },
  // Cold open @ 0:00 over CANOPY_FALL: typed date stamp (top-left) + approx. altitude counter
  // (top-right) that freezes at the cut (freezeAt). Clear of G4 (centre) and the bottom-right tag.
  "Ep04-ColdOpenHook": {
    component: "ColdOpenHook",
    type: "overlay",
    seconds: 15,
    props: {
      stamp: "24 DECEMBER 1971 · ABOVE THE PERUVIAN AMAZON",
      stampAt: 0.8,
      typeRate: 24,
      stampOut: 6.4,
      counterLabel: "Altitude · approx.",
      counterAt: 0.5,
      fromM: ALT_START_M,
      toM: ALT_FROZEN_M,
      freezeAt: 14.8,
      glitchAt: [3.4, 7.9, 11.7],
      durationSeconds: 15,
    },
  },
  // #39 @ ~3:25 (replaces it): her POV from the forest floor, f09 -> f10. Never her body.
  // Stamps on the three sentences of f09 (line starts ~0.6 s); all gone before f10.
  "Ep04-InjuryPOV": {
    component: "InjuryPOV",
    type: "full",
    seconds: 11,
    props: {
      src: "episodes/04/media/ep04_s64_canopy_gap_sky_pexels29721494_1080.mp4",
      startFrom: 2,
      rate: 0.6,
      blur: [9, 22],
      breathSecs: 4.2,
      heartBpm: 52,
      doubleVision: 0.3,
      swell: 0.85,
      stamps: [
        { key: "Collarbone", value: "Broken", at: 1.2 },
        { key: "One eye", value: "Swollen shut", at: 3.3 },
        { key: "Glasses", value: "Gone", at: 5.4 },
      ],
      stampsOut: 7.6,
      durationSeconds: 11,
    },
  },
  // G2 #49 @ 4:26.6
  "Ep04-CanopySection": {
    component: "CanopySection",
    type: "full",
    seconds: 20,
    props: { wreckText: "Wreck", canopyText: "Canopy", planeText: "Search plane", scaleNote: "", wreckAt: 2.1, waterAt: 5.4, planeAt: 10.9, planeSeconds: 6.5, roofAt: 12.4, durationSeconds: 20 },
  },
  // G3a #66b @ 6:50.3: her marker alone (illustrative position)
  "Ep04-MapBeat-Alone": {
    component: "TrekMap",
    type: "full",
    seconds: 4.5,
    props: mapBeat({ marker: { x: CX + 0.1, y: CY - 0.08, at: 0.3 }, focus: [CX + 0.05, CY - 0.06], zoom: [1.12, 1.17], durationSeconds: 4.5 }),
  },
  // G3b #76 @ 8:03.5: the search area fades on "called off"
  "Ep04-MapBeat-SearchOff": {
    component: "TrekMap",
    type: "full",
    seconds: 7,
    props: mapBeat({
      marker: { x: 0.534, y: 0.112, at: 0.2 },
      search: { x: CX + 0.02, y: CY - 0.06, rx: 0.16, ry: 0.2, label: "search area", at: 0, fadeAt: 3.5, fadeSeconds: 1.5 },
      focus: [0.4, 0.5],
      durationSeconds: 7,
    }),
  },
  // T1 #71 @ 7:23.6 (removable)
  "Ep04-Trial-TwoLessons": {
    component: "TwoLessons",
    type: "overlay",
    seconds: 6.6,
    folder: "Ep04-Trials",
    props: {
      left: { who: "Father", what: "follow the water", at: 0.25 },
      right: { who: "Mother", what: "the hoatzin's call", at: 3.45 },
      scrim: 0.5,
      durationSeconds: 6.6,
    },
  },
  // T2 #102 @ 13:26.1: the 3-stop strip (decided 7 Dec 2026; the 5-stop one is dropped)
  "Ep04-Trial-JourneyStrip-3": {
    component: "JourneyStrip",
    type: "overlay",
    seconds: 10.3,
    folder: "Ep04-Trials",
    props: { stops: ["Crash", "River", "Found"], startAt: 0.5, buildSeconds: 4, durationSeconds: 10.3 },
  },
  // T3 #8 @ 0:37.8 (replaces the planned fly-in at #8)
  "Ep04-Trial-TerrainFlyIn": {
    component: "TerrainFlyIn",
    type: "full",
    seconds: 12.3,
    folder: "Ep04-Trials",
    props: {
      // Shaded relief: AWS Terrain Tiles z12 (~38 m), heights x2: scripts/ep04-relief-tiles.ps1 + ep04-relief.ps1 -exag 2 -gain 200
      reliefSrc: "episodes/04/map/trek_relief.jpg",
      reliefMix: 0.9,
      mapSrc: TREK_SRC,
      placeholderRivers: PLACEHOLDER_RIVERS,
      zones: [
        { x: CX, y: CY, r: 0.05, label: CRASH_LABEL, at: 2.2 },
        { x: PX, y: PY, r: 0.035, label: "Panguana", at: 3.7 },
      ],
      focusFrom: [0.5, 0.5],
      focusTo: [0.44, 0.74],
      tilt: [10, 48],
      scale: [1.0, 1.35],
      moveSeconds: 7,
      durationSeconds: 12.3,
    },
  },
};

// ---------------------------------------------------------------------------
// RG_QUOTE: always an overlay (the edit puts footage or black under it). Over footage a
// light scrim helps legibility; "black" rows (#32, #110) have a fully transparent ground.
// Default hold = build + >=2.5 s.
// ---------------------------------------------------------------------------
type Q = { text: string; by: string; style?: "punch" | "long"; black?: boolean; seconds?: number; tag?: { text: string; at: number }; labels?: string[]; at?: number };
const quote = (q: Q): Item04 => {
  const at = q.at ?? 0.3;
  const style = q.style ?? (q.text.split(" ").length <= 5 ? "punch" : "long");
  const seconds = q.seconds ?? (style === "punch" ? 4.2 : 5.0);
  return {
    component: "Quote04",
    type: "overlay",
    seconds,
    props: {
      text: q.text,
      attribution: q.by,
      style,
      ground: "none",
      scrim: q.black ? 0 : 0.45,
      quoted: true,
      at,
      attributionAt: at + 0.9,
      tag: q.tag ?? null,
      labels: q.labels ? { items: q.labels, at: at + 1.6, stagger: 0.45 } : null,
      durationSeconds: seconds,
    },
  };
};

const QUOTES: Record<string, Item04> = {
  "Ep04-Quote-5": quote({ text: "I thought I was dreaming", by: "Juliane Koepcke, January 1972" }),
  "Ep04-Quote-24": quote({ text: "Any other airline but not Lansa", by: "her recollection, 2012", style: "punch" }),
  "Ep04-Quote-26": quote({ text: "I think it will be OK", by: "Maria Koepcke, as Juliane recalls", style: "punch" }),
  "Ep04-Quote-32": quote({ text: "Now it's all over", by: "Maria Koepcke, as Juliane recalls", black: true, seconds: 5.5, tag: { text: "remembered in several ways", at: 1.8 } }),
  "Ep04-Quote-35": quote({ text: "my eyes were streaming", by: "Juliane, 1972" }),
  "Ep04-Quote-41": quote({ text: "The plane had left me", by: "Juliane, 2021" }),
  "Ep04-Quote-50": quote({ text: "probably would have stayed", by: "Juliane, 2010" }),
  "Ep04-Quote-62": quote({ text: "We could see nothing", by: "a searcher, as she reported it, 1973" }),
  "Ep04-Quote-66": quote({ text: "a boundless feeling of abandonment", by: "Juliane, 2021", style: "long" }),
  "Ep04-Quote-82": quote({ text: "it was someone else's", by: "Juliane, 1972" }),
  // #86: the tag first, then the line
  "Ep04-Quote-86": quote({
    text: "they thought she was the water goddess",
    by: "La República, 2012 (translated)",
    style: "long",
    at: 2.8,
    seconds: 7.5,
    tag: { text: "how many men? 3 in her 1973 account · 5 in a 2024 interview", at: 0.3 },
  }),
  "Ep04-Quote-88": quote({ text: "everything they had", by: "Juliane, 1972", seconds: 6.0, labels: ["cassava flour", "sugar", "salt"] }),
  "Ep04-Quote-90": quote({ text: "it would not have been possible", by: "Juliane, 2018 (translated)", style: "long" }),
  // #92: allowed as a longer card, hold >= 4 s
  "Ep04-Quote-92": quote({ text: "disadvantages to teaching one's children not to steal", by: "Hans-Wilhelm Koepcke, 1972", style: "long", seconds: 6.5 }),
  "Ep04-Quote-93": quote({ text: "great fear of airplanes", by: "FAA Aviation News, 1972" }),
  "Ep04-Quote-95": quote({ text: "just five minutes' flying time", by: "ICAO Bulletin, 1972", style: "punch" }),
  "Ep04-Quote-110": quote({ text: "I survived because I knew it", by: "Juliane Koepcke, 2013 (translated)", black: true, seconds: 5.5 }),
};

// ---------------------------------------------------------------------------
// RG_TAG (bottom-right, overlay)
// ---------------------------------------------------------------------------
const tag = (text: string, seconds = 5): Item04 => ({ component: "Tag04", type: "overlay", seconds, props: { text, at: 0.3, durationSeconds: seconds } });
const TENTH = "her tenth day, as she later reconstructed it · the eleventh, in a 2024 interview";
const TAGS: Record<string, Item04> = {
  "Ep04-Tag-1": tag("her account, 1972"),
  "Ep04-Tag-19": tag(TENTH, 6),
  "Ep04-Tag-32": tag("remembered in several ways"),
  "Ep04-Tag-37": tag("how long she lay there: her accounts differ", 5.5),
  "Ep04-Tag-46": tag("~30 miles / ~50 km"),
  "Ep04-Tag-58": tag("her account, 2024"),
  "Ep04-Tag-77": tag(TENTH, 6),
  "Ep04-Tag-86": tag("how many men? 3 in her 1973 account · 5 in a 2024 interview"),
  "Ep04-Tag-96": tag("a searcher's estimate, in her 1973 account", 5.5),
};

// ---------------------------------------------------------------------------
// Cards
// ---------------------------------------------------------------------------
const CARDS: Record<string, Item04> = {
  // #10 title
  "Ep04-Title": {
    component: "TitleCard04",
    type: "full",
    seconds: 7.0,
    props: { kicker: "Decision Altitude", presents: "Presents", title: "LANSA 508", subtitle: "1971", line: "The Girl Who Survived the Amazon Alone", lineAt: 1.4, note: "Audio also in Hindi (हिंदी)", noteAt: 2.5, durationSeconds: 7.0 },
  },
  // #3 one small line over the dark texture
  "Ep04-Card-3": {
    component: "Card04",
    type: "full",
    seconds: 4.0,
    props: { ground: "forest", scrim: 0, style: "plain", size: 56, lines: [{ text: "Lima · 22 December 1971", at: 0.3, outAt: null, accent: false }], typeSeconds: 1, durationSeconds: 4.0 },
  },
  // #98 typed, two steps
  "Ep04-Card-98": {
    component: "Card04",
    type: "full",
    seconds: 9.5,
    props: {
      ground: "forest",
      scrim: 0,
      style: "typed",
      size: 50,
      lines: [
        { text: "LANSA Electra · Cusco · 1970 · 1 survived · official report: poor maintenance", at: 0.3, outAt: 5.6, accent: false },
        { text: "1972: licence lost", at: 6.0, outAt: null, accent: true },
      ],
      typeSeconds: 2.6,
      durationSeconds: 9.5,
    },
  },
  // #100 (cards are full frame in the edit: the forest-night texture, not footage)
  "Ep04-Card-100": {
    component: "Card04",
    type: "full",
    seconds: 4.5,
    props: { ground: "forest", scrim: 0, style: "plain", size: 60, lines: [{ text: "Official report on Flight 508: not public", at: 0.3, outAt: null, accent: false }], typeSeconds: 1, durationSeconds: 4.5 },
  },
  // #22 calendar strip
  "Ep04-Calendar": {
    component: "Calendar04",
    type: "full",
    seconds: 7.0,
    props: {
      month: "December 1971",
      days: [19, 20, 21, 22, 23, 24],
      events: [
        { from: 19, to: 20, text: "Maria's plan", at: 0.8, accent: false },
        { from: 22, to: 22, text: "ball", at: 1.8, accent: false },
        { from: 23, to: 23, text: "graduation", at: 2.6, accent: false },
        { from: 24, to: 24, text: "flight", at: 3.4, accent: true },
      ],
      durationSeconds: 7.0,
    },
  },
  // #23 departure board (no logo)
  "Ep04-Board": {
    component: "DepartureBoard",
    type: "full",
    seconds: 6.5,
    props: {
      rows: [
        { left: "PUCALLPA", right: "FULL", accent: false },
        { left: "PUCALLPA", right: "FULL", accent: false },
        { left: "PUCALLPA", right: "FULL", accent: false },
        { left: "PUCALLPA", right: "FULL", accent: false },
        { left: "LANSA · PUCALLPA", right: "", accent: true },
      ],
      at: 0.4,
      stagger: 0.45,
      durationSeconds: 6.5,
    },
  },
  // #58 thirty sweets, four fade per beat for three beats (no end day)
  "Ep04-Sweets": {
    component: "SweetsDots",
    type: "full",
    seconds: 7.5,
    props: { total: 30, perBeat: 4, fieldAt: 0.3, beats: [2.0, 3.4, 4.8], tag: { text: "her account, 2024", at: 0.8 }, durationSeconds: 7.5 },
  },
  // #53 RG_LENS card (its label split as kicker + line)
  "Ep04-Lens-53": {
    component: "LensCard04",
    type: "full",
    seconds: 6.0,
    props: { kicker: "Research", title: "John Leach, survival psychology (2004–2005)", research: "", researchAt: 0, durationSeconds: 6.0 },
  },
  // #55 two-step lens card
  "Ep04-Lens-55": {
    component: "LensSteps04",
    type: "full",
    seconds: 6.0,
    props: {
      steps: [
        { text: "PLAN MADE BEFORE", at: 0.4 },
        { text: "USED IN THE CRISIS", at: 2.0 },
      ],
      arrowAt: 1.3,
      research: "",
      researchAt: 0,
      durationSeconds: 6.0,
    },
  },
  // #76b subscribe (overlay over a slow canopy still; #104 is cut)
  "Ep04-Subscribe": { component: "SubscribeTag", type: "overlay", seconds: 5.0, props: { line: "One real decision. Every episode.", cta: "Subscribe", durationSeconds: 5.0 } },
  // #102b comment prompt over the frozen boat frame (overlay)
  "Ep04-Comment": {
    component: "Comment04",
    type: "overlay",
    seconds: 6.5,
    props: {
      scrim: 0.55,
      lines: [
        { text: "What would you have done?", at: 0.3, small: false },
        { text: "Take the boat, or leave it?", at: 1.4, small: false },
        { text: "Tell us in the comments.", at: 2.6, small: true },
      ],
      durationSeconds: 6.5,
    },
  },
  // #105 remembrance, white on black, silent, HOLD 5
  "Ep04-Remembrance": {
    component: "Remembrance04",
    type: "full",
    seconds: 8.0,
    props: {
      lines: [
        { text: "In memory of the 91 people who died on LANSA Flight 508", at: 0.5, small: false },
        { text: "24 December 1971", at: 1.8, small: true },
      ],
      durationSeconds: 8.0,
    },
  },
};

// ---------------------------------------------------------------------------
// RG_MAP_FLIGHT (#29) and the regional rescue flight (#91): hand-drawn approximate outline
// ---------------------------------------------------------------------------
const REGION: Record<string, Item04> = {
  "Ep04-MapFlight": {
    component: "RegionMap",
    type: "full",
    seconds: 9.0,
    props: {
      view: { lonW: -82, lonE: -70, latN: -6.6 },
      drift: 1.05,
      route: { from: lima, to: pucallpa, bend: 0, in: 0.6, secs: 4.0, stopAt: 0.64, label: "" },
      storm: { at: crash, in: 2.4, radiusKm: 45 },
      points: [
        { at: lima, label: "Lima", in: 0.3, side: "left" },
        { at: pucallpa, label: "Pucallpa", in: 0.8, side: "right" },
      ],
      callout: { text: "~15 MIN FROM LANDING", at: crash, in: 4.4 },
      note: { text: "approximate route", at: 1.0 },
      durationSeconds: 9.0,
    },
  },
  "Ep04-Map-91": {
    component: "RegionMap",
    type: "full",
    seconds: 7.0,
    props: {
      view: { lonW: -75.45, lonE: -73.85, latN: -8.25 },
      drift: 1.04,
      route: { from: tournavista, to: pucallpa, bend: 0.12, in: 0.8, secs: 4.2, stopAt: 0.94, label: "pilot: Jerrie Cobb" },
      storm: null,
      points: [
        { at: tournavista, label: "Tournavista", in: 0.3, side: "left" },
        { at: pucallpa, label: "Pucallpa", in: 0.5, side: "right" },
      ],
      callout: null,
      note: { text: "approximate route", at: 1.2 },
      durationSeconds: 7.0,
    },
  },
};

// ---------------------------------------------------------------------------
// RG_MAP_TREK beats on the J632 mosaic (TrekBeat). Every list key is present (JSON props).
// ---------------------------------------------------------------------------
const EMPTY = { base: "map", dim: 0, fadeFromBlack: 0, zoom: [1, 1.04], zones: [], lines: [], markers: [], planes: [], rings: [], labels: [], edges: [], tag: null };
const beat = (seconds: number, focus: LonLat, over: Record<string, unknown>): Item04 => ({
  component: "TrekBeat",
  type: "full",
  seconds,
  props: { ...EMPTY, focus, ...over, durationSeconds: seconds },
});
const zone = (o: Partial<{ at: LonLat; rxKm: number; ryKm: number; rotate: number; kind: string; label: string; in: number; out: number | null; outSecs: number; grow: unknown }>) => ({
  at: crash,
  rxKm: 5,
  ryKm: 4.5,
  rotate: 0,
  kind: "approx",
  label: CRASH_LABEL,
  in: 0.3,
  out: null,
  outSecs: 0.6,
  grow: null,
  ...o,
});
const line = (points: LonLat[], o: Partial<{ in: number; draw: number; style: string; color: string; width: number; arrow: boolean; hesitate: boolean; stopAt: number; out: number | null }>) => ({
  points,
  in: 0.5,
  draw: 1.4,
  style: "solid",
  color: "water",
  width: 4,
  arrow: false,
  hesitate: false,
  stopAt: 1,
  out: null,
  ...o,
});

// #15 / #56 the father's rule as a diagram: stream -> bigger stream -> river (not her route)
const STREAM: LonLat[] = [[-75.4, -9.55], [-75.33, -9.52], [-75.27, -9.5], [-75.22, -9.47]];
const BIGGER: LonLat[] = [[-75.22, -9.47], [-75.15, -9.45], [-75.08, -9.41], [-75.02, -9.4]];
const RIVER: LonLat[] = [[-75.02, -9.4], [-74.95, -9.36], [-74.88, -9.3], [-74.8, -9.27]];
const C = CREEK_DIAGRAM;
const CREEK_RIVER: LonLat[] = [C[4], [-75.27, -9.53], [-75.22, -9.51], [-75.17, -9.5]];
const SHEB_UP = RIVERS.shebonya.slice(0, 3); // upstream of the shelter
const SHEB_DOWN: LonLat[] = [shelter, ...RIVERS.shebonya.slice(3)];
const mid = (a: LonLat, b: LonLat): LonLat => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
const SOUND_AT: LonLat = [-75.385, -9.54]; // #71: the hoatzin's call, off to one side (schematic)

const TREK: Record<string, Item04> = {
  // #6b black -> the sheet fades up, dark; a tiny x (crash area, approx.) and a thin blue thread; nothing moves
  "Ep04-Map-6b": beat(6.0, crash, {
    dim: 0.35,
    fadeFromBlack: 2.0,
    zoom: [1.6, 1.6],
    markers: [{ kind: "x", at: crash, in: 2.0, out: null, label: CRASH_LABEL, side: "below" }],
    lines: [line(C, { in: 2.2, draw: 0.01, width: 2.5 })],
  }),
  // #15 three blue lines join: stream -> bigger stream -> river (diagram)
  "Ep04-Map-15": beat(7.0, [-75.1, -9.42], {
    dim: 0.3,
    zoom: [1.35, 1.4],
    lines: [line(STREAM, { in: 0.5, draw: 1.0, width: 3 }), line(BIGGER, { in: 1.7, draw: 1.0, width: 6 }), line(RIVER, { in: 2.9, draw: 1.0, width: 11 })],
    labels: [
      { text: "stream", at: [-75.31, -9.555], in: 0.9, out: null, style: "river" },
      { text: "bigger stream", at: [-75.12, -9.475], in: 2.1, out: null, style: "river" },
      { text: "river", at: [-74.9, -9.355], in: 3.3, out: null, style: "river" },
    ],
  }),
  // #44 the soft crash zone; a faint long ellipse on "miles of forest" (S2 ~10 miles)
  "Ep04-Map-44": beat(6.0, crash, {
    zoom: [1.5, 1.58],
    zones: [zone({}), zone({ kind: "faint", rxKm: 9, ryKm: 2.6, rotate: -35, label: "", in: 2.2 })],
  }),
  // #46 crash zone -> Panguana, "~50 km" + tag
  "Ep04-Map-46": beat(7.0, [-75.19, -9.66], {
    zoom: [1.3, 1.36],
    zones: [zone({})],
    markers: [{ kind: "dot", at: panguana, in: 0.8, out: null, label: "Panguana", side: "below" }],
    lines: [line([crash, panguana], { in: 1.6, draw: 1.6, style: "dashed", color: "amber", width: 3 })],
    labels: [{ text: "~50 km", at: [mid(crash, panguana)[0], mid(crash, panguana)[1] + 0.03], in: 3.0, out: null, style: "caps" }],
    tag: { text: "~30 miles / ~50 km", at: 3.4 },
  }),
  // #56 the three-line diagram returns over "her creek"; an arrow points downstream
  "Ep04-Map-56": beat(6.0, [-75.33, -9.58], {
    zoom: [2.2, 2.3],
    dim: 0.15,
    zones: [zone({ kind: "faint", label: "" })],
    lines: [
      line(C.slice(0, 3), { in: 0.4, draw: 0.8, width: 3 }),
      line(C.slice(2), { in: 1.2, draw: 0.8, width: 6 }),
      line(CREEK_RIVER, { in: 2.0, draw: 0.9, width: 10, arrow: true }),
    ],
  }),
  // #83b her shelter on the Shebonya, the river below as fast-flow arrows
  "Ep04-Map-83b": beat(6.0, shelter, {
    zoom: [2.0, 2.08],
    lines: [line(SHEB_UP, { in: 0, draw: 0.01, width: 4 }), line(SHEB_DOWN, { in: 0.8, draw: 1.2, style: "flow", width: 6, arrow: true })],
    markers: [{ kind: "hut", at: shelter, in: 0.3, out: null, label: "shelter (approx.)", side: "above" }],
    labels: [{ text: "Río Shebonya", at: [-75.13, -9.255], in: 1.2, out: null, style: "river" }],
  }),
  // #86b the Shebonya labelled, a hut "forest workers' camp"; Río Pachitea below
  "Ep04-Map-86b": beat(6.5, [-75.03, -9.2], {
    zoom: [1.7, 1.78],
    lines: [line(RIVERS.shebonya, { in: 0.3, draw: 1.2, width: 4 }), line(RIVERS.pachiteaNorth, { in: 1.0, draw: 0.8, width: 8 })],
    markers: [{ kind: "hut", at: shelter, in: 1.4, out: null, label: "forest workers' camp", side: "above" }],
    labels: [
      { text: "Río Shebonya", at: [-75.15, -9.215], in: 0.7, out: null, style: "river" },
      { text: "Río Pachitea", at: [-74.9, -9.16], in: 1.6, out: null, style: "river" },
    ],
  }),
  // #89 Shebonya -> Río Pachitea -> Tournavista (labels only); WATERLINE sits on top
  "Ep04-Map-89": beat(8.0, [-75.02, -9.2], {
    zoom: [2.7, 2.8], // the shelter sits at the sheet's top edge: zoom in so it lands mid-frame
    lines: [line([...SHEB_DOWN, ...RIVERS.pachiteaNorth.slice(1)], { in: 0.5, draw: 3.5, width: 6 })],
    labels: [
      { text: "Río Shebonya", at: [-75.05, -9.165], in: 0.8, out: null, style: "river" },
      { text: "Río Pachitea", at: [-74.925, -9.19], in: 2.6, out: null, style: "river" },
    ],
    edges: [{ text: "Tournavista", toward: tournavista, in: 4.0 }],
  }),
  // #93 plane backtracks low over the map, toward the crash area (her trail is not known)
  "Ep04-Map-93": beat(8.0, [-75.25, -9.43], {
    zoom: [1.0, 1.05],
    zones: [zone({ in: 0.2 })],
    planes: [{ path: [shelter, ...[...SHEB_UP].reverse(), [-75.3, -9.45], [-75.37, -9.57]], in: 0.6, secs: 6.5, label: "Bob Weninger, Wings of Hope", trail: true, out: null }],
  }),
  // #94 canopy from above; three search planes cross and find nothing; no number
  "Ep04-Map-94": beat(7.0, [-75.12, -9.44], {
    base: "canopy",
    zoom: [1.0, 1.04],
    planes: [
      { path: [[-75.78, -9.25], [-74.48, -9.4]], in: 0.2, secs: 4.5, label: "", trail: false, out: null },
      { path: [[-74.48, -9.6], [-75.78, -9.5]], in: 1.6, secs: 4.5, label: "", trail: false, out: null },
      { path: [[-75.4, -9.82], [-74.9, -9.06]], in: 2.8, secs: 3.8, label: "", trail: false, out: null },
    ],
  }),
  // #95 shelter -> the flight path draws -> a glint in the crash area -> HOLD. NO "5 min flying"
  // ring (decided 8 Dec 2026): ICAO (S27) puts the wreck "near Puerto Inca", 5 min from where she
  // met her rescuers, but the mapped crash point (de.wiki, uncited, S38) is ~67 km from the shelter,
  // so any ring would state a distance we cannot back. Ep04-Quote-95 carries the line.
  "Ep04-Map-95": beat(8.0, [-75.3, -9.45], {
    zoom: [1.0, 1.06], // a gentle push toward the find; the shelter stays in frame
    markers: [
      { kind: "hut", at: shelter, in: 0.3, out: null, label: "her shelter", side: "above" },
      { kind: "glint", at: crash, in: 4.0, out: null, label: "", side: "below" },
    ],
    lines: [line([shelter, crash], { in: 1.0, draw: 2.6, style: "dashed", color: "ice", width: 2.5 })],
    planes: [{ path: [shelter, crash], in: 1.0, secs: 2.6, label: "", trail: false, out: 3.9 }],
    zones: [zone({ in: 4.2 })],
  }),
  // #96b the d01 map returns, very dark: only the soft crash zone, fading slowly
  "Ep04-Map-96b": beat(7.0, crash, {
    dim: 0.55,
    zoom: [1.5, 1.52],
    zones: [zone({ in: 0.2, out: 2.0, outSecs: 4.5 })],
  }),
  // #71 mini-map large: her creek line, a sound ring pulsing off to one side; on h06 (~3 s)
  // the line stops and a dashed line hesitates toward the ring. T1 can sit on top.
  "Ep04-Map-71": beat(9.0, [-75.33, -9.56], {
    zoom: [2.3, 2.38],
    dim: 0.1,
    lines: [
      line(C, { in: 0, draw: 0.01, width: 5 }),
      line([C[3], SOUND_AT], { in: 3.0, draw: 2.6, style: "dashed", color: "ice", width: 3, hesitate: true }),
    ],
    rings: [{ at: SOUND_AT, radiusKm: 1.3, in: 0.4, grow: 0.01, label: "", pulse: true }],
  }),
};

// ---------------------------------------------------------------------------
// RG_WATERLINE: ONE overlay (bottom-left mini-map). The edit overrides `state` per placement:
// "A TRICKLE" (#51 d14) · "A CREEK" (#60 t04) · "A SOUND" (#72 h08, dashed, off the water) ·
// "THE RIVER" (#73 h09) · "THE PACHITEA" then "FOUND" (#89 w13: the line stops) ·
// "FADING" (#109 z05). Optional: thenState/thenAt for a change inside one clip.
// ---------------------------------------------------------------------------
const WATER: Record<string, Item04> = {
  "Ep04-Waterline": {
    component: "Waterline",
    type: "overlay",
    seconds: 6,
    props: { state: "A TRICKLE", at: 0.3, thenState: null, thenAt: 0, mapLarge: false, soundRing: false, durationSeconds: 6 },
  },
};

export const ITEMS04: Record<string, Item04> = { ...GT, ...QUOTES, ...TAGS, ...CARDS, ...REGION, ...TREK, ...WATER };
