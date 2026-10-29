// Writes episodes/01-everest-1996/edit/profile_presets.json from
// src/MountainProfile/presets.ts (summitDayPhase1/2), so build_edl.py can pass the
// exact preset props to the Ep01-Profile-SummitDay shots. Re-run after editing presets.ts:
//   node scripts/export-profile-presets.mjs
import { build } from "esbuild";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const r = await build({
  stdin: {
    contents:
      'import { summitDayPhase1, summitDayPhase2 } from "./src/MountainProfile/presets";\n' +
      "export default { summitDayPhase1, summitDayPhase2 };",
    resolveDir: root,
    loader: "ts",
  },
  bundle: true,
  platform: "node",
  format: "esm",
  write: false,
  external: ["@remotion/*", "remotion"],
});
const tmp = path.join(root, `.presets-${process.pid}.mjs`);
fs.writeFileSync(tmp, r.outputFiles[0].text);
try {
  const mod = await import(pathToFileURL(tmp).href);
  const out = path.join(root, "../episodes/01-everest-1996/edit/profile_presets.json");
  fs.writeFileSync(out, JSON.stringify(mod.default, null, 1) + "\n");
  console.log("wrote", out);
} finally {
  fs.unlinkSync(tmp);
}
