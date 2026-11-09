// Timeline written by episodes/02-manaslu-2022/shorts/build_shorts.py (one JSON per Short).
// All times are seconds from the start of the Short (card-internal times from the card's start).

type Common = { start?: number; end?: number };

export type Layer = Common &
  (
    | { kind: "flow"; clip: string; focus: [number, number]; zoom?: [number, number]; rate?: number; trimBefore?: number; dim?: number; lift?: number }
    | {
        kind: "media";
        src: string;
        focus?: [number, number];
        zoom?: [number, number];
        rate?: number;
        trimBefore?: number;
        native?: [number, number];
        fit?: "cover" | "contain";
        y?: number;
        grade?: string;
      }
    | {
        kind: "photo";
        src: string;
        focus?: [number, number];
        zoom?: [number, number];
        grade?: string;
        size?: [number, number];
        rope?: { pts: [number, number][]; drawAt: number; drawDur: number };
        blur?: [number, number, number, number][];
      }
    | { kind: "stack"; a: Layer; b: Layer; aLabel: string; aSub: string; bLabel: string; bSub: string; bAt?: number }
    | { kind: "ink" }
    | { kind: "black" }
  );

export type Card = {
  kind: string;
  start: number;
  end: number;
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  [k: string]: any;
};

export type CapGroup = { s: number; e: number; new?: boolean; words: { w: string; s: number }[] };

export type Ep02ShortTimeline = {
  id: string;
  slug: string;
  fps: number;
  duration: number;
  visuals: (Layer & { start: number; end: number })[];
  cards: Card[];
  captions: CapGroup[];
  loop: boolean;
  title?: string;
  silence?: [number, number][];
  ff: { at: number; dur: number; glimpse: number; hold: number } | null;
  pinned: { text: string; endText: string; endAt: number };
  cover?: { visual: number; title: string; accent?: string; pill?: string };
  context?: string;
};
