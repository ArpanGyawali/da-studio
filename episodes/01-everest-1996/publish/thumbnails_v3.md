# Thumbnails v3 (episode 01): bold story graphics (3 Nov 2026)

Replaces v2.1 (creator: "too plain / decorative"). Each thumbnail now carries one graphic that tells the story
at a glance. v2 stays in `thumbnails_v2.md` as spares.

- Renders: `renders/01-everest-1996/thumbs_v3/` (all PNG < 2 MB) + `contact_sheet.png` (full size, 246×138 and
  160×90 for the long ones; 270×480, 1:1 crop and 16:9 crop for the Shorts covers).
- Source: `remotion/src/Thumbs/ThumbsV3.tsx` (Studio folder "Thumbnails-v3"; registered in `src/Root.tsx`).
- Watch-dial effects: `publish/make_thumbs_v3_fx.py` → `remotion/public/episodes/01/thumbs/v3fx/`.
- Size fit + contact sheet: `publish/make_contact_sheet_v3.py` (re-saves any PNG over 1.95 MB as a 256-colour
  PNG with dithering, which hides in the grain).
- Re-render one still: `cd remotion && npx remotion still src/index.ts Thumb3-A-seventy ../renders/01-everest-1996/thumbs_v3/Thumb3-A-seventy.png`,
  then run the contact-sheet script.

## Pictures (all AI-generated with Google Gemini by the creator, except C and ③)

Listed in `sources.md` → "Thumbnail images". `climber_calm.jpg`, `climber_two.jpg`, `cylinders_vertical.jpg`,
`two_climbers_vertical.jpg` were copied from `renders/01-everest-1996/footage/` into `remotion/public/episodes/01/thumbs/`.
No figure is a real person, and no figure carries a name or role label.

## Long video: Test & Compare (title for all three: "He Made the Rule. Then He Broke It. | Everest 1996")

| Slot | File | Concept | Picture | Text |
| --- | --- | --- | --- | --- |
| **A (lead)** | `Thumb3-A-seventy.png` | **70 minutes made visible.** Split frame: left = the calm summit, right = the same summit in the storm (`storm_climber.jpg` mirrored, feathered diagonal seam just right of the clock). A large thin clock face over the calm side; one wedge from 1 o'clock ("1 PM") to the 2:10 hour hand shows the storm inside the clock too. Hands at 2:10 | `climber_calm.jpg` + `storm_climber.jpg` | kicker EVEREST 1996 · **70 / MIN** (amber) · PAST THE **DEADLINE** |
| B | `Thumb3-B-wait.png` | **The dilemma.** An amber dotted line from the upper climber down to the second, lower one; "2:10 PM" tag beside the upper climber, "STILL CLIMBING" tag beside the lower one | `climber_two.jpg` | kicker · **WAIT / FOR / HIM?** |
| C | `Thumb3-C-toolate.png` | **The consequence.** A mission-clock timeline across the lower third: 1:00 TURNAROUND → 2:10 SUMMIT → 4:00 SNOW → NIGHT; white, then amber, then a glowing red last segment | Veo frame `night_huddle.jpg` | kicker · **TOO / LATE** |

Order: **A** in the default slot, then B, then C. Keep the title fixed during the test.
No text covers a figure; the bottom-right corner (17:46 stamp) stays clear on all three.

**Registration (A).** `climber_calm.jpg` and `storm_climber.jpg` are already pixel-aligned: an edge-correlation
search over scale 0.99–1.01 and ±6 px peaks at scale 1.000, offset 0,0, and a red/cyan overlay of the climber,
summit and ridge shows no fringing. Both are drawn with the same placement (0.5×, offset −96, −24).

**Honesty notes**
- "70 MIN PAST THE DEADLINE" is the episode's own line ("Seventy minutes past the deadline") and assumes the
  1 pm rule (S1 p7). The video hedges it ("some recalled 2 pm", factcheck W1); a thumbnail cannot, so the
  research brief's caution still applies. If the creator wants zero exposure, B or C can lead.
- B carries no distance (the earlier "330 FT" was the 1995 figure and was removed in pass 2).
- 2:10 pm: Hall on the summit (S1 p11; S11 says 2:15). 4:00: "By four o'clock, snow was falling" (S12, S1).
  The night out in the storm (S1).

## Shorts covers (1080×1920)

| Short | File | Graphic | Text |
| --- | --- | --- | --- |
| ① The 1 PM rule (variant 1) | `ShortCover3-rule-wedge.png` | On the watch: a translucent red "late" wedge from the dial's 1 PM index clockwise to the hour hand, drawn in the dial's own perspective; a red bar on the 1 PM index, "1 PM" above it, "LATE" along the arc | EVEREST 1996 · **THE 1 PM / RULE** · chip "He made it. Then he broke it." |
| ① (variant 2) | `ShortCover3-rule-fusion.png` | The same wedge, but its 1 PM edge is a glass crack from near the pivot out through the 1 PM index (white core, thin dark edge, four short branches, soft refraction). No other cracks | same |
| ② Two full bottles | `ShortCover3-tanks.png` | A cyan radio waveform (dark outline + glow) crosses the frame and ends in a bright red distressed stamp **EMPTY** (the radio report); two gauges on the valves read **FULL** (the bottles were full) | EVEREST 1996 · **2 FULL / TANKS** |
| ③ Left for dead | `ShortCover3-leftfordead.png` | A faint heartbeat that weakens beat by beat and ends in a red **?** (suspense, never a flatline) | EVEREST 1996 · **LEFT / FOR DEAD** · chip "A night in the storm" |
| ④ Lopsang | `ShortCover3-lopsang.png` | A glowing amber rope line between the two climbers that runs on up the slope: the tether, a symbol of "he wouldn't leave", not a claim about how they were roped | EVEREST 1996 · **HE WOULDN'T / LEAVE HIS / LEADER** · chip "Without bottled oxygen" |

**Creator's choice for ① (3 Nov 2026): fusion** (`ShortCover3-rule-fusion.png`; the rule "breaks", matching the
chip). The wedge variant is kept as a spare. Thumb A's mirrored storm half was also approved.

**Watch geometry (①).** The dial is photographed at an angle, so screen-vertical is not 12 o'clock. A
homography (dial plane → image) was fitted to the 12 printed hour markers (RMS ≈ 5 px on a ~700 px dial).
Everything on the dial is drawn through it. The hands are not repainted: dark hand pixels are cut out of the
wedge (and the crack) so the hands stay on top. Creator's reading (pass 2): the marker the fit calls "12" is the
**1 PM** index and the short wide hand is the **hour hand at 2:10**, so the wedge runs fit 0° → 30° (1 PM →
hour hand, clockwise). On the cover: pivot (560, 900); 1 PM edge points to (490, 535) at r = 1, screen bearing
−10.9° (creator's green mark −10.2°); hand edge points to (730, 590), bearing +28.7° (creator's hand 29.0°).

**Crops.** The 1:1 crop keeps the words and the graphic on all five. The 16:9 centre crop keeps the main words on
②–④; on ① it keeps the dial and the wedge but only the top of the title (the dial is the subject there).
Custom Shorts covers are still desktop / YPP-first (see `thumbnails_v2.md`); until then use the 1.0 s frame.

## Changelog: pass 2 (3 Nov 2026, creator review)
- **B:** removed the 330 FT scale and "SHORT OF THE TOP IN 1995"; added an amber dotted line upper → lower climber
  and a "STILL CLIMBING" chip beside the lower climber. 2:10 PM kept.
- **A:** split frame (calm left / storm right, mirrored `storm_climber.jpg`, ~140 px feathered diagonal seam); the
  storm also stays inside the clock wedge (slightly stronger red tint). A's wedge is a drawn upright clock
  (1 o'clock → 2:10 hand), so the watch correction did not apply; geometry unchanged.
- **② tanks:** waveform now saturated cyan (#22D8FF), 8 px with a 17 px dark outline and glow; "RADIO" label cyan;
  EMPTY stamp brighter red (#FF1A1A), less eroded texture, dark halo behind it; gauges 80 → 90 px.
- **① wedge + fusion:** wedge moved to the correct side (1 PM index → hour hand), "1 PM" label above the 1 PM index,
  "LATE" re-placed on the new arc (tangent-rotated); fusion crack made clearly visible (see above).
- **Mobile text:** kickers +13–14 % (long 30 → 34, Shorts 44 → 50); A "1 PM"/"2:10" 26 → 31, PAST THE DEADLINE
  58 → 64; B 2:10 PM chip 30 → 32; C stop labels 19 → 22; ① "1 PM" 52 → 62, "LATE" 30 → 42. Headlines unchanged.
- Known: on ① the 1:1 centre crop (y 420–1500) cuts off the "1 PM" label (it sits at y ≈ 360–410); the wedge stays.

## Verification done
Every render was looked at full size and in the small sizes on `contact_sheet.png`; iterated on: clock position
(the wedge now covers the storm cloud), glow filter regions, text clipping on B, image edge on C, the stamp,
gauges and heartbeat length on the Shorts, and file size.
