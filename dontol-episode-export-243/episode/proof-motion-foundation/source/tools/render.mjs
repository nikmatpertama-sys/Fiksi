// Render frames or stills with headless Chromium (SwiftShader WebGL). Adapted from kit/tools/render.mjs (MIT).
// usage: node tools/render.mjs <webDir> frames <outdir> <spec> [step] [quality] [w] [h] [msaa]
//        node tools/render.mjs <webDir> still <outdir> <id,id,...> [quality] [w] [h] [msaa]
import { chromium } from 'playwright'; import http from 'http'; import fs from 'fs'; import path from 'path';
const [,, root, mode, outdir, specA, ...rest] = process.argv;
// frames: <spec> [step] [quality] [w] [h] [msaa] ; still: <ids> [quality] [w] [h] [msaa]
const a4 = (mode === 'still' ? '1' : rest[0] ?? '1'), a5 = (mode === 'still' ? rest[0] : rest[1]) ?? (mode === 'still' ? '0.95' : '0.92'),
  a6 = (mode === 'still' ? rest[1] : rest[2]) ?? '1080', a7 = (mode === 'still' ? rest[2] : rest[3]) ?? '1920', a8 = (mode === 'still' ? rest[3] : rest[4]) ?? '4';
fs.mkdirSync(outdir, { recursive: true });
const srv = http.createServer((q, s) => {
  const p = path.join(root, decodeURIComponent(q.url.split('?')[0]));
  if (!fs.existsSync(p) || fs.statSync(p).isDirectory()) { s.writeHead(404); return s.end(); }
  const ct = p.endsWith('.js') ? 'text/javascript' : p.endsWith('.html') ? 'text/html' : 'application/octet-stream';
  s.writeHead(200, { 'Content-Type': ct }); fs.createReadStream(p).pipe(s);
}).listen(0);
await new Promise((r) => srv.on('listening', r));
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-dev-shm-usage'] });
const pg = await b.newPage({ viewport: { width: +a6, height: +a7 } });
pg.on('console', (m) => console.log('PAGE', m.text())); pg.on('pageerror', (e) => console.log('ERR', e.message));
await pg.goto(`http://localhost:${srv.address().port}/index.html?w=${a6}&h=${a7}&msaa=${a8}`);
await pg.waitForFunction(() => window.ready || window.err, null, { timeout: 180000 });
if (await pg.evaluate(() => window.err)) { console.log('page error', await pg.evaluate(() => window.err)); process.exit(1); }
const t0 = Date.now(); let n = 0;
if (mode === 'still') {
  for (const id of specA.split(',')) {
    const png = await pg.evaluate((id) => { window.renderStill(id); return document.getElementById('c').toDataURL('image/png'); }, id);
    fs.writeFileSync(path.join(outdir, `${id}.png`), Buffer.from(png.split(',')[1], 'base64')); n++;
    console.log('still', id);
  }
} else {
  let frames = [];
  for (const part of specA.split(',')) { if (part.includes('-')) { const [a, b2] = part.split('-').map(Number); for (let f = a; f <= b2; f += +a4) frames.push(f); } else frames.push(+part); }
  for (const f of frames) {
    const out = path.join(outdir, `f${String(f).padStart(4, '0')}.jpg`);
    if (process.env.RESUME && fs.existsSync(out)) continue;
    const d = await pg.evaluate(([f, q]) => { window.renderFrame(f); return document.getElementById('c').toDataURL('image/jpeg', q); }, [f, +a5]);
    fs.writeFileSync(out, Buffer.from(d.split(',')[1], 'base64')); n++;
    if (n % 25 === 0) console.log(`frame ${f} ${((Date.now() - t0) / n / 1000).toFixed(2)} s/frame`);
  }
}
console.log(`done ${n} ${mode}(s), ${((Date.now() - t0) / Math.max(n, 1) / 1000).toFixed(2)} s/item`);
await b.close(); srv.close();
