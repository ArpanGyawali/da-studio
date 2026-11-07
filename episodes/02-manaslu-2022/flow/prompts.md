# Episode 02: Flow/Veo prompts (15 clips) — rewrite of 6 Nov 2026

Status (6 Nov 2026): **prompts only, 0 of 15 generated.** The creator generates the clips in Google Flow (Veo) on
their own account, as in episode 01 (no Veo key or generator in the repo). Each clip shows as a labelled placeholder
in the edit (`../edit/`) until `AI_CLIP_<ID>.mp4` exists in this folder; nothing else has to change.

**What changed on 6 Nov.** CLAUDE.md now asks for AI scenes that are *cinematic, close and real-feeling* (hands,
boots, gear, goggled or masked faces, backs, silhouettes), still anonymous. The creator also decided ("suggest, don't
copy") that decision point 2 gets a short AI sequence of **two faceless ski mountaineers on a knife-edge ridge**. Every
prompt below was rewritten closer, with real light, weather and a camera/lens direction. To stay at 15 clips:

| Change | Why |
| --- | --- |
| **New:** RIDGE_PAIR, GOGGLE_RIDGE, SKI_TIP_DROP, ANCHOR_BOOTS | The DP2 sequence (creator, 6 Nov); ANCHOR_BOOTS also serves the fixers' re-rig |
| **Rewritten for DP2:** SKI_BINDING (now on the ridge, gloved hand + click) | Part of the sequence; also the cold open's "she clicked into her skis" |
| **Dropped:** FIXERS_CLIMB | Replaced by ANCHOR_BOOTS (closer; both of its uses carried over) |
| **Dropped:** BC_MIST, SKI_RACE, HELI_CLOUD | Real media fits these better (base camp in rain, distant skiers, helicopters in cloud): placeholders `RM_BC_RAIN`, `RM_SKI_LOWER`, `RM_HELI`, `RM_HELI_FLIGHT` in the edit |

**Later on 6 Nov (real media arrived):** SLOPE_RELEASE is **not placed** any more: a real avalanche cloud (Everest base
camp, spring 2022, CC BY, captioned as such) now plays under "More than thirteen people are swept away" (CLAUDE.md:
real media first). Generate SLOPE_RELEASE only if the creator prefers it there.

Result: 14 clips placed (15 prompts), 21 placements, **~2:05 on screen** in the current cut (guide ~2:00; the cut already moved
LINE_C3C4's second half and the summit's last seconds to real media to get there).

## Rules for every clip

- **Settings:** Flow → *Text to video* (Veo, best quality), **16:9**, **8 s**. 2–4 takes per prompt, keep the best.
  *Frames to video* only where noted (SPECK continuity).
- **Prompt opening:** every prompt starts "Full-frame documentary footage, no border, no on-screen text". Never "35mm
  film" (fake film-strip borders). Describe emptiness positively ("deserted", "the only objects are…"). Never "body",
  "bodies" or "kneeling".
- **People (CLAUDE.md, 6 Nov):** anonymous only. Close shots are encouraged: gloved hands, boots, crampons, skis,
  ropes, backs, silhouettes, and faces fully covered by goggles + mask/buff + hood. **No visible face, ever** (no skin
  around the eyes, no reflection of a face). Never styled as Hilaree Nelson, Jim Morrison, any Sherpa or any 2022
  climber: plain charcoal / slate-grey / dark navy kit with no logos, no brand colour blocking, no signature items
  copied from photos of them. The narration says who they are; the picture only suggests.
- **Kit (period-appropriate, 2022 ski mountaineering at 8,000 m):** one-piece down suits, light touring skis with pin
  ("tech") bindings, stiff ski-mountaineering boots, mirrored goggles, helmet or hood, buff or mask, harness, ascender
  on a fixed rope, aluminium snow stakes / pickets, ice axe. No oxygen masks unless asked (do not put them on the
  skiers).
- **Light and weather:** autumn Himalayan light: low hard morning sun, deep blue sky, cold shadows, wind-driven
  spindrift; or flat grey fog and snowfall where noted. Never golden "fantasy" light except RIDGE_DUSK.
- **Camera:** say it (telephoto, macro, handheld, locked-off). Hand-held clips get a gentle "breathing" movement; the
  edit adds a light float to locked plates. No drone sweeps over people; no whip pans.
- **Never a figure that reads as a body:** nobody lying, sitting or slumped in snow; no fall, tumble or slide with a
  person; **never the moment of the fall** (the fall stays the single distant-speck shot, SPECK, built in the edit).
- **Grade:** modern 2022 look, applied in the edit (`AiLook` in `remotion/src/Ep02Edit/fx.tsx`): clean, cold, light
  grain. Not episode 01's 1990s FilmLook.
- **Disclosure:** every clip is a realistic AI recreation: tick YouTube's **"altered or synthetic content"** box; the
  edit draws **"Reconstruction"** on every placement.
- **Uses:** each clip at most twice (SPECK once only). Never in the thumbnail with a figure; SPECK never in thumbnail,
  Shorts or end screen.

### Reject a take if

- any face, skin around the eyes, or a face reflected in goggles is visible; or a figure looks like a specific person
  (a man/woman pair in distinctive colours on the summit or the ridge = reject);
- any figure lies, sits or slumps on the snow, falls, tumbles, slides, or could be read as a person caught in snow;
- a logo, brand mark, registration letters, flag text or any legible writing appears (skis, boots, tents, packs);
- a film-strip border, sprocket holes, letterbox/pillarbox or burned-in text appears;
- extra figures appear where the prompt asks for a deserted scene, or the group is far bigger than asked;
- the physics breaks (rope through a hand, ski melting into the boot, binding with no boot, two left feet).

## The clips (times = current cut, `../edit/edl_table.md`; they move a little when the narration is re-synced)

| ID | File | Placements (programme time · line) | Prompt | Do / don't |
| --- | --- | --- | --- | --- |
| TURNBACK_FOG | `AI_CLIP_TURNBACK_FOG.mp4` | 0:13 "She stopped. And she turned back." (7.8 s, "too dangerous" lands over it) · 16:42 "You can walk away. Or you can go back up." (5.8 s, from 2 s in) | "Full-frame documentary footage, no border, no on-screen text. Thick fog on a steep snow slope at very high altitude, heavy snowfall. Medium-close from behind and slightly above: two climbers in plain charcoal down suits with hoods up, clipped to a fixed rope, stop. The nearer one turns his head toward the slope above, goggles and a buff covering the whole face, then both turn and start to walk slowly back down the rope, upright and steady. Snow collects on the shoulders and the rope. Handheld 50 mm, gentle breathing movement, flat grey light, highly realistic, plain gear with no logos" | Faces never visible (hood + goggles + buff). Upright the whole time. Reject a distinctive man/woman pair |
| SUMMIT_CREST | `AI_CLIP_SUMMIT_CREST.mp4` | 0:24 "she stood on the true summit" (7.3 s) · 7:54 "they reach the true summit" (5.5 s; altimeter steps to 10:42) | "Full-frame documentary footage, no border, no on-screen text. A very narrow corniced snow summit crest of a Himalayan peak, filmed from far below with a very long telephoto lens, heat-free crisp air. Strong wind tears a plume of spindrift off the crest into a deep blue sky. On the highest point, two tiny climbers stand as dark silhouettes against the sky, upright and still, too small to show any detail. Slight telephoto shimmer of blowing snow, hard morning sun, highly realistic, no flags, no logos" | Figures a few pixels tall: suggestion only. Generate one empty-crest take too as a fallback |
| SKI_BINDING | `AI_CLIP_SKI_BINDING.mp4` | 0:32 "And then, she clicked into her skis." (4.1 s, ramps to 0.5× on the click) · 9:25 "We quickly transitioned from climbing to skiing…" (8.7 s, 0.5× slow motion through the quote) | "Full-frame documentary footage, no border, no on-screen text. Extreme close-up on a knife-edge snow ridge at extreme altitude: a plain grey ski-mountaineering boot lowers into the pin binding of a plain white touring ski laid across hard wind-packed snow; the toe pins bite and the heel clicks down. A gloved hand in a thick charcoal mitt steadies a ski pole beside it. Spindrift streams across the frame, the ridge drops away out of focus behind, hard low morning sun, macro lens, shallow depth of field, handheld, highly realistic, no logos or writing on any gear" | Boot, binding, glove only. The click should land in the first 2–3 s (the cold open ramps on it) |
| FIXERS_NIGHT | `AI_CLIP_FIXERS_NIGHT.mp4` | 3:20 "On the fifteenth of September, at 8:28 at night…" (8.3 s, 0.94×) | "Full-frame documentary footage, no border, no on-screen text. Night on a steep corniced snow crest at extreme altitude in a snowstorm. Close behind the last climber: the beam of his headlamp lights driving snow and a thin orange rope running up into the dark; above him two or three more headlamps climb in a line through waist-deep snow. Backs and packs only, hoods up, no faces. Handheld 35 mm, the camera breathes with the climb, wind roar implied by the snow streaks, highly realistic" | Lights, backs, rope. No face lit by a lamp. The "15 Sep · 8:28 pm" tags sit over it |
| SNOW_TENTS | `AI_CLIP_SNOW_TENTS.mp4` | 3:33 "But the snow did not stop." (5.1 s) · 16:19 "Put yourself at Camp 3 on the twenty-sixth of September." (7.2 s) | "Full-frame documentary footage, no border, no on-screen text. A deserted high camp on a snow shelf at about 7,000 metres in heavy, steady snowfall: close on the side of a yellow dome tent, its fabric sagging under the snow load, guy lines bowed with snow, the door zipped shut, then a slow push past it to four more half-buried tents fading into the white. The tents are the only objects. Grey light, 35 mm, slow dolly push-in, highly realistic" | "Door zipped shut" keeps Veo from opening it onto a figure |
| LINE_C3C4 | `AI_CLIP_LINE_C3C4.mp4` | 5:38 "Almost everyone." (4.0 s) · 10:32 "Sherpas and climbers are carrying loads up the mountain" (5.6 s, from 2 s in) | "Full-frame documentary footage, no border, no on-screen text. Morning sun on a broad, steep snow slope at very high altitude. Low angle from behind, close on the boots and crampons of the last climber biting into the snow, then racking focus up the fixed rope to a line of five or six climbers with heavy packs moving slowly upward, spaced a few metres apart, backs to the camera, hoods and goggles. Deep blue sky, spindrift in the low sun, 85 mm telephoto compression, highly realistic, plain muted suits, no logos" | Expect one extra climber. The edit never cuts from it straight to SLOPE_RELEASE (the split map sits between) |
| ROPE_BURIED | `AI_CLIP_ROPE_BURIED.mp4` | 7:06 "The rope-fixing team is climbing to the top again… had buried the rope" (6.7 s) | "Full-frame documentary footage, no border, no on-screen text. Extreme close-up on a steep snow slope at extreme altitude: two gloved hands in dark mitts dig into deep fresh powder and haul a buried orange climbing rope up out of the snow, clumps of snow sliding off it, an ice axe planted upright beside it. Breath vapour drifts into the frame from above. Low morning light, spindrift, macro lens, handheld, highly realistic, only the gloved hands and forearms are in frame, plain gear, no logos" | Hands only |
| ANCHOR_BOOTS | `AI_CLIP_ANCHOR_BOOTS.mp4` | 7:27 "They fix new ropes." (3.7 s, first part) · 9:08 "Today, those ropes are right at her boots. Freshly laid. Anchored in the snow." (6.8 s, from 1 s in) | "Full-frame documentary footage, no border, no on-screen text. Close on a knife-edge snow ridge at extreme altitude: a gloved hand hammers an aluminium snow stake into hard snow, clips a bright new orange rope to it with a carabiner and pulls it taut. The camera settles low beside the anchor: the fresh rope runs tight along the ridge past a pair of stiff grey ski-mountaineering boots with crampons standing next to it, upright. Spindrift, hard low sun, deep blue sky, 35 mm handheld then still, highly realistic, no faces, no logos" | Boots standing, never a person on the ground. The second use is the still anchor + boots |
| RIDGE_PAIR | `AI_CLIP_RIDGE_PAIR.mp4` | 8:15 "She has the prize of the season under her boots." (3.1 s) · 9:22 "Morrison later wrote down what happened next" (3.4 s, from 3.5 s in) | "Full-frame documentary footage, no border, no on-screen text. A knife-edge corniced snow ridge just below a Himalayan summit, deep blue sky, the ground falling away on both sides into cloud. Two ski mountaineers in plain charcoal and slate-grey down suits, hoods up, faces fully covered by mirrored goggles and buffs, seen from behind and the side: one ahead, one following a few metres back along the ridge, skis strapped upright to their packs. They stop; the first one swings the pack down and begins to unstrap the skis. Wind tears spindrift off the cornice. 85 mm telephoto, gentle handheld movement, autumn morning light, highly realistic, no logos, no flags" | **Suggest, don't copy:** generic kit, not their outfits or colours; no face. Never shows anyone starting to ski down |
| GOGGLE_RIDGE | `AI_CLIP_GOGGLE_RIDGE.mp4` | 8:39 "Skiing from the very top is the whole point of this expedition." (4.4 s) | "Full-frame documentary footage, no border, no on-screen text. Extreme close-up of a ski mountaineer's mirrored goggles at extreme altitude: the curved lens reflects the white knife-edge ridge and the deep blue sky; below the goggles a frosted dark buff covers the face completely, and breath fogs out through it in short bursts in the cold. Hood fur and rime ice at the edge of the frame. Hard low sun flaring across the lens, macro lens, handheld, highly realistic, no skin visible, no reflection of any face, no logos" | Reject any take where skin or a reflected face shows |
| SKI_TIP_DROP | `AI_CLIP_SKI_TIP_DROP.mp4` | 9:15 "Unclipping from them means trading a lifeline for two metal edges, on that same knife-edge ridge." (6.7 s) | "Full-frame documentary footage, no border, no on-screen text. Point-of-view close-up on a knife-edge snow ridge at extreme altitude: the tips of two plain white touring skis edge slowly out over the lip of the ridge; beyond them the snow face drops away steeply for thousands of metres into drifting cloud. The steel edges catch the low sun. A ski pole basket rests in the snow at the side. Spindrift pours over the edge. Wide-angle lens, slight handheld sway, hard morning light, highly realistic, no logos" | Skis stay on the ridge; nobody goes over. Not the fall |
| SPECK | `AI_CLIP_SPECK.mp4` (plate) | 9:40 the climax, total silence (3.5 s, **once only**) | Plate only, **no figure generated**: "Full-frame documentary footage, no border, no on-screen text. A vast, steep snow-and-ice face of a Himalayan peak seen from very far away with a very long telephoto lens. A small slide of loose snow pours down a narrow gully in the centre of the frame. Cloud drifts across the lower face. Cold flat light, highly realistic, the face is deserted, the moving snow is the only motion" | The 4 px speck is added in the edit (`Ep02-Speck-Overlay`, ≤2 s). Make FACE_EMPTY first, then this plate with *Frames to video* from FACE_EMPTY's first frame plus the slide |
| FACE_EMPTY | `AI_CLIP_FACE_EMPTY.mp4` | 10:05 "Hilaree Nelson does not survive the fall." + HOLD 2 (8.2 s, 0.96×) | "Full-frame documentary footage, no border, no on-screen text. A vast, deserted snow-and-ice face of a Himalayan peak in late-morning light, cloud slowly drifting across it, wind streaming a thin plume of snow off the ridge high above. Very long telephoto, locked off, highly realistic, the face is empty and still, the only motion is cloud and blowing snow" | Reject any dark spot that could read as a person |
| SLOPE_RELEASE | `AI_CLIP_SLOPE_RELEASE.mp4` | 10:46 "More than thirteen people are swept away." (5.2 s, 0.75×) | "Full-frame documentary footage, no border, no on-screen text. Very wide shot from far across a valley of a broad, deserted snow slope on a Himalayan peak below a band of ice cliffs. A long crack opens across the slope and the slab breaks into blocks and begins to slide, a powder cloud rising and rolling downhill. Telephoto, slight handheld shake, cold morning light, highly realistic, the slope is untouched and empty, the only objects are snow and ice" | Deserted only: no tents, ropes, figures or gear. Cut before the cloud reaches the camera |
| RIDGE_DUSK | `AI_CLIP_RIDGE_DUSK.mp4` | 17:37 her last words + HOLD 4 to the end (9.1 s, 0.8×) | "Full-frame documentary footage, no border, no on-screen text. The empty corniced summit ridge of a Himalayan peak at dusk, a long wind plume streaming into a darkening blue sky, the last pink light on the snow, a single line of old footprints along the crest already filling with blown snow. The ridge is deserted. Slow push-in on a long lens, highly realistic" | The footprints are "suggest, don't copy": no figure. If Veo adds a figure, drop the footprints phrase |

## Summary

| ID | Uses | Seconds in the cut | New / changed 6 Nov |
| --- | --- | --- | --- |
| TURNBACK_FOG | 2 | 13.6 | closer, hood + goggles + buff |
| SUMMIT_CREST | 2 | 12.8 | crisper telephoto |
| SKI_BINDING | 2 | 12.8 | on the ridge, the click early |
| FIXERS_NIGHT | 1 | 8.3 | close behind the last climber |
| SNOW_TENTS | 2 | 12.3 | close on the sagging tent, then push |
| LINE_C3C4 | 2 | 9.6 | crampons → rack focus up the line |
| ROPE_BURIED | 1 | 6.7 | breath in frame |
| ANCHOR_BOOTS | 2 | 10.5 | **new** (replaces FIXERS_CLIMB) |
| RIDGE_PAIR | 2 | 6.5 | **new** (DP2) |
| GOGGLE_RIDGE | 1 | 4.4 | **new** (DP2) |
| SKI_TIP_DROP | 1 | 6.7 | **new** (DP2) |
| SPECK | 1 | 3.5 | unchanged (plate + edit dot) |
| FACE_EMPTY | 1 | 8.2 | unchanged |
| SLOPE_RELEASE | 0 (spare) | 0 | handheld shake; replaced by real footage (V18) |
| RIDGE_DUSK | 1 | 9.1 | fading footprints |
| **14 placed** | **21** | **~125 s (2:05)** | dropped: FIXERS_CLIMB, BC_MIST, SKI_RACE, HELI_CLOUD |

## Creator procedure: generate, name, check

1. In Flow, paste the prompt exactly, 16:9, 8 s; make 2–4 takes; download the best as MP4.
2. Upload to `episodes/02-manaslu-2022/flow/` (gitignored) under a **temporary name** (e.g. `tmp_SPECK.mp4`), then
   rename to `AI_CLIP_<ID>.mp4` once the upload has finished (a half-uploaded file has no "moov atom").
3. Check each file decodes end to end:

   ```
   FF=/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2
   for f in episodes/02-manaslu-2022/flow/AI_CLIP_*.mp4; do
     echo "== $f"; $FF -hide_banner -v error -i "$f" -f null - && echo OK
   done
   ```
4. Look at frames of every clip against the reject list (faces, figures on snow, logos, borders), then re-run
   `python3 episodes/02-manaslu-2022/edit/build_edl.py` (it records the file) and render stills around each placement.

---

## Creator test notes and revised prompts (7 Nov 2026)

Lessons from Flow tests: anchor every shot to a real Manaslu camera position and real features; describe what is still in positive words ("old, settled, undisturbed snow") instead of "no avalanche"; give every movement a physical cause; far + phone-camera for real events; one action per clip, split complex actions into A/B clips; for direction of travel, place the camera so the action reads (above = going away = retreat).

### EMPTY FACE (after the fall) — revised
Real documentary footage filmed on a tripod from Samagaon village, Nepal, at 3,500 m, looking up at Manaslu (8,163 m). Very long telephoto lens, about 600 mm, locked off, no camera movement. The frame shows only the upper northeast face of Manaslu: wide fields of old, settled snow, blue-grey ice cliffs and serac bands, dark rock ribs, and the sharp summit ridge against a deep blue sky. Late-morning sun from the right, crisp natural colours, light atmospheric haze from the long distance. A few small white clouds drift slowly from left to right across the lower face and cast soft moving shadows. The snow surface is completely still and undisturbed; nothing on the mountain moves except the cloud shadows. No people, no tents, no animals. Shot in 4K on a cinema camera, realistic, fine detail, slight natural lens softness. Audio: distant steady wind only, no music.

### RIDGE AT DUSK (memorial ending) — revised
Real documentary footage filmed on a tripod from Manaslu Base Camp (4,800 m), long telephoto lens, locked off. Manaslu's twin summit crest and long corniced ridge at dusk, the last pink-orange light fading on the highest snow while the lower face is already in blue shadow. The sky goes from pale orange to deep blue, with the first stars faint. The snow is still and quiet; only the light changes slowly. No people, no tents, no text. Realistic, natural colours, cinema camera, 4K. Audio: soft wind only.

### SLOPE RELEASE (avalanche) — revised
Amateur documentary footage filmed on a phone from Camp 2 on Manaslu, Nepal, zoomed in across a wide glacier basin toward a broad snow slope about two kilometres away, below a band of blue-grey ice cliffs. Slight handheld shake, small zoom adjustments, phone exposure that briefly brightens as the white cloud grows. For the first two seconds nothing moves. Then a large block of ice breaks off the ice cliff and falls onto the slope. Where it lands, the whole snow surface below begins to slide downhill together as one sheet, slowly at first, while a white powder cloud lifts off the front and grows larger and larger, rolling down the slope and spreading sideways like a slow wave. Because it is so far away, everything appears slow and heavy. Thin clouds of loose snow drift in the wind on the edges. Cold, flat morning light, light haze over the long distance, realistic scale, no people, no tents, no text. Audio: wind, then a deep, distant rumble arriving late, a muffled exclamation from someone near the camera.

### TURNBACK (22 Sep) — revised (or split A/B)
Real documentary footage on a steep snow slope at very high altitude on Manaslu, thick fog and heavy falling snow. The camera is on the slope ABOVE two climbers, looking down the fixed rope; far below, through the fog, two small yellow tents of a high camp are faintly visible. First: the two climbers in plain charcoal down suits, hoods up, faces fully covered by goggles and buffs, are climbing up the rope toward the camera, slowly, heads down, snow piling on their shoulders. They stop. The front climber lifts his head and looks up the slope past the camera at the snow above, for a long moment. He shakes his head slightly. Then both turn around to face downhill and start walking back DOWN the fixed rope, away from the camera, one hand sliding on the rope, steady and deliberate, getting smaller as they descend toward the tents in the fog. Handheld, gentle breathing movement, flat grey light, highly realistic, plain gear with no logos, no faces visible. Audio: wind, falling snow hiss, crampons crunching.
- Split option A: same scene, they climb toward camera, stop, look up (end on the look).
- Split option B: same scene, they turn and walk away down the rope toward the tents, getting smaller.
