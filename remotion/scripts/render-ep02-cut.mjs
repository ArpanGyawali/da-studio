// Render the episode 02 cut (composition "Ep02-Episode"), or parts of it. Same scheme as render-cut.mjs (ep01).
//
//   node scripts/render-ep02-cut.mjs info
//   node scripts/render-ep02-cut.mjs stills <outDir> <sec> [sec ...]    JPEG stills at programme seconds
//   node scripts/render-ep02-cut.mjs range <fromSec> <toSec> <out.mp4>   a section with the audio
//   node scripts/render-ep02-cut.mjs chunk <i> <n> <outDir>              chunk i of n, VIDEO ONLY (join: concat-ep02.sh)
//
// Env: SCALE (0.5 = 960x540 preview; default 1), CRF (default 17; previews use 26), CONCURRENCY, AUDIO (audioSrc
// override under public/, e.g. episodes/02/audio/ep02_mix_v1.wav). Outputs go to punim0406 only
// (/data/gpfs/projects/punim0406/da_render/ep02_edit/): single MP4s, never frame dumps.
import { bundle } from "@remotion/bundler";
import { renderMedia, renderStill, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "..");
const [mode, ...args] = process.argv.slice(2);
const concurrency = Number(process.env.CONCURRENCY ?? os.availableParallelism());
const crf = Number(process.env.CRF ?? 17);
const scale = Number(process.env.SCALE ?? 1);
const inputProps = process.env.AUDIO ? { audioSrc: process.env.AUDIO } : {};
const log = (...a) => console.log(new Date().toISOString().slice(11, 19), ...a);

log("bundling…");
const serveUrl = await bundle({ entryPoint: path.join(root, "src/index.ts"), publicDir: path.join(root, "public") });
// COMP=Ep02-Episode-Review renders the PRIVATE review cut (edl_review.json); default: the publishable cut.
const compId = process.env.COMP ?? "Ep02-Episode";
const composition = await selectComposition({ serveUrl, id: compId, inputProps });
const fps = composition.fps;
const total = composition.durationInFrames;
log(`${compId}: ${total} frames, ${(total / fps).toFixed(2)} s, audio ${composition.props.audioSrc}, scale ${scale}`);

const video = {
  timeoutInMilliseconds: 120000,
  codec: "h264",
  crf,
  x264Preset: "medium",
  pixelFormat: "yuv420p",
  imageFormat: "jpeg",
  jpegQuality: 92,
  colorSpace: "bt709",
  scale,
};
const progress = (label) => {
  let last = -1;
  return ({ progress: p }) => {
    const pc = Math.floor(p * 100);
    if (pc >= last + 5) {
      last = pc;
      log(label, `${pc}%`);
    }
  };
};

if (mode === "info") {
  console.log(JSON.stringify({ frames: total, seconds: total / fps, audio: composition.props }));
} else if (mode === "stills") {
  const [outDir, ...secs] = args;
  fs.mkdirSync(outDir, { recursive: true });
  for (const s of secs) {
    const frame = Math.min(total - 1, Math.round(Number(s) * fps));
    const file = path.join(outDir, `t${String(Number(s).toFixed(1)).padStart(7, "0")}.jpg`);
    await renderStill({ composition, serveUrl, output: file, frame, imageFormat: "jpeg", jpegQuality: 80, inputProps, scale: scale === 1 ? 0.5 : scale });
    log("still", s, "->", file);
  }
} else if (mode === "range") {
  const [a, b, out] = args;
  const t0 = Date.now();
  await renderMedia({
    composition, serveUrl, inputProps, outputLocation: out, concurrency,
    frameRange: [Math.round(Number(a) * fps), Math.min(total, Math.round(Number(b) * fps)) - 1],
    ...video, audioCodec: "aac", audioBitrate: "192k", onProgress: progress("range"),
  });
  log(`range ${a}-${b} s -> ${out} in ${((Date.now() - t0) / 1000).toFixed(0)} s`);
} else if (mode === "chunk") {
  const [i, n, outDir] = args.map((x, k) => (k < 2 ? Number(x) : x));
  fs.mkdirSync(outDir, { recursive: true });
  const per = Math.ceil(total / n);
  const from = i * per;
  const to = Math.min(total, (i + 1) * per) - 1;
  const out = path.join(outDir, `chunk_${String(i).padStart(2, "0")}.mp4`);
  const t0 = Date.now();
  await renderMedia({ composition, serveUrl, inputProps, outputLocation: out, concurrency, frameRange: [from, to], muted: true, ...video, onProgress: progress(`chunk ${i}/${n}`) });
  fs.writeFileSync(path.join(outDir, `chunk_${String(i).padStart(2, "0")}.json`), JSON.stringify({ from, to, frames: to - from + 1, seconds: ((Date.now() - t0) / 1000).toFixed(0) }));
  log(`chunk ${i}/${n} frames ${from}-${to} -> ${out} in ${((Date.now() - t0) / 1000).toFixed(0)} s`);
} else {
  console.error("usage: render-ep02-cut.mjs info|stills|range|chunk …");
  process.exit(1);
}
