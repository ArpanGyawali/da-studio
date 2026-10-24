import type { Arrival } from "./schema";

// 1920x1080 frame. All text stays inside the TV-safe area (80 px sides,
// 100 px top and bottom).
export const WIDTH = 1920;
export const HEIGHT = 1080;
export const PLOT_LEFT = 200;
export const PLOT_RIGHT = 1720;
// The axis sits a little above centre so labels can stack above it and,
// for a second group (side: "below"), under it.
export const AXIS_Y = 600;
export const LABEL_HEIGHT = 82;
export const NOTE_HEIGHT = 30;
export const LANE_HEIGHT = 96;
export const MAX_LANES_ABOVE = 3;
export const MAX_LANES_BELOW = 3;
// Kept for older imports: total lanes above the axis.
export const MAX_LANES = MAX_LANES_ABOVE;

// Top edge of a label in the given lane; lane 0 is the one nearest the axis.
export const laneTop = (
  lane: number,
  side: "above" | "below" = "above",
  hasNote = false,
) =>
  side === "above"
    ? AXIS_Y -
      44 -
      LABEL_HEIGHT -
      (hasNote ? NOTE_HEIGHT : 0) -
      lane * (LANE_HEIGHT + 8)
    : AXIS_Y + 82 + lane * LANE_HEIGHT;

// Timing in seconds; multiply by fps inside components.
export const INTRO_SECONDS = 3.2;
export const ARRIVAL_STEP_SECONDS = 1.4;
export const OUTRO_SECONDS = 4;

export const durationInSeconds = (arrivalCount: number, holdSeconds = 0) =>
  INTRO_SECONDS +
  arrivalCount * ARRIVAL_STEP_SECONDS +
  OUTRO_SECONDS +
  holdSeconds;

export const toMinutes = (hhmm: string) => {
  const [h, m] = hhmm.split(":").map(Number);
  return h * 60 + m;
};

const pad2 = (n: number) => (n < 10 ? `0${n}` : `${n}`);

export const formatClock = (hhmm: string, clock: "12h" | "24h") => {
  if (clock === "24h") return hhmm;
  const [h, m] = hhmm.split(":").map(Number);
  const suffix = h < 12 ? "am" : "pm";
  const h12 = h % 12 === 0 ? 12 : h % 12;
  return m === 0 ? `${h12} ${suffix}` : `${h12}:${pad2(m)} ${suffix}`;
};

export const formatOffset = (minutes: number, withSign = true) => {
  const sign = withSign ? (minutes < 0 ? "−" : "+") : "";
  const abs = Math.abs(minutes);
  const h = Math.floor(abs / 60);
  const m = abs % 60;
  if (h === 0) return `${sign}${m} min`;
  return m === 0 ? `${sign}${h}h` : `${sign}${h}h ${pad2(m)}m`;
};

// "3 or 3:30 pm" when both reports share am/pm, otherwise both in full.
export const formatClockPair = (
  early: string,
  late: string,
  clock: "12h" | "24h",
) => {
  const a = formatClock(early, clock);
  const b = formatClock(late, clock);
  if (clock === "12h" && a.slice(-2) === b.slice(-2))
    return `${a.slice(0, -3)} or ${b}`;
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
  for (let h = start; h <= end; h++) ticks.push(`${pad2(h)}:00`);
  return ticks;
};

export type PlacedArrival = Arrival & {
  x: number;
  xLate: number;
  lane: number;
  side: "above" | "below";
  alignRight: boolean;
  order: number;
  width: number;
  timeText: string;
  offsetText: string;
  isLate: boolean;
};

// Rough Inter widths: 40px semibold name ≈ 22px/char, 32px detail ≈ 17px/char,
// 26px note ≈ 14px/char.
const estimateWidth = (name: string, detail: string, note?: string) =>
  Math.max(name.length * 22, detail.length * 17, (note ?? "").length * 14) + 16;

// Labels before the turnaround extend left of their stem and labels after it
// extend right, so none crosses the turnaround line. Placing the early group
// left-to-right and the late group right-to-left builds two staircases rising
// towards the line. Each label takes the lowest lane where it overlaps no label
// in that lane, its stem crosses no lower label, and it covers no lower stem.
// Labels above and below the axis are placed independently.
export const placeArrivals = (
  arrivals: Arrival[],
  scale: (hhmm: string) => number,
  turnaroundTime: string,
  clock: "12h" | "24h",
): PlacedArrival[] => {
  const turnaround = toMinutes(turnaroundTime);
  const sorted = [...arrivals].sort(
    (a, b) => toMinutes(a.time) - toMinutes(b.time),
  );
  const turnaroundX = scale(turnaroundTime);
  const result: PlacedArrival[] = [];

  for (const side of ["above", "below"] as const) {
    const group = sorted.filter((a) => (a.side ?? "above") === side);
    const early = group.filter((a) => toMinutes(a.time) < turnaround);
    const late = group.filter((a) => toMinutes(a.time) >= turnaround).reverse();
    const maxLanes = side === "above" ? MAX_LANES_ABOVE : MAX_LANES_BELOW;
    const placed: { left: number; right: number; x: number; lane: number }[] =
      [];

    const place = (a: Arrival): PlacedArrival => {
      const x = scale(a.time);
      const xLate = a.timeLate ? scale(a.timeLate) : x;
      const offset = toMinutes(a.time) - turnaround;
      const offsetLate = a.timeLate
        ? toMinutes(a.timeLate) - turnaround
        : offset;
      const generatedTime = a.timeLate
        ? formatClockPair(a.time, a.timeLate, clock)
        : formatClock(a.time, clock);
      const timeText = a.timeText ?? `${a.approx ? "~" : ""}${generatedTime}`;
      const generatedOffset = a.timeLate
        ? `${formatOffset(offset)}–${formatOffset(offsetLate, false)}`
        : formatOffset(offset);
      const offsetText =
        a.offsetText ?? (a.kind === "turnedBack" ? "" : generatedOffset);
      const width = estimateWidth(
        a.name,
        `${timeText} ${offsetText}`.trim(),
        a.note,
      );

      let alignRight = offset < 0;
      // Never let an early label cross the turnaround line, never leave the safe area.
      if (alignRight && x - width < 90) alignRight = false;
      if (!alignRight && x + width > WIDTH - 90 && x - width > turnaroundX)
        alignRight = true;
      const left = alignRight ? x - width - 8 : x + 14;
      const right = left + width;
      const fits = (lane: number) =>
        placed.every((p) => {
          if (p.lane === lane)
            return right + 14 <= p.left || left >= p.right + 14;
          if (p.lane < lane) return x < p.left - 12 || x > p.right + 12;
          return p.x < left - 12 || p.x > right + 12;
        });
      let lane = 0;
      while (lane < maxLanes && !fits(lane)) lane++;
      if (lane === maxLanes) lane = maxLanes - 1;
      placed.push({ left, right, x, lane });
      return {
        ...a,
        x,
        xLate,
        lane,
        side,
        alignRight,
        order: sorted.indexOf(a),
        width,
        timeText,
        offsetText,
        isLate: !a.neutral && offsetLate > 0 && a.kind !== "turnedBack",
      };
    };

    result.push(...[...early, ...late].map(place));
  }

  return result.sort((a, b) => a.order - b.order);
};
