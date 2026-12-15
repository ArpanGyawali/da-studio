// Episode 05 (British Airways 5390, 10 June 1990): every Remotion graphic, as PURE DATA.
// compositions.tsx registers each one in Studio (folder Ep05-BA5390); registry.ts maps
// `component` to the React component; scripts/render-ep05.mjs reads this file (via esbuild)
// for previews, clips and visuals/ep05_props.json.
//
// Contract: { id: { component, props (JSON; every time is in seconds from the clip's own
// start), seconds, type: "overlay" (alpha) | "full" (opaque) } }.
// The narration is not final: `seconds` and every `at` here are DEFAULTS that obey the
// hold rule (build + 2.5 s). The edit re-times a clip by passing new props (always
// `durationSeconds`, plus whichever `at` values must land on a word).
// Wording: verbatim from shots.md (row numbers in the comments). Clock times are local
// (UTC + 1). The engineer is never named. No A211-9D anywhere.

export type Item05 = {
  component: string;
  type: "overlay" | "full";
  seconds: number;
  props: Record<string, unknown>;
  folder?: string; // Studio subfolder under Ep05-BA5390
};

const item = (component: string, type: Item05["type"], seconds: number, props: Record<string, unknown>, folder?: string): Item05 => ({
  component,
  type,
  seconds,
  props: { ...props, durationSeconds: seconds },
  folder,
});

const hms = (h: number, m: number, s = 0) => h * 3600 + m * 60 + s;
const SAT = (h: number, m = 0) => h * 60 + m; // minutes from SAT 00:00
const SUN = (h: number, m = 0) => 1440 + h * 60 + m;

// ---------------------------------------------------------------------------
// 1. The bolts: the real AAIB photograph (M01, OGL v3.0), then the three cut-outs
// ---------------------------------------------------------------------------
const HEADS = {
  old: { key: "old", label: "THE OLD ONE", part: "A211-7D", accent: false },
  right: { key: "right", label: "THE RIGHT ONE", part: "A211-8D", accent: false },
  fitted: { key: "fitted", label: "THE ONE HE FITTED", part: "A211-8C", accent: true },
};
const PHOTO_WHOLE = { x: 441, y: 262, scale: 2.05 };

const BOLTS: Record<string, Item05> = {
  // #50: the old bolt alone
  "Ep05-ThreeBolts-1": item("ThreeBolts", "full", 5, { heads: [{ ...HEADS.old, at: 0.3 }], slideSeconds: 0.7, push: [1, 1.03] }, "Ep05-Bolts"),
  // #51b: the right one arrives beside it
  "Ep05-ThreeBolts-2": item("ThreeBolts", "full", 5.5, { heads: [{ ...HEADS.old, at: 0 }, { ...HEADS.right, at: 0.6 }], slideSeconds: 0.7, push: [1, 1.03] }, "Ep05-Bolts"),
  // #57b: the one he fitted, visibly smaller, in amber
  "Ep05-ThreeBolts-3": item("ThreeBolts", "full", 7, { heads: [{ ...HEADS.old, at: 0 }, { ...HEADS.right, at: 0 }, { ...HEADS.fitted, at: 0.8 }], slideSeconds: 0.8, push: [1, 1.04] }, "Ep05-Bolts"),
  // M01 whole plate, slow push
  "Ep05-BoltPhoto-Whole": item("BoltPhoto", "full", 6, { from: PHOTO_WHOLE, to: { x: 441, y: 270, scale: 2.2 }, moveAt: 0, moveSeconds: 6, ring: null, fadeIn: 0.4, fadeOut: 0.5 }, "Ep05-Bolts"),
  // M01: move from the plate to the thin head
  "Ep05-BoltPhoto-Thin": item("BoltPhoto", "full", 6, { from: PHOTO_WHOLE, to: { x: 413, y: 317, scale: 5.2 }, moveAt: 0.6, moveSeconds: 2.2, ring: null, fadeIn: 0.4, fadeOut: 0.5 }, "Ep05-Bolts"),
  // M01: the gap round the thin head, with the 0.66 mm call-out (shank diameter difference)
  "Ep05-BoltPhoto-Gap": item("BoltPhoto", "full", 7, { from: { x: 413, y: 317, scale: 3.4 }, to: { x: 440, y: 317, scale: 6.2 }, moveAt: 0.2, moveSeconds: 2.0, ring: { at: 2.0, drawSeconds: 0.9, text: "0.66 mm", sub: "TOO THIN", labelAt: 2.8 }, fadeIn: 0.4, fadeOut: 0.5 }, "Ep05-Bolts"),
  // #53: the right one against the old one, in profile
  "Ep05-BoltCompare": item("BoltCompare", "full", 6.5, { chip: null, boltsAt: 0.3, diffAt: 2.2, left: { label: "THE RIGHT ONE", part: "A211-8D" }, right: { label: "THE OLD ONE", part: "A211-7D" }, diffText: "0.1 in SHORTER" }, "Ep05-Bolts"),
  // #59 state 1: the thin bolt goes in, turns, and the screwdriver clicks
  "Ep05-BoltNut-1": item("BoltNut", "full", 7.5, { fitAt: 0.5, fitSeconds: 1.2, turnAt: 1.9, turnSeconds: 2.4, clickAt: 4.3, slipAt: null, slipTurnsPerSecond: 1.2, anatomy: { at: 0.3 }, labels: [], unit: "lbf in" }, "Ep05-Bolts"),
  // #59c state 2: the thread slips over the nut; the three numbers
  "Ep05-BoltNut-2": item(
    "BoltNut",
    "full",
    9.5,
    {
      fitAt: null,
      fitSeconds: 1,
      turnAt: 0.4,
      turnSeconds: 1.4,
      clickAt: null,
      slipAt: 1.8,
      slipTurnsPerSecond: 1.2,
      anatomy: null,
      labels: [
        { key: "MANUAL", value: "15", at: 2.8, tone: "plain" },
        { key: "SET", value: "20", at: 3.9, tone: "plain" },
        { key: "SLIPPED AT (AVERAGE)", value: "4.7", at: 5.2, tone: "red" },
      ],
      unit: "lbf in",
    },
    "Ep05-Bolts",
  ),
  // #62: flush head against sunk head; HOLES TOO BIG slides to BOLT TOO THIN
  "Ep05-Countersink": item("Countersink", "full", 11, { sinkAt: 0.6, sinkSeconds: 1.2, tag: { text: "as he later told a colleague", at: 2.6 }, seen: { text: "HOLES TOO BIG", at: 2.2 }, truth: { text: "BOLT TOO THIN", at: 5.0 }, pushAt: 7.0, research: { text: "Investigators' psychologist, 1992", at: 7.4 } }, "Ep05-Bolts"),
  // #54: the drawer
  "Ep05-Drawer": item("Drawer", "full", 6.5, { boltsAt: 0.5, labels: [{ text: "MINIMUM STOCK", value: "50", at: 1.4, accent: false }, { text: "IN THE DRAWER", value: "4 or 5", at: 2.6, accent: true }] }, "Ep05-Bolts"),
  // #101: the torque tests on one scale
  "Ep05-TorqueTests": item(
    "TorqueScale",
    "full",
    9,
    {
      max: 22,
      marks: [
        { value: 15, text: "MANUAL", at: 0.8, tone: "plain", side: "left" },
        { value: 20, text: "SET", at: 1.8, tone: "plain", side: "left" },
        { value: 4.7, text: "AVERAGE SLIP", at: 3.4, tone: "red", side: "right" },
        { value: 12, text: "MAXIMUM", at: 4.8, tone: "amber", side: "right" },
      ],
      unit: "lbf in",
    },
    "Ep05-Bolts",
  ),
};

// ---------------------------------------------------------------------------
// 2. RG_NINETY: 90 positions round the windscreen (84 thin + the 6 old ones put back)
// ---------------------------------------------------------------------------
const FRONT = { x: 0, y: 0, scale: 1 };
const still = (c = FRONT) => ({ from: c, to: c, at: 0, seconds: 1 });
const ninety = (over: Record<string, unknown>) => ({ outlineAt: 0.1, base: null, worn: 0, thin: null, old: null, remain: null, counter: null, glow: null, nose: null, camera: still(), chip: null, page: null, lines: [], linesY: 930, ...over });
const NOSE_NEAR = { x: 410, y: -120, scale: 1 };
const NOSE_FAR = { x: 0, y: 40, scale: 0.42 };

const NINETY: Record<string, Item05> = {
  // #12-13 cold open: 84 light amber, the six sit muted; pull back to the nose
  "Ep05-Ninety-C": item("Ninety", "full", 6, ninety({ thin: { at: 0.5, seconds: 1.4 }, old: { litAt: null }, nose: { at: 2.1, seat: true }, camera: { from: NOSE_NEAR, to: NOSE_FAR, at: 2.1, seconds: 1.0 } }), "Ep05-Ninety"),
  // #24: the nose, the left screen alone fills with light
  "Ep05-Ninety-0": item("Ninety", "full", 6.5, ninety({ nose: { at: 0.1, seat: false }, glow: { at: 1.3 }, camera: still(NOSE_FAR), lines: [{ text: "REPLACED 27 HOURS EARLIER · FIRST FLIGHT", at: 1.9, tone: "plain" }], linesY: 965 }), "Ep05-Ninety"),
  // #49: empty outline, ~04:00, the manual flicks open and shut
  "Ep05-Ninety-1a": item("Ninety", "full", 4.5, ninety({ chip: { text: "~04:00", at: 0.6 }, page: { at: 1.1 } }), "Ep05-Ninety"),
  // #49c: ninety white dots, counter to 90, a few worn
  "Ep05-Ninety-1": item("Ninety", "full", 5.5, ninety({ base: { kind: "white", at: 0.4, seconds: 2.0 }, worn: 9, counter: { to: 90, at: 0.4, seconds: 2.0 } }), "Ep05-Ninety"),
  // #58: 84 amber, then the same six lit in their own colour
  "Ep05-Ninety-2": item(
    "Ninety",
    "full",
    10,
    ninety({
      base: { kind: "holes", at: 0, seconds: 0.1 },
      thin: { at: 0.5, seconds: 1.8 },
      old: { litAt: 4.4 }, counter: { to: 84, at: 0.5, seconds: 1.8 },
      lines: [
        { text: "84 · THE ONE HE FITTED · TOO THIN", at: 2.4, tone: "amber" },
        { text: "6 · OLD BOLTS PUT BACK · TOO SHORT", at: 4.8, tone: "old" },
      ],
      linesY: 880,
    }),
    "Ep05-Ninety",
  ),
  // #40: the empty frame, one bolt left
  "Ep05-Ninety-E": item("Ninety", "full", 4.5, ninety({ base: { kind: "holes", at: 0.3, seconds: 1.0 }, remain: { count: 1, at: 1.3, pulse: true }, lines: [{ text: "1 BOLT LEFT", at: 1.5, tone: "amber" }] }), "Ep05-Ninety"),
  // #100: eleven bolts still in the windscreen found at Cholsey
  "Ep05-Ninety-F": item("Ninety", "full", 5.5, ninety({ base: { kind: "holes", at: 0.3, seconds: 0.6 }, remain: { count: 11, at: 1.0, pulse: false }, lines: [{ text: "11 BOLTS STILL IN IT", at: 2.0, tone: "amber" }] }), "Ep05-Ninety"),
};

// ---------------------------------------------------------------------------
// 4. RG_PRESSURE: fitted from outside; the cabin pressure pushes it off its frame
// ---------------------------------------------------------------------------
const PRESSURE: Record<string, Item05> = {
  "Ep05-Pressure": item("Pressure", "full", 8, { variant: "outside", drawAt: 0.2, arrowsAt: 1.6, labels: { cabin: { text: "CABIN", at: 0.9 }, outside: { text: "OUTSIDE", at: 1.2 }, hold: { text: "BOLTS ONLY", at: 3.4 } } }),
  // trial: a window fitted from inside, which the same pressure pushes INTO its frame
  "Ep05-Pressure-Plug": item("Pressure", "full", 7, { variant: "plug", drawAt: 0.2, arrowsAt: 1.6, labels: { cabin: { text: "CABIN", at: 0.9 }, outside: { text: "OUTSIDE", at: 1.2 }, hold: { text: "PRESSURE HOLDS IT", at: 3.2 } } }),
};

// ---------------------------------------------------------------------------
// 5. Radio / transcript cards (the narrator with a radio filter; label "transcript")
// ---------------------------------------------------------------------------
const NOTE = "Official radio transcript, 10 June 1990";
const line = (text: string, at: number, seconds: number, over: Record<string, unknown> = {}) => ({ text, at, seconds, words: null, tone: "main", scatterAt: null, ...over });
const radio = (stamp: string, speaker: string, lines: unknown[], over: Record<string, unknown> = {}) => ({ layout: "card", ground: "none", scrim: 0.62, stamp, speaker, note: NOTE, lines, waveFlatAt: null, push: [1, 1.03], ...over });

const RADIO: Record<string, Item05> = {
  // c05, the first frame of the film, over the dim cockpit reconstruction
  "Ep05-Radio-c05": item("Radio05", "overlay", 10.5, radio("SUNDAY · 08:45", "SPEEDBIRD 5390", [line("The captain is half sucked out of the aeroplane, I understand.", 0.6, 4.2), line("I believe he is dead.", 5.6, 1.6)], { waveFlatAt: 7.6 }), "Ep05-Radio"),
  // x15: Mayday; London's reply is there, in grey, and blows away unheard
  "Ep05-Radio-x15": item("Radio05", "overlay", 9, radio("08:33", "SPEEDBIRD 5390", [line("Mayday. Mayday. Mayday.", 0.5, 1.6), line("LONDON: Mayday acknowledged.", 2.8, 1.2, { tone: "reply", scatterAt: 4.6 })], { note: "", waveFlatAt: 4.6 }), "Ep05-Radio"),
  // k11: he can hear again, and asks for the nearest airfield (words: narrator's, no quote)
  "Ep05-Radio-k11": item("Radio05", "overlay", 7, radio("ABOUT 08:39", "SPEEDBIRD 5390", [line("…requesting radar assistance, please, for the nearest airfield.", 0.5, 3.0)]), "Ep05-Radio"),
  // #78 chip on the route map
  "Ep05-Radio-Gatwick": item("Radio05", "overlay", 4.5, radio("ABOUT 08:39", "SPEEDBIRD 5390", [line("I am familiar with Gatwick.", 0.4, 1.4)], { layout: "chip", scrim: 0 }), "Ep05-Radio"),
  // d02
  "Ep05-Radio-d02": item("Radio05", "overlay", 6, radio("08:44", "SPEEDBIRD 5390", [line("I am not familiar with Southampton.", 0.5, 2.2)]), "Ep05-Radio"),
  // k15-k16: the question, then the line the film opened on
  "Ep05-Radio-k16": item(
    "Radio05",
    "overlay",
    12.5,
    radio("08:45", "SPEEDBIRD 5390", [line("SOUTHAMPTON: …is that the only problem?", 0.4, 1.6, { tone: "reply" }), line("Negative, sir. The captain is half sucked out of the aeroplane, I understand.", 2.6, 5.0), line("I believe he is dead.", 8.3, 1.6)], { waveFlatAt: 10 }),
    "Ep05-Radio",
  ),
  // #86 chip
  "Ep05-Radio-Acceptable": item("Radio05", "overlay", 4.5, radio("08:46:30", "SPEEDBIRD 5390", [line("That is acceptable.", 0.4, 1.0)], { layout: "chip", scrim: 0 }), "Ep05-Radio"),
  // d04, music out
  "Ep05-Radio-d04": item("Radio05", "overlay", 8, radio("ABOUT 08:50", "SPEEDBIRD 5390", [line("Talk me down all the way.", 0.5, 1.7), line("I need all the help I can get.", 2.7, 2.0)]), "Ep05-Radio"),
  // d15
  "Ep05-Radio-d15": item("Radio05", "overlay", 5.5, radio("ABOUT 08:55", "SOUTHAMPTON", [line("Fantastic approach.", 0.5, 1.2)], { layout: "chip", scrim: 0 }), "Ep05-Radio"),
};

// RG_SENTENCE + title
const SENT = { text: "They're 8Ds in that windscreen", attribution: "“words to the effect” · investigators' psychologist", y: 500, ground: "paper", scrim: 0, push: [1, 1.04] };
const SENTENCE: Record<string, Item05> = {
  // #16 (p03): the warning as one blacked-out line; it pulses once on "It was given"
  "Ep05-Sentence-Redacted": item("Sentence", "full", 7, { ...SENT, slideAt: 0.3, pulseAt: 3.4, revealAt: null, revealSeconds: 1.6, attributionAt: 99 }, "Ep05-Radio"),
  // #51 (n15): the bar burns away to the words
  "Ep05-Sentence-Reveal": item("Sentence", "full", 8, { ...SENT, slideAt: -1, pulseAt: null, revealAt: 1.2, revealSeconds: 1.8, attributionAt: 3.4 }, "Ep05-Radio"),
  "Ep05-Title": item("Title05", "full", 9, { kicker: "DECISION ALTITUDE", title: "British Airways 5390", subtitle: "10 JUNE 1990", barAt: 2.2, pulseAt: 5.2, pushAt: 2.2, barText: SENT.text }, "Ep05-Radio"),
};

// ---------------------------------------------------------------------------
// 6. HUD: local clock + altitude (shots.md HUD table). Overlays; place "corner".
// ---------------------------------------------------------------------------
const T0 = hms(8, 33);
const hud = (keys: unknown[], over: Record<string, unknown> = {}) => ({ keys, showSeconds: false, roundTo: 100, frozen: [], inAt: 0.2, outAt: null, place: "corner", ...over });
const key = (at: number, clock: number, alt: number | null, approx = false) => ({ at, clock, alt, approx });

const HUD: Record<string, Item05> = {
  // x01-x06: climbing to 17,300, then frozen and flickering at the bang
  "Ep05-HUD-Climb": item("Hud05", "overlay", 12, hud([key(0, hms(8, 32, 30), 16700), key(5, T0, 17300), key(12, T0, 17300)], { frozen: [{ from: 5, to: 12 }] }), "Ep05-HUD"),
  // x07-x12: frozen
  "Ep05-HUD-Frozen": item("Hud05", "overlay", 10, hud([key(0, T0, 17300), key(10, T0, 17300)], { frozen: [{ from: 0, to: 10 }] }), "Ep05-HUD"),
  // x13-x17: 17,300 -> 11,000 in 148 s (4,600 ft/min at most), level at 08:35:28
  "Ep05-HUD-Dive": item("Hud05", "overlay", 14, hud([key(0, T0, 17300), key(1, T0, 17300), key(10.5, hms(8, 35, 28), 11000), key(14, hms(8, 35, 28), 11000)], { showSeconds: true }), "Ep05-HUD"),
  // u01: snaps back on and counts up to 17,300 at 08:33
  "Ep05-HUD-u01": item("Hud05", "overlay", 5, hud([key(0, T0, 0), key(1.5, T0, 17300), key(5, T0, 17300)], { inAt: 0 }), "Ep05-HUD"),
  // k03-k11: about 11,000 ft (App A: "maintaining one one zero" at about 08:34 and 08:40)
  "Ep05-HUD-FL110": item("Hud05", "overlay", 12, hud([key(0, hms(8, 36), 11000, true), key(12, hms(8, 39), 11000, true)]), "Ep05-HUD"),
  // d02 / k15-k17: about 6,000 ft
  "Ep05-HUD-6000": item("Hud05", "overlay", 10, hud([key(0, hms(8, 44, 30), 6000, true), key(10, hms(8, 45, 30), 6000, true)]), "Ep05-HUD"),
  // k23
  "Ep05-HUD-5500": item("Hud05", "overlay", 7, hud([key(0, hms(8, 46), 5500), key(7, hms(8, 46, 20), 5500)]), "Ep05-HUD"),
  // k14 -> d01: 5,500 -> ~4,500 -> 3,850
  "Ep05-HUD-ToFinal": item("Hud05", "overlay", 14, hud([key(0, hms(8, 46, 30), 5500), key(8, hms(8, 47), 4500), key(14, hms(8, 47), 3850)]), "Ep05-HUD"),
  // d06-d09: 3,850 -> rests at ~3,000 through the kick -> 1,800 levelling
  "Ep05-HUD-Kick": item("Hud05", "overlay", 16, hud([key(0, hms(8, 47), 3850), key(4, hms(8, 47, 30), 3000, true), key(10, hms(8, 47, 40), 3000, true), key(16, hms(8, 48), 1800)]), "Ep05-HUD"),
  // d04 -> d05c -> d11: 1,500 -> 1,250 (4 miles) -> 950 (3 miles)
  "Ep05-HUD-Approach": item("Hud05", "overlay", 18, hud([key(0, hms(8, 50), 1500), key(7, hms(8, 50, 30), 1500, true), key(13, hms(8, 51, 30), 1250), key(18, hms(8, 52, 30), 950)], { roundTo: 50 }), "Ep05-HUD"),
  // d13: down to the runway at about 08:55
  "Ep05-HUD-Land": item("Hud05", "overlay", 9, hud([key(0, hms(8, 52, 30), 950), key(6, hms(8, 55), 0, true), key(9, hms(8, 55), 0, true)], { roundTo: 50, outAt: 8 }), "Ep05-HUD"),
  // #30b
  "Ep05-TempLabel": item("TempLabel", "overlay", 5, { value: "−17 °C", note: "REPORTED AT 18,000 FT", at: 0.4, typeSeconds: 0.7 }, "Ep05-HUD"),
  // #71: the dive as a profile
  "Ep05-Descent": item("Descent", "full", 9, { fromFt: 17300, toFt: 11000, clockFrom: T0, clockTo: hms(8, 35, 28), at: 0.8, seconds: 4.0, speed: { text: "UP TO 340 KNOTS", at: 2.6 }, lamp: { text: "AUTOPILOT ON", at: 5.2 } }, "Ep05-HUD"),
  // #17, #42, #70, #112 stamps
  "Ep05-Stamp-Birmingham": item("Stamp05", "overlay", 5, { text: "BIRMINGHAM · SUNDAY 10 JUNE 1990", at: 0.4 }, "Ep05-HUD"),
  "Ep05-Stamp-Hangar": item("Stamp05", "overlay", 5, { text: "BIRMINGHAM · FRIDAY NIGHT, 8 JUNE 1990", at: 0.4 }, "Ep05-HUD"),
  "Ep05-Stamp-Store": item("Stamp05", "overlay", 5, { text: "SAT 9 JUNE 1990 · ~04:00", at: 0.4 }, "Ep05-HUD"),
};

// ---------------------------------------------------------------------------
// 7. RG_27H: the timeline SAT -> SUN. The job is a band (about 04:00 to 06:00 local);
//    "27 HOURS" (AAIB 3(a)(vii)) is measured from the band to 08:33.
// ---------------------------------------------------------------------------
const JOB = { from: SAT(4), to: SAT(6), text: "WINDSCREEN CHANGED", tone: "amber", at: 0.3, row: 0 };
const CLOCK: Record<string, Item05> = {
  // #41: the clock spins back from SUN 08:35 to SAT 04:00
  "Ep05-27H-1": item("Clock27", "full", 7, { clock: { from: SUN(8, 35), to: SAT(4), at: 0.6, seconds: 2.5, suffix: null }, bands: [{ ...JOB, at: 3.0 }], markers: [{ minute: SUN(8, 33), text: "08:33", at: 0.2, tone: "amber" }], bracket: { from: SAT(5, 30), to: SUN(8, 33), text: "27 HOURS", at: 3.3 }, ground: "navy", scrim: 0 }, "Ep05-Clock"),
  // #47: Saturday side: not needed; the wash team at 07:30; last week's was not used
  "Ep05-27H-2": item(
    "Clock27",
    "full",
    11,
    { clock: null, bands: [JOB, { from: SAT(6), to: SAT(24), text: "SAT · NOT NEEDED", tone: "ice", at: 1.0, row: 1 }], markers: [{ minute: SAT(7, 30), text: "07:30 WASH TEAM", at: 3.4, tone: "ice" }, { minute: SAT(7, 30), text: "last week: not used", at: 6.4, tone: "ghost" }], bracket: null, ground: "navy", scrim: 0 },
    "Ep05-Clock",
  ),
  // #69: on the ground through Saturday night; the clock runs forward to take-off
  "Ep05-27H-3": item(
    "Clock27",
    "full",
    7,
    { clock: { from: SAT(22), to: SUN(8, 20), at: 1.0, seconds: 3.0, suffix: { text: "TAKE-OFF", at: 4.0 } }, bands: [{ ...JOB, at: 0 }, { from: SAT(6), to: SUN(8, 20), text: "ON THE GROUND", tone: "ice", at: 0.5, row: 1 }], markers: [{ minute: SUN(8, 20), text: "08:20", at: 4.0, tone: "amber" }], bracket: null, ground: "navy", scrim: 0 },
    "Ep05-Clock",
  ),
  // #81, #96
  "Ep05-Arc-12": item("Arc05", "overlay", 5, { fromMinute: 8 * 60 + 33, toMinute: 8 * 60 + 45, fromText: "08:33", toText: "08:45", text: "12 MIN", at: 0.4, seconds: 1.0, ground: "none", scrim: 0.55 }, "Ep05-Clock"),
  "Ep05-Arc-22": item("Arc05", "overlay", 5, { fromMinute: 8 * 60 + 33, toMinute: 8 * 60 + 55, fromText: "08:33", toText: "08:55", text: "22 MIN", at: 0.4, seconds: 1.0, ground: "none", scrim: 0.55 }, "Ep05-Clock"),
};

// ---------------------------------------------------------------------------
// 8. RG_FLIGHTDECK: who held where (AAIB 1.1). Anchors are FlightDeck.DECK, copied here
//    so that this file stays pure data.
// ---------------------------------------------------------------------------
const D = { doorway: [960, 742], galley: [960, 880], jumpSeat: [770, 672], waist: [846, 372], besideJump: [880, 650], ankles: [800, 330], aisle: [960, 640] };
const dot = (id: string, text: string, from: number[], over: Record<string, unknown> = {}) => ({ id, text, from, to: null, showAt: 0, moveAt: 0, moveSeconds: 1, hideAt: null, side: "right", ...over });
const deck = (over: Record<string, unknown>) => ({ drawAt: 0, seatLabels: null, door: { state: "fallen", fallAt: null, label: null }, screenOut: true, captain: { at: 0, slipAt: null }, dots: [], links: [], galleyLabel: null, ...over });

const DECKS: Record<string, Item05> = {
  // #22: the two seats, the door, the galley; Ogden behind the door
  "Ep05-FlightDeck-1": item("FlightDeck", "full", 5, deck({ drawAt: 0.2, seatLabels: { left: "CAPTAIN", right: "CO-PILOT", at: 1.0 }, door: { state: "closed", fallAt: null, label: null }, screenOut: false, captain: null, dots: [dot("ogden", "NIGEL OGDEN · steward", D.galley, { showAt: 1.3 })], galleyLabel: { text: "GALLEY", at: 1.0 } }), "Ep05-FlightDeck"),
  // #35: the door falls across the console between the seats
  "Ep05-FlightDeck-2": item("FlightDeck", "full", 5, deck({ door: { state: "closed", fallAt: 0.7, label: { text: "RADIO / NAVIGATION CONSOLE", at: 1.6 } }, captain: { at: 0, slipAt: null } }), "Ep05-FlightDeck"),
  // #73: the purser hooks an arm through the jump-seat belts; Ogden out, No 2 steward in; the captain slides further out
  "Ep05-FlightDeck-3": item(
    "FlightDeck",
    "full",
    9,
    deck({
      dots: [
        dot("ogden", "OGDEN", D.waist, { to: D.doorway, moveAt: 2.6, moveSeconds: 1.6, hideAt: 4.6, side: "right" }),
        dot("purser", "PURSER", D.aisle, { to: D.besideJump, moveAt: 0.6, moveSeconds: 1.4, side: "right" }),
        dot("no2", "No 2 STEWARD", D.doorway, { to: D.waist, showAt: 2.8, moveAt: 3.2, moveSeconds: 1.6, side: "left" }),
      ],
      links: [{ from: D.besideJump, to: D.jumpSeat, at: 2.0, text: "", tone: "ice" }],
      captain: { at: 0, slipAt: 4.9 },
    }),
    "Ep05-FlightDeck",
  ),
  // #75: No 2 steward strapped into the jump seat, holding the ankles
  "Ep05-FlightDeck-4": item(
    "FlightDeck",
    "full",
    8,
    deck({
      dots: [dot("purser", "PURSER", D.besideJump), dot("no2", "No 2 STEWARD", D.waist, { to: D.jumpSeat, moveAt: 0.5, moveSeconds: 1.5, side: "left" })],
      links: [{ from: D.jumpSeat, to: D.ankles, at: 2.2, text: "HOLDS THE ANKLES", tone: "amber" }],
      captain: { at: 0, slipAt: -5 },
    }),
    "Ep05-FlightDeck",
  ),
  // #33 / #74 / #97
  "Ep05-SideCut-1": item("SideCut", "full", 7, { drawAt: 0.2, figureAt: 1.2, slip: null, back: null, tag: { text: "as found by the second steward", at: 2.2 } }, "Ep05-FlightDeck"),
  "Ep05-SideCut-2": item("SideCut", "full", 6, { drawAt: -2, figureAt: -2, slip: { at: 0.8, text: "6 to 8 inches" }, back: null, tag: null }, "Ep05-FlightDeck"),
  "Ep05-SideCut-3": item("SideCut", "full", 6, { drawAt: -2, figureAt: -2, slip: null, back: { at: 0.8, text: "BACK INSIDE" }, tag: null }, "Ep05-FlightDeck"),
  // #30
  "Ep05-Decomp": item("Decomp", "full", 7, { streamAt: 0.5, watch: { at: 0.5, seconds: 1.3, stopAt: 1.3, text: "1.1–1.5 s" }, force: { at: 2.4, text: "≈ 2.4 TONNES" } }, "Ep05-FlightDeck"),
  // #34 (6 and 25 degrees: confirm on the scan of 1.11.2)
  "Ep05-Attitude": item("Attitude", "full", 7, { pitch: { deg: 6, text: "6° DOWN", at: 0.8 }, bank: { deg: 25, text: "25° RIGHT", at: 2.0 }, lamp: { text: "AUTOPILOT OFF", at: 3.2 } }, "Ep05-FlightDeck"),
  // #90
  "Ep05-GearFlap": item("GearFlap", "overlay", 6.5, { lampsAt: 0.5, stagger: 0.25, flap: { at: 2.2, steps: [0, 8, 18, 26, 45] }, label: { text: "THREE GREENS", at: 1.4 } }, "Ep05-FlightDeck"),
};

// ---------------------------------------------------------------------------
// 9. Maps: sector display, route, runways, approach
// ---------------------------------------------------------------------------
const P5 = { birmingham: [-1.748, 52.454], didcot: [-1.241, 51.606], cholsey: [-1.154, 51.574], southampton: [-1.357, 50.95], gatwick: [-0.19, 51.148] };
const SOUTH_OF_DIDCOT = [-1.27, 51.4];
const WIDE = { lon: -1.2, lat: 51.65, scale: 470 };
const MID = { lon: -1.0, lat: 51.35, scale: 640 };
const place = (name: string, at: number[], showAt: number, side = "right", tone = "ice") => ({ name, at, showAt, side, tone });
const leg = (from: number[], to: number[], at: number, seconds: number, over: Record<string, unknown> = {}) => ({ from, to, at, seconds, dashed: false, solidAt: null, tone: "ice", arrow: false, label: null, ...over });
const route = (over: Record<string, unknown>) => ({ camera: { from: WIDE, to: WIDE, at: 0, seconds: 1 }, places: [], legs: [], track: null, pin: null, chips: [], stamps: [], ...over });

// Approach: positions in nautical miles from the runway 02 threshold (east, north).
// The extended centreline runs out on 200 degrees; the track is schematic between the
// ranges the transcript gives (7, 5, 4 and 3 miles).
const onFinal = (nm: number, at: number) => ({ at, e: -nm * Math.sin((20 * Math.PI) / 180), n: -nm * Math.cos((20 * Math.PI) / 180) });

const MAPS: Record<string, Item05> = {
  // #76
  "Ep05-Sector": item("Sector", "full", 14, { clockFrom: hms(8, 34), clockTo: hms(8, 38), callsigns: ["BAW 218", "DAN 231", "BAL 224A", "EIN 522", "RYR 506", "PAA 34"], own: "BAW 5390", calls: [{ text: "5390, HOW DO YOU READ?", at: 1.5 }, { text: "5390, HOW DO YOU READ?", at: 4.5 }, { text: "5390, HOW DO YOU READ?", at: 7.5 }], noReply: "NO REPLY" }, "Ep05-Maps"),
  // #18: Birmingham, a long arrow south off the map: MALAGA
  "Ep05-Route-1": item("Route05", "full", 7, route({ camera: { from: WIDE, to: { ...WIDE, lat: 51.55 }, at: 0, seconds: 7 }, places: [place("BIRMINGHAM", P5.birmingham, 0.3)], legs: [leg(P5.birmingham, [-2.25, 50.5], 0.8, 1.5, { arrow: true, label: { text: "MÁLAGA", at: 2.0 } })], chips: [{ text: "81 PASSENGERS", at: 2.6, x: 1240, y: 420, quote: false }] }), "Ep05-Maps"),
  // #28: climbing south to Didcot
  "Ep05-Route-2": item("Route05", "full", 5.5, route({ places: [place("BIRMINGHAM", P5.birmingham, 0, "right", "dim"), place("DIDCOT", P5.didcot, 1.6)], track: { path: [P5.birmingham, [-1.5, 52.0], P5.didcot], at: 0.4, seconds: 1.6 } }), "Ep05-Maps"),
  // #70: stamps, one per phrase
  "Ep05-Route-u01": item("Route05", "full", 7, route({ camera: { from: { lon: -1.24, lat: 51.6, scale: 900 }, to: MID, at: 0, seconds: 6 }, places: [place("DIDCOT", P5.didcot, 0)], track: { path: [[-1.33, 51.78], P5.didcot], at: 0, seconds: 7 }, stamps: [{ text: "SUNDAY MORNING", at: 0.4 }, { text: "+27 HOURS", at: 2.2 }] }), "Ep05-Maps"),
  // #78: Gatwick or Southampton; the Southampton line goes solid
  "Ep05-Route-3": item(
    "Route05",
    "full",
    9,
    route({
      camera: { from: MID, to: MID, at: 0, seconds: 1 },
      places: [place("DIDCOT", P5.didcot, 0, "right", "dim"), place("GATWICK", P5.gatwick, 1.0), place("SOUTHAMPTON", P5.southampton, 1.6, "left")],
      legs: [leg(SOUTH_OF_DIDCOT, P5.gatwick, 0.8, 1.0, { dashed: true, tone: "dim" }), leg(SOUTH_OF_DIDCOT, P5.southampton, 1.4, 1.0, { dashed: true, solidAt: 5.6, tone: "amber" })],
      track: { path: [P5.didcot, SOUTH_OF_DIDCOT], at: 0, seconds: 0.4 },
    }),
    "Ep05-Maps",
  ),
  // #85: on toward Southampton
  "Ep05-Route-4": item("Route05", "full", 7, route({ camera: { from: MID, to: { lon: -1.15, lat: 51.2, scale: 760 }, at: 0, seconds: 7 }, places: [place("SOUTHAMPTON", P5.southampton, 0, "left")], legs: [leg(SOUTH_OF_DIDCOT, P5.southampton, -2, 1, { tone: "amber" })], track: { path: [SOUTH_OF_DIDCOT, [-1.31, 51.2]], at: 0, seconds: 7 } }), "Ep05-Maps"),
  // #100: the windscreen, found at Cholsey
  "Ep05-Route-5": item("Route05", "full", 7, route({ camera: { from: { lon: -1.2, lat: 51.59, scale: 1500 }, to: { lon: -1.19, lat: 51.585, scale: 1900 }, at: 0, seconds: 7 }, places: [place("DIDCOT", P5.didcot, 0, "left", "dim")], pin: { at: P5.cholsey, text: "CHOLSEY", showAt: 0.8 } }), "Ep05-Maps"),
  // #86: the runway he asked for against the one he got
  "Ep05-Runways": item("Runways", "full", 11.5, { rows: [{ text: "ASKED FOR", metres: 2500, value: "2,500 m", at: 0.5, tone: "ice" }, { text: "SOUTHAMPTON", metres: 1800, value: "1,800 m", at: 2.2, tone: "amber" }], chip: { text: "+1,265 kg OVER LANDING WEIGHT", at: 4.2 }, roll: { at: 6.0, seconds: 2.6, stopAt: 0.9 } }, "Ep05-Maps"),
  // #87: small heading changes on to the approach
  "Ep05-Approach-1": item("Approach", "full", 8, { track: [{ at: 0, e: -6.2, n: -4.6 }, { at: 2.5, e: -5.4, n: -6.2 }, { at: 5, e: -3.9, n: -7.6 }, { at: 8, e: -2.9, n: -8.0 }], rings: [], closing: null, runwayLabel: { text: "SOUTHAMPTON · RUNWAY 02", at: 0.8 } }, "Ep05-Maps"),
  // #92 hold: the first ring closes in toward the runway
  "Ep05-Approach-2": item("Approach", "full", 5, { track: [{ at: 0, e: -2.9, n: -8.0 }, onFinal(7.4, 5)], rings: [], closing: { fromNm: 10, toNm: 7, at: 0.6, seconds: 1.5 }, runwayLabel: null }, "Ep05-Maps"),
  // #93, #93b, #93c: 7, 5, 4 miles, one ring per call
  "Ep05-Approach-7-5-4": item("Approach", "full", 9, { track: [onFinal(7.2, 0), onFinal(7, 0.4), onFinal(5, 2.9), onFinal(4, 5.4), onFinal(3.6, 9)], rings: [{ nm: 7, text: "7 MILES", at: 0.4 }, { nm: 5, text: "5", at: 2.9 }, { nm: 4, text: "4", at: 5.4 }], closing: null, runwayLabel: null }, "Ep05-Maps"),
};

// ---------------------------------------------------------------------------
// 10. Cards
// ---------------------------------------------------------------------------
const lines = (kicker: string, texts: [string, string][], over: Record<string, unknown> = {}) => ({ kicker, lines: texts.map(([text, tone], i) => ({ text, at: 0.5 + i * 1.5, tone })), size: 64, ground: "navy", scrim: 0, numbered: false, push: [1, 1.03], ...over });

const CARDS: Record<string, Item05> = {
  // #66 (l04)
  "Ep05-ShiftRisk": item("ShiftRisk", "full", 9, { heading: "RISK OF AN INCIDENT AT WORK", left: { text: "MORNING SHIFTS", at: 0.6 }, right: { text: "NIGHT SHIFTS", at: 1.6, growSeconds: 1.4 }, ratio: 1.3, diff: { text: "+30 %", at: 3.2 }, research: { text: "Folkard, Lombardi & Tucker, 2005", at: 3.8 } }, "Ep05-Cards"),
  // #103: over the darkened report cover
  "Ep05-Causes": item("Lines05", "overlay", 10, lines("", [["ONE MAN SIGNED OFF HIS OWN WORK", "plain"], ["HIS PRACTICES WERE NOT A ONE-OFF", "plain"], ["MANAGEMENT DID NOT DIRECTLY MONITOR HIS WORK", "plain"]], { ground: "none", scrim: 0.66, size: 58, numbered: true, lines: [{ text: "ONE MAN SIGNED OFF HIS OWN WORK", at: 0.5, tone: "plain" }, { text: "HIS PRACTICES WERE NOT A ONE-OFF", at: 3.0, tone: "plain" }, { text: "MANAGEMENT DID NOT DIRECTLY MONITOR HIS WORK", at: 5.5, tone: "plain" }] }), "Ep05-Cards"),
  // #104b
  "Ep05-Checks": item("Lines05", "full", 8, lines("", [["NO SECOND INSPECTION", "plain"], ["NO PRESSURE TEST", "plain"], ["FIRST TEST: IN THE AIR", "amber"]], { size: 76 }), "Ep05-Cards"),
  // #84b state 2
  "Ep05-Reason": item("Lines05", "full", 7.5, lines("OFFICIAL REPORT", [["WHAT THEY BELIEVED", "plain"], ["WHAT THEY DID", "amber"]], { size: 84, lines: [{ text: "WHAT THEY BELIEVED", at: 1.2, tone: "plain" }, { text: "WHAT THEY DID", at: 3.0, tone: "amber" }] }), "Ep05-Cards"),
  // #104
  "Ep05-Cues": item("Cues", "full", 10, { stamp: "MISSED CUE", cues: [{ text: "STOREMAN'S WORD", at: 0.3, stampAt: 1.0 }, { text: "BOLT MATCH", at: 1.7, stampAt: 2.4 }, { text: "DEEP HEADS", at: 3.1, stampAt: 3.8 }, { text: "NEXT NIGHT", at: 4.5, stampAt: 5.2 }, { text: "NO CATALOGUE", at: 5.9, stampAt: 6.6 }] }, "Ep05-Cards"),
  // #14
  "Ep05-87": item("Eighty7", "full", 5.5, { count: 87, fillAt: 0.5, fillSeconds: 1.6, label: { text: "87 ON BOARD", at: 2.0 } }, "Ep05-Cards"),
  // #102
  "Ep05-Fleet": item("Fleet", "full", 8, { rows: [{ text: "BRITISH AIRWAYS", count: 9, flagged: [1, 4], open: true, at: 0.3 }, { text: "ANOTHER AIRLINE", count: 4, flagged: [0, 2], open: false, at: 0.8 }], checkAt: 1.4, checkSeconds: 2.6, label: { text: "2 BRITISH AIRWAYS · 2 ANOTHER AIRLINE", at: 4.4 } }, "Ep05-Cards"),
  // #68
  "Ep05-TwoNights": item("TwoNights", "full", 6, { left: "NIGHT 1", right: "NIGHT 2", at: 0.3, signAt: 2.0 }, "Ep05-Cards"),
  // #108-109
  "Ep05-EmptyFrame": item("EmptyFrame", "full", 7, { label: { text: "NO KNOWN PHOTOGRAPH", at: 1.4 }, tag: { text: "the familiar image: from a 2005 TV programme", at: 2.6 }, slideAt: null }, "Ep05-Cards"),
  // #49b
  "Ep05-Fiche": item("Fiche", "full", 5, { ghost: { text: "A211-8D", at: 1.0, seconds: 1.4 } }, "Ep05-Cards"),
  // #63
  "Ep05-TechLog": item("TechLog", "full", 9, { defectHead: "", defect: "", actionHead: "ACTION TAKEN", action: "Windscreen replaced.", typeAt: 0.8, typeSeconds: 1.4, signAt: 2.8, callout: { text: "NO DUPLICATE INSPECTION REQUIRED", at: 4.6 } }, "Ep05-Cards"),
  // #44, #48
  "Ep05-Roster-1": item("Roster", "full", 5.5, { present: 5, away: 2, awayAt: 0.4, chips: [{ text: "IN EARLY", at: 1.4 }, { text: "NO MEAL BREAK", at: 2.0 }], box: null, walk: null }, "Ep05-Cards"),
  "Ep05-Roster-2": item("Roster", "full", 5, { present: 5, away: 2, awayAt: -2, chips: [], box: { text: "SHIFT MANAGER" }, walk: { at: 0.8, seconds: 1.5 } }, "Ep05-Cards"),
};

// Quote cards (shared Quote04), over darkened footage. Words verified against S15 on 15 Dec 2026.
const OGDEN = "NIGEL OGDEN · 2005 INTERVIEW · HIS LATER RECOLLECTION";
const quote = (text: string, attribution: string) => ({ text, attribution, style: "long", ground: "none", scrim: 0.7, quoted: true, at: 0.3, attributionAt: 0.9, tag: null, labels: null });
const QUOTES: Record<string, Item05> = {
  // #84 (k20): what one of the others said, as Ogden remembered it fifteen years later
  "Ep05-Quote-k20": item("Quote04", "overlay", 4.5, quote("We're going to have to let him go.", "ONE OF THE CREW · AS NIGEL OGDEN RECALLED, 2005"), "Ep05-Cards"),
  // #84 (k21): his answer
  "Ep05-Quote-k21": item("Quote04", "overlay", 4.5, quote("I'll never do that.", OGDEN), "Ep05-Cards"),
  // #98 (a02): the captain on the stretcher, as Ogden later told it (not in the AAIB report)
  "Ep05-Quote-a02": item("Quote04", "overlay", 4.5, quote("I want to eat.", "as Ogden later told it"), "Ep05-Cards"),
};

// Birmingham airfield plan (traced from AAIB Appendix B) and the 3D final approach (schematic).
const AIRFIELD: Record<string, Item05> = {
  // the plan alone: runways, International Pier (west), hangar (east)
  "Ep05-Airfield-1": item("Airfield", "full", 6, { tilt: 38, drawAt: 0.3, drawSeconds: 1.6, labels: [{ key: "pier", text: "INTERNATIONAL PIER", at: 2.0 }, { key: "hangar", text: "HANGAR", at: 2.6 }], mover: null, note: null }, "Ep05-Maps"),
  // #50 (n13): one old bolt goes from the aircraft in the hangar bay to the manned store beside it
  "Ep05-Airfield-2": item("Airfield", "full", 6.5, { tilt: 38, drawAt: 0.2, drawSeconds: 1.0, labels: [{ key: "hangar", text: "HANGAR", at: 1.0 }, { key: "store", text: "MANNED STORE", at: 2.6, tone: "amber" }], mover: { kind: "bolt", at: 1.6, seconds: 1.0, trail: true }, note: null }, "Ep05-Maps"),
  // #55 (n21): he drives across the airfield to the store under the pier; the route is not in the report
  "Ep05-Airfield-3": item("Airfield", "full", 6.5, { tilt: 38, drawAt: 0, drawSeconds: 0.6, labels: [{ key: "hangar", text: "HANGAR", at: 0.3 }, { key: "pier", text: "UNMANNED STORE", at: 2.6, tone: "amber" }], mover: { kind: "car", at: 0.8, seconds: 2.0, trail: true }, note: { text: "ROUTE APPROX.", at: 1.6 } }, "Ep05-Maps"),
  // new, for the final approach (#88-#94): a low camera flying down to the short runway
  "Ep05-Final3D": item("Final3D", "full", 9, { fromNm: 2.6, toNm: 0.32, moveAt: 0, moveSeconds: 6.5, lengthM: 1723, label: { text: "RUNWAY 02", sub: "1,723 m", at: 1.2 }, tag: { text: "SCHEMATIC", at: 0.6 }, sway: 40 }, "Ep05-Maps"),
};

// The route map in 3D (Map3D.tsx): the flight as a ribbon standing on the map, seen from the west.
// Each one can replace the flat clip named in its comment. Clock times are local.
const cam3 = (lon: number, lat: number, ft: number, az: number, tilt: number, dist: number) => ({ lon, lat, ft, az, tilt, dist });
const post = (clock: number, text: string, at: number, side = "right", tone = "ice", sub: string | null = null) => ({ clock, text, sub, at, side, tone });
const leg3 = (over: Record<string, unknown>) => ({ from: P5.birmingham, to: P5.southampton, fromPlane: false, at: 0, seconds: 1, solidAt: null, fadeAt: null, tone: "ice", arrow: false, label: null, ...over });
const map3 = (over: Record<string, unknown>) => ({ places: [], posts: [], legs: [], readout: false, chips: [], stamps: [], planeSize: 120, tag: "Schematic · height not to scale", ...over });
const MAP3D: Record<string, Item05> = {
  // #18 (for Route-1): Birmingham, the plan: a long line south, off the map
  "Ep05-Map3D-1": item("Map3D", "full", 7, map3({ camera: { from: cam3(-1.5, 51.6, 0, 98, 21, 150), to: cam3(-1.5, 51.45, 0, 102, 20, 146), at: 0, seconds: 7 }, fly: { from: hms(8, 20), to: hms(8, 20), at: 0, seconds: 1 }, planeSize: 0, tag: "Schematic", places: [place("BIRMINGHAM", P5.birmingham, 0.3, "below")], legs: [leg3({ to: [-2.0, 50.52], at: 0.8, seconds: 1.5, solidAt: 0, arrow: true, label: { text: "TO MÁLAGA", at: 2.0 } })], chips: [{ text: "81 PASSENGERS", at: 2.6, x: 780, y: 720, quote: false }] }), "Ep05-Map3D"),
  // #28 (for Route-2): the climb to Didcot
  "Ep05-Map3D-2": item("Map3D", "full", 6, map3({ camera: { from: cam3(-1.5, 52.2, 6000, 84, 15, 70), to: cam3(-1.35, 52.05, 8000, 90, 13, 74), at: 0, seconds: 6 }, fly: { from: hms(8, 20), to: hms(8, 33), at: 0.3, seconds: 2.4 }, places: [place("BIRMINGHAM", P5.birmingham, 0, "below", "dim"), place("DIDCOT", P5.didcot, 2.0, "below")], posts: [post(hms(8, 33), "17,300 FT", 2.8, "above")] }), "Ep05-Map3D"),
  // #70 (for Route-u01): back over Didcot, the camera pulls out
  "Ep05-Map3D-u01": item("Map3D", "full", 7, map3({ camera: { from: cam3(-1.24, 51.62, 16500, 70, 10, 16), to: cam3(-1.3, 51.75, 9000, 92, 14, 60), at: 0, seconds: 6 }, fly: { from: hms(8, 32, 20), to: hms(8, 33), at: 0, seconds: 7 }, planeSize: 150, places: [place("DIDCOT", P5.didcot, 2.0, "below")], stamps: [{ text: "SUNDAY MORNING", at: 0.4 }, { text: "+27 HOURS", at: 2.2 }] }), "Ep05-Map3D"),
  // #71 (for Descent): the drop, 148 seconds, with its own running clock
  "Ep05-Map3D-Drop": item("Map3D", "full", 9, map3({ camera: { from: cam3(-1.25, 51.62, 12500, 80, 12, 30), to: cam3(-1.31, 51.5, 9500, 98, 13, 42), at: 0.4, seconds: 5.5 }, fly: { from: hms(8, 33), to: hms(8, 35, 28), at: 0.8, seconds: 4.0 }, planeSize: 170, places: [place("DIDCOT", P5.didcot, 0, "below", "dim")], posts: [post(hms(8, 33), "17,300 FT", 0.4, "above"), post(hms(8, 35, 28), "11,000 FT", 4.9, "right", "amber")], chips: [{ text: "UP TO 340 KNOTS", at: 2.6, x: 1150, y: 210, quote: false }, { text: "AUTOPILOT ON", at: 5.6, x: 1410, y: 540, quote: false }], readout: true }), "Ep05-Map3D"),
  // #78 (for Route-3): Gatwick or Southampton; the Southampton line goes solid
  "Ep05-Map3D-Choice": item("Map3D", "full", 9, map3({ camera: { from: cam3(-1.0, 51.08, 3500, 108, 25, 60), to: cam3(-0.95, 51.1, 3000, 112, 26, 56), at: 0, seconds: 9 }, fly: { from: hms(8, 38, 40), to: hms(8, 40), at: 0, seconds: 9 }, planeSize: 130, places: [place("DIDCOT", P5.didcot, 0, "below", "dim"), place("GATWICK", P5.gatwick, 1.0, "right"), place("SOUTHAMPTON", P5.southampton, 1.6, "right")], legs: [leg3({ fromPlane: true, to: P5.gatwick, at: 0.8, fadeAt: 5.6 }), leg3({ fromPlane: true, at: 1.4, solidAt: 5.6, tone: "amber" })], chips: [{ text: "I am familiar with Gatwick", at: 2.4, x: 1060, y: 130, quote: true }] }), "Ep05-Map3D"),
  // #85 (for Route-4): on toward Southampton, lower; ends at 08:46, 5,500 ft (HUD-5500 goes over it)
  "Ep05-Map3D-On": item("Map3D", "full", 7, map3({ camera: { from: cam3(-1.42, 51.12, 6500, 66, 14, 34), to: cam3(-1.42, 51.0, 4500, 58, 15, 33), at: 0, seconds: 7 }, fly: { from: hms(8, 42), to: hms(8, 46), at: 0, seconds: 7 }, planeSize: 160, places: [place("SOUTHAMPTON", P5.southampton, 3.2, "below")] }), "Ep05-Map3D"),
  // #100 (for Route-5): the windscreen, found at Cholsey (1.12); how it fell is not recorded, so no fall line
  "Ep05-Map3D-Cholsey": item("Map3D", "full", 7, map3({ camera: { from: cam3(-1.3, 51.6, 9000, 92, 15, 56), to: cam3(-1.2, 51.59, 7500, 88, 17, 34), at: 0, seconds: 5 }, fly: { from: hms(8, 33), to: hms(8, 33), at: 0, seconds: 1 }, planeSize: 0, places: [place("DIDCOT", P5.didcot, 0, "below", "dim"), place("CHOLSEY", P5.cholsey, 1.2, "right", "amber")] }), "Ep05-Map3D"),
  // the whole flight in one move: spare hero shot (trailer, Short, or a recap before the causes)
  "Ep05-Map3D-Whole": item("Map3D", "full", 14, map3({ camera: { from: cam3(-1.5, 52.05, 6000, 78, 14, 60), to: cam3(-1.35, 51.74, 5500, 94, 16, 120), at: 0.5, seconds: 9.5 }, fly: { from: hms(8, 20), to: hms(8, 55), at: 0.5, seconds: 10 }, planeSize: 110, places: [place("BIRMINGHAM", P5.birmingham, 0, "below", "dim"), place("SOUTHAMPTON", P5.southampton, 8.5, "below")], posts: [post(hms(8, 33), "08:33", 4.8, "above", "amber")] }), "Ep05-Map3D"),
};

export const ITEMS05: Record<string, Item05> = { ...BOLTS, ...NINETY, ...PRESSURE, ...RADIO, ...SENTENCE, ...HUD, ...CLOCK, ...DECKS, ...MAPS, ...CARDS, ...QUOTES, ...AIRFIELD, ...MAP3D };
