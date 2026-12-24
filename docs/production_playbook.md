# Decision Altitude: production playbook

Standing decisions made by the creator while finishing episode 01 (Everest 1996, Oct–Nov 2026). Apply them to every
episode unless the creator changes them. `CLAUDE.md` holds the non-negotiable house rules; this file holds the
production craft. Episode 01 is the worked example: `episodes/01-everest-1996/edit/README.md`, `build_edl.py`.

## 1. Structure and narration

- **Promise line after the cold open, before the title.** One spoken line that tells the viewer what this video is and
  why to stay (ep 01: "A storm is coming. Before it's over, eight people will be dead on this mountain. This is the story
  of the one decision everything turned on: why a careful man made it, and what you would have done in his place.").
  The title card lands on "This is the story of…". Facts in it must be sourced (ep 01 nearly said "eight died that May";
  another climber died on 9 May, so it became "before it's over").
- **Hedges:** say a disputed fact once in speech where it matters; elsewhere keep a small on-screen tag
  ("some recalled 2 pm", "4:15 or 4:31 pm", "100–200 m"). Never pick an outlier source to sound cleaner.
- **Narration changes:** prefer cuts of existing takes (no regeneration). New lines go in as versioned hooks
  (narration vN, mix vN+3 …): all other lines must stay sample-identical; slicecheck every take; pick from several takes.
- **No hard-coded programme times** in the edit script. Read music markers from the current mix's markers file
  (ep 01 bug: a typed-in 948.43 put the question card 9 s early after a new line was added).

## 2. Subscribe and engagement (creator-approved pattern)
- **Brand signature: "the Rewind" (decided 8 Nov 2026, first used in ep02).** Just before "What would you have done?", the film rewinds: the episode's key shots run backwards in ~3 s over a tape-rewind sound in that episode's audio motif, landing on the moment of the decision (place + time), then POV/close shots put the viewer in the protagonist's position. One per episode, always at the decision question; vary the shots and the landing image, keep the device. Narration cue: a line like "So forget how you know this ends." (wording varies per episode, creator approves).

- **Test (4 Dec 2026):** on one episode, drop the mid-video ask and compare the retention curve at that point with an episode that kept it (post-mortem). The fastest-growing channels in the study have no spoken ask.
- **Mid-video spoken ask**, once, right after a big story payoff, between chapters (updated 26 Nov 2026; was: end of the first lens break):
  "Every episode, we stop at one decision like this. Subscribe, and you'll be there for the next one. Now, back to the
  mountain." The last sentence turns the tone back to tension. The `SubscribeTag` card ("One real decision. Every
  episode." + Subscribe) rides the spoken words. Say "every episode", never "every week" unless a weekly schedule is real.
- **Closing ask BEFORE any memorial or credits** (viewers leave when the story ends): right after "What would you have
  done?" + its 3 s silence: "Next on Decision Altitude: <next episode>, <hook>. Subscribe, so you're there for the next
  decision." over a photo of the next episode's place, with the tag. Then "There's one last thing worth remembering…"
  leads into the memorial, which is never interrupted.
- **Comment prompt** under the question card ("Turn around or wait? Tell us in the comments."). Pinned comment repeats
  the question.
- End screen keeps its silent Subscribe slot and the next-episode teaser.

## 3. Picture

- **Clean frame:** no source lines, footnotes, "schematic" labels or photo credits on screen (full credits go in the
  description as well as the pinned comment, because pinned comments can disappear; 4 Dec 2026). KEEP: the
  "Reconstruction" tag on AI clips, disputed-fact tags, attributions ("according to Krakauer"), and one short research
  label per lens point ("MIT Lincoln Lab study, 1999").
- **Quotes become punchlines:** 2–5 verbatim words over footage, attribution in small type. Paraphrase never gets
  quotation marks ("as Krakauer reported it").
- **Hold times:** every information graphic stays on screen ≥ build time + 2.5 s after it is fully drawn (+ ~0.3 s per
  label for maps/charts). Borrow from neighbouring shots, never move narration. Audit before every final render.
- **Stills:** each used at most twice, never within 90 s of itself; no long runs of near-identical dark stills.
  Never put a visible person under a name lower third (it reads as that person). No legible brand logos. Caption stock
  honestly (never as the real place/event/person/year). Licence-check every Commons file page before use.
- **Names of the dead** build up as a list and hold together ≥3 s.
- **Radio calls / quote cards** render over darkened footage (CardShell `background:"none"`), not flat black.

## 4. AI (Veo) clips

- About 15 per episode, each used at most twice, ~2 min total as a guide (CLAUDE.md).
- Files: `episodes/NN/flow/AI_CLIP_<ID>.mp4`. Check every upload decodes fully (a missing "moov atom" = broken upload;
  advise uploading under a temp name then renaming).
- **Prompting lessons:** start with "Full-frame documentary footage, no border, no on-screen text"; do NOT write
  "35mm film" (it adds fake film-strip borders with garbled numbers). Describe emptiness positively ("deserted", "the only
  object is…"); never write "body/no bodies"; "kneeling" makes Veo invent someone on the ground. Small groups: say
  "five or six", expect one more. Clock/watch faces: make a still first (Imagen/Nano Banana), check the dial, then
  "Frames to video" with almost no motion. Real people only as small distant anonymous silhouettes; never a name card
  over an AI figure. An anonymous AI climber (face not recognisable) may play under narration that names a real
  person when it is clearly atmosphere, not a portrait (creator decision, 2 Nov 2026: ep 01 keeps clip 43 under
  "Including Rob Hall himself" in the long video).
- In the edit: `FLOW_CROP` zooms past baked-in borders/pillarbox; `FilmLook` gives every AI clip the same subtle
  1990s grade (grain, warm fade, gate weave). Inspect frames of every clip before the final render.

## 5. Languages

- **Hindi dub** (CLAUDE.md): Chatterbox Multilingual "hi" with an hm_psi reference; conversational documentary Hindi
  (Hinglish loanwords where Indians use them), same calm tone, no new facts. Phrase-level direction; each Hindi line
  starts within ~0.3 s of its English line; time-stretch ≤8%, otherwise tighten wording; best-of-N takes with ASR check.
  Native-speaker review of every wording change. Uploaded via Studio → Languages → Add dub (one video).
- **On-screen tag** on the title card, only once the Hindi track is actually uploaded: "Audio also in Hindi (हिंदी)" —
  the line only, no settings instructions.
- Publish kit adds a Hindi title + description (Studio → Languages) and a "हिंदी में देखें" line at the top of the
  description and in the pinned comment.
- **No Hindi Shorts** (creator, 15 Nov 2026): Shorts are English only; Hindi lives only as the dub track on the long video.
- **Nepali:** no local TTS speaks Nepali; the preferred route is the creator narrating the Nepali track in their own
  voice (allowed: recording, not cloning). Not yet decided.
- Subtitles: English + Nepali + Hindi SRTs; new lines in NE/HI are flagged in the review sheets for a native speaker.
  Ep04 (Dec 2026) made EN + HI from the script and narration timeline before launch
  (`episodes/04-koepcke-lansa-508/edit/build_captions.py`); do this every episode rather than relying on auto-captions.
- Hindi mix intelligibility: `episodes/04-koepcke-lansa-508/sound/voice_guard.py` (TARGET 6, MAXCUT 6 on ep04).

## 6. Shorts (see the shorts-cutter skill)

Four Shorts per episode, one decision each, each a different emotion; the long video on day 1, Shorts days 2–5
(strongest two on days 2–3). 32–40 s, Shorts rhythm, hook in 2 s, loop ending, question ending, no spoken subscribe.
**Updated by ep04 (Dec 2026):** five self-contained Shorts under 60 s, one every second day at the long video's slot,
strongest two first; Related video → the long episode; cover = a frame of the Short uploaded as the thumbnail;
category Entertainment. Rules and evidence: `episodes/04-koepcke-lansa-508/publish/SHORTS_RESEARCH.md` §4.

## 7. Publishing
- **Category: Entertainment** (creator, 5 Nov 2026; episode 01 went out as Education and can be switched in Studio at any time). Language English; altered content: Yes.

- Photo credits live in the **description** ("Sources & credits", author / source / licence for every item) and are
  repeated in the **pinned comment** (post and pin immediately; re-post if it disappears). If the description would pass
  5,000 characters, keep the photo credits there and move the reading list to a linked page.
- Chapters, mid-roll times and the end-screen time come from the final build (`edit/chapters.txt`, `edl_table.md`) and
  must be re-synced after any narration change.
- Upload the master named in `publish/README.md`; rename superseded masters ("…OLD-do-not-upload") rather than leave
  two candidates.

## 8. Infrastructure

- punim0401 (this repo) is nearly full. Large intermediates (render chunks, dub takes, Shorts renders, Hindi preview)
  go to punim0406 (`/data/gpfs/projects/punim0406/…`). After every master join, delete the render chunk MP4s and
  `cut/video_only.mp4` (regenerated by every render).
- Never "splice" a re-rendered chunk into an existing master with ffmpeg's segment muxer + concat: it broke the
  video timestamps after the join (ep 01, 3 Nov 2026). Re-render all chunks and join with `concat-cut.sh`, into a
  candidate file; replace the master only after the frame count matches AND every video DTS step is exactly 3000
  (90 kHz / 30 fps). Clean up chunks only after a successful, verified join.
- Model weights for new tools go in `/data/gpfs/projects/punim0406/hf_cache_da`, never in wap-std.
- Work in parallel agents, but give each its own files; integrate and verify centrally (stills of every change,
  frame counts, lint).


## Thumbnails and titles (decided 29 Nov 2026, after ep03 CTR 1.2%)
Why: ep01-03 thumbnails (dark AI scenes, 8-11 words, title repeating the thumbnail and giving away the ending) got 1-3% CTR. All top K2/mountain-disaster thumbnails are real, bright photos with 1-4 words. Research: `episodes/03-k2-winter-2021/research/ctr_thumbnail_research.md`. Reference design: ep03 `Ep03-Thumb2-V1.jpg` (real face left, real bright mountain right, red circle, "ONE RADIO").
1. **Real or clearly illustrative.** Main image = a real photo (free licence or permitted), a map, a diagram or cutaway, or an AI image of a place or object. Never an AI person; never an AI image made to look like a real photo of the event. Breakouts in the study: an aerial island + arrow, an illustrated wreck, a route map, an aircraft cutaway with one seat circled (craft_watch_study §6).
2. **A recognisable anchor:** the story's real person (one respectful photo taken in life; never a victim, injury or AI-altered image) and/or a mountain people know on sight, plus the name in the title where it helps.
3. **0-4 words, with the number when there is one** ("LEFT ALONE 18 YEARS", "1 SURVIVOR"), big bold sans, readable at 168x94 px; badges count toward the limit (usually drop them). Never an insider phrase the viewer cannot understand before watching.
4. **Never tell the cost or the how.** Survival may be stated when it is the famous premise of the story (a known sole survivor); never reveal who else lived or died, or how they got out. Show the object or moment of the decision (e.g. "ONE RADIO").
5. **Title and thumbnail split the job:** thumbnail = person/place/object, title = the question or the moment. Never the same words in both.
6. **Daylight and high contrast:** white snow, blue sky, one red or orange accent. No all-dark night scenes.
7. **One focal point.** A red circle or arrow only on a real photo, pointing at the real place, and never around unrelated real people.
8. **Titles: number or extreme fact + situation + held-back consequence**, plus the searched name or event where it helps (in the title or after a colon). Up to ~70 characters if the first 40 carry the hook. Plain English, clear subject and verb, facts checked. Do not avoid a phrase because competitors use it; it is often the search demand.
9. **Every upload: Test & Compare with 3 genuinely different versions**, left alone ~2 weeks; judge on watch time share and CTR per traffic source, not the first days. Log the winner in the episode's publish/README.md.
10. Credit every photo used in the thumbnail in the description and pinned comment.
11. **Cinematic from the first draft** (creator, 9 Dec 2026, after ep04 launched dark at 1.8% CTR): bright enough for
    YouTube's dark feed (lift dark ground/forest, keep the sky so drawn elements separate); a film grade (teal shadows,
    warm highlights), one motivated warm light (horizon glow, sun through canopy), vignette, light grain; words placed
    with the composition (ep04 A3: "1 ALIVE" above the horizon, "OF 92" below), never on the subject; realistic effects,
    not clip-art (forked lightning with core, glow and lit cloud); distracting real-photo backgrounds (flags, press rooms)
    sunk into the scene's tones. Reference: `remotion/src/Ep04/Thumb04.tsx` (`bright`, `cinema`, `CinemaGrade`,
    `RealBolt`) and ep04 `visuals/Thumb04-A3-1Alive92-cinema.png`, `Thumb04-C3-Alone11Days-cinema.png`.

## The opening (24 Dec 2026: overrides §1 "Promise line" and §2 where they conflict)
The promise line and the title card caused a stop-and-restart that viewers used as an exit (`docs/opening_retention.md`).
From episode 06: the line before the title is the question itself, the title rides over moving picture for at most
1.5 s, there is no "This is the story of…", and no spoken disclaimer or subscribe line in the first three minutes.
Full rules: the script-writer skill, "The first two minutes".