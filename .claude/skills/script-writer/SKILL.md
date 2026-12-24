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
   Avoid the hook type used in the previous episode. Then apply "The first two minutes" below, which replaces the older checklist: in particular, "aftermath first" may never reveal who lives, the open never names the cause, and there is no silence-then-card.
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

## The first two minutes (creator, 24 Dec 2026: this overrides anything above or in the playbook that conflicts)

Why: `docs/opening_retention.md`. Retention at one minute fell with every episode (69, 69, 57, 53, 35 %), and after
two minutes the curves go flat. The first two minutes decide the video. Write them last, and write them hardest.

1. **Open inside the picture they clicked.** The first frame is the thumbnail's moment, moving, with sound and music
   from second zero and the first words inside one second. Never black, a text card, a logo, a date or a place name.
2. **One question a stranger can take a side on, by 0:10.** A choice with a clock ("Turn him around, or wait?",
   "Do they let go?"), never a riddle ("one warning, given once", "she must decide what to trust").
3. **Show the danger; keep the outcome and the cause.** The opening may show the situation at its worst. It must
   not say who lives, what they did, or why it happened. If the title asks it, the film answers it late. Write the
   opening, then list what a viewer now knows about the ending: that list should be empty.
4. **Stakes and a clock by 0:15:** how many lives, how little time, how far from help. Numbers, said plainly.
5. **No stop and restart.** No title card that holds on a still; the title rides over moving picture for at most
   1.5 s, or is dropped. The line before it is the question, not "This is the story of…". After it, the story keeps
   moving forward: do not return to a calm morning.
6. **The first big event lands by 1:15.** Background (who they are, the date, the place, the equipment) is cut to
   what the next scene needs and is said inside the action, one fact at a time, or moved to after the event.
   Episode 05 took until 2:12 and lost the room.
7. **Something new every 15 to 20 seconds** until 2:00: each line raises the danger, shortens the time, or turns
   what the viewer believed. A line that only informs is moved or cut.
8. **Nothing that is for us, not for them,** in the first three minutes: no disclaimer spoken aloud (the
   "Reconstruction" tag does that job on screen), no source note, no subscribe line, no channel line.
9. **Full, plain sentences.** A stranger must understand every line without the one before it. Fragments and
   poetry are for the climax, not the opening.
10. **A second hook at about 1:30 to 2:00:** a new question that is bigger than the first ("Nobody on board knows
    why the window left"), opened only now, so the viewer who stayed has a reason to stay ten more minutes.

**Test before the creator sees it (cold-viewer test):** give only the first 60 seconds of script to a fresh
subagent with no other context and ask: What is happening? What do you want to know next? What do you already know
about how it ends, and why it happened? Would you keep watching, and at which line would you leave? If it can state
the ending or the cause, or names a line where it would leave, rewrite and test again. Put the result in the script
file under the opening.

**Write three openings that differ in their question**, run the test on each, and recommend the winner with the
test's answers as the reason.

Targets, measured by `post-mortem`: 80 % still watching at 0:30, 70 % at 1:00, 60 % at 2:00.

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
