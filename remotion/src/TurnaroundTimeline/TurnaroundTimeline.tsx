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
  AXIS_Y,
  formatClock,
  formatOffset,
  hourTicks,
  INTRO_SECONDS,
  LABEL_HEIGHT,
  laneTop,
  makeScale,
  MAX_LANES_ABOVE,
  NOTE_HEIGHT,
  placeArrivals,
  PLOT_LEFT,
  PLOT_RIGHT,
  toMinutes,
  type PlacedArrival,
} from "./layout";
import { RowsTimeline } from "./RowsTimeline";
import type { TurnaroundTimelineProps } from "./schema";

const fontFamily = DATA_FONT;

const C = {
  background: COLORS.night,
  text: COLORS.ice,
  muted: COLORS.slate,
  axis: COLORS.slateDark,
  turnaround: COLORS.amber,
  onTime: COLORS.cold,
  late: COLORS.red,
  neutral: COLORS.iceDim,
};

const colorOf = (a: PlacedArrival) =>
  a.neutral
    ? C.neutral
    : a.kind === "turnedBack"
      ? C.onTime
      : a.isLate
        ? C.late
        : C.onTime;

export const TurnaroundTimeline: React.FC<TurnaroundTimelineProps> = (props) =>
  props.layout === "rows" ? (
    <RowsTimeline {...props} />
  ) : (
    <AxisTimeline {...props} />
  );

const AxisTimeline: React.FC<TurnaroundTimelineProps> = (props) => {
  const { fps } = useVideoConfig();
  const scale = makeScale(props.dayStart, props.dayEnd);
  const turnaroundX = scale(props.turnaroundTime);
  const placed = placeArrivals(
    props.arrivals,
    scale,
    props.turnaroundTime,
    props.clock,
  );
  const measured = placed.filter((a) => !a.neutral && a.kind !== "turnedBack");
  const last = (measured.length ? measured : placed).reduce((a, b) =>
    toMinutes(b.timeLate ?? b.time) > toMinutes(a.timeLate ?? a.time) ? b : a,
  );
  const hasBelow = placed.some((a) => a.side === "below");
  const brandFx = props.brandFx ?? true;
  const clean = useClean();
  const endOfMarkers = INTRO_SECONDS + placed.length * ARRIVAL_STEP_SECONDS;

  return (
    <AbsoluteFill
      style={{
        backgroundColor: C.background,
        fontFamily,
        color: C.text,
        overflow: "hidden",
      }}
    >
      {brandFx ? (
        <AbsoluteFill
          style={{
            background: `radial-gradient(ellipse 120% 90% at 50% 0%, ${COLORS.navy} 0%, ${COLORS.night} 70%)`,
          }}
        />
      ) : null}
      {brandFx ? <Spindrift count={40} opacity={0.35} /> : null}
      <Header title={props.title} subtitle={props.subtitle} />
      <Axis
        ticks={hourTicks(props.dayStart, props.dayEnd)}
        scale={scale}
        clock={props.clock}
      />
      <Sequence from={Math.round(1.8 * fps)} name="Turnaround" layout="none">
        <TurnaroundLine
          x={turnaroundX}
          label={props.turnaroundLabel}
          time={formatClock(props.turnaroundTime, props.clock)}
          hedge={props.turnaroundHedge}
          hasBelow={hasBelow}
        />
      </Sequence>
      {placed.map((a) => (
        <Sequence
          key={`${a.name}-${a.time}`}
          from={Math.round(
            (INTRO_SECONDS + a.order * ARRIVAL_STEP_SECONDS) * fps,
          )}
          name={a.name}
          layout="none"
        >
          <ArrivalMarker arrival={a} />
        </Sequence>
      ))}
      {props.lateCounter ? (
        <Sequence
          from={Math.round((endOfMarkers - 0.6) * fps)}
          name="Late counter"
          layout="none"
        >
          <LateCounter
            fromX={turnaroundX}
            arrival={last}
            minutes={toMinutes(last.time) - toMinutes(props.turnaroundTime)}
          />
        </Sequence>
      ) : null}
      {props.showGapSummary || props.summaryText ? (
        <Sequence
          from={Math.round((endOfMarkers + 0.4) * fps)}
          name="Gap summary"
          layout="none"
        >
          <GapSummary
            arrival={last}
            turnaroundTime={props.turnaroundTime}
            text={props.summaryText}
          />
        </Sequence>
      ) : null}
      {props.legend && props.legend.length ? (
        <Legend lines={props.legend} />
      ) : null}
      {props.sourceNote && !clean ? (
        <SourceNote text={props.sourceNote} />
      ) : null}
      {brandFx ? <Vignette strength={0.6} /> : null}
      {brandFx ? <Grain opacity={0.06} /> : null}
    </AbsoluteFill>
  );
};

const Header: React.FC<{ title: string; subtitle: string }> = ({
  title,
  subtitle,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <div
      style={{
        position: "absolute",
        left: PLOT_LEFT - 40,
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
          fontSize: 64,
          fontWeight: 700,
          lineHeight: 1.05,
        }}
      >
        {title}
      </div>
      <div style={{ fontSize: 34, color: C.muted, marginTop: 12 }}>
        {subtitle}
      </div>
    </div>
  );
};

const Axis: React.FC<{
  ticks: string[];
  scale: (hhmm: string) => number;
  clock: "12h" | "24h";
}> = ({ ticks, scale, clock }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const drawn = interpolate(frame, [0.4 * fps, 1.8 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  return (
    <>
      <div
        style={{
          position: "absolute",
          left: PLOT_LEFT,
          top: AXIS_Y - 2,
          width: (PLOT_RIGHT - PLOT_LEFT) * drawn,
          height: 4,
          backgroundColor: C.axis,
        }}
      />
      {ticks.map((t) => {
        const x = scale(t);
        const visible = drawn * (PLOT_RIGHT - PLOT_LEFT) >= x - PLOT_LEFT - 1;
        return (
          <div
            key={t}
            style={{
              position: "absolute",
              left: x - 100,
              width: 200,
              top: AXIS_Y + 10,
              textAlign: "center",
              fontSize: 30,
              color: C.muted,
              opacity: visible ? 1 : 0,
            }}
          >
            <div
              style={{
                width: 2,
                height: 14,
                margin: "0 auto 6px",
                backgroundColor: C.axis,
              }}
            />
            {formatClock(t, clock)}
          </div>
        );
      })}
    </>
  );
};

const TurnaroundLine: React.FC<{
  x: number;
  label: string;
  time: string;
  hedge?: string;
  hasBelow: boolean;
}> = ({ x, label, time, hedge, hasBelow }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const grow = interpolate(frame, [0, 0.9 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const zone = interpolate(frame, [0.5 * fps, 1.4 * fps], [0, 1], clamp);
  const top = laneTop(MAX_LANES_ABOVE - 1) - 20;
  const bottom = hasBelow ? AXIS_Y + 330 : AXIS_Y + 40;
  const glow = 0.55 + 0.45 * Math.sin(frame / 9);
  return (
    <>
      {/* Everything right of the line happened after the agreed turnaround. */}
      <div
        style={{
          position: "absolute",
          left: x,
          top,
          width: PLOT_RIGHT + 60 - x,
          height: bottom - top,
          background: `linear-gradient(90deg, ${C.late}38, ${C.late}08)`,
          opacity: zone,
        }}
      />
      <div
        style={{
          position: "absolute",
          left: x - 3,
          top: top + (1 - grow) * (bottom - top) * 0,
          width: 6,
          height: (bottom - top) * grow,
          backgroundColor: C.turnaround,
          boxShadow: `0 0 ${18 + glow * 14}px ${C.turnaround}AA`,
        }}
      />
      <div
        style={{
          position: "absolute",
          left: x - 620,
          width: 600,
          top: AXIS_Y + 82,
          textAlign: "right",
          opacity: grow,
          color: C.turnaround,
        }}
      >
        <div style={{ fontSize: 38, fontWeight: 800 }}>{label}</div>
        <div style={{ fontSize: 34, fontWeight: 600 }}>{time}</div>
        {hedge ? (
          <div
            style={{
              fontSize: 28,
              fontWeight: 400,
              color: C.muted,
              marginTop: 4,
            }}
          >
            ({hedge})
          </div>
        ) : null}
      </div>
    </>
  );
};

const Shape: React.FC<{ a: PlacedArrival; color: string; scale: number }> = ({
  a,
  color,
  scale,
}) => {
  const filled = a.isLate || a.neutral;
  const dashed = a.approx || a.openEnded;
  if (a.kind === "turnedBack") {
    return (
      <svg
        width={40}
        height={40}
        viewBox="0 0 40 40"
        style={{
          position: "absolute",
          left: a.x - 20,
          top: AXIS_Y - 20,
          scale,
        }}
      >
        <path
          d="M6 8 L34 8 L20 32 Z"
          fill={C.background}
          stroke={color}
          strokeWidth={5}
          strokeLinejoin="round"
        />
      </svg>
    );
  }
  if (a.kind === "left") {
    return (
      <div
        style={{
          position: "absolute",
          left: a.x - 13,
          top: AXIS_Y - 13,
          width: 26,
          height: 26,
          boxSizing: "border-box",
          border: `5px solid ${color}`,
          backgroundColor: C.background,
          rotate: "45deg",
          scale,
        }}
      />
    );
  }
  return (
    <div
      style={{
        position: "absolute",
        left: a.x - 16,
        top: AXIS_Y - 16,
        width: 32,
        height: 32,
        borderRadius: 16,
        boxSizing: "border-box",
        border: `6px ${dashed ? "dotted" : "solid"} ${color}`,
        backgroundColor: filled && !dashed ? color : C.background,
        scale,
      }}
    />
  );
};

const ArrivalMarker: React.FC<{ arrival: PlacedArrival }> = ({
  arrival: a,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 14, stiffness: 160 } });
  const fade = interpolate(frame, [0.15 * fps, 0.7 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const color = colorOf(a);
  const below = a.side === "below";
  const labelTop = laneTop(a.lane, a.side, Boolean(a.note));
  const labelHeight = LABEL_HEIGHT + (a.note ? NOTE_HEIGHT : 0);
  const stemTop = below ? AXIS_Y : labelTop + labelHeight;
  const stemHeight = below
    ? labelTop - AXIS_Y
    : AXIS_Y - labelTop - labelHeight;

  return (
    <>
      {a.timeLate ? (
        <div
          style={{
            position: "absolute",
            left: a.x,
            top: AXIS_Y - 7,
            width: (a.xLate - a.x) * fade,
            height: 14,
            borderRadius: 7,
            backgroundColor: color,
            opacity: 0.55,
          }}
        />
      ) : null}
      {a.openEnded ? (
        // Lower bound only: an open, fading arrow, never an end point.
        <svg
          width={150}
          height={30}
          viewBox="0 0 150 30"
          style={{
            position: "absolute",
            left: a.x + 10,
            top: AXIS_Y - 15,
            opacity: fade,
          }}
        >
          <defs>
            <linearGradient id={`open-${a.order}`} x1="0" x2="1">
              <stop offset="0" stopColor={color} stopOpacity={0.9} />
              <stop offset="1" stopColor={color} stopOpacity={0} />
            </linearGradient>
          </defs>
          <rect
            x={0}
            y={11}
            width={150 * fade}
            height={8}
            rx={4}
            fill={`url(#open-${a.order})`}
          />
          <path
            d="M70 5 L82 15 L70 25"
            stroke={color}
            strokeWidth={4}
            fill="none"
            opacity={0.8}
          />
          <path
            d="M96 5 L108 15 L96 25"
            stroke={color}
            strokeWidth={4}
            fill="none"
            opacity={0.45}
          />
        </svg>
      ) : null}
      <div
        style={{
          position: "absolute",
          left: a.x - 1,
          top: below ? stemTop : stemTop + stemHeight * (1 - fade),
          width: 2,
          height: stemHeight * fade,
          backgroundColor: color,
          opacity: 0.7,
        }}
      />
      <Shape a={a} color={color} scale={pop} />
      <div
        style={{
          position: "absolute",
          left: a.alignRight ? a.x - a.width - 8 : a.x + 14,
          height: labelHeight,
          width: a.width,
          top: labelTop,
          textAlign: a.alignRight ? "right" : "left",
          opacity: fade,
          translate: `0px ${interpolate(fade, [0, 1], [below ? -16 : 16, 0])}px`,
        }}
      >
        <div
          style={{
            fontSize: 40,
            fontWeight: 600,
            whiteSpace: "nowrap",
            lineHeight: 1.15,
          }}
        >
          {a.name}
        </div>
        <div
          style={{
            fontSize: 32,
            color: C.muted,
            whiteSpace: "nowrap",
            lineHeight: 1.25,
          }}
        >
          {a.timeText}{" "}
          {a.offsetText ? (
            <span style={{ color, fontWeight: 600 }}>{a.offsetText}</span>
          ) : null}
        </div>
        {a.note ? (
          <div
            style={{
              fontSize: 26,
              color: C.muted,
              whiteSpace: "nowrap",
              lineHeight: 1.2,
            }}
          >
            {a.note}
          </div>
        ) : null}
      </div>
    </>
  );
};

// Cold-open device: a red band grows from the line to the marker while a big
// counter runs up to the gap, e.g. "+70 min".
const LateCounter: React.FC<{
  fromX: number;
  arrival: PlacedArrival;
  minutes: number;
}> = ({ fromX, arrival, minutes }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = interpolate(frame, [0, 1.6 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const shown = Math.round(minutes * t);
  const pulse = interpolate(
    frame,
    [1.6 * fps, 2.0 * fps, 2.6 * fps],
    [1, 1.08, 1],
    clamp,
  );
  return (
    <>
      <div
        style={{
          position: "absolute",
          left: fromX,
          top: AXIS_Y - 9,
          width: (arrival.x - fromX) * t,
          height: 18,
          backgroundColor: C.late,
          opacity: 0.8,
          borderRadius: 4,
        }}
      />
      <div
        style={{
          position: "absolute",
          left: fromX + 40,
          top: AXIS_Y - 330,
          opacity: interpolate(frame, [0, 0.3 * fps], [0, 1], clamp),
        }}
      >
        <div
          style={{
            fontSize: 150,
            fontWeight: 800,
            color: C.late,
            whiteSpace: "nowrap",
            fontVariantNumeric: "tabular-nums",
            scale: pulse,
            display: "inline-block",
            textShadow: `0 0 40px ${C.late}66`,
          }}
        >
          +{shown} min
        </div>
        <div style={{ fontSize: 34, color: C.muted, whiteSpace: "nowrap" }}>
          past the turnaround
        </div>
      </div>
    </>
  );
};

const GapSummary: React.FC<{
  arrival: PlacedArrival;
  turnaroundTime: string;
  text?: string;
}> = ({ arrival, turnaroundTime, text }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const fade = interpolate(frame, [0, 0.8 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const gap =
    toMinutes(arrival.timeLate ?? arrival.time) - toMinutes(turnaroundTime);
  if (!text && gap <= 0) return null;
  return (
    <div
      style={{
        position: "absolute",
        right: 160,
        top: 228,
        textAlign: "right",
        fontSize: 40,
        color: C.text,
        opacity: fade,
        translate: `0px ${interpolate(fade, [0, 1], [12, 0])}px`,
      }}
    >
      {text ? (
        <span
          style={{
            fontWeight: 600,
            borderBottom: `4px solid ${C.late}`,
            paddingBottom: 4,
          }}
        >
          {text}
        </span>
      ) : (
        <>
          Last arrival{" "}
          <span style={{ fontSize: 56, fontWeight: 800, color: C.late }}>
            {formatOffset(gap)}
          </span>{" "}
          past turnaround
        </>
      )}
    </div>
  );
};

const Legend: React.FC<{ lines: string[] }> = ({ lines }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <div
      style={{
        position: "absolute",
        left: PLOT_LEFT - 40,
        bottom: 150,
        fontSize: 24,
        lineHeight: 1.45,
        color: C.muted,
        opacity: interpolate(frame, [2.5 * fps, 3.3 * fps], [0, 1], clamp),
      }}
    >
      {lines.map((l) => (
        <div key={l}>{l}</div>
      ))}
    </div>
  );
};

const SourceNote: React.FC<{ text: string }> = ({ text }) => (
  <div
    style={{
      position: "absolute",
      left: PLOT_LEFT - 40,
      right: 160,
      bottom: 100,
      fontSize: 24,
      color: C.muted,
    }}
  >
    {text}
  </div>
);
