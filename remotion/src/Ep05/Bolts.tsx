import React from "react";
import { AbsoluteFill, Img, interpolate, staticFile } from "remotion";
import { Grain } from "../brand/Atmosphere";
import { clamp, DATA_FONT, DISPLAY_FONT } from "../brand/theme";
import { caps, Ground, Label, lerp, pathOf, Tag, useEdge, useT } from "./kit";
import { BOLT, E5, ease, easeInOut, M01, ramp, reveal, span, TYPE, type HeadKey } from "./style";

// ---------------------------------------------------------------------------
// BoltPhoto: the real AAIB Appendix E photograph, full frame (shots #9-11, #59b, #110).
// A camera (centre in image pixels + scale) moves from `from` to `to` over the clip. The
// printed captions at the top of the scan are never in frame. Optional: a thin amber ring
// round the thin head's countersink and its `0.66 mm` label.
// ---------------------------------------------------------------------------
type Cam = { x: number; y: number; scale: number };
export type BoltPhotoProps = {
  from: Cam;
  to: Cam;
  moveAt: number;
  moveSeconds: number;
  ring: { at: number; drawSeconds: number; text: string; sub: string; labelAt: number } | null;
  fadeIn: number;
  fadeOut: number;
  durationSeconds: number;
};

export const BoltPhoto: React.FC<BoltPhotoProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge(p.fadeIn, p.fadeOut);
  const u = span(frame, fps, p.moveAt, p.moveAt + p.moveSeconds, easeInOut);
  const cam = { x: lerp(p.from.x, p.to.x, u), y: lerp(p.from.y, p.to.y, u), scale: p.from.scale * Math.pow(p.to.scale / p.from.scale, u) };
  const sx = (x: number) => 960 + (x - cam.x) * cam.scale;
  const sy = (y: number) => 540 + (y - cam.y) * cam.scale;
  const h = M01.heads.fitted;
  const R = (h.sink + 1.5) * cam.scale;
  const circ = 2 * Math.PI * R;
  const ringO = p.ring ? interpolate(frame, [p.ring.at * fps, (p.ring.at + p.ring.drawSeconds) * fps], [0, 1], { ...clamp, easing: easeInOut }) : 0;
  const lab = p.ring ? ramp(frame, fps, p.ring.labelAt, 0.5) : 0;
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <AbsoluteFill style={{ opacity: edge }}>
        <Img
          src={staticFile(M01.src)}
          style={{
            position: "absolute",
            left: sx(0),
            top: sy(0),
            width: M01.w * cam.scale,
            height: M01.h * cam.scale,
            maxWidth: "none",
            // cool grade: a little less yellow, deeper blacks
            filter: "saturate(0.72) contrast(1.12) brightness(0.9) hue-rotate(-6deg)",
          }}
        />
        <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(20,40,70,0.16), rgba(8,16,30,0.22))", mixBlendMode: "multiply" }} />
        <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 75% at 50% 50%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.62) 100%)" }} />
        {p.ring ? (
          <>
            <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
              <circle
                cx={sx(h.x)}
                cy={sy(h.y)}
                r={R}
                fill="none"
                stroke={E5.amber}
                strokeWidth={5}
                strokeDasharray={circ}
                strokeDashoffset={circ * (1 - ringO)}
                transform={`rotate(-90 ${sx(h.x)} ${sy(h.y)})`}
                style={{ filter: `drop-shadow(0 0 10px ${E5.amber}AA)` }}
              />
              <line x1={sx(h.x) + R * 0.78} y1={sy(h.y) - R * 0.78} x2={sx(h.x) + R * 0.78 + 120 * lab} y2={sy(h.y) - R * 0.78 - 120 * lab} stroke={E5.amber} strokeWidth={3} opacity={lab} />
            </svg>
            <div style={{ position: "absolute", left: sx(h.x) + R * 0.78 + 136, top: sy(h.y) - R * 0.78 - 190, ...reveal(lab, 10, 6) }}>
              <div style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: 84, color: E5.amber, letterSpacing: 1, fontVariantNumeric: "lining-nums", textShadow: "0 3px 14px rgba(0,0,0,0.9)" }}>{p.ring.text}</div>
              {p.ring.sub ? <div style={{ ...caps(TYPE.small + 2, E5.ice, 6), marginTop: 2, textShadow: "0 2px 10px rgba(0,0,0,0.95)" }}>{p.ring.sub}</div> : null}
            </div>
          </>
        ) : null}
        <Grain opacity={0.09} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// RG_THREE_BOLTS (#50, #51b, #57b): the three heads cut from the real photograph, all at
// the same scale, each arriving with a plain label and its part number. Heads already on
// screen glide aside to make room. `at <= 0` = on screen from the first frame.
// ---------------------------------------------------------------------------
export type ThreeBoltsProps = {
  heads: { key: HeadKey; label: string; part: string; accent: boolean; at: number }[];
  slideSeconds: number;
  push: [number, number];
  durationSeconds: number;
};

const CUT = 68; // px of the photograph kept round each head centre
const HEAD_SCALE = 2.75;
const GAP = 520;

export const ThreeBolts: React.FC<ThreeBoltsProps> = (p) => {
  const { frame, fps, total } = useT();
  const edge = useEdge(0.35, 0.4);
  const arrive = p.heads.map((h) => (h.at <= 0 ? 1 : span(frame, fps, h.at, h.at + p.slideSeconds, ease)));
  const count = arrive.reduce((a, b) => a + b, 0); // eased number of heads on screen
  const push = interpolate(frame, [0, total], p.push);
  const R = CUT * HEAD_SCALE;
  return (
    <Ground kind="paper">
      <AbsoluteFill style={{ opacity: edge, scale: String(push) }}>
        {p.heads.map((h, i) => {
          const m = M01.heads[h.key];
          const a = arrive[i];
          const x = 960 + (i - (count - 1) / 2) * GAP + (1 - a) * 260;
          const y = 440;
          const col = h.accent ? E5.amber : E5.ice;
          const labelO = h.at <= 0 ? 1 : ramp(frame, fps, h.at + p.slideSeconds * 0.55, 0.5);
          return (
            <React.Fragment key={h.key}>
              <div
                style={{
                  position: "absolute",
                  left: x - R,
                  top: y - R,
                  width: R * 2,
                  height: R * 2,
                  borderRadius: "50%",
                  overflow: "hidden",
                  opacity: a,
                  boxShadow: `0 24px 60px rgba(0,0,0,0.7), 0 0 0 ${h.accent ? 5 : 2}px ${h.accent ? E5.amber : "rgba(220,230,240,0.35)"}${h.accent ? `, 0 0 46px ${E5.amber}55` : ""}`,
                }}
              >
                <Img
                  src={staticFile(M01.src)}
                  style={{
                    position: "absolute",
                    left: R - m.x * HEAD_SCALE,
                    top: R - m.y * HEAD_SCALE,
                    width: M01.w * HEAD_SCALE,
                    height: M01.h * HEAD_SCALE,
                    maxWidth: "none",
                    filter: "saturate(0.8) contrast(1.1) brightness(0.95)",
                  }}
                />
                <div style={{ position: "absolute", inset: 0, borderRadius: "50%", boxShadow: "inset 0 0 50px rgba(0,0,0,0.6)" }} />
              </div>
              <div style={{ position: "absolute", left: x - GAP / 2, width: GAP, top: y + R + 46, textAlign: "center", ...reveal(labelO * a, 14, 6) }}>
                <div style={{ fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: 50, letterSpacing: 1.5, textTransform: "uppercase", color: col, whiteSpace: "nowrap" }}>{h.label}</div>
                <div style={{ marginTop: 14, fontFamily: DATA_FONT, fontWeight: 400, fontSize: TYPE.small, letterSpacing: 5, color: h.accent ? E5.amber : E5.slate, fontVariantNumeric: "lining-nums" }}>{h.part}</div>
              </div>
            </React.Fragment>
          );
        })}
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_BOLT_NUT (#59, #59c): a section through one bolt hole, drawn to scale (1 in = 1100 px):
// the thin A211-8C bolt (8 UNC, 0.162 in) in the 10 UNF anchor nut (0.190 in) behind the
// frame. Both threads are 32 to the inch, so it fits and turns; its thread only catches the
// tips of the nut's thread (about 0.003 in a side), so under load it rides over them.
// State 1: fitAt -> turnAt -> clickAt (it "seems to tighten"). State 2: slipAt (the thread
// slips) and the three torque labels. No dial, no needle: the screwdriver only clicks.
// ---------------------------------------------------------------------------
export type BoltNutProps = {
  fitAt: number | null; // null = the bolt is already seated when the clip starts
  fitSeconds: number;
  turnAt: number;
  turnSeconds: number;
  clickAt: number | null;
  slipAt: number | null;
  slipTurnsPerSecond: number;
  anatomy: { at: number } | null; // OUTSIDE / ANCHOR NUT / CABIN SIDE
  labels: { key: string; value: string; at: number; tone: "plain" | "amber" | "red" }[];
  unit: string;
  durationSeconds: number;
};

const IN = 1100;
const P = BOLT.pitch * IN; // 34.4 px
const G = (() => {
  const cy = 470;
  const x0 = 470; // outer face of the windscreen
  const stack = 0.42 * IN; // windscreen edge + frame (schematic thickness)
  const skin = 0.27 * IN;
  const nutH = 0.22 * IN;
  const Rs = (BOLT.d8C / 2) * IN; // thin bolt major radius
  const rs = Rs - 0.6134 * P; // its minor radius
  const Rn = (BOLT.d8D / 2) * IN; // nut major radius (10 UNF)
  const rn = Rn - 0.5413 * P; // nut minor radius
  const Rhole = Rn + 6;
  const tan = Math.tan((50 * Math.PI) / 180); // 100 degree countersunk head
  const RhD = (0.385 / 2) * IN; // countersink mouth = the right bolt's head
  const Rh = RhD * BOLT.headRatio; // the thin bolt's head
  const headH = (Rh - Rs) / tan;
  const sunk = (RhD - Rh) / tan; // how far the thin head sits below flush
  const len = BOLT.len8D * IN;
  return { cy, x0, stack, skin, nutH, Rs, rs, Rn, rn, Rhole, tan, RhD, Rh, headH, sunk, len, nutX: x0 + stack };
})();

// Triangle-wave thread profile between x0 and x1: crests at phase + k * P reach `tip`, roots sit at `base`.
const thread = (x0: number, x1: number, phase: number, base: number, tip: number): [number, number][] => {
  const pts: [number, number][] = [];
  const val = (x: number) => {
    const f = (((x - phase) / P) % 1 + 1) % 1;
    return base + (tip - base) * (1 - Math.abs(2 * f - 1));
  };
  pts.push([x0, val(x0)]);
  for (let k = Math.ceil(((x0 - phase) / P) * 2); phase + (k * P) / 2 < x1; k++) {
    const x = phase + (k * P) / 2;
    if (x > x0) pts.push([x, val(x)]);
  }
  pts.push([x1, val(x1)]);
  return pts;
};

export const BoltNut: React.FC<BoltNutProps> = (p) => {
  const { frame, fps, t } = useT();
  const edge = useEdge(0.35, 0.45);
  const { cy, x0, stack, skin, nutH, Rs, rs, Rn, rn, Rhole, RhD, Rh, headH, sunk, len, nutX } = G;
  const seated = x0 + sunk;
  const atNut = nutX - len; // head-face x when the tip reaches the nut
  const fit = p.fitAt === null ? 1 : span(frame, fps, p.fitAt, p.fitAt + p.fitSeconds, ease);
  const turn = p.fitAt === null ? 1 : span(frame, fps, p.turnAt, p.turnAt + p.turnSeconds, easeInOut);
  const bx0 = lerp(atNut - 520, atNut, fit) + (seated - atNut) * turn;
  // Slip: the bolt keeps turning but cannot advance, so its thread climbs each nut crest and snaps over it.
  const slipT = p.slipAt === null ? 0 : Math.max(0, t - p.slipAt);
  const slipTurns = slipT * p.slipTurnsPerSecond;
  const frac = slipTurns % 1;
  const stick = Math.pow(frac, 2.4); // loads slowly, then jumps
  const shift = p.slipAt === null ? 0 : (Math.floor(slipTurns) + stick) * P;
  const snap = slipT > 0 ? Math.max(0, 1 - frac * 5) * Math.min(1, slipTurns) : 0; // flash just after each jump
  const bx = bx0 + (slipT > 0 ? Math.sin(slipTurns * Math.PI * 2) * 1.5 : 0);
  const worldPhase = nutX + P / 2; // bolt crests sit between nut crests
  const phase = fit < 1 ? worldPhase + (bx - atNut) : worldPhase + shift;
  const turns = ((bx0 - atNut) / P) * (fit < 1 ? 0 : 1) + slipTurns;
  const end = bx + len;
  const thr0 = bx + headH + 150;
  const up = thread(thr0, end - 10, phase, cy - rs, cy - Rs);
  const dn = up.map(([x, y]) => [x, 2 * cy - y] as [number, number]).reverse();
  const bolt: [number, number][] = [[bx, cy - Rh], [bx + headH, cy - Rs], [thr0, cy - Rs], ...up, [end, cy - rs + 6], [end, cy + rs - 6], ...dn, [thr0, cy + Rs], [bx + headH, cy + Rs], [bx, cy + Rh]];
  const nutUp = thread(nutX, nutX + nutH, nutX, cy - Rn, cy - rn);
  const Rout = Rn + 62;
  const nutTop: [number, number][] = [[nutX, cy - 250], [nutX + 26, cy - 250], [nutX + 26, cy - Rout], [nutX + nutH, cy - Rout], ...[...nutUp].reverse()];
  const nutBot = nutTop.map(([x, y]) => [x, 2 * cy - y] as [number, number]);
  const plate = (xa: number, xb: number, top: boolean): [number, number][] => {
    const s = top ? -1 : 1;
    const cone = (x: number) => Math.max(Rhole, RhD - (x - x0) * G.tan);
    const xk = x0 + (RhD - Rhole) / G.tan; // where the countersink meets the hole
    const inner: [number, number][] = [[xa, cy + s * cone(xa)]];
    if (xk > xa && xk < xb) inner.push([xk, cy + s * Rhole]);
    inner.push([xb, cy + s * cone(xb)]);
    return [[xa, cy + s * 330], ...inner, [xb, cy + s * 330]];
  };
  const stripe = (r: number, xa: number, xb: number, k: number) => {
    const th = turns * Math.PI * 2 + k * Math.PI;
    const vis = Math.max(0, Math.cos(th));
    return <rect key={k} x={xa} y={cy + r * 0.92 * Math.sin(th) - 4} width={xb - xa} height={8} rx={4} fill="#fff" opacity={0.5 * vis} />;
  };
  const click = p.clickAt === null ? 0 : interpolate(frame, [p.clickAt * fps, (p.clickAt + 0.5) * fps], [0, 1], clamp);
  const ana = p.anatomy ? ramp(frame, fps, p.anatomy.at, 0.6) : 0;
  const tone = { plain: E5.ice, amber: E5.amber, red: E5.red };
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <defs>
            <linearGradient id="bn-steel" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stopColor="#7E8894" />
              <stop offset="0.35" stopColor="#D5DCE4" />
              <stop offset="0.6" stopColor="#A9B3BE" />
              <stop offset="1" stopColor="#59626E" />
            </linearGradient>
            <pattern id="bn-hatch" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
              <line x1="0" y1="0" x2="0" y2="16" stroke="rgba(220,230,240,0.11)" strokeWidth="2" />
            </pattern>
            <clipPath id="bn-clip">
              <path d={pathOf(bolt, true)} />
            </clipPath>
          </defs>
          {[true, false].map((top) => (
            <g key={String(top)}>
              <path d={pathOf(plate(x0, x0 + skin, top), true)} fill="#22324A" stroke={E5.lineDim} strokeWidth={2.5} />
              <path d={pathOf(plate(x0, x0 + skin, top), true)} fill="url(#bn-hatch)" />
              <path d={pathOf(plate(x0 + skin, x0 + stack, top), true)} fill="#18253A" stroke={E5.lineDim} strokeWidth={2.5} />
            </g>
          ))}
          {[nutTop, nutBot].map((n, i) => (
            <path key={i} d={pathOf(n, true)} fill="#3D4A5C" stroke={E5.line} strokeWidth={3} strokeLinejoin="round" />
          ))}
          {/* driver bit */}
          <g opacity={0.9}>
            <path d={`M ${bx - 900} ${cy - 46} H ${bx - 70} L ${bx + 34} ${cy - 10} V ${cy + 10} L ${bx - 70} ${cy + 46} H ${bx - 900} Z`} fill="#2B3644" stroke={E5.slate} strokeWidth={2.5} />
            {[0, 1].map((k) => {
              const th = turns * Math.PI * 2 + k * Math.PI;
              return <rect key={k} x={bx - 900} y={cy + 40 * Math.sin(th) - 3} width={820} height={6} fill="#fff" opacity={0.32 * Math.max(0, Math.cos(th))} />;
            })}
          </g>
          <path d={pathOf(bolt, true)} fill="url(#bn-steel)" stroke={E5.amber} strokeWidth={4} strokeLinejoin="round" />
          <g clipPath="url(#bn-clip)">{[0, 1].map((k) => stripe(Rs, bx + headH, thr0, k))}</g>
          {/* where the two threads touch: only the tips */}
          {p.slipAt !== null && snap > 0.02 ? (
            <g opacity={snap}>
              <rect x={nutX} y={cy - Rs - 7} width={nutH} height={Rs - rn + 14} fill={E5.red} />
              <rect x={nutX} y={cy + rn - 7} width={nutH} height={Rs - rn + 14} fill={E5.red} />
            </g>
          ) : null}
          {click > 0 && click < 1
            ? [0, 0.35].map((d) => {
                const c = Math.max(0, click - d) / (1 - d);
                return <circle key={d} cx={bx - 120} cy={cy} r={60 + 150 * c} fill="none" stroke={E5.amber} strokeWidth={5 * (1 - c)} opacity={1 - c} />;
              })
            : null}
          {ana > 0 ? (
            <g opacity={ana}>
              <line x1={nutX + nutH / 2} y1={cy - Rout - 8} x2={nutX + nutH / 2 + 90} y2={cy - 322} stroke={E5.line} strokeWidth={2.5} />
            </g>
          ) : null}
        </svg>
        {p.anatomy ? (
          <>
            <Label x={nutX + nutH / 2 + 104} y={cy - 372} o={ana} text="ANCHOR NUT" align="left" size={TYPE.body} />
            <Label x={x0 - 30} y={94} o={ana} text="OUTSIDE" align="right" size={TYPE.small} color={E5.slate} spacing={8} />
            <Label x={nutX + nutH + 420} y={cy - 24} o={ana} text="CABIN SIDE" align="left" size={TYPE.small} color={E5.slate} spacing={8} />
          </>
        ) : null}
        {p.labels.length ? (
          <div style={{ position: "absolute", left: 0, right: 0, top: 838, display: "flex", justifyContent: "center", gap: 110, alignItems: "flex-end" }}>
            {p.labels.map((l) => {
              const o = ramp(frame, fps, l.at, 0.5);
              return (
                <div key={l.key} style={{ textAlign: "center", ...reveal(o, 14, 6) }}>
                  <div style={caps(TYPE.small, l.tone === "plain" ? E5.slate : tone[l.tone], 6)}>{l.key}</div>
                  <div style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: l.tone === "plain" ? 92 : 112, lineHeight: 1.05, color: tone[l.tone], fontVariantNumeric: "lining-nums tabular-nums" }}>{l.value}</div>
                </div>
              );
            })}
            <div style={{ ...caps(TYPE.small, E5.slate, 3), textTransform: "none", marginBottom: 22, opacity: ramp(frame, fps, p.labels[0].at + 0.2, 0.5) }}>{p.unit}</div>
          </div>
        ) : null}
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_BOLT_COMPARE (#53): THE RIGHT ONE (A211-8D, 0.8 in) beside THE OLD ONE (A211-7D,
// 0.7 in): the same width, the old one 0.1 in shorter. Side profiles to scale.
// ---------------------------------------------------------------------------
export type BoltCompareProps = {
  chip: { text: string; at: number; outAt: number } | null;
  boltsAt: number;
  diffAt: number;
  left: { label: string; part: string };
  right: { label: string; part: string };
  diffText: string;
  durationSeconds: number;
};

const profile = (cx: number, top: number, lenIn: number, s: number) => {
  const R = (BOLT.d8D / 2) * s;
  const Rh = (0.385 / 2) * s;
  const hh = (Rh - R) / Math.tan((50 * Math.PI) / 180);
  const L = lenIn * s;
  const pitch = BOLT.pitch * s;
  const pts: [number, number][] = [[cx - Rh, top], [cx + Rh, top], [cx + R, top + hh]];
  const y0 = top + hh + 0.12 * s;
  pts.push([cx + R, y0]);
  for (let y = y0; y < top + L - pitch; y += pitch) pts.push([cx + R - 0.55 * pitch, y + pitch / 2], [cx + R, y + pitch]);
  const yEnd = pts[pts.length - 1][1];
  const right = pts.slice(2);
  const left = right.map(([x, y]) => [2 * cx - x, y] as [number, number]).reverse();
  return { d: pathOf([pts[0], pts[1], ...right, [cx + R - 8, yEnd + 8], [cx - R + 8, yEnd + 8], ...left], true), bottom: yEnd + 8 };
};

export const BoltCompare: React.FC<BoltCompareProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge();
  const S = 760;
  const top = 250;
  const a = profile(700, top, BOLT.len8D, S);
  const b = profile(1220, top, BOLT.len7D, S);
  const chip = p.chip ? ramp(frame, fps, p.chip.at, 0.5) * (1 - ramp(frame, fps, p.chip.outAt, 0.4)) : 0;
  const bo = ramp(frame, fps, p.boltsAt, 0.8);
  const d = ramp(frame, fps, p.diffAt, 0.6);
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        {p.chip ? (
          <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
            <div style={{ ...caps(TYPE.display - 10, E5.ice, 6), padding: "26px 54px", border: `2px solid ${E5.slate}`, borderRadius: 12, background: "rgba(6,10,18,0.5)", ...reveal(chip, 14, 6) }}>{p.chip.text}</div>
          </AbsoluteFill>
        ) : null}
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0, opacity: bo }}>
          <defs>
            <linearGradient id="bc-steel" x1="0" y1="0" x2="1" y2="0">
              <stop offset="0" stopColor="#6C7682" />
              <stop offset="0.4" stopColor="#D5DCE4" />
              <stop offset="1" stopColor="#59626E" />
            </linearGradient>
          </defs>
          <path d={a.d} fill="url(#bc-steel)" stroke={E5.line} strokeWidth={3} strokeLinejoin="round" />
          <path d={b.d} fill="url(#bc-steel)" stroke={E5.old} strokeWidth={4} strokeLinejoin="round" />
          <g opacity={d}>
            <line x1={560} y1={a.bottom} x2={1480} y2={a.bottom} stroke={E5.slate} strokeWidth={2} strokeDasharray="10 10" />
            <line x1={1060} y1={b.bottom} x2={1480} y2={b.bottom} stroke={E5.old} strokeWidth={2} strokeDasharray="10 10" />
            <path d={`M 1430 ${b.bottom} V ${a.bottom} M 1414 ${b.bottom + 14} L 1430 ${b.bottom} L 1446 ${b.bottom + 14} M 1414 ${a.bottom - 14} L 1430 ${a.bottom} L 1446 ${a.bottom - 14}`} stroke={E5.old} strokeWidth={4} fill="none" strokeLinecap="round" />
          </g>
        </svg>
        <Label x={700} y={126} o={bo} text={p.left.label} size={TYPE.label} sub={p.left.part} />
        <Label x={1220} y={126} o={bo} text={p.right.label} size={TYPE.label} color={E5.old} sub={p.right.part} />
        <Label x={1466} y={(a.bottom + b.bottom) / 2 - 24} o={d} text={p.diffText} size={TYPE.label} color={E5.old} align="left" spacing={2} />
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_COUNTERSINK (#62): a section through the window edge. The right head sits flush in
// its countersink; the thin head sinks below the surface and leaves a ring of empty
// countersink. The pencil label says what he saw (HOLES TOO BIG), then moves to what it
// was (BOLT TOO THIN). To scale: 1 in = 1500 px.
// ---------------------------------------------------------------------------
export type CountersinkProps = {
  sinkAt: number;
  sinkSeconds: number;
  tag: { text: string; at: number } | null;
  seen: { text: string; at: number };
  truth: { text: string; at: number };
  pushAt: number;
  research: { text: string; at: number } | null;
  durationSeconds: number;
};

export const Countersink: React.FC<CountersinkProps> = (p) => {
  const { frame, fps, total } = useT();
  const edge = useEdge();
  const S = 1500;
  const tan = Math.tan((50 * Math.PI) / 180);
  const surf = 430;
  const RhD = (0.385 / 2) * S;
  const Rd = (BOLT.d8D / 2) * S;
  const Rc = (BOLT.d8C / 2) * S;
  const RhC = RhD * BOLT.headRatio;
  const depth = (RhD - RhC) / tan;
  const xa = 560;
  const xb = 1360;
  const sink = span(frame, fps, p.sinkAt, p.sinkAt + p.sinkSeconds, ease);
  const head = (cx: number, Rh: number, R: number, y: number) => {
    const hh = (Rh - R) / tan;
    return pathOf([[cx - Rh, y], [cx + Rh, y], [cx + R, y + hh], [cx + R, 760], [cx - R, 760], [cx - R, y + hh]], true);
  };
  const hole = (cx: number) => {
    const Rhole = Rd + 5;
    const hh = (RhD - Rhole) / tan;
    return `M ${cx - RhD} ${surf} L ${cx - Rhole} ${surf + hh} V 700 H ${cx + Rhole} V ${surf + hh} L ${cx + RhD} ${surf} Z`;
  };
  const yThin = lerp(surf - 190, surf + depth, sink);
  const seen = ramp(frame, fps, p.seen.at, 0.5);
  const truth = span(frame, fps, p.truth.at, p.truth.at + 0.7, easeInOut);
  const push = interpolate(frame, [p.pushAt * fps, total], [1, 1.16], { ...clamp, easing: easeInOut });
  // pencil label: from the empty ring (hole) to the bolt head
  const lx = 1560;
  const ly = lerp(surf - 150, surf - 230, truth);
  const tipX = lerp(xb + (RhC + RhD) / 2, xb, truth);
  const tipY = lerp(surf + 6, surf + depth - 4, truth);
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge, scale: String(push), transformOrigin: `${xb}px ${surf}px` }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <defs>
            <linearGradient id="cs-steel" x1="0" y1="0" x2="1" y2="0">
              <stop offset="0" stopColor="#6C7682" />
              <stop offset="0.4" stopColor="#D5DCE4" />
              <stop offset="1" stopColor="#59626E" />
            </linearGradient>
            <pattern id="cs-hatch" width="18" height="18" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
              <line x1="0" y1="0" x2="0" y2="18" stroke="rgba(220,230,240,0.1)" strokeWidth="2" />
            </pattern>
            <mask id="cs-mask">
              <rect x="0" y="0" width="1920" height="1080" fill="#fff" />
              <path d={hole(xa)} fill="#000" />
              <path d={hole(xb)} fill="#000" />
            </mask>
          </defs>
          <g mask="url(#cs-mask)">
            <rect x={180} y={surf} width={1560} height={270} fill="#22324A" />
            <rect x={180} y={surf} width={1560} height={270} fill="url(#cs-hatch)" />
          </g>
          <path d={`${hole(xa)} ${hole(xb)}`} fill="none" stroke={E5.lineDim} strokeWidth={2.5} />
          <line x1={180} y1={surf} x2={xa - RhD} y2={surf} stroke={E5.line} strokeWidth={3} />
          <line x1={xa + RhD} y1={surf} x2={xb - RhD} y2={surf} stroke={E5.line} strokeWidth={3} />
          <line x1={xb + RhD} y1={surf} x2={1740} y2={surf} stroke={E5.line} strokeWidth={3} />
          <path d={head(xa, RhD, Rd, surf)} fill="url(#cs-steel)" stroke={E5.line} strokeWidth={3} strokeLinejoin="round" />
          <path d={head(xb, RhC, Rc, yThin)} fill="url(#cs-steel)" stroke={E5.amber} strokeWidth={4} strokeLinejoin="round" />
          {/* the ring of empty countersink */}
          {[-1, 1].map((s) => (
            <path key={s} d={`M ${xb + s * RhD} ${surf} L ${xb + s * RhC} ${surf + depth} L ${xb + s * RhC} ${surf} Z`} fill={E5.amber} opacity={0.5 * sink * (0.5 + 0.5 * seen)} />
          ))}
          <g opacity={seen}>
            <path d={`M ${lx} ${ly + 66} Q ${(lx + tipX) / 2} ${ly + 110} ${tipX + 8} ${tipY - 16}`} fill="none" stroke={E5.paper} strokeWidth={3.5} strokeLinecap="round" />
            <path d={`M ${tipX + 28} ${tipY - 34} L ${tipX + 8} ${tipY - 16} L ${tipX + 34} ${tipY - 12}`} fill="none" stroke={E5.paper} strokeWidth={3.5} strokeLinecap="round" strokeLinejoin="round" />
          </g>
        </svg>
        <div style={{ position: "absolute", right: 120, top: ly, opacity: seen }}>
          <div style={{ fontFamily: DISPLAY_FONT, fontStyle: "italic", fontWeight: 700, fontSize: 50, letterSpacing: 2, color: E5.paper, opacity: 1 - 0.62 * truth, textDecoration: truth > 0.6 ? "line-through" : "none", textDecorationColor: E5.red, whiteSpace: "nowrap" }}>{p.seen.text}</div>
        </div>
        <div style={{ position: "absolute", right: 120, top: surf - 316, ...reveal(ramp(frame, fps, p.truth.at + 0.5, 0.5), 10, 6) }}>
          <div style={{ fontFamily: DISPLAY_FONT, fontStyle: "italic", fontWeight: 700, fontSize: 58, letterSpacing: 2, color: E5.amber, whiteSpace: "nowrap" }}>{p.truth.text}</div>
        </div>
      </AbsoluteFill>
      {p.tag ? <Tag text={p.tag.text} o={ramp(frame, fps, p.tag.at, 0.6) * edge} /> : null}
      {p.research ? <Tag side="left" text={p.research.text} o={ramp(frame, fps, p.research.at, 0.6) * edge} /> : null}
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_DRAWER (#54): one stores drawer from above, nearly empty: four bolts in a corner.
// MINIMUM STOCK: 50 is a stock level, not a capacity: no slots are drawn.
// ---------------------------------------------------------------------------
export type DrawerProps = {
  boltsAt: number;
  labels: { text: string; value: string; at: number; accent: boolean }[];
  durationSeconds: number;
};

export const Drawer: React.FC<DrawerProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge();
  const bolts = [
    { x: 590, y: 640, a: 24 },
    { x: 668, y: 596, a: -48 },
    { x: 612, y: 712, a: 110 },
    { x: 722, y: 690, a: 68 },
  ];
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <rect x={300} y={250} width={760} height={560} rx={10} fill="#0B1220" stroke={E5.line} strokeWidth={5} />
          <rect x={332} y={282} width={696} height={496} rx={4} fill="#101B2D" stroke={E5.lineDim} strokeWidth={2} />
          <rect x={560} y={800} width={240} height={34} rx={8} fill="#0B1220" stroke={E5.line} strokeWidth={4} />
          {bolts.map((b, i) => {
            const at = p.boltsAt + i * 0.16;
            const o = ramp(frame, fps, at, 0.3);
            const s = interpolate(frame, [at * fps, (at + 0.5) * fps], [0, 1], clamp);
            const wob = Math.sin(s * 12) * (1 - s) * 16;
            return (
              <g key={i} opacity={o} transform={`translate(${b.x + (1 - s) * 190} ${b.y - (1 - s) * 130}) rotate(${b.a + wob})`}>
                <path d="M -20 -11 L -8 -5 H 46 V 5 H -8 L -20 11 Z" fill={E5.steel} stroke="#0B1220" strokeWidth={2} strokeLinejoin="round" />
              </g>
            );
          })}
        </svg>
        <div style={{ position: "absolute", left: 1150, top: 330 }}>
          {p.labels.map((l, i) => (
            <div key={i} style={{ marginBottom: 70, ...reveal(ramp(frame, fps, l.at, 0.5), 14, 6) }}>
              <div style={caps(TYPE.body - 2, E5.slate, 6)}>{l.text}</div>
              <div style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: 124, lineHeight: 1.1, color: l.accent ? E5.amber : E5.ice, fontVariantNumeric: "lining-nums" }}>{l.value}</div>
            </div>
          ))}
        </div>
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_TORQUE_TESTS (#101): one torque scale in lbf in. Marks, no bars: MANUAL 15, SET 20,
// then low on the scale AVERAGE SLIP 4.7 and MAXIMUM 12 (the combined tests, 1.16.1).
// ---------------------------------------------------------------------------
export type TorqueScaleProps = {
  max: number;
  marks: { value: number; text: string; at: number; tone: "plain" | "amber" | "red"; side: "left" | "right" }[];
  unit: string;
  durationSeconds: number;
};

export const TorqueScale: React.FC<TorqueScaleProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge();
  const x = 960;
  const y0 = 900;
  const y1 = 170;
  const Y = (v: number) => lerp(y0, y1, v / p.max);
  const tone = { plain: E5.ice, amber: E5.amber, red: E5.red };
  const axis = ramp(frame, fps, 0.1, 0.8);
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <line x1={x} y1={y0} x2={x} y2={lerp(y0, y1, axis)} stroke={E5.line} strokeWidth={4} strokeLinecap="round" />
          {new Array(Math.floor(p.max / 5) + 1).fill(0).map((_, i) => (
            <g key={i} opacity={axis}>
              <line x1={x - 14} y1={Y(i * 5)} x2={x + 14} y2={Y(i * 5)} stroke={E5.slate} strokeWidth={3} />
            </g>
          ))}
          {p.marks.map((m) => {
            const o = ramp(frame, fps, m.at, 0.5);
            const s = m.side === "left" ? -1 : 1;
            return (
              <g key={m.text} opacity={o}>
                <line x1={x} y1={Y(m.value)} x2={x + s * 150 * o} y2={Y(m.value)} stroke={tone[m.tone]} strokeWidth={4} />
                <circle cx={x} cy={Y(m.value)} r={11} fill={tone[m.tone]} />
              </g>
            );
          })}
        </svg>
        {p.marks.map((m) => {
          const o = ramp(frame, fps, m.at, 0.5);
          const left = m.side === "left";
          return (
            <div key={m.text} style={{ position: "absolute", top: Y(m.value) - 40, [left ? "right" : "left"]: 960 + 176, display: "flex", flexDirection: left ? "row-reverse" : "row", alignItems: "baseline", gap: 26, ...reveal(o, 10, 6) }}>
              <div style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: 76, color: tone[m.tone], fontVariantNumeric: "lining-nums" }}>{m.value}</div>
              <div style={caps(TYPE.body, m.tone === "plain" ? E5.iceDim : tone[m.tone], 5)}>{m.text}</div>
            </div>
          );
        })}
        <div style={{ position: "absolute", left: 960 - 200, width: 400, top: 936, textAlign: "center", ...caps(TYPE.small, E5.slate, 3), textTransform: "none", opacity: axis }}>{p.unit}</div>
      </AbsoluteFill>
    </Ground>
  );
};
