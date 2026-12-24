// Episode 05 graphics (folder Ep05-BA5390): preview stills and final clips.
// Same scheme as render-ep04.mjs. Clips: run on Spartan (conda env node22), never on the laptop.
// Stills are light (CPU): on the laptop use  $env:OUT="..\episodes\05-ba-5390\visuals"; $env:STILLS_DIR="previews"
//
//   node scripts/render-ep05.mjs stills [filter]   -> $OUT/stills/<id>.jpg (one frame each; overlays on a preview backing)
//   node scripts/render-ep05.mjs clips [filter]    -> $OUT/clips/<id>.mp4 (full frame, H.264 CRF 18)
//                                                     or <id>.webm (overlays, VP9 with alpha;
//                                                     OVERLAY_FORMAT=prores -> ProRes 4444 .mov)
//   node scripts/render-ep05.mjs props             -> ../episodes/05-ba-5390/visuals/ep05_props.json
//                                                     ({ id: { component, props, seconds, type } }, no render)
//
// The list of compositions, their type (overlay/full) and props come from src/Ep05/items05.ts.
// Env: OUT (default /data/gpfs/projects/punim0406/da_render/ep05_visuals), FORCE=1, CONCURRENCY.
import { bundle } from "@remotion/bundler";
import { renderMedia, renderStill, selectComposition } from "@remotion/renderer";
import { build } from "esbuild";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "..");
const repo = path.resolve(root, "..");
const OUT = process.env.OUT ?? "/data/gpfs/projects/punim0406/da_render/ep05_visuals";
const mode = process.argv[2] ?? "stills";
const filter = process.argv[3] ?? "";
const force = process.env.FORCE === "1";
const overlayFormat = process.env.OVERLAY_FORMAT ?? "webm";
const log = (...a) => console.log(new Date().toISOString().slice(11, 19), ...a);

// items05.ts is pure data: compile it on the fly and import it.
const tmp = path.join(os.tmpdir(), `items05-${process.pid}.mjs`);
await build({ entryPoints: [path.join(root, "src/Ep05/items05.ts")], bundle: true, format: "esm", platform: "node", outfile: tmp, logLevel: "silent" });
const { ITEMS05 } = await import(pathToFileURL(tmp).href);
fs.rmSync(tmp, { force: true });
const isOverlay = (id) => ITEMS05[id]?.type === "overlay";
// Representative preview frame (seconds) where the default (late, before the fade) is wrong.
const PREVIEW_AT = {
  "Ep05-ThreeBolts-1": 3, "Ep05-ThreeBolts-2": 3.5, "Ep05-ThreeBolts-3": 4.5,
  "Ep05-BoltPhoto-Whole": 3, "Ep05-BoltPhoto-Thin": 4, "Ep05-BoltPhoto-Gap": 5,
  "Ep05-BoltNut-1": 4.6, "Ep05-BoltNut-2": 7.5, "Ep05-Countersink": 6.5, "Ep05-TorqueTests": 7,
  "Ep05-Ninety-C": 1.95, "Ep05-Ninety-0": 4.5, "Ep05-Ninety-1a": 1.35, "Ep05-Ninety-2": 7.5,
  "Ep05-Radio-c05": 7, "Ep05-Radio-x15": 4.3, "Ep05-Radio-k16": 10.5,
  "Ep05-Sentence-Redacted": 3.5, "Ep05-Sentence-Reveal": 5.5, "Ep05-Title": 5.3,
  "Ep05-HUD-Climb": 8, "Ep05-HUD-Dive": 6, "Ep05-HUD-Kick": 7, "Ep05-HUD-Land": 3,
  "Ep05-27H-1": 5.5, "Ep05-27H-2": 9, "Ep05-27H-3": 5.5,
  "Ep05-FlightDeck-2": 3.5, "Ep05-FlightDeck-3": 7, "Ep05-FlightDeck-4": 6,
  "Ep05-Sector": 10, "Ep05-Route-3": 7, "Ep05-Runways": 9.5, "Ep05-Approach-7-5-4": 7,
  "Ep05-Fiche": 1.6, "Ep05-Roster-2": 3.2, "Ep05-Descent": 6.5, "Ep05-Fleet": 6,
};
const previewAt = (id) => PREVIEW_AT[id] ?? Math.max(0, Math.min(ITEMS05[id].seconds * 0.8, ITEMS05[id].seconds - 0.8));
const ids = Object.keys(ITEMS05).filter((i) => i.includes(filter));

if (mode === "props") {
  const file = path.join(repo, "episodes/05-ba-5390/visuals/ep05_props.json");
  const out = {};
  for (const id of Object.keys(ITEMS05)) {
    const { component, props, seconds, type } = ITEMS05[id];
    out[id] = { component, props, seconds, type };
  }
  fs.writeFileSync(file, JSON.stringify(out, null, 1) + "\n");
  log(`props (${Object.keys(out).length}) ->`, file);
  process.exit(0);
}

log("bundling…");
const serveUrl = await bundle({
  entryPoint: path.join(root, "src/index.ts"),
  publicDir: path.join(root, "public"),
});
if (mode === "thumbs") {
  // The three 1280 x 720 thumbnails, each also at 320 x 180 (the size it is judged at on a phone).
  const dir = path.join(OUT, "thumbs");
  fs.mkdirSync(dir, { recursive: true });
  // C (Thumb05-C-DontLetGo) is parked: it renders only when asked for by name
  for (const id of ["Thumb05-A1-22Minutes-Wide", "Thumb05-A2-22Minutes-Tight", "Thumb05-A3-HesOutside", "Thumb05-B-Bolt", "Thumb05-C1-DontLetGo-Right", "Thumb05-C2-DontLetGo-Bottom", "Thumb05-D1-HesOutside", "Thumb05-D2-17000ft", "Thumb05-D3-NoText", "Thumb05-E1-DontLetGo", "Thumb05-E2-22Minutes", "Thumb05-D1-HI", "Thumb05-E1-HI", ...(filter.includes("-C") ? ["Thumb05-C-DontLetGo"] : [])].filter((i) => i.includes(filter))) {
    const c = await selectComposition({ serveUrl, id });
    await renderStill({ composition: c, serveUrl, output: path.join(dir, `${id}.jpg`), inputProps: c.props, imageFormat: "jpeg", jpegQuality: 93 });
    await renderStill({ composition: c, serveUrl, output: path.join(dir, `${id}_320.jpg`), inputProps: c.props, scale: 0.25, imageFormat: "jpeg", jpegQuality: 90 });
    log("thumb", id);
  }
  process.exit(0);
}
// selectComposition per id: getCompositions() would evaluate every episode's metadata
// (ep01/ep02 read audio files that are not on every machine).
const comps = [];
for (const id of mode === "frames" ? [] : ids) {
  comps.push(await selectComposition({ serveUrl, id }));
}
log(`${comps.length} compositions`);

if (mode === "stills") {
  const stillsDir = path.join(OUT, process.env.STILLS_DIR ?? "stills");
  fs.mkdirSync(stillsDir, { recursive: true });
  for (const c of comps) {
    const file = path.join(stillsDir, `${c.id}.jpg`);
    if (!force && fs.existsSync(file)) continue;
    const frame = Math.min(c.durationInFrames - 1, Math.round(previewAt(c.id) * c.fps));
    // Overlays have no background: previews put a stand-in backing behind them (previewBacking).
    const inputProps = isOverlay(c.id) ? { ...c.props, previewBacking: true } : c.props;
    await renderStill({ composition: { ...c, props: inputProps }, serveUrl, output: file, frame, inputProps, scale: Number(process.env.SCALE ?? 1), imageFormat: "jpeg", jpegQuality: 85 });
    log("still", c.id, `frame ${frame}/${c.durationInFrames}`);
  }
} else if (mode === "frames") {
  // Several frames per composition, to judge the ANIMATION without rendering clips.
  //   FRAMES="Ep05-CanopySection@1,4,8,12.5,14,18;Ep05-OneOf92@0.5,1.4,2.6" (seconds)
  //   SCALE=0.5 (default 1) · BACKING=1 puts a bright preview backing behind the overlays.
  fs.mkdirSync(path.join(OUT, "frames"), { recursive: true });
  const scale = Number(process.env.SCALE ?? 1);
  for (const part of (process.env.FRAMES ?? "").split(";").filter(Boolean)) {
    const [id, times] = part.split("@");
    const c0 = await selectComposition({ serveUrl, id });
    const inputProps = process.env.BACKING === "1" && isOverlay(id) ? { ...c0.props, previewBacking: true } : c0.props;
    const c = c0;
    for (const t of times.split(",").map(Number)) {
      const frame = Math.min(c.durationInFrames - 1, Math.round(t * c.fps));
      const file = path.join(OUT, "frames", `${id}_${t.toFixed(1).padStart(4, "0")}s.jpg`);
      await renderStill({ composition: { ...c, props: inputProps }, serveUrl, output: file, frame, inputProps, scale, imageFormat: "jpeg", jpegQuality: 85 });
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
