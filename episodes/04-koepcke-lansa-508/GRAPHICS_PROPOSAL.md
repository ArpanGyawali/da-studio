# Ep04 graphics proposal (4 Dec 2026, for the creator's approval)

**Brief (creator):** interesting and important only; nothing that makes the viewer work to understand it; add
animation wherever it makes the video better. Rule used (from the competitor watch-study): **animate information**
(where, how high, how far, how many), **reconstruct atmosphere** with AI, **show people** only through real photos.
Four new graphics, each with one idea, at most three labels, readable in under 3 seconds. Each *replaces* a weaker
planned shot (a static card or a generic texture), so the episode gets no extra graphics on top of `shots.md`.

Considered and dropped: a 3D terrain fly-in (the planned relief fly-in at #8 already does this job), a split
"two lessons" diagram (the water-line mini-map at #71 already shows the line leaving the water), and a day-by-day
timeline strip (`shots.md` rules out a day counter; it adds reading without adding understanding).

## G1 · Altitude drop (the fall)

| | |
| --- | --- |
| **Where** | #34, 3:12, f02 "Juliane is falling, still in her row of three seats." (replaces the tag "about 3 km up · estimates vary"; the CANOPY_FALL clip stays underneath) |
| **What the viewer sees** | A thin vertical altitude scale on the right edge, over the falling clip. One marker drops fast from **~3,000 m** toward a green line labelled **CANOPY**, then the frame cuts to white as planned |
| **Words on screen** | `~3,000 m` · `CANOPY` · small: `estimates vary` |
| **Why** | The single most important number of the fall, shown instead of told; it is also the channel's signature idea (altitude) and ep04 has no altitude graphic |
| **Length** | ~4 s (the placement's length) |
| **Look** | Brand palette: ice-white line and text, amber marker, green canopy line; no ticks besides the two labels; no numbers counting down (the scale moves, the numbers don't) |
| **Honesty** | The height is an estimate (sources differ: about 3 km in most accounts), hence "~" and "estimates vary"; the marker never claims a speed or a time |
| **Build** | Remotion overlay `Ep04-AltitudeDrop`, about 1 hour |

## G2 · Why the planes could not see her (canopy cross-section)

| | |
| --- | --- |
| **Where** | #49, 4:46, d08–d11 "Now she has to choose… Stay with the wreck… Or follow the water… From the air, this forest is a roof." (replaces the planned top-down canopy texture with a plane icon) |
| **What the viewer sees** | A simple side view, like a slice of the forest. On "Stay with the wreck": a small grey seat-row shape appears on the forest floor. On "Or follow the water": a thin blue line runs away along the floor. On "this forest is a roof": a search plane crosses the sky at the top, the canopy layer darkens and closes over everything below, and a dotted "view" line from the plane stops at the treetops |
| **Words on screen** | `SEARCH PLANE` · `CANOPY` · `WRECK` (three labels, each only when its thing appears) |
| **Why** | It is the reason her decision matters: staying near the wreck feels safe, but nobody above can see it. The narration says it once; the picture makes it obvious. It also sets up t08 ("We could see nothing") and a09 |
| **Length** | the ~20 s placement; three builds, one per narration beat, so something changes every 5–7 s |
| **Look** | Flat silhouette layers on navy (brand palette): dark green canopy, a lighter understorey, the brown floor; the seat row is a plain grey block, never wreck detail; no figure anywhere |
| **Honesty** | Not to scale (small "not to scale" tag); the canopy is generic rainforest, not a survey of the site |
| **Build** | Remotion `Ep04-CanopySection`, about 2 hours |

## G3 · "Where she is now" map beat at two chapter turns

| | |
| --- | --- |
| **Where** | (a) #66, 7:23, the t15 HOLD after "to the world, she was already dead" (replaces the slow fade over empty sky). (b) #76, 8:54, h12 "the first air search is called off" + HOLD (replaces the static text card "First air search: called off") |
| **What the viewer sees** | The same route map the viewer already knows (1951 sheet, dark grade). (a) Her small amber marker sits on the thin creek, far from everything; the soft "crash area (approx.)" zone behind her; nothing else moves. (b) Her marker now on the river; a pale shaded "search area" over the crash zone fades out as the line is spoken |
| **Words on screen** | (a) none besides the existing place labels. (b) `SEARCH AREA` (fades with the zone) |
| **Why** | The watch-study's strongest pattern: one recurring map that returns at chapter turns tells the viewer where they are in the story. It also gives the two chapter-end holds something to watch (pause review: both were static) and makes "called off" visible: the search disappears while she is still out there |
| **Length** | the holds: about 4 s each |
| **Look** | The existing RG_MAP_TREK; no new style. Marker position always "approximate", as the map already says |
| **Build** | Two states of the existing map component, about 1 hour |

## G4 · "1 of 92" (cold open)

| | |
| --- | --- |
| **Where** | #1, c02 "Of the ninety-two people on board, she is the only one who will come home." (EP04_EDITS edit 1 moved this sentence into c02), over the CANOPY_FALL clip |
| **What the viewer sees** | Centred, small, appearing word by word with the voice: `92 ON BOARD` in ice-white, then `1 CAME HOME`, with **1** in amber. Holds for 1.5 s and fades before c03 |
| **Words on screen** | `92 ON BOARD` · `1 CAME HOME` |
| **Why** | It's the hook of the whole video in four words, and the number the viewer will remember; kinetic text with one coloured word is how the strongest small survival channel lands its key facts. It pairs with the remembrance card later ("91 people") |
| **Length** | ~4 s |
| **Look** | Display font from the brand theme; no box, soft shadow only; never covers the "Reconstruction" label |
| **Build** | Remotion `Ep04-OneOf92`, about 30 minutes |

## Simplicity check for the graphics already planned

These are in `shots.md` and stay; the notes keep them light:
- **Water line (bottom-left mini-map):** keep it hidden except at its six moments, as planned. One tag line at a time.
- **Route map:** labels appear only when the narration names the place; never more than four on screen.
- **Quote cards:** 2–5 words, as planned. The longer father's-joke card (a03) is the one exception.
- **Sweets countdown (t02):** three beats of four dots, then cut away, as planned. No end number.

Also considered and dropped: a "physics of the fall" illustration for "a bendy part of a tree" (speculative; the script
says nobody can fully explain it), and a survivors count graphic for a14 (numbers about the dead belong in the voice,
not in animation).

## Trial extras (creator, 4 Dec: "use them too if they make it better; drop after I watch if I don't like them")

Built as separate overlays so each can be switched off in the edit without touching the narration or the timing
(the picture underneath stays the planned shot). Review them in the first full cut; anything that feels like extra
reading goes.

| | Where | What | Note |
| --- | --- | --- | --- |
| **T1 · Two lessons** | #71, the water-line moment where she leaves the creek for the river | Split for ~3 s: left `FATHER · follow the water` with the blue line; right `MOTHER · the hoatzin's call` with a small bird icon. Both fade to the mini-map | Ties the two teachings together once; the mini-map keeps going after it. ~45 min |
| **T2 · Journey strip** | #102, closing recap before the question | Thin line across the bottom: `CRASH` → `CREEK` → `RIVER` → `HUT` → `FOUND`, lighting up in 4 s. No days, no dates | Recaps the route without the day counter `shots.md` rules out. ~45 min |
| **T3 · Terrain fly-in** | #8, swap for the planned relief fly-in only if that looks flat | Low-angle 3D terrain push to Pucallpa / the crash area | An alternative to an existing shot, not an extra. ~1.5 h |

Still left out on purpose: the "physics of the fall" (would show something nobody knows; the script says so) and the
survivors count graphic (the dead stay in the voice, not in animation). Those two are honesty and respect calls, not
taste ones.

If the creator approves, G1–G4 go into `shots.md` (rows #1, #34, #49, #66, #76) and the Remotion registry. Total new
build time: about half a day.
