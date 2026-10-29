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
import {
  Grain,
  Kicker,
  Spindrift,
  useClean,
  useEmbedded,
  Vignette,
} from "../brand/Atmosphere";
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
  // Optional SOURCED height in metres. Printed on the altitude scale; waypoints
  // without one get a name-only tick (see altitudeScale below).
  altitude: z.number().optional(),
});

// A small tent icon with a label at one waypoint, e.g. Camp IV on the South Col.
const camp = z.object({
  // Waypoint name the tent sits at.
  at: z.string(),
  label: z.string(),
  // Tent centre offset from the point, in screen pixels (default 50, 14: right of the point,
  // clear of the route climbing up-left and of a label placed below-right).
  dx: z.number().optional(),
  dy: z.number().optional(),
});

// Thin vertical altitude scale at one side edge. Its range runs from the
// lowest to the highest waypoint that has an `altitude`. Waypoints without an
// altitude are placed on it by their vertical position on the map between
// those two (on the Patterson relief this matches the real heights within
// about 2%); they get a name only, never a number. A marker climbs the scale in
// step with the route line.
const altitudeMark = z.object({
  // Position on the scale in metres. NOT printed: only the label is.
  metres: z.number(),
  label: z.string(),
  color: z.enum(["amber", "red", "ice"]),
  appearAt: z.number().min(0),
});

const altitudeScale = z.object({
  // Frame edge for the scale (default "right"). Pick the side the camera
  // move keeps clear of labels.
  side: z.enum(["left", "right"]).optional(),
  heading: z.string().optional(),
  // Under the scale, e.g. "942 m of climbing".
  caption: z.string().optional(),
  // Appended to the credit line, e.g. "Heights as printed on Patterson's map".
  sourceNote: z.string().optional(),
  // Extra marks (e.g. where someone turned back), up to two.
  marks: z.array(altitudeMark).max(2).optional(),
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
  // Optional tent icon at one waypoint, and the altitude scale (both off when absent).
  camp: camp.optional(),
  altitudeScale: altitudeScale.optional(),
});

export type RouteMapProps = z.infer<typeof routeMapSchema>;

const ANNOT_COLOR = { amber: COLORS.amber, red: COLORS.red, ice: COLORS.ice };

export const RouteMap: React.FC<RouteMapProps> = (p) => {
  const clean = useClean();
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
  // Segment the head is on and how far along it (for the altitude marker).
  let headSeg = pts.length - 1;
  let headF = 1;
  for (let i = 1; i < pts.length; i++) {
    headAngle = Math.atan2(pts[i].y - pts[i - 1].y, pts[i].x - pts[i - 1].x);
    if (drawn <= cum[i] + 1e-6) {
      const f = (drawn - cum[i - 1]) / Math.max(cum[i] - cum[i - 1], 1e-6);
      head = {
        x: pts[i - 1].x + (pts[i].x - pts[i - 1].x) * f,
        y: pts[i - 1].y + (pts[i].y - pts[i - 1].y) * f,
      };
      headSeg = i;
      headF = Math.min(Math.max(f, 0), 1);
      break;
    }
    head = pts[i];
  }
  // Same fade-in for a waypoint's label, tick and tent: as the line reaches it.
  const reached = (i: number) =>
    drawn >= 1 ? 1 : interpolate(drawn, [cum[i], cum[i] + 0.05], [0, 1], clamp);
  const campIdx = p.camp
    ? p.waypoints.findIndex((w) => w.name === p.camp?.at)
    : -1;
  // Embedded in the episode cut, the edit decides fades (hard cuts by default).
  const embedded = useEmbedded();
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
        const o = reached(i);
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
      {p.camp && campIdx >= 0 ? (
        <CampMarker c={p.camp} q={pts[campIdx]} opacity={reached(campIdx)} />
      ) : null}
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
          display: clean ? "none" : undefined,
          position: "absolute",
          left: SAFE.x + 80,
          bottom: SAFE.y,
          // Wraps (growing upward) rather than running past the right margin.
          maxWidth: width - (SAFE.x + 80) - (SAFE.x + 20),
          fontSize: 24,
          lineHeight: 1.35,
          color: COLORS.iceDim,
          opacity: enter,
          textShadow: "0 2px 8px rgba(0,0,0,0.9)",
        }}
      >
        {/* If the line wraps, it breaks only between " · " segments. */}
        {[
          ...p.credit.split(" · "),
          ...(p.altitudeScale?.sourceNote ? [p.altitudeScale.sourceNote] : []),
        ].map((part, i) => (
          <React.Fragment key={part}>
            {i > 0 ? " · " : null}
            <span style={{ whiteSpace: "nowrap" }}>{part}</span>
          </React.Fragment>
        ))}
      </div>
      <Vignette strength={0.7} />
      {p.altitudeScale ? (
        <AltitudeScale
          s={p.altitudeScale}
          waypoints={p.waypoints}
          headSeg={headSeg}
          headF={headF}
          reached={reached}
          enter={enter}
        />
      ) : null}
      <Grain opacity={0.07} />
      <AbsoluteFill
        style={{
          backgroundColor: "#000",
          opacity: embedded ? 0 : 1 - Math.min(enter * 1.5, 1) * exit,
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

// Tent icon (ice outline, amber door) with a small label to its right.
const CampMarker: React.FC<{
  c: z.infer<typeof camp>;
  q: { x: number; y: number };
  opacity: number;
}> = ({ c, q, opacity }) => {
  const tx = q.x + (c.dx ?? 50);
  const ty = q.y + (c.dy ?? 14);
  return (
    <>
      <svg
        width={1920}
        height={1080}
        style={{ position: "absolute", left: 0, top: 0, opacity }}
      >
        <g transform={`translate(${tx} ${ty})`}>
          <line
            x1={-30}
            y1={16}
            x2={30}
            y2={16}
            stroke={COLORS.iceDim}
            strokeWidth={3}
            strokeLinecap="round"
          />
          <path
            d="M -24 16 L 0 -18 L 24 16 Z"
            fill={COLORS.night}
            fillOpacity={0.85}
            stroke={COLORS.ice}
            strokeWidth={3.5}
            strokeLinejoin="round"
          />
          <path d="M -7 16 L 0 3 L 7 16 Z" fill={COLORS.amber} />
          <line
            x1={0}
            y1={-18}
            x2={0}
            y2={-25}
            stroke={COLORS.ice}
            strokeWidth={3}
            strokeLinecap="round"
          />
        </g>
      </svg>
      <div
        style={{
          position: "absolute",
          left: tx + 36,
          top: ty - 18,
          fontSize: 30,
          fontWeight: 600,
          lineHeight: 1.2,
          color: COLORS.ice,
          opacity,
          whiteSpace: "nowrap",
          textShadow: "0 2px 10px rgba(0,0,0,0.95)",
        }}
      >
        {c.label}
      </div>
    </>
  );
};

const formatMetres = (m: number) =>
  `${Math.round(m)
    .toString()
    .replace(/\B(?=(\d{3})+(?!\d))/g, ",")} m`;

// Scale geometry (screen pixels). Text stays >= 100 px from the side edge;
// the heading and caption stay well inside the 100 px top/bottom margin. The
// left variant sits lower, under the title block.
const SCALE_GEO = {
  right: { axisX: 1806, top: 180, bottom: 600 },
  left: { axisX: 114, top: 330, bottom: 790 },
};
const LABEL_GAP = 30;
const MIN_LABEL_SPACING = 38;

const AltitudeScale: React.FC<{
  s: z.infer<typeof altitudeScale>;
  waypoints: z.infer<typeof waypoint>[];
  headSeg: number;
  headF: number;
  reached: (i: number) => number;
  enter: number;
}> = ({ s, waypoints, headSeg, headF, reached, enter }) => {
  const frame = useCurrentFrame();
  const { fps, width } = useVideoConfig();
  const known = waypoints.filter((w) => w.altitude !== undefined);
  if (known.length < 2) return null;
  const lo = known.reduce((a, b) => (b.altitude! < a.altitude! ? b : a));
  const hi = known.reduce((a, b) => (b.altitude! > a.altitude! ? b : a));
  const span = hi.altitude! - lo.altitude! || 1;
  const side = s.side ?? "right";
  const { axisX, top, bottom } = SCALE_GEO[side];
  // Labels sit on the inner side of the axis: dir = -1 means to its left.
  const dir = side === "right" ? -1 : 1;
  // Text anchored to an x position, growing inward (away from the edge).
  const anchorInner = (x: number): React.CSSProperties =>
    side === "right" ? { right: width - x } : { left: x };
  // Text flush with the outer end of the axis (heading, caption).
  const anchorOuter: React.CSSProperties =
    side === "right" ? { right: width - axisX - 14 } : { left: axisX - 14 };
  // Fraction up the scale: by altitude when sourced, else by map position.
  const frac = waypoints.map((w) =>
    w.altitude !== undefined
      ? (w.altitude - lo.altitude!) / span
      : Math.min(Math.max((lo.y - w.y) / (lo.y - hi.y || 1), 0), 1),
  );
  const yOf = (f: number) => bottom - f * (bottom - top);
  const markerF =
    frac[headSeg - 1] + (frac[headSeg] - frac[headSeg - 1]) * headF;
  const markerY = yOf(markerF);

  type Item = {
    key: string;
    tickY: number;
    name: string;
    num?: string;
    color: string;
    opacity: number;
    mark?: boolean;
  };
  const items: Item[] = [
    ...waypoints.map((w, i) => ({
      key: `wp-${i}`,
      tickY: yOf(frac[i]),
      name: w.name,
      num: w.altitude !== undefined ? formatMetres(w.altitude) : undefined,
      color: COLORS.ice,
      opacity: reached(i),
    })),
    ...(s.marks ?? []).map((m, i) => ({
      key: `mark-${i}`,
      tickY: yOf((m.metres - lo.altitude!) / span),
      name: m.label,
      color: ANNOT_COLOR[m.color],
      opacity: interpolate(
        frame,
        [m.appearAt * fps, (m.appearAt + 0.8) * fps],
        [0, 1],
        { ...clamp, easing: easeOut },
      ),
      mark: true,
    })),
  ].filter((it) => it.name !== "");
  // Spread labels so close ticks (South Summit, Hillary Step, Summit) never
  // overlap; positions use every label, so nothing jumps as they appear.
  const sorted = [...items].sort((a, b) => a.tickY - b.tickY);
  const labelY = new Map<string, number>();
  let prev = -Infinity;
  for (const it of sorted) {
    const y = Math.max(it.tickY, prev + MIN_LABEL_SPACING);
    labelY.set(it.key, y);
    prev = y;
  }
  // If spreading pushed the lowest label past the bottom, shift the stack up.
  const overflow = prev - bottom;
  if (overflow > 0) {
    for (const [k, v] of labelY) labelY.set(k, v - overflow);
  }

  return (
    <>
      <svg
        width={1920}
        height={1080}
        style={{ position: "absolute", left: 0, top: 0, opacity: enter }}
      >
        <line
          x1={axisX}
          y1={top}
          x2={axisX}
          y2={bottom}
          stroke={COLORS.slate}
          strokeWidth={3}
          opacity={0.8}
        />
        {[top, bottom].map((y) => (
          <line
            key={y}
            x1={axisX - 7}
            y1={y}
            x2={axisX + 7}
            y2={y}
            stroke={COLORS.slate}
            strokeWidth={3}
          />
        ))}
        <line
          x1={axisX}
          y1={bottom}
          x2={axisX}
          y2={markerY}
          stroke={COLORS.amber}
          strokeWidth={5}
          strokeLinecap="round"
        />
        {items.map((it) => {
          const ly = labelY.get(it.key)!;
          const inner = axisX + dir * (it.mark ? 18 : 12);
          return (
            <g key={it.key} opacity={it.opacity}>
              <line
                x1={inner}
                y1={it.tickY}
                x2={axisX - dir * (it.mark ? 18 : 0)}
                y2={it.tickY}
                stroke={it.color}
                strokeWidth={it.mark ? 4 : 3}
              />
              <line
                x1={inner}
                y1={it.tickY}
                x2={axisX + dir * (LABEL_GAP - 6)}
                y2={ly}
                stroke={it.color}
                strokeWidth={2}
                opacity={0.7}
              />
            </g>
          );
        })}
        <circle
          cx={axisX}
          cy={markerY}
          r={11}
          fill={COLORS.amber}
          stroke={COLORS.night}
          strokeWidth={3}
        />
      </svg>
      {s.heading ? (
        <div
          style={{
            position: "absolute",
            ...anchorOuter,
            top: top - 62,
            fontSize: 22,
            fontWeight: 600,
            letterSpacing: 5,
            textTransform: "uppercase",
            color: COLORS.slate,
            opacity: enter,
            textShadow: "0 2px 8px rgba(0,0,0,0.9)",
            whiteSpace: "nowrap",
          }}
        >
          {s.heading}
        </div>
      ) : null}
      {items.map((it) => (
        <div
          key={`${it.key}-label`}
          style={{
            position: "absolute",
            ...anchorInner(axisX + dir * LABEL_GAP),
            top: labelY.get(it.key)! - 18,
            height: 36,
            display: "flex",
            flexDirection: side === "right" ? "row" : "row-reverse",
            alignItems: "center",
            gap: 12,
            whiteSpace: "nowrap",
            opacity: it.opacity * enter,
            textShadow: "0 2px 10px rgba(0,0,0,0.95)",
          }}
        >
          <span
            style={{
              fontSize: 28,
              fontWeight: it.mark ? 600 : 400,
              color: it.mark ? it.color : COLORS.iceDim,
            }}
          >
            {it.name}
          </span>
          {it.num ? (
            <span
              style={{
                fontSize: 30,
                fontWeight: 800,
                color: COLORS.ice,
                fontVariantNumeric: "tabular-nums",
              }}
            >
              {it.num}
            </span>
          ) : null}
        </div>
      ))}
      {s.caption ? (
        <div
          style={{
            position: "absolute",
            ...anchorOuter,
            top: bottom + 34,
            fontSize: 28,
            fontWeight: 600,
            color: COLORS.amber,
            opacity: enter,
            textShadow: "0 2px 10px rgba(0,0,0,0.95)",
            whiteSpace: "nowrap",
          }}
        >
          {s.caption}
        </div>
      ) : null}
    </>
  );
};
