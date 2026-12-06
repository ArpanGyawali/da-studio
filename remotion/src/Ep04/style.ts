import { Easing, interpolate } from "remotion";
import { clamp, COLORS } from "../brand/theme";

// Episode 04 (LANSA 508, Juliane Koepcke) look. Channel palette (brand/theme.ts:
// night navy, ice, slate, amber) plus the forest greens and river blue this story needs.
// Amber is the one accent: her marker, the "1" of "1 came home". Never red/green to
// carry meaning (the canopy green is a place colour, not a signal).
// Source of truth for every graphic: episodes/04-koepcke-lansa-508/GRAPHICS_PROPOSAL.md.

export const E4 = {
  night: COLORS.night,
  navy: COLORS.navy,
  panel: COLORS.panel,
  ice: COLORS.ice,
  iceDim: COLORS.iceDim,
  slate: COLORS.slate,
  slateDark: COLORS.slateDark,
  amber: COLORS.amber,
  // Forest slice (G2) and map
  canopy: "#2E5A3A",
  canopyDark: "#16301F",
  canopyLine: "#6FBF7A", // G1 "CANOPY" line: readable on any footage
  under: "#3C5B44",
  floor: "#4A3A2A",
  floorDark: "#2C2219",
  water: "#7FB7E6", // = COLORS.cold
  waterDeep: "#3F7FB3",
  seat: "#7A828C", // the plain grey seat-row block: never wreck detail
  // Placeholder map (until the M3/M4 topo sheets are converted)
  mapPaper: "#1A2230",
  mapLand: "#202A36",
  mapRiver: "#5E8FB8",
} as const;

// Type scale (px at 1920x1080). Nothing below 30 px (phone legibility).
export const TYPE = {
  hero: 120,
  display: 76,
  label: 44,
  body: 38,
  small: 30,
  kicker: 28,
} as const;

export const ease = Easing.bezier(0.16, 1, 0.3, 1);
export const easeIn = Easing.bezier(0.55, 0, 0.9, 0.45);

// 0 -> 1 between `at` and `at + secs` seconds (clamped, eased).
export const ramp = (frame: number, fps: number, at: number, secs = 0.7) =>
  interpolate(frame, [at * fps, (at + secs) * fps], [0, 1], { ...clamp, easing: ease });

// 1 -> 0 over the last `secs` seconds of the composition.
export const tail = (frame: number, fps: number, total: number, secs = 0.5) =>
  interpolate(frame, [total - secs * fps, total - 1], [1, 0], clamp);

export const TEXT_SHADOW = "0 2px 8px rgba(0,0,0,0.8), 0 0 28px rgba(4,8,14,0.65)";

export const easeInOut = Easing.bezier(0.65, 0, 0.35, 1);

// Eased 0 -> 1 between two times in seconds, with a chosen easing.
export const span = (frame: number, fps: number, from: number, to: number, easing = easeInOut) =>
  interpolate(frame, [from * fps, Math.max(from * fps + 1, to * fps)], [0, 1], { ...clamp, easing });

// Reveal used by every label: fade + small rise + de-blur (a few small elements only).
export const reveal = (o: number, rise = 14, blur = 8): { opacity: number; transform: string; filter?: string } => ({
  opacity: o,
  transform: `translateY(${(1 - o) * rise}px)`,
  filter: o < 0.999 ? `blur(${((1 - o) * blur).toFixed(2)}px)` : undefined,
});

// Preview-only backing for the transparent overlays (bright moving cloud is the worst
// case for legibility). Never on in a shipped render: `previewBacking` defaults to off.
export const PREVIEW_BACKING =
  "radial-gradient(ellipse 70% 60% at 30% 30%, #c9d3dc 0%, rgba(160,176,190,0.6) 45%, rgba(0,0,0,0) 80%), radial-gradient(ellipse 60% 50% at 80% 75%, #3f5a45 0%, rgba(40,60,48,0.5) 60%, rgba(0,0,0,0) 100%), linear-gradient(180deg, #8d9aa8 0%, #5b6b78 55%, #26382c 100%)";
