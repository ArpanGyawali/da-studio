import React from "react";
import {
  AbsoluteFill,
  interpolate,
  random,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { z } from "zod";
import {
  CardShell,
  Kicker,
  SourceLine,
  Spindrift,
  useClean,
} from "../brand/Atmosphere";
import {
  clamp,
  COLORS,
  DATA_FONT,
  DISPLAY_FONT,
  easeInOut,
  easeOut,
} from "../brand/theme";
import { WindStreaks } from "../Stats/Stats";

// Stylised explainer diagrams. None of them is to scale or a real profile: the
// layouts are schematic and every card says so. People are anonymous icons.

// Status green for "full" (oxygen cache only; not a brand colour elsewhere).
const FULL_GREEN = "#6CCB8F";

const Heading: React.FC<{ kicker: string; title: string }> = ({
  kicker,
  title,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const o = interpolate(frame, [0.1 * fps, 0.8 * fps], [0, 1], clamp);
  return (
    <div
      style={{
        position: "absolute",
        left: 160,
        top: 110,
        right: 160,
        opacity: o,
      }}
    >
      <Kicker text={kicker} />
      <div
        style={{
          fontFamily: DISPLAY_FONT,
          fontVariantNumeric: "lining-nums",
          fontWeight: 700,
          fontSize: 64,
          color: COLORS.ice,
          marginTop: 10,
        }}
      >
        {title}
      </div>
    </div>
  );
};

// Anonymous climber icon (head, body, pack, headlamp). No face, no features.
const ClimberIcon: React.FC<{
  x: number;
  y: number;
  scale?: number;
  color?: string;
  opacity?: number;
}> = ({ x, y, scale = 1, color = COLORS.iceDim, opacity = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${scale})`} opacity={opacity}>
    {/* Feet at (0,0). */}
    <path d="M -10 0 L -4 -34 L 4 -34 L 12 0 Z" fill={color} />
    <path d="M -14 -32 L -12 -70 L 14 -70 L 14 -32 Z" fill={color} />
    <rect x={-24} y={-68} width={12} height={30} rx={3} fill={color} />
    <circle cx={1} cy={-84} r={12} fill={color} />
    <circle cx={12} cy={-86} r={4} fill="#FFF6E5" />
    {/* Ice axe. */}
    <line
      x1={14}
      y1={-60}
      x2={32}
      y2={-20}
      stroke={color}
      strokeWidth={4}
      strokeLinecap="round"
    />
  </g>
);

// ---------------------------------------------------------------------------
// Rope plan: side profile, two lead Sherpas ahead fixing line on the steep
// sections, headlamps behind. Then the rope ahead is not there.
// ---------------------------------------------------------------------------

const leadSherpa = z.object({ name: z.string(), team: z.string() });

export const ropePlanSchema = z.object({
  kicker: z.string(),
  title: z.string(),
  plan: z.string(),
  sherpaA: leadSherpa,
  sherpaB: leadSherpa,
  climbersLabel: z.string(),
  // Second beat: the rope ahead stays unfixed.
  failAt: z.number().min(1),
  failText: z.string(),
  sourceNote: z.string(),
  durationSeconds: z.number().min(5).max(30),
});

export type RopePlanProps = z.infer<typeof ropePlanSchema>;

// Ridge profile (stylised). Two steep steps: [base, top] for each.
const RIDGE: [number, number][] = [
  [0, 900],
  [260, 840],
  [520, 770],
  [700, 730],
  [760, 560],
  [1000, 510],
  [1160, 480],
  [1215, 340],
  [1480, 290],
  [1920, 210],
];
const STEPS: [number, number][][] = [
  [
    [690, 732],
    [700, 730],
    [760, 560],
    [800, 552],
  ],
  [
    [1150, 482],
    [1160, 480],
    [1215, 340],
    [1260, 331],
  ],
];
const ridgeY = (x: number) => {
  for (let i = 1; i < RIDGE.length; i++) {
    const [x0, y0] = RIDGE[i - 1];
    const [x1, y1] = RIDGE[i];
    if (x <= x1) return y0 + ((y1 - y0) * (x - x0)) / Math.max(x1 - x0, 1);
  }
  return RIDGE[RIDGE.length - 1][1];
};
const toPath = (pts: [number, number][]) =>
  pts.map(([x, y], i) => `${i === 0 ? "M" : "L"}${x} ${y}`).join(" ");

export const RopePlan: React.FC<RopePlanProps> = (p) => (
  <CardShell>
    <RopeContent {...p} />
    <SourceLine text={p.sourceNote} />
  </CardShell>
);

const RopeContent: React.FC<RopePlanProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const fail = interpolate(
    frame,
    [p.failAt * fps, (p.failAt + 1.2) * fps],
    [0, 1],
    { ...clamp, easing: easeInOut },
  );
  const planIn = interpolate(frame, [0.8 * fps, 1.6 * fps], [0, 1], clamp);
  const sherpaIn = (at: number) =>
    spring({
      frame: frame - at * fps,
      fps,
      config: { damping: 16, stiffness: 160 },
    });
  const ropeDraw = (at: number) =>
    interpolate(frame, [at * fps, (at + 1.6) * fps], [0, 1], {
      ...clamp,
      easing: easeInOut,
    });
  const ropes = [ropeDraw(1.8), ropeDraw(2.8)];
  const sherpas = [
    { s: p.sherpaA, x: 800, y: 552, at: 1.2 },
    { s: p.sherpaB, x: 1262, y: 331, at: 1.6 },
  ];
  // Headlamps behind: spread out on the lower slope; in the second beat they
  // bunch up under the first steep step.
  const lamps = new Array(9).fill(0).map((_, i) => {
    const spread = 150 + i * 58;
    const bunched = 520 + i * 19 + random(`rl-${i}`) * 8;
    const x = interpolate(fail, [0, 1], [spread, bunched]);
    return { x, y: ridgeY(x) - 30 };
  });
  const failIn = interpolate(
    frame,
    [(p.failAt + 0.8) * fps, (p.failAt + 1.8) * fps],
    [0, 1],
    { ...clamp, easing: easeOut },
  );
  return (
    <AbsoluteFill style={{ fontFamily: DATA_FONT }}>
      <svg
        width={1920}
        height={1080}
        style={{ position: "absolute", left: 0, top: 0 }}
      >
        <defs>
          <linearGradient id="ropeRidge" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#1A2740" />
            <stop offset="0.5" stopColor="#0B1424" />
            <stop offset="1" stopColor="#03060C" />
          </linearGradient>
        </defs>
        <path
          d={`${toPath(RIDGE)} L1920 1080 L0 1080 Z`}
          fill="url(#ropeRidge)"
        />
        <path
          d={toPath(RIDGE)}
          fill="none"
          stroke={COLORS.iceDim}
          strokeWidth={3}
          opacity={0.55}
        />
        {/* Steep sections: highlighted on the ridge line. */}
        {STEPS.map((st, i) => (
          <path
            key={`step-${i}`}
            d={toPath(st)}
            fill="none"
            stroke={COLORS.ice}
            strokeWidth={8}
            strokeLinecap="round"
            opacity={0.35}
          />
        ))}
        {/* Fixed line (plan), then the same sections left bare (red, dashed). */}
        {STEPS.map((st, i) => {
          const rope = st.map(([x, y]) => [x - 6, y - 16] as [number, number]);
          return (
            <g key={`rope-${i}`}>
              <path
                d={toPath(rope)}
                fill="none"
                stroke={COLORS.cold}
                strokeWidth={6}
                strokeLinecap="round"
                strokeLinejoin="round"
                pathLength={1}
                strokeDasharray="1 1"
                strokeDashoffset={1 - ropes[i]}
                opacity={1 - fail}
              />
              {rope.map(([x, y], k) => (
                <circle
                  key={k}
                  cx={x}
                  cy={y}
                  r={7}
                  fill={COLORS.cold}
                  opacity={
                    (1 - fail) *
                    interpolate(ropes[i], [k / 4, k / 4 + 0.15], [0, 1], clamp)
                  }
                />
              ))}
              <path
                d={toPath(rope)}
                fill="none"
                stroke={COLORS.red}
                strokeWidth={5}
                strokeDasharray="14 14"
                strokeLinecap="round"
                opacity={fail}
              />
            </g>
          );
        })}
        {sherpas.map(({ s, x, y, at }) => {
          const k = sherpaIn(at);
          return (
            <ClimberIcon
              key={s.name}
              x={x}
              y={y}
              scale={1.1 * (0.7 + 0.3 * k)}
              color={COLORS.ice}
              opacity={k * (1 - 0.8 * fail)}
            />
          );
        })}
        {lamps.map((q, i) => {
          const at = (0.4 + i * 0.08) * fps;
          const o = interpolate(frame, [at, at + 6], [0, 1], clamp);
          const flicker = 0.75 + 0.25 * Math.sin(frame / 5 + i * 1.7);
          return (
            <g key={i} opacity={o}>
              <circle
                cx={q.x}
                cy={q.y}
                r={18}
                fill={COLORS.warm}
                opacity={0.2 * flicker}
              />
              <circle
                cx={q.x}
                cy={q.y}
                r={6}
                fill="#FFF6E5"
                opacity={flicker}
              />
            </g>
          );
        })}
      </svg>
      {sherpas.map(({ s, x, y, at }) => {
        const k = sherpaIn(at + 0.3);
        return (
          <div
            key={`${s.name}-label`}
            style={{
              position: "absolute",
              left: x + 50,
              top: y - 140,
              opacity: Math.min(k, 1) * (1 - 0.65 * fail),
              textShadow: "0 2px 10px rgba(0,0,0,0.9)",
              whiteSpace: "nowrap",
            }}
          >
            <div style={{ fontSize: 40, fontWeight: 600, color: COLORS.ice }}>
              {s.name}
            </div>
            <div style={{ fontSize: 28, color: COLORS.slate }}>{s.team}</div>
          </div>
        );
      })}
      <div
        style={{
          position: "absolute",
          left: 160,
          top: ridgeY(200) - 150,
          fontSize: 32,
          fontWeight: 600,
          color: COLORS.warm,
          opacity: interpolate(frame, [1 * fps, 1.8 * fps], [0, 1], clamp),
          textShadow: "0 2px 10px rgba(0,0,0,0.9)",
        }}
      >
        {p.climbersLabel}
      </div>
      <Heading kicker={p.kicker} title={p.title} />
      <div
        style={{
          position: "absolute",
          left: 160,
          top: 270,
          width: 820,
          fontSize: 34,
          lineHeight: 1.35,
          color: COLORS.iceDim,
          opacity: planIn * (1 - 0.6 * fail),
        }}
      >
        {p.plan}
      </div>
      <div
        style={{
          position: "absolute",
          right: 160,
          bottom: 190,
          textAlign: "right",
          opacity: failIn,
          transform: `translateY(${(1 - failIn) * 18}px)`,
        }}
      >
        <div
          style={{
            fontFamily: DISPLAY_FONT,
            fontWeight: 700,
            fontSize: 88,
            color: COLORS.ice,
            lineHeight: 1.1,
          }}
        >
          {p.failText}
        </div>
        <div
          style={{
            marginTop: 18,
            marginLeft: "auto",
            width: 260 * failIn,
            height: 5,
            backgroundColor: COLORS.red,
          }}
        />
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Oxygen cache: full bottles at a marker, a reported radio claim, the reveal.
// ---------------------------------------------------------------------------

export const oxygenCacheSchema = z.object({
  kicker: z.string(),
  title: z.string(),
  place: z.string(),
  bottleCount: z.number().int().min(1).max(4),
  bottleLabel: z.string(),
  callAt: z.number().min(0),
  // Reported words: printed without quotation marks.
  callText: z.string(),
  callAttribution: z.string(),
  callNote: z.string(),
  revealAt: z.number().min(0),
  revealText: z.string(),
  sourceNote: z.string(),
  durationSeconds: z.number().min(5).max(30),
});

export type OxygenCacheProps = z.infer<typeof oxygenCacheSchema>;

export const OxygenCache: React.FC<OxygenCacheProps> = (p) => (
  <CardShell>
    <OxygenContent {...p} />
    <SourceLine text={p.sourceNote} />
  </CardShell>
);

const Bottle: React.FC<{
  x: number;
  y: number;
  fill: number;
  glow: number;
  opacity: number;
}> = ({ x, y, fill, glow, opacity }) => {
  const w = 86;
  const h = 250;
  const inner = h - 24;
  return (
    <g transform={`translate(${x} ${y})`} opacity={opacity}>
      {/* Valve and neck. */}
      <rect
        x={-16}
        y={-h - 52}
        width={32}
        height={22}
        rx={4}
        fill={COLORS.slate}
      />
      <rect x={-10} y={-h - 32} width={20} height={34} fill={COLORS.slate} />
      <rect
        x={-w / 2}
        y={-h}
        width={w}
        height={h}
        rx={w / 2.4}
        fill={COLORS.panel}
        stroke={COLORS.iceDim}
        strokeWidth={4}
      />
      <rect
        x={-w / 2 + 12}
        y={-12 - inner * fill}
        width={w - 24}
        height={inner * fill}
        rx={(w - 24) / 2.4}
        fill={FULL_GREEN}
        style={{
          filter: `drop-shadow(0 0 ${10 + glow * 26}px ${FULL_GREEN}AA)`,
        }}
      />
    </g>
  );
};

const OxygenContent: React.FC<OxygenCacheProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const markerIn = spring({
    frame: frame - 0.6 * fps,
    fps,
    config: { damping: 16, stiffness: 150 },
  });
  const fill = interpolate(frame, [1.2 * fps, 2.6 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const callIn = interpolate(
    frame,
    [p.callAt * fps, (p.callAt + 0.6) * fps],
    [0, 1],
    { ...clamp, easing: easeOut },
  );
  const chars = Math.round(
    interpolate(
      frame,
      [
        (p.callAt + 0.4) * fps,
        (p.callAt + 0.4) * fps + p.callText.length * 1.4,
      ],
      [0, p.callText.length],
      clamp,
    ),
  );
  const reveal = interpolate(
    frame,
    [p.revealAt * fps, (p.revealAt + 0.8) * fps],
    [0, 1],
    { ...clamp, easing: easeOut },
  );
  const strike = interpolate(
    frame,
    [(p.revealAt - 0.6) * fps, p.revealAt * fps],
    [0, 1],
    { ...clamp, easing: easeInOut },
  );
  const glow = reveal * (0.6 + 0.4 * Math.sin(frame / 6));
  const mx = 520;
  const baseY = 800;
  const bottles = new Array(p.bottleCount).fill(0).map((_, i) => {
    const gap = 130;
    return mx - ((p.bottleCount - 1) * gap) / 2 + i * gap;
  });
  return (
    <AbsoluteFill style={{ fontFamily: DATA_FONT }}>
      <svg
        width={1920}
        height={1080}
        style={{ position: "absolute", left: 0, top: 0 }}
      >
        {/* Snow shelf under the cache (stylised). */}
        <path
          d={`M 120 ${baseY + 6} Q ${mx} ${baseY - 30} 900 ${baseY + 10} L 900 ${baseY + 60} L 120 ${baseY + 60} Z`}
          fill="#16233A"
          opacity={markerIn}
        />
        {bottles.map((x, i) => (
          <Bottle
            key={i}
            x={x}
            y={baseY - 4}
            fill={fill}
            glow={glow}
            opacity={markerIn}
          />
        ))}
        {/* Bubble tail toward the cache. */}
        <path
          d="M 1012 515 L 930 600 L 1012 570 Z"
          fill={COLORS.panel}
          stroke={COLORS.red}
          strokeWidth={3}
          opacity={callIn * (1 - 0.5 * reveal)}
        />
      </svg>
      {/* Place marker above the bottles. */}
      <div
        style={{
          position: "absolute",
          left: mx - 300,
          width: 600,
          top: 360,
          textAlign: "center",
          opacity: markerIn,
          transform: `translateY(${(1 - markerIn) * 20}px)`,
        }}
      >
        <div style={{ fontSize: 44, fontWeight: 600, color: COLORS.ice }}>
          {p.place}
        </div>
        <div
          style={{
            margin: "10px auto 0",
            width: 3,
            height: 60,
            backgroundColor: COLORS.iceDim,
          }}
        />
      </div>
      {bottles.map((x, i) => (
        <div
          key={`label-${i}`}
          style={{
            position: "absolute",
            left: x - 100,
            width: 200,
            top: baseY + 24,
            textAlign: "center",
            fontSize: 34,
            fontWeight: 800,
            letterSpacing: 4,
            textTransform: "uppercase",
            color: FULL_GREEN,
            opacity: interpolate(fill, [0.7, 1], [0, 1], clamp),
          }}
        >
          {p.bottleLabel}
        </div>
      ))}
      <div
        style={{
          position: "absolute",
          left: 1010,
          right: 160,
          top: 330,
          padding: "34px 40px",
          borderRadius: 18,
          backgroundColor: COLORS.panel,
          border: `3px solid ${COLORS.red}`,
          opacity: callIn * (1 - 0.5 * reveal),
          transform: `translateY(${(1 - callIn) * 20}px)`,
        }}
      >
        <Kicker text="By radio" color={COLORS.red} style={{ fontSize: 24 }} />
        <div
          style={{
            position: "relative",
            marginTop: 14,
            fontSize: 52,
            fontWeight: 600,
            lineHeight: 1.2,
            color: COLORS.ice,
            minHeight: 125,
          }}
        >
          <span
            style={{
              textDecorationLine: strike > 0 ? "line-through" : "none",
              textDecorationThickness: 5,
              textDecorationColor: `rgba(229, 83, 75, ${strike})`,
            }}
          >
            {p.callText.slice(0, chars)}
          </span>
        </div>
        <div style={{ marginTop: 18, fontSize: 30, color: COLORS.iceDim }}>
          {p.callAttribution}
        </div>
        <div style={{ marginTop: 6, fontSize: 24, color: COLORS.slate }}>
          {p.callNote}
        </div>
      </div>
      <div
        style={{
          position: "absolute",
          left: 1010,
          right: 160,
          top: 760,
          fontFamily: DISPLAY_FONT,
          fontWeight: 700,
          fontSize: 110,
          color: COLORS.ice,
          opacity: reveal,
          transform: `translateY(${(1 - reveal) * 20}px)`,
          textShadow: `0 0 40px ${FULL_GREEN}33`,
        }}
      >
        {p.revealText}
      </div>
      <Heading kicker={p.kicker} title={p.title} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// South Col at night, top-down and schematic: tents, the Kangshung edge, a
// wandering path that ends in a huddle, the storm, then the sky clearing.
// ---------------------------------------------------------------------------

export const southColNightSchema = z.object({
  kicker: z.string(),
  title: z.string(),
  tentsLabel: z.string(),
  edgeLabel: z.string(),
  pathLabel: z.string(),
  // e.g. "11 people"
  countLabel: z.string(),
  countDetail: z.string(),
  huddleCount: z.number().int().min(1).max(20),
  stormFrom: z.number().min(0),
  clearAt: z.number().min(0),
  clearLabel: z.string(),
  schematicLabel: z.string(),
  sourceNote: z.string(),
  durationSeconds: z.number().min(6).max(30),
});

export type SouthColNightProps = z.infer<typeof southColNightSchema>;

// Wandering route of the lost group (schematic), ending near the edge.
const WANDER: [number, number][] = [
  [960, 330],
  [880, 430],
  [1010, 500],
  [840, 590],
  [930, 700],
  [1110, 760],
  [1190, 640],
  [1140, 560],
  [1270, 590],
  [1330, 650],
];
const EDGE_X = 1420;
const HUDDLE = { x: 1340, y: 660 };

export const SouthColNight: React.FC<SouthColNightProps> = (p) => (
  <CardShell snow={false}>
    <SouthColContent {...p} />
    <SourceLine text={p.sourceNote} />
  </CardShell>
);

const SouthColContent: React.FC<SouthColNightProps> = (p) => {
  const clean = useClean();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const mapIn = interpolate(frame, [0.2 * fps, 1.2 * fps], [0, 1], clamp);
  const storm =
    interpolate(
      frame,
      [p.stormFrom * fps, (p.stormFrom + 1.5) * fps],
      [0, 1],
      clamp,
    ) *
    interpolate(
      frame,
      [p.clearAt * fps, (p.clearAt + 1.6) * fps],
      [1, 0],
      clamp,
    );
  const cleared = interpolate(
    frame,
    [p.clearAt * fps, (p.clearAt + 1.6) * fps],
    [0, 1],
    { ...clamp, easing: easeOut },
  );
  const walkStart = p.stormFrom + 0.4;
  const walkEnd = walkStart + 4.5;
  const walk = interpolate(frame, [walkStart * fps, walkEnd * fps], [0, 1], {
    ...clamp,
    easing: easeInOut,
  });
  // Cumulative lengths so the dotted line and the walker move together.
  const seg = WANDER.slice(1).map((q, i) =>
    Math.hypot(q[0] - WANDER[i][0], q[1] - WANDER[i][1]),
  );
  const total = seg.reduce((a, b) => a + b, 0);
  let left = walk * total;
  let head = WANDER[0];
  for (let i = 1; i < WANDER.length; i++) {
    if (left <= seg[i - 1]) {
      const f = left / seg[i - 1];
      head = [
        WANDER[i - 1][0] + (WANDER[i][0] - WANDER[i - 1][0]) * f,
        WANDER[i - 1][1] + (WANDER[i][1] - WANDER[i - 1][1]) * f,
      ];
      break;
    }
    left -= seg[i - 1];
    head = WANDER[i];
  }
  const huddleAt = walkEnd;
  const countIn = interpolate(
    frame,
    [(huddleAt + 0.6) * fps, (huddleAt + 1.4) * fps],
    [0, 1],
    { ...clamp, easing: easeOut },
  );
  const tents = [
    [430, 560],
    [480, 600],
    [520, 545],
    [570, 590],
    [455, 650],
    [540, 645],
  ];
  return (
    <AbsoluteFill style={{ fontFamily: DATA_FONT }}>
      {/* Stars come out as the sky clears. */}
      <svg
        width={1920}
        height={1080}
        style={{ position: "absolute", left: 0, top: 0, opacity: cleared }}
      >
        {new Array(70).fill(0).map((_, i) => (
          <circle
            key={i}
            cx={random(`st-x-${i}`) * 1920}
            cy={random(`st-y-${i}`) * 1080}
            r={0.8 + random(`st-r-${i}`) * 1.6}
            fill={COLORS.ice}
            opacity={0.25 + 0.5 * random(`st-o-${i}`)}
          />
        ))}
      </svg>
      <svg
        width={1920}
        height={1080}
        style={{ position: "absolute", left: 0, top: 0, opacity: mapIn }}
      >
        <defs>
          <linearGradient id="dropGrad" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0" stopColor="#000000" stopOpacity={0.15} />
            <stop offset="1" stopColor="#000000" stopOpacity={0.75} />
          </linearGradient>
          <linearGradient id="dropFade" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#FFFFFF" stopOpacity={0} />
            <stop offset="0.25" stopColor="#FFFFFF" stopOpacity={1} />
            <stop offset="0.75" stopColor="#FFFFFF" stopOpacity={1} />
            <stop offset="1" stopColor="#FFFFFF" stopOpacity={0} />
          </linearGradient>
          <mask id="dropMask">
            <rect
              x={EDGE_X}
              y={260}
              width={1920 - EDGE_X}
              height={660}
              fill="url(#dropFade)"
            />
          </mask>
        </defs>
        {/* The Col: a broad saddle (stylised shape). */}
        <path
          d={`M 300 420 Q 520 300 900 310 Q 1200 300 ${EDGE_X} 360 L ${EDGE_X - 20} 470 L ${EDGE_X + 10} 560 L ${EDGE_X - 15} 660 L ${EDGE_X + 5} 740 L ${EDGE_X - 10} 820 Q 1000 860 600 830 Q 320 780 300 640 Z`}
          fill="#16233A"
          stroke={COLORS.slateDark}
          strokeWidth={3}
        />
        {/* Beyond the edge: the drop. */}
        <rect
          x={EDGE_X}
          y={260}
          width={1920 - EDGE_X}
          height={660}
          fill="url(#dropGrad)"
          mask="url(#dropMask)"
        />
        <path
          d={`M ${EDGE_X} 360 L ${EDGE_X - 20} 470 L ${EDGE_X + 10} 560 L ${EDGE_X - 15} 660 L ${EDGE_X + 5} 740 L ${EDGE_X - 10} 820`}
          fill="none"
          stroke={COLORS.red}
          strokeWidth={5}
        />
        {/* Hatching down the face. */}
        {new Array(12).fill(0).map((_, i) => {
          const y = 380 + i * 36;
          return (
            <line
              key={i}
              x1={EDGE_X + 14}
              y1={y}
              x2={EDGE_X + 48}
              y2={y + 22}
              stroke={COLORS.red}
              strokeWidth={3}
              opacity={0.55}
            />
          );
        })}
        {tents.map(([x, y], i) => (
          <path
            key={i}
            d={`M ${x - 22} ${y + 14} L ${x} ${y - 18} L ${x + 22} ${y + 14} Z`}
            fill={COLORS.amber}
            opacity={0.9}
          />
        ))}
        {/* The lost group's path, dotted, and the walker. */}
        <WanderDots walk={walk} />
        {walk > 0 && walk < 1 ? (
          <circle cx={head[0]} cy={head[1]} r={10} fill={COLORS.ice} />
        ) : null}
        <Huddle count={p.huddleCount} at={huddleAt} />
      </svg>
      {/* Storm: whiteout haze, wind and heavy snow. */}
      <AbsoluteFill
        style={{
          backgroundColor: COLORS.iceDim,
          opacity: 0.2 * storm,
          pointerEvents: "none",
        }}
      />
      <AbsoluteFill style={{ opacity: storm }}>
        <WindStreaks />
        <Spindrift count={170} wind={4} opacity={0.75} />
      </AbsoluteFill>
      {/* Labels sit above the storm so they stay legible. */}
      <MapLabel x={500} y={690} align="center" at={0.8} size={34}>
        {p.tentsLabel}
      </MapLabel>
      <MapLabel
        x={EDGE_X + 70}
        y={390}
        align="left"
        at={1.2}
        size={32}
        color={COLORS.red}
      >
        {p.edgeLabel}
      </MapLabel>
      <MapLabel
        x={1000}
        y={268}
        align="center"
        at={walkStart}
        size={30}
        color={COLORS.iceDim}
      >
        {p.pathLabel}
      </MapLabel>
      <div
        style={{
          position: "absolute",
          left: EDGE_X + 70,
          top: 600,
          width: 1920 - EDGE_X - 70 - 100,
          opacity: countIn,
          transform: `translateY(${(1 - countIn) * 16}px)`,
          textShadow: "0 2px 12px rgba(0,0,0,0.95)",
        }}
      >
        <div
          style={{
            fontSize: 64,
            fontWeight: 800,
            color: COLORS.amber,
            lineHeight: 1,
          }}
        >
          {p.countLabel}
        </div>
        <div style={{ marginTop: 10, fontSize: 30, color: COLORS.ice }}>
          {p.countDetail}
        </div>
      </div>
      <div
        style={{
          position: "absolute",
          left: 160,
          right: 160,
          top: 860,
          textAlign: "center",
          fontFamily: DISPLAY_FONT,
          fontSize: 42,
          color: COLORS.ice,
          opacity: interpolate(
            frame,
            [(p.clearAt + 0.8) * fps, (p.clearAt + 1.6) * fps],
            [0, 1],
            clamp,
          ),
          textShadow: "0 2px 12px rgba(0,0,0,0.95)",
        }}
      >
        {p.clearLabel}
      </div>
      <div
        style={{
          display: clean ? "none" : undefined,
          position: "absolute",
          right: 120,
          top: 110,
          padding: "12px 22px",
          border: `2px solid ${COLORS.amber}`,
          borderRadius: 8,
          backgroundColor: `${COLORS.night}CC`,
          fontSize: 30,
          fontWeight: 600,
          letterSpacing: 2,
          color: COLORS.amber,
          opacity: mapIn,
        }}
      >
        {p.schematicLabel}
      </div>
      <Heading kicker={p.kicker} title={p.title} />
    </AbsoluteFill>
  );
};

// Dotted trail: dots placed along the wander, shown up to the walker.
const WanderDots: React.FC<{ walk: number }> = ({ walk }) => {
  const seg = WANDER.slice(1).map((q, i) =>
    Math.hypot(q[0] - WANDER[i][0], q[1] - WANDER[i][1]),
  );
  const total = seg.reduce((a, b) => a + b, 0);
  const step = 22;
  const n = Math.floor(total / step);
  const dots: { x: number; y: number; u: number }[] = [];
  for (let k = 0; k <= n; k++) {
    let d = k * step;
    for (let i = 1; i < WANDER.length; i++) {
      if (d <= seg[i - 1] || i === WANDER.length - 1) {
        const f = Math.min(d / seg[i - 1], 1);
        dots.push({
          x: WANDER[i - 1][0] + (WANDER[i][0] - WANDER[i - 1][0]) * f,
          y: WANDER[i - 1][1] + (WANDER[i][1] - WANDER[i - 1][1]) * f,
          u: (k * step) / total,
        });
        break;
      }
      d -= seg[i - 1];
    }
  }
  return (
    <>
      {dots.map((q, i) =>
        q.u <= walk ? (
          <circle
            key={i}
            cx={q.x}
            cy={q.y}
            r={4}
            fill={COLORS.ice}
            opacity={0.85}
          />
        ) : null,
      )}
    </>
  );
};

const Huddle: React.FC<{ count: number; at: number }> = ({ count, at }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <>
      {new Array(count).fill(0).map((_, i) => {
        // Tight cluster: golden-angle spiral.
        const a = i * 2.39996;
        const r = 9 * Math.sqrt(i + 0.5);
        const s = spring({
          frame: frame - (at + i * 0.05) * fps,
          fps,
          config: { damping: 14, stiffness: 180 },
        });
        return (
          <circle
            key={i}
            cx={HUDDLE.x + Math.cos(a) * r * 1.6}
            cy={HUDDLE.y + Math.sin(a) * r * 1.6}
            r={9 * s}
            fill={COLORS.amber}
            stroke={COLORS.night}
            strokeWidth={2}
          />
        );
      })}
    </>
  );
};

const MapLabel: React.FC<{
  x: number;
  y: number;
  align: "left" | "center";
  at: number;
  size: number;
  color?: string;
  children: React.ReactNode;
}> = ({ x, y, align, at, size, color = COLORS.ice, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const o = interpolate(frame, [at * fps, (at + 0.7) * fps], [0, 1], clamp);
  return (
    <div
      style={{
        position: "absolute",
        left: align === "center" ? x - 400 : x,
        width: align === "center" ? 800 : 1920 - x - 100,
        top: y,
        textAlign: align,
        fontSize: size,
        fontWeight: 600,
        lineHeight: 1.2,
        color,
        opacity: o,
        textShadow: "0 2px 12px rgba(0,0,0,0.95)",
      }}
    >
      {children}
    </div>
  );
};
