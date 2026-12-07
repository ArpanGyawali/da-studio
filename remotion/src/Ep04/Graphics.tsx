import React, { useMemo } from "react";
import { AbsoluteFill, interpolate, interpolateColors, random, useCurrentFrame, useVideoConfig } from "remotion";
import { z } from "zod";
import { Grain } from "../brand/Atmosphere";
import { clamp, DATA_FONT, DISPLAY_FONT, HEIGHT, WIDTH } from "../brand/theme";
import { AltReadout } from "./Hook";
import { E4, ease, easeIn, PREVIEW_BACKING, ramp, reveal, span, tail, TEXT_SHADOW, TYPE } from "./style";

// Ep04 graphics G1, G2, G4 (GRAPHICS_PROPOSAL.md). G3 is the TrekMap (TrekMap.tsx).
// Every element time (`...At`) is seconds from the composition's own start, so the
// editor sets them from the recorded narration (playbook §1); defaults follow the
// script's estimated line times and hold every graphic >= build + 2.5 s.
// Everything is driven by useCurrentFrame and remotion's seeded random(): deterministic.

const CAPS: React.CSSProperties = {
  fontFamily: DATA_FONT,
  fontWeight: 600,
  letterSpacing: 6,
  textTransform: "uppercase",
  whiteSpace: "nowrap",
};

// ---------------------------------------------------------------------------
// G1 · Altitude drop (#34, f02). Transparent overlay over AI_CANOPY_FALL (2/2).
// A thin vertical scale on the right edge; one amber marker drops from "~3,000 m"
// toward a green CANOPY line, then the edit cuts to white. No speed or time is claimed,
// and the marker never reaches the canopy (nothing of the landing is shown).
// Optional counter (`counterFrom`): the cold-open hook froze an approximate altitude at
// its cut; G1 starts with that same number (amber, frozen), glitches, and resumes
// counting down beside the marker, which starts at the matching height on the scale.
// ---------------------------------------------------------------------------
export const altitudeDropSchema = z.object({
  topText: z.string(),
  canopyText: z.string(),
  note: z.string(),
  labelsAt: z.number().min(0),
  dropFrom: z.number().min(0),
  dropTo: z.number().min(0),
  // How far toward the canopy line the marker gets by `dropTo` (0..1). < 1 on purpose.
  reach: z.number().min(0).max(0.97),
  fadeOut: z.boolean(),
  // Metres the counter resumes from (= ALT_FROZEN_M); omit for no counter, marker from the top.
  counterFrom: z.number().min(0).optional(),
  // Metres the top tick stands for (the "~3,000 m" label).
  counterTop: z.number().min(1).optional(),
  durationSeconds: z.number().min(1).max(20),
  // Preview only: a bright cloud-like backing to judge legibility. Never ship with it on.
  previewBacking: z.boolean().optional(),
});
export type AltitudeDropProps = z.infer<typeof altitudeDropSchema>;

export const AltitudeDrop: React.FC<AltitudeDropProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const X = WIDTH - 250; // inside the TV-safe area, clear of the bottom-left "Reconstruction" tag
  const TOP = 190;
  const CANOPY = 860;
  const inO = interpolate(frame, [0, 0.3 * fps], [0, 1], clamp);
  const outO = p.fadeOut ? tail(frame, fps, durationInFrames, 0.4) : 1;
  const labels = ramp(frame, fps, p.labelsAt, 0.6);
  const lineT = ramp(frame, fps, 0, 0.7);
  const topM = p.counterTop ?? 3000;
  const hasCounter = p.counterFrom !== undefined;
  const frac0 = hasCounter ? Math.min(p.reach, Math.max(0, 1 - (p.counterFrom as number) / topM)) : 0;
  const fracAt = (f: number) =>
    frac0 + (p.reach - frac0) * interpolate(f, [p.dropFrom * fps, p.dropTo * fps], [0, 1], { ...clamp, easing: easeIn });
  const pos = (f: number) => TOP + (CANOPY - TOP) * fracAt(f);
  const my = pos(frame);
  const counterFrozen = frame < p.dropFrom * fps;
  const resumeGlitch = interpolate(frame, [p.dropFrom * fps, (p.dropFrom + 0.14) * fps], [1, 0], clamp) * (counterFrozen ? 0 : 1);
  // Streak behind the marker grows with its speed: motion without any number.
  const v = Math.max(0, my - pos(frame - 1));
  const streak = Math.min(150, v * 9);
  const lineEnd = TOP + (CANOPY - TOP) * lineT;
  const canopyHalf = 86 * labels;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {p.previewBacking ? <AbsoluteFill style={{ background: PREVIEW_BACKING }} /> : null}
      <AbsoluteFill style={{ opacity: inO * outO }}>
        {/* Soft right-edge scrim so the scale reads over bright cloud. */}
        <AbsoluteFill
          style={{ background: "linear-gradient(90deg, rgba(4,8,14,0) 62%, rgba(4,8,14,0.34) 82%, rgba(4,8,14,0.5) 100%)" }}
        />
        <svg width={WIDTH} height={HEIGHT} style={{ position: "absolute", inset: 0 }}>
          <defs>
            <linearGradient id="g1-trail" gradientUnits="userSpaceOnUse" x1={0} y1={TOP} x2={0} y2={my}>
              <stop offset="0%" stopColor={E4.amber} stopOpacity={0} />
              <stop offset="100%" stopColor={E4.amber} stopOpacity={0.75} />
            </linearGradient>
            <linearGradient id="g1-streak" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor={E4.amber} stopOpacity={0} />
              <stop offset="100%" stopColor={E4.amber} stopOpacity={0.55} />
            </linearGradient>
            <linearGradient id="g1-canopy" gradientUnits="userSpaceOnUse" x1={X - 86} y1={0} x2={X + 86} y2={0}>
              <stop offset="0%" stopColor={E4.canopyLine} stopOpacity={0} />
              <stop offset="18%" stopColor={E4.canopyLine} stopOpacity={1} />
              <stop offset="82%" stopColor={E4.canopyLine} stopOpacity={1} />
              <stop offset="100%" stopColor={E4.canopyLine} stopOpacity={0} />
            </linearGradient>
            <radialGradient id="g1-glow">
              <stop offset="0%" stopColor={E4.amber} stopOpacity={0.5} />
              <stop offset="100%" stopColor={E4.amber} stopOpacity={0} />
            </radialGradient>
          </defs>
          {/* Scale: dark under-stroke for bright footage, then the ice line, drawn top-down. */}
          <line x1={X} y1={TOP} x2={X} y2={lineEnd} stroke="#04080E" strokeOpacity={0.45} strokeWidth={8} strokeLinecap="round" />
          <line x1={X} y1={TOP} x2={X} y2={lineEnd} stroke={E4.ice} strokeOpacity={0.85} strokeWidth={2.5} />
          <line x1={X - 20} y1={TOP} x2={X + 20} y2={TOP} stroke={E4.ice} strokeOpacity={0.9} strokeWidth={3} strokeLinecap="round" />
          {/* Canopy line: grows from the scale outward. */}
          <line x1={X - canopyHalf} y1={CANOPY} x2={X + canopyHalf} y2={CANOPY} stroke="#04080E" strokeOpacity={0.4} strokeWidth={12} strokeLinecap="round" />
          <line x1={X - canopyHalf} y1={CANOPY} x2={X + canopyHalf} y2={CANOPY} stroke={E4.canopyLine} strokeOpacity={0.25} strokeWidth={12} strokeLinecap="round" />
          <line x1={X - canopyHalf} y1={CANOPY} x2={X + canopyHalf} y2={CANOPY} stroke="url(#g1-canopy)" strokeWidth={5} />
          {/* The part already fallen through. */}
          {my > TOP + 1 ? <line x1={X} y1={TOP} x2={X} y2={my} stroke="url(#g1-trail)" strokeWidth={4} /> : null}
          {/* The marker: a downward amber chevron on the scale, with a speed streak. */}
          <g transform={`translate(${X} ${my})`}>
            {streak > 2 ? <path d={`M -7 -10 L 7 -10 L 1 ${-10 - streak} L -1 ${-10 - streak} Z`} fill="url(#g1-streak)" /> : null}
            <circle r={40} fill="url(#g1-glow)" />
            <path d="M -17 -11 L 17 -11 L 0 14 Z" fill="#04080E" opacity={0.55} transform="translate(0 2)" />
            <path d="M -15 -10 L 15 -10 L 0 13 Z" fill={E4.amber} />
          </g>
        </svg>
        <div
          style={{
            position: "absolute",
            right: WIDTH - X + 38,
            top: TOP - 30,
            textAlign: "right",
            textShadow: TEXT_SHADOW,
            ...reveal(labels, 0, 6),
            transform: `translateX(${(1 - labels) * 16}px)`,
          }}
        >
          <div
            style={{
              fontFamily: DATA_FONT,
              fontWeight: 600,
              fontSize: TYPE.label + 4,
              letterSpacing: 0.5,
              color: E4.ice,
              fontVariantNumeric: "lining-nums tabular-nums",
            }}
          >
            {p.topText}
          </div>
          {p.note ? (
            <div style={{ fontFamily: DATA_FONT, fontSize: TYPE.small, color: E4.iceDim, marginTop: 2 }}>{p.note}</div>
          ) : null}
        </div>
        <div
          style={{
            position: "absolute",
            right: WIDTH - X + 108,
            top: CANOPY - 22,
            ...CAPS,
            fontSize: TYPE.small + 2,
            color: E4.canopyLine,
            textShadow: TEXT_SHADOW,
            ...reveal(labels, 0, 6),
            transform: `translateX(${(1 - labels) * 16}px)`,
          }}
        >
          {p.canopyText}
        </div>
        {hasCounter ? (
          <div style={{ position: "absolute", right: WIDTH - X + 38, top: my - 30, opacity: inO }}>
            <AltReadout metres={topM * (1 - fracAt(frame))} glitch={resumeGlitch} seed={`g1-${frame}`} frozen={counterFrozen} />
          </div>
        ) : null}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// G4 · "1 of 92" (#1, c02). Transparent overlay over AI_CANOPY_FALL (1/2).
// Centred, appearing word by word with the voice; one amber word. No box, soft
// shadow only, clear of the bottom-left "Reconstruction" label.
// ---------------------------------------------------------------------------
export const oneOf92Schema = z.object({
  lines: z
    .array(z.object({ text: z.string(), at: z.number().min(0), accent: z.string() }))
    .min(1)
    .max(2),
  wordStagger: z.number().min(0).max(1),
  size: z.number().min(40).max(160),
  durationSeconds: z.number().min(1).max(15),
  previewBacking: z.boolean().optional(),
});
export type OneOf92Props = z.infer<typeof oneOf92Schema>;

export const OneOf92: React.FC<OneOf92Props> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const out = tail(frame, fps, durationInFrames, 0.6);
  // One slow push for the whole card: the words never sit dead still.
  const push = interpolate(frame, [0, durationInFrames - 1], [1, 1.035], clamp);
  const second = p.lines[1];
  // When the second line lands, the first steps back: the eye goes to the "1".
  const stepBack = second ? ramp(frame, fps, second.at + 0.1, 0.9) : 0;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {p.previewBacking ? <AbsoluteFill style={{ background: PREVIEW_BACKING }} /> : null}
      <AbsoluteFill style={{ opacity: out }}>
        {/* Very soft central scrim: legibility over bright cloud without a visible box. */}
        <AbsoluteFill
          style={{
            background:
              "radial-gradient(ellipse 44% 32% at 50% 50%, rgba(4,8,14,0.5) 0%, rgba(4,8,14,0.28) 45%, rgba(4,8,14,0) 100%)",
            opacity: ramp(frame, fps, p.lines[0].at - 0.2, 0.6),
          }}
        />
        <AbsoluteFill
          style={{
            alignItems: "center",
            justifyContent: "center",
            transform: `scale(${push})`,
            filter: out < 0.999 ? `blur(${((1 - out) * 5).toFixed(2)}px)` : undefined,
          }}
        >
          {p.lines.map((l, li) => (
            <div
              key={li}
              style={{
                display: "flex",
                alignItems: "baseline",
                gap: p.size * 0.3,
                fontFamily: DISPLAY_FONT,
                fontWeight: 700,
                fontVariantNumeric: "lining-nums",
                fontSize: p.size,
                letterSpacing: 4,
                lineHeight: 1.18,
                textShadow: TEXT_SHADOW,
                opacity: li === 0 && second ? 1 - 0.3 * stepBack : 1,
              }}
            >
              {l.text.split(" ").map((w, wi) => {
                const o = ramp(frame, fps, l.at + wi * p.wordStagger, 0.55);
                const accent = w === l.accent;
                // The accent settles from slightly large; its glow breathes out once.
                const glow = accent ? interpolate(o, [0, 0.6, 1], [0, 1, 0.45]) : 0;
                return (
                  <span
                    key={wi}
                    style={{
                      color: accent ? E4.amber : E4.ice,
                      display: "inline-block",
                      ...reveal(o, 20, 10),
                      transform: `translateY(${(1 - o) * 20}px) scale(${accent ? 1 + 0.16 * (1 - o) : 1})`,
                      textShadow: accent
                        ? `${TEXT_SHADOW}, 0 0 ${28 + 30 * glow}px rgba(242,163,58,${(0.55 * glow).toFixed(3)})`
                        : undefined,
                    }}
                  >
                    {w}
                  </span>
                );
              })}
            </div>
          ))}
        </AbsoluteFill>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// G2 · Canopy cross-section (#49, d08–d11). Full frame.
// A side view of the forest. Three builds, one per narration beat:
//   wreckAt  "Stay with the wreck"   a plain grey seat-row block on the floor + WRECK
//   waterAt  "Or follow the water"   a thin blue line runs away along the floor
//   planeAt / roofAt  "this forest is a roof"  a search plane crosses; its dotted view
//            line stops at the treetops; the canopy gaps close and everything below dims
// No figure anywhere. Generic rainforest, not the site; not to scale.
//
// Layers, back to front (each with its own parallax depth under one slow camera push):
// sky · far ridges · interior + far trunks · back crowns · gap light · mid trunks ·
// shafts · floor, ferns, wreck, water · near trunks · mist · roof dimming · front crowns ·
// plane · foreground leaves. Labels are drawn flat in screen space at projected positions.
// ---------------------------------------------------------------------------
export const canopySectionSchema = z.object({
  wreckText: z.string(),
  canopyText: z.string(),
  planeText: z.string(),
  // Clean-frame rule (playbook §3) bans "schematic" labels; the proposal asked for a
  // small "not to scale" tag. Empty = off (creator to decide).
  scaleNote: z.string(),
  wreckAt: z.number().min(0),
  waterAt: z.number().min(0),
  planeAt: z.number().min(0),
  planeSeconds: z.number().min(1).max(12),
  roofAt: z.number().min(0),
  durationSeconds: z.number().min(2).max(40),
  // Camera: total push (scale added over the whole shot) and sideways drift in px.
  cameraPush: z.number().min(0).max(0.2).optional(),
  cameraDrift: z.number().min(0).max(120).optional(),
});
export type CanopySectionProps = z.infer<typeof canopySectionSchema>;

// The scene is drawn wider than the frame so parallax never shows an edge.
const SX0 = -280;
const SX1 = WIDTH + 280;
const CX = WIDTH / 2;
const CY = HEIGHT / 2;
const CANOPY_TOP = 340;
const CANOPY_BOTTOM = 560;
const FLOOR = 880;
const PLANE_Y = 200;
const SEAT = { x: 640, w: 170, h: 44 };
const SLANT = 0.42; // light leans right (sun high on the left)
// Gaps in the canopy (x centre, width): light reaches the floor until the roof beat.
const GAPS: [number, number][] = [
  [540, 74],
  [930, 92],
  [1330, 64],
  [1630, 84],
];

type Blob = { x: number; y: number; r: number; ph: number; shift: number; top: boolean };
type Body = { a: number; b: number; da: number; db: number };

// Front canopy: crowns between the gaps. The blobs on each gap's edge slide inward by
// `shift` as the roof closes.
const buildFront = (): { blobs: Blob[]; bodies: Body[] } => {
  const edges: number[] = [SX0];
  GAPS.forEach(([x, w]) => edges.push(x - w / 2, x + w / 2));
  edges.push(SX1);
  const blobs: Blob[] = [];
  const bodies: Body[] = [];
  for (let s = 0; s < edges.length; s += 2) {
    const a = edges[s];
    const b = edges[s + 1];
    const gi = s / 2;
    const dl = gi > 0 ? -(GAPS[gi - 1][1] / 2 + 10) : 0;
    const dr = gi < GAPS.length ? GAPS[gi][1] / 2 + 10 : 0;
    bodies.push({ a, b, da: dl, db: dr });
    // Crowns along the top.
    let px = a;
    let pr = 0;
    for (let i = 0; i < 60; i++) {
      let r = 50 + random(`fc-r-${gi}-${i}`) * 40;
      let x = i === 0 ? a + r : px + (pr + r) * 0.56;
      const last = x + r >= b;
      if (last) {
        r = Math.min(r, 74);
        x = b - r;
      }
      const y = CANOPY_TOP + 92 + random(`fc-y-${gi}-${i}`) * 34 - (r - 50) * 0.6;
      const shift = i === 0 ? dl : last ? dr : 0;
      const ph = random(`fc-p-${gi}-${i}`) * 6.28;
      blobs.push({ x, y, r, ph, shift, top: true });
      // Leafy bumps on the crown's upper edge (kept off the gap side of an edge crown).
      for (let k = 0; k < 3; k++) {
        const ang = (-150 + k * 60 + random(`fc-a-${gi}-${i}-${k}`) * 30) * (Math.PI / 180);
        const sr = r * (0.34 + random(`fc-s-${gi}-${i}-${k}`) * 0.2);
        const sx = x + Math.cos(ang) * r * 0.82;
        if ((i === 0 && dl && sx < x) || (last && dr && sx > x)) continue;
        blobs.push({ x: sx, y: y + Math.sin(ang) * r * 0.82, r: sr, ph: ph + k, shift, top: true });
      }
      if (last) break;
      px = x;
      pr = r;
    }
    // Underside: smaller, lower blobs so the canopy has a soft belly.
    for (let i = 0, x = a + 40; x < b - 36; i++) {
      const r = 30 + random(`fu-r-${gi}-${i}`) * 16;
      blobs.push({
        x,
        y: CANOPY_BOTTOM - 34 + random(`fu-y-${gi}-${i}`) * 14,
        r,
        ph: random(`fu-p-${gi}-${i}`) * 6.28,
        shift: 0,
        top: false,
      });
      x += r * 1.5;
    }
    // Gap-edge fillers (mid and bottom), which travel with the edge crowns.
    if (dl) {
      blobs.push({ x: a + 52, y: CANOPY_TOP + 150, r: 52, ph: 1, shift: dl, top: false });
      blobs.push({ x: a + 42, y: CANOPY_BOTTOM - 38, r: 42, ph: 2, shift: dl, top: false });
    }
    if (dr) {
      blobs.push({ x: b - 52, y: CANOPY_TOP + 150, r: 52, ph: 3, shift: dr, top: false });
      blobs.push({ x: b - 42, y: CANOPY_BOTTOM - 38, r: 42, ph: 4, shift: dr, top: false });
    }
  }
  return { blobs, bodies };
};

// Back canopy row: continuous, a little higher, hazier. A few emergents stand above it.
const buildBack = (): Blob[] => {
  const blobs: Blob[] = [];
  let px = SX0 - 40;
  let pr = 0;
  for (let i = 0; px < SX1 + 60; i++) {
    const r = 56 + random(`bc-r-${i}`) * 34;
    const x = px + (pr + r) * 0.62;
    blobs.push({ x, y: CANOPY_TOP + 44 + random(`bc-y-${i}`) * 26 - (r - 56) * 0.5, r, ph: random(`bc-p-${i}`) * 6.28, shift: 0, top: true });
    px = x;
    pr = r;
  }
  // Emergent crowns (clusters), kept clear of the CANOPY label and the frame centre.
  [-60, 300, 760, 1470, 1960].forEach((ex, i) => {
    const h = 58 + random(`em-h-${i}`) * 26;
    blobs.push({ x: ex, y: CANOPY_TOP - h + 40, r: 60, ph: i, shift: 0, top: true });
    blobs.push({ x: ex - 46, y: CANOPY_TOP - h + 62, r: 44, ph: i + 1, shift: 0, top: true });
    blobs.push({ x: ex + 50, y: CANOPY_TOP - h + 60, r: 46, ph: i + 2, shift: 0, top: true });
  });
  return blobs;
};

const ridgePath = (seed: string, base: number, amp: number, step: number) => {
  let d = `M ${SX0} ${HEIGHT}`;
  for (let x = SX0, i = 0; x <= SX1 + step; x += step, i++) {
    const hill = Math.sin((x + 300) / 520) * amp + Math.sin((x + 90) / 190) * amp * 0.35;
    const y = base - hill - random(`${seed}-${i}`) * 12;
    d += ` L ${x} ${y.toFixed(1)}`;
  }
  return `${d} L ${SX1} ${HEIGHT} Z`;
};

const trunkPath = (x: number, w: number, top: number, base: number, flare: number) =>
  `M ${x - w * 0.42} ${top} L ${x - w / 2} ${base - flare * 2.2} Q ${x - w / 2} ${base - flare * 0.4} ${x - w / 2 - flare} ${base} L ${x + w / 2 + flare} ${base} Q ${x + w / 2} ${base - flare * 0.4} ${x + w / 2} ${base - flare * 2.2} L ${x + w * 0.42} ${top} Z`;

const Fern: React.FC<{ x: number; y: number; size: number; color: string; seed: string; sway: number }> = ({
  x,
  y,
  size,
  color,
  seed,
  sway,
}) => (
  <g stroke={color} strokeLinecap="round" fill="none">
    {[-68, -44, -20, 6, 30, 54, 74].map((deg, i) => {
      const a = ((deg + sway * (1 + i * 0.15)) * Math.PI) / 180;
      const L = size * (0.7 + random(`${seed}-${i}`) * 0.5);
      return (
        <path
          key={i}
          d={`M ${x} ${y} Q ${x + Math.sin(a) * L * 0.55} ${y - Math.cos(a) * L * 1.0} ${x + Math.sin(a) * L} ${y - Math.cos(a) * L * 0.42}`}
          strokeWidth={size * 0.085}
        />
      );
    })}
  </g>
);

const Plane: React.FC<{ frame: number }> = ({ frame }) => (
  // Generic twin-engine silhouette, side view, flying right (no markings, no type).
  <g>
    {/* a hint of motion: two faint lines trailing off the wing and tail */}
    <line x1={-250} y1={-3} x2={-112} y2={-3} stroke={E4.ice} strokeOpacity={0.1} strokeWidth={2} strokeLinecap="round" />
    <line x1={-190} y1={8} x2={-60} y2={8} stroke={E4.ice} strokeOpacity={0.07} strokeWidth={2} strokeLinecap="round" />
    {/* far wing and tailplane, darker */}
    <path d="M -8 -3 L 30 -3 L 14 -15 L -2 -15 Z" fill="#8F9DAD" />
    <path d="M -96 -6 L -74 -6 L -84 -14 L -98 -14 Z" fill="#8F9DAD" />
    {/* fin */}
    <path d="M -90 -4 Q -100 -30 -108 -46 L -88 -46 Q -70 -24 -56 -11 Z" fill="url(#g2-plane)" />
    {/* fuselage */}
    <path
      d="M -98 -3 C -70 -13 20 -15 62 -13 C 82 -12 97 -5 100 2 C 96 9 82 12 60 12 L -36 10 C -68 8 -90 3 -98 -3 Z"
      fill="url(#g2-plane)"
    />
    {/* cockpit glass */}
    <path d="M 66 -10 L 84 -6 L 80 -2 L 64 -4 Z" fill={E4.navy} opacity={0.7} />
    {/* near wing (edge-on), nacelle, propeller disc */}
    <path d="M -22 2 L 40 0 Q 46 3 40 6 L -16 9 Q -26 6 -22 2 Z" fill="#B4C1CF" />
    <rect x={8} y={3} width={40} height={11} rx={5.5} fill="#A3B1C0" />
    <ellipse cx={50} cy={8.5} rx={2.6} ry={19} fill={E4.ice} opacity={0.22 + 0.1 * Math.sin(frame * 1.9)} />
    <circle cx={50} cy={8.5} r={3} fill="#A3B1C0" />
  </g>
);

export const CanopySection: React.FC<CanopySectionProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const fade = interpolate(frame, [0, 0.5 * fps, durationInFrames - 0.4 * fps, durationInFrames - 1], [0, 1, 1, 0], clamp);

  const front = useMemo(buildFront, []);
  const back = useMemo(buildBack, []);
  const ridgeFar = useMemo(() => ridgePath("ridge-a", 300, 26, 38), []);
  const ridgeNear = useMemo(() => ridgePath("ridge-b", 338, 16, 30), []);

  // --- timing ---
  const wreck = ramp(frame, fps, p.wreckAt, 0.8);
  const waterT = interpolate(frame, [p.waterAt * fps, (p.waterAt + 2.6) * fps], [0, 1], { ...clamp, easing: ease });
  const waterFlow = ramp(frame, fps, p.waterAt + 1.6, 1.2);
  const planeT = interpolate(frame, [p.planeAt * fps, (p.planeAt + p.planeSeconds) * fps], [0, 1], clamp);
  const planeOn = planeT > 0 && planeT < 1;
  const planeX = interpolate(planeT, [0, 1], [-220, WIDTH + 220]);
  const planeY = PLANE_Y + Math.sin(frame / 21) * 3.5;
  const roof = span(frame, fps, p.roofAt, p.roofAt + 2.2);
  const viewO = interpolate(planeT, [0.1, 0.2, 0.8, 0.9], [0, 1, 1, 0], clamp) * (planeOn ? 1 : 0);

  // --- camera: one slow push with a sideways drift; a small tilt up at the roof beat ---
  const camT = frame / Math.max(1, durationInFrames - 1);
  const s = 1 + (p.cameraPush ?? 0.06) * camT;
  const drift = p.cameraDrift ?? 44;
  const dx = interpolate(camT, [0, 1], [drift, -drift]);
  const dy = 20 * span(frame, fps, p.roofAt - 0.6, p.roofAt + 4.5);
  const layer = (d: number) => `translate(${(dx * d).toFixed(2)} ${(dy * d).toFixed(2)})`;
  const toScreen = (x: number, y: number, d = 1) => ({ x: CX + (x + dx * d - CX) * s, y: CY + (y + dy * d - CY) * s });

  // --- colours that change as the roof closes ---
  const cFrontTop = interpolateColors(roof, [0, 1], ["#3E7A50", "#1F4630"]);
  const cFront = interpolateColors(roof, [0, 1], ["#2A5839", "#163322"]);
  const cFrontHi = interpolateColors(roof, [0, 1], ["#7DBB84", "#447852"]);
  const cFrontLo = interpolateColors(roof, [0, 1], ["#12291B", "#0B1C13"]);
  const cBack = interpolateColors(roof, [0, 1], ["#2A504A", "#1A3531"]);
  const cBackHi = interpolateColors(roof, [0, 1], ["#44756A", "#2A4F47"]);

  const sway = (b: Blob, amp = 1) => ({
    x: b.x + b.shift * roof + Math.sin(frame / 38 + b.ph) * 2.6 * amp,
    y: b.y + Math.cos(frame / 47 + b.ph * 1.3) * 1.6 * amp,
  });
  // Treetop height under the plane (front crowns, at their current positions).
  const skyline = (x: number) => {
    let top = CANOPY_TOP + 120;
    for (const b of front.blobs) {
      if (!b.top) continue;
      const bx = b.x + b.shift * roof;
      const d = Math.abs(x - bx);
      if (d < b.r) top = Math.min(top, b.y - Math.sqrt(b.r * b.r - d * d));
    }
    return top;
  };
  const viewEnd = skyline(planeX) + 3;

  const waterPath = `M ${SEAT.x + SEAT.w + 26} ${FLOOR - 7} C 980 ${FLOOR - 20}, 1120 ${FLOOR + 6}, 1320 ${FLOOR - 7} S 1680 ${FLOOR + 5}, ${WIDTH + 60} ${FLOOR - 5} S ${SX1 - 60} ${FLOOR - 10}, ${SX1} ${FLOOR - 4}`;
  const lit = 1 - roof;

  const wreckLabel = toScreen(SEAT.x + SEAT.w / 2, FLOOR - SEAT.h - 64);
  const planeLabel = toScreen(planeX, planeY - 78);
  const canopyLabel = toScreen(1168, CANOPY_TOP + 108);

  return (
    <AbsoluteFill style={{ backgroundColor: E4.night, overflow: "hidden" }}>
      <AbsoluteFill style={{ opacity: fade }}>
        <svg width={WIDTH} height={HEIGHT} style={{ position: "absolute", inset: 0 }}>
          <defs>
            <linearGradient id="g2-sky" gradientUnits="userSpaceOnUse" x1={0} y1={-60} x2={0} y2={CANOPY_TOP + 60}>
              <stop offset="0%" stopColor="#070C16" />
              <stop offset="45%" stopColor="#0F1B30" />
              <stop offset="82%" stopColor="#1E3350" />
              <stop offset="100%" stopColor="#35536F" />
            </linearGradient>
            <radialGradient id="g2-sun" cx="0.5" cy="0.5" r="0.5">
              <stop offset="0%" stopColor="#CFE2F2" stopOpacity={0.32} />
              <stop offset="45%" stopColor="#8FB3D6" stopOpacity={0.12} />
              <stop offset="100%" stopColor="#8FB3D6" stopOpacity={0} />
            </radialGradient>
            <radialGradient id="g2-cloud">
              <stop offset="0%" stopColor={E4.ice} stopOpacity={0.1} />
              <stop offset="100%" stopColor={E4.ice} stopOpacity={0} />
            </radialGradient>
            <linearGradient id="g2-interior" gradientUnits="userSpaceOnUse" x1={0} y1={CANOPY_TOP} x2={0} y2={FLOOR}>
              <stop offset="0%" stopColor="#0E2118" />
              <stop offset="55%" stopColor="#1A3528" />
              <stop offset="100%" stopColor="#22402E" />
            </linearGradient>
            <linearGradient id="g2-haze" gradientUnits="userSpaceOnUse" x1={0} y1={CANOPY_BOTTOM - 40} x2={0} y2={FLOOR}>
              <stop offset="0%" stopColor="#9CC7B4" stopOpacity={0} />
              <stop offset="60%" stopColor="#9CC7B4" stopOpacity={0.13} />
              <stop offset="100%" stopColor="#9CC7B4" stopOpacity={0.05} />
            </linearGradient>
            <linearGradient id="g2-shaft" gradientUnits="userSpaceOnUse" x1={0} y1={CANOPY_BOTTOM - 90} x2={0} y2={FLOOR}>
              <stop offset="0%" stopColor="#F1F7E6" stopOpacity={0} />
              <stop offset="22%" stopColor="#F1F7E6" stopOpacity={0.44} />
              <stop offset="100%" stopColor="#DCEBD2" stopOpacity={0.07} />
            </linearGradient>
            <linearGradient id="g2-gap" gradientUnits="userSpaceOnUse" x1={0} y1={CANOPY_TOP + 20} x2={0} y2={CANOPY_BOTTOM}>
              <stop offset="0%" stopColor="#BFD9E6" stopOpacity={0.75} />
              <stop offset="100%" stopColor="#E3F0DA" stopOpacity={0.5} />
            </linearGradient>
            <radialGradient id="g2-pool">
              <stop offset="0%" stopColor="#EAF3D8" stopOpacity={0.3} />
              <stop offset="100%" stopColor="#EAF3D8" stopOpacity={0} />
            </radialGradient>
            <linearGradient id="g2-floor" gradientUnits="userSpaceOnUse" x1={0} y1={FLOOR - 10} x2={0} y2={HEIGHT + 40}>
              <stop offset="0%" stopColor="#4B3B2A" />
              <stop offset="35%" stopColor="#2E2318" />
              <stop offset="100%" stopColor="#120D08" />
            </linearGradient>
            <linearGradient id="g2-dim" gradientUnits="userSpaceOnUse" x1={0} y1={CANOPY_TOP + 110} x2={0} y2={CANOPY_BOTTOM + 40}>
              <stop offset="0%" stopColor="#04080E" stopOpacity={0} />
              <stop offset="100%" stopColor="#04080E" stopOpacity={1} />
            </linearGradient>
            <linearGradient id="g2-plane" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#E3EBF3" />
              <stop offset="100%" stopColor="#9BA9B9" />
            </linearGradient>
            <linearGradient id="g2-cone" gradientUnits="userSpaceOnUse" x1={0} y1={PLANE_Y} x2={0} y2={CANOPY_TOP + 40}>
              <stop offset="0%" stopColor={E4.ice} stopOpacity={0.2} />
              <stop offset="100%" stopColor={E4.ice} stopOpacity={0.03} />
            </linearGradient>
            <radialGradient id="g2-stop">
              <stop offset="0%" stopColor={E4.ice} stopOpacity={0.55} />
              <stop offset="100%" stopColor={E4.ice} stopOpacity={0} />
            </radialGradient>
            <radialGradient id="g2-shadow">
              <stop offset="0%" stopColor="#04080E" stopOpacity={0.55} />
              <stop offset="100%" stopColor="#04080E" stopOpacity={0} />
            </radialGradient>
            <linearGradient id="g2-front" gradientUnits="userSpaceOnUse" x1={0} y1={CANOPY_TOP - 20} x2={0} y2={CANOPY_BOTTOM + 20}>
              <stop offset="0%" stopColor={cFrontTop} />
              <stop offset="45%" stopColor={cFront} />
              <stop offset="100%" stopColor={cFrontLo} />
            </linearGradient>
            <linearGradient id="g2-back" gradientUnits="userSpaceOnUse" x1={0} y1={CANOPY_BOTTOM - 110} x2={0} y2={CANOPY_BOTTOM + 40}>
              <stop offset="0%" stopColor={cBack} stopOpacity={1} />
              <stop offset="100%" stopColor={cBack} stopOpacity={0} />
            </linearGradient>
            <radialGradient id="g2-gapglow">
              <stop offset="0%" stopColor="#E6F2E4" stopOpacity={0.62} />
              <stop offset="55%" stopColor="#BFDCD4" stopOpacity={0.3} />
              <stop offset="100%" stopColor="#BFDCD4" stopOpacity={0} />
            </radialGradient>
            <linearGradient id="g2-seat" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#A2AAB4" />
              <stop offset="100%" stopColor="#6C747E" />
            </linearGradient>
          </defs>

          <g transform={`translate(${CX} ${CY}) scale(${s.toFixed(5)}) translate(${-CX} ${-CY})`}>
            {/* Sky: overcast daylight seen from the dark, a soft bright patch high on the left */}
            <g transform={layer(0.15)}>
              <rect x={SX0} y={-120} width={SX1 - SX0} height={CANOPY_TOP + 240} fill="url(#g2-sky)" />
              <ellipse cx={420} cy={250} rx={760} ry={300} fill="url(#g2-sun)" />
              {[0, 1, 2, 3, 4].map((i) => {
                const w = 380 + random(`cl-w-${i}`) * 360;
                const x = ((random(`cl-x-${i}`) * (SX1 - SX0 + 800) + frame * (0.12 + i * 0.03)) % (SX1 - SX0 + 800)) + SX0 - 400;
                return <ellipse key={i} cx={x} cy={70 + random(`cl-y-${i}`) * 190} rx={w} ry={26 + random(`cl-h-${i}`) * 22} fill="url(#g2-cloud)" />;
              })}
            </g>
            {/* Far forested ridges, hazed toward the sky colour */}
            <g transform={layer(0.35)}>
              <path d={ridgeFar} fill="#22384F" />
            </g>
            <g transform={layer(0.5)}>
              <path d={ridgeNear} fill="#213D48" />
            </g>

            {/* Interior: dark green air, far trunks hazed */}
            <g transform={layer(0.7)}>
              <rect x={SX0} y={CANOPY_TOP + 40} width={SX1 - SX0} height={FLOOR - CANOPY_TOP + 60} fill="url(#g2-interior)" />
              {Array.from({ length: 30 }).map((_, i) => {
                const x = SX0 + 30 + i * 84 + random(`ft-${i}`) * 50;
                const w = 6 + random(`ft-w-${i}`) * 9;
                return <rect key={i} x={x} y={CANOPY_TOP + 60} width={w} height={FLOOR - CANOPY_TOP} fill="#2C4A3D" opacity={0.55 + random(`ft-o-${i}`) * 0.3} />;
              })}
              <rect x={SX0} y={CANOPY_BOTTOM - 40} width={SX1 - SX0} height={FLOOR - CANOPY_BOTTOM + 60} fill="url(#g2-haze)" />
            </g>

            {/* Back crowns */}
            <g transform={layer(0.85)}>
              {back.map((b, i) => {
                const q = sway(b, 0.7);
                return <circle key={`h${i}`} cx={q.x - 2} cy={q.y - 5} r={b.r} fill={cBackHi} />;
              })}
              {back.map((b, i) => {
                const q = sway(b, 0.7);
                return <circle key={i} cx={q.x} cy={q.y} r={b.r} fill={cBack} />;
              })}
              <rect x={SX0} y={CANOPY_TOP + 60} width={SX1 - SX0} height={CANOPY_BOTTOM - CANOPY_TOP - 20} fill="url(#g2-back)" />
            </g>

            {/* Mid trunks and lianas */}
            <g transform={layer(0.9)}>
              {Array.from({ length: 13 }).map((_, i) => {
                const x = SX0 + 90 + i * 196 + random(`mt-${i}`) * 90;
                const w = 15 + random(`mt-w-${i}`) * 12;
                return <path key={i} d={trunkPath(x, w, CANOPY_BOTTOM - 60, FLOOR + 6, 8)} fill="#11241A" />;
              })}
              {Array.from({ length: 7 }).map((_, i) => {
                const x1 = SX0 + 200 + i * 350 + random(`li-${i}`) * 120;
                const x2 = x1 + 150 + random(`li-w-${i}`) * 160;
                const sag = 90 + random(`li-s-${i}`) * 130 + Math.sin(frame / 55 + i) * 3;
                return (
                  <path
                    key={i}
                    d={`M ${x1} ${CANOPY_BOTTOM - 20} Q ${(x1 + x2) / 2 + Math.sin(frame / 60 + i * 2) * 5} ${CANOPY_BOTTOM + sag} ${x2} ${CANOPY_BOTTOM - 20}`}
                    fill="none"
                    stroke="#14271C"
                    strokeWidth={3}
                  />
                );
              })}
            </g>

            {/* Light: bright slots in the canopy, shafts to the floor, pools on the ground */}
            <g transform={layer(1)} opacity={lit}>
              {GAPS.map(([x, w], i) => (
                <ellipse key={i} cx={x} cy={CANOPY_TOP + 140} rx={w / 2 + 40} ry={150} fill="url(#g2-gapglow)" opacity={0.8} />
              ))}
              {GAPS.map(([x, w], i) => {
                const y0 = CANOPY_BOTTOM - 90;
                const run = (FLOOR - y0) * SLANT;
                const shimmer = 0.82 + 0.18 * Math.sin(frame / 34 + i * 1.7);
                return (
                  <g key={i} opacity={shimmer}>
                    <polygon
                      points={`${x - w / 2 - 8},${y0} ${x + w / 2 + 8},${y0} ${x + run + w * 1.5},${FLOOR + 4} ${x + run - w * 1.35},${FLOOR + 4}`}
                      fill="url(#g2-shaft)"
                      opacity={0.42}
                    />
                    <polygon
                      points={`${x - w / 2 + 10},${y0} ${x + w / 2 - 12},${y0} ${x + run + w * 0.75},${FLOOR + 4} ${x + run - w * 0.6},${FLOOR + 4}`}
                      fill="url(#g2-shaft)"
                      opacity={0.6}
                    />
                    <ellipse cx={x + run + 6} cy={FLOOR + 2} rx={w * 2.1} ry={24} fill="url(#g2-pool)" />
                  </g>
                );
              })}
              {/* motes drifting in the shafts */}
              {Array.from({ length: 44 }).map((_, i) => {
                const [gx, gw] = GAPS[i % GAPS.length];
                const y0 = CANOPY_BOTTOM - 30;
                const k = (random(`mo-k-${i}`) + frame * (0.0009 + random(`mo-v-${i}`) * 0.0012)) % 1;
                const y = FLOOR - 10 - k * (FLOOR - y0 - 20);
                const t = (y - y0) / (FLOOR - y0);
                const spread = gw * (0.4 + t * 0.7);
                const x = gx + (y - y0) * SLANT + (random(`mo-x-${i}`) - 0.5) * 2 * spread + Math.sin(frame / 40 + i) * 5;
                const tw = 0.35 + 0.65 * Math.abs(Math.sin(frame / 23 + i * 2.1));
                return <circle key={i} cx={x} cy={y} r={1.6 + random(`mo-r-${i}`) * 1.8} fill="#F6FAEA" opacity={0.5 * tw * Math.sin(k * Math.PI)} />;
              })}
            </g>

            {/* Floor, ferns, the wreck block, the water line */}
            <g transform={layer(1)}>
              <path
                d={`M ${SX0} ${FLOOR} Q 200 ${FLOOR - 12} 620 ${FLOOR - 2} T 1400 ${FLOOR - 2} T ${SX1} ${FLOOR} L ${SX1} ${HEIGHT + 200} L ${SX0} ${HEIGHT + 200} Z`}
                fill="url(#g2-floor)"
              />
              {Array.from({ length: 17 }).map((_, i) => {
                const x = SX0 + 60 + i * 150 + random(`bf-${i}`) * 70;
                if (x > SEAT.x - 90 && x < SEAT.x + SEAT.w + 70) return null;
                return (
                  <Fern
                    key={i}
                    x={x}
                    y={FLOOR + 2}
                    size={54 + random(`bf-s-${i}`) * 40}
                    color={i % 3 === 0 ? "#34593F" : "#284A34"}
                    seed={`bf${i}`}
                    sway={Math.sin(frame / 44 + i) * 2.2}
                  />
                );
              })}
              {/* Wreck: a plain grey block, nothing more */}
              <g opacity={wreck} transform={`translate(0 ${(1 - wreck) * 12})`}>
                <ellipse cx={SEAT.x + SEAT.w / 2} cy={FLOOR + 1} rx={SEAT.w * 0.62} ry={9} fill="#04080E" opacity={0.5} />
                <rect x={SEAT.x} y={FLOOR - SEAT.h - 2} width={SEAT.w} height={SEAT.h} rx={9} fill="url(#g2-seat)" />
                <rect x={SEAT.x + 8} y={FLOOR - SEAT.h} width={SEAT.w - 16} height={3} rx={1.5} fill="#D5DCE4" opacity={0.55 * (0.4 + 0.6 * lit)} />
              </g>
              {/* Water line running away along the floor */}
              {waterT > 0 ? (
                <g>
                  <path d={waterPath} pathLength={1} fill="none" stroke={E4.water} strokeOpacity={0.25} strokeWidth={24} strokeLinecap="round" strokeDasharray="1 1" strokeDashoffset={1 - waterT} />
                  <path d={waterPath} pathLength={1} fill="none" stroke={E4.water} strokeWidth={8} strokeLinecap="round" strokeDasharray="1 1" strokeDashoffset={1 - waterT} />
                  <path
                    d={waterPath}
                    pathLength={100}
                    fill="none"
                    stroke="#EAF6FF"
                    strokeOpacity={0.75 * waterFlow}
                    strokeWidth={2.2}
                    strokeLinecap="round"
                    strokeDasharray="1.1 4.6"
                    strokeDashoffset={-frame * 0.085}
                  />
                </g>
              ) : null}
            </g>

            {/* Near trunks with buttress roots; front ferns */}
            <g transform={layer(1.14)}>
              {[-150, 118, 392, 1148, 1482, 1806, 2080].map((x, i) => (
                <path key={i} d={trunkPath(x, 38 + random(`nt-w-${i}`) * 16, CANOPY_BOTTOM - 80, FLOOR + 26, 26)} fill="#0C1A12" />
              ))}
              {[-90, 250, 520, 1000, 1290, 1640, 1930, 2140].map((x, i) => (
                <Fern key={i} x={x} y={FLOOR + 44} size={84 + random(`nf-s-${i}`) * 34} color="#12281B" seed={`nf${i}`} sway={Math.sin(frame / 40 + i * 1.3) * 2.6} />
              ))}
            </g>

            {/* Ground mist */}
            <g transform={layer(1.08)} opacity={0.55 + 0.45 * lit}>
              {[0, 1, 2, 3].map((i) => {
                const span2 = SX1 - SX0 + 1200;
                const x = ((random(`mi-x-${i}`) * span2 + frame * (0.35 + i * 0.12)) % span2) + SX0 - 600;
                return <ellipse key={i} cx={x} cy={FLOOR - 70 - i * 34} rx={620 + i * 90} ry={46 + i * 8} fill="url(#g2-cloud)" opacity={0.9} />;
              })}
            </g>

            {/* Everything below the canopy dims as the roof closes */}
            <rect x={SX0} y={CANOPY_TOP + 110} width={SX1 - SX0} height={HEIGHT} fill="url(#g2-dim)" opacity={0.68 * roof} />

            {/* Front crowns: rim light first, then the mass, then leaf texture */}
            <g transform={layer(1)}>
              {front.blobs.map((b, i) => {
                if (!b.top) return null;
                const q = sway(b);
                return <circle key={`h${i}`} cx={q.x - 3} cy={q.y - 6} r={b.r} fill={cFrontHi} />;
              })}
              {front.bodies.map((b, i) => {
                const a = b.a + 14 + b.da * roof;
                const e = b.b - 14 + b.db * roof;
                return <rect key={`b${i}`} x={a} y={CANOPY_TOP + 96} width={e - a} height={CANOPY_BOTTOM - CANOPY_TOP - 128} rx={34} fill="url(#g2-front)" />;
              })}
              {front.blobs.map((b, i) => {
                const q = sway(b, b.top ? 1 : 0.5);
                return <circle key={i} cx={q.x} cy={q.y} r={b.r} fill="url(#g2-front)" />;
              })}
              {front.blobs.map((b, i) => {
                if (!b.top) return null;
                const q = sway(b);
                // soft shade under each crown: depth without polka dots
                return b.r > 48 ? <ellipse key={`t${i}`} cx={q.x + b.r * 0.12} cy={q.y + b.r * 0.62} rx={b.r * 0.8} ry={b.r * 0.5} fill="url(#g2-shadow)" opacity={0.26} /> : null;
              })}
              {/* the plane's soft shadow on the treetops */}
              {planeOn ? <ellipse cx={planeX - 26} cy={skyline(planeX - 26) + 26} rx={130} ry={22} fill="url(#g2-shadow)" opacity={0.8} /> : null}
            </g>

            {/* The plane and its view line: dotted, stopping at the treetops */}
            <g transform={layer(1)}>
              <g opacity={viewO}>
                <polygon points={`${planeX - 4},${planeY + 20} ${planeX + 4},${planeY + 20} ${planeX + 34},${viewEnd} ${planeX - 34},${viewEnd}`} fill="url(#g2-cone)" />
                <line
                  x1={planeX}
                  y1={planeY + 26}
                  x2={planeX}
                  y2={viewEnd - 6}
                  stroke={E4.ice}
                  strokeWidth={3.5}
                  strokeDasharray="1 13"
                  strokeDashoffset={-frame * 0.9}
                  strokeLinecap="round"
                />
                <ellipse cx={planeX} cy={viewEnd} rx={52} ry={12} fill="url(#g2-stop)" />
                <line x1={planeX - 26} y1={viewEnd} x2={planeX + 26} y2={viewEnd} stroke={E4.ice} strokeWidth={3.5} strokeLinecap="round" />
              </g>
              {planeOn ? (
                <g transform={`translate(${planeX} ${planeY}) rotate(${(Math.cos(frame / 21) * 0.8).toFixed(2)}) scale(1.25)`}>
                  <Plane frame={frame} />
                </g>
              ) : null}
            </g>
          </g>
        </svg>

        {/* Foreground leaves, out of focus (a handful of small blurred shapes) */}
        <AbsoluteFill style={{ filter: "blur(7px)", opacity: 0.92 }}>
          <svg width={WIDTH} height={HEIGHT} style={{ position: "absolute", inset: 0, overflow: "visible" }}>
            <g transform={`translate(${CX} ${CY}) scale(${s.toFixed(5)}) translate(${-CX} ${-CY}) ${layer(1.9)}`} fill="#070F0B">
              {[
                // broad, low leaf masses only: nothing upright or limb-like
                [-80, 1080, 380, 90, -16],
                [160, 1140, 320, 74, -6],
                [2000, 1080, 380, 90, 16],
                [1760, 1140, 320, 74, 6],
              ].map(([x, y, rx, ry, rot], i) => (
                <ellipse key={i} cx={x} cy={y} rx={rx} ry={ry} transform={`rotate(${rot + Math.sin(frame / 50 + i) * 1.4} ${x} ${y})`} />
              ))}
            </g>
          </svg>
        </AbsoluteFill>

        {/* Labels: each only when its thing appears; three at most */}
        <div
          style={{
            position: "absolute",
            left: wreckLabel.x,
            top: wreckLabel.y,
            ...CAPS,
            fontSize: TYPE.small + 4,
            color: E4.ice,
            textShadow: TEXT_SHADOW,
            ...reveal(ramp(frame, fps, p.wreckAt + 0.35, 0.6)),
            opacity: ramp(frame, fps, p.wreckAt + 0.35, 0.6) * (1 - 0.3 * roof),
            marginLeft: -200,
            width: 400,
            textAlign: "center",
          }}
        >
          {p.wreckText}
        </div>
        {planeOn ? (
          <div
            style={{
              position: "absolute",
              left: planeLabel.x - 300,
              width: 600,
              textAlign: "center",
              top: planeLabel.y,
              ...CAPS,
              fontSize: TYPE.small + 4,
              color: E4.ice,
              // readable only while the whole label is inside the TV-safe area
              opacity: interpolate(planeT, [0.13, 0.22, 0.68, 0.78], [0, 1, 1, 0], clamp),
              textShadow: TEXT_SHADOW,
            }}
          >
            {p.planeText}
          </div>
        ) : null}
        <div
          style={{
            position: "absolute",
            left: canopyLabel.x - 300,
            width: 600,
            textAlign: "center",
            top: canopyLabel.y,
            ...CAPS,
            letterSpacing: 14,
            fontSize: TYPE.label,
            color: "#BFE6C4",
            textShadow: TEXT_SHADOW,
            ...reveal(ramp(frame, fps, p.roofAt + 0.9, 0.9), 10, 8),
          }}
        >
          {p.canopyText}
        </div>
        {p.scaleNote ? (
          <div
            style={{
              position: "absolute",
              right: 170,
              bottom: 110,
              fontFamily: DATA_FONT,
              fontSize: TYPE.small,
              color: E4.slate,
              opacity: ramp(frame, fps, 0.6, 0.6),
              textShadow: TEXT_SHADOW,
            }}
          >
            {p.scaleNote}
          </div>
        ) : null}
      </AbsoluteFill>
      <AbsoluteFill
        style={{
          background: "radial-gradient(ellipse 82% 78% at 50% 46%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)",
          pointerEvents: "none",
        }}
      />
      <Grain opacity={0.045} />
    </AbsoluteFill>
  );
};
