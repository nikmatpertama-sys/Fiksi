// FIKSI proof world engine — adapted from Ricks Clips Style Kit engine (kit/engine/main.js, MIT, StyleRicksClipskit).
// Kept from the kit: toon materials, painted-texture pipeline, sky shader, shadowed key light, ink (normal+depth edge) pass,
// depth-of-field pass, character cards as unlit billboards with contact blobs, camera/post hooks.
// Rewritten for FIKSI: office meeting room set + kampung yard set, story.js shot plan, rick.js cast cards.
import * as THREE from './lib/three.module.js';
import * as P from './paint.js';
import { SHOTS, TOTAL, shotAt, camAt, dofAt, lightFor, actorsAt, fxAt, worldAt, STILLS } from './story.js';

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
const M = {
  plank: texM(P.planks(1), 3, 4), tableTop: texM(P.planks(5), 3, 1.2), beam: texM(P.beam(2, [30, 38, 34]), 1, 1), wood: toon({ color: '#7a5434' }),
  wall: texM(P.plaster(8, 42), 1, 1), wallV: toon({ color: '#e9d7b4' }), ceiling: toon({ color: '#f5f0e4' }), trim: toon({ color: '#f4ecda' }),
  stone: texM(P.stone(4), 1, 1), roof: texM(P.roof(9), 2, 2), grass: texM(P.grass(6), 1, 1), dirt: texM(P.dirt(7), 14, 14), plaster: texM(P.plaster(18, 36), 1, 1),
  metal: toon({ color: '#b9c1c9' }), low: toon({ color: '#2f4a44' }), dark: toon({ color: '#33373d' }), iron: toon({ color: '#5c5a57' }), leaf: toon({ color: '#4f8a3c' }), leaf2: toon({ color: '#6fae4a' }),
  trunk: toon({ color: '#6a4a32' }), hill: toon({ color: '#7aa64c' }), hillFar: toon({ color: '#8fb070' }), mount: toon({ color: '#93a9bb' }),
  glass: new THREE.MeshBasicMaterial({ color: '#eaf6ff', transparent: true, opacity: 0.22, toneMapped: false }), winGlass: toon({ color: '#4f7591' }),
  screen: new THREE.MeshBasicMaterial({ color: '#ffffff', toneMapped: false }),
  lamp: new THREE.MeshBasicMaterial({ color: '#fff6d8', toneMapped: false }), shade: toon({ color: '#2f7668' }),
  red: toon({ color: '#c0392b' }), teal: toon({ color: '#2f8f74' }), mustard: toon({ color: '#e0a020' }), blue: toon({ color: '#3f6fa8' }), violet: toon({ color: '#7a5aa0' }),
  cardboard: texM(P.beam(11, [32, 44, 52]), 1, 1), burlap: texM(P.beam(13, [36, 38, 62]), 1, 1), white: toon({ color: '#f4f1ea' }),
  steel: toon({ color: '#9aa6b2' }), cream: toon({ color: '#f2e6cc' }), oxide: toon({ color: '#b4552e' }), navy: toon({ color: '#24415f' }), seatG: toon({ color: '#3f6b58' }), flower: toon({ color: '#e58fb0' }),
};
// extra painted material canvases (local to the environment upgrade)
const grainCanvas = (seed, base, dark) => { const [c, g] = cv2(256, 256), r = P.rng(seed); g.fillStyle = base; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 46; i++) { g.strokeStyle = dark; g.globalAlpha = 0.16 + r() * 0.22; g.lineWidth = 1 + r() * 2.4; g.beginPath(); const x = r() * 256; g.moveTo(x, 0); g.bezierCurveTo(x + 9, 80, x - 9, 180, x + r() * 8 - 4, 256); g.stroke(); } g.globalAlpha = 1; return c; };
const concreteCanvas = (seed) => { const [c, g] = cv2(256, 256), r = P.rng(seed); g.fillStyle = '#c9c2b4'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 60; i++) { g.fillStyle = `rgba(120,112,98,${0.06 + r() * 0.1})`; g.beginPath(); g.ellipse(r() * 256, r() * 256, 8 + r() * 30, 5 + r() * 18, r() * 3, 0, 7); g.fill(); } return c; };
M.woodGrain = texM(grainCanvas(14, '#7a5434', '#3d2716'), 1, 1.6);
M.deskTop = texM(grainCanvas(15, '#8a6240', '#442c18'), 3, 1.2);
M.concrete = texM(concreteCanvas(16), 2, 2);
M.ceilBeam = texM(grainCanvas(22, '#b08a5e', '#7a5434'), 1, 0.6);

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
    m.position.set(60 + (r() - 0.5) * 300, 34 + r() * 30, -90 - r() * 150); m.scale.setScalar(18 + r() * 14); m.userData.ndSkip = true; m.userData.baseX = m.position.x; m.userData.sp = 0.004 + r() * 0.004; m.renderOrder = -1; scene.add(m); clouds.push(m); }
}

// ---------- lights ----------
const hemi = new THREE.HemisphereLight('#ffffff', '#ffffff', 1); scene.add(hemi);
const sun = new THREE.DirectionalLight('#ffffff', 2); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.03; sun.shadow.radius = 2;
scene.add(sun); scene.add(sun.target);
const fill = new THREE.DirectionalLight('#ffffff', 0.5); fill.castShadow = false; scene.add(fill); scene.add(fill.target);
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
// exposed ceiling beams + cornice (fills the upper frame, adds real shadow lines)
for (const z of [-5.0, -3.0, -1.0, 1.0, 3.0]) AO(tbox(9.2, 0.18, 0.2, 1.2), M.ceilBeam, 0, OFF.h - 0.09, z);
for (const x of [-3.0, 0, 3.0]) AO(tbox(0.18, 0.15, 12.2, 1.2), M.ceilBeam, x, OFF.h - 0.075, 0);
AO(tbox(9.24, 0.14, 0.2, 2), M.trim, 0, OFF.h - 0.02, -6.0);
AO(tbox(9.24, 0.14, 0.2, 2), M.trim, 0, OFF.h - 0.02, 6.0);
AO(tbox(0.2, 0.14, 12.2, 2), M.trim, -4.54, OFF.h - 0.02, 0);
AO(tbox(0.2, 0.14, 12.2, 2), M.trim, 4.54, OFF.h - 0.02, 0);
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
// view outside the window: street, houses, trees, fence, lamp post, clothesline (real depth / parallax)
AO(tbox(26, 0.3, 26, 3), M.grass, 15.5, -0.16, -0.5, { cast: false });
{ const road = AO(new THREE.PlaneGeometry(4.6, 26), M.concrete, 8.15, 0.004, -0.5, { cast: false }); road.rotation.x = -Math.PI / 2;
  road.material = toon({ map: signTex(concreteCanvas(31), true), color: '#9a958c' });
  AO(tbox(0.24, 0.16, 26, 1.5), toon({ color: '#d6c8ad' }), 5.72, 0.06, -0.5, { cast: false });
  for (let i = 0; i < 8; i++) AO(box(1.1, 0.02, 0.16), M.trim, 8.15, 0.01, -9.4 + i * 2.6, { cast: false });
  for (let z = -4.4; z <= 3.2; z += 0.28) AO(box(0.08, 0.95, 0.07), M.white, 5.35, 0.5, z);
  for (const y of [0.34, 0.78]) AO(box(0.06, 0.09, 7.8), M.wood, 5.35, y, -0.6);
  // lamp post
  AO(cyl(0.07, 0.09, 4.6, 10), toon({ color: '#2f4a44' }), 5.55, 2.3, 2.2);
  AO(box(0.9, 0.07, 0.07), toon({ color: '#2f4a44' }), 5.95, 4.55, 2.2);
  AO(new THREE.SphereGeometry(0.22, 10, 8), M.lamp, 6.35, 4.42, 2.2, { cast: false });
  // houses across the street
  const H = (x, z, w, h, d, wallM, ry = 0) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; office.add(g);
    add(tbox(w, h, d, 2), wallM, 0, h / 2, 0, g, { cast: false });
    const rf = add(new THREE.ConeGeometry(Math.max(w, d) * 0.78, 1.6, 4), M.roof, 0, h + 0.8, 0, g, { cast: false }); rf.rotation.y = Math.PI / 4;
    add(box(0.8, 1.5, 0.08), M.wood, -w * 0.18, 0.75, d / 2 + 0.04, g, { cast: false });
    add(box(0.75, 0.75, 0.08), M.dark, w * 0.22, h * 0.55, d / 2 + 0.04, g, { cast: false });
    add(tbox(1.0, 0.16, 0.3, 1.2), M.wood, w * 0.22, h * 0.33, d / 2 + 0.12, g, { cast: false });
    return g; };
  H(13.2, -1.4, 4.4, 2.6, 3.4, M.plaster, 0.08); H(14.6, 4.6, 3.6, 2.3, 3.2, M.wall, -0.2); H(15.4, -7.2, 3.2, 2.2, 3.0, M.plaster, 0.12);
  // trees + banana plants + bushes
  const T = (x, z, h, s = 1) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.scale.setScalar(s); office.add(g);
    add(cyl(0.14, 0.2, h * 0.55, 9), M.trunk, 0, h * 0.275, 0, g, { cast: false });
    add(new THREE.SphereGeometry(h * 0.32, 12, 10), M.leaf, 0, h * 0.74, 0, g, { cast: false }).scale.set(1.1, 0.92, 1.1);
    add(new THREE.SphereGeometry(h * 0.22, 10, 8), M.leaf2, h * 0.17, h * 0.62, 0.1, g, { cast: false });
    add(new THREE.SphereGeometry(h * 0.2, 10, 8), M.leaf, -h * 0.18, h * 0.66, -0.05, g, { cast: false }); return g; };
  T(11.8, 2.6, 4.4, 1.0); T(10.2, -5.2, 4.0, 0.9); T(17.0, 0.8, 4.8, 1.0); T(6.6, -4.9, 3.4, 0.85);
  for (let i = 0; i < 5; i++) { const bx = 6.0 + i * 2.4, bz = -3.4 + i * 0.9; const g = new THREE.Group(); g.position.set(bx, 0, bz); office.add(g);
    for (let k = 0; k < 5; k++) { const a = k * 1.26; const l = add(new THREE.SphereGeometry(0.7, 9, 7), k % 2 ? M.leaf : M.leaf2, Math.cos(a) * 0.6, 1.2 + (k % 2) * 0.25, Math.sin(a) * 0.5, g, { cast: false }); l.scale.set(1.35, 0.16, 0.55); l.rotation.z = 0.3 * Math.cos(a); l.rotation.y = a; }
    add(cyl(0.08, 0.13, 1.25, 8), M.leaf2, 0, 0.62, 0, g, { cast: false }); }
  for (let i = 0; i < 8; i++) add(new THREE.SphereGeometry(0.45 + (i % 3) * 0.15, 9, 7), i % 2 ? M.leaf : M.leaf2, 6.6 + i * 1.7, 0.35, -8 + i * 2.2, office, { cast: false }).scale.y = 0.72;
  // clothesline between the houses
  { const g = new THREE.Group(); g.position.set(12.2, 0, 1.6); office.add(g);
    for (const x of [-1.6, 1.6]) add(cyl(0.035, 0.035, 2.1, 6), M.wood, x, 1.05, 0, g, { cast: false });
    add(tbox(3.3, 0.02, 0.02, 1), M.dark, 0, 1.95, 0, g, { cast: false });
    ['#e07a2f', '#f4f1ea', '#2f8f74', '#e0c48a', '#b03a3a'].forEach((c, i) => add(box(0.44, 0.62 + (i % 2) * 0.12, 0.02), toon({ color: c }), -1.1 + i * 0.55, 1.62, 0, g, { cast: false })); } }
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
const lampGs = [];
for (const [lx, lz] of []) { const lampG = new THREE.Group(); lampG.position.set(lx, OFF.h, lz); office.add(lampG);
  add(cyl(0.015, 0.015, 0.75, 6), M.dark, 0, -0.375, 0, lampG, { cast: false });
  add(new THREE.ConeGeometry(0.42, 0.34, 20, 1, true), M.shade, 0, -0.86, 0, lampG);
  add(new THREE.SphereGeometry(0.11, 12, 10), M.lamp, 0, -0.9, 0, lampG, { cast: false }); lampGs.push(lampG); }
// ceiling fans (living environment, fills the upper frame)
const fanRotors = [];
for (const [fx, fz] of [[-2.6, -3.6], [2.6, 3.4]]) { const g = new THREE.Group(); g.position.set(fx, OFF.h, fz); office.add(g);
  add(cyl(0.02, 0.02, 0.42, 6), M.dark, 0, -0.21, 0, g, { cast: false });
  const rotor = new THREE.Group(); rotor.position.y = -0.44; g.add(rotor); add(new THREE.SphereGeometry(0.11, 10, 8), M.steel, 0, 0, 0, rotor, { cast: false });
  for (let i = 0; i < 4; i++) { const b = add(box(0.92, 0.025, 0.16), M.woodGrain, 0, 0, 0, rotor, { cast: false }); b.rotation.y = i * Math.PI / 2; b.position.set(Math.cos(i * Math.PI / 2) * 0.48, 0, Math.sin(i * Math.PI / 2) * 0.48); }
  fanRotors.push(rotor); }

// meeting table (center) + runner + props
const table = new THREE.Group(); office.add(table);
AO(tbox(4.4, 0.12, 1.85, 1.6), M.deskTop, 0, 0.74, 0);
AO(tbox(4.6, 0.02, 0.44, 1.4), M.teal, 0, 0.81, 0, { cast: false });
for (const x of [-1.95, 1.95]) for (const z of [-0.75, 0.75]) AO(tbox(0.14, 0.72, 0.14, 1), M.woodGrain, x, 0.36, z);
AO(tbox(4.0, 0.1, 0.12, 1.5), M.woodGrain, 0, 0.66, 0.8);
AO(tbox(4.0, 0.1, 0.12, 1.5), M.woodGrain, 0, 0.66, -0.8);
// papers, pen, cups, bell, folders
const papers = (x, z, rot = 0, col = '#fffdf4') => { const [c, g] = cv2(128, 180); g.fillStyle = col; g.fillRect(0, 0, 128, 180); g.fillStyle = '#b9b3a4'; for (let i = 0; i < 6; i++) g.fillRect(14, 25 + i * 22, 90 - (i % 3) * 14, 6); const m = AO(new THREE.PlaneGeometry(0.32, 0.45), new THREE.MeshToonMaterial({ gradientMap: grad, map: signTex(c) }), x, 0.815, z, { cast: false }); m.rotation.set(-Math.PI / 2, 0, rot); return m; };
papers(-1.9, 0.2, 0.2); papers(0.4, -0.35, -0.3); papers(1.5, 0.42, 0.15); papers(-0.6, 0.5, 0.6, '#f2f7ff'); papers(1.15, -0.55, -0.2, '#fff6dd');
const pen3d = (x, z, rot, col = '#c0392b') => { const g = new THREE.Group(); g.position.set(x, 0.835, z); g.rotation.y = rot; office.add(g); add(cyl(0.014, 0.014, 0.32, 8), M.dark, 0, 0, 0, g, { cast: false }).rotation.z = Math.PI / 2; add(cyl(0.011, 0.011, 0.26, 8), toon({ color: col }), 0.02, 0, 0, g, { cast: false }).rotation.z = Math.PI / 2; return g; };
pen3d(0.15, 0.28, 0.5); pen3d(-0.5, -0.2, -0.7, '#e0a020'); pen3d(1.8, -0.1, 0.2, '#7a2e3a');
// parcel scale + tape rolls + label roll (props of the shipping-office beat)
{ AO(box(0.46, 0.1, 0.38), M.steel, -0.78, 0.9, 0.2); AO(box(0.36, 0.03, 0.3), M.white, -0.78, 0.97, 0.2); AO(tbox(0.36, 0.22, 0.3, 0.6), M.cardboard, -0.78, 1.1, 0.2); AO(box(0.26, 0.004, 0.02), toon({ color: '#e8d7a8' }), -0.78, 1.212, 0.2, { cast: false }); AO(box(0.2, 0.005, 0.12), M.white, -0.78, 1.214, 0.2, { cast: false });
  for (const [x, z, c] of [[0.95, 0.16, '#e0a020'], [1.05, 0.3, '#2f8f74'], [-1.3, -0.28, '#c0392b'], [0.2, -0.42, '#7a5aa0']]) { AO(cyl(0.085, 0.085, 0.055, 14), toon({ color: c }), x, 0.855, z); AO(cyl(0.042, 0.042, 0.06, 12), M.dark, x, 0.86, z, { cast: false }); } }
for (const [x, z] of [[-1.08, 0.42], [1.55, 0.5], [-0.2, -0.62], [1.95, -0.35], [-2.0, 0.35]]) { AO(cyl(0.055, 0.042, 0.13, 14), M.white, x, 0.88, z); AO(cyl(0.048, 0.048, 0.012, 14), toon({ color: '#8a5a34' }), x, 0.94, z, { cast: false }); }
// laptop Raka: open on the left side of the table near where he stands
const laptop = new THREE.Group(); laptop.position.set(-1.72, 0.8, -0.42); laptop.rotation.y = 0.42; office.add(laptop);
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
const plants = [plant(-4.05, 0, 4.9, 1.25), plant(4.0, 0, -5.3, 1.1), plant(-4.05, 0, 2.6, 0.95), plant(1.85, 0.8, 0.0, 0.5)];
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

// ---- office set dressing (upgrade): copier, parcel shelf, wall board, hand truck, window blinds, foreground parcel trolley
{ const g = new THREE.Group(); g.position.set(4.02, 0, -3.05); office.add(g);
  add(tbox(0.9, 0.62, 0.62, 1), M.steel, 0, 0.31, 0, g); add(box(0.84, 0.3, 0.56), M.dark, 0, 0.05, 0, g, { cast: false });
  add(tbox(0.96, 0.36, 0.68, 1), M.white, 0, 0.8, 0, g); add(box(0.7, 0.07, 0.5), M.dark, 0, 1.0, 0, g, { cast: false });
  for (let i = 0; i < 3; i++) add(box(0.62, 0.03, 0.4), M.trim, 0, 0.66 + i * 0.045, 0.2, g, { cast: false });
  const [c, gg] = cv2(128, 64); gg.fillStyle = '#16324f'; gg.fillRect(0, 0, 128, 64); gg.fillStyle = '#7cf2c8'; gg.font = 'bold 24px "DejaVu Sans", sans-serif'; gg.textAlign = 'center'; gg.fillText('SIAP', 64, 42);
  const led = new THREE.Mesh(new THREE.PlaneGeometry(0.22, 0.11), new THREE.MeshBasicMaterial({ map: signTex(c), toneMapped: false })); led.position.set(0.28, 0.94, 0.345); g.add(led); }
{ const g = new THREE.Group(); g.position.set(4.1, 0, 4.15); office.add(g);
  add(tbox(0.55, 0.06, 2.4, 1.2), M.woodGrain, 0, 0.24, 0, g); add(tbox(0.55, 0.06, 2.4, 1.2), M.woodGrain, 0, 0.98, 0, g); add(tbox(0.55, 0.06, 2.4, 1.2), M.woodGrain, 0, 1.72, 0, g);
  for (const z of [-1.18, 0, 1.18]) add(tbox(0.06, 1.7, 0.06, 1), M.woodGrain, 0, 0.86, z, g);
  for (const y of [0.27, 1.01, 1.75]) for (let i = 0; i < 4; i++) { const h = 0.34 + ((i + 1) % 3) * 0.07, w = 0.42 + (i % 2) * 0.06; const m = i % 2 ? M.burlap : M.cardboard; add(tbox(w, h, 0.45, 0.6), m, -0.02, y + h / 2, -0.9 + i * 0.6, g); add(box(w * 0.5, 0.004, 0.22), M.white, -0.02, y + h + 0.004, -0.9 + i * 0.6, g, { cast: false }); } }
{ const g = new THREE.Group(); g.position.set(3.7, 0, -3.95); g.rotation.y = -0.55; office.add(g);
  for (const s of [-0.24, 0.24]) add(cyl(0.032, 0.032, 1.42, 8), M.mustard, s, 0.84, 0.02, g);
  add(cyl(0.03, 0.03, 0.56, 8), M.mustard, 0, 1.54, 0.02, g).rotation.z = Math.PI / 2;
  add(box(0.56, 0.05, 0.34), M.steel, 0, 0.18, -0.16, g);
  for (const s of [-0.22, 0.22]) add(cyl(0.11, 0.11, 0.06, 14), M.dark, s, 0.11, 0.14, g).rotation.x = Math.PI / 2; }
{ const [c, g] = cv2(512, 384); g.fillStyle = '#f2f0e6'; g.fillRect(0, 0, 512, 384); g.strokeStyle = '#b9b3a4'; g.lineWidth = 10; g.strokeRect(5, 5, 502, 374);
  g.fillStyle = '#2f6f6a'; g.font = 'bold 42px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.fillText('TUGAS HARI INI', 256, 62);
  g.fillStyle = '#2e211d'; g.font = 'bold 28px "DejaVu Sans", sans-serif'; g.textAlign = 'left'; for (let i = 0; i < 4; i++) g.fillText(['- Cek kode agen paket', '- Timbang paket sore', '- Kirim kurir Sukamaju', '- Lapor bu Sari'][i], 42, 130 + i * 56);
  ['#ffe36e', '#8fd0f5', '#f29a9a', '#a8e6a1'].forEach((col, i) => { g.fillStyle = col; g.fillRect(330 + (i % 2) * 86, 290 + Math.floor(i / 2) * 0, 78, 78); g.fillStyle = 'rgba(60,50,40,.5)'; g.fillRect(338 + (i % 2) * 86, 306, 62, 5); g.fillRect(338 + (i % 2) * 86, 318, 44, 5); });
  const p = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 1.12), new THREE.MeshBasicMaterial({ map: signTex(c), toneMapped: false })); p.position.set(-4.4, 1.95, 3.55); p.rotation.y = Math.PI / 2; office.add(p);
  AO(tbox(1.62, 0.07, 1.24, 1.5), M.woodGrain, -4.44, 1.95, 3.55).rotation.y = Math.PI / 2; }
for (let i = 0; i < 6; i++) { const sl = AO(tbox(0.075, 0.045, 3.32, 1), M.trim, 4.33, 2.49 - i * 0.055, -0.5, { cast: false }); sl.rotation.z = 0.55; }
// foreground parcel trolley: a real 3D occluder in front of the 2D Dontol card in the medium shot
{ const g = new THREE.Group(); g.position.set(0.80, 0, 2.12); g.rotation.y = 0.55; g.scale.setScalar(0.88); office.add(g);
  add(tbox(0.78, 0.08, 0.58, 1), M.steel, 0, 0.17, 0, g);
  for (const dx of [-0.31, 0.31]) for (const dz of [-0.2, 0.2]) add(cyl(0.05, 0.05, 0.09, 10), M.dark, dx, 0.09, dz, g);
  for (const dx of [-0.33, 0.33]) add(cyl(0.024, 0.024, 0.95, 8), M.steel, dx, 0.66, 0.24, g);
  add(cyl(0.026, 0.026, 0.8, 8), M.steel, 0, 1.12, 0.24, g).rotation.z = Math.PI / 2;
  const pk = (w, h, d, x, y, z, ry) => { const b = new THREE.Group(); b.position.set(x, y, z); b.rotation.y = ry; g.add(b); add(tbox(w, h, d, 0.6), M.cardboard, 0, h / 2, 0, b); add(box(w * 0.5, 0.004, d * 0.5), M.white, 0, h + 0.004, 0, b, { cast: false }); add(box(w * 0.46, 0.05, 0.02), toon({ color: '#c0392b' }), 0, h * 0.62, d / 2 + 0.012, b, { cast: false }); return b; };
  pk(0.68, 0.46, 0.52, 0, 0.21, 0, 0.06); pk(0.6, 0.42, 0.48, 0.02, 0.67, 0.01, -0.1); pk(0.5, 0.34, 0.42, -0.02, 1.09, 0.02, 0.14); }
// chairs around the table (8) — colours add hue families
const chair = (x, z, col, ry = 0, seatY = 0.48) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; office.add(g);
  add(box(0.5, 0.07, 0.5), toon({ color: col }), 0, seatY, 0, g); add(box(0.5, 0.52, 0.08), toon({ color: col }), 0, seatY + 0.34, -0.24, g);
  for (const dx of [-0.2, 0.2]) for (const dz of [-0.2, 0.2]) add(cyl(0.03, 0.03, seatY, 8), M.dark, dx, seatY / 2, dz, g); return g; };
chair(-2.20, 0.0, '#7a2e3a', Math.PI / 2); chair(2.20, 0.0, '#3f6fa8', -Math.PI / 2);
chair(-1.38, -1.38, '#2f8f74'); chair(-0.42, -1.38, '#e0a020'); chair(0.54, -1.38, '#7a5aa0'); chair(1.50, -1.38, '#c0392b');
chair(-0.70, 1.38, '#3f6fa8', Math.PI); chair(0.70, 1.38, '#2f8f74', Math.PI);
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
  AH(tbox(1.05, 1.0, 0.08, 1.6), M.winGlass, x, 2.15, 2.42, { cast: false });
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
{ const [c, g] = cv2(768, 192); g.fillStyle = '#7a5434'; g.fillRect(0, 0, 768, 192); g.strokeStyle = '#3b2a1c'; g.lineWidth = 14; g.strokeRect(7, 7, 754, 178); g.fillStyle = '#f6e6c4'; g.font = 'bold 62px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.fillText('RUMAH PAK DARMA', 384, 120);
  const p = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 0.65), new THREE.MeshBasicMaterial({ map: signTex(c), toneMapped: false })); p.position.set(VX, 2.50, -5.58); kampung.add(p);
  AK(tbox(2.76, 0.08, 0.06, 1.5), M.wood, VX, 2.86, -5.60); AK(tbox(2.76, 0.08, 0.06, 1.5), M.wood, VX, 2.14, -5.60); }
// rice sacks (karung padi) lined up — hero props
const SACK_X = [57.45, 58.4, 59.35, 60.3, 61.25, 62.2];
const sackTex = (() => { const [c, g] = cv2(256, 256); g.fillStyle = '#d9bd82'; g.fillRect(0, 0, 256, 256); g.strokeStyle = 'rgba(150,120,70,.55)'; g.lineWidth = 2; for (let i = 0; i < 32; i++) { g.beginPath(); g.moveTo(i * 8, 0); g.lineTo(i * 8, 256); g.stroke(); g.beginPath(); g.moveTo(0, i * 8); g.lineTo(256, i * 8); g.stroke(); } g.strokeStyle = '#a8834a'; g.lineWidth = 5; g.setLineDash([10, 6]); g.beginPath(); g.moveTo(0, 120); g.lineTo(256, 120); g.stroke(); g.setLineDash([]); g.fillStyle = '#2e211d'; g.font = 'bold 46px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.fillText('PADI', 128, 80); g.fillStyle = '#c0392b'; g.font = 'bold 26px "DejaVu Sans", sans-serif'; g.fillText('SUKAMAJU', 128, 176); return c; })();
M.sack = toon({ map: signTex(sackTex, true) });
SACK_X.forEach((x, i) => {
  const g = new THREE.Group(); g.position.set(x, 0, -3.35 + (i % 2 ? 0.06 : -0.04)); g.rotation.y = (i % 3 - 1) * 0.16; kampung.add(g);
  const b = add(tbox(0.74, 0.92, 0.62, 0.72), M.sack, 0, 0.46, 0, g); b.scale.set(1, 1, 1);
  add(cyl(0.1, 0.24, 0.24, 10), M.sack, 0, 1.0, 0, g); add(cyl(0.12, 0.12, 0.05, 10), toon({ color: '#8a5a34' }), 0, 0.95, 0, g, { cast: false });
  add(box(0.76, 0.04, 0.64), toon({ color: '#8a5a34' }), 0, 0.12, 0, g, { cast: false });
});
// picket fence (children watch from behind it) + "AGEN SUKAMAJU" board
for (let x = 54.8; x <= 65.4; x += 0.24) { if (x > 58.9 && x < 59.6) continue; AK(box(0.1, 1.05 + 0.04 * Math.sin(x * 7), 0.06), M.white, x, 0.53, 2.45); }
for (const y of [0.36, 0.82]) { AK(box(5.0, 0.09, 0.08), M.wood, 56.9, y, 2.42); AK(box(5.9, 0.09, 0.08), M.wood, 62.3, y, 2.42); }
for (const x of [58.95, 59.55]) AK(tbox(0.12, 1.15, 0.12, 1), M.wood, x, 0.58, 2.4);
{ const [c, g] = cv2(640, 220); g.fillStyle = '#2f8f74'; g.fillRect(0, 0, 640, 220); g.strokeStyle = '#1c5a4a'; g.lineWidth = 12; g.strokeRect(8, 8, 624, 204); g.fillStyle = '#fff6e0'; g.font = 'bold 66px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.fillText('AGEN', 320, 90); g.fillText('SUKAMAJU', 320, 176); const p = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 0.82), new THREE.MeshBasicMaterial({ map: signTex(c), toneMapped: false })); p.position.set(62.3, 1.0, 2.36); kampung.add(p); }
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
for (let i = 0; i < 8; i++) { const a = 2.4 + i * 0.35, d = 560, hh = 70 + (i % 3) * 30; add(new THREE.ConeGeometry(130, hh, 7), M.mount, VX + Math.cos(a) * d, hh / 2 - 6, -30 + Math.sin(a) * d * 0.6, kampung, { cast: false }); }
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
hen(58.5, 0.1, '#f4f1ea', 1); hen(60.9, 0.4, '#c98a4a', 2); hen(61.7, -1.2, '#f4f1ea', 3); hen(57.7, 1.3, '#b86a3a', 4);
// ---- kampung set dressing (upgrade): power pole + wires, coconut palms, banana plants, laundry, bicycle, rice baskets, firewood, flowers, path stones, far houses
{ for (const [x, z] of [[53.4, 1.9], [66.8, 1.4]]) { const g = new THREE.Group(); g.position.set(x, 0, z); kampung.add(g);
    add(cyl(0.09, 0.12, 5.6, 8), M.trunk, 0, 2.8, 0, g); add(box(1.2, 0.09, 0.09), M.wood, 0, 5.1, 0, g); add(box(0.9, 0.07, 0.07), M.wood, 0, 4.75, 0, g);
    for (const dx of [-0.5, 0, 0.5]) add(cyl(0.035, 0.035, 0.14, 6), M.white, dx, 5.22, 0, g, { cast: false }); }
  const wire = (y) => { const pts = []; for (let i = 0; i <= 16; i++) { const t = i / 16; pts.push(new THREE.Vector3(53.4 + t * 13.4, y - Math.sin(t * Math.PI) * 0.55, 1.9 - t * 0.5)); } const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 40, 0.012, 5, false), new THREE.MeshBasicMaterial({ color: '#2a2622', toneMapped: false })); m.userData.ndSkip = true; kampung.add(m); };
  wire(5.3); wire(5.06); wire(4.82); }
const palm = (x, z, h = 6.2, lean = 0.6) => { const g = new THREE.Group(); g.position.set(x, 0, z); kampung.add(g);
  for (let i = 0; i < 7; i++) { const t = i / 7, t2 = (i + 1) / 7; const seg = add(cyl(0.1 + 0.03 * (1 - t), 0.13 + 0.04 * (1 - t2), h / 7 * 1.02, 8), toon({ color: i % 2 ? '#7a5c3e' : '#6a4e34' }), lean * t * t * h * 0.14, h * (t + t2) / 2, 0, g); seg.rotation.z = -lean * t * 0.1; }
  const crown = new THREE.Group(); crown.position.set(lean * h * 0.14, h, 0); g.add(crown);
  for (let i = 0; i < 9; i++) { const a = i * 0.7; const l = add(new THREE.SphereGeometry(0.9, 9, 7), i % 2 ? M.leaf : M.leaf2, Math.cos(a) * 0.75, -0.25 - (i % 2) * 0.2, Math.sin(a) * 0.75, crown); l.scale.set(1.5, 0.16, 0.5); l.rotation.z = -0.45 * Math.cos(a); l.rotation.y = a; }
  for (let i = 0; i < 2; i++) add(new THREE.SphereGeometry(0.13, 8, 6), M.mustard, 0.16 - i * 0.3, -0.35, 0.12, crown); return g; };
palm(54.2, -5.6, 6.6, 0.85); palm(66.2, -1.2, 5.9, 0.6); palm(64.9, -8.6, 7.0, 0.7); palm(51.8, 0.6, 5.4, 0.7);
palm(57.5, -8.9, 8.4, 0.7); palm(62.8, -8.7, 7.9, 0.6);
{ const g = new THREE.Group(); g.position.set(56.2, 0, -4.6); g.rotation.y = 0.4; kampung.add(g);
  for (let i = 0; i < 4; i++) { const a = i * 1.1; add(cyl(0.035, 0.05, 1.5, 7), M.leaf2, Math.cos(a) * 0.16, 0.75, Math.sin(a) * 0.12, g).rotation.z = Math.cos(a) * 0.18; const l = add(new THREE.SphereGeometry(0.52, 9, 7), i % 2 ? M.leaf : M.leaf2, Math.cos(a) * 0.62, 1.5, Math.sin(a) * 0.3, g); l.scale.set(1.25, 0.14, 0.5); l.rotation.z = 0.38 * Math.cos(a); l.rotation.y = a; } }
{ const g = new THREE.Group(); g.position.set(62.9, 0, -4.9); kampung.add(g);
  for (const x of [-1.25, 1.25]) add(cyl(0.035, 0.035, 2.2, 6), M.wood, x, 1.1, 0, g);
  const rope = add(tbox(2.6, 0.018, 0.018, 1), M.dark, 0, 2.08, 0, g, { cast: false });
  ['#e07a2f', '#f4f1ea', '#2f8f74', '#e0c48a', '#b03a3a', '#7a5aa0'].forEach((col, i) => { const m = add(box(0.34, 0.5 + (i % 2) * 0.16, 0.02), toon({ color: col }), -1.0 + i * 0.4, 1.78, 0, g, { cast: false }); m.rotation.z = (i % 2 ? 1 : -1) * 0.03; }); }
{ const g = new THREE.Group(); g.position.set(56.3, 0, -2.1); g.rotation.y = 1.2; kampung.add(g);
  for (const x of [-0.42, 0.42]) add(new THREE.TorusGeometry(0.3, 0.035, 8, 20), M.dark, x, 0.3, 0, g);
  add(cyl(0.022, 0.022, 0.8, 6), M.oxide, 0, 0.52, 0, g).rotation.z = Math.PI / 2;
  add(cyl(0.022, 0.022, 0.52, 6), M.oxide, -0.16, 0.62, 0, g).rotation.z = 0.5;
  add(cyl(0.022, 0.022, 0.5, 6), M.oxide, 0.3, 0.62, 0, g).rotation.z = -0.35;
  add(cyl(0.02, 0.02, 0.42, 6), M.dark, 0.44, 0.82, 0, g).rotation.z = -0.3;
  add(box(0.28, 0.06, 0.14), M.dark, -0.3, 0.9, 0, g);
  add(cyl(0.018, 0.018, 0.5, 6), M.dark, 0.52, 1.0, 0, g).rotation.x = Math.PI / 2; }
for (const [x, z, r] of [[60.1, -1.55, 0.46], [60.72, -1.15, 0.32]]) { const g = new THREE.Group(); g.position.set(x, 0, z); kampung.add(g);
  add(new THREE.CylinderGeometry(r, r * 0.7, 0.34, 16, 1, true), toon({ color: '#c9a45c', side: THREE.DoubleSide }), 0, 0.17, 0, g);
  add(new THREE.CylinderGeometry(r * 0.92, r * 0.92, 0.05, 16), toon({ color: '#efe2b4' }), 0, 0.33, 0, g);
  add(new THREE.SphereGeometry(r * 0.72, 12, 8), toon({ color: '#f6ecc4' }), 0, 0.37, 0, g).scale.y = 0.34; }
{ const g = new THREE.Group(); g.position.set(55.55, 0, -6.0); g.rotation.y = 0.3; kampung.add(g);
  for (let r = 0; r < 3; r++) for (let i = 0; i < 5 - r; i++) add(cyl(0.075, 0.075, 0.9, 7), toon({ color: r % 2 ? '#8a6a48' : '#9a7a52' }), 0, 0.08 + r * 0.14, -0.34 + i * 0.16 + r * 0.08, g).rotation.z = Math.PI / 2; }
for (let i = 0; i < 16; i++) { const x = 54.9 + i * 0.68, z = 2.58 + (i % 2) * 0.1; add(new THREE.SphereGeometry(0.085, 7, 6), i % 3 === 0 ? M.red : i % 3 === 1 ? M.mustard : M.flower, x, 0.24, z, kampung, { cast: false }); add(new THREE.SphereGeometry(0.15, 7, 6), M.leaf2, x + 0.13, 0.14, z + 0.04, kampung, { cast: false }).scale.y = 0.6; }
{ const r = P.rng(83); for (let i = 0; i < 9; i++) { const m = add(new THREE.CircleGeometry(0.2 + r() * 0.12, 9), toon({ color: i % 2 ? '#b9b0a0' : '#a89c86' }), 58.9 + (r() - 0.5) * 2.6, 0.028, 2.0 - i * 0.5 - r() * 0.3, kampung, { cast: false }); m.rotation.x = -Math.PI / 2; m.scale.z = 0.7; } }
for (let i = 0; i < 5; i++) { const x = 48 + i * 7 + (i % 2) * 2, z = -22 - i * 3; const g = new THREE.Group(); g.position.set(x, 0, z); kampung.add(g); add(tbox(3.6 + (i % 2), 2.3 + (i % 3) * 0.3, 3.2, 2), i % 2 ? M.wall : M.plaster, 0, 1.35, 0, g, { cast: false }); const rf = add(new THREE.ConeGeometry(3.1, 1.6, 4), M.roof, 0, 3.2, 0, g, { cast: false }); rf.rotation.y = Math.PI / 4; }
// clouds near kampung
for (const c of clouds) { c.position.x += VX * 0.95; c.position.z -= 20; c.position.y = 42 + (c.position.y % 26); c.userData.baseX = c.position.x; }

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
    this.blob = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: blobTex, color: '#3a2c3e', transparent: true, opacity: 0.92, depthWrite: false, fog: true }));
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
    const c = getCard(i); c.draw(a.key, a.draw);
    c.mesh.visible = true; c.mesh.position.set(a.x, a.y, a.z);
    const s = a.s || 1; c.mesh.scale.set(s * (a.flip ? -1 : 1), s, s);
    c.mesh.rotation.set(0, Math.atan2(cam.position.x - a.x, cam.position.z - a.z) + (a.yaw || 0), a.roll || 0);
    c.mat.color.set(a.tint || '#ffffff'); c.mat.opacity = a.alpha ?? 1;
    c.mesh.castShadow = a.shadow !== false; c.mesh.renderOrder = a.order || 2;
    if (a.blob !== false) { c.blob.visible = true; c.blob.position.set(a.x, (a.ground ?? 0) + 0.025, a.z); c.blob.scale.set(0.95 * s, 0.62 * s, 1); }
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
  fill.color.set(L.fillCol || '#e3ecff'); fill.intensity = L.fill ?? 0.4;
  scene.fog.color.set(L.fog); scene.fog.near = L.fogNear; scene.fog.far = L.fogFar;
  skyU.top.value.set(L.skyTop); skyU.hor.value.set(L.skyHor); skyU.sunCol.value.set(L.sunDisc || '#000'); skyU.sunSize.value = L.sunSize || 0;
  inkU.sat.value = L.sat; inkU.gain.value.set(L.gain || '#ffffff'); inkU.lift.value.set(L.lift || '#000000'); inkU.vig.value = L.vig ?? 0.22;
}
function placeSun(L, focus) {
  const az = rx(L.az), el = rx(L.el); tmpV.set(Math.cos(el) * Math.cos(az), Math.sin(el), Math.cos(el) * Math.sin(az));
  skyU.sunDir.value.copy(tmpV);
  sun.position.copy(focus).addScaledVector(tmpV, 70); sun.target.position.copy(focus); sun.target.updateMatrixWorld();
  fill.position.copy(focus).addScaledVector(tmpV, -40).add(new THREE.Vector3(0, 26, 0)); fill.target.position.copy(focus); fill.target.updateMatrixWorld();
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
  // pendant lamps sway + ceiling fans turn
  lampGs.forEach((g, i) => { g.rotation.z = 0.02 * Math.sin(t * 0.9 + i * 1.3); g.rotation.x = 0.015 * Math.sin(t * 0.7 + 1 + i); });
  fanRotors.forEach((r, i) => { r.rotation.y = t * (2.6 + i * 0.4); });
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
  const S = shotAt(f), L = lightFor(S, f), C = CAM_OVERRIDE || camAt(f);
  applyLight(L);
  camera.position.set(...C.pos); camera.up.set(0, 1, 0); camera.lookAt(...C.look); camera.rotateZ(rx(C.roll || 0));
  camera.fov = C.fov; camera.updateProjectionMatrix(); camera.updateMatrixWorld();
  const Wst = worldAt(f); worldState(Wst, f);
  placeSun(L, new THREE.Vector3(...C.look));
  sky.position.copy(camera.position);
  drawActors([...actorsAt(f), ...fxAt(f)], camera);
  renderer.setRenderTarget(rtColor); renderer.setClearColor(0x000000, 1); renderer.clear(); renderer.render(scene, camera);
  const fog = scene.fog; scene.fog = null; const sm = renderer.shadowMap.enabled; renderer.shadowMap.enabled = false; renderer.shadowMap.autoUpdate = false;
  swapForNd(true); renderer.setRenderTarget(rtNd); renderer.setClearColor(0x000000, 0); renderer.clear(); renderer.render(scene, camera); swapForNd(false);
  scene.fog = fog; renderer.shadowMap.enabled = sm; renderer.shadowMap.autoUpdate = true;
  const D = dofAt(f);
  inkU.px.value = 2.6; inkU.flash.value = 0;
  renderer.setRenderTarget(rtInk); renderer.render(inkScene, fsCam);
  dofU.focus.value = D.focus; dofU.cinf.value = D.cinf; dofU.near.value = D.near ?? 1;
  renderer.setRenderTarget(null); renderer.render(dofScene, fsCam);
  if (Wst.wipe >= 0) { renderer.autoClear = false; renderer.clearDepth(); renderer.render(wipeScene, fsCam); renderer.autoClear = true; }
  return true;
};
window.renderStill = (id) => { const s = STILLS[id]; if (!s) throw new Error('no still ' + id); CAM_OVERRIDE = s.cam; window.renderFrame(s.f); CAM_OVERRIDE = null; return true; };
window.STILL_IDS = Object.keys(STILLS);
window.TOTAL = TOTAL;
window.ready = true;
