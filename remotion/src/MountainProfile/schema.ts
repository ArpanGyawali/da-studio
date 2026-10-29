import { z } from "zod";

const clockTime = z
  .string()
  .regex(/^([01]\d|2[0-3]):[0-5]\d$/, "Use 24-hour HH:MM, e.g. 14:00");

// A named place on the summit ridge. `level` is its vertical position on the
// chart (0 = bottom guide line, 1 = summit). Derive it from sourced heights when
// they exist; otherwise it is ordering only and `altitudeText` stays empty, so no
// unsourced number is ever printed.
export const waypointSchema = z.object({
  id: z.string(),
  label: z.string(),
  level: z.number().min(0).max(1),
  // Printed next to the label, e.g. "8,848 m". Only for sourced heights.
  altitudeText: z.string().optional(),
});

// One sourced moment in a person's day.
export const profileEventSchema = z.object({
  time: clockTime,
  // Later report of the same moment when sources disagree: drawn as a soft range.
  timeLate: clockTime.optional(),
  // Waypoint id. Omit and give `level` when the source names no place.
  at: z.string().optional(),
  level: z.number().min(0).max(1).optional(),
  // The source gives no place, only a time (or only "just in sight"): the dot is
  // drawn soft (halo, no hard core) at this point.
  softPlace: z.boolean().optional(),
  // arrive = seen/located here; summit = reached the top; turn = turned (or left)
  // and went down from here.
  kind: z.enum(["arrive", "summit", "turn"]),
  // The second label line while this is the person's latest event,
  // e.g. "2:10 or 2:15 pm", "after 3 pm", "turned back ~11:30".
  label: z.string(),
  // Overrides the person's labelSide while this is the latest event.
  labelSide: z.enum(["above", "below"]).optional(),
});

export const personSchema = z.object({
  id: z.string(),
  name: z.string(),
  color: z.string(),
  events: z.array(profileEventSchema).min(1),
  // Sourced lower bound for how long the person stayed at the last event's
  // place (e.g. Hall waited until Hansen arrived): solid glowing trail until then,
  // a fading dashed one after it.
  holdUntil: clockTime.optional(),
  // Large line drawn above the hold trail once the clock reaches `holdLabelFrom`.
  holdLabel: z.string().optional(),
  holdLabelFrom: clockTime.optional(),
  labelSide: z.enum(["above", "below"]).optional(),
  // "right" (default): label starts at the dot; "left": label ends at the dot.
  labelAlign: z.enum(["left", "right"]).optional(),
});

export const mountainProfileSchema = z.object({
  kicker: z.string(),
  // Chart x-axis (fixed across phases so the cuts read as one graphic).
  axisFrom: clockTime,
  axisTo: clockTime,
  // The big clock runs clockFrom -> clockTo, starting at `startAt` seconds and
  // arriving at `holdFrom` seconds, then holds. `pace` adds intermediate
  // {at seconds, clock} keys to sync with narration.
  clockFrom: clockTime,
  clockTo: clockTime,
  startAt: z.number().min(0).optional(),
  holdFrom: z.number().min(0).optional(),
  pace: z.array(z.object({ at: z.number(), clock: clockTime })).optional(),
  turnaroundTime: clockTime,
  turnaroundLabel: z.string(),
  // Mandatory disputed-fact tag (e.g. "some recalled 2 pm"); pops in at hedgeAt s.
  turnaroundHedge: z.string().min(1),
  hedgeAt: z.number().min(0).optional(),
  // Stronger red tint on the time past the turnaround.
  emphasiseGap: z.boolean().optional(),
  waypoints: z.array(waypointSchema).min(2),
  people: z.array(personSchema),
  // ids of people drawn in this phase (default: all).
  visible: z.array(z.string()).optional(),
  durationSeconds: z.number().positive(),
});

export type MountainProfileProps = z.infer<typeof mountainProfileSchema>;
export type ProfilePerson = z.infer<typeof personSchema>;
export type ProfileEvent = z.infer<typeof profileEventSchema>;
