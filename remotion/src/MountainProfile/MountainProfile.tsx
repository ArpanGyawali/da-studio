import React, { useMemo } from "react";
import {
  AbsoluteFill,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { CardShell, Kicker } from "../brand/Atmosphere";
import {
  clamp,
  COLORS,
  DATA_FONT,
  easeOut,
  SAFE,
} from "../brand/theme";
import type {
  MountainProfileProps,
  ProfileEvent,
  ProfilePerson,
} from "./schema";

export { mountainProfileSchema } from "./schema";

// Elevation-vs-time profile of summit day. x = time of day, y = place on the
// summit ridge. Dots sit only on sourced (time, place) points; movement between
// them, turning back and anything after a sourced hold are drawn soft/dashed.

const PLOT_LEFT = 330;
const PLOT_RIGHT = 1780;
const Y_TOP = 470; // level 1 (summit)
const Y_BOTTOM = 900; // level 0
const PLOT_TOP = 360;
const AXIS_Y = 925;

// Fading tail drawn after a "turn": direction cue only, never a position claim.
const TURN_TRAIL_MIN = 25;
const TURN_TRAIL_DROP = 0.3;
// How long a dashed trail continues after a sourced hold ends.
const AFTER_HOLD_MIN = 20;

const toMin = (t: string) => {
  const [h, m] = t.split(":").map(Number);
  return h * 60 + m;
};

const clockParts = (minutes: number) => {
  const m = Math.floor(minutes + 1e-6);
  const h24 = Math.floor(m / 60) % 24;
  const mm = m % 60;
  const h12 = h24 % 12 === 0 ? 12 : h24 % 12;
  return {
    hm: `${h12}:${String(mm).padStart(2, "0")}`,
    ampm: h24 < 12 ? "AM" : "PM",
  };
};

const hourLabel = (h: number) =>
  h === 12 ? "noon" : `${h % 12 === 0 ? 12 : h % 12} ${h < 12 ? "am" : "pm"}`;

type Pt = { t: number; x: number; y: number; ev: ProfileEvent };

export const MountainProfile: React.FC<MountainProfileProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();

  const axisFrom = toMin(p.axisFrom);
  const axisTo = Math.max(toMin(p.axisTo), axisFrom + 60);
  const X = (min: number) =>
    PLOT_LEFT +
    Math.min(Math.max((min - axisFrom) / (axisTo - axisFrom), 0), 1) *
      (PLOT_RIGHT - PLOT_LEFT);
  const Y = (level: number) => Y_BOTTOM - level * (Y_BOTTOM - Y_TOP);

  const levelOf = (ev: ProfileEvent) => {
    if (ev.at) {
      const w = p.waypoints.find((wp) => wp.id === ev.at);
      if (w) return w.level;
    }
    return ev.level ?? 0.5;
  };

  // Clock keys: (seconds, minutes). Linear between keys, eased into the hold.
  const keys = useMemo(() => {
    const startAt = p.startAt ?? 0.3;
    const holdFrom = Math.max(p.holdFrom ?? p.durationSeconds - 1.5, startAt + 0.1);
    const mid = (p.pace ?? [])
      .filter((k) => k.at > startAt && k.at < holdFrom)
      .sort((a, b) => a.at - b.at)
      .map((k) => ({ at: k.at, m: toMin(k.clock) }));
    return [
      { at: startAt, m: toMin(p.clockFrom) },
      ...mid,
      { at: holdFrom, m: toMin(p.clockTo) },
    ];
  }, [p.startAt, p.holdFrom, p.durationSeconds, p.pace, p.clockFrom, p.clockTo]);

  const clockAt = (sec: number) => {
    if (sec <= keys[0].at) return keys[0].m;
    const last = keys[keys.length - 1];
    if (sec >= last.at) return last.m;
    for (let i = 0; i < keys.length - 1; i++) {
      const a = keys[i];
      const b = keys[i + 1];
      if (sec <= b.at) {
        let f = (sec - a.at) / (b.at - a.at);
        if (i === keys.length - 2) f = easeOut(f);
        return a.m + (b.m - a.m) * f;
      }
    }
    return last.m;
  };

  // First frame at which the clock reaches `min` (for springs and pulses).
  const frames = useMemo(() => {
    const arr: number[] = [];
    for (let f = 0; f < durationInFrames; f++) arr.push(clockAt(f / fps));
    return arr;
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [keys, durationInFrames, fps]);
  const frameOf = (min: number) => {
    const i = frames.findIndex((m) => m >= min - 1e-6);
    return i === -1 ? Infinity : i;
  };

  const c = clockAt(frame / fps);
  const turn = toMin(p.turnaroundTime);
  const turnX = X(turn);
  const nowX = X(c);
  const pastTurn = c >= turn;
  const turnFrame = frameOf(turn);

  const intro = interpolate(frame, [0, 0.45 * fps], [0, 1], clamp);
  const crossPulse =
    turnFrame === Infinity || turnFrame === 0
      ? 0
      : interpolate(
          frame,
          [turnFrame, turnFrame + 4, turnFrame + 0.9 * fps],
          [0, 1, 0],
          clamp,
        );
  const clockRed = interpolate(frame, [turnFrame, turnFrame + 6], [0, 1], clamp);

  const hedgeAt = p.hedgeAt ?? 2;
  const hedgeIn = spring({
    frame: frame - hedgeAt * fps,
    fps,
    config: { damping: 18, stiffness: 140 },
  });

  const visible = (p.visible ?? p.people.map((pp) => pp.id)).filter(Boolean);
  const people = p.people.filter((pp) => visible.includes(pp.id));

  const hours: number[] = [];
  for (let h = Math.ceil(axisFrom / 60); h * 60 <= axisTo; h++) hours.push(h);

  const { hm, ampm } = clockParts(c);
  const gapAlpha = p.emphasiseGap
    ? 0.13 + 0.04 * Math.sin((frame / fps) * Math.PI * 1.2)
    : 0.06;

  // Ridge silhouette behind the plot: atmosphere only, not data. Its highest
  // point (y 472) touches the summit line (Y_TOP 470) and never rises above it.
  const ridge =
    "M0 1080 L0 930 L220 905 L420 860 L640 820 L820 770 L980 720 L1120 690 L1240 640 L1330 655 L1420 600 L1520 580 L1600 545 L1700 505 L1780 472 L1850 520 L1920 565 L1920 1080 Z";

  return (
    <CardShell snow>
      <AbsoluteFill style={{ opacity: intro }}>
        <svg
          width={1920}
          height={1080}
          viewBox="0 0 1920 1080"
          style={{ position: "absolute", inset: 0 }}
        >
          <defs>
            <linearGradient id="mpRidge" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stopColor="#22324E" stopOpacity={0.55} />
              <stop offset="1" stopColor={COLORS.night} stopOpacity={0} />
            </linearGradient>
            <filter id="mpSoft" x="-100%" y="-100%" width="300%" height="300%">
              <feGaussianBlur stdDeviation={7} />
            </filter>
            <filter id="mpBlur2" x="-100%" y="-100%" width="300%" height="300%">
              <feGaussianBlur stdDeviation={3} />
            </filter>
          </defs>

          <path d={ridge} fill="url(#mpRidge)" />
          <path
            d={ridge}
            fill="none"
            stroke={COLORS.slate}
            strokeOpacity={0.12}
            strokeWidth={2}
          />

          {/* Waypoint guide lines */}
          {p.waypoints.map((w) => (
            <line
              key={w.id}
              x1={PLOT_LEFT}
              x2={PLOT_RIGHT}
              y1={Y(w.level)}
              y2={Y(w.level)}
              stroke={w.level === 1 ? COLORS.iceDim : COLORS.slate}
              strokeOpacity={w.level === 1 ? 0.35 : 0.18}
              strokeWidth={w.level === 1 ? 2 : 1.5}
              strokeDasharray={w.level === 1 ? undefined : "4 10"}
            />
          ))}

          {/* Time axis */}
          <line
            x1={PLOT_LEFT}
            x2={PLOT_RIGHT}
            y1={AXIS_Y}
            y2={AXIS_Y}
            stroke={COLORS.slate}
            strokeOpacity={0.45}
            strokeWidth={2}
          />
          {hours.map((h) => (
            <line
              key={h}
              x1={X(h * 60)}
              x2={X(h * 60)}
              y1={AXIS_Y}
              y2={AXIS_Y + 14}
              stroke={COLORS.slate}
              strokeOpacity={0.6}
              strokeWidth={2}
            />
          ))}

          {/* Time past the turnaround */}
          {pastTurn ? (
            <rect
              x={turnX}
              y={PLOT_TOP}
              width={Math.max(nowX - turnX, 0)}
              height={AXIS_Y - PLOT_TOP}
              fill={COLORS.red}
              opacity={gapAlpha}
            />
          ) : null}

          {/* Playhead */}
          <line
            x1={nowX}
            x2={nowX}
            y1={PLOT_TOP}
            y2={AXIS_Y}
            stroke={COLORS.ice}
            strokeOpacity={0.28}
            strokeWidth={2}
          />

          {/* Turnaround line */}
          <line
            x1={turnX}
            x2={turnX}
            y1={PLOT_TOP}
            y2={AXIS_Y}
            stroke={COLORS.red}
            strokeWidth={14 + 16 * crossPulse}
            strokeOpacity={0.25 + 0.3 * crossPulse}
            filter="url(#mpSoft)"
          />
          <line
            x1={turnX}
            x2={turnX}
            y1={PLOT_TOP}
            y2={AXIS_Y}
            stroke={COLORS.red}
            strokeWidth={5}
          />

          {people.map((person) => (
            <PersonTrack
              key={person.id}
              person={person}
              c={c}
              X={X}
              Y={Y}
              levelOf={levelOf}
              frame={frame}
              fps={fps}
              frameOf={frameOf}
            />
          ))}
        </svg>

        {/* Waypoint names (left margin) */}
        {p.waypoints.map((w) => (
          <div
            key={w.id}
            style={{
              position: "absolute",
              right: 1920 - PLOT_LEFT + 22,
              top: Y(w.level) - (w.altitudeText ? 46 : 20),
              textAlign: "right",
              fontFamily: DATA_FONT,
              whiteSpace: "nowrap",
              lineHeight: 1.1,
            }}
          >
            <div
              style={{
                fontSize: w.level === 1 ? 34 : 28,
                fontWeight: w.level === 1 ? 800 : 400,
                letterSpacing: w.level === 1 ? 3 : 0.5,
                textTransform: w.level === 1 ? "uppercase" : undefined,
                color: w.level === 1 ? COLORS.ice : COLORS.slate,
              }}
            >
              {w.label}
            </div>
            {w.altitudeText ? (
              <div style={{ fontSize: 26, color: COLORS.iceDim, marginTop: 2 }}>
                {w.altitudeText}
              </div>
            ) : null}
          </div>
        ))}

        {/* Hour labels */}
        {hours.map((h) => {
          const isTurn = h * 60 === turn;
          return (
            <div
              key={h}
              style={{
                position: "absolute",
                left: X(h * 60) - 100,
                width: 200,
                top: AXIS_Y + 22,
                textAlign: "center",
                fontFamily: DATA_FONT,
                fontSize: 30,
                fontWeight: isTurn ? 800 : 400,
                color: isTurn ? COLORS.red : COLORS.iceDim,
              }}
            >
              {hourLabel(h)}
            </div>
          );
        })}

        {/* Turnaround label + mandatory hedge tag */}
        <div
          style={{
            position: "absolute",
            left: turnX - 300,
            width: 600,
            top: 238,
            textAlign: "center",
            fontFamily: DATA_FONT,
          }}
        >
          <div
            style={{
              fontSize: 38,
              fontWeight: 800,
              letterSpacing: 6,
              color: COLORS.red,
              textShadow: `0 0 ${18 + 24 * crossPulse}px rgba(229,83,75,${0.55 + 0.4 * crossPulse})`,
            }}
          >
            {p.turnaroundLabel.toUpperCase()} {hourLabel(turn / 60).toUpperCase()}
          </div>
          <div
            style={{
              display: "inline-block",
              marginTop: 10,
              padding: "4px 18px",
              borderRadius: 30,
              border: `2px solid ${COLORS.amber}`,
              color: COLORS.amber,
              fontSize: 28,
              fontWeight: 600,
              backgroundColor: "rgba(6,10,18,0.75)",
              opacity: interpolate(hedgeIn, [0, 1], [0, 1], clamp),
              transform: `translateY(${interpolate(hedgeIn, [0, 1], [12, 0])}px)`,
            }}
          >
            {p.turnaroundHedge}
          </div>
        </div>

        {/* Labels */}
        {people.map((person) => (
          <PersonLabel
            key={person.id}
            person={person}
            c={c}
            X={X}
            Y={Y}
            levelOf={levelOf}
            frame={frame}
            fps={fps}
            frameOf={frameOf}
          />
        ))}

        {/* Kicker */}
        <div style={{ position: "absolute", left: SAFE.x + 80, top: SAFE.y + 20 }}>
          <Kicker text={p.kicker} />
        </div>

        {/* The big clock */}
        <div
          style={{
            position: "absolute",
            right: SAFE.x + 60,
            top: SAFE.y - 10,
            fontFamily: DATA_FONT,
            fontWeight: 800,
            fontVariantNumeric: "tabular-nums",
            color: interpolateColor(clockRed),
            textShadow: `0 0 30px rgba(229,83,75,${0.35 * clockRed})`,
            display: "flex",
            alignItems: "baseline",
            gap: 14,
            lineHeight: 1,
          }}
        >
          <span style={{ fontSize: 160, letterSpacing: -2 }}>{hm}</span>
          <span style={{ fontSize: 56, fontWeight: 600 }}>{ampm}</span>
        </div>
      </AbsoluteFill>
    </CardShell>
  );
};

// Ice -> red as the clock passes the turnaround.
const interpolateColor = (t: number) => {
  const a = [0xea, 0xf1, 0xf7];
  const b = [0xe5, 0x53, 0x4b];
  const m = a.map((v, i) => Math.round(v + (b[i] - v) * t));
  return `rgb(${m[0]},${m[1]},${m[2]})`;
};

type TrackProps = {
  person: ProfilePerson;
  c: number;
  X: (m: number) => number;
  Y: (l: number) => number;
  levelOf: (ev: ProfileEvent) => number;
  frame: number;
  fps: number;
  frameOf: (m: number) => number;
};

const pointsOf = (
  person: ProfilePerson,
  X: TrackProps["X"],
  Y: TrackProps["Y"],
  levelOf: TrackProps["levelOf"],
): Pt[] =>
  [...person.events]
    .sort((a, b) => toMin(a.time) - toMin(b.time))
    .map((ev) => ({ t: toMin(ev.time), x: X(toMin(ev.time)), y: Y(levelOf(ev)), ev }));

// Index of the latest event reached at clock c (-1 if none).
const latestIndex = (pts: Pt[], c: number) => {
  let idx = -1;
  pts.forEach((pt, i) => {
    if (c >= pt.t - 1e-6) idx = i;
  });
  return idx;
};

const PersonTrack: React.FC<TrackProps> = ({
  person,
  c,
  X,
  Y,
  levelOf,
  frame,
  fps,
  frameOf,
}) => {
  const pts = pointsOf(person, X, Y, levelOf);
  const li = latestIndex(pts, c);
  if (li === -1) return null;
  const col = person.color;
  const first = pts[0];
  const appear = spring({
    frame: frame - frameOf(first.t),
    fps,
    config: { damping: 14, stiffness: 160 },
  });

  const parts: React.ReactNode[] = [];

  // Soft ranges where two sources disagree on the time.
  pts.forEach((pt, i) => {
    if (i > li || !pt.ev.timeLate) return;
    const x2 = X(Math.min(toMin(pt.ev.timeLate), Math.max(c, pt.t)));
    parts.push(
      <line
        key={`range${i}`}
        x1={pt.x}
        x2={Math.max(x2, pt.x + 1)}
        y1={pt.y}
        y2={pt.y}
        stroke={col}
        strokeWidth={22}
        strokeLinecap="round"
        strokeOpacity={0.3}
        filter="url(#mpBlur2)"
      />,
    );
  });

  // Faint approach tail under the first point: "came up from below", no position.
  if (first.ev.kind !== "turn") {
    {
      parts.push(
        <line
          key="approach"
          x1={first.x - 50}
          y1={first.y + 70}
          x2={first.x}
          y2={first.y}
          stroke={col}
          strokeWidth={3}
          strokeDasharray="2 10"
          strokeLinecap="round"
          strokeOpacity={0.35 * appear}
        />,
      );
    }
  }

  // Between sourced points: dashed, soft.
  let dot: { x: number; y: number; soft: boolean; alpha: number } = {
    x: pts[li].x,
    y: pts[li].y,
    soft: !!pts[li].ev.softPlace,
    alpha: 1,
  };
  for (let i = 0; i < pts.length - 1; i++) {
    const a = pts[i];
    const b = pts[i + 1];
    if (c <= a.t) break;
    const f = Math.min((c - a.t) / (b.t - a.t), 1);
    const x = a.x + (b.x - a.x) * f;
    const y = a.y + (b.y - a.y) * f;
    parts.push(
      <line
        key={`seg${i}`}
        x1={a.x}
        y1={a.y}
        x2={x}
        y2={y}
        stroke={col}
        strokeWidth={4}
        strokeDasharray="3 12"
        strokeLinecap="round"
        strokeOpacity={0.75}
      />,
    );
    if (f < 1) dot = { x, y, soft: true, alpha: 1 };
  }

  const last = pts[pts.length - 1];
  if (li === pts.length - 1) {
    if (last.ev.kind === "turn") {
      // Going down: a short fading tail, direction only.
      const f = Math.min((c - last.t) / TURN_TRAIL_MIN, 1);
      const ex = X(last.t + TURN_TRAIL_MIN * f);
      const ey = last.y + (Y(0) - Y(TURN_TRAIL_DROP)) * f;
      const fade = interpolate(f, [0, 1], [1, 0]);
      const trailFade = interpolate(f, [0, 1], [1, 0.35]);
      parts.push(
        <line
          key="down"
          x1={last.x}
          y1={last.y}
          x2={ex}
          y2={ey}
          stroke={col}
          strokeWidth={4}
          strokeDasharray="3 12"
          strokeLinecap="round"
          strokeOpacity={0.7 * trailFade}
        />,
      );
      dot = { x: ex, y: ey, soft: true, alpha: fade };
      // Keep a mark at the turn point: solid if the place is sourced, soft if not.
      if (last.ev.softPlace) {
        parts.push(
          <circle
            key="turnmark"
            cx={last.x}
            cy={last.y}
            r={16}
            fill={col}
            opacity={0.7 * appear}
            filter="url(#mpBlur2)"
          />,
        );
      } else {
        parts.push(
          <circle
            key="turnmark"
            cx={last.x}
            cy={last.y}
            r={9}
            fill={col}
            opacity={0.9 * appear}
          />,
        );
      }
    } else if (person.holdUntil) {
      const hold = toMin(person.holdUntil);
      const hx = X(Math.min(c, hold));
      parts.push(
        <line
          key="holdglow"
          x1={last.x}
          y1={last.y}
          x2={hx}
          y2={last.y}
          stroke={col}
          strokeWidth={18}
          strokeOpacity={0.45}
          filter="url(#mpSoft)"
        />,
        <line
          key="hold"
          x1={last.x}
          y1={last.y}
          x2={hx}
          y2={last.y}
          stroke={col}
          strokeWidth={7}
          strokeLinecap="round"
        />,
      );
      dot = { x: hx, y: last.y, soft: false, alpha: 1 };
      if (c > hold) {
        const f = Math.min((c - hold) / AFTER_HOLD_MIN, 1);
        parts.push(
          <line
            key="afterhold"
            x1={hx}
            y1={last.y}
            x2={X(hold + AFTER_HOLD_MIN * f)}
            y2={last.y}
            stroke={col}
            strokeWidth={4}
            strokeDasharray="3 12"
            strokeLinecap="round"
            strokeOpacity={0.7 * (1 - 0.6 * f)}
          />,
        );
      }
    }
  }

  // Arrival pulses on every sourced point reached.
  pts.forEach((pt, i) => {
    if (i > li || pt.ev.softPlace) return;
    const f0 = frameOf(pt.t);
    if (f0 === 0) return;
    const k = interpolate(frame, [f0, f0 + 0.9 * fps], [0, 1], clamp);
    if (k <= 0 || k >= 1) return;
    parts.push(
      <circle
        key={`pulse${i}`}
        cx={pt.x}
        cy={pt.y}
        r={14 + 60 * k}
        fill="none"
        stroke={col}
        strokeWidth={4}
        strokeOpacity={0.8 * (1 - k)}
      />,
    );
  });

  return (
    <g opacity={appear}>
      {parts}
      {dot.soft ? (
        <g opacity={dot.alpha}>
          <circle cx={dot.x} cy={dot.y} r={24} fill={col} opacity={0.45} filter="url(#mpSoft)" />
          <circle cx={dot.x} cy={dot.y} r={11} fill={col} opacity={0.55} filter="url(#mpBlur2)" />
        </g>
      ) : (
        <g>
          <circle cx={dot.x} cy={dot.y} r={30} fill={col} opacity={0.4} filter="url(#mpSoft)" />
          <circle cx={dot.x} cy={dot.y} r={14} fill={col} />
          <circle cx={dot.x} cy={dot.y} r={5} fill={COLORS.night} opacity={0.35} />
        </g>
      )}
    </g>
  );
};

const PersonLabel: React.FC<TrackProps> = ({
  person,
  c,
  X,
  Y,
  levelOf,
  frame,
  fps,
  frameOf,
}) => {
  const pts = pointsOf(person, X, Y, levelOf);
  const li = latestIndex(pts, c);
  if (li === -1) return null;
  const pt = pts[li];
  const appear = spring({
    frame: frame - frameOf(pt.t),
    fps,
    config: { damping: 16, stiffness: 150 },
  });
  const side = person.labelSide ?? "above";
  const alignLeft = person.labelAlign === "left";
  const gap = 26;

  const holdOn =
    person.holdLabel && person.holdLabelFrom && c >= toMin(person.holdLabelFrom);
  const holdIn = holdOn
    ? spring({
        frame: frame - frameOf(toMin(person.holdLabelFrom ?? "00:00")),
        fps,
        config: { damping: 18, stiffness: 120 },
      })
    : 0;
  const holdEnd = person.holdUntil ? X(toMin(person.holdUntil)) : pt.x;

  const effSide = pt.ev.labelSide ?? side;

  return (
    <>
      <div
        style={{
          position: "absolute",
          ...(alignLeft
            ? { right: 1920 - pt.x + 12, textAlign: "right" as const }
            : { left: pt.x + 12 }),
          ...(effSide === "above"
            ? { bottom: 1080 - pt.y + gap }
            : { top: pt.y + gap }),
          fontFamily: DATA_FONT,
          whiteSpace: "pre-line",
          lineHeight: 1.12,
          opacity: appear,
          transform: `translateY(${interpolate(appear, [0, 1], [effSide === "above" ? 10 : -10, 0])}px)`,
          textShadow: "0 2px 12px rgba(0,0,0,0.85)",
        }}
      >
        <div style={{ fontSize: 34, fontWeight: 700, color: COLORS.ice }}>
          {person.name}
        </div>
        <div
          style={{
            fontSize: 30,
            fontWeight: 600,
            color: person.color,
            marginTop: 2,
          }}
        >
          {pt.ev.label}
        </div>
      </div>
      {holdOn ? (
        <div
          style={{
            position: "absolute",
            left: (pt.x + holdEnd) / 2 - 400,
            width: 800,
            top: pt.y - 172,
            textAlign: "center",
            fontFamily: DATA_FONT,
            fontSize: 40,
            fontWeight: 800,
            color: person.color,
            opacity: holdIn,
            transform: `scale(${interpolate(holdIn, [0, 1], [0.92, 1])})`,
            textShadow: `0 0 22px rgba(242,163,58,0.45), 0 2px 12px rgba(0,0,0,0.9)`,
          }}
        >
          {person.holdLabel}
        </div>
      ) : null}
    </>
  );
};
