import type React from "react";
import { ChapterCard } from "../ChapterCard/ChapterCard";
import {
  Altimeter,
  Bars,
  CampLadder,
  Columns,
  DotsOfTotal,
  Ep02LowerThird,
  FactCard,
  Memorial,
  NewsCard,
  PlaceLabel,
  SpeckOverlay,
  TextCard,
  TimeTags,
  Timeline,
} from "../Ep02/Cards";
import { LensExperience, LensSigns, LensTitle, WefFrame } from "../Ep02/Lens";
import { Ridge } from "../Ep02/Ridge";
import { TerrainSplit } from "../Ep02/Terrain";
import { EndScreen, FootageLabel, SubscribeTag } from "../Extras/Extras";

// Component name (as used in episodes/02-manaslu-2022/edit/build_edl.py) -> component.
// The EDL carries each composition's full props, so cards render sharp inside the cut.
// eslint-disable-next-line @typescript-eslint/no-explicit-any
export const COMPONENTS02: Record<string, React.FC<any>> = {
  Altimeter,
  Bars,
  CampLadder,
  ChapterCard,
  Columns,
  DotsOfTotal,
  EndScreen,
  Ep02LowerThird,
  FactCard,
  FootageLabel,
  LensExperience,
  LensSigns,
  LensTitle,
  Memorial,
  NewsCard,
  PlaceLabel,
  Ridge,
  SpeckOverlay,
  SubscribeTag,
  TerrainSplit,
  TextCard,
  TimeTags,
  Timeline,
  WefFrame,
};
