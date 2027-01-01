// FIKSI Beat 1 (kantor pengiriman, ruang rapat) -> Beat 2 (halaman rumah di kampung) proof shot plan.
// Story, characters, lines and props come from script/SCRIPT.md (sha256 c5c31e93…afbec4). Nothing is rewritten or added.
// Shot plan timed at 30 fps. Proof length 16.5 s (495 frames).
import { M, clamp, lerp, lerp3, ramp, idle, blinkAt, q } from './motion.js';
const smooth = M.smooth;
import { drawChar, fxRing, fxStar, fxSweat, fxLaugh } from './cast.js';

export const FPS = 30, TOTAL = 495;
export const SHOTS = [
  { id: 'chart', a: 0, b: 104, light: 'office' },     // screen readable: Agen Sukamaju / AGN-SKM-02 / 380 paket vs batas sewa 750 paket
  { id: 'laugh', a: 105, b: 214, light: 'office' },   // rekan tertawa; Dontol tersenyum lalu senyumnya hilang, mengambil pulpen dan memutarnya
  { id: 'point', a: 215, b: 319, light: 'office' },   // Raka menunjuk grafik dengan pulpen, layar terbaca, kembali ke Raka
  { id: 'knock', a: 320, b: 409, light: 'office' },   // Bu Sari mengetuk meja; tawa berhenti; semua menoleh ke Bu Sari lalu ke Dontol
  { id: 'kampung', a: 410, b: 494, light: 'kampung' }, // flashback: Dontol kecil menghitung karung, Pak Darma menepuk karung terakhir
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];

// ---------- lights ----------
export const LIGHTS = {
  office: { az: 62, el: 34, sky: '#f2f5fc', ground: '#c8b79c', hemi: 1.32, sun: '#fff0d0', sunI: 2.45, fill: 0.55, fillCol: '#dfe8ff', fog: '#ecdfc9', fogNear: 30, fogFar: 130,
    skyTop: '#5aa0e0', skyHor: '#ffe6c0', sat: 1.12, gain: '#ffffff', vig: 0.16, shadowExt: 10, sunSize: 0 },
  kampung: { az: 26, el: 13, sky: '#ffe2bd', ground: '#b08a62', hemi: 1.12, sun: '#ffb873', sunI: 2.85, fill: 0.34, fillCol: '#d8e4ff', fog: '#f6c48e', fogNear: 40, fogFar: 560,
    skyTop: '#4f8fe0', skyHor: '#ffd79a', sunDisc: '#fff3c4', sunSize: 0.004, sat: 1.14, gain: '#fff3e2', vig: 0.2, shadowExt: 14 },
};
export const lightFor = (S, f) => {
  const L = { ...LIGHTS[(S.id === 'kampung' && f < 417) ? 'office' : S.light] };
  if (S.id === 'chart') L.shadowExt = lerp(5, 12, smooth(ramp(f, 0, 40)));
  return L;
};

// ---------- cameras: one continuous flight, never parks, roll drifts ----------
const CAMS = {
  chart: [
    { f: 0, pos: [0.16, 1.74, -1.65], look: [0.02, 1.85, -5.94], fov: 76 },
    { f: 8, pos: [-1.55, 1.86, -1.60], look: [0.02, 1.85, -5.94], fov: 75 },
    { f: 14, pos: [-1.62, 1.92, -0.55], look: [-1.10, 1.62, -5.20], fov: 72 },
    { f: 20, pos: [-1.42, 1.92, 0.75], look: [-0.55, 1.45, -4.30], fov: 72 },
    { f: 26, pos: [-0.85, 1.94, 2.35], look: [0.10, 1.38, -3.60], fov: 70 },
    { f: 38, pos: [1.30, 2.02, 5.35], look: [0.55, 1.30, -3.35], fov: 70 },
    { f: 104, pos: [1.24, 1.96, 5.12], look: [0.58, 1.28, -3.20], fov: 69, roll: 1.8 },
  ],
  laugh: [
    { f: 105, pos: [0.95, 1.70, 3.55], look: [1.35, 1.35, -0.70], fov: 46 },
    { f: 150, pos: [0.48, 1.62, 3.15], look: [1.95, 1.46, 0.00], fov: 36, roll: -2.2 },
    { f: 214, pos: [0.29, 1.57, 2.90], look: [2.06, 1.44, 0.00], fov: 32 },
  ],
  point: [
    { f: 215, pos: [0.20, 1.76, 2.80], look: [1.00, 1.40, -1.00], fov: 46 },
    { f: 252, pos: [-1.35, 1.82, 1.62], look: [-2.00, 1.52, -3.25], fov: 38, roll: 2.2 },
    { f: 282, pos: [-1.50, 1.86, 0.90], look: [-2.00, 1.52, -3.25], fov: 40 },
    { f: 305, pos: [-1.55, 1.90, 0.20], look: [-0.15, 1.80, -5.90], fov: 52 },
    { f: 319, pos: [-1.40, 1.84, 1.10], look: [-1.60, 1.55, -3.90], fov: 46 },
  ],
  knock: [
    { f: 320, pos: [-1.40, 1.84, 1.10], look: [-1.60, 1.55, -3.90], fov: 46 },
    { f: 330, pos: [-1.10, 1.70, 2.35], look: [-2.12, 1.40, 0.00], fov: 38 },
    { f: 360, pos: [-1.05, 1.60, 2.25], look: [-2.16, 1.40, 0.00], fov: 34, roll: 2.6 },
    { f: 409, pos: [0.95, 1.70, 3.15], look: [2.15, 1.46, 0.00], fov: 34 },
  ],
  kampung: [
    { f: 410, pos: [59.05, 1.02, 0.35], look: [59.45, 0.92, -3.35], fov: 40 },
    { f: 434, pos: [58.90, 1.55, 3.30], look: [60.10, 1.28, -4.40], fov: 48 },
    { f: 494, pos: [59.50, 2.05, 7.35], look: [60.25, 1.80, -5.40], fov: 56, roll: 2.4 },
  ],
};
const OFFICE_OUT = [
  { f: 409, pos: [0.95, 1.70, 3.15], look: [2.15, 1.46, 0.00], fov: 34 },
  { f: 417, pos: [1.15, 1.76, 3.45], look: [1.65, 1.42, -1.30], fov: 38, roll: 2 },
];
const KICKS = [{ f: 331, a: 0.035 }, { f: 341, a: 0.03 }, { f: 351, a: 0.025 }, { f: 462, a: 0.03 }];
const interp = (K, f) => {
  if (f <= K[0].f) return { ...K[0] };
  if (f >= K[K.length - 1].f) return { ...K[K.length - 1] };
  for (let i = 0; i < K.length - 1; i++) if (f >= K[i].f && f <= K[i + 1].f) {
    const a = K[i], b = K[i + 1], t = M.smooth((f - a.f) / (b.f - a.f));
    return { pos: lerp3(a.pos, b.pos, t), look: lerp3(a.look, b.look, t), fov: lerp(a.fov, b.fov, t), roll: lerp(a.roll || 0, b.roll || 0, t) };
  }
  return { ...K[K.length - 1] };
};
export const camAt = (f) => {
  const S = shotAt(f);
  let c;
  if (f >= 418) c = interp(CAMS.kampung, f);
  else if (f >= 408) c = interp(OFFICE_OUT, f);
  else c = interp(CAMS[S.id], f);
  // handheld micro noise + gentle roll drift (never locked off)
  c.pos = [c.pos[0] + 0.006 * Math.sin(f * 0.31), c.pos[1] + 0.005 * Math.sin(f * 0.23 + 1), c.pos[2]];
  c.roll = (c.roll || 0) + 0.9 * Math.sin(f * 0.045) + 0.35 * Math.sin(f * 0.13 + 2);
  for (const k of KICKS) { const d = f - k.f; if (d >= 0 && d < 7) { const s = (d % 2 ? -1 : 1) * k.a * (1 - d / 7); c.look = [c.look[0], c.look[1] + s * 3, c.look[2] + s * 2]; c.roll += s * 18; } }
  return c;
};

// ---------- lens ----------
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
const RAKA_FACE = [-2.00, 1.58, -3.25], DONTOL_FACE = [2.20, 1.46, 0.0], SARI_FACE = [-2.20, 1.44, 0.0], SCREEN = [0.0, 1.70, -5.90];
const SACKS = [59.05, 0.66, -3.35];
export const dofAt = (f) => {
  const S = shotAt(f), C = camAt(f);
  if (f >= 418) { const k = smooth(ramp(f, 430, 462)); return { focus: lerp(dist(C.pos, SACKS), dist(C.pos, [60.0, 1.35, -5.6]), k), cinf: lerp(1.3, 1.8, k), near: 1 }; }
  switch (S.id) {
    case 'chart': { const k = smooth(ramp(f, 8, 40)); return { focus: lerp(dist(C.pos, SCREEN), dist(C.pos, RAKA_FACE), k), cinf: lerp(2.6, 2.0, k) }; }
    case 'laugh': return { focus: dist(C.pos, DONTOL_FACE), cinf: 2.2 };
    case 'point': { const k = smooth(ramp(f, 286, 318)); return { focus: lerp(dist(C.pos, RAKA_FACE), dist(C.pos, SCREEN), k), cinf: lerp(1.8, 2.4, k) }; }
    case 'knock': return { focus: dist(C.pos, f < 372 ? SARI_FACE : DONTOL_FACE), cinf: 2.2 };
  }
  return { focus: 8, cinf: 0 };
};

// ---------- world state ----------
export const worldAt = (f) => {
  // foreground wipe (cabinet door edge passes the lens) hides the office -> kampung camera jump at f 417
  const wipe = (f >= 406 && f <= 428) ? clamp((f - 406) / 22) : -1;
  return { f, wipe, glow: f >= 30 && f <= 104 ? 0.55 + 0.45 * Math.sin((f - 30) * 0.22) : f >= 280 && f <= 319 ? 0.8 : 0 };
};

// ---------- actors (2D cards) ----------
const A = (who, o, pos, extra = {}) => ({ key: who + JSON.stringify(o), draw: (g) => drawChar(g, who, o), x: pos[0], y: pos[1], z: pos[2], ...extra });
const POS = {
  raka: [-2.00, 0, -3.25], sari: [-2.20, 0.56, 0.0], dontol: [2.20, 0.56, 0.0],
  coA: [-0.80, 0.56, -1.38], coB: [-0.05, 0.56, -1.38], coC: [0.70, 0.56, -1.38], coD: [1.45, 0.56, -1.38],
};
const talkAt = (f, a0, a1) => (f >= a0 && f <= a1) ? (Math.sin(f * 1.15) > 0.1 ? 0.9 : 0.25) : 0; // mouth flap on quoted lines
export const actorsAt = (f) => {
  const S = shotAt(f), out = [];
  if (f >= 418) {
    // ---- kampung: Beat 2 opening (halaman rumah, sore; karung padi berjejer) ----
    const w = smooth(ramp(f, 420, 456)), w2 = smooth(ramp(f, 468, 490));
    const kidX = 57.9 + 1.3 * w + 1.25 * w2;
    const step = f >= 420 && f <= 456 ? q(((f - 420) / 10) % 1) : 0;
    const stop = f > 452 && f < 469;
    const shake = stop ? 7 * Math.sin((f - 452) * 0.55) : 0;
    out.push(A('dontolkecil', { expr: stop ? 'think' : 'neutral', look: 0.35, R: stop ? 'chin' : 'point', L: 'hang', walk: (step > 0.15) ? step : 0, headTilt: q(shake, 1), blink: blinkAt(f, 5) }, [kidX, 0, -2.78], { order: 3 }));
    const pat = f >= 462 ? 1 : 0;
    out.push(A('pakdarma', { expr: pat ? 'smile' : 'neutral', look: 0.25, R: pat ? 'hold' : 'hang', L: 'hip', headTilt: pat ? q(4 + 3 * Math.sin((f - 462) * 0.4), 1) : 0, blink: blinkAt(f, 7) }, [62.85, 0, -3.05], { order: 3 }));
    const kl = smooth(ramp(f, 438, 470));
    out.push(A('kidA', { expr: kl > 0.5 ? 'laugh' : 'smile', look: -0.2, R: kl > 0.5 ? 'point' : 'hang', L: 'hang', headTilt: q(3 * Math.sin(f * 0.21), 1), blink: blinkAt(f, 11) }, [58.50, 0, 1.72], { order: 4 }));
    out.push(A('kidB', { expr: 'smile', look: 0.2, R: 'hip', L: 'hang', headTilt: q(-3 * Math.sin(f * 0.19 + 1), 1), blink: blinkAt(f, 13) }, [60.65, 0, 1.66], { order: 4 }));
    if (f >= 440 && f <= 474) out.push({ key: 'ha' + Math.floor((f - 440) / 4), draw: (g) => fxLaugh(g, ((f - 440) % 16) / 16), x: 59.4, y: 1.72, z: -2.4, s: 0.55, blob: false, shadow: false, order: 6 });
    return out;
  }
  // ---- office (Beat 1) ----
  const laugh = (f >= 110 && f <= 165);
  const quiet = f >= 322;
  const rakaTalk = talkAt(f, 24, 102) || talkAt(f, 236, 312);
  const sariTalk = talkAt(f, 340, 388);
  out.push(A('raka', {
    expr: quiet ? 'nervous' : (laugh ? 'smirk' : 'smirk'), look: quiet ? -0.5 : (f >= 215 ? 0.5 : 0.15),
    L: 'hold', propL: 'clipboard', R: (S.id === 'point' || S.id === 'chart') ? 'point' : 'hang', penR: true, penCol: '#e0a020',
    penAng: quiet ? 1.3 : (S.id === 'point' ? 0.05 + 0.08 * Math.sin(f * 0.5) : 0.95), talk: rakaTalk, blink: blinkAt(f, 3),
    headTilt: quiet ? 3 : (laugh ? q(3 * Math.sin(f * 0.3), 1) : 0),
  }, POS.raka, { order: 3 }));

  // coworkers around the table: laugh, then go quiet and turn
  const co = [['coA', 0], ['coB', 1], ['coC', 2], ['coD', 3]];
  co.forEach(([who, i], k) => {
    const bob = laugh ? q(-0.06 * Math.abs(Math.sin((f + i * 7) * 0.42)), 3) : 0;
    out.push(A(who, {
      pose: 'sit', expr: quiet ? 'nervous' : (laugh ? 'laugh' : (f >= 215 ? 'neutral' : 'smile')),
      look: quiet ? -0.7 : (f >= 215 ? 0.6 : 0.15), L: quiet ? 'hang' : (i % 2 ? 'hip' : 'hang'), R: 'hang',
      headTilt: q((laugh ? 5 : 2) * Math.sin((f + i * 9) * 0.23), 1), blink: blinkAt(f, 20 + i),
    }, POS[who], { y: POS[who][1] + bob, order: 3 }));
    if (laugh && (f % 20) === (i * 5)) out.push({ key: 'ha' + who + Math.floor(f / 20), draw: (g) => fxLaugh(g, ((f % 20) / 20)), x: POS[who][0] + 0.25, y: POS[who][1] + 1.05, z: POS[who][2] + 0.05, s: 0.42, blob: false, shadow: false, order: 6 });
  });

  // Bu Sari: taps the table with her pen (knock), room goes quiet, all turn to her then to Dontol
  {
    const tapping = f >= 326 && f <= 356;
    const kt = tapping ? Math.abs(Math.sin((f - 326) * 0.55)) : 0;
    out.push(A('busari', {
      pose: 'sit', expr: f < 320 ? 'stern' : (f < 390 ? 'stern' : 'smirk'), look: f >= 356 ? 0.9 : -0.2,
      L: 'hold', R: tapping ? 'hold' : 'hip', penR: true, penCol: '#7a2e3a', penAng: tapping ? 1.42 + 0.1 * kt : 0.9,
      talk: sariTalk, blink: blinkAt(f, 9), headTilt: tapping ? q(2 * kt, 1) : 0,
    }, [POS.sari[0], POS.sari[1] + (tapping ? 0.012 * kt : 0), POS.sari[2]], { order: 3 }));
    if (tapping) out.push({ key: 'ring' + Math.floor((f - 326) / 3), draw: (g) => fxRing(g, ((f - 326) % 15) / 15), x: -1.66, y: 0.82, z: 0.18, s: 0.5, blob: false, shadow: false, order: 5 });
  }

  // Dontol: smiles briefly, smile fades, takes the pen and spins it; looks up at Bu Sari, then at the chart, grips book
  {
    let expr = 'neutral', look = 0.2, R = 'hang', swirl = 0, penOn = false, tilt = 0, talk = 0;
    if (f < 108) { expr = 'neutral'; look = 0.3; }
    else if (f < 152) { expr = 'smile'; look = 0.15; }
    else if (f < 176) { expr = 'neutral'; look = 0.0; }
    else if (f < 215) { expr = 'nervous'; look = 0.1; penOn = true; R = 'hold'; swirl = (f - 176) * 0.18; }
    else if (f < 322) { expr = 'think'; look = -0.5; penOn = true; R = 'hold'; swirl = f * 0.1; }
    else if (f < 358) { expr = 'nervous'; look = -0.8; penOn = true; R = 'hold'; }
    else if (f < 392) { expr = 'think'; look = -0.4; penOn = true; R = 'hold'; talk = talkAt(f, 366, 392); }
    else { expr = 'stern'; look = 0.1; penOn = true; R = 'hold'; tilt = 2; }
    if (f >= 452 - 0) { /* office only */ }
    out.push(A('dontol', { pose: 'sit', expr, look, L: 'hold', book: true, R, penR: penOn, penCol: '#c0392b', penAng: 1.1, swirl, headTilt: tilt, blink: blinkAt(f, 2), talk }, POS.dontol, { order: 3 }));
    if (f >= 180 && f <= 214) out.push({ key: 'sweat' + Math.floor((f - 180) / 5), draw: (g) => fxSweat(g, ((f - 180) % 15) / 15), x: 2.30, y: 1.92, z: 0.08, s: 0.42, blob: false, shadow: false, order: 6 });
  }
  return out;
};

// 2D FX cards: sparkle on the 380 bar (reveal) and glint on the 750 line
export const fxAt = (f) => {
  const out = [];
  if ((f >= 12 && f <= 34) || (f >= 286 && f <= 318)) {
    const t = ((f - (f < 100 ? 12 : 286)) % 18) / 18;
    out.push({ key: 'star' + Math.floor(f / 2), draw: (g) => fxStar(g, t), x: 0.12, y: 1.42, z: -5.82, s: 1.15, blob: false, shadow: false, order: 7 });
  }
  return out;
};

// ---------- still camera presets (set proof: wide / medium / detail) ----------
export const STILLS = {
  'office-macro-chart': { f: 4, cam: { pos: [0.16, 1.74, -1.65], look: [0.02, 1.85, -5.94], fov: 76 } },
  'office-wide': { f: 70, cam: { pos: [1.30, 2.02, 5.35], look: [0.55, 1.30, -3.35], fov: 70, roll: 1.2 } },
  'office-medium-group': { f: 70, cam: { pos: [0.25, 1.62, 2.15], look: [-0.10, 1.42, -1.55], fov: 50 } },
  'office-detail-scale': { f: 70, cam: { pos: [-1.95, 1.62, 1.55], look: [-0.60, 1.02, 0.05], fov: 44 } },
  'office-medium-dontol': { f: 200, cam: { pos: [0.29, 1.57, 2.90], look: [2.06, 1.44, 0.00], fov: 32 } },
  'office-medium-raka': { f: 262, cam: { pos: [-1.35, 1.82, 1.62], look: [-2.00, 1.52, -3.25], fov: 38, roll: 2 } },
  'office-medium-busari': { f: 348, cam: { pos: [-1.05, 1.60, 2.25], look: [-2.16, 1.40, 0.00], fov: 34, roll: 2 } },
  'office-reverse-dontol': { f: 396, cam: { pos: [0.95, 1.70, 3.15], look: [2.15, 1.46, 0.00], fov: 34 } },
  'kampung-detail-sacks': { f: 432, cam: { pos: [59.50, 1.30, 1.60], look: [59.90, 1.05, -3.50], fov: 46 } },
  'kampung-character': { f: 446, cam: { pos: [57.15, 1.05, 0.95], look: [59.55, 0.98, -3.15], fov: 44, roll: 1 } },
  'kampung-wide': { f: 490, cam: { pos: [59.50, 2.05, 7.35], look: [60.25, 1.80, -5.40], fov: 56, roll: 2 } },
};
