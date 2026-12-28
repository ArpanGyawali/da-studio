# Survival channel — house rules for Claude Code

This repo produces a YouTube documentary channel about real survival and disaster stories, Himalaya first. The creator lives in Kathmandu. Audience (updated 3 Nov 2026): global — episodes carry a Hindi dub and Nepali subtitles, so South Asia and younger viewers matter too. Priority stays the high-paying markets: US, UK, Canada, Australia, often 35+, often watching on TV. Design for both TV and small phone screens; on-screen English kept simple (no idioms) so non-native speakers follow.

## How strict these rules are (creator, 24 Dec 2026)
**YouTube's rules are the only hard limit.** Everything else in this file and in the playbook is a default that
exists to make better videos: when a bolder choice makes the video better and YouTube allows it, take it, and note
the choice in the episode's `HANDOVER.md`. Numbers given as guides (clip counts, word counts, people-photo counts,
B&W treatment, lengths, "never" on style points) may be exceeded for a reason. Do not ask permission to bend a
default; do say what you did.

What stays fixed, because YouTube enforces it or because the channel's facts depend on it:
- **Copyright:** only media we have the right to use (see the `da-footage` skill for the tiers and the one risky
  tier that needs the creator's say).
- **Graphic content:** no gore, visible injury or dead bodies; no real victims in thumbnails.
- **Deception:** nothing presented as real footage, a real photo or a real recording when it is not; no AI face of a
  real, identifiable person; titles and thumbnails show something that happened; realistic AI scenes disclosed as
  altered content.
- **Facts:** every number, date, name and quote traces to a source; unnamed people stay unnamed; recollections are
  labelled. This is not a YouTube rule; it is the channel.
- **Narration wording** is approved by the creator.

## The promise
Real people, impossible situations, and the decision that decided everything. Every episode must deliver on that line.

## Characters
- **One real protagonist per episode.** The story follows one real person's decisions. The dossier names them and says why them.
- **One second perspective per episode.** The dossier also names one other point of view the script must include (often Sherpa or Nepali, or a survivor who disagrees), so nobody becomes an extra and the protagonist's view is not the only truth.
- If the protagonist wrote a memoir, treat their account as one side; check it against other sources.
- **The creator is the only recurring character** (narrator from Kathmandu; on-camera or on-location moments welcome). No invented or AI-generated recurring host or character.

## The lens
Every episode stops 1–2 times (decided 26 Nov 2026: story first; one strong lens is enough) to explain the human behaviour behind a decision (summit fever, sunk cost, plan continuation bias, hypoxia and judgement, availability heuristic, normalisation of risk). Each lens point must cite real research: a peer-reviewed paper, an official safety report, or a book by a recognised researcher on their own work (e.g. Kahneman, Reason). No pop-psychology without a source.

## Episode structure (7 beats)
1. Cold open inside the event the thumbnail shows (≤30 s, no logo, no black, no card, no "welcome back"). It leaves one question a stranger can take a side on, and gives away neither the outcome nor the cause. The first big event lands by 1:15; there is no stop-and-restart at the title. Rules and the data behind them (24 Dec 2026): the script-writer skill, "The first two minutes", and `docs/opening_retention.md`. Targets: 80 % at 0:30, 70 % at 1:00, 60 % at 2:00.
2. Setup: who, where, why, told inside the action and cut to what the next scene needs (no calm 2–3 minute block before the first event)
3. Decision point 1 + lens break (the lens can sit at either decision point)
4. The turn: weather, mechanics or the body fails
5. Decision point 2 (+ a second lens break only if it truly fits)
6. Aftermath: who lived, who didn't, what changed
7. Close: "what would you have done?" + one short reflection, never a lecture

Long episodes: whatever the story needs; about 15–17 min is a guide and under 15 is fine; never pad (decided 5 Nov 2026). Place a natural pause every 3–4 min (after a reveal) where a mid-roll ad fits. Re-hook the viewer between minutes 1 and 3.

Explainer and data episodes (`death-zone`, `deadliest-peak`) do not fit the 7 beats. Their structure is not decided yet: do not script them until the creator decides.

## Facts and sources (non-negotiable)
- Every number, date, name and quote in a script must trace to a source listed in that episode's `sources.md`, with URL.
- Prefer primary sources: official accident reports (NTSB, AAIB, MAIB, Nepal investigation reports), the Himalayan Database, peer-reviewed papers, contemporary news.
- When sources disagree, say so on screen ("reported as 1 pm or 2 pm").
- Books and memoirs are leads, not the backbone. Never narrate a book's story or follow its structure.
- A script may quote a line that appears only in a memoir, attributed on screen as recollection ("as Beck Weathers recalled in *Left for Dead*"). List the book in `sources.md` with page number. The quote must be checked word-for-word against a copy of the book; until then it stays `[VERIFY]`.
- Mark anything unverified as `[VERIFY]`. A script with `[VERIFY]` left in it is not ready to record.
- Story first (decided 5 Nov 2026): facts serve a gripping story, they must not make it boring. Dramatic framing, scene-setting and inferences consistent with the sources are fine without word-for-word evidence; fact-check stays hard only on quotes, numbers, dates, names, invented events and blame. Research hunts for twists and decisions from the start, and every dossier gets a second gap sweep (see the story-dossier skill).

## Tone and safety
- Calm, serious narrator. Respect the dead: full names, no mockery, no blame without evidence.
- Never show bodies or graphic injury. No shock thumbnails of real victims. Distant, unidentifiable rescue/aftermath footage is fine (creator, 7 Nov 2026): rescuers digging seen wide, a helicopter or stretcher far away, people helping someone walk; never a visible body or body bag, a person lying still in debris, visible injury, close-ups of victims, the recovery, or grieving family (YouTube limits ads and age-restricts that).
- **YouTube's rules are the limit, not our own caution (creator, 14 Dec 2026, from ep05).** When a bolder or unconventional picture captures people, use it unless it breaks a YouTube rule. The house rules on what may be shown are defaults, not bans. A living person in danger may be shown directly (e.g. ep05: the captain outside the cockpit window), in AI clips, graphics and the thumbnail. What still holds, because YouTube enforces it: no gore, visible injury or dead bodies; no AI face that looks like a real, identifiable person; nothing presented as a real photo or real footage of the event when it is not; realistic AI scenes disclosed as altered content; thumbnails show something that really happened.
- Medical content is educational only: naming a drug or treatment is fine (e.g. dexamethasone, supplemental oxygen), but no doses or flow rates, and no "what you should do" advice.
- No AI persona presented as an expert. The narrator is a narrator.
- Narration (decided 4 Dec 2026 by blind test, from ep04; ep01–03 used Chatterbox + am_onyx): VoxCPM2 (Apache-2.0, no watermark) with the synthetic Kokoro voice bm_daniel as its reference, 20 steps, cfg 2.0, 2 seeds per line, the better take picked by a word check. No real person cloned; never the creator's own clone. Episodes using it, or any realistic Flow/Veo clips, must tick YouTube's "altered or synthetic content" box.
- **Ep06 narration (creator, 25 Dec 2026): Gemini 3.8 Flash TTS, voice Algenib**, on the creator's paid key (Windows user variable `GEMINI_PAID_KEY`; never print it). **Credits (creator, 29 Dec 2026): record each passage once, check it, re-record only passages with a real fault (`--only`). A couple of takes where needed, never a second take of everything.** How: `episodes/06-air-florida-90/voice/gemini_passages.py`.
- Hindi dub narrator (decided 4 Dec 2026): VoxCPM2 with the designed synthetic Hindi voice hi_expr_6 (made from a text description, no reference person). Spoken, conversational Hindi adapted from the English, never a literal translation; same calm, serious tone; no new facts; numbers and years written as Hindi words. The Hindi track follows the English picture edit: each Hindi line starts with its English line, sped up at most 10% (pitch kept), and any line still too long gets shorter wording (creator approves) and a re-render (`scripts/voxcpm/fit_dub.py`).
- Stock footage (e.g. Pexels) is illustrative only: never label it as a specific place or the real event unless the location is verified.

## AI and platform rules
- AI is a tool, not the author. The creator writes or rewrites the cold open, decision points and ending.
- Vary structure, hooks and thumbnail styles between episodes; never produce near-identical videos.
- Realistic AI recreations of real events (Flow/Veo) must be disclosed in YouTube's "altered or synthetic content" setting. Maps, charts and diagrams need no label.
- No recognisable real people generated with AI. No film, TV-show or music clips, no other creator's animation. Real clips from the internet: see the footage rule below.
- AI scenes are welcome in moderation and should be cinematic, close and real-feeling (updated 6 Nov 2026): places, weather, equipment details, and anonymous climbers (close shots allowed: hands, boots, gear, goggled or masked faces, backs, silhouettes), never styled to resemble a specific real person (no recognisable face, outfit or signature gear). Keep them to about 15 clips per episode, up to ~25 when they replace generic stock that is only illustrative (updated 4 Dec 2026), and use them for the high-tension beats. **Each clip is used once** (creator, 4 Dec 2026): a repeat only when it is a deliberate callback the viewer should recognise (e.g. the cold-open flash-forward → the real moment); generic second uses get free stock, a graphic or a new clip. Clip length = the longest on-screen use + 1–2 s, not a fixed 8 s. Check every take frame by frame (faces, extra figures, text/logos, period) before it goes in: ep04's review is `episodes/04-koepcke-lansa-508/flow/CLIP_REVIEW.md`. Never show figures that read as bodies; the bulk of each video is charts, maps, archive photos and the creator's own footage, so the channel never reads as mass-produced AI content (YouTube demonetises that).
- Media licences (updated 6 Nov 2026): no paid licences for now, but use free real photos and footage as much as possible when relevant: they give the episode its reality. Allowed: public domain, CC0, CC BY, CC BY-SA, government/agency media (NASA etc.), free-commercial stock licences (Pexels, Pixabay, Mixkit, Unsplash), YouTube Creative Commons videos from the original owner's channel, data free with attribution, and anything the owner has permitted in writing (ask expedition operators, photographers, climbers; keep the permission in `sources.md`). Without a free licence or permission, use the footage rule in the next bullet. Exception (creator, 7 Nov 2026): a small controlled set of real photos of the story's people (max ~8 per episode) may come from their own public posts or regional news photos, used briefly in B&W under narration, credited, and logged in `visuals/people_media.md` so any one can be swapped fast; thumbnails may also use one such photo (creator, 29 Nov 2026: a respectful, free-licence or permitted photo of the story's person taken in life, never a victim/injury image, never AI-altered); never wire-agency (Getty/AP/Reuters/AFP), watermarked, film/brand video, injury/recovery images or photos of children. Exception to the children rule (creator, 7 Dec 2026): when the story's protagonist was a minor at the time (e.g. Juliane Koepcke, 17, ep04), respectful period photos of them may be used, within the same ~8 people-photo set, if they come from a free licence or the owner's written permission (e.g. a family photo given by the family); still never press/agency photos, never images of injury or distress, and other children (victims, bystanders) stay excluded. Extended 8 Nov 2026: items whose owner has been ASKED for permission (request sent before publishing) may go in while the reply is pending — photos freely within the set, short video seconds only from individual creators (no companies with legal teams, no Content ID owners), logged in `edit/README.md` swap list; if an owner says no, blur the item in YouTube Studio (Editor → Blur) at once, and replace it in the next upload/Shorts. Credit everything in `sources.md` and the pinned comment.
- **Footage rule (creator, 27 Dec 2026; replaces the older, stricter limits on internet clips, including "no companies").** We can use: (1) free or permitted footage, always the first choice; (2) short clips from the internet, a few seconds each, while our narration explains what they show; (3) clips from companies, test labs, workshops or ordinary people, kept short, mixed with our own pictures, with the source named on screen; (4) news and TV broadcast footage of the event, old or new, used as it is (picture and station logo untouched), in short clips under our narration, with the station named on screen. We never use: films, TV shows or music; another creator's animation; a whole clip copied as it is; any trick to hide a clip from YouTube (removing a watermark, mirroring, re-pitching, cropping out a name). How to apply it: `da-footage` skill. **Default is yes: use it without asking, unless it is too risky** (a close-up of a victim or survivor in distress, a body or injury, or a clip likely to get the whole video blocked). Short and explained lowers the risk but is not a guarantee: a claim or block can still come, most likely on broadcast footage, so every such clip goes on the swap list with a replacement ready.

## Production playbook (decided on episode 01)
Standing production decisions live in `docs/production_playbook.md`: read it before scripting, editing, dubbing or cutting Shorts. In short:
- Promise line after the cold open; mid-video subscribe line right after a big story payoff, between chapters (not in the first ~3 min, never in a tense scene; 26 Nov 2026); closing next-episode + subscribe line after "What would you have done?" and before any memorial; comment prompt under the question. "Every episode", never "every week".
- Clean frame: no on-screen source lines or photo credits (credits go in the description and the pinned comment); keep "Reconstruction", disputed-fact tags, attributions and one short research label per lens. Quotes as 2–5 word verbatim punchlines. Exception (27 Dec 2026): a short clip used under the footage rule carries its source on screen for as long as it shows.
- Graphics hold ≥ build + 2.5 s; stills ≤2 uses, ≥90 s apart; never a visible person under a name card; honest captions.
- Graphics and animation (creator, 4 Dec 2026): add them wherever they make the video better, never overwhelming. Animate information (where, how high, how far, how many); AI for atmosphere; real photos for people. One idea per graphic, at most ~3 labels, readable in under 3 s; prefer replacing a weak planned shot over adding more. One recurring map returns at chapter turns. Borderline ideas go in as removable "trial extras" and are judged in the first cut; never animate something unknown or the dead. Example: `episodes/04-koepcke-lansa-508/GRAPHICS_PROPOSAL.md`.
- Pauses (creator, 4 Dec 2026): a BEAT/HOLD earns its place only if the picture moves during it; over a still or a card keep it short or give the picture something to do. Narration gaps: default 0.6 s, HOLD n = n + 0.6, PAUSE 1.6; takes trimmed, pauses inside a line capped at 0.35 s. Check every pause against shots.md before recording (ep04: `PAUSE_REVIEW.md`, `pauses.csv`).
- Thumbnails and titles (updated 4 Dec 2026): main image = real photo, map/diagram/cutaway, or an AI image of a place or object (never an AI person, never presented as a real photo of the event); up to 4 words with a number when the story has one; bright, one focal point. Title = number or extreme fact + situation + held-back consequence, with the searched name/event where it helps; up to ~70 chars if the first 40 carry the hook; survival may be stated when it is the famous premise, never the how or the cost. Test & Compare 3 versions every upload. Full rules: playbook "Thumbnails and titles".
- Hindi dub on the same video (Studio → Languages → Add dub) with the title-card line "Audio also in Hindi (हिंदी)" once the track is uploaded. One picture edit serves both languages: the Hindi track is exactly as long as the English and fitted to its timeline (see Narration above).
- Four Shorts per episode (one decision each, 32–40 s), long video day 1, Shorts days 2–5.
- Large renders and intermediates go to punim0406; delete render chunks after each master join.
- The creator approves the wording of every new narration line, and wants a plan (with analysis) before creative changes.

## Repo layout
- `episodes/NN-slug/` — one folder per episode, copied from `episodes/_template/`
- `backlog/topics.csv` — ranked topic backlog (written by topic-scout)
- `data/` — raw datasets (Himalayan Database exports, accident data). `data/raw/` is gitignored.
- `scripts/` — Python helpers (pageviews, YouTube search stats, charts); `scripts/voxcpm/` = the narration pipeline (English + Hindi)
- `remotion/` — Remotion project for maps, timelines, charts and captions
- `.claude/skills/` — the production skills, one per phase (`da-episode` lists them)

## Where this runs
Production work happens on Spartan (University of Melbourne HPC). Use the conda env `node22` for both Python (3.11) and Node; no venv. Install Python packages with pip in that env and pin them in `requirements.txt`. Remotion renders headless on Spartan. ffmpeg is not installed yet. `/tmp` is node-local: anything that must persist goes in this repo on GPFS.

Voice (4 Dec 2026): full-episode VoxCPM2 renders run on Spartan GPUs (gpu-h100 when it has idle nodes; the A100 partitions are often full) in a separate conda env `/data/gpfs/projects/punim0406/envs/voxcpm` (exception to the node22 rule: VoxCPM2 needs torch 2.8, which could break node22), weights in `punim0406/hf_cache_da`. Scripts set `PYTHONNOUSERSITE=1` (a stale torch in ~/.local shadowed the env). Setup and job scripts: `scripts/voxcpm/spartan/`. The creator's Windows laptop (RTX 3060 6 GB, shared with other jobs: check the GPU is free first) runs voice tests, single-line fixes, take picking, assembly and dub fitting, and also holds a clone of this repo.

## Workflow (per episode)
Start with the `da-episode` skill (the orchestrator; updated 24 Dec 2026). Pipeline: topic-scout → story-dossier + lens-finder → script-writer → (creator approves wording) → fact-check → da-footage → da-shots → da-narration → da-ai-clips → da-edit → da-sound → da-packaging → da-hindi → shorts-cutter → da-captions-kit → da-publish → post-mortem (48 h, day 7 and day 28: `publish/analytics.md`; its 3 changes feed the next script). After changing any skill, run `scripts/install_skills.ps1` so sessions started outside this repo see it.

## Token budget (decided 10 Nov 2026)
The creator is on a capped plan. Follow the orchestrate skill §3 (/data/gpfs/projects/punim0401/Arpan/.claude/skills/orchestrate): fresh agents with a short handover for each new phase; resume an agent only when absolutely necessary (tiny fix to its own in-flight work, at most 2–3 times); batch fixes; narrow reads; results to files with capped summaries; spot-check verification; few images; re-render/re-record only what changed; state the cost before big multi-agent jobs; mechanical work (renders, file ops, conversions, caption timing, checks) on Sonnet, judgement work on Opus. A fresh Claude session per episode phase, with memory as the handover.

## Secrets
API keys live in `.env` (gitignored). Never print or commit them.
