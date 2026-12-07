import { getAudioDurationInSeconds } from "@remotion/media-utils";
import React from "react";
import { AbsoluteFill, Audio, CalculateMetadataFunction, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { z } from "zod";
import edlJson from "../../../episodes/04-koepcke-lansa-508/edit/edl.json";
import { EpisodeFinishContext, Grain, Vignette } from "../brand/Atmosphere";
import { ReconstructionTag } from "../Ep02/Cards";
import { Caption } from "../Ep02Edit/fx";
import { BlackView, EndScreenView02, FlowShotView02, MediaShotView, UnderlayView } from "../Ep02Edit/shots";
import type { CompShot, Edl, Overlay, Shot } from "../Ep02Edit/types";
import { COMPONENTS04 } from "../Ep04/registry";
import { Dips } from "../Episode/overlays";
import { TimeRemap } from "../Episode/shots";

// Episode 04 (LANSA 508, Juliane Koepcke): the whole cut as one composition, "Ep04-Episode".
// Reads episodes/04-koepcke-lansa-508/edit/edl.json (build_edl.py; same schema as episode 02's EDL, so the shot views
// are episode 02's). Audio = the full English mix (sound/mix.py: narration ep04_en_v3 + score + SFX); the Hindi track
// (ep04_hi_fit3 over the M&E) keeps the same line starts and is muxed as YouTube's second audio track, not rendered here.
type Shot04 = Shot & { recon?: boolean };
const EDL = edlJson as unknown as Edl & { shots: Shot04[] };

export const episode04Schema = z.object({
  audioSrc: z.string(),
  audioSeconds: z.number().optional(),
});
export type Episode04Props = z.infer<typeof episode04Schema>;

export const episode04Metadata: CalculateMetadataFunction<Episode04Props> = async ({ props }) => {
  const audioSeconds = await getAudioDurationInSeconds(staticFile(props.audioSrc));
  const end = Math.max(audioSeconds, EDL.programmeEnd);
  return { durationInFrames: Math.ceil(end * EDL.fps), props: { ...props, audioSeconds } };
};

const CompShotView04: React.FC<{ shot: CompShot }> = ({ shot }) => {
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

const ShotView: React.FC<{ shot: Shot04 }> = ({ shot }) => {
  switch (shot.kind) {
    case "comp":
      return <CompShotView04 shot={shot} />;
    case "flow":
      return <FlowShotView02 shot={shot} file={shot.file ?? null} />;
    case "media": {
      const f = shot.file ?? null;
      return <MediaShotView shot={f ? { ...shot, isVideo: f.toLowerCase().endsWith(".mp4") } : shot} file={f} />;
    }
    case "black":
      return <BlackView variant={shot.variant} />;
    case "endscreen":
      return <EndScreenView02 shot={shot} teaser={null} />;
    default:
      return null;
  }
};

const OverlayView: React.FC<{ o: Overlay }> = ({ o }) => {
  const C = COMPONENTS04[o.component];
  if (!C) throw new Error(`Unknown overlay component ${o.component} (${o.id})`);
  return (
    <TimeRemap offset={o.offset} rate={1} compSeconds={o.end - o.start + o.offset}>
      <C {...o.props} />
    </TimeRemap>
  );
};

const FadeIn: React.FC<{ seconds: number; children: React.ReactNode }> = ({ seconds, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (!seconds) return <>{children}</>;
  const o = interpolate(frame, [0, seconds * fps], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return <AbsoluteFill style={{ opacity: o }}>{children}</AbsoluteFill>;
};

// The "Reconstruction" tag sits on the first AI shot of each run for 3.5 s (shots.md rule: held >= 3 s).
const RECON_SECONDS = 3.5;

export const Episode04: React.FC<Episode04Props> = ({ audioSrc }) => {
  const { fps, durationInFrames } = useVideoConfig();
  const f = (s: number) => Math.round(s * fps);
  const shots = EDL.shots as Shot04[];
  return (
    <EpisodeFinishContext.Provider value={{ embedded: true, clean: true }}>
      <AbsoluteFill style={{ backgroundColor: "#000" }}>
        {shots.map((s, i) => {
          const from = f(s.start);
          const next = shots[i + 1];
          const tail = next && next.xfade ? f(next.xfade) : 0;
          const dur = Math.min(f(s.end) - from + tail, durationInFrames - from);
          if (dur <= 0) return null;
          return (
            <Sequence key={s.id} from={from} durationInFrames={dur} name={`${s.id} #${s.row} · ${s.note}`}>
              <FadeIn seconds={s.xfade ?? 0}>
                <ShotView shot={s} />
              </FadeIn>
            </Sequence>
          );
        })}
        {EDL.overlays.map((o) => {
          const from = f(o.start);
          const dur = f(o.end) - from;
          if (dur <= 0) return null;
          return (
            <Sequence key={o.id} from={from} durationInFrames={dur} name={`overlay ${o.id} · ${o.composition}`}>
              <OverlayView o={o} />
            </Sequence>
          );
        })}
        {shots.map((s) => {
          const from = f(s.start);
          if (s.recon) {
            const dur = Math.min(f(Math.min(s.end - s.start, RECON_SECONDS)), durationInFrames - from);
            return dur > 0 ? (
              <Sequence key={`r-${s.id}`} from={from} durationInFrames={dur} name={`reconstruction ${s.id}`}>
                <ReconstructionTag />
              </Sequence>
            ) : null;
          }
          if (s.label) {
            const dur = Math.min(f(s.end) - from, durationInFrames - from);
            return dur > 0 ? (
              <Sequence key={`l-${s.id}`} from={from} durationInFrames={dur} name={`label ${s.id}`}>
                <Caption text={s.label} />
              </Sequence>
            ) : null;
          }
          return null;
        })}
        <Dips dips={EDL.dips} />
        <Vignette strength={0.45} force />
        <Grain opacity={0.045} force />
      </AbsoluteFill>
      <Audio src={staticFile(audioSrc)} />
    </EpisodeFinishContext.Provider>
  );
};
