import React from "react";
import { AbsoluteFill, interpolate } from "remotion";
import { clamp } from "../brand/theme";
import { caps, Ground, Label, useEdge, useT } from "./kit";
import { E5, ease, easeInOut, ramp, span, TYPE } from "./style";

// ---------------------------------------------------------------------------
// RG_AIRFIELD (#50, #55): Birmingham, traced by hand from AAIB 1/92 Appendix B ("Birmingham
// International Airport - Layout", read in the appendices PDF on 15 Dec 2026). The plan keeps
// the appendix's own orientation (its north arrow points to the lower left). Coordinates below
// are in the pixels of the page as read (560 x 720 crop). Runways, the International Pier
// (west), the hangar (east), the railway and the perimeter road are traced; the manned store
// "beside the hangar" and the drive across the airfield are NOT on the appendix and are drawn
// approximately (the report gives no route).
// The plan lies on a tilted ground plane (own perspective maths), so it reads as a place.
// ---------------------------------------------------------------------------
type Pt = [number, number];
const RUNWAY: Pt[] = [[262, 232], [290, 232], [290, 640], [262, 640]];
const CROSS: Pt[] = [[178, 387], [388, 387], [388, 399], [178, 399]];
const TAXI: Pt[][] = [
  [[228, 236], [262, 233]],
  [[228, 236], [226, 322], [246, 387]],
  [[290, 236], [302, 298], [346, 312], [352, 387]],
  [[302, 298], [262, 300], [242, 387]],
  [[290, 300], [318, 296]],
  [[346, 312], [372, 322], [388, 330], [404, 326]],
];
const APRON: Pt[] = [[175, 255], [226, 255], [226, 330], [175, 330]];
const BUILD_W: Pt[][] = [
  [[200, 260], [215, 260], [215, 292], [200, 292]],
  [[140, 266], [170, 266], [170, 284], [140, 284]],
  [[205, 298], [220, 298], [220, 318], [205, 318]],
];
const BUILD_E: Pt[][] = [
  [[308, 286], [322, 282], [326, 294], [312, 298]],
  [[322, 300], [334, 296], [338, 308], [326, 312]],
  [[344, 326], [356, 322], [360, 332], [348, 336]],
  [[362, 318], [372, 314], [376, 324], [366, 328]],
  [[380, 338], [392, 338], [392, 354], [380, 354]],
];
const RAIL: Pt[] = [[112, 160], [120, 215], [130, 265], [150, 360], [176, 470], [210, 580], [240, 670]];
const ROAD: Pt[] = [[208, 133], [258, 172], [310, 222], [364, 280], [410, 330], [446, 396], [475, 460]];
const FENCE: Pt[] = [[160, 418], [232, 426], [232, 600], [250, 660], [300, 668], [330, 462], [420, 426], [475, 460]];
const NORTH: [Pt, Pt] = [[176, 528], [126, 610]];
const PIER: Pt = [212, 308]; // the International Pier (the unmanned store is under it)
const HANGAR: Pt = [316, 291]; // the hangar bay
const STORE: Pt = [349, 329]; // manned store, "beside" the hangar: position approximate
const DRIVE: Pt[] = [[316, 291], [302, 262], [290, 240], [262, 228], [236, 232], [226, 262], [214, 300]]; // approx.

export type AirfieldProps = {
  tilt: number; // degrees the plan leans back (0 = flat plan)
  drawAt: number;
  drawSeconds: number;
  labels: { key: "pier" | "hangar" | "store"; text: string; at: number; tone?: "ice" | "amber" }[];
  mover: { kind: "bolt" | "car"; at: number; seconds: number; trail: boolean } | null;
  note: { text: string; at: number } | null; // e.g. "ROUTE APPROX."
  durationSeconds: number;
};

export const Airfield: React.FC<AirfieldProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge();
  const th = (p.tilt * Math.PI) / 180;
  const P = 2600;
  const S = 2.0;
  // page px -> flat plan px (centred on the frame) -> tilted ground plane
  const pr = ([x, y]: Pt): Pt => {
    const fx = (x - 285) * S;
    const fy = (y - 400) * S;
    const yy = fy * Math.cos(th);
    const z = fy * Math.sin(th);
    const k = P / (P - z);
    return [900 + fx * k, 560 + yy * k];
  };
  const poly = (pts: Pt[]) => pts.map(pr).map((q) => q.map((v) => v.toFixed(1)).join(",")).join(" ");
  const line = (pts: Pt[]) => pts.map(pr).map((q, i) => `${i ? "L" : "M"}${q[0].toFixed(1)} ${q[1].toFixed(1)}`).join(" ");
  const draw = span(frame, fps, p.drawAt, p.drawAt + p.drawSeconds, ease);
  const dash = (len: number) => ({ strokeDasharray: len, strokeDashoffset: len * (1 - draw) });
  const fill = ramp(frame, fps, p.drawAt + p.drawSeconds * 0.5, 0.6);

  // the mover: a bolt from the hangar bay to the store beside it, or headlights across the airfield
  const path = p.mover?.kind === "car" ? DRIVE : [HANGAR, [334, 314] as Pt, STORE];
  const along = (k: number): Pt => {
    const segs = path.slice(1).map((q, i) => Math.hypot(q[0] - path[i][0], q[1] - path[i][1]));
    const total = segs.reduce((a, b) => a + b, 0);
    let d = k * total;
    for (let i = 0; i < segs.length; i++) {
      if (d <= segs[i] || i === segs.length - 1) {
        const u = Math.min(1, d / segs[i]);
        return [path[i][0] + (path[i + 1][0] - path[i][0]) * u, path[i][1] + (path[i + 1][1] - path[i][1]) * u];
      }
      d -= segs[i];
    }
    return path[path.length - 1];
  };
  const mk = p.mover ? interpolate(frame, [p.mover.at * fps, (p.mover.at + p.mover.seconds) * fps], [0, 1], { ...clamp, easing: easeInOut }) : 0;
  const mo = p.mover ? ramp(frame, fps, p.mover.at - 0.2, 0.3) : 0;
  const mpos = pr(along(mk));
  const trailPts = Array.from({ length: 41 }, (_, i) => along((mk * i) / 40));
  const anchor = { pier: PIER, hangar: HANGAR, store: STORE };
  const labelAt = { pier: [70, 250], hangar: [1400, 230], store: [1400, 560] } as const;
  const tone = { ice: E5.ice, amber: E5.amber };

  return (
    <Ground kind="navy" grid={false}>
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <defs>
            <filter id="afGlow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="9" /></filter>
          </defs>
          {/* ground inside the fence, faint */}
          <polygon points={poly([[160, 418], [128, 262], [112, 160], [208, 133], [310, 222], [410, 330], [475, 460], [420, 426], [330, 462], [300, 668], [250, 660], [232, 600], [232, 426]])} fill="rgba(127,183,230,0.045)" opacity={fill} />
          {/* railway (west) and perimeter road (east) */}
          <path d={line(RAIL)} fill="none" stroke={E5.lineDim} strokeWidth={3} {...dash(1400)} />
          <path d={line(RAIL)} fill="none" stroke={E5.lineDim} strokeWidth={11} strokeDasharray="2 14" opacity={draw * 0.8} />
          <path d={line(ROAD)} fill="none" stroke={E5.lineDim} strokeWidth={5} {...dash(1100)} />
          <path d={line(FENCE)} fill="none" stroke={E5.lineDim} strokeWidth={2} strokeDasharray="10 8" opacity={draw * 0.8} />
          {/* aprons and buildings */}
          <polygon points={poly(APRON)} fill="rgba(220,230,240,0.07)" stroke={E5.lineDim} strokeWidth={2} opacity={fill} />
          {BUILD_W.map((b, i) => <polygon key={`w${i}`} points={poly(b)} fill="#2A3950" stroke={E5.line} strokeWidth={2} opacity={fill} />)}
          {BUILD_E.map((b, i) => <polygon key={`e${i}`} points={poly(b)} fill="#2A3950" stroke={E5.line} strokeWidth={2} opacity={fill} />)}
          {/* taxiways */}
          {TAXI.map((t, i) => <path key={i} d={line(t)} fill="none" stroke={E5.slate} strokeWidth={5} strokeLinecap="round" {...dash(700)} />)}
          {/* runways */}
          <polygon points={poly(CROSS)} fill="#1C2738" stroke={E5.line} strokeWidth={2.5} opacity={fill} />
          <polygon points={poly(RUNWAY)} fill="#1C2738" stroke={E5.line} strokeWidth={3} opacity={Math.max(fill, draw * 0.6)} />
          <path d={line([[276, 246], [276, 628]])} fill="none" stroke={E5.ice} strokeWidth={3} strokeDasharray="22 18" opacity={fill * 0.7} />
          {/* north arrow, as on the appendix */}
          <g opacity={fill * 0.75}>
            <path d={line(NORTH)} stroke={E5.iceDim} strokeWidth={3} fill="none" />
            {(() => {
              const [x, y] = pr(NORTH[1]);
              const [x0, y0] = pr(NORTH[0]);
              const a = Math.atan2(y - y0, x - x0);
              const h = (d: number) => `${(x - 26 * Math.cos(a + d)).toFixed(1)},${(y - 26 * Math.sin(a + d)).toFixed(1)}`;
              return <polygon points={`${x},${y} ${h(0.4)} ${h(-0.4)}`} fill={E5.iceDim} />;
            })()}
          </g>
          {/* leaders from the labels to their places */}
          {p.labels.map((l) => {
            const [ax, ay] = pr(anchor[l.key]);
            const [lx, ly] = labelAt[l.key];
            const o = ramp(frame, fps, l.at, 0.5);
            const ex = l.key === "pier" ? lx + 250 : lx - 24;
            return (
              <g key={l.key} opacity={o}>
                <line x1={ex} y1={l.key === "pier" ? ly + 62 : ly + 22} x2={ax} y2={ay} stroke={tone[l.tone ?? "ice"]} strokeWidth={2.5} opacity={0.8} />
                <circle cx={ax} cy={ay} r={9} fill="none" stroke={tone[l.tone ?? "ice"]} strokeWidth={3} />
              </g>
            );
          })}
          {/* the mover and its trail */}
          {p.mover ? (
            <g opacity={mo}>
              {p.mover.trail ? <path d={line(trailPts)} fill="none" stroke={E5.amber} strokeWidth={4} strokeDasharray="4 12" strokeLinecap="round" opacity={0.85} /> : null}
              <circle cx={mpos[0]} cy={mpos[1]} r={26} fill={E5.amber} opacity={0.45} filter="url(#afGlow)" />
              {p.mover.kind === "bolt" ? (
                <g transform={`translate(${mpos[0]} ${mpos[1]})`}>
                  <circle r={13} fill={E5.steel} stroke={E5.amber} strokeWidth={3.5} />
                  <path d="M-7 0 H7 M0 -7 V7" stroke={E5.paperInk} strokeWidth={3.5} strokeLinecap="round" />
                </g>
              ) : (
                <circle cx={mpos[0]} cy={mpos[1]} r={8} fill="#FFF3C4" stroke={E5.amber} strokeWidth={3} />
              )}
            </g>
          ) : null}
        </svg>
        {p.labels.map((l) => (
          <Label key={l.key} x={labelAt[l.key][0]} y={labelAt[l.key][1]} o={ramp(frame, fps, l.at, 0.5)} text={l.text} align="left" size={TYPE.label} color={tone[l.tone ?? "ice"]} spacing={5} />
        ))}
        {p.note ? <Label x={1400} y={880} o={ramp(frame, fps, p.note.at, 0.5) * 0.9} text={p.note.text} align="left" size={TYPE.small} color={E5.slate} spacing={5} /> : null}
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_FINAL (new, for #88-#94): a low camera flying the final approach to a short runway.
// SCHEMATIC: no plan of Southampton was traced. What is real: runway 02, 1,723 m long
// (AAIB 1.10), a visual final approach (1.1), a morning in June (sun in the east = right of
// a north-north-east heading). The 3 degree path, the fields, the lights and the runway width
// are a picture. Own perspective maths: the world is in metres, the threshold at Z = 0.
// ---------------------------------------------------------------------------
export type Final3DProps = {
  fromNm: number;
  toNm: number;
  moveAt: number;
  moveSeconds: number;
  lengthM: number;
  label: { text: string; sub: string; at: number } | null;
  tag: { text: string; at: number } | null;
  sway: number; // px of slow lateral drift (hand-flown feel)
  durationSeconds: number;
};

const rnd = (i: number, j: number) => {
  const s = Math.sin(i * 127.1 + j * 311.7) * 43758.5453;
  return s - Math.floor(s);
};
const FIELDS = ["#4F7A3A", "#5E8A40", "#6C9547", "#88A254", "#A7A65C", "#3F6B36", "#77934B", "#B9AE68"];

export const Final3D: React.FC<Final3DProps> = (p) => {
  const { frame, fps, t } = useT();
  const edge = useEdge();
  const k = interpolate(frame, [p.moveAt * fps, (p.moveAt + p.moveSeconds) * fps], [0, 1], { ...clamp, easing: (x) => 1 - Math.pow(1 - x, 1.6) });
  const d = (p.fromNm + (p.toNm - p.fromNm) * k) * 1852; // metres before the threshold
  const h = d * Math.tan((3 * Math.PI) / 180) + 15;
  const F = 4200;
  const HZ = 400; // horizon line on screen
  const camX = Math.sin(t * 0.7) * p.sway * 0.02 * (d / 600) + Math.sin(t * 1.9) * 0.6;
  const roll = Math.sin(t * 0.9 + 1) * 0.5;
  const pr = (X: number, Z: number): [number, number] | null => {
    const z = Z + d;
    if (z < 30) return null;
    return [960 + (F * (X - camX)) / z, HZ + (F * h) / z];
  };
  const quad = (x0: number, z0: number, x1: number, z1: number) => {
    const c = [pr(x0, z0), pr(x1, z0), pr(x1, z1), pr(x0, z1)];
    if (c.some((q) => !q)) return null;
    return (c as [number, number][]).map((q) => `${q[0].toFixed(1)},${q[1].toFixed(1)}`).join(" ");
  };
  const L = p.lengthM;
  const W = 37 / 2;
  const fields: React.ReactNode[] = [];
  for (let j = 44; j >= -22; j--) {
    for (let i = -14; i < 14; i++) {
      const z0 = j * 420;
      const x0 = i * 520 + (rnd(i, j) - 0.5) * 120;
      const pts = quad(x0, z0, x0 + 520, z0 + 420);
      if (!pts) continue;
      const far = Math.min(1, (z0 + d) / 16000);
      fields.push(<polygon key={`${i}_${j}`} points={pts} fill={FIELDS[Math.floor(rnd(i + 3, j + 7) * FIELDS.length)]} stroke="#2F4A2A" strokeWidth={1.2 * (1 - far)} opacity={1 - far * 0.55} />);
    }
  }
  const dashes: React.ReactNode[] = [];
  for (let z = 120; z < L - 90; z += 60) {
    const q = quad(-0.6, z, 0.6, z + 30);
    if (q) dashes.push(<polygon key={z} points={q} fill="#F2F4F6" opacity={0.92} />);
  }
  const keys: React.ReactNode[] = [];
  [-14, -10.5, -7, -3.5, 3.5, 7, 10.5, 14].forEach((x, i) => {
    const a = quad(x - 1, 8, x + 1, 44);
    const b = quad(x - 1, L - 44, x + 1, L - 8);
    if (a) keys.push(<polygon key={`a${i}`} points={a} fill="#F2F4F6" />);
    if (b) keys.push(<polygon key={`b${i}`} points={b} fill="#F2F4F6" opacity={0.8} />);
  });
  [300, 450].forEach((z, i) => {
    [-9, 9].forEach((x, s) => {
      const q = quad(x - 2.5, z, x + 2.5, z + 45);
      if (q) keys.push(<polygon key={`t${i}${s}`} points={q} fill="#F2F4F6" opacity={0.9} />);
    });
  });
  const lights: React.ReactNode[] = [];
  for (let z = 0; z <= L; z += 60) {
    [-W - 2, W + 2].forEach((x, s) => {
      const q = pr(x, z);
      if (q) lights.push(<circle key={`e${z}_${s}`} cx={q[0]} cy={q[1]} r={Math.max(1.2, (F * 0.5) / (z + d))} fill="#FFF6D8" />);
    });
  }
  for (let z = -420; z < 0; z += 30) {
    const q = pr(0, z);
    if (q) lights.push(<circle key={`c${z}`} cx={q[0]} cy={q[1]} r={Math.max(1.4, (F * 0.7) / (z + d))} fill="#FFD27A" />);
  }
  for (let x = -21; x <= 21; x += 3) {
    const q = pr(x, -300);
    if (q) lights.push(<circle key={`x${x}`} cx={q[0]} cy={q[1]} r={Math.max(1.2, (F * 0.6) / (d - 300))} fill="#FFD27A" />);
  }
  const far = pr(W, L);
  const strip = quad(-W, 0, W, L);
  const shoulder = quad(-W - 60, -460, W + 60, L + 200);
  return (
    <AbsoluteFill style={{ backgroundColor: "#8FB8DA", overflow: "hidden", opacity: edge }}>
      <AbsoluteFill style={{ rotate: `${roll}deg`, scale: "1.06" }}>
        {/* sky: morning, sun low on the right */}
        <AbsoluteFill style={{ background: "linear-gradient(180deg, #3F7FBF 0%, #7FB2DC 22%, #CFE2EC 33%, #F3E6CF 37.2%)" }} />
        <AbsoluteFill style={{ background: "radial-gradient(ellipse 46% 30% at 88% 33%, rgba(255,214,150,0.95) 0%, rgba(255,190,120,0.35) 45%, rgba(0,0,0,0) 100%)" }} />
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <defs>
            <linearGradient id="f3haze" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#F1E6D0" stopOpacity="1" />
              <stop offset="18%" stopColor="#DCE3DA" stopOpacity="0.72" />
              <stop offset="55%" stopColor="#C9D8D8" stopOpacity="0.12" />
              <stop offset="100%" stopColor="#C9D8D8" stopOpacity="0" />
            </linearGradient>
            <linearGradient id="f3rwy" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#8E9499" />
              <stop offset="100%" stopColor="#5C6268" />
            </linearGradient>
            <filter id="f3glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2" /></filter>
          </defs>
          <rect x={-100} y={HZ} width={2120} height={800} fill="#567F3C" />
          {fields}
          {shoulder ? <polygon points={shoulder} fill="#6F9A4A" opacity={0.9} /> : null}
          {strip ? <polygon points={strip} fill="url(#f3rwy)" stroke="#F2F4F6" strokeWidth={2} /> : null}
          {dashes}
          {keys}
          <g filter="url(#f3glow)" opacity={0.9}>{lights}</g>
          {lights}
          {/* haze toward the horizon */}
          <rect x={-100} y={HZ - 2} width={2120} height={520} fill="url(#f3haze)" />
        </svg>
        {/* warm side light and the film vignette */}
        <AbsoluteFill style={{ background: "linear-gradient(100deg, rgba(20,60,80,0.22) 0%, rgba(0,0,0,0) 45%, rgba(255,190,110,0.20) 100%)", mixBlendMode: "soft-light" }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 75% at 50% 48%, rgba(0,0,0,0) 52%, rgba(4,10,18,0.62) 100%)" }} />
      {/* the windscreen edge of the flight deck, soft, so the view reads as from the right seat */}
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(6,10,16,0.9) 0%, rgba(6,10,16,0) 9%, rgba(6,10,16,0) 84%, rgba(6,10,16,0.92) 100%)" }} />
      {p.label && far ? (
        (() => {
          const o = ramp(frame, fps, p.label.at, 0.6);
          const lx = Math.min(1500, Math.max(1120, far[0] + 300));
          return (
            <>
              <svg width={1920} height={1080} style={{ position: "absolute", inset: 0, opacity: o }}>
                <line x1={far[0] + 10} y1={far[1]} x2={lx - 20} y2={300} stroke={E5.ice} strokeWidth={2.5} opacity={0.9} />
              </svg>
              <Label x={lx} y={236} o={o} text={p.label.text} sub={p.label.sub} align="left" size={TYPE.label} color={E5.ice} subColor={E5.ice} spacing={5} />
            </>
          );
        })()
      ) : null}
      {p.tag ? (
        <div style={{ position: "absolute", left: 110, bottom: 110, ...caps(TYPE.small, E5.ice, 5), padding: "10px 22px", border: `2px solid ${E5.iceDim}`, borderRadius: 6, background: "rgba(6,10,18,0.55)", opacity: ramp(frame, fps, p.tag.at, 0.5) }}>{p.tag.text}</div>
      ) : null}
    </AbsoluteFill>
  );
};
