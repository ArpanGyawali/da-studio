---
name: da-episode
description: Run a Decision Altitude episode from a blank page to a published story: topic, research, script, pictures, voice, edit, sound, packaging, Shorts, publishing and review. Use when the creator says to start a new episode or story, asks what is next on an episode, or asks to "do what's needed" to finish one. This is the orchestrator; it calls the other da-* skills.
---

# Decision Altitude: one episode, start to finish

The creator (Kathmandu, channel "Decision Altitude") wants Claude to check, analyse, decide, explain briefly in plain
language, and keep going. Repo: `E:\Arpan_yt_extra\da-studio` (GitHub `ArpanGyawali/da-studio`, branch `main`).
Read `CLAUDE.md` and `docs/NEXT_EPISODE_START_HERE.md` in the repo first. Episode 05
(`episodes/05-ba-5390/`) is the most complete worked example of every phase.

## What is settled (do not ask again)

- **You are the orchestrator.** Decide, do, commit, push. Ask only for what the list at the bottom names.
- **Models:** judgement work (story, script, packaging) on the main model; mechanical work (renders, file work,
  captions, browser clicking, checks) on Sonnet subagents; one linked session per heavy phase (narration, edit).
- **The creator's parts:** approves narration wording (English and Hindi); generates AI stills and clips in
  Flow / Nano Banana from your prompts; runs GPU jobs on Spartan from a kit you package; drags video files into
  YouTube Studio and Meta; signs in. Everything else is yours.
- **YouTube's rules are the only hard limit** (`CLAUDE.md`, "How strict these rules are"). Every other rule is a
  default: bend it when that makes the video better, and note it in `HANDOVER.md`. Be bold in pictures and titles;
  never gore, a real person's face from AI, media we have no right to, or anything passed off as real footage.
- **Search for real footage starts early** (`da-footage`, during research): what really exists shapes the script.
- **One story lives 7 to 8 days**: long video, then Shorts and Reels every other day, a poll, then the next story.
- **Git:** exe `E:\Arpan_yt_extra\tools\git\cmd\git.exe`. Never commit `remotion/package-lock.json`. Video and audio
  masters are git-ignored. Commit small and often with plain messages.

## The pipeline (one row per phase)

| # | Phase | Skill | Output in `episodes/NN-slug/` | Creator does |
|---|---|---|---|---|
| 1 | Topic | `topic-scout` | `backlog/topics.csv` row, one-page case | picks or says "you choose" |
| 2 | Research | `story-dossier`, `lens-finder` | `dossier.md`, `sources.md`, `research/` | nothing |
| 3 | Script | `script-writer` | `script.md` (line ids) | reads, approves wording |
| 4 | Fact-check | `fact-check` | `factcheck.md`, no `[VERIFY]` left | nothing |
| 5 | Real media | `da-footage` | `visuals/FOOTAGE_FOUND.md`, rows in `sources.md` | says yes to the download list |
| 5b | Shots | `da-shots` | `shots.md` | nothing |
| 6 | Voice | `da-narration` | `voice/` takes, `timeline_en_v1.csv` | runs Spartan kit, listens |
| 7 | AI clips | `da-ai-clips` | `flow/AI_CLIPS_PROMPTS.md`, reviewed cuts | generates stills and clips |
| 8 | Edit | `da-edit` | Remotion composition, check video, 1080p master | watches the opening |
| 9 | Sound | `da-sound` | mix at -14 LUFS, muxed master | listens |
| 10 | Packaging | `da-packaging` | titles, thumbnails | makes thumbnail stills, picks |
| 11 | Hindi | `da-hindi` | Hindi track, captions, texts | approves wording, runs kit |
| 12 | Shorts | `shorts-cutter` | four Shorts with own scripts | nothing |
| 13 | Kit | `da-captions-kit` | captions, publishing guide, upload zip | nothing |
| 14 | Publish | `da-publish` | everything scheduled | drops files in, signs in |
| 15 | Review | `post-mortem` | `publish/analytics.md` at 48 h, day 7, day 28 | reads |

Phases 6, 7 and 10 start as soon as the script is final and run side by side; the edit starts on an estimated
timeline and switches to the real one when the voice is back. Do not wait for one to finish before starting the next.

## How to run it

1. Make the episode folder from `episodes/_template/`. Keep a short `HANDOVER.md` there: state, decisions, open items.
2. At the start of every session: read `HANDOVER.md`, check `git log`, and say in three lines where the episode stands.
3. For each phase, load its skill and follow it. Give each linked session or subagent a brief with: the goal, the
   files, what done looks like, and the do-nots. Its report is not proof: open the result before telling the creator.
4. Batch what you need from the creator into one message with exact paths and commands. Never send them hunting.
5. After each phase: update `HANDOVER.md`, commit, push, and tell the creator in a few lines what is done, what you
   checked yourself, and what nobody has looked at yet.

## Quality bar (the creator's own words: "the best out there")

- Every minute must earn its place: nothing in the film that is not interesting or needed.
- **The first two minutes decide the video** (`docs/opening_retention.md`): retention at one minute fell with every
  episode. Open inside the thumbnail's moment, leave one question a stranger can take a side on, give away neither
  the outcome nor the cause, first big event by 1:15, no stop-and-restart at the title. The script-writer skill has
  the rules and the cold-viewer test; run that test before the creator reads the script.
- The title and thumbnail are judged as hard as the film: episode 04 got 1.7 % CTR, and that is the number to beat.
- Before saying "done", look at it: stills for graphics, 8+ frames for clips, a watched check video for the edit.

## Lessons carried from episodes 01 to 05

- Packaging lost more views than anything inside the films. Start `da-packaging` early, not at the end.
- AI text-to-video fails on people, scale and odd poses. Stills first (`da-ai-clips`).
- Subagents hit limits you cannot work round: the browser upload tool takes 10 MB, and a relayed approval is not
  approval. Plan the creator's hand-ins around that.
- A wrong file version is the commonest slip (`_v2` beside the old cut). Name the current file in `HANDOVER.md`.
- Read text back after saving it anywhere public: a title went live with a typo.
- Keep one fact discipline: unnamed people stay unnamed, recollections are labelled as recollections.

## Ask the creator when

- A narration line is new or reworded (English or Hindi), or a quote is being shortened.
- Something would be published immediately, deleted, paid for, or downloaded from the web.
- Two good options differ in taste, not in correctness (title pick, thumbnail pick, launch date).
- A YouTube rule is at stake.

- **Comments:** after anything goes live, and whenever the creator says "comment" or "reply", run `da-comments` (own comment where missing, replies to viewers, YouTube and Facebook only).
