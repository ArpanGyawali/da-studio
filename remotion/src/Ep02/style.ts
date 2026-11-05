import { Easing, interpolate } from "remotion";
import { clamp } from "../brand/theme";

// Episode 02 (Manaslu 2022) look. Same channel system as episode 01 (Playfair + Inter,
// TV-safe margins, CardShell conventions) with its own palette: cold ice-blue base and
// ONE warm accent (orange) that only ever marks the true summit and her decisions.
// Blue/orange is a colour-blind-safe pair; red/green is never used to carry meaning.
// Style frame doc: episodes/02-manaslu-2022/visuals/style.md

export const E2 = {
  // Base (night ice)
  ink: "#08111C",
  deep: "#0C1A2A",
  panel: "#12243A",
  glacier: "#3E6A8E",
  // Data colour: everything that is not her decision
  ice: "#8FC3E8",
  // Text
  white: "#EEF4F8",
  mist: "#A9B8C6",
  slate: "#6E7F92",
  // The one accent: true summit, decisions
  orange: "#FF8A3D",
  orangeSoft: "#FFB27A",
  // 26 September: near-monochrome
  monoBg: "#06080B",
  monoText: "#D5DBE1",
  monoDim: "#7D8894",
  // Lens breaks: field-notebook paper
  paper: "#ECE6DA",
  paperShade: "#DDD5C6",
  paperInk: "#1D2733",
  paperRule: "#C9C0B0",
  paperAccent: "#B9521A",
} as const;

// Type scale (px at 1920x1080). Nothing on screen below 30 px (phone legibility).
export const TYPE = {
  hero: 132,
  title: 96,
  punch: 112,
  display: 72,
  label: 44,
  body: 38,
  small: 30,
  kicker: 28,
} as const;

export const KICKER_STYLE = {
  fontWeight: 600,
  fontSize: TYPE.kicker,
  letterSpacing: 8,
  textTransform: "uppercase" as const,
};

export const ease = Easing.bezier(0.16, 1, 0.3, 1);

// 0 -> 1 between `at` and `at + secs` seconds (clamped, eased).
export const ramp = (frame: number, fps: number, at: number, secs = 0.8) =>
  interpolate(frame, [at * fps, (at + secs) * fps], [0, 1], {
    ...clamp,
    easing: ease,
  });

// Fade in over 0.4 s and out over the last 0.4 s of the composition.
export const edge = (frame: number, fps: number, total: number) =>
  interpolate(frame, [0, 0.4 * fps, total - 0.4 * fps, total - 1], [0, 1, 1, 0], clamp);

export const TEXT_SHADOW = "0 2px 8px rgba(0,0,0,0.75), 0 0 30px rgba(4,8,14,0.6)";
