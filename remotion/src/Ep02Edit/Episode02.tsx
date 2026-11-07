import { getAudioDurationInSeconds } from "@remotion/media-utils";
import React from "react";
import {
  AbsoluteFill,
  Audio,
  CalculateMetadataFunction,
  getStaticFiles,
  interpolate,
  Sequence,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { z } from "zod";
import edlJson from "../../../episodes/02-manaslu-2022/edit/edl.json";
import edlReviewJson from "../../../episodes/02-manaslu-2022/edit/edl_review.json";
import { EpisodeFinishContext, Grain, Vignette } from "../brand/Atmosphere";
import { ReconstructionTag } from "../Ep02/Cards";
import { Dips } from "../Episode/overlays";
import { TimeRemap } from "../Episode/shots";
import { Caption, LeakLayer, ReviewTag, ReviewWatermark, SignalLayer } from "./fx";
import { COMPONENTS02 } from "./registry";
import {
  BlackView,
  CompShotView02,
  EndScreenView02,
  FlowShotView02,
  MediaShotView,
  PhotoShotView02,
  WefShotView,
} from "./shots";
import type { Edl, Overlay, Shot } from "./types";

// Episode 02 (Manaslu 2022): the whole cut as one composition, "Ep02-Episode".
// Reads episodes/02-manaslu-2022/edit/edl.json (build_edl.py). Audio = the mix if the
// sound team has made one, else the narration (with her WEF voice in its slots).
const EDL_MAIN = edlJson as unknown as Edl;
// PRIVATE REVIEW CUT (never published): permission-pending media in context, watermarked, every borrowed item tagged.
const EDL_REVIEW = edlReviewJson as unknown as Edl;

export const episode02Schema = z.object({
  audioSrc: z.string(),
  audioSeconds: z.number().optional(),
});
export type Episode02Props = z.infer<typeof episode02Schema>;

const metadataFor =
  (EDL: Edl): CalculateMetadataFunction<Episode02Props> =>
  async ({ props }) => {
    const audioSeconds = await getAudioDurationInSeconds(staticFile(props.audioSrc));
    const end = Math.max(audioSeconds, EDL.programmeEnd);
    return { durationInFrames: Math.ceil(end * EDL.fps), props: { ...props, audioSeconds } };
  };
export const episode02Metadata = metadataFor(EDL_MAIN);
export const episode02ReviewMetadata = metadataFor(EDL_REVIEW);

// A file dropped in later replaces its placeholder without rebuilding the EDL:
// AI clips as flow/AI_CLIP_<ID>.mp4; real media / creator footage as media/<key>.(mp4|jpg)
// or footage/<key>.(mp4|jpg) under public/episodes/02/.
const staticNames = (() => {
  try {
    return getStaticFiles().map((f) => f.name.replace(/\\/g, "/"));
  } catch {
    return [] as string[];
  }
})();
const findFile = (dirs: string[], base: string, exts: string[]): string | null => {
  const b = base.toLowerCase();
  for (const n of staticNames) {
    const low = n.toLowerCase();
    for (const d of dirs) {
      const i = low.indexOf(d);
      if (i < 0) continue;
      const rest = low.slice(i + d.length);
      if (exts.some((e) => rest === `${b}.${e}`)) return n.slice(i);
    }
  }
  return null;
};

const ShotView: React.FC<{ shot: Shot }> = ({ shot }) => {
  switch (shot.kind) {
    case "comp":
      return <CompShotView02 shot={shot} />;
    case "photo":
      return <PhotoShotView02 shot={shot} />;
    case "flow":
      return <FlowShotView02 shot={shot} file={shot.file ?? findFile(["episodes/02/flow/"], `ai_clip_${shot.clip}`, ["mp4"])} />;
    case "wef":
      return <WefShotView shot={shot} />;
    case "media": {
      const f = shot.file ?? findFile(["episodes/02/media/", "episodes/02/footage/"], shot.key, ["mp4", "jpg", "jpeg", "png"]);
      const s = f ? { ...shot, isVideo: f.toLowerCase().endsWith(".mp4") } : shot;
      return <MediaShotView shot={s} file={f} />;
    }
    case "black":
      return <BlackView variant={shot.variant} />;
    case "endscreen":
      return <EndScreenView02 shot={shot} teaser={shot.teaser ?? findFile(["episodes/02/footage/"], "f9_trishuli_teaser", ["mp4"])} />;
    default:
      return null;
  }
};

const OverlayView: React.FC<{ o: Overlay }> = ({ o }) => {
  const C = COMPONENTS02[o.component];
  if (!C) throw new Error(`Unknown overlay component ${o.component} (${o.id})`);
  return (
    <TimeRemap offset={o.offset} rate={1} compSeconds={o.end - o.start + o.offset}>
      <C {...o.props} />
    </TimeRemap>
  );
};

const EpisodeCut: React.FC<Episode02Props & { EDL: Edl }> = ({ audioSrc, EDL }) => {
  const { fps, durationInFrames } = useVideoConfig();
  const f = (s: number) => Math.round(s * fps);
  const shots = EDL.shots;
  return (
    <EpisodeFinishContext.Provider value={{ embedded: true, clean: true }}>
      <AbsoluteFill style={{ backgroundColor: "#000" }}>
        <SignalLayer signals={EDL.signals}>
          {shots.map((s, i) => {
            const from = f(s.start);
            const next = shots[i + 1];
            const tail = s.exitPage ? f(s.exitPage) : next && next.xfade ? f(next.xfade) : 0;
            const dur = Math.min(f(s.end) - from + tail, durationInFrames - from);
            if (dur <= 0) return null;
            return (
              <Sequence key={s.id} from={from} durationInFrames={dur} name={`${s.id} · ${s.note}`} style={s.exitPage ? { zIndex: 2 } : undefined}>
                <PageMove enter={s.enter === "page" ? (s.xfade ?? 0.8) : 0} exitAt={s.exitPage ? f(s.end) - from : 0} exitSeconds={s.exitPage ?? 0}>
                <FadeIn seconds={s.enter === "page" ? 0 : (s.xfade ?? 0)}>
                  <ShotView shot={s} />
                </FadeIn>
                </PageMove>
              </Sequence>
            );
          })}
          {EDL.overlays.map((o) => {
            const from = f(o.start);
            const dur = f(o.end) - from;
            if (dur <= 0) return null;
            return (
              <Sequence key={o.id} from={from} durationInFrames={dur} name={`overlay ${o.id}`}>
                <OverlayView o={o} />
              </Sequence>
            );
          })}
          {/* Labels drawn above every card: "Reconstruction" on each AI clip, honest captions. */}
          {shots.map((s) => {
            const from = f(s.start);
            const dur = Math.min(f(s.end) - from, durationInFrames - from);
            if (dur <= 0) return null;
            // Reconstruction on every AI clip; a placeholder with a real underlay carries its own "AI clip to come" tag
            // instead (the underlay is not a reconstruction) unless bgTag is false (the temporary speck plate).
            if (s.kind === "flow" && (s.file || !s.bg || s.bgTag === false))
              return (
                <Sequence key={`l-${s.id}`} from={from} durationInFrames={dur} name={`label ${s.id}`}>
                  <ReconstructionTag />
                </Sequence>
              );
            if (s.label)
              return (
                <Sequence key={`l-${s.id}`} from={from} durationInFrames={dur} name={`label ${s.id}`}>
                  <Caption text={s.label} />
                </Sequence>
              );
            return null;
          })}
          <LeakLayer leaks={EDL.leaks} />
          <Dips dips={EDL.dips} />
          <Vignette strength={0.45} force />
          <Grain opacity={0.045} force />
        </SignalLayer>
        {EDL.review
          ? shots.map((s) => {
              const from = f(s.start);
              const dur = Math.min(f(s.end) - from, durationInFrames - from);
              if (dur <= 0 || !s.reviewTag) return null;
              return (
                <Sequence key={`r-${s.id}`} from={from} durationInFrames={dur} name={`review tag ${s.id}`}>
                  <ReviewTag text={s.reviewTag} />
                </Sequence>
              );
            })
          : null}
        {EDL.review ? <ReviewWatermark /> : null}
      </AbsoluteFill>
      <Audio src={staticFile(audioSrc)} />
    </EpisodeFinishContext.Provider>
  );
};

export const Episode02: React.FC<Episode02Props> = (p) => <EpisodeCut {...p} EDL={EDL_MAIN} />;
export const Episode02Review: React.FC<Episode02Props> = (p) => <EpisodeCut {...p} EDL={EDL_REVIEW} />;

// v5 "the Lens" notebook move: the page slides in from the right (ease-out, a slight tilt settling, a soft shadow on
// its leading edge) and later slides away to the left the same way, revealing the shot underneath.
const PageMove: React.FC<{ enter: number; exitAt: number; exitSeconds: number; children: React.ReactNode }> = ({ enter, exitAt, exitSeconds, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (!enter && !exitSeconds) return <>{children}</>;
  const ease = (k: number) => 1 - Math.pow(1 - k, 3);
  const easeIn = (k: number) => k * k * k;
  let x = 0;
  let rot = 0;
  if (enter) {
    const k = Math.min(1, Math.max(0, frame / (enter * fps)));
    x += (1 - ease(k)) * 104;
    rot += (1 - ease(k)) * 1.6;
  }
  if (exitSeconds && frame >= exitAt) {
    const k = Math.min(1, Math.max(0, (frame - exitAt) / (exitSeconds * fps)));
    x -= easeIn(k) * 104;
    rot -= easeIn(k) * 1.6;
  }
  const moving = x !== 0;
  return (
    <AbsoluteFill style={{ transform: `translateX(${x.toFixed(3)}%) rotate(${rot.toFixed(3)}deg)`, transformOrigin: "50% 120%",
      boxShadow: moving ? "0 0 70px 18px rgba(0,0,0,0.55)" : undefined }}>
      {children}
    </AbsoluteFill>
  );
};

const FadeIn: React.FC<{ seconds: number; children: React.ReactNode }> = ({ seconds, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (!seconds) return <>{children}</>;
  const o = interpolate(frame, [0, seconds * fps], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return <AbsoluteFill style={{ opacity: o }}>{children}</AbsoluteFill>;
};
