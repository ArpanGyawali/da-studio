# Episode 07 narration, English v1 (30 Dec 2026)

- Voice: Gemini 3.8 Flash TTS, Algenib, the same as episode 06. Recorded in 20 passages, cut into 138 lines.
- Track: `Decision Altitude/voice_tests/out/picks/ep07_en_v1.wav` (not in git), **16:19.5**: 858 s of speech, 122 s of planned silence. The memorial card adds 5 s.
- **Paid requests: 24.** 20 passages once each, and 4 short retakes. Kept in `voice_tests/out/vox/ep07_gem_a` and `ep07_gem_fix`.

## Word check (Whisper against the script)
- 124 of 138 lines matched at once. The other 14:
  - **Retaken, 4:** v09 "She lives" (sounded like "She lifts"), b04 "sides" (sounded like "signs"), m09 "the refusal" (sounded like "a refusal"),
    l11 "had left McNish" (slurred). The retakes were heard correctly.
  - **Kept, 10:** o10, t02, t05, t06, b05, b06, m08, l04, l17, d03. These look like spellings and names (anymore, Shackleton, Orde-Lees, lamp wick, Caird, Worsley, Mackintosh, Stephenson).
- A checker is not an ear, and nobody has listened yet. **Listen first to:** v09 (9:45.9), b04 (4:20.6), m09 (5:36.9), l11 (11:32.8) (the retakes: does the voice match its neighbours?),
  then the names in t05, b06, l04, l17 and d03, and the short lines o03, o04, m05, l08, d04, w06.
- Fast lines, over 3.6 words a second: d02, v04, r05, v06, e12, m14, o04.
- Lower or higher than the rest by about 3 to 4 semitones: o07, o12, t07 (low); m10, e10, v10 (high).

- Two retakes sit higher than the lines beside them: b04 by about 3 semitones, l11 by about 4. If it is audible, lower them in the mix before paying for another take.

## Timing
- `timeline_en_v1.csv` (lines), `timeline_en_v1.parts.csv` (parts), `words_en_v1.csv` (every word).
- After any change to the track: `assemble_ep07.py`, copy its two csv files here, then `word_times.py`, then `build_shots.py`.
