// Timeline of one episode-04 Short (episodes/04-koepcke-lansa-508/shorts/timelines/<slug>.json, from build_shorts.py).
export type Frame04 = { mode?: "cover" | "fit"; x?: number; y?: number; zoom?: number };

export type Ep04ShortTimeline = {
  id: string;
  slug: string;
  fps: number;
  duration: number;
  context: string;
  pinned: { text: string; endText: string; endAt: number };
  poll?: string[] | null;
  segments: { t0: number; dur: number; from: number }[];
  frames: Record<string, Frame04>;
  keepOverlays: string[];
  captions: { s: number; e: number; words: { w: string; s: number; e: number; q?: boolean }[] }[];
  recon: [number, number][];
  audio: string;
  loop: boolean;
};
