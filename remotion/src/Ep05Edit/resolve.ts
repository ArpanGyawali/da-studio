// Episode 05 edit: the plan (plan05.ts) placed on a narration timeline. Pure TypeScript, no React, so the composition
// (Episode05.tsx) and the node script (scripts/render-ep05-edit.mjs) resolve the cut the same way.
//
// Timeline: voice/timeline_en_v1.csv (the real narration, id,start,end,gap_after) when it exists, else
// edit/timeline_estimated.csv (make_timeline_estimate.py, same columns). Nothing in the plan is a typed programme time:
// every shot starts at a line (T), a phrase inside a line (W, by character position) or a line's trailing gap (G).
import cuts from "../../../episodes/05-ba-5390/flow/cut/cuts.json";
import lines from "../../../episodes/05-ba-5390/edit/lines05.json";

export const FPS = 30;
export const END_SCREEN = 20;

export type Row = { id: string; start: number; end: number; gap: number };
export type Timeline = { rows: Record<string, Row>; order: string[]; estimated: boolean; source: string };

export const parseTimeline = (csv: string, estimated: boolean, source: string): Timeline => {
  const rows: Record<string, Row> = {};
  const order: string[] = [];
  const [head, ...body] = csv.replace(/\r/g, "").split("\n").filter((l) => l.trim());
  const cols = head.split(",").map((c) => c.trim());
  const ix = (n: string) => cols.indexOf(n);
  for (const l of body) {
    const c = l.split(",");
    // Split lines (c08.1, c08.2) join back into one id: the first part's start, the last part's end and gap.
    const id = c[ix("id")].trim().split(".")[0];
    const r = { id, start: Number(c[ix("start")]), end: Number(c[ix("end")]), gap: ix("gap_after") >= 0 ? Number(c[ix("gap_after")]) : 0.6 };
    if (rows[id]) rows[id] = { ...rows[id], end: r.end, gap: r.gap };
    else {
      rows[id] = r;
      order.push(id);
    }
  }
  return { rows, order, estimated, source };
};

// ---------------------------------------------------------------------------
// Masters: the trimmed, cropped AI clips (flow/cut, CLIP_REVIEW.md). Never the raw clips.
// ---------------------------------------------------------------------------
type Cut = { out: string; in: number; out_t: number; speed: number };
export const MASTERS: Record<string, { file: string; seconds: number; speed: number }> = Object.fromEntries(
  (cuts.cuts as Cut[]).map((c) => {
    const key = c.out.replace(/^AI_CLIP_/, "").replace(/\.mp4$/, "");
    return [key, { file: `episodes/05/flow/cut/${c.out}`, seconds: Math.round((c.out_t - c.in) * 1000) / 1000, speed: c.speed }];
  }),
);
export const LINES = lines as Record<string, { text: string; words: number }>;

// ---------------------------------------------------------------------------
// Plan types (plan05.ts). `from`/`to` are functions of the context, evaluated on the timeline.
// ---------------------------------------------------------------------------
export type Ctx = {
  T: (id: string, edge?: "s" | "e", off?: number) => number; // line start / end (+ offset)
  W: (id: string, phrase: string, off?: number) => number; // a phrase inside a line, by character position
  G: (id: string, off?: number) => number; // end of the gap after a line (where the next line starts)
};
export type At = (c: Ctx) => number;
export type Grade = "none" | "dim" | "dark" | "deep" | "night" | "warm" | "cool" | "steel"; // deep: a graphic under a radio card
export type KB = { from: [number, number, number]; to: [number, number, number] };

type PlanBase = {
  line: string; // script line id(s) this shot carries, for the plan table
  from: At;
  note: string; // what is on screen, in words (EDIT_PLAN.md)
  outside?: boolean; // the captain outside: RECONSTRUCTION tag on every such shot
  caption?: string; // real photo: year and place
  tagSide?: "left" | "right"; // where the RECONSTRUCTION tag / caption sits (right when an overlay uses the bottom left)
  xfade?: number;
  still?: number; // preview frame, seconds into the shot (default: middle)
};
export type ClipPlan = PlanBase & {
  kind: "clip";
  master: string; // key in MASTERS, e.g. "07_ANKLES_b"
  in?: number; // seconds into the master
  out?: number; // end of the clean range used here (default: the end of the master)
  rate?: number; // preferred playback rate (default: the master's recommended speed)
  minRate?: number; // never slower than this (default 0.6, CLIP_REVIEW.md)
  sync?: { src: number; at: At; before: number }; // play master second `src` at programme time `at`, slowed to `before` until then
  push?: [number, number];
  grade?: Grade;
  soften?: { x: number; y: number; r: number }; // blur + darken a round region (% of frame): faces
  blurAt?: At; // focus slip from this moment
  cover?: Cover; // what follows when the clip's clean range runs out
};
export type CompPlan = PlanBase & {
  kind: "comp";
  comp: string; // Ep05 composition id (items05.ts)
  offset?: number | ((c: Ctx) => number); // seconds into the graphic; a function continues an earlier shot of it
  props?: (c: Ctx, s: { start: number; end: number }) => Record<string, unknown>;
  grade?: Grade; // darken a graphic under a radio card
  push?: [number, number]; // slow push over the whole shot (keeps a finished graphic moving)
};
export type StillPlan = PlanBase & { kind: "still"; src: string; ai: boolean; kb?: KB; grade?: Grade };
export type MediaPlan = PlanBase & { kind: "media"; key: string; desc: string; credit?: string; kb?: KB; grade?: Grade; quiet?: boolean }; // quiet: under a card, a missing photo shows as plain haze
export type CardPlan = PlanBase & {
  kind: "card";
  component: string; // shared component (Card04, Comment04, Quote04, EndScreen)
  props: (c: Ctx, s: { start: number; end: number }) => Record<string, unknown>;
  ground?: "haze" | "black";
};
export type HazePlan = PlanBase & { kind: "haze" | "black" };
export type RewindPlan = PlanBase & { kind: "rewind"; segs: { master?: string; comp?: string; from: number; to: number }[] };
export type ShotPlan = ClipPlan | CompPlan | StillPlan | MediaPlan | CardPlan | HazePlan | RewindPlan;
type DOmit<T, K extends PropertyKey> = T extends unknown ? Omit<T, K> : never;
export type Cover = DOmit<StillPlan | CompPlan | CardPlan | HazePlan, "from" | "line">;

export type OverlayPlan = {
  id: string;
  comp?: string; // Ep05 composition id
  component?: string; // or a shared component by name
  from: At;
  to: At;
  offset?: number;
  props?: (c: Ctx, s: { start: number; end: number }) => Record<string, unknown>;
  note: string;
};
export type ChapterPlan = { at: At; n: number; title: string };

// ---------------------------------------------------------------------------
// Resolved cut.
// ---------------------------------------------------------------------------
type Placed = { start: number; end: number; row: number; line: string; note: string; recon: boolean; caption?: string; tagSide?: "left" | "right"; xfade?: number; still?: number };
export type Shot =
  | (Placed & { kind: "clip"; master: string; file: string; in: number; segs: { at: number; rate: number }[]; push?: [number, number]; grade: Grade; soften?: ClipPlan["soften"]; blurAt?: number; clipEnd: number })
  | (Placed & { kind: "comp"; comp: string; offset: number; props: Record<string, unknown>; grade: Grade; push?: [number, number] })
  | (Placed & { kind: "still"; src: string; kb?: KB; grade: Grade })
  | (Placed & { kind: "media"; key: string; desc: string; credit?: string; file: string; kb?: KB; grade: Grade; quiet?: boolean })
  | (Placed & { kind: "card"; component: string; props: Record<string, unknown>; ground: "haze" | "black" })
  | (Placed & { kind: "haze" | "black" })
  | (Placed & { kind: "rewind"; segs: RewindPlan["segs"] });
export type Overlay = { id: string; start: number; end: number; comp?: string; component?: string; offset: number; props: Record<string, unknown>; note: string };
export type Cut05 = {
  shots: Shot[];
  overlays: Overlay[];
  chapters: { at: number; n: number; title: string }[];
  narrationEnd: number;
  programmeEnd: number;
  estimated: boolean;
  source: string;
  audit: string[];
};

const r2 = (x: number) => Math.round(x * 100) / 100;

export const makeCtx = (tl: Timeline): Ctx => {
  const row = (id: string) => {
    const r = tl.rows[id];
    if (!r) throw new Error(`Line ${id} is not in the timeline (${tl.source})`);
    return r;
  };
  return {
    T: (id, edge = "s", off = 0) => (edge === "s" ? row(id).start : row(id).end) + off,
    G: (id, off = 0) => row(id).end + row(id).gap + off,
    W: (id, phrase, off = 0) => {
      const r = row(id);
      const text = LINES[id]?.text ?? "";
      const k = text.indexOf(phrase);
      if (k < 0) throw new Error(`W(${id}): "${phrase}" is not in the line`);
      return r.start + (r.end - r.start) * (k / Math.max(1, text.length)) + off;
    },
  };
};

const isAi = (p: ShotPlan) => p.kind === "clip" || p.kind === "rewind" || (p.kind === "still" && p.ai);

export const resolveCut = (
  tl: Timeline,
  plan: { shots: ShotPlan[]; overlays: OverlayPlan[]; chapters: ChapterPlan[]; endScreenAfter: string },
  items: Record<string, { component: string; props: Record<string, unknown>; seconds: number }>,
): Cut05 => {
  const c = makeCtx(tl);
  const audit: string[] = [];
  const narrationEnd = c.T(plan.endScreenAfter, "e");
  const programmeEnd = r2(narrationEnd + 0.8 + END_SCREEN);
  const starts = plan.shots.map((p) => r2(p.from(c)));
  for (let i = 1; i < starts.length; i++) {
    if (starts[i] < starts[i - 1] + 0.3) audit.push(`ORDER: shot ${i + 1} (${plan.shots[i].line}) starts ${starts[i]} <= previous ${starts[i - 1]} + 0.3`);
  }
  const shots: Shot[] = [];
  let prevAi = false;
  plan.shots.forEach((p, i) => {
    const start = starts[i];
    const end = i + 1 < starts.length ? starts[i + 1] : programmeEnd;
    const L = r2(end - start);
    const runStart = isAi(p) && !prevAi;
    prevAi = isAi(p);
    const base: Placed = { start, end, row: i + 1, line: p.line, note: p.note, recon: !!p.outside || runStart, caption: p.caption, tagSide: p.tagSide, xfade: p.xfade, still: p.still };
    if (p.kind === "clip") {
      const m = MASTERS[p.master];
      if (!m) throw new Error(`Unknown master ${p.master}`);
      const minRate = p.minRate ?? 0.6;
      let rate = p.rate ?? m.speed;
      let inn = p.in ?? 0;
      let segs = [{ at: 0, rate }];
      if (p.sync) {
        const at = p.sync.at(c) - start;
        inn = p.sync.src - at * p.sync.before;
        if (inn < 0) {
          audit.push(`SYNC: ${p.master} at ${p.line} needs in=${r2(inn)} (<0): clamped; the moment lands ${r2(-inn / p.sync.before)} s late`);
          inn = 0;
        }
        segs = [{ at: 0, rate: p.sync.before }, { at: r2(at), rate }];
      }
      // Seconds of master needed for L seconds of screen, segment by segment.
      const need = (sg: { at: number; rate: number }[]) => sg.reduce((s, g, k) => s + ((k + 1 < sg.length ? sg[k + 1].at : L) - g.at) * g.rate, 0);
      const avail = (p.out ?? m.seconds) - inn;
      let clipEnd = end;
      if (need(segs) > avail + 1e-3) {
        if (!p.sync) {
          const fit = avail / L;
          if (fit >= minRate) {
            rate = r2(Math.floor(fit * 100) / 100);
            segs = [{ at: 0, rate }];
            if (rate < (p.rate ?? m.speed) - 0.01) audit.push(`SLOWED: ${p.master} at ${p.line} to ${rate}x to fill ${L} s`);
          }
        }
        if (need(segs) > avail + 1e-3) {
          // The clean range runs out: end the clip there and hand over to the cover.
          const rateNow = segs[segs.length - 1].rate;
          const lastAt = segs[segs.length - 1].at;
          const usedBefore = need(segs.slice(0, -1).concat([{ at: lastAt, rate: 0 }]));
          clipEnd = r2(start + lastAt + Math.max(0, avail - usedBefore) / rateNow);
          if (p.cover) {
            shots.push({ ...base, end: clipEnd, kind: "clip", master: p.master, file: m.file, in: inn, segs, push: p.push, grade: p.grade ?? "none", soften: p.soften, blurAt: p.blurAt ? p.blurAt(c) - start : undefined, clipEnd: clipEnd - start });
            const cover = { ...p.cover, from: () => clipEnd, line: p.line } as ShotPlan;
            shots.push(place(cover, clipEnd, end, shots.length + 1, false));
            audit.push(`COVER: ${p.master} at ${p.line} runs out after ${r2(clipEnd - start)} of ${L} s; ${cover.kind} ${"comp" in cover ? cover.comp : ""} covers ${r2(end - clipEnd)} s`);
            prevAi = isAi(cover);
            return;
          }
          audit.push(`TOO LONG: ${p.master} at ${p.line}: ${L} s on screen, clean range ${r2(avail)} s at >= ${minRate}x. The view fades out early (no freeze)`);
        }
      }
      shots.push({ ...base, kind: "clip", master: p.master, file: m.file, in: r2(inn), segs, push: p.push, grade: p.grade ?? "none", soften: p.soften, blurAt: p.blurAt ? r2(p.blurAt(c) - start) : undefined, clipEnd: r2(clipEnd - start) });
      return;
    }
    shots.push(place(p, start, end, i + 1, base.recon));
  });

  function place(p: ShotPlan, start: number, end: number, row: number, recon: boolean): Shot {
    const base: Placed = { start, end, row, line: p.line, note: p.note, recon: recon || !!p.outside, caption: p.caption, tagSide: p.tagSide, xfade: p.xfade, still: p.still };
    const span = { start, end };
    switch (p.kind) {
      case "comp": {
        const it = items[p.comp];
        if (!it) throw new Error(`Unknown composition ${p.comp} (${p.line})`);
        const patch = p.props ? p.props(c, span) : {};
        const off = typeof p.offset === "function" ? r2(p.offset(c)) : (p.offset ?? 0);
        return { ...base, kind: "comp", comp: p.comp, offset: off, props: { ...it.props, ...patch, durationSeconds: r2(end - start + off) }, grade: p.grade ?? "none", push: p.push };
      }
      case "still":
        return { ...base, kind: "still", src: p.src, kb: p.kb, grade: p.grade ?? "none" };
      case "media":
        return { ...base, kind: "media", key: p.key, desc: p.desc, credit: p.credit, file: `episodes/05/photos/${p.key}.jpg`, kb: p.kb, grade: p.grade ?? "none", quiet: p.quiet };
      case "card":
        return { ...base, kind: "card", component: p.component, props: { ...p.props(c, span), durationSeconds: r2(end - start) }, ground: p.ground ?? "haze" };
      case "rewind":
        return { ...base, kind: "rewind", segs: p.segs };
      case "haze":
      case "black":
        return { ...base, kind: p.kind };
      default:
        throw new Error(`Clip shots are placed by resolveCut (${p.line})`);
    }
  }

  const overlays: Overlay[] = plan.overlays.map((o) => {
    const start = r2(o.from(c));
    const end = r2(o.to(c));
    if (end <= start) audit.push(`OVERLAY ${o.id}: ends before it starts`);
    const it = o.comp ? items[o.comp] : null;
    if (o.comp && !it) throw new Error(`Unknown overlay composition ${o.comp}`);
    const patch = o.props ? o.props(c, { start, end }) : {};
    return { id: o.id, start, end, comp: o.comp, component: o.component, offset: o.offset ?? 0, props: { ...(it ? it.props : {}), ...patch, durationSeconds: r2(end - start + (o.offset ?? 0)) }, note: o.note };
  });
  const chapters = plan.chapters.map((h) => ({ at: r2(Math.max(0, h.at(c))), n: h.n, title: h.title }));

  shots.forEach((s, k) => (s.row = k + 1));
  // Audit: lengths, master reuse (repeats must be the planned callbacks).
  const uses = new Map<string, string[]>();
  for (const s of shots) if (s.kind === "clip") uses.set(s.master, [...(uses.get(s.master) ?? []), s.line]);
  for (const [m, ls] of uses) if (ls.length > 1) audit.push(`REUSE: ${m} at ${ls.join(", ")}`);
  for (const s of shots) {
    const L = s.end - s.start;
    if (L < 1.2) audit.push(`SHORT: shot ${s.row} (${s.line}) is ${r2(L)} s`);
    if (s.kind === "comp" && L > (items[s.comp].seconds + 6)) audit.push(`LONG HOLD: ${s.comp} at ${s.line} holds ${r2(L)} s (built for ${items[s.comp].seconds} s)`);
  }
  return { shots, overlays, chapters, narrationEnd: r2(narrationEnd), programmeEnd, estimated: tl.estimated, source: tl.source, audit };
};
