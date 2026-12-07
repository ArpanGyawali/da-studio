import React from "react";
import { AbsoluteFill, interpolate, OffthreadVideo, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Grain } from "../brand/Atmosphere";
import { clamp, DATA_FONT, SAFE } from "../brand/theme";
import { E4, ramp, reveal, TEXT_SHADOW, TYPE } from "./style";

// Ep04-InjuryPOV (replaces #39, f09 "Her collarbone is broken. One eye is swollen shut. Her
// glasses are gone." -> f10 "Her mother is not there."). HER POINT OF VIEW, looking up from the
// forest floor: never her body, never a figure of her. Existing stock canopy footage (no new
// download), treated as her eyes: heavy blur (no glasses) with focus breathing, her LEFT side
// dark and swollen, a slow heartbeat in the brightness, faint double vision. Then up to three
// stamps on the words, held, gone by f10. Full frame. All times are seconds from the clip start.

export type InjuryPOVProps = {
  src: string; // a looking-up canopy clip under public/
  startFrom: number; // seconds into the source clip
  rate: number; // playback rate of the source (slow = dazed)
  blur: [number, number]; // focus breathing between these blur radii (px)
  breathSecs: number; // one in-out focus cycle
  heartBpm: number; // the brightness pulse
  doubleVision: number; // 0..1: strength of the offset ghost image
  swell: number; // 0..1: how far the left-eye darkness closes in
  stamps: { key: string; value: string; at: number }[];
  stampsOut: number; // all stamps fade from here (before f10)
  durationSeconds: number;
};

const Stamp: React.FC<{ k: string; v: string; o: number; i: number }> = ({ k, v, o, i }) => (
  <div
    style={{
      marginTop: i === 0 ? 0 : 22,
      display: "flex",
      alignItems: "baseline",
      justifyContent: "flex-end",
      gap: 16,
      fontFamily: DATA_FONT,
      fontWeight: 600,
      letterSpacing: 6,
      textTransform: "uppercase",
      whiteSpace: "nowrap",
      textShadow: TEXT_SHADOW,
      ...reveal(o, 10, 6),
    }}
  >
    <span style={{ fontSize: TYPE.small + 2, color: E4.iceDim }}>{k}</span>
    <span style={{ fontSize: TYPE.label, color: E4.ice }}>{v}</span>
    <span style={{ width: 4, height: 44, alignSelf: "center", backgroundColor: E4.amber, opacity: 0.9 }} />
  </div>
);

export const InjuryPOV: React.FC<InjuryPOVProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const t = frame / fps;
  const edge = interpolate(frame, [0, 0.5 * fps, durationInFrames - 0.6 * fps, durationInFrames - 1], [0, 1, 1, 0], clamp);

  // focus breathing: blur eases between the two radii, never sharp
  const breath = 0.5 - 0.5 * Math.cos((t / p.breathSecs) * Math.PI * 2);
  const blur = p.blur[0] + (p.blur[1] - p.blur[0]) * breath;
  // heartbeat: a "lub-dub" double pulse per beat
  const beat = (t * p.heartBpm) / 60;
  const ph = beat - Math.floor(beat);
  const pulse = Math.exp(-Math.pow((ph - 0.05) / 0.045, 2)) + 0.6 * Math.exp(-Math.pow((ph - 0.27) / 0.05, 2));
  const bright = 0.74 + 0.16 * pulse;
  // slow drift and a tiny tilt: lying still, dazed
  const driftX = Math.sin(t * 0.21) * 18;
  const driftY = Math.cos(t * 0.17) * 12;
  const rot = Math.sin(t * 0.13) * 1.2;
  // double vision: the ghost slides apart as focus slips
  const ghostDx = 26 + 30 * breath;
  const ghostDy = 8 + 6 * breath;
  // the swollen left eye: a dark lid closing from the left with a soft, slightly pulsing edge
  const lid = p.swell * (0.94 + 0.06 * pulse);

  const video = (o: number, dx: number, dy: number) => (
    <AbsoluteFill style={{ opacity: o, transform: `translate(${driftX + dx}px, ${driftY + dy}px) rotate(${rot}deg) scale(1.14)` }}>
      <OffthreadVideo src={staticFile(p.src)} startFrom={Math.round(p.startFrom * fps)} playbackRate={p.rate} muted style={{ width: "100%", height: "100%", objectFit: "cover" }} />
    </AbsoluteFill>
  );

  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <AbsoluteFill style={{ opacity: edge }}>
        <AbsoluteFill style={{ filter: `blur(${blur.toFixed(1)}px) brightness(${bright.toFixed(3)}) saturate(0.7) contrast(1.05)` }}>
          {video(1, 0, 0)}
          {p.doubleVision > 0 ? video(p.doubleVision, ghostDx, ghostDy) : null}
        </AbsoluteFill>
        {/* cold, damp grade */}
        <AbsoluteFill style={{ backgroundColor: "#0B1C24", mixBlendMode: "multiply", opacity: 0.35 }} />
        {/* left eye: swollen, nearly shut (her left = frame left) */}
        <AbsoluteFill
          style={{
            background: `radial-gradient(ellipse ${(130 - 60 * lid).toFixed(0)}% ${(150 - 50 * lid).toFixed(0)}% at 78% 50%, rgba(0,0,0,0) 38%, rgba(10,4,4,${(0.55 + 0.4 * lid).toFixed(2)}) 70%, #050202 100%)`,
          }}
        />
        <AbsoluteFill style={{ background: `linear-gradient(90deg, rgba(6,2,2,${(0.92 * lid).toFixed(2)}) 0%, rgba(6,2,2,${(0.6 * lid).toFixed(2)}) 22%, rgba(0,0,0,0) 46%)` }} />
        {/* overall vignette, tightening on each heartbeat */}
        <AbsoluteFill style={{ background: `radial-gradient(ellipse ${88 - 4 * pulse}% ${82 - 4 * pulse}% at 56% 48%, rgba(0,0,0,0) 50%, rgba(0,0,0,0.75) 100%)` }} />
        <Grain opacity={0.07} />
      </AbsoluteFill>
      {/* stamps: right side, away from the dark eye */}
      <div style={{ position: "absolute", right: SAFE.x + 40, bottom: SAFE.y + 120 }}>
        {p.stamps.slice(0, 3).map((s, i) => (
          <Stamp key={i} i={i} k={s.key} v={s.value} o={ramp(frame, fps, s.at, 0.45) * (1 - ramp(frame, fps, p.stampsOut, 0.7))} />
        ))}
      </div>
    </AbsoluteFill>
  );
};
