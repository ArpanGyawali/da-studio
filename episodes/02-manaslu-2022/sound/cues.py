"""Cue design for episode 02 (Manaslu 2022), anchored to the narration (line ids / phrases), not to fixed
times, so it re-times itself whenever a line is re-rendered.  -> cue_sheet.csv

    PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python
    $PY cues.py                    # cue_sheet.csv from ../voice/full/timeline_AP.csv
    $PY cues.py --edl ../edit/edl.json   # (not built yet) snap picture-synced hits to the EDL

File prefixes: gen/ = this episode's procedural SFX (make_sfx.py, in BULK/sfx_gen), ep01/ = episode 01's
procedural library (episodes/01-everest-1996/sound/sfx/gen), rec/ = episode 01's CC0 recordings
(episodes/01-everest-1996/sound/sfx/rec), score/ = this episode's composed cues (music/compose_score.py).

Layers -> stems: ambience (wind, room, air floor) -> ambience; foley, radio, sting, sfx (pulse, rumble)
-> sfx; music -> music. layer "gate" = a window where EVERY stem, the narration bed included, is cut to
digital zero (the fall's HOLD, the signal drop's dropout).

Gain staging (mix.py): narration -16 LUFS; beds are -23 LUFS files; duck_db is how far a cue drops under
speech (narration or her WEF voice). PICTURE SYNC: every cue whose `sync` column says "picture" is placed
from narration timing only; re-sync it to the edit (see README "Re-sync after picture lock").
"""
import csv
import json
import sys
from pathlib import Path

import soundfile as sf

from narr02 import A, T, Timeline

HERE = Path(__file__).resolve().parent
EP01 = HERE.parents[1] / "01-everest-1996" / "sound"
BULK = Path("/data/gpfs/projects/punim0406/da_render/ep02_sound")
ROOTS = {"gen/": BULK / "sfx_gen", "ep01/": EP01 / "sfx" / "gen", "rec/": EP01 / "sfx" / "rec", "score/": BULK / "score"}
TAIL = 21.0   # mix runs 21 s past the end of the narration master unless edit/edl.json gives programmeEnd (then it ends there)
EDL = HERE.parent / "edit" / "edl.json"


def hit(name):
    """v4: a picture moment of an AI clip (edit/build_edl_v4.py `hits`: the binding lever, the hammer, the gate)."""
    h = json.loads(EDL.read_text()).get("hits", {}) if EDL.exists() else {}
    if name not in h:
        raise SystemExit(f"picture hit {name!r} missing from edit/edl.json (run build_edl_v4.py)")
    return T(h[name])


def programme_end(tl):
    if EDL.exists():
        return float(json.loads(EDL.read_text())["programmeEnd"])
    return tl.total + TAIL

DUCK = {"ambience": -12.0, "foley": -4.0, "radio": -3.0, "sting": 0.0, "sfx": -5.0, "music": -10.0, "gate": 0.0}
FIELDS = ["cue_id", "start_s", "end_s", "layer", "file", "gain_db", "fade_in_s", "fade_out_s", "duck_db", "file_offset_s",
          "loop", "ramp_db", "fx", "pan", "rate_start", "rate_end", "sync", "start_anchor", "end_anchor", "why"]


def path(f):
    for k, root in ROOTS.items():
        if f.startswith(k):
            return root / f[len(k):]
    return HERE / f


def rec(prefix):
    hits = sorted((EP01 / "sfx" / "rec").glob(prefix + "*"))
    return "rec/" + hits[0].name


def C(cid, layer, file, start, end=None, gain=0.0, fin=0.5, fout=1.0, duck=None, why="", hit=0.0, offset=0.0,
      loop=None, ramp=0.0, fx="", pan=0.0, rate=(1.0, 1.0), dur=None, sync="narration"):
    """hit: seconds into the file that land on `start` (a sting's impact, a binding's latch). dur: one-shot
    length. sync: 'narration' or 'picture' (= re-sync to the edit)."""
    return dict(cue_id=cid, layer=layer, file=file, start=start, end=end, gain=gain, fin=fin, fout=fout, duck=duck,
                why=why, hit=hit, offset=offset, loop=loop, ramp=ramp, fx=fx, pan=pan, rate=rate, dur=dur, sync=sync)


def L(lid, edge="s", off=0.0):
    return A(lid, edge, off)


def design(tl):
    global END
    END = programme_end(tl)
    W = "gen/wind_{}_01.flac"
    breath = rec("breath_gasmask_gp5")
    heli = rec("heli_flyby_close")
    heli2 = rec("heli_uh1_approach")
    tent = rec("tent_fabric_heavywind")
    clink = rec("gear_climbing_clink")
    c00 = tl.by_id["c00"]["end"]
    SD = c00 + 0.04                                  # signal drop starts 40 ms after her first clip ends
    k15e = tl.by_id["k15"]["end"]
    SPECK = k15e + 0.5                               # [HOLD 3] = 3 s + 0.5 s either side: the speck's first frame
    HOLD_END = tl.by_id["f01"]["start"] - 0.5
    STING2 = tl.by_id["f06"]["end"] + 0.32           # split-map build
    STING1 = tl.by_id["p02"]["end"] + 0.22           # title card
    cues = [
        # ---------------------------------------------------------------- floor + gates
        C("F01", "ambience", "ep01/altitude_silence_02.flac", T(0), T(END), -27.0, 1.0, 4.0, 0.0,
          "air floor: faint low air under everything, so a cut to 'quiet' is never dead (except the two gates)"),
        C("G01", "gate", "", T(SD + 0.42), T(SD + 0.95), why="SIGNAL DROP dropout: every stem (narration bed too) at digital zero; "
          "picture: image break-up frames run from the burst to here", sync="picture"),
        C("G02", "gate", "", T(SPECK), T(HOLD_END), why="THE FALL: total silence from the speck's first frame through the HOLD "
          "(narration room bed cut as well); the loudest moment of the film", sync="picture"),

        # ---------------------------------------------------------------- 1. cold open
        C("RD01", "radio", "gen/radio_signal_drop_01.flac", T(SD), None, -7.0, 0.0, 0.0, 0.0,
          "MOTIF: after her first WEF clip, a radio signal drop: static burst with stutter, hard cut to zero (G01), faint re-acquire",
          sync="picture"),
        C("A01", "ambience", W.format("summit"), T(SD + 0.95), L("c08", "e", 1.0), -1.0, 0.6, 1.4,
          why="out of the dropout: high-altitude summit wind under the cold open ([ROOM: high-altitude wind])"),
        C("A02", "ambience", W.format("high"), L("c08", "e", 0.2), T(STING1 + 0.4), -2.0, 1.2, 0.3,
          why="promise: the wind steps back a little; cut on the title sting"),
        C("FL01", "foley", "gen/ski_binding_01.flac", hit("binding1"), None, -9.0, 0, 0, 0.0,
          "picture (v4): 'And then, she clicked into her skis.' the latch on SKI_BINDING's heel lever snapping down (0.5x), in the pause after the line",
          hit=0.23, fx="metal", pan=0.15, sync="picture"),
        C("ST01", "sting", "gen/sting_title_01.flac", T(STING1), None, -6.0, 0, 0, 0.0,
          "[STING] 1 of 2: title card DECISION ALTITUDE / MANASLU 2022 (reverse swell, sub hit on D, cold harmonics)", hit=1.2, sync="picture"),

        # ---------------------------------------------------------------- 2. setup + re-hook
        C("A03", "ambience", W.format("bc"), T(STING1 + 0.6), L("r08", "e", 0.5), -6.0, 3.0, 2.0,
          why="setup (her life, Telluride, Chamonix, failures): thin base-camp air only"),
        C("A04", "ambience", W.format("slope"), L("r08", "e", -0.5), L("r13", "e", 1.4), -2.0, 2.0, 1.2,
          why="'four hundred people cannot climb a knife-edge without a rope': the wind thickens with the fixers' climb; "
          "'But the snow did not stop.' lands in wind alone"),
        C("FL02", "foley", "gen/crampons_walk_group_01.flac", L("r11", "s", 0.0), L("r12", "e", 0.6), -17.0, 1.5, 1.5,
          why="Yukta's team on the summit ridge at night in waist-deep snow: a rope team's crampons, far and low", fx="steps", pan=-0.2, offset=4.0),
        C("FL03", "foley", "gen/rope_carabiner_03.flac", L("r12", "e", 0.15), None, -10.0, 0, 0, 0.0,
          "'Now a rope ran all the way to the top.' a rope pulled through a carabiner in the BEAT", fx="metal", pan=0.2),

        C("SX02", "sfx", "gen/avalanche_rumble_distant_01.flac", hit("serac_break"), None, -21.0, 0.3, 0, -6.0,
          "picture (v4): 'avalanches cause nearly half of all deaths': SLOPE_RELEASE's serac breaks; a distant rumble, low under the words",
          sync="picture"),

        # ---------------------------------------------------------------- v5 brand devices (picture marks from edit/edl.json)
        C("PG01", "foley", "gen/page_turn_01.flac", hit("lens_in_1"), None, -11.0, 0, 0, -2.0,
          "picture (v5): THE LENS opens, the notebook page slides in (lens 1)", fx="fabric", pan=0.2, sync="picture"),
        C("PG02", "foley", "gen/page_turn_rev_01.flac", hit("lens_out_1"), None, -12.0, 0, 0, -2.0,
          "picture (v5): THE LENS closes, the page slides away (the page sound reversed), lens 1", fx="fabric", pan=-0.2, sync="picture"),
        C("PG03", "foley", "gen/page_turn_01.flac", hit("lens_in_2"), None, -11.0, 0, 0, -2.0,
          "picture (v5): THE LENS opens after the ad (lens 2)", fx="fabric", pan=0.2, sync="picture"),
        C("PG04", "foley", "gen/page_turn_rev_01.flac", hit("lens_out_2"), None, -12.0, 0, 0, -2.0,
          "picture (v5): THE LENS closes onto Samdo (lens 2)", fx="fabric", pan=-0.2, sync="picture"),
        C("RW01", "sfx", "gen/tape_rewind_01.flac", hit("rewind"), None, -10.0, 0.05, 0, -7.0,
          "picture (v5): THE REWIND, a tape / radio wind-back under 'So forget how you know this morning ends.', the clunk on the "
          "landing at Camp 3 (ducked under the words)", sync="picture"),

        # ---------------------------------------------------------------- 3. decision point 1
        C("A05", "ambience", W.format("slope"), L("r13", "e", 0.8), L("d05", "e", 1.0), 0.0, 1.0, 1.5,
          why="three feet of new snow, 120 people turn back, the slope between C3 and C4: heavy wind"),
        C("FL04", "foley", "gen/crampons_walk_slow_01.flac", L("d04", "s", 0.0), L("d05", "e", 0.15), -16.0, 1.5, 0.12,
          why="Nelson and Morrison on the slope between Camp 3 and Camp 4; steps stop dead on 'And they stopped.'", fx="steps", pan=0.15),
        C("A06", "ambience", W.format("bc"), L("d05", "e", 0.6), L("d25", "e", 1.8), -5.0, 2.0, 1.2,
          why="base camp: calm air (her post, the forecast, the teams getting ready)"),

        # ---------------------------------------------------------------- mid-roll 1 restart, lens 1
        C("A07", "ambience", W.format("slope"), L("m01", "s", -0.4), L("l01", "s", 0.5), -4.0, 0.4, 1.5,
          why="'Almost everyone.' a gust of the high camps"),
        C("A08", "ambience", W.format("bc"), L("l01", "s", 0.0), L("u03", "e", 0.6), -11.0, 2.0, 1.0,
          why="lens 1: lighter; just a breath of air under the curious music"),

        # ---------------------------------------------------------------- 4. the turn: 26 Sep
        C("A09", "ambience", W.format("high"), L("u03", "e", 0.3), L("t14", "s", 0.6), 0.0, 0.8, 1.5,
          why="[DROP MUSIC] [ROOM: wind] the 26th: high wind, thicker than any before it"),
        C("FL05", "foley", "gen/crampons_walk_group_01.flac", L("t02", "s", -0.3), L("t13", "e", 1.5), -12.0, 1.0, 1.5,
          why="the rope-fixing team climbing to the top again (four of them, staggered and panned)", fx="steps", pan=-0.1),
        C("FL06", "foley", "gen/rope_carabiner_02.flac", L("t10", "e", 0.06), None, -8.0, 0, 0, 0.0,
          "'They fix new ropes.' rope through a carabiner in the pause (v5: real fixers footage on screen, no AI action to sync)",
          fx="metal", pan=-0.3),
        C("FL07", "foley", "gen/carabiner_click_01.flac", L("t11", "e", 0.12), None, -9.0, 0, 0, 0.0,
          "'One line for going up.' a gate clicks shut", fx="metal", pan=-0.35),
        C("FL08", "foley", "gen/carabiner_click_02.flac", L("t12", "e", 0.12), None, -9.0, 0, 0, 0.0,
          "'One line for coming down.' a second gate", fx="metal", pan=0.35),
        C("A10", "ambience", W.format("slope"), L("t14", "s", -0.4), L("t15", "s", 0.2), -2.0, 1.0, 1.2,
          why="'Lower down, at Camp 3': the wind drops by an altitude"),
        C("FL09", "foley", tent, L("t14", "s", 0.3), L("t14", "e", 0.8), -15.0, 1.2, 1.2,
          why="the guide who keeps his team at Camp 3: tent fabric in wind", fx="fabric", pan=0.25),
        C("RS01", "radio", "ep01/radio_squelch_open_02.flac", L("t15", "s", -0.75), None, -24.0, 0, 0, 0.0,
          "MOTIF (faint): squelch as the summit-day altimeter appears", sync="picture"),
        C("RS02", "radio", "ep01/radio_squelch_close_03.flac", L("t15", "s", -0.42), None, -26.0, 0, 0, 0.0,
          "squelch tail of the altimeter cue", sync="picture"),
        C("A11", "ambience", W.format("summit"), L("t15", "s", -0.6), T(SPECK), -1.5, 1.5, 0.0,
          why="'But higher up': summit-ridge wind (the thickest of the film), rising +2.5 dB through DP2 into the fall, cut dead at the speck",
          ramp=2.5),
        C("FL10", "foley", "gen/crampons_walk_slow_01.flac", L("t15", "s", 0.0), L("t16", "e", 0.6), -14.0, 0.8, 1.0,
          why="Nelson and Morrison keep climbing; crampons stop on the summit", fx="steps", pan=0.1, offset=11.0),
        C("FL11", "foley", breath, L("t15", "s", 0.6), T(SPECK), -21.0, 3.0, 0.0,
          why="breath under masks on 26 Sep: low, never over the narration (voice guard), cut at the speck", fx="breath", pan=-0.1, rate=(0.95, 1.08)),
        C("FL12", "foley", "ep01/oxygen_regulator_breath_loop_01.flac", L("t16", "s", 0.0), T(SPECK), -21.0, 3.0, 0.0,
          why="second mask (the regulator click and hiss), opposite side, cut at the speck", fx="breath", pan=0.35, rate=(1.0, 1.06)),
        C("PU01", "sfx", "gen/pulse_build_01.flac", L("t15", "s", -0.3), T(SPECK), -16.0, 2.0, 0.0, -7.0,
          "a slow low pulse, heartbeat-like, building 50 -> 66 bpm and +3 dB through the summit morning into the fall; cut dead at the speck",
          ramp=3.0),

        # ---------------------------------------------------------------- 5. decision point 2
        C("FL13", "foley", "gen/carabiner_click_03.flac", A("clip into the brand-new ropes", "s", 0.35), None, -12.0, 0, 0, 0.0,
          "'They can clip into the brand-new ropes': a gate, low under the line", fx="metal", pan=-0.25),
        C("FL14", "foley", "gen/ski_binding_02.flac", L("k03", "e", 0.12), None, -9.0, 0, 0, 0.0,
          "'Or they can click into their skis right here, on the true summit.' a binding in the pause", hit=0.23, fx="metal", pan=0.2),
        C("FL15", "foley", "gen/carabiner_click_01.flac", L("k12", "s", -0.45), None, -10.0, 0, 0, 0.0,
          "'Unclipping from them…' a gate opens in the pause before the line", fx="metal", pan=0.25, rate=(0.92, 0.92)),
        # edit v3: the two-skier ridge sequence (N1): a gate unclips on the cut to the pair, a binding is checked in the pause
        C("FL21", "foley", "gen/carabiner_click_03.flac", L("k12a", "s", -0.3), None, -13.0, 0, 0, 0.0,
          "picture: the cut to the two skiers on the ridge (N1 'Below her skis…'): a gate unclips, low", fx="metal", pan=-0.3,
          rate=(0.94, 0.94), sync="picture"),
        C("FL22", "foley", "gen/carabiner_click_01.flac", hit("pair_harness"), None, -13.0, 0, 0, -3.0,
          "picture (v4): RIDGE_PAIR, the lead skier's hand goes to his harness: a gate, low", fx="metal",
          pan=0.3, rate=(0.95, 0.95), sync="picture"),
        C("FL25", "foley", rec("steps_hardsnow_crunch"), hit("anchor_crampon"), None, -17.0, 0.02, 0.3, -4.0,
          "picture (v4): ANCHOR_BOOTS use 2, the crampon settles beside the anchor ('right at her boots')", fx="steps", pan=0.25, dur=0.8,
          sync="picture"),
        C("FL16", "foley", "gen/ski_binding_01.flac", hit("binding2"), None, -9.0, 0, 0, -2.0,
          "picture (v4): '…from climbing to skiing…' (Morrison) SKI_BINDING use 2, the lever snaps down at 0.5x mid-quote", hit=0.23,
          fx="metal", pan=-0.15, rate=(0.97, 0.97), sync="picture"),

        # ---------------------------------------------------------------- the fall (G02 gate = total silence)
        C("RM01", "ambience", "ep01/roomtone_01.flac", T(HOLD_END), L("f06", "e", 0.35), -12.0, 0.9, 0.3, 0.0,
          why="after the silence: room tone only under Morrison's words, his search sentence (moved here, v5.4) and the HOLD 2 ([DROP MUSIC])"),
        C("RF01", "radio", "ep01/radio_squelch_open_03.flac", L("f03b", "s", -0.55), None, -31.0, 0, 0, 0.0,
          "v5.4 N2 'About fifteen minutes later, her expedition company gets the call.': one faint, distant squelch before the line "
          "(the radio motif as the call; nothing else in the fall)", pan=-0.4, sync="picture"),

        # ---------------------------------------------------------------- 6. the same hour
        C("ST02", "sting", "gen/sting_split_01.flac", T(STING2), None, -5.0, 0, 0, 0.0,
          "[STING] 2 of 2: the split-map build (two slab cracks, left then right, a thousand metres apart)", hit=0.6, sync="picture"),
        C("A12", "ambience", W.format("slope"), T(STING2 + 0.3), L("h07", "e", 1.0), -3.0, 1.5, 1.5,
          why="C3-C4: the slope where Sherpas and climbers carry loads"),
        C("SX01", "sfx", "gen/avalanche_rumble_distant_01.flac", L("h02", "e", 0.25), None, -13.0, 0, 0, -6.0,
          "picture: the cut to the real 26 Sep release (Mountaineer Sandip) after 'another slope breaks': a distant rumble, far below, no crack",
          sync="picture"),
        C("FL17", "foley", "gen/shovel_snow_01.flac", L("h06", "e", 0.05), None, -14.0, 0.05, 1.5, -3.0,
          "'The climbers nearby start digging.'", fx="steps", pan=0.2),
        C("A13", "ambience", W.format("bc"), L("h08", "s", -0.8), L("a10", "e", 0.0), -6.0, 1.5, 0.3,
          why="base camp: the Kathmandu Post, Anup Rai's story; out before the crackle"),
        C("FL18", "foley", heli, L("a05", "s", -1.2), L("a09", "e", 2.6), -11.0, 2.0, 2.4,
          why="'Helicopters are close… It cannot.' v4: Pasang Rinzee's real rescue-flight footage is on screen, so the rotor is "
          "closer (+5 dB) and carries the picture with the wind; still ducked under the words",
          fx="heli_far", offset=11.5, rate=(0.98, 0.98)),
        C("RC01", "radio", "gen/radio_crackle_hard_01.flac", L("a11", "s", -0.6), None, -6.0, 0, 0, 0.0,
          "MOTIF: a hard crackle into 'Anup is unconscious.' (ends before the first word)", dur=0.55),
        C("RC02", "radio", "ep01/radio_static_bed_02.flac", L("a11", "s", -0.05), L("a11", "e", 0.06), -21.0, 0.03, 0.04, 0.0,
          why="thin static under the words, then a dead stop into the [BEAT 2]"),
        C("RC03", "radio", "ep01/radio_static_bed_02.flac", L("a12", "s", -0.08), L("a12", "e", 0.1), -25.0, 0.1, 0.25, 0.0,
          why="'We are preparing to rescue…' the same message, fainter", offset=7.0),
        C("A14", "ambience", W.format("bc"), L("a13", "s", -0.6), L("z02", "e", 1.8), -8.0, 1.5, 1.5,
          why="aftermath: low air"),

        # ---------------------------------------------------------------- lens 2, the search
        C("A15", "ambience", W.format("bc"), L("n02", "s", -0.9), L("n11", "e", 0.8), -12.0, 2.0, 1.0, why="lens 2: lighter"),
        C("A16", "ambience", W.format("high"), L("q03a", "s", -0.8), L("q03b", "e", 1.0), -3.0, 1.5, 2.0,
          why="'He skied down to base camp' (v5.4: the search now opens here)"),
        C("RT01", "radio", "gen/radio_transmission_distant_01.flac", L("q03a", "s", -1.0), L("q03b", "s", 0.4), -13.0, 2.5, 1.0, -6.0,
          "MOTIF: a distant transmission bed as the search begins (keyed static, unintelligible, far away)"),
        C("RT02", "radio", "gen/radio_transmission_distant_01.flac", L("q03b", "s", -0.6), L("q09", "e", 0.4), -9.0, 1.0, 1.4, -8.0,
          "'Their Sherpa team radioed the news': the transmissions come a little closer, then stop on 'They found her.'", offset=17.0),
        C("A17", "ambience", W.format("slope"), L("q03b", "e", 0.0), L("q09", "e", 1.2), -5.0, 2.0, 1.5, why="the search"),
        C("FL19", "foley", heli2, A("a pilot flew", "s", -0.2), L("q08", "e", 1.4), -17.0, 1.5, 1.8,
          why="'a pilot flew Morrison and a Sherpa search team high onto the mountain': a helicopter, distant", fx="heli_far", offset=46.0),
        C("A18", "ambience", W.format("bc"), L("w12", "s", -0.5), L("w14", "e", 0.8), -9.0, 2.0, 1.0,
          why="'And Manaslu?' 2026: the mountain's air again, low under the music"),

        # ---------------------------------------------------------------- 7. close + memorial
        C("A19", "ambience", W.format("close"), L("w14", "e", 0.2), L("x05", "s", 0.4), -3.0, 1.5, 1.5,
          why="[DROP MUSIC] [ROOM: wind] the close: stripped to wind"),
        C("A20", "ambience", W.format("slope"), L("x05", "s", -0.4), L("x14", "s", 0.0), -4.0, 1.5, 0.8,
          why="'Put yourself at Camp 3': the Camp 3 wind, around the viewer"),
        C("FL20", "foley", clink, L("x11", "e", 0.1), None, -16.0, 0.05, 0.6, 0.0,
          "'Your skis are strapped to your pack.' a small gear shift", fx="metal", pan=0.3, dur=1.2),
        C("A21", "ambience", W.format("close"), L("x14", "s", -0.6), T(END), -3.0, 1.0, 5.0,
          why="'What would you have done?' then HOLD 3, wind only (rises in the hold); low under the subscribe line and memorial; "
          "the only sound under her last WEF line; fades through the end screen"),
    ]
    # music slots (composed in music/compose_score.py; anchors = the slot; the cue carries its own fades)
    M = [
        ("MUS1", "coldopen", L("c05", "s", -0.25), T(STING1 + 1.2), "cold open + promise: the cold Manaslu theme over a D drone; ends on the title sting"),
        ("MUS2", "setup", L("s01", "s", -0.8), L("r08", "e", 0.6), "[MUSIC IN: air] setup + re-hook: airy, then the cold theme at 'Mountain of the Spirit'"),
        ("MUS3", "fixers", L("r09", "s", -0.35), L("r12", "e", 1.3), "the rope fixers: first statement of the warm human theme (solo cello)"),
        ("MUS4", "lookingup", L("d15", "s", -1.2), L("d25", "e", 0.5), "base camp, looking up: tension builds, music STOPS in the BEAT 2, re-enters on 'And she goes back up', unresolved into mid-roll 1"),
        ("MUS5", "lens1", L("l01", "s", -0.5), L("u03", "e", 0.35), "lens 1: lighter and curious (pizzicato, piano, vibraphone); turns dark on 'Now, back to Camp Three'"),
        ("MUS6", "summit", L("t15", "s", -0.6), T(SPECK), "[MUSIC IN: pulse] summit morning: cold harmonics and a low drone over the heartbeat; low sub pad only from k13; CUT at the speck"),
        ("MUS7", "tension", T(STING2), L("h12", "e", 0.8), "[MUSIC IN: tension] the same hour: low tremolo strings, a heavy slow figure under 'weight'"),
        ("MUS8", "anup", L("a01", "s", -0.6), L("a10", "e", 0.0), "Anup Rai as he lived: the warm theme, piano and cello; out before the crackle"),
        ("MUS9", "anup2", L("a13", "e", 0.4), L("z02", "e", 0.6), "after 'Anup Rai dies on the mountain': the warm theme in sorrow; a question chord into mid-roll 2"),
        ("MUS10", "lens2", L("n02", "s", -0.9), L("n11", "e", 1.2), "lens 2: light and curious, a different colour from lens 1 (harp, piano, clarinet)"),
        ("MUS11", "sorrow", L("w01", "s", -0.7), L("w14", "e", 1.0), "[MUSIC IN: sorrow] what changed: cello; the warm theme for Lalita Rai and Yukta Gurung; the cold theme for 2026"),
        ("MUS12", "memorial", L("o01", "s", -0.5), L("o09", "s", -0.15), "memorial: warm theme + the channel motif complete in D; gone before her last WEF line (no music under her voice)"),
    ]
    for cid, slug, a, b, why in M:
        cues.append(C(cid, "music", f"score/{cid}_{slug}.wav", a, b, -6.0, 0.0, 0.0, None, why))
    return cues, dict(END=END, SD=SD, SPECK=SPECK, HOLD_END=HOLD_END, STING1=STING1, STING2=STING2)


def build(out=HERE / "cue_sheet.csv"):
    tl = Timeline()
    cues, keys = design(tl)
    rows, missing = [], []
    for c in cues:
        s = c["start"].resolve(tl)
        e = c["end"].resolve(tl) if c["end"] is not None else None
        if s is None or (c["end"] is not None and e is None):
            missing.append(c["cue_id"])
            continue
        f = c["file"]
        if f and c["end"] is None:      # one-shot
            n = sf.info(str(path(f))).duration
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
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    (HERE / "key_times.json").write_text(json.dumps({k: round(v, 3) for k, v in keys.items()}, indent=1))
    print(f"{out.name}: {len(rows)} cues (narration {tl.total:.2f} s)" + (f"; MISSING anchors: {missing}" if missing else ""))
    return rows, tl, keys


if __name__ == "__main__":
    build(HERE / sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else HERE / "cue_sheet.csv")
