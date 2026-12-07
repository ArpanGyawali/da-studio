import React from "react";
import { AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { z } from "zod";
import { Grain } from "../brand/Atmosphere";
import { clamp, DATA_FONT, DISPLAY_FONT, HEIGHT, WIDTH } from "../brand/theme";
import { E4, ease, PREVIEW_BACKING, ramp, reveal, tail, TEXT_SHADOW, TYPE } from "./style";
import { MapBase, trekMapSchema } from "./TrekMap";

// Ep04 TRIAL EXTRAS T1–T3 (GRAPHICS_PROPOSAL.md, creator 4 Dec: "drop after I watch if I
// don't like them"). Each is its own composition, laid OVER the planned shot (T1, T2)
// or swapped for one shot (T3), so removing it never touches narration or timing.
// Judge them in the first full cut; anything that reads as extra reading goes.

const CAPS: React.CSSProperties = {
  fontFamily: DATA_FONT,
  fontWeight: 600,
  letterSpacing: 6,
  textTransform: "uppercase",
  whiteSpace: "nowrap",
};

// ---------------------------------------------------------------------------
// T1 · Two lessons (#71, h06). Transparent overlay over the large water-line mini-map.
// Left: FATHER · follow the water (a blue line). Right: MOTHER · the hoatzin's call
// (a small generic bird icon). Fades back to the mini-map.
// ---------------------------------------------------------------------------
export const twoLessonsSchema = z.object({
  left: z.object({ who: z.string(), what: z.string(), at: z.number().min(0) }),
  right: z.object({ who: z.string(), what: z.string(), at: z.number().min(0) }),
  scrim: z.number().min(0).max(1),
  durationSeconds: z.number().min(1).max(15),
  // Preview only (see style.ts PREVIEW_BACKING). Never ship with it on.
  previewBacking: z.boolean().optional(),
});
export type TwoLessonsProps = z.infer<typeof twoLessonsSchema>;

const WATER_D = "M 8 44 C 50 14, 92 66, 140 38 S 232 14, 272 36";
const WaterIcon: React.FC<{ t: number; frame: number }> = ({ t, frame }) => (
  // The water line: drawn once, then a slow glint keeps travelling along it.
  <svg width={364} height={99} viewBox="0 0 280 76" style={{ overflow: "visible" }}>
    <path d={WATER_D} pathLength={1} fill="none" stroke={E4.water} strokeOpacity={0.25} strokeWidth={20} strokeLinecap="round" strokeDasharray="1 1" strokeDashoffset={1 - t} />
    <path d={WATER_D} pathLength={1} fill="none" stroke={E4.water} strokeWidth={7} strokeLinecap="round" strokeDasharray="1 1" strokeDashoffset={1 - t} />
    <path
      d={WATER_D}
      pathLength={100}
      fill="none"
      stroke="#EAF6FF"
      strokeOpacity={0.8 * interpolate(t, [0.8, 1], [0, 1], clamp)}
      strokeWidth={2.4}
      strokeLinecap="round"
      strokeDasharray="5 28"
      strokeDashoffset={-frame * 0.45}
    />
  </svg>
);

const BirdIcon: React.FC<{ o: number; frame: number }> = ({ o, frame }) => (
  // Generic crested bird, perched (no species detail beyond the crest). The crest
  // lifts as it appears, then barely breathes.
  <svg width={221} height={156} viewBox="0 0 170 120" style={{ opacity: o, overflow: "visible" }}>
    <line x1={22} y1={104} x2={150} y2={100} stroke={E4.slate} strokeWidth={5} strokeLinecap="round" />
    <g stroke={E4.iceDim} strokeWidth={3.5} strokeLinecap="round">
      <line x1={74} y1={84} x2={72} y2={101} />
      <line x1={90} y1={84} x2={92} y2={100} />
    </g>
    <g fill={E4.iceDim}>
      {/* tail, body, neck, head, bill */}
      <path d="M 52 66 L 6 90 L 12 100 L 60 80 Z" />
      <path d="M 42 70 C 44 46 84 36 108 50 C 122 58 120 76 106 84 C 86 94 54 92 42 70 Z" />
      <path d="M 98 56 C 102 44 106 38 112 30 L 126 40 C 120 48 116 58 114 68 Z" />
      <circle cx={120} cy={32} r={12.5} />
      <path d="M 130 27 L 147 33 L 130 38 Z" />
    </g>
    <path d="M 60 66 C 74 56 92 58 102 68 C 90 78 70 78 60 66 Z" fill={E4.slate} opacity={0.55} />
    <circle cx={123} cy={30} r={2.4} fill={E4.night} />
    <g stroke={E4.iceDim} strokeWidth={3.5} strokeLinecap="round" transform={`rotate(${(1 - o) * 24 + Math.sin(frame / 26) * 1.5} 118 24)`}>
      <line x1={110} y1={23} x2={98} y2={6} />
      <line x1={114} y1={21} x2={108} y2={2} />
      <line x1={119} y1={20} x2={119} y2={0} />
      <line x1={124} y1={21} x2={130} y2={3} />
    </g>
  </svg>
);

const Lesson: React.FC<{ who: string; what: string; o: number; icon: React.ReactNode }> = ({ who, what, o, icon }) => {
  const o2 = interpolate(o, [0.35, 1], [0, 1], clamp);
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 20, textShadow: TEXT_SHADOW }}>
      <div style={{ height: 160, display: "flex", alignItems: "center", opacity: o }}>{icon}</div>
      <div style={{ ...CAPS, letterSpacing: 10, fontSize: TYPE.small + 2, color: E4.iceDim, ...reveal(o, 12, 6) }}>{who}</div>
      <div style={{ width: 56 * o2, height: 2, backgroundColor: E4.slate, opacity: 0.8 }} />
      <div style={{ fontFamily: DISPLAY_FONT, fontSize: TYPE.display - 4, color: E4.ice, whiteSpace: "nowrap", ...reveal(o2, 16, 8) }}>{what}</div>
    </div>
  );
};

export const TwoLessons: React.FC<TwoLessonsProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const inO = interpolate(frame, [0, 0.4 * fps], [0, 1], clamp);
  const out = tail(frame, fps, durationInFrames, 0.6);
  const l = ramp(frame, fps, p.left.at, 0.9);
  const r = ramp(frame, fps, p.right.at, 0.9);
  const waterT = interpolate(frame, [p.left.at * fps, (p.left.at + 1.4) * fps], [0, 1], { ...clamp, easing: ease });
  // The divider grows from its middle with the first lesson.
  const div = ramp(frame, fps, p.left.at + 0.1, 1.2);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {p.previewBacking ? <AbsoluteFill style={{ background: PREVIEW_BACKING }} /> : null}
      <AbsoluteFill style={{ opacity: inO * out }}>
        <AbsoluteFill
          style={{
            background: `linear-gradient(180deg, rgba(4,8,14,${p.scrim * 0.7}) 0%, rgba(4,8,14,${p.scrim}) 35%, rgba(4,8,14,${p.scrim}) 65%, rgba(4,8,14,${p.scrim * 0.7}) 100%)`,
          }}
        />
        <div
          style={{
            position: "absolute",
            left: WIDTH / 2 - 1,
            top: 330,
            height: HEIGHT - 660,
            width: 2,
            background: `linear-gradient(180deg, rgba(138,152,170,0) 0%, ${E4.slate} 25%, ${E4.slate} 75%, rgba(138,152,170,0) 100%)`,
            opacity: 0.7,
            transform: `scaleY(${div})`,
          }}
        />
        <AbsoluteFill style={{ width: WIDTH / 2, alignItems: "center", justifyContent: "center" }}>
          <Lesson who={p.left.who} what={p.left.what} o={l} icon={<WaterIcon t={waterT} frame={frame} />} />
        </AbsoluteFill>
        <AbsoluteFill style={{ left: WIDTH / 2, width: WIDTH / 2, alignItems: "center", justifyContent: "center" }}>
          <Lesson who={p.right.who} what={p.right.what} o={r} icon={<BirdIcon o={r} frame={frame} />} />
        </AbsoluteFill>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// T2 · Journey strip (#102, closing recap). Transparent overlay, bottom of frame.
// A thin line lights up stop by stop over `buildSeconds`. No days, no dates.
// ---------------------------------------------------------------------------
export const journeyStripSchema = z.object({
  stops: z.array(z.string()).min(2).max(6),
  startAt: z.number().min(0),
  buildSeconds: z.number().min(0.5).max(10),
  durationSeconds: z.number().min(1).max(20),
  previewBacking: z.boolean().optional(),
});
export type JourneyStripProps = z.infer<typeof journeyStripSchema>;

export const JourneyStrip: React.FC<JourneyStripProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const inO = interpolate(frame, [0, 0.4 * fps], [0, 1], clamp);
  const out = tail(frame, fps, durationInFrames, 0.5);
  const X0 = 300;
  const X1 = WIDTH - 300;
  const Y = HEIGHT - 190;
  const t = interpolate(frame, [p.startAt * fps, (p.startAt + p.buildSeconds) * fps], [0, 1], clamp);
  const n = p.stops.length;
  const xs = p.stops.map((_, i) => X0 + ((X1 - X0) * i) / (n - 1));
  const head = X0 + (X1 - X0) * t;
  const started = frame >= p.startAt * fps;
  const headIn = ramp(frame, fps, p.startAt - 0.3, 0.4);
  const litAt = (i: number) => p.startAt + (p.buildSeconds * i) / (n - 1);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {p.previewBacking ? <AbsoluteFill style={{ background: PREVIEW_BACKING }} /> : null}
      <AbsoluteFill style={{ opacity: inO * out }}>
        <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(4,8,14,0) 58%, rgba(4,8,14,0.5) 80%, rgba(4,8,14,0.72) 100%)" }} />
        <svg width={WIDTH} height={HEIGHT} style={{ position: "absolute", inset: 0 }}>
          <defs>
            <radialGradient id="t2-halo">
              <stop offset="0%" stopColor={E4.amber} stopOpacity={0.55} />
              <stop offset="100%" stopColor={E4.amber} stopOpacity={0} />
            </radialGradient>
            <linearGradient id="t2-line" gradientUnits="userSpaceOnUse" x1={X0} y1={0} x2={Math.max(X0 + 1, head)} y2={0}>
              <stop offset="0%" stopColor={E4.water} stopOpacity={0.55} />
              <stop offset="100%" stopColor="#CFE7FA" stopOpacity={1} />
            </linearGradient>
          </defs>
          <line x1={X0} y1={Y} x2={X1} y2={Y} stroke="#04080E" strokeOpacity={0.45} strokeWidth={9} strokeLinecap="round" />
          <line x1={X0} y1={Y} x2={X1} y2={Y} stroke={E4.slate} strokeOpacity={0.6} strokeWidth={3} strokeLinecap="round" />
          {started ? (
            <>
              <line x1={X0} y1={Y} x2={head} y2={Y} stroke={E4.water} strokeOpacity={0.22} strokeWidth={14} strokeLinecap="round" />
              <line x1={X0} y1={Y} x2={head} y2={Y} stroke="url(#t2-line)" strokeWidth={4.5} strokeLinecap="round" />
            </>
          ) : null}
          {xs.map((x, i) => {
            const pop = ramp(frame, fps, litAt(i) - 0.03, 0.7);
            return (
              <g key={i}>
                {pop > 0 && pop < 1 ? <circle cx={x} cy={Y} r={11 + pop * 22} fill="none" stroke={E4.ice} strokeWidth={2} opacity={0.7 * (1 - pop)} /> : null}
                <circle cx={x} cy={Y} r={11.5} fill="#04080E" opacity={0.6} />
                <circle cx={x} cy={Y} r={8} fill={E4.slateDark} stroke={E4.slate} strokeWidth={2} />
                <circle cx={x} cy={Y} r={10} fill={E4.ice} opacity={interpolate(pop, [0, 0.3], [0, 1], clamp)} />
              </g>
            );
          })}
          {/* Her marker travels the line and rests on the last stop. */}
          <g opacity={headIn} transform={`translate(${head} ${Y})`}>
            <circle r={34} fill="url(#t2-halo)" />
            <circle r={12.5} fill={E4.night} opacity={0.85} />
            <circle r={9} fill={E4.amber} />
          </g>
        </svg>
        {p.stops.map((s, i) => {
          const o = ramp(frame, fps, litAt(i) - 0.05, 0.5);
          return (
            <div
              key={i}
              style={{
                position: "absolute",
                left: xs[i] - 200,
                width: 400,
                textAlign: "center",
                top: Y + 30,
                ...CAPS,
                fontSize: TYPE.small + 2,
                color: E4.ice,
                opacity: 0.4 + 0.6 * o,
                transform: `translateY(${(1 - o) * 5}px)`,
                textShadow: TEXT_SHADOW,
              }}
            >
              {s}
            </div>
          );
        })}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// T3 · Terrain fly-in (#8, only if the planned relief fly-in looks flat).
// A low-angle push over the map plane toward the crash area. `reliefSrc` = a shaded-
// relief plate (SRTM / Natural Earth, public domain; NOT downloaded yet) once approved;
// "" falls back to the TrekMap base (placeholder or M3/M4). Labels are drawn flat in
// screen space at the projected positions, so they stay readable.
// ---------------------------------------------------------------------------
export const terrainFlyInSchema = z.object({
  reliefSrc: z.string(),
  reliefMix: z.number().min(0).max(1), // strength of the relief blend over the sheets
  mapSrc: trekMapSchema.shape.mapSrc,
  placeholderRivers: trekMapSchema.shape.placeholderRivers,
  zones: z
    .array(z.object({ x: z.number(), y: z.number(), r: z.number(), label: z.string(), at: z.number().min(0) }))
    .max(3),
  focusFrom: z.tuple([z.number(), z.number()]),
  focusTo: z.tuple([z.number(), z.number()]),
  tilt: z.tuple([z.number(), z.number()]),
  scale: z.tuple([z.number(), z.number()]),
  moveSeconds: z.number().min(1).max(20),
  durationSeconds: z.number().min(1).max(30),
});
export type TerrainFlyInProps = z.infer<typeof terrainFlyInSchema>;

const PERSPECTIVE = 1400;

export const TerrainFlyIn: React.FC<TerrainFlyInProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const fade = interpolate(frame, [0, 0.4 * fps, durationInFrames - 0.4 * fps, durationInFrames - 1], [0, 1, 1, 0], clamp);
  const m = interpolate(frame, [0, p.moveSeconds * fps], [0, 1], { ...clamp, easing: ease });
  const lerp = (a: [number, number]) => a[0] + (a[1] - a[0]) * m;
  const fx = p.focusFrom[0] + (p.focusTo[0] - p.focusFrom[0]) * m;
  const fy = p.focusFrom[1] + (p.focusTo[1] - p.focusFrom[1]) * m;
  const tilt = lerp(p.tilt);
  const s = lerp(p.scale);
  const tx = -(fx - 0.5) * WIDTH;
  const ty = -(fy - 0.5) * HEIGHT;
  const th = (tilt * Math.PI) / 180;
  // CSS: perspective(P) rotateX(tilt) scale(s) translate(tx,ty), origin at the centre.
  const project = (x: number, y: number) => {
    const dx = (x * WIDTH - WIDTH / 2 + tx) * s;
    const dy = (y * HEIGHT - HEIGHT / 2 + ty) * s;
    const zz = dy * Math.sin(th);
    const f = PERSPECTIVE / (PERSPECTIVE - zz);
    return { X: WIDTH / 2 + dx * f, Y: HEIGHT / 2 + dy * Math.cos(th) * f, f };
  };
  // Outside the tilted plane the frame shows the map's own edge colour (no black corners).
  // Never put an oversized layer inside the 3D transform: parts behind the camera make
  // Chrome draw it over the labels.
  return (
    <AbsoluteFill style={{ backgroundColor: E4.night, overflow: "hidden" }}>
      <AbsoluteFill style={{ opacity: fade, backgroundColor: E4.mapPaper }}>
        <AbsoluteFill
          style={{
            transform: `perspective(${PERSPECTIVE}px) rotateX(${tilt}deg) scale(${s}) translate(${tx}px, ${ty}px)`,
            transformOrigin: "50% 50%",
          }}
        >
          <MapBase mapSrc={p.mapSrc} rivers={p.placeholderRivers} />
          {/* Shaded relief on the same grid as the sheets, blended over them (flat = mid-grey = no change). */}
          {p.reliefSrc ? (
            <Img
              src={staticFile(p.reliefSrc)}
              style={{ position: "absolute", inset: 0, width: "100%", height: "100%", objectFit: "cover", mixBlendMode: "overlay", opacity: p.reliefMix }}
            />
          ) : null}
          {/* The plane's own edges melt into the surround (same size as the plane: see note above). */}
          <AbsoluteFill
            style={{
              background: `linear-gradient(90deg, ${E4.mapPaper} 0%, rgba(26,34,48,0) 14%, rgba(26,34,48,0) 86%, ${E4.mapPaper} 100%), linear-gradient(180deg, ${E4.mapPaper} 0%, rgba(26,34,48,0) 12%, rgba(26,34,48,0) 88%, ${E4.mapPaper} 100%)`,
            }}
          />
        </AbsoluteFill>
        {/* Haze toward the horizon */}
        <AbsoluteFill
          style={{
            background: `linear-gradient(180deg, ${E4.night} 0%, ${E4.night} 12%, rgba(30,51,80,0.55) 24%, rgba(20,34,54,0.22) 38%, rgba(6,10,18,0) 55%)`,
          }}
        />
        <svg width={WIDTH} height={HEIGHT} style={{ position: "absolute", inset: 0 }}>
          {p.zones.map((zn, i) => {
            const c = project(zn.x, zn.y);
            const o = ramp(frame, fps, zn.at, 0.8);
            const rx = zn.r * WIDTH * s * c.f;
            return (
              <g key={i} opacity={o}>
                <ellipse cx={c.X} cy={c.Y} rx={rx} ry={rx * Math.cos(th)} fill={i === 0 ? E4.iceDim : E4.canopyLine} fillOpacity={0.16} />
                <ellipse
                  cx={c.X}
                  cy={c.Y}
                  rx={rx * 0.82}
                  ry={rx * 0.82 * Math.cos(th)}
                  fill="none"
                  stroke={i === 0 ? E4.iceDim : E4.canopyLine}
                  strokeOpacity={0.75}
                  strokeWidth={2.5}
                  strokeDasharray="1 11"
                  strokeLinecap="round"
                />
              </g>
            );
          })}
        </svg>
        {p.zones.map((zn, i) => {
          const c = project(zn.x, zn.y);
          const ry = zn.r * WIDTH * s * c.f * Math.cos(th);
          return (
            <div
              key={i}
              style={{
                position: "absolute",
                left: c.X - 400,
                width: 800,
                textAlign: "center",
                top: c.Y - ry - 56,
                fontFamily: DATA_FONT,
                fontSize: TYPE.small + 4,
                letterSpacing: 0.6,
                color: E4.ice,
                textShadow: TEXT_SHADOW,
                whiteSpace: "nowrap",
                ...reveal(ramp(frame, fps, zn.at + 0.2, 0.7), 8, 6),
              }}
            >
              {zn.label}
            </div>
          );
        })}
        {p.reliefSrc || p.mapSrc ? null : (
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
            placeholder · needs relief plate
          </div>
        )}
      </AbsoluteFill>
      <AbsoluteFill
        style={{
          background: "radial-gradient(ellipse 80% 75% at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)",
          pointerEvents: "none",
        }}
      />
      <Grain opacity={0.04} />
    </AbsoluteFill>
  );
};
