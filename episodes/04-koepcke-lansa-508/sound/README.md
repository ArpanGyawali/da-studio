# Episode 04 sound: score, SFX, mix

Every cue is anchored to a narration line id (start/end + offset), or to a picture row in `edit/edl.json` when that EDL
was built from the same narration. No cue uses an absolute time, so a new timeline (v3 adds f06b, t15b, w03b) re-times
everything when the scripts run again.

| file | what it does |
|---|---|
| `narr04.py` | Reads the timeline (`voice/timeline_en_<v>.csv`) and the text (`voice/lines_en.txt`). Provides the anchors A / G / H / T. Run `python narr04.py --rows` to check a timeline. |
| `cues.py` | The sound design: 79 SFX, ambience and foley cues, 14 music slots and 4 gates. Writes `cue_sheet.csv` and `key_times.json`. |
| `make_sfx.py` | The procedural SFX library (52 files in BULK/sfx_gen, listed in `sfx_manifest.csv`): storm, the break-up, rain on a roof, frogs, planes, the outboard, the fuel can, voices in the rain, the Rewind and others. It also makes loop-ready copies of the Mixkit beds and cuts the hoatzin calls out of the xeno-canto recording. |
| `music/compose_score.py` | The original score, 14 cues written in code. Writes `music/midi/*.mid`, BULK/score/MUSn_*.wav and `music/score_report.json`. |
| `mix.py` | Narration chain, ducking and guards, gates, master to −14 LUFS-I and ≤ −1 dBTP. Writes the stems, the M&E, previews, markers and `measure_<tag>.json`. |
| `mix.slurm` | The same pipeline on Spartan. |

BULK is `$DA04_BULK`, else `/data/gpfs/projects/punim0406/da_render/ep04_sound` on Spartan, else `sound/bulk` (the
laptop). Audio under `sound/` is gitignored.

## Rerun

```
PY=E:\Arpan_yt_std\tools\third_party\voice_env\Scripts\python.exe      # laptop (numpy, scipy, soundfile, pyloudnorm)
$PY make_sfx.py                       # once (about 4 min); `make_sfx.py storm water` for some families
$PY cues.py --narr v3                 # after every new timeline (default: the newest timeline_en_v*.csv)
$PY music/compose_score.py --narr v3  # the score follows the cue sheet's slots: rerun after cues.py
$PY mix.py --keep-cues --narr v3 --tag v3                  # full mix: needs about 7-8 GB free RAM
$PY mix.py --keep-cues --narr v3 --span 150 215 --tag t    # one window (works on the laptop): preview/
```

On Spartan, run `sbatch mix.slurm --narr v3 --tag v3`. This runs cues, then the score with FluidSynth, then the mix.
Prefix it with `STEPS="sfx cues score mix"` to rebuild the SFX library there as well. That rebuild needs `footage/sfx`.
Other sources:
- Narration wav: `--wav`, else env `DA04_WAV`, else `remotion/public/episodes/04/voice/ep04_en_<v>.wav`, `voice/` or
  `BULK/voice/`.
- EDL: `edit/edl.json`. It is used only if its `narrationEnd` matches the timeline's. Otherwise the picture hits fall
  back to the narration anchors and a warning is printed, so re-run build_edl.py first.

## Score renderer

The production renderer is FluidSynth + `data/raw/soundfonts/MuseScore_General.sf2`: MuseScore General v0.2 by
S. Christian Collins, MIT licence, about 200 MB, from musescore.org / the MuseScore repo. Episodes 01 and 02 used the
same setup on Spartan, with FluidSynth from the node22 env. `DA_SF2` and `DA_FLUIDSYNTH` override the paths.

When either is missing (as on this laptop), the score is rendered by the built-in numpy synth: piano, bowed strings,
pizzicato and the sub pad. That render is a sketch for timing and levels only; the notes and MIDI are identical.
`score_report.json` records which renderer made each cue.

## Design (v2 times, for orientation only)

- Key: C minor / E-flat major.
- Lessons theme: G B♭ C | B♭ G F E♭.
  - The rising half is her father's lesson (water); the falling half is her mother's (the birds).
  - It is heard in fragments until h10 ("Her father gave her the water. Her mother gave her the river."), where it is
    complete.
- Walk pulse: pizzicato C . G C with a soft low thump. It plays the walk, returns on the boat (MUS11), and returns again
  as the search retraces her route (MUS13).

No music plays at these moments:
- the cold-open storm
- the fall
- the planes
- the vultures
- the boat and the fuel can
- the voices in the rain
- her mother's beat
- the close
- the memorial

Silence beats:

| gate | where | length |
|---|---|---|
| G01 | after "Everything went dark" | 1.25 s |
| G02 | after "just five minutes' flying time" | 2.5 s |
| G03 | black before the question, then the Rewind | 1.5 s |
| G04 | the memorial card | 5.1 s |

The gates are digital zero on every stem and on the narration. The cold open cuts dead into c06.

## Licences

All music is original and owned by the channel. The SFX are either procedural (made in code) or come from these
sources:
- Mixkit, under the Mixkit Free License: 1247 rain, 2414 night insects, 2415 jungle thunderstorm, 2434 day birds,
  2456 river wildlife.
- xeno-canto XC251282, hoatzin, by Niels Krabbe, CC BY-SA 4.0 (via Wikimedia Commons; `footage/sfx/ep04_hoatzin_XC251282.wav`).
- BigSoundBank (Joseph Sardin), CC0, real field recordings replacing synthesis (creator 8 Dec): #822 "Many flies"
  (flies_01/02), #864 "Brooklet" (trickle_01), #1354 "Small Stream #4" (creek_01), #997 "Frogs #1" (frogs_01),
  #2478 "Passage of Small Propeller Plane" (smallplane_pass_01), #501 "Small airplane moving away" (smallplane_far_01).
  Sources in `footage/sfx/ep04_*_BSB*.wav` (OGGs in `dl_bsb*/`); `make_sfx.py` falls back to synthesis if missing.
  Replaced XC1198671 (CC0) on 8 Dec: its calls sit on a boat engine with a voice-like sweep, and read as people talking.
- Flies and her breath (`make_sfx.py body`) are procedural: noise and tones only, no recorded or cloned voice.

See `../sources.md`. No NC licences are used.

## Full mix on the laptop (less than 7 GB free RAM)

Mix in windows cut in narration pauses / gates, overlapping 0.25 s each side of a seam, then master once
(`master_parts.py` crossfades the overlaps; same -14 LUFS-I / -1 dBTP loop as `mix.py`). No per-stem files this way.

```
$b = 0,141.02,239.67,376.18,484.21,587.71,710.73,849.73,887.38    # v3 seams (no cue edge within 0.75 s)
$P = 0.25
for ($i=0; $i -lt 8; $i++) { $a = if ($i) { $b[$i]-$P } else { 0 }; $e = if ($i -eq 7) { $b[8] } else { $b[$i+1]+$P }
  & $PY mix.py --keep-cues --narr v3 --span $a $e --premaster --tag v3b }        # Hindi: add --wav <ep04_hi_fit3.wav>, --tag hi3
& $PY master_parts.py --tag v3b --pad $P
```

v3 (7 Dec 2026): `ep04_mix_v3b` (English, in Episode04) and `ep04_mix_hi3` (Hindi, YouTube's second audio track), both
887.38 s, -14.03 LUFS-I, -1.30 / -1.42 dBTP; seams checked for steps. The score is still the numpy sketch: the final
mix on Spartan renders it with FluidSynth + MuseScore_General.sf2.