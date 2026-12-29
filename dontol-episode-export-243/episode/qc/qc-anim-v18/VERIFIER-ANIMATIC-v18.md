# QC animatic v18 Dontol2 (self-QC; BUKAN verifier independen)

Status: **self-QC selesai untuk item yang diperiksa; ada 1 keluhan prioritas yang
masih FAIL (A161), 2 PARTIAL (A118, jalan/facing). Gate 5 / 6 / 7 tetap UNVERIFIED
karena verifier terpisah belum ada. Gate 8 BLOCKED.** Tidak ada klaim review
independen.

## File yang diperiksa

- Animatic lokal: `episode/qc/qc-anim-v18/animatic-full.mp4` (di-ignore git, 12.715.137 byte).
- Release asset PUBLIK (tag validasi, bukan final):
  https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v18-run14/dontol2-animatic.mp4
- GitHub Actions run 14 `52362963701`, commit source `37446a57` (trigger 7), **91/91 job sukses** (89 chunk + merge + verify-chunks).
- SHA256 `13a8837c62df482bef93265b7eca919a7553106af25d7fd1549edb780f4e8e9b`
- ffprobe: h264, 640×360, `30/1` fps, **20.014 frame**, 667,133 dtk, `yuvj420p`, tanpa audio (animatic internal silent).
- Run 12 `52349049561` (commit `776a42e7`) juga sukses: 12.712.703 byte, sha256 `dd78d68393f3da32b173a0cb06d7e60d3f634f73c17eb19c862cdf3082d3ee81`; frame run 12 dipakai untuk menemukan A161 masih tertutup sebagian, lalu data anchor diubah (v18b) dan run 14 dirender.

## Perubahan v18 yang dibuktikan frame (run 14, self-QC)

1. **Kamera statis default + kamera director hanya untuk informasi** (249→45 aksi, 266→62 segmen, −76,7% dari `v18-audit.json`).
   - Frame statis: `evidence/static-1200.jpg`, `static-150.jpg`, `static-6000.jpg`, `static-14000.jpg`, `static-17000.jpg` — framing tetap, tidak ada zoom/pan; karakter kecil karena framing statis 1,14× lebih lebar dari still Gate 3.
   - Close-up informasi: `evidence/static-2000.jpg` (Raka menunjuk layar "AGN-SKM-02 total 810 paket"), `evidence/A120-9085.jpg` (laptop "Data Pengiriman Agen: AGN-SKM-01 Sep-2 Nov 430 paket; AGN-SKM-02 3-30 Nov 380 paket" + 4 dot tangan), `evidence/A196-14520.jpg` (laptop "total 810 paket" + 2 tangan di keyboard).
   - **Penyimpangan**: A118/A120 — dua-shot medium baru tampak 9078–9083; close-up penuh mulai 9084 (2 frame setelah contact A118 9082) dan bertahan sampai 9126; contact A120 9101 tercakup. `evidence/A118-9082.jpg` (medium), `A120-9085.jpg` (close-up). A118 dicatat PARTIAL.
2. **Dip transisi lokasi/waktu**: 9 cut di data; dicek langsung: kecerahan frame 5328–5343 turun dari ~97 ke 23 tepat di frame 5335 lalu pulih 5339; `evidence/cut-5335-+0.jpg` gelap, `cut-10875-+0.jpg` gelap, `cut-12950-+4.jpg` sudah adegan teras baru, `cut-3061-+10.jpg` masih fade naskah. Status FIXED.
3. **Motor side-ride + profil samping**: `evidence/motor-5020/5050/5080/5100.jpg` — pengendara duduk di motor hijau, profil samping, roda berjari-jari utuh, tanpa clipping. FIXED.
4. **Profil saat menoleh / jalan samping**: `evidence/A045-3340/3375/3405.jpg`, `A096-7585/7595/7608.jpg`, `A193-14265/14279/14295.jpg`, `A200-14620/14644/14670.jpg` — siluet kepala/badan tidak menyempit/gepeng; tetapi aktor kecil di framing statis 640×360 sehingga pertukaran tekstur profil tidak bisa dinilai detail. PARTIAL.
5. **Jalan samping**: `evidence/walkBuLastri-13250.jpg` — Dontol melangkah dalam profil memegang buku, siluet utuh; Bu Lastri stroll depan. `walkDontol-10830/10860.jpg` ternyata hanya memperlihatkan Nadia (Dontol sudah keluar frame), `walkRaka-*`/`walkDontolClose-*` memperlihatkan posisi akhir/kelompok, bukan fase langkah. Data: 30 aktor-walk = 24 side march, 4 front stroll, 2 ride. PARTIAL.
6. **Kontak tangan-prop prioritas**:
   - A120 FIXED (`A120-9085/9101`), A196 FIXED (`A196-14508/14520/14532`), A162 FIXED (`A162-11770/11779/11795/11819`: dua tangan di sisi karung BERAS 5 kg), A169 FIXED (`A169-12760/12790/12820/12844`: tangan di paket, paket masuk rak), A214 FIXED dengan catatan (`A214-16030/16051/16080/16091`: buku terbuka diangkat lalu mendarat datar; contact 16051 buku tegak terbuka dengan dua tangan di sudut bawah).
   - A163 FIXED dengan catatan (`A163-11860/11879/11910/11939`: lengan + dot tangan di buku catatan; label sisa A161 ikut terlihat terpotong di bawah).
   - A118 PARTIAL (lihat #1).
   - **A161 FAIL** (`A161-11688/11698/11720/11735`, `A163-11879`, `A162-11779`): dengan anchor v18b, label tidak terlihat saat contact 11698; di 11720/11735 label muncul di tengah-bawah frame tetapi tepi bawahnya terpotong bingkai; di A163 baris kedua "AGN-SKM-02" terpotong; di A162 label tersisa terpotong di tepi kiri frame. Teks SUKAMAJU masih terbaca sebagian, tetapi keluhan "label bergerak tanpa kontak tangan yang jelas" belum selesai.
7. **Audit 250 aksi / 38 residual risk**: `collision-grip-audit-v18.json` 0 pelanggaran data; `RESIDUAL-RISK-v18.md` 38 baris; 8 prioritas diperiksa frame satu per satu, 30 aksi state diperiksa frame contact dalam 4 lembar kontak 320×180 (terlihat wajar; frame before/after/end belum diperiksa mata).
8. **File yang dilindungi**: `script/SCRIPT.md` sha256 `c5c31e93…afbec4`, `script/script-lock.json` sha256 `2b67cc59…2ddb36` — tidak berubah.

## Perbandingan v17 → v18 (`diff-v17-vs-v18.json`, 320×180 grayscale)

- Median mean-diff per frame 59,0 (p90 67,6); piksel >8 sangat tinggi di hampir semua scene. Penyebab utama: v17 menggerakkan kamera di 249 aksi (framing dekat terus berubah), v18 memakai framing statis lebar; ini perubahan framing yang disengaja, bukan bukti semua piksel membaik.
- Contoh frame: 5050 (motor) mean 38,1 / 78,2% piksel >8; 9082 (A118) 29,6 / 49,8%; 9085 (A120) 9,0 / 17,5%; 9101 (A120 contact) 5,5 / 14,6%; 11698 (A161) 38,6 / 65,1%; 11720 36,3 / 61,0%; 11735 39,1 / 61,7%; 11879 (A163) 17,0 / 30,7%; 12844 (A169) 9,6 / 24,9%; 14520 (A196) 7,0 / 19,9%; 16051 (A214) 12,5 / 30,4%.
- v6 → v18 (`diff-v6-vs-v18.json`) juga tersedia; scene terbesar S037/S038/S048/S049 (framing + gerak berubah).

## Yang masih belum beres / terblokir

1. **A161 FAIL** — anchor label v18b belum benar (terlalu rendah/terpotong bingkai, tidak terlihat saat contact). Perlu kalibrasi ulang (perkiraan: naikkan y +0,35–0,45 m, geser x sedikit ke kanan, majukan z) dan render/verifikasi berikutnya.
2. **A118 PARTIAL** — close-up penuh tiba 2 frame setelah contact; penyebab selisih timing kunci render belum teridentifikasi (kode kunci [9042–9077] dan [9077–9125]).
3. **Jalan/facing PARTIAL** — bukti fase langkah Dontol/Raka belum lengkap; tekstur profil tidak bisa dinilai detail di 640×360.
4. **Verifier independen tidak tersedia**; uji dengar SFX/mix belum ada. Gate 5/6/7 UNVERIFIED; Gate 8 BLOCKED; full 1280×720 Tahap 5 dan final belum dirender.
5. **Karakter tetap 2.5D layered cutout**, bukan rig 3D; `A214` contact masih memperlihatkan buku terbuka tegak sesaat.
6. Animatic run 14 lebih kecil (12,7 MB) dari v17 (24,1 MB) karena kamera jauh lebih jarang bergerak (bukan karena penurunan kualitas setelan: 640×360, 30 fps, CRF sama).
