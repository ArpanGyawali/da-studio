import type React from "react";
import { SubscribeTag } from "../Extras/Extras";
import { Calendar04, Card04, Comment04, DepartureBoard, LensCard04, LensSteps04, Quote04, Remembrance04, SweetsDots, Tag04, TitleCard04 } from "./Cards04";
import { AltitudeDrop, CanopySection, OneOf92 } from "./Graphics";
import { ColdOpenHook } from "./Hook";
import { InjuryPOV } from "./InjuryPOV";
import { RegionMap } from "./RegionMap";
import { TrekBeat } from "./TrekBeat";
import { TrekMap } from "./TrekMap";
import { JourneyStrip, TerrainFlyIn, TwoLessons } from "./Trials";
import { Waterline } from "./Waterline";

// Episode 04: component name (items04.ts `component`, visuals/ep04_props.json) -> component.
// The step-5 edit (Ep04Edit) looks components up here by name and passes the JSON props.
// eslint-disable-next-line @typescript-eslint/no-explicit-any
export const COMPONENTS04: Record<string, React.FC<any>> = {
  // G1–G4, trials
  OneOf92,
  AltitudeDrop,
  CanopySection,
  TrekMap,
  TwoLessons,
  JourneyStrip,
  TerrainFlyIn,
  ColdOpenHook,
  InjuryPOV,
  // cards and tags
  Quote04,
  Tag04,
  TitleCard04,
  Card04,
  Calendar04,
  DepartureBoard,
  SweetsDots,
  LensCard04,
  LensSteps04,
  Comment04,
  Remembrance04,
  SubscribeTag,
  // maps
  TrekBeat,
  RegionMap,
  Waterline,
};
