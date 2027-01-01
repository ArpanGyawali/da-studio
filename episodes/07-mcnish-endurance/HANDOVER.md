# Handover: episode 07, Harry McNish

**State, 1 January 2027:** the wording is approved and locked. Voice v3 (new opening, the rest unchanged) is recorded, every shot is in the cut, and the second sound mix is made. The creator watched the whole film (version 1) and said "everything is great", except the first minute. **The creator approved the new first minute on 1 January ("Yes, keep it").** Captions and thumbnails are made (`publish/CHAPTERS_AND_THUMBS.md`). **The final 1080p film is rendered (1 January, on the laptop, with the creator's yes)**; nobody has watched it in full yet.
Target: Tuesday 5 January 2027. It may slip to 7 or 8 January if it is not good enough by the 4th.

## Decisions
- **Opening rewritten on 1 January 2027** at the creator's request: a stranger must know by 0:40 what the film is about and why to stay (o21 to o33). Tests: `research/opening_v4_tests.md`. Title "Shackleton Gave the Order. One Man Said No."
- Thumbnails made: A (MUTINY?), B (WHO WAS RIGHT?), C (real photo). Recommended test: A against C, both with title 1. The creator has not chosen yet.
- One lens break (R1), chapter 9.
- **Our first promise had the order wrong.** McNish raised the boat's sides in November, refused in December, and decked the boat in April. Do not write "he defied him, then rebuilt the boat" as the whole story in the title, description or Shorts.
- Never say the whole expedition survived. Three Ross Sea men died.

## Open
2. The creator decides on the UK copyright risk for Hurley's photos (`visuals/FOOTAGE_FOUND.md`).
3. A person could check the four items in `research/gap_search.md`. None blocks recording.

## Where things are
| Part | File | State |
| --- | --- | --- |
| Shots | `shots.md`, made by `build_shots.py` from `shots_rows.txt` | Every line has a picture; 16 AI clips (cut from 23 on 31 December). Times come from the real voice |
| AI clips | `flow/` (not in git) | All 16 are in and in the cut. No more are needed |
| Voice | `voice/`, files marked `v3` | Gemini Algenib; 38 paid requests in all. Track: `Decision Altitude/voice_tests/out/picks/ep07_en_v3.wav` (not in git) |
| Photos | `footage/` (not in git), list in `visuals/FOOTAGE_FOUND.md` part 8 | Best copies are the 1919 book scans |
| Cut | `edit/build_cut.py` writes `remotion/src/Ep07Edit/cut07.json` | Times come from the voice. Render: `remotion/scripts/render-ep07.mjs` |
| Sound | `sound/SOUND_PLAN.md`, `mix07.py`, `mix_report.txt` | Second mix, -14.0 LUFS. Master: `sound/bulk/mix/ep07_mix_v2.wav` (not in git) |
| Check copy | `Decision Altitude/McNish_full_check_v1_with_sound.mp4` (not in git) | Old opening; made before the last fade fixes and without the end screen |

## Next
1. The creator picks the thumbnails.
2. The creator watches the final film in full: `edit/final/ep07_mcnish_final_1080.mp4` (not in git; 1920x1080, 30 fps, 30,202 frames, 16:46.7 with the 20 s end screen, -14.0 LUFS, true peak -1.9 dBTP, 1.2 GB). Made by `edit/render_final.ps1` in 9 parts kept in `edit/final/parts`: to change a shot, delete the parts it is in and run it again. No re-render is needed to change the sound.
3. The publishing guide and the description with credits.
4. `shorts/shorts.md` is not written yet. The cat Short is planned for Sunday 3 January.
5. The description must credit: Nigel Cross (grave photos), David Stanley CC BY 2.0, Wellcome Collection CC BY 4.0, and `Music by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au` with the track names.
