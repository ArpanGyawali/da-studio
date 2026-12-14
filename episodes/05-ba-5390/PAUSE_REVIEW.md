# Ep05 pause review (15 Dec 2026)

**Rule (creator, 4 Dec):** a pause earns its place only if the picture is doing something during it. Every PAUSE, BEAT
and HOLD in `script.md` v4 was checked against the row `shots.md` puts on screen at that moment (the `[P→m]` notes
there say what moves). Full table with the picture and the reason for every pause: `pauses.csv` (column `proposed`
is what the narration track uses; `where` = `inside` a line or `after` it).

## Settings (same as ep04)

| Setting | Value |
| --- | --- |
| default gap between lines | 0.6 s |
| BEAT n / HOLD n | n + 0.6 s |
| PAUSE | 1.6 s |
| every take | lead and tail silence trimmed; pauses inside a take capped at 0.35 s |

**New on ep05:** a line with a pause written inside it (c08, p03, x15, x18, d11) is recorded in two parts and joined
with the planned silence, so the pause is exact instead of whatever the voice model gives. The timeline still has one
row per line id; the parts are in `voice/timeline_en_v1.parts.csv`.

## Pauses kept (the picture carries them)

c08 inside (the knuckles tighten) · c07 (harness straps whip over the empty seat) · x15 inside (London's reply blows
off the card) · x18 inside (the clock spins back 27 hours) · n10 (the figure walks to the aircraft) · **n16 HOLD 1.5**
(the right bolt slides in; no music) · n24 (the third bolt arrives) · n30 (the thin head sinks) · l08 HOLD 2 (the
clock runs to take-off) · k05 (the slide along the ruler) · **k16 HOLD 2** (highlight sweep on the real transcript) ·
k20x / k22f BEAT 1.5 (the icon flies on) · k14 HOLD 1.5 ("That is acceptable." is read, the icon rolls down the short
runway) · **d06 BEAT 2 and d07 HOLD 2** (stillness, then the kick) · d04 HOLD 1.5 (the first range ring closes) ·
d11 inside and **d11 HOLD 2** (the runway grows; no words) · **e06 BEAT 3** (the hand closes; one click).

## Pauses shortened (a card or a still with little movement)

| Line | Script | Proposed | On screen | Why |
| --- | --- | --- | --- | --- |
| p03 inside | PAUSE (1.6 s) | BEAT 0.6 (1.2 s) | title card; the redacted bar slides up in 0.6 s | a card: the slide covers 0.6 s only |
| p03 after | HOLD 2 | HOLD 1.5 | slow push into the bar | a card with only a push, straight after another pause |
| k22 after | HOLD 1.5 | HOLD 1 | "what they believed / what they did" card, already built | a built card does not move. Keep 1.5 only if the cut back to the ankles (k20x) starts inside the hold |
| d15 after | HOLD 2.5 | HOLD 2 | stopped aircraft, heat haze, HUD fading | only the haze moves; the chapter card follows |

## Pauses added (the shot plan needs room the script did not mark)

| Line | Proposed | On screen | Why |
| --- | --- | --- | --- |
| c08 after | BEAT 0.5 | hard cut, 0.5 s black, the first torque click | shots.md #8 puts the black and the click here |
| x01 after | BEAT 0.4 | the bang sting, white mist | the bang must land in silence before "A bang." |
| x18 after | BEAT 1 | hangar fades up, chapter card, music in | mid-roll point and chapter turn |
| n15 after | HOLD 1 | the bar burns away to "They're 8Ds in that windscreen" | the sentence is on screen only, never spoken: the viewer has to read it before "He is right." |
| k17 after | BEAT 0.6 | "12 MIN" arc, then the report page | mid-roll point |
| d05, d05b | BEAT 1 each | range ring locks, one music pulse per call | at the default gap "Seven miles. Five. Four." runs together in 3 s; shots.md gives each call 2.5 s |
| d05c | BEAT 1.2 | 4 NM ring, then the runway through the frame | as above |
| a16 after | BEAT 0.6 | report page slides off; music drops; chapter card | music out before the close |
| e02 after | HOLD 2.5 | the Rewind: 3 s of key shots backwards | no words under the Rewind; without the gap e03 starts over it |

**Effect:** planned silence rises by about 9 s net (−2.4 s shortened, +11.5 s added), almost all of it at the approach
calls and the Rewind, where the shot plan already assumed it.

## For the picture and sound sessions

- `shots.md` rows 83–84 still show k19–k22 in the v3 order. In v4 the order is k19 → k20 → k21 → k22 → [hold] → k20x
  ("They keep holding.") → [beat] → k23. k20x wants the ankles shot (the hands re-grip) and the hold after k22 wants the
  cut back to it.
- Times in `shots.md` are estimates: re-time every row from `voice/timeline_en_v1.csv`.
- Two narration tracks exist: v4 (Ogden's recollection; **the one to use**, S15 verified 15 Dec 2026) and a spare
  with the fallback for k20–k22 and a11. They differ only between k19
  and k23; everything before k20 has identical times.

- z01 ("Subscribe, so you're there for the next decision.") is the last line of both tracks, after the 3.6 s of
  silence that follows the question (e06 BEAT 3). It is a separate take, so it can be moved or dropped in the edit.

## Not changed

The script's words. These are timing changes only. If the creator rejects one, change the `proposed` cell in
`pauses.csv` and re-run `voice/assemble_ep05.py` (seconds, no GPU).
