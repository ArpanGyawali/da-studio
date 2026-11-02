// Vertical Shorts / Reels frame (1080x1920, 30 fps) and where things may go.
//
// Platform UI that covers the picture (YouTube Shorts is the tightest; Reels and TikTok
// are close):
//   top ~10 %      search / menu / "Shorts" header      -> no text above y 190
//   bottom ~20 %   title, channel, related video, music -> no text below y 1520
//   right column   like / dislike / comment / share / remix, x > 930 from y ~860 down
//
// Visual system v4 (2 Nov 2026, after the creator's phone review):
//   top band    y 196-650   context pill, "Reconstruction", hook / punch titles, date cards, panels
//   middle      y ~700-1150 kept clear for the picture's subject
//   lower band  y 1150-1520 name cards / tags (bottom at 1285), captions in a dark box (1300-1500)
// Always-on scrims darken the top (0-650) and the bottom (1150-1920) so text never sits on raw image.

export const V = { W: 1080, H: 1920, FPS: 30 } as const;

export const ZONES = {
  top: 190, // first usable y
  bottom: 1520, // last usable y (bottom 20 % is platform UI)
  left: 72,
  rightButtons: 930, // keep text left of this below y = buttonsFrom
  buttonsFrom: 860,
  right: 1008, // right edge above the button column
  wideLeft: 48, // hook titles may use the full top band
  wideRight: 1032,
  // top band
  pillY: 196, // context pill (top edge)
  reconY: 284, // "Reconstruction", just below the pill
  titleTop: 372, // hook / punch titles, data panels (top edge)
  hookTop: 364, // the 0-3 s hook block, just under "Reconstruction" (chip bottom ~345)
  // lower band
  capBottom: 1500, // caption box bottom (grows upward, at most two lines)
  capTop: 1300,
  lowerBottom: 1285, // name cards / tags / attributions sit on this line, above the captions
  endPointerBottom: 1512, // the end card's "full documentary below" pill
  // scrims
  scrimTop: 650,
  scrimBottom: 1150,
  // kept for the safe-zone overlay
  midTop: 700,
  midBottom: 1150,
} as const;

// Widths: lower band (left of the button column), top band, full-width hook.
export const LOWER_W = ZONES.rightButtons - ZONES.left; // 858
export const TOP_W = ZONES.right - ZONES.left; // 936
export const WIDE_W = ZONES.wideRight - ZONES.wideLeft; // 984
// The 0-3.4 s hook title may use more of the top band (24 px margins) to reach the shared size.
export const HOOK_W = 1032;

// Type system: one family (Inter), no italic serif anywhere. Minimum 34 px.
export const TYPE = {
  hookMax: 140,
  hookMin: 104,
  hookSub: 62,
  pillBig: 52,
  pillSmall: 36,
  caption: 86,
  tag: 36,
  name: 54,
  role: 36,
  question: 90,
  questionSub: 56,
  pointer: 44,
  min: 34,
} as const;
