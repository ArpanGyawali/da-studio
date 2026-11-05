// Episode 02 previews: JPEG stills (one representative frame) and optional short MP4s.
// Outputs go to punim0406 (punim0401 is nearly full), never PNG sequences.
//
//   node scripts/render-ep02.mjs stills [filter]     -> $OUT/stills/<id>.jpg
//   node scripts/render-ep02.mjs mp4 <filter> [secs] -> $OUT/mp4/<id>.mp4 (first <secs> s, max 10)
//   node scripts/render-ep02.mjs props               -> ../episodes/02-manaslu-2022/visuals/ep02_props.json
//
// Env: OUT (default /data/gpfs/projects/punim0406/da_render/ep02_visuals), FORCE=1, CONCURRENCY.
// Check `check_project_usage` before a batch: stop if punim0406 files exceed 985k.
import { bundle } from "@remotion/bundler";
import { getCompositions, renderMedia, renderStill } from "@remotion/renderer";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "..");
const repo = path.resolve(root, "..");
const OUT = process.env.OUT ?? "/data/gpfs/projects/punim0406/da_render/ep02_visuals";
const mode = process.argv[2] ?? "stills";
const filter = process.argv[3] ?? "";
const secs = Math.min(10, Number(process.argv[4] ?? 10));
const force = process.env.FORCE === "1";
// Representative preview frame per composition, in seconds (default: 85 % of the duration).
const PREVIEW_AT = JSON.parse(fs.readFileSync(path.join(here, "ep02-preview-at.json"), "utf8"));
const log = (...a) => console.log(new Date().toISOString().slice(11, 19), ...a);

log("bundling…");
const serveUrl = await bundle({
  entryPoint: path.join(root, "src/index.ts"),
  publicDir: path.join(root, "public"),
});
const all = await getCompositions(serveUrl);
const comps = all.filter((c) => c.id.startsWith("Ep02-") && c.id.includes(filter));
log(`${comps.length} compositions`);

if (mode === "props") {
  const out = {};
  for (const c of comps) out[c.id] = c.defaultProps;
  const file = path.join(repo, "episodes/02-manaslu-2022/visuals/ep02_props.json");
  fs.writeFileSync(file, JSON.stringify(out, null, 1) + "\n");
  log("props ->", file);
} else if (mode === "stills") {
  fs.mkdirSync(path.join(OUT, "stills"), { recursive: true });
  for (const c of comps) {
    const file = path.join(OUT, "stills", `${c.id}.jpg`);
    if (!force && fs.existsSync(file)) continue;
    const at = PREVIEW_AT[c.id];
    const frame = Math.min(
      c.durationInFrames - 1,
      at !== undefined ? Math.round(at * c.fps) : Math.round(0.85 * c.durationInFrames),
    );
    await renderStill({ composition: c, serveUrl, output: file, frame, imageFormat: "jpeg", jpegQuality: 82 });
    log("still", c.id, `frame ${frame}/${c.durationInFrames}`);
  }
} else if (mode === "mp4") {
  fs.mkdirSync(path.join(OUT, "mp4"), { recursive: true });
  for (const c of comps) {
    const file = path.join(OUT, "mp4", `${c.id}.mp4`);
    if (!force && fs.existsSync(file)) continue;
    const last = Math.min(c.durationInFrames - 1, Math.round(secs * c.fps) - 1);
    await renderMedia({
      composition: c,
      serveUrl,
      codec: "h264",
      crf: 22,
      outputLocation: file,
      frameRange: [0, last],
      concurrency: Number(process.env.CONCURRENCY ?? 1),
    });
    log("mp4", c.id, `${last + 1} frames`);
  }
}
