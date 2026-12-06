# Script craft: writing and voicing for retention

Draft, 5 Nov 2026. `CLAUDE.md` and `docs/production_playbook.md` win on any conflict. For 7-beat episodes.

## Rules

**Structure**

1. **Connect every beat with "but" or "therefore", never "and then".** ([Parker & Stone, NYU 2011](https://thewrap.com/south-park-creators-visit-nyu-class-lessons-storytelling-30806))
2. **Alternate action and reflection.** The lens breaks are the reflection. ([Ira Glass, via Storycenter](https://www.storycenter.org/storycenter-blog/blog/2013/7/1/ira-glass-on-storytelling))
3. **Open a question before you answer it, and leave it open long enough to matter.** Curiosity comes from a gap the viewer can almost fill. Keep 2–3 loops open at once. ([Loewenstein 1994, *Psych. Bulletin* 116:75](https://stafforini.com/works/loewenstein-1994-psychology-curiosity-review/))
4. **The cold open proves the title and thumbnail in the first 10 s.** The 30 s intro score measures whether packaging matched the video. ([YouTube Help: key moments](https://support.google.com/youtube/answer/9314415?hl=en))
5. **Start in action, not in background.** ([YouTube blog: four tips to hook viewers](https://blog.youtube/creator-and-artist-stories/four-tips-to-hook-your-viewers-on/))
6. **Front-load the strongest material in each chapter.** Retention falls over time; YouTube advises moving top moments earlier. ([YouTube Help](https://support.google.com/youtube/answer/9314415?hl=en))
7. **End every chapter (mid-roll pause) on an unanswered question, then answer it within 20 s of the restart.** (Rules 3, 6)
8. **Write scenes, not summaries.** Concrete details (what the hand, the rope, the radio did) carry experience. ([Jack Hart, Nieman Storyboard](https://niemanstoryboard.org/2011/10/20/jack-hart-storycraft-narrative-nonfiction-interview/))
9. **No more than 3–4 named people the viewer must track.** Everyone else is a role ("the expedition doctor"). ([Hart, same](https://niemanstoryboard.org/2011/10/20/jack-hart-storycraft-narrative-nonfiction-interview/))

**Writing for the ear (and for non-native listeners)**

10. **Subject, verb, object. One fact per sentence. Average 12–15 words; cap 25.** Listeners cannot reread. ([NPR via JEA](https://jea.org/digital-media/writing-for-broadcast-how-to-sound-like-a-real-person); [Alex Chadwick, *Writing for radio*](https://hearingvoices.com/tow/narration-writing-for-the-ear); [Federal Plain Language Guidelines](https://webarchive.library.unt.edu/web/20121006190813mp_/http:/www.plainlanguage.gov/howto/guidelines/FederalPLGuidelines/TOC.cfm))
11. **Attribution first, then the claim** ("Krakauer wrote that…"). The ear needs to know who is speaking before the words arrive. (NPR via JEA, above)
12. **Plain, common words. No idioms or phrasal-verb slang.** They fail non-native listeners and the Hindi adaptation. ([Plain Language Guidelines](https://webarchive.library.unt.edu/web/20121006190813mp_/http:/www.plainlanguage.gov/howto/guidelines/FederalPLGuidelines/TOC.cfm))
13. **Round numbers, said once, then repeated as a picture** ("8,000 metres. Higher than any plane you have flown in"). The precise figure goes on screen. (Chadwick, above)
14. **Read every line aloud before it is approved.** ([NPR via JEA](https://jea.org/digital-media/writing-for-broadcast-how-to-sound-like-a-real-person))

**Voice and sound**

15. **Base rate 140–150 wpm. Tension: shorter sentences, not faster speech. Never above ~160.** In TTS tests, 178 wpm lowered comprehension for native and non-native listeners versus 155. ([Jones, Berry & Stevens 2007, *Computer Speech & Language*](https://researchers.westernsydney.edu.au/en/publications/synthesized-speech-intelligibility-and-persuasion-speech-rate-and/))
16. **Put pauses at phrase boundaries, ~0.5 s; longer only after a reveal.** 500 ms pauses at syntactic junctures improved L2 comprehension. Pauses in the wrong place did not. ([Van Loon 2000, UVic](https://dspace.library.uvic.ca/items/2498862b-739a-486e-a6c6-baef9574fad7))
17. **Make silence by editing, not with punctuation tricks.** TTS pause markup is unreliable, and too many breaks destabilise the voice. Generate per line and insert silence in the mix. ([ElevenLabs docs: pauses](https://elevenlabs.io/docs/product/prompting/pauses))
18. **Get drama from takes, pacing and placed silence, not from adjectives.** Voice (4 Dec 2026): VoxCPM2 with the synthetic Kokoro bm_daniel reference, 20 steps, cfg 2.0; render 2 seeds per line and keep the better take (fewest word errors, then the livelier pitch). Every take is trimmed: lead/tail silence removed, pauses inside a line capped at 0.35 s; default gap between lines 0.6 s. (Chatterbox, used for ep01–03, sounded like an explainer in the blind test.)
18b. **A pause earns its place only if the picture moves during it (creator, 4 Dec 2026).** Write [BEAT]/[HOLD] only where something on screen carries it (a reveal, a push, a light change, a graphic building, a clip's motion); over a still, a card or one stock shot, keep it short (≤2 s) or give the picture something to do. Quick lists get ~1 s beats ("a boat … a motor … fuel" must not drag). Long holds (3–5 s) only at real turning points, the worst moment and the end. Check every pause against shots.md before recording (ep04: `PAUSE_REVIEW.md` + `pauses.csv`). The music bed moves: up for action, down to nothing for loss.
19. **Words drive the music.** Duck music under narration. Drop it 1–2 s before a key reveal so the line lands in room tone. ([NPR Training: mixing](https://www.npr.org/sections/npr-training/2025/05/28/g-s1-64532/find-your-groove-when-mixing-audio-stories-about-music); [Krotos on silence in sound design](https://krotos.studio/blog/no-sound-in-sound-design))
20. **Use contrast, not volume.** A lower, slower line after a run of short, tense lines reads as more intense than shouting. Use [LOW] at most once per chapter.

**Ethical intensity**

21. **Build tension from the decision and the clock, never from the injury.** Leave out gory details unless they are needed to understand what happened. ([Dart Center, *Tragedies & Journalists*, 2003](https://www.bizcommunity.com/f/1105/Tragedies_Journalists_DartCentre.pdf))
22. **Show each person who died as they lived** (one true detail from life), not only how they died. (Dart Center, above)
23. **No clichés of grief or melodrama** ("closure", "rest in peace", "a shocked world"). Use plain words. (Dart Center, above)
24. **Suspense must never need a false fact.** Disputed facts stay disputed on screen (`CLAUDE.md`). Never hint at a death the sources do not support.

## Retention map (15-min episode)

| Time | Must have happened |
|---|---|
| 0:00–0:10 | The decision in one image + one line that proves the title/thumbnail |
| by 0:30 | The stakes are clear (who, how high, what time). The main question is open. Promise line → title card |
| by 1:00 | The protagonist is named with one human detail. A second loop opens ("but one thing nobody planned for…") |
| 1:00–3:00 | Re-hook: the first concrete surprise, or a flash-forward to the turn |
| ~3:30 | End of chapter 1 / mid-roll: an open question |
| ~5:00 | Decision 1 + lens break → mid-video subscribe line → "Now, back to the mountain." |
| ~7:30 | The turn. Music drops out. Shortest sentences of the episode |
| ~10:30 | Decision 2 + lens break. The main loop is nearly closed |
| ~13:00 | Aftermath: answer every loop that was opened |
| ~14:00 | "What would you have done?" + 3 s silence → next-episode ask → memorial |

## Line surgery (illustrative, invented, no real facts)

1. *Before:* "The team, which had been climbing since the early hours, eventually reached the ridge at around two." → *After:* "They had climbed for eleven hours. [BEAT 1 s] At two o'clock, they reached the ridge."
2. *Before:* "And then the weather got worse and then they decided to keep going." → *After:* "The cloud came up from the valley. [PAUSE] But they kept going." ("but", not "and then")
3. *Before:* "It was absolutely terrifying and incredibly dangerous." → *After:* "The rope was frozen. It would not bend." (scene, not adjectives)
4. *Before:* "She was in a bit of a pickle and had to bite the bullet." → *After:* "She had two choices. Both were bad." (no idioms)
5. *Before:* "His frostbitten fingers were black and…" → *After:* "He could no longer close his hand around the rope." (consequence, not injury)
6. *Before:* "He reached the top. He died on the way down." → *After:* "He reached the top. [DROP MUSIC] [BEAT 2 s] [LOW] He did not come home." (silence, then a quiet line)

## Cue vocabulary

Build scripts read these and strip them before TTS (Chatterbox has no SSML).

| Cue | Meaning |
|---|---|
| `[PAUSE]` | 0.5 s silence (default phrase break) |
| `[BEAT n s]` | n seconds of silence, music continues |
| `[HOLD n s]` | n seconds with no narration over a picture/graphic |
| `[DROP MUSIC]` | music out (≤0.5 s fade) before the next line |
| `[MUSIC IN: mood]` | music returns (tension / pulse / sorrow / air) |
| `[LOW]` | quieter, slower take (lower exaggeration, ~130 wpm) |
| `[LIFT]` | more energy (exaggeration ~0.7, cfg ~0.3) |
| `[SLOW]` | ~130 wpm for this line only |
| `[ROOM]` | ambience only (wind, radio hiss), no music |
| `[STING]` | one short sound accent; at most twice per episode |
| `[QUESTION]` | read as an open question; rising end, then `[BEAT 2 s]` |
| `[TAKES n]` | generate n takes and choose by ear plus an ASR check |
| `[MIDROLL]` | chapter end / mid-roll slot (natural pause after a reveal) |
