# Export Project Episode Dontol — kondisi terakhir v15 (250/250 PASS)

Status: **Gate Animatic v15 PASS (250/250 aksi PASS, 52/52 scene PASS).**
Render penuh 1280x720 Tahap 5 (`mode=render`, `merge_mode=animation`) sudah
dipicu lewat GitHub Actions Fiksi run **52057081159** (push
`render-request.json` trigger 4, `release_tag=dontol2-animation-v15`,
20014 frame, 89 chunk @225, halaman rilis publik:
`https://github.com/nikmatpertama-sys/Fiksi/releases/tag/dontol2-animation-v15-run4`).
File final Tahap 8 (`merge_mode=final`) belum dibuat karena export ini tidak
berisi aset Tahap 6/7 (SFX, ambience, subtitle/word-alignment); hanya VO
`episode/vo-final/vo-dontol-rakitan-v3.mp3`.

## Provenance kode v15
- Kode di `remotion-project/` adalah source v15 (perbaikan 7 FAIL tanpa
  perubahan global kamera/layout). Perubahan data aksi lewat `patch-v15.py`
  (11 objek aksi berubah: A125, A160–A164, A165–A167, A169, A214) dan kode
  `src/videos/dontol2/world.ts` + `story.ts` (medan generik MotionPrim baru).
- `script/SCRIPT.md` tidak diubah: sha256
  `c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4`;
  `script/script-lock.json` tidak diubah.
- Validator struktural PASS (`animation-contract-validator.txt`: beats=7
  scenes=52 visuals=52 actions=250 holds=0 fps=30 total_frames=20014);
  `npx tsc --noEmit` bersih.
- Animatic v15 dirender GitHub Actions Fiksi run `52050270327` (release
  `dontol2-animatic-v15-run3`, 89/89 chunk, merge selesai); file lokal
  `episode/qc/qc-anim-v15/animatic-full.mp4` (640x360, 30 fps, 20014 frame,
  667,133 dtk, silent; 23.393.778 byte).
- Verifier fresh (sesi takeover Freebuff) memeriksa frame animatic v15 untuk
  7 aksi target + semua aksi berubah material + tetangga batas, mengisi
  `action-proof.csv` (250 PASS) dan `scene-proof.csv` (52 PASS), serta
  regression checker PASS (0 regresi, 7 FAIL fixed, 494 perubahan scene-lock
  di-allowlist). Bukti: `episode/qc/qc-anim-v15/VERIFIER-ANIMATIC.md`,
  `verifier-decisions.json`, `evidence-v15/` (215 JPEG), `regression-check.txt`,
  `regression-diff-v14-v15.json`, `ffprobe-v15.json`.
- Riwayat: v12 baseline 234/250 -> batch1 v13 239/250 -> batch2 v14 243/250
  -> batch lanjutan v15 250/250.

## Isi
- `script/` — SCRIPT.md (naskah lengkap, jangan dibuat ulang/direvisi), SCRIPT-BERSIH.md, script-lock.json
- `remotion-project/` — source Remotion lengkap (src/, public/ aset GLB Kenney + colormap,
  scripts/, audio/), package.json + package-lock.json, remotion.config.ts, tsconfig.json.
  node_modules tidak disertakan: jalankan `npm ci` di folder ini.
- `episode/animation/` — visual-execution-map, action-timeline, action-events, scene-sequence, coverage, validator
- `episode/qc/qc-anim-v1..v15/` — laporan verifier, action-proof, scene-proof, regression check, scene-lock, log perbaikan
- `episode/stills-v22/` — still dunia yang disetujui user (Gate 3 PASS)
- `episode/vo-final/` — VO rakitan v3 yang disetujui user (mp3 + timing + sumber)
- `.github/workflows/render.yml` — workflow GitHub Actions dari template skill Fiksi
  (prepare + matrix chunk + verify + merge + release asset publik; dipicu
  `workflow_dispatch` atau push `dontol-episode-export-243/render-request.json`)
- `GITHUB-ACTIONS-RENDER.md` — dokumentasi alur render/pemicu/progress
- `skill/fiksiGPT/` — skill versi terakhir yang dipakai (aturan gate, validator,
  regression checker, template GitHub render, runbook `cf`)
- `brand-assets/` — logo Cerita Fiksi transparan asli
- `DAFTAR-7-FAIL.md`, `SHA256SUMS.txt` (file lama; status v15 ada di README ini)

## Yang sengaja tidak disertakan
node_modules, cache, hasil render anim-v1/v2/v3/v13/v14 lama (bukan kondisi
terakhir; sumber/report ada), stills versi lama, varian VO yang ditolak, dan
semua API key/token/password/secret (penerima menyiapkan credential sendiri
bila perlu render GitHub / TTS).

## Cara lanjut untuk coding agent lain
1. Baca skill/fiksiGPT/SKILL.md (termasuk runbook trigger "cf" Tahap 1–9)
   dan episode/qc/qc-anim-v15/VERIFIER-ANIMATIC.md.
2. Pertahankan 250 aksi PASS; validasi dengan
   `skill/fiksiGPT/references/compare-visual-qc.py` dan validator kontrak.
3. Render berikutnya lewat `.github/workflows/render.yml` (ubah
   `render-request.json` lalu push, atau dispatch manual) dan unduh release
   asset publik; jangan paksa render 20.014 frame di sandbox Cloud.
4. Untuk Tahap 8 final, siapkan aset Tahap 6/7 yang belum ada di export ini
   (SFX, ambience, subtitle word-aligned `subtitles.ass`, `assets/*.b64`,
   logo) lalu pakai `mode=render`, `merge_mode=final`.

## Catatan arsip transfer
Untuk memenuhi batas unggah 100 MB, 76 gambar referensi di `episode/stills-v22/` dikonversi dari PNG ke JPEG kualitas 92 pada resolusi asli 1280x720. File source code, naskah, aset runtime, VO, animatic v14/v15, laporan QC, dan log lain tetap dipertahankan tanpa perubahan. Arsip sumber asli `dontol-episode-export-243.zip` tidak diubah.
