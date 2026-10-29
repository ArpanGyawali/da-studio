import React from "react";
import {
  AbsoluteFill,
  interpolate,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { z } from "zod";
import { CardShell, Kicker, SourceLine, useClean } from "../brand/Atmosphere";
import {
  clamp,
  COLORS,
  DATA_FONT,
  DISPLAY_FONT,
  easeOut,
} from "../brand/theme";

// Educational only: staging and physiology wording from the cited review.
// No temperatures are attached to stages, no treatment, drugs or doses.

const stage = z.object({
  numeral: z.string(),
  // Empty when the source wording is not on file; then only the numeral shows.
  description: z.string(),
  highlight: z.boolean(),
});

export const hypothermiaStagesSchema = z.object({
  kicker: z.string(),
  title: z.string(),
  stages: z.array(stage).length(4),
  disclaimer: z.string(),
  sourceNote: z.string(),
  durationSeconds: z.number().min(4).max(30),
});

export type HypothermiaStagesProps = z.infer<typeof hypothermiaStagesSchema>;

export const HypothermiaStages: React.FC<HypothermiaStagesProps> = (p) => (
  <CardShell snow>
    <StagesContent {...p} />
    <SourceLine text={p.sourceNote} />
  </CardShell>
);

const BAND_COLORS = ["#6E8FB3", "#4F79AA", "#3567A6", "#1D4F95"];

const StagesContent: React.FC<HypothermiaStagesProps> = (p) => {
  const clean = useClean();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const tubeTop = 300;
  const tubeH = 560;
  const bandH = tubeH / 4;
  // The "mercury" drains from the top band to the bottom one.
  const level = interpolate(frame, [0.6 * fps, 4.2 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  return (
    <AbsoluteFill style={{ fontFamily: DATA_FONT }}>
      <div style={{ position: "absolute", left: 160, top: 100, right: 160 }}>
        <Kicker text={p.kicker} />
        <div
          style={{
            fontFamily: DISPLAY_FONT,
            fontVariantNumeric: "lining-nums",
            fontWeight: 700,
            fontSize: 60,
            color: COLORS.ice,
            marginTop: 10,
          }}
        >
          {p.title}
        </div>
      </div>
      {/* Thermometer */}
      <div
        style={{
          position: "absolute",
          left: 300,
          top: tubeTop - 20,
          width: 110,
          height: tubeH + 40,
          borderRadius: 55,
          border: `4px solid ${COLORS.slate}`,
          boxSizing: "border-box",
        }}
      />
      {p.stages.map((s, i) => {
        const on = level * 4 > i;
        return (
          <div
            key={s.numeral}
            style={{
              position: "absolute",
              left: 318,
              top: tubeTop + i * bandH + 4,
              width: 74,
              height: bandH - 8,
              borderRadius: 18,
              backgroundColor: BAND_COLORS[i],
              opacity: on ? 1 : 0.15,
              boxShadow:
                s.highlight && on ? `0 0 30px ${COLORS.cold}` : undefined,
            }}
          />
        );
      })}
      <div
        style={{
          position: "absolute",
          left: 300,
          top: tubeTop - 70,
          width: 110,
          textAlign: "center",
          fontSize: 24,
          color: COLORS.slate,
          letterSpacing: 3,
        }}
      >
        WARMER
      </div>
      <div
        style={{
          position: "absolute",
          left: 300,
          top: tubeTop + tubeH + 34,
          width: 110,
          textAlign: "center",
          fontSize: 24,
          color: COLORS.slate,
          letterSpacing: 3,
        }}
      >
        COLDER
      </div>
      {p.stages.map((s, i) => {
        const at = (0.6 + i * 0.9) * fps;
        const o = interpolate(frame, [at, at + 0.7 * fps], [0, 1], {
          ...clamp,
          easing: easeOut,
        });
        const dim = s.highlight ? 1 : 0.55;
        return (
          <div
            key={`${s.numeral}-label`}
            style={{
              position: "absolute",
              left: 470,
              top: tubeTop + i * bandH + bandH / 2 - 44,
              right: 160,
              height: 88,
              display: "flex",
              alignItems: "center",
              gap: 30,
              opacity: o * (s.highlight ? 1 : 0.85),
              translate: `${interpolate(o, [0, 1], [24, 0])}px 0px`,
            }}
          >
            <div
              style={{
                width: 70,
                height: 4,
                backgroundColor: s.highlight ? COLORS.cold : COLORS.slateDark,
              }}
            />
            <div
              style={{
                fontFamily: DISPLAY_FONT,
                fontVariantNumeric: "lining-nums",
                fontWeight: 700,
                fontSize: 64,
                color: s.highlight ? COLORS.ice : COLORS.slate,
                width: 120,
              }}
            >
              {s.numeral}
            </div>
            <div
              style={{
                fontSize: s.highlight ? 44 : 34,
                fontWeight: s.highlight ? 600 : 400,
                color: COLORS.ice,
                opacity: dim,
                lineHeight: 1.2,
              }}
            >
              {s.description}
            </div>
          </div>
        );
      })}
      <div
        style={{
          position: "absolute",
          right: 160,
          top: 160,
          fontSize: 24,
          color: COLORS.slate,
          textAlign: "right",
          maxWidth: 560,
        }}
      >
        {clean ? null : p.disclaimer}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Heartbeat: an ECG-style trace whose beats space out to half the rate.
// ---------------------------------------------------------------------------

export const heartRateSchema = z.object({
  kicker: z.string(),
  title: z.string(),
  // Big figure exactly as sourced, e.g. "~50%".
  figure: z.string(),
  figureLabel: z.string(),
  notes: z.array(z.string()).max(3),
  disclaimer: z.string(),
  sourceNote: z.string(),
  durationSeconds: z.number().min(4).max(30),
});

export type HeartRateProps = z.infer<typeof heartRateSchema>;

export const HeartRate: React.FC<HeartRateProps> = (p) => (
  <CardShell snow={false}>
    <HeartContent {...p} />
    <SourceLine text={p.sourceNote} />
  </CardShell>
);

// One beat shape (P-QRS-T), 0..1 in x.
const beat = (u: number) => {
  if (u < 0.1) return Math.sin((u / 0.1) * Math.PI) * 0.12;
  if (u < 0.16) return 0;
  if (u < 0.19) return -0.15 * ((u - 0.16) / 0.03);
  if (u < 0.23) return -0.15 + 1.15 * ((u - 0.19) / 0.04);
  if (u < 0.27) return 1 - 1.35 * ((u - 0.23) / 0.04);
  if (u < 0.3) return -0.35 + 0.35 * ((u - 0.27) / 0.03);
  if (u < 0.42) return 0;
  if (u < 0.58) return Math.sin(((u - 0.42) / 0.16) * Math.PI) * 0.22;
  return 0;
};

const HeartContent: React.FC<HeartRateProps> = (p) => {
  const clean = useClean();
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const W = 1600;
  const x0 = 160;
  const yMid = 560;
  const amp = 150;
  // Beats are laid out once along the trace, their spacing doubling, then the
  // trace scrolls past: new (slower) beats enter from the right.
  const speed = 9;
  const scroll = frame * speed;
  const s0 = 1.5 * fps * speed + W;
  const s1 = (durationInFrames - 2 * fps) * speed + W;
  const beats: number[] = [];
  for (let b = -260; b < durationInFrames * speed + W + 600; ) {
    beats.push(b);
    const slowAt = interpolate(b, [s0, s1], [0, 1], clamp);
    b += 260 * (1 + slowAt);
  }
  const pts: string[] = [];
  let k = 0;
  for (let x = 0; x <= W; x += 4) {
    const s = x + scroll;
    while (k < beats.length - 1 && beats[k + 1] <= s) k++;
    const u = (s - beats[k]) / 260;
    const y = yMid - beat(u) * amp;
    pts.push(`${x === 0 ? "M" : "L"}${x0 + x} ${y.toFixed(1)}`);
  }
  const figureO = interpolate(
    frame,
    [durationInFrames - 3.2 * fps, durationInFrames - 2.4 * fps],
    [0, 1],
    clamp,
  );
  return (
    <AbsoluteFill style={{ fontFamily: DATA_FONT }}>
      <div style={{ position: "absolute", left: 160, top: 100, right: 160 }}>
        <Kicker text={p.kicker} />
        <div
          style={{
            fontFamily: DISPLAY_FONT,
            fontVariantNumeric: "lining-nums",
            fontWeight: 700,
            fontSize: 60,
            color: COLORS.ice,
            marginTop: 10,
          }}
        >
          {p.title}
        </div>
      </div>
      <svg
        width={1920}
        height={1080}
        style={{ position: "absolute", left: 0, top: 0 }}
      >
        <defs>
          <linearGradient id="ecgFade" x1="0" x2="1">
            <stop offset="0" stopColor={COLORS.red} stopOpacity={0} />
            <stop offset="0.15" stopColor={COLORS.red} stopOpacity={1} />
            <stop offset="0.85" stopColor={COLORS.red} stopOpacity={1} />
            <stop offset="1" stopColor={COLORS.red} stopOpacity={0} />
          </linearGradient>
        </defs>
        {new Array(9).fill(0).map((_, i) => (
          <line
            key={i}
            x1={x0}
            x2={x0 + W}
            y1={yMid - 200 + i * 50}
            y2={yMid - 200 + i * 50}
            stroke={COLORS.slateDark}
            strokeWidth={1}
            opacity={0.4}
          />
        ))}
        <path
          d={pts.join(" ")}
          fill="none"
          stroke="url(#ecgFade)"
          strokeWidth={5}
          strokeLinejoin="round"
        />
      </svg>
      <div
        style={{
          position: "absolute",
          left: 160,
          top: 790,
          display: "flex",
          alignItems: "flex-end",
          gap: 40,
          opacity: figureO,
        }}
      >
        <div
          style={{
            fontSize: 120,
            fontWeight: 800,
            color: COLORS.red,
            lineHeight: 1,
          }}
        >
          {p.figure}
        </div>
        <div style={{ fontSize: 40, color: COLORS.ice, paddingBottom: 14 }}>
          {p.figureLabel}
        </div>
      </div>
      <div
        style={{
          position: "absolute",
          right: 160,
          top: 120,
          textAlign: "right",
          maxWidth: 640,
        }}
      >
        {p.notes.map((n, i) => (
          <div
            key={n}
            style={{
              fontSize: 30,
              color: COLORS.iceDim,
              marginBottom: 12,
              opacity: interpolate(
                frame,
                [(1 + i) * fps, (1.8 + i) * fps],
                [0, 1],
                clamp,
              ),
            }}
          >
            {n}
          </div>
        ))}
        <div style={{ fontSize: 22, color: COLORS.slate, marginTop: 8 }}>
          {clean ? null : p.disclaimer}
        </div>
      </div>
    </AbsoluteFill>
  );
};
