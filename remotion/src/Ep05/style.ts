import { COLORS } from "../brand/theme";

// Episode 05 (British Airways 5390, 10 June 1990) look. Channel navy / ice, one accent:
// amber = the wrong bolt (the thin A211-8C). Red = failure only (the slip, the lost screen).
// "old" = the six re-used old bolts (A211-7D): a muted steel blue, present but never the accent.
// Facts on screen come from episodes/05-ba-5390/research/aaib_report_notes.md (AAIB 1/92).
export { ease, easeIn, easeInOut, ramp, reveal, span, tail, TEXT_SHADOW, TYPE } from "../Ep04/style";

export const E5 = {
  night: COLORS.night,
  navy: COLORS.navy,
  panel: COLORS.panel,
  ice: COLORS.ice,
  iceDim: COLORS.iceDim,
  slate: COLORS.slate,
  slateDark: COLORS.slateDark,
  amber: COLORS.amber,
  red: COLORS.red,
  old: "#6F8FB5",
  line: "#DCE6F0", // drawing line on navy
  lineDim: "#56677D",
  paper: "#E8E1CF",
  paperInk: "#17191C",
  paperDark: "#14161A", // ground of the three-bolt build
  steel: "#B9C2CC",
  steelDark: "#5D6875",
  radar: "#7FD6A2", // sector display only
} as const;

// Bolt facts (AAIB 1/92, 1.12.1 table; diameters are the mid-points of the printed ranges).
export const BOLT = {
  d8D: 0.188, // in, A211-8D shank (0.1865-0.1895), 10 UNF
  d8C: 0.1622, // in, A211-8C shank (0.1605-0.1639), 8 UNC
  len8D: 0.8,
  len7D: 0.7,
  pitch: 1 / 32, // in: both threads are 32 per inch ("the same thread pitch")
  headRatio: 0.84, // 8C head / 8D head diameter, measured on the Appendix E photograph (27 % less area, 1.16.3)
} as const;

// The AAIB Appendix E photograph (Commons "BA 5390 Screw comparison.jpg", OGL v3.0), 883 x 674 px.
// Head centres and radii measured on the file. Left to right as photographed:
// new 10 UNF (the right one, 8D) · new 8 UNC (the one he fitted, 8C) · old 10 UNF (the old one, 7D).
export const M01 = {
  src: "episodes/05/stills/M01_aaib_bolt_heads.jpg",
  w: 883,
  h: 674,
  // the printed captions end at y = 86; the plate (yellow primer) runs to y = 432
  plate: { top: 92, bottom: 430 },
  heads: {
    right: { x: 128, y: 317, head: 50, sink: 54 },
    fitted: { x: 413, y: 317, head: 42, sink: 54 },
    old: { x: 695, y: 318, head: 50, sink: 54 },
  },
} as const;
export type HeadKey = keyof typeof M01.heads;
