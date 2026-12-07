# Ep04 AI clip review (6 Dec 2026)

Checked all 19 files frame by frame against `prompts.md` (its "Reject if" column and the house rules: no faces, no
real people recognisable, Juliane only as one foot + one sandal, period 1971, no text/logos). All are 1920x1080 24 fps
except SANDAL_STEP (1280x720, not upscaled). Every file has audio: ignore it, as planned.

## Verdicts

| Clip | Length | Verdict | Notes / in-points |
| --- | --- | --- | --- |
| CANOPY_FALL | 10.0 | **Use** | storm fall, lightning, ends rushing into canopy |
| CABIN_STORM | 12.0 | **Use, whole clip** | distant back-of-head silhouettes of passengers mid-clip: creator, 7 Dec: fine (unrecognisable, no faces), no need to skip. 0–3.5 s for s19, the rest for s21–s22 |
| SEAT_ROW_FOREST | 10.0 | **Use (minor)** | nothing under the seats; seats are upright, the line f07 says "upside down". Regenerate only if it bothers you |
| TRICKLE | 12.0 | **Use** | |
| CREEK_WALK | 7.9 | **Use** | no feet in frame |
| SANDAL_STEP | 7.9 | **Use v2 with a punch-in crop** (v2, 7 Dec, from Still A) | same sandal as SANDAL_STOP. The model still added a second foot in a sandal at the right edge from ~1 s: crop to ~1200x675 at x 300, y 200 (1.6x) and let the crop follow the front foot as it steps right; check the end for a strap sliver. If the crop looks too soft, redo with the v3 trick below. v1 in `_old_takes/` |
| SANDAL_STOP | 7.9 | **Use v3** (7 Dec, from Still B with the bare back foot) | the back foot is bare in every frame; same sandal as SANDAL_STEP (white, one toe strap, buckle). The front foot lifts and plants once (~1.2–2.2 s), then stands still to the end while ripples settle and a leaf drifts past. Used from 0 s at #69, so the stop lands on "She stops." v1 and v2 in `_old_takes/` (v2: a second foot in a sandal) |
| PLANE_CANOPY | 7.9 | **Use** | slow to ~0.8x for the HOLD 2 |
| THICKET | 7.9 | **Use 0–6 s only** | after ~6 s it opens into a sunny grass meadow with lens flares (wrong: the cut to RIVER_OPEN must come first) |
| RIVER_OPEN | 7.9 | **Use** | strong |
| RIVER_DRIFT | 7.9 | **Use** | lens drops, debris; no figures |
| BOAT_BANK1 / 2 | 12.0 | **Use one (2 preferred)** | same boat as the still, metal can, no figures. Focus pull is done in the edit |
| BOAT_CLOSE | 7.9 | **Use v2** (7 Dec) | same boat, shelter visible top left. Small brand-like lettering on the cowling stays: creator, 7 Dec: fine. v1 in `_old_takes/` |
| SHELTER_A | 7.9 | **Use** | motor on the floor -> pans to a metal fuel can: lands on "And fuel." |
| SHELTER_B | 7.9 | **Use** | firelight, rain, boat, no figure |
| MEN_ARRIVE | 12.0 | **Use** | three silhouettes, no faces; they appear at ~2 s, so start the clip on w04, not w03 |
| MEN_BOARD | 7.9 | **Use 0–3.5 s only** | after that the plane turns and the pilot's face shows in the window (the pilot is a real person) |
| MEN_UNDER_ROOF (optional) | 12.0 | **Use as is** (creator, 7 Dec: the AI faces are not recognisable real people, no blur). Was: blur heavily, or regenerate, or drop | the three men are sharp and two faces are readable in the firelight (real people). The prompt wanted "deeply out of focus": a strong blur in the edit gets there |

## Prompts for the regenerations

**Same sandal in both clips (creator, 7 Dec):** make one sandal still first, then use it as the start frame for both
clips (Frames to Video), exactly like the boat scene.

1. **Still A, the master** (Gemini / Nano Banana Pro, 16:9):
   "Photorealistic documentary photograph, 16:9, no text. Extreme close-up at ground level, side view, of ONE foot only,
   the frame cut just above the ankle: a slim young woman's bare, mud-streaked foot wearing a single plain white 1970s
   leather sandal with one thin strap across the toes, a thin ankle strap and a small metal buckle. The foot rests on wet
   rainforest leaf litter and thorny roots at the edge of a shallow brown creek. No second foot, no leg above the ankle,
   no blood. Thin grey-green light, very shallow depth of field, highly realistic."
   Check: one foot only, one sandal, nothing above the ankle. Keep this file: it defines the sandal.
2. **Still B, the same sandal days later** (open Still A in Gemini and ask for an edit, not a new image):
   "Edit this image. Keep the exact same sandal (same straps, buckle and shape) and the same framing. Now the foot stands
   in shallow murky brown creek water up to the ankle, a few days later: the sandal dirtier and stained, the foot more
   scratched and mud-caked, dim green light. Still one foot only, nothing above the ankle, no blood, no text."
3. **SANDAL_STEP** = Frames to Video, start frame **Still A**, Omni Flash 1.2, 16:9, 8 s:
   "Full-frame documentary footage, no border, no on-screen text. Continue from this image: the foot in the white sandal
   lifts, reaches forward and taps the wet ground ahead, testing it, taps again, then steps down into the shallow brown
   creek water. Only this one foot is ever in frame; no second foot, no leg above the ankle. Handheld, very shallow
   depth of field, highly realistic, uneasy"
4. **SANDAL_STOP** = Frames to Video, start frame **Still B**, 10 s:
   "Full-frame documentary footage, no border, no on-screen text. Continue from this image: the foot in the dirty white
   sandal wades forward through the murky creek water, step after slow step, then stops dead at about four seconds and
   stays completely still, as if listening. Rings of ripples spread from the ankle and settle; leaves drift past. Only
   this one foot is ever in frame; no second foot, no leg above the ankle. Very shallow depth of field, highly
   realistic, tense silence"

Reject: a second foot or sandal; anything above the ankle; the sandal changing shape or colour during the clip; blood.

**SANDAL_STOP v3 (7 Dec): give the model the second foot, but bare.** v2 showed the model keeps adding a second
foot, so ask for it and make it bare (true to the story: she had one sandal). Frames to Video, start frame Still B, 10 s:
"Full-frame documentary footage, no border, no on-screen text. Continue from this image: the foot in the dirty white
sandal wades forward through the murky creek water, step after slow step, then stops dead at about four seconds and
stays completely still, as if listening. Her other foot is BARE, with no sandal, mud-caked, and stays behind, out of
focus. Rings of ripples spread from the ankle and settle; leaves drift past. Frame cut just above the ankles. Very
shallow depth of field, highly realistic, tense silence"
Reject: a sandal on the second foot; the sandal changing; anything above mid-calf; blood.

**BOAT_CLOSE** (Frames to Video from the fixed boat still, 8 s):
"Full-frame documentary footage, no border, no on-screen text. Close and low in heavy rain: the wet, worn wooden stern
of the long river boat and its old outboard motor tilted up over it; the motor cover is plain, rusted and chipped,
completely blank with no letters, numbers, badge or logo of any kind. Rain bounces off the metal and runs down in
streams, fast brown water churns behind, the forest edge black. Dusk. Deserted. Slow push in, shallow depth of field,
highly realistic"

Reject: any letters or logo on the motor. Fallback: keep the current take and retouch the one frozen frame in Gemini
("remove all text from the motor cover, change nothing else"), blur the cowling for the moving part.
