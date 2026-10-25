"""Cue design for episode 01, anchored to narration TEXT (not hard-coded times), so the same
design re-times itself on any narration take (v1 now, v2 when it lands, the creator's own read
later, as long as a timings CSV exists).

    $PY cues.py            # -> cue_sheet.csv (+ music markers) from v2 timings if present, else v1
    $PY cues.py --v1

Anchor = A(phrase, edge, offset): the time where `phrase` starts ("s") or ends ("e") in the
narration, plus offset seconds. A list of phrases = first one found (v2 hook lines fall back to
v1 lines). M(k, edge) = mid-roll k. Cues whose `require` phrase is missing are skipped.
Alignment: `sync` = the point (seconds into the file) that must land on `start` (risers end on
the beat, the accelerating tick's dead stop lands on the line).

Gain staging (see mix.py): narration at -16 LUFS; library beds are -23 LUFS, so gain +3 puts a
bed at about -20 LUFS between lines; duck_db is how far it drops under speech.
"""
import csv
import sys
from pathlib import Path

import timings

HERE = Path(__file__).resolve().parent
REC = HERE / "sfx" / "rec"


class A:
    def __init__(self, phrase, edge="s", offset=0.0, nth=1):
        self.phrases = phrase if isinstance(phrase, list) else [phrase]
        self.edge, self.offset, self.nth = edge, offset, nth

    def __repr__(self):
        o = f"{self.offset:+.2f}" if self.offset else ""
        return f'"{self.phrases[0][:40]}"@{self.edge}{o}'

    def resolve(self, tl):
        for p in self.phrases:
            r = tl.find(p, self.nth)
            if r:
                return (r[0] if self.edge == "s" else r[1]) + self.offset, p
        return None, None


class M(A):
    def __init__(self, k, edge="s", offset=0.0):
        self.k, self.edge, self.offset = k, edge, offset
        self.phrases = [f"[MID-ROLL {k}]"]

    def __repr__(self):
        return f"MID-ROLL {self.k}@{self.edge}" + (f"{self.offset:+.2f}" if self.offset else "")

    def resolve(self, tl):
        r = tl.midroll(self.k)
        return ((r[0] if self.edge == "s" else r[1]) + self.offset, f"MID-ROLL {self.k}") if r else (None, None)


class T(A):  # absolute time, or T("end", x) = end of the narration + x seconds
    def __init__(self, t, offset=0.0):
        self.t, self.offset, self.phrases = t, offset, [f"t={t}{offset:+g}"]

    def __repr__(self):
        return self.phrases[0]

    def resolve(self, tl):
        return (tl.total if self.t == "end" else self.t) + self.offset, self.phrases[0]


def C(cid, layer, file, start, end=None, gain=0.0, fin=0.5, fout=1.0, duck=None, why="", sync=0.0,
      offset=0.0, loop=None, ramp=0.0, require=None, notes=""):
    return dict(cue_id=cid, layer=layer, file=file, start=start, end=end, gain=gain, fin=fin, fout=fout,
                duck=duck, why=why, sync=sync, offset=offset, loop=loop, ramp=ramp, require=require, notes=notes)


TAIL = 8.0  # seconds of mix after the last word (wind dies out under the end screen)
DUCK = {"ambience": -12.0, "drone": -10.0, "sfx": -6.0, "radio": 0.0, "impact": 0.0, "music": -12.0}
G = "sfx/gen/"
TICK_STOP = {  # seconds into the file where the heavy last tick lands (make_sfx manifest)
    "clock_tick_accel_stop_01": None, "clock_tick_accel_stop_02": None,
    "clock_tick_accel_stop_03": None, "clock_tick_accel_stop_04": None}


def tick_stop(name):
    for r in csv.DictReader(open(HERE / "sfx" / "gen" / "manifest.csv")):
        if Path(r["file"]).stem == name:
            return float(r["description"].split("stop_at=")[1].rstrip("]"))
    raise KeyError(name)


def rec(prefix, fallback):
    """First downloaded CC0 recording whose file name starts with prefix, else a generated file."""
    hits = sorted(REC.glob(prefix + "*"))
    return f"sfx/rec/{hits[0].name}" if hits else fallback


def radio_call(cid, start, end, why, bed="radio_static_bed_01", v=1, gain=-11.0):
    """squelch open -> static bed -> squelch close around a radio line."""
    return [
        C(f"{cid}a", "radio", G + f"radio_squelch_open_{v:02d}.flac", start, None, -13.0, 0, 0, 0.0, why + " (key-up)", sync=0.18),
        C(f"{cid}b", "radio", G + f"{bed}.flac", start, end, gain, 0.08, 0.15, 0.0, why + " (static under the call)"),
        C(f"{cid}c", "radio", G + f"radio_squelch_close_{v:02d}.flac", end, None, -13.0, 0, 0, 0.0, why + " (squelch tail)"),
    ]


def design():
    ts = {k: tick_stop(k) for k in TICK_STOP}
    heli = rec("heli_flyby_close", rec("heli_", ""))
    tent_rec = rec("tent_fabric_heavywind", G + "tent_flap_01.flac")
    breath = rec("breath_gasmask_gp5", G + "oxygen_regulator_breath_loop_01.flac")
    steps = rec("steps_mountainboots_snow", "")
    clink = rec("gear_climbing_clink", "")
    karab = rec("gear_carabiner_harness", "")
    ice = rec("ice_cracking", "")
    cues = []
    add = cues.extend

    # ---------------------------------------------------------------- floor: never digital silence
    add([C("F01", "ambience", G + "altitude_silence_01.flac", T(0), T("end", TAIL), -24, 1.0, 4.0, 0.0,
           "constant very low air floor so cuts to 'silence' are never digital silence")])

    # ---------------------------------------------------------------- 1. cold open
    add([
        C("A01", "ambience", G + "wind_gusty_01.flac", T(0), A("It's now two-ten", "s", -0.04), 2.0, 1.5, 0.12, None,
          "summit wind plume under the cold open; cut dead with the clock stop"),
        C("K01", "sfx", G + "clock_tick_accel_stop_01.flac", A("It's now two-ten", "s", -0.08), None, -5.0, 0.8, 0, -4.0,
          "SIGNATURE: tick accelerates through the 1 pm rule line and stops dead on 'It's now 2:10' (HUD-ColdOpen / ClockCard)",
          sync=ts["clock_tick_accel_stop_01"]),
        C("I01", "impact", G + "impact_sub_01.flac", A("It's now two-ten", "s", -0.08), None, -11.0, 0, 0.5, 0.0,
          "reveal 1: 'It's now 2:10 / seventy minutes past the deadline' lands with the dead stop"),
        C("D01", "drone", G + "drone_tension_01.flac", A("And somewhere below him", "s", -1.2),
          A("Including Rob Hall himself", "e", 4.0), -2.0, 3.0, 4.0, None,
          "low tension under Hall's choice and the 'four people will be dead' promise", ramp=3.0),
        C("A02", "ambience", G + "wind_gusty_01.flac", A("And somewhere below him", "s", -1.5),
          A("Including Rob Hall himself", "e", 6.0), -2.5, 2.5, 4.0, None,
          "wind returns after the stop; carries over the title card (5.5 s, wind only)", offset=20.0),
    ])
    # ---------------------------------------------------------------- 2. setup (+ re-hook)
    add([
        C("MUS1", "music", "", A("In the spring of 1996", "s", -1.0), A("a month before he died", "e", 1.5), -16, 3, 3, None,
          "MUSIC SLOT 1: restrained documentary underscore for the setup",
          notes="mood: restrained, curious, slow pulse, low strings/piano, no big melody | YouTube Audio Library: 'documentary', 'cinematic ambient', 'calm suspense'; Mood=Dark or Calm; no vocals"),
        C("A03", "ambience", G + "wind_calm_01.flac", A("In the spring of 1996", "s", -2.0), A("And near the top, one man", "e", 1.0),
          -5.0, 3.0, 2.0, None, "thin mountain air under the backstory; keeps the place present without competing"),
        C("R01", "sfx", G + "reverse_swell_02.flac", A("Over the next thirty-six hours, Hall would break", "s", 0.0), None, -8.0, 0.2, 0, -3.0,
          "re-hook (~1:45 in the script): swell pulls the viewer back in", sync=5.0),
        C("D02", "drone", G + "drone_tension_02.flac", A("Over the next thirty-six hours, Hall would break", "s", -0.5),
          A("between his rule and his client", "e", 2.5), -4.0, 2.0, 3.0, None, "re-hook tension", ramp=3.0),
    ])
    # ---------------------------------------------------------------- 3. climb + decision point 1
    add([
        C("A04", "ambience", G + "wind_gusty_02.flac", A("At seven in the evening", "s", -1.5), A("suddenly dropped", "e", 0.6),
          0.0, 1.5, 2.5, None, "South Col wind... that 'suddenly dropped' (falls away on the line)"),
        C("A05", "ambience", G + "wind_calm_02.flac", A("suddenly dropped", "s", 0.0), A("At one-seventeen", "s", 0.5),
          -2.0, 3.0, 3.0, None, "calm night on the Col: the summit push"),
        C("A05b", "ambience", G + "wind_gusty_01.flac", A("At one-seventeen", "s", -2.0), A("So he waited", "s", -0.05),
          -3.0, 3.0, 0.08, None, "summit ridge wind in the afternoon; cut dead with the clock on 'So he waited'", offset=40.0),
        C("K02", "sfx", G + "clock_tick_loop_060bpm.flac", A("At eleven-thirty-five", "s", -0.6), A("set out from the Col for the summit", "e", 0.6),
          -9.0, 0.4, 1.5, -4.0, "story clock (HUD-Departure 11:35 pm -> midnight)"),
        C("S01", "sfx", G + "oxygen_click_01.flac", A("clipped on their oxygen", "s", 0.1), None, -12.0, 0, 0, 0.0,
          "regulator click on 'clipped on their oxygen'"),
        C("S02", "sfx", breath, A("Fischer's team followed at midnight", "s", -0.5), A(["Not all of them would come back down", "set out from the Col for the summit"], "e", 1.0),
          -10.0, 2.0, 2.5, -8.0, "mask breathing as the 33 climbers set out (headlamp line shot 18)"),
        C("S03", "sfx", steps or G + "tent_flap_02.flac", A("set out from the Col for the summit", "s", 0.0), A("set out from the Col for the summit", "e", 2.0),
          -14.0, 0.5, 1.5, -8.0, "boots on hard snow, distant, leaving camp"),
        C("D03", "drone", G + "drone_tension_01.flac", A("The plan depended on ropes", "s", -1.0), A("So he waited", "s", -0.05),
          -12.0, 4.0, 0.08, None, "tension builds through the climb (+8 dB over ~2.5 min), cut dead on 'So he waited'", ramp=8.0),
        C("S04", "sfx", clink or karab, A("Climbers stacked up at the steep steps", "s", 0.0), A("an hour is everything", "e", 0.0),
          -15.0, 0.5, 1.5, -6.0, "gear clinks of a queue on the fixed rope (shot 24)"),
        C("K03", "sfx", G + "clock_tick_loop_075bpm.flac", A("Climbers stacked up at the steep steps", "s", -0.3), A("an hour is everything", "e", 0.8),
          -9.0, 0.3, 1.2, -4.0, "stopwatch ring 'nearly an hour' (Stat-NearlyAnHour)"),
        C("K04", "sfx", G + "clock_tick_loop_075bpm.flac", A("At one-seventeen", "s", -0.5), A("Either way, at two-ten", "s", -0.05),
          -9.0, 0.5, 0.05, -4.0, "summit arrivals: the clock runs past 1 pm"),
        C("K05", "sfx", G + "clock_tick_loop_090bpm.flac", A("Either way, at two-ten", "s", -0.05), A("So he waited", "s", -0.08 - ts["clock_tick_accel_stop_04"]),
          -8.0, 0.05, 0.05, -4.0, "2:10 on top: the tick speeds up (HUD-SummitWait)"),
        C("K06", "sfx", G + "clock_tick_accel_stop_04.flac", A("So he waited", "s", -0.08), None, -6.0, 0.05, 0, -4.0,
          "SIGNATURE: accelerates 90 -> 210 bpm through 'just in sight' and the Hansen backstory, stops dead on 'So he waited'",
          sync=ts["clock_tick_accel_stop_04"]),
        C("P01", "drone", G + "pulse_heart_55bpm.flac", A("Hall had a rule. One o'clock", "s", -0.5), A("So he waited", "s", -0.05),
          -9.0, 2.0, 0.08, None, "heartbeat under Hall's choice (with the accelerating clock)"),
        *radio_call("RC1", A("At two-thirty, Hall radioed base camp", "s", 0.0), A("just in sight", "e", 0.25),
                    "radio card 2:30 pm 'just in sight' (Radio-JustInSight)"),
        C("D04", "drone", G + "pad_dark_01.flac", A("After three o'clock", "s", -0.4), M(1, "s", 0.0),
          -6.0, 2.5, 0.1, None, "after the stop: dark pad as the deadline passes; cut at the mid-roll"),
        C("A06", "ambience", G + "wind_storm_02.flac", A(["But while Hall waited", "After three o'clock"], "s", 0.0), M(1, "s", 0.0),
          -12.0, 6.0, 0.1, None, "the storm, far off and unseen, starts to build under the mid-roll hook", ramp=4.0),
        C("R02", "sfx", G + "riser_08s.flac", M(1, "s", 0.0), None, -9.0, 0.5, 0, -4.0,
          "RISER into mid-roll 1 hook ('falling for days'); hard end on the break", sync=8.0),
    ])
    # ---------------------------------------------------------------- lens break 1
    add([
        C("MUS2", "music", "", A("So why would the most careful guide", "s", -0.5), A("judged by a brain short of oxygen", "e", 2.5), -16, 2, 3, None,
          "MUSIC SLOT 2: lens break 1 (plan continuation): thinking music, tension without threat",
          notes="mood: minimal pulse, analytical, low synth/piano ostinato | YouTube Audio Library: 'cinematic tension', 'minimal', 'pulse', 'thriller ambient'; Mood=Dark; no vocals"),
        C("A07", "ambience", G + "roomtone_01.flac", M(1, "e", -0.5), A("judged by a brain short of oxygen", "e", 2.0), -14.0, 1.0, 2.0, None,
          "neutral room under the research section (we are off the mountain)"),
        C("K07", "sfx", G + "clock_tick_loop_060bpm.flac", A("Close to the goal", "s", -0.3), A("That's when good people keep going", "e", 0.5),
          -10.0, 0.3, 1.0, -4.0, "'Behind the clock': the motif comes back for one line"),
        C("S05", "sfx", G + "oxygen_regulator_breath_loop_01.flac", A("And every one of those minutes", "s", -0.5),
          A("judged by a brain short of oxygen", "e", 1.5), -12.0, 1.0, 1.5, -6.0, "'a brain short of oxygen': regulator breathing (shot 38 gauge)"),
    ])
    # ---------------------------------------------------------------- 4. the turn
    add([
        C("A08", "ambience", G + "wind_gusty_01.flac", A("By four o'clock, snow was falling", "s", -1.5), A("They weren't", "s", -0.25),
          -2.0, 4.0, 0.3, None, "snow and rising wind; drops out for 'They weren't.'", ramp=3.0),
        C("D05", "drone", G + "drone_tension_02.flac", A("By four o'clock, snow was falling", "s", 0.0), A("They weren't", "s", -0.25),
          -8.0, 4.0, 0.2, None, "tension under the oxygen calls; drops out for 'They weren't.'", ramp=3.0),
        *radio_call("RC2", A("Hall came on the radio", "s", -0.1), A("He and Hansen needed oxygen", "e", 0.2),
                    "radio card 4:15 / 4:31 pm oxygen call (Radio-Oxygen)", v=2),
        C("RC3", "radio", G + "radio_crackle_bursts_01.flac", A("broke in to say the bottles there were empty", "s", -0.3), None,
          -12.0, 0.05, 0.3, 0.0, "Harris breaks in on the radio (OxygenCache diagram)"),
        C("I02", "impact", G + "impact_sub_02.flac", A("They weren't", "s", -0.05), None, -10.0, 0, 0.5, 0.0,
          "reveal 2: 'They weren't.' (bottles were full); beds are out, boom only"),
        *radio_call("RC4", A("Guy Cotter radioed again and again", "s", -0.1), A("leave Hansen, save yourself", "e", 0.2),
                    "Cotter radioing again and again (Radio map, Pumori <-> Hall)", v=3),
        C("A09", "ambience", G + "wind_gusty_02.flac", A("From his camp on a nearby peak", "s", -0.6), A("Then the storm arrived in full", "s", 0.2),
          -1.0, 1.5, 0.8, None, "wind back after the reveal, still rising", ramp=4.0),
        C("R03", "sfx", G + "reverse_swell_02.flac", A("Then the storm arrived in full", "s", -0.05), None, -8.0, 0.2, 0, 0.0,
          "swell sucks into the storm", sync=5.0),
        C("A10", "ambience", G + "wind_storm_01.flac", A("Then the storm arrived in full", "s", -0.1), A("When the sky cleared around midnight", "s", 0.5),
          2.0, 0.4, 3.0, -10.0, "FULL STORM: ~70 mph; whiteout on the Col (Stat-Wind, Map-SouthColNight)"),
        C("S06", "sfx", tent_rec, A("got lost on the South Col", "s", -0.5), A("waiting for a gap in the storm", "e", 1.0),
          -8.0, 1.0, 2.0, -6.0, "fabric hammering in the whiteout; they cannot find the tents"),
        C("A11", "ambience", G + "wind_gusty_02.flac", A("When the sky cleared around midnight", "s", -0.5), A("Fischer's other guide", "s", 0.0),
          -1.0, 2.5, 1.5, None, "sky clears around midnight: wind eases"),
        C("A12", "ambience", G + "wind_storm_02.flac", A("Fischer's other guide", "s", -0.5), A("stayed on the mountain that night", "e", 1.5),
          1.0, 1.5, 3.0, -10.0, "Boukreev goes back out into the storm; Fischer and Gau high on the mountain"),
        C("S07", "sfx", ice, A("left out on the ice", "s", 0.0), A("Beck Weathers and Yasuko Namba", "e", 0.5),
          -16.0, 0.5, 1.5, -6.0, "ice creaks under 'left out on the ice' (subtle)"),
        C("D06", "drone", G + "pad_dark_02.flac", A("Higher up, Scott Fischer had collapsed", "s", -0.5), A("stayed on the mountain that night", "e", 2.0),
          -8.0, 3.0, 3.0, None, "Lopsang's own words: weight, not threat"),
        C("A13", "ambience", G + "wind_gusty_01.flac", A("At two-forty-six in the morning", "s", -1.0), A("Doug's not here", "e", 0.15),
          -5.0, 2.0, 0.25, None, "night on the ridge (HUD-Night 2:46 -> 4:43 am)", offset=30.0),
        C("K08", "sfx", G + "clock_tick_loop_060bpm.flac", A("At two-forty-six in the morning", "s", -0.5), A("When base camp asked about Doug", "s", -0.6),
          -12.0, 0.5, 1.5, -4.0, "slow night clock: twelve hours on a half-hour ridge"),
        C("RC5", "radio", G + "radio_crackle_bursts_02.flac", A("heard a broken transmission", "s", 0.2), None, -13.0, 0.05, 0.3, 0.0,
          "'a broken transmission'"),
        *radio_call("RC6", A("Keep moving! Keep going", "s", -0.15), A("Keep moving! Keep going", "e", 0.2),
                    "Radio-KeepMoving 2:46 am ('might have been Hall')", bed="radio_static_bed_02", v=4),
        *radio_call("RC7", A("At four-forty-three, Hall called again", "s", -0.1), A("He had reached the South Summit", "e", 0.15),
                    "4:43 am call from the South Summit", v=1),
        *radio_call("RC8", A("Doug's not with us anymore", "s", -0.15), A("Doug's not here", "e", 0.1),
                    "Radio-DougNotHere", bed="radio_static_bed_02", v=2),
        C("I03", "impact", G + "impact_sub_03.flac", A("Doug's not here", "e", 0.2), None, -9.0, 0, 0.5, 0.0,
          "reveal 3: 'Doug's not here' -- boom lands after the words"),
        C("D07", "drone", G + "drone_tension_01.flac", A("Doug's not here", "e", 0.3), M(2, "s", 0.0), -6.0, 1.5, 0.1, None,
          "low drone under the first-light hook", require="at first light"),
        C("R04", "sfx", G + "riser_05s.flac", M(2, "s", 0.0), None, -9.0, 0.5, 0, -4.0,
          "RISER into mid-roll 2 hook ('at first light ... who could still be saved'); hard end on the break",
          sync=5.0, require="at first light"),
    ])
    # ---------------------------------------------------------------- 5. triage + lens 2
    add([
        C("A14", "ambience", G + "wind_calm_02.flac", M(2, "e", -1.0), A("any less devastating", "e", 3.0), 0.0, 3.0, 4.0, None,
          "dawn on the Col: cold, spent wind"),
        C("S08", "sfx", rec("tent_wind_inside", G + "tent_flap_02.flac"), M(2, "e", -0.5), A("He found them", "s", 0.0),
          -10.0, 2.0, 2.0, -6.0, "torn tent fabric flapping at dawn (shot 52; no people)"),
        C("P02", "drone", G + "pulse_heart_55bpm.flac", A("He found them", "s", -0.3), A("Hutchison decided he was right", "e", 1.0),
          -9.0, 1.5, 2.5, None, "a heartbeat while Hutchison finds them alive"),
        C("D08", "drone", G + "pad_dark_02.flac", A("But understanding that someone is dying", "s", -0.5), A("any less devastating", "e", 3.0),
          -7.0, 3.0, 4.0, None, "the weight of the triage call"),
        C("A15", "ambience", G + "roomtone_01.flac", A("Mountain-rescue doctors have a scale", "s", -1.0), A("They made the call almost anyone", "e", 0.0),
          -14.0, 2.0, 2.0, None, "neutral room for the medical lens"),
        C("P03", "drone", G + "pulse_heart_slowing.flac", A("As body temperature falls", "s", -0.5), A("There were doctors on the", "s", 0.0),
          -4.0, 0.5, 2.5, None, "the heart slows to half (Hypothermia-Heart): 60 -> 30 bpm, fading"),
        C("A16", "ambience", G + "altitude_silence_02.flac", A("They made the call almost anyone", "e", -1.0), A(["And high above him, Rob Hall", "He walked into camp on his own"], "s", 0.0),
          -20.0, 2.0, 1.0, 0.0, "NEAR-SILENCE: everything else is out before 'Late that afternoon, Beck Weathers stood up.'"),
        C("D09", "drone", G + "drone_tension_02.flac", A(["And high above him, Rob Hall", "On the morning of the eleventh"], "s", -0.3),
          A("The accounts differ", "e", 1.0), -8.0, 2.5, 3.0, None, "'Rob Hall was still alive': tension returns, low"),
    ])
    # ---------------------------------------------------------------- 6. aftermath
    add([
        C("A17", "ambience", G + "wind_gusty_02.flac", A("On the morning of the eleventh", "s", -1.0), A("At six-twenty that evening", "s", -1.0),
          -1.0, 2.0, 2.5, None, "the rescue climb; 'the wind stopped them'; gone before the call", ramp=3.0),
        C("S09", "sfx", steps or G + "tent_flap_02.flac", A("climbed back up toward Hall", "s", -0.5), A("climbed back up toward Hall", "e", 2.5),
          -14.0, 0.5, 1.5, -8.0, "boots climbing"),
        *radio_call("RC9", A("Just send a couple of the boys up", "s", -0.15), A("then I'll be fine", "e", 0.2),
                    "Radio-Thermos", v=3),
        C("RC10", "radio", G + "radio_static_bed_02.flac", A("At six-twenty that evening", "s", -0.5), A("Please don't worry too much", "e", 0.6),
          -21.0, 1.5, 1.5, 0.0, "JAN ARNOLD CALL: faint radio hiss only -- no drones, no wind, no music (Radio-JanArnold)"),
        C("I04", "impact", G + "impact_soft_01.flac", A("Nobody heard from Rob Hall again", "e", 0.25), None, -12.0, 0.02, 1.0, 0.0,
          "reveal 4 (soft): 'Nobody heard from Rob Hall again'"),
        C("MUS3", "music", "", A("Nobody heard from Rob Hall again", "e", 1.5), A("India now plans to bring him home", "e", 2.0), -16, 4, 3, None,
          "MUSIC SLOT 3: grief, the eight who died",
          notes="mood: sorrowful, sparse, slow piano or solo cello, lots of space | YouTube Audio Library: 'sorrowful piano', 'sad', 'melancholy', 'requiem'; Mood=Sad; no vocals"),
        C("A19", "ambience", G + "wind_dying_01.flac", A("On the north side of the mountain", "s", -1.0), A("India now plans to bring him home", "e", 2.0),
          -2.0, 3.0, 3.0, None, "respectful bed for the eight names: the storm dying (no impacts)", offset=20.0, loop=False),
        C("S10", "sfx", heli, A("flew a stripped-down helicopter", "s", -2.0), A("Weathers lost his right hand", "s", -0.5),
          -6.0, 3.0, 3.0, -12.0, "helicopter rescue (Map-HelicopterRoute; Madan K.C.)"),
        C("A20", "ambience", G + "wind_calm_02.flac", A("On May the thirteenth", "s", -1.0), A("two-month-old child", "e", 2.0),
          -6.0, 2.0, 3.0, None, "Icefall air under the rescue and Lopsang", offset=30.0),
        C("D10", "drone", G + "pad_dark_01.flac", A("And Lopsang Jangbu?", "s", -0.5), A("two-month-old child", "e", 3.0),
          -9.0, 3.0, 4.0, None, "Lopsang's death: quiet, respectful"),
    ])
    # ---------------------------------------------------------------- 7. close
    add([
        C("A21", "ambience", G + "wind_calm_01.flac", A("Three of Rob Hall's clients turned around", "s", -1.0), A("Or you can wait", "e", 0.35),
          -4.0, 3.0, 0.1, None, "close: back on the summit ridge", offset=10.0),
        C("D11", "drone", G + "drone_tension_01.flac", A("So forget what you know", "s", -0.5), A("Or you can wait", "e", 0.35),
          -8.0, 3.0, 0.08, None, "'Put yourself on that summit'", ramp=4.0),
        C("K09", "sfx", G + "clock_tick_loop_060bpm.flac", A("It's two-ten P.M", "s", -0.6), A("Or you can wait", "e", 0.35),
          -8.0, 0.3, 0.05, -4.0, "SIGNATURE reprise: the 2:10 clock; stops dead before the question"),
        C("K10", "sfx", G + "clock_tick_04.flac", A("Or you can wait", "e", 0.35), None, -7.0, 0, 0, 0.0,
          "heavy last tick = the stop"),
        C("A22", "ambience", G + "wind_calm_02.flac", A("What would you have done", "e", 0.15), A("here are the climbing Sherpas", "e", 0.5),
          -0.5, 1.0, 2.5, -10.0, "'[Pause. Let the wind fill the silence.]'"),
        C("MUS4", "music", "", A("There's one last thing worth remembering", "s", -0.5), T("end", TAIL), -16, 3, 6, None,
          "MUSIC SLOT 4: the Sherpa names and credits",
          notes="mood: reflective, warm, quietly hopeful; slow piano/strings, resolves at the end | YouTube Audio Library: 'reflective', 'hopeful piano', 'emotional ambient', 'memories'; Mood=Calm or Inspirational; no vocals"),
        C("A23", "ambience", G + "wind_dying_02.flac", A("here are the climbing Sherpas", "e", -1.0), T("end", TAIL), -1.0, 2.5, 6.0, None,
          "sparse respectful bed for the fourteen names: wind dying to nothing (no impacts)", offset=26.0, loop=False),
    ])
    return cues


FIELDS = ["cue_id", "start_s", "end_s", "layer", "file", "gain_db", "fade_in_s", "fade_out_s", "duck_db",
          "file_offset_s", "loop", "ramp_db", "start_anchor", "end_anchor", "why", "notes"]


def build(force_v1=False, out=HERE / "cue_sheet.csv"):
    wav, rows, ver = timings.load(force_v1)
    tl = timings.Timeline(rows, timings.wav_seconds(wav))
    import soundfile as sf
    out_rows, missing = [], []
    for c in design():
        if c["require"] and not tl.find(c["require"]):
            missing.append(f"{c['cue_id']} skipped (no '{c['require']}' in {ver})")
            continue
        s, sa = c["start"].resolve(tl)
        if s is None:
            missing.append(f"{c['cue_id']}: start anchor {c['start']} not found")
            continue
        e, ea = (c["end"].resolve(tl) if c["end"] is not None else (None, ""))
        f = c["file"]
        if f and c["end"] is None:  # one-shot: length of the file, aligned by sync
            n = sf.info(HERE / f).duration
            s = s - c["sync"]
            e = s + n - c["offset"]
        elif f and c["sync"]:
            s = s - c["sync"]
        if e is None:
            missing.append(f"{c['cue_id']}: end anchor {c['end']} not found")
            continue
        off = c["offset"]
        if s < 0:  # starts before the narration: trim the head of the file
            off += -s
            s = 0.0
        if e <= s + 0.05:
            missing.append(f"{c['cue_id']}: empty ({s:.2f}-{e:.2f})")
            continue
        loop = c["loop"] if c["loop"] is not None else (c["end"] is not None)
        duck = c["duck"] if c["duck"] is not None else DUCK[c["layer"]]
        out_rows.append(dict(cue_id=c["cue_id"], start_s=f"{s:.3f}", end_s=f"{e:.3f}", layer=c["layer"], file=f,
                             gain_db=f"{c['gain']:.1f}", fade_in_s=c["fin"], fade_out_s=c["fout"], duck_db=f"{duck:.1f}",
                             file_offset_s=f"{off:.3f}", loop="yes" if loop else "no", ramp_db=f"{c['ramp']:.1f}",
                             start_anchor=repr(c["start"]), end_anchor=repr(c["end"]) if c["end"] is not None else "(one-shot)",
                             why=c["why"], notes=c["notes"]))
    out_rows.sort(key=lambda r: float(r["start_s"]))
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(out_rows)
    print(f"{out.name}: {len(out_rows)} cues from {ver} narration ({tl.total:.1f} s)")
    for m in missing:
        print("  ", m)
    return out_rows, tl, wav, ver


if __name__ == "__main__":
    build("--v1" in sys.argv)
