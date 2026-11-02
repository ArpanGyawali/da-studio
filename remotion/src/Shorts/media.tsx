import { Video as MediaVideo } from "@remotion/media";
import React from "react";
import {
  AbsoluteFill,
  getStaticFiles,
  Img,
  interpolate,
  random,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { NightSky, Spindrift, Vignette } from "../brand/Atmosphere";
import { clamp, COLORS, DATA_FONT, easeInOut } from "../brand/theme";
import { V, ZONES } from "./layout";
import type { VisualLayer } from "./types";

// ---------------------------------------------------------------------------
// 16:9 sources reframed to 9:16. A focal point (source pixels for clips, 0-1 fractions
// for photos) is kept in frame, and a slow zoom runs over the layer.
// ---------------------------------------------------------------------------

// Same border crops as Episode/shots.tsx FLOW_CROP (not exported there, and Episode/* is
// off limits for the Shorts work): some Veo takes carry a fake film-strip border, so the
// window must stay inside the clean picture. Keep the two tables in step.
const FLOW_CROP: Record<string, { s: number; cx: number; cy: number }> = {
  "1": { s: 1.19, cx: 1002, cy: 542 },
  "4": { s: 1.45, cx: 1050, cy: 650 },
  "18": { s: 1.34, cx: 960, cy: 560 },
  "59A": { s: 1.07, cx: 960, cy: 540 },
  "18B": { s: 1.33, cx: 957, cy: 535 },
  OXYGEN_BOTTLES: { s: 1.26, cx: 1037, cy: 535 },
  WEATHERS_STANDS: { s: 1.2, cx: 995, cy: 540 },
};

const SRC_W = 1920;
const SRC_H = 1080;

const useProgress = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const t = interpolate(frame, [0, Math.max(1, durationInFrames - 1)], [0, 1], clamp);
  return easeInOut(t) * 0.4 + t * 0.6;
};

// The window (in source pixels) that fills the 1080x1920 frame at zoom z, centred as
// close to the focal point as the clean picture allows.
export const flowWindow = (clip: string, focus: [number, number], z: number) => {
  const crop = FLOW_CROP[clip] ?? { s: 1, cx: SRC_W / 2, cy: SRC_H / 2 };
  const S = (V.H / SRC_H) * crop.s * z;
  const ww = V.W / S;
  const wh = V.H / S;
  const cl = { x0: crop.cx - SRC_W / 2 / crop.s, x1: crop.cx + SRC_W / 2 / crop.s, y0: crop.cy - SRC_H / 2 / crop.s, y1: crop.cy + SRC_H / 2 / crop.s };
  const fx = Math.min(cl.x1 - ww / 2, Math.max(cl.x0 + ww / 2, focus[0]));
  const fy = Math.min(cl.y1 - wh / 2, Math.max(cl.y0 + wh / 2, focus[1]));
  return { S, fx, fy };
};

// One shared "1990s film" treatment for every AI clip, matching Episode/shots.tsx FilmLook
// (faded warm grade, grain, gentle gate weave every 2 frames), sized for 9:16.
export const FilmLookV: React.FC<{ children: React.ReactNode }> = ({ children }) => {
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
      <AbsoluteFill style={{ backgroundColor: "rgba(40,30,20,0.05)", mixBlendMode: "screen" }} />
      <GrainV opacity={0.11} />
      <Vignette strength={0.45} force />
    </AbsoluteFill>
  );
};

// Brand grain tiles are 2000x1130 (landscape); stack two for the tall frame.
export const GrainV: React.FC<{ opacity?: number }> = ({ opacity = 0.07 }) => {
  const frame = useCurrentFrame();
  const tile = frame % 4;
  const dx = Math.floor(random(`gx-${frame}`) * 60);
  const dy = Math.floor(random(`gy-${frame}`) * 40);
  const img = (top: number) => (
    <Img
      src={staticFile(`brand/grain-${tile}.png`)}
      style={{ position: "absolute", left: -dx, top: top - dy, width: 2000, height: 1130 }}
    />
  );
  return (
    <AbsoluteFill style={{ mixBlendMode: "overlay", opacity, pointerEvents: "none", overflow: "hidden" }}>
      {img(0)}
      {img(1130)}
    </AbsoluteFill>
  );
};

const flowFile = (clip: string): string | null => {
  const want = `episodes/01/flow/AI_CLIP_${clip}.mp4`.toLowerCase();
  try {
    const hit = getStaticFiles().find((f) => f.name.replace(/\\/g, "/").toLowerCase().endsWith(want));
    if (hit) {
      const n = hit.name.replace(/\\/g, "/");
      return n.slice(n.toLowerCase().indexOf("episodes/"));
    }
  } catch {
    // getStaticFiles is unavailable in some contexts; fall through to the direct path
    return `episodes/01/flow/AI_CLIP_${clip}.mp4`;
  }
  return null;
};

export const VFlow: React.FC<{ layer: Extract<VisualLayer, { kind: "flow" }> }> = ({ layer }) => {
  const p = useProgress();
  const z = interpolate(p, [0, 1], layer.zoom ?? [1, 1.06]);
  const focus: [number, number] = layer.panTo
    ? [interpolate(p, [0, 1], [layer.focus[0], layer.panTo[0]]), interpolate(p, [0, 1], [layer.focus[1], layer.panTo[1]])]
    : layer.focus;
  const { S, fx, fy } = flowWindow(layer.clip, focus, z);
  const file = flowFile(layer.clip);
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
      {file ? (
        <FilmLookV>
          <div
            style={{
              position: "absolute",
              left: 0,
              top: 0,
              width: SRC_W,
              height: SRC_H,
              transformOrigin: "0 0",
              transform: `translate(${V.W / 2 - fx * S}px, ${V.H / 2 - fy * S}px) scale(${S})`,
            }}
          >
            <MediaVideo
              src={staticFile(file)}
              muted
              loop
              playbackRate={layer.rate ?? 1}
              trimBefore={layer.trimBefore ? Math.round(layer.trimBefore * 30) : undefined}
              objectFit="cover"
              style={{ width: SRC_W, height: SRC_H }}
            />
          </div>
        </FilmLookV>
      ) : (
        <FlowPlaceholderV clip={layer.clip} />
      )}
    </AbsoluteFill>
  );
};

const FlowPlaceholderV: React.FC<{ clip: string }> = ({ clip }) => (
  <AbsoluteFill>
    <NightSky tint="#0D1626" />
    <Spindrift count={40} opacity={0.35} />
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      <div style={{ fontFamily: DATA_FONT, fontSize: 30, letterSpacing: 8, color: COLORS.slate }}>
        AI CLIP {clip}
      </div>
    </AbsoluteFill>
  </AbsoluteFill>
);

const GRADES: Record<string, { filter: string; wash: string; tint: number }> = {
  cold: {
    filter: "saturate(0.5) contrast(1.12) brightness(0.74)",
    wash: "linear-gradient(180deg, rgba(11,20,36,0.38) 0%, rgba(6,10,18,0.18) 45%, rgba(6,10,18,0.62) 100%)",
    tint: 0.16,
  },
  night: {
    filter: "saturate(0.35) contrast(1.15) brightness(0.55)",
    wash: "linear-gradient(180deg, rgba(6,10,18,0.55) 0%, rgba(6,10,18,0.3) 50%, rgba(6,10,18,0.7) 100%)",
    tint: 0.22,
  },
  dusk: {
    filter: "saturate(0.7) contrast(1.06) brightness(0.86)",
    wash: "linear-gradient(180deg, rgba(6,10,18,0.15) 0%, rgba(6,10,18,0.05) 50%, rgba(6,10,18,0.5) 100%)",
    tint: 0.08,
  },
};

// Photos: cover the tall frame, keep the focal point (fractions of the image) in view.
export const VPhoto: React.FC<{ layer: Extract<VisualLayer, { kind: "photo" }> }> = ({ layer }) => {
  const p = useProgress();
  const z = interpolate(p, [0, 1], layer.zoom ?? [1, 1.06]);
  const g = GRADES[layer.grade ?? "cold"];
  const [fx, fy] = layer.focus ?? [0.5, 0.5];
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
      <AbsoluteFill style={{ scale: String(z), transformOrigin: `${fx * 100}% ${fy * 100}%` }}>
        <Img
          src={staticFile(layer.src)}
          style={{
            width: "100%",
            height: "100%",
            objectFit: "cover",
            objectPosition: `${fx * 100}% ${fy * 100}%`,
            filter: g.filter,
          }}
        />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: g.wash }} />
      <AbsoluteFill style={{ backgroundColor: COLORS.cold, mixBlendMode: "color", opacity: g.tint }} />
    </AbsoluteFill>
  );
};

export const VNight: React.FC = () => (
  <AbsoluteFill>
    <NightSky tint="#0D1626" />
    <Spindrift count={45} opacity={0.3} />
  </AbsoluteFill>
);

// Graded stock footage (renders/01-everest-1996/footage via public/episodes/01/footage):
// illustrative only, never labelled as the event. Same 9:16 window logic as the AI clips.
export const VFootage: React.FC<{ layer: Extract<VisualLayer, { kind: "footage" }> }> = ({ layer }) => {
  const p = useProgress();
  const z = interpolate(p, [0, 1], layer.zoom ?? [1, 1.06]);
  const { S, fx, fy } = flowWindow("", layer.focus, z);
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.night, overflow: "hidden" }}>
      <div style={{ position: "absolute", left: 0, top: 0, width: SRC_W, height: SRC_H, transformOrigin: "0 0", transform: `translate(${V.W / 2 - fx * S}px, ${V.H / 2 - fy * S}px) scale(${S})` }}>
        <MediaVideo src={staticFile(layer.src)} muted loop playbackRate={layer.rate ?? 1} objectFit="cover" style={{ width: SRC_W, height: SRC_H }} />
      </div>
    </AbsoluteFill>
  );
};

export const VisualView: React.FC<{ layer: VisualLayer }> = ({ layer }) => {
  switch (layer.kind) {
    case "footage":
      return <VFootage layer={layer} />;
    case "flow":
      return <VFlow layer={layer} />;
    case "photo":
      return <VPhoto layer={layer} />;
    case "night":
      return <VNight />;
    case "black":
    default:
      return <AbsoluteFill style={{ backgroundColor: "#000" }} />;
  }
};

// "Reconstruction" on every AI clip: bold sans on a solid dark chip, under the context pill.
export const ReconTag: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const o = interpolate(frame, [durationInFrames - 0.25 * fps, durationInFrames], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          left: ZONES.left,
          top: ZONES.reconY,
          display: "flex",
          alignItems: "center",
          gap: 12,
          opacity: o,
          padding: "8px 20px 10px 16px",
          borderRadius: 12,
          background: "rgba(6,10,18,0.9)",
          fontFamily: DATA_FONT,
          fontWeight: 700,
          fontSize: 36,
          color: "rgba(255,255,255,0.96)",
        }}
      >
        <div style={{ width: 6, height: 34, borderRadius: 3, backgroundColor: COLORS.amber }} />
        Reconstruction
      </div>
    </AbsoluteFill>
  );
};
