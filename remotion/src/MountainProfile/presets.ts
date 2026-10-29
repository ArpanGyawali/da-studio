import { COLORS } from "../brand/theme";
import type { MountainProfileProps, ProfilePerson } from "./schema";

// Summit day, 10 May 1996. Every time below is in episodes/01-everest-1996/
// dossier.md (timeline + "Disputed facts") and sources.md; ids in comments.
//
// Vertical placement (level, 0 = Balcony guide, 1 = summit):
// - Summit 8,848 m: Patterson map (as in Ep01-RouteMap-Ascent), printed.
// - Balcony 27,500 ft (S1, dossier timeline 5:30 am) = level 0, not printed.
// - South Summit ~8,700 m (dossier people table, S10/S11) -> (8700-8382)/(8848-8382)
//   = 0.68, not printed.
// - Hillary Step: no sourced height; placed between South Summit and summit for
//   ordering only, no number printed.
export const summitDayWaypoints: MountainProfileProps["waypoints"] = [
  { id: "summit", label: "Summit", level: 1, altitudeText: "8,848 m" },
  { id: "hillaryStep", label: "Hillary Step", level: 0.85 },
  { id: "southSummit", label: "South Summit", level: 0.68 },
  { id: "balcony", label: "Balcony", level: 0 },
];

export const summitDayPeople: ProfilePerson[] = [
  {
    // S1 p9 (+S7): "By 11:30 A.M." worried; turned around. Where is not sourced,
    // so the dot is soft and sits on the ridge with no waypoint.
    id: "turnedBack",
    name: "Hutchison, Taske,\nKasischke",
    color: COLORS.cold,
    events: [
      {
        time: "11:30",
        level: 0.4,
        softPlace: true,
        kind: "turn",
        label: "turned back ~11:30",
      },
    ],
  },
  {
    // S1 p1: left the summit at 1:17 by his own watch.
    id: "krakauer",
    name: "Jon Krakauer",
    color: COLORS.ice,
    events: [{ time: "13:17", at: "summit", kind: "turn", label: "left 1:17 pm" }],
  },
  {
    // S1: 2:10 pm; S11: 2:15 pm (dossier "Disputed facts").
    // S1: waited more than an hour; Hansen on top "after 3 P.M." -> hold to 15:00
    // is the lower bound, dashed after that.
    id: "hall",
    name: "Rob Hall",
    color: COLORS.amber,
    events: [
      {
        time: "14:10",
        timeLate: "14:15",
        at: "summit",
        kind: "summit",
        label: "2:10 or 2:15 pm",
      },
    ],
    holdUntil: "15:00",
    holdLabel: "waited more than an hour",
    holdLabelFrom: "15:20",
  },
  {
    // S6/S11: 2:30 radio call, Hansen "just in sight" (no place: soft dot just
    // below the summit). S1 p11: summit "after 3 P.M." (lower bound only).
    id: "hansen",
    name: "Doug Hansen",
    color: COLORS.warm,
    events: [
      {
        time: "14:30",
        level: 0.93,
        softPlace: true,
        kind: "arrive",
        label: "2:30 “just in sight”",
        labelSide: "below",
      },
      { time: "15:00", at: "summit", kind: "summit", label: "after 3 pm" },
    ],
  },
  {
    // S12 ~3:15 pm vs S1 ~3:30 pm (dossier "Disputed facts").
    id: "fischer",
    name: "Scott Fischer",
    color: COLORS.iceDim,
    labelSide: "below",
    events: [
      {
        time: "15:15",
        timeLate: "15:30",
        at: "summit",
        kind: "summit",
        label: "~3:15 or 3:30 pm",
      },
    ],
  },
];

const base = {
  kicker: "10 May 1996",
  axisFrom: "11:00",
  axisTo: "16:00",
  turnaroundTime: "13:00",
  turnaroundLabel: "Turnaround",
  turnaroundHedge: "some recalled 2 pm",
  waypoints: summitDayWaypoints,
  people: summitDayPeople,
} satisfies Partial<MountainProfileProps>;

// s045 (4:48, 6.9 s): "The rule said one o'clock. Some on the mountain had heard
// two. The accounts don't agree." 1 pm lands on "one o'clock", the hedge tag on
// "heard two", Hall on top at 5.0 s, then hold.
export const summitDayPhase1: MountainProfileProps = {
  ...base,
  clockFrom: "11:00",
  clockTo: "14:10",
  startAt: 0.3,
  pace: [{ at: 1.4, clock: "13:00" }],
  holdFrom: 5.0,
  hedgeAt: 2.2,
  visible: ["turnedBack", "krakauer", "hall"],
  durationSeconds: 7,
};

// s052 (5:28, 10.6 s): "After three o'clock, Doug Hansen finally reached the
// summit. The deadline had passed. The summit had been reached. And Hall had now
// waited more than an hour." Hansen tops out on "reached the summit" (~2.7 s);
// clock stops at 3:30 pm (Fischer's later reported time) and holds.
export const summitDayPhase2: MountainProfileProps = {
  ...base,
  clockFrom: "14:10",
  clockTo: "15:30",
  startAt: 0.3,
  pace: [{ at: 2.7, clock: "15:00" }],
  holdFrom: 5.0,
  hedgeAt: 0,
  emphasiseGap: true,
  visible: ["krakauer", "hall", "hansen", "fischer"],
  durationSeconds: 10.7,
};
