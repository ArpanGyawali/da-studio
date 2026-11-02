import React from "react";
import {
  AbsoluteFill,
  interpolate,
  random,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { clamp, COLORS, DATA_FONT, easeInOut, easeOut } from "../brand/theme";
import { HOOK_W, LOWER_W, TOP_W, TYPE, V, WIDE_W, ZONES } from "./layout";
import type { Card } from "./types";

// Vertical cards for the Shorts, visual system v4: one family (Inter), heavy weights, no
// italic serif; every small text sits on a solid dark chip; nothing below 34 px.
// Every card runs inside its own <Sequence>, so frame 0 is the card's start; extra times
// (flipAt, aAt, bAt) arrive in seconds from that start.

const COL: Record<string, string> = {
  ice: "#FFFFFF",
  amber: COLORS.amber,
  red: "#FF4A3D",
  cold: COLORS.cold,
};

const WHITE = "#FFFFFF";
const SOFT = "0 4px 18px rgba(0,0,0,0.55), 0 2px 4px rgba(0,0,0,0.6)";
export const CHIP_BG = "rgba(6,10,18,0.94)";

// Coloured text (amber / red / ice-blue titles, punch numbers, HUD and split words, the clock,
// radio labels) never sits on a plate or box (creator, 3 Nov): a heavy dark stroke drawn under
// the fill plus a soft shadow carries the contrast instead. Small white text keeps its chip.
const HARD_SHADOW =
  "0 6px 24px rgba(0,0,0,0.8), 0 2px 6px rgba(0,0,0,0.9), 0 0 2px rgba(0,0,0,0.9)";
export const outlined = (size: number): React.CSSProperties => ({
  WebkitTextStroke: `${Math.max(6, Math.round(size * 0.1))}px rgba(4,6,10,0.96)`,
  paintOrder: "stroke fill",
  textShadow: HARD_SHADOW,
});

// Kinds that take the screen: captions hide while one of these is up.
export const CAPTION_HIDING = new Set(["punch", "question", "memorial"]);

const useInOut = (inS = 0.3, outS = 0.3, instant = false) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const i = instant
    ? 1
    : interpolate(frame, [0, inS * fps], [0, 1], { ...clamp, easing: easeOut });
  const o = interpolate(
    frame,
    [durationInFrames - outS * fps, durationInFrames],
    [1, 0],
    clamp,
  );
  return i * o;
};

// Largest font size (<= max) at which every line fits `width`, measured with the real font.
let ctx: CanvasRenderingContext2D | null = null;
const fitSize = (
  lines: string[],
  weight: number,
  width: number,
  max: number,
  spacing = 0,
) => {
  if (typeof document === "undefined") return max;
  ctx = ctx ?? document.createElement("canvas").getContext("2d");
  if (!ctx) return max;
  let best = max;
  for (const l of lines) {
    ctx.font = `${weight} 100px ${DATA_FONT}`;
    const w100 = ctx.measureText(l).width + spacing * l.length;
    best = Math.min(best, Math.floor((width / w100) * 100));
  }
  return best;
};

// A solid dark chip for small text (tags, attributions, sub-lines).
export const Chip: React.FC<{
  children: React.ReactNode;
  style?: React.CSSProperties;
  accent?: string;
}> = ({ children, style, accent = COLORS.amber }) => (
  <div
    style={{
      display: "inline-flex",
      alignItems: "center",
      gap: 14,
      padding: "8px 20px 10px 16px",
      borderRadius: 12,
      background: CHIP_BG,
      fontFamily: DATA_FONT,
      fontWeight: 700,
      fontSize: TYPE.tag,
      lineHeight: 1.2,
      color: "rgba(255,255,255,0.96)",
      ...style,
    }}
  >
    <div
      style={{
        width: 6,
        alignSelf: "stretch",
        borderRadius: 3,
        background: accent,
        flexShrink: 0,
      }}
    />
    <div>{children}</div>
  </div>
);

// ---------------------------------------------------------------------------
// Hook title at 0:00 (top band): heavy sans, white, as large as fits (104-140 px), with
// its sub-line in bold white on a dark chip.
// ---------------------------------------------------------------------------
const Hook: React.FC<{ c: Card }> = ({ c }) => {
  const frame = useCurrentFrame();
  const o = useInOut(0, 0.3, true);
  const settle = interpolate(frame, [0, 6], [1.06, 1], {
    ...clamp,
    easing: easeOut,
  });
  const lines: string[] = String(c.text).split("\n");
  // as large as fits the band (cap 140 px); long hooks come out smaller rather than clipped.
  // `lockTo` (another hook's text) caps the size at that hook's fit, so all four hooks share
  // ①'s size; the hook may use HOOK_W (wider than the band) to reach it (creator, 3 Nov).
  const own = fitSize(lines, 900, HOOK_W - 8, TYPE.hookMax, -3);
  const size0 = c.lockTo
    ? Math.min(
        own,
        fitSize(String(c.lockTo).split("\n"), 900, WIDE_W - 52, TYPE.hookMax, -3),
      )
    : Math.min(own, fitSize(lines, 900, WIDE_W - 52, TYPE.hookMax, -3));
  // three-line hooks come down a little (maxSize) so the block stays in the top band
  const size = Math.min(size0, c.maxSize ?? TYPE.hookMax);
  const accents: string[] = (
    Array.isArray(c.accent) ? c.accent : c.accent ? [c.accent] : []
  ).filter(Boolean);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          left: (V.W - HOOK_W) / 2,
          width: HOOK_W,
          top: ZONES.hookTop,
          textAlign: "center",
          opacity: o,
          scale: String(settle),
          transformOrigin: "50% 0%",
        }}
      >
        {/* coloured headlines: no plate, a heavy dark stroke + soft shadow carries the contrast */}
        <div style={{ display: "inline-block" }}>
          {lines.map((l, i) => {
            // split the line around every accent phrase it contains (an accent may span lines:
            // pass one entry per line, e.g. ["WOULDN'T", "LEAVE"])
            const hit = accents.filter((x) => l.includes(x));
            const parts: { t: string; acc: boolean }[] = [];
            let rest = l;
            while (rest) {
              const at = hit
                .map((x) => ({ x, k: rest.indexOf(x) }))
                .filter((h) => h.k >= 0)
                .sort((p, q) => p.k - q.k)[0];
              if (!at) {
                parts.push({ t: rest, acc: false });
                break;
              }
              if (at.k > 0) parts.push({ t: rest.slice(0, at.k), acc: false });
              parts.push({ t: at.x, acc: true });
              rest = rest.slice(at.k + at.x.length);
            }
            return (
              <div
                key={i}
                style={{
                  fontFamily: DATA_FONT,
                  fontWeight: 900,
                  fontSize: size,
                  lineHeight: 0.98,
                  letterSpacing: -3,
                  color: COL[c.color ?? "ice"],
                  whiteSpace: "nowrap",
                  ...(c.color && c.color !== "ice"
                    ? outlined(size)
                    : { textShadow: SOFT }),
                }}
              >
                {parts.map((p, j) =>
                  p.acc ? (
                    <span key={j} style={{ color: COL[c.accentColor ?? "red"] }}>
                      {p.t}
                    </span>
                  ) : (
                    <React.Fragment key={j}>{p.t}</React.Fragment>
                  ),
                )}
              </div>
            );
          })}
        </div>
        {c.sub ? (
          <div
            style={{ marginTop: 22, display: "flex", justifyContent: "center" }}
          >
            <div
              style={{
                padding: "8px 26px 12px 26px",
                borderRadius: 14,
                background: c.subAmber ? COLORS.amber : "rgba(0,0,0,0.78)",
                fontFamily: DATA_FONT,
                fontWeight: 800,
                fontSize: TYPE.hookSub,
                lineHeight: 1.15,
                textWrap: "balance",
                color: c.subAmber ? COLORS.night : WHITE,
              }}
            >
              {c.sub}
            </div>
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Punch text: the hard beats. "upper" sits in the top band; "center" is a full card on a
// dark field (captions hide under it). `slam` lands it with a short settle and shake.
// ---------------------------------------------------------------------------
const Punch: React.FC<{ c: Card }> = ({ c }) => {
  const frame = useCurrentFrame();
  const o = useInOut(0.2, 0.3, Boolean(c.slam));
  const settle = c.slam
    ? interpolate(frame, [0, 6], [1.14, 1], { ...clamp, easing: easeOut })
    : 1;
  const shake =
    c.slam && frame < 8
      ? (random(`sh-${frame}`) - 0.5) * 14 * (1 - frame / 8)
      : 0;
  const upper = c.pos !== "center";
  const width = upper ? TOP_W : LOWER_W;
  const lines: string[] = String(c.text).split("\n");
  const plate = Boolean(c.color && c.color !== "ice");
  const size = fitSize(
    lines,
    900,
    width - 16 - (plate ? 56 : 0),
    c.size ?? 140,
    -2,
  );
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {upper ? null : (
        <AbsoluteFill style={{ background: "rgba(4,7,12,0.55)", opacity: o }} />
      )}
      <div
        style={{
          position: "absolute",
          left: ZONES.left,
          width,
          top: c.y ?? (upper ? ZONES.titleTop : 860),
          translate: `${shake}px ${upper ? "0" : "-50%"}`,
          textAlign: "center",
          opacity: o,
          scale: String(settle),
          transformOrigin: upper ? "50% 0%" : "50% 50%",
        }}
      >
        {/* coloured titles (red / amber): no plate, heavy dark stroke + soft shadow */}
        <div style={{ display: "inline-block" }}>
          {lines.map((l, i) => (
            <div
              key={i}
              style={{
                fontFamily: DATA_FONT,
                fontWeight: 900,
                fontVariantNumeric: "lining-nums tabular-nums",
                fontSize: size,
                lineHeight: 1.0,
                letterSpacing: -2,
                color: COL[c.color ?? "ice"],
                whiteSpace: "nowrap",
                ...(plate ? outlined(size) : { textShadow: SOFT }),
              }}
            >
              {l}
            </div>
          ))}
        </div>
        {c.sub ? (
          <div
            style={{ marginTop: 16, display: "flex", justifyContent: "center" }}
          >
            <Chip
              style={{
                fontSize: 40,
                fontWeight: 800,
                letterSpacing: 2,
                textTransform: "uppercase",
              }}
            >
              {c.sub}
            </Chip>
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

// Hedge / source / footnote tag on a solid chip, on the lower line above the captions.
const Tag: React.FC<{ c: Card }> = ({ c }) => {
  const o = useInOut(0.3, 0.3);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          left: ZONES.left,
          maxWidth: LOWER_W,
          bottom: V.H - ZONES.lowerBottom,
          opacity: o,
        }}
      >
        <Chip>{c.text}</Chip>
      </div>
    </AbsoluteFill>
  );
};

// Name card: solid dark card, name 54 px bold, role 36 px (<= 5 words).
const Name: React.FC<{ c: Card }> = ({ c }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const o = useInOut(0.25, 0.3);
  const rule = interpolate(frame, [0, 0.35 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          left: ZONES.left,
          maxWidth: LOWER_W,
          bottom: V.H - ZONES.lowerBottom,
          padding: "12px 26px 16px 24px",
          borderLeft: `8px solid ${COLORS.amber}`,
          borderRadius: "4px 14px 14px 4px",
          background: CHIP_BG,
          opacity: o,
          translate: `${interpolate(rule, [0, 1], [-16, 0])}px 0`,
        }}
      >
        <div
          style={{
            fontFamily: DATA_FONT,
            fontWeight: 800,
            fontSize: TYPE.name,
            lineHeight: 1.08,
            color: WHITE,
          }}
        >
          {c.name}
        </div>
        {c.role ? (
          <div
            style={{
              marginTop: 4,
              fontFamily: DATA_FONT,
              fontWeight: 600,
              fontSize: TYPE.role,
              lineHeight: 1.2,
              color: "rgba(255,255,255,0.9)",
            }}
          >
            {c.role}
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

// Top-band panel shell for the data cards (map, HUD, radio, split).
const Panel: React.FC<{
  top?: number;
  height: number;
  o: number;
  bare?: boolean;
  children: React.ReactNode;
}> = ({ top = ZONES.titleTop, height, o, bare = false, children }) => (
  <div
    style={{
      position: "absolute",
      left: ZONES.left,
      width: TOP_W,
      top,
      height,
      borderRadius: 16,
      // bare: coloured text inside carries its own stroke, small white text its own chip
      background: bare ? "transparent" : "rgba(6,10,18,0.88)",
      border: bare ? "none" : "1px solid rgba(138,152,170,0.3)",
      opacity: o,
      overflow: bare ? "visible" : "hidden",
    }}
  >
    {children}
  </div>
);

const PanelHead: React.FC<{ children: React.ReactNode; color?: string }> = ({
  children,
  color = COLORS.amber,
}) => (
  <div
    style={{
      fontFamily: DATA_FONT,
      fontWeight: 800,
      fontSize: 36,
      letterSpacing: 3,
      color,
    }}
  >
    {children}
  </div>
);

// Hansen, 1995: a simplified summit ridge, the summit, and the point 330 ft below it.
const Map1995: React.FC<{ c: Card }> = ({ c }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const o = useInOut(0.3, 0.3);
  const draw = interpolate(frame, [0, 0.9 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const drop = interpolate(frame, [0.6 * fps, 1.1 * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  const W = TOP_W;
  const H = 400;
  const pts: [number, number][] = [
    [0, 380],
    [140, 340],
    [260, 300],
    [380, 240],
    [470, 200],
    [560, 150],
    [640, 110],
    [700, 80],
    [760, 110],
    [W, 250],
  ];
  const d = pts.map((p, i) => `${i ? "L" : "M"}${p[0]},${p[1]}`).join(" ");
  const summit = { x: 700, y: 80 };
  const turn = { x: 470, y: 200 };
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <Panel height={H} o={o}>
        <svg
          width={W}
          height={H}
          style={{ position: "absolute", left: 0, top: 0 }}
        >
          <path d={`${d} L${W},${H} L0,${H} Z`} fill="rgba(127,183,230,0.1)" />
          <path
            d={d}
            fill="none"
            stroke={COLORS.iceDim}
            strokeWidth={5}
            pathLength={1}
            strokeDasharray="1"
            strokeDashoffset={1 - draw}
          />
          <line
            x1={turn.x}
            y1={turn.y}
            x2={summit.x}
            y2={turn.y}
            stroke={COLORS.amber}
            strokeWidth={4}
            strokeDasharray="12 10"
            opacity={drop}
          />
          <line
            x1={summit.x}
            y1={summit.y}
            x2={summit.x}
            y2={turn.y}
            stroke={COLORS.amber}
            strokeWidth={4}
            opacity={drop}
          />
          <circle
            cx={summit.x}
            cy={summit.y}
            r={12}
            fill={WHITE}
            opacity={draw}
          />
          <circle
            cx={turn.x}
            cy={turn.y}
            r={15}
            fill={COLORS.amber}
            opacity={drop}
          />
        </svg>
        <div
          style={{
            position: "absolute",
            left: summit.x - 90,
            top: 18,
            width: 180,
            textAlign: "center",
            fontFamily: DATA_FONT,
            fontWeight: 800,
            fontSize: 34,
            letterSpacing: 3,
            color: WHITE,
            opacity: draw,
          }}
        >
          SUMMIT
        </div>
        <div
          style={{
            position: "absolute",
            left: summit.x + 20,
            top: 106,
            fontFamily: DATA_FONT,
            fontWeight: 900,
            fontSize: 64,
            color: COLORS.amber,
            opacity: drop,
          }}
        >
          {c.value}
        </div>
        <div
          style={{ position: "absolute", left: 36, top: 236, opacity: drop }}
        >
          <PanelHead>{String(c.label).toUpperCase()}</PanelHead>
          <div
            style={{
              marginTop: 6,
              fontFamily: DATA_FONT,
              fontWeight: 900,
              fontSize: 58,
              color: WHITE,
            }}
          >
            {c.value} {c.sub}
          </div>
        </div>
      </Panel>
    </AbsoluteFill>
  );
};

// The choice, side by side in the top band: TURN BACK | WAIT, each on its word.
const Split: React.FC<{ c: Card }> = ({ c }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const o = useInOut(0.2, 0.3);
  const a = interpolate(
    frame,
    [(c.aAt ?? 0) * fps - 2, (c.aAt ?? 0) * fps + 6],
    [0, 1],
    { ...clamp, easing: easeOut },
  );
  const b = interpolate(
    frame,
    [(c.bAt ?? 0.6) * fps - 2, (c.bAt ?? 0.6) * fps + 6],
    [0, 1],
    { ...clamp, easing: easeOut },
  );
  const W = TOP_W;
  const box = (text: string, color: string, v: number, left: number) => (
    <div
      style={{
        position: "absolute",
        left,
        top: 0,
        width: W / 2 - 14,
        height: 300,
        borderRadius: 16,
        border: `5px solid ${color}`,
        // no fill behind the coloured word (creator, 3 Nov): stroke + shadow carry it
        boxShadow: "0 0 0 2px rgba(4,6,10,0.7), inset 0 0 0 2px rgba(4,6,10,0.7)",
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        textAlign: "center",
        opacity: v,
        scale: String(interpolate(v, [0, 1], [0.9, 1])),
      }}
    >
      <div
        style={{
          fontFamily: DATA_FONT,
          fontWeight: 900,
          fontSize: 104,
          lineHeight: 0.98,
          letterSpacing: -2,
          color,
          ...outlined(104),
        }}
      >
        {text}
      </div>
    </div>
  );
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: o }}>
      <div
        style={{
          position: "absolute",
          left: ZONES.left,
          top: ZONES.titleTop,
          width: W,
          height: 300,
        }}
      >
        {box(c.a, COLORS.cold, a, 0)}
        {box(c.b, COLORS.red, b, W / 2 + 14)}
      </div>
    </AbsoluteFill>
  );
};

// Oxygen-cache HUD. With `b`, flips (with a short glitch) on flipAt to the red report;
// the two bottles stay drawn full, because they were.
const Hud: React.FC<{ c: Card }> = ({ c }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const o = useInOut(0.2, 0.25);
  const flipF = c.b && c.flipAt !== undefined ? c.flipAt * fps : Infinity;
  const flipped = frame >= flipF;
  const glitch = frame >= flipF - 3 && frame < flipF + 6;
  const jx = glitch ? (random(`hx-${frame}`) - 0.5) * 30 : 0;
  const color = flipped ? "#FF6B63" : "#9CCBF0";
  const bottle = (x: number) => (
    <div
      key={x}
      style={{ position: "absolute", left: x, top: 96, width: 70, height: 170 }}
    >
      <div
        style={{
          position: "absolute",
          left: 22,
          top: 0,
          width: 26,
          height: 22,
          borderRadius: 4,
          background: COLORS.slate,
        }}
      />
      <div
        style={{
          position: "absolute",
          left: 0,
          top: 18,
          width: 70,
          height: 152,
          borderRadius: 18,
          border: `3px solid ${COLORS.amber}`,
          background: "rgba(242,163,58,0.8)",
          boxShadow: "0 0 0 3px rgba(4,6,10,0.85), 0 6px 18px rgba(0,0,0,0.6)",
        }}
      />
    </div>
  );
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          translate: `${jx}px 0`,
          filter: glitch
            ? "drop-shadow(6px 0 0 rgba(229,83,75,0.7)) drop-shadow(-6px 0 0 rgba(127,183,230,0.7))"
            : undefined,
        }}
      >
        <Panel height={310} o={o} bare>
          <div style={{ position: "absolute", left: 0, top: 0 }}>
            <Chip style={{ fontWeight: 800, letterSpacing: 3 }}>{c.head}</Chip>
          </div>
          {bottle(36)}
          {bottle(126)}
          <div
            style={{
              position: "absolute",
              left: 236,
              top: 92,
              width: TOP_W - 270,
            }}
          >
            <div
              style={{
                fontFamily: DATA_FONT,
                fontWeight: 900,
                fontSize: flipped ? 72 : 64,
                lineHeight: 1.04,
                color,
                ...outlined(flipped ? 72 : 64),
              }}
            >
              {flipped ? c.b : c.a}
            </div>
            {flipped && c.note ? (
              <div style={{ marginTop: 14 }}>
                <Chip style={{ fontSize: 38 }}>{c.note}</Chip>
              </div>
            ) : null}
          </div>
        </Panel>
      </div>
    </AbsoluteFill>
  );
};

// Radio call: label, a live waveform, a sub line.
const Radio: React.FC<{ c: Card }> = ({ c }) => {
  const frame = useCurrentFrame();
  const o = useInOut(0.25, 0.3);
  const bars = 40;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <Panel height={310} o={o} bare>
        <div
          style={{
            position: "absolute",
            left: 4,
            top: 10,
            display: "flex",
            alignItems: "center",
            gap: 14,
          }}
        >
          <div
            style={{
              width: 20,
              height: 20,
              borderRadius: 10,
              background: COLORS.red,
              opacity: Math.floor(frame / 12) % 2 ? 0.35 : 1,
            }}
          />
          <div
            style={{
              fontFamily: DATA_FONT,
              fontWeight: 900,
              fontSize: 44,
              letterSpacing: 2,
              color: COLORS.amber,
              ...outlined(44),
            }}
          >
            {c.label}
          </div>
        </div>
        <div
          style={{
            position: "absolute",
            left: 4,
            right: 4,
            top: 86,
            height: 130,
            display: "flex",
            alignItems: "center",
            gap: 7,
          }}
        >
          {new Array(bars).fill(0).map((_, i) => {
            const n = random(`rb-${i}-${Math.floor(frame / 2)}`);
            const env = 0.35 + 0.65 * Math.abs(Math.sin(frame / 7 + i / 3.2));
            return (
              <div
                key={i}
                style={{
                  flex: 1,
                  height: 10 + n * 110 * env,
                  borderRadius: 3,
                  background: "#9CCBF0",
                  boxShadow: "0 0 0 2px rgba(4,6,10,0.8)",
                }}
              />
            );
          })}
        </div>
        <div style={{ position: "absolute", left: 0, top: 232 }}>
          <Chip style={{ fontSize: 38 }}>{c.sub}</Chip>
        </div>
      </Panel>
    </AbsoluteFill>
  );
};

// End card: fully visible >= 2.8 s. Question ~90 px, binary prompt ~56 px amber, and a
// "full documentary below" pill just above the bottom safe line. Fades out at the end so
// the loop dissolve into frame 1 reads.
const Question: React.FC<{ c: Card }> = ({ c }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const o = useInOut(0.2, 0.35);
  const sub = interpolate(frame, [0.15 * fps, 0.4 * fps], [0, 1], clamp);
  const bob = Math.sin((frame / fps) * Math.PI * 1.6) * 5;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill
        style={{ backgroundColor: "rgba(4,7,12,0.72)", opacity: o }}
      />
      <div
        style={{
          position: "absolute",
          left: ZONES.left,
          width: LOWER_W,
          top: 820,
          translate: "0 -50%",
          textAlign: "center",
          opacity: o,
        }}
      >
        <div
          style={{
            fontFamily: DATA_FONT,
            fontWeight: 900,
            fontSize: c.size ?? TYPE.question,
            lineHeight: 1.06,
            letterSpacing: -1.5,
            textWrap: "balance",
            color: WHITE,
            textShadow: SOFT,
          }}
        >
          {c.text}
        </div>
        {c.line2 ? (
          <div
            style={{
              marginTop: 16,
              fontFamily: DATA_FONT,
              fontWeight: 700,
              fontSize: 44,
              color: "rgba(255,255,255,0.92)",
            }}
          >
            {c.line2}
          </div>
        ) : null}
        {c.sub ? (
          <div
            style={{
              marginTop: 40,
              fontFamily: DATA_FONT,
              fontWeight: 800,
              fontSize: TYPE.questionSub,
              lineHeight: 1.15,
              textWrap: "balance",
              color: COLORS.amber,
              opacity: sub,
            }}
          >
            {c.sub}
          </div>
        ) : null}
      </div>
      {c.pointer ? (
        <div
          style={{
            position: "absolute",
            left: ZONES.left,
            width: LOWER_W,
            bottom: V.H - ZONES.endPointerBottom,
            display: "flex",
            justifyContent: "center",
            opacity: o * sub,
            translate: `0 ${bob}px`,
          }}
        >
          <div
            style={{
              padding: "12px 30px 14px 30px",
              borderRadius: 40,
              background: "rgba(0,0,0,0.85)",
              border: "2px solid rgba(255,255,255,0.85)",
              fontFamily: DATA_FONT,
              fontWeight: 800,
              fontSize: TYPE.pointer,
              letterSpacing: 1,
              color: WHITE,
            }}
          >
            {c.pointer}
          </div>
        </div>
      ) : null}
    </AbsoluteFill>
  );
};

// A quiet name card for the dead: white name, light-grey line, no colour accent.
const Memorial: React.FC<{ c: Card }> = ({ c }) => {
  const o = useInOut(0.3, 0.3);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill style={{ background: "rgba(4,7,12,0.6)", opacity: o }} />
      <div
        style={{
          position: "absolute",
          left: ZONES.left,
          width: LOWER_W,
          top: 820,
          translate: "0 -50%",
          textAlign: "center",
          opacity: o,
        }}
      >
        <div
          style={{
            width: 90,
            height: 4,
            background: WHITE,
            margin: "0 auto 34px auto",
            opacity: 0.85,
          }}
        />
        <div
          style={{
            fontFamily: DATA_FONT,
            fontWeight: 800,
            fontSize: 96,
            lineHeight: 1.06,
            letterSpacing: -1,
            textWrap: "balance",
            color: WHITE,
            textShadow: SOFT,
          }}
        >
          {c.name}
        </div>
        {c.role ? (
          <div
            style={{
              marginTop: 24,
              fontFamily: DATA_FONT,
              fontWeight: 600,
              fontSize: 44,
              lineHeight: 1.25,
              color: "#E3E9F0",
            }}
          >
            {c.role}
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

// A first-person account: kicker in the top band, attribution chip on the lower line.
const Quote: React.FC<{ c: Card }> = ({ c }) => {
  const o = useInOut(0.4, 0.3);
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: o }}>
      <div
        style={{ position: "absolute", left: ZONES.left, top: ZONES.titleTop }}
      >
        <Chip style={{ fontSize: 38, fontWeight: 800, letterSpacing: 4 }}>
          “ {c.kicker}
        </Chip>
      </div>
      <div
        style={{
          position: "absolute",
          left: ZONES.left,
          maxWidth: LOWER_W,
          bottom: V.H - ZONES.lowerBottom,
        }}
      >
        <Chip>{c.attr}</Chip>
      </div>
    </AbsoluteFill>
  );
};

const DateCard: React.FC<{ c: Card }> = ({ c }) => {
  const o = useInOut(0.35, 0.3);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          left: ZONES.left,
          width: TOP_W,
          top: ZONES.titleTop,
          textAlign: "center",
          opacity: o,
        }}
      >
        <div
          style={{
            fontFamily: DATA_FONT,
            fontWeight: 900,
            fontSize: c.size ?? 110,
            lineHeight: 1.0,
            letterSpacing: -2,
            fontVariantNumeric: "lining-nums",
            color: WHITE,
            textShadow: SOFT,
          }}
        >
          {c.text}
        </div>
        {c.sub ? (
          <div
            style={{ marginTop: 16, display: "flex", justifyContent: "center" }}
          >
            <Chip
              style={{
                fontSize: 40,
                fontWeight: 800,
                letterSpacing: 2,
                textTransform: "uppercase",
              }}
            >
              {c.sub}
            </Chip>
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

// Story clock (top-right, on the row under the context pill, opposite "Reconstruction"): only times the narration
// states. The colon blinks; the time itself never advances on its own.
const Clock: React.FC<{ c: Card }> = ({ c }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const o = useInOut(0.3, 0.3);
  const [h, m] = String(c.text).split(":");
  const blink = Math.floor(frame / (fps / 2)) % 2 ? 0.35 : 1;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          right: V.W - ZONES.right,
          top: ZONES.reconY,
          height: 62,
          padding: "0 20px",
          display: "flex",
          alignItems: "center",
          gap: 10,
          borderRadius: 31,
          border: `3px solid ${COLORS.amber}`,
          boxShadow: "0 0 0 2px rgba(4,6,10,0.75), inset 0 0 0 2px rgba(4,6,10,0.75)",
          opacity: o,
          fontFamily: DATA_FONT,
          fontWeight: 900,
          fontSize: 40,
          fontVariantNumeric: "tabular-nums",
          color: COLORS.amber,
          ...outlined(40),
        }}
      >
        <span>
          {h}
          <span style={{ opacity: blink }}>:</span>
          {m}
        </span>
      </div>
    </AbsoluteFill>
  );
};

// Context pill for cold viewers: snaps in at `inAt` (scale 1.15 -> 1 + fade, 8 frames, on the
// sub-bass hit), large and dark-on-white for the first ~3 s, then a small (>= 36 px bold)
// persistent tag in the same top-left spot.
export const ContextPill: React.FC<{
  text: string;
  inAt?: number;
  bigUntil?: number;
}> = ({ text, inAt = 0, bigUntil = 2.8 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const f0 = Math.round(inAt * fps);
  const snap = interpolate(frame, [f0, f0 + 8], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
  if (frame < f0) return null;
  const k = interpolate(
    frame,
    [bigUntil * fps, (bigUntil + 0.45) * fps],
    [0, 1],
    { ...clamp, easing: easeInOut },
  );
  const big = Math.min(
    TYPE.pillBig,
    fitSize([text], 800, WIDE_W - 150, TYPE.pillBig, 2),
  );
  const size = interpolate(k, [0, 1], [big, TYPE.pillSmall]);
  const h = interpolate(k, [0, 1], [big * 1.75, 62]);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          left: interpolate(k, [0, 1], [ZONES.wideLeft, ZONES.left]),
          top: ZONES.pillY,
          height: h,
          padding: `0 ${interpolate(k, [0, 1], [32, 22])}px`,
          display: "flex",
          alignItems: "center",
          borderRadius: h / 2,
          background: k < 0.5 ? WHITE : CHIP_BG,
          fontFamily: DATA_FONT,
          fontWeight: 800,
          fontSize: size,
          letterSpacing: 1,
          color: k < 0.5 ? COLORS.night : WHITE,
          whiteSpace: "nowrap",
          boxShadow: "0 4px 18px rgba(0,0,0,0.45)",
          opacity: snap,
          scale: String(interpolate(snap, [0, 1], [1.15, 1])),
          transformOrigin: "0% 50%",
        }}
      >
        {text}
      </div>
    </AbsoluteFill>
  );
};

export const CardView: React.FC<{ c: Card }> = ({ c }) => {
  switch (c.kind) {
    case "hook":
      return <Hook c={c} />;
    case "punch":
      return <Punch c={c} />;
    case "tag":
      return <Tag c={c} />;
    case "name":
      return <Name c={c} />;
    case "map1995":
      return <Map1995 c={c} />;
    case "split":
      return <Split c={c} />;
    case "hud":
      return <Hud c={c} />;
    case "radio":
      return <Radio c={c} />;
    case "question":
      return <Question c={c} />;
    case "memorial":
      return <Memorial c={c} />;
    case "quote":
      return <Quote c={c} />;
    case "date":
      return <DateCard c={c} />;
    case "clock":
      return <Clock c={c} />;
    default:
      return null;
  }
};
