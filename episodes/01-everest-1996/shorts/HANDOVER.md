# Shorts handover (episode 01)

Status on 3 Nov 2026 (evening): all four Shorts are on ①'s formula with the creator's final tweaks (A text without
plates, B dated openings, C a cinematic suspense motif per Short ending in exactly 1.0 s of digital silence) and are
rendered to `da_shorts/final/`. Previous uploads: `da_shorts/v5/<id>_v5.mp4` (state before these tweaks).
Lengths ① 36.3 s, ② 38.7 s, ③ 43.8 s, ④ 43.1 s; all −14.1/−14.2 LUFS, TP −1.6 dBTP; the 1.0 s silence is exact digital
zero in each mix WAV (silencedetect on the AAC finds 0.98-1.00 s). Review stills, sheets (`<id>_review.jpg`) and
`contrast_report.json` (446 text regions, 0 failures): `da_shorts/review_v6/`.
House rules: `CLAUDE.md` at the repo root (facts trace to `sources.md`, no blame, AI clips anonymous + "Reconstruction",
no recognisable real people, no commits without the user's OK).

## 1. Pipeline, end to end

```
shorts_spec.json ──build_shorts.py──► timelines/<slug>.json      (Remotion reads this)
   (the ONLY file to edit)            timelines/<slug>_audio.csv (narration cut list)
                                      shorts_scripts.md          (generated scripts, titles, pinned, flags)
timelines/<slug>.json ──mix_shorts.py──► da_shorts/audio/<slug>_{voice,mix}.wav  (+ timelines/<slug>_mix.json)
                      ──join_check.py──► timelines/join_check.json (every piece re-transcribed)
remotion/src/Shorts/* ──render_shorts.slurm──► da_shorts/video/<id>_picture.mp4 ──mux_shorts.sh──► da_shorts/final/<id>.mp4
check_renders.py (duration, LUFS/TP of the AAC, 10-frame sheet + loop strip)
remotion/scripts/review-shorts.mjs (normal / UI-preview / text-free stills) ──contrast_check.py──► contrast_report.json
```

Slugs / ids: `short1_rule` `Ep01-Short-1-Rule`, `short2_bottles` `Ep01-Short-2-Bottles`,
`short3_leftfordead` `Ep01-Short-3-LeftForDead`, `short4_lopsang` `Ep01-Short-4-Lopsang`.

### shorts_spec.json (per Short)
- `segments`: in order. `{"id","reuse": "<exact line text from voice_test/full_v6/timings_v6.csv>"}` cut from
  `voice_test/full_v6/FULL_everest_1996_story_v6.wav`; `"words": [from, to)` keeps part of a line; `"caption"` overrides
  the caption text (numerals, "Col" for the TTS spelling "Coll"); `{"new": "...", "id_take": "n2a"}` = a recorded new line
  (`voice/takes.json`). `gap` = quiet before the segment (Shorts rhythm 0.3-0.45 s; ONE held beat ~1.0 s per Short).
  `cut_in` / `cut_out` (seconds in the v6 WAV) override a cut point; `fade_out` lengthens one join's fade.
- `visuals`: contiguous layers, each from its `from` anchor to the next. Kinds: `flow` (AI clip id, `focus` in source px,
  `zoom`, `rate`), `photo` (`src`, `focus` 0-1, `grade` cold/night/dusk), `footage` (stock mp4), `night`, `black`.
- `cards`: `hook`, `punch` (upper / center), `tag`, `name`, `date` (big top-band text, `size`), `split`, `hud`, `radio`,
  `map1995`, `quote`, `memorial`, `clock`, `question` (end card). Captions hide under `punch`, `memorial`, `question`.
- `bed`: sound layers (`file` from `sound/sfx/gen`, `sound/music/score`, `sound/music/library`; `gain`, `duck_db`,
  fades, `offset`, `loop`), plus `"@ticks"` (the ① clock, see §3). `silence`: `[[from, to]]` digital-zero windows.
- Anchors (never typed seconds): `"b"` start of segment b, `"b.e"` end, `"b.w:wait"` first word starting "wait",
  `"end"`, with `+0.4`/`-0.2` offsets; bare numbers are seconds. Unknown ids fail loudly.
- Also: `title` (contains "Everest 1996"), `pinned` (starts "▼ Full documentary ↗ [link]", ends with the next-episode (Manaslu 2022) subscribe
  line, no schedule promise), `fb`, `flags` (fact notes), `post_day`, `pill`, `pillIn`, `tail` (end-card length).

## 2. Visual system (v4, creator-approved after a phone review)
- One family: Inter (heavy 800-900). No italic serif anywhere. Minimum 34 px at 1080 width.
- Zones (`remotion/src/Shorts/layout.ts`): top band y 196-650 (pill at 196, "Reconstruction" at 284, titles from 372);
  middle ~700-1150 kept for the picture; lower band: name cards / tags bottom at 1285, caption box 1300-1500;
  nothing below 1520; nothing right of x 930 below y 860 (button column).
- Always-on scrims top (0-650) and bottom (1150-1920) in `Short.tsx`.
- Captions 86 px weight 900 white, amber current word, in a dark rounded box (78 % black), 2-4 words / ≤26 chars.
- Tags, attributions, hedges, photo-year notes: bold 36 px on solid dark chips (`Chip`, 94 % opacity).
- Name card: name 54 px, role 36 px (≤5 words), solid dark card with amber edge. Never over an AI figure.
- Coloured text (amber/red titles and punch numbers, the HUD's red/blue lines, split words, the clock, radio labels)
  NEVER sits on a plate or box (creator, 3 Nov): `outlined(size)` in `cards.tsx` = dark stroke ~10 % of the size
  painted under the fill + a soft shadow. Small white text (captions, tags, name cards, sub-lines, HUD head/note,
  radio sub) keeps its dark chip/box. The HUD and radio cards are "bare" panels now.
- Hook titles (3 Nov): every hook carries `"lockTo": "THE 1 PM RULE\nON EVEREST"` so all four share ①'s size
  (~129 px measured by `hook_px.py`), in short stacked lines (≤13 chars) on a wider block (`HOOK_W` 1032, top
  `hookTop` 364, line-height 0.98); `accent` may be a list (one phrase per line). Sub-lines 62 px on their chip.
  Block bottoms: ① y 725 (38 %), ② ④ y 850 (44 %), ③ y 609 (32 %).
- End card: ≥2.8 s fully visible; question 90 px white, prompt 56 px amber, "▼ FULL DOCUMENTARY BELOW" 44 px pill
  above y 1512; dark field over the picture; then a 0.45 s dissolve into frame 1 (loop).
- `uiPreview` prop overlays a mock Shorts player (`UiMock.tsx`) for review stills only. `hideText` renders the
  picture + scrims only (contrast reference). `showSafe` draws the zones.

## 3. The formula (creator-approved on ①, 3 Nov; now on all four)
1. Context pill "MOUNT EVEREST · MAY 1996 · 8,848 m" snaps in at 0.1 s (scale 1.15→1, 8 frames, `pillIn: 0.1`) on a deep
   sub-bass hit (`impact_sub_01.flac` at 0.1 s), big (≤52 px, fitted) until 2.8 s, then the small tag.
2. Headline in brand amber with one key phrase in red (`"color":"amber","accent":"1 PM","accentColor":"red"`), on a plate.
3. Key number held as a big `date` card for the whole line it belongs to (≥2.5 s), e.g. "330 FT / below the summit (1995)".
4. Sound: the episode's signature 2:10 clock (K09 in `sound/cues.py` = `clock_tick_*` in `sound/sfx/gen`) as `"@ticks"`:
   steady ~1 tick/s, then from `accelFrom` an eased acceleration to `r1` (3.6/s) with a heartbeat (`pulse_heart_55bpm`
   lub-dub) rising with it, climaxing on the stakes line's last word; HARD CUT there; `silence` window of exactly 1.0 s
   (no room tone); the question comes in with a `pad_dark_01` swell that resolves into the loop. Ducked under voice.
5. End-card prompt as a direct comment ask: "COMMENT: TURN HIM AROUND — OR WAIT?".
   ① times are in `timelines/short1_rule.json` (silence window = `silence`).
6. Every Short opens on the date: ① "May tenth, 1996." is a word-level cut from the cold-open line (cut_in 2.48 s:
   "afternoon" runs into "May" with no pause, 2.48 is the dip in the nasal murmur; 40 ms `fade_in`); ②③ re-recorded
   whole (n2c, n3d); ④'s n4a already started "May 1996.".
7. The motifs (all from `sound/sfx/gen`, built with two mixer tools: `"ramp": [[anchor, dB], ...]` on any bed layer,
   and `"@pulse"` = a one-shot `slice` of a `sample` repeated at a piecewise-linear `keys: [[anchor, rate/s, dB, speed]]`):
   ② radio static (ramp) + laboured mask breathing (@pulse on one breath of `oxygen_regulator_breath_loop_01`,
   0.32 → 0.62 breaths/s, speeding up 14 %) from Hall's radio call, a dip under "They weren't.", a drone under Cotter;
   cut after "Hall stayed." (the punch card holds through the silence) → end card.
   ③ drone + heartbeat (@pulse on one lub-dub of `pulse_heart_55bpm`) slowing 63 → 36 bpm through the cold, the drone
   building into the decision; cut after "…on the South Col." (memorial card holds) → "Was it the right call?".
   ④ storm wind + deep drone (`drone_tension_02` + `pad_dark_02`) dropping low at the letter, then building to the
   avalanche line; cut after "…killed Lopsang too." (picture cuts to black, date card holds) → "Remember his name.".
   Music cues no longer used in ②③④ (Dirge, MUS3, Love's Aftermath). The other held beats are 0.5-0.6 s.

## 4. Voice (new lines)
- Config `voice_test/configs/story/cb_am_onyx_s3.json` (Chatterbox transfer from a synthetic Kokoro am_onyx clip;
  never the creator's voice), calm delivery. Copy text into `voice/recording_copy_rN.md` (sections `### nX.wav - ...`;
  TTS spellings: "Coll" for Col).
- `cd shorts/voice && sbatch --partition=gpu-a100-short,gpu-a100,gpu-l40s,gpu-h100 make_shorts_voice.sh "7 1007 2007 3007 4007 5007 6007 7007" recording_copy_rN.md takes_rN`
  (~1 min of GPU; takes land in `/data/gpfs/projects/punim0406/da_shorts/voice/takes_rN/`).
- Word check every take: `cd ../../voice_test && HF_HUB_OFFLINE=1 /data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/bin/python slicecheck.py /data/gpfs/projects/punim0406/da_shorts/voice/takes_rN/s<seed>`
  (do NOT set HF_HOME; whisper is in the default cache).
- Measure: `/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python voice/score_takes.py takes_rN n1a,n1b`
  → pick a matching take with median f0 near 98.6 Hz (the narrator), pitch spread ~5-7 st, falling end, natural rate.
- Add it to `PICK` in `voice/pick_takes.py`, run it (`.venv` python, `HF_HUB_OFFLINE=1`): trims, copies the wav to
  `shorts/voice/`, writes `takes.json` (length + word times). Then `"id_take"` in the spec. Add the line + source to
  `sources.md` → "Shorts (episode 01)".

## 5. Gotchas (all hit at least once)
- Whisper word times in `edit/words_v6.json` drift by 0.1-0.3 s. Partial-line cuts snap to the quietest 10 ms within
  ±0.15 s, but check every partial cut: `join_check.py` (transcription) AND the energy envelope around the cut
  (10 ms RMS printout of the v6 WAV). Use `cut_in`/`cut_out` for hand-set points. Examples: ③ "At first light" lost
  "At"; ① "…will be dead" had "dead" cut off (now `cut_out` 47.25, in the quiet before "Including"); ④ "down|until"
  has no gap (50 ms fade).
- Whisper mishears unchanged lines ("Weathers"→"Withers", "and"→"in"): not join errors.
- `getStaticFiles`/flow clip names: clips are `public/episodes/01/flow/AI_CLIP_<ID>.mp4`. `FilmLook` and `FLOW_CROP`
  are COPIED into `Shorts/media.tsx` from `Episode/shots.tsx` (not exported there, Episode/* was off limits): keep in step.
- Muxing: never `apad` + `-shortest` with `-c:v copy` (ffmpeg hangs forever writing the moov). `mix_shorts.py` pads the
  WAV to whole frames instead. ffmpeg = imageio's binary (path in `mux_shorts.sh`); there is no system ffmpeg.
- AAC adds ~0.3 dB of true peak: the WAV is limited to −1.6 dBTP so the mp4 stays ≤ −1.
- Slurm: `--export=NONE` makes `nproc` 1 but renders are still ~3-4 min per Short; pass `IDS` with `--export=NONE,IDS`.
- Disk: punim0401 (repo) is ~99 % full. Videos, takes, review PNGs → `/data/gpfs/projects/punim0406/da_shorts/`. Repo
  keeps code, spec, timelines, chosen take wavs (<200 KB each) and small sheets in `shorts/stills/`.
- Never `rm` with a shell variable in the path (blocked); use literal paths.
- `review-shorts.mjs` bundles at start: rebuild the timelines BEFORE starting it.
- The context-pill fit uses canvas `measureText`; keep the generous margin (WIDE_W − 150) or the big pill clips.
- A card's own scrim draws over earlier cards (it once dimmed the clock): rely on the global scrims.

## 6. Commands: rebuild, render and verify one Short
```bash
EP=/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996
PY=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin/python
VENV=/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/bin/python
export PATH=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin:$PATH
cd $EP/shorts
python3 build_shorts.py                          # spec -> timelines + shorts_scripts.md (prints lengths)
$PY mix_shorts.py short2_bottles                 # narration + bed + master (prints LUFS / TP / bed vs voice)
HF_HUB_OFFLINE=1 $VENV join_check.py             # every piece re-transcribed
cd ../../../remotion && npm run lint
IDS="Ep01-Short-2-Bottles" sbatch --cpus-per-task=16 --mem=32G --export=NONE,IDS ../episodes/01-everest-1996/shorts/render_shorts.slurm
#   -> da_shorts/video/<id>_picture.mp4, then mux -> da_shorts/final/<id>.mp4 (log: da_shorts/logs/render-<job>.log)
EXTRA="0.3" node scripts/review-shorts.mjs /data/gpfs/projects/punim0406/da_shorts/review Ep01-Short-2-Bottles
cd $EP/shorts && $PY contrast_check.py /data/gpfs/projects/punim0406/da_shorts/review   # must print 0 failures
$PY check_renders.py                             # lengths, −14 LUFS / TP ≤ −1, sheets + loop strips in da_shorts/
$PY review_sheets.py /data/gpfs/projects/punim0406/da_shorts/review   # per-Short review sheets (normal + UI)
FF=$($PY -c 'import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())')
$FF -i /data/gpfs/projects/punim0406/da_shorts/final/<id>.mp4 -af silencedetect=noise=-70dB:d=0.5 -f null - 2>&1 | grep silence_   # the 1.0 s window
```
Keep the previous upload as `da_shorts/vN/<id>_vN.mp4` before re-rendering. LOOK at the sheets (normal and UI) every time.

## 7. Open items
- Ear checks (no human has heard the 3 Nov mixes yet): ① the "May tenth, 1996." splice (the cut sits inside a nasal
  murmur; transcription and envelope are clean); ② the mask-breathing level against the voice; ③ whether the slowing
  heartbeat reads as hypothermia and not as a clock; ④ the drone's low end on phone speakers; all four: the 1.0 s
  silence + end-card swell.
- Older ear checks still open: ④ "His lead Sherpa, Lopsang Jangbu…" (possible odd pause), ①'s other splices.
- End-card prompts of ②③④ now use the "COMMENT: …" form (creator, 3 Nov).
- Review stills: `remotion/scripts/review-shorts.mjs` now adds 0.3 s, the middle of each silence window, the last
  frame and a HUD after its flip; `review_sheets.py <dir>` makes per-Short sheets (normal + UI rows).
