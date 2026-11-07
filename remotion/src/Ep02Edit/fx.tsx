import React from "react";
import { AbsoluteFill, Img, interpolate, random, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Grain, Kicker, NightSky, Spindrift, Vignette } from "../brand/Atmosphere";
import { clamp, DATA_FONT, DISPLAY_ITALIC, SAFE } from "../brand/theme";
import { E2 } from "../Ep02/style";
import type { Leak, Signal } from "./types";

// ---------------------------------------------------------------------------
// Radio signal drop (creator idea, 6 Nov 2026): after her first WEF clip the picture
// breaks up like a radio link failing: horizontal tearing, a colour split, scan lines,
// a static burst and a short black drop-out, synced to the sound team's static burst.
// The motif returns sparingly (summit-day start, "Anup is unconscious", the search radio).
// It is applied to the whole programme picture for a few frames, so it tears whatever
// is on screen. Deterministic per frame (seeded), so chunked renders match.
// ---------------------------------------------------------------------------
const activeSignal = (signals: Signal[], t: number) => signals.find((s) => t >= s.at && t < s.at + s.dur);

export const signalState = (signals: Signal[], frame: number, fps: number) => {
  const t = frame / fps;
  const s = activeSignal(signals, t);
  if (!s) return null;
  const k = Math.round((t - s.at) * fps);
  const p = (t - s.at) / s.dur;
  const r = random(`sig-${s.seed}-${k}`);
  const r2 = random(`sig2-${s.seed}-${k}`);
  // Envelope: quick attack, ragged middle, short tail. Frames alternate hard/soft.
  const env = interpolate(p, [0, 0.12, 0.7, 1], [0.35, 1, 0.85, 0.25], clamp);
  const e = s.strength * env * (0.55 + 0.45 * r);
  const blackFrom = s.black ? 1 - s.black / s.dur : 2;
  const black = p >= blackFrom || (s.strength >= 0.9 && k % 7 === 5);
  return { s, k, p, r, r2, e, black };
};

export const SignalLayer: React.FC<{ signals: Signal[]; children: React.ReactNode }> = ({ signals, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const st = signalState(signals, frame, fps);
  if (!st) return <AbsoluteFill>{children}</AbsoluteFill>;
  const { e, r, r2, k } = st;
  const id = `sd-${frame}`;
  const scale = e * (40 + 140 * r);
  const split = e * (4 + 12 * r2);
  const roll = r > 0.78 ? (r - 0.78) * 420 * e : 0;
  const bright = 1 + (r2 - 0.5) * 0.5 * e;
  const freqY = 0.012 + 0.05 * r2;
  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#000" }}>
      <svg width={0} height={0} style={{ position: "absolute" }}>
        <defs>
          <filter id={id} x="-10%" y="-10%" width="120%" height="120%" colorInterpolationFilters="sRGB">
            <feTurbulence type="fractalNoise" baseFrequency={`0.0004 ${freqY.toFixed(4)}`} numOctaves={1} seed={(st.s.seed * 97 + k) % 1000} result="n" />
            <feComponentTransfer in="n" result="q">
              <feFuncR type="discrete" tableValues="0.5 0.5 0.15 0.5 0.85 0.5 0.5 0.3 0.5 0.7" />
            </feComponentTransfer>
            <feColorMatrix in="q" type="matrix" values="1 0 0 0 0  0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0 1" result="map" />
            <feDisplacementMap in="SourceGraphic" in2="map" scale={scale} xChannelSelector="R" yChannelSelector="G" result="d" />
            <feColorMatrix in="d" type="matrix" values="1 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1 0" result="red" />
            <feOffset in="red" dx={split} dy={0} result="redS" />
            <feColorMatrix in="d" type="matrix" values="0 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 1 0" result="gb" />
            <feOffset in="gb" dx={-split * 0.5} dy={0} result="gbS" />
            <feBlend in="redS" in2="gbS" mode="screen" />
          </filter>
        </defs>
      </svg>
      <AbsoluteFill style={{ filter: `url(#${id}) brightness(${bright.toFixed(3)}) contrast(${(1 + 0.25 * e).toFixed(3)})`, translate: `0px ${roll.toFixed(1)}px` }}>
        {children}
      </AbsoluteFill>
      {st.black ? <AbsoluteFill style={{ backgroundColor: "#020304" }} /> : null}
      <StaticBurst e={st.black ? Math.max(0.45, e) : e} seed={st.s.seed} k={k} />
    </AbsoluteFill>
  );
};

const StaticBurst: React.FC<{ e: number; seed: number; k: number }> = ({ e, seed, k }) => {
  const bars = new Array(5).fill(0).map((_, i) => ({
    y: random(`bar-y-${seed}-${k}-${i}`) * 1080,
    h: 2 + random(`bar-h-${seed}-${k}-${i}`) * 26,
    o: random(`bar-o-${seed}-${k}-${i}`),
  }));
  const tile = k % 4;
  const dx = Math.floor(random(`st-x-${seed}-${k}`) * 60);
  const dy = Math.floor(random(`st-y-${seed}-${k}`) * 40);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {/* scan lines */}
      <AbsoluteFill
        style={{
          backgroundImage: "repeating-linear-gradient(0deg, rgba(0,0,0,0.55) 0px, rgba(0,0,0,0.55) 2px, rgba(0,0,0,0) 2px, rgba(0,0,0,0) 4px)",
          opacity: Math.min(1, e * 0.9),
        }}
      />
      {/* static: the grain tiles, hard and bright */}
      <AbsoluteFill style={{ mixBlendMode: "screen", opacity: Math.min(0.75, e * 0.6), filter: "grayscale(1) contrast(2.2) brightness(1.1)", overflow: "hidden" }}>
        <Img src={staticFile(`brand/grain-${tile}.png`)} style={{ position: "absolute", left: -dx, top: -dy, width: 2000, height: 1130 }} />
      </AbsoluteFill>
      {/* torn noise bars */}
      {bars.map((b, i) =>
        b.o < 0.35 + 0.4 * e ? (
          <div
            key={i}
            style={{
              position: "absolute",
              left: 0,
              right: 0,
              top: b.y,
              height: b.h,
              background: `linear-gradient(90deg, rgba(220,230,240,${0.05 + 0.35 * e}), rgba(160,175,190,${0.25 * e}) 40%, rgba(230,235,240,${0.08 + 0.3 * e}))`,
              mixBlendMode: "screen",
            }}
          />
        ) : null,
      )}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Light leaks: soft coloured light sweeping in from one edge (screen blend), only at a
// few chosen moments (title sting, the split-map reveal, the dusk ending). Ice by default:
// the one warm accent of the style belongs to her decisions and the last light.
// ---------------------------------------------------------------------------
export const LeakLayer: React.FC<{ leaks: Leak[] }> = ({ leaks }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  return (
    <>
      {leaks.map((l, i) => {
        if (t < l.at || t > l.at + l.dur) return null;
        const p = (t - l.at) / l.dur;
        const a = Math.sin(Math.PI * p) * l.strength;
        const x = l.side === "left" ? interpolate(p, [0, 1], [-10, 35]) : interpolate(p, [0, 1], [110, 65]);
        const c = l.color === "warm" ? "255,170,95" : "150,200,240";
        const c2 = l.color === "warm" ? "255,120,60" : "110,170,230";
        return (
          <AbsoluteFill key={i} style={{ pointerEvents: "none", mixBlendMode: "screen", opacity: a }}>
            <AbsoluteFill style={{ background: `radial-gradient(ellipse 45% 85% at ${x}% 45%, rgba(${c},0.55) 0%, rgba(${c2},0.18) 45%, rgba(0,0,0,0) 75%)` }} />
            <AbsoluteFill style={{ background: `radial-gradient(ellipse 20% 50% at ${x + (l.side === "left" ? 12 : -12)}% 60%, rgba(${c},0.35) 0%, rgba(0,0,0,0) 70%)` }} />
          </AbsoluteFill>
        );
      })}
    </>
  );
};

// ---------------------------------------------------------------------------
// WEF archive look (creator direction 6 Nov): black and white, subtle film grain, a
// faint gate weave and flicker. Full frame (no crop of the 16:9 talk).
// ---------------------------------------------------------------------------
export const ArchiveLook: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const frame = useCurrentFrame();
  const k = Math.floor(frame / 2);
  const wx = (random(`aw-x-${k}`) - 0.5) * 1.6;
  const wy = (random(`aw-y-${k}`) - 0.5) * 1.2;
  const flick = 0.93 + random(`af-${frame}`) * 0.04;
  return (
    <AbsoluteFill style={{ backgroundColor: "#050607", overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `translate(${wx}px, ${wy}px) scale(1.012)`, filter: `grayscale(1) contrast(1.16) brightness(${flick.toFixed(3)})` }}>
        {children}
      </AbsoluteFill>
      <Grain opacity={0.17} force />
      <Vignette strength={0.6} force />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// AI clip look: modern 2022 grade (clean, cold, light grain) and an optional slow
// hand-held float so locked-off Veo plates feel filmed. Not episode 01's 1990s FilmLook.
// ---------------------------------------------------------------------------
export const AiLook: React.FC<{ float?: number; children: React.ReactNode }> = ({ float = 0, children }) => {
  const frame = useCurrentFrame();
  const fx = float * (Math.sin(frame / 37) * 0.6 + Math.sin(frame / 13.3) * 0.25);
  const fy = float * (Math.cos(frame / 41) * 0.5 + Math.sin(frame / 17.1) * 0.2);
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `translate(${fx.toFixed(2)}px, ${fy.toFixed(2)}px) scale(${float ? 1.03 : 1})`, filter: "saturate(0.86) contrast(1.06) brightness(0.97)" }}>
        {children}
      </AbsoluteFill>
      <AbsoluteFill style={{ backgroundColor: "rgba(20,40,70,0.08)", mixBlendMode: "color" }} />
      <Grain opacity={0.06} force />
      <Vignette strength={0.35} force />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Placeholder card for media that does not exist yet (AI clip, real media being
// sourced, creator footage still to film). Says what goes here; never looks final.
// ---------------------------------------------------------------------------
const PH_KICK: Record<string, { label: string; color: string; tint: string }> = {
  ai: { label: "AI clip", color: E2.mist, tint: "#0D1626" },
  real: { label: "Real media · being sourced", color: E2.ice, tint: "#0E1A22" },
  creator: { label: "Creator footage · to film", color: E2.orangeSoft, tint: "#1A140E" },
};

export const Placeholder: React.FC<{ kind: "ai" | "real" | "creator"; tag: string; desc: string }> = ({ kind, tag, desc }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const o = interpolate(frame, [0, 0.5 * fps], [0.6, 1], clamp);
  const k = PH_KICK[kind];
  return (
    <AbsoluteFill>
      <NightSky tint={k.tint} />
      <Spindrift count={40} opacity={0.3} wind={0.7} />
      <div style={{ position: "absolute", left: 140, right: 140, top: 140, bottom: 140, border: `1px dashed ${k.color}44`, borderRadius: 4 }} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 640, opacity: o }}>
        <div style={{ textAlign: "center", maxWidth: 1400 }}>
          <Kicker text={`${k.label} · ${tag}`} color={k.color} style={{ fontSize: 26, letterSpacing: 8 }} />
          <div style={{ marginTop: 16, fontFamily: DISPLAY_ITALIC, fontStyle: "italic", fontSize: 36, lineHeight: 1.3, color: "rgba(201,213,225,0.75)" }}>{desc}</div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// Small tag over a real underlay (7 Nov 2026): the placeholder reads as an intentional shot, so
// the creator can judge pacing; it still says what will replace it. Bottom-right: the caption, lower thirds and time tags sit left, the altimeter top-right.
const TAG_LABEL: Record<string, string> = { ai: "AI clip to come", real: "Real media being sourced", creator: "Creator footage to come" };
export const PlaceholderTag: React.FC<{ kind: "ai" | "real" | "creator"; tag: string; desc: string }> = ({ kind, tag, desc }) => {
  const k = PH_KICK[kind];
  return (
    <div style={{ position: "absolute", right: SAFE.x + 20, bottom: SAFE.y - 10, maxWidth: 620, textAlign: "right", background: "rgba(6,10,18,0.66)", padding: "10px 16px 12px", borderRadius: 4, borderRight: `3px solid ${k.color}` }}>
      <div style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: 22, letterSpacing: 3, textTransform: "uppercase", color: k.color }}>
        {TAG_LABEL[kind]} · {tag}
      </div>
      <div style={{ marginTop: 4, fontFamily: DISPLAY_ITALIC, fontStyle: "italic", fontSize: 22, lineHeight: 1.25, color: "rgba(214,224,234,0.85)" }}>{desc}</div>
    </div>
  );
};

// ---------------------------------------------------------------------------
// Near-black "mono" ground with slow falling snow: the fall gets almost nothing on screen.
// ---------------------------------------------------------------------------
export const MonoDrift: React.FC<{ snow?: boolean }> = ({ snow = true }) => (
  <AbsoluteFill style={{ background: `radial-gradient(ellipse 120% 100% at 50% 30%, #0E1217 0%, ${E2.monoBg} 70%)` }}>
    {snow ? <Spindrift count={26} opacity={0.22} wind={0.35} /> : null}
  </AbsoluteFill>
);

// Thin animated line on a photo (the fixed rope reaching the true summit).
export const RopeLine: React.FC<{ points: [number, number][]; at: number; secs: number }> = ({ points, at, secs }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const k = interpolate(frame / fps, [at, at + secs], [0, 1], { ...clamp, easing: (x) => 1 - Math.pow(1 - x, 3) });
  const pts = points.map(([x, y]) => [(x / 100) * 1920, (y / 100) * 1080]);
  let len = 0;
  for (let i = 1; i < pts.length; i++) len += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
  const d = pts.map((p, i) => `${i ? "L" : "M"} ${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(" ");
  const head = (() => {
    let left = len * k;
    for (let i = 1; i < pts.length; i++) {
      const seg = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
      if (left <= seg) {
        const f = seg ? left / seg : 0;
        return [pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f];
      }
      left -= seg;
    }
    return pts[pts.length - 1];
  })();
  return (
    <svg width={1920} height={1080} style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <path d={d} fill="none" stroke={E2.ice} strokeOpacity={0.35} strokeWidth={9} strokeDasharray={`${len * k} ${len}`} style={{ filter: "blur(4px)" }} />
      <path d={d} fill="none" stroke={E2.ice} strokeWidth={3.5} strokeDasharray={`${len * k} ${len}`} strokeLinecap="round" />
      {k > 0 ? <circle cx={head[0]} cy={head[1]} r={7} fill={k >= 1 ? E2.orange : E2.ice} /> : null}
    </svg>
  );
};

// Honest caption, bottom-left (place / "Illustrative footage" / "Reconstruction").
export const Caption: React.FC<{ text: string }> = ({ text }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const o = interpolate(frame, [0.2 * fps, 0.7 * fps, durationInFrames - 0.3 * fps, durationInFrames], [0, 1, 1, 0], clamp);
  return (
    <div style={{ position: "absolute", left: SAFE.x + 40, bottom: SAFE.y, display: "flex", alignItems: "center", gap: 16, opacity: o }}>
      <div style={{ width: 28, height: 2, backgroundColor: E2.mist, opacity: 0.85 }} />
      <div style={{ fontFamily: DATA_FONT, fontSize: 30, letterSpacing: 0.6, color: E2.mist, textShadow: "0 1px 3px rgba(0,0,0,0.9), 0 0 18px rgba(6,10,18,0.85)" }}>{text}</div>
    </div>
  );
};

// ---------------------------------------------------------------------------
// PRIVATE REVIEW CUT only (Ep02-Episode-Review): the watermark on every frame (drawn above the dips, so even black
// frames carry it) and a corner tag on each borrowed item. Never in the publishable composition.
// ---------------------------------------------------------------------------
export const ReviewWatermark: React.FC = () => (
  <AbsoluteFill style={{ pointerEvents: "none" }}>
    <div
      style={{
        position: "absolute",
        top: 26,
        left: "50%",
        transform: "translateX(-50%)",
        fontFamily: "Inter, sans-serif",
        fontWeight: 800,
        fontSize: 36,
        letterSpacing: 5,
        color: "#FFFFFF",
        background: "rgba(190,20,20,0.82)",
        padding: "8px 20px",
        borderRadius: 4,
        whiteSpace: "nowrap",
      }}
    >
      REVIEW ONLY · NOT FOR UPLOAD
    </div>
  </AbsoluteFill>
);

export const ReviewTag: React.FC<{ text: string }> = ({ text }) => {
  const ok = / OK/.test(text) && !/Ask/.test(text);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          top: 26,
          left: 30,
          maxWidth: 760,
          fontFamily: "Inter, sans-serif",
          fontWeight: 700,
          fontSize: 32,
          lineHeight: 1.25,
          color: ok ? "#BFE8C8" : "#111",
          background: ok ? "rgba(10,40,20,0.78)" : "rgba(255,200,40,0.94)",
          padding: "6px 14px",
          borderRadius: 4,
        }}
      >
        {text}
      </div>
    </AbsoluteFill>
  );
};
