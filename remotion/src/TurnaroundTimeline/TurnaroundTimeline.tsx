import { loadFont } from "@remotion/google-fonts/Inter";
import React from "react";
import {
  AbsoluteFill,
  Easing,
  interpolate,
  Sequence,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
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
  MAX_LANES,
  placeArrivals,
  PLOT_LEFT,
  PLOT_RIGHT,
  toMinutes,
  type PlacedArrival,
} from "./layout";
import type { TurnaroundTimelineProps } from "./schema";

const { fontFamily } = loadFont("normal", { weights: ["400", "600", "800"], subsets: ["latin"] });

const COLORS = {
  background: "#0E1116",
  text: "#F0F3F6",
  muted: "#9AA4AF",
  axis: "#5C6670",
  turnaround: "#F2A33A",
  onTime: "#6CB6FF",
  late: "#E5534B",
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const easeOut = Easing.bezier(0.16, 1, 0.3, 1);

export const TurnaroundTimeline: React.FC<TurnaroundTimelineProps> = (props) => {
  const { fps } = useVideoConfig();
  const scale = makeScale(props.dayStart, props.dayEnd);
  const turnaroundX = scale(props.turnaroundTime);
  const placed = placeArrivals(props.arrivals, scale, props.turnaroundTime, props.clock);
  const last = placed.reduce((a, b) =>
    toMinutes(b.timeLate ?? b.time) > toMinutes(a.timeLate ?? a.time) ? b : a,
  );

  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.background, fontFamily, color: COLORS.text }}>
      <Header title={props.title} subtitle={props.subtitle} />
      <Axis ticks={hourTicks(props.dayStart, props.dayEnd)} scale={scale} clock={props.clock} />
      <Sequence from={Math.round(1.8 * fps)} name="Turnaround" layout="none">
        <TurnaroundLine
          x={turnaroundX}
          label={props.turnaroundLabel}
          time={formatClock(props.turnaroundTime, props.clock)}
        />
      </Sequence>
      {placed.map((a) => (
        <Sequence
          key={`${a.name}-${a.time}`}
          from={Math.round((INTRO_SECONDS + a.order * ARRIVAL_STEP_SECONDS) * fps)}
          name={a.name}
          layout="none"
        >
          <ArrivalMarker arrival={a} />
        </Sequence>
      ))}
      {props.showGapSummary ? (
        <Sequence
          from={Math.round((INTRO_SECONDS + placed.length * ARRIVAL_STEP_SECONDS + 0.4) * fps)}
          name="Gap summary"
          layout="none"
        >
          <GapSummary arrival={last} turnaroundTime={props.turnaroundTime} />
        </Sequence>
      ) : null}
      {props.sourceNote ? <SourceNote text={props.sourceNote} /> : null}
    </AbsoluteFill>
  );
};

const Header: React.FC<{ title: string; subtitle: string }> = ({ title, subtitle }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const opacity = interpolate(frame, [0, 0.8 * fps], [0, 1], { ...clamp, easing: easeOut });
  return (
    <div style={{ position: "absolute", left: PLOT_LEFT, top: 80, right: 200, opacity }}>
      <div style={{ fontSize: 84, fontWeight: 800, lineHeight: 1.05 }}>{title}</div>
      <div style={{ fontSize: 44, color: COLORS.muted, marginTop: 16 }}>{subtitle}</div>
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
  const drawn = interpolate(frame, [0.4 * fps, 1.8 * fps], [0, 1], { ...clamp, easing: easeOut });
  return (
    <>
      <div
        style={{
          position: "absolute",
          left: PLOT_LEFT,
          top: AXIS_Y - 2,
          width: (PLOT_RIGHT - PLOT_LEFT) * drawn,
          height: 4,
          backgroundColor: COLORS.axis,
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
              top: AXIS_Y + 14,
              textAlign: "center",
              fontSize: 36,
              color: COLORS.muted,
              opacity: visible ? 1 : 0,
            }}
          >
            <div style={{ width: 2, height: 16, margin: "0 auto 10px", backgroundColor: COLORS.axis }} />
            {formatClock(t, clock)}
          </div>
        );
      })}
    </>
  );
};

const TurnaroundLine: React.FC<{ x: number; label: string; time: string }> = ({ x, label, time }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const grow = interpolate(frame, [0, 0.9 * fps], [0, 1], { ...clamp, easing: easeOut });
  const zone = interpolate(frame, [0.5 * fps, 1.4 * fps], [0, 1], clamp);
  const top = laneTop(MAX_LANES - 1) - 20;
  return (
    <>
      {/* Everything right of the line happened after the agreed turnaround. */}
      <div
        style={{
          position: "absolute",
          left: x,
          top,
          width: PLOT_RIGHT - x,
          height: AXIS_Y - top,
          background: `linear-gradient(90deg, ${COLORS.late}33, ${COLORS.late}0D)`,
          opacity: zone,
        }}
      />
      <div
        style={{
          position: "absolute",
          left: x - 3,
          top: AXIS_Y - (AXIS_Y - top) * grow,
          width: 6,
          height: (AXIS_Y - top) * grow + 40,
          backgroundColor: COLORS.turnaround,
        }}
      />
      <div
        style={{
          position: "absolute",
          left: x - 616,
          width: 600,
          top: AXIS_Y + 100,
          textAlign: "right",
          opacity: grow,
          color: COLORS.turnaround,
        }}
      >
        <div style={{ fontSize: 44, fontWeight: 800 }}>{label}</div>
        <div style={{ fontSize: 36, fontWeight: 600 }}>{time}</div>
      </div>
    </>
  );
};

const ArrivalMarker: React.FC<{ arrival: PlacedArrival }> = ({ arrival: a }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 14, stiffness: 160 } });
  const fade = interpolate(frame, [0.15 * fps, 0.7 * fps], [0, 1], { ...clamp, easing: easeOut });

  const color = a.isLate ? COLORS.late : COLORS.onTime;
  const labelTop = laneTop(a.lane);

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
      <div
        style={{
          position: "absolute",
          left: a.x - 1,
          top: labelTop + LABEL_HEIGHT,
          width: 2,
          height: (AXIS_Y - labelTop - LABEL_HEIGHT) * fade,
          backgroundColor: color,
          opacity: 0.7,
        }}
      />
      {/* Filled dot = after turnaround, ring = before: readable without colour. */}
      <div
        style={{
          position: "absolute",
          left: a.x - 16,
          top: AXIS_Y - 16,
          width: 32,
          height: 32,
          borderRadius: 16,
          boxSizing: "border-box",
          border: `6px solid ${color}`,
          backgroundColor: a.isLate ? color : COLORS.background,
          scale: pop,
        }}
      />
      <div
        style={{
          position: "absolute",
          left: a.alignRight ? a.x - a.width - 8 : a.x + 14,
          height: LABEL_HEIGHT,
          width: a.width,
          top: labelTop,
          textAlign: a.alignRight ? "right" : "left",
          opacity: fade,
          translate: `0px ${interpolate(fade, [0, 1], [16, 0])}px`,
        }}
      >
        <div style={{ fontSize: 44, fontWeight: 600, whiteSpace: "nowrap" }}>{a.name}</div>
        <div style={{ fontSize: 34, color: COLORS.muted, whiteSpace: "nowrap" }}>
          {a.timeText} <span style={{ color, fontWeight: 600 }}>{a.offsetText}</span>
        </div>
      </div>
    </>
  );
};

const GapSummary: React.FC<{ arrival: PlacedArrival; turnaroundTime: string }> = ({
  arrival,
  turnaroundTime,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const fade = interpolate(frame, [0, 0.8 * fps], [0, 1], { ...clamp, easing: easeOut });
  const gap = toMinutes(arrival.timeLate ?? arrival.time) - toMinutes(turnaroundTime);
  if (gap <= 0) return null;
  return (
    <div
      style={{
        position: "absolute",
        right: 200,
        top: AXIS_Y + 100,
        textAlign: "right",
        fontSize: 44,
        color: COLORS.muted,
        opacity: fade,
      }}
    >
      Last arrival{" "}
      <span style={{ fontSize: 64, fontWeight: 800, color: COLORS.late }}>{formatOffset(gap)}</span>
      <br />
      past turnaround
    </div>
  );
};

const SourceNote: React.FC<{ text: string }> = ({ text }) => (
  <div
    style={{
      position: "absolute",
      left: PLOT_LEFT,
      bottom: 40,
      fontSize: 28,
      color: COLORS.muted,
    }}
  >
    {text}
  </div>
);
