import React from "react";
import { AbsoluteFill, Audio, Freeze, Img, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { EpisodeFinishContext, Vignette } from "../brand/Atmosphere";
import { clamp, easeInOut, easeOut } from "../brand/theme";
import { Card04, Comment04, Quote04 } from "../Ep04/Cards04";
import { Lines05 } from "../Ep05/Cards05";
import { ITEMS05 } from "../Ep05/items05";
import { COMPONENTS05 } from "../Ep05/registry";
import { E5 } from "../Ep05/style";
import { MASTERS } from "../Ep05Edit/resolve";
import { ClipVideo } from "../Episode/shots";
import { GrainV } from "../Shorts/media";
import { fitSize, FONT } from "../ShortsEp02/cards";
import { CAP_W, V, Z } from "../ShortsEp02/layout";
import { ReconChip } from "../ShortsEp02/media";
import type { Ep05ShortTimeline, Grade05, Half05, Over05, Pic05 } from "./types";

// One vertical Short of episode 05. Unlike the Ep04 Shorts (windows of the long film's edit list), these are written
// as Shorts: shorts/build_shorts.py lays narration lines end to end and gives every line its own pictures, so the
// timeline is a flat list of pictures, overlays and word-timed captions. Pictures are the episode's cut masters, the
// creator's stills and a few Ep05 graphics, re-framed for 1080x1920.
// House rule kept from the film: amber is the wrong bolt only, so captions and bars use white and ice.

const W169 = 1920;
const H169 = 1080;
const COVER = V.H / H169; // 1.778
const FIT = V.W / W169; // 0.5625
const LOOP_S = 0.45;
const CAP_BOTTOM = 1490; // captions sit low, just above YouTube's title rows
const STILLS: Record<string, string> = {
  runwaySeat: "Gemini_Generated_Image_469c7885e6281789.jpeg",
  anklesClose: "Gemini_Generated_Image_7s7zyx7s7zyx7s7z.jpeg",
  overRunway: "Gemini_Generated_Image_993147e0a330df05.jpeg",
  palm: "Gemini_Generated_Image_9c51d1a96fde0450.jpeg",
  captainBack: "Gemini_Generated_Image_b5b62a49ffd35cf2.jpeg",
  holdWide: "Gemini_Generated_Image_byjv6byjv6byjv6b.jpeg",
  counter: "Gemini_Generated_Image_ee6e0c1a7dec86e9.jpeg",
  holdSide: "Gemini_Generated_Image_pkuysapkuysapkuy.jpeg",
  aerial: "CLIP01_still.jpg",
};
const PLATES: Record<string, { w: number; h: number }> = {
  ROOF_VERTICAL_HQ: { w: 1188, h: 2098 },
  CAPTAIN_INSIDE_HQ: { w: 1188, h: 2110 },
  ROOF: { w: 1188, h: 2112 },
  INSIDE: { w: 1188, h: 2112 },
};
const PHOTOS: Record<string, { file: string; w: number; h: number }> = {
  M01: { file: "stills/M01_aaib_bolt_heads.jpg", w: 883, h: 674 },
  M02: { file: "photos/M02.jpg", w: 3781, h: 2395 },
};
const GRADE: Record<Grade05, string | undefined> = {
  none: undefined,
  dim: "brightness(0.78) saturate(0.92)",
  dark: "brightness(0.4) saturate(0.75)",
  warm: "sepia(0.12) saturate(1.04) brightness(0.98)",
  cool: "saturate(0.82) hue-rotate(-6deg) brightness(0.93) contrast(1.04)",
};
// eslint-disable-next-line @typescript-eslint/no-explicit-any
const SHARED: Record<string, React.FC<any>> = { Quote04, Comment04, Card04, Lines05 };

const Stage: React.FC<{ scale: number; left: number; top: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ scale, left, top, children, style }) => (
  <div style={{ position: "absolute", left, top, width: W169, height: H169, transform: `scale(${scale})`, transformOrigin: "0 0", overflow: "hidden", ...style }}>{children}</div>
);

const Inner: React.FC<{ p: Pic05 }> = ({ p }) => {
  const { fps } = useVideoConfig();
  if ("clip" in p) {
    const m = MASTERS[p.clip];
    if (!m) throw new Error(`Ep05 Short: unknown master ${p.clip}`);
    // never run past the end of the master: slow the clip down instead of freezing on its last frame
    const rate = Math.min(p.rate ?? 1, Math.max(0.25, (m.seconds - (p.in ?? 0) - 0.1) / p.dur));
    return <ClipVideo src={staticFile(m.file)} trimBefore={Math.round((p.in ?? 0) * fps)} playbackRate={rate} />;
  }
  if ("still" in p) {
    const f = STILLS[p.still];
    if (!f) throw new Error(`Ep05 Short: unknown still ${p.still}`);
    return <Img src={staticFile(`episodes/05/flow/stills/${f}`)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />;
  }
  if ("comp" in p) {
    const it = ITEMS05[p.comp];
    if (!it) throw new Error(`Ep05 Short: unknown graphic ${p.comp}`);
    const C = COMPONENTS05[it.component] ?? SHARED[it.component];
    return (
      <AbsoluteFill style={{ backgroundColor: "#000" }}>
        {it.type === "overlay" ? <AbsoluteFill style={{ background: `radial-gradient(ellipse 85% 75% at 50% 42%, #1B2C44 0%, ${E5.navy} 45%, #04070C 100%)` }} /> : null}
        <Sequence from={-Math.round((p.offset ?? 0) * fps)} layout="none">
          <C {...it.props} {...(p.props ?? {})} durationSeconds={Math.max(it.seconds, p.dur + (p.offset ?? 0))} />
        </Sequence>
      </AbsoluteFill>
    );
  }
  return <AbsoluteFill style={{ backgroundColor: "#000" }} />;
};

// A plate or a real photo at a chosen crop; fills the width of its box.
const Cropped: React.FC<{ h: Half05; rate?: number }> = ({ h, rate = 1 }) => {
  const { fps } = useVideoConfig();
  const src = h.plate ? PLATES[h.plate] : h.photo ? PHOTOS[h.photo] : undefined;
  if (!src) throw new Error(`Ep05 Short: unknown plate or photo ${h.plate ?? h.photo}`);
  const k = V.W / h.crop[2];
  return (
    <div style={{ position: "absolute", left: -h.crop[0] * k, top: -h.crop[1] * k, width: src.w * k, height: src.h * k }}>
      {h.plate ? (
        <ClipVideo src={staticFile(`episodes/05/flow/cut/PLATE_${h.plate}.mp4`)} trimBefore={Math.round((h.in ?? 0) * fps)} playbackRate={rate} />
      ) : (
        <Img src={staticFile(`episodes/05/${PHOTOS[h.photo as string].file}`)} style={{ width: "100%", height: "100%" }} />
      )}
    </div>
  );
};

// Hand-held shake: a jolt at the cut that settles into a small tremble. Frame 0 sits still, so frame 1 stays sharp.
const useShake = (px: number): string => {
  const frame = useCurrentFrame();
  if (!px) return "0px 0px";
  const amp = px * (1 + 2.6 * Math.exp(-frame / 6)) * Math.min(1, frame / 2);
  const n = (a: number, b: number, c: number) => 0.55 * Math.sin(frame * a) + 0.3 * Math.sin(frame * b + 1.3) + 0.15 * Math.sin(frame * c + 2.1);
  return `${(amp * n(1.13, 2.31, 0.37)).toFixed(2)}px ${(amp * n(1.47, 2.73, 0.29)).toFixed(2)}px`;
};

const BoxView: React.FC<{ p: Pic05 }> = ({ p }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const shake = useShake(p.shake ?? 0);
  const push = p.push ?? [1.04, 1.1];
  const s = interpolate(frame, [0, durationInFrames], [push[0], push[1]], clamp) * (p.zoom ?? 1);
  if ("split" in p) {
    return (
      <AbsoluteFill style={{ backgroundColor: "#000" }}>
        {p.split.map((h, i) => (
          <div key={i} style={{ position: "absolute", left: 0, width: V.W, top: i ? p.at : 0, height: i ? V.H - p.at : p.at, overflow: "hidden" }}>
            <div style={{ position: "absolute", inset: 0, scale: String(s), translate: shake, transformOrigin: "50% 50%" }}>
              <Cropped h={h} />
            </div>
          </div>
        ))}
        <div style={{ position: "absolute", left: 0, width: V.W, top: p.at - 5, height: 10, backgroundColor: "#F4F7FA" }} />
      </AbsoluteFill>
    );
  }
  const h: Half05 = "plate" in p ? { plate: p.plate, in: p.in, crop: p.crop ?? [0, 0, PLATES[p.plate].w] } : "photo" in p ? { photo: p.photo, crop: p.crop ?? [0, 0, PHOTOS[p.photo].w] } : { crop: [0, 0, 1] };
  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#000" }}>
      <AbsoluteFill style={{ scale: String(s), translate: shake, transformOrigin: `${(p.x ?? 0.5) * 100}% 45%`, filter: GRADE[p.grade ?? "none"] }}>
        <Cropped h={h} rate={"plate" in p ? p.rate : 1} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// One picture, framed for the vertical frame, with a slow push around its focus.
const PicView: React.FC<{ p: Pic05 }> = ({ p }) => ("plate" in p || "photo" in p || "split" in p ? <BoxView p={p} /> : <FilmView p={p} />);

const FilmView: React.FC<{ p: Pic05 }> = ({ p }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const isComp = "comp" in p;
  const push = p.push ?? (isComp ? [1, 1] : "still" in p ? [1, 1.09] : [1, 1.05]);
  const s = interpolate(frame, [0, durationInFrames], [push[0], push[1]], clamp);
  const x = Math.min(1, Math.max(0, p.x ?? 0.5));
  const z = p.zoom ?? 1;
  const filter = GRADE[p.grade ?? "none"];
  const fit = (p.mode ?? "cover") === "fit";
  if (p.mode === "vert") {
    // a source that is already 9:16: fill the frame, no crop
    return (
      <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#000" }}>
        <AbsoluteFill style={{ scale: String(s * z), transformOrigin: `${x * 100}% 45%`, filter }}>
          <Inner p={p} />
        </AbsoluteFill>
      </AbsoluteFill>
    );
  }
  if (!fit) {
    const w = W169 * COVER * z;
    const left = -(w - V.W) * x;
    const top = -(V.H * z - V.H) / 2;
    return (
      <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#000" }}>
        <AbsoluteFill style={{ scale: String(s), transformOrigin: `${50}% 45%`, filter }}>
          <Stage scale={COVER * z} left={left} top={top}>
            <Inner p={p} />
          </Stage>
        </AbsoluteFill>
      </AbsoluteFill>
    );
  }
  const h = H169 * FIT * z;
  const w = W169 * FIT * z;
  const top = Math.round(Math.max(350, 860 - h / 2));
  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#05080D" }}>
      <Stage scale={COVER} left={-(W169 * COVER - V.W) * x} top={0} style={{ filter: "blur(30px) brightness(0.4) saturate(0.8)" }}>
        <Inner p={p} />
      </Stage>
      <div style={{ position: "absolute", left: 0, top, width: V.W, height: h, overflow: "hidden", boxShadow: "0 0 70px rgba(0,0,0,0.7)", filter }}>
        <div style={{ position: "absolute", inset: 0, scale: String(s), transformOrigin: "50% 50%" }}>
          <Stage scale={FIT * z} left={-(w - V.W) * x} top={0}>
            <Inner p={p} />
          </Stage>
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Scrims: React.FC<{ hit?: boolean }> = ({ hit }) => (
  <AbsoluteFill
    style={{
      pointerEvents: "none",
      background: hit ? "linear-gradient(180deg, rgba(4,7,12,0.42) 0px, rgba(4,7,12,0.12) 420px, rgba(4,7,12,0) 640px, rgba(4,7,12,0) 1180px, rgba(4,7,12,0.55) 1920px)" : `linear-gradient(180deg, rgba(4,7,12,0.72) 0px, rgba(4,7,12,0.45) ${Z.pinTop + Z.pinH + 40}px, rgba(4,7,12,0) 640px, rgba(4,7,12,0) 1000px, rgba(4,7,12,0.32) 1200px, rgba(4,7,12,0.5) 1340px, rgba(4,7,12,0.74) ${V.H}px)`,
    }}
  />
);

const SHADOW = "0 4px 22px rgba(0,0,0,0.85), 0 2px 4px rgba(0,0,0,0.9)";

// Overlays -------------------------------------------------------------------------------------------------------
const Big: React.FC<{ text: string }> = ({ text }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const inn = interpolate(frame, [0, 0.16 * fps], [0, 1], { ...clamp, easing: easeOut });
  const out = interpolate(frame, [durationInFrames - 0.2 * fps, durationInFrames], [1, 0], clamp);
  const size = Math.min(150, fitSize([text], 900, 840, 150, 2));
  return (
    <div style={{ position: "absolute", left: 0, width: V.W, top: 420, textAlign: "center", opacity: inn * out, scale: String(interpolate(inn, [0, 1], [1.14, 1])), transformOrigin: "50% 50%" }}>
      <span style={{ fontFamily: FONT, fontWeight: 900, fontSize: size, letterSpacing: 2, color: "#F4F7FA", textShadow: SHADOW, WebkitTextStroke: "2px rgba(4,7,12,0.55)", paintOrder: "stroke fill" }}>{text}</span>
    </div>
  );
};

const Count: React.FC<{ n: string; unit?: string }> = ({ n, unit }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const inn = interpolate(frame, [0, 0.14 * fps], [0, 1], { ...clamp, easing: easeOut });
  const out = interpolate(frame, [durationInFrames - 0.25 * fps, durationInFrames], [1, 0], clamp);
  return (
    <div style={{ position: "absolute", left: 0, width: V.W, top: 380, textAlign: "center", opacity: inn * out, scale: String(interpolate(inn, [0, 1], [1.25, 1])), transformOrigin: "50% 40%" }}>
      <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 420, lineHeight: 0.95, color: "#F4F7FA", textShadow: SHADOW, WebkitTextStroke: "4px rgba(4,7,12,0.5)", paintOrder: "stroke fill" }}>{n}</div>
      {unit ? <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 64, letterSpacing: 16, marginTop: 6, color: E5.ice, textShadow: SHADOW }}>{unit}</div> : null}
    </div>
  );
};

const TagLine: React.FC<{ text: string }> = ({ text }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const o = interpolate(frame, [0, 0.25 * fps, durationInFrames - 0.2 * fps, durationInFrames], [0, 1, 1, 0], clamp);
  return (
    <div style={{ position: "absolute", left: Z.left, top: Z.reconY + 62, opacity: o, display: "flex", alignItems: "center", gap: 12, padding: "8px 18px 10px 14px", borderRadius: 12, background: "rgba(6,10,18,0.9)", maxWidth: 960 }}>
      <div style={{ width: 12, height: 12, borderRadius: 6, backgroundColor: E5.ice }} />
      <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 30, letterSpacing: 1.5, color: "#DCE6F0" }}>{text}</div>
    </div>
  );
};

const Question: React.FC<{ q: string; options?: string[] }> = ({ q, options }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inn = interpolate(frame, [0, 0.3 * fps], [0, 1], { ...clamp, easing: easeOut });
  const opt = (k: number) => interpolate(frame, [(1.5 + k * 0.25) * fps, (1.8 + k * 0.25) * fps], [0, 1], { ...clamp, easing: easeOut });
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ backgroundColor: "rgba(3,6,11,0.5)", opacity: inn }} />
      <div style={{ position: "absolute", left: 70, width: 940, top: 560, textAlign: "center", opacity: inn, translate: `0px ${interpolate(inn, [0, 1], [24, 0])}px` }}>
        <div style={{ fontFamily: "'Playfair Display', Georgia, serif", fontWeight: 800, fontSize: 124, lineHeight: 1.08, color: "#F4F7FA", textShadow: SHADOW, textWrap: "balance" }}>{q}</div>
      </div>
      {options ? (
        <div style={{ position: "absolute", left: 90, width: 900, top: 980, display: "flex", flexDirection: "column", gap: 26 }}>
          {options.map((o, k) => (
            <div key={o} style={{ opacity: opt(k), translate: `0px ${interpolate(opt(k), [0, 1], [18, 0])}px`, borderRadius: 26, border: "3px solid rgba(220,230,240,0.75)", background: "rgba(6,10,18,0.72)", padding: "24px 0 28px", textAlign: "center", fontFamily: FONT, fontWeight: 800, fontSize: 56, letterSpacing: 4, color: "#F2F5F8" }}>
              {o}
            </div>
          ))}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};

// "Own hit" overlays ---------------------------------------------------------------------------------------------
const Title: React.FC<{ lines: string[]; y: number }> = ({ lines, y }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const s = interpolate(frame, [0, 0.18 * fps], [1.05, 1], { ...clamp, easing: easeOut });
  const out = interpolate(frame, [durationInFrames - 3, durationInFrames], [1, 0], clamp);
  return (
    <div style={{ position: "absolute", left: 0, width: V.W, top: y, textAlign: "center", opacity: out, scale: String(s), transformOrigin: "50% 50%" }}>
      {lines.map((l) => (
        <div key={l} style={{ fontFamily: FONT, fontWeight: 900, fontSize: Math.min(210, fitSize([l], 900, 910, 210, -2)), lineHeight: 0.98, letterSpacing: -2, whiteSpace: "nowrap", color: "#FFFFFF", WebkitTextStroke: "14px #05080D", paintOrder: "stroke fill", textShadow: "0 10px 34px rgba(0,0,0,0.75)" }}>
          {l}
        </div>
      ))}
    </div>
  );
};

const Stamp: React.FC<{ y?: number }> = ({ y = 420 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const k = interpolate(frame, [0, 0.13 * fps], [0, 1], { ...clamp, easing: easeOut });
  const row: React.CSSProperties = { fontFamily: FONT, fontWeight: 900, whiteSpace: "nowrap", color: "#FFFFFF", lineHeight: 1.06 };
  return (
    <div style={{ position: "absolute", left: 0, width: V.W, top: y, display: "flex", justifyContent: "center", opacity: k, scale: String(interpolate(k, [0, 1], [1.5, 1])), rotate: "-3deg" }}>
      <div style={{ background: "#C8102E", border: "8px solid #FFFFFF", borderRadius: 14, padding: "14px 40px 22px", textAlign: "center", boxShadow: "0 18px 50px rgba(0,0,0,0.6)" }}>
        <div style={{ ...row, fontSize: 142, letterSpacing: -1 }}>TRUE STORY</div>
        <div style={{ ...row, fontSize: 52, letterSpacing: 1 }}>BRITISH AIRWAYS FLIGHT 5390</div>
        <div style={{ ...row, fontSize: 52, letterSpacing: 5 }}>10 JUNE 1990</div>
      </div>
    </div>
  );
};

const RealLabel: React.FC<{ text: string; y?: number }> = ({ text, y = 205 }) => (
  <div style={{ position: "absolute", left: Z.left, top: y, display: "flex", alignItems: "center", gap: 16, padding: "7px 20px 9px 10px", borderRadius: 12, background: "rgba(244,247,250,0.96)", fontFamily: FONT, whiteSpace: "nowrap", color: "#0A121C" }}>
    <span style={{ background: "#0A121C", color: "#FFFFFF", borderRadius: 8, padding: "3px 14px 5px", fontWeight: 900, fontSize: 36 }}>REAL PHOTO</span>
    <span style={{ fontWeight: 700, fontSize: 31 }}>{text}</span>
  </div>
);

const EndLine: React.FC<{ text: string }> = ({ text }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const k = interpolate(frame, [0, 0.2 * fps], [0, 1], { ...clamp, easing: easeOut });
  return (
    <div style={{ position: "absolute", left: 0, width: V.W, top: 290, display: "flex", justifyContent: "center", opacity: k }}>
      <div style={{ borderRadius: 16, background: "rgba(244,247,250,0.96)", padding: "14px 34px 18px", fontFamily: FONT, fontWeight: 800, fontSize: 50, whiteSpace: "nowrap", color: "#0A121C" }}>{text}</div>
    </div>
  );
};

// The channel's end mark, same place in every Short: y 1236-1490, above YouTube's title rows (bottom 22 %) and left of
// its buttons. The arrow points down to the lower left, where YouTube shows the linked video. Captions move up over it.
const ENDMARK_TOP = 1236;
const EndMark: React.FC<{ sub: string }> = ({ sub }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const k = interpolate(t, [0, 0.25], [0, 1], { ...clamp, easing: easeOut });
  const bounce = Math.abs(Math.sin(t * Math.PI * 1.7)) * 16;
  const pulse = interpolate(t, [0.9, 1.08, 1.35], [1, 1.09, 1], clamp);
  return (
    <div style={{ position: "absolute", left: Z.left, width: CAP_W - 14, top: ENDMARK_TOP, opacity: k, translate: `0px ${interpolate(k, [0, 1], [36, 0])}px`, fontFamily: FONT, whiteSpace: "nowrap" }}>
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

// The report's own transcript wording on paper; the words between * * are the ones the narrator reads.
const Transcript: React.FC<{ text: string; who: string }> = ({ text, who }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const k = interpolate(frame, [0, 0.2 * fps], [0, 1], { ...clamp, easing: easeOut });
  return (
    <div style={{ position: "absolute", left: 64, width: 952, top: 440, opacity: k, translate: `0px ${interpolate(k, [0, 1], [40, 0])}px`, rotate: "-1deg", background: "#ECE6DA", borderRadius: 8, padding: "34px 44px 42px", boxShadow: "0 24px 70px rgba(0,0,0,0.7)", color: "#1D2733" }}>
      <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 42, letterSpacing: 1, whiteSpace: "nowrap" }}>OFFICIAL RADIO TRANSCRIPT</div>
      <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 32, marginTop: 6, paddingBottom: 18, borderBottom: "3px solid rgba(29,39,51,0.4)", opacity: 0.8, whiteSpace: "nowrap" }}>{who} · read by the narrator</div>
      <div style={{ fontFamily: "'Courier New', Courier, monospace", fontWeight: 700, fontSize: 56, lineHeight: 1.24, marginTop: 24 }}>
        {text.split("*").map((s, i) => (
          <span key={i} style={i % 2 ? { background: "rgba(143,195,232,0.75)" } : { opacity: 0.55 }}>{s}</span>
        ))}
      </div>
    </div>
  );
};

const OverView: React.FC<{ o: Over05 }> = ({ o }) => {
  if ("big" in o) return <Big text={o.big} />;
  if ("count" in o) return <Count n={o.count} unit={o.unit} />;
  if ("tag" in o) return <TagLine text={o.tag} />;
  if ("title" in o) return <Title lines={o.title} y={o.y} />;
  if ("stamp" in o) return <Stamp y={o.y} />;
  if ("real" in o) return <RealLabel text={o.real} y={o.y} />;
  if ("end" in o) return <EndLine text={o.end} />;
  if ("endmark" in o) return <EndMark sub={o.endmark} />;
  if ("transcript" in o) return <Transcript text={o.transcript} who={o.who} />;
  if ("question" in o) return <Question q={o.question} options={o.options} />;
  return null;
};

const picName = (p: Pic05) => ("clip" in p ? p.clip : "still" in p ? p.still : "comp" in p ? p.comp : "plate" in p ? p.plate : "photo" in p ? p.photo : "split" in p ? "split" : "black");

const Content: React.FC<{ tl: Ep05ShortTimeline }> = ({ tl }) => {
  const { fps } = useVideoConfig();
  const f = (s: number) => Math.round(s * fps);
  return (
    <AbsoluteFill>
      {tl.pics.map((p, i) => (
        <Sequence key={i} from={f(p.t0)} durationInFrames={Math.max(1, f(p.t0 + p.dur) - f(p.t0))} name={`pic ${i + 1} · ${picName(p)}`}>
          <PicView p={p} />
        </Sequence>
      ))}
      <Scrims hit={tl.hit} />
      <Vignette strength={0.3} force />
      <GrainV opacity={0.04} />
      {tl.recon.map(([a, b], i) => (
        <Sequence key={`r${i}`} from={f(a)} durationInFrames={Math.max(1, f(b) - f(a))} name="Reconstruction">
          <ReconChip top={tl.hit ? 205 : undefined} />
        </Sequence>
      ))}
      {tl.pics.map((p, i) =>
        "split" in p ? (
          <Sequence key={`s${i}`} from={f(p.t0)} durationInFrames={Math.max(1, f(p.t0 + p.dur) - f(p.t0))} name="Reconstruction (lower half)">
            <ReconChip top={p.at + 232} />
          </Sequence>
        ) : null,
      )}
    </AbsoluteFill>
  );
};

// Captions: the words already said are white, the ones to come are dimmed; the word being said is a little larger.
// A radio (transcript) line is italic ice with a bar at its side, so it never reads as ordinary narration.
const Captions: React.FC<{ tl: Ep05ShortTimeline; hide: [number, number][] }> = ({ tl, hide }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  if (hide.some(([a, b]) => t >= a && t < b)) return null;
  const g = tl.captions.find((x) => t >= x.s && t < x.e);
  if (!g) return null;
  const mark = tl.overs.find((o) => "endmark" in o);
  const capBottom = mark && g.s >= mark.t0 - 0.1 ? ENDMARK_TOP - 30 : CAP_BOTTOM; // above the end mark
  const pop = interpolate(t - g.s, [0, 0.09], [0, 1], { ...clamp, easing: easeOut });
  let cur = -1;
  g.words.forEach((w, i) => {
    if (t >= w.s - 0.03) cur = i;
  });
  const radio = !!g.radio;
  return (
    <div style={{ position: "absolute", left: Z.left, width: CAP_W, bottom: V.H - capBottom, display: "flex", justifyContent: "center", pointerEvents: "none" }}>
      <div
        style={{
          maxWidth: CAP_W,
          padding: "8px 28px 14px",
          borderRadius: 22,
          background: "rgba(0,0,0,0.74)",
          borderLeft: radio ? `8px solid ${E5.ice}` : undefined,
          textAlign: "center",
          textWrap: "balance",
          fontFamily: FONT,
          fontWeight: 900,
          fontSize: 86,
          lineHeight: 1.08,
          letterSpacing: -0.5,
          scale: String(interpolate(pop, [0, 1], [0.95, 1])),
          transformOrigin: "50% 100%",
          opacity: pop,
        }}
      >
        {g.words.map((w, i) => (
          <span
            key={i}
            style={{
              display: "inline-block",
              marginRight: i < g.words.length - 1 ? (tl.hit ? "0.27em" : "0.24em") : 0,
              color: radio || w.q ? "#CFE6F7" : "#F7F9FB",
              opacity: i <= cur ? 1 : 0.45,
              fontStyle: radio || w.q ? "italic" : "normal",
              scale: i === cur && !tl.hit ? "1.06" : "1",
            }}
          >
            {w.w}
          </span>
        ))}
      </div>
    </div>
  );
};

// Context + hook from frame 1; turns into the pointer to the Related video at endAt.
const PinnedBar: React.FC<{ tl: Ep05ShortTimeline; t: number }> = ({ tl, t }) => {
  const k = interpolate(t, [tl.pinned.endAt, tl.pinned.endAt + 0.35], [0, 1], { ...clamp, easing: easeInOut });
  const snap = interpolate(t, [0, 0.2], [0.92, 1], { ...clamp, easing: easeOut });
  const size = Math.min(56, fitSize([tl.pinned.text], 800, 900, 56));
  const sizeE = Math.min(50, fitSize([tl.pinned.endText], 800, 920, 50));
  const lit = k > 0.5;
  return (
    <div style={{ position: "absolute", left: 40, width: 1000, top: Z.pinTop, height: Z.pinH, scale: String(snap), transformOrigin: "50% 0%" }}>
      <div style={{ position: "absolute", inset: 0, borderRadius: 24, background: lit ? "rgba(226,236,246,0.97)" : "rgba(6,10,18,0.88)", border: `3px solid ${lit ? "rgba(4,6,10,0.35)" : "rgba(160,190,220,0.55)"}`, boxShadow: "0 10px 30px rgba(0,0,0,0.55)" }} />
      <div style={{ position: "absolute", left: 28, top: 12, fontFamily: FONT, fontWeight: 800, fontSize: 30, letterSpacing: 3, color: lit ? "rgba(8,17,28,0.72)" : E5.ice }}>{tl.context}</div>
      <div style={{ position: "absolute", left: 28, right: 28, top: 50, height: 62, display: "flex", alignItems: "center", fontFamily: FONT, fontWeight: 800, whiteSpace: "nowrap" }}>
        <span style={{ position: "absolute", fontSize: size, color: "#F2F5F8", opacity: 1 - k }}>{tl.pinned.text}</span>
        <span style={{ position: "absolute", fontSize: sizeE, color: "#0A121C", opacity: k }}>{tl.pinned.endText}</span>
      </div>
    </div>
  );
};

export type Ep05ShortProps = { timeline: Ep05ShortTimeline; mute?: boolean };

export const Ep05Short: React.FC<Ep05ShortProps> = ({ timeline: tl, mute = false }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const t = frame / fps;
  const f = (s: number) => Math.round(s * fps);
  const loopFrom = durationInFrames - Math.round(LOOP_S * fps);
  // the question card and the big numerals own the frame: no caption box under them
  const hide = tl.overs.filter((o) => "question" in o).map((o) => [o.t0, o.t0 + o.dur] as [number, number]);
  return (
    <EpisodeFinishContext.Provider value={{ embedded: true, clean: true }}>
      <AbsoluteFill style={{ backgroundColor: "#05080D" }}>
        <Content tl={tl} />
        {tl.overs.map((o, i) => (
          <Sequence key={`o${i}`} from={f(o.t0)} durationInFrames={Math.max(1, f(o.t0 + o.dur) - f(o.t0))} name="overlay">
            <OverView o={o} />
          </Sequence>
        ))}
        <Captions tl={tl} hide={hide} />
        {tl.hit ? null : <PinnedBar tl={tl} t={t} />}
        {tl.loop && frame >= loopFrom ? (
          <AbsoluteFill style={{ opacity: interpolate(frame, [loopFrom, durationInFrames], [0, 1], clamp) }}>
            <Freeze frame={0}>
              <Content tl={tl} />
            </Freeze>
            <PinnedBar tl={tl} t={0.3} />
          </AbsoluteFill>
        ) : null}
        {mute ? null : <Audio src={staticFile(tl.audio)} />}
      </AbsoluteFill>
    </EpisodeFinishContext.Provider>
  );
};
