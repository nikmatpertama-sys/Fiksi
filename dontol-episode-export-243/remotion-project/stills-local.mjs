import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import fs from "fs";
const frames = process.argv[2].split(",").map(Number);
const outDir = process.argv[3] || "/tmp/v6still";
fs.mkdirSync(outDir, { recursive: true });
const serveUrl = await bundle({ entryPoint: "src/index.ts" });
const browserExecutable = fs.readdirSync(process.env.HOME + "/.cache/ms-playwright")
  .filter(d => d.startsWith("chromium_headless_shell-")).sort()
  .map(d => `${process.env.HOME}/.cache/ms-playwright/${d}/chrome-headless-shell-linux64/chrome-headless-shell`)[0];
const composition = await selectComposition({ serveUrl, id: "Dontol2Anim", browserExecutable,
  chromiumOptions: { gl: "angle", disableWebSecurity: false } });
for (const frame of frames) {
  await renderStill({ composition, serveUrl, frame, output: `${outDir}/f${frame}.png`,
    scale: 0.5, browserExecutable, chromiumOptions: { gl: "angle" }, imageFormat: "png" });
  console.log("still", frame);
}
