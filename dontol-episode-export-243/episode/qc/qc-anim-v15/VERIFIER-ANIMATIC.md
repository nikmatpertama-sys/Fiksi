# Verifier Animatic Dontol v15 — candidate batch lanjutan

Status: **BELUM DIPUTUSKAN (menunggu verifier fresh).** Implementer tidak
menilai PASS/FAIL. File ini hanya menyiapkan bahan; verifier fresh
independen wajib menonton animatic full (atau minimal seluruh frame bukti
7 aksi target + scene tetangga) dan mengisi `action-proof.csv` /
`scene-proof.csv` sendiri.

Naskah sumber kebenaran: `script/SCRIPT.md` (sha256
c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4, tidak
diubah). Baseline verdict sebelumnya: `qc-anim-v14/VERIFIER-ANIMATIC.md`
(243 PASS / 7 FAIL; FAIL A125, A161, A162, A163, A165, A169, A214; scene
gagal S026, S033, S034, S035, S046).

## Yang harus dinilai verifier fresh (7 aksi target)

1. A125 (S026, f9674–f9754): Dontol menoleh dua baris layar laptop Nadia.
   Bukti v15: `evidence/A125-f09714.jpg` (insert layar terbaca: Data
   Pengiriman Agen / AGN-SKM-01 / Sep-2 Nov: 430 paket / AGN-SKM-02 /
   3-30 Nov: 380 paket), f09690 (two-shot Dontol+laptop).
2. A161 (S033, f11699–f11818): Dimas menempel label ke paket baju warga.
   Bukti v15: lihat evidence/A161-*.jpg (dibuat dari render akhir).
3. A162 (S033, f11739–f11818): Dimas menggeser karung beras ke sisi rak.
   Bukti v15: `evidence/A162-f11780.jpg` (dua tangan di atas karung).
4. A163 (S033, f11819–f11939): Dimas menggeser buku agen ke Dontol, Dontol
   membaca judul "Agen Sukamaju". Bukti v15: evidence/A163-*.jpg.
5. A165 (S034, f12094–f12449): teks buku=laptop terbaca bergantian.
   Bukti v15: `A165-buku-h01-f12210/12300.jpg`,
   `A165-laptop-h01-f12260/12320.jpg`, `A165-buku-h02-f12350.jpg`,
   `A165-laptop-catatan-f12435.jpg`, f12360/f12390/f12420/f12445.
6. A169 (S035, f12760–f12850): Dimas menumpuk paket terakhir ke rak.
   Bukti v15: `evidence/A169-f12785.jpg`, `evidence/A169-f12805.jpg`.
7. A214 (S046, f16011–f16091): Dontol meletakkan buku kecil di meja, tangan
   di buku. Bukti v15: `evidence/A214-f16075.jpg`, `evidence/A214-f16091.jpg`.

Aksi yang harus dipastikan tidak regresi (PASS v14): semua 243, terutama
A160, A164, A166, A167 (touched pendukung), A118 A119 A120 A196 A066 A067
A127 A139 A166 A173 A225 (sembuh).

## Belum tersedia

- `animatic-full.mp4` v15: belum dirender (aturan skill: render full hanya
  setelah gate animatic PASS oleh verifier fresh; tidak ada GitHub Actions;
  render lokal lambat). Baseline `qc-anim-v14/animatic-full.mp4` tetap ada.
- Verdict, action-proof.csv, scene-proof.csv: kosong untuk diisi verifier.
