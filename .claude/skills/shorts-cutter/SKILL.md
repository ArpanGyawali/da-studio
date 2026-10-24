---
name: shorts-cutter
description: Turn a finished long episode into three vertical Shorts/Reels — pick decision points, write hook lines and captions, and output ffmpeg commands to cut and reframe. Use after the long video is edited and exported.
---

# Shorts cutter

## Inputs
The exported long video (e.g. `renders/NN-slug.mp4`), `script.md`, and captions (SRT from whisper.cpp).

## Steps
1. Pick 3 moments, each a single decision point or reveal that makes sense without context. Aim for 30–60 seconds each.
2. For each, write: a first-frame text hook (≤6 words), an optional new 2–3 second spoken intro, and an ending line ("Full story on the channel").
3. Find exact timestamps from the SRT and write them into `shorts/shorts.md`.
4. Output ffmpeg commands that cut the segment, reframe to 1080x1920 (centre crop or blurred-background fill), burn in captions inside the central safe area, and normalise audio to about -14 LUFS. Save commands to `shorts/cut.sh`.
5. Suggest posting dates per the channel calendar (Tue/Thu from the last episode, Sat as a teaser for the next).

## Rules
- Each Short must stand alone and be original to this channel; never use third-party clips.
- Danger or stakes visible in frame one.
- Keep Facebook Reels longer than 10 seconds.
- Run fact-check on any new spoken lines.
