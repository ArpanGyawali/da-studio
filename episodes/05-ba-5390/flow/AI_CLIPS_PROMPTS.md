# AI clips: prompt sheet v2 for Google Flow / Veo (Episode 05, BA 5390)

**v2, 15 Dec 2026.** Rewritten after the first test take of clip 01: the man was far too big for the aircraft, he came
out of a side door, and the aircraft looked like a small business jet. Every prompt now locks scale and position in
numbers, and is written for hard, photoreal, intense footage. **This sheet replaces the prompts in `shots.md`.**

## How to use this sheet
1. **16:9, best quality model, 8 seconds.** Generate 3 takes of each clip. Where a clip needs more than 8 s, use Extend
   on the chosen take. If Extend drifts, stop at 8 s; the edit covers the rest. Never loop a clip.
2. **For the two outside shots (clips 01 and 16) make a still first.** Paste the "Still first" prompt into Flow's image
   tool, make 4 stills, pick the one where the aircraft is clearly a full-size airliner and the man is small, then use
   that still as the **first frame** (frames to video) with the video prompt. This is the reliable cure for wrong size:
   the video model keeps the proportions it is given.
3. Check each take against "Must be true" and "Reject if", frame by frame.
4. Save the take that passes as the exact file name shown, in `flow/`. Each clip is used once in the film, apart from
   the planned callbacks under "Used in". Log each pick in `flow/CLIP_REVIEW.md`.

**Scale test for any outside shot (reject at a glance):** the man's visible upper body must be shorter than the
cockpit windscreen row is wide, and less than a third of the fuselage's height. A long row of cabin windows must be
visible. If he could lie across the roof and reach both sides, the take is wrong.

**The real position, for every captain shot:** he comes out through the **front-left cockpit windscreen opening**
(the forward-facing window in front of the left pilot seat). Every door is shut. From the waist up he is outside, bent
backwards and pressed against the cockpit roof by the wind. His legs stay inside. He never stands, sits or crawls on
the aircraft.

**Never in any take:** a face you could recognise, blood or injury, an airline name, logo or registration, readable
text, a modern glass cockpit.

**Count: 18 clips + 2 trials.** The trials (T1, T2) can be skipped.

---

## 1. AI_CLIP_01_CAPTAIN_ROOF

- **Save as:** `flow/AI_CLIP_01_CAPTAIN_ROOF.mp4` · 8 s · 16:9
- **Used in:** shots #3, #5 (cold open) and #32
- **Must be true:** full-size airliner with a long row of cabin windows; all doors shut; the man's upper body only,
  out of the front-left windscreen opening, bent back flat on the cockpit roof, small; two white-sleeved arms reach up
  from inside the opening; face hidden.
- **Reject if:** he is on a side door, sits, stands or crawls; his whole body is outside; he looks as big as in the
  first test; a small jet with few windows; face visible; any marking.

**v3 route (15 Dec, after the second test): build the first frame in two steps.** The image model draws the aircraft
well but cannot place a small man in this pose from words: it makes him a giant standing in the side window with extra
arms. So do not ask for both at once.

Step A, aircraft only (image tool, 4 stills, save the best as `flow/stills/CLIP01_plate.png`):
```text
Photorealistic air-to-air photograph, sharp, natural colour, no text, no people. A full-size 1960s British short-haul jet airliner in level flight at altitude, a 100-seat aircraft 32 metres long, two engines mounted on the rear fuselage, a high T-tail, low swept wings, a long unbroken row of more than twenty small oval cabin windows. Plain white upper fuselage, bare metal belly, no markings. Every door and every side window is closed and intact. Seen from a chase aircraft slightly above and ahead of the left side of the nose, so the frame holds the whole cockpit roof, the cockpit windscreens and the first ten cabin windows. The front-left forward-facing cockpit windscreen panel is missing: a dark empty opening. Nobody is visible anywhere. Low morning sun, hazy green farmland 5,000 metres below.
```
Step B: send that still to Claude. Claude places a grey guide shape of the man at true size and position on it and
returns `CLIP01_guide.png`. Step C, image edit on the guide (keep everything else):
```text
Edit this photograph. Replace the grey guide shape, and only that shape, with a photoreal man in a white pilot's shirt and dark trousers, seen from behind: he is out of the front windscreen opening from the waist up, lying bent backwards flat against the cockpit roof, arms dragged back by the wind, shirt rippling, head turned away. Keep exactly the size, position and outline of the guide shape. He has two arms only. Do not change the aircraft, the windows, the doors or the background. No one else is visible.
```
Then use the result as the first frame with the video prompt below.

**Old one-step still prompt (did not work, kept for reference):**
```text
Photorealistic air-to-air photograph, sharp, natural colour, no text. A full-size 1960s British short-haul jet airliner in level flight at altitude, a 100-seat aircraft 32 metres long with a round fuselage 3.4 metres wide, two engines mounted on the rear fuselage, a high T-tail, low swept wings, and a long unbroken row of more than twenty small oval cabin windows along its side. Plain white upper fuselage, bare metal belly, no markings of any kind. Every door is closed. Seen from a chase aircraft 30 metres away, slightly above and behind the left side of the nose, so the frame holds the cockpit, the forward door and the first ten cabin windows. The front-left cockpit windscreen panel is missing: a dark empty opening about 60 centimetres wide. A man in a white pilot's shirt is out through that opening from the waist up, bent backwards and pinned flat against the curved cockpit roof by the wind, arms dragged back toward the tail, head turned away from the camera. His legs are inside the cockpit. He is small against the aircraft: his visible upper body is about 90 centimetres long, shorter than the width of the windscreen row and less than a third of the fuselage height. Two arms in white sleeves reach up out of the opening and grip his belt. Low morning sun, hazy green farmland 5,000 metres below, thin high cloud.
```

**Video (use the chosen still as first frame):**
```text
Photorealistic live-action air-to-air footage, full frame, no border, no text. The same full-size 100-seat airliner, 32 metres long, holds level flight at 500 km/h. The man is out through the front-left cockpit windscreen opening from the waist up, bent backwards and pinned flat against the cockpit roof; he stays exactly this size and in this position, his legs inside the cockpit, every door closed. The slipstream is violent: his white shirt tears and snaps against his back, his arms are dragged straight back toward the tail and shudder, condensation streaks off the window frame. Two arms in white sleeves strain upward out of the opening, gripping his belt, slipping and re-gripping. The aircraft buffets and rolls a few degrees. The chase camera shakes, drifts slowly closer along the left side, long lens, natural motion blur, hard low sunlight glinting on rivets and panel lines. His face is never visible. Audio: deafening wind and jet roar only, no music, no voices.
```

## 2. AI_CLIP_02_CAPTAIN_INSIDE

- **Save as:** `flow/AI_CLIP_02_CAPTAIN_INSIDE.mp4` · 9 s · 16:9
- **Used in:** shots #6 (cold open) and #36
- **Must be true:** white-sleeved forearms locked round the waist of a man whose upper half is outside the front-left
  windscreen opening; only his dark trousers and belt inside; no face.
- **Reject if:** any face, a door instead of the windscreen, modern screens, readable text, any mark on skin.

```text
Photorealistic live-action footage, full frame, no border, no text. Inside the cramped two-seat cockpit of a 1960s British jet airliner, around 1990: grey metal panels, round analogue dials, worn paint, toggle switches. Camera low behind the left pilot seat, looking forward, wide lens. The front-left windscreen panel is gone: an empty frame about 60 centimetres wide, blinding white-blue sky beyond, a 500 km/h wind howling through it. A steward kneels across the left seat with his back to the camera, head out of frame, both forearms in white shirt sleeves locked around the waist of a man whose whole upper body is outside through that opening; only the man's dark uniform trousers, belt and shoes are inside, his legs jammed against the control column. The steward's arms shake with effort; his sleeves and the trouser cloth whip violently. Charts, paper and dust blast toward the camera; the control column judders; loose straps flail. Handheld, shaking hard, hard daylight, deep shadows, natural motion blur, fine dust in the light. No faces anywhere. Audio: roaring wind only.
```

## 3. AI_CLIP_07_ANKLES

- **Save as:** `flow/AI_CLIP_07_ANKLES.mp4` · 11 s (8 + Extend) · 16:9
- **Used in:** shots #7–8 (cold open), #83 and #84c
- **Must be true:** legs in dark trousers run up and out of the empty front-left windscreen frame; two hands grip the
  ankles; the knuckles whiten, slip and re-grip once; camera locked off; no face.
- **Reject if:** any face, limp or lifeless legs, any mark on skin, the camera moves.

**v3 (15 Dec, first take failed: feet resting on the panel, hands clasped on the shins, glass in the window).**
The true geometry, from Ogden's own account: the captain's feet were hooked over the back of the captain's seat and
the steward held his ankles; the legs ran forward from there and out through the opening. Make a still first with
this prompt, check it, then use it as the first frame with the same prompt.

```text
Photorealistic live-action footage, full frame, no border, no text. Tight close-up from behind the left pilot seat in the cockpit of a 1960s jet airliner around 1990. Nearest the camera, at the top of the worn seat back, are two black leather shoes, soles toward the camera, heels hooked over the top edge of the seat back. Each ankle, just above the shoe, is gripped by one bare hand: the left hand wrapped completely around the left ankle, the right hand wrapped completely around the right ankle, fingers and thumbs closed tight like gripping a rope, knuckles white, tendons standing out. The hands belong to a man behind the seat whose forearms in white shirt sleeves enter from the bottom of the frame. From the ankles, two straight legs in dark uniform trousers stretch away from the camera, pulled taut, forward over the seat and out through the front-left windscreen opening, which has no glass in it at all: an empty metal frame with blinding sky beyond, where the legs disappear into the glare. The legs are under tension, dragged forward by the wind, not resting on anything. The trouser cloth snaps like a flag; the hands are pulled forward a centimetre, then haul back harder. Shallow depth of field on the hands and ankles, sharp skin and fabric texture, hard side light, locked-off camera, the frame vibrating with the airframe. No faces. Audio: roaring wind only.
```

## 4. AI_CLIP_05_SEAT_EMPTY

- **Save as:** `flow/AI_CLIP_05_SEAT_EMPTY.mp4` · 8 s · 16:9
- **Used in:** shots #1–2 (cold open, behind the radio card) and #31
- **Must be true:** left seat empty, harness straps whipping; empty front-left windscreen frame with mist streaming
  out; the right-hand pilot only as a shoulder and one hand from behind.
- **Reject if:** anyone in the left seat, any face, modern screens, straps not moving.

```text
Photorealistic live-action footage, full frame, no border, no text. The cockpit of a 1960s British jet airliner around 1990, grey metal panels and round analogue dials, seen from just behind and to the right of the left pilot seat. The seat is empty. Its released shoulder harness straps thrash and crack in a violent wind. The front-left windscreen panel in front of it is gone: an empty frame of white sky, and thick white condensation mist is being sucked out through it in fast streams. A broken cockpit door panel lies across the radio console between the two seats. Paper, dust and a loose headset whirl through the air. At the right edge of frame, the shoulder and one hand of the right-hand pilot gripping his control column, seen from behind, knuckles tight, face not visible. Handheld, shaking hard, hard cold daylight, natural motion blur. Audio: explosive roaring wind only.
```

## 5. AI_CLIP_06_THROTTLES

- **Save as:** `flow/AI_CLIP_06_THROTTLES.mp4` · 14 s (8 + Extend) · 16:9
- **Used in:** shots #4 (cold open, first 3 s) and #37
- **Must be true:** first 3 s the right hand rests on two throttle levers; then it pulls both fully back and the
  horizon rises as the nose drops; ends on an oxygen mask swinging in its holder, untouched; no face.
- **Reject if:** face visible, the pull starts before 3 s, the mask is worn or touched.

```text
Photorealistic live-action footage, full frame, no border, no text. Cockpit of a 1960s jet airliner around 1990, from behind and to the right of the right-hand pilot seat. For the first three seconds a pilot's right hand rests on two worn metal throttle levers on the centre console, bright white sky through the windscreen, wind tearing in from the missing window on the left, his white sleeve rippling. Then the hand closes and hauls both levers fully back in one hard movement. Through the windscreen the horizon swings up steeply as the nose drops into a fast descent; loose paper streams across the cockpit; the panel shakes. The camera tilts down to an oxygen mask hanging in its holder beside the seat, swinging hard, untouched. Only his right arm, shoulder and the back of his headset are ever visible. Handheld, hard light, natural motion blur, sharp detail on the worn levers. Audio: roaring wind only.
```

## 6. AI_CLIP_08_SIDE_WINDOW

- **Save as:** `flow/AI_CLIP_08_SIDE_WINDOW.mp4` · 8 s · 16:9
- **Used in:** shot #39
- **Must be true:** the shape outside the left side window is blurred white cloth and an arm, never sharp; two hands
  inside reach past it; focus stays on the window frame.
- **Reject if:** the outside shape turns sharp, any face or feature, any mark on skin.

```text
Photorealistic live-action footage, full frame, no border, no text. Inside the cockpit of a 1960s jet airliner around 1990: the small square side window beside the left pilot seat, its metal frame scratched and worn, in sharp focus. Pressed against the outside of the glass is a soft, out-of-focus shape of white shirt cloth and an arm, flattened by the wind and shuddering, with no features visible at any moment. Beyond it, glaring sky. In the foreground two hands in white sleeves brace on the window frame, fingers straining. Very shallow depth of field: focus stays on the frame edge and the hands and never reaches the shape outside. Handheld, shaking with the airframe, hard daylight. Audio: roaring wind only.
```

## 7. AI_CLIP_15_KICK

- **Save as:** `flow/AI_CLIP_15_KICK.mp4` · 14 s (8 + Extend) · 16:9
- **Used in:** shot #89
- **Must be true:** same framing as clip 07 in warmer, hazier light; for 3 s only the cloth moves; then the feet kick
  twice, hard, and the hands clamp tighter; camera locked off.
- **Reject if:** the kick starts before 3 s, a face is visible, the camera moves.
- **Tip:** start it from the last frame of your chosen clip 07 take so the two match.

```text
Photorealistic live-action footage, full frame, no border, no text. Extreme close shot, low in the cockpit of a 1960s jet airliner around 1990, in warm, low, hazy morning light. A pair of legs in dark uniform trousers, dark socks and black shoes runs from beside the control column up and out through the empty front-left windscreen frame. Two hands in white shirt sleeves hold the ankles; a lap-belt strap is tight across the bottom of the frame. For the first three seconds nothing moves except the cloth fluttering in the wind. Then, suddenly, both feet jerk and kick twice, hard, with real force; the hands are thrown, then clamp down tighter, knuckles white. Shallow depth of field, sharp skin and fabric texture, locked-off camera. No faces. Audio: wind only.
```

## 8. AI_CLIP_18_RUNWAY_FRAME

- **Save as:** `flow/AI_CLIP_18_RUNWAY_FRAME.mp4` · 11 s (8 + Extend) · 16:9
- **Used in:** shot #94
- **Must be true:** from behind the left seat through the empty frame (no glass), a short runway far ahead grows
  slowly; legs held at the ankles along the lower edge; a slow, shallow approach.
- **Reject if:** glass in the frame, any face, readable instruments, a steep dive.

```text
Photorealistic live-action footage, full frame, no border, no text. Inside the cockpit of a 1960s jet airliner around 1990, camera low behind the left pilot seat, looking forward through the empty front-left windscreen frame, no glass in it. Warm hazy morning light, green English fields and hedgerows sliding beneath, and far ahead, small, a short grey runway with white markings that slowly grows as the aircraft sinks toward it on a shallow approach. Along the lower edge of the frame a pair of legs in dark uniform trousers runs up and out through the opening, held at the ankles by two hands in white sleeves; the cloth buffets. The airframe shudders and rocks in low turbulence. Instruments out of focus and unreadable. Slight handheld shake, natural motion blur on the ground rushing below. No faces. Audio: wind and engine whine only.
```

## 9. AI_CLIP_04_MIST

- **Save as:** `flow/AI_CLIP_04_MIST.mp4` · 11 s (8 + Extend) · 16:9
- **Used in:** shot #29 (the bang)
- **Must be true:** one calm second, then white mist fills the cabin in an instant; paper and napkins fly forward at
  the camera; passengers only as backs of heads.
- **Reject if:** any face, readable text or logo, the mist builds slowly.

```text
Photorealistic live-action footage, full frame, no border, no text. The cabin of a single-aisle jet airliner around 1990, patterned cloth seats, overhead lockers, seen from the front galley looking back down the aisle. About eighty passengers are seen only as the backs of heads above the seat backs. A meal trolley stands in the aisle. One calm second. Then, with a violent jolt, the entire cabin fills with dense white mist in a single instant; napkins, papers and plastic cups are ripped forward toward the camera; the galley curtain snaps flat; the trolley jumps and rattles; heads duck down. The mist thins in streaks as it is pulled forward. Camera locked off, then shaking hard. No faces, no logos, no readable text. Audio: one deep bang, then rushing air.
```

## 10. AI_CLIP_03_HARNESS

- **Save as:** `flow/AI_CLIP_03_HARNESS.mp4` · 10 s (8 + Extend) · 16:9
- **Used in:** shot #21
- **Must be true:** a hand presses the harness release; both shoulder straps slide back off the shoulders; then the
  hand loosens the lap strap; only hand, white shirt shoulder and seat back.
- **Reject if:** any face, the straps stay on, modern cockpit.

```text
Photorealistic live-action footage, full frame, no border, no text. Calm, bright morning in the cockpit of a 1960s jet airliner around 1990 during a smooth climb, seen from behind and slightly beside the left pilot seat. A pilot's hand presses the release on a four-point harness buckle at his lap; the two shoulder straps slide back off his shoulders and retract over the top of the seat. Then the hand eases the lap strap a little looser. Only the hand, a white shirt shoulder with a captain's epaulette and the worn seat back are visible; no face. Through the intact windscreen, blue sky and thin cloud below. Sunlight on worn metal, dust in the light. Slow, steady push in. Audio: quiet engine hum only.
```

## 11. AI_CLIP_10_STORE_COUNTER

- **Save as:** `flow/AI_CLIP_10_STORE_COUNTER.mp4` · 16 s (8 + Extend) · 16:9
- **Used in:** shots #51, #104b and the Rewind
- **Must be true:** two men chest to waist, faces out of frame; an open palm with one small countersunk bolt; locked
  off for 6 s, then a very slow push to the bolt; screen text unreadable.
- **Reject if:** any face, readable text, a logo, more than one bolt, the push starts early.

```text
Photorealistic live-action footage, full frame, no border, no text. A small aircraft parts store at about four in the morning, around 1990: harsh, slightly green strip light, a scuffed counter, a beige computer terminal glowing with unreadable green characters, and behind it a tall rotating carousel cabinet of hundreds of small metal drawers. Two men stand either side of the counter, seen only from chest to waist, faces out of frame. One, in oil-marked work overalls, holds out an open, grimy palm with a single small countersunk steel bolt lying in it. The other, behind the counter, rests one hand flat on the counter and does not move. Total stillness. Camera locked off for six seconds, then a very slow push in until the bolt in the palm fills the frame, every thread sharp. Shallow depth of field. Audio: strip-light hum only.
```

## 12. AI_CLIP_17_STORE_POV

- **Save as:** `flow/AI_CLIP_17_STORE_POV.mp4` · 23 s (8 + two Extends) · 16:9
- **Used in:** shots #112–113 (the closing question)
- **Must be true:** across the counter a man seen chest down holds out an open palm with one bolt; almost still, a
  very slow push; at the end the hand closes on the bolt and lowers out of frame.
- **Reject if:** any face, the hand closes early, more than one bolt, readable text.

```text
Photorealistic live-action footage, full frame, no border, no text. Point of view from behind the counter of a small aircraft parts store at about four in the morning, around 1990, harsh slightly green strip light. Directly across the counter a man in oil-marked work overalls, seen only from the chest down, holds his open, grimy palm out toward the camera with one small countersunk steel bolt in the centre of it. Behind him, out of focus, a tall carousel of small metal drawers. He waits. Almost no movement: a very slow push toward the bolt, his fingers shifting slightly. In the final seconds the hand slowly closes around the bolt and lowers out of frame. Shallow depth of field, sharp skin and metal texture. No faces. Audio: strip-light hum only.
```

## 13. AI_CLIP_16_LANDING

- **Save as:** `flow/AI_CLIP_16_LANDING.mp4` · 10 s (8 + Extend) · 16:9
- **Used in:** shot #95 and the Rewind
- **Must be true:** a full-size unmarked twin-jet with a long row of cabin windows touches down from the left, tyre
  smoke, slows hard and stops; too far to see the cockpit.
- **Reject if:** a small business jet, any airline name or registration, cockpit detail visible, fire or a crash.
- **Tip:** make a still first with the first two sentences, check the aircraft is a full-size airliner, then use it
  as the first frame.

```text
Photorealistic live-action footage, full frame, no border, no text. Hazy summer morning at a small English airport: a short runway with grass either side. Long telephoto lens from 600 metres to the side. A full-size 1960s British jet airliner, 32 metres long, a 100-seat aircraft with a long row of more than twenty cabin windows, two engines on the rear fuselage and a high T-tail, plain white and bare metal with no markings, comes in from the left, nose high, and touches down hard: a burst of blue tyre smoke, the nose drops, the engines bellow in reverse thrust, spray and dust tear off the runway. It slows hard and comes to a stop on the runway. The cockpit is too distant to show any detail. Tracking pan, strong heat shimmer, compressed telephoto perspective. Audio: jet roar in reverse thrust only.
```

## 14. AI_CLIP_09_HANGAR_NIGHT

- **Save as:** `flow/AI_CLIP_09_HANGAR_NIGHT.mp4` · 14 s (8 + Extend) · 16:9
- **Used in:** shot #42
- **Must be true:** night apron under orange floodlights; a slow push to a hangar with doors partly open and the nose
  of a plain full-size twin-jet lit inside; deserted.
- **Reject if:** any readable sign or logo, any person, a modern aircraft, a small jet.

```text
Photorealistic live-action footage, full frame, no border, no text. Three in the morning on a dry concrete airport apron around 1990, orange sodium floodlights, still air, deep black sky. A slow, low push across the empty apron toward a very large aircraft maintenance hangar whose doors stand partly open. Inside, under cold white strip lights, the nose and cockpit of a full-size 1960s jet airliner, plain white and bare metal, towering over a wheeled work platform beside it. Long hard shadows, light spilling out across the concrete, moths in the floodlight beams. Deserted. No signs, no logos. Audio: distant generator hum only.
```

## 15. AI_CLIP_13_NOSE_PLATFORM

- **Save as:** `flow/AI_CLIP_13_NOSE_PLATFORM.mp4` · 10 s (8 + Extend) · 16:9
- **Used in:** shot #60
- **Must be true:** the engineer is small against the nose; the platform stands too far to the side; he leans out past
  the rail; right hand on the screwdriver, left hand over the bolt head; face not visible.
- **Reject if:** face visible, platform centred, hands the wrong way round, the man too big for the aircraft.

```text
Photorealistic live-action footage, full frame, no border, no text. Inside an aircraft hangar at night around 1990, cold white strip lights. From behind and below: the nose of a full-size 1960s jet airliner fills the frame, its cockpit windscreens four metres above the floor. An engineer in overalls, small against the nose, stands on a wheeled metal work platform that has been set too far to one side. He leans out past the platform's safety rail and stretches awkwardly across the curved nose to reach a row of small countersunk bolts around a newly fitted cockpit windscreen. His right hand works a torque screwdriver; his left hand steadies the bit in the bolt, covering the bolt head. His head is turned to the glass, away from the camera. Tired, strained posture. Slow push in, slight sway, sharp reflections in the new glass. Audio: hangar hum and the click of the screwdriver.
```

## 16. AI_CLIP_11_PIER_CAROUSEL

- **Save as:** `flow/AI_CLIP_11_PIER_CAROUSEL.mp4` · 11 s (8 + Extend) · 16:9
- **Used in:** shot #56
- **Must be true:** rows of small drawers with faded labels in poor light; a man's shadow falls across them; a hand
  opens one drawer; the focus slips so the labels go soft.
- **Reject if:** labels stay sharp enough to read, any face.

```text
Photorealistic live-action footage, full frame, no border, no text. A small unmanned parts store under an airport building at night around 1990: one weak yellow lamp, rows of small metal drawers, their paper labels old, faded and curling, too worn to read. A man's shadow falls across the drawers. Close on the faded labels; a hand in an overall sleeve moves along the row, stops, and pulls one drawer open; small steel bolts shift inside. Then the focus slips and the labels dissolve into soft blur. Dust in the lamplight, deep shadow. Slow drift in. No faces. Audio: silence and the scrape of the drawer.
```

## 17. AI_CLIP_12_BOLTS_FINGERS

- **Save as:** `flow/AI_CLIP_12_BOLTS_FINGERS.mp4` · 8 s · 16:9
- **Used in:** shot #57
- **Must be true:** macro: two small countersunk bolts held side by side between finger and thumb, rolled together;
  they look the same.
- **Reject if:** the bolts look clearly different, any face, text in frame.

```text
Photorealistic live-action macro footage, full frame, no border, no text. Dim yellow light. Two small steel countersunk bolts, each about two centimetres long, held side by side between a man's grimy forefinger and thumb, while the forefinger and thumb of his other hand slowly roll them against each other. To the eye they look identical. Extreme shallow depth of field, every thread and fingerprint ridge sharp, dust drifting through the light, slow drift. Only fingers and bolts in frame. Audio: near silence.
```

## 18. AI_CLIP_14_NEXT_NIGHT

- **Save as:** `flow/AI_CLIP_14_NEXT_NIGHT.mp4` · 12 s (8 + Extend) · 16:9
- **Used in:** shot #67
- **Must be true:** a workbench with a clean cloth, a neat row of small countersunk bolts and a torque screwdriver; a
  hand picks one bolt, turns it, pauses, and puts it back.
- **Reject if:** any face, the bolt is not put back, readable text.

```text
Photorealistic live-action footage, full frame, no border, no text. An aircraft hangar at night around 1990, cold strip light. On a steel workbench, a clean cloth with a neat row of small countersunk steel bolts laid out ready, a torque screwdriver beside them. A hand in an overall sleeve enters, picks up one bolt, turns it slowly in the light, stops, holds it still for two seconds, and sets it back in the row. Only the hand and the bench in frame. Shallow depth of field, sharp metal texture, slow push in. Audio: hangar hum only.
```

## 19. AI_CLIP_T1_FIRE_CREW (trial, can skip)

- **Save as:** `flow/AI_CLIP_T1_FIRE_CREW.mp4` · 7 s · 16:9 · shot #97 (fallback: a graphic)
- **Must be true:** everyone small and far away; a stopped full-size twin-jet, red fire engines, a white ambulance,
  firefighters on a platform at the cockpit, passengers on airstairs.
- **Reject if:** any face, any injury, readable markings, modern vehicles.

```text
Photorealistic live-action footage, full frame, no border, no text. Long telephoto lens, wide and distant, hazy morning: a full-size 1960s jet airliner, plain white and bare metal, stopped on a runway. Red 1980s fire engines and a small white ambulance are parked by its nose with blue lights turning; tiny firefighters in yellow helmets work from a raised platform at the cockpit; far along the fuselage, passengers walk down airstairs. Everyone is small and indistinct. Heat shimmer, slow push. Audio: distant engines and sirens winding down.
```

## 20. AI_CLIP_T2_FIELD (trial, can skip)

- **Save as:** `flow/AI_CLIP_T2_FIELD.mp4` · 5 s · 16:9 · shot #100 (fallback: a graphic)
- **Must be true:** a curved windscreen panel lying in long summer grass, a few bolts still in its edge; no people.
- **Reject if:** any person, readable text, a crash scene.

```text
Photorealistic live-action footage, full frame, no border, no text. A thick curved aircraft cockpit windscreen panel, about one metre across, lying flat and unbroken in long summer grass at the edge of an English field on a bright day; a few small bolts still sit in the metal edge of its frame; the glass reflects moving cloud. Insects, wind in the grass. Deserted. Slow push in. Audio: birdsong and wind.
```
