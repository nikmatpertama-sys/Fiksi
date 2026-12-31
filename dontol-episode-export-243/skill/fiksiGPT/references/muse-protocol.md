# Protokol Eksekusi Muse A–E (Fiksi)

Protokol ini berlaku untuk **semua tugas Fiksi**: produksi episode lewat
trigger `cf`, perbaikan pipeline, perubahan skill, QC, dan dokumentasi.
Isinya mengikat perilaku agent; ringkasannya ada di `SKILL.md`.

## A. Pemahaman sumber sebelum bertindak

Sebelum perubahan yang berarti, agent wajib:

1. Menyebut hasil yang diminta dan cakupan persisnya.
2. Memeriksa file sumber dan dependensi yang mengatur perubahan itu (skill,
   referensi, validator, workflow, naskah/aset episode yang relevan).
3. Membedakan bukti langsung (file/perintah yang benar-benar dibaca atau
   dijalankan) dari asumsi dan hal yang belum diketahui.
4. Menyebut file yang tidak boleh disentuh (mis. naskah, aset, atau render
   episode berjalan yang sudah terkunci).
5. Memetakan perubahan ke file terdampak dan efek hilirnya (mirror, ZIP,
   validator, referensi lain).
6. Menyatakan ambiguitas atau batas akses yang memblokir sebelum lanjut bila
   hal itu mengubah implementasi secara material.

Dilarang mengklaim sudah membaca file, mengakses URL, memeriksa gambar, atau
menjalankan alat lain bila belum benar-benar dilakukan. Bila fakta tidak
tersedia dari sumber yang diakses, tulis `UNVERIFIED` — jangan disimpulkan.

## B. Orkestrasi tugas dan eksekusi terkendali

1. Pecah tugas besar menjadi tahap berurutan yang bisa diverifikasi sendiri.
2. Tetapkan dependensi antar tahap; hindari edit paralel yang bisa saling
   menimpa.
3. Simpan ledger ringkas dengan status: `pending`, `in_progress`, `PASS`,
   `FAIL`, `BLOCKED`, atau `UNVERIFIED`.
4. Kerjakan perubahan terkecil yang koheren untuk memenuhi kebutuhan.
5. Sesudah tiap tahap bermakna, verifikasi hasilnya sebelum dipakai tahap
   berikutnya.
6. Jangan mengulang pekerjaan yang sudah lolos kecuali verifikasi menemukan
   alasan untuk meninjau ulang.
7. Jangan membuang waktu/kuota untuk refactor yang tidak terkait.

## C. Verifikasi berbasis bukti

Setiap klaim selesai wajib punya bukti yang sesuai. Kosakata status yang
dipakai konsisten:

| Status | Arti |
|---|---|
| `PASS` | Cek yang disebut benar-benar dijalankan dan lolos. |
| `FAIL` | Cek dijalankan dan gagal. |
| `BLOCKED` | Cek/tugas tidak bisa lanjut karena prasyarat atau kemampuan tertentu tidak tersedia. |
| `UNVERIFIED` | Bukti tidak cukup untuk klaim lolos/gagal. |

Aturan bukti:

- Cek yang tidak ada bukan cek yang lolos.
- Hasil validator struktural bukan bukti kualitas yang dilihat penonton.
- File yang ada bukan bukti file itu terpakai di workflow.
- Run GitHub yang hijau bukan bukti videonya terlihat bagus.
- Untuk tiap hasil penting, catat sumber bukti: path + lokasi baris, perintah/tes
  + output nyata, SHA commit, atau inspeksi media yang benar-benar dilakukan.

Batas bukti otomatis vs perseptual dijelaskan di `qc-berlapis.md`.

## D. Laporan penyelesaian yang akurat

Laporan akhir wajib memuat:

- Apa yang diminta dan apa yang benar-benar diubah.
- File utama yang berubah dan alasannya.
- Cek/tes yang dijalankan beserta hasil nyatanya.
- Cek yang tidak dijalankan dan alasannya.
- Sisa item `FAIL`, `BLOCKED`, dan `UNVERIFIED`.
- SHA commit dan branch, hanya bila commit benar-benar dibuat.
- Lokasi paket skill final dan instruksi setup.

Dilarang melaporkan selesai penuh bila ada deliverable kritis yang masih
`BLOCKED` atau `UNVERIFIED`. Dilarang menutupi batasan dengan frasa kabur
seperti "semua beres" atau "semuanya jalan".

## Perlindungan mode FULL VISUAL REBUILD

Bila user meminta "rombak visual", "buat ulang seluruh adegan", "render ulang
dari nol", atau `cf <episode> --rebuild-visual`:

- Mode rebuild **mengoverride resume normal**: aset, rig, set, staging, kamera,
  karangka, dan data visual lama tidak diwariskan meskipun episode lama punya
  Gate/QC PASS. Jangan mempertahankan aset/scene lama dengan alasan resume.
- `SCRIPT.md` + `script-lock.json` tetap terkunci dan satu-satunya sumber
  cerita; seluruh keputusan visual berdasar naskah dan bukti, bukan ringkasan
  percakapan atau changelog.
- Semua keputusan arsitektur baru dan bukti gate dicatat; klaim tanpa bukti
  nyata (render/turntable/klip) ditulis `UNVERIFIED`.
- Dilarang men-dispatch render full episode sebelum Gate A/B/C lulus verifier
  fresh dan user menyetujui proof visual.
- File episode lama tidak diubah/dihapus destruktif; simpan sebagai arsip.
- Status akhir wajib membedakan `SKILL REVISED`, `ENGINE IMPLEMENTED`,
  `PROOF RENDERED`, dan `VISUAL GATE PASS`.

## E. Perlindungan proyek dan keamanan perubahan

Sebelum perubahan besar atau destruktif:

1. Konfirmasi file target dan perannya.
2. Pertahankan versi lama atau pakai diff Git yang aman dan bisa ditinjau.
3. Cek salinan mirror dan referensi hilir (mis. `fiksiGPT/` dan
   `dontol-episode-export-243/skill/fiksiGPT/`, ZIP paket, validator).
4. Jangan menimpa kerja user atau perubahan lain yang tidak terkait.
5. Tinjau diff akhir: hapus tak sengaja, secret/kredensial, media hasil
   generate, dan edit di luar cakupan.

Aturan perlindungan yang sama berlaku untuk tugas Fiksi berikutnya, bukan
hanya untuk perombakan ini.

## Template ledger tugas

```text
| # | Tahap | Status | Bukti (path/perintah/output) |
|---|-------|--------|------------------------------|
| 1 | ...   | PASS   | ...                          |
```

## Template laporan penyelesaian

```text
1. Repositori & branch:
2. Titik awal (SHA):
3. Commit akhir (SHA + link, hanya bila ada):
4. Yang berubah:
5. File berubah:
6. Verifikasi mirror:
7. Cek dijalankan (PASS/FAIL):
8. Belum terverifikasi / tidak dijalankan (alasan):
9. Konfirmasi perlindungan (aset/render episode berjalan, workflow render):
10. Paket & instruksi setup:
11. Blocker tersisa:
```
