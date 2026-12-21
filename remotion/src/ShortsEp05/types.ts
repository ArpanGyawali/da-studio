// Timeline of one episode-05 Short (episodes/05-ba-5390/shorts/timelines/<slug>.json, from shorts/build_shorts.py).
export type Grade05 = "none" | "dim" | "dark" | "warm" | "cool";

type PicBase = {
  t0: number;
  dur: number;
  x?: number; // horizontal focus of the vertical crop: 0 = left edge of the 16:9 frame, 1 = right edge
  zoom?: number;
  mode?: "cover" | "fit" | "vert"; // cover: full height (default for clips and stills); fit: a 16:9 band over a blurred copy; vert: a 9:16 source, full frame
  grade?: Grade05;
  push?: [number, number]; // slow scale over the picture's time
  recon?: boolean;
  ai?: boolean;
};
export type Pic05 =
  | (PicBase & { clip: string; in?: number; rate?: number })
  | (PicBase & { still: string })
  | (PicBase & { comp: string; offset?: number; props?: Record<string, unknown> })
  | (PicBase & { black: true });

export type Over05 = { t0: number; dur: number } & (
  | { big: string } // a few heavy words, upper third
  | { count: string; unit?: string } // one huge numeral
  | { tag: string } // a small label above the captions
  | { question: string; options?: string[] }
);

export type Ep05ShortTimeline = {
  id: string;
  slug: string;
  fps: number;
  duration: number;
  context: string;
  pinned: { text: string; endText: string; endAt: number };
  poll?: string[] | null;
  pics: Pic05[];
  overs: Over05[];
  captions: { s: number; e: number; radio?: boolean; words: { w: string; s: number; e: number; q?: boolean }[] }[];
  recon: [number, number][];
  audio: string;
  loop: boolean;
};
