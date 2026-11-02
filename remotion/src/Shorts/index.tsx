import React from "react";
import { Composition, Folder } from "remotion";
import s1 from "../../../episodes/01-everest-1996/shorts/timelines/short1_rule.json";
import s2 from "../../../episodes/01-everest-1996/shorts/timelines/short2_bottles.json";
import s3 from "../../../episodes/01-everest-1996/shorts/timelines/short3_leftfordead.json";
import s4 from "../../../episodes/01-everest-1996/shorts/timelines/short4_lopsang.json";
import { V } from "./layout";
import { Short, shortMetadata } from "./Short";
import type { ShortTimeline } from "./types";

// Episode 01 Shorts (vertical 1080x1920, 30 fps). One composition per Short, each
// driven by its timeline JSON; Root.tsx mounts this folder with a single line.
const SHORTS = [s1, s2, s3, s4] as unknown as ShortTimeline[];

export const ShortsCompositions: React.FC = () => (
  <Folder name="Ep01-Shorts">
    {SHORTS.map((t) => (
      <Composition
        key={t.id}
        id={t.id}
        component={Short}
        width={V.W}
        height={V.H}
        fps={t.fps}
        durationInFrames={Math.ceil(t.duration * t.fps)}
        calculateMetadata={shortMetadata}
        defaultProps={{ timeline: t, previewNarration: true, showSafe: false }}
      />
    ))}
  </Folder>
);
