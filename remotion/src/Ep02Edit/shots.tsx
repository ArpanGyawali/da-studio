import React from "react";
import { AbsoluteFill, Img, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Spindrift } from "../brand/Atmosphere";
import { clamp } from "../brand/theme";
import { Ep02LowerThird } from "../Ep02/Cards";
import { END_SLOTS } from "../Extras/Extras";
import { ClipVideo, TimeRemap } from "../Episode/shots";
import { DISPLAY_FONT } from "../brand/theme";
import { E2, ramp, TYPE } from "../Ep02/style";
import { AiLook, ArchiveLook, MonoDrift, Placeholder, PlaceholderTag, RopeLine } from "./fx";
import { COMPONENTS02 } from "./registry";
import type { CompShot, EndScreenShot, FlowShot, KenBurns, MediaShot, PhotoShot, Underlay, WefShot } from "./types";

// ---------------------------------------------------------------------------
// Compositions (Ep02 cards, maps, diagrams), time-remapped like episode 01.
// ---------------------------------------------------------------------------
export const CompShotView02: React.FC<{ shot: CompShot }> = ({ shot }) => {
  const C = COMPONENTS02[shot.component];
  if (!C) throw new Error(`Unknown component ${shot.component} (${shot.id})`);
  const inner = (
    <TimeRemap offset={shot.offset} rate={shot.rate} compSeconds={shot.compSeconds}>
      <C {...shot.props} />
    </TimeRemap>
  );
  const card = shot.push ? <Push to={shot.push}>{inner}</Push> : inner;
  if (!shot.under) return card;
  return (
    <AbsoluteFill>
      <UnderlayView u={shot.under} grade={shot.under.grade ?? "night"} />
      {card}
    </AbsoluteFill>
  );
};

// A real still or clip under a card / placeholder: same grades and slow moves as the photos.
export const UnderlayView: React.FC<{ u: Underlay; grade: PhotoShot["grade"] }> = ({ u, grade }) => {
  if (!u.isVideo) {
    if (u.portrait) return <PortraitView src={u.file} kb={u.kb ?? { from: [1, 0, 0], to: [1.04, 0, 0] }} grade={grade} side={u.portrait} />;
    return <StillView src={u.file} kb={u.kb ?? { from: [1.04, 0, 0], to: [1.1, 0, -1] }} grade={grade} haze={u.haze} />;
  }
  return <GradedVideo src={u.file} rate={u.rate ?? 1} trim={0} grade={grade} />;
};

const GradedVideo: React.FC<{ src: string; rate: number; trim: number; grade?: PhotoShot["grade"] }> = ({ src, rate, trim, grade }) => {
  const { fps } = useVideoConfig();
  const g = grade ? GRADES[grade] : null;
  return (
    <AbsoluteFill style={{ backgroundColor: "#060A12", overflow: "hidden" }}>
      <AbsoluteFill style={{ filter: g ? g.filter : undefined }}>
        <ClipVideo src={staticFile(src)} muted trimBefore={Math.round(trim * fps)} playbackRate={rate} />
      </AbsoluteFill>
      {g ? <AbsoluteFill style={{ background: g.wash }} /> : null}
      {g && g.tintO ? <AbsoluteFill style={{ backgroundColor: g.tint, mixBlendMode: "color", opacity: g.tintO }} /> : null}
    </AbsoluteFill>
  );
};

const Push: React.FC<{ to: number; children: React.ReactNode }> = ({ to, children }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const k = interpolate(frame, [0, Math.max(1, durationInFrames - 1)], [0, 1], clamp);
  return <AbsoluteFill style={{ scale: String(1 + (to - 1) * (k * 0.7 + k * k * (3 - 2 * k) * 0.3)) }}>{children}</AbsoluteFill>;
};

// ---------------------------------------------------------------------------
// Ken Burns "with intent": eased scale + focal shift; the ease never stops dead on a cut.
// ---------------------------------------------------------------------------
const useKB = (kb: KenBurns | undefined) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  if (!kb) return { scale: 1, x: 0, y: 0, t: 0 };
  const t = interpolate(frame, [0, Math.max(1, durationInFrames - 1)], [0, 1], clamp);
  const e = t * t * (3 - 2 * t) * 0.35 + t * 0.65;
  return {
    scale: kb.from[0] + (kb.to[0] - kb.from[0]) * e,
    x: kb.from[1] + (kb.to[1] - kb.from[1]) * e,
    y: kb.from[2] + (kb.to[2] - kb.from[2]) * e,
    t: e,
  };
};

const GRADES: Record<PhotoShot["grade"], { filter: string; wash: string; tint: string; tintO: number }> = {
  // Ice: the episode's cold daylight (ink navy wash, lifted contrast).
  ice: {
    filter: "saturate(0.62) contrast(1.1) brightness(0.8)",
    wash: "linear-gradient(180deg, rgba(8,17,28,0.32) 0%, rgba(8,17,28,0.08) 45%, rgba(6,10,18,0.6) 100%)",
    tint: "#3E6A8E",
    tintO: 0.14,
  },
  night: {
    filter: "saturate(0.4) contrast(1.14) brightness(0.56)",
    wash: "linear-gradient(180deg, rgba(6,10,18,0.55) 0%, rgba(6,10,18,0.3) 50%, rgba(6,10,18,0.72) 100%)",
    tint: "#3E6A8E",
    tintO: 0.2,
  },
  dusk: {
    filter: "saturate(0.75) contrast(1.06) brightness(0.86)",
    wash: "linear-gradient(180deg, rgba(6,10,18,0.15) 0%, rgba(6,10,18,0.05) 50%, rgba(6,10,18,0.5) 100%)",
    tint: "#3E6A8E",
    tintO: 0.06,
  },
  // 26 September: near monochrome.
  mono: {
    filter: "grayscale(0.85) contrast(1.15) brightness(0.62)",
    wash: "linear-gradient(180deg, rgba(6,8,11,0.45) 0%, rgba(6,8,11,0.2) 50%, rgba(6,8,11,0.7) 100%)",
    tint: "#06080B",
    tintO: 0,
  },
  // The fall (7 Nov): real photographs drained to near-monochrome and dark, a little cold.
  fall: {
    filter: "grayscale(0.7) saturate(0.7) contrast(1.12) brightness(0.6)",
    wash: "linear-gradient(180deg, rgba(6,8,11,0.4) 0%, rgba(6,8,11,0.12) 45%, rgba(6,8,11,0.68) 100%)",
    tint: "#3E6A8E",
    tintO: 0.1,
  },
  // People photos (7 Nov): black and white, gentle.
  bw: {
    filter: "grayscale(1) contrast(1.08) brightness(0.92)",
    wash: "linear-gradient(180deg, rgba(6,8,11,0.18) 0%, rgba(6,8,11,0) 45%, rgba(6,8,11,0.45) 100%)",
    tint: "#06080B",
    tintO: 0,
  },
  warm: {
    filter: "saturate(0.85) contrast(1.05) brightness(0.88)",
    wash: "linear-gradient(180deg, rgba(20,12,6,0.1) 0%, rgba(6,10,18,0.05) 50%, rgba(6,10,18,0.5) 100%)",
    tint: "#FF8A3D",
    tintO: 0.04,
  },
};

// A still with an intentional move. `parallax` fakes depth on a single image: the lower
// (near) band is a second copy, feathered, that moves `parallax` % further than the far
// layer, so ridges in front slide past the peak behind. `haze` drifts cloud/spindrift
// in front. Keep shifts within (scale - 1) / 2 x 100 % so no edge shows.
export const StillView: React.FC<{
  src: string;
  kb: KenBurns;
  grade: PhotoShot["grade"];
  parallax?: number;
  haze?: number;
  inner?: React.ReactNode;
}> = ({ src, kb, grade, parallax = 0, haze = 0, inner }) => {
  const { scale, x, y, t } = useKB(kb);
  const frame = useCurrentFrame();
  const g = GRADES[grade];
  const img = (
    <Img src={staticFile(src)} style={{ width: "100%", height: "100%", objectFit: "cover", filter: g.filter }} />
  );
  const near = parallax ? parallax * (t - 0.5) : 0;
  return (
    <AbsoluteFill style={{ backgroundColor: "#060A12", overflow: "hidden" }}>
      <AbsoluteFill style={{ scale: String(scale), translate: `${x}% ${y}%` }}>
        {img}
        {inner}
      </AbsoluteFill>
      {parallax ? (
        <AbsoluteFill
          style={{
            scale: String(scale * (1 + Math.abs(parallax) / 100)),
            translate: `${x + near}% ${y + near * 0.25}%`,
            maskImage: "linear-gradient(180deg, rgba(0,0,0,0) 52%, rgba(0,0,0,1) 78%)",
            WebkitMaskImage: "linear-gradient(180deg, rgba(0,0,0,0) 52%, rgba(0,0,0,1) 78%)",
          }}
        >
          {img}
        </AbsoluteFill>
      ) : null}
      <AbsoluteFill style={{ background: g.wash }} />
      {g.tintO ? <AbsoluteFill style={{ backgroundColor: g.tint, mixBlendMode: "color", opacity: g.tintO }} /> : null}
      {haze ? (
        <>
          <AbsoluteFill
            style={{
              opacity: haze,
              background: `radial-gradient(ellipse 60% 30% at ${30 + ((frame * 0.06) % 60)}% 62%, rgba(220,232,242,0.22) 0%, rgba(0,0,0,0) 70%), radial-gradient(ellipse 50% 25% at ${80 - ((frame * 0.04) % 50)}% 40%, rgba(220,232,242,0.16) 0%, rgba(0,0,0,0) 70%)`,
            }}
          />
          <Spindrift count={30} opacity={0.25 * haze + 0.1} wind={0.8} />
        </>
      ) : null}
    </AbsoluteFill>
  );
};

// A people photo shown whole (low resolution or portrait-shaped): the sharp photo, contained, over its own
// blurred and darkened copy. "right" leaves the left of the frame for a fact card's text.
export const PortraitView: React.FC<{ src: string; kb: KenBurns; grade: PhotoShot["grade"]; side: "center" | "right" }> = ({ src, kb, grade, side }) => {
  const { scale, x, y } = useKB(kb);
  const g = GRADES[grade];
  const box: React.CSSProperties =
    side === "right"
      ? { position: "absolute", right: 170, top: 120, width: 660, height: 840 }
      : { position: "absolute", left: 360, right: 360, top: 90, bottom: 150 };
  return (
    <AbsoluteFill style={{ backgroundColor: "#05070A", overflow: "hidden" }}>
      <Img src={staticFile(src)} style={{ position: "absolute", inset: -60, width: "calc(100% + 120px)", height: "calc(100% + 120px)", objectFit: "cover", filter: "grayscale(1) blur(30px) brightness(0.32)" }} />
      <div style={{ ...box, display: "flex", alignItems: "center", justifyContent: "center" }}>
        <Img
          src={staticFile(src)}
          style={{ maxWidth: "100%", maxHeight: "100%", objectFit: "contain", filter: g.filter, scale: String(scale), translate: `${x * 0.3}% ${y * 0.3}%`, boxShadow: "0 18px 60px rgba(0,0,0,0.7)" }}
        />
      </div>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 75% at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.5) 100%)" }} />
    </AbsoluteFill>
  );
};

export const PhotoShotView02: React.FC<{ shot: PhotoShot }> = ({ shot }) => (
  <AbsoluteFill>
    <StillView
      src={shot.src}
      kb={shot.kb}
      grade={shot.grade}
      parallax={shot.parallax}
      haze={shot.haze}
      inner={shot.rope ? <RopeLine points={shot.rope.points} at={shot.rope.at} secs={shot.rope.secs} /> : null}
    />
  </AbsoluteFill>
);

// ---------------------------------------------------------------------------
// AI (Flow/Veo) clips: the file if it exists (episodes/02-manaslu-2022/flow/AI_CLIP_<ID>.mp4),
// else a placeholder card. A speed ramp plays consecutive segments at their own rates.
// ---------------------------------------------------------------------------
export const FlowShotView02: React.FC<{ shot: FlowShot; file: string | null }> = ({ shot, file }) => {
  const { fps, durationInFrames } = useVideoConfig();
  if (!file) {
    const ramp = shot.ramp ? ` · speed ramp ${shot.ramp.map((r) => `${r.rate}×`).join(" → ")}` : "";
    if (shot.bg) {
      return (
        <AbsoluteFill>
          <AiLook float={shot.float ?? 0}>
            <UnderlayView u={shot.bg} grade={shot.clip === "SPECK" ? "fall" : "ice"} />
          </AiLook>
          {shot.bgTag === false ? null : <PlaceholderTag kind="ai" tag={shot.clip} desc={`${shot.desc}${ramp}`} />}
        </AbsoluteFill>
      );
    }
    return <Placeholder kind="ai" tag={shot.clip} desc={`${shot.desc}${ramp}`} />;
  }
  const segs = shot.ramp && shot.ramp.length ? shot.ramp : [{ at: 0, rate: shot.rate }];
  let src = shot.trim;
  const parts = segs.map((s, i) => {
    const from = Math.round(s.at * fps);
    const to = i + 1 < segs.length ? Math.round(segs[i + 1].at * fps) : durationInFrames;
    const p = { from, dur: Math.max(1, to - from), trim: src, rate: s.rate };
    src += ((to - from) / fps) * s.rate;
    return p;
  });
  const g = shot.grade ? GRADES[shot.grade] : null;
  return (
    <AbsoluteFill style={{ backgroundColor: "#060A12", overflow: "hidden" }}>
      <AiLook float={shot.float ?? 0}>
        <AbsoluteFill style={{ transform: shot.zoom ? `scale(${shot.zoom})` : undefined, filter: g ? g.filter : undefined }}>
          {parts.map((p, i) => (
            <Sequence key={i} from={p.from} durationInFrames={p.dur} layout="none">
              <AbsoluteFill>
                <ClipVideo src={staticFile(file)} muted trimBefore={Math.round(p.trim * fps)} playbackRate={p.rate} />
              </AbsoluteFill>
            </Sequence>
          ))}
        </AbsoluteFill>
        {g ? <AbsoluteFill style={{ background: g.wash }} /> : null}
        {g && g.tintO ? <AbsoluteFill style={{ backgroundColor: g.tint, mixBlendMode: "color", opacity: g.tintO }} /> : null}
      </AiLook>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Her WEF talk (CC BY 3.0): black and white, subtle grain; the lower third once.
// ---------------------------------------------------------------------------
export const WefShotView: React.FC<{ shot: WefShot }> = ({ shot }) => {
  const { fps } = useVideoConfig();
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const push = shot.push ?? 1.03;
  const s = interpolate(frame, [0, Math.max(1, durationInFrames - 1)], [1, push], clamp);
  return (
    <AbsoluteFill>
      <ArchiveLook>
        <AbsoluteFill style={{ scale: String(s) }}>
          {shot.src.endsWith(".jpg") ? (
            <Img src={staticFile(shot.src)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
          ) : (
            <ClipVideo src={staticFile(shot.src)} muted trimBefore={Math.round(shot.trim * fps)} />
          )}
        </AbsoluteFill>
      </ArchiveLook>
      {shot.punch ? (
        <>
          <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(4,8,14,0) 55%, rgba(4,8,14,0.78) 100%)", opacity: ramp(frame, fps, (shot.punchAt ?? 0) - 0.2, 0.6) }} />
          <div style={{ position: "absolute", left: 0, right: 0, bottom: 150, textAlign: "center", fontFamily: DISPLAY_FONT, fontWeight: 900, fontSize: TYPE.display, color: E2.white, opacity: ramp(frame, fps, shot.punchAt ?? 0, 0.6), textShadow: "0 2px 10px rgba(0,0,0,0.85)" }}>
            {"\u201C"}
            {shot.punch}
            {"\u201D"}
          </div>
        </>
      ) : null}
      {shot.lowerThird ? (
        <Sequence from={Math.round(0.6 * fps)} layout="none">
          <Ep02LowerThird name={shot.lowerThird} role="" size="large" durationSeconds={(durationInFrames - 0.6 * fps) / fps} />
        </Sequence>
      ) : null}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Real media (being sourced) and creator footage (to film): the file when it exists,
// else a labelled placeholder.
// ---------------------------------------------------------------------------
export const MediaShotView: React.FC<{ shot: MediaShot; file: string | null }> = ({ shot, file }) => {
  const { fps } = useVideoConfig();
  if (!file) {
    if (shot.bg) {
      return (
        <AbsoluteFill>
          <UnderlayView u={shot.bg} grade="ice" />
          <PlaceholderTag kind={shot.source} tag={shot.key} desc={shot.desc} />
        </AbsoluteFill>
      );
    }
    return <Placeholder kind={shot.source} tag={shot.key} desc={shot.desc} />;
  }
  if (!shot.isVideo) {
    if (shot.portrait) return <PortraitView src={file} kb={shot.kb ?? { from: [1, 0, 0], to: [1.04, 0, 0] }} grade={shot.grade ?? "bw"} side={shot.portrait} />;
    return (
      <StillView src={file} kb={shot.kb ?? { from: [1.04, 0, 0], to: [1.1, 0, -1] }} grade={shot.grade ?? "ice"} parallax={shot.parallax} haze={shot.haze} />
    );
  }
  if (shot.grade) return <GradedVideo src={file} rate={shot.rate ?? 1} trim={shot.trim ?? 0} grade={shot.grade} />;
  return (
    <AbsoluteFill style={{ backgroundColor: "#060A12", overflow: "hidden" }}>
      <ClipVideo src={staticFile(file)} muted trimBefore={Math.round((shot.trim ?? 0) * fps)} playbackRate={shot.rate ?? 1} />
    </AbsoluteFill>
  );
};

export const BlackView: React.FC<{ variant?: "black" | "mono" | "snow" }> = ({ variant = "black" }) =>
  variant === "black" ? <AbsoluteFill style={{ backgroundColor: "#000" }} /> : <MonoDrift snow={variant === "snow"} />;

// ---------------------------------------------------------------------------
// End screen: the channel end screen, with the next episode (Trishuli, creator's own
// footage) in the right-hand slot: the clip if it exists, else a placeholder.
// ---------------------------------------------------------------------------
export const EndScreenView02: React.FC<{ shot: EndScreenShot; teaser: string | null }> = ({ shot, teaser }) => {
  const { fps } = useVideoConfig();
  const C = COMPONENTS02.EndScreen;
  const r = END_SLOTS.right;
  return (
    <AbsoluteFill>
      <C {...shot.props} />
      {shot.noTeaser ? null : <Sequence from={Math.round(shot.teaserFrom * fps)} durationInFrames={Math.round(shot.teaserSeconds * fps)} layout="none">
        <div style={{ position: "absolute", left: r.x, top: r.y, width: r.w, height: r.h, borderRadius: 8, overflow: "hidden" }}>
          {teaser ? (
            <ClipVideo src={staticFile(teaser)} muted />
          ) : shot.teaserBg ? (
            <AbsoluteFill>
              <ClipVideo src={staticFile(shot.teaserBg)} muted />
              {shot.teaserStandin ? null : <div style={{ position: "absolute", right: 14, top: 12, fontFamily: "Inter, sans-serif", color: "#FFB27A", fontSize: 18, letterSpacing: 4, textTransform: "uppercase", background: "rgba(8,12,18,0.7)", padding: "5px 10px", borderRadius: 3 }}>
                Creator footage to come · F9
              </div>}
            </AbsoluteFill>
          ) : (
            <AbsoluteFill style={{ background: "#120E0A", border: "1px dashed #FFB27A66", alignItems: "center", justifyContent: "center", textAlign: "center", padding: 30 }}>
              <div style={{ fontFamily: "Inter, sans-serif", color: "#FFB27A", fontSize: 24, letterSpacing: 6, textTransform: "uppercase" }}>Creator footage · F9</div>
              <div style={{ marginTop: 12, fontFamily: "Georgia, serif", fontStyle: "italic", color: "rgba(220,225,230,0.75)", fontSize: 30 }}>{shot.teaserDesc}</div>
            </AbsoluteFill>
          )}
        </div>
      </Sequence>}
    </AbsoluteFill>
  );
};
