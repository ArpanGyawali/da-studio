import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { DATA_FONT } from "../brand/theme";
import { Pill, RIDGE_SRC } from "../Thumbs/ThumbsEp02";
import { stroke } from "./cards";
import { C, V } from "./layout";

// The hook-question pill (same style as thumbnail D's "WHAT CHANGED?").
export const QPill: React.FC<{ text: string; style: React.CSSProperties }> = ({ text, style }) => (
  <div style={{ position: "absolute", padding: "9px 24px 11px", borderRadius: 999, background: C.orange, boxShadow: "0 4px 14px rgba(0,0,0,0.5)", fontFamily: DATA_FONT, fontWeight: 900, fontSize: 40, letterSpacing: 2, color: C.ink, whiteSpace: "nowrap", ...style }}>
    {text}
  </div>
);

const Label: React.FC<{ text: string; accent?: boolean; style: React.CSSProperties }> = ({ text, accent, style }) => (
  <div style={{ position: "absolute", padding: "7px 18px 9px", borderRadius: 12, background: "rgba(8,17,28,0.88)", border: `2px solid ${accent ? C.orange : "rgba(255,255,255,0.55)"}`, fontFamily: DATA_FONT, fontWeight: 800, fontSize: 36, color: accent ? C.orange : C.white, whiteSpace: "nowrap", ...style }}>
    {text}
  </div>
);

// Short covers v2 from the creator's Gemini images (9 Nov 2026; anonymous, no faces, no logos; the uploads tick
// "altered or synthetic content"). Safe areas: text between y 200 and 1520, left of x 918 below y 860.

const Big: React.FC<{ lines: [string, string][]; top: number; size: number }> = ({ lines, top, size }) => (
  <div style={{ position: "absolute", left: 56, top, width: 960 }}>
    {lines.map(([t, col]) => (
      <div key={t} style={{ fontFamily: DATA_FONT, fontWeight: 900, fontSize: size, lineHeight: 0.96, letterSpacing: -4, color: col, whiteSpace: "nowrap", ...stroke(size) }}>
        {t}
      </div>
    ))}
  </div>
);

const PillV: React.FC = () => (
  <div style={{ position: "absolute", left: 64, top: 214, transform: "scale(1.25)", transformOrigin: "0 0" }}>
    <Pill style={{ left: 0, top: 0 }} />
  </div>
);

// ⑤: first-person ski tips over the edge (s5_pov.jpg, 1536x2752).
export const CoverS5: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: C.ink }}>
    <Img src={staticFile("episodes/02/thumbs/s5_pov.jpg")} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "50% 50%", filter: "contrast(1.04)" }} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(6,14,26,0.6) 0%, rgba(6,14,26,0.15) 30%, rgba(6,14,26,0) 45%)" }} />
    <PillV />
    <Big lines={[["ROPES…", C.white], ["OR SKIS?", C.orange]]} top={320} size={168} />
  </AbsoluteFill>
);

// ②: a vertical crop of ridge_two_summits.jpg, the golden true summit high in the frame.
export const CoverS2: React.FC = () => {
  const k = V.H / RIDGE_SRC.h;
  const cx = (RIDGE_SRC.tip[0] + RIDGE_SRC.bump[0]) / 2 + 20;
  const left = V.W / 2 - cx * k;
  const P = (p: readonly number[]) => ({ x: left + p[0] * k, y: p[1] * k });
  const tip = P(RIDGE_SRC.tip);
  const bump = P(RIDGE_SRC.bump);
  return (
    <AbsoluteFill style={{ backgroundColor: C.ink, overflow: "hidden" }}>
      <Img src={staticFile(RIDGE_SRC.file)} style={{ position: "absolute", left, top: 0, width: RIDGE_SRC.w * k, height: V.H, filter: "contrast(1.04)" }} />
      <AbsoluteFill style={{ background: "linear-gradient(0deg, rgba(6,14,26,0.65) 0%, rgba(6,14,26,0) 40%)" }} />
      <svg width={V.W} height={V.H} style={{ position: "absolute", left: 0, top: 0 }}>
        <line x1={bump.x} y1={bump.y - 40} x2={tip.x} y2={tip.y - 12} stroke="rgba(255,255,255,0.9)" strokeWidth={5} strokeDasharray="3 14" strokeLinecap="round" />
        <circle cx={bump.x} cy={bump.y - 40} r={11} fill={C.slate} stroke="rgba(4,6,10,0.9)" strokeWidth={4} />
        <circle cx={tip.x} cy={tip.y - 12} r={24} fill={C.orange} opacity={0.35} />
        <circle cx={tip.x} cy={tip.y - 12} r={12} fill={C.orange} stroke="rgba(4,6,10,0.9)" strokeWidth={4} />
      </svg>
      <svg width={V.W} height={V.H} style={{ position: "absolute", left: 0, top: 0 }}>
        <polyline points={`${bump.x + 10},${bump.y - 62} ${bump.x + 40},${bump.y - 150} ${bump.x + 40},${bump.y - 170}`} fill="none" stroke="rgba(255,255,255,0.9)" strokeWidth={3} />
        <polyline points={`${tip.x - 20},${tip.y - 30} ${tip.x - 70},${tip.y - 90} ${tip.x - 110},${tip.y - 90}`} fill="none" stroke={C.orange} strokeWidth={3} />
      </svg>
      <Label text="where most stopped" style={{ left: 64, top: bump.y - 236 }} />
      <Label text="the real top" accent style={{ right: V.W - (tip.x - 108), top: tip.y - 122 }} />
      <PillV />
      <Big lines={[["6 METRES", C.white]]} top={1230} size={168} />
      <QPill text="WORTH THE RISK?" style={{ left: 64, top: 1420 }} />
    </AbsoluteFill>
  );
};
