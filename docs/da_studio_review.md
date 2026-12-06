# Review of da-studio against the competitor watch-study

4 December 2026. Read: `CLAUDE.md`, `README.md`, `docs/production_playbook.md`, `docs/script_craft.md`, `docs/craft_upgrade_ep04.md`, the 6 skills, ep04 `script.md` (header, titles, thumbnails), ep02 `publish/README.md`, ep03 `PLAN.md`. Evidence for every "the study shows" is in `craft_watch_study.md`. Nothing in the repo was changed.

**Overall.** The repo is far more rigorous than any channel I studied. That includes the fact discipline, the permission kits, the disclosure, the dub pipeline and your self-critique (`craft_upgrade_ep04.md` W1–W10 is excellent). The story rules match what the replay graphs reward: peaks sit on decisions, and viewers skip background. **The problem is not craft quality. It is that a few rules hold back clicks and make the AI voice feel flat, and a lot of effort goes into things that don't move growth yet.**

---

## A. Change these (biggest effect first)

### 1. Titles: put the searchable hook back in. Relax "never tell the ending" for survival premises
- **Now.** Titles are ≤55 characters, never tell the ending, and hold back the subject.
  - Ep01: "He Made the Rule. Then He Broke It."
  - Ep02: "She Said It Was Too Dangerous. Then She Went Back."
  - Ep04 plan: "She Survived the Fall. Then She Refused the Boat." It avoids "fell 10,000 ft" because that phrase is "saturated".
- **The study.** The breakouts name a number + a situation + a consequence they hold back, and they're often long:
  - "They Left Her Behind on an Island for 18 YEARS and When She Was Found Nobody Could Understand Her" (97 characters, 1.76M views in 4 days, 9.9K-subscriber channel).
  - "She Fell 10,000 ft And Survived The Jungle: The Juliane Koepcke Story" (2.36M). It *does* tell you she survived.
  - In a survival story, survival is the premise, not the spoiler. The open question is **how** and **at what cost**.
- **Why your titles cost clicks [INFERRED].**
  - "The Rule", "The Boat" and "Went Back" mean nothing to someone who hasn't seen the video.
  - "Saturated" phrases are saturated because people search and click them. Ride the demand and win on the thumbnail and the story.
- **Proposed rule.**
  - Title = **number or extreme fact + situation + a consequence held back**.
  - Include the event or person's name if people search it (in the title or after a colon).
  - Up to ~70 characters is fine if the first 40 carry the hook.
  - Survival may be stated when it's the famous premise. Never give away the *how* or the *cost*.
- **Ep04 options** (check numbers against `sources.md`; the script tags day 10 vs 11):
  - "She Fell 3 km Into the Amazon. The Hard Part Came Next"
  - "Alone in the Amazon After Her Plane Broke Apart: Juliane Koepcke"
  - "11 Days Alone After Falling From a Plane: The Juliane Koepcke Story"

### 2. Thumbnails: allow maps, cutaways and AI *objects/places*; allow a number; up to 4 words
- **Now (29 Nov rule).** A real photo, 0–3 words, never AI.
  - Conflict to fix: ep04's thumbnail plan (26 Nov) still uses an **AI boat** with "NOT HER BOAT". That breaks the 29 Nov rule, and the phrase is cryptic to someone browsing.
- **The study.** The biggest small-channel breakouts used no face at all:
  - True Survival Stories: aerial island + yellow arrow + "LEFT ALONE 18 YEARS".
  - Atlas One (10.7K subs, 3.3M views): an *illustrated/AI* island and wreck + "15 YEARS".
  - Fatally Curious: K2 with red route markers.
  - Air Crash Investigation: a CG cutaway with one seat circled, "1 SURVIVOR".
  - Your 29 Nov research found the same "bright, 1–4 words" pattern for mountains.
- **Proposed rule.**
  - Main image = a real photo **or** a map/diagram/cutaway **or** an AI image of a *place or object* (never an AI person, never an AI image passed off as a real photograph of the event).
  - Up to 4 words, with a number when the story has one.
  - Keep: bright, one focal point, an arrow or circle only on the real spot.
  - Thumbnails are not covered by the altered-content label. Keep the "AI image" credit in the description, as you already do.
- **Ep04, one test set:**
  - A. A free aerial photo of an Amazon river in forest + yellow arrow at one bend + "11 DAYS ALONE".
  - B. A cutaway of a 3-seat row falling over the canopy (map/diagram style) + "3 KM DOWN".
  - C. Your topo-map water line (already planned) + "FOLLOW THE WATER?" (only if you're happy to echo the father's line; Jeven uses it as a chapter title).

### 3. Narration: stop going "flat". Make the pause plan mandatory
- **Now.**
  - Ep04 v4 removed delivery tags ("the creator chose flat narration").
  - `script_craft.md` rule 18 suggests exaggeration ≥0.7 for drama.
- **The study.**
  - The channel that sounds most machine-like (Fatally Curious) combines a flat pitch with speed and almost no pauses inside chapters.
  - The most "felt" videos place 2–5 s silences at 3–6 exact moments, and replay peaks land on them: Jeven's 4.95 s at the blackout, Fatally Curious's 3.4–4.5 s breathers at each chapter turn, True Survival Stories' 3 s before the title card.
  - Their music bed moves: up about 9 dB for action, down to nothing for loss.
- **Proposed.**
  - Keep the calm voice (exaggeration 0.35–0.6, never above 0.7; above that it speeds up and sounds performed).
  - Write the silences into every script with your existing cues (`[BEAT]`, `[HOLD]`, `[DROP MUSIC]`): 2–3 s before the title card, 3–4 s at each chapter turn, 2–5 s at the worst moment, 1.5–5 s around the last line.
  - Add a check that fails a script with fewer than ~6 of these.
  - Test whether the double-synthetic reference (Kokoro am_onyx → Chatterbox) is flattening the pitch. Try one or two other *synthetic* references (still no real person cloned) and compare by ear plus a pitch-spread measure. I can measure your published episodes with the same analyser used in the study.

### 4. Build the analytics loop (the repo has none)
- `craft_upgrade_ep04.md` already says: "no retention data from ep01 or ep02 is in the repo".
- Add `episodes/NN/publish/analytics.md`, filled at day 7 and day 28:
  - CTR by traffic source;
  - the Test & Compare winner;
  - average view duration;
  - % still watching at 0:30 and 1:00;
  - the timestamps of the 3 biggest drops and 3 bumps (with the script line at each);
  - Hindi audio-track share;
  - subscribers per 1,000 views.
- Add a short `post-mortem` skill that reads it and writes 3 changes for the next episode.
- Without this, every rule (including mine) is a guess.

### 5. Endings and asks: fewer moves
- **Now.** After the climax: the Rewind → the question → a 3 s silence → next-episode + subscribe → "one last thing" → memorial → (ep04) coda. Plus one mid-video subscribe ask.
- **The study.**
  - Every interruption made a skip bump (Jeven's ask at 0:38, Mentour's sponsor, How to Survive's ask at 10:48).
  - The fastest-growing videos (True Survival Stories, Fatally Curious, Fascinating Horror) have **no** spoken subscribe ask.
  - True Survival Stories ends with a bookend: back to the opening image, then stop.
- **Proposed.**
  - Test dropping the mid-video ask on one episode and compare the retention curve at that point (needs item 4).
  - Ending order: Rewind → question → silence → one memorial card → stop. Put the next-episode tease on the end screen, not in narration.
  - Your own W8 already flags ending sprawl.

### 6. Hooks: add the two types the study found strongest for your promise
- Add these to `script-writer` step 1 (which lists 5 hook types):
  - **Rule-out** (REVEALING EYES, Hindi, 2.3M views): normal facts → "it never arrived" → not a storm, not a failure, not a hijack → one tiny human cause → reframed question ("why didn't they notice for 3 hours?"). Ideal for ep05 aviation.
  - **Ambiguous ordinary photo** (Yesterday: the highest opening replay of the 13 studied): an ordinary photo, then "something isn't right".
- Also add the study's 7-point hook checklist (`craft_watch_study.md` §2, Hook library).

---

## B. Relax (safe for YouTube and monetisation)

| Rule now | Relax to | Why it's safe |
|---|---|---|
| AI ~15 clips, ~2 min | Up to ~25 clips when they replace generic stock (Pexels shots labelled as illustrative) | Monetisation risk comes from mass-produced, repetitive, low-effort content (YouTube's "inauthentic content" wording). An original, sourced, narrated script with unique visuals is the opposite. Both How to Survive and True Survival Stories use more AI than you do. Keep disclosure on. |
| Clean frame: no on-screen credits | Keep clean frame, **but** also put the full credits in the description (or a linked credits page), not only the pinned comment | Pinned comments disappear (your own guide says "re-post if it disappears"). CC BY needs a stable attribution |
| 4 Shorts/episode, Hindi versions (ep02 made 10) | 3–4 English Shorts; Hindi only as the dub track | Matches your 15 Nov decision; frees days per episode |
| Dub calibration per line, native review of every wording change | Keep native review; drop the deep per-line calibration if the Hindi audio share is under ~5% after 28 days | Check the number first (item A4) |

**Keep exactly as is** (they protect the channel):
- the fact/source rules and `[VERIFY]`;
- no bodies or injuries;
- the altered-content disclosure;
- no AI faces of real people;
- the permission process;
- the creator as the only recurring character;
- the promise line;
- plants and payoffs;
- one strong lens of ≤45 s inside the scene.

---

## C. Efficiency
- The process cost per episode is very high for an unmonetised channel with 1–3% CTR. The publish/permission/dub kits run 40–95 KB each.
- Spend the next 3 episodes' extra effort on the two things that decide growth: **packaging** (3 real Test & Compare variants, built from rules A1–A2) and the **first 60 seconds**. Everything after 1:00 is already better than most of the competition.
- Topic choice: `topic-scout` already flags outliers (views > 3× channel subscribers). Add a Hindi-language search too (`relevanceLanguage=hi`), and lift the Himalaya-first limit when a strong outlier story is elsewhere. Island/sea and aviation stories broke out for tiny channels; the Hindi aviation niche is proven (REVEALING EYES 6M subs; Dhruv Rathee's survival video).

---

## D. Running the channel from this desktop app
- **What fits here:** the built-in browser makes this the right place for competitor watch-studies, packaging research, measuring your own published videos (audio, replay graph, transcript), checking thumbnails at small size, and writing docs.
- **What fits Spartan:** production (Chatterbox, Remotion renders, Slurm, ffmpeg) stays on Spartan with Claude Code there, because that's where the repo, GPUs and pipeline are.
- **Sharing between the two.** Copy `craft_watch_study.md` and this review into the repo's `docs/`, so the Spartan sessions read them. Two options for keeping this machine in sync:
  - (a) install Git for Windows here and clone the repo, so I can propose changes as commits/PRs;
  - (b) if you have an SSH connection to Spartan set up in this app, a session can run there directly.
