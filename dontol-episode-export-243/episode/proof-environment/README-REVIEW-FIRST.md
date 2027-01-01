# FIKSI — ENVIRONMENT 3D / INTEGRASI 2D / PROOF PORTRAIT (REVIEW)

Baca file ini dulu.

## Status jujur
- **Proof, bukan full episode.** Full episode tidak dirender.
- **Blender/EEVEE: UNAVAILABLE** di runtime ini (tidak ada executable `blender`, tidak ada modul `bpy`, tidak ada akses root/GPU). Set 3D tetap dibangun dengan engine three.js milik Style Kit (Ricks Clips Style Kit). **Tidak ada klaim EEVEE** dan tidak ada file `.blend`.
- **Self-QC, UNVERIFIED.** Verifier visual independen dan approval user belum ada.
- **Audio/VO/subtitle: tidak disentuh** dan tidak termasuk proof (video proof tanpa audio).
- `SCRIPT.md`, `SCRIPT-BERSIH.md`, `script-lock.json`: tidak berubah (hash di `LOCKED-FILES-SHA256.txt`).
- Renderer karakter 2D Style Kit (`rick.js`, `paint.js`, `motion.js`, `cast.js`) **tidak diubah**.

## Isi paket
- `REVIEW-INDEX.html` — galeri offline (gambar + pemutar MP4), semua path relatif, tanpa URL eksternal. Buka langsung di browser.
- `proof/stills/` — 11 still Portrait 1080×1920 (setiap shot + detail prop + integrasi).
- `proof/scene-proof/fiksi-env-proof-16s-1080x1920.mp4` — proof video 16,5 dtk, 30 fps, 495 frame, 1080×1920.
- `proof/scene-proof/contact-sheet.jpg` — 12 frame kunci.
- `proof/scene-proof/mid-shot-stills/` — versi JPG still.
- `proof/scene-proof/sequential-frames/` — frame tiap 5 frame (99 file) untuk menilai gerak.
- `project/` — source project yang bisa direproduksi (`web/`, `tools/`, `docs/`, lisensi) + `NOTE-BLENDER.md`.
- `source/` — file source yang berubah + diff terhadap commit handoff `01da764d`.
- `STYLE-MATCH-REVIEW.md` — checklist kriteria + bukti file/frame + status PASS/FAIL/UNVERIFIED.
- `REPORT.md` — laporan lengkap (pekerjaan, QA, blocker, mismatch tersisa).
- `qa/` — `QA-RAW.txt` (qa_motion.py Style Kit), `ffprobe.txt`, `metrics.json`.
- `logs/` — log render, versi tool, hasil cek Blender/EEVEE.
- `UPSTREAM-LICENSES/` — lisensi Style Kit (MIT), three.js, font.
- `MANIFEST.json`, `SHA256SUMS.txt`, `BRANCH-AND-SHA.txt`, `LOCKED-FILES-SHA256.txt`.

## Cara cek cepat
1. Buka `REVIEW-INDEX.html` di browser (offline).
2. Putar MP4 penuh dari awal ke akhir.
3. Bandingkan still dengan `STYLE-MATCH-REVIEW.md`.
4. Verifikasi integritas: `unzip -t FIKSI-RICKSCLIPS-ENVIRONMENT-EEVEE-REVIEW.zip` lalu `sha256sum -c SHA256SUMS.txt` di folder hasil ekstrak.
