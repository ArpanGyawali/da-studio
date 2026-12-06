# Ep04 AI clip review (6 Dec 2026)

Checked all 19 files frame by frame against `prompts.md` (its "Reject if" column and the house rules: no faces, no
real people recognisable, Juliane only as one foot + one sandal, period 1971, no text/logos). All are 1920x1080 24 fps
except SANDAL_STEP (1280x720, not upscaled). Every file has audio: ignore it, as planned.

## Verdicts

| Clip | Length | Verdict | Notes / in-points |
| --- | --- | --- | --- |
| CANOPY_FALL | 10.0 | **Use** | storm fall, lightning, ends rushing into canopy |
| CABIN_STORM | 12.0 | **Use, skip ~3.5–6.5 s** | back-of-head silhouettes of passengers appear mid-clip ("any head" = reject). 0–3.5 s for s19, ~6.5 s on (window, propeller, lightning) for s21–s22 |
| SEAT_ROW_FOREST | 10.0 | **Use (minor)** | nothing under the seats; seats are upright, the line f07 says "upside down". Regenerate only if it bothers you |
| TRICKLE | 12.0 | **Use** | |
| CREEK_WALK | 7.9 | **Use** | no feet in frame |
| SANDAL_STEP | 10.0 | **Regenerate** | two sandals and both legs to the knee. The script says "She has only one sandal": factual error, and above mid-calf |
| SANDAL_STOP | 7.9 | **Regenerate** | same: two sandals, legs to the knee. (The stop itself works) |
| PLANE_CANOPY | 7.9 | **Use** | slow to ~0.8x for the HOLD 2 |
| THICKET | 7.9 | **Use 0–6 s only** | after ~6 s it opens into a sunny grass meadow with lens flares (wrong: the cut to RIVER_OPEN must come first) |
| RIVER_OPEN | 7.9 | **Use** | strong |
| RIVER_DRIFT | 7.9 | **Use** | lens drops, debris; no figures |
| BOAT_BANK1 / 2 | 12.0 | **Use one (2 preferred)** | same boat as the still, metal can, no figures. Focus pull is done in the edit |
| BOAT_CLOSE | 7.9 | **Regenerate** (or retouch) | garbled brand text on the motor cowling ("196.. SEA.."), and this frame is frozen twice (r03, e06) |
| SHELTER_A | 7.9 | **Use** | motor on the floor -> pans to a metal fuel can: lands on "And fuel." |
| SHELTER_B | 7.9 | **Use** | firelight, rain, boat, no figure |
| MEN_ARRIVE | 12.0 | **Use** | three silhouettes, no faces; they appear at ~2 s, so start the clip on w04, not w03 |
| MEN_BOARD | 7.9 | **Use 0–3.5 s only** | after that the plane turns and the pilot's face shows in the window (the pilot is a real person) |
| MEN_UNDER_ROOF (optional) | 12.0 | **Blur heavily, or regenerate, or drop** | the three men are sharp and two faces are readable in the firelight (real people). The prompt wanted "deeply out of focus": a strong blur in the edit gets there |

## Prompts for the regenerations

**SANDAL_STEP** (Omni Flash 1.2, 16:9, 8 s, upscale to 1080p):
"Full-frame documentary footage, no border, no on-screen text. Extreme close-up at ground level on ONE foot only,
filling the frame, the frame cut just above the ankle: a mud-streaked bare foot in a single plain white 1970s sandal
reaches forward and taps the wet rainforest ground ahead, testing it, taps again, then steps down into shallow brown
creek water. Only this one foot is ever in frame; no second foot, no leg above the ankle. Leaf litter and thorny
roots. Thin light, very shallow depth of field, highly realistic, uneasy"

**SANDAL_STOP** (8–10 s):
"Full-frame documentary footage, no border, no on-screen text. Extreme close-up at water level on ONE foot only,
filling the frame, the frame cut just above the ankle: a scratched, mud-caked foot in a single dirty white 1970s sandal
wades forward through murky brown creek water, step after slow step, then stops dead and stays completely still, as if
listening. Rings of ripples spread from the ankle and settle; leaves drift past. Only this one foot is ever in frame;
no second foot, no leg above the ankle. Dim green light, very shallow depth of field, highly realistic, tense silence"

Reject: a second foot or sandal, anything above the ankle, blood.

**BOAT_CLOSE** (Frames to Video from the fixed boat still, 8 s):
"Full-frame documentary footage, no border, no on-screen text. Close and low in heavy rain: the wet, worn wooden stern
of the long river boat and its old outboard motor tilted up over it; the motor cover is plain, rusted and chipped,
completely blank with no letters, numbers, badge or logo of any kind. Rain bounces off the metal and runs down in
streams, fast brown water churns behind, the forest edge black. Dusk. Deserted. Slow push in, shallow depth of field,
highly realistic"

Reject: any letters or logo on the motor. Fallback: keep the current take and retouch the one frozen frame in Gemini
("remove all text from the motor cover, change nothing else"), blur the cowling for the moving part.
