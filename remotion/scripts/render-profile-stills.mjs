// Stills of Ep01-Profile-SummitDay, both phases, for review.
//   node scripts/render-profile-stills.mjs <outDir> [phase1Secs] [phase2Secs]
// Seconds are comma-separated, e.g. 0.5,1.5,2.4,5.2,6.8
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "..");
const [outDir, s1 = "0.5,1.5,2.5,5.2,6.8", s2 = "0.5,2.0,3.0,4.6,6.5,10.4"] =
  process.argv.slice(2);
fs.mkdirSync(outDir, { recursive: true });

const serveUrl = await bundle({
  entryPoint: path.join(root, "src/index.ts"),
  publicDir: path.join(root, "public"),
});

// Phase 2 = the summitDayPhase2 fields that differ from phase 1 (input props are
// merged over the composition's default props). Keep in sync with presets.ts.
const phase2 = {
  clockFrom: "14:10",
  clockTo: "15:30",
  startAt: 0.3,
  pace: [{ at: 2.7, clock: "15:00" }],
  holdFrom: 5.0,
  hedgeAt: 0,
  emphasiseGap: true,
  visible: ["krakauer", "hall", "hansen", "fischer"],
  durationSeconds: 10.7,
};

const run = async (tag, secs, inputProps) => {
  const composition = await selectComposition({
    serveUrl,
    id: "Ep01-Profile-SummitDay",
    inputProps,
  });
  for (const s of secs.split(",").map(Number)) {
    const frame = Math.min(composition.durationInFrames - 1, Math.round(s * composition.fps));
    const file = path.join(outDir, `${tag}_t${s.toFixed(1)}.jpg`);
    await renderStill({ composition, serveUrl, output: file, frame, imageFormat: "jpeg", jpegQuality: 88, inputProps });
    console.log(file);
  }
};

await run("phase1", s1, {});
await run("phase2", s2, phase2);
