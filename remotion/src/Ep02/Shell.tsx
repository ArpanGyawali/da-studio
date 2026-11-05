import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { Grain, Spindrift, useEmbedded } from "../brand/Atmosphere";
import { clamp } from "../brand/theme";
import { E2 } from "./style";

// Every ep02 frame sits in one of four grounds:
//  "ink"   cold night-ice (setup, maps, charts)
//  "mono"  near-black, near-monochrome (26 September, the fall)
//  "paper" field-notebook paper (lens breaks: "we have stepped out to think")
//  "none"  transparent, for overlays/cards over footage (a scrim keeps text legible)
export type Ground = "ink" | "mono" | "paper" | "none";

export const Ep02Shell: React.FC<{
  ground?: Ground;
  snow?: boolean;
  scrim?: number;
  fade?: boolean;
  children: React.ReactNode;
}> = ({ ground = "ink", snow = false, scrim = 0.5, fade = true, children }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const embedded = useEmbedded();
  const o =
    fade && !embedded
      ? interpolate(
          frame,
          [0, 0.4 * fps, durationInFrames - 0.4 * fps, durationInFrames - 1],
          [0, 1, 1, 0],
          clamp,
        )
      : 1;
  if (ground === "none") {
    return (
      <AbsoluteFill style={{ pointerEvents: "none", opacity: o }}>
        <AbsoluteFill style={{ backgroundColor: `rgba(4,8,14,${scrim})` }} />
        <AbsoluteFill
          style={{
            background:
              "radial-gradient(ellipse 75% 70% at 50% 50%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.55) 100%)",
          }}
        />
        {children}
      </AbsoluteFill>
    );
  }
  const bg =
    ground === "paper"
      ? `radial-gradient(ellipse 110% 90% at 50% 40%, ${E2.paper} 0%, ${E2.paperShade} 100%)`
      : ground === "mono"
        ? `radial-gradient(ellipse 120% 100% at 50% 30%, #0E1217 0%, ${E2.monoBg} 70%)`
        : `radial-gradient(ellipse 120% 95% at 50% 0%, ${E2.deep} 0%, ${E2.ink} 72%)`;
  return (
    <AbsoluteFill style={{ background: bg, overflow: "hidden" }}>
      <AbsoluteFill style={{ opacity: o }}>
        {ground === "paper" ? <PaperGrid /> : null}
        {snow && ground !== "paper" ? <Spindrift count={22} opacity={0.28} wind={0.6} /> : null}
        {children}
      </AbsoluteFill>
      {ground === "paper" ? null : (
        <AbsoluteFill
          style={{
            background:
              "radial-gradient(ellipse 78% 72% at 50% 48%, rgba(0,0,0,0) 58%, rgba(0,0,0,0.55) 100%)",
            pointerEvents: "none",
          }}
        />
      )}
      {/* Subtle snow grain, lighter than episode 01's film grain. */}
      <Grain opacity={ground === "paper" ? 0.05 : 0.035} />
    </AbsoluteFill>
  );
};

// Faint graph-paper grid and a margin rule: the lens-break notebook.
const PaperGrid: React.FC = () => (
  <AbsoluteFill>
    <AbsoluteFill
      style={{
        backgroundImage: `linear-gradient(${E2.paperRule}55 1px, transparent 1px), linear-gradient(90deg, ${E2.paperRule}55 1px, transparent 1px)`,
        backgroundSize: "54px 54px",
        backgroundPosition: "27px 13px",
      }}
    />
    <div
      style={{
        position: "absolute",
        left: 150,
        top: 0,
        bottom: 0,
        width: 2,
        backgroundColor: `${E2.paperAccent}66`,
      }}
    />
  </AbsoluteFill>
);
