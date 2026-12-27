# QC animasi penuh 1280x720 Dontol v15 (Tahap 5)

Status: **PASS (format + audit teknis + pemeriksaan visual frame bukti).**

- File: `episode/anim-v15.mp4` (tidak di-commit karena 514 MB; di-ignore
  lewat `.gitignore`), 538.371.483 byte, sha256
  `9235720a3cf7474de6d366bd78bb376088f3be87a56704a958b766b4509e4ddc`.
- Release asset publik (GitHub):
  `https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animation-v15-run4/dontol2-animation.mp4`
- Render GitHub Actions Fiksi run **52057081159** (push
  `render-request.json` trigger 4; `mode=render`, `merge_mode=animation`,
  `episode=dontol2`, `composition=Dontol2Anim`, `total_frames=20014`,
  `chunk_frames=225`, 89 chunk). Semua job chunk + merge sukses; verify-chunks
  lolos (89 chunk, 20014 frame); release asset `dontol2-animation.mp4`
  terunggah.
- Format (ffprobe, `ffprobe-full.json`): h264, **1280x720**, `30/1` fps,
  **20.014 frame**, durasi **667,133333 dtk**, tanpa audio (1 stream video
  saja; tanpa VO/SFX/ambience/subtitle/watermark — memang Tahap 5 animasi
  saja).

## Audit teknis 0,1 dtk (`full-qc-0.1s.json`)

- 6.670 bin (fps=10, skala 320x180, satu bin = 0,1 dtk).
- **0 bin hitam** (luma rata-rata < 10).
- diff median **4,17**; p99 **56,85**; pop >25 sebanyak **600** bin (cut
  pindah lokasi + glide framing dalam satu lokasi).
- Satu rentang frozen terdeteksi: **64,6–66,1 dtk** (frame 1938–1983).
  Diperiksa: itu **A027 (S005) "Kamera mendekat (close-up teks)"**, hold
  statis pada papan "Agen Sukamaju / September-November / batas sewa 750
  paket / AGN-SKM-02 380 paket" (frame 1958 diperiksa 1280x720, teks terbaca
  jelas; naskah memang menahan teks sebelum reaksi). Bukan freeze frame
  kerusakan.
- Tidak ada bin hitam/frozen lain.

## Perbandingan dengan animatic v15 yang sudah diverifikasi

`full-vs-animatic-diff.json`: 20.014 frame dibandingkan (keduanya
di-scale 160x90, blend difference, signalstats):

- mean_yavg **1,7912** (noise re-encode + beda resolusi/CRF)
- max_yavg **3,1781**
- max_ymax **39**
- jumlah frame dengan YAVG > 10: **0**

Artinya isi visual file penuh 1280x720 identik dengan animatic v15 yang
sudah lolos verifier (250/250 aksi, 52/52 scene) — tidak ada perbedaan
konten/framing yang terdeteksi.

## Pemeriksaan visual frame 1280x720 (`full/frames/`)

Frame diekstrak dari `episode/anim-v15.mp4` dan diperiksa langsung:

- `A125-two-shot-f09674.jpg` — Dontol+Nadia+laptop, Dontol mengarah ke
  laptop, tangan kiri memegang buku.
- `A125-insert-layar-f09714.jpg` — teks layar tajam: "Data Pengiriman Agen /
  AGN-SKM-01 Sep-2 Nov 430 paket / AGN-SKM-02 3-30 Nov 380 paket".
- `A135-pesan-ponsel-f10171.jpg` — pesan grup Raka terbaca tajam.
- `A161-label-paket-f11710.jpg` — label "SUKAMAJU AGN-SKM-02" menempel di
  paket, dua titik tangan di sisi label, Dimas terlihat di belakang counter.
- `A162-tangan-karung-f11779.jpg` — kedua tangan Dimas di sisi karung.
- `A163-buku-agen-f11900.jpg` — buku biru "Agen Sukamaju" di tengah meja,
  tangan Dimas di tepi buku, Dontol memegang buku kecil.
- `A165-buku-h01-f12300.jpg` — "Agen Sukamaju / AGN-SKM-01 / Sep-2 Nov /
  total 430 paket" tajam utuh.
- `A165-laptop-h01-f12260.jpg` — "AGN-SKM-01 430 paket" tajam.
- `A165-buku-h02-f12350.jpg` — "Agen Sukamaju / AGN-SKM-02 / 3-30 Nov /
  total 380 paket" tajam.
- `A165-buku-catatan-f12420.jpg` — "Catatan pindah / sebelah balai desa /
  3 November" utuh.
- `A165-laptop-catatan-f12435.jpg` — "Pindah 3 November" tajam.
- `A169-tumpuk-rak-f12810.jpg` — paket dibawa dua tangan ke rak, label paket
  terlihat.
- `A214-tangan-buku-f16075.jpg` — buku terbuka di meja dengan kedua tangan
  Dontol di halaman.
- `S001-establishing-f00000.jpg`, `S052-akhir-f20000.jpg` — pembuka/penutup
  lengkap, tokoh dan properti konsisten.
- `frame-1938/1958/1983.jpg` — bukti hold A027 (teks papan terbaca).

Tidak ada temuan visual baru pada frame bukti 1280x720.

## Catatan jujur / batas QC

- Pemeriksaan visual file penuh dilakukan pada 15+ frame bukti 1280x720
  (target + pembuka/penutup + hold A027) dan seluruh 20.014 frame diaudit
  otomatis (0 hitam, audit diff, diff vs animatic = noise). Verifier tidak
  memutar ulang 667 detik secara real-time di sesi ini; bukti kesetaraan
  dengan animatic v15 yang sudah diverifikasi per-aksi dipakai untuk 250 aksi.
- **Tahap 8 final (VO + subtitle + watermark + SFX + ambience) belum bisa
  dibuat dari export ini**: tidak ada SFX, ambience, subtitle word-aligned
  (`subtitles.ass`), atau `assets/*.b64` (logo) di export; hanya VO
  `episode/vo-final/vo-dontol-rakitan-v3.mp3`. `merge_mode=final` akan gagal
  karena aset wajib tidak ada. Jangan mengganti dengan audio/subtitle karangan.
- File animasi penuh 514 MB tidak di-commit ke git (batas 100 MB GitHub);
  tersedia di release asset publik dan lokal `episode/anim-v15.mp4`.
