# Episode 06: Hindi narration, version 1 (29 Dec 2026)

- Voice: Algenib, Gemini 3.8 Flash TTS (the creator's choice for this episode; same voice as the English).
- Wording: `lines_hi.txt`, approved by the creator on 29 Dec 2026. Recorded as written.
- Recorded once in 20 passages (713 s of paid audio, about $0.16) after one test line. No retakes.
- The test line was too slow for the film, so the style asks for "a brisk, steady pace with short pauses" (`gemini_passages_hi.py`, BASE).
- Cut by pauses and expected line length; `t10` and `w02` moved by one pause after listening back (MOVE).
- Every line heard back by faster-whisper (`heard_hi_v1.csv`). What remains flagged is digits, Latin words or loose spelling.
- Fit (`fit_hi_v1.csv`): 125 lines as recorded, 12 sped up by at most 10 %, none shortened. Track length equals the English.
- Rebuild: `gemini_passages_hi.py cut`, `clean_lines.py --max-pause 0.35`, `fit_dub.py --early 0`, `MIX_LANG=hi mix06.py`.
- Listen first to: t11 ("Off"), w02 (the phone call), r03, e04. Nobody has listened yet.
