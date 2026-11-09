import React from "react";
import { AbsoluteFill, CalculateMetadataFunction, Freeze, interpolate, random, Sequence, useCurrentFrame, useVideoConfig } from "remotion";
import { Vignette } from "../brand/Atmosphere";
import { clamp, easeInOut, easeOut } from "../brand/theme";
import { GrainV } from "../Shorts/media";
import { ShortsUiMock } from "../Shorts/UiMock";
import { CAPTION_HIDING, CardView, fitSize, FONT, stroke } from "./cards";
import { C, CAP_W, V, Z } from "./layout";
import { LayerView, ReconChip } from "./media";
import type { Ep02ShortTimeline } from "./types";

// One vertical Short of episode 02, driven by its timeline JSON
// (episodes/02-manaslu-2022/shorts/timelines/<slug>.json, built from shorts_spec.json).
// Layers, bottom to top: picture + "Reconstruction" + cards (the "content", which the
// flash-forward replays at other times) | scrims | captions | pinned question bar | loop dissolve.
// Picture only: the final mix is muxed in by shorts/mux_shorts.sh.

export type Ep02ShortProps = {
  timeline: Ep02ShortTimeline;
  showSafe?: boolean;
  uiPreview?: boolean;
  hideText?: boolean;
};

export const ep02ShortMetadata: CalculateMetadataFunction<Ep02ShortProps> = ({ props }) => ({
  durationInFrames: Math.ceil(props.timeline.duration * props.timeline.fps),
  fps: props.timeline.fps,
  width: V.W,
  height: V.H,
});

const LOOP_S = 0.45;

const Scrims: React.FC = () => (
  <AbsoluteFill
    style={{
      pointerEvents: "none",
      background: `linear-gradient(180deg, rgba(4,7,12,0.78) 0px, rgba(4,7,12,0.55) ${Z.pinTop + Z.pinH + 40}px, rgba(4,7,12,0.18) 620px, rgba(4,7,12,0) 760px, rgba(4,7,12,0) 960px, rgba(4,7,12,0.25) 1150px, rgba(4,7,12,0.5) ${Z.chipTop + 60}px, rgba(4,7,12,0.78) ${V.H}px)`,
    }}
  />
);

// The picture and every card at the current (or a frozen) frame.
const Content: React.FC<{ tl: Ep02ShortTimeline; hideText: boolean }> = ({ tl, hideText }) => {
  const { fps, durationInFrames } = useVideoConfig();
  const f = (s: number) => Math.round(s * fps);
  const span = (a: number, b: number) => ({ from: f(a), dur: Math.min(f(b), durationInFrames) - f(a) });
  return (
    <AbsoluteFill>
      {tl.visuals.map((v, i) => {
        const { from, dur } = span(v.start, v.end);
        return dur > 0 ? (
          <Sequence key={`v${i}`} from={from} durationInFrames={dur} name={`${v.kind} ${"clip" in v ? v.clip : "src" in v ? v.src.split("/").pop() : ""}`}>
            <LayerView l={v} />
          </Sequence>
        ) : null;
      })}
      <Scrims />
      <Vignette strength={0.35} force />
      <GrainV opacity={0.045} />
      {hideText
        ? null
        : tl.visuals.map((v, i) => {
            const { from, dur } = span(v.start, v.end);
            return dur > 0 && v.kind === "flow" ? (
              <Sequence key={`r${i}`} from={from} durationInFrames={dur} name="Reconstruction">
                <ReconChip />
              </Sequence>
            ) : null;
          })}
      {hideText
        ? null
        : tl.cards.map((c, i) => {
            const { from, dur } = span(c.start, c.end);
            return dur > 0 ? (
              <Sequence key={`c${i}`} from={from} durationInFrames={dur} name={`card ${c.kind}`}>
                <CardView c={c} />
              </Sequence>
            ) : null;
          })}
    </AbsoluteFill>
  );
};

// Word-by-word captions in the middle third (box bottom at y 1270), left of the button column.
// Placeholder captions (NEW lines not yet recorded) get a dashed outline in this draft.
const Captions: React.FC<{ tl: Ep02ShortTimeline; hide: [number, number][] }> = ({ tl, hide }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  if (hide.some(([a, b]) => t >= a && t < b)) return null;
  const g = tl.captions.find((x) => t >= x.s && t < x.e);
  if (!g) return null;
  const pop = interpolate(t - g.s, [0, 0.1], [0, 1], { ...clamp, easing: easeOut });
  let cur = -1;
  g.words.forEach((w, i) => {
    if (t >= w.s - 0.02) cur = i;
  });
  return (
    <div style={{ position: "absolute", left: Z.left, width: CAP_W, bottom: V.H - Z.capBottom, display: "flex", justifyContent: "center", pointerEvents: "none" }}>
      <div
        style={{
          maxWidth: CAP_W,
          padding: "8px 24px 12px",
          borderRadius: 22,
          background: "rgba(0,0,0,0.74)",
          border: g.new ? `3px dashed ${C.orangeSoft}` : "3px solid transparent",
          textAlign: "center",
          textWrap: "balance",
          fontFamily: FONT,
          fontWeight: 900,
          fontSize: 80,
          lineHeight: 1.08,
          letterSpacing: -0.5,
          color: C.white,
          scale: String(interpolate(pop, [0, 1], [0.96, 1])),
          transformOrigin: "50% 100%",
          opacity: pop,
        }}
      >
        {g.words.map((w, i) => (
          <span key={i} style={{ display: "inline-block", marginRight: i < g.words.length - 1 ? "0.24em" : 0, color: i === cur ? C.orangeSoft : C.white }}>
            {w.w}
          </span>
        ))}
      </div>
    </div>
  );
};

// The pinned question: from frame 1 to the end, below YouTube's top bar (11-17 % down).
// At endAt it turns into the pointer to the full video.
export const PinnedBar: React.FC<{ tl: Ep02ShortTimeline; t: number }> = ({ tl, t }) => {
  const k = interpolate(t, [tl.pinned.endAt, tl.pinned.endAt + 0.35], [0, 1], { ...clamp, easing: easeInOut });
  const snap = interpolate(t, [0, 0.2], [0.9, 1], { ...clamp, easing: easeOut });
  const q = tl.pinned.text;
  const eLines = tl.pinned.endText.split("\n"); // the Hindi end text runs on two lines
  const size = Math.min(54, fitSize([q], 800, 840, 54));
  const sizeE = Math.min(eLines.length > 1 ? 46 : 50, fitSize(eLines, 800, 900, 50));
  const extra = (eLines.length - 1) * sizeE * 1.12 * k;
  return (
    <div style={{ position: "absolute", left: 40, width: 1000, top: Z.pinTop, height: Z.pinH + extra, scale: String(snap), transformOrigin: "50% 0%" }}>
      <div
        style={{
          position: "absolute",
          inset: 0,
          borderRadius: 24,
          background: k > 0.5 ? "rgba(255,138,61,0.97)" : "rgba(6,10,18,0.9)",
          border: `3px solid ${k > 0.5 ? "rgba(4,6,10,0.4)" : "rgba(143,195,232,0.55)"}`,
          boxShadow: "0 10px 30px rgba(0,0,0,0.55)",
        }}
      />
      <div style={{ position: "absolute", left: 28, top: 12, fontFamily: FONT, fontWeight: 800, fontSize: 26, letterSpacing: 4, color: k > 0.5 ? "rgba(8,17,28,0.75)" : C.ice }}>{tl.context ?? "MANASLU · SEPT 2022"}</div>
      <div style={{ position: "absolute", left: 28, right: 28, top: 46, height: 64, display: "flex", alignItems: "center", fontFamily: FONT, fontWeight: 800, whiteSpace: "nowrap" }}>
        <span style={{ position: "absolute", fontSize: size, color: C.white, opacity: 1 - k }}>{q}</span>
      </div>
      <div style={{ position: "absolute", left: 28, right: 28, top: eLines.length > 1 ? 44 : 46, fontFamily: FONT, fontWeight: 800, whiteSpace: "nowrap", opacity: k, color: C.ink, fontSize: sizeE, lineHeight: 1.12, minHeight: 64, display: "flex", flexDirection: "column", justifyContent: "center" }}>
        {eLines.map((l, i) => (
          <span key={i}>{l}</span>
        ))}
      </div>
    </div>
  );
};

// Rendered at the top level, never inside a <Sequence>: a parent Sequence would clip the replayed
// content's own Sequences to its duration (and Freeze would add its start).
// 1-second flash-forward: a glimpse of the Short's last image, then a fast rewind back to here.
const FlashForward: React.FC<{ tl: Ep02ShortTimeline }> = ({ tl }) => {
  const { fps } = useVideoConfig();
  const ff = tl.ff!;
  const frame = useCurrentFrame() - Math.round(ff.at * fps);
  const u = frame / fps; // seconds into the flash-forward
  let at: number;
  if (u < ff.hold) at = ff.glimpse - (ff.hold - u) * 0.15;
  else {
    const p = interpolate(u, [ff.hold, ff.dur], [0, 1], clamp);
    at = ff.glimpse + (ff.at - ff.glimpse) * easeInOut(p);
  }
  const rewinding = u >= ff.hold;
  const flash = interpolate(u, [0, 0.07], [0.85, 0], clamp) + interpolate(u, [ff.hold - 0.03, ff.hold, ff.hold + 0.05], [0, 0.5, 0], clamp);
  const shift = rewinding ? 8 : 3;
  const streaks = Array.from({ length: rewinding ? 9 : 3 }, (_, i) => ({
    y: random(`fy${frame}-${i}`) * V.H,
    h: 3 + random(`fh${frame}-${i}`) * (rewinding ? 26 : 8),
    o: 0.25 + random(`fo${frame}-${i}`) * 0.4,
  }));
  return (
    <AbsoluteFill>
      <Freeze frame={Math.max(0, Math.round(at * fps))}>
        <AbsoluteFill style={{ filter: `url(#ffchroma) contrast(1.15) saturate(${rewinding ? 0.6 : 1.1})`, scale: String(rewinding ? 1.02 : 1.0 + u * 0.08) }}>
          <Content tl={tl} hideText={false} />
        </AbsoluteFill>
      </Freeze>
      <svg width={0} height={0} style={{ position: "absolute" }}>
        <filter id="ffchroma">
          <feColorMatrix in="SourceGraphic" type="matrix" values="1 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1 0" result="r" />
          <feOffset in="r" dx={shift} dy={0} result="r2" />
          <feColorMatrix in="SourceGraphic" type="matrix" values="0 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 1 0" result="gb" />
          <feOffset in="gb" dx={-shift} dy={0} result="gb2" />
          <feBlend in="r2" in2="gb2" mode="screen" />
        </filter>
      </svg>
      <AbsoluteFill style={{ background: "repeating-linear-gradient(180deg, rgba(0,0,0,0.22) 0px, rgba(0,0,0,0.22) 2px, rgba(0,0,0,0) 2px, rgba(0,0,0,0) 6px)" }} />
      {streaks.map((s, i) => (
        <div key={i} style={{ position: "absolute", left: 0, top: s.y, width: V.W, height: s.h, background: `rgba(220,235,250,${s.o})`, mixBlendMode: "screen" }} />
      ))}
      <AbsoluteFill style={{ backgroundColor: "#fff", opacity: flash }} />
      <div style={{ position: "absolute", right: 64, top: Z.pinTop + Z.pinH + 20, display: "flex", alignItems: "center", gap: 12, padding: "6px 18px 8px", borderRadius: 12, background: "rgba(6,10,18,0.85)", fontFamily: FONT, fontWeight: 900, fontSize: 40, color: C.white, letterSpacing: 2 }}>
        {rewinding ? "◀◀" : "▶▶"}
      </div>
    </AbsoluteFill>
  );
};

export const Ep02Short: React.FC<Ep02ShortProps> = ({ timeline: tl, showSafe = false, uiPreview = false, hideText = false }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const t = frame / fps;
  const f = (s: number) => Math.round(s * fps);
  const capHide: [number, number][] = [
    ...tl.cards.filter((c) => CAPTION_HIDING.has(c.kind)).map((c) => [c.start, c.end] as [number, number]),
    ...(tl.ff ? [[tl.ff.at, tl.ff.at + tl.ff.dur] as [number, number]] : []),
  ];
  return (
    <AbsoluteFill style={{ backgroundColor: C.ink }}>
      <Content tl={tl} hideText={hideText} />
      {tl.ff && frame >= f(tl.ff.at) && frame < f(tl.ff.at + tl.ff.dur) ? <FlashForward tl={tl} /> : null}
      {hideText ? null : <Captions tl={tl} hide={capHide} />}
      {hideText ? null : <PinnedBar tl={tl} t={t} />}
      {tl.loop && frame >= durationInFrames - f(LOOP_S) ? (
        <AbsoluteFill style={{ opacity: interpolate(frame, [durationInFrames - f(LOOP_S), durationInFrames], [0, 1], clamp) }}>
          <Freeze frame={0}>
            <Content tl={tl} hideText={hideText} />
          </Freeze>
          {hideText ? null : <PinnedBar tl={tl} t={0} />}
        </AbsoluteFill>
      ) : null}
      {uiPreview ? <ShortsUiMock title={tl.title ?? ""} /> : null}
      {showSafe ? <SafeGuides /> : null}
    </AbsoluteFill>
  );
};

const SafeGuides: React.FC = () => {
  const zone: React.CSSProperties = { position: "absolute", background: "rgba(229,83,75,0.22)", border: "2px dashed rgba(229,83,75,0.8)" };
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ ...zone, left: 0, top: 0, width: V.W, height: 190 }} />
      <div style={{ ...zone, left: 0, top: Z.bottom, width: V.W, height: V.H - Z.bottom }} />
      <div style={{ ...zone, left: Z.buttons, top: Z.buttonsFrom, width: V.W - Z.buttons, height: Z.bottom - Z.buttonsFrom }} />
      <div style={{ position: "absolute", left: 0, top: 640, width: V.W, height: 640, borderTop: "2px dashed rgba(127,183,230,0.7)", borderBottom: "2px dashed rgba(127,183,230,0.7)" }} />
    </AbsoluteFill>
  );
};

// Cover (1080x1920 still): the Short's opening picture, the pinned question and <= 4 big words.
export const Ep02ShortCover: React.FC<Ep02ShortProps> = ({ timeline: tl }) => {
  const cv: { visual: number; title: string; accent?: string; pill?: string } = tl.cover ?? { visual: 0, title: tl.pinned.text };
  const v = tl.visuals[cv.visual];
  const lines = cv.title.split("\n");
  const size = Math.min(200, fitSize(lines, 900, 960, 200, -4));
  const accents = cv.accent ? [cv.accent] : [];
  return (
    <AbsoluteFill style={{ backgroundColor: C.ink }}>
      <Freeze frame={8}>
        <LayerView l={v} />
      </Freeze>
      <Scrims />
      <Vignette strength={0.4} force />
      <PinnedBar tl={tl} t={0.5} />
      {v.kind === "flow" ? <ReconChip /> : null}
      <div style={{ position: "absolute", left: 40, width: 1000, top: 470, textAlign: "center" }}>
        {lines.map((l, i) => (
          <div key={i} style={{ fontFamily: FONT, fontWeight: 900, fontSize: size, lineHeight: 0.98, letterSpacing: -4, whiteSpace: "nowrap", ...stroke(size) }}>
            {accents.length && l.includes(accents[0]) ? (
              <>
                <span style={{ color: C.white }}>{l.slice(0, l.indexOf(accents[0]))}</span>
                <span style={{ color: C.orange }}>{accents[0]}</span>
                <span style={{ color: C.white }}>{l.slice(l.indexOf(accents[0]) + accents[0].length)}</span>
              </>
            ) : (
              <span style={{ color: C.white }}>{l}</span>
            )}
          </div>
        ))}
        {cv.pill ? (
          <div style={{ display: "inline-block", marginTop: 34, padding: "9px 24px 11px", borderRadius: 999, background: C.orange, boxShadow: "0 4px 14px rgba(0,0,0,0.5)", fontFamily: FONT, fontWeight: 900, fontSize: 40, letterSpacing: 2, color: C.ink, whiteSpace: "nowrap" }}>
            {cv.pill}
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};
