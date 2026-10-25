# Sound design: episode 01, Everest 1996

The aim is intense and cinematic, never cheesy. The sound sits under a calm narrator, for a
35+ audience who often watch on TV. Dialogue comes first: every bed ducks under the voice, and
the big moments are made with **silence and a stopped clock**, not with noise.

Audio files are gitignored (`episodes/*/sound/**/*.wav|flac|mp3|ogg`). Only the code, the cue
sheet and the docs are tracked. Nothing here has been listened to by a person yet; every check
below is a measurement (see "Quality checks").

## Files

| Path | What it is |
| --- | --- |
| `make_sfx.py` | Seeded generator for the procedural library in `sfx/gen/`. Reproducible: the same seeds give the same files |
| `sfx/gen/*.flac` + `manifest.csv` | Channel-owned SFX library: 56 files, about 105 MB, 48 kHz stereo 16-bit FLAC. Each file's length, loudness, seed and description is in `manifest.csv` |
| `sfx/rec/*.mp3` + `licences.csv` | 16 real recordings, all **CC0** (Freesound HQ previews, 13.7 MB). Every licence was checked on the sound's own page. Credits are in `../sources.md` under "Sound effects (licence + credit)" |
| `manual_downloads.md` | Full-quality CC0 originals to fetch after a free Freesound login (optional), plus the crampon gap |
| `timings.py` | Reads the narration timings (v2 `full_v2/timings_v2.csv` if it exists, else v1) into one absolute timeline |
| `cues.py` | **The design.** Every cue is anchored to a phrase of the narration, not a fixed time, so it re-times itself on any take. Writes `cue_sheet.csv` |
| `cue_sheet.csv` | Every cue: start/end (s), layer, file, gain dB, fades, ducking dB, loop, ramp, the anchors it came from, and *why* |
| `mix.py` | Renders the stems and the full mix, masters it, measures it |
| `mix.slurm` | Runs `mix.py` on a compute node (the full mix needs about 3.5 GB RAM): `sbatch mix.slurm` |
| `mix/ep01_mix_<v>.wav` / `.mp3` | Full mix with narration: 48 kHz 16-bit, −14 LUFS, ≤ −1 dBTP. The MP3 is 256 kbps, for listening |
| `mix/ep01_preview90_<v>.mp3` | 90-second check: the cold open, then the storm turn |
| `mix/stems/ep01_{dialog,ambience,drones,sfx,music_placeholder}_<v>.flac` | Stems at mix level (master gain applied, limiter not applied) |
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

## Music slots (fill these; the mix leaves them empty)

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
