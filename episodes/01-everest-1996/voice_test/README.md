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

## Reminders

- **YouTube:** if any of this AI voice is used in a published video, tick "altered or synthetic content" on upload
  (do the same for Facebook's AI label). See `AI_VOICE_NOTICE.md` in each output folder.
- **Watermark:** Chatterbox output carries Resemble's inaudible **PerTh watermark**. Never try to remove it; the
  `_fx` processing (EQ plus a light room) does not target it.
- **House rule:** the AI is a tool, not the author. The creator still owns the cold open, the decision points and the close.
- **Not committed:** this folder is not committed to git.
