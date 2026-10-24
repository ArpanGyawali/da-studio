import { z } from "zod";

const clockTime = z
  .string()
  .regex(/^([01]\d|2[0-3]):[0-5]\d$/, "Use 24-hour HH:MM, e.g. 14:00");

export const arrivalSchema = z.object({
  name: z.string(),
  time: clockTime,
  // When sources disagree, give the later report here and the bar shows the range.
  timeLate: clockTime.optional(),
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
});

export type Arrival = z.infer<typeof arrivalSchema>;
export type TurnaroundTimelineProps = z.infer<typeof turnaroundTimelineSchema>;
