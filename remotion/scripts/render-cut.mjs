// Render the finished episode cut (composition "Ep01-Episode"), or parts of it.
//
//   node scripts/render-cut.mjs stills <outDir> <sec> [sec ...]   JPEG stills at programme seconds
//   node scripts/render-cut.mjs range <fromSec> <toSec> <out.mp4>  a section, with the mix audio
//   node scripts/render-cut.mjs chunk <i> <n> <outDir>             chunk i (0-based) of n, VIDEO ONLY
//   node scripts/render-cut.mjs info                               duration and frame count
//
// Chunks are H.264 with identical settings and frame-exact boundaries, so they concatenate
// losslessly (scripts/concat-cut.sh muxes the WAV as AAC 320k on top).
// Env: CONCURRENCY (default: all CPUs), CRF (default 17), AUDIO (audioSrc override, a path
// under public/, e.g. episodes/01/audio/ep01_mix_v4_score.wav).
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
const inputProps = process.env.AUDIO ? { audioSrc: process.env.AUDIO } : {};
const log = (...a) => console.log(new Date().toISOString().slice(11, 19), ...a);

log("bundling…");
const serveUrl = await bundle({
  entryPoint: path.join(root, "src/index.ts"),
  publicDir: path.join(root, "public"),
});
const composition = await selectComposition({ serveUrl, id: "Ep01-Episode", inputProps });
const fps = composition.fps;
const total = composition.durationInFrames;
log(`Ep01-Episode: ${total} frames, ${(total / fps).toFixed(2)} s, audio ${composition.props.audioSrc}`);

const video = {
  // A stuck frame fails after 2 min instead of hanging the job (Slurm can then rerun the chunk).
  timeoutInMilliseconds: 120000,
  codec: "h264",
  crf,
  x264Preset: "medium",
  pixelFormat: "yuv420p",
  imageFormat: "jpeg",
  jpegQuality: 95,
  colorSpace: "bt709",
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
    await renderStill({ composition, serveUrl, output: file, frame, imageFormat: "jpeg", jpegQuality: 85, inputProps });
    log("still", s, "->", file);
  }
} else if (mode === "range") {
  const [a, b, out] = args;
  const t0 = Date.now();
  await renderMedia({
    composition,
    serveUrl,
    inputProps,
    outputLocation: out,
    concurrency,
    frameRange: [Math.round(Number(a) * fps), Math.min(total, Math.round(Number(b) * fps)) - 1],
    ...video,
    audioCodec: "aac",
    audioBitrate: "320k",
    onProgress: progress("range"),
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
  await renderMedia({
    composition,
    serveUrl,
    inputProps,
    outputLocation: out,
    concurrency,
    frameRange: [from, to],
    muted: true,
    ...video,
    onProgress: progress(`chunk ${i}/${n}`),
  });
  fs.writeFileSync(
    path.join(outDir, `chunk_${String(i).padStart(2, "0")}.json`),
    JSON.stringify({ from, to, frames: to - from + 1, seconds: ((Date.now() - t0) / 1000).toFixed(0) }),
  );
  log(`chunk ${i}/${n} frames ${from}-${to} -> ${out} in ${((Date.now() - t0) / 1000).toFixed(0)} s`);
} else {
  console.error("usage: render-cut.mjs stills|range|chunk|info …");
  process.exit(1);
}
