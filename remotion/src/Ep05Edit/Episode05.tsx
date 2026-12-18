import React from "react";
import { AbsoluteFill, Audio, CalculateMetadataFunction, Freeze, Img, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { z } from "zod";
import { EpisodeFinishContext, Grain, Vignette } from "../brand/Atmosphere";
import { Card04, Comment04, Quote04 } from "../Ep04/Cards04";
import { Lines05 } from "../Ep05/Cards05";
import { ITEMS05 } from "../Ep05/items05";
import { E5 } from "../Ep05/style";
import { COMPONENTS05 } from "../Ep05/registry";
import { ClipVideo, TimeRemap } from "../Episode/shots";
import { EndScreen, SubscribeTag } from "../Extras/Extras";
import { PHOTO_KEYS, PLAN05 } from "./plan05";
import { type Cut05, END_SCREEN, FPS, type Grade, type KB, MASTERS, parseTimeline, resolveCut, type Shot } from "./resolve";

// Episode 05 (British Airways 5390): the whole cut as one composition, "Ep05-Episode".
// The plan (plan05.ts) is keyed to script line ids; calculateMetadata places it on the narration timeline:
//   voice/timeline_en_v1.csv (the real narration, when it exists)  ->  else edit/timeline_estimated.csv (ESTIMATED,
//   2.6 words a second + pauses.csv; every frame then carries a "TIMING ESTIMATED" tag).
// Both are read through public/episodes/05/{voice,edit} (junctions/symlinks to the episode folder; see edit/README.md),
// so the real timeline drops in with no code change. Media: public/episodes/05/flow -> the episode's flow folder
// (cut masters, creator stills); licensed photos in public/episodes/05/photos/<key>.jpg replace their placeholders.

export const episode05Schema = z.object({
  audioSrc: z.string(),
  // filled by calculateMetadata
  cut: z.any().optional(),
  available: z.array(z.string()).optional(),
});
export type Episode05Props = z.infer<typeof episode05Schema>;

const REAL = "episodes/05/voice/timeline_en_v1.csv";
const ESTIMATE = "episodes/05/edit/timeline_estimated.csv";

const fetchText = async (path: string) => {
  try {
    const r = await fetch(staticFile(path));
    if (!r.ok) return null;
    const t = await r.text();
    return t.trim().startsWith("id,") ? t : null;
  } catch {
    return null;
  }
};

export const episode05Metadata: CalculateMetadataFunction<Episode05Props> = async ({ props }) => {
  const real = await fetchText(REAL);
  const text = real ?? (await fetchText(ESTIMATE));
  if (!text) throw new Error(`Ep05-Episode: neither ${REAL} nor ${ESTIMATE} could be read (public/episodes/05 links, edit/README.md)`);
  const tl = parseTimeline(text, !real, real ? REAL : ESTIMATE);
  const cut = resolveCut(tl, PLAN05, ITEMS05);
  const available: string[] = [];
  for (const k of PHOTO_KEYS) {
    try {
      const r = await fetch(staticFile(`episodes/05/photos/${k}.jpg`), { method: "HEAD" });
      if (r.ok) available.push(k);
    } catch {
      /* not there yet: placeholder */
    }
  }
  // The narration runs only with the real timeline, and only if the file is there (it is not in git).
  let audioSrc = "";
  if (real && props.audioSrc) {
    try {
      const r = await fetch(staticFile(props.audioSrc), { method: "HEAD" });
      if (r.ok) audioSrc = props.audioSrc;
    } catch {
      /* no audio: picture only */
    }
  }
  return { durationInFrames: Math.ceil(cut.programmeEnd * FPS), props: { ...props, audioSrc, cut, available } };
};

// ---------------------------------------------------------------------------
// Looks
// ---------------------------------------------------------------------------
const GRADE: Record<Grade, string | undefined> = {
  none: undefined,
  dim: "brightness(0.8) saturate(0.92)",
  dark: "brightness(0.52) saturate(0.8)",
  deep: "brightness(0.34) saturate(0.7) blur(2px)",
  night: "brightness(0.72) saturate(0.75) contrast(1.05)",
  warm: "sepia(0.12) saturate(1.04) brightness(0.98)",
  cool: "saturate(0.82) hue-rotate(-6deg) brightness(0.93) contrast(1.04)",
  steel: "saturate(0.6) contrast(1.05)",
};
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

const Push: React.FC<{ from: number; to: number; children: React.ReactNode }> = ({ from, to, children }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const s = interpolate(frame, [0, durationInFrames], [from, to], clamp);
  return <AbsoluteFill style={{ scale: String(s) }}>{children}</AbsoluteFill>;
};

// Ken Burns on an image: [scale, cx, cy] with the centre as a fraction of the frame.
const KenBurnsImg: React.FC<{ src: string; kb?: KB; filter?: string }> = ({ src, kb, filter }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const k = kb ?? { from: [1, 0.5, 0.5], to: [1.05, 0.5, 0.5] };
  const u = interpolate(frame, [0, durationInFrames], [0, 1], clamp);
  const e = u * u * (3 - 2 * u) * 0.35 + u * 0.65;
  const s = k.from[0] + (k.to[0] - k.from[0]) * e;
  const cx = k.from[1] + (k.to[1] - k.from[1]) * e;
  const cy = k.from[2] + (k.to[2] - k.from[2]) * e;
  // keep the frame covered: the centre may move at most (1 - 1/s)/2 from 0.5
  const lim = (1 - 1 / s) / 2;
  const x = Math.max(0.5 - lim, Math.min(0.5 + lim, cx));
  const y = Math.max(0.5 - lim, Math.min(0.5 + lim, cy));
  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#000" }}>
      <Img
        src={staticFile(src)}
        style={{
          position: "absolute",
          width: "100%",
          height: "100%",
          objectFit: "cover",
          transformOrigin: "0 0",
          transform: `translate(${(0.5 - x * s) * 100}%, ${(0.5 - y * s) * 100}%) scale(${s})`,
          filter,
        }}
      />
    </AbsoluteFill>
  );
};

const Haze: React.FC = () => {
  const frame = useCurrentFrame();
  const drift = Math.sin(frame / 140) * 4;
  return (
    <AbsoluteFill style={{ background: `radial-gradient(ellipse 85% 75% at ${50 + drift}% 42%, #1B2C44 0%, ${E5.navy} 45%, #04070C 100%)` }}>
      <AbsoluteFill style={{ background: `radial-gradient(ellipse 60% 40% at ${30 - drift}% 70%, rgba(127,150,180,0.08) 0%, rgba(0,0,0,0) 70%)` }} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Shot views
// ---------------------------------------------------------------------------
type ClipShot = Extract<Shot, { kind: "clip" }>;
const ClipView: React.FC<{ shot: ClipShot }> = ({ shot }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const L = shot.end - shot.start;
  const endF = Math.round(shot.clipEnd * fps);
  // no freeze: a clip whose clean range ends before the shot fades to black there (the resolver reports it)
  const fade = shot.clipEnd < L - 0.05 ? interpolate(frame, [endF - 0.5 * fps, endF], [1, 0], clamp) : 1;
  const blur = shot.blurAt !== undefined ? interpolate(frame, [shot.blurAt * fps, (shot.blurAt + 0.8) * fps], [0, 9], clamp) : 0;
  let used = 0;
  const segs = shot.segs.map((g, k) => {
    const to = k + 1 < shot.segs.length ? shot.segs[k + 1].at : shot.clipEnd;
    const r = { from: Math.round(g.at * fps), dur: Math.max(1, Math.round((to - g.at) * fps)), trim: Math.round((shot.in + used) * fps), rate: g.rate };
    used += (to - g.at) * g.rate;
    return r;
  });
  const p = shot.push ?? [1, 1.035];
  const filter = [GRADE[shot.grade], blur > 0.05 ? `blur(${blur.toFixed(2)}px)` : undefined].filter(Boolean).join(" ") || undefined;
  return (
    <AbsoluteFill style={{ backgroundColor: "#000", opacity: fade }}>
      <Push from={p[0]} to={p[1]}>
        <AbsoluteFill style={{ filter }}>
          {segs.map((g, k) => (
            <Sequence key={k} from={g.from} durationInFrames={Math.min(g.dur, durationInFrames - g.from)} layout="none">
              <ClipVideo src={staticFile(shot.file)} trimBefore={g.trim} playbackRate={g.rate} />
            </Sequence>
          ))}
        </AbsoluteFill>
        {shot.soften ? (
          <AbsoluteFill
            style={{
              backdropFilter: "blur(22px) brightness(0.55)",
              WebkitMaskImage: `radial-gradient(circle at ${shot.soften.x}% ${shot.soften.y}%, black 0%, black ${shot.soften.r * 0.6}%, transparent ${shot.soften.r}%)`,
              maskImage: `radial-gradient(circle at ${shot.soften.x}% ${shot.soften.y}%, black 0%, black ${shot.soften.r * 0.6}%, transparent ${shot.soften.r}%)`,
            }}
          />
        ) : null}
      </Push>
    </AbsoluteFill>
  );
};

// Rewind: each segment plays its master backwards (from `to` down to `from`), with a cold tint and a flash per cut.
const RewindView: React.FC<{ shot: Extract<Shot, { kind: "rewind" }> }> = ({ shot }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const n = shot.segs.length;
  const each = Math.floor(durationInFrames / n);
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      {shot.segs.map((g, k) => {
        const from = k * each;
        const dur = k + 1 === n ? durationInFrames - from : each;
        const local = frame - from;
        const u = Math.min(1, Math.max(0, local / Math.max(1, dur - 1)));
        const src = g.to - (g.to - g.from) * u;
        const file = g.master ? MASTERS[g.master].file : "";
        return (
          <Sequence key={k} from={from} durationInFrames={dur} layout="none">
            <AbsoluteFill style={{ filter: "saturate(0.55) contrast(1.12) brightness(0.9) hue-rotate(-10deg)" }}>
              <Freeze frame={Math.round(src * fps)}>
                <ClipVideo src={staticFile(file)} />
              </Freeze>
            </AbsoluteFill>
            <AbsoluteFill style={{ backgroundColor: "#DCE6F0", opacity: interpolate(local, [0, 3], [0.35, 0], clamp) }} />
          </Sequence>
        );
      })}
      <AbsoluteFill style={{ background: "repeating-linear-gradient(0deg, rgba(0,0,0,0.16) 0px, rgba(0,0,0,0.16) 2px, rgba(0,0,0,0) 2px, rgba(0,0,0,0) 5px)" }} />
    </AbsoluteFill>
  );
};

// A licensed photo not yet on disk: a plain labelled slot (never shipped: the edit README lists them).
const PhotoSlot: React.FC<{ k: string; desc: string }> = ({ k, desc }) => (
  <AbsoluteFill style={{ background: "repeating-linear-gradient(135deg, #0C1420 0px, #0C1420 40px, #101B2A 40px, #101B2A 80px)", alignItems: "center", justifyContent: "center" }}>
    <div style={{ border: `2px dashed ${E5.lineDim}`, padding: "40px 60px", maxWidth: 1300, textAlign: "center" }}>
      <div style={{ fontFamily: "Inter, sans-serif", fontWeight: 700, fontSize: 40, letterSpacing: 6, color: E5.amber }}>PHOTO {k}</div>
      <div style={{ fontFamily: "Inter, sans-serif", fontSize: 34, color: E5.ice, marginTop: 18 }}>{desc}</div>
      <div style={{ fontFamily: "Inter, sans-serif", fontSize: 30, color: E5.slate, marginTop: 18 }}>not downloaded yet · public/episodes/05/photos/{k}.jpg</div>
    </div>
  </AbsoluteFill>
);

// eslint-disable-next-line @typescript-eslint/no-explicit-any
const SHARED: Record<string, React.FC<any>> = { Quote04, Comment04, Card04, Lines05, EndScreen, SubscribeTag };
// eslint-disable-next-line @typescript-eslint/no-explicit-any
const component = (name: string): React.FC<any> => {
  const C = COMPONENTS05[name] ?? SHARED[name];
  if (!C) throw new Error(`Ep05-Episode: unknown component ${name}`);
  return C;
};

const ShotView: React.FC<{ shot: Shot; available: string[] }> = ({ shot, available }) => {
  const { fps } = useVideoConfig();
  switch (shot.kind) {
    case "clip":
      return <ClipView shot={shot} />;
    case "comp": {
      const it = ITEMS05[shot.comp];
      const C = component(it.component);
      const body = (
        <AbsoluteFill style={{ filter: GRADE[shot.grade] }}>
          {it.type === "overlay" ? <Haze /> : null}
          {/* a Sequence starting before the shot, not TimeRemap: a frozen frame past the shot's own length is clipped away */}
          <Sequence from={-Math.round(shot.offset * fps)} layout="none" name="offset">
            <C {...shot.props} />
          </Sequence>
        </AbsoluteFill>
      );
      return <AbsoluteFill style={{ backgroundColor: "#000" }}>{shot.push ? <Push from={shot.push[0]} to={shot.push[1]}>{body}</Push> : body}</AbsoluteFill>;
    }
    case "still":
      return <KenBurnsImg src={shot.src} kb={shot.kb} filter={GRADE[shot.grade]} />;
    case "media":
      return available.includes(shot.key) ? (
        <AbsoluteFill>
          <KenBurnsImg src={shot.file} kb={shot.kb} filter={GRADE[shot.grade]} />
          {/* a soft band so the caption and credit read over a bright photo */}
          <AbsoluteFill style={{ background: "linear-gradient(0deg, rgba(4,8,14,0.7) 0%, rgba(4,8,14,0.35) 13%, rgba(0,0,0,0) 24%)" }} />
          {/* licence credit (CC BY-SA 2.0): on screen for the whole shot, opposite the caption */}
          {shot.credit ? <div style={{ position: "absolute", ...(shot.tagSide === "right" ? { left: 120 } : { right: 120 }), bottom: 72, ...LABEL, opacity: 0.85 }}>{shot.credit}</div> : null}
        </AbsoluteFill>
      ) : shot.quiet ? <Haze /> : <PhotoSlot k={shot.key} desc={shot.desc} />;
    case "card": {
      const C = component(shot.component);
      return (
        <AbsoluteFill style={{ backgroundColor: "#000" }}>
          {shot.ground === "haze" ? <Haze /> : null}
          <C {...shot.props} />
        </AbsoluteFill>
      );
    }
    case "haze":
      return <Haze />;
    case "black":
      return <AbsoluteFill style={{ backgroundColor: "#000" }} />;
    case "rewind":
      return <RewindView shot={shot} />;
    default:
      return null;
  }
};

// ---------------------------------------------------------------------------
// Labels (house rule: nothing below 30 px)
// ---------------------------------------------------------------------------
const LABEL: React.CSSProperties = { fontFamily: "'IBM Plex Mono', 'JetBrains Mono', monospace", fontSize: 30, letterSpacing: 0.6, color: E5.ice, textShadow: "0 1px 3px rgba(0,0,0,0.9), 0 0 18px rgba(6,10,18,0.85)" };
const BottomLabel: React.FC<{ text: string; hold?: number; side?: "left" | "right" }> = ({ text, hold, side }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const end = hold ? Math.min(durationInFrames, hold * fps) : durationInFrames;
  const o = interpolate(frame, [0.15 * fps, 0.6 * fps, end - 0.4 * fps, end], [0, 1, 1, 0], clamp);
  return (
    <div style={{ position: "absolute", ...(side === "right" ? { right: 120 } : { left: 120 }), bottom: 72, display: "flex", alignItems: "center", gap: 16, opacity: o }}>
      <div style={{ width: 28, height: 2, backgroundColor: E5.ice, opacity: 0.85 }} />
      <div style={LABEL}>{text}</div>
    </div>
  );
};
const EstimatedTag: React.FC = () => (
  <div style={{ position: "absolute", right: 40, top: 32, zIndex: 50, ...LABEL, color: E5.amber, opacity: 0.85 }}>TIMING ESTIMATED · NO NARRATION</div>
);

const Fade: React.FC<{ seconds: number; inn: boolean; children?: React.ReactNode }> = ({ seconds, inn, children }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const o = inn ? interpolate(frame, [0, seconds * fps], [1, 0], clamp) : interpolate(frame, [durationInFrames - seconds * fps, durationInFrames], [0, 1], clamp);
  return <AbsoluteFill style={{ backgroundColor: "#000", opacity: o, pointerEvents: "none" }}>{children}</AbsoluteFill>;
};

const RECON_SECONDS = 3.5;

export const Episode05: React.FC<Episode05Props> = ({ audioSrc, cut, available }) => {
  const { fps, durationInFrames } = useVideoConfig();
  if (!cut) return null;
  const C = cut as Cut05;
  const have = available ?? [];
  const f = (s: number) => Math.round(s * fps);
  const end = C.shots[C.shots.length - 1];
  return (
    <EpisodeFinishContext.Provider value={{ embedded: true, clean: true }}>
      <AbsoluteFill style={{ backgroundColor: "#000" }}>
        {C.shots.map((s, i) => {
          const from = f(s.start);
          const dur = Math.min(f(s.end) - from, durationInFrames - from);
          if (dur <= 0) return null;
          return (
            <Sequence key={i} from={from} durationInFrames={dur} name={`#${s.row} ${s.line} · ${s.kind === "clip" ? s.master : s.kind === "comp" ? s.comp : s.kind}`}>
              <ShotView shot={s} available={have} />
            </Sequence>
          );
        })}
        {C.overlays.map((o) => {
          const from = f(o.start);
          const dur = f(o.end) - from;
          if (dur <= 0) return null;
          const name = o.comp ? ITEMS05[o.comp].component : (o.component as string);
          const Comp = component(name);
          return (
            <Sequence key={o.id} from={from} durationInFrames={dur} name={`overlay ${o.id}`}>
              <TimeRemap offset={o.offset} rate={1} compSeconds={Number(o.props.durationSeconds)}>
                <Comp {...o.props} />
              </TimeRemap>
            </Sequence>
          );
        })}
        {C.shots.map((s, i) => {
          const from = f(s.start);
          const dur = Math.min(f(s.end) - from, durationInFrames - from);
          if (dur <= 0) return null;
          if (s.recon)
            return (
              <Sequence key={`r${i}`} from={from} durationInFrames={dur} name={`reconstruction #${s.row}`}>
                <BottomLabel text="Reconstruction" hold={Math.min(s.end - s.start, RECON_SECONDS)} side={s.tagSide} />
              </Sequence>
            );
          if (s.caption && !(s.kind === "media" && !have.includes(s.key)))
            return (
              <Sequence key={`c${i}`} from={from} durationInFrames={dur} name={`caption #${s.row}`}>
                <BottomLabel text={s.caption} side={s.tagSide} />
              </Sequence>
            );
          return null;
        })}
        <Sequence durationInFrames={f(0.4)} name="fade up">
          <Fade seconds={0.4} inn />
        </Sequence>
        <Sequence from={f(end.start) - f(1.0)} durationInFrames={f(1.0)} name="fade to end screen">
          <Fade seconds={1.0} inn={false} />
        </Sequence>
        <Vignette strength={0.4} force />
        <Grain opacity={0.04} force />
        {C.estimated ? <EstimatedTag /> : null}
      </AbsoluteFill>
      {audioSrc ? <Audio src={staticFile(audioSrc)} /> : null}
    </EpisodeFinishContext.Provider>
  );
};

export const EP05_END_SCREEN = END_SCREEN;
