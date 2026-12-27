// Episode 06 edit plan, pure data. Every time comes from the narration timeline: T(line), W(line, "phrase"), G(line) =
// where the next line starts. The estimated timeline is used until voice/timeline_en_v1.csv exists. Built so far: o01 to c12.
export const FPS = 30;
export type Row = { id: string; start: number; end: number; gap: number };
export type Ctx = { T: (id: string, off?: number) => number; W: (id: string, phrase: string, off?: number) => number; G: (id: string, off?: number) => number };
export type Grade = "none" | "cool" | "slush" | "back" | "dark";
// frame crop: scale and the point (0..1) held at the centre, from -> to over the shot
export type KB = [number, number, number][];
export type Pic =
  | { kind: "ai"; clip: string; in: number; out: number; rate?: number; grade?: Grade; kb?: KB }
  | { kind: "d3"; clip: string; in: number; out: number; rate?: number; grade?: Grade; kb?: KB; ring?: boolean; freeze?: number }
  | { kind: "real"; clip: string; in: number; out: number; credit: string; edges?: [number, number]; instead: Pic } // until the file is in visuals/clips, `instead` plays
  | { kind: "photo"; file: string; kb: KB; caption: string }
  | { kind: "gfx" };
export type Over = { c: string; p?: (x: Ctx, s: { start: number; end: number }) => Record<string, unknown> };
export type ShotPlan = { line: string; at: (x: Ctx) => number; pic: Pic; over?: Over[]; tag?: string; shake?: number };

export const parse = (csv: string) => {
  const [h, ...b] = csv.replace(/\r/g, "").trim().split("\n").map((l) => l.split(","));
  const rows: Record<string, Row> = {};
  for (const r of b) {
    const id = r[h.indexOf("id")].split(".")[0];
    const x = { id, start: +r[h.indexOf("start")], end: +r[h.indexOf("end")], gap: +(r[h.indexOf("gap_after")] || 0) };
    rows[id] = rows[id] ? { ...rows[id], end: x.end, gap: x.gap } : x;
  }
  return rows;
};
export const makeCtx = (rows: Record<string, Row>, text: Record<string, string>): Ctx => ({
  T: (id, off = 0) => rows[id].start + off,
  G: (id, off = 0) => rows[id].end + rows[id].gap + off,
  W: (id, p, off = 0) => {
    const k = text[id].indexOf(p);
    if (k < 0) throw new Error(`"${p}" is not in ${id}`);
    return rows[id].start + ((rows[id].end - rows[id].start) * k) / text[id].length + off;
  },
});

const gaugeHeld: Pic = { kind: "d3", clip: "gauge_rise", in: 3.7, out: 3.75, freeze: 3.7, grade: "back", kb: [[1.0, 0.5, 0.5], [1.12, 0.6, 0.42]] };
const M = (x: Ctx, s: { start: number }, list: [string, string, string][]) => list.map(([time, line, ph]) => ({ time, at: line ? x.W(line, ph) - s.start : -1 }));

export const PLAN: ShotPlan[] = [
  // ---- 1. The rope ----  (old 4:3 film: `edges` = where its picture starts and ends across the frame)
  { line: "o01", at: () => 0, pic: { kind: "ai", clip: "AI_01_ROPE_HITS_ICE", in: 0, out: 4.2, kb: [[1.12, 0.47, 0.55], [1.04, 0.48, 0.53]] }, shake: 1 },
  { line: "o01", at: (x) => x.W("o01", "right beside", -0.1), pic: { kind: "ai", clip: "AI_02_HAND_REACHES", in: 0, out: 2.2 } },
  { line: "o02", at: (x) => x.T("o02", -0.05), pic: { kind: "d3", clip: "river_up", in: 0, out: 3.2, ring: true } },
  { line: "o02", at: (x) => x.W("o02", "and this rope", 0.25), pic: { kind: "ai", clip: "AI_02_HAND_REACHES", in: 2.4, out: 5.25, kb: [[1, 0.5, 0.5], [1.1, 0.5, 0.6]] } },
  { line: "o03", at: (x) => x.T("o03", -0.1), pic: { kind: "d3", clip: "river_reveal", in: 0, out: 4.6, rate: 1.75, ring: true } },
  { line: "o03", at: (x) => x.T("o03", 2.5), pic: { kind: "d3", clip: "river_hero", in: 0.5, out: 4, ring: true, kb: [[1.75, 0.5, 0.83], [1.6, 0.5, 0.8]] } },
  { line: "o04", at: (x) => x.T("o04", -0.1), pic: { kind: "ai", clip: "AI_04_ROPE_SWINGS", in: 2.2, out: 5.2, grade: "cool" } },
  { line: "o04", at: (x) => x.W("o04", "pass it on", -0.05), pic: { kind: "ai", clip: "AI_04_ROPE_SWINGS", in: 5.3, out: 8, grade: "cool" }, over: [{ c: "Title06", p: () => ({ text: "FLIGHT 90", at: 0.35, hold: 1.5 }) }] },
  { line: "o05", at: (x) => x.T("o05", -0.1), pic: { kind: "real", clip: "clip_cbs_heli_front", in: 0.2, out: 3.7, edges: [0.129, 0.858], credit: "Real film, 13 January 1982 · CBS News", instead: { kind: "photo", file: "White_House019_ps.jpg", kb: [[1.04, 0.5, 0.5], [1.16, 0.55, 0.42]], caption: "Washington, January 1982" } }, over: [{ c: "Place06", p: () => ({ place: "Washington", date: "January 1982" }) }] },
  { line: "o05", at: (x) => x.W("o05", "and all six", -0.55), pic: { kind: "d3", clip: "river_hero", in: 0, out: 4, ring: true, kb: [[1.0, 0.5, 0.5], [1.14, 0.52, 0.62]] } },
  { line: "o06", at: (x) => x.T("o06", -0.1), pic: { kind: "ai", clip: "AI_05_HANDS_NUMB", in: 1.2, out: 5 } },
  { line: "o06", at: (x) => x.W("o06", "Within", 0.15), pic: { kind: "ai", clip: "AI_05_HANDS_NUMB", in: 6.4, out: 10, kb: [[1.0, 0.5, 0.5], [1.08, 0.45, 0.55]] }, over: [{ c: "FrostClock" }] },
  { line: "o07", at: (x) => x.T("o07", -0.1), pic: { kind: "real", clip: "clip_wusa_hover", in: 0.1, out: 3.7, edges: [0.138, 0.868], credit: "Real film, January 1982 · WUSA9", instead: { kind: "d3", clip: "river_hero", in: 0, out: 4, ring: true, kb: [[1.9, 0.36, 0.24], [1.5, 0.42, 0.34]] } } },
  { line: "o07", at: (x) => x.W("o07", "It cannot", -0.05), pic: { kind: "d3", clip: "river_top", in: 0.0, out: 3.7, ring: true, kb: [[1.0, 0.5, 0.5], [1.06, 0.45, 0.5]] } },
  { line: "o07", at: (x) => x.W("o07", "and come back", -1.2), pic: { kind: "d3", clip: "river_top", in: 2.6, out: 5, rate: 0.8, ring: true, kb: [[1.7, 0.62, 0.56], [1.95, 0.7, 0.56]] } },
  { line: "o08", at: (x) => x.T("o08", -0.1), pic: { kind: "ai", clip: "AI_07_ROPE_TO_WRECK", in: 2.0, out: 4.95, rate: 0.8 }, tag: "Reconstruction, based on the rescuers’ accounts" },
  { line: "o09", at: (x) => x.T("o09", -0.05), pic: { kind: "ai", clip: "AI_08_HAND_OFF", in: 0.2, out: 3.3 } },
  { line: "o09", at: (x) => x.W("o09", "to a woman", -0.2), pic: { kind: "ai", clip: "AI_08_HAND_OFF", in: 3.2, out: 7.9, kb: [[1.22, 0.42, 0.5], [1.32, 0.3, 0.48]] } },
  { line: "o10", at: (x) => x.T("o10", -0.1), pic: { kind: "real", clip: "clip_wjla_on_the_line", in: 0.1, out: 3.7, credit: "Real film, 13 January 1982 · Chester Panzer / WJLA", instead: { kind: "d3", clip: "rescue_away1", in: 0.4, out: 5, ring: true } } },
  { line: "o10", at: (x) => x.W("o10", "It turns", -0.1), pic: { kind: "real", clip: "clip_wusa_turn", in: 0.2, out: 3.8, edges: [0.138, 0.868], credit: "Real film, January 1982 · WUSA9", instead: { kind: "d3", clip: "river_top", in: 1.9, out: 5, ring: true, kb: [[1.5, 0.3, 0.42], [1.35, 0.55, 0.5]] } } },
  { line: "o11", at: (x) => x.T("o11", -0.1), pic: { kind: "d3", clip: "river_fall", in: 0, out: 4.4, rate: 1.2, ring: true } },
  { line: "o12", at: (x) => x.T("o12", -0.1), pic: { kind: "d3", clip: "rescue_pass2", in: 2.4, out: 8.5, rate: 1.25, ring: true } },
  { line: "o13", at: (x) => x.T("o13", -0.1), pic: { kind: "real", clip: "clip_cbs_heli_bridge", in: 0.1, out: 3.8, edges: [0.129, 0.858], credit: "Real film, 13 January 1982 · CBS News", instead: { kind: "d3", clip: "rescue_search", in: 0.5, out: 5 } } },
  { line: "o13", at: (x) => x.W("o13", "There is", -0.1), pic: { kind: "d3", clip: "rescue_silence", in: 0.3, out: 4 } },
  { line: "o13", at: (x) => x.G("o13", -2.45), pic: { kind: "d3", clip: "river_lastlight", in: 0, out: 2.4 } },
  { line: "o14", at: (x) => x.G("o13", -0.05), pic: { kind: "d3", clip: "cabin_pull", in: 0, out: 3.2 } },
  { line: "o14", at: (x) => x.W("o14", "on a passenger", -0.15), pic: { kind: "d3", clip: "jets_parked", in: 0, out: 3.2 } },
  { line: "o15", at: (x) => x.T("o15", -0.1), pic: { kind: "d3", clip: "cabin_aisle", in: 0, out: 2.6 } },
  { line: "o15", at: (x) => x.T("o15", 2.45), pic: { kind: "d3", clip: "gauge_rise", in: 0, out: 3.8 } },
  { line: "o16", at: (x) => x.T("o16", -0.15), pic: gaugeHeld, over: [{ c: "Transcript06", p: (x, s) => ({ said: [{ who: "FO", time: "16:00:05", text: "That's not right.", at: x.W("o16", '"That') - s.start }], strip: false, source: true, size: 172, from: "15:59:58", to: "16:00:05" }) }] },
  // ---- 2. That's not right ----
  { line: "c01", at: (x) => x.G("o16", -0.1), pic: { kind: "ai", clip: "AI_13_TAKEOFF_ROLL", in: 0, out: 4.2, grade: "slush" }, shake: 0.5 },
  { line: "c01", at: (x) => x.W("c01", "Seventy", 0.75), pic: { kind: "d3", clip: "runway_roll", in: 0, out: 4.2, rate: 1 }, over: [{ c: "Big06", p: () => ({ text: "79", sub: "on board", at: 0.0, size: 210, y: 130 }) }] },
  { line: "c02", at: (x) => x.T("c02", -0.1), pic: { kind: "gfx" }, over: [{ c: "TwoSeats", p: () => ({ foAt: 0.25, caAt: 99 }) }] },
  { line: "c02", at: (x) => x.W("c02", "The captain", -0.1), pic: { kind: "gfx" }, over: [{ c: "TwoSeats", p: () => ({ foAt: 0, caAt: 1.2, close: true, start: 1 }) }] },
  { line: "c03", at: (x) => x.T("c03", -0.1), pic: { kind: "d3", clip: "gauge_rise", in: 1.0, out: 3.8, kb: [[1.0, 0.5, 0.5], [1.2, 0.72, 0.34]] }, over: [{ c: "Big06", p: () => ({ text: "2.04", sub: "The power they need", at: 0.5, side: "center", y: 760, size: 150, color: "#FFE3BC" }) }] },
  { line: "c03", at: (x) => x.W("c03", "all the power", 0.0), pic: { kind: "d3", clip: "runway_slow", in: 0, out: 3.2 } },
  { line: "c04", at: (x) => x.T("c04", -0.1), pic: { kind: "d3", clip: "runway_ghost", in: 0.2, out: 3.6 } },
  { line: "c04", at: (x) => x.W("c04", "Something", -0.4), pic: { kind: "gfx" }, over: [{ c: "SpeedGap" }] },
  { line: "c05", at: (x) => x.T("c05", -0.15), pic: gaugeHeld, over: [{ c: "Transcript06", p: (x, s) => ({ said: [{ who: "FO", time: "16:00:02", text: "That don't seem right, does it?", at: 0.12 }], marks: M(x, s, [["16:00:02", "c05", '"That']]), from: "16:00:00", to: "16:00:04", size: 104 }) }] },
  { line: "c05", at: (x) => x.W("c05", "Ah, that", -0.1), pic: { ...gaugeHeld, kb: [[1.2, 0.62, 0.4], [1.3, 0.66, 0.38]] } as Pic, over: [{ c: "Transcript06", p: (x, s) => ({ said: [{ who: "FO", time: "16:00:02", text: "That don't seem right, does it?", at: 0, old: true }, { who: "FO", time: "16:00:05", text: "Ah, that's not right.", at: 0.1 }], marks: M(x, s, [["16:00:02", "", ""], ["16:00:05", "c05", "Ah, that"]]), from: "16:00:04", to: "16:00:07" }) }] },
  { line: "c06", at: (x) => x.T("c06", -0.1), pic: { ...gaugeHeld, kb: [[1.3, 0.66, 0.38], [1.18, 0.6, 0.42]] } as Pic, over: [{ c: "Transcript06", p: (x, s) => ({ said: [{ who: "FO", time: "16:00:05", text: "Ah, that's not right.", at: 0, old: true }, { who: "CA", time: "16:00:09", text: "Yes it is, there's eighty.", at: x.W("c06", '"Yes') - s.start }], marks: M(x, s, [["16:00:02", "", ""], ["16:00:05", "", ""]]), from: "16:00:07", to: "16:00:10" }) }] },
  { line: "c07", at: (x) => x.T("c07", -0.15), pic: { kind: "d3", clip: "runway_stop80", in: 0.2, out: 4 }, over: [{ c: "Big06", p: (x, s) => ({ text: "80 knots", sub: "Can stop", at: 0.15, y: 130, size: 130, color: "#8FE3B0", s: s.start }) }] },
  { line: "c08", at: (x) => x.T("c08", -0.1), pic: { ...gaugeHeld, kb: [[1.0, 0.5, 0.5], [1.14, 0.6, 0.42]] } as Pic, over: [{ c: "Transcript06", p: (x, s) => ({ said: [{ who: "CA", time: "16:00:09", text: "Yes it is, there's eighty.", at: 0, old: true }, { who: "FO", time: "16:00:10", text: "Naw, I don't think that's right.", at: 0.15 }], marks: M(x, s, [["16:00:02", "", ""], ["16:00:05", "", ""], ["16:00:10", "c08", '"Naw']]), from: "16:00:10", to: "16:00:12", size: 102 }) }] },
  { line: "c09", at: (x) => x.G("c08", -0.1), pic: { kind: "ai", clip: "AI_13_TAKEOFF_ROLL", in: 5.0, out: 9.9, rate: 1.0, grade: "slush", kb: [[1.0, 0.5, 0.5], [1.22, 0.62, 0.62]] }, over: [{ c: "NineTicks", p: (x, s) => ({ to: x.W("c09", '"Ah') - s.start }) }, { c: "Said06", p: (x, s) => ({ text: "Ah, maybe it is.", time: "16:00:19", at: x.W("c09", '"Ah') - s.start }) }], shake: 0.6 },
  { line: "c10", at: (x) => x.T("c10", -0.1), pic: { kind: "d3", clip: "runway_stop120", in: 0.3, out: 7.8, rate: 1.1 }, over: [{ c: "Big06", p: () => ({ text: "120 knots", sub: "Still can", at: 0.15, y: 130, size: 130, color: "#8FE3B0" }) }] },
  { line: "c10", at: (x) => x.W("c10", "believe that even", -0.1), pic: { kind: "d3", clip: "runway_stop120", in: 4.4, out: 7.8, rate: 0.9, kb: [[1.7, 0.5, 0.34], [1.9, 0.52, 0.36]] } },
  { line: "c11", at: (x) => x.T("c11", -0.15), pic: { ...gaugeHeld, grade: "dark" } as Pic, over: [{ c: "Transcript06", p: (x, s) => ({ said: [{ who: "FO", time: "16:00:23", text: "I don't know.", at: 0.15 }], marks: M(x, s, [["16:00:02", "", ""], ["16:00:05", "", ""], ["16:00:10", "", ""], ["16:00:23", "c11", '"I don']]), from: "16:00:22", to: "16:00:25", size: 200, quiet: true }) }] },
  { line: "c12", at: (x) => x.G("c11", -0.1), pic: { kind: "d3", clip: "runway_stopoff", in: 0.6, out: 5, rate: 1 } },
  { line: "c12", at: (x) => x.W("c12", "is over", -0.5), pic: { kind: "d3", clip: "runway_lift", in: 0, out: 4.6, rate: 1 } },
];
export const END_AT = (x: Ctx) => x.G("c12", -0.1);
