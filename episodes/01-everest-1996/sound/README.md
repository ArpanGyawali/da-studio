# Sound design: episode 01, Everest 1996

The aim is intense and cinematic, never cheesy. The sound sits under a calm narrator, for a
35+ audience who often watch on TV. Dialogue comes first: every bed ducks under the voice, and
the big moments are made with **silence and a stopped clock**, not with noise.

> **Rough-cut audio: `mix/ep01_mix_final.wav`** (stems: `mix/stems/ep01_*_final.flac`, markers: `mix/markers_final.csv`). See "FINAL" at the end.
> v2–v5 are kept for A/B only.

Audio files are gitignored (`episodes/*/sound/**/*.wav|flac|mp3|ogg`). Only the code, the cue
sheet and the docs are tracked. Nothing here has been listened to by a person yet; every check
below is a measurement (see "Quality checks").

## Files

| Path | What it is |
| --- | --- |
| `make_sfx.py` | Seeded generator for the procedural library in `sfx/gen/`. Reproducible: the same seeds give the same files |
| `sfx/gen/*.flac` + `manifest.csv` | Channel-owned SFX library: 75 files, about 110 MB (v3 added PTT clicks, carrier chirps, a satellite-patch beep and line hiss, a paper map, and prayer-flag flutter), 48 kHz stereo 16-bit FLAC. Each file's length, loudness, seed and description is in `manifest.csv` |
| `sfx/rec/*.mp3` + `licences.csv` | 16 real recordings, all **CC0** (Freesound HQ previews, 13.7 MB). Every licence was checked on the sound's own page. Credits are in `../sources.md` under "Sound effects (licence + credit)" |
| `manual_downloads.md` | Full-quality CC0 originals to fetch after a free Freesound login (optional), plus the crampon gap |
| `timings.py` | Reads the narration timings (v2 `full_v2/timings_v2.csv` if it exists, else v1) into one absolute timeline |
| `cues.py` | **The design.** Every cue is anchored to a phrase of the narration, not a fixed time, so it re-times itself on any take. Writes `cue_sheet.csv` |
| `cue_sheet.csv` | Every cue: start/end (s), layer, file, gain dB, fades, ducking dB, loop, ramp, the anchors it came from, and *why* |
| `mix.py` | Renders the stems and the full mix, masters it, measures it |
| `mix.slurm` | Runs `mix.py` on a compute node (the full mix needs about 3.5 GB RAM): `sbatch mix.slurm` |
| `mix/ep01_mix_<v>.wav` / `.mp3` | Full mix with narration: 48 kHz 16-bit, −14 LUFS, ≤ −1 dBTP. The MP3 is 256 kbps, for listening |
| `mix/ep01_preview90_<v>.mp3` | 90-second check: the cold open, then the storm turn |
| `mix/stems/ep01_{dialog,ambience,drones,sfx,foley,music_placeholder}_<v>.flac` | Stems at mix level (master gain applied, limiter not applied). The foley stem is new in v3 |
| `mix/cue_sheet_v2.csv` | The v2 cue sheet, kept for A/B. `cue_sheet.csv` is now v3 |
| `music/score/compose_score.py` | **The original score** (v4): composes MUS1-MUS4 in code (seeded), writes MIDI, renders with FluidSynth + MuseScore_General, masters each cue. See "Score (v4)" |
| `music/score/MUS{1..4}_*.wav` / `.mp3`, `midi/`, `score_report.json` | The four cues (48 kHz stereo 24-bit, exact slot length, −23 LUFS-I), MP3s for listening, per-part and multi-track MIDI, measurements |
| `music/music_slots.json` | Which file plays in each slot (default: the score), with gain, offset, fades, ducking and the no-music zones. Swap in library tracks here |
| `candidates/` | The creator's 10 YouTube Audio Library candidates (MP3, gitignored) |
| `music/analyse_candidates.py` → `music/candidates_report.json` | Measures every candidate: key, tuning, tempo and beat stability, loudness curve, percussion, spectrum vs the voice band, stereo width |
| `music/prepare_library.py` → `music/library/*.wav/.mp3`, `library_report.json` | v5: phrase-aware re-cuts of the three chosen library tracks, fitted to their slots |
| `music/music_slots_v4.json` / `music_slots_v5.json` | The v4 (score only) and v5 (score plus three library cues) slot sets, kept for A/B |
| `music/music_slots_final.json` (= `music_slots.json`, the default) | **FINAL** music set: v4 score + MUS_STORM + the later, quieter MUS_CLIMB |
| `mix/ep01_mix_final.*`, `ep01_preview90_final.mp3`, `stems/*_final.flac`, `measure_final.json`, `markers_final.csv` | **FINAL mix: the audio for the rough cut** |
| `mix/ep01_mix_v5.*`, `ep01_preview120_v5.mp3`, `stems/*_v5.flac` | v5: score plus three library cues (climb, storm, Lopsang); the preview covers those three moments |
| `mix/ep01_mix_v4_score.*`, `ep01_preview120_v4_score.mp3`, `stems/ep01_music_v4_score.flac` | v4: the v3 mix plus the score, a 2-minute preview (setup, the Jan Arnold call into MUS3, the names to the end), and the music stem |
| `mix/markers_<v>.csv` | Music slots, impacts and signature moments with 30 fps timecodes, for markers in the editor |
| `mix/measure_<v>.json` | The measurement report |

## The library (`sfx/gen/`)

Everything is synthesised from noise and oscillators: there are no samples and no third-party audio.
- **Beds and loops** are normalised to −23 LUFS. **One-shots** are normalised to −1 dBFS peak.
- **Loops** are seamless. Noise beds are cross-faded tail into head, and tonal beds use whole cycles per loop.

| Family | Files | How it's made |
| --- | --- | --- |
| Wind | `wind_calm_01-02`, `wind_gusty_01-02`, `wind_storm_01-02` (75 s loops), `wind_dying_01-02` (80 s, storm fading to nothing) | Filtered white noise shaped by a time-varying spectral envelope with these layers:<br>• low rumble<br>• body band whose centre rises with wind speed<br>• spindrift hiss<br>• 4 narrow whistle/howl resonances that drift and only sing in strong gusts<br>Gusts are random events (attack 1–3 s, decay 2–6 s) on a drifting base. Left and right have their own noise, with a shared low end and a gust that travels across the image |
| Room / silence | `roomtone_01`, `altitude_silence_01-02` | Dark pink room tone, no hum. "High-altitude silence" is the wind model at very low speed, low-passed at 900 Hz: air movement only, no tonal or high content |
| Radio | `radio_squelch_open_01-04`, `radio_squelch_close_01-04`, `radio_static_bed_01-02` (30 s loops), `radio_crackle_bursts_01-03` | Band-limited noise at 300–3,400 Hz, softly saturated:<br>• **Open:** key-up click and burst<br>• **Close:** squelch tail<br>• **Static bed:** multipath flutter and light crackle<br>• **Crackle bursts:** Poisson impulse bursts |
| **Clock tick (signature)** | `clock_tick_01-04` (single ticks), `clock_tick_loop_060/075/090bpm`, `clock_tick_accel_stop_01-04` | A deep, tight mechanical tick:<br>• 0.7 ms click<br>• five damped modes (162 Hz–4.9 kHz)<br>• a 62 Hz sub thump with a short pitch drop<br>• a small room<br>Tick and tock alternate. Each accelerating file ends on a heavy last tick and then a dead stop; the stop time is in `manifest.csv`:<br>• `accel_stop_01`: 60→190 bpm, 12 s<br>• `accel_stop_02`: 60→200 bpm, 20 s<br>• `accel_stop_03`: 75→180 bpm, 8 s<br>• `accel_stop_04`: 90→210 bpm, 16 s |
| Drones | `drone_tension_01-02` (41.2 / 36.7 Hz with 0.35 / 0.25 Hz beating), `pad_dark_01-02` (D minor add9, B♭ minor) | Sine pairs that beat slowly, plus octave and fifth. These are saturated so a TV speaker hears their harmonics. A breathing noise band and detuned band-limited saws sit under a slowly moving low-pass |
| Pulse | `pulse_heart_55bpm` (loop), `pulse_heart_slowing` (60 → 30 bpm and fading, 50 s, for the hypothermia lens) | Lub-dub of pitch-dropping sub thumps, plus a little reverb |
| Risers / swells / impacts | `riser_03s/05s/08s`, `reverse_swell_01-02`, `impact_sub_01-03`, `impact_soft_01` | **Risers:** noise sweep 180 Hz→7 kHz, gliding saturated tone, tremolo 2→16 Hz, with a hard end on the beat.<br>**Reverse swells:** a reversed reverb tail.<br>**Impacts:** a sub sweep (95→32 Hz), a thud and a dark tail. The soft variant has no transient |
| Oxygen | `oxygen_regulator_breath_loop_01` (≈19 breaths/min), `oxygen_click_01-03` | Demand-valve click and hiss on the inhale, mask-muffled breath, and a rubbery exhale-valve flutter |
| Tent | `tent_flap_01-02` | Irregular fabric flaps (4–18 a second, following gust intensity) with occasional taut snaps, over gusty wind. The real recording `tent_fabric_heavywind` is used in the mix instead; keep these as spares |

Re-run with `$PY make_sfx.py` (about 6 min on one CPU), or one family with `$PY make_sfx.py wind`.
Here `PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python` (numpy, scipy,
soundfile, pyloudnorm).

## The real recordings (`sfx/rec/`), all CC0

These cover gas-mask breathing, boots on snow and ice, tent fabric in heavy wind, carabiners and gear,
a helicopter flyby and UH-1 approach, and ice cracks. The full table with authors and URLs is in
`../sources.md` ("Sound effects (licence + credit)"). They are 128 kbps previews: fine under a voice,
but the full-quality originals are better if a sound ends up exposed (`manual_downloads.md`).
`mix.py` levels them to −23 LUFS on load.

**Gap: real crampons.** No CC0 or public-domain crampon recording exists on Freesound or Commons.
Record your own (below).

## The cue design (`cues.py` → `cue_sheet.csv`)

| Moment | Sound |
| --- | --- |
| Cold open | Summit wind. The **signature tick accelerates** under "one o'clock is our turnaround time…" and **stops dead with the wind** on "It's now two-ten" (impact 1). Then a low tension drone under "Hall has a choice… four people on his team will be dead". Wind only under the title card |
| Setup | Thin wind. Music slot 1. Reverse swell and drone on the re-hook ("Over the next thirty-six hours…") |
| Climb | The wind on the Col falls away on "suddenly dropped", leaving a calm night.<br>• **Tick at 60 bpm** under the 11:35 pm departure (HUD).<br>• Regulator click on "clipped on their oxygen", then mask breathing and boots as the 33 set out.<br>• Tension drone builds by 8 dB over about 2.5 min.<br>• **Tick at 75 bpm** and gear clinks under "nearly an hour" (stopwatch card) |
| Decision point 1 | Tick at 75 bpm from "At one-seventeen", 90 bpm from "Either way, at two-ten".<br>• **Accelerating tick (90→210 bpm)** plus a heartbeat under "just in sight" (radio card) and the Hansen backstory.<br>• **Everything stops dead on "So he waited."**<br>• Then a dark pad. The storm starts far off under the hook, and a riser cuts into **mid-roll 1** |
| Lens 1 | Room tone. Music slot 2. One bar of tick on "Close to the goal. Behind the clock." Regulator breathing on "a brain short of oxygen" |
| The turn | Snow and rising wind, tension drone, radio cards (4:15/4:31 call, Harris breaking in).<br>• **Beds out, boom on "They weren't."** (impact 2).<br>• Cotter's calls.<br>• Reverse swell into **FULL STORM** on "Then the storm arrived in full", with tent fabric hammering in the whiteout. It eases when "the sky cleared around midnight", then the storm returns for Boukreev and Fischer, with a dark pad under Lopsang's words.<br>• Night: slow 60 bpm tick, radio crackle "broken transmission", static under "Keep moving!", the 4:43 call, and "Doug's not with us anymore; Doug's not here" with **impact 3 after the words**.<br>• (v2: drone and riser into **mid-roll 2** on the first-light hook) |
| Triage / lens 2 | Dawn wind and torn tent fabric. Heartbeat under "He found them…". Dark pad under the triage call. In the lens, the heart **slows from 60 to 30 bpm** under "the heart can slow to half…".<br>**Near-silence** (faint air only, about 22 dB under the voice) from "They made the call…" through "Late that afternoon, Beck Weathers stood up." |
| Aftermath | Low drone returns ("Rob Hall was still alive"). Wind and boots for the rescue climb, and the radio on the thermos line.<br>• **Jan Arnold call: faint radio hiss only**: no wind, drones or music.<br>• **Soft** boom after "Nobody heard from Rob Hall again" (impact 4).<br>• `wind_dying` and music slot 3 under the north side and the eight names, with no impacts.<br>• Real helicopter flyby under the Madan K.C. rescue. Quiet pad for Lopsang |
| Close | Calm wind. Drone and the **2:10 tick reprise** under "It's two-ten P.M.… You can go down. Or you can wait." Then a **dead stop with one heavy tick**, and the question lands in silence. Wind fills the 3 s pause. Music slot 4 and `wind_dying` to nothing under the fourteen names (no impacts) and the end screen (8 s tail) |

**Impacts (4):** "It's now two-ten", "They weren't.", "Doug's not here", and "Nobody heard from
Rob Hall again" (the soft one).
**Risers:** one into each mid-roll hook. Mid-roll 2's riser only plays on v2, which has the
first-light hook.
**Radio:** squelch open, then static, then squelch tail, under every radio line. This matches the
`Ep01-Radio-*` cards: JustInSight, Oxygen, KeepMoving, DougNotHere and Thermos. The 4:43 am call and
Cotter's "leave Hansen" get the same treatment. JanArnold gets hiss only.

## Music slots (v3 leaves them empty; v4 fills them with the original score, see "Score (v4)")

The silent `music_placeholder` stem and `mix/markers_*.csv` mark these spans. Search the **YouTube
Audio Library** (Studio → Audio Library; filter "Attribution not required" and no vocals).
Keep the music about 18–22 dB under the voice; −16 dB on the clip in Resolve is a good start.

| Slot | Where | Mood | Search terms |
| --- | --- | --- | --- |
| 1 | Setup: "In the spring of 1996" → "a month before he died" | Restrained, curious, slow pulse, low strings or piano, no big melody | "documentary", "cinematic ambient", "calm suspense"; Mood: Dark or Calm |
| 2 | Lens 1: "So why would the most careful guide…" → "…short of oxygen" | Analytical tension without threat; a minimal synth or piano ostinato | "cinematic tension", "minimal", "pulse", "thriller ambient"; Mood: Dark |
| 3 | After "Nobody heard from Rob Hall again" → "…bring him home" | Grief: sparse, slow piano or solo cello, lots of space | "sorrowful piano", "sad", "melancholy", "requiem"; Mood: Sad |
| 4 | "There's one last thing worth remembering" → end screen | Reflective, warm, quietly hopeful; resolves at the end | "reflective", "hopeful piano", "emotional ambient", "memories"; Mood: Calm or Inspirational |

Do not put music under the Jan Arnold call, the "So he waited" stop, or the Weathers near-silence.
Vary the tracks from episode to episode, because the house rules ask that videos never sound near-identical.

## Re-running

```bash
cd episodes/01-everest-1996/sound
PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python
$PY make_sfx.py                    # library (only if you change the generator)
$PY cues.py                        # cue_sheet.csv from the current narration (v2 if present, else v1)
sbatch mix.slurm                   # stems + mix + preview + measure (about 2-3 min)
sbatch mix.slurm --keep-cues       # after hand-editing cue_sheet.csv (re-running cues.py would overwrite it)
sbatch mix.slurm --v1 --dev        # dev run on v1: mp3s and the report only
```

**Your own narration:** export a timings CSV in the v2 shape (columns `start`, `end`, `text`,
`kind` = line/pause/midroll; absolute seconds), point `timings.py` at it, and re-run. The cues re-anchor
to your words.

**Tuning:** change a cue's `gain`/`duck`/fades in `cues.py` (each cue has a one-line *why*), or in
`cue_sheet.csv` followed by `--keep-cues`.

## Importing into DaVinci Resolve / CapCut

**Resolve.** Put the picture edit on V1, then:
1. Import the 5 stems from `mix/stems/` onto 5 audio tracks, all starting at 00:00:00:00. They are
   sample-aligned with the narration.
2. Set every track fader to 0 dB. The stems carry the master gain but not the limiter, so their sum is
   the mix before limiting.
3. Put a limiter on the main bus (ceiling −1 dBTP). Check with Fairlight's Loudness meter that you are
   around −14 LUFS integrated.
4. Add the music on its own track at the marker spans (`markers_*.csv`; place the markers by hand from
   the timecode column).
5. If you cut or move narration in the edit, re-time by moving the stems with it. Or export your final
   narration timings and re-run `mix.py`, which is the better route.

Alternatively, drop in `ep01_mix_<v>.wav` as one finished track (no music) and add the music on
top, with the music ducked under the voice.

**CapCut.** Import the stems as separate audio tracks from 0:00, volume 0 dB. CapCut has no true-peak
limiter, so keep the music low, export, and check the exported file's loudness (`mix.py`'s `measure`
code, or any LUFS meter).

**YouTube:** upload with the mix at −14 LUFS / −1 dBTP. YouTube will not turn it down much. If the AI
narration stays in, tick "altered or synthetic content".

## Quality checks (measured, not listened)

`mix/measure_<v>.json` reports these checks:
- **Loudness and peaks:** integrated loudness and true peak (4× oversampled) of the mix and of each stem.
- **Limiter and clipping:** limiter gain reduction and clipped samples.
- **Under speech:** the loudest 3 s short-term loudness of the beds in windows that are at least 70 % speech. The rule is ≤ −20 LUFS-S, and the cues responsible for each window over −22 are listed.
- **Ducking:** depth reached during speech.
- **Silence windows:** bed loudness in the windows meant to be silent: Weathers, the Jan Arnold call, the dead stops, the mid-roll break, and the pause before the question.

### Results, v2 narration (`FULL_everest_1996_story_v2.wav`, 1026.4 s; mix 1034.4 s)

| Check | Result |
| --- | --- |
| Mix | **−14.03 LUFS** integrated, **−1.26 dBTP** (ffmpeg ebur128 cross-check: −14.0 LUFS, −1.2 dBTP; MP3 the same). Limiter at most 3.5 dB of gain reduction, 0 clipped samples. LRA 3.9 LU |
| Dialogue chain | HPF 60 Hz → leveller 2:1 (at most 5.5 dB, evens out the loud suspense lines) → compressor 4:1 (at most 8 dB, peaks only) → peak limiter (at most 5.9 dB) → −16 LUFS. The TTS take had 23 dB between its loudness and its peaks; without this the master limiter had to work 8 dB |
| Stems (integrated / true peak) | dialog −13.9 / −1.1 · ambience −33.0 / −8.4 · drones −33.7 / −8.7 · sfx −27.0 / −3.7 |
| Beds under speech (rule ≤ −20 LUFS-S) | **Pass: loudest −21.5 LUFS-S** (at the accelerating tick into "So he waited", then the cold-open drone). Median −34.2, about 20 dB under the voice |
| Ducking | Reaches 96 % of full depth during speech: ambience about −11.5 dB, drones −9.6 dB, ticks −3.8 dB. 300 ms attack, 1 s release, 120 ms look-ahead |
| Near-silence: Weathers stands up | Beds at most −35.4 LUFS-M (median −36.8), about 22 dB under the voice |
| Jan Arnold call (hiss only) | At most −36.5 LUFS-M (median −40.1) |
| Dead stops: "It's now two-ten", "So he waited" | Median −46 / −47 LUFS-M. The maximum is the final tick or the impact tail |
| Mid-roll 1 break | −46.4 LUFS-M (air floor only) |
| Library loops | Seam jump below the loop's own 99.9th-percentile sample step for every bed. Drone, pad and silence loops were fixed to filter periodically |

## Record your own (Kathmandu)

Authentic sound you own beats anything here. Recording it yourself also counts as the creator's own
work, which helps against YouTube's "reused or AI content" judgement. On a phone, use a voice-memo
app in uncompressed or WAV mode, with a furry windshield or a sock over the mic:
- **Mask breathing:** breathe hard (after stairs) through a ski mask, a buff, or any full-face mask.
  Record 2 min close-mic in a quiet room, mixing slow and fast breaths.
- **Boots on hard ground:** mountaineering boots on frozen or packed gravel at dawn, on a stone stair,
  and on a gravel road. Record 30 s each at three paces, mic at knee height. Add crampons or
  microspikes on concrete or ice if you can borrow them (this fills the crampon gap).
- **Gear:** pack buckles, zips, a carabiner clipping a rope, a trekking pole on rock. Record 10 s
  each, close.
- **Wind and fabric:** prayer flags in wind on a rooftop (Swayambhu or Boudha mornings), a tent or
  tarp in a gust, and a jacket hood flapping. Shield the mic from direct wind; you want the sound of
  wind on things, not on the mic.
- **Room tone:** 60 s of silence in your recording room for each session.

Drop the files in `sfx/rec/` named `<category>_<what>_own.wav`, and point the cue in `cues.py` at
them, for example `rec("breath_mask_own")`. Then re-run.

## CHANGES v2 → v3 (25 Oct, creator feedback: "the recorded sounds fade into the background")

v2 files are untouched for A/B: `mix/ep01_mix_v2.*`, `stems/*_v2.flac`, `mix/cue_sheet_v2.csv`.
v3 is `mix/ep01_mix_v3.wav` / `.mp3`, `ep01_preview90_v3.mp3` and `stems/*_v3.flac`, which add `ep01_foley_v3.flac`.
The preview is 84 s, focused on foley: the queue, then the oxygen cache, then the South Col night, then the helicopter.
Re-run with `sbatch mix.slurm --tag v3 --preview foley`.

**What stayed the same:** every wind, drone, tick, impact, riser and silence cue and its gain. Mix −14.03 LUFS / −1.26 dBTP
(ffmpeg cross-check −14.0 / −1.2). Beds under speech at most −21.6 LUFS-S (pass). The silence windows are unchanged: Weathers at most −35.4 LUFS-M,
Jan Arnold at most −34.0 (the patch beep is the maximum; the hiss median is −41.5).

### New foley layer and its own stem (`layer=foley`, `fx` column)
All recordings and close-up sounds moved out of the `sfx` layer (v2 cues S01–S10 were removed) into 35 foley cues, FL01–FL35.

**Per-file chain** (`mix.py` `foley_chain`, by fx class):

| Step | What it does |
| --- | --- |
| High-pass | breath 110 Hz, steps 70, metal 280, fabric 90, ice 60, heli 30, paper 200 |
| Presence EQ | steps +4 dB at 3.5 kHz and +2 dB at 180 Hz; breath +3 dB at 1.4 kHz and −2 dB at 220 Hz; metal +4 dB at 5 kHz; fabric +3 dB at 2.5 kHz; ice +3 dB at 3 kHz; heli +3 dB at 80 Hz and +2 dB at 1.8 kHz |
| Expander | Up to −12 dB below the file's level; cleans the hiss of the quiet previews |
| Transient snap | Up to ×2.2 on attacks (steps 0.8, metal and ice 0.6, fabric 0.5) |
| Compression | 2–3:1 |
| Normalise | **Active-loudness normalise to −18 LUFS-M** (90th percentile). v2 normalised integrated loudness to −23 LUFS, which buried sparse sounds and the three quiet previews |

**Per-cue rendering:**
- Close-mic image: side reduced to 50 %, then the cue is panned to match the on-screen action.
- Varispeed start/end rates, so no loop repeats exactly.
- The steps class adds a **synthesised low crunch under every detected footfall**, for weight.

**Ducking under speech:**
- Foley ducks only −3 to −5 dB; one-shot hits and accents don't duck at all. In v2 the recordings ducked −6 to −12 dB, like beds.
- **Voice guard:** wherever words are spoken, foley is held at least 9 dB under the voice (momentary loudness). Each cut is instant and recovers over about 600 ms, so foley rises in the gaps between lines.
- **Foley bus limiter:** −8 dBFS before the master, so the snap doesn't eat the master's headroom.

**Unmasking the beds (carve):** while a foley cue sounds, ambience and drones dip up to 6 dB in that cue's band and 2.5 dB broadband, following the cue's envelope. The bands are:

| Class | Band |
| --- | --- |
| Steps | 2–6 kHz |
| Breath | 0.3–3 kHz |
| Metal | 3–8 kHz |
| Fabric | 1.5–5 kHz |
| Ice | 1.5–6 kHz |
| Heli | 40–120 Hz + 1–3 kHz |
| Paper | 2–7 kHz |

**Level change for the same moments.** Each cue was rendered alone, before the master gain and the guard. The figures are median / peak momentary loudness:

| Moment | v2 cue | v3 cue | Change |
| --- | --- | --- | --- |
| Mask breathing, departure | S02 | FL06 | +2–5 dB, after the gain was raised back to −11 |
| Boots leaving camp | S03 | FL07 | +12.9 / +6.0 |
| Gear clink, queue | S04 | FL09 | +13.3 / +11.5 |
| Tent fabric, storm | S06 | FL21 | +10.2 / +9.4 |
| Ice cracks | S07 | FL25 | +26.6 / +28.8 |
| Tent at dawn | S08 | FL26 | +3.4, then +3 dB more on the gain |
| Boots, rescue climb | S09 | FL29 | +9.7 / +6.4 |
| Helicopter | S10 | FL32 | +8.8 / +4.5 |

### Foley cues, anchored to the shots

| Cue | Moment / shot | Source → treatment | Gain / duck |
| --- | --- | --- | --- |
| FL01 | Paper map (row 9a) on "Pick a turnaround time" | new generated `paper_map_01` | −9 / −3 |
| FL02 | Karabiner screws shut in the gap after "Stick to it." (the rule locks) | karabiner_screw, metal, pan +0.25 | −8 / 0 |
| FL03 | Moraine trail drone shot (row 13), "A few minutes' walk…" | hardsnow_crunch, steps + thump, pan −0.3 | −13 / −4 |
| FL04, FL05 | Carabiner clip + valve click on "clipped on their oxygen" | carabiner_harness / oxygen_click | −9 / −2, −9 / 0 |
| FL06, FL07 | Mask breathing and boots as the 33 set out (row 18) | gp5 breath, rate 0.95→1.0; mountainboots, pan +0.3 | −11 / −4, −12 / −4 |
| FL08–FL11 | Queue (row 24): shuffling boots (rate 0.9), rope clinks, gasps (rate 1.0→1.08), karabiner in the pause after "an hour is everything" | icysnow / climbing_clink / gasmask gasps / screw | −10, −12, −12 / −3 to −4; −8 / 0 |
| FL12–FL14 | Summit ridge 2:10: breathing **speeds up** (rate 0.95→1.25, +5 dB ramp) with a rawer second layer (1.0→1.15, +3 dB), **cut dead on "So he waited"**; an ice-crack accent in the gap before "Either way, at two-ten" | gp5, heavy_cold, ice_crack_foley | −15, −16 / −4; −11 / 0 |
| FL15 | "A brain short of oxygen" (row 38 gauge) | regulator loop | −11 / −4 |
| FL16–FL19 | Oxygen cache: regulator hiss under the diagram (rate 1.0→1.1), valve click in the 1 s pause before "They weren't.", **a gasp in the clear after it**, then a closing click | regulator loop, oxygen_click_02/03, gasmask gasp | −16 / −4; −7, −6, −9 / 0 |
| FL20 | Slow ice crack in the pause before "Then the storm arrived in full" | ice_slowcrack | −8 / 0 |
| FL21, FL22 | South Col night schematic (row 45): **tent fabric hammering** (pan −0.25), with hard synthesised snaps opposite (pan +0.45) | tent_fabric_heavywind, tent_flap_01 | −13, −15 / −4 |
| FL23, FL24 | Staggering boots into camp (rate 0.82); Boukreev's hard breathing, no oxygen | hardsnow_crunch, heavy_cold | −8, −11 / −4 |
| FL25 | Ice cracks after "left out on the ice" | ice_cracking | −9 / 0 |
| FL26–FL28 | Dawn (row 52): torn tent fabric; boots going out onto the Col; small ice crack before "He found them." | tent_wind_inside, mountainboots, ice_crack_foley | −7, −9 / −4; −11 / 0 |
| FL29–FL31 | Rescue climb toward Hall: boots and breath until "The wind stopped them"; bottle/thermos clink in the gap | icysnow, gasmask, carabiner_harness | −13, −14 / −4; −9 / 0 |
| FL32 | Helicopter (rows 63–64): **distant → close pass on "no place for us to land" → away**, rate 1.05 | heli_flyby_close, heli EQ | −12 / −5 (v2: −6 / −12, un-treated) |
| FL33 | Prayer flags slow-motion (row 67): gentle flutter in the 3 s pause and after | new generated `flag_flutter_01` | −8 / −5 |
| FL34, FL35 | Porters on the moraine path (row 67a), two walkers, panned apart | hardsnow_crunch, mountainboots | −12, −13 / −4 |

### Radio and satellite patch (historically plausible: 1996 VHF handhelds + a base-camp satellite patch; no beeps on the VHF, no voices)
- **Every radio call** now has these parts, with variants rotating per call:
  - A push-to-talk key-up click plus a short carrier rush (`radio_ptt_key_01-06`, −13 to −15 dB). It **finishes 0.12 s before the line**, so it never sits on a word's onset.
  - The static bed (offset varied per call).
  - An unkey click plus a short squelch tail (`radio_ptt_unkey_01-06`, −14 dB). Every other call also gets the longer v2 squelch (−18 dB).
  - A brief carrier chirp (`radio_carrier_chirp_01-03`, −21 dB) on three calls: 2:30 pm, 4:43 am and the thermos call.
  - The v2 squelch-open bursts that overlapped the first word were removed.
- **Jan Arnold call:** the v2 radio static bed (RC10, −21 dB) is replaced by a **satellite-line hiss** (`satphone_line_hiss_01`: 300–3,400 Hz, hollow 31 ms echo, faint warble and dropouts) at −22 dB. A **soft two-tone patch beep** (`satphone_patch_beep_01`, −32 dB) sits in the gap *before* "Hi, my sweetheart". Still no wind, drones or music.
- The same patch signature is wired to a line starting "At five A.M." (RC12/RC13). That line is not in the v2 script, so these cues are skipped.

### Measured (v3, `mix/measure_v3.json` → `foley`)

| Check | Result |
| --- | --- |
| Foley stem | −31.6 LUFS integrated, −3.2 dBTP; momentary up to −16.6 LUFS-M; median −32.2 LUFS-M in speech gaps |
| Foley vs beds while foley plays | Median +0.8 dB, p90 +9.8 dB. Beds are also carved by up to 6 dB in the foley band, which a broadband number does not show |
| Foley vs dialog while words are spoken | Median −20.1 dB, p95 −11.4 dB, **max −9.0 dB**. 0 of 1,264 windows above −8 dB (rule: at least 8 dB under) |
| Voice guard | Cuts 4.6–14.1 dB on 23 occasions, mostly the breathing and storm fabric under dense lines |
| Foley bus limiter | At most 3.7 dB of gain reduction |

## Score (v4): original music owned by the channel

Four cues composed in code for this episode (`music/score/compose_score.py`, seed 1996). They do not
imitate or quote any existing piece or film score. **Nobody has listened to them yet**: everything
below was checked by measurement (pitch content, MIDI timing, loudness, spectrum), not by ear.

### The leitmotif: "the way down"
A five-note channel motif, written to come back in later episodes in new arrangements.

| | |
| --- | --- |
| Notes (in E) | **E4 – B4 – A4 – F#4 – E4** (transpose freely; MUS1/MUS3 use the octave above) |
| Intervals | +7 (perfect fifth up), −2, −3, −2 semitones |
| Rhythm (4/4) | eighth-note pickup, dotted quarter (on the downbeat), eighth, quarter, half or longer |
| Idea | a leap up to the summit, three falling steps for the descent ("getting down is the trick") |
| Forms | **hint**: notes 1–3 only, stopping on the 4th degree, a question (MUS1) · **broken**: notes 1–4 scattered across the pauses, the tonic never arrives (MUS3) · **complete**: all five, harmonised C – D – E major (♭VI – ♭VII – I), the resolution (MUS4) |
| Future use | keep the interval shape and the long second note. Change key, instrument and harmony per episode, so episodes never sound identical |

### Keys and tempos (fit with the drones and the tick)
Everything is in the E region, so it never clashes with the drones (`drone_tension_01` E1 41.2 Hz,
`drone_tension_02` D1 36.7 Hz). Each cue that runs into a drone ends on a chord containing D: MUS1 and MUS2 end on Em7.
Tuning is A = 440 Hz equal temperament, so E1 is 41.20 Hz, the same as the drone.

| Cue | Slot (s) | Key / harmony | Tempo | Instruments | Where the moments land |
| --- | --- | --- | --- | --- | --- |
| MUS1 setup | 49.60–161.69 (112.09 s) | E dorian: Em9 → Cmaj7 → D6/9 → Em → Cmaj7 → Am9 → Em → Cmaj7 → D6/9 → Em7 | 75 bpm (a tick tempo); the bar grid puts downbeats in the pauses after "Stick to it." and "…get back down alive." | Contrabass and cello (low open fifths), slow strings (soft, high), piano. Pulse: a soft low piano root every bar, with pizzicato on beat 3 from the second team onward | Motif **hint** E5–B5–A5 in the pause after "…get back down alive." (pickup 95.6 s, B at 96.0 s) and after "…two thousand dollars." (pickup 151.6 s). A soft high piano "droplet" answers the narrator in every other pause. String lift on each hint. Decrescendo to Em7 under "…a month before he died", gone before the re-hook swell |
| MUS2 lens 1 | 351.28–424.44 (73.16 s) | E minor, suspended: Em9, Cmaj7, Am9, Bsus4, G, Em7. Tension without threat, nothing resolves | 60 bpm, **phase-locked to the K07 tick** (beats fall on every tick; MIDI onsets within 21 ms of the grid) | Piano ostinato (a constant B4 anchor alternating with a moving upper note), synthesised sub pulse on beats 1 and 3 (chord root, octave 1), air pad (detuned saws, low-passed), cello, soft high strings | Quarters at first, eighths from "Safety researchers…", back to quarters on "Planes on schedule?". **The tick bar** ("Close to the goal. Behind the clock."): the sub pulse stops and the ostinato plays only the off-beats between the ticks. **Swell** across "That's when good people keep going", landing on a C add9 chord on the last tick in the 1.5 s pause (392.6 s). The ostinato thins under "…a brain short of oxygen" and ends on Em7 as the D drone comes in |
| MUS3 the eight | 810.31–840.55 (30.24 s) | E minor: Em → Cmaj7 → Am(add9) → Em | Rubato around 60 bpm | Solo cello (low, long notes), fragile high piano, an almost inaudible string halo | Motif **broken**: E5 and B5 in the pause after "Nobody heard from Rob Hall again" (it starts 1.5 s after the line, after the call and the soft boom), A5 in the pause before "They had radioed…", F#5 after "None of them came down." The tonic never comes. Cello line G2 → F#2 → E2, then a rising fifth E2–B2 in the gap after the eight names. It settles on E2 after "…bring him home", where the piano answers with B4, not the tonic. Faded out by 840.55, as the Madan K.C. line starts |
| MUS4 names + credits | 952.77–1034.45 (81.68 s) | G major and E dorian: Cmaj7, G/B, Am7, Em7, Dsus2–D, then G after the last name, ending in **E major** | Rubato around 60 bpm | Slow strings, cello, contrabass, piano | Chords change in the pauses: after "…matter of respect", "…made the climb possible", and after Ngawang Norbu, Chuldum, Tashi Tshering and Ngawang Sya Kya. One soft high piano note follows every other name. **String swell and a partial resolution to G** in the pause after the last name ("Big Pemba", 1014.2 s). Then the **complete motif** in the 8 s after "…deserve to be remembered", piano E4–B4–A4–F#4–E4 over C – D – **E major (add9)** at 1030.2 s, ringing into the end-screen fade |

### How it is made
- **Notes:** written in Python. Times come from `cue_sheet.csv` (the MUS spans and K07) and from
  phrase anchors in `timings.py`, so a re-timed narration re-aligns the swells, motif notes and chord
  changes. Re-run `compose_score.py`.
- **Humanising:**
  - per-note timing: SD 8 ms for piano, 15–20 ms for strings, clipped to ±30 ms
  - velocity ±4, length ±4 %
  - rolled piano chords
  - the sustain pedal re-pedals on each harmony change
  - string swells drawn on CC11
- **Rendering:**
  - FluidSynth 2.6.1 (conda-forge, in the node22 env) renders each part dry (its own reverb and chorus off) at 48 kHz float.
  - MUS2 adds two synthesised layers (sub pulse, air pad).
- **Per-cue master:**
  - Each part is levelled, then sent to a synthetic stereo hall (RT60: MUS1 2.6 s, MUS2 2.0 s, MUS3 3.4 s, MUS4 3.0 s; highs decay faster).
  - HPF at 30 Hz.
  - **Voice-pocket EQ:** −3 dB at 2.5 kHz and −1.5 dB at 250 Hz.
  - 2:1 compression (at most 1–3 dB).
  - The cue carries its own musical fades, ending inside its slot.
  - Normalised to −23 LUFS-I and at most −3 dBTP (measured −8.5 to −9.3), at the exact slot length to the sample.
- **Voicing under words:** low strings and bass sit under the voice. Piano and high strings sit at 0.5–1 kHz at low velocity.
  The busy material (motif notes, droplets, swells) is placed in the pauses.

### SoundFont and licence
- **MuseScore_General.sf2 v0.2**, from https://ftp.osuosl.org/pub/musescore/soundfont/MuseScore_General/.
  The licence was checked in `MuseScore_General_License.md` in that folder on 25 Oct 2026: **MIT**.
  - Authors: S. Christian Collins, adapting FluidR3Mono (Michael Cowgill) and FluidR3 (Frank Wen).
  - The Grand Piano preset is AKAI "Splendid Grand" samples, **public domain** per `MuseScore_General_Sample_Sources.csv`.
  - The cello, contrabass, slow strings and pizzicato are FluidR3 samples (MIT).
- **Storage:** outside git, in `data/raw/soundfonts/` (gitignored, 216 MB, sha256 `ee51d2c4b1525e70f19a45909c4fd7a2e26d91d115fa89dbf5a6bc413d8b9bf3`), next to the licence, readme and sample-sources files.
- **Credit:** the credit line is in `../sources.md`.
- **Ownership:** the music rendered with it belongs to the channel. MIT only asks that the notice travels with the SoundFont file itself.

### Re-running
```bash
cd episodes/01-everest-1996/sound/music/score
/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin/python compose_score.py        # ~40 s, all four (or: ... MUS3)
cd ../..
sbatch mix.slurm --keep-cues --tag v4_score --music --music-config music/music_slots_v4.json --preview score   # v4 (score only)
sbatch mix.slurm --tag v3 --preview foley                                              # v3 is unchanged without --music
```
`compose_score.py` needs mido and FluidSynth, which are in node22 (see `requirements.txt`). `mix.py` still runs in the chatterbox env.

### Swapping in library tracks
1. Put the YouTube Audio Library candidates in `music/candidates/`.
2. In `music/music_slots.json`, point a slot's `file` at a candidate, for example `"music/candidates/Track.mp3"`. Then set:
   - `gain_db`: library tracks are usually −14 to −16 LUFS, so start at about −14. The score cues are −23 LUFS, so they use −5.
   - `offset_s`: where to start inside the track.
   - `fade_in_s` / `fade_out_s`: 2–3 s.
   - `loop`: only if the track is shorter than the slot.
3. Re-run `sbatch mix.slurm --keep-cues --tag v4_lib --music --preview score`.
4. Compare `measure_v4_lib.json` → `music` with the score's figures below.

**Handled by the mix, whatever the source:**
- the slot position, which re-anchors to the narration
- ducking: −9 dB, 200 ms attack, 500 ms release
- the voice guard
- the no-music zones

### Mix v4 (`mix/measure_v4_score.json` → `music`)
v4 is v3 plus the music stem. Every other cue and gain is unchanged.
- Adding the music moves the master gain by 0.03 dB (+2.39 → +2.42 dB).
- The silence windows are identical to v3.

**Level in the slots.** Each slot is the score cue at −23 LUFS, with a gain of −5 (MUS1, MUS2) or −4.5 (MUS3, MUS4).
- **Ducking:** −9 dB on its own sidechain. The 200 ms attack and 500 ms release are faster than the beds', so the music rises in the gaps.
- **Guard:** keeps the music 18 dB under the voice, measured against the voice level peak-held over ±0.5 s. It cut 2–7 dB on 19 occasions.

| Check | Result |
| --- | --- |
| Mix | **−14.04 LUFS**, **−1.26 dBTP**. Limiter at most 3.5 dB of gain reduction, 0 clipped samples |
| Music stem | −32.5 LUFS integrated, −11.2 dBTP. Short-term at most −22.4 LUFS-S, at the final E major chord with no voice |
| Music vs voice while a word sounds | Over 1,929 windows of 400 ms where the voice is within 6 dB of its median: **median −21.0 dB**, p95 −16.2, max −12.6. 279 windows (14 %) come closer than 18 dB, mostly the quieter words |
| Music vs voice, all speech windows | Median −20.8 dB, p95 −13.3. The maximum (+3.3) is a word tail where the voice itself drops to about −38 LUFS-M |
| Rise in the gaps | Music momentary median −34.7 LUFS-M during words and −29.1 in the gaps: **+5.7 dB** |
| Beds + music under speech (rule ≤ −20 LUFS-S) | **Pass: −21.58** (the same as v3; the loudest window is still the accelerating tick, which has no music). Music alone under speech: at most −29.2 LUFS-S |
| Spectrum vs dialog during words (music minus dialog, per octave) | 63 Hz −10.5 · 125 Hz −21.1 · 250 Hz −22.2 · 500 Hz −22.6 · 1 kHz −21.0 · 2 kHz −20.9 · 4 kHz −19.1 · 8 kHz −30.1 dB. The music is only near the voice below its fundamental, at 63 Hz (bass and sub) |
| No-music zones | **Digital silence** in the music stem through the Jan Arnold call, the "So he waited" stop and the Weathers near-silence |

**Tighten if needed:** if a listen says the music is still too close on the quieter words, set
`guard_db` to 20 or `duck_db` to −10 in `music_slots.json` and re-run the mix. Re-composing is not needed.

## Library candidates and v5 (25 Oct)

The creator added 10 YouTube Audio Library tracks to `sound/candidates/`. All were judged **by measurement only**
(`music/analyse_candidates.py` → `music/candidates_report.json`); nobody has listened yet.

**Measurement limits:**
- **Vocals:** there is no reliable vocal detector here. The three tracks used have almost no energy above 4 kHz (0–2 %), so they carry no sibilants, which makes sung words very unlikely. Confirm by ear.
- **Mood:** the mood column is an inference from key, tempo, percussion and spectrum.

The original score stays the backbone: it carries the leitmotif, and no candidate measured as clearly better in a score slot. The library tracks fill three **new** places where there was only drones and wind. Music still comes and goes: the summit decision (1:17 to "So he waited"), the night, the triage, lens 2, the Weathers near-silence, the Jan Arnold call and the closing question all stay without music.

### Verdicts

| Track | Measured | Verdict |
| --- | --- | --- |
| **The Road To Mordor** (Ezra Lipp) | **E minor / E Phrygian** (bass E, G#, C, A, F), tuning 0 cents (the E drone exactly). 152.0 bpm, very steady (beat SD 29 ms over 306 beats). Low percussion (HPSS share 0.09), bass-heavy (41–76 % below 150 Hz). Builds from −18 to −10 LUFS-S over 60 s, then a plateau; its own ending is a drop, a final hit and a decay (118–130 s) | **USE: new slot MUS_CLIMB, 199.6–282.3 s, the climb.**<br>• **How:** time-stretched 152 → 150 bpm with Rubber Band R3, pitch kept (tuning after +1 cent). Beat-locked so every second beat falls on a tick of the 75 bpm queue clock K03 (median 17 ms off the tick grid). Intro and build kept; 112 beats of the plateau removed with one join on the beat grid (track 52.8 s → 97.0 s, chroma similarity 0.986, 0 dB level step, 120 ms cross-fade).<br>• **Where it lands:** it enters in the 2.5 s pause after "Not all of them would come back down". Its own final hit lands at **280.3 s**, in the pause after "The rule worked, for the people who obeyed it." From "At one-seventeen" the 75 bpm clock, the heartbeat and the accelerating tick own the decision without music.<br>• **Why:** the same key as the climb drone, the tick tempo, a measured build, a natural ending, and no drums |
| **Viral Dirge** (Ryan Stasik) | G minor, a descending C–B♭–G bass figure in 8-second cycles. 117.5 bpm (beat 0.499 s). **89–91 % of its energy below 150 Hz, only 9–10 % in 150 Hz–4 kHz**: almost nothing in the voice band. Intro 0–16 s, then a plateau at −7 LUFS-S | **USE: new slot MUS_STORM, 486.9–528.6 s, "Then the storm arrived in full" → Lopsang.**<br>• **How:** the bass entry (track 16.3 s) lands where the reverse swell R03 ends (488.0 s), with 0.9 s of the intro before it. Four whole bass cycles, then the last 8.6 s dies away from a cycle boundary (520.0 s) as the B♭-minor pad D06 enters for Lopsang's words.<br>• **Why:** a dark pulse that sits under the wind and out of the voice band. There is no drone in that span, so the G minor has nothing to clash with. Ending before the B♭-minor pad avoids the D/D♭ clash. It is not 75 or 90 bpm, but no clock runs there |
| **Love's Aftermath** (Asher Fulero) | **D minor** (r 0.75; bass A–F–D–C–D–F–G, about 0.6 onsets/s). No highs (spectral centroid 512 Hz, nothing above 2 kHz). Percussion share 0.02. Slow and elegiac; its own ending decays from 114 s to 134 s | **USE: new slot MUS_LOPSANG, 868.9–893.1 s, "And Lopsang Jangbu?" → "He left a two-month-old child."**<br>• **How:** the opening (0–5.6 s) joined with a 1.6 s cross-fade to its own final phrase and ending (113.8–134 s; chroma similarity 0.85).<br>• **Why:** it sits on the D-minor pad D10 already there. It gives Lopsang, whom the setup asked us to remember, a quiet musical moment without the leitmotif, which stays the channel's own. It ends as the close begins |
| Red Shift (The Grey Room / Density & Time) | G minor, tuning **−27 cents**. Steady 107.7 bpm. 86–100 % of its energy in 150 Hz–4 kHz, busy (5.9 bass onsets/s). 240 s; 150–225 s is loud with no percussion | Reject. Its spectrum sits on the voice band, and it is a quarter-tone off our drones. Viral Dirge does the storm job without touching the words |
| Curse Of Old (Density & Time) | F minor area (D♯m / Fm / A♭), a semitone above E. Kick-band transients, percussion share 0.20–0.25. 84–99 % of its energy in 150 Hz–4 kHz, the busiest mid-range of all ten (flux 0.29) | Reject. Drums plus dense mid-range would mask the narration. A −1 semitone shift would fix the key but not the density |
| Kayak (The Grey Room / Density & Time) | E major area (E / F♯m / C♯m), tuning +23 cents. Ambient 0–90 s with almost no percussion. Builds to a bass-heavy −9 LUFS-S, ending around G | Not used. It is bright and hopeful. The only fitting spot (the helicopter rescue) sits between MUS3 and Lopsang and would overscore that stretch. Kept as a candidate for a later episode or a hopeful re-cut |
| Restless Heart (Jimena Contreras) | D minor (r 0.9), 152 bpm (76 half-time). **Drum sections at 30–45 s and 75–90 s** (percussion share 0.30–0.34) | Reject. The drums would fight the clocks in the climb, and D minor sits against the E climb drone. Mordor does that job in key |
| Duty Calls (Rod Kim) | D major, 136 bpm. Sub-heavy (54 % below 63 Hz), percussion share 0.3, hi-hat/air energy 4–10 % | Reject: driving, heroic action energy |
| Never Don't Stop (Schwartzy) | C major, 117.5 bpm. A kick enters at 45 s (kick peakiness 13). Quiet master (−22.7 LUFS) | Reject: an upbeat groove, wrong tone |
| Tiptoe (Nat Keefe) | G minor, a very clear 117.5 bpm (tempo clarity 7.2, the highest). Narrow stereo (side/mid 0.27), plucked and bright (air up to 8 %) | Reject: a "sneaky" comic-suspense character, wrong for real deaths |

### What v5 does differently from v4
- Three library cues are added on their own narration anchors in `music/music_slots.json`: MUS_CLIMB, MUS_STORM and MUS_LOPSANG.
- The four score cues are unchanged.
- **Music timeline v5:** MUS1 50–162, CLIMB 200–282, MUS2 351–424, STORM 487–529, MUS3 810–841, LOPSANG 869–893, MUS4 953–1034 s. That is 7 cues and about 445 s, 43 % of the episode.
- **Stretches with no music:** the cold open, 162–200, the decision 282–351, 424–487, the whole night / triage / lens 2 / Weathers / Jan Arnold stretch (529–810), the rescue (841–869), and the close up to the names.
- Library cues get the same treatment as the score: voice-pocket EQ, −23 LUFS-I, ducking −9 dB (200 ms attack, 500 ms release), and the 18 dB voice guard.
- `mix.py` changes:
  - It reads slots with their own `start`/`end` anchors.
  - `--music-config` picks a slot set (v4 = `music/music_slots_v4.json`).
  - `--preview library` gives `ep01_preview120_v5.mp3` (125 s): the queue clock into Mordor's ending and the clock takeover, the storm with Viral Dirge, and Lopsang with Love's Aftermath.
  - `markers_v5.csv` now lists every music span actually placed.

### Measured (v5, `mix/measure_v5.json`)

| Check | Result |
| --- | --- |
| Mix | **−14.04 LUFS, −1.26 dBTP**, 0 clipped samples, limiter at most 3.5 dB of gain reduction |
| Music vs voice while a word sounds (2,954 windows) | **Median −21.0 dB**, p95 −16.1, max −12.3. Per slot, the median is −20.1 (storm) to −21.8 (Lopsang); the climb maximum is −4.0 dB over all speech windows |
| Rise in the gaps | Music momentary median −34.7 LUFS-M during words and −29.4 in gaps: **+5.3 dB** |
| Beds + music under speech (≤ −20 LUFS-S) | **Pass: −21.57.** Unchanged from v3/v4: the loudest window is still the accelerating tick, which has no music |
| Spectrum vs dialog during words (music minus dialog) | 63 Hz −8.1 (the Dirge and Mordor bass, below the voice) · 125 Hz −20.3 · 250 Hz −23.2 · 500 Hz −23.9 · 1 kHz −21.2 · 2 kHz −22.1 · 4 kHz −19.5 · 8 kHz −20.9 dB |
| No-music zones | **Digital silence** for the Jan Arnold call, the "So he waited" stop and the Weathers near-silence. The silence windows are identical to v4 |

**Re-run:**
```bash
cd episodes/01-everest-1996/sound/music
/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin/python analyse_candidates.py   # ~3 min, the measurements
/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin/python prepare_library.py      # ~1 min, the three re-cuts
cd .. && sbatch mix.slurm --keep-cues --tag v5 --music --music-config music/music_slots_v5.json --preview library
```
Rubber Band (`rubberband` 4.0, conda-forge) and librosa are in node22.

**Licence:** see `../sources.md`. The creator must check each track's Audio Library page. If it says "Attribution required", paste the attribution text into the video description.

## FINAL (25 Oct): the audio for the rough cut

**`mix/ep01_mix_final.wav` / `.mp3`.** Stems: `mix/stems/ep01_{dialog,ambience,drones,sfx,foley,music}_final.flac`.
Markers: `mix/markers_final.csv`. Report: `mix/measure_final.json`. The 97 s preview is `mix/ep01_preview90_final.mp3`:
1. the "Not all of them would come back down" hook, with no music
2. Mordor coming in, tick-locked, through its ending into the clock takeover
3. the storm with Viral Dirge

**What it is.** The v4 score (MUS1–MUS4, with the leitmotif) plus two library cues. The music set is `music/music_slots_final.json`, which is also the default `music_slots.json`.

| Slot | Span (s) | Source |
| --- | --- | --- |
| MUS1 setup | 49.6–161.7 | score |
| **MUS_CLIMB** | **239.2–282.3** | The Road To Mordor (Ezra Lipp), tick-locked 150 bpm version |
| MUS2 lens 1 | 351.3–424.4 | score |
| **MUS_STORM** | **486.9–528.6** | Viral Dirge (Ryan Stasik), exactly as in v5 |
| MUS3 the eight | 810.3–840.6 | score |
| MUS4 names | 952.8–1034.4 | score |

**Decisions and why**
- **Lopsang stays bare (pad only, as in v4); Love's Aftermath is not used.** MUS3 (the eight who died) ends at 840.6 s. Another grief cue at 869 s would put two mourning cues back to back, 30 s apart, and blunt both. The D-minor pad D10 already gives Lopsang weight without music telling the viewer what to feel.
- **Mordor comes in later and lower, so the hook lands and the clock leads.**
  - "Not all of them would come back down" now plays over beds and foley only; the music stem is digitally silent from 161.7 to 239.2 s.
  - Mordor enters on "Whatever the reason, the ropes weren't ready." Its 1.5 s fade-in completes exactly on a 75 bpm tick-grid beat (240.69 s, the K03 grid), so the entry sounds intentional and the queue clock and Mordor share one pulse.
  - The audio is the same tick-locked, pitch-preserved 150 bpm cue as v5, sliced from the v5 file (same level per moment). Its own final hit still lands at 280.3 s, in the pause after "The rule worked, for the people who obeyed it." From "At one-seventeen" the clocks and the heartbeat carry the decision with no music.
  - The mix gain is −7 dB (v5: −5 dB). Measured against v5 over 245–279 s it is −1.65 dB, because the voice guard now has less to cut.
  - The tick and foley stay dominant: Mordor's momentary median is −35.4 LUFS-M during words and −30.4 in the gaps, at most −27.3.
- **Viral Dirge carries the storm.** It is a dark bass pulse with about 90 % of its energy below 150 Hz, so it adds weight under the wind without entering the voice band. It enters at the end of the reverse swell on "Then the storm arrived in full" and dies away into Lopsang's words before the B♭-minor pad.

Re-run (after `music/prepare_library.py`, which also writes `music/library/MUS_CLIMB_final_road_to_mordor.wav`):
```bash
cd episodes/01-everest-1996/sound && sbatch mix.slurm --keep-cues --tag final --music --preview final
```

### Measured (FINAL, `mix/measure_final.json`)

| Check | Result |
| --- | --- |
| Mix | **−14.04 LUFS, −1.26 dBTP**, 0 clipped samples, limiter at most 3.5 dB of gain reduction |
| Music vs voice while a word sounds (2,532 windows) | **Median −21.0 dB**, p95 −16.2, max −12.6. Per-slot medians run from −20.1 (storm) to −21.6 (climb) |
| Rise in the gaps | −34.7 LUFS-M during words, −29.1 in gaps: **+5.5 dB** |
| Beds + music under speech (≤ −20 LUFS-S) | **Pass: −21.58** (the loudest window is the accelerating tick, which has no music) |
| Spectrum vs dialog during words (music minus dialog) | 63 Hz −8.4 (bass, below the voice) · 125 Hz −20.3 · 250 Hz −23.0 · 500 Hz −23.5 · 1 kHz −21.2 · 2 kHz −21.7 · 4 kHz −19.3 · 8 kHz −22.7 dB |
| No-music zones | **Digital silence**: the Jan Arnold call, the "So he waited" stop and the Weathers near-silence. The "Not all of them…" hook is also free of music |
| Silence windows | Identical to v4/v5 (Weathers at most −35.3 LUFS-M, Jan Arnold at most −33.9, the dead stops' medians −46/−47) |

Nobody has listened to FINAL yet. A listening pass is the remaining check, especially Mordor's entry, Viral Dirge's character, and the quieter words in MUS1 and MUS2, where the music comes within 13–18 dB of the voice.


## v6 (30 Oct): narration v3 (three cuts) and a 21 s tail

`mix/ep01_mix_v6.wav` / `.mp3` (stems: `mix/stems/ep01_*_v6.flac`; markers: `mix/markers_v6.csv`; report: `mix/measure_v6.json`; preview: `mix/ep01_preview90_v6.mp3`).

FINAL's design is unchanged: the same music set (`music_slots.json`), the same cues and the same gains. Three things differ.
- **Narration v3** (`voice_test/full_v3/`, 1010.8 s, which is 15.7 s shorter). See the voice_test README, "Narration v3".
  - Every cue is re-anchored to the new timings (`mix/cue_sheet_v6.csv`).
  - The tracked `cue_sheet.csv` is untouched. `cues.py` still rebuilds it identically from v2 with `TAIL=8`.
- **Tail 21 s** (`TAIL` in `cues.py`, previously 8). The edit starts the 20 s end screen 1 s after the last word, and the mix now runs to the end of the video: 1031.8 s, 21.1 s after the last word.
  - MUS4 (the score) keeps its own ending, about 8 s after the last word.
  - The last ~13 s carry only the faint air floor (F01, about −48 dBFS RMS), fading out over the final 4 s.
  - `--tail 8` reproduces the older mixes' tail.
- **Two anchors changed** (both are no-ops on v2):
  - **D09** (the low drone after "Rob Hall was still alive") ended 1 s after "The accounts differ". That line is cut, so it now ends 1 s after "…metres below him."
  - **RC2** (the radio call "Hall came on the radio"): mid-line anchors are placed by character position, which put the PTT key-up on the word "fifteen". A new `snap` option on the anchor moves it to the real speech onset after the 0.31 s pause, so the click now sits in the pause and the static starts 0.05 s before "Hall". On v2 there is no pause there, so nothing moves.
- **Cue lengths that shrink with the cut lines** (expected):
  - A15 (room tone) and P03 (the slowing heartbeat) span the cut 183-cases line and are now 11.3 s shorter.
  - A08 and D05 span the word cut and are 2.7 s shorter.

**Measured** (`measure_v6.json` vs FINAL):

| Check | Result |
| --- | --- |
| Mix | −14.04 LUFS, −1.26 dBTP, 0 clipped samples, 3.5 dB maximum limiter gain reduction (same as FINAL) |
| Music vs voice while a word sounds | Median −21.0 dB, as in FINAL |
| Silence windows | Within 0.5 dB of FINAL, except the pause before "What would you have done?". There the median is −39.8 LUFS-M (FINAL: −44.8) and the maximum is −24.4 (FINAL: −28.1). The air floor F01 is one looped bed laid from 0 s, so after the cuts a different (gustier) part of its loop falls under that pause. The impact/tick and the music are identical there |

Re-run:
```bash
cd episodes/01-everest-1996/sound
$PY cues.py --narr v3 --out mix/cue_sheet_v6.csv
sbatch mix.slurm --narr v3 --keep-cues --cues mix/cue_sheet_v6.csv --tag v6 --music --preview final
```

## v7 (30 Oct): narration v4 (hook h after the cold open)

`mix/ep01_mix_v7.*`, `cue_sheet_v7.csv`, `measure_v7.json`, `stems/*_v7.flac`. Re-run:
```bash
$PY cues.py --narr v4 --out mix/cue_sheet_v7.csv
sbatch mix.slurm --narr v4 --keep-cues --cues mix/cue_sheet_v7.csv --tag v7 --music --preview final
```

- **Hook line:** D01 (the tension drone) and A02 (wind over the title card) used to end 4 s and 6 s after "Including Rob Hall himself." They now end the same distance after the new line, so the drone carries under it and the wind still covers the title card. On v2/v3 the old phrase is used, so the times are unchanged.
- **Air floor F01** was the one cue keyed to absolute time (a loop from 0 s). On v3 and later it is split at four lines inside speech (`FLOOR_SYNC`), with 0.5 s cross-fades. Each piece plays the loop from the point v2 played at the same narration moment. Every dead stop and silence window now measures as in FINAL:
  - the pause before "What would you have done?" is back to −44.8 LUFS-M (median; v6: −39.8);
  - the "So he waited" maximum reads −20.8 against −25.9. The stems are identical there: the reading is the tick tail at the window edge, on a shifted block grid.
- **All other cues** shift by exactly +15.674 s.
- **Mix:** 1047.45 s, −14.04 LUFS, −1.20 dBTP, 0 clipped samples. Music against voice while a word sounds: median −21.0 dB.

## v8 (2 Nov): narration v5 (the closing "Next on Decision Altitude" line)

`mix/ep01_mix_v8.*`, `cue_sheet_v8.csv`, `measure_v8.json`, `stems/*_v8.flac`. Re-run:
```bash
$PY cues.py --narr v5 --out mix/cue_sheet_v8.csv
sbatch mix.slurm --narr v5 --keep-cues --cues mix/cue_sheet_v8.csv --tag v8 --music --preview final
```

- **The new line** comes after "What would you have done?" and its 3 s silence.
  - A22 (calm wind from the question to the Sherpa names) and FL33 (prayer flags) now also run under it, ducked.
  - MUS4 still enters 0.5 s before "There's one last thing worth remembering." The score and its anchors are unchanged.
- **Air floor:** `FLOOR_SYNC` gained "There's one last thing worth remembering", so the air floor after the line stays on v2's loop phase. This changes nothing on v2–v4.
- **All cues after the line** shift by +9.10 s.
- **Tail:** 21 s after the last word, as in v7. The mix ends at 1056.55 s.
- **Measured:** −14.04 LUFS, −1.20 dBTP, 0 clipped samples. Music vs voice median −21.0 dB. Every silence window is the same as v7.

## v9 (2 Nov): narration v6 (the mid-video line at the end of lens 1)

`mix/ep01_mix_v9.*`, `cue_sheet_v9.csv`, `measure_v9.json`, `stems/*_v9.flac`. Re-run:
```bash
$PY cues.py --narr v6 --out mix/cue_sheet_v9.csv
sbatch mix.slurm --narr v6 --keep-cues --cues mix/cue_sheet_v9.csv --tag v9 --music --preview final
```

- **Chapter 4 cues:** A08 and D05 stay locked to "By four o'clock, snow was falling."
- **Lens-1 cues** are still tied to their payoff line, so they end as before:
  - MUS2's score ending runs 2.5 s past the payoff, about 1.5 s into the new line, ducked.
  - A07 (room tone) and FL15 (breathing) end before the line or during its first second.
- **Air floor:** `FLOOR_SYNC` gained "By four o'clock, snow was falling", so the floor keeps v2's loop phase. The phase tolerance is now 5 ms, and v7/v8 regenerate identically.
- **Mix:** 1065.96 s (21 s after the end of the narration, as in v7/v8). −14.04 LUFS, −1.20 dBTP, 0 clipped samples. Music vs voice median −21.0 dB.
- **Silence windows:** the same as v8, except the maximum before "What would you have done?" (−26.8 against −28.3; median −44.2 against −44.8).

## v10 (5 Nov): narration v7 (the closing line now names Manaslu, 2022)

`mix/ep01_mix_v10.*`, `markers_v10.csv` (identical to v9), `measure_v10.json`, `stems/*_v10.flac`. Re-run:
```bash
cp mix/cue_sheet_v9.csv mix/cue_sheet_v10.csv     # the timeline did not move, so v9's cues apply unchanged
sbatch mix.slurm --narr v7 --keep-cues --cues mix/cue_sheet_v10.csv --tag v10 --music --preview final --pin-master v9
```

- **Why the v9 cue sheet:** `cues.py --narr v6` no longer reproduces `cue_sheet_v9.csv` byte for byte (the air-floor
  `F01*` loop offsets come out differently today, cause not traced); every other cue is identical. v10 therefore reuses
  v9's sheet, which is exact because nothing after the line moved.
- **`--pin-master v9`** (new in `mix.py`): the mix's global measures (pre-master loudness gain, limiter make-up and
  ceiling, and the dialogue chain's speech reference and integrated loudness) are taken from
  `mix/master_exact_v9.json` instead of being re-measured. Without it, the slightly longer line shifts those global
  values by a hair and every sample of the mix changes (tested: differences from 0 s). The v9 values were captured by a
  re-run of v9 that reproduced `ep01_mix_v9.wav` bit for bit. Every run now writes `master_exact_<tag>.json`.
- **Difference test vs v9:** same length (51,165,995 samples); markers identical; drones and sfx stems identical; the
  mix differs only at 960.02–984.81 s: inside the line (962.68–970.98) and the room-tone gap around it, plus ducking and
  leveller release tails after it (971.78–977.8 s: difference −72 dBFS RMS; 977.8–984.8 s: −88 dBFS RMS, inaudible).
- **Measured:** −14.04 LUFS, −1.20 dBTP, limiter ceiling −1.5 dBFS, 0 clipped samples (as v9).

