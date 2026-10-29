# Episode 01 edit: the finished cut in Remotion

The whole episode is one Remotion composition, **`Ep01-Episode`** (1920×1080, 30 fps), in
`remotion/src/Episode/`. It reads `edl.json` in this folder. The length comes from the audio file, plus
the end screen. There is no NLE project. To change the cut, change `build_edl.py`, rebuild and render.

## Files

| File | What it is |
| --- | --- |
| `build_edl.py` | **The edit.** Every shot, overlay, lower third, HUD and dip is in here, with a note on why. Times are anchored to narration lines (text match into `voice_test/full_v3/timings_v3.csv`) and to words inside them (`words_v3.json`), not typed in by hand. Writes the four files below |
| `edl.json` | Edit decision list read by the composition: shots (contiguous), overlays, dips, chapters |
| `edl_table.md` | The same list as a readable table (start, length, shots.md row, source, note) |
| `chapters.txt` | YouTube chapters taken from the cut (first at 0:00, each at least 10 s apart, titles = chapter cards) |
| `captions_en.srt` | English captions from the narration text: at most 2 lines of 42 characters, split on word times, no source IDs |
| `registry.json` | Every `Ep01-*` / `Brand-*` composition with its component and default props, exported from `Root.tsx` |
| `word_timings.py` / `.slurm` → `words_v3.json` | Word times for the v3 narration (v2 minus three cuts: the 183-cases line and two spoken hedges) (faster-whisper small.en). Used to land cuts and kinetic type on words |

## Re-render

```
cd remotion
export PATH=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin:$PATH
# after editing build_edl.py (or Root.tsx defaults: first `node scripts/export-registry.mjs`)
python3 ../episodes/01-everest-1996/edit/build_edl.py
npm run lint

# quick look: stills at any programme seconds (login node is fine, about 1 s each)
node scripts/render-cut.mjs stills /tmp/$USER/stills 12 95 610

# a section with sound (Slurm)
sbatch scripts/render-cut.slurm range 0 120 ../renders/01-everest-1996/cut/watchcheck_0-120.mp4

# the master: 6 chunks in parallel, then a lossless join + AAC 320k from the WAV
sbatch --array=0-5 scripts/render-cut.slurm chunk ARRAY 6 ../renders/01-everest-1996/cut/chunks
bash scripts/concat-cut.sh          # -> renders/01-everest-1996/Ep01-Episode_master.mp4
```

The chunks are H.264 (CRF 17, yuv420p, bt709), video only, split on exact frame numbers. `concat-cut.sh`
joins them with `-c copy` and checks that the joined frame count is the sum of the chunks. It then adds
the mix WAV as AAC 320 kbps, padded with silence to the picture's length.
Clips play through `@remotion/media` `<Video>` (WebCodecs, decoded in the page). Two alternatives failed
here. Remotion's `OffthreadVideo` needs glibc 2.35, but Spartan has 2.34, so its compositor binary cannot
run. `Html5Video` dropped frames (blank frames) under parallel rendering. See `ClipVideo` in `shots.tsx`.

## Swap the audio

The mix is the only audio, and it is a single prop: `audioSrc` (default
`episodes/01/audio/ep01_mix_v6.wav`, the v3 narration with a 21 s tail; `ep01_mix_final.wav` is the pre-refactor v2 mix). `public/episodes/01/audio` is a symlink to `sound/mix/`.
- To make the swap permanent, change `defaultProps.audioSrc` of `Ep01-Episode` in `src/Root.tsx`.
- To swap for one render, set `AUDIO=episodes/01/audio/ep01_mix_v5.wav node scripts/render-cut.mjs …`,
  and use `AUDIO=public/episodes/01/audio/… bash scripts/concat-cut.sh` for the mux.
- The duration follows the file. The end screen starts 1 s after the last word, or 20 s before the end
  of the audio if the mix has a longer tail.
- A new narration take changes the timings. Re-run `sbatch word_timings.slurm`, then `build_edl.py`.

## Drop in the Veo clips

The 15 AI clips (shots.md; final prompts in `../flow/VEO_PROMPTS.md`) show a dark placeholder card,
"AI CLIP <ID>" plus a short description, until the file exists. Every one carries the "Reconstruction"
caption, drawn above any overlay card.
To use a real clip, save it as `episodes/01-everest-1996/flow/AI_CLIP_<ID>.mp4` (any case), for example
`flow/AI_CLIP_HANSEN_95.mp4`. The older names `{id}.mp4` and `{id}_take*.mp4` still work.
- Nothing else needs to change. `public/episodes/01/flow` is a symlink to that folder. The episode finds
  the file through `getStaticFiles()` at render time, and also through `build_edl.py`, which records it
  in `edl.json`.
- Placements are capped at 8 s, the length of a Veo clip; a longer slot plays the clip slightly slowed
  (never below 0.8×). Each clip is placed at most twice; `build_edl.py` prints the table and reports a
  PROBLEM if any clip goes over.
- `episodes/*/flow/*.mp4` is gitignored.

## Adjust a shot

Find the shot in `edl_table.md` (its note matches the comment in `build_edl.py`), then edit its line in
`build_edl.py`. The constructors are:
- `comp(start, "Ep01-…", row, note, offset=, rate=, props={…})` for any full-screen composition. `offset` is the
  number of seconds into the card at which the shot starts, `rate` is its speed, and `props` overrides its defaults.
- `foot(start, clip, …, trim=, rate=)` for stock footage. A clip that is too short is slowed
  automatically and reported.
- `photo(start, key, …, kb(s0, s1, x0, y0, x1, y1), grade="cold"|"night"|"dusk")` for a Commons photo.
  The Ken Burns move is scale plus a focal shift in %. Keep each shift within (scale − 1) / 2 × 100 % so no edge shows.
  Credits are NOT drawn on screen (they are in sources.md and the description).
- `flow(start, row, …)`, `black(start, …)` and `chapter(start, cid, title)`. A chapter dips to black.
- Overlays: `keyline(line)` (big serif line, word-timed), `kinetic(...)` (the cold-open type),
  `name(at, end, who, role)` (lower third), `hud(start, end, "Ep01-HUD-…", props)` and `dip(at, …)`.
  Cards over picture: `hud(start, end, "Ep01-Radio-…", {"background": "none"})` (radio calls),
  `punch(start, end, "2-5 WORDS", word_time, attribution, quoted=)` (quote punchline on the spoken word),
  `ovl(start, end, "StatOverlay"|"BarsOverlay"|"OxygenHUD"|"HypoOverlay", props)` (src/Overlays),
  `research(start, end, "Paal et al., 2016")` (the one short label a lens point gets) and
  `clock(start, end, "HH:MM", label, end_text=, altitude=, turnaround=)` (summit-day story clock).
  A shot with `xfade` dissolves from the previous one (the closing montage).

Start times are `A("narration line text", "word", edge="s"|"e", off=seconds)`. Each shot runs until the
next one starts. Rebuild, render stills around the change, then render.

## Editorial choices worth knowing

- **Clean screen (30 Oct)**: the episode sets `EpisodeFinishContext.clean`, which hides every source
  line, photo/map credit, footnote, "schematic" label and medical disclaimer in every card. Kept on
  screen: "Reconstruction", footage captions, the disputed-fact tags ("some recalled 2 pm", "4:15 or 4:31
  pm", "100–200 m", "according to Krakauer") and one short research label per lens point.

- **Credits roll is off** (`SherpaRoll` with `namesOnly`). The 14 names appear one at a time as each is
  spoken and hold through "…deserve to be remembered". Then comes the end screen. Photo, map and
  footage credits are not on screen (30 Oct): they are in sources.md and the description. To
  restore the roll, drop `namesOnly` and give the shot room.
- **End screen vs audio**: mix v6 runs 21 s after the last word (TAIL 21.0 in `sound/cues.py`), so the
  20 s end screen has sound to the end. The score cue MUS4 still ends ~8 s after the last word; the rest
  is the faint air floor. For music to the end, MUS4 must be re-rendered to the longer slot.
- **Mid-rolls**: black frames at 5:48.3–5:49.1 and 10:02.4–10:03.3 (place the ad breaks there). Dips to
  black are used only there and at the chapter and lens cards.
- **Key lines** (text over picture): "Not all of them would come back down.", "So he waited.",
  "Hall stayed.", "They let Weathers and Namba be.", "And high above him, Rob Hall was still alive.",
  "Nobody heard from Rob Hall again.", "He waited.", "And neither man made it home.", plus the
  cold-open kinetic type. "They weren't.", "Doug's not here.", "Late that afternoon, Beck Weathers stood
  up." and "What would you have done?" are left to their own cards.
- Three cards reuse existing components with new, script-sourced text: the Hutchison words at the Col,
  Lhakpa Chhiri's reasoning (a statement, "as Krakauer reported it") and Krakauer's "a classic act of
  triage". Check them against S1 at fact-check.

## Stock footage usage (creator's rule: each graded clip once, at its shots.md row)

Every graded clip in `renders/01-everest-1996/footage/` is used at most once. Footage is never looped or
reused to fill time. Gaps are filled with graphics, text beats, stills (each reuse with a different
crop, move and grade) and the AI rows.
- Clips cut from the same source file count as one footage source. A second use from a source must be a
  clearly different section, at least 3 minutes away. The four cases in the cut:
  - mountain trekkers: 3:51 and 11:07
  - crampons compilation: 4:07 and 10:20
  - globe/crampons compilation: 4:11 only. `summit_alpenglow` is recognisably K2, so it never goes under
    a line about Everest or "the summit", and it is not used.
  - mountain trial: `trial_establish` only. `trial_trail` (row 13) is not used, because it would sit
    41 s after `trial_establish`.
- `blizzard_overlay` is a looping compositing layer (snow screened over dark cards), not a shot. It is
  at 0:43, 8:08, 8:13, 8:22, 8:32, 8:41, 9:11, 9:40.
- The end screen plays `lukla_16x9_teaser` once, in the "Next episode" frame.
- Real footage replaced AI row 18 at the departure (3:01, `headlamp_night`). Row 18 now appears once, at
  "Higher up" (8:47).

| Clip | Source file (clips/) | At | Length | Speed | Shot |
| --- | --- | --- | --- | --- | --- |
| `backpack_approach` (+ caption) | backpack.mp4 | 0:37 | 6.3 s | 1.0 | 'one of Everest's most careful guides': a loaded climber from behind |
| `trial_establish` | mountain trial.mp4 | 0:55 | 2.6 s | 1.0 | Row 7a: the drone glide toward the peaks after the title |
| `map_hands` | paper map.mp4 | 1:20 | 3.7 s | 0.95 | 'Hall told his team it would probably be one in the afternoon' |
| `boudhanath_stupa` (+ caption) | bouddhanath stupa.mp4 | 1:56 | 6.7 s | 1.0 | 'He talked Hansen into trying again': back in Kathmandu |
| `amadablam_clouds` (+ caption) | everest timelapse.mp4 | 2:41 | 12.7 s | 0.9 | Re-hook: the weather building |
| `headlamp_night` (+ caption) | headlight.mp4 | 3:01 | 8.1 s | 1.0 | Departure: headlamps and gear at night (real footage in place of AI row 18) |
| `trekkers_queue` (+ caption) | mountain trekkers.mp4 | 3:51 | 10.0 s | 0.9 | Short-roping / the slope |
| `iceaxe_silhouette` (+ caption) | crampons and frost ice and more.mp4 | 4:07 | 3.6 s | 1.0 | 'an hour is everything': an axe biting into ice |
| `crampons_fixedrope` (+ caption) | globe and crampons and more useful.mp4 | 4:11 | 2.3 s | 1.0 | 'worried about the pace': crampons on the fixed rope |
| `summit_ridge` (+ caption) | summit.mp4 | 4:41 | 7.6 s | 0.9 | Krakauer leaves the summit |
| `storm_clouds_dark` | dark_timelapse.mp4 | 5:39 | 5.8 s | 1.0 | 'something else was changing': dark cloud building |
| `plane_approach` | plane.mp4 | 5:56 | 7.8 s | 1.0 | Not only mountains: the take-off |
| `blizzard_whiteout` | blizzard.mp4 | 7:06 | 6.3 s | 1.0 | Snow falling; 'should have provided a warning' |
| `clouds_peak_storm` | snow_blowing.mp4 | 7:55 | 12.5 s | 0.982 | 'Andy Harris was never found': cloud boiling over a peak (slowed to 0.982x to fill the slot) |
| `tent_frost_wind` | tent_wind.mp4 | 8:41 | 2.9 s | 1.0 | Left out on the ice: a tent in the wind (soft upscale, short cut) |
| `icicles_macro` | crampons and frost ice and more.mp4 | 10:20 | 2.6 s | 1.0 | 'caked in frost': ice, close |
| `trekkers_setout` (+ caption) | mountain trekkers.mp4 | 11:07 | 3.3 s | 0.8 | 'No one had strength to spare' (other section of the trekkers source, 7 min after the queue) |
| `heli_airborne` (+ caption) | helicoptor.mp4 | 14:12 | 5.0 s | 0.7 | Helicopter today, slowed about 1.5x |
| `milkyway_camp` | mily_way and more.mp4 | 15:27 | 3.0 s | 1.0 | 'And neither man made it home': night sky over a peak |
| `flags_slowmo` | prayers flag.mp4 | 15:53 | 9.6 s | 1.0 | Prayer flags (2x slow motion in the grade) |
| `porters_close` (+ caption) | mountain porters.mp4 | 16:12 | 3.9 s | 0.95 | 'The people who made the climb possible' |

`build_edl.py` uses only graded clips listed in `FOOT`. Files dropped into `clips/` are picked up only
after they are graded into `renders/01-everest-1996/footage/`, added to `FOOT` (with a caption in
`FOOT_LABEL` if people or a place are shown) and placed with `foot(...)`.

## Stills added in the edit (for sources.md)

These Wikimedia Commons photos were downloaded by the edit (no people from 1996, no identifiable people).
They are in `remotion/public/episodes/01/photos/`, at most 2880 px wide. They are listed in sources.md,
"Images and footage", and in the description; credits are no longer shown on screen.

| File | Commons page | Licence | Credit line on screen | Used at |
| --- | --- | --- | --- | --- |
| South Col / Everest, Base Camp, Hillary Step, Camp IV cloud inversion, Khumbu Icefall, ISS ×2, North Face | (already in sources.md) | as listed | as listed in sources.md | see `edl_table.md` |
| `everest-alpenglow-nasa.jpg` | https://commons.wikimedia.org/wiki/File:Alpenglow_on_Everest.jpg | CC BY 2.0 | Everest at sunset, 2012 · Photo: NASA Goddard Space Flight Center, CC BY 2.0 | 13:05 (6:20 pm) |
| `lhotse-sunset-acenotorious.jpg` | https://commons.wikimedia.org/wiki/File:Sunset_on_the_Lhotse_South_Face.JPG | CC BY-SA 3.0 | Lhotse South Face at sunset, 2015 · Photo: AceNotorious, CC BY-SA 3.0 | 11:25 |
| `gorakshep-startrail-samdesherpa.jpg` | https://commons.wikimedia.org/wiki/File:Gorakshep_and_startrail.jpg | CC BY-SA 4.0 | Star trails over Gorak Shep, 2019 · Photo: Samdesherpa, CC BY-SA 4.0 | 9:35 (4:43 am) |
| `everest-dusk-clouds-megaurab09.jpg` | https://commons.wikimedia.org/wiki/File:Mount_Everest_Peak_Rising_High_Above_Dusk_Clouds.jpg | CC BY-SA 4.0 | Everest above the clouds at dusk · Photo: Megaurab09, CC BY-SA 4.0 | 10:14 |
| `summit-camp-tirthakanji.jpg` | https://commons.wikimedia.org/wiki/File:Summit_camp_Everest.jpg | CC BY-SA 3.0 | A high camp below Everest, 2013 · Photo: Tirthakanji, CC BY-SA 3.0 | 4:11 |
| `pumori-clouds-argenberg.jpg` | https://commons.wikimedia.org/wiki/File:Pumori_Peak_in_clouds,_Nepal.jpg | CC BY 4.0 | Pumori in cloud, 2009 · Photo: © Vyacheslav Argenberg, CC BY 4.0 | 9:25 (2:46 am, Cotter on Pumori) |
| `lhotse-horrell.jpg` | https://commons.wikimedia.org/wiki/File:Lhotse.jpg | CC BY-SA 3.0 | Lhotse, 2009 · Photo: Mark Horrell, CC BY-SA 3.0 | 14:36 (Lhotse Face) |
| `everest-lhotse-makalu-sunset-nicholson.jpg` | https://commons.wikimedia.org/wiki/File:Everest_Lhotse_Makalu_sunset.jpg | CC BY 2.0 | Everest, Lhotse and Makalu at sunset, 2009 · Photo: Lindsey Nicholson, CC BY 2.0 | 7:49 (5:30 pm) |

The original nine stills were downloaded from the Commons API at the URLs in sources.md and scaled to at
most 2880 px wide. The thumbnail photo `everest-south-summit-goutam1962.jpg` was already in public/.
Still reuse now: Everest (south) ×4, Hillary Step ×4, Camp IV ×4, Base Camp ×3, Icefall ×3, all others
×1–2. Each reuse has a different crop, move or grade.

## Where more real footage would still help the pacing

The second batch (25 Oct) now fills the cold open (0:37), Kathmandu (1:56), the departure (3:01), the
pace (4:07–4:13), the pressure drop (5:39), Harris (7:55), the ice (8:41), frost (10:20) and "neither man made it home" (15:27). These moments still rest on a still or a card:

| # | Time | Beat (narration) | Now | Duration needed | Shot that would fit |
| --- | --- | --- | --- | --- | --- |
| 1 | 0:05 | "Rob Hall is standing on the highest point on Earth" | Everest still | 4 s | A summit plume streaming off a high peak in hard wind, no people (also the Flow row 1 territory) |
| 2 | 1:36 | "Doug Hansen was a forty-six-year-old postal worker from Seattle" | South Summit still | 7 s | A trekking trail in the Khumbu: porters or trekkers from behind, prayer stones |
| 3 | 2:09 | "A few minutes' walk down the glacier was a second team, Mountain Madness" | Base Camp still, tight | 8 s | Expedition tents on a glacier or moraine at dusk, lit tents, nobody close |
| 4 | 2:32 | "Remember his name… a month before he died" | Icefall still, 9 s | 6–9 s | The Khumbu Icefall: seracs, ladders, ropes (no faces) |
| 5 | 10:14 | "He found them. Twenty feet apart." | Dusk-cloud still | 4 s | Dawn light on an empty snowfield or col, wind-blown snow, no people, no bodies |
| 6 | 10:56 | "Deciding that nothing more can be done is another" | ISS North Col still, 10.8 s | 6 s | A slow move over a desolate snow saddle in flat light |
| 6b | 12:35 | "And high above him, Rob Hall was still alive" | Everest still at night | 6 s | A high ridge or summit at dusk or night that is not identifiably another mountain (the K2 alpenglow clip cannot be used here) |
| 7 | 13:05 | "At six-twenty that evening… patched him through to his wife" | Alpenglow still | 8 s | Dusk time-lapse on a high ridge; or a radio or satellite phone in a tent, no faces |
| 8 | 14:26 | "Weathers lost his right hand" / "And Lopsang Jangbu?" | Icefall still, 2.9 s | 3 s | The Lhotse Face or its fixed ropes from below |
| 9 | 16:03 | "Not just the guides… the climbers whose stories became famous" | Base Camp still, 9.3 s | 6 s | Base Camp bustle from a distance: tents, prayer flags, loads, nobody identifiable |

The AI placeholders (rows 1, 4, 43 and 52 recur) carry about 1:50 of the cut. When the Veo clips arrive,
the pacing in the storm (8:13–9:16) and at the col (10:07–12:27) will improve the most.
