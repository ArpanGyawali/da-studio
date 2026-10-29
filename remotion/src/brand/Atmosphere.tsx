import React, { createContext, useContext } from "react";
import {
  AbsoluteFill,
  Img,
  interpolate,
  random,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { clamp, COLORS, DATA_FONT, SAFE } from "./theme";

// When a card is embedded in the full episode (Ep01-Episode), the episode applies one
// grain + vignette pass over the whole programme and cuts between shots itself, so
// the per-card grain, vignette and edge fades switch off. Standalone renders are unchanged.
// `clean` (the episode sets it) hides every on-screen bibliographic line, photo/map
// credit, footnote, schematic label and disclaimer: credits live in sources.md and the
// YouTube description instead. Disputed-fact tags and "Reconstruction" labels stay.
export const EpisodeFinishContext = createContext<{
  embedded: boolean;
  clean?: boolean;
}>({
  embedded: false,
});
export const useEmbedded = () => useContext(EpisodeFinishContext).embedded;
export const useClean = () => Boolean(useContext(EpisodeFinishContext).clean);

// Film grain: four pre-baked noise tiles, swapped and shifted every frame.
// Cheap to render (no per-frame SVG filters) and deterministic.
export const Grain: React.FC<{ opacity?: number; force?: boolean }> = ({
  opacity = 0.07,
  force = false,
}) => {
  const frame = useCurrentFrame();
  const embedded = useEmbedded();
  if (embedded && !force) return null;
  const tile = frame % 4;
  const dx = Math.floor(random(`gx-${frame}`) * 60);
  const dy = Math.floor(random(`gy-${frame}`) * 40);
  return (
    <AbsoluteFill
      style={{
        mixBlendMode: "overlay",
        opacity,
        pointerEvents: "none",
        overflow: "hidden",
      }}
    >
      <Img
        src={staticFile(`brand/grain-${tile}.png`)}
        style={{
          position: "absolute",
          left: -dx,
          top: -dy,
          width: 2000,
          height: 1130,
        }}
      />
    </AbsoluteFill>
  );
};

export const Vignette: React.FC<{ strength?: number; force?: boolean }> = ({
  strength = 0.75,
  force = false,
}) => {
  const embedded = useEmbedded();
  if (embedded && !force) return null;
  return (
    <AbsoluteFill
      style={{
        background: `radial-gradient(ellipse 75% 70% at 50% 48%, rgba(0,0,0,0) 55%, rgba(0,0,0,${strength}) 100%)`,
        pointerEvents: "none",
      }}
    />
  );
};

// Slow spindrift: a few dozen soft flakes drifting sideways in the wind.
export const Spindrift: React.FC<{
  count?: number;
  wind?: number;
  opacity?: number;
}> = ({ count = 60, wind = 1, opacity = 0.5 }) => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {new Array(count).fill(0).map((_, i) => {
        const depth = 0.3 + random(`d-${i}`) * 0.7;
        const size = 1.5 + depth * 3.5;
        const speedX = (0.8 + random(`sx-${i}`) * 1.6) * depth * wind;
        const speedY = (0.15 + random(`sy-${i}`) * 0.5) * depth;
        const x =
          (random(`x-${i}`) * (width + 200) + frame * speedX * 2) %
          (width + 200);
        const yBase = random(`y-${i}`) * height;
        const y =
          (yBase + frame * speedY * 2 + Math.sin(frame / 25 + i) * 6) % height;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x - 100,
              top: y,
              width: size,
              height: size,
              borderRadius: size,
              backgroundColor: COLORS.ice,
              opacity: opacity * depth * 0.8,
              filter: depth < 0.5 ? "blur(1px)" : undefined,
            }}
          />
        );
      })}
    </AbsoluteFill>
  );
};

// Night-sky background used by every full-frame card.
export const NightSky: React.FC<{ tint?: string }> = ({
  tint = COLORS.navy,
}) => (
  <AbsoluteFill
    style={{
      background: `radial-gradient(ellipse 120% 90% at 50% 0%, ${tint} 0%, ${COLORS.night} 70%)`,
    }}
  />
);

// Distant ridge silhouette along the bottom of a card (stylised, not a real profile).
export const RidgeSilhouette: React.FC<{ opacity?: number; rise?: number }> = ({
  opacity = 0.9,
  rise = 1,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const lift = interpolate(frame, [0, 2 * fps], [40, 0], clamp) * rise;
  return (
    <svg
      viewBox="0 0 1920 300"
      width={1920}
      height={300}
      style={{ position: "absolute", left: 0, bottom: -lift, opacity }}
    >
      <defs>
        <linearGradient id="ridgeFar" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#1A2740" />
          <stop offset="1" stopColor={COLORS.night} />
        </linearGradient>
        <linearGradient id="ridgeNear" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#0E1829" />
          <stop offset="1" stopColor="#03060C" />
        </linearGradient>
      </defs>
      <path
        d="M0 210 L140 170 L260 190 L420 120 L520 150 L640 95 L760 140 L900 60 L980 80 L1060 40 L1150 100 L1280 85 L1400 140 L1520 110 L1660 160 L1800 130 L1920 170 L1920 300 L0 300 Z"
        fill="url(#ridgeFar)"
      />
      <path
        d="M0 260 L180 220 L330 245 L470 200 L620 235 L780 190 L930 230 L1100 180 L1260 228 L1420 196 L1580 240 L1760 210 L1920 236 L1920 300 L0 300 Z"
        fill="url(#ridgeNear)"
      />
    </svg>
  );
};

// Small on-screen source line, bottom-left inside the TV-safe area.
export const SourceLine: React.FC<{
  text: string;
  color?: string;
  delay?: number;
}> = ({ text, color = COLORS.slate, delay = 0.6 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const clean = useClean();
  if (!text || clean) return null;
  return (
    <div
      style={{
        position: "absolute",
        left: SAFE.x + 40,
        right: SAFE.x + 40,
        bottom: SAFE.y,
        fontFamily: DATA_FONT,
        fontSize: 24,
        letterSpacing: 0.3,
        color,
        opacity: interpolate(
          frame,
          [delay * fps, (delay + 0.8) * fps],
          [0, 0.95],
          clamp,
        ),
      }}
    >
      {text}
    </div>
  );
};

// Standard full-frame card shell: sky, optional ridge, spindrift, grain, vignette,
// and a fade to black over the last half second so clips cut cleanly.
// background "none": transparent card for use as an overlay over footage/stills/AI
// clips (no sky, no solid colour); a darkening scrim and a heavy vignette keep the
// text legible over any picture.
export const CardShell: React.FC<{
  children: React.ReactNode;
  ridge?: boolean;
  snow?: boolean;
  tint?: string;
  fadeOut?: boolean;
  background?: "night" | "none";
  scrim?: number;
}> = ({
  children,
  ridge = false,
  snow = true,
  tint,
  fadeOut = true,
  background = "night",
  scrim = 0.5,
}) => {
  if (background === "none") {
    return <OverlayShell scrim={scrim}>{children}</OverlayShell>;
  }
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
      <NightSky tint={tint} />
      {snow ? <Spindrift /> : null}
      {ridge ? <RidgeSilhouette /> : null}
      {children}
      <Vignette />
      <Grain />
      {fadeOut ? <EdgeFade /> : null}
    </AbsoluteFill>
  );
};

const EdgeFade: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const embedded = useEmbedded();
  if (embedded) return null;
  return (
    <AbsoluteFill
      style={{
        backgroundColor: "#000",
        pointerEvents: "none",
        opacity: interpolate(
          frame,
          [0, 0.4 * fps, durationInFrames - 0.5 * fps, durationInFrames - 1],
          [1, 0, 0, 1],
          clamp,
        ),
      }}
    />
  );
};

// Small caps label with an amber rule, used above titles.
export const Kicker: React.FC<{
  text: string;
  color?: string;
  style?: React.CSSProperties;
}> = ({ text, color = COLORS.amber, style }) => (
  <div
    style={{
      fontFamily: DATA_FONT,
      fontWeight: 600,
      fontSize: 28,
      letterSpacing: 8,
      textTransform: "uppercase",
      color,
      ...style,
    }}
  >
    {text}
  </div>
);

// Transparent shell: scrim + heavy vignette fade in over 0.4 s, out over the last 0.4 s.
export const OverlayShell: React.FC<{
  children: React.ReactNode;
  scrim?: number;
}> = ({ children, scrim = 0.5 }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const o = interpolate(
    frame,
    [0, 0.4 * fps, durationInFrames - 0.4 * fps, durationInFrames - 1],
    [0, 1, 1, 0],
    clamp,
  );
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: o }}>
      <AbsoluteFill style={{ backgroundColor: `rgba(3,6,12,${scrim})` }} />
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(ellipse 75% 70% at 50% 50%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.6) 100%)",
        }}
      />
      {children}
    </AbsoluteFill>
  );
};
