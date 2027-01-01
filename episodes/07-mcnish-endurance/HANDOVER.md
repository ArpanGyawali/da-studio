# Handover: episode 07, Harry McNish

**State, 1 January 2027:** the wording is approved and locked. Voice v2 is recorded, all 197 shots are in the cut (16:22.9 plus a 20 s end screen), and the first sound mix is made. The creator has the whole film as a small check copy. **Nobody has watched it at full speed or listened to the mix for us yet.** The 1080p render needs the creator's yes.
Target: Tuesday 5 January 2027. It may slip to 7 or 8 January if it is not good enough by the 4th.

## Decisions
- Opening A (who is right?), title "Shackleton Gave the Order. One Man Said No."
- Thumbnails: test the harness close-up with title 1 against the list with title 3.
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
| Voice | `voice/`, files marked `v2` | Gemini Algenib, emotional passages re-recorded. Track: `Decision Altitude/voice_tests/out/picks/ep07_en_v2.wav` (not in git) |
| Photos | `footage/` (not in git), list in `visuals/FOOTAGE_FOUND.md` part 8 | Best copies are the 1919 book scans |
| Cut | `edit/build_cut.py` writes `remotion/src/Ep07Edit/cut07.json` | Times come from the voice. Render: `remotion/scripts/render-ep07.mjs` |
| Sound | `sound/SOUND_PLAN.md`, `mix07.py`, `mix_report.txt` | First mix, -14.0 LUFS. Master: `sound/bulk/mix/ep07_mix_v1.wav` (not in git) |
| Check copy | `Decision Altitude/McNish_full_check_v1_with_sound.mp4` (not in git) | Made before the last fade fixes and without the end screen |

## Next
1. The creator watches the check copy with sound and sends changes in one go.
2. Captions, then the 1080p render (with a yes), then join picture and mix. No re-render is needed to change the sound.
3. Thumbnails: number 1 comes from AI clip 1's still.
4. `shorts/shorts.md` is not written yet. The cat Short is planned for Sunday 3 January.
5. The description must credit: Nigel Cross (grave photos), David Stanley CC BY 2.0, Wellcome Collection CC BY 4.0, and `Music by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au` with the track names.
