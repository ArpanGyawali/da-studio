---
name: shorts-cutter
description: Make the vertical Shorts/Reels for a finished Decision Altitude episode — up to four, each written as its own short film with its own script and mix, built as 9:16 Remotion compositions, with hooks, captions, titles and a posting plan. Use after the long video is final, or when the creator asks to make, fix, shorten or re-end a Short.
---

# Shorts cutter

Worked example: episode 05, `episodes/05-ba-5390/shorts/` (`shorts_spec.json` → `build_shorts.py` → `timelines/*.json`
+ mixes → `remotion/src/ShortsEp05/` → `remotion/scripts/render-ep05-shorts.mjs`). Standing decisions:
`docs/production_playbook.md` §6 and `docs/shorts_growth.md`. Cadence and upload settings: the `da-publish` skill.

## What is settled (do not ask again)

- **A Short is written as a Short.** Its own script, its own order, its own mix. It may reuse lines and pictures of
  the long video, and gets new lines and new clips wherever that makes it stronger. It is never a cut-down.
- **Few and strong.** Count the moments that can each carry a film alone; ep05 had four. No filler Short.
- **The first frame is the hook:** the most arresting picture, the stakes as big type on frame 1 ("17,000 FT"), a
  sound on frame 1. No logo, no title card, no setup.
- **Each Short gives the context a stranger needs** (who, where, what is wrong) inside the first 8 seconds. A Short
  that only works for someone who saw the long video is rewritten (ep05's first Short 3).
- **Cliffhanger rule:** across the set, at least one Short stops before the answer so there is a reason to open the
  long video, and no other Short's script gives that answer away. End on a question people want to answer
  ("Would you have let go?") or on the turn ("Then something moves.").
- **Titles lead with the danger**, then the twist or question, 60 characters at most
  ("His Captain Is Outside the Jet at 17,000 ft. Would You Let Go?").
- **Length:** as short as the story allows; ep05 ran 32, 37, 55 and 47 s. If it drags, cut a beat, not the pace.
- **Vertical layouts are built for 9:16.** Three picture modes in `Short05.tsx`: `vert` (a 9:16 source clip fills the
  frame: ask the creator for vertical clips of the key images), `cover` (crop of a 16:9 clip with an `x` focus),
  `fit` (16:9 band over a blur, for graphics that cannot be cropped).
- **No spoken subscribe ask.** Burned-in word captions in the middle third. RECONSTRUCTION tag on AI pictures, no
  readable face, the long video's hedges and attributions kept, no unsourced claim, the dead named as sourced.
- **Music and effects from the episode's own library** (`da-sound`); −14 LUFS, peak under −1 dBFS.
- **Cadence as in `da-publish`:** every other day inside the story's 7 to 8 days, varied time slots, polls on two.

## Inputs

| What | Ep05 path |
| --- | --- |
| Long video's narration, lines, word times | `voice/`, `shorts/voice/words/*.json` |
| New lines | `shorts/voice/lines_shorts.txt`, recorded by `shorts/voice/make_shorts_voice.ps1` |
| Pictures | cut masters `flow/cut/*.mp4`, stills, the long video's compositions (`ep:<part>`) |
| Music, beds, effects | `sound/bulk/` |
| The spec | `shorts/shorts_spec.json` (beats: `v`, `radio`, `pre`, `gap`, `pics`, `over`; anchors `b<N>s|v|e±x`) |

## Order of work

1. **Plan first; the creator approves before building.** Per Short: the one decision or moment, a beat table
   (picture, big text, narration REUSE/NEW, sound), the ending, the title. New lines are fact-checked like the script.
2. **Record new lines on the laptop** (short job, VoxCPM2, same voice and settings as the episode, two seeds): check
   `nvidia-smi` first, then `powershell -File shorts\voice\make_shorts_voice.ps1 -Only "s4g,s6a"` (about 45 s a line
   per seed). Takes land in `voice_tests\out\vox\`, never the repo. A closing line is recorded as one take.
3. **Write the spec**, then `python -I shorts/build_shorts.py` (`$env:REPICK="1"` to re-choose takes): it picks takes
   by a word check, writes each timeline and each mix (`sound/bulk/mix/shorts/<slug>.wav`). Add spoken→digit pairs to
   `DIGITS` for the captions.
4. **Review stills:** from `remotion\`, `node scripts/render-ep05-shorts.mjs stills <dir> <step> [ids]`. Look at
   frame 1, every big-text card, every caption position, the last frame.
5. **Render** (laptop CPU, minutes each): `node scripts/render-ep05-shorts.mjs render <outDir> [ids]` →
   `visuals/renders/shorts/*.mp4`, 1080x1920, 30 fps. Renders are not committed.
6. **`shorts/shorts.md`:** table of the set, each script, title, description with the credit lines, poll text, cover
   frame, and what must not be revealed in a caption or comment.

## Checks before handing over

- Each file measured: duration, 1080x1920, −14.0 LUFS, peak.
- Word check clean for every new line (digit and spelling differences only).
- Frame 1 of each Short reads with the sound off.
- No Short gives away another's cliffhanger; say so if one still does and offer the cut.
- RMS across every join and every gate is steady: no dip that a listener hears as a jump.
- Old cuts are deleted or clearly named; `shorts.md` durations match the files.
- You cannot listen or watch in motion: say so.

## What went wrong before (check for it)

- A Short with no context ("Short 3 is shit right now"): it assumed the long video. Add who, where and what is wrong.
- A Short that told the whole story, leaving nothing to click for. It now stops at "Then something moves."
- That ending was first two takes joined across a gate: heard as a jump at 0:32. Re-recorded as one take.
- A statement ending ("They do not let him go") was weaker than a question ("Would you have let go?").
- A 59 s Short: one beat removed, 54.6 s.
- A render failed with `EPERM ... rename` because the old mp4 was open in a player: write to a new name (`_v2`) and
  tell the creator which file is current.
- A creator clip showed the wrong aircraft and was only 848x480: check type and size before building on it.

## Ask the creator when

- The plan (which moments, how many, the endings) is ready: before any recording or building.
- A key image needs a vertical clip (give the 9:16 prompt).
- A new line states something the sources do not carry word for word.

## A Short is its own hit, not a trailer (creator, 25 Dec 2026: overrides anything above that conflicts)

Why: episode 05's first Short got 10 views in 14 hours with 60 % swiped away. The feed only spreads a Short that
people stay on and replay; almost nobody leaves the feed for a long video because a Short withheld its ending. So a
Short is built to go viral on its own, and the long video gains from the reach, not from a tease.

- **Give the payoff.** Every Short tells a whole small story with its own ending and its own twist. No cliffhanger
  that sends people elsewhere for the answer. The long video is offered as "there is more", never as the answer.
- **One bold idea per Short,** each a different angle on the story: the whole event in 30 seconds; the tiny cause;
  the impossible task; the myth everyone believes. Not four cuts of the same scene.
- **Frame one is the best picture we own, and it is sharp.** Never an enlarged low-resolution clip. Use the strongest
  still or clip of the episode (thumbnail stills included, with movement added), with 3 to 5 huge words on it.
- **The idea lands inside 1.5 seconds,** in the first spoken sentence and on screen. No scene-setting, date or place.
- **Something changes every 2 to 3 seconds:** a new shot, a number, a word, a sound.
- **A twist after the midpoint** that turns what the viewer believed, and a last line that surprises.
- **The end loops:** the final line or picture leads back into the first, so a replay feels natural.
- **25 to 40 seconds.** Cut every line that is not danger, number or turn.
- **Facts stay exact,** recollections labelled on screen, "Reconstruction" on AI shots, nothing passed off as a real
  photo. Bold is not loose with the truth.
- **Judge by the feed's own number:** "stayed to watch" versus "swiped away" at 24 h. Under 60 % stayed means the
  next Short gets a new first two seconds before it goes out. Log each Short's figure in `analytics.md`.
- A Short that fails may be replaced: build the new version, publish it as a new Short, then make the old one
  private. Do not delete before the new one is live.- **Prove it is real, in bold, inside the first 3 seconds** (creator, 25 Dec 2026): a stamp such as
  "TRUE STORY · 10 JUNE 1990 · BRITISH AIRWAYS FLIGHT 5390" on every Short, so nobody takes it for made-up AI
  content. Back it with at least one real item on screen for a second or more (a real photograph, the report's own
  picture, a line of the official transcript) labelled as real, and name the source at the end ("From the official
  accident report"). AI shots still carry "Reconstruction"; the stamp never sits on an AI shot in a way that makes
  it look like a real photograph.
- **Never sharpen a twist by blaming a real person beyond the record.** "He didn't care" is not in any report; "he
  was told, and trusted his own eyes" is. The true version is usually the stronger line.- **Three Shorts by default,** a fourth only when it has its own bold idea (creator, 25 Dec 2026).
- **Fact-check every new line before it is rendered.** Hooks drift when they are sharpened. Ep05's fourth pass
  failed three: "throw a pilot out of his jet" (he went halfway out), "fitted two nights ago at four" (chosen about
  27 hours before, at about four), "eighty-seven people behind him" (87 was everyone on board). The true wording was
  as strong or stronger each time.
- **Wording for a twist:** "but" carries the turn, "then" only the order ("The engineer heard him. But he trusted
  his own eyes.").
- **Order of work for a rebuild:** scripts approved by the creator → fact-check → narration renders the new lines →
  graphics builds pictures against estimated timings meanwhile → takes dropped in → frame 1 shown to the creator at
  phone size → creator drags the files in → publishing agent swaps them into the scheduled slots.- **End mark on every Short** (creator, 25 Dec 2026): over the last 2.5 to 3 s of moving picture, a bold "WATCH THE FULL FILM" tab with a bouncing down arrow (pointing to YouTube's linked-video line, lower-left) and a red SUBSCRIBE pill. Never a separate still end card: that is where people swipe, and it breaks the loop. Keep it clear of the bottom 22 % and right 15 % of the frame (YouTube's own buttons) and of the captions. Same place every time.
- **Short is fine:** 25 to 30 s with a loop holds a higher share of viewers to the end than 45 s, and that share is what the feed rewards.
