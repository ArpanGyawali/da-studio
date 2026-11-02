import React from "react";
import {
  AbsoluteFill,
  Audio,
  CalculateMetadataFunction,
  Freeze,
  interpolate,
  Sequence,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { Vignette } from "../brand/Atmosphere";
import { clamp, COLORS } from "../brand/theme";
import { CAPTION_HIDING, CardView, ContextPill } from "./cards";
import { V, ZONES } from "./layout";
import { ShortsUiMock } from "./UiMock";
import { GrainV, ReconTag, VisualView } from "./media";
import type { ShortTimeline } from "./types";
import { WordCaptions } from "./WordCaptions";

// One vertical Short, driven entirely by its timeline JSON
// (episodes/01-everest-1996/shorts/timelines/<slug>.json, built from shorts_spec.json).
// Wording or timing changes: edit the spec, run build_shorts.py; no code changes.

export type ShortProps = {
  timeline: ShortTimeline;
  // Narration preview: REUSE lines play from the narration WAV; NEW lines are silent
  // until recorded. The final mix replaces this (one WAV via `audioSrc`).
  audioSrc?: string;
  previewNarration?: boolean;
  // Draw the platform UI zones (top header, bottom 20 %, right button column).
  showSafe?: boolean;
  // Overlay a mock of the Shorts player UI (channel row, title, related video, buttons)
  // so review stills show the on-phone look. Never used for the upload render.
  uiPreview?: boolean;
  // Contrast probe: render the picture (and scrims) without any text layer.
  hideText?: boolean;
};

export const shortMetadata: CalculateMetadataFunction<ShortProps> = ({ props }) => ({
  durationInFrames: Math.ceil(props.timeline.duration * props.timeline.fps),
  fps: props.timeline.fps,
  width: V.W,
  height: V.H,
});

const LOOP_S = 0.45; // last moments dissolve into frame 1, so the replay is seamless

// Always-on scrims: text never sits on the raw image (top 0-650, bottom 1150-1920).
const Scrims: React.FC = () => (
  <AbsoluteFill style={{ pointerEvents: "none" }}>
    <AbsoluteFill
      style={{
        background: `linear-gradient(180deg, rgba(4,7,12,0.8) 0px, rgba(4,7,12,0.66) ${ZONES.titleTop}px, rgba(4,7,12,0.4) ${ZONES.scrimTop - 40}px, rgba(4,7,12,0) ${ZONES.scrimTop + 140}px, rgba(4,7,12,0) ${ZONES.scrimBottom - 120}px, rgba(4,7,12,0.2) ${ZONES.scrimBottom}px, rgba(4,7,12,0.42) ${ZONES.lowerBottom}px, rgba(4,7,12,0.62) ${ZONES.capBottom}px, rgba(4,7,12,0.8) ${V.H}px)`,
      }}
    />
  </AbsoluteFill>
);

const Finish: React.FC = () => (
  <>
    <Scrims />
    <Vignette strength={0.45} force />
    <GrainV opacity={0.05} />
  </>
);

export const Short: React.FC<ShortProps> = ({ timeline, audioSrc, previewNarration = true, showSafe = false, uiPreview = false, hideText = false }) => {
  const { fps, durationInFrames } = useVideoConfig();
  const f = (s: number) => Math.round(s * fps);
  const first = timeline.visuals[0];
  const span = (a: number, b: number) => {
    const from = f(a);
    return { from, dur: Math.min(f(b), durationInFrames) - from };
  };
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.night }}>
      {timeline.visuals.map((v, i) => {
        const { from, dur } = span(v.start, v.end);
        if (dur <= 0) return null;
        return (
          <Sequence key={`v${i}`} from={from} durationInFrames={dur} name={`${v.kind} ${"clip" in v ? v.clip : ""}`}>
            <VisualView layer={v} />
          </Sequence>
        );
      })}
      <Finish />
      {hideText
        ? null
        : timeline.visuals.map((v, i) => {
            const { from, dur } = span(v.start, v.end);
            if (dur <= 0 || v.kind !== "flow") return null;
            return (
              <Sequence key={`r${i}`} from={from} durationInFrames={dur} name="Reconstruction">
                <ReconTag />
              </Sequence>
            );
          })}
      {hideText
        ? null
        : timeline.cards.map((c, i) => {
            const { from, dur } = span(c.start, c.end);
            if (dur <= 0) return null;
            return (
              <Sequence key={`c${i}`} from={from} durationInFrames={dur} name={`card ${c.kind}`}>
                <CardView c={c} />
              </Sequence>
            );
          })}
      {hideText ? null : (
        <WordCaptions
          groups={timeline.captions}
          hide={timeline.cards.filter((c) => CAPTION_HIDING.has(c.kind)).map((c) => [c.start, c.end] as [number, number])}
        />
      )}
      {timeline.pill && !hideText ? <ContextPill text={timeline.pill} inAt={timeline.pillIn ?? 0} /> : null}
      {timeline.loop && first ? (
        <Sequence from={durationInFrames - f(LOOP_S)} name="loop into frame 1">
          <LoopIn>
            <Freeze frame={0}>
              <VisualView layer={first} />
              <Finish />
            </Freeze>
          </LoopIn>
        </Sequence>
      ) : null}
      {audioSrc ? <Audio src={staticFile(audioSrc)} /> : null}
      {!audioSrc && previewNarration
        ? timeline.audio.map((a) =>
            a.kind === "REUSE" ? (
              <Sequence key={a.seg} from={f(a.at)} durationInFrames={Math.max(1, f(a.srcOut - a.srcIn))} name={`voice ${a.seg}`}>
                <Audio src={staticFile(a.src)} trimBefore={f(a.srcIn)} />
              </Sequence>
            ) : null,
          )
        : null}
      {uiPreview ? <ShortsUiMock title={timeline.title ?? ""} /> : null}
      {showSafe ? <SafeGuides /> : null}
    </AbsoluteFill>
  );
};

const LoopIn: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const o = interpolate(frame, [0, durationInFrames], [0, 1], clamp);
  return <AbsoluteFill style={{ opacity: o }}>{children}</AbsoluteFill>;
};

const SafeGuides: React.FC = () => {
  const zone: React.CSSProperties = { position: "absolute", background: "rgba(229,83,75,0.22)", border: "2px dashed rgba(229,83,75,0.8)" };
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ ...zone, left: 0, top: 0, width: V.W, height: ZONES.top }} />
      <div style={{ ...zone, left: 0, top: ZONES.bottom, width: V.W, height: V.H - ZONES.bottom }} />
      <div style={{ ...zone, left: ZONES.rightButtons, top: ZONES.buttonsFrom, width: V.W - ZONES.rightButtons, height: ZONES.bottom - ZONES.buttonsFrom }} />
      {/* middle band, kept clear for the picture's subject */}
      <div style={{ position: "absolute", left: 0, top: ZONES.midTop, width: V.W, height: ZONES.midBottom - ZONES.midTop, borderTop: "2px dashed rgba(127,183,230,0.7)", borderBottom: "2px dashed rgba(127,183,230,0.7)" }} />
    </AbsoluteFill>
  );
};
