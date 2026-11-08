# Episode 02 (Manaslu 2022): Hindi dub

Hindi audio track for **cut v5** (narration v5.5, `edit/edl.json` programme 1016.326 s), made with episode 01's
method: Chatterbox Multilingual `hi`, voice reference = the synthetic Kokoro **hm_psi** clip
(`episodes/01-everest-1996/dub_hi/pilot/psi_ref.wav`, md5 f2efcafd…; no real person cloned), the pilot-B settings
(exaggeration 0.55, cfg 0.5, temperature 0.75), phrase-level direction, best-of-N takes with a Hindi Whisper check,
assembled on the English timing and mixed over the v5 M&E.

**Status:** rendered and measured; **nobody has listened yet.** Every Hindi line is new wording and needs the
creator's approval (`REVIEW.md` §1, one compact table). Do not upload before that.

## Files

| File | What |
| --- | --- |
| `ep02_mix_hi.m4a` | **The dub track to upload** (AAC 256k, 48 kHz stereo, as episode 01) |
| `/data/gpfs/projects/punim0406/da_dub_hi/ep02/ep02_mix_hi.wav` | Same mix, 48 kHz 24-bit WAV (bulky, so on punim0406) |
| `/data/gpfs/projects/punim0406/da_dub_hi/ep02/ep02_dialog_hi.flac` | Hindi dialogue stem at mix level |
| `dub_script_hi.md` | Line-by-line script: Hindi, the phrase direction as rendered, the English, fit |
| `dub_lines_hi.csv` | Same as a table (times, window, phrases, rendered length, stretch, ASR) |
| `REVIEW.md` | What the creator must approve and check by ear |
| `mix_hi_measure.json` | Loudness, true peak, length, intelligibility, gates |
| `lines_hi.py` | **The Hindi lines** (edit here) |
| `full/` | The pipeline (below); `plan_full.json` = every phrase, take, seed, pause and stretch used |

## How it was made

1. `lines_hi.py`: spoken Hindi adaptation of every English line of `voice/full/timeline_AP.csv` (194 lines, same
   order and ids). Her four WEF clips (c00, s08, k08, o09) are **not** dubbed: they play in her own English voice from
   `ep02_ME_wef_v5.flac`, with no Hindi over them (episode 01 had no archive voices, so nothing to copy there).
2. `full/common.py` + `plan.py`: each line is split into phrases at sentence ends, colons, quotes and '…' (commas stay
   inside a phrase), tagged (HOOK, NUM, NARR, QUOTE, ATTR, Q) and given pauses from the English pause map
   (`edit/words_AP.json`). Window per line = English start → next English start − a guard set by the timeline cue
   (BEAT/HOLD/MIDROLL: the scripted silence is never used; PAUSE/END ≥ 0.9 s; ¶ ≥ 0.5 s; ≥ 0.5 s before her WEF voice).
3. `full/gen_full.py` (`gen_full.sh`, Slurm array on gpu-a100-short/l40s/a100/h100): 4 seeds per phrase, 6 on the
   intense lines. 1,300-odd takes, about 6 GPU-minutes per shard.
4. `full/asr_full.py` (faster-whisper small, `hi`, as episode 01) + `full/prosody.py` (pitch level/range per take).
5. `full/assemble_full.py`: per-take QC as episode 01 (char error, junk tail, extra words, inner silence, length),
   then the best combination per line (char error + prosody + stretch + pause squeeze), placed on the English start.
6. `full/mix_full.py`: episode 02's own narration chain (`sound/mix.py`), matched to the English v5 narration stem
   (−13.85 LUFS), + `ep02_ME_wef_v5.flac`, one gain to −14 LUFS, look-ahead limiter to ≤ −1 dBTP, sample-exact length.
7. `full/asr_lines_full.py` (Whisper on every assembled line, Hindi + an English back-translation),
   `build_docs.py`, `full/make_review.py`.

Rerun: edit `lines_hi.py` (and `MANUAL` in `full/common.py` if the line has manual direction), then
`cd full && python3 plan.py && sbatch gen_full.sh` (only missing takes render) `&& sbatch asr_full.sh && sbatch final.sh`.

## What changed versus episode 01

Same voice, same reference, same generation settings, same QC and mix chain. What is new (the creator asked for
"even better than episode 01"):

1. **Wording, written for speech from the start.** Episode 01 had to be tightened after rendering into clipped,
   verb-less lines (its review flagged lines 23 and 40 "sound like notes") and 8 % stretches. Here the Hindi was written
   to the measured pace of the voice first, and every line that needed more than ~3 % stretch was **rewritten shorter**
   rather than squeezed (five render rounds: 11 lines over their window and 20 stretched > 3 % after the first, none
   over and 7 phrases at 3-4.7 % after the last; episode 01 had 23 phrases over 3 %, up to 7 %). Everyday Hindustani, not Sanskritised: रस्सी, ढलान,
   बर्फ़, हादसा, ख़तरा, हुनर, मज़दूरी; English only where people really say it (एवलांच, कैंप थ्री, बेस कैंप, समिट विंडो).
2. **Mood direction.** Each line has a mood from the English: LEAN (summit morning t14–k12a: takes with more pitch
   movement), FALL (k13–f06: slower, lower takes; pauses ×1.4; '…' held), WEIGHT (Anup Rai a01–a19, w03–w04: slower,
   plainer; pauses ×1.2), CLOSE (x01–o08: slower, pauses ×1.2, a +2 dB low shelf below 200 Hz for a closer sound).
   Take choice uses each take's pitch level and range (new `prosody.py`) and speaking rate; any take far off the
   voice's own pitch is penalised, and phrases of one line are kept at the same pitch. More seeds (6) on those lines.
3. **Cues land with the English.** Lens openings/closings (l01, n02, n11), the Rewind line (x05), "What would you have
   done?" (x14), t01, m01, u03, q03a, h01, a01, o01 and every HOOK/Q line start exactly on the English start (never early),
   so the page-turn and tape-rewind sounds and the cuts still meet the words.
4. **Smoother joins.** 80 ms of each phrase's natural decay is kept (episode 01: 45 ms), raised-cosine fades
   (15 ms in / 70 ms out instead of 8/30 linear), one continuous −60 dB room-tone bed under the whole track; commas stay
   inside a phrase so the voice breathes there itself.
5. **Names the Nepali way.** गुरुङ, पासाङ, छिरिङ, शेर्पा, काठमाडौं, संखुवासभा, स्वयम्भूनाथ in the script. The voice read the
   letter ङ as an n (Whisper: गुरुन / पासान in every take), so it is given ंग (Whisper: गुरुंग / पासांग). Two wordings were
   changed after the whole-line Whisper check showed a risk of mishearing: 'नई रस्सियाँ' was heard as 'नहीं रस्सियाँ'
   (now 'ताज़ा रस्सियाँ'), 'आपकी स्की' as 'आप किसकी'.
6. **Mix intelligibility.** The beds were ducked under the English voice; where the Hindi speaks and the English did
   not, the M&E now dips up to 4 dB more (80 ms attack, 350 ms release; never under her WEF voice). The picture's two
   silences (signal drop G01, the speck G02) are gated on the Hindi bed too, so they stay digital silence.
7. **Calibration.** The voice's real phrase length was refitted on this episode's takes (0.175 + syl / 4.73 s, with
   the longer tail) and is used for planning and QC.

## Result (measured, `mix_hi_measure.json`, `REVIEW.md`)

- 194 lines, all inside their window; 190 start exactly on the English start, 4 up to 0.25 s early, none late.
- 238 phrases: 202 at natural pace, 29 stretched ≤ 3 %, 7 at 3-4.7 % (s01, t20, n06, w09, w12); nothing slowed.
- Whisper small (hi) per line: word accuracy 0.74 (median 0.75), char error 0.15 (median 0.13); episode 01: 0.74 / 0.16.
- Mix: −14.05 LUFS-I (ffmpeg −14.1), true peak −1.44 dBTP; 48,783,648 samples = 1016.326 s = the English v5 mix and
  the v5 programme, sample-exact; M4A 1016.32 s. Hindi over M&E median 21.1 dB; the lowest windows are phrase edges
  and the same two stings that sit under the English (title sting 1:01, split-map sting 10:27).

## Upload (playbook §5)

1. After the creator approves the wording and has listened: YouTube Studio → the episode → **Languages → Add language
   → Hindi → Add dub** → upload `ep02_mix_hi.m4a` (it is exactly the length of the v5 master: 1016.326 s).
2. Only once the track is live, add the title-card line "Audio also in Hindi (हिंदी)" (the line only).
3. The Hindi narration is synthetic: keep YouTube's "altered or synthetic content" box ticked.
4. Publish kit: Hindi title + description (Studio → Languages), "हिंदी में देखें" at the top of the description and in
   the pinned comment.
5. If the picture or narration changes after v5 (any re-time), the dub must be re-assembled against the new timeline
   (`full/final.sh`); the takes stay valid.

## Disk

Takes, ASR cache, line renders, logs, the WAV and the dialogue stem live in `/data/gpfs/projects/punim0406/da_dub_hi/ep02/`.
Rejected takes were deleted after assembly (only the takes used in `plan_full.json` are kept).
