import { CalculateMetadataFunction, Composition, Folder } from "remotion";
import { durationInSeconds, HEIGHT, WIDTH } from "./TurnaroundTimeline/layout";
import { TurnaroundTimeline } from "./TurnaroundTimeline/TurnaroundTimeline";
import {
  turnaroundTimelineSchema,
  type TurnaroundTimelineProps,
} from "./TurnaroundTimeline/schema";

// Length grows with the number of arrivals.
const timelineMetadata: CalculateMetadataFunction<TurnaroundTimelineProps> = ({ props }) => ({
  durationInFrames: Math.round(durationInSeconds(props.arrivals.length) * 30),
});

export const RemotionRoot: React.FC = () => {
  return (
    <Folder name="Templates">
      {/* Placeholder data only. Episodes copy this node and fill it from sources.md. */}
      <Composition
        id="TurnaroundTimeline"
        component={TurnaroundTimeline}
        schema={turnaroundTimelineSchema}
        calculateMetadata={timelineMetadata}
        durationInFrames={450}
        fps={30}
        width={WIDTH}
        height={HEIGHT}
        defaultProps={{
          title: "Summit arrivals vs the turnaround",
          subtitle: "Example data: replace with sourced times",
          dayStart: "10:00",
          dayEnd: "18:00",
          turnaroundTime: "14:00",
          turnaroundLabel: "Agreed turnaround",
          arrivals: [
            { name: "Climber A", time: "11:45" },
            { name: "Climber B", time: "13:10" },
            { name: "Climber C", time: "13:40" },
            { name: "Climber D", time: "14:20" },
            { name: "Climber E", time: "15:00", timeLate: "15:30" },
            { name: "Climber F", time: "16:10" },
          ],
          clock: "12h",
          showGapSummary: true,
          sourceNote: "Source: S1, S2 (example)",
        }}
      />
    </Folder>
  );
};
