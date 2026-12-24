---
name: post-mortem
description: After an episode is published, turn its YouTube Studio numbers into 3 concrete changes for the next episode. Use at day 7 and day 28 after a long video goes live, or when the creator pastes analytics.
---

# Post-mortem

Goal: every episode teaches the next one from real data, not from guesses.

## Inputs
- `episodes/NN/publish/analytics.md` (copy from `episodes/_template/publish/analytics.md`). The creator fills the numbers from YouTube Studio or pastes screenshots/exports. Never invent a number; leave a cell blank if it is missing.
- `episodes/NN/script.md` (line IDs and times), `edit/chapters.txt`, `edit/edl_table.md`.
- The previous episodes' `analytics.md`, for comparison.

## Steps
1. Check the table is filled for the right checkpoint (day 7 or day 28). List the missing cells and ask for them once.
2. **Packaging.** Compare CTR by traffic source (Browse, Suggested, Search) with earlier episodes. Record the Test & Compare winner and what made it different (image type, words, number, face or no face).
3. **First minute.** Note the % still watching at 0:30 and 1:00. Quote the script lines at the steepest drop in 0:00–1:00.
4. **Dips and bumps.** For each of the 3 biggest dips and 3 biggest bumps on the retention graph, map the timestamp to the script line ID and the shot. Classify the cause: background or explanation, ask/interruption, repetition, confusion (too many names), a silence or reveal (bump), a decision (bump).
5. **Asks.** Check the curve right after the mid-video subscribe line and the closing line. Did viewers leave there?
6. **Ending.** Note where viewers leave after the climax, and how many of the closing moves they saw.
7. **Hindi.** Hindi audio-track share of watch time; Hindi-region traffic. If under ~5% after 28 days, flag the dub effort for a creator decision.
8. Write `## Changes for the next episode` in analytics.md: exactly 3, each with the evidence (timestamp + number) and the rule or skill it touches. Ranked by expected effect.
9. If one change contradicts a rule in CLAUDE.md or the playbook, write it as a proposal for the creator. Never edit the house rules yourself.

## Rules
- Relative, not absolute: a small channel's numbers swing. Compare like with like (same day count, same traffic source).
- A single episode is a hint; a pattern across 2–3 episodes is a rule candidate.
- Keep it under one page.

## The opening comes first (creator, 24 Dec 2026)

Before anything else, read the retention curve at 0:10, 0:30, 1:00 and 2:00 and compare with the targets (80 % at
0:30, 70 % at 1:00, 60 % at 2:00) and with the table in `docs/opening_retention.md`. Add the episode's column to that
table. For every drop of more than 5 points inside 15 seconds, name the script line and the picture on screen, and say
which of the opening rules (script-writer skill, "The first two minutes") it broke. Split by traffic source: Browse
viewers leave earliest and show whether the first frame matched the thumbnail. At least one of the three changes for
the next episode must be about the first two minutes until the targets are met twice in a row.