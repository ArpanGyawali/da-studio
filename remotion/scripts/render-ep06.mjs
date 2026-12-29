// Episode 06 cut.   node scripts/render-ep06.mjs info | stills <dir> [rows 1,2,5-9] [at 0..1] | check <out.mp4> [from s] [to s] | full <out.mp4> [from s] [to s]
// check = the review copy with the narration text under the picture (no sound yet). full = the master picture, 1920x1080, video only; the mix is joined on afterwards. Env: SCALE, CONCURRENCY, CRF.
import { bundle } from "@remotion/bundler";
import { openBrowser, renderMedia, renderStill, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const [mode, ...args] = process.argv.slice(2);
// Only what this episode needs is served: copying every episode's media for each bundle takes minutes.
const pub = path.join(root, ".pub06");
fs.mkdirSync(path.join(pub, "episodes"), { recursive: true });
for (const d of ["brand", "episodes/06"]) if (!fs.existsSync(path.join(pub, d))) fs.symlinkSync(path.join(root, "public", d), path.join(pub, d), "junction");
const t0 = Date.now();
const log = (...a) => console.log(((Date.now() - t0) / 1000).toFixed(0).padStart(4) + "s", ...a);
const serveUrl = await bundle({ entryPoint: path.join(root, "src/index06.ts"), publicDir: pub });
log("bundled");
const id = mode === "check" ? "Ep06-Check" : "Ep06-Episode";
const composition = await selectComposition({ serveUrl, id, inputProps: {} });
const { cut } = composition.props;
const mmss = (s) => `${Math.floor(s / 60)}:${(s % 60).toFixed(1).padStart(4, "0")}`;

if (mode === "info") {
  for (const s of cut.shots) console.log(String(s.row).padStart(3), s.line, mmss(s.start), (s.end - s.start).toFixed(2), s.pic.clip ?? s.pic.file ?? s.over.map((o) => o.c).join("+"), s.missing ? `(for ${s.missing})` : "");
  console.log("AUDIT", cut.audit.length ? "\n" + cut.audit.join("\n") : "clean", "\nlength", mmss(cut.seconds));
} else if (mode === "stills") {
  const [dir, which, at = "0.6"] = args;
  fs.mkdirSync(dir, { recursive: true });
  const want = new Set((which ?? "").split(",").filter(Boolean).flatMap((p) => { const [a, b] = p.split("-").map(Number); return Array.from({ length: (b || a) - a + 1 }, (_, k) => a + k); }));
  const todo = cut.shots.filter((s) => !want.size || want.has(s.row));
  const puppeteerInstance = await openBrowser("chrome");
  await Promise.all([0, 1, 2, 3].map(async () => {
    for (let s; (s = todo.shift()); ) {
      const frame = Math.min(composition.durationInFrames - 1, Math.round((s.start + (s.end - s.start) * Number(at)) * 30));
      await renderStill({ composition, serveUrl, puppeteerInstance, output: path.join(dir, `${String(s.row).padStart(2, "0")}_${s.line}.jpg`), frame, imageFormat: "jpeg", jpegQuality: 85, scale: Number(process.env.SCALE ?? 0.4), timeoutInMilliseconds: 90000 });
    }
  }));
  await puppeteerInstance.close({ silent: true });
} else if (mode === "check" || mode === "full") {
  const full = mode === "full";
  const [out, a = "0", b = String(cut.seconds)] = args;
  fs.mkdirSync(path.dirname(out), { recursive: true });
  let last = -1;
  await renderMedia({
    composition, serveUrl, outputLocation: out, muted: true, codec: "h264", crf: Number(process.env.CRF ?? (full ? 17 : 20)), x264Preset: full ? "medium" : "fast", pixelFormat: "yuv420p", colorSpace: "bt709", imageFormat: "jpeg", jpegQuality: full ? 95 : 90,
    scale: full ? 1 : Number(process.env.SCALE ?? 2 / 3), concurrency: Number(process.env.CONCURRENCY ?? 6), timeoutInMilliseconds: 120000,
    frameRange: [Math.round(Number(a) * 30), Math.min(composition.durationInFrames, Math.round(Number(b) * 30)) - 1],
    onProgress: ({ progress: p }) => { const k = Math.floor(p * 10); if (k > last) { last = k; log(`${k * 10}%`); } },
  });
}
log("done");
process.exit(0);
