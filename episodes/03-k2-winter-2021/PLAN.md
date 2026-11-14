# Episode 03 plan: K2 in winter, 2021 (Sajid Sadpara)

Planned 15 Nov 2026. Work starts 16 Nov. Chosen by the creator over Trishuli (now ep04, after the government probe
reports and, ideally, an interview with principal Rajendra Dawadi). Topic research: `data/cache/ep03_news_story_2026-11-15.md`,
`data/cache/pageview_trend_2026-11-15.csv`.

## Why now
Apple TV's *The Last First: Winter K2* (2 Oct 2026) pushed en.wikipedia views of *2021 K2 disaster* from ~6k to 58k/month
(Oct), *John Snorri Sigurjónsson* ~2k → 81k, *Ali Sadpara* ~4k → 40k, *Sajid Sadpara* ~2k → 17k; still ~3x baseline in
early November. The window is closing: aim to launch within ~2 weeks.

## Story spine (working; the dossier confirms or changes every fact)
- **Protagonist:** Sajid Sadpara (son). **Second perspective:** the Nepali side of the same winter (the 16 Jan 2021
  first-winter-summit team / Nepali outfitters), ideally a Kathmandu interview: our edge over the film.
- **Cold open:** night of 4–5 Feb 2021, the Bottleneck (~8,200 m). Sajid's oxygen regulator fails; he goes down; his father
  Ali Sadpara, John Snorri and Juan Pablo Mohr go on. Nobody sees them alive again.
- **Setup:** Sadpara village near Skardu; Ali Sadpara's record (porter to winter pioneer); Snorri; Mohr; K2 as the last
  8,000 m peak never climbed in winter.
- **Decision 1 + lens:** the "first" is already gone (16 Jan); why still go, at night, at about −50 °C, in a short window?
  (goal gradient / sunk cost / summit fever: cited research only).
- **The turn:** the regulator in the dark.
- **Decision 2 + lens:** wait for his father at the high camp, then descend alone without knowing (hypoxia and judgement /
  ambiguous loss).
- **Aftermath:** the search; declared dead; **July 2021: Sajid goes back up K2**; his father's body found 26 Jul 2021.
  Did they summit? Disputed: say so on screen.
- **Close:** "What would you have done?" Would you have turned around?
- Nirmal Purja appears only as January context; never in title/thumbnail (he died on Broad Peak, Jul 2026).
- The film is a lead, not a backbone (memory `film-as-source-rule`): a few attributed details at most; never its structure.

## Pipeline: what runs automatically, what needs the creator

| # | Phase | Who runs it | Creator touchpoint | Output |
|---|---|---|---|---|
| 0 | Pipeline upgrade (day 1, parallel) | Sonnet agent | none | generic `scripts/pipeline/` (see below) |
| 1 | story-dossier + gap sweep | Opus agent | read the "Story shape" + "verify by hand" list | `dossier.md`, `sources.md` |
| 2 | Media harvest (parallel with 1) | Sonnet agent | send the permission emails (drafted in Gmail) | `visuals/real_media.md`, media in punim0406 |
| 3 | lens-finder | Opus agent | none | lens breaks in `dossier.md` |
| 4 | script-writer (+ titles, thumbnails, shots) | Opus agent | **rewrite cold open, decision points, ending; approve every line** | `script.md`, `shots.md` |
| 5 | fact-check | Opus agent | close the "creator checks" | `factcheck.md` |
| 6 | Veo prompts | Opus (in phase 4) | **generate ~15 clips in Flow**, drop into `flow/` | `flow/prompts.md`, `flow/AI_CLIP_*.mp4` |
| 7 | Narration EN (Chatterbox am_onyx) | Slurm, scripted | approve the narration take | `voice/full/` |
| 8 | Graphics (Remotion: K2 map, route, Bottleneck profile, story clock, lens cards) | Sonnet agent from `shots.md` | approve 4 look frames | `remotion/src/Ep03/` |
| 9 | Word timings → EDL → render → join → sound mix | scripted, Slurm | review the 540p cut | master in punim0406 |
| 10 | Captions EN/NE/HI + Hindi dub (hm_psi) | scripted + Sonnet | native-speaker check of NE/HI lines | `dub_hi/`, `edit/*.srt` |
| 11 | Shorts (4, English only) | shorts-cutter, Sonnet | pick the order | `shorts/` |
| 12 | Publish kit | Sonnet | upload + schedule | `publish/` |

## "Better than ep02": the automation upgrade (phase 0)
Ep02 grew per-episode copies (`build_edl_v3/v4/v5.py`, `Ep02Edit/`, `narr02.py`, separate dub scripts). For ep03:
1. **`episodes/03-k2-winter-2021/episode.yaml`**: one config (slug, narration voice, paths in punim0406, fps, colours,
   chapter names, Hindi on/off). Every script reads it instead of hard-coded ep02 paths.
2. **`scripts/pipeline/`**: generic versions of the ep02 tools: `narrate` (gen + check + join), `words` (Whisper timings,
   Slurm), `edl` (shot builder library: `T()`/`W()` anchors, hold-time + still-reuse + AI-time audits), `render` (chunks +
   verified `concat-cut` join: frame count + DTS check), `mix`, `captions`, `dub_hi`, `shorts`. Ep03's `edit/build_edl.py`
   becomes a short file of shots only.
3. **`remotion/src/EpisodeEdit/`**: one shared episode composition (from `Ep02Edit/`) driven by `edl.json`; ep03 adds only
   its own graphics in `remotion/src/Ep03/`.
4. **`make`-style runner**: `python scripts/pipeline/run.py ep03 <stage>` with stages in order and "what changed" detection,
   so only changed narration lines / shots are re-rendered (token and compute budget).
5. **Auto-checks before every review render**: `[VERIFY]` count = 0, hold times, still reuse ≥90 s, ≤2 uses per AI clip, AI
   time, broken uploads (moov atom), clean-frame rule, chapter spacing.
Ep01/ep02 stay untouched; the generic tools are tested on ep03 only.

## Real media plan (phase 2): as much real footage as the licence rules allow
Licence rules in CLAUDE.md stay as they are (no NC, no re-uploads, no other creators' footage without permission; real
people's photos max ~8, B&W, logged in `visuals/people_media.md`).
- **Free to use now:** Wikimedia Commons (K2, Baltoro, Concordia, Skardu, Sadpara Lake; check each file page), NASA/USGS
  imagery (Landsat/ISS of K2 and the Karakoram), Copernicus DEM for the 3D terrain, Pexels/Pixabay Karakoram/Baltoro stock
  (illustrative only), YouTube Creative Commons videos from the original owner.
- **Ask permission (drafts ready in Gmail for the creator to send; owner asked before publishing = allowed while pending,
  8 Nov rule):** expedition filmers and climbers who posted 2020–21 winter K2 footage, Sajid Sadpara, the Snorri and Mohr
  families/foundations, the Nepali outfitters of that winter. The harvest agent finds the exact owners and channels;
  wire agencies (AP/Reuters/AFP/Getty) are excluded.
- **Never:** clips from the Apple film or its trailer; news broadcasters' footage without permission.
- **Creator footage:** Kathmandu (the Nepali-team perspective), interview if one comes through.
- Everything logged with URL + licence in `visuals/real_media.md` and `sources.md`; credits go to the pinned comment.

## AI clips (creator generates)
~15 Veo clips, each used at most twice, ~2 min total, for the high-tension beats: the Bottleneck at night, a headlamp line
above the serac, a frozen oxygen regulator/gauge (still first, then frames-to-video), wind at Camp 3/4 tents, a lone climber
descending at dawn, the empty summit ridge, the summer return. Prompts follow playbook §4; delivered with the script (day 2–3).

## Schedule (creator, 15 Nov 2026: long video uploads Fri 20 Nov)
| Day | Date | Work | Creator |
|---|---|---|---|
| 1 | Mon 16 Nov | Dossier (Opus) ∥ media harvest + permission drafts (Sonnet) ∥ pipeline upgrade (Sonnet); evening: lens-finder | send permission emails; read story shape |
| 2 | Tue 17 Nov | Script v1 + titles/thumbnails + shots + Veo prompts by midday; fact-check same evening; graphics start | rewrite cold open / decisions / ending same day; start Veo clips |
| 3 | Wed 18 Nov | Narration EN (approve by midday); word timings; graphics; real media cut in | approve narration; Veo clips into `flow/` by evening |
| 4 | Thu 19 Nov | Edit v1 (540p) + sound v1 → review → fixes → final 1080p master; EN captions; thumbnails | review the cut (one round) |
| 5 | Fri 20 Nov | Chapters, publish kit, final checks → **upload** | upload + pinned credits comment |
| +1–2 | Sat 21 – Sun 22 | Hindi dub (added to the same video in Studio), NE/HI captions | native-speaker check |
| +1–5 | Sat 21 – Wed 25 | Shorts (English only), one per day | — |

Critical path: the creator's script rewrite (Tue) and the Veo clips (by Wed evening). If a clip is late, the edit
uses real footage/graphics in its slot and swaps the clip in before the final render.

## Token budget (CLAUDE.md, orchestrate §3)
Fresh agent per phase with a short handover; results to files, ≤300-word summaries back. Opus for dossier, lens, script,
fact-check; Sonnet for harvest, pipeline code, graphics, renders, captions, Shorts. Rough cost: the day-1 trio is the
biggest single spend (three agents in parallel); every later phase is one agent. A fresh Claude session per phase, with
memory `decision-altitude-ep03-status` as the handover.

## Open items for the creator
- ep02 promised Trishuli next: post a short community note ("Trishuli is coming; we are waiting for the investigation").
- vidIQ: top up credits and link the channel if you want own-channel analytics in the next scout.
