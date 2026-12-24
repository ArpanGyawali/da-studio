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

## Added on episode 05 (Dec 2026; worked example: `episodes/05-ba-5390/factcheck.md`)
- **Quotes are checked in the original article, not a copy or a summary.** A line known only from notes or a
  retelling stays `[VERIFY Sxx]` and counts as a blocker. When someone reads the original, record in `sources.md` the
  date it was read, the URL and exactly which points it confirmed; only then remove the tag. If the creator has said
  not to open a site, do not open it or copies of it: ask who will read it.
- **Lines from a memoir or a later interview are recollection.** The script attributes them ("as he later
  recalled", "by his own later account") and the on-screen attribution is in `shots.md`. A reason or motive that
  appears only in later tellings is never stated as what the official report found.
- **Unnamed people stay unnamed.** If the official report does not name someone (ep05: the engineer), check that
  the script, `dossier.md`, `research/`, `factcheck.md`, `shots.md` and the publish texts do not name them either.
- **Log differences between accounts.** Where the official record and a personal account disagree (ep05: 22 or 18
  minutes; crew names), write both in `sources.md`, say which the script uses, and give the creator the sourced
  answer for comments.
- **Do not put words in a real person's mouth.** An instruction, order or thought nobody recorded is an invented
  event (ep05: nothing says the co-pilot told the crew to hold on).
- **Keep "optional polish" separate from required fixes.** Fix only clear factual errors, minimally, and list every
  change under "Changes made to script.md after this check". Wording improvements go in their own list and are
  applied only when the creator approves each one.
- **Spare variants.** If a line rests on a source still being verified, write a fallback line that needs only
  verified sources, check both, and say which track is the one to use once the source is read.
- After any later script change, add a dated update at the top of `factcheck.md` with the new counts and verdict.
