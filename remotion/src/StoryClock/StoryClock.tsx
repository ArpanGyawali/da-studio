import React from "react";
import {
  AbsoluteFill,
  interpolate,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { z } from "zod";
import { CardShell, Kicker, SourceLine } from "../brand/Atmosphere";
import {
  clamp,
  COLORS,
  DATA_FONT,
  DISPLAY_FONT,
  easeInOut,
  easeOut,
  SAFE,
} from "../brand/theme";

const clockTime = z
  .string()
  .regex(/^([01]\d|2[0-3]):[0-5]\d$/, "Use 24-hour HH:MM");

const toMin = (t: string) => {
  const [h, m] = t.split(":").map(Number);
  return h * 60 + m;
};

// 12-hour clock text for minutes since midnight (wraps past midnight).
export const clockText = (minutes: number) => {
  const m = ((Math.round(minutes) % 1440) + 1440) % 1440;
  const h = Math.floor(m / 60);
  const mm = m % 60;
  const h12 = h % 12 === 0 ? 12 : h % 12;
  return {
    hm: `${h12}:${mm < 10 ? "0" : ""}${mm}`,
    ampm: h < 12 ? "AM" : "PM",
  };
};

const offsetText = (minutes: number) => {
  const h = Math.floor(minutes / 60);
  const m = minutes % 60;
  if (h === 0) return `${m} min`;
  return m === 0 ? `${h}h` : `${h}h ${m < 10 ? "0" : ""}${m}m`;
};

// ---------------------------------------------------------------------------
// HUD: a small corner clock rendered on transparency (ProRes 4444 / PNG seq).
// ---------------------------------------------------------------------------

export const storyClockHudSchema = z.object({
  date: z.string(),
  // Date shown once the clock passes midnight (optional).
  nextDate: z.string().optional(),
  fromTime: clockTime,
  toTime: clockTime,
  // The clock runs between these two moments of the clip (seconds).
  tickStart: z.number().min(0),
  tickEnd: z.number().min(0),
  durationSeconds: z.number().min(1).max(120),
  // Location or caption under the time, e.g. "Summit" or "South Col".
  label: z.string(),
  // Shown instead of the final time when the source gives only a bound,
  // e.g. "AFTER 3 PM". The ticking then stops at `toTime` (the bound).
  endText: z.string().optional(),
  // When set, a red line counts how far past the turnaround the clock is.
  turnaroundTime: clockTime.optional(),
  turnaroundLabel: z.string().optional(),
  corner: z.enum(["top-left", "top-right", "bottom-left", "bottom-right"]),
  // Altitude readout next to the label, e.g. "8,848 m" (sourced heights only).
  altitude: z.string().optional(),
});

export type StoryClockHudProps = z.infer<typeof storyClockHudSchema>;

export const StoryClockHUD: React.FC<StoryClockHudProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const from = toMin(p.fromTime);
  let to = toMin(p.toTime);
  if (to < from) to += 1440; // crosses midnight
  const t = interpolate(
    frame,
    [p.tickStart * fps, Math.max(p.tickEnd, p.tickStart + 0.1) * fps],
    [0, 1],
    {
      ...clamp,
      easing: easeInOut,
    },
  );
  const now = from + Math.floor((to - from) * t);
  const done = t >= 1;
  const { hm, ampm } = clockText(now);
  const date = now >= 1440 && p.nextDate ? p.nextDate : p.date;
  const enter = interpolate(frame, [0, 0.6 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const exit = interpolate(
    frame,
    [durationInFrames - 0.5 * fps, durationInFrames - 1],
    [1, 0],
    clamp,
  );
  const ticking = t > 0 && t < 1;
  const colon = ticking || Math.floor(frame / (fps / 2)) % 2 === 0 ? 1 : 0.25;
  const past = p.turnaroundTime ? now - toMin(p.turnaroundTime) : 0;
  const right = p.corner.endsWith("right");
  const bottom = p.corner.startsWith("bottom");

  return (
    <AbsoluteFill>
      <div
        style={{
          position: "absolute",
          [right ? "right" : "left"]: SAFE.x + 20,
          [bottom ? "bottom" : "top"]: SAFE.y,
          padding: "18px 28px 18px 26px",
          borderLeft: right ? undefined : `5px solid ${COLORS.amber}`,
          borderRight: right ? `5px solid ${COLORS.amber}` : undefined,
          background:
            "linear-gradient(90deg, rgba(6,10,18,0.72), rgba(6,10,18,0.45))",
          borderRadius: 6,
          fontFamily: DATA_FONT,
          color: COLORS.ice,
          textAlign: right ? "right" : "left",
          opacity: enter * exit,
          translate: `${interpolate(enter, [0, 1], [right ? 30 : -30, 0])}px 0px`,
          textShadow: "0 2px 8px rgba(0,0,0,0.6)",
        }}
      >
        <div
          style={{
            fontSize: 24,
            fontWeight: 600,
            letterSpacing: 5,
            color: COLORS.iceDim,
          }}
        >
          {date}
        </div>
        <div
          style={{
            fontSize: 68,
            fontWeight: 300,
            lineHeight: 1.05,
            fontVariantNumeric: "tabular-nums",
          }}
        >
          {done && p.endText ? (
            <span style={{ fontWeight: 600, fontSize: 58 }}>{p.endText}</span>
          ) : (
            <>
              {hm.split(":")[0]}
              <span style={{ opacity: colon }}>:</span>
              {hm.split(":")[1]}
              <span style={{ fontSize: 34, fontWeight: 600, marginLeft: 10 }}>
                {ampm}
              </span>
            </>
          )}
        </div>
        <div
          style={{
            fontSize: 24,
            letterSpacing: 4,
            textTransform: "uppercase",
            color: COLORS.slate,
          }}
        >
          {p.label}
          {p.altitude ? (
            <span
              style={{
                color: COLORS.iceDim,
                marginLeft: 14,
                textTransform: "none",
              }}
            >
              {p.altitude}
            </span>
          ) : null}
        </div>
        {p.turnaroundTime && past > 0 ? (
          <div
            style={{
              fontSize: 24,
              fontWeight: 600,
              color: COLORS.red,
              marginTop: 4,
            }}
          >
            {done && p.endText ? "more than " : "+"}
            {offsetText(past)} past {p.turnaroundLabel ?? "turnaround"}
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Full-frame clock card (cold open): big digits, sweeping seconds ring.
// ---------------------------------------------------------------------------

export const clockCardSchema = z.object({
  date: z.string(),
  // The digits roll from `fromTime` to `time` in the first second.
  fromTime: clockTime,
  time: clockTime,
  hedge: z.string(),
  // Optional red line that lands after the clock settles.
  punchline: z.string().optional(),
  sourceNote: z.string(),
});

export type ClockCardProps = z.infer<typeof clockCardSchema>;

export const ClockCard: React.FC<ClockCardProps> = (p) => (
  <CardShell ridge>
    <ClockCardContent {...p} />
    <SourceLine text={p.sourceNote} />
  </CardShell>
);

const ClockCardContent: React.FC<ClockCardProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const from = toMin(p.fromTime);
  const to = toMin(p.time);
  const roll = interpolate(frame, [0.3 * fps, 1.4 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const { hm, ampm } = clockText(from + Math.round((to - from) * roll));
  // Seconds sweep: purely decorative, one revolution per minute.
  const sweep = (frame / fps) * 6;
  const R = 330;
  const enter = interpolate(frame, [0, 0.8 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  return (
    <AbsoluteFill
      style={{
        alignItems: "center",
        justifyContent: "center",
        fontFamily: DATA_FONT,
      }}
    >
      <svg
        width={760}
        height={760}
        viewBox="-380 -380 760 760"
        style={{ position: "absolute", opacity: 0.9 * enter }}
      >
        {new Array(60).fill(0).map((_, i) => {
          const a = (i / 60) * Math.PI * 2;
          const major = i % 5 === 0;
          const r1 = major ? R - 26 : R - 12;
          const lit = (sweep / 6) % 60 >= i;
          return (
            <line
              key={i}
              x1={Math.sin(a) * r1}
              y1={-Math.cos(a) * r1}
              x2={Math.sin(a) * R}
              y2={-Math.cos(a) * R}
              stroke={lit ? COLORS.amber : COLORS.slateDark}
              strokeWidth={major ? 5 : 3}
              opacity={lit ? 0.9 : 0.6}
            />
          );
        })}
        <circle
          cx={Math.sin((sweep * Math.PI) / 180) * (R + 22)}
          cy={-Math.cos((sweep * Math.PI) / 180) * (R + 22)}
          r={8}
          fill={COLORS.amber}
        />
      </svg>
      <div style={{ textAlign: "center", opacity: enter }}>
        <Kicker
          text={p.date}
          color={COLORS.iceDim}
          style={{ fontSize: 34, letterSpacing: 12 }}
        />
        <div
          style={{
            fontSize: 210,
            fontWeight: 300,
            color: COLORS.ice,
            lineHeight: 1,
            marginTop: 10,
            fontVariantNumeric: "tabular-nums",
            letterSpacing: -4,
          }}
        >
          {hm}
          <span style={{ fontSize: 80, fontWeight: 600, marginLeft: 18 }}>
            {ampm}
          </span>
        </div>
        <div
          style={{
            marginTop: 26,
            fontSize: 38,
            color: COLORS.amber,
            fontWeight: 600,
            opacity: interpolate(frame, [1.6 * fps, 2.3 * fps], [0, 1], clamp),
          }}
        >
          {p.hedge}
        </div>
        {p.punchline ? (
          <div
            style={{
              marginTop: 16,
              fontFamily: DISPLAY_FONT,
              fontVariantNumeric: "lining-nums",
              fontStyle: "italic",
              fontSize: 44,
              color: COLORS.red,
              opacity: interpolate(frame, [3.2 * fps, 4 * fps], [0, 1], clamp),
            }}
          >
            {p.punchline}
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};
