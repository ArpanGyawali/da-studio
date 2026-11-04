---
name: fact-check
description: Check every factual claim in an episode script or Shorts script against the episode's sources before recording, and report anything unsupported, disputed or risky. Use after the creator's rewrite and again before publishing Shorts.
---

# Fact check

## Steps
1. Extract every factual claim from `script.md` (and `shorts/shorts.md` if present): numbers, dates, times, names, quotes, causal claims.
2. For each, find its source ID and re-open the source to confirm the exact wording or figure. Do not rely on memory or on the dossier summary. Quotes sourced only from a book can't be opened online: mark them ❌ until the creator confirms the exact wording and page number against a copy.
3. Mark each claim: ✅ supported, ⚠️ disputed (needs on-screen hedge), ❌ unsupported or wrong, 🩺 medical wording that reads like advice.
4. Check sensitive areas: blame stated as fact, names spelled correctly, no graphic description, AI-recreation disclosure needed in `shots.md`, memoir quotes framed as recollection, the second perspective actually present.
5. Write `episodes/NN-slug/factcheck.md` with a table of every ❌ and ⚠️ item and the suggested fix.

## Output
Reply with counts (✅/⚠️/❌), the list of fixes, and a clear verdict: "ready to record" only when there are no ❌ and no `[VERIFY]` left.

## Calibration (creator, 5 Nov 2026): don't be too hard
The goal is a gripping episode that is never provably wrong, not a citation audit.
- Keep, and mark ✅ "narrative, consistent": scene-setting, present-tense staging, rhetorical questions, dramatic bridges and reasonable inferences that fit the sources, even without a word-for-word citation. Paraphrase outside quotation marks is fine unless it changes the meaning.
- ❌ only for: words in quotation marks that differ in meaning from the source; wrong numbers, dates, times or names; a claim that contradicts a source; invented specific events; blame stated as fact; anything a viewer could later prove false.
- ⚠️ only for real source disagreements that still lack an on-screen hedge.
- Report the few items that truly matter first; put polish in a separate "optional" list. Suggest a fix that keeps the line's energy, not a flatter version.
