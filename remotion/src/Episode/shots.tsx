import { Video as MediaVideo } from "@remotion/media";
import React from "react";
import {
  AbsoluteFill,
  Freeze,
  Img,
  interpolate,
  random,
  Sequence,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { Grain, Kicker, NightSky, Spindrift, Vignette } from "../brand/Atmosphere";
import { clamp, COLORS, DISPLAY_ITALIC } from "../brand/theme";
import { END_SLOTS } from "../Extras/Extras";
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
// (public/episodes/01/flow), else a dark placeholder card. The episode draws the
// "Reconstruction" caption above every overlay (Episode.tsx).
// ---------------------------------------------------------------------------
// Some Veo takes came back with a fake film-strip border (sprocket holes, garbled
// numbers). Zoom past it: `cx`/`cy` = centre of the clean picture in source pixels
// (1920x1080), `s` = scale that pushes every border edge out of frame.
const FLOW_CROP: Record<string, { s: number; cx: number; cy: number }> = {
  "1": { s: 1.19, cx: 1002, cy: 542 },
  "4": { s: 1.45, cx: 1050, cy: 650 }, // tighter on the dial, past the lettered cuff label (top right)
  "18": { s: 1.34, cx: 960, cy: 560 }, // 4:3 pillarbox, not a border: fill the width
  "59A": { s: 1.07, cx: 960, cy: 540 },
  "18B": { s: 1.33, cx: 957, cy: 535 },
  OXYGEN_BOTTLES: { s: 1.26, cx: 1037, cy: 535 },
  WEATHERS_STANDS: { s: 1.2, cx: 995, cy: 540 },
};

// One shared "1990s film" treatment for every AI clip, so the look is
// consistent and never comes from text baked into a clip: faded warm grade,
// grain and a gentle gate weave (sub-pixel jitter, changing every 2 frames).
const FilmLook: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const frame = useCurrentFrame();
  const k = Math.floor(frame / 2);
  const wx = (random(`weave-x-${k}`) - 0.5) * 2.4;
  const wy = (random(`weave-y-${k}`) - 0.5) * 1.6;
  return (
    <AbsoluteFill>
      <AbsoluteFill
        style={{
          transform: `translate(${wx}px, ${wy}px) scale(1.01)`,
          filter: "sepia(0.14) saturate(0.86) contrast(0.94) brightness(0.97)",
        }}
      >
        {children}
      </AbsoluteFill>
      <AbsoluteFill
        style={{ backgroundColor: "rgba(40,30,20,0.05)", mixBlendMode: "screen" }}
      />
      <Grain opacity={0.11} force />
      <Vignette strength={0.45} force />
    </AbsoluteFill>
  );
};

export const FlowShotView: React.FC<{ shot: FlowShot; file: string | null }> = ({
  shot,
  file,
}) => {
  const crop = FLOW_CROP[shot.flowRow];
  const cropStyle: React.CSSProperties = crop
    ? { transform: `scale(${crop.s}) translate(${960 - crop.cx}px, ${540 - crop.cy}px)` }
    : {};
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
      {file ? (
        <FilmLook>
          <AbsoluteFill style={cropStyle}>
            <ClipVideo
              src={staticFile(file)}
              muted
              playbackRate={shot.rate}
              style={{ width: "100%", height: "100%", objectFit: "cover" }}
            />
          </AbsoluteFill>
        </FilmLook>
      ) : (
        <FlowPlaceholder row={shot.flowRow} desc={shot.desc} />
      )}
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
// End screen with the next-episode teaser (Manaslu, 2022 since 5 Nov) playing in the "Next episode" frame.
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
        name="Next-episode teaser"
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
