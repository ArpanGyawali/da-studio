// Render previews (stills) or final clips for one Remotion folder prefix.
//
//   node scripts/render-episode.mjs previews [filter]   -> ../episodes/01-everest-1996/visuals/previews/*.jpg
//   node scripts/render-episode.mjs clips [filter]      -> ../renders/01-everest-1996/*.mp4 / *.mov
//   node scripts/render-episode.mjs props               -> ../episodes/01-everest-1996/visuals/*.json
//
// [filter] is a substring of the composition id (e.g. "Radio"). Bundles once.
// Env: CONCURRENCY (default 4), EPISODE_DIR (default 01-everest-1996),
// OVERLAY_FORMAT (webm | prores, default webm), FORCE=1 to re-render existing files.
import { bundle } from "@remotion/bundler";
import { getCompositions, renderMedia, renderStill } from "@remotion/renderer";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "..");
const repo = path.resolve(root, "..");
const episode = process.env.EPISODE_DIR ?? "01-everest-1996";
const mode = process.argv[2] ?? "previews";
const filter = process.argv[3] ?? "";
const concurrency = Number(process.env.CONCURRENCY ?? 4);
// Overlays: "webm" (VP9 with alpha, small; default) or "prores" (ProRes 4444, large).
const overlayFormat = process.env.OVERLAY_FORMAT ?? "webm";

// Which compositions belong to the episode set.
// (Ep01-Episode is the full cut; it renders with scripts/render-cut.mjs.)
const inSet = (id) =>
  /^(Ep01-|Brand-|Thumb-)/.test(id) && id !== "Ep01-Episode";
// Overlays render with alpha.
const isOverlay = (id) => /HUD|LowerThird|FootageLabel/.test(id);
// Representative frame for previews: fraction of the duration (default 0.72).
const PREVIEW_AT = {
  "Ep01-Timeline-Full": 0.97,
  "Ep01-Timeline-ColdOpen": 0.92,
  "Ep01-Timeline-TurnedBack": 0.9,
  "Ep01-ClockCard-ColdOpen": 0.85,
  "Ep01-RouteMap-Ascent": 0.9,
  "Ep01-Names-EightDied": 0.08,
  "Ep01-SherpaRoll-Credits": 0.42,
  "Ep01-Quote-LopsangFischer": 0.9,
  "Ep01-Quote-Hall": 0.9,
  "Ep01-Quote-Hansen": 0.9,
  "Ep01-Hypothermia-Heart": 0.88,
  "Ep01-Stat-SummitDial": 0.8,
  "Ep01-HUD-SummitWait": 0.85,
  "Ep01-HUD-OxygenCall": 0.6,
  "Brand-EndScreen": 0.5,
  "Ep01-Diagram-RopePlan": 0.85,
  "Ep01-Diagram-OxygenCache": 0.9,
  "Ep01-Map-SouthColNight": 0.6,
  "Ep01-Map-HelicopterRoute": 0.9,
  "Ep01-Stat-NearlyAnHour": 0.8,
  "Ep01-FootageLabel-AmaDablam": 0.5,
  "Ep01-FootageLabel-TrekkersQueue": 0.5,
  "Ep01-FootageLabel-TrekkersSetout": 0.5,
  "Ep01-FootageLabel-SummitRidge": 0.5,
  "Ep01-FootageLabel-Heli": 0.5,
  "Ep01-FootageLabel-Porters": 0.5,
  "Ep01-FootageLabel-Headlamp": 0.5,
  "Ep01-FootageLabel-Backpack": 0.5,
  "Ep01-FootageLabel-CramponsRope": 0.5,
  "Ep01-FootageLabel-IceAxe": 0.5,
  "Ep01-FootageLabel-Boudhanath": 0.5,
};

const log = (...a) => console.log(new Date().toISOString().slice(11, 19), ...a);

log("bundling…");
const serveUrl = await bundle({
  entryPoint: path.join(root, "src/index.ts"),
  publicDir: path.join(root, "public"),
});
const comps = (await getCompositions(serveUrl)).filter(
  (c) => inSet(c.id) && c.id.includes(filter),
);
log(`${comps.length} compositions`);

if (mode === "props") {
  const out = path.join(repo, "episodes", episode, "visuals");
  fs.mkdirSync(out, { recursive: true });
  for (const c of comps) {
    if (!c.id.startsWith("Ep01-")) continue;
    fs.writeFileSync(
      path.join(out, `${c.id}.json`),
      JSON.stringify(c.defaultProps, null, 2) + "\n",
    );
  }
  log("props written to", out);
} else if (mode === "previews") {
  const out = path.join(repo, "episodes", episode, "visuals", "previews");
  fs.mkdirSync(out, { recursive: true });
  for (const c of comps) {
    const frame = Math.min(
      c.durationInFrames - 1,
      Math.round((PREVIEW_AT[c.id] ?? 0.72) * c.durationInFrames),
    );
    const file = path.join(out, `${c.id}.jpg`);
    await renderStill({
      composition: c,
      serveUrl,
      output: file,
      frame,
      imageFormat: "jpeg",
      jpegQuality: 80,
    });
    log("still", c.id, `frame ${frame}/${c.durationInFrames}`);
  }
} else if (mode === "clips") {
  const out = path.join(repo, "renders", episode);
  fs.mkdirSync(out, { recursive: true });
  for (const c of comps) {
    if (c.durationInFrames <= 1 || c.id.startsWith("Thumb-")) {
      const file = path.join(out, `${c.id}.png`);
      await renderStill({
        composition: c,
        serveUrl,
        output: file,
        imageFormat: "png",
      });
      log("still", c.id);
      continue;
    }
    const overlay = isOverlay(c.id);
    const prores = overlay && overlayFormat === "prores";
    const ext = overlay ? (prores ? "mov" : "webm") : "mp4";
    const file = path.join(out, `${c.id}.${ext}`);
    // Resume: skip clips already rendered (delete a file to force a re-render).
    if (fs.existsSync(file) && fs.statSync(file).size > 0 && !process.env.FORCE) {
      log("skip", c.id, "(exists)");
      continue;
    }
    const t0 = Date.now();
    await renderMedia({
      composition: c,
      serveUrl,
      outputLocation: file,
      concurrency,
      ...(prores
        ? {
            codec: "prores",
            proResProfile: "4444",
            imageFormat: "png",
            pixelFormat: "yuva444p10le",
          }
        : overlay
          ? { codec: "vp9", imageFormat: "png", pixelFormat: "yuva420p", crf: 30 }
          : { codec: "h264", crf: 18, imageFormat: "jpeg", jpegQuality: 90 }),
    });
    log(
      "clip",
      c.id,
      `${(c.durationInFrames / c.fps).toFixed(1)} s`,
      `in ${((Date.now() - t0) / 1000).toFixed(0)} s`,
    );
  }
} else {
  console.error("mode must be previews | clips | props");
  process.exit(1);
}
