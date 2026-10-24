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
import { Grain, Kicker, Spindrift, Vignette } from "../brand/Atmosphere";
import {
  clamp,
  COLORS,
  DATA_FONT,
  DISPLAY_FONT,
  easeInOut,
  easeOut,
  SAFE,
} from "../brand/theme";

// Route over a licensed relief image with a slow Ken Burns move. Waypoints are
// placed by eye in IMAGE pixels; the map always carries "Route approximate".

const point = z.object({ x: z.number(), y: z.number() });

const waypoint = z.object({
  name: z.string(),
  x: z.number(),
  y: z.number(),
  // Label offset from the point, in screen pixels.
  dx: z.number(),
  dy: z.number(),
  // Optional sourced time tag under the name, e.g. "Hall: 2:10 pm".
  tag: z.string().optional(),
});

const annotation = z.object({
  text: z.string(),
  // "callout": text with a leader to one point. "range": a bracket along the
  // route between two points (for "100–200 m" style hedges).
  kind: z.enum(["callout", "range"]),
  at: point,
  to: point.optional(),
  dx: z.number(),
  dy: z.number(),
  color: z.enum(["amber", "red", "ice"]),
  appearAt: z.number().min(0),
});

// Free text placed in SCREEN pixels (for things off the map edge, or a pilot's
// name that belongs to the whole move rather than one point).
const freeLabel = z.object({
  text: z.string(),
  x: z.number(),
  y: z.number(),
  align: z.enum(["left", "right"]),
  color: z.enum(["amber", "red", "ice"]),
  size: z.number().min(20).max(72),
  appearAt: z.number().min(0),
});

const camera = z.object({
  x: z.number(),
  y: z.number(),
  zoom: z.number().min(0.1).max(4),
});

export const routeMapSchema = z.object({
  image: z.string(),
  imageWidth: z.number(),
  imageHeight: z.number(),
  kicker: z.string(),
  title: z.string(),
  waypoints: z.array(waypoint).min(2).max(8),
  annotations: z.array(annotation).max(4),
  cameraFrom: camera,
  cameraTo: camera,
  // Route draws between these times (seconds). Equal values = already drawn.
  drawStart: z.number().min(0),
  drawEnd: z.number().min(0),
  durationSeconds: z.number().min(3).max(60),
  credit: z.string(),
  // Optional (older props files still render): arrowhead on the moving end of
  // the line, and free screen-space labels.
  arrowHead: z.boolean().optional(),
  labels: z.array(freeLabel).max(4).optional(),
});

export type RouteMapProps = z.infer<typeof routeMapSchema>;

const ANNOT_COLOR = { amber: COLORS.amber, red: COLORS.red, ice: COLORS.ice };

export const RouteMap: React.FC<RouteMapProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames, width, height } = useVideoConfig();
  const t = interpolate(frame, [0, durationInFrames - 1], [0, 1], {
    ...clamp,
    easing: easeInOut,
  });
  const cx = interpolate(t, [0, 1], [p.cameraFrom.x, p.cameraTo.x]);
  const cy = interpolate(t, [0, 1], [p.cameraFrom.y, p.cameraTo.y]);
  const z0 = interpolate(t, [0, 1], [p.cameraFrom.zoom, p.cameraTo.zoom]);
  const toScreen = (x: number, y: number) => ({
    x: (x - cx) * z0 + width / 2,
    y: (y - cy) * z0 + height / 2,
  });

  // Cumulative route fraction at each waypoint (zoom-independent).
  const seg = p.waypoints
    .slice(1)
    .map((w, i) => Math.hypot(w.x - p.waypoints[i].x, w.y - p.waypoints[i].y));
  const total = seg.reduce((a, b) => a + b, 0) || 1;
  const cum = [0];
  seg.forEach((s) => cum.push(cum[cum.length - 1] + s / total));
  const drawn =
    p.drawEnd <= p.drawStart
      ? 1
      : interpolate(frame, [p.drawStart * fps, p.drawEnd * fps], [0, 1], {
          ...clamp,
          easing: easeInOut,
        });
  const pts = p.waypoints.map((w) => toScreen(w.x, w.y));
  const d = pts
    .map((q, i) => `${i === 0 ? "M" : "L"}${q.x.toFixed(1)} ${q.y.toFixed(1)}`)
    .join(" ");
  // Moving head of the line, and the direction it is travelling.
  let head = pts[0];
  let headAngle = 0;
  for (let i = 1; i < pts.length; i++) {
    headAngle = Math.atan2(pts[i].y - pts[i - 1].y, pts[i].x - pts[i - 1].x);
    if (drawn <= cum[i] + 1e-6) {
      const f = (drawn - cum[i - 1]) / Math.max(cum[i] - cum[i - 1], 1e-6);
      head = {
        x: pts[i - 1].x + (pts[i].x - pts[i - 1].x) * f,
        y: pts[i - 1].y + (pts[i].y - pts[i - 1].y) * f,
      };
      break;
    }
    head = pts[i];
  }
  const enter = interpolate(frame, [0, 0.8 * fps], [0, 1], clamp);
  const exit = interpolate(
    frame,
    [durationInFrames - 0.5 * fps, durationInFrames - 1],
    [1, 0],
    clamp,
  );

  return (
    <AbsoluteFill
      style={{
        backgroundColor: COLORS.night,
        overflow: "hidden",
        fontFamily: DATA_FONT,
      }}
    >
      <Img
        src={staticFile(p.image)}
        style={{
          position: "absolute",
          left: width / 2 - cx * z0,
          top: height / 2 - cy * z0,
          width: p.imageWidth * z0,
          height: p.imageHeight * z0,
          filter: "brightness(0.62) contrast(1.25) saturate(0.35)",
        }}
      />
      {/* Cold night grade over the white relief. */}
      <AbsoluteFill
        style={{
          backgroundColor: "#24426E",
          mixBlendMode: "multiply",
          opacity: 0.85,
        }}
      />
      <AbsoluteFill
        style={{
          background: `linear-gradient(180deg, ${COLORS.night}E6 0%, ${COLORS.night}00 30%, ${COLORS.night}00 75%, ${COLORS.night}CC 100%)`,
        }}
      />
      <Spindrift count={50} wind={1.6} opacity={0.45} />
      <svg
        width={width}
        height={height}
        style={{ position: "absolute", left: 0, top: 0 }}
      >
        <defs>
          <filter id="routeGlow" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation="6" />
          </filter>
        </defs>
        <path
          d={d}
          fill="none"
          stroke={COLORS.amber}
          strokeWidth={14}
          strokeLinecap="round"
          strokeLinejoin="round"
          pathLength={1}
          strokeDasharray="1 1"
          strokeDashoffset={1 - drawn}
          opacity={0.45}
          filter="url(#routeGlow)"
        />
        <path
          d={d}
          fill="none"
          stroke={COLORS.amber}
          strokeWidth={6}
          strokeLinecap="round"
          strokeLinejoin="round"
          pathLength={1}
          strokeDasharray="1 1"
          strokeDashoffset={1 - drawn}
        />
        {p.arrowHead && drawn > 0 ? (
          <path
            d="M 0 0 L -34 -18 L -26 0 L -34 18 Z"
            fill={COLORS.amber}
            stroke={COLORS.night}
            strokeWidth={2}
            transform={`translate(${head.x} ${head.y}) rotate(${(headAngle * 180) / Math.PI})`}
          />
        ) : drawn < 1 ? (
          <circle cx={head.x} cy={head.y} r={11} fill={COLORS.ice} />
        ) : null}
        {pts.map((q, i) => {
          const o =
            drawn >= 1
              ? 1
              : interpolate(
                  drawn,
                  [cum[i] - 0.001, cum[i] + 0.03],
                  [0, 1],
                  clamp,
                );
          return (
            <g key={p.waypoints[i].name} opacity={o}>
              <circle
                cx={q.x}
                cy={q.y}
                r={10}
                fill={COLORS.night}
                stroke={COLORS.ice}
                strokeWidth={4}
              />
              <line
                x1={q.x}
                y1={q.y}
                x2={q.x + p.waypoints[i].dx}
                y2={q.y + p.waypoints[i].dy}
                stroke={COLORS.iceDim}
                strokeWidth={2}
                opacity={0.8}
              />
            </g>
          );
        })}
      </svg>
      {pts.map((q, i) => {
        const w = p.waypoints[i];
        // Each label lands as the line reaches its point (the last one when drawing ends).
        const o =
          drawn >= 1
            ? 1
            : interpolate(drawn, [cum[i], cum[i] + 0.05], [0, 1], clamp);
        const leftSide = w.dx < 0;
        return (
          <div
            key={`${w.name}-label`}
            style={{
              position: "absolute",
              ...(leftSide
                ? { right: width - (q.x + w.dx) + 10 }
                : { left: q.x + w.dx + 10 }),
              top: q.y + w.dy - 28,
              textAlign: leftSide ? "right" : "left",
              opacity: o,
              textShadow: "0 2px 10px rgba(0,0,0,0.9)",
              whiteSpace: "nowrap",
            }}
          >
            <div style={{ fontSize: 40, fontWeight: 600, color: COLORS.ice }}>
              {w.name}
            </div>
            {w.tag ? (
              <div
                style={{ fontSize: 30, fontWeight: 600, color: COLORS.amber }}
              >
                {w.tag}
              </div>
            ) : null}
          </div>
        );
      })}
      {p.annotations.map((a) => (
        <Annotation key={a.text} a={a} toScreen={toScreen} />
      ))}
      {(p.labels ?? []).map((l) => (
        <FreeLabel key={l.text} l={l} />
      ))}
      <div
        style={{
          position: "absolute",
          left: SAFE.x + 80,
          top: SAFE.y,
          opacity: enter,
        }}
      >
        <Kicker text={p.kicker} />
        <div
          style={{
            fontFamily: DISPLAY_FONT,
            fontVariantNumeric: "lining-nums",
            fontWeight: 700,
            fontSize: 64,
            color: COLORS.ice,
            marginTop: 8,
          }}
        >
          {p.title}
        </div>
      </div>
      <div
        style={{
          position: "absolute",
          left: SAFE.x + 80,
          bottom: SAFE.y,
          fontSize: 24,
          color: COLORS.iceDim,
          opacity: enter,
          textShadow: "0 2px 8px rgba(0,0,0,0.9)",
        }}
      >
        {p.credit}
      </div>
      <Vignette strength={0.7} />
      <Grain opacity={0.07} />
      <AbsoluteFill
        style={{
          backgroundColor: "#000",
          opacity: 1 - Math.min(enter * 1.5, 1) * exit,
        }}
      />
    </AbsoluteFill>
  );
};

const Annotation: React.FC<{
  a: z.infer<typeof annotation>;
  toScreen: (x: number, y: number) => { x: number; y: number };
}> = ({ a, toScreen }) => {
  const frame = useCurrentFrame();
  const { fps, width } = useVideoConfig();
  const o = interpolate(
    frame,
    [a.appearAt * fps, (a.appearAt + 0.8) * fps],
    [0, 1],
    { ...clamp, easing: easeOut },
  );
  const color = ANNOT_COLOR[a.color];
  const p1 = toScreen(a.at.x, a.at.y);
  const p2 = a.to ? toScreen(a.to.x, a.to.y) : p1;
  const mid = { x: (p1.x + p2.x) / 2, y: (p1.y + p2.y) / 2 };
  const lx = mid.x + a.dx;
  const ly = mid.y + a.dy;
  const leftSide = a.dx < 0;
  return (
    <>
      <svg
        width={1920}
        height={1080}
        style={{ position: "absolute", left: 0, top: 0, opacity: o }}
      >
        {a.kind === "range" ? (
          <>
            <line
              x1={p1.x}
              y1={p1.y}
              x2={p2.x}
              y2={p2.y}
              stroke={color}
              strokeWidth={14}
              strokeLinecap="round"
              opacity={0.85}
            />
            <circle cx={p1.x} cy={p1.y} r={6} fill={COLORS.ice} />
            <circle cx={p2.x} cy={p2.y} r={6} fill={COLORS.ice} />
          </>
        ) : (
          <circle
            cx={p1.x}
            cy={p1.y}
            r={14}
            fill="none"
            stroke={color}
            strokeWidth={4}
          />
        )}
        <line
          x1={mid.x}
          y1={mid.y}
          x2={lx}
          y2={ly}
          stroke={color}
          strokeWidth={2.5}
        />
      </svg>
      <div
        style={{
          position: "absolute",
          ...(leftSide ? { right: width - lx + 12 } : { left: lx + 12 }),
          top: ly - 24,
          maxWidth: 560,
          fontSize: 32,
          fontWeight: 600,
          lineHeight: 1.25,
          color,
          opacity: o,
          textAlign: leftSide ? "right" : "left",
          textShadow: "0 2px 10px rgba(0,0,0,0.95)",
        }}
      >
        {a.text}
      </div>
    </>
  );
};

const FreeLabel: React.FC<{ l: z.infer<typeof freeLabel> }> = ({ l }) => {
  const frame = useCurrentFrame();
  const { fps, width } = useVideoConfig();
  const o = interpolate(
    frame,
    [l.appearAt * fps, (l.appearAt + 0.8) * fps],
    [0, 1],
    { ...clamp, easing: easeOut },
  );
  return (
    <div
      style={{
        position: "absolute",
        ...(l.align === "right" ? { right: width - l.x } : { left: l.x }),
        top: l.y,
        maxWidth: 820,
        fontSize: l.size,
        fontWeight: 600,
        lineHeight: 1.25,
        color: ANNOT_COLOR[l.color],
        textAlign: l.align,
        opacity: o,
        transform: `translateY(${(1 - o) * 12}px)`,
        textShadow: "0 2px 10px rgba(0,0,0,0.95)",
      }}
    >
      {l.text}
    </div>
  );
};
