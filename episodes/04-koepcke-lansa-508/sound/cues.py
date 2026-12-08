"""Cue design for episode 04 (LANSA 508, Juliane Koepcke), anchored to narration line ids (start/end + offset) and,
for a few picture hits, to shots.md rows in edit/edl.json. Nothing is typed in as a programme time, so a new narration
take (v3: f06b, t15b, w03b) re-times every cue.  -> cue_sheet.csv + key_times.json

    PY=E:/Arpan_yt_std/tools/third_party/voice_env/Scripts/python.exe     (laptop; Spartan: the chatterbox env)
    $PY cues.py                       # newest voice/timeline_en_v*.csv
    $PY cues.py --narr v3             # a given take (or --timeline X.csv --wav Y.wav)

File prefixes: gen/ = this episode's SFX (make_sfx.py -> BULK/sfx_gen: procedural, plus loop-ready copies of the
free-licence recordings in footage/sfx), score/ = the composed cues (music/compose_score.py -> BULK/score).
Layers -> stems: ambience -> ambience; foley, sfx, sting -> sfx; music -> music. Layer "gate" = a window where every
stem is cut to digital zero (the narration is untouched: it is silent there anyway).

THE BRIEF (creator): intense and gripping, silence used as a weapon at the big beats, the narration always intelligible.
Silence as a weapon, in order:
  1. c06 "She was not dreaming." : the storm cuts dead on the hard cut to black; the line is said into nothing.
  2. the fall: break-up bang -> a roaring, rising fall -> "Everything went dark after that." -> DIGITAL SILENCE (G01)
     -> the forest fades in (frogs, insects, rain on leaves).
  3. t05 "she hears planes": the walk pulse stops dead; the planes are heard alone.
  4. t11 "Her mother is not among them.": the tension drone cuts on the last word; forest only through the HOLD.
  5. h08 "She leaves the creek": music and creek drop out; only the bird and her steps; then the river, loud.
  6. b10 "But it belongs to someone else.": the drone under b09 cuts on the first word; rain and river only.
  7. a11 "just five minutes' flying time": pulse and plane cut dead; DIGITAL SILENCE over the reveal (G02).
  8. a24-a17b her mother: no music at all; only the faint air floor; silence on black before the question (G03).
  9. e06 "Would you take it?": the drone cuts; river only. m01 memorial: digital silence over the card (G04).

Gain staging (mix.py): narration -16 LUFS; bed files are -23 LUFS; duck_db = how far a cue drops while words sound;
foley also has a 9 dB voice guard, music a 10 dB duck plus a 20 dB voice guard. `sync` = "picture" marks a cue to check
against the cut (its anchor is a shot row in edl.json when the EDL is in step with the narration).
"""
import csv
import json
import sys
from pathlib import Path

import soundfile as sf

from narr04 import BULK, EP, A, G, H, T, Timeline

HERE = Path(__file__).resolve().parent
ROOTS = {"gen/": BULK / "sfx_gen", "score/": BULK / "score", "ext/": EP / "footage" / "sfx"}
DUCK = {"ambience": -10.0, "foley": -4.0, "sfx": -6.0, "sting": 0.0, "music": -10.0, "gate": 0.0}
FIELDS = ["cue_id", "start_s", "end_s", "layer", "file", "gain_db", "fade_in_s", "fade_out_s", "duck_db", "file_offset_s",
          "loop", "ramp_db", "fx", "pan", "rate_start", "rate_end", "sync", "start_anchor", "end_anchor", "why"]
# one-shot lengths used only when make_sfx.py has not been run yet (so the cue sheet can be drafted first)
DEFAULT_LEN = 6.0


def path(f):
    for k, root in ROOTS.items():
        if f.startswith(k):
            return root / f[len(k):]
    return HERE / f


def C(cid, layer, file, start, end=None, gain=0.0, fin=0.5, fout=1.0, duck=None, why="", hit=0.0, offset=0.0,
      loop=None, ramp=0.0, fx="", pan=0.0, rate=(1.0, 1.0), dur=None, sync="narration"):
    """hit: seconds into the file that land on `start` (a sting's impact, a plane's closest point). dur: one-shot length."""
    return dict(cue_id=cid, layer=layer, file=file, start=start, end=end, gain=gain, fin=fin, fout=fout, duck=duck, why=why,
                hit=hit, offset=offset, loop=loop, ramp=ramp, fx=fx, pan=pan, rate=rate, dur=dur, sync=sync)


L = A                       # L("d14", "s", 0.2): start of d14 + 0.2 s;  L(("t15b", "t15"), "e"): end of t15b, else t15
P = lambda lid, phrase, edge="s", off=0.0: A(lid, edge, off, phrase=phrase)   # a phrase inside a line (char position)


def design(tl):
    g = "gen/"
    # key moments (resolved again by mix.py's measurements through key_times.json)
    COLD_CUT = H("6", "s", 0.0, L("c06", "s", -0.04))           # 'She was not dreaming.' hard cut to black, wind stops
    BREAK = H("33", "s", 0.0, L("f01", "s", -0.08))             # 'breaks apart in the air': black, the bang
    DARK = L("f05", "e", 0.08)                                   # 'Everything went dark after that.'
    WAKE = L("f05", "e", 1.33)                                   # forest fades in after 1.25 s of digital silence
    REVEAL = L("a11", "e", 0.05)                                 # 'just five minutes' flying time' -> HOLD 2 silence
    LAND = H("102", "s", 0.0, L("e01", "e", 0.45))               # the Rewind lands on the boat
    END = T("end")
    W = lambda name: g + name

    cues = [
        # ---------------------------------------------------------------- floor + gates
        C("F01", "ambience", W("air_floor_04.flac"), L("c07", "s", -0.6), END, -30.0, 2.0, 4.0, 0.0,
          "air floor: faint low air from c07 on, so a 'quiet' is never dead (the gates make the real silences)"),
        C("G01", "gate", "", DARK, WAKE, why="THE FALL: 'Everything went dark after that.' -> 1.25 s of digital silence, then the forest"),
        C("G02", "gate", "", REVEAL, L("a13", "s", -0.06), why="'just five minutes' flying time' -> the wide reveal in total silence ([DROP MUSIC] [HOLD 2])",
          sync="picture"),
        C("G03", "gate", "", H("97b", "s", 0.0, L("a17b", "e", 2.0)), H("101", "s", 0.0, L("e01", "s", -0.1)),
          why="silence on black before the question (#97b), then the Rewind tears in", sync="picture"),
        C("G04", "gate", "", L("m01", "e", 0.15), G("m01", -0.35), why="MEMORIAL: digital silence over the remembrance card ([HOLD 5])"),

        # ---------------------------------------------------------------- 1. cold open: in the air, in the storm
        C("A01", "ambience", W("storm_air_01.flac"), T(0), L("c05", "s", -0.3), -1.0, 0.8, 0.6, -6.0,
          "[ROOM: high wind only, no music] high-altitude storm air, cloud tearing past (fades up with the picture)"),
        C("A01b", "ambience", W("storm_air_01.flac"), L("c05", "s", -0.9), COLD_CUT, -6.0, 0.8, 0.02, -6.0,
          "under her 'I thought I was dreaming': the storm steps back (dreamlike), then CUTS DEAD on the hard cut to black", offset=31.0,
          sync="picture"),
        C("SX01", "sfx", W("thunder_far_01.flac"), L("c01", "e", 0.05), None, -9.0, 0.05, 1.5, -6.0,
          "thunder rolls far below, in the gap after c01"),
        C("SX02", "sfx", W("thunder_close_01.flac"), L("c02", "e", 0.08), None, -8.0, 0.0, 1.5, -6.0,
          "a closer crack in the gap after c02 (rolls under 'Two nights ago')", hit=0.05),
        # creator 8 Dec: the lightning in the opening picture (CANOPY_FALL flashes at ~2.5 s and ~5.4 s) now has its crack
        # creator 8 Dec (2): "can't hear" -- thunder_close_01 is only -37 LUFS (a bare transient), so each flash now gets the
        # new dense thunder_crack_0x (-21 LUFS, make_sfx) plus the loud body of thunder_far (-15.5 LUFS), almost no duck
        C("SX00", "sfx", W("thunder_crack_01.flac"), H("1", "s", 2.50, T(2.50)), None, -1.0, 0.0, 1.5, -1.0,
          "the first flash in the clouds (picture: CANOPY_FALL ~2.5 s): a close crack", hit=0.0, sync="picture"),
        C("SX00t", "sfx", W("thunder_far_01.flac"), H("1", "s", 2.48, T(2.48)), None, -3.0, 0.0, 2.0, -2.0,
          "under the first crack: the thunder's body and roll, loud", sync="picture"),
        C("SX00b", "sfx", W("thunder_crack_02.flac"), H("1", "s", 5.42, T(5.42)), None, -4.0, 0.0, 1.2, -1.0,
          "the second flash (~5.4 s): a further crack", hit=0.0, rate=(0.9, 0.9), sync="picture"),
        C("SX00c", "sfx", W("thunder_far_02.flac"), H("1", "s", 5.40, T(5.40)), None, -6.0, 0.0, 2.0, -2.0,
          "the second roll, a little further off", sync="picture"),
        # c06 is said into silence (nothing scheduled until c07)

        # ---------------------------------------------------------------- promise + title
        C("ST01", "sting", W("sting_title_04.flac"), L("p03", "e", 0.3), None, -6.0, 0, 0, 0.0,
          "[TITLE CARD] DECISION ALTITUDE · LANSA 508, 1971: reverse swell, sub hit on C, low string harmonics", hit=1.2, sync="picture"),

        # ---------------------------------------------------------------- 2. setup: Panguana, the lessons
        C("A02", "ambience", W("mx_birds_day_01.flac"), L("s04", "s", -1.0), L("s10", "e", 0.35), -11.0, 2.5, 0.35,
          why="Panguana: day forest birds, low under the setup music (Mixkit)"),
        C("FL01", "foley", W("hoatzin_plant_01.flac"), L("s10", "e", 0.12), None, -15.0, 0.02, 0.4, 0.0,
          "'You will hear it again.' music cuts; the hoatzin calls alone in the BEAT (the plant; XC251282, Niels Krabbe, CC BY-SA 4.0)",
          fx="bird", pan=0.3, sync="picture"),

        # ---------------------------------------------------------------- re-hook: the boat
        C("A03", "ambience", W("river_fast_01.flac"), H("19", "s", 0.0, L("r01", "s", -0.1)), L("s11", "s", -0.12), -4.0, 0.04, 0.03, -10.0,
          "[DROP MUSIC] [ROOM: fast river] hard cut to the river; hard cut out back to Lima", sync="picture"),
        C("A03b", "ambience", W("mx_river_life_01.flac"), H("19", "s", 0.0, L("r01", "s", -0.1)), L("s11", "s", -0.12), -13.0, 0.04, 0.03,
          why="river wildlife under the fast water (Mixkit)", offset=20.0),
        C("SX03", "sfx", W("sub_hit_soft_01.flac"), L("r03", "s", -0.04), None, -13.0, 0.0, 1.0, 0.0,
          "'She will not take it.' the boat freezes and drains: a soft low boom, no transient", sync="picture"),

        # ---------------------------------------------------------------- Lima, the warning
        C("A04", "ambience", W("roomtone_lima_01.flac"), L("s11", "s", -0.1), L("s18", "s", -0.3), -15.0, 0.1, 1.2,
          why="Lima: a quiet room, far traffic"),

        # ---------------------------------------------------------------- the flight
        C("A05", "ambience", W("cabin_drone_01.flac"), L("s18", "s", -0.7), BREAK, -4.0, 1.5, 0.01, -7.0,
          "[MUSIC IN: pulse] Electra cabin: four turboprops through the hull, rising +3 dB; CUT DEAD on the break-up", ramp=3.0,
          sync="picture"),
        C("SX04", "sfx", W("turbulence_01.flac"), L("s20", "s", 0.3), BREAK, -5.0, 1.2, 0.01, -4.0,
          "'they fly into black cloud': buffets, airframe rattles, building +6 dB; cut on the break-up (creator 8 Dec: +3 dB, more intense)", ramp=6.0),
        C("SX04b", "sfx", W("turbulence_01.flac"), H("30", "s", 0.0, L("s21", "s", -0.2)), BREAK, -6.0, 0.8, 0.01, -3.0,
          "a second, rougher layer of buffeting from the storm shot (#30) to the break-up", offset=7.0, rate=(0.85, 0.85), ramp=4.0,
          sync="picture"),
        C("SX05", "sfx", W("parcels_fall_01.flac"), P("s21", "Christmas presents fall"), None, -5.0, 0.0, 0.6, -3.0,
          "'Christmas presents fall from above the seats': parcels thud and slide", hit=0.1),
        # creator 8 Dec (2): "more intense, look at the visuals". CABIN_STORM (#30) shows the presents tumbling out of the
        # bins in the first ~2.5 s, then lightning at the window on every flash (2.97, 3.46, 4.82, 6.47, 8.37 s) and the
        # white-out on the wing (8.86 s). Each flash gets a crack at full level over thunder_far's body; small ducks only.
        C("SX05b", "sfx", W("parcels_fall_01.flac"), H("30", "s", 0.9, P("s21", "Christmas presents fall", "s", -1.0)), None, -6.0, 0.0, 0.6, -3.0,
          "the presents tumbling out of the bins on screen (#30 ~1 s)", hit=0.1, rate=(0.92, 0.92), pan=-0.25, sync="picture"),
        C("SX06", "sfx", W("thunder_crack_01.flac"), H("30", "s", 2.97, P("s21", "Lightning flashes", "s", -0.1)), None, -1.0, 0.0, 1.0, -2.0,
          "'Lightning flashes all around them': a close crack through the hull, on the first flash", hit=0.0, sync="picture"),
        C("SX06t", "sfx", W("thunder_far_01.flac"), H("30", "s", 2.95, P("s21", "Lightning flashes", "s", -0.12)), None, -3.0, 0.0, 1.5, -3.0,
          "the first flash's thunder, through the hull", sync="picture"),
        C("SX06c", "sfx", W("thunder_crack_02.flac"), H("30", "s", 3.46, P("s21", "Lightning flashes", "s", 0.4)), None, -5.0, 0.0, 1.0, -2.0,
          "a second crack right behind it (flash at 3.46 s)", hit=0.0, rate=(1.08, 1.08), pan=0.3, sync="picture"),
        C("SX06d", "sfx", W("thunder_crack_01.flac"), H("30", "s", 4.82, P("s21", "Lightning flashes", "s", 1.8)), None, -4.0, 0.0, 1.0, -2.0,
          "the window lights up again (4.82 s)", hit=0.0, rate=(0.95, 0.95), pan=-0.3, sync="picture"),
        C("SX06b", "sfx", W("thunder_far_02.flac"), H("30", "s", 6.47, P("s21", "Lightning flashes", "s", 3.4)), None, -3.0, 0.0, 1.0, -3.0,
          "the bolt past the engine (6.47 s): thunder rolling round the hull", sync="picture"),
        C("SX06e", "sfx", W("thunder_crack_02.flac"), H("30", "s", 6.47, P("s21", "Lightning flashes", "s", 3.4)), None, -2.0, 0.0, 1.0, -2.0,
          "its crack", hit=0.0, sync="picture"),
        C("SX06f", "sfx", W("thunder_crack_01.flac"), H("30", "s", 8.37, L("s22", "e", -0.45)), None, -3.0, 0.0, 1.0, -2.0,
          "the bolt by the propeller (8.37 s)", hit=0.0, rate=(1.05, 1.05), pan=0.2, sync="picture"),
        C("SX07", "sfx", W("lightning_wing_01.flac"), H("30", "s", 8.86, L("s22", "e", 0.05)), None, 6.0, 0.0, 1.0, -1.0,
          "'a bright light on the wing': the strike, a white-noise flash and a dry crack (picture: the white-out on the wing)",
          hit=0.03, sync="picture"),
        C("SX07t", "sfx", W("thunder_far_01.flac"), H("30", "s", 8.84, L("s22", "e", 0.03)), None, -1.0, 0.0, 1.0, -2.0,
          "the wing strike's body: the loudest thunder of the film, cut by the break-up", sync="picture"),
        C("SX07c", "sfx", W("thunder_crack_02.flac"), H("30", "s", 8.86, L("s22", "e", 0.05)), None, 0.0, 0.0, 1.0, -1.0,
          "the wing strike's crack: dense rip and boom on the white-out", hit=0.0, sync="picture"),

        # ---------------------------------------------------------------- 3. the fall
        C("SX08", "sfx", W("breakup_01.flac"), BREAK, None, -2.0, 0.0, 0.8, -3.0,
          "[DROP MUSIC] 'The plane breaks apart in the air.' metal shriek, the bang, decompression roar (on the cut to black)",
          hit=0.25, sync="picture"),
        C("A06", "ambience", W("fall_rush_01.flac"), L("f01", "s", 0.35), DARK, -3.0, 0.6, 0.01, -8.0,
          "falling: air rushing past, rising +4 dB through f02-f05; CUT DEAD on 'Everything went dark after that.'", ramp=4.0),

        # ---------------------------------------------------------------- waking: the forest floor
        C("A07", "ambience", W("mx_rain_01.flac"), WAKE, P("d07", "the rain stops", "e", 0.2), -9.0, 2.5, 1.2,
          why="[HOLD: black, then the forest fades in] rain on leaves (Mixkit); stops on 'the rain stops'"),
        C("A08", "ambience", W("frogs_01.flac"), WAKE, L("d07", "e", 1.0), -13.0, 3.0, 2.0,
          why="frogs (real chorus, BigSoundBank #997 CC0) from the first second of the forest"),
        C("A08b", "ambience", W("frogs_01.flac"), L("d03", "s", -0.4), L("d04", "s", 0.2), -12.0, 0.8, 1.5,
          why="'She has heard these frogs and these birds before.' the frogs come forward", offset=17.0),
        C("A09", "ambience", W("mx_insects_night_01.flac"), WAKE, L("d06", "s", -0.5), -15.0, 3.0, 1.5,
          why="insects under the rain (Mixkit)"),
        C("FL02", "foley", W("seat_creak_01.flac"), H("37", "s", 0.05, L("f07", "s", -0.15)), None, -9.0, 0.0, 0.4, 0.0,
          "the cut to the seat row ('upside down beneath the triple seat'): the frame creaks under its own weight",
          fx="metal", pan=0.2, sync="picture"),
        C("FL03", "foley", W("belt_buckle_01.flac"), L("f07", "e", 0.1), None, -11.0, 0.0, 0.3, 0.0,
          "'still tied in by my seat belt.' the belt buckle rattles against the frame", fx="metal", pan=-0.15),

        # ---------------------------------------------------------------- 4. DP1: Christmas morning
        C("A10", "ambience", W("mx_insects_night_01.flac"), L("d06", "s", -0.5), P("d07", "In the morning", "s", 0.3), -8.0, 1.0, 2.5,
          why="'She spends the night beside the seats.' the night insects come up", offset=30.0),
        C("A11", "ambience", W("mx_birds_day_01.flac"), P("d07", "In the morning"), L("t10", "s", -0.4), -12.0, 3.0, 1.5,
          why="Christmas morning: first light, birds; they carry through the lens and the walk", offset=11.0),
        C("W1", "ambience", W("trickle_01.flac"), P("d14", "finds water", "s", -0.2), L("t04", "s", 0.4), -9.0, 1.5, 1.2,
          why="THE WATER MOTIF, first time: a thin trickle ([WATER LINE: A TRICKLE]); alone in the HOLD 2 after d15"),
        C("FL04", "foley", W("steps_leaves_01.flac"), P("d16", "She stands up"), L("l05", "e", 0.5), -16.0, 1.2, 1.5,
          why="'She stands up, and starts to walk beside the water.' slow steps on leaf litter", fx="steps", pan=0.1),

        # ---------------------------------------------------------------- 5. the turn: the walk, the planes
        C("FL05", "foley", W("sandal_taps_01.flac"), P("t01", "taps the ground"), None, -11.0, 0.0, 0.3, -2.0,
          "'She taps the ground ahead with it.' one sandal taps leaf litter (picture: SANDAL_STEP)", fx="steps", pan=0.15, sync="picture"),
        C("FL06", "foley", W("steps_leaves_01.flac"), L("t01", "e", 0.2), L("t05", "s", 0.0), -16.0, 1.0, 0.1,
          why="her steps under the walk pulse; they stop with the music on 'she hears planes'", fx="steps", pan=0.05, offset=9.0),
        C("W2", "ambience", W("creek_01.flac"), L("t04", "s", -0.3), L("h08", "e", 1.2), -8.0, 1.5, 2.5,
          why="'The trickle joins a bigger stream.' the water motif a step louder ([WATER LINE: A CREEK]); fades out as she leaves it (h08)"),
        C("SX09", "sfx", W("plane_pass_01.flac"), L("t07", "s", 1.0), None, -5.0, 0.0, 1.0, -6.0,
          "PLANES: 'On the third day, she hears planes.' a twin-engine far above, closest on 'They fly over', fading over the "
          "canopy through the HOLD 2 (picture: PLANE_CANOPY)", hit=7.5, sync="picture"),
        C("SX10", "sfx", W("plane_pass_02.flac"), L("t08", "s", -0.2), None, -14.0, 0.5, 1.5, -6.0,
          "a second search plane, much further off, behind 'We could see nothing.'", hit=4.0),
        C("FL07", "foley", W("wing_flaps_01.flac"), P("t10", "king vultures", "e", 0.1), None, -13.0, 0.0, 0.5, -3.0,
          "[DROP MUSIC] 'she sees king vultures': heavy wingbeats lifting off", fx="fabric", pan=-0.3),
        C("SX11", "sfx", W("tension_drone_01.flac"), L("t10b", "s", -0.3), L("t11", "e", 0.05), -19.0, 1.5, 0.02, -4.0,
          "'A row of seats. Her mother could be here.' a low drone rises through the BEAT; CUT DEAD on 'not among them' -> forest only "
          "in the HOLD 4", ramp=5.0),
        C("SX12", "sfx", W("plane_far_01.flac"), L("t13", "s", 0.9), None, -13.0, 0.3, 2.0, -4.0,
          "'the planes come less often. Then she cannot hear them at all.' one last faint engine, fading to nothing (picture: the empty sky)",
          hit=3.0, sync="picture"),

        # ---------------------------------------------------------------- 6. the bird
        C("FL08", "foley", W("hoatzin_far_01.flac"), H("69", "s", 0.0, L("h01b", "e", 0.2)), None, -13.0, 0.02, 0.6, -2.0,
          "THE CALL OFF-SCREEN LEFT (#69, ~7:05): a rough, strange call, far, from the left; nothing explained yet",
          fx="bird", pan=-0.75, sync="picture"),
        C("FL09", "foley", W("hoatzin_near_01.flac"), L("h02", "e", 0.45), None, -10.0, 0.02, 0.6, 0.0,
          "[HOLD 3] after 'She stops.': the call again, nearer (still left), clear, before 'Hoatzins.' names it", fx="bird", pan=-0.45),
        C("FL10", "foley", W("thicket_01.flac"), P("h08", "pushes through", "s", -0.1), None, -9.0, 0.05, 0.8, -4.0,
          "'She pushes through the trees, towards the sound.' leaves brush past; through the HOLD 3 (picture: THICKET)", fx="fabric",
          sync="picture"),
        C("FL11", "foley", W("steps_leaves_01.flac"), P("h08", "pushes through", "s", 0.2), L("h09", "s", -0.3), -14.0, 0.6, 0.3,
          why="[HOLD 3: leaves, steps, breath of the forest] her steps, off the water", fx="steps", offset=17.0),
        C("FL12", "foley", W("hoatzin_near_01.flac"), L("h08", "e", 1.0), None, -13.0, 0.02, 0.6, 0.0,
          "the bird ahead now (only the bird and her steps)", fx="bird", pan=-0.1, offset=0.6, rate=(0.97, 0.97)),
        C("W3", "ambience", W("river_wide_01.flac"), H("73", "s", 0.0, L("h09", "s", -0.15)), L("b01", "s", 0.0), -2.0, 0.5, 0.8,
          why="'The trees open. She is standing at a river.' WIDE WATER, LOUD FOR THE FIRST TIME ([WATER LINE: THE RIVER])", sync="picture"),

        # ---------------------------------------------------------------- 7. DP2: the boat
        C("W4", "ambience", W("river_wide_01.flac"), L("b01", "s", -0.6), L("w06b", "e", 1.5), -5.0, 0.6, 2.0,
          why="[DROP MUSIC] [ROOM: the river, wide] the river through the boat, the shelter and the voices (behind the rain)", offset=23.0),
        C("A12", "ambience", W("mx_river_life_01.flac"), L("b01", "s", -0.6), L("b11", "s", 0.0), -13.0, 0.6, 2.0,
          why="river wildlife at dusk (Mixkit)"),
        C("FL13", "foley", W("steps_sand_01.flac"), L("b01", "s", -0.3), L("b02", "e", 0.15), -15.0, 0.8, 0.08,
          why="her slow steps on wet sand; they stop on 'Something is on the bank.'", fx="steps", pan=0.1),
        C("A13", "ambience", W("rain_roof_01.flac"), H("79", "s", 0.0, L("b04", "s", -0.1)), L("b08", "e", 0.2), -15.0, 1.5, 1.0,
          why="'Above it, a shelter.' rain starting on the palm roof (picture: SHELTER_A, dusk)", sync="picture"),
        C("FL14", "foley", W("drips_metal_01.flac"), L("b05", "e", 0.1), None, -14.0, 0.0, 0.5, 0.0,
          "'Inside, an outboard motor.' a few drops tick on its cowling", fx="metal", pan=0.2),
        C("FL15", "foley", W("fuel_can_01.flac"), L("b06", "e", 0.08), None, -11.0, 0.0, 0.4, 0.0,
          "'And fuel.' the metal can (picture: the pan lands on it), a hollow knock and a slosh in the BEAT", fx="metal", pan=0.15,
          sync="picture"),
        C("A14", "ambience", W("mx_rain_01.flac"), L("b08", "e", 0.0), L("b11", "s", 0.2), -10.0, 2.5, 1.0,
          why="[HOLD 3] 'the river runs fast': rain beginning on the water", offset=90.0),
        C("SX13", "sfx", W("tension_drone_01.flac"), L("b09", "s", -0.4), L("b10", "s", -0.02), -18.0, 0.8, 0.02, -3.0,
          "'There is a boat. There is a motor. There is fuel.' a drone rises; CUT DEAD on 'But it belongs to someone else.' (rain and river only)",
          ramp=5.0, offset=11.0),
        C("A15", "ambience", W("rain_roof_01.flac"), L("b11", "s", -0.3), P("b16", "rain comes down hard", "s", 0.0), -12.0, 1.0, 0.6,
          why="back in the shelter: rain on the roof", offset=13.0),
        C("A15b", "ambience", W("mx_rain_01.flac"), L("b11", "s", -0.3), P("b16", "rain comes down hard", "s", 0.0), -14.0, 1.0, 0.6,
          why="the rain outside", offset=140.0),
        C("FL16", "foley", W("fuel_cap_01.flac"), L("b11", "e", 0.12), None, -14.0, 0.0, 0.3, 0.0,
          "'So she does the same.' the can's cap turns (sound only; nothing shown)", fx="metal", pan=0.2),
        C("A16", "ambience", W("rain_roof_01.flac"), P("b16", "rain comes down hard", "s", -0.2), L("w06b", "e", 1.5), -4.0, 1.2, 2.0,
          why="'Then the rain comes down hard.' heavy rain on the roof; [HOLD 5] rain and river, no music", offset=25.0),
        C("A16b", "ambience", W("mx_rain_01.flac"), P("b16", "rain comes down hard", "s", -0.2), L("w06b", "e", 1.5), -6.0, 1.2, 2.0,
          why="heavy rain outside", offset=200.0),
        C("SX14", "sfx", W("thunder_far_02.flac"), P("b16", "hard", "e", 0.3), None, -11.0, 0.2, 2.0, -6.0,
          "thunder rolls with the downpour"),

        # ---------------------------------------------------------------- 8. voices in the rain
        C("FL17", "foley", W("voices_rain_01.flac"), L("w03", "e", 0.08), L("w05", "s", 0.35), -10.0, 0.25, 0.5, -6.0,
          "VOICES IN THE RAIN: 'she hears voices' -> low, unclear men's voices through the rain (never words, never subtitled), "
          "closer through the HOLD 3 after w04", ramp=4.0, pan=-0.15, fx="voices"),
        C("FL18", "foley", W("steps_mud_01.flac"), L("w04", "e", 0.35), L("w05", "s", 0.5), -12.0, 0.6, 0.3,
          why="[HOLD 3] footsteps on wet ground, coming closer (shapes in the doorway)", fx="steps", pan=-0.2),
        C("FL19", "foley", W("wood_steps_01.flac"), P("w05", "step inside", "e", 0.0), None, -13.0, 0.0, 0.4, -3.0,
          "'The men step inside': two steps onto the plank floor", fx="steps", pan=-0.1),
        C("A17", "ambience", W("rain_roof_01.flac"), G("w06b", -0.4), L("w12", "e", 1.0), -14.0, 2.0, 3.0,
          why="the rain eases under the forest workers' scene", offset=41.0),
        C("A18", "ambience", W("mx_insects_night_01.flac"), L("w11", "s", -0.3), L("w13", "s", 0.2), -15.0, 2.0, 1.5,
          why="night: insects", offset=50.0),
        C("FL20", "foley", W("fire_crackle_01.flac"), L("w11", "s", -0.3), L("w13", "s", 0.2), -17.0, 2.0, 1.5,
          why="a small fire under the roof ([HOLD 2: the shelter at night, a low glow])", fx="fabric", pan=0.1),
        C("A19", "ambience", W("river_wide_01.flac"), L("w13", "s", -0.5), L("u01", "s", 0.0), -11.0, 1.5, 3.0,
          why="morning on the river, downriver to town", offset=51.0),
        C("SX15", "sfx", W("outboard_run_01.flac"), P("w13", "by boat", "e", 0.05), L("w14", "s", 0.4), -9.0, 0.0, 2.2, -7.0,
          "'two of them take her down the river, by boat. This time, she gets in.' two pulls on the starter cord, the outboard "
          "catches and carries her away (the motor she would not take, now someone's gift)", pan=0.1),

        # ---------------------------------------------------------------- 9. aftermath
        C("SX16", "sfx", W("smallplane_far_01.flac"), L("a01", "s", 0.2), None, -16.0, 0.8, 2.0, -5.0,
          "'a small plane takes her to the mission base': a single engine, far"),
        C("SX17", "sfx", W("smallplane_start_01.flac"), H("93a", "s", 0.3, P("a05", "fly with him", "s", 0.0)), None, -10.0, 0.0, 1.5, -6.0,
          "'asked the men… to fly with him': the starter whines, the engine coughs and catches (picture: MEN_BOARD)", sync="picture"),
        C("SX18", "sfx", W("smallplane_pass_01.flac"), P("a08", "low over the trees", "s", 0.0), None, -8.0, 0.4, 1.5, -7.0,
          "'he followed her route back, low over the trees': the plane passes low over the canopy; ends at the reveal (G02); real recording, BigSoundBank #2478 CC0", hit=6.5),
        C("SX19", "sting", W("glint_01.flac"), P("a10", "flash of metal", "e", 0.05), None, -11.0, 0.0, 0.5, 0.0,
          "'he saw a flash of metal': a high glint (picture: the glint on the map)", hit=0.02, sync="picture"),
        C("A20", "ambience", W("air_canopy_01.flac"), L("a13", "s", -0.06), L("a15", "e", 0.6), -24.0, 0.15, 2.5,
          why="after the silent reveal: only high air over the canopy, barely there; [HOLD 3: silence] after a15"),

        # ---------------------------------------------------------------- 10. close: the Rewind, the question
        C("SX20", "sfx", W("rewind_04.flac"), LAND, None, -7.0, 0.05, 0.0, -6.0,
          "THE REWIND (#101): tape wind-back + the river reversed, rising to a trickle; the clunk lands on the boat (#102); ducked "
          "under 'Now forget that she lived.'", hit=4.48, sync="picture"),
        C("W5", "ambience", W("river_wide_01.flac"), LAND, L("m01", "s", 0.4), -6.0, 0.05, 3.0,
          why="[ROOM: river] landing on the riverbank: the river (and the rain) until the memorial", offset=8.0, sync="picture"),
        C("A21", "ambience", W("mx_rain_01.flac"), LAND, L("m01", "s", 0.4), -15.0, 0.05, 3.0, why="light rain on the boat", offset=230.0),
        C("SX21", "sfx", W("tension_drone_01.flac"), L("e02", "s", -0.5), L("e06", "s", -0.03), -20.0, 2.0, 0.02, -3.0,
          "'You are seventeen…' a low drone under the question; CUT DEAD on 'Would you take it?' -> river only in the HOLD 3", ramp=5.0,
          offset=4.0),

        # ---------------------------------------------------------------- her body (creator 8 Dec: flies; her struggle, subtle)
        # Breath only, never a voice or a word; low, and the foley voice guard keeps it under the narration.
        C("BR1", "foley", W("breath_wake_01.flac"), H("37", "s", 0.6, L("f06b", "s", 0.5)), None, -17.0, 0.0, 0.4, 0.0,
          "under the seats: two shaky, shallow breaths (she is alive)", hit=0.1, pan=0.1, sync="picture"),
        C("BR2", "foley", W("breath_strain_01.flac"), H("39", "s", 0.3, L("f08", "s", -0.3)), L("f11", "s", -0.2), -20.0, 1.2, 1.0, 0.0,
          "her POV on the forest floor: laboured breathing under the heartbeat picture", sync="picture"),
        C("BR3", "foley", W("breath_effort_01.flac"), P("d16", "She stands up", "s", 0.3), None, -17.0, 0.0, 0.3, 0.0,
          "'She stands up': one pushed exhale", hit=0.1),
        C("BR4", "foley", W("breath_strain_01.flac"), P("h08", "pushes through", "s", 0.0), L("h09", "s", -0.3), -20.0, 0.8, 0.4, 0.0,
          "pushing through the thicket: her breath with the leaves", offset=5.0),
        C("BR5", "foley", W("breath_strain_01.flac"), H("80", "s", 0.2, L("b07", "s", 0.0)), L("b08", "s", 0.0), -17.0, 0.6, 0.8, 0.0,
          "she staggers up the sand to the boat: ragged breathing", offset=9.0, sync="picture"),
        # creator 8 Dec (2): "can't hear the fly sound properly" -- moved from foley (9 dB voice guard) to the sfx layer, louder
        C("FLY1", "sfx", W("flies_02.flac"), H("80", "s", 1.5, L("b07", "s", 1.5)), L("b08", "s", 0.3), -7.0, 1.0, 1.0, -2.0,
          "'maggots in the wound': flies around her (nothing shown)", pan=0.2, sync="picture"),
        C("FLY2", "sfx", W("flies_01.flac"), H("83", "s", -0.5, L("b11", "s", -0.6)), L("b12", "e", 0.5), -2.0, 0.4, 1.2, -1.0,
          "the fuel and the wound: flies circling close, clearly heard (picture: WOUND_FUEL)", offset=4.0, sync="picture"),
        C("BR6", "foley", W("breath_pain_01.flac"), H("83", "s", 1.8, L("b11", "s", 1.7)), None, -15.0, 0.0, 0.4, 0.0,
          "the fuel hits her arm: a sharp inhale through the teeth, a shaking exhale (picture: WOUND_FUEL ~2 s)", hit=0.05, sync="picture"),

        # ---------------------------------------------------------------- coda
        C("W6", "ambience", W("trickle_01.flac"), L("z05", "s", -0.8), END, -9.0, 2.0, 12.0,
          why="THE WATER MOTIF, last time: the trickle under her last words, fading under the end screen, then silence", offset=7.0),
    ]
    # music slots (composed in music/compose_score.py; the cue carries its own fades)
    M = [
        ("MUS1", "promise", L("c07", "s", -0.45), L("p03", "e", 0.36),
         "after the silence: low strings and pad, the lessons theme's first notes; swells into the title and is cut by the sting"),
        ("MUS2", "panguana", L("s01", "s", -0.7), L("s10", "e", 0.1),
         "[MUSIC IN: air] the parents, Panguana: the lessons theme on piano in the pauses; CUT on 'You will hear it again.'"),
        ("MUS3", "warning", L("s11", "s", -0.3), L("s18", "s", -0.1),
         "Lima, the booking, the father's warning: sparse low cello, a dark cluster in the BEAT after 'He had a reason.'"),
        ("MUS4", "flight", L("s18", "s", -0.4), L("s23", "e", 0.05),
         "[MUSIC IN: pulse] the flight: low ostinato quickening, tremolo strings rising into the storm; CUT DEAD on 'Now it's all over.'"),
        ("MUS5", "christmas", L("d01", "s", -0.8), L("d15", "e", 0.5),
         "[MUSIC IN: air, very low] Christmas morning: sub pad and high strings; the theme fragment after 'as her father taught her'; "
         "out on 'not the only one alive' (the trickle alone in the HOLD)"),
        ("MUS6", "lens", L("l02", "s", -0.5), G("l07", -0.25),
         "the lens: a restrained piano pulse; the lessons theme complete under 'Her father had given her one'"),
        ("MUS7", "walk", L("t01", "s", -0.5), L("t05", "s", -0.05),
         "[MUSIC IN: pulse, low] THE WALK: a low pizzicato pulse and a soft heartbeat drum; STOPS DEAD on 'she hears planes'"),
        ("MUS8", "abandoned", L("t12", "s", -0.2), G(("t15b", "t15"), -0.2),
         "[MUSIC IN: air, thin] 'She walks on.' thin high strings, a low C under 'already dead'; rings into the chapter HOLD"),
        ("MUS9", "lessons", L("h03", "s", -0.3), L("h08", "e", 0.05),
         "'Hoatzins.' the two lessons: cello (her father) and piano (her mother) answer each other; CUT on 'towards the sound' ([DROP MUSIC])"),
        ("MUS10", "river", L("h10", "s", -0.4), G("h12", -0.2),
         "'Her father gave her the water. Her mother gave her the river.' the lessons theme complete, warm; darkens on 'called off'"),
        ("MUS11", "warm", L("w08", "s", -0.6), L("u01", "e", 1.2),
         "[MUSIC IN: air, warm for the first time] the forest workers: warm strings; the walk pulse returns as forward motion on the boat"),
        ("MUS12", "father", L("a01", "s", -0.6), G("a23", -0.2),
         "[MUSIC IN: low] her father, then the airline: low strings, the theme fragment in the BEAT after 'she sees her father'"),
        ("MUS13", "search", L("a04", "s", -0.4), REVEAL,
         "the wreck: the walk pulse returns (callback) as the plane retraces her route, building; CUT DEAD at the reveal (G02)"),
        ("MUS14", "coda", L("z02", "s", -0.6), L("z05", "e", 3.0),
         "[MUSIC IN: air] the coda: the lessons theme a last time, piano over a low pad; resolves; the trickle remains"),
    ]
    for cid, slug, a, b, why in M:
        cues.append(C(cid, "music", f"score/{cid}_{slug}.wav", a, b, -6.0, 0.0, 0.0, None, why))
    keys = dict(END=END, COLD_CUT=COLD_CUT, BREAK=BREAK, DARK=DARK, WAKE=WAKE, REVEAL=REVEAL, LAND=LAND,
                REVEAL_END=L("a13", "s", -0.06), G03_START=H("97b", "s", 0.0, L("a17b", "e", 2.0)),
                G03_END=H("101", "s", 0.0, L("e01", "s", -0.1)), MEMORIAL=L("m01", "e", 0.15), MEMORIAL_END=G("m01", -0.35),
                PLANES=L("t05", "s"), CALL=H("69", "s", 0.0, L("h01b", "e", 0.2)))
    return cues, keys


def build(out=HERE / "cue_sheet.csv", argv=None):
    tl = Timeline(argv=argv)
    cues, keys = design(tl)
    rows, missing, nofile = [], [], []
    for c in cues:
        s = c["start"].resolve(tl)
        e = c["end"].resolve(tl) if c["end"] is not None else None
        if s is None or (c["end"] is not None and e is None):
            missing.append(c["cue_id"])
            continue
        f = c["file"]
        if f and c["end"] is None:      # one-shot
            p = path(f)
            if p.exists():
                n = sf.info(str(p)).duration
            else:
                n = DEFAULT_LEN + c["offset"]
                nofile.append(f)
            s -= c["hit"]
            e = s + (c["dur"] if c["dur"] else (n - c["offset"]) / c["rate"][0])
        off = c["offset"]
        if s < 0:
            off += -s
            s = 0.0
        loop = c["loop"] if c["loop"] is not None else (c["end"] is not None and c["layer"] not in ("music", "gate"))
        duck = c["duck"] if c["duck"] is not None else DUCK[c["layer"]]
        rows.append(dict(cue_id=c["cue_id"], start_s=f"{s:.3f}", end_s=f"{e:.3f}", layer=c["layer"], file=f, gain_db=f"{c['gain']:.1f}",
                         fade_in_s=c["fin"], fade_out_s=c["fout"], duck_db=f"{duck:.1f}", file_offset_s=f"{off:.3f}",
                         loop="yes" if loop else "no", ramp_db=f"{c['ramp']:.1f}", fx=c["fx"], pan=f"{c['pan']:.2f}",
                         rate_start=f"{c['rate'][0]:.3f}", rate_end=f"{c['rate'][1]:.3f}", sync=c["sync"],
                         start_anchor=repr(c["start"]), end_anchor=repr(c["end"]) if c["end"] is not None else "(one-shot)", why=c["why"]))
    rows.sort(key=lambda r: float(r["start_s"]))
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    kt = {k: round(v.resolve(tl), 3) for k, v in keys.items()}
    kt["_narration"] = dict(timeline=str(tl.path), wav=str(tl.wav), version=tl.version, narration_end=round(tl.narration_end, 3),
                            edl_in_step=tl.edl_ok)
    (HERE / "key_times.json").write_text(json.dumps(kt, indent=1), encoding="utf-8")
    for wmsg in tl.warnings:
        print("WARNING:", wmsg)
    print(f"{out.name}: {len(rows)} cues ({tl.path.name}, narration {tl.narration_end:.2f} s, programme {kt['END']:.2f} s)"
          + (f"; MISSING anchors: {missing}" if missing else "")
          + (f"; {len(set(nofile))} one-shot files not made yet (run make_sfx.py, then cues.py again)" if nofile else ""))
    return rows, tl, kt


if __name__ == "__main__":
    build(HERE / sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else HERE / "cue_sheet.csv", argv=sys.argv)
