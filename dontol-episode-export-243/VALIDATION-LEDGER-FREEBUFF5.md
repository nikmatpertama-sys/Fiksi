# Laporan lanjutan validasi Dontol2 v17 (branch validasi saja)

Melanjutkan `VALIDATION-LEDGER-FREEBUFF4.md` tanpa menghapus riwayat. `main`
tidak disentuh (`dadcda38c3e5bd35e4d8051d58905623271acec9`).

## 1. Branch, HEAD, commit

- Branch: `validation/dontol-rick-clips-dadcda38`; HEAD awal sesi `70d9f06a`.
- Commit sesi ini:
  - `be5ea1e2` — layered 2.5D character planes + SFX v17 + trigger 5 (source run 10).
  - `ec955728` — code review, audit collision/grip 250 aksi, laporan SFX.
  - commit laporan terakhir (lihat `git log`).
- `main` tetap `dadcda38c3e5bd35e4d8051d58905623271acec9`; tidak merge/push ke main.
- `script/SCRIPT.md` dan `script-lock.json` tidak diubah.

## 2. Code review — ringkasan (`episode/qc/CODE-REVIEW-v17.md`)

Akar masalah & perbaikan: POV HP (sudah v16), pelebaran kartu yaw (v16),
jalan/motor/kedip (v16), karakter kartu datar → layer 2.5D (v17), SFX lepas
dari contact → generator contact-anchored (v17), audit timestamp saja → onset
dari audio nyata (v17), audit 250 aksi (v17), batas cache layer (v17).
Batasan tidak diklaim: bukan rig 3D, `bodySide` tetap satu kartu, pivot layer
pose dasar, offset attach 0,09 vs hand 0,05 m sengaja dibiarkan.

## 3. Layered character views (bukti visual)

- `toon.ts`: `FrontOpts.parts` (torso/legs/arms/head/hair/face), `layerPivots`.
- `cast.ts`: torso = kartu utama; 5 plane anak dengan tekstur 420×700, pivot,
  z-offset, `applyTex`, `layerPose`; cache 20 bundle/aktor.
- `world.ts`: bind bundle + layer pose per frame.
- Bukti frame run 10: `episode/qc/qc-anim-v17/evidence/` (A161Dimas-11680,
  V030reaction-10720, A235Dontol-17180, A250Dontol-19600, walkDontolClose-19500,
  before-run9-*). Diff run 9 → run 10: mean 2,9–4,0 / maks 106–147 pada frame
  karakter, 2,0% piksel di frame papan tanpa aktor (`diff-run9-vs-run10.json`).
- Jujur: implementasi **layered 2.5D cutout**, bukan full 3D rig.

## 4. SFX sync

- `tools/sfx_gate6_rebuild.py`: 250 aksi → 129 berbunyi, 121 senyap wajar;
  275 event foley; 129/129 aksi punya event di `contact_frame` (langkah kaki
  mengisi window jalan dengan satu langkah di contact).
- `sfx.ogg.b64` baru: -32,3 LUFS, peak -6,3 dBFS, sha256
  `b49a9a4dacdeac39ef3abcd005e7526567db74016dd1764add11939e937da5f5`;
  ambience lama tidak diubah; tanpa musik.
- `tools/sfx_audit_v17.py` (decode OGG nyata, envelope RMS 5 ms): 129/129 lolos,
  lag median 3,3 ms, maks 31,7 ms; 6 duplikat kategori sama pada frame sama =
  A081/A082/A083 makan serentak.
- Belum: uji dengar manusia, mix ke final. Gate 6 tetap UNVERIFIED.

## 5. Audit collision & grip seluruh scene

- `tools/collision_grip_audit.py` → `collision-grip-audit-v17.json` +
  `COLLISION-GRIP-AUDIT-v17.md`: 52 scene, 250 aksi, 8 invariant, **0
  pelanggaran**, 0 ID duplikat.
- 38 aksi risiko sisa perlu cek frame: 30 kontak tanpa target tangan/prop
  eksplisit, 8 gripDots, 2 handToProp. Batas: audit level data + sampel frame,
  bukan bukti piksel seluruh 20.014 frame.

## 6. Render animatic run 10

- Run 10 `52313605536` (trigger 5, source `be5ea1e2`): **91/91 job sukses**
  (89 chunk + merge + verify-chunks).
- Release PUBLIK tag validasi: `dontol2-animatic-rcfix2d-run10`
  https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-rcfix2d-run10/dontol2-animatic.mp4
- 24.086.172 byte, sha256 `d4f2cfabb27e0f68822de84f8048e26553d9f09d31ec0f04dee3f4751cd8b4e8`,
  640×360, 30 fps, 20.014 frame, 667,133 dtk, silent.
- QC self: `episode/qc/qc-anim-v17/VERIFIER-ANIMATIC-v17.md` + 38 JPEG bukti.
- Full 1280×720 Tahap 5 dan final Tahap 8 **tidak** dirender.

## 7. Independent Gate 5 review — TERBLOKIR

Tidak ada verifier independen yang bisa dijalankan di lingkungan sesi ini:
hanya sesi implementer yang sama, tidak ada agen penilai terpisah, tidak ada
manusia penilai. Karena itu **Gate 5 tetap UNVERIFIED**; self-QC tidak
dihitung sebagai independent review. Gate 6, Gate 7 juga UNVERIFIED. Gate 8
BLOCKED. Tidak ada final 720p yang dibuat/dipublikasikan.

## 8. Status gate

| Gate | Status | Alasan |
|---|---|---|
| Gate 5 animatic | **UNVERIFIED** (self-QC PASS) | Verifier independen belum ada. |
| Gate 6 audio | **UNVERIFIED** | Sinkron sinyal 129/129; belum uji dengar; verifier belum ada. |
| Gate 7 subtitle | **UNVERIFIED** (self-check PASS) | Belum diverifikasi terpisah. |
| Gate 8 final | **BLOCKED** | Gate 5/6/7 belum PASS independen. |

## 9. Sisa masalah

1. Independent Gate 5 review belum ada → full render & final belum.
2. Layer 2.5D bukan 3D rig; `bodySide` masih satu kartu; pivot mode dinamis;
   ekspresi masih preset + kedip.
3. Uji dengar SFX dan mix final belum.
4. 38 aksi risiko sisa collision/grip belum dicek frame satu per satu.
5. Fidelity SFX generik (sintesis), belum foley nyata.
