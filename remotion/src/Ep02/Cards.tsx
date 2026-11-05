import React from "react";
import { AbsoluteFill, Img, interpolate, random, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont as loadDevanagari } from "@remotion/google-fonts/NotoSansDevanagari";
import { z } from "zod";
import { clamp, DATA_FONT, DISPLAY_FONT, DISPLAY_ITALIC, SAFE } from "../brand/theme";
import { Ep02Shell } from "./Shell";
import { E2, KICKER_STYLE, ramp, TEXT_SHADOW, TYPE } from "./style";

const { fontFamily: DEVANAGARI } = loadDevanagari("normal", {
  weights: ["500", "700"],
  subsets: ["devanagari", "latin"],
});

const ground = z.enum(["ink", "mono", "paper", "none"]);
const colorKey = z.enum(["white", "orange", "ice", "mist"]);
const col = (k: z.infer<typeof colorKey> | undefined, g?: string) =>
  k === "orange"
    ? g === "paper"
      ? E2.paperAccent
      : E2.orange
    : k === "ice"
      ? E2.ice
      : k === "mist"
        ? E2.mist
        : g === "paper"
          ? E2.paperInk
          : g === "mono"
            ? E2.monoText
            : E2.white;

// ---------------------------------------------------------------------------
// Punch / statement / text card. `lines` land one by one at their `at` times.
// style "punch": 2-5 verbatim words, big serif, quotation marks unless quoted=false,
// attribution in small type (attribution first, per the playbook lower-thirds rule).
// style "statement": plain words, no quotation marks (a narrated fact or a question).
// style "typed": characters type on over `typeSeconds` (her post, Morrison's words).
// ---------------------------------------------------------------------------
export const textCardSchema = z.object({
  style: z.enum(["punch", "statement", "typed"]),
  ground,
  scrim: z.number().min(0).max(1),
  kicker: z.string(),
  lines: z.array(
    z.object({
      text: z.string(),
      at: z.number().min(0),
      color: colorKey.optional(),
      size: z.number().optional(),
      lang: z.enum(["en", "ne"]).optional(),
      // Fade this line out at this time (seconds), e.g. to replace it with the next.
      outAt: z.number().optional(),
    }),
  ).min(1).max(5),
  quoted: z.boolean(),
  attribution: z.string(),
  attributionAt: z.number().min(0),
  note: z.string(),
  noteAt: z.number().min(0),
  typeSeconds: z.number().min(0.2).max(12),
  durationSeconds: z.number().min(1).max(40),
});
export type TextCardProps = z.infer<typeof textCardSchema>;

export const TextCard: React.FC<TextCardProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const g = p.ground;
  const size = p.style === "punch" ? TYPE.punch : p.style === "typed" ? TYPE.display - 6 : TYPE.title;
  return (
    <Ep02Shell ground={g} scrim={p.scrim} snow={g === "ink"}>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", padding: "0 220px" }}>
        {p.kicker ? (
          <div style={{ fontFamily: DATA_FONT, ...KICKER_STYLE, color: g === "paper" ? E2.paperAccent : E2.mist, marginBottom: 40, opacity: ramp(frame, fps, 0.1, 0.6) }}>
            {p.kicker}
          </div>
        ) : null}
        {p.lines.map((l, i) => {
          const o = ramp(frame, fps, l.at, 0.7) * (l.outAt !== undefined ? 1 - ramp(frame, fps, l.outAt, 0.5) : 1);
          const typed = p.style === "typed";
          const shown = typed
            ? l.text.slice(0, Math.round(l.text.length * interpolate(frame, [l.at * fps, (l.at + p.typeSeconds) * fps], [0, 1], clamp)))
            : l.text;
          const q = p.style === "punch" && p.quoted;
          const ne = l.lang === "ne";
          return (
            <div
              key={i}
              style={{
                fontFamily: ne ? DEVANAGARI : typed ? DISPLAY_ITALIC : DISPLAY_FONT,
                fontVariantNumeric: "lining-nums",
                fontWeight: ne ? 700 : p.style === "punch" ? 900 : 700,
                fontStyle: typed ? "italic" : "normal",
                fontSize: l.size ?? size,
                lineHeight: 1.18,
                textAlign: "center",
                color: col(l.color, g),
                opacity: typed ? Math.min(1, o * 3) : o,
                translate: typed ? undefined : `0px ${interpolate(o, [0, 1], [18, 0])}px`,
                textShadow: g === "paper" ? "none" : TEXT_SHADOW,
                marginTop: i === 0 ? 0 : 26,
                position: l.outAt !== undefined || (i > 0 && p.lines[i - 1].outAt !== undefined) ? "absolute" : "relative",
              }}
            >
              {q ? "“" : ""}
              {shown}
              {q ? "”" : ""}
            </div>
          );
        })}
        {p.attribution ? (
          <div style={{ marginTop: 44, fontFamily: DATA_FONT, fontSize: TYPE.small, letterSpacing: 0.6, color: g === "paper" ? E2.paperInk : E2.mist, opacity: ramp(frame, fps, p.attributionAt, 0.6), textShadow: g === "paper" ? "none" : TEXT_SHADOW }}>
            {p.attribution}
          </div>
        ) : null}
        {p.note ? (
          <div style={{ marginTop: 18, fontFamily: DATA_FONT, fontSize: TYPE.small, color: g === "paper" ? E2.paperInk : E2.mist, opacity: ramp(frame, fps, p.noteAt, 0.6) * 0.9 }}>
            {p.note}
          </div>
        ) : null}
      </AbsoluteFill>
    </Ep02Shell>
  );
};

// ---------------------------------------------------------------------------
// Fact / name card: a person or event as plain facts (no portrait). Big name, then
// up to four short lines, each landing on its word; an optional small hedge.
// ---------------------------------------------------------------------------
export const factCardSchema = z.object({
  ground,
  scrim: z.number().min(0).max(1),
  kicker: z.string(),
  name: z.string(),
  nameAt: z.number().min(0),
  lines: z.array(z.object({ text: z.string(), at: z.number().min(0), small: z.string().optional(), color: colorKey.optional() })).max(4),
  durationSeconds: z.number().min(2).max(30),
});
export type FactCardProps = z.infer<typeof factCardSchema>;

export const FactCard: React.FC<FactCardProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const rule = ramp(frame, fps, p.nameAt, 1.0);
  return (
    <Ep02Shell ground={p.ground} scrim={p.scrim} snow={p.ground === "ink"}>
      <div style={{ position: "absolute", left: 220, top: 300, right: 200 }}>
        {p.kicker ? (
          <div style={{ fontFamily: DATA_FONT, ...KICKER_STYLE, color: E2.mist, opacity: ramp(frame, fps, 0.1, 0.6) }}>{p.kicker}</div>
        ) : null}
        <div style={{ marginTop: 24, fontFamily: DISPLAY_FONT, fontVariantNumeric: "lining-nums", fontWeight: 700, fontSize: TYPE.title, color: p.ground === "mono" ? E2.monoText : E2.white, opacity: ramp(frame, fps, p.nameAt, 0.8), textShadow: TEXT_SHADOW, lineHeight: 1.05 }}>
          {p.name}
        </div>
        <div style={{ marginTop: 26, width: 160 * rule, height: 3, backgroundColor: E2.ice }} />
        {p.lines.map((l, i) => (
          <div key={i} style={{ marginTop: i === 0 ? 34 : 18, fontFamily: DATA_FONT, fontSize: TYPE.label, color: col(l.color, p.ground), opacity: ramp(frame, fps, l.at, 0.6), textShadow: TEXT_SHADOW, whiteSpace: "nowrap" }}>
            {l.text}
            {l.small ? <span style={{ fontSize: TYPE.small, color: E2.mist, marginLeft: 18 }}>{l.small}</span> : null}
          </div>
        ))}
      </div>
    </Ep02Shell>
  );
};

// ---------------------------------------------------------------------------
// Lower third on alpha: WEF clips ("Hilaree Nelson, 2018", once), small on-screen
// names (Dave Watson, the pilot). Never over an AI figure (playbook §4) or over a
// visible person who is not the named one (§3).
// ---------------------------------------------------------------------------
export const lowerThirdSchema = z.object({
  name: z.string(),
  role: z.string(),
  size: z.enum(["large", "small"]),
  durationSeconds: z.number().min(2).max(20),
});
export type Ep02LowerThirdProps = z.infer<typeof lowerThirdSchema>;

export const Ep02LowerThird: React.FC<Ep02LowerThirdProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const bar = ramp(frame, fps, 0, 0.6);
  const txt = ramp(frame, fps, 0.25, 0.7);
  const out = interpolate(frame, [durationInFrames - 0.6 * fps, durationInFrames - 1], [1, 0], clamp);
  const big = p.size === "large";
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: SAFE.x + 60, bottom: SAFE.y + 70, display: "flex", alignItems: "stretch", opacity: out }}>
        <div style={{ width: 4, backgroundColor: E2.orange, scale: `1 ${bar}`, transformOrigin: "bottom" }} />
        <div style={{ padding: "10px 40px 12px 22px", background: "linear-gradient(90deg, rgba(8,17,28,0.72), rgba(8,17,28,0))", clipPath: `inset(0 ${100 - bar * 100}% 0 0)` }}>
          <div style={{ fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: big ? 54 : 40, color: E2.white, opacity: txt, textShadow: TEXT_SHADOW, whiteSpace: "nowrap" }}>{p.name}</div>
          {p.role ? (
            <div style={{ marginTop: 4, fontFamily: DATA_FONT, fontSize: big ? 30 : 30, color: E2.mist, opacity: txt, whiteSpace: "nowrap", textShadow: TEXT_SHADOW }}>{p.role}</div>
          ) : null}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Time tags on alpha (top-left): sourced times and hedges, stacked, each on its word.
// ---------------------------------------------------------------------------
export const timeTagsSchema = z.object({
  tags: z.array(z.object({ text: z.string(), small: z.string(), at: z.number().min(0), color: colorKey })).min(1).max(3),
  durationSeconds: z.number().min(2).max(20),
});
export type TimeTagsProps = z.infer<typeof timeTagsSchema>;

export const TimeTags: React.FC<TimeTagsProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const out = interpolate(frame, [durationInFrames - 0.5 * fps, durationInFrames - 1], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: SAFE.x + 60, top: SAFE.y + 30, opacity: out, display: "flex", flexDirection: "column", gap: 18 }}>
        {p.tags.map((t, i) => {
          const o = ramp(frame, fps, t.at, 0.5);
          return (
            <div key={i} style={{ display: "flex", alignItems: "baseline", gap: 16, opacity: o, translate: `${interpolate(o, [0, 1], [-12, 0])}px 0px`, padding: "8px 22px 10px 18px", borderLeft: `4px solid ${col(t.color)}`, background: "linear-gradient(90deg, rgba(8,17,28,0.7), rgba(8,17,28,0))" }}>
              <span style={{ fontFamily: DATA_FONT, fontWeight: 600, fontSize: TYPE.label, color: E2.white, fontVariantNumeric: "tabular-nums", textShadow: TEXT_SHADOW }}>{t.text}</span>
              {t.small ? <span style={{ fontFamily: DATA_FONT, fontSize: TYPE.small, color: E2.mist, textShadow: TEXT_SHADOW }}>{t.small}</span> : null}
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Altimeter: the summit-day instrument (top-right, alpha). A thin vertical scale with
// one orange tick. It steps between SOURCED values only (no ticking through numbers
// nobody recorded): the tick glides, the text cross-fades.
// ---------------------------------------------------------------------------
export const altimeterSchema = z.object({
  date: z.string(),
  steps: z.array(z.object({ at: z.number().min(0), time: z.string(), alt: z.number(), altText: z.string(), note: z.string() })).min(1).max(6),
  scaleFrom: z.number(),
  scaleTo: z.number(),
  durationSeconds: z.number().min(2).max(60),
});
export type AltimeterProps = z.infer<typeof altimeterSchema>;

export const Altimeter: React.FC<AltimeterProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const t = frame / fps;
  const o = interpolate(frame, [0, 0.5 * fps, durationInFrames - 0.5 * fps, durationInFrames - 1], [0, 1, 1, 0], clamp);
  let idx = 0;
  p.steps.forEach((s, i) => {
    if (t >= s.at) idx = i;
  });
  const cur = p.steps[idx];
  const prev = p.steps[Math.max(0, idx - 1)];
  const k = idx === 0 ? 1 : ramp(frame, fps, cur.at, 0.9);
  const alt = prev.alt + (cur.alt - prev.alt) * k;
  const H = 230;
  const y = H - ((alt - p.scaleFrom) / (p.scaleTo - p.scaleFrom)) * H;
  const swap = idx === 0 ? 1 : ramp(frame, fps, cur.at, 0.5);
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: o }}>
      <div style={{ position: "absolute", right: SAFE.x + 50, top: SAFE.y + 10, display: "flex", gap: 22, alignItems: "flex-start" }}>
        <div style={{ textAlign: "right", textShadow: TEXT_SHADOW }}>
          <div style={{ fontFamily: DATA_FONT, ...KICKER_STYLE, fontSize: 24, letterSpacing: 6, color: E2.mist }}>{p.date}</div>
          <div style={{ marginTop: 10, fontFamily: DATA_FONT, fontWeight: 600, fontSize: TYPE.label + 4, color: E2.white, fontVariantNumeric: "tabular-nums", opacity: swap }}>{cur.time}</div>
          <div style={{ marginTop: 2, fontFamily: DATA_FONT, fontWeight: 600, fontSize: TYPE.small + 4, color: E2.orange, fontVariantNumeric: "tabular-nums", opacity: swap }}>{cur.altText}</div>
          {cur.note ? <div style={{ marginTop: 6, fontFamily: DATA_FONT, fontSize: 26, color: E2.mist, opacity: swap }}>{cur.note}</div> : null}
        </div>
        <svg width={40} height={H + 20}>
          <line x1={20} y1={10} x2={20} y2={H + 10} stroke={E2.mist} strokeWidth={2} opacity={0.6} />
          {new Array(11).fill(0).map((_, i) => (
            <line key={i} x1={i % 5 === 0 ? 8 : 13} x2={20} y1={10 + (H * i) / 10} y2={10 + (H * i) / 10} stroke={E2.mist} strokeWidth={2} opacity={0.6} />
          ))}
          <line x1={4} x2={36} y1={10 + y} y2={10 + y} stroke={E2.orange} strokeWidth={4} />
        </svg>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Distant-speck overlay for the climax (row 67). Over the AI_SPECK plate: ONE small
// dark dot (3-4 px) that moves with the sliding snow for <= 2 s, then is gone.
// No blur, no tumble, no limbs, no impact. Plus the "Reconstruction" tag.
// `previewPlate` draws a stand-in face (preview renders only; off for the edit).
// ---------------------------------------------------------------------------
export const speckSchema = z.object({
  appearAt: z.number().min(0),
  visibleSeconds: z.number().min(0.3).max(2),
  from: z.tuple([z.number(), z.number()]),
  to: z.tuple([z.number(), z.number()]),
  sizePx: z.number().min(2).max(5),
  color: z.string(),
  reconstruction: z.boolean(),
  previewPlate: z.boolean(),
  durationSeconds: z.number().min(1).max(12),
});
export type SpeckProps = z.infer<typeof speckSchema>;

export const SpeckOverlay: React.FC<SpeckProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps - p.appearAt;
  const vis = t >= 0 && t <= p.visibleSeconds;
  const k = Math.max(0, Math.min(1, t / p.visibleSeconds));
  // Moves with the snow: slow start, steady slide.
  const e = k * k * 0.35 + k * 0.65;
  const x = p.from[0] + (p.to[0] - p.from[0]) * e;
  const y = p.from[1] + (p.to[1] - p.from[1]) * e;
  // Fades into the moving snow over its last 40 %.
  const o = vis ? interpolate(k, [0, 0.08, 0.6, 1], [0, 1, 0.85, 0], clamp) : 0;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {p.previewPlate ? <PreviewFace /> : null}
      <div style={{ position: "absolute", left: x - p.sizePx / 2, top: y - p.sizePx / 2, width: p.sizePx, height: p.sizePx, borderRadius: p.sizePx, backgroundColor: p.color, opacity: o }} />
      {p.reconstruction ? <ReconstructionTag /> : null}
    </AbsoluteFill>
  );
};

export const ReconstructionTag: React.FC = () => (
  <div style={{ position: "absolute", left: SAFE.x + 40, bottom: SAFE.y, display: "flex", alignItems: "center", gap: 16 }}>
    <div style={{ width: 28, height: 2, backgroundColor: E2.mist, opacity: 0.85 }} />
    <div style={{ fontFamily: DATA_FONT, fontSize: 26, letterSpacing: 0.6, color: E2.mist, textShadow: "0 1px 3px rgba(0,0,0,0.9), 0 0 18px rgba(6,10,18,0.85)" }}>Reconstruction</div>
  </div>
);

// Stand-in for the generated plate (previews only): a pale steep face with a gully.
const PreviewFace: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: "linear-gradient(180deg, #9FB3C6 0%, #D8E2EA 35%, #C3D0DC 70%, #8FA1B3 100%)" }}>
      <svg width={1920} height={1080}>
        <path d="M 860 140 C 900 380 940 560 1010 1080 L 1090 1080 C 1010 560 960 380 910 140 Z" fill="#B7C6D3" />
        {new Array(40).fill(0).map((_, i) => {
          const yy = (random(`s${i}`) * 900 + frame * (6 + random(`v${i}`) * 4)) % 940 + 140;
          const xx = 890 + (yy - 140) * 0.14 + (random(`x${i}`) - 0.5) * 50;
          return <circle key={i} cx={xx} cy={yy} r={3 + random(`r${i}`) * 4} fill="#F3F7FA" opacity={0.7} />;
        })}
      </svg>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Place label (alpha), with Devanagari: "मनास्लु · Manaslu" (row 19).
// ---------------------------------------------------------------------------
export const placeLabelSchema = z.object({ ne: z.string(), en: z.string(), durationSeconds: z.number().min(2).max(20) });
export const PlaceLabel: React.FC<z.infer<typeof placeLabelSchema>> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const o = ramp(frame, fps, 0.3, 0.8) * interpolate(frame, [durationInFrames - 0.6 * fps, durationInFrames - 1], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: SAFE.x + 60, bottom: SAFE.y + 40, opacity: o, textShadow: TEXT_SHADOW, display: "flex", alignItems: "baseline", gap: 22 }}>
        <span style={{ fontFamily: DEVANAGARI, fontWeight: 700, fontSize: 58, color: E2.white }}>{p.ne}</span>
        <span style={{ fontFamily: DATA_FONT, fontSize: 34, color: E2.mist }}>· {p.en}</span>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// News card (row 79): rebuilt text, not a screenshot and not the paper's masthead.
// ---------------------------------------------------------------------------
export const newsCardSchema = z.object({
  outlet: z.string(),
  stamp: z.string(),
  ne: z.string(),
  en: z.string(),
  enAt: z.number(),
  note: z.string(),
  second: z.string(),
  secondAt: z.number(),
  durationSeconds: z.number().min(2).max(30),
});
export const NewsCard: React.FC<z.infer<typeof newsCardSchema>> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const first = p.second ? 1 - ramp(frame, fps, p.secondAt - 0.3, 0.5) : 1;
  return (
    <Ep02Shell ground="mono">
      <div style={{ position: "absolute", left: 240, top: 250, right: 240 }}>
        <div style={{ display: "flex", gap: 24, alignItems: "baseline", opacity: ramp(frame, fps, 0.2, 0.6) }}>
          <span style={{ fontFamily: DISPLAY_FONT, fontStyle: "italic", fontSize: TYPE.label, color: E2.monoText }}>{p.outlet}</span>
          <span style={{ fontFamily: DATA_FONT, fontSize: TYPE.small, color: E2.monoDim, fontVariantNumeric: "tabular-nums" }}>{p.stamp}</span>
        </div>
        <div style={{ marginTop: 20, height: 2, backgroundColor: E2.monoDim, opacity: 0.5, width: 1440 * ramp(frame, fps, 0.3, 1) }} />
        <div style={{ opacity: first }}>
          <div style={{ marginTop: 70, fontFamily: DEVANAGARI, fontWeight: 700, fontSize: 92, color: E2.monoText, opacity: ramp(frame, fps, 0.8, 0.6) }}>{p.ne}</div>
          <div style={{ marginTop: 26, fontFamily: DISPLAY_FONT, fontSize: TYPE.display, color: E2.monoText, opacity: ramp(frame, fps, p.enAt, 0.6) }}>
            {"“"}{p.en}{"”"}
            <span style={{ fontFamily: DATA_FONT, fontSize: TYPE.small, color: E2.monoDim, marginLeft: 22 }}>{p.note}</span>
          </div>
        </div>
        <div style={{ position: "absolute", top: 160, fontFamily: DISPLAY_FONT, fontSize: TYPE.display - 8, lineHeight: 1.25, color: E2.monoText, opacity: p.second ? ramp(frame, fps, p.secondAt, 0.7) : 0, maxWidth: 1400 }}>
          {"“"}{p.second}{"”"}
          <span style={{ fontFamily: DATA_FONT, fontSize: TYPE.small, color: E2.monoDim, marginLeft: 22 }}>{p.note}</span>
        </div>
      </div>
    </Ep02Shell>
  );
};

// ---------------------------------------------------------------------------
// Three accounts side by side, none crossed out (row 89). Also the failure strip
// (row 15) and the "three signs" build (row 40) via `variant`.
// ---------------------------------------------------------------------------
export const columnsSchema = z.object({
  variant: z.enum(["accounts", "failures", "signs"]),
  ground,
  kicker: z.string(),
  items: z.array(z.object({ title: z.string(), sub: z.string(), at: z.number(), icon: z.enum(["none", "cloud", "rope", "flag", "peak"]) })).min(1).max(4),
  footer: z.string(),
  footerAt: z.number(),
  durationSeconds: z.number().min(2).max(30),
});
export type ColumnsProps = z.infer<typeof columnsSchema>;

export const Columns: React.FC<ColumnsProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const n = p.items.length;
  const w = 440;
  const gap = 70;
  const left = (1920 - (n * w + (n - 1) * gap)) / 2;
  const fail = p.variant === "failures";
  return (
    <Ep02Shell ground={p.ground} snow={p.ground === "ink"}>
      <div style={{ position: "absolute", left: 160, top: 110, fontFamily: DATA_FONT, ...KICKER_STYLE, color: E2.mist, opacity: ramp(frame, fps, 0.1, 0.6) }}>{p.kicker}</div>
      {p.items.map((it, i) => {
        const o = ramp(frame, fps, it.at, 0.7);
        return (
          <div key={i} style={{ position: "absolute", left: left + i * (w + gap), top: 330, width: w, opacity: o, translate: `0px ${interpolate(o, [0, 1], [24, 0])}px`, textAlign: "center" }}>
            <div style={{ height: 170, display: "flex", alignItems: "flex-end", justifyContent: "center" }}>
              <Icon kind={it.icon} color={p.variant === "signs" ? E2.orange : E2.ice} />
            </div>
            <div style={{ marginTop: 28, fontFamily: p.variant === "accounts" ? DISPLAY_ITALIC : DISPLAY_FONT, fontWeight: p.variant === "accounts" ? 400 : 700, fontSize: TYPE.label + 8, color: E2.white, lineHeight: 1.15, textShadow: TEXT_SHADOW }}>
              {p.variant === "accounts" ? `“${it.title}”` : it.title}
            </div>
            <div style={{ marginTop: 14, fontFamily: DATA_FONT, fontSize: TYPE.small + 2, color: fail ? E2.slate : E2.mist, letterSpacing: fail ? 4 : 0.4, textTransform: fail ? "uppercase" : "none" }}>{it.sub}</div>
          </div>
        );
      })}
      {p.footer ? (
        <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 170 }}>
          <div style={{ fontFamily: DISPLAY_FONT, fontStyle: "italic", fontSize: TYPE.label + 10, color: E2.white, opacity: ramp(frame, fps, p.footerAt, 0.7), textShadow: TEXT_SHADOW }}>{p.footer}</div>
        </AbsoluteFill>
      ) : null}
    </Ep02Shell>
  );
};

const Icon: React.FC<{ kind: ColumnsProps["items"][number]["icon"]; color: string }> = ({ kind, color }) => {
  const s = { fill: "none", stroke: color, strokeWidth: 5, strokeLinecap: "round" as const, strokeLinejoin: "round" as const };
  if (kind === "none") return null;
  return (
    <svg width={170} height={150} viewBox="0 0 170 150">
      {kind === "cloud" ? (
        <>
          <path d="M40 100 a26 26 0 0 1 6 -51 a34 34 0 0 1 64 -6 a26 26 0 0 1 22 57 Z" {...s} strokeDasharray="10 9" />
          <circle cx={128} cy={34} r={14} {...s} />
        </>
      ) : null}
      {kind === "rope" ? (
        <>
          <path d="M20 140 L85 20" {...s} />
          <path d="M150 140 L85 20" {...s} opacity={0.35} />
          <path d="M40 104 l12 6 M60 68 l12 6" {...s} />
        </>
      ) : null}
      {kind === "flag" ? (
        <>
          <path d="M20 140 L85 40 L150 140" {...s} opacity={0.4} />
          <path d="M85 40 L85 6 M85 8 L120 18 L85 28" {...s} />
        </>
      ) : null}
      {kind === "peak" ? <path d="M10 140 L70 40 L95 80 L115 55 L160 140" {...s} /> : null}
    </svg>
  );
};

// ---------------------------------------------------------------------------
// Memorial: names build one at a time and hold together (>= 3 s), over an optional
// still (Ken Burns, darkened). Then a quiet closing line.
// ---------------------------------------------------------------------------
export const memorialSchema = z.object({
  image: z.string(),
  names: z.array(z.string()).min(1).max(6),
  nameAt: z.array(z.number()),
  closing: z.string(),
  closingAt: z.number(),
  durationSeconds: z.number().min(3).max(40),
});
export const Memorial: React.FC<z.infer<typeof memorialSchema>> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const push = interpolate(frame, [0, durationInFrames], [1, 1.035]);
  return (
    <Ep02Shell ground="mono">
      {p.image ? (
        <AbsoluteFill style={{ scale: `${push}` }}>
          <Img src={staticFile(p.image)} style={{ width: "100%", height: "100%", objectFit: "cover", filter: "saturate(0.55) brightness(0.42)" }} />
        </AbsoluteFill>
      ) : null}
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(6,8,11,0.35), rgba(6,8,11,0.75))" }} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
        {p.names.map((n, i) => (
          <div key={n} style={{ fontFamily: DISPLAY_FONT, fontSize: TYPE.title - 8, color: E2.monoText, lineHeight: 1.45, opacity: ramp(frame, fps, p.nameAt[i] ?? i * 2, 1.0), textShadow: TEXT_SHADOW }}>
            {n}
          </div>
        ))}
        {p.closing ? (
          <div style={{ marginTop: 60, fontFamily: DATA_FONT, fontSize: TYPE.body, color: E2.monoDim, opacity: ramp(frame, fps, p.closingAt, 1.0), maxWidth: 1300, textAlign: "center", lineHeight: 1.4 }}>{p.closing}</div>
        ) : null}
      </AbsoluteFill>
    </Ep02Shell>
  );
};

// ---------------------------------------------------------------------------
// N of TOTAL dot field (row 93: 77 of 407). Dots appear as one field, then K light up.
// ---------------------------------------------------------------------------
export const dotsSchema = z.object({
  kicker: z.string(),
  total: z.number().int().min(1).max(1000),
  lit: z.number().int().min(0),
  figure: z.string(),
  restLabel: z.string(),
  litLabel: z.string(),
  fieldAt: z.number(),
  litAt: z.number(),
  durationSeconds: z.number().min(2).max(30),
});
export const DotsOfTotal: React.FC<z.infer<typeof dotsSchema>> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const cols = 37;
  const gap = 34;
  const rows = Math.ceil(p.total / cols);
  const left = (1920 - (cols - 1) * gap) / 2;
  const top = 400;
  // Deterministic scatter of the lit dots.
  const order = new Array(p.total).fill(0).map((_, i) => i).sort((a, b) => random(`d${a}`) - random(`d${b}`));
  const litSet = new Set(order.slice(0, p.lit));
  const field = ramp(frame, fps, p.fieldAt, 1.0);
  const lit = ramp(frame, fps, p.litAt, 1.2);
  return (
    <Ep02Shell ground="ink">
      <div style={{ position: "absolute", left: 160, top: 110, fontFamily: DATA_FONT, ...KICKER_STYLE, color: E2.mist }}>{p.kicker}</div>
      <div style={{ position: "absolute", left: left - 10, top: 190, display: "flex", alignItems: "baseline", gap: 26, textShadow: TEXT_SHADOW }}>
        <span style={{ fontFamily: DISPLAY_FONT, fontVariantNumeric: "lining-nums", fontWeight: 700, fontSize: TYPE.hero, color: E2.white, opacity: lit }}>{p.figure}</span>
        <span style={{ fontFamily: DATA_FONT, fontSize: TYPE.label, color: E2.mist, opacity: field }}>{p.restLabel}</span>
      </div>
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        {new Array(p.total).fill(0).map((_, i) => {
          const r = Math.floor(i / cols);
          const c = i % cols;
          const on = litSet.has(i);
          const a = field * interpolate(r, [0, rows], [1, 1]);
          return <circle key={i} cx={left + c * gap} cy={top + r * gap} r={on ? 8 + 2 * lit : 8} fill={on ? (lit > 0 ? E2.ice : E2.slate) : E2.slate} opacity={on ? a * (0.45 + 0.55 * lit) : a * 0.45} />;
        })}
      </svg>
      <div style={{ position: "absolute", left: left - 10, top: top + rows * gap + 30, display: "flex", alignItems: "center", gap: 16, opacity: lit, fontFamily: DATA_FONT, fontSize: TYPE.label, color: E2.ice }}>
        <div style={{ width: 20, height: 20, borderRadius: 10, backgroundColor: E2.ice }} />
        {p.litLabel}
      </div>
    </Ep02Shell>
  );
};

// ---------------------------------------------------------------------------
// Bars to scale (row 25 permits 171 -> 404, tag 407). Values count up; the tag
// extends the last bar with a thin dashed cap.
// ---------------------------------------------------------------------------
export const barsSchema = z.object({
  kicker: z.string(),
  bars: z.array(z.object({ label: z.string(), value: z.number(), display: z.string(), at: z.number(), accent: z.boolean() })).min(2).max(3),
  axisMax: z.number(),
  tag: z.string(),
  tagValue: z.number(),
  tagAt: z.number(),
  durationSeconds: z.number().min(2).max(30),
});
export const Bars: React.FC<z.infer<typeof barsSchema>> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const base = 860;
  const maxH = 540;
  const bw = 250;
  const gap = 260;
  const left = (1920 - (p.bars.length * bw + (p.bars.length - 1) * gap)) / 2;
  const tg = ramp(frame, fps, p.tagAt, 0.7);
  return (
    <Ep02Shell ground="ink">
      <div style={{ position: "absolute", left: 160, top: 110, fontFamily: DATA_FONT, ...KICKER_STYLE, color: E2.mist }}>{p.kicker}</div>
      <div style={{ position: "absolute", left: 260, right: 260, top: base, height: 2, backgroundColor: E2.slate }} />
      {p.bars.map((b, i) => {
        const g = ramp(frame, fps, b.at, 1.2);
        const h = (b.value / p.axisMax) * maxH * g;
        const x = left + i * (bw + gap);
        const last = i === p.bars.length - 1;
        const capH = last ? ((p.tagValue - b.value) / p.axisMax) * maxH : 0;
        return (
          <React.Fragment key={i}>
            <div style={{ position: "absolute", left: x, top: base - h, width: bw, height: h, backgroundColor: b.accent ? E2.ice : E2.glacier, borderRadius: "4px 4px 0 0" }} />
            {last ? <div style={{ position: "absolute", left: x, top: base - h - capH, width: bw, height: capH, border: `2px dashed ${E2.ice}`, borderBottom: "none", opacity: tg, boxSizing: "border-box" }} /> : null}
            <div style={{ position: "absolute", left: x, width: bw, top: base - h - 120, textAlign: "center", fontFamily: DISPLAY_FONT, fontVariantNumeric: "lining-nums", fontWeight: 700, fontSize: TYPE.title, color: E2.white, opacity: g, textShadow: TEXT_SHADOW }}>
              {Math.round(b.value * g).toLocaleString("en-US")}
            </div>
            <div style={{ position: "absolute", left: x - 40, width: bw + 80, top: base + 26, textAlign: "center", fontFamily: DATA_FONT, fontSize: TYPE.label - 4, color: E2.mist }}>{b.label}</div>
            {last ? (
              <div style={{ position: "absolute", left: x + bw + 30, top: base - h - capH - 26, fontFamily: DATA_FONT, fontSize: TYPE.small + 4, color: E2.ice, opacity: tg, whiteSpace: "nowrap" }}>{p.tag}</div>
            ) : null}
          </React.Fragment>
        );
      })}
    </Ep02Shell>
  );
};

// ---------------------------------------------------------------------------
// Day / year timeline (rows 24, 32 and the 22 vs 26 Sep card). Ticks along one axis,
// events stacked in lanes above/below, an optional span and a stamp.
// ---------------------------------------------------------------------------
export const timelineSchema = z.object({
  ground,
  kicker: z.string(),
  ticks: z.array(z.object({ label: z.string(), pos: z.number(), dim: z.boolean() })),
  events: z.array(z.object({ pos: z.number(), lane: z.number().int().min(-2).max(2), text: z.string(), at: z.number(), accent: z.boolean() })).max(5),
  span: z.object({ from: z.number(), to: z.number(), label: z.string(), at: z.number() }).nullable(),
  stamp: z.object({ text: z.string(), at: z.number() }).nullable(),
  durationSeconds: z.number().min(2).max(30),
});
export type TimelineProps = z.infer<typeof timelineSchema>;

export const Timeline: React.FC<TimelineProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const x0 = 240;
  const x1 = 1680;
  const y = 560;
  const X = (pos: number) => x0 + (x1 - x0) * pos;
  const axis = ramp(frame, fps, 0.2, 1.2);
  const mono = p.ground === "mono";
  const accent = mono ? E2.orange : E2.orange;
  return (
    <Ep02Shell ground={p.ground}>
      <div style={{ position: "absolute", left: 160, top: 110, fontFamily: DATA_FONT, ...KICKER_STYLE, color: E2.mist }}>{p.kicker}</div>
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        <line x1={x0 - 40} y1={y} x2={x0 - 40 + (x1 - x0 + 80) * axis} y2={y} stroke={E2.mist} strokeWidth={3} />
        {p.ticks.map((t, i) => (
          <line key={i} x1={X(t.pos)} x2={X(t.pos)} y1={y - 14} y2={y + 14} stroke={E2.mist} strokeWidth={3} opacity={axis * (t.dim ? 0.4 : 1)} />
        ))}
        {p.span ? (() => {
          const s = ramp(frame, fps, p.span.at, 1.4);
          return <rect x={X(p.span.from)} y={y - 7} width={(X(p.span.to) - X(p.span.from)) * s} height={14} fill={E2.ice} opacity={0.35} rx={7} />;
        })() : null}
        {p.events.map((e, i) => {
          const o = ramp(frame, fps, e.at, 0.6);
          const len = 70 + 110 * (Math.abs(e.lane) - 1);
          const dir = e.lane < 0 ? 1 : -1;
          return (
            <g key={i} opacity={o}>
              <line x1={X(e.pos)} x2={X(e.pos)} y1={y} y2={y + dir * len * o} stroke={e.accent ? accent : E2.ice} strokeWidth={3} />
              <circle cx={X(e.pos)} cy={y} r={11} fill={e.accent ? accent : E2.ice} />
            </g>
          );
        })}
      </svg>
      {p.ticks.map((t, i) => (
        <div key={i} style={{ position: "absolute", left: X(t.pos) - 150, width: 300, top: y + 34, textAlign: "center", fontFamily: DATA_FONT, fontWeight: 600, fontSize: TYPE.label - 4, color: mono ? E2.monoText : E2.white, opacity: axis * (t.dim ? 0.4 : 1) }}>{t.label}</div>
      ))}
      {p.events.map((e, i) => {
        const o = ramp(frame, fps, e.at, 0.6);
        const len = 70 + 110 * (Math.abs(e.lane) - 1);
        const below = e.lane < 0;
        return (
          <div key={i} style={{ position: "absolute", left: Math.min(1840 - 400, Math.max(80, X(e.pos) - 200)), width: 400, top: below ? y + len + 92 : y - len - 20, transform: below ? undefined : "translateY(-100%)", textAlign: "center", fontFamily: DATA_FONT, fontSize: TYPE.body, lineHeight: 1.25, color: e.accent ? accent : mono ? E2.monoText : E2.white, opacity: o, textShadow: TEXT_SHADOW }}>
            {e.text}
          </div>
        );
      })}
      {p.span ? (
        <div style={{ position: "absolute", left: X(p.span.from), width: X(p.span.to) - X(p.span.from), top: y - 90, textAlign: "center", fontFamily: DISPLAY_FONT, fontStyle: "italic", fontSize: TYPE.label + 4, color: E2.ice, opacity: ramp(frame, fps, p.span.at + 0.6, 0.8) }}>{p.span.label}</div>
      ) : null}
      {p.stamp ? (
        <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 150 }}>
          <div style={{ fontFamily: DATA_FONT, fontWeight: 700, fontSize: TYPE.label, color: E2.ink, backgroundColor: E2.orange, padding: "14px 30px", borderRadius: 6, opacity: ramp(frame, fps, p.stamp.at, 0.4), scale: `${interpolate(ramp(frame, fps, p.stamp.at, 0.4), [0, 1], [1.04, 1])}` }}>{p.stamp.text}</div>
        </AbsoluteFill>
      ) : null}
    </Ep02Shell>
  );
};

// ---------------------------------------------------------------------------
// Camp ladder (rows 33, 55, 88): the normal route as a climb of sourced camp heights
// (S2), drawn to altitude scale; a pause marker or notes at camps.
// ---------------------------------------------------------------------------
export const campsSchema = z.object({
  ground,
  kicker: z.string(),
  camps: z.array(z.object({ id: z.string(), label: z.string(), alt: z.number(), altText: z.string() })).min(2).max(7),
  drawAt: z.number(),
  marker: z.object({ between: z.tuple([z.string(), z.string()]), text: z.string(), at: z.number(), pulse: z.boolean() }).nullable(),
  notes: z.array(z.object({ camp: z.string(), text: z.string(), small: z.string(), at: z.number() })).max(2),
  durationSeconds: z.number().min(2).max(30),
});
export type CampsProps = z.infer<typeof campsSchema>;

export const CampLadder: React.FC<CampsProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const lo = 4500;
  const hi = 8300;
  const Y = (a: number) => 930 - ((a - lo) / (hi - lo)) * 720;
  const n = p.camps.length;
  const X = (i: number) => 300 + (i / (n - 1)) * 1200;
  const pts = p.camps.map((c, i) => [X(i), Y(c.alt)] as const);
  const draw = ramp(frame, fps, p.drawAt, 2.0);
  const d = pts.map((q, i) => `${i ? "L" : "M"} ${q[0]} ${q[1]}`).join(" ");
  const idx = (id: string) => p.camps.findIndex((c) => c.id === id);
  const m = p.marker;
  const mo = m ? ramp(frame, fps, m.at, 0.6) : 0;
  const pulse = m?.pulse ? 0.5 + 0.5 * Math.sin((frame / fps) * Math.PI * 0.9) : 0;
  let mx = 0;
  let my = 0;
  if (m) {
    const a = pts[idx(m.between[0])];
    const b = pts[idx(m.between[1])];
    mx = (a[0] + b[0]) / 2;
    my = (a[1] + b[1]) / 2;
  }
  return (
    <Ep02Shell ground={p.ground}>
      <div style={{ position: "absolute", left: 160, top: 110, fontFamily: DATA_FONT, ...KICKER_STYLE, color: E2.mist }}>{p.kicker}</div>
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        <path d={d} fill="none" stroke={E2.ice} strokeWidth={4} strokeDasharray="2400" strokeDashoffset={2400 * (1 - draw)} strokeLinejoin="round" />
        {pts.map((q, i) => (
          <g key={i} opacity={ramp(frame, fps, p.drawAt + (i / (n - 1)) * 1.8, 0.4)}>
            <path d={`M ${q[0] - 16} ${q[1]} L ${q[0]} ${q[1] - 22} L ${q[0] + 16} ${q[1]} Z`} fill={i === n - 1 ? E2.orange : E2.white} />
          </g>
        ))}
        {m ? (
          <g opacity={mo}>
            <circle cx={mx} cy={my} r={22 + 10 * pulse} fill="none" stroke={E2.orange} strokeWidth={3} opacity={0.5 + 0.4 * (1 - pulse)} />
            <circle cx={mx} cy={my} r={11} fill={E2.orange} />
          </g>
        ) : null}
      </svg>
      {p.camps.map((c, i) => (
        <div key={c.id} style={{ position: "absolute", left: pts[i][0] - 130, width: 260, top: pts[i][1] + 18, textAlign: "center", opacity: ramp(frame, fps, p.drawAt + (i / (n - 1)) * 1.8, 0.4), textShadow: TEXT_SHADOW }}>
          <div style={{ fontFamily: DATA_FONT, fontWeight: 700, fontSize: TYPE.small + 4, color: i === n - 1 ? E2.orange : E2.white }}>{c.label}</div>
          <div style={{ fontFamily: DATA_FONT, fontSize: TYPE.small, color: E2.mist, fontVariantNumeric: "tabular-nums" }}>{c.altText}</div>
        </div>
      ))}
      {m ? (
        <div style={{ position: "absolute", left: mx - 430, top: my - 70, width: 400, textAlign: "right", fontFamily: DISPLAY_FONT, fontStyle: "italic", fontSize: TYPE.label, color: E2.white, opacity: mo, textShadow: TEXT_SHADOW }}>{m.text}</div>
      ) : null}
      {p.notes.map((nt, i) => {
        const q = pts[idx(nt.camp)];
        return (
          <div key={i} style={{ position: "absolute", left: q[0] - 640, top: q[1] - 230, width: 560, textAlign: "right", opacity: ramp(frame, fps, nt.at, 0.6), textShadow: TEXT_SHADOW }}>
            <div style={{ fontFamily: DISPLAY_FONT, fontStyle: "italic", fontSize: TYPE.label - 2, color: E2.white, lineHeight: 1.15 }}>{nt.text}</div>
            {nt.small ? <div style={{ marginTop: 8, fontFamily: DATA_FONT, fontSize: TYPE.small, color: E2.mist }}>{nt.small}</div> : null}
          </div>
        );
      })}
    </Ep02Shell>
  );
};
