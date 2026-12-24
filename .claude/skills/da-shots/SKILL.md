---
name: da-shots
description: Turn a final Decision Altitude script into the shot list (storyboard): what is on screen for every narration line, which pictures are real photos, graphics, maps or AI clips, and what must be made. Use after the script is fact-checked and before narration, AI clips and the edit.
---

# Decision Altitude: the shot list

One table that says what the viewer sees under every line. Everything after it (AI prompts, graphics, edit) is built
from it. Worked example: `episodes/05-ba-5390/shots.md` (125 rows) and the later `edit/EDIT_PLAN.md`.

## What is settled (do not ask again)

- **One row per narration line or beat**, keyed by the script's line id. Columns: #, time (estimate), line id + first
  words, seconds, source type, what is on screen (with any on-screen text), motion, asset key, tag needed.
- **Source types, in this order of preference:** real photo or document (R) → information graphic or map (G) →
  AI clip for atmosphere and tension (A) → stock only as a last resort (S). Real things give the film its reality;
  AI is for what no camera recorded.
- **AI budget:** about 15 clips, up to ~25 when they replace generic stock. Each clip is used once; a repeat only as
  a deliberate callback. Spend them on the high-tension beats.
- **Graphics:** one idea each, at most three labels, readable in under 3 s. Animate information (where, how far, how
  many, how small). A graphic replaces a weak shot; it is not added on top. 3D is welcome when it explains better.
- **The first two minutes decide the video** (`docs/opening_retention.md`; rules in the script-writer skill). Frame 0
  is the thumbnail's moment, moving, never black, a card or a dim room. No shot over 3 s in the first 30 s, none over
  4 s before 2:00. The title rides over moving picture for at most 1.5 s. No still photograph, document or map held
  alone before the first big event; real photos come after it. The strongest clips are spent here, not saved.
- **Pacing after that:** no still held without movement. A pause in the narration earns its place only if the
  picture moves during it.
- **Tags:** "Reconstruction" on every AI shot; attribution where a line is a recollection; disputed facts shown as
  such. No on-screen photo credits except where the licence asks (credits go in the description and pinned comment).
- **People:** never a recognisable real face from AI; anonymous framing (hands, backs, silhouettes); a living person
  in danger may be shown. No airline or brand names or logos.

## Inputs

`script.md` (final, with ids), `dossier.md`, `sources.md` image table, the playbook (`docs/production_playbook.md` §3).

## Order of work

1. Mark the beats: cold open, title, chapters, the lens stop, the turn, the question, the end screen.
2. For every line write the strongest picture you can think of first, then check it is makeable and allowed.
3. List the real media to fetch (key, what, author, licence to confirm on the file page). Downloads need the
   creator's yes; ask once for the whole list.
4. List the AI clips with ids (`AI_CLIP_NN_NAME`) and the beat each serves. Hand this to `da-ai-clips`.
5. List the graphics with ids and one line each on what they must make clear. Hand this to `da-edit`.
6. Walk the table once as a viewer: where would you look away? Replace those rows.
7. Add ledgers at the bottom: AI clips (uses), stills (at most two uses, 90 s apart), graphics.

## Checks before handing over

- Every script line has a row; seconds add up to the narration estimate.
- No two neighbouring rows are the same kind of static picture.
- Every number on screen matches the script and the source.
- The cold open works with the sound off.

## What went wrong before (check for it)

- The shot list went stale when the script changed: after any script edit, re-sync the rows and say so at the top.
- A planned AI shot could not be generated (a bear hug, a hand closing): have a fallback row ready (graphic or
  another clip).
- Arithmetic in labels was wrong once ("27 hours" vs 28.5): compute durations from the source times.
- A map was traced from the wrong airport's chart: name the source of every traced map.

## Ask the creator when

- A picture is bolder than anything the channel has shown.
- A real photo of a person is wanted.
