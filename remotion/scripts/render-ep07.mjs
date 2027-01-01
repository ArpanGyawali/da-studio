// Episode 07 cut.   node scripts/render-ep07.mjs stills <dir> [rows 1,2,5-9] [at 0.2,0.8] | check <out.mp4> [from s] [to s] | full <out.mp4> [from s] [to s]
// check = small copy with the narration (sound, and a strip of text). full = the master picture, 1920x1080, no sound; needs the creator's yes.
// Env: SCALE, CONCURRENCY, CRF, GL (default angle: the browser draws on the graphics card).
import { bundle } from "@remotion/bundler";
import { openBrowser, renderMedia, renderStill, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const [mode, ...args] = process.argv.slice(2);
const cut = JSON.parse(fs.readFileSync(path.join(root, "src/Ep07Edit/cut07.json"), "utf8"));
const pub = path.join(root, ".pub07");
fs.mkdirSync(path.join(pub, "episodes"), { recursive: true });
for (const d of ["brand", "episodes/07"]) if (!fs.existsSync(path.join(pub, d))) fs.symlinkSync(path.join(root, "public", d), path.join(pub, d), "junction");
const t0 = Date.now();
const log = (...a) => console.log(((Date.now() - t0) / 1000).toFixed(0).padStart(4) + "s", ...a);
const chromiumOptions = { gl: process.env.GL ?? "angle" };
const serveUrl = await bundle({ entryPoint: path.join(root, "src/index07.ts"), publicDir: pub });
log("bundled");
const composition = await selectComposition({ serveUrl, id: mode === "check" ? "Ep07-Check" : "Ep07-Episode", inputProps: {}, chromiumOptions });

if (mode === "stills") {
  const [dir, which, at = "0.6"] = args;
  fs.mkdirSync(dir, { recursive: true });
  const want = new Set((which ?? "").split(",").filter(Boolean).flatMap((p) => { const [a, b] = p.split("-").map(Number); return Array.from({ length: (b || a) - a + 1 }, (_, k) => a + k); }));
  const todo = [...cut.shots, { n: cut.shots.length + 1, line: "end", from: cut.film, to: cut.frames }].filter((s) => !want.size || want.has(s.n)).flatMap((s) => at.split(",").map((q) => ({ s, q: Number(q) })));
  const puppeteerInstance = await openBrowser("chrome", { chromiumOptions });
  await Promise.all(Array.from({ length: Number(process.env.CONCURRENCY ?? 3) }, async () => {
    for (let j; (j = todo.shift()); ) {
      const frame = Math.min(j.s.to - 1, Math.round(j.s.from + (j.s.to - j.s.from) * j.q));
      const output = path.join(dir, `${String(j.s.n).padStart(3, "0")}_${j.s.line}_${Math.round(j.q * 100)}.jpg`);
      await renderStill({ composition, serveUrl, puppeteerInstance, chromiumOptions, output, frame, imageFormat: "jpeg", jpegQuality: 85, scale: Number(process.env.SCALE ?? 0.4), timeoutInMilliseconds: 90000 });
    }
  }));
  await puppeteerInstance.close({ silent: true });
} else if (mode === "check" || mode === "full") {
  const full = mode === "full";
  const [out, a = "0", b = String(cut.frames / 30)] = args;
  fs.mkdirSync(path.dirname(out), { recursive: true });
  let last = -1;
  await renderMedia({
    composition, serveUrl, chromiumOptions, outputLocation: out, muted: full, codec: "h264", crf: Number(process.env.CRF ?? (full ? 17 : 21)), x264Preset: full ? "medium" : "fast", pixelFormat: "yuv420p", colorSpace: "bt709", imageFormat: "jpeg", jpegQuality: full ? 95 : 90,
    scale: full ? 1 : Number(process.env.SCALE ?? 0.5), concurrency: Number(process.env.CONCURRENCY ?? 3), timeoutInMilliseconds: 120000,
    frameRange: [Math.round(Number(a) * 30), Math.min(composition.durationInFrames, Math.round(Number(b) * 30)) - 1],
    onProgress: ({ progress: p }) => { const k = Math.floor(p * 10); if (k > last) { last = k; log(`${k * 10}%`); } },
  });
}
log("done");
process.exit(0);
