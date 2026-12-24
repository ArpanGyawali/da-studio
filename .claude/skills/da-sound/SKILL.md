---
name: da-sound
description: Design and mix the sound of a Decision Altitude episode (sound plan, effects, library music, radio treatment, loudness), build the Hindi mix by swapping the narration, and put the audio onto the rendered picture without re-rendering. Use when the creator says sound design, sound effects, music, mix, loudness, Hindi mix or audio track for an episode.
---

# Decision Altitude: sound and mix

Worked example: episode 05, `episodes/05-ba-5390/sound/` (`SOUND_PLAN.md`, `make_sfx.py`, `radio_filter.py`,
`mix05.py`, `cue_sheet.csv`, `mix_report.txt`). Rules on tone are in `CLAUDE.md`; this is the routine.

## What is settled (do not ask again)

- **Every cue hangs on a narration line id**, never on a programme time (`T(id)`, `PH(id, "phrase")` in `mix05.py`).
  The mix follows the narration timeline and the edl's `programmeEnd`.
- **Nothing decorative.** A sound is in only if it says where we are, what just happened, or that something stopped.
  One motif per film, counted (ep05: the click, exactly six).
- **Do not generate everything.** Use a good library recording where one fits; generate in code (seeded, owned by the
  channel) where none does or where the sound must be exact. The creator picks by ear from an A/B file
  (ep05: `edit/check/ab_generated_vs_vidiq.wav`).
- **Never** a recording of a real aircraft warning, a real radio call or a real person's voice. Radio lines are the
  narrator through `radio_filter.py`, under a card that says "transcript".
- **Music: Scott Buckley, CC BY 4.0**, downloaded files in `sound/bulk/music_lib/` (not in git). The credit line goes in
  every description, long video and Shorts: `Music by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au`
  and the track names in the long description. Music carries feeling, not every minute: leave whole scenes without it.
- **Loudness:** voice −16 LUFS before the master, master −14.0 LUFS integrated, limiter ceiling −2 dBFS so the true
  peak stays under −1 dBTP. The loudest sound of the film is chosen on purpose (ep05: the bang).
- **Silences are digital zero** and are listed as gates in the mix; a gate never opens on a word.
- **Downloads and vidIQ credits need the creator's own yes in the session.** Another session's message is not a yes.

## Inputs

| What | Ep05 path |
| --- | --- |
| Narration and timeline | `voice/ep05_en_v1.wav`, `voice/timeline_en_v1.csv`, `voice/lines_en.txt` |
| Programme length | `edit/edl.json` → `programmeEnd` (866.7 s) |
| Generated effects | `sound/bulk/sfx_gen/*.flac`, listed in `sfx_manifest.csv` |
| Library effects | `sound/bulk/vidiq_lib/` (three files in ep05) |
| Music | `sound/bulk/music_lib/*.mp3` |
| Rendered picture | `edit/final/ep05_picture_1080.mp4` (video only) |

Python: `E:\Arpan_yt_std\tools\third_party\voice_env\Scripts\python.exe -I` (numpy, scipy, soundfile, pyloudnorm).
ffmpeg: `...\voice_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe`.
All of this is laptop CPU work, a few minutes a run. Nothing here needs Spartan or the GPU.

## Order of work

1. **Sound plan** (`SOUND_PLAN.md`) against the final script and shot list: sources and licences table, the motif,
   beds (wind, room tone), radio lines, silences, a cue list by line id, and a "left out on purpose" list.
2. **Effects:** `python -I make_sfx.py [family]` writes the generated set and the manifest (level and peak measured).
   For library sounds, search, list the candidates with their licence, and wait for the creator's yes to download.
3. **Music:** pick tracks by scene, note the source offset used; the creator approves the list before download.
4. **Mix:** `python -I mix05.py` → `sound/bulk/mix/ep05_mix_v1.wav`, `cue_sheet.csv`, `mix_report.txt`. Music ducks 7 dB
   under speech, wind 6 dB (4 more under radio lines), tone 4 dB, effects 3 dB.
5. **Listen copies for the creator:** the A/B file, a short check video around the loudest moment
   (`edit/check/ep05_bang_check.mp4`), then the whole film at 960x540 with the mix (`ep05_full_960_mix_v1.mp4`).
6. **Mux onto the picture, no re-render:**
   `ffmpeg -i ep05_picture_1080.mp4 -i ep05_mix_v1.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart ep05_ba5390_final_1080.mp4`
7. **Hindi mix = the same mix with the narration swapped.** `$env:MIX_LANG="hi"; python -I mix05.py` reads
   `voice/ep05_hi_v2.wav` and `voice/fit_hi_v2.csv` (the dub fitted to the English line starts) and writes
   `ep05_mix_hi_v1.wav`, `cue_sheet_hi.csv`, `mix_report_hi.txt`. Cues stay on the English times; only ducking, the
   radio treatment and the gates follow the Hindi words. Export the YouTube extra audio track:
   `ffmpeg -i ep05_mix_hi_v1.wav -c:a aac -b:a 320k -ar 48000 -ac 2 -movflags +faststart ep05_ba5390_hi_audio.m4a`
8. Write the files, loudness and what nobody has heard into the publishing guide.

## Checks before handing over

- `mix_report.txt`: −14.0 LUFS, true peak under −1 dBTP, gates at digital zero (−180), cue and motif counts.
- **Voice over background guard:** the report's "voice vs rest" windows (flight, after the bang, hangar). The voice
  should sit at least 10 LU above everything else in every window; ep05: −12.9 against −26.2, −23.4 and −32.7.
- Measure the final file itself: `ffmpeg -i <file> -af ebur128=peak=true -vn -f null -` (I and Peak lines).
- Duration equals the picture's to the sample; for a second-language track also cross-correlate shared cues (the
  bang, the last click, the end music) against the master: lag must be 0 ms.
- You cannot listen. Say so, and name the two or three places a human ear must check.

## What went wrong before (check for it)

- The first plan built every sound in code; the creator wanted library sounds where they are better, and real music.
- Hindi lines end at other times than English ones: a gate opened on a spoken word (G1 at −16 dBFS instead of
  silence). The gates now start after whichever language ends later. Re-read the gate line of the report.
- The quoted radio words inside a longer line (k09) sit elsewhere in Hindi: they are found from the pauses in the
  audio and confirmed with a transcription, not by character position.
- A cliffhanger made from two takes joined with a gate dip was heard as a jump: record the line as one take.
- The vidIQ library licence for use outside vidIQ was never confirmed: it stays an open item in the guide.
- Inline `python -c` with quotes breaks in PowerShell: write a script file in the scratchpad.

## Ask the creator when

- Anything is to be downloaded, or would spend vidIQ credits (quote the total first).
- A library sound's licence does not clearly allow monetised YouTube use.
- Two candidate sounds or tracks are close: send the A/B file and let them pick.
- A fact-bound sound (a warning tone, a radio call) could be mistaken for the real recording.
