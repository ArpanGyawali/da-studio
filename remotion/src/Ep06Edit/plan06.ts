// Episode 06 edit plan, pure data. Every time comes from the narration timeline: T(line), W(line, "phrase"), G(line) =
// where the next line starts. The estimated timeline is used until voice/timeline_en_v1.csv exists.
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
  | { kind: "photo"; file: string; kb: KB; caption: string; pos?: string }
  | { kind: "gfx" };
export type Over = { c: string; p?: (x: Ctx, s: { start: number; end: number }) => Record<string, unknown> };
export type ShotPlan = { line: string; at: (x: Ctx) => number; pic: Pic; over?: Over[]; tag?: string; shake?: number; quick?: boolean };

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
// voice/words_en_v1.csv: when each word is really spoken (word_times.py)
export type Words = Record<string, [number, number][]>; // line -> [character, seconds]
export const parseWords = (csv: string) => {
  const w: Words = {};
  for (const l of csv.replace(/\r/g, "").trim().split("\n").slice(1)) {
    const [id, c, t] = l.split(",");
    (w[id] ??= []).push([+c, +t]);
  }
  return w;
};
export const makeCtx = (rows: Record<string, Row>, text: Record<string, string>, words: Words = {}): Ctx => ({
  T: (id, off = 0) => rows[id].start + off,
  G: (id, off = 0) => rows[id].end + rows[id].gap + off,
  W: (id, p, off = 0) => {
    const k = text[id].indexOf(p);
    if (k < 0) throw new Error(`"${p}" is not in ${id}`);
    const m = words[id]?.filter(([c]) => c <= k + 1).pop();
    if (m) return m[1] + off;
    return rows[id].start + ((rows[id].end - rows[id].start) * k) / text[id].length + off;
  },
});

const gaugeHeld: Pic = { kind: "d3", clip: "gauge_rise", in: 3.7, out: 3.75, freeze: 3.7, grade: "back", kb: [[1.0, 0.5, 0.5], [1.12, 0.6, 0.42]] };
const M = (x: Ctx, s: { start: number }, list: [string, string, string][]) => list.map(([time, line, ph]) => ({ time, at: line ? x.W(line, ph) - s.start : -1 }));

const CBS = "Real film, 13 January 1982 · CBS News", WJLA = "Real film, 13 January 1982 · Chester Panzer / WJLA", USHER = "Don Usher, 2017 · National Law Enforcement Museum";
const USACE = "January 1982 · U.S. Army Corps of Engineers", HALAMA = "Washington, January 1982 · Rainer Halama, CC BY-SA 3.0", GIVEN = "Reconstruction, based on the rescuers’ accounts";
type Opt = { rate?: number; grade?: Grade; kb?: KB; ring?: boolean; freeze?: number };
const D = (clip: string, a: number, b: number, o: Opt = {}): Pic => ({ kind: "d3", clip, in: a, out: b, ...o });
const A = (clip: string, a: number, b: number, o: { rate?: number; grade?: Grade; kb?: KB } = {}): Pic => ({ kind: "ai", clip, in: a, out: b, ...o });
const P = (file: string, caption: string, kb: KB, pos?: string): Pic => ({ kind: "photo", file: `${file}.jpg`, caption, kb, pos });
const F = (clip: string, a: number, b: number, credit: string, instead: Pic, edges?: [number, number]): Pic => ({ kind: "real", clip, in: a, out: b, credit, instead, edges });
const cbs: [number, number] = [0.129, 0.858], sotu: [number, number] = [0.125, 0.875];
const held = (clip: string, at: number, grade: Grade = "dark", ring = false): Pic => D(clip, at, at + 0.05, { freeze: at, grade, ring });
const ov = (c: string, p?: Over["p"]): Over => ({ c, p });
const RIVER = P("usace_7241", `The river, ${USACE}`, [[1.12, 0.5, 0.6], [1.24, 0.45, 0.66]]);

const MEMORIAL = 5; // seconds the memorial card is up after the question
export const PLAN: ShotPlan[] = [
  // ---- 1. The rope ----  (old 4:3 film: `edges` = where its picture starts and ends across the frame)
  { line: "o01", at: () => 0, pic: { kind: "ai", clip: "AI_01_ROPE_HITS_ICE", in: 0, out: 4.2, kb: [[1.12, 0.47, 0.55], [1.04, 0.48, 0.53]] }, shake: 1 },
  { line: "o01", at: (x) => x.W("o01", "right beside", -0.1), pic: { kind: "ai", clip: "AI_02_HAND_REACHES", in: 0, out: 2.2 } },
  { line: "o02", at: (x) => x.T("o02", -0.05), pic: { kind: "d3", clip: "river_up", in: 0, out: 3.2, ring: true } },
  { line: "o02", at: (x) => x.W("o02", "and this rope", 0.25), pic: { kind: "ai", clip: "AI_02_HAND_REACHES", in: 2.4, out: 5.25, kb: [[1, 0.5, 0.5], [1.1, 0.5, 0.6]] } },
  { line: "o03", at: (x) => x.T("o03", -0.1), pic: { kind: "d3", clip: "river_reveal", in: 0, out: 4.6, rate: 1.75, ring: true } },
  { line: "o04", at: (x) => x.T("o04", -0.1), pic: { kind: "ai", clip: "AI_04_ROPE_SWINGS", in: 2.2, out: 5.2, grade: "cool" } },
  { line: "o04", at: (x) => x.W("o04", "pass it on", -0.05), pic: { kind: "ai", clip: "AI_04_ROPE_SWINGS", in: 5.3, out: 8, grade: "cool" } },
  { line: "o05", at: (x) => x.T("o05", -0.1), pic: { kind: "real", clip: "clip_cbs_heli_front", in: 0.2, out: 3.7, edges: [0.129, 0.858], credit: "Real film, 13 January 1982 · CBS News", instead: { kind: "photo", file: "White_House019_ps.jpg", kb: [[1.04, 0.5, 0.5], [1.16, 0.55, 0.42]], caption: "Washington, January 1982" } }, over: [{ c: "Place06", p: () => ({ place: "Washington", date: "January 1982" }) }] },
  { line: "o05", at: (x) => x.W("o05", "and all six", -0.55), pic: { kind: "d3", clip: "river_hero", in: 0, out: 4, ring: true, kb: [[1.0, 0.5, 0.5], [1.14, 0.52, 0.62]] } },
  { line: "o05", at: (x) => x.W("o05", "people", -0.05), pic: { kind: "d3", clip: "river_hero", in: 0.5, out: 4, ring: true, kb: [[1.75, 0.5, 0.83], [1.6, 0.5, 0.8]] } },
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
  { line: "o13", at: (x) => x.W("o13", "There is", -0.1), pic: { kind: "d3", clip: "river_lastlight", in: 0, out: 2.4, rate: 0.85 } },
  { line: "o14", at: (x) => x.G("o13", -0.05), pic: { kind: "d3", clip: "cabin_pull", in: 0, out: 3.2 } },
  { line: "o14", at: (x) => x.W("o14", "on a passenger", -0.15), pic: { kind: "d3", clip: "jets_parked", in: 0, out: 3.2 } },
  { line: "o15", at: (x) => x.T("o15", -0.1), pic: { kind: "d3", clip: "cabin_aisle", in: 0, out: 2.6 } },
  { line: "o15", at: (x) => x.T("o15", 2.45), pic: { kind: "d3", clip: "gauge_rise", in: 0, out: 3.8 } },
  { line: "o16", at: (x) => x.T("o16", -0.15), pic: gaugeHeld, over: [{ c: "Transcript06", p: (x, s) => ({ said: [{ who: "FO", time: "16:00:05", text: "That's not right.", at: x.W("o16", '"That') - s.start }], strip: false, source: true, size: 172, from: "15:59:58", to: "16:00:05" }) }] },
  // Title card, 4 s, over moving picture: the cold open ends here
  { line: "o16", at: (x) => x.G("o16", -4.1), pic: F("stock_ice_aerial", 8, 12, "", RIVER), tag: "", over: [ov("TitleCard06", () => ({ title: "Flight 90", date: "13 January 1982", alsoIn: "हिंदी" }))] },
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
  { line: "c12", at: (x) => x.W("c12", "is over", -0.5), pic: { kind: "d3", clip: "runway_lift", in: 0, out: 4.6, rate: 0.9 } },
  { line: "c13", at: (x) => x.T("c13", -0.1), pic: { kind: "gfx" }, over: [ov("FourTimes", (x, s) => ({ at: [0, 0.6, 1.2, 1.8].map((d) => x.W("c13", "four") - s.start + d), askAt: x.W("c13", "So why") - s.start }))] },
  { line: "c14", at: (x) => x.T("c14", -0.1), pic: { kind: "gfx" }, over: [ov("Cockpits")], tag: "Study: Fischer and Orasanu, 2000" },
  { line: "c15", at: (x) => x.T("c15", -0.1), pic: { kind: "gfx" }, over: [ov("OrderHint", (x, s) => ({ orderAt: x.W("c15", "gave orders") - s.start, hintAt: x.W("c15", "gave hints") - s.start }))] },
  { line: "c16", at: (x) => x.T("c16", -0.1), pic: { ...gaugeHeld, kb: [[1.0, 0.5, 0.5], [1.16, 0.6, 0.42]] } as Pic, over: [ov("Transcript06", () => ({ said: [{ who: "FO", time: "16:00:05", text: "That's not right.", at: 0.2 }], strip: false, size: 172, from: "15:59:58", to: "16:00:05" }))] },
  { line: "c16", at: (x) => x.W("c16", "But only", -0.1), pic: { kind: "gfx" }, over: [ov("OnlyCaptain", (x, s) => ({ at: x.W("c16", "the captain") - s.start }))] },
  // ---- 3. Forty-nine minutes ----
  { line: "t01", at: (x) => x.T("t01", -0.1), pic: { ...gaugeHeld, grade: "none" } as Pic },
  { line: "t01", at: (x) => x.W("t01", "and the jet", -0.1), pic: D("runway_ghost", 0.6, 3.6) },
  { line: "t01", at: (x) => x.W("t01", "That answer", -0.1), pic: { kind: "gfx" }, over: [ov("ClockBack")] },
  { line: "t02", at: (x) => x.T("t02", -0.1), pic: { kind: "gfx" }, over: [ov("Board", (x, s) => ({ lateAt: x.W("t02", "late") - s.start, closedAt: x.W("t02", "Snow") - s.start }))] },
  { line: "t03", at: (x) => x.T("t03", -0.1), pic: F("stock_deicing", 0, 6, "Illustration", D("wing_flakes", 0, 5)) },
  { line: "t03", at: (x) => x.W("t03", "But then", -0.1), pic: D("wing_flakes", 0, 5) },
  { line: "t04", at: (x) => x.T("t04", -0.1), pic: D("wing_tide", 0, 7.8, { rate: 1.1 }), over: [ov("Big06", (x, s) => ({ text: "49 minutes", at: x.W("t04", "forty-nine") - s.start, y: 120, size: 150 }))] },
  { line: "t05", at: (x) => x.T("t05", -0.1), pic: P("jefferson015", HALAMA, [[1.03, 0.5, 0.5], [1.12, 0.52, 0.55]]) },
  { line: "t05", at: (x) => x.W("t05", "He had been", -0.1), pic: { kind: "gfx" }, over: [ov("EightTwo", (x, s) => ({ eightAt: x.W("t05", "only eight") - s.start, twoAt: x.W("t05", "had two") - s.start, noteAt: x.W("t05", "with this") - s.start }))] },
  { line: "t06", at: (x) => x.T("t06", -0.1), pic: D("wing_window", 0, 7.2) },
  { line: "t06", at: (x) => x.W("t06", '"This', -0.15), pic: { kind: "gfx" }, over: [ov("SnowInch", (x, s) => ({ at: 0.15, text: "This one's got about a quarter to half an inch on it all the way", time: "15:47:46", allAt: x.W("t06", "all the way") - s.start }))] },
  { line: "t07", at: (x) => x.T("t07", -0.1), pic: D("wing_exhaust", 0.5, 7.8), over: [ov("Big06", () => ({ text: "May melt, then freeze", at: 3.6, y: 120, size: 110 }))] },
  { line: "t08", at: (x) => x.T("t08", -0.1), pic: D("jets_tooclose", 0.2, 5) },
  { line: "t09", at: (x) => x.T("t09", -0.1), pic: { kind: "gfx" }, over: [ov("TwoSeats", () => ({ foAt: 0.9, caAt: 0.3 }))] },
  { line: "t09", at: (x) => x.W("t09", "the first officer", -0.1), pic: { kind: "gfx" }, over: [ov("Checklist", (x, s) => ({ iceAt: x.W("t09", '"Anti') - s.start }))] },
  { line: "t10", at: (x) => x.W("t10", "Investigators", -0.1), pic: { kind: "gfx" }, over: [ov("FbiPage", () => ({ findAt: 2.4 }))], tag: "The FBI’s letter to the investigators, 7 April 1982" },
  { line: "t11", at: (x) => x.T("t11", -0.1), pic: D("detail_switch", 0.4, 4) },
  // ---- 4. Twenty-four seconds ----
  { line: "f01", at: (x) => x.T("f01", -0.1), pic: D("runway_lift", 1.6, 5.2) },
  { line: "f01", at: (x) => x.W("f01", "the control", -0.7), pic: { kind: "gfx" }, over: [ov("ControlShake", () => ({ at: 0.5 }))] },
  { line: "f01", at: (x) => x.W("f01", "It is a warning", -0.1), pic: D("jets_stall", 0.6, 6.4) },
  { line: "f02", at: (x) => x.T("f02", -0.1), pic: held("jets_stall", 5.4), over: [ov("Calls06", (x, s) => ({ at: [0.1, x.W("f02", "forward") - s.start, x.W("f02", "Come on") - s.start, x.W("f02", "Just") - s.start - 0.5, x.W("f02", "Just") - s.start] }))] },
  { line: "f03", at: (x) => x.T("f03", -0.1), pic: D("rescue_descent", 0.8, 8.4), shake: 0.6 },
  { line: "f04", at: (x) => x.T("f04", -0.1), pic: { kind: "gfx" }, over: [ov("LastWords", () => ({ who: "First officer", time: "16:01:00", text: "Larry, we're going down, Larry." }))] },
  { line: "f05", at: (x) => x.T("f05", -0.1), pic: { kind: "gfx" }, over: [ov("LastWords", () => ({ who: "Captain", time: "16:01:01", text: "I know it.", whiteAt: 1.5 }))] },
  { line: "f06", at: (x) => x.T("f06", -0.1), pic: D("cabin_goout", 0, 7.2), over: [ov("WhiteOut", () => ({ hold: 0.05, fade: 1.4 })), ov("Name06", () => ({ name: "Air Florida Flight 90", role: "13 January 1982", at: 1.3 }))] },
  { line: "f07", at: (x) => x.T("f07", -0.1), pic: D("jets_bridge_gap", 0, 5.4), over: [ov("Pair06", (x, s) => ({ a: ["7", "vehicles"], b: ["4", "people died"], aAt: 0.5, bAt: x.W("f07", "Four") - s.start }))] },
  { line: "f07", at: (x) => x.W("f07", "Then it", -0.1), pic: RIVER },
  // ---- 5. Six people ----
  { line: "s01", at: (x) => x.T("s01", -0.1), pic: D("rescue_silence", 0, 5) },
  { line: "s01", at: (x) => x.W("s01", "But there", -0.1), pic: D("rescue_rise", 0, 5) },
  { line: "s02", at: (x) => x.T("s02", -0.1), pic: D("rescue_appear", 0.6, 10) },
  { line: "s03", at: (x) => x.T("s03", -0.1), pic: D("rescue_stiley", 0, 7.4), over: [ov("Name06", () => ({ name: "Joe Stiley", role: "Passenger", at: 0.5 }))] },
  { line: "s04", at: (x) => x.T("s04", -0.1), pic: D("rescue_crew", 0, 11.4, { rate: 1.1 }), over: [ov("Name06", () => ({ name: "Kelly Duncan", role: "Flight attendant, 22", at: 0.5 }))] },
  { line: "s05", at: (x) => x.T("s05", -0.1), pic: A("AI_16_VEST_PACKET", 0, 3.2, { rate: 0.8 }) },
  { line: "s05", at: (x) => x.T("s05", 2.9), pic: A("AI_16_VEST_PACKET", 6.8, 8, { rate: 0.8 }) },
  { line: "s06", at: (x) => x.T("s06", -0.1), pic: D("rescue_vest", 0.6, 11, { rate: 1.1 }) },
  { line: "s07", at: (x) => x.T("s07", -0.1), pic: D("rescue_gave", 0.6, 7) },
  { line: "s08", at: (x) => x.T("s08", -0.1), pic: A("AI_17_MAN_ON_LINE", 0, 4.2), over: [ov("Name06", () => ({ name: "Roger Olian", role: "Sheet-metal worker", at: 0.9 }))] },
  { line: "s08", at: (x) => x.G("s08", -3.9), pic: F("clip_cbs_waters_edge", 0.3, 4.6, CBS, RIVER, cbs) },
  { line: "s09", at: (x) => x.T("s09", -0.1), pic: A("AI_17_MAN_ON_LINE", 4.2, 8.8) },
  { line: "s09", at: (x) => x.W("s09", "He gets to", -0.1), pic: { kind: "gfx" }, over: [ov("OlianLine")] },
  { line: "s10", at: (x) => x.T("s10", -0.1), pic: D("rescue_olian", 1, 8.8) },
  { line: "s11", at: (x) => x.T("s11", -0.1), pic: { kind: "gfx" }, over: [ov("Boats", () => ({ kind: "fire" }))] },
  { line: "s11", at: (x) => x.W("s11", "The airport", -0.1), pic: { kind: "gfx" }, over: [ov("Boats", () => ({ kind: "air" }))] },
  { line: "s12", at: (x) => x.T("s12", -0.1), pic: D("rescue_inside", 0, 4.4) },
  { line: "s12", at: (x) => x.W("s12", "He is a man", -0.1), pic: { kind: "gfx" }, over: [ov("Description", (x, s) => ({ label: "The man in the wreckage", words: [{ text: "Moustache", at: x.W("s12", "moustache") - s.start }, { text: "Losing his hair", at: x.W("s12", "losing") - s.start }] }))] },
  { line: "s12", at: (x) => x.W("s12", "that is almost", -0.3), pic: D("rescue_inside", 3.4, 8.4, { kb: [[1.0, 0.5, 0.5], [1.15, 0.5, 0.5]] }) },
  { line: "s13", at: (x) => x.T("s13", -0.1), pic: D("rescue_talk", 0, 5.4), over: [ov("Big06", (x, s) => ({ text: "20 minutes", sub: "As Stiley told it", at: x.W("s13", "about twenty") - s.start, y: 120, size: 140 }))] },
  { line: "s14", at: (x) => x.T("s14", -0.1), pic: D("rescue_flicker", 0.6, 7.6) },
  { line: "s15", at: (x) => x.T("s15", -0.1), pic: F("clip_cbs_bank", 0.1, 3.8, CBS, RIVER, cbs) },
  { line: "s15", at: (x) => x.T("s15", 3.5), pic: D("rescue_arrive", 0.4, 4.8) },
  // ---- 6. Eagle One ----
  { line: "w01", at: (x) => x.T("w01", -0.1), pic: A("AI_18_ROTOR_STARTS", 0, 4.1, { rate: 0.8 }), over: [ov("Name06", () => ({ name: "Don Usher", role: "Pilot, 31", at: 0.3 }))] },
  { line: "w01", at: (x) => x.W("w01", "He and his", -0.1), pic: A("AI_18_ROTOR_STARTS", 0, 3.2, { rate: 0.8, kb: [[1.45, 0.5, 0.5], [1.55, 0.45, 0.5]] }), over: [ov("Name06", () => ({ name: "Gene Windsor", role: "Paramedic, 41", at: 0.6 }))] },
  { line: "w01", at: (x) => x.W("w01", "were talking", -0.1), pic: P("The_Mall020_ps", HALAMA, [[1.04, 0.5, 0.5], [1.12, 0.55, 0.5]]) },
  { line: "w02", at: (x) => x.T("w02", -0.1), pic: { kind: "gfx" }, over: [ov("Phone", (x, s) => ({ text: "I know this sounds weird, but are you guys available to fly?", at: x.W("w02", '"I know') - s.start, who: "As Usher remembers it" }))] },
  { line: "w03", at: (x) => x.T("w03", -0.1), pic: { kind: "gfx" }, over: [ov("Visibility", (x, s) => ({ iceAt: x.W("w03", "no protection") - s.start, gearAt: x.W("w03", "no proper") - s.start }))] },
  { line: "w04", at: (x) => x.T("w04", -0.1), pic: A("AI_18_ROTOR_STARTS", 5.0, 10.4) },
  { line: "w05", at: (x) => x.T("w05", -0.1), pic: D("rescue_boots", 0.6, 7.6) },
  { line: "w06", at: (x) => x.T("w06", -0.1), pic: D("rescue_low", 2.6, 5.8), over: [ov("Big06", () => ({ text: "21 minutes", sub: "After the crash", at: 0.15, y: 120, size: 140 }))] },
  { line: "w06", at: (x) => x.G("w06", -2.3), pic: F("clip_cbs_heli_turn", 0.3, 4.6, CBS, D("rescue_low", 0, 2.4), cbs) },
  { line: "w07", at: (x) => x.T("w07", -0.1), pic: { kind: "gfx" }, over: [ov("Kit", (x, s) => ({ at: [x.W("w07", "ropes") - s.start, x.W("w07", "a strap") - s.start, x.W("w07", "a ring") - s.start] }))] },
  { line: "w08", at: (x) => x.T("w08", -0.1), pic: D("rescue_ropein", 0.6, 7, { ring: true }) },
  { line: "w09", at: (x) => x.T("w09", -0.1), pic: A("AI_08_HAND_OFF", 0.2, 3.2, { rate: 0.9, kb: [[1.1, 0.5, 0.5], [1.18, 0.45, 0.5]] }) },
  { line: "w10", at: (x) => x.T("w10", -0.1), pic: D("rescue_pass1", 1.2, 9.8, { ring: true }), tag: GIVEN },
  { line: "w11", at: (x) => x.T("w11", -0.1), pic: D("rescue_away1", 0.4, 6.2, { ring: true }) },
  { line: "w12", at: (x) => x.T("w12", -0.1), pic: F("clip_wjla_carried", 0.2, 3, WJLA, D("rescue_away1", 2, 6, { ring: true })) },
  { line: "w12", at: (x) => x.T("w12", 1.9), pic: D("rescue_bank1", 0.4, 5, { ring: true }) },
  { line: "w13", at: (x) => x.T("w13", -0.1), pic: D("rescue_pass2", 0.8, 8.8, { ring: true }), tag: GIVEN },
  { line: "w14", at: (x) => x.T("w14", -0.1), pic: D("river_top", 0, 5, { ring: true, rate: 0.95 }) },
  { line: "w14", at: (x) => x.W("w14", "Windsor said", -0.1), pic: held("river_top", 4.9, "dark", true), over: [ov("Quote06", (x, s) => ({ text: "I've never seen one with that commitment.", who: "Gene Windsor, in Time, 1982", at: x.W("w14", '"I') - s.start, size: 124, dark: 0.45 }))] },
  { line: "w15", at: (x) => x.T("w15", -0.1), pic: D("rescue_three", 0.6, 11.4, { rate: 1.1 }) },
  { line: "w16", at: (x) => x.T("w16", -0.1), pic: F("clip_cbs_line_down", 0.1, 3.7, CBS, D("rescue_three", 7, 11.4), cbs) },
  { line: "w16", at: (x) => x.W("w16", "And their", -0.1), pic: A("AI_05_HANDS_NUMB", 2.6, 5, { rate: 0.9, kb: [[1.25, 0.45, 0.55], [1.35, 0.45, 0.55]] }) },
  { line: "w17", at: (x) => x.T("w17", -0.1), pic: D("rescue_snap", 0.6, 4.2), shake: 0.8 },
  { line: "w18", at: (x) => x.T("w18", -0.1), pic: D("rescue_bank3", 0.6, 8) },
  { line: "w19", at: (x) => x.T("w19", -0.1), pic: D("rescue_wide3", 0.4, 4.2), over: [ov("Pair06", (x, s) => ({ a: ["3", "out"], b: ["3", "not"], aAt: 0.1, bAt: x.W("w19", "Three are not") - s.start }))] },
  { line: "w20", at: (x) => x.T("w20", -0.1), pic: A("AI_20_RING_SLIPS", 0.5, 5.5, { rate: 0.85 }) },
  { line: "w20", at: (x) => x.W("w20", "The bank", -0.1), pic: D("rescue_bank1", 1.8, 5, { ring: true, kb: [[1.2, 0.5, 0.5], [1.32, 0.5, 0.5]] }) },
  { line: "w21", at: (x) => x.T("w21", -0.1), pic: P("skutnik", "Lenny Skutnik, 26 January 1982 · White House photograph", [[1.7, 0.42, 0.64], [2.3, 0.4, 0.66]]) },
  { line: "w21", at: (x) => x.G("w21", -3.55), pic: F("clip_wjla_skutnik_swims", 1.7, 5.2, WJLA, D("rescue_wide3", 0, 4)) },
  { line: "w22", at: (x) => x.T("w22", -0.1), pic: F("clip_wjla_skutnik_reaches", 0.1, 4, WJLA, D("rescue_bank3", 2, 6)) },
  { line: "w23", at: (x) => x.T("w23", -0.1), pic: D("rescue_skids", 0.6, 11.4, { rate: 1.25 }) },
  { line: "w23", at: (x) => x.G("w23", -2.0), pic: F("clip_wjla_skids", 0, 3.4, WJLA, D("rescue_skids", 7, 11.4)) },
  { line: "w24", at: (x) => x.T("w24", 1.35), pic: F("clip_wjla_windsor_skid", 0, 5.5, WJLA, D("rescue_skids", 5, 11.4)) },
  { line: "w25", at: (x) => x.T("w25", -0.1), pic: F("clip_usher_cord", 0.3, 8, USHER, A("AI_24_CORD", 2.7, 8)) },
  { line: "w25", at: (x) => x.W("w25", '"was his', -0.1), pic: A("AI_24_CORD", 2.8, 8), tag: "Reconstruction, as Usher told it" },
  { line: "w26", at: (x) => x.T("w26", -0.1), pic: D("rescue_bank5", 0.6, 3), over: [ov("Big06", () => ({ text: "5", sub: "out of the river", at: 0.05, y: 120, size: 190 }))] },
  // ---- 6b. The last trip ----
  { line: "r01", at: (x) => x.T("r01", -0.1), pic: D("rescue_search", 0.4, 8.6) },
  { line: "r02", at: (x) => x.T("r02", -0.1), pic: D("river_gone", 0.4, 5, { ring: true }) },
  { line: "r03", at: (x) => x.T("r03", -0.1), pic: F("clip_cbs_empty_ring", 0, 3.8, CBS, A("AI_04_ROPE_SWINGS", 2.2, 8, { grade: "cool" }), cbs) },
  { line: "r04", at: (x) => x.T("r03", 3.65), pic: D("river_rescue", 0, 5, { ring: true, rate: 0.9 }), over: [ov("Big06", (x, s) => ({ text: "13 minutes", at: x.W("r04", "thirteen") - s.start, y: 120, size: 140 }))] },
  { line: "r05", at: (x) => x.T("r05", -0.1), pic: D("rescue_pullup", 0.6, 5.8, { ring: true, rate: 0.8 }) },
  // ---- 7. The gauge ----
  { line: "g01", at: (x) => x.T("g01", -0.1), pic: P("navy1976e6", "Navy divers, January 1982 · U.S. Department of Defense", [[1.02, 0.5, 0.5], [1.12, 0.55, 0.5]]) },
  { line: "g01", at: (x) => x.T("g01", 2.8), pic: P("usace_7237", `The search, ${USACE}`, [[1.12, 0.5, 0.45], [1.22, 0.5, 0.4]]) },
  { line: "g01", at: (x) => x.T("g01", 5.7), pic: P("usace_7239", `The recovery, ${USACE}`, [[1.12, 0.5, 0.62], [1.12, 0.5, 0.42]]) },
  { line: "g02", at: (x) => x.T("g02", -0.1), pic: D("detail_probe", 0.8, 9.6) },
  { line: "g03", at: (x) => x.T("g03", -0.1), pic: D("gauge_truth", 0.6, 10.4), over: [ov("Pair06", (x, s) => ({ solid: true, a: ["2.04", "Shown"], b: ["1.70", "Real"], aAt: x.W("g03", "It showed") - s.start, bAt: x.W("g03", "About a quarter") - s.start }))] },
  { line: "g04", at: (x) => x.T("g04", -0.1), pic: D("gauge_all", 0.4, 6) },
  { line: "g05", at: (x) => x.T("g05", -0.1), pic: gaugeHeld, over: [ov("Transcript06", () => ({ said: [{ who: "FO", time: "16:00:05", text: "That's not right.", at: 0.1 }], strip: false, size: 172, from: "15:59:58", to: "16:00:05" }))] },
  { line: "g06", at: (x) => x.T("g06", -0.1), pic: D("cabin_oneleft", 0, 9.3), over: [ov("Big06", () => ({ text: "78", sub: "people died", at: 0.2, y: 120, size: 190 }))] },
  { line: "g07", at: (x) => x.T("g07", -0.1), pic: D("cabin_oneleft", 11.6, 17.6), over: [ov("Big06", (x, s) => ({ text: "74 − 73 = 1", at: x.W("g07", "seventy-four") - s.start, y: 120, size: 150 }))] },
  // ---- 8. The man nobody could name ----
  { line: "n01", at: (x) => x.T("n01", -0.1), pic: P("usace_7230", `The search, ${USACE}`, [[1.24, 0.5, 0.5], [1.12, 0.5, 0.5]]) },
  { line: "n01", at: (x) => x.W("n01", "Nobody", -0.1), pic: { kind: "gfx" }, over: [ov("Newsprint")], tag: "Illustration" },
  { line: "n02", at: (x) => x.T("n02", -0.1), pic: { kind: "gfx" }, over: [ov("Description", (x, s) => ({ words: [{ text: "Middle-aged", at: x.W("n02", "Middle") - s.start }, { text: "Losing his hair", at: x.W("n02", "losing") - s.start }, { text: "Moustache", at: x.W("n02", "moustache") - s.start }] }))] },
  { line: "n03", at: (x) => x.T("n03", -0.1), pic: D("cabin_one", 0.6, 8.4) },
  { line: "n04", at: (x) => x.T("n04", -0.1), pic: { kind: "gfx" }, over: [ov("PhotoDown")], tag: "Illustration" },
  { line: "n05", at: (x) => x.T("n05", -0.1), pic: { kind: "gfx" }, over: [ov("PhotoDown", () => ({ away: true }))], tag: "Illustration" },
  { line: "n06", at: (x) => x.T("n06", -0.1), pic: { kind: "gfx" }, over: [ov("Description", (x, s) => ({ words: [{ text: "Middle-aged", at: -1 }, { text: "Losing his hair", at: -1 }, { text: "Moustache", at: -1 }], odd: { text: "Grey beard", at: x.W("n06", "grey beard") - s.start } }))] },
  { line: "n07", at: (x) => x.T("n07", -0.1), pic: F("clip_cbs_stiley", 0, 8, "Joe Stiley, 13 January 1982 · CBS News", held("rescue_stiley", 5), cbs) },
  { line: "n08", at: (x) => x.T("n08", -0.1), pic: D("rescue_pass1", 0, 4.2, { ring: true, rate: 0.8 }) },
  { line: "n09", at: (x) => x.T("n09", -0.1), pic: D("rescue_inside", 4, 8.4, { kb: [[1.15, 0.5, 0.5], [1.3, 0.5, 0.5]] }) },
  { line: "n09", at: (x) => x.W("n09", "He remembered", -0.1), pic: held("rescue_inside", 8.2), over: [ov("Quote06", (x, s) => ({ text: "I'm strapped in and I can't move.", who: "As Joe Stiley remembered it, 1982", at: x.W("n09", '"I') - s.start, size: 132, dark: 0.5 }))] },
  { line: "n10", at: (x) => x.T("n10", -0.1), pic: D("rescue_pass3", 0.8, 10.2, { ring: true }) },
  { line: "n11", at: (x) => x.T("n11", -0.1), pic: { kind: "gfx" }, over: [ov("TwoWords", (x, s) => ({ a: "Hero", b: "Trapped", aAt: x.W("n11", "hero") - s.start, bAt: x.W("n11", "trapped") - s.start }))] },
  { line: "n12", at: (x) => x.T("n12", -0.1), pic: F("sotu_tribute", 0, 6, "State of the Union, 26 January 1982 · National Archives", P("capitol010", HALAMA, [[1.02, 0.5, 0.5], [1.12, 0.5, 0.5]]), sotu) },
  { line: "n12", at: (x) => x.W("n12", "He praised the", -0.1), pic: { kind: "gfx" }, over: [ov("Strip06", () => ({ file: "crew_1982.jpg", w: 2270, h: 454, tall: 760, x: [0.4, 0.52] }))], tag: "The helicopter crews, 26 February 1982 · White House photograph, Reagan Library" },
  { line: "n12", at: (x) => x.W("n12", "He praised Lenny", -0.1), pic: P("skutnik", "Lenny Skutnik, 26 January 1982 · White House photograph", [[1.0, 0.5, 0.5], [1.5, 0.44, 0.62]]) },
  { line: "n13", at: (x) => x.T("n13", -0.1), pic: F("sotu_wide", 4.2, 10, "State of the Union, 26 January 1982 · National Archives", P("capitol010", HALAMA, [[1.12, 0.5, 0.5], [1.2, 0.5, 0.5]]), sotu) },
  { line: "n14", at: (x) => x.T("n14", -0.1), pic: { kind: "gfx" }, over: [ov("Letter")], tag: "Illustration" },
  { line: "n15", at: (x) => x.T("n15", -0.1), pic: P("White_House019_ps", HALAMA, [[1.04, 0.5, 0.5], [1.14, 0.55, 0.42]]) },
  { line: "n15", at: (x) => x.W("n15", "And in June", -0.1), pic: { kind: "gfx" }, over: [ov("Medal", () => ({ turnAt: 3.2, text: "June 1983" }))], tag: "Gold Lifesaving Medal, simplified drawing" },
  { line: "n16", at: (x) => x.T("n16", -0.1), pic: D("rescue_rekindle", 1.8, 11.4), over: [ov("NameSet", () => ({ at: 0.1, subAt: 99 }))] },
  // His real face, in the light that came back. arland_fed.jpg is used without written permission (the creator's decision, 29 Dec 2026).
  // If it is claimed: file "arland_1957.jpg", note "The Citadel, class of 1957", no `full`.
  { line: "n16", at: (x) => x.W("n16", "forty-six", -0.1), pic: { kind: "gfx" }, over: [ov("Face06", () => ({ file: "arland_fed.jpg", full: true, name: "Arland D.\nWilliams Jr.", note: "Bank examiner" }))], tag: "Photograph: Federal Reserve Bank of Atlanta" },
  { line: "n16", at: (x) => x.W("n16", "He had a", -0.1), pic: { kind: "gfx" }, over: [ov("Strip06", () => ({ file: "williams_family_1983.jpg", w: 1812, h: 392, tall: 780, x: [0.36, 0.63] }))], tag: "His family with President Reagan, 6 June 1983 · White House photograph, Reagan Library" },
  { line: "n17", at: (x) => x.T("n17", -0.1), pic: { kind: "gfx" }, over: [ov("Face06", () => ({ file: "arland_1957.jpg", name: "Twenty-five\nyears earlier", note: "The Citadel, class of 1957" }))] },
  { line: "n17", at: (x) => x.W("n17", "afraid", -0.1), pic: F("stock_ice_aerial", 0.5, 12, "Illustration", RIVER) },
  { line: "n18", at: (x) => x.T("n18", -0.1), pic: held("rescue_ringrest", 1, "none", true), over: [ov("Quote06", (x, s) => ({ text: "trapped in his seat by a jammed seat belt", who: "Coast Guard citation, read on 6 June 1983", at: x.W("n18", '"trapped') - s.start, lit: "jammed seat belt", litAt: x.W("n18", "jammed") - s.start + 0.4, size: 128, dark: 0.78 }))] },
  { line: "n19", at: (x) => x.T("n19", -0.1), pic: D("rescue_pass2", 1.4, 8.8, { ring: true, kb: [[1.15, 0.5, 0.5], [1.05, 0.5, 0.5]] }), tag: GIVEN },
  { line: "n20", at: (x) => x.T("n20", -0.1), pic: D("rescue_pass1", 0.6, 9.8, { ring: true, kb: [[1.12, 0.5, 0.5], [1.0, 0.5, 0.5]] }), tag: GIVEN },
  { line: "n21", at: (x) => x.T("n21", -0.1), pic: D("rescue_ringrest", 0.8, 14, { ring: true, rate: 1.05 }) },
  // ---- 8b. The lens ----
  { line: "l01", at: (x) => x.T("l01", -0.1), pic: { kind: "gfx" }, over: [ov("LightChain")] },
  { line: "l02", at: (x) => x.T("l02", -0.1), pic: { kind: "gfx" }, over: [ov("FiftyOne", (x, s) => ({ mode: "in", at: 0.2, at2: x.W("l02", "fifty-one") - s.start }))], tag: "Study: Rand and Epstein, 2014" },
  { line: "l03", at: (x) => x.T("l03", -0.1), pic: { kind: "gfx" }, over: [ov("FiftyOne", () => ({ mode: "warm", at: 0.2 }))], tag: "Study: Rand and Epstein, 2014" },
  { line: "l04", at: (x) => x.T("l04", -0.1), pic: { kind: "gfx" }, over: [ov("FiftyOne", () => ({ mode: "clock", at: 0.2 }))], tag: "Study: Rand and Epstein, 2014" },
  { line: "l05", at: (x) => x.T("l05", -0.1), pic: { kind: "gfx" }, over: [ov("FiftyOne", (x, s) => ({ mode: "out", at: x.W("l05", "It is not") - s.start, at2: x.W("l05", "And this man") - s.start }))] },
  // ---- 9. What stayed ----
  { line: "a01", at: (x) => x.T("a01", -0.1), pic: P("usace_7251", `The recovery, ${USACE}`, [[1.12, 0.5, 0.5], [1.24, 0.5, 0.55]]) },
  { line: "a01", at: (x) => x.W("a01", "The Park", -0.1), pic: { kind: "gfx" }, over: [ov("RescueNet")] },
  { line: "a02", at: (x) => x.T("a02", -0.1), pic: F("stock_ice", 0.4, 7, "Illustration", RIVER) },
  { line: "a03", at: (x) => x.T("a03", -0.1), pic: F("clip_wjla_windsor_skid", 1, 5.5, WJLA, D("rescue_skids", 5, 11.4)) },
  { line: "a03", at: (x) => x.W("a03", "Don Usher", -0.1), pic: F("clip_usher_story", 0.2, 6, USHER, D("jets_bridge_calm", 0, 6)) },
  { line: "a04", at: (x) => x.T("a04", -0.1), pic: D("jets_bridge_calm", 0, 6), over: [ov("Name06", (x, s) => ({ name: "Arland D. Williams Jr.", role: "Memorial Bridge", at: x.W("a04", "now carries") - s.start, hold: 9 }))] },
  // the Rewind: back down the film to the rope
  ...([["rescue_pullup", 2.4, true], ["rescue_skids", 6, false], ["rescue_pass2", 4.4, true], ["runway_lift", 2.2, false], ["gauge_rise", 2.2, false], ["river_up", 0.8, true]] as [string, number, boolean][]).map(([clip, a, ring], i): ShotPlan => ({ line: "a04", at: (x) => x.G("a04", -3.1 + i * 0.5), pic: D(clip, a, a + 1, { ring }), over: [ov("RewindFx")], quick: true })),
  // ---- Close ----
  { line: "e01", at: (x) => x.T("e01", -0.1), pic: D("rescue_yourope", 0, 5, { ring: true }) },
  { line: "e02", at: (x) => x.T("e02", -0.1), pic: D("rescue_names", 0, 6.4, { kb: [[1, 0.5, 0.5]] }), over: [ov("SixNames", (x, s) => ({ hideAt: x.W("e02", "You may") - s.start + 0.3, youAt: x.W("e02", "They may") - s.start + 0.5 }))] },
  { line: "e03", at: (x) => x.T("e03", -0.1), pic: D("rescue_cold", 0, 3.4), over: [ov("Cold06")] },
  { line: "e04", at: (x) => x.T("e04", -0.1), pic: D("rescue_askring", 0, 5, { ring: true }), over: [ov("Ask06", () => ({ text: "Do you pass it on?", at: 1.0 }))] },
  { line: "e04", at: (x) => x.G("e04", -0.1), pic: { kind: "gfx" }, over: [ov("Memorial")] },
  // End screen: 20 s, no spoken line (nothing is sold beside the memorial)
  { line: "e04", at: (x) => x.G("e04", MEMORIAL), pic: { kind: "gfx" }, over: [ov("EndScreen", () => ({ brand: "DECISION ALTITUDE", leftLabel: "Watch next", rightLabel: "Recommended for you", rightTitle: "", showGuides: false }))] },
];
export const END_AT = (x: Ctx) => x.G("e04", MEMORIAL + 20);
