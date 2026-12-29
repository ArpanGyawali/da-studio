// Episode 06 Shorts, 1080x1920.   node scripts/render-ep06-shorts.mjs stills <dir> <id> [seconds 0,1.5,...]   |   render <out.mp4> <id>
// stills without times: one per picture, at 60 % of it, plus frame 1. Env: SCALE (0.35), CONCURRENCY (6), CRF (17).
import { bundle } from "@remotion/bundler";
import { openBrowser, renderMedia, renderStill, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const [mode, out, id, times] = process.argv.slice(2);
const pub = path.join(root, ".pub06"); // only what this episode needs is served
fs.mkdirSync(path.join(pub, "episodes"), { recursive: true });
for (const d of ["brand", "episodes/06"]) if (!fs.existsSync(path.join(pub, d))) fs.symlinkSync(path.join(root, "public", d), path.join(pub, d), "junction");
const t0 = Date.now();
const log = (...a) => console.log(((Date.now() - t0) / 1000).toFixed(0).padStart(4) + "s", ...a);
const serveUrl = await bundle({ entryPoint: path.join(root, "src/index06shorts.ts"), publicDir: pub });
log("bundled");
const composition = await selectComposition({ serveUrl, id, inputProps: {} });
const tl = composition.props.timeline;

if (mode === "stills") {
  fs.mkdirSync(out, { recursive: true });
  const todo = times ? times.split(",").map(Number) : [0, ...tl.pics.map((p) => p.t0 + p.dur * 0.6)];
  const puppeteerInstance = await openBrowser("chrome");
  await Promise.all([0, 1, 2, 3].map(async () => {
    for (let s; (s = todo.shift()) !== undefined; )
      await renderStill({ composition, serveUrl, puppeteerInstance, output: path.join(out, `${s.toFixed(2).padStart(5, "0")}.jpg`), frame: Math.min(composition.durationInFrames - 1, Math.round(s * 30)), imageFormat: "jpeg", jpegQuality: 88, scale: Number(process.env.SCALE ?? 0.35), timeoutInMilliseconds: 90000 });
  }));
  await puppeteerInstance.close({ silent: true });
} else if (mode === "render") {
  fs.mkdirSync(path.dirname(out), { recursive: true });
  let last = -1;
  await renderMedia({
    composition, serveUrl, outputLocation: out, codec: "h264", crf: Number(process.env.CRF ?? 17), x264Preset: "medium", pixelFormat: "yuv420p", colorSpace: "bt709", imageFormat: "jpeg", jpegQuality: 95, audioBitrate: "320k",
    concurrency: Number(process.env.CONCURRENCY ?? 6), timeoutInMilliseconds: 120000,
    onProgress: ({ progress: p }) => { const k = Math.floor(p * 5); if (k > last) { last = k; log(`${k * 20}%`); } },
  });
}
fs.rmSync(serveUrl, { recursive: true, force: true });
log("done");
process.exit(0);
