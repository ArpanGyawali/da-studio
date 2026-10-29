import React from "react";
import {
  AbsoluteFill,
  interpolate,
  random,
  spring,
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

const COLOR_KEYS = z.enum(["amber", "red", "cold", "ice", "slate"]);
const pick = (k: z.infer<typeof COLOR_KEYS>) =>
  ({
    amber: COLORS.amber,
    red: COLORS.red,
    cold: COLORS.cold,
    ice: COLORS.ice,
    slate: COLORS.slate,
  })[k];

const withCommas = (n: number, decimals: number) => {
  const [i, d] = n.toFixed(decimals).split(".");
  return i.replace(/\B(?=(\d{3})+(?!\d))/g, ",") + (d ? `.${d}` : "");
};

// ---------------------------------------------------------------------------
// Counter: one big number that counts up, with an optional illustration.
// ---------------------------------------------------------------------------

export const counterCardSchema = z.object({
  kicker: z.string(),
  prefix: z.string(),
  value: z.number(),
  decimals: z.number().int().min(0).max(2),
  suffix: z.string(),
  // e.g. "about" or "~": printed small before the number, never dropped.
  qualifier: z.string(),
  label: z.string(),
  // Optional supporting quote or note under the label.
  detail: z.string(),
  detailIsQuote: z.boolean(),
  // Illustration: a row of summit marks, a line of headlamps, or wind streaks.
  visual: z.enum(["none", "summits", "headlamps", "wind"]),
  color: COLOR_KEYS,
  sourceNote: z.string(),
  durationSeconds: z.number().min(3).max(20),
});

export type CounterCardProps = z.infer<typeof counterCardSchema>;

export const CounterCard: React.FC<CounterCardProps> = (p) => (
  <CardShell ridge={p.visual === "none"} snow={p.visual !== "wind"}>
    {p.visual === "wind" ? <WindStreaks /> : null}
    <CounterContent {...p} />
    <SourceLine text={p.sourceNote} />
  </CardShell>
);

const CounterContent: React.FC<CounterCardProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = interpolate(frame, [0.4 * fps, 2.2 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const shown = p.value * t;
  const color = pick(p.color);
  const hasVisual = p.visual === "summits" || p.visual === "headlamps";
  return (
    <AbsoluteFill style={{ fontFamily: DATA_FONT, alignItems: "center" }}>
      <div
        style={{
          position: "absolute",
          top: hasVisual ? 130 : 200,
          left: 160,
          right: 160,
          textAlign: "center",
        }}
      >
        <Kicker
          text={p.kicker}
          style={{ opacity: interpolate(frame, [0, 0.5 * fps], [0, 1], clamp) }}
        />
        <div
          style={{
            marginTop: 16,
            color,
            fontWeight: 800,
            lineHeight: 1,
            fontVariantNumeric: "tabular-nums",
          }}
        >
          {p.qualifier ? (
            <span
              style={{
                fontSize: 64,
                fontWeight: 400,
                color: COLORS.iceDim,
                marginRight: 18,
              }}
            >
              {p.qualifier}
            </span>
          ) : null}
          <span
            style={{
              fontSize: 230,
              letterSpacing: -6,
              textShadow: `0 0 50px ${color}44`,
            }}
          >
            {p.prefix}
            {withCommas(p.decimals ? shown : Math.round(shown), p.decimals)}
          </span>
          {p.suffix ? (
            <span style={{ fontSize: 90, marginLeft: 12 }}>{p.suffix}</span>
          ) : null}
        </div>
        <div
          style={{
            marginTop: 14,
            fontFamily: DISPLAY_FONT,
            fontVariantNumeric: "lining-nums",
            fontSize: 54,
            color: COLORS.ice,
            opacity: interpolate(frame, [1.2 * fps, 2 * fps], [0, 1], clamp),
          }}
        >
          {p.label}
        </div>
        {p.detail ? (
          <div
            style={{
              margin: "26px auto 0",
              maxWidth: 1400,
              fontSize: p.detailIsQuote ? 38 : 36,
              fontFamily: p.detailIsQuote ? DISPLAY_FONT : DATA_FONT,
              fontStyle: p.detailIsQuote ? "italic" : "normal",
              lineHeight: 1.35,
              color: COLORS.iceDim,
              opacity: interpolate(
                frame,
                [2.6 * fps, 3.4 * fps],
                [0, 1],
                clamp,
              ),
            }}
          >
            {p.detailIsQuote ? `“${p.detail}”` : p.detail}
          </div>
        ) : null}
      </div>
      {p.visual === "summits" ? (
        <SummitMarks count={Math.round(p.value)} color={color} />
      ) : null}
      {p.visual === "headlamps" ? (
        <Headlamps count={Math.round(p.value)} />
      ) : null}
    </AbsoluteFill>
  );
};

// One small summit triangle per climber, appearing in step with the counter.
const SummitMarks: React.FC<{ count: number; color: string }> = ({
  count,
  color,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const perRow = Math.min(count, 20);
  const size = 54;
  return (
    <div
      style={{
        position: "absolute",
        top: 640,
        left: 0,
        right: 0,
        display: "flex",
        flexWrap: "wrap",
        justifyContent: "center",
        padding: "0 400px",
        gap: 14,
      }}
    >
      {new Array(count).fill(0).map((_, i) => {
        const at = interpolate(i, [0, count - 1], [0.4, 2.2]) * fps;
        const s = spring({
          frame: frame - at,
          fps,
          config: { damping: 15, stiffness: 180 },
        });
        return (
          <svg
            key={i}
            width={size}
            height={size * 0.8}
            viewBox="0 0 50 40"
            style={{ scale: s, flexBasis: `${100 / perRow - 2}%` }}
          >
            <path d="M3 38 L25 4 L47 38 Z" fill={color} opacity={0.85} />
            <path
              d="M18 15 L25 4 L32 15 L28 13 L25 17 L22 13 Z"
              fill={COLORS.ice}
            />
          </svg>
        );
      })}
    </div>
  );
};

// A line of headlamps climbing a dark ridge (stylised), one per climber.
const Headlamps: React.FC<{ count: number }> = ({ count }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pts = new Array(count).fill(0).map((_, i) => {
    const u = i / Math.max(count - 1, 1);
    const x = 260 + u * 1400;
    const y = 900 - u * 230 + Math.sin(u * 9) * 26;
    return { x, y };
  });
  return (
    <svg
      width={1920}
      height={1080}
      style={{ position: "absolute", left: 0, top: 0 }}
    >
      <path
        d={`M140 960 ${pts.map((q) => `L${q.x} ${q.y + 24}`).join(" ")} L1800 640 L1920 660 L1920 1080 L0 1080 Z`}
        fill="#050911"
        opacity={0.95}
      />
      {pts.map((q, i) => {
        const at = interpolate(i, [0, count - 1], [0.4, 2.2]) * fps;
        const o = interpolate(frame, [at, at + 6], [0, 1], clamp);
        const flicker = 0.75 + 0.25 * Math.sin(frame / 5 + i * 1.7);
        return (
          <g key={i} opacity={o}>
            <circle
              cx={q.x}
              cy={q.y}
              r={16}
              fill={COLORS.warm}
              opacity={0.18 * flicker}
            />
            <circle cx={q.x} cy={q.y} r={5} fill="#FFF6E5" opacity={flicker} />
          </g>
        );
      })}
    </svg>
  );
};

export const WindStreaks: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      {new Array(70).fill(0).map((_, i) => {
        const y = 60 + random(`wy-${i}`) * 820;
        const len = 120 + random(`wl-${i}`) * 380;
        const speed = 28 + random(`ws-${i}`) * 40;
        const x = ((random(`wx-${i}`) * 2600 + frame * speed) % 2600) - 500;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x,
              top: y,
              width: len,
              height: 2,
              background: `linear-gradient(90deg, rgba(234,241,247,0), rgba(234,241,247,${0.05 + random(`wo-${i}`) * 0.13}))`,
            }}
          />
        );
      })}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Comparison bars, drawn to scale. "openEnded" bars ("12+ hours") fade out at
// the end instead of stopping, so a lower bound never looks like a measurement.
// ---------------------------------------------------------------------------

const bar = z.object({
  label: z.string(),
  value: z.number().min(0),
  // Text printed at the end of the bar, exactly as sourced ("about $2,000").
  display: z.string(),
  note: z.string(),
  color: COLOR_KEYS,
  openEnded: z.boolean(),
});

export const compareBarsSchema = z.object({
  kicker: z.string(),
  title: z.string(),
  bars: z.array(bar).min(2).max(4),
  footnote: z.string(),
  sourceNote: z.string(),
  durationSeconds: z.number().min(3).max(20),
});

export type CompareBarsProps = z.infer<typeof compareBarsSchema>;

export const CompareBars: React.FC<CompareBarsProps> = (p) => (
  <CardShell snow>
    <BarsContent {...p} />
    <SourceLine text={p.sourceNote} />
  </CardShell>
);

const BarsContent: React.FC<CompareBarsProps> = (p) => {
  const clean = useClean();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const max = Math.max(...p.bars.map((b) => b.value));
  const maxW = 1100;
  const rowH = p.bars.length > 2 ? 170 : 210;
  const top = p.bars.length > 2 ? 330 : 380;
  return (
    <AbsoluteFill style={{ fontFamily: DATA_FONT }}>
      <div style={{ position: "absolute", left: 160, top: 110, right: 160 }}>
        <Kicker text={p.kicker} />
        <div
          style={{
            fontFamily: DISPLAY_FONT,
            fontVariantNumeric: "lining-nums",
            fontWeight: 700,
            fontSize: 64,
            color: COLORS.ice,
            marginTop: 10,
          }}
        >
          {p.title}
        </div>
      </div>
      {p.bars.map((b, i) => {
        const at = (0.7 + i * 0.9) * fps;
        const g = interpolate(frame, [at, at + 1.4 * fps], [0, 1], {
          ...clamp,
          easing: easeOut,
        });
        const w = Math.max((b.value / max) * maxW, 10);
        const color = pick(b.color);
        const y = top + i * rowH;
        return (
          <div
            key={b.label}
            style={{ position: "absolute", left: 160, top: y, right: 160 }}
          >
            <div
              style={{
                fontSize: 36,
                fontWeight: 600,
                color: COLORS.ice,
                opacity: interpolate(g, [0, 0.2], [0, 1], clamp),
              }}
            >
              {b.label}
            </div>
            <div
              style={{ display: "flex", alignItems: "center", marginTop: 12 }}
            >
              <div
                style={{
                  width: w * g,
                  height: 56,
                  borderRadius: 6,
                  background: b.openEnded
                    ? `linear-gradient(90deg, ${color} 80%, ${color}00 100%)`
                    : color,
                  boxShadow: b.openEnded ? undefined : `0 0 26px ${color}44`,
                }}
              />
              <div
                style={{
                  marginLeft: 26,
                  fontSize: 52,
                  fontWeight: 800,
                  color,
                  whiteSpace: "nowrap",
                  opacity: interpolate(g, [0.6, 1], [0, 1], clamp),
                }}
              >
                {b.display}
              </div>
            </div>
            {b.note ? (
              <div
                style={{
                  fontSize: 26,
                  color: COLORS.slate,
                  marginTop: 8,
                  opacity: interpolate(g, [0.6, 1], [0, 1], clamp),
                }}
              >
                {b.note}
              </div>
            ) : null}
          </div>
        );
      })}
      {p.footnote && !clean ? (
        <div
          style={{
            position: "absolute",
            left: 160,
            right: 160,
            top: 860,
            fontSize: 28,
            color: COLORS.iceDim,
            opacity: interpolate(
              frame,
              [(1.2 + p.bars.length) * fps, (2 + p.bars.length) * fps],
              [0, 1],
              clamp,
            ),
          }}
        >
          {p.footnote}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// 24-hour dial: two arcs for two hour bands (Firth et al., median summit times).
// ---------------------------------------------------------------------------

const band = z.object({
  label: z.string(),
  // Text exactly as the source gives it, e.g. "9–10 am".
  display: z.string(),
  fromHour: z.number().min(0).max(24),
  toHour: z.number().min(0).max(24),
  color: COLOR_KEYS,
});

export const dayDialSchema = z.object({
  kicker: z.string(),
  title: z.string(),
  bands: z.array(band).min(1).max(3),
  caption: z.string(),
  footnote: z.string(),
  sourceNote: z.string(),
  durationSeconds: z.number().min(3).max(20),
});

export type DayDialProps = z.infer<typeof dayDialSchema>;

export const DayDial: React.FC<DayDialProps> = (p) => (
  <CardShell snow>
    <DialContent {...p} />
    <SourceLine text={p.sourceNote} />
  </CardShell>
);

const arcPath = (r: number, a0: number, a1: number) => {
  const p0 = { x: Math.sin(a0) * r, y: -Math.cos(a0) * r };
  const p1 = { x: Math.sin(a1) * r, y: -Math.cos(a1) * r };
  const large = a1 - a0 > Math.PI ? 1 : 0;
  return `M${p0.x} ${p0.y} A${r} ${r} 0 ${large} 1 ${p1.x} ${p1.y}`;
};

const DialContent: React.FC<DayDialProps> = (p) => {
  const clean = useClean();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const R = 300;
  const cx = 600;
  const cy = 580;
  const spin = interpolate(frame, [0.2 * fps, 1.6 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const hourA = (h: number) => (h / 24) * Math.PI * 2;
  return (
    <AbsoluteFill style={{ fontFamily: DATA_FONT }}>
      <svg
        width={1920}
        height={1080}
        style={{ position: "absolute", left: 0, top: 0 }}
      >
        <g transform={`translate(${cx} ${cy})`}>
          <circle
            r={R}
            fill="none"
            stroke={COLORS.slateDark}
            strokeWidth={2}
            opacity={0.8}
          />
          {/* Night half (6 pm to 6 am) a shade darker. */}
          <path
            d={`${arcPath(R - 40, hourA(18), hourA(24))}`}
            stroke="#0A1222"
            strokeWidth={70}
            fill="none"
            opacity={spin}
          />
          <path
            d={`${arcPath(R - 40, hourA(0) + 0.0001, hourA(6))}`}
            stroke="#0A1222"
            strokeWidth={70}
            fill="none"
            opacity={spin}
          />
          {new Array(24).fill(0).map((_, h) => {
            const a = hourA(h);
            const major = h % 6 === 0;
            return (
              <g
                key={h}
                opacity={interpolate(
                  spin,
                  [h / 24, h / 24 + 0.05],
                  [0, 1],
                  clamp,
                )}
              >
                <line
                  x1={Math.sin(a) * (R - (major ? 28 : 14))}
                  y1={-Math.cos(a) * (R - (major ? 28 : 14))}
                  x2={Math.sin(a) * R}
                  y2={-Math.cos(a) * R}
                  stroke={major ? COLORS.iceDim : COLORS.slate}
                  strokeWidth={major ? 4 : 2}
                />
                {major ? (
                  <text
                    x={Math.sin(a) * (R + 46)}
                    y={-Math.cos(a) * (R + 46) + 12}
                    fill={COLORS.slate}
                    fontSize={32}
                    textAnchor="middle"
                    fontFamily={DATA_FONT}
                  >
                    {h === 0
                      ? "midnight"
                      : h === 12
                        ? "noon"
                        : h < 12
                          ? `${h} am`
                          : `${h - 12} pm`}
                  </text>
                ) : null}
              </g>
            );
          })}
          {p.bands.map((b, i) => {
            const at = (1.6 + i * 1.3) * fps;
            const g = interpolate(frame, [at, at + 1 * fps], [0, 1], {
              ...clamp,
              easing: easeOut,
            });
            const a0 = hourA(b.fromHour);
            const a1 = a0 + (hourA(b.toHour) - a0) * Math.max(g, 0.001);
            const color = pick(b.color);
            return (
              <g key={b.label}>
                <path
                  d={arcPath(R - 40, a0, a1)}
                  stroke={color}
                  strokeWidth={70}
                  fill="none"
                  opacity={0.95}
                />
                <line
                  x1={0}
                  y1={0}
                  x2={Math.sin((a0 + a1) / 2) * (R - 80)}
                  y2={-Math.cos((a0 + a1) / 2) * (R - 80)}
                  stroke={color}
                  strokeWidth={4}
                  opacity={g}
                />
              </g>
            );
          })}
          <circle r={10} fill={COLORS.ice} />
        </g>
      </svg>
      <div style={{ position: "absolute", left: 1030, top: 140, right: 160 }}>
        <Kicker text={p.kicker} />
        <div
          style={{
            fontFamily: DISPLAY_FONT,
            fontVariantNumeric: "lining-nums",
            fontWeight: 700,
            fontSize: 56,
            lineHeight: 1.12,
            color: COLORS.ice,
            marginTop: 12,
          }}
        >
          {p.title}
        </div>
        <div style={{ fontSize: 30, color: COLORS.slate, marginTop: 14 }}>
          {p.caption}
        </div>
        {p.bands.map((b, i) => {
          const at = (1.9 + i * 1.3) * fps;
          const o = interpolate(frame, [at, at + 0.8 * fps], [0, 1], clamp);
          return (
            <div
              key={b.label}
              style={{
                marginTop: 40,
                opacity: o,
                translate: `${interpolate(o, [0, 1], [20, 0])}px 0px`,
              }}
            >
              <div
                style={{ fontSize: 34, color: COLORS.iceDim, fontWeight: 600 }}
              >
                {b.label}
              </div>
              <div
                style={{
                  fontSize: 96,
                  fontWeight: 800,
                  color: pick(b.color),
                  lineHeight: 1.05,
                }}
              >
                {b.display}
              </div>
            </div>
          );
        })}
        <div
          style={{
            marginTop: 34,
            fontSize: 26,
            color: COLORS.slate,
            opacity: interpolate(frame, [5 * fps, 5.8 * fps], [0, 1], clamp),
          }}
        >
          {clean ? null : p.footnote}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Dot grid: N cases, K highlighted (e.g. 95 of 183 correctly judged).
// ---------------------------------------------------------------------------

export const dotGridSchema = z.object({
  kicker: z.string(),
  title: z.string(),
  total: z.number().int().min(1).max(400),
  highlighted: z.number().int().min(0),
  highlightLabel: z.string(),
  restLabel: z.string(),
  // Big figure exactly as sourced, e.g. "51.9%".
  figure: z.string(),
  sourceNote: z.string(),
  durationSeconds: z.number().min(3).max(20),
});

export type DotGridProps = z.infer<typeof dotGridSchema>;

export const DotGrid: React.FC<DotGridProps> = (p) => (
  <CardShell snow={false}>
    <DotContent {...p} />
    <SourceLine text={p.sourceNote} />
  </CardShell>
);

const DotContent: React.FC<DotGridProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const cols = 16;
  const gap = 38;
  const left = 170;
  const top = 330;
  // Highlighted dots are scattered (deterministic), not a block: the point is
  // that a right call looked no different from a wrong one.
  const order = new Array(p.total)
    .fill(0)
    .map((_, i) => ({ i, r: random(`dot-${i}`) }));
  const lit = new Set(
    order
      .sort((a, b) => a.r - b.r)
      .slice(0, p.highlighted)
      .map((o) => o.i),
  );
  const reveal = interpolate(frame, [2.4 * fps, 3.4 * fps], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ fontFamily: DATA_FONT }}>
      <div style={{ position: "absolute", left: 160, top: 110, right: 160 }}>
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
      {new Array(p.total).fill(0).map((_, i) => {
        const x = left + (i % cols) * gap;
        const y = top + Math.floor(i / cols) * gap;
        const at = 0.5 * fps + (i / p.total) * 1.6 * fps;
        const o = interpolate(frame, [at, at + 4], [0, 1], clamp);
        const on = lit.has(i);
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x,
              top: y,
              width: 26,
              height: 26,
              borderRadius: 13,
              boxSizing: "border-box",
              border: `3px solid ${on ? COLORS.cold : COLORS.slateDark}`,
              backgroundColor: on
                ? `rgba(127,183,230,${reveal})`
                : "transparent",
              opacity: o,
            }}
          />
        );
      })}
      <div style={{ position: "absolute", left: 1000, top: 340, right: 160 }}>
        <div
          style={{
            fontSize: 170,
            fontWeight: 800,
            color: COLORS.cold,
            lineHeight: 1,
            opacity: reveal,
          }}
        >
          {p.figure}
        </div>
        <div
          style={{
            fontSize: 40,
            color: COLORS.ice,
            marginTop: 18,
            lineHeight: 1.3,
            opacity: reveal,
          }}
        >
          {p.highlightLabel}
        </div>
        <div
          style={{
            fontSize: 32,
            color: COLORS.slate,
            marginTop: 26,
            lineHeight: 1.35,
            opacity: interpolate(frame, [3.6 * fps, 4.4 * fps], [0, 1], clamp),
          }}
        >
          {p.restLabel}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Stopwatch: a progress ring that fills to a sourced duration ("nearly an
// hour"). No clock face numbers and no time of day: only the elapsed amount.
// ---------------------------------------------------------------------------

export const stopwatchCardSchema = z.object({
  kicker: z.string(),
  // Big text in the ring, e.g. "~1 hour".
  value: z.string(),
  // Small hedge under it, exactly as sourced, e.g. "nearly an hour".
  qualifier: z.string(),
  // How far the ring fills (0–1). Keep it short of 1 for "nearly".
  fill: z.number().min(0).max(1),
  line: z.string(),
  color: COLOR_KEYS,
  sourceNote: z.string(),
  durationSeconds: z.number().min(3).max(20),
});

export type StopwatchCardProps = z.infer<typeof stopwatchCardSchema>;

export const StopwatchCard: React.FC<StopwatchCardProps> = (p) => (
  <CardShell ridge>
    <StopwatchContent {...p} />
    <SourceLine text={p.sourceNote} />
  </CardShell>
);

const StopwatchContent: React.FC<StopwatchCardProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const color = pick(p.color);
  const g = interpolate(frame, [0.6 * fps, 4.6 * fps], [0, p.fill], {
    ...clamp,
    easing: easeOut,
  });
  const pop = spring({
    frame: frame - 0.2 * fps,
    fps,
    config: { damping: 18, stiffness: 140 },
  });
  const cx = 560;
  const cy = 560;
  const r = 240;
  const circ = 2 * Math.PI * r;
  const ang = -Math.PI / 2 + g * 2 * Math.PI;
  const valueIn = interpolate(frame, [3.8 * fps, 4.6 * fps], [0, 1], clamp);
  const lineIn = interpolate(frame, [1.4 * fps, 2.2 * fps], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ fontFamily: DATA_FONT }}>
      <svg
        width={1920}
        height={1080}
        style={{ position: "absolute", left: 0, top: 0 }}
      >
        <g
          transform={`translate(${cx} ${cy}) scale(${0.85 + 0.15 * pop}) translate(${-cx} ${-cy})`}
          opacity={pop}
        >
          {/* Crown and side button of the stopwatch. */}
          <rect
            x={cx - 34}
            y={cy - r - 78}
            width={68}
            height={36}
            rx={8}
            fill={COLORS.slateDark}
          />
          <rect
            x={cx - 14}
            y={cy - r - 46}
            width={28}
            height={30}
            fill={COLORS.slateDark}
          />
          <rect
            x={cx + r * 0.62}
            y={cy - r * 0.92}
            width={44}
            height={26}
            rx={6}
            fill={COLORS.slateDark}
            transform={`rotate(45 ${cx + r * 0.62 + 22} ${cy - r * 0.92 + 13})`}
          />
          <circle
            cx={cx}
            cy={cy}
            r={r + 30}
            fill={COLORS.panel}
            stroke={COLORS.slateDark}
            strokeWidth={6}
          />
          {/* Minute ticks only: no numerals, no time of day. */}
          {new Array(60).fill(0).map((_, i) => {
            const a = (i / 60) * 2 * Math.PI;
            const long = i % 5 === 0;
            const r0 = r - (long ? 46 : 36);
            const r1 = r - 26;
            return (
              <line
                key={i}
                x1={cx + Math.sin(a) * r0}
                y1={cy - Math.cos(a) * r0}
                x2={cx + Math.sin(a) * r1}
                y2={cy - Math.cos(a) * r1}
                stroke={i / 60 <= g ? COLORS.iceDim : COLORS.slateDark}
                strokeWidth={long ? 4 : 2}
              />
            );
          })}
          <circle
            cx={cx}
            cy={cy}
            r={r}
            fill="none"
            stroke={COLORS.slateDark}
            strokeWidth={22}
            opacity={0.6}
          />
          <circle
            cx={cx}
            cy={cy}
            r={r}
            fill="none"
            stroke={color}
            strokeWidth={22}
            strokeLinecap="round"
            strokeDasharray={`${circ * g} ${circ}`}
            transform={`rotate(-90 ${cx} ${cy})`}
            style={{ filter: `drop-shadow(0 0 16px ${color}66)` }}
          />
          <circle
            cx={cx + Math.cos(ang) * r}
            cy={cy + Math.sin(ang) * r}
            r={g > 0 ? 15 : 0}
            fill={COLORS.ice}
          />
        </g>
      </svg>
      <div
        style={{
          position: "absolute",
          left: cx - r,
          width: r * 2,
          top: cy - 70,
          textAlign: "center",
          opacity: valueIn,
          transform: `translateY(${(1 - valueIn) * 16}px)`,
        }}
      >
        <div
          style={{
            fontSize: 84,
            fontWeight: 800,
            color,
            lineHeight: 1,
            textShadow: `0 0 40px ${color}44`,
          }}
        >
          {p.value}
        </div>
        <div style={{ fontSize: 36, color: COLORS.iceDim, marginTop: 14 }}>
          {p.qualifier}
        </div>
      </div>
      <div
        style={{
          position: "absolute",
          left: 960,
          right: 160,
          top: 330,
          opacity: lineIn,
          transform: `translateY(${(1 - lineIn) * 16}px)`,
        }}
      >
        <Kicker text={p.kicker} />
        <div
          style={{
            marginTop: 22,
            fontFamily: DISPLAY_FONT,
            fontVariantNumeric: "lining-nums",
            fontSize: 58,
            lineHeight: 1.25,
            color: COLORS.ice,
          }}
        >
          {p.line}
        </div>
      </div>
    </AbsoluteFill>
  );
};
