import React from "react";
import { AbsoluteFill, interpolate, random } from "remotion";
import { clamp, DATA_FONT } from "../brand/theme";
import { caps, Ground, Label, lerp, pathOf, useEdge, useT } from "./kit";
import { E5, ease, easeInOut, ramp, reveal, span, TYPE } from "./style";

// ---------------------------------------------------------------------------
// RG_NINETY: the left windscreen seen from outside, in front, with all 90 bolt positions.
// 84 = the thin bolts he fitted (amber); 6 = the old bolts put back at the outboard corner
// post (muted blue: present bolts, never empty holes). Positions are spaced evenly round
// the frame (not surveyed); only the six are grouped, on the outboard corner post.
// One component, every state from props (shots #12-13, #24, #40, #49, #49c, #58, #100).
// ---------------------------------------------------------------------------
type Pt = [number, number];
// Outline in its own units, centre 0,0. Seen from the front, the aircraft's left screen:
// the centre post is on the viewer's left, the outboard corner post on the right.
const CORNERS: Pt[] = [[-380, -250], [350, -200], [400, 230], [-380, 260]];
const RADIUS = 64;

const outline = (() => {
  const pts: Pt[] = [];
  const n = CORNERS.length;
  for (let i = 0; i < n; i++) {
    const c = CORNERS[i];
    const a = CORNERS[(i + n - 1) % n];
    const b = CORNERS[(i + 1) % n];
    const ua = Math.hypot(a[0] - c[0], a[1] - c[1]);
    const ub = Math.hypot(b[0] - c[0], b[1] - c[1]);
    const p0: Pt = [c[0] + ((a[0] - c[0]) / ua) * RADIUS, c[1] + ((a[1] - c[1]) / ua) * RADIUS];
    const p1: Pt = [c[0] + ((b[0] - c[0]) / ub) * RADIUS, c[1] + ((b[1] - c[1]) / ub) * RADIUS];
    for (let k = 0; k <= 12; k++) {
      const u = k / 12;
      pts.push([(1 - u) * (1 - u) * p0[0] + 2 * u * (1 - u) * c[0] + u * u * p1[0], (1 - u) * (1 - u) * p0[1] + 2 * u * (1 - u) * c[1] + u * u * p1[1]]);
    }
  }
  return pts;
})();

// 90 points at equal steps round an inset copy of the outline (the bolt line).
const boltLine = (() => {
  const inset = outline.map(([x, y]) => [x * 0.93, y * 0.9] as Pt);
  const closed = [...inset, inset[0]];
  const seg = closed.slice(1).map((p, i) => Math.hypot(p[0] - closed[i][0], p[1] - closed[i][1]));
  const totalLen = seg.reduce((a, b) => a + b, 0);
  const out: Pt[] = [];
  for (let k = 0; k < 90; k++) {
    let d = ((k + 0.5) / 90) * totalLen;
    let i = 0;
    while (d > seg[i]) d -= seg[i++];
    const u = d / seg[i];
    out.push([lerp(closed[i][0], closed[i + 1][0], u), lerp(closed[i][1], closed[i + 1][1], u)]);
  }
  return out;
})();

// The six old bolts: consecutive positions down the outboard corner post, from its top.
const OLD_START = (() => {
  let best = 0;
  let bd = 1e9;
  boltLine.forEach(([x, y], i) => {
    const d = Math.hypot(x - 332, y + 150);
    if (d < bd) {
      bd = d;
      best = i;
    }
  });
  return best;
})();
const isOld = (i: number) => ((i - OLD_START + 90) % 90) < 6;
// Order in which the 84 light: round the frame, starting just after the six.
const thinOrder = (i: number) => ((i - OLD_START - 6 + 90) % 90);

type Cam = { x: number; y: number; scale: number };
export type NinetyProps = {
  outlineAt: number;
  // the 90 positions before anything is fitted: "white" dots (bolts), "holes" (empty), or none
  base: { kind: "white" | "holes"; at: number; seconds: number } | null;
  worn: number; // how many white dots flicker grey (#49c)
  thin: { at: number; seconds: number } | null; // the 84 turn amber one by one
  old: { litAt: number | null } | null; // the six: muted from the start, lit in their own colour at litAt
  remain: { count: number; at: number; pulse: boolean } | null; // #40 one bolt left / #100 eleven in the screen
  counter: { to: number; at: number; seconds: number } | null;
  glow: { at: number } | null; // the screen fills with light (#24)
  nose: { at: number; seat: boolean } | null; // the nose drawing round the screen
  camera: { from: Cam; to: Cam; at: number; seconds: number };
  chip: { text: string; at: number } | null;
  page: { at: number } | null; // the manual, opened and shut in under a second
  lines: { text: string; at: number; tone: "plain" | "amber" | "old" | "red" }[];
  linesY: number;
  durationSeconds: number;
};

const NOSE_C: Pt = [410, -120]; // the left screen's centre in the nose drawing

export const Ninety: React.FC<NinetyProps> = (p) => {
  const { frame, fps, t } = useT();
  const edge = useEdge();
  const u = span(frame, fps, p.camera.at, p.camera.at + p.camera.seconds, easeInOut);
  const cam = { x: lerp(p.camera.from.x, p.camera.to.x, u), y: lerp(p.camera.from.y, p.camera.to.y, u), scale: p.camera.from.scale * Math.pow(p.camera.to.scale / p.camera.from.scale, u) };
  const trace = span(frame, fps, p.outlineAt, p.outlineAt + 1.1, easeInOut);
  const d = pathOf(outline, true);
  const nose = p.nose ? ramp(frame, fps, p.nose.at, 1.0) : 0;
  const glow = p.glow ? ramp(frame, fps, p.glow.at, 0.9) : 0;
  const tone = { plain: E5.ice, amber: E5.amber, old: E5.old, red: E5.red };
  const count = p.counter ? Math.round(interpolate(frame, [p.counter.at * fps, (p.counter.at + p.counter.seconds) * fps], [0, p.counter.to], clamp)) : 0;
  const remainIdx = (k: number) => Math.floor(((k + 0.37) / (p.remain?.count ?? 1)) * 90 + 7) % 90;
  const remainSet = new Set(p.remain ? new Array(p.remain.count).fill(0).map((_, k) => remainIdx(k)) : []);
  const mirror = `translate(${-NOSE_C[0]} ${NOSE_C[1]}) scale(-1 1)`;
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <defs>
            <radialGradient id="n-glass" cx="0.4" cy="0.3" r="0.9">
              <stop offset="0" stopColor="#26426A" />
              <stop offset="1" stopColor="#0E1A2E" />
            </radialGradient>
            <filter id="n-blur" x="-20%" y="-20%" width="140%" height="140%">
              <feGaussianBlur stdDeviation="26" />
            </filter>
          </defs>
          <g transform={`translate(960 540) scale(${cam.scale}) translate(${-cam.x} ${-cam.y})`}>
            {p.nose ? (
              <g opacity={nose} fill="none" stroke={E5.lineDim} strokeWidth={4} strokeLinejoin="round">
                {/* front view of the nose: fuselage section, centre post, right screen, side windows, radome */}
                <circle cx={0} cy={480} r={1200} />
                <circle cx={0} cy={760} r={420} strokeDasharray="14 16" opacity={0.6} />
                <path d={d} transform={mirror} fill="#0E1A2E" />
                <path d="M 856 -306 L 1010 -210 L 1060 150 L 868 120 Z" />
                <path d="M -856 -306 L -1010 -210 L -1060 150 L -868 120 Z" />
                <line x1={0} y1={-400} x2={0} y2={150} strokeWidth={5} />
                <path d="M -1190 330 Q 0 250 1190 330" opacity={0.5} />
              </g>
            ) : null}
            <g transform={p.nose ? `translate(${NOSE_C[0]} ${NOSE_C[1]})` : undefined}>
              {glow > 0 ? <path d={d} fill={E5.amber} opacity={0.5 * glow} filter="url(#n-blur)" /> : null}
              <path d={d} fill="url(#n-glass)" opacity={trace} />
              {glow > 0 ? <path d={d} fill={E5.amber} opacity={0.2 * glow} /> : null}
              {p.nose?.seat ? (
                <g opacity={0.3 * nose} stroke={E5.line} strokeWidth={4} fill="none" strokeLinejoin="round">
                  <path d="M -90 250 V 40 Q -90 -30 -20 -30 H 70 Q 140 -30 140 40 V 250" />
                  <rect x={-40} y={-120} width={130} height={76} rx={22} />
                </g>
              ) : null}
              <path d={d} fill="none" stroke={glow > 0 ? E5.amber : E5.line} strokeWidth={6} strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - trace} />
              {boltLine.map(([x, y], i) => {
                const old = isOld(i);
                const baseO = p.base ? ramp(frame, fps, p.base.at + (i / 90) * p.base.seconds, 0.25) : 0;
                const holes = p.base?.kind === "holes";
                const thinO = p.thin && !old ? interpolate(frame, [(p.thin.at + (thinOrder(i) / 84) * p.thin.seconds) * fps, (p.thin.at + (thinOrder(i) / 84) * p.thin.seconds + 0.12) * fps], [0, 1], clamp) : 0;
                const oldLit = p.old && old && p.old.litAt !== null ? ramp(frame, fps, p.old.litAt + ((i - OLD_START + 90) % 90) * 0.07, 0.35) : 0;
                const rem = p.remain && remainSet.has(i) ? ramp(frame, fps, p.remain.at + ([...remainSet].indexOf(i) * 0.08), 0.3) : 0;
                const wornK = p.worn > 0 && !old && Math.floor(random(`worn-${i}`) * (90 / p.worn)) === 0;
                const wornO = wornK ? 0.5 + 0.5 * Math.sin(t * 7 + i) : 0;
                const pulse = p.remain?.pulse && rem > 0 ? 1 + 0.35 * Math.max(0, Math.sin((t - p.remain.at) * 5)) : 1;
                const fresh = thinO > 0 && thinO < 1 ? 1.9 - 0.9 * thinO : 1;
                return (
                  <g key={i}>
                    {p.old && old ? <circle cx={x} cy={y} r={8.5} fill={E5.old} opacity={trace * lerp(0.5, 1, oldLit)} stroke={oldLit > 0 ? "#CFE2F7" : "none"} strokeWidth={2.5 * oldLit} /> : null}
                    {p.base && !(p.old && old) ? (
                      holes ? (
                        <circle cx={x} cy={y} r={7.5} fill="#060A12" stroke={E5.lineDim} strokeWidth={2.5} opacity={baseO * (1 - rem)} />
                      ) : (
                        <circle cx={x} cy={y} r={7.5} fill={wornK ? `rgb(${lerp(138, 234, 1 - wornO)},${lerp(152, 241, 1 - wornO)},${lerp(170, 247, 1 - wornO)})` : E5.ice} opacity={baseO * (1 - thinO)} />
                      )
                    ) : null}
                    {thinO > 0 ? <circle cx={x} cy={y} r={8.5 * fresh} fill={E5.amber} opacity={thinO} /> : null}
                    {rem > 0 ? <circle cx={x} cy={y} r={9 * pulse} fill={E5.amber} opacity={rem} style={{ filter: `drop-shadow(0 0 8px ${E5.amber})` }} /> : null}
                  </g>
                );
              })}
            </g>
          </g>
        </svg>
        {p.counter ? (
          <div style={{ position: "absolute", left: 0, right: 0, top: 540 - 150 + (p.lines.length ? -60 : 0), textAlign: "center", fontFamily: DATA_FONT, fontWeight: 600, fontSize: 230, lineHeight: 1, color: p.thin ? E5.amber : E5.ice, fontVariantNumeric: "lining-nums tabular-nums", opacity: ramp(frame, fps, p.counter.at, 0.3), textShadow: "0 4px 30px rgba(0,0,0,0.7)" }}>
            {count}
          </div>
        ) : null}
        {p.lines.map((l, i) => (
          <Label key={i} x={960} y={p.linesY + i * 62} o={ramp(frame, fps, l.at, 0.5)} text={l.text} color={tone[l.tone]} size={TYPE.body - 2} spacing={3} />
        ))}
        {p.chip ? (
          <div style={{ position: "absolute", left: 150, top: 130, ...caps(64, E5.ice, 3), fontWeight: 600, ...reveal(ramp(frame, fps, p.chip.at, 0.5), 10, 6) }}>{p.chip.text}</div>
        ) : null}
        {p.page ? (
          (() => {
            const o = interpolate(frame, [p.page.at * fps, (p.page.at + 0.15) * fps, (p.page.at + 0.75) * fps, (p.page.at + 0.95) * fps], [0, 1, 1, 0.28], clamp);
            const open = interpolate(frame, [p.page.at * fps, (p.page.at + 0.3) * fps, (p.page.at + 0.55) * fps, (p.page.at + 0.9) * fps], [0, 1, 1, 0], { ...clamp, easing: ease });
            return (
              <svg width={300} height={240} style={{ position: "absolute", left: 1500, top: 110, opacity: o }}>
                <rect x={150} y={30} width={120} height={170} rx={4} fill="#0E1A2E" stroke={E5.line} strokeWidth={4} />
                {[70, 100, 130, 160].map((y) => (
                  <line key={y} x1={168} y1={y} x2={252} y2={y} stroke={E5.lineDim} strokeWidth={4} />
                ))}
                <path d={`M 150 30 L ${150 - 120 * Math.cos((1 - open) * Math.PI * 0.5 + 0.0001) * open - 0} ${30 + 26 * open * (1 - open) * 4} V ${200 + 26 * open * (1 - open) * 4} L 150 200 Z`} fill="#16263F" stroke={E5.line} strokeWidth={4} strokeLinejoin="round" />
              </svg>
            );
          })()
        ) : null}
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_PRESSURE (#61): a section through the windscreen edge. The screen is fitted from
// the OUTSIDE of the frame, so cabin pressure pushes it off; only the bolts are in the
// way (AAIB 1.6.3: "not designed on the 'plug' principal"). variant "plug" (trial extra):
// a window fitted from inside, which the same pressure pushes into its frame.
// ---------------------------------------------------------------------------
export type PressureProps = {
  variant: "outside" | "plug";
  drawAt: number;
  arrowsAt: number;
  labels: { cabin: { text: string; at: number }; outside: { text: string; at: number }; hold: { text: string; at: number } };
  durationSeconds: number;
};

export const Pressure: React.FC<PressureProps> = (p) => {
  const { frame, fps, t } = useT();
  const edge = useEdge();
  const plug = p.variant === "plug";
  const draw = ramp(frame, fps, p.drawAt, 0.9);
  const arr = ramp(frame, fps, p.arrowsAt, 0.6);
  const beat = arr * (0.5 + 0.5 * Math.sin(Math.max(0, t - p.arrowsAt) * 4.2));
  const strain = plug ? 0 : -5 * beat;
  const wall = 900;
  const gx = plug ? wall + 62 : wall - 150 + strain; // glass slab left edge
  const hold = ramp(frame, fps, p.labels.hold.at, 0.5);
  const bolts = [296, 784];
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <defs>
            <linearGradient id="p-glass" x1="0" y1="0" x2="1" y2="0">
              <stop offset="0" stopColor="#3C6A9A" stopOpacity="0.55" />
              <stop offset="0.5" stopColor="#9CC6EE" stopOpacity="0.5" />
              <stop offset="1" stopColor="#3C6A9A" stopOpacity="0.55" />
            </linearGradient>
            <linearGradient id="p-cabin" x1="0" y1="0" x2="1" y2="0">
              <stop offset="0" stopColor={E5.amber} stopOpacity="0.02" />
              <stop offset="1" stopColor={E5.amber} stopOpacity="0.1" />
            </linearGradient>
          </defs>
          <rect x={wall + 62} y={90} width={958} height={900} fill="url(#p-cabin)" opacity={arr} />
          <g opacity={draw}>
            {/* the frame: fuselage structure above and below the opening */}
            {[[90, 250], [590, 250]].map(([y, h], i) => (
              <path key={i} d={i === 0 ? `M ${wall} ${y} H ${wall + 62} V ${y + h + 80} H ${wall} Z` : `M ${wall} ${y + 80} H ${wall + 62} V ${y + h + 150} H ${wall} Z`} fill="#22324A" stroke={E5.line} strokeWidth={4} strokeLinejoin="round" />
            ))}
            {/* the windscreen */}
            {plug ? (
              <path d={`M ${gx} 300 L ${gx + 120} 250 V 830 L ${gx} 780 Z`} fill="url(#p-glass)" stroke={E5.line} strokeWidth={4} strokeLinejoin="round" />
            ) : (
              <rect x={gx} y={236} width={150} height={608} rx={10} fill="url(#p-glass)" stroke={E5.line} strokeWidth={4} />
            )}
            {!plug
              ? bolts.map((y) => (
                  <g key={y}>
                    <path d={`M ${gx - 4} ${y - 26} L ${gx + 22} ${y - 10} H ${wall + 118} V ${y + 10} H ${gx + 22} L ${gx - 4} ${y + 26} Z`} fill={E5.steel} stroke={E5.amber} strokeWidth={3 + 2 * hold} strokeLinejoin="round" style={{ filter: hold > 0 ? `drop-shadow(0 0 ${14 * hold * (0.6 + 0.4 * beat)}px ${E5.amber})` : undefined }} />
                    <rect x={wall + 62} y={y - 24} width={34} height={48} rx={4} fill="#3D4A5C" stroke={E5.line} strokeWidth={3} />
                  </g>
                ))
              : null}
          </g>
          {/* cabin pressure */}
          {[360, 450, 540, 630, 720].map((y, i) => {
            const k = (t * 0.9 + i * 0.17) % 1;
            const x1 = lerp(1560, wall + 190, k);
            return (
              <g key={y} opacity={arr * (0.35 + 0.65 * Math.sin(k * Math.PI))}>
                <line x1={x1 + 150} y1={y} x2={x1} y2={y} stroke={E5.amber} strokeWidth={9} strokeLinecap="round" />
                <path d={`M ${x1 + 34} ${y - 26} L ${x1} ${y} L ${x1 + 34} ${y + 26}`} fill="none" stroke={E5.amber} strokeWidth={9} strokeLinecap="round" strokeLinejoin="round" />
              </g>
            );
          })}
          {!plug ? (
            <g opacity={hold} stroke={E5.amber} strokeWidth={3} fill="none">
              <path d={`M ${gx - 30} ${bolts[0]} H 560 V ${bolts[1]} H ${gx - 30}`} />
            </g>
          ) : null}
        </svg>
        <Label x={plug ? 480 : 380} y={plug ? 500 : 120} o={ramp(frame, fps, p.labels.outside.at, 0.5)} text={p.labels.outside.text} size={TYPE.label} color={E5.iceDim} spacing={10} />
        <Label x={1420} y={120} o={ramp(frame, fps, p.labels.cabin.at, 0.5)} text={p.labels.cabin.text} size={TYPE.label} color={E5.amber} spacing={10} />
        <Label x={plug ? 1420 : 540} y={plug ? 900 : 500} o={hold} text={p.labels.hold.text} size={TYPE.label + 8} color={plug ? E5.ice : E5.amber} align={plug ? "center" : "right"} spacing={4} />
      </AbsoluteFill>
    </Ground>
  );
};
