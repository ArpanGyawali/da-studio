# Shot list: Air Florida Flight 90

Made by `build_shots.py` from `shots_rows.txt` (24 Dec 2026, script v2). **Edit the rows file, not this one.** After the voice is back,
run it again with the real timeline and every time below updates.

**178 rows, 14:43.3** (from `timeline_estimate.csv`). Real 19 %, 3D model 42 %, flat graphics 32 %, AI 7 %. AI clips: 9.

**Rows to cut inside, because they hold too long:** c05 4.7 s.

**Types:** A = AI clip, always tagged "Reconstruction" · R = real photo, film or document, with an honest caption · M = 3D model scene we build in Blender
(`visuals/blender/`), tagged "Model" · G = flat graphic.

## Rules for this film
- **No faces in anything we make.** Real people are plain marks, hands or backs there; real film shows them only from a distance, or in interviews. The man in the river has no face and no name until n16.
- **Real rescue film is now used (creator, 27 Dec 2026):** a few seconds at a time, untouched, under narration that explains it, station named on
  screen the whole time. No close-up of anyone in distress. Each has a replacement ready (`visuals/FOOTAGE_FOUND.md` section 10). Recovery pictures
  say "January 1982". An AI or 3D shot is never cut so that it could pass as this film: the tag stays on.
- **No impact, no injury, nobody dying.** The crash is a cut to white. The empty rope is the only picture of his death.
- **No airline name or logo on AI aircraft.** The one 737 photo is on hold for rights.
- **Lights are lives.** Each person in the river is one warm light; on the bank it turns gold. Never explained aloud. When the man
  passes the rope his own light drops a little. It is a picture idea, not a medical claim.
- **Seven 3D sets, built once, filmed many times:** RIVER (several cameras), CABIN_LIGHTS, RUNWAY, GAUGE, WING and EXHAUST, PROBE, SWITCH.
- Positions in the river are a sketch: no source records the layout. Tag: "Model, not to scale".
- `RG_TRANSCRIPT` shows official words exactly, with times, never styled as a recording.
- The Rewind (after a04) has no words under it.
- A clip marked "later part" or "unused seconds" is one generation cut in two places, not a repeat. Repeats are marked CALLBACK.

## The hooks and turns (what keeps a viewer there)
| Where | The picture that does it | What the viewer now needs to know |
| --- | --- | --- |
| o01 to o04 | A rope hits the ice in front of you; you are one of six | Would I keep it? |
| o13 to o14 | One light left by the wreck becomes a seat light on a jet | How did they get here? |
| o15 to o16 | The needle, and three words | What was not right? |
| c04 | A glass jet races ahead of the real one | Why is it so slow? |
| c07, c10, c12 | The green line where they could still stop, shrinking to nothing | Why does nobody stop? |
| t11 | One switch, frost closing in | Oh no |
| f06 | 79 lights go out; six stay | Who are the six? |
| s06 | The vest: one light drops so another can grow | Who gives next? |
| s12 | One light is inside the wreck | Who is he, and what did he say? |
| w10, w13 | The pass, twice; his light is lower each time | How long can he last? |
| w19, w26 | Three and three; then five and one | Will they reach him? |
| r02 | The opening shot again, with one thing missing | Who was he? |
| g03 | A ghost needle falls out of the needle | The dial was wrong |
| g07 | 73 lights go grey; one still burns | Who is that? |
| n08 to n10 | The pass replayed and stopped: did it happen like that? | Hero, or trapped? |
| n16 | The sixth light comes back on, with his name | The answer |
| e01 to e04 | The first shot again; the ring waits for you | My own answer |


## 1. The rope

| # | time | line | s | type | asset | on screen | words on screen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0:00.0 | **o01** A rope drops into the ice,… | 2.0 | A | AI_01_ROPE_HITS_ICE | FRAME 0. A rope end and float ring slam onto broken ice at arm's length; spray hits the lens |  |
| 2 | 0:02.0 | **o01** ″ | 2.0 | A | AI_02_HAND_REACHES | From the water: one bare wet hand shoots out for it. No face |  |
| 3 | 0:04.0 | **o02** You are in a frozen river,… | 2.7 | M | 3D_river_up | From the water, looking up: the rope climbs to a small dark helicopter in the snow |  |
| 4 | 0:06.7 | **o02** ″ | 2.7 | A | AI_02_HAND_REACHES | Later part: the fingertips touch the ring |  |
| 5 | 0:09.4 | **o03** But there are six of you… | 2.0 | M | 3D_river_reveal | The camera rises off your light and turns: one light, three, SIX around a broken wreck |  |
| 6 | 0:11.4 | **o03** ″ | 2.0 | M | 3D_river_hero | The whole scene in one frame for the first time |  |
| 7 | 0:13.4 | **o04** Do you take it, or do… | 2.4 | A | AI_04_ROPE_SWINGS | The ring swings up to the lens and hangs there, waiting for an answer |  |
| 8 | 0:15.7 | **o04** ″ | 2.4 | A | AI_04_ROPE_SWINGS | It swings away. TITLE rides here, 1.5 s, picture never stops | FLIGHT 90 |
| 9 | 0:18.1 | **o05** This is Washington, in January nineteen… | 2.9 | R | clip_cbs_heli_front | REAL FILM: the helicopter low over the ice, nose to us, its light on the water | 13 JANUARY 1982 · CBS NEWS |
| 10 | 0:21.0 | **o05** ″ | 2.9 | G | RG_PLACE | Same real shot, place stamp only | WASHINGTON · JANUARY 1982 |
| 11 | 0:23.9 | **o06** The water is just above freezing.… | 2.7 | A | AI_05_HANDS_NUMB | Two hands on an ice edge; the fingers stop closing |  |
| 12 | 0:26.6 | **o06** ″ | 2.7 | G | RG_HAND_CLOCK | Outline hand, fingers dim one after another beside a running clock | MINUTES |
| 13 | 0:29.3 | **o07** One helicopter has come for them.… | 3.1 | R | clip_cbs_heli_bridge | REAL FILM: the helicopter works beside the bridge | 13 JANUARY 1982 · CBS NEWS |
| 14 | 0:32.4 | **o07** ″ | 3.1 | M | 3D_river_top | Straight down: the helicopter crosses to the bank, and has to come all the way back |  |
| 15 | 0:35.6 | **o07** ″ | 3.1 | M | 3D_river_top | Same move, closer: the lights in the water wait |  |
| 16 | 0:38.7 | **o08** The rope reaches a man in… | 3.6 | A | AI_07_ROPE_TO_WRECK | The rope reaches hands and a wet sleeve among torn metal. No face | BASED ON THE RESCUERS' ACCOUNTS |
| 17 | 0:42.3 | **o09** He gets it. And he hands… | 2.7 | A | AI_08_HAND_OFF | The hands pass the ring across the gap to a second pair of hands |  |
| 18 | 0:45.0 | **o09** ″ | 2.7 | A | AI_08_HAND_OFF | Closer: his fingers open, hers close |  |
| 19 | 0:47.7 | **o10** The helicopter pulls her to the… | 2.9 | R | clip_wjla_on_the_line | REAL FILM: a person hangs on the line and is carried over the ice. Far off, not named | 13 JANUARY 1982 · CHESTER PANZER / WJLA |
| 20 | 0:50.6 | **o10** ″ | 2.9 | R | clip_wusa_hover | REAL FILM: the helicopter hovers over the broken ice | JANUARY 1982 · WUSA9 |
| 21 | 0:53.5 | **o11** The rope comes down again.… | 3.5 | M | 3D_river_fall | The rope falls out of the white, straight at us; it stops and swings in the beat |  |
| 22 | 0:57.0 | **o12** And he hands it on again.… | 2.9 | M | 3D_rescue_pass2 | Middle of the shot, from behind his light: the ring leaves him again, towards someone else |  |
| 23 | 0:59.9 | **o13** The pilot turns back once more.… | 3.7 | R | clip_cbs_heli_turn | REAL FILM: it swings round over the river | 13 JANUARY 1982 · CBS NEWS |
| 24 | 1:03.7 | **o13** ″ | 3.7 | M | 3D_river_lastlight | In the pause: one light beside the wreck, alone in the frame. No count shown |  |
| 25 | 1:07.4 | **o14** Half an hour earlier, all six… | 2.5 | M | 3D_cabin_pull | MATCH CUT: that same light, same place in the frame, is now a seat light in a dark cabin. The camera pulls back: rows and rows of them, six near the tail burning warmer |  |
| 26 | 1:09.9 | **o14** ″ | 2.5 | M | 3D_jets_parked | Outside: a plain white jet in heavy snow, windows glowing. No logo, no letters |  |
| 27 | 1:12.5 | **o15** And before it left the ground,… | 3.1 | M | 3D_cabin_aisle | The camera flies up the aisle, through the cockpit door |  |
| 28 | 1:15.5 | **o15** ″ | 3.1 | M | 3D_gauge_rise | It stops on one round dial. The needle swings up and stops |  |
| 29 | 1:18.6 | **o16** He said: "That's not right."… | 3.1 | G | RG_TRANSCRIPT | One line only, sting underneath, then a hard cut | "That's not right." · OFFICIAL COCKPIT TRANSCRIPT |

## 2. That's not right

| # | time | line | s | type | asset | on screen | words on screen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 30 | 1:21.7 | **c01** The jet is already rolling. Seventy-nine… | 3.4 | R | clip_jp_roll_start | REAL FILM, same type of jet: through the windscreen, a wet runway with snow at its edges starts to move | BOEING 737-200, A WINTER TAKE-OFF · JUST PLANES |
| 31 | 1:25.2 | **c01** ″ | 3.4 | M | 3D_runway_roll | From above and behind: the jet on the white runway, a clock running from 0 | 79 ON BOARD |
| 32 | 1:28.6 | **c02** The first officer is flying. The… | 2.3 | G | RG_TWO_SEATS | Plan of the cockpit: two seats, names once | CAPTAIN Larry Wheaton · FIRST OFFICER Roger Pettit |
| 33 | 1:30.9 | **c02** ″ | 2.3 | G | RG_TWO_SEATS | Closer: the captain's seat lights up beside the first officer's |  |
| 34 | 1:33.3 | **c03** The main engine gauge says they… | 2.5 | M | 3D_gauge_rise | The needle sits exactly on the target mark | 2.04 |
| 35 | 1:35.8 | **c03** ″ | 2.5 | M | 3D_runway_slow | Smash to outside: the jet is barely moving |  |
| 36 | 1:38.4 | **c04** But the jet is gaining speed… | 2.7 | M | 3D_runway_ghost | A clear glass jet pulls out of the real one and races ahead: that is where it should be |  |
| 37 | 1:41.1 | **c04** ″ | 2.7 | G | RG_SPEED_GAP | Two thin bars race: where the speed should be, and where it is. The gap opens |  |
| 38 | 1:43.8 | **c05** "That don't seem right, does it?… | 4.7 | G | RG_TRANSCRIPT | Lines build on the voice, times beside them; needle still lit behind | 16:00:02 · 16:00:05 |
| 39 | 1:48.5 | **c06** The captain answers: "Yes it is.… | 4.0 | G | RG_TRANSCRIPT | The captain's answer lands to the right | 16:00:09 |
| 40 | 1:52.4 | **c07** Eighty knots. They can still stop.… | 3.2 | M | 3D_runway_stop80 | A green line shoots out in front of the wheels: they stop here. There is plenty of runway | 80 KNOTS · CAN STOP |
| 41 | 1:55.7 | **c08** "Naw, I don't think that's right."… | 3.9 | G | RG_TRANSCRIPT | Line lands; the strip keeps running in the beat | 16:00:10 |
| 42 | 1:59.5 | **c09** Nine seconds go by. "Ah, maybe… | 4.0 | R | clip_jp_roll_fast | REAL FILM, same type of jet: the runway rushes at the windscreen, nine quick ticks | BOEING 737-200, A WINTER TAKE-OFF · JUST PLANES |
| 43 | 2:03.5 | **c10** One hundred and twenty knots. The… | 6.5 | M | 3D_runway_stop120 | The green line now ends close to the edge | 120 KNOTS · STILL CAN |
| 44 | 2:10.0 | **c11** "I don't know."… | 2.8 | G | RG_TRANSCRIPT | Three words alone. Music gone | "I don't know." · 16:00:23 |
| 45 | 2:12.8 | **c12** Eight seconds later, the captain calls… | 4.2 | M | 3D_runway_stopoff | The green line slides off the end of the runway and goes out |  |
| 46 | 2:17.0 | **c12** ″ | 4.2 | M | 3D_runway_lift | From behind: the nose lifts, and the jet is swallowed by white. Hold |  |
| 47 | 2:21.2 | **c13** The investigators counted four times that… | 7.2 | G | RG_FOUR_TIMES | The four lines come back, stacked, one tick each | 4 TIMES |
| 48 | 2:28.4 | **c14** Years later, researchers asked airline pilots… | 5.8 | G | RG_TWO_SEATS | The same two seats, now empty outlines, repeated in rows like a class | Fischer & Orasanu, 2000 |
| 49 | 2:34.2 | **c15** Captains mostly gave orders. First officers… | 6.9 | G | RG_ORDER_HINT | Left seat sends a straight arrow, right seat sends a curved one | ORDERS · HINTS |
| 50 | 2:41.0 | **c16** He did see it. He did… | 9.8 | G | RG_TRANSCRIPT | "That's not right" shrinks beside a stop lever that only the left seat reaches |  |

## 3. Forty-nine minutes

| # | time | line | s | type | asset | on screen | words on screen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 51 | 2:50.8 | **t01** And why did the gauge say… | 4.5 | R | halama_capitol_010 | The Capitol in snow, slow push | WASHINGTON, JANUARY 1982 |
| 52 | 2:55.3 | **t01** ″ | 4.5 | G | RG_CLOCK_BACK | Clock runs back from 15:59 to 15:10; snow falls upward |  |
| 53 | 2:59.8 | **t02** The jet was already almost an… | 2.9 | R | halama_jefferson_015 | Jefferson Memorial and the frozen water, slow drift |  |
| 54 | 3:02.7 | **t02** ″ | 2.9 | G | RG_BOARD | A plain departure board: due 14:15, clock passing 15:10 | 14:15 |
| 55 | 3:05.6 | **t03** Workers had just cleared the snow… | 4.2 | R | pexels_deicing | Spray over a wing, cropped so no modern aircraft shape shows. Stock, tagged | ILLUSTRATION |
| 56 | 3:09.8 | **t03** ″ | 4.2 | M | 3D_wing_flakes | Fresh flakes land on a clean dark wing, and stay |  |
| 57 | 3:13.9 | **t04** By the time it took off,… | 6.5 | M | 3D_wing_tide | Along the wing at eye height: the snow line climbs as the counter runs, like a tide | 49 MIN |
| 58 | 3:20.5 | **t05** The captain was used to warmer… | 12.7 | G | RG_EIGHT_TWO | Snowflake tally: eight marks, then two | 8 · 2 |
| 59 | 3:33.1 | **t06** They could see it building up.… | 6.0 | M | 3D_wing_window | From the cockpit window, along the wing: white, all the way |  |
| 60 | 3:39.1 | **t06** ″ | 6.0 | G | RG_TRANSCRIPT | The line builds; an inch scale fills to between a quarter and a half | 15:47:46 |
| 61 | 3:45.1 | **t07** The captain had moved up close… | 6.5 | M | 3D_wing_exhaust | Behind another jet: warm air ripples over the wing, the snow melts, runs back, and freezes into ridges | MAY HAVE MELTED, THEN FROZEN AGAIN |
| 62 | 3:51.6 | **t08** The company's own manual said to… | 4.0 | M | 3D_jets_tooclose | The camera cranes up: the two jets are far too close. The gap opens to where it should be | KEEP A GREATER DISTANCE |
| 63 | 3:55.6 | **t09** And there was something else. Soon… | 8.7 | G | RG_CHECKLIST | A checklist, items ticking by, stops on one | ANTI-ICE |
| 64 | 4:04.2 | **t10** The captain's answer was one word.… | 7.6 | R | ntsb_appendix_g | The real FBI page from the report, one phrase lit | FBI REPORT, 1982 |
| 65 | 4:11.8 | **t11** "Off."… | 2.6 | M | 3D_detail_switch | One switch, one word. Frost creeps in from the edge of the frame. Music gone | OFF |

## 4. Twenty-four seconds

| # | time | line | s | type | asset | on screen | words on screen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 66 | 4:14.4 | **f01** Three seconds after the wheels leave… | 5.2 | G | RG_CONTROL_SHAKE | The control column drawn from the side, shaking; it does not stop until f05 | STALL WARNING |
| 67 | 4:19.7 | **f01** ″ | 5.2 | M | 3D_jets_stall | A grey shape in the white, nose too high, sinking |  |
| 68 | 4:24.9 | **f02** "Forward, forward," says the captain. "Come… | 5.4 | G | RG_TRANSCRIPT | ALL five calls with their times, including "We only want five hundred" | 16:00:45 to 16:00:55 |
| 69 | 4:30.3 | **f03** The river is below them. In… | 6.9 | M | 3D_rescue_descent | From the jet's own path: snow, then black water below, then a line of lamps ahead: a bridge | 24 SECONDS |
| 70 | 4:37.2 | **f04** "Larry, we're going down, Larry."… | 2.5 | G | RG_TRANSCRIPT | The line alone, frame trembling | 16:01:00 |
| 71 | 4:39.7 | **f05** "I know it."… | 3.8 | G | RG_TRANSCRIPT | Three words. Cut to white, no sound. No impact is shown | 16:01:01 |
| 72 | 4:43.5 | **f06** This was Air Florida Flight ninety.… | 5.8 | M | 3D_cabin_goout | In the white: 79 small lights appear, and go out like breath on glass. Six stay | AIR FLORIDA FLIGHT 90 · 13 JANUARY 1982 |
| 73 | 4:49.3 | **f07** It hit seven vehicles on the… | 4.3 | M | 3D_jets_bridge_gap | Slow along the bridge: a gap in the rail, snow falling through it. No crash shown | 7 VEHICLES · 4 PEOPLE |
| 74 | 4:53.6 | **f07** ″ | 4.3 | R | usace_7241 | The real river ice, cropped so no boats show, days later. Ice sound closes | THE RIVER, JANUARY 1982 |

## 5. Six people

| # | time | line | s | type | asset | on screen | words on screen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 75 | 4:57.9 | **s01** The jet is broken, and most… | 4.0 | M | 3D_rescue_silence | No helicopter now. Only the tail, the snow, and silence |  |
| 76 | 5:01.9 | **s01** ″ | 4.0 | M | 3D_rescue_rise | At water height: a light comes up, breathing |  |
| 77 | 5:05.8 | **s02** Six people have come up, all… | 8.3 | M | 3D_rescue_appear | One after another, six lights come up around the wreck |  |
| 78 | 5:14.2 | **s03** One is Joe Stiley. He is… | 6.1 | M | 3D_rescue_stiley | One light burns next to a piece of metal; it gets a name | JOE STILEY, PASSENGER |
| 79 | 5:20.3 | **s04** One is a flight attendant, twenty-two… | 9.4 | M | 3D_rescue_crew | Second light | KELLY DUNCAN, FLIGHT ATTENDANT |
| 80 | 5:29.7 | **s05** The packet will not open. So… | 5.4 | A | AI_16_VEST_PACKET | Stiff wet fingers fail on a sealed plastic packet; it is pulled up towards the mouth, face out of frame |  |
| 81 | 5:35.1 | **s06** And she does not put it… | 9.1 | M | 3D_rescue_vest | She pushes the yellow vest across the black water; her own light drops a little, the other one grows. It fills with air in the beat |  |
| 82 | 5:44.2 | **s07** She has given away her own… | 5.8 | M | 3D_rescue_gave | Hold on the light that gave it away |  |
| 83 | 5:50.0 | **s08** On the bank, a sheet-metal worker… | 4.0 | R | clip_cbs_waters_edge | REAL FILM: people at the edge of the ice. Nobody is pointed out as Olian | 13 JANUARY 1982 · CBS NEWS |
| 84 | 5:54.0 | **s08** ″ | 4.0 | G | RG_OLIAN_LINE | A small mark on the bank ties on a line and starts out across the ice | ROGER OLIAN |
| 85 | 5:58.0 | **s09** He pulls himself forward between the… | 4.7 | R | clip_wttg_ice_slabs | REAL FILM: the slabs he had to cross, close | THE RIVER, JANUARY 1982 · WTTG |
| 86 | 6:02.7 | **s09** ″ | 4.7 | G | RG_OLIAN_LINE | The mark moves slab by slab; the line pulls tight just short of the wreck | A FEW METRES |
| 87 | 6:07.4 | **s10** He reaches nobody. But Stiley said… | 7.2 | M | 3D_rescue_olian | From above: his light on its thin line stops just short. One light in the water flares |  |
| 88 | 6:14.6 | **s11** The fire boat cannot break through.… | 4.2 | R | clip_wttg_fireboat | REAL FILM: the fire boat among the ice | THE FIRE BOAT, JANUARY 1982 · WTTG |
| 89 | 6:18.8 | **s11** ″ | 4.2 | G | RG_BOATS | Fire boat meets ice and stops; the airport boat slides sideways | NEVER TESTED ON ICE |
| 90 | 6:22.9 | **s12** And one of the six is… | 6.9 | M | 3D_rescue_inside | The camera goes round the torn edge: one light is not beside the wreck, it is INSIDE it. No name | ? |
| 91 | 6:29.8 | **s12** ″ | 6.9 | G | RG_DESCRIPTION | An empty portrait frame: two words arrive, nothing else | MOUSTACHE · BALDING |
| 92 | 6:36.7 | **s13** Stiley said he talked with him… | 4.3 | M | 3D_rescue_talk | Two lights near each other in the dark; a clock counts | 20 MIN · AS STILEY TOLD IT |
| 93 | 6:41.0 | **s14** What the man told him would… | 6.2 | M | 3D_rescue_flicker | Closer on the light inside. It flickers. It knows something we do not |  |
| 94 | 6:47.2 | **s15** Nobody on that riverbank can reach… | 3.8 | R | clip_cbs_bank | REAL FILM: people stand helpless on the snowy bank | 13 JANUARY 1982 · CBS NEWS |
| 95 | 6:50.9 | **s15** ″ | 3.8 | M | 3D_rescue_arrive | In the pause the falling snow starts to blow sideways. The water shivers. Then the searchlight |  |

## 6. Eagle One

| # | time | line | s | type | asset | on screen | words on screen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 96 | 6:54.7 | **w01** Don Usher is thirty-one. He flies… | 10.5 | A | AI_18_ROTOR_STARTS | A small helicopter on a snowy pad, blades still, one figure walking away from it | DON USHER, 31 · GENE WINDSOR, 41 |
| 97 | 7:05.2 | **w02** Then the phone rang. He remembers… | 8.3 | G | RG_PHONE | A 1980s desk phone, ringing; the words build | AS USHER REMEMBERS IT |
| 98 | 7:13.5 | **w03** He can see about four hundred… | 9.8 | G | RG_VISIBILITY | From the cockpit height: a circle of sight closes in to 400 m; three empty boxes tick by | 400 M |
| 99 | 7:23.3 | **w04** He can say no.… | 3.2 | A | AI_18_ROTOR_STARTS | Later part: in the beat the blades begin to turn |  |
| 100 | 7:26.4 | **w05** He flies, he said later, "looking… | 6.2 | M | 3D_rescue_boots | Looking down between two boots through a curved window; white ground slides by |  |
| 101 | 7:32.6 | **w06** Twenty-one minutes after the crash, he… | 2.3 | M | 3D_rescue_low | Low over the ice, following the river, until six lights come out of the snow | 21 MIN AFTER |
| 102 | 7:35.0 | **w06** ″ | 2.3 | R | clip_wusa_low | REAL FILM: the drawing becomes the real helicopter, low over the ice | JANUARY 1982 · WUSA9 |
| 103 | 7:37.3 | **w07** Windsor has ropes, a strap, and… | 5.4 | G | RG_KIT | Three objects laid out: rope, strap, pool ring; a knot ties them together |  |
| 104 | 7:42.7 | **w08** They begin to lower the rope.… | 5.8 | M | 3D_rescue_ropein | The rope comes down past the others, to the light inside the wreck |  |
| 105 | 7:48.5 | **w09** You have seen what he does.… | 2.9 | A | AI_08_HAND_OFF | CALLBACK to the opening, two seconds, slower |  |
| 106 | 7:51.4 | **w10** By the accounts we have, he… | 8.0 | M | 3D_rescue_pass1 | THE PASS: the ring crosses the gap. His light drops a little, hers grows. A small yellow vest shows what she gave | BASED ON THE RESCUERS' ACCOUNTS |
| 107 | 7:59.4 | **w11** Days later, she had no memory… | 5.1 | M | 3D_rescue_away1 | Her light pulls away; behind it his is out of focus, already hard to see |  |
| 108 | 8:04.4 | **w12** Usher takes her to the bank,… | 2.0 | R | clip_wjla_carried | REAL FILM: later seconds of the person on the line, going past the bridge | 13 JANUARY 1982 · CHESTER PANZER / WJLA |
| 109 | 8:06.4 | **w12** ″ | 2.0 | M | 3D_rescue_bank1 | From above: one light reaches the bank and turns gold. The helicopter comes back |  |
| 110 | 8:08.4 | **w13** Again it reaches the man. This… | 7.2 | M | 3D_rescue_pass2 | THE PASS again, from behind his light: the ring goes to Stiley. His own light is lower now |  |
| 111 | 8:15.6 | **w14** Usher and Windsor told a reporter… | 9.1 | G | RG_QUOTE | The words alone over dark water | "I've never seen one with that commitment." · GENE WINDSOR, TIME, 1982 |
| 112 | 8:24.7 | **w15** Stiley takes the rope. He is… | 9.4 | M | 3D_rescue_three | Three lights leave the wreck together, two of them on one line |  |
| 113 | 8:34.1 | **w16** The helicopter pulls them towards the… | 5.4 | R | clip_cbs_line_down | REAL FILM: wide, the helicopter with its line down to the water | 13 JANUARY 1982 · CBS NEWS |
| 114 | 8:39.5 | **w17** Both women fall back into the… | 3.2 | M | 3D_rescue_snap | The line snaps straight: two lights are left behind in the black, one, then the other |  |
| 115 | 8:42.7 | **w18** Stiley makes it to the bank.… | 6.5 | M | 3D_rescue_bank3 | On the snow: three gold lights |  |
| 116 | 8:49.2 | **w19** Three are out. Three are not.… | 3.2 | M | 3D_rescue_wide3 | The widest view so far. Hold still | 3 · 3 |
| 117 | 8:52.5 | **w20** The ring is lowered to Priscilla… | 7.9 | A | AI_20_RING_SLIPS | A float ring in slush; stiff hands touch it and it slides away. No face |  |
| 118 | 9:00.4 | **w21** A young office worker, Lenny Skutnik,… | 7.6 | R | clip_wjla_skutnik_swims | REAL FILM: he swims out through the freezing water | LENNY SKUTNIK, 28 · CHESTER PANZER / WJLA |
| 119 | 9:08.0 | **w22** He brings her out.… | 1.1 | R | clip_wjla_skutnik_reaches | REAL FILM: he reaches her. Wide part only, no close-up | 13 JANUARY 1982 · CHESTER PANZER / WJLA |
| 120 | 9:09.1 | **w22** ″ | 1.1 | R | skutnik_with_nancy_reagan | The real man, thirteen days later, slow push | LENNY SKUTNIK, 26 JANUARY 1982 |
| 121 | 9:10.2 | **w23** For the other woman, Usher goes… | 4.7 | M | 3D_rescue_skids | At water height: the skids come down, touch, and go under |  |
| 122 | 9:14.9 | **w23** ″ | 4.7 | R | clip_wjla_skids | REAL FILM: the real skids at the water | 13 JANUARY 1982 · CHESTER PANZER / WJLA |
| 123 | 9:19.6 | **w24** Windsor climbs out onto one of… | 6.9 | R | clip_wjla_windsor_skid | REAL FILM: Windsor on the skid, bending, lifting her | GENE WINDSOR · CHESTER PANZER / WJLA |
| 124 | 9:26.4 | **w25** "The only thing securing him to… | 7.6 | R | clip_usher_cord | The real Don Usher, telling this story on camera; picture only, our voice | DON USHER, 2017 · NATIONAL LAW ENFORCEMENT MUSEUM |
| 125 | 9:34.1 | **w26** That is five.… | 1.8 | M | 3D_rescue_bank5 | Five gold lights. Behind them, far out, one small orange one | 5 |

## 6b. The last trip

| # | time | line | s | type | asset | on screen | words on screen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 126 | 9:35.9 | **r01** Usher turns back for the man… | 7.0 | M | 3D_rescue_search | Low and slow over ice and black water, searchlight sweeping, looking. Three seconds with no words |  |
| 127 | 9:42.9 | **r02** The wreckage has moved.… | 4.1 | M | 3D_river_gone | The hero frame from the opening, same camera. The wreck has rolled. The light is not there |  |
| 128 | 9:47.0 | **r03** And he is gone.… | 5.2 | R | clip_cbs_empty_ring | REAL FILM: a white ring alone in the empty river. No music, held | THE RIVER, 13 JANUARY 1982 · CBS NEWS |
| 129 | 9:52.2 | **r04** All five rescues had taken about… | 3.6 | M | 3D_river_rescue | The whole rescue again from above in four seconds, light by light; it ends on black water | 13 MINUTES |
| 130 | 9:55.8 | **r05** And nobody on that helicopter knew… | 4.6 | M | 3D_rescue_pullup | The empty rope is pulled up out of the frame |  |

## 7. The gauge

| # | time | line | s | type | asset | on screen | words on screen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 131 | 10:00.4 | **g01** For days, divers worked under that… | 2.9 | R | navy_dive_team_1976e6 | Real divers in a raft on the ice | NAVY DIVERS, JANUARY 1982 |
| 132 | 10:03.3 | **g01** ″ | 2.9 | R | usace_7237 | Real military helicopter searching by the bridge (not Eagle One, days later) | THE SEARCH, JANUARY 1982 |
| 133 | 10:06.2 | **g01** ″ | 2.9 | R | usace_7239 | The real tail lifted at dusk, slow tilt | THE RECOVERY, JANUARY 1982 |
| 134 | 10:09.1 | **g02** Each engine has a small probe… | 8.0 | M | 3D_detail_probe | Into the engine's mouth to a tube as thin as a pencil; ice grows over the hole until it shuts |  |
| 135 | 10:17.0 | **g03** So the main gauge was wrong.… | 8.7 | M | 3D_gauge_truth | The same dial as the opening. Now a ghost needle falls out of the needle: this is the truth | SHOWN 2.04 · REAL 1.70 |
| 136 | 10:25.7 | **g04** The other gauges were telling the… | 5.0 | M | 3D_gauge_all | Pull back: four small dials beside it. All of them had been low the whole time |  |
| 137 | 10:30.8 | **g05** "That's not right." He was right.… | 4.7 | G | RG_TRANSCRIPT | The line from the opening, now steady | "That's not right." |
| 138 | 10:35.5 | **g06** Seventy-eight people died. The report says… | 9.0 | M | 3D_cabin_oneleft | The cabin lights again; most go grey, gently, row by row | 78 |
| 139 | 10:44.5 | **g07** But on the aircraft, seventy-four people… | 5.6 | M | 3D_cabin_oneleft | One is still burning. The camera goes to it and stays | 74 - 73 = 1 |

## 8. The man nobody could name

| # | time | line | s | type | asset | on screen | words on screen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 140 | 10:50.1 | **n01** Within days, the whole country was… | 3.6 | R | usace_7230 | Real divers and raft, slow pull back | THE SEARCH, JANUARY 1982 |
| 141 | 10:53.8 | **n01** ″ | 3.6 | G | RG_NEWSPAPER | Plain type on newsprint, no real front page: the word "unknown" repeats |  |
| 142 | 10:57.4 | **n02** The helicopter crew described him. Middle-aged,… | 5.8 | G | RG_DESCRIPTION | Three words appear one by one where a portrait should be; the portrait stays empty | MIDDLE-AGED · BALDING · MOUSTACHE |
| 143 | 11:03.1 | **n03** The examiners found one passenger who… | 6.9 | M | 3D_cabin_one | That one light |  |
| 144 | 11:10.0 | **n04** Nine days after the crash, Don… | 6.6 | G | RG_PHOTO_DOWN | A photograph face down on a table, a hand nearby. It is never turned over |  |
| 145 | 11:16.6 | **n05** He could not say it was… | 3.2 | G | RG_PHOTO_DOWN | The hand draws back |  |
| 146 | 11:19.8 | **n06** That passenger had a grey beard.… | 5.8 | G | RG_DESCRIPTION | The three words, and a fourth that does not match | GREY BEARD |
| 147 | 11:25.6 | **n07** And from his hospital bed, Joe… | 6.2 | G | RG_HOSPITAL | A hospital window, snow outside, from behind a bed rail |  |
| 148 | 11:31.8 | **n08** He had not seen a man… | 5.1 | M | 3D_rescue_pass1 | THE PASS, replayed; it freezes before the ring leaves his side |  |
| 149 | 11:36.8 | **n09** He had seen a man who… | 8.7 | G | RG_QUOTE | The words alone | "I'm strapped in and I can't move." · AS JOE STILEY REMEMBERED IT, UPI, 1982 |
| 150 | 11:45.5 | **n10** But even Stiley said the two… | 8.4 | M | 3D_rescue_pass3 | It runs again another way: two lights push a line together towards a third |  |
| 151 | 11:53.9 | **n11** So was he a hero, or… | 4.0 | G | RG_TWO_WORDS | Two words, neither brighter | HERO · TRAPPED |
| 152 | 11:57.9 | **n12** Thirteen days after the crash, the… | 4.5 | R | sotu_1982 | Real film: the President at the podium, 40:33 on, framed as film | 26 JANUARY 1982 |
| 153 | 12:02.4 | **n12** ″ | 4.5 | R | skutnik_with_nancy_reagan | The real gallery photograph, second and last use |  |
| 154 | 12:06.9 | **n13** In that tribute, he did not… | 5.1 | R | sotu_1982 | The applause goes on; slow push into an empty part of the frame |  |
| 155 | 12:12.0 | **n14** But one mother wrote to the… | 6.5 | G | RG_LETTER | An envelope, handwritten address to the White House, no name shown |  |
| 156 | 12:18.5 | **n15** The Coast Guard investigated. And in… | 4.3 | R | halama_whitehouse_019 | The White House in snow | WASHINGTON, JANUARY 1982 |
| 157 | 12:22.8 | **n15** ″ | 4.3 | G | RG_MEDAL | The Gold Lifesaving Medal, redrawn, turning to its blank back | JUNE 1983 |
| 158 | 12:27.2 | **n16** Arland Williams. He was forty-six. He… | 9.4 | M | 3D_rescue_rekindle | On the black water where it went out, the sixth light comes back on. His name sets beside it, letter by letter | ARLAND D. WILLIAMS JR. · 46 |
| 159 | 12:36.6 | **n17** A woman who had known him… | 9.2 | R | river_ice_aerial | Still dark water between ice, cropped to the ice. Two seconds of nothing | ILLUSTRATION |
| 160 | 12:45.8 | **n18** The citation agrees with Stiley. The… | 7.2 | G | RG_QUOTE | The citation's words, one phrase lit | COAST GUARD CITATION, 6 JUNE 1983 |
| 161 | 12:53.0 | **n19** And it agrees with the crew.… | 6.9 | G | RG_QUOTE | The next phrase lit | "passed it on" |
| 162 | 12:59.9 | **n20** So both stories may be true.… | 8.3 | M | 3D_rescue_pass1 | Both versions of the pass on top of each other. They fit |  |
| 163 | 13:08.2 | **n21** But it seems he could have… | 11.5 | M | 3D_rescue_ringrest | The ring rests against his light. Then it moves off, and leaves the frame in the beat |  |

## 8b. The lens

| # | time | line | s | type | asset | on screen | words on screen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 164 | 13:19.7 | **l01** We want to know what goes… | 5.1 | G | RG_HANDS_CHAIN | A rope moves through several pairs of drawn hands |  |
| 165 | 13:24.8 | **l02** Researchers studied the words of fifty-one… | 6.9 | G | RG_FIFTY_ONE | 51 small medals fill the frame | Rand & Epstein, 2014 |
| 166 | 13:31.7 | **l03** Ninety-two percent of those accounts sounded… | 5.4 | G | RG_FIFTY_ONE | 47 of the 51 turn warm | 92% · INSTINCT |
| 167 | 13:37.1 | **l04** Even when there had been a… | 5.8 | G | RG_FIFTY_ONE | A one-minute clock beside them; the colours do not change |  |
| 168 | 13:42.9 | **l05** That is how heroes remember it.… | 9.4 | G | RG_FIFTY_ONE | They fade; one empty place stays |  |

## 9. What stayed

| # | time | line | s | type | asset | on screen | words on screen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 169 | 13:52.3 | **a01** After the crash, the airport got… | 4.3 | R | usace_7244 | Real recovery picture, wide |  |
| 170 | 13:56.6 | **a01** ″ | 4.3 | G | RG_KIT | The pool ring from w07 is replaced by a proper net | A RESCUE NET |
| 171 | 14:01.0 | **a02** Priscilla Tirado lived. Her husband and… | 5.0 | R | pexels_river_ice | Water moving under ice. Nothing else on screen. No names, no picture of the family | ILLUSTRATION |
| 172 | 14:06.0 | **a03** Gene Windsor died in twenty fourteen.… | 7.2 | R | clip_usher_story | The real Don Usher, older, still telling it | DON USHER, 2017 · NATIONAL LAW ENFORCEMENT MUSEUM |
| 173 | 14:13.3 | **a04** And the part of the bridge… | 4.5 | M | 3D_jets_bridge_calm | Along the same bridge, calm; the lamps come on one by one, and the last one is warm | ARLAND D. WILLIAMS JR. MEMORIAL BRIDGE |
| 174 | 14:17.8 | **a04** ″ | 4.5 | G | RG_REWIND | THE REWIND, 3 s, no words: medal, empty rope, skids, white, gauge, rope on ice |  |

## Close

| # | time | line | s | type | asset | on screen | words on screen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 175 | 14:22.3 | **e01** A rope drops into the ice,… | 4.0 | A | AI_01_ROPE_HITS_ICE | CALLBACK: frame 0 again, slower |  |
| 176 | 14:26.2 | **e02** There are six of you in… | 8.3 | M | 3D_rescue_among | CALLBACK: six lights again, but you are one of them |  |
| 177 | 14:34.6 | **e03** Your hands are about to stop… | 3.2 | A | AI_02_HAND_REACHES | CALLBACK: the hand, open, not yet on the rope |  |
| 178 | 14:37.8 | **e04** Do you pass it on?… | 5.5 | A | AI_04_ROPE_SWINGS | CALLBACK: the ring hangs in front of the lens, as at o04. Then the question. Then the memorial card, 5 s, silent, then the end screen | DO YOU PASS IT ON? |

## Ledger

| asset | rows |
| --- | --- |
| 3D_cabin_aisle | 1 |
| 3D_cabin_goout | 1 |
| 3D_cabin_one | 1 |
| 3D_cabin_oneleft | 2 |
| 3D_cabin_pull | 1 |
| 3D_detail_probe | 1 |
| 3D_detail_switch | 1 |
| 3D_gauge_all | 1 |
| 3D_gauge_rise | 2 |
| 3D_gauge_truth | 1 |
| 3D_jets_bridge_calm | 1 |
| 3D_jets_bridge_gap | 1 |
| 3D_jets_parked | 1 |
| 3D_jets_stall | 1 |
| 3D_jets_tooclose | 1 |
| 3D_rescue_among | 1 |
| 3D_rescue_appear | 1 |
| 3D_rescue_arrive | 1 |
| 3D_rescue_away1 | 1 |
| 3D_rescue_bank1 | 1 |
| 3D_rescue_bank3 | 1 |
| 3D_rescue_bank5 | 1 |
| 3D_rescue_boots | 1 |
| 3D_rescue_crew | 1 |
| 3D_rescue_descent | 1 |
| 3D_rescue_flicker | 1 |
| 3D_rescue_gave | 1 |
| 3D_rescue_inside | 1 |
| 3D_rescue_low | 1 |
| 3D_rescue_olian | 1 |
| 3D_rescue_pass1 | 3 |
| 3D_rescue_pass2 | 2 |
| 3D_rescue_pass3 | 1 |
| 3D_rescue_pullup | 1 |
| 3D_rescue_rekindle | 1 |
| 3D_rescue_ringrest | 1 |
| 3D_rescue_rise | 1 |
| 3D_rescue_ropein | 1 |
| 3D_rescue_search | 1 |
| 3D_rescue_silence | 1 |
| 3D_rescue_skids | 1 |
| 3D_rescue_snap | 1 |
| 3D_rescue_stiley | 1 |
| 3D_rescue_talk | 1 |
| 3D_rescue_three | 1 |
| 3D_rescue_vest | 1 |
| 3D_rescue_wide3 | 1 |
| 3D_river_fall | 1 |
| 3D_river_gone | 1 |
| 3D_river_hero | 1 |
| 3D_river_lastlight | 1 |
| 3D_river_rescue | 1 |
| 3D_river_reveal | 1 |
| 3D_river_top | 2 |
| 3D_river_up | 1 |
| 3D_runway_ghost | 1 |
| 3D_runway_lift | 1 |
| 3D_runway_roll | 1 |
| 3D_runway_slow | 1 |
| 3D_runway_stop120 | 1 |
| 3D_runway_stop80 | 1 |
| 3D_runway_stopoff | 1 |
| 3D_wing_exhaust | 1 |
| 3D_wing_flakes | 1 |
| 3D_wing_tide | 1 |
| 3D_wing_window | 1 |
| AI_01_ROPE_HITS_ICE | 2 |
| AI_02_HAND_REACHES | 3 |
| AI_04_ROPE_SWINGS | 3 |
| AI_05_HANDS_NUMB | 1 |
| AI_07_ROPE_TO_WRECK | 1 |
| AI_08_HAND_OFF | 3 |
| AI_16_VEST_PACKET | 1 |
| AI_18_ROTOR_STARTS | 2 |
| AI_20_RING_SLIPS | 1 |
| RG_BOARD | 1 |
| RG_BOATS | 1 |
| RG_CHECKLIST | 1 |
| RG_CLOCK_BACK | 1 |
| RG_CONTROL_SHAKE | 1 |
| RG_DESCRIPTION | 3 |
| RG_EIGHT_TWO | 1 |
| RG_FIFTY_ONE | 4 |
| RG_FOUR_TIMES | 1 |
| RG_HANDS_CHAIN | 1 |
| RG_HAND_CLOCK | 1 |
| RG_HOSPITAL | 1 |
| RG_KIT | 2 |
| RG_LETTER | 1 |
| RG_MEDAL | 1 |
| RG_NEWSPAPER | 1 |
| RG_OLIAN_LINE | 2 |
| RG_ORDER_HINT | 1 |
| RG_PHONE | 1 |
| RG_PHOTO_DOWN | 2 |
| RG_PLACE | 1 |
| RG_QUOTE | 4 |
| RG_REWIND | 1 |
| RG_SPEED_GAP | 1 |
| RG_TRANSCRIPT | 11 |
| RG_TWO_SEATS | 3 |
| RG_TWO_WORDS | 1 |
| RG_VISIBILITY | 1 |
| clip_cbs_bank | 1 |
| clip_cbs_empty_ring | 1 |
| clip_cbs_heli_bridge | 1 |
| clip_cbs_heli_front | 1 |
| clip_cbs_heli_turn | 1 |
| clip_cbs_line_down | 1 |
| clip_cbs_waters_edge | 1 |
| clip_jp_roll_fast | 1 |
| clip_jp_roll_start | 1 |
| clip_usher_cord | 1 |
| clip_usher_story | 1 |
| clip_wjla_carried | 1 |
| clip_wjla_on_the_line | 1 |
| clip_wjla_skids | 1 |
| clip_wjla_skutnik_reaches | 1 |
| clip_wjla_skutnik_swims | 1 |
| clip_wjla_windsor_skid | 1 |
| clip_wttg_fireboat | 1 |
| clip_wttg_ice_slabs | 1 |
| clip_wusa_hover | 1 |
| clip_wusa_low | 1 |
| halama_capitol_010 | 1 |
| halama_jefferson_015 | 1 |
| halama_whitehouse_019 | 1 |
| navy_dive_team_1976e6 | 1 |
| ntsb_appendix_g | 1 |
| pexels_deicing | 1 |
| pexels_river_ice | 1 |
| river_ice_aerial | 1 |
| skutnik_with_nancy_reagan | 2 |
| sotu_1982 | 2 |
| usace_7230 | 1 |
| usace_7237 | 1 |
| usace_7239 | 1 |
| usace_7241 | 1 |
| usace_7244 | 1 |
