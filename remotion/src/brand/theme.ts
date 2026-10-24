import { loadFont as loadInter } from "@remotion/google-fonts/Inter";
import { loadFont as loadPlayfair } from "@remotion/google-fonts/PlayfairDisplay";
import { Easing } from "remotion";

// "Decision Altitude" channel identity. Every composition imports from here so a
// palette or font change lands everywhere at once.

export const { fontFamily: DATA_FONT } = loadInter("normal", {
  weights: ["300", "400", "600", "800"],
  subsets: ["latin"],
});

export const { fontFamily: DISPLAY_FONT } = loadPlayfair("normal", {
  weights: ["400", "700", "900"],
  subsets: ["latin"],
});

export const { fontFamily: DISPLAY_ITALIC } = loadPlayfair("italic", {
  weights: ["400"],
  subsets: ["latin"],
});

export const COLORS = {
  // Night-sky navy, from deepest to lifted panel.
  night: "#060A12",
  navy: "#0B1424",
  panel: "#111C30",
  // Ice and slate.
  ice: "#EAF1F7",
  iceDim: "#C9D5E1",
  slate: "#8A98AA",
  slateDark: "#3A4658",
  // Brand accent: the turnaround line. Red is "past the line".
  amber: "#F2A33A",
  red: "#E5534B",
  // Neutral data colour for "before the line" / survived.
  cold: "#7FB7E6",
  // Only for the Jan Arnold call: low warm light.
  warm: "#E9C9A1",
};

export const WIDTH = 1920;
export const HEIGHT = 1080;
export const FPS = 30;

// TV-safe area: every word on screen stays inside this box.
export const SAFE = { x: 80, y: 100 };
// Content margin used by most layouts (comfortably inside SAFE).
export const MARGIN = 160;

export const clamp = {
  extrapolateLeft: "clamp",
  extrapolateRight: "clamp",
} as const;
export const easeOut = Easing.bezier(0.16, 1, 0.3, 1);
export const easeInOut = Easing.bezier(0.65, 0, 0.35, 1);

export const formatMoney = (n: number) =>
  `$${Math.round(n)
    .toString()
    .replace(/\B(?=(\d{3})+(?!\d))/g, ",")}`;
