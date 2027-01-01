// FIKSI cast on the Ricks Clips locked character renderer (rick.js, MIT, StyleRicksClipskit).
// Every character is a flat 2D cut-out card drawn with rick(). Only story identity, clothes colours
// and props come from SCRIPT.md. No chibi / mascot substitutions.
import { rick } from './rick.js';

export const CAST = {
  dontol:      { outfit: 'school', top: '#ffffff', tie: '#b03a3a', pants: '#3f5a86', hairStyle: 'hair', hair: '#3a2a22' },
  dontolkecil: { kid: true, outfit: 'school', top: '#ffffff', tie: '#b03a3a', pants: '#3f5a86', hairStyle: 'hair', hair: '#3a2a22' },
  raka:        { outfit: 'suit', top: '#2f5d7c', shirt: '#f6f3ee', tie: '#e0a020', trim: '#1d3f58', hairStyle: 'spiky', hair: '#22201e' },
  busari:      { outfit: 'suit', top: '#7a2e3a', shirt: '#f6f3ee', trim: '#5a1f2a', hairStyle: 'bun', hair: '#2b211c', glasses: 'round' },
  nadia:       { outfit: 'hoodie', top: '#2f8f74', pants: '#39435a', hairStyle: 'long', hair: '#4a2f22' },
  dimas:       { outfit: 'overalls', top: '#e0c48a', pants: '#5d86b8', hairStyle: 'spiky', hair: '#1e1714' },
  pakdarma:    { outfit: 'overalls', top: '#c9b28b', pants: '#6b5a44', hairStyle: 'bald', hair: '#e8e2d6', moustache: '#3b2c22', hat: 'straw' },
  coA:         { outfit: 'tee', top: '#e07a2f', pants: '#3b3f52', hairStyle: 'curly', hair: '#1e1714' },
  coB:         { outfit: 'suit', top: '#4f8a5a', shirt: '#ffffff', hairStyle: 'pigtails', hair: '#5a3b2a' },
  coC:         { outfit: 'hoodie', top: '#8a5a9a', pants: '#39435a', hairStyle: 'spiky', hair: '#3a2a22' },
  coD:         { outfit: 'vest', top: '#5c6b7a', hairStyle: 'hair', hair: '#3a2a22' },
  kidA:        { kid: true, outfit: 'tee', top: '#d9a13a', pants: '#4b5a7a', hairStyle: 'hair', hair: '#22201e' },
  kidB:        { kid: true, outfit: 'school', top: '#f4f1ea', tie: '#2f8f74', pants: '#3b5b9a', hairStyle: 'pigtails', hair: '#3a2a22' },
};

// arm hand points copied from rick.js (units: head radius = 100)
const geo = (o, opts = {}) => {
  const kid = !!o.kid, BW = kid ? 62 : 66, BH = kid ? 170 : 225, LL = kid ? 175 : 255;
  return { kid, BW, BH, LL, bodyTop: opts.pose === 'sit' ? -BH : -LL - BH };
};
const HAND = {
  hang: (s, g) => [s * (g.BW + 12), g.bodyTop + 190],
  hip: (s, g) => [s * (g.BW - 2), g.bodyTop + 150],
  wave: (s, g) => [s * (g.BW + 62), g.bodyTop - 70],
  up: (s, g) => [s * (g.BW + 34), g.bodyTop - 110],
  point: (s, g) => [s * (g.BW + 120), g.bodyTop + 34],
  hold: (s, g) => [s * (g.BW - 30), g.bodyTop + 118],
  holdUp: (s, g) => [s * (g.BW + 34), g.bodyTop + 50],
  staff: (s, g) => [s * (g.BW + 34), g.bodyTop + 96],
  chin: (s, g) => [s * 20, g.bodyTop - 92 + 30 + 92],
  mouth: (s, g) => [s * 44, g.bodyTop - 92 + 30 + 56],
  cross: (s, g) => [-s * 26, g.bodyTop + 96],
  thumb: (s, g) => [s * (g.BW + 70), g.bodyTop + 34],
};
const handOf = (s, pose, g) => {
  if (pose && typeof pose === 'object') { const a = HAND[pose.a] ?? HAND.hang, b = HAND[pose.b] ?? HAND.hang; return a(s, g).map((v, i) => v + (b(s, g)[i] - v) * pose.t); }
  return (HAND[pose] ?? HAND.hang)(s, g);
};
const pen = (g, x, y, ang, col = '#c0392b') => {
  g.save(); g.translate(x, y); g.rotate(ang);
  g.lineCap = 'round';
  g.strokeStyle = '#2e211d'; g.lineWidth = 15; g.beginPath(); g.moveTo(-34, 0); g.lineTo(46, 0); g.stroke();
  g.strokeStyle = col; g.lineWidth = 8; g.beginPath(); g.moveTo(-30, 0); g.lineTo(34, 0); g.stroke();
  g.strokeStyle = '#e5c158'; g.lineWidth = 5; g.beginPath(); g.moveTo(39, 0); g.lineTo(48, 0); g.stroke();
  g.restore();
};
const nb = (g, x, y) => { // small brown notebook held open
  g.save(); g.translate(x, y); g.rotate(-0.25);
  g.fillStyle = '#2e211d'; g.beginPath(); g.roundRect(-46, -32, 92, 66, 8); g.fill();
  g.fillStyle = '#8a5a34'; g.beginPath(); g.roundRect(-41, -27, 82, 56, 6); g.fill();
  g.fillStyle = '#fff8ec'; g.beginPath(); g.roundRect(-37, -23, 36, 34, 3); g.fill();
  g.fillStyle = '#fff8ec'; g.beginPath(); g.roundRect(1, -23, 36, 34, 3); g.fill();
  g.strokeStyle = '#a9a2a0'; g.lineWidth = 2;
  for (let i = 0; i < 3; i++) { g.beginPath(); g.moveTo(-31, -15 + i * 8); g.lineTo(-7, -15 + i * 8); g.moveTo(8, -15 + i * 8); g.lineTo(31, -15 + i * 8); g.stroke(); }
  g.restore();
};

// o: pose opts of rick.js + { penR, penL, penCol, penAng, book, swirl, knock }
export const drawChar = (g, who, o = {}) => {
  const base = CAST[who];
  if (!base) return;
  g.save();
  g.translate(300, 985); g.scale(1.26, 1.26);
  rick(g, base, o);
  const G = geo(base, o);
  if (o.book) { const p = handOf(-1, o.L || 'hold', G); nb(g, p[0] - 6, p[1] + 6); }
  if (o.penL && o.L !== 'hold') pen(g, handOf(-1, o.L || 'hang', G)[0], handOf(-1, o.L || 'hang', G)[1], o.penAng ?? -0.5, o.penCol);
  if (o.penR) { const h = handOf(1, o.R || 'hang', G); pen(g, h[0], h[1], (o.penAng ?? 0.6) + (o.swirl || 0), o.penCol); }
  g.restore();
};

// small 2D fx helpers drawn on a card canvas (design space 600x1000)
export const fxRing = (g, t, col = '#f6e07a') => {
  g.save(); g.translate(300, 620);
  for (let i = 0; i < 3; i++) { const k = (t + i * 0.3) % 1; g.globalAlpha = (1 - k) * 0.9; g.strokeStyle = '#2e211d'; g.lineWidth = 9; g.beginPath(); g.ellipse(0, 0, 60 + k * 190, 22 + k * 70, 0, 0, Math.PI * 2); g.stroke(); g.strokeStyle = col; g.lineWidth = 4.5; g.beginPath(); g.ellipse(0, 0, 60 + k * 190, 22 + k * 70, 0, 0, Math.PI * 2); g.stroke(); }
  g.restore();
};
export const fxStar = (g, t, col = '#ffe36e') => {
  g.save(); g.translate(300, 420); const s = 0.7 + 0.3 * Math.sin(t * Math.PI);
  for (let i = 0; i < 4; i++) { const a = i * Math.PI / 2 + t * 0.6; g.save(); g.rotate(a); g.fillStyle = '#2e211d'; g.beginPath(); g.moveTo(-38 * s, -12); g.lineTo(150 * s, 0); g.lineTo(-38 * s, 12); g.closePath(); g.fill(); g.fillStyle = col; g.beginPath(); g.moveTo(-30 * s, -6); g.lineTo(134 * s, 0); g.lineTo(-30 * s, 6); g.closePath(); g.fill(); g.restore(); }
  g.fillStyle = '#fff'; g.beginPath(); g.arc(0, 0, 22 * s, 0, 7); g.fill();
  g.restore();
};
export const fxSweat = (g, t) => {
  g.save(); g.translate(430 + 14 * Math.sin(t * 6), 330 + t * 120);
  g.fillStyle = '#2e211d'; g.beginPath(); g.ellipse(0, 0, 24, 32, 0, 0, 7); g.fill();
  g.fillStyle = '#8fd0f5'; g.beginPath(); g.ellipse(0, 0, 18, 25, 0, 0, 7); g.fill();
  g.fillStyle = '#ffffff'; g.beginPath(); g.ellipse(-5, -7, 5, 7, 0, 0, 7); g.fill();
  g.restore();
};
export const fxLaugh = (g, t) => {
  g.save(); g.translate(340, 190); g.globalAlpha = 1 - t * 0.5;
  g.strokeStyle = '#2e211d'; g.lineWidth = 9; g.lineCap = 'round';
  for (const dx of [0, 46, 92]) { g.beginPath(); g.moveTo(dx, 60 - t * 50); g.quadraticCurveTo(dx + 16, 20 - t * 40, dx + 2, -16 - t * 30); g.stroke(); }
  g.strokeStyle = '#ffe36e'; g.lineWidth = 4.5;
  for (const dx of [0, 46, 92]) { g.beginPath(); g.moveTo(dx, 60 - t * 50); g.quadraticCurveTo(dx + 16, 20 - t * 40, dx + 2, -16 - t * 30); g.stroke(); }
  g.restore();
};
