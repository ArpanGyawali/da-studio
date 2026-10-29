import React from "react";
import {
  AbsoluteFill,
  interpolate,
  random,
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
  easeOut,
  MARGIN,
} from "../brand/theme";

// A radio transmission: time stamp, speaker and the words, with animated
// waveform bars and flicker. "warm" drops the static for a private call.

export const radioCallSchema = z.object({
  tone: z.enum(["static", "warm"]),
  // e.g. "10 MAY 1996 · 2:30 PM" or "4:15 OR 4:31 PM"
  stamp: z.string(),
  // Small hedge under the stamp, e.g. "Reports differ".
  stampNote: z.string(),
  // Each line is revealed in turn. Wrap quoted words in “ ” in the prop itself.
  lines: z.array(z.string()).min(1).max(4),
  speaker: z.string(),
  // e.g. "might have been Hall" or "by radio to Base Camp"
  context: z.string(),
  sourceNote: z.string(),
  durationSeconds: z.number().min(3).max(30),
  // "none": transparent card over the episode's picture (scrim + vignette).
  background: z.enum(["night", "none"]).optional(),
  scrim: z.number().min(0).max(1).optional(),
});

export type RadioCallProps = z.infer<typeof radioCallSchema>;

export const RadioCall: React.FC<RadioCallProps> = (p) => (
  <CardShell
    snow={p.tone === "static" && p.background !== "none"}
    tint={p.tone === "warm" ? "#1E1A17" : undefined}
    background={p.background ?? "night"}
    scrim={p.scrim ?? 0.55}
  >
    {p.tone === "warm" ? <WarmGlow /> : <StaticFlicker />}
    <Waveform tone={p.tone} />
    <RadioContent {...p} />
    <SourceLine text={p.sourceNote} />
  </CardShell>
);

const WarmGlow: React.FC = () => (
  <AbsoluteFill
    style={{
      background:
        "radial-gradient(ellipse 60% 50% at 50% 55%, rgba(233,201,161,0.14) 0%, rgba(0,0,0,0) 70%)",
    }}
  />
);

const StaticFlicker: React.FC = () => {
  const frame = useCurrentFrame();
  const flick = random(`flick-${frame}`);
  const lineY = (frame * 37) % 1080;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill
        style={{
          backgroundColor: COLORS.ice,
          opacity: flick > 0.93 ? 0.035 : 0,
        }}
      />
      <div
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          top: lineY,
          height: 3,
          backgroundColor: COLORS.ice,
          opacity: 0.05,
        }}
      />
      <AbsoluteFill
        style={{
          background:
            "repeating-linear-gradient(0deg, rgba(255,255,255,0.025) 0px, rgba(255,255,255,0.025) 1px, rgba(0,0,0,0) 2px, rgba(0,0,0,0) 4px)",
        }}
      />
    </AbsoluteFill>
  );
};

// Bars driven by deterministic noise; a smooth envelope makes them "speak".
const Waveform: React.FC<{ tone: "static" | "warm" }> = ({ tone }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const n = 72;
  const warm = tone === "warm";
  const env =
    0.45 + 0.55 * Math.abs(Math.sin(frame / 7) * Math.sin(frame / 17 + 1));
  const enter = interpolate(frame, [0, 0.6 * fps], [0, 1], clamp);
  return (
    <div
      style={{
        position: "absolute",
        left: MARGIN,
        right: MARGIN,
        top: 300,
        height: 120,
        display: "flex",
        alignItems: "center",
        justifyContent: "space-between",
        opacity: (warm ? 0.35 : 0.6) * enter,
      }}
    >
      {new Array(n).fill(0).map((_, i) => {
        const center = 1 - Math.abs(i - n / 2) / (n / 2);
        const r = random(`bar-${i}-${Math.floor(frame / (warm ? 3 : 2))}`);
        const h = warm
          ? 6 + 30 * center * (0.6 + 0.4 * Math.sin(frame / 12 + i / 4))
          : 6 + 110 * center * env * r;
        return (
          <div
            key={i}
            style={{
              width: 9,
              height: h,
              borderRadius: 4,
              backgroundColor: warm
                ? COLORS.warm
                : i % 9 === 0
                  ? COLORS.amber
                  : COLORS.iceDim,
            }}
          />
        );
      })}
    </div>
  );
};

const RadioContent: React.FC<RadioCallProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const warm = p.tone === "warm";
  const start = 0.9;
  // Lines share the time between `start` and 2 s before the end.
  const span = Math.max(durationInFrames / fps - start - 2.2, 1);
  const per = span / p.lines.length;
  const blink = Math.floor(frame / 8) % 2 === 0;
  return (
    <AbsoluteFill style={{ fontFamily: DATA_FONT }}>
      <div
        style={{
          position: "absolute",
          left: MARGIN,
          right: MARGIN,
          top: 110,
          display: "flex",
          alignItems: "center",
          gap: 22,
        }}
      >
        {!warm ? (
          <div
            style={{
              width: 18,
              height: 18,
              borderRadius: 9,
              backgroundColor: COLORS.red,
              opacity: blink ? 1 : 0.25,
              boxShadow: `0 0 14px ${COLORS.red}`,
            }}
          />
        ) : null}
        <div>
          <Kicker
            text={p.stamp}
            color={warm ? COLORS.warm : COLORS.amber}
            style={{ fontSize: 34, letterSpacing: 6 }}
          />
          {p.stampNote ? (
            <div style={{ fontSize: 26, color: COLORS.slate, marginTop: 6 }}>
              {p.stampNote}
            </div>
          ) : null}
        </div>
      </div>
      <div
        style={{ position: "absolute", left: MARGIN, right: MARGIN, top: 470 }}
      >
        {p.lines.map((line, i) => {
          const s = (start + i * per) * fps;
          const chars = Math.floor(
            interpolate(
              frame,
              [s, s + Math.min(per * 0.7, 2.6) * fps],
              [0, line.length],
              clamp,
            ),
          );
          const o = interpolate(frame, [s, s + 0.3 * fps], [0, 1], clamp);
          // Static tone types the words like a transcript; warm fades them in.
          const shown = warm ? line : line.slice(0, chars);
          const jitter = !warm && random(`j-${frame}-${i}`) > 0.96 ? 2 : 0;
          return (
            <div
              key={line}
              style={{
                fontFamily: DISPLAY_FONT,
                fontVariantNumeric: "lining-nums",
                fontStyle: warm ? "italic" : "normal",
                fontWeight: warm ? 400 : 700,
                fontSize: p.lines.length > 2 ? 58 : 70,
                lineHeight: 1.18,
                color: warm ? "#F6E7D3" : COLORS.ice,
                marginBottom: 22,
                opacity: warm
                  ? interpolate(frame, [s, s + 1.2 * fps], [0, 1], {
                      ...clamp,
                      easing: easeOut,
                    })
                  : o,
                translate: `${jitter}px 0px`,
              }}
            >
              {shown}
              {!warm && chars < line.length && chars > 0 ? (
                <span style={{ color: COLORS.amber }}>▌</span>
              ) : null}
            </div>
          );
        })}
        <div
          style={{
            marginTop: 18,
            fontSize: 34,
            color: COLORS.iceDim,
            opacity: interpolate(
              frame,
              [(start + 0.6) * fps, (start + 1.4) * fps],
              [0, 1],
              clamp,
            ),
          }}
        >
          <span
            style={{ fontWeight: 600, color: warm ? COLORS.warm : COLORS.ice }}
          >
            {p.speaker}
          </span>
          {p.context ? (
            <span style={{ color: COLORS.slate }}> · {p.context}</span>
          ) : null}
        </div>
      </div>
    </AbsoluteFill>
  );
};
