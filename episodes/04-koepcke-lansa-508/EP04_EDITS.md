# Ep04 edits (from the ep01–03 audit, 4 Dec 2026)

> **Applied 6 Dec 2026** (creator-approved): 1–9; the holds in edits 3 and 5 use PAUSE_REVIEW.md’s values; edit 10 replaced by the VoxCPM2 voice (episode.yaml). Kept as a record.

Find/replace edits for `episodes/04-koepcke-lansa-508/`. Each **Find** block is copied exactly from the repo file as of v5 (26–27 Nov), so a plain search finds it. Apply them in order. Every edit is a proposal: the creator approves each one, as with every wording change. Skip any edit you don't want; none depends on another unless it says so.

Why: see `channel_audit_and_ep04_plan.md` (desktop folder) or `docs/` once copied.

**After applying:** regenerate `voice/recording_copy.md` from `script.md` (it's the file the TTS reads), re-time the minute map from the new narration, and bump the status line to v6.

| # | File | What | Time change |
|---|---|---|---|
| 1 | script.md | "Only one of 92" moves into the first 10 s | 0 s |
| 2 | script.md | Drop p04 (the repeated "you will choose" promise) | −3 s |
| 3 | script.md | Move the mid-video subscribe from before the boat (9:01) to after the main payoff (~12:09) | 0 s |
| 4 | script.md | Shorter ending: cut z01, z03, z04 (→ a Short); teaser goes on the end screen, not narrated | −25 s |
| 5 | script.md | Chapter turns become 3–4 s music-only breathers | +8 s |
| 6 | script.md | Titles and thumbnails replaced with the test set | — |
| 7 | shots.md | Boat clips stop being thumbnail frames; z04 shot removed | — |
| 8 | shots.md | Seat-row clip prompt: clearly empty from every angle | — |
| 9 | shots.md | (Optional) "Reconstruction" label once per AI run | — |
| 10 | episode.yaml | Voice pilot before the full recording (no setting changed yet) | — |

---

## Edit 1 · script.md · the cost in the first 10 seconds

The cold open makes you curious but doesn't say what's at stake until p01 (0:31). "The only one of 92 who will come home" is the biggest number in the story; it belongs inside the first 15 s. p01 keeps her name.

**Find:**
```
> **c02** `0:05` She is seventeen, still belted to her row of seats. (S1, S5)
```
**Replace with:**
```
> **c02** `0:05` She is seventeen, still belted to her row of seats. Of the ninety-two people on board, she is the only one who will come home. (S1, S5, S20) <!-- v6: stakes moved up from p01 (audit 4 Dec) -->
```

**Find:**
```
> **p01** `0:31` Her name is Juliane Koepcke. Of the ninety-two people on board, she is the only one who will come home. (S20)
```
**Replace with:**
```
> **p01** `0:31` Her name is Juliane Koepcke. <!-- v6: the 92 moved to c02 -->
```

Note: the cold open grows by ~4 s and p01 shrinks by the same, so the title card lands where it did. If the cold open feels long, cut c03 (the graduation ball returns at s12).

## Edit 2 · script.md · drop p04

ep01, ep02 and ep03 all end their promise with a "you will stand where… and decide" line; p04 is the fourth version. p03 already ends on a choice.

**Find:**
```
> **p04** `0:50` Before the end, you will choose with her. <!-- v4: delivery tags only -->
```
**Replace with:** (nothing: delete the line)

## Edit 3 · script.md · move the mid-video subscribe

u01 sits at 9:01, between the river payoff and the boat reveal at 9:10. The boat is the payoff the flash-forward promised at 1:49, so it's the likeliest point viewers are waiting for; in the competitor study, interruptions placed right before a peak were followed by skipping. After w14b ("Nobody could plan that") the main question is answered and the aftermath hasn't started: a natural rest. (Alternative: delete u01 entirely for this one episode and compare the subscribers-per-view against ep01–03.)

**Find:**
```
[HOLD 2: empty sky over the river] [Natural chapter pause]

### Mid-video subscribe (right after the river payoff h09–h10 and the chapter end, between scenes)
<!-- CREATOR APPROVES WORDING: mid-video subscribe (wording unchanged from v1; position as v2). Creator decision §D-2 (26 Nov):
one ask straight after a big payoff, not in the first 3 min, never inside a tense scene. -->
> **u01** `9:01` Every episode, this channel follows one real decision, from the inside. If that is the kind of story you want, subscribe. (SubscribeTag card rides these words)
[PAUSE]
```
**Replace with:**
```
[HOLD 4: empty sky over the river, music only] [Natural chapter pause]
```
(This also makes the h12 chapter turn a 4 s breather; see edit 5.)

**Find:**
```
> **w14b** `12:09` Their lessons brought her to the river. But the men coming back? Nobody could plan that. (S6, S2) <!-- v4 -->
[HOLD 2]
```
**Replace with:**
```
> **w14b** `12:09` Their lessons brought her to the river. But the men coming back? Nobody could plan that. (S6, S2) <!-- v4 -->
[HOLD 2]

### Mid-video subscribe (v6: moved from 9:01, after the main loop is paid and before the aftermath; audit 4 Dec)
<!-- CREATOR APPROVES WORDING: mid-video subscribe (wording unchanged). Still follows §D-2: straight after a big payoff
(w14–w14b), not in the first 3 min, not inside a tense scene. No longer sits in front of the boat reveal. -->
> **u01** `12:12` Every episode, this channel follows one real decision, from the inside. If that is the kind of story you want, subscribe. (SubscribeTag card rides these words)
[PAUSE]
```

**Find** (production notes):
```
- **Subscribe placement:** mid-video u01 after h12 (as v2). Closing n01 after the question and comment card, before the memorial (playbook §2).
```
**Replace with:**
```
- **Subscribe placement (v6):** mid-video u01 after w14b (~12:12), moved off the boat reveal. Closing ask on the end screen only (edit 4); no narrated n01.
```

## Edit 4 · script.md · a shorter ending

After the question (e06) there are currently four moves: comment card → memorial → four-line coda → narrated teaser + subscribe. Viewers leave at each one. Keep the two that carry weight: the memorial and her last line (z05), over the fading trickle. z01, z03 and z04 are good material for a Short ("She went back to the forest that saved her"). The teaser and the subscribe go on the end screen as text, so they don't need a voice.

**Find:**
```
> **z01** `15:27` For years after the crash, she stayed away from Peru. Then she came back. (S7)
```
**Replace with:**
```
<!-- v6: z01 cut (→ Short, with z03 and z04). Audit 4 Dec: fewer moves after the question. -->
```

**Find:**
```
> **z03** `15:38` It protects more than 2,400 hectares of the forest that kept her alive. (S23)
<!-- CREATOR APPROVES WORDING: z04 narrowed (v5): her own account, Panguana area only, not the whole Amazon -->
> **z04** `15:44` Around Panguana, she has said, small streams like the ones that led her out are drying up. The forest can no longer hold the water. (S16) <!-- factcheck fix, creator accepted 27 Nov -->
[WATER LINE returns for the last time: a thin trickle on the map, fading]
```
**Replace with:**
```
<!-- v6: z03 and z04 cut (→ Short). The water line's last return moves to z05. -->
[WATER LINE returns for the last time: a thin trickle on the map, fading]
```

**Find:**
```
> **n01** `15:58` Next time: another flight, and [HOOK SLOT: ep05, ≤10 words; default "a decision nobody could have predicted"]. Subscribe, so you are there for it. <!-- v5 -->
[Picture: 3–4 s quick visual preview of ep05; subtle SubscribeTag animation] → end screen (20 s, on top of the runtime)
```
**Replace with:**
```
<!-- v6: n01 is no longer narrated (audit 4 Dec). Its words move to the end screen as text: -->
[END SCREEN (20 s): z05's trickle sound fades under it. Text: "NEXT: [ep05, ≤6 words]" on the video element; subscribe button element. No narration.]
```

**Find** (cut order in production notes):
```
- **If the narration runs long, cut in this order:** a02b, d03, w06b, z01 (s03, t03, u02, t05b already cut in v3 to hold the length). Keep h10 and b09–b10.
```
**Replace with:**
```
- **If the narration runs long, cut in this order:** a02b, d03, w06b (s03, t03, u02, t05b cut in v3; z01, z03, z04, p04, n01 cut in v6). Keep h10 and b09–b10.
```

Note: after this edit the coda is z02 → z05. If the creator wants one more line there, keep z03 (the hectares). It's the most concrete of the three.

## Edit 5 · script.md · chapter turns as breathers

In the study, the replay peaks for Fatally Curious and Jeven landed on 3–5 s music-only pauses at chapter turns. ep03 started doing this, and it measured best of your three. ep04's chapter ends are mostly `[HOLD 1.5–2]`. Four of them become 3–4 s. (h12 is already done in edit 3. b17 `[HOLD 5]` and a15 `[HOLD 3]` already work.)

**Find:**
```
[On-screen punchline: "The plane had left me" · Juliane, 2021] [HOLD 2]
```
**Replace with:**
```
[On-screen punchline: "The plane had left me" · Juliane, 2021] [HOLD 4: music only; the punchline fades at 2 s, then forest]
```

**Find:**
```
> **l07** `5:58` Juliane did not have to invent a plan, hurt and half-blind. Her father had given her one, years before. It could not keep her safe. But it gave her a direction. (S6, S7, R3)
[HOLD 1.5]
```
**Replace with:**
```
> **l07** `5:58` Juliane did not have to invent a plan, hurt and half-blind. Her father had given her one, years before. It could not keep her safe. But it gave her a direction. (S6, S7, R3)
[HOLD 3: music only]
```

**Find:**
```
> **t15** `7:30` She understood that, to the world, she was already dead. (S30) <!-- v4: delivery tags only -->
[HOLD 2] [Natural chapter pause (no ad); ads can be added later here]
```
**Replace with:**
```
> **t15** `7:30` She understood that, to the world, she was already dead. (S30) <!-- v4: delivery tags only -->
[HOLD 4: music only] [Natural chapter pause (no ad); ads can be added later here]
```

## Edit 6 · script.md · titles and thumbnails

The 29 Nov thumbnail rule is: a real photo only, 0–3 words. The AI boat breaks it, and "NOT HER BOAT" can't be understood before watching. The titles avoided "fell 10,000 ft", but that's what people search for; it works once it's paired with what's new (what came after the fall) and her name.

**Before upload, check the day count** against `sources.md`: S2 puts the boat on her tenth day and S7 on the eleventh, and she was found the day after. Use the number the sources support for "alone" (or drop the number: title A has none).

**Find:** the whole block from
```
## Titles (3) (under 60 characters; avoid the saturated "fell 10,000 ft / two miles / girl who fell from the sky")
```
down to and including
```
Never: any 1971–72 photo of her (child rule; wire images), the LANSA Electra GFDL photo (M15), Herzog film frames.
```
**Replace with:**
```
## Titles (v6, audit 4 Dec: search words + what is new; her name in the title or the first description line)
1. **She Fell 3 km Into the Amazon. The Hard Part Came Next** (54) — the fall is the search hook; the promise is the
   walk, which is what the film is about. **Recommended.**
2. **[N] Days Alone After Falling From a Plane: The Juliane Koepcke Story** (≤62; N from sources.md) — name search.
3. Kept for later or a Short: "She Survived the Fall. Then She Refused the Boat." (v5's title 1; works once viewers know her.)
First line of the description, for search: "LANSA 508 · Juliane Koepcke". (Not the Hindi audio line: ep01's
description opened with it and its search snippet was wasted.) Category: Entertainment (ep03 was set to Film & Animation by mistake).

## Thumbnails (v6, for YouTube Test & Compare; 0–3 words; no photo of her at 17; no wreck; nothing that reads as a body)
1. **The river from above.** A free-licence aerial photo of a brown Amazon river through unbroken forest; one yellow
   arrow at a bend. Text: **"[N] DAYS ALONE"** (or "ALONE" if N is unsettled). Real photo, no AI label needed.
   **Recommended.**
2. **3 KM DOWN.** A simple cutaway of a three-seat row high over the canopy (graphic, not a photo of the event).
   Text: **"3 KM DOWN"**. Needs the playbook's thumbnail rules to allow a diagram; if not, use 3.
3. **The water line.** The 1951 US Army topo sheet (M3/M4, public domain), dark grade; one blue line thickening from a
   tiny "x" to a big river. Text: "FOLLOW THE WATER" or none. No AI label (map).
Never: any 1971–72 photo of her (child rule; wire images), the LANSA Electra GFDL photo (M15), Herzog film frames, an AI frame.
```

## Edit 7 · shots.md · boat clips are no longer thumbnail frames; z04 shot removed

**Find:**
```
Generate a version that starts out of focus and pulls focus (#77b). Thumbnail 1 frame | #77b/#80b, #102 |
```
**Replace with:**
```
Generate a version that starts out of focus and pulls focus (#77b). | #77b/#80b, #102 |
```

**Find:**
```
| AI_BOAT_CLOSE | F6 | Close: the wet wooden stern of a long river boat and an old outboard motor, fast brown water just behind, forest edge soft; rain; deserted. Thumbnail 2 frame | #20, #102b |
```
**Replace with:**
```
| AI_BOAT_CLOSE | F6 | Close: the wet wooden stern of a long river boat and an old outboard motor, fast brown water just behind, forest edge soft; rain; deserted. | #20, #102b |
```

**Find:**
```
Close on the motor and the wet stern (the thumbnail-2 frame), frozen; then the comment card
```
**Replace with:**
```
Close on the motor and the wet stern, frozen; then the comment card
```

**Find:**
```
| 109 | 15:44 | z04 streams drying | R | F2 returns: the trickle, thinner; WATERLINE returns as a fading trickle | AI_TRICKLE (2/2) | Reconstruction |
```
**Replace with:**
```
| 109 | 15:44 | z05 "I survived because I knew it" (v6: z04 cut; this shot now runs under z05) | R | F2 returns: the trickle, thinner; WATERLINE returns as a fading trickle | AI_TRICKLE (2/2) | Reconstruction |
```
(If z05 already has its own row, delete the old #109 row instead and add AI_TRICKLE (2/2) to z05's row.)

## Edit 8 · shots.md · the seat row must read as empty from the first frame

f07 says she woke "upside down beneath the triple seat". Over a seat row lying upside down in the undergrowth, a viewer may imagine someone under it. The prompt already says "empty"; this makes sure Veo shows the space under and around the seats.

**Find:**
```
| AI_SEAT_ROW_FOREST | F1 | A deserted row of three old airliner seats lying upside down in dense rainforest undergrowth under hanging lianas, rain, green-black light; the only object is the empty seat row | #37, #47 |
```
**Replace with:**
```
| AI_SEAT_ROW_FOREST | F1 | A deserted row of three old airliner seats lying upside down in dense rainforest undergrowth under hanging lianas, rain, green-black light; the only object is the empty seat row. Camera low enough to see clearly under and around the seats: open ground and leaves beneath, seat belts hanging open and loose, no clothing, no shapes, nothing beneath or beside the row. Reject any take where a dark shape under the seats could be read as a person | #37, #47 |
```

## Edit 9 (optional, creator's call) · shots.md · label once per AI run

The label is right; repeating it on every cut of a run of AI clips turns it into wallpaper and covers part of the frame each time. The YouTube "altered or synthetic content" box (already ticked) is what covers the policy side. This edit keeps the label on screen whenever AI starts after real media or graphics.

**Find:**
```
| Reconstruction | **R** | Veo clips (AI_*) | "Reconstruction" label on every placement.
```
**Replace with:**
```
| Reconstruction | **R** | Veo clips (AI_*) | "Reconstruction" label on the first AI shot of every run (any AI shot that follows a non-AI shot), held ≥3 s; also on any AI shot that could be mistaken for a real photo of the event (the wreck reveal #96).
```

**Find:**
```
Kept: "Reconstruction" on every AI
  placement, disputed-fact tags, attributions, one research label for the one lens.
```
**Replace with:**
```
Kept: "Reconstruction" on the first AI
  shot of every run (edit 9, 4 Dec), disputed-fact tags, attributions, one research label for the one lens.
```

## Edit 10 · episode.yaml · voice pilot before the full recording

ep01–03 measured about 2.8 semitones of pitch movement, the flattest of every channel in the study (expressive narrators: 3.6–3.9). ep04 already uses exaggeration 0.66 and cfg 0.25, which is the expressive end, so the flatness most likely comes from the reference voice (Kokoro am_onyx), and partly from tempo 0.92 slowing the read down. **No setting changes yet.** Run a pilot first:

1. Render c01–c08 (the cold open) four ways, same seed:
   - A: as now (am_onyx ref, exaggeration 0.66, cfg 0.25, tempo 0.92);
   - B: as now, but exaggeration 0.85;
   - C: a different synthetic reference: render the same Kokoro ref sentence with 2–3 other Kokoro male voices (for example am_michael, am_fenrir, bm_george), and also try Chatterbox's built-in voice with no ref; keep exaggeration 0.66;
   - D: the best C with exaggeration 0.85.
   - Also render A with tempo 1.0.
   Still no real person's voice cloned (CLAUDE.md).
2. Measure them all with `scripts/voice_spread.py`, together with an ep03 narration file as the calibration:
   ```
   python scripts/voice_spread.py episodes/03-*/voice/full/*.mp3 pilot/A.wav pilot/B.wav pilot/C1.wav ...
   ```
   Aim for pitch spread ≥3.3 st. Then pick by ear: more movement only counts if it still sounds calm and natural (no sing-song, no odd stresses).
3. Put the winner's values into `narration.voice` in episode.yaml, and note the result in `docs/production_playbook.md` so ep05 starts from it.

The Hindi dub (hm_psi, exaggeration 0.55) can get the same pilot later; not measured yet.

### If no Chatterbox version reaches the target: try another model (creator said 4 Dec that changing the voice or the model is fine)

Add one or two open models to the same pilot (same lines, measured the same way). The channel is monetised, so the **model weights** must allow commercial use, not only the code. Check the licence on each model card before using it; licences change.

| Model | Why try it | Licence (as I last knew it: verify) | Notes |
|---|---|---|---|
| **Zonos v0.1** (Zyphra) | Built-in controls for emotion, pitch variation and speaking rate: the exact problem we measured | Apache-2.0 | English strongest; runs on one A100; voice from a short synthetic reference, as now |
| **CosyVoice 2** (FunAudioLLM) | Natural phrasing; takes instructions such as "calm, serious" | Apache-2.0 | English and Chinese; no Hindi, so keep Chatterbox Multilingual for the dub |
| **Orpheus TTS** (Canopy Labs) | Very human rhythm; built-in voices, so no reference voice needed | Apache-2.0 code; weights built on Llama 3.2 (Llama licence: commercial use allowed for a channel this size) | Emotion tags such as `<sigh>`: keep them out of the narration |
| Chatterbox (current) | Already in the pipeline; easiest to keep | MIT | Upstream retired Aug 2026: no more fixes, so a move is worth planning anyway |

**Don't use for this channel** (non-commercial weights): F5-TTS (CC-BY-NC), Coqui XTTS-v2 (Coqui Public Model License), Fish Speech / OpenAudio (CC-BY-NC-SA). Never clone a real person's voice, whatever the model.

Whichever model wins, keep the pipeline parts that work: each line generated separately, silences placed in the edit, the respell list, the whisper word check.
