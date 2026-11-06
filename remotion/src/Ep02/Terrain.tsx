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
import { Spindrift } from "../brand/Atmosphere";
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
  // Perspective plate (7 Nov 2026 revision): a daylight view of the massif rendered by
  // scripts/terrain_manaslu.py persp. When set, it replaces the tilted relief. Points are in
  // plate pixels; kb = slow push [scale, x %, y %] from -> to over the shot.
  persp: z
    .object({
      src: z.string(),
      size: z.tuple([z.number(), z.number()]),
      summit: z.tuple([z.number(), z.number()]),
      avalanche: z.tuple([z.number(), z.number()]),
      under: z.tuple([z.number(), z.number()]),
      south: z.tuple([z.number(), z.number()]),
      kb: z.object({ from: z.tuple([z.number(), z.number(), z.number()]), to: z.tuple([z.number(), z.number(), z.number()]) }),
      peakLabel: z.string().optional(),
      peakLabelAt: z.number().optional(),
    })
    .optional(),
});

export type TerrainSplitProps = z.infer<typeof terrainSplitSchema>;

const P = 1500; // CSS perspective (px)
const AX = 900; // screen anchor for the focus point
const AY = 730;
const DATUM = 6000;
const K = 0.16; // px per metre above the datum, before perspective

export const TerrainSplit: React.FC<TerrainSplitProps> = (p) => {
  if (p.persp) return <TerrainPersp {...p} />;
  return <TerrainRelief {...p} />;
};

const TerrainRelief: React.FC<TerrainSplitProps> = (p) => {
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

// ---------------------------------------------------------------------------
// Perspective mode: the massif as a mountain (summit pyramid against the sky), with the
// two sites marked on it. Orange = her, near the summit; ice = the ~7,000 m point in the
// C3-C4 band. The dotted level line runs from the avalanche point to the point under the
// summit at 7,000 m; the white dotted line from there to the summit is the 1,100+ m gap.
// ---------------------------------------------------------------------------
const TerrainPersp: React.FC<TerrainSplitProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const q = p.persp!;
  const t = interpolate(frame, [0, Math.max(1, durationInFrames - 1)], [0, 1], clamp);
  const e = t * t * (3 - 2 * t) * 0.4 + t * 0.6;
  const kb = q.kb;
  const sc = kb.from[0] + (kb.to[0] - kb.from[0]) * e;
  const tx = kb.from[1] + (kb.to[1] - kb.from[1]) * e;
  const ty = kb.from[2] + (kb.to[2] - kb.from[2]) * e;
  const base = Math.max(1920 / q.size[0], 1080 / q.size[1]);
  const k = base * sc;
  const ox = 960 - (q.size[0] * k) / 2 - (tx / 100) * 1920;
  const oy = 540 - (q.size[1] * k) / 2 - (ty / 100) * 1080;
  const P2 = (pt: [number, number]) => ({ x: ox + pt[0] * k, y: oy + pt[1] * k });
  const instant = p.variant === "return";
  const preview = p.variant === "preview";
  const at = (x: number) => (instant ? 0 : x);
  const up = ramp(frame, fps, at(p.upper.at), instant ? 0.5 : 0.9);
  const lo = ramp(frame, fps, at(p.lower.at), instant ? 0.5 : 0.9);
  const gap = ramp(frame, fps, at(p.gapAt), 1.0);
  const tag = preview ? 0 : ramp(frame, fps, at(p.tagAt), 0.6);
  const closing = p.closing ? ramp(frame, fps, p.closingAt, 0.8) : 0;
  const labels = preview ? 0 : 1;
  const dim = preview ? 0.75 : 1;
  const plateIn = ramp(frame, fps, 0, 0.8);
  const S = P2(q.summit);
  const A = P2(q.avalanche);
  const U = P2(q.under);
  const So = P2(q.south);
  const peak = q.peakLabel ? ramp(frame, fps, q.peakLabelAt ?? 0.4, 0.8) : 0;
  const box: React.CSSProperties = { background: "rgba(8,17,28,0.62)", padding: "10px 18px 12px", borderRadius: 4 };
  return (
    <AbsoluteFill style={{ backgroundColor: E2.ink, overflow: "hidden" }}>
      <AbsoluteFill style={{ opacity: plateIn }}>
        <Img
          src={staticFile(q.src)}
          style={{ position: "absolute", left: ox, top: oy, width: q.size[0] * k, height: q.size[1] * k, filter: "saturate(0.9) contrast(1.06) brightness(0.92)" }}
        />
        {/* Cold grade + gentle haze drifting across the lower slopes; darker top edge for the kicker. */}
        <AbsoluteFill style={{ backgroundColor: "rgba(20,44,74,0.10)", mixBlendMode: "multiply" }} />
        <AbsoluteFill
          style={{
            background: `radial-gradient(ellipse 70% 22% at ${40 + 12 * Math.sin(frame / 140)}% 78%, rgba(225,235,245,0.32) 0%, rgba(0,0,0,0) 70%), radial-gradient(ellipse 55% 18% at ${70 - 10 * Math.sin(frame / 170)}% 64%, rgba(225,235,245,0.22) 0%, rgba(0,0,0,0) 70%)`,
          }}
        />
        <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(8,17,28,0.55) 0%, rgba(8,17,28,0) 22%, rgba(8,17,28,0) 72%, rgba(8,17,28,0.5) 100%)" }} />
        <Spindrift count={18} opacity={0.22} wind={0.6} />
      </AbsoluteFill>

      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <filter id="glowP" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation="6" />
          </filter>
        </defs>
        {preview ? null : (
          <g opacity={up * 0.9}>
            <line x1={S.x} y1={S.y} x2={S.x + (So.x - S.x) * up} y2={S.y + (So.y - S.y) * up} stroke={E2.white} strokeWidth={2.5} strokeDasharray="2 9" strokeLinecap="round" />
            <Arrowhead from={S} to={So} color={E2.white} o={up} />
          </g>
        )}
        {/* The level line at ~7,000 m and the gap to the summit. */}
        <g opacity={gap * dim}>
          <line x1={A.x} y1={A.y} x2={A.x + (U.x - A.x) * gap} y2={A.y + (U.y - A.y) * gap} stroke={E2.ice} strokeWidth={3} strokeDasharray="3 10" strokeLinecap="round" />
          <line x1={U.x} y1={U.y} x2={U.x} y2={U.y + (S.y - U.y) * gap} stroke={E2.white} strokeWidth={3.5} strokeDasharray="3 10" strokeLinecap="round" />
        </g>
        <Marker at={A} color={E2.ice} o={lo * dim} />
        <Marker at={S} color={E2.orange} o={up * dim} />
      </svg>

      {q.peakLabel ? (
        <div style={{ position: "absolute", left: S.x + 30, top: S.y - 92, opacity: peak, translate: `${interpolate(peak, [0, 1], [-8, 0])}px 0px`, whiteSpace: "nowrap", ...box }}>
          <span style={{ fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: TYPE.label, color: E2.white }}>{q.peakLabel}</span>
        </div>
      ) : null}

      <div style={{ position: "absolute", left: U.x - 34, top: (U.y + S.y) / 2 - 50, transform: "translateX(-100%)", fontFamily: DISPLAY_FONT, fontVariantNumeric: "lining-nums", fontWeight: 700, fontSize: TYPE.display, color: E2.white, opacity: gap * labels, textShadow: TEXT_SHADOW, whiteSpace: "nowrap", ...box, padding: "2px 20px 6px" }}>
        {p.gapText}
      </div>
      <PLabel x={S.x + 34} y={S.y - 20} title={p.upper.label} sub={`${p.upper.sub} · ${p.upper.altText}`} color={E2.orange} o={up * labels} box={box} />
      <PLabel x={A.x + 30} y={A.y + 26} title={p.lower.label} sub={p.lower.altText} color={E2.ice} o={lo * labels} box={box} />
      {preview ? null : (
        <div style={{ position: "absolute", left: So.x + 16, top: So.y - 4, fontFamily: DATA_FONT, fontSize: TYPE.small, color: E2.white, opacity: up * 0.95, textShadow: TEXT_SHADOW, whiteSpace: "nowrap" }}>{p.southText}</div>
      )}
      <div style={{ position: "absolute", left: 160, top: 110, fontFamily: DATA_FONT, ...KICKER_STYLE, color: E2.white, opacity: labels * ramp(frame, fps, 0.2, 0.8), textShadow: TEXT_SHADOW }}>{p.kicker}</div>
      <div style={{ position: "absolute", left: 160, bottom: 120, fontFamily: DATA_FONT, fontSize: TYPE.small + 4, color: E2.white, opacity: tag, display: "flex", alignItems: "center", gap: 16, ...box }}>
        <div style={{ width: 14, height: 14, borderRadius: 7, backgroundColor: E2.ice }} />
        {p.tag}
      </div>
      {p.closing ? (
        <div style={{ position: "absolute", right: 160, bottom: 120, fontFamily: DISPLAY_FONT, fontStyle: "italic", fontSize: TYPE.label + 8, color: E2.white, opacity: closing, ...box }}>{p.closing}</div>
      ) : null}
    </AbsoluteFill>
  );
};

const Marker: React.FC<{ at: { x: number; y: number }; color: string; o: number }> = ({ at, color, o }) => (
  <g opacity={o}>
    <circle cx={at.x} cy={at.y} r={26 * (0.6 + 0.4 * o)} fill={color} opacity={0.4} filter="url(#glowP)" />
    <circle cx={at.x} cy={at.y} r={11} fill={color} stroke="#08111C" strokeWidth={2.5} />
  </g>
);

const PLabel: React.FC<{ x: number; y: number; title: string; sub: string; color: string; o: number; box: React.CSSProperties }> = ({ x, y, title, sub, color, o, box }) =>
  title ? (
    <div style={{ position: "absolute", left: x, top: y - 40, opacity: o, translate: `${interpolate(o, [0, 1], [-10, 0])}px 0px`, whiteSpace: "nowrap", ...box }}>
      <div style={{ fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: TYPE.label + 2, color: E2.white, lineHeight: 1.05 }}>{title}</div>
      <div style={{ marginTop: 6, fontFamily: DATA_FONT, fontSize: TYPE.small + 2, color, fontWeight: 600, letterSpacing: 0.5 }}>{sub}</div>
    </div>
  ) : null;
