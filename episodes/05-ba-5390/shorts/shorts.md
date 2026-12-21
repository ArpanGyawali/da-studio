# Episode 05 Shorts (British Airways 5390)

Three Shorts, English, 1080x1920, 30 fps. Built 21 Dec 2026.
The creator's rule for this episode: fewer Shorts, each one strong. Three, not five.

Files: `episodes/05-ba-5390/visuals/renders/shorts/Ep05-Short-*.mp4` (not in git).

## What is different from the Episode 04 Shorts

- **Written as Shorts.** Ep04's Shorts were windows cut from the long film. These have their own script. 14 new
  narration lines were recorded in the episode's voice (VoxCPM2, same reference and settings), and the rest are
  single lines lifted from the episode narration.
- **The first frame is the hook.** ① and ③ open on the captain lying on the roof of the jet, with a bang on frame 1.
  ② opens on the co-pilot's hands and the word ALONE.
- **No dead air.** Lines sit 0.2 s apart. The longest silence in any of the three is 1.0 s, and it is used on purpose
  (the mile countdown, the pause before the question).
- **Its own sound mix.** One music cue per Short, ducked under the voice, wind and effects on the cuts, -14 LUFS.
- **Captions.** One to three words at a time, 86 px, the word being said is bright. Radio lines are italic with a bar.
- **A whole story each.** A stranger who never sees the long video still gets a beginning, a turn and an end.

## The three

| # | File | Length | Hook on screen | Ends on |
| --- | --- | --- | --- | --- |
| ① | `Ep05-Short-1-Outside.mp4` | 55.8 s | The captain is outside the jet. | The bolt: 0.66 mm too thin |
| ② | `Ep05-Short-2-TalkMeDown.mp4` | 49.7 s | He has to land it alone. | 87 lived, including the captain |
| ③ | `Ep05-Short-3-SayItAgain.mp4` | 33.8 s | You are the storeman. | The question: do you say it again? |

All three are under 60 s. Keep them there: a Short over 60 s with a music claim is blocked worldwide.

## Scripts

New lines are marked (new). The others are the episode's own narration.

### ① Outside
1. (new) The captain of this jet is outside it. At seventeen thousand feet.
2. (new) His windscreen has just blown out, and taken him with it.
3. (new) Only his legs are still inside. The cabin crew have hold of him.
4. (new) Eighty-seven people are on board. And the only pilot left is the co-pilot.
5. Radio, read by the narrator: "The captain is half sucked out of the aeroplane, I understand. I believe he is dead."
6. They think they are holding a dead man.
7. They do not let go.
8. (new) They hold on, as the co-pilot takes the jet down. Then, on the way down,
9. And in the steward's hands, something moves.
10. The captain is kicking his legs.
11. (new) Twenty-two minutes after the bang, they are on a runway. He lived. Five months later, he was flying again.
12. (new) And it all began with one bolt, two-thirds of a millimetre too thin.

### ② Talk me down
1. (new) This co-pilot is flying a passenger jet alone. His captain is outside the window.
2. (new) For about five minutes, he cannot hear the radio over the wind. And the nearest airport is one he does not know.
3. And he tells its controller: "I am not familiar with Southampton."
4. (new) The runway is shorter than he asked for. And the aircraft is over its landing weight.
5. Radio, read by the narrator: "Talk me down all the way. I need all the help I can get."
6. Seven miles. / Five. / Four. / Three miles.
7. He can see the runway.
8. The wheels touch. The aircraft stops on the runway.
9. The controller tells him: "Fantastic approach."
10. (new) All eighty-seven people on board lived. Including the captain.

### ③ Say it again (the poll Short)
1. (new) One sentence might have kept this captain inside his aircraft.
2. (new) It was said the day before, at about four in the morning, in an aircraft parts store.
3. (new) Now you are the storeman.
4. You have done this job for sixteen years.
5. The man in front of you runs the shift. He has thirty-three years of service. He is holding the wrong bolt.
6. You have told him. He has decided. The job will carry his signature, not yours.
7. Do you say it again?

## Copy for upload

Replace `LONG_VIDEO_URL` with the long video's link once it is public.

### ① Title
`His Captain Was Outside the Jet at 17,000 ft. They Held On.`

Description:
```
10 June 1990. A windscreen blows out at 17,000 feet and the captain goes with it. The crew hold on to his legs.
Full story: LONG_VIDEO_URL

Reconstruction. Scenes are AI-generated; no real footage or real radio recording is used. Radio lines are from the
official transcript, read by the narrator.
Source: UK AAIB Aircraft Accident Report 1/92.
Music by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au
#aviation #planecrash #shorts
```

### ② Title
`Captain Outside the Window. He Had to Land It Alone.`

Description:
```
His captain is outside the windscreen. He cannot hear the radio. The nearest runway is one he has never seen.
Full story: LONG_VIDEO_URL

Reconstruction. Scenes are AI-generated; no real footage or real radio recording is used. Radio lines are from the
official transcript, read by the narrator.
Source: UK AAIB Aircraft Accident Report 1/92.
Music by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au
#aviation #pilot #shorts
```

### ③ Title
`4 a.m. He Is Holding the Wrong Bolt. Do You Say It Again?`

Description:
```
You told him once. He outranks you, and the job is his to sign. Do you say it again? Vote, then see what happened.
Full story: LONG_VIDEO_URL

Reconstruction. Scenes are AI-generated; no real footage is used.
Source: UK AAIB Aircraft Accident Report 1/92.
Music by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au
#aviation #humanfactors #shorts
```

## Settings for every Short

1. **Related video → the long episode.** It is the only link a viewer can tap. Check it on a phone.
2. **Altered or synthetic content → Yes.** Not made for kids. Category: Entertainment.
3. Keep the Scott Buckley line in the description.
4. ③ only: add the **Poll sticker** "Do you say it again?" with "Say it again" / "Leave it". Place it over the two
   boxes on the last 3 seconds; the boxes are there so the frame still works without the sticker.
5. Cover frame: ① 0:01 (captain on the roof), ② 0:04 (captain on the roof), ③ 0:20 (two bolts in the fingers).

Schedule and the measuring table are in `../publish/PUBLISHING_GUIDE.md` section 8.

## Checks kept from the film's rules

- No readable face in any shot. The roof shot shows the back of a head only.
- "Reconstruction" chip on every AI shot. The bolt photograph at the end of ① is not tagged as reconstruction.
- Radio lines carry the label "Official radio transcript, read by the narrator". No real recording is used.
- The engineer is not named. No airline name or logo.
- Amber is used only for the wrong bolt (the ring on the bolt photograph).

## Rebuild

```
python -I episodes/05-ba-5390/shorts/build_shorts.py            # audio, captions, timelines
cd remotion
node scripts/render-ep05-shorts.mjs stills <dir> 2.5             # review frames
node scripts/render-ep05-shorts.mjs render ../episodes/05-ba-5390/visuals/renders/shorts
```

Edit `shorts_spec.json` only. New narration lines: add them to `voice/lines_shorts.txt`, run
`voice/make_shorts_voice.ps1 -Only "id,id"` on the laptop (check `nvidia-smi` first), then build with `REPICK=1`.
The audio goes to `sound/bulk/mix/shorts/`, which Remotion reads through the junction
`remotion/public/episodes/05/shorts_audio` (make it once with `mklink /J`).

## Not done

- No Hindi versions.
- Topic research on rival Shorts through vidIQ was not run (it costs credits).

## Vertical roof clip (added 21 Dec 2026)

The roof shot in all three Shorts is now a clip made in 9:16 (`flow/clip.mp4`, master `22_ROOF_VERTICAL_a`,
picture mode `vert`), not a crop of the 16:9 clip. Two limits:

- The source is 480x848, so it is enlarged 2.25 times and is softer than a 1080p source would be.
- The man lies face down and leaves by the side window. The report has him on his back, out of the left
  windscreen. The shot carries the Reconstruction tag.

A second new clip (`flow/hf_20261221_114203_….mp4`) is not used: the aircraft has engines under the wings.
