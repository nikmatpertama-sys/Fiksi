// FIKSI character sheets — drawn with the kit's locked rick.js renderer on a Node canvas (@napi-rs/canvas).
// usage: node tools/sheets.mjs <outdir>
import { createCanvas, GlobalFonts } from '@napi-rs/canvas';
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
import { rick } from '../web/rick.js';
import { CAST, drawChar } from '../web/cast.js';
const here = path.dirname(fileURLToPath(import.meta.url));
GlobalFonts.registerFromPath(path.join(here, 'LilitaOne.ttf'), 'Lilita');
const outdir = process.argv[2] || 'sheets'; fs.mkdirSync(outdir, { recursive: true });

const BG = '#f4ecd9', INK = '#2e211d', PANEL = '#efe3c8', ACCENT = '#1f4e79', SUB = '#5d6b7a';
const FONT = '"DejaVu Sans", sans-serif';
const INFO = {
  dontol: { name: 'DONTOL', role: 'Tokoh utama — anak pertama 4 bersaudara, staf kantor pengiriman', script: 'SCRIPT.md Beat 1, 3, 4, 5, 6',
    palette: [['#ffffff', 'kemeja'], ['#b03a3a', 'dasi'], ['#3f5a86', 'celana'], ['#3a2a22', 'rambut'], ['#2e211d', 'outline']],
    props: "buku tulis kecil cokelat + pulpen (Beat 1: diambil & diputar, dipakai menulis 'Jumat', lalu masuk saku kemeja)" },
  nadia: { name: 'NADIA', role: 'Rekan kerja — meja Nadia, laptop 2 baris kode agen', script: 'SCRIPT.md Beat 4, 5, 6',
    palette: [['#2f8f74', 'hoodie'], ['#39435a', 'celana'], ['#4a2f22', 'rambut'], ['#f6f3ee', 'muka (putih)'], ['#2e211d', 'outline']],
    props: 'pulpen di samping laptop, laptop dua baris AGN-SKM-01 430 paket / AGN-SKM-02 380 paket' },
  raka: { name: 'RAKA', role: 'Rekan senior — presenter paling cepat & paling nyaring', script: 'SCRIPT.md Beat 1, 6',
    palette: [['#2f5d7c', 'jas'], ['#e0a020', 'dasi & pulpen'], ['#22201e', 'rambut'], ['#f6f3ee', 'kemeja'], ['#2e211d', 'outline']],
    props: "pulpen di tangan kanan sejak awal presentasi, menunjuk grafik '380 paket' di layar; laptop di sisi kiri meja" },
  busari: { name: 'BU SARI', role: 'Atasan — memutuskan agen diteruskan atau ditutup', script: 'SCRIPT.md Beat 1, 6',
    palette: [['#7a2e3a', 'jas'], ['#f6f3ee', 'blus'], ['#2b211c', 'rambut (sanggul)'], ['#e5c158', 'kancing'], ['#2e211d', 'outline']],
    props: 'pulpen tergeletak di meja, diambil untuk mengetuk meja; kacamata bulat' },
  dimas: { name: 'DIMAS', role: 'Adik Dontol — penjaga agen di kampung', script: 'SCRIPT.md Beat 5',
    palette: [['#e0c48a', 'kemeja'], ['#5d86b8', 'celemek'], ['#1e1714', 'rambut'], ['#e5c158', 'kancing'], ['#2e211d', 'outline']],
    props: 'buku catatan di belakang meja agen, tumpukan paket, label kosong' },
  pakdarma: { name: 'PAK DARMA', role: 'Bapak Dontol — mengurus padi keluarga', script: 'SCRIPT.md Beat 2',
    palette: [['#c9b28b', 'kemeja'], ['#6b5a44', 'celana'], ['#e8c86f', 'topi jerami'], ['#3b2c22', 'kumis'], ['#2e211d', 'outline']],
    props: 'menepuk karung padi paling ujung, menyerahkan buku kecil ke Dontol kecil' },
  dontolkecil: { name: 'DONTOL KECIL', role: 'Dontol masa SD — menghitung karung pelan-pelan', script: 'SCRIPT.md Beat 2',
    palette: [['#ffffff', 'kemeja'], ['#b03a3a', 'dasi'], ['#3f5a86', 'celana'], ['#3a2a22', 'rambut'], ['#2e211d', 'outline']],
    props: 'menunjuk karung satu-satu, berhenti di tengah, menggeleng, mulai lagi dari awal' },
  extras: { name: 'REKAN KANTOR & ANAK KAMPUNG', role: 'Extra kelompok: penonton & reaktor (wajib ada yang bereaksi)', script: 'SCRIPT.md Beat 1, 2',
    palette: [['#e07a2f', 'oranye'], ['#4f8a5a', 'hijau'], ['#8a5a9a', 'ungu'], ['#d9a13a', 'kuning'], ['#2e211d', 'outline']],
    props: 'tertawa saat Raka meledek, diam saat Bu Sari mengetuk meja; anak kampung menonton dari balik pagar' },
};
const EXPRS = ['neutral', 'smile', 'grin', 'nervous', 'think', 'stern'];
const POSE_ROWS = [
  { label: 'Berdiri — lengan turun / menunjuk', list: [{ pose: 'stand', L: 'hang', R: 'hang' }, { pose: 'stand', L: 'hold', R: 'point', propL: 'clipboard' }, { pose: 'stand', L: 'hip', R: 'holdUp', propR: 'book' }] },
  { label: 'Duduk / berjalan / bicara', list: [{ pose: 'sit', L: 'hold', propL: 'book', R: 'hold' }, { pose: 'stand', walk: 0.25, L: 'hang', R: 'hang' }, { pose: 'stand', L: 'chin', R: 'hang', talk: 0.7 }] },
];
const drawCharAt = (g, who, x, y, s, opts) => { g.save(); g.translate(x, y); g.scale(s, s); rick(g, CAST[who], opts); g.restore(); };
const frame = (g, x, y, w, h, label) => { g.strokeStyle = '#d8c9a8'; g.lineWidth = 2; g.strokeRect(x, y, w, h); g.fillStyle = SUB; g.font = `16px ${FONT}`; g.textAlign = 'center'; g.fillText(label, x + w / 2, y + h - 8); };

function sheet(who, file) {
  const I = INFO[who] || INFO.extras;
  const W = 1000, H = 1400, cv = createCanvas(W, H), g = cv.getContext('2d');
  g.fillStyle = BG; g.fillRect(0, 0, W, H);
  g.fillStyle = ACCENT; g.fillRect(0, 0, W, 108);
  g.fillStyle = '#fff'; g.font = '64px Lilita, sans-serif'; g.textAlign = 'left'; g.fillText('FIKSI — ' + I.name, 34, 72);
  g.fillStyle = '#ffe9a8'; g.font = `18px ${FONT}`; g.fillText('Ricks Clips Style Kit · character sheet · rick.js (LOCKED, MIT)', 34, 98);
  g.fillStyle = INK; g.font = `bold 22px ${FONT}`; g.fillText(I.role, 34, 146);
  g.fillStyle = SUB; g.font = `17px ${FONT}`; g.fillText(I.script, 34, 174);
  // palette
  let px = 34; g.font = `16px ${FONT}`;
  for (const [col, nm] of I.palette) { g.fillStyle = INK; g.beginPath(); g.roundRect(px, 192, 34, 34, 6); g.fill(); g.fillStyle = col; g.beginPath(); g.roundRect(px + 3, 195, 28, 28, 4); g.fill(); g.fillStyle = SUB; g.fillText(nm, px + 42, 214); px += 108 + g.measureText(nm).width; }
  g.fillStyle = SUB; g.font = `15px ${FONT}`; g.textAlign = 'left'; g.fillText('Prop: ' + I.props, 34, 254);
  // expressions row
  const ew = (W - 68) / 6, ey = 278, eh = 330;
  EXPRS.forEach((ex, i) => { const x = 34 + i * ew; g.fillStyle = PANEL; g.fillRect(x + 4, ey, ew - 8, eh); frame(g, x + 4, ey, ew - 8, eh, ex);
    drawCharAt(g, who === 'extras' ? ['coA', 'coB', 'coC', 'coD', 'kidA', 'kidB'][i % 6] : who, x + ew / 2, ey + eh - 34, 0.235, { expr: ex, L: 'hang', R: 'hang', look: 0.15 }); });
  // pose rows
  let y = 632;
  POSE_ROWS.forEach((row, ri) => {
    g.fillStyle = INK; g.font = `bold 20px ${FONT}`; g.textAlign = 'left'; g.fillText(row.label, 34, y + 22);
    row.list.forEach((o, i) => { const pw = 290, ph = 330, x = 34 + i * 318; g.fillStyle = PANEL; g.fillRect(x, y + 36, pw, ph); frame(g, x, y + 36, pw, ph, Object.entries(o).map(([k, v]) => `${k}:${v}`).join(' '));
      drawCharAt(g, who === 'extras' ? ['coA', 'coB', 'kidA'][i] : who, x + pw / 2, y + 36 + ph - 46, 0.32, o); });
    y += 382;
  });
  // scale + rule notes
  g.fillStyle = PANEL; g.fillRect(34, 1338, W - 68, 48);
  g.fillStyle = INK; g.font = `bold 16px ${FONT}`; g.textAlign = 'left'; g.fillText('Hanya 2D card (unlit, muka putih murni) di dalam set 3D. Kartu 1,35 x 2,25 m; tokoh ±1,55 m; sketsa 600x1000 unit.', 50, 1366);
  fs.writeFileSync(path.join(outdir, file), cv.toBuffer('image/png')); console.log('sheet', file);
}

function roster() {
  const names = ['dontol', 'nadia', 'raka', 'busari', 'dimas', 'pakdarma', 'dontolkecil', 'coA', 'coB', 'coC', 'coD', 'kidA', 'kidB'];
  const W = 1300, H = 900, cv = createCanvas(W, H), g = cv.getContext('2d');
  g.fillStyle = BG; g.fillRect(0, 0, W, H); g.fillStyle = ACCENT; g.fillRect(0, 0, W, 96);
  g.fillStyle = '#fff'; g.font = '56px Lilita, sans-serif'; g.fillText('FIKSI — ROSTER KARAKTER (STYLE KIT)', 30, 64);
  g.fillStyle = '#ffe9a8'; g.font = `18px ${FONT}`; g.fillText('Semua tokoh dari script/SCRIPT.md · digambar dengan characters/rick.js (LOCKED)', 30, 88);
  const cols = 7, cw = W / cols;
  names.forEach((n, i) => { const cx = (i % cols) * cw + cw / 2, cy = 96 + Math.floor(i / cols) * 400;
    g.fillStyle = PANEL; g.fillRect((i % cols) * cw + 6, 96 + Math.floor(i / cols) * 400 + 6, cw - 12, 388);
    drawCharAt(g, n, cx, cy + 372, 0.33, { expr: n === 'dontol' || n === 'raka' ? 'smile' : 'neutral', L: 'hang', R: 'hang' });
    g.fillStyle = INK; g.font = `bold 19px ${FONT}`; g.textAlign = 'center'; g.fillText(n.toUpperCase(), cx, cy + 382); });
  fs.writeFileSync(path.join(outdir, 'sheet-roster.png'), cv.toBuffer('image/png')); console.log('sheet sheet-roster.png');
}
for (const who of ['dontol', 'nadia', 'raka', 'busari', 'dimas', 'pakdarma', 'dontolkecil', 'extras']) sheet(who, `sheet-${who}.png`);
roster();
