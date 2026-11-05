import React from "react";
import { Composition, Folder } from "remotion";
import { ChapterCard, chapterCardSchema, type ChapterCardProps } from "../ChapterCard/ChapterCard";
import { FootageLabel, footageLabelSchema, SubscribeTag, subscribeTagSchema } from "../Extras/Extras";
import {
  Altimeter,
  altimeterSchema,
  type AltimeterProps,
  Bars,
  barsSchema,
  CampLadder,
  campsSchema,
  type CampsProps,
  Columns,
  columnsSchema,
  type ColumnsProps,
  DotsOfTotal,
  dotsSchema,
  Ep02LowerThird,
  type Ep02LowerThirdProps,
  FactCard,
  factCardSchema,
  type FactCardProps,
  lowerThirdSchema,
  Memorial,
  memorialSchema,
  NewsCard,
  newsCardSchema,
  PlaceLabel,
  placeLabelSchema,
  SpeckOverlay,
  speckSchema,
  TextCard,
  textCardSchema,
  type TextCardProps,
  TimeTags,
  timeTagsSchema,
  type TimeTagsProps,
  Timeline,
  timelineSchema,
  type TimelineProps,
} from "./Cards";
import {
  LensExperience,
  lensExperienceSchema,
  LensSigns,
  lensSignsSchema,
  LensTitle,
  lensTitleSchema,
  WefFrame,
  wefSchema,
} from "./Lens";
import { Ridge, ridgeSchema, type RidgeProps } from "./Ridge";
import { terrainSplitSchema, TerrainSplit, type TerrainSplitProps } from "./Terrain";

// Episode 02 compositions (folder Ep02-Manaslu2022). Ids carry the shots.md row in
// visuals/README.md. Every composition takes `durationSeconds` and per-element `at`
// times in seconds from its own start, so the editor sets them from the recorded
// narration (playbook §1: never type programme times). Defaults hold every graphic
// >= build + 2.5 s (+0.3 s per label) and are placeholders until the narration exists.

const FPS = 30;
const bySeconds = <T extends { durationSeconds: number }>({ props }: { props: T }) => ({
  durationInFrames: Math.max(1, Math.round(props.durationSeconds * FPS)),
});
const common = { fps: FPS, width: 1920, height: 1080, calculateMetadata: bySeconds, durationInFrames: 150 } as const;

// ---------------------------------------------------------------------------
// The same hour (terrain)
// ---------------------------------------------------------------------------
const PLATE: TerrainSplitProps["plate"] = {
  src: "episodes/02/terrain/relief.jpg",
  band: "episodes/02/terrain/band_c3c4.png",
  width: 2999,
  height: 2993,
  summit: [1499.4, 1496.6],
  avalanche: [1681, 1308],
  metresPerPx: 5,
};
const split = (variant: TerrainSplitProps["variant"], over: Partial<TerrainSplitProps> = {}): TerrainSplitProps => ({
  variant,
  kicker: "The same hour · 26 Sep 2022",
  upper: { label: "Hilaree Nelson", sub: "late morning", altText: "~8,150 m", alt: 8150, at: 1.2 },
  lower: { label: "Avalanche", sub: "", altText: "~7,000 m · Camp 3 to Camp 4", alt: 7000, at: 3.0 },
  gapText: "1,100+ m",
  gapAt: 4.8,
  southText: "south side",
  tag: "~11:30 (also reported 8 am / afternoon)",
  tagAt: 6.2,
  closing: "",
  closingAt: 1.5,
  plate: PLATE,
  camera: { tilt: [55, 57], rotate: [47, 42], scale: [1.18, 1.26] },
  durationSeconds: 13,
  ...over,
});
const TERRAIN: [string, TerrainSplitProps][] = [
  ["Ep02-Map-SameHour", split("full")],
  [
    "Ep02-Map-SameHour-Preview",
    split("preview", {
      upper: { label: "", sub: "", altText: "", alt: 8150, at: 0.8 },
      lower: { label: "", sub: "", altText: "", alt: 7000, at: 1.6 },
      gapAt: 2.6,
      durationSeconds: 8,
    }),
  ],
  [
    "Ep02-Map-SameHour-Return",
    split("return", {
      closing: "probably within about an hour",
      closingAt: 1.2,
      camera: { tilt: [57, 57.5], rotate: [42, 40], scale: [1.26, 1.3] },
      durationSeconds: 10,
    }),
  ],
];

// ---------------------------------------------------------------------------
// Ridge diagram
// ---------------------------------------------------------------------------
const ridge = (mode: RidgeProps["mode"], over: Partial<RidgeProps> = {}): RidgeProps => ({
  mode,
  kicker: "Manaslu · the summit ridge",
  fore: "Fore-summit",
  foreSub: "where most stopped",
  true: "True summit",
  gap: "6–7 m",
  hedge: "(some say 3–6 m)",
  room: "room for two",
  up: "UP",
  down: "DOWN",
  card: "But how?",
  branchA: "Down the new ropes, with the Sherpa team",
  branchASub: "skis on lower down",
  branchB: "Skis on at the top",
  at: { ridge: 0.2, pins: 1.6, gap: 2.6, hedge: 3.4, room: 4.2, extra: 1.6, extra2: 3.0 },
  durationSeconds: 8,
  ...over,
});
const RIDGES: [string, RidgeProps][] = [
  ["Ep02-Ridge-TrueSummit", ridge("gap")],
  ["Ep02-Ridge-TwoRopes", ridge("ropes", { at: { ridge: 0, pins: 0, gap: 0, hedge: 0, room: 0, extra: 0.8, extra2: 2.6 }, durationSeconds: 8 })],
  ["Ep02-Ridge-ButHow", ridge("cursor", { at: { ridge: 0, pins: 0, gap: 0, hedge: 0, room: 0, extra: 1.0, extra2: 0 }, durationSeconds: 5 })],
  ["Ep02-Ridge-TwoWaysDown", ridge("twoWays", { at: { ridge: 0, pins: 0, gap: 0, hedge: 0, room: 0, extra: 1.0, extra2: 4.5 }, durationSeconds: 11 })],
];

// ---------------------------------------------------------------------------
// Text, punch and quote cards
// ---------------------------------------------------------------------------
const tc = (over: Partial<TextCardProps>): TextCardProps => ({
  style: "punch",
  ground: "none",
  scrim: 0.5,
  kicker: "",
  lines: [{ text: "", at: 0.4 }],
  quoted: true,
  attribution: "",
  attributionAt: 0.9,
  note: "",
  noteAt: 1.5,
  typeSeconds: 2.5,
  durationSeconds: 4.5,
  ...over,
});
const punch = (text: string, attribution: string, over: Partial<TextCardProps> = {}) =>
  tc({ lines: [{ text, at: 0.4 }], attribution, ...over });
const statement = (text: string, over: Partial<TextCardProps> = {}) =>
  tc({ style: "statement", quoted: false, lines: [{ text, at: 0.4 }], ...over });

const TEXTS: [string, TextCardProps][] = [
  // Cold open
  ["Ep02-Punch-TooDangerous-ColdOpen", punch("too dangerous", "Hilaree Nelson, 23 Sep 2022")],
  ["Ep02-Text-WhatChanged", statement("So what changed in four days?", { ground: "mono", durationSeconds: 5 })],
  // Setup / mountain
  [
    "Ep02-Card-AvalancheShare",
    statement("Avalanches:", {
      lines: [
        { text: "Avalanches:", at: 0.4, size: 64, color: "mist" },
        { text: "nearly half of all deaths on Manaslu", at: 0.9, size: 84 },
      ],
      durationSeconds: 5.5,
    }),
  ],
  // DP1
  [
    "Ep02-Quote-HerPost",
    punch("we ended our summit bid", "Hilaree Nelson, Instagram, 23 Sep 2022", { scrim: 0.6, durationSeconds: 5 }),
  ],
  ["Ep02-Punch-TooDangerous", punch("too dangerous", "Hilaree Nelson, 23 Sep 2022", { lines: [{ text: "too dangerous", at: 0.3, color: "orange" }] })],
  ["Ep02-Punch-MountainSaidNo", punch("the mountain said no", "Jim Morrison, Sep 2022")],
  [
    "Ep02-Quote-Homesick",
    punch("hopelessly homesick", "Hilaree Nelson, Instagram, 23 Sep 2022", { durationSeconds: 5 }),
  ],
  [
    "Ep02-Names-SherpaTeam",
    statement("", {
      ground: "ink",
      lines: [
        { text: "Palden Namgye", at: 0.4, size: 84 },
        { text: "Yulha Nurbu", at: 1.2, size: 84 },
        { text: "Pemba Sharwa", at: 2.0, size: 84 },
      ],
      attribution: "as named in Hilaree Nelson's post, 23 Sep 2022",
      attributionAt: 2.6,
      durationSeconds: 6,
    }),
  ],
  ["Ep02-Punch-SmilingLaughing", punch("Smiling and laughing felt amazing!", "Hilaree Nelson, 23 Sep 2022", { durationSeconds: 5 })],
  ["Ep02-Text-WhoElse", statement("Who else is on it?", { ground: "ink", durationSeconds: 4.5 })],
  // The turn (26 Sep: mono)
  [
    "Ep02-Date-26Sep",
    statement("26 September 2022", {
      ground: "mono",
      lines: [{ text: "26 September 2022", at: 0.5, size: 110 }],
      durationSeconds: 5,
    }),
  ],
  ["Ep02-Punch-BuriedRope", punch("had buried the rope", "Elite Exped (the rope-fixing company), 26 Sep 2022", { scrim: 0.6 })],
  [
    "Ep02-Names-Fixers",
    statement("", {
      ground: "mono",
      lines: [
        { text: "Pam Dorjee Sherpa", at: 0.3, size: 72 },
        { text: "Karma Gelje Sherpa", at: 1.3, size: 72 },
        { text: "Pasang Nima Sherpa", at: 2.3, size: 72 },
        { text: "Dawa Chettar Sherpa", at: 3.3, size: 72 },
      ],
      durationSeconds: 7,
    }),
  ],
  ["Ep02-Punch-AirBelow", punch("8,000 feet of air below", "an experienced guide, Outside, 27 Sep 2022", { durationSeconds: 5 })],
  // DP2 and the fall
  ["Ep02-Punch-Nervous", punch("I was really nervous.", "Hilaree Nelson, after skiing Lhotse, 2018", { durationSeconds: 5 })],
  [
    "Ep02-Quote-Transitioned",
    punch("from climbing to skiing", "Jim Morrison", { scrim: 0.55, durationSeconds: 5 }),
  ],
  [
    "Ep02-Quote-SkiedFirst",
    tc({
      style: "typed",
      ground: "mono",
      lines: [{ text: "Hilaree followed…", at: 0.5 }],
      typeSeconds: 1.6,
      attribution: "Jim Morrison",
      attributionAt: 1.0,
      durationSeconds: 5,
    }),
  ],
  [
    "Ep02-Text-SweptOff",
    tc({
      style: "typed",
      ground: "mono",
      lines: [{ text: "swept off her feet", at: 0.5 }],
      typeSeconds: 1.4,
      attribution: "Jim Morrison",
      attributionAt: 1.0,
      durationSeconds: 5,
    }),
  ],
  // The same hour / Anup Rai
  ["Ep02-Punch-15Days", punch("15 days", "Yukta Gurung, quoted in the Kathmandu Post, 27 Sep 2022", { durationSeconds: 5 })],
  ["Ep02-Punch-SmilingBuddha", punch("the smiling Buddha", "Jost Kobusch, climber, on Anup Rai", { durationSeconds: 5 })],
  [
    "Ep02-Stat-345",
    tc({
      style: "statement",
      quoted: false,
      scrim: 0.6,
      lines: [{ text: "$345 a month", at: 0.4, size: 128 }],
      note: "about 45,800 rupees",
      noteAt: 1.0,
      durationSeconds: 5,
    }),
  ],
  ["Ep02-Punch-LostInPress", punch("Lost in the press", "Alan Arnette, 28 Sep 2022", { durationSeconds: 5 })],
  ["Ep02-Text-WhySki", statement("Why ski a slope like that?", { ground: "ink", durationSeconds: 4.5 })],
  ["Ep02-Punch-HarderObjectives", punch("deeper into harder objectives", "Hilaree Nelson, 2019", { durationSeconds: 5 })],
  // What changed
  ["Ep02-Punch-LifeBroken", punch("…my life is broken.", "Lalita Rai, Anup Rai's widow · Thomson Reuters Foundation, Feb 2023", { durationSeconds: 5.5 })],
  [
    "Ep02-Card-2026",
    statement("", {
      ground: "ink",
      kicker: "September 2026",
      lines: [
        { text: "Dhruba Jyoti Guha", at: 0.4, size: 80 },
        { text: "Fursemba Sherpa", at: 1.2, size: 80 },
        { text: "Season closed · 493 permit holders sent home", at: 3.2, size: 46, color: "ice" },
      ],
      durationSeconds: 7,
    }),
  ],
  // Close
  [
    "Ep02-Text-Question",
    statement("What would you have done?", {
      ground: "mono",
      lines: [{ text: "What would you have done?", at: 0.6 }],
      note: "Walk away, or go back up? Tell us in the comments.",
      noteAt: 3.6,
      durationSeconds: 8,
    }),
  ],
  [
    "Ep02-Punch-FineLine",
    tc({
      scrim: 0.45,
      lines: [
        { text: "a very fine line…", at: 0.4 },
      ],
      attribution: "Hilaree Nelson, 2018",
      attributionAt: 1.0,
      durationSeconds: 8,
    }),
  ],
];

// ---------------------------------------------------------------------------
// Fact / name cards (no portraits)
// ---------------------------------------------------------------------------
const FACTS: [string, FactCardProps][] = [
  [
    "Ep02-Card-Yukta",
    {
      ground: "ink",
      scrim: 0.5,
      kicker: "Leader of the rope fixers",
      name: "Pur Bahadur “Yukta” Gurung",
      nameAt: 0.3,
      lines: [
        { text: "Laprak, Gorkha", at: 1.2 },
        // shots.md row 27 also asks for "started as a porter" (S48). Left off: S48 is
        // about the later Yukta Gurung, and no source links him to this leader (S3).
      ],
      durationSeconds: 6,
    },
  ],
  [
    "Ep02-Card-AnupRai",
    {
      ground: "ink",
      scrim: 0.5,
      kicker: "",
      name: "Anup Rai",
      nameAt: 0.3,
      lines: [
        { text: "34", small: "(some reports: 33)", at: 1.0 },
        { text: "Sankhuwasabha, eastern Nepal", at: 1.8 },
        { text: "Everest summit, 13 May 2022", small: "(his 4th)", at: 2.8, color: "ice" },
      ],
      durationSeconds: 7,
    },
  ],
  [
    "Ep02-Card-DawaChhiring",
    {
      ground: "mono",
      scrim: 0.5,
      kicker: "2 October 2022",
      name: "Dawa Chhiring Sherpa",
      nameAt: 0.4,
      lines: [{ text: "Avalanche between Camp 1 and Camp 2", at: 1.4 }],
      durationSeconds: 6,
    },
  ],
  [
    "Ep02-Card-YuktaLater",
    {
      ground: "ink",
      scrim: 0.5,
      kicker: "",
      name: "Pur Bahadur “Yukta” Gurung",
      nameAt: 0.3,
      lines: [
        { text: "1989–2026", at: 1.0, color: "mist" },
        { text: "“I thought I was dead.”", at: 2.4 },
      ],
      durationSeconds: 7,
    },
  ],
];

// ---------------------------------------------------------------------------
// Overlays on alpha: time tags, lower thirds, altimeter, labels
// ---------------------------------------------------------------------------
const TAGS: [string, TimeTagsProps][] = [
  ["Ep02-Tags-ColdOpenSummit", { tags: [{ text: "10:42", small: "by Morrison's account", at: 0.3, color: "orange" }, { text: "8,163 m", small: "", at: 1.0, color: "ice" }], durationSeconds: 4.5 }],
  ["Ep02-Tags-FixersSummit", { tags: [{ text: "15 Sep · 8:28 pm", small: "", at: 0.3, color: "ice" }, { text: "waist-deep snow", small: "", at: 1.0, color: "mist" }], durationSeconds: 4.5 }],
  ["Ep02-Tags-SummitTimes", { tags: [{ text: "10:42", small: "Morrison", at: 0.3, color: "orange" }, { text: "11:30", small: "operator", at: 1.2, color: "mist" }], durationSeconds: 5 }],
  ["Ep02-Tags-MorrisonAccount", { tags: [{ text: "Morrison's account", small: "", at: 0.3, color: "mist" }], durationSeconds: 5 }],
  ["Ep02-Tags-C3C4", { tags: [{ text: "C3 6,800 m → C4 7,450 m", small: "", at: 0.3, color: "ice" }], durationSeconds: 4.5 }],
  ["Ep02-Tags-AvalancheTime", { tags: [{ text: "~11:30", small: "also reported 8 am / afternoon", at: 0.3, color: "ice" }], durationSeconds: 5 }],
  ["Ep02-Tags-Swept", { tags: [{ text: "More than 13 swept", small: "", at: 0.3, color: "ice" }, { text: "12–14 injured", small: "reports vary", at: 1.4, color: "mist" }], durationSeconds: 6 }],
];
const LOWER: [string, Ep02LowerThirdProps][] = [
  ["Ep02-LowerThird-WEF", { name: "Hilaree Nelson, 2018", role: "", size: "large", durationSeconds: 5 }],
  ["Ep02-LowerThird-Nelson", { name: "Hilaree Nelson, 49", role: "captain, The North Face athlete team", size: "large", durationSeconds: 6 }],
  ["Ep02-LowerThird-Watson", { name: "Dave Watson", role: "Furtenbach Adventures", size: "small", durationSeconds: 5 }],
  ["Ep02-LowerThird-Tarso", { name: "Gabriel Tarso and his Sherpa, Dawa", role: "", size: "small", durationSeconds: 5 }],
  ["Ep02-LowerThird-SearchFlight", { name: "Capt. Surendra Paudel, Simrik Air", role: "search leader Mingma Tenzi Sherpa", size: "small", durationSeconds: 6 }],
];
const ALTIMETER: [string, AltimeterProps][] = [
  [
    "Ep02-Altimeter-SummitDay",
    {
      date: "26 Sep 2022",
      steps: [
        { at: 0, time: "Camp 4", alt: 7450, altText: "", note: "" },
        { at: 5, time: "10:42", alt: 8163, altText: "8,163 m", note: "Morrison's account" },
      ],
      scaleFrom: 6800,
      scaleTo: 8300,
      durationSeconds: 10,
    },
  ],
];

// ---------------------------------------------------------------------------
// Charts, timelines, columns, camps
// ---------------------------------------------------------------------------
const TIMELINES: [string, TimelineProps][] = [
  [
    "Ep02-Timeline-20to22Sep",
    {
      ground: "ink",
      kicker: "Manaslu · September 2022",
      ticks: [20, 21, 22, 23, 24, 25, 26].map((d, i) => ({ label: `${d} Sep`, pos: i / 6, dim: d > 22 })),
      events: [
        { pos: 0, lane: 1, text: "up to 3 ft of new snow", at: 0.8, accent: false },
        { pos: 1 / 6, lane: -1, text: "~120 turn back", at: 2.2, accent: false },
        { pos: 2 / 6, lane: 2, text: "Harila's team: summit after 19 h", at: 3.6, accent: false },
        { pos: 2 / 6, lane: -2, text: "Nelson & Morrison stop, C3–C4", at: 5.2, accent: true },
      ],
      span: null,
      stamp: null,
      durationSeconds: 9.5,
    },
  ],
  [
    "Ep02-Timeline-FourDays",
    {
      ground: "ink",
      kicker: "Four days",
      ticks: [20, 21, 22, 23, 24, 25, 26].map((d, i) => ({ label: `${d} Sep`, pos: i / 6, dim: d !== 22 && d !== 26 })),
      events: [
        { pos: 2 / 6, lane: 1, text: "“too dangerous”: she turns back", at: 0.8, accent: true },
        { pos: 1, lane: 1, text: "the same slope, again", at: 3.0, accent: true },
      ],
      span: { from: 2 / 6, to: 1, label: "four days", at: 1.8 },
      stamp: null,
      durationSeconds: 7,
    },
  ],
  [
    "Ep02-Timeline-EmptyAutumns",
    {
      ground: "ink",
      kicker: "The true summit in autumn",
      ticks: [
        { label: "1976", pos: 0.04, dim: false },
        { label: "Sep 2021", pos: 0.86, dim: false },
        { label: "2022", pos: 1, dim: true },
      ],
      events: [{ pos: 0.86, lane: -1, text: "someone stands on it again", at: 3.4, accent: false }],
      span: { from: 0.04, to: 0.86, label: "45 autumns: nobody on top", at: 0.8 },
      stamp: { text: "Oct 2021: only the true summit counts", at: 5.0 },
      durationSeconds: 9,
    },
  ],
];
const COLUMNS: [string, ColumnsProps][] = [
  [
    "Ep02-Strip-Failures",
    {
      variant: "failures",
      ground: "ink",
      kicker: "Hilaree Nelson · the other half",
      items: [
        { title: "Papsura", sub: "2013 · no summit", at: 0.6, icon: "peak" },
        { title: "Hkakabo Razi", sub: "2014 · no summit", at: 1.6, icon: "peak" },
        { title: "Mount Tyree", sub: "2020 · no summit", at: 2.6, icon: "peak" },
      ],
      footer: "Then a two-year break",
      footerAt: 4.2,
      durationSeconds: 8,
    },
  ],
  [
    "Ep02-Signs-Three",
    {
      variant: "signs",
      ground: "ink",
      kicker: "Seen from base camp",
      items: [
        { title: "“finally drying out”", sub: "the forecaster", at: 0.6, icon: "cloud" },
        { title: "A rope to the top", sub: "the fixers", at: 2.2, icon: "rope" },
        { title: "A team on top", sub: "22 Sep", at: 3.8, icon: "flag" },
      ],
      footer: "",
      footerAt: 0,
      durationSeconds: 8,
    },
  ],
  [
    "Ep02-Accounts-FirstReports",
    {
      variant: "accounts",
      ground: "ink",
      kicker: "First reports did not agree",
      items: [
        { title: "a crevasse", sub: "Himalayan Times", at: 0.6, icon: "none" },
        { title: "a ski that “skidded off”", sub: "her operator", at: 1.6, icon: "none" },
        { title: "a small avalanche", sub: "Jim Morrison", at: 2.6, icon: "none" },
      ],
      footer: "",
      footerAt: 0,
      durationSeconds: 7,
    },
  ],
];
const CAMPS_BASE: CampsProps["camps"] = [
  { id: "bc", label: "Base Camp", alt: 4800, altText: "4,800 m" },
  { id: "c1", label: "Camp 1", alt: 5600, altText: "5,600 m" },
  { id: "c2", label: "Camp 2", alt: 6400, altText: "6,400 m" },
  { id: "c3", label: "Camp 3", alt: 6800, altText: "6,800 m" },
  { id: "c4", label: "Camp 4", alt: 7450, altText: "" }, // no C4 number on screen (README)
  { id: "top", label: "Summit", alt: 8163, altText: "8,163 m" },
];
const CAMPS: [string, CampsProps][] = [
  ["Ep02-Route-Pause", { ground: "ink", kicker: "Manaslu · normal route", camps: CAMPS_BASE, drawAt: 0.4, marker: { between: ["c3", "c4"], text: "22 Sep: they stop", at: 2.8, pulse: false }, notes: [], durationSeconds: 7 }],
  ["Ep02-Route-Midroll", { ground: "ink", kicker: "Manaslu · normal route", camps: CAMPS_BASE, drawAt: 0, marker: { between: ["c3", "c4"], text: "", at: 0, pulse: true }, notes: [], durationSeconds: 5 }],
  ["Ep02-Route-Watson", { ground: "mono", kicker: "26 Sep 2022", camps: CAMPS_BASE, drawAt: 0, marker: null, notes: [{ camp: "c3", text: "One guide keeps his team at Camp 3", small: "Dave Watson, Furtenbach Adventures", at: 0.8 }], durationSeconds: 6 }],
  ["Ep02-Route-Search", { ground: "ink", kicker: "26 Sep 2022", camps: CAMPS_BASE, drawAt: 0, marker: { between: ["c3", "c4"], text: "the broken slope", at: 0.6, pulse: false }, notes: [{ camp: "c4", text: "Their Sherpa team, stuck above it", small: "", at: 1.8 }], durationSeconds: 6.5 }],
];

const TITLE: [string, ChapterCardProps] = [
  "Ep02-Title",
  { variant: "title", kicker: "Decision Altitude", title: "Manaslu 2022", subtitle: "She said no, then went back", durationSeconds: 5 },
];

export const Ep02Compositions: React.FC = () => (
  <Folder name="Ep02-Manaslu2022">
    <Composition id={TITLE[0]} component={ChapterCard} schema={chapterCardSchema} {...common} defaultProps={TITLE[1]} />
    {TERRAIN.map(([id, p]) => (
      <Composition key={id} id={id} component={TerrainSplit} schema={terrainSplitSchema} {...common} defaultProps={p} />
    ))}
    {RIDGES.map(([id, p]) => (
      <Composition key={id} id={id} component={Ridge} schema={ridgeSchema} {...common} defaultProps={p} />
    ))}
    {TEXTS.map(([id, p]) => (
      <Composition key={id} id={id} component={TextCard} schema={textCardSchema} {...common} defaultProps={p} />
    ))}
    {FACTS.map(([id, p]) => (
      <Composition key={id} id={id} component={FactCard} schema={factCardSchema} {...common} defaultProps={p} />
    ))}
    {TAGS.map(([id, p]) => (
      <Composition key={id} id={id} component={TimeTags} schema={timeTagsSchema} {...common} defaultProps={p} />
    ))}
    {LOWER.map(([id, p]) => (
      <Composition key={id} id={id} component={Ep02LowerThird} schema={lowerThirdSchema} {...common} defaultProps={p} />
    ))}
    {ALTIMETER.map(([id, p]) => (
      <Composition key={id} id={id} component={Altimeter} schema={altimeterSchema} {...common} defaultProps={p} />
    ))}
    {TIMELINES.map(([id, p]) => (
      <Composition key={id} id={id} component={Timeline} schema={timelineSchema} {...common} defaultProps={p} />
    ))}
    {COLUMNS.map(([id, p]) => (
      <Composition key={id} id={id} component={Columns} schema={columnsSchema} {...common} defaultProps={p} />
    ))}
    {CAMPS.map(([id, p]) => (
      <Composition key={id} id={id} component={CampLadder} schema={campsSchema} {...common} defaultProps={p} />
    ))}
    <Composition
      id="Ep02-Chart-Permits"
      component={Bars}
      schema={barsSchema}
      {...common}
      defaultProps={{
        kicker: "Manaslu permits · autumn",
        bars: [
          { label: "2021", value: 171, display: "171", at: 0.6, accent: false },
          { label: "2022", value: 404, display: "404", at: 1.8, accent: true },
        ],
        axisMax: 420,
        tag: "407 by season end",
        tagValue: 407,
        tagAt: 3.4,
        durationSeconds: 7.5,
      }}
    />
    <Composition
      id="Ep02-Dots-77of407"
      component={DotsOfTotal}
      schema={dotsSchema}
      {...common}
      defaultProps={{
        kicker: "Autumn 2022",
        total: 407,
        lit: 77,
        figure: "77",
        restLabel: "of 407 foreign climbers with permits",
        litLabel: "reached the top",
        fieldAt: 0.3,
        litAt: 2.0,
        durationSeconds: 7,
      }}
    />
    <Composition
      id="Ep02-News-Kantipur"
      component={NewsCard}
      schema={newsCardSchema}
      {...common}
      defaultProps={{
        outlet: "Kantipur",
        stamp: "26 Sep 2022 · 4:32 pm",
        ne: "अनुप बेहोस छन्",
        en: "Anup is unconscious.",
        enAt: 1.6,
        note: "(translated)",
        second: "",
        secondAt: 6.0,
        durationSeconds: 10,
      }}
    />
    <Composition
      id="Ep02-Memorial"
      component={Memorial}
      schema={memorialSchema}
      {...common}
      defaultProps={{
        image: "episodes/02/photos/manaslu-range-samdesherpa.jpg", // people-free; the Timang original shows two people
        names: ["Hilaree Nelson", "Anup Rai", "Dawa Chhiring Sherpa"],
        nameAt: [0.8, 2.2, 3.6],
        closing: "The rope fixers. Her Sherpa team. The pilots.",
        closingAt: 8.0,
        durationSeconds: 12,
      }}
    />
    <Composition
      id="Ep02-Speck-Overlay"
      component={SpeckOverlay}
      schema={speckSchema}
      {...common}
      defaultProps={{
        appearAt: 1.0,
        visibleSeconds: 1.8,
        from: [905, 330],
        to: [952, 640],
        sizePx: 4,
        color: "#1B232C",
        reconstruction: true,
        previewPlate: true,
        durationSeconds: 5,
      }}
    />
    <Composition id="Ep02-Place-Manaslu" component={PlaceLabel} schema={placeLabelSchema} {...common} defaultProps={{ ne: "मनास्लु", en: "Manaslu", durationSeconds: 5 }} />
    <Composition id="Ep02-Label-Illustrative" component={FootageLabel} schema={footageLabelSchema} {...common} defaultProps={{ text: "Illustrative footage", durationSeconds: 8 }} />
    <Composition id="Ep02-Label-Reconstruction" component={FootageLabel} schema={footageLabelSchema} {...common} defaultProps={{ text: "Reconstruction", durationSeconds: 8 }} />
    <Composition
      id="Ep02-SubscribeTag"
      component={SubscribeTag}
      schema={subscribeTagSchema}
      fps={FPS}
      width={1920}
      height={1080}
      durationInFrames={240}
      defaultProps={{ line: "One real decision. Every episode.", cta: "Subscribe" }}
    />
    <Composition id="Ep02-Lens1-Title" component={LensTitle} schema={lensTitleSchema} {...common} defaultProps={{ kicker: "Lens", question: "Why do careful people go back?", research: "McCammon, 2004 · 715 avalanche accidents", researchAt: 1.6, durationSeconds: 6 }} />
    <Composition
      id="Ep02-Lens1-Signs"
      component={LensSigns}
      schema={lensSignsSchema}
      {...common}
      defaultProps={{
        kicker: "Lens · 715 avalanche accidents",
        total: 7,
        headline: "Seven clear danger signs",
        conditions: ["best trained", "a slope they knew", "other people near"],
        conditionsAt: 2.4,
        extraMin: 3,
        extraMax: 4,
        extraAt: 4.4,
        extraLabel: "3 to 4 more danger signs",
        research: "McCammon, 2004",
        durationSeconds: 10,
      }}
    />
    <Composition id="Ep02-Lens2-Title" component={LensTitle} schema={lensTitleSchema} {...common} defaultProps={{ kicker: "Lens", question: "Why would an expert ski that?", research: "Westhoff et al., BMJ 2012 · Himalayan Database", researchAt: 1.6, durationSeconds: 6 }} />
    <Composition
      id="Ep02-Lens2-Experience"
      component={LensExperience}
      schema={lensExperienceSchema}
      {...common}
      defaultProps={{
        kicker: "Lens · Himalayan Database",
        headline: "~24,000 climbers · 40 years",
        leftTitle: "Reaching the top",
        leftNote: "rises with experience",
        rightTitle: "Risk of dying",
        rightNote: "no change",
        axisLabel: "more expeditions",
        leftAt: 1.4,
        rightAt: 4.0,
        research: "Westhoff et al., BMJ 2012",
        footnote: "Hired high-altitude workers were not in the study.",
        footnoteAt: 7.5,
        durationSeconds: 11,
      }}
    />
    {(
      [
        ["Ep02-WEF-ColdOpen", { src: "", still: "episodes/02/wef/wef_0026.jpg", trimBefore: 24.8, lowerThird: true, name: "Hilaree Nelson, 2018", role: "", punch: "", punchAt: 0, durationSeconds: 4.3 }],
        ["Ep02-WEF-Hkakabo", { src: "", still: "episodes/02/wef/wef_0783.jpg", trimBefore: 779.6, lowerThird: false, name: "", role: "", punch: "never wished that we hadn't tried", punchAt: 5.0, durationSeconds: 8 }],
        ["Ep02-WEF-Ropes", { src: "", still: "episodes/02/wef/wef_0566.jpg", trimBefore: 562.85, lowerThird: false, name: "", role: "", punch: "all by yourself", punchAt: 5.0, durationSeconds: 7.1 }],
      ] as const
    ).map(([id, p]) => (
      <Composition key={id} id={id} component={WefFrame} schema={wefSchema} {...common} defaultProps={p} />
    ))}
  </Folder>
);
