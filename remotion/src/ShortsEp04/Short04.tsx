import React from "react";
import { AbsoluteFill, Audio, Freeze, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import edlJson from "../../../episodes/04-koepcke-lansa-508/edit/edl.json";
import { EpisodeFinishContext, Vignette } from "../brand/Atmosphere";
import { clamp, easeInOut, easeOut } from "../brand/theme";
import { BlackView, FlowShotView02, MediaShotView, UnderlayView } from "../Ep02Edit/shots";
import type { CompShot, Edl, Overlay, Shot } from "../Ep02Edit/types";
import { E4 } from "../Ep04/style";
import { COMPONENTS04 } from "../Ep04/registry";
import { TimeRemap } from "../Episode/shots";
import { GrainV } from "../Shorts/media";
import { fitSize, FONT } from "../ShortsEp02/cards";
import { CAP_W, V, Z } from "../ShortsEp02/layout";
import { ReconChip } from "../ShortsEp02/media";
import type { Ep04ShortTimeline, Frame04 } from "./types";

// One vertical Short of episode 04, rebuilt from the episode's own EDL (edit/edl.json): each part of the Short replays
// a window of programme time, and every shot in it is re-framed for 1080x1920 (a 16:9 shot scaled to full height and
// panned to `x`, or, for cards and maps, the whole 16:9 frame over a blurred copy). The episode's corner tags and
// overlays are left out (they do not survive the crop); the Short draws its own "Reconstruction" chip, captions and
// pinned bar. Audio: one file per Short, built by shorts/build_shorts.py.

const EDL = edlJson as unknown as Edl & { shots: (Shot & { recon?: boolean })[] };
const W169 = 1920;
const H169 = 1080;
const COVER = V.H / H169; // 1.778: a 16:9 frame at full Short height is 3413 px wide
const FIT = V.W / W169; // 0.5625
const LOOP_S = 0.45;
// Ep04 layout (creator 9 Dec: captions must not cover the visuals): captions sit low, their box's bottom edge just above
// YouTube's title/channel rows (y > 1520); fitted 16:9 bands (maps, diagrams) are lifted to end above the caption zone.
const CAP_BOTTOM = 1490;
const BAND_BOTTOM = 1290;
const BAND_MIN_TOP = 335; // under the pinned bar

const CompView: React.FC<{ shot: CompShot }> = ({ shot }) => {
  const C = COMPONENTS04[shot.component];
  if (!C) throw new Error(`Unknown component ${shot.component} (${shot.id})`);
  const inner = (
    <TimeRemap offset={shot.offset} rate={shot.rate} compSeconds={shot.compSeconds}>
      <C {...shot.props} />
    </TimeRemap>
  );
  if (!shot.under) return inner;
  return (
    <AbsoluteFill>
      <UnderlayView u={shot.under} grade={shot.under.grade ?? "night"} />
      {inner}
    </AbsoluteFill>
  );
};

const ShotView: React.FC<{ shot: Shot }> = ({ shot }) => {
  switch (shot.kind) {
    case "comp":
      return <CompView shot={shot} />;
    case "flow":
      return <FlowShotView02 shot={shot} file={shot.file ?? null} />;
    case "media": {
      const f = shot.file ?? null;
      return <MediaShotView shot={f ? { ...shot, isVideo: f.toLowerCase().endsWith(".mp4") } : shot} file={f} />;
    }
    case "black":
      return <BlackView variant={shot.variant} />;
    default:
      return null;
  }
};

// A 1920x1080 stage, scaled and placed in the vertical frame.
const Stage: React.FC<{ scale: number; left: number; top: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ scale, left, top, children, style }) => (
  <div style={{ position: "absolute", left, top, width: W169, height: H169, transform: `scale(${scale})`, transformOrigin: "0 0", overflow: "hidden", ...style }}>{children}</div>
);

const coverLeft = (x: number) => -(W169 * COVER - V.W) * Math.min(1, Math.max(0, x));

const Framed: React.FC<{ frame: Frame04 | undefined; defaultFit: boolean; children: React.ReactNode }> = ({ frame, defaultFit, children }) => {
  const fit = frame?.mode ? frame.mode === "fit" : defaultFit;
  if (!fit) {
    return (
      <AbsoluteFill style={{ overflow: "hidden" }}>
        <Stage scale={COVER * (frame?.zoom ?? 1)} left={coverLeft(frame?.x ?? 0.5) - (frame?.zoom ? (V.W * (frame.zoom - 1)) / 2 : 0)} top={frame?.zoom ? -(V.H * (frame.zoom - 1)) / 2 : 0}>
          {children}
        </Stage>
      </AbsoluteFill>
    );
  }
  // fit with zoom > 1: a taller band, cropped left/right around x (for maps and diagrams)
  const z = Math.max(1, frame?.zoom ?? 1);
  const h = H169 * FIT * z;
  const top = frame?.y ?? Math.round(Math.max(BAND_MIN_TOP, Math.min((V.H - h) / 2 - 40, BAND_BOTTOM - h)));
  const left = -(V.W * z - V.W) * Math.min(1, Math.max(0, frame?.x ?? 0.5));
  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#05080D" }}>
      <Stage scale={COVER} left={coverLeft(0.5)} top={0} style={{ filter: "blur(28px) brightness(0.42) saturate(0.8)" }}>
        {children}
      </Stage>
      <div style={{ position: "absolute", left: 0, top, width: V.W, height: h, overflow: "hidden", boxShadow: "0 0 60px rgba(0,0,0,0.6)" }}>
        <Stage scale={FIT * z} left={left} top={0}>
          {children}
        </Stage>
      </div>
    </AbsoluteFill>
  );
};

const FadeIn: React.FC<{ seconds: number; children: React.ReactNode }> = ({ seconds, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (!seconds) return <>{children}</>;
  return <AbsoluteFill style={{ opacity: interpolate(frame, [0, seconds * fps], [0, 1], clamp) }}>{children}</AbsoluteFill>;
};

// Programme window [from, from + dur] of the episode, re-framed.
const Window: React.FC<{ from: number; dur: number; tl: Ep04ShortTimeline }> = ({ from, dur, tl }) => {
  const { fps } = useVideoConfig();
  const f = (s: number) => Math.round(s * fps);
  const shots = EDL.shots;
  // a shot that would start in the window's last 0.6 s is skipped (a flash, and comps break on a few-frame duration);
  // the shot before it holds to the end of the window instead
  const late = (s: (typeof shots)[number]) => s.start > from + 0.01 && s.start > from + dur - 0.6;
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      {shots.map((s, i) => {
        if (s.end <= from || s.start >= from + dur || s.kind === "endscreen" || late(s)) return null;
        const next = shots[i + 1];
        const tail = next && late(next) ? Math.max(0, from + dur - s.end) + 0.1 : next && next.xfade ? next.xfade : 0;
        return (
          <Sequence key={s.id} from={f(s.start - from)} durationInFrames={Math.max(1, f(s.end - s.start + tail))} name={`${s.id} #${s.row}`}>
            <FadeIn seconds={s.xfade ?? 0}>
              <Framed frame={tl.frames[s.id]} defaultFit={s.kind === "comp" && !(tl.frames[s.id]?.mode === "cover")}>
                <ShotView shot={s} />
              </Framed>
            </FadeIn>
          </Sequence>
        );
      })}
      {(EDL.overlays as Overlay[]).map((o) => {
        if (!tl.keepOverlays.includes(o.id) || o.end <= from || o.start >= from + dur) return null;
        const C = COMPONENTS04[o.component];
        if (!C) return null;
        return (
          <Sequence key={o.id} from={f(o.start - from)} durationInFrames={Math.max(1, f(o.end - o.start))} name={`overlay ${o.id}`}>
            <Framed frame={tl.frames[o.id] ?? { mode: "cover", x: 0.5 }} defaultFit={false}>
              <TimeRemap offset={o.offset} rate={1} compSeconds={o.end - o.start + o.offset}>
                <C {...o.props} />
              </TimeRemap>
            </Framed>
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};

const Scrims: React.FC = () => (
  <AbsoluteFill
    style={{
      pointerEvents: "none",
      background: `linear-gradient(180deg, rgba(4,7,12,0.7) 0px, rgba(4,7,12,0.45) ${Z.pinTop + Z.pinH + 40}px, rgba(4,7,12,0) 640px, rgba(4,7,12,0) 960px, rgba(4,7,12,0.3) 1180px, rgba(4,7,12,0.45) 1320px, rgba(4,7,12,0.7) ${V.H}px)`,
    }}
  />
);

const Content: React.FC<{ tl: Ep04ShortTimeline }> = ({ tl }) => {
  const { fps } = useVideoConfig();
  const f = (s: number) => Math.round(s * fps);
  return (
    <AbsoluteFill>
      {tl.segments.map((s, i) => (
        <Sequence key={i} from={f(s.t0)} durationInFrames={Math.max(1, f(s.t0 + s.dur) - f(s.t0))} name={`part ${i + 1} · ${s.from.toFixed(1)}s`}>
          <Window from={s.from} dur={s.dur} tl={tl} />
        </Sequence>
      ))}
      <Scrims />
      <Vignette strength={0.3} force />
      <GrainV opacity={0.04} />
      {tl.recon.map(([a, b], i) => (
        <Sequence key={`r${i}`} from={f(a)} durationInFrames={Math.max(1, f(b) - f(a))} name="Reconstruction">
          <ReconChip />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};

const Captions: React.FC<{ tl: Ep04ShortTimeline }> = ({ tl }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const g = tl.captions.find((x) => t >= x.s && t < x.e);
  if (!g) return null;
  const pop = interpolate(t - g.s, [0, 0.1], [0, 1], { ...clamp, easing: easeOut });
  let cur = -1;
  g.words.forEach((w, i) => {
    if (t >= w.s - 0.02) cur = i;
  });
  return (
    <div style={{ position: "absolute", left: Z.left, width: CAP_W, bottom: V.H - CAP_BOTTOM, display: "flex", justifyContent: "center", pointerEvents: "none" }}>
      <div
        style={{
          maxWidth: CAP_W,
          padding: "8px 26px 12px",
          borderRadius: 22,
          background: "rgba(0,0,0,0.72)",
          textAlign: "center",
          textWrap: "balance",
          fontFamily: FONT,
          fontWeight: 900,
          fontSize: 80,
          lineHeight: 1.08,
          letterSpacing: -0.5,
          scale: String(interpolate(pop, [0, 1], [0.96, 1])),
          transformOrigin: "50% 100%",
          opacity: pop,
        }}
      >
        {g.words.map((w, i) => (
          <span
            key={i}
            style={{
              display: "inline-block",
              marginRight: i < g.words.length - 1 ? "0.24em" : 0,
              color: i === cur ? E4.amber : w.q ? "#CFE6F7" : "#F2F5F8",
              fontStyle: w.q ? "italic" : "normal",
            }}
          >
            {w.w}
          </span>
        ))}
      </div>
    </div>
  );
};

// Context + question from frame 1; turns into the pointer to the Related video at endAt.
const PinnedBar: React.FC<{ tl: Ep04ShortTimeline; t: number }> = ({ tl, t }) => {
  const k = interpolate(t, [tl.pinned.endAt, tl.pinned.endAt + 0.35], [0, 1], { ...clamp, easing: easeInOut });
  const snap = interpolate(t, [0, 0.2], [0.92, 1], { ...clamp, easing: easeOut });
  const size = Math.min(54, fitSize([tl.pinned.text], 800, 840, 54));
  const sizeE = Math.min(52, fitSize([tl.pinned.endText], 800, 900, 52));
  const warm = k > 0.5;
  return (
    <div style={{ position: "absolute", left: 40, width: 1000, top: Z.pinTop, height: Z.pinH, scale: String(snap), transformOrigin: "50% 0%" }}>
      <div
        style={{
          position: "absolute",
          inset: 0,
          borderRadius: 24,
          background: warm ? "rgba(232,168,72,0.97)" : "rgba(6,10,18,0.88)",
          border: `3px solid ${warm ? "rgba(4,6,10,0.35)" : "rgba(127,183,230,0.5)"}`,
          boxShadow: "0 10px 30px rgba(0,0,0,0.55)",
        }}
      />
      <div style={{ position: "absolute", left: 28, top: 12, fontFamily: FONT, fontWeight: 800, fontSize: 26, letterSpacing: 4, color: warm ? "rgba(8,17,28,0.72)" : E4.water }}>{tl.context}</div>
      <div style={{ position: "absolute", left: 28, right: 28, top: 46, height: 64, display: "flex", alignItems: "center", fontFamily: FONT, fontWeight: 800, whiteSpace: "nowrap" }}>
        <span style={{ position: "absolute", fontSize: size, color: "#F2F5F8", opacity: 1 - k }}>{tl.pinned.text}</span>
        <span style={{ position: "absolute", fontSize: sizeE, color: "#0A121C", opacity: k }}>{tl.pinned.endText}</span>
      </div>
    </div>
  );
};

export type Ep04ShortProps = { timeline: Ep04ShortTimeline; mute?: boolean };

export const Ep04Short: React.FC<Ep04ShortProps> = ({ timeline: tl, mute = false }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const t = frame / fps;
  const loopFrom = durationInFrames - Math.round(LOOP_S * fps);
  return (
    <EpisodeFinishContext.Provider value={{ embedded: true, clean: true }}>
      <AbsoluteFill style={{ backgroundColor: "#05080D" }}>
        <Content tl={tl} />
        <Captions tl={tl} />
        <PinnedBar tl={tl} t={t} />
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
