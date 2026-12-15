# Episode 05 (BA 5390) · sound plan

Written 15 Dec 2026 against `script.md` v4 and `shots.md` (row numbers `#n`). Same method as episode 04
(`episodes/04-koepcke-lansa-508/sound/README.md`): every cue is anchored to a narration line id, never to a programme
time; effects are made in code or come from the same free libraries; the score is original and written in code; the mix
is −14 LUFS-I, ≤ −1 dBTP. Times in this file are the script's rough times, for orientation only.

**Rule for this film: nothing decorative.** A sound is in the plan only if it tells the viewer where they are, what just
happened, or that something has stopped. Everything else is left out, and the left-out list is in §9.

## 0. State

| Part | State |
| --- | --- |
| Effects library | **48 files on disk** in `sound/bulk/sfx_gen/` (gitignored), listed in `sfx_manifest.csv`. 46 made by `make_sfx.py`, 2 copied from episode 04. Checked by measurement only (§10). **Nobody has listened to them yet.** |
| Radio treatment | `radio_filter.py`, tested on 12 s of episode 04 narration (band and level as designed). Not yet run on episode 05: there is no narration yet. |
| Score | **Not written.** It follows the cue slots, and the slots need the narration timeline (`voice/timeline_en_v*.csv`), which does not exist yet. Cues and design are in §7. |
| `cues.py`, `narr05.py`, `mix.py` | **Not written.** They are ports of episode 04's three scripts and need the timeline and `edit/edl.json`. §6 is the cue list they will encode. |
| Real recordings | **None downloaded.** Candidates from episode 04's libraries are in §11 and wait for the creator's yes. |

## 1. Sources and licences (the same as episode 04; nothing new)

| Source | Licence | Monetised YouTube use | Used here |
| --- | --- | --- | --- |
| Procedural, `make_sfx.py` (numpy/scipy, seeded) | Owned by the channel | Yes | 46 files |
| Episode 04 procedural files (`04-…/sound/bulk/sfx_gen/`) | Owned by the channel | Yes | `ep04_air_floor_04`, `ep04_sub_hit_soft_01` (copies) |
| Original score, `music/compose_score.py` (to write) | Owned by the channel. Renderer: FluidSynth + MuseScore General soundfont, MIT | Yes | all music |
| BigSoundBank (Joseph Sardin) | CC0, credit optional | Yes | none yet; candidates in §11 |
| Mixkit | Mixkit Sound Effects Free License | Yes | none planned |
| xeno-canto via Wikimedia Commons | per file (ep04 used CC BY-SA 4.0) | Yes, with credit | none (no birds in this film) |

No NC licence, no paid library, no AI sound generator, no vidIQ tool. No recording of a real aircraft warning, a real
radio call or a real person's voice. When a real recording is added, log it in `../sources.md` with URL, author, licence
and the date, as episode 04 did under "Sound".

## 2. The click (motif): exactly six, nowhere else

One torque-limiting screwdriver click, `gen/click_01.flac`, dry, close, dead centre. The same file every time, so the
ear learns it. No reverb. Nothing else sounds within 0.4 s before it or 0.8 s after it (music and beds are held out or
ducked to silence around it). Not in the Rewind. Not under any other bolt shot.

| Click | Line · row | Placement | File · level |
| --- | --- | --- | --- |
| (a) | between c08 and c01 · #8→9 | The wind cuts dead on the last word of c08. The click lands 0.35 s later, in nothing. c01 starts after it | `click_01` · 0 dB (peak about −6 dBFS in the mix) |
| (b) | c03 · #12 | On the 84th dot. Picture hit, else the end of "Eighty-four of them" | `click_01` · −2 dB |
| (c) | p03 · #16 | Under the redacted warning, in the written pause before "It was given." Music ducks to nothing for 1.2 s | `click_01` · −2 dB |
| (d) | n27 · #59 | On "seem to tighten": `bolt_turn_01` runs under "They turn", the click lands as the word "tighten" ends | `click_01` · 0 dB |
| (e) | n28 · #59c | After "So they slip.": `thread_ride_01`, then the doubled click. The second click is 70 ms late and 1.5 semitones flat | `click_double_wrong_01` · 0 dB |
| (f) | e06 · #113 | Alone under the question card: 1.2 s after the last word, inside gate G4 (everything else at digital zero) | `click_01` · 0 dB |

This is the map in `shots.md` (devices table = sound list), which is newer than the "Sound and music" notes at the end
of `script.md`. Those notes list three clicks and a Rewind "built from the wind bed and the click"; shots.md has six
clicks and a Rewind from the wind bed only. This plan follows shots.md.

`click_01` is a procedural stand-in. shots.md asks for **one recorded** click. See §11: the creator can record one, or
approve a BigSoundBank ratchet to cut one from. Swapping the file changes nothing else.

## 3. Wind

- **Preview (cold open, c05–c08, #1–8):** `wind_cockpit_high_01`, in on the first frame, harder on the outside views
  (#3–8, +3 dB), cut dead (5 ms) on the last word of c08. No wind again until the bang.
- **Main bed (x02 → d13, #29–41 and #71–95):** one continuous cockpit wind from the bang to touchdown. It starts
  0.2 s after the bang (the bang is dry; the rush `decomp_rush_01` bridges). It thins with height as the aircraft comes
  down, by cross-fading three files 6 s each: `high` (x02–k01) → `mid` (k02–k23) → `low` (k14–d13).
- **It does not play over the night shift (#42–69) or the lens.** At x18 the bed is pulled down over the clock
  spinning back and is out by the first frame of n01. It comes back as a hard cut on the picture cut into #71 (k01),
  not under u01.
- **Under words:** duck −6 dB, and the voice must sit at least 6 dB over wind + music at every line (episode 04's
  storm was at 0 dB for six seconds; check with `voice_guard.py`, TARGET 6, MAXCUT 6). Under radio cards a further
  −4 dB ("[ROOM: wind, lower]").
- **Stops:** the bed ends with the reverse thrust dying, about 6 s after the wheels touch. d14 is spoken in the first
  quiet of the flight. No wind in the aftermath, the close or the end screen.

## 4. Radio lines: no real radio recording is used

**No recording of the real radio traffic is used anywhere in this film. We hold the official transcript, not the
tape.** Every radio line is the film's own narrator reading the transcript, passed through `radio_filter.py`, under a
card that says "Official radio transcript". It is never acted, never given a second voice, never called a recording.

- Lines treated: **c05, d02, k16, d04, d15** in full, and the quoted words only in **k09** ("How do you read?").
  The quote cards (n15, "That is acceptable.", k20, k21, a02) are **not** radio and are not filtered.
- Chain: band-pass 380–2900 Hz → soft clip (low grit) → band-pass 300–3400 Hz → +3 dB at 1.9 kHz → level matched to
  the dry line, −1.5 dB. Grit is low on purpose: every word must be clear on a phone.
- Around each treated line: `radio_squelch_open_0x` 0.12 s before the first word, `radio_static_bed_01` at −22 dB
  under the words only, `radio_squelch_close_0x` on the last word. Rotate 01–03 so no two cards sound identical.
- The Hindi mix runs the same filter on the Hindi narrator at the same lines.
- `[ROOM: radio crackle]` at d04 is `radio_crackle_01` at −14 dB, in the gap after the line, not over it.

## 5. Room tone and silences

| Where | Lines · rows | What plays |
| --- | --- | --- |
| Air floor | whole film from c01 | `ep04_air_floor_04` at −30 dB, so a quiet is never dead. Only the gates reach digital zero |
| Cabin, before the bang | x01 · #27–28 | `cabin_jet_01` −8 dB + `cutlery_01` once, in the gap before x02. Music is already out |
| Hangar | n01–n13, n18–n20, n25–l04 · #42–50, #53–54, #58–66 | `roomtone_hangar_01` −14 dB. No rain, no wind: the night's weather is not established |
| Stores (first store) | n14–n17 · #51–52 | `roomtone_store_01` −12 dB. **No music.** In the HOLD 1.5 s after n16 it is the only sound |
| Second store | n22–n24b · #56–57b | `roomtone_store_01` −15 dB, `strip_light_01` −20 dB a touch brighter (nobody is there) |
| Stores, the close | e03–e06 · #112–113, and #104b | `strip_light_01` −16 dB + `roomtone_store_01` −14 dB. At #104b the hum alone, −24 dB, as a plant |
| Radar room | k09–k10 · #76 | `radar_room_01` −16 dB, replacing the wind for these two lines only (hard cuts) |

Silences (music and effects out; "wind only" during the flight):

| # | Where | Length | What is left |
| --- | --- | --- | --- |
| S1 | after c08, through c01–c03 · #9–13 | to p01 | air floor only; clicks (a) and (b) |
| S2 | title hold after p03 | 2 s | the last music note ringing; nothing new |
| S3 | BEAT before x07 · #31 | 1 s | wind only (no music from x01 to x12) |
| S4 | n14–n17, HOLD after n16 · #51–52 | 1.5 s | stores room tone only |
| S5 | n26 · #59b | the line | no music, no effect: the photo and the words |
| S6 | HOLD after l08 · #69 | 2 s | the one note dies in the first second; then air floor |
| S7 | HOLD after k16 · #80 | 2 s | wind, lowered |
| S8 | HOLD after k22, BEAT after k20x · #84b–85 | 1.5 + 1.5 s | wind; the music holds one note and adds nothing |
| S9 | BEAT before d07, HOLD after it · #89 | 2 + 2 s | thin wind only; then the cloth snaps on d08 |
| S10 | HOLD after d11 · #94 | 2 s+ | wind only; the first tyre sound bleeds in at the end |
| S11 | after d13, d14, HOLD after d15 · #95–96 | to a01 | the first quiet: air floor only |
| S12 | a14–a16 · #108–109 | the lines | no music (it ends on a13) |
| G1 | black before the Rewind, after e02 | 0.4 s | **gate: digital zero** |
| G4 | BEAT after e06 · #113 | 3 s | **gate: digital zero**, except click (f) at 1.2 s |

## 6. Cue list (what `cues.py` will encode)

Anchors use episode 04's form: `id@s` / `id@e` = start / end of that narration line, ± seconds; `#n` = the picture
row in the EDL, used when the EDL matches the narration. Gains are starting values on the −23 LUFS beds and −1 dBFS
one-shots.

### Cold open and promise (c05–p03, #1–16)
| Cue | Anchor | File | Level · notes |
| --- | --- | --- | --- |
| A01 wind preview | t=0 → c08@e (cut 5 ms) | `wind_cockpit_high_01` | −6 dB, +3 dB from #3; no fade out |
| R01 radio card c05 | c05@s−0.12 → c05@e | squelch open 01, static bed, squelch close 01 | bed −22 dB; c05 through `radio_filter.py` |
| K-a click (a) | c08@e+0.35 | `click_01` | 0 dB, in silence |
| F01 air floor | c08@e → end | `ep04_air_floor_04` | −30 dB |
| K-b click (b) | #12 hit, else c03 "of them"@e | `click_01` | −2 dB |
| MUS1 | p01@s−0.3 → p03@e+2.0 | score | "pulse, low"; ducks to nothing around click (c) |
| K-c click (c) | p03 [PAUSE] middle | `click_01` | −2 dB |
| ST01 title | p03 "This is the story"@s | `ep04_sub_hit_soft_01` | −8 dB; no riser, no whoosh |

### An ordinary Sunday and the bang (s01–x18, #17–41)
| Cue | Anchor | File | Level · notes |
| --- | --- | --- | --- |
| MUS2 | s01@s−0.5 → s12@e | score | "air"; out clean before x01 |
| A02 cabin | s12@e+0.2 → x02@s (cut) | `cabin_jet_01` | −8 dB; the cut is the bang |
| SX01 cutlery | x01@e+0.1 | `cutlery_01` | −10 dB; one ordinary sound before the bang |
| SX02 **the bang** | x02@s−0.25 (sync 0.05 s) | `bang_01` | **0 dB, the loudest sound of the film.** Not ducked. Narration x02 starts after it |
| SX03 rattle | SX02+0.12 | `trolley_rattle_01` | −8 dB |
| SX04 rush | SX02+0.15 | `decomp_rush_01` | −4 dB; 1.3 s (#30 repeats it at −8 dB on "just over one second") |
| A03 main wind | SX02+0.2 → x18 | `wind_cockpit_high_01` | −4 dB, duck −6; see §3 |
| A03b cold layer | c07@s−0.3 → x07@s | `wind_cold_thin_01` | −12 dB over the bed (#30b) |
| SX05 warning tone | x10 "switches off"@s (#34 hit) | `ap_tone_01` | −18 dB; one generic tone, not a BAC recording |
| MUS3 | x13@s−0.2 → x18@e | score | "tension"; under the wind, not over it |
| R02 Mayday card | x15 [PAUSE] | squelch open 02 + `wind_gust_tear_01` | the reply is only static: bed −16 dB for 1 s, then the gust tears it away (−6 dB). No voice |
| A03 out | x18 [PAUSE] → n01@s | (fade) | wind and MUS3 pulled down over the clock spinning back; gone by n01 |

### The night shift and the lens (n01–l08, #42–69)
| Cue | Anchor | File | Level · notes |
| --- | --- | --- | --- |
| A04 hangar | n01@s−0.5 → l04@e (out for A05, A06) | `roomtone_hangar_01` | −14 dB |
| MUS4 | n01@s → n13@e | score | "air, night" |
| SX06 tool | gap after n04 | `tool_metal_01` | −16 dB, far; one only |
| SX07 paper slide 1 | #50 hit (n13) | `paper_slide_01` | −14 dB |
| A05 stores | n14@s−0.3 → n17@e | `roomtone_store_01` | −12 dB; **no music n14–n17** |
| SX08 paper slide 2 | #51b hit (n16) | `paper_slide_01` | −14 dB |
| MUS5 | n18@s → l04@e, **tacet n27@s−0.5 → n28@e+0.8** | score | "pulse, low"; the hole is for clicks (d), (e) and S5 |
| SX09 drawer | n20@s+0.2 | `bolt_drawer_01` | −10 dB |
| SX10 van | n21@s → n21@e+1.0 (trim) | `van_drive_01` | −14 dB; inside the cab; synthetic sketch, see §11 |
| A06 second store | n22@s−0.2 → n24b@e | `roomtone_store_01` + `strip_light_01` | −15 / −20 dB |
| SX11 carousel | n22@s | `carousel_drawer_01` | −12 dB |
| SX12 fingers | n24 "rolls them"@s | `bolt_fingers_01` | −12 dB; the faintest sound in the film |
| SX13 paper slide 3 | #57b hit (n24b) | `paper_slide_02` | −11 dB: a touch louder than the first two |
| SX14 bolt turn | n27 "They turn"@s | `bolt_turn_01` | −12 dB |
| K-d click (d) | n27 "tighten"@e+0.05 | `click_01` | 0 dB |
| (S5) | n26 · #59b | nothing | no click here |
| SX15 thread | n28 "So they slip"@e+0.1 | `thread_ride_01` | −10 dB |
| K-e click (e) | SX15+1.25 | `click_double_wrong_01` | 0 dB |
| SX16 speedbrace | n29@s+0.3 | `speedbrace_01` | −14 dB |
| MUS6 | l05@s → l08@e+1.0 | score | "thin, one note" |
| SX17 bolt on cloth | l06 "laid out"@s (#67) | `bolt_cloth_01` | −10 dB |

### Holding on (u01–k23, #70–85)
| Cue | Anchor | File | Level · notes |
| --- | --- | --- | --- |
| (u01) | u01 | air floor only | no wind yet |
| A07 main wind | #71 cut (k01@s−0.4) → k23@e | `high` → `mid` over k02 | −4 dB, duck −6; a hard cut in |
| MUS7 | k03@s → d02@e | score | "tension, low" |
| A08 radar room | #76: k09@s → k10@e | `radar_room_01` | −16 dB; wind out for these lines. k09's quoted words through the filter, static bed −22 dB |
| R03 cards | k11, k12–k13 (chips), d02 | squelch + static bed | d02 through the filter |
| (drop) | k15@s−0.3 | MUS7 out; wind −4 dB more | "[ROOM: wind, lower]" |
| R04 card k16 | k16 | squelch open 03, bed, close 03 | k16 through the filter; then S7 |
| MUS8 | k18@s → k23@e | score | "sorrow, very low"; wind stays low under the Ogden quote cards (#84) |

### Southampton (k14–d15, #86–96)
| Cue | Anchor | File | Level · notes |
| --- | --- | --- | --- |
| A09 main wind | k14@s → SX22+6 | `mid` → `low` over k14–d01 | −5 dB falling to −9 dB by d11 ("wind thinning") |
| MUS9 | k14@s → d01@e | score | "pulse" |
| SX18 cloth snaps | d08 "kicking"@s, +0.45 | `cloth_snap_01`, `cloth_snap_02` | −8 dB; two, not a rhythm |
| MUS10 | d09@s → d12@e | score | "lift, held back" |
| SX19 gear | d03 "landing gear"@e (#90 hit) | `gear_clunks_01` | −12 dB; three soft clunks, generic |
| R05 card d04 | d04 | squelch, bed; then `radio_crackle_01` −14 dB in the HOLD | d04 through the filter |
| P1–P3 pulses | d05@s, d05b@s, d05c@s | `pulse_low_01` | −8 dB; one per call. **None on d11** |
| SX20 tyres | d13@s−0.6 (sync 0.30 s) | `tyres_touch_01` | −6 dB; bleeds in at the end of the wordless hold |
| SX21 reverse thrust | SX20+1.9 | `reverse_thrust_01` | −8 dB |
| A09 out | with SX21's tail | (fade 4 s) | **the wind stops here: the first quiet** |
| R06 card d15 | d15 quoted words | squelch, bed | through the filter; then S11 |

### Afterwards and the close (a01–z01, #97–115)
| Cue | Anchor | File | Level · notes |
| --- | --- | --- | --- |
| MUS11 | a01@s−0.5 → a13@e+0.5 | score | "air"; ends before a14 (#108–109 are silent) |
| A10 hum plant | #104b (a10b–a10c) | `strip_light_01` | −24 dB under the music |
| (drop) | e01@s | nothing | e01–e02 over air floor |
| G1, ST02 Rewind | e02@e+0.4 gate, then 3.0 s | `rewind_05` | −6 dB; the wind wound back, no click; its stop lands on the cut to #112 |
| A11 stores | #112 cut → e06@e | `roomtone_store_01` + `strip_light_01` | −14 / −16 dB |
| SX22 door | e03@s−0.8 | `hangar_door_01` | −20 dB, once, far |
| G4 + K-f click (f) | e06@e → +3.0 s; click at +1.2 s | `click_01` | everything else at digital zero |
| MUS12 coda | z01@s−0.5 → end | score | proposed, as episode 04's coda; very low under the end screen. Creator may strike it for a silent end screen |

## 7. Music (original, written in code; to do once the timeline exists)

Method as episode 04: `music/compose_score.py` reads the cue slots from `cue_sheet.csv`, writes MIDI and renders each
cue. Laptop render = the numpy sketch synth; final render on Spartan = FluidSynth + MuseScore General (MIT).

- **Key:** D minor. `pulse_low_01` is on D.
- **Idea: one note, said once.** A single A, struck and left. The film is about a warning given once, so the theme is
  a note that is not repeated when you expect it to be. The answer (A falling to D) is heard complete only twice: at
  p03 ("It was given. Once.") and at d09 (the kick, "lift, held back"). MUS6 is the bare A alone.
- **Instruments:** felt piano, low strings, a sub pad, a soft pulse (pizzicato + low thump at about 60 bpm). No
  drums, no risers, no braams, no choir.
- **Under the wind (MUS3, 7, 8, 9, 10):** keep the writing below 400 Hz or above 2 kHz, out of the wind's band and
  out of the voice's.

| Cue | Lines | Script cue | Character |
| --- | --- | --- | --- |
| MUS1 | p01–p03 + title hold | pulse, low | the pulse starts; the A and its answer once, at "It was given. Once." |
| MUS2 | s01–s12 | air | open fifths, slow; an ordinary morning; stops clean before x01 |
| MUS3 | x13–x18 | tension | low strings, a D/E♭ rub, the pulse faster; fades as the clock spins back |
| MUS4 | n01–n13 | air, night | sub pad and a few piano notes; cut at n14 |
| MUS5 | n18–l04, tacet n27–n28 | pulse, low | the pulse alone, patient; nothing melodic |
| MUS6 | l05–l08 | thin, one note | the A alone, each time a little quieter; dies in the HOLD |
| MUS7 | k03–d02 | tension, low | as MUS3, lower and slower |
| MUS8 | k18–k23 | sorrow, very low | strings, two voices, no pulse; holds one note through S8 |
| MUS9 | k14–d01 | pulse | the pulse returns with the runway drawing |
| MUS10 | d09–d12 | lift, held back | the answer complete, once; it does not resolve (they still have to land) |
| P1–P3 | d05, d05b, d05c | one low pulse per call | `pulse_low_01`, not the score |
| MUS11 | a01–a13 | air | MUS2's material, warmer; resolves at a04, thins from a08 |
| MUS12 | z01–end | (proposed coda) | the A and its answer, resolved, once |

**No music:** the cold open (c05–c03), x01–x12 (the bang and the empty seat), n14–n17, n27–n28, u01–k02, k15–k17,
d06–d08, d04–d15 (pulses only), a14–a16, e01–e06.

## 8. Mix (as episode 04's `mix.py`)

- Narration: HPF 60 → leveller → compressor → −16 LUFS → limiter. Radio lines get `radio_filter.py` after this chain.
- Beds duck −6 dB under words in the flight (they are the scene), −10 dB elsewhere; effects −6 dB; music −10 dB with
  the 20 dB voice guard.
- Master: −14 LUFS-I, true peak ≤ −1 dBTP. The bang is the peak of the film; nothing else may come within 3 dB of it.
- Run `voice_guard.py` (TARGET 6, MAXCUT 6) on the English **and** the Hindi mix. Check x02–x18 and k01–d13 by hand.
- Keep only the final mixes in `sound/bulk/mix/`; older ones go to `mix/old/`.

## 9. Left out on purpose

- **Controller chatter in the radar room (#76).** shots.md lists "controller chatter under (unintelligible)". Synthetic
  babble next to a real transcript could be heard as real traffic. The radar room gets its tone and the sweep only.
- Passenger screams, cabin panic, alarms, heartbeats, breathing: nothing in the report to rest them on, and they are
  decoration.
- Risers, whooshes on graphics, typewriter ticks on text, a boom on the title.
- Rain or wind at the hangar: the night's weather is not established.
- Any click outside the six.
- A siren or crowd after the landing: the first quiet is the point.

## 10. Files on disk (15 Dec 2026)

`sound/bulk/sfx_gen/`, 48 kHz stereo FLAC 16-bit, 58 MB, gitignored. Loops are −23 LUFS-I; one-shots peak at −1 dBFS.
Full list with descriptions and sync points: `sfx_manifest.csv`.

| Family | Files (seconds) |
| --- | --- |
| motif | `click_01` (0.22), `click_double_wrong_01` (0.42) |
| wind | `wind_cockpit_high_01`, `_mid_01`, `_low_01` (60 s loops), `wind_cold_thin_01` (14), `decomp_rush_01` (2.2), `wind_gust_tear_01` (1.4) |
| cabin | `cabin_jet_01` (40 s loop), `cutlery_01` (4.2), `bang_01` (1.6), `trolley_rattle_01` (2.6), `ap_tone_01` (0.9), `gear_clunks_01` (2.8), `cloth_snap_01/02` (0.5), `tyres_touch_01` (7.0), `reverse_thrust_01` (9.0) |
| hangar | `strip_light_01` (40 s loop), `roomtone_store_01` (40 s loop), `roomtone_hangar_01` (60 s loop), `tool_metal_01–03` (2.1), `bolt_drawer_01` (2.0), `carousel_drawer_01` (3.6), `bolt_fingers_01` (2.2), `speedbrace_01` (3.5), `bolt_turn_01` (1.3), `thread_ride_01` (1.5), `bolt_cloth_01` (0.5), `paper_slide_01/02` (0.5, 0.6), `van_drive_01` (12), `hangar_door_01` (8.5) |
| radio | `radio_static_bed_01` (30 s loop), `radio_squelch_open_01–03`, `radio_squelch_close_01–03` (0.3–0.4), `radio_crackle_01` (9.0), `radar_room_01` (16 s loop) |
| stings | `rewind_05` (3.0), `pulse_low_01` (4.0) |
| reuse | `ep04_air_floor_04` (60 s loop), `ep04_sub_hit_soft_01` (5.0) |

**How they were checked (a listening proxy, not listening).** For every file: duration, integrated loudness, peak,
energy in four bands, time of the peak, loop-seam step, left/right correlation, and a spectrogram for seven key files.
What that found and fixed: the first bang, gear clunks, strip light and pulse had almost all their energy below 120 Hz
and would have vanished on a phone (rebalanced into 200 Hz–4 kHz); several one-shots cancelled in mono (now dead
centre); loop seams are clean (step below 2.5× the normal sample step). **What it cannot tell:** whether the click
sounds like a torque screwdriver, whether the van, the tyres and the reverse thrust are believable, whether the wind
tires the ear over four minutes. Those need ears.

## 11. Still needed, and from whom

1. **Creator: listen to the 48 files**, above all `click_01`, `bang_01`, the three winds, `van_drive_01`,
   `tyres_touch_01`, `reverse_thrust_01`, `strip_light_01`. Mark keep / redo / replace with a recording.
2. **The click, recorded.** Best: the creator records one real torque-screwdriver (or small ratchet) click on a phone,
   close, in a quiet room; it replaces `click_01`. Otherwise approve a download from BigSoundBank (CC0), found by
   search on 15 Dec 2026, **not yet heard**: #794 "Small ratchet", #795 "Large ratchet", #1824 "Ratchet tensioner".
3. **Real recordings that would beat the synthesis**, all BigSoundBank CC0 candidates, not yet heard, need the
   creator's yes before download (episode 04's downloads were creator-approved): strip light: #2118–#2120 "Neon or
   transformer #1–3"; drawers: #792, #793 "Metal drawer #1/#2", #773 "Metal filing cabinet"; van: #512 "Van that
   passes slowly" (an outside pass; the plan wants the cab, so it may not fit).
4. **Not found in episode 04's libraries** (BigSoundBank search: "airliner", "bolt", "landing" gave nothing usable): a
   jet cabin interior, tyres on touchdown, reverse thrust, wind through an open frame at speed. These stay procedural
   unless the creator names another CC0 source.
5. **Narration timeline** (`voice/timeline_en_v*.csv`, from the Spartan narration job). It unblocks `narr05.py`,
   `cues.py`, the score and the mix.
6. **Creator decisions:** MUS12 (a quiet coda under the end screen, or a silent end screen); the radar-room chatter
   (left out, §9); the key and the one-note idea (§7) before the score is written.

## 12. Rerun

```
$PY = "E:\Arpan_yt_std\tools\third_party\voice_env\Scripts\python.exe"     # numpy, scipy, soundfile, pyloudnorm; CPU only
& $PY -I make_sfx.py                    # all families, about 80 s; `make_sfx.py motif hangar` for some
& $PY -I radio_filter.py in.wav out.wav [start end]
```
BULK is `$DA05_BULK`, else `/data/gpfs/projects/punim0406/da_render/ep05_sound` on Spartan, else `sound/bulk`.
