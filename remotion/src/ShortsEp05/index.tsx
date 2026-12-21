import React from "react";
import { Composition, Folder } from "remotion";
import s1 from "../../../episodes/05-ba-5390/shorts/timelines/s1_outside.json";
import s2 from "../../../episodes/05-ba-5390/shorts/timelines/s2_neverletgo.json";
import s3 from "../../../episodes/05-ba-5390/shorts/timelines/s3_talkmedown.json";
import s4 from "../../../episodes/05-ba-5390/shorts/timelines/s4_sayitagain.json";
import { V } from "../ShortsEp02/layout";
import { Ep05Short } from "./Short05";
import type { Ep05ShortTimeline } from "./types";

// Episode 05 Shorts (vertical 1080x1920, 30 fps). Four, each written as a Short. Spec: shorts/shorts_spec.json.
const SHORTS = [s1, s2, s3, s4] as unknown as Ep05ShortTimeline[];

export const ShortsEp05Compositions: React.FC = () => (
  <Folder name="Ep05-Shorts">
    {SHORTS.map((t) => (
      <Composition
        key={t.id}
        id={t.id}
        component={Ep05Short}
        width={V.W}
        height={V.H}
        fps={t.fps}
        durationInFrames={Math.ceil(t.duration * t.fps)}
        defaultProps={{ timeline: t, mute: false }}
      />
    ))}
  </Folder>
);
