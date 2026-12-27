# Verifier Animatic Dontol v14 — Gate Animatic batch 2 (terakhir)

Verifier fresh independen. Naskah `SCRIPT.md` dibaca utuh sebagai sumber
kebenaran (sha256 `c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4`,
tidak diubah). Candidate `animatic-full.mp4` diperiksa dari file sendiri:
640x360, 30 fps, 20014 frame terdekode penuh (ffprobe `nb_read_frames=20014`,
durasi 667,133 dtk).

Metode: 52 scene diperiksa urutan + frame awal/akhir; 250 aksi diperiksa
frame bukti awal→gerak→kontak/state→akhir per aksi; strip rapat 9 frame
full-res untuk aksi ambigu/target batch 2 (A118–A121, A125, A161–A167,
A169, A196, A213, A214) dan aksi sembuh batch 1 (A066, A067, A127, A139,
A173, A225); teks diperiksa full-res 640x360 (layar presentasi f53/f1986/
f14590, buku Dimas f7778/f7848, ponsel f10240/f10669, laptop Nadia f9125).
Kontak tangan tidak terlihat, prop bergerak sendiri, teks terpotong, atau
aktor tertutup dinilai FAIL. Diff grayscale 320x180 candidate lawan v13
dihitung per aksi sebagai bukti pendukung saja (median mean-abs 2,03;
perubahan visual terbesar di scene target batch 2), bukan pengganti
penilaian visual.

## Verdict

**FAIL — status BLOCKED.** Ini batch perbaikan kedua/terakhir menurut
subbagian K skill fiksiGPT. Gate Animatic tidak lolos, render full kualitas
tidak boleh dimulai, dan tidak ada batch ketiga otomatis. Kelanjutan hanya
dengan instruksi baru yang membahas blocker spesifik di bawah.

- Aksi: **243 PASS / 7 FAIL** dari 250.
- Scene: **47 PASS / 5 FAIL** dari 52. Scene gagal: S026, S033, S034,
  S035, S046.
- Urutan 52 scene/beat sesuai naskah, tidak ada scene masa depan muncul
  lebih awal, tidak ada aksi hilang/ditambah/ditukar urutan.

## Daftar FAIL (alasan + frame)

1. **A125 (S026) Dontol diam menatap dua baris layar laptop Nadia** —
   Dontol frontal kaget menatap arah kamera f9674–f9754, laptop Nadia
   kecil jauh di kiri belakang meja; tatapan diam ke dua baris layar tidak
   terbaca.
2. **A161 (S033) Dimas menempel label ke paket baju warga** — label putih
   meluncur di atas meja agen f11688–f11709 lalu hilang, tidak pernah
   sampai/menempel ke paket baju yang dipegang warga; Dimas tertutup
   warga/karung di belakang meja, kontak tangan–label–paket tidak terlihat
   f11658–f11739.
3. **A162 (S033) Dimas menggeser karung beras ke sisi meja dekat rak** —
   karung bergeser f11739–f11819 sementara tangan Dimas di sisi
   badan/tertutup karung dan warga; kontak tangan menggeser tidak
   terlihat, prop bergerak sendiri.
4. **A163 (S033) Dimas menggeser buku catatan agen ke tengah meja** —
   buku biru bergeser di atas meja f11819–f11864 dengan tangan Dimas
   bertolak pinggang, lalu kamera pergi ke Dontol/Nadia f11879–f11939;
   kontak mendorong dan hasil tengah meja menghadap Nadia/Dontol tidak
   terbaca.
5. **A165 (S034) Kamera mendekat, tulisan buku = laptop terbaca
   bergantian** — halaman depan buku f12241–f12272 terpotong lengan Nadia
   (AGN-SK…/Sep-…/total …paket; 430 tidak terbaca di buku), halaman kode
   baru f12345–f12360 "Sukamaju" terpotong tangan; catatan pindah hanya
   "Pindah 3 Nov" f12414, "sebelah balai desa" tidak terbaca utuh. Laptop
   f12316 (AGN-SKM-01 430 paket) dan f12405 (AGN-SKM-02 380 paket) jelas,
   buku tidak.
6. **A169 (S035) Dimas menumpuk paket terakhir ke rak paket** — paket
   terangkat di depan wajah Dimas f12794–f12839 dan berakhir bertumpuk di
   atas paket lain di meja, bukan di rak paket; Dimas tertutup paket,
   kontak tangan menumpuk ke rak tidak terbaca.
7. **A214 (S046) Dontol meletakkan buku kecilnya di meja** — buku di
   tangan bawah meja f16011, hilang f16031, muncul kecil di meja f16051
   dan membesar terbuka f16071–f16091 sementara tangan Dontol bertolak
   pinggang; tangan meletakkan buku tidak terlihat, prop muncul sendiri.

## Perbandingan lawan v13 (239 PASS / 11 FAIL, scene 45/52)

- Sembuh (4): A118 (grip/tangan Nadia di keyboard f9084–f9125 terlihat
  mengetik), A119 (Dontol utuh dalam frame memegang buku satu tangan
  f9042–f9077), A120 (dua baris laptop terbaca utuh full-res
  f9089/f9107/f9113/f9125: AGN-SKM-01 Sep-2 Nov 430 paket, AGN-SKM-02
  3-30 Nov 380 paket), A196 (grip/tangan Nadia di keyboard f14501–f14540
  saat grafik gabungan muncul). Scene S024 dan S041 kini PASS.
- Tetap gagal (7): A125, A161, A162, A163, A165, A169, A214.
- Regresi PASS→FAIL: **0**.

## Perbandingan lawan baseline awal v12 (234 PASS / 16 FAIL)

- Sembuh dari FAIL v12 (10): A066, A067, A118, A120, A127, A139, A166,
  A173, A196, A225. A119 yang PASS di v12, FAIL di v13, kini PASS lagi.
- Tetap gagal sejak v12 (6): A125, A161, A162, A163, A169, A214.
- Regresi sejak v12 (1): A165 PASS di v12, FAIL di v13 dan tetap FAIL di
  v14.

## Regression helper (compare-visual-qc.py, scene-lock + allowlist v14)

- Lawan baseline v13 → `regression-check-v13.txt`: **exit 1, RESULT:
  FAIL**. Candidate 243 PASS/7 FAIL, 4 aksi FAIL diperbaiki, regresi
  PASS→FAIL 0, perubahan scene-lock 265 (261 diizinkan). 4 perubahan tidak
  di-allowlist, semuanya path akar: `/action_events_sha256`, `/baseline`,
  `/story_ts_sha256`, `/world_ts_sha256`.
- Lawan baseline awal v12 → `regression-check-v12.txt`: **exit 1, RESULT:
  FAIL**. Candidate 243 PASS/7 FAIL, 10 aksi FAIL diperbaiki, regresi
  PASS→FAIL 1 (A165), perubahan scene-lock 448 (254 diizinkan), 194
  perubahan tidak di-allowlist — sebagian besar perubahan batch 1
  (S034 50, S012 36, S036 34, S048 31, S037 14, S029 13) yang memang
  tidak tercantum di allowlist v14, ditambah 4 path akar yang sama.

Hasil helper dilaporkan apa adanya; helper tidak mengubah verdict visual.

## Artefak

- `action-proof.csv` — 250 baris aksi + header.
- `scene-proof.csv` — 52 baris scene + header.
- `regression-check-v13.txt`, `regression-check-v12.txt` — output helper
  apa adanya.
- Tidak ada kode diubah, tidak ada render/perbaikan dilakukan verifier.
