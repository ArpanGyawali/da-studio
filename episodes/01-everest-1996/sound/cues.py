"""Cue design for episode 01, anchored to narration TEXT (not hard-coded times), so the same
design re-times itself on any narration take (v1 now, v2 when it lands, the creator's own read
later, as long as a timings CSV exists).

    $PY cues.py            # -> cue_sheet.csv (+ music markers) from v2 timings if present, else v1
    $PY cues.py --v1
    $PY cues.py --narr v3 --out mix/cue_sheet_v6.csv   # another narration version / output file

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
    def __init__(self, phrase, edge="s", offset=0.0, nth=1, snap=None):
        """snap (start edge only): when a speech onset that follows a pause (>= 0.15 s) lies within
        0.4 s of the estimated phrase start, use that onset + snap instead of estimate + offset
        (mid-line phrases are otherwise placed by character position)."""
        self.phrases = phrase if isinstance(phrase, list) else [phrase]
        self.edge, self.offset, self.nth, self.snap = edge, offset, nth, snap

    def __repr__(self):
        o = f"{self.offset:+.2f}" if self.offset else ""
        return f'"{self.phrases[0][:40]}"@{self.edge}{o}'

    def resolve(self, tl):
        for p in self.phrases:
            r = tl.find(p, self.nth)
            if r:
                if self.snap is not None and self.edge == "s":
                    o = tl.onset_near(r[0])
                    if o is not None:
                        return o + self.snap, p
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
      offset=0.0, loop=None, ramp=0.0, require=None, notes="", fx="", pan=0.0, rate=(1.0, 1.0), dur=None):
    """sync: seconds into the file that land on `start`, or "len+x" = the file's end lands x s
    BEFORE start (a key-up click that must finish before the first word). dur: one-shot length.
    fx: foley treatment class in mix.py (breath, steps, metal, fabric, ice, heli, paper).
    pan: -1..1. rate: playback rate at start/end (varies tempo and pitch, so loops never repeat)."""
    return dict(cue_id=cid, layer=layer, file=file, start=start, end=end, gain=gain, fin=fin, fout=fout,
                duck=duck, why=why, sync=sync, offset=offset, loop=loop, ramp=ramp, require=require, notes=notes,
                fx=fx, pan=pan, rate=rate, dur=dur)


# seconds of mix after the last word. 21 s since mix v6 (30 Oct): the edit starts the 20 s end screen 1 s
# after the last word, so the mix now runs to the end of the video. Mixes up to FINAL used 8.0
# (reproduce them with mix.py --tail 8).
TAIL = 21.0
DUCK = {"foley": -4.0, "ambience": -12.0, "drone": -10.0, "sfx": -6.0, "radio": 0.0, "impact": 0.0, "music": -12.0}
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


_RC = [0]


def radio_call(cid, start, end, why, bed="radio_static_bed_01", v=1, gain=-11.0, chirp=False):
    """1996 VHF call: PTT key-up click (finishes 0.12 s before the line) -> optional carrier chirp
    -> static bed under the line -> unkey click + short squelch tail (every other call also gets the
    longer squelch 'kssh'). Variants rotate per call so no two calls sound identical."""
    i = _RC[0]
    _RC[0] += 1
    k = i % 6 + 1
    cues = [
        C(f"{cid}a", "radio", G + f"radio_ptt_key_{k:02d}.flac", start, None, -15.0 + (i % 3), 0, 0, 0.0,
          why + " (PTT key-up, before the first word)", sync="len+0.12"),
        C(f"{cid}b", "radio", G + f"{bed}.flac", start, end, gain, 0.06, 0.15, 0.0, why + " (static under the call)", offset=3.7 * i),
        C(f"{cid}c", "radio", G + f"radio_ptt_unkey_{(i + 2) % 6 + 1:02d}.flac", end, None, -14.0, 0, 0, 0.0, why + " (unkey click + squelch tail)"),
    ]
    if i % 2:
        cues.append(C(f"{cid}d", "radio", G + f"radio_squelch_close_{v:02d}.flac", end, None, -18.0, 0, 0, 0.0,
                      why + " (longer squelch tail)", sync=-0.12))
    if chirp:
        cues.append(C(f"{cid}e", "radio", G + f"radio_carrier_chirp_{i % 3 + 1:02d}.flac", start, None, -21.0, 0, 0, 0.0,
                      why + " (brief carrier chirp after key-up, still before the word)", sync="len+0.03"))
    return cues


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
        # v4 hook h ("A storm is coming. ... in his place.") follows "Including Rob Hall himself.": the drone
        # and the wind now carry through it to the title card (on v2/v3 the second phrase is used, as before)
        C("D01", "drone", G + "drone_tension_01.flac", A("And somewhere below him", "s", -1.2),
          A(["what you would have done in his place", "Including Rob Hall himself"], "e", 4.0), -2.0, 3.0, 4.0, None,
          "low tension under Hall's choice and the 'four people will be dead' promise", ramp=3.0),
        C("A02", "ambience", G + "wind_gusty_01.flac", A("And somewhere below him", "s", -1.5),
          A(["what you would have done in his place", "Including Rob Hall himself"], "e", 6.0), -2.5, 2.5, 4.0, None,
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
                    "radio card 2:30 pm 'just in sight' (Radio-JustInSight)", chirp=True),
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
        # v3 word cut "four-fifteen, | Hall": snap puts the key-up in the 0.31 s pause, not on "fifteen"
        *radio_call("RC2", A("Hall came on the radio", "s", -0.1, snap=-0.05), A("He and Hansen needed oxygen", "e", 0.2),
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
                    "4:43 am call from the South Summit", v=1, chirp=True),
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
          # v3 cut "The accounts differ.": the drone now ends 1 s after "...metres below him."
          A(["The accounts differ", "two hundred metres below him"], "e", 1.0), -8.0, 2.5, 3.0, None,
          "'Rob Hall was still alive': tension returns, low"),
    ])
    # ---------------------------------------------------------------- 6. aftermath
    add([
        C("A17", "ambience", G + "wind_gusty_02.flac", A("On the morning of the eleventh", "s", -1.0), A("At six-twenty that evening", "s", -1.0),
          -1.0, 2.0, 2.5, None, "the rescue climb; 'the wind stopped them'; gone before the call", ramp=3.0),
        C("S09", "sfx", steps or G + "tent_flap_02.flac", A("climbed back up toward Hall", "s", -0.5), A("climbed back up toward Hall", "e", 2.5),
          -14.0, 0.5, 1.5, -8.0, "boots climbing"),
        *radio_call("RC9", A("Just send a couple of the boys up", "s", -0.15), A("then I'll be fine", "e", 0.2),
                    "Radio-Thermos", v=3, chirp=True),
        C("RC11", "radio", G + "satphone_patch_beep_01.flac", A("Hi, my sweetheart", "s", -0.05), None, -32.0, 0, 0.05, 0.0,
          "satellite patch-through: soft two-tone connection beep in the gap BEFORE the quoted words", sync="len+0.1"),
        C("RC10", "radio", G + "satphone_line_hiss_01.flac", A("Hi, my sweetheart", "s", -0.4), A("Please don't worry too much", "e", 0.6),
          -22.0, 0.4, 1.5, 0.0, "JAN ARNOLD CALL: faint satellite-line hiss only -- no drones, no wind, no music (Radio-JanArnold)"),
        C("RC12", "radio", G + "satphone_patch_beep_01.flac", A("At five A.M.", "s", -0.05), None, -32.0, 0, 0.05, 0.0,
          "satellite patch signature on the first patch line (only if the script has it)", sync="len+0.1", require="At five A.M."),
        C("RC13", "radio", G + "satphone_line_hiss_01.flac", A("At five A.M.", "s", -0.3), A("At five A.M.", "e", 0.5),
          -22.0, 0.3, 1.0, 0.0, "satellite line hiss under the first patch line", require="At five A.M.", offset=7.0),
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
    cues = [c for c in cues if c["cue_id"] not in V2_FOLEY]
    cues.extend(foley())
    return cues


# v2 put the recordings in the sfx layer with bed-style ducking; v3 replaces them with the foley layer
V2_FOLEY = {"S01", "S02", "S03", "S04", "S05", "S06", "S07", "S08", "S09", "S10"}


def foley():
    """v3 FOLEY: close, present, intense. Each recording is treated in mix.py by its fx class
    (HPF, presence EQ, transient snap, compression, active-level normalise to -18 LUFS-M); ducks
    only 3-5 dB under speech (hits not at all), carves a band out of the beds while it plays, and
    a voice guard keeps it >= 9 dB under the words. Anchored to what is on screen (shots.md rows)."""
    F = "foley"
    gp5 = rec("breath_gasmask_gp5", G + "oxygen_regulator_breath_loop_01.flac")
    gasp = rec("breath_gasmask_fs718626", gp5)
    cold = rec("breath_heavy_cold", gp5)
    boots = rec("steps_mountainboots_snow", G + "tent_flap_02.flac")
    icy = rec("steps_icysnow", boots)
    crunch = rec("steps_hardsnow_crunch", boots)
    clink = rec("gear_climbing_clink", G + "oxygen_click_01.flac")
    screw = rec("gear_karabiner_screw", G + "oxygen_click_02.flac")
    harness = rec("gear_carabiner_harness", G + "oxygen_click_03.flac")
    tent = rec("tent_fabric_heavywind", G + "tent_flap_01.flac")
    tent_in = rec("tent_wind_inside", G + "tent_flap_02.flac")
    heli = rec("heli_flyby_close", rec("heli_", ""))
    ice_s = rec("ice_crack_foley", G + "impact_soft_01.flac")
    ice_c = rec("ice_cracking", ice_s)
    ice_l = rec("ice_slowcrack", ice_s)
    U = A("Not all of them would come back down", "e", 1.6)
    U2 = [U.phrases[0], "set out from the Col for the summit"]
    return [
        # --- setup: paper map (row 9a), the rule 'locks' (karabiner), moraine trail (row 13)
        C("FL01", F, G + "paper_map_01.flac", A("Pick a turnaround time", "s", -0.4), None, -9.0, 0.1, 0.4, -3.0,
          "paper map under the finger-on-map shot (row 9a)", fx="paper", dur=3.4, offset=0.2),
        C("FL02", F, screw, A("Stick to it", "e", 0.08), None, -8.0, 0.0, 0.3, 0.0,
          "karabiner screws shut in the gap after 'Stick to it.' -- the rule locks", fx="metal", dur=1.3, offset=0.5, pan=0.25),
        C("FL03", F, crunch, A("A few minutes' walk down the glacier", "s", -0.3), A("led by the American Scott Fischer", "e", 0.6),
          -13.0, 1.0, 1.5, -4.0, "boots on moraine under the trail drone shot (row 13)", fx="steps", pan=-0.3, rate=(0.95, 0.95)),
        # --- departure 11:35 pm (row 18)
        C("FL04", F, harness, A("clipped on their oxygen", "s", -0.25), None, -9.0, 0.0, 0.3, -2.0,
          "carabiner clip on 'clipped on their oxygen'", fx="metal", dur=1.3, offset=0.6, pan=-0.2),
        C("FL05", F, G + "oxygen_click_01.flac", A("clipped on their oxygen", "e", 0.05), None, -9.0, 0, 0, 0.0,
          "regulator valve click right after the clip", fx="metal"),
        C("FL06", F, gp5, A("and left the tents", "s", 0.0), A(U2, "e", 1.8), -11.0, 1.5, 2.0, -4.0,
          "mask breathing as the 33 set out (headlamp line, row 18)", fx="breath", rate=(0.95, 1.0)),
        C("FL07", F, boots, A("Fischer's team followed at midnight", "s", -0.3), A(U2, "e", 1.5), -12.0, 1.0, 2.0, -4.0,
          "boots crunching out of camp", fx="steps", pan=0.3),
        # --- the queue (row 24): shuffle, metal, gasps; the karabiner in the gap
        C("FL08", F, icy, A("Climbers stacked up at the steep steps", "s", -0.5), A("an hour is everything", "e", 1.5),
          -10.0, 0.8, 1.5, -4.0, "shuffling boots of the queue (row 24 stock footage)", fx="steps", pan=-0.25, offset=2.5, rate=(0.9, 0.9)),
        C("FL09", F, clink, A("Climbers stacked up at the steep steps", "s", -0.5), A("an hour is everything", "e", 1.5),
          -12.0, 0.8, 1.5, -3.0, "gear clinking on the fixed rope", fx="metal", pan=0.35, offset=3.0),
        C("FL10", F, gasp, A("Climbers stacked up at the steep steps", "s", 0.0), A("an hour is everything", "e", 1.0),
          -12.0, 1.0, 1.5, -4.0, "gasping in the queue", fx="breath", pan=0.1, rate=(1.0, 1.08)),
        C("FL11", F, screw, A("an hour is everything", "e", 0.1), None, -8.0, 0, 0.3, 0.0,
          "karabiner click lands in the pause after 'an hour is everything'", fx="metal", dur=1.2, pan=-0.3),
        # --- summit ridge 2:10: breathing speeds up and gets heavier into the dead stop
        C("FL12", F, gp5, A("At one-seventeen", "s", -0.5), A("So he waited", "s", -0.05), -15.0, 2.0, 0.05, -4.0,
          "summit-ridge breathing (row 1/28 shots) accelerating with the clock, cut dead on 'So he waited'",
          fx="breath", rate=(0.95, 1.25), ramp=5.0, offset=8.0),
        C("FL13", F, cold, A("Either way, at two-ten", "s", -0.8), A("So he waited", "s", -0.05), -16.0, 1.5, 0.05, -4.0,
          "second, rawer breath layer on 'Rob Hall was still on top'", fx="breath", pan=-0.15, rate=(1.0, 1.15), ramp=3.0),
        C("FL14", F, ice_s, A("Either way, at two-ten", "s", -0.75), None, -11.0, 0, 0.3, 0.0,
          "ice crack as a tension accent in the gap before 'Either way, at two-ten'", fx="ice", dur=1.0, offset=0.45, pan=0.4),
        # --- lens 1: 'a brain short of oxygen'
        C("FL15", F, G + "oxygen_regulator_breath_loop_01.flac", A("And every one of those minutes", "s", -0.5),
          A("judged by a brain short of oxygen", "e", 1.5), -11.0, 1.0, 1.5, -4.0, "regulator breathing (row 38 gauge)", fx="breath", offset=11.0),
        # --- oxygen cache: regulator hiss, a valve click before the reveal, a gasp after it
        C("FL16", F, G + "oxygen_regulator_breath_loop_01.flac", A("There were full bottles waiting", "s", -0.3), A("They weren't", "s", -0.45),
          -16.0, 1.0, 0.15, -4.0, "regulator hiss and breath under the oxygen-cache diagram", fx="breath", offset=5.0, rate=(1.0, 1.1)),
        C("FL17", F, G + "oxygen_click_02.flac", A("They weren't", "s", -0.55), None, -7.0, 0, 0, 0.0,
          "valve click in the 1 s pause before 'They weren't.'", fx="metal"),
        C("FL18", F, gasp, A("They weren't", "e", 0.2), None, -6.0, 0.05, 0.5, 0.0,
          "a gasp in the clear after 'They weren't.'", fx="breath", dur=2.0, offset=1.1),
        C("FL19", F, G + "oxygen_click_03.flac", A("They weren't", "e", 1.7), None, -9.0, 0, 0, 0.0,
          "regulator click closes the beat", fx="metal"),
        # --- storm (row 43/45): ice before it lands, fabric snapping in the whiteout, staggering boots
        C("FL20", F, ice_l, A("Then the storm arrived in full", "s", -2.3), None, -8.0, 0.05, 0.4, 0.0,
          "slow ice crack in the pause before the storm", fx="ice", dur=2.2, offset=9.0),
        C("FL21", F, tent, A("got lost on the South Col", "s", -0.5), A("waiting for a gap in the storm", "e", 1.0),
          -13.0, 0.8, 2.0, -4.0, "tent fabric hammering under the South Col night schematic (row 45)", fx="fabric", pan=-0.25, offset=38.0),
        C("FL22", F, G + "tent_flap_01.flac", A("got lost on the South Col", "s", -0.5), A("waiting for a gap in the storm", "e", 1.0),
          -15.0, 0.8, 2.0, -4.0, "hard taut snaps on the other side of the image", fx="fabric", pan=0.45, offset=7.0),
        C("FL23", F, crunch, A("some of them staggered in", "s", -0.3), A("some of them staggered in", "e", 2.5),
          -8.0, 0.4, 1.5, -4.0, "staggering boots into camp", fx="steps", pan=0.2, offset=4.0, rate=(0.82, 0.82)),
        C("FL24", F, cold, A("Fischer's other guide", "s", 0.0), A("brought back three of them", "e", 1.0),
          -11.0, 1.0, 1.5, -4.0, "Boukreev, no oxygen, breathing hard in the storm", fx="breath", offset=2.0, rate=(1.05, 1.1)),
        C("FL25", F, ice_c, A("left out on the ice", "e", 0.1), None, -9.0, 0, 0.5, 0.0,
          "ice cracks after 'left out on the ice'", fx="ice", dur=2.0, offset=6.4),
        # --- dawn on the Col (row 52)
        C("FL26", F, tent_in, M(2, "e", -0.5), A("He found them", "s", 0.0), -7.0, 1.5, 1.5, -4.0,
          "torn tent fabric at dawn (row 52)", fx="fabric", offset=1.5),
        C("FL27", F, boots, A("went out onto the Col", "s", -0.5), A("went out onto the Col", "e", 1.5), -9.0, 0.5, 1.5, -4.0,
          "Hutchison and the Sherpas walking out", fx="steps", pan=0.2, offset=3.0),
        C("FL28", F, ice_s, A("He found them", "s", -0.9), None, -11.0, 0, 0.3, 0.0,
          "small ice crack in the gap before 'He found them.'", fx="ice", dur=1.0, offset=3.8, pan=-0.3),
        # --- the rescue climb toward Hall
        C("FL29", F, icy, A("climbed back up toward Hall", "s", -0.5), A("The wind stopped them", "s", 0.6), -13.0, 0.8, 1.5, -4.0,
          "Ang Dorje and Lhakpa Chhiri climbing", fx="steps", pan=-0.2, offset=10.0),
        C("FL30", F, gasp, A("climbed back up toward Hall", "s", -0.5), A("The wind stopped them", "s", 0.6), -14.0, 0.8, 1.5, -4.0,
          "climbing breath", fx="breath", pan=0.1, offset=4.0, rate=(1.05, 1.1)),
        C("FL31", F, harness, A("with oxygen and a thermos", "e", 0.1), None, -9.0, 0, 0.4, 0.0,
          "bottles and thermos clink in the gap", fx="metal", dur=2.0, offset=6.6, pan=0.3),
        # --- helicopter (rows 63-64): distant -> close pass on 'no place for us to land' -> away
        C("FL32", F, heli, A("On May the thirteenth", "s", -1.0), A("Weathers lost his right hand", "e", 1.0), -12.0, 4.0, 3.0, -5.0,
          "helicopter rises from distant to close across the rescue lines (rows 63-64)", fx="heli", offset=2.0, rate=(1.05, 1.05), loop=False),
        # --- close: prayer flags (row 67), porters (row 67a)
        C("FL33", F, G + "flag_flutter_01.flac", A("What would you have done", "e", 0.3), A("For him, it was a matter of respect", "e", 1.0),
          -8.0, 1.5, 2.5, -5.0, "gentle prayer-flag flutter under the slow-motion flags (row 67)", fx="fabric"),
        C("FL34", F, crunch, A("The people who made the climb possible", "s", -1.0), A("The people who made the climb possible", "e", 1.5),
          -12.0, 0.6, 1.2, -4.0, "porters' footsteps on the moraine path (row 67a)", fx="steps", pan=0.25, offset=0.3),
        C("FL35", F, boots, A("The people who made the climb possible", "s", -0.9), A("The people who made the climb possible", "e", 1.5),
          -13.0, 0.6, 1.2, -4.0, "the second porter", fx="steps", pan=-0.25, offset=6.0, rate=(0.97, 0.97)),
    ]


FIELDS = ["cue_id", "start_s", "end_s", "layer", "file", "gain_db", "fade_in_s", "fade_out_s", "duck_db",
          "file_offset_s", "loop", "ramp_db", "fx", "pan", "rate_start", "rate_end", "start_anchor", "end_anchor", "why", "notes"]


# Narration edits after v2 (v3 cuts, v4 hook) move whole stretches of the story. Every cue follows its text,
# but the air floor F01 is one loop laid from 0 s, so a different (gustier or calmer) part of it would fall
# under each dead stop. On v3+ F01 is split at these lines (all inside speech, where the floor is masked):
# each piece plays the loop from the point v2 played at the same narration moment, with 0.5 s cross-fades.
FLOOR_SYNC = ["In the spring of 1996", "By four o'clock, snow was falling", "He and Hansen needed oxygen", "That's why rescue medicine has a rule",
              "Hall, on the radio, was still trying", "There's one last thing worth remembering"]


def floor_segments(c, tl, ver):
    if ver in ("v1", "v2"):
        return [c]
    w2, r2, _ = timings.load(ver="v2")
    tl2 = timings.Timeline(r2, timings.wav_seconds(w2))
    segs = [(0.0, 0.0)]                                  # (start here, shift vs v2)
    for ph in FLOOR_SYNC:
        t, t2 = tl.find(ph)[0], tl2.find(ph)[0]
        if abs((t - t2) - segs[-1][1]) > 0.005:      # a few ms of loop phase do not matter
            segs.append((t, t - t2))
    if len(segs) == 1:
        return [c]
    out = []
    for i, (s, sh) in enumerate(segs):
        last = i + 1 == len(segs)
        out.append(dict(c, cue_id=c["cue_id"] + ("" if i == 0 else "abcdefgh"[i - 1]), start=T(s),
                        end=c["end"] if last else T(segs[i + 1][0] + 0.5), offset=c["offset"] + s - sh,
                        fin=c["fin"] if i == 0 else 0.5, fout=c["fout"] if last else 0.5,
                        notes=f"air floor kept on v2's loop phase (shift {sh:+.3f} s vs v2)"))
    return out


def build(force_v1=False, out=HERE / "cue_sheet.csv"):
    wav, rows, ver = timings.load(force_v1)
    tl = timings.Timeline(rows, timings.wav_seconds(wav), wav)
    import soundfile as sf
    out_rows, missing = [], []
    for c in [q for c0 in design() for q in (floor_segments(c0, tl, ver) if c0["cue_id"] == "F01" else [c0])]:
        if c["require"] and not tl.find(c["require"]):
            missing.append(f"{c['cue_id']} skipped (no '{c['require']}' in {ver})")
            continue
        s, sa = c["start"].resolve(tl)
        if s is None:
            missing.append(f"{c['cue_id']}: start anchor {c['start']} not found")
            continue
        e, ea = (c["end"].resolve(tl) if c["end"] is not None else (None, ""))
        f = c["file"]
        sync = c["sync"]
        if isinstance(sync, str):  # "len+x": the file ends x s before the anchor
            sync = sf.info(HERE / f).duration + float(sync[4:])
        if f and c["end"] is None:  # one-shot: length of the file (or dur), aligned by sync
            n = sf.info(HERE / f).duration
            s = s - sync
            e = s + (c["dur"] if c["dur"] else (n - c["offset"]) / c["rate"][0])
        elif f and sync:
            s = s - sync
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
                             fx=c["fx"], pan=f"{c['pan']:.2f}", rate_start=f"{c['rate'][0]:.3f}", rate_end=f"{c['rate'][1]:.3f}",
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
    if "--narr" in sys.argv:
        timings.NARR = sys.argv[sys.argv.index("--narr") + 1]
    build("--v1" in sys.argv, HERE / sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else HERE / "cue_sheet.csv")
