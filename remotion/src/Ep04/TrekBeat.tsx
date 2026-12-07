import React, { useMemo } from "react";
import { AbsoluteFill, Img, interpolate, random, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Grain } from "../brand/Atmosphere";
import { clamp, DATA_FONT, DISPLAY_FONT, HEIGHT, WIDTH } from "../brand/theme";
import { TagLine } from "./Cards04";
import { lonLat, TREK_KM_WIDE, TREK_SRC, type LonLat } from "./geo";
import { E4, ramp, reveal, span, tail, TEXT_SHADOW, TYPE } from "./style";

// RG_MAP_TREK map beats (shots.md #6b, #15, #44, #46, #56, #71, #83b, #86b, #89, #93, #94,
// #95, #96b, #108) on the real J632 mosaic (trek_base.jpg). One component, JSON props:
// every place is [lon, lat]; every time is seconds from the beat's start.
// Rules: every place that is not exact is a soft zone with "approx."; her route is not
// known, so no line is drawn as her exact route; at most three labels on screen.

const W = WIDTH;
const H = HEIGHT;

type Color = "water" | "amber" | "ice" | "green";
const COL: Record<Color, string> = { water: E4.water, amber: E4.amber, ice: E4.iceDim, green: E4.canopyLine };

export type TrekBeatProps = {
  base: "map" | "canopy";
  dim: number; // extra darkness 0..1
  fadeFromBlack: number; // seconds the map takes to fade up from black (0 = normal fade)
  zoom: [number, number];
  focus: LonLat; // the point the camera pushes toward
  zones: {
    at: LonLat;
    rxKm: number;
    ryKm: number;
    rotate: number;
    kind: "approx" | "faint" | "area";
    label: string;
    in: number;
    out: number | null; // fade out from this time (null = stays)
    outSecs: number;
    grow: { rxKm: number; ryKm: number; at: number; secs: number; label: string } | null;
  }[];
  lines: {
    points: LonLat[];
    in: number;
    draw: number;
    style: "solid" | "dashed" | "flow";
    color: Color;
    width: number;
    arrow: boolean;
    hesitate: boolean; // draw, pull back, then go on (the hoatzin turn)
    stopAt: number; // fraction of the path where the line stops (1 = all of it)
    out: number | null;
  }[];
  markers: { kind: "x" | "dot" | "hut" | "glint"; at: LonLat; in: number; out: number | null; label: string; side: "above" | "below" | "right" | "left" }[];
  planes: { path: LonLat[]; in: number; secs: number; label: string; trail: boolean; out: number | null }[];
  rings: { at: LonLat; radiusKm: number; in: number; grow: number; label: string; pulse?: boolean }[]; // pulse: a sound ring (#71)
  labels: { text: string; at: LonLat; in: number; out: number | null; style: "place" | "river" | "caps" | "big" | "name" }[];
  edges: { text: string; toward: LonLat; in: number }[]; // off-map places: an arrow at the frame edge
  tag: { text: string; at: number } | null;
  durationSeconds: number;
};

// ---- camera: zoom `z`, centred on focus `f` as far as the map edges allow (no black edges) ----
const camCentre = (f: [number, number], z: number): [number, number] => [
  Math.min(1 - 0.5 / z, Math.max(0.5 / z, f[0])),
  Math.min(1 - 0.5 / z, Math.max(0.5 / z, f[1])),
];
const project = (p: LonLat, z: number, c: [number, number]) => {
  const [x, y] = lonLat(p[0], p[1]);
  return [W * (0.5 + (x - c[0]) * z), H * (0.5 + (y - c[1]) * z)] as [number, number];
};
const kmPx = (km: number, z: number) => (km / TREK_KM_WIDE) * W * z;

const segLengths = (pts: [number, number][]) => {
  const L: number[] = [0];
  for (let i = 1; i < pts.length; i++) L.push(L[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  return L;
};
// The first `t` (0..1) of a polyline, plus the heading at its end.
export const partial = (pts: [number, number][], t: number) => {
  const L = segLengths(pts);
  const total = L[L.length - 1] || 1;
  const want = Math.max(0, Math.min(1, t)) * total;
  const out: [number, number][] = [pts[0]];
  let ang = pts.length > 1 ? Math.atan2(pts[1][1] - pts[0][1], pts[1][0] - pts[0][0]) : 0;
  for (let i = 1; i < pts.length; i++) {
    ang = Math.atan2(pts[i][1] - pts[i - 1][1], pts[i][0] - pts[i - 1][0]);
    if (L[i] <= want) {
      out.push(pts[i]);
      continue;
    }
    const k = (want - L[i - 1]) / (L[i] - L[i - 1] || 1);
    out.push([pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * k, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * k]);
    break;
  }
  return { pts: out, ang, end: out[out.length - 1] };
};
const d = (pts: [number, number][]) => pts.map(([x, y], i) => `${i ? "L" : "M"}${x.toFixed(1)} ${y.toFixed(1)}`).join(" ");

// ---- icons ----
export const PlaneIcon: React.FC<{ x: number; y: number; ang: number; s?: number; o?: number }> = ({ x, y, ang, s = 1, o = 1 }) => (
  <g transform={`translate(${x} ${y}) rotate(${(ang * 180) / Math.PI}) scale(${s})`} opacity={o}>
    {/* small high-wing plane, top view, pointing +x */}
    <path d="M 20 0 L 8 -3 L 4 -26 L -2 -26 L -1 -3 L -14 -2.5 L -17 -10 L -21 -10 L -19 0 L -21 10 L -17 10 L -14 2.5 L -1 3 L -2 26 L 4 26 L 8 3 Z" fill={E4.ice} stroke="#0A111B" strokeWidth={1.5} strokeLinejoin="round" />
  </g>
);
const Hut: React.FC<{ x: number; y: number; o: number }> = ({ x, y, o }) => (
  <g transform={`translate(${x} ${y})`} opacity={o}>
    <circle r={30} fill={E4.night} opacity={0.55} />
    <path d="M -16 2 L 0 -14 L 16 2 Z" fill={E4.amber} />
    <rect x={-11} y={2} width={22} height={13} fill="none" stroke={E4.amber} strokeWidth={3} />
  </g>
);

// ---- procedural canopy from above (#94) ----
const Canopy: React.FC = () => {
  const crowns = useMemo(
    () =>
      new Array(1100).fill(0).map((_, i) => ({
        x: random(`cx${i}`) * W,
        y: random(`cy${i}`) * H,
        r: 16 + random(`cr${i}`) * random(`cq${i}`) * 52,
        g: random(`cg${i}`),
      })),
    [],
  );
  return (
    <AbsoluteFill style={{ backgroundColor: "#0B1A12" }}>
      <svg width={W} height={H}>
        <defs>
          {/* light from the upper left: each crown lit off-centre, fading into shadow */}
          <radialGradient id="crown-l" cx="38%" cy="35%" r="65%">
            <stop offset="0%" stopColor="#3B5E3F" />
            <stop offset="65%" stopColor="#23402A" />
            <stop offset="100%" stopColor="#14281B" stopOpacity={0.2} />
          </radialGradient>
          <radialGradient id="crown-d" cx="38%" cy="35%" r="65%">
            <stop offset="0%" stopColor="#2C4A31" />
            <stop offset="70%" stopColor="#192F1F" />
            <stop offset="100%" stopColor="#0E1D14" stopOpacity={0.2} />
          </radialGradient>
        </defs>
        <g style={{ filter: "blur(1.4px)" }}>
          {crowns.map((c, i) => (
            <circle key={i} cx={c.x} cy={c.y} r={c.r} fill={c.g > 0.45 ? "url(#crown-l)" : "url(#crown-d)"} />
          ))}
        </g>
      </svg>
      <AbsoluteFill style={{ backgroundColor: "#0A1410", opacity: 0.25 }} />
    </AbsoluteFill>
  );
};

const Label: React.FC<{ text: string; x: number; y: number; o: number; style: TrekBeatProps["labels"][number]["style"] }> = ({ text, x, y, o, style }) => {
  const big = style === "big";
  const name = style === "name";
  return (
    <div
      style={{
        position: "absolute",
        left: x - 500,
        width: 1000,
        top: y - (big ? 60 : 22),
        textAlign: "center",
        pointerEvents: "none",
      }}
    >
      <span
        style={{
          display: "inline-block",
          fontFamily: big ? DISPLAY_FONT : DATA_FONT,
          fontWeight: big ? 700 : style === "caps" || name ? 600 : 400,
          fontStyle: style === "river" ? "italic" : "normal",
          fontSize: big ? 96 : style === "caps" ? TYPE.small + 2 : TYPE.small + 4,
          letterSpacing: big ? 10 : style === "caps" ? 7 : 0.6,
          textTransform: big || style === "caps" ? "uppercase" : "none",
          color: big ? E4.amber : style === "river" ? "#A9D2F2" : E4.ice,
          textShadow: TEXT_SHADOW,
          whiteSpace: "nowrap",
          padding: name ? "6px 18px 8px" : undefined,
          borderLeft: name ? `3px solid ${E4.amber}` : undefined,
          background: name ? "rgba(6,10,18,0.6)" : undefined,
          ...reveal(o, 8, 6),
        }}
      >
        {text}
      </span>
    </div>
  );
};

export const TrekBeat: React.FC<TrekBeatProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const t = frame / fps;
  const z = interpolate(frame, [0, durationInFrames - 1], p.zoom, clamp);
  const c = camCentre(lonLat(p.focus[0], p.focus[1]), z);
  const P = (q: LonLat) => project(q, z, c);
  const fadeIn = p.fadeFromBlack > 0 ? span(frame, fps, 0, p.fadeFromBlack) : interpolate(frame, [0, 0.4 * fps], [0, 1], clamp);
  const edge = fadeIn * tail(frame, fps, durationInFrames, 0.4);
  const outF = (out: number | null, secs = 0.6) => (out === null ? 1 : 1 - ramp(frame, fps, out, secs));

  return (
    <AbsoluteFill style={{ backgroundColor: E4.night, overflow: "hidden" }}>
      <AbsoluteFill style={{ opacity: edge }}>
        {p.base === "map" ? (
          <AbsoluteFill style={{ transform: `translate(${(0.5 - c[0] * z) * W}px, ${(0.5 - c[1] * z) * H}px) scale(${z})`, transformOrigin: "0 0" }}>
            <Img
              src={staticFile(TREK_SRC)}
              style={{ width: "100%", height: "100%", objectFit: "cover", filter: "grayscale(0.35) brightness(0.68) contrast(1.18) sepia(0.15)" }}
            />
            <AbsoluteFill style={{ backgroundColor: E4.navy, mixBlendMode: "multiply", opacity: 0.45 }} />
          </AbsoluteFill>
        ) : (
          <AbsoluteFill style={{ transform: `scale(${z})` }}>
            <Canopy />
          </AbsoluteFill>
        )}
        {p.dim > 0 ? <AbsoluteFill style={{ backgroundColor: "#000", opacity: p.dim }} /> : null}

        <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
          <defs>
            <radialGradient id="tb-approx">
              <stop offset="0%" stopColor={E4.iceDim} stopOpacity={0.34} />
              <stop offset="72%" stopColor={E4.iceDim} stopOpacity={0.12} />
              <stop offset="100%" stopColor={E4.iceDim} stopOpacity={0} />
            </radialGradient>
            <radialGradient id="tb-area">
              <stop offset="0%" stopColor={E4.canopyLine} stopOpacity={0.42} />
              <stop offset="80%" stopColor={E4.canopyLine} stopOpacity={0.24} />
              <stop offset="100%" stopColor={E4.canopyLine} stopOpacity={0.05} />
            </radialGradient>
            <radialGradient id="tb-halo">
              <stop offset="0%" stopColor={E4.amber} stopOpacity={0.55} />
              <stop offset="100%" stopColor={E4.amber} stopOpacity={0} />
            </radialGradient>
          </defs>

          {p.zones.map((zn, i) => {
            const [cx, cy] = P(zn.at);
            const g = zn.grow ? span(frame, fps, zn.grow.at, zn.grow.at + zn.grow.secs) : 0;
            const rx = kmPx(zn.rxKm + (zn.grow ? (zn.grow.rxKm - zn.rxKm) * g : 0), z);
            const ry = kmPx(zn.ryKm + (zn.grow ? (zn.grow.ryKm - zn.ryKm) * g : 0), z);
            const o = ramp(frame, fps, zn.in, 0.8) * outF(zn.out, zn.outSecs);
            const area = zn.kind === "area";
            return (
              <g key={i} opacity={o} transform={`rotate(${zn.rotate} ${cx} ${cy})`}>
                <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill={area ? "url(#tb-area)" : "url(#tb-approx)"} opacity={zn.kind === "faint" ? 0.55 : 1} />
                <ellipse
                  cx={cx}
                  cy={cy}
                  rx={rx * (area ? 1 : 0.82)}
                  ry={ry * (area ? 1 : 0.82)}
                  fill="none"
                  stroke={area ? E4.canopyLine : E4.iceDim}
                  strokeOpacity={zn.kind === "faint" ? 0.55 : 0.7}
                  strokeWidth={area ? 2.5 : 2.5}
                  strokeDasharray={area ? undefined : zn.kind === "faint" ? "10 12" : "1 11"}
                  strokeLinecap="round"
                />
              </g>
            );
          })}

          {p.rings.map((r, i) => {
            const [cx, cy] = P(r.at);
            const g = span(frame, fps, r.in, r.in + r.grow);
            if (r.pulse) {
              const ph = ((t - r.in) / 1.6) % 1;
              const on = ramp(frame, fps, r.in, 0.5);
              return (
                <g key={i} opacity={on}>
                  {t >= r.in ? <circle cx={cx} cy={cy} r={kmPx(r.radiusKm, z) * (0.2 + 0.8 * ph)} fill="none" stroke={E4.ice} strokeWidth={3} opacity={1 - ph} /> : null}
                  <circle cx={cx} cy={cy} r={8} fill={E4.ice} />
                </g>
              );
            }
            return (
              <circle key={i} cx={cx} cy={cy} r={kmPx(r.radiusKm, z) * g} fill="none" stroke={E4.amber} strokeWidth={3} strokeDasharray="14 10" opacity={0.85 * ramp(frame, fps, r.in, 0.4)} />
            );
          })}

          {p.lines.map((ln, i) => {
            const pts = ln.points.map(P);
            let prog = span(frame, fps, ln.in, ln.in + ln.draw);
            if (ln.hesitate) {
              // draw half way, pull back, stop, then go on to the end
              prog = interpolate(t, [ln.in, ln.in + ln.draw * 0.4, ln.in + ln.draw * 0.6, ln.in + ln.draw * 0.75, ln.in + ln.draw], [0, 0.5, 0.32, 0.32, 1], clamp);
            }
            prog *= ln.stopAt;
            const part = partial(pts, prog);
            const o = ramp(frame, fps, ln.in, 0.3) * outF(ln.out);
            const col = COL[ln.color];
            const dash = ln.style === "dashed" ? "12 12" : ln.style === "flow" ? "18 22" : undefined;
            const offset = ln.style === "flow" ? -t * 120 : 0;
            const a = part.ang;
            const [ex, ey] = part.end;
            return (
              <g key={i} opacity={o}>
                <path d={d(part.pts)} fill="none" stroke="#0C141F" strokeOpacity={0.6} strokeWidth={ln.width + 6} strokeLinecap="round" strokeLinejoin="round" />
                <path d={d(part.pts)} fill="none" stroke={col} strokeOpacity={0.25} strokeWidth={ln.width + 9} strokeLinecap="round" strokeLinejoin="round" />
                <path d={d(part.pts)} fill="none" stroke={col} strokeWidth={ln.width} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={dash} strokeDashoffset={offset} />
                {ln.arrow && prog > 0.02 ? (
                  <path
                    d={`M ${ex - 22 * Math.cos(a - 0.5)} ${ey - 22 * Math.sin(a - 0.5)} L ${ex} ${ey} L ${ex - 22 * Math.cos(a + 0.5)} ${ey - 22 * Math.sin(a + 0.5)}`}
                    fill="none"
                    stroke={col}
                    strokeWidth={ln.width + 1}
                    strokeLinecap="round"
                    strokeLinejoin="round"
                  />
                ) : null}
              </g>
            );
          })}

          {p.markers.map((m, i) => {
            const [x, y] = P(m.at);
            const o = ramp(frame, fps, m.in, 0.6) * outF(m.out);
            if (m.kind === "hut") return <Hut key={i} x={x} y={y} o={o} />;
            if (m.kind === "x")
              return (
                <g key={i} opacity={o} transform={`translate(${x} ${y})`}>
                  <path d="M -9 -9 L 9 9 M 9 -9 L -9 9" stroke={E4.iceDim} strokeWidth={3} strokeLinecap="round" />
                </g>
              );
            if (m.kind === "glint") {
              // a tiny metallic glint: a quick flash, then a faint point
              const k = interpolate(t, [m.in, m.in + 0.25, m.in + 0.9], [0, 1, 0.35], clamp) * outF(m.out);
              return (
                <g key={i} opacity={k} transform={`translate(${x} ${y})`}>
                  <circle r={26 * k} fill="#FFFFFF" opacity={0.25} />
                  <path d="M 0 -22 L 3 -3 L 22 0 L 3 3 L 0 22 L -3 3 L -22 0 L -3 -3 Z" fill="#F6FAFF" transform={`scale(${0.6 + 0.6 * k})`} />
                </g>
              );
            }
            return (
              <g key={i} opacity={o} transform={`translate(${x} ${y})`}>
                <circle r={50} fill="url(#tb-halo)" />
                <circle r={12.5} fill={E4.night} opacity={0.85} />
                <circle r={9} fill={E4.amber} />
              </g>
            );
          })}

          {p.planes.map((pl, i) => {
            const pts = pl.path.map(P);
            const k = span(frame, fps, pl.in, pl.in + pl.secs);
            const part = partial(pts, k);
            const o = ramp(frame, fps, pl.in, 0.4) * outF(pl.out);
            return (
              <g key={i} opacity={o}>
                {pl.trail ? <path d={d(part.pts)} fill="none" stroke={E4.iceDim} strokeOpacity={0.6} strokeWidth={2.5} strokeDasharray="6 10" strokeLinecap="round" /> : null}
                <PlaneIcon x={part.end[0]} y={part.end[1]} ang={part.ang} s={1.3} />
              </g>
            );
          })}
        </svg>

        {/* labels (HTML, never scaled with the map) */}
        {p.zones.map((zn, i) => {
          if (!zn.label) return null;
          const [cx, cy] = P(zn.at);
          const g = zn.grow ? span(frame, fps, zn.grow.at, zn.grow.at + zn.grow.secs) : 0;
          const ry = kmPx(zn.ryKm + (zn.grow ? (zn.grow.ryKm - zn.ryKm) * g : 0), z);
          const o = ramp(frame, fps, zn.in + 0.2, 0.6) * outF(zn.out, zn.outSecs);
          const swap = zn.grow && zn.grow.label ? ramp(frame, fps, zn.grow.at + zn.grow.secs * 0.5, 0.5) : 0;
          return (
            <React.Fragment key={i}>
              <Label text={zn.label} x={cx} y={cy - ry - 34} o={o * (1 - swap)} style="place" />
              {zn.grow && zn.grow.label ? <Label text={zn.grow.label} x={cx} y={cy - ry - 34} o={o * swap} style="place" /> : null}
            </React.Fragment>
          );
        })}
        {p.rings.map((r, i) =>
          r.label ? <Label key={i} text={r.label} x={P(r.at)[0]} y={P(r.at)[1] - kmPx(r.radiusKm, z) - 34} o={ramp(frame, fps, r.in + r.grow * 0.7, 0.6)} style="caps" /> : null,
        )}
        {p.markers.map((m, i) => {
          if (!m.label) return null;
          const [x, y] = P(m.at);
          const dx = m.side === "right" ? 180 : m.side === "left" ? -180 : 0;
          const dy = m.side === "above" ? -56 : m.side === "below" ? 56 : 0;
          return <Label key={i} text={m.label} x={x + dx} y={y + dy} o={ramp(frame, fps, m.in + 0.3, 0.6) * outF(m.out)} style="place" />;
        })}
        {p.planes.map((pl, i) => {
          if (!pl.label) return null;
          const part = partial(pl.path.map(P), span(frame, fps, pl.in, pl.in + pl.secs));
          return <Label key={i} text={pl.label} x={part.end[0]} y={part.end[1] - 74} o={ramp(frame, fps, pl.in + 0.5, 0.6) * outF(pl.out)} style="name" />;
        })}
        {p.labels.map((l, i) => {
          const [x, y] = P(l.at);
          return <Label key={i} text={l.text} x={x} y={y} o={ramp(frame, fps, l.in, 0.6) * outF(l.out)} style={l.style} />;
        })}
        {p.edges.map((e, i) => {
          // place the arrow where the line from the focus to the off-map place leaves the frame
          const [tx, ty] = P(e.toward);
          const cx = W / 2;
          const cy = H / 2;
          const k = Math.min(Math.abs((W / 2 - 150) / (tx - cx || 1)), Math.abs((H / 2 - 120) / (ty - cy || 1)), 1);
          const x = cx + (tx - cx) * k;
          const y = cy + (ty - cy) * k;
          const ang = Math.atan2(ty - cy, tx - cx);
          const o = ramp(frame, fps, e.in, 0.6);
          return (
            <React.Fragment key={i}>
              <svg width={W} height={H} style={{ position: "absolute", inset: 0, opacity: o }}>
                <g transform={`translate(${x} ${y}) rotate(${(ang * 180) / Math.PI})`}>
                  <path d="M -18 -14 L 4 0 L -18 14" fill="none" stroke={E4.ice} strokeWidth={4} strokeLinecap="round" strokeLinejoin="round" />
                </g>
              </svg>
              <Label text={e.text} x={x - Math.cos(ang) * 40} y={y - Math.sin(ang) * 40 + 48} o={o} style="place" />
            </React.Fragment>
          );
        })}
      </AbsoluteFill>
      {p.tag ? <TagLine text={p.tag.text} o={ramp(frame, fps, p.tag.at, 0.6) * tail(frame, fps, durationInFrames, 0.5)} /> : null}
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

// Default (empty) beat, merged under each item's props.
export const TREK_BEAT_DEFAULTS: Omit<TrekBeatProps, "focus" | "durationSeconds"> = {
  base: "map",
  dim: 0,
  fadeFromBlack: 0,
  zoom: [1, 1.04],
  zones: [],
  lines: [],
  markers: [],
  planes: [],
  rings: [],
  labels: [],
  edges: [],
  tag: null,
};
