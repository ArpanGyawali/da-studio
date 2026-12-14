import React from "react";
import { AbsoluteFill, interpolate, random } from "remotion";
import { clamp, DATA_FONT, SAFE } from "../brand/theme";
import { caps, Ground, Label, lerp, useEdge, useT, type GroundKind } from "./kit";
import { E5, easeInOut, ramp, reveal, span, TEXT_SHADOW, TYPE } from "./style";

const pad = (n: number) => String(Math.floor(n)).padStart(2, "0");
const hhmm = (sec: number, withSeconds: boolean) => `${pad((sec / 3600) % 24)}:${pad((sec / 60) % 60)}${withSeconds ? `:${pad(sec % 60)}` : ""}`;
const feet = (n: number) => Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");

// ---------------------------------------------------------------------------
// RG_HUD: top-left, small: local clock + altitude (chapters 3, 5, 6). It rests only on
// values the report or the transcript print; between two keys it counts smoothly.
// keys: `at` seconds from the clip start; `clock` = seconds after midnight, local time;
// `alt` in feet (null = blank). `approx` puts "~" in front while the HUD rests on that key.
// `frozen` ranges: the altitude holds its value in amber and its last digits flicker.
// ---------------------------------------------------------------------------
export type Hud05Props = {
  keys: { at: number; clock: number; alt: number | null; approx: boolean }[];
  showSeconds: boolean;
  roundTo: number;
  frozen: { from: number; to: number }[];
  inAt: number;
  outAt: number | null;
  place: "corner" | "centre";
  previewBacking?: boolean;
  durationSeconds: number;
};

export const hudValue = (keys: Hud05Props["keys"], t: number) => {
  if (t <= keys[0].at) return { ...keys[0], moving: false };
  for (let i = 0; i < keys.length - 1; i++) {
    const a = keys[i];
    const b = keys[i + 1];
    if (t <= b.at) {
      const u = (t - a.at) / Math.max(0.001, b.at - a.at);
      const alt = a.alt === null || b.alt === null ? (u < 1 ? a.alt : b.alt) : lerp(a.alt, b.alt, u);
      return { at: t, clock: lerp(a.clock, b.clock, u), alt, approx: u >= 1 ? b.approx : a.approx && a.alt === b.alt, moving: a.alt !== b.alt };
    }
  }
  return { ...keys[keys.length - 1], moving: false };
};

export const Hud05: React.FC<Hud05Props> = (p) => {
  const { frame, fps, t } = useT();
  const v = hudValue(p.keys, t);
  const frozen = p.frozen.some((r) => t >= r.from && t <= r.to);
  const o = ramp(frame, fps, p.inAt, 0.4) * (p.outAt === null ? 1 : 1 - ramp(frame, fps, p.outAt, 0.5));
  const alt = v.alt === null ? "– – –" : feet(Math.round(v.alt / p.roundTo) * p.roundTo);
  const glitch = frozen ? (random(`hg-${Math.floor(frame / 3)}`) < 0.55 ? 1 : 0) : 0;
  const centre = p.place === "centre";
  const scale = centre ? 2.1 : 1;
  return (
    <AbsoluteFill style={{ pointerEvents: "none", background: p.previewBacking ? "linear-gradient(180deg, #8d9aa8 0%, #c9d3dc 45%, #5b6b78 100%)" : undefined }}>
      <div
        style={{
          position: "absolute",
          left: centre ? 960 - 200 * scale : SAFE.x + 30,
          top: centre ? 400 : SAFE.y - 10,
          width: centre ? 400 * scale : undefined,
          textAlign: centre ? "center" : "left",
          opacity: o,
          padding: centre ? 0 : "14px 26px 16px 22px",
          borderLeft: centre ? undefined : `3px solid ${E5.amber}`,
          background: centre ? undefined : "linear-gradient(90deg, rgba(6,10,18,0.72), rgba(6,10,18,0.12))",
        }}
      >
        <div style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: 58 * scale, lineHeight: 1.05, letterSpacing: 1, color: E5.ice, fontVariantNumeric: "lining-nums tabular-nums", textShadow: TEXT_SHADOW }}>{hhmm(v.clock, p.showSeconds)}</div>
        <div style={{ marginTop: 4, fontFamily: DATA_FONT, fontWeight: 600, fontSize: 40 * scale, letterSpacing: 1, color: frozen ? E5.amber : E5.iceDim, fontVariantNumeric: "lining-nums tabular-nums", textShadow: TEXT_SHADOW, whiteSpace: "nowrap", opacity: glitch ? 0.45 : 1, translate: `${glitch ? (random(`hx-${frame}`) - 0.5) * 5 : 0}px 0px` }}>
          {v.alt !== null && v.approx && !v.moving ? "~" : ""}
          {alt}
          <span style={{ fontSize: 26 * scale, letterSpacing: 4, marginLeft: 10, fontWeight: 400 }}>FT</span>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// RG_TEMP_LABEL (#30b): one small typed-on reading over the cloud tops.
// The met figure is for 18,000 ft (AAIB 1.7), not the aircraft's own height.
// ---------------------------------------------------------------------------
export type TempLabelProps = { value: string; note: string; at: number; typeSeconds: number; previewBacking?: boolean; durationSeconds: number };

export const TempLabel: React.FC<TempLabelProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge(0.2, 0.4);
  const full = `${p.value} · ${p.note}`;
  const n = Math.round(interpolate(frame, [p.at * fps, (p.at + p.typeSeconds) * fps], [0, full.length], clamp));
  const shown = full.slice(0, n);
  const cut = Math.min(n, p.value.length);
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: edge, background: p.previewBacking ? "linear-gradient(180deg, #5f86b8 0%, #c9d8e8 55%, #f2f5f8 100%)" : undefined }}>
      <div style={{ position: "absolute", left: SAFE.x + 30, bottom: SAFE.y + 30, padding: "16px 28px 18px 22px", borderLeft: `3px solid ${E5.amber}`, background: "linear-gradient(90deg, rgba(6,10,18,0.74), rgba(6,10,18,0.2))", whiteSpace: "nowrap" }}>
        <span style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: 64, color: E5.ice, fontVariantNumeric: "lining-nums", textShadow: TEXT_SHADOW }}>{shown.slice(0, cut)}</span>
        <span style={{ ...caps(TYPE.small + 2, E5.iceDim, 4), textShadow: TEXT_SHADOW }}>{shown.slice(cut)}</span>
        {n < full.length && n > 0 ? <span style={{ color: E5.amber, fontSize: 40 }}>▍</span> : null}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// RG_27H: one timeline, Saturday 00:00 to Sunday 12:00 (local time), and a clock that can
// run backwards or forwards along it. Minutes are counted from Saturday 00:00.
// The windscreen change is a band (about 04:00-06:00 local = 0300-0500 UTC, AAIB
// 1.17.4.1); "27 HOURS" (finding 3(a)(vii)) is measured from that band to the flight.
// ---------------------------------------------------------------------------
export type Clock27Props = {
  clock: { from: number; to: number; at: number; seconds: number; suffix: { text: string; at: number } | null } | null;
  bands: { from: number; to: number; text: string; tone: "amber" | "ice" | "old"; at: number; row: 0 | 1 }[];
  markers: { minute: number; text: string; at: number; tone: "amber" | "ice" | "ghost" }[];
  bracket: { from: number; to: number; text: string; at: number } | null;
  ground: GroundKind;
  scrim: number;
  durationSeconds: number;
};

const DAY = ["SAT", "SUN"];
const dayClock = (min: number) => `${DAY[Math.min(1, Math.floor(min / 1440))]} ${pad((min / 60) % 24)}:${pad(min % 60)}`;

export const Clock27: React.FC<Clock27Props> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge(0.35, 0.5);
  const x0 = 180;
  const x1 = 1740;
  const span36 = 36 * 60;
  const X = (m: number) => lerp(x0, x1, m / span36);
  const y = 720;
  const now = p.clock ? lerp(p.clock.from, p.clock.to, span(frame, fps, p.clock.at, p.clock.at + p.clock.seconds, easeInOut)) : null;
  const tone = { amber: E5.amber, ice: E5.ice, old: E5.old, ghost: E5.slate };
  const axis = ramp(frame, fps, 0.1, 0.8);
  const spinning = p.clock ? frame > p.clock.at * fps && frame < (p.clock.at + p.clock.seconds) * fps : false;
  return (
    <Ground kind={p.ground} scrim={p.scrim}>
      <AbsoluteFill style={{ opacity: edge }}>
        {now !== null ? (
          <div style={{ position: "absolute", left: 0, right: 0, top: 236, textAlign: "center" }}>
            <div style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: 190, lineHeight: 1, letterSpacing: 2, color: E5.ice, fontVariantNumeric: "lining-nums tabular-nums", textShadow: TEXT_SHADOW, filter: spinning ? "blur(1.2px)" : undefined }}>
              <span style={{ color: E5.amber, marginRight: 40 }}>{dayClock(now).slice(0, 3)}</span>
              {dayClock(Math.round(now)).slice(4)}
            </div>
            {p.clock?.suffix ? <div style={{ ...caps(TYPE.label + 6, E5.amber, 10), marginTop: 26, ...reveal(ramp(frame, fps, p.clock.suffix.at, 0.5), 10, 6) }}>{p.clock.suffix.text}</div> : null}
          </div>
        ) : null}
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          {p.bands.map((b, i) => {
            const o = ramp(frame, fps, b.at, 0.7);
            const yy = y - 26 - b.row * 0;
            return <rect key={i} x={X(b.from)} y={yy} width={(X(b.to) - X(b.from)) * o} height={52} rx={6} fill={tone[b.tone]} opacity={0.3 * o} stroke={tone[b.tone]} strokeWidth={2.5} />;
          })}
          <line x1={x0} y1={y} x2={lerp(x0, x1, axis)} y2={y} stroke={E5.line} strokeWidth={4} strokeLinecap="round" />
          {new Array(37).fill(0).map((_, h) => (
            <line key={h} x1={X(h * 60)} y1={y - (h % 6 === 0 ? 18 : 8)} x2={X(h * 60)} y2={y + (h % 6 === 0 ? 18 : 8)} stroke={h % 6 === 0 ? E5.line : E5.lineDim} strokeWidth={h % 6 === 0 ? 3 : 2} opacity={axis} />
          ))}
          <line x1={X(1440)} y1={y - 60} x2={X(1440)} y2={y + 96} stroke={E5.slate} strokeWidth={2} strokeDasharray="6 8" opacity={axis} />
          {p.markers.map((m, i) => {
            const o = ramp(frame, fps, m.at, 0.5);
            return (
              <g key={i} opacity={o * (m.tone === "ghost" ? 0.75 : 1)}>
                <line x1={X(m.minute)} y1={y - (m.tone === "ghost" ? 158 : 110) + (1 - o) * -30} x2={X(m.minute)} y2={y} stroke={tone[m.tone]} strokeWidth={4} strokeDasharray={m.tone === "ghost" ? "8 8" : undefined} />
                <circle cx={X(m.minute)} cy={y} r={9} fill={m.tone === "ghost" ? E5.night : tone[m.tone]} stroke={tone[m.tone]} strokeWidth={3} />
              </g>
            );
          })}
          {p.bracket
            ? (() => {
                const o = ramp(frame, fps, p.bracket.at, 0.8);
                const a = X(p.bracket.from);
                const b = lerp(a, X(p.bracket.to), o);
                return (
                  <g opacity={o} stroke={E5.amber} strokeWidth={4} fill="none" strokeLinecap="round">
                    <path d={`M ${a} ${y + 62} V ${y + 92} H ${b} V ${y + 62}`} />
                  </g>
                );
              })()
            : null}
          {now !== null ? (
            <g>
              <line x1={X(now)} y1={y - 74} x2={X(now)} y2={y + 44} stroke={E5.ice} strokeWidth={5} strokeLinecap="round" />
              <path d={`M ${X(now) - 16} ${y - 92} H ${X(now) + 16} L ${X(now)} ${y - 68} Z`} fill={E5.ice} />
            </g>
          ) : null}
        </svg>
        {[0, 6, 12, 18, 24, 30, 36].map((h) => (
          <div key={h} style={{ position: "absolute", left: X(h * 60) - 60, width: 120, top: y + 26, textAlign: "center", ...caps(TYPE.small, E5.slate, 1), fontWeight: 400, opacity: axis * (p.bracket ? 0 : 1) }}>{pad(h % 24)}:00</div>
        ))}
        <div style={{ position: "absolute", left: X(0), top: y - 190, ...caps(TYPE.body, E5.iceDim, 10), opacity: axis }}>Saturday</div>
        <div style={{ position: "absolute", left: X(1440) + 22, top: y - 190, ...caps(TYPE.body, E5.iceDim, 10), opacity: axis }}>Sunday</div>
        {p.bands.map((b, i) => (
          <Label key={i} x={(X(b.from) + X(b.to)) / 2} y={b.row === 0 ? y - 100 : y + 78} o={ramp(frame, fps, b.at + 0.3, 0.5)} text={b.text} size={TYPE.small + 2} color={tone[b.tone]} spacing={3} />
        ))}
        {p.markers.map((m, i) => (
          <Label key={i} x={X(m.minute) + 18} y={y - 152 - (m.tone === "ghost" ? 48 : 0)} o={ramp(frame, fps, m.at + 0.2, 0.5)} text={m.text} size={TYPE.small + 2} color={tone[m.tone]} align="left" spacing={m.tone === "ghost" ? 1 : 3} weight={m.tone === "ghost" ? 400 : 600} />
        ))}
        {p.bracket ? <Label x={(X(p.bracket.from) + X(p.bracket.to)) / 2} y={y + 112} o={ramp(frame, fps, p.bracket.at + 0.5, 0.5)} text={p.bracket.text} size={76} color={E5.amber} spacing={8} /> : null}
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_ARC (#81, #96): the minute hand's sweep between two clock times: 12 MIN, 22 MIN.
// ---------------------------------------------------------------------------
export type Arc05Props = { fromMinute: number; toMinute: number; fromText: string; toText: string; text: string; at: number; seconds: number; ground: GroundKind; scrim: number; previewBacking?: boolean; durationSeconds: number };

export const Arc05: React.FC<Arc05Props> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge(0.3, 0.45);
  const u = span(frame, fps, p.at, p.at + p.seconds, easeInOut);
  const cx = 960;
  const cy = 540;
  const R = 330;
  const ang = (m: number) => ((m / 60) * 360 - 90) * (Math.PI / 180);
  const pt = (m: number, r = R) => [cx + r * Math.cos(ang(m)), cy + r * Math.sin(ang(m))];
  const cur = lerp(p.fromMinute, p.toMinute, u);
  const [ax, ay] = pt(p.fromMinute);
  const [bx, by] = pt(cur);
  const large = cur - p.fromMinute > 30 ? 1 : 0;
  const done = ramp(frame, fps, p.at + p.seconds - 0.2, 0.5);
  const lab = (m: number, text: string, o: number) => {
    const [x, y] = pt(m, R + 96);
    return <Label x={x} y={y - 26} o={o} text={text} size={TYPE.label} color={E5.iceDim} spacing={2} />;
  };
  return (
    <Ground kind={p.ground} scrim={p.scrim} backing={p.previewBacking}>
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <circle cx={cx} cy={cy} r={R} fill="rgba(6,10,18,0.35)" stroke={E5.lineDim} strokeWidth={3} />
          {new Array(60).fill(0).map((_, m) => {
            const [x1, y1] = pt(m, R - (m % 5 === 0 ? 26 : 12));
            const [x2, y2] = pt(m, R);
            return <line key={m} x1={x1} y1={y1} x2={x2} y2={y2} stroke={m % 5 === 0 ? E5.line : E5.lineDim} strokeWidth={m % 5 === 0 ? 4 : 2} />;
          })}
          <path d={`M ${ax} ${ay} A ${R} ${R} 0 ${large} 1 ${bx} ${by}`} fill="none" stroke={E5.amber} strokeWidth={22} strokeLinecap="round" style={{ filter: `drop-shadow(0 0 14px ${E5.amber}88)` }} />
          <line x1={cx} y1={cy} x2={pt(cur, R - 44)[0]} y2={pt(cur, R - 44)[1]} stroke={E5.ice} strokeWidth={7} strokeLinecap="round" opacity={0.9 * (1 - done)} />
        </svg>
        <div style={{ position: "absolute", left: 0, right: 0, top: cy - 92, textAlign: "center", fontFamily: DATA_FONT, fontWeight: 600, fontSize: 150, color: E5.ice, letterSpacing: 4, fontVariantNumeric: "lining-nums", textShadow: TEXT_SHADOW, ...reveal(done, 14, 8) }}>{p.text}</div>
        {lab(p.fromMinute, p.fromText, ramp(frame, fps, p.at, 0.4))}
        {lab(p.toMinute, p.toText, done)}
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_DESCENT (#71): 17,300 ft to 11,000 ft in 148 seconds (AAIB 1.11.2), drawn as the line
// draws; the clock runs 08:33:00 -> 08:35:28 with it. Peak 340 kt; autopilot back on.
// ---------------------------------------------------------------------------
export type DescentProps = {
  fromFt: number;
  toFt: number;
  clockFrom: number;
  clockTo: number;
  at: number;
  seconds: number;
  speed: { text: string; at: number };
  lamp: { text: string; at: number };
  durationSeconds: number;
};

const smoother = (x: number) => x * x * x * (x * (x * 6 - 15) + 10);

export const Descent: React.FC<DescentProps> = (p) => {
  const { frame, fps } = useT();
  const edge = useEdge();
  const u = interpolate(frame, [p.at * fps, (p.at + p.seconds) * fps], [0, 1], clamp);
  const x0 = 300;
  const x1 = 1500;
  const yTop = 330;
  const yBot = 800;
  const pts: [number, number][] = [];
  for (let k = 0; k <= 80; k++) {
    const s = (k / 80) * u;
    pts.push([lerp(x0, x1, s), lerp(yTop, yBot, smoother(s))]);
  }
  const [hx, hy] = pts[pts.length - 1];
  const alt = lerp(p.fromFt, p.toFt, smoother(u));
  const lamp = ramp(frame, fps, p.lamp.at, 0.4);
  const sp = ramp(frame, fps, p.speed.at, 0.5);
  return (
    <Ground kind="navy">
      <AbsoluteFill style={{ opacity: edge }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          {[yTop, yBot].map((y) => (
            <line key={y} x1={x0 - 60} y1={y} x2={x1 + 200} y2={y} stroke={E5.lineDim} strokeWidth={2} strokeDasharray="8 10" />
          ))}
          <path d={`M ${x0 - 130} ${yTop + 22} L ${x0} ${yTop}`} stroke={E5.lineDim} strokeWidth={6} strokeLinecap="round" />
          <path d={pts.map(([x, y], i) => `${i ? "L" : "M"} ${x} ${y}`).join(" ")} fill="none" stroke={E5.amber} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" style={{ filter: `drop-shadow(0 0 10px ${E5.amber}77)` }} />
          {u >= 1 ? <line x1={x1} y1={yBot} x2={x1 + 190 * ramp(frame, fps, p.at + p.seconds, 0.8)} y2={yBot} stroke={E5.ice} strokeWidth={8} strokeLinecap="round" /> : null}
          <circle cx={hx} cy={hy} r={13} fill={E5.ice} />
        </svg>
        <Label x={x0 - 80} y={yTop - 78} o={ramp(frame, fps, 0.2, 0.5)} text={`${feet(p.fromFt)} FT`} align="left" size={TYPE.label} color={E5.iceDim} spacing={2} />
        <Label x={x1 + 200} y={yBot + 26} o={ramp(frame, fps, p.at + p.seconds - 0.3, 0.5)} text={`${feet(p.toFt)} FT`} align="right" size={TYPE.label} color={E5.ice} spacing={2} />
        <div style={{ position: "absolute", right: 190, top: 140, textAlign: "right" }}>
          <div style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: 104, color: E5.ice, fontVariantNumeric: "lining-nums tabular-nums", letterSpacing: 2 }}>{hhmm(lerp(p.clockFrom, p.clockTo, u), true)}</div>
          <div style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: 56, color: E5.amber, fontVariantNumeric: "lining-nums tabular-nums", marginTop: 4, opacity: u > 0 && u < 1 ? 1 : 0.0 }}>
            {feet(Math.round(alt / 10) * 10)} <span style={{ fontSize: 30, letterSpacing: 4 }}>FT</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 980, top: 470, ...caps(TYPE.label, E5.ice, 3), padding: "12px 26px", border: `2px solid ${E5.slate}`, borderRadius: 40, background: "rgba(6,10,18,0.55)", ...reveal(sp, 12, 6) }}>{p.speed.text}</div>
        <div style={{ position: "absolute", left: x1 - 250, top: yBot + 100, display: "flex", alignItems: "center", gap: 18, ...reveal(lamp, 10, 6) }}>
          <div style={{ width: 26, height: 26, borderRadius: 13, backgroundColor: E5.ice, boxShadow: `0 0 22px ${E5.ice}` }} />
          <div style={caps(TYPE.label, E5.ice, 6)}>{p.lamp.text}</div>
        </div>
      </AbsoluteFill>
    </Ground>
  );
};
