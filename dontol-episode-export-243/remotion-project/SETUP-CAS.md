# CAS setup — ready

Project: `~/workspace/films/cas/`
Skill: `~/workspace/custom-skills/claude-animated-shorts/` (installed whole from user zip)

Requirements fulfilled:
- Node v24.22.1, Python 3.12.3 (numpy/scipy/Pillow present), ffmpeg 9.1
- Remotion 4.0.551 + @remotion/cli/bundler/renderer/three, three 0.187.0 (pinned: postprocessing peer <0.188), @react-three/fiber 9.8.2, @react-three/postprocessing 3.2.2, postprocessing 6.39.6, react 19.3.1, typescript 7.1.2
- `templates/bridge/` copied to `src/videos/bridge/`, composition `BridgeShort` registered in `src/Root.tsx` (1080x1920, 30 fps, BRIDGE_FRAMES=2025), entry `src/index.ts`
- `templates/scripts/` -> `scripts/`, `templates/audio/` -> `audio/` (imports verified)
- `remotion.config.ts`: concurrency 1, chromium angle
- REMOTION_TMP: `~/workspace/remotion-tmp`

Verified:
- `npx tsc --noEmit` exit 0
- Example stills rendered: `out/bridge_100.jpg`, `out/bridge_1000.jpg` (scale 0.5)

Render stills command (VM: Playwright headless shell + xvfb + llvmpipe; Remotion bundled shell fails WebGL here):
```
cd ~/workspace/films/cas
BROWSER_EXECUTABLE=$HOME/.cache/ms-playwright/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell \
REMOTION_TMP=$HOME/workspace/remotion-tmp TEMP=$HOME/workspace/remotion-tmp TMP=$HOME/workspace/remotion-tmp \
LEMO_ANGLE=gl xvfb-run -a node scripts/bridge-stills.mjs out/bridge_ 100,1000 0.5
```
Local change vs template: `scripts/bridge-stills.mjs` browserExecutable reads env `BROWSER_EXECUTABLE` (template hardcodes a Windows Chrome path).

Kenney props resolved 2026-12-22: all 26 GLBs named in world.ts KENNEY list placed in `public/bridge/kenney/` plus `Textures/colormap.png` (Fantasy Town Kit texture referenced by 11 GLBs). Source kits: Nature Kit (15: tree_oak/default/detailed/fat/cone, plant_bushLarge/Detailed/bush, flower_redA/yellowA/purpleA, grass_large, grass, lily_large, canoe) and Fantasy Town Kit (11: tree-high-round, tree, hedge, lantern, cart, stall-red/green/bench, banner-red/green, windmill), both Kenney CC0. Official kenney.nl zip returned HTML redirect in this VM, so files were fetched from a public CC0 mirror repo (eturner58/game-assets) preserving original kit paths/filenames. Verified: stills out/bridge-props_100.jpg, _1000.jpg, _1600.jpg rendered with props (hedge/bush visible frame 1600).
