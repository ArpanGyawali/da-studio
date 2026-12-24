---
name: da-hindi
description: Make the Hindi side of a Decision Altitude episode - adapt the script to spoken Hindi, render the dub on Spartan, pick takes, fit it to the English timeline, shorten lines that do not fit, and write the Hindi subtitles and publish texts. Use when the creator asks for the Hindi dub, Hindi audio, Hindi subtitles or Hindi title and description for an episode.
---

# Decision Altitude: Hindi dub, subtitles and texts

The routine worked out on episode 05 (`episodes/05-ba-5390/`, Dec 2026). The Hindi voice, its tone and the
"one picture edit serves both languages" rule are in `CLAUDE.md` ("Hindi dub narrator") and the playbook; do not
restate them. Start only when the English track exists (da-narration skill), because Hindi is fitted to its timeline.

## What is settled (do not ask again)

- Voice `scripts/voxcpm/refs/hi_expr_6.wav`, VoxCPM2, 20 steps, cfg 2.0, seeds **3007 and 3011**. The creator runs
  the full render on Spartan from a kit (alias `gagan-spartan`, path
  `/data/projects/punim0406/std/da/da_render/epNN/`); a handful of re-rendered lines run on the laptop.
- One Hindi line per English id, same order, including spare variants. No digits and no Latin letters in the lines
  file: numbers, years and times as Hindi words, a flight number digit by digit, names spelled as they sound.
- Fit: each Hindi line starts with its English line, sped up at most 10% (pitch kept). What still does not fit gets
  shorter wording, never more speed.
- Sources and credit lines stay in English in the Hindi description. Hindi thumbnail words are spare text only.

## Inputs

- `voice/lines_en.txt`, `voice/timeline_en_v1.csv`, `voice/ep05_en_v1.wav` (the final English track).
- `publish/PUBLISHING_GUIDE.md` section 6 for the publish texts (same facts, nothing added).
- The creator's approval: of the Hindi draft before any render, and of every shortened line.

## Order of work

1. **Adapt** into `voice/lines_hi.txt`: spoken, conversational Hindi from the English lines, not a literal
   translation, no new facts. Quotes from a transcript or a report stay faithful to the original words.
2. **Quality pass**, listed line by line in `voice/HINDI_QUALITY_PASS.md` (id, before, after, why): literal
   phrasing, name spellings, spoken number forms, units, and any place the Hindi says more or less than the source.
   Check: ids identical to `lines_en.txt`, no digits or Latin letters. Then the creator approves.
3. **Kit:** `voice/spartan/render_hi.slurm`, `check_and_pack_hi.sh`, `make_kit_hi.ps1` →
   `E:\Arpan_yt_extra\Decision Altitude\spartan_hi_epNN\`; steps in `SPARTAN_NARRATION_HI.md` (same four commands
   as English; scp-back destination without a trailing backslash). Rebuild the kit after any text change.
4. **Takes back:** unpack, `clean_lines.py --max-pause 0.35` per seed, `nvidia-smi`, then
   `LANG_PICK=hi DEVICE=cuda python -I scripts\voxcpm\pick_takes.py voice\lines_hi.txt PICKS CLEAN_s3007 CLEAN_s3011`.
5. **Fit:** `scripts\voxcpm\fit_dub.py voice\timeline_en_v1.csv voice\ep05_en_v1.wav PICKS voice\ep05_hi_v1.wav`.
   It prints the lines flagged SHORTEN and writes a fit csv (keep it as `voice/fit_hi_vN.csv`).
6. **Shorten.** A line that only runs late because the line before it does needs no change. For the rest, give the
   creator one table: id, seconds to cut, now, proposed, what changes. **Flag any change inside a quote.** After
   approval: edit `lines_hi.txt`, render only those lines on the laptop (`nvidia-smi` first; 2 to 8 minutes a line;
   background), check them, copy the chosen takes into the picks folder, fit again as `ep05_hi_v2.wav`.
7. **Subtitles:** `edit/build_captions_hi.py` → `edit/captions_hi.srt` from the final lines and the fit csv
   (2 lines, 40 visible characters, split only at spaces so no conjunct or matra is broken). Confirm first whether
   narration time equals film time (compare the English srt with the English timeline).
8. **Publish texts:** `publish/HINDI_TEXTS.md`: three titles under 70 characters (the pick first, closest to the
   English title), description with the chapter titles in Hindi at the same times and the AI paragraph in Hindi,
   a Hindi comment with the question, thumbnail words, and where each goes in Studio written as "if you see it"
   (Subtitles → Add language → Hindi → Title & description; upload the srt; audio track under Languages).
9. Report in `voice/NARRATION_HI_V1.md`; commit texts, csv and srt (never audio); push.

## Checks before handing over

- Fitted track length equals the English length; SHORTEN list is empty; no rate above 1.10.
- Srt: cue count, no overlaps, no 3-line cues, last cue time against the film length, UTF-8 without BOM.
- Chapter times in the Hindi description equal the English ones; every number matches the English text.
- Say what to listen to first, and that nobody has listened yet.

## What went wrong before (check for it)

- **The checker mishears number words.** The medium model flagged 19 lines, nearly all because it writes digits and
  Latin words. Re-check doubtful short lines with `large-v3`. On ep05 the age "उनतालीस" (39) was heard as "49" on
  four takes by both models: that cannot be settled by a checker, so it goes to the creator's ear, with a respelling
  ready.
- An idiom changed a fact ("एक हाथ भर" is an arm's length; the report said a hand-span). A phrase read as "that thin
  in total" instead of "thinner by". An added word ("fingers") was a new fact. Compare each number phrase with the
  source, not with the English.
- 9 lines were flagged too long; only 7 needed new wording. Shortening the opening radio quote dropped two words
  that are in the real call: tell the creator when a cut touches a quote.
- The laptop render looked stalled (13 s a step, a progress bar out of 934). It was only slow: the bar's total is a
  maximum, not the real length. Do not stop it; other apps holding GPU memory slow it further.
- A gendered verb ending slipped into a first-person line in the comment. Use neutral forms for the creator.
- Never read-modify-write Hindi files with `Get-Content -Raw`; use the Edit tool or Python with UTF-8, no BOM.

## Ask the creator when

- The draft is ready (before any render), and for every shortened or re-spelled line.
- A line cannot fit without losing a fact.
- A doubtful pronunciation needs a human ear.
