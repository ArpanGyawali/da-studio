// Dump every Ep01-/Brand- composition (component name, length, default props) to
// ../episodes/01-everest-1996/edit/registry.json, the catalogue edit/build_edl.py
// builds the cut from. Re-run after changing defaults in src/Root.tsx:
//   node scripts/export-registry.mjs
import { bundle } from "@remotion/bundler";
import { getCompositions } from "@remotion/renderer";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "..");
const out = path.resolve(root, "../episodes/01-everest-1996/edit/registry.json");

// Component per composition id, read from Root.tsx.
const src = fs.readFileSync(path.join(root, "src/Root.tsx"), "utf8");
const compOf = {};
for (const m of src.matchAll(/id="([^"]+)"\s+component=\{(\w+)\}/g)) compOf[m[1]] = m[2];

const serveUrl = await bundle({
  entryPoint: path.join(root, "src/index.ts"),
  publicDir: path.join(root, "public"),
});
const comps = (await getCompositions(serveUrl)).filter(
  (c) => /^(Ep01-|Brand-)/.test(c.id) && c.id !== "Ep01-Episode",
);
const reg = {};
for (const c of comps) {
  reg[c.id] = {
    component: compOf[c.id],
    seconds: +(c.durationInFrames / c.fps).toFixed(3),
    props: c.props,
  };
}
fs.writeFileSync(out, JSON.stringify(reg, null, 1) + "\n");
console.log(`${Object.keys(reg).length} compositions -> ${out}`);
