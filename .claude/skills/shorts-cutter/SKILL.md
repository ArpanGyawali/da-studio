---
name: shorts-cutter
description: Turn a finished long episode into four vertical Shorts/Reels — one decision each, scripted second by second, built as 9:16 Remotion compositions from the episode's own narration, with hooks, loops, captions and posting plan. Use after the long video is final.
---

# Shorts cutter

Worked example: `episodes/01-everest-1996/shorts/` (`shorts_spec.json` → `build_shorts.py` → `remotion/src/Shorts/`).
Standing decisions: `docs/production_playbook.md` §6.

## Plan (creator approves before any building)
1. Pick **four** moments: each a single decision with its own emotion (ep 01: the dilemma, the cruel twist, the shock
   reversal, the untold second perspective). No filler Short; if only three are strong, make three.
2. For each, write a second-by-second table: picture, on-screen text, narration (REUSE = exact line from the final
   `timings_vN.csv`, or NEW), sound, source IDs. NEW lines: at most 1–2 per Short, sourced; the creator approves them
   before any voice generation. No unsourced claims (e.g. "most versions leave him out" → "You may never have heard his
   name.").
3. Titles (≤60 chars), pinned comment (link to the full video + the question), FB/IG caption, `shorts.md` table.

## Craft rules
- **0–2 s:** visual AND audio hook (a sound on frame 1: tick, static, wind…), stakes visible, no intro/logo.
- **Length 32–40 s.** Shorts rhythm, not TV rhythm: 0.3–0.6 s between lines, ONE held beat right before the turn.
- End on a question people want to answer or one only the full video answers; the last line loops into the first.
- **No spoken subscribe ask** in Shorts (the long video asks).
- Burned-in word-by-word captions (2–4 words) in the middle third, clear of the right-hand buttons and bottom ~20%.
- Keep "Reconstruction" on AI clips and the episode's on-screen hedges/attributions. Never put a name card over an AI
  figure. Respect the dead: no omission of who died (state it exactly as sourced).
- Vertical layouts are built for 9:16 (cards re-laid out tall), never a centre-crop of the 16:9 master.

## Build
- Reuse narration audio cut from the final narration WAV (equal-power micro-fades on room tone; verify every
  mid-sentence join by transcription; list them for a human ear check). New lines: same onyx config as the episode.
- Music/SFX from the episode's own stems/score only (no third-party audio). −14 LUFS, true peak ≤ −1 dBTP.
- Render 1080×1920 30 fps to punim0406 (`/data/gpfs/projects/punim0406/da_shorts/`), not the repo's project.

## Publish
- Long video day 1; Shorts days 2–5, the two strongest on days 2–3 (Shorts within 3 days of the long video send the
  most viewers to it). Set each Short's "Related video" to the full episode; pinned comment with the link + question;
  tick "altered or synthetic content". Facebook Reels > 10 s.
- After a week, read "viewed vs swiped away" (aim > 70%) and replays per Short; carry lessons into the next episode.
- Run fact-check on any new spoken line.
