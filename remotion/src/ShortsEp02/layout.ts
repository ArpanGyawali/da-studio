// Episode 02 Shorts: vertical frame (1080x1920, 30 fps) and its zones.
//
// Platform UI: YouTube's top bar (search / camera) sits above y ~190; the title, channel row and
// "related video" cover the bottom ~20 % (y > 1520); the like / comment / share column covers
// x > ~918 (the right 15 %) from y ~860 down.
//
//   pinned question bar  y 205-323 (11-17 % from the top), from frame 1 to the end
//   "Reconstruction"     y 338 (left), under the bar
//   top band             y 400-1040  titles, dates, data cards, diagrams
//   captions             middle third: the box's bottom edge at y 1270, growing upward (<= 2 lines)
//   lower chips          y 1296-1500 attributions, hedges, honest captions, name cards
export const V = { W: 1080, H: 1920, FPS: 30 } as const;

export const Z = {
  pinTop: 205,
  pinH: 118,
  reconY: 338,
  top: 400,
  capBottom: 1270,
  chipTop: 1296,
  bottom: 1520,
  left: 64,
  right: 1016,
  buttons: 918, // keep text left of this below y 860
  buttonsFrom: 860,
} as const;

export const CAP_W = Z.buttons - Z.left; // 854
export const TOP_W = Z.right - Z.left; // 952

// Episode 02 palette (Ep02/style.ts): cold ice on night navy, ONE warm orange for the true
// summit and her decisions. Red only for the "X" (never paired with green).
export const C = {
  ink: "#08111C",
  deep: "#0C1A2A",
  panel: "#12243A",
  glacier: "#3E6A8E",
  ice: "#8FC3E8",
  white: "#EEF4F8",
  mist: "#A9B8C6",
  slate: "#6E7F92",
  orange: "#FF8A3D",
  orangeSoft: "#FFB27A",
  red: "#FF4A3D",
  paper: "#ECE6DA",
  paperInk: "#1D2733",
} as const;
