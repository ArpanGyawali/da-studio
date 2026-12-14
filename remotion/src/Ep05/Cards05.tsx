import React from "react";
import { AbsoluteFill, interpolate } from "remotion";
import { clamp, DATA_FONT, DISPLAY_FONT, DISPLAY_ITALIC, SAFE } from "../brand/theme";
import { caps, Ground, Label, lerp, Tag, useEdge, useT, type GroundKind } from "./kit";
import { PLANE_SIDE, PlaneTop } from "./Maps";
import { E5, ease, easeInOut, ramp, reveal, span, TEXT_SHADOW, TYPE } from "./style";

// ---------------------------------------------------------------------------
// RG_SHIFT_RISK (#66): two bars. Morning shifts = 100; night shifts 30 % higher (Folkard,
// Lombardi & Tucker 2005: "risk increased ... by 30% on the night shift, relative to the
// morning shift"). A general finding: nothing about this man is on screen.
// ---------------------------------------------------------------------------
export type ShiftRiskProps = {
  heading: string;
  left: { text: string; at: number };
  right: { text: string; at: number; growSeconds: number };
  ratio: number; // 1.3
  diff: { text: string; at: number };
  research: { text: string; at: number };
  durationSeconds: number;
};

export const ShiftRisk: React.FC<ShiftRiskProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge();
  const base = 800;
  const H = 380;
  const w = 250;
  const xa = 600;
  const xb = 1040;
  const a = span(frame, fps, p.left.at, p.left.at + 0.5, ease);
  const b = span(frame, fps, p.right.at, p.right.at + p.right.growSeconds, easeInOut);
  const hb = H * p.ratio * b;
  const d = ramp(frame, fps, p.diff.at, 0.5);
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        <div style={{ position: "absolute", left: 0, right: 0, top: 120, textAlign: "center", ...caps(TYPE.label, E5.iceDim, 10), opacity: ramp(frame, fps, 0.1, 0.5) }}>{p.heading}</div>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <line x1={470} y1={base} x2={1450} y2={base} stroke={E5.lineDim} strokeWidth={3} />
          <rect x={xa} y={base - H * a} width={w} height={H * a} fill={E5.ice} />
          <rect x={xb} y={base - hb} width={w} height={hb} fill={E5.amber} opacity={0.55} />
          {hb > H ? <rect x={xb} y={base - hb} width={w} height={hb - H} fill={E5.amber} style={{ filter: d > 0 ? `drop-shadow(0 0 ${22 * d}px ${E5.amber})` : undefined }} /> : null}
          <line x1={xa} y1={base - H} x2={xb + w + 70} y2={base - H} stroke={E5.ice} strokeWidth={2.5} strokeDasharray="10 10" opacity={a * 0.8} />
          <g opacity={d} stroke={E5.amber} strokeWidth={4} fill="none" strokeLinecap="round">
            <path d={`M ${xb + w + 30} ${base - H * p.ratio} H ${xb + w + 60} V ${base - H} H ${xb + w + 30}`} />
          </g>
        </svg>
        <Label x={xa + w / 2} y={base + 26} o={a} text={p.left.text} size={TYPE.body} color={E5.ice} />
        <Label x={xb + w / 2} y={base + 26} o={ramp(frame, fps, p.right.at, 0.4)} text={p.right.text} size={TYPE.body} color={E5.amber} />
        <Label x={xb + w + 96} y={base - H * (1 + p.ratio) * 0.5 - 62} o={d} text={p.diff.text} align="left" size={124} color={E5.amber} spacing={2} />
      </AbsoluteFill>
      <Tag side="left" text={p.research.text} o={ramp(frame, fps, p.research.at, 0.6) * edge} />
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// Lines05: a few short lines that build with the words: RG_CAUSES (over the darkened
// report cover), RG_CHECKS, RG_REASON state 2. One idea a line; the amber line is the point.
// ---------------------------------------------------------------------------
export type Lines05Props = {
  kicker: string;
  lines: { text: string; at: number; tone: "plain" | "amber" | "dim" }[];
  size: number;
  ground: GroundKind;
  scrim: number;
  numbered: boolean;
  push: [number, number];
  previewBacking?: boolean;
  durationSeconds: number;
};

export const Lines05: React.FC<Lines05Props> = (p) => {
  const { frame, fps, total } = useT();
  const edge = useEdge();
  const tone = { plain: E5.ice, amber: E5.amber, dim: E5.slate };
  const push = interpolate(frame, [0, total], p.push);
  return (
    <Ground kind={p.ground} scrim={p.scrim} backing={p.previewBacking}>
      <AbsoluteFill style={{ opacity: edge, scale: String(push), alignItems: "center", justifyContent: "center" }}>
        <div>
          {p.kicker ? (
            <div style={{ marginBottom: 46, display: "flex", alignItems: "center", gap: 26, opacity: ramp(frame, fps, 0.1, 0.5) }}>
              <div style={{ width: 70, height: 4, backgroundColor: E5.amber }} />
              <div style={caps(TYPE.body, E5.iceDim, 12)}>{p.kicker}</div>
            </div>
          ) : null}
          {p.lines.map((l, i) => {
            const o = ramp(frame, fps, l.at, 0.6);
            return (
              <div key={i} style={{ display: "flex", alignItems: "baseline", gap: 34, marginTop: i === 0 ? 0 : 30, ...reveal(o, 18, 8) }}>
                {p.numbered ? <div style={{ fontFamily: DATA_FONT, fontWeight: 300, fontSize: p.size * 0.8, color: tone[l.tone] === E5.amber ? E5.amber : E5.slate, width: 60, fontVariantNumeric: "lining-nums" }}>{i + 1}</div> : null}
                <div style={{ fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: p.size, lineHeight: 1.12, letterSpacing: 1.5, textTransform: "uppercase", color: tone[l.tone], textShadow: "0 3px 12px rgba(0,0,0,0.85)", fontVariantNumeric: "lining-nums", whiteSpace: "nowrap" }}>{l.text}</div>
              </div>
            );
          })}
        </div>
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_CUES (#104): the cues from Appendix F, each stamped MISSED CUE.
// ---------------------------------------------------------------------------
export type CuesProps = { cues: { text: string; at: number; stampAt: number }[]; stamp: string; durationSeconds: number };

export const Cues: React.FC<CuesProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge();
  const top = 540 - (p.cues.length * 132) / 2;
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        {p.cues.map((c, i) => {
          const o = ramp(frame, fps, c.at, 0.4);
          const s = interpolate(frame, [c.stampAt * fps, (c.stampAt + 0.18) * fps], [0, 1], { ...clamp, easing: ease });
          return (
            <div key={i} style={{ position: "absolute", left: 330, right: 330, top: top + i * 132, height: 104, display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 44px", borderRadius: 10, border: `2px solid ${E5.slateDark}`, background: "rgba(6,10,18,0.5)", ...reveal(o, 12, 6) }}>
              <div style={{ ...caps(TYPE.label, s > 0.5 ? E5.iceDim : E5.ice, 4) }}>{c.text}</div>
              <div style={{ ...caps(TYPE.body, E5.red, 6), padding: "6px 22px", border: `4px solid ${E5.red}`, borderRadius: 6, opacity: s, transform: `rotate(-5deg) scale(${lerp(1.9, 1, s)})` }}>{p.stamp}</div>
            </div>
          );
        })}
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_87 (#14): a One-Eleven in silhouette fills with 87 dots (81 + 4 + 2, AAIB 1.1).
// ---------------------------------------------------------------------------
export type Eighty7Props = { count: number; fillAt: number; fillSeconds: number; label: { text: string; at: number }; durationSeconds: number };

export const Eighty7: React.FC<Eighty7Props> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge();
  const k = 2.2;
  const ox = 300;
  const oy = 430;
  const perRow = Math.ceil(p.count / 3);
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <g transform={`translate(${ox} ${oy}) scale(${k})`}>
            <path d={PLANE_SIDE} fill="rgba(17,28,48,0.9)" stroke={E5.line} strokeWidth={2.4} strokeLinejoin="round" />
            <rect x={452} y={2} width={74} height={26} rx={12} fill={E5.night} stroke={E5.line} strokeWidth={2.4} />
            <path d="M 250 70 L 330 96 H 380 L 340 70" fill="rgba(17,28,48,0.9)" stroke={E5.line} strokeWidth={2.4} strokeLinejoin="round" />
          </g>
          {new Array(p.count).fill(0).map((_, i) => {
            const row = i % 3;
            const col = Math.floor(i / 3);
            const x = ox + (104 + (col * 330) / (perRow - 1)) * k;
            const y = oy + (32 + row * 13) * k;
            const o = ramp(frame, fps, p.fillAt + (col / perRow) * p.fillSeconds + row * 0.02, 0.2);
            const crew = i < 2;
            return <circle key={i} cx={x} cy={y} r={9.5} fill={crew ? E5.amber : E5.ice} opacity={o} />;
          })}
        </svg>
        <Label x={960} y={770} o={ramp(frame, fps, p.label.at, 0.5)} text={p.label.text} size={110} spacing={6} />
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_FLEET (#102): the checks afterwards. Two British Airways aircraft and two of another
// airline's four failed, with short bolts (AAIB 1.16.3). The BA row runs off the frame:
// the size of the fleet checked is not on screen.
// ---------------------------------------------------------------------------
export type FleetProps = { rows: { text: string; count: number; flagged: number[]; open: boolean; at: number }[]; checkAt: number; checkSeconds: number; label: { text: string; at: number }; durationSeconds: number };

export const Fleet: React.FC<FleetProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge();
  const sweep = interpolate(frame, [p.checkAt * fps, (p.checkAt + p.checkSeconds) * fps], [200, 1900], clamp);
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <defs>
            <linearGradient id="fl-fade" x1="0" y1="0" x2="1" y2="0">
              <stop offset="0.72" stopColor="#fff" />
              <stop offset="1" stopColor="#000" />
            </linearGradient>
            <mask id="fl-mask">
              <rect width="1920" height="1080" fill="url(#fl-fade)" />
            </mask>
          </defs>
          {p.rows.map((r, ri) => (
            <g key={ri} mask={r.open ? "url(#fl-mask)" : undefined} opacity={ramp(frame, fps, r.at, 0.5)}>
              {new Array(r.count).fill(0).map((_, i) => {
                const x = 380 + i * 170;
                const y = 380 + ri * 270;
                const flag = r.flagged.includes(i) && sweep > x;
                return (
                  <g key={i}>
                    <PlaneTop x={x} y={y} deg={0} scale={1.5} color={flag ? E5.amber : sweep > x ? E5.ice : E5.lineDim} />
                    {flag ? <circle cx={x} cy={y} r={92} fill="none" stroke={E5.amber} strokeWidth={4} /> : null}
                  </g>
                );
              })}
            </g>
          ))}
          <line x1={sweep} y1={250} x2={sweep} y2={770} stroke={E5.ice} strokeWidth={3} opacity={sweep > 200 && sweep < 1900 ? 0.5 : 0} />
        </svg>
        {p.rows.map((r, ri) => (
          <Label key={ri} x={270} y={270 + ri * 270 - 22} o={ramp(frame, fps, r.at, 0.5)} text={r.text} align="left" size={TYPE.small + 2} color={E5.slate} spacing={8} />
        ))}
        <Label x={960} y={900} o={ramp(frame, fps, p.label.at, 0.5)} text={p.label.text} size={TYPE.label + 4} color={E5.amber} spacing={3} />
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_TWO_NIGHTS (#68): his explanation: the two aircraft must be different.
// ---------------------------------------------------------------------------
export type TwoNightsProps = { left: string; right: string; at: number; signAt: number; durationSeconds: number };

export const TwoNights: React.FC<TwoNightsProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge();
  const o = ramp(frame, fps, p.at, 0.7);
  const s = ramp(frame, fps, p.signAt, 0.4);
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0, opacity: o }}>
          {[180, 1140].map((x) => (
            <g key={x} transform={`translate(${x} 500)`}>
              <path d={PLANE_SIDE} fill="rgba(17,28,48,0.9)" stroke={E5.line} strokeWidth={4} strokeLinejoin="round" />
              <rect x={452} y={2} width={74} height={26} rx={12} fill={E5.night} stroke={E5.line} strokeWidth={4} />
              <path d="M 44 34 L 84 26 L 96 44 L 52 50 Z" fill={x < 900 ? E5.amber : E5.ice} />
            </g>
          ))}
        </svg>
        <Label x={480} y={660} o={o} text={p.left} size={TYPE.label + 6} spacing={8} color={E5.amber} />
        <Label x={1440} y={660} o={o} text={p.right} size={TYPE.label + 6} spacing={8} />
        <div style={{ position: "absolute", left: 0, right: 0, top: 440, textAlign: "center", fontFamily: DATA_FONT, fontWeight: 300, fontSize: 190, color: E5.ice, ...reveal(s, 0, 10), scale: String(lerp(1.3, 1, s)) }}>≠</div>
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_EMPTY_FRAME (#108-109): an empty photo frame: NO KNOWN PHOTOGRAPH.
// ---------------------------------------------------------------------------
export type EmptyFrameProps = { label: { text: string; at: number }; tag: { text: string; at: number } | null; slideAt: number | null; durationSeconds: number };

export const EmptyFrame: React.FC<EmptyFrameProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge();
  const d = span(frame, fps, 0.2, 1.2, easeInOut);
  const slide = p.slideAt === null ? 0 : span(frame, fps, p.slideAt, p.slideAt + 0.9, easeInOut);
  return (
    <Ground kind="black">
      <AbsoluteFill style={{ opacity: edge, translate: `${-1500 * slide}px 0px` }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <rect x={560} y={200} width={800} height={540} fill="none" stroke="#F4F6F8" strokeWidth={5} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - d} />
          <rect x={590} y={230} width={740} height={480} fill="none" stroke="#5A6470" strokeWidth={2} opacity={d} />
        </svg>
        <Label x={960} y={790} o={ramp(frame, fps, p.label.at, 0.6)} text={p.label.text} size={TYPE.label + 4} color="#F4F6F8" spacing={12} />
      </AbsoluteFill>
      {p.tag ? <Tag text={p.tag.text} o={ramp(frame, fps, p.tag.at, 0.6) * edge * (1 - slide)} /> : null}
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_FICHE (#49b): the parts catalogue was on a microfiche reader (1.17.4.2b). It stays
// dark; for a second a ghost of the frame shows the right part number, then it is gone.
// ---------------------------------------------------------------------------
export type FicheProps = { ghost: { text: string; at: number; seconds: number }; durationSeconds: number };

export const Fiche: React.FC<FicheProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge();
  const g = interpolate(frame, [p.ghost.at * fps, (p.ghost.at + 0.35) * fps, (p.ghost.at + p.ghost.seconds - 0.4) * fps, (p.ghost.at + p.ghost.seconds) * fps], [0, 1, 1, 0], clamp);
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }} fill="none" stroke={E5.line} strokeWidth={5} strokeLinejoin="round">
          <path d="M 640 190 H 1280 Q 1310 190 1310 220 V 640 H 610 V 220 Q 610 190 640 190 Z" fill="rgba(17,28,48,0.8)" />
          <rect x={670} y={240} width={580} height={350} rx={8} fill="#04070C" stroke={E5.lineDim} />
          <path d="M 560 640 H 1360 L 1400 740 H 520 Z" fill="rgba(17,28,48,0.8)" />
          <rect x={700} y={672} width={520} height={30} rx={4} stroke={E5.lineDim} strokeWidth={3} />
          <path d="M 520 740 V 790 H 1400 V 740" />
          <g opacity={0.5 * g} stroke="#9FD8B8" strokeWidth={2}>
            {[290, 330, 500, 540].map((y) => (
              <line key={y} x1={720} y1={y} x2={1200 - ((y * 7) % 150)} y2={y} />
            ))}
          </g>
        </svg>
        <div style={{ position: "absolute", left: 670, width: 580, top: 370, textAlign: "center", fontFamily: DATA_FONT, fontWeight: 600, fontSize: 84, letterSpacing: 6, color: "#BFEBD2", opacity: 0.75 * g, filter: "blur(0.8px)", textShadow: "0 0 24px #7FD6A2" }}>{p.ghost.text}</div>
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_TECHLOG (#63): the log entry, recreated in type with the report's wording (1.17.4.2f);
// his signature (an unreadable scrawl: he is never named); no second box is drawn.
// ---------------------------------------------------------------------------
export type TechLogProps = { defectHead: string; defect: string; actionHead: string; action: string; typeAt: number; typeSeconds: number; signAt: number; callout: { text: string; at: number }; durationSeconds: number };

export const TechLog: React.FC<TechLogProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge();
  const n = Math.round(interpolate(frame, [p.typeAt * fps, (p.typeAt + p.typeSeconds) * fps], [0, p.action.length], clamp));
  const sign = span(frame, fps, p.signAt, p.signAt + 1.0, easeInOut);
  const c = ramp(frame, fps, p.callout.at, 0.5);
  return (
    <Ground kind="paper">
      <AbsoluteFill style={{ opacity: edge }}>
        <div style={{ position: "absolute", left: 300, top: 170, width: 1120, height: 560, background: `linear-gradient(180deg, #F1EBDB, ${E5.paper})`, boxShadow: "0 30px 80px rgba(0,0,0,0.7)", transform: "rotate(-1.2deg)", padding: "50px 64px", color: E5.paperInk }}>
          {p.defect ? (
            <>
            <div style={{ ...caps(24, "#6A6558", 6) }}>{p.defectHead}</div>
            <div style={{ fontFamily: DISPLAY_ITALIC, fontSize: 36, lineHeight: 1.3, marginTop: 10, color: "#3A382F" }}>{p.defect}</div>
            <div style={{ height: 2, backgroundColor: "#B9B09A", margin: "34px 0" }} />
            </>
          ) : null}
          <div style={{ ...caps(24, "#6A6558", 6) }}>{p.actionHead}</div>
          <div style={{ fontFamily: "'Courier New', monospace", fontWeight: 700, fontSize: 62, marginTop: 14 }}>
            {p.action.slice(0, n)}
            {n < p.action.length && n > 0 ? "▍" : ""}
          </div>
          <svg width={520} height={150} style={{ position: "absolute", left: 60, bottom: 30 }}>
            <line x1={0} y1={120} x2={480} y2={120} stroke="#6A6558" strokeWidth={2} />
            <path d="M 20 96 C 50 20 70 130 100 70 S 140 30 160 86 S 210 110 230 60 S 270 40 300 90 S 380 70 450 54" fill="none" stroke="#1B2A66" strokeWidth={5} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - sign} />
          </svg>
        </div>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0, opacity: c }}>
          <path d="M 800 720 Q 1000 860 1150 850" fill="none" stroke={E5.amber} strokeWidth={4} strokeLinecap="round" />
        </svg>
        <div style={{ position: "absolute", left: 1170, top: 818, ...caps(TYPE.label, E5.amber, 3), whiteSpace: "normal", width: 640, lineHeight: 1.2, textShadow: TEXT_SHADOW, ...reveal(c, 10, 6) }}>{p.callout.text}</div>
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_ROSTER (#44, #48): the Friday night shift: five people, two more away (1.17.4.1).
// state 2: the manager leaves his box and walks to the aircraft; the box stays empty.
// ---------------------------------------------------------------------------
export type RosterProps = {
  present: number;
  away: number;
  awayAt: number;
  chips: { text: string; at: number }[];
  box: { text: string } | null;
  walk: { at: number; seconds: number } | null;
  durationSeconds: number;
};

const Person: React.FC<{ x: number; y: number; color: string; ghost?: boolean; opacity?: number }> = ({ x, y, color, ghost, opacity = 1 }) => (
  <g transform={`translate(${x} ${y})`} opacity={opacity} fill={ghost ? "none" : color} stroke={color} strokeWidth={ghost ? 4 : 0} strokeDasharray={ghost ? "10 8" : undefined}>
    <circle cx={0} cy={-78} r={28} />
    <path d="M -42 70 V -10 Q -42 -40 -12 -40 H 12 Q 42 -40 42 -10 V 70 Z" />
  </g>
);

export const Roster: React.FC<RosterProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge();
  const n = p.present + p.away;
  const x0 = 960 - ((n - 1) * 170) / 2 - (p.walk ? 220 : 0);
  const y = 520;
  const away = ramp(frame, fps, p.awayAt, 0.8);
  const w = p.walk ? span(frame, fps, p.walk.at, p.walk.at + p.walk.seconds, easeInOut) : 0;
  const mx = lerp(x0, 1500, w);
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          {p.box ? <rect x={x0 - 80} y={y - 150} width={160} height={260} rx={10} fill="none" stroke={E5.amber} strokeWidth={3} strokeDasharray={w > 0.3 ? "12 10" : undefined} /> : null}
          {p.walk ? <PlaneTop x={1640} y={y - 20} deg={-90} scale={2.6} color={E5.lineDim} /> : null}
          {new Array(n).fill(0).map((_, i) => {
            const isAway = i >= p.present;
            if (i === 0) return <Person key={i} x={mx} y={y + Math.abs(Math.sin(w * Math.PI * 6)) * -8} color={E5.amber} />;
            return isAway ? <Person key={i} x={x0 + i * 170} y={y} color={E5.slate} ghost opacity={0.3 + 0.7 * away} /> : <Person key={i} x={x0 + i * 170} y={y} color={E5.ice} opacity={p.walk ? 0.45 : 1} />;
          })}
        </svg>
        {p.box ? <Label x={x0} y={y + 130} o={1} text={p.box.text} size={TYPE.small} color={E5.amber} spacing={3} /> : null}
        <div style={{ position: "absolute", left: 0, right: 0, top: 790, display: "flex", justifyContent: "center", gap: 40 }}>
          {p.chips.map((c, i) => (
            <div key={i} style={{ ...caps(TYPE.label, E5.ice, 5), padding: "14px 36px", borderRadius: 50, border: `2px solid ${E5.amber}`, background: "rgba(6,10,18,0.6)", ...reveal(ramp(frame, fps, c.at, 0.5), 12, 6) }}>{c.text}</div>
          ))}
        </div>
      </AbsoluteFill>
    </Ground>
  );
};

// Small stamp, top-left (place / date / clock): #17, #42, #70, #112.
export type Stamp05Props = { text: string; at: number; previewBacking?: boolean; durationSeconds: number };

export const Stamp05: React.FC<Stamp05Props> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge(0.2, 0.4);
  return (
    <AbsoluteFill style={{ pointerEvents: "none", background: p.previewBacking ? "linear-gradient(180deg, #2a3442 0%, #0d1118 100%)" : undefined }}>
      <div style={{ position: "absolute", left: SAFE.x + 30, top: SAFE.y - 10, padding: "12px 26px 14px 22px", borderLeft: `3px solid ${E5.amber}`, background: "linear-gradient(90deg, rgba(6,10,18,0.72), rgba(6,10,18,0.12))", ...caps(TYPE.body - 2, E5.ice, 6), textShadow: TEXT_SHADOW, ...reveal(ramp(frame, fps, p.at, 0.5) * edge, 8, 4) }}>{p.text}</div>
    </AbsoluteFill>
  );
};
