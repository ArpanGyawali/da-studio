# Sound design and score: episode 02, Manaslu 2022

The brief: intense and immersive, never cheesy. Narration always on top. The big moment is made with
silence. The motif is **the radio**.

**Nobody has listened to any of this yet.** Every check below is a measurement or a spectrogram, not an ear.

## Mix v5, 8 Nov 2026 (narration v5.5, edit v5)

**Files:** `BULK/mix/ep02_mix_v5.wav` (+ `.mp3`), stems `BULK/stems/ep02_*_v5.flac` (M&E rebuilt), `measure_v5.json`,
`markers_v5.csv`. Programme 1016.33 s (= `edit/edl.json` v5).
- Re-anchored to v5.5 (four lens lines cut, the fixers' names one line, the new closing line): `cues.py` (A15/MUS10 start
  on n02 after the ad), `music/compose_score.py` (lens 1 piano answer after l10, the swell after l11; lens 2 clarinet
  without n01). The score re-render needs `DA_NARR=v7` set (it imports episode 01's score helpers, whose default v2
  narration files were removed from `episodes/01-everest-1996/voice_test/full_story` on 8 Nov by another process).
- New brand sounds (`make_sfx_v5.py`, procedural, owned): **page_turn_01** (the Lens opens: PG01 at 5:46.6, PG03 at
  12:47.0) and **page_turn_rev_01** (the Lens closes: PG02 at 6:31.1, PG04 at 13:37.4), **tape_rewind_01** (the
  Rewind, RW01 15:10.3–15:13.8: a warbling wind-back that speeds up, garbled chatter, hiss, a soft clunk on the landing;
  ducked under "So forget how you know this morning ends.").
- Picture hits re-read from the v5 EDL (bindings 0:34.6 / 9:19.9, crampon 8:53.5, the pair 9:06.7 / 9:12.9, serac
  2:21.1); the v4 hammer hits are gone with that ANCHOR_BOOTS shot (FL06 is narration-anchored again).
- **Measured:** −14.01 LUFS, −1.45 dBTP, 0 clipped; speech over music median **21.9 dB** (p5 16.8), 1–4 kHz 25.4 dB;
  beds under speech max −21.6 LUFS-S; the speck G02 (9:29.5–9:32.5) digital silence; M&E −32.0 LUFS / −2.5 dBTP.

## Mix v4, 8 Nov 2026 (edit v4, the publishable candidate): change log

**Files:** `BULK/mix/ep02_mix_v4.wav` (+ `.mp3`), stems `BULK/stems/ep02_{narration,wef,music,sfx,ambience,ME,ME_wef}_v4.flac`
(M&E rebuilt for the Hindi dub), `measure_v4.json`, `markers_v4.csv`. Programme 1040.006 s (= `edit/edl.json` v4).
Rerun order used: `$PY cues.py` → `music/compose_score.py` (node22 python, sbatch) → `sbatch mix.slurm --keep-cues --tag v4`.

**What changed:** the picture now has the creator's AI clips, so the hits follow the clips' real actions. `cues.py`
has `hit(name)`, which reads the `hits` that `edit/build_edl_v4.py` writes into `edl.json` (programme time of a named
moment in a clip, after trims and speed ramps):
- FL01 binding latch → SKI_BINDING's heel lever snapping down (34.57 s, in the pause after "she clicked into her skis").
- FL16 binding → SKI_BINDING use 2, mid-quote at 0.5× (575.13 s; was after the line).
- FL23/FL24 (new) hammer on the picket and FL06 (now a gate click) → ANCHOR_BOOTS (447.5, 447.9, 449.3 s).
- FL25 (new) crampon crunch → ANCHOR_BOOTS use 2 ("right at her boots", 548.7 s).
- FL22 → a gate as the lead skier's hand goes to his harness in RIDGE_PAIR (568.1 s; was a binding with nothing on screen).
- SX02 (new) a distant rumble, low under the words, on SLOPE_RELEASE's serac break (141.1 s); SX01 stays on the cut
  to Mountaineer Sandip's real release (651.2 s).
- FL18 (the helicopter, a05–a09) +5 dB (−11): Pasang Rinzee Sherpa's real rescue-flight footage is now on screen, so
  the rotor and the wind carry it (still ducked under the words).
- Unchanged: the speck silence G02 584.81–587.81 s (digital silence, measured −200 LUFS-M), signal drop, stings.
  The score was re-rendered from the same cue slots (same narration timeline; cue lengths identical).

**Measured (`measure_v4.json`):** full mix **−14.01 LUFS integrated, −1.44 dBTP**, 0 clipped samples. Speech over music
while a word sounds: **median 21.9 dB** (p5 16.8), 1–4 kHz median 25.5 dB. Beds under speech max −21.6 LUFS-S
(rule ≤ −20). M&E −2.59 dBTP (no limiter: put −1 dBTP on the dub bus). Music stem is digital silence through the fall
and under her last WEF line. Nobody has listened yet: check FL23/FL24 (a soft impact standing in for a hammer) by ear.

## Mix v3, 7 Nov 2026 (narration v5.4, edit v3): change log

**Files:** `BULK/mix/ep02_mix_v3.wav` (+ `.mp3`), stems `BULK/stems/ep02_{narration,wef,music,sfx,ambience,ME,ME_wef}_v3.flac`
(M&E for the Hindi dub: `ep02_ME_v3.flac`; with her archive voice: `ep02_ME_wef_v3.flac`), measurements `measure_v3.json`,
markers `markers_v3.csv`, previews `preview/ep02_preview_v3*.mp3`. Programme 1040.006 s (= `edit/edl.json`, end screen
included). Mix v1 files are kept for the old cut.

**What changed**
- **Re-anchored to v5.4** (`cues.py`, `music/compose_score.py`): the search opens on q03a (A16, RT01; q01 is gone); 2026
  air from N4 (w12); MUS10's clarinet answer moved from n04 to n03; MUS11 rebuilt on the new lines (Lalita Rai → N3
  "kept climbing" → Broad Peak → "He was thirty-seven." → N4 → the closure; three warm phrases instead of four; the cold
  theme on glass after N4 and w13). Every cue was recomposed (`score_report.json`).
- **The fall (v5.4, 52 s):** pulse (PU01) and summit wind (A11) now *rise* through the summit morning and DP2 (+3 dB /
  +2.5 dB ramps) and are cut dead at the speck; **digital silence 584.81–587.81 s** (G02, every stem); then room tone
  only (RM01) under Morrison's words, his moved search sentence (q02), N2 and HOLD 2 — the music stem is digital
  silence for the whole of f01–f06; one faint distant squelch (RF01, −31 dB) just before N2 "…her expedition company
  gets the call."; then the split-map sting (ST02) at 640.875 s = the picture's dip/map.
- **Picture-locked hits re-synced to edit v3:** signal drop 4.62 / gate 5.04–5.57; title sting 60.55; altimeter
  squelch 468.82; speck 584.81; split map 640.875; **rumble (SX01) moved onto the cut to Mountaineer Sandip's real
  release (651.20 s)**; crackle into "Anup is unconscious." 730.30; search transmissions 843.10; the search helicopter
  (FL19) now starts on "a pilot flew" (the picture's helicopter); **two-skier sequence: a gate unclips on the cut to
  the pair (FL21, 562.01 s) and a binding is checked in the pause after "…on both sides." (FL22, 566.87 s)**, then the
  binding locks after "…from climbing to skiing" (FL16) as before.
- **Intelligibility:** the score's voice pocket is deeper (−5.5 dB at 2.5 kHz, −3 dB at 1.5 kHz; was −3.5/−1.5), so the
  1–4 kHz band is clearer without lowering the music overall. `mix.py` now also reports speech-to-music in 1–4 kHz.

**Measured (`measure_v3.json`)**
- Full mix **−14.01 LUFS integrated, −1.44 dBTP**, 0 clipped samples (limiter max 3.5 dB).
- Speech over music while a word sounds (4,854 × 400 ms): **median 21.9 dB**, p5 16.8, min 11.3. In the **1–4 kHz band:
  median 25.5 dB**, p5 15.0 (was 23.2 / 12.7 before the deeper pocket).
- Silences: the speck HOLD and the signal-drop gate are digital silence; music stem silent under Morrison's words
  (f01–f06) and under her last WEF line; the BEAT after "Anup is unconscious." peaks −43 LUFS-M.
- Beds under speech: max −21.6 LUFS-S (title sting), p95 −30.2 (rule ≤ −20: pass). Stems: narration −13.8, WEF −15.4,
  music −36.4, sfx −31.5, ambience −34.5, **M&E −32.1 LUFS / −2.6 dBTP** (no limiter on the M&E: put −1 dBTP on the dub bus).

| Section | Music under words | Speech − music (median / closest 10 %) | Same, 1–4 kHz | Speech − everything else |
| --- | --- | --- | --- | --- |
| Cold open | 45 % | 24.4 / 20.5 | 35.5 / 25.5 | 17.3 / 13.0 |
| Promise | 100 % | 20.8 / 17.5 | 21.9 / 17.6 | 18.2 / 14.6 |
| Setup | 99 % | 22.5 / 19.0 | 21.8 / 15.7 | 19.7 / 14.2 |
| Re-hook, true summit | 94 % | 21.0 / 16.7 | 22.4 / 14.3 | 19.3 / 15.0 |
| DP1 | 33 % | 22.1 / 18.5 | 25.1 / 18.0 | 23.1 / 16.1 |
| Lens 1 | 100 % | 22.8 / 18.1 | 37.3 / 25.5 | 20.9 / 16.6 |
| The turn, 26 Sep | 41 % | 23.9 / 19.6 | 29.3 / 21.5 | 18.3 / 13.9 |
| DP2 | 100 % | 21.5 / 17.4 | 24.4 / 18.8 | 15.3 / 11.2 (rising wind + pulse: the intended build) |
| The fall | 0 % | – | – | 17.4 / 14.1 (room tone) |
| The same hour | 100 % | 21.7 / 18.5 | 33.9 / 26.2 | 18.5 / 13.5 |
| Anup Rai | 84 % | 21.9 / 18.4 | 24.0 / 16.5 | 20.5 / 16.0 |
| Lens 2 | 100 % | 22.3 / 18.4 | 31.8 / 18.3 | 21.2 / 17.4 |
| The search | 0 % | – | – | 24.4 / 17.7 |
| What changed | 99 % | 21.7 / 17.8 | 21.7 / 14.7 | 21.1 / 17.4 |
| Close | 0 % | – | – | 22.2 / 12.3 (wind) |
| Memorial | 80 % | 20.9 / 17.4 | 24.6 / 16.5 | 18.0 / 14.5 |

Rerun: `$PY cues.py`, `node22 python music/compose_score.py`, `sbatch mix.slurm --keep-cues --tag v3`. Nobody has
listened yet: listen first to DP2 → the fall (is the rising pulse too much under k12–k15?), RF01 (audible but not a
"cue"?), and the memorial's piano under the names.

## Listen

| What | Where |
| --- | --- |
| **Preview** (3 passages, 1.5 s apart) | `preview/ep02_preview_v1.mp3` |
| 1. Cold open + signal drop + title sting | `preview/ep02_preview_v1_1_cold_open_signal_drop.mp3` |
| 2. Summit morning → the silence → Morrison's words | `preview/ep02_preview_v1_2_summit_morning_to_silence.mp3` |
| 3. The Anup Rai scene | `preview/ep02_preview_v1_3_anup_rai.mp3` |
| **Full mix** (48 kHz 24-bit, −14 LUFS, ≤ −1 dBTP) | `/data/gpfs/projects/punim0406/da_render/ep02_sound/mix/ep02_mix_v1.wav` (+ `.mp3`) |
| Stems (24-bit FLAC, master gain applied, no limiter) | `…/ep02_sound/stems/ep02_{narration,wef,music,sfx,ambience}_v1.flac` |
| **M&E for the Hindi dub** | `…/stems/ep02_ME_v1.flac` (music + effects + ambience; no narration, no WEF) and `ep02_ME_wef_v1.flac` (the same plus her archive voice, if the dub keeps her real voice) |
| Measurements | `measure_v1.json` · markers with 30 fps timecodes: `markers_v1.csv` · cue times: `key_times.json` |

The mix is the full programme length from `../edit/edl.json` (`programmeEnd` 1085.627 s, end screen included).

## Files

| File | What |
| --- | --- |
| `narr02.py` | Reads `../voice/full/timeline_AP.csv` + the master WAV. Anchors are line ids (`k15`) or phrases, so everything re-times on any re-render |
| `make_sfx.py` | This episode's procedural SFX (seeded; reuses episode 01's generators) → `BULK/sfx_gen/` + `sfx_manifest.csv` |
| `cues.py` → `cue_sheet.csv` | **The design.** 69 cues: start/end, layer, file, gain, fades, ducking, the anchors, a `sync` column (`picture` = check against the cut) and *why* |
| `music/compose_score.py` | The score: 12 cues composed in code, MIDI in `music/midi/`, rendered with FluidSynth + MuseScore_General → `BULK/score/MUS*.wav` (+ mp3), `music/score_report.json` |
| `mix.py`, `mix.slurm` | Stems, M&E, full mix, mastering, previews, measurements (needs ~8 GB: run with `sbatch`) |

`BULK` = `/data/gpfs/projects/punim0406/da_render/ep02_sound/` (1.3 GB). Audio is gitignored; only code, CSV and docs are tracked.

## The design

| Moment | Sound |
| --- | --- |
| Cold open | Her WEF clip plays alone in **archive treatment** (band 170 Hz–6 kHz, a little saturation, a small room, a faint hiss: it reads as the past). Then **the signal drop** (RD01): a static burst that stutters and decimates for 0.42 s, then **every stem cuts to digital zero** (gate G01, 5.04–5.57 s), then high-altitude summit wind comes out of the silence under "On the twenty-second of September…". The edit's black/break-up frames are synced to the same times. A ski-binding click after "she clicked into her skis". MUS1: a D1 sub and the cold theme in the pauses, strings swell into the promise and are **cut by the title sting** (STING 1 of 2) |
| Setup | Thin base-camp air; MUS2 "air" (F-major strings, piano answers in the pauses; strings only under her WEF clip); the cold theme in full around "Mountain of the Spirit". **The fixers: the warm theme on solo cello (MUS3)**, a rope team's crampons far off, a rope pulled through a carabiner in the BEAT; "But the snow did not stop." lands in wind alone |
| DP1 | Heavy wind on the C3–C4 slope; crampons stop dead on "And they stopped." Base-camp calm. MUS4 builds (pizz pulse on D, quickening) and **stops dead in the BEAT 2**; a low B♭#11 enters exactly on "And she goes back up"; unresolved into mid-roll 1 and gone at the ad point |
| Lens 1 | Light and curious (pizzicato walking at 84 bpm, vibraphone, piano answers on "A slope they knew. And other people nearby."), turning dark on "Now, back to Camp Three" |
| The turn, 26 Sep | [DROP MUSIC] the high wind (thicker than anything before), four climbers' crampons, rope through a carabiner on "They fix new ropes", a gate on each of "One line for going up / coming down", tent fabric at Camp 3. **Faint squelch as the altimeter appears** (RS01). Summit-ridge wind, crampons, **breath under two masks** (low; held ≥9 dB under the voice by the guard) and **the heartbeat pulse** building 50 → 66 bpm through the summit morning. MUS6: cold harmonics, the cold theme in the summit pauses |
| DP2 | Low strings Dm → B♭ → Gm → E♭ (the ♭II colour as she unclips); a gate on "clip into the brand-new ropes", a binding on "click into their skis", a gate opening before "Unclipping", the binding locking after Morrison's "from climbing to skiing". From "Morrison later wrote down": **low sub pad only** |
| **The fall** | **Everything cuts at the speck's first frame (579.775 s): wind, pulse, breath, sub pad, and the narration's room bed. Measured: digital silence for 3.0 s (gate G02).** Then room tone only under Morrison's words and the HOLD 2 |
| The same hour | **STING 2 of 2 on the split-map build** (two slab cracks, left then right 0.14 s apart, a thousand metres between them), MUS7 "tension" (low tremolo, a cello semitone D–E♭–D, a heavy low piano figure under "He talks about weight"), a distant rumble under "another slope breaks", a shovel on "start digging" |
| Anup Rai | MUS8: the warm theme complete (piano over cello). A helicopter far off in cloud approaches and recedes without landing. Music out on "…runs his company", then **a hard radio crackle into "Anup is unconscious."**, thin static under the words, a dead stop into the BEAT (measured −45.7 LUFS-M max). After "Anup Rai dies on the mountain": the warm theme in D minor (MUS9), a question chord into mid-roll 2 |
| Lens 2 | Light, another colour: harp, clarinet in the pauses; darkens at "one group is missing" |
| The search | No music. **A distant transmission bed** (keyed static and unintelligible synthetic babble, far across camp) from "High on the mountain", a little closer from "Their Sherpa team radioed the news", stopping on "They found her." A distant helicopter for the search flight |
| What changed | MUS11 "sorrow": the cold theme on cello, the warm theme for Lalita Rai and Yukta Gurung, one piano note after "He was thirty-seven.", the cold theme on glass for 2026 |
| Close | [DROP MUSIC] **stripped to wind**; the Camp 3 wind around "Put yourself at Camp 3"; wind alone in the HOLD after the question |
| Memorial | MUS12: warm strings, a soft piano note after each name, **the channel motif complete in D** (D A G E D, episode 01's "the way down") resolving to D major on "and the pilots who flew in to bring people home". **Music is digital silence under her last WEF line**; wind only, fading through the end screen |

Radio motif uses: signal drop (cold open), faint squelch (altimeter), hard crackle (Anup), distant transmissions (search). Four, each different. Stings: two (title, split map).

## The score (original, owned by the channel)

Twelve cues, 735 s of music (68 % of the programme), in D minor / F major (D1 = 36.71 Hz).
- **Cold Manaslu theme:** D5 G5 A5 (long) G5 D5: an ascent that stops and falls back. It is played by a synthesised "glass" layer (pure sine partials, like string harmonics) over a D1 sub, and it only speaks in the narrator's pauses.
- **Warm human theme** (the Nepali workers): F major, stepwise and hymn-like (A G F | G A C | A G F D | E F). Solo cello for the fixers, piano for Anup Rai, D minor in sorrow. It is plain and diatonic on purpose: no drone-and-flute "exotic" colour, no pentatonic cliché.
- **Channel motif:** episode 01's "the way down", complete once, in the memorial.
- Instruments: MuseScore_General (piano, slow strings, ensemble, tremolo strings, cello, contrabass, pizzicato, harp, vibraphone, clarinet) plus numpy synth layers (glass, sub pad).
- Every cue gets a voice-pocket EQ (−3.5 dB at 2.5 kHz, −1.5 dB at 1.2 kHz and 250 Hz) and is mastered to −23 to −24.5 LUFS.

## Mix and measurements (`measure_v1.json`)

Chain: narration → HPF → leveller → compressor → −16 LUFS; WEF → archive chain, 1.5 dB under the narration. Every bed ducks under the voice (narration and WEF): ambience −12 dB, foley −4 dB plus a 9 dB voice guard, and music −10 dB (200 ms attack, 500 ms release) plus a **20 dB voice guard**. Then a master gain to −14 LUFS and a look-ahead limiter with a 4× oversampled true-peak check.

| Check | Result |
| --- | --- |
| Full mix | **−14.01 LUFS integrated, −1.44 dBTP**, 0 clipped samples; limiter ceiling −1.5 dBFS, max 3.5 dB gain reduction; 1085.63 s |
| Speech over music, while a word sounds (5,128 windows of 400 ms) | **median 21.9 dB**, p5 16.8 dB, min 11.3 dB |
| Beds (sfx + ambience) under speech | max −21.6 LUFS-S (the title sting, 58–61 s), p95 −31.1 (rule ≤ −20: pass) |
| **The fall** (speck → end of HOLD, 579.78–582.77 s) | **digital silence** in the whole mix |
| Signal-drop dropout (5.04–5.57 s) | **digital silence** |
| BEAT after "Anup is unconscious." | max −45.7 LUFS-M (air floor only) |
| Her last WEF line | music stem: **digital silence** |
| Stems (LUFS-I / dBTP, after master gain) | narration −13.9 / −1.2 · WEF −15.5 / −1.7 · music −36.4 / −16.7 · sfx −32.0 / −2.6 · ambience −34.7 / −9.7 · **M&E −32.4 / −2.5** |

Speech-to-music and speech-to-everything-else by section (dB the voice sits above, in 400 ms windows while a word sounds):

| Section | Music present | Speech − music, median | Speech − music, closest 10 % | Speech − all other, median |
| --- | --- | --- | --- | --- |
| Cold open | 45 % | 24.7 | 20.8 | 17.4 |
| Promise | 100 % | 20.8 | 17.4 | 18.3 |
| Setup | 99 % | 22.5 | 18.9 | 19.6 |
| Re-hook, true summit | 94 % | 21.0 | 16.8 | 19.2 |
| DP1 | 33 % | 22.2 | 18.5 | 23.1 |
| Lens 1 | 100 % | 22.7 | 18.2 | 21.0 |
| The turn | 41 % | 23.8 | 19.5 | 18.2 |
| DP2 | 100 % | 21.5 | 17.2 | 16.1 (summit wind + pulse + masks: the densest bed) |
| The fall | 0 % | – | – | 17.6 (room tone) |
| The same hour | 100 % | 21.7 | 18.3 | 19.2 |
| Anup Rai | 85 % | 21.9 | 18.4 | 20.5 |
| Lens 2 | 100 % | 22.3 | 18.6 | 21.4 |
| The search | 0 % | – | – | 23.6 |
| What changed | 100 % | 21.7 | 17.2 | 21.1 |
| Close | 0 % | – | – | 22.2 |
| Memorial | 79 % | 20.9 | 17.2 | 18.1 |

**M&E for the dub:** the M&E's ducking follows the English narration. The Hindi lines start within about 0.3 s of the English ones (playbook §5), so the music still dips under them. The M&E carries no limiter; put a −1 dBTP limiter on the dub's master bus and re-measure.

**Tighten if a listen asks for it:** `MUSIC_GUARD_DB` / `MUSIC_DUCK_DB` in `mix.py`, or the music rows' gain (−6 dB) in `cues.py`. Neither needs a re-compose.

Re-run:
```bash
cd episodes/02-manaslu-2022/sound
PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python
$PY make_sfx.py                       # only if the generators change (~2 min)
$PY cues.py                           # cue_sheet.csv + key_times.json (reads edit/edl.json programmeEnd if present)
/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin/python music/compose_score.py   # ~2.5 min, all 12 cues
sbatch mix.slurm --keep-cues --tag v1 # ~5 min on sapphire
```

## Re-sync after picture lock

The edit (`../edit/edl.json`, built 6 Nov 05:27) already reads these sound times. The signal-drop black (5.04 s, 0.53 s), the altimeter squelch (468.817), the speck (579.775), the split map (621.255), the crackle (718.845) and the search transmissions (852.724) all match. Check these by eye and ear after picture lock:
1. **Title sting** hit at 60.55 s (frame 1817). The title card starts at 59.43 s: confirm the hit lands where the title text lands.
2. **Signal drop**: picture black 5.04–5.57 s (= gate G01); the EDL shot runs to 5.85 s while the wind returns at 5.57 s. If the picture re-acquires later, move `A01`'s start with it.
3. **Foley on picture** (sync `narration` today, as no shot carries them): the ski-binding clicks (34.6, 517.8, 573.1 s; AI_SKI_BINDING), the rope and carabiners (211.6, 450.8, 453.2, 455.6 s), the shovel (651.1 s), the helicopters (698–713 s, 871–879 s; AI_HELI_CLOUD).
4. **Mid-rolls** 336.873 and 773.958 s: MUS4 and MUS9 now end on those points.
5. If any narration line is re-rendered: re-run `cues.py`, `music/compose_score.py` (every cue re-anchors) and `sbatch mix.slurm --keep-cues --tag v2`. The edit must re-run its EDL from the same timeline.

## Credits and licences

- **Music:** the original score, composed in code for this episode (`music/compose_score.py`) and owned by the channel. It is rendered with the **MuseScore_General.sf2** SoundFont v0.2, MIT licence (S. Christian Collins, from FluidR3Mono by Michael Cowgill and FluidR3 by Frank Wen; Grand Piano samples public domain). MIT does not ask for an on-screen credit for rendered music. No library or third-party tracks are used.
- **Procedural SFX:** everything in `BULK/sfx_gen/` (this episode) and episode 01's `sfx/gen/` (air floor, room tone, oxygen regulator, radio squelches and static) is synthesised in code and owned by the channel.
- **CC0 recordings** (Freesound; licences checked on each page 25 Oct 2026 for episode 01; no credit required; optional courtesy lines):
  - "Gas Mask breath" by Nuclearoid (https://freesound.org/people/Nuclearoid/sounds/435825/), breath under masks
  - "Tent Fabric Blow in Heavy Wind.wav" by bmacphail (https://freesound.org/people/bmacphail/sounds/569539/), Camp 3 tents
  - "Climbing gear sound.aiff" by zgsharon (https://freesound.org/people/zgsharon/sounds/89692/), a gear shift in the close
  - "Vehicle_Helicopter_Flyby_Close_Stereo.wav" by Nox_Sound (https://freesound.org/people/Nox_Sound/sounds/546806/), the Anup Rai helicopters (distanced)
  - "UH-1 helicopter.wav" by Rmutt (https://freesound.org/people/Rmutt/sounds/156906/), the search flight (distanced)
- **Her voice:** WEF talk, CC BY 3.0 (already credited in the pinned comment per `../sources.md`).
- Suggested addition to `../sources.md`: a "Sound and music" section with the list above. `sources.md` is not edited here.
- No NC material, no copyrighted tracks, no AI music.

## Not done / open

- **Listening pass:** check the glass layer's level under her WEF clips, the pizzicato density in lens 1, the pulse level just before the speck, and whether the crampon synthesis reads as crampons on a TV.
- **Real crampons:** still none under CC0. If the creator records some in Kathmandu (episode 01 README, "Record your own"), point FL04/FL05/FL10 at them.
- The narration master used is dated 6 Nov 04:56 (t07 and w03 name re-renders included). If a newer master lands, re-run (point 5 above).
- Nothing is committed.
