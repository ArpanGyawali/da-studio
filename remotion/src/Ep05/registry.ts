import type React from "react";
import { Quote04 } from "../Ep04/Cards04";
import { Airfield, Final3D } from "./Airfield";
import { BoltCompare, BoltNut, BoltPhoto, Countersink, Drawer, ThreeBolts, TorqueScale } from "./Bolts";
import { Cues, Eighty7, EmptyFrame, Fiche, Fleet, Lines05, Roster, ShiftRisk, Stamp05, TechLog, TwoNights } from "./Cards05";
import { Attitude, Decomp, FlightDeck, GearFlap, SideCut } from "./FlightDeck";
import { Arc05, Clock27, Descent, Hud05, TempLabel } from "./Hud";
import { Map3D } from "./Map3D";
import { Approach, Route05, Runways, Sector } from "./Maps";
import { Radio05, Sentence, Title05 } from "./Radio";
import { Ninety, Pressure } from "./Windscreen";

// Episode 05: component name (items05.ts `component`, visuals/ep05_props.json) -> component.
// eslint-disable-next-line @typescript-eslint/no-explicit-any
export const COMPONENTS05: Record<string, React.FC<any>> = {
  // bolts
  BoltPhoto,
  ThreeBolts,
  BoltNut,
  BoltCompare,
  Countersink,
  Drawer,
  TorqueScale,
  // windscreen
  Ninety,
  Pressure,
  // radio / words
  Radio05,
  Sentence,
  Title05,
  // HUD and clocks
  Hud05,
  TempLabel,
  Clock27,
  Arc05,
  Descent,
  Stamp05,
  // flight deck
  FlightDeck,
  SideCut,
  Decomp,
  Attitude,
  GearFlap,
  // maps
  Sector,
  Route05,
  Runways,
  Approach,
  Airfield,
  Final3D,
  Map3D,
  // cards
  Quote04, // shared quote card (Ep04): the Ogden recollection cards and "I want to eat"
  ShiftRisk,
  Lines05,
  Cues,
  Eighty7,
  Fleet,
  TwoNights,
  EmptyFrame,
  Fiche,
  TechLog,
  Roster,
};
