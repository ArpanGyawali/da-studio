// Render the Episode 01 Shorts (compositions Ep01-Short-*, src/Shorts).
//
//   node scripts/render-shorts.mjs stills <compId> <outDir> <sec> [sec ...]   JPEG stills
//   node scripts/render-shorts.mjs video  <compId> <out.mp4>                  full Short, with preview narration
//   MUTED=1 ... video ...   picture only (the final audio is muxed by episodes/01-everest-1996/shorts/mux_shorts.sh)
//
// Env: SAFE=1 draws the platform UI zones on stills; CONCURRENCY (default: all CPUs).
// Videos are large: write them to /data/gpfs/projects/punim0406/da_shorts/, not into the repo.
import { bundle } from "@remotion/bundler";
import { renderMedia, renderStill, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "..");
const [mode, id, ...args] = process.argv.slice(2);
const log = (...a) => console.log(new Date().toISOString().slice(11, 19), ...a);
const inputProps = {
  ...(process.env.SAFE ? { showSafe: true } : {}),
  ...(process.env.MUTED ? { previewNarration: false } : {}),
};

log("bundling…");
const serveUrl = await bundle({ entryPoint: path.join(root, "src/index.ts"), publicDir: path.join(root, "public") });
const base = await selectComposition({ serveUrl, id, inputProps: {} });
const props = { ...base.props, ...inputProps };
const composition = await selectComposition({ serveUrl, id, inputProps: props });
const total = composition.durationInFrames;
log(`${id}: ${total} frames, ${(total / composition.fps).toFixed(2)} s`);

if (mode === "stills") {
  const [outDir, ...secs] = args;
  fs.mkdirSync(outDir, { recursive: true });
  for (const s of secs) {
    const frame = Math.min(total - 1, Math.round(Number(s) * composition.fps));
    const tag = process.env.SAFE ? "_safe" : "";
    const file = path.join(outDir, `${id}_t${Number(s).toFixed(1).padStart(4, "0")}${tag}.jpg`);
    await renderStill({ composition, serveUrl, output: file, frame, imageFormat: "jpeg", jpegQuality: 80, inputProps: props, scale: Number(process.env.SCALE ?? 0.5) });
    log("still", s, "->", file);
  }
} else if (mode === "video") {
  const [out] = args;
  await renderMedia({
    composition,
    serveUrl,
    inputProps: props,
    outputLocation: out,
    codec: "h264",
    muted: Boolean(process.env.MUTED),
    x264Preset: "slow",
    colorSpace: "bt709",
    crf: 18,
    pixelFormat: "yuv420p",
    imageFormat: "jpeg",
    jpegQuality: 92,
    concurrency: Number(process.env.CONCURRENCY ?? os.availableParallelism()),
    timeoutInMilliseconds: 120000,
  });
  log("video ->", out);
} else {
  console.error("usage: stills <id> <outDir> <sec...> | video <id> <out.mp4>");
  process.exit(1);
}
