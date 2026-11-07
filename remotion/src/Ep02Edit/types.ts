// Edit decision list of episode 02 (Manaslu 2022), written by
// episodes/02-manaslu-2022/edit/build_edl.py. All times are programme seconds
// (= narration timeline = mix timeline).

export type KenBurns = {
  // scale, focal shift in % of the frame (positive x moves the image left)
  from: [number, number, number];
  to: [number, number, number];
};

type ShotBase = {
  id: string;
  row: string;
  note: string;
  start: number;
  end: number;
  // Cross-dissolve from the previous shot over this many seconds.
  xfade?: number;
  // Honest caption bottom-left (place / "Illustrative footage"); never a credit.
  label?: string;
  // PRIVATE REVIEW CUT only (edl_review.json): kit ID + owner, or licence + OK, drawn in a corner.
  reviewTag?: string;
  // v5 "the Lens" notebook: "page" = this shot slides in from the right over the previous one (for `xfade` s);
  // exitPage = this shot stays on top for that many seconds past its end and slides away to the left.
  enter?: "page";
  exitPage?: number;
};

// A real image/clip drawn under a placeholder card or a ground-"none" card (7 Nov 2026).
export type Underlay = {
  file: string;
  isVideo?: boolean;
  srcId?: string;
  kb?: KenBurns;
  rate?: number;
  grade?: PhotoShot["grade"];
  haze?: number;
  portrait?: "center" | "right";
};

export type CompShot = ShotBase & {
  kind: "comp";
  composition: string;
  component: string;
  props: Record<string, unknown>;
  offset: number;
  rate: number;
  compSeconds: number;
  push?: number;
  under?: Underlay;
};

export type PhotoShot = ShotBase & {
  kind: "photo";
  src: string;
  credit: string;
  kb: KenBurns;
  grade: "ice" | "night" | "dusk" | "mono" | "warm" | "fall" | "bw";
  // 2.5D parallax: the lower (near) part of the frame moves this much more (in %).
  parallax?: number;
  // Drifting cloud / spindrift layer in front of the image.
  haze?: number;
  // Animated line drawn on the photo (rope to the summit): points in % of frame.
  rope?: { points: [number, number][]; at: number; secs: number };
};

export type RampSeg = { at: number; rate: number };

export type FlowShot = ShotBase & {
  kind: "flow";
  clip: string;
  desc: string;
  file?: string;
  // Seconds into the source clip at the shot's first frame.
  trim: number;
  rate: number;
  // Speed ramp: rate changes at `at` seconds into the shot (meaningful moments only).
  ramp?: RampSeg[];
  // Gentle hand-held float (px) on the AI plate, for a filmed feel.
  float?: number;
  // Until the clip exists: a real image under a small "AI clip to come" tag (bgTag false: no tag).
  bg?: Underlay;
  bgTag?: boolean;
  // v4: zoom past a baked-in border (1.1 = 10 %); a still grade on the clip (the speck plate, the empty face).
  zoom?: number;
  grade?: PhotoShot["grade"];
  take?: string;
  hits?: { name: string; clip: number; t: number }[];
};

export type WefShot = ShotBase & {
  kind: "wef";
  src: string;
  // Seconds into the clip file at the shot's first frame.
  trim: number;
  lowerThird?: string;
  push?: number;
  // Her own words as a 2-5 word punchline on a soft lower scrim (seconds into the shot).
  punch?: string;
  punchAt?: number;
};

export type MediaShot = ShotBase & {
  kind: "media";
  // "real" = free real photo/video being sourced; "creator" = the creator films it.
  source: "real" | "creator";
  key: string;
  desc: string;
  file?: string;
  isVideo?: boolean;
  trim?: number;
  rate?: number;
  kb?: KenBurns;
  grade?: PhotoShot["grade"];
  parallax?: number;
  haze?: number;
  bg?: Underlay;
  // People photos (7 Nov 2026): contained over a blurred, darkened copy of themselves.
  portrait?: "center" | "right";
};

export type BlackShot = ShotBase & { kind: "black"; variant?: "black" | "mono" | "snow" };

export type EndScreenShot = ShotBase & {
  kind: "endscreen";
  props: Record<string, unknown>;
  teaser?: string;
  teaserDesc: string;
  teaserFrom: number;
  teaserSeconds: number;
  teaserBg?: string;
  // v4: the teaser background is a stand-in shown without the "to come" tag.
  teaserStandin?: boolean;
  // v5.5: neutral channel end screen, no next-episode teaser.
  noTeaser?: boolean;
};

export type Shot = CompShot | PhotoShot | FlowShot | WefShot | MediaShot | BlackShot | EndScreenShot;

export type CompOverlay = {
  kind: "comp";
  id: string;
  start: number;
  end: number;
  composition: string;
  component: string;
  props: Record<string, unknown>;
  offset: number;
  note?: string;
};

export type Overlay = CompOverlay;

export type Dip = { at: number; out: number; hold: number; in: number; reason: string };

// Radio signal drop: the programme picture tears and breaks up for `dur` s from `at`.
// strength 1 = the hero drop after her first WEF clip; ~0.35 = the sparing returns.
export type Signal = { at: number; dur: number; strength: number; seed: number; reason: string; black?: number };

export type Leak = { at: number; dur: number; color: "ice" | "warm"; side: "left" | "right"; strength: number; reason: string };

export type Edl = {
  episode: string;
  fps: number;
  narrationEnd: number;
  endScreenSeconds: number;
  programmeEnd: number;
  shots: Shot[];
  overlays: Overlay[];
  dips: Dip[];
  signals: Signal[];
  leaks: Leak[];
  // PRIVATE REVIEW CUT (edl_review.json): burn "REVIEW ONLY · NOT FOR UPLOAD" into every frame.
  review?: boolean;
};
