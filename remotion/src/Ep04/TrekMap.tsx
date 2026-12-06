import React, { useMemo } from "react";
import { AbsoluteFill, Img, interpolate, random, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { z } from "zod";
import { Grain } from "../brand/Atmosphere";
import { clamp, DATA_FONT, WIDTH, HEIGHT } from "../brand/theme";
import { E4, ramp, reveal, TEXT_SHADOW, TYPE } from "./style";

// RG_MAP_TREK: the recurring route map (shots.md). Built here for the G3 map beats
// (#66b, #76) and reusable for the other RG_MAP_TREK rows.
//
// BASE LAYER SWAP. `mapSrc` = "" draws a schematic PLACEHOLDER (dark land, three
// rivers) with a small "placeholder" tag, so it can never slip into a final render
// unnoticed. When the 1951–52 DMA sheets M3 (Puerto Inca) + M4 (Yuyapichis) are
// downloaded and joined into one dark-graded JPEG under remotion/public/, set `mapSrc`
// to it (e.g. "episodes/04/map/m3m4_join.jpg") and RE-PIN every x/y below on that image:
// the placeholder positions are schematic only (not surveyed, not to be published).
//
// All positions are fractions of the 1920x1080 frame (0..1), so a new base image only
// needs new numbers, not new code. Every place that is not exact is a soft zone with
// "approx." (playbook). Her marker is a position marker, never a figure.

const pt = z.tuple([z.number(), z.number()]);
const zone = z.object({
  x: z.number(),
  y: z.number(),
  rx: z.number(),
  ry: z.number(),
  label: z.string(),
  at: z.number().min(0),
});

export const trekMapSchema = z.object({
  mapSrc: z.string(),
  // Schematic rivers, drawn only in placeholder mode (the topo sheet has its own).
  placeholderRivers: z.array(z.object({ points: z.array(pt), width: z.number() })),
  // Lines drawn in both modes (e.g. her creek, highlighted thin blue).
  highlights: z.array(z.object({ points: z.array(pt), width: z.number(), at: z.number().min(0) })),
  crashZone: zone.nullable(),
  search: zone
    .extend({ fadeAt: z.number().min(0), fadeSeconds: z.number().min(0.1) })
    .nullable(),
  marker: z.object({ x: z.number(), y: z.number(), at: z.number().min(0) }).nullable(),
  // At most four on screen (GRAPHICS_PROPOSAL "Route map"); keep to three where possible.
  labels: z.array(z.object({ text: z.string(), x: z.number(), y: z.number(), at: z.number().min(0) })).max(4),
  // Slow drift so the picture moves during a HOLD (pause rule, playbook).
  zoom: z.tuple([z.number(), z.number()]),
  focus: pt,
  durationSeconds: z.number().min(1).max(60),
  // Optional slow ring breathing out from her marker. Off by default: in G3a nothing
  // but the camera moves.
  markerPulse: z.boolean().optional(),
});
export type TrekMapProps = z.infer<typeof trekMapSchema>;

const W = WIDTH;
const H = HEIGHT;

// Smooth path through the points (quadratic through midpoints): rivers bend, not kink.
const path = (pts: [number, number][]) => {
  const P = pts.map(([x, y]) => [x * W, y * H]);
  if (P.length < 3) return P.map(([x, y], i) => `${i === 0 ? "M" : "L"}${x.toFixed(1)} ${y.toFixed(1)}`).join(" ");
  let d = `M${P[0][0].toFixed(1)} ${P[0][1].toFixed(1)}`;
  for (let i = 1; i < P.length - 1; i++) {
    const mx = (P[i][0] + P[i + 1][0]) / 2;
    const my = (P[i][1] + P[i + 1][1]) / 2;
    d += ` Q${P[i][0].toFixed(1)} ${P[i][1].toFixed(1)} ${mx.toFixed(1)} ${my.toFixed(1)}`;
  }
  const L = P[P.length - 1];
  return `${d} L${L[0].toFixed(1)} ${L[1].toFixed(1)}`;
};

// Placeholder relief: a few invented hills as wobbly contour rings. Decorative only,
// it gives the stand-in the feel of a topo sheet; none of it is real terrain.
const HILLS: [number, number, number][] = [
  [0.1, 0.16, 230],
  [0.44, 0.2, 200],
  [0.9, 0.5, 260],
  [0.14, 0.7, 210],
  [0.86, 0.9, 190],
  [0.4, 0.68, 150],
];
const contourRings = () => {
  const rings: { d: string; major: boolean }[] = [];
  HILLS.forEach(([hx, hy, R], h) => {
    const p1 = random(`hill-a-${h}`) * 6.28;
    const p2 = random(`hill-b-${h}`) * 6.28;
    for (let k = 0; k < 6; k++) {
      const r = R * (1 - k * 0.15);
      let d = "";
      for (let i = 0; i <= 72; i++) {
        const a = (i / 72) * Math.PI * 2;
        const rr = r * (1 + 0.16 * Math.sin(3 * a + p1 + k * 0.25) + 0.08 * Math.sin(5 * a + p2 - k * 0.4));
        d += `${i === 0 ? "M" : "L"}${(hx * W + Math.cos(a) * rr * 1.25).toFixed(1)} ${(hy * H + Math.sin(a) * rr).toFixed(1)} `;
      }
      rings.push({ d: `${d}Z`, major: k % 3 === 0 });
    }
  });
  return rings;
};

export const MapBase: React.FC<{ mapSrc: string; rivers: TrekMapProps["placeholderRivers"] }> = ({
  mapSrc,
  rivers,
}) => {
  const rings = useMemo(contourRings, []);
  if (mapSrc) {
    return (
      <AbsoluteFill>
        <Img
          src={staticFile(mapSrc)}
          style={{
            width: "100%",
            height: "100%",
            objectFit: "cover",
            filter: "grayscale(0.35) brightness(0.68) contrast(1.18) sepia(0.15)",
          }}
        />
        {/* Dark navy grade: the sheet reads as a map, not as a document to study. */}
        <AbsoluteFill style={{ backgroundColor: E4.navy, mixBlendMode: "multiply", opacity: 0.45 }} />
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill
      style={{ background: `radial-gradient(ellipse 110% 95% at 42% 42%, #243140 0%, ${E4.mapLand} 45%, ${E4.mapPaper} 100%)` }}
    >
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <radialGradient id="map-hill">
            <stop offset="0%" stopColor="#6F8296" stopOpacity={0.16} />
            <stop offset="100%" stopColor="#6F8296" stopOpacity={0} />
          </radialGradient>
          <pattern id="map-grid" width={160} height={160} patternUnits="userSpaceOnUse">
            <path d="M 160 0 L 0 0 L 0 160" fill="none" stroke={E4.slate} strokeOpacity={0.1} strokeWidth={1} />
            <path d="M -7 0 L 7 0 M 0 -7 L 0 7" stroke={E4.slate} strokeOpacity={0.4} strokeWidth={1.5} />
          </pattern>
        </defs>
        {/* soft hill shading under the contours */}
        {HILLS.map(([hx, hy, R], i) => (
          <ellipse key={i} cx={hx * W} cy={hy * H} rx={R * 1.5} ry={R * 1.2} fill="url(#map-hill)" />
        ))}
        {rings.map((r, i) => (
          <path key={i} d={r.d} fill="none" stroke="#7C8EA2" strokeOpacity={r.major ? 0.2 : 0.11} strokeWidth={r.major ? 1.6 : 1.1} />
        ))}
        {/* Graticule, a nod to a topo sheet. */}
        <rect x={0} y={0} width={W} height={H} fill="url(#map-grid)" />
        {/* Rivers: dark casing, then water */}
        {rivers.map((r, i) => (
          <path key={`c${i}`} d={path(r.points)} fill="none" stroke="#0C141F" strokeOpacity={0.7} strokeWidth={r.width + 7} strokeLinecap="round" strokeLinejoin="round" />
        ))}
        {rivers.map((r, i) => (
          <path key={i} d={path(r.points)} fill="none" stroke={E4.mapRiver} strokeOpacity={0.72} strokeWidth={r.width} strokeLinecap="round" strokeLinejoin="round" />
        ))}
        {rivers.map((r, i) =>
          r.width >= 8 ? (
            <path key={`l${i}`} d={path(r.points)} fill="none" stroke="#A9CBE6" strokeOpacity={0.3} strokeWidth={r.width * 0.3} strokeLinecap="round" strokeLinejoin="round" />
          ) : null,
        )}
      </svg>
    </AbsoluteFill>
  );
};

const SoftZone: React.FC<{ z: z.infer<typeof zone>; color: string; opacity: number; kind: "approx" | "search" }> = ({
  z: s,
  color,
  opacity,
  kind,
}) => {
  const id = `g-${kind}-${Math.round(s.x * 1000)}`;
  const cx = s.x * W;
  const cy = s.y * H;
  const rx = s.rx * W;
  const ry = s.ry * H;
  return (
    <g opacity={opacity}>
      <defs>
        <radialGradient id={id}>
          <stop offset="0%" stopColor={color} stopOpacity={kind === "search" ? 0.26 : 0.34} />
          <stop offset="72%" stopColor={color} stopOpacity={kind === "search" ? 0.17 : 0.13} />
          <stop offset="100%" stopColor={color} stopOpacity={0} />
        </radialGradient>
        {kind === "search" ? (
          <>
            <pattern id={`${id}-hatch`} width={22} height={22} patternUnits="userSpaceOnUse" patternTransform="rotate(38)">
              <line x1={0} y1={0} x2={0} y2={22} stroke={color} strokeOpacity={0.5} strokeWidth={2} />
            </pattern>
            <radialGradient id={`${id}-m`}>
              <stop offset="55%" stopColor="#fff" stopOpacity={1} />
              <stop offset="100%" stopColor="#fff" stopOpacity={0} />
            </radialGradient>
            <mask id={`${id}-mask`}>
              <ellipse cx={cx} cy={cy} rx={rx * 0.9} ry={ry * 0.9} fill={`url(#${id}-m)`} />
            </mask>
          </>
        ) : null}
      </defs>
      <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill={`url(#${id})`} />
      {kind === "search" ? (
        // A searched area: pale hatching with a soft edge, never a hard boundary.
        <rect x={cx - rx} y={cy - ry} width={rx * 2} height={ry * 2} fill={`url(#${id}-hatch)`} mask={`url(#${id}-mask)`} />
      ) : (
        <ellipse
          cx={cx}
          cy={cy}
          rx={rx * 0.82}
          ry={ry * 0.82}
          fill="none"
          stroke={color}
          strokeOpacity={0.7}
          strokeWidth={2.5}
          strokeDasharray="1 11"
          strokeLinecap="round"
        />
      )}
    </g>
  );
};

const MapLabel: React.FC<{ text: string; x: number; y: number; o: number; fade?: number; caps?: boolean; color?: string }> = ({
  text,
  x,
  y,
  o,
  fade = 1,
  caps = false,
  color = E4.ice,
}) => (
  <div
    style={{
      position: "absolute",
      left: x * W - 400,
      width: 800,
      textAlign: "center",
      top: y * H - 24,
      fontFamily: DATA_FONT,
      fontWeight: caps ? 600 : 400,
      fontSize: caps ? TYPE.small + 2 : TYPE.small + 4,
      letterSpacing: caps ? 7 : 0.6,
      textTransform: caps ? "uppercase" : "none",
      color,
      textShadow: TEXT_SHADOW,
      whiteSpace: "nowrap",
      ...reveal(o, 8, 6),
      opacity: o * fade,
    }}
  >
    {text}
  </div>
);

export const TrekMap: React.FC<TrekMapProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const fade = interpolate(frame, [0, 0.4 * fps, durationInFrames - 0.4 * fps, durationInFrames - 1], [0, 1, 1, 0], clamp);
  const zoom = interpolate(frame, [0, durationInFrames - 1], p.zoom, clamp);
  const [fx, fy] = p.focus;

  const searchIn = p.search ? ramp(frame, fps, p.search.at, 0.6) : 0;
  const searchOut = p.search ? ramp(frame, fps, p.search.fadeAt, p.search.fadeSeconds) : 0;
  const searchOpacity = searchIn * (1 - searchOut);
  const mk = p.marker ? ramp(frame, fps, p.marker.at, 0.8) : 0;
  const pulseT = p.marker ? ((frame / fps - p.marker.at) % 2.4) / 2.4 : 0;

  return (
    <AbsoluteFill style={{ backgroundColor: E4.night, overflow: "hidden" }}>
      <AbsoluteFill style={{ opacity: fade }}>
        <AbsoluteFill style={{ transform: `scale(${zoom})`, transformOrigin: `${fx * 100}% ${fy * 100}%` }}>
          <MapBase mapSrc={p.mapSrc} rivers={p.placeholderRivers} />
          <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
            <defs>
              <radialGradient id="map-marker-halo">
                <stop offset="0%" stopColor={E4.amber} stopOpacity={0.5} />
                <stop offset="45%" stopColor={E4.amber} stopOpacity={0.16} />
                <stop offset="100%" stopColor={E4.amber} stopOpacity={0} />
              </radialGradient>
            </defs>
            {p.crashZone ? (
              <SoftZone z={p.crashZone} color={E4.iceDim} opacity={ramp(frame, fps, p.crashZone.at, 0.8)} kind="approx" />
            ) : null}
            {p.search ? <SoftZone z={p.search} color={E4.water} opacity={searchOpacity} kind="search" /> : null}
            {p.highlights.map((h, i) => {
              const o = ramp(frame, fps, h.at, 0.8);
              return (
                <g key={i} opacity={o}>
                  <path d={path(h.points)} fill="none" stroke="#0C141F" strokeOpacity={0.6} strokeWidth={h.width + 6} strokeLinecap="round" strokeLinejoin="round" />
                  <path d={path(h.points)} fill="none" stroke={E4.water} strokeOpacity={0.28} strokeWidth={h.width + 9} strokeLinecap="round" strokeLinejoin="round" />
                  <path d={path(h.points)} fill="none" stroke={E4.water} strokeWidth={h.width + 0.5} strokeLinecap="round" strokeLinejoin="round" />
                </g>
              );
            })}
            {p.marker ? (
              <g opacity={mk} transform={`translate(${p.marker.x * W} ${p.marker.y * H})`}>
                <circle r={58} fill="url(#map-marker-halo)" />
                {p.markerPulse ? (
                  <circle r={14 + pulseT * 40} fill="none" stroke={E4.amber} strokeWidth={2} opacity={0.5 * (1 - pulseT)} />
                ) : null}
                <circle r={20 + (1 - mk) * 26} fill="none" stroke={E4.amber} strokeOpacity={0.75} strokeWidth={2} />
                <circle r={12.5} fill={E4.night} opacity={0.85} />
                <circle r={9} fill={E4.amber} />
                <circle cx={-2.5} cy={-2.5} r={3} fill="#FFE2B0" opacity={0.7} />
              </g>
            ) : null}
          </svg>
          {p.crashZone && p.crashZone.label ? (
            <MapLabel
              text={p.crashZone.label}
              x={p.crashZone.x}
              y={p.crashZone.y - p.crashZone.ry - 0.03}
              o={ramp(frame, fps, p.crashZone.at + 0.2, 0.6)}
              fade={0.92}
              color={E4.iceDim}
            />
          ) : null}
          {p.search && p.search.label ? (
            <MapLabel
              text={p.search.label}
              x={p.search.x}
              y={p.search.y + p.search.ry + 0.035}
              o={searchIn}
              fade={1 - searchOut}
              caps
              color="#A9D2F2"
            />
          ) : null}
          {p.labels.map((l, i) => (
            <MapLabel key={i} text={l.text} x={l.x} y={l.y} o={ramp(frame, fps, l.at, 0.6)} />
          ))}
        </AbsoluteFill>
        {p.mapSrc ? null : (
          <div
            style={{
              position: "absolute",
              right: 110,
              top: 110,
              fontFamily: DATA_FONT,
              fontSize: TYPE.small - 4,
              letterSpacing: 4,
              textTransform: "uppercase",
              color: E4.slate,
              opacity: 0.8,
            }}
          >
            placeholder map · swap to M3/M4
          </div>
        )}
      </AbsoluteFill>
      {/* One grade for both base modes: cool top light, heavy corners */}
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(127,183,230,0.05) 0%, rgba(0,0,0,0) 40%, rgba(4,8,14,0.22) 100%), radial-gradient(ellipse 78% 72% at 50% 48%, rgba(0,0,0,0) 52%, rgba(0,0,0,0.62) 100%)",
          pointerEvents: "none",
        }}
      />
      <Grain opacity={0.05} />
    </AbsoluteFill>
  );
};
