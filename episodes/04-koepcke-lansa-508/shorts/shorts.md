# Shorts from episode 04: LANSA 508 (Juliane Koepcke) (8 Dec 2026)

Five English Shorts, 1080×1920, all under 60 s. They are rebuilt shot by shot from the episode's edit list
(`../edit/edl.json`), not cropped from the master. Each opens or closes on one NEW context line, recorded in the
episode's synthetic narrator voice (VoxCPM2 from the Kokoro bm_daniel reference; not a clone of anyone) and laid over
the music-and-effects bed. Everything else is the final English mix (v6). English only for Ep04 (creator, 8 Dec).
Why it is done this way: `../publish/SHORTS_RESEARCH.md` §4. Posting schedule: `../publish/PUBLISHING_GUIDE.md` §8.

- Edit only `shorts_spec.json`. Then run `python build_shorts.py` (writes `timelines/` and the audio in
  `sound/bulk/mix/shorts/`), then `node scripts/render-ep04-shorts.mjs render <episode>/visuals/renders/shorts`
  from `remotion/`.
- New lines: `voice/lines_shorts.txt`. Picked takes: `voice/picks/` (gitignored wav).
- Renders: `visuals/renders/shorts/Ep04-Short-*.mp4` (gitignored).
- No AI face of Juliane anywhere. Every AI shot carries the "Reconstruction" chip. Permission-pending photos (Panguana
  M20–M23, Wings of Hope M24–M25) are kept out of all five Shorts, so a "no" from either never touches a Short.

| Post | # | Title (≤ 60 chars) | Pinned bar (top) | Opens on | Length |
| --- | --- | --- | --- | --- | --- |
| Day 2, Wed 9 Dec | ① Fall | She Fell 3 km Out of the Sky. Then She Woke Up. | "She fell 3 km. Then she woke up." | the seat row falling, from the episode's cold open | 55.9 s |
| Day 4, Fri 11 Dec | ④ Boat | Day 10 Alone in the Amazon. Would You Take the Boat? | "Would you take the boat?" + Poll | new line: "About ten days after a plane crash…" over the flooded river | 51.0 s |
| Day 6, Sun 13 Dec | ② Water | Alone in the Amazon at 17: Stay at the Wreck or Walk? | "Alone after a plane crash. Stay or walk?" | new line: "Christmas Day, 1971…" over tree crowns, then the seat row in the forest | 52.1 s |
| Day 8, Tue 15 Dec | ③ Bird | Lost in the Amazon at 17: Follow the Water or the Bird? | "Follow the water, or follow the bird?" | new line: "She is seventeen…" over the sandal stepping into water | 54.6 s |
| Day 10, Thu 17 Dec | ⑤ Voices | 10 Days Alone in the Amazon. Then She Heard Voices. | "Days alone in the forest. Then, voices." | new line: "For ten days, a girl of seventeen…" over her sitting alone in the shelter (from behind), then the rain on the thatch | 57.3 s |

Creator review, 9 Dec (v3): ① no third canopy-fall clip (the cabin storm instead), the black "Everything went dark"
trimmed and given a rising rumble, a low hit and a heartbeat (`fx` in the spec); ② grey-sky opener shortened, the
canopy section loses "And her mother may still be here, somewhere.", the stream diagrams reframed; ④ the silence after
"someone else." cut; ⑤ opens on the shelter AI clip, the silent hold on the men arriving shortened. All five: captions
moved low (box bottom y 1490). Then: ① gets the "Imagine opening your eyes under a row of empty seats" line (her
quote "upside down beneath the triple seat" dropped for it), 55.9 s; ⑤ gets "how would you have felt, hearing a human
voice?" over the empty night shelter, 57.3 s. Captions and map/diagram bands lifted above them. Skip-risk rule: no silent hold over ~1.5 s
unless the picture changes in it.

Each Short ends the same way. The pinned bar turns amber and reads "Full story: tap the video link ↓" for the last
~2.5 s, then the last image dissolves into frame 1 so the Short loops.

## The five new lines (approved in chat, 8 Dec)
```
n1z  The fall made her famous. The eleven days after it are the real story.          (end of ①)
n2a  Christmas Day, 1971. A girl of seventeen wakes up alone in the Amazon, after a plane crash.   (start of ②)
n3a  She is seventeen, and she has been alone in the Amazon for days, since a plane crash.       (start of ③)
n4a  About ten days after a plane crash, a girl of seventeen is still alone in the Amazon, following a river. (start of ④)
n5a  For ten days, a girl of seventeen has survived alone in the Amazon, after a plane crash.     (start of ⑤)
```

## Settings for every Short (YouTube Studio)
- **Related video:** the long episode "At 17, She Fell 3 km Into the Amazon. The Hard Part Came Next". It is the only
  tappable link in a Short. Check that it shows on a phone after publishing.
- **Altered or synthetic content: Yes** (AI narration voice, AI reconstructions).
- Audience: not made for kids. Category: Entertainment (playbook §7, decided 5 Nov). Comments on. Don't add a link to the comments (it isn't
  clickable).
- **④ only:** add the **Poll sticker** "Would you take the boat?" with options "Take it" / "Leave it" on the last
  ~4 s (from the "Would you take it?" beat to the end).
- Leave Shorts remixing on (default).

## Copy-paste texts

### ① Fall
Cover: frame at 0:08 (her seat row falling through the storm, hair over her face; caption "still belted to her"). File: `visuals/renders/shorts/covers/`.

Title
```
She Fell 3 km Out of the Sky. Then She Woke Up.
```
Description
```
Christmas Eve, 1971. Lightning breaks up LANSA Flight 508 over the Peruvian Amazon. Juliane Koepcke, 17, falls about 3 km still strapped to her seat row, and wakes up alone on the forest floor.
The fall made her famous. The eleven days after it are the real story. Full documentary: tap the video link above.
Narration is an AI voice. Scenes marked "Reconstruction" are AI-made reconstructions, not footage of the real people.
#JulianeKoepcke #LANSA508 #Amazon #SurvivalStory #Shorts
```
Pinned comment
```
She was the only one of 92 people on board to come home. What would you do first if you woke up alone in the rainforest?
```

### ② Water
Cover: frame at 0:04.5 (the empty seat row in the forest; caption "A girl of seventeen"). File: `visuals/renders/shorts/covers/`.

Title
```
Alone in the Amazon at 17: Stay at the Wreck or Walk?
```
Description
```
Christmas Day, 1971. Juliane Koepcke, 17, the only survivor of LANSA Flight 508, is alone in the Amazon. Search planes are overhead, but nobody can see her through the canopy. Her father had taught her one rule for being lost in the forest.
Full documentary: tap the video link above.
Narration is an AI voice. Scenes marked "Reconstruction" are AI-made reconstructions, not footage of the real people.
#JulianeKoepcke #LANSA508 #Amazon #SurvivalStory #Shorts
```
Pinned comment
```
Stay at the wreck and wait to be found, or walk? What would you have done?
```

### ③ Bird
Cover: frame at 0:15.8 (the hoatzin on its branch, bright sky; caption "Hoatzins."). File: `visuals/renders/shorts/covers/`.

Title
```
Lost in the Amazon at 17: Follow the Water or the Bird?
```
Description
```
Juliane Koepcke, 17, has been alone in the Amazon for days after LANSA Flight 508 broke up over Peru. She has no glasses, and the search planes have stopped. Then she hears a bird call her mother had taught her.
Full documentary: tap the video link above.
Narration is an AI voice. Scenes marked "Reconstruction" are AI-made reconstructions, not footage of the real people.
Photos: Hoatzin, Charles J. Sharp, CC BY-SA 4.0; Río Llullapichis in flood, Schönitzer, CC BY-SA 3.0; both via Wikimedia Commons. Footage: Pexels.
#JulianeKoepcke #Hoatzin #Amazon #SurvivalStory #Shorts
```
Pinned comment
```
Her father's rule said stay with the water. The bird pulled her away from it. Which would you have trusted?
```

### ④ Boat
Cover: frame at 0:28 (the boat, fuel can and shelter on the bank; caption "There is a boat."). File: `visuals/renders/shorts/covers/`.

Title
```
Day 10 Alone in the Amazon. Would You Take the Boat?
```
Description
```
About ten days after LANSA Flight 508 broke up over Peru, Juliane Koepcke, 17, reaches a shelter on the river. There is a boat with an outboard motor. Her arm is infected and she can hardly stand. But the boat belongs to someone else.
What she decided, and why: full documentary, tap the video link above.
Narration is an AI voice. Scenes marked "Reconstruction" are AI-made reconstructions, not footage of the real people.
Photo: the Pachitea river c. 1912, Lira y Gil collection (PUCP), CC BY-SA 4.0, via Wikimedia Commons. Footage: Pexels.
#JulianeKoepcke #LANSA508 #Amazon #SurvivalStory #Shorts
```
Pinned comment
```
Take it or leave it? Vote in the poll, then tell us why. Her answer is in the full documentary.
```

### ⑤ Voices
Cover: frame at 0:02.5 (she sits alone in the shelter, from behind, rain on the river; caption "a girl of seventeen"). File: `visuals/renders/shorts/covers/`.

Title
```
10 Days Alone in the Amazon. Then She Heard Voices.
```
Description
```
For ten days Juliane Koepcke, 17, the only survivor of LANSA Flight 508, has survived alone in the Peruvian Amazon. She is waiting in a shelter on the river when she hears voices. To her, they sounded like angels.
Full documentary: tap the video link above.
Narration is an AI voice. Scenes marked "Reconstruction" are AI-made reconstructions, not footage of the real people.
#JulianeKoepcke #LANSA508 #Amazon #SurvivalStory #Shorts
```
Pinned comment
```
In memory of the 91 people who died on LANSA Flight 508. She went back to the forest as a scientist. Did you know her story before today?
```

## Facebook Reels and Instagram Reels (same files, posted the same day)
Caption (change the first line per Short; use the title):
```
<title of the Short>
Full story: Decision Altitude on YouTube (link in comments / link in bio). Narration is an AI voice; scenes marked "Reconstruction" are AI-made.
#JulianeKoepcke #Amazon #SurvivalStory #TrueStory
```
On Facebook, post the long-video link as the first comment. On Instagram, keep the link in the bio and tick
"AI info" if Instagram asks. The end bar says "tap the video link ↓", which only works on YouTube; that's acceptable
for the FB/IG uploads, because the caption carries the link.
