// FIKSI — motion-foundation proof shot plan (12.0 s, 30 fps, Portrait 1080x1920).
// Beat 2 (kampung yard) from script/SCRIPT.md (sha256 c5c31e93…afbec4):
// "Dontol kecil menghitung karung, berhenti di tengah, menggeleng; Pak Darma menepuk karung terakhir;
//  anak-anak menonton dari balik pagar." No line, action, character or prop is added to the script.
// The walk / turn / stop / hand-contact choreography is an ISOLATED MOTION TEST filmed inside that
// scripted beat ("isolated motion test — bukan perubahan naskah").
import { M, clamp, lerp, lerp3, ramp, blinkAt } from './motion.js';
import { CAST, drawChar } from './cast.js';
import { buildWalker, wrapDeg, deltaToCam, rad } from './locomotion.js';
import { MULTIVIEW } from './views.js';

export const FPS = 30, TOTAL = 360;
export const SHOTS = [
  { id: 'walk', a: 0, b: 309, light: 'kampung' },   // camera follows Dontol kecil through the yard
  { id: 'yard', a: 310, b: 359, light: 'kampung' }, // cut: medium outside the picket fence — both hand contacts, children behind the pickets
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];

export const LIGHTS = {
  kampung: { az: 26, el: 13, sky: '#ffe0b8', ground: '#7a5c3c', hemi: 1.12, sun: '#ffbe7a', sunI: 2.7, fog: '#f6c48e', fogNear: 40, fogFar: 420,
    skyTop: '#4f8fe0', skyHor: '#ffd79a', sunDisc: '#fff3c4', sunSize: 0.004, sat: 1.14, gain: '#fff3e2', vig: 0.2, shadowExt: 14 },
  office: { az: 62, el: 34, sky: '#e8ecf5', ground: '#9a8a72', hemi: 1.32, sun: '#fff1d6', sunI: 2.1, fog: '#e6dcc8', fogNear: 26, fogFar: 120,
    skyTop: '#5aa0e0', skyHor: '#ffe6c0', sat: 1.12, gain: '#ffffff', vig: 0.16, shadowExt: 10, sunSize: 0 },
};
export const lightFor = (S) => ({ ...LIGHTS[S.light === 'office' ? 'office' : 'kampung'] });

// ---------- cameras ----------
const CAMS = {
  walk: [
    { f: 0, pos: [59.42, 1.72, 5.75], look: [58.15, 1.00, -1.30], fov: 50 },   // outside, behind the picket fence
    { f: 22, pos: [59.40, 1.66, 3.70], look: [58.05, 0.96, -1.05], fov: 47 },  // approaching the open gate
    { f: 44, pos: [59.34, 1.56, 2.15], look: [58.00, 0.92, -0.72], fov: 42 },  // through the gate into the yard
    { f: 66, pos: [59.20, 1.46, 1.62], look: [58.25, 0.90, -0.78], fov: 40 },
    { f: 92, pos: [59.00, 1.38, 1.34], look: [58.72, 0.86, -1.12], fov: 38 },
    { f: 120, pos: [58.88, 1.34, 1.16], look: [59.05, 0.85, -1.70], fov: 36 },
    { f: 150, pos: [58.88, 1.33, 1.05], look: [59.25, 0.84, -2.32], fov: 35 },
    { f: 200, pos: [58.92, 1.32, 0.99], look: [59.35, 0.84, -2.62], fov: 34 },
    { f: 309, pos: [58.98, 1.30, 0.96], look: [59.62, 0.82, -2.95], fov: 33 },
  ],
  yard: [
    { f: 310, pos: [61.05, 2.55, 6.90], look: [60.95, 0.95, -3.10], fov: 35 },
    { f: 359, pos: [61.10, 2.52, 6.76], look: [60.97, 0.95, -3.10], fov: 34 },
  ],
};
const interp = (K, f) => {
  if (f <= K[0].f) return { ...K[0] };
  if (f >= K[K.length - 1].f) return { ...K[K.length - 1] };
  for (let i = 0; i < K.length - 1; i++) if (f >= K[i].f && f <= K[i + 1].f) {
    const a = K[i], b = K[i + 1], t = M.smooth((f - a.f) / (b.f - a.f));
    return { pos: lerp3(a.pos, b.pos, t), look: lerp3(a.look, b.look, t), fov: lerp(a.fov, b.fov, t), roll: 0 };
  }
  return { ...K[K.length - 1] };
};
export const camAt = (f) => {
  const S = shotAt(f);
  const c = interp(CAMS[S.id], f);
  // tiny handheld breathing only (no excessive pan/zoom/roll; the move is motivated by the action)
  c.pos = [c.pos[0] + 0.008 * Math.sin(f * 0.17), c.pos[1] + 0.006 * Math.sin(f * 0.13 + 1), c.pos[2]];
  c.roll = 0.5 * Math.sin(f * 0.045) + 0.2 * Math.sin(f * 0.11 + 1);
  return c;
};

// ---------- lens (light DOF; key props and characters stay readable) ----------
const dist3 = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
export const dofAt = (f) => {
  const S = shotAt(f), C = camAt(f), K = kidBody(f);
  return { focus: dist3(C.pos, [K.x, 0.8, K.z]), cinf: S.id === 'walk' ? 1.25 : 0.95, near: 1 };
};

// ---------- rice sacks (layout shared with main.js for geometry + hand contact points) ----------
export const SACK_X = [57.45, 58.40, 59.35, 60.30, 61.25, 62.20];
export const SACK_Z = -3.35, SACK_H = 0.95;
export const SACKS = SACK_X.map((x, i) => ({ x, z: SACK_Z + (i % 2 ? 0.06 : -0.04), ry: (i % 3 - 1) * 0.16 }));
export const sackRadius = (t) => {
  t = clamp(t);
  const belly = 0.30 + 0.075 * Math.sin(Math.PI * clamp((t - 0.02) / 0.86));
  const base = 0.035 * (1 - M.smooth(ramp(t, 0.0, 0.10)));
  const cinch = 0.15 * M.smooth(ramp(t, 0.80, 0.95));
  const lip = 0.03 * M.smooth(ramp(t, 0.95, 1.0));
  return belly + base - cinch + lip;
};
// surface point on sack i: t in [0,1] bottom->top, angDeg 0 = front (+z, camera side), 90 = +x
export const sackPoint = (i, t, angDeg, out = 0.012) => {
  const S = SACKS[i], r = sackRadius(t) + out, a = angDeg * Math.PI / 180;
  const lx = Math.sin(a) * r * 1.08, lz = Math.cos(a) * r * 0.88, c = Math.cos(S.ry), s = Math.sin(S.ry); // matches the squash in main.js geometry
  return [S.x + lx * c + lz * s, t * SACK_H, S.z - lx * s + lz * c];
};
export const SACK_TIE_Y = SACK_H + 0.09, SACK_TOP_Y = SACK_H + 0.21;

// ---------- timeline (frames @ 30 fps, total 360 = 12.0 s) ----------
export const T = {
  WALK0: 10, WALK1: 166, ACC: 14, DEC: 20,
  SETTLE1: 182, TURN1B: 228,
  SHAKE1: 228, SHAKE2: 248,
  TURN2B: 274, STEP1: 300, TURN3B: 310,
  PAT0: 310, CONTACT0: 316, CONTACT1: 340, REL1: 346,
  PD_REACH0: 308, PD_CONTACT0: 320, PD_CONTACT1: 350, PD_REL1: 359,
};

// ---------- Dontol kecil: path + walk distance + heading ----------
export const S_K = 0.95, U_K = 0.002835 * S_K;
const P0 = [56.95, -1.00], P1 = [57.68, -0.64], P1B = [58.47, -0.64], P2 = [58.95, -1.42], P3 = [59.35, -2.62], P4 = [59.76, -3.02];
const CR = (() => {
  const pts = [P0, P1, P1B, P2, P3]; const n = pts.length - 1; const out = [], cum = []; let L = 0; const N = 800;
  for (let k = 0; k <= N; k++) {
    const x = (k / N) * n; const i = Math.min(n - 1, Math.floor(x)), t = x - i;
    const p0 = pts[Math.max(0, i - 1)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(n, i + 2)];
    const pt = [0, 1].map((c) => 0.5 * (2 * p1[c] + (-p0[c] + p2[c]) * t + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * t * t + (-p0[c] + 3 * p1[c] - 3 * p2[c] + p3[c]) * t * t * t));
    if (k > 0) L += Math.hypot(pt[0] - out[out.length - 1][0], pt[1] - out[out.length - 1][1]);
    out.push(pt); cum.push(L);
  }
  return { pts: out, cum, len: L };
})();
const PATH_LEN = CR.len;
const pathAt = (s) => {
  s = clamp(s, 0, PATH_LEN); let lo = 0, hi = CR.cum.length - 1;
  while (hi - lo > 1) { const mid = (lo + hi) >> 1; if (CR.cum[mid] <= s) lo = mid; else hi = mid; }
  const t = (s - CR.cum[lo]) / Math.max(1e-9, CR.cum[hi] - CR.cum[lo]);
  return [lerp(CR.pts[lo][0], CR.pts[hi][0], t), lerp(CR.pts[lo][1], CR.pts[hi][1], t)];
};
const walkS = (f) => {
  const D = PATH_LEN, TT = T.WALK1 - T.WALK0, vmax = D / (TT - (T.ACC + T.DEC) / 2);
  const t = clamp(f - T.WALK0, 0, TT); let d;
  if (t < T.ACC) d = 0.5 * (vmax / T.ACC) * t * t;
  else if (t < TT - T.DEC) d = 0.5 * vmax * T.ACC + vmax * (t - T.ACC);
  else { const u = TT - t; d = D - 0.5 * (vmax / T.DEC) * u * u; }
  return clamp(d, 0, D);
};
const trapezoid = (f, f0, f1, D, A, Z) => {
  const TT = f1 - f0, vmax = D / (TT - (A + Z) / 2); const t = clamp(f - f0, 0, TT);
  if (t < A) return 0.5 * (vmax / A) * t * t;
  if (t < TT - Z) return 0.5 * vmax * A + vmax * (t - A);
  const u = TT - t; return D - 0.5 * (vmax / Z) * u * u;
};
const H_WALK0 = 57.5; // 3/4 front idle facing at P0
const H_FRONT = -7.0; // facing the camera at P3 (delta ~ 0)
const H_STEP = Math.atan2(P4[0] - P3[0], P4[1] - P3[1]) * 180 / Math.PI; // 135.6 deg
const H_PAT = 98.0;   // profile facing screen right (delta ~ 90 from the shot-2 camera) at P4
const hRaw = [];
for (let f = 0; f < TOTAL; f++) {
  const s0 = clamp(walkS(f), 0, Math.max(0, PATH_LEN - 0.30));
  const a = pathAt(s0), b = pathAt(s0 + 0.05);
  hRaw.push(Math.atan2(b[0] - a[0], b[1] - a[1]) * 180 / Math.PI);
}
const hWalk = [];
for (let f = 0; f < TOTAL; f++) {
  let sx = 0, sy = 0;
  for (let k = -5; k <= 5; k++) { const g = clamp(f + k, T.WALK0, T.WALK1); const a = hRaw[Math.round(g)] * Math.PI / 180; sx += Math.sin(a); sy += Math.cos(a); }
  hWalk.push(Math.atan2(sx, sy) * 180 / Math.PI);
}
const H_END = hWalk[T.WALK1];
const smoothstep = (t) => M.smooth(clamp(t));

// Dontol kecil body state per frame: world position + heading (camera included for the view angle)
export function kidBody(f) {
  const cam = camAt(f);
  let x, z, heading;
  if (f <= T.WALK0) { const p = pathAt(0); x = p[0]; z = p[1]; heading = lerp(H_WALK0, hWalk[T.WALK0 + 2], smoothstep(f / T.WALK0)); }
  else if (f <= T.WALK1) { const p = pathAt(walkS(f)); x = p[0]; z = p[1]; heading = hWalk[f]; }
  else if (f <= T.SETTLE1) { x = P3[0]; z = P3[1]; heading = H_END; }
  else if (f <= T.TURN1B) { x = P3[0]; z = P3[1]; heading = lerp(H_END, H_FRONT, smoothstep((f - T.SETTLE1) / (T.TURN1B - T.SETTLE1))); }
  else if (f <= T.SHAKE2) { x = P3[0]; z = P3[1]; heading = H_FRONT; }
  else if (f <= T.TURN2B) { x = P3[0]; z = P3[1]; heading = lerp(H_FRONT, H_STEP, smoothstep((f - T.SHAKE2) / (T.TURN2B - T.SHAKE2))); }
  else if (f <= T.STEP1) { const D = Math.hypot(P4[0] - P3[0], P4[1] - P3[1]), d = trapezoid(f, T.TURN2B, T.STEP1, D, 5, 7), u = d / D; x = lerp(P3[0], P4[0], u); z = lerp(P3[1], P4[1], u); heading = H_STEP; }
  else if (f <= T.TURN3B) { x = P4[0]; z = P4[1]; heading = lerp(H_STEP, H_PAT, smoothstep((f - T.STEP1) / (T.TURN3B - T.STEP1))); }
  else { x = P4[0]; z = P4[1]; heading = H_PAT; }
  return { x, z, heading, camX: cam.pos[0], camZ: cam.pos[2] };
}
export const KID_WALKER = buildWalker({ frames: TOTAL, bodyAt: kidBody, s: S_K, stepLen: 0.36, turnStepDeg: 26, liftH: 0.075, lat: 0.075, bobAmp: 0.022 });

// hand contact paths (world space). The R hand is drawn where the target point is, every frame.
const KID_REST_HAND = [59.83, 0.44, -3.03];
const KID_PAT = { sack: 3, ang: -40, t0: 0.68, amp: 0.045 };
const patT = (f) => { const u = clamp((f - T.CONTACT0) / (T.CONTACT1 - T.CONTACT0)); return Math.abs(Math.sin(Math.PI * 2 * u)); };
export function kidHandTarget(f) {
  if (f < T.PAT0 || f > T.REL1) return null;
  const c0 = sackPoint(KID_PAT.sack, KID_PAT.t0, KID_PAT.ang);
  if (f < T.CONTACT0) return lerp3(KID_REST_HAND, c0, smoothstep((f - T.PAT0) / (T.CONTACT0 - T.PAT0)));
  if (f <= T.CONTACT1) return sackPoint(KID_PAT.sack, KID_PAT.t0 - KID_PAT.amp * patT(f), KID_PAT.ang);
  return lerp3(c0, KID_REST_HAND, smoothstep((f - T.CONTACT1) / (T.REL1 - T.CONTACT1)));
}

// ---------- Pak Darma: stands at the last sack and pats it ----------
export const PD_POS = [62.30, -2.98], PD_HEADING = -48, PD_S = 1.0, U_PD = 0.002835 * PD_S;
const PD_REST_HAND = [62.075, 0.83, -3.015];
const PD_PAT = { sack: 5, ang: -25, t0: 0.74, amp: 0.05 };
export function pdHandTarget(f) {
  if (f < T.PD_REACH0) return null;
  const c0 = sackPoint(PD_PAT.sack, PD_PAT.t0, PD_PAT.ang);
  if (f < T.PD_CONTACT0) return lerp3(PD_REST_HAND, c0, smoothstep((f - T.PD_REACH0) / (T.PD_CONTACT0 - T.PD_REACH0)));
  if (f <= T.PD_CONTACT1) { const u = clamp((f - T.PD_CONTACT0) / (T.PD_CONTACT1 - T.PD_CONTACT0)); return sackPoint(PD_PAT.sack, PD_PAT.t0 - PD_PAT.amp * Math.abs(Math.sin(Math.PI * 2 * u)), PD_PAT.ang); }
  return lerp3(c0, PD_REST_HAND, smoothstep((f - T.PD_CONTACT1) / (T.PD_REL1 - T.PD_CONTACT1)));
}

// ---------- children watching from behind the fence ----------
export const KIDA_POS = [60.75, 1.76], KIDB_POS = [61.18, 1.72];
const kAWatch = -142, kBWatch = -155; // 3/4 back to the outside camera, watching the yard

// ---------- actors (frame-addressable; camPos needed for the multi-view heading angle) ----------
export const actorsAt = (f, camPos) => {
  const out = [];
  // Dontol kecil — multi-view cut-out with planted-foot gait
  {
    const b = kidBody(f), w = KID_WALKER.frames[f];
    const d = deltaToCam(b.x, b.z, b.heading, camPos[0], camPos[2]);
    let expr = 'neutral', look = 0.25, headTilt = 0, headDx = 0, lean = 0, bob = w.bob, swing = w.swing;
    const gait = { L: w.L, R: w.R };
    if (f >= T.WALK1) {
      const ts = (f - T.WALK1) / 30, env = Math.exp(-Math.max(0, ts) * 7.5);
      if (f <= T.WALK1 + 44) {
        bob += env * -5.0 * Math.sin(Math.max(0, ts) * 15 + 0.5);
        lean += env * 2.6 * Math.sin(Math.max(0, ts) * 15);
        headTilt += env * 3.0 * Math.sin(Math.max(0, ts) * 15 + 1.0);
      }
      swing = [w.swing[0] * (f <= T.SETTLE1 ? 1 : 0), w.swing[1] * (f <= T.SETTLE1 ? 1 : 0)];
    }
    if (f < T.WALK0) { expr = 'neutral'; look = 0.35; }
    else if (f <= T.WALK1) { expr = 'neutral'; look = 0.3; }
    else if (f <= T.SETTLE1) { expr = 'neutral'; look = 0.1; }
    else if (f <= T.TURN1B) { expr = 'neutral'; look = lerp(0.1, 0.0, ramp(f, T.SETTLE1, T.TURN1B)); }
    else if (f <= T.SHAKE2) {
      // "menggeleng": 2 head-shake cycles, then still (no endless wiggle)
      expr = 'think'; look = -0.25;
      const u = (f - T.SHAKE1) / (T.SHAKE2 - T.SHAKE1);
      headDx = 7.5 * Math.sin(Math.PI * 2 * 2 * u); headTilt = 4.5 * Math.sin(Math.PI * 2 * 2 * u + 0.55);
    }
    else if (f <= T.TURN2B) { expr = 'think'; look = 0.35; }
    else if (f <= T.STEP1) { expr = 'think'; look = 0.4; }
    else if (f <= T.TURN3B) { expr = 'think'; look = 0.45; }
    else if (f < T.CONTACT0) { expr = 'think'; look = 0.45; }
    else if (f <= T.CONTACT1) { expr = f < T.CONTACT0 + 12 ? 'think' : 'smile'; look = 0.45; headTilt = 1.4 * Math.sin((f - T.CONTACT0) * 0.45); }
    else { expr = 'smile'; look = 0.6; }
    out.push({ who: 'dontolkecil', views: true, x: b.x, y: 0, z: b.z, s: S_K, delta: d, handWorld: kidHandTarget(f), order: 3, heading: b.heading,
      o: { gait, bob, swing, lean, headTilt, headDx, expr, look, blink: blinkAt(f, 5) } });
  }
  // Pak Darma — watches, then pats the last sack (hand contact kept on the sack surface)
  {
    const d = deltaToCam(PD_POS[0], PD_POS[1], PD_HEADING, camPos[0], camPos[2]);
    const watcher = f < T.PD_REACH0;
    const lean = 4.5 * smoothstep(ramp(f, T.PD_REACH0, T.PD_CONTACT0)) - 4.5 * smoothstep(ramp(f, T.PD_CONTACT1, T.PD_REL1));
    out.push({ who: 'pakdarma', views: true, x: PD_POS[0], y: 0, z: PD_POS[1], s: PD_S, delta: d, handWorld: pdHandTarget(f), order: 3, heading: PD_HEADING,
      o: { expr: watcher ? 'neutral' : 'smile', look: watcher ? 0.55 : 0.4, blink: blinkAt(f, 7), lean: lean * 0.45,
        headTilt: watcher ? 1.5 * Math.sin(f * 0.06) : 2.4 * Math.sin((f - T.PD_REACH0) * 0.36), bob: 1.2 * Math.sin(f * 0.09) } });
  }
  // children watching from behind the picket fence (backs to the opening camera)
  for (const [who, pos, hd, seed] of [['kidA', KIDA_POS, kAWatch, 11], ['kidB', KIDB_POS, kBWatch, 13]]) {
    const d = deltaToCam(pos[0], pos[1], hd, camPos[0], camPos[2]);
    out.push({ who, views: true, x: pos[0], y: 0, z: pos[1], s: 0.92, delta: d, order: 4, heading: hd,
      o: { expr: 'smile', look: 0.1, blink: blinkAt(f, seed), headTilt: 2.2 * Math.sin(f * 0.07 + seed), bob: 1.5 + 1.2 * Math.sin(f * 0.11 + seed) } });
  }
  return out;
};

export const fxAt = () => [];

export const STILL_LIGHTS = { 'env-office-parcels': LIGHTS.office, 'env-office-wide': LIGHTS.office };

// ---------- still camera presets (characters + hand contact + environment checks) ----------
export const STILLS = {
  'motion-walk-profile': { f: 52, cam: null },
  'motion-view-three-quarter': { f: 36, cam: { pos: [58.55, 1.02, 1.60], look: [57.41, 0.74, -0.75], fov: 33 } },
  'motion-view-profile': { f: 207, cam: { pos: [58.05, 1.20, 0.10], look: [59.35, 0.80, -2.62], fov: 34 } },
  'motion-view-back': { f: 170, cam: { pos: [58.20, 1.25, 0.35], look: [59.35, 0.80, -2.62], fov: 34 } },
  'motion-view-front': { f: 232, cam: { pos: [59.05, 1.05, -0.45], look: [59.35, 0.78, -2.62], fov: 38 } },
  'motion-view-three-quarter-back': { f: 286, cam: { pos: [59.62, 1.05, -0.50], look: [59.70, 0.78, -2.85], fov: 36 } },
  'motion-contact-sack': { f: 322, cam: { pos: [60.20, 1.00, 0.25], look: [60.02, 0.68, -3.05], fov: 30 } },
  'motion-contact-pakdarma': { f: 336, cam: { pos: [61.55, 1.06, 0.25], look: [62.02, 0.95, -3.02], fov: 40 } },
  'motion-fence-kids': { f: 330, cam: { pos: [60.75, 1.45, 5.55], look: [60.85, 1.00, 1.74], fov: 38 } },
  'motion-wide-yard': { f: 336, cam: null },
  'env-office-parcels': { f: 0, cam: { pos: [1.55, 1.55, -2.35], look: [3.55, 0.72, -4.30], fov: 46 } },
  'env-office-wide': { f: 0, cam: { pos: [2.20, 1.90, 5.10], look: [0.40, 1.25, -3.40], fov: 62 } },
};
