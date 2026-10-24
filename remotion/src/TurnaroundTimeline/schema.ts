import { z } from "zod";

const clockTime = z
  .string()
  .regex(/^([01]\d|2[0-3]):[0-5]\d$/, "Use 24-hour HH:MM, e.g. 14:00");

// Every field added after v1 is optional, so older props files still render.
export const arrivalSchema = z.object({
  name: z.string(),
  time: clockTime,
  // When sources disagree, give the later report here and the bar shows the range.
  timeLate: clockTime.optional(),
  // "summit" (default) = reached the top; "left" = left the summit at this time;
  // "turnedBack" = turned around below the summit.
  kind: z.enum(["summit", "left", "turnedBack"]).optional(),
  // Replace the generated time text, e.g. "after 3 pm" or "left 1:17 pm".
  timeText: z.string().optional(),
  // Replace the generated "+1h 10m" offset. Use "" to hide it.
  offsetText: z.string().optional(),
  // Approximate time: dashed marker and a "~" in the generated text.
  approx: z.boolean().optional(),
  // The source gives only a lower bound ("after 3 pm"): draws an open arrow
  // to the right instead of a point. `time` is the bound, never a guess.
  openEnded: z.boolean().optional(),
  // Small third line under the label, e.g. the names in a group.
  note: z.string().optional(),
  // "below" puts the label under the axis (e.g. a second team).
  side: z.enum(["above", "below"]).optional(),
  // Neutral colour: not measured against this turnaround (e.g. another team's rule).
  neutral: z.boolean().optional(),
  // Row group heading in layout "rows", e.g. "Hall's team".
  group: z.string().optional(),
});

export const turnaroundTimelineSchema = z.object({
  title: z.string(),
  subtitle: z.string(),
  dayStart: clockTime,
  dayEnd: clockTime,
  turnaroundTime: clockTime,
  turnaroundLabel: z.string(),
  arrivals: z.array(arrivalSchema).min(1).max(12),
  clock: z.enum(["12h", "24h"]),
  showGapSummary: z.boolean(),
  sourceNote: z.string(),
  // --- optional extensions ---
  // Hedge printed under the turnaround time, e.g. "some recalled 2 pm".
  turnaroundHedge: z.string().optional(),
  // Replaces the computed "Last arrival +Xh" summary with sourced wording.
  summaryText: z.string().optional(),
  // Big counter from the line to the last marker, e.g. "+70 min" (cold open).
  lateCounter: z.boolean().optional(),
  // Small legend lines at the bottom left (shape key, team note).
  legend: z.array(z.string()).max(4).optional(),
  // Extra seconds of hold at the end.
  holdSeconds: z.number().min(0).max(20).optional(),
  // Film grain, vignette and spindrift from the channel brand.
  brandFx: z.boolean().optional(),
  // "axis" (default): labels stacked above/below one axis.
  // "rows": one row per climber, grouped by `group`; best for 6+ arrivals.
  layout: z.enum(["axis", "rows"]).optional(),
});

export type Arrival = z.infer<typeof arrivalSchema>;
export type TurnaroundTimelineProps = z.infer<typeof turnaroundTimelineSchema>;
