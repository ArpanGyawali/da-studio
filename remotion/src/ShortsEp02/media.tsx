import { Video as MediaVideo } from "@remotion/media";
import React from "react";
import { AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Spindrift, Vignette } from "../brand/Atmosphere";
import { clamp, easeInOut } from "../brand/theme";
import { GrainV } from "../Shorts/media";
import { FONT } from "./cards";
import { C, V, Z } from "./layout";
import type { Layer } from "./types";

// Picture layers for the episode 02 Shorts. 16:9 sources are reframed to 9:16 around a focal
// point (source px for video, 0-1 fractions for photos), never centre-cropped blindly; vertical
// sources (the permitted phone clips) play native, or "contain" over a blurred copy of themselves.

const useProgress = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const t = interpolate(frame, [0, Math.max(1, durationInFrames - 1)], [0, 1], clamp);
  return easeInOut(t) * 0.4 + t * 0.6;
};

const GRADE: Record<string, { filter: string; wash: string }> = {
  bright: { filter: "saturate(0.92) contrast(1.04) brightness(0.98)", wash: "rgba(6,10,18,0)" },
  cold: {
    filter: "saturate(0.6) contrast(1.08) brightness(0.8)",
    wash: "linear-gradient(180deg, rgba(8,17,28,0.2) 0%, rgba(8,17,28,0.05) 50%, rgba(8,17,28,0.45) 100%)",
  },
  dim: { filter: "saturate(0.5) contrast(1.0) brightness(0.55) blur(1px)", wash: "rgba(8,17,28,0.35)" },
  night: { filter: "saturate(0.5) contrast(1.1) brightness(0.62)", wash: "rgba(8,17,28,0.25)" },
  bw: { filter: "grayscale(1) contrast(1.08) brightness(0.88)", wash: "rgba(6,10,18,0.08)" },
  // the episode's archive look for her WEF talk: black and white, a little contrast, extra grain (added in VMedia)
  archive: { filter: "grayscale(1) contrast(1.12) brightness(1.04)", wash: "rgba(6,10,18,0.08)" },
  // phone footage shot in whiteout (the helicopter): lifted so it reads at phone size
  lift: { filter: "saturate(0.85) contrast(1.1) brightness(1.18)", wash: "rgba(0,0,0,0)" },
  none: { filter: "none", wash: "rgba(0,0,0,0)" },
};

// Cover window: the source (sw x sh px) scaled to fill 1080x1920 at zoom z, centred as near the
// focal point as the picture allows.
const coverWindow = (sw: number, sh: number, focus: [number, number], z: number) => {
  const S = Math.max(V.W / sw, V.H / sh) * z;
  const ww = V.W / S;
  const wh = V.H / S;
  const fx = Math.min(sw - ww / 2, Math.max(ww / 2, focus[0]));
  const fy = Math.min(sh - wh / 2, Math.max(wh / 2, focus[1]));
  return { S, fx, fy };
};

const VideoWindow: React.FC<{
  src: string;
  sw: number;
  sh: number;
  focus: [number, number];
  z: number;
  rate?: number;
  trimBefore?: number;
  fps: number;
  filter?: string;
  boxH?: number;
}> = ({ src, sw, sh, focus, z, rate, trimBefore, fps, filter, boxH = V.H }) => {
  const S0 = Math.max(V.W / sw, boxH / sh) * z;
  const ww = V.W / S0;
  const wh = boxH / S0;
  const fx = Math.min(sw - ww / 2, Math.max(ww / 2, focus[0]));
  const fy = Math.min(sh - wh / 2, Math.max(wh / 2, focus[1]));
  return (
    <div style={{ position: "absolute", inset: 0, overflow: "hidden" }}>
      <div
        style={{
          position: "absolute",
          left: 0,
          top: 0,
          width: sw,
          height: sh,
          transformOrigin: "0 0",
          transform: `translate(${V.W / 2 - fx * S0}px, ${boxH / 2 - fy * S0}px) scale(${S0})`,
          filter,
        }}
      >
        <MediaVideo
          src={staticFile(src)}
          muted
          loop
          playbackRate={rate ?? 1}
          trimBefore={trimBefore ? Math.round(trimBefore * fps) : undefined}
          objectFit="cover"
          style={{ width: sw, height: sh }}
        />
      </div>
    </div>
  );
};

// AI clips (Flow/Veo, 1920x1080): a light, consistent treatment (slight fade, grain, vignette).
const AiLook: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <AbsoluteFill>
    <AbsoluteFill style={{ filter: "saturate(0.9) contrast(0.97) brightness(0.96)" }}>{children}</AbsoluteFill>
    <GrainV opacity={0.09} />
    <Vignette strength={0.4} force />
  </AbsoluteFill>
);

export const VFlow: React.FC<{ l: Extract<Layer, { kind: "flow" }>; boxH?: number }> = ({ l, boxH }) => {
  const p = useProgress();
  const { fps } = useVideoConfig();
  const z = interpolate(p, [0, 1], l.zoom ?? [1, 1.06]);
  return (
    <AbsoluteFill style={{ backgroundColor: C.ink, overflow: "hidden" }}>
      <AiLook>
        <VideoWindow src={`episodes/02/flow/AI_CLIP_${l.clip}.mp4`} sw={1920} sh={1080} focus={l.focus} z={z} rate={l.rate} trimBefore={l.trimBefore} fps={fps} boxH={boxH} filter={l.lift ? `brightness(${l.lift}) contrast(1.06)` : undefined} />
      </AiLook>
      {l.dim ? <AbsoluteFill style={{ backgroundColor: `rgba(8,17,28,${l.dim})` }} /> : null}
    </AbsoluteFill>
  );
};

export const VMedia: React.FC<{ l: Extract<Layer, { kind: "media" }>; boxH?: number }> = ({ l, boxH }) => {
  const p = useProgress();
  const { fps } = useVideoConfig();
  const z = interpolate(p, [0, 1], l.zoom ?? [1, 1.05]);
  const [sw, sh] = l.native ?? [1920, 1080];
  const g = GRADE[l.grade ?? "none"];
  if (l.fit === "contain") {
    // native width across the frame at l.y, over a blurred, darkened copy of itself
    const h = (V.W / sw) * sh;
    return (
      <AbsoluteFill style={{ backgroundColor: C.ink, overflow: "hidden" }}>
        <VideoWindow src={l.src} sw={sw} sh={sh} focus={[sw / 2, sh / 2]} z={1.0} rate={l.rate} fps={fps} filter="blur(28px) brightness(0.5) saturate(0.7)" />
        <div style={{ position: "absolute", left: 0, top: l.y ?? (V.H - h) / 2, width: V.W, height: h, overflow: "hidden", boxShadow: "0 0 60px rgba(0,0,0,0.6)" }}>
          <div style={{ position: "absolute", inset: 0, scale: String(z), transformOrigin: "50% 40%" }}>
            <MediaVideo src={staticFile(l.src)} muted loop playbackRate={l.rate ?? 1} objectFit="cover" style={{ width: V.W, height: h, filter: g.filter }} />
          </div>
        </div>
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{ backgroundColor: C.ink, overflow: "hidden" }}>
      <VideoWindow src={l.src} sw={sw} sh={sh} focus={l.focus ?? [sw / 2, sh / 2]} z={z} rate={l.rate} trimBefore={l.trimBefore} fps={fps} filter={g.filter} boxH={boxH} />
      <AbsoluteFill style={{ background: g.wash }} />
      {l.grade === "archive" ? <GrainV opacity={0.16} /> : null}
    </AbsoluteFill>
  );
};

// Photos: cover the frame around the focal point; optional rope line drawn in image coordinates.
export const VPhoto: React.FC<{ l: Extract<Layer, { kind: "photo" }> }> = ({ l }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const p = useProgress();
  const z = interpolate(p, [0, 1], l.zoom ?? [1, 1.06]);
  const [fx, fy] = l.focus ?? [0.5, 0.5];
  let filter = GRADE[l.grade ?? "cold"]?.filter ?? "none";
  let wash = GRADE[l.grade ?? "cold"]?.wash ?? "none";
  if (l.grade === "bw2color") {
    const k = interpolate(frame, [0.6 * fps, durationInFrames - 0.8 * fps], [1, 0], { ...clamp, easing: easeInOut });
    filter = `grayscale(${k}) contrast(${1 + 0.08 * k}) brightness(${0.88 + 0.08 * (1 - k)})`;
    wash = "rgba(6,10,18,0.06)";
  }
  // Legible brand logos are blurred (playbook §3): regions [x, y, w, h] in image fractions.
  let blurs: React.ReactNode = null;
  if (l.blur && l.size) {
    const [iw, ih] = l.size;
    const s = Math.max(V.W / iw, V.H / ih);
    const dw = iw * s;
    const dh = ih * s;
    const ox = (V.W - dw) * fx;
    const oy = (V.H - dh) * fy;
    blurs = l.blur.map(([x, y, w, h], i) => (
      <div key={i} style={{ position: "absolute", left: ox + x * dw, top: oy + y * dh, width: w * dw, height: h * dh, backdropFilter: "blur(18px)", WebkitBackdropFilter: "blur(18px)", borderRadius: 18 }} />
    ));
  }
  let rope: React.ReactNode = null;
  if (l.rope && l.size) {
    const [iw, ih] = l.size;
    const s = Math.max(V.W / iw, V.H / ih);
    const dw = iw * s;
    const dh = ih * s;
    const ox = (V.W - dw) * fx;
    const oy = (V.H - dh) * fy;
    const pts = l.rope.pts.map(([x, y]) => [ox + x * dw, oy + y * dh]);
    const d = pts.map(([x, y], i) => `${i ? "L" : "M"}${x.toFixed(1)},${y.toFixed(1)}`).join(" ");
    let len = 0;
    for (let i = 1; i < pts.length; i++) len += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
    const k = interpolate(frame, [l.rope.drawAt * fps, (l.rope.drawAt + l.rope.drawDur) * fps], [0, 1], { ...clamp, easing: easeInOut });
    const end = pts[pts.length - 1];
    rope = (
      <svg width={V.W} height={V.H} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
        <path d={d} fill="none" stroke="rgba(4,8,14,0.7)" strokeWidth={14} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={len} strokeDashoffset={len * (1 - k)} />
        <path d={d} fill="none" stroke={C.ice} strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={len} strokeDashoffset={len * (1 - k)} style={{ filter: `drop-shadow(0 0 10px ${C.ice})` }} />
        {k > 0.98 ? <circle cx={end[0]} cy={end[1]} r={13} fill={C.orange} stroke="rgba(4,8,14,0.85)" strokeWidth={4} style={{ filter: `drop-shadow(0 0 14px ${C.orange})` }} /> : null}
      </svg>
    );
  }
  return (
    <AbsoluteFill style={{ backgroundColor: C.ink, overflow: "hidden" }}>
      <AbsoluteFill style={{ scale: String(z), transformOrigin: `${fx * 100}% ${fy * 100}%` }}>
        <Img src={staticFile(l.src)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: `${fx * 100}% ${fy * 100}%`, filter }} />
        {blurs}
        {rope}
      </AbsoluteFill>
      <AbsoluteFill style={{ background: wash }} />
    </AbsoluteFill>
  );
};

export const VInk: React.FC = () => (
  <AbsoluteFill style={{ background: `radial-gradient(120% 70% at 50% 38%, ${C.panel} 0%, ${C.deep} 45%, ${C.ink} 100%)` }}>
    <Spindrift count={36} opacity={0.22} />
  </AbsoluteFill>
);

// Two pictures stacked (top / bottom half), each reframed to its half, with big labels.
const Half: React.FC<{ l: Layer; top: number }> = ({ l, top }) => (
  <div style={{ position: "absolute", left: 0, top, width: V.W, height: V.H / 2, overflow: "hidden" }}>
    <div style={{ position: "absolute", left: 0, top: 0, width: V.W, height: V.H / 2 }}>
      {l.kind === "flow" ? <VFlow l={l} boxH={V.H / 2} /> : l.kind === "media" ? <VMedia l={l} boxH={V.H / 2} /> : null}
    </div>
  </div>
);

export const VStack: React.FC<{ l: Extract<Layer, { kind: "stack" }> }> = ({ l }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const a = interpolate(frame, [0, 0.35 * fps], [0, 1], clamp);
  const b = interpolate(frame, [(l.bAt ?? 0.8) * fps, ((l.bAt ?? 0.8) + 0.35) * fps], [0, 1], clamp);
  const label = (text: string, sub: string, y: number, o: number, color: string) => (
    <div style={{ position: "absolute", left: Z.left, top: y, opacity: o, translate: `${(1 - o) * -40}px 0` }}>
      <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 120, lineHeight: 1, letterSpacing: -3, color, WebkitTextStroke: "12px rgba(4,6,10,0.95)", paintOrder: "stroke fill", textShadow: "0 6px 24px rgba(0,0,0,0.8)" }}>{text}</div>
      <div style={{ marginTop: 10, display: "inline-block", padding: "6px 18px 9px", borderRadius: 12, background: "rgba(6,10,18,0.9)", fontFamily: FONT, fontWeight: 700, fontSize: 38, color: C.white }}>{sub}</div>
    </div>
  );
  return (
    <AbsoluteFill style={{ backgroundColor: C.ink }}>
      <div style={{ position: "absolute", inset: 0, opacity: a }}>
        <Half l={l.a} top={0} />
      </div>
      <div style={{ position: "absolute", inset: 0, opacity: b }}>
        <Half l={l.b} top={V.H / 2} />
      </div>
      <div style={{ position: "absolute", left: 0, top: V.H / 2 - 3, width: V.W * b, height: 6, background: C.orange, boxShadow: `0 0 18px ${C.orange}` }} />
      {label(l.aLabel, l.aSub, 600, a, C.white)}
      {label(l.bLabel, l.bSub, 1296, b, C.orange)}
      {l.a.kind === "flow" ? <ReconChip top={Z.reconY} o={a} /> : null}
      {l.b.kind === "flow" ? <ReconChip top={V.H / 2 + 22} o={b} /> : null}
    </AbsoluteFill>
  );
};

export const ReconChip: React.FC<{ top?: number; o?: number }> = ({ top = Z.reconY, o = 1 }) => (
  <div
    style={{
      position: "absolute",
      left: Z.left,
      top,
      opacity: o,
      display: "flex",
      alignItems: "center",
      gap: 12,
      padding: "6px 18px 8px 14px",
      borderRadius: 12,
      background: "rgba(6,10,18,0.9)",
      fontFamily: FONT,
      fontWeight: 700,
      fontSize: 34,
      color: "rgba(255,255,255,0.96)",
    }}
  >
    <div style={{ width: 6, height: 30, borderRadius: 3, backgroundColor: C.ice }} />
    Reconstruction
  </div>
);

export const LayerView: React.FC<{ l: Layer }> = ({ l }) => {
  switch (l.kind) {
    case "flow":
      return <VFlow l={l} />;
    case "media":
      return <VMedia l={l} />;
    case "photo":
      return <VPhoto l={l} />;
    case "stack":
      return <VStack l={l} />;
    case "ink":
      return <VInk />;
    case "black":
    default:
      return <AbsoluteFill style={{ backgroundColor: "#000" }} />;
  }
};

export const coverFit = coverWindow;
