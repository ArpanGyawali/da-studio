# Remotion: charts, maps and timelines

Runs with Node from the conda env `node22` (`conda activate node22`).

```
npm i                 # once
npm run dev           # Studio on port 3000; from your laptop: ssh -L 3000:localhost:3000 <spartan-node>
npm run lint          # eslint + typecheck
npx remotion render TurnaroundTimeline ../renders/NN-slug-turnaround.mp4 --props=../episodes/NN-slug/turnaround.json
npx remotion still TurnaroundTimeline frame.png --frame=300
```

## Templates

### `TurnaroundTimeline` (`src/TurnaroundTimeline/`)
An hour axis, an agreed turnaround line, and arrivals that pop in one by one in time
order. Arrivals before the turnaround are blue rings, those after are filled red dots
with "+1h 10m" offsets; a closing line gives the last arrival's lateness.

Props (see `schema.ts`; the defaults in `src/Root.tsx` are placeholder data):

| Prop | Meaning |
| --- | --- |
| `title`, `subtitle` | Heading text |
| `dayStart`, `dayEnd`, `turnaroundTime` | 24-hour `HH:MM` |
| `turnaroundLabel` | e.g. "Agreed turnaround" |
| `arrivals` | 1–12 of `{ name, time, timeLate? }`. Use `timeLate` when sources disagree: it shows "3 or 3:30 pm" and a range bar |
| `clock` | `12h` (default, for US/UK viewers) or `24h` |
| `showGapSummary` | Show "Last arrival +Xh past turnaround" at the end |
| `sourceNote` | On-screen source line, e.g. "Source: S3, S5" |

Every time must come from the episode's `sources.md`. Put an episode's values in
`episodes/NN-slug/turnaround.json` and pass it with `--props`. Length grows with the
number of arrivals (about 1.4 s each plus 7 s of intro and hold).
