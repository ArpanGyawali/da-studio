import React from "react";
import { AbsoluteFill, interpolate, random } from "remotion";
import { clamp, DATA_FONT, DISPLAY_FONT, MARGIN, SAFE } from "../brand/theme";
import { caps, Ground, HeadGlyph, useEdge, useT, type GroundKind } from "./kit";
import { E5, ease, easeInOut, ramp, reveal, span, TYPE } from "./style";

// ---------------------------------------------------------------------------
// Radio05: a transcript card. The words appear one at a time, in time with the narrator
// (who reads the official transcript on a radio filter; this is never the real tape).
// Each line: `at` + `seconds` spread the words evenly, or `words` gives every word's own
// time (seconds from the clip start), to be filled from the recorded narration.
// tone "reply" = the other station, in grey; `scatterAt` blows a line off the card (x15).
// layout "chip" = one short line, low in the frame, over the picture.
// ---------------------------------------------------------------------------
export type Radio05Props = {
  layout: "card" | "chip";
  ground: GroundKind;
  scrim: number;
  stamp: string;
  speaker: string;
  note: string; // small type, e.g. "Official radio transcript, 10 June 1990"
  lines: { text: string; at: number; seconds: number; words: number[] | null; tone: "main" | "reply"; scatterAt: number | null }[];
  waveFlatAt: number | null;
  push: [number, number];
  previewBacking?: boolean;
  durationSeconds: number;
};

const Wave: React.FC<{ flatAt: number | null; width: number; height: number }> = ({ flatAt, width, height }) => {
  const { frame, fps } = useT();
  const n = 64;
  const live = flatAt === null ? 1 : 1 - span(frame, fps, flatAt, flatAt + 0.9, ease);
  const env = 0.4 + 0.6 * Math.abs(Math.sin(frame / 7) * Math.sin(frame / 17 + 1));
  return (
    <div style={{ width, height, display: "flex", alignItems: "center", justifyContent: "space-between" }}>
      {new Array(n).fill(0).map((_, i) => {
        const c = 1 - Math.abs(i - n / 2) / (n / 2);
        const r = random(`w5-${i}-${Math.floor(frame / 2)}`);
        return <div key={i} style={{ width: 7, height: 5 + height * 0.9 * c * env * r * live, borderRadius: 4, backgroundColor: i % 9 === 0 ? E5.amber : E5.iceDim }} />;
      })}
    </div>
  );
};

export const Radio05: React.FC<Radio05Props> = (p) => {
  const { frame, fps, t, total } = useT();
  const edge = useEdge(0.3, 0.4);
  const chip = p.layout === "chip";
  const blink = Math.floor(frame / 8) % 2 === 0;
  const push = interpolate(frame, [0, total], p.push);
  const longest = Math.max(...p.lines.map((l) => l.text.length));
  const size = chip ? 64 : longest > 62 ? 62 : 74;
  const renderLine = (l: Radio05Props["lines"][number], li: number) => {
    const words = l.text.split(" ");
    const reply = l.tone === "reply";
    const sc = l.scatterAt === null ? 0 : interpolate(t, [l.scatterAt, l.scatterAt + 1.2], [0, 1], clamp);
    let ci = 0;
    return (
      <div
        key={li}
        style={{
          fontFamily: DISPLAY_FONT,
          fontVariantNumeric: "lining-nums",
          fontWeight: reply ? 400 : 700,
          fontSize: reply ? size * 0.72 : size,
          lineHeight: 1.2,
          color: reply ? E5.slate : E5.ice,
          marginTop: li === 0 ? 0 : reply ? 34 : 20,
          textAlign: chip ? "center" : "left",
          textShadow: "0 3px 10px rgba(0,0,0,0.9), 0 10px 44px rgba(0,0,0,0.6)",
        }}
      >
        {words.map((w, wi) => {
          const at = l.words && l.words[wi] !== undefined ? l.words[wi] : l.at + (l.seconds * wi) / words.length;
          const o = interpolate(t, [at, at + 0.14], [0, 1], clamp);
          const word = (
            <span key={wi} style={{ display: "inline-block", whiteSpace: "pre", opacity: o, translate: `0px ${(1 - o) * 6}px` }}>
              {sc > 0
                ? w.split("").map((ch, k) => {
                    const id = ci++;
                    const lag = random(`sc-${li}-${id}`) * 0.5;
                    const s = Math.max(0, Math.min(1, (sc - lag * 0.6) / (1 - lag * 0.6)));
                    const e = s * s;
                    return (
                      <span key={k} style={{ display: "inline-block", opacity: 1 - s, transform: `translate(${e * (500 + 700 * random(`sx-${li}-${id}`))}px, ${e * (random(`sy-${li}-${id}`) - 0.6) * 220}px) rotate(${e * (random(`sr-${li}-${id}`) - 0.5) * 140}deg)`, filter: s > 0.05 ? `blur(${(s * 5).toFixed(1)}px)` : undefined }}>
                        {ch}
                      </span>
                    );
                  })
                : w}
              {wi < words.length - 1 ? " " : ""}
            </span>
          );
          return word;
        })}
      </div>
    );
  };
  const head = (
    <div style={{ display: "flex", alignItems: "center", gap: 20 }}>
      <div style={{ width: 16, height: 16, borderRadius: 8, backgroundColor: E5.red, opacity: blink ? 1 : 0.25, boxShadow: `0 0 14px ${E5.red}` }} />
      {p.stamp ? <div style={caps(chip ? TYPE.small : 34, E5.amber, 6)}>{p.stamp}</div> : null}
      {p.speaker ? <div style={caps(chip ? TYPE.small : 34, E5.iceDim, 6)}>{p.stamp ? "· " : ""}{p.speaker}</div> : null}
    </div>
  );
  return (
    <Ground kind={p.ground} scrim={p.scrim} backing={p.previewBacking}>
      <AbsoluteFill style={{ opacity: edge, scale: String(push) }}>
        {chip ? (
          <div style={{ position: "absolute", left: 200, right: 200, bottom: SAFE.y + 90, display: "flex", flexDirection: "column", alignItems: "center", gap: 26 }}>
            {head}
            <div>{p.lines.map(renderLine)}</div>
          </div>
        ) : (
          <>
            <div style={{ position: "absolute", left: MARGIN, top: 150 }}>{head}</div>
            <div style={{ position: "absolute", left: MARGIN, top: 232, opacity: 0.6 }}>
              <Wave flatAt={p.waveFlatAt} width={1600} height={96} />
            </div>
            <div style={{ position: "absolute", left: MARGIN, right: MARGIN, top: 400 }}>{p.lines.map(renderLine)}</div>
          </>
        )}
        {p.note ? (
          <div style={{ position: "absolute", left: chip ? 0 : MARGIN, right: chip ? 0 : undefined, textAlign: chip ? "center" : "left", bottom: SAFE.y + (chip ? 30 : 40), fontFamily: DATA_FONT, fontSize: TYPE.small, letterSpacing: 0.5, color: E5.iceDim, opacity: 0.9 * ramp(frame, fps, 0.3, 0.6), textShadow: "0 1px 4px rgba(0,0,0,0.9)" }}>{p.note}</div>
        ) : null}
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// RG_SENTENCE: the warning as one line on a paper strip, under a black redaction bar.
// p03: the bar slides up and pulses once with the click. n15: the bar burns away to the
// storeman's words, "They're 8Ds in that windscreen" (Appendix F: "words to the effect").
// ---------------------------------------------------------------------------
export type SentenceProps = {
  text: string;
  slideAt: number;
  pulseAt: number | null;
  revealAt: number | null;
  revealSeconds: number;
  attribution: string;
  attributionAt: number;
  y: number;
  ground: GroundKind;
  scrim: number;
  push: [number, number];
  durationSeconds: number;
};

export const Strip: React.FC<{ text: string; slideAt: number; pulseAt: number | null; revealAt: number | null; revealSeconds: number; y: number }> = ({ text, slideAt, pulseAt, revealAt, revealSeconds, y }) => {
  const { frame, fps, t } = useT();
  const W = 1320;
  const H = 136;
  const inn = slideAt <= 0 ? 1 : ramp(frame, fps, slideAt, 0.6);
  const pulse = pulseAt === null ? 0 : Math.max(0, 1 - Math.abs(t - pulseAt - 0.08) / 0.34);
  const rev = revealAt === null ? 0 : span(frame, fps, revealAt, revealAt + revealSeconds, easeInOut);
  const barL = 46 + (W - 92) * rev;
  const words = text.split(" ");
  // The sentence is set once in real type; the redacted copy paints each WORD black, so it reads as a censored quote.
  const line = (redact: boolean): React.CSSProperties => ({ position: "absolute", left: 0, right: 0, top: 0, height: H, display: "flex", alignItems: "center", justifyContent: "center", gap: 14, fontFamily: DISPLAY_FONT, fontWeight: 700, fontSize: 56, color: E5.paperInk, letterSpacing: 0.5, whiteSpace: "nowrap", clipPath: redact ? `inset(0 0 0 ${barL}px)` : `inset(0 ${W - barL}px 0 0)` });
  const quote = (ch: string) => <span style={{ fontSize: 84, lineHeight: "56px", color: E5.paperInk, opacity: 0.55, transform: "translateY(14px)" }}>{ch}</span>;
  const said = pulseAt === null ? 0 : span(frame, fps, pulseAt, pulseAt + 0.7, ease);
  const BARS = 44;
  return (
    <div style={{ position: "absolute", left: 960 - W / 2, top: y, width: W, height: H, ...reveal(inn, 46, 6), scale: String(1 + 0.03 * pulse) }}>
      <div style={{ position: "absolute", left: 0, right: 0, top: -58, textAlign: "center", ...caps(30, E5.iceDim, 10), textShadow: "0 2px 8px rgba(0,0,0,0.9)" }}>The warning · one sentence</div>
      <div style={{ position: "absolute", inset: 0, background: `linear-gradient(180deg, #F1EBDB, ${E5.paper} 60%, #D6CDB6)`, boxShadow: `0 22px 60px rgba(0,0,0,0.65)${pulse > 0 ? `, 0 0 ${60 * pulse}px ${E5.amber}` : ""}`, borderRadius: 3 }} />
      <div style={line(false)}>
        {quote("“")}
        {words.map((w, i) => <span key={i} style={{ padding: "4px 3px" }}>{w}</span>)}
        {quote("”")}
      </div>
      {rev < 1 ? (
        <>
          <div style={line(true)}>
            {quote("“")}
            {words.map((w, i) => <span key={i} style={{ color: "transparent", backgroundColor: "#0A0B0D", borderRadius: 3, padding: "4px 3px" }}>{w}</span>)}
            {quote("”")}
          </div>
          {rev > 0 ? <div style={{ position: "absolute", left: barL - 10, width: 20, top: 16, bottom: 16, background: `radial-gradient(ellipse at center, #FFE2B0 0%, ${E5.amber} 40%, rgba(242,163,58,0) 75%)`, filter: "blur(2px)", opacity: 0.6 + 0.4 * random(`burn-${frame}`) }} /> : null}
        </>
      ) : null}
      {pulseAt !== null && said > 0 ? (
        // "Given. Once.": a voice passes under the sentence one time and goes flat.
        <div style={{ position: "absolute", left: 0, right: 0, top: H + 30, height: 44, display: "flex", alignItems: "center", justifyContent: "center", gap: 26 }}>
          <div style={{ display: "flex", alignItems: "center", gap: 4, height: 44 }}>
            {Array.from({ length: BARS }, (_, i) => {
              const x = i / (BARS - 1);
              const on = x <= said;
              const env = Math.sin(Math.PI * x) ** 0.7;
              const h = on ? 6 + 34 * env * (0.35 + 0.65 * random(`said-${i}`)) : 4;
              return <div key={i} style={{ width: 5, height: h, borderRadius: 3, backgroundColor: E5.ice, opacity: on ? 0.9 - 0.35 * Math.min(1, Math.max(0, (t - pulseAt - 1.0) / 0.8)) : 0.25 }} />;
            })}
          </div>
          <div style={{ ...caps(30, E5.ice, 8), opacity: span(frame, fps, pulseAt + 0.45, pulseAt + 0.9, ease), textShadow: "0 2px 8px rgba(0,0,0,0.9)" }}>Said once</div>
        </div>
      ) : null}
    </div>
  );
};

export const Sentence: React.FC<SentenceProps> = (p) => {
  const { frame, fps, total } = useT();
  const edge = useEdge(0.3, 0.45);
  const push = interpolate(frame, [0, total], p.push);
  return (
    <Ground kind={p.ground} scrim={p.scrim}>
      <AbsoluteFill style={{ opacity: edge, scale: String(push), transformOrigin: `960px ${p.y + 68}px` }}>
        <Strip text={p.text} slideAt={p.slideAt} pulseAt={p.pulseAt} revealAt={p.revealAt} revealSeconds={p.revealSeconds} y={p.y} />
        {p.attribution ? (
          <div style={{ position: "absolute", left: 0, right: 0, top: p.y + 166, textAlign: "center", fontFamily: DATA_FONT, fontSize: TYPE.small + 2, letterSpacing: 0.8, color: E5.iceDim, textShadow: "0 2px 8px rgba(0,0,0,0.9)", ...reveal(ramp(frame, fps, p.attributionAt, 0.6), 8, 4) }}>
            <span style={{ color: E5.amber }}>— </span>
            {p.attribution}
          </div>
        ) : null}
      </AbsoluteFill>
    </Ground>
  );
};

// ---------------------------------------------------------------------------
// Title05 (#16): the title lands; on "one warning" the redacted line slides up under it;
// it pulses once on "It was given" and the camera pushes slowly into the bar.
// ---------------------------------------------------------------------------
export type Title05Props = {
  kicker: string;
  title: string;
  subtitle: string;
  barAt: number;
  pulseAt: number;
  pushAt: number;
  barText: string;
  durationSeconds: number;
};

export const Title05: React.FC<Title05Props> = (p) => {
  const { frame, fps, total } = useT();
  const edge = useEdge(0.4, 0.5);
  const rule = ramp(frame, fps, 0.15, 0.9);
  const push = interpolate(frame, [p.pushAt * fps, total], [1, 1.22], { ...clamp, easing: easeInOut });
  const lift = span(frame, fps, p.barAt - 0.2, p.barAt + 0.6, ease);
  const words = p.title.split(" ");
  const barY = 700;
  return (
    <Ground kind="navy" grid={false}>
      <AbsoluteFill style={{ opacity: edge, scale: String(push), transformOrigin: `960px ${barY + 68}px` }}>
        <div style={{ position: "absolute", left: 0, right: 0, top: 250 - 70 * lift, textAlign: "center" }}>
          <div style={{ ...caps(30, E5.iceDim, 14), opacity: ramp(frame, fps, 0, 0.5) }}>{p.kicker}</div>
          <div style={{ display: "flex", alignItems: "center", justifyContent: "center", gap: 22, margin: "26px 0 26px" }}>
            <div style={{ height: 4, width: 220 * rule, backgroundColor: E5.amber }} />
            <svg width={44} height={44} style={{ opacity: rule }}>
              <HeadGlyph cx={22} cy={22} r={17} color={E5.amber} />
            </svg>
            <div style={{ height: 4, width: 220 * rule, backgroundColor: E5.amber }} />
          </div>
          <div style={{ fontFamily: DISPLAY_FONT, fontVariantNumeric: "lining-nums", fontWeight: 700, fontSize: 132, lineHeight: 1.04, color: E5.ice }}>
            {words.map((w, i) => (
              <span key={i} style={{ display: "inline-block", marginRight: i < words.length - 1 ? "0.25em" : 0, ...reveal(ramp(frame, fps, 0.2 + i * 0.1, 0.55), 36, 8) }}>
                {w}
              </span>
            ))}
          </div>
          <div style={{ ...caps(40, E5.iceDim, 10), fontWeight: 400, marginTop: 26, opacity: ramp(frame, fps, 0.6, 0.6) }}>{p.subtitle}</div>
        </div>
        <Strip text={p.barText} slideAt={p.barAt} pulseAt={p.pulseAt} revealAt={null} revealSeconds={1} y={barY} />
      </AbsoluteFill>
    </Ground>
  );
};
