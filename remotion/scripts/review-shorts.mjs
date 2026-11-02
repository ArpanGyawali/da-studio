// Review stills for the Ep01 Shorts, one bundle for everything:
//   node scripts/review-shorts.mjs <outDir> [compId ...]
// For each Short: 0.0 / 0.3 / 1.0 / 3.0 s, the middle of every card (and a HUD after its flip), the
// middle of each silence window, the last frame (loop), two caption frames, the end
// card at +0.5 and +2.5 s. Each time is rendered three ways:
//   <id>_t<sec>.jpg       the upload look
//   <id>_t<sec>_ui.jpg    with the mock Shorts player UI (uiPreview)
//   <id>_t<sec>_bg.png    picture + scrims only (hideText), for the contrast check
// EXTRA="0.3,12" adds more times. Writes <outDir>/review_times.json (time -> what is on screen) for the checker.
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "..");
const [outDir, ...only] = process.argv.slice(2);
const ids = only.length ? only : ["Ep01-Short-1-Rule", "Ep01-Short-2-Bottles", "Ep01-Short-3-LeftForDead", "Ep01-Short-4-Lopsang"];
fs.mkdirSync(outDir, { recursive: true });
const log = (...a) => console.log(new Date().toISOString().slice(11, 19), ...a);
const serveUrl = await bundle({ entryPoint: path.join(root, "src/index.ts"), publicDir: path.join(root, "public") });
const index = {};
for (const id of ids) {
  const base = await selectComposition({ serveUrl, id, inputProps: {} });
  const tl = base.props.timeline;
  const fps = base.fps;
  const times = new Map();
  const add = (t, what) => {
    const k = Math.max(0, Math.min(tl.duration - 1 / fps, Math.round(t * 10) / 10));
    times.set(k, [...(times.get(k) ?? []), what]);
  };
  add(0, "frame 1");
  add(0.3, "0.3 s");
  add(1, "1.0 s");
  add(3, "3.0 s");
  for (const [a, b] of tl.silence ?? []) add((a + b) / 2, "1.0 s silence");
  add(tl.duration - 1 / fps, "last frame (loop)");
  for (const x of (process.env.EXTRA ?? "").split(",").filter(Boolean)) add(Number(x), `${x} s`);
  for (const c of tl.cards) {
    if (c.kind === "question") {
      add(c.start + 0.5, "end card +0.5");
      add(c.start + 2.5, "end card +2.5");
    } else {
      add((c.start + c.end) / 2, `${c.kind} ${c.text ?? c.name ?? c.label ?? c.head ?? ""}`.trim());
      if (c.flipAt !== undefined) add(c.start + c.flipAt + 0.4, `${c.kind} flipped ${c.b ?? ""}`.trim());
    }
  }
  const caps = tl.captions.filter((g) => g.e - g.s > 0.6);
  for (const g of [caps[Math.floor(caps.length / 3)], caps[Math.floor((2 * caps.length) / 3)]]) {
    if (g) add(g.s + 0.3, `caption ${g.words.map((w) => w.w).join(" ")}`);
  }
  index[id] = {};
  for (const [t, what] of [...times.entries()].sort((a, b) => a[0] - b[0])) {
    const frame = Math.round(t * fps);
    const tag = `${id}_t${t.toFixed(1).padStart(4, "0")}`;
    for (const [suffix, props, fmt] of [["", {}, "png"], ["_ui", { uiPreview: true }, "jpeg"], ["_bg", { hideText: true }, "png"]]) {
      const inputProps = { ...base.props, ...props };
      const comp = await selectComposition({ serveUrl, id, inputProps });
      await renderStill({ composition: comp, serveUrl, output: path.join(outDir, `${tag}${suffix}.${fmt === "png" ? "png" : "jpg"}`), frame, imageFormat: fmt, ...(fmt === "jpeg" ? { jpegQuality: 88 } : {}), inputProps });
    }
    index[id][t.toFixed(1)] = what;
    log(id, t.toFixed(1), what.join(" | "));
  }
}
fs.writeFileSync(path.join(outDir, "review_times.json"), JSON.stringify(index, null, 1));
