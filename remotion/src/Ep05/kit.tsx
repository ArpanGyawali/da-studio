import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { Grain } from "../brand/Atmosphere";
import { clamp, DATA_FONT, SAFE } from "../brand/theme";
import { E5, reveal, tail, TYPE } from "./style";

// Shared pieces for the episode 05 graphics. Every time is in seconds from the clip's start.

export const useT = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  return { frame, fps, total: durationInFrames, t: frame / fps, secs: durationInFrames / fps };
};

// Whole-clip fade: in over `inn` s, out over the last `out` s.
export const useEdge = (inn = 0.4, out = 0.5) => {
  const { frame, fps, total } = useT();
  return (inn <= 0 ? 1 : interpolate(frame, [0, inn * fps], [0, 1], clamp)) * (out <= 0 ? 1 : tail(frame, fps, total, out));
};

export type GroundKind = "navy" | "paper" | "black" | "none";

// navy: the channel's night navy with a faint drawing grid. paper: the warm dark ground of
// the bolt build. none: transparent (overlay) with an optional scrim over the picture.
export const Ground: React.FC<{ kind: GroundKind; scrim?: number; grid?: boolean; backing?: boolean; children?: React.ReactNode }> = ({ kind, scrim = 0, grid = true, backing = false, children }) => {
  if (kind === "none") {
    return (
      <AbsoluteFill style={{ pointerEvents: "none" }}>
        {/* previews only: a stand-in for the footage under an overlay */}
        {backing ? <AbsoluteFill style={{ background: "linear-gradient(170deg, #9fb4c8 0%, #6d7f8f 38%, #3a444d 62%, #20262c 100%)" }} /> : null}
        {scrim > 0 ? (
          <>
            <AbsoluteFill style={{ backgroundColor: `rgba(4,8,14,${scrim})` }} />
            <AbsoluteFill style={{ background: "radial-gradient(ellipse 75% 70% at 50% 50%, rgba(0,0,0,0) 42%, rgba(0,0,0,0.55) 100%)" }} />
          </>
        ) : null}
        {children}
      </AbsoluteFill>
    );
  }
  const bg =
    kind === "black"
      ? "#000"
      : kind === "paper"
        ? `radial-gradient(ellipse 90% 80% at 50% 42%, #23262B 0%, ${E5.paperDark} 55%, #0B0C0F 100%)`
        : `radial-gradient(ellipse 120% 90% at 50% 20%, #12203A 0%, ${E5.navy} 40%, ${E5.night} 78%)`;
  return (
    <AbsoluteFill style={{ background: bg, overflow: "hidden" }}>
      {kind === "navy" && grid ? (
        <AbsoluteFill
          style={{
            backgroundImage: "linear-gradient(rgba(127,183,230,0.05) 1px, transparent 1px), linear-gradient(90deg, rgba(127,183,230,0.05) 1px, transparent 1px)",
            backgroundSize: "60px 60px",
            backgroundPosition: "30px 30px",
          }}
        />
      ) : null}
      {children}
      {kind !== "black" ? <AbsoluteFill style={{ pointerEvents: "none", background: "radial-gradient(ellipse 78% 72% at 50% 48%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.62) 100%)" }} /> : null}
      {kind !== "black" ? <Grain opacity={kind === "paper" ? 0.07 : 0.045} /> : null}
    </AbsoluteFill>
  );
};

export const caps = (size: number = TYPE.small, color: string = E5.ice, spacing = 4): React.CSSProperties => ({
  fontFamily: DATA_FONT,
  fontWeight: 600,
  fontSize: size,
  letterSpacing: spacing,
  textTransform: "uppercase",
  color,
  fontVariantNumeric: "lining-nums tabular-nums",
  whiteSpace: "nowrap",
});

// A label that reveals at opacity `o` (0..1): absolute, anchored by its centre, left or right edge.
export const Label: React.FC<{
  x: number;
  y: number;
  o: number;
  text: string;
  size?: number;
  color?: string;
  align?: "left" | "center" | "right";
  sub?: string;
  subColor?: string;
  spacing?: number;
  weight?: number;
}> = ({ x, y, o, text, size = TYPE.body, color = E5.ice, align = "center", sub, subColor = E5.slate, spacing = 4, weight = 600 }) => (
  <div
    style={{
      position: "absolute",
      left: align === "left" ? x : align === "center" ? x - 800 : undefined,
      right: align === "right" ? 1920 - x : undefined,
      width: align === "center" ? 1600 : undefined,
      top: y,
      textAlign: align,
      ...reveal(o, 12, 6),
    }}
  >
    <div style={{ ...caps(size, color, spacing), fontWeight: weight, textShadow: "0 2px 10px rgba(0,0,0,0.85)" }}>{text}</div>
    {sub ? <div style={{ ...caps(TYPE.small, subColor, 3), fontWeight: 400, marginTop: 8, textTransform: "none" }}>{sub}</div> : null}
  </div>
);

// Bottom-right attribution / disputed-fact tag (same place and look as episode 04's Tag04).
export const Tag: React.FC<{ text: string; o: number; side?: "right" | "left" }> = ({ text, o, side = "right" }) => (
  <div
    style={{
      position: "absolute",
      [side]: SAFE.x + 40,
      bottom: SAFE.y + 10,
      padding: "10px 22px 12px 18px",
      [side === "right" ? "borderRight" : "borderLeft"]: `3px solid ${E5.amber}`,
      background: `linear-gradient(${side === "right" ? 270 : 90}deg, rgba(6,10,18,0.78), rgba(6,10,18,0.3))`,
      fontFamily: DATA_FONT,
      fontSize: TYPE.small,
      letterSpacing: 0.3,
      color: E5.iceDim,
      textShadow: "0 1px 3px rgba(0,0,0,0.9)",
      ...reveal(o, 8, 4),
    }}
  >
    {text}
  </div>
);

// A countersunk bolt head seen end-on (the channel's ornament for this episode).
export const HeadGlyph: React.FC<{ cx: number; cy: number; r: number; color: string; fill?: string; opacity?: number; cross?: boolean }> = ({ cx, cy, r, color, fill = "none", opacity = 1, cross = true }) => (
  <g opacity={opacity}>
    <circle cx={cx} cy={cy} r={r} fill={fill} stroke={color} strokeWidth={Math.max(1.5, r * 0.14)} />
    {cross ? (
      <path d={`M ${cx - r * 0.5} ${cy} H ${cx + r * 0.5} M ${cx} ${cy - r * 0.5} V ${cy + r * 0.5}`} stroke={color} strokeWidth={Math.max(1.5, r * 0.16)} strokeLinecap="round" />
    ) : null}
  </g>
);

// Points -> SVG path.
export const pathOf = (pts: readonly (readonly [number, number])[], close = false) => pts.map(([x, y], i) => `${i ? "L" : "M"} ${x.toFixed(1)} ${y.toFixed(1)}`).join(" ") + (close ? " Z" : "");

export const lerp = (a: number, b: number, u: number) => a + (b - a) * u;
