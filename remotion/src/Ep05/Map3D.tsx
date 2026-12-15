import React from "react";
import { AbsoluteFill } from "remotion";
import { Grain } from "../brand/Atmosphere";
import { SAFE } from "../brand/theme";
import { caps, Label, lerp, pathOf, Tag, useEdge, useT } from "./kit";
import { COAST, PLACES5, WIGHT } from "./Maps";
import { E5, easeInOut, ramp, reveal, span, TEXT_SHADOW, TYPE } from "./style";

// ---------------------------------------------------------------------------
// RG_ROUTE in 3D: the flight as a ribbon standing on the map, seen from the west (north on the
// left, south on the right), so the climb, the drop and the approach read as a profile AND a route.
// Own perspective maths in SVG (no three.js). World units: nautical miles east / north of ORIGIN;
// heights are multiplied by EXAG, so every shot carries a "height not to scale" tag.
//
// FIXES: what is recorded (AAIB 1/92) and what is a join between records:
//   recorded  08:20 take-off Birmingham - 08:33 Didcot, 17,300 ft, heading 195 M (1.1, 1.11.2) -
//             level at 11,000 ft 148 s later (1.11.2) - 08:40 "maintaining one one zero", 150 kt -
//             08:42 passing 8,000 - 08:44 six miles west of Southampton, 6,400 ft - 08:46 seven miles
//             south-west, 5,500 ft - 08:47 3,850 ft - 08:48 1,800 ft - 08:49:30 nine miles on final,
//             heading 025 - about 08:51:30 five miles - 08:55 stopped (App A).
//   joined    everything between them, and the positions at 08:35:28 to 08:42 (dead reckoning from
//             heading and speed). One left-hand orbit was asked for at 08:41; whether it was flown is
//             not recorded, so it is not drawn.
// ---------------------------------------------------------------------------
type LL = [number, number];
type V3 = [number, number, number];
const ORIGIN: LL = [-1.4, 51.6];
const COS = Math.cos((51.6 * Math.PI) / 180);
const EXAG = 6;
const FT = EXAG / 6076;
const en = ([lon, lat]: LL): [number, number] => [(lon - ORIGIN[0]) * 60 * COS, (lat - ORIGIN[1]) * 60];
const clk = (h: number, m: number, s = 0) => h * 3600 + m * 60 + s;

const FIXES: { c: number; at: LL; ft: number }[] = [
  { c: clk(8, 20), at: PLACES5.birmingham, ft: 0 },
  { c: clk(8, 26), at: [-1.42, 52.15], ft: 8200 },
  { c: clk(8, 30), at: [-1.19, 51.84], ft: 14000 },
  { c: clk(8, 33), at: PLACES5.didcot, ft: 17300 },
  { c: clk(8, 35, 28), at: [-1.318, 51.36], ft: 11000 },
  { c: clk(8, 40), at: [-1.405, 51.13], ft: 11000 },
  { c: clk(8, 42), at: [-1.465, 51.04], ft: 8000 },
  { c: clk(8, 44), at: [-1.516, 50.95], ft: 6400 },
  { c: clk(8, 46), at: [-1.505, 50.867], ft: 5500 },
  { c: clk(8, 47), at: [-1.515, 50.81], ft: 3850 },
  { c: clk(8, 48), at: [-1.495, 50.768], ft: 1800 },
  { c: clk(8, 48, 45), at: [-1.46, 50.772], ft: 1800 },
  { c: clk(8, 49, 30), at: [-1.439, 50.808], ft: 1800 },
  { c: clk(8, 51, 30), at: [-1.402, 50.872], ft: 1400 },
  { c: clk(8, 55), at: PLACES5.southampton, ft: 0 },
];
const BANG = clk(8, 33);

// Monotone cubic (Fritsch-Carlson style tangents): smooth, never overshoots a recorded value.
const tangents = (ys: number[]) =>
  ys.map((y, i) => {
    if (i === 0 || i === ys.length - 1) return 0;
    const h0 = FIXES[i].c - FIXES[i - 1].c;
    const h1 = FIXES[i + 1].c - FIXES[i].c;
    const d0 = (y - ys[i - 1]) / h0;
    const d1 = (ys[i + 1] - y) / h1;
    if (d0 * d1 <= 0) return 0;
    return (3 * (h0 + h1)) / ((2 * h1 + h0) / d0 + (h1 + 2 * h0) / d1);
  });
const slopes = (ys: number[]) =>
  ys.map((_, i) => {
    const a = Math.max(0, i - 1);
    const b = Math.min(ys.length - 1, i + 1);
    return (ys[b] - ys[a]) / (FIXES[b].c - FIXES[a].c);
  });
const E_ = FIXES.map((f) => en(f.at)[0]);
const N_ = FIXES.map((f) => en(f.at)[1]);
const Z_ = FIXES.map((f) => f.ft);
const ME = slopes(E_);
const MN = slopes(N_);
const MZ = tangents(Z_);
export const flightAt = (clock: number): { p: V3; ft: number } => {
  const c = Math.min(FIXES[FIXES.length - 1].c, Math.max(FIXES[0].c, clock));
  let i = 0;
  while (i < FIXES.length - 2 && c > FIXES[i + 1].c) i++;
  const h = FIXES[i + 1].c - FIXES[i].c;
  const u = (c - FIXES[i].c) / h;
  const u2 = u * u;
  const u3 = u2 * u;
  const H = (y: number[], m: number[]) => (2 * u3 - 3 * u2 + 1) * y[i] + (u3 - 2 * u2 + u) * h * m[i] + (-2 * u3 + 3 * u2) * y[i + 1] + (u3 - u2) * h * m[i + 1];
  const ft = Math.max(0, H(Z_, MZ));
  return { p: [H(E_, ME), H(N_, MN), ft * FT], ft };
};

// The near continent, very simplified, only as a hazy far shore.
const FRANCE: LL[] = [[4.6, 52.6], [4.1, 52.0], [3.4, 51.5], [2.9, 51.23], [2.37, 51.05], [1.85, 50.97], [1.58, 50.87], [1.6, 50.5], [1.55, 50.2], [1.08, 49.93], [0.3, 49.72], [0.1, 49.48], [-0.4, 49.33], [-1.1, 49.36], [-1.27, 49.68], [-1.94, 49.72], [-1.8, 49.3], [-1.6, 48.7], [6, 48.5], [6, 52.6]];

// The aircraft: a small One-Eleven-like solid (x forward, y left, z up), about 10 units long.
const ring = (x: number, r: number, z = 0): V3[] => Array.from({ length: 8 }, (_, i) => [x, r * Math.cos((i * Math.PI) / 4), z + r * Math.sin((i * Math.PI) / 4)]);
const PLANE: V3[][] = (() => {
  const rs = [ring(5, 0.08, -0.1), ring(4.3, 0.42, -0.03), ring(3.2, 0.58), ring(-2.6, 0.58), ring(-4.6, 0.2, 0.25)];
  const f: V3[][] = [];
  for (let k = 0; k < rs.length - 1; k++) for (let i = 0; i < 8; i++) f.push([rs[k][i], rs[k][(i + 1) % 8], rs[k + 1][(i + 1) % 8], rs[k + 1][i]]);
  for (const s of [1, -1]) {
    f.push([[0.9, 0.5 * s, -0.3], [-1.7, 4.6 * s, 0.05], [-2.4, 4.6 * s, 0.05], [-1.4, 0.5 * s, -0.3]]); // wing
    f.push([[-4.0, 0, 2.15], [-4.75, 1.75 * s, 2.2], [-5.2, 1.75 * s, 2.2], [-5.0, 0, 2.15]]); // tailplane
    const a = ring(-1.9, 0.33, 0.15).map(([x, y, z]) => [x, y + 0.98 * s, z] as V3);
    const b = ring(-3.4, 0.26, 0.15).map(([x, y, z]) => [x, y + 0.98 * s, z] as V3);
    for (let i = 0; i < 8; i++) f.push([a[i], a[(i + 1) % 8], b[(i + 1) % 8], b[i]]);
  }
  f.push([[-2.9, 0, 0.5], [-4.1, 0, 2.2], [-5.1, 0, 2.2], [-4.6, 0, 0.35]]); // fin
  return f;
})();

type Cam = { lon: number; lat: number; ft: number; az: number; tilt: number; dist: number };
export type Map3DProps = {
  // looks AT a point (lon, lat, height), towards bearing `az`, tilted down by `tilt`, from `dist` nm
  camera: { from: Cam; to: Cam; at: number; seconds: number };
  // the aircraft flies from one local clock time to another (seconds after midnight)
  fly: { from: number; to: number; at: number; seconds: number };
  places: { name: string; at: LL; showAt: number; side: "left" | "right" | "below"; tone: "ice" | "amber" | "dim" }[];
  // a post from the ground up to the ribbon, with the height at that moment
  posts: { clock: number; text: string; sub: string | null; at: number; side: "left" | "right" | "above"; tone: "ice" | "amber" }[];
  // ground lines (options, or the planned route); `fromPlane` starts under the aircraft
  legs: { from: LL; to: LL; fromPlane: boolean; at: number; seconds: number; solidAt: number | null; fadeAt: number | null; tone: "ice" | "amber" | "dim"; arrow: boolean; label: { text: string; at: number } | null }[];
  readout: boolean; // running clock and altitude, top left (off when the HUD overlay is used)
  chips: { text: string; at: number; x: number; y: number; quote: boolean }[];
  stamps: { text: string; at: number }[];
  planeSize: number;
  tag: string;
  durationSeconds: number;
};

const F = 1700;
const NEAR = 2;
const rad = (d: number) => (d * Math.PI) / 180;
const two = (n: number) => String(Math.floor(n)).padStart(2, "0");

export const Map3D: React.FC<Map3DProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge();
  const cu = span(frame, fps, p.camera.at, p.camera.at + p.camera.seconds, easeInOut);
  const mix = (k: keyof Cam) => lerp(p.camera.from[k], p.camera.to[k], cu);
  const az = rad(mix("az"));
  const tilt = rad(mix("tilt"));
  const [te, tn] = en([mix("lon"), mix("lat")]);
  const fwd: V3 = [Math.sin(az) * Math.cos(tilt), Math.cos(az) * Math.cos(tilt), -Math.sin(tilt)];
  const right: V3 = [Math.cos(az), -Math.sin(az), 0];
  const up: V3 = [Math.sin(az) * Math.sin(tilt), Math.cos(az) * Math.sin(tilt), Math.cos(tilt)];
  const dist = mix("dist");
  const eye: V3 = [te - fwd[0] * dist, tn - fwd[1] * dist, mix("ft") * FT - fwd[2] * dist];
  const view = (v: V3): V3 => {
    const d: V3 = [v[0] - eye[0], v[1] - eye[1], v[2] - eye[2]];
    const dot = (a: V3) => a[0] * d[0] + a[1] * d[1] + a[2] * d[2];
    return [dot(right), dot(up), dot(fwd)];
  };
  const scr = (c: V3): [number, number] => [960 + (F * c[0]) / c[2], 540 - (F * c[1]) / c[2]];
  const P = (v: V3): [number, number] => {
    const c = view(v);
    return scr([c[0], c[1], Math.max(NEAR, c[2])]);
  };
  // polygon or line clipped against the near plane
  const clip = (pts: V3[], close: boolean): [number, number][] => {
    const c = pts.map(view);
    const out: V3[] = [];
    for (let i = 0; i < c.length; i++) {
      const a = c[i];
      if (a[2] >= NEAR) out.push(a);
      if (i === c.length - 1 && !close) break;
      const b = c[(i + 1) % c.length];
      if (a[2] >= NEAR !== b[2] >= NEAR) {
        const k = (NEAR - a[2]) / (b[2] - a[2]);
        out.push([lerp(a[0], b[0], k), lerp(a[1], b[1], k), NEAR]);
      }
    }
    return out.map(scr);
  };
  const ground = (ll: LL, z = 0): V3 => [...en(ll), z];
  const poly = (pts: V3[], close = true) => {
    const c = clip(pts, close);
    return c.length > 1 ? pathOf(c, close) : "";
  };
  const horizon = 540 - F * Math.tan(tilt);

  // the flight so far
  const now = lerp(p.fly.from, p.fly.to, span(frame, fps, p.fly.at, p.fly.at + p.fly.seconds, easeInOut));
  const here = flightAt(now);
  const t0 = FIXES[0].c;
  const sample = (a: number, b: number) => {
    if (b <= a) return [];
    const n = Math.max(2, Math.ceil((b - a) / 8));
    return Array.from({ length: n + 1 }, (_, i) => flightAt(lerp(a, b, i / n)).p);
  };
  const before = sample(t0, Math.min(now, BANG));
  const after = sample(BANG, now);
  const curtain = (pts: V3[], k: number) => poly([...pts, ...[...pts].reverse().map(([e, n, z]) => [e, n, z * k] as V3)]);
  const drop = (pts: V3[]) => pts.map(([e, n]) => [e, n, 0] as V3);
  // top of the ribbon: a flat strip, 0.5 nm wide, so it has a surface in 3D
  const strip = (pts: V3[]) => {
    const side = (s: number) =>
      pts.map((q, i) => {
        const a = pts[Math.max(0, i - 1)];
        const b = pts[Math.min(pts.length - 1, i + 1)];
        const l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1;
        return [q[0] + ((b[1] - a[1]) / l) * s, q[1] - ((b[0] - a[0]) / l) * s, q[2]] as V3;
      });
    return poly([...side(0.28), ...side(-0.28).reverse()]);
  };
  const minutes: number[] = [];
  for (let c = t0 + 60; c < now; c += 60) minutes.push(c);

  // the aircraft, turned to its track and (gently) to its climb or dive
  const a = flightAt(Math.max(t0, now - 6)).p;
  const b = flightAt(Math.min(FIXES[FIXES.length - 1].c, now + 6)).p;
  const hd = Math.atan2(b[0] - a[0], b[1] - a[1]);
  const pt = Math.atan2(b[2] - a[2], Math.hypot(b[0] - a[0], b[1] - a[1]) || 1) * 0.6;
  const hPrev = flightAt(Math.max(t0, now - 20)).p;
  const hNext = flightAt(now + 20).p;
  const turn = Math.atan2(hNext[0] - here.p[0], hNext[1] - here.p[1]) - Math.atan2(here.p[0] - hPrev[0], here.p[1] - hPrev[1]);
  const roll = Math.max(-0.45, Math.min(0.45, Math.atan2(Math.sin(turn), Math.cos(turn)) * 0.8));
  // size follows the distance, so the aircraft stays readable in every shot
  const depth = Math.max(NEAR, view(here.p)[2]);
  const s = (p.planeSize * depth) / F / 10;
  const toWorld = ([x, y, z]: V3, lift = 0): V3 => {
    const y1 = y * Math.cos(roll) - z * Math.sin(roll) * -1;
    const z1 = z * Math.cos(roll) - y * Math.sin(roll);
    const x2 = x * Math.cos(pt) - z1 * Math.sin(pt);
    const z2 = x * Math.sin(pt) + z1 * Math.cos(pt);
    return [here.p[0] + s * (x2 * Math.sin(hd) - y1 * Math.cos(hd)), here.p[1] + s * (x2 * Math.cos(hd) + y1 * Math.sin(hd)), here.p[2] + s * z2 + lift];
  };
  const faces = PLANE.map((f) => {
    const w = f.map((v) => toWorld(v));
    const u = w[1].map((v, i) => v - w[0][i]);
    const v = w[3].map((q, i) => q - w[0][i]);
    const n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]];
    const l = Math.hypot(...n) || 1;
    const facing = n[0] * (eye[0] - w[0][0]) + n[1] * (eye[1] - w[0][1]) + n[2] * (eye[2] - w[0][2]) < 0 ? -1 : 1;
    const nn = n.map((q) => (q / l) * facing);
    const lit = Math.max(0, nn[0] * 0.35 + nn[1] * -0.1 + nn[2] * 0.93);
    return { w, d: w.reduce((m, q) => m + view(q)[2], 0) / w.length, lit };
  }).sort((q, r) => r.d - q.d);

  const tone = { ice: E5.ice, amber: E5.amber, dim: E5.slate };
  const clockText = `${two(now / 3600)}:${two((now / 60) % 60)}:${two(now % 60)}`;
  const altText = (Math.round(here.ft / 50) * 50).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
  const RIBBON = [
    { pts: before, color: "#9CC4EE", id: "b" },
    { pts: after, color: E5.amber, id: "a" },
  ].filter((r) => r.pts.length > 1);

  return (
    <AbsoluteFill style={{ background: E5.night, overflow: "hidden" }}>
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <defs>
            <linearGradient id="m3sky" x1="0" y1={horizon - 420} x2="0" y2={horizon} gradientUnits="userSpaceOnUse">
              <stop offset="0" stopColor="#0B1730" />
              <stop offset="0.6" stopColor="#2A4A74" />
              <stop offset="1" stopColor="#E0B98C" />
            </linearGradient>
            <linearGradient id="m3sea" x1="0" y1={horizon} x2="0" y2="1080" gradientUnits="userSpaceOnUse">
              <stop offset="0" stopColor="#5F7796" />
              <stop offset="0.12" stopColor="#20395C" />
              <stop offset="0.5" stopColor="#0D1C36" />
              <stop offset="1" stopColor="#081226" />
            </linearGradient>
            <linearGradient id="m3land" x1="0" y1={horizon} x2="0" y2="1080" gradientUnits="userSpaceOnUse">
              <stop offset="0" stopColor="#7088A4" />
              <stop offset="0.15" stopColor="#41597A" />
              <stop offset="0.5" stopColor="#2A4060" />
              <stop offset="1" stopColor="#1C2E4A" />
            </linearGradient>
            <linearGradient id="m3haze" x1="0" y1={horizon} x2="0" y2={horizon + 260} gradientUnits="userSpaceOnUse">
              <stop offset="0" stopColor="#E0B98C" stopOpacity="1" />
              <stop offset="0.25" stopColor="#8FA3BA" stopOpacity="0.4" />
              <stop offset="1" stopColor="#4A6484" stopOpacity="0" />
            </linearGradient>
            <filter id="m3soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5" /></filter>
            <filter id="m3glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9" /></filter>
          </defs>
          <rect x={0} y={0} width={1920} height={Math.max(0, horizon + 1)} fill="url(#m3sky)" />
          <rect x={0} y={horizon} width={1920} height={1080 - Math.min(0, horizon) + 400} fill="url(#m3sea)" />
          <path d={poly(FRANCE.map((q) => ground(q)))} fill="url(#m3land)" opacity={0.8} />
          {/* the land as a thin slab: a few dark copies below, then the lit top */}
          {[COAST, WIGHT].map((c, k) => (
            <g key={k}>
              {[-0.9, -0.6, -0.3].map((z) => <path key={z} d={poly(c.map((q) => ground(q, z)))} fill="#0A1426" stroke="#0A1426" strokeWidth={2} />)}
              <path d={poly(c.map((q) => ground(q)))} fill="url(#m3land)" stroke="#8FB1D8" strokeWidth={2} strokeLinejoin="round" />
            </g>
          ))}
          {/* a 10-mile grid, for scale and depth */}
          <g stroke="#A9C6E6" strokeWidth={1} opacity={0.11} fill="none">
            {Array.from({ length: 31 }, (_, i) => -150 + i * 10).map((q) => (
              <React.Fragment key={q}>
                <path d={poly([[q, -150, 0], [q, 130, 0]], false)} />
                <path d={poly([[-150, q, 0], [200, q, 0]], false)} />
              </React.Fragment>
            ))}
          </g>
          <rect x={0} y={horizon} width={1920} height={260} fill="url(#m3haze)" />
          {/* ground lines: the planned route, or the options */}
          {p.legs.map((l, i) => {
            const g = span(frame, fps, l.at, l.at + l.seconds, easeInOut);
            if (g <= 0) return null;
            const A: V3 = l.fromPlane ? [here.p[0], here.p[1], 0] : ground(l.from);
            const B = ground(l.to);
            const at = (k: number): V3 => [lerp(A[0], B[0], k), lerp(A[1], B[1], k), 0];
            const solid = l.solidAt !== null ? ramp(frame, fps, l.solidAt, 0.5) : 0;
            const o = 1 - (l.fadeAt !== null ? ramp(frame, fps, l.fadeAt, 0.6) * 0.8 : 0);
            const L = Math.hypot(B[0] - A[0], B[1] - A[1]) || 1;
            const dir = [(B[0] - A[0]) / L, (B[1] - A[1]) / L];
            const h = 3.2;
            const tip = (sg: number): V3 => [B[0] - dir[0] * h + dir[1] * sg * h * 0.45, B[1] - dir[1] * h - dir[0] * sg * h * 0.45, 0];
            return (
              <g key={i} fill="none" strokeLinecap="round" opacity={o}>
                <path d={poly([A, at(g)], false)} stroke={tone[l.tone]} strokeWidth={5} strokeDasharray="3 15" opacity={1 - solid} />
                {solid > 0 ? <path d={poly([A, at(g)], false)} stroke={tone[l.tone]} strokeWidth={7} opacity={solid} /> : null}
                {l.arrow && g > 0.97 ? <path d={poly([tip(1), B, tip(-1)], false)} stroke={tone[l.tone]} strokeWidth={6} strokeLinejoin="round" /> : null}
              </g>
            );
          })}
          {/* places: a ring lying on the ground */}
          {p.places.map((q) => {
            const c = ground(q.at);
            const disc = (r: number) => poly(Array.from({ length: 28 }, (_, i) => [c[0] + r * Math.cos((i * Math.PI) / 14), c[1] + r * Math.sin((i * Math.PI) / 14), 0] as V3));
            const r = (Math.max(NEAR, view(c)[2]) / F) * 22;
            return (
              <g key={q.name} opacity={ramp(frame, fps, q.showAt, 0.4)}>
                <path d={disc(r)} fill="none" stroke={tone[q.tone]} strokeWidth={2.5} opacity={0.8} />
                <path d={disc(r * 0.4)} fill={tone[q.tone]} />
              </g>
            );
          })}
          {/* the ribbon: shadow, curtain (denser near the flight path), minute marks, bright top */}
          {RIBBON.map((r) => <path key={`s${r.id}`} d={poly(drop(r.pts), false)} fill="none" stroke="#020712" strokeWidth={9} opacity={0.55} strokeLinejoin="round" filter="url(#m3soft)" />)}
          {RIBBON.map((r) => (
            <g key={`c${r.id}`} fill={r.color}>
              <path d={curtain(r.pts, 0)} opacity={0.15} />
              <path d={curtain(r.pts, 0.45)} opacity={0.1} />
              <path d={curtain(r.pts, 0.75)} opacity={0.13} />
              <path d={curtain(r.pts, 0.92)} opacity={0.17} />
            </g>
          ))}
          {minutes.map((c) => {
            const q = flightAt(c).p;
            return <path key={c} d={poly([[q[0], q[1], 0], q], false)} stroke={c <= BANG ? "#9CC4EE" : E5.amber} strokeWidth={1.5} opacity={0.35} />;
          })}
          {RIBBON.map((r) => (
            <g key={`t${r.id}`}>
              <path d={poly(r.pts, false)} fill="none" stroke={r.color} strokeWidth={14} opacity={0.35} strokeLinejoin="round" filter="url(#m3glow)" />
              <path d={strip(r.pts)} fill={r.color} stroke={r.color} strokeWidth={3} strokeLinejoin="round" />
              <path d={poly(r.pts, false)} fill="none" stroke="#FFFFFF" strokeWidth={1.8} opacity={0.65} strokeLinejoin="round" />
            </g>
          ))}
          {/* posts */}
          {p.posts.map((q) => {
            const top = flightAt(q.clock).p;
            const o = ramp(frame, fps, q.at, 0.4);
            const [x, y] = P(top);
            return (
              <g key={q.clock} opacity={o} stroke={tone[q.tone]}>
                <path d={poly([[top[0], top[1], 0], top], false)} strokeWidth={3} />
                <circle cx={x} cy={y} r={9} fill={E5.night} strokeWidth={4} />
              </g>
            );
          })}
          {/* the aircraft and its shadow on the ground */}
          {p.planeSize > 0 ? (
            <g opacity={ramp(frame, fps, p.fly.at - 0.3, 0.3)}>
              <g fill="#020712" opacity={0.4} filter="url(#m3soft)">
                {PLANE.slice(32).map((f, i) => <path key={i} d={poly(f.map((v) => { const w = toWorld(v); return [w[0], w[1], 0] as V3; }))} />)}
              </g>
              {faces.map((f, i) => {
                const g = Math.round(118 + 137 * f.lit);
                const c = `rgb(${g}, ${Math.round(g * 0.985)}, ${Math.round(g * 0.95 + 8)})`;
                return <path key={i} d={poly(f.w)} fill={c} stroke={c} strokeWidth={0.8} strokeLinejoin="round" />;
              })}
            </g>
          ) : null}
        </svg>
        {/* a warm sun beyond the eastern horizon */}
        <AbsoluteFill style={{ background: `radial-gradient(ellipse 700px 260px at 62% ${horizon}px, rgba(255,205,140,0.5) 0%, rgba(255,180,110,0.16) 45%, rgba(0,0,0,0) 100%)`, mixBlendMode: "screen" }} />
        <AbsoluteFill style={{ pointerEvents: "none", background: "radial-gradient(ellipse 80% 76% at 50% 48%, rgba(0,0,0,0) 55%, rgba(0,4,12,0.6) 100%)" }} />

        {p.places.map((q) => {
          const [x, y] = P(ground(q.at));
          const below = q.side === "below";
          return <Label key={q.name} x={below ? x : q.side === "left" ? x - 36 : x + 36} y={below ? y + 24 : y - 18} o={ramp(frame, fps, q.showAt + 0.1, 0.4)} text={q.name} align={below ? "center" : q.side === "left" ? "right" : "left"} size={TYPE.body - 2} color={tone[q.tone]} spacing={5} />;
        })}
        {p.posts.map((q) => {
          const [x, y] = P(flightAt(q.clock).p);
          const above = q.side === "above";
          return <Label key={q.clock} x={above ? x : q.side === "left" ? x - 30 : x + (q.clock === p.fly.to ? 30 + p.planeSize * 0.55 : 30)} y={above ? y - (q.sub ? 150 : 106) : y - 34} o={ramp(frame, fps, q.at + 0.1, 0.4)} text={q.text} sub={q.sub ?? undefined} subColor={E5.ice} align={above ? "center" : q.side === "left" ? "right" : "left"} size={TYPE.label} color={tone[q.tone]} spacing={2} />;
        })}
        {p.legs.map((l, i) => {
          if (!l.label) return null;
          const [x, y] = P(ground(l.to));
          return <Label key={i} x={x} y={y + 30} o={ramp(frame, fps, l.label.at, 0.4)} text={l.label.text} align="center" size={TYPE.label} color={tone[l.tone]} spacing={6} />;
        })}
        {p.chips.map((c, i) => (
          <div key={i} style={{ position: "absolute", left: c.x, top: c.y, padding: "14px 30px", borderRadius: 44, border: `2px solid ${c.quote ? E5.amber : E5.slate}`, background: "rgba(6,10,18,0.78)", ...caps(TYPE.body, E5.ice, c.quote ? 1 : 4), textTransform: c.quote ? "none" : "uppercase", ...reveal(ramp(frame, fps, c.at, 0.5), 12, 6) }}>
            {c.quote ? `“${c.text}”` : c.text}
          </div>
        ))}
        {p.readout ? (
          <div style={{ position: "absolute", left: SAFE.x + 30, top: SAFE.y - 10, padding: "14px 26px 16px 22px", borderLeft: `3px solid ${E5.amber}`, background: "linear-gradient(90deg, rgba(6,10,18,0.72), rgba(6,10,18,0.12))", textShadow: TEXT_SHADOW }}>
            <div style={{ ...caps(58, E5.ice, 1), lineHeight: 1.05 }}>{clockText}</div>
            <div style={{ ...caps(40, E5.iceDim, 1), marginTop: 4 }}>{altText}<span style={{ fontSize: 30, letterSpacing: 4, marginLeft: 10, fontWeight: 400 }}>FT</span></div>
          </div>
        ) : null}
        <div style={{ position: "absolute", left: SAFE.x + 40, top: SAFE.y }}>
          {p.stamps.map((q, i) => (
            <div key={i} style={{ ...caps(TYPE.label, i === p.stamps.length - 1 && p.stamps.length > 1 ? E5.amber : E5.ice, 8), marginBottom: 14, textShadow: TEXT_SHADOW, ...reveal(ramp(frame, fps, q.at, 0.4), 10, 6) }}>{q.text}</div>
          ))}
        </div>
        <Tag text={p.tag} o={ramp(frame, fps, 0.6, 0.5)} />
      </AbsoluteFill>
      <Grain opacity={0.04} />
    </AbsoluteFill>
  );
};
