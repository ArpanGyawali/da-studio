# Next episode: start here

## Update, 24 Dec 2026 (after episode 05, British Airways 5390)

**Start with the `da-episode` skill.** It is the orchestrator: it lists the fifteen phases, which skill runs each,
what the creator does in each, and the lessons from episodes 01 to 05. Saying "start a new episode" in a fresh
session loads it. The full set, in pipeline order:

`topic-scout` → `story-dossier` + `lens-finder` → `script-writer` → `fact-check` → `da-footage` → `da-shots` → `da-narration` →
`da-ai-clips` → `da-edit` → `da-sound` → `da-packaging` → `da-hindi` → `shorts-cutter` → `da-captions-kit` →
`da-publish` → `post-mortem`.

The skills live in `.claude/skills/` in this repo. Sessions usually start in another folder, so run
`scripts/install_skills.ps1` once after pulling: it copies them to the user's skills folder, where every session
sees them. Run it again whenever a skill changes.

What episode 05 changed, in short (details are in the skills):
- **Topic is open**; the next story is chosen on its merits (`topic-scout`).
- **Bolder pictures:** YouTube's rules are the limit. A living person in danger may be shown, in AI clips and on
  the thumbnail.
- **AI clips:** a checked still first, then a video prompt with directed camera movement; judge from 8+ frames.
- **Narration and other long GPU jobs:** packaged as a kit, run by the creator on Spartan.
- **Shorts:** four, written as Shorts with their own scripts and mixes; titles lead with the danger.
- **One story lives 7 to 8 days:** Shorts and Reels every other day at varied times (13:15, 01:15, 22:45 Nepal time),
  a poll on a day between, then the next story.
- **Publishing is done for the creator** through the built-in browser by Sonnet subagents; the creator only drops the
  video files in and signs in.
- Episode 05 loose ends: thumbnail test result (day 7 to 14), 48 h / day 7 / day 28 analytics, pinned comments on the
  Shorts and Reels after each goes live, Hindi track and texts in Studio, the title typo on the long video.

The rest of this page is the hand-over written after episode 04. It still holds where the skills do not say otherwise.

---

# (14 Dec 2026, after episode 04)

This page hands everything learned on episodes 01–04 to the session that starts episode 05 from scratch. Read it first,
then the files in §1 in that order. The creator likes Claude to **check, analyse and decide**, explain the result
briefly in plain language, then commit and push. They want a plan with analysis before any creative change, and they
approve the wording of every narration line.

## 1. Read before doing anything (in this order)
1. `CLAUDE.md`: house rules (promise, 7 beats, facts and sources, tone and safety, AI and licences, workflow).
2. `docs/production_playbook.md`: production craft. Thumbnail rules 1–11, including **11: cinematic from the first draft**.
3. `docs/channel_audit_and_ep04_plan.md`: what ep01–03's numbers taught (flat voice, packaging, names in titles).
4. `docs/craft_watch_study.md` (§ summaries only), `docs/script_craft.md`, `docs/craft_upgrade_ep04.md`: competitor
   study and script craft.
5. `episodes/04-koepcke-lansa-508/publish/SHORTS_RESEARCH.md` §4: the Shorts rules now in force.
6. `episodes/04-koepcke-lansa-508/publish/PUBLISHING_GUIDE.md`: the most complete publish kit so far. Copy its shape.
7. `backlog/topics.csv`: topic candidates. **The topic is open** (creator, 14 Dec 2026): any real survival or disaster
   story that fits the promise (mountains, aviation, sea, floods, caves and so on), chosen on its own merits. This
   replaces the 26 Nov note that ep05 should be aviation. Trishuli 2026 stays deferred unless the creator reopens it.

## 2. Workflow from zero
topic-scout → story-dossier → lens-finder → script-writer → creator rewrite → fact-check → narration (VoxCPM2, EN + HI)
→ visuals (real media first, Veo for atmosphere, Remotion graphics) → edit → mix → subtitles → thumbnails →
publish kit → Shorts → post-mortem (day 7, day 28). The skills are in `.claude/skills/`. Use one fresh session per
phase, with a short handover file. Shorts go in their own session.

## 3. Lessons from episode 04 (what to do differently from the start)

**Packaging (the biggest problem so far: ep03 CTR 1.2 %, ep04 1.8 % at 12 h with 23 views)**
- Thumbnails are cinematic and bright **in the first draft**: a film grade, a warm motivated light, vignette and grain,
  words placed with the composition, realistic effects. Reference: `remotion/src/Ep04/Thumb04.tsx` (`bright`, `cinema`,
  `CinemaGrade`, `RealBolt`, `ElectraV5`, `SeatRowV2`) and ep04 `visuals/Thumb04-A3-*.png`, `Thumb04-C3-*.png`.
- Drop any thumbnail that only makes sense after watching. Ep04's map + red line (B) was cut for this.
- Realism has a limit: drawn aircraft and seats may be shaded and realistic, but never pass as a real photo of the event.
- Put the **searched name** in the title (the audit said so; ep04's title still lacks "Juliane Koepcke", and testing it
  is the next step).
- Test & Compare: thumbnail only, 2–3 versions, leave it 7–14 days. Editing the thumbnail stops the test. It doesn't
  work on Premieres, so schedule the video instead.

**Sound**
- Hindi intelligibility: run `episodes/04-koepcke-lansa-508/sound/voice_guard.py` on the Hindi mix. It dips the music
  and effects only where the voice is less than TARGET dB above them. Ep04 final = `hi6 → hi8` with TARGET 6, MAXCUT 6.
  10/12 made the background too quiet. Check the English mix the same way (ep04 had about 0 dB voice-over-background at
  2:42–2:48 in the storm).
- Keep only the final mixes in `sound/bulk/mix/`. Move superseded versions to `mix/old/`.

**Subtitles (do them before launch, not after)**
- English and Hindi SRTs come from the script and the narration timeline:
  `episodes/04-koepcke-lansa-508/edit/build_captions.py`. Written forms of names, every cue checked to start within
  0.3 s of the voice, 2 × 42 characters, 1–6 s. Upload them in Studio → Languages, in the same place as the Hindi dub and
  the Hindi title and description.
- Auto-captions misspell names. Don't rely on them.

**Publishing**
- Slot: 21:45 NPT = 11:00 ET, scheduled (research: `episodes/01-everest-1996/publish/posting_schedule_research.md`).
  Upload Unlisted first, review on phone and TV, then schedule.
- Category **Entertainment** on the long video and the Shorts. Altered content: Yes.
- Hindi: dub track + Hindi title and description + Hindi SRT. All three are needed.

**Shorts (ep04 changed the playbook's "four, 32–40 s, days 2–5")**
- Five self-contained mini-stories, each under 60 s, one every second day at the same slot, the strongest two first.
  Ep04 order: Fall, then Boat (our decision angle, with a poll), then the rest in story order.
- Related video → the long episode (the only tappable link). The cover is a frame of the Short itself, uploaded as an
  image (Studio → Shorts → Edit thumbnail). The first 1–2 s decide the swipe.
- Kit: `episodes/04-koepcke-lansa-508/shorts/shorts.md` and `build_shorts.py`; Remotion `src/ShortsEp04/`.

**Working on Windows (laptop)**
- Node: `$env:Path="E:\Arpan_yt_extra\tools\node;$env:Path"`. Python:
  `E:\Arpan_yt_std\tools\third_party\voice_env\Scripts\python.exe -I`. ffmpeg: imageio_ffmpeg binaries in that venv.
  git: `E:\Arpan_yt_extra\tools\git\cmd\git.exe`.
- **Never read-modify-write UTF-8 files via `Get-Content -Raw`** (it destroyed the Hindi and the symbols in the ep04
  guide once). Use the Edit tool, or `[IO.File]` with `UTF8Encoding($false)`. Write commit messages with
  `WriteAllText` (no BOM).
- Check `nvidia-smi` before any GPU job. When other sessions are rendering, CPU Whisper can also run out of RAM.
- Never commit `remotion/package-lock.json`. Commit only your own hunks of shared files such as `remotion/src/Root.tsx`.

## 4. Episode 04 loose ends (not part of episode 05)
- Thumbnail test A3 vs C3 running from 9 Dec. Read the result after day 7 and log the winner in the playbook.
- Next title test: add "Juliane Koepcke".
- Shorts schedule runs to 17 Dec. Fill in the §8.3 measure table in the ep04 guide.
- Log permission replies (photo and footage requests) in `sources.md` / `edit/README.md`.
