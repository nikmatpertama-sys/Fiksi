# Verifier Animatic Dontol v15 — keputusan verifier fresh

Status: **PASS — 250/250 aksi PASS, 52/52 scene PASS.**

- Verifier: sesi takeover Freebuff (fresh verifier; tidak menulis kode/data v15,
  hanya tool QC, workflow CI, dan verifikasi).
- Tanggal: 2026-12-27.
- Sumber kebenaran: `script/SCRIPT.md` (sha256
  `c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4`, tidak
  diubah). Baseline pembanding: `qc-anim-v14/VERIFIER-ANIMATIC.md`
  (243 PASS / 7 FAIL).
- Media yang diverifikasi: animatic v15 penuh hasil render GitHub Actions run
  `52050270327` (release `dontol2-animatic-v15-run3`), file lokal
  `animatic-full.mp4` (23.393.778 byte; ffprobe: h264, 640x360, 30/1 fps,
  20.014 frame, 667,133333 detik, tanpa audio). ffprobe tersimpan di
  `ffprobe-v15.json`.

## Metode

1. Frame animatic v15 diekstrak langsung dari `animatic-full.mp4` (bukan still
   terpisah) ke `evidence-v15/` (215 JPEG, termasuk crop zoom dan perbandingan
   v14|v15 di `evidence-v15/compare/`).
2. Semua **7 aksi target** diperiksa visual pada beberapa titik frame
   (awal/tengah/kontak/akhir): A125, A161, A162, A163, A165, A169, A214.
3. Semua **aksi yang berubah material** v14→v15 (mean_yavg >= 3.0 atau
   max_ymax >= 150 pada `regression-diff-v14-v15.json`) diperiksa visual:
   22 aksi material (7 target + pendukung A126–A128, A133–A137, A160, A164,
   A166–A168, A170–A171, A213) dan 11 aksi dengan spike 1 frame di batas aksi
   (A129–A130, A177–A179, A215–A216, A221–A223).
4. Aksi lain (PASS di v14) memakai verdict baseline + audit frame-diff: semua
   perbedaannya noise re-encode/batas aksi (mean_yavg < 3.0 dan max_ymax < 150),
   bukan perubahan material. Verifier tidak mengklaim menonton kontinu 20.014
   frame; cakupan di atas adalah seluruh aksi target dan seluruh aksi berubah
   material + tetangga batasnya.
5. `tools/fill-proof-v15.py` membangun `action-proof.csv` dan `scene-proof.csv`
   dari baseline v14 + `verifier-decisions.json` + diff; skrip error bila ada
   aksi FAIL baseline atau aksi berubah material tanpa keputusan verifier.

## Hasil 7 aksi target (semua PASS)

1. **A125 (S026) Dontol menatap dua baris layar laptop Nadia** — PASS.
   f09674/f09690/f09740/f09754 two-shot Dontol+Nadia+laptop, Dontol (rotY
   -0.5) mengarah ke laptop sambil tangan kiri memegang buku; f09714/f09725
   insert layar terbaca utuh: "Data Pengiriman Agen / AGN-SKM-01 Sep-2 Nov
   430 paket / AGN-SKM-02 3-30 Nov 380 paket". Tidak ada pena/lengan Nadia
   menutupi layar.
2. **A161 (S033) Dimas menempel label ke paket baju warga** — PASS.
   f11658–f11739 label "SUKAMAJU AGN-SKM-02" menempel di muka paket baju
   (extra:22) dan tetap ada sampai akhir; gripDot/tangan tampak di kedua sisi
   label; Dimas (topi merah) terlihat di belakang counter; label tidak lagi
   meluncur/hilang.
3. **A162 (S033) Dimas menggeser karung beras ke sisi rak** — PASS.
   f11760–f11819 kedua lengan Dimas terulur ke sisi karung dengan gripDot;
   karung bergeser bersama tangan ke sisi kiri dekat rak, tidak bergerak
   sendiri.
4. **A163 (S033) Dimas menggeser buku agen ke tengah meja** — PASS.
   f11880–f11939 buku biru "Agen Sukamaju" di tengah-kiri meja, tidak
   tertutup Dontol/paket; gripDot/tangan Dimas menempel di tepi buku dan ikut
   menggeser; Dontol di kanan memegang buku kecil "Catatan 430+380"; buku
   menghadap Nadia/Dontol dan judul terbaca.
5. **A165 (S034) teks buku = laptop terbaca bergantian** — PASS.
   Buku h01 f12281/f12300 "Agen Sukamaju / AGN-SKM-01 / Sep-2 Nov / total
   430 paket" + laptop f12260/f12320 "AGN-SKM-01 430 paket"; buku h02
   f12333/f12350/f12360 "Agen Sukamaju / AGN-SKM-02 / 3-30 Nov / total 380
   paket" + laptop f12373/f12390 "AGN-SKM-02 380 paket"; catatan pindah
   f12420/f12431 "Catatan pindah / sebelah balai desa / 3 November" + laptop
   f12435 "Pindah 3 November"; f12442–f12449 kembali close-up Dontol menulis.
   Semua teks terbaca utuh tanpa lengan/pena menutupi.
6. **A169 (S035) Dimas menumpuk paket terakhir ke rak** — PASS.
   f12785–f12850 paket dibawa dengan dua tangan (gripDot di kedua sisi paket
   f12805/f12810), berjalan ke rak, dan berakhir tertumpuk di rak paket
   (bukan di meja); tangan Dimas terlihat di dekat paket/rak f12850.
7. **A214 (S046) Dontol meletakkan buku kecil di meja** — PASS.
   f16011–f16063 buku kecil terbuka di tangan turun ke meja (tidak hilang/
   membesar), swap ke buku-kecil-meja pada f16063; f16064–f16090 kedua tangan
   tetap di buku (lengan turun ke halaman, gripDot di buku); buku tetap
   ukuran/posisi normal di meja. Catatan jujur: f16091 adalah frame batas ke
   A215 (tangan mulai naik, gripDot sisa A214 masih tampak 1 frame); f16092
   sudah bersih. Artefak 1 frame batas ini dicatat, tidak membatalkan perbaikan
   A214 yang berlangsung f16011–f16090.

## Aksi pendukung / berubah material (semua PASS)

- A126–A128: kontinuitas A125, Dontol menahan napas/menggenggam buku/bahu
  tegang, tanpa regresi.
- A129–A130: diff hanya frame batas; visual normal.
- A133–A137: ponsel bergetar/keluar, pesan grup Raka terbaca, Nadia
  mencondong, wajah Dontol tegang. Dontol tampil penuh di v15 (di v14 hanya
  profil tipis; lihat `evidence-v15/compare/cmp-10125.jpg`).
- A160: warga beras (extra:21) menyingkir ke sudut rak; Dimas mengambil label;
  label/prop utuh.
- A164: tangan kiri Nadia di sudut halaman buku agen (f12281/f12333/f12373),
  halaman berganti h01→h02→catatan; Dontol menulis buku kecil.
- A166: Dontol menulis dengan pulpen biru di buku kecil (f12230/f12445);
  close-up buku agen f12308 tetap terbaca, lengan/pena hanya di tepi kiri.
- A167–A168: Dimas melayani warga berikutnya; antrean berkurang; transisi ke
  A169 mulus.
- A170–A171: pulpen masuk saku; buku kecil ditutup; Dontol menatap ragu.
- A213, A215, A216: transisi duduk, tangan gemetar, Nadia tersenyum; visual
  normal.
- A177–A179, A221–A223: diff hanya frame batas/noise; visual normal.

## Bukti kuantitatif

- `regression-diff-v14-v15.json`: 20.014 frame dibandingkan; 14.971 frame
  ber-diff pada ambang noise; 22 aksi material + 11 aksi spike batas (lihat
  metode). Action data yang berbeda v14→v15 hanya 11 objek: A125, A160,
  A161, A162, A163, A164, A165, A166, A167, A169, A214 (perubahan kode
  world.ts + camera/pose).
- `regression-check.txt`: `compare-visual-qc.py` baseline proof v14 →
  candidate proof v15, lock v14 → v15, allowlist v15:
  **Baseline 243 PASS/7 FAIL → Candidate 250 PASS/0 FAIL; 7 FAIL fixed;
  0 regresi PASS→FAIL; 494 perubahan scene-lock, 494 di-allowlist; 4 metadata
  provenance; RESULT: PASS.**

## Artefak

- `action-proof.csv` (250 baris data, semua PASS) dan `scene-proof.csv`
  (52 baris data, semua PASS).
- `verifier-decisions.json` (33 keputusan aksi + 11 scene, bukti frame dan
  alasan).
- `evidence-v15/` (frame bukti + zoom + `compare/`).
- `regression-check.txt`, `regression-diff-v14-v15.json`, `ffprobe-v15.json`.
- `animatic-full.mp4` (animatic v15 640x360 dari release run3).
- `README-v15.txt`, `failure-clusters.md`.

## Konsekuensi

Gate Animatic v15 **PASS**. Render penuh 1280x720 (Tahap 5, `mode=render`,
`merge_mode=animation`) boleh dipicu. File final Tahap 8 (`merge_mode=final`)
belum bisa dibuat karena export ini tidak berisi aset Tahap 6/7 (SFX,
ambience, subtitle/word-alignment) — hanya VO
`episode/vo-final/vo-dontol-rakitan-v3.mp3`.
