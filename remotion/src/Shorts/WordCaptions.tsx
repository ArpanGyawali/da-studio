import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { clamp, COLORS, DATA_FONT, easeOut } from "../brand/theme";
import { LOWER_W, TYPE, V, ZONES } from "./layout";
import type { CapGroup } from "./types";

// Burned-in captions: 2-4 words at a time (at most ~26 characters, so two short lines),
// white weight-900 type inside a dark rounded box so they read on any background, in the
// lower third (box bottom at y 1500), left of the button column. The current word is
// amber. Hidden while a punchline / full card is on screen.
export const WordCaptions: React.FC<{ groups: CapGroup[]; hide?: [number, number][] }> = ({
  groups,
  hide = [],
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  if (hide.some(([a, b]) => frame >= Math.round(a * fps) && frame < Math.round(b * fps))) return null;
  const g = groups.find((x) => t >= x.s && t < x.e);
  if (!g) return null;
  const local = t - g.s;
  const pop = interpolate(local, [0, 0.1], [0, 1], { ...clamp, easing: easeOut });
  const out = interpolate(t, [g.e - 0.06, g.e], [1, 0], clamp);
  let cur = -1;
  g.words.forEach((w, i) => {
    if (t >= w.s - 0.02) cur = i;
  });
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          left: ZONES.left,
          width: LOWER_W,
          bottom: V.H - ZONES.capBottom,
          display: "flex",
          justifyContent: "center",
          opacity: out,
        }}
      >
        <div
          style={{
            maxWidth: LOWER_W,
            padding: "10px 26px 14px 26px",
            borderRadius: 22,
            background: "rgba(0,0,0,0.78)",
            textAlign: "center",
            textWrap: "balance",
            fontFamily: DATA_FONT,
            fontWeight: 900,
            fontSize: TYPE.caption,
            lineHeight: 1.08,
            letterSpacing: -0.5,
            color: "#FFFFFF",
            scale: String(interpolate(pop, [0, 1], [0.96, 1])),
            transformOrigin: "50% 100%",
            opacity: pop,
            textShadow: "0 2px 8px rgba(0,0,0,0.5)",
          }}
        >
          {g.words.map((w, i) => (
            <span
              key={i}
              style={{
                display: "inline-block",
                marginRight: i < g.words.length - 1 ? "0.24em" : 0,
                color: i === cur ? COLORS.amber : "#FFFFFF",
              }}
            >
              {w.w}
            </span>
          ))}
        </div>
      </div>
    </AbsoluteFill>
  );
};
