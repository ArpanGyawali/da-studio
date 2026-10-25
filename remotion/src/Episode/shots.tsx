import { Video as MediaVideo } from "@remotion/media";
import React from "react";
import {
  AbsoluteFill,
  Freeze,
  Img,
  interpolate,
  Sequence,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { Kicker, NightSky, Spindrift } from "../brand/Atmosphere";
import { clamp, COLORS, DATA_FONT, DISPLAY_ITALIC, SAFE } from "../brand/theme";
import { END_SLOTS, FootageLabel } from "../Extras/Extras";
import { COMPONENTS } from "./registry";
import type {
  CompShot,
  EndScreenShot,
  FlowShot,
  FootageShot,
  KenBurns,
  PhotoShot,
} from "./types";

// ---------------------------------------------------------------------------
// Time remap: plays a composition from `offset` seconds at `rate`, and tells it
// it lasts `compSeconds` (its own end-relative animations key off that).
// ---------------------------------------------------------------------------
export const TimeRemap: React.FC<{
  offset: number;
  rate: number;
  compSeconds: number;
  children: React.ReactNode;
}> = ({ offset, rate, compSeconds, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const compFrames = Math.max(1, Math.round(compSeconds * fps));
  const mapped = Math.min(
    compFrames - 1,
    Math.max(0, Math.round(offset * fps + frame * rate)),
  );
  return (
    <Freeze frame={mapped}>
      <Sequence durationInFrames={compFrames} layout="none" name="comp">
        {children}
      </Sequence>
    </Freeze>
  );
};

export const CompShotView: React.FC<{ shot: CompShot }> = ({ shot }) => {
  const C = COMPONENTS[shot.component];
  if (!C) {
    throw new Error(`Unknown component ${shot.component} (${shot.id})`);
  }
  const inner = (
    <TimeRemap
      offset={shot.offset}
      rate={shot.rate}
      compSeconds={shot.compSeconds}
    >
      <C {...shot.props} />
    </TimeRemap>
  );
  return shot.push ? <Push to={shot.push}>{inner}</Push> : inner;
};

const Push: React.FC<{ to: number; children: React.ReactNode }> = ({
  to,
  children,
}) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  return (
    <AbsoluteFill
      style={{
        scale: String(
          interpolate(frame, [0, Math.max(1, durationInFrames - 1)], [1, to], clamp),
        ),
      }}
    >
      {children}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Ken Burns helper: scale and focal shift interpolated over the shot.
// ---------------------------------------------------------------------------
const useKenBurns = (kb: KenBurns | undefined) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  if (!kb) return { scale: 1, x: 0, y: 0 };
  const t = interpolate(frame, [0, Math.max(1, durationInFrames - 1)], [0, 1], {
    ...clamp,
  });
  // Gentle ease so moves never start or stop abruptly on a cut.
  const e = t * t * (3 - 2 * t) * 0.35 + t * 0.65;
  return {
    scale: kb.from[0] + (kb.to[0] - kb.from[0]) * e,
    x: kb.from[1] + (kb.to[1] - kb.from[1]) * e,
    y: kb.from[2] + (kb.to[2] - kb.from[2]) * e,
  };
};

const GRADES: Record<string, { filter: string; wash: string; tint: number }> = {
  // Cold, dark daylight: desaturated, lifted contrast, navy wash.
  cold: {
    filter: "saturate(0.5) contrast(1.12) brightness(0.74)",
    wash: "linear-gradient(180deg, rgba(11,20,36,0.38) 0%, rgba(6,10,18,0.18) 45%, rgba(6,10,18,0.62) 100%)",
    tint: 0.16,
  },
  // Darker still, for night / storm beats.
  night: {
    filter: "saturate(0.35) contrast(1.15) brightness(0.55)",
    wash: "linear-gradient(180deg, rgba(6,10,18,0.55) 0%, rgba(6,10,18,0.3) 50%, rgba(6,10,18,0.7) 100%)",
    tint: 0.22,
  },
  // Dusk / dawn photo that is already dark: keep its own light.
  dusk: {
    filter: "saturate(0.7) contrast(1.06) brightness(0.86)",
    wash: "linear-gradient(180deg, rgba(6,10,18,0.15) 0%, rgba(6,10,18,0.05) 50%, rgba(6,10,18,0.5) 100%)",
    tint: 0.08,
  },
};

export const PhotoShotView: React.FC<{ shot: PhotoShot }> = ({ shot }) => {
  const { scale, x, y } = useKenBurns(shot.kb);
  const g = GRADES[shot.grade ?? "cold"];
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
      <AbsoluteFill style={{ scale: String(scale), translate: `${x}% ${y}%` }}>
        <Img
          src={staticFile(shot.src)}
          style={{
            width: "100%",
            height: "100%",
            objectFit: "cover",
            filter: g.filter,
          }}
        />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: g.wash }} />
      <AbsoluteFill
        style={{
          backgroundColor: COLORS.cold,
          mixBlendMode: "color",
          opacity: g.tint,
        }}
      />
    </AbsoluteFill>
  );
};

// Small photo credit, bottom-right inside the TV-safe area (lower thirds and
// footage captions use the bottom-left).
export const PhotoCredit: React.FC<{ text: string }> = ({ text }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const o = interpolate(
    frame,
    [0.3 * fps, 0.9 * fps, durationInFrames - 0.4 * fps, durationInFrames],
    [0, 0.92, 0.92, 0],
    clamp,
  );
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          right: SAFE.x + 40,
          bottom: SAFE.y,
          fontFamily: DATA_FONT,
          fontSize: 22,
          letterSpacing: 0.4,
          color: COLORS.iceDim,
          opacity: o,
          textShadow: "0 1px 3px rgba(0,0,0,0.95), 0 0 16px rgba(6,10,18,0.9)",
          whiteSpace: "nowrap",
        }}
      >
        {text}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Stock footage: graded MP4s from renders/01-everest-1996/footage (via the
// public/episodes/01/footage symlink). Muted: the mix is the only audio.
// ---------------------------------------------------------------------------
export const FootageShotView: React.FC<{ shot: FootageShot }> = ({ shot }) => {
  const { fps } = useVideoConfig();
  const { scale, x, y } = useKenBurns(shot.kb);
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
      <AbsoluteFill style={{ scale: String(scale), translate: `${x}% ${y}%` }}>
        <ClipVideo
          src={staticFile(shot.src)}
          muted
          trimBefore={Math.round(shot.trimBefore * fps)}
          playbackRate={shot.rate}
          style={{ width: "100%", height: "100%", objectFit: "cover" }}
        />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Flow/Veo rows: a real clip from episodes/01-everest-1996/flow/ when present
// (public/episodes/01/flow), else a dark placeholder card. Always captioned
// "Reconstruction".
// ---------------------------------------------------------------------------
export const FlowShotView: React.FC<{ shot: FlowShot; file: string | null }> = ({
  shot,
  file,
}) => {
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
      {file ? (
        <ClipVideo
          src={staticFile(file)}
          muted
          playbackRate={shot.rate}
          style={{ width: "100%", height: "100%", objectFit: "cover" }}
        />
      ) : (
        <FlowPlaceholder row={shot.flowRow} desc={shot.desc} />
      )}
      <FootageLabel text="Reconstruction" durationSeconds={1} />
    </AbsoluteFill>
  );
};

const FlowPlaceholder: React.FC<{ row: string; desc: string }> = ({
  row,
  desc,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const o = interpolate(frame, [0, 0.5 * fps], [0.6, 1], clamp);
  return (
    <AbsoluteFill>
      <NightSky tint="#0D1626" />
      <Spindrift count={50} opacity={0.35} />
      <div
        style={{
          position: "absolute",
          left: 140,
          right: 140,
          top: 140,
          bottom: 140,
          border: "1px solid rgba(138,152,170,0.22)",
          borderRadius: 4,
        }}
      />
      {/* Label sits below centre: clear of the HUD (top-left), the kinetic type and key lines (centre) and the captions (bottom-left). */}
      <AbsoluteFill
        style={{
          alignItems: "center",
          justifyContent: "flex-start",
          paddingTop: 690,
          opacity: o,
        }}
      >
        <div style={{ textAlign: "center", maxWidth: 1300 }}>
          <Kicker
            text={`AI clip ${row}`}
            color={COLORS.slate}
            style={{ fontSize: 26, letterSpacing: 10 }}
          />
          <div
            style={{
              marginTop: 16,
              fontFamily: DISPLAY_ITALIC,
              fontStyle: "italic",
              fontSize: 36,
              lineHeight: 1.3,
              color: "rgba(201,213,225,0.72)",
            }}
          >
            {desc}
          </div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// End screen with the Lukla teaser playing in the "Next episode" frame.
// ---------------------------------------------------------------------------
export const EndScreenView: React.FC<{ shot: EndScreenShot }> = ({ shot }) => {
  const { fps } = useVideoConfig();
  const C = COMPONENTS.EndScreen;
  const r = END_SLOTS.right;
  return (
    <AbsoluteFill>
      <C {...shot.props} />
      <Sequence
        from={Math.round(shot.teaserFrom * fps)}
        durationInFrames={Math.round(shot.teaserSeconds * fps)}
        layout="none"
        name="Lukla teaser"
      >
        <TeaserInSlot src={shot.teaser} slot={r} />
      </Sequence>
    </AbsoluteFill>
  );
};

const TeaserInSlot: React.FC<{
  src: string;
  slot: { x: number; y: number; w: number; h: number };
}> = ({ src, slot }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const o = interpolate(
    frame,
    [0, 0.6 * fps, durationInFrames - 0.6 * fps, durationInFrames],
    [0, 1, 1, 0],
    clamp,
  );
  return (
    <div
      style={{
        position: "absolute",
        left: slot.x,
        top: slot.y,
        width: slot.w,
        height: slot.h,
        borderRadius: 8,
        overflow: "hidden",
        opacity: o,
      }}
    >
      <ClipVideo
        src={staticFile(src)}
        muted
        style={{ width: "100%", height: "100%", objectFit: "cover" }}
      />
    </div>
  );
};

// One place to choose how clips are decoded. OffthreadVideo needs Remotion's compositor
// binary, which requires glibc >= 2.35 (Spartan has 2.34), and the browser's <video>
// element (Html5Video) dropped frames under parallel rendering. @remotion/media decodes
// in the page with WebCodecs and holds each frame until it is drawn.
export const ClipVideo: React.FC<{
  src: string;
  muted?: boolean;
  trimBefore?: number;
  playbackRate?: number;
  style?: React.CSSProperties;
}> = ({ src, trimBefore, playbackRate, style }) => (
  <MediaVideo
    src={src}
    muted
    trimBefore={trimBefore}
    playbackRate={playbackRate}
    objectFit="cover"
    style={{ width: "100%", height: "100%", ...style, objectFit: undefined }}
  />
);
