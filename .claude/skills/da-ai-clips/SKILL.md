---
name: da-ai-clips
description: Write the Flow / Veo / Nano Banana prompt sheet for a Decision Altitude episode, review the clips the creator generates, and cut the usable parts. Use when the shot list names AI clips, when the creator sends a generated still or clip to judge, or when clips arrive in the episode's flow folder.
---

# Decision Altitude: AI stills and clips

The creator generates; you write the prompts, judge the results and cut them. Worked example:
`episodes/05-ba-5390/flow/AI_CLIPS_PROMPTS.md` (sheet v4), `flow/CLIP_REVIEW.md`, `flow/cut/make_cuts.py`.

## What is settled (do not ask again)

- **Still first, then video.** Text-to-video fails on people, scale and unusual poses. For any shot with a person,
  a specific object or a hard pose: a Nano Banana / Flow image prompt first, the creator sends the still, you check
  it, then a video prompt that starts from that still. Plain wide atmosphere shots may go straight to video.
- **Hard shots in two steps:** an empty plate (the aircraft, the room) → you draw a plain grey guide shape where the
  person goes (PIL) → an image edit replaces the shape. This fixed the roof shot that three direct prompts could not.
- **Prompts are solid, intense and hyper-realistic:** lens and distance, time of day and light, weather, materials,
  what moves. Give sizes in numbers when scale matters ("the man is one-fifth the height of the fuselage").
- **Direct the camera in every video prompt:** handheld push-in, slow slide, tilt, rack focus. Never "locked off":
  it produces a moving still.
- **Simple poses work:** side views, backs, hands, feet, silhouettes. Avoid interlocked bodies and hands on faces.
- **Start with** "Full-frame documentary footage, no border, no on-screen text". Do not write "35mm film", "body",
  "kneeling". Period details (year, cockpit type, uniforms) stated plainly.
- **Never:** a recognisable real person's face, blood or injury, airline names, logos, registrations.
- **Vertical versions** for Shorts are prompted in 9:16, not cropped from 16:9.
- Clip length = longest on-screen use + 1 to 2 s. Each clip is used once.

## Order of work

1. From `shots.md`, write the sheet: for each clip its id, the beat, STILL prompt (if needed), VIDEO prompt,
   "must show" and "must not show". Put the strongest shots first; the creator works top down.
2. When a still comes back: check scale, hands and limb count, period, text or logos, the face. Say yes, or give a
   corrected prompt at once. Do not send the creator round the same failure twice: change the approach.
3. When clips arrive in `flow/`: check each decodes fully, then judge **from 8 or more frames each**, never four.
   Write `flow/CLIP_REVIEW.md`: clean / usable with trim or crop / unusable, with the clean time range and why.
4. Cut the masters (`flow/cut/cuts.json` + `make_cuts.py`): trim to the clean range, crop out the abnormal part.
   Never slow a clip below 0.8×.
5. Tell `da-edit` which beats have no usable clip, with a fallback (graphic, another clip, a re-generate request).

## Checks before handing over

- Every kept clip: no extra limbs, no second pilot or glass cockpit in a 1990 scene, the right kind of object in
  close-up (bolt heads, instruments), no readable face.
- Close-ups of technical objects are compared with the real photograph from the report.
- The review says plainly that motion was judged from frames, if you have not watched the clips.

## What went wrong before (check for it)

- Man too large against the aircraft; man standing at a side door; extra arms: fixed by the plate + guide route.
- Feet on the dashboard, three shoes: fixed by reframing to a plain side view.
- A modern cockpit slipped into the cold open: check the period in every frame you sample.
- A requested pose never came out right (bear hug, hand closing): stop after two tries and re-plan the shot.

## Ask the creator when

- A shot needs a third attempt (offer the fallback instead).
- A still is good but shows a face: it can be kept for a thumbnail edit only.
