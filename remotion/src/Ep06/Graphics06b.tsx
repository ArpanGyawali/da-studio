import React from "react";
import { AbsoluteFill, Img, interpolate, random, staticFile } from "remotion";
import { loadFont as loadDevanagari } from "@remotion/google-fonts/NotoSansDevanagari";
import { clamp, DATA_FONT, DISPLAY_FONT } from "../brand/theme";
import { caps, lerp, useT } from "../Ep05/kit";
import { easeInOut, ramp, reveal, span } from "../Ep04/style";
import { C6, Night, Seat, Snow, soft, TakeoffStrip } from "./Graphics06";
import NAMES_AT from "../../../episodes/06-air-florida-90/visuals/blender/names_at.json";

// Episode 06 flat graphics for everything after the take-off. Same rules as Graphics06.tsx: one idea each, times in
// seconds from the shot's start, official or attributed words only.
const S: React.FC<{ children: React.ReactNode; style?: React.CSSProperties }> = ({ children, style }) => (
  <svg viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0, ...style }}>{children}</svg>
);
const serif = (size: number, color = "#fff"): React.CSSProperties => ({ fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: size, lineHeight: 1.14, color, textShadow: soft, fontVariantNumeric: "lining-nums" });
const data = (size: number, color = "#fff"): React.CSSProperties => ({ fontFamily: DATA_FONT, fontWeight: 800, fontSize: size, lineHeight: 1, letterSpacing: -1, color, textShadow: soft, fontVariantNumeric: "tabular-nums" });
const curly = (s: string) => s.replace(/'/g, "’");
const Glow = () => (
  <defs>
    <radialGradient id="gl"><stop offset="0" stopColor="#FFE9CC" stopOpacity="0.95" /><stop offset="0.25" stopColor="#FFD9A3" stopOpacity="0.45" /><stop offset="1" stopColor="#FFD9A3" stopOpacity="0" /></radialGradient>
  </defs>
);
const Light: React.FC<{ x: number; y: number; r: number; o?: number }> = ({ x, y, r, o = 1 }) => (
  <g opacity={o}><circle cx={x} cy={y} r={r * 4} fill="url(#gl)" /><circle cx={x} cy={y} r={r} fill="#FFF6E6" /></g>
);

// ---------------------------------------------------------------- words on picture
export const Name06: React.FC<{ name: string; role?: string; at?: number; hold?: number }> = ({ name, role, at = 0.4, hold = 3.6 }) => {
  const { frame, fps, t } = useT();
  return (
    <AbsoluteFill style={{ opacity: interpolate(t, [at + hold, at + hold + 0.4], [1, 0], clamp) }}>
      <AbsoluteFill style={{ background: "linear-gradient(0deg, rgba(3,7,13,0.72) 0%, rgba(3,7,13,0) 38%)", opacity: ramp(frame, fps, at - 0.2, 0.4) }} />
      <div style={{ position: "absolute", left: 130, bottom: 150 }}>
        <div style={{ position: "absolute", left: 0, top: 6, width: 5, height: `${100 * span(frame, fps, at, at + 0.5)}%`, background: C6.light, boxShadow: `0 0 18px ${C6.glow}` }} />
        <div style={{ marginLeft: 36, ...serif(92), ...reveal(ramp(frame, fps, at + 0.1, 0.4)) }}>{name}</div>
        {role ? <div style={{ marginLeft: 40, marginTop: 10, ...caps(38, C6.light, 5), textShadow: soft, ...reveal(ramp(frame, fps, at + 0.35, 0.4)) }}>{role}</div> : null}
      </div>
    </AbsoluteFill>
  );
};

// Two figures at the two sides of the picture.
export const Pair06: React.FC<{ a: [string, string]; b: [string, string]; aAt?: number; bAt?: number; aColor?: string; bColor?: string; y?: number; solid?: boolean }> = ({ solid, a, b, aAt = 0.2, bAt = 0.9, aColor = C6.light, bColor = C6.ice, y = 800 }) => {
  const { frame, fps } = useT();
  const one = (v: [string, string], at: number, color: string, side: "left" | "right") => (
    <div style={{ position: "absolute", top: y, [side]: 130, textAlign: side, ...reveal(ramp(frame, fps, at, 0.4)) }}>
      <div style={data(150)}>{v[0]}</div>
      <div style={{ ...caps(44, color, 5), marginTop: 14, textShadow: soft }}>{v[1]}</div>
    </div>
  );
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: solid ? "linear-gradient(0deg, rgb(3,7,13) 0%, rgb(3,7,13) 25%, rgba(3,7,13,0) 38%)" : "linear-gradient(0deg, rgba(3,7,13,0.8) 0%, rgba(3,7,13,0) 42%)" }} />
      {one(a, aAt, aColor, "left")}
      {one(b, bAt, bColor, "right")}
    </AbsoluteFill>
  );
};

// A quotation over darkened picture. lit = the phrase that turns warm.
export const Quote06: React.FC<{ text: string; who: string; at?: number; litAt?: number; lit?: string; size?: number; dark?: number }> = ({ text, who, at = 0.2, lit, litAt = 1.5, size = 108, dark = 0.66 }) => {
  const { t, frame, fps, secs } = useT();
  const s = curly(text);
  const L = lit ? curly(lit) : "";
  const from = L ? s.indexOf(L) : -1;
  let pos = 0;
  const u = ramp(frame, fps, litAt, 0.6);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: `rgba(3,6,11,${dark})`, opacity: interpolate(t, [at - 0.7, at - 0.1], [0, 1], clamp) }} />
      <div style={{ position: "absolute", left: 190, right: 190, top: 0, bottom: 60, display: "flex", flexDirection: "column", justifyContent: "center", transform: `translateY(${interpolate(t, [0, secs], [8, -12], clamp)}px)` }}>
        <div style={{ ...serif(size), textWrap: "balance" } as React.CSSProperties}>
          {s.split(" ").map((w, k, all) => {
            const i = s.indexOf(w, pos);
            pos = i + w.length;
            const on = from >= 0 && i >= from && i < from + L.length;
            return <span key={k} style={{ display: "inline-block", marginRight: "0.25em", color: on ? `rgb(255,${Math.round(lerp(255, 217, u))},${Math.round(lerp(255, 163, u))})` : `rgba(255,255,255,${L ? lerp(1, 0.55, u) : 1})`, ...reveal(ramp(frame, fps, at + k * 0.09, 0.3), 12, 6) }}>{(k === 0 ? "“" : "") + w + (k === all.length - 1 ? "”" : "")}</span>;
          })}
        </div>
        <div style={{ ...caps(36, C6.light, 4), marginTop: 44, textShadow: soft, ...reveal(ramp(frame, fps, at + 0.7, 0.4)) }}>{who}</div>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- 2. why nobody stopped
export const FourTimes: React.FC<{ at: number[]; askAt: number }> = ({ at, askAt }) => {
  const { t, frame, fps } = useT();
  const rows: [string, string][] = [["16:00:02", "That don't seem right, does it?"], ["16:00:05", "Ah, that's not right."], ["16:00:10", "Naw, I don't think that's right."], ["16:00:23", "I don't know."]];
  const dim = interpolate(t, [askAt, askAt + 0.5], [1, 0.3], clamp);
  return (
    <Night>
      <S>
        <Glow />
        {rows.map(([k], i) => <Light key={k} x={250} y={190 + i * 172} r={17 + 3 * Math.sin(t * 3 + i)} o={ramp(frame, fps, at[i], 0.3)} />)}
      </S>
      {rows.map(([k, w], i) => (
        <div key={k} style={{ position: "absolute", left: 340, right: 150, top: 122 + i * 172, display: "flex", alignItems: "baseline", justifyContent: "space-between", opacity: dim }}>
          <span style={{ ...serif(84), whiteSpace: "nowrap", ...reveal(ramp(frame, fps, at[i], 0.3), 12, 6) }}>“{curly(w)}”</span>
          <span style={{ ...caps(34, C6.slate, 3), ...reveal(ramp(frame, fps, at[i] + 0.1, 0.3)) }}>{k}</span>
        </div>
      ))}
      <TakeoffStrip from="16:00:23" to="16:00:33" marks={rows.map(([k], i) => ({ time: k, at: at[i] }))} />
    </Night>
  );
};

// A class of cockpits: two pilots in each, the same question to all of them.
export const Cockpits: React.FC = () => {
  const { t, frame, fps, secs } = useT();
  const z = lerp(1.35, 1, easeInOut(Math.min(1, t / (secs * 0.8))));
  return (
    <Night>
      <S style={{ transform: `scale(${z})` }}>
        <Glow />
        {new Array(15).fill(0).map((_, i) => {
          const x = 280 + (i % 5) * 340, y = 210 + Math.floor(i / 5) * 290;
          const o = ramp(frame, fps, 0.1 + random(`ck${i}`) * 0.9, 0.5);
          const pulse = 0.5 + 0.5 * Math.sin(t * 2.4 - i * 0.6);
          return (
            <g key={i} transform={`translate(${x} ${y})`} opacity={o}>
              <path d="M0 -112 C62 -108 104 -56 116 20 L120 104 L-120 104 L-116 20 C-104 -56 -62 -108 0 -112 Z" fill="#142133" stroke={C6.line} strokeWidth={4} />
              <path d="M-74 -28 Q0 -62 74 -28 L62 0 Q0 -24 -62 0 Z" fill="#6F8CA8" opacity={0.45} />
              <circle cx={-44} cy={56} r={19} fill={C6.ice} opacity={0.55 + 0.4 * pulse} />
              <circle cx={44} cy={56} r={19} fill={C6.light} opacity={0.55 + 0.4 * (1 - pulse)} />
            </g>
          );
        })}
      </S>
    </Night>
  );
};

// The captain's words go straight to the mistake. The first officer's go round it.
export const OrderHint: React.FC<{ orderAt: number; hintAt: number }> = ({ orderAt, hintAt }) => {
  const { t, frame, fps } = useT();
  const a = span(frame, fps, orderAt, orderAt + 0.45), b = span(frame, fps, hintAt, hintAt + 1.7);
  const hit = interpolate(t, [orderAt + 0.42, orderAt + 0.55, orderAt + 1.3], [0, 1, 0], clamp);
  const L = 1500;
  return (
    <Night>
      <S>
        <defs><radialGradient id="seatglow"><stop offset="0" stopColor="#FFD9A3" stopOpacity="0.5" /><stop offset="1" stopColor="#FFD9A3" stopOpacity="0" /></radialGradient></defs>
        <g transform={`translate(960 210) scale(${1 + hit * 0.18})`}>
          <path d="M0 -92 L104 88 L-104 88 Z" fill="#1A1420" stroke={C6.red} strokeWidth={9} strokeLinejoin="round" />
          <path d="M0 -30 V34" stroke={C6.red} strokeWidth={15} strokeLinecap="round" /><circle cx={0} cy={62} r={9} fill={C6.red} />
          <circle r={130 + hit * 60} fill="none" stroke={C6.ice} strokeWidth={6} opacity={hit * 0.9} />
        </g>
        <line x1={560} y1={560} x2={lerp(560, 838, a)} y2={lerp(560, 292, a)} stroke={C6.ice} strokeWidth={18} strokeLinecap="round" opacity={a > 0 ? 1 : 0} />
        {a > 0.95 ? <path d="M790 288 L842 288 L838 342" fill="none" stroke={C6.ice} strokeWidth={18} strokeLinecap="round" strokeLinejoin="round" /> : null}
        <path d="M1360 560 C1420 420 1230 400 1190 330 C1150 250 1290 170 1370 110 C1440 60 1560 90 1660 40" fill="none" stroke={C6.light} strokeWidth={11} strokeLinecap="round" strokeDasharray="4 30" opacity={b > 0 ? 0.95 : 0} mask="url(#hm)" />
        <mask id="hm"><path d="M1360 560 C1420 420 1230 400 1190 330 C1150 250 1290 170 1370 110 C1440 60 1560 90 1660 40" fill="none" stroke="#fff" strokeWidth={60} strokeDasharray={`${L * b} ${L}`} /></mask>
        <Seat x={560} lit={ramp(frame, fps, orderAt - 0.4, 0.4)} />
        <Seat x={1360} lit={ramp(frame, fps, hintAt - 0.4, 0.4)} />
      </S>
      {([[560, "Captains", "Orders", orderAt], [1360, "First officers", "Hints", hintAt]] as const).map(([x, a1, b1, k]) => (
        <div key={a1} style={{ position: "absolute", left: x - 400, width: 800, top: 822, textAlign: "center" }}>
          <div style={{ ...caps(34, C6.dim, 5), opacity: ramp(frame, fps, 0.2, 0.4) }}>{a1}</div>
          <div style={{ ...serif(104), ...reveal(ramp(frame, fps, k, 0.4)) }}>{b1}</div>
        </div>
      ))}
    </Night>
  );
};

// Only one of the two seats reaches the levers.
export const OnlyCaptain: React.FC<{ at: number }> = ({ at }) => {
  const { t, frame, fps, secs } = useT();
  const u = span(frame, fps, at, at + 0.7), v = span(frame, fps, 0.2, 1.0);
  const z = lerp(1.0, 1.08, t / secs);
  return (
    <Night>
      <AbsoluteFill style={{ transform: `scale(${z})` }}>
        <S>
          <defs><radialGradient id="seatglow"><stop offset="0" stopColor="#FFD9A3" stopOpacity="0.5" /><stop offset="1" stopColor="#FFD9A3" stopOpacity="0" /></radialGradient></defs>
          <rect x={845} y={360} width={230} height={420} rx={34} fill="#0A121D" stroke={C6.line} strokeWidth={6} />
          {[905, 1015].map((x) => (
            <g key={x}>
              <rect x={x - 8} y={410} width={16} height={300} rx={8} fill="#000" stroke={C6.line} strokeWidth={3} />
              <rect x={x - 38} y={lerp(430, 640, u)} width={76} height={54} rx={18} fill={u > 0.1 ? C6.green : C6.ice} style={{ filter: u > 0.1 ? "drop-shadow(0 0 22px rgba(143,227,176,0.8))" : undefined }} />
            </g>
          ))}
          <Seat x={470} lit={u} />
          <Seat x={1450} lit={1} />
          <path d={`M600 590 L${lerp(600, 826, u)} ${lerp(590, 520, u)}`} stroke={C6.green} strokeWidth={16} strokeLinecap="round" opacity={u > 0 ? 1 : 0} />
          <path d={`M1320 590 L${lerp(1320, 1165, v)} ${lerp(590, 545, v)}`} stroke={C6.light} strokeWidth={12} strokeLinecap="round" strokeDasharray="4 26" />
          <path d="M1142 500 V590" stroke={C6.red} strokeWidth={12} strokeLinecap="round" opacity={v > 0.95 ? 1 : 0} />
        </S>
      </AbsoluteFill>
      <div style={{ position: "absolute", left: 0, right: 0, top: 130, textAlign: "center", ...serif(104), ...reveal(ramp(frame, fps, at + 0.3, 0.4)) }}>Only the captain</div>
      <div style={{ position: "absolute", left: 70, width: 800, top: 836, textAlign: "center", ...caps(36, C6.dim, 5) }}>Captain</div>
      <div style={{ position: "absolute", left: 1050, width: 800, top: 836, textAlign: "center", ...caps(36, C6.light, 5) }}>First officer</div>
    </Night>
  );
};

// ---------------------------------------------------------------- 3. forty-nine minutes
const mins = (m: number) => `${Math.floor(m / 60)}:${String(Math.floor(m % 60)).padStart(2, "0")}`;
export const ClockBack: React.FC<{ from?: number; to?: number; at?: number; end?: number }> = ({ from = 959, to = 910, at = 0.4, end }) => {
  const { frame, fps, secs } = useT();
  const u = span(frame, fps, at, end ?? secs - 1);
  const m = lerp(from, to, u);
  const cx = 960, cy = 440, R = 330;
  const hand = (turn: number, len: number, w: number, c: string) => <line x1={cx} y1={cy} x2={cx + Math.sin(turn * 2 * Math.PI) * len} y2={cy - Math.cos(turn * 2 * Math.PI) * len} stroke={c} strokeWidth={w} strokeLinecap="round" />;
  const a0 = (from / 60) * 360 - 90, a1 = (m / 60) * 360 - 90, P = (a: number) => `${cx + (R + 30) * Math.cos((a * Math.PI) / 180)} ${cy + (R + 30) * Math.sin((a * Math.PI) / 180)}`;
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 100% 90% at 50% 38%, #1A2A42 0%, #0B1422 50%, #05080E 100%)" }}>
      <AbsoluteFill style={{ transform: "scaleY(-1)" }}><Snow n={120} opacity={0.7} wind={-0.3} /></AbsoluteFill>
      <S>
        <circle cx={cx} cy={cy} r={R} fill="rgba(5,10,18,0.72)" stroke={C6.ice} strokeWidth={6} />
        {new Array(60).fill(0).map((_, i) => { const a = (i / 60) * 2 * Math.PI, b = i % 5 === 0; return <line key={i} x1={cx + Math.sin(a) * (R - (b ? 44 : 22))} y1={cy - Math.cos(a) * (R - (b ? 44 : 22))} x2={cx + Math.sin(a) * (R - 8)} y2={cy - Math.cos(a) * (R - 8)} stroke={C6.ice} strokeWidth={b ? 9 : 3} opacity={0.85} />; })}
        {u > 0.002 ? <path d={`M${P(a0)} A${R + 30} ${R + 30} 0 ${a0 - a1 > 180 ? 1 : 0} 0 ${P(a1)}`} fill="none" stroke={C6.light} strokeWidth={14} strokeLinecap="round" style={{ filter: `drop-shadow(0 0 16px ${C6.glow})` }} /> : null}
        {hand((m / 720) % 1, 185, 18, C6.ice)}
        {hand((m / 60) % 1, 275, 11, C6.light)}
        <circle cx={cx} cy={cy} r={18} fill={C6.light} />
      </S>
      <div style={{ position: "absolute", left: 0, right: 0, top: 838, textAlign: "center", ...data(130) }}>{mins(m)}</div>
    </AbsoluteFill>
  );
};

const FLAP = " ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:";
const Flaps: React.FC<{ text: string; n: number; at: number; w?: number; color?: string; spin?: number }> = ({ text, n, at, w = 66, color = C6.ice, spin = 0.5 }) => {
  const { frame, t } = useT();
  return (
    <div style={{ display: "flex", gap: 6 }}>
      {text.padEnd(n).slice(0, n).split("").map((c, i) => {
        const stop = at + i * 0.035 + spin * (0.5 + random(`fl${text}${i}`) * 0.5);
        const ch = t < at ? " " : t < stop ? FLAP[Math.floor(random(`f${i}${Math.floor(frame / 2)}`) * FLAP.length)] : c;
        return (
          <div key={i} style={{ position: "relative", width: w, height: w * 1.42, background: "linear-gradient(180deg,#1C2126 0%,#14181C 49%,#0B0E11 50%,#171C21 100%)", borderRadius: 7, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: DATA_FONT, fontWeight: 600, fontSize: w * 1.06, color, lineHeight: 1 }}>
            {ch}
            <div style={{ position: "absolute", left: 0, right: 0, top: "50%", height: 3, marginTop: -1, background: "#05070A" }} />
          </div>
        );
      })}
    </div>
  );
};
export const Board: React.FC<{ lateAt: number; closedAt: number }> = ({ lateAt, closedAt }) => {
  const { frame, fps, t, secs } = useT();
  const now = Math.floor(lerp(855, 910, span(frame, fps, 0.7, lateAt)));
  const row = (label: string, k: number, el: React.ReactNode) => (
    <div style={{ display: "flex", alignItems: "center", gap: 50 }} key={k}><div style={{ width: 300, textAlign: "right", ...caps(38, C6.slate, 4) }}>{label}</div>{el}</div>
  );
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 90% 80% at 50% 45%, #1B222B 0%, #0A0E13 70%, #05070A 100%)" }}>
      <div style={{ position: "absolute", left: 130, top: 170, display: "flex", flexDirection: "column", gap: 44, transform: `scale(${lerp(1, 1.04, t / secs)})`, transformOrigin: "40% 50%" }}>
        {row("To", 0, <Flaps text="FORT LAUDERDALE" n={16} at={0} />)}
        {row("Due out", 1, <Flaps text="14:15" n={5} at={0.1} w={100} />)}
        {row("Time now", 2, (
          <div style={{ ...data(142, C6.light), letterSpacing: 4 }}>{mins(now)}</div>
        ))}
        {row("", 3, <Flaps text="AIRPORT CLOSED" n={16} at={closedAt} color={C6.light} />)}
      </div>
      <Snow n={40} opacity={0.35} />
    </AbsoluteFill>
  );
};

const Flake: React.FC<{ x: number; y: number; r: number; o: number; c?: string; rot?: number }> = ({ x, y, r, o, c = C6.ice, rot = 0 }) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${0.5 + o * 0.5})`} opacity={o} stroke={c} strokeWidth={r * 0.1} strokeLinecap="round" fill="none">
    {new Array(6).fill(0).map((_, i) => <path key={i} transform={`rotate(${i * 60})`} d={`M0 0 V${-r} M0 ${-r * 0.45} L${-r * 0.24} ${-r * 0.68} M0 ${-r * 0.45} L${r * 0.24} ${-r * 0.68} M0 ${-r * 0.72} L${-r * 0.15} ${-r * 0.88} M0 ${-r * 0.72} L${r * 0.15} ${-r * 0.88}`} />)}
  </g>
);
export const EightTwo: React.FC<{ eightAt: number; twoAt: number; noteAt: number }> = ({ eightAt, twoAt, noteAt }) => {
  const { t, frame, fps } = useT();
  const row = (y: number, label: string, n: number, at: number, note?: string) => (
    <React.Fragment>
      <div style={{ position: "absolute", left: 130, top: y - 96, width: 560, opacity: ramp(frame, fps, at - 0.4, 0.4) }}>
        <div style={caps(40, C6.light, 5)}>{label}</div>
        <div style={{ ...data(170), marginTop: 20, ...reveal(ramp(frame, fps, at, 0.35)) }}>{n}</div>
        {note ? <div style={{ ...caps(32, C6.dim, 3), marginTop: 16, ...reveal(ramp(frame, fps, noteAt, 0.4)) }}>{note}</div> : null}
      </div>
      <S>{new Array(n).fill(0).map((_, i) => <Flake key={i} x={780 + i * 138} y={y + 34} r={62} o={ramp(frame, fps, at + i * 0.16, 0.35)} rot={t * 7 + i * 13} />)}</S>
    </React.Fragment>
  );
  return (
    <Night>
      {row(330, "Captain", 8, eightAt)}
      <div style={{ position: "absolute", left: 130, right: 130, top: 545, height: 3, background: C6.line, opacity: 0.35 }} />
      {row(740, "First officer", 2, twoAt, "with this airline")}
    </Night>
  );
};

// The snow on the wing against an inch rule: it stops between a quarter and a half.
export const SnowInch: React.FC<{ at: number; text: string; time: string; allAt: number }> = ({ at, text, time, allAt }) => {
  const { frame, fps } = useT();
  const u = span(frame, fps, at + 0.4, at + 3.4), y0 = 940, inch = 860;
  const h = lerp(30, 0.375 * inch, u);
  const w = lerp(1180, 2100, span(frame, fps, allAt, allAt + 0.9));
  const top = new Array(121).fill(0).map((_, i) => { const px = (i / 120) * w; return `${-20 + px} ${y0 - h * Math.min(1, (w - px) / 70) ** 0.5 * (1 + 0.028 * Math.sin(px * 0.011) + 0.018 * Math.sin(px * 0.031 + 1))}`; });
  return (
    <AbsoluteFill style={{ background: "linear-gradient(180deg, #1A2636 0%, #2A3A4E 60%, #16202E 100%)" }}>
      <Snow n={120} opacity={0.8} wind={0.5} />
      <S>
        <defs><linearGradient id="snw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#F4F9FD" /><stop offset="1" stopColor="#A9BED2" /></linearGradient></defs>
        <path d={`M-20 ${y0} L${top.join(" L")} L${-20 + w} ${y0} Z`} fill="url(#snw)" />
        <rect x={-20} y={y0} width={1980} height={160} fill="#39434F" /><rect x={-20} y={y0} width={1980} height={8} fill="#8A98AA" />
        {/* the rule */}
        <g transform="translate(1500 0)" opacity={ramp(frame, fps, at, 0.4)}>
          <rect x={0} y={y0 - inch * 0.58} width={190} height={inch * 0.58} rx={6} fill="rgba(6,10,16,0.88)" stroke={C6.light} strokeWidth={4} />
          {new Array(9).fill(0).map((_, i) => <line key={i} x1={0} x2={i % 4 === 0 ? 74 : i % 2 === 0 ? 48 : 28} y1={y0 - (i / 16) * inch} y2={y0 - (i / 16) * inch} stroke={C6.light} strokeWidth={5} />)}
          {([["¼", 0.25], ["½", 0.5]] as const).map(([s, v]) => <text key={s} x={92} y={y0 - v * inch + 26} fontFamily={DATA_FONT} fontWeight={600} fontSize={76} fill="#fff">{s}</text>)}
          <line x1={-1500} x2={0} y1={y0 - h} y2={y0 - h} stroke={C6.light} strokeWidth={4} strokeDasharray="16 14" opacity={0.75} />
        </g>
      </S>
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(3,7,13,0.75) 0%, rgba(3,7,13,0) 50%)" }} />
      <div style={{ position: "absolute", left: 130, top: 110, width: 1330 }}>
        <div style={caps(34, C6.light, 5)}>First officer<span style={{ color: C6.dim, marginLeft: 26, letterSpacing: 2 }}>{time}</span></div>
        <div style={{ ...serif(82), marginTop: 16 }}>{curly(text).split(" ").map((x, k, a) => <span key={k} style={{ display: "inline-block", marginRight: "0.25em", ...reveal(ramp(frame, fps, at + k * 0.19, 0.25), 10, 6) }}>{(k ? "" : "“") + x + (k === a.length - 1 ? "”" : "")}</span>)}</div>
      </div>
    </AbsoluteFill>
  );
};

// The after-start checklist as it was read (App. F, 15:38:16), stopping at the last answer.
export const Checklist: React.FC<{ iceAt: number }> = ({ iceAt }) => {
  const { t, frame, fps, secs } = useT();
  const items: [string, string][] = [["Electrical", "Generators"], ["Pitot heat", "On"], ["Anti-ice", ""]];
  const at = [iceAt * 0.3, iceAt * 0.62, iceAt];
  const push = span(frame, fps, iceAt - 0.2, secs);
  return (
    <Night>
      <AbsoluteFill style={{ transform: `translateY(${-90 * push}px) scale(${1 + 0.12 * push})` }}>
        <div style={{ position: "absolute", left: 290, right: 290, top: 170, ...caps(36, C6.slate, 6) }}>After start<span style={{ marginLeft: 26, letterSpacing: 2 }}>15:38</span></div>
        {items.map(([a, b], i) => {
          const last = i === 2, o = ramp(frame, fps, at[i], 0.3);
          return (
            <div key={a} style={{ position: "absolute", left: 290, right: 290, top: 270 + i * 190, height: 150, display: "flex", alignItems: "center", justifyContent: "space-between", borderBottom: `3px solid rgba(110,130,153,0.4)`, opacity: o * (last ? 1 : lerp(1, 0.4, push)) }}>
              <span style={serif(last ? 118 : 92)}>{a}</span>
              {b ? <span style={{ ...serif(92, C6.dim), ...reveal(ramp(frame, fps, at[i] + 0.4, 0.25)) }}>{b}</span> : <span style={{ width: 270, height: 100, borderRadius: 10, border: `5px solid ${C6.light}`, opacity: 0.35 + 0.65 * Math.abs(Math.sin((t - iceAt) * 2.6)), boxShadow: `0 0 40px ${C6.glow}` }} />}
            </div>
          );
        })}
      </AbsoluteFill>
    </Night>
  );
};

// The real FBI page (NTSB report, Appendix G, p. 134). The finding lights up; its last word stays covered until t11 says it.
export const FbiPage: React.FC<{ findAt: number }> = ({ findAt }) => {
  const { frame, fps, t, secs } = useT();
  const u = span(frame, fps, findAt - 1.6, findAt), W = lerp(1500, 2500, u) * lerp(1, 1.04, t / secs), H = (W * 4269) / 3000;
  const cx = lerp(0.56, 0.558, u), cy = lerp(0.19, 0.744, u);
  const hl = (x0: number, x1: number, y: number, k: number) => <div style={{ position: "absolute", left: `${x0 * 100}%`, top: `${y * 100}%`, width: `${(x1 - x0) * 100 * span(frame, fps, findAt + k, findAt + k + 0.6)}%`, height: "1.5%", background: "rgba(255,196,92,0.6)", mixBlendMode: "multiply" }} />;
  return (
    <AbsoluteFill style={{ background: "#0A0E14", overflow: "hidden" }}>
      <div style={{ position: "absolute", width: W, height: H, left: 960 - cx * W, top: 540 - cy * H, transform: "rotate(-0.6deg)", transformOrigin: `${cx * 100}% ${cy * 100}%` }}>
        <Img src={staticFile("episodes/06/photos/fbi_page.png")} style={{ width: "100%", height: "100%", filter: "sepia(0.28) brightness(0.9)" }} />
        {hl(0.358, 0.84, 0.7465, 0.1)}
        <div style={{ position: "absolute", left: "77.2%", top: "74.4%", width: "7%", height: "1.45%", background: "#0B0E12" }} />
      </div>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 75% 70% at 50% 50%, rgba(0,0,0,0) 45%, rgba(3,6,10,0.72) 100%)" }} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- 4. twenty-four seconds
export const ControlShake: React.FC<{ at: number }> = ({ at }) => {
  const { frame, fps, t } = useT();
  const on = ramp(frame, fps, at, 0.15);
  const col = (a: number, o: number, k: number) => (
    <g key={k} transform={`rotate(${a} 900 1130)`} opacity={o} stroke={C6.ice} fill="none" strokeLinecap="round">
      <path d="M900 1130 C900 960 890 860 870 700" strokeWidth={44} stroke="#5B6C80" />
      <path d="M900 1130 C900 960 890 860 870 700" strokeWidth={26} stroke="#2B3848" />
      <path d="M700 380 C672 470 690 560 770 580 L970 580 C1050 560 1068 470 1040 380" strokeWidth={46} />
      <path d="M700 380 C672 470 690 560 770 580 L970 580 C1050 560 1068 470 1040 380" strokeWidth={28} stroke="#1D2836" />
      <rect x={800} y={536} width={140} height={150} rx={26} fill="#1D2836" strokeWidth={8} />
    </g>
  );
  const w = (p: number) => on * 3.4 * Math.sin((frame + p) * 2.6) + on * 1.3 * Math.sin((frame + p) * 5.1);
  return (
    <Night>
      <AbsoluteFill style={{ transform: `translate(${on * 7 * Math.sin(frame * 3.1)}px, ${on * 6 * Math.cos(frame * 2.3)}px) scale(${lerp(1.02, 1.1, Math.min(1, t / 6))})` }}>
        <S>
          <path d="M-20 330 Q960 210 1940 330 L1940 390 Q960 280 -20 390 Z" fill="#0A121D" stroke={C6.line} strokeWidth={5} />
          {new Array(9).fill(0).map((_, i) => <circle key={i} cx={240 + i * 180} cy={318 - Math.sin((i / 8) * Math.PI) * 58} r={42} fill="#0E1826" stroke={C6.line} strokeWidth={5} opacity={0.8} />)}
          {on > 0 ? [-3, -2, -1].map((p) => col(w(p), 0.22, p)) : null}
          {col(w(0), 1, 9)}
        </S>
      </AbsoluteFill>
      <div style={{ position: "absolute", right: 130, bottom: 190, textAlign: "right", opacity: on * (0.6 + 0.4 * Math.sign(Math.sin(t * 16))) }}>
        <div style={{ ...data(118, C6.red) }}>STALL</div><div style={{ ...caps(48, "#fff", 8), marginTop: 12 }}>Warning</div>
      </div>
    </Night>
  );
};

export const Calls06: React.FC<{ at: number[] }> = ({ at }) => {
  const { frame, fps } = useT();
  const rows: [string, string][] = [["16:00:45", "Forward, forward."], ["16:00:48", "We only want five hundred."], ["16:00:50", "Come on, forward."], ["16:00:53", "Forward."], ["16:00:55", "Just barely climb."]];
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: "rgba(3,6,11,0.62)" }} />
      <AbsoluteFill style={{ transform: `translate(${4 * Math.sin(frame * 3.1)}px, ${4 * Math.cos(frame * 2.3)}px)` }}>
        <div style={{ position: "absolute", left: 170, top: 90, ...caps(34, C6.dim, 5) }}>Captain</div>
        {rows.map(([k, w], i) => (
          <div key={k} style={{ position: "absolute", left: 170, right: 170, top: 160 + i * 156, display: "flex", justifyContent: "space-between", alignItems: "baseline", ...reveal(ramp(frame, fps, at[i], 0.2), 10, 5) }}>
            <span style={serif(104)}>“{w}”</span><span style={caps(36, C6.dim, 3)}>{k}</span>
          </div>
        ))}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// One line, shaking with the aircraft.
export const LastWords: React.FC<{ who: string; time: string; text: string; at?: number; whiteAt?: number }> = ({ who, time, text, at = 0.1, whiteAt }) => {
  const { frame, fps, t } = useT();
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: "#04070C" }} />
      <AbsoluteFill style={{ opacity: 0.6 }}><Snow n={110} wind={-2.6} opacity={0.5} /></AbsoluteFill>
      <div style={{ position: "absolute", left: 170, right: 170, top: 0, bottom: 0, display: "flex", flexDirection: "column", justifyContent: "center", transform: `translate(${6 * Math.sin(frame * 3.1)}px, ${5 * Math.cos(frame * 2.3)}px)`, ...{ opacity: ramp(frame, fps, at, 0.12) } }}>
        <div style={caps(36, C6.light, 5)}>{who}<span style={{ color: C6.slate, marginLeft: 26, letterSpacing: 2 }}>{time}</span></div>
        <div style={{ ...serif(150), marginTop: 18 }}>“{curly(text)}”</div>
      </div>
      {whiteAt !== undefined ? <AbsoluteFill style={{ background: "#F3F7FA", opacity: interpolate(t, [whiteAt, whiteAt + 0.07], [0, 1], clamp) }} /> : null}
    </AbsoluteFill>
  );
};
export const WhiteOut: React.FC<{ hold?: number; fade?: number }> = ({ hold = 0.1, fade = 1.6 }) => {
  const { t } = useT();
  return <AbsoluteFill style={{ background: "#F3F7FA", opacity: interpolate(t, [hold, hold + fade], [1, 0], clamp) }} />;
};

// ---------------------------------------------------------------- 5. six people
const Field: React.FC<{ fill: string; o: number }> = ({ fill, o }) => <g>{new Array(112).fill(0).map((_, i) => <polygon key={i} points={slab(i, (i % 14) * 152 + (Math.floor(i / 14) % 2) * 76 - 40 + (random(`jx${i}`) - 0.5) * 34, Math.floor(i / 14) * 150 + (random(`jy${i}`) - 0.5) * 34, 84)} fill={fill} stroke="#DCE8F2" strokeWidth={3} opacity={o * (0.7 + 0.5 * random(`jo${i}`))} />)}</g>;
const slab = (i: number, x: number, y: number, r: number) => new Array(6).fill(0).map((_, k) => { const a = (k / 6) * 2 * Math.PI + random(`sa${i}${k}`) * 0.6, q = r * (0.75 + random(`sr${i}${k}`) * 0.4); return `${x + Math.cos(a) * q},${y + Math.sin(a) * q}`; }).join(" ");
export const Boats: React.FC<{ kind: "fire" | "air" }> = ({ kind }) => {
  const { t, frame, fps, secs } = useT();
  if (kind === "fire") {
    // pushes, rides up, stops, slides back: three tries, each shorter
    const k = [0, 0.9, 1.5, 2.2, 2.8, 3.5, 4.2], v = [-260, 210, 130, 232, 160, 238, 206];
    const x = interpolate(t, k, v, clamp), hit = Math.max(0, ...[0.9, 2.2, 3.5].map((h) => (t >= h ? Math.exp(-(t - h) * 5) : 0)));
    return (
      <Night>
        <AbsoluteFill style={{ transform: `translate(${hit * 12 * Math.sin(frame * 3)}px, 0)` }}>
          <S>
            <rect x={-40} y={742} width={2000} height={380} fill="#0A1626" />
            <g transform={`translate(${x + 380} 700) rotate(${-hit * 5 + Math.sin(t * 2) * 0.8})`}>
              <path d="M-350 -10 L330 -10 Q400 -10 420 -40 L360 100 Q340 126 290 126 L-290 126 Q-330 120 -350 -10 Z" fill="#7C2B27" stroke={C6.ice} strokeWidth={5} />
              <rect x={-170} y={-140} width={260} height={130} rx={10} fill="#D9DFE5" stroke="#8A98AA" strokeWidth={4} />
              {[-140, -66, 8].map((q) => <rect key={q} x={q} y={-116} width={56} height={46} rx={6} fill="#FFD9A3" />)}
              <path d="M120 -10 V-70 L190 -92" stroke="#D9DFE5" strokeWidth={16} fill="none" strokeLinecap="round" /><path d="M-120 -140 V-240 M-120 -210 H-60" stroke={C6.ice} strokeWidth={7} />
            </g>
            <rect x={-40} y={790} width={2000} height={330} fill="rgba(10,22,38,0.78)" />
            {new Array(17).fill(0).map((_, i) => { const px = 1010 + (i % 6) * 175 + random(`bx${i}`) * 50, py = 752 + Math.floor(i / 6) * 62; const push = i % 6 === 0 ? hit * 26 : hit * 8; return <polygon key={i} points={`${px + push - 96},${py} ${px + push + 82},${py - 14} ${px + push + 98},${py + 34} ${px + push - 70},${py + 50}`} fill={i < 6 ? "#DCE8F2" : "#9DB2C6"} stroke="#F4F9FD" strokeWidth={3} />; })}
            {hit > 0.05 ? new Array(12).fill(0).map((_, i) => <circle key={i} cx={1010 + random(`ch${i}`) * 90 + (1 - hit) * (random(`cv${i}`) - 0.3) * 260} cy={735 - (1 - hit) * random(`cw${i}`) * 200} r={4 + random(`cr${i}`) * 9} fill="#EAF1F7" opacity={hit} />) : null}
          </S>
        </AbsoluteFill>
        <div style={{ position: "absolute", left: 130, top: 130, ...serif(100), ...reveal(ramp(frame, fps, 0.95, 0.4)) }}>The fire boat stops</div>
      </Night>
    );
  }
  const u = t / secs, bx = lerp(520, 1330, u), by = 640 + 90 * Math.sin(t * 1.5), yaw = 34 * Math.sin(t * 1.9) + 18 * Math.sin(t * 3.7);
  const trail = new Array(26).fill(0).map((_, i) => { const q = Math.max(0, t - i * 0.09), w = q / secs; return `${lerp(520, 1330, w)},${640 + 90 * Math.sin(q * 1.5) + 26 * Math.sin(q * 1.9)}`; }).join(" ");
  return (
    <AbsoluteFill style={{ background: "#0C1A2B" }}>
      <S>
        <Field fill="#A9BED2" o={0.5} />
        <polyline points={trail} fill="none" stroke="#0C1A2B" strokeWidth={30} opacity={0.4} strokeLinecap="round" strokeLinejoin="round" />
        <g transform={`translate(${bx} ${by}) rotate(${yaw}) scale(1.35)`}>
          <path d="M-150 -62 L90 -62 Q160 -40 172 0 Q160 40 90 62 L-150 62 Z" fill="#2E3B4A" stroke={C6.ice} strokeWidth={6} />
          <rect x={-40} y={-34} width={96} height={68} rx={10} fill="#4A5B70" /><circle cx={-116} cy={0} r={54} fill="rgba(234,241,247,0.16)" stroke={C6.ice} strokeWidth={5} />
          <path d="M-116 -50 L-116 50" stroke={C6.ice} strokeWidth={9} transform={`rotate(${frame * 57} -116 0)`} opacity={0.8} />
        </g>
      </S>
      <Snow n={70} opacity={0.6} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(3,7,13,0.86) 0%, rgba(3,7,13,0) 44%)" }} />
      <div style={{ position: "absolute", left: 130, top: 130 }}><div style={caps(36, C6.light, 5)}>The airport’s rescue boat</div><div style={{ ...serif(100), marginTop: 10, ...reveal(ramp(frame, fps, 0.8, 0.4)) }}>Never tested on ice</div></div>
    </AbsoluteFill>
  );
};

// Where a portrait should be, there is nothing. Only words arrive.
export const Description: React.FC<{ words: { text: string; at: number }[]; odd?: { text: string; at: number }; label?: string }> = ({ words, odd, label = "The helicopter crew’s description" }) => {
  const { t, frame, fps, secs } = useT();
  return (
    <Night>
      <AbsoluteFill style={{ transform: `scale(${lerp(1, 1.05, t / secs)})` }}>
        <div style={{ position: "absolute", left: 200, top: 150, width: 560, height: 740, background: "linear-gradient(180deg, #2C3B4E 0%, #182434 100%)", border: "20px solid #0A111B", outline: `3px solid ${C6.line}`, overflow: "hidden", boxShadow: "0 30px 90px rgba(0,0,0,0.7)" }}>
          <AbsoluteFill style={{ background: `radial-gradient(circle at ${50 + 14 * Math.sin(t * 0.8)}% 44%, rgba(234,241,247,0.22) 0%, rgba(234,241,247,0) 58%)` }} />
          <Snow n={50} opacity={0.55} />
        </div>
        <div style={{ position: "absolute", left: 880, top: 170, ...caps(34, C6.slate, 4), opacity: ramp(frame, fps, 0.1, 0.4) }}>{label}</div>
        {words.map((w, i) => <div key={w.text} style={{ position: "absolute", left: 880, top: 260 + i * 140, ...serif(108), ...reveal(ramp(frame, fps, w.at, 0.35)) }}>{w.text}</div>)}
        {odd ? (
          <div style={{ position: "absolute", left: 880, top: 280 + words.length * 140, ...reveal(ramp(frame, fps, odd.at, 0.35)) }}>
            <div style={{ height: 3, width: 760, background: C6.red, marginBottom: 26 }} />
            <div style={caps(34, C6.red, 4)}>The passenger in the photograph</div>
            <div style={{ ...serif(108), marginTop: 8 }}>{odd.text}</div>
          </div>
        ) : null}
      </AbsoluteFill>
    </Night>
  );
};

// ---------------------------------------------------------------- 6. Eagle One
export const Phone: React.FC<{ text: string; at: number; who: string }> = ({ text, at, who }) => {
  const { t, frame, fps } = useT();
  const ring = t < at - 0.15 && Math.floor(t * 1.6) % 2 === 0 ? 1 : 0;
  const lift = span(frame, fps, at - 0.35, at + 0.1);
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 80% at 30% 55%, #2B2A2C 0%, #12161D 55%, #05080E 100%)" }}>
      <S>
        <rect x={-20} y={850} width={1960} height={250} fill="#0B0E13" /><ellipse cx={500} cy={862} rx={420} ry={30} fill="#000" opacity={0.6} />
        <g transform={`translate(500 640) rotate(${ring * 1.4 * Math.sin(frame * 3)})`}>
          <path d="M-250 -60 Q-240 -110 -190 -112 L190 -112 Q240 -110 250 -60 L330 200 Q334 222 306 222 L-306 222 Q-334 222 -330 200 Z" fill="#D8CDB8" stroke="#F4ECDC" strokeWidth={5} />
          {new Array(12).fill(0).map((_, i) => <rect key={i} x={-118 + (i % 3) * 84} y={-58 + Math.floor(i / 3) * 62} width={66} height={46} rx={9} fill="#F6F0E4" stroke="#8C8271" strokeWidth={3} />)}
          <circle cx={226} cy={176} r={13} fill={ring ? C6.red : "#5B3A36"} style={{ filter: ring ? "drop-shadow(0 0 18px #E5534B)" : undefined }} />
          <g transform={`translate(${lift * 40} ${-lift * 190}) rotate(${-lift * 14 + ring * 3 * Math.sin(frame * 3.4)})`}>
            <path d="M-330 -110 Q-340 -214 -250 -216 Q-190 -214 -176 -176 L176 -176 Q190 -214 250 -216 Q340 -214 330 -110 Q326 -84 290 -84 L212 -84 Q182 -88 176 -128 L-176 -128 Q-182 -88 -212 -84 L-290 -84 Q-326 -84 -330 -110 Z" fill="#E9DFCB" stroke="#FBF5E9" strokeWidth={5} />
          </g>
        </g>
        {ring ? [0, 1, 2].map((i) => <g key={i} stroke={C6.light} strokeWidth={7} fill="none" strokeLinecap="round" opacity={0.8 - i * 0.2}><path d={`M${110 - i * 34} 380 Q${74 - i * 40} 440 ${100 - i * 34} 510`} /><path d={`M${890 + i * 34} 380 Q${926 + i * 40} 440 ${900 + i * 34} 510`} /></g>) : null}
      </S>
      <div style={{ position: "absolute", left: 1000, right: 110, top: 240 }}>
        <div style={serif(88)}>{curly(text).split(" ").map((w, k, a) => <span key={k} style={{ display: "inline-block", marginRight: "0.25em", ...reveal(ramp(frame, fps, at + k * 0.19, 0.25), 10, 6) }}>{(k ? "" : "“") + w + (k === a.length - 1 ? "”" : "")}</span>)}</div>
        <div style={{ ...caps(34, C6.light, 4), marginTop: 40, ...reveal(ramp(frame, fps, at + 0.6, 0.4)) }}>{who}</div>
      </div>
    </AbsoluteFill>
  );
};

const HELI = "M0 -104 C34 -104 50 -66 50 -20 C50 24 34 52 16 66 L8 196 L30 204 L30 218 L-30 218 L-30 204 L-8 196 L-16 66 C-34 52 -50 24 -50 -20 C-50 -66 -34 -104 0 -104 Z";
export const Visibility: React.FC<{ iceAt: number; gearAt: number }> = ({ iceAt, gearAt }) => {
  const { t, frame, fps, secs } = useT();
  const R = lerp(900, 330, span(frame, fps, 0.2, 1.9));
  const cx = 600, cy = 540;
  const item = (y: number, at: number, a: string) => (
    <div style={{ position: "absolute", left: 1110, top: y, display: "flex", alignItems: "center", gap: 34, ...reveal(ramp(frame, fps, at, 0.35)) }}>
      <svg width={82} height={82}><rect x={5} y={5} width={72} height={72} rx={8} fill="none" stroke={C6.red} strokeWidth={7} /><path d="M22 22 L60 60 M60 22 L22 60" stroke={C6.red} strokeWidth={9} strokeLinecap="round" /></svg>
      <span style={serif(68)}>{a}</span>
    </div>
  );
  return (
    <AbsoluteFill style={{ background: "#0C1A2B", overflow: "hidden" }}>
      <S>
        <g transform={`translate(0 ${-60 + t * 8})`}><Field fill="#8FA6BD" o={0.5} /></g>
      </S>
      <AbsoluteFill style={{ background: `radial-gradient(circle at ${cx}px ${cy}px, rgba(196,208,220,0) ${R * 0.72}px, rgba(150,166,184,0.97) ${R * 1.08}px)` }} />
      <AbsoluteFill style={{ background: "linear-gradient(90deg, rgba(4,8,14,0) 42%, rgba(4,8,14,0.92) 62%)" }} />
      <Snow n={130} opacity={0.75} wind={0.8} />
      <S>
        <circle cx={cx} cy={cy} r={R} fill="none" stroke={C6.light} strokeWidth={5} strokeDasharray="18 14" />
        <line x1={cx} y1={cy} x2={cx + R * 0.94} y2={cy + R * 0.34} stroke={C6.light} strokeWidth={6} opacity={ramp(frame, fps, 1.7, 0.3)} />
        <g transform={`translate(${cx} ${cy}) scale(0.86)`}><path d="M-68 -84 V62 M68 -84 V62 M-68 -40 H68 M-68 30 H68" stroke={C6.ice} strokeWidth={8} strokeLinecap="round" /><path d={HELI} fill="#1F4F86" stroke={C6.ice} strokeWidth={6} /><path d="M-34 -58 Q0 -92 34 -58 L26 -34 Q0 -50 -26 -34 Z" fill="#9FC4E4" /><g transform={`rotate(${frame * 41})`}><path d="M-190 0 H190 M0 -190 V190" stroke={C6.ice} strokeWidth={9} opacity={0.4} /></g><circle r={190} fill="rgba(234,241,247,0.10)" /></g>
      </S>
      <div style={{ position: "absolute", left: 1110, top: 210, ...reveal(ramp(frame, fps, 1.5, 0.4)) }}><div style={data(168)}>400 m</div><div style={{ ...caps(40, C6.light, 5), marginTop: 14 }}>All he can see</div></div>
      {item(520, iceAt, "Ice protection")}
      {item(660, gearAt, "Water rescue gear")}
      <div style={{ opacity: 0 }}>{secs}</div>
    </AbsoluteFill>
  );
};

const Ring: React.FC<{ r: number }> = ({ r }) => (
  <g><circle r={r} fill="none" stroke="#F2F4F5" strokeWidth={r * 0.46} /><circle r={r * 1.23} fill="none" stroke="#B9C3CC" strokeWidth={4} /><circle r={r * 0.77} fill="none" stroke="#B9C3CC" strokeWidth={4} />{[45, 135, 225, 315].map((a) => <rect key={a} x={-13} y={-r * 1.25} width={26} height={r * 0.5} fill="#8E9BA8" transform={`rotate(${a})`} />)}</g>
);
export const Kit: React.FC<{ at: [number, number, number] }> = ({ at }) => {
  const { t, frame, fps, secs } = useT();
  const o = at.map((a) => ramp(frame, fps, a, 0.35)), tie = span(frame, fps, at[2] + 0.5, at[2] + 1.6);
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 80% at 50% 45%, #33393F 0%, #171B20 60%, #0A0C0F 100%)" }}>
      <S style={{ transform: `scale(${lerp(1, 1.05, t / secs)})` }}>
        <g transform={`translate(400 460) scale(${0.85 + 0.15 * o[0]})`} opacity={o[0]} fill="none" stroke="#D8C9A6" strokeWidth={24}>
          {[0, 1, 2, 3].map((i) => <ellipse key={i} cx={i * 5} cy={i * 14} rx={170 - i * 8} ry={122 - i * 5} transform={`rotate(${i * 9})`} />)}
          {[0, 1, 2, 3].map((i) => <ellipse key={`s${i}`} cx={i * 5} cy={i * 14} rx={170 - i * 8} ry={122 - i * 5} transform={`rotate(${i * 9})`} stroke="#9A8A64" strokeWidth={5} strokeDasharray="9 15" />)}
        </g>
        <g transform={`translate(960 450) scale(${0.85 + 0.15 * o[1]})`} opacity={o[1]} fill="none">
          <path d="M-60 -170 C-190 -60 -190 130 0 160 C190 130 190 -60 60 -170" stroke="#4F6175" strokeWidth={52} /><path d="M-60 -170 C-190 -60 -190 130 0 160 C190 130 190 -60 60 -170" stroke="#7C90A6" strokeWidth={4} strokeDasharray="14 12" />
          <rect x={-88} y={-206} width={176} height={62} rx={12} fill="#B9C3CC" stroke="#EAF1F7" strokeWidth={5} />
        </g>
        <g transform={`translate(1520 460) scale(${0.85 + 0.15 * o[2]})`} opacity={o[2]}><Ring r={150} /></g>
        <path d="M540 560 C640 700 760 690 860 600 M1060 600 C1170 710 1290 690 1390 580" fill="none" stroke="#D8C9A6" strokeWidth={16} strokeLinecap="round" strokeDasharray={`${700 * tie} 900`} opacity={tie > 0 ? 1 : 0} />
      </S>
      {(["Ropes", "A strap", "A pool ring"] as const).map((w, i) => <div key={w} style={{ position: "absolute", left: [100, 660, 1220][i], width: 600, top: 750, textAlign: "center", ...serif(84), ...reveal(o[i]) }}>{w}</div>)}
    </AbsoluteFill>
  );
};
// After the crash: the tied-together ring gives way to a real net.
export const RescueNet: React.FC = () => {
  const { t, frame, fps, secs } = useT();
  const u = span(frame, fps, 0.5, 1.3), sway = 3 * Math.sin(t * 1.4);
  return (
    <Night>
      <S style={{ transform: `scale(${lerp(1, 1.05, t / secs)})` }}>
        <line x1={960} y1={-20} x2={960} y2={250} stroke="#D8C9A6" strokeWidth={10} />
        <g transform={`translate(960 470) rotate(${sway * 2})`} opacity={1 - u}><Ring r={140} /></g>
        <g transform={`rotate(${sway} 960 0)`} opacity={u} fill="none" stroke={C6.light} strokeLinecap="round">
          <path d="M960 230 L660 400 M960 230 L1260 400" strokeWidth={9} />
          <ellipse cx={960} cy={400} rx={300} ry={62} strokeWidth={20} stroke="#F2F4F5" />
          {new Array(13).fill(0).map((_, i) => { const a = -300 + i * 50; return <path key={i} d={`M${960 + a} ${400 + 62 * Math.sqrt(1 - (a / 300) ** 2)} Q${960 + a * 0.95} 650 ${960 + a * 0.42} 760`} strokeWidth={5} opacity={0.85} />; })}
          {[500, 590, 680, 750].map((y, i) => <path key={y} d={`M${960 - [282, 244, 188, 126][i]} ${y - 14} Q960 ${y + 60} ${960 + [282, 244, 188, 126][i]} ${y - 14}`} strokeWidth={5} opacity={0.85} />)}
        </g>
      </S>
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 110, textAlign: "center", ...serif(100), ...reveal(ramp(frame, fps, 0.9, 0.4)) }}>A real rescue net</div>
    </Night>
  );
};

// ---------------------------------------------------------------- 8. the man nobody could name
export const Newsprint: React.FC = () => {
  const { t, secs, frame, fps } = useT();
  const page = (k: number, x: number, rot: number, dy: number) => (
    <div key={k} style={{ position: "absolute", left: x, top: -180 + dy, width: 900, height: 1500, background: "linear-gradient(180deg,#DDD6C6,#CFC7B4)", transform: `rotate(${rot}deg)`, boxShadow: "0 20px 80px rgba(0,0,0,0.6)", padding: 60, boxSizing: "border-box", display: "flex", gap: 34 }}>
      {[0, 1, 2].map((c) => (
        <div key={c} style={{ flex: 1, display: "flex", flexDirection: "column", gap: 17 }}>
          {new Array(44).fill(0).map((_, i) => {
            const hit = (i * 7 + c * 5 + k * 3) % 13 === 4;
            return hit ? <div key={i} style={{ fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: 50, lineHeight: 1, color: "#15120D", background: `rgba(255,196,92,${0.75 * ramp(frame, fps, 0.3 + random(`nw${k}${c}${i}`) * 1.6, 0.3)})`, padding: "2px 6px 8px" }}>unknown</div> : <div key={i} style={{ height: 11, width: `${72 + random(`nl${k}${c}${i}`) * 28}%`, background: "rgba(30,26,20,0.3)" }} />;
          })}
        </div>
      ))}
    </div>
  );
  const u = t / secs;
  return (
    <AbsoluteFill style={{ background: "#14110D", overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `scale(${lerp(1.02, 1.12, u)})`, filter: "brightness(0.86)" }}>{page(0, -90, -5, -60 * u)}{page(1, 980, 4, 50 * u)}{page(2, 470, -1, -120 * u)}</AbsoluteFill>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 70% 70% at 50% 50%, rgba(0,0,0,0) 40%, rgba(5,4,3,0.8) 100%)" }} />
    </AbsoluteFill>
  );
};

export const PhotoDown: React.FC<{ away?: boolean; label?: string }> = ({ away, label }) => {
  const { t, frame, fps, secs } = useT();
  const u = away ? span(frame, fps, 0.6, secs + 0.4) : 0, inn = away ? 1 : span(frame, fps, 0, 1.4);
  const edge = away ? 0 : 7 * Math.max(0, Math.sin(Math.max(0, t - 2) * 1.6)) * interpolate(t, [2, 2.4], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ background: "#100D0B", overflow: "hidden" }}>
      <AbsoluteFill style={{ background: "repeating-linear-gradient(91deg, rgba(120,84,54,0.10) 0 5px, rgba(60,40,26,0.12) 5px 13px, rgba(140,98,62,0.07) 13px 30px), radial-gradient(ellipse 60% 70% at 52% 46%, #6B4A31 0%, #37261A 52%, #120C08 100%)", transform: `scale(${lerp(1, 1.06, (t + (away ? 4 : 0)) / 8)})` }} />
      <div style={{ position: "absolute", left: 690, top: 190, width: 540, height: 680, perspective: 1600, transform: `translate(${lerp(-900, 0, inn) + u * 760}px, ${lerp(120, 0, inn) - u * 150}px) rotate(${lerp(-26, -5, inn) + u * 16}deg)` }}>
        <div style={{ position: "absolute", inset: 0, background: "rgba(0,0,0,0.55)", filter: `blur(${16 + edge * 2}px)`, transform: `translate(${14 + edge * 3}px, ${20 + edge * 3}px)` }} />
        <div style={{ position: "absolute", inset: 0, background: "linear-gradient(135deg,#E9E2D2 0%,#D9D0BB 55%,#C8BEA6 100%)", transformOrigin: "0% 100%", transform: `rotateY(${-edge}deg) rotateX(${edge * 0.7}deg)` }}>
          <div style={{ position: "absolute", inset: 26, border: "2px solid rgba(90,76,54,0.18)" }} />
        </div>
      </div>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 58% 62% at 50% 48%, rgba(0,0,0,0) 40%, rgba(6,4,3,0.86) 100%)" }} />
      {label ? <div style={{ position: "absolute", left: 130, bottom: 130, ...serif(92), ...reveal(ramp(frame, fps, 0.5, 0.4)) }}>{label}</div> : null}
    </AbsoluteFill>
  );
};

export const Hospital: React.FC = () => {
  const { t, secs } = useT();
  const u = t / secs;
  return (
    <AbsoluteFill style={{ background: "#070B11", overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `scale(${lerp(1, 1.1, u)})`, transformOrigin: "58% 40%" }}>
        <AbsoluteFill style={{ background: "linear-gradient(90deg,#0B1119,#151E2A 60%,#0B1119)" }} />
        <div style={{ position: "absolute", left: 760, top: 120, width: 700, height: 600, background: "linear-gradient(180deg,#8FA5BC,#C5D2DF)", overflow: "hidden", boxShadow: "0 0 160px rgba(160,190,220,0.35)" }}>
          <div style={{ position: "absolute", left: -760, top: -120, width: 1920, height: 1080 }}><Snow n={260} opacity={1} wind={0.25} /></div>
        </div>
        <S>
          <path d="M760 120 h700 v600 h-700 Z M1110 120 V720 M760 420 H1460" fill="none" stroke="#1D2733" strokeWidth={26} /><rect x={720} y={722} width={780} height={30} fill="#28333F" />
          <polygon points="700,1080 860,752 1470,752 1720,1080" fill="rgba(180,205,230,0.10)" />
          <g fill="none" stroke="#3A4756" strokeWidth={12} strokeLinecap="round"><path d="M430 1080 V170 M360 170 H500" /></g>
          <path d="M470 176 v36 M440 212 h60 v96 q-30 34 -60 0 Z" fill="rgba(200,220,236,0.35)" stroke="#8A98AA" strokeWidth={5} /><path d="M470 322 C480 560 560 700 760 860" fill="none" stroke="#8A98AA" strokeWidth={4} />
          <circle cx={470} cy={332 + ((t * 60) % 44)} r={5} fill="#EAF1F7" opacity={0.8} />
          <path d="M-20 1100 L-20 930 Q500 850 1000 900 Q1500 930 1940 880 L1940 1100 Z" fill="#222D3A" /><path d="M-20 930 Q500 850 1000 900 Q1500 930 1940 880" fill="none" stroke="#5B6C80" strokeWidth={6} />
          <g stroke="#8A98AA" strokeWidth={20} fill="none" strokeLinecap="round"><path d="M-20 820 H1180 Q1230 820 1230 870 V1100" />{[120, 360, 600, 840, 1080].map((x) => <path key={x} d={`M${x} 830 V1100`} strokeWidth={13} />)}</g>
        </S>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const TwoWords: React.FC<{ a: string; b: string; aAt: number; bAt: number }> = ({ a, b, aAt, bAt }) => {
  const { t, frame, fps } = useT();
  const w = 0.5 + 0.5 * Math.sin((t - bAt - 0.6) * 2.2) * ramp(frame, fps, bAt + 0.6, 0.6);
  return (
    <Night>
      <div style={{ position: "absolute", left: 0, width: 960, top: 420, textAlign: "center", ...serif(190), ...reveal(ramp(frame, fps, aAt, 0.35)), color: `rgba(255,255,255,${lerp(0.55, 1, w)})` }}>{a}</div>
      <div style={{ position: "absolute", left: 960, width: 960, top: 420, textAlign: "center", ...serif(190), ...reveal(ramp(frame, fps, bAt, 0.35)), color: `rgba(255,255,255,${lerp(1, 0.55, w)})` }}>{b}</div>
      <S><line x1={960} x2={960} y1={540 - 210 * ramp(frame, fps, 0.1, 0.8)} y2={540 + 210 * ramp(frame, fps, 0.1, 0.8)} stroke={C6.light} strokeWidth={4} opacity={0.7} /></S>
    </Night>
  );
};

export const Letter: React.FC = () => {
  const { t, frame, fps, secs } = useT();
  const L = ["The President", "The White House", "Washington, D.C."];
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 70% 80% at 50% 45%, #4A3728 0%, #22180F 60%, #0D0906 100%)" }}>
      <div style={{ position: "absolute", left: 330, top: 160, width: 1260, height: 760, transform: `rotate(${lerp(-3.4, -1.6, t / secs)}deg) scale(${lerp(1, 1.06, t / secs)})`, background: "linear-gradient(135deg,#F1EBDD,#DDD3BD)", boxShadow: "0 40px 110px rgba(0,0,0,0.65)" }}>
        <svg viewBox="0 0 1260 760" style={{ position: "absolute", inset: 0 }}><path d="M0 0 L630 400 L1260 0" fill="none" stroke="rgba(90,74,50,0.10)" strokeWidth={4} />
          <g transform="translate(1070 60)"><rect width={120} height={146} fill="#C9D3DC" stroke="#F8F4EA" strokeWidth={9} strokeDasharray="11 7" /><path d="M20 112 L60 44 L100 112 Z" fill="#6E8299" /></g>
          <g stroke="#6B6257" strokeWidth={5} fill="none" opacity={0.6}><circle cx={990} cy={130} r={66} />{[0, 1, 2, 3].map((i) => <path key={i} d={`M1040 ${96 + i * 24} q26 -14 52 0 t52 0 t52 0`} />)}</g>
        </svg>
        {L.map((s, i) => {
          const u = span(frame, fps, 0.3 + i * 0.75, 1.05 + i * 0.75);
          return <div key={s} style={{ position: "absolute", left: 330 + i * 34, top: 330 + i * 100, fontFamily: "'Segoe Script','Brush Script MT',cursive", fontSize: 70, color: "#26334F", whiteSpace: "nowrap", clipPath: `inset(-20% ${(1 - u) * 100}% -20% 0)` }}>{s}</div>;
        })}
      </div>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 66% 66% at 50% 48%, rgba(0,0,0,0) 45%, rgba(5,3,2,0.75) 100%)" }} />
    </AbsoluteFill>
  );
};

// Gold Lifesaving Medal, redrawn from the public-domain picture: men in a boat in a heavy sea. It turns to a blank back.
export const Medal: React.FC<{ turnAt: number; text?: string }> = ({ turnAt, text }) => {
  const { t, frame, fps } = useT();
  const a = span(frame, fps, turnAt, turnAt + 1.6) * Math.PI + 0.16 * Math.sin(t * 1.3);
  const k = Math.cos(a), back = k < 0;
  return (
    <Night>
      <S>
        <defs>
          <linearGradient id="au" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#FFF0C2" /><stop offset="0.4" stopColor="#D9A941" /><stop offset="0.7" stopColor="#9C6B1C" /><stop offset="1" stopColor="#F0CC74" /></linearGradient>
          <linearGradient id="rb"><stop offset="0" stopColor="#8E1F24" /><stop offset="0.14" stopColor="#8E1F24" /><stop offset="0.14" stopColor="#F4F1E8" /><stop offset="0.2" stopColor="#F4F1E8" /><stop offset="0.2" stopColor="#D7B544" /><stop offset="0.8" stopColor="#D7B544" /><stop offset="0.8" stopColor="#F4F1E8" /><stop offset="0.86" stopColor="#F4F1E8" /><stop offset="0.86" stopColor="#8E1F24" /><stop offset="1" stopColor="#8E1F24" /></linearGradient>
        </defs>
        <g transform={`translate(960 ${text ? 430 : 520})`}>
          <rect x={-120} y={-420} width={240} height={200} fill="url(#rb)" />
          <g transform={`scale(${Math.max(0.03, Math.abs(k))} 1)`}>
            <path d="M-26 -222 h52 l12 52 h-76 Z" fill="url(#au)" />
            <circle cy={50} r={226} fill="url(#au)" stroke="#6E4A12" strokeWidth={5} /><circle cy={50} r={196} fill="none" stroke="#7E5716" strokeWidth={7} opacity={0.75} />
            <circle cy={50} r={176} fill={back ? "rgba(255,244,214,0.12)" : "rgba(110,74,18,0.10)"} /><path d="M-150 -30 A170 170 0 0 1 60 -108" fill="none" stroke="#FFF6DC" strokeWidth={10} strokeLinecap="round" opacity={0.55} />
          </g>
        </g>
      </S>
      {text ? <div style={{ position: "absolute", left: 0, right: 0, bottom: 130, textAlign: "center", ...serif(100), ...reveal(ramp(frame, fps, 0.5, 0.4)) }}>{text}</div> : null}
    </Night>
  );
};

export const NameSet: React.FC<{ at: number; subAt: number }> = ({ at, subAt }) => {
  const { t, frame, fps } = useT();
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(3,7,13,0.6) 0%, rgba(3,7,13,0) 50%)", opacity: ramp(frame, fps, at, 0.8) }} />
      <div style={{ position: "absolute", left: 0, right: 0, top: 170, textAlign: "center" }}>
        <div style={{ ...serif(142, "#FFF6E6"), textShadow: `${soft}, 0 0 60px ${C6.glow}` }}>{"Arland D. Williams Jr.".split("").map((c, i) => <span key={i} style={{ opacity: interpolate(t, [at + i * 0.04, at + i * 0.04 + 0.3], [0, 1], clamp), whiteSpace: "pre" }}>{c}</span>)}</div>
        <div style={{ ...caps(46, C6.light, 9), marginTop: 26, ...reveal(ramp(frame, fps, subAt, 0.5)) }}>46 years old</div>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- 8b. the lens
// The ring goes along a line of lights. Each one that lets it go drops a little.
export const LightChain: React.FC = () => {
  const { t, secs } = useT();
  const n = 6, u = Math.min(n - 1.001, (t / (secs * 0.92)) * (n - 1)), i0 = Math.floor(u), f = easeInOut(Math.min(1, (u - i0) * 1.35));
  const X = (i: number) => 260 + i * 280, Y = (i: number) => 520 + 34 * Math.sin(i * 1.9 + t * 0.7);
  const rx = lerp(X(i0), X(i0 + 1), f), ry = lerp(Y(i0), Y(i0 + 1), f) - Math.sin(f * Math.PI) * 90;
  return (
    <AbsoluteFill style={{ background: "linear-gradient(180deg, #0D1828 0%, #13243A 52%, #071019 53%, #04080E 100%)" }}>
      <Snow n={60} opacity={0.4} />
      <S>
        <Glow />
        {new Array(n).fill(0).map((_, i) => { const has = i < i0 || (i === i0 && f > 0.2); return <g key={i}><Light x={X(i)} y={Y(i) + (has ? 16 : 0)} r={24} o={has ? 0.62 : 1} /><ellipse cx={X(i)} cy={Y(i) + 180} rx={18} ry={70} fill="#FFD9A3" opacity={has ? 0.1 : 0.22} style={{ filter: "blur(9px)" }} /></g>; })}
        <g transform={`translate(${rx} ${ry}) rotate(${u * 90})`}><circle r={76} fill="none" stroke="#F2F4F5" strokeWidth={30} /><circle r={91} fill="none" stroke="#9FB0C0" strokeWidth={3} /></g>
      </S>
    </AbsoluteFill>
  );
};

// 51 medals. mode: in = they arrive; warm = 47 light up (92 %); clock = a minute passes, nothing changes; out = they fade round one empty place.
export const FiftyOne: React.FC<{ mode: "in" | "warm" | "clock" | "out"; at?: number; at2?: number }> = ({ mode, at = 0.3, at2 = 3 }) => {
  const { t, frame, fps, secs } = useT();
  const cold = new Set([7, 22, 30, 45]);
  const side = mode === "warm" || mode === "clock";
  const place = (i: number) => ({ x: 214 + (i % 17) * 93, y: 260 + Math.floor(i / 17) * 170 });
  const u = interpolate(t, [at, secs - 0.6], [0, 1], clamp);
  return (
    <Night>
      <S>
        <Glow />
        {new Array(51).fill(0).map((_, i) => {
          const { x, y } = place(i);
          const o = mode === "in" ? ramp(frame, fps, at + random(`md${i}`) * 2.2, 0.35) : 1;
          const warm = cold.has(i) ? 0 : mode === "warm" ? ramp(frame, fps, at + (i / 51) * 1.3, 0.4) : mode === "in" ? 0 : 1;
          const gone = mode === "out" ? interpolate(t, [at + random(`mo${i}`) * 1.6, at + 1.4 + random(`mo${i}`) * 1.6], [1, 0.13], clamp) : 1;
          return (
            <g key={i} transform={`translate(${x} ${y})`} opacity={o * gone}>
              {warm > 0 ? <circle r={64} fill="url(#gl)" opacity={warm * (0.55 + 0.12 * Math.sin(t * 3 + i))} /> : null}
              <rect x={-14} y={-58} width={28} height={32} fill={warm > 0.5 ? "#B8893A" : "#4A5B70"} /><circle r={29} fill={warm > 0.5 ? "#FFD48A" : "#6E8299"} stroke={warm > 0.5 ? "#FFF0CF" : "#A9BED2"} strokeWidth={4} />
            </g>
          );
        })}
        {mode === "out" ? <g transform="translate(960 800)" opacity={ramp(frame, fps, at2, 0.9)}><circle r={62} fill="rgba(4,8,14,0.6)" stroke={C6.light} strokeWidth={6} strokeDasharray="12 13" transform={`rotate(${t * 9})`} /></g> : null}
        {mode === "clock" ? <g transform="translate(960 820)"><circle r={92} fill="rgba(4,8,14,0.7)" stroke={C6.ice} strokeWidth={6} />{new Array(12).fill(0).map((_, i) => <line key={i} y1={-78} y2={-64} stroke={C6.ice} strokeWidth={5} transform={`rotate(${i * 30})`} />)}<line y2={-62} stroke={C6.light} strokeWidth={8} strokeLinecap="round" transform={`rotate(${u * 360})`} /><circle r={8} fill={C6.light} /></g> : null}
      </S>
      {side && mode === "warm" ? <div style={{ position: "absolute", left: 0, right: 0, top: 730, textAlign: "center", ...reveal(ramp(frame, fps, at + 0.5, 0.4)) }}><span style={data(150, C6.light)}>92%</span><span style={{ ...serif(84), marginLeft: 44 }}>sounded like instinct</span></div> : null}
      {mode === "in" ? <div style={{ position: "absolute", left: 0, right: 0, top: 740, textAlign: "center", ...reveal(ramp(frame, fps, at2, 0.4)) }}><span style={data(150)}>51</span><span style={{ ...serif(84), marginLeft: 44 }}>people who risked their lives</span></div> : null}
    </Night>
  );
};

// ---------------------------------------------------------------- close
// The Rewind: a slip of the picture on every cut, like tape running back.
export const RewindFx: React.FC = () => {
  const { t, frame } = useT();
  const k = Math.exp(-t * 7);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: "#EAF1F7", opacity: 0.35 * k }} />
      {[0, 1, 2, 3].map((i) => <div key={i} style={{ position: "absolute", left: 0, right: 0, top: ((random(`rw${i}`) * 1080 - frame * 46) % 1080 + 1080) % 1080, height: 10 + random(`rh${i}`) * 34, background: "rgba(234,241,247,0.16)", filter: "blur(2px)" }} />)}
      <S><g transform="translate(1720 130)" fill="#fff" opacity={0.9}><path d="M0 0 L-52 34 L0 68 Z M52 0 L0 34 L52 68 Z" /></g></S>
    </AbsoluteFill>
  );
};

export const Memorial: React.FC = () => {
  const { frame, fps, t, secs } = useT();
  const o = interpolate(t, [secs - 0.9, secs], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ background: "#04070B", opacity: 1 }}>
      <AbsoluteFill style={{ opacity: o }}>
        <Snow n={36} opacity={0.35} wind={0.1} />
        <S><Glow /><Light x={960} y={330} r={16} o={ramp(frame, fps, 0.1, 1)} /></S>
        <div style={{ position: "absolute", left: 0, right: 0, top: 450, textAlign: "center" }}>
          <div style={{ ...serif(86), ...reveal(ramp(frame, fps, 0.4, 0.9), 6, 5) }}>In memory of the 78 people who died</div>
          <div style={{ ...caps(42, C6.light, 8), marginTop: 34, ...reveal(ramp(frame, fps, 1.0, 0.9), 6, 5) }}>Washington, 13 January 1982</div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// The question, over picture.
export const Ask06: React.FC<{ text: string; at: number }> = ({ text, at }) => {
  const { frame, fps } = useT();
  const o = ramp(frame, fps, at, 0.7);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ opacity: o, background: "linear-gradient(0deg, rgba(3,7,13,0.9) 0%, rgba(3,7,13,0.62) 26%, rgba(3,7,13,0) 50%)" }} />
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 110, textAlign: "center", ...serif(150), ...reveal(o) }}>{text}</div>
    </AbsoluteFill>
  );
};

// Olian from above: his mark goes slab by slab, and the line pulls tight just short of the wreck.
export const OlianLine: React.FC = () => {
  const { t, frame, fps, secs } = useT();
  const u = interpolate(t, [0.1, secs * 0.62], [0, 1], clamp), hop = Math.min(5, Math.floor(u * 5) + easeInOut((u * 5) % 1)), k = u >= 1 ? 1 : hop / 5;
  const x = lerp(330, 1290, k), y = 560 - Math.sin(k * Math.PI) * 60;
  const tight = ramp(frame, fps, secs * 0.62, 0.3), sag = lerp(110, 0, tight), gap = ramp(frame, fps, secs * 0.62 + 0.3, 0.4);
  return (
    <AbsoluteFill style={{ background: "#0C1A2B" }}>
      <S>
        <Field fill="#A9BED2" o={0.4} />
        <path d="M-20 -20 H150 Q210 260 160 540 Q120 820 190 1100 H-20 Z" fill="#E7EEF5" />
        <path d="M1560 350 L1780 300 L1860 470 L1800 700 L1610 740 L1520 560 Z" fill="#141C27" stroke="#8A98AA" strokeWidth={6} /><path d="M1600 420 L1790 390 M1570 540 L1810 520 M1620 660 L1790 640" stroke="#5B6C80" strokeWidth={6} />
        <Glow />
        {[[1530, 420], [1500, 560], [1545, 690]].map(([a, b], i) => <Light key={i} x={a} y={b} r={13 + 2 * Math.sin(t * 3 + i)} o={0.9} />)}
        <path d={`M150 560 Q${(150 + x) / 2} ${560 + sag} ${x} ${y}`} fill="none" stroke={C6.light} strokeWidth={7} strokeLinecap="round" />
        <circle cx={x} cy={y} r={30} fill="#16314F" stroke={C6.light} strokeWidth={8} />
        <path d={`M${x + 50} ${y} H1470`} strokeDasharray="14 12" opacity={gap} stroke={C6.light} strokeWidth={6} />
      </S>
      <Snow n={80} opacity={0.6} />
      <AbsoluteFill style={{ background: "linear-gradient(0deg, rgba(3,7,13,0.86) 0%, rgba(3,7,13,0) 40%)" }} />
      <div style={{ position: "absolute", right: 130, bottom: 130, ...serif(110), ...reveal(gap) }}>A few metres short</div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- title card, his face, and the close
const { fontFamily: DEVA } = loadDevanagari("normal", { weights: ["700"], subsets: ["devanagari", "latin"] });
// `alsoIn`: the language of the second sound track, in its own script. It sits apart, so the card does not move.
export const TitleCard06: React.FC<{ title: string; date: string; alsoIn?: string }> = ({ title, date, alsoIn }) => {
  const { t, frame, fps, secs } = useT();
  const o = interpolate(t, [secs - 0.35, secs], [1, 0], clamp), l = span(frame, fps, 0.1, 0.9), sp = lerp(8, 20, t / secs);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 70% at 50% 50%, rgba(3,7,13,0.74) 0%, rgba(3,7,13,0.5) 55%, rgba(3,7,13,0.78) 100%)" }} />
      <Snow n={80} opacity={0.6} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: o }}>
        <div style={{ display: "flex", alignItems: "center", gap: 34, ...reveal(ramp(frame, fps, 0.1, 0.45)) }}>
          <div style={{ width: 190 * l, height: 3, background: C6.light }} />
          <div style={{ ...caps(50, "#fff", 13), textShadow: soft, whiteSpace: "nowrap" }}>Decision Altitude</div>
          <div style={{ width: 190 * l, height: 3, background: C6.light }} />
        </div>
        <div style={{ ...caps(34, C6.light, 11), marginTop: 20, textShadow: soft, ...reveal(ramp(frame, fps, 0.45, 0.4)) }}>presents</div>
        <div style={{ ...serif(250), fontWeight: 900, lineHeight: 1.1, marginTop: 30, letterSpacing: sp, marginRight: -sp, whiteSpace: "nowrap", ...reveal(ramp(frame, fps, 0.85, 0.5)) }}>{title}</div>
        <div style={{ ...caps(44, C6.light, 9), marginTop: 26, textShadow: soft, ...reveal(ramp(frame, fps, 1.3, 0.5)) }}>{date}</div>
        {alsoIn ? (
          <div style={{ position: "absolute", left: 0, right: 0, bottom: 104, display: "flex", justifyContent: "center", alignItems: "baseline", gap: 18, textShadow: soft, ...reveal(ramp(frame, fps, 1.7, 0.4)) }}>
            <span style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: 40, color: "#fff" }}>Also available in</span>
            <span style={{ fontFamily: DEVA, fontWeight: 700, fontSize: 54, color: C6.light }}>{alsoIn}</span>
          </div>
        ) : null}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// His real, unaltered picture, in the light that came back. `full`: a wide picture with room for the name on its left.
export const Face06: React.FC<{ file: string; name: string; note: string; full?: boolean }> = ({ file, name, note, full }) => {
  const { t, frame, fps, secs } = useT();
  const u = t / secs, o = ramp(frame, fps, 0, 0.7), src = staticFile(`episodes/06/photos/${file}`);
  const mask = "radial-gradient(ellipse 50% 50% at 50% 47%, #000 62%, rgba(0,0,0,0) 100%)";
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 60% 80% at 68% 46%, #3A2F24 0%, #15161B 52%, #05080E 100%)", overflow: "hidden" }}>
      {full ? (
        <AbsoluteFill style={{ opacity: o, transform: `scale(${lerp(1, 1.06, u)})`, transformOrigin: "56% 0%" }}><Img src={src} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "50% 0%" }} /></AbsoluteFill>
      ) : (
        <div style={{ position: "absolute", left: 960, top: 30, width: 800, height: 1040, opacity: o, transform: `scale(${lerp(1, 1.07, u)})`, transformOrigin: "50% 40%", WebkitMaskImage: mask, maskImage: mask }}><Img src={src} style={{ width: "100%", height: "100%", objectFit: "cover", filter: "sepia(0.28) brightness(0.96)" }} /></div>
      )}
      <AbsoluteFill style={{ background: "linear-gradient(90deg, rgba(8,8,12,0.82) 0%, rgba(8,8,12,0.45) 34%, rgba(8,8,12,0) 52%)" }} />
      <Snow n={26} opacity={0.22} wind={0.1} />
      <div style={{ position: "absolute", left: 120, top: 400, width: 720 }}>
        <div style={{ ...serif(92, "#FFF6E6"), whiteSpace: "pre-line", ...reveal(ramp(frame, fps, 0.25, 0.5)) }}>{name}</div>
        <div style={{ ...caps(32, C6.light, 4), marginTop: 28, textShadow: soft, ...reveal(ramp(frame, fps, 0.6, 0.5)) }}>{note}</div>
      </div>
    </AbsoluteFill>
  );
};

// A strip of the real negatives' contact sheet, drawn across the frame. x: which part (0..1) is in the middle at the start and the end.
export const Strip06: React.FC<{ file: string; w: number; h: number; tall?: number; x: [number, number] }> = ({ file, w, h, tall = 720, x }) => {
  const { t, frame, fps, secs } = useT();
  const W = (w * tall) / h, c = lerp(x[0], x[1], easeInOut(Math.min(1, t / secs)));
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 80% at 50% 45%, #1B1E24 0%, #06080C 100%)", overflow: "hidden" }}>
      <Img src={staticFile(`episodes/06/photos/${file}`)} style={{ position: "absolute", left: 960 - c * W, top: 150, width: W, height: tall, opacity: ramp(frame, fps, 0, 0.25), boxShadow: "0 30px 90px rgba(0,0,0,0.8)" }} />
    </AbsoluteFill>
  );
};

// The close: the six lights carry the names we have learned; then the names go, and his place becomes "You".
// Where each light sits on screen comes from the 3D scene (visuals/blender/names_at.json, every 6th frame).
const SIX = ["Kelly Duncan", "Joe Stiley", "Priscilla Tirado", "Nikki Felch", "Bert Hamilton", "Arland Williams"];
export const SixNames: React.FC<{ hideAt: number; youAt: number }> = ({ hideAt, youAt }) => {
  const { t, frame, fps } = useT();
  const k = Math.min(NAMES_AT.length - 1.001, frame / 6), a = NAMES_AT[Math.floor(k)], b = NAMES_AT[Math.floor(k) + 1];
  return (
    <AbsoluteFill>
      {SIX.map((n, i) => {
        const me = i === 5, x = lerp(a[i][0], b[i][0], k % 1), y = lerp(a[i][1], b[i][1], k % 1), off = me ? youAt - 0.45 : hideAt + i * 0.09;
        const o = ramp(frame, fps, 0.15 + i * 0.2, 0.3) * interpolate(t, [off, off + 0.45], [1, 0], clamp);
        const at: React.CSSProperties = { position: "absolute", left: Math.min(x, me && t > youAt - 0.05 ? 1840 : 1740) - 300, top: y - 92, width: 600, textAlign: "center", whiteSpace: "nowrap", textShadow: soft };
        return (
          <React.Fragment key={n}>
            <div style={{ ...at, ...serif(40, "#FFF6E6"), opacity: o, filter: `blur(${(1 - o) * 5}px)` }}>{n}</div>
            {me ? <div style={{ ...at, top: y - 118, ...serif(66, C6.light), fontWeight: 900, opacity: ramp(frame, fps, youAt, 0.4) }}>You</div> : null}
          </React.Fragment>
        );
      })}
    </AbsoluteFill>
  );
};

export const Cold06: React.FC = () => {
  const { t, secs } = useT();
  const u = t / secs;
  return <AbsoluteFill style={{ background: `radial-gradient(ellipse ${lerp(110, 60, u)}% ${lerp(110, 62, u)}% at 57% 54%, rgba(225,238,248,0) 46%, rgba(208,228,244,${lerp(0.05, 0.62, u)}) 100%)` }} />;
};
