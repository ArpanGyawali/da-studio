import type { Arrival } from "./schema";

// 1920x1080 frame, key content kept inside a TV-safe margin.
export const WIDTH = 1920;
export const HEIGHT = 1080;
export const PLOT_LEFT = 200;
export const PLOT_RIGHT = 1720;
export const AXIS_Y = 820;
export const LANE_HEIGHT = 115;
export const MAX_LANES = 4;
export const LABEL_HEIGHT = 95;

// Top edge of a label in the given lane (lane 0 sits just above the axis).
export const laneTop = (lane: number) => AXIS_Y - 150 - lane * LANE_HEIGHT;

// Timing in seconds; multiply by fps inside components.
export const INTRO_SECONDS = 3.2;
export const ARRIVAL_STEP_SECONDS = 1.4;
export const OUTRO_SECONDS = 4;

export const durationInSeconds = (arrivalCount: number) =>
  INTRO_SECONDS + arrivalCount * ARRIVAL_STEP_SECONDS + OUTRO_SECONDS;

export const toMinutes = (hhmm: string) => {
  const [h, m] = hhmm.split(":").map(Number);
  return h * 60 + m;
};

export const formatClock = (hhmm: string, clock: "12h" | "24h") => {
  if (clock === "24h") return hhmm;
  const [h, m] = hhmm.split(":").map(Number);
  const suffix = h < 12 ? "am" : "pm";
  const h12 = h % 12 === 0 ? 12 : h % 12;
  return m === 0 ? `${h12} ${suffix}` : `${h12}:${String(m).padStart(2, "0")} ${suffix}`;
};

export const formatOffset = (minutes: number, withSign = true) => {
  const sign = withSign ? (minutes < 0 ? "−" : "+") : "";
  const abs = Math.abs(minutes);
  const h = Math.floor(abs / 60);
  const m = abs % 60;
  if (h === 0) return `${sign}${m} min`;
  return m === 0 ? `${sign}${h}h` : `${sign}${h}h ${String(m).padStart(2, "0")}m`;
};

// "3 or 3:30 pm" when both reports share am/pm, otherwise both in full.
export const formatClockPair = (early: string, late: string, clock: "12h" | "24h") => {
  const a = formatClock(early, clock);
  const b = formatClock(late, clock);
  if (clock === "12h" && a.slice(-2) === b.slice(-2)) return `${a.slice(0, -3)} or ${b}`;
  return `${a} or ${b}`;
};

export const makeScale = (dayStart: string, dayEnd: string) => {
  const start = toMinutes(dayStart);
  const end = Math.max(toMinutes(dayEnd), start + 60);
  return (hhmm: string) => {
    const t = (toMinutes(hhmm) - start) / (end - start);
    return PLOT_LEFT + Math.min(Math.max(t, 0), 1) * (PLOT_RIGHT - PLOT_LEFT);
  };
};

export const hourTicks = (dayStart: string, dayEnd: string) => {
  const start = Math.ceil(toMinutes(dayStart) / 60);
  const end = Math.floor(toMinutes(dayEnd) / 60);
  const ticks: string[] = [];
  for (let h = start; h <= end; h++) ticks.push(`${String(h).padStart(2, "0")}:00`);
  return ticks;
};

export type PlacedArrival = Arrival & {
  x: number;
  xLate: number;
  lane: number;
  alignRight: boolean;
  order: number;
  width: number;
  timeText: string;
  offsetText: string;
  isLate: boolean;
};

// Rough Inter widths: 44px semibold name ≈ 25px/char, 34px detail line ≈ 18px/char.
const estimateWidth = (name: string, detail: string) =>
  Math.max(name.length * 25, detail.length * 18) + 16;

// Labels before the turnaround extend left of their stem and labels after it
// extend right, so none crosses the turnaround line. Placing the early group
// left-to-right and the late group right-to-left builds two staircases rising
// towards the line. Each label takes the lowest lane where it overlaps no label
// in that lane, its stem crosses no lower label, and it covers no lower stem.
export const placeArrivals = (
  arrivals: Arrival[],
  scale: (hhmm: string) => number,
  turnaroundTime: string,
  clock: "12h" | "24h",
): PlacedArrival[] => {
  const turnaround = toMinutes(turnaroundTime);
  const sorted = [...arrivals].sort((a, b) => toMinutes(a.time) - toMinutes(b.time));
  const early = sorted.filter((a) => toMinutes(a.time) < turnaround);
  const late = sorted.filter((a) => toMinutes(a.time) >= turnaround).reverse();
  const placed: { left: number; right: number; x: number; lane: number }[] = [];

  const place = (a: Arrival): PlacedArrival => {
    const x = scale(a.time);
    const xLate = a.timeLate ? scale(a.timeLate) : x;
    const offset = toMinutes(a.time) - turnaround;
    const offsetLate = a.timeLate ? toMinutes(a.timeLate) - turnaround : offset;
    const timeText = a.timeLate ? formatClockPair(a.time, a.timeLate, clock) : formatClock(a.time, clock);
    const offsetText = a.timeLate
      ? `${formatOffset(offset)}–${formatOffset(offsetLate, false)}`
      : formatOffset(offset);
    const width = estimateWidth(a.name, `${timeText} ${offsetText}`);

    let alignRight = offset < 0;
    if (alignRight && x - width < 60) alignRight = false;
    if (!alignRight && x + width > WIDTH - 60) alignRight = true;
    const left = alignRight ? x - width - 8 : x + 14;
    const right = left + width;
    const fits = (lane: number) =>
      placed.every((p) => {
        if (p.lane === lane) return right + 24 <= p.left || left >= p.right + 24;
        if (p.lane < lane) return x < p.left - 12 || x > p.right + 12;
        return p.x < left - 12 || p.x > right + 12;
      });
    let lane = 0;
    while (lane < MAX_LANES && !fits(lane)) lane++;
    if (lane === MAX_LANES) lane = MAX_LANES - 1;
    placed.push({ left, right, x, lane });
    return {
      ...a,
      x,
      xLate,
      lane,
      alignRight,
      order: sorted.indexOf(a),
      width,
      timeText,
      offsetText,
      isLate: offsetLate > 0,
    };
  };

  return [...early, ...late].map(place).sort((a, b) => a.order - b.order);
};
