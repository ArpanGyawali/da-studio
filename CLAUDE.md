# Survival channel — house rules for Claude Code

This repo produces a YouTube documentary channel about real survival and disaster stories, Himalaya first. The creator lives in Kathmandu. Audience: US, UK, Canada, Australia, mostly 35+, often watching on TV.

## The promise
Real people, impossible situations, and the decision that decided everything. Every episode must deliver on that line.

## The lens
Every episode stops 2–3 times to explain the human behaviour behind a decision (summit fever, sunk cost, plan continuation bias, hypoxia and judgement, availability heuristic, normalisation of risk). Each lens point must cite real research (peer-reviewed paper, official safety report). No pop-psychology without a source.

## Episode structure (7 beats)
1. Cold open on the decision (≤30 s, no logo, no "welcome back")
2. Setup: who, where, why (2–3 min)
3. Decision point 1 + lens break
4. The turn: weather, mechanics or the body fails
5. Decision point 2 + lens break
6. Aftermath: who lived, who didn't, what changed
7. Close: "what would you have done?" + one short reflection, never a lecture

Long episodes: 15–22 min. Place a natural pause every 3–4 min (after a reveal) where a mid-roll ad fits. Re-hook the viewer between minutes 1 and 3.

## Facts and sources (non-negotiable)
- Every number, date, name and quote in a script must trace to a source listed in that episode's `sources.md`, with URL.
- Prefer primary sources: official accident reports (NTSB, AAIB, MAIB, Nepal investigation reports), the Himalayan Database, peer-reviewed papers, contemporary news.
- When sources disagree, say so on screen ("reported as 1 pm or 2 pm").
- Books and memoirs are leads only. Never narrate a book's story or structure.
- Mark anything unverified as `[VERIFY]`. A script with `[VERIFY]` left in it is not ready to record.

## Tone and safety
- Calm, serious narrator. Respect the dead: full names, no mockery, no blame without evidence.
- Never show bodies or graphic injury. No shock thumbnails of real victims.
- Medical content is educational only: no drug names with doses, no "what you should do" advice.
- No AI persona presented as an expert. The narrator is a narrator.

## AI and platform rules
- AI is a tool, not the author. The creator writes or rewrites the cold open, decision points and ending.
- Vary structure, hooks and thumbnail styles between episodes; never produce near-identical videos.
- Realistic AI recreations of real events (Flow/Veo) must be disclosed in YouTube's "altered or synthetic content" setting. Maps, charts and diagrams need no label.
- No recognisable real people generated with AI. No copyrighted film clips, no other creators' footage.
- Image licences: public domain or CC licences only, with credit written into `sources.md`.

## Repo layout
- `episodes/NN-slug/` — one folder per episode, copied from `episodes/_template/`
- `backlog/topics.csv` — ranked topic backlog (written by topic-scout)
- `data/` — raw datasets (Himalayan Database exports, accident data). `data/raw/` is gitignored.
- `scripts/` — Python helpers (pageviews, YouTube search stats, charts)
- `remotion/` — Remotion project for maps, timelines, charts and captions
- `.claude/skills/` — the six production skills

## Workflow (per episode)
topic-scout → story-dossier → lens-finder → script-writer → (creator rewrite) → fact-check → record → visuals → edit → shorts-cutter

## Secrets
API keys live in `.env` (gitignored). Never print or commit them.
