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

Langkah berikut:
- Render penuh 1280x720 Tahap 5 (mode=render, merge_mode=animation,
  composition Dontol2Anim, total_frames 20014, chunk_frames 225) lewat
  .github/workflows/render.yml (ubah render-request.json lalu push), atau
  dispatch manual. Hasil release asset publik -> simpan sebagai
  episode/anim-v15.mp4 (atau nama kanonis proyek) + QC teknis/visual.
- Tahap 8 final (merge_mode=final) BELUM bisa: export ini tidak berisi SFX,
  ambience, subtitle/word-alignment (Tahap 6/7); hanya VO
  episode/vo-final/vo-dontol-rakitan-v3.mp3. Jangan buat final tanpa aset itu.
