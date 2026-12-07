import React, { useMemo } from "react";
import { AbsoluteFill, interpolate, random, useCurrentFrame, useVideoConfig } from "remotion";
import { Grain } from "../brand/Atmosphere";
import { clamp, DATA_FONT, HEIGHT, WIDTH } from "../brand/theme";
import { TagLine } from "./Cards04";
import type { LonLat } from "./geo";
import { E4, ramp, reveal, span, tail, TEXT_SHADOW, TYPE } from "./style";
import { partial, PlaneIcon } from "./TrekBeat";

// RG_MAP_FLIGHT (shots.md #29) and the regional beats off the trek sheets (#91).
// A HAND-DRAWN, APPROXIMATE outline of Peru (not surveyed): the frame carries an
// "approximate route" note whenever a route is drawn. Places are [lon, lat].

const W = WIDTH;
const H = HEIGHT;

// Rough outline of Peru, clockwise from Tumbes (lon, lat). Good to ~20 km: a locator only.
const PERU: LonLat[] = [
  [-80.3, -3.4], [-81.2, -4.4], [-81.3, -5.2], [-80.9, -6.0], [-79.9, -6.9], [-79.0, -8.1], [-78.2, -9.6],
  [-77.6, -11.0], [-77.1, -12.1], [-76.3, -13.5], [-75.9, -14.6], [-75.0, -15.4], [-73.5, -16.3], [-72.0, -17.0],
  [-71.0, -17.8], [-70.4, -18.35], [-69.9, -17.6], [-69.5, -17.0], [-69.0, -16.3], [-69.2, -15.3], [-69.4, -14.4],
  [-68.7, -12.6], [-69.6, -11.0], [-70.6, -11.0], [-70.6, -9.6], [-72.2, -10.0], [-72.9, -9.4], [-73.2, -9.0],
  [-73.0, -7.6], [-73.1, -6.5], [-72.5, -5.2], [-71.4, -4.4], [-70.0, -4.2], [-70.7, -3.8], [-72.0, -2.4],
  [-73.6, -1.3], [-74.3, -0.9], [-75.2, -0.05], [-75.6, -0.4], [-75.3, -1.5], [-76.6, -2.6], [-77.9, -3.0],
  [-78.3, -3.4], [-78.7, -4.6], [-79.5, -4.6], [-80.3, -4.0],
];

export type RegionMapProps = {
  view: { lonW: number; lonE: number; latN: number }; // the frame's width in degrees; height follows 16:9
  drift: number; // slow push, e.g. 1.04 = 4 % over the beat
  route: {
    from: LonLat;
    to: LonLat;
    bend: number; // sideways bow of the arc, as a fraction of its length
    in: number;
    secs: number;
    stopAt: number; // fraction where the plane stops (1 = arrives)
    label: string; // name tag under the plane ("" = none)
  } | null;
  storm: { at: LonLat; in: number; radiusKm: number } | null;
  points: { at: LonLat; label: string; in: number; side: "above" | "below" | "left" | "right" }[];
  callout: { text: string; at: LonLat; in: number } | null;
  note: { text: string; at: number } | null; // bottom-right tag, e.g. "approximate route"
  durationSeconds: number;
};

export const RegionMap: React.FC<RegionMapProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const t = frame / fps;
  const z = interpolate(frame, [0, durationInFrames - 1], [1, p.drift], clamp);
  // equirectangular with cos(lat) on x, uniform px per km
  const midLat = p.view.latN - ((p.view.lonE - p.view.lonW) * (H / W)) / 2;
  const k = Math.cos((midLat * Math.PI) / 180);
  const pxPerDeg = W / ((p.view.lonE - p.view.lonW) * k);
  const P = ([lon, lat]: LonLat): [number, number] => {
    const x = (lon - p.view.lonW) * k * pxPerDeg;
    const y = (p.view.latN - lat) * pxPerDeg;
    return [W / 2 + (x - W / 2) * z, H / 2 + (y - H / 2) * z];
  };
  const kmPx = (km: number) => (km / 111.32) * pxPerDeg * z;
  const edge = interpolate(frame, [0, 0.4 * fps], [0, 1], clamp) * tail(frame, fps, durationInFrames, 0.5);

  const outline = PERU.map(P);
  const outlineD = outline.map(([x, y], i) => `${i ? "L" : "M"}${x.toFixed(1)} ${y.toFixed(1)}`).join(" ") + " Z";

  // route arc (quadratic bow), sampled
  const arc = useMemo(() => {
    if (!p.route) return [] as LonLat[];
    const [a, b] = [p.route.from, p.route.to];
    const mx = (a[0] + b[0]) / 2;
    const my = (a[1] + b[1]) / 2;
    const dx = b[0] - a[0];
    const dy = b[1] - a[1];
    const c: LonLat = [mx - dy * p.route.bend, my + dx * p.route.bend];
    return new Array(41).fill(0).map((_, i) => {
      const u = i / 40;
      return [(1 - u) * (1 - u) * a[0] + 2 * (1 - u) * u * c[0] + u * u * b[0], (1 - u) * (1 - u) * a[1] + 2 * (1 - u) * u * c[1] + u * u * b[1]] as LonLat;
    });
  }, [p.route]);

  const routePts = arc.map(P);
  const rk = p.route ? span(frame, fps, p.route.in, p.route.in + p.route.secs) * p.route.stopAt : 0;
  const part = routePts.length ? partial(routePts, rk) : null;
  const fullD = routePts.map(([x, y], i) => `${i ? "L" : "M"}${x.toFixed(1)} ${y.toFixed(1)}`).join(" ");
  const partD = part ? part.pts.map(([x, y], i) => `${i ? "L" : "M"}${x.toFixed(1)} ${y.toFixed(1)}`).join(" ") : "";

  const stormBlobs = useMemo(
    () => new Array(9).fill(0).map((_, i) => ({ a: random(`sa${i}`) * Math.PI * 2, d: 0.2 + random(`sd${i}`) * 0.55, r: 0.35 + random(`sr${i}`) * 0.4 })),
    [],
  );

  return (
    <AbsoluteFill style={{ backgroundColor: "#081019", overflow: "hidden" }}>
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={W} height={H}>
          <defs>
            <radialGradient id="rm-sea" cx="30%" cy="50%" r="80%">
              <stop offset="0%" stopColor="#0E1C2B" />
              <stop offset="100%" stopColor="#060B12" />
            </radialGradient>
            <linearGradient id="rm-land" x1="0" y1="0" x2="1" y2="0">
              <stop offset="0%" stopColor="#2A3542" />
              <stop offset="55%" stopColor="#223241" />
              <stop offset="100%" stopColor="#1C3226" />
            </linearGradient>
            <radialGradient id="rm-storm">
              <stop offset="0%" stopColor="#C9D6E3" stopOpacity={0.55} />
              <stop offset="60%" stopColor="#8796A6" stopOpacity={0.3} />
              <stop offset="100%" stopColor="#5A6878" stopOpacity={0} />
            </radialGradient>
            <radialGradient id="rm-halo">
              <stop offset="0%" stopColor={E4.amber} stopOpacity={0.5} />
              <stop offset="100%" stopColor={E4.amber} stopOpacity={0} />
            </radialGradient>
          </defs>
          <rect width={W} height={H} fill="url(#rm-sea)" />
          <path d={outlineD} fill="url(#rm-land)" stroke={E4.iceDim} strokeOpacity={0.55} strokeWidth={2} strokeLinejoin="round" />

          {p.storm
            ? (() => {
                const [sx, sy] = P(p.storm.at);
                const R = kmPx(p.storm.radiusKm);
                const o = ramp(frame, fps, p.storm.in, 1.2);
                return (
                  <g opacity={o} transform={`translate(${sx} ${sy}) rotate(${t * 4})`}>
                    {stormBlobs.map((b, i) => (
                      <circle key={i} cx={Math.cos(b.a) * b.d * R} cy={Math.sin(b.a) * b.d * R} r={b.r * R * (1 + 0.04 * Math.sin(t * 1.3 + i))} fill="url(#rm-storm)" />
                    ))}
                  </g>
                );
              })()
            : null}

          {p.route && part ? (
            <g opacity={ramp(frame, fps, p.route.in, 0.4)}>
              <path d={fullD} fill="none" stroke={E4.iceDim} strokeOpacity={0.18} strokeWidth={2} strokeDasharray="4 12" />
              <path d={partD} fill="none" stroke={E4.ice} strokeOpacity={0.85} strokeWidth={3} strokeDasharray="12 10" strokeLinecap="round" />
              <PlaneIcon x={part.end[0]} y={part.end[1]} ang={part.ang} s={1.2} />
            </g>
          ) : null}

          {p.points.map((pt, i) => {
            const [x, y] = P(pt.at);
            return (
              <g key={i} opacity={ramp(frame, fps, pt.in, 0.6)} transform={`translate(${x} ${y})`}>
                <circle r={36} fill="url(#rm-halo)" />
                <circle r={9} fill={E4.night} />
                <circle r={6} fill={E4.amber} />
              </g>
            );
          })}
        </svg>

        {p.points.map((pt, i) => {
          const [x, y] = P(pt.at);
          const dx = pt.side === "right" ? 24 : pt.side === "left" ? -24 : 0;
          const dy = pt.side === "above" ? -58 : pt.side === "below" ? 26 : -20;
          const align = pt.side === "right" ? "left" : pt.side === "left" ? "right" : "center";
          return (
            <div
              key={i}
              style={{
                position: "absolute",
                left: align === "left" ? x + dx : align === "right" ? x + dx - 600 : x - 300,
                width: 600,
                top: y + dy,
                textAlign: align,
                fontFamily: DATA_FONT,
                fontSize: TYPE.small + 6,
                color: E4.ice,
                textShadow: TEXT_SHADOW,
                ...reveal(ramp(frame, fps, pt.in + 0.2, 0.6), 8, 6),
              }}
            >
              {pt.label}
            </div>
          );
        })}

        {p.callout
          ? (() => {
              const [x, y] = P(p.callout.at);
              const o = ramp(frame, fps, p.callout.in, 0.6);
              return (
                <div style={{ position: "absolute", left: x + 70, top: y - 110, ...reveal(o, 10, 6) }}>
                  <div
                    style={{
                      fontFamily: DATA_FONT,
                      fontWeight: 600,
                      fontSize: TYPE.label - 4,
                      letterSpacing: 5,
                      color: E4.amber,
                      textShadow: TEXT_SHADOW,
                      whiteSpace: "nowrap",
                      borderLeft: `3px solid ${E4.amber}`,
                      paddingLeft: 18,
                    }}
                  >
                    {p.callout.text}
                  </div>
                </div>
              );
            })()
          : null}

        {p.route && p.route.label && part ? (
          <div
            style={{
              position: "absolute",
              left: part.end[0] - 400,
              width: 800,
              top: part.end[1] + 46,
              textAlign: "center",
              ...reveal(ramp(frame, fps, p.route.in + 0.6, 0.6), 8, 6),
            }}
          >
            <span
              style={{
                fontFamily: DATA_FONT,
                fontWeight: 600,
                fontSize: TYPE.small + 4,
                color: E4.ice,
                padding: "6px 18px 8px",
                borderLeft: `3px solid ${E4.amber}`,
                background: "rgba(6,10,18,0.6)",
                whiteSpace: "nowrap",
              }}
            >
              {p.route.label}
            </span>
          </div>
        ) : null}
      </AbsoluteFill>
      {p.note ? <TagLine text={p.note.text} o={ramp(frame, fps, p.note.at, 0.6) * tail(frame, fps, durationInFrames, 0.5)} /> : null}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 75% at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)", pointerEvents: "none" }} />
      <Grain opacity={0.05} />
    </AbsoluteFill>
  );
};
