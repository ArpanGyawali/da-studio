# Episode 06 narration, English v1 (29 Dec 2026)

- Voice: Gemini 3.8 Flash TTS, Algenib (the creator's choice, 25 Dec). Recorded in 20 passages, cut into 139 parts.
- Track: `ep06_en_v1.wav` (not in git), 13:21.3 long: 677 s of speech, 124 s of planned silence. The film is 13:26.4 with the memorial card.
- **Credits used on the paid key:** 1 test line, 20 passages (one full take), 3 passages of a second take that was stopped
  (perhaps 1 more in progress when it stopped), 1 single-line retake. Finished files are kept in
  `Decision Altitude/voice_tests/out/vox/ep06_gem_a`, `_b`, `_fix`.

## Word check (Whisper medium.en against the script)
- 129 of 139 parts matched in the first pass. The other 10:
  - **s06** retaken: the take said "who was hurt the most", the script says "who is".
  - **n18** cut: the voice read the quotation mark aloud as "quote"; the word was removed from the audio.
  - The rest are spellings or names (fireboat, Stiley, mike/mic, recognised, Arland, Gene), kept.
- A checker is not an ear. **Listen first to:** c09 "Ah, maybe it is" (the checker hears "Ugh"), n18 (the cut), s06 (recorded alone),
  t09 "engines started", c08 "Naw", w25 "The only thing", and the shortest lines c11, t11, f05, w04, w22, w26, e03, e04.

## Timing
- `timeline_en_v1.csv` (lines), `timeline_en_v1.parts.csv` (parts), `words_en_v1.csv` (every word: 1,880 of 1,931 measured, the rest placed
  between their neighbours). The edit reads the word file, so a picture tied to a phrase lands on that phrase.
- After any change to the track: `assemble_ep06.py`, rename its two csv files, then `word_times.py`, then `render-ep06.mjs info`.
