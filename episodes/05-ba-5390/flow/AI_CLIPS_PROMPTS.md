# AI clips: prompt sheet v4 (Episode 05, BA 5390): still first, then a cinematic video

**v4, 15 Dec 2026.** What the test takes taught us:
- Text-to-video gets people and scale wrong (a giant on the roof, three shoes, feet on the panel). **A checked still
  as the first frame fixes it.** So every clip with a person or an unusual pose now has a STILL prompt (Nano Banana /
  Flow image tool) and a VIDEO prompt that starts from that still.
- A video prompt that says "locked off" gives a moving photograph. **Every video prompt now directs the camera.**
- Side views and plain poses work. Odd angles do not. Shots are re-framed to what the model can draw.

## How to work
1. **Still:** paste the STILL prompt, 16:9, make 4. Keep one that passes "Accept the still if". Save it in
   `flow/stills/` as `CLIPnn_still.png`.
2. **Video:** frames to video, the still as first frame, paste the VIDEO prompt, 8 s, best model, 3 takes.
3. Longer than 8 s: Extend the chosen take. If it drifts, stop at 8 s; the edit covers the rest. Never loop.
4. Save the take that passes as the file name shown. Log picks in `flow/CLIP_REVIEW.md`.

**Reject any take, always:** a recognisable face · blood or injury · an airline name, logo or registration · readable
text · a modern glass cockpit · extra hands, shoes or limbs · glass in the opening the captain went through.

**The real position:** he went out through the **front-left cockpit windscreen**, from the waist up, pinned back
against the roof, legs inside, unconscious. He never pushes, climbs or looks around. All doors shut.

**One cockpit for all inside shots.** Put this sentence in mind when judging stills, so the shots match: narrow
two-seat cockpit of a 1960s jet airliner, grey-green metal walls, round analogue dials, worn black seats, white
short-sleeved crew shirts, dark trousers, black shoes.

Order below = priority. 18 clips + 2 trials (T1, T2 can be skipped).

---

## 1. AI_CLIP_01_CAPTAIN_ROOF · 8 s · shots #3, #5, #32
**Still: done.** Use `flow/stills/` → the second edit (small man seen from behind on the roof, built from
`CLIP01_guide.jpg`). Do not use the close one with the visible face.

VIDEO:
```text
Photorealistic cinematic air-to-air footage, full frame, no border, no text. Continue this exact shot. The full-size airliner holds level flight at 500 km/h. The man stays exactly this size and in this position: out through the front-left cockpit windscreen opening from the waist up, pinned against the cockpit roof by the wind, legs inside. He is limp and does not move by himself: he never pushes, grips, climbs or lifts his head. Only the wind moves him: his white shirt tears and snaps against his back, his arms shudder and are dragged back toward the tail. Two hands in white sleeves reach up from inside the opening and grip his belt, straining. The aircraft buffets and rolls a few degrees. The chase camera, shaking, slides slowly forward and closer along the left side of the nose, long lens, natural motion blur, low sun flaring off the metal, rivets and panel lines sharp. His face is never visible. Audio: deafening wind and jet roar only, no music, no voices.
```
Reject: he lifts his head, grows, climbs further out, or a face shows.

## 2. AI_CLIP_07_ANKLES · 11 s · shots #7–8, #83, #84c
**Still: done** (side view: man in white shirt, strapped in, one hand round each ankle of the legs that go out through
the opening). Save it as `flow/stills/CLIP07_still.png`.

VIDEO A (push-in):
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. Continue this exact scene as a tense handheld shot inside a violently shaking cockpit. The camera starts on this frame, then pushes in slowly and unsteadily toward the two hands gripping the ankles, jolting with every buffet of the airframe, until the white knuckles and straining tendons fill the frame. Shallow depth of field: focus hunts for a moment, then snaps sharp on the hands. A violent wind tears through the open windscreen: the trouser cloth snaps like a flag, the shirt sleeves whip, dust and scraps of paper streak past the lens. The legs are dragged toward the opening; the hands slip down the ankles, the man is pulled forward against his straps, then he clamps tight and hauls back with his whole weight, arms shaking. Light flares from the open windscreen and sweeps across the frame as the aircraft rolls. The camera moves only forward and sideways, never upward: his head stays above the top of the frame and no face is ever visible. Exactly two legs, two shoes, two hands. Audio: roaring wind only, no voices, no music.
```
VIDEO B (slide along the legs, for the later returns to this shot):
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. Continue this exact scene. The camera, handheld and shaking with the airframe, slides low from the two hands gripping the ankles along the taut legs toward the open windscreen, where the legs vanish into blinding white sky and roaring wind, holds there for a moment as the cloth snaps violently, then whips back to the hands as they slip and clamp tight again, knuckles white. Shallow depth of field, focus pulling between the hands and the opening, lens flare from the sky, dust and paper streaking past. The aircraft rolls and the light swings across the cockpit. The camera stays at ankle height and never rises: no face is ever visible. Exactly two legs, two shoes, two hands. Audio: roaring wind only, no voices, no music.
```

## 3. AI_CLIP_15_KICK · 14 s · shot #89
**Still:** the last frame of your chosen clip 07 take (so the two match). If Flow cannot do that, use the clip 07 still.

VIDEO:
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. Continue this exact scene. The light is warmer and hazier now. For the first three seconds almost nothing moves: a slow, slight handheld drift toward the hands on the ankles, cloth rippling, the airframe trembling. Then, without warning, both feet jerk and kick twice, hard, with real force. The camera jolts with the shock; the man's hands are thrown forward, then clamp down tighter on the ankles; he braces back against his seat straps and holds. The camera settles close on his hands, focus sharp on the knuckles. Exactly two legs, two shoes, two hands; his head stays above the top of the frame; no face is ever visible. Audio: wind only.
```
Reject: the kick starts before 3 s, or a face shows.

## 4. AI_CLIP_02_CAPTAIN_INSIDE · 9 s · shots #6, #36
STILL:
```text
Photorealistic film still, side view, sharp, natural colour, no text. Inside the narrow cockpit of a 1960s jet airliner, grey-green metal walls, round analogue dials. The camera looks across the cockpit from the right side at waist height. On the left of the frame is the front windscreen opening with no glass in it, an empty metal frame full of blinding white sky. A man in a white short-sleeved shirt, seen from behind and the side, is thrown forward across the left pilot seat with both arms wrapped tightly around the hips of a second man, like a rugby tackle. The second man is going out through the opening: only his hips, black belt, dark uniform trousers and black shoes are inside the cockpit; everything above his waist is outside and cannot be seen. The first man's face is pressed against the other's back and hidden; his forearms are locked together, muscles straining, shirt rippling. Paper and dust fly through the air. Hard daylight from the opening, deep shadows. No faces. Exactly two men.
```
Accept the still if: a clear bear-hug round the hips, the upper half of the second man is outside, no face, no glass.

VIDEO:
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. Continue this exact scene, handheld, shaking hard. A violent wind howls through the open windscreen. The man being pulled outside is dragged a few centimetres further through the opening; the man holding him is hauled forward with him, his shoes sliding on the floor, then he digs in, locks his arms tighter and heaves back. The camera lurches in from the side toward the locked forearms and the black belt, focus snapping onto the straining hands. Shirts whip, charts and paper blast past the lens, a loose strap thrashes, light flares from the opening as the aircraft rolls. No face is ever visible: the holder's face stays pressed into the other man's back. Exactly two men. Audio: roaring wind only.
```

## 5. AI_CLIP_05_SEAT_EMPTY · 8 s · shots #1–2, #31
STILL:
```text
Photorealistic film still, sharp, natural colour, no text. The cockpit of a 1960s jet airliner, grey-green metal, round analogue dials, seen from just behind and to the right of the left pilot seat. The left seat is empty, its black shoulder harness straps loose and flung upward by wind. The front-left windscreen panel in front of it is missing: an empty metal frame of white sky with white mist streaming out through it. A broken door panel lies across the console between the two seats. Paper and dust hang in the air. At the right edge of the frame, the shoulder, arm and one hand of the right-hand pilot gripping his control column, seen from behind, white short-sleeved shirt, headset, face not visible. Hard cold daylight.
```
Accept the still if: left seat empty, opening has no glass, the pilot is only a shoulder and hand from behind.

VIDEO:
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. Continue this exact scene, handheld, shaking violently. The camera pushes past the empty seat toward the open windscreen frame as thick white mist is sucked out through it in fast streams. The loose harness straps thrash and crack in the wind; paper, dust and a headset whirl past the lens; the control column judders. At the right edge the pilot's hand tightens on his controls, knuckles whitening. The camera jolts, recovers, and ends close on the empty seat with the straps whipping against blinding sky. The left seat stays empty. No face is ever visible. Audio: explosive roaring wind only.
```

## 6. AI_CLIP_06_THROTTLES · 14 s · shots #4, #37
STILL:
```text
Photorealistic film still, sharp, natural colour, no text. Cockpit of a 1960s jet airliner, grey-green metal, round analogue dials, seen from behind and to the right of the right-hand pilot seat. In the centre of the frame a pilot's right hand rests on two worn metal throttle levers on the centre console. Only his right arm in a white short-sleeved shirt, his shoulder and the back of his headset are visible; no face. Through the windscreen ahead, bright white sky and a level horizon. On the right side wall an oxygen mask hangs in its holder. Paper lifts in a wind coming from the left. Hard daylight.
```
Accept the still if: one hand on two levers, no face, mask hanging at the side.

VIDEO:
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. Continue this exact scene, handheld. For the first three seconds the hand rests on the throttle levers, sleeve rippling, the camera creeping in. Then the hand closes and hauls both levers fully back in one hard movement. Through the windscreen the horizon swings up steeply as the nose drops into a fast descent; the panel shakes, loose paper streams across the cockpit, sunlight sweeps over the dials. The camera whips down and right to the oxygen mask in its holder, swinging hard, untouched, and holds on it. Only his right arm, shoulder and the back of his headset are ever visible. Audio: roaring wind only.
```
Reject: the pull starts before 3 s, the mask is worn or touched, a face shows.

## 7. AI_CLIP_18_RUNWAY_FRAME · 11 s · shot #94
STILL:
```text
Photorealistic film still, sharp, natural colour, no text. From the back of the cockpit of a 1960s jet airliner, looking forward between the two pilot seats. The left seat is empty. The front-left windscreen panel is missing: an empty metal frame with no glass. Through it, warm hazy morning light, green English fields, and far ahead and small, a short grey runway with white markings. In the lower left foreground, soft and out of focus, a pair of legs in dark trousers runs forward and out through that opening, held at the ankles by two hands in white sleeves. On the right, the back of the right-hand pilot's shoulder and headset, his hands on the control column, no face. Instruments out of focus and unreadable.
```
Accept the still if: runway visible through an opening with no glass, legs soft in the foreground, no face.

VIDEO:
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. Continue this exact scene. The camera, handheld and trembling with the airframe, pushes slowly forward toward the empty windscreen frame as the aircraft sinks on a shallow approach: fields and hedgerows slide beneath, and the short runway ahead grows steadily larger and nearer. Focus pulls from the soft legs in the foreground to the runway. The airframe rocks in low turbulence; the pilot's hands make small quick corrections on the column; wind buffets the trouser cloth. Warm haze, natural motion blur on the ground rushing below. A slow, shallow descent, never a dive. No face is ever visible. Audio: wind and engine whine only.
```

## 8. AI_CLIP_08_SIDE_WINDOW · 8 s · shot #39
STILL:
```text
Photorealistic film still, sharp foreground, no text. Inside the cockpit of a 1960s jet airliner: the small side window beside the left pilot seat, its scratched metal frame in sharp focus. Pressed against the outside of the glass is a soft, completely out-of-focus shape of white shirt cloth and an arm, flattened by wind, with no features of any kind. Beyond it, glaring sky. In the foreground two hands in white sleeves brace on the window frame, fingers straining. Very shallow depth of field. Hard daylight.
```
Accept the still if: the shape outside is a blur of cloth, nothing more.

VIDEO:
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. Continue this exact scene, handheld, shaking with the airframe. The camera edges closer to the window frame; the hands shift and brace harder, fingers whitening. Outside the glass the blurred shape of white cloth shudders and flattens in the wind. Focus stays locked on the frame edge and the hands and never reaches the shape outside. Light swings across the glass as the aircraft rolls. No features, no face, at any moment. Audio: roaring wind only.
```

## 9. AI_CLIP_03_HARNESS · 10 s · shot #21
STILL:
```text
Photorealistic film still, sharp, natural colour, no text. Calm bright morning in the cockpit of a 1960s jet airliner in a smooth climb, seen from behind and slightly beside the left pilot seat. A pilot sits in the seat wearing a four-point harness: two black shoulder straps over a white short-sleeved shirt with a captain's epaulette. His right hand is at the round buckle at his lap. Only his hand, shoulder, the straps and the worn seat back are visible; no face. Through the intact windscreen, blue sky and thin cloud below. Sunlight on worn metal, dust in the light.
```
VIDEO:
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. Continue this exact scene, calm and quiet. A slow, smooth push in over the pilot's shoulder. His hand turns the buckle release; both shoulder straps slide back off his shoulders and retract over the top of the seat. He eases the lap strap a little looser and rests his hand. Sunlight moves gently across the panel as the aircraft climbs. Focus settles on the released straps hanging slack behind his shoulder. No face. Audio: quiet engine hum only.
```

## 10. AI_CLIP_10_STORE_COUNTER · 16 s · shots #51, #104b, Rewind
STILL:
```text
Photorealistic film still, sharp, no readable text. A small aircraft parts store at four in the morning, around 1990: harsh, slightly green strip light, a scuffed counter, a beige computer terminal glowing green with unreadable characters, and behind it a tall cabinet of hundreds of small metal drawers. Two men stand either side of the counter, seen only from chest to waist, faces above the top of the frame. One, in oil-marked blue work overalls, holds out an open, grimy palm with exactly one small countersunk steel bolt lying in it. The other, in a grey store coat behind the counter, rests one hand flat on the counter.
```
Accept the still if: one bolt, no faces, no readable text.

VIDEO:
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. Continue this exact scene. Total stillness for the first five seconds: the two men do not move, the strip light flickers once. Then a very slow, steady push in toward the open palm, focus tightening until the single bolt fills the frame, every thread sharp, the hand trembling very slightly. The man behind the counter lifts his fingers from the counter, as if to speak, then lays them flat again. No faces ever enter the frame. Audio: strip-light hum only.
```

## 11. AI_CLIP_17_STORE_POV · 23 s · shots #112–113
STILL:
```text
Photorealistic film still, sharp, no readable text. Point of view from behind the counter of a small aircraft parts store at four in the morning, around 1990, harsh slightly green strip light. Directly across the counter a man in oil-marked blue work overalls, seen only from the chest down, holds his open, grimy palm out toward the camera with exactly one small countersunk steel bolt in the centre of it. Behind him, out of focus, a tall cabinet of small metal drawers. Shallow depth of field on the palm.
```
VIDEO (then Extend twice with "continue, the hand slowly closes around the bolt and lowers out of frame"):
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. Continue this exact scene. The man waits, palm out. An extremely slow push toward the bolt, barely moving, with the faint sway of someone standing and breathing. His fingers shift slightly; the bolt rocks in his palm and catches the light. Nothing else happens. No face ever enters the frame. Audio: strip-light hum only.
```

## 12. AI_CLIP_16_LANDING · 10 s · shot #95, Rewind
STILL:
```text
Photorealistic telephoto photograph, sharp, no text. Hazy summer morning at a small English airport, a short runway with grass either side. From 600 metres to the side: a full-size 1960s British jet airliner, 32 metres long, a 100-seat aircraft with a long row of more than twenty cabin windows, two engines on the rear fuselage and a high T-tail, plain white and bare metal with no markings, a few metres above the runway, nose high, wheels down, about to touch. The cockpit is too distant to show any detail. Heat shimmer, compressed perspective.
```
Accept the still if: a full-size airliner with many windows, no markings, no cockpit detail.

VIDEO:
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. Continue this exact shot on a long telephoto lens, panning with the aircraft. It touches down hard: a burst of blue tyre smoke, the nose drops, the engines bellow in reverse thrust, dust and spray tear off the runway. The camera tracks it, shaking slightly, heat shimmer rippling the image, as it slows hard and comes to a stop on the runway. No fire, no damage. The cockpit stays too distant for detail. Audio: jet roar in reverse thrust only.
```

## 13. AI_CLIP_13_NOSE_PLATFORM · 10 s · shot #60
STILL:
```text
Photorealistic film still, sharp, no text. Inside an aircraft hangar at night around 1990, cold white strip lights. Seen from behind and below: the nose of a full-size 1960s jet airliner fills the frame, its cockpit windscreens four metres above the floor. An engineer in blue overalls, small against the nose, stands on a wheeled metal work platform set too far to one side. He leans out past the platform's safety rail and stretches across the curved nose to a row of small countersunk bolts around a new cockpit windscreen. His right hand holds a screwdriver to a bolt; his left hand steadies its tip. His head is turned to the glass, away from the camera; no face.
```
Accept the still if: he is small against the nose, leaning past the rail, face hidden.

VIDEO:
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. Continue this exact scene. A slow rising push in from below toward the engineer's outstretched arms. He strains at full reach, turns the screwdriver with his right hand while his left steadies the tip, shifts his feet on the platform, and leans out further past the rail. The platform sways slightly under him. Strip lights reflect and slide across the new glass. His face is never visible. Audio: hangar hum and the click of the screwdriver.
```

## Text-to-video is enough for these (no people problems). Camera moves are written in.

## 14. AI_CLIP_04_MIST · 11 s · shot #29
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. The cabin of a single-aisle jet airliner around 1990, patterned cloth seats, seen from the front galley looking back down the aisle. About eighty passengers are seen only as the backs of heads above the seat backs. A meal trolley stands in the aisle. One calm second, the camera creeping forward. Then, with a violent jolt that throws the camera, the entire cabin fills with dense white mist in a single instant; napkins, papers and plastic cups are ripped forward past the lens; the galley curtain snaps flat; the trolley jumps; heads duck. The camera staggers back and the mist thins in fast streaks. No faces, no logos, no readable text. Audio: one deep bang, then rushing air.
```

## 15. AI_CLIP_09_HANGAR_NIGHT · 14 s · shot #42
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. Three in the morning on a dry concrete airport apron around 1990, orange sodium floodlights, deep black sky. A slow, low gliding move across the empty apron toward a very large aircraft maintenance hangar whose doors stand partly open. Inside, under cold white strip lights, the nose of a full-size 1960s jet airliner, plain white and bare metal, towers over a wheeled work platform. The camera passes through the gap in the doors as the white light takes over from the orange. Long hard shadows, moths in the floodlight beams. Deserted. No signs, no logos. Audio: distant generator hum only.
```

## 16. AI_CLIP_11_PIER_CAROUSEL · 11 s · shot #56
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. A small unmanned parts store under an airport building at night around 1990: one weak yellow lamp, rows of small metal drawers, their paper labels faded, curling and too worn to read. The camera tracks slowly sideways along the drawers. A man's shadow slides across them. A hand in a blue overall sleeve moves along the row, stops, and pulls one drawer open; small steel bolts shift inside. The camera pushes in on the open drawer as the focus slips and the labels dissolve into blur. Dust in the lamplight. No faces. Audio: silence and the scrape of the drawer.
```

## 17. AI_CLIP_12_BOLTS_FINGERS · 8 s · shot #57
```text
Photorealistic cinematic macro footage, full frame, no border, no text. Dim yellow light. Two small steel countersunk bolts, each about two centimetres long, held side by side between a man's grimy forefinger and thumb, while his other forefinger and thumb slowly roll them against each other. To the eye they look identical. A slow arc around the bolts, extreme shallow depth of field, focus sliding from one bolt to the other, every thread and fingerprint ridge sharp, dust drifting through the light. Only fingers and bolts in frame. Audio: near silence.
```

## 18. AI_CLIP_14_NEXT_NIGHT · 12 s · shot #67
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. An aircraft hangar at night around 1990, cold strip light. On a steel workbench, a clean cloth with a neat row of small countersunk steel bolts, a screwdriver beside them. A slow push in along the row. A hand in a blue overall sleeve enters, picks up one bolt, turns it slowly in the light, stops, holds it completely still for two seconds, and sets it back in the row. Focus follows the bolt. Only the hand and the bench in frame. Audio: hangar hum only.
```

## 19. AI_CLIP_T1_FIRE_CREW (trial) · 7 s · shot #97
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. Long telephoto lens, wide and distant, hazy morning: a full-size 1960s jet airliner, plain white and bare metal, stopped on a runway. Red 1980s fire engines and a small white ambulance by its nose with blue lights turning; tiny firefighters in yellow helmets on a raised platform at the cockpit; far along the fuselage, passengers walk down airstairs. Everyone small and indistinct. Slow push in, heat shimmer. Audio: distant engines winding down.
```

## 20. AI_CLIP_T2_FIELD (trial) · 5 s · shot #100
```text
Photorealistic cinematic live-action footage, full frame, no border, no text. A thick curved aircraft cockpit windscreen panel, about one metre across, lying flat and unbroken in long summer grass at the edge of an English field on a bright day; a few small bolts still in the metal edge of its frame; the glass reflects moving cloud. A slow, low push in through the grass. Insects, wind. Deserted. Audio: birdsong and wind.
```
