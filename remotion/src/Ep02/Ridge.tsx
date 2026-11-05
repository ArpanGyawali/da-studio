import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { z } from "zod";
import { clamp, DATA_FONT, DISPLAY_FONT } from "../brand/theme";
import { Ep02Shell } from "./Shell";
import { E2, KICKER_STYLE, ramp, TEXT_SHADOW, TYPE } from "./style";

// Manaslu summit ridge, side view (a diagram, not a survey: the vertical gap is drawn
// larger than scale so 6-7 m can be seen; redrawn from 8000ers.com topography as
// reference only). One component, four uses:
//   gap      fore-summit vs true summit, dotted 6-7 m gap, hedge, "room for two"  (row 21)
//   ropes    two new parallel ropes draw up to the true summit: UP / DOWN       (row 54)
//   cursor   hold on the true summit, ring pulses, "But how?"                  (row 60)
//   twoWays  A: down the ropes, skis on lower down · B: ski from the top        (row 61)

export const ridgeSchema = z.object({
  mode: z.enum(["gap", "ropes", "cursor", "twoWays"]),
  kicker: z.string(),
  fore: z.string(),
  foreSub: z.string(),
  true: z.string(),
  gap: z.string(),
  hedge: z.string(),
  room: z.string(),
  up: z.string(),
  down: z.string(),
  card: z.string(),
  branchA: z.string(),
  branchASub: z.string(),
  branchB: z.string(),
  // Seconds from the start.
  at: z.object({
    ridge: z.number(),
    pins: z.number(),
    gap: z.number(),
    hedge: z.number(),
    room: z.number(),
    extra: z.number(),
    extra2: z.number(),
  }),
  durationSeconds: z.number().min(2).max(30),
});
export type RidgeProps = z.infer<typeof ridgeSchema>;

// Ridge geometry (screen px). F = fore-summit, T = true summit.
const F = { x: 720, y: 520 };
const T = { x: 1180, y: 392 };
const RIDGE =
  "M 60 980 L 260 860 L 430 742 L 560 640 L 650 566 L 720 520 L 790 534 L 880 548 L 980 520 L 1080 452 L 1180 392 L 1214 398 L 1262 430 L 1250 446 L 1300 470 L 1430 590 L 1600 730 L 1780 880 L 1900 980";
const RIDGE_FILL = `${RIDGE} L 1920 1080 L 0 1080 Z`;
// Rope path from low on the ridge up to the true summit.
const ROPE = "M 300 832 L 430 742 L 560 640 L 650 566 L 720 520 L 790 534 L 880 548 L 980 520 L 1080 452 L 1180 392";
const ROPE_LEN = 1260;

export const Ridge: React.FC<RidgeProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const r = (a: number, s = 0.8) => ramp(frame, fps, a, s);
  const ridge = r(p.at.ridge, 1.6);
  const pins = r(p.at.pins);
  const gap = p.mode === "gap" ? r(p.at.gap) : 1;
  const hedge = p.mode === "gap" ? r(p.at.hedge, 0.6) : 0;
  const room = p.mode === "gap" ? r(p.at.room, 0.6) : 0;
  const ropes = p.mode === "ropes" ? r(p.at.extra, 1.8) : 0;
  const ropes2 = p.mode === "ropes" ? r(p.at.extra2, 1.8) : 0;
  const a = p.mode === "twoWays" ? r(p.at.extra, 1.4) : 0;
  const b = p.mode === "twoWays" ? r(p.at.extra2, 1.0) : 0;
  const card = p.mode === "cursor" ? r(p.at.extra, 0.7) : 0;
  const pulse =
    p.mode === "cursor" || p.mode === "twoWays"
      ? 0.5 + 0.5 * Math.sin((frame / fps) * Math.PI * 0.9)
      : 0;
  const showGapMarks = p.mode === "gap";
  return (
    <Ep02Shell ground="ink" snow>
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <linearGradient id="snowFill" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#2A4560" stopOpacity={0.95} />
            <stop offset="1" stopColor={E2.ink} stopOpacity={1} />
          </linearGradient>
          <filter id="rGlow" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation="7" />
          </filter>
          <clipPath id="reveal">
            <rect x={0} y={0} width={1920 * ridge} height={1080} />
          </clipPath>
        </defs>
        <g clipPath="url(#reveal)">
          <path d={RIDGE_FILL} fill="url(#snowFill)" />
          <path d={RIDGE} fill="none" stroke={E2.white} strokeWidth={3} strokeLinejoin="round" opacity={0.9} />
          {/* Cornice lip shading */}
          <path d="M 1214 398 L 1262 430 L 1250 446 Z" fill={E2.white} opacity={0.25} />
        </g>

        {/* Gap: level lines and the bracket */}
        {showGapMarks ? (
          <g opacity={gap}>
            <line x1={F.x} y1={F.y} x2={1480} y2={F.y} stroke={E2.mist} strokeWidth={2.5} strokeDasharray="3 10" strokeLinecap="round" />
            <line x1={T.x} y1={T.y} x2={1480} y2={T.y} stroke={E2.orange} strokeWidth={2.5} strokeDasharray="3 10" strokeLinecap="round" />
            <line x1={1480} y1={F.y} x2={1480} y2={F.y - (F.y - T.y) * gap} stroke={E2.white} strokeWidth={3} />
            <line x1={1466} y1={F.y} x2={1494} y2={F.y} stroke={E2.white} strokeWidth={3} />
            <line x1={1466} y1={T.y} x2={1494} y2={T.y} stroke={E2.white} strokeWidth={3} opacity={gap > 0.98 ? 1 : 0} />
          </g>
        ) : null}

        {/* Ropes: two parallel new lines */}
        {p.mode === "ropes" ? (
          <g>
            <path d={ROPE} fill="none" stroke={E2.orange} strokeWidth={5} strokeDasharray={ROPE_LEN} strokeDashoffset={ROPE_LEN * (1 - ropes)} transform="translate(0,-14)" strokeLinejoin="round" />
            <path d={ROPE} fill="none" stroke={E2.ice} strokeWidth={5} strokeDasharray={ROPE_LEN} strokeDashoffset={ROPE_LEN * (1 - ropes2)} transform="translate(0,-30)" strokeLinejoin="round" />
          </g>
        ) : null}

        {/* Two ways down */}
        {p.mode === "twoWays" ? (
          <g>
            <path d="M 1180 392 L 1080 452 L 980 520 L 880 548 L 790 534 L 720 520 L 650 566 L 560 640" fill="none" stroke={E2.ice} strokeWidth={5} strokeDasharray="14 12" strokeDashoffset={0} opacity={a} transform="translate(0,-18)" />
            <circle cx={560} cy={622} r={10} fill={E2.ice} opacity={a} />
            <path d="M 1196 398 Q 1290 470 1350 600" fill="none" stroke={E2.orange} strokeWidth={5} strokeDasharray="14 12" opacity={b} />
            <polyline points="1334,584 1352,606 1366,578" fill="none" stroke={E2.orange} strokeWidth={4} opacity={b} />
          </g>
        ) : null}

        {/* Pins */}
        <g opacity={pins}>
          <circle cx={F.x} cy={F.y} r={11} fill={E2.mist} />
          {(p.mode === "cursor" || p.mode === "twoWays") ? (
            <circle cx={T.x} cy={T.y} r={26 + 14 * pulse} fill="none" stroke={E2.orange} strokeWidth={3} opacity={0.6 * (1 - pulse) + 0.2} />
          ) : null}
          <circle cx={T.x} cy={T.y} r={22} fill={E2.orange} opacity={0.4} filter="url(#rGlow)" />
          <circle cx={T.x} cy={T.y} r={12} fill={E2.orange} />
        </g>
      </svg>

      {/* Labels */}
      <Label x={F.x - 30} y={F.y - 150} o={pins} title={p.fore} sub={p.foreSub} color={E2.mist} align="right" />
      <Label x={T.x - 40} y={T.y - 170} o={pins} title={p.true} sub={room > 0 ? p.room : ""} subO={room} color={E2.orange} align="right" />
      {showGapMarks ? (
        <div style={{ position: "absolute", left: 1520, top: (F.y + T.y) / 2 - 62, opacity: gap, textShadow: TEXT_SHADOW }}>
          <div style={{ fontFamily: DISPLAY_FONT, fontVariantNumeric: "lining-nums", fontWeight: 700, fontSize: TYPE.title, color: E2.white, lineHeight: 1 }}>
            {p.gap}
          </div>
          <div style={{ marginTop: 10, fontFamily: DATA_FONT, fontSize: TYPE.small, color: E2.mist, opacity: hedge }}>{p.hedge}</div>
        </div>
      ) : null}
      {p.mode === "ropes" ? (
        <>
          <Tag x={430} y={650} text={p.up} color={E2.orange} o={ropes} />
          <Tag x={430} y={590} text={p.down} color={E2.ice} o={ropes2} />
        </>
      ) : null}
      {p.mode === "twoWays" ? (
        <>
          <div style={{ position: "absolute", left: 330, top: 780, width: 600, opacity: a, textShadow: TEXT_SHADOW }}>
            <div style={{ fontFamily: DATA_FONT, fontWeight: 800, fontSize: TYPE.kicker, letterSpacing: 6, color: E2.ice }}>A</div>
            <div style={{ fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: TYPE.label, color: E2.white, lineHeight: 1.1 }}>{p.branchA}</div>
            <div style={{ marginTop: 8, fontFamily: DATA_FONT, fontSize: TYPE.small, color: E2.ice }}>{p.branchASub}</div>
          </div>
          <div style={{ position: "absolute", left: 1180, top: 700, width: 440, opacity: b, textShadow: TEXT_SHADOW }}>
            <div style={{ fontFamily: DATA_FONT, fontWeight: 800, fontSize: TYPE.kicker, letterSpacing: 6, color: E2.orange }}>B</div>
            <div style={{ fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: TYPE.label, color: E2.white, lineHeight: 1.1 }}>{p.branchB}</div>
          </div>
        </>
      ) : null}
      {p.mode === "cursor" ? (
        <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 150 }}>
          <div style={{ fontFamily: DISPLAY_FONT, fontStyle: "italic", fontSize: TYPE.title, color: E2.white, opacity: card, textShadow: TEXT_SHADOW }}>
            {p.card}
          </div>
        </AbsoluteFill>
      ) : null}
      <div style={{ position: "absolute", right: 160, bottom: 110, fontFamily: DATA_FONT, fontSize: TYPE.small, color: E2.mist, opacity: ridge }}>not to scale</div>
      <div style={{ position: "absolute", left: 160, top: 110, fontFamily: DATA_FONT, ...KICKER_STYLE, color: E2.mist, opacity: ridge }}>
        {p.kicker}
      </div>
    </Ep02Shell>
  );
};

const Label: React.FC<{
  x: number;
  y: number;
  o: number;
  title: string;
  sub: string;
  subO?: number;
  color: string;
  align: "left" | "right";
}> = ({ x, y, o, title, sub, subO = 1, color }) => (
  <div
    style={{
      position: "absolute",
      left: x,
      top: y,
      transform: "translateX(-50%)",
      textAlign: "center",
      opacity: o,
      textShadow: TEXT_SHADOW,
      whiteSpace: "nowrap",
    }}
  >
    <div style={{ fontFamily: DATA_FONT, ...KICKER_STYLE, fontSize: TYPE.kicker + 4, color }}>{title}</div>
    <div
      style={{
        marginTop: 8,
        fontFamily: DISPLAY_FONT,
        fontStyle: "italic",
        fontSize: TYPE.label,
        color: E2.white,
        opacity: subO,
        minHeight: 50,
      }}
    >
      {sub}
    </div>
  </div>
);

const Tag: React.FC<{ x: number; y: number; text: string; color: string; o: number }> = ({ x, y, text, color, o }) => (
  <div
    style={{
      position: "absolute",
      left: x,
      top: y,
      transform: "translate(-110%, -50%)",
      fontFamily: DATA_FONT,
      fontWeight: 800,
      fontSize: TYPE.label,
      letterSpacing: 6,
      color,
      opacity: interpolate(o, [0, 0.3, 1], [0, 1, 1], clamp),
      textShadow: TEXT_SHADOW,
    }}
  >
    {text}
  </div>
);
