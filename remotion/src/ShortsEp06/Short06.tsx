import React from "react";
import { AbsoluteFill, Audio, Composition, Img, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { EpisodeFinishContext, Vignette } from "../brand/Atmosphere";
import { clamp, easeOut } from "../brand/theme";
import { ClipVideo } from "../Episode/shots";
import { GrainV } from "../Shorts/media";
import { fitSize, FONT } from "../ShortsEp02/cards";
import { V, Z } from "../ShortsEp02/layout";
import s1 from "../../../episodes/06-air-florida-90/shorts/timelines/s1.json";
import s2 from "../../../episodes/06-air-florida-90/shorts/timelines/s2.json";
import s3 from "../../../episodes/06-air-florida-90/shorts/timelines/s3.json";
import s4 from "../../../episodes/06-air-florida-90/shorts/timelines/s4.json";
import s5 from "../../../episodes/06-air-florida-90/shorts/timelines/s5.json";

// Episode 06 Shorts (1080x1920, 30 fps). Timelines come from episodes/06-air-florida-90/shorts/build_shorts06.py.
// Zones, top to bottom: labels y 205-285, big words y 300-720, captions up to y 1490, end mark y 1236-1490 at the end.
// Text stays left of x 918 below y 860 (YouTube's buttons) and above y 1500 (its title rows).

type Pic = {
  t0: number;
  dur: number;
  clip?: string;
  photo?: string;
  w?: number;
  h?: number;
  in?: number;
  x?: number; // focus of the crop, 0 = left edge, 1 = right edge
  y?: number;
  zoom?: number;
  push?: number[];
  vert?: boolean; // the source is already 9:16
  real?: boolean; // 1982 film: the 4:3 picture inside a 16:9 clip, whole, over a blurred copy
  band?: number; // a tall band instead of the full height, for pictures that need more width
  tag?: string;
  wide?: boolean; // 1982 film or interview that fills its 16:9 clip: a tall band over a blurred copy
  plain?: boolean; // no colour correction
  dy?: number; // moves a band down
  flat?: string; // a plain colour
};
type Over = { t0: number; dur: number; title?: string[]; y?: number; stamp?: string[]; real?: string; src?: string; count?: string; unit?: string; big?: string; note?: string; end?: string; endmark?: string; who?: string; clock?: [number, number][] };
type Cap = { s: number; e: number; words: { w: string; s: number; e: number }[] };
export type Timeline06 = { id: string; fps: number; duration: number; pics: Pic[]; overs: Over[]; captions: Cap[]; audio: string };

const SHADOW = "0 4px 22px rgba(0,0,0,0.85), 0 2px 4px rgba(0,0,0,0.9)";
const WARM = "#FFB45E"; // the film's one warm colour: the light in the wreck, the ring
const f30 = (s: number) => Math.round(s * 30);

// Real film: the 4:3 picture sits at x 0.138-0.868 of the 16:9 clip (Ep06 plan, `edges`).
const REAL: [number, number] = [0.138, 0.868];

const Media: React.FC<{ p: Pic }> = ({ p }) =>
  p.photo ? <Img src={staticFile(`episodes/06/${p.photo}`)} style={{ width: "100%", height: "100%" }} /> : <ClipVideo src={staticFile(`episodes/06/${p.clip}`)} trimBefore={f30(p.in ?? 0)} />;

// a w x h source scaled by k, its focus point kept inside the box
const Box: React.FC<{ p: Pic; w: number; h: number; k: number; bw: number; bh: number; x: number; y: number; edges?: [number, number] }> = ({ p, w, h, k, bw, bh, x, y, edges = [0, 1] }) => (
  <div style={{ position: "absolute", width: w * k, height: h * k, left: Math.min(-w * k * edges[0], Math.max(bw - w * k * edges[1], bw / 2 - w * k * x)), top: Math.min(0, Math.max(bh - h * k, bh / 2 - h * k * y)) }}>
    <Media p={p} />
  </div>
);

const PicView: React.FC<{ p: Pic }> = ({ p }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const push = p.push ?? (p.vert ? [1, 1.03] : [1, 1.05]);
  const s = interpolate(frame, [0, durationInFrames], [push[0], push[1]], clamp);
  const x = p.x ?? 0.5;
  const y = p.y ?? 0.5;
  const [w, h] = p.vert ? [1080, 1920] : [p.w ?? 1920, p.h ?? 1080];
  const cover = Math.max(V.W / w, V.H / h) * (p.zoom ?? 1);
  if (p.flat) return <AbsoluteFill style={{ backgroundColor: p.flat }} />;
  if (p.real || p.band || p.wide) {
    const r = REAL[1] - REAL[0];
    const bh = p.real ? 835 : p.wide ? 960 : 1080 * 0.5625 * (p.band as number);
    const k = (bh / 1080) * (p.zoom ?? 1);
    const top = p.real ? 540 : p.wide ? 470 : 960 - bh / 2 - 20 + (p.dy ?? 0);
    const cx = p.real ? REAL[0] + r * x : x;
    return (
      <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#05080D" }}>
        <AbsoluteFill style={{ filter: "blur(34px) brightness(0.42) saturate(0.8)", scale: "1.12" }}>
          <Box p={p} w={w} h={h} k={cover * 1.05} bw={V.W} bh={V.H} x={cx} y={0.5} />
        </AbsoluteFill>
        <div style={{ position: "absolute", left: 0, top, width: V.W, height: bh, overflow: "hidden", boxShadow: "0 0 80px rgba(0,0,0,0.8)" }}>
          <AbsoluteFill style={{ scale: String(s), filter: p.real && !p.plain ? "saturate(0.72) hue-rotate(-14deg) contrast(1.06)" : undefined }}>
            <Box p={p} w={w} h={h} k={k} bw={V.W} bh={bh} x={cx} y={y} edges={p.real ? REAL : undefined} />
          </AbsoluteFill>
        </div>
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#05080D" }}>
      <AbsoluteFill style={{ scale: String(s), transformOrigin: "50% 45%" }}>
        <Box p={p} w={w} h={h} k={cover} bw={V.W} bh={V.H} x={x} y={y} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const Tag: React.FC<{ text: string }> = ({ text }) => (
  <div style={{ position: "absolute", left: Z.left, top: 205, display: "flex", alignItems: "center", gap: 12, padding: "6px 18px 8px 14px", borderRadius: 12, background: "rgba(6,10,18,0.82)", fontFamily: FONT, fontWeight: 700, fontSize: 32, color: "rgba(255,255,255,0.94)", whiteSpace: "nowrap" }}>
    <div style={{ width: 12, height: 12, borderRadius: 6, background: "#8FC3E8" }} />
    {text}
  </div>
);

const useIn = (s = 0.14) => {
  const frame = useCurrentFrame();
  return interpolate(frame, [0, s * 30], [0, 1], { ...clamp, easing: easeOut });
};

const heavy: React.CSSProperties = { fontFamily: FONT, fontWeight: 900, whiteSpace: "nowrap", color: "#FFFFFF", paintOrder: "stroke fill", textAlign: "center" };

const Title: React.FC<{ lines: string[]; y: number }> = ({ lines, y }) => (
  <div style={{ position: "absolute", left: 0, width: V.W, top: y }}>
    {lines.map((l) => (
      <div key={l} style={{ ...heavy, fontSize: Math.min(212, fitSize([l], 900, 930, 212, -2)), lineHeight: 0.98, letterSpacing: -2, WebkitTextStroke: "14px #05080D", textShadow: "0 10px 34px rgba(0,0,0,0.75)" }}>{l}</div>
    ))}
  </div>
);

const Stamp: React.FC<{ rows: string[]; y: number }> = ({ rows, y }) => {
  const k = useIn(0.13);
  return (
    <div style={{ position: "absolute", left: 0, width: V.W, top: y, display: "flex", justifyContent: "center", opacity: k, scale: String(interpolate(k, [0, 1], [1.5, 1])), rotate: "-3deg" }}>
      <div style={{ background: "#C8102E", border: "8px solid #FFFFFF", borderRadius: 14, padding: "14px 40px 24px", boxShadow: "0 18px 50px rgba(0,0,0,0.6)" }}>
        <div style={{ ...heavy, fontSize: 142, lineHeight: 1.06, letterSpacing: -1 }}>{rows[0]}</div>
        <div style={{ ...heavy, fontSize: 74, lineHeight: 1.06, letterSpacing: 2 }}>{rows[1]}</div>
      </div>
    </div>
  );
};

const Real: React.FC<{ text: string; src: string }> = ({ text, src }) => (
  <div style={{ position: "absolute", left: Z.left, top: 205, display: "flex", alignItems: "center", gap: 14, padding: "7px 18px 9px 9px", borderRadius: 12, background: "rgba(244,247,250,0.96)", fontFamily: FONT, whiteSpace: "nowrap", color: "#0A121C" }}>
    <span style={{ background: "#0A121C", color: "#FFFFFF", borderRadius: 8, padding: "3px 14px 5px", fontWeight: 900, fontSize: 34 }}>{text}</span>
    <span style={{ fontWeight: 700, fontSize: Math.min(31, fitSize([src], 700, 610, 31)) }}>{src}</span>
  </div>
);

const Count: React.FC<{ n: string; unit?: string }> = ({ n, unit }) => {
  const k = useIn();
  const wide = n.length > 2;
  return (
    <div style={{ position: "absolute", left: 0, width: V.W, top: 300, opacity: k, scale: String(interpolate(k, [0, 1], [1.25, 1])), transformOrigin: "50% 40%" }}>
      <div style={{ ...heavy, fontSize: wide ? 270 : 360, lineHeight: 0.95, WebkitTextStroke: "10px rgba(4,7,12,0.8)", textShadow: SHADOW }}>{n}</div>
      {unit ? <div style={{ ...heavy, fontWeight: 900, fontSize: 82, letterSpacing: 6, marginTop: 4, color: WARM, WebkitTextStroke: "8px rgba(4,7,12,0.8)", textShadow: SHADOW }}>{unit}</div> : null}
    </div>
  );
};

const Big: React.FC<{ text: string; y: number }> = ({ text, y }) => {
  const k = useIn();
  return (
    <div style={{ position: "absolute", left: 0, width: V.W, top: y, opacity: k, scale: String(interpolate(k, [0, 1], [1.2, 1])) }}>
      <div style={{ ...heavy, fontSize: Math.min(230, fitSize([text], 900, 930, 230, -2)), lineHeight: 1, letterSpacing: -2, WebkitTextStroke: "12px #05080D", textShadow: "0 10px 34px rgba(0,0,0,0.75)" }}>{text}</div>
    </div>
  );
};

// where the story rests on people's accounts, not the official report
const Note: React.FC<{ text: string }> = ({ text }) => (
  <div style={{ position: "absolute", left: Z.left, top: 268, padding: "5px 18px 8px", borderRadius: 12, background: "rgba(244,247,250,0.94)", fontFamily: FONT, fontWeight: 800, fontSize: 36, color: "#0A121C", whiteSpace: "nowrap" }}>{text}</div>
);

// the clock of Short 3: seconds to the impact, 0:59 down to 0:00
const Clock: React.FC<{ keys: [number, number][]; unit?: string; y: number }> = ({ keys, unit, y }) => {
  const t = useCurrentFrame() / 30;
  const v = Math.floor(keys.length > 1 ? interpolate(t, keys.map((k) => k[0]), keys.map((k) => k[1]), clamp) : keys[0][1]);
  return (
    <div style={{ position: "absolute", left: 0, width: V.W, top: y, display: "flex", flexDirection: "column", alignItems: "center" }}>
      <div style={{ ...heavy, fontVariantNumeric: "tabular-nums", fontSize: 270, lineHeight: 0.98, letterSpacing: -4, color: "#FF2B2B", padding: "0 44px 10px", borderRadius: 30, background: "rgba(5,8,13,0.86)", textShadow: "0 0 46px rgba(255,43,43,0.55)" }}>{`0:${String(v).padStart(2, "0")}`}</div>
      {unit ? <div style={{ ...heavy, fontSize: 104, lineHeight: 1.1, letterSpacing: -1, marginTop: 14, WebkitTextStroke: "11px #05080D", textShadow: SHADOW }}>{unit}</div> : null}
    </div>
  );
};

// who is speaking, for the lines of the cockpit transcript; sits above the caption
const Who: React.FC<{ text: string }> = ({ text }) => (
  <div style={{ position: "absolute", left: Z.left, width: 854, top: 1160, display: "flex", justifyContent: "center" }}>
    <div style={{ ...heavy, fontSize: 60, letterSpacing: 3, padding: "4px 34px 10px", borderRadius: 16, color: "#05080D", background: text === "CAPTAIN" ? "#8FC3E8" : WARM }}>{text}</div>
  </div>
);

const EndLine: React.FC<{ text: string }> = ({ text }) => {
  const k = useIn(0.2);
  return (
    <div style={{ position: "absolute", left: 60, width: 960, top: 290, display: "flex", justifyContent: "center", opacity: k }}>
      <div style={{ borderRadius: 16, background: "rgba(244,247,250,0.96)", padding: "12px 30px 16px", fontFamily: FONT, fontWeight: 800, fontSize: 44, lineHeight: 1.15, textAlign: "center", textWrap: "balance", color: "#0A121C" }}>{text}</div>
    </div>
  );
};

const ENDMARK_TOP = 1236;
const EndMark: React.FC<{ sub: string }> = ({ sub }) => {
  const t = useCurrentFrame() / 30;
  const k = interpolate(t, [0, 0.25], [0, 1], { ...clamp, easing: easeOut });
  const bounce = Math.abs(Math.sin(t * Math.PI * 1.7)) * 16;
  const pulse = interpolate(t, [0.9, 1.08, 1.35], [1, 1.09, 1], clamp);
  return (
    <div style={{ position: "absolute", left: Z.left, width: 840, top: ENDMARK_TOP, opacity: k, translate: `0px ${interpolate(k, [0, 1], [36, 0])}px`, fontFamily: FONT, whiteSpace: "nowrap" }}>
      <div style={{ height: 144, borderRadius: 22, background: "#F4F7FA", boxShadow: "0 14px 40px rgba(0,0,0,0.6)", display: "flex", flexDirection: "column", justifyContent: "center", alignItems: "center", color: "#0A121C" }}>
        <div style={{ fontWeight: 900, fontSize: 68, lineHeight: 1.05, letterSpacing: -1 }}>WATCH THE FULL FILM</div>
        <div style={{ fontWeight: 700, fontSize: 36, lineHeight: 1.2 }}>{sub}</div>
      </div>
      <div style={{ position: "absolute", left: 0, top: 156, width: "100%", height: 98, display: "flex", alignItems: "center", gap: 34 }}>
        <svg width={104} height={98} viewBox="0 0 104 98" style={{ marginLeft: 40, overflow: "visible", filter: "drop-shadow(0 4px 10px rgba(0,0,0,0.8))" }}>
          <path d="M36 0H68V36H96L52 80L8 36H36Z" transform={`translate(0 ${bounce})`} fill="#FFFFFF" stroke="#05080D" strokeWidth={5} strokeLinejoin="round" />
        </svg>
        <div style={{ height: 92, borderRadius: 46, background: "#E3141E", color: "#FFFFFF", padding: "0 54px", display: "flex", alignItems: "center", fontWeight: 900, fontSize: 56, letterSpacing: 1, scale: String(pulse), boxShadow: "0 10px 30px rgba(0,0,0,0.55)" }}>SUBSCRIBE</div>
      </div>
    </div>
  );
};

const OverView: React.FC<{ o: Over }> = ({ o }) => (
  <>
    {o.title ? <Title lines={o.title} y={o.y ?? 300} /> : null}
    {o.stamp ? <Stamp rows={o.stamp} y={o.y ?? 380} /> : null}
    {o.real ? <Real text={o.real} src={o.src ?? ""} /> : null}
    {o.count ? <Count n={o.count} unit={o.unit} /> : null}
    {o.big ? <Big text={o.big} y={o.y ?? 330} /> : null}
    {o.clock ? <Clock keys={o.clock} unit={o.unit} y={o.y ?? 300} /> : null}
    {o.who ? <Who text={o.who} /> : null}
    {o.note ? <Note text={o.note} /> : null}
    {o.end ? <EndLine text={o.end} /> : null}
    {o.endmark ? <EndMark sub={o.endmark} /> : null}
  </>
);

// said words are white, the ones to come are dimmed
const Captions: React.FC<{ tl: Timeline06 }> = ({ tl }) => {
  const t = useCurrentFrame() / 30;
  const g = tl.captions.find((x) => t >= x.s && t < x.e);
  if (!g) return null;
  const mark = tl.overs.find((o) => o.endmark);
  const bottom = mark && t >= mark.t0 ? ENDMARK_TOP - 30 : 1490;
  const pop = interpolate(t - g.s, [0, 0.09], [g.s <= 0 ? 1 : 0, 1], { ...clamp, easing: easeOut });
  return (
    <div style={{ position: "absolute", left: Z.left, width: 854, bottom: V.H - bottom, display: "flex", justifyContent: "center" }}>
      <div style={{ padding: "8px 28px 14px", borderRadius: 22, background: "rgba(0,0,0,0.74)", textAlign: "center", textWrap: "balance", fontFamily: FONT, fontWeight: 900, fontSize: 86, lineHeight: 1.08, letterSpacing: -0.5, color: "#F7F9FB", scale: String(interpolate(pop, [0, 1], [0.95, 1])), transformOrigin: "50% 100%", opacity: pop }}>
        {g.words.map((w, i) => (
          <span key={i} style={{ display: "inline-block", marginRight: i < g.words.length - 1 ? "0.27em" : 0, opacity: t >= w.s - 0.03 ? 1 : 0.45 }}>{w.w}</span>
        ))}
      </div>
    </div>
  );
};

const Span: React.FC<{ t0: number; dur: number; children: React.ReactNode }> = ({ t0, dur, children }) => (
  <Sequence from={f30(t0)} durationInFrames={Math.max(1, f30(t0 + dur) - f30(t0))}>{children}</Sequence>
);

export const Short06: React.FC<{ timeline: Timeline06 }> = ({ timeline: tl }) => (
  <EpisodeFinishContext.Provider value={{ embedded: true, clean: true }}>
    <AbsoluteFill style={{ backgroundColor: "#05080D" }}>
      {tl.pics.map((p, i) => (
        <Span key={i} t0={p.t0} dur={p.dur}><PicView p={p} /></Span>
      ))}
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(4,7,12,0.45) 0px, rgba(4,7,12,0.12) 420px, rgba(4,7,12,0) 640px, rgba(4,7,12,0) 1180px, rgba(4,7,12,0.5) 1920px)" }} />
      <Vignette strength={0.3} force />
      <GrainV opacity={0.04} />
      {tl.pics.map((p, i) => (p.tag ? <Span key={`t${i}`} t0={p.t0} dur={p.dur}><Tag text={p.tag} /></Span> : null))}
      {tl.overs.map((o, i) => (
        <Span key={`o${i}`} t0={o.t0} dur={o.dur}><OverView o={o} /></Span>
      ))}
      <Captions tl={tl} />
      <Audio src={staticFile(tl.audio)} />
    </AbsoluteFill>
  </EpisodeFinishContext.Provider>
);

const SHORTS = [s1, s2, s3, s4, s5] as unknown as Timeline06[];

export const ShortsEp06: React.FC = () => (
  <>
    {SHORTS.map((t) => (
      <Composition key={t.id} id={t.id} component={Short06} width={V.W} height={V.H} fps={30} durationInFrames={Math.round(t.duration * 30)} defaultProps={{ timeline: t }} />
    ))}
  </>
);
