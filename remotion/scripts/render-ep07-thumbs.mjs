// Episode 07 thumbnails. node scripts/render-ep07-thumbs.mjs OUT_DIR [filter]
import { bundle } from "@remotion/bundler"; import { renderStill, getCompositions, openBrowser } from "@remotion/renderer"; import path from "node:path"; import fs from "node:fs";
const [out, filter = ""] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
const pub = path.resolve(".pub07"); // the small public folder that render-ep07.mjs makes
const serveUrl = await bundle({ entryPoint: path.resolve("src/Ep07Edit/thumbs-entry.tsx"), publicDir: pub }); const browser = await openBrowser("chrome");
for (const c of await getCompositions(serveUrl, { puppeteerInstance: browser })) { if (!c.id.includes(filter)) continue;
  for (const [s, suf] of [[1, ""], [1 / 6, "_320"]]) await renderStill({ composition: c, serveUrl, output: path.join(out, `${c.id}${suf}.jpg`), imageFormat: "jpeg", jpegQuality: 92, scale: s, puppeteerInstance: browser });
  console.log(c.id); }
await browser.close({ silent: true });
process.exit(0);
