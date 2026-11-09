import React from "react";
import { Composition, Folder, Still } from "remotion";
import s1 from "../../../episodes/02-manaslu-2022/shorts/timelines/s1_saidno.json";
import s1hi from "../../../episodes/02-manaslu-2022/shorts/timelines/s1_saidno_hi.json";
import s2 from "../../../episodes/02-manaslu-2022/shorts/timelines/s2_sixmetres.json";
import s2hi from "../../../episodes/02-manaslu-2022/shorts/timelines/s2_sixmetres_hi.json";
import s3 from "../../../episodes/02-manaslu-2022/shorts/timelines/s3_twonames.json";
import s3hi from "../../../episodes/02-manaslu-2022/shorts/timelines/s3_twonames_hi.json";
import s4 from "../../../episodes/02-manaslu-2022/shorts/timelines/s4_twoways.json";
import s4hi from "../../../episodes/02-manaslu-2022/shorts/timelines/s4_twoways_hi.json";
import s5 from "../../../episodes/02-manaslu-2022/shorts/timelines/s5_fixer.json";
import s5hi from "../../../episodes/02-manaslu-2022/shorts/timelines/s5_fixer_hi.json";
import { CoverS2, CoverS5 } from "./CoverAI";
import { CoverS1 } from "./CoverS1";
import { V } from "./layout";
import { Ep02Short, Ep02ShortCover, ep02ShortMetadata } from "./Short";
import type { Ep02ShortTimeline } from "./types";

// Episode 02 Shorts (vertical 1080x1920, 30 fps; four since 9 Nov: ③ merges "Same hour" + "The smiling Buddha") + a 1080x1920 cover still per Short.
const SHORTS = [s1, s1hi, s2, s2hi, s3, s3hi, s4, s4hi, s5, s5hi] as unknown as Ep02ShortTimeline[];

export const ShortsEp02Compositions: React.FC = () => (
  <Folder name="Ep02-Shorts">
    {SHORTS.map((t) => (
      <Composition
        key={t.id}
        id={t.id}
        component={Ep02Short}
        width={V.W}
        height={V.H}
        fps={t.fps}
        durationInFrames={Math.ceil(t.duration * t.fps)}
        calculateMetadata={ep02ShortMetadata}
        defaultProps={{ timeline: t, showSafe: false }}
      />
    ))}
    {SHORTS.map((t) => (
      <Still key={`${t.id}-Cover`} id={`${t.id}-Cover`} component={Ep02ShortCover} width={V.W} height={V.H} defaultProps={{ timeline: t }} />
    ))}
    <Still id="Ep02-Short-1-SheSaidNo-Cover-v2" component={CoverS1} width={V.W} height={V.H} />
    <Still id="Ep02-Short-2-SixMetres-Cover-v2" component={CoverS2} width={V.W} height={V.H} />
    <Still id="Ep02-Short-4-TwoWays-Cover-v2" component={CoverS5} width={V.W} height={V.H} />
  </Folder>
);
