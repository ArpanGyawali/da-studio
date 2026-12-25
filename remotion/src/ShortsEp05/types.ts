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
  shake?: number; // camera shake in px ("plate", "photo")
  crop?: [number, number, number]; // plate / photo / split half: left, top and width of the visible part, in source pixels
};
export type Pic05 =
  | (PicBase & { clip: string; in?: number; rate?: number })
  | (PicBase & { still: string })
  | (PicBase & { comp: string; offset?: number; props?: Record<string, unknown> })
  | (PicBase & { plate: string; in?: number; rate?: number }) // an enhanced 9:16 opener, flow/cut/PLATE_<name>.mp4
  | (PicBase & { photo: string }) // a real photograph (PHOTOS in Short05.tsx)
  | (PicBase & { split: [Half05, Half05]; at: number }) // two pictures stacked, seam at y = at
  | (PicBase & { black: true });
export type Half05 = { plate?: string; in?: number; photo?: string; crop: [number, number, number] };

export type Over05 = { t0: number; dur: number } & (
  | { big: string } // a few heavy words, upper third
  | { count: string; unit?: string } // one huge numeral
  | { tag: string } // a small label above the captions
  | { question: string; options?: string[] }
  | { title: string[]; y: number } // frame-1 words: huge, there from the first frame
  | { stamp: true; y?: number } // TRUE STORY stamp: only over a real photograph
  | { real: string; y?: number } // "REAL PHOTO" label with its credit
  | { end: string } // source line at the end
  | { endmark: string } // the channel's end mark: full-film tab (its second line) + SUBSCRIBE, over the moving picture
  | { transcript: string; who: string } // official transcript text; *...* = the words being read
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
  hit?: boolean; // "own hit" style: no pinned bar, hard-cut loop
};
