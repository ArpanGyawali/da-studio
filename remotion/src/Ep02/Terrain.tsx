import React from "react";
import {
  AbsoluteFill,
  Img,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { z } from "zod";
import { clamp, DATA_FONT, DISPLAY_FONT } from "../brand/theme";
import { Ep02Shell } from "./Shell";
import { E2, KICKER_STYLE, ramp, TEXT_SHADOW, TYPE } from "./style";

// "The same hour": the episode's one big graphic moment.
// Real terrain (Copernicus DEM GLO-30 shaded relief, north up, rendered by
// scripts/terrain_manaslu.py) tilted in 3D. Two altitude sticks stand on the map:
// orange = Hilaree Nelson on the summit ridge, ice-blue = the C3-C4 avalanche.
// A dotted level line runs from the short stick's head to the tall stick; the gap
// on the tall stick is the "1,100+ m". Stick heights are to scale above a 6,000 m datum.
// Positions: summit = DEM summit cell; avalanche = a ~7,000 m cell inside the
// 6,800-7,450 m band on the normal-route (NE) side. General south arrow only: no fall line.

const site = z.object({
  label: z.string(),
  sub: z.string(),
  altText: z.string(),
  alt: z.number(),
  // Seconds from the start. The stick rises over 1 s from here.
  at: z.number().min(0),
});

export const terrainSplitSchema = z.object({
  variant: z.enum(["preview", "full", "return"]),
  kicker: z.string(),
  upper: site,
  lower: site,
  gapText: z.string(),
  gapAt: z.number().min(0),
  southText: z.string(),
  tag: z.string(),
  tagAt: z.number().min(0),
  closing: z.string(),
  closingAt: z.number().min(0),
  plate: z.object({
    src: z.string(),
    band: z.string(),
    width: z.number(),
    height: z.number(),
    summit: z.tuple([z.number(), z.number()]),
    avalanche: z.tuple([z.number(), z.number()]),
    metresPerPx: z.number(),
  }),
  camera: z.object({
    tilt: z.tuple([z.number(), z.number()]),
    rotate: z.tuple([z.number(), z.number()]),
    scale: z.tuple([z.number(), z.number()]),
  }),
  durationSeconds: z.number().min(2).max(40),
});

export type TerrainSplitProps = z.infer<typeof terrainSplitSchema>;

const P = 1500; // CSS perspective (px)
const AX = 900; // screen anchor for the focus point
const AY = 730;
const DATUM = 6000;
const K = 0.16; // px per metre above the datum, before perspective

export const TerrainSplit: React.FC<TerrainSplitProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const t = frame / Math.max(1, durationInFrames - 1);
  const ease = (a: [number, number]) =>
    interpolate(t, [0, 1], a, { ...clamp, easing: (x) => x * (2 - x) });
  const tilt = ease(p.camera.tilt);
  const rot = ease(p.camera.rotate);
  const s = ease(p.camera.scale);
  // Focus: midpoint of the two sites.
  const fx = (p.plate.summit[0] + p.plate.avalanche[0]) / 2;
  const fy = (p.plate.summit[1] + p.plate.avalanche[1]) / 2;
  const project = (px: number, py: number) => {
    const x = (px - fx) * s;
    const y = (py - fy) * s;
    const r = (rot * Math.PI) / 180;
    const x1 = x * Math.cos(r) - y * Math.sin(r);
    const y1 = x * Math.sin(r) + y * Math.cos(r);
    const th = (tilt * Math.PI) / 180;
    const y2 = y1 * Math.cos(th);
    const z2 = y1 * Math.sin(th);
    const w = 1 - z2 / P;
    return { x: AX + x1 / w, y: AY + y2 / w, k: 1 / w };
  };
  const instant = p.variant === "return";
  const preview = p.variant === "preview";
  const at = (x: number) => (instant ? 0 : x);
  const up = ramp(frame, fps, at(p.upper.at), instant ? 0.5 : 1.1);
  const lo = ramp(frame, fps, at(p.lower.at), instant ? 0.5 : 1.1);
  const band = ramp(frame, fps, at(Math.max(0, p.lower.at - 0.5)), 1.2);
  const gap = ramp(frame, fps, at(p.gapAt), 0.9);
  const tag = preview ? 0 : ramp(frame, fps, at(p.tagAt), 0.6);
  const closing = p.closing ? ramp(frame, fps, p.closingAt, 0.8) : 0;
  const labels = preview ? 0 : 1;
  const plateIn = ramp(frame, fps, 0, 1.2);

  const S = project(p.plate.summit[0], p.plate.summit[1]);
  const A = project(p.plate.avalanche[0], p.plate.avalanche[1]);
  const southEnd = project(p.plate.summit[0], p.plate.summit[1] + 900 / p.plate.metresPerPx);
  const hU = (p.upper.alt - DATUM) * K * S.k;
  const hL = (p.lower.alt - DATUM) * K * A.k;
  const headU = { x: S.x, y: S.y - hU * up };
  const headL = { x: A.x, y: A.y - hL * lo };
  const levelY = A.y - hL; // the lower head's level, carried across to the tall stick
  const dim = preview ? 0.55 : 1;

  return (
    <Ep02Shell ground="ink">
      {/* The terrain plane */}
      <AbsoluteFill style={{ opacity: plateIn * (preview ? 0.75 : 1) }}>
        <div
          style={{
            position: "absolute",
            left: AX - fx,
            top: AY - fy,
            width: p.plate.width,
            height: p.plate.height,
            transformOrigin: `${fx}px ${fy}px`,
            transform: `perspective(${P}px) rotateX(${tilt}deg) rotateZ(${rot}deg) scale(${s})`,
          }}
        >
          <Img src={staticFile(p.plate.src)} style={{ width: "100%", height: "100%" }} />
          <Img
            src={staticFile(p.plate.band)}
            style={{
              position: "absolute",
              inset: 0,
              width: "100%",
              height: "100%",
              opacity: band * 0.45 * dim,
              mixBlendMode: "screen",
            }}
          />
        </div>
        {/* Atmospheric depth: the far edge dissolves into the night sky. */}
        <AbsoluteFill
          style={{
            background: `linear-gradient(180deg, ${E2.ink} 0%, ${E2.ink}F2 14%, ${E2.ink}88 34%, rgba(8,17,28,0) 58%)`,
          }}
        />
        <AbsoluteFill
          style={{
            background: `radial-gradient(ellipse 70% 62% at 47% 58%, rgba(0,0,0,0) 40%, ${E2.ink}CC 100%)`,
          }}
        />
      </AbsoluteFill>

      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <filter id="glowO" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation="6" />
          </filter>
        </defs>
        {/* General south-side arrow (no fall line) */}
        {preview ? null : (
          <g opacity={up * 0.85}>
            <line
              x1={S.x}
              y1={S.y}
              x2={S.x + (southEnd.x - S.x) * up}
              y2={S.y + (southEnd.y - S.y) * up}
              stroke={E2.mist}
              strokeWidth={2.5}
              strokeDasharray="2 9"
              strokeLinecap="round"
            />
            <Arrowhead from={S} to={southEnd} color={E2.mist} o={up} />
          </g>
        )}
        {/* Sticks */}
        <Stick base={S} head={headU} color={E2.orange} o={up * dim} />
        <Stick base={A} head={headL} color={E2.ice} o={lo * dim} />
        {/* Level line from the avalanche head to the tall stick, and the gap. */}
        <g opacity={gap}>
          <line
            x1={A.x}
            y1={levelY}
            x2={A.x + (S.x - A.x) * gap}
            y2={levelY}
            stroke={E2.ice}
            strokeWidth={2.5}
            strokeDasharray="3 10"
            strokeLinecap="round"
          />
          <line
            x1={S.x}
            y1={levelY}
            x2={S.x}
            y2={levelY + (headU.y - levelY) * gap}
            stroke={E2.white}
            strokeWidth={3}
            strokeDasharray="3 10"
            strokeLinecap="round"
          />
        </g>
      </svg>

      {/* Gap label */}
      <div
        style={{
          position: "absolute",
          left: S.x - 40,
          top: (levelY + headU.y) / 2 - 44,
          transform: "translateX(-100%)",
          fontFamily: DISPLAY_FONT,
          fontVariantNumeric: "lining-nums",
          fontWeight: 700,
          fontSize: TYPE.display,
          color: E2.white,
          opacity: gap,
          textShadow: TEXT_SHADOW,
          whiteSpace: "nowrap",
        }}
      >
        {p.gapText}
      </div>

      {/* Site labels */}
      <SiteLabel
        x={headU.x + 26}
        y={headU.y - 6}
        title={p.upper.label}
        sub={`${p.upper.sub} · ${p.upper.altText}`}
        color={E2.orange}
        o={up * labels}
      />
      <SiteLabel
        x={headL.x + 26}
        y={headL.y - 6}
        title={p.lower.label}
        sub={p.lower.altText}
        color={E2.ice}
        o={lo * labels}
      />
      {preview ? null : (
        <div
          style={{
            position: "absolute",
            left: southEnd.x + 18,
            top: southEnd.y - 6,
            fontFamily: DATA_FONT,
            fontSize: TYPE.small,
            color: E2.mist,
            opacity: up * 0.9,
            textShadow: TEXT_SHADOW,
            whiteSpace: "nowrap",
          }}
        >
          {p.southText}
        </div>
      )}

      {/* Kicker */}
      <div
        style={{
          position: "absolute",
          left: 160,
          top: 110,
          fontFamily: DATA_FONT,
          ...KICKER_STYLE,
          color: E2.mist,
          opacity: labels * ramp(frame, fps, 0.2, 0.8),
        }}
      >
        {p.kicker}
      </div>

      {/* Hedge tag (disputed time) */}
      <div
        style={{
          position: "absolute",
          left: 160,
          bottom: 120,
          fontFamily: DATA_FONT,
          fontSize: TYPE.small + 4,
          color: E2.white,
          opacity: tag,
          display: "flex",
          alignItems: "center",
          gap: 16,
          textShadow: TEXT_SHADOW,
        }}
      >
        <div style={{ width: 14, height: 14, borderRadius: 7, backgroundColor: E2.ice }} />
        {p.tag}
      </div>

      {p.closing ? (
        <div
          style={{
            position: "absolute",
            right: 160,
            bottom: 120,
            fontFamily: DISPLAY_FONT,
            fontStyle: "italic",
            fontSize: TYPE.label + 8,
            color: E2.white,
            opacity: closing,
            textShadow: TEXT_SHADOW,
          }}
        >
          {p.closing}
        </div>
      ) : null}
    </Ep02Shell>
  );
};

const Stick: React.FC<{
  base: { x: number; y: number };
  head: { x: number; y: number };
  color: string;
  o: number;
}> = ({ base, head, color, o }) => (
  <g opacity={o}>
    <ellipse cx={base.x} cy={base.y} rx={16} ry={6} fill={color} opacity={0.35} />
    <line x1={base.x} y1={base.y} x2={head.x} y2={head.y} stroke={color} strokeWidth={3} />
    <circle cx={head.x} cy={head.y} r={16} fill={color} opacity={0.35} filter="url(#glowO)" />
    <circle cx={head.x} cy={head.y} r={9} fill={color} />
  </g>
);

const Arrowhead: React.FC<{
  from: { x: number; y: number };
  to: { x: number; y: number };
  color: string;
  o: number;
}> = ({ from, to, color, o }) => {
  const a = Math.atan2(to.y - from.y, to.x - from.x);
  const L = 16;
  const p1 = `${to.x - L * Math.cos(a - 0.45)},${to.y - L * Math.sin(a - 0.45)}`;
  const p2 = `${to.x - L * Math.cos(a + 0.45)},${to.y - L * Math.sin(a + 0.45)}`;
  return (
    <polyline
      points={`${p1} ${to.x},${to.y} ${p2}`}
      fill="none"
      stroke={color}
      strokeWidth={2.5}
      opacity={o > 0.95 ? 1 : 0}
    />
  );
};

const SiteLabel: React.FC<{
  x: number;
  y: number;
  title: string;
  sub: string;
  color: string;
  o: number;
}> = ({ x, y, title, sub, color, o }) => (
  <div
    style={{
      position: "absolute",
      left: x,
      top: y - 40,
      opacity: o,
      translate: `${interpolate(o, [0, 1], [-10, 0])}px 0px`,
      textShadow: TEXT_SHADOW,
      whiteSpace: "nowrap",
    }}
  >
    <div
      style={{
        fontFamily: DISPLAY_FONT,
        fontWeight: 700,
        fontSize: TYPE.label + 6,
        color: E2.white,
        lineHeight: 1.05,
      }}
    >
      {title}
    </div>
    <div
      style={{
        marginTop: 6,
        fontFamily: DATA_FONT,
        fontSize: TYPE.small + 2,
        color,
        fontWeight: 600,
        letterSpacing: 0.5,
      }}
    >
      {sub}
    </div>
  </div>
);
