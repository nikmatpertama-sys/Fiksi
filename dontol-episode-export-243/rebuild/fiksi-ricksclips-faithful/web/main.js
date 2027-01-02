// FIKSI proof world engine — adapted from Ricks Clips Style Kit engine (kit/engine/main.js, MIT, StyleRicksClipskit).
// Kept from the kit: toon materials, painted-texture pipeline, sky shader, shadowed key light, ink (normal+depth edge) pass,
// depth-of-field pass, character cards as unlit billboards with contact blobs, camera/post hooks.
// Rewritten for FIKSI: office meeting room set + kampung yard set, story.js shot plan, rick.js cast cards.
import * as THREE from './lib/three.module.js';
import * as P from './paint.js';
import { SHOTS, TOTAL, FPS, shotAt, camAt, dofAt, lightFor, actorsAt, fxAt, STILLS, STILL_LIGHTS, SACKS, SACK_H, SACK_TIE_Y, SACK_TOP_Y, sackRadius, KID_WALKER, T as TIMELINE } from './story.js';
import { drawCharView, MULTIVIEW, K_UNIT, viewName } from './views.js';

const qs = new URLSearchParams(location.search);
const W = +qs.get('w') || 1080, H = +qs.get('h') || 1920, MSAA = qs.has('msaa') ? +qs.get('msaa') : 4;
const canvas = document.getElementById('c'); canvas.width = W; canvas.height = H;
const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.NoToneMapping;
renderer.autoClear = true;

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(40, W / H, 0.08, 1500);
const rx = (a) => a * Math.PI / 180;

// ---------- materials / textures (kit paint.js) ----------
const grad = (() => { const d = new Uint8Array([90, 90, 90, 255, 255, 255, 255, 255]); const t = new THREE.DataTexture(d, 2, 1); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t; })();
const toon = (opts) => new THREE.MeshToonMaterial({ gradientMap: grad, ...opts });
const texM = (c, rx_ = 1, ry_ = 1, color = '#ffffff') => toon({ map: P.tex(c, rx_, ry_), color: P.texColor ? '#fff' : color });
const cv2 = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
const signTex = (c, rep = false) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; t.wrapS = t.wrapT = rep ? THREE.RepeatWrapping : THREE.ClampToEdgeWrapping; return t; };
const flatMat = (c) => new THREE.MeshBasicMaterial({ map: signTex(c), toneMapped: false });
// kraft cardboard texture for parcels (fluted kraft tone + carton border), replaces the wood-grain box look
const cardTex = (() => { const [c, g] = cv2(256, 256); g.fillStyle = '#c79a62'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 256; i += 8) { g.fillStyle = i % 16 ? 'rgba(150,108,60,.10)' : 'rgba(230,200,150,.10)'; g.fillRect(0, i, 256, 2); } g.strokeStyle = 'rgba(120,84,44,.35)'; g.lineWidth = 3; g.strokeRect(6, 6, 244, 244); return c; })();
const M = {
  plank: texM(P.planks(1), 3, 4), tableTop: texM(P.planks(5), 3, 1.2), beam: texM(P.beam(2, [30, 38, 34]), 1, 1), wood: toon({ color: '#7a5434' }),
  wall: texM(P.plaster(8, 42), 1, 1), wallV: toon({ color: '#e9d7b4' }), ceiling: toon({ color: '#f5f0e4' }), trim: toon({ color: '#f4ecda' }),
  stone: texM(P.stone(4), 1, 1), roof: texM(P.roof(9), 2, 2), grass: texM(P.grass(6), 1, 1), dirt: texM(P.dirt(7), 14, 14), plaster: texM(P.plaster(18, 36), 1, 1),
  metal: toon({ color: '#b9c1c9' }), dark: toon({ color: '#33373d' }), iron: toon({ color: '#5c5a57' }), leaf: toon({ color: '#4f8a3c' }), leaf2: toon({ color: '#6fae4a' }),
  trunk: toon({ color: '#6a4a32' }), hill: toon({ color: '#7aa64c' }), hillFar: toon({ color: '#8fb070' }), mount: toon({ color: '#93a9bb' }),
  glass: new THREE.MeshBasicMaterial({ color: '#cdeaff', transparent: true, opacity: 0.38, toneMapped: false }),
  screen: new THREE.MeshBasicMaterial({ color: '#ffffff', toneMapped: false }),
  lamp: new THREE.MeshBasicMaterial({ color: '#fff6d8', toneMapped: false }), shade: toon({ color: '#2f7668' }),
  red: toon({ color: '#c0392b' }), teal: toon({ color: '#2f8f74' }), mustard: toon({ color: '#e0a020' }), blue: toon({ color: '#3f6fa8' }), violet: toon({ color: '#7a5aa0' }),
  cardboard: toon({ map: signTex(cardTex, true), color: '#ffffff' }), burlap: texM(P.beam(13, [36, 38, 62]), 1, 1), white: toon({ color: '#f4f1ea' }),
};

// ---------- ink / normal-depth contract (kit) ----------
const ndMat = new THREE.ShaderMaterial({
  vertexShader: `varying vec3 vN; varying float vD; void main(){ vN = normalize(normalMatrix*normal); vec4 mv = modelViewMatrix*vec4(position,1.); vD = -mv.z; gl_Position = projectionMatrix*mv; }`,
  fragmentShader: `varying vec3 vN; varying float vD; void main(){ vec3 n = normalize(vN); if(!gl_FrontFacing) n = -n; gl_FragColor = vec4(n*.5+.5, vD); }`,
  side: THREE.DoubleSide,
});
const cardNd = (map) => new THREE.ShaderMaterial({
  uniforms: { map: { value: map } },
  vertexShader: `varying vec2 vUv; varying float vD; void main(){ vUv=uv; vec4 mv = modelViewMatrix*vec4(position,1.); vD=-mv.z; gl_Position=projectionMatrix*mv; }`,
  fragmentShader: `uniform sampler2D map; varying vec2 vUv; varying float vD; void main(){ if(texture2D(map,vUv).a<.5) discard; gl_FragColor=vec4(0.,0.,0.,vD); }`,
  side: THREE.DoubleSide,
});

// ---------- helpers ----------
const add = (geo, mat, x = 0, y = 0, z = 0, parent = scene, opts = {}) => {
  const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = opts.cast ?? true; m.receiveShadow = true; parent.add(m); return m;
};
const box = (w, h, d) => new THREE.BoxGeometry(w, h, d);
const tbox = (w, h, d, t = 2) => {
  const g = box(w, h, d), uv = g.attributes.uv;
  const dims = [[d, h], [d, h], [w, d], [w, d], [w, h], [w, h]];
  for (let f = 0; f < 6; f++) for (let k = 0; k < 4; k++) { const i = f * 4 + k; uv.setXY(i, uv.getX(i) * dims[f][0] / t, uv.getY(i) * dims[f][1] / t); }
  return g;
};
const cyl = (r1, r2, h, seg = 14) => new THREE.CylinderGeometry(r1, r2, h, seg);
const panel = (tex, w, h, x, y, z, ry = 0) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: signTex(tex), toneMapped: false })); m.position.set(x, y, z); m.rotation.y = ry; scene.add(m); return m; };

// ---------- sky + clouds ----------
const skyU = { top: { value: new THREE.Color() }, hor: { value: new THREE.Color() }, sunDir: { value: new THREE.Vector3() }, sunCol: { value: new THREE.Color() }, sunSize: { value: 0 } };
const sky = new THREE.Mesh(new THREE.SphereGeometry(1200, 32, 16), new THREE.ShaderMaterial({
  uniforms: skyU, side: THREE.BackSide, depthWrite: false, fog: false,
  vertexShader: `varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `uniform vec3 top, hor, sunDir, sunCol; uniform float sunSize; varying vec3 vP;
    void main(){ float h = clamp(vP.y,0.,1.); vec3 c = mix(hor, top, pow(h, .55)); if(vP.y<0.) c = hor;
      float s = dot(normalize(vP), normalize(sunDir)); c += sunCol * (smoothstep(1.-sunSize, 1.-sunSize*.6, s) + .35*pow(max(s,0.), 24.)*step(.001,sunSize));
      gl_FragColor = vec4(c,1.); }`,
}));
sky.userData.sky = true; scene.add(sky);
const clouds = [];
{
  const cloudTex = (seed) => { const [c, g] = cv2(512, 300), r = P.rng(seed); g.clearRect(0, 0, 512, 300);
    for (let i = 0; i < 9; i++) { const x = 80 + r() * 340, y = 130 + r() * 60, rr = 45 + r() * 55; const gr = g.createRadialGradient(x, y, rr * 0.2, x, y, rr); gr.addColorStop(0, 'rgba(255,252,244,.98)'); gr.addColorStop(0.75, 'rgba(255,246,230,.85)'); gr.addColorStop(1, 'rgba(255,240,220,0)'); g.fillStyle = gr; g.beginPath(); g.arc(x, y, rr, 0, 7); g.fill(); }
    g.fillStyle = 'rgba(210,190,170,.25)'; for (let i = 0; i < 4; i++) { g.beginPath(); g.ellipse(120 + r() * 280, 190 + r() * 20, 70, 18, 0, 0, 7); g.fill(); }
    return c; };
  const r = P.rng(90);
  for (let i = 0; i < 12; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 0.586), new THREE.MeshBasicMaterial({ map: signTex(cloudTex(100 + i)), transparent: true, fog: false, depthWrite: false, toneMapped: false }));
    m.position.set(60 + (r() - 0.5) * 220, 26 + r() * 34, -40 - r() * 110); m.scale.setScalar(34 + r() * 30); m.userData.ndSkip = true; m.userData.baseX = m.position.x; m.userData.sp = 0.004 + r() * 0.004; m.renderOrder = -1; scene.add(m); clouds.push(m); }
}

// ---------- lights ----------
const hemi = new THREE.HemisphereLight('#ffffff', '#ffffff', 1); scene.add(hemi);
const sun = new THREE.DirectionalLight('#ffffff', 2); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.03; sun.shadow.radius = 2;
scene.add(sun); scene.add(sun.target);
scene.fog = new THREE.Fog('#ffffff', 40, 400);

// =====================================================================================
// SET 1 — OFFICE / RUANG RAPAT (Beat 1, "Kantor pengiriman, ruang rapat, Senin pagi")
// =====================================================================================
const OFF = { x0: -4.5, x1: 4.5, z0: -6, z1: 6, h: 3.2 };
const office = new THREE.Group(); scene.add(office);
const AO = (g, m, x, y, z, opts) => add(g, m, x, y, z, office, opts);

// screen texture: SCRIPT-mandated readable text
const screenCanvas = (() => {
  const [c, g] = cv2(1024, 640);
  g.fillStyle = '#f7f4ea'; g.fillRect(0, 0, 1024, 640);
  g.fillStyle = '#1f4e79'; g.fillRect(0, 0, 1024, 118);
  g.fillStyle = '#ffffff'; g.font = 'bold 62px "DejaVu Sans", sans-serif'; g.fillText('Agen Sukamaju', 42, 84);
  g.fillStyle = '#ffe9a8'; g.font = 'bold 34px "DejaVu Sans", sans-serif'; g.fillText('AGN-SKM-02', 740, 74);
  g.fillStyle = '#274b6d'; g.font = 'bold 30px "DejaVu Sans", sans-serif'; g.fillText('September - November', 44, 168);
  // chart frame
  g.strokeStyle = '#c9c2b0'; g.lineWidth = 3; g.beginPath(); g.moveTo(110, 220); g.lineTo(110, 560); g.lineTo(960, 560); g.stroke();
  for (let i = 0; i <= 4; i++) { const y = 560 - i * 85; g.strokeStyle = '#e2dccb'; g.lineWidth = 2; g.beginPath(); g.moveTo(110, y); g.lineTo(960, y); g.stroke(); g.fillStyle = '#7a7f86'; g.font = '24px "DejaVu Sans", sans-serif'; g.fillText(String(i * 250), 30, y + 8); }
  // bar 380 (max 1000 -> 380/1000 of 300px)
  const barH = 300 * 380 / 1000;
  g.fillStyle = '#2f8f74'; g.fillRect(220, 560 - barH, 150, barH);
  g.strokeStyle = '#153a30'; g.lineWidth = 6; g.strokeRect(220, 560 - barH, 150, barH);
  g.fillStyle = '#153a30'; g.font = 'bold 44px "DejaVu Sans", sans-serif'; g.fillText('380 paket', 178, 560 - barH - 22);
  // rent line at 750
  const y750 = 560 - 300 * 750 / 1000;
  g.strokeStyle = '#c0392b'; g.lineWidth = 8; g.setLineDash([26, 14]); g.beginPath(); g.moveTo(110, y750); g.lineTo(960, y750); g.stroke(); g.setLineDash([]);
  g.fillStyle = '#c0392b'; g.font = 'bold 40px "DejaVu Sans", sans-serif'; g.fillText('batas sewa 750 paket', 360, y750 - 20);
  // little parcel icons along x axis
  g.font = '30px "DejaVu Sans", sans-serif'; g.fillStyle = '#5d6b7a'; g.fillText('Sep', 240, 606); g.fillText('Okt', 380, 606); g.fillText('Nov', 520, 606);
  return c;
})();
M.screen.map = signTex(screenCanvas);

// structure
AO(tbox(9.4, 0.24, 12.4, 2.2), M.plank, 0, -0.12, 0, { cast: false });
AO(tbox(9.2, 0.12, 12.2, 2), M.ceiling, 0, OFF.h + 0.06, 0, { cast: false });
// rug
{ const [c, g] = cv2(512, 256); g.fillStyle = '#8b3a3a'; g.fillRect(0, 0, 512, 256); g.strokeStyle = '#e6c37a'; g.lineWidth = 14; g.strokeRect(22, 22, 468, 212); g.strokeStyle = '#2f6f6a'; g.lineWidth = 6; g.strokeRect(48, 46, 416, 164); g.fillStyle = '#e6c37a'; for (let i = 0; i < 9; i++) { g.beginPath(); g.ellipse(90 + i * 42, 128, 14, 26, 0, 0, 7); g.fill(); } const m = AO(new THREE.PlaneGeometry(6.4, 3.0), new THREE.MeshToonMaterial({ gradientMap: grad, map: signTex(c) }), 0, 0.02, 0, { cast: false }); m.rotation.x = -Math.PI / 2; }
// back wall (z=-6) with wainscot + trim
AO(tbox(9.2, 2.25, 0.22, 2), M.wall, 0, 2.07, -6.05);
AO(tbox(9.2, 1.05, 0.26, 1.2), M.beam, 0, 0.52, -6.03);
AO(tbox(9.3, 0.12, 0.34, 2), M.trim, 0, 1.06, -6.0);
AO(tbox(9.3, 0.14, 0.34, 2), M.trim, 0, 3.14, -6.0);
// left wall (x=-4.5) + right wall with window opening (z -2.2..1.2, y 1.05..2.45)
AO(tbox(0.22, 3.2, 12.2, 2), M.wall, -4.55, 1.6, 0);
AO(tbox(0.26, 1.05, 12.2, 1.2), M.beam, -4.53, 0.52, 0);
AO(tbox(0.34, 0.12, 12.2, 2), M.trim, -4.5, 1.06, 0);
AO(tbox(0.22, 3.2, 3.8, 2), M.wall, 4.55, 1.6, -4.1);   // right wall: z -6..-2.2
AO(tbox(0.22, 3.2, 4.8, 2), M.wall, 4.55, 1.6, 3.6);    // right wall: z 1.2..6
AO(tbox(0.22, 1.05, 3.4, 1.2), M.beam, 4.53, 0.52, -0.5); // right wall below window
AO(tbox(0.22, 0.75, 3.4, 2), M.wall, 4.55, 2.83, -0.5);   // right wall above window
// front wall (behind the starting camera)
AO(tbox(9.2, 3.2, 0.22, 2), M.wall, 0, 1.6, 6.05);
// window trim + mullions + sill + glass (right wall)
for (const z of [-2.2, 1.2]) AO(tbox(0.3, 1.6, 0.14, 2), M.trim, 4.44, 1.75, z);
for (const y of [1.05, 2.45]) AO(tbox(0.3, 0.14, 3.55, 2), M.trim, 4.44, y, -0.5);
AO(tbox(0.42, 0.1, 3.7, 2), M.trim, 4.38, 0.98, -0.5);
for (const z of [-0.95, 0.0, 0.95]) AO(tbox(0.12, 1.4, 0.08, 2), M.trim, 4.42, 1.75, z);
AO(tbox(0.12, 0.08, 3.4, 2), M.trim, 4.42, 1.8, -0.5);
{ const gl = AO(new THREE.PlaneGeometry(3.4, 1.4), M.glass, 4.47, 1.75, -0.5, { cast: false }); gl.rotation.y = -Math.PI / 2; gl.userData.ndSkip = true; }
// view outside the window: ground, tree, house, far hills (real depth / parallax)
AO(tbox(18, 0.3, 22, 3), M.grass, 13.5, -0.16, -0.5, { cast: false });
{ const g = new THREE.Group(); g.position.set(8.6, 0, -1.2); office.add(g);
  add(tbox(3.2, 2.2, 3, 2), M.plaster, 0, 1.1, 0, g);
  const rf = add(new THREE.ConeGeometry(2.6, 1.5, 4), M.roof, 0, 2.9, 0, g); rf.rotation.y = Math.PI / 4;
  add(box(0.8, 1.5, 0.08), M.wood, -0.5, 0.75, 1.54, g, { cast: false }); add(box(0.7, 0.7, 0.08), M.dark, 0.7, 1.3, 1.54, g, { cast: false });
  const tr = add(cyl(0.16, 0.22, 2.4, 10), M.trunk, 3.0, 1.2, 1.0, g); add(new THREE.SphereGeometry(1.4, 12, 10), M.leaf, 3.0, 3.0, 1.0, g).scale.set(1.1, 1, 1.1);
  add(new THREE.SphereGeometry(1.0, 10, 8), M.leaf2, 2.2, 2.4, 0.6, g);
  for (let i = 0; i < 4; i++) add(new THREE.SphereGeometry(0.5 + i * 0.4, 10, 8), M.leaf, 6.5 + i, 2.2, -6 - i, g).scale.y = 0.8; }
// door (back wall, left)
AO(tbox(1.0, 2.1, 0.09, 1.6), M.wood, -3.35, 1.05, -5.92);
AO(tbox(1.2, 2.26, 0.06, 2), M.trim, -3.35, 1.11, -5.95);
AO(box(0.06, 0.06, 0.12), M.mustard, -2.95, 1.02, -5.86);
// presentation screen (hero prop, readable)
{ const frame = AO(tbox(3.5, 2.16, 0.1, 2), M.dark, 0, 1.95, -5.86);
  const scr = AO(new THREE.PlaneGeometry(3.28, 1.96), M.screen, 0, 1.95, -5.80, { cast: false });
  const tray = AO(tbox(1.2, 0.05, 0.14, 2), M.metal, 1.55, 0.93, -5.8); }
// wall clock (3D, hands animated) — living environment
const clockHands = {};
{ const g = new THREE.Group(); g.position.set(3.1, 2.58, -5.92); office.add(g);
  add(new THREE.CylinderGeometry(0.36, 0.36, 0.06, 28), M.wood, 0, 0, 0, g).rotation.x = Math.PI / 2;
  const [c, gg] = cv2(256, 256); gg.fillStyle = '#fbf6e8'; gg.beginPath(); gg.arc(128, 128, 120, 0, 7); gg.fill(); gg.strokeStyle = '#2e211d'; gg.lineWidth = 8; gg.stroke();
  gg.fillStyle = '#2e211d'; gg.font = 'bold 30px "DejaVu Sans", sans-serif'; gg.textAlign = 'center'; for (let i = 1; i <= 12; i++) { const a = (i / 12) * Math.PI * 2 - Math.PI / 2; gg.fillText(String(i), 128 + Math.cos(a) * 92, 140 + Math.sin(a) * 92); }
  const face = add(new THREE.CircleGeometry(0.3, 28), new THREE.MeshBasicMaterial({ map: signTex(c), toneMapped: false }), 0, 0, 0.035, g); face.userData.ndSkip = false;
  const mk = (w, l, col, z) => { const p = new THREE.Group(); p.position.set(0, 0, z); g.add(p); add(box(w, l, 0.02), col, 0, l / 2, 0, p, { cast: false }); return p; };
  clockHands.h = mk(0.045, 0.16, M.dark, 0.05); clockHands.m = mk(0.03, 0.23, M.dark, 0.062); clockHands.s = mk(0.014, 0.26, M.red, 0.074); }
// poster "KIRIM CEPAT" on left wall + calendar (deadline JUMAT, Beat 1 line)
{ const [c, g] = cv2(512, 640); g.fillStyle = '#e07a2f'; g.fillRect(0, 0, 512, 640); g.fillStyle = '#fff6e0'; g.fillRect(26, 26, 460, 588); g.fillStyle = '#e07a2f'; g.fillRect(26, 26, 460, 150);
  g.fillStyle = '#ffffff'; g.font = 'bold 74px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.fillText('KIRIM', 256, 98); g.fillText('CEPAT', 256, 168);
  g.fillStyle = '#7a5434'; g.beginPath(); g.roundRect(156, 270, 200, 150, 16); g.fill(); g.fillStyle = '#e8d7a8'; g.fillRect(240, 270, 34, 150); g.fillRect(156, 330, 200, 30);
  g.fillStyle = '#2f6f6a'; g.font = 'bold 40px "DejaVu Sans", sans-serif'; g.fillText('FIKSI EKSPEDISI', 256, 510); g.fillStyle = '#5d6b7a'; g.font = '28px "DejaVu Sans", sans-serif'; g.fillText('Senin - Sabtu', 256, 566);
  const p = panel(c, 1.5, 1.875, -4.41, 1.95, -1.2, Math.PI / 2); office.add(p); p.position.x = -4.41; }
{ const [c, g] = cv2(420, 520); g.fillStyle = '#ffffff'; g.fillRect(0, 0, 420, 520); g.fillStyle = '#c0392b'; g.fillRect(0, 0, 420, 96); g.fillStyle = '#ffffff'; g.font = 'bold 58px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.fillText('JADWAL', 210, 66);
  g.fillStyle = '#2e211d'; g.font = 'bold 40px "DejaVu Sans", sans-serif'; g.fillText('SENIN', 130, 170); g.fillText('SELASA', 300, 170);
  g.fillText('RABU', 120, 260); g.fillText('KAMIS', 290, 260);
  g.strokeStyle = '#c0392b'; g.lineWidth = 9; g.beginPath(); g.arc(230, 380, 120, 0, 7); g.stroke(); g.fillStyle = '#c0392b'; g.font = 'bold 84px "DejaVu Sans", sans-serif'; g.fillText('JUMAT', 210, 408);
  const p = panel(c, 0.95, 1.18, -4.41, 2.0, 1.1, Math.PI / 2); office.add(p); }
// ceiling light panels + hanging lamp
for (const [x, z] of [[-1.8, -2.2], [1.8, -2.2], [-1.8, 1.6], [1.8, 1.6]]) AO(box(1.3, 0.05, 0.55), M.lamp, x, OFF.h - 0.03, z, { cast: false });
const lampG = new THREE.Group(); lampG.position.set(0, OFF.h, 0); office.add(lampG);
add(cyl(0.015, 0.015, 0.75, 6), M.dark, 0, -0.375, 0, lampG, { cast: false });
add(new THREE.ConeGeometry(0.42, 0.34, 20, 1, true), M.shade, 0, -0.86, 0, lampG);
add(new THREE.SphereGeometry(0.11, 12, 10), M.lamp, 0, -0.9, 0, lampG, { cast: false });

// meeting table (center) + runner + props
const table = new THREE.Group(); office.add(table);
AO(tbox(5.4, 0.12, 1.85, 1.6), M.tableTop, 0, 0.74, 0);
AO(tbox(5.6, 0.02, 0.44, 1.4), M.teal, 0, 0.81, 0, { cast: false });
for (const x of [-2.45, 2.45]) for (const z of [-0.75, 0.75]) AO(tbox(0.14, 0.72, 0.14, 1), M.wood, x, 0.36, z);
AO(tbox(5.0, 0.1, 0.12, 1.5), M.wood, 0, 0.66, 0.8);
AO(tbox(5.0, 0.1, 0.12, 1.5), M.wood, 0, 0.66, -0.8);
// papers, pen, cups, bell, folders
const papers = (x, z, rot = 0, col = '#fffdf4') => { const [c, g] = cv2(128, 180); g.fillStyle = col; g.fillRect(0, 0, 128, 180); g.fillStyle = '#b9b3a4'; for (let i = 0; i < 6; i++) g.fillRect(14, 25 + i * 22, 90 - (i % 3) * 14, 6); const m = AO(new THREE.PlaneGeometry(0.32, 0.45), new THREE.MeshToonMaterial({ gradientMap: grad, map: signTex(c) }), x, 0.815, z, { cast: false }); m.rotation.set(-Math.PI / 2, 0, rot); return m; };
papers(-1.9, 0.2, 0.2); papers(0.4, -0.35, -0.3); papers(1.5, 0.42, 0.15); papers(-0.6, 0.5, 0.6, '#f2f7ff'); papers(1.15, -0.55, -0.2, '#fff6dd');
const pen3d = (x, z, rot, col = '#c0392b') => { const g = new THREE.Group(); g.position.set(x, 0.835, z); g.rotation.y = rot; office.add(g); add(cyl(0.014, 0.014, 0.32, 8), M.dark, 0, 0, 0, g, { cast: false }).rotation.z = Math.PI / 2; add(cyl(0.011, 0.011, 0.26, 8), toon({ color: col }), 0.02, 0, 0, g, { cast: false }).rotation.z = Math.PI / 2; return g; };
pen3d(0.15, 0.28, 0.5); pen3d(-0.5, -0.2, -0.7, '#e0a020'); pen3d(1.8, -0.1, 0.2, '#7a2e3a');
for (const [x, z] of [[-1.08, 0.42], [1.95, 0.5], [-0.2, -0.62], [2.45, -0.35], [-2.5, 0.35]]) { AO(cyl(0.055, 0.042, 0.13, 14), M.white, x, 0.88, z); AO(cyl(0.048, 0.048, 0.012, 14), toon({ color: '#8a5a34' }), x, 0.94, z, { cast: false }); }
// laptop Raka: open on the left side of the table near where he stands
const laptop = new THREE.Group(); laptop.position.set(-1.95, 0.8, -0.42); laptop.rotation.y = 0.42; office.add(laptop);
add(box(0.46, 0.025, 0.32), M.metal, 0, 0.02, 0, laptop);
add(box(0.40, 0.005, 0.24), M.dark, 0, 0.036, 0, laptop, { cast: false });
{ const lid = new THREE.Group(); lid.position.set(0, 0.03, 0.15); lid.rotation.x = -0.32; laptop.add(lid);
  add(box(0.46, 0.32, 0.018), M.metal, 0, 0.16, 0, lid);
  const [c, g] = cv2(256, 168); g.fillStyle = '#1f4e79'; g.fillRect(0, 0, 256, 168); g.fillStyle = '#8fd0f5'; g.fillRect(20, 20, 216, 120); g.fillStyle = '#16324f'; for (let i = 0; i < 4; i++) g.fillRect(32, 34 + i * 26, 190 - i * 34, 12);
  const sx = new THREE.Mesh(new THREE.PlaneGeometry(0.42, 0.28), new THREE.MeshBasicMaterial({ map: signTex(c), toneMapped: false })); sx.position.set(0, 0.16, -0.011); sx.rotation.y = Math.PI; lid.add(sx); }
// small potted plant + document tray at the table end
const plant = (x, y, z, s = 1) => { const g = new THREE.Group(); g.position.set(x, y, z); g.scale.setScalar(s); office.add(g);
  add(cyl(0.16, 0.12, 0.3, 14), toon({ color: '#c46a3a' }), 0, 0.15, 0, g); add(cyl(0.14, 0.14, 0.03, 14), M.dark, 0, 0.28, 0, g, { cast: false });
  const leaves = new THREE.Group(); leaves.position.y = 0.3; g.add(leaves);
  for (let i = 0; i < 6; i++) { const a = i * 1.05, l = add(new THREE.SphereGeometry(0.2, 10, 8), i % 2 ? M.leaf : M.leaf2, Math.cos(a) * 0.16, 0.24 + (i % 3) * 0.1, Math.sin(a) * 0.16, leaves); l.scale.set(0.5, 1.5, 0.32); l.rotation.z = Math.cos(a) * 0.5; l.rotation.x = Math.sin(a) * 0.5; }
  return leaves; };
const plants = [plant(-4.05, 0, 4.9, 1.25), plant(4.0, 0, -5.3, 1.1), plant(-4.05, 0, 2.6, 0.95), plant(2.25, 0.8, 0.0, 0.5)];
// cabinet / shelf on the left wall with binders, archive boxes, papers
{ const g = new THREE.Group(); g.position.set(-4.2, 0, -3.6); office.add(g);
  add(tbox(0.5, 2.1, 2.4, 1.4), M.wood, 0, 1.05, 0, g);
  for (const y of [0.5, 1.1, 1.7]) { add(box(0.56, 0.05, 2.44), M.dark, 0, y, 0, g, { cast: false });
    for (let i = 0; i < 7; i++) { const col = ['#c0392b', '#2f8f74', '#e0a020', '#3f6fa8', '#7a5aa0'][i % 5]; if (y === 1.1 && i > 3) continue; const b = add(box(0.3, 0.38, 0.11), toon({ color: col }), 0.14, y + 0.21, -0.9 + i * 0.28, g); }
    if (y === 1.1) add(tbox(0.4, 0.34, 0.7, 1), M.cardboard, 0.06, y + 0.2, 0.62, g); }
  const [c, gg] = cv2(256, 96); gg.fillStyle = '#e8d7a8'; gg.fillRect(0, 0, 256, 96); gg.fillStyle = '#2e211d'; gg.font = 'bold 44px "DejaVu Sans", sans-serif'; gg.textAlign = 'center'; gg.fillText('ARSIP', 128, 62);
  const lb = new THREE.Mesh(new THREE.PlaneGeometry(0.32, 0.12), new THREE.MeshBasicMaterial({ map: signTex(c), toneMapped: false })); lb.position.set(-4.2 - 0.0, 1.3, -3.6 + 0.62); lb.rotation.y = Math.PI / 2; lb.position.x = -3.41; office.add(lb); }
// water dispenser near front left
{ const g = new THREE.Group(); g.position.set(-3.85, 0, 4.0); office.add(g);
  add(box(0.42, 1.0, 0.42), M.white, 0, 0.5, 0, g); add(box(0.46, 0.06, 0.46), M.dark, 0, 0.03, 0, g);
  add(cyl(0.17, 0.17, 0.42, 16), new THREE.MeshBasicMaterial({ color: '#7cc4ff', transparent: true, opacity: 0.6, toneMapped: false }), 0, 1.24, 0, g);
  add(box(0.1, 0.14, 0.06), M.red, -0.09, 0.82, 0.22, g, { cast: false }); add(box(0.1, 0.14, 0.06), M.blue, 0.09, 0.82, 0.22, g, { cast: false });
  add(box(0.26, 0.03, 0.12), M.dark, 0, 0.62, 0.24, g, { cast: false }); }
// parcel stack near right wall (story prop: paket)
{ const stack = new THREE.Group(); stack.position.set(3.85, 0, -4.4); office.add(stack);
  const pk = (w, h, d, x, y, z, ry = 0) => { const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; stack.add(g);
    add(tbox(w, h, d, 0.7), M.cardboard, 0, h / 2, 0, g); add(box(w + 0.02, 0.03, 0.11), toon({ color: '#e8d7a8' }), 0, h + 0.005, 0, g, { cast: false });
    add(box(w * 0.42, 0.004, d * 0.4), M.white, 0, h + 0.012, 0, g, { cast: false }); return g; };
  pk(0.75, 0.55, 0.65, 0, 0, 0, 0.1); pk(0.65, 0.5, 0.6, 0.05, 0.56, 0.04, -0.12); pk(0.5, 0.4, 0.5, 0.0, 1.05, -0.02, 0.2); pk(0.7, 0.5, 0.6, 0.62, 0, 0.3, -0.2); pk(0.6, 0.45, 0.55, 0.6, 0.5, 0.32, 0.15);
  const [c, g] = cv2(256, 128); g.fillStyle = '#fff6e0'; g.fillRect(0, 0, 256, 128); g.fillStyle = '#c0392b'; g.fillRect(0, 0, 256, 44); g.fillStyle = '#fff'; g.font = 'bold 34px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.fillText('PAKET', 128, 36); g.fillStyle = '#2e211d'; g.font = 'bold 26px "DejaVu Sans", sans-serif'; g.fillText('AGN-SKM-02', 128, 94);
  const pn = panel(c, 0.62, 0.3, 3.45, 0.72, -4.05, -0.5); }
// framed wall notices + map board (more lived-in walls, extra hue accents)
{ const frame = (x, y, z, w, h, tex) => { AO(tbox(w + 0.1, h + 0.1, 0.07, 1.5), M.wood, x, y, z); const p = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: signTex(tex), toneMapped: false })); p.position.set(x, y, z + 0.045); office.add(p); };
  { const [c, g] = cv2(512, 384); g.fillStyle = '#f6efdc'; g.fillRect(0, 0, 512, 384); g.fillStyle = '#2f6f6a'; g.fillRect(0, 0, 512, 62); g.fillStyle = '#fff'; g.font = 'bold 40px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.fillText('PETA AGEN SUKAMAJU', 256, 44);
    g.strokeStyle = '#c9b98f'; g.lineWidth = 10; g.strokeRect(24, 86, 464, 270); g.fillStyle = '#f2d98a'; g.beginPath(); g.ellipse(360, 230, 70, 54, 0, 0, 7); g.fill(); g.fillStyle = '#e8b93a'; g.beginPath(); g.ellipse(136, 150, 40, 30, 0, 0, 7); g.fill();
    g.fillStyle = '#c0392b'; for (const [px, py] of [[350, 226], [136, 150], [230, 280], [420, 120]]) { g.beginPath(); g.arc(px, py, 12, 0, 7); g.fill(); }
    g.fillStyle = '#2e211d'; g.font = 'bold 24px "DejaVu Sans", sans-serif'; g.fillText('SUKAMAJU', 360, 316); frame(2.45, 1.78, -5.9, 1.55, 1.15, c); }
  { const [c, g] = cv2(384, 512); g.fillStyle = '#fff8ec'; g.fillRect(0, 0, 384, 512); g.fillStyle = '#c0392b'; g.fillRect(0, 0, 384, 70); g.fillStyle = '#fff'; g.font = 'bold 44px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.fillText('PROSEDUR', 192, 50);
    g.fillStyle = '#2e211d'; g.font = 'bold 30px "DejaVu Sans", sans-serif'; for (let i = 0; i < 6; i++) { g.fillText(['1. Terima paket', '2. Cek kode agen', '3. Timbang paket', '4. Cetak label', '5. Muat kurir', '6. Kirim sore'][i], 192, 130 + i * 58); }
    frame(-2.15, 2.0, -5.9, 0.8, 1.07, c); }
  { const [c, g] = cv2(512, 384); g.fillStyle = '#e8f0f6'; g.fillRect(0, 0, 512, 384); g.fillStyle = '#3f6fa8'; g.fillRect(0, 0, 512, 64); g.fillStyle = '#fff'; g.font = 'bold 40px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.fillText('KODE AGEN', 256, 46);
    g.fillStyle = '#2e211d'; g.font = 'bold 44px "DejaVu Sans", sans-serif'; for (let i = 0; i < 4; i++) g.fillText('AGN-SKM-0' + (i + 1), 256, 130 + i * 66);
    frame(-2.15, 1.05, -5.9, 0.8, 0.6, c); } }
// coat rack near the door + boxes under the window + folders on side cabinet
{ const g = new THREE.Group(); g.position.set(-2.55, 0, -5.55); office.add(g); add(cyl(0.035, 0.035, 1.9, 8), M.wood, 0, 0.95, 0, g); add(cyl(0.3, 0.3, 0.06, 14), M.wood, 0, 0.03, 0, g); add(new THREE.SphereGeometry(0.09, 10, 8), M.mustard, 0, 1.92, 0, g);
  for (let i = 0; i < 4; i++) { const a = i * 1.6; add(cyl(0.02, 0.02, 0.26, 6), M.wood, Math.cos(a) * 0.12, 1.72, Math.sin(a) * 0.12, g).rotation.z = Math.cos(a) * 0.9; }
  add(tbox(0.44, 0.8, 0.2, 1), M.teal, 0.05, 1.25, 0.12, g).rotation.y = 0.2; add(tbox(0.4, 0.55, 0.18, 1), M.violet, -0.1, 1.32, -0.12, g).rotation.y = -0.3; }
{ const bk = (w, h, d, x, y, z, ry) => { const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; office.add(g); add(tbox(w, h, d, 0.9), M.cardboard, 0, h / 2, 0, g); add(box(w * 0.6, 0.004, d * 0.5), M.white, 0, h + 0.012, 0, g, { cast: false }); add(box(w + 0.02, 0.025, 0.1), toon({ color: '#e8d7a8' }), 0, h + 0.004, 0, g, { cast: false }); };
  bk(0.85, 0.5, 0.6, 4.0, 0, 1.9, 0.2); bk(0.7, 0.55, 0.55, 3.98, 0.5, 1.86, -0.1); bk(0.6, 0.4, 0.5, 4.05, 0, 2.55, 0.35); bk(0.75, 0.45, 0.55, 4.0, 0, -1.15, 0.1); }

// chairs around the table (8) — colours add hue families
const chair = (x, z, col, ry = 0, seatY = 0.48) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; office.add(g);
  add(box(0.5, 0.07, 0.5), toon({ color: col }), 0, seatY, 0, g); add(box(0.5, 0.52, 0.08), toon({ color: col }), 0, seatY + 0.34, -0.24, g);
  for (const dx of [-0.2, 0.2]) for (const dz of [-0.2, 0.2]) add(cyl(0.03, 0.03, seatY, 8), M.dark, dx, seatY / 2, dz, g); return g; };
chair(-3.25, 0.0, '#7a2e3a', Math.PI / 2); chair(3.22, 0.0, '#3f6fa8', -Math.PI / 2);
chair(-1.65, -1.38, '#2f8f74'); chair(0.45, -1.38, '#e0a020'); chair(1.45, -1.38, '#7a5aa0'); chair(2.35, -1.38, '#c0392b');
chair(-0.95, 1.38, '#3f6fa8', Math.PI); chair(0.85, 1.38, '#2f8f74', Math.PI);
// dust motes (3D particles, living environment)
const dust = [];
{ const r = P.rng(51); for (let i = 0; i < 22; i++) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.012 + r() * 0.012, 6, 5), new THREE.MeshBasicMaterial({ color: '#fff4d0', transparent: true, opacity: 0.85, toneMapped: false })); m.position.set(-3.6 + r() * 7.4, 0.8 + r() * 2.2, -5 + r() * 7); m.userData.b = [r() * 6.28, 0.2 + r() * 0.5, r() * 0.5]; m.userData.ndSkip = true; scene.add(m); dust.push(m); } }

// =====================================================================================
// SET 2 — KAMPUNG YARD (Beat 2, "Halaman rumah di kampung, masa kecil Dontol, sore hari")
// =====================================================================================
const VX = 60;
const kampung = new THREE.Group(); scene.add(kampung);
const AK = (g, m, x, y, z, opts) => add(g, m, x, y, z, kampung, opts);
AK(tbox(90, 0.3, 90, 5), M.dirt, VX, -0.15, -6, { cast: false });
// grass patches + path
{ const gr = P.rng(33); for (let i = 0; i < 14; i++) { const w = 3 + gr() * 6, d = 2 + gr() * 4; const m = AK(new THREE.PlaneGeometry(w, d), M.grass, VX + (gr() - 0.5) * 28, 0.012, -5 + (gr() - 0.5) * 26, { cast: false }); m.rotation.x = -Math.PI / 2; } }
AK(tbox(2.0, 0.03, 13, 2), toon({ color: '#c4a276' }), VX, 0.02, 0.5, { cast: false });
// house
const house = new THREE.Group(); house.position.set(VX, 0, -9.2); kampung.add(house);
const AH = (g, m, x, y, z, opts) => add(g, m, x, y, z, house, opts);
AH(tbox(7.6, 0.5, 5.2, 1.6), M.stone, 0, 0.25, 0);
AH(tbox(7.2, 2.9, 4.8, 2.2), M.plaster, 0, 1.95, 0);
for (const s of [-1, 1]) { const rf = AH(tbox(4.45, 0.18, 5.3, 1.6), M.roof, s * 1.85, 3.95, 0, {}); rf.rotation.z = -s * 0.62; AH(tbox(4.45, 0.1, 5.2, 1.6), M.wood, s * 1.85, 3.86, 0, {}).rotation.z = -s * 0.62; }
AH(tbox(0.3, 0.26, 5.5, 2), M.wood, 0, 4.98, 0);
AH(tbox(0.7, 1.4, 0.7, 1.2), M.stone, 2.2, 4.1, -0.9); // chimney
// door + frame + steps + porch
AH(tbox(1.05, 2.05, 0.1, 1.4), M.wood, -0.9, 1.4, 2.42);
AH(tbox(1.3, 2.25, 0.08, 2), M.trim, -0.9, 1.5, 2.4);
AH(box(0.07, 0.07, 0.14), M.mustard, -0.5, 1.35, 2.5);
AH(tbox(1.6, 0.2, 0.5, 1.5), M.stone, -0.9, 0.28, 2.78);
// windows with shutters + flower boxes
for (const x of [1.55, -3.05]) {
  AH(tbox(1.05, 1.0, 0.08, 1.6), M.dark, x, 2.15, 2.42, { cast: false });
  for (const dx of [-0.56, 0.56]) AH(tbox(0.12, 1.16, 0.14, 1.4), M.trim, x + dx, 2.15, 2.42);
  for (const dy of [-0.56, 0.56]) AH(tbox(1.24, 0.12, 0.14, 1.4), M.trim, x, 2.15 + dy, 2.42);
  AH(tbox(0.06, 1.0, 0.1, 1.4), M.trim, x, 2.15, 2.44); AH(tbox(1.05, 0.06, 0.1, 1.4), M.trim, x, 2.15, 2.44);
  for (const s of [-1, 1]) { const sh = AH(tbox(0.42, 1.12, 0.06, 1.4), M.teal, x + s * 0.86, 2.15, 2.4); sh.rotation.y = s * 0.25; }
  AH(tbox(1.2, 0.18, 0.24, 1.2), M.wood, x, 1.48, 2.56);
  for (let i = 0; i < 5; i++) { AH(new THREE.SphereGeometry(0.08, 8, 7), i % 2 ? M.red : M.mustard, x - 0.44 + i * 0.22, 1.63, 2.56); AH(new THREE.SphereGeometry(0.07, 8, 7), M.leaf2, x - 0.36 + i * 0.18, 1.57, 2.6); }
}
// porch roof + posts + teras bench + small table with brown notebook + pencil
AH(tbox(7.8, 0.14, 2.3, 2), M.roof, 0, 2.95, 3.55);
AH(tbox(7.9, 0.1, 2.4, 2), M.wood, 0, 2.86, 3.55);
for (const x of [-3.75, -1.25, 1.25, 3.75]) AH(cyl(0.09, 0.1, 2.85, 10), M.wood, x, 1.43, 4.55);
AH(tbox(7.8, 0.06, 2.2, 1.6), M.plank, 0, 0.05, 3.5, { cast: false }); // teras floor
{ const b = new THREE.Group(); b.position.set(-2.55, 0, 3.0); house.add(b);
  add(box(1.7, 0.08, 0.48), M.wood, 0, 0.48, 0, b); add(box(1.7, 0.5, 0.08), M.wood, 0, 0.78, -0.22, b);
  for (const e of [-0.75, 0.75]) add(box(0.1, 1.0, 0.44), M.wood, e, 0.5, 0, b);
  add(box(1.4, 0.06, 0.36), toon({ color: '#2f8f74' }), 0, 0.55, 0, b, { cast: false }); }
{ const t = new THREE.Group(); t.position.set(-1.15, 0, 3.1); house.add(t);
  add(box(0.62, 0.06, 0.46), M.wood, 0, 0.5, 0, t); for (const dx of [-0.26, 0.26]) for (const dz of [-0.18, 0.18]) add(cyl(0.03, 0.03, 0.48, 8), M.wood, dx, 0.25, dz, t);
  add(tbox(0.3, 0.045, 0.4, 0.5), toon({ color: '#6b4426' }), 0.05, 0.555, 0.02, t).rotation.y = 0.3; // brown notebook
  add(box(0.26, 0.006, 0.34), toon({ color: '#fff8ec' }), 0.05, 0.58, 0.02, t, { cast: false }).rotation.y = 0.3;
  const pc = add(cyl(0.014, 0.014, 0.26, 8), M.mustard, -0.16, 0.545, 0.12, t, { cast: false }); pc.rotation.z = Math.PI / 2; pc.rotation.y = 0.4; }
// sign "RUMAH PAK DARMA" above the door
{ const [c, g] = cv2(768, 168); g.fillStyle = '#7a5434'; g.fillRect(0, 0, 768, 168); g.strokeStyle = '#3b2a1c'; g.lineWidth = 14; g.strokeRect(7, 7, 754, 154); g.fillStyle = '#f6e6c4'; g.font = 'bold 74px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.fillText('RUMAH PAK DARMA', 384, 112); const p = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 0.74), new THREE.MeshBasicMaterial({ map: signTex(c), toneMapped: false })); p.position.set(VX, 3.15, -6.72); kampung.add(p); }
// rice sacks (karung padi) — bulge/fold geometry + labels built below from story.js SACKS
/* LEGACY-SACKS
const sackTex = (() => { const [c, g] = cv2(256, 256); g.fillStyle = '#d9bd82'; g.fillRect(0, 0, 256, 256); g.strokeStyle = 'rgba(150,120,70,.55)'; g.lineWidth = 2; for (let i = 0; i < 32; i++) { g.beginPath(); g.moveTo(i * 8, 0); g.lineTo(i * 8, 256); g.stroke(); g.beginPath(); g.moveTo(0, i * 8); g.lineTo(256, i * 8); g.stroke(); } g.strokeStyle = '#a8834a'; g.lineWidth = 5; g.setLineDash([10, 6]); g.beginPath(); g.moveTo(0, 120); g.lineTo(256, 120); g.stroke(); g.setLineDash([]); g.fillStyle = '#2e211d'; g.font = 'bold 46px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.fillText('PADI', 128, 80); g.fillStyle = '#c0392b'; g.font = 'bold 26px "DejaVu Sans", sans-serif'; g.fillText('SUKAMAJU', 128, 176); return c; })();
LEGACY-SACKS */
const sackClothTex = (() => {
  const [c, g] = cv2(512, 512);
  g.fillStyle = '#d9bd82'; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 512; i += 4) { g.fillStyle = i % 8 ? 'rgba(160,128,74,.20)' : 'rgba(255,240,200,.14)'; g.fillRect(i, 0, 2, 512); g.fillRect(0, i, 512, 2); }
  const fold = (x0, y0, x1, y1, w, a) => { g.strokeStyle = `rgba(120,90,46,${a})`; g.lineWidth = w; g.beginPath(); g.moveTo(x0, y0); g.quadraticCurveTo((x0 + x1) / 2 + 14, (y0 + y1) / 2, x1, y1); g.stroke(); };
  fold(20, 300, 150, 420, 12, 0.22); fold(180, 330, 320, 470, 14, 0.2); fold(360, 280, 470, 430, 10, 0.2);
  fold(60, 110, 110, 250, 8, 0.16); fold(380, 100, 470, 240, 9, 0.16);
  g.strokeStyle = '#a8834a'; g.lineWidth = 5; g.setLineDash([10, 6]); g.beginPath(); g.moveTo(0, 462); g.lineTo(512, 462); g.stroke(); g.setLineDash([]);
  return c;
})();
const sackLabelTex = (() => {
  const [c, g] = cv2(512, 512); g.clearRect(0, 0, 512, 512);
  g.fillStyle = 'rgba(246,232,200,.95)'; g.fillRect(146, 130, 220, 150);
  g.strokeStyle = '#7a5434'; g.lineWidth = 7; g.strokeRect(146, 130, 220, 150);
  g.fillStyle = '#2e211d'; g.font = 'bold 74px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.fillText('PADI', 256, 212);
  g.fillStyle = '#c0392b'; g.font = 'bold 36px "DejaVu Sans", sans-serif'; g.fillText('SUKAMAJU', 256, 262);
  return c;
})();
M.sack = toon({ map: signTex(sackClothTex, true) });
const sackRope = toon({ color: '#6f4a2a' });
const sackLabelMat = new THREE.MeshBasicMaterial({ map: signTex(sackLabelTex), transparent: true, toneMapped: false, depthWrite: false });
const clamp01 = (v) => Math.max(0, Math.min(1, v));
SACKS.forEach((S, i) => {
  const g = new THREE.Group(); g.position.set(S.x, 0, S.z); g.rotation.y = S.ry; kampung.add(g);
  const pts = []; const NH = 22;
  for (let k = 0; k <= NH; k++) { const t = k / NH; pts.push(new THREE.Vector2(sackRadius(t) * (1 + 0.035 * Math.cos(t * 13)), t * SACK_H)); }
  pts.push(new THREE.Vector2(sackRadius(1) * 0.82, SACK_H + 0.05));
  const geo = new THREE.LatheGeometry(pts, 36);
  const pos = geo.attributes.position;
  for (let k = 0; k < pos.count; k++) {
    const x = pos.getX(k), y = pos.getY(k), z = pos.getZ(k);
    const t = clamp01(y / SACK_H), ang = Math.atan2(x, z);
    const fold = 1 + 0.045 * Math.sin(ang * 5 + t * 7 + i) * Math.sin(Math.PI * clamp01(t * 1.1)) + 0.02 * Math.sin(ang * 9 - t * 4);
    pos.setXYZ(k, x * fold * 1.08, y, z * fold * 0.88);
  }
  geo.computeVertexNormals();
  add(geo, M.sack, 0, 0, 0, g);
  const neckPts = [new THREE.Vector2(sackRadius(1) * 0.95, SACK_H), new THREE.Vector2(0.20, SACK_H + 0.07), new THREE.Vector2(0.115, SACK_TIE_Y), new THREE.Vector2(0.13, SACK_TIE_Y + 0.05), new THREE.Vector2(0.215, SACK_TOP_Y), new THREE.Vector2(0.15, SACK_TOP_Y + 0.02)];
  add(new THREE.LatheGeometry(neckPts, 22), M.sack, 0, 0, 0, g);
  const rope = add(new THREE.TorusGeometry(0.125, 0.022, 8, 20), sackRope, 0, SACK_TIE_Y, 0, g, { cast: false }); rope.rotation.x = Math.PI / 2;
  const lb = new THREE.Mesh(new THREE.PlaneGeometry(0.42, 0.42), sackLabelMat); lb.position.set(0, 0.50, 0.368); g.add(lb);
});
// woven rice baskets (keranjang padi): tapered weave body, bamboo hoops + stakes, rim, handles, grain mound
const weaveTex = (() => {
  const [c, g] = cv2(256, 256); g.fillStyle = '#c99a5a'; g.fillRect(0, 0, 256, 256);
  for (let y = 0; y < 256; y += 16) for (let x = 0; x < 256; x += 32) {
    const off = ((y / 16) % 2) * 16, px = (x + off) % 256;
    g.fillStyle = ((x / 32) % 2) ? '#b07a3c' : '#dcb271'; g.fillRect(px, y, 28, 14);
    g.fillStyle = 'rgba(60,35,15,.35)'; g.fillRect(px, y + 13, 28, 2);
  }
  return c;
})();
M.weave = toon({ map: signTex(weaveTex, true) }); M.bamboo = toon({ color: '#b98a4e' });
const basket = (x, z, ry = 0, sc = 1) => {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; g.scale.setScalar(sc); kampung.add(g);
  const prof = [[0.26, 0.0], [0.30, 0.10], [0.335, 0.26], [0.36, 0.44]].map(([r, y]) => new THREE.Vector2(r, y));
  add(new THREE.LatheGeometry(prof, 22), new THREE.MeshToonMaterial({ gradientMap: grad, map: signTex(weaveTex, true), side: THREE.DoubleSide }), 0, 0, 0, g);
  add(cyl(0.26, 0.26, 0.02, 22), M.wood, 0, 0.012, 0, g);
  add(new THREE.TorusGeometry(0.365, 0.028, 8, 26), M.bamboo, 0, 0.44, 0, g).rotation.x = Math.PI / 2;
  for (const y of [0.13, 0.27]) { const r = 0.30 + (y - 0.10) * 0.17; add(new THREE.TorusGeometry(r + 0.012, 0.016, 6, 24), M.bamboo, 0, y, 0, g, { cast: false }).rotation.x = Math.PI / 2; }
  for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2; const st = add(box(0.024, 0.47, 0.024), M.bamboo, Math.sin(a) * 0.345, 0.235, Math.cos(a) * 0.345, g, { cast: false }); st.rotation.z = -Math.sin(a) * 0.12; st.rotation.x = Math.cos(a) * 0.12; }
  for (const s of [-1, 1]) { const h = add(new THREE.TorusGeometry(0.085, 0.014, 6, 14, Math.PI), M.bamboo, s * 0.355, 0.42, 0, g, { cast: false }); h.rotation.y = Math.PI / 2; h.rotation.z = s * -0.35; }
  const gr = add(new THREE.SphereGeometry(0.29, 16, 10), toon({ color: '#e8d08a' }), 0, 0.43, 0, g); gr.scale.set(1.06, 0.34, 1.06);
  return g;
};
basket(58.30, 0.55, 0.4, 0.95); basket(60.55, -1.75, 0.35, 1.0); basket(62.85, -2.30, -0.3, 0.95);
// picket fence (children watch from behind it) + "AGEN SUKAMAJU" board
for (let x = 54.8; x <= 65.4; x += 0.24) { if (x > 58.9 && x < 59.6) continue; AK(box(0.1, 1.05 + 0.04 * Math.sin(x * 7), 0.06), M.white, x, 0.53, 2.45); }
for (const y of [0.36, 0.82]) { AK(box(4.0, 0.09, 0.08), M.wood, 56.82, y, 2.42); AK(box(5.5, 0.09, 0.08), M.wood, 62.43, y, 2.42); }
// gate posts at the edges of the 0.7 m opening (x 58.9..59.6); the camera enters the yard through this gate
for (const x of [58.82, 59.68]) AK(tbox(0.16, 1.20, 0.16, 1), M.wood, x, 0.60, 2.42);
{ const [c, g] = cv2(640, 220); g.fillStyle = '#2f8f74'; g.fillRect(0, 0, 640, 220); g.strokeStyle = '#1c5a4a'; g.lineWidth = 12; g.strokeRect(8, 8, 624, 204); g.fillStyle = '#fff6e0'; g.font = 'bold 66px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.fillText('AGEN', 320, 90); g.fillText('SUKAMAJU', 320, 176); const p = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 0.82), new THREE.MeshBasicMaterial({ map: signTex(c), toneMapped: false })); p.position.set(56.35, 1.0, 2.36); kampung.add(p); }
// trees, banana plants, shrubs
const tree = (x, z, h = 4.2, s = 1) => { const g = new THREE.Group(); g.position.set(x, 0, z); kampung.add(g); add(cyl(0.18, 0.28, h * 0.55, 10), M.trunk, 0, h * 0.275, 0, g, { cast: true }); add(new THREE.SphereGeometry(h * 0.34, 12, 10), M.leaf, 0, h * 0.72, 0, g).scale.set(1.15, 0.9, 1.15); add(new THREE.SphereGeometry(h * 0.24, 10, 8), M.leaf2, h * 0.18, h * 0.6, 0.1, g); add(new THREE.SphereGeometry(h * 0.2, 10, 8), M.leaf, -h * 0.2, h * 0.64, -0.05, g); return g; };
tree(53.6, -2.2, 5.2); tree(66.6, -3.8, 4.6); tree(54.4, 2.8, 4.2); tree(67.2, 2.2, 3.8); tree(52.0, -7.5, 5.6);
const plantsK = [];
{ const g = new THREE.Group(); g.position.set(56.2, 0, -6.2); kampung.add(g);
  add(cyl(0.1, 0.16, 1.4, 10), M.leaf2, 0, 0.7, 0, g);
  for (let i = 0; i < 7; i++) { const a = i * 0.9, l = add(new THREE.SphereGeometry(0.5, 10, 8), i % 2 ? M.leaf : M.leaf2, Math.cos(a) * 0.45, 1.65 + (i % 3) * 0.22, Math.sin(a) * 0.4, g); l.scale.set(1.3, 0.18, 0.6); l.rotation.z = 0.35 * Math.cos(a); l.rotation.y = a; }
  plantsK.push(g); }
for (let i = 0; i < 10; i++) { const r = P.rng(70 + i); const x = 52 + r() * 16, z = -6 + r() * 10; if (Math.abs(x - VX) < 4.2 && z < -5.5) continue; add(new THREE.SphereGeometry(0.4 + r() * 0.4, 9, 7), i % 2 ? M.leaf : M.leaf2, x, 0.3, z, kampung, { cast: false }).scale.y = 0.7; }
// far kampung houses + hills
{ const r = P.rng(21); for (let i = 0; i < 7; i++) { const x = 44 + (i % 4) * 10 + r() * 4, z = -34 - Math.floor(i / 4) * 16 - r() * 8; const g = new THREE.Group(); g.position.set(x, 0, z); kampung.add(g); add(tbox(4.5 + r() * 3, 2.6 + r() * 1.2, 4, 2), i % 2 ? M.plaster : M.wall, 0, 1.5, 0, g, { cast: false }); const rf = add(new THREE.ConeGeometry(4, 2.0, 4), M.roof, 0, 3.5, 0, g, { cast: false }); rf.rotation.y = Math.PI / 4; } }
for (let i = 0; i < 12; i++) { const a = i * 0.52, d = 120 + (i % 3) * 30; const m = add(new THREE.SphereGeometry(38 + (i % 4) * 10, 16, 9), i % 2 ? M.hill : M.hillFar, VX + Math.cos(a) * d, -10, -20 + Math.sin(a) * d * 0.7, kampung, { cast: false }); m.scale.y = 0.5; }
for (let i = 0; i < 8; i++) { const a = 2.4 + i * 0.35, d = 330, hh = 90 + (i % 3) * 40; add(new THREE.ConeGeometry(100, hh, 7), M.mount, VX + Math.cos(a) * d, hh / 2 - 6, -30 + Math.sin(a) * d * 0.6, kampung, { cast: false }); }
// chickens (3D, living environment): peck + waddle
const chickens = [];
const hen = (x, z, col, seed) => { const g = new THREE.Group(); g.position.set(x, 0, z); kampung.add(g);
  const bodyM = toon({ color: col }); add(new THREE.SphereGeometry(0.24, 12, 9), bodyM, 0, 0.32, 0, g).scale.set(1.25, 1, 0.95);
  add(new THREE.SphereGeometry(0.13, 10, 8), bodyM, 0.24, 0.52, 0, g);
  add(new THREE.ConeGeometry(0.05, 0.13, 8), M.mustard, 0.39, 0.5, 0, g).rotation.z = -Math.PI / 2;
  for (let i = 0; i < 3; i++) add(new THREE.SphereGeometry(0.045, 7, 6), M.red, 0.23 + i * 0.03, 0.65 - Math.abs(i - 1) * 0.01, 0, g);
  add(new THREE.ConeGeometry(0.14, 0.3, 8), bodyM, -0.3, 0.46, 0, g).rotation.z = 0.9;
  for (const s of [-1, 1]) add(cyl(0.022, 0.022, 0.2, 6), M.mustard, 0, 0.1, s * 0.08, g);
  g.userData = { x, z, seed, bodyM }; chickens.push(g); return g; };
hen(55.7, -1.7, '#f4f1ea', 1); hen(63.4, -1.8, '#c98a4a', 2); hen(63.7, -0.5, '#f4f1ea', 3); hen(55.5, 0.4, '#b86a3a', 4);
// clouds near kampung
for (const c of clouds) { c.position.x += VX; c.position.z -= 10; c.position.y = 24 + (c.position.y % 22); c.userData.baseX = c.position.x; }

// =====================================================================================
// CARDS (2D character cut-outs — the only 2D elements)
// =====================================================================================
const CW = 1200, CH = 2000, CM = 2.25;
const cardGeo = new THREE.PlaneGeometry(CM * 0.6, CM); cardGeo.translate(0, CM / 2 - CM * 0.025, 0);
const blobTex = P.tex(P.radial('20,14,30', 0.6));
class Card {
  constructor() {
    const c = document.createElement('canvas'); c.width = CW; c.height = CH; this.c = c; this.g = c.getContext('2d');
    this.t = new THREE.CanvasTexture(c); this.t.colorSpace = THREE.SRGBColorSpace; this.t.anisotropy = 4;
    // unlit card: faces stay pure white (RULEBOOK D20), no scene tint/grade/fog on the card
    this.mat = new THREE.MeshBasicMaterial({ map: this.t, transparent: true, alphaTest: 0.02, side: THREE.DoubleSide, fog: false, toneMapped: false });
    this.mesh = new THREE.Mesh(cardGeo, this.mat); this.mesh.userData.nd = cardNd(this.t); this.mesh.castShadow = true;
    this.mesh.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: this.t, alphaTest: 0.5 });
    this.blob = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: blobTex, transparent: true, depthWrite: false, fog: true }));
    this.blob.rotation.x = -Math.PI / 2; this.blob.userData.ndSkip = true; this.blob.renderOrder = 1;
    scene.add(this.mesh); scene.add(this.blob); this.key = ''; this.mesh.visible = this.blob.visible = false;
  }
  draw(key, fn) {
    if (key === this.key) return; this.key = key;
    const g = this.g; g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, CW, CH); g.setTransform(CW / 600, 0, 0, CH / 1000, 0, 0);
    fn(g); this.t.needsUpdate = true;
  }
}
const cards = []; const getCard = (i) => cards[i] || (cards[i] = new Card());
const drawActors = (items, cam) => {
  cards.forEach((c) => { c.mesh.visible = c.blob.visible = false; });
  items.forEach((a, i) => {
    const c = getCard(i); c.mesh.visible = true; c.mesh.position.set(a.x, a.y, a.z);
    const s = a.s || 1; c.mesh.scale.set(s * (a.flip ? -1 : 1), s, s);
    const yaw = Math.atan2(cam.position.x - a.x, cam.position.z - a.z);
    c.mesh.rotation.set(0, yaw + (a.yaw || 0), a.roll || 0);
    c.mat.color.set(a.tint || '#ffffff'); c.mat.opacity = a.alpha ?? 1;
    c.mesh.castShadow = a.shadow !== false; c.mesh.renderOrder = a.order || 2;
    if (a.blob !== false) { c.blob.visible = true; c.blob.position.set(a.x, (a.ground ?? 0) + 0.025, a.z); c.blob.scale.set(0.95 * s, 0.62 * s, 1); }
    if (a.views && MULTIVIEW.includes(a.who)) {
      // multi-direction 2D cut-out: blended views by heading relative to camera; hand locked to a world contact point
      const o = { ...a.o };
      let handLocal = null;
      if (a.handWorld) {
        const rx = Math.cos(yaw), rz = -Math.sin(yaw), U = K_UNIT * s, sgn = a.delta < 0 ? -1 : 1;
        const dxm = (a.handWorld[0] - a.x) * rx + (a.handWorld[2] - a.z) * rz, dym = a.handWorld[1] - a.y;
        handLocal = [sgn * dxm / U, -dym / U];
        o.handR = handLocal;
      }
      const gq = o.gait || { L: { dx: 0, lift: 0 }, R: { dx: 0, lift: 0 } };
      const r1 = (v) => Math.round(v * 10) / 10;
      const key = ['v', a.who, a.delta.toFixed(2), o.expr, r1(o.look * 10), o.blink ? 1 : 0, r1(gq.L.dx), r1(gq.L.lift), r1(gq.R.dx), r1(gq.R.lift), r1(o.bob || 0), r1(o.lean || 0), r1(o.headTilt || 0), r1(o.headDx || 0), r1((o.swing || [0, 0])[0]), r1((o.swing || [0, 0])[1]), handLocal ? handLocal.map((v) => Math.round(v)).join(',') : '-'].join('|');
      c.draw(key, (g) => drawCharView(g, a.who, a.delta, o));
    } else {
      c.draw(a.key, a.draw);
    }
  });
};

// ---------- post passes (kit ink + DOF) ----------
const rtColor = new THREE.WebGLRenderTarget(W, H, { samples: MSAA, type: THREE.HalfFloatType });
const rtNd = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter });
const rtInk = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType });
const fsCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), fsGeo = new THREE.PlaneGeometry(2, 2);
const fs = (mat) => { const s = new THREE.Scene(); s.add(new THREE.Mesh(fsGeo, mat)); return s; };
const inkU = { col: { value: rtColor.texture }, nd: { value: rtNd.texture }, res: { value: new THREE.Vector2(W, H) }, px: { value: 1.6 }, fogCol: { value: new THREE.Color() },
  sat: { value: 1.08 }, lift: { value: new THREE.Color(0, 0, 0) }, gain: { value: new THREE.Color(1, 1, 1) }, vig: { value: 0.22 }, flash: { value: 0 } };
const inkScene = fs(new THREE.ShaderMaterial({ uniforms: inkU, vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`,
  fragmentShader: `uniform sampler2D col, nd; uniform vec2 res; uniform float px, sat, vig, flash; uniform vec3 fogCol, lift, gain; varying vec2 vUv;
  float edgeAt(vec2 uv, float r){
    vec4 c = texture2D(nd, uv); if (dot(c.rgb,c.rgb) < .01) return 0.; float d = c.a; vec3 n = c.rgb*2.-1.;
    float e = 0.; float rr = r * clamp(7./d, .62, 1.25);
    for (int i=0;i<16;i++){ float a = float(i)*.785398 + (i>7 ? .39 : 0.); float k = i>7 ? .5 : 1.;
      vec2 o = vec2(cos(a), sin(a))*rr*k/res; vec4 s = texture2D(nd, uv+o);
      float ds = s.a; bool card = dot(s.rgb,s.rgb) < .01;
      if (card && ds > 0.) continue;
      if (card) ds = 1e4;
      vec3 ns = s.rgb*2.-1.;
      e = max(e, smoothstep(.006, .02, (ds - d)/d));
      if (!card && abs(ds-d)/d < .06) e = max(e, smoothstep(.88, .72, dot(n, ns)) * .9);
    }
    return e * (1. - smoothstep(140., 520., d)*.8);
  }
  void main(){
    vec3 c = texture2D(col, vUv).rgb;
    float e = edgeAt(vUv, px);
    c = mix(c, vec3(.012,.01,.014), e);
    if (flash < -0.5) c = vec3(e);
    float l = dot(c, vec3(.299,.587,.114)); c = mix(vec3(l), c, sat);
    c = c*gain + lift;
    vec2 q = vUv-.5; c *= 1. - vig*dot(q*vec2(1.,.75), q*vec2(1.,.75))*2.2;
    c = mix(c, vec3(1.), flash);
    gl_FragColor = vec4(c,1.); }` }));
const dofU = { src: { value: rtInk.texture }, nd: { value: rtNd.texture }, res: { value: new THREE.Vector2(W, H) }, focus: { value: 5 }, cinf: { value: 0 }, near: { value: 1 } };
const dofScene = fs(new THREE.ShaderMaterial({ uniforms: dofU, vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`,
  fragmentShader: `uniform sampler2D src, nd; uniform vec2 res; uniform float focus, cinf, near; varying vec2 vUv;
  float coc(vec2 uv){ float d = texture2D(nd, uv).a; if (d <= 0.) d = 2000.; float k = 1. - focus/d; return k > 0. ? cinf*k : min(-k*cinf*near, cinf*1.4); }
  void main(){
    float c0 = coc(vUv);
    if (cinf < .5 || c0 < .6) { gl_FragColor = linearToOutputTexel(vec4(texture2D(src, vUv).rgb, 1.)); return; }
    vec3 acc = vec3(0.); float wsum = 0.;
    for (int i=0;i<48;i++){ float fi = float(i); float r = sqrt((fi+.5)/48.); float a = fi*2.39996;
      vec2 o = vec2(cos(a), sin(a))*r*c0/res; float cs = coc(vUv+o);
      float w = smoothstep(r*c0-1.5, r*c0+.5, cs + .5);
      acc += texture2D(src, vUv+o).rgb*w; wsum += w; }
    gl_FragColor = linearToOutputTexel(vec4(acc/max(wsum,1e-3), 1.)); }` }));
dofScene.children[0].material.toneMapped = false;

// ---------- foreground wipe overlay (office -> kampung moving wipe) ----------
const wipeU = { t: { value: 0 }, on: { value: 0 }, res: { value: new THREE.Vector2(W, H) } };
const wipeScene = fs(new THREE.ShaderMaterial({ uniforms: wipeU, transparent: true, depthTest: false, depthWrite: false,
  vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`,
  fragmentShader: `uniform float t, on; uniform vec2 res; varying vec2 vUv;
  void main(){
    if (on < 0.5) discard;
    float cx = mix(-0.42, 1.42, t);
    float hw = 0.62 + 0.05 * sin(vUv.y * 38.0 + t * 20.0);
    float m = smoothstep(cx + hw + 0.05, cx + hw - 0.02, vUv.x) * smoothstep(cx - hw - 0.05, cx - hw + 0.02, vUv.x);
    if (m < 0.01) discard;
    // close foreground object: dark teal cabinet door with wood streaks and a bright edge
    vec3 c = mix(vec3(0.10,0.20,0.19), vec3(0.16,0.32,0.30), 0.5 + 0.5 * sin(vUv.x * 90.0));
    float edge = smoothstep(hw - 0.05, hw - 0.01, abs(vUv.x - cx));
    c = mix(c, vec3(0.98,0.86,0.55), edge * 0.85);
    c *= 0.8 + 0.2 * smoothstep(0.0, 0.25, abs(vUv.x - cx) / hw);
    gl_FragColor = vec4(c, m);
  }` }));
wipeScene.children[0].material.toneMapped = false;

// ---------- per-frame ----------
const tmpV = new THREE.Vector3();
function applyLight(L) {
  hemi.color.set(L.sky); hemi.groundColor.set(L.ground); hemi.intensity = L.hemi;
  sun.color.set(L.sun); sun.intensity = L.sunI;
  scene.fog.color.set(L.fog); scene.fog.near = L.fogNear; scene.fog.far = L.fogFar;
  skyU.top.value.set(L.skyTop); skyU.hor.value.set(L.skyHor); skyU.sunCol.value.set(L.sunDisc || '#000'); skyU.sunSize.value = L.sunSize || 0;
  inkU.sat.value = L.sat; inkU.gain.value.set(L.gain || '#ffffff'); inkU.lift.value.set(L.lift || '#000000'); inkU.vig.value = L.vig ?? 0.22;
}
function placeSun(L, focus) {
  const az = rx(L.az), el = rx(L.el); tmpV.set(Math.cos(el) * Math.cos(az), Math.sin(el), Math.cos(el) * Math.sin(az));
  skyU.sunDir.value.copy(tmpV);
  sun.position.copy(focus).addScaledVector(tmpV, 70); sun.target.position.copy(focus); sun.target.updateMatrixWorld();
  const e = L.shadowExt || 12; const sc = sun.shadow.camera; sc.left = -e; sc.right = e; sc.top = e; sc.bottom = -e; sc.near = 1; sc.far = 180; sc.updateProjectionMatrix();
}
function worldState(Wst, f) {
  const t = f / 30;
  // office clock (living environment): hour/minute/second hands
  clockHands.s.rotation.z = -t * Math.PI * 2 / 6;
  clockHands.m.rotation.z = -t * Math.PI * 2 / 360 - 1.2;
  clockHands.h.rotation.z = -t * Math.PI * 2 / 4320 - 0.7;
  // plants sway
  plants.forEach((p, i) => { p.rotation.z = 0.035 * Math.sin(t * 1.3 + i * 1.7); p.rotation.x = 0.03 * Math.sin(t * 1.1 + i); });
  plantsK.forEach((p, i) => { p.rotation.z = 0.05 * Math.sin(t * 1.5 + i); });
  // lamp sway
  lampG.rotation.z = 0.02 * Math.sin(t * 0.9); lampG.rotation.x = 0.015 * Math.sin(t * 0.7 + 1);
  // dust motes drift
  dust.forEach((d, i) => { const b = d.userData.b; d.position.x += Math.sin(t * b[1] + b[0]) * 0.0022; d.position.y += Math.cos(t * b[2] + b[0]) * 0.0016; d.position.z += Math.sin(t * b[2] * 0.7 + b[0]) * 0.0012; d.material.opacity = 0.5 + 0.4 * Math.sin(t * 2 + i); });
  // screen pulse when the chart is discussed
  const gl = Wst.glow || 0; M.screen.color.setRGB(1 + gl * 0.15, 1 + gl * 0.13, 1 + gl * 0.05);
  // clouds drift
  clouds.forEach((c) => { c.position.x = c.userData.baseX + t * c.userData.sp * 30; c.quaternion.copy(camera.quaternion); });
  // chickens peck + waddle (living environment)
  chickens.forEach((c, i) => { const u = c.userData; const ph = t * (1.6 + i * 0.2) + u.seed; c.rotation.y = 0.6 + 0.5 * Math.sin(t * 0.5 + u.seed); c.position.x = u.x + 0.35 * Math.sin(t * 0.42 + u.seed * 2); c.position.z = u.z + 0.12 * Math.sin(t * 0.55 + u.seed); c.rotation.x = 0.35 * Math.max(0, Math.sin(ph)) ** 2; c.position.y = 0.05 * Math.max(0, Math.sin(ph * 2)); });
  // wipe overlay
  wipeU.on.value = Wst.wipe >= 0 ? 1 : 0; wipeU.t.value = Wst.wipe >= 0 ? Wst.wipe : 0;
}

const swapForNd = (on) => {
  scene.traverse((o) => {
    if (!o.isMesh) return;
    if (on) {
      o.userData.mat0 = o.material;
      if (o.userData.ndSkip) { o.userData.vis0 = o.visible; o.visible = false; return; }
      if (o === sky || o.userData.sky) { o.userData.vis0 = o.visible; o.visible = false; return; }
      o.material = o.userData.nd || ndMat;
    } else { o.material = o.userData.mat0; if (o.userData.vis0 !== undefined) { o.visible = o.userData.vis0; delete o.userData.vis0; } }
  });
};

let CAM_OVERRIDE = null;
window.renderFrame = (f) => {
  const S = shotAt(f), C = CAM_OVERRIDE || camAt(f);
  const L = (STILL_ID && STILL_LIGHTS[STILL_ID]) ? { ...STILL_LIGHTS[STILL_ID] } : lightFor(S, f);
  applyLight(L);
  camera.position.set(...C.pos); camera.up.set(0, 1, 0); camera.lookAt(...C.look); camera.rotateZ(rx(C.roll || 0));
  camera.fov = C.fov; camera.updateProjectionMatrix(); camera.updateMatrixWorld();
  const Wst = { wipe: -1, glow: 0 }; worldState(Wst, f);
  placeSun(L, new THREE.Vector3(...C.look));
  sky.position.copy(camera.position);
  drawActors([...actorsAt(f, C.pos), ...fxAt(f)], camera);
  renderer.setRenderTarget(rtColor); renderer.setClearColor(0x000000, 1); renderer.clear(); renderer.render(scene, camera);
  const fog = scene.fog; scene.fog = null; const sm = renderer.shadowMap.enabled; renderer.shadowMap.enabled = false; renderer.shadowMap.autoUpdate = false;
  swapForNd(true); renderer.setRenderTarget(rtNd); renderer.setClearColor(0x000000, 0); renderer.clear(); renderer.render(scene, camera); swapForNd(false);
  scene.fog = fog; renderer.shadowMap.enabled = sm; renderer.shadowMap.autoUpdate = true;
  const D = dofAt(f); if (STILL_ID && STILL_ID.startsWith('env-office')) { D.cinf = 0; D.focus = 4; }
  inkU.px.value = 2.6; inkU.flash.value = 0;
  renderer.setRenderTarget(rtInk); renderer.render(inkScene, fsCam);
  dofU.focus.value = D.focus; dofU.cinf.value = D.cinf; dofU.near.value = D.near ?? 1;
  renderer.setRenderTarget(null); renderer.render(dofScene, fsCam);
  if (Wst.wipe >= 0) { renderer.autoClear = false; renderer.clearDepth(); renderer.render(wipeScene, fsCam); renderer.autoClear = true; }
  return true;
};
let STILL_ID = null;
window.renderStill = (id) => { const s = STILLS[id]; if (!s) throw new Error('no still ' + id); STILL_ID = id; CAM_OVERRIDE = s.cam || null; window.renderFrame(s.f); CAM_OVERRIDE = null; STILL_ID = null; return true; };
window.STILL_IDS = Object.keys(STILLS);
window.TOTAL = TOTAL;
// ---------- QC trace (no rendering): planted feet, hand contact targets, 2D view shown ----------
window.qcTrace = () => {
  const rows = [];
  for (let f = 0; f < TOTAL; f++) {
    const C = camAt(f), items = actorsAt(f, C.pos);
    const kid = items.find((a) => a.who === 'dontolkecil'), pd = items.find((a) => a.who === 'pakdarma');
    const w = KID_WALKER.frames[f];
    rows.push({ f, shot: shotAt(f).id, cam: C.pos,
      kid: { x: kid.x, z: kid.z, heading: kid.heading, delta: kid.delta, view: viewName(kid.delta), scale: kid.s, cardZ: kid.z, gait: kid.o.gait, bob: kid.o.bob, drive: w.drive,
        handTarget: kid.handWorld, handInContact: f >= TIMELINE.CONTACT0 && f <= TIMELINE.CONTACT1 },
      pd: { x: pd.x, z: pd.z, delta: pd.delta, view: viewName(pd.delta), handTarget: pd.handWorld, handInContact: f >= TIMELINE.PD_CONTACT0 && f <= TIMELINE.PD_CONTACT1 } });
  }
  return { rows, stats: KID_WALKER.stats, total: TOTAL, fps: FPS, stepLen: 0.36, sackH: SACK_H, sK: 0.95 };
};
window.ready = true;
