import type React from "react";
import { ChapterCard } from "../ChapterCard/ChapterCard";
import { OxygenCache, RopePlan, SouthColNight } from "../Diagrams/Diagrams";
import { EndScreen, FootageLabel, LowerThird, SubscribeTag } from "../Extras/Extras";
import { HeartRate, HypothermiaStages } from "../Hypothermia/Hypothermia";
import { MountainProfile } from "../MountainProfile/MountainProfile";
import { NamesOneByOne, ProfileCard, SherpaRoll } from "../Names/Names";
import {
  BarsOverlay,
  HypoOverlay,
  OxygenHUD,
  ResearchLabel,
  StatOverlay,
} from "../Overlays/Overlays";
import { QuoteCard } from "../QuoteCard/QuoteCard";
import { RadioCall } from "../RadioCall/RadioCall";
import { RouteMap } from "../RouteMap/RouteMap";
import {
  CompareBars,
  CounterCard,
  DayDial,
  DotGrid,
  StopwatchCard,
} from "../Stats/Stats";
import { ClockCard, StoryClockHUD } from "../StoryClock/StoryClock";
import { TurnaroundTimeline } from "../TurnaroundTimeline/TurnaroundTimeline";
import { TwoAccounts } from "../TwoAccounts/TwoAccounts";

// Component name (as written in Root.tsx) -> component. The edit decision list
// (episodes/01-everest-1996/edit/edl.json) names a component and carries its full
// props, so every card renders sharp at full resolution inside the episode.
// eslint-disable-next-line @typescript-eslint/no-explicit-any
export const COMPONENTS: Record<string, React.FC<any>> = {
  ChapterCard,
  BarsOverlay,
  ClockCard,
  CompareBars,
  CounterCard,
  DayDial,
  DotGrid,
  EndScreen,
  FootageLabel,
  HeartRate,
  HypoOverlay,
  HypothermiaStages,
  LowerThird,
  MountainProfile,
  NamesOneByOne,
  OxygenCache,
  OxygenHUD,
  ProfileCard,
  QuoteCard,
  RadioCall,
  ResearchLabel,
  RopePlan,
  RouteMap,
  SherpaRoll,
  SouthColNight,
  StatOverlay,
  StopwatchCard,
  StoryClockHUD,
  SubscribeTag,
  TurnaroundTimeline,
  TwoAccounts,
};
