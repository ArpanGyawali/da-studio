import React from "react";
import { AbsoluteFill, interpolate, random, useCurrentFrame, useVideoConfig } from "remotion";
import { clamp, DATA_FONT, SAFE } from "../brand/theme";
import { fmtAlt } from "./altitude";
import { E4, PREVIEW_BACKING, ramp, TEXT_SHADOW, TYPE } from "./style";

// Ep04-ColdOpenHook: alpha overlay on AI_CANOPY_FALL, 0:00 to the cut (~0:15).
// Top-left: a typed date stamp. Top-right: a small approximate altitude counter that counts
// down, glitches now and then, and FREEZES at the cut; G1 (Ep04-AltitudeDrop, 2:55) resumes
// from the same frozen number (altitude.ts). Kept clear of the centred G4 (0:09.7-0:14.1)
// and the bottom-right "her account, 1972" tag (0:01-0:06). All times are seconds.

export type ColdOpenHookProps = {
  stamp: string;
  stampAt: number; // typing starts
  typeRate: number; // characters per second
  stampOut: number; // stamp fades from here
  counterLabel: string;
  counterAt: number; // counter appears and starts falling
  fromM: number;
  toM: number; // frozen value
  freezeAt: number; // seconds: the cut; the counter holds this value to the end
  glitchAt: number[]; // brief digit glitches while falling
  durationSeconds: number;
  previewBacking?: boolean;
};

const GLITCH_SECS = 0.14;
const CAPS: React.CSSProperties = { fontFamily: DATA_FONT, fontWeight: 600, letterSpacing: 6, textTransform: "uppercase", whiteSpace: "nowrap" };

// The counter on its own, shared by the hook and G1. `glitch` 0..1 scrambles digits and splits colour.
export const AltReadout: React.FC<{ metres: number; glitch: number; seed: string; label?: string; frozen?: boolean }> = ({ metres, glitch, seed, label, frozen }) => {
  let text = fmtAlt(metres);
  if (glitch > 0) {
    // only the last two digits scramble (< 100 m off), so no glitch frame reads as a wrong altitude
    const n = (text.match(/\d/g) ?? []).length;
    let k = -1;
    text = text.replace(/\d/g, (d) => {
      k += 1;
      return k > 0 && k >= n - 2 && random(`${seed}-${k}`) < 0.55 * glitch ? String(Math.floor(random(`${seed}-d${k}`) * 10)) : d;
    });
  }
  const dx = glitch > 0 ? (random(`${seed}-x`) - 0.5) * 18 * glitch : 0;
  const split = glitch > 0 ? `, ${(-4 * glitch).toFixed(1)}px 0 rgba(255,80,80,0.75), ${(4 * glitch).toFixed(1)}px 0 rgba(90,220,255,0.75)` : "";
  return (
    <div style={{ textAlign: "right", transform: `translateX(${dx.toFixed(1)}px)` }}>
      {label ? <div style={{ ...CAPS, fontSize: TYPE.small, color: E4.iceDim, textShadow: TEXT_SHADOW }}>{label}</div> : null}
      <div
        style={{
          fontFamily: DATA_FONT,
          fontWeight: 600,
          fontSize: TYPE.label + 4,
          letterSpacing: 0.5,
          color: frozen ? E4.amber : E4.ice,
          fontVariantNumeric: "lining-nums tabular-nums",
          textShadow: TEXT_SHADOW + split,
          whiteSpace: "nowrap",
        }}
      >
        {text}
      </div>
    </div>
  );
};

// Falling curve: starts slow, then near-constant speed (terminal), like a real fall.
export const fallCurve = (u: number) => {
  const x = Math.min(1, Math.max(0, u));
  const k = 0.18; // fraction of the time spent accelerating
  return x < k ? (x * x) / (2 * k) / (1 - k / 2) : (x - k / 2) / (1 - k / 2);
};

export const ColdOpenHook: React.FC<ColdOpenHookProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;

  // --- typed stamp
  const chars = Math.max(0, Math.min(p.stamp.length, Math.floor((t - p.stampAt) * p.typeRate)));
  const typing = t >= p.stampAt && chars < p.stamp.length;
  const cursorOn = typing || Math.floor(t * 2.2) % 2 === 0;
  const stampO = (t >= p.stampAt ? 1 : 0) * interpolate(t, [p.stampOut, p.stampOut + 0.7], [1, 0], clamp);

  // --- counter
  const cIn = ramp(frame, fps, p.counterAt, 0.5);
  const frozen = t >= p.freezeAt;
  const u = (Math.min(t, p.freezeAt) - p.counterAt) / Math.max(0.1, p.freezeAt - p.counterAt);
  const metres = frozen ? p.toM : p.fromM - (p.fromM - p.toM) * fallCurve(u);
  // glitches: scheduled ones, plus a hard one right at the freeze
  let glitch = 0;
  for (const g of p.glitchAt) if (t >= g && t < g + GLITCH_SECS) glitch = 1 - (t - g) / GLITCH_SECS;
  if (t >= p.freezeAt && t < p.freezeAt + 0.1) glitch = 1;
  // no fade-out: the frozen number is on screen at the cut

  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {p.previewBacking ? <AbsoluteFill style={{ background: PREVIEW_BACKING }} /> : null}
      {/* soft top scrim for legibility over bright cloud */}
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(4,8,14,0.42) 0%, rgba(4,8,14,0.18) 14%, rgba(4,8,14,0) 26%)", opacity: Math.max(stampO, cIn) }} />
      <div style={{ position: "absolute", left: SAFE.x, top: SAFE.y, ...CAPS, fontSize: TYPE.small + 4, color: E4.ice, textShadow: TEXT_SHADOW, opacity: stampO }}>
        {p.stamp.slice(0, chars)}
        <span style={{ display: "inline-block", width: 16, height: 34, marginLeft: 6, verticalAlign: "-4px", backgroundColor: E4.amber, opacity: cursorOn && t < p.stampOut ? 0.9 : 0 }} />
      </div>
      <div style={{ position: "absolute", right: SAFE.x, top: SAFE.y, opacity: cIn }}>
        <AltReadout metres={metres} glitch={glitch} seed={`hook-${frame}`} label={p.counterLabel} frozen={frozen} />
      </div>
    </AbsoluteFill>
  );
};
