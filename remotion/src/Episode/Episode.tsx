import { getAudioDurationInSeconds } from "@remotion/media-utils";
import React, { useMemo } from "react";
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
import edlJson from "../../../episodes/01-everest-1996/edit/edl.json";
import { EpisodeFinishContext, Grain, Vignette } from "../brand/Atmosphere";
import { COLORS } from "../brand/theme";
import { Blizzard, Dips, Kinetic, KeyLine, NameLowerThird } from "./overlays";
import { COMPONENTS } from "./registry";
import {
  CompShotView,
  EndScreenView,
  FlowShotView,
  FootageShotView,
  PhotoShotView,
  TimeRemap,
} from "./shots";
import type { Edl, FlowShot, Overlay, Shot } from "./types";

const EDL = edlJson as unknown as Edl;

export const episodeSchema = z.object({
  // The ONLY audio in the programme: the final mix (same timeline as the narration).
  // Swap it here (or with --props) for another mix version; the length follows it.
  audioSrc: z.string(),
  // Filled in by calculateMetadata from the audio file.
  audioSeconds: z.number().optional(),
});

export type EpisodeProps = z.infer<typeof episodeSchema>;

// The end screen starts once the last words have landed, or 20 s before the end of
// the audio if the mix carries a longer tail; the programme runs to whichever is later.
const endScreenFrom = (audioSeconds: number) => {
  const lastShot = EDL.shots.filter((s) => s.kind !== "endscreen");
  const lastEnd = Math.max(0, ...lastShot.map((s) => s.end));
  return Math.max(lastEnd, audioSeconds - EDL.endScreenSeconds);
};

export const episodeMetadata: CalculateMetadataFunction<EpisodeProps> = async ({
  props,
}) => {
  const audioSeconds = await getAudioDurationInSeconds(staticFile(props.audioSrc));
  const end = Math.max(audioSeconds, endScreenFrom(audioSeconds) + EDL.endScreenSeconds);
  return {
    durationInFrames: Math.ceil(end * EDL.fps),
    props: { ...props, audioSeconds },
  };
};

// Flow/Veo clips: use episodes/01-everest-1996/flow/AI_CLIP_{ID}.mp4 (any case),
// {row}.mp4 or the first {row}_take*.mp4 if it is in public/ (symlinked), else the
// EDL's fallback (build_edl.py applies the same order).
const findFlowFile = (shot: FlowShot): string | null => {
  let names: string[] = [];
  try {
    names = getStaticFiles().map((f) => f.name.replace(/\\/g, "/"));
  } catch {
    names = [];
  }
  const dir = "episodes/01/flow/";
  const id = shot.flowRow.toLowerCase();
  const base = (n: string) => n.slice(n.lastIndexOf("/") + 1).toLowerCase();
  const inDir = names.filter((n) => n.includes(dir));
  const hit =
    inDir.find((n) => base(n) === `ai_clip_${id}.mp4`) ??
    inDir.find((n) => base(n) === `${id}.mp4`) ??
    inDir
      .filter((n) => base(n).startsWith(`${id}_take`) && base(n).endsWith(".mp4"))
      .sort()[0];
  if (hit) {
    const i = hit.indexOf(dir);
    return i >= 0 ? hit.slice(i) : hit;
  }
  return shot.file ?? null;
};

const ShotView: React.FC<{ shot: Shot }> = ({ shot }) => {
  switch (shot.kind) {
    case "comp":
      return <CompShotView shot={shot} />;
    case "photo":
      return <PhotoShotView shot={shot} />;
    case "footage":
      return <FootageShotView shot={shot} />;
    case "flow":
      return <FlowShotView shot={shot} file={findFlowFile(shot)} />;
    case "endscreen":
      return <EndScreenView shot={shot} />;
    case "black":
      return <AbsoluteFill style={{ backgroundColor: "#000" }} />;
    default:
      return null;
  }
};

const OverlayView: React.FC<{ o: Overlay }> = ({ o }) => {
  switch (o.kind) {
    case "keyline":
      return <KeyLine o={o} />;
    case "kinetic":
      return <Kinetic o={o} />;
    case "name":
      return <NameLowerThird o={o} />;
    case "comp": {
      const C = COMPONENTS[o.component];
      return (
        <TimeRemap offset={o.offset} rate={1} compSeconds={o.end - o.start + o.offset}>
          <C {...o.props} />
        </TimeRemap>
      );
    }
    default:
      return null;
  }
};

export const Episode: React.FC<EpisodeProps> = ({ audioSrc, audioSeconds }) => {
  const { fps, durationInFrames } = useVideoConfig();
  const f = (s: number) => Math.round(s * fps);
  const shots = useMemo(() => {
    const endFrom = endScreenFrom(audioSeconds ?? 0);
    const regular = EDL.shots.filter((s) => s.kind !== "endscreen");
    const lastEnd = Math.max(...regular.map((s) => s.end));
    return EDL.shots.map((s) => {
      if (s.kind === "endscreen") return { ...s, start: endFrom, end: endFrom + EDL.endScreenSeconds };
      // Stretch the last shot before the end screen to meet it.
      if (s.end === lastEnd) return { ...s, end: endFrom };
      return s;
    });
  }, [audioSeconds]);

  return (
    <EpisodeFinishContext.Provider value={{ embedded: true, clean: true }}>
      <AbsoluteFill style={{ backgroundColor: COLORS.night }}>
        {shots.map((s, i) => {
          const from = f(s.start);
          // A cross-dissolve into the next shot keeps this one running underneath.
          const next = shots[i + 1];
          const tail = next && next.xfade ? f(next.xfade) : 0;
          const dur = Math.min(f(s.end) - from + tail, durationInFrames - from);
          if (dur <= 0) return null;
          const bliz = "blizzard" in s ? s.blizzard : undefined;
          return (
            <Sequence key={s.id} from={from} durationInFrames={dur} name={`${s.id} · ${s.note}`}>
              <FadeIn seconds={s.xfade ?? 0}>
                <ShotView shot={s} />
                {bliz ? <Blizzard opacity={bliz} /> : null}
              </FadeIn>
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
        {/* Labels that must stay legible above any overlay card: "Reconstruction" on
            every AI clip, and the stock-footage captions (illustrative / place). No
            photo or map credits on screen: they are in sources.md and the description. */}
        {shots.map((s) => {
          const text =
            s.kind === "flow"
              ? "Reconstruction"
              : s.kind === "footage" && s.label
                ? s.label
                : null;
          if (!text) return null;
          const from = f(s.start);
          const dur = Math.min(f(s.end) - from, durationInFrames - from);
          if (dur <= 0) return null;
          return (
            <Sequence key={`l-${s.id}`} from={from} durationInFrames={dur} name={`label ${s.id}`}>
              <FootageLabelOverlay text={text} />
            </Sequence>
          );
        })}
        <Dips dips={EDL.dips} />
        {/* One finish pass over the whole programme. */}
        <Vignette strength={0.55} force />
        <Grain opacity={0.06} force />
      </AbsoluteFill>
      <Audio src={staticFile(audioSrc)} />
    </EpisodeFinishContext.Provider>
  );
};

const FootageLabelOverlay: React.FC<{ text: string }> = ({ text }) => {
  const C = COMPONENTS.FootageLabel;
  return <C text={text} durationSeconds={1} />;
};

const FadeIn: React.FC<{ seconds: number; children: React.ReactNode }> = ({
  seconds,
  children,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (!seconds) return <>{children}</>;
  const o = interpolate(frame, [0, seconds * fps], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return <AbsoluteFill style={{ opacity: o }}>{children}</AbsoluteFill>;
};
