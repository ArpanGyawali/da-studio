# Voice test: storyteller narration (episode 01, Everest 1996)

**This is an AI narration test, not the episode audio.** The creator rejected the Chatterbox default voice
("doesn't feel like storytelling"). This round aims at a late-night true-story narrator: low,
close-mic and unhurried, building tension on the build-ups, with weight after reveals.

**Voices.** Every voice is a stock Kokoro voice, used either directly or through Chatterbox "voice transfer".
In voice transfer, a slow synthetic Kokoro clip (`refs/ref_<voice>.wav`, speed 0.85, a dark neutral
passage from `configs/story_ref_text.txt`) is given to Chatterbox as its reference. None of these
voices uses the creator's voice, a real person's voice or the Chatterbox default voice. `make_story.sh` refuses to run if a
reference is missing or lies outside `refs/`, because tts.py would otherwise fall back to the creator's clone.

## Candidates: cold open (`configs/cold_open.txt`, 109 words)

Each clip has a `_dry.mp3` (raw take) and an `_fx.mp3` (polished: +2.5 dB low shelf below 150 Hz,
−1.5 dB at 3.5 kHz, a very light 0.35 s synthetic room mixed in at −22 dB). Both MP3s are at −16 LUFS
and −1.8 dBTP, and the `.wav` beside them is the untouched take. The descriptions below come from measurements, not from listening:
- pitch median and spread
- spectral centroid (lower means darker)
- loudness range (LRA: more means more dynamic)
- a whisper word check

**Settings.** s1 = cfg 0.3 / exaggeration 0.6 / temperature 0.72; suspense lines 0.7 / 0.27. s2 = 0.25 / 0.66 / 0.75; suspense 0.76 / 0.22.

| Clip (`compare/story/`) | Timbre | Pace | Mood | Words |
| --- | --- | --- | --- | --- |
| `cb_am_onyx_s3_cold_open` **(pick)** | deepest: f0 101 Hz, dark, US | **140 wpm**, 46.6 s | s2 intensity, 8 % slower, longer gaps | clean |
| `cb_am_onyx_s2_cold_open` | deep: f0 100 Hz, centroid 360 Hz, US | 152 wpm, 43.0 s | most dynamic (LRA 5.7), spread 3.2 st | clean |
| `cb_am_onyx_s1_cold_open` | deep: f0 99 Hz, centroid 347 Hz | 154 wpm, 42.4 s | hushed, narrow (spread 2.7 st) | clean |
| `cb_bm_daniel_s2_cold_open` | low-mid: f0 132 Hz, centroid 404 Hz, UK | 139 wpm, 47.2 s | measured (LRA 4.1, spread 3.6 st) | clean |
| `cb_bm_daniel_s1_cold_open` | low-mid: f0 133 Hz, UK | 143 wpm, 45.6 s | flatter (LRA 3.2) | 1 slip ("client" heard as "kind") |
| `cb_bm_fable_s1_cold_open` | mid: f0 132 Hz, centroid 426 Hz, UK | 145 wpm, 45.0 s | expressive (spread 4.1 st, LRA 5.3) | clean |
| `cb_am_fenrir_s1_cold_open` | brightest: f0 149 Hz, centroid 602 Hz, US | 140 wpm, 46.6 s | most pitch movement (4.4 st), least hushed | clean |
| `cb_bm_george_s1_cold_open` | mid: f0 144 Hz, dark centroid, UK | 124 wpm, 52.9 s | slow but flat (LRA 3.1) | dropped "And" |
| `kokoro/kokoro_am_onyx_cold_open` (baseline, plain Kokoro, speed 0.87) | deepest: f0 87 Hz | 150 wpm, 43.7 s | even and smooth, no Chatterbox breath or grit | clean |

Earlier clips are still in `compare/`:
- `B_kokoro_bm_george` and `B_kokoro_bm_lewis`: plain Kokoro.
- `C_chatterbox_bm_george_transfer`: the documentary settings.

Clip A (the Chatterbox default voice) was rejected and has been deleted, along with the old `full/` run made in that voice.

**Pick: Chatterbox ← Kokoro am_onyx, s3** (`configs/story/cb_am_onyx_s3.json`: the s2 settings, tempo 0.92, gaps
0.6–0.85 s, 1.1 s between paragraphs).
- **Timbre.** It is by far the lowest and darkest voice (about 100 Hz, against 130–150 Hz for the others), which is the "voice in the dark" register the brief asked for.
- **Intensity.** It has the widest loudness range of the transfers, so the suspense lines can press without getting bright or shouty.
- **Clarity.** It said every name and number in the cold open correctly.
- **Pace.** Out of the box it was too quick (152 wpm). A 0.92 tempo plus longer gaps brings the cold open to 140 wpm, inside the 125–140 target.

**Runner-up: bm_daniel s2** (British, 139 wpm, clean), if the creator wants a less heavy, more conversational voice.

## Full narration

- `full_story/FULL_everest_1996_story_fx.mp3` is the listening copy and `_dry.mp3` the raw version.
  The source is `full_story/FULL_everest_1996_story.wav`, plus one wav per section in `full_story/0*.wav`.
- Length 1025.9 s (**17.1 min**), 2,544 words, 149 wpm overall (the cold open is 140; the body is denser prose
  with fewer pauses), f0 median 99 Hz.
- **Recording copy changes:** I retuned `recording_copy.md` for a more dramatic read:
  - `[DELIVERY: suspense]` added on "Whatever the reason, the ropes weren't ready…", "Then the storm arrived in full…" and "Nobody heard from Rob Hall again."
  - One comma added: "and cut his fee, to make it possible".

### Word check and rerolls

Checks:
- `slicecheck.py` transcribes each chunk on its own with whisper small.en and a names prompt. It treats Whisper's spellings and number formats ("2.10", "Hanson", "color") as matches.
- The whole-file `tools/tts_check.py` was run once too (`logs/story_check_round0.txt`). It cuts one transcript at line times, so it also flags words that drift across chunk boundaries.

**Problem found:** `tts.py --reroll` regenerates the whole section and puts every chunk that is not listed back on its base take. Round 2 therefore undid the fixes from round 1.

**What I did instead:**
- Each run was kept as a set of takes (rounds 1, 2 and 3).
- `splice.py` built every section from the take with the fewest differences for each chunk. It cuts in the middle of the room-tone gaps; every seam measures −59 dBFS, and pause lengths are unchanged.
- The choice made for each chunk is in `full_story/splice_log.csv`.
- Logs are `logs/story_slicecheck_*.txt`. The final check is `logs/story_slicecheck_final.txt`.

**Final result:** no missing or added words, and every number and time is correct. The lines still flagged are listed below and are the ones worth a listen.
The first six stayed the same in 3–4 independent takes, so they are most likely Whisper hearing run-together speech rather than the model misreading.

| Line | Script | Whisper heard |
| --- | --- | --- |
| 02_setup [08] | "cut his fee, to make it possible" | "feet" |
| 03_climb [16] | "he'd summit at three" | "summit it" |
| 03_climb [22] | "just in sight" | "just inside" |
| 03_climb [25] | "who'd talked" | "who talked" |
| 06_triage [02] | "Weathers' face" | "Wither's" |
| 08_aftermath [01] | "The wind stopped them" | "winds stop" |
| 09_close [23], [29] | Chuldum, Sya Kya | spelled "Chhaldum", "Sia" (names) |

**Not machine-checkable:** Whisper cannot confirm how the Sherpa and Tibetan names sound, so listen to every name in 08_aftermath and 09_close:
- Tsewang Smanla, Dorje Morup, Tsewang Paljor
- Lhakpa Chhiri, Ngawang names
- Madan K. C., Makalu Gau

## How to rerun

```bash
PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python
W=/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio
sbatch -p gpu-a100 make_story.sh candidates                       # all cb_*_s1/s2 cold-open clips (~6 min)
sbatch -p gpu-a100 make_story.sh pick configs/story/cb_am_onyx_s3.json   # its clip + every section (~8 min)
HF_HUB_OFFLINE=1 $W/.venv/bin/python slicecheck.py full_story     # per-chunk word check (~10 min CPU)
sbatch -p gpu-a100 make_story.sh round configs/story/cb_am_onyx_s3.json configs/story_takes_r3.txt takes/r3
HF_HUB_OFFLINE=1 $W/.venv/bin/python slicecheck.py takes/r3 03_climb      # score a take folder
$PY splice.py 03_climb takes/r1 takes/r3 takes/r2 --force 16=takes/r3     # assemble from clean chunks
$PY finish.py join full_story FULL_everest_1996_story.wav && $PY fx.py full_story/FULL_everest_1996_story.wav
$PY finish.py measure full_story/FULL_everest_1996_story.wav
```

The Kokoro baseline ran on the login node CPU with `tts.py text … --voice-config configs/story/kokoro_am_onyx.json --device cpu`
(268 s for 44 s of audio).

**Jobs** (all on gpu-a100, A100 80GB):

| Job | Run | Wall time |
| --- | --- | --- |
| 33753795 | candidates | 6:11 |
| 33753943 | pick (clip + full) | 8:00 |
| 33754742 | reroll round 1 | 8:05 |
| 33754998 | reroll round 2 | 6:16 |
| 33755068 | takes r1 | 6:17 |
| 33755069 | takes r3 | 6:31 |

The take folders were deleted after splicing.

## Narration v2 (25 Oct): hooks, script trims, pause map (`full_v2/`)

v2 changes the approved v1 takes without regenerating them:
- **New audio:** only the six hook lines plus one replacement line were generated. They use the same voice and settings (onyx s3).
- **Everything else is v1 audio:** it is cut or spaced with room tone.
- **Verified untouched:** every kept v1 line (158 of them, ±50 ms around each) is **sample-identical** to v1. See `full_v2/untouched_check.csv`, which gives a SHA-1 of the 16-bit samples for each line.

**Outputs.** `full_v2/01_…09_*.wav` (one per section), `FULL_everest_1996_story_v2.wav` (the source), `_dry.mp3` and `_fx.mp3`.
The big `_fx.wav` was deleted.
- **Length:** 1026.4 s (**17.1 min**). v1 was 1025.9 s.
- **Words:** 2,475 (v1 had 2,544).
- **Pace:** **145 wpm** effective, down from 149. While actually speaking the rate is 177 wpm.

**New lines** (`v2_lines/recording_copy.md`; the takes used are kept in `v2_lines/takes/`):
- **How they were made:** `make_story.sh hooks` produced one take per seed (4 jobs, 22 seeds, all on gpu-a100).
- **Word check:** each take was checked with `slicecheck.py` (logs `logs/v2_slicecheck_hooks_r*.txt`).
- **Common fault:** short suspense lines often picked up a spurious trailing word ("…come back down. Back!" / "Joe!" / "Yeah!").
- **Which take:** for each line I used a clean take, picking the slowest one at a normal level.

| Hook | Section | Line | Take |
| --- | --- | --- | --- |
| a | 03_climb | Not all of them would come back down. (suspense) | s19007 |
| b | 03_climb | But while Hall waited, something else was changing. Something you can't see. (1 s) The air pressure over Everest had been falling for days. (suspense) | s12007 |
| c | 04_lens1 | The answer isn't only about mountains. | s13007 |
| d | 05_turn | A weather study would later conclude that the falling pressure "should have provided a warning." | s1007 |
| e | 05_turn | And at first light, down on the Coll, someone would have to decide who could still be saved. (suspense) | s20007 |
| f | 07_lens2 | And high above him, Rob Hall was still alive. (suspense) | s5007 |
| g | 08_aftermath | That August he published his own account of that night. (replaces the old sentence + consultation dispute) | s12007 |

Each new line's speech level sits within the spread of its neighbours (−20.1 to −22.2 dB against −16 to −26 dB).
The hook wording is the orchestrator's draft (b and e were revised on 25 Oct). It **still needs the creator's rewrite and a fact-check**.

**Script trims** (commit 3f8551d). The cut audio is replaced by a 1.1 s paragraph gap:
- 03_climb: the bonus/sick dispute (4 chunks, 34.2 s).
- 04_lens1: the NTSB airline-crash line (2 chunks, 15.8 s).
- 05_turn: "A meteorological study … thirty metres a second …" (its own chunk, 5.9 s).
- 08_aftermath: "That August he published his own account. He said Krakauer …" (9.5 s) is replaced by hook g. "And Lopsang Jangbu?" keeps its v1 audio.

**Pause map.** Room tone is inserted in the existing gap, at the middle of the quiet, and never cuts a word:
- **How a target is applied:** "N s after X" means the total quiet after X becomes N s. Nothing is added when the quiet is already that long:
  - "Including Rob Hall himself.": 1.50 s through the section gap.
  - "What would you have done?": already 3 s.
  - "Big Pemba.": already 1.5 s.
- **"1.0 s before X":** 1.0 s is added on top. "Andy Harris was never found." therefore gets 1.5 + 1.0 = 2.5 s before "Then the storm…".
- **Sentences inside a chunk:** for "It's now two-ten.", "They let Weathers and Namba be.", "His body was not found.", "He waited." and the names, `v2_words.py` finds the silence at the sentence break. It uses word timestamps plus the quietest run below −48 dBFS.
- **Name roll:** 1.0 s between the names in each roll line and 1.5 s after each line. That is my reading of "1.0 s between the two name lines".
- **Room tone:** tts.py's own −60 dBFS pink bed, the same generator and spectrum as v1, blended with 30 ms equal-power fades. Seams measure −53 to −61 dBFS.
- **Totals:** 28 room-tone pauses actually inserted (19.7 s, plus the 2 s of start pads; 3 more targets needed nothing) and 6 hooks (40.0 s including their gaps). The cuts removed 65.5 s.

**Logs:**
- **`full_v2/insertions_v2.csv`:** every edit. Columns: section, kind, after/before line, existing gap, target, inserted s, removed s, position in the section and in the FULL file.
- **`full_v2/timings_v2.csv`:** drives the cue sheet. It has 166 `line` rows (absolute start/end in the FULL wav), 2 `midroll` rows, 30 `pause_inserted` rows and the `pause_scripted` rows.
  - **Pause rows:** they span the whole quiet between two lines.
  - **Line edges:** they follow tts.py's speech-edge definition: first/last sample above −45 dBFS for v1 chunks, and the −48 dBFS quiet edges at in-chunk breaks.
  - **MP3 offset:** times refer to the wav. The MP3s carry the normal encoder delay of about 25 ms unless the player is gapless.
- **`full_v2/tts_lines.csv`:** section-relative times, for `slicecheck.py full_v2`.

**Word check.** `logs/v2_slicecheck_full.txt` covers all 166 lines of v2:
- **New lines:** all 8 are clean.
- **Same flags as v1:** "fee"/"feet", "summit it", "just inside", "who'd", "Weathers'", "winds stop" and "Chuldum".
- **New flags on old audio:** two v1 chunks are now transcribed in two pieces, and Whisper hears "the account say" and "Weathers in Namba". Their samples are identical to v1, so this is Whisper working with less context, not a change.

**Rebuild:**
```bash
HF_HUB_OFFLINE=1 $W/.venv/bin/python v2_words.py           # in-chunk breaks -> full_v2/inchunk_breaks.json
sbatch -p gpu-a100 make_story.sh hooks configs/story/cb_am_onyx_s3.json "7 1007 2007"   # more hook takes
HF_HUB_OFFLINE=1 $W/.venv/bin/python slicecheck.py v2_lines/takes/s1007                 # word-check a take
$PY v2_build.py                                              # edit list + CLIPS at the top of the file
$PY finish.py join full_v2 FULL_everest_1996_story_v2.wav && $PY fx.py full_v2/FULL_everest_1996_story_v2.wav
rm full_v2/FULL_everest_1996_story_v2_fx.wav
```

## Narration v3 (30 Oct): three creator-approved cuts (`full_v3/`)

v3 is v2 with three cuts. **No new audio was generated.** Every other v2 edit (hooks, pauses, cuts, mid-roll pauses) is unchanged.

| Cut | Section | Removed | Net change |
| --- | --- | --- | --- |
| The whole line "And judging how cold someone is … right only about half the time." (183 cases) | 07_lens2 | 1 chunk; the gap stays the usual 1.1 s PARA | −11.33 s |
| "The accounts differ." (in-chunk sentence; v2_words.py now has a break after "…below him.") | 08_aftermath | the sentence; then a 1.1 s PARA before "Hall, on the radio, …" | −1.65 s |
| "…four-fifteen, ~~the accounts say four-fifteen or four-thirty-one,~~ Hall came on the radio…" (new `wcut` kind: a mid-sentence word cut) | 05_turn | the clause; it leaves a 0.30 s comma pause | −2.70 s |

- **Length:** 1010.77 s (16.85 min), down from 1026.45 s. That is −15.68 s, with 165 lines.
- **Untouched audio:**
  - All 157 kept v1 lines are sample-identical to v1 (`full_v3/untouched_check.csv`). The word-cut line is compared in its two kept pieces.
  - 163 of the 166 v2 lines are sample-identical to v2 (`full_v3/untouched_vs_v2.csv`). The other 3 are the three cut lines.
  - Sections 01–04, 06 and 09 are byte-identical to v2.
  - v3's own room tone comes from separate seeds, so `v2_build.py v2` still rebuilds v2 bit for bit (checked).

**How the word cut is made.** `v2_words.py v3` finds the cut points with faster-whisper word timestamps and 10 ms RMS frames, and writes them to `full_v3/word_cuts.json`:
- **Left side:** it keeps the comma pause after "four-fifteen," (the −48 dBFS quiet run at 3.450–3.715 s in v1 05_turn). The cut is at 3.685 s, and the 30 ms blend stays in room tone.
- **Right side:** in v1, "thirty-one, Hall" has no pause. Between the two words there is only a breathy, voiced dip of about −37 dBFS at 6.425–6.48 s.
  - Resuming at the dip's left edge left an "uh". Whisper heard it as "the hole" or "the haul".
  - So the cut resumes at the dip's minimum (6.445 s, −39.6 dBFS) with a 25 ms equal-power fade-in over room tone (`logs/v3_wcut_resume_test.txt`).
- **Fill:** 0.065 s of room tone between the two sides, so the pause is 0.30 s.
- **Hook d:** it sits in the earlier in-chunk gap after "snow was falling.". Both edits apply in one pass, with no overlap.

**Checks.** See `logs/v3_joincheck.txt`, `logs/v3_slicecheck_cut_sections.txt` and `logs/v3_wcut_resume_test.txt`.

**Rebuild:**
```bash
HF_HUB_OFFLINE=1 $W/.venv/bin/python v2_words.py v3      # v2 breaks + the new break + word_cuts.json -> full_v3/
$PY v2_build.py v3                                       # EDITS + EDITS_V3 -> full_v3/ (+ untouched_vs_v2.csv)
$PY finish.py join full_v3 FULL_everest_1996_story_v3.wav && $PY fx.py full_v3/FULL_everest_1996_story_v3.wav
rm full_v3/FULL_everest_1996_story_v3_fx.wav
HF_HUB_OFFLINE=1 $W/.venv/bin/python v3_joincheck.py    # transcripts, pause lengths and RMS at the joins
cd ../edit && sbatch word_timings.slurm v3 --fill-from v2   # -> edit/words_v3.json
```

## Narration v4 (30 Oct): v3 plus hook h after the cold open (`full_v4/`)

v4 adds one new line, approved by the creator, right after "Including Rob Hall himself.":

> A storm is coming. Before it's over, eight people will be dead on this mountain. This is the story of the one decision everything turned on: why a careful man made it, and what you would have done in his place.

**How the takes were made.** The text is in `v4_lines/recording_copy.md`. There are 10 takes, one per seed: 7, 1007, …, 10007 (jobs 34052859 and 34052860 on gpu-a100). They use the same onyx s3 config and "calm" delivery as the v2 hooks. Results:
- **8 match exactly** under `slicecheck.py` (`logs/v4_slicecheck_hooks.txt`). s5007 and s9007 say "The storm".
- **Usable for phrasing:** s4007, s6007, s8007 and s10007 run the colon or the sentence breaks together.

**The take used: s7.**
- **Read:** the calmest pitch movement of the clean takes (spread 2.3 st, against 3.2 for the cold open), so it is the least "salesy".
- **Pauses:** the clearest after "coming." (0.48 s); 0.30 s at the colon after "turned on"; 0.40 s after "made it,".
- **Length and level:** 13.0 s of speech, at −23.5 dBFS (cold-open lines measure −19.2 to −23.9).
- **Runner-up:** s1007.

**The edit** is in `EDITS_V4` (`hook`):
- 1.3 s of quiet after "himself.", then the clip.
- Then 1.5 s of quiet in the section, plus the 1.2 s section gap and 02_setup's 0.15 s lead-in (2.85 s to "In the spring of 1996").
- Its room tone uses its own seeds.

**Results:**
- **Length:** inserted 15.674 s, total 1026.45 s (17.11 min).
- **Untouched:** 165 of 165 v3 lines are sample-identical (`untouched_vs_v3.csv`). Sections 02–09 are byte-identical to v3, and `v2_build.py v2` and `v3` still rebuild bit for bit.
- **Word check:** `slicecheck.py full_v4 01_cold_open` matches exactly (`logs/v4_slicecheck_cold_open.txt`).

**Rebuild** (`full_v4/inchunk_breaks.json` and `word_cuts.json` are copies of v3's):
```bash
sbatch -p gpu-a100 make_story.sh hooks configs/story/cb_am_onyx_s3.json "7 1007 2007" v4_lines
$PY v2_build.py v4 && $PY finish.py join full_v4 FULL_everest_1996_story_v4.wav && $PY fx.py full_v4/FULL_everest_1996_story_v4.wav
cd ../edit && sbatch word_timings.slurm v4 --fill-from v3
```

## Narration v5 (2 Nov): the closing line (`full_v5/`)

v5 is v4 plus one line, approved by the creator, in 09_close:

> Next on Decision Altitude: Lukla, the runway with no second try. Subscribe, so you're there for the next decision.

It sits after the scripted 3.0 s silence that follows "What would you have done?" (kept whole). After it come 1.5 s of room tone, then "There's one last thing worth remembering."

**Takes.** The text is in `v5_lines/recording_copy.md`. There are 16 takes: seeds 7, 1007, …, 8007, each in two deliveries, `h_i` (calm, as the hooks) and `h_iw` (warm). Jobs 34174621 and 34174622 ran on gpu-a100. Results (`logs/v5_slicecheck_takes.txt`):
- **14 match exactly.** In s6007 and s8007, the warm take says "Decision Attitude".
- **Several mispronounce Lukla:** whisper heard "Luke La", "Leuchler" or "Luchla".

**The take used: s2007 calm (`h_i`).**
- **Lukla:** whisper hears it as "Lukla" in context.
- **Pauses:** 0.21 s at the colon and 0.27 s after "try.".
- **Lift on "Subscribe":** +4.4 st above the line's median, a slight lift. Other takes run +5 to +6.4.
- **Length and level:** 7.6 s, at −21.4 dBFS (the question measures −19.9).
- None of the takes pauses after "Subscribe," except s7 calm, whose "Lukla" is less clear.

**The edit** is `EDITS_V5`, a `replace` with nothing spoken removed:
- The clip goes in the middle of the 3 s room-tone gap, and 0.75 s of that gap's room tone is taken out.
- The quiet is 3.0 s before the line and 1.5 s after it.
- Its room tone uses its own seeds.

**Results:**
- **Length:** inserted 9.10 s net, total 1035.55 s (17.26 min).
- **Untouched:** all 167 v4 lines are sample-identical (`untouched_vs_v4.csv`), and every section except 09_close is byte-identical.
- **Word check:** `logs/v5_slicecheck_close.txt`.

**Rebuild:**
```bash
$PY v2_build.py v5 && $PY finish.py join full_v5 FULL_everest_1996_story_v5.wav && $PY fx.py full_v5/FULL_everest_1996_story_v5.wav
cd ../edit && sbatch word_timings.slurm v5 --fill-from v4
```

## Narration v6 (2 Nov): the mid-video line at the end of 04_lens1 (`full_v6/`)

v6 is v5 plus one line, approved by the creator. It sits 1.0 s after "…judged by a brain short of oxygen.", and the quiet after it runs 1.5 s through the section gap to "By four o'clock, snow was falling.":

> Every episode, we stop at one decision like this. Subscribe, and you'll be there for the next one. Now, back to the mountain.

No mid-roll or scripted pause is touched.

**Takes.** The text is in `v6_lines/recording_copy.md`. There are 24 takes: 8 seeds × 3 deliveries (`h_j` calm; `h_jw` warm, then "Now, back to the mountain." as suspense; `h_jc` calm, then suspense). Jobs 34207382 and 34207383 ran on gpu-a100.
- **21 match exactly** (`logs/v6_slicecheck_takes.txt`).
- **Rejected on words:** s1007 adds "Why go?" or says "stop a"; s8007 calm says "mountains".

**The take used: s4007 `h_jw`.**
- **"Subscribe":** lifts +5.4 st above the line's median.
- **"Now, back to the mountain.":** 1.8 st below the rest of the line and the slowest of all the takes (2.0 words/s against 3.1). It follows a 1.1 s beat.
- **Length and level:** 8.4 s, at −23.6 dBFS.
- **Runner-up:** s5007 calm.

**The edit** is `EDITS_V6` (`hook`). `after_gap` 1.501 is the minimum here: the clip's 0.1 s margin, 0.05 s of section tail, the 1.2 s gap and the 0.15 s lead-in.

**Results:**
- **Length:** inserted 9.41 s, total 1044.96 s (17.42 min).
- **Untouched:** all 168 v5 lines are sample-identical, and only 04_lens1 differs.
- **Word check:** `slicecheck full_v6 04_lens1` matches exactly.

**Rebuild:**
```bash
$PY v2_build.py v6 && $PY finish.py join full_v6 FULL_everest_1996_story_v6.wav && $PY fx.py full_v6/FULL_everest_1996_story_v6.wav
cd ../edit && sbatch word_timings.slurm v6 --fill-from v5
```

## Narration v7 (5 Nov): the closing line names the new next episode (`full_v7/`)

The next episode changed from Lukla to Manaslu, 2022. v7 is v6 with the v5 closing line replaced, in the same slot, by
the creator-approved line (4 Nov):

> Next on Decision Altitude: Manaslu, 2022, the ski down from the top. Subscribe, so you're there for the next decision.

**Takes.** `v7_lines/recording_copy.md` ("2022" is read "twenty twenty-two"). 24 takes: 12 seeds × `h_k` (calm, as v5) and
`h_kw` (warm); jobs 34352202–04. `logs/v7_slicecheck_takes.txt`: 21 match exactly; s5007 (both) and s10007 calm say
"Manus Lue", s9007 warm says "you are".

**The take used: s2007 calm (`h_k`)**, the same seed and delivery as the approved v5 take.
- **Fits at natural pace:** 8.03 s of speech, no time-stretch. The slot from the end of the question's 3 s silence
  (962.68 s) to 0.8 s before "There's one last thing" (971.78 s) is 8.30 s.
- **Pauses** (Whisper words): 0.56 s at the colon after "Altitude", 0.38 s after "2022", 0.84 s after "top.".
- **Level and pitch:** −23.8 dBFS (v5 line −21.4; the dialogue chain levels it); pitch spread 7.0 st, the calmest of the
  clean takes.
- **Runners-up:** s7 warm (8.03 s), s2007 warm (7.14 s, livelier).

**The edit** is `EDITS_V7`: the v5 `replace`, with `h_k`, `before_gap` 3.0 and `after_gap` 1.07
(12.10 − 3.0 − 8.03), so the block is exactly as long as v5's. Its room tone uses its own seeds (9000…).

**Results:**
- **Length:** 1044.96 s, sample-identical in length to v6 (25,078,998 samples). Nothing after the line moves.
- **Line:** 962.680–970.710 s; quiet before it 3.000 s (the question's silence, whole), after it 1.070 s.
- **Untouched:** 169 of 170 v6 lines sample-identical (`untouched_vs_v6.csv`); sections 01–08 byte-identical; the full
  file differs from v6 only at 961.181–971.245 s (inside the room-tone gap around the line).
- **Word check:** `logs/v7_slicecheck_close.txt` (the new line matches; the only flag is the unchanged v1 "Chuldum").
- `edit/words_v7.json` = `words_v6.json` with this one line re-transcribed (`edit/words_v7_derive.py`); every other
  line's word times carry over, because every other line is sample-identical at the same time.

**Rebuild:**
```bash
sbatch -p gpu-a100 make_story.sh hooks configs/story/cb_am_onyx_s3.json "7 1007 2007 3007" v7_lines   # (+ 4007…11007)
$PY v2_build.py v7 && $PY finish.py join full_v7 FULL_everest_1996_story_v7.wav && $PY fx.py full_v7/FULL_everest_1996_story_v7.wav
rm full_v7/FULL_everest_1996_story_v7_fx.wav
cd ../edit && HF_HUB_OFFLINE=1 $W/.venv/bin/python words_v7_derive.py
```

## Names check (`names_check/`)

`names_check_dry.mp3` (81 s) reads all 42 names and places once each, with 0.8 s between them. They use the spellings in `recording_copy.md`, so the South Col is "South Coll".
- **Timings:** `names_check.csv` and `.srt`.
- **How it was made:** 4 takes, then the cleanest take of each item, assembled with `splice.py` (log `logs/names_check_slicecheck.txt`).
- **Whisper flags:** it still flags "Ngawang Norbu" (as "Gauang") and "Hillary Step" (as "Stebb", in every take). Whisper cannot judge any name, so listen to them all.

## Reminders

- **YouTube:** if any of this AI voice is used in a published video, tick "altered or synthetic content" on upload
  (do the same for Facebook's AI label). See `AI_VOICE_NOTICE.md` in each output folder.
- **Watermark:** Chatterbox output carries Resemble's inaudible **PerTh watermark**. Never try to remove it; the
  `_fx` processing (EQ plus a light room) does not target it.
- **House rule:** the AI is a tool, not the author. The creator still owns the cold open, the decision points and the close.
- **Not committed:** this folder is not committed to git.
