import React from "react";
import { AbsoluteFill, interpolate } from "remotion";
import { clamp, DATA_FONT } from "../brand/theme";
import { caps, Ground, Label, lerp, Tag, useEdge, useT } from "./kit";
import { E5, ease, easeInOut, ramp, reveal, span, TEXT_SHADOW, TYPE } from "./style";

// ---------------------------------------------------------------------------
// RG_FLIGHTDECK: the One-Eleven flight deck from above, nose up (so the captain's seat is
// on the left). A plan, not a survey: it shows who was where (AAIB 1.1): the door blown in
// across the radio and navigation console; the No 3 steward at the captain's waist; the
// purser's arm through the belts of the jump seat behind the left seat; the No 2 steward
// strapped into that jump seat, holding both ankles until after the landing.
// ---------------------------------------------------------------------------
export const DECK = {
  leftSeat: [790, 500] as [number, number],
  rightSeat: [1130, 500] as [number, number],
  console: [960, 470] as [number, number],
  doorway: [960, 742] as [number, number],
  galley: [960, 880] as [number, number],
  jumpSeat: [770, 672] as [number, number],
  waist: [846, 372] as [number, number], // standing at the captain's waist, by the left screen
  besideJump: [880, 650] as [number, number],
  ankles: [800, 330] as [number, number], // the captain's legs, just inside the frame
  aisle: [960, 640] as [number, number],
} as const;

export type FlightDeckProps = {
  drawAt: number;
  seatLabels: { left: string; right: string; at: number } | null;
  door: { state: "closed" | "fallen"; fallAt: number | null; label: { text: string; at: number } | null };
  screenOut: boolean; // the left windscreen is gone
  captain: { at: number; slipAt: number | null } | null; // marker in the window frame; slips further out
  dots: { id: string; text: string; from: [number, number]; to: [number, number] | null; showAt: number; moveAt: number; moveSeconds: number; hideAt: number | null; side: "left" | "right" | "below" }[];
  links: { from: [number, number]; to: [number, number]; at: number; text: string; tone: "amber" | "ice" }[];
  galleyLabel: { text: string; at: number } | null;
  durationSeconds: number;
};

const Seat: React.FC<{ x: number; y: number; w: number; h: number; lit: number }> = ({ x, y, w, h, lit }) => (
  <g>
    <rect x={x - w / 2} y={y - h / 2} width={w} height={h} rx={26} fill={`rgba(127,183,230,${0.06 + 0.16 * lit})`} stroke={lit > 0.5 ? E5.line : E5.lineDim} strokeWidth={4} />
    <rect x={x - w / 2 + 10} y={y + h / 2 - 34} width={w - 20} height={30} rx={12} fill="none" stroke={lit > 0.5 ? E5.line : E5.lineDim} strokeWidth={3} />
  </g>
);

export const FlightDeck: React.FC<FlightDeckProps> = (p) => {
  const { frame, fps, t } = useT();
  const edge = useEdge();
  const draw = span(frame, fps, p.drawAt, p.drawAt + 1.0, easeInOut);
  const seats = p.seatLabels ? ramp(frame, fps, p.seatLabels.at, 0.6) : 0.4;
  const fall = p.door.state === "fallen" ? 1 : p.door.fallAt === null ? 0 : span(frame, fps, p.door.fallAt, p.door.fallAt + 0.8, ease);
  const cap = p.captain ? ramp(frame, fps, p.captain.at, 0.5) : 0;
  const slip = p.captain && p.captain.slipAt !== null ? span(frame, fps, p.captain.slipAt, p.captain.slipAt + 0.9, easeInOut) : 0;
  const hull = "M 600 990 V 420 Q 610 300 700 250 L 960 170 L 1220 250 Q 1310 300 1320 420 V 990";
  const dash = { pathLength: 1, strokeDasharray: 1, strokeDashoffset: 1 - draw };
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <path d={hull} fill="rgba(17,28,48,0.75)" stroke={E5.line} strokeWidth={6} strokeLinejoin="round" {...dash} />
          <g opacity={draw}>
            {/* windscreens: right one glazed; left one glazed, or gone */}
            <line x1={972} y1={186} x2={1206} y2={258} stroke="#7FB7E6" strokeWidth={12} strokeLinecap="round" opacity={0.8} />
            {p.screenOut ? (
              <line x1={948} y1={186} x2={714} y2={258} stroke={E5.red} strokeWidth={5} strokeDasharray="14 14" strokeLinecap="round" />
            ) : (
              <line x1={948} y1={186} x2={714} y2={258} stroke="#7FB7E6" strokeWidth={12} strokeLinecap="round" opacity={0.8} />
            )}
            {/* glareshield, control columns, console, seats, jump seat */}
            <path d="M 690 300 L 960 220 L 1230 300" fill="none" stroke={E5.lineDim} strokeWidth={4} />
            {[790, 1130].map((x) => (
              <g key={x} stroke={E5.line} strokeWidth={5} fill="none" strokeLinecap="round">
                <line x1={x} y1={330} x2={x} y2={372} />
                <path d={`M ${x - 40} 392 Q ${x - 40} 372 ${x - 18} 372 H ${x + 18} Q ${x + 40} 372 ${x + 40} 392`} />
              </g>
            ))}
            <rect x={904} y={320} width={112} height={300} rx={10} fill="rgba(6,10,18,0.6)" stroke={E5.lineDim} strokeWidth={4} />
            <Seat x={DECK.leftSeat[0]} y={DECK.leftSeat[1]} w={156} h={176} lit={seats} />
            <Seat x={DECK.rightSeat[0]} y={DECK.rightSeat[1]} w={156} h={176} lit={seats} />
            <rect x={DECK.jumpSeat[0] - 52} y={DECK.jumpSeat[1] - 40} width={104} height={84} rx={16} fill="rgba(127,183,230,0.05)" stroke={E5.lineDim} strokeWidth={3} strokeDasharray="10 8" />
            {/* rear wall and doorway */}
            <path d="M 600 730 H 890 M 1030 730 H 1320" stroke={E5.line} strokeWidth={6} strokeLinecap="round" />
            {fall < 1 ? <rect x={890} y={722 - 0} width={140 * (1 - fall * 0.2)} height={16} fill={E5.steel} opacity={1 - fall} /> : null}
            {fall > 0 ? (
              <g opacity={Math.min(1, fall * 2)} transform={`translate(${lerp(960, 966, fall)} ${lerp(730, 478, fall)}) rotate(${lerp(0, 11, fall)})`}>
                <rect x={-66} y={-128 * fall} width={132} height={256 * fall} rx={6} fill="#56677D" stroke={E5.ice} strokeWidth={4} />
                <line x1={-40} y1={-90 * fall} x2={40} y2={-90 * fall} stroke={E5.ice} strokeWidth={3} opacity={0.5} />
              </g>
            ) : null}
          </g>
          {p.links.map((l, i) => {
            const o = span(frame, fps, l.at, l.at + 0.6, ease);
            const col = l.tone === "amber" ? E5.amber : E5.ice;
            return <line key={i} x1={l.from[0]} y1={l.from[1]} x2={lerp(l.from[0], l.to[0], o)} y2={lerp(l.from[1], l.to[1], o)} stroke={col} strokeWidth={7} strokeLinecap="round" opacity={o} />;
          })}
          {p.captain ? (
            <g opacity={cap} transform={`translate(${-12 * slip} ${-40 * slip})`}>
              {/* the captain: legs inside, the rest outside, lying back over the roof (toward the tail is down the page: he is drawn at the frame only) */}
              <path d="M 792 356 L 806 250" stroke={E5.amber} strokeWidth={26} strokeLinecap="round" />
              <circle cx={810} cy={214} r={20} fill={E5.amber} />
            </g>
          ) : null}
          {p.dots.map((d) => {
            const o = ramp(frame, fps, d.showAt, 0.4) * (d.hideAt === null ? 1 : 1 - ramp(frame, fps, d.hideAt, 0.5));
            const m = d.to ? span(frame, fps, d.moveAt, d.moveAt + d.moveSeconds, easeInOut) : 0;
            const x = d.to ? lerp(d.from[0], d.to[0], m) : d.from[0];
            const y = d.to ? lerp(d.from[1], d.to[1], m) : d.from[1];
            const pulse = 1 + 0.12 * Math.sin(t * 4 + x);
            return (
              <g key={d.id} opacity={o}>
                <circle cx={x} cy={y} r={30 * pulse} fill={E5.ice} opacity={0.14} />
                <circle cx={x} cy={y} r={17} fill={E5.ice} stroke={E5.night} strokeWidth={4} />
              </g>
            );
          })}
        </svg>
        {p.dots.map((d) => {
          const o = ramp(frame, fps, d.showAt + 0.15, 0.4) * (d.hideAt === null ? 1 : 1 - ramp(frame, fps, d.hideAt, 0.4));
          const m = d.to ? span(frame, fps, d.moveAt, d.moveAt + d.moveSeconds, easeInOut) : 0;
          const x = d.to ? lerp(d.from[0], d.to[0], m) : d.from[0];
          const y = d.to ? lerp(d.from[1], d.to[1], m) : d.from[1];
          return d.side === "below" ? (
            <Label key={d.id} x={x} y={y + 34} o={o} text={d.text} size={TYPE.small + 2} spacing={3} />
          ) : (
            <Label key={d.id} x={d.side === "left" ? x - 40 : x + 40} y={y - 22} o={o} text={d.text} align={d.side === "left" ? "right" : "left"} size={TYPE.small + 2} spacing={3} />
          );
        })}
        {p.seatLabels ? (
          <>
            <Label x={560} y={DECK.leftSeat[1] - 30} o={seats} text={p.seatLabels.left} align="right" size={TYPE.body} color={E5.iceDim} />
            <Label x={1360} y={DECK.rightSeat[1] - 30} o={seats} text={p.seatLabels.right} align="left" size={TYPE.body} color={E5.iceDim} />
          </>
        ) : null}
        {p.door.label ? <Label x={1350} y={412} o={ramp(frame, fps, p.door.label.at, 0.5)} text={p.door.label.text} align="left" size={TYPE.small} spacing={1} /> : null}
        {p.door.label ? (
          <svg width={1920} height={1080} style={{ position: "absolute", inset: 0, opacity: ramp(frame, fps, p.door.label.at, 0.5) }}>
            <line x1={1040} y1={432} x2={1344} y2={432} stroke={E5.line} strokeWidth={2.5} />
          </svg>
        ) : null}
        {p.galleyLabel ? <Label x={1180} y={960} o={ramp(frame, fps, p.galleyLabel.at, 0.5)} text={p.galleyLabel.text} size={TYPE.small + 2} color={E5.slate} spacing={8} /> : null}
        {p.links.map((l, i) =>
          l.text ? <Label key={i} x={Math.min(l.from[0], l.to[0]) - 200} y={(l.from[1] + l.to[1]) / 2 - 80} o={ramp(frame, fps, l.at + 0.4, 0.5)} text={l.text} align="right" size={TYPE.body} color={l.tone === "amber" ? E5.amber : E5.ice} spacing={3} /> : null,
        )}
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// Side view of the nose, cut open (shared by RG_SIDECUT and RG_DECOMP). Nose to the left.
// ---------------------------------------------------------------------------
const NoseSide: React.FC<{ o: number; seat?: boolean }> = ({ o, seat = true }) => (
  <g opacity={o} fill="none" stroke={E5.line} strokeWidth={5} strokeLinejoin="round" strokeLinecap="round">
    <path d="M 250 690 Q 330 560 620 500" />
    <path d="M 812 318 Q 1200 262 1900 262" />
    <path d="M 250 690 Q 520 850 1900 870" />
    <path d="M 620 500 L 812 318" stroke={E5.red} strokeDasharray="14 14" strokeWidth={4} />
    <path d="M 560 690 H 1900" stroke={E5.lineDim} strokeWidth={4} />
    <path d="M 608 506 L 716 492 L 730 520" stroke={E5.lineDim} />
    <path d="M 742 690 L 752 560 M 728 548 Q 752 532 776 552" />
    {seat ? <path d="M 880 690 V 640 H 1000 V 690 M 880 640 Q 870 600 900 600 H 990 M 1000 640 L 1024 470 Q 1026 440 1004 440" stroke={E5.lineDim} /> : null}
    <path d="M 1500 262 V 870" stroke={E5.lineDim} strokeDasharray="6 12" strokeWidth={3} />
  </g>
);

// ---------------------------------------------------------------------------
// RG_SIDECUT (#33, #74, #97 fallback): a plain pictogram, no detail. state "found": bent
// back over the roof; right leg between the control column and the coaming, left leg
// against the seat cushion (as the No 2 steward found them). "slip": he slides a further
// 6 to 8 inches out. "back": the arrow back in through the window frame.
// ---------------------------------------------------------------------------
export type SideCutProps = {
  drawAt: number;
  figureAt: number;
  slip: { at: number; text: string } | null;
  back: { at: number; text: string } | null;
  tag: { text: string; at: number } | null;
  durationSeconds: number;
};

export const SideCut: React.FC<SideCutProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge();
  const o = ramp(frame, fps, p.drawAt, 0.9);
  const f = ramp(frame, fps, p.figureAt, 0.7);
  const s = p.slip ? span(frame, fps, p.slip.at, p.slip.at + 1.0, easeInOut) : 0;
  const dx = 44 * s;
  const dy = -32 * s; // along the screen line, outward
  const back = p.back ? ramp(frame, fps, p.back.at, 0.7) : 0;
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <NoseSide o={o} />
          <g opacity={f} stroke={E5.amber} strokeLinecap="round" strokeLinejoin="round" fill="none" transform={`translate(${dx} ${dy})`}>
            {/* torso back over the roof, head toward the tail */}
            <path d="M 730 392 Q 800 300 980 276" strokeWidth={46} />
            <circle cx={1040} cy={262} r={30} fill={E5.amber} stroke="none" />
            {/* legs: right to the control column / coaming, left to the seat cushion */}
            <path d={`M 730 392 Q 716 470 ${748 - dx * 0.4} ${560 - dy * 0.4}`} strokeWidth={30} />
            <path d={`M 730 392 Q 800 500 ${884 - dx * 0.6} ${606 - dy * 0.6}`} strokeWidth={30} opacity={0.75} />
          </g>
          {p.slip ? (
            <g opacity={ramp(frame, fps, p.slip.at, 0.4)} stroke={E5.ice} strokeWidth={4} strokeLinecap="round">
              <line x1={1100} y1={210} x2={1100 + 44} y2={210 - 32} />
              <line x1={1090} y1={196} x2={1110} y2={224} />
              <line x1={1134} y1={164} x2={1154} y2={192} />
            </g>
          ) : null}
          {p.back ? (
            <g opacity={back} stroke={E5.ice} strokeWidth={8} fill="none" strokeLinecap="round" strokeLinejoin="round">
              <path d={`M 1010 170 Q 820 180 ${lerp(1010, 700, back)} ${lerp(170, 440, back)}`} />
              <path d="M 742 396 L 700 440 L 760 446" opacity={back > 0.9 ? 1 : 0} />
            </g>
          ) : null}
        </svg>
        {p.slip ? <Label x={1180} y={150} o={ramp(frame, fps, p.slip.at + 0.6, 0.5)} text={p.slip.text} align="left" size={76} color={E5.ice} spacing={2} /> : null}
        {p.back ? <Label x={960} y={930} o={ramp(frame, fps, p.back.at + 0.5, 0.5)} text={p.back.text} size={TYPE.label} /> : null}
      </AbsoluteFill>
      {p.tag ? <Tag text={p.tag.text} o={ramp(frame, fps, p.tag.at, 0.6) * edge} /> : null}
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_DECOMP (#30): the air leaves through the opening in 1.13-1.46 s (calculated, AAIB
// 1.17.7); the force at the seat: about 5,357 lb = 2.4 tonnes.
// ---------------------------------------------------------------------------
export type DecompProps = { streamAt: number; watch: { at: number; seconds: number; stopAt: number; text: string }; force: { at: number; text: string }; durationSeconds: number };

export const Decomp: React.FC<DecompProps> = (p) => {
  const { frame, fps, t } = useT();
  const edge = useEdge();
  const st = ramp(frame, fps, p.streamAt, 0.4);
  const run = interpolate(frame, [p.watch.at * fps, (p.watch.at + p.watch.seconds) * fps], [0, p.watch.stopAt], clamp);
  const stopped = frame >= (p.watch.at + p.watch.seconds) * fps;
  const force = span(frame, fps, p.force.at, p.force.at + 0.7, ease);
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <NoseSide o={1} />
          {new Array(9).fill(0).map((_, i) => {
            const k = (t * 1.5 + i / 9) % 1;
            const y0 = 380 + i * 34;
            const x = lerp(1800, 760, k);
            const y = lerp(y0, 410, Math.pow(k, 1.6));
            return <line key={i} x1={x} y1={y} x2={x + 110} y2={lerp(y, y0, 0.12)} stroke={E5.ice} strokeWidth={4} strokeLinecap="round" opacity={st * (stopped ? 0.35 : 0.8) * Math.sin(k * Math.PI)} />;
          })}
          <g opacity={force}>
            <line x1={1260} y1={520} x2={lerp(1260, 800, force)} y2={lerp(520, 420, force)} stroke={E5.amber} strokeWidth={34} strokeLinecap="round" />
            <path d={`M ${lerp(1260, 800, force) + 72} ${lerp(520, 420, force) - 42} L ${lerp(1260, 800, force) - 26} ${lerp(520, 420, force) - 6} L ${lerp(1260, 800, force) + 50} ${lerp(520, 420, force) + 62}`} fill="none" stroke={E5.amber} strokeWidth={34} strokeLinecap="round" strokeLinejoin="round" />
          </g>
        </svg>
        <div style={{ position: "absolute", left: 1180, top: 96, textAlign: "left", opacity: ramp(frame, fps, p.watch.at, 0.3) }}>
          <div style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: 130, color: stopped ? E5.ice : E5.iceDim, fontVariantNumeric: "lining-nums tabular-nums", textShadow: TEXT_SHADOW }}>{stopped ? p.watch.text : `${run.toFixed(1)} s`}</div>
        </div>
        <Label x={1290} y={590} o={ramp(frame, fps, p.force.at + 0.5, 0.5)} text={p.force.text} align="left" size={84} color={E5.amber} spacing={2} />
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_ATTITUDE (#34): 6 degrees nose down, 25 degrees right bank, autopilot off (1.11.2).
// ---------------------------------------------------------------------------
export type AttitudeProps = { pitch: { deg: number; text: string; at: number }; bank: { deg: number; text: string; at: number }; lamp: { text: string; at: number }; durationSeconds: number };

export const Attitude: React.FC<AttitudeProps> = (p) => {
  const { frame, fps, t } = useT();
  const edge = useEdge();
  const pi = span(frame, fps, p.pitch.at, p.pitch.at + 1.0, easeInOut);
  const bk = span(frame, fps, p.bank.at, p.bank.at + 1.0, easeInOut);
  const lamp = ramp(frame, fps, p.lamp.at, 0.25);
  const flash = lamp * (0.55 + 0.45 * Math.sign(Math.sin((t - p.lamp.at) * 9)));
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }} fill="none" stroke={E5.line} strokeWidth={5} strokeLinejoin="round" strokeLinecap="round">
          {[520, 1400].map((x) => (
            <line key={x} x1={x - 330} y1={560} x2={x + 330} y2={560} stroke={E5.lineDim} strokeWidth={3} strokeDasharray="10 12" />
          ))}
          {/* side view, nose left */}
          <g transform={`rotate(${-p.pitch.deg * pi} 520 560)`}>
            <path d="M 250 566 Q 290 528 380 524 H 760 L 800 440 H 836 L 812 524 L 800 584 H 330 Q 270 584 250 566 Z" fill="rgba(17,28,48,0.9)" />
            <rect x={690} y={520} width={76} height={30} rx={14} fill={E5.night} />
            <path d="M 470 574 L 560 600 H 620 L 580 574" />
          </g>
          {/* from behind: right wing on the right */}
          <g transform={`rotate(${p.bank.deg * bk} 1400 560)`}>
            <circle cx={1400} cy={560} r={58} fill="rgba(17,28,48,0.9)" />
            <path d="M 1344 574 L 1090 600 M 1456 574 L 1710 600" strokeWidth={9} />
            <path d="M 1400 502 V 400 M 1320 400 H 1480" strokeWidth={7} />
            <circle cx={1326} cy={540} r={20} fill={E5.night} />
            <circle cx={1474} cy={540} r={20} fill={E5.night} />
          </g>
        </svg>
        <Label x={520} y={720} o={ramp(frame, fps, p.pitch.at + 0.5, 0.5)} text={p.pitch.text} size={76} color={E5.amber} spacing={2} />
        <Label x={1400} y={720} o={ramp(frame, fps, p.bank.at + 0.5, 0.5)} text={p.bank.text} size={76} color={E5.amber} spacing={2} />
        <div style={{ position: "absolute", left: 0, right: 0, top: 150, display: "flex", justifyContent: "center", opacity: lamp }}>
          <div style={{ ...caps(TYPE.label + 4, E5.night, 8), padding: "14px 44px", borderRadius: 8, backgroundColor: E5.red, opacity: flash, boxShadow: `0 0 40px ${E5.red}` }}>{p.lamp.text}</div>
        </div>
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_GEARFLAP (#90): three greens, flaps 45 (his words on the radio at 08:48).
// ---------------------------------------------------------------------------
export type GearFlapProps = { lampsAt: number; stagger: number; flap: { at: number; steps: number[] }; label: { text: string; at: number }; previewBacking?: boolean; durationSeconds: number };

export const GearFlap: React.FC<GearFlapProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge(0.3, 0.4);
  const green = "#5BD68A";
  const fi = Math.min(p.flap.steps.length - 1, Math.max(0, Math.floor(interpolate(frame, [p.flap.at * fps, (p.flap.at + 0.9) * fps], [0, p.flap.steps.length - 0.01], clamp))));
  const fo = ramp(frame, fps, p.flap.at, 0.4);
  return (
    <AbsoluteFill style={{ pointerEvents: "none", background: p.previewBacking ? `radial-gradient(ellipse at 50% 30%, #12203A, ${E5.night})` : undefined }}>
      <AbsoluteFill style={{ backgroundColor: "rgba(4,8,14,0.45)", opacity: edge }} />
      <AbsoluteFill style={{ opacity: edge, alignItems: "center", justifyContent: "center", flexDirection: "row", gap: 150 }}>
        <div style={{ display: "flex", gap: 46 }}>
          {[0, 1, 2].map((i) => {
            const o = ramp(frame, fps, p.lampsAt + i * p.stagger, 0.2);
            return <div key={i} style={{ width: 120, height: 120, borderRadius: 60, border: `4px solid ${o > 0.5 ? green : E5.lineDim}`, backgroundColor: `rgba(91,214,138,${0.9 * o})`, boxShadow: o > 0.5 ? `0 0 50px ${green}` : undefined, marginTop: i === 1 ? -70 : 0 }} />;
          })}
        </div>
        <div style={{ opacity: fo, textAlign: "center" }}>
          <div style={caps(TYPE.body, E5.slate, 10)}>Flaps</div>
          <div style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: 190, lineHeight: 1, color: E5.ice, fontVariantNumeric: "lining-nums tabular-nums", textShadow: TEXT_SHADOW }}>{p.flap.steps[fi]}</div>
        </div>
      </AbsoluteFill>
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 190, textAlign: "center", ...caps(TYPE.label + 6, E5.ice, 8), ...reveal(ramp(frame, fps, p.label.at, 0.5) * edge, 10, 6) }}>{p.label.text}</div>
    </AbsoluteFill>
  );
};
