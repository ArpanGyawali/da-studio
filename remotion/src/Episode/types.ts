// Types of the edit decision list written by episodes/01-everest-1996/edit/build_edl.py.
// All times are in seconds on the programme (= narration/mix) timeline.

export type KenBurns = {
  // scale, and focal shift in % of the frame (positive x moves the image left)
  from: [number, number, number];
  to: [number, number, number];
};

type ShotBase = {
  id: string;
  row: string;
  note: string;
  start: number;
  end: number;
  // Cross-dissolve from the previous shot over this many seconds (montages).
  xfade?: number;
};

export type CompShot = ShotBase & {
  kind: "comp";
  composition: string;
  component: string;
  props: Record<string, unknown>;
  // Seconds into the composition at the shot's first frame, playback rate, and
  // the duration the composition believes it has (drives its own end animations).
  offset: number;
  rate: number;
  compSeconds: number;
  // Optional slow push-in over the shot (end scale), for long holds on a card.
  push?: number;
  blizzard?: number;
};

export type FootageShot = ShotBase & {
  kind: "footage";
  src: string;
  trimBefore: number;
  rate: number;
  kb?: KenBurns;
  label?: string;
  blizzard?: number;
};

export type PhotoShot = ShotBase & {
  kind: "photo";
  src: string;
  // Licence credit (kept in the EDL for sources.md / the description; not drawn).
  credit: string;
  kb: KenBurns;
  grade?: "cold" | "night" | "dusk";
  blizzard?: number;
};

export type FlowShot = ShotBase & {
  kind: "flow";
  flowRow: string;
  desc: string;
  // Fallback found by build_edl.py; the episode also checks public/ at render time.
  file?: string;
  rate: number;
  blizzard?: number;
};

export type BlackShot = ShotBase & { kind: "black" };

export type EndScreenShot = ShotBase & {
  kind: "endscreen";
  props: Record<string, unknown>;
  teaser: string;
  teaserFrom: number;
  teaserSeconds: number;
};

export type Shot =
  | CompShot
  | FootageShot
  | PhotoShot
  | FlowShot
  | BlackShot
  | EndScreenShot;

export type Word = { text: string; at: number };

export type KeyLineOverlay = {
  kind: "keyline";
  id: string;
  start: number;
  end: number;
  text: string;
  words: Word[];
  position: "center" | "lower" | "upper";
  size: number;
  italic?: boolean;
};

export type KineticItem = {
  text: string;
  at: number;
  out: number;
  font: "display" | "data";
  size: number;
  color: "ice" | "amber" | "red" | "slate";
  y: number;
  weight: number;
  spacing: number;
  enter: "punch" | "rise" | "type";
};

export type KineticOverlay = {
  kind: "kinetic";
  id: string;
  start: number;
  end: number;
  items: KineticItem[];
  scrim?: number;
};

export type NameOverlay = {
  kind: "name";
  id: string;
  start: number;
  end: number;
  name: string;
  role: string;
};

export type CompOverlay = {
  kind: "comp";
  id: string;
  start: number;
  end: number;
  composition: string;
  component: string;
  props: Record<string, unknown>;
  offset: number;
};

export type Overlay = KeyLineOverlay | KineticOverlay | NameOverlay | CompOverlay;

export type Dip = {
  // Picture fades to black over `out` s ending at `at`, holds `hold` s, fades up over `in`.
  at: number;
  out: number;
  hold: number;
  in: number;
  reason: string;
};

export type Edl = {
  episode: string;
  fps: number;
  narrationEnd: number;
  endScreenSeconds: number;
  shots: Shot[];
  overlays: Overlay[];
  dips: Dip[];
};
