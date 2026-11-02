import { loadFont } from "@remotion/google-fonts/Inter";
import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { z } from "zod";
import { COLORS } from "../brand/theme";

// Thumbnails v2 (episode 01): three long-form variants for Test & Compare (1280x720) and one
// cover per Short (1080x1920). Pictures are the episode's own Veo frames, extracted by
// episodes/01-everest-1996/publish/make_thumb_frames.py into public/episodes/01/thumbs/.
// Type follows the Shorts visual system v4: Inter heavy, coloured words never on a plate
// (heavy dark stroke + shadow), small white text on a solid dark chip.

const { fontFamily: INTER } = loadFont("normal", {
  weights: ["800", "900"],
  subsets: ["latin"],
});

const RED = "#FF4A3D";
const AMBER = COLORS.amber;
const WHITE = "#FFFFFF";
const HARD_SHADOW =
  "0 6px 24px rgba(0,0,0,0.8), 0 2px 6px rgba(0,0,0,0.9), 0 0 2px rgba(0,0,0,0.9)";
const outlined = (size: number): React.CSSProperties => ({
  WebkitTextStroke: `${Math.max(6, Math.round(size * 0.1))}px rgba(4,6,10,0.96)`,
  paintOrder: "stroke fill",
  textShadow: HARD_SHADOW,
});

const SRC_W = 1920;
const SRC_H = 1080;

// A 1920x1080 source frame placed so that source point (cx, cy) lands at output (x, y),
// drawn at `scale` (output px per source px). Children are drawn in source coordinates
// (an SVG with viewBox 0 0 1920 1080 lines up with the picture).
const Frame: React.FC<{
  src: string;
  scale: number;
  cx: number;
  cy: number;
  x: number;
  y: number;
  filter?: string;
  children?: React.ReactNode;
}> = ({ src, scale, cx, cy, x, y, filter, children }) => (
  <div
    style={{
      position: "absolute",
      left: x - cx * scale,
      top: y - cy * scale,
      width: SRC_W,
      height: SRC_H,
      transform: `scale(${scale})`,
      transformOrigin: "0 0",
    }}
  >
    <Img
      src={staticFile(`episodes/01/thumbs/${src}`)}
      style={{ width: SRC_W, height: SRC_H, filter }}
    />
    {children}
  </div>
);

// `accent`: one phrase inside `t` drawn in red (the Shorts formula: amber headline, red key phrase).
// `strike`: a heavy red bar through the line (dark-edged, no plate).
type Line = {
  t: string;
  color?: "white" | "amber" | "red";
  size: number;
  accent?: string;
  strike?: boolean;
  gap?: number;
};
const COL = { white: WHITE, amber: AMBER, red: RED };

const Stack: React.FC<{
  lines: Line[];
  style: React.CSSProperties;
  align?: "left" | "right" | "center";
}> = ({ lines, style, align = "left" }) => (
  <div style={{ position: "absolute", textAlign: align, ...style }}>
    {lines.map((l, i) => (
      <div
        key={i}
        style={{
          fontFamily: INTER,
          fontWeight: 900,
          fontSize: l.size,
          lineHeight: 0.95,
          letterSpacing: -l.size * 0.02,
          color: COL[l.color ?? "white"],
          whiteSpace: "nowrap",
          marginTop: l.gap ?? 0,
          ...outlined(l.size),
        }}
      >
        {l.strike ? (
          <span style={{ position: "relative", display: "inline-block" }}>
            {l.t}
            <span
              style={{
                position: "absolute",
                left: "-6%",
                right: "-6%",
                // Narrow, slightly translucent bar: the letters stay readable under it.
                top: "47%",
                height: l.size * 0.085,
                background: "rgba(255,74,61,0.82)",
                border: `${Math.max(3, Math.round(l.size * 0.022))}px solid rgba(4,6,12,0.9)`,
                borderRadius: l.size * 0.04,
                transform: "rotate(-7deg)",
                boxShadow: "0 3px 10px rgba(0,0,0,0.6)",
              }}
            />
          </span>
        ) : null}
        {l.strike ? null : l.accent && l.t.includes(l.accent) ? (
          <>
            {l.t.split(l.accent)[0]}
            <span style={{ color: RED }}>{l.accent}</span>
            {l.t.split(l.accent).slice(1).join(l.accent)}
          </>
        ) : (
          l.t
        )}
      </div>
    ))}
  </div>
);

const Chip: React.FC<{ text: string; size: number; style: React.CSSProperties }> = ({
  text,
  size,
  style,
}) => (
  <div
    style={{
      position: "absolute",
      fontFamily: INTER,
      fontWeight: 800,
      fontSize: size,
      color: WHITE,
      background: "rgba(6,10,18,0.94)",
      padding: `${size * 0.22}px ${size * 0.45}px`,
      borderRadius: size * 0.2,
      letterSpacing: size * 0.02,
      whiteSpace: "nowrap",
      ...style,
    }}
  >
    {text}
  </div>
);

const Vignette: React.FC<{ strength?: number }> = ({ strength = 0.6 }) => (
  <AbsoluteFill
    style={{
      background: `radial-gradient(ellipse 80% 75% at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,${strength}) 100%)`,
    }}
  />
);

// The watch frame's dial, in source px: unit dial (x to 3 o'clock, y to 6 o'clock) -> source.
// Same geometry as make_thumb_frames.py (C, R3, R6).
const DIAL = "matrix(265,23,25,198,1047,580)";
const at = (deg: number, r: number) => {
  const a = (deg * Math.PI) / 180;
  return `${(Math.sin(a) * r).toFixed(4)} ${(-Math.cos(a) * r).toFixed(4)}`;
};

// Red wedge = the time past the 1 pm rule (1:00 -> 2:10), amber mark = the rule itself.
const PastTheLine: React.FC<{ wedge?: number }> = ({ wedge = 0.5 }) => (
  <svg
    viewBox={`0 0 ${SRC_W} ${SRC_H}`}
    style={{ position: "absolute", left: 0, top: 0, width: SRC_W, height: SRC_H }}
  >
    <g transform={DIAL}>
      <path
        d={`M0 0 L${at(30, 0.74)} A0.74 0.74 0 0 1 ${at(60, 0.74)} Z`}
        fill={RED}
        opacity={wedge}
      />
      <path
        d={`M${at(30, 0.36)} L${at(30, 1.0)}`}
        stroke={AMBER}
        strokeWidth={0.07}
        strokeLinecap="round"
      />
    </g>
  </svg>
);

// ---------------------------------------------------------------------------
// Long form, 1280x720
// ---------------------------------------------------------------------------

export const longThumbSchema = z.object({
  variant: z.enum(["watch", "storm", "night", "climberTime", "climberWait"]),
});

// Gemini still made for the channel (storm_climber.jpg, 2752x1536): the climber stands at
// about (1076, 1150) and the plume ends near x 1650; the sky right of that is the text zone.
const ClimberBase: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
    <Img
      src={staticFile("episodes/01/thumbs/storm_climber.jpg")}
      style={{
        position: "absolute",
        left: -96,
        top: -24,
        width: 1376,
        height: 768,
        filter: "contrast(1.08)",
      }}
    />
    <AbsoluteFill
      style={{
        background:
          "linear-gradient(90deg, rgba(6,10,18,0) 56%, rgba(6,10,18,0.35) 72%, rgba(6,10,18,0.5) 100%)",
      }}
    />
    <Vignette strength={0.4} />
    {children}
  </AbsoluteFill>
);

export const LongThumb: React.FC<z.infer<typeof longThumbSchema>> = ({ variant }) => {
  if (variant === "climberTime") {
    return (
      <ClimberBase>
        <Stack
          align="center"
          lines={[
            { t: "1\u2005PM", size: 136, color: "red", strike: true },
            { t: "2:10", size: 226, color: "amber", gap: 22 },
            { t: "PM", size: 170, color: "amber" },
          ]}
          style={{ left: 770, width: 490, top: 40 }}
        />
      </ClimberBase>
    );
  }
  if (variant === "climberWait") {
    return (
      <ClimberBase>
        <Stack
          align="center"
          lines={[
            { t: "WAIT", size: 178 },
            { t: "FOR", size: 150 },
            { t: "HIM?", size: 196, color: "red" },
          ]}
          style={{ left: 770, width: 490, top: 46 }}
        />
      </ClimberBase>
    );
  }
  if (variant === "watch") {
    return (
      <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
        <Frame
          src="watch_210.jpg"
          scale={1.12}
          cx={1047}
          cy={585}
          x={430}
          y={372}
          filter="contrast(1.08) saturate(0.9)"
        >
          <PastTheLine />
        </Frame>
        <AbsoluteFill
          style={{
            background:
              "linear-gradient(90deg, rgba(6,10,18,0) 50%, rgba(6,10,18,0.82) 66%, rgba(6,10,18,0.94) 100%)",
          }}
        />
        <Stack
          align="center"
          lines={[
            { t: "TURN", size: 128 },
            { t: "BACK", size: 128 },
            { t: "1\u2005PM", size: 196, color: "amber" },
          ]}
          style={{ right: 26, top: 128, width: 430 }}
        />
        <Vignette strength={0.45} />
      </AbsoluteFill>
    );
  }
  if (variant === "storm") {
    return (
      <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
        <Frame
          src="storm_summit.jpg"
          scale={0.79}
          cx={880}
          cy={560}
          x={560}
          y={380}
          filter="contrast(1.12) brightness(1.02)"
        />
        <AbsoluteFill
          style={{
            background:
              "linear-gradient(90deg, rgba(6,10,18,0) 45%, rgba(6,10,18,0.55) 70%, rgba(6,10,18,0.75) 100%)",
          }}
        />
        <Stack
          align="center"
          lines={[
            { t: "WAIT", size: 170 },
            { t: "FOR", size: 120 },
            { t: "HIM?", size: 170, color: "red" },
          ]}
          style={{ right: 40, top: 92, width: 470 }}
        />
        <Vignette strength={0.5} />
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
      <Frame
        src="night_huddle.jpg"
        scale={0.78}
        cx={1030}
        cy={520}
        x={800}
        y={350}
        filter="brightness(1.1) contrast(1.2) saturate(0.85)"
      />
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(90deg, rgba(4,6,12,0.8) 0%, rgba(4,6,12,0.5) 30%, rgba(4,6,12,0) 46%)",
        }}
      />
      <Stack
        lines={[
          { t: "TOO", size: 200 },
          { t: "LATE", size: 200, color: "red" },
        ]}
        style={{ left: 44, top: 70 }}
      />
      <Vignette strength={0.55} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Shorts covers, 1080x1920. Everything that matters sits in y 640-1280, so it also survives
// the 16:9 centre crop some surfaces use (1080x607, y 657-1264) and a ~1:1 grid crop.
// ---------------------------------------------------------------------------

export const shortCoverSchema = z.object({
  id: z.enum(["rule", "bottles", "leftfordead", "lopsang"]),
});

type CoverSpec = {
  src: string;
  scale: number;
  cx: number;
  cy: number;
  filter?: string;
  lines: Line[];
  sub: string;
  wedge?: boolean;
  top: number;
  // output y where the picture's focus point lands (default: frame centre)
  fy?: number;
};

const COVERS: Record<string, CoverSpec> = {
  rule: {
    src: "watch_210.jpg",
    scale: 2.0,
    cx: 1050,
    cy: 600,
    filter: "contrast(1.08) saturate(0.9)",
    wedge: true,
    lines: [
      { t: "1\u2005PM RULE", size: 158, color: "amber", accent: "1\u2005PM" },
    ],
    sub: "Everest, May 1996",
    top: 1075,
    fy: 990,
  },
  bottles: {
    src: "oxygen_bottles.jpg",
    scale: 2.25,
    cx: 820,
    cy: 530,
    filter: "contrast(1.15) brightness(1.08) saturate(1.2)",
    lines: [
      { t: "2 FULL", size: 200, color: "red" },
      { t: "OXYGEN", size: 160, color: "amber" },
      { t: "TANKS", size: 160, color: "amber" },
    ],
    sub: "Reported as “empty”",
    top: 660,
  },
  leftfordead: {
    src: "shredded_tent.jpg",
    scale: 2.0,
    cx: 900,
    cy: 560,
    filter: "contrast(1.1) brightness(0.92)",
    lines: [
      { t: "LEFT", size: 210, color: "amber" },
      { t: "FOR", size: 150, color: "amber" },
      { t: "DEAD", size: 210, color: "red" },
    ],
    sub: "Everest, May 1996",
    top: 640,
  },
  lopsang: {
    src: "two_on_slope.jpg",
    scale: 2.36,
    cx: 905,
    cy: 530,
    filter: "contrast(1.15) brightness(1.05)",
    lines: [
      { t: "HE WOULDN'T", size: 140, color: "red" },
      { t: "LEAVE HIS", size: 140, color: "amber" },
      { t: "LEADER", size: 140, color: "amber" },
    ],
    sub: "Without bottled oxygen",
    top: 650,
  },
};

export const ShortCover: React.FC<z.infer<typeof shortCoverSchema>> = ({ id }) => {
  const c = COVERS[id];
  const textLow = c.top > 800;
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
      <Frame src={c.src} scale={c.scale} cx={c.cx} cy={c.cy} x={540} y={c.fy ?? 960} filter={c.filter}>
        {c.wedge ? <PastTheLine wedge={0.4} /> : null}
      </Frame>
      {/* Scrim behind the title block only. */}
      <AbsoluteFill
        style={{
          background: textLow
            ? "linear-gradient(180deg, rgba(4,6,12,0) 50%, rgba(4,6,12,0.7) 56%, rgba(4,6,12,0.7) 72%, rgba(4,6,12,0.3) 100%)"
            : "linear-gradient(180deg, rgba(4,6,12,0.55) 0%, rgba(4,6,12,0.7) 30%, rgba(4,6,12,0.55) 58%, rgba(4,6,12,0) 74%)",
        }}
      />
      <Stack
        align="center"
        lines={c.lines}
        style={{ left: 0, right: 0, top: c.top }}
      />
      <div
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          top: c.top + c.lines.reduce((a, l) => a + l.size * 0.95, 0) + 30,
          display: "flex",
          justifyContent: "center",
        }}
      >
        <Chip text={c.sub} size={54} style={{ position: "relative" }} />
      </div>
      <Vignette strength={0.45} />
    </AbsoluteFill>
  );
};
