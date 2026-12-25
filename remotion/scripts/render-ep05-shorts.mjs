// Episode 05 Shorts (folder "Ep05-Shorts", 1080x1920): review stills and final renders, one bundle for all.
//
//   node scripts/render-ep05-shorts.mjs stills <outDir> <step> [compId ...]   JPEG every <step> s (SCALE, default 0.35; START, default 0.2 s)
//   node scripts/render-ep05-shorts.mjs render <outDir> [compId ...]           H.264 MP4 with the Short's audio
//
// Env: CONCURRENCY, CRF (default 18). Outputs: episodes/05-ba-5390/visuals/renders/shorts/ (gitignored).
import { bundle } from "@remotion/bundler";
import { renderMedia, renderStill, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "..");
const [mode, outDir, ...rest] = process.argv.slice(2);
const ALL = ["Ep05-Short-1-Outside", "Ep05-Short-2-NeverLetGo", "Ep05-Short-3-TalkMeDown", "Ep05-Short-4-SayItAgain", "Ep05-Short-A-HesAlive", "Ep05-Short-B-TheBolt", "Ep05-Short-C-Alone"];
const log = (...a) => console.log(new Date().toISOString().slice(11, 19), ...a);
fs.mkdirSync(outDir, { recursive: true });

log("bundling");
const serveUrl = await bundle({ entryPoint: path.join(root, "src/index.ts"), publicDir: path.join(root, "public") });

if (mode === "stills") {
  const step = Number(rest[0] ?? 2.5);
  const ids = rest.length > 1 ? rest.slice(1) : ALL;
  const scale = Number(process.env.SCALE ?? 0.35);
  for (const id of ids) {
    const comp = await selectComposition({ serveUrl, id });
    for (let s = Number(process.env.START ?? 0.2); s * comp.fps < comp.durationInFrames; s += step) {
      const frame = Math.round(s * comp.fps);
      const out = path.join(outDir, `${id}_${String(Math.round(s * 10)).padStart(4, "0")}.jpg`);
      await renderStill({ serveUrl, composition: comp, frame, output: out, imageFormat: "jpeg", jpegQuality: 85, scale, timeoutInMilliseconds: 120000 });
    }
    log(id, "stills done");
  }
} else if (mode === "render") {
  const ids = rest.length ? rest : ALL;
  for (const id of ids) {
    const comp = await selectComposition({ serveUrl, id });
    const out = path.join(outDir, `${id}.mp4`);
    let last = -1;
    await renderMedia({
      serveUrl,
      composition: comp,
      codec: "h264",
      crf: Number(process.env.CRF ?? 18),
      x264Preset: "slow",
      pixelFormat: "yuv420p",
      imageFormat: "jpeg",
      jpegQuality: 95,
      colorSpace: "bt709",
      audioBitrate: "320k",
      outputLocation: out,
      concurrency: Number(process.env.CONCURRENCY ?? Math.max(1, os.availableParallelism() - 2)),
      timeoutInMilliseconds: 180000,
      onProgress: ({ progress }) => {
        const pc = Math.floor(progress * 100);
        if (pc >= last + 10) {
          last = pc;
          log(id, `${pc}%`);
        }
      },
    });
    log(id, "->", out);
  }
} else {
  console.error("mode: stills | render");
  process.exit(1);
}
// the bundle copies all of public/ into %TEMP% (GBs); remove it so repeated runs don't fill C:
fs.rmSync(serveUrl, { recursive: true, force: true });
