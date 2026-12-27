Animatic v15 Dontol — batch lanjutan atas v14 (243 PASS / 7 FAIL, scene 47/52).
Naskah script/SCRIPT.md tidak diubah (sha256
c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4).
script/script-lock.json tidak diubah.

STATUS TERKINI (2026-12-27):
- Animatic v15 SUDAH dirender lewat GitHub Actions Fiksi run 52050270327
  (89/89 chunk, merge selesai); release asset publik
  https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v15-run3/dontol2-animatic.mp4
  disalin ke animatic-full.mp4 (23.393.778 byte; ffprobe: h264 640x360,
  30/1 fps, 20.014 frame, 667,133333 dtk, tanpa audio).
- Verifier fresh (sesi takeover, tidak menulis kode/data v15) sudah memeriksa
  frame animatic v15 dan memberi verdict PASS: action-proof.csv 250/250 PASS,
  scene-proof.csv 52/52 PASS. Detail metode, bukti frame, dan catatan ada di
  VERIFIER-ANIMATIC.md; keputusan mentah di verifier-decisions.json; frame
  bukti di evidence-v15/ (termasuk zoom dan perbandingan v14|v15).
- Regression helper compare-visual-qc.py (baseline proof v14 -> candidate proof
  v15, lock v14 -> v15, allowlist allowed-scene-changes.json): exit 0,
  Baseline 243 PASS/7 FAIL -> Candidate 250 PASS/0 FAIL, 7 FAIL fixed, 0
  regresi PASS->FAIL, 494 perubahan scene-lock (494 di-allowlist), 4 metadata
  provenance. Output: regression-check.txt.
- Validator struktural PASS (animation-contract-validator.txt; beats=7
  scenes=52 visuals=52 actions=250 holds=0 fps=30 total_frames=20014).
  Typecheck `npx tsc --noEmit` bersih.

Cara verdict dibangun:
- tools/fill-proof-v15.py membaca baseline v14 + verifier-decisions.json +
  regression-diff-v14-v15.json. Ambang material: mean_yavg >= 3.0 atau
  max_ymax >= 150 (baseline v14 di-reencode, noise ~1-2 YAVG; spike 1 frame
  di batas aksi juga dicatat). 33 aksi punya keputusan verifier eksplisit;
  aksi lain PASS baseline dengan catatan diff noise-level eksplisit.
- 7 aksi target v14 yang FAIL (A125, A161, A162, A163, A165, A169, A214)
  semuanya PASS di v15; 11 objek action-data yang berubah (A125, A160-A164,
  A165-A167, A169, A214) dan semua aksi berubah material + tetangga batas
  diperiksa visual pada frame animatic v15.

Sumber perubahan data (oleh batch implementer sebelumnya, bukan verifier):
patch-v15.py (action-events + salinan runtime), remotion-project/src/videos/
dontol2/world.ts (medan generik MotionPrim baru: stageMove, propMoves,
resetActors + window, stageHands, handToL/RFrom/To, handToL/RProp/Off,
propRotX+span, camAlt) dan story.ts (tipe medan). Tidak ada perubahan global
kamera/layout untuk 243 aksi PASS v14.

Render penuh 1280x720 Tahap 5:
- SUDAH selesai lewat GitHub Actions Fiksi run 52057081159 (mode=render,
  merge_mode=animation, 89/89 chunk + merge + verify-chunks sukses).
- Release asset publik:
  https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animation-v15-run4/dontol2-animation.mp4
  (538.371.483 byte; ffprobe: h264 1280x720, 30/1 fps, 20.014 frame,
  667,133333 dtk, tanpa audio). Disimpan lokal di episode/anim-v15.mp4
  (di-ignore git karena 514 MB).
- QC full PASS: ffprobe-full.json, full-qc-0.1s.json (0 bin hitam; diff
  median 4.17; satu hold statis 64.6-66.1 dtk = close-up teks A027, teks
  terbaca), full-vs-animatic-diff.json (20.014 frame; mean_yavg 1.7912,
  max_ymax 39, 0 frame >10 = isi identik animatic v15), 15 frame bukti
  1280x720 di full/frames/ + frame hold A027. Laporan: full/QC-full-v15.md.

Langkah berikut:
- Tahap 8 final (merge_mode=final) BELUM bisa: export ini tidak berisi SFX,
  ambience, subtitle/word-alignment (Tahap 6/7) atau logo .b64; hanya VO
  episode/vo-final/vo-dontol-rakitan-v3.mp3. Jangan buat final tanpa aset itu.
