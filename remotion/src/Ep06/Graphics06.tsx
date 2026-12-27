import React from "react";
import { AbsoluteFill, Easing, interpolate, random } from "remotion";
import { clamp, COLORS, DATA_FONT, DISPLAY_FONT } from "../brand/theme";
import { caps, lerp, useT } from "../Ep05/kit";
import { easeInOut, ramp, reveal, span, TEXT_SHADOW } from "../Ep04/style";

// Episode 06 (Air Florida 90) flat graphics. Times are seconds from the shot's start; the plan passes them from the
// narration timeline. Facts: episodes/06-air-florida-90/research/ntsb_report_notes.md (NTSB AAR-82-8).
// One accent: LIGHT, the warm white of "lights are lives" in the 3D. Green = can still stop. Red only when it is gone.
export const C6 = { light: "#FFE3BC", glow: "rgba(255,205,140,0.55)", ice: COLORS.ice, dim: COLORS.iceDim, slate: COLORS.slate, line: "#6E8299", ground: "#070C14", green: "#8FE3B0", red: COLORS.red, ghost: "#9FD6F2" };

export const soft = "0 2px 10px rgba(0,0,0,0.9), 0 0 34px rgba(4,8,14,0.75)";

// Falling snow over a graphic, so no card is ever still. Three depths.
export const Snow: React.FC<{ n?: number; opacity?: number; wind?: number }> = ({ n = 70, opacity = 0.55, wind = 0.35 }) => {
  const { t } = useT();
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {new Array(n).fill(0).map((_, i) => {
        const d = 0.25 + random(`6d${i}`) * 0.75;
        const v = 90 + d * 210;
        const y = (random(`6y${i}`) * 1140 + t * v) % 1140;
        const x = (((random(`6x${i}`) * 2040 + t * v * wind + Math.sin(t * 1.3 + i) * 14) % 2040) + 2040) % 2040;
        const s = 1.5 + d * 4;
        return <div key={i} style={{ position: "absolute", left: x - 60, top: y - 30, width: s, height: s, borderRadius: s, background: "#EAF1F7", opacity: opacity * d, filter: d > 0.85 ? "blur(1.5px)" : undefined }} />;
      })}
    </AbsoluteFill>
  );
};

export const Night: React.FC<{ children?: React.ReactNode }> = ({ children }) => (
  <AbsoluteFill style={{ background: "radial-gradient(ellipse 100% 90% at 50% 38%, #16243A 0%, #0B1422 46%, #05080E 100%)", overflow: "hidden" }}>
    <Snow n={46} opacity={0.3} />
    {children}
  </AbsoluteFill>
);

// ---------------------------------------------------------------------------
// Overlays on picture
// ---------------------------------------------------------------------------
export const Title06: React.FC<{ text: string; at?: number; hold?: number }> = ({ text, at = 0.25, hold = 1.5 }) => {
  const { t, frame, fps } = useT();
  const o = ramp(frame, fps, at, 0.35) * interpolate(t, [at + hold - 0.25, at + hold], [1, 0], clamp);
  const u = interpolate(t, [at, at + hold], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: o }}>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 62% 40% at 50% 50%, rgba(3,7,13,0.66) 0%, rgba(3,7,13,0) 100%)" }} />
      <div style={{ position: "relative", fontVariantNumeric: "lining-nums", fontFamily: DISPLAY_FONT, fontWeight: 900, fontSize: 210, lineHeight: 1, letterSpacing: lerp(10, 24, u), marginRight: -lerp(10, 24, u), color: "#fff", textShadow: soft, whiteSpace: "nowrap" }}>{text}</div>
    </AbsoluteFill>
  );
};

export const Place06: React.FC<{ place: string; date: string; at?: number }> = ({ place, date, at = 0.15 }) => {
  const { frame, fps } = useT();
  const l = span(frame, fps, at, at + 0.7);
  const o = ramp(frame, fps, at + 0.15, 0.5);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 46% 30% at 24% 69%, rgba(3,7,13,0.78) 0%, rgba(3,7,13,0.5) 45%, rgba(3,7,13,0) 100%)" }} />
      <div style={{ position: "absolute", left: 130, top: 620 }}>
        <div style={{ position: "absolute", left: 0, top: 0, width: 5, height: 262 * l, background: C6.light, boxShadow: `0 0 18px ${C6.glow}` }} />
        <div style={{ marginLeft: 44, fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: 150, lineHeight: 1.05, color: "#fff", textShadow: soft, ...reveal(o) }}>{place}</div>
        <div style={{ marginLeft: 50, marginTop: 24, ...caps(52, C6.light, 9), textShadow: soft, ...reveal(ramp(frame, fps, at + 0.45, 0.5)) }}>{date}</div>
      </div>
    </AbsoluteFill>
  );
};

// Frost closing in from the frame's edge while a minute dial sweeps: "within minutes, their hands stop working".
export const FrostClock: React.FC<{ word?: string; at?: number }> = ({ word = "Minutes", at = 0 }) => {
  const { frame, fps, t, secs } = useT();
  const o = ramp(frame, fps, at, 0.35);
  const u = interpolate(t, [at, secs], [0, 1], { ...clamp, easing: Easing.linear });
  const R = 118;
  const cx = 1490, cy = 770;
  const L = 2 * Math.PI * R;
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: `radial-gradient(ellipse ${lerp(100, 68, u)}% ${lerp(100, 66, u)}% at 46% 56%, rgba(225,238,248,0) 58%, rgba(214,232,246,${lerp(0.0, 0.5, u)}) 100%)` }} />
      <svg viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0 }}>
        {/* frost needles growing inwards from the edges */}
        <g stroke="#EAF5FD" strokeLinecap="round" fill="none">
          {new Array(150).fill(0).map((_, i) => {
            const side = i % 4;
            const p = random(`fp${i}`);
            const len = (60 + random(`fl${i}`) * 250) * easeInOut(Math.max(0, Math.min(1, u * 1.5 - random(`fs${i}`) * 0.5)));
            const a0 = [Math.PI / 2, Math.PI, -Math.PI / 2, 0][side] + (random(`fa${i}`) - 0.5) * 1.5;
            const [x, y] = [[p * 1920, 0], [1920, p * 1080], [p * 1920, 1080], [0, p * 1080]][side];
            const ex = x + Math.cos(a0) * len, ey = y + Math.sin(a0) * len;
            const bits = [0.35, 0.55, 0.75].map((k) => {
              const bx = lerp(x, ex, k), by = lerp(y, ey, k), bl = len * 0.22 * (1 - k * 0.6);
              return `M${bx} ${by}L${bx + Math.cos(a0 + 0.9) * bl} ${by + Math.sin(a0 + 0.9) * bl}M${bx} ${by}L${bx + Math.cos(a0 - 0.9) * bl} ${by + Math.sin(a0 - 0.9) * bl}`;
            });
            return <path key={i} d={`M${x} ${y}L${ex} ${ey}${bits.join("")}`} strokeWidth={1 + random(`fw${i}`) * 1.8} opacity={0.22 + random(`fo${i}`) * 0.4} />;
          })}
        </g>
        <g opacity={o}>
          <circle cx={cx} cy={cy} r={R + 34} fill="rgba(4,9,16,0.62)" />
          {new Array(60).fill(0).map((_, i) => {
            const a = (i / 60) * 2 * Math.PI - Math.PI / 2;
            const big = i % 5 === 0;
            return <line key={i} x1={cx + Math.cos(a) * (R - (big ? 20 : 10))} y1={cy + Math.sin(a) * (R - (big ? 20 : 10))} x2={cx + Math.cos(a) * R} y2={cy + Math.sin(a) * R} stroke={C6.ice} strokeWidth={big ? 5 : 2} opacity={0.75} />;
          })}
          <circle cx={cx} cy={cy} r={R + 14} fill="none" stroke={C6.light} strokeWidth={8} strokeDasharray={`${L * 1.12 * u} 9999`} transform={`rotate(-90 ${cx} ${cy})`} />
          <line x1={cx} y1={cy} x2={cx + Math.cos(u * 2 * Math.PI * 1.0 - Math.PI / 2) * (R - 26)} y2={cy + Math.sin(u * 2 * Math.PI - Math.PI / 2) * (R - 26)} stroke={C6.light} strokeWidth={6} strokeLinecap="round" />
          <circle cx={cx} cy={cy} r={9} fill={C6.light} />
        </g>
      </svg>
      <div style={{ position: "absolute", left: cx - 300, width: 600, top: cy + R + 48, textAlign: "center", ...caps(50, "#fff", 10), textShadow: soft, ...reveal(ramp(frame, fps, at + 0.2, 0.4)) }}>{word}</div>
    </AbsoluteFill>
  );
};

// One big number or phrase over picture. side: which third it sits in.
export const Big06: React.FC<{ text: string; sub?: string; at?: number; color?: string; side?: "left" | "right" | "center"; y?: number; size?: number }> = ({ text, sub, at = 0.2, color = "#fff", side = "left", y = 150, size = 170 }) => {
  const { frame, fps } = useT();
  const pos: React.CSSProperties = side === "center" ? { left: 0, right: 0, textAlign: "center" } : side === "left" ? { left: 130, textAlign: "left" } : { right: 130, textAlign: "right" };
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: `linear-gradient(180deg, rgba(3,7,13,${y < 500 ? 0.62 : 0}) 0%, rgba(3,7,13,0) 48%, rgba(3,7,13,${y < 500 ? 0 : 0.62}) 100%)` }} />
      <div style={{ position: "absolute", top: y, ...pos }}>
        <div style={{ fontFamily: DATA_FONT, fontWeight: 800, fontSize: size, lineHeight: 1, letterSpacing: -2, color: "#fff", textShadow: soft, fontVariantNumeric: "tabular-nums", ...reveal(ramp(frame, fps, at, 0.4)) }}>{text}</div>
        {sub ? <div style={{ ...caps(54, color, 6), marginTop: 20, textShadow: soft, ...reveal(ramp(frame, fps, at + 0.3, 0.4)) }}>{sub}</div> : null}
      </div>
    </AbsoluteFill>
  );
};

// A ring drawn round a spot of the picture.
export const Circle06: React.FC<{ x: number; y: number; r: number; at?: number; text?: string; tx?: number; ty?: number }> = ({ x, y, r, at = 0.4, text, tx = 0, ty = 0 }) => {
  const { frame, fps } = useT();
  const u = span(frame, fps, at, at + 0.6);
  const L = 2 * Math.PI * r;
  return (
    <AbsoluteFill>
      <svg viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0, filter: `drop-shadow(0 0 12px ${C6.glow})` }}>
        <circle cx={x} cy={y} r={r} fill="none" stroke={C6.light} strokeWidth={7} strokeDasharray={`${L * u} ${L}`} transform={`rotate(-60 ${x} ${y})`} strokeLinecap="round" />
      </svg>
      {text ? <div style={{ position: "absolute", left: tx, top: ty, fontFamily: DATA_FONT, fontWeight: 800, fontSize: 150, lineHeight: 1, color: "#fff", textShadow: soft, ...reveal(ramp(frame, fps, at + 0.35, 0.4)) }}>{text}</div> : null}
    </AbsoluteFill>
  );
};

// Nine seconds go by: nine ticks fill, one per count, whatever the shot's length.
export const NineTicks: React.FC<{ to?: number }> = ({ to }) => {
  const { t, secs } = useT();
  const end = to ?? secs - 0.3;
  const k = (t / end) * 9;
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(3,7,13,0.66) 0%, rgba(3,7,13,0) 36%)" }} />
      <div style={{ position: "absolute", top: 120, left: 0, right: 0, display: "flex", justifyContent: "center", gap: 34 }}>
        {new Array(9).fill(0).map((_, i) => {
          const o = Math.max(0, Math.min(1, (k - i) * 3));
          const pop = k > i ? 1 + 0.5 * Math.max(0, 1 - (k - i) * 1.6) : 1;
          return <div key={i} style={{ width: 26, height: 110, borderRadius: 13, background: o > 0 ? C6.light : "rgba(234,241,247,0.22)", opacity: o > 0 ? 0.35 + 0.65 * o : 1, boxShadow: o > 0 ? `0 0 ${26 * o}px ${C6.glow}` : undefined, transform: `scaleY(${pop})` }} />;
        })}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// The transcript. Official words only, set as type, never dressed as a recording.
// Along the bottom runs the take-off itself: one tick a second, a light where he spoke up.
// ---------------------------------------------------------------------------
export type Said = { who: "FO" | "CA"; time: string; text: string; at: number; old?: boolean };
const WHO = { FO: "First officer", CA: "Captain" };
const secOf = (s: string) => {
  const [h, m, x] = s.split(":").map(Number);
  return h * 3600 + m * 60 + x;
};
const T0 = secOf("15:59:58");
const T1 = secOf("16:00:33");

export const TakeoffStrip: React.FC<{ from: string; to: string; marks: { time: string; at: number }[]; o?: number }> = ({ from, to, marks, o = 1 }) => {
  const { t, secs } = useT();
  const X = (s: number) => 170 + ((s - T0) / (T1 - T0)) * 1580;
  const now = lerp(secOf(from), secOf(to), Math.min(1, t / secs));
  const y = 930;
  return (
    <svg viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0, opacity: o }}>
      <defs>
        <radialGradient id="g6"><stop offset="0" stopColor="#FFE9CC" stopOpacity="0.95" /><stop offset="0.25" stopColor="#FFD9A3" stopOpacity="0.5" /><stop offset="1" stopColor="#FFD9A3" stopOpacity="0" /></radialGradient>
      </defs>
      <line x1={X(T0)} x2={X(T1)} y1={y} y2={y} stroke={C6.line} strokeWidth={3} opacity={0.55} />
      <line x1={X(T0)} x2={X(now)} y1={y} y2={y} stroke={C6.ice} strokeWidth={5} />
      {new Array(T1 - T0 + 1).fill(0).map((_, i) => (
        <line key={i} x1={X(T0 + i)} x2={X(T0 + i)} y1={y - (i % 5 === 2 ? 20 : 11)} y2={y} stroke={T0 + i <= now ? C6.ice : C6.line} strokeWidth={3} opacity={T0 + i <= now ? 0.9 : 0.5} />
      ))}
      {marks.map((m) => {
        const u = interpolate(t, [m.at, m.at + 0.35], [0, 1], clamp);
        if (u <= 0) return null;
        const x = X(secOf(m.time));
        return (
          <g key={m.time}>
            <circle cx={x} cy={y} r={54 * u * (1 + 0.08 * Math.sin(t * 3 + x))} fill="url(#g6)" />
            <circle cx={x} cy={y} r={12 * u} fill="#FFF3E0" />
          </g>
        );
      })}
      {/* the jet, seen from above, on its second */}
      <g transform={`translate(${X(now)} ${y + 46}) rotate(90) scale(0.42)`} fill={C6.ice}>
        <path d={JET} />
      </g>
    </svg>
  );
};

// A plain twin-jet from above, nose up, about 100 units long. No livery.
const JET = "M0 -52 C5 -46 7 -38 7 -28 L7 -8 L50 16 L50 23 L7 12 L6 34 L20 45 L20 50 L0 46 L-20 50 L-20 45 L-6 34 L-7 12 L-50 23 L-50 16 L-7 -8 L-7 -28 C-7 -38 -5 -46 0 -52 Z";

export const Transcript06: React.FC<{ said: Said[]; from: string; to: string; marks?: { time: string; at: number }[]; size?: number; strip?: boolean; quiet?: boolean; source?: boolean; shift?: number }> = ({ said, from, to, marks = [], size = 118, strip = true, source = false, quiet = false, shift = 0 }) => {
  const { t, frame, fps, secs } = useT();
  const drift = interpolate(t, [0, secs], [0, -14], clamp);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: quiet ? "rgba(3,6,11,0.9)" : "linear-gradient(180deg, rgba(3,6,11,0.72) 0%, rgba(3,6,11,0.6) 55%, rgba(3,6,11,0.86) 100%)" }} />
      <div style={{ position: "absolute", left: 170, right: 170, top: 0, height: strip ? 860 : 1080, display: "flex", flexDirection: "column", justifyContent: "center", gap: 52, transform: `translateY(${drift + shift}px)` }}>
        {said.map((s, i) => {
          const o = s.old ? 1 : ramp(frame, fps, s.at, 0.28);
          const next = said[i + 1];
          const fade = next && !next.old ? interpolate(t, [next.at, next.at + 0.4], [1, 0.42], clamp) : s.old ? 0.4 : 1;
          const right = s.who === "CA";
          const words = s.text.replace(/'/g, "\u2019").split(" ");
          return (
            <div key={i} style={{ textAlign: right ? "right" : "left", opacity: o * fade }}>
              <div style={{ ...caps(34, right ? C6.dim : C6.light, 5), textShadow: TEXT_SHADOW }}>
                {WHO[s.who]}
                <span style={{ color: C6.slate, marginLeft: 26, letterSpacing: 2 }}>{s.time}</span>
              </div>
              <div style={{ marginTop: 12, fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: s.old ? size * 0.62 : size, lineHeight: 1.1, color: "#fff", textShadow: soft }}>
                {words.map((w, k) => {
                  const wo = s.old ? 1 : ramp(frame, fps, s.at + k * 0.11, 0.25);
                  return <span key={k} style={{ display: "inline-block", marginRight: "0.25em", ...reveal(wo, 10, 6) }}>{(k === 0 ? "“" : "") + w + (k === words.length - 1 ? "”" : "")}</span>;
                })}
              </div>
            </div>
          );
        })}
      </div>
      {strip ? <TakeoffStrip from={from} to={to} marks={marks} /> : null}
      {source ? <div style={{ position: "absolute", left: 172, bottom: 150, ...caps(32, C6.slate, 4), opacity: ramp(frame, fps, 0.5, 0.5) }}>Official cockpit transcript</div> : null}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// The cockpit from above: two seats. Captain on the left, first officer on the right.
// ---------------------------------------------------------------------------
export const Seat: React.FC<{ x: number; lit: number }> = ({ x, lit }) => (
  <g transform={`translate(${x} 640)`}>
    <ellipse cx={0} cy={20} rx={250} ry={230} fill="url(#seatglow)" opacity={lit} />
    <rect x={-88} y={-60} width={176} height={150} rx={34} fill={lit > 0.5 ? "#3A3F4A" : "#1C2735"} stroke={C6.ice} strokeWidth={5} />
    <rect x={-98} y={76} width={196} height={58} rx={26} fill={lit > 0.5 ? "#4A4C55" : "#243142"} stroke={C6.ice} strokeWidth={5} />
    <rect x={-122} y={-34} width={26} height={104} rx={13} fill="#1C2735" stroke={C6.ice} strokeWidth={4} />
    <rect x={96} y={-34} width={26} height={104} rx={13} fill="#1C2735" stroke={C6.ice} strokeWidth={4} />
    <path d="M-66 46 C-70 6 -40 -8 0 -8 C40 -8 70 6 66 46 C40 62 -40 62 -66 46 Z M-62 26 C-74 -10 -62 -48 -44 -84 L-26 -78 C-40 -46 -44 -18 -34 6 Z M62 26 L34 6 C44 -18 40 -46 26 -78 L44 -84 C62 -48 74 -10 62 26 Z" fill={lit > 0.5 ? "#C9A988" : "#4A5B70"} />
    <circle cx={0} cy={26} r={33} fill="#FFF3E0" opacity={0.2 + lit * 0.8} style={{ filter: lit > 0.3 ? `drop-shadow(0 0 ${26 * lit}px #FFD9A3)` : undefined }} />
    {/* control wheel */}
    <path d="M-52 -122 q0 34 34 34 h36 q34 0 34 -34 M0 -88 V-128" fill="none" stroke={C6.ice} strokeWidth={9} strokeLinecap="round" />
  </g>
);

export const TwoSeats: React.FC<{ foAt: number; caAt: number; close?: boolean; start?: number }> = ({ foAt, caAt, close = false, start = 0 }) => {
  const { t, frame, fps, secs } = useT();
  const T = t + start;
  const fo = interpolate(T, [foAt, foAt + 0.4], [0, 1], clamp);
  const ca = interpolate(T, [caAt, caAt + 0.4], [0, 1], clamp);
  const u = interpolate(t, [0, secs], [0, 1], clamp);
  const z = close ? lerp(1.42, 1.5, u) : lerp(1.0, 1.07, u);
  const dx = close ? lerp(330, 300, u) : 0;
  const names = (x: number, a: string, b: string, o: number) => (
    <div style={{ position: "absolute", left: x - 400, width: 800, top: 812, textAlign: "center", ...reveal(o, 12, 6) }}>
      <div style={{ ...caps(34, C6.light, 5) }}>{a}</div>
      <div style={{ fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: 60, color: "#fff", marginTop: 6, textShadow: soft }}>{b}</div>
    </div>
  );
  return (
    <Night>
      <AbsoluteFill style={{ transform: `translate(${dx}px, ${close ? -170 : -24}px) scale(${z})`, transformOrigin: "50% 62%" }}>
        <svg viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0 }}>
          <defs>
            <radialGradient id="seatglow"><stop offset="0" stopColor="#FFD9A3" stopOpacity="0.5" /><stop offset="1" stopColor="#FFD9A3" stopOpacity="0" /></radialGradient>
            <linearGradient id="shell" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#1B2A3E" /><stop offset="1" stopColor="#0E1826" /></linearGradient>
          </defs>
          {/* nose of the jet, seen from above */}
          <path d="M960 70 C1180 78 1340 210 1410 420 C1450 540 1462 700 1462 1120 L458 1120 C458 700 470 540 510 420 C580 210 740 78 960 70 Z" fill="url(#shell)" stroke={C6.line} strokeWidth={6} />
          {/* window panes */}
          {["M948 250 L948 330 L742 356 L690 304 Q800 256 948 250 Z", "M972 250 L972 330 L1178 356 L1230 304 Q1120 256 972 250 Z", "M668 318 L722 374 L650 470 L584 436 Q614 366 668 318 Z", "M1252 318 L1198 374 L1270 470 L1336 436 Q1306 366 1252 318 Z"].map((d) => (
            <path key={d} d={d} fill="#6F8CA8" opacity={0.42} stroke={C6.ice} strokeWidth={4} />
          ))}
          {/* instrument panel and its small lit dials */}
          <path d="M690 420 Q960 372 1230 420 L1238 462 Q960 418 682 462 Z" fill="#0A121D" stroke={C6.line} strokeWidth={4} />
          {new Array(13).fill(0).map((_, i) => (
            <circle key={i} cx={726 + i * 39} cy={440 - Math.sin((i / 12) * Math.PI) * 30} r={i === 6 ? 13 : 9} fill={i === 6 ? C6.light : "#39506B"} opacity={i === 6 ? 0.75 + 0.25 * Math.sin(T * 4) : 0.9} />
          ))}
          <rect x={914} y={478} width={92} height={330} rx={20} fill="#0A121D" stroke={C6.line} strokeWidth={4} />
          <rect x={934} y={526} width={16} height={92} rx={8} fill={C6.ice} opacity={0.8} />
          <rect x={970} y={526} width={16} height={92} rx={8} fill={C6.ice} opacity={0.8} />
          <Seat x={750} lit={ca} />
          <Seat x={1170} lit={fo} />
        </svg>
        {names(750, "Captain", "Larry Wheaton", start > 0 ? ca : ramp(frame, fps, caAt + 0.1, 0.4))}
        {names(1170, "First officer", "Roger Pettit", start > 0 ? 1 : ramp(frame, fps, foAt + 0.1, 0.4))}
      </AbsoluteFill>
    </Night>
  );
};

// ---------------------------------------------------------------------------
// Two take-offs side by side: a normal one, and this one. NTSB pp. 46, 81: about 3,500 ft normally, nearly 5,400 ft.
// The picture is the gap; the only words are what each lane is.
// ---------------------------------------------------------------------------
export const SpeedGap: React.FC = () => {
  const { t, frame, fps, secs } = useT();
  const u = interpolate(t, [0, secs], [0.12, 1], clamp);
  const a = 1500 * u ** 1.55;
  const b = 1500 * 0.52 * u ** 1.55;
  const lane = (y: number, x: number, color: string, name: string, ghost: boolean) => (
    <g>
      <rect x={-20} y={y - 120} width={1960} height={240} fill="#1A222D" />
      <line x1={-20} x2={1940} y1={y - 120} y2={y - 120} stroke="#DCE6F0" strokeWidth={4} opacity={0.5} />
      <line x1={-20} x2={1940} y1={y + 120} y2={y + 120} stroke="#DCE6F0" strokeWidth={4} opacity={0.5} />
      <line x1={0} x2={1920} y1={y} y2={y} stroke="#DCE6F0" strokeWidth={8} strokeDasharray="90 70" opacity={0.28} />
      <rect x={0} y={y - 24} width={200 + x} height={48} fill={`url(#${ghost ? "tg" : "tr"})`} />
      <g transform={`translate(${250 + x} ${y}) rotate(90) scale(2.05)`} fill={ghost ? "rgba(159,214,242,0.35)" : "#E4EAF0"} stroke={color} strokeWidth={1.6}>
        <path d={JET} />
      </g>
      <text x={110} y={y - 146} fontFamily={DATA_FONT} fontWeight={600} fontSize={42} letterSpacing={5} fill={color}>{name}</text>
    </g>
  );
  const gx0 = 250 + b, gx1 = 250 + a;
  const o = ramp(frame, fps, 0.7, 0.4);
  return (
    <AbsoluteFill style={{ background: "linear-gradient(180deg, #A9B6C2 0%, #76869A 100%)", overflow: "hidden" }}>
      <AbsoluteFill style={{ background: "rgba(7,13,22,0.72)" }} />
      <svg viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0 }}>
        <defs>
          <linearGradient id="tg"><stop offset="0" stopColor="#9FD6F2" stopOpacity="0" /><stop offset="1" stopColor="#9FD6F2" stopOpacity="0.55" /></linearGradient>
          <linearGradient id="tr"><stop offset="0" stopColor="#fff" stopOpacity="0" /><stop offset="1" stopColor="#fff" stopOpacity="0.4" /></linearGradient>
        </defs>
        {lane(330, a, C6.ghost, "WHERE IT SHOULD BE", true)}
        {lane(760, b, "#FFFFFF", "WHERE IT IS", false)}
        <g opacity={o} stroke={C6.light} strokeWidth={6} fill="none">
          <line x1={gx1} x2={gx1} y1={452} y2={640} strokeDasharray="14 12" />
          <line x1={gx0} x2={gx0} y1={520} y2={640} strokeDasharray="14 12" />
          <line x1={gx0 + 8} x2={gx1 - 8} y1={545} y2={545} />
          <path d={`M${gx0 + 34} 525 L${gx0 + 8} 545 L${gx0 + 34} 565 M${gx1 - 34} 525 L${gx1 - 8} 545 L${gx1 - 34} 565`} />
        </g>
      </svg>
      <Snow n={90} opacity={0.6} wind={-2.2} />
    </AbsoluteFill>
  );
};
