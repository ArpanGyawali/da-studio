import { loadFont as loadDevanagari } from "@remotion/google-fonts/NotoSansDevanagari";
import React from "react";
import { AbsoluteFill, Img, interpolate, random, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { clamp, DATA_FONT, easeInOut, easeOut } from "../brand/theme";
import { C, CAP_W, TOP_W, V, Z } from "./layout";
import type { Card } from "./types";

const { fontFamily: DEVANAGARI } = loadDevanagari("normal", { weights: ["600", "700", "800", "900"], subsets: ["devanagari", "latin"] });
// Inter first (Latin), Noto Sans Devanagari for Hindi/Nepali text (the Hindi Short and the Kantipur card).
export const FONT = `${DATA_FONT}, ${DEVANAGARI}`;

// Cards for the episode 02 Shorts. Each card runs in its own <Sequence> (frame 0 = card start;
// internal times such as hiAt / markAt arrive in seconds from the card's start).
// Type: Inter, heavy; coloured text never sits on a plate: dark stroke + shadow (ep01 rule).

const SOFT = "0 4px 18px rgba(0,0,0,0.6), 0 2px 4px rgba(0,0,0,0.7)";
const HARD = "0 6px 24px rgba(0,0,0,0.8), 0 2px 6px rgba(0,0,0,0.9)";
export const stroke = (size: number): React.CSSProperties => ({
  WebkitTextStroke: `${Math.max(6, Math.round(size * 0.1))}px rgba(4,6,10,0.96)`,
  paintOrder: "stroke fill",
  textShadow: HARD,
});

// Kinds that take the whole screen: captions hide under them.
export const CAPTION_HIDING = new Set(["end", "quote", "strike"]);

const useT = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  return { frame, fps, t: frame / fps, total: durationInFrames / fps };
};

const useInOut = (inS = 0.25, outS = 0.25, instant = false) => {
  const { frame, fps, total } = useT();
  const i = instant ? 1 : interpolate(frame, [0, inS * fps], [0, 1], { ...clamp, easing: easeOut });
  const o = interpolate(frame, [(total - outS) * fps, total * fps], [1, 0], clamp);
  return i * o;
};

const ramp = (t: number, at: number, d = 0.5) => interpolate(t, [at, at + d], [0, 1], { ...clamp, easing: easeOut });

let ctx: CanvasRenderingContext2D | null = null;
export const fitSize = (lines: string[], weight: number, width: number, max: number, spacing = 0) => {
  if (typeof document === "undefined") return max;
  ctx = ctx ?? document.createElement("canvas").getContext("2d");
  if (!ctx) return max;
  let best = max;
  for (const l of lines) {
    ctx.font = `${weight} 100px ${FONT}`;
    const w100 = ctx.measureText(l).width + spacing * l.length;
    best = Math.min(best, Math.floor((width / w100) * 100));
  }
  return best;
};

export const Chip: React.FC<{ children: React.ReactNode; accent?: string; style?: React.CSSProperties }> = ({ children, accent = C.ice, style }) => (
  <div
    style={{
      display: "inline-flex",
      alignItems: "center",
      gap: 14,
      padding: "8px 20px 10px 16px",
      borderRadius: 12,
      background: "rgba(6,10,18,0.92)",
      fontFamily: FONT,
      fontWeight: 700,
      fontSize: 36,
      lineHeight: 1.2,
      color: "rgba(255,255,255,0.96)",
      ...style,
    }}
  >
    <div style={{ width: 6, alignSelf: "stretch", borderRadius: 3, background: accent, flexShrink: 0 }} />
    <div>{children}</div>
  </div>
);

// Split a line around accent phrases (orange).
const Accented: React.FC<{ line: string; accents: string[]; color?: string; accentColor?: string }> = ({ line, accents, color = C.white, accentColor = C.orange }) => {
  const parts: { t: string; acc: boolean }[] = [];
  let rest = line;
  while (rest) {
    const hit = accents
      .map((x) => ({ x, k: rest.indexOf(x) }))
      .filter((h) => h.k >= 0)
      .sort((a, b) => a.k - b.k)[0];
    if (!hit) {
      parts.push({ t: rest, acc: false });
      break;
    }
    if (hit.k > 0) parts.push({ t: rest.slice(0, hit.k), acc: false });
    parts.push({ t: hit.x, acc: true });
    rest = rest.slice(hit.k + hit.x.length);
  }
  return (
    <>
      {parts.map((p, i) => (
        <span key={i} style={{ color: p.acc ? accentColor : color }}>
          {p.t}
        </span>
      ))}
    </>
  );
};

// Big headline (hooks): white with orange accent phrases, heavy stroke, lands with a settle.
export const Title: React.FC<{ c: Card }> = ({ c }) => {
  const { frame } = useT();
  const o = useInOut(0, 0.2, true);
  const settle = interpolate(frame, [0, 7], [1.08, 1], { ...clamp, easing: easeOut });
  const lines: string[] = String(c.text).split("\n");
  const accents: string[] = Array.isArray(c.accent) ? c.accent : c.accent ? [c.accent] : [];
  const size = Math.min(c.size ?? 150, fitSize(lines, 900, 1000, c.size ?? 150, -3));
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: 40, width: 1000, top: c.y ?? Z.top, textAlign: "center", opacity: o, scale: String(settle), transformOrigin: "50% 0%" }}>
        {lines.map((l, i) => (
          <div key={i} style={{ fontFamily: FONT, fontWeight: 900, fontSize: size, lineHeight: 1.0, letterSpacing: -3, whiteSpace: "nowrap", ...stroke(size) }}>
            <Accented line={l} accents={accents} />
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

const ChipCard: React.FC<{ c: Card }> = ({ c }) => {
  const o = useInOut(0.25, 0.25);
  const upper = c.pos === "upper";
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {c.pos === "upperRight" ? (
        <div style={{ position: "absolute", right: V.W - Z.right, top: Z.reconY, opacity: o }}>
          <Chip accent={C.orange}>{c.text}</Chip>
        </div>
      ) : (
        <div style={{ position: "absolute", left: Z.left, maxWidth: CAP_W, top: upper ? Z.reconY : Z.chipTop, opacity: o }}>
          <Chip>{c.text}</Chip>
        </div>
      )}
    </AbsoluteFill>
  );
};

const DateCard: React.FC<{ c: Card }> = ({ c }) => {
  const { t } = useT();
  const o = useInOut(0.3, 0.25);
  const k = ramp(t, 0, 0.45);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: Z.left, width: TOP_W, top: c.y ?? Z.top, textAlign: "center", opacity: o, translate: `0 ${(1 - k) * 24}px` }}>
        <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: c.size ?? 104, lineHeight: 1, letterSpacing: -2, color: C.white, fontVariantNumeric: "lining-nums tabular-nums", ...stroke(c.size ?? 104) }}>{c.text}</div>
        {c.sub ? (
          <div style={{ marginTop: 16 }}>
            <Chip style={{ fontSize: 38, fontWeight: 800 }}>{c.sub}</Chip>
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

const Punch: React.FC<{ c: Card }> = ({ c }) => {
  const { frame } = useT();
  const o = useInOut(0.3, 0.2);
  const lines: string[] = String(c.text).split("\n");
  const size = Math.min(c.size ?? 110, fitSize(lines, 900, CAP_W, c.size ?? 110, -2));
  const settle = interpolate(frame, [0, 8], [1.06, 1], { ...clamp, easing: easeOut });
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: Z.left, width: CAP_W, top: c.y ?? 860, translate: "0 -50%", textAlign: "center", opacity: o, scale: String(settle) }}>
        {lines.map((l, i) => (
          <div key={i} style={{ fontFamily: FONT, fontWeight: 900, fontSize: size, lineHeight: 1.08, letterSpacing: -1.5, whiteSpace: "nowrap", color: c.plain ? C.white : C.ice, ...(c.plain ? { textShadow: SOFT } : stroke(size)) }}>
            {l}
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

// A generic phone notification / post card (no platform branding): avatar initials, name, date,
// her words typed in sync with the narration; one phrase turns orange.
const Phone: React.FC<{ c: Card }> = ({ c }) => {
  const { t, frame, fps } = useT();
  const o = useInOut(0.3, 0.25);
  const ret = c.mode === "return";
  const full: string = c.text;
  const tf = ret ? 1 : interpolate(t, [c.typeFrom ?? 0, c.typeTo ?? 1], [0, 1], clamp);
  const n = Math.round(full.length * tf);
  const shown = full.slice(0, n);
  const hiK = c.hiAt !== undefined ? ramp(t, c.hiAt, 0.3) : 0;
  const hiStart = full.indexOf(c.hi ?? "§");
  const enter = interpolate(frame, [0, 0.45 * fps], [0, 1], { ...clamp, easing: easeOut });
  const cursor = !ret && tf < 1 && Math.floor(frame / 8) % 2 === 0;
  const pre = hiStart >= 0 ? shown.slice(0, hiStart) : shown;
  const mid = hiStart >= 0 ? shown.slice(hiStart, hiStart + (c.hi as string).length) : "";
  const post = hiStart >= 0 ? shown.slice(hiStart + (c.hi as string).length) : "";
  const zoom = ret ? interpolate(t, [0, 3], [1.0, 1.06], clamp) : 1;
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: o }}>
      <div
        style={{
          position: "absolute",
          left: 90,
          width: 900,
          top: ret ? 470 : 430,
          translate: `0 ${(1 - enter) * 60}px`,
          scale: String(zoom),
          borderRadius: 44,
          background: "linear-gradient(180deg, rgba(238,244,248,0.98), rgba(222,230,238,0.98))",
          // a soft dark halo under the card keeps it readable over a bright background (no full-frame darkening)
          boxShadow: "0 30px 80px rgba(0,0,0,0.65), 0 0 120px 50px rgba(4,8,14,0.32), 0 0 0 3px rgba(255,255,255,0.15)",
          padding: "36px 44px 44px 44px",
          color: C.paperInk,
          fontFamily: FONT,
        }}
      >
        <div style={{ display: "flex", alignItems: "center", gap: 22 }}>
          <div style={{ width: 84, height: 84, borderRadius: 42, background: C.panel, color: C.white, display: "flex", alignItems: "center", justifyContent: "center", fontWeight: 800, fontSize: 34 }}>HN</div>
          <div>
            <div style={{ fontWeight: 800, fontSize: 40 }}>{c.who}</div>
            <div style={{ fontWeight: 600, fontSize: 32, color: "#4A5A6B" }}>
              {c.date}
            </div>
          </div>
        </div>
        <div style={{ marginTop: 30, fontWeight: 700, fontSize: 52, lineHeight: 1.22, minHeight: 4 * 52 * 1.22, letterSpacing: -0.5 }}>
          <span>{pre}</span>
          {mid ? (
            <span style={{ color: hiK > 0.5 ? "#B9521A" : C.paperInk, background: `rgba(255,138,61,${0.32 * hiK})`, borderRadius: 8, boxShadow: hiK > 0 ? `0 0 0 ${4 * hiK}px rgba(255,138,61,${0.32 * hiK})` : "none" }}>{mid}</span>
          ) : null}
          <span>{post}</span>
          {cursor ? <span style={{ color: C.glacier }}>|</span> : null}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Calendar flip 22 -> 26 SEP (top band) and a checklist of the reasons that vanished.
const Calendar: React.FC<{ c: Card }> = ({ c }) => {
  const { t } = useT();
  const o = useInOut(0.25, 0.25);
  const dates: { at: number; text: string; accent?: boolean }[] = c.dates;
  let cur = 0;
  dates.forEach((d, i) => {
    if (t >= d.at) cur = i;
  });
  const d = dates[cur];
  const flip = interpolate(t, [d.at, d.at + 0.22], [1, 0], { ...clamp, easing: easeOut });
  const itemsUntil = c.itemsUntil ?? c.end - c.start;
  const itemsO = interpolate(t, [itemsUntil - 0.25, itemsUntil], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: o }}>
      <div style={{ position: "absolute", left: (V.W - 420) / 2, top: Z.top, width: 420, perspective: 900, display: c.noDate ? "none" : "block" }}>
        <div style={{ borderRadius: 26, overflow: "hidden", boxShadow: "0 20px 50px rgba(0,0,0,0.6)", transform: `rotateX(${flip * 80}deg)`, transformOrigin: "50% 0%" }}>
          <div style={{ height: 64, background: d.accent ? C.orange : C.glacier, color: d.accent ? C.ink : C.white, fontFamily: FONT, fontWeight: 900, fontSize: 36, letterSpacing: 6, display: "flex", alignItems: "center", justifyContent: "center" }}>2022</div>
          <div style={{ height: 170, background: "rgba(238,244,248,0.97)", color: C.paperInk, fontFamily: FONT, fontWeight: 900, fontSize: Math.min(112, fitSize([d.text], 900, 380, 112, -3)), letterSpacing: -3, display: "flex", alignItems: "center", justifyContent: "center", fontVariantNumeric: "tabular-nums" }}>{d.text}</div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 100, top: c.itemsTop ?? 700, width: 840, opacity: itemsO }}>
        {(c.items ?? []).map((it: { at: number; text: string }, i: number) => {
          const k = ramp(t, it.at, 0.3);
          if (k <= 0) return null;
          return (
            <div key={i} style={{ display: "flex", alignItems: "center", gap: 26, marginBottom: 26, opacity: k, translate: `${(1 - k) * -40}px 0` }}>
              <div style={{ width: 70, height: 70, borderRadius: 16, background: C.ice, display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0, boxShadow: "0 4px 16px rgba(0,0,0,0.5)", scale: String(interpolate(k, [0, 0.6, 1], [0.6, 1.15, 1])) }}>
                <svg width="44" height="44" viewBox="0 0 44 44">
                  <path d="M8 23 L18 33 L37 11" fill="none" stroke={C.ink} strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" />
                </svg>
              </div>
              <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 66, lineHeight: 1.05, color: C.white, letterSpacing: -1, ...stroke(66) }}>{it.text}</div>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// Manaslu's summit ridge as a tall diagram (not to scale): fore-summit grey, true summit orange.
// mode "stop": a climber dot walks up and stops at the fore-summit; the 6-7 m gap draws.
// mode "dot": the finished diagram, the true summit pulsing.
const Ridge: React.FC<{ c: Card }> = ({ c }) => {
  const { t, frame } = useT();
  const o = useInOut(0.3, 0.25, Boolean(c.instant));
  const dotMode = c.mode === "dot";
  const draw = dotMode ? 1 : ramp(t, 0, 1.0);
  // labels can be translated per Short (the Hindi versions): c.l = {fore, top, most, gap, scale}
  const L0 = { fore: "FORE-SUMMIT", top: "TRUE SUMMIT", most: "where most stopped", gap: "6–7 m", scale: "NOT TO SCALE", ...(c.l ?? {}) };
  const fore = { x: 420, y: 740 };
  const top = { x: 700, y: 600 };
  const path = "M 40 1060 C 160 1000, 280 860, 360 780 S 400 742, 420 740 C 470 742, 520 770, 560 742 S 650 640, 700 600 C 760 640, 860 820, 1040 1000";
  const L = 1500;
  const walk = dotMode ? 1 : interpolate(t, [c.drawAt ?? 0.5, (c.drawAt ?? 0.5) + 1.2], [0, 1], { ...clamp, easing: easeInOut });
  const wx = interpolate(walk, [0, 1], [120, fore.x]);
  const wy = interpolate(walk, [0, 0.5, 1], [1015, 830, fore.y]);
  const mark = dotMode ? 1 : c.markAt !== undefined ? ramp(t, c.markAt, 0.6) : 0;
  const topGlow = dotMode ? 1 : c.dotAt !== undefined && c.dotAt < c.end - c.start ? ramp(t, c.dotAt, 0.5) : 0;
  const pulse = 1 + 0.18 * Math.sin((frame / 30) * Math.PI * 2 * 0.8) * topGlow;
  const label = (text: string, x: number, y: number, color: string, k: number, size = 40) => (
    <text x={x} y={y} fill={color} opacity={k} style={{ fontFamily: FONT, fontWeight: 800, fontSize: size, letterSpacing: 2, paintOrder: "stroke", stroke: "rgba(4,6,10,0.9)", strokeWidth: 8 }}>
      {text}
    </text>
  );
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: o }}>
      <svg width={V.W} height={V.H} style={{ position: "absolute", left: 0, top: c.dy ?? 110 }}>
        <defs>
          <linearGradient id="snowR" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#DCE8F2" stopOpacity="0.95" />
            <stop offset="1" stopColor="#3E6A8E" stopOpacity="0.15" />
          </linearGradient>
        </defs>
        <path d={`${path} L 1040 1100 L 40 1100 Z`} fill="url(#snowR)" opacity={0.55 * draw} />
        <path d={path} fill="none" stroke={C.white} strokeWidth={7} strokeDasharray={L} strokeDashoffset={L * (1 - draw)} strokeLinecap="round" style={{ filter: "drop-shadow(0 0 10px rgba(143,195,232,0.8))" }} />
        {/* the gap: two level lines + a bracket */}
        <g opacity={mark}>
          <line x1={fore.x} y1={fore.y} x2={830} y2={fore.y} stroke={C.mist} strokeWidth={3} strokeDasharray="10 10" />
          <line x1={top.x} y1={top.y} x2={830} y2={top.y} stroke={C.orange} strokeWidth={3} strokeDasharray="10 10" />
          <line x1={820} y1={top.y} x2={820} y2={top.y + (fore.y - top.y) * mark} stroke={C.white} strokeWidth={6} />
          {label(L0.gap, 842, 690, C.white, mark, 60)}
          {label(L0.scale, 842, 724, C.mist, mark, 26)}
        </g>
        <circle cx={fore.x} cy={fore.y} r={16} fill={C.slate} stroke="rgba(4,6,10,0.9)" strokeWidth={4} opacity={draw} />
        {label(L0.fore, 210, 830, C.mist, draw, 36)}
        {dotMode ? null : label(L0.most, 210, 872, C.mist, mark, 32)}
        <circle cx={top.x} cy={top.y} r={18 * pulse} fill={topGlow > 0 ? C.orange : C.slate} stroke="rgba(4,6,10,0.9)" strokeWidth={4} opacity={draw} style={{ filter: topGlow > 0 ? `drop-shadow(0 0 ${22 * topGlow}px ${C.orange})` : "none" }} />
        {label(L0.top, 600, 560, topGlow > 0 ? C.orange : C.white, draw, 44)}
        {dotMode ? null : (
          <g opacity={draw * (walk > 0 ? 1 : 0)}>
            <circle cx={wx} cy={wy - 26} r={12} fill={C.ice} stroke="rgba(4,6,10,0.9)" strokeWidth={3} />
            <line x1={wx} y1={wy - 14} x2={wx} y2={wy} stroke={C.ice} strokeWidth={6} strokeLinecap="round" />
          </g>
        )}
      </svg>
    </AbsoluteFill>
  );
};

const Stamp: React.FC<{ c: Card }> = ({ c }) => {
  const { frame } = useT();
  const o = useInOut(0, 0.25, true);
  const s = interpolate(frame, [0, 6], [1.7, 1], { ...clamp, easing: easeOut });
  const shake = frame < 9 ? (random(`st${frame}`) - 0.5) * 16 * (1 - frame / 9) : 0;
  const lines = String(c.text).split("\n");
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: 0, width: V.W, top: Z.top + 10, display: "flex", justifyContent: "center", opacity: o }}>
        <div style={{ rotate: "-5deg", scale: String(s), translate: `${shake}px 0`, border: `8px solid ${C.orange}`, borderRadius: 18, padding: "14px 30px 18px", background: "rgba(8,17,28,0.55)", boxShadow: `0 0 30px rgba(255,138,61,0.35)` }}>
          {lines.map((l, i) => (
            <div key={i} style={{ fontFamily: FONT, fontWeight: 900, fontSize: 62, lineHeight: 1.08, letterSpacing: 1, color: C.orange, textAlign: "center", ...stroke(62) }}>
              {l}
            </div>
          ))}
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Counter: React.FC<{ c: Card }> = ({ c }) => {
  const { t } = useT();
  const o = useInOut(0.25, 0.25);
  const hit = c.hitAt ?? 0.6;
  const k = interpolate(t, [0.2, hit + 0.3], [0, 1], { ...clamp, easing: easeInOut });
  const n = Math.round(interpolate(k, [0, 1], [Number(c.a), Number(c.b)]));
  const pop = interpolate(t, [hit + 0.25, hit + 0.4, hit + 0.6], [1, 1.12, 1], clamp);
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: o }}>
      <div style={{ position: "absolute", left: Z.left, width: TOP_W, top: Z.top, textAlign: "center" }}>
        <Chip style={{ fontSize: 40, fontWeight: 800, letterSpacing: 2, textTransform: "uppercase" }}>{c.label}</Chip>
        <div style={{ marginTop: 26, fontFamily: FONT, fontWeight: 900, fontSize: 250, lineHeight: 0.95, letterSpacing: -8, color: C.white, fontVariantNumeric: "tabular-nums", scale: String(pop), ...stroke(250), textShadow: `0 0 40px rgba(143,195,232,0.55), ${HARD}` }}>{n}</div>
        <div style={{ marginTop: 18, display: "flex", justifyContent: "center", gap: 30, fontFamily: FONT, fontWeight: 800, fontSize: 44, color: C.white }}>
          <span style={{ ...stroke(44), color: C.mist }}>
            {c.aLabel}: {c.a}
          </span>
          <span style={{ ...stroke(44), color: C.ice }}>→</span>
          <span style={{ ...stroke(44), opacity: k > 0.98 ? 1 : 0.35 }}>
            {c.bLabel}: {c.b}
          </span>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Small analogue clock with the stated time and a running second hand ("the clocks are ticking").
const MiniClock: React.FC<{ time: string; color: string; size?: number }> = ({ time, color, size = 74 }) => {
  const { frame } = useT();
  const m = time.match(/(\d+):(\d+)/);
  const h = m ? Number(m[1]) : 11;
  const mi = m ? Number(m[2]) : 30;
  const r = size / 2;
  const ang = (deg: number, len: number) => [r + Math.sin((deg * Math.PI) / 180) * len, r - Math.cos((deg * Math.PI) / 180) * len];
  const [hx, hy] = ang(((h % 12) + mi / 60) * 30, r * 0.5);
  const [mx, my] = ang(mi * 6, r * 0.74);
  const [sx, sy] = ang(Math.floor(frame / 30) * 6 * 4, r * 0.8);
  return (
    <svg width={size} height={size} style={{ flexShrink: 0 }}>
      <circle cx={r} cy={r} r={r - 3} fill="rgba(6,10,18,0.9)" stroke={color} strokeWidth={4} />
      <line x1={r} y1={r} x2={hx} y2={hy} stroke={C.white} strokeWidth={5} strokeLinecap="round" />
      <line x1={r} y1={r} x2={mx} y2={my} stroke={C.white} strokeWidth={3.5} strokeLinecap="round" />
      <line x1={r} y1={r} x2={sx} y2={sy} stroke={color} strokeWidth={2} strokeLinecap="round" />
    </svg>
  );
};

// "The same hour": the real terrain (Copernicus DEM perspective plate), two marked places, the
// 1,100+ m gap and the two stated times.
const SplitMap: React.FC<{ c: Card }> = ({ c }) => {
  const { t } = useT();
  const o = useInOut(0.35, 0.3);
  const [iw, ih] = c.size;
  const mid = [(c.summit[0] + c.avalanche[0]) / 2, (c.summit[1] + c.avalanche[1]) / 2];
  const z = interpolate(t, [0, c.end - c.start], [1.75, 1.88], clamp);
  const S = (V.H / ih) * z;
  const cx = 540;
  const cy = 830;
  const sc = (p: number[]) => [cx + (p[0] - mid[0]) * S, cy + (p[1] - mid[1]) * S];
  const [sx, sy] = sc(c.summit);
  const [ax, ay] = sc(c.avalanche);
  const k1 = ramp(t, c.stickAt ?? 0.2, 0.6);
  const k2 = ramp(t, c.secondAt ?? 1.5, 0.6);
  const kg = ramp(t, c.gapAt ?? 2.2, 0.7);
  const bx = 870;
  const label = (s: { label: string; alt: string; time: string; timeNote: string }, color: string, left: number, top: number, k: number) => (
    <div style={{ position: "absolute", left, top, opacity: k, translate: `0 ${(1 - k) * 20}px` }}>
      <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 48, color, letterSpacing: 1, ...stroke(48) }}>{s.label}</div>
      <div style={{ display: "flex", alignItems: "center", gap: 16, marginTop: 8 }}>
        <MiniClock time={s.time} color={color} />
        <div>
          <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 52, color: C.white, fontVariantNumeric: "tabular-nums", ...stroke(52) }}>{s.time}</div>
          <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 34, color: C.white, ...stroke(34) }}>
            {s.alt} · {s.timeNote}
          </div>
        </div>
      </div>
    </div>
  );
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: o }}>
      <AbsoluteFill style={{ backgroundColor: C.ink, overflow: "hidden" }}>
        <Img src={staticFile(c.plate)} style={{ position: "absolute", left: cx - mid[0] * S, top: cy - mid[1] * S, width: iw * S, height: ih * S, filter: "saturate(0.75) brightness(0.92)" }} />
        <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(8,17,28,0.55) 0%, rgba(8,17,28,0) 30%, rgba(8,17,28,0) 60%, rgba(8,17,28,0.55) 100%)" }} />
      </AbsoluteFill>
      <svg width={V.W} height={V.H} style={{ position: "absolute", left: 0, top: 0 }}>
        <circle cx={sx} cy={sy} r={16 * k1} fill={C.orange} stroke="rgba(4,6,10,0.9)" strokeWidth={4} style={{ filter: `drop-shadow(0 0 16px ${C.orange})` }} />
        <circle cx={ax} cy={ay} r={16 * k2} fill={C.ice} stroke="rgba(4,6,10,0.9)" strokeWidth={4} style={{ filter: `drop-shadow(0 0 16px ${C.ice})` }} />
        <g opacity={kg}>
          <line x1={sx} y1={sy} x2={bx} y2={sy} stroke={C.orange} strokeWidth={3} strokeDasharray="10 9" />
          <line x1={ax} y1={ay} x2={bx} y2={ay} stroke={C.ice} strokeWidth={3} strokeDasharray="10 9" />
          <line x1={bx} y1={sy} x2={bx} y2={sy + (ay - sy) * kg} stroke={C.white} strokeWidth={7} />
        </g>
      </svg>
      {label(c.upper, C.orange, 72, sy - 240, k1)}
      {label(c.lower, C.ice, 72, ay - 250, k2)}
      <div style={{ position: "absolute", left: bx - 440, width: 420, top: (sy + ay) / 2 - 50, textAlign: "right", whiteSpace: "nowrap", opacity: kg, fontFamily: FONT, fontWeight: 900, fontSize: 72, color: C.white, ...stroke(72) }}>{c.gapText}</div>
    </AbsoluteFill>
  );
};

const XMark: React.FC<{ c: Card }> = ({ c }) => {
  const { t } = useT();
  const o = useInOut(0.3, 0.25);
  const m = c.markAt !== undefined ? interpolate(t, [c.markAt, c.markAt + 0.18], [0, 1], { ...clamp, easing: easeOut }) : 0;
  const lines = String(c.text).split("\n");
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: o }}>
      <div style={{ position: "absolute", left: Z.left, width: TOP_W, top: 560, textAlign: "center", opacity: 1 - 0.45 * m }}>
        {lines.map((l, i) => (
          <div key={i} style={{ fontFamily: FONT, fontWeight: 900, fontSize: 76, lineHeight: 1.1, color: C.white, letterSpacing: -1, ...stroke(76) }}>
            {l}
          </div>
        ))}
      </div>
      <svg width={V.W} height={V.H} style={{ position: "absolute", left: 0, top: 0 }}>
        <g style={{ filter: "drop-shadow(0 6px 18px rgba(0,0,0,0.7))" }}>
          {m > 0 ? <line x1={250} y1={520} x2={250 + 580 * Math.min(1, m * 2)} y2={520 + 240 * Math.min(1, m * 2)} stroke={C.red} strokeWidth={30} strokeLinecap="round" /> : null}
          {m > 0.5 ? <line x1={830} y1={520} x2={830 - 580 * Math.min(1, (m - 0.5) * 2)} y2={520 + 240 * Math.min(1, (m - 0.5) * 2)} stroke={C.red} strokeWidth={30} strokeLinecap="round" /> : null}
        </g>
      </svg>
    </AbsoluteFill>
  );
};

const NameCard: React.FC<{ c: Card }> = ({ c }) => {
  const o = useInOut(0.25, 0.25);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: Z.left, top: c.pos === "upper" ? Z.reconY : Z.chipTop, opacity: o, padding: "14px 26px 16px 22px", borderRadius: 14, background: "rgba(6,10,18,0.94)", borderLeft: `8px solid ${C.ice}` }}>
        <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 56, color: C.white }}>{c.name}</div>
        <div style={{ fontFamily: FONT, fontWeight: 600, fontSize: 36, color: C.mist }}>{c.role}</div>
      </div>
    </AbsoluteFill>
  );
};

// Two people, two lives: the famous one bright, the other in cold ice.
const Duo: React.FC<{ c: Card }> = ({ c }) => {
  const { t } = useT();
  const o = useInOut(0.25, 0.25);
  const ka = ramp(t, 0, 0.4);
  const kb = ramp(t, c.bAt ?? 1.5, 0.4);
  const card = (p: { name: string; role: string; line: string }, k: number, top: number, accent: string, bright: boolean) => (
    <div style={{ position: "absolute", left: 90, width: 900, top, opacity: k, translate: `${(1 - k) * (bright ? -60 : 60)}px 0`, borderRadius: 28, padding: "28px 36px 32px", background: bright ? "rgba(238,244,248,0.12)" : "rgba(6,10,18,0.8)", border: `3px solid ${accent}`, boxShadow: "0 20px 50px rgba(0,0,0,0.5)" }}>
      <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 70, color: C.white, letterSpacing: -1, ...stroke(70) }}>{p.name}</div>
      <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 40, color: C.mist, marginTop: 4 }}>{p.role}</div>
      <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 60, color: accent, marginTop: 14, ...stroke(60) }}>{p.line}</div>
    </div>
  );
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: o }}>
      {card(c.a, ka, Z.top + 10, C.orange, true)}
      {card(c.b, kb, Z.top + 340, C.ice, false)}
    </AbsoluteFill>
  );
};

// A newspaper quote (no masthead logo): the Nepali words as published, with the translation.
const News: React.FC<{ c: Card }> = ({ c }) => {
  const { t } = useT();
  const o = useInOut(0.3, 0.25);
  const k = ramp(t, 0, 0.45);
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: o }}>
      <div style={{ position: "absolute", left: 100, width: 880, top: 520, rotate: "-1.5deg", translate: `0 ${(1 - k) * 50}px`, background: C.paper, borderRadius: 10, padding: "30px 40px 34px", boxShadow: "0 30px 70px rgba(0,0,0,0.7)" }}>
        <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 30, letterSpacing: 4, color: "#6B6457", textTransform: "uppercase" }}>{c.src}</div>
        <div style={{ height: 3, background: C.paperInk, margin: "14px 0 18px", opacity: 0.6 }} />
        <div style={{ fontFamily: DEVANAGARI, fontWeight: 700, fontSize: 104, lineHeight: 1.25, color: C.paperInk }}>{c.ne}</div>
        <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 48, color: "#B9521A", marginTop: 6 }}>{c.en}</div>
      </div>
    </AbsoluteFill>
  );
};

const Facts: React.FC<{ c: Card }> = ({ c }) => {
  const { t } = useT();
  const o = useInOut(0.2, 0.25);
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: o }}>
      <div style={{ position: "absolute", left: Z.left + 20, top: Z.top + 10, width: TOP_W }}>
        {(c.items as { at: number; text: string; sub?: string }[]).map((it, i) => {
          const k = ramp(t, it.at, 0.35);
          const size = fitSize([it.text], 900, 900, 130);
          return (
            <div key={i} style={{ marginBottom: 22, opacity: k, translate: `${(1 - k) * -50}px 0` }}>
              <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: size, lineHeight: 1, letterSpacing: -3, color: C.white, ...stroke(size) }}>{it.text}</div>
              {it.sub ? <Chip style={{ marginTop: 8, fontSize: 38 }}>{it.sub}</Chip> : null}
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

const Quote: React.FC<{ c: Card }> = ({ c }) => {
  const { t } = useT();
  const o = useInOut(0.4, 0.3);
  const k = ramp(t, 0.1, 0.8);
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: o }}>
      <AbsoluteFill style={{ background: "rgba(4,7,12,0.55)" }} />
      <div style={{ position: "absolute", left: Z.left, width: CAP_W, top: 760, translate: `0 calc(-50% + ${(1 - k) * 20}px)`, textAlign: "center" }}>
        <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 96, lineHeight: 1.08, color: C.white, letterSpacing: -2, textShadow: SOFT }}>{c.text}</div>
        <div style={{ marginTop: 34 }}>
          <Chip>{c.attr}</Chip>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// "Lost in the press" typed, struck through, replaced by "Remember his name."
const Strike: React.FC<{ c: Card }> = ({ c }) => {
  const { t } = useT();
  const o = useInOut(0.2, 0.3);
  const a: string = c.a;
  const n = Math.round(a.length * interpolate(t, [0.1, c.typeTo ?? 0.9], [0, 1], clamp));
  const s = interpolate(t, [c.strikeAt ?? 1.4, (c.strikeAt ?? 1.4) + 0.3], [0, 1], { ...clamp, easing: easeOut });
  const sw = ramp(t, c.swapAt ?? 2.0, 0.6);
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: o }}>
      <AbsoluteFill style={{ background: "rgba(4,7,12,0.6)" }} />
      <div style={{ position: "absolute", left: Z.left, width: CAP_W, top: 640, textAlign: "center", opacity: 1 - 0.65 * sw }}>
        <span style={{ position: "relative", display: "inline-block", fontFamily: FONT, fontWeight: 900, fontSize: 96, color: C.mist, letterSpacing: -2, textShadow: SOFT }}>
          {a.slice(0, n)}
          <span style={{ position: "absolute", left: -10, top: "52%", height: 12, width: `calc(${s * 100}% + 20px)`, background: C.red, borderRadius: 6 }} />
        </span>
      </div>
      <div style={{ position: "absolute", left: Z.left, width: CAP_W, top: 800, textAlign: "center", opacity: sw, translate: `0 ${(1 - sw) * 24}px` }}>
        <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 104, lineHeight: 1.05, color: C.white, letterSpacing: -2, textShadow: `0 0 40px rgba(143,195,232,0.45), ${SOFT}` }}>{c.b}</div>
      </div>
      <div style={{ position: "absolute", left: Z.left, maxWidth: CAP_W, top: Z.chipTop, opacity: ramp(t, 0.3, 0.4) }}>
        <Chip style={{ fontSize: 34 }}>{c.attr}</Chip>
      </div>
    </AbsoluteFill>
  );
};

// 22 SEP: NO / 26 SEP: ?
const Split2: React.FC<{ c: Card }> = ({ c }) => {
  const { frame, t } = useT();
  const s = interpolate(frame, [0, 6], [1.25, 1], { ...clamp, easing: easeOut });
  const kb = ramp(t, 0.35, 0.35);
  const row = (d: string, sub: string, color: string, top: number, k: number) => (
    <div style={{ position: "absolute", left: 0, width: V.W, top, textAlign: "center", opacity: k, scale: String(s) }}>
      <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 64, color: C.mist, letterSpacing: 4, ...stroke(64) }}>{d}</div>
      <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 230, lineHeight: 0.95, color, letterSpacing: -6, ...stroke(230) }}>{sub}</div>
    </div>
  );
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {row(c.a, c.aSub, C.orange, 380, 1)}
      <div style={{ position: "absolute", left: 140, width: 800, top: 760, height: 5, background: C.mist, opacity: 0.7 }} />
      {row(c.b, c.bSub, C.white, 800, kb)}
    </AbsoluteFill>
  );
};

const End: React.FC<{ c: Card }> = ({ c }) => {
  const o = useInOut(0.3, 0.05);
  const lines = String(c.text).split("\n");
  const size = Math.min(c.size ?? 84, fitSize(lines, 900, CAP_W, c.size ?? 84, -1));
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: o }}>
      <AbsoluteFill style={{ background: "rgba(4,7,12,0.5)" }} />
      <div style={{ position: "absolute", left: Z.left, width: CAP_W, top: c.y ?? 1020, translate: "0 -50%", textAlign: "center" }}>
        {lines.map((l, i) => (
          <div key={i} style={{ fontFamily: FONT, fontWeight: 900, fontSize: size, lineHeight: 1.08, color: C.white, letterSpacing: -1.5, whiteSpace: "nowrap", textShadow: SOFT }}>
            {l}
          </div>
        ))}
        {c.sub ? <div style={{ marginTop: 26, fontFamily: FONT, fontWeight: 800, fontSize: 52, color: C.orange, ...stroke(52) }}>{c.sub}</div> : null}
      </div>
    </AbsoluteFill>
  );
};

const EndPrompt: React.FC<{ c: Card }> = ({ c }) => {
  const o = useInOut(0.3, 0.05);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: Z.left, width: CAP_W, top: Z.chipTop, display: "flex", justifyContent: "center", opacity: o }}>
        <Chip accent={C.orange} style={{ fontSize: 44, fontWeight: 800 }}>
          {c.text}
        </Chip>
      </div>
    </AbsoluteFill>
  );
};

export const CardView: React.FC<{ c: Card }> = ({ c }) => {
  switch (c.kind) {
    case "title":
      return <Title c={c} />;
    case "chip":
      return <ChipCard c={c} />;
    case "date":
      return <DateCard c={c} />;
    case "punch":
      return <Punch c={c} />;
    case "phone":
      return <Phone c={c} />;
    case "calendar":
      return <Calendar c={c} />;
    case "ridge":
      return <Ridge c={c} />;
    case "stamp":
      return <Stamp c={c} />;
    case "counter":
      return <Counter c={c} />;
    case "splitmap":
      return <SplitMap c={c} />;
    case "xmark":
      return <XMark c={c} />;
    case "name":
      return <NameCard c={c} />;
    case "duo":
      return <Duo c={c} />;
    case "news":
      return <News c={c} />;
    case "facts":
      return <Facts c={c} />;
    case "quote":
      return <Quote c={c} />;
    case "strike":
      return <Strike c={c} />;
    case "split2":
      return <Split2 c={c} />;
    case "end":
      return <End c={c} />;
    case "endprompt":
      return <EndPrompt c={c} />;
    default:
      return null;
  }
};
