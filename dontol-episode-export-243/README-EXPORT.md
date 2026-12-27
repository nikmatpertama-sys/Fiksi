# Export Project Episode Dontol — kondisi terakhir 243/250 PASS

Status: BLOCKED di Gate Animatic. Animatic v14 = 243 PASS / 7 FAIL dari 250 aksi,
47/52 scene PASS. Render full kualitas BELUM dimulai dan tidak boleh dimulai
sebelum Gate Animatic PASS. Maksimal 2 batch perbaikan dari baseline v12 sudah
habis; kelanjutan butuh instruksi baru membahas 7 blocker di DAFTAR-7-FAIL.md.

## Provenance kode (kondisi yang menghasilkan 243/250)
- Kode di remotion-project/ adalah salinan persis project lokal yang menghasilkan
  animatic v14. Hash terverifikasi lawan episode/qc/qc-anim-v14/scene-lock.json:
  - src/videos/dontol2/world.ts sha256 493292bfc1803bb57ed18bdcab9abe3b941260a417fc7a856f3d2a14db30c4d8
  - src/videos/dontol2/story.ts sha256 c77eead54e6df5040c45398d97390b58128f628ea411c05e2dc7b1009ae33055
  - script/SCRIPT.md sha256 c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4
- Commit render: 024b55112d573f2e0915478a8c7bd8bc2e9bf75f, GitHub run 51958050793,
  chunk 89/89, mode=animatic merge_mode=animatic episode=dontol2-animatic
  composition=Dontol2Anim total_frames=20014 chunk_frames=225.
- Animatic terakhir: episode/qc/qc-anim-v14/animatic-full.mp4 (640x360, 30fps,
  20014 frame, 667,133 dtk, silent).
- Riwayat: v12 baseline 234/250 -> batch1 v13 239/250 -> batch2 v14 243/250.
  Log QC semua versi ada di episode/qc/ (teks/data; animatic mp4 hanya v14).

## Isi
- script/ — SCRIPT.md (naskah lengkap, jangan dibuat ulang/direvisi), SCRIPT-BERSIH.md, script-lock.json
- remotion-project/ — source Remotion lengkap (src/, public/ aset GLB Kenney + colormap,
  scripts/, audio/), package.json + package-lock.json, remotion.config.ts, tsconfig.json.
  node_modules tidak disertakan: jalankan `npm ci` di folder ini.
- episode/animation/ — visual-execution-map, action-timeline, action-events, scene-sequence, coverage, validator
- episode/qc/qc-anim-v1..v14/ — laporan verifier, action-proof, scene-proof, regression check, scene-lock, log perbaikan
- episode/stills-v22/ — still dunia yang disetujui user (Gate 3 PASS)
- episode/vo-final/ — VO rakitan v3 yang disetujui user (mp3 + timing + sumber)
- skill/fiksiGPT/ — skill versi terakhir yang dipakai (aturan gate, validator, regression checker)
- brand-assets/ — logo Cerita Fiksi transparan asli
- DAFTAR-7-FAIL.md, SHA256SUMS.txt

## Yang sengaja tidak disertakan
node_modules, cache, hasil render anim-v1/v2/v3 lama (bukan kondisi terakhir),
stills versi lama, varian VO yang ditolak, dan semua API key/token/password/secret
(penerima menyiapkan credential sendiri bila perlu render GitHub / TTS).

## Cara lanjut untuk coding agent lain
1. Baca skill/fiksiGPT/SKILL.md dan episode/qc/qc-anim-v14/VERIFIER-ANIMATIC.md.
2. Pertahankan 243 aksi PASS; perbaiki hanya akar 7 FAIL, lokal, tanpa perubahan
   kamera/framing/layout global kecuali terbukti penyebab langsung.
3. `npm ci` di remotion-project/, render animatic, jalankan regression checker
   skill, verifier fresh seluruh 250 aksi sebelum render full.


## Catatan arsip transfer
Untuk memenuhi batas unggah 100 MB, 76 gambar referensi di `episode/stills-v22/` dikonversi dari PNG ke JPEG kualitas 92 pada resolusi asli 1280x720. File source code, naskah, aset runtime, VO, animatic v14, laporan QC, dan log lain tetap dipertahankan tanpa perubahan. Arsip sumber asli `dontol-episode-export-243.zip` tidak diubah.
