import React from "react";
import { AbsoluteFill, interpolate, random, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont as loadDevanagari } from "@remotion/google-fonts/NotoSansDevanagari";
import { Grain } from "../brand/Atmosphere";
import { clamp, DATA_FONT, DISPLAY_FONT, DISPLAY_ITALIC, SAFE } from "../brand/theme";
import { E4, ease, ramp, reveal, tail, TYPE } from "./style";

// Devanagari glyphs for the title card's "Audio also in Hindi (हिंदी)" note (Inter has none).
const { fontFamily: DEVANAGARI } = loadDevanagari("normal", { weights: ["400"], subsets: ["devanagari", "latin"] });

// Episode 04 cards (shots.md RG_TAG, RG_QUOTE, RG_LENS, RG_REMEMBRANCE, #10, #23, #58).
// Every prop is plain JSON (times in seconds from the card's start), so the edit can copy
// them from visuals/ep04_props.json. No credits or source lines on screen (clean frame).

// Fades the whole card in over 0.4 s and out over the last 0.5 s.
const useEdge = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  return interpolate(frame, [0, 0.4 * fps], [0, 1], clamp) * tail(frame, fps, durationInFrames, 0.5);
};

// A dark ground for full-frame cards: night navy with a faint forest-green floor.
const ForestNight: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <AbsoluteFill
    style={{
      background: `radial-gradient(ellipse 120% 90% at 50% 18%, #13202E 0%, ${E4.night} 62%), linear-gradient(180deg, rgba(0,0,0,0) 60%, ${E4.canopyDark}66 100%)`,
    }}
  >
    {children}
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 78% 72% at 50% 48%, rgba(0,0,0,0) 56%, rgba(0,0,0,0.6) 100%)" }} />
    <Grain opacity={0.045} />
  </AbsoluteFill>
);

// ---------------------------------------------------------------------------
// RG_TAG: a small disputed-fact tag, bottom-right, on transparency.
// ---------------------------------------------------------------------------
export type Tag04Props = { text: string; at: number; durationSeconds: number };

export const TagLine: React.FC<{ text: string; o: number }> = ({ text, o }) => (
  <div
    style={{
      position: "absolute",
      right: SAFE.x + 40,
      bottom: SAFE.y + 60,
      maxWidth: 1000,
      display: "flex",
      alignItems: "center",
      gap: 14,
      padding: "10px 22px 12px 18px",
      borderRight: `3px solid ${E4.amber}`,
      background: "linear-gradient(270deg, rgba(6,10,18,0.78), rgba(6,10,18,0.35))",
      fontFamily: DATA_FONT,
      fontSize: TYPE.small,
      lineHeight: 1.3,
      letterSpacing: 0.3,
      color: E4.iceDim,
      textAlign: "right",
      textWrap: "balance",
      textShadow: "0 1px 3px rgba(0,0,0,0.9)",
      ...reveal(o, 8, 4),
    }}
  >
    {text}
  </div>
);

export const Tag04: React.FC<Tag04Props> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <TagLine text={p.text} o={ramp(frame, fps, p.at, 0.6) * tail(frame, fps, durationInFrames, 0.5)} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// RG_QUOTE: a verbatim line + small attribution with the year, over darkened footage
// (ground "none": scrim + vignette) or black. "punch": 2-6 words, big caps; "long": a
// sentence in italic serif. Optional: a disputed-fact tag, and up to three small labels.
// ---------------------------------------------------------------------------
export type Quote04Props = {
  text: string;
  attribution: string;
  style: "punch" | "long";
  ground: "none" | "black";
  scrim: number;
  quoted: boolean;
  at: number;
  attributionAt: number;
  tag: { text: string; at: number } | null;
  labels: { items: string[]; at: number; stagger: number } | null;
  durationSeconds: number;
};

export const Quote04: React.FC<Quote04Props> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const edge = useEdge();
  const inn = ramp(frame, fps, p.at, p.style === "punch" ? 0.35 : 0.8);
  const full = p.quoted ? `“${p.text}”` : p.text;
  const punch = p.style === "punch";
  const size = punch ? (full.length > 30 ? 100 : full.length > 22 ? 116 : 136) : full.length > 50 ? 70 : 84;
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: edge }}>
      {p.ground === "black" ? (
        <AbsoluteFill style={{ backgroundColor: "#000" }} />
      ) : (
        <>
          <AbsoluteFill style={{ backgroundColor: `rgba(4,8,14,${p.scrim})` }} />
          <AbsoluteFill style={{ background: "radial-gradient(ellipse 75% 70% at 50% 50%, rgba(0,0,0,0) 40%, rgba(0,0,0,0.6) 100%)" }} />
        </>
      )}
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", padding: "0 200px" }}>
        <div
          style={{
            fontFamily: punch ? DISPLAY_FONT : DISPLAY_ITALIC,
            fontVariantNumeric: "lining-nums",
            fontWeight: punch ? 700 : 400,
            fontSize: size,
            lineHeight: punch ? 1.06 : 1.22,
            letterSpacing: punch ? 1 : 0,
            textAlign: "center",
            textWrap: "balance",
            textTransform: punch ? "uppercase" : "none",
            color: E4.ice,
            opacity: inn,
            scale: punch ? String(interpolate(inn, [0, 1], [1.08, 1])) : undefined,
            translate: punch ? undefined : `0px ${interpolate(inn, [0, 1], [16, 0])}px`,
            textShadow: "0 3px 8px rgba(0,0,0,0.85), 0 10px 50px rgba(0,0,0,0.7)",
          }}
        >
          {full.split(" ").map((w, i) => (
            <React.Fragment key={i}>
              {i > 0 ? " " : null}
              <span style={{ whiteSpace: "nowrap" }}>{w}</span>
            </React.Fragment>
          ))}
        </div>
        {p.attribution ? (
          <div
            style={{
              marginTop: 40,
              fontFamily: DATA_FONT,
              fontSize: 32,
              letterSpacing: 0.8,
              color: E4.iceDim,
              textShadow: "0 2px 8px rgba(0,0,0,0.9)",
              ...reveal(ramp(frame, fps, p.attributionAt, 0.6), 8, 4),
            }}
          >
            <span style={{ color: E4.amber }}>— </span>
            {p.attribution}
          </div>
        ) : null}
        {p.labels ? (
          <div style={{ marginTop: 54, display: "flex", gap: 22 }}>
            {p.labels.items.slice(0, 3).map((t, i) => (
              <div
                key={t}
                style={{
                  fontFamily: DATA_FONT,
                  fontSize: TYPE.small + 2,
                  color: E4.ice,
                  padding: "8px 24px",
                  border: `1.5px solid ${E4.slate}`,
                  borderRadius: 40,
                  background: "rgba(6,10,18,0.55)",
                  ...reveal(ramp(frame, fps, p.labels!.at + i * p.labels!.stagger, 0.5), 10, 4),
                }}
              >
                {t}
              </div>
            ))}
          </div>
        ) : null}
      </AbsoluteFill>
      {p.tag ? <TagLine text={p.tag.text} o={ramp(frame, fps, p.tag.at, 0.6) * tail(frame, fps, durationInFrames, 0.5)} /> : null}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// #10 title card: channel name, episode title, year, and the quiet Hindi-audio note.
// Forest-night ground (no mountain ridge, no snow: this is not a mountain episode).
// ---------------------------------------------------------------------------
// Episode 02's title card had drifting snow; the forest version is slow rising glints that twinkle (light motes, a
// few warm). Seeded, so every render is identical.
const Motes: React.FC<{ count?: number }> = ({ count = 70 }) => {
  const frame = useCurrentFrame();
  const { width, height, fps } = useVideoConfig();
  const t = frame / fps;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {new Array(count).fill(0).map((_, i) => {
        const depth = 0.3 + random(`md-${i}`) * 0.7;
        const size = 1.5 + depth * 3.2;
        const rise = (6 + random(`mr-${i}`) * 14) * depth;
        const x = random(`mx-${i}`) * width + Math.sin(t * (0.25 + random(`mw-${i}`) * 0.3) + i) * 18 * depth;
        const y = (((random(`my-${i}`) * (height + 80) - t * rise) % (height + 80)) + height + 80) % (height + 80) - 40;
        const tw = 0.5 + 0.5 * Math.sin(t * (1.2 + random(`mt-${i}`) * 2.2) * Math.PI + random(`mp-${i}`) * 6.28);
        const warm = random(`mc-${i}`) < 0.22;
        const glint = Math.pow(tw, 3);
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x,
              top: y,
              width: size,
              height: size,
              borderRadius: size,
              backgroundColor: warm ? E4.amber : E4.ice,
              opacity: (0.15 + 0.75 * glint) * depth * 0.85,
              boxShadow: glint > 0.6 ? `0 0 ${6 + 10 * depth}px ${warm ? E4.amber : E4.ice}` : undefined,
              filter: depth < 0.5 ? "blur(1px)" : undefined,
            }}
          />
        );
      })}
    </AbsoluteFill>
  );
};

export type TitleCard04Props = {
  kicker: string;
  presents?: string; // small amber line under the kicker rule (as episode 02)
  title: string;
  subtitle: string;
  line?: string; // one sentence under the subtitle
  lineAt?: number;
  note: string;
  noteAt: number;
  durationSeconds: number;
};

export const TitleCard04: React.FC<TitleCard04Props> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const edge = useEdge();
  const rule = ramp(frame, fps, 0.2, 1.1);
  const push = interpolate(frame, [0, durationInFrames], [1, 1.035]);
  const words = p.title.split(" ");
  return (
    <ForestNight>
      <AbsoluteFill style={{ opacity: edge }}>
        <Motes />
      </AbsoluteFill>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: edge, scale: String(push) }}>
        <div style={{ textAlign: "center" }}>
          <div style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: 30, letterSpacing: 14, textTransform: "uppercase", color: E4.iceDim, opacity: ramp(frame, fps, 0, 0.6) }}>
            {p.kicker}
          </div>
          <div style={{ height: 4, width: 520 * rule, margin: "26px auto 30px", backgroundColor: E4.amber, boxShadow: `0 0 18px ${E4.amber}88` }} />
          {p.presents ? (
            <div style={{ marginTop: -12, marginBottom: 22, fontFamily: DATA_FONT, fontWeight: 500, fontSize: 22, letterSpacing: 12, textTransform: "uppercase", color: E4.amber, opacity: 0.8 * ramp(frame, fps, 0.7, 0.6) }}>
              {p.presents}
            </div>
          ) : null}
          <div style={{ fontFamily: DISPLAY_FONT, fontVariantNumeric: "lining-nums", fontWeight: 700, fontSize: 150, lineHeight: 1.02, color: E4.ice, letterSpacing: -1 }}>
            {words.map((w, i) => {
              const o = ramp(frame, fps, 0.5 + i * 0.12, 0.7);
              return (
                <span key={i} style={{ display: "inline-block", marginRight: i < words.length - 1 ? "0.25em" : 0, ...reveal(o, 40, 8) }}>
                  {w}
                </span>
              );
            })}
          </div>
          {p.subtitle ? (
            <div style={{ marginTop: 30, fontFamily: DATA_FONT, fontSize: 40, letterSpacing: 10, textTransform: "uppercase", color: E4.iceDim, opacity: ramp(frame, fps, p.line ? Math.min(1.3, (p.lineAt ?? 1) - 0.3) : 1.3, 0.8) }}>
              {p.subtitle}
            </div>
          ) : null}
          {p.line ? (
            <div style={{ marginTop: 28, fontFamily: DISPLAY_ITALIC, fontStyle: "italic", fontSize: 56, color: E4.ice, textWrap: "balance", maxWidth: 1300, ...reveal(ramp(frame, fps, p.lineAt ?? 1, 0.9), 12, 6) }}>
              {p.line}
            </div>
          ) : null}
          {p.note ? (
            <div style={{ marginTop: 34, fontFamily: `${DATA_FONT}, ${DEVANAGARI}`, fontWeight: 400, fontSize: 30, letterSpacing: 2, color: E4.iceDim, opacity: 0.85 * ramp(frame, fps, p.noteAt, 0.7) }}>
              {p.note}
            </div>
          ) : null}
        </div>
      </AbsoluteFill>
    </ForestNight>
  );
};

// ---------------------------------------------------------------------------
// #23 departure board: rows flip on one by one; the accent row lands last, in amber.
// No airline logos.
// ---------------------------------------------------------------------------
export type DepartureBoardProps = {
  rows: { left: string; right: string; accent: boolean }[];
  at: number;
  stagger: number;
  durationSeconds: number;
};

const FLIP = "ABCDEFGHIJKLMNOPQRSTUVWXYZ·0123456789";
const flipText = (text: string, t: number, seed: string) =>
  text
    .split("")
    .map((ch, i) => {
      if (ch === " " || t >= 1) return ch;
      const settle = (i + 1) / (text.length + 2);
      return t > settle ? ch : FLIP[Math.floor(random(`${seed}-${i}-${Math.floor(t * 20)}`) * FLIP.length)];
    })
    .join("");

export const DepartureBoard: React.FC<DepartureBoardProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const edge = useEdge();
  return (
    <ForestNight>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: edge }}>
        <div style={{ width: 1240, padding: "40px 48px", borderRadius: 14, background: "linear-gradient(180deg, #0C121B, #070B11)", border: `1.5px solid ${E4.slateDark}`, boxShadow: "0 30px 80px rgba(0,0,0,0.6)" }}>
          {p.rows.map((r, i) => {
            const at = p.at + i * p.stagger;
            const o = ramp(frame, fps, at, 0.3);
            const t = interpolate(frame, [at * fps, (at + 0.7) * fps], [0, 1], clamp);
            const color = r.accent ? E4.amber : E4.iceDim;
            return (
              <div
                key={i}
                style={{
                  display: "flex",
                  justifyContent: "space-between",
                  alignItems: "center",
                  padding: "18px 26px",
                  marginTop: i === 0 ? 0 : 12,
                  borderRadius: 8,
                  background: r.accent ? "rgba(242,163,58,0.10)" : "rgba(255,255,255,0.03)",
                  border: r.accent ? `1.5px solid ${E4.amber}88` : "1.5px solid rgba(255,255,255,0.04)",
                  fontFamily: DATA_FONT,
                  fontWeight: 600,
                  fontSize: 46,
                  letterSpacing: 6,
                  fontVariantNumeric: "tabular-nums",
                  color,
                  opacity: o,
                }}
              >
                <span>{flipText(r.left, t, `l${i}`)}</span>
                <span style={{ color: r.accent ? E4.amber : E4.slate }}>{flipText(r.right, t, `r${i}`)}</span>
              </div>
            );
          })}
        </div>
      </AbsoluteFill>
    </ForestNight>
  );
};

// ---------------------------------------------------------------------------
// #58 the sweets: `total` small dots; `perBeat` fade at each beat time, then the card
// cuts away (no end day shown). Optional disputed-fact tag.
// ---------------------------------------------------------------------------
export type SweetsDotsProps = {
  total: number;
  perBeat: number;
  fieldAt: number;
  beats: number[];
  tag: { text: string; at: number } | null;
  durationSeconds: number;
};

export const SweetsDots: React.FC<SweetsDotsProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const edge = useEdge();
  const cols = 10;
  const gap = 96;
  const rows = Math.ceil(p.total / cols);
  const left = (1920 - (cols - 1) * gap) / 2;
  const top = 540 - ((rows - 1) * gap) / 2;
  // The dots that go, last first (deterministic), `perBeat` per beat.
  const order = new Array(p.total).fill(0).map((_, i) => p.total - 1 - i);
  return (
    <ForestNight>
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0, opacity: edge }}>
        <defs>
          <radialGradient id="sweet">
            <stop offset="0%" stopColor="#FFE2B0" />
            <stop offset="55%" stopColor={E4.amber} />
            <stop offset="100%" stopColor="#B86F1C" />
          </radialGradient>
        </defs>
        {new Array(p.total).fill(0).map((_, i) => {
          const r = Math.floor(i / cols);
          const c = i % cols;
          const k = order.indexOf(i);
          const beat = Math.floor(k / p.perBeat);
          const goneAt = beat < p.beats.length ? p.beats[beat] + (k % p.perBeat) * 0.12 : null;
          const gone = goneAt === null ? 0 : ramp(frame, fps, goneAt, 0.6);
          const inn = ramp(frame, fps, p.fieldAt + i * 0.025, 0.5);
          return (
            <g key={i} opacity={inn * (1 - gone * 0.88)} transform={`translate(${left + c * gap} ${top + r * gap}) scale(${1 - gone * 0.35})`}>
              <circle r={26} fill="url(#sweet)" opacity={0.18} />
              <circle r={17} fill="url(#sweet)" />
              <circle cx={-5} cy={-5} r={5} fill="#FFF1D6" opacity={0.6} />
            </g>
          );
        })}
      </svg>
      {p.tag ? <TagLine text={p.tag.text} o={ramp(frame, fps, p.tag.at, 0.6) * tail(frame, fps, durationInFrames, 0.5)} /> : null}
    </ForestNight>
  );
};

// ---------------------------------------------------------------------------
// RG_LENS (lens 1 only): forest-green field-notebook paper. LensCard04 = the card with
// its one research label; LensSteps04 = the two-step card ("PLAN MADE BEFORE" ->
// "USED IN THE CRISIS").
// ---------------------------------------------------------------------------
const LENS = { paper: "#20352A", paperShade: "#15241C", rule: "#3E5C49", ink: "#E4EBDD", inkDim: "#A9BBA8" };

const LensPaper: React.FC<{ research: string; researchAt: number; children?: React.ReactNode }> = ({ research, researchAt, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const edge = useEdge();
  return (
    <AbsoluteFill style={{ background: `radial-gradient(ellipse 110% 90% at 50% 40%, ${LENS.paper} 0%, ${LENS.paperShade} 100%)` }}>
      <AbsoluteFill style={{ opacity: edge }}>
        <AbsoluteFill
          style={{
            backgroundImage: `linear-gradient(${LENS.rule}55 1px, transparent 1px), linear-gradient(90deg, ${LENS.rule}55 1px, transparent 1px)`,
            backgroundSize: "54px 54px",
            backgroundPosition: "27px 13px",
          }}
        />
        <div style={{ position: "absolute", left: 150, top: 0, bottom: 0, width: 2, backgroundColor: `${E4.amber}55` }} />
        {children}
        {research ? (
          <div style={{ position: "absolute", right: SAFE.x + 60, bottom: SAFE.y + 10, fontFamily: DATA_FONT, fontSize: TYPE.small, color: LENS.inkDim, letterSpacing: 0.4, opacity: ramp(frame, fps, researchAt, 0.6) }}>
            {research}
          </div>
        ) : null}
      </AbsoluteFill>
      <Grain opacity={0.05} />
    </AbsoluteFill>
  );
};

export type LensCard04Props = { kicker: string; title: string; research: string; researchAt: number; durationSeconds: number };

export const LensCard04: React.FC<LensCard04Props> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const rule = ramp(frame, fps, 0.3, 1.2);
  return (
    <LensPaper research={p.research} researchAt={p.researchAt}>
      <div style={{ position: "absolute", left: 230, top: 330, right: 220 }}>
        {p.kicker ? <div style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: TYPE.kicker, letterSpacing: 8, textTransform: "uppercase", color: LENS.inkDim }}>{p.kicker}</div> : null}
        <div style={{ marginTop: 22, width: 220 * rule, height: 3, backgroundColor: E4.amber }} />
        {p.title ? (
          <div style={{ marginTop: 48, fontFamily: DISPLAY_ITALIC, fontSize: TYPE.display, lineHeight: 1.15, color: LENS.ink, maxWidth: 1350, textWrap: "balance", ...reveal(ramp(frame, fps, 0.6, 0.8), 10, 6) }}>
            {p.title}
          </div>
        ) : null}
      </div>
    </LensPaper>
  );
};

export type LensSteps04Props = { steps: { text: string; at: number }[]; arrowAt: number; research: string; researchAt: number; durationSeconds: number };

export const LensSteps04: React.FC<LensSteps04Props> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const arrow = ramp(frame, fps, p.arrowAt, 0.8);
  const box = (s: { text: string; at: number }, i: number) => {
    const o = ramp(frame, fps, s.at, 0.7);
    return (
      <div
        key={i}
        style={{
          width: 600,
          padding: "46px 30px",
          textAlign: "center",
          border: `3px solid ${i === 1 ? E4.amber : LENS.ink}`,
          borderRadius: 10,
          fontFamily: DISPLAY_FONT,
          fontWeight: 700,
          fontSize: 58,
          lineHeight: 1.12,
          letterSpacing: 1,
          color: i === 1 ? E4.amber : LENS.ink,
          background: "rgba(10,20,14,0.25)",
          ...reveal(o, 16, 6),
        }}
      >
        {s.text}
      </div>
    );
  };
  return (
    <LensPaper research={p.research} researchAt={p.researchAt}>
      <AbsoluteFill style={{ flexDirection: "row", alignItems: "center", justifyContent: "center", gap: 0 }}>
        {p.steps[0] ? box(p.steps[0], 0) : null}
        <svg width={220} height={80} style={{ opacity: arrow }}>
          <line x1={30} y1={40} x2={30 + 140 * arrow} y2={40} stroke={LENS.ink} strokeWidth={5} strokeLinecap="round" />
          <path d={`M ${150 + 20 * arrow} 22 L ${190} 40 L ${150 + 20 * arrow} 58`} fill="none" stroke={LENS.ink} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" opacity={arrow} />
        </svg>
        {p.steps[1] ? box(p.steps[1], 1) : null}
      </AbsoluteFill>
    </LensPaper>
  );
};

// ---------------------------------------------------------------------------
// RG_CARD: a single plain line (no quotation marks) over darkened footage (ground "none")
// or the forest-night texture (ground "forest"). style "typed" types each line on; a line
// with `outAt` fades so the next can replace it (#98's two steps).
// ---------------------------------------------------------------------------
export type Card04Props = {
  ground: "none" | "forest";
  scrim: number;
  style: "plain" | "typed";
  size: number;
  lines: { text: string; at: number; outAt: number | null; accent: boolean }[];
  typeSeconds: number;
  durationSeconds: number;
};

export const Card04: React.FC<Card04Props> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const edge = useEdge();
  const body = (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", padding: "0 200px", opacity: edge }}>
      {p.lines.map((l, i) => {
        const o = ramp(frame, fps, l.at, 0.6) * (l.outAt === null ? 1 : 1 - ramp(frame, fps, l.outAt, 0.5));
        const typed = p.style === "typed";
        const shown = typed ? l.text.slice(0, Math.round(l.text.length * interpolate(frame, [l.at * fps, (l.at + p.typeSeconds) * fps], [0, 1], clamp))) : l.text;
        const stacked = p.lines.some((m) => m.outAt !== null);
        return (
          <div
            key={i}
            style={{
              position: stacked ? "absolute" : "relative",
              marginTop: !stacked && i > 0 ? 24 : 0,
              maxWidth: 1500,
              fontFamily: typed ? DATA_FONT : DISPLAY_FONT,
              fontVariantNumeric: "lining-nums",
              fontWeight: typed ? 500 : 600,
              fontSize: p.size,
              lineHeight: 1.3,
              letterSpacing: typed ? 1 : 0.5,
              textAlign: "center",
              textWrap: "balance",
              color: l.accent ? E4.amber : E4.ice,
              opacity: typed ? Math.min(1, o * 3) : o,
              translate: typed ? undefined : `0px ${interpolate(o, [0, 1], [14, 0])}px`,
              textShadow: "0 2px 8px rgba(0,0,0,0.85), 0 8px 40px rgba(0,0,0,0.6)",
            }}
          >
            {shown}
            {typed && shown.length < l.text.length && o > 0 ? <span style={{ color: E4.amber }}>▍</span> : null}
          </div>
        );
      })}
    </AbsoluteFill>
  );
  if (p.ground === "forest") return <ForestNight>{body}</ForestNight>;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill style={{ backgroundColor: `rgba(4,8,14,${p.scrim})`, opacity: edge }} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 75% 70% at 50% 50%, rgba(0,0,0,0) 40%, rgba(0,0,0,0.55) 100%)", opacity: edge }} />
      {body}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// #22 calendar strip: day cells along one row; each event lights its cells and drops
// its short label. The last event (the flight) is the accent.
// ---------------------------------------------------------------------------
export type Calendar04Props = {
  month: string;
  days: number[];
  events: { from: number; to: number; text: string; at: number; accent: boolean }[];
  durationSeconds: number;
};

export const Calendar04: React.FC<Calendar04Props> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const edge = useEdge();
  const cell = 200;
  const gap = 16;
  const totalW = p.days.length * cell + (p.days.length - 1) * gap;
  const x0 = (1920 - totalW) / 2;
  const y = 420;
  const X = (day: number) => x0 + p.days.indexOf(day) * (cell + gap);
  return (
    <ForestNight>
      <AbsoluteFill style={{ opacity: edge }}>
        <div style={{ position: "absolute", left: x0, top: y - 90, fontFamily: DATA_FONT, fontWeight: 600, fontSize: TYPE.kicker, letterSpacing: 10, textTransform: "uppercase", color: E4.iceDim, opacity: ramp(frame, fps, 0, 0.6) }}>
          {p.month}
        </div>
        {p.days.map((d, i) => {
          const lit = p.events.find((e) => d >= e.from && d <= e.to);
          const on = lit ? ramp(frame, fps, lit.at, 0.5) : 0;
          const col = lit?.accent ? E4.amber : E4.ice;
          return (
            <div
              key={d}
              style={{
                position: "absolute",
                left: x0 + i * (cell + gap),
                top: y,
                width: cell,
                height: 170,
                borderRadius: 10,
                border: `2px solid ${on > 0.01 ? col : E4.slateDark}`,
                background: on > 0.01 ? (lit?.accent ? `rgba(242,163,58,${0.16 * on})` : `rgba(203,214,226,${0.08 * on})`) : "rgba(255,255,255,0.025)",
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                fontFamily: DISPLAY_FONT,
                fontVariantNumeric: "lining-nums",
                fontWeight: 700,
                fontSize: 92,
                color: on > 0.01 ? col : E4.slate,
                opacity: ramp(frame, fps, 0.1 + i * 0.06, 0.5),
              }}
            >
              {d}
            </div>
          );
        })}
        {p.events.map((e, i) => {
          const o = ramp(frame, fps, e.at + 0.15, 0.6);
          const left = X(e.from);
          const right = X(e.to) + cell;
          return (
            <div
              key={i}
              style={{
                position: "absolute",
                left: left - 60,
                width: right - left + 120,
                top: y + 200,
                textAlign: "center",
                fontFamily: DATA_FONT,
                fontSize: TYPE.label - 4,
                color: e.accent ? E4.amber : E4.ice,
                ...reveal(o, 12, 6),
              }}
            >
              {e.text}
            </div>
          );
        })}
      </AbsoluteFill>
    </ForestNight>
  );
};

// ---------------------------------------------------------------------------
// RG_COMMENT: the comment prompt over the frozen last frame (scrim, on transparency).
// ---------------------------------------------------------------------------
export type Comment04Props = { lines: { text: string; at: number; small: boolean }[]; scrim: number; durationSeconds: number };

export const Comment04: React.FC<Comment04Props> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const edge = useEdge();
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: edge }}>
      <AbsoluteFill style={{ backgroundColor: `rgba(4,8,14,${p.scrim})` }} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", padding: "0 220px" }}>
        <svg width={90} height={80} viewBox="0 0 24 22" style={{ marginBottom: 34, opacity: ramp(frame, fps, 0.1, 0.6) }}>
          <path d="M3 3h18a1 1 0 0 1 1 1v11a1 1 0 0 1-1 1H10l-5 4v-4H3a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z" fill="none" stroke={E4.amber} strokeWidth={1.6} strokeLinejoin="round" />
        </svg>
        {p.lines.map((l, i) => (
          <div
            key={i}
            style={{
              marginTop: i === 0 ? 0 : l.small ? 40 : 18,
              fontFamily: l.small ? DATA_FONT : DISPLAY_FONT,
              fontWeight: l.small ? 500 : 700,
              fontSize: l.small ? TYPE.body : 84,
              letterSpacing: l.small ? 2 : 0,
              lineHeight: 1.15,
              textAlign: "center",
              color: l.small ? E4.iceDim : E4.ice,
              textShadow: "0 3px 10px rgba(0,0,0,0.85)",
              ...reveal(ramp(frame, fps, l.at, 0.6), 14, 6),
            }}
          >
            {l.text}
          </div>
        ))}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// RG_REMEMBRANCE: white on black, silent.
// ---------------------------------------------------------------------------
export type Remembrance04Props = { lines: { text: string; at: number; small: boolean }[]; durationSeconds: number };

export const Remembrance04: React.FC<Remembrance04Props> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const out = tail(frame, fps, durationInFrames, 0.8);
  return (
    <AbsoluteFill style={{ backgroundColor: "#000", alignItems: "center", justifyContent: "center", padding: "0 240px" }}>
      {p.lines.map((l, i) => (
        <div
          key={i}
          style={{
            marginTop: i === 0 ? 0 : l.small ? 34 : 18,
            fontFamily: l.small ? DATA_FONT : DISPLAY_FONT,
            fontSize: l.small ? TYPE.body : 64,
            letterSpacing: l.small ? 3 : 0,
            lineHeight: 1.3,
            textAlign: "center",
            textWrap: "balance",
            color: l.small ? "#BFC6CD" : "#F4F6F8",
            opacity: interpolate(frame, [l.at * fps, (l.at + 1.2) * fps], [0, 1], { ...clamp, easing: ease }) * out,
          }}
        >
          {l.text}
        </div>
      ))}
    </AbsoluteFill>
  );
};
