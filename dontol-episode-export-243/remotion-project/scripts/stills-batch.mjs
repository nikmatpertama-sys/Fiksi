// Batch still renderer for QC strips (local headless shell + extracted libs).
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition, openBrowser } from "@remotion/renderer";
import fs from "fs";
import path from "path";

const frames = process.argv[2].split(",").map(Number);
const outDir = process.argv[3] || "/tmp/stills";
const scale = Number(process.argv[4] || 0.5);
const compId = process.argv[5] || "Dontol2Anim";
fs.mkdirSync(outDir, { recursive: true });
const serveUrl = await bundle({ entryPoint: "src/index.ts" });
const browserExecutable = path.resolve(
  "node_modules/.remotion/chrome-headless-shell/158.0.8127.2-remotion-v3/linux64/chrome-headless-shell-linux64/chrome-headless-shell");
const chromiumOptions = { gl: "swangle" };
const browser = await openBrowser("chrome", { browserExecutable, chromiumOptions });
const composition = await selectComposition({ serveUrl, id: compId, browserExecutable, chromiumOptions, puppeteerInstance: browser });
for (const frame of frames) {
  await renderStill({ composition, serveUrl, frame, output: `${outDir}/f${String(frame).padStart(5, "0")}.jpg`,
    scale, browserExecutable, chromiumOptions, imageFormat: "jpeg", jpegQuality: 88, puppeteerInstance: browser });
  console.log("still", frame);
}
await browser.close({ silent: true });
