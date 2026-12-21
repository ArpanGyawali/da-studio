import {
  CalculateMetadataFunction,
  Composition,
  Folder,
  Still,
} from "remotion";
import { ChapterCard, chapterCardSchema } from "./ChapterCard/ChapterCard";
import { Thumb04, thumb04Schema } from "./Ep04/Thumb04";
import {
  Episode,
  episodeMetadata,
  episodeSchema,
} from "./Episode/Episode";
import {
  OxygenCache,
  oxygenCacheSchema,
  RopePlan,
  ropePlanSchema,
  SouthColNight,
  southColNightSchema,
} from "./Diagrams/Diagrams";
import {
  EndScreen,
  endScreenSchema,
  FootageLabel,
  footageLabelSchema,
  LowerThird,
  lowerThirdSchema,
  Thumbnail,
  thumbnailSchema,
} from "./Extras/Extras";
import {
  HeartRate,
  heartRateSchema,
  HypothermiaStages,
  hypothermiaStagesSchema,
} from "./Hypothermia/Hypothermia";
import {
  NamesOneByOne,
  namesDurationSeconds,
  namesOneByOneSchema,
  ProfileCard,
  profileCardSchema,
  SherpaRoll,
  sherpaRollDurationSeconds,
  sherpaRollSchema,
  type NamesOneByOneProps,
  type SherpaRollProps,
} from "./Names/Names";
import {
  QuoteCard,
  quoteCardSchema,
  quoteDurationSeconds,
  type QuoteCardProps,
} from "./QuoteCard/QuoteCard";
import { RadioCall, radioCallSchema } from "./RadioCall/RadioCall";
import { RouteMap, routeMapSchema } from "./RouteMap/RouteMap";
import {
  MountainProfile,
  mountainProfileSchema,
} from "./MountainProfile/MountainProfile";
import { summitDayPhase1 } from "./MountainProfile/presets";
import {
  CompareBars,
  compareBarsSchema,
  CounterCard,
  counterCardSchema,
  DayDial,
  dayDialSchema,
  DotGrid,
  dotGridSchema,
  StopwatchCard,
  stopwatchCardSchema,
} from "./Stats/Stats";
import {
  ClockCard,
  clockCardSchema,
  StoryClockHUD,
  storyClockHudSchema,
} from "./StoryClock/StoryClock";
import { TwoAccounts, twoAccountsSchema } from "./TwoAccounts/TwoAccounts";
import { durationInSeconds, HEIGHT, WIDTH } from "./TurnaroundTimeline/layout";
import { TurnaroundTimeline } from "./TurnaroundTimeline/TurnaroundTimeline";
import { ShortsCompositions } from "./Shorts";
import { ShortsEp02Compositions } from "./ShortsEp02";
import { ShortsEp04Compositions } from "./ShortsEp04";
import { ShortsEp05Compositions } from "./ShortsEp05";
import { Ep02Compositions } from "./Ep02/compositions";
import { Ep04Compositions } from "./Ep04/compositions";
import { Ep05Compositions } from "./Ep05/compositions";
import { Episode02, episode02Metadata, Episode02Review, episode02ReviewMetadata, episode02Schema } from "./Ep02Edit/Episode02";
import { Episode04, episode04Metadata, episode04Schema } from "./Ep04Edit/Episode04";
import { Episode05, episode05Metadata, episode05Schema } from "./Ep05Edit/Episode05";
import {
  turnaroundTimelineSchema,
  type TurnaroundTimelineProps,
} from "./TurnaroundTimeline/schema";
import {
  LongThumb,
  longThumbSchema,
  ShortCover,
  shortCoverSchema,
} from "./Thumbs/Thumbs";
import {
  LongThumbV3,
  longThumbV3Schema,
  ShortCoverV3,
  shortCoverV3Schema,
} from "./Thumbs/ThumbsV3";
import { Ep02Thumb, ep02ThumbDefaults, ep02ThumbMetadata, ep02ThumbSchema } from "./Thumbs/ThumbsEp02";

// Length grows with the number of arrivals.
const timelineMetadata: CalculateMetadataFunction<TurnaroundTimelineProps> = ({
  props,
}) => ({
  durationInFrames: Math.round(
    durationInSeconds(props.arrivals.length, props.holdSeconds ?? 0) * 30,
  ),
});

// Cards whose length is a prop.
const bySeconds = <T extends { durationSeconds: number }>({
  props,
}: {
  props: T;
}) => ({
  durationInFrames: Math.round(props.durationSeconds * 30),
});

// Overlays: same, and default to ProRes 4444 with alpha for the editor.
const transparentSeconds = <T extends { durationSeconds: number }>({
  props,
}: {
  props: T;
}) => ({
  durationInFrames: Math.round(props.durationSeconds * 30),
  defaultCodec: "prores" as const,
  defaultVideoImageFormat: "png" as const,
  defaultPixelFormat: "yuva444p10le" as const,
  defaultProResProfile: "4444" as const,
});

// Quote cards: length follows the text (reading time per page).
const quoteMeta: CalculateMetadataFunction<QuoteCardProps> = ({ props }) => ({
  durationInFrames: Math.round(quoteDurationSeconds(props) * 30),
});

const namesMeta: CalculateMetadataFunction<NamesOneByOneProps> = ({
  props,
}) => ({
  durationInFrames: Math.round(namesDurationSeconds(props) * 30),
});

const sherpaMeta: CalculateMetadataFunction<SherpaRollProps> = ({ props }) => ({
  durationInFrames: Math.round(sherpaRollDurationSeconds(props) * 30),
});

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Folder name="Episodes">
        {/* The finished cut: shots, overlays and dips from
            episodes/01-everest-1996/edit/edl.json (built by edit/build_edl.py).
            Length follows the audio file; swap audioSrc to change the mix. */}
        <Composition
          id="Ep01-Episode"
          component={Episode}
          schema={episodeSchema}
          calculateMetadata={episodeMetadata}
          durationInFrames={31050}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            audioSrc: "episodes/01/audio/ep01_mix_v10.wav",
          }}
        />
        {/* Episode 02 (Manaslu 2022): episodes/02-manaslu-2022/edit/edl.json (build_edl.py).
            audioSrc = the narration until the sound team's mix exists. */}
        <Composition
          id="Ep02-Episode"
          component={Episode02}
          schema={episode02Schema}
          calculateMetadata={episode02Metadata}
          durationInFrames={32000}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            audioSrc: "episodes/02/voice/ep02_narration_AP.mp3",
          }}
        />
        {/* Episode 04 (LANSA 508): episodes/04-koepcke-lansa-508/edit/edl.json (build_edl.py).
            audioSrc = the English VoxCPM2 narration until the sound mix exists. */}
        <Composition
          id="Ep04-Episode"
          component={Episode04}
          schema={episode04Schema}
          calculateMetadata={episode04Metadata}
          durationInFrames={27000}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            audioSrc: "episodes/04/sound/ep04_mix_v6.wav",
          }}
        />
        {/* Episode 05 (BA 5390): plan Ep05Edit/plan05.ts on voice/timeline_en_v1.csv, else the ESTIMATED edit/timeline_estimated.csv.
            audioSrc stays empty until the narration/mix exists (sound is a separate job). */}
        <Composition
          id="Ep05-Episode"
          component={Episode05}
          schema={episode05Schema}
          calculateMetadata={episode05Metadata}
          durationInFrames={28800}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{ audioSrc: "episodes/05/voice/ep05_en_v1.wav" }}
        />        {/* PRIVATE REVIEW CUT, never published: edit/edl_review.json (build_edl.py --review), watermarked. */}
        <Composition
          id="Ep02-Episode-Review"
          component={Episode02Review}
          schema={episode02Schema}
          calculateMetadata={episode02ReviewMetadata}
          durationInFrames={32000}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            audioSrc: "episodes/02/voice/ep02_narration_AP.mp3",
          }}
        />
      </Folder>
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
      <Folder name="Ep01-Everest1996">
        <Composition
          id="Ep01-Timeline-Full"
          component={TurnaroundTimeline}
          schema={turnaroundTimelineSchema}
          calculateMetadata={timelineMetadata}
          durationInFrames={600}
          fps={30}
          width={WIDTH}
          height={HEIGHT}
          defaultProps={{
            title: "10 May 1996: the summit clock",
            subtitle: "Times as each source reported them",
            dayStart: "11:00",
            dayEnd: "16:00",
            turnaroundTime: "13:00",
            turnaroundLabel: "Hall's turnaround",
            turnaroundHedge: "some recalled 2 pm",
            layout: "rows",
            arrivals: [
              {
                name: "Turned back",
                time: "11:30",
                kind: "turnedBack",
                approx: true,
                timeText: "~11:30 am",
                note: "Hutchison, Taske, Kasischke",
                group: "Hall's team",
              },
              {
                name: "Jon Krakauer",
                time: "13:17",
                kind: "left",
                timeText: "left 1:17 pm",
                note: "journalist, Hall's client",
                group: "Hall's team",
              },
              {
                name: "Rob Hall",
                time: "14:10",
                timeLate: "14:15",
                note: "expedition leader",
                group: "Hall's team",
              },
              {
                name: "Doug Hansen",
                time: "15:00",
                openEnded: true,
                timeText: "after 3 pm",
                offsetText: "+2h or more",
                note: "Hall's client",
                group: "Hall's team",
              },
              {
                name: "Anatoli Boukreev",
                time: "13:07",
                neutral: true,
                offsetText: "",
                note: "Fischer's guide",
                group: "Other teams",
              },
              {
                name: "Neal Beidleman",
                time: "13:25",
                neutral: true,
                offsetText: "",
                note: "Fischer's guide",
                group: "Other teams",
              },
              {
                name: "Charlotte Fox",
                time: "14:15",
                neutral: true,
                offsetText: "",
                note: "Fischer's client; recalled a 2 pm turnaround",
                group: "Other teams",
              },
              {
                name: "Makalu Gau",
                time: "15:00",
                approx: true,
                neutral: true,
                offsetText: "",
                note: "Taiwanese team leader",
                group: "Other teams",
              },
              {
                name: "Scott Fischer",
                time: "15:15",
                timeLate: "15:30",
                approx: true,
                neutral: true,
                offsetText: "",
                note: "Mountain Madness leader",
                group: "Other teams",
              },
            ],
            clock: "12h",
            showGapSummary: false,
            summaryText: "Hall waited more than an hour",
            legend: [
              "● summit   ◆ left the summit   ▼ turned back   ◌ approx.",
            ],
            sourceNote:
              "Sources: Krakauer, Outside, Sept 1996; Boukreev, letter, 31 Jul 1996; Fox, AAJ 1997; Himalayan Database",
          }}
        />
        {/* Elevation-vs-time profile; phase 2 = summitDayPhase2 via props. */}
        <Composition
          id="Ep01-Profile-SummitDay"
          component={MountainProfile}
          schema={mountainProfileSchema}
          calculateMetadata={bySeconds}
          durationInFrames={210}
          fps={30}
          width={WIDTH}
          height={HEIGHT}
          defaultProps={summitDayPhase1}
        />
        <Composition
          id="Ep01-Timeline-ColdOpen"
          component={TurnaroundTimeline}
          schema={turnaroundTimelineSchema}
          calculateMetadata={timelineMetadata}
          durationInFrames={300}
          fps={30}
          width={WIDTH}
          height={HEIGHT}
          defaultProps={{
            title: "10 May 1996",
            subtitle: "Rob Hall reaches the summit",
            dayStart: "12:00",
            dayEnd: "15:00",
            turnaroundTime: "13:00",
            turnaroundLabel: "Turnaround",
            turnaroundHedge: "some recalled 2 pm",
            arrivals: [{ name: "Rob Hall", time: "14:10", offsetText: "" }],
            clock: "12h",
            showGapSummary: false,
            lateCounter: true,
            holdSeconds: 1.5,
            sourceNote: "Source: Krakauer, Outside, Sept 1996",
          }}
        />
        <Composition
          id="Ep01-Timeline-TurnedBack"
          component={TurnaroundTimeline}
          schema={turnaroundTimelineSchema}
          calculateMetadata={timelineMetadata}
          durationInFrames={300}
          fps={30}
          width={WIDTH}
          height={HEIGHT}
          defaultProps={{
            title: "The rule, obeyed",
            subtitle: "Three of Hall's clients turned around",
            dayStart: "11:00",
            dayEnd: "16:00",
            turnaroundTime: "13:00",
            turnaroundLabel: "Hall's turnaround",
            turnaroundHedge: "some recalled 2 pm",
            arrivals: [
              {
                name: "Turned back",
                time: "11:30",
                kind: "turnedBack",
                approx: true,
                timeText: "~11:30 am",
                note: "Hutchison, Taske, Kasischke",
              },
            ],
            clock: "12h",
            showGapSummary: false,
            summaryText:
              "They never reached the summit. They all made it home.",
            holdSeconds: 1,
            sourceNote: "Source: Krakauer, Outside, Sept 1996",
          }}
        />
        {/* ---------------- Cold open, title and chapter cards ---------------- */}
        <Composition
          id="Ep01-ClockCard-ColdOpen"
          component={ClockCard}
          schema={clockCardSchema}
          durationInFrames={210}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            date: "10 MAY 1996",
            fromTime: "13:00",
            time: "14:10",
            hedge: "Turnaround: 1 pm (some recalled 2 pm)",
            punchline: "Seventy minutes past the deadline.",
            sourceNote:
              "Sources: Krakauer, Outside, Sept 1996; PBS FRONTLINE, 2008; Fox, AAJ 1997",
          }}
        />
        <Composition
          id="Ep01-Title"
          component={ChapterCard}
          schema={chapterCardSchema}
          calculateMetadata={bySeconds}
          durationInFrames={150}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            variant: "title",
            kicker: "Decision Altitude",
            title: "Everest 1996",
            subtitle: "The turnaround time",
            durationSeconds: 5.5,
          }}
        />
        <Composition
          id="Ep01-Chapter-1-TheRule"
          component={ChapterCard}
          schema={chapterCardSchema}
          calculateMetadata={bySeconds}
          durationInFrames={135}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            variant: "chapter",
            kicker: "Chapter 1",
            title: "The Rule",
            subtitle: "",
            durationSeconds: 4.5,
          }}
        />
        <Composition
          id="Ep01-Chapter-2-TheClimb"
          component={ChapterCard}
          schema={chapterCardSchema}
          calculateMetadata={bySeconds}
          durationInFrames={135}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            variant: "chapter",
            kicker: "Chapter 2",
            title: "The Climb",
            subtitle: "",
            durationSeconds: 4.5,
          }}
        />
        <Composition
          id="Ep01-Chapter-3-210PM"
          component={ChapterCard}
          schema={chapterCardSchema}
          calculateMetadata={bySeconds}
          durationInFrames={135}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            variant: "chapter",
            kicker: "Chapter 3",
            title: "2:10 PM",
            subtitle: "",
            durationSeconds: 4.5,
          }}
        />
        <Composition
          id="Ep01-Chapter-4-TheStorm"
          component={ChapterCard}
          schema={chapterCardSchema}
          calculateMetadata={bySeconds}
          durationInFrames={135}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            variant: "chapter",
            kicker: "Chapter 4",
            title: "The Storm",
            subtitle: "",
            durationSeconds: 4.5,
          }}
        />
        <Composition
          id="Ep01-Chapter-5-FirstLight"
          component={ChapterCard}
          schema={chapterCardSchema}
          calculateMetadata={bySeconds}
          durationInFrames={135}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            variant: "chapter",
            kicker: "Chapter 5",
            title: "First Light",
            subtitle: "",
            durationSeconds: 4.5,
          }}
        />
        <Composition
          id="Ep01-Chapter-6-Aftermath"
          component={ChapterCard}
          schema={chapterCardSchema}
          calculateMetadata={bySeconds}
          durationInFrames={135}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            variant: "chapter",
            kicker: "Chapter 6",
            title: "Aftermath",
            subtitle: "",
            durationSeconds: 4.5,
          }}
        />
        <Composition
          id="Ep01-Lens-PlanContinuation"
          component={ChapterCard}
          schema={chapterCardSchema}
          calculateMetadata={bySeconds}
          durationInFrames={150}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            variant: "lens",
            kicker: "The lens",
            title: "Plan continuation",
            subtitle: "Close to the goal. Behind the clock.",
            durationSeconds: 5,
          }}
        />
        <Composition
          id="Ep01-Lens-Hypothermia"
          component={ChapterCard}
          schema={chapterCardSchema}
          calculateMetadata={bySeconds}
          durationInFrames={150}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            variant: "lens",
            kicker: "The lens",
            title: "When cold looks like death",
            subtitle: "",
            durationSeconds: 5,
          }}
        />

        {/* ---------------- Story clock HUD (transparent overlays) ---------------- */}
        <Composition
          id="Ep01-HUD-ColdOpen"
          component={StoryClockHUD}
          schema={storyClockHudSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={240}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            date: "10 MAY 1996",
            fromTime: "14:10",
            toTime: "14:10",
            tickStart: 0,
            tickEnd: 0,
            durationSeconds: 8,
            label: "Summit",
            turnaroundTime: "13:00",
            turnaroundLabel: "1 pm",
            corner: "top-left",
          }}
        />
        <Composition
          id="Ep01-HUD-Departure"
          component={StoryClockHUD}
          schema={storyClockHudSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={240}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            date: "9 MAY 1996",
            nextDate: "10 MAY 1996",
            fromTime: "23:35",
            toTime: "00:00",
            tickStart: 1.5,
            tickEnd: 5,
            durationSeconds: 8,
            label: "South Col",
            corner: "top-left",
          }}
        />
        <Composition
          id="Ep01-HUD-SummitWait"
          component={StoryClockHUD}
          schema={storyClockHudSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={300}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            date: "10 MAY 1996",
            fromTime: "14:10",
            toTime: "15:00",
            tickStart: 1,
            tickEnd: 7,
            durationSeconds: 10,
            label: "Summit",
            endText: "AFTER 3 PM",
            turnaroundTime: "13:00",
            turnaroundLabel: "1 pm",
            corner: "top-left",
          }}
        />
        <Composition
          id="Ep01-HUD-OxygenCall"
          component={StoryClockHUD}
          schema={storyClockHudSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={240}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            date: "10 MAY 1996",
            fromTime: "16:00",
            toTime: "16:15",
            tickStart: 1,
            tickEnd: 3.5,
            durationSeconds: 8,
            label: "Above the Hillary Step",
            endText: "4:15 OR 4:31 PM",
            corner: "top-left",
          }}
        />
        <Composition
          id="Ep01-HUD-Night"
          component={StoryClockHUD}
          schema={storyClockHudSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={300}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            date: "11 MAY 1996",
            fromTime: "02:46",
            toTime: "04:43",
            tickStart: 1.5,
            tickEnd: 7,
            durationSeconds: 10,
            label: "South Summit",
            corner: "top-left",
          }}
        />
        <Composition
          id="Ep01-HUD-LastCall"
          component={StoryClockHUD}
          schema={storyClockHudSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={240}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            date: "11 MAY 1996",
            fromTime: "18:20",
            toTime: "18:20",
            tickStart: 0,
            tickEnd: 0,
            durationSeconds: 8,
            label: "South Summit",
            corner: "top-left",
          }}
        />

        {/* ---------------- Route map (CC0 relief, Tom Patterson) ---------------- */}
        <Composition
          id="Ep01-RouteMap-Ascent"
          component={RouteMap}
          schema={routeMapSchema}
          calculateMetadata={bySeconds}
          durationInFrames={420}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            image: "episodes/01/everest-3d-map-clean.jpg",
            imageWidth: 5000,
            imageHeight: 3750,
            kicker: "The route",
            title: "South Col to the summit",
            waypoints: [
              {
                name: "South Col",
                x: 2740,
                y: 1142,
                dx: 60,
                dy: 90,
                tag: "Hall's team left 11:35 pm, 9 May",
                altitude: 7906,
              },
              { name: "Balcony", x: 2555, y: 1072, dx: 130, dy: 20 },
              { name: "South Summit", x: 2478, y: 1022, dx: 110, dy: -130 },
              { name: "Hillary Step", x: 2438, y: 1015, dx: -20, dy: -140 },
              {
                name: "Summit",
                x: 2402,
                y: 1008,
                dx: -120,
                dy: -40,
                tag: "Hall: 2:10 pm",
                altitude: 8848,
              },
            ],
            annotations: [],
            cameraFrom: { x: 2450, y: 1250, zoom: 0.5 },
            cameraTo: { x: 2575, y: 1075, zoom: 1.5 },
            drawStart: 3,
            drawEnd: 10,
            // Camp IV tent on the South Col.
            camp: { at: "South Col", label: "Camp IV" },
            // Heights as printed on Patterson's map (8848 at the summit, "South
            // Col 7906"); Balcony, South Summit and Hillary Step get names only.
            altitudeScale: {
              side: "left",
              heading: "Altitude",
              caption: "942 m of climbing",
              sourceNote: "Heights as printed on Patterson's map",
            },
            durationSeconds: 14,
            credit:
              "Map: Tom Patterson, shadedrelief.com (CC0, labels removed) · Route approximate",
          }}
        />
        <Composition
          id="Ep01-RouteMap-Hansen1995"
          component={RouteMap}
          schema={routeMapSchema}
          calculateMetadata={bySeconds}
          durationInFrames={300}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            image: "episodes/01/everest-3d-map-clean.jpg",
            imageWidth: 5000,
            imageHeight: 3750,
            kicker: "Doug Hansen, 1995",
            title: "So close to the top",
            waypoints: [
              {
                name: "South Col",
                x: 2740,
                y: 1142,
                dx: 60,
                dy: 90,
                altitude: 7906,
              },
              { name: "Balcony", x: 2555, y: 1072, dx: 130, dy: 20 },
              { name: "South Summit", x: 2478, y: 1022, dx: 130, dy: -130 },
              {
                name: "Summit",
                x: 2402,
                y: 1008,
                dx: -120,
                dy: -60,
                altitude: 8848,
              },
            ],
            annotations: [
              {
                text: "1995: deep snow and the late hour turned him back 330 vertical feet below the summit",
                kind: "callout",
                at: { x: 2402, y: 1008 },
                dx: -60,
                dy: 230,
                color: "amber",
                appearAt: 3.5,
              },
            ],
            cameraFrom: { x: 2560, y: 1090, zoom: 1.1 },
            cameraTo: { x: 2540, y: 1070, zoom: 1.5 },
            drawStart: 0.8,
            drawEnd: 3,
            // Camp IV tent on the South Col.
            camp: { at: "South Col", label: "Camp IV" },
            // Heights as printed on Patterson's map (8848 at the summit, "South
            // Col 7906"); Balcony, South Summit and Hillary Step get names only.
            altitudeScale: {
              heading: "Altitude",
              caption: "942 m of climbing",
              sourceNote: "Heights as printed on Patterson's map",
              // 330 vertical feet (100.6 m) below the 8,848 m summit (S1).
              // Position only: no height is printed for it.
              marks: [
                {
                  metres: 8848 - 100.6,
                  label: "1995: turned back",
                  color: "amber",
                  appearAt: 3.5,
                },
              ],
            },
            durationSeconds: 10,
            credit:
              "Map: Tom Patterson, shadedrelief.com (CC0, labels removed) · Route approximate · Source: Krakauer, Outside, Sept 1996",
          }}
        />
        <Composition
          id="Ep01-RouteMap-Night"
          component={RouteMap}
          schema={routeMapSchema}
          calculateMetadata={bySeconds}
          durationInFrames={360}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            image: "episodes/01/everest-3d-map-clean.jpg",
            imageWidth: 5000,
            imageHeight: 3750,
            kicker: "10–11 May",
            title: "The longest half hour",
            waypoints: [
              {
                name: "South Col",
                x: 2740,
                y: 1142,
                dx: 60,
                dy: 90,
                altitude: 7906,
              },
              { name: "Balcony", x: 2555, y: 1072, dx: 130, dy: 40 },
              {
                name: "South Summit",
                x: 2478,
                y: 1022,
                dx: 200,
                dy: -60,
                tag: "4:43 am, 11 May: Hall reaches it",
              },
              {
                name: "Hillary Step",
                x: 2438,
                y: 1015,
                dx: 30,
                dy: -215,
                tag: "4:15 or 4:31 pm: Hall calls for oxygen",
              },
              {
                name: "Summit",
                x: 2402,
                y: 1008,
                dx: -120,
                dy: -60,
                altitude: 8848,
              },
            ],
            annotations: [
              {
                text: "More than 12 hours. Descending climbers usually take half an hour.",
                kind: "range",
                at: { x: 2438, y: 1015 },
                to: { x: 2478, y: 1022 },
                dx: -150,
                dy: 220,
                color: "red",
                appearAt: 4,
              },
            ],
            cameraFrom: { x: 2560, y: 1080, zoom: 1.2 },
            cameraTo: { x: 2520, y: 1060, zoom: 1.6 },
            drawStart: 0,
            drawEnd: 0,
            // Camp IV tent on the South Col.
            camp: { at: "South Col", label: "Camp IV" },
            // Heights as printed on Patterson's map (8848 at the summit, "South
            // Col 7906"); Balcony, South Summit and Hillary Step get names only.
            altitudeScale: {
              heading: "Altitude",
              caption: "942 m of climbing",
              sourceNote: "Heights as printed on Patterson's map",
            },
            durationSeconds: 12,
            credit:
              "Map: Tom Patterson, shadedrelief.com (CC0, labels removed) · Route approximate · Sources: Krakauer 1996; FRONTLINE; Himalayan Database",
          }}
        />
        <Composition
          id="Ep01-RouteMap-Rescue"
          component={RouteMap}
          schema={routeMapSchema}
          calculateMetadata={bySeconds}
          durationInFrames={330}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            image: "episodes/01/everest-3d-map-clean.jpg",
            imageWidth: 5000,
            imageHeight: 3750,
            kicker: "11 May",
            title: "So near, out of reach",
            waypoints: [
              {
                name: "South Col",
                x: 2740,
                y: 1142,
                dx: 60,
                dy: 90,
                altitude: 7906,
              },
              { name: "Balcony", x: 2555, y: 1072, dx: 130, dy: 20 },
              {
                name: "South Summit",
                x: 2478,
                y: 1022,
                dx: -40,
                dy: -170,
                tag: "Rob Hall",
              },
              {
                name: "Summit",
                x: 2402,
                y: 1008,
                dx: -120,
                dy: -40,
                altitude: 8848,
              },
            ],
            annotations: [
              {
                text: "Ang Dorje and Lhakpa Chhiri: stopped by the wind 100–200 m below him (accounts differ)",
                kind: "range",
                at: { x: 2500, y: 1036 },
                to: { x: 2522, y: 1050 },
                dx: -230,
                dy: 250,
                color: "amber",
                appearAt: 2.5,
              },
            ],
            cameraFrom: { x: 2580, y: 1090, zoom: 1.2 },
            cameraTo: { x: 2540, y: 1070, zoom: 1.6 },
            drawStart: 0,
            drawEnd: 0,
            // Camp IV tent on the South Col.
            camp: { at: "South Col", label: "Camp IV" },
            durationSeconds: 11,
            credit:
              "Map: Tom Patterson, shadedrelief.com (CC0, labels removed) · Route approximate · Sources: FRONTLINE; Himalayan Database",
          }}
        />

        {/* ---------------- Radio calls ---------------- */}
        <Composition
          id="Ep01-Radio-JustInSight"
          component={RadioCall}
          schema={radioCallSchema}
          calculateMetadata={bySeconds}
          durationInFrames={210}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            tone: "static",
            stamp: "10 May 1996 · 2:30 pm",
            stampNote: "Radio call to Base Camp",
            lines: ["Doug Hansen is “just in sight.”"],
            speaker: "Rob Hall",
            context: "on the summit",
            sourceNote: "Source: PBS FRONTLINE, Storm Over Everest, 2008",
            durationSeconds: 7,
          }}
        />
        <Composition
          id="Ep01-Radio-Oxygen"
          component={RadioCall}
          schema={radioCallSchema}
          calculateMetadata={bySeconds}
          durationInFrames={240}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            tone: "static",
            stamp: "10 May 1996 · 4:15 or 4:31 pm",
            stampNote:
              "Accounts differ: 4:15 pm (FRONTLINE, Himalayan Database) or 4:31 pm (Krakauer)",
            lines: ["He and Hansen need oxygen."],
            speaker: "Rob Hall",
            context: "above the Hillary Step (reported, not his exact words)",
            sourceNote:
              "Sources: Krakauer, Outside, Sept 1996; PBS FRONTLINE, 2008; Himalayan Database",
            durationSeconds: 8,
          }}
        />
        <Composition
          id="Ep01-Radio-KeepMoving"
          component={RadioCall}
          schema={radioCallSchema}
          calculateMetadata={bySeconds}
          durationInFrames={210}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            tone: "static",
            stamp: "11 May 1996 · 2:46 am",
            stampNote: "A broken transmission, heard by Guy Cotter on Pumori",
            lines: ["“Keep moving! Keep going!”"],
            speaker: "Unidentified voice",
            context: "it might have been Hall, saying something like this",
            sourceNote: "Source: Krakauer, Outside, Sept 1996",
            durationSeconds: 7,
          }}
        />
        <Composition
          id="Ep01-Radio-DougNotHere"
          component={RadioCall}
          schema={radioCallSchema}
          calculateMetadata={bySeconds}
          durationInFrames={240}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            tone: "static",
            stamp: "11 May 1996 · 4:43 am",
            stampNote:
              "From the South Summit, when Base Camp asked about Doug Hansen",
            lines: ["“Doug's not with us anymore; Doug's not here.”"],
            speaker: "Rob Hall",
            context: "by radio",
            sourceNote:
              "Sources: PBS FRONTLINE, The Unfolding Disaster, 2008; Krakauer, Outside, Sept 1996",
            durationSeconds: 8,
          }}
        />
        <Composition
          id="Ep01-Radio-Thermos"
          component={RadioCall}
          schema={radioCallSchema}
          calculateMetadata={bySeconds}
          durationInFrames={270}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            tone: "static",
            stamp: "11 May 1996",
            stampNote: "By radio, from the South Summit",
            lines: [
              "“Just send a couple of the boys up with a big thermos of something hot, then I'll be fine.”",
            ],
            speaker: "Rob Hall",
            context: "as two Sherpas tried to reach him",
            sourceNote: "Source: Krakauer, Outside, Sept 1996",
            durationSeconds: 9,
          }}
        />
        <Composition
          id="Ep01-Radio-JanArnold"
          component={RadioCall}
          schema={radioCallSchema}
          calculateMetadata={bySeconds}
          durationInFrames={420}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            tone: "warm",
            stamp: "11 May 1996 · 6:20 pm",
            stampNote:
              "Patched through from Base Camp to Jan Arnold in New Zealand",
            lines: [
              "“Hi, my sweetheart. I hope you're tucked up in a nice warm bed.”",
              "“I love you. Sleep well, my sweetheart. Please don't worry too much.”",
            ],
            speaker: "Rob Hall",
            context: "to his wife, Jan Arnold. His last words to her.",
            sourceNote: "Source: Krakauer, Outside, Sept 1996",
            durationSeconds: 14,
          }}
        />

        {/* ---------------- Two accounts ---------------- */}
        <Composition
          id="Ep01-TwoAccounts-Ropes"
          component={TwoAccounts}
          schema={twoAccountsSchema}
          calculateMetadata={bySeconds}
          durationInFrames={420}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "Two accounts",
            question: "Who was meant to fix the ropes?",
            left: {
              who: "Ang Dorje Sherpa",
              where: "Hall's sirdar, interviewed by PBS FRONTLINE",
              text: "We're going to fix line tomorrow morning… But next morning, he didn't come early.",
              verbatim: true,
            },
            right: {
              who: "Lopsang Jangbu Sherpa",
              where: "Fischer's sirdar, letter, Aug 1996",
              text: "Hall's team left ahead of his, so the fixing was theirs.",
              verbatim: false,
            },
            footer:
              "Either way, the ropes weren't ready. Climbers stacked up for nearly an hour.",
            sourceNote:
              "Sources: PBS FRONTLINE, 2008; Lopsang Jangbu Sherpa, letter to Outside, 11 Aug 1996; Krakauer, Outside, Sept 1996",
            durationSeconds: 14,
          }}
        />
        <Composition
          id="Ep01-TwoAccounts-Bonus"
          component={TwoAccounts}
          schema={twoAccountsSchema}
          calculateMetadata={bySeconds}
          durationInFrames={480}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "Two accounts",
            question: "Why was Lopsang short-roping Sandy Hill Pittman?",
            left: {
              who: "Two of Fischer's clients",
              where: "claims reported by Jon Krakauer, 1996",
              text: "Pittman had promised Lopsang a cash bonus.",
              verbatim: false,
            },
            right: {
              who: "Lopsang Jangbu Sherpa",
              where: "Letter, Aug 1996",
              text: "Scott Fischer did not order me, nor did Sandy Pittman offer a 'hefty' cash bonus… I made the decision to short-rope any team member who was having trouble.",
              verbatim: true,
            },
            footer:
              "Pittman denied it. Krakauer later accepted Lopsang's point in writing.",
            sourceNote:
              "Sources: Krakauer, Outside, Sept 1996; Lopsang Jangbu Sherpa, Boukreev, Krakauer, letters, MountainZone, Aug 1996",
            durationSeconds: 16,
          }}
        />
        <Composition
          id="Ep01-TwoAccounts-Sick"
          component={TwoAccounts}
          schema={twoAccountsSchema}
          calculateMetadata={bySeconds}
          durationInFrames={360}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "Two accounts",
            question: "Was Lopsang sick that day?",
            left: {
              who: "In his letter",
              where: "Lopsang Jangbu Sherpa, Aug 1996",
              text: "He denied being sick or weak that day.",
              verbatim: false,
            },
            right: {
              who: "On Krakauer's tape",
              where: "an earlier interview with Lopsang",
              text: "tired and sick",
              verbatim: true,
            },
            footer: "Both are Lopsang's own words. They don't agree.",
            sourceNote:
              "Source: Lopsang Jangbu Sherpa, Boukreev, Krakauer, letters, MountainZone, Aug 1996",
            durationSeconds: 12,
          }}
        />
        <Composition
          id="Ep01-TwoAccounts-Consulted"
          component={TwoAccounts}
          schema={twoAccountsSchema}
          calculateMetadata={bySeconds}
          durationInFrames={330}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "Two accounts",
            question: "Did Krakauer ask Lopsang before writing about him?",
            left: {
              who: "Lopsang Jangbu Sherpa",
              where: "Letter, Aug 1996",
              text: "Krakauer wrote about him without once consulting him.",
              verbatim: false,
            },
            right: {
              who: "Jon Krakauer",
              where: "Reply, Aug 1996",
              text: "They had spoken three times.",
              verbatim: false,
            },
            footer: "",
            sourceNote:
              "Source: Lopsang Jangbu Sherpa, Boukreev, Krakauer, letters, MountainZone, Aug 1996",
            durationSeconds: 11,
          }}
        />

        {/* ---------------- Stats and data ---------------- */}
        <Composition
          id="Ep01-Stat-39Summits"
          component={CounterCard}
          schema={counterCardSchema}
          calculateMetadata={bySeconds}
          durationInFrames={210}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "Rob Hall, 1990–95",
            prefix: "",
            value: 39,
            decimals: 0,
            suffix: "",
            qualifier: "",
            label: "climbers put on the summit",
            detail: "",
            detailIsQuote: false,
            visual: "summits",
            color: "amber",
            sourceNote: "Source: Krakauer, Outside, Sept 1996",
            durationSeconds: 7,
          }}
        />
        <Composition
          id="Ep01-Stat-65000"
          component={CounterCard}
          schema={counterCardSchema}
          calculateMetadata={bySeconds}
          durationInFrames={180}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "Adventure Consultants, 1996",
            prefix: "$",
            value: 65000,
            decimals: 0,
            suffix: "",
            qualifier: "",
            label: "per client",
            detail: "",
            detailIsQuote: false,
            visual: "none",
            color: "amber",
            sourceNote: "Source: Krakauer, Outside, Sept 1996",
            durationSeconds: 6,
          }}
        />
        <Composition
          id="Ep01-Stat-PayGap"
          component={CompareBars}
          schema={compareBarsSchema}
          calculateMetadata={bySeconds}
          durationInFrames={270}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "Everest, spring 1996",
            title: "The fee, and the pay",
            bars: [
              {
                label: "Hall's fee, per client",
                value: 65000,
                display: "$65,000",
                note: "Krakauer, Outside, 1996",
                color: "amber",
                openEnded: false,
              },
              {
                label: "Lopsang Jangbu Sherpa, for the expedition",
                value: 2000,
                display: "about $2,000",
                note: "his own account, Aug 1996",
                color: "cold",
                openEnded: false,
              },
            ],
            footnote:
              "Different teams: Lopsang was Scott Fischer's sirdar. Bars drawn to scale.",
            sourceNote:
              "Sources: Krakauer, Outside, Sept 1996; Lopsang Jangbu Sherpa, letters, MountainZone, Aug 1996",
            durationSeconds: 9,
          }}
        />
        <Composition
          id="Ep01-Stat-33Climbers"
          component={CounterCard}
          schema={counterCardSchema}
          calculateMetadata={bySeconds}
          durationInFrames={210}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "South Col, night of 9–10 May",
            prefix: "",
            value: 33,
            decimals: 0,
            suffix: "",
            qualifier: "",
            label: "climbers set out for the summit",
            detail: "",
            detailIsQuote: false,
            visual: "headlamps",
            color: "ice",
            sourceNote: "Source: Krakauer, Outside, Sept 1996",
            durationSeconds: 7,
          }}
        />
        <Composition
          id="Ep01-Stat-12Hours"
          component={CompareBars}
          schema={compareBarsSchema}
          calculateMetadata={bySeconds}
          durationInFrames={270}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "Hillary Step to South Summit",
            title: "The same stretch of ridge",
            bars: [
              {
                label: "Descending climbers, usually",
                value: 0.5,
                display: "half an hour",
                note: "",
                color: "cold",
                openEnded: false,
              },
              {
                label: "Rob Hall, night of 10–11 May",
                value: 12,
                display: "more than 12 hours",
                note: "",
                color: "red",
                openEnded: true,
              },
            ],
            footnote: "",
            sourceNote: "Source: Krakauer, Outside, Sept 1996",
            durationSeconds: 9,
          }}
        />
        <Composition
          id="Ep01-Stat-NTSB37"
          component={CounterCard}
          schema={counterCardSchema}
          calculateMetadata={bySeconds}
          durationInFrames={330}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "US airline accidents, 1978–1990",
            prefix: "",
            value: 37,
            decimals: 0,
            suffix: "",
            qualifier: "",
            label: "major crashes reviewed by the NTSB",
            detail:
              "the most common tactical decision error was the failure of a captain/flying pilot to take action when the situation demanded change",
            detailIsQuote: true,
            visual: "none",
            color: "amber",
            sourceNote: "Source: NTSB Safety Study NTSB/SS-94/01, 1994",
            durationSeconds: 11,
          }}
        />
        <Composition
          id="Ep01-Stat-MITStorms"
          component={CompareBars}
          schema={compareBarsSchema}
          calculateMetadata={bySeconds}
          durationInFrames={330}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "MIT Lincoln Laboratory, 1999",
            title: "Flying into the storm",
            bars: [
              {
                label: "Planes more than 15 minutes late",
                value: 51,
                display: "51%",
                note: "39 of 77 heavy-weather encounters",
                color: "red",
                openEnded: false,
              },
              {
                label: "Planes on schedule",
                value: 15,
                display: "15%",
                note: "79 of 531",
                color: "cold",
                openEnded: false,
              },
            ],
            footnote:
              "Share that flew into heavy weather when a storm was in the way, near the airport. A correlation: the authors could not say why.",
            sourceNote:
              "Source: Rhoda & Pawlak, MIT Lincoln Laboratory, Project Report NASA/A-2, 1999",
            durationSeconds: 11,
          }}
        />
        <Composition
          id="Ep01-Stat-SummitDial"
          component={DayDial}
          schema={dayDialSchema}
          calculateMetadata={bySeconds}
          durationInFrames={300}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "Everest, 1921–2006",
            title: "When they reached the top",
            caption: "Median summit time, standard routes",
            bands: [
              {
                label: "Climbers who survived",
                display: "9–10 am",
                fromHour: 9,
                toHour: 10,
                color: "cold",
              },
              {
                label: "Climbers who died after summiting",
                display: "1–2 pm",
                fromHour: 13,
                toHour: 14,
                color: "red",
              },
            ],
            footnote: "An association, not proof of cause.",
            sourceNote: "Source: Firth et al., BMJ 2008",
            durationSeconds: 10,
          }}
        />
        <Composition
          id="Ep01-Stat-183Cases"
          component={DotGrid}
          schema={dotGridSchema}
          calculateMetadata={bySeconds}
          durationInFrames={270}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "183 published cases",
            title: "Judging cold by eye",
            total: 183,
            highlighted: 95,
            figure: "51.9%",
            highlightLabel:
              "95 of 183 cases were staged correctly from the signs at the bedside",
            restLabel:
              "“Predicting core body temperature using clinical indicators is a difficult task”",
            sourceNote:
              "Source: Deslarzes et al., Scand J Trauma Resusc Emerg Med 2016",
            durationSeconds: 9,
          }}
        />
        <Composition
          id="Ep01-Stat-Wind"
          component={CounterCard}
          schema={counterCardSchema}
          calculateMetadata={bySeconds}
          durationInFrames={270}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "The storm, 10 May",
            prefix: "",
            value: 70,
            decimals: 0,
            suffix: "mph",
            qualifier: "around",
            label: "winds on the mountain",
            detail:
              "A meteorological study later estimated winds of more than 30 metres a second that afternoon.",
            detailIsQuote: false,
            visual: "wind",
            color: "ice",
            sourceNote:
              "Sources: Krakauer, Outside, Sept 1996; Moore & Semple, Bull. Amer. Meteor. Soc. 2006",
            durationSeconds: 9,
          }}
        />

        {/* ---------------- Hypothermia (educational) ---------------- */}
        <Composition
          id="Ep01-Hypothermia-Stages"
          component={HypothermiaStages}
          schema={hypothermiaStagesSchema}
          calculateMetadata={bySeconds}
          durationInFrames={360}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "Swiss staging",
            title: "What severe cold does to the body",
            stages: [
              { numeral: "I", description: "", highlight: false },
              { numeral: "II", description: "", highlight: false },
              {
                numeral: "III",
                description: "Severe: unconscious; vital signs present",
                highlight: true,
              },
              {
                numeral: "IV",
                description: "Severe: apparent death; vital signs absent",
                highlight: true,
              },
            ],
            disclaimer: "Educational illustration. Not medical advice.",
            sourceNote:
              "Source: Paal et al. (ICAR MEDCOM), Scand J Trauma Resusc Emerg Med 2016",
            durationSeconds: 12,
          }}
        />
        <Composition
          id="Ep01-Hypothermia-Heart"
          component={HeartRate}
          schema={heartRateSchema}
          calculateMetadata={bySeconds}
          durationInFrames={360}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "The lens",
            title: "As the body cools, the heart slows",
            figure: "~50%",
            figureLabel: "lower pulse rate at 28 °C body temperature",
            notes: [
              "Breathing can become so faint it's missed.",
              "Rescuers today check for signs of life for up to a full minute.",
            ],
            disclaimer: "Illustrative trace. Educational, not medical advice.",
            sourceNote:
              "Sources: Paal et al., 2016; Gray et al., 2024 (Scand J Trauma Resusc Emerg Med)",
            durationSeconds: 12,
          }}
        />

        {/* ---------------- Quotes and statements ---------------- */}
        <Composition
          id="Ep01-Quote-Hall"
          component={QuoteCard}
          schema={quoteCardSchema}
          calculateMetadata={quoteMeta}
          durationInFrames={360}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            style: "typewriter",
            kicker: "Rob Hall's rule",
            pages: [
              "With enough determination, any bloody idiot can get up this hill.",
              "The trick is to get back down alive.",
            ],
            emphasis: "get back down alive",
            attribution: "Rob Hall",
            context: "as reported by Jon Krakauer",
            sourceNote: "Source: Krakauer, Outside, Sept 1996",
            holdSeconds: 1.5,
          }}
        />
        <Composition
          id="Ep01-Quote-Hansen"
          component={QuoteCard}
          schema={quoteCardSchema}
          calculateMetadata={quoteMeta}
          durationInFrames={330}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            style: "kinetic",
            kicker: "Doug Hansen",
            pages: [
              "I want to get this thing done and out of my life.",
              "I don't want to have to come back here.",
            ],
            emphasis: "come back here",
            attribution: "Doug Hansen",
            context: "to Jon Krakauer, a couple of days before the summit bid",
            sourceNote: "Source: Krakauer, Outside, Sept 1996",
            holdSeconds: 1.5,
          }}
        />
        <Composition
          id="Ep01-Quote-Hutchison"
          component={QuoteCard}
          schema={quoteCardSchema}
          calculateMetadata={quoteMeta}
          durationInFrames={330}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            style: "typewriter",
            kicker: "11:30 am, 10 May",
            pages: [
              "It seemed increasingly unlikely that we would have any chance of summiting before the 1 P.M. turn-around time dictated by Rob.",
            ],
            emphasis: "1 P.M. turn-around time",
            attribution: "Stuart Hutchison",
            context: "one of three clients who turned back",
            sourceNote: "Source: Krakauer, Outside, Sept 1996",
            holdSeconds: 1,
          }}
        />
        <Composition
          id="Ep01-Quote-LopsangFischer"
          component={QuoteCard}
          schema={quoteCardSchema}
          calculateMetadata={quoteMeta}
          durationInFrames={600}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            style: "typewriter",
            kicker: "In his own words",
            pages: [
              "From the South Summit I physically dragged him down until he could go no further.",
              "There I waited with Scott, determined to save him or die.",
              "Finally, he threatened me to save myself, saying that if I did not go down, he would jump to his death.",
            ],
            emphasis: "",
            attribution: "Lopsang Jangbu Sherpa",
            context: "letter, August 1996, on Scott Fischer's last hours",
            sourceNote:
              "Source: Lopsang Jangbu Sherpa, letters, MountainZone, Aug 1996",
            holdSeconds: 1.5,
          }}
        />
        <Composition
          id="Ep01-Quote-Gau"
          component={QuoteCard}
          schema={quoteCardSchema}
          calculateMetadata={quoteMeta}
          durationInFrames={180}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            style: "kinetic",
            kicker: "A second account",
            pages: ["Scott, move, move!"],
            emphasis: "",
            attribution: "Makalu Gau",
            context: "describing a Sherpa dragging Fischer",
            sourceNote: "Source: PBS FRONTLINE, The Unfolding Disaster, 2008",
            holdSeconds: 1.5,
          }}
        />
        <Composition
          id="Ep01-Quote-WarmAndDead"
          component={QuoteCard}
          schema={quoteCardSchema}
          calculateMetadata={quoteMeta}
          durationInFrames={180}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            style: "kinetic",
            kicker: "A rule of rescue medicine",
            pages: ["No one is dead until warm and dead."],
            emphasis: "warm and dead",
            attribution: "",
            context: "",
            sourceNote:
              "Source: Paal et al. (ICAR MEDCOM), Scand J Trauma Resusc Emerg Med 2016",
            holdSeconds: 2,
          }}
        />
        <Composition
          id="Ep01-Quote-MadanKC"
          component={QuoteCard}
          schema={quoteCardSchema}
          calculateMetadata={quoteMeta}
          durationInFrames={240}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            style: "typewriter",
            kicker: "13 May 1996",
            pages: [
              "There was no place for us to land, but somehow, we managed and picked up the climbers.",
            ],
            emphasis: "",
            attribution: "Lt. Col. Madan K.C., Royal Nepalese Army",
            context: "on the rescue flight above the Khumbu Icefall",
            sourceNote: "Source: CNN, 13 May 1996",
            holdSeconds: 1.5,
          }}
        />
        <Composition
          id="Ep01-Statement-WeathersStood"
          component={QuoteCard}
          schema={quoteCardSchema}
          calculateMetadata={quoteMeta}
          durationInFrames={180}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            style: "statement",
            kicker: "11 May 1996",
            pages: ["Late that afternoon, Beck Weathers stood up."],
            emphasis: "stood up",
            attribution: "",
            context: "",
            sourceNote: "Source: Krakauer, Outside, Sept 1996",
            holdSeconds: 3,
          }}
        />
        <Composition
          id="Ep01-Statement-Lopsang"
          component={QuoteCard}
          schema={quoteCardSchema}
          calculateMetadata={quoteMeta}
          durationInFrames={240}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            style: "statement",
            kicker: "Lopsang Jangbu Sherpa",
            pages: [
              "21 September 1996. An avalanche on the Lhotse Face. His body was not found.",
            ],
            emphasis: "",
            attribution: "",
            context: "",
            sourceNote: "Sources: Hawley, AAJ 1997; Himalayan Database",
            holdSeconds: 2.5,
          }}
        />
        <Composition
          id="Ep01-Statement-WhatWouldYouDo"
          component={QuoteCard}
          schema={quoteCardSchema}
          calculateMetadata={quoteMeta}
          durationInFrames={180}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            style: "statement",
            kicker: "",
            pages: ["What would you have done?"],
            emphasis: "you",
            attribution: "",
            context: "",
            sourceNote: "",
            holdSeconds: 3,
          }}
        />
        <Composition
          id="Ep01-Profile-Lopsang"
          component={ProfileCard}
          schema={profileCardSchema}
          calculateMetadata={bySeconds}
          durationInFrames={240}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "Mountain Madness",
            name: "Lopsang Jangbu Sherpa",
            facts: [
              { label: "Role", value: "Sirdar, Scott Fischer's team" },
              { label: "Age", value: "23 (his own account)" },
              { label: "Oxygen", value: "Climbed without bottled oxygen" },
            ],
            sourceNote:
              "Sources: Lopsang Jangbu Sherpa, letter to Outside, 11 Aug 1996; PBS FRONTLINE, 2008",
            durationSeconds: 8,
          }}
        />

        {/* ---------------- Names and credits ---------------- */}
        <Composition
          id="Ep01-Names-EightDied"
          component={NamesOneByOne}
          schema={namesOneByOneSchema}
          calculateMetadata={namesMeta}
          durationInFrames={900}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            intro: "",
            names: [
              "Rob Hall",
              "Andy Harris",
              "Doug Hansen",
              "Yasuko Namba",
              "Scott Fischer",
              "Tsewang Smanla",
              "Dorje Morup",
              "Tsewang Paljor",
            ],
            perNameSeconds: 3.5,
            closing: "Everest, May 1996",
            sourceNote: "Sources: Himalayan Database; Hawley, AAJ 1997",
          }}
        />
        <Composition
          id="Ep01-SherpaRoll-Credits"
          component={SherpaRoll}
          schema={sherpaRollSchema}
          calculateMetadata={sherpaMeta}
          durationInFrames={1800}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            header: "The climbing Sherpas of both teams",
            names: [
              "Ang Dorje",
              "Lhakpa Chhiri",
              "Kami",
              "Ngawang Norbu",
              "Tenzing",
              "Arita",
              "Chuldum",
              "Lopsang Jangbu",
              "Ngawang Topche",
              "Tashi Tshering",
              "Ngawang Dorje",
              "Ngawang Sya Kya",
              "Ngawang Tendi",
              "“Big” Pemba",
            ],
            perNameSeconds: 1.6,
            closing: "Fourteen names.",
            closingHoldSeconds: 4,
            credits: [
              {
                heading: "Accounts and records",
                lines: [
                  "Jon Krakauer, “Into Thin Air”, Outside, September 1996",
                  "Anatoli Boukreev, letter to Outside, 31 July 1996",
                  "Lopsang Jangbu Sherpa, letter to Outside, 11 August 1996",
                  "Lopsang Jangbu Sherpa, Anatoli Boukreev, Jon Krakauer, letters, MountainZone, 1996",
                  "PBS FRONTLINE, Storm Over Everest, 2008",
                  "PBS FRONTLINE, The Unfolding Disaster, Hour-by-Hour, 2008",
                  "PBS FRONTLINE, Facts & Statistics, 2008",
                  "Charlotte Fox, “A Time to Live, A Time to Die”, AAJ 1997",
                  "Elizabeth Hawley, American Alpine Journal, 1997",
                  "The Himalayan Database",
                  "G.W.K. Moore & J.L. Semple, Bull. Amer. Meteor. Soc., 2006",
                  "CNN, 13 May 1996",
                  "Aviation Week, 7 Apr 1997",
                ],
              },
              {
                heading: "Research",
                lines: [
                  "NTSB Safety Study NTSB/SS-94/01, 1994",
                  "D.A. Rhoda & M.L. Pawlak, MIT Lincoln Laboratory, 1999",
                  "P.G. Firth et al., BMJ, 2008",
                  "P. Paal et al. (ICAR MEDCOM), Scand J Trauma Resusc Emerg Med, 2016",
                  "T. Deslarzes et al., Scand J Trauma Resusc Emerg Med, 2016",
                  "D. Gray et al., Scand J Trauma Resusc Emerg Med, 2024",
                ],
              },
              {
                heading: "Map",
                lines: [
                  "3D shaded relief map of Mount Everest: Tom Patterson, shadedrelief.com (CC0)",
                ],
              },
              {
                heading: "Photographs",
                lines: [
                  "© Vyacheslav Argenberg, CC BY 4.0",
                  "Goutam1962, CC BY-SA 4.0",
                  "Debasish biswas kolkata, CC BY-SA 4.0",
                  "AngeliSherpa, CC BY-SA 4.0",
                  "Uwe Gille, CC BY-SA 3.0",
                  "Luca Galuzzi - www.galuzzi.it, CC BY-SA 2.5",
                  "NASA / JSC (ISS022-E-37302), public domain",
                ],
              },
              {
                heading: "Reconstructions",
                lines: [
                  "Scenes marked “Reconstruction” are AI-generated and show no real person",
                ],
              },
              { heading: "Decision Altitude", lines: [""] },
            ],
            creditsSpeed: 90,
            sourceNote: "",
          }}
        />

        {/* ---------------- Diagrams and maps added after the first pass ---------------- */}
        <Composition
          id="Ep01-Diagram-RopePlan"
          component={RopePlan}
          schema={ropePlanSchema}
          calculateMetadata={bySeconds}
          durationInFrames={360}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "The plan",
            title: "The plan depended on ropes",
            plan: "Go ahead and fix lines on the steep sections, so the climbers behind wouldn't have to wait",
            sherpaA: { name: "Ang Dorje", team: "Hall's team" },
            sherpaB: { name: "Lopsang", team: "Fischer's team" },
            climbersLabel: "Climbers behind",
            failAt: 6.5,
            failText: "The ropes weren't ready.",
            sourceNote:
              "Sources: Krakauer, Outside, Sept 1996; FRONTLINE 2008 · Schematic, not to scale",
            durationSeconds: 12,
          }}
        />
        <Composition
          id="Ep01-Stat-NearlyAnHour"
          component={StopwatchCard}
          schema={stopwatchCardSchema}
          calculateMetadata={bySeconds}
          durationInFrames={270}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "The steep steps",
            value: "~1 hour",
            qualifier: "nearly an hour",
            fill: 0.94,
            line: "Climbers stacked up at the steep steps for nearly an hour while a guide fixed line.",
            color: "amber",
            sourceNote: "Sources: Krakauer, Outside, Sept 1996; FRONTLINE 2008",
            durationSeconds: 9,
          }}
        />
        <Composition
          id="Ep01-Diagram-OxygenCache"
          component={OxygenCache}
          schema={oxygenCacheSchema}
          calculateMetadata={bySeconds}
          durationInFrames={330}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "The oxygen",
            title: "Full bottles, just below them",
            place: "South Summit",
            bottleCount: 2,
            bottleLabel: "full",
            callAt: 2.8,
            callText: "The bottles there were empty.",
            callAttribution: "Andy Harris, by radio — according to Krakauer",
            callNote: "Reported words, not a quote",
            revealAt: 7.2,
            revealText: "They weren't.",
            sourceNote: "Source: Krakauer, Outside, Sept 1996 · Schematic",
            durationSeconds: 11,
          }}
        />
        <Composition
          id="Ep01-Map-SouthColNight"
          component={SouthColNight}
          schema={southColNightSchema}
          calculateMetadata={bySeconds}
          durationInFrames={450}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "The South Col, 10 May",
            title: "Lost in the whiteout",
            tentsLabel: "Tents",
            edgeLabel: "Edge of the Kangshung Face",
            pathLabel: "Beidleman's group, unable to find the tents",
            countLabel: "11 people",
            countDetail: "huddled together, waiting for a gap in the storm",
            huddleCount: 11,
            stormFrom: 1.6,
            clearAt: 10,
            clearLabel:
              "When the sky cleared around midnight, some of them staggered in.",
            schematicLabel: "Positions approximate — schematic",
            sourceNote: "Source: Krakauer, Outside, Sept 1996 · Not to scale",
            durationSeconds: 15,
          }}
        />
        <Composition
          id="Ep01-Map-HelicopterRoute"
          component={RouteMap}
          schema={routeMapSchema}
          calculateMetadata={bySeconds}
          durationInFrames={360}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            image: "episodes/01/everest-3d-map-clean.jpg",
            imageWidth: 5000,
            imageHeight: 3750,
            kicker: "13 May 1996",
            title: "The helicopter rescue",
            waypoints: [
              {
                name: "Above the Khumbu Icefall",
                x: 2600,
                y: 2475,
                dx: 110,
                dy: -110,
                tag: "about 6,000 m (reports vary)",
              },
              { name: "Base Camp", x: 2500, y: 2963, dx: 90, dy: 60 },
              { name: "", x: 150, y: 2880, dx: 0, dy: 0 },
            ],
            annotations: [],
            labels: [
              {
                text: "Pilot: Lt. Col. Madan K.C., Royal Nepalese Army",
                x: 1070,
                y: 560,
                align: "left",
                color: "ice",
                size: 32,
                appearAt: 2.8,
              },
              {
                text: "He flew out Makalu Gau and Beck Weathers",
                x: 1070,
                y: 610,
                align: "left",
                color: "ice",
                size: 30,
                appearAt: 3.6,
              },
              {
                text: "to Kathmandu",
                x: 170,
                y: 700,
                align: "left",
                color: "amber",
                size: 40,
                appearAt: 7.2,
              },
            ],
            arrowHead: true,
            cameraFrom: { x: 2400, y: 2550, zoom: 0.45 },
            cameraTo: { x: 2500, y: 2450, zoom: 0.55 },
            drawStart: 2,
            drawEnd: 7,
            durationSeconds: 12,
            credit:
              "Map: Tom Patterson, shadedrelief.com (CC0, labels removed) · Route approximate · Sources: FRONTLINE; CNN; Aviation Week",
          }}
        />
        {/* Labels over the Pexels stock footage (footage_edit.py burns them in). */}
        <Composition
          id="Ep01-FootageLabel-AmaDablam"
          component={FootageLabel}
          schema={footageLabelSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={357}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            text: "Ama Dablam, Khumbu region",
            durationSeconds: 11.9,
          }}
        />
        <Composition
          id="Ep01-FootageLabel-TrekkersQueue"
          component={FootageLabel}
          schema={footageLabelSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={280}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            text: "Illustrative footage",
            durationSeconds: 9.33,
          }}
        />
        <Composition
          id="Ep01-FootageLabel-TrekkersSetout"
          component={FootageLabel}
          schema={footageLabelSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={148}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            text: "Illustrative footage",
            durationSeconds: 4.93,
          }}
        />
        <Composition
          id="Ep01-FootageLabel-SummitRidge"
          component={FootageLabel}
          schema={footageLabelSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={231}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            text: "Illustrative footage",
            durationSeconds: 7.7,
          }}
        />
        <Composition
          id="Ep01-FootageLabel-Heli"
          component={FootageLabel}
          schema={footageLabelSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={133}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            text: "Helicopter in the Himalaya, today · illustrative",
            durationSeconds: 4.43,
          }}
        />
        <Composition
          id="Ep01-FootageLabel-Porters"
          component={FootageLabel}
          schema={footageLabelSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={142}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            text: "Illustrative footage",
            durationSeconds: 4.73,
          }}
        />
        <Composition
          id="Ep01-FootageLabel-Headlamp"
          component={FootageLabel}
          schema={footageLabelSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={268}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            text: "Illustrative footage",
            durationSeconds: 8.93,
          }}
        />
        <Composition
          id="Ep01-FootageLabel-Backpack"
          component={FootageLabel}
          schema={footageLabelSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={300}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            text: "Illustrative footage",
            durationSeconds: 10.0,
          }}
        />
        <Composition
          id="Ep01-FootageLabel-CramponsRope"
          component={FootageLabel}
          schema={footageLabelSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={92}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            text: "Illustrative footage",
            durationSeconds: 3.07,
          }}
        />
        <Composition
          id="Ep01-FootageLabel-IceAxe"
          component={FootageLabel}
          schema={footageLabelSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={122}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            text: "Illustrative footage",
            durationSeconds: 4.07,
          }}
        />
        <Composition
          id="Ep01-FootageLabel-Boudhanath"
          component={FootageLabel}
          schema={footageLabelSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={240}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            text: "Boudhanath, Kathmandu",
            durationSeconds: 8.0,
          }}
        />
      </Folder>

      <Folder name="Brand">
        <Composition
          id="Brand-StoryClockHUD"
          component={StoryClockHUD}
          schema={storyClockHudSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={240}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            date: "10 MAY 1996",
            fromTime: "14:10",
            toTime: "14:30",
            tickStart: 1,
            tickEnd: 4,
            durationSeconds: 8,
            label: "Summit",
            turnaroundTime: "13:00",
            turnaroundLabel: "1 pm",
            corner: "top-left",
          }}
        />
        <Composition
          id="Brand-LowerThird-OpenLoop"
          component={LowerThird}
          schema={lowerThirdSchema}
          calculateMetadata={transparentSeconds}
          durationInFrames={180}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            kicker: "Coming up",
            text: "The man they left for dead",
            durationSeconds: 6,
          }}
        />
        <Composition
          id="Brand-EndScreen"
          component={EndScreen}
          schema={endScreenSchema}
          durationInFrames={600}
          fps={30}
          width={1920}
          height={1080}
          defaultProps={{
            brand: "DECISION ALTITUDE",
            leftLabel: "Watch next",
            rightLabel: "Next episode",
            rightTitle: "Manaslu, 2022 — the ski down from the top",
            showGuides: false,
          }}
        />
      </Folder>

      <Folder name="Thumbnails">
        <Still
          id="Thumb-01-1PMRule"
          component={Thumbnail}
          schema={thumbnailSchema}
          width={1280}
          height={720}
          defaultProps={{
            concept: "watch",
            headline: "1 PM RULE",
            accent: "1 PM",
            image: "episodes/01/everest-south-summit-goutam1962.jpg",
          }}
        />
        <Still
          id="Thumb-02-TooLate"
          component={Thumbnail}
          schema={thumbnailSchema}
          width={1280}
          height={720}
          defaultProps={{
            concept: "headlamp",
            headline: "TOO LATE",
            accent: "LATE",
            image: "episodes/01/everest-south-summit-goutam1962.jpg",
          }}
        />
        <Still
          id="Thumb-03-2Hours"
          component={Thumbnail}
          schema={thumbnailSchema}
          width={1280}
          height={720}
          defaultProps={{
            concept: "split",
            headline: "2 HOURS",
            accent: "2",
            image: "episodes/01/everest-south-summit-goutam1962.jpg",
          }}
        />
      </Folder>
      <Folder name="Thumbnails-Ep04">
        <Still id="Thumb04-A-1Alive92" component={Thumb04} schema={thumb04Schema} width={1280} height={720}
          defaultProps={{ variant: "seat", lines: ["1 ALIVE", "OF 92"], accent: "1 ALIVE" }} />
        <Still id="Thumb04-B-FollowWater" component={Thumb04} schema={thumb04Schema} width={1280} height={720}
          defaultProps={{ variant: "map", lines: ["FOLLOW", "THE WATER"], accent: "THE WATER" }} />
        <Still id="Thumb04-C-Alone11Days" component={Thumb04} schema={thumb04Schema} width={1280} height={720}
          defaultProps={{ variant: "face", lines: ["ALONE", "11 DAYS"], accent: "11 DAYS", forest: "up" }} />
      </Folder>
      <Folder name="Thumbnails-v2">
        {(["watch", "storm", "night", "climberTime", "climberWait"] as const).map((v, i) => (
          <Still
            key={v}
            id={`Thumb2-0${i + 1}-${v}`}
            component={LongThumb}
            schema={longThumbSchema}
            width={1280}
            height={720}
            defaultProps={{ variant: v }}
          />
        ))}
        {(["rule", "bottles", "leftfordead", "lopsang"] as const).map((v, i) => (
          <Still
            key={v}
            id={`ShortCover-${i + 1}-${v}`}
            component={ShortCover}
            schema={shortCoverSchema}
            width={1080}
            height={1920}
            defaultProps={{ id: v }}
          />
        ))}
      </Folder>
      <Folder name="Thumbnails-v3">
        {(["seventy", "wait", "toolate"] as const).map((v, i) => (
          <Still
            key={v}
            id={`Thumb3-${"ABC"[i]}-${v}`}
            component={LongThumbV3}
            schema={longThumbV3Schema}
            width={1280}
            height={720}
            defaultProps={{ variant: v }}
          />
        ))}
        {(["rule_wedge", "rule_fusion", "tanks", "leftfordead", "lopsang"] as const).map((v) => (
          <Still
            key={v}
            id={`ShortCover3-${v.replace("_", "-")}`}
            component={ShortCoverV3}
            schema={shortCoverV3Schema}
            width={1080}
            height={1920}
            defaultProps={{ id: v }}
          />
        ))}
      </Folder>
      <Folder name="Thumbnails-Ep02">
        {([["A1", "fourdays"], ["A2", "fourdays_climber"], ["B", "samehour"], ["C", "sixmetres"], ["D", "fourdays_portrait"], ["C2", "sixmetres_photo"]] as const).map(([slot, v]) => (
          <Still
            key={v}
            id={`ThumbEp02-${slot}-${v.replace("_", "-")}`}
            component={Ep02Thumb}
            schema={ep02ThumbSchema}
            calculateMetadata={ep02ThumbMetadata}
            width={1280}
            height={720}
            defaultProps={{ variant: v, ...ep02ThumbDefaults }}
          />
        ))}
      </Folder>
      <ShortsCompositions />
      <ShortsEp02Compositions />
      <ShortsEp04Compositions />
      <ShortsEp05Compositions />
      <Ep02Compositions />
      <Ep04Compositions />
      <Ep05Compositions />
    </>
  );
};
