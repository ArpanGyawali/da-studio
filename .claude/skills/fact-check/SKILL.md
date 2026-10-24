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
