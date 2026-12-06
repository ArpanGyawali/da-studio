import React from "react";
import { Composition, Folder } from "remotion";
import {
  AltitudeDrop,
  altitudeDropSchema,
  type AltitudeDropProps,
  CanopySection,
  canopySectionSchema,
  type CanopySectionProps,
  OneOf92,
  oneOf92Schema,
  type OneOf92Props,
} from "./Graphics";
import {
  JourneyStrip,
  journeyStripSchema,
  type JourneyStripProps,
  TerrainFlyIn,
  terrainFlyInSchema,
  type TerrainFlyInProps,
  TwoLessons,
  twoLessonsSchema,
  type TwoLessonsProps,
} from "./Trials";
import { TrekMap, trekMapSchema, type TrekMapProps } from "./TrekMap";

// Episode 04 (LANSA 508 · Juliane Koepcke) graphics, folder Ep04-Koepcke1971.
// Spec: episodes/04-koepcke-lansa-508/GRAPHICS_PROPOSAL.md; rows in shots.md (#1, #34,
// #49, #66b, #76; trials #71, #102, #8). Every composition takes `durationSeconds` and
// per-element times in seconds from its own start: set them from the recorded narration
// (playbook §1), never from programme times.
//
// TIMED 7 Dec 2026 to the VoxCPM2 English narration ep04_en_v2.wav (14:09) + its timeline.csv;
// word cues from the pauses inside each line clip (±0.2 s). "@ mm:ss.s" below = where the clip
// starts on the narration timeline. The Hindi dub (ep04_hi_fit2) keeps the same line starts, but
// these graphics carry English text and in-line cues follow English word order.
//
// Overlays (G1, G4, T1, T2) render with alpha (ProRes 4444 by default here; the render
// script can use VP9 WebM). Full-frame graphics (G2, G3, T3) render as H.264.

const FPS = 30;
const bySeconds = <T extends { durationSeconds: number }>({ props }: { props: T }) => ({
  durationInFrames: Math.max(1, Math.round(props.durationSeconds * FPS)),
});
const overlaySeconds = <T extends { durationSeconds: number }>({ props }: { props: T }) => ({
  durationInFrames: Math.max(1, Math.round(props.durationSeconds * FPS)),
  defaultCodec: "prores" as const,
  defaultVideoImageFormat: "png" as const,
  defaultPixelFormat: "yuva444p10le" as const,
  defaultProResProfile: "4444" as const,
});
const full = { fps: FPS, width: 1920, height: 1080, calculateMetadata: bySeconds, durationInFrames: 150 } as const;
const overlay = { fps: FPS, width: 1920, height: 1080, calculateMetadata: overlaySeconds, durationInFrames: 150 } as const;

// ---------------------------------------------------------------------------
// Map base: the J632 1:100,000 sheets joined by scripts/ep04-topo-mosaic.ps1. The crop is
// lon -75.72..-74.53, lat -9.11..-9.77, so x = (lon + 75.72) / 1.19, y = (-9.11 - lat) / 0.66.
// Set MAP_SRC = "" for the schematic placeholder (its PLACEHOLDER_RIVERS are not surveyed).
// ---------------------------------------------------------------------------
const MAP_SRC = "episodes/04/map/trek_base.jpg";
const lonLat = (lon: number, lat: number): [number, number] => [(lon + 75.72) / 1.19, (-9.11 - lat) / 0.66];
const PLACEHOLDER_RIVERS: TrekMapProps["placeholderRivers"] = [
  // Río Pachitea, south to north
  { points: [[0.6, 1.02], [0.62, 0.86], [0.6, 0.72], [0.65, 0.55], [0.69, 0.38], [0.73, 0.2], [0.8, -0.02]], width: 9 },
  // Shebonya, joining from the west
  { points: [[0.34, 0.44], [0.42, 0.46], [0.5, 0.49], [0.58, 0.52], [0.65, 0.55]], width: 5 },
  // Río Yuyapichis (Panguana), joining from the south-west
  { points: [[0.18, 0.97], [0.3, 0.92], [0.42, 0.88], [0.52, 0.86], [0.62, 0.86]], width: 5 },
];
// Crash point: de.wikipedia gives about 9°40.5'S 75°27'W (UNSOURCED there: needs a source in
// sources.md before publishing). Drawn as a wide "approx." zone (~9 km across), never a point.
const [CX, CY] = lonLat(-75.45, -9.675);
const CRASH_ZONE = { x: CX, y: CY, rx: 0.07, ry: 0.09, label: "crash area (approx.)", at: 0 };
// Panguana (her parents' research station), by the Río Yuyapichis near the Pachitea.
const [PX, PY] = lonLat(-74.93, -9.62);

const mapBeat = (over: Partial<TrekMapProps>): TrekMapProps => ({
  mapSrc: MAP_SRC,
  placeholderRivers: PLACEHOLDER_RIVERS,
  // Her route is not known: no creek or path is highlighted on the real sheets.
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

// G3 (a) #66b @ 6:50.3, end of t15 ("…already dead") + HOLD to h01 (6:54.8).
// Her marker alone, just outside the crash area; nothing else moves.
// Illustrative position (her early route is unknown): a little north-east, the way she went.
const G3A: TrekMapProps = mapBeat({
  marker: { x: CX + 0.1, y: CY - 0.08, at: 0.3 }, // clear of the zone's label
  focus: [CX + 0.05, CY - 0.06],
  zoom: [1.12, 1.17],
  durationSeconds: 4.5,
});
// G3 (b) #76 @ 8:03.5 = h12 start, through the HOLD to b01 (8:10.4). Her marker on the Río
// Shebonya (on the sheet's drawn river); the search area fades on "called off" (h12 +3.5 s).
const G3B: TrekMapProps = mapBeat({
  marker: { x: 0.534, y: 0.112, at: 0.2 }, // on the drawn line, under the sheet's "Río Shebonya" label
  search: { x: CX + 0.02, y: CY - 0.06, rx: 0.16, ry: 0.2, label: "search area", at: 0, fadeAt: 3.5, fadeSeconds: 1.5 },
  focus: [0.4, 0.5],
  durationSeconds: 7,
});

// ---------------------------------------------------------------------------
// G1, G2, G4
// ---------------------------------------------------------------------------
// G1 #34 @ 2:55.4 (f02 "Julianne is falling…" starts 2:55.6, ends 2:59.1; f04 at 2:59.7).
const G1: AltitudeDropProps = {
  topText: "~3,000 m",
  canopyText: "Canopy",
  note: "estimates vary",
  labelsAt: 0.2,
  dropFrom: 0.3,
  dropTo: 3.9,
  reach: 0.85,
  fadeOut: false, // the edit cuts to white (#34)
  durationSeconds: 4,
};
// G2 #49 @ 4:26.6 = d08 start ("Now she has to choose"), through d11, into d12 (4:43.3).
const G2: CanopySectionProps = {
  wreckText: "Wreck",
  canopyText: "Canopy",
  planeText: "Search plane",
  scaleNote: "",
  wreckAt: 2.1, // d09 "Stay with the wreck" (4:28.7)
  waterAt: 5.4, // d09 "Or follow the water" (4:32.0)
  planeAt: 10.9, // d10 "From the air…" (4:37.6)
  planeSeconds: 6.5, // slow enough to read its moving label; gone by 17.4 s, then the closed roof holds
  roofAt: 12.4, // d10 "…this forest is a roof" (4:39.0)
  durationSeconds: 20,
};
// G4 #1 @ 0:10.4, inside c02: "Of the ninety-two…" (0:10.4), "she is the only one…" (0:12.7).
// Runs 0.8 s into c03 (0:15.6) so the last line holds build + 2.5 s.
const G4: OneOf92Props = {
  lines: [
    { text: "92 ON BOARD", at: 0.25, accent: "" }, // on "ninety-two"
    { text: "1 CAME HOME", at: 2.7, accent: "1" }, // on "the only one"
  ],
  wordStagger: 0.12,
  size: 104,
  durationSeconds: 6.0,
};

// ---------------------------------------------------------------------------
// Trial extras (removable)
// ---------------------------------------------------------------------------
// T1 #71 @ 7:23.6 (h06 starts 7:23.8; h06b at 7:30.2).
const T1: TwoLessonsProps = {
  left: { who: "Father", what: "follow the water", at: 0.25 }, // h06 "Her father's lesson…"
  right: { who: "Mother", what: "the hoatzin's call", at: 3.45 }, // h06 "Her mother's lesson…" (7:27.0)
  scrim: 0.5,
  durationSeconds: 6.6,
};
// T2 #102 @ 13:26.1 = e02 start ("You are seventeen…") to the end of e04 ("…a boat in front of you", 13:36.4).
const T2: JourneyStripProps = {
  stops: ["Crash", "Creek", "River", "Hut", "Found"],
  startAt: 0.5,
  buildSeconds: 4,
  durationSeconds: 10.3,
};
const T3: TerrainFlyInProps = {
  reliefSrc: "",
  mapSrc: MAP_SRC,
  placeholderRivers: PLACEHOLDER_RIVERS,
  zones: [
    // @ 0:37.8 = p02 start; through p03 and its pause to s01 (0:50.1).
    { x: CRASH_ZONE.x, y: CRASH_ZONE.y, r: 0.05, label: "crash area (approx.)", at: 2.2 },
    { x: PX, y: PY, r: 0.035, label: "Panguana", at: 3.7 }, // p02 "…the one forest on Earth she was ready for"
  ],
  focusFrom: [0.5, 0.5],
  focusTo: [0.44, 0.74],
  tilt: [10, 48],
  scale: [1.0, 1.35],
  moveSeconds: 7,
  durationSeconds: 12.3,
};

export const Ep04Compositions: React.FC = () => (
  <Folder name="Ep04-Koepcke1971">
    <Composition id="Ep04-OneOf92" component={OneOf92} schema={oneOf92Schema} {...overlay} defaultProps={G4} />
    <Composition id="Ep04-AltitudeDrop" component={AltitudeDrop} schema={altitudeDropSchema} {...overlay} defaultProps={G1} />
    <Composition id="Ep04-CanopySection" component={CanopySection} schema={canopySectionSchema} {...full} defaultProps={G2} />
    <Composition id="Ep04-MapBeat-Alone" component={TrekMap} schema={trekMapSchema} {...full} defaultProps={G3A} />
    <Composition id="Ep04-MapBeat-SearchOff" component={TrekMap} schema={trekMapSchema} {...full} defaultProps={G3B} />
    <Folder name="Ep04-Trials">
      <Composition id="Ep04-Trial-TwoLessons" component={TwoLessons} schema={twoLessonsSchema} {...overlay} defaultProps={T1} />
      <Composition id="Ep04-Trial-JourneyStrip" component={JourneyStrip} schema={journeyStripSchema} {...overlay} defaultProps={T2} />
      {/* Same strip cut to three stops, inside the <=3-label rule. */}
      <Composition
        id="Ep04-Trial-JourneyStrip-3"
        component={JourneyStrip}
        schema={journeyStripSchema}
        {...overlay}
        defaultProps={{ ...T2, stops: ["Crash", "River", "Found"] }}
      />
      <Composition id="Ep04-Trial-TerrainFlyIn" component={TerrainFlyIn} schema={terrainFlyInSchema} {...full} defaultProps={T3} />
    </Folder>
  </Folder>
);
