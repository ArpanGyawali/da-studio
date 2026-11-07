# Episode 02 narration: English pilot (5 Nov 2026)

**This is a pilot, not the episode audio.** Three passages, each in three delivery variants, so the creator can choose
a direction before the full render. Voice: Chatterbox voice transfer from the synthetic Kokoro voice **am_onyx**
(episode 01's `refs/ref_am_onyx.wav`, the same voice as episode 01). It is not the creator's clone and not the
Chatterbox default voice; `gen.py` refuses to run without that reference. Script: `../script.md` draft v5.2. There is
no music in the pilot: room tone only, with her real WEF voice in the clip slots.

## Listen

`pilot/` (all −16.3 ±0.1 LUFS, −1.8 dBTP, 192 kbps, with the episode 01 fx polish):

| Passage | A: episode 01 baseline | B: dramatic contrast | C: intimate, close-mic |
| --- | --- | --- | --- |
| (i) cold open + WEF clip + promise (c00–p02) | `p1_cold_open_A.mp3` 57.5 s | `p1_cold_open_B.mp3` 60.2 s | `p1_cold_open_C.mp3` 62.0 s |
| (ii) 26 Sep turn → DP2 → the fall, to "Only Morrison has given a full first-hand account." (t01–f05) | `p2_turn_to_fall_A.mp3` 188.1 s | `p2_turn_to_fall_B.mp3` 199.8 s | `p2_turn_to_fall_C.mp3` 211.6 s |
| (iii) Anup Rai, to "Lost in the press" (a01–a19) | `p3_anup_rai_A.mp3` 88.9 s | `p3_anup_rai_B.mp3` 92.6 s | `p3_anup_rai_C.mp3` 101.7 s |

Also `pilot/names_check.mp3` (all 24 names of the pronunciation list, once each, 0.9 s apart; `names_check.csv`).

## What each variant does (numbers)

Chatterbox settings are exaggeration / cfg_weight / temperature. "Tempo" is a pitch-preserving time-stretch (atempo)
applied after the take is chosen. Gaps are the quiet between two lines' audible speech.

| | A: baseline | B: dramatic contrast | C: intimate storyteller |
| --- | --- | --- | --- |
| Settings | episode 01 s3: calm 0.66/0.25/0.75; suspense 0.76/0.22/0.75 on the cold open, turn, DP2, fall and every tagged line | per section: setup 0.60/0.35, lens 0.58/0.38, cold open 0.80/0.22, turn 0.82/0.22, DP2 0.86/0.22, same hour 0.78/0.24, Anup 0.55/0.30, fall 0.50/0.18, close 0.48/0.28 | everything lower: base 0.50–0.56/0.30–0.34, tension 0.62–0.66/0.26, fall 0.42/0.20, close 0.42/0.26 |
| Tags | none (all suspense) | [LIFT] +0.12; [SLOW] cfg 0.18, 130 wpm; [LOW] 0.42/0.18/0.65, 122 wpm, −2 dB; QUOTE −0.08; "Anup is unconscious." FLAT 0.35/0.30/0.60, −1 dB | [LIFT] +0.10; [SLOW] 125 wpm; [LOW] 0.38/0.20/0.62, 118 wpm; QUOTE −0.05 |
| Tempo | 0.92 on every line | per line: target ÷ measured rate, 0.80–1.04 ([LOW] down to 0.76) | same rule, lower targets (mean 0.85–0.88) |
| Gaps | 0.60–0.85 s; paragraph 1.1 s | lean-in 0.40–0.60 s (DP1 build, DP2), turn 0.75–0.95 s, fall 1.3–1.6 s, Anup 0.65–0.85 s; paragraph 0.95–1.8 s | 0.70–1.30 s everywhere; paragraph 1.25–1.9 s |
| In-line pauses | as the model said them | +0.22 s at commas, +0.30 s at colons, +0.40 s at "…" on [SLOW]/[LOW]/fall lines | +0.28 / 0.38 / 0.50 s |
| fx | episode 01 `fx.py`: +2.5 dB below 150 Hz, −1.5 dB at 3.5 kHz, 0.35 s room at −22 dB | same as A | closer: +3.5 dB / −2.0 dB, 0.25 s room at −28 dB |

Scripted silences are the same in every variant (`timing_sheet.csv`): [PAUSE] = paragraph gap + 0.5 s, [BEAT n] = n s,
[HOLD n] = n s + 0.5 s either side (so the picture holds n s clear of words), [MIDROLL] = 2 s. Music cues are listed
there for the edit.

## Measured (`pilot/summary.csv`, per line in `pilot/lines_measured.csv`)

Effective wpm = narration words ÷ time from first to last word, WEF clips excluded, scripted silences included.
Flow wpm leaves out the scripted [PAUSE]/[BEAT]/[HOLD]. Line wpm = words ÷ the line's own span. f0 by pYIN over the
narration only; LRA from ffmpeg's loudnorm on the polished file.

| Passage · variant | effective / flow wpm | line wpm median | [SLOW]/[LOW]/fall lines wpm | f0 median | f0 spread | LRA |
| --- | --- | --- | --- | --- | --- | --- |
| cold open A | 148 / 156 | 180 | 201 (no slowdown) | 103 Hz | 3.2 st | 6.2 LU |
| cold open **B** | **141 / 148** | 168 | **147** | 103 Hz | **4.0 st** | **9.6 LU** |
| cold open C | 136 / 143 | 160 | 152 | 97 Hz | 3.0 st | 6.1 LU |
| turn → fall A | 137 / 147 | 180 | 168 | 104 Hz | 3.5 st | 6.5 LU |
| turn → fall **B** | **129 / 138** | 174 | **130** | 106 Hz | **3.8 st** | 6.2 LU |
| turn → fall C | 121 / 130 | 163 | 149 | 97 Hz | 3.1 st | 5.6 LU |
| Anup Rai A | 139 / 145 | 175 | – | 101 Hz | 3.2 st | 5.3 LU |
| Anup Rai **B** | **133 / 139** | 166 | – | 95 Hz | 3.2 st | 5.6 LU |
| Anup Rai C | 121 / 126 | 150 | – | 94 Hz | 3.0 st | 5.9 LU |

Contrast inside passage (ii), median line wpm: A runs 178–182 everywhere except the fall (152). B goes 182 (DP2
lean-in, 0.55 s gaps) → 130 ([SLOW] Morrison lines) → 122 ("Hilaree Nelson does not survive the fall."), a 60 wpm
swing. C goes 168 → 150 → 137. No passage is above 148 wpm effective; the fastest single lines are short
phrases (line-span p90: A 205, B 187, C 192 wpm).

## Word check

- **Takes:** 1,022 (A 342, B 342, C 338: 4 seeds per line, 6 for short, quoted, named and tagged lines; rerolls for
  "The rope fixers…" and "On a summit day…"), on gpu-l40s, ~6 min per variant. 76–81 % of takes matched the script.
  72 takes added a spurious word at the end ("…back. Now!", "Hey", "Whoa"), mostly on lines of 2–4 words.
- **Choice per line:** fewest word differences (faster-whisper small.en per take, as episode 01's `slicecheck.py`),
  then the lowest cost on pace error, pitch movement (B rewards spread up to 4.5 st, C aims at 2.8, A at 3.2), a
  rising end on a statement, breath/noise before or after the words, long inner silences, clipping and level outliers
  (`build.py`). A second check runs on the **finished** audio, line by line (`joincheck.py`): 17 chosen takes that
  passed raw failed after tempo/fx ("guide" → "god", "wrote" → "rode"): A 3, B 6, C 8. They were replaced by the
  next best take in three rounds (`pilot/bans.json`).
- **Result (`pilot/joincheck.txt`):** 212 of 213 lines match the script in all nine files. The exception is C k09,
  where "her boots" was heard as "booth" in the last run; it passed the two runs before it, so it is a marginal
  take, not a misread. Names aside, three differences are heard in every take and need an ear:
  - t02 "The rope **fixers** are climbing" is heard as "fixes" in almost every take; the few heard as
    "fixers" lost "rope" ("road", "rote").
  - t16 "they **reach** the true summit" is heard as "reached" (all takes).
  - a19 "The mountaineering **writer**" is heard as "rider" in C.
- **WEF clips:** her words are intact in all six. The DP2 clip's script cut (09:22.85) falls in the tail of "But"
  (Whisper heard "But there are ropes"). The build snaps each cut to the nearest quiet frame, so the clip now runs
  09:22.96–09:30.02, and the cold-open clip 00:24.94–00:29.05. **Update the script's cut point to 09:22.96.**

## Names that need a human listen

Whisper cannot judge names (the glossary prompt even nudges it toward the right spelling). Respellings given to the
model are in the pronunciation list in `recording_copy.md`.
- **In the pilot:** Hilaree (said as "Hillary"); Manaslu; Elite Exped; Pam Dorjee, Karma Gelje, Pasang Nima, Dawa
  Chettar (t05–t08); Lhotse (said "Lohtsay"); Sankhuwasabha; Jost Kobusch (said "Yost"); Kantipur; Alan Arnette.
  **Anup Rai** most of all: model input "Anoop Rye". Whisper heard "A nope" (A a11), "Noop" (A a13), "a new bride"
  (one B take).
- **In `names_check.mp3`:** Lalita Rai (heard as "Lolita": check this one carefully); Chamonix ("Shamonee", heard as
  "Sloane"); Papsura ("PopSora"); Yukta ("Jukta"); Pur Bahadur ("Pull Bahadur"); Yulha Nurbu; Palden Namgye; Hkakabo
  Razi.

## Script lines that read badly aloud (suggestions only; `script.md` is not edited)

1. **t02** "The rope fixers are climbing to the top again." In every take "fixers are" blurs into "fixes a".
   Suggest: "The rope-fixing team is climbing to the top again."
2. **t13** "On a summit day, the people who know these ropes best…" Whisper heard "summer day" in 3 of the first 4 A takes
   and "robes"/"roads" in about half of all takes. Suggest "On summit day" and listen for "ropes".
3. **t14** "…at Camp Three, one guide … keeps his team at Camp Three." Saying "Camp Three" twice sounds like a
   mistake. Suggest: "…keeps his team where they are."
4. **t16** "they reach the true summit" sounds like "reached" (tense slip). Suggest: "they stand on the true summit".
5. **p01** The promise question is 26 words in one breath. In A it runs at 172 wpm and in B only 0.53 s follows it.
   Optional split: "And why did a second slope break, at about the same time, a thousand metres below her? It took a
   life the global headlines barely mentioned."
6. **a19** "The mountaineering writer" sounds like "rider" in an American voice. Suggest "The mountaineering
   reporter Alan Arnette wrote:".
7. **q03** (not in the pilot) "He skied down to base camp, while their Sherpa team radioed the news, then waited at
   Camp Four…" Aloud, the order is wrong: he skis to base camp, then waits at Camp 4. Check against S24/S34 before
   recording.
8. **r05** "In autumn, for forty-five years, after 1976, nobody stood on it" has three openers before the verb.
   Suggest: "After 1976, for forty-five autumns, nobody stood on it at all."
9. **d07** "too dangerous to move from C3 to C4" is said "C three to C four", which is jargon to a listener. Keep it
   (it is her quote), but put "Camp 3 → Camp 4" on screen.

## Recommendation: B, with two changes

- **Why B:** it is the only variant that measurably does what the brief asks.
  - Widest pitch movement: 4.0 / 3.8 st, against 3.2–3.5 for A and 3.0–3.1 for C.
  - Widest loudness range in the cold open: 9.6 LU, against about 6 for A and C.
  - A real slowdown: the [SLOW] and [LOW] lines run 122–130 wpm while DP2 runs 182. A never slows below 152, and
    its cold-open [LOW] line runs 201 wpm.
  - Its flow rate (138–148 wpm) is at or just under the 140–150 base. A is 145–156, and the A cold open is over it.
- **Why not C:** it is the most even and the slowest (121 effective / 126–143 flow on every passage). That risks the
  "boring" the creator wants to avoid. Its darker fx and 0.85 mean tempo also made it the hardest for Whisper (8
  finished-audio fails, against 3 for A and 6 for B).
- **Two changes for the full render:**
  1. Keep C's closer fx (+3.5 dB / −28 dB room) for the close and memorial only.
  2. Tighten B's Anup-scene gaps a little more if the creator finds it slow (133 effective).
- **Listen closely to:**
  - B t05–t08 (the four fixers' names).
  - B f01–f04 (the fall: do the added pauses sound natural?).
  - B p02 ([LOW]: 147 wpm, −2 dB).
  - Every Anup Rai line.

## Files and how to rerun

- `recording_copy.md`: every spoken line of the episode (214 rows), with cues, spoken forms and the pronunciation
  list. `timing_sheet.csv` gives the gaps per line per variant, plus the music cues.
- `lines.py`: parser, passages, variant tables, gap rules and respellings. Then `gen.py`/`gen.slurm` (GPU takes),
  `analyze.py` + `check.py`/`check.slurm` (prosody + Whisper per take), `build.py` (choose / build / measure /
  names) and `joincheck.py` (finished-audio check).
- Takes, dry/fx wavs and logs are in `/data/gpfs/projects/punim0406/da_render/ep02_voice/`. Rejected takes are
  deleted; only the chosen take of each line is kept (948 files, 187 MB).

```bash
cd episodes/02-manaslu-2022/voice
PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python
sbatch -p gpu-a100,gpu-l40s,gpu-h100 gen.slurm B            # takes (or: gen.slurm B "t02 t13" 1 = new seeds)
sbatch check.slurm B                                         # prosody + word check of new takes
$PY build.py choose && $PY build.py build B && $PY build.py measure
HF_HUB_OFFLINE=1 /data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/bin/python joincheck.py B
```

ffmpeg is not on the PATH; every tool uses the imageio-ffmpeg 7.0.2 binary in wap-studio's `.venv` (as `tts.py`
does), and that binary decoded the WEF webm, so PyAV was not needed. Whisper runs from `~/.cache/huggingface`. The
copy in `wap-std/envs/hf_cache` lacks `model.bin`.

Reminders: tick YouTube's "altered or synthetic content" box if this voice is used (`pilot/AI_VOICE_NOTICE.md`).
Nothing here is committed.

---

# Full narration: A+ (5 Nov 2026, creator's pick A, improved)

**Listen:** `full/ep02_narration_AP.mp3` (17:43, −16.3 LUFS, −1.8 dBTP; script v5.3 with the four approved tweaks and, from
6 Nov, a19 "The climbing journalist Alan Arnette wrote: …").
Master and sections (fx, native level, unnormalised) are in `/data/gpfs/projects/punim0406/da_render/ep02_voice/full/`:
`ep02_narration_master_fx.wav`, the dry `ep02_narration_master.wav`, and `sections/01_…16_*.wav`, cut in the middle of
the gap between sections. Rejected takes are deleted; 953 files are kept (the chosen takes and the names v2 takes). Timeline (every line's start/end, gap, take, tempo): `full/timeline_AP.csv`.

## What A+ changes from A (`lines.py` AP_*, `full.py`)

- **Base = A exactly:** calm 0.66/0.25/0.75, suspense 0.76/0.22/0.75, tempo 0.92, gaps 0.60–0.85 s, paragraph 1.1 s,
  episode 01 fx. One addition: a line faster than 190 wpm after 0.92 is eased down to 190 (tempo ≥ 0.84).
- **[SLOW], [LOW], [QUESTION] and fall lines** (p02, k15, f01–f06, x14):
  - Generated with cfg 0.18 instead of 0.22.
  - Time-stretched to a target (SLOW 132, LOW 126, QUESTION 128, fall 135 wpm; tempo 0.75–1.0).
  - The take's own pauses at punctuation are lengthened (+0.28 s at commas, +0.32 at colons, +0.42 at "…").
  - A second round at cfg 0.12 was tried for p02, f03, f06 and d22. Chatterbox's own pace hardly moved (p02 still
    196–240 wpm raw), so stretch plus pauses do the work.
- **Four reveal lines** (d22, f04, a11, x14) get 8 takes, a little more exaggeration (0.78–0.85; f04 0.66 at cfg
  0.18), and the take with the widest pitch range and loudness movement wins.

| Line | Pilot A | A+ |
| --- | --- | --- |
| p02 [LOW] "Before this morning is over…" | 201 wpm | **142 wpm** (tempo floor reached; target 126) |
| k15 / f01 / f02 [SLOW] | 178 / 182 / 171 | **135 / 133 / 139** |
| f03 / f05 / f06 (fall) | 164 / 140 / – | **137 / 135 / 153** |
| f04 [LOW] "Hilaree Nelson does not survive the fall." | 157 wpm, 6.8 st, 4.7 dB | **126 wpm, 9.6 st, 7.3 dB** |
| a11 "Anup is unconscious." | 7.9 st, 6.4 dB | **15.1 st, 12.0 dB** |
| d22 "And she goes back up." | (not in pilot; round 1 ran 282 wpm) | 184 wpm, 8.1 st, 9.2 dB |
| x14 "What would you have done?" | – | 128 wpm, 10.0 st |

(st = f0 range p95−p5 in semitones; dB = spread of the 100 ms loudness while voiced.)

**Pace by section** (`full/sections_AP.csv`; effective = first to last word, scripted silences in, WEF clips out;
flow = scripted PAUSE/BEAT/HOLD/MIDROLL out):

| Section | effective / flow wpm | | Section | effective / flow wpm |
| --- | --- | --- | --- | --- |
| Cold open | 140 / 153 | | Fall | **108 / 131** |
| Promise | 149 / 149 | | Same hour | 154 / 154 |
| Setup | 147 / 147 | | Anup Rai | 140 / 146 |
| Re-hook, true summit | 148 / 152 | | Lens 2 | 149 / 149 |
| DP1 | 146 / 154 | | Search | 145 / 150 |
| Lens 1 | 153 / 155 | | What changed | 141 / 144 |
| Turn | 133 / 137 | | Close | 131 / 150 |
| DP2 | 153 / 153 | | Memorial | 110 / 142 |

Whole file: 2,398 words in 1061.8 s = 135.5 wpm including every hold.

## The pilot glitch at 1:16–1:18 (p2_turn_to_fall_A)

- **Where:** line t22, "Now she has to get down." (take s3007).
- **What:** a take artefact.
  - After "down." the take is silent for 0.32 s.
  - Then comes a detached 0.12 s burst at −13 dBFS (take time 2.03–2.15 s, file time about 76.8 s).
  - Whisper ignored the burst, so the word check passed.
  - The edge detector counted the burst as speech, so the line "ended" at the blip. The listener heard: words, a
    pause, a blip, then the 0.82 s gap.
- **Fix:**
  - `full.detached()` finds any burst of 0.3 s or less separated from the words by 0.2 s or more of quiet, before
    the first or after the last Whisper word.
  - It adds cost to such takes and trims the burst if one is still chosen. It catches the pilot take.
  - 5 of the ~1,000 A+ takes had one; none was chosen, and no trims were needed.
- **Seam check** (`full.py seams` → `full/seams.csv`):
  - Every one of the 215 gaps is within ±0.05 s of the timing sheet.
  - Nothing is above −45 dBFS inside any gap; there are no clicks and no unplanned inner silences.

## Word check

- **Takes:** 1,014 A+ takes; each was checked raw (Whisper per take), then the finished master was checked line by
  line (`fullcheck.py` → `full/fullcheck.txt`).
- **Replacements:** 15 chosen takes failed only after tempo/fx and were replaced (`full/bans_AP.json`). Three lines
  were rerolled again: m02, q03a ("He skied" was heard as "He's gayed") and k14. s07 was replaced last: its take
  dropped "Of".
- **Final result** (`full/fullcheck.txt`, then `fullcheck_subset.txt` after s07):
  - Every one of the 212 lines matches the script, names aside.
  - The names Whisper respells (Kakabo, Yokta, Chhitter, Noop) are listed in `full/fullcheck.txt`.
- **Accepted as heard, listen to them:**
  - k14 "transitioned from" is heard as "transition from" in all 20 takes (the -ed is swallowed before "from"; it
    is Morrison's quote).
  - t16 "reach the" is heard as "reached".
  - n05 "climbs" is heard as "climes" (homophone).
  - a19 "climbing writer" was heard as "climbing rider" (the American flapped t). Superseded by the re-render below.

## Names check v2 (`names_check_v2.mp3`, `names_check_v2.csv`)

Each option is read as "Option N. <respelling>." and listed with what Whisper heard **without** the names prompt.

| Name | Used in the full render | Other options in the clip |
| --- | --- | --- |
| Pasang Nima ("PAH-sung") | **option 3 "Passung Neema"** (creator's pick, 6 Nov) | 1 Pasang (old) · 3 Passung · 4 Pahsung ("Pasun", runner-up) · 5 Pasung |
| Sankhuwasabha (one word) | **option 3 "Sunkhuwasabha"** (heard "Sanku Wazaba") | 1 Sankhuwa-sabha (old: "Sankwa, Sabah", the split) · 2 Sankhuwasabha · 4 Sankhoowasabha · 5 Sunkoowasabha |
| Anup Rai ("Uh-noop Rye") | **option 1 "Anoop Rye"** (heard "UnuBri") | 2 Uh-noop ("new bry", first vowel lost) · 3 Unoop |
| Lalita Rai ("Luh-li-taa") | **option 1 "Lalita Rye"** (creator's pick, 6 Nov; the creator's ear decides, although Whisper heard "Lolita") | 1 Lalita (old: "Lolita") · 2 Luh-li-taa · 4 Luhleetah |
| Chamonix ("sha-mo-NEE") | **option 1 "Shamonee"** (heard "chamony") | 2 Sha-mo-nee ("shot mole knee") · 3 Shah-moh-nee · 4 Chamonix (spelling; Whisper's prior) |

If the creator prefers another option, change `RESPELL` in `lines.py` and regenerate only the lines with that name:
Pasang t07, Sankhuwasabha a02, Lalita w03, Chamonix s02, Anup a01 a11 a13 a19 w03 o04.

## Rerun

```bash
PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python
sbatch -p gpu-l40s,gpu-a100,gpu-h100 gen.slurm AP "t07 a02" 4      # new takes for some lines (round 4 seeds)
sbatch check.slurm AP
$PY full.py choose && $PY full.py join && $PY full.py seams && $PY full.py measure
HF_HUB_OFFLINE=1 /data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/bin/python fullcheck.py
```

Notes:
- **WEF clips:** each cut snaps to the nearest quiet frame. The DP2 clip runs 09:22.96–09:30.02. The closing clip is
  two cuts joined with short fades; the edit's wind bed covers the join, as the script asks.
- **Alternates:** the four wording tweaks were approved before the alternates were needed, so they are in the main
  join. No alternates folder was made.

## 6 Nov: a19 re-rendered ("climbing journalist")

- **New take:** a19 now reads "The climbing journalist Alan Arnette wrote: …" (creator-approved, script v5.3).
  - 6 new takes (seeds 500007–505007), same A+ settings (QUOTE line, calm 0.66/0.25/0.75, tempo 0.92); all 6 heard
    "journalist" correctly.
  - Chosen: **s501007**, 6.13 s (was 5.75 s), 166 wpm at 0.92, level −20.7 dB, f0 109 Hz, spread 2.4 st.
  - Neighbours a16–z02: −20.9 to −23.9 dB, 90–108 Hz, spread 1.1–3.4 st, 175–207 wpm. The quote line is the slowest;
    the louder s503007 (−19.2 dB) was rejected.
- **Nothing else moved:**
  - Every other line keeps its take, tempo and gap; the timelines differ only by ±1 ms of rounding.
  - The lines after a19 shift by +0.38 s.
  - The room-tone bed is now cut from one fixed 25-minute render, so future one-line edits leave it identical under
    every other line.
- **Results:**
  - Length: 1062.6 s (**17:43**).
  - Seam check: 215/215 gaps within ±0.05 s, nothing in any gap, no clicks.
  - Word check of a16–z02 on the finished master: all match (`full/fullcheck_subset.txt`).
  - Rejected a19 takes are deleted.

## 6 Nov: the creator's name picks (Pasang, Lalita)

- **The picks:** from `names_check_v2.mp3`, Pasang Nima = option 3 "Passung Neema" and Lalita Rai = option 1, the
  plain "Lalita". Sankhuwasabha, Anup Rai and Chamonix are unchanged.
- **Re-rendered:** only t07 ("Pasang Nima.") and w03 ("Months later, Anup Rai's widow, Lalita Rai, told the Thomson
  Reuters Foundation:"), with the same A+ settings.
  - Takes: 12 for t07 and 8 for w03 (seeds 600007+ and 700007+).
- **How the takes were picked:** Whisper cannot judge the pronunciation, so the takes were also transcribed without
  the names prompt, and the pick is the closest spelling with no artefacts and a level, pitch and pace inside the
  neighbouring lines'.
  - t07 **s605007**: heard "Passong Nima" with no prompt. −19.0 dB, 106 Hz, 98 wpm; neighbours t05–t08: −23 to
    −18 dB, 98–125 Hz, 95–132 wpm.
  - w03 **s703007**: heard "Anup Rai's widow, Lalita Rai" with no prompt. −22.5 dB, 101 Hz, 141 wpm; neighbours:
    −22 to −23.5 dB, 96–102 Hz.
- **Nothing else moved:** every other line keeps its take, tempo and gap (checked against the previous timeline).
- **Results:**
  - Length: unchanged at 1062.6 s (**17:43**).
  - Seam check: 215/215 gaps within ±0.05 s, nothing in any gap, no clicks.
  - Word check of t06–t08 and w02–w04 on the finished master: all match.
  - Rejected takes are deleted.
- **Listen:** whether t07 sounds like "PAH-sung"; one no-prompt transcript ("Passong") is not proof.

## 7 Nov: script v5.4 (stronger fall, tighter aftermath)

- **New lines (N1–N4)**, same A+ settings, 8 takes each, chosen by word check, then cost and neighbour match:
  - N1 k12a "Below her skis, the ridge drops away on both sides." (taut, cfg 0.18, target 135 wpm): s102007, 135 wpm.
  - N2 f03b "About fifteen minutes later, her expedition company gets the call." (fall, target 135): s103007, 135 wpm.
  - N3 w08b "Pur Bahadur "Yukta" Gurung, from Laprak, kept climbing.": s303007, 143 wpm.
    - With the quote marks in the model input, all 8 takes paused after "Yukta" ("Pur Bahadur Yukta, | Gurung from
      Laprak"), so the line was regenerated from `TTS_OVERRIDE` without the marks.
  - N4 w12 "And Manaslu? In September 2026, two climbers died in an avalanche at Camp 3.": s2007.
- **Moved without re-recording:** q02 (Morrison: "I did everything I could…") now sits after f03 "…five thousand
  feet." with a [PAUSE] before it (f03's gap is 1.6 s, was the 2 s beat). It keeps its own take and pace (cue
  `ASIS`). After it come N2, then [BEAT 2 s], then [LOW] f04.
- **Removed:**
  - h04 (avalanche times), a15 ("That is a newspaper's report…"), n04 ("Experience helped…").
  - q01 ("High on the mountain…"); q05–q07, the spoken list after "And the first reports did not agree." (q04 was
    already its own take, so nothing had to be trimmed).
  - w02 ("Of the 407…"); w05–w06 (the Morrison-project line); w07–w08 ("In 2024…" and the quote); w11 + old w12
    (replaced by N4).
- **Gaps:**
  - Every kept line keeps its v5.3 gap exactly, read from `full/timeline_AP_v53.csv`.
  - Only the cue changes in v5.4 differ: f03 now has [PAUSE] instead of [BEAT 2 s].
  - New lines get A's 0.60–0.85 s phrase gap; f03b has the scripted [BEAT 2 s].
  - All other takes, tempos and line lengths are identical (checked against the v5.3 timeline).
- **Results:**
  - Length: 1017.0 s (**16:57**), 2,284 words.
  - The fall: 52.2 s (was 37.7). Same hour: 46.4 s (was 54.5). Anup Rai: 91.6 s. The search: 24.5 s (was 47.3).
    What changed: 48.0 s (was 75.7).
  - Seam check: 205/205 gaps on plan (±0.05 s), nothing in any gap, no clicks.
  - Word check on the finished master: the new lines and every neighbour of an insertion, move or removal (26
    lines) match the script (`full/fullcheck_subset.txt`).
  - Rejected takes and the takes of removed lines are deleted.

## 8 Nov: script v5.5 (no new recordings)

- **Removed:** l08 ("Most days, this shortcut works…"), l12–l13 ("None of this tells us…"), n01 ("Part of the
  answer is simple…") and n09 ("Their risk is not in those numbers."). Their takes are deleted.
  - l11 now ends lens 1 with the 1.1 s paragraph gap that l13 had before the subscribe line.
- **Fixers' names** (t05–t08) now run as one quick roll: 0.12 / 0.13 / 0.14 s between the names (were 1.0 s; new
  `ROLL` cue).
  - The group lasts 4.97 s (was 7.57 s), with the 0.63 s gap before and 1.1 s after unchanged.
  - The name takes themselves are unchanged. They are slowish one-word reads; a faster roll would need new takes.
- **Unchanged:** every other take and gap (from `full/timeline_AP_v54.csv`).
- **Results:**
  - Length: 994.7 s (**16:35**), 2,228 words. Lens 1: 62.4 s (was 74.2); lens 2: 48.6 s (was 56.6).
  - Seam check: 200/200 gaps on plan, nothing in any gap, no clicks.
  - Word check of the names and every neighbour of a cut: all match.

## 8 Nov: fixers' names as one line; new closing line

- **Fixers' names, now one line.**
  - t05–t08 are replaced by one line, t05a "Pam Dorjee, Karma Gelje, Pasang Nima, Dawa Chettar." (same
    respellings, "Passung"). It was read as a list, in 12 takes; the target was 160 wpm, with no added pauses.
  - The model's natural list read runs 4.1–5.3 s; 3 s would need a 1.4× speed-up, which was not used.
  - Chosen: **s5007**, 4.09 s at tempo 1.0 (the four separate takes plus gaps were 4.97 s). It was word-clean, had
    the shortest inner pauses (0.19 s), no breath noise and a normal level.
  - Two takes misread "Pam" ("Am", "Hom") and were rejected.
  - The gaps before (0.63 s) and after (1.1 s) are unchanged. Takes t05–t08 are deleted (copy of the old copy:
    `logs/recording_copy_v55_sep_names.md` on punim0406).
- **Closing line.**
  - e01 is now "Next on Decision Altitude: another decision that decided everything." (creator-approved). e02,
    "Subscribe, so you're there for the next decision.", keeps its take.
  - 8 takes, all word-clean. Chosen: **s100007**, 3.98 s, −21.3 dB, 107 Hz, spread 3.4 st, 136 wpm. The close
    around it (x14, e02, o01) runs −20.7 to −22.4 dB, 100–120 Hz, spread 2.1–3.3 st, 127–183 wpm.
  - The 4.0 s hold before it and the gap after are unchanged.
- **Results:**
  - Length: 993.3 s (**16:33**). Every other take and gap is unchanged (checked against `full/timeline_AP_v55.csv`).
  - Seam check: 197/197 gaps on plan, nothing in any gap, no clicks.
  - Word check of t04, t05a, t09, x14, e01, e02 and o01 on the finished master: all match.
