# Ledger validasi Freebuff3 — Dontol2 (branch validasi saja)

Branch: `validation/dontol-rick-clips-dadcda38`. `main` tetap
`dadcda38c3e5bd35e4d8051d58905623271acec9` (tidak disentuh, tidak di-merge).

- Perbaikan source + dokumen + workflow: commit `401915fb`
  - `world.ts` sha256 `46e7fe46bab5cf24100f6896834af4f0290d76ba471d232c93b1df628bbc8a3e`
  - `build.ts` sha256 `567a579e812e5e9ebd79927d223da868b80f6ede951052f805e0ad7f1d2c63d1`
  - `.github/workflows/render.yml` sha256 `7557c4ea27b2ce07016d00525adf1ba2abf8e582086204ab2210d42f9860ebb6`
- Trigger render animatic (hanya `render-request.json`): commit `cc02739a`
- Aset kandidat Tahap 8 + ledger ini: commit setelah `cc02739a` (lihat `git log`).
- `SCRIPT.md` / `script-lock.json` tidak diubah (sha256 SCRIPT.md
  `c5c31e93…` tetap seperti baseline).

## Tabel status

| Item | Status | Bukti / catatan |
|---|---|---|
| Poin 1 — dokumentasi & trigger selaras | **PASS** | Template skill = manual `workflow_dispatch`; varian episode = `workflow_dispatch` + push-request (`render-request.json`, branch `main` & `validation/**`). Efek samping release asset publik ditulis di komentar workflow, `GITHUB-ACTIONS-RENDER.md`, `fiksiGPT/references/github-render.md`. YAML valid (parser pyyaml, 2 file). |
| Poin 2 — A027 freeze papan | **PASS** | Akar masalah: push-in kamera director di `world.ts` jenuh di 90 frame lalu diam (1848+90=1938 → 1986). Diperbaiki: push-in berlanjut sepanjang aksi (`span = max(90, end-start)`). Bukti animatic baru: MAD RGB 320×180 frame 1939–1986 min 0,0696 (tidak beku), papan makin besar 1938→1986 dan teks terbaca. |
| Poin 3 — A161 label buram | **PASS** | Akar masalah: DOF `Bridge.tsx` mengejar target `world.updateAnim` yang mengembalikan `still.look` (titik jauh), bukan fokus kamera. Diperbaiki: `updateAnim` mengembalikan `camFocus`; tekstur `d2SingleLabel` di `build.ts` 1024×640 (2×). Bukti: teks `SUKAMAJU AGN-SKM-02` tajam di frame 11658–11739. |
| Poin 3 — S052 tanaman menutupi | **PASS** | Tanaman foreground kanan `rapatShell` dinamai `tanaman-fg-kanan`, dipindah di `setPresentasiSebulan` ke (2,95, 0, −3,45), skala 0,9. Bukti: frame 18450–20013 jalur keluar Dontol/Nadia/Raka bebas tanaman. |
| Poin 4 — peningkatan visual nyata | **PASS (terbatas)** | `shadow: true` di preset `interiorDay`, `interiorSenja`, `interiorLamp` → sinar & bayangan matahari/lampu terlihat (frame 18750, 19000, 13999, 17000); DOF focus tracking; push-in A027; label 2×; staging tanaman. Ini perbaikan sumber terukur, bukan klaim setara penuh Rick Clips. |
| Tahap 8 — VO final | **TERSEDIA / terverifikasi** | `episode/vo-final/vo-dontol-rakitan-v3.mp3`, 666,639 dtk; 89 segmen cocok persis dengan DIALOG/NARASI SCRIPT.md (0 mismatch); −21,3 LUFS, TP −0,9 dBFS. |
| Tahap 8 — word alignment | **TERSEDIA (kandidat), belum PASS** | `episode/vo-final/word-alignment.json` dari faster-whisper word_timestamps pada audio VO final: 1.413 kata, 1.342 (95,0%) timestamp langsung, 71 (5,0%) gap-fill. |
| Tahap 8 — subtitle ASS | **TERSEDIA (kandidat), Gate 7 FAIL** | `remotion-project/episodes/dontol2/subtitles.ass`: 239 frasa, 0 overlap, gaya terkunci. Cek drift energi audio: median start 0,070 dtk / end 0,051 dtk, tetapi 6 start dan 10 end >0,2 dtk → belum lolos batas 0,2 dtk. |
| Tahap 8 — SFX | **TERSEDIA (kandidat), belum terverifikasi** | `assets/sfx.ogg.b64` (sintesis numpy orisinal dari `action-events.json`): momentary maks −25,2 LUFS (≤ VO−3), peak −9,9 dBFS. Sinkron per aksi + uji dengar belum diverifikasi (Gate 6). |
| Tahap 8 — ambience | **TERSEDIA (kandidat), belum terverifikasi** | `assets/ambience.ogg.b64` (sintesis numpy orisinal per lokasi/waktu dari `scene-sequence.json`): −35,2 LUFS (≤ VO−12 = −33,3). Uji dengar belum diverifikasi (Gate 6). |
| Tahap 8 — logo/watermark | **TERSEDIA** | `brand-assets/logo-cerita-fiksi-transparent.png` (1169×1144 RGBA) → `assets/logo.png.b64`. |
| Tahap 8 — musik | **TIDAK ADA (sesuai larangan)** | Tidak ada file musik ditambahkan. |
| Tahap 8 — final MP4 | **BLOCKED / belum dibuat** | `merge_mode=final` tidak dijalankan: Gate 6/7 belum PASS. |
| Gate 5 (animatic + QC frame) | **PASS (QC mandiri); UNVERIFIED independen** | Render animatic 20.014 frame, 640×360, 30/1, silent, SHA256 `061a106f…`; 0 span beku ≥4 frame (RGB MAD<0,02); freezedetect 21 span pendek, terpanjang 0,4 dtk di 615,47 (dorongan kamera lambat saat keluar, MAD 0,03–0,08). Tidak ada verifier fresh di lingkungan ini. |
| Gate 6/7 (audio + subtitle) | **FAIL / UNVERIFIED** | Lihat baris word alignment, subtitle, SFX, ambience. |
| Gate 8 (final) | **BLOCKED** | Menunggu Gate 6/7 lolos. |

## Render

- Run: `52184367484` (run #6), https://github.com/nikmatpertama-sys/Fiksi/actions/runs/52184367484
- Commit yang dirender: `cc02739ac16233030bd03f4cc5dae859efb5a190` (source perbaikan `401915fb`)
- Animatic (release asset PUBLIK): https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-rcfix-run6/dontol2-animatic.mp4
- Metadata: h264, 640×360, 30/1 fps, 20.014 frame, 667,133 dtk, 23.902.411 byte, tanpa audio, `yuvj420p`
- SHA256: `061a106f2d6e3f8f5644a72ef5dbd6e2caaa40847de875e9ca074c8671fdacff`
- Salinan lokal: `validation/dontol-rick-clips-dadcda38/episode/validation-media/new-animatic/`

## Pemisahan status

- **Selesai:** Poin 1, Poin 2, Poin 3, Poin 4 (perbaikan sumber + bukti frame
  animatic), aset VO final, logo, pengemasan `.b64` (decode round-trip cocok
  SHA256), ledger, laporan.
- **Gagal:** Gate 7 — drift subtitle di 16 batas frasa >0,2 dtk (dari 462
  pemeriksaan batas yang bisa diukur).
- **Terblokir:** final Tahap 8 / Gate 8 (menunggu Gate 6/7). Tidak ada
  verifier fresh independen; tidak ada perangkat dengar; tidak ada alat
  forced alignment selain faster-whisper.
- **Belum terverifikasi:** Gate 6 (sinkron SFX per aksi, level per adegan,
  uji dengar SFX/ambience), verifikasi visual independen seluruh 20.014 frame
  (QC dilakukan oleh pengimplementasi sendiri dengan sampel frame + pemindaian
  beku penuh), drift subtitle terhadap audio setelah perbaikan alignment.
