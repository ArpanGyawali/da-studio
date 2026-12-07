import React from "react";
import { AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { clamp, DATA_FONT, SAFE } from "../brand/theme";
import { TREK_SRC } from "./geo";
import { E4, ramp, reveal, span, tail, TEXT_SHADOW, TYPE } from "./style";
import { partial } from "./TrekBeat";

// RG_WATERLINE (shots.md: d14, t04, h08, h09, w13, z04). A bottom-left mini-map on the
// topo sheet (dark, soft) + one mono tag line. The blue line is SCHEMATIC (her route is
// not known): it only grows and thickens with the story. Overlay (alpha).
// "FOLLOWING: A TRICKLE" -> "A CREEK" -> dashed, off the water: "A SOUND" -> "THE RIVER"
// -> "THE PACHITEA" -> "FOUND" (the line stops). Returns once as a fading trickle (z04).

// The edit passes these exact values (build_edl.py).
export type WaterState = "A TRICKLE" | "A CREEK" | "A SOUND" | "THE RIVER" | "THE PACHITEA" | "FOUND" | "FADING";

const TEXT: Record<WaterState, string> = {
  "A TRICKLE": "FOLLOWING: A TRICKLE",
  "A CREEK": "FOLLOWING: A CREEK",
  "A SOUND": "FOLLOWING: A SOUND",
  "THE RIVER": "FOLLOWING: THE RIVER",
  "THE PACHITEA": "FOLLOWING: THE PACHITEA",
  FOUND: "FOUND",
  FADING: "FOLLOWING: A TRICKLE",
};
// line width in panel px, and how far along the panel the line reaches
const WIDTH_OF: Record<WaterState, number> = { "A TRICKLE": 2.5, "A CREEK": 5, "A SOUND": 5, "THE RIVER": 10, "THE PACHITEA": 14, FOUND: 14, FADING: 2 };
const REACH: Record<WaterState, number> = { "A TRICKLE": 0.3, "A CREEK": 0.5, "A SOUND": 0.55, "THE RIVER": 0.72, "THE PACHITEA": 0.92, FOUND: 1, FADING: 0.3 };

const PW = 600; // panel
const PH = 340;
// one meandering schematic line across the panel, upstream (left) to downstream (right)
const PATH: [number, number][] = [
  [40, 268], [92, 250], [138, 262], [182, 232], [226, 214], [262, 226], [300, 196], [344, 176], [392, 186], [436, 152], [484, 132], [528, 120], [568, 96],
];

export type WaterlineProps = {
  state: WaterState;
  at: number; // when the panel/first state appears
  thenState: WaterState | null; // optional change inside the same clip (e.g. pachitea -> found)
  thenAt: number;
  mapLarge: boolean; // #71 "mini-map large" (1.6x)
  soundRing: boolean; // #71: the sound ring pulses off to one side before the line leaves the water
  durationSeconds: number;
};

const Line: React.FC<{ state: WaterState; k: number; frame: number; fps: number; o: number; ring: boolean }> = ({ state, k, frame, fps, o, ring }) => {
  const reach = REACH[state] * k;
  const soundState = state === "A SOUND";
  const part = partial(PATH, soundState ? REACH["A CREEK"] : reach);
  const d = part.pts.map(([x, y], i) => `${i ? "L" : "M"}${x.toFixed(1)} ${y.toFixed(1)}`).join(" ");
  const w = WIDTH_OF[state];
  const end = partial(PATH, REACH["A CREEK"]).end; // where the creek stops and the sound pulls her off
  // A SOUND: the water line stops; a dashed line hesitates (goes, pulls back, goes on)
  // toward a pulsing sound ring off to one side.
  const ringX = end[0] + 120;
  const ringY = end[1] - 120;
  const dash = interpolate(k, [0.3, 0.55, 0.7, 0.8, 1], [0, 0.55, 0.35, 0.35, 1], clamp);
  const pulse = (frame / fps) % 1.6;
  const showRing = soundState || ring;
  return (
    <g opacity={o}>
      <path d={d} fill="none" stroke="#0A111B" strokeOpacity={0.7} strokeWidth={w + 6} strokeLinecap="round" strokeLinejoin="round" />
      <path d={d} fill="none" stroke={E4.water} strokeOpacity={soundState ? 0.55 : 1} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" />
      {soundState ? (
        <path
          d={`M ${end[0]} ${end[1]} L ${end[0] + (ringX - end[0]) * dash} ${end[1] + (ringY - end[1]) * dash}`}
          stroke={E4.ice}
          strokeWidth={3.5}
          strokeDasharray="9 9"
          strokeLinecap="round"
        />
      ) : null}
      {showRing ? (
        <>
          <circle cx={ringX} cy={ringY} r={10 + pulse * 26} fill="none" stroke={E4.ice} strokeOpacity={1 - pulse / 1.6} strokeWidth={2.5} />
          <circle cx={ringX} cy={ringY} r={5} fill={E4.ice} />
        </>
      ) : null}
      {state === "FOUND" ? (
        <g transform={`translate(${part.end[0]} ${part.end[1]})`} opacity={interpolate(k, [0.8, 1], [0, 1], clamp)}>
          <circle r={20} fill={E4.amber} opacity={0.3} />
          <circle r={9} fill={E4.amber} />
        </g>
      ) : null}
    </g>
  );
};

export const Waterline: React.FC<WaterlineProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const inO = ramp(frame, fps, p.at, 0.6);
  const outO = p.state === "FADING" ? interpolate(frame, [p.at * fps, durationInFrames - 1], [1, 0], clamp) : tail(frame, fps, durationInFrames, 0.5);
  const o = inO * outO;
  const sw = p.thenState ? ramp(frame, fps, p.thenAt, 0.6) : 0;
  const k1 = span(frame, fps, p.at, p.at + 1.4);
  const k2 = p.thenState ? span(frame, fps, p.thenAt, p.thenAt + 1.4) : 0;
  const scale = p.mapLarge ? 1.6 : 1;

  return (
    <AbsoluteFill>
      <div
        style={{
          position: "absolute",
          left: SAFE.x,
          bottom: SAFE.y,
          width: PW,
          height: PH,
          transform: `scale(${scale})`,
          transformOrigin: "0% 100%",
          opacity: o,
        }}
      >
        <div style={{ position: "absolute", inset: 0, overflow: "hidden", borderRadius: 4, boxShadow: "0 10px 40px rgba(0,0,0,0.55)" }}>
          <Img
            src={staticFile(TREK_SRC)}
            style={{
              position: "absolute",
              // a patch of the sheet north-east of the crash area, where the creeks run
              width: PW * 3.2,
              height: (PW * 3.2 * 2159) / 3840,
              left: -PW * 0.95,
              top: -PH * 0.95,
              filter: "grayscale(0.5) brightness(0.45) contrast(1.1) blur(1.2px)",
            }}
          />
          <div style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg, rgba(8,14,22,0.35), rgba(8,14,22,0.7))" }} />
          <svg width={PW} height={PH} style={{ position: "absolute", inset: 0 }}>
            <Line state={p.state} k={p.thenState ? Math.max(k1, sw) : k1} frame={frame} fps={fps} o={1 - sw} ring={p.soundRing} />
            {p.thenState ? (
              <Line
                state={p.thenState}
                // grow on from where the first line already reaches (the sound's dash plays whole)
                k={p.thenState === "A SOUND" ? k2 : Math.max(k2, Math.min(1, REACH[p.state] / REACH[p.thenState]))}
                frame={frame}
                fps={fps}
                o={sw}
                ring={p.soundRing}
              />
            ) : null}
          </svg>
          <div style={{ position: "absolute", inset: 0, border: `1px solid rgba(203,214,226,0.25)`, borderRadius: 4 }} />
        </div>
        {/* the one tag line, above the panel */}
        <div style={{ position: "absolute", left: 0, top: -50, whiteSpace: "nowrap" }}>
          <span
            style={{
              fontFamily: DATA_FONT,
              fontWeight: 600,
              fontSize: TYPE.small,
              letterSpacing: 4,
              color: E4.ice,
              textShadow: TEXT_SHADOW,
              ...reveal(ramp(frame, fps, p.at + 0.3, 0.6) * (1 - sw), 6, 4),
              position: "absolute",
            }}
          >
            {TEXT[p.state]}
          </span>
          {p.thenState ? (
            <span
              style={{
                fontFamily: DATA_FONT,
                fontWeight: 600,
                fontSize: TYPE.small,
                letterSpacing: 4,
                color: p.thenState === "FOUND" ? E4.amber : E4.ice,
                textShadow: TEXT_SHADOW,
                ...reveal(sw, 6, 4),
                position: "absolute",
              }}
            >
              {TEXT[p.thenState]}
            </span>
          ) : null}
        </div>
      </div>
    </AbsoluteFill>
  );
};
