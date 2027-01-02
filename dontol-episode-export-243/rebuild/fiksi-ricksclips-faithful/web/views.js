// views.js — ADDITIVE multi-direction 2D cut-out views for the Fiksi cast (motion foundation).
// Locked rick.js / cast.js / paint.js / motion.js are NOT modified. Same visual language as rick.js:
// white round head, thick dark-brown ink outline, pear-shaped pill body, dark chunky limbs, small shoe ovals.
// Views: 0 front, 1 three-quarter front, 2 profile, 3 three-quarter back, 4 back.
// delta angle: 0 = facing the camera, +90 = facing screen right, 180 = facing away. Negative = facing screen left.
// Supported characters (multi-view): see MULTIVIEW. Other cast members keep the locked front view (rick.js).
import { CAST } from './cast.js';

const LINE = '#2e211d', HEAD = '#f8f6f2', HEAD_SH = '#d8d1c8', FC = '#2b1f1c', LW = 6;
const D2R = Math.PI / 180;
export const K_UNIT = 0.002835;   // metres per rick unit at actor scale 1 (card 1.35 m x 2.25 m, scale 1.26)
export const ORIGIN_Y = 975;      // design-space y of the ground origin (shoes touch y = 0 -> world y = 0)
export const SCALE = 1.26;
export const MULTIVIEW = ['dontolkecil', 'pakdarma', 'kidA', 'kidB'];
export const VIEW_NAMES = ['front', 'three-quarter', 'profile', 'three-quarter-back', 'back'];

const mulc = (hex, k) => { const n = parseInt(hex.slice(1), 16), c = [(n >> 16) & 255, (n >> 8) & 255, n & 255].map((v, i) => Math.max(0, Math.min(255, Math.round(v * (Array.isArray(k) ? k[i] : k))))); return '#' + c.map((v) => v.toString(16).padStart(2, '0')).join(''); };
const P = (g, pts, close = true) => { g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); if (close) g.closePath(); };
const fillLine = (g, fill, lw = LW, col = LINE) => { if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = col; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); } };
const ell = (g, x, y, rx, ry, fill, lw = LW, rot = 0) => { g.beginPath(); g.ellipse(x, y, Math.abs(rx), Math.abs(ry), rot, 0, Math.PI * 2); fillLine(g, fill, lw); };
const line = (g, pts, lw = LW, col = LINE) => { P(g, pts, false); g.lineWidth = lw; g.strokeStyle = col; g.lineCap = 'round'; g.lineJoin = 'round'; g.stroke(); };
const qc = (a, c, b, n = 14) => { const o = []; for (let i = 0; i <= n; i++) { const t = i / n, s = 1 - t; o.push([s * s * a[0] + 2 * s * t * c[0] + t * t * b[0], s * s * a[1] + 2 * s * t * c[1] + t * t * b[1]]); } return o; };
const sup = (cx, cy, rx, ry, nT = 2.6, nB = 2.6, n = 64) => { const o = []; for (let i = 0; i < n; i++) { const t = i / n * Math.PI * 2, c = Math.cos(t), s = Math.sin(t), e = 2 / (s < 0 ? nT : nB); o.push([cx + rx * Math.sign(c) * Math.abs(c) ** e, cy + ry * Math.sign(s) * Math.abs(s) ** e]); } return o; };
const clip = (g, pts, fn) => { g.save(); P(g, pts); g.clip(); fn(); g.restore(); };
const softShade = (g, pts, cx, cy, r, base, sh) => { const gr = g.createRadialGradient(cx - 0.35 * r, cy - 0.4 * r, 0.1 * r, cx, cy, 1.25 * r); gr.addColorStop(0, base); gr.addColorStop(0.62, base); gr.addColorStop(1, sh); P(g, pts); g.fillStyle = gr; g.fill(); };
const inkRing = (g, pts, w0 = 7, k = 0.6, ang = Math.PI * 0.32, col = LINE) => {
  const n = pts.length; let cx = 0, cy = 0; for (const [x, y] of pts) { cx += x / n; cy += y / n; }
  const out = [], inn = [];
  pts.forEach((q, i) => { const a = pts[(i + n - 1) % n], b = pts[(i + 1) % n]; let nx = b[1] - a[1], ny = a[0] - b[0]; const l = Math.hypot(nx, ny) || 1; nx /= l; ny /= l;
    const h = 0.5 * w0 * (1 + k * Math.cos(Math.atan2(q[1] - cy, q[0] - cx) - ang)) * (1 + 0.08 * Math.sin(i * 1.7));
    out.push([q[0] + nx * h, q[1] + ny * h]); inn.push([q[0] - nx * h, q[1] - ny * h]); });
  g.beginPath(); out.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); inn.reverse().forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath();
  g.fillStyle = col; g.fill('evenodd');
};
const limbStroke = (g, pts, w0, w1, col = LINE) => { const n = pts.length; for (let i = 0; i < n - 1; i++) { const t = i / (n - 1); line(g, [pts[i], pts[i + 1]], w0 + (w1 - w0) * t, col); } };

// ---------- faces (same expressions / shapes as locked rick.js) ----------
const FC_FACE = '#2b1f1c';
const EYES = {
  dot: (g, x, y) => ell(g, x, y, 8, 12.5, FC_FACE, 0),
  dash: (g, x, y) => line(g, [[x - 15, y], [x + 15, y]], 8, FC_FACE),
  ring: (g, x, y) => { ell(g, x, y, 18, 18, '#fff', 6); ell(g, x, y, 5, 5, FC_FACE, 0); },
  half: (g, x, y) => { g.save(); g.beginPath(); g.rect(x - 20, y - 2, 40, 30); g.clip(); ell(g, x, y - 1, 10, 11, FC_FACE, 0); g.restore(); line(g, [[x - 13, y - 2], [x + 13, y - 2]], 6, FC_FACE); },
  smug: (g, x, y) => { g.save(); g.beginPath(); g.rect(x - 20, y, 40, 30); g.clip(); ell(g, x + 2, y + 1, 10, 9, FC_FACE, 0); g.restore(); line(g, qc([x - 14, y + 2], [x, y - 3], [x + 14, y + 1]), 6, FC_FACE); },
  happy: (g, x, y) => line(g, qc([x - 15, y + 5], [x, y - 11], [x + 15, y + 5]), 7.5, FC_FACE),
  wink: (g, x, y) => line(g, qc([x - 14, y - 2], [x, y + 8], [x + 14, y - 2]), 7.5, FC_FACE),
  chev: (g, x, y, s) => line(g, [[x + 13 * s, y - 10], [x - 11 * s, y], [x + 13 * s, y + 10]], 7.5, FC_FACE),
};
const FACES = {
  neutral:   { eyes: ['dot', 'dot'],   brows: [[0, 0, 6], [0, 0, 6]],       mouth: 'small' },
  grin:      { eyes: ['dot', 'dot'],   brows: [[-4, -2, 9], [-4, -2, 9]],   mouth: 'grin' },
  beam:      { eyes: ['dash', 'dash'], brows: [[-6, -4, 9], [-6, -4, 9]],   mouth: 'grin' },
  smile:     { eyes: ['dot', 'dot'],   brows: [[-3, -1, 7], [-3, -1, 7]],   mouth: 'smile' },
  smugsmile: { eyes: ['happy', 'happy'], brows: [[-4, -2, 7], [-4, -2, 7]], mouth: 'smile' },
  smirk:     { eyes: ['smug', 'smug'], brows: [[3, -1, 4], [-6, -10, 8]],   mouth: 'smirk' },
  sly:       { eyes: ['smug', 'dot'],  brows: [[6, 0, 3], [-8, -12, 9]],    mouth: 'smirk' },
  bored:     { eyes: ['dash', 'dash'], brows: [[-2, 0, 7], [-2, 0, 7]],     mouth: 'flat' },
  sleepy:    { eyes: ['dash', 'dash'], brows: [[2, 4, 3], [2, 4, 3]],       mouth: 'tiny' },
  stern:     { eyes: ['half', 'half'], brows: [[8, -3, 2], [8, -3, 2]],     mouth: 'frown' },
  angry:     { eyes: ['half', 'half'], brows: [[12, -6, 0], [12, -6, 0]],   mouth: 'tinyfrown' },
  shock:     { eyes: ['ring', 'ring'], brows: [[-10, -8, 8], [-10, -8, 8]], mouth: 'o' },
  nervous:   { eyes: ['ring', 'ring'], brows: [[-12, 2, 4], [-12, 2, 4]],   mouth: 'squiggle', sweat: true },
  think:     { eyes: ['dot', 'dot'],   brows: [[-8, 0, 6], [4, -6, 6]],     mouth: 'tinyfrown' },
  laugh:     { eyes: ['chev', 'chev'], brows: [[-6, -4, 8], [-6, -4, 8]],   mouth: 'open' },
  wink:      { eyes: ['wink', 'dot'],  brows: [[0, -2, 7], [-6, -8, 9]],    mouth: 'grin' },
};
const RMOUTH = {
  small: (g, x, y) => line(g, [[x - 9, y + 2], [x + 9, y + 2]], 6.5, FC_FACE),
  tiny: (g, x, y) => line(g, [[x - 5, y + 4], [x + 6, y + 2]], 6, FC_FACE),
  flat: (g, x, y) => line(g, [[x - 14, y + 4], [x + 14, y + 3]], 6.5, FC_FACE),
  smile: (g, x, y) => line(g, qc([x - 30, y - 6], [x, y + 18], [x + 30, y - 6]), 7, FC_FACE),
  smirk: (g, x, y) => line(g, qc([x - 22, y + 6], [x + 4, y + 12], [x + 26, y - 6]), 7, FC_FACE),
  frown: (g, x, y) => line(g, qc([x - 30, y + 18], [x, y - 12], [x + 30, y + 18]), 7.5, FC_FACE),
  tinyfrown: (g, x, y) => { P(g, [...qc([x - 12, y + 8], [x, y - 2], [x + 12, y + 8]), ...qc([x + 12, y + 8], [x, y + 4], [x - 12, y + 8])]); fillLine(g, FC_FACE, 5, FC_FACE); },
  o: (g, x, y) => ell(g, x, y + 8, 11, 13, FC_FACE, 0),
  squiggle: (g, x, y) => { const p = []; for (let i = 0; i <= 10; i++) p.push([x - 10 + i * 2, y + 6 + 2.6 * Math.sin(i * 1.6)]); line(g, p, 4.5, FC_FACE); },
  grin: (g, x, y) => { const top = qc([x - 50, y - 8], [x, y + 4], [x + 50, y - 8], 18), bot = qc([x + 50, y - 8], [x, y + 60], [x - 50, y - 8], 18);
    P(g, [...top, ...bot]); fillLine(g, FC_FACE, 0);
    g.save(); P(g, [...top, ...bot]); g.clip(); g.fillStyle = '#ffffff'; for (let i = -3; i <= 3; i++) { const tx = x + i * 13; g.fillRect(tx - 5, y - 10, 10, 14); } g.restore();
    P(g, [...top, ...bot]); fillLine(g, null, 6, FC_FACE); },
  open: (g, x, y) => { const top = qc([x - 42, y - 6], [x, y + 2], [x + 42, y - 6], 18), bot = qc([x + 42, y - 6], [x, y + 80], [x - 42, y - 6], 18);
    P(g, [...top, ...bot]); fillLine(g, FC_FACE, 0); g.save(); P(g, [...top, ...bot]); g.clip(); g.fillStyle = '#fff'; for (let i = -2; i <= 2; i++) g.fillRect(x + i * 12 - 5, y - 10, 10, 13); ell(g, x + 4, y + 34, 18, 10, '#d8566a', 0); g.restore(); P(g, [...top, ...bot]); fillLine(g, null, 6, FC_FACE); },
};
const eyeAt = (g, ek, x, y, s, sx = 1, sy = 1) => { g.save(); g.translate(x, y); g.scale(sx, sy); EYES[ek](g, 0, 0, s); g.restore(); };
const browAt = (g, F, i, cx, ey, lx, s, sc = 1, col = FC_FACE) => {
  const [di, dout, arch] = F.brows[i], by = ey - 38 * sc, a = [cx + s * 12 * sc + lx, by + di * sc], b = [cx + s * 46 * sc + lx, by + dout * sc];
  line(g, qc(a, [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - arch * sc], b), 7.5 * sc, col);
};

// mode: 0 front, 1 three-quarter (facing right f=1), 2 profile (facing right f=1)
const drawFace = (g, cx, cy, expr, look, o, mode, f, moustacheCol) => {
  const F = FACES[expr] ?? FACES.neutral; const ey = cy - 10, lx = (look || 0) * 8;
  g.save(); g.translate(cx, cy - 8); g.scale(1.2, 1.2); g.translate(-cx, -(cy - 8));
  const blink = o.blink ? 0.6 : 0;
  const ekOf = (i) => (blink && !['dash', 'happy', 'chev', 'wink'].includes(F.eyes[i]) ? 'dash' : F.eyes[i]);
  let mx = cx + lx * 0.6, my = cy + 28, ms = 1;
  if (mode === 0) {
    [-1, 1].forEach((s, i) => { eyeAt(g, ekOf(i), cx + s * 27 + lx, ey, s); browAt(g, F, i, cx, ey, lx, s); });
  } else if (mode === 1) {
    // far eye (screen left) foreshortened, near eye (screen right) full
    eyeAt(g, ekOf(0), cx - 12 + lx, ey, -1, 0.78, 0.96); browAt(g, F, 0, cx - 16, ey, lx, 1, 0.84);
    eyeAt(g, ekOf(1), cx + 34 + lx, ey, 1, 1, 1); browAt(g, F, 1, cx + 8, ey, lx, 1, 1);
    mx = cx + f * 22 + lx * 0.6;
  } else {
    eyeAt(g, ekOf(1), cx + f * 56 + lx, ey, 1, 0.86, 1); browAt(g, F, 1, cx + f * 36, ey, lx, 1, 0.9);
    mx = cx + f * 66 + lx * 0.5; ms = 0.86;
  }
  if (F.sweat) { P(g, [[cx + 62, cy - 52], [cx + 54, cy - 36], [cx + 62, cy - 28], [cx + 70, cy - 36]]); fillLine(g, '#8fd0f5', 3.5, FC_FACE); }
  const mk = o.talk ? (o.talk > 0.5 ? 'o' : 'small') : F.mouth;
  g.save(); if (ms !== 1) { g.translate(mx, my); g.scale(ms, ms); g.translate(-mx, -my); } RMOUTH[mk](g, mx, my + (moustacheCol ? 4 : 0)); g.restore();
  if (moustacheCol) {
    g.save(); if (mode === 2) { g.translate(mx, my); g.scale(0.62, 1); g.translate(-f * 22, -my); }
    for (const s of [-1, 1]) {
      const ax = mx + (mode === 2 ? 0 : 0);
      P(g, [...qc([ax + s * 2, my - 12], [ax + s * 22, my - 18], [ax + s * 34, my - 2]), ...qc([ax + s * 34, my - 2], [ax + s * 38, my - 14], [ax + s * 30, my - 16]), [ax + s * 36, my - 12]]);
      fillLine(g, moustacheCol, 3, FC_FACE);
    }
    g.restore();
  }
  g.restore();
};

// ---------- hair per view ----------
const hairFront = (g, cx, cy, c) => {
  const pts = [...qc([cx - 99, cy - 10], [cx - 112, cy - 120], [cx - 10, cy - 116]), ...qc([cx - 10, cy - 116], [cx + 108, cy - 118], [cx + 99, cy - 20]), ...qc([cx + 99, cy - 20], [cx + 70, cy - 64], [cx + 20, cy - 66]), ...qc([cx + 20, cy - 66], [cx - 40, cy - 48], [cx - 58, cy - 74]), ...qc([cx - 58, cy - 74], [cx - 80, cy - 40], [cx - 99, cy - 10])];
  softShade(g, pts, cx, cy - 70, 100, c, mulc(c, 0.7)); P(g, pts); fillLine(g, null); line(g, qc([cx - 30, cy - 100], [cx + 20, cy - 108], [cx + 60, cy - 90]), 4, mulc(c, 1.5));
};
const hair34 = (g, cx, cy, c) => {
  const pts = [...qc([cx - 101, cy - 6], [cx - 112, cy - 122], [cx - 26, cy - 118]), ...qc([cx - 26, cy - 118], [cx + 92, cy - 112], [cx + 90, cy - 48]), ...qc([cx + 90, cy - 48], [cx + 50, cy - 74], [cx + 14, cy - 72]), ...qc([cx + 14, cy - 72], [cx - 36, cy - 52], [cx - 60, cy - 78]), ...qc([cx - 60, cy - 78], [cx - 86, cy - 44], [cx - 101, cy - 6])];
  softShade(g, pts, cx - 16, cy - 74, 100, c, mulc(c, 0.7)); P(g, pts); fillLine(g, null); line(g, qc([cx - 44, cy - 102], [cx + 4, cy - 110], [cx + 44, cy - 94]), 4, mulc(c, 1.5));
};
const hairProfile = (g, cx, cy, c) => {
  const pts = [[cx + 42, cy - 86], ...qc([cx + 42, cy - 86], [cx + 16, cy - 118], [cx - 30, cy - 112]), ...qc([cx - 30, cy - 112], [cx - 112, cy - 104], [cx - 102, cy - 10]), ...qc([cx - 102, cy - 10], [cx - 98, cy + 52], [cx - 56, cy + 60]), ...qc([cx - 56, cy + 60], [cx - 48, cy + 20], [cx - 26, cy + 2]), ...qc([cx - 26, cy + 2], [cx - 16, cy - 40], [cx + 16, cy - 60]), ...qc([cx + 16, cy - 60], [cx + 34, cy - 68], [cx + 42, cy - 86])];
  softShade(g, pts, cx - 20, cy - 50, 110, c, mulc(c, 0.7)); P(g, pts); fillLine(g, null); line(g, qc([cx - 20, cy - 100], [cx - 50, cy - 90], [cx - 72, cy - 64]), 4, mulc(c, 1.5));
};
const hairBack = (g, cx, cy, c) => {
  const pts = sup(cx, cy - 12, 99, 92, 2.05, 2.25, 80);
  softShade(g, pts, cx - 20, cy - 56, 100, c, mulc(c, 0.72)); P(g, pts); fillLine(g, null);
  line(g, qc([cx - 44, cy - 88], [cx - 4, cy - 98], [cx + 40, cy - 88]), 4, mulc(c, 1.45));
};
const drawHair = (g, view, cx, cy, cfg) => {
  const c = cfg.hair ?? '#3a2a22', hs = cfg.hairStyle || 'hair';
  if (hs === 'pigtails') {
    if (view === 0) for (const s of [-1, 1]) { ell(g, cx + s * 118, cy + 6, 30, 46, c, LW, s * -0.4); ell(g, cx + s * 96, cy - 30, 9, 9, '#e2453c', 3); }
    else if (view === 1) { ell(g, cx - 108, cy + 8, 29, 44, c, LW, 0.3); ell(g, cx - 94, cy - 26, 8, 8, '#e2453c', 3); }
    else if (view === 2) { ell(g, cx - 110, cy + 10, 28, 44, c, LW, -0.35); ell(g, cx - 84, cy - 22, 8, 8, '#e2453c', 3); }
    else if (view === 3) { ell(g, cx - 104, cy + 12, 29, 44, c, LW, 0.35); }
    else { for (const s of [-1, 1]) { ell(g, cx + s * 108, cy + 14, 30, 46, c, LW, s * -0.35); ell(g, cx + s * 92, cy - 16, 9, 9, '#e2453c', 3); } }
  }
  if (hs === 'bald') {
    if (view === 2) ell(g, cx - 90, cy + 6, 14, 24, c, 4);
    else for (const s of [-1, 1]) ell(g, cx + s * 95, cy + 2, 18, 28, c, 3.5);
    return;
  }
  if (hs === 'curly' || hs === 'spiky' || hs === 'long' || hs === 'bun') {
    // not used by multi-view proof cast; fall back to the standard cap so the silhouette stays consistent
  }
  if (view === 0) hairFront(g, cx, cy, c);
  else if (view === 1) hair34(g, cx, cy, c);
  else if (view === 2) hairProfile(g, cx, cy, c);
  else if (view === 3) hairBack(g, cx - 8, cy, c);
  else hairBack(g, cx, cy, c);
};

// ---------- straw hat (Pak Darma) per view ----------
const strawHat = (g, view, cx, cy) => {
  const c = '#e9c86f', ox = (view >= 1 && view <= 3) ? -8 : 0;
  const rxB = [172, 166, 148, 166, 172][view];
  const dy = 30; // same fit as the locked rick.js straw hat (brim above eye level)
  const br = sup(cx + ox, cy - 40 - dy, rxB, 30, 2, 2);
  softShade(g, br, cx + ox, cy - 40 - dy, 170, c, mulc(c, [0.8, 0.72, 0.6]));
  clip(g, br, () => { for (let i = -10; i <= 10; i++) line(g, [[cx + ox + i * 18, cy - 70 - dy], [cx + ox + i * 22, cy - 10 - dy]], 1.6, '#c99b42'); });
  P(g, br); fillLine(g, null);
  const crx = [82, 76, 66, 76, 80][view];
  const cr = [[cx + ox - crx, cy - 46 - dy], ...qc([cx + ox - crx, cy - 46 - dy], [cx + ox - crx - 2, cy - 132 - dy], [cx + ox, cy - 130 - dy]), ...qc([cx + ox, cy - 130 - dy], [cx + ox + crx + 2, cy - 132 - dy], [cx + ox + crx, cy - 46 - dy])];
  softShade(g, cr, cx + ox, cy - 90 - dy, 90, c, mulc(c, [0.8, 0.72, 0.6]));
  clip(g, cr, () => { g.fillStyle = '#c0392b'; g.fillRect(cx + ox - 100, cy - 78 - dy, 200, 22); });
  P(g, cr); fillLine(g, null);
};

// ---------- outfits painted on the pill body ----------
const paintOutfit = (g, b, o, view, f) => {
  const outfit = o.outfit ?? 'tee';
  const base = o.top ?? '#4f7fb8';
  const pants = o.pants ?? '#3b3f52';
  g.fillStyle = base; g.fillRect(b.x0 - 24, b.y0 - 24, b.w + 48, b.h + 48);
  const bottomBlock = (h = 46) => { g.fillStyle = pants; g.fillRect(b.x0 - 24, b.y1 - h, b.w + 48, h + 30); line(g, [[b.x0 - 24, b.y1 - h], [b.x1 + 24, b.y1 - h]], 3); };
  const bw = b.BW * b.W;
  if (outfit === 'school') {
    bottomBlock(46);
    if (view === 0) {
      for (const s of [-1, 1]) { P(g, [[b.cx, b.y0 + 4], [b.cx + s * 34, b.y0 - 6], [b.cx + s * 24, b.y0 + 22]]); fillLine(g, '#ffffff', 2.5); }
      if (o.tie) { P(g, [[b.cx - 7, b.y0 + 8], [b.cx + 7, b.y0 + 8], [b.cx + 11, b.y0 + 70], [b.cx, b.y0 + 84], [b.cx - 11, b.y0 + 70]]); fillLine(g, o.tie, 3); }
    } else if (view === 1) {
      const ox = f * 24;
      P(g, [[b.cx + ox, b.y0 + 4], [b.cx + ox + 30, b.y0 - 4], [b.cx + ox + 22, b.y0 + 22]]); fillLine(g, '#ffffff', 2.5);
      if (o.tie) { P(g, [[b.cx + ox - 7, b.y0 + 8], [b.cx + ox + 7, b.y0 + 8], [b.cx + ox + 10, b.y0 + 68], [b.cx + ox, b.y0 + 82], [b.cx + ox - 10, b.y0 + 68]]); fillLine(g, o.tie, 3); }
    } else if (view === 2) {
      const ox = f * (bw * 0.62);
      line(g, qc([b.cx + f * bw * 0.1, b.y0 - 2], [b.cx + f * bw * 0.5, b.y0 + 14], [b.cx + f * bw * 0.3, b.y0 + 46]), 3);
      if (o.tie) { P(g, [[b.cx + ox - 6, b.y0 + 10], [b.cx + ox + 4, b.y0 + 10], [b.cx + ox + 3, b.y0 + 62], [b.cx + ox - 3, b.y0 + 76], [b.cx + ox - 9, b.y0 + 60]]); fillLine(g, o.tie, 3); }
    } else if (view === 3) {
      line(g, qc([b.cx - 26, b.y0 - 2], [b.cx, b.y0 + 14], [b.cx + 30, b.y0 - 2]), 3);
    } else {
      line(g, qc([b.cx - 34, b.y0 - 2], [b.cx, b.y0 + 18], [b.cx + 34, b.y0 - 2]), 3);
      line(g, [[b.cx, b.y0 + 16], [b.cx, b.y0 + 46]], 2.5);
    }
  } else if (outfit === 'overalls') {
    const sl = base, den = pants;
    const bibT = b.y0 + 62, bibB = b.y0 + 116;
    const poly = (x0) => [[b.cx - 46 + x0, bibT], [b.cx + 46 + x0, bibT], [b.cx + 50 + x0, bibB], [b.x1 + 24, b.y0 + 120], [b.x1 + 24, b.y1 + 24], [b.x0 - 24, b.y1 + 24], [b.x0 - 24, b.y0 + 120], [b.cx - 50 + x0, bibB]];
    if (view === 0 || view === 1) {
      const ox = view === 1 ? f * 16 : 0;
      P(g, poly(ox)); fillLine(g, den, 3);
      for (const s of [-1, 1]) { line(g, [[b.cx + s * 40 + ox, b.y0 + 64], [b.cx + s * 50 + ox * 0.4, b.y0 - 2]], 14, LINE); line(g, [[b.cx + s * 40 + ox, b.y0 + 64], [b.cx + s * 50 + ox * 0.4, b.y0 - 2]], 9, den); ell(g, b.cx + s * 38 + ox, b.y0 + 70, 6, 6, '#e5c158', 2.5); }
      P(g, [[b.cx - 24 + ox, b.y0 + 80], [b.cx + 24 + ox, b.y0 + 80], [b.cx + 24 + ox, b.y0 + 110], [b.cx - 24 + ox, b.y0 + 110]]); fillLine(g, mulc(den, 0.92), 2.5);
    } else if (view === 2) {
      P(g, [[b.cx + f * bw * 0.12, bibT], [b.cx + f * (bw + 20), bibT], [b.cx + f * (bw + 20), b.y1 + 24], [b.x0 - 24, b.y1 + 24], [b.x0 - 24, b.y0 + 120], [b.cx + f * bw * 0.12, bibB]]); fillLine(g, den, 3);
      line(g, [[b.cx + f * bw * 0.5, b.y0 + 64], [b.cx + f * bw * 0.26, b.y0 - 2]], 14, LINE); line(g, [[b.cx + f * bw * 0.5, b.y0 + 64], [b.cx + f * bw * 0.26, b.y0 - 2]], 9, den);
      ell(g, b.cx + f * bw * 0.52, b.y0 + 72, 5, 5, '#e5c158', 2.5);
    } else {
      P(g, [[b.x0 - 24, b.y0 + 118], [b.x1 + 24, b.y0 + 118], [b.x1 + 24, b.y1 + 24], [b.x0 - 24, b.y1 + 24]]); fillLine(g, den, 3);
      for (const s of [-1, 1]) { line(g, [[b.cx + s * 44, b.y0 + 118], [b.cx - s * 40, b.y0 - 2]], 14, LINE); line(g, [[b.cx + s * 44, b.y0 + 118], [b.cx - s * 40, b.y0 - 2]], 9, den); }
    }
  } else if (outfit === 'tee') {
    bottomBlock(46);
    if (view === 0) line(g, qc([b.cx - 26, b.y0 - 4], [b.cx, b.y0 + 20], [b.cx + 26, b.y0 - 4]), 3);
    else if (view === 1) line(g, qc([b.cx - 4, b.y0 - 4], [b.cx + 22, b.y0 + 12], [b.cx + 34, b.y0 - 2]), 3);
    else if (view === 2) line(g, qc([b.cx + f * bw * 0.1, b.y0 - 2], [b.cx + f * bw * 0.55, b.y0 + 12], [b.cx + f * bw * 0.34, b.y0 + 32]), 3);
    else line(g, qc([b.cx - 26, b.y0 - 2], [b.cx, b.y0 + 12], [b.cx + 26, b.y0 - 2]), 3);
  } else {
    bottomBlock(46);
  }
};

// ---------- one view of the character (rick units, origin = between the feet, up = -y) ----------
function drawView(g, view, cfg, o, ctx) {
  const kid = !!cfg.kid, BW = kid ? 62 : 66, BH = kid ? 170 : 225, LL = kid ? 175 : 255;
  const bodyBot = -LL, bodyTop = bodyBot - BH;
  const W = [1, 0.86, 0.64, 0.86, 1][view];
  const f = (view === 1 || view === 2 || view === 3) ? 1 : 0;
  const bobY = -(o.bob || 0);
  const bTop = bodyTop + bobY, bBot = bodyBot + bobY;
  const hcy = bodyTop - 62 + bobY, hcx = o.headDx || 0;
  const bw = BW * W;
  const gait = o.gait;
  // legs from hip to the planted foot; never rotated by body lean
  const hipSpread = [1, 0.62, 0.32, 0.62, 1][view];
  const restX = [26, 16, 5, 16, 26][view];
  const legOrder = ctx.nearIdx === 0 ? [1, 0] : [0, 1];
  const backV = view >= 3; // back views: the character's right leg (legA) is on screen right
  for (const i of legOrder) {
    const s = backV ? (i === 0 ? 1 : -1) : (i === 0 ? -1 : 1);
    const ft = gait ? (i === 0 ? gait.L : gait.R) : null;
    const dx = ft ? ft.dx : s * restX;
    const lift = ft ? (ft.lift || 0) : 0;
    const hip = [s * 24 * hipSpread, bBot - 10];
    const foot = [dx, -9.5 - lift];
    const knee = [(hip[0] + foot[0]) / 2 + f * (3 + lift * 0.10), (hip[1] + foot[1]) / 2 + 2];
    limbStroke(g, qc(hip, knee, foot, 12), 11.5, 10.6, FC);
    ell(g, foot[0] + (f ? f * 7 : s * 7), foot[1] + 1, 19, 9.5, FC, 0);
  }
  g.save();
  if (o.lean && f) { g.translate(0, bBot); g.rotate(o.lean * D2R); g.translate(0, -bBot); }
  const b = { cx: 0, x0: -BW, x1: BW, y0: bTop, y1: bBot, w: 2 * BW, h: BH, BW, W };
  const shY = bTop + 52;
  const swing = o.swing || [0, 0];
  const defHand = (side) => {
    if (view === 0 || view === 4) return [side * (bw + 12), bTop + 190];
    if (view === 1 || view === 3) { if (side === f) return [f * (bw * 0.62 + 46), bTop + 188]; return [-f * (bw * 0.34), bTop + 184]; }
    if (side === f) return [f * (bw * 0.25 + 14), bTop + 190];
    return [-f * (bw * 0.10), bTop + 180];
  };
  const handFor = (side) => {
    const ex = side > 0 ? o.handR : o.handL;
    if (ex) return ex;
    const h = defHand(side);
    const sw = side > 0 ? swing[1] : swing[0];
    if (view === 1 || view === 2 || view === 3) h[0] += f * sw; else h[1] += sw * 0.3;
    return h;
  };
  const shoulderFor = (side) => {
    if (view === 0 || view === 4) return [side * (bw - 8), shY];
    if (view === 1 || view === 3) return [side === f ? f * (bw * 0.42) : -f * (bw * 0.18), shY];
    return [side === f ? f * (bw * 0.10) : -f * (bw * 0.04), shY + 2];
  };
  const drawArm = (side) => {
    const sh = shoulderFor(side), hand = handFor(side);
    const len = Math.hypot(hand[0] - sh[0], hand[1] - sh[1]);
    const bnd = Math.max(5, Math.min(22, len * 0.12));
    const ctrl = [(sh[0] + hand[0]) / 2, (sh[1] + hand[1]) / 2 + bnd];
    const w = (view === 1 || view === 2 || view === 3) && side !== f ? 10.2 : 11.5;
    limbStroke(g, qc(sh, ctrl, [hand[0], hand[1]], 10), w, w * 0.9, FC);
    ell(g, hand[0], hand[1], 10.5, 10.5, FC, 0);
  };
  const rInFront = (view === 1 || view === 2 || view === 3) || !!o.handR;
  if (!rInFront) drawArm(1);
  drawArm(-1);
  const bcy = (bTop + bBot) / 2;
  const pill = sup(0, bcy, bw, BH / 2, 2.2, 2.5).map(([x, y]) => [x * (1 + 0.13 * (y - bcy) / (BH / 2)), y]);
  g.save(); P(g, pill); g.clip();
  paintOutfit(g, b, cfg, view, f);
  const shg = g.createLinearGradient(-bw, 0, bw, 0);
  shg.addColorStop(0, 'rgba(255,255,255,0.10)'); shg.addColorStop(0.55, 'rgba(0,0,0,0)'); shg.addColorStop(1, 'rgba(30,15,40,0.22)');
  g.fillStyle = shg; g.fillRect(-bw - 10, bTop - 10, 2 * bw + 20, BH + 20);
  g.restore();
  inkRing(g, pill, 11, 0.35, Math.PI * 0.5, FC);
  if (rInFront) drawArm(1);
  // head
  g.save();
  if (o.headTilt) { g.translate(hcx, hcy + 90); g.rotate(o.headTilt * D2R); g.translate(-hcx, -(hcy + 90)); }
  const hp = sup(hcx, hcy, 102, 95, 2.05, 2.25, 80);
  softShade(g, hp, hcx, hcy, 100, HEAD, HEAD_SH); inkRing(g, hp, 12, 0.35, Math.PI * 0.5, FC);
  if (view <= 2) drawFace(g, hcx, hcy, o.expr || 'neutral', o.look || 0, o, view, f, cfg.moustache);
  drawHair(g, view, hcx, hcy, cfg);
  if (view === 2) ell(g, hcx - 86, hcy + 8, 15, 21, '#f3e3cf', 5);
  else if (view === 1) ell(g, hcx - 92, hcy + 8, 12, 17, '#f3e3cf', 5);
  if (cfg.hat === 'straw') strawHat(g, view, hcx, hcy);
  g.restore();
  g.restore();
}

// ---------- blended multi-view entry point ----------
const tmp = [null, null, null, null, null];
const tmpFor = (i) => { if (!tmp[i]) { const c = document.createElement('canvas'); c.width = 1200; c.height = 2000; tmp[i] = c; } return tmp[i]; };
export const normDelta = (d) => { let x = ((d + 180) % 360 + 360) % 360 - 180; if (x === -180) x = 180; return x; };
export const viewName = (delta) => { const d = Math.abs(normDelta(delta)); return VIEW_NAMES[Math.min(4, Math.round(d / 45))]; };
export function drawCharView(g, who, delta, o = {}) {
  const cfg = CAST[who]; if (!cfg) return;
  const d = normDelta(delta || 0), ad = Math.abs(d), sgn = d < 0 ? -1 : 1;
  // clean view near each 45° heading; crossfade only in a narrow ±5° window at the mid-angles
  const x = ad / 45, iv = Math.min(4, Math.round(x)), B = 5 / 45, cl = (v) => (v < 0 ? 0 : v > 1 ? 1 : v);
  let i0 = iv, i1 = iv, t = 0;
  if (x < iv) { if (iv > 0 && x > iv - 0.5 - B) { i0 = iv - 1; i1 = iv; t = cl((x - (iv - 0.5 - B)) / (2 * B)); } }
  else if (x > iv) { if (iv < 4 && x < iv + 0.5 + B) { i0 = iv; i1 = iv + 1; t = cl((x - (iv + 0.5 - B)) / (2 * B)); } }
  const ctx = { sgn, delta: d, nearIdx: sgn > 0 ? 1 : 0 };
  const render = (view) => {
    const c = tmpFor(view), tg = c.getContext('2d');
    tg.setTransform(1, 0, 0, 1, 0, 0); tg.clearRect(0, 0, 1200, 2000);
    tg.save(); tg.translate(600, ORIGIN_Y * 2); tg.scale(SCALE * sgn * 2, SCALE * 2);
    drawView(tg, view, cfg, o, ctx); tg.restore();
    return c;
  };
  if (i1 === i0) { g.drawImage(render(i0), 0, 0, 600, 1000); return; }
  const tt = t * t * (3 - 2 * t);
  g.drawImage(render(i0), 0, 0, 600, 1000);
  g.save(); g.globalAlpha *= tt; g.drawImage(render(i1), 0, 0, 600, 1000); g.restore();
}
