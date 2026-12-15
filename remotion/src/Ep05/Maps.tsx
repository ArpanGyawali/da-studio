import React from "react";
import { AbsoluteFill, interpolate, random } from "remotion";
import { Grain } from "../brand/Atmosphere";
import { clamp, DATA_FONT, SAFE } from "../brand/theme";
import { caps, Ground, Label, lerp, pathOf, useEdge, useT } from "./kit";
import { E5, ease, easeInOut, ramp, reveal, span, TEXT_SHADOW, TYPE } from "./style";

// A One-Eleven from above (rear engines, T-tail), nose up, about 100 units long.
export const PlaneTop: React.FC<{ x: number; y: number; deg: number; scale?: number; color?: string; opacity?: number }> = ({ x, y, deg, scale = 1, color = E5.ice, opacity = 1 }) => (
  <g transform={`translate(${x} ${y}) rotate(${deg}) scale(${scale})`} opacity={opacity} fill={color}>
    <path d="M 0 -50 Q 7 -40 7 -24 V 30 Q 7 44 0 50 Q -7 44 -7 30 V -24 Q -7 -40 0 -50 Z" />
    <path d="M -7 -8 L -46 14 V 22 L -7 12 Z M 7 -8 L 46 14 V 22 L 7 12 Z" />
    <rect x={-15} y={18} width={7} height={18} rx={3} />
    <rect x={8} y={18} width={7} height={18} rx={3} />
    <path d="M -18 40 H 18 V 46 H -18 Z" />
  </g>
);

// A One-Eleven from the side, nose left, about 600 x 150 units (origin at the nose tip height).
export const PLANE_SIDE = "M 0 60 Q 30 22 110 18 H 470 L 548 -58 H 600 V -44 H 572 L 548 18 Q 580 30 600 46 Q 560 70 470 78 H 90 Q 30 78 0 60 Z";

// ---------------------------------------------------------------------------
// RG_SECTOR (#76): a radar-style sector display with its own clock. 5390 in amber; the
// other callsigns are the real ones from the transcript (Appendix A), still being worked.
// Their positions and tracks are not known and are only a picture of a busy sector. The
// controller's call stacks up, unanswered.
// ---------------------------------------------------------------------------
export type SectorProps = {
  clockFrom: number; // seconds after midnight, local
  clockTo: number;
  callsigns: string[];
  own: string;
  calls: { text: string; at: number }[];
  noReply: string;
  durationSeconds: number;
};

export const Sector: React.FC<SectorProps> = (p) => {
  const { frame, fps, t, secs } = useT();
  const edge = useEdge(0.4, 0.5);
  const cx = 760;
  const cy = 560;
  const clock = lerp(p.clockFrom, p.clockTo, t / secs);
  const pad = (n: number) => String(Math.floor(n)).padStart(2, "0");
  const sweep = (t * 60) % 360;
  const blip = (name: string, i: number, own: boolean) => {
    const a0 = own ? 1.7 : random(`sa-${i}`) * Math.PI * 2;
    const r0 = own ? 70 : 190 + random(`sr-${i}`) * 300;
    const hdg = own ? Math.PI * 0.53 : random(`sh-${i}`) * Math.PI * 2;
    const v = own ? 9 : 13 + random(`sv-${i}`) * 9;
    const x = cx + Math.cos(a0) * r0 + Math.cos(hdg) * v * t;
    const y = cy + Math.sin(a0) * r0 * 0.82 + Math.sin(hdg) * v * t;
    const col = own ? E5.amber : E5.radar;
    const o = ramp(frame, fps, own ? 0.2 : 0.2 + i * 0.12, 0.4);
    const lx = x + (i % 2 ? -1 : 1) * 46;
    return (
      <g key={name} opacity={o}>
        {[1, 2, 3, 4].map((k) => (
          <circle key={k} cx={x - Math.cos(hdg) * k * 15} cy={y - Math.sin(hdg) * k * 15} r={3.2} fill={col} opacity={0.55 - k * 0.11} />
        ))}
        <rect x={x - 8} y={y - 8} width={16} height={16} fill="none" stroke={col} strokeWidth={own ? 4 : 3} />
        <line x1={x} y1={y} x2={lx} y2={y - 34} stroke={col} strokeWidth={2} opacity={0.7} />
        <text x={lx + (i % 2 ? -8 : 8)} y={y - 40} textAnchor={i % 2 ? "end" : "start"} fontFamily={DATA_FONT} fontWeight={600} fontSize={own ? 40 : 31} letterSpacing={2} fill={col} style={{ fontVariantNumeric: "lining-nums tabular-nums" }}>
          {name}
        </text>
      </g>
    );
  };
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 90% 90% at 40% 52%, #0B1C1C 0%, #050B0F 70%)", overflow: "hidden" }}>
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          {[160, 320, 480, 640].map((r) => (
            <ellipse key={r} cx={cx} cy={cy} rx={r} ry={r * 0.82} fill="none" stroke={E5.radar} strokeWidth={1.5} opacity={0.16} />
          ))}
          <line x1={cx - 700} y1={cy} x2={cx + 700} y2={cy} stroke={E5.radar} strokeWidth={1.5} opacity={0.1} />
          <line x1={cx} y1={cy - 560} x2={cx} y2={cy + 560} stroke={E5.radar} strokeWidth={1.5} opacity={0.1} />
          <path d={`M ${cx} ${cy} L ${cx + 900 * Math.cos((sweep * Math.PI) / 180)} ${cy + 900 * Math.sin((sweep * Math.PI) / 180)}`} stroke={E5.radar} strokeWidth={3} opacity={0.14} />
          {p.callsigns.map((c, i) => blip(c, i, false))}
          {blip(p.own, 99, true)}
        </svg>
        <div style={{ position: "absolute", right: SAFE.x + 40, top: SAFE.y, textAlign: "right", fontFamily: DATA_FONT, fontWeight: 600, fontSize: 84, letterSpacing: 2, color: E5.ice, fontVariantNumeric: "lining-nums tabular-nums", textShadow: TEXT_SHADOW }}>
          {pad((clock / 3600) % 24)}:{pad((clock / 60) % 60)}
        </div>
        <div style={{ position: "absolute", right: SAFE.x + 40, top: 300, width: 760 }}>
          {p.calls.map((c, i) => {
            const o = ramp(frame, fps, c.at, 0.4);
            const nr = ramp(frame, fps, c.at + 1.0, 0.4);
            return (
              <div key={i} style={{ marginBottom: 26, textAlign: "right", ...reveal(o, 10, 4) }}>
                <div style={caps(TYPE.body, E5.iceDim, 2)}>“{c.text}”</div>
                <div style={{ ...caps(TYPE.small, E5.slateDark, 6), marginTop: 6, opacity: nr, color: E5.slate }}>{p.noReply}</div>
              </div>
            );
          })}
        </div>
      </AbsoluteFill>
      <AbsoluteFill style={{ pointerEvents: "none", background: "radial-gradient(ellipse 78% 72% at 50% 48%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.7) 100%)" }} />
      <AbsoluteFill style={{ pointerEvents: "none", background: "repeating-linear-gradient(0deg, rgba(255,255,255,0.02) 0px, rgba(255,255,255,0.02) 1px, rgba(0,0,0,0) 2px, rgba(0,0,0,0) 4px)" }} />
      <Grain opacity={0.05} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// RG_ROUTE: southern England and Wales, drawn (a simplified coast, not a survey map).
// Places by longitude / latitude. Legs draw; the aircraft follows `track`.
// ---------------------------------------------------------------------------
type LL = [number, number]; // lon, lat
export const COAST: LL[] = [
  [-3.1, 53.6], [-3.1, 53.25], [-3.5, 53.32], [-3.83, 53.33], [-4.13, 53.23], [-4.28, 53.14], [-4.75, 52.79], [-4.42, 52.88], [-4.13, 52.92], [-4.05, 52.72], [-4.09, 52.41], [-4.66, 52.11], [-4.98, 52.01], [-5.31, 51.9], [-5.15, 51.69], [-4.93, 51.6], [-4.7, 51.67], [-4.37, 51.74], [-4.31, 51.56], [-3.94, 51.62], [-3.7, 51.48], [-3.27, 51.39], [-3.17, 51.47], [-2.99, 51.55], [-2.67, 51.63], [-2.63, 51.6], [-2.71, 51.5], [-2.86, 51.44], [-2.98, 51.35], [-3.0, 51.24], [-3.1, 51.2], [-3.47, 51.21], [-4.12, 51.21], [-4.22, 51.07], [-4.53, 51.02], [-4.55, 50.83], [-4.94, 50.55], [-5.08, 50.42], [-5.48, 50.22], [-5.71, 50.07], [-5.2, 49.96], [-5.05, 50.15], [-4.8, 50.22], [-4.63, 50.33], [-4.14, 50.36], [-3.64, 50.22], [-3.57, 50.35], [-3.52, 50.45], [-3.41, 50.62], [-2.93, 50.72], [-2.46, 50.51], [-2.45, 50.61], [-2.25, 50.62], [-2.06, 50.58], [-1.95, 50.61], [-1.95, 50.71], [-1.87, 50.72], [-1.75, 50.71], [-1.55, 50.71], [-1.53, 50.76], [-1.31, 50.82], [-1.42, 50.9], [-1.31, 50.85], [-1.2, 50.8], [-1.09, 50.79], [-0.97, 50.78], [-0.79, 50.72], [-0.67, 50.78], [-0.37, 50.81], [-0.14, 50.82], [0.1, 50.77], [0.24, 50.74], [0.29, 50.77], [0.58, 50.85], [0.77, 50.93], [0.97, 50.91], [1.08, 51.07], [1.18, 51.08], [1.32, 51.13], [1.4, 51.22], [1.42, 51.33], [1.44, 51.37], [1.38, 51.39], [1.13, 51.37], [1.02, 51.36], [0.9, 51.42], [0.76, 51.44], [0.37, 51.44], [0.36, 51.46], [0.58, 51.52], [0.71, 51.53], [0.8, 51.53], [0.95, 51.6], [0.9, 51.74], [0.93, 51.78], [1.15, 51.79], [1.29, 51.86], [1.29, 51.94], [1.35, 51.96], [1.58, 52.08], [1.6, 52.15], [1.68, 52.33], [1.76, 52.48], [1.74, 52.61], [1.53, 52.82], [1.3, 52.93], [1.02, 52.96], [0.49, 52.94], [0.4, 52.78], [0.2, 52.82], [0.05, 52.93], [0.34, 53.1], [0.34, 53.14], [0.26, 53.34], [0.15, 53.6],
];
export const WIGHT: LL[] = [[-1.59, 50.66], [-1.45, 50.71], [-1.3, 50.76], [-1.16, 50.73], [-1.07, 50.69], [-1.17, 50.61], [-1.3, 50.58], [-1.45, 50.63]];
export const PLACES5 = {
  birmingham: [-1.748, 52.454] as LL,
  didcot: [-1.241, 51.606] as LL,
  cholsey: [-1.154, 51.574] as LL,
  southampton: [-1.357, 50.95] as LL,
  gatwick: [-0.19, 51.148] as LL,
};

type MapCam = { lon: number; lat: number; scale: number }; // scale = px per degree of latitude
export type Route05Props = {
  camera: { from: MapCam; to: MapCam; at: number; seconds: number };
  places: { name: string; at: LL; showAt: number; side: "left" | "right"; tone: "ice" | "amber" | "dim" }[];
  legs: { from: LL; to: LL; at: number; seconds: number; dashed: boolean; solidAt: number | null; tone: "ice" | "amber" | "dim"; arrow: boolean; label: { text: string; at: number } | null }[];
  track: { path: LL[]; at: number; seconds: number } | null;
  pin: { at: LL; text: string; showAt: number } | null;
  chips: { text: string; at: number; x: number; y: number; quote: boolean }[];
  stamps: { text: string; at: number }[];
  durationSeconds: number;
};

const KX = Math.cos((51.6 * Math.PI) / 180);

export const Route05: React.FC<Route05Props> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge();
  const u = span(frame, fps, p.camera.at, p.camera.at + p.camera.seconds, easeInOut);
  const cam = { lon: lerp(p.camera.from.lon, p.camera.to.lon, u), lat: lerp(p.camera.from.lat, p.camera.to.lat, u), scale: lerp(p.camera.from.scale, p.camera.to.scale, u) };
  const X = (lon: number) => 960 + (lon - cam.lon) * KX * cam.scale;
  const Y = (lat: number) => 540 - (lat - cam.lat) * cam.scale;
  const P = (ll: LL) => [X(ll[0]), Y(ll[1])] as [number, number];
  const tone = { ice: E5.ice, amber: E5.amber, dim: E5.slate };
  const along = (path: LL[], f: number) => {
    const pts = path.map(P);
    const seg = pts.slice(1).map((q, i) => Math.hypot(q[0] - pts[i][0], q[1] - pts[i][1]));
    let d = f * seg.reduce((a, b) => a + b, 0);
    let i = 0;
    while (i < seg.length - 1 && d > seg[i]) d -= seg[i++];
    const k = seg[i] ? d / seg[i] : 0;
    return { x: lerp(pts[i][0], pts[i + 1][0], k), y: lerp(pts[i][1], pts[i + 1][1], k), deg: (Math.atan2(pts[i + 1][0] - pts[i][0], -(pts[i + 1][1] - pts[i][1])) * 180) / Math.PI };
  };
  return (
    <AbsoluteFill style={{ background: `radial-gradient(ellipse 120% 100% at 50% 40%, #0C1830 0%, ${E5.night} 80%)`, overflow: "hidden" }}>
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <defs>
            <linearGradient id="r-land" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stopColor="#1B2A42" />
              <stop offset="1" stopColor="#15223A" />
            </linearGradient>
          </defs>
          <path d={pathOf(COAST.map(P), true)} fill="url(#r-land)" stroke="#4A6A94" strokeWidth={2.5} strokeLinejoin="round" />
          <path d={pathOf(WIGHT.map(P), true)} fill="url(#r-land)" stroke="#4A6A94" strokeWidth={2.5} strokeLinejoin="round" />
          {p.legs.map((l, i) => {
            const o = span(frame, fps, l.at, l.at + l.seconds, easeInOut);
            const [ax, ay] = P(l.from);
            const [bx, by] = P(l.to);
            const ex = lerp(ax, bx, o);
            const ey = lerp(ay, by, o);
            const solid = l.solidAt === null ? (l.dashed ? 0 : 1) : ramp(frame, fps, l.solidAt, 0.5);
            const ang = Math.atan2(by - ay, bx - ax);
            return (
              <g key={i} opacity={o > 0 ? 1 : 0} stroke={solid > 0.5 ? (l.solidAt !== null ? E5.amber : tone[l.tone]) : tone[l.tone]} strokeWidth={solid > 0.5 ? 6 : 4} strokeLinecap="round" fill="none">
                <line x1={ax} y1={ay} x2={ex} y2={ey} strokeDasharray={solid > 0.5 ? undefined : "4 16"} />
                {l.arrow && o > 0.97 ? <path d={`M ${bx - 30 * Math.cos(ang - 0.45)} ${by - 30 * Math.sin(ang - 0.45)} L ${bx} ${by} L ${bx - 30 * Math.cos(ang + 0.45)} ${by - 30 * Math.sin(ang + 0.45)}`} /> : null}
              </g>
            );
          })}
          {p.places.map((pl) => {
            const [x, y] = P(pl.at);
            const o = ramp(frame, fps, pl.showAt, 0.4);
            return (
              <g key={pl.name} opacity={o}>
                <circle cx={x} cy={y} r={15} fill="none" stroke={tone[pl.tone]} strokeWidth={2} opacity={0.5} />
                <circle cx={x} cy={y} r={7} fill={tone[pl.tone]} />
              </g>
            );
          })}
          {p.pin
            ? (() => {
                const [x, y] = P(p.pin.at);
                const o = ramp(frame, fps, p.pin.showAt, 0.4);
                return (
                  <g opacity={o} transform={`translate(${x} ${y - (1 - o) * 40})`}>
                    <path d="M 0 0 L -15 -34 A 17 17 0 1 1 15 -34 Z" fill={E5.amber} />
                    <circle cx={0} cy={-40} r={6} fill={E5.night} />
                  </g>
                );
              })()
            : null}
          {p.track
            ? (() => {
                const f = span(frame, fps, p.track.at, p.track.at + p.track.seconds, easeInOut);
                const a = along(p.track.path, f);
                return <PlaneTop x={a.x} y={a.y} deg={a.deg} scale={0.62} color={E5.amber} opacity={ramp(frame, fps, p.track.at - 0.3, 0.3)} />;
              })()
            : null}
        </svg>
        {p.places.map((pl) => {
          const [x, y] = P(pl.at);
          return <Label key={pl.name} x={pl.side === "left" ? x - 28 : x + 28} y={y - 22} o={ramp(frame, fps, pl.showAt + 0.1, 0.4)} text={pl.name} align={pl.side === "left" ? "right" : "left"} size={TYPE.body - 2} color={tone[pl.tone]} spacing={5} />;
        })}
        {p.legs.map((l, i) => {
          if (!l.label) return null;
          const [bx, by] = P(l.to);
          return <Label key={i} x={bx + 30} y={by - 60} o={ramp(frame, fps, l.label.at, 0.4)} text={l.label.text} align="left" size={TYPE.label} color={tone[l.tone]} spacing={6} />;
        })}
        {p.pin ? <Label x={P(p.pin.at)[0] + 34} y={P(p.pin.at)[1] - 66} o={ramp(frame, fps, p.pin.showAt + 0.2, 0.4)} text={p.pin.text} align="left" size={TYPE.label} color={E5.amber} spacing={6} /> : null}
        {p.chips.map((c, i) => (
          <div key={i} style={{ position: "absolute", left: c.x, top: c.y, padding: "14px 30px", borderRadius: 44, border: `2px solid ${c.quote ? E5.amber : E5.slate}`, background: "rgba(6,10,18,0.72)", ...caps(TYPE.body, E5.ice, c.quote ? 1 : 4), textTransform: c.quote ? "none" : "uppercase", ...reveal(ramp(frame, fps, c.at, 0.5), 12, 6) }}>
            {c.quote ? `“${c.text}”` : c.text}
          </div>
        ))}
        <div style={{ position: "absolute", left: SAFE.x + 40, top: SAFE.y }}>
          {p.stamps.map((s, i) => (
            <div key={i} style={{ ...caps(TYPE.label, i === p.stamps.length - 1 && p.stamps.length > 1 ? E5.amber : E5.ice, 8), marginBottom: 14, textShadow: TEXT_SHADOW, ...reveal(ramp(frame, fps, s.at, 0.4), 10, 6) }}>{s.text}</div>
          ))}
        </div>
      </AbsoluteFill>
      <AbsoluteFill style={{ pointerEvents: "none", background: "radial-gradient(ellipse 78% 72% at 50% 48%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.6) 100%)" }} />
      <Grain opacity={0.045} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// RG_RUNWAYS (#86): the two lengths to scale, one above the other: what he asked for and
// what Southampton could offer (Appendix A), then the weight chip (1.6.2). During the
// hold a small aircraft rolls down the short runway and stops (where it stopped on the
// runway is not recorded: `stopAt` is a picture, kept inside the runway).
// ---------------------------------------------------------------------------
export type RunwaysProps = {
  rows: { text: string; metres: number; value: string; at: number; tone: "ice" | "amber" }[];
  chip: { text: string; at: number } | null;
  roll: { at: number; seconds: number; stopAt: number } | null;
  durationSeconds: number;
};

export const Runways: React.FC<RunwaysProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge();
  const maxM = Math.max(...p.rows.map((r) => r.metres));
  const x0 = 230;
  const W = 1460;
  const H = 96;
  const tone = { ice: E5.ice, amber: E5.amber };
  const short = p.rows[p.rows.length - 1];
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          {p.rows.map((r, i) => {
            const y = 330 + i * 260;
            const full = (r.metres / maxM) * W;
            const w = full * span(frame, fps, r.at, r.at + 1.2, ease);
            return (
              <g key={i}>
                <rect x={x0} y={y} width={w} height={H} fill="#1A2334" stroke={tone[r.tone]} strokeWidth={3} />
                <line x1={x0 + 80} y1={y + H / 2} x2={Math.max(x0 + 80, x0 + w - 80)} y2={y + H / 2} stroke={E5.ice} strokeWidth={5} strokeDasharray="44 36" opacity={0.75} />
                {[14, 30, 46, 62, 78].map((k) => (
                  <React.Fragment key={k}>
                    <rect x={x0 + 14} y={y + k - 4} width={44} height={8} fill={E5.ice} opacity={0.8} />
                    {w > full - 2 ? <rect x={x0 + full - 58} y={y + k - 4} width={44} height={8} fill={E5.ice} opacity={0.8} /> : null}
                  </React.Fragment>
                ))}
              </g>
            );
          })}
          {p.roll
            ? (() => {
                const y = 330 + (p.rows.length - 1) * 260 + H / 2;
                const full = (short.metres / maxM) * W;
                const k = interpolate(frame, [p.roll.at * fps, (p.roll.at + p.roll.seconds) * fps], [0, 1], { ...clamp, easing: ease });
                return <PlaneTop x={x0 + 40 + (full * p.roll.stopAt - 40) * k} y={y} deg={90} scale={0.8} color={E5.amber} opacity={ramp(frame, fps, p.roll.at, 0.3)} />;
              })()
            : null}
        </svg>
        {p.rows.map((r, i) => {
          const y = 330 + i * 260;
          const o = ramp(frame, fps, r.at + 0.3, 0.5);
          return (
            <React.Fragment key={i}>
              <Label x={x0} y={y - 62} o={o} text={r.text} align="left" size={TYPE.body} color={E5.iceDim} spacing={6} />
              <Label x={x0 + (r.metres / maxM) * W} y={y + H + 16} o={ramp(frame, fps, r.at + 1.0, 0.5)} text={r.value} align="right" size={76} color={tone[r.tone]} spacing={1} />
            </React.Fragment>
          );
        })}
        {p.chip ? (
          <div style={{ position: "absolute", left: 0, right: 0, top: 880, display: "flex", justifyContent: "center" }}>
            <div style={{ ...caps(TYPE.label, E5.ice, 4), padding: "16px 40px", borderRadius: 50, border: `2px solid ${E5.amber}`, background: "rgba(6,10,18,0.6)", ...reveal(ramp(frame, fps, p.chip.at, 0.5), 12, 6) }}>{p.chip.text}</div>
          </div>
        ) : null}
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_APPROACH (#87, #92-93c): Southampton, radar style, north up. Runway 02; the track is a
// picture built from the transcript's fixes (6 miles west, 7 miles south-west, final from
// 9 miles on heading 025), in nautical miles east / north of the runway threshold.
// Range rings lock one per call (7, 5, 4 miles).
// ---------------------------------------------------------------------------
export type ApproachProps = {
  track: { at: number; e: number; n: number }[];
  rings: { nm: number; text: string; at: number }[];
  closing: { fromNm: number; toNm: number; at: number; seconds: number } | null; // the first ring closing in (#92 hold)
  runwayLabel: { text: string; at: number } | null;
  durationSeconds: number;
};

export const Approach: React.FC<ApproachProps> = (p) => {
  const { frame, fps, t } = useT();
  const edge = useEdge(0.35, 0.45);
  const S = 86; // px per nautical mile
  const ox = 1210;
  const oy = 250;
  const X = (e: number) => ox + e * S;
  const Y = (n: number) => oy - n * S;
  const brg = (20 * Math.PI) / 180;
  const rwLen = 0.93; // 1,723 m
  let ax = p.track[0].e;
  let ay = p.track[0].n;
  let hdg = 180;
  for (let i = 0; i < p.track.length - 1; i++) {
    const a = p.track[i];
    const b = p.track[i + 1];
    if (t >= a.at) {
      const k = Math.min(1, (t - a.at) / Math.max(0.001, b.at - a.at));
      ax = lerp(a.e, b.e, k);
      ay = lerp(a.n, b.n, k);
      hdg = (Math.atan2(b.e - a.e, b.n - a.n) * 180) / Math.PI;
    }
  }
  const trail = p.track.filter((k) => k.at <= t).map((k) => [X(k.e), Y(k.n)] as [number, number]);
  trail.push([X(ax), Y(ay)]);
  const cl = p.closing ? lerp(p.closing.fromNm, p.closing.toNm, span(frame, fps, p.closing.at, p.closing.at + p.closing.seconds, easeInOut)) : 0;
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 90% 90% at 60% 30%, #0B1C1C 0%, #050B0F 72%)", overflow: "hidden" }}>
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          {/* extended centreline */}
          <line x1={X(0)} y1={Y(0)} x2={X(-11 * Math.sin(brg))} y2={Y(-11 * Math.cos(brg))} stroke={E5.radar} strokeWidth={2} strokeDasharray="10 14" opacity={0.4} />
          {new Array(10).fill(0).map((_, k) => (
            <circle key={k} cx={X(-(k + 1) * Math.sin(brg))} cy={Y(-(k + 1) * Math.cos(brg))} r={3.5} fill={E5.radar} opacity={0.45} />
          ))}
          <line x1={X(0)} y1={Y(0)} x2={X(rwLen * Math.sin(brg))} y2={Y(rwLen * Math.cos(brg))} stroke={E5.ice} strokeWidth={16} />
          {p.closing && frame >= p.closing.at * fps ? <circle cx={X(0)} cy={Y(0)} r={cl * S} fill="none" stroke={E5.amber} strokeWidth={3} opacity={0.7} strokeDasharray="6 10" /> : null}
          {p.rings.map((r, i) => {
            const o = interpolate(frame, [r.at * fps, (r.at + 0.4) * fps], [0, 1], { ...clamp, easing: ease });
            const next = p.rings[i + 1];
            const dim = next ? 1 - 0.65 * ramp(frame, fps, next.at, 0.3) : 1;
            const R = r.nm * S;
            return o > 0 ? <circle key={r.nm} cx={X(0)} cy={Y(0)} r={R * (1.12 - 0.12 * o)} fill="none" stroke={E5.amber} strokeWidth={lerp(9, 4, o)} opacity={o * dim} /> : null;
          })}
          {trail.length > 1 ? <path d={pathOf(trail)} fill="none" stroke={E5.radar} strokeWidth={3} opacity={0.55} strokeLinejoin="round" /> : null}
          <PlaneTop x={X(ax)} y={Y(ay)} deg={hdg} scale={0.6} color={E5.amber} />
        </svg>
        {p.rings.map((r, i) => {
          const next = p.rings[i + 1];
          const dim = next ? 1 - ramp(frame, fps, next.at, 0.3) : 1;
          return <Label key={r.nm} x={X(0) - r.nm * S * 0.94 - 28} y={Y(0) + r.nm * S * 0.34 - 50} o={ramp(frame, fps, r.at + 0.1, 0.3) * dim} text={r.text} align="right" size={i === p.rings.length - 1 || dim > 0.9 ? 84 : 84} color={E5.amber} spacing={3} />;
        })}
        {p.runwayLabel ? <Label x={X(0) - 44} y={Y(0) - 70} o={ramp(frame, fps, p.runwayLabel.at, 0.5)} text={p.runwayLabel.text} align="right" size={TYPE.body} color={E5.ice} spacing={5} /> : null}
      </AbsoluteFill>
      <AbsoluteFill style={{ pointerEvents: "none", background: "radial-gradient(ellipse 78% 72% at 50% 48%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.7) 100%)" }} />
      <AbsoluteFill style={{ pointerEvents: "none", background: "repeating-linear-gradient(0deg, rgba(255,255,255,0.02) 0px, rgba(255,255,255,0.02) 1px, rgba(0,0,0,0) 2px, rgba(0,0,0,0) 4px)" }} />
      <Grain opacity={0.05} />
    </AbsoluteFill>
  );
};
