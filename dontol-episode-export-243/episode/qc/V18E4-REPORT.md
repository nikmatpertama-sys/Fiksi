# LAPORAN v18e4 — PERBAIKAN TARGET 1 (DONTOL UTUH) + STATUS GATE v18e3

Status: **perbaikan + render animatic run 20 selesai; Target 1 PASS (self-QC); Target 2 PASS (self-QC); Gate 5/6/7 UNVERIFIED; Gate 8 BLOCKED.**

Laporan ini adalah self-QC implementer, bukan verifikasi independen.

## 1. Baseline dan ruang lingkup

- Repository: `nikmatpertama-sys/Fiksi`
- Branch: `validation/dontol-rick-clips-dadcda38`
- Baseline: commit `2eeedb09` (laporan v18e3, render run 19)
- Source render baru: commit `84581110a9baa55737ba24e2f784347052b3e3e6` ("v18e4: anchor kamera statis full-body A163 agar Dontol utuh + skala label 1.85; trigger render 13")
- `main` tidak disentuh/di-merge.
- Hash yang tidak berubah:
  - `script/SCRIPT.md` `c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4`
  - `script/script-lock.json` `2b67cc594a122e9e738e75b4fa92fbbf382b65d30eb61b8973ac0b85b82ddb36`
  - `episode/animation/action-events.json` dan salinan di `remotion-project/src/videos/dontol2/animation/action-events.json` `7c3a69fed7994332f6a9212b01c02d597d2b97926543af1299153c2de4a5fb71`
- `action-events.json`, `SCRIPT.md`, `script-lock.json` tidak diubah.

## 2. Pemetaan frame 11879 ke shot/kamera

- Frame 11879 adalah contact frame aksi **A163** (S033 / V033 / B05), shot `agen-sore` (still builder `setAgenGeser`).
- Rentang A163: start 11819, contact 11879, end 11939.
- `action-events.json` A163 punya `camAlt` dua segmen:
  - seg1 11819–11848: `dist 2.9`, `who Dimas`, `who2 Dontol`, `prop buku-catatan-agen-tertutup`, `y 1.15`, `off [0.3,-0.06,0]`
  - seg2 11849–11939: `dist 2.3`, `who Dontol`, `who2 Dimas`, `prop buku-catatan-agen-tertutup`, `y 1.05`, `off [-0.55,0.02,0]`
- Di `world.ts`, `focusOf()` menghitung fokus dari rata-rata posisi `who` + `who2` + `prop` setiap frame, lalu menambah `off`.
- Pada A163, Dimas dan buku bergeser dari kiri ke kanan. Fokus kamera ikut bergeser (pan) mengikuti Dimas/buku, ditambah `off x = -0.55` yang menarik fokus ke kiri dan `dist 2.3` yang terlalu rapat.
- Akibatnya (terlihat di render): Dontol keluar frame kanan pada sekitar 11860, lalu masuk kembali terpotong di tepi kanan pada 11879–11939. Ini juga terjadi di baseline run 16/18/19; klaim v18e3 bahwa run 16 "aman" tidak benar untuk seluruh tubuh Dontol.
- Akar masalah: **konfigurasi framing A163 (`camAlt` seg2) memakai fokus rata-rata aktor/prop bergerak + offset kiri + jarak rapat**, bukan sekadar label atau DOF.

## 3. Perubahan yang dilakukan

1. `dontol-episode-export-243/remotion-project/src/videos/dontol2/world.ts`
   - Tambah field opsional `anchor` pada `CamKey`; `focusOf()` memakai anchor statis bila ada.
   - Untuk kedua segmen `camAlt` A163 (11819–11848 dan 11849–11939), kamera memakai satu anchor statis:
     - `A163_FOCUS = (0.25, 0.66, -0.95)`
     - `dist 3.0`
   - Efek: kamera A163 menjadi framing grup full-body statis: label paket di kiri, Dimas di belakang meja, Dontol dan Nadia di kanan. Seluruh tubuh Dontol (kepala sampai sepatu) dan Nadia masuk frame dengan ruang aman; tidak ada pan/geser kamera di dalam shot.
   - Frame 11819 tetap memakai kamera kunci A162 seperti baseline (pemilihan kunci pada batas start A163); mulai frame 11820 kamera A163 aktif penuh. Tidak ada perubahan urutan aksi/properti.
2. `setAgenGeser` — skala `d2SingleLabel` 1.42 → 1.85
   - Diperlukan karena framing A163 menjadi lebih lebar; skala ini menjaga `SUKAMAJU` dan `AGN-SKM-02` tetap terbaca di 640×360. Desain label v18e3 (dua baris, tebal, kontras tinggi) dan `nearScale 0.2` untuk A163 11849–11939 dipertahankan.
   - Tidak mengubah `action-events.json`.
3. `dontol-episode-export-243/render-request.json`: `trigger` 12 → 13; `release_tag` tetap `dontol2-animatic-v18e3` (release run 20 menjadi `dontol2-animatic-v18e3-run20`).

Yang dipertahankan: Target 2 guard visibility `effStill === 5` (label/laptop) tidak diubah; blur latar (`cInf`) tidak diubah; `action-events.json`, `SCRIPT.md`, `script-lock.json` tidak diubah.

## 4. Render run 20

- Workflow run `52784259898` (run number 20), branch `validation/dontol-rick-clips-dadcda38`, source `84581110`, trigger 13.
- Status: **completed / success**, **91/91 job sukses** (job 60 sempat lama di langkah install apt, lalu selesai), `created_at 2026-12-30T15:46:57Z`, `updated_at 2026-12-30T16:48:15Z`.
- Release: `dontol2-animatic-v18e3-run20` — https://github.com/nikmatpertama-sys/Fiksi/releases/tag/dontol2-animatic-v18e3-run20
- MP4: https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v18e3-run20/dontol2-animatic.mp4
- Ukuran 12.625.695 byte; SHA256 `4505e05757fed579465046313f4f8e7e400be7ee2f2c49b7d5ec547c65eff46c`; 640×360, h264 yuvj420p, 30 fps, 20.014 frame, durasi 667,133 dtk, silent.
- Metadata: `episode/qc/qc-anim-v18e4/ffprobe-v18e4.json`.

## 5. Hasil Target 1 — framing A163 + label 11879

Status: **PASS (self-QC)** berdasarkan frame MP4 run 20 yang diekstrak ke `episode/qc/qc-anim-v18e4/evidence-ci/`.

- Frame yang diperiksa dari MP4 run 20: `11819`, `11825`, `11830`, `11840`, `11848`, `11849`, `11850`, `11853`, `11856`, `11860`, `11870`, `11879`, `11890`, `11900`, `11910`, `11920`, `11930`, `11939`.
- **Frame 11879** (`evidence-ci/A163-11879.png` + `label-11879-zoom5x.png` + `A163-11879-right2x.png`):
  - Dontol terlihat utuh dari kepala sampai sepatu; seluruh badan dan lengannya di dalam frame; ada ruang aman lebar dari tepi kanan (Dontol berdiri di tengah-kanan, Nadia di kanan).
  - Nadia juga utuh di dalam frame dengan margin kanan ±4% lebar frame (~25–30 px).
  - Dimas (topi merah) terlihat di belakang meja; tangan/oranye dan buku catatan biru terlihat pada aksi geser.
  - Label paket kiri terbaca: `SUKAMAJU` jelas, `AGN-SKM-02` terbaca (lebih lembut karena kompresi h264 640×360).
  - Tidak ada clipping Dontol di tepi kanan; tidak ada tabrakan/objek rusak baru yang terlihat.
- **Kontinuitas shot**: dari 11820 sampai 11939 kamera memakai anchor dan jarak yang sama (tidak ada pan/zoom/geser mendadak). Perbedaan antar-frame adalah gerak aktor/buku sesuai aksi. Frame 11819 identik dengan run 19 (kamera A162 pada batas start, seperti baseline).
- **Perbandingan run 16 / 18 / 19 / 20**: `evidence/compare-11849-11939-run16-run18-run19-v18e4.png` dan `evidence-ci/compare-11849-11939-run16-run18-run19-run20.png` — run 16/18/19 memperlihatkan Dontol terpotong di tepi kanan; run 20 memperlihatkan seluruh tubuh Dontol dan Nadia utuh.
- Bukti lokal (still dari source yang sama, commit `84581110`): `evidence/local-A163-*.png`.

Catatan kecil: framing full-body membuat papan latar `AGEN SUKAMAJU` di bagian atas frame terpotong; ini latar, bukan tokoh/teks wajib aksi, dan merupakan konsekuensi langsung dari memasukkan seluruh tubuh Dontol ke frame. Tidak ada aksi atau teks wajib yang hilang.

## 6. Hasil Target 2 — label peek 12080–12105

Status: **PASS (self-QC)** — tidak ada regresi visual.

- Diperiksa dari MP4 run 20: `12080`, `12085`, `12088`, `12090`, `12094`, `12097`, `12100`, `12105`.
- Pada 12088, 12090, 12094, 12097, 12100, 12105: tidak ada kartu putih/label di belakang bahu/lengan Nadia; buku `AGN-SKM-01` tetap tampil; staging Nadia/Dontol tidak berubah.
- Guard visibility v18e `effStill === 5` tidak diubah maupun dilepas.
- Diff piksel run 19 → run 20 pada rentang ini hanya berupa variasi kompresi kecil (mean selisih skala abu-abu 2,7–4,5; frame 12094–12105 tetap bersih secara visual). Tidak ada perubahan komposisi/objek.
- Bukti: `evidence-ci/peek-*.png`, `evidence-ci/regression-contact-sheet.png`.

## 7. Regresi, TypeScript, kontrak

- `npx tsc --noEmit`: **exit 0**.
- Validator kontrak animasi: **PASS** (`script_sha256=c5c31e93…bec4`, beats=7, scenes=52, visuals=52, actions=250, holds=0, fps=30, total_frames=20014).
- `SCRIPT.md`, `script-lock.json`, `action-events.json` (dua salinan): hash tidak berubah.
- Diff animatic run 19 → run 20 (320×180 grayscale): **263/20014 frame** berubah (ambang >8% piksel), median mean-abs-diff 0,963. Klaster utama **11820–11955** (136 frame) = perubahan kamera A163 + skala label; klaster lain kecil (2–12 frame) tersebar, terutama variasi encoding/kompresi. Sampel visual semua klaster ada di `evidence-ci/regression-clusters-contact-sheet.png`: tidak terlihat tabrakan, karakter hilang, atau objek rusak.
- A161 (11698/11720/11735), A162 (11779), wide 12087, A165 12120/12121, A167 12500 diperiksa; tidak ada regresi yang terlihat. Diff terukur pada rentang A161/A162 tidak mencatat perubahan >8%.
- Bukti: `episode/qc/qc-anim-v18e4/diff-v18e3-vs-v18e4.json`, `evidence-ci/`.

## 8. Pemeriksaan definisi gate dan status

Definisi resmi dibaca dari `skill/fiksiGPT/SKILL.md` (Gate 5 sekitar baris 4835–4975 & 5467; Tahap 6/Gate 6 baris 5748–5880; Tahap 7/Gate 7 baris 5882–6080; aturan verifier fresh baris 65–73 & 780–930) dan `remotion-project/scripts/merge-final.sh` (guard fail-closed).

| Gate | Status | Dasar/bukti | Persyaratan yang belum terpenuhi |
|---|---|---|---|
| Target 1 | **PASS (self-QC)** | Frame run 20: A163 11819–11939, 11879 full-body, label terbaca | Bukan verifier independen |
| Target 2 | **PASS (self-QC)** | Frame run 20: 12088–12105 bersih | Bukan verifier independen |
| Gate 5 — Independent Verifier | **UNVERIFIED** | Self-QC implementer sudah ada; verifier independen tidak tersedia di environment ini | Wajib verifier fresh non-implementer yang membaca ulang `SCRIPT.md` dan menonton seluruh animatic full; implementer dilarang mengisi PASS |
| Gate 6 — SFX/ambience | **UNVERIFIED** | Audit SFX v17: 129/129 onset pass; ambience/SFX/VO `.b64` ada; tanpa musik | Wajib uji dengar mix penuh, stem mix `audio/mix-v<N>.ogg`, tabel level per adegan, loudness mix −15±1 LUFS/true peak ≤−1,3 dBTP, catatan sumber/lisensi; belum ada mix final/uji dengar; SFX/ambience hanya diuji sinyal |
| Gate 7 — Subtitle/watermark | **UNVERIFIED** | `episodes/dontol2/subtitles.ass` ada dengan style terkunci; `alignment-report-v16.json` self-check PASS; logo transparan ada | Wajib verifier independen, cek drift langsung lawan audio oleh verifier, still komposit terbakar per lokasi/kondisi cahaya untuk subtitle+watermark; belum diverifikasi independen |
| Gate 8 — Final 1280×720 | **BLOCKED** | `merge-final.sh` fail-closed menolak `merge_mode=final` bila Gate 5/6/7 bukan PASS dengan verifier terpisah + hash input cocok | Gate 5/6/7 belum PASS; final 1280×720 tidak dirender dan tidak diklaim |

Tidak ada gate yang dipaksakan PASS. Gate 8 tetap BLOCKED sampai prasyarat terpenuhi.

## 9. Daftar file berubah

Kode:
- `dontol-episode-export-243/remotion-project/src/videos/dontol2/world.ts`
- `dontol-episode-export-243/render-request.json`

QC/dokumen:
- `dontol-episode-export-243/episode/qc/qc-anim-v18e4/` (evidence, evidence-ci, ffprobe, diff)
- `dontol-episode-export-243/tools/qc_anim_v18e4.py`
- `dontol-episode-export-243/episode/qc/V18E4-REPORT.md`
- `dontol-episode-export-243/GITHUB-ACTIONS-RENDER.md`

## 10. Branch dan commit

- Branch: `validation/dontol-rick-clips-dadcda38`
- Commit source/trigger: `84581110a9baa55737ba24e2f784347052b3e3e6`
- Commit laporan/bukti: lihat commit terakhir branch setelah laporan ini di-push.
- `main` tidak disentuh.
