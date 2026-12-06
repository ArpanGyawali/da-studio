# Proposed edits to da-studio (4 Dec 2026)

> **Applied 6 Dec 2026** (creator-approved): 1, 2, 4–7, 9–12 as written; 3 and 8 updated to the later decisions (clips used once; VoxCPM2; pauses only where the picture moves). Edit 13 (ep04 packaging) is still open. Kept as a record.

For the creator to approve, then apply on Spartan. Each edit gives the **exact current text** (copy-paste find) and the **new text**. Reasons and evidence: `docs/da_studio_review.md` and `docs/craft_watch_study.md`. Every edit is independent: approve or skip each one.

**New files in this folder** (copy into the repo at the same paths):
- `docs/craft_watch_study.md`: the competitor watch-study.
- `docs/da_studio_review.md`: the review.
- `.claude/skills/post-mortem/SKILL.md`: a new skill.
- `episodes/_template/publish/analytics.md`: the analytics template.

Suggested way to apply: on Spartan, ask Claude Code "Apply repo_patch/PROPOSED_EDITS.md edits 1, 2, 4… (the ones I approved), and copy the new files." Then commit.

---

## Edit 1: CLAUDE.md, thumbnail summary line (Production playbook section)

**Find:**
```
- Thumbnails (29 Nov 2026): real photo (person and/or known mountain), 0-3 words, bright, never tell the ending, title <=55 chars that complements it, never AI scenes; Test & Compare 3 versions every upload. Full rules: playbook "Thumbnails and titles".
```
**Replace with:**
```
- Thumbnails and titles (updated 4 Dec 2026): main image = real photo, map/diagram/cutaway, or an AI image of a place or object (never an AI person, never presented as a real photo of the event); up to 4 words with a number when the story has one; bright, one focal point. Title = number or extreme fact + situation + held-back consequence, with the searched name/event where it helps; up to ~70 chars if the first 40 carry the hook; survival may be stated when it is the famous premise, never the how or the cost. Test & Compare 3 versions every upload. Full rules: playbook "Thumbnails and titles".
```

## Edit 2: CLAUDE.md, add an analytics step to the workflow

**Find:**
```
topic-scout → story-dossier → lens-finder → script-writer → (creator rewrite) → fact-check → record → visuals → edit → shorts-cutter
```
**Replace with:**
```
topic-scout → story-dossier → lens-finder → script-writer → (creator rewrite) → fact-check → record → visuals → edit → shorts-cutter → publish → post-mortem (day 7 and day 28: `publish/analytics.md`; its 3 changes feed the next script)
```

## Edit 3: CLAUDE.md, AI clip budget (AI and platform rules)

**Find:**
```
Keep them to about 15 clips per episode, each used at most twice, roughly 2 minutes of AI on screen as a guide rather than a hard cap (raised from 6–10 on 30 Oct 2026), and use them for the high-tension beats.
```
**Replace with:**
```
Keep them to about 15 clips per episode, up to ~25 when they replace generic stock that is only illustrative (updated 4 Dec 2026), each used at most twice, and use them for the high-tension beats.
```

## Edit 4: playbook §3 Picture, credits (keep a clean frame, make credits stable)

**Find:**
```
- **Clean frame:** no source lines, footnotes, "schematic" labels or photo credits on screen. KEEP: the
```
**Replace with:**
```
- **Clean frame:** no source lines, footnotes, "schematic" labels or photo credits on screen (full credits go in the
  description as well as the pinned comment, because pinned comments can disappear; 4 Dec 2026). KEEP: the
```

## Edit 5: playbook §7 Publishing, credits location

**Find:**
```
- Photo credits live in the **pinned comment** (post and pin immediately after publishing; re-post if it disappears);
  the description points to it. Description < 5,000 characters.
```
**Replace with:**
```
- Photo credits live in the **description** ("Sources & credits", author / source / licence for every item) and are
  repeated in the **pinned comment** (post and pin immediately; re-post if it disappears). If the description would pass
  5,000 characters, keep the photo credits there and move the reading list to a linked page.
```

## Edit 6: playbook, "Thumbnails and titles" rules 1, 3, 4, 8

**Find:**
```
1. **Real, not AI.** Main image = a real photo (free licence or permitted), a map or a diagram. AI scenes stay inside the video, never the thumbnail.
```
**Replace with:**
```
1. **Real or clearly illustrative.** Main image = a real photo (free licence or permitted), a map, a diagram or cutaway, or an AI image of a place or object. Never an AI person; never an AI image made to look like a real photo of the event. Breakouts in the study: an aerial island + arrow, an illustrated wreck, a route map, an aircraft cutaway with one seat circled (craft_watch_study §6).
```
**Find:**
```
3. **0-3 words**, big bold sans, readable at 168x94 px; badges count toward the limit (usually drop them).
```
**Replace with:**
```
3. **0-4 words, with the number when there is one** ("LEFT ALONE 18 YEARS", "1 SURVIVOR"), big bold sans, readable at 168x94 px; badges count toward the limit (usually drop them). Never an insider phrase the viewer cannot understand before watching.
```
**Find:**
```
4. **Never tell the ending.** No "he survived / he didn't". Show the object or moment of the decision (e.g. "ONE RADIO"), not the outcome.
```
**Replace with:**
```
4. **Never tell the cost or the how.** Survival may be stated when it is the famous premise of the story (a known sole survivor); never reveal who else lived or died, or how they got out. Show the object or moment of the decision (e.g. "ONE RADIO").
```
**Find:**
```
8. **Titles <= 55 characters**, plain English, clear subject and verb, facts checked (e.g. "day" vs "night").
```
**Replace with:**
```
8. **Titles: number or extreme fact + situation + held-back consequence**, plus the searched name or event where it helps (in the title or after a colon). Up to ~70 characters if the first 40 carry the hook. Plain English, clear subject and verb, facts checked. Do not avoid a phrase because competitors use it; it is often the search demand.
```

## Edit 7: playbook §2, closing order and the mid-video ask (as a test)

**Find:**
```
- **Mid-video spoken ask**, once, right after a big story payoff, between chapters (updated 26 Nov 2026; was: end of the first lens break):
```
**Replace with:**
```
- **Test (4 Dec 2026):** on one episode, drop the mid-video ask and compare the retention curve at that point with an episode that kept it (post-mortem). The fastest-growing channels in the study have no spoken ask.
- **Mid-video spoken ask**, once, right after a big story payoff, between chapters (updated 26 Nov 2026; was: end of the first lens break):
```

## Edit 8: script_craft.md rule 18 (Chatterbox settings) and a new silence rule

**Find:**
```
18. **Get drama from takes and settings, not from adjectives.** For Chatterbox, dramatic lines suit exaggeration ≥0.7 with cfg ~0.3, which also slows the pace. Calm lines stay at 0.5/0.5. Pick the best of several takes.
```
(the line continues with the README link; replace the whole line)
**Replace with:**
```
18. **Get drama from takes, settings and silence, not from adjectives.** Chatterbox: facts 0.35–0.45 exaggeration / cfg 0.5; scene lines 0.5–0.6 / 0.4; the decision line 0.45 / 0.3. Never above 0.7 (it speeds up and sounds performed). Pick the best of several takes. ([Chatterbox README](https://huggingface.co/ResembleAI/chatterbox/blob/refs%2Fpr%2F1/README.md); craft_watch_study §5)
18b. **Placed silence is mandatory (4 Dec 2026).** Every script carries at least: `[BEAT 2-3 s]` before the title card; `[HOLD 3-4 s]` music-only at each chapter turn; `[DROP MUSIC] [BEAT 2-5 s]` at the single worst moment; `[BEAT 1.5-5 s]` around the last line. Flat delivery is fine only with these in place: flat + fast + no pauses is what reads as machine-made (study: Fatally Curious vs Jeven / Fascinating Horror). The music bed moves: up ~6-10 dB for action, down to nothing for loss.
```

## Edit 9: script-writer skill, step 1 hook types

**Find:**
```
   - single-number constraint ("One runway. One attempt. No go-around.")
   Avoid the hook type used in the previous episode.
```
**Replace with:**
```
   - single-number constraint ("One runway. One attempt. No go-around.")
   - rule-out ("No storm. No engine failure. No hijack. One number, misread.") then a reframed question by 0:50: best for human-error aviation
   - ambiguous ordinary photo ("It looks like a holiday photo. Look at the left edge.")
   - known record → the hidden one ("Everyone knows X. Fewer know Y, which was worse.")
   Avoid the hook type used in the previous episode. Check the chosen open against the hook checklist in docs/craft_watch_study.md §2 (wrong image or number first; cost named by 0:15; one person by 0:30; the decision as a question; one thing withheld; 2-3 s silence, then the card).
```

## Edit 10: script-writer skill, step 6 titles

**Find:**
```
6. Propose 3 titles (≤55 characters, plain English, specific, curiosity gap, no clickbait lies, never the ending)
```
**Replace with:**
```
6. Propose 3 titles (number or extreme fact + situation + held-back consequence; searched name/event where it helps; ≤~70 characters with the hook in the first 40; plain English; no clickbait lies; never the cost or the how)
```

## Edit 11: script-writer skill, ending rule

**Add under "Make it gripping":**
```
- One ending: Rewind → question → silence → one memorial card → stop. The next-episode tease lives on the end screen; any coda or "one last thing" must earn its place in the post-mortem data. Prefer a bookend: return to the opening image.
```

## Edit 12: topic-scout skill, Hindi demand and the Himalaya limit

**Find:**
```
- Keep the first 10–15 episodes in the Himalaya unless the user says otherwise.
```
**Replace with:**
```
- Himalaya first, but a story with a strong outlier signal elsewhere (aviation, sea, jungle, cold) may outrank it (4 Dec 2026).
- Also run the YouTube search with relevanceLanguage=hi and a Hindi query; record Hindi outliers (the Hindi aviation niche is proven: REVEALING EYES, 6M subs).
```

## Edit 13: episode 04, packaging (decision for the creator)

The ep04 script's thumbnail 1–2 use an AI boat ("NOT HER BOAT"). That breaks the 29 Nov rule, and "NOT HER BOAT" can't be understood before watching. Titles avoid "fell 10,000 ft". Proposed test set:

| | Title | Thumbnail |
|---|---|---|
| A | She Fell 3 km Into the Amazon. The Hard Part Came Next | Free aerial photo of an Amazon river in forest, yellow arrow at one bend, "11 DAYS ALONE" (day count to match sources.md: tagged 10 vs 11) |
| B | 11 Days Alone After Falling From a Plane: The Juliane Koepcke Story | Diagram/cutaway of a 3-seat row over the canopy, "3 KM DOWN" |
| C | (A's title; Test & Compare is thumbnail-only) | The 1951 topo map with the water line, "FOLLOW THE WATER?" (echoes the father's lesson; Jeven uses it as a chapter title, so word it differently if preferred) |
