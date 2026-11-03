# Thumbnails v2 (episode 01): variants, pairings, Shorts covers, Gemini prompts

> **Superseded by `thumbnails_v3.md` (3 Nov 2026).** The v2 files below are spares.

Renders: `renders/01-everest-1996/thumbs_v2/` (PNG, all under 2 MB) and `contact_sheet.png` (all variants plus
160×90 / 246×138 checks, and the Shorts crops). Source: `remotion/src/Thumbs/Thumbs.tsx` (Studio folder "Thumbnails-v2").
Frames: `publish/make_thumb_frames.py` → `remotion/public/episodes/01/thumbs/`.
Re-render one still: `cd remotion && npx remotion still src/index.ts Thumb2-01-watch ../renders/01-everest-1996/thumbs_v2/Thumb2-01-watch.png`.
Research behind the choices: `thumbnail_research.md`.

## Long video: Test & Compare, v2.1 (3 Nov 2026; upload these three)

Title for all three: **"He Made the Rule. Then He Broke It. | Everest 1996"**. No thumbnail repeats a title word (the "1 PM"/"2:10 PM" numbers are not in the title).

| Slot | File | Picture | Text | Why |
| --- | --- | --- | --- | --- |
| **A (lead)** | `Thumb2-04-climberTime.png` | `storm_climber.jpg`: a lone anonymous climber from behind on the summit ridge, under the exploding storm (AI-generated, Gemini, made for the channel) | **1 PM** in red at about 60 % of the "2:10" height, crossed by a narrow, slightly translucent red strike (the letters stay readable) / dominant amber **2:10 PM** | The contradiction in two numbers: the rule against the time he was still up there. It needs no English and reads at 160×90. The title says who broke it |
| B | `Thumb2-05-climberWait.png` | the same picture | **WAIT / FOR / HIM?** (red "HIM?") | The dilemma as a question: why he broke the rule |
| C | `Thumb2-03-night.png` | Anonymous climbers huddled in the night blizzard (Veo clip 45A) | **TOO / LATE** | The consequence |

- Text stays in the dark right third; it never covers the climber (at about x 440, y 550) or the summit plume.
- **One subtle graphic per thumbnail** (creator, 3 Nov): thin, partly translucent brand lines that never cover the climber, the plume or the text.
  - A: a red dashed **turnaround line** across the ridge just below the climber, with a tiny "TURNAROUND" label. He stands above the line he shouldn't have crossed.
  - B: a faint amber dotted path down the ridge from the climber to a small ring below: where the client still is, without drawing a person.
  - C: a slim clock ring behind "TOO", with an amber 1 pm mark and a red sector sweeping past it to 2:10. Nothing morbid.
  - At 160×90 the lines stay visible as accents and don't turn into noise (see `contact_sheet.png`).
- No dark plates: coloured words carry a heavy dark stroke and a shadow.
- Alternative titles, if title testing is used later: A/B → "1 PM: The Deadline That Decided Everest 1996"; C → "Everest 1996: The Rule That Should Have Saved Them".

**Honesty notes**
- "1 PM" is the rule as S1 gives it (the video hedges "some recalled 2 pm").
- 2:10 pm is the script's time with Hall on the summit (S1).
- Hall did wait for Hansen (S1).
- The Col group huddled in the storm at night (S1).
- The climber image is a disclosed AI image of nobody in particular: not Hall, and no 1996 kit.

**Recommended order:** A (the default slot), then B, then C. Keep the title fixed during the test.
- Superseded: v2 `Thumb2-01-watch.png` (watch, "TURN BACK 1 PM") and `Thumb2-02-storm.png` (Veo storm, "WAIT FOR HIM?"). Keep them as spares.
- v1 `Thumb-01..03`: don't upload.

## Shorts covers (1080×1920)

| Short | Cover file | Text | Picture | If only a frame can be chosen (mobile app → Edit → Thumbnail) |
| --- | --- | --- | --- | --- |
| ① The 1 PM rule | `ShortCover-1-rule.png` | 1 PM RULE · "Everest, May 1996" | the creator's Gemini watch (`watch_gemini.jpg`, hands not edited), with a red notch + "1 PM" at the 1 o'clock marker (the rule) | **1.0 s** of `da_shorts/final/Ep01-Short-1-Rule.mp4` (hook + watch, pill in) |
| ② Two full bottles | `ShortCover-2-bottles.png` | 2 FULL OXYGEN TANKS · a small gauge icon reading near-empty beside the chip "Reported as "empty"" (the icon illustrates the radio REPORT; the bottles were full) | the two orange cylinders | **1.0 s** of `Ep01-Short-2-Bottles.mp4` |
| ③ Left for dead | `ShortCover-3-leftfordead.png` | LEFT FOR DEAD · "Everest, May 1996" + a thin red rule with "DAWN · SOUTH COL" above the title | the shredded tent at dawn (no person). The tent fills the frame, so the red line is a graphic rule, not drawn on the real horizon | **1.0 s** of `Ep01-Short-3-LeftForDead.mp4` |
| ④ Lopsang | `ShortCover-4-lopsang.png` | HE WOULDN'T LEAVE HIS LEADER · "Without bottled oxygen" | two silhouettes on the storm slope + a subtle amber dotted descent line in the snow below them | **1.0 s** of `Ep01-Short-4-Lopsang.mp4` |

- Custom Shorts covers are desktop-only and for YouTube Partner Program channels first (since 25 Jul 2026). Until the
  channel has them, pick the 1.0 s frame: the hook is fully drawn and the danger is in frame.
- The words and subject of each cover sit in y 640–1280, so they survive the 16:9 centre crop (y 657–1264) and a 1:1
  crop. In the final Shorts the hook block sits higher (y 196–850), so in the 16:9 crop the chosen frame loses the hook.
  That's acceptable for now.
- A 0.1 s cover-frame insert is **not recommended**: it would flash on every loop and break the loop dissolve, and frame
  one already shows the danger. Revisit only if Shorts analytics show weak browse traffic and custom covers are still
  unavailable.
- Facebook/Instagram Reels covers: use the same PNGs (Meta allows a custom cover upload).
- Weakest cover: ② (the Veo bottles are soft at 2.25× zoom). The Gemini prompt G3 below replaces its picture.

## Gemini / Nano Banana prompts (where AI stills would beat our frames)

Workflow: generate → check at 100 % (dial, no text/logos, no faces) → save into `remotion/public/episodes/01/thumbs/`
under the file name given → change `src` in `Thumbs.tsx` (the text layers stay as they are) → re-render. List each new
image in `sources.md` as AI-generated (no licence needed); the video's synthetic-content box already covers it.

**G1: wristwatch at 2:10 (optional. Cover ① now uses the creator's Gemini watch as generated (reads about 1:10) with a "1 PM" rule notch. A true 2:10 render would let a cover or thumbnail show the time itself; stress "hour hand just PAST the 2")**
16:9: "Photorealistic extreme close-up product-style photograph of a plain steel analogue wristwatch with a clean white
dial, simple black baton hour markers and plain black hands showing exactly ten past two: the short hour hand just past
the 2, the long minute hand pointing at the 2, so both hands point up and to the right close together. No numerals,
no brand name, no text, no logo anywhere. The watch is strapped over the cuff of a plain mustard-yellow down mitten
with no labels or patches. Frost crystals on the edge of the glass, fine spindrift in the air, hard high-altitude
sunlight from the upper left, deep blue sky and a blurred snowy ridge behind. Watch dial in the left half of the frame,
the right third darker and empty for text. Shallow depth of field, 16:9."
9:16: the same, ending "…Dial centred slightly above the middle of the frame, the lower third darker and empty for
text. 9:16 vertical."
Text afterwards: 16:9 → right third (TURN BACK / 1 PM); 9:16 → y 1075 (1 PM RULE) + chip.
Check: hands at 2:10 (models default to 10:10), nothing written on the dial or the mitten.

**G2: lone anonymous climber below a building storm (DONE: the creator generated `storm_climber.jpg`, now used for A and B)**
16:9: "Photorealistic documentary photograph, full frame, no border, no text. A narrow snow ridge just below a Himalayan
summit in late afternoon. A single small climber far away in a plain dark-grey down suit, hood up, seen from behind,
standing still and facing the summit, the figure small in the lower left third. Above the summit a towering dark storm
cloud builds against a violet-grey sky; a long wind plume streams off the top. Cold desaturated colour, low golden light
on the snow. The right half of the sky is dark and empty. 16:9."
9:16: the same, with "…the figure small in the lower middle, storm cloud filling the top half; the band across the
middle of the frame stays calm, dark sky for text. 9:16 vertical."
Text afterwards: 16:9 → right half (WAIT / FOR / HIM?); 9:16 → middle band.
Check: no red suit (it must not suggest a 1996 climber); the figure stays tiny and anonymous; it must not read as lying down.

**G3: two full orange oxygen cylinders (replaces `oxygen_bottles.jpg` for ②)**
9:16: "Photorealistic close-up photograph, full frame, no border, no text. Exactly two orange high-altitude oxygen
cylinders with steel valves lie side by side, half-buried in wind-blown snow on a high ridge, frost on the valves. Late
afternoon light, snow beginning to fall, a dark slate sky. The cylinders fill the lower half of the frame, sharp and
clean; the upper middle is darker for text. No labels, numbers, logos or writing on the cylinders. 9:16 vertical."
16:9 (for community posts or the end screen): the same, ending "…cylinders in the left half, right half darker. 16:9."
Text afterwards: 9:16 → y 660–1150 (2 FULL / OXYGEN TANKS) + chip "Reported as "empty"".
Check: exactly two, orange only (S1 p9), no text.

Prompt rules from the playbook apply: start "Full-frame…, no border, no on-screen text"; never write "35mm film",
"body" or "kneeling"; describe emptiness positively.
