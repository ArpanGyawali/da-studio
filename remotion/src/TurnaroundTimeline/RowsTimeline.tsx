import React from "react";
import {
  AbsoluteFill,
  interpolate,
  Sequence,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { Grain, Spindrift, useClean, Vignette } from "../brand/Atmosphere";
import {
  clamp,
  COLORS,
  DATA_FONT,
  DISPLAY_FONT,
  easeOut,
} from "../brand/theme";
import {
  ARRIVAL_STEP_SECONDS,
  formatClock,
  formatClockPair,
  formatOffset,
  hourTicks,
  INTRO_SECONDS,
  toMinutes,
} from "./layout";
import type { Arrival, TurnaroundTimelineProps } from "./schema";

// "rows" layout: one row per climber, grouped (e.g. by team), markers appear in
// time order across rows. Reads well on a TV even when times are minutes apart.

const NAME_LEFT = 160;
const NAME_WIDTH = 400;
const PLOT_LEFT = 600;
const PLOT_RIGHT = 1700;
const TOP = 256;
const ROW_H = 61;
const GROUP_H = 40;

const C = {
  text: COLORS.ice,
  muted: COLORS.slate,
  axis: COLORS.slateDark,
  turnaround: COLORS.amber,
  onTime: COLORS.cold,
  late: COLORS.red,
  neutral: COLORS.iceDim,
};

type Row = Arrival & {
  y: number;
  x: number;
  xLate: number;
  order: number;
  timeText: string;
  offsetText: string;
  isLate: boolean;
  color: string;
  textLeft: boolean;
};

type Heading = { text: string; y: number };

const layoutRows = (p: TurnaroundTimelineProps) => {
  const start = toMinutes(p.dayStart);
  const end = Math.max(toMinutes(p.dayEnd), start + 60);
  const scale = (hhmm: string) =>
    PLOT_LEFT +
    Math.min(Math.max((toMinutes(hhmm) - start) / (end - start), 0), 1) *
      (PLOT_RIGHT - PLOT_LEFT);
  const turnaround = toMinutes(p.turnaroundTime);
  const byTime = [...p.arrivals].sort(
    (a, b) => toMinutes(a.time) - toMinutes(b.time),
  );

  // Groups keep their first-seen order; rows inside a group run in time order.
  const groups: string[] = [];
  for (const a of p.arrivals) {
    const g = a.group ?? "";
    if (groups.indexOf(g) === -1) groups.push(g);
  }
  const rows: Row[] = [];
  const headings: Heading[] = [];
  let y = TOP;
  for (const g of groups) {
    if (g) {
      headings.push({ text: g, y });
      y += GROUP_H;
    }
    for (const a of byTime.filter((r) => (r.group ?? "") === g)) {
      const offset = toMinutes(a.time) - turnaround;
      const offsetLate = a.timeLate
        ? toMinutes(a.timeLate) - turnaround
        : offset;
      const generatedTime = a.timeLate
        ? formatClockPair(a.time, a.timeLate, p.clock)
        : formatClock(a.time, p.clock);
      const timeText = a.timeText ?? `${a.approx ? "~" : ""}${generatedTime}`;
      const offsetText =
        a.offsetText ??
        (a.kind === "turnedBack"
          ? ""
          : a.timeLate
            ? `${formatOffset(offset)}–${formatOffset(offsetLate, false)}`
            : formatOffset(offset));
      const isLate = !a.neutral && offsetLate > 0 && a.kind !== "turnedBack";
      const x = scale(a.time);
      const xLate = a.timeLate ? scale(a.timeLate) : x;
      const tail = a.openEnded ? 160 : 0;
      const textWidth = (timeText.length + offsetText.length + 1) * 16;
      rows.push({
        ...a,
        y: y + ROW_H / 2,
        x,
        xLate,
        order: byTime.indexOf(a),
        timeText,
        offsetText,
        isLate,
        color: a.neutral
          ? C.neutral
          : a.kind === "turnedBack"
            ? C.onTime
            : isLate
              ? C.late
              : C.onTime,
        // Text goes right of the marker unless it would leave the safe area;
        // text for a marker before the turnaround never crosses the line.
        textLeft: xLate + tail + 28 + textWidth > 1840 && !(offset < 0),
      });
      y += ROW_H;
    }
  }
  return {
    rows,
    headings,
    bottom: y,
    scale,
    turnaroundX: scale(p.turnaroundTime),
  };
};

export const RowsTimeline: React.FC<TurnaroundTimelineProps> = (props) => {
  const { fps } = useVideoConfig();
  const { rows, headings, bottom, scale, turnaroundX } = layoutRows(props);
  const brandFx = props.brandFx ?? true;
  const clean = useClean();
  const endOfMarkers = INTRO_SECONDS + rows.length * ARRIVAL_STEP_SECONDS;
  const axisY = bottom + 18;

  return (
    <AbsoluteFill
      style={{
        backgroundColor: COLORS.night,
        fontFamily: DATA_FONT,
        color: C.text,
        overflow: "hidden",
      }}
    >
      <AbsoluteFill
        style={{
          background: `radial-gradient(ellipse 120% 90% at 50% 0%, ${COLORS.navy} 0%, ${COLORS.night} 70%)`,
        }}
      />
      {brandFx ? <Spindrift count={36} opacity={0.3} /> : null}
      <Header
        title={props.title}
        subtitle={props.subtitle}
        legend={props.legend}
      />
      <Grid
        rows={rows}
        headings={headings}
        axisY={axisY}
        ticks={hourTicks(props.dayStart, props.dayEnd)}
        scale={scale}
        clock={props.clock}
      />
      <Sequence from={Math.round(1.6 * fps)} name="Turnaround" layout="none">
        <Line
          x={turnaroundX}
          top={TOP - 10}
          bottom={axisY}
          label={`${props.turnaroundLabel}: ${formatClock(props.turnaroundTime, props.clock)}`}
          hedge={props.turnaroundHedge}
        />
      </Sequence>
      {rows.map((r) => (
        <Sequence
          key={`${r.name}-${r.time}`}
          from={Math.round(
            (INTRO_SECONDS + r.order * ARRIVAL_STEP_SECONDS) * fps,
          )}
          name={r.name}
          layout="none"
        >
          <RowMarker row={r} />
        </Sequence>
      ))}
      {props.summaryText ? (
        <Sequence
          from={Math.round((endOfMarkers + 0.4) * fps)}
          name="Summary"
          layout="none"
        >
          <Summary text={props.summaryText} />
        </Sequence>
      ) : null}
      {props.sourceNote && !clean ? (
        <div
          style={{
            position: "absolute",
            left: NAME_LEFT,
            right: 160,
            bottom: 100,
            fontSize: 24,
            color: C.muted,
          }}
        >
          {props.sourceNote}
        </div>
      ) : null}
      {brandFx ? <Vignette strength={0.6} /> : null}
      {brandFx ? <Grain opacity={0.06} /> : null}
    </AbsoluteFill>
  );
};

const Header: React.FC<{
  title: string;
  subtitle: string;
  legend?: string[];
}> = ({ title, subtitle, legend }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <div
      style={{
        position: "absolute",
        left: NAME_LEFT,
        top: 100,
        right: 160,
        opacity: interpolate(frame, [0, 0.8 * fps], [0, 1], {
          ...clamp,
          easing: easeOut,
        }),
      }}
    >
      <div
        style={{
          fontFamily: DISPLAY_FONT,
          fontVariantNumeric: "lining-nums",
          fontSize: 60,
          fontWeight: 700,
          lineHeight: 1.05,
        }}
      >
        {title}
      </div>
      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "baseline",
          marginTop: 10,
        }}
      >
        <div style={{ fontSize: 32, color: C.muted }}>{subtitle}</div>
        {legend ? (
          <div style={{ fontSize: 24, color: C.muted, textAlign: "right" }}>
            {legend.map((l) => (
              <div key={l}>{l}</div>
            ))}
          </div>
        ) : null}
      </div>
    </div>
  );
};

const Grid: React.FC<{
  rows: Row[];
  headings: Heading[];
  axisY: number;
  ticks: string[];
  scale: (t: string) => number;
  clock: "12h" | "24h";
}> = ({ rows, headings, axisY, ticks, scale, clock }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const drawn = interpolate(frame, [0.3 * fps, 1.6 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  return (
    <>
      {headings.map((h) => (
        <div
          key={h.text}
          style={{
            position: "absolute",
            left: NAME_LEFT,
            top: h.y + 8,
            fontSize: 22,
            fontWeight: 600,
            letterSpacing: 5,
            textTransform: "uppercase",
            color: C.turnaround,
            opacity: drawn,
          }}
        >
          {h.text}
        </div>
      ))}
      {rows.map((r) => (
        <div
          key={`${r.name}-guide`}
          style={{
            position: "absolute",
            left: PLOT_LEFT,
            top: r.y,
            height: 1,
            width: (PLOT_RIGHT - PLOT_LEFT) * drawn,
            backgroundColor: C.axis,
            opacity: 0.6,
          }}
        />
      ))}
      {ticks.map((t) => (
        <div
          key={t}
          style={{
            position: "absolute",
            left: scale(t) - 100,
            width: 200,
            top: axisY - 12,
            textAlign: "center",
            fontSize: 28,
            color: C.muted,
            opacity: drawn,
          }}
        >
          <div
            style={{
              width: 2,
              height: 12,
              margin: "0 auto 4px",
              backgroundColor: C.axis,
            }}
          />
          {formatClock(t, clock)}
        </div>
      ))}
    </>
  );
};

const Line: React.FC<{
  x: number;
  top: number;
  bottom: number;
  label: string;
  hedge?: string;
}> = ({ x, top, bottom, label, hedge }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const grow = interpolate(frame, [0, 0.9 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const glow = 0.55 + 0.45 * Math.sin(frame / 9);
  return (
    <>
      <div
        style={{
          position: "absolute",
          left: x,
          top,
          width: PLOT_RIGHT + 40 - x,
          height: bottom - top - 14,
          background: `linear-gradient(90deg, ${C.late}30, ${C.late}06)`,
          opacity: interpolate(frame, [0.5 * fps, 1.4 * fps], [0, 1], clamp),
        }}
      />
      <div
        style={{
          position: "absolute",
          left: x - 3,
          top,
          width: 6,
          height: (bottom - top - 14) * grow,
          backgroundColor: C.turnaround,
          boxShadow: `0 0 ${16 + glow * 12}px ${C.turnaround}AA`,
        }}
      />
      <div
        style={{
          position: "absolute",
          right: 1920 - x + 14,
          top: top - 36,
          whiteSpace: "nowrap",
          fontSize: 28,
          fontWeight: 700,
          color: C.turnaround,
          opacity: grow,
        }}
      >
        {label}
        {hedge ? (
          <span style={{ fontWeight: 400, color: C.muted }}> ({hedge})</span>
        ) : null}
      </div>
    </>
  );
};

const RowMarker: React.FC<{ row: Row }> = ({ row: r }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 14, stiffness: 160 } });
  const fade = interpolate(frame, [0.1 * fps, 0.6 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const dashed = r.approx || r.openEnded;
  const filled = (r.isLate || r.neutral) && !dashed;
  const tailEnd = r.openEnded ? r.x + 160 : r.xLate;
  return (
    <>
      <div
        style={{
          position: "absolute",
          left: NAME_LEFT,
          width: NAME_WIDTH,
          top: r.y - (r.note ? 30 : 22),
          opacity: fade,
          translate: `${interpolate(fade, [0, 1], [-20, 0])}px 0px`,
        }}
      >
        <div
          style={{
            fontSize: 34,
            fontWeight: 600,
            lineHeight: 1.1,
            whiteSpace: "nowrap",
          }}
        >
          {r.name}
        </div>
        {r.note ? (
          <div style={{ fontSize: 21, color: C.muted, whiteSpace: "nowrap" }}>
            {r.note}
          </div>
        ) : null}
      </div>
      {r.timeLate ? (
        <div
          style={{
            position: "absolute",
            left: r.x,
            top: r.y - 6,
            width: (r.xLate - r.x) * fade,
            height: 12,
            borderRadius: 6,
            backgroundColor: r.color,
            opacity: 0.55,
          }}
        />
      ) : null}
      {r.openEnded ? (
        <svg
          width={170}
          height={30}
          viewBox="0 0 170 30"
          style={{
            position: "absolute",
            left: r.x + 8,
            top: r.y - 15,
            opacity: fade,
          }}
        >
          <defs>
            <linearGradient id={`row-open-${r.order}`} x1="0" x2="1">
              <stop offset="0" stopColor={r.color} stopOpacity={0.9} />
              <stop offset="1" stopColor={r.color} stopOpacity={0} />
            </linearGradient>
          </defs>
          <rect
            x={0}
            y={11}
            width={160 * fade}
            height={8}
            rx={4}
            fill={`url(#row-open-${r.order})`}
          />
          <path
            d="M80 5 L92 15 L80 25"
            stroke={r.color}
            strokeWidth={4}
            fill="none"
            opacity={0.8}
          />
          <path
            d="M108 5 L120 15 L108 25"
            stroke={r.color}
            strokeWidth={4}
            fill="none"
            opacity={0.45}
          />
        </svg>
      ) : null}
      {r.kind === "turnedBack" ? (
        <svg
          width={36}
          height={36}
          viewBox="0 0 40 40"
          style={{
            position: "absolute",
            left: r.x - 18,
            top: r.y - 18,
            scale: pop,
          }}
        >
          <path
            d="M6 8 L34 8 L20 32 Z"
            fill={COLORS.night}
            stroke={r.color}
            strokeWidth={5}
            strokeLinejoin="round"
          />
        </svg>
      ) : r.kind === "left" ? (
        <div
          style={{
            position: "absolute",
            left: r.x - 12,
            top: r.y - 12,
            width: 24,
            height: 24,
            boxSizing: "border-box",
            border: `5px solid ${r.color}`,
            backgroundColor: COLORS.night,
            rotate: "45deg",
            scale: pop,
          }}
        />
      ) : (
        <div
          style={{
            position: "absolute",
            left: r.x - 15,
            top: r.y - 15,
            width: 30,
            height: 30,
            borderRadius: 15,
            boxSizing: "border-box",
            border: `6px ${dashed ? "dotted" : "solid"} ${r.color}`,
            backgroundColor: filled ? r.color : COLORS.night,
            scale: pop,
          }}
        />
      )}
      <div
        style={{
          position: "absolute",
          ...(r.textLeft ? { right: 1920 - r.x + 26 } : { left: tailEnd + 26 }),
          top: r.y - 19,
          fontSize: 30,
          whiteSpace: "nowrap",
          color: C.muted,
          opacity: fade,
        }}
      >
        {r.timeText}
        {r.offsetText ? (
          <span style={{ color: r.color, fontWeight: 600 }}>
            {" "}
            {r.offsetText}
          </span>
        ) : null}
      </div>
    </>
  );
};

const Summary: React.FC<{ text: string }> = ({ text }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const fade = interpolate(frame, [0, 0.8 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  return (
    <div
      style={{
        position: "absolute",
        right: 160,
        top: 104,
        fontSize: 38,
        fontWeight: 600,
        opacity: fade,
        borderBottom: `4px solid ${C.late}`,
        paddingBottom: 4,
        translate: `0px ${interpolate(fade, [0, 1], [12, 0])}px`,
      }}
    >
      {text}
    </div>
  );
};
