import React from "react";
import { Composition, Folder } from "remotion";
import s1 from "../../../episodes/04-koepcke-lansa-508/shorts/timelines/s1_fall.json";
import s2 from "../../../episodes/04-koepcke-lansa-508/shorts/timelines/s2_water.json";
import s3 from "../../../episodes/04-koepcke-lansa-508/shorts/timelines/s3_bird.json";
import s4 from "../../../episodes/04-koepcke-lansa-508/shorts/timelines/s4_boat.json";
import s5 from "../../../episodes/04-koepcke-lansa-508/shorts/timelines/s5_voices.json";
import { V } from "../ShortsEp02/layout";
import { Ep04Short } from "./Short04";
import type { Ep04ShortTimeline } from "./types";

// Episode 04 Shorts (vertical 1080x1920, 30 fps), rebuilt from the episode EDL. Spec: shorts/shorts_spec.json.
const SHORTS = [s1, s2, s3, s4, s5] as unknown as Ep04ShortTimeline[];

export const ShortsEp04Compositions: React.FC = () => (
  <Folder name="Ep04-Shorts">
    {SHORTS.map((t) => (
      <Composition
        key={t.id}
        id={t.id}
        component={Ep04Short}
        width={V.W}
        height={V.H}
        fps={t.fps}
        durationInFrames={Math.ceil(t.duration * t.fps)}
        defaultProps={{ timeline: t, mute: false }}
      />
    ))}
  </Folder>
);
