// Shared altitude numbers for the cold-open counter (Ep04-ColdOpenHook) and G1 (Ep04-AltitudeDrop).
// No imports: items04.ts (pure data) reads these too.
// Honest framing: the break-up height is given as "about 3,000 m" (estimates vary), so every
// number on screen carries "~" and the counter is labelled approximate. The frozen value is
// what ~14 s of falling from ~3,000 m would give at roughly terminal speed (~50 m/s): plausible,
// not a measured figure.
export const ALT_START_M = 3000;
export const ALT_FROZEN_M = 2250; // the hook freezes here at the cut; G1 resumes from it

export const fmtAlt = (m: number) => `~${Math.max(0, Math.round(m / 10) * 10).toLocaleString("en-US")} m`;
