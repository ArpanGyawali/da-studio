# Ep04 pause review (4 Dec 2026)

**Rule (creator, 4 Dec):** a pause earns its place only if the picture is doing something during it. Every BEAT/HOLD in
`voice/lines.csv` (with `EP04_EDITS.md` applied) was checked against what `shots.md` puts on screen at that moment.
Full table, with the visual and the reason for every pause: `voice_tests/ep04/pauses.csv` in the desktop kit (copy
below).

## Global changes

| Setting (`episode.yaml` → `narration.gaps`) | Now | Proposed | Why |
| --- | --- | --- | --- |
| default gap between lines | 0.7 s | **0.6 s** | creator's passage test (X2): 0.7 + each take's own silence felt slow |
| HOLD_pad (HOLD n = n + pad) | 1.0 s | **0.6 s** | same pad as BEAT; HOLD 5 was really 6 s |
| trim every take | – | **lead/tail silence trimmed, inner pauses capped at 0.35 s** (`clean_lines.py --max-pause 0.35`) | VoxCPM2 leaves up to 0.6 s at each end and sometimes 0.5–0.8 s mid-line |

## Pauses kept (the picture carries them)

c05 (hard cut to black) · s10 (push to the hoatzin's eye) · r02/r03 (boat freezes and drains to grey) · d07 (first
light) · d15 HOLD 2 (TRICKLE, music out) · t07 HOLD 2 (plane leaves the gap) · **h02 HOLD 3** (foot stops, ripples, bird
call) · h07 (dashed line hesitates) · h08 HOLD 3 (THICKET) · **h09 HOLD 3** (the river reveal) · b06 (arrive on the fuel
can) · **w04 HOLD 3** (men emerge from the rain) · w12 (firelight) · w13 (waterline stops at FOUND) · a03 (reading time)
· a11 (the "5 min" ring) · **a15 HOLD 3** (no music) · e05/e06 (comment card) · **m01 HOLD 5** (remembrance) · z05.

The Veo prompts (`flow/prompts.md`) now say what moves during each of these holds.

## Pauses shortened (the picture is a still, a card, or one stock shot)

| Line | Now | Proposed | On screen | Fix besides the shorter pause |
| --- | --- | --- | --- | --- |
| f05 | HOLD 4 | HOLD 3 | black → defocused forest floor, sound first | – |
| f12 | HOLD 4 (edit 5) | HOLD 3 | quote card, chapter end | slow push; card fades out |
| l07 | HOLD 3 (edit 5) | HOLD 2 | three-line diagram | **animate the arrow travelling downstream** |
| t10b | BEAT 1.5 | BEAT 1 | king vulture still | slow push |
| t11 | HOLD 4 | HOLD 3 | empty forest, white sky (stock) | slow tilt or light change |
| t15 | HOLD 4 (edit 5) | HOLD 3 | quote over empty sky, fade to black | **G3 map beat**: her marker alone on the creek (GRAPHICS_PROPOSAL.md) |
| h12 | HOLD 4 (edit 3) | HOLD 2 | "First air search: called off" card | **G3 map beat**: the search area fades out while she is on the river |
| b02 | BEAT 1.5 | BEAT 1 | BOAT_BANK, focus starts to pull | (creator's X2 note) |
| b03 | HOLD 1.5 | BEAT 1 | BOAT_BANK pulls sharp | |
| b08 | HOLD 3 | HOLD 2 | Pachitea still → BOAT_BANK | cut to the boat clip early in the hold |
| b10 | HOLD 2 + HOLD 3 | HOLD 3 | BOAT_BANK push → rain macro | two holds back to back made ~7 s |
| b17 | HOLD 5 | HOLD 3 | rain off the thatch (stock), no music | MEN_ARRIVE follows sooner |
| w06b | BEAT 1.5 | BEAT 1 | quote card over river | |
| w14b | HOLD 2 | HOLD 1.5 | Yuyapichis still | slow push; u01 follows (edit 3) |
| a02 / a02b | BEAT 2 / 1.5 | BEAT 1.5 / 1 | one stock shot for both | |
| a16 / a17 | BEAT 2 / 2 | BEAT 1.5 / 1.5 | dark map; hermit still | |
| a17b | HOLD 5 | HOLD 3 | hermit still, silence | slow push |
| p03 | (p04 HOLD 4 deleted by edit 2) | HOLD 2 | the title card | new: the title needs its own short hold |

**Effect:** planned pauses 145 s → 120 s, default gaps −16 s, plus the trimmed take silences: the narration runs
roughly 40–50 s shorter with nothing cut from the script. The edits 3 and 5 holds above replace the values those edits
proposed.

## Not changed

The script's words. These are timing changes only; they go into the `after` column of `voice/recording_copy.md`
(or `script.md`'s BEAT/HOLD marks) once the creator approves them.
