// Timeline written by episodes/01-everest-1996/shorts/build_shorts.py (one JSON per Short).
// All times are seconds from the start of the Short.

export type VisualLayer = { start: number; end: number } & (
  | {
      kind: "flow";
      clip: string;
      focus: [number, number]; // source pixels (1920x1080)
      panTo?: [number, number];
      zoom?: [number, number];
      rate?: number;
      trimBefore?: number;
    }
  | {
      kind: "photo";
      src: string;
      focus?: [number, number]; // 0-1 fractions of the image
      zoom?: [number, number];
      grade?: "cold" | "night" | "dusk";
    }
  | {
      kind: "footage";
      src: string;
      focus: [number, number]; // source pixels (1920x1080)
      zoom?: [number, number];
      rate?: number;
    }
  | { kind: "night" }
  | { kind: "black" }
);

export type Card = {
  kind: string;
  start: number;
  end: number;
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  [k: string]: any;
};

export type CapWord = { w: string; s: number };
export type CapGroup = { s: number; e: number; words: CapWord[] };

export type AudioSeg =
  | { seg: string; kind: "REUSE"; at: number; src: string; srcIn: number; srcOut: number; text: string }
  | { seg: string; kind: "NEW"; at: number; dur: number; text: string };

export type ShortTimeline = {
  id: string;
  slug: string;
  fps: number;
  duration: number;
  audio: AudioSeg[];
  visuals: VisualLayer[];
  cards: Card[];
  captions: CapGroup[];
  sfx: { at: number; what: string }[];
  loop: boolean;
  pill?: string;
  pillIn?: number;
  silence?: [number, number][];
  title?: string;
};
