# Episode 05 handover (BA 5390) · for every production session

Read first: `docs/NEXT_EPISODE_START_HERE.md` (Windows tooling, lessons), `CLAUDE.md`, `docs/production_playbook.md`,
then this folder.

## State (15 Dec 2026)
- `script.md` = **v4, final for production** (creator's decision). Line ids are the keys everywhere.
- `shots.md` = shot plan synced to v4 (121+ rows; AI clip prompts, Remotion build list, real-media list, sound list, risks).
- `dossier.md`, `sources.md`, `research/` = facts. `research/script_v1_fact_audit.md` = line audit (v1; v2–v4 applied it).
- Pushed to GitHub `main`.

## Rules that are different from earlier episodes
- **YouTube's rules are the limit, not our house caution** (CLAUDE.md, 14 Dec). If it makes the video better and
  YouTube allows it, do it. Real credited photos with airline names are fine. The captain outside the window is shown
  (reconstruction, no recognisable face, no injury, "Reconstruction" tag, altered content ticked).
- **The creator wants the best video on this story anywhere.** Nothing decorative. Every shot, sound and pause must
  hold attention. Quality over the usual limits (AI clip count is about 18, not 15).
- Never present anything as real footage, a real photo or the real radio recording of the event. We hold the official
  transcript only; radio lines are the narrator with a radio filter and a "transcript" label.
- Never name the engineer. Never say the co-pilot ordered the crew to hold on.

## Open items
1. **k20–k21 (Ogden's "let him go" / "I'll never do that")**: [VERIFY S15]. The creator must confirm the wording from
   the Sydney Morning Herald interview (5 Feb 2005). Record BOTH the v4 lines and the fallback lines so either can be cut in.
2. **z01** next-episode tease: wording from the creator. Record last, as a separate swappable take.
3. Press-only facts to re-check in the formal fact-check: a04 (flying again by November 1990, S7), a11 (Ogden's later
   life), a02 ("I want to eat", S7), x03 and x12 (Ogden's quotes via The Telegraph).
4. Commons licences marked [confirm] in `sources.md`: open each file page before use.
5. Hindi: adaptation needs the creator's approval before recording.
6. AI clips: the creator generates them in Flow/Veo from the prompts in `shots.md` and uploads to `flow/AI_CLIP_<ID>.mp4`.

## Do not
- Do not commit `remotion/package-lock.json`. Commit only your own hunks of shared files (`remotion/src/Root.tsx`).
- Do not read-modify-write UTF-8 with `Get-Content -Raw`.
- Check `nvidia-smi` before any GPU job; wait if another job is running.
- Do not open smh.com.au or copies of it unless the creator asks for that site by name.
