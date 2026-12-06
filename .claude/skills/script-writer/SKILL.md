---
name: script-writer
description: Draft a gripping episode script (length set by the story, ~15–17 min guide) in the channel's 7-beat structure from the dossier and lens breaks, with title and thumbnail options, mid-roll markers and a matching shot list. Use after story-dossier and lens-finder.
---

# Script writer

## Inputs
`dossier.md`, `sources.md`, lens breaks, and the creator's outline or notes if given.

## Steps
1. Write 3 cold-open options (≤30 s each) using different hook types, and recommend one:
   - decision cold open ("At 8,400 metres, with two hours of oxygen left…")
   - wrong instinct ("Everything your body tells you to do up here will kill you.")
   - aftermath first ("Nobody expected him to walk out.")
   - insider reveal ("Every guide in Khumbu knew about this icefall.")
   - single-number constraint ("One runway. One attempt. No go-around.")
   - rule-out ("No storm. No engine failure. No hijack. One number, misread.") then a reframed question by 0:50: best for human-error aviation
   - ambiguous ordinary photo ("It looks like a holiday photo. Look at the left edge.")
   - known record → the hidden one ("Everyone knows X. Fewer know Y, which was worse.")
   Avoid the hook type used in the previous episode. Check the chosen open against the hook checklist in docs/craft_watch_study.md §2 (wrong image or number first; cost named by 0:15; one person by 0:30; the decision as a question; one thing withheld; 2-3 s silence, then the card).
2. Tell the story through the protagonist named in the dossier, and give the dossier's second perspective real airtime (not a single line).
3. Draft the full script in `script.md` following the 7 beats in CLAUDE.md. Length is whatever the story needs: about 15–17 min (~2,000–2,600 words) is a guide, under 15 is fine; never pad (creator, 5 Nov 2026). Spoken English: short sentences, one idea each, no filler like "in this video".
4. End every factual sentence with its source ID, e.g. (S3) or (R1).
5. Insert `[MID-ROLL]` after a reveal roughly every 3–4 minutes and a re-hook between minutes 1 and 3.
6. Propose 3 titles (number or extreme fact + situation + held-back consequence; searched name/event where it helps; ≤~70 characters with the hook in the first 40; plain English; no clickbait lies; never the cost or the how) and 3 genuinely different thumbnail concepts for Test & Compare, following docs/production_playbook.md "Thumbnails and titles" (29 Nov 2026): real photo of the person taken in life and/or a known mountain, map or diagram, never AI scenes; 0–3 words; bright; one focal point; never tell the ending; title complements, never repeats.
7. Fill `shots.md`: one visual per 10–20 seconds of script, mixing Remotion charts/maps, archive photos, own footage and about 15 Flow/Veo clips (each used at most twice; prompts per `docs/production_playbook.md` §4).
8. Build in the channel's engagement beats (`docs/production_playbook.md` §1–2), marked `<!-- CREATOR APPROVES WORDING -->`:
   - a spoken **promise line** after the cold open and before the title (what this video is, why stay; sourced facts only);
   - the **mid-video subscribe line** right after a big story payoff, between chapters (not in the first ~3 min, never inside a tense scene; creator, 26 Nov 2026), worded fresh each episode, e.g. ("Every episode, we stop at one decision like this. Subscribe, and you'll be there for the next one. Now, back to the …");
   - the **closing next-episode + subscribe line** right after "What would you have done?" and before any memorial;
   - quotes written so a 2–5 word verbatim punchline can carry them on screen.

## Rules
- Leave the cold open, decision points and close clearly marked `<!-- CREATOR REWRITE -->`. The creator rewrites them in their own words.
- Never invent quotes, times or numbers. Missing facts become `[VERIFY]`.
- Memoir-only quotes are attributed on screen as recollection ("as X recalled in *Book*") and stay `[VERIFY]` until the creator checks them against the book.
- Vary structure details between episodes so no two videos feel templated.
- Say a disputed fact once in narration where it matters; elsewhere rely on a small on-screen tag. Never choose an outlier source to sound cleaner.

## Make it gripping (creator, 5 Nov 2026)
The script decides engagement: intense, expressive, hooking, never a report. Read `docs/script_craft.md` first and use its cue vocabulary and retention map.
- Open loops: the cold open plants a question answered late; open a new small loop before closing an old one (~every 60–90 s).
- "But / so" between beats, never "and then". End chapters on an image or a quote, not a summary.
- Present tense for the decisive day; past tense for background and aftermath.
- Specific sourced detail over adjectives ("tragic", "incredible" are banned); one vivid detail per scene.
- Rhythm: background sentences ~12–14 words; the shortest sentences only at the turn and the climax. Write silence in ([BEAT], [HOLD], [DROP MUSIC]).
- The second perspective gets scenes, not lines.
- Use the protagonist's own recorded voice (CC-licensed clips) at the strongest beats.
- Never place a lens break inside the climax; put it where it answers the question viewers have just been left with.
- Never place a mid-roll right after a death; drop an ad slot rather than break the climax.
- Tension from the decision and the clock, never from injury.
- After the draft, do a second "script doctor" pass against `docs/script_craft.md` before it goes to the creator.
- Brand signature "the Rewind" (playbook §2): write the close so a ~3 s rewind of the episode's key shots can land on the decision moment before "What would you have done?"; mark it [REWIND → place/time] in the script and shots.md.
- One ending: Rewind → question → silence → one memorial card → stop. The next-episode tease lives on the end screen; any coda or "one last thing" must earn its place in the post-mortem data. Prefer a bookend: return to the opening image.
