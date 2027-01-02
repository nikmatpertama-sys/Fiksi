# FIKSI — THREE.JS MOTION FOUNDATION (PROOF PORTRAIT 1080x1920) — REVIEW

Baca file ini dulu.

## Status jujur
- **Proof, bukan episode penuh.** Hanya 12,0 dtk (360 frame, 30 fps), satu beat naskah (Beat 2 kampung). Semua gerakan berlabel **isolated motion test — bukan perubahan naskah**.
- **Three.js saja.** Blender/EEVEE tidak dipakai, tidak dicari, tidak dipasang. Tidak ada `.blend`.
- **SELF-QC / UNVERIFIED.** Tidak ada verifier independen; approval user belum ada; pemutaran penuh oleh manusia belum.
- **Audio/VO/subtitle: tidak disentuh**; video proof tanpa audio.
- `SCRIPT.md`, `SCRIPT-BERSIH.md`, `script-lock.json`: tidak berubah (hash di `LOCKED-FILES-SHA256.txt`).
- Renderer terkunci `web/rick.js`, `web/cast.js`, `web/paint.js`, `web/motion.js`: **tidak diubah** (SHA-256 identik dengan base `32edcebe`).
- Portrait/Landscape selector: tetap `PLANNED / DORMANT / NOT IMPLEMENTED`.

## Apa yang ditunjukkan proof
1. **Jalan** 3,82 m dengan 13 langkah penuh, kaki ditanam di koordinat dunia (`slideMax = 0.0 m`, `slideEvents = 0`).
2. **Multi-arah:** front, 3/4, profile, 3/4-belakang, belakang untuk Dontol kecil, Pak Darma, kidA, kidB. Berputar 180 derajat di tempat (back -> 3/4 -> profile -> 3/4 -> front) tanpa kartu menjadi garis.
3. **Berhenti + settle** (deselerasi 20 frame, bob/lean/head-tilt teredam) lalu **menggeleng** 2 siklus.
4. **Kontak tangan:** Dontol kecil menepuk karung #4 (25 frame kontak, f316-340); Pak Darma menepuk karung #6 (31 frame kontak, f320-350). Target tangan tepat di permukaan karung (rasio radius 1,000).
5. **Occlusion/skala/bayangan:** shot 2 dari luar pagar (kamera y 2,55): pagar piket menutupi kaki/badan bawah anak-anak, kedua tangan yang menepuk terlihat di atas kepala mereka, bayangan kontak + cast shadow tiap frame.
6. **Kamera tenang:** satu cut (f310); shot 1 FOV 50->33 mengikuti anak; shot 2 FOV 35->34 hampir diam.
7. **Environment P1:** karung goni membengkak berlipat + label `PADI SUKAMAJU`, keranjang anyam, kardus kraft (2 still kantor), gerbang pagar 0,7 m.

## Isi paket
- `REVIEW-INDEX.html` — galeri offline (gambar + pemutar MP4), path relatif, tanpa URL eksternal.
- `scene-proof/fiksi-motion-proof-12s-1080x1920.mp4` — proof final: H.264 High, 1080x1920, 30 fps, 360 frame, 12,0 dtk, 8.524.643 byte.
- `scene-proof/contact-sheet.jpg` — 12 frame kunci berlabel nomor frame.
- `scene-proof/sequential/f0000..f0350.jpg` — setiap 10 frame (540x960) untuk menilai gerak.
- `stills/` — 12 still PNG 1080x1920:
  - arah karakter: `motion-view-three-quarter`, `motion-view-profile`, `motion-view-back`, `motion-view-front`, `motion-view-three-quarter-back`
  - aksi: `motion-walk-profile`, `motion-contact-sack`, `motion-contact-pakdarma`, `motion-fence-kids`, `motion-wide-yard`
  - environment P1: `env-office-parcels`, `env-office-wide`
- `qa/` — `QA-MOTION-RAW.txt`, `QA-MOTION-BASELINE-RAW.txt`, `ffprobe.txt`, `decode-check.txt`, `frame-scan.json` + ringkasan, `metrics-video.json`, `metrics-motion.json`, `motion-trace.json`, `BASELINE-COMPARE.md`.
- `source/` — salinan file yang berubah/baru (`web/views.js`, `web/locomotion.js`, `web/story.js`, `web/main.js`, `tools/render.mjs`, `changes-vs-base.patch`).
- `logs/` — log render frame.
- `REPORT.md` — laporan lengkap (perubahan, QC, angka mentah, cara render ulang, keterbatasan, langkah berikut).
- `STYLE-MATCH-REVIEW.md` — checklist kriteria + bukti + status.
- `LOCKED-FILES-SHA256.txt`, `BRANCH-AND-SHA.txt`, `SHA256SUMS.txt`, `MANIFEST.json`, `UPSTREAM-LICENSES/`.

## Cara cek cepat
1. Buka `REVIEW-INDEX.html` di browser (offline).
2. Putar MP4 penuh dari awal ke akhir, perhatikan f182-248 (putar 180 + menggeleng) dan f310-359 (dua tepukan karung + pagar).
3. Bandingkan still dengan `STYLE-MATCH-REVIEW.md` dan angka di `qa/BASELINE-COMPARE.md`.
4. Verifikasi integritas: `sha256sum -c SHA256SUMS.txt` di folder ini.

## Catatan hasil QC yang perlu diketahui
- `qa_motion.py` (gate Style Kit untuk episode penuh): **2 FAIL** — `avg moving area 29.69%` (target >= 30) dan `composition change 5.98 s` (target <= 2.2; proof hanya 1 cut dalam 12 dtk), plus pull-back LOW. Metrik gerak lain PASS (moving 100%, dead 0, hard cuts 0). Tidak diklaim PASS.
- Crossfade view 1-4 frame: terlihat 1 frame "morph" abu-abu saat putaran cepat (f78, f200, f265) dan wajah ganda 2-3 frame saat jalan lambat (f64-66).
- Kontak tangan diselesaikan di proyeksi layar (slab billboard 6-7 cm di depan titik kontak untuk Dontol kecil; Pak Darma 0-1,5 cm).
