// Episode 04 graphics (folder Ep04-Koepcke1971): preview stills and final clips.
// Same scheme as render-ep02.mjs. Run on Spartan (conda env node22), never on the laptop GPU.
//
//   node scripts/render-ep04.mjs stills [filter]   -> $OUT/stills/<id>.jpg (one frame each)
//   node scripts/render-ep04.mjs clips [filter]    -> $OUT/clips/<id>.mp4 (full frame, H.264 CRF 18)
//                                                     or <id>.webm (overlays, VP9 with alpha;
//                                                     OVERLAY_FORMAT=prores -> ProRes 4444 .mov)
//   node scripts/render-ep04.mjs props             -> ../episodes/04-koepcke-lansa-508/visuals/ep04_props.json
//
// Env: OUT (default /data/gpfs/projects/punim0406/da_render/ep04_visuals), FORCE=1, CONCURRENCY.
import { bundle } from "@remotion/bundler";
import { renderMedia, renderStill, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "..");
const repo = path.resolve(root, "..");
const OUT = process.env.OUT ?? "/data/gpfs/projects/punim0406/da_render/ep04_visuals";
const mode = process.argv[2] ?? "stills";
const filter = process.argv[3] ?? "";
const force = process.env.FORCE === "1";
const overlayFormat = process.env.OVERLAY_FORMAT ?? "webm";
// Overlays (alpha) vs full-frame graphics.
const OVERLAYS = ["Ep04-OneOf92", "Ep04-AltitudeDrop", "Ep04-Trial-TwoLessons", "Ep04-Trial-JourneyStrip"];
const isOverlay = (id) => OVERLAYS.some((o) => id === o || id.startsWith(`${o}-`));
// Every Ep04 composition, with its representative preview frame (seconds, after the last
// build). Add new compositions here.
const PREVIEW_AT = {
  "Ep04-OneOf92": 2.6,
  "Ep04-AltitudeDrop": 2.4,
  "Ep04-CanopySection": 15.2,
  "Ep04-MapBeat-Alone": 3,
  "Ep04-MapBeat-SearchOff": 1.5,
  "Ep04-Trial-TwoLessons": 4.5,
  "Ep04-Trial-JourneyStrip": 5,
  "Ep04-Trial-JourneyStrip-3": 5,
  "Ep04-Trial-TerrainFlyIn": 8,
};
const log = (...a) => console.log(new Date().toISOString().slice(11, 19), ...a);

log("bundling…");
const serveUrl = await bundle({
  entryPoint: path.join(root, "src/index.ts"),
  publicDir: path.join(root, "public"),
});
// selectComposition per id: getCompositions() would evaluate every episode's metadata
// (ep01/ep02 read audio files that are not on every machine).
const comps = [];
for (const id of mode === "frames" ? [] : Object.keys(PREVIEW_AT).filter((i) => i.includes(filter))) {
  comps.push(await selectComposition({ serveUrl, id }));
}
log(`${comps.length} compositions`);

if (mode === "props") {
  const out = {};
  for (const c of comps) out[c.id] = c.defaultProps;
  const file = path.join(repo, "episodes/04-koepcke-lansa-508/visuals/ep04_props.json");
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
    // Overlays have no background: JPEG shows them on black, which is enough to judge.
    await renderStill({ composition: c, serveUrl, output: file, frame, imageFormat: "jpeg", jpegQuality: 85 });
    log("still", c.id, `frame ${frame}/${c.durationInFrames}`);
  }
} else if (mode === "frames") {
  // Several frames per composition, to judge the ANIMATION without rendering clips.
  //   FRAMES="Ep04-CanopySection@1,4,8,12.5,14,18;Ep04-OneOf92@0.5,1.4,2.6" (seconds)
  //   SCALE=0.5 (default 1) · BACKING=1 puts a bright preview backing behind the overlays.
  fs.mkdirSync(path.join(OUT, "frames"), { recursive: true });
  const scale = Number(process.env.SCALE ?? 1);
  for (const part of (process.env.FRAMES ?? "").split(";").filter(Boolean)) {
    const [id, times] = part.split("@");
    const inputProps = process.env.BACKING === "1" && isOverlay(id) ? { previewBacking: true } : {};
    const c = await selectComposition({ serveUrl, id, inputProps });
    for (const t of times.split(",").map(Number)) {
      const frame = Math.min(c.durationInFrames - 1, Math.round(t * c.fps));
      const file = path.join(OUT, "frames", `${id}_${t.toFixed(1).padStart(4, "0")}s.jpg`);
      await renderStill({ composition: c, serveUrl, output: file, frame, inputProps, scale, imageFormat: "jpeg", jpegQuality: 85 });
      log("frame", id, `${t}s`);
    }
  }
} else if (mode === "clips") {
  fs.mkdirSync(path.join(OUT, "clips"), { recursive: true });
  for (const c of comps) {
    const alpha = isOverlay(c.id);
    const ext = alpha ? (overlayFormat === "prores" ? "mov" : "webm") : "mp4";
    const file = path.join(OUT, "clips", `${c.id}.${ext}`);
    if (!force && fs.existsSync(file)) continue;
    const opts = alpha
      ? overlayFormat === "prores"
        ? { codec: "prores", proResProfile: "4444", imageFormat: "png", pixelFormat: "yuva444p10le" }
        : { codec: "vp9", imageFormat: "png", pixelFormat: "yuva420p" }
      : { codec: "h264", crf: 18 };
    await renderMedia({
      composition: c,
      serveUrl,
      outputLocation: file,
      concurrency: Number(process.env.CONCURRENCY ?? 4),
      ...opts,
    });
    log("clip", c.id, `${c.durationInFrames} frames`, ext);
  }
}
