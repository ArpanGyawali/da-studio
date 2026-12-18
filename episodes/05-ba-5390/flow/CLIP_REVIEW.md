# Episode 05 (BA 5390): AI clip review and cut list

Reviewed 18 Dec 2026. All 20 clips in `flow/` were sampled every 0.5 s, and every 0.12–0.3 s around anything
suspicious, then looked at frame by frame as contact sheets. Stills in `flow/stills/` were looked at too.

**Result:** 8 clips are clean as delivered, 11 are usable only with a trim or crop, 1 is unusable.
Two clips (02 and 06) do not show what they were made for; what is usable in them serves a different shot.

**Cut masters:** `flow/cut/<CLIP_ID>_a.mp4` (and `_b`). libx264 crf 14, yuv420p, 24 fps, source resolution, no audio,
100 % speed. They are git-ignored (`episodes/*/flow/**/*.mp4`). To rebuild them: `python -I flow/cut/make_cuts.py`
(reads `flow/cut/cuts.json`). Every cut was re-sampled after encoding and checked again; the defects listed as
removed are gone in the sampled frames.

**How to read the tables:** times are seconds in the source file. Crop is x, y, w, h in source pixels, scaled back to
the source size. Speed is a suggestion for the edit; nothing was slowed in the masters. Score is 1 to 5.

**Not checked:** motion between sampled frames (flicker, judder, texture crawl) and audio. Play every cut once at
full speed before locking it. A motion-interpolated half-speed test of clip 16 smeared the cabin windows, so no
interpolated versions were made: do not slow any cut below about 60 % without checking it.

---

## The five strongest moments (anchor the cold open on these)

1. **`07_ANKLES_b`, whole cut (source 4.3–10.0).** Two hands locked on two ankles, two shoes, cloth and paper moving,
   nothing wrong in any frame. The best shot in the episode. Use it for #7–8 and hold it.
2. **`01_CAPTAIN_ROOF_a`, 2.8–8.0.** The air-to-air push-in to the man across the cockpit roof. No face at any
   point. The single image nobody else has.
3. **`04_MIST_a`, 1.0–3.0.** The cabin goes white in two frames, paper and cups fly, heads duck. The sting.
4. **`15_KICK_a`, 2.7–4.4.** Both feet jerk, the hands are thrown and clamp down. Clean before and after.
5. **`05_SEAT_EMPTY_a`, whole cut (source 4.4–8.0).** Empty left seat, straps whipping, mist streaming out through
   the open frame, the co-pilot's hand on the column.

Close behind: `07_ANKLES_a` (the wide side view of the hold), `12_BOLTS_FINGERS_a` (the macro, flawless),
`08_SIDE_WINDOW_a` (the shirt against the side window), `18_RUNWAY_FRAME_a` (empty seat and the runway).

---

## Clip by clip

| Clip | Source | Use (in–out) | Crop | Speed | Score | Serves |
|---|---|---|---|---|---|---|
| 01 CAPTAIN_ROOF | 8.0 s, 1920×1080 | `_a` 0.0–8.0 | none | 100 % | 4 | #3 (0.0–2.5), #5 (2.8–5.3), #32 (2.0–8.0) |
| 02 CAPTAIN_INSIDE | 8.0 s, 1920×1080 | `_a` 1.9–8.0, **mirrored** | none | 100 % | 3 as a stand-in, 0 for its own shot | #4 only (see notes). Not #6, not #36 |
| 03 HARNESS | 10.0 s, 1280×720 | `_a` 0.0–10.0 | 0, 62, 1056, 594 | 100 % | 4 | #21 |
| 04 MIST | 11.0 s, 1920×1080 | `_a` 0.0–11.0 | none | 100 % | 4 | #29 |
| 05 SEAT_EMPTY | 8.0 s, 1920×1080 | `_a` 4.4–8.0 · `_b` 0.9–8.0 | none | 90 % / 100 % | 4 | `_a` #31 · `_b` #1–2 (darkened behind the card) |
| 06 THROTTLES | 14.0 s, 1920×1080 | `_a` 8.9–14.0 · `_b` 5.45–7.0 | `_b` 384, 60, 1536, 864 | 100 % / 80 % | `_a` 3 · `_b` 2 | `_a` #37 end (the mask) · `_b` #37, conditional. Not #4 |
| 07 ANKLES | 10.0 s, 1920×1080 | `_a` 0.0–2.2 · `_b` 4.3–10.0 | `_a` 71, 80, 1778, 1000 | 80 % / 100 % | `_a` 4 · `_b` 5 | `_a` #6 stand-in, #83 · `_b` #7–8, #84c |
| 08 SIDE_WINDOW | 10.0 s, 1280×720 | `_a` 4.0–6.9 | none | 70 % | 3.5 | #39 |
| 09 HANGAR_NIGHT | 14.0 s, 1920×1080 | `_a` 0.0–5.7 | none | 75 % | 3.5 | #42 |
| 10 STORE_COUNTER | 10.0 s, 1920×1080 | `_a` 0.0–6.8 | none | 100 % | 4 | #51, #104b (0.0–2.5), Rewind |
| 11 PIER_CAROUSEL | 9.0 s, 1920×1080 | `_a` 0.0–6.9 | none | 100 % | 4 | #56 |
| 12 BOLTS_FINGERS | 10.0 s, 1280×720 | `_a` 0.0–10.0 | none | 100 % | 5 | #57; close-up for #51 if needed |
| 13 NOSE_PLATFORM | 10.0 s, 1920×1080 | `_a` 0.0–1.6 · `_b` 6.4–8.1 | `_b` 115, 130, 1689, 950 | 70 % / 60 % | `_a` 2.5 · `_b` 4 | #60 |
| 14 NEXT_NIGHT | 12.0 s, 1280×720 | `_a` 0.0–12.0 | none | 100 % | 4 | #67 (use 1.5–11.5) |
| 15 KICK | 9.0 s, 1280×720 | `_a` 0.0–9.0 | none | 100 % | 4.5 | #89 |
| 16 LANDING | 10.0 s, 1920×1080 | `_a` 0.0–2.3 | none | 60 % at most | 3 | #95 (part), Rewind |
| 17 STORE_POV | 10.0 s, 1920×1080 | `_a` 0.0–10.0 | none | 67 % | 4.5 | #112. Nothing for #113 |
| 18 RUNWAY_FRAME | 8.0 s, 1920×1080 | `_a` 0.0–8.0 | none | 90 % | 4 | #94 |
| T1 FIRE_CREW | 7.0 s, 1920×1080 | **unusable** | – | – | 1 | #97 → RG_SIDECUT state 3 |
| T2 FIELD | 5.0 s, 1920×1080 | `_a` 0.0–5.0 | none | 100 % | 4 | #100 (3 s) |

### Defects seen, with times

**01 CAPTAIN_ROOF.** No face (he is seen from behind and above throughout). Scale is right. Things to know: he lies
chest-down with his head up and both arms stretched toward the tail, wearing a watch, so he reads as a man holding
on, not a limp man on his back as `shots.md` describes; no hands reach out of the window toward him (#5 describes
them); from 4.2 s a pale blue shape of a person shows behind the centre windscreen (reads as the co-pilot, no
features). None of these needs a cut. "Reconstruction" tag on every use.

**02 CAPTAIN_INSIDE.** This is not the bear hug. It shows one pilot in the left seat flying, tie and papers
blowing, every window glazed. 0.0–1.9: his head turns and a cheek and ear show; cut. As delivered it would say the
captain is still in his seat. **Mirrored**, it is the co-pilot in the right seat, centre console on his left, tie and
papers streaming toward the captain's side, and it can stand in for #4 ("He is alone at the controls"). The glass
question does not arise: an open frame and clean glass look the same here. Use it only for #4.

**03 HARNESS.** A dark spinning smudge like a propeller flickers in the right-hand window (about 1.0, 2.7, 3.5,
5.5, 7.0). The crop removes the right 17.5 % and it is gone. From 6.5 the released straps hang down the back of the
seat like rucksack straps; acceptable. Four gold bars, no face, five fingers.

**04 MIST.** Clean. Backs of heads only, no readable signs. The cabin is wider and more modern than a 1990
One-Eleven; nobody will stop on it. From 8.0 the mist forms thin ribbon-like streaks; if it bothers, end at 8.0.

**05 SEAT_EMPTY.** 0.0–0.9: calm, no mist, cut. 1.4: a headset appears out of the mist and hangs in the air beside
the column until about 4.2, then lies on the console. `_a` starts after it has landed. `_b` keeps it, which is fine
under the darkened radio card. The open frame has a fringe of glass shards round its edge (the real windscreen came
out whole); the co-pilot wears a dark jacket here and a white shirt in every other clip.

**06 THROTTLES.** The first 5.2 s cannot be used: a second person in the left seat reaches a long white sleeve to
the throttles (the seat should be empty), the panel is a modern glass cockpit with colour screens, and at 5.2 two
hands merge on the levers. 5.45–7.0, cropped to the right, is one arm on the levers with the horizon tilted and
paper flying, but the colour screens are still in frame: use under 2 s, graded dark, or not at all. 7.2–8.9: a
second person's legs and hand at the left; cut. 8.9–14.0: the mask swinging in its holder, untouched, paper
streaming; clean (an arm in a white sleeve at the top edge from 11.0).

**07 ANKLES.** 0.0–1.2: the holder's chin shows at the top edge; the crop takes it off. 2.3–4.2: the legs change
from two to one to two and the grip changes; cut. 4.3–10.0: clean and almost still, the best footage we have. The
side windows carry a fringe of broken glass, as in 05.

**08 SIDE_WINDOW.** 0.0: a face in profile outside the glass; reject. 0.25–3.8: the head has gone and the body is
plainly headless; reject. 4.0–6.9: shirt, elbow and a whipping tie against scratched glass, two hands braced on the
frame, collar running out of the top of the frame; clean. 7.1–7.7 and 8.8: a hand-like shape forms behind the glass
under the tie; left out. The figure is sharper than the prompt asked for, but there is no face and no injury.

**09 HANGAR_NIGHT.** 0.0–5.7: the apron, the moths, the nose in the gap between the doors; clean. From 5.8 a
conventional tail shows, from 6.4 an engine under the wing (wrong aircraft), and from 7.0 a red roundel on the
fuselage; all cut.

**10 STORE_COUNTER.** 0.0–4.6: still and wide; clean. 4.6–6.8: the storeman lifts his hand and gestures; clean.
From about 7.5 the push-in shows the bolt is a **hex-head bolt, not a countersunk one**; in a film about which bolt
it was, that close-up must not be used. Screen text and the form on the clipboard are not readable. Chins at the top
edge, no faces.

**11 PIER_CAROUSEL.** Labels are scribble, not readable. Hand and sleeve are fine. From 7.0 the open drawer shows
**hex bolts, nuts and washers** in close-up; cut at 6.9. There is no focus slip inside the cut: add the blur on
"No reading glasses" in the edit. No moving shadow across the drawers.

**12 BOLTS_FINGERS.** Clean. Two countersunk bolts, one with a short plain shank, thumbs and fingers correct.

**13 NOSE_PLATFORM.** The engineer's face is in profile from the first frame and large from 3.3; full face at 8.5.
5.6–6.3 is a dissolve between two different shots. `_a` (0.0–1.6) is the wide, where the head is about 55 px high:
**darken or soften the head in the edit, or do not use it.** `_b` (6.4–8.1), cropped, has no head in frame and
shows exactly the action in the script: right hand on the screwdriver, left hand steadying the bit on a bolt in the
windscreen ring.

**14 NEXT_NIGHT.** Clean. Eight bolts at the start, eight at the end, five fingers. The grade is strongly teal.

**15 KICK.** Clean. The kick starts at 2.7 (the sheet asked for 3.0 or later); pad the front in the edit.

**16 LANDING.** 0.0–2.3: touchdown and first tyre smoke; right aircraft, no markings; clean. From 2.4 an orange
flame streak comes out of the engine. From 3.3 the wing swings round and the aircraft turns into a short stubby
jet seen from another side. Nothing after 2.3 can be used.

**17 STORE_POV.** Clean. A countersunk bolt, the right one. No face. There is no hand closing on the bolt.

**18 RUNWAY_FRAME.** Clean: left seat empty, straps blowing, no face. The runway does not grow (add a slow push
from 100 to 112 %). A sheet of paper on the panel top comes and goes (present 1.4–3.6, absent 4.3–6.5, back at 7.2).
The co-pilot has four bars.

**T1 FIRE_CREW.** Engines under the wings, a blue cheat line, a red marking on the tail, an ambulance in modern
yellow-and-green livery, an orange glow in one engine. Not usable, and no crop saves it.

**T2 FIELD.** Clean.

---

## Gaps: shots with no clean footage, and what to do

| Shot | Needs | Have | Do this |
|---|---|---|---|
| #4 "alone at the controls" | hand on throttles, empty seat | nothing from 06 | Use `02_CAPTAIN_INSIDE_a` (mirrored). Better: regenerate 06 from a still with an analogue panel and an empty left seat |
| #6 "holding on to him" | bear hug at the waist | nothing | Use `07_ANKLES_a` (the wide hold), then cut to `07_ANKLES_b` for #7–8 |
| #36 "grabbed him around the waist", 7 s | bear hug | nothing | **No footage.** QuoteCard over RG_SIDECUT, or regenerate 02 from its STILL prompt. Do not put the ankles under a line about the waist |
| #37 throttles and descent, 10 s | pull, horizon, mask | 5.1 s mask, 1.5 s conditional | RG_HUD descent for the first half, `06_THROTTLES_a` for "leaves the mask". Regenerate for a real pull |
| #39 side window, 6 s | 6 s | 2.9 s | 70 % gives 4.1 s; shorten the shot to match |
| #42 hangar, 12 s | 12 s | 5.7 s | 75 % gives 7.6 s; put the "exemplary" QuoteCard on a held last frame |
| #51 store, 11 s | wide, then push to the bolt | 6.8 s wide | Wide for the whole line; RG_SENTENCE carries the payoff. No bolt close-up from this clip |
| #60 nose, 8 s | 8 s | 1.6 s + 1.7 s | `_b` at 60 % (2.8 s), `_a` at 70 % with the head softened (2.3 s); cover the rest with a graphic of the platform position, or regenerate with the face turned away |
| #89 kick, 12 s | 12 s | 9.0 s | Open on the last 2–3 s of `07_ANKLES_b` (same framing), then cut in |
| #95 landing, 7 s | 7 s | 2.3 s | 60 % gives 3.8 s; cut to the HUD at `0 FT`, or regenerate (ask for no reverse-thrust flame) |
| #97 firefighters | trial | unusable | RG_SIDECUT state 3, as planned |
| #112, 15 s | 15 s | 10 s | 67 % with a slow digital push |
| #113 hand closes, 7 s | hand closes | nothing | Extend clip 17 in Flow ("the hand slowly closes around the bolt and lowers"), or hold the last frame and fade on the torque click |

Also missing but not needed: the hands reaching out of the window in #5, and the moving shadow in #56.

---

## Stills in `flow/stills/`

- `CLIP01_guide.jpg`, `CLIP01_plate.jpg`, `CLIP01_still.jpg`: the air-to-air aircraft, with a placement mark, empty,
  and with the small figure on the roof. `CLIP01_still.jpg` is a usable held still for #3.
- `Gemini_…3430549ecde3c2d7`: engineer on the platform at the nose, face in profile. Same problem as clip 13; not a
  fallback.
- `Gemini_…469c7885e6281789`: empty left seat, runway through the left window. Clean. **Thumbnail plate candidate**
  (empty seat) and a held still for #94.
- `Gemini_…7s7zyx7s7zyx7s7z`: close on two hands gripping two ankles. Clean, 2720 px. **Best thumbnail plate for
  "DON'T LET GO".**
- `Gemini_…993147e0a330df05`: the airliner just above the runway. Clean. Held still to lengthen #95.
- `Gemini_…9c51d1a96fde0450`: the palm and bolt from behind the counter. Clean. Held still for #113.
- `Gemini_…b5b62a49ffd35cf2`: the captain's back, hand at the harness buckle. Clean.
- `Gemini_…byjv6byjv6byjv6b`: wide side view, hands on ankles, paper in the air. Clean. Second thumbnail choice.
- `Gemini_…c275ce5df6cab02e`: side window with a **face in profile** outside. Reject.
- `Gemini_…ee6e0c1a7dec86e9`: store counter, two men chest to waist. Clean. Held still for #104b.
- `Gemini_…pkuysapkuysapkuy`: side view, legs going out through the open frame, held at the ankles. Clean and the
  clearest picture of the situation. Third thumbnail choice.
- `Vintage Cockpit Approach Over Countryside.png`: the runway shot with the legs drawn backwards. Reject.
- `Hands_grabbing_ankles_in_cockpit_33de4e08.gif`: 480×270, clasped hands and feet up on the panel. Reject.
- `Man_holding_ankles_in_cockpit_91bd6d35.gif`: 480×270, the side-view hold. Correct picture, too small to use.

No still shows the bear hug at the waist, so nothing here fills #6 or #36.
