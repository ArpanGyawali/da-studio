# Hindi dub pilot: directed delivery, lines 1–20 (0:00–2:25)

**What to judge:** these are two AI narrations of the same 20 directed lines, laid over the episode picture and the v7 music/SFX bed (English dialogue removed).
Nobody has listened to them yet. Every statement below comes from measurements or Whisper transcripts.

| Watch | Listen |
| --- | --- |
| `pilot_A_kokoro_psi.mp4`: **A**, Kokoro hm_psi (the chosen voice), phrase-directed | `pilot_A_kokoro_psi.mp3` |
| `pilot_B_chatterbox_psiref.mp4`: **B**, Chatterbox Multilingual (hi), voice reference = a 10 s hm_psi clip | `pilot_B_chatterbox_psiref.mp3` |

Clip details:
- **Length:** 145.8 s. The pilot ends where English line 21 starts, with a 1 s fade.
- **Picture:** the picture is a stream copy of `renders/01-everest-1996/Ep01-Episode_master.mp4`.
- **Synthetic content:** both voices are synthetic. B is a voice transfer from a synthetic Kokoro voice, and no real person is cloned. Tick YouTube's "altered or synthetic content" box.

## How it is built

1. **`direction.py`** splits each line into phrases at breath points and gives each phrase a delivery tag. Gaps are named by type, and the style sheet is in the file header.
   - **Speeds by tag:**
     - HOOK 0.92 (max 1.00)
     - NUM 0.95 (max 1.02)
     - NARR 1.04 (max 1.10)
     - QUOTE 0.98 (max 1.06)
     - ATTR, the attribution inside a quote, 1.10 (max 1.12)
     - Q, questions, 0.94 (max 1.00); a Q phrase ends in "?"
   - **Gaps (nominal / minimum, seconds):**
     - breath 0.12 / 0.08
     - comma 0.28 / 0.18
     - sentence 0.50 / 0.36
     - before a key word 0.50 / 0.35
     - before a quote 0.32 / 0.25
     - after a hook sentence 0.70 / 0.50
   - **Source of the gap values:** they follow the English v4 pause map (`edit/words_v4.json`), where English commas breathe for 0.26–0.38 s and sentence ends for 0.44–0.58 s.
2. **`windows.py`** sets each line's window. It runs from the English start to the next English start, minus 0.25 s. Two pauses are protected: a scripted pause is never used (line 5 keeps its 2 s), and at least 0.8 s is kept after a hook or visual pause (lines 4 and 10).
3. **`fit_kokoro.py` (A)** renders every phrase separately with `pron.py` fixes applied, then trims, levels and fades each phrase. If a line overruns its window, it squeezes the gaps and raises the speed in 0.01 steps up to the tag's maximum. It then lays the line on a −60 dB room-tone bed, using the same recipe as wap-studio `tts.py` `room_tone`.
4. **B:**
   - **`gen_b.py`** renders three to six seeds per phrase (exaggeration 0.55, cfg 0.5, temperature 0.75).
   - **`select_b.py`** keeps the take with the lowest Whisper character error, with a penalty for runaway length.
   - **`assemble_b.py`** time-scales each kept phrase toward A's phrase length (ffmpeg atempo, clamped 0.87–1.15) and uses A's pauses.
5. **`mix_pilot.py`** runs the dialogue through `sound/mix.py`'s dialogue chain, read-only. It then matches the English v7 dialogue stem over the same span and adds the v7 ambience, drones, SFX, foley and music stems. The master limiter is the same as v7.
   - **Result:** A comes out at −14.27 LUFS and B at −14.25 LUFS, against −14.28 LUFS for the English v7 mix over this span. True peak is −1.4 dBTP for A and −1.3 dBTP for B.
   - **Limitation:** the beds were ducked under the *English* voice, so where the Hindi phrasing differs, ducking is approximate.

## Fit (seconds of slack inside each window; all 20 lines fit in both)

| Line | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | .19 | .46 | .10 | .20 | .04 | .19 | .65 | .39 | .09 | .16 | .03 | .11 | .02 | .02 | .06 | .09 | .04 | .02 | .52 | .11 |
| B | .21 | .47 | .13 | .22 | .28 | .32 | .70 | .55 | .15 | .20 | .14 | .24 | .08 | .00 | .24 | .15 | .20 | .03 | .72 | .65 |

**Speeds in A** (from `plan_a.json`):
- The highest narration speed was 1.09, in lines 11, 13 and 14. Attribution phrases ran up to 1.12, in line 16.
- Lines 6, 11, 12, 13, 14 and 16 needed every gap at its minimum.

**Tempo in B:**
- B's raw takes are faster than psi, so many phrases are slowed with tempo 0.87.
- In line 11, "रॉब हॉल।" is sped up to 1.27.
- Listen for time-stretch artefacts in both.

**Measured psi rate.** The rate is 3.81, 4.09 and 4.37 syllables per second at speeds 0.90, 1.00 and 1.10 (`calib/`, 35 sentences, silence trimmed). The old CSV estimate assumed 4.5.
- **`syl.py`:** now has `PSI_RATE`, `psi_rate()`, `pause_allowance()` and `est_seconds()`. On lines 1–20 the estimate lands within 6 % of the real assembled length on average.
- **`build_dub.py`:** now uses the same window rule as the pilot and estimates at speed 1.08. `fits` is now yes, tight (within ±8 %) or no.
- **Rebuilt CSV:** 58 lines fit, 32 are tight and 77 do not. Most lines after line 20 will need tightening like lines 1–20.
- **Backups:** the copies from before the pilot are `dub_lines_hi_before_pilot.csv`, `dub_script_hi_before_pilot.md` and `lines_hi_before_pilot.py`.

## Wording

Before/after for every changed line is in `wording_changes.md`. The changes are written into `../lines_hi.py`, and the CSV and MD have been rebuilt.

**Creator to confirm on line 1:** "दोपहर के" was dropped, so "afternoon" is not spoken in the cold open; it is spoken in line 15.

## Pronunciation (`pron.py`)

**Kokoro G2P fixes:**
- **Sentence ends:** the danda `।` is now turned into `.`. espeak had dropped it, so sentences ran on with no sentence-final fall.
- **Flap:** espeak writes ड़/ढ़ as "r.", and the dot is a stop token in Kokoro, so it is now replaced with `ɽ`. The measured effect was small.

**Phoneme overrides, chosen by ear-free checks:**
- **टर्नअराउंड:** I tried espeak's own form, a hyphen, a space and two IPA strings.
  - English-mode Whisper heard "turnaround time" for every variant except the spaced one ("turn around time"). The earlier "failure" was Hindi Whisper's spelling, not the voice.
  - I kept the IPA string without the extra schwa.
- **एडवेंचर and कंसल्टेंट्स:** espeak lost the n. With the override, Whisper heard "Adventure Consultants"; without it, "AirVenture".
- **एक्सपीडिशन:** the override removes an inserted schwa. Whisper heard "Expedition", against "Experition" before.
- **न्यूज़ीलैंडर and सिएटल:** overrides applied. Whisper heard both as "New Zealander" and "Seattle" before and after, so the check could not tell the versions apart.
- **क्लाइंट्स:** respelled क्लाइन्ट्स, because espeak gave a nasal vowel with no n.
- **बजकर:** the override is `bʌɟkəɾ`.
  - **Why tried:** Hindi Whisper heard the initial "दो" as "तो" in lines 1 and 4.
  - **Result:** the check is not consistent. Line 4 is now correct, but line 1 still reads "तो" for A and "दो" for B.
  - **Action:** listen to "दो बजकर दस".
- **No change:** हैन्सन ("Doug Henson") and क्राकाउर ("Krakauer") came through unchanged. Line 42 (क्राकाउर) is outside the pilot.

## ASR (faster-whisper small; Hindi word accuracy / char error vs the line text; `asr_a.json`, `asr_b.json`)

| | Mean word acc | Mean char err | Median word acc | Median char err |
| --- | --- | --- | --- | --- |
| A (Kokoro psi) | 0.65 | 0.17 | 0.71 | 0.18 |
| B (Chatterbox ← psi) | 0.69 | 0.19 | 0.72 | 0.19 |

These differences are within the noise of this recogniser.

**Back-translation check:** English-mode Whisper was used as a rough back-translation. It recovers the meaning of most lines for both candidates.

**Misheard words to check by ear:**
- सूझबूझ, heard as "sleepiness / thoughts"
- बिना "उन्नीस सौ", the years: A line 11 was heard as "6th century"
- उनतालीस: B was heard as "40"
- तूफ़ान: A was heard as "Dufan"

## Needs a human ear

**Expression and emphasis:**
- Do the hook pauses land? Check before "दो बजकर दस", "एक नियम", "ज़िंदा लौटना" and "ख़ुद रॉब हॉल भी".
- Do the questions rise (line 10)?
- Is B's extra expressiveness real, and is it worth its artefacts?

**Accent and voice:**
- Accent and naturalness of both voices.
- Whether B still sounds like psi.

**Artefacts:**
- Phrase joins: there are clicks or breath cuts at phrase edges.
- Time-stretch artefacts in B.

**Pronunciation:** the names and loanwords listed above, and whether "छियानवे / सन छियानवे" reads naturally.

**Mix:** whether the bed ducking still sits right under the Hindi phrasing.

## Rerun

```bash
cd episodes/01-everest-1996/dub_hi/pilot
sbatch fit_job.sh                                   # A: render + fit + assemble (sapphire CPU, ~2 min)
sbatch gen_b.sh                                     # B raw takes (A100, ~7 min); ONLY=3,6 SEEDS="3007 4007" for more seeds
HF_HUB_OFFLINE=1 /data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/bin/python select_b.py
/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python assemble_b.py
/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python mix_pilot.py A   # and B
HF_HUB_OFFLINE=1 /data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/bin/python asr_lines.py a   # and b
```

**Speed and size:**
- **A:** Kokoro on CPU (8 threads) rendered 550 s of audio in 75 s.
- **B:** Chatterbox on an A100 rendered 808 s of audio in 560 s.
- **Downloads:** none in this round.
- **Disk:** this folder is about 555 MB, of which the two MP4s are 400 MB.
