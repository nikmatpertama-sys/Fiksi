# Verifier Animatic — fiksiGPT 5.0 B+J Putaran 9, Dontol, Animatic v12

## Verdict

**FAIL — gate ditahan.** Aksi **234 PASS / 16 FAIL dari 250**. Scene/VISUAL **41 PASS / 11 FAIL dari 52**. PASS mensyaratkan 100% V, 100% A terbaca, urutan benar, prop kontinu, dan nol temuan; syarat itu tidak terpenuhi.

Urutan 52 scene/VISUAL dan lokasi per beat benar (B01 ruang rapat Senin, B02 flashback halaman kampung, B03 rumah orang tua Senin malam, B04 meja Nadia Selasa pagi, B05 agen kampung Selasa sore lalu teras malam, B06 ruang rapat Rabu pagi, B07 rapat sebulan kemudian). Tidak ada aksi hilang/tertukar urutan antar-scene dan tidak ada aksi tambahan yang mengubah cerita; kegagalan berada di eksekusi di dalam jendela aksi: kontak tangan pada label/karung/buku agen dan paket rak, aktor tertutup/absen frame, teks laptop Nadia terpotong, dan buku kecil yang berpindah/muncul tanpa kontak terbaca.

## Metode

- `SCRIPT.md` dibaca utuh sebagai sumber kebenaran; tidak diubah (SHA-256 `c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4`, cocok validator). Skill fiksiGPT 5.0 B+J dipakai sebagai kriteria: aksi atomik harus terbaca awal → gerak → kontak/hasil → akhir; pose diam, kamera, cut, ganti state, dan teleport bukan aksi; teks/angka harus persis dan terbaca; prop state persisten dan kontinu.
- File diperiksa: `qc-anim-v12/animatic-full.mp4`, H.264 640×360, 30 fps, silent, 20.014 frame, 667,13 detik, MD5 `2911fb20a51eac98f19bd56cec1ce85c` (cocok README-v12).
- 660 frame unik diekstrak (frame bukti A001–A250 awal/gerak/kontak/akhir + awal/akhir scene + kandidat teks), disusun 50 contact sheet berlabel (5 aksi × 4 frame) dan diinspeksi visual semuanya.
- 39 aksi ambigu/gagal diperiksa ulang dengan strip rapat 8 frame merata di jendela aksinya: A018, A020, A024, A025, A049, A066, A067, A069, A098, A099, A100, A108, A118, A125, A127, A139, A152, A157, A160, A161, A162, A163, A166, A169, A171, A173, A178, A196, A200, A203, A210, A211, A214, A225, A233, A244, A247, A249, A250.
- Teks diperiksa full-res 640×360: layar B01 (f1917 terbaca Agen Sukamaju/September-November/AGN-SKM-02/380 paket/batas sewa 750 paket), buku Dimas B03 (f7778 terbaca Agen Sukamaju, SKM-01, Sep-2, total 430, bergantian kode baru dan Pindah 3 Nov), laptop Nadia (f9101 dua baris terpotong rambut di kanan, kata paket tidak utuh — A120 FAIL), ponsel (f10194 terbaca Grup Kantor — Raka: agen tutup Jumat ini, Dontol data terakhir dibereskan), buku+laptop agen (f12269 buku Agen Sukamaju, laptop AGN-SKM-01 430 paket dan AGN-SKM-02 3-30 Nov 380 paket bergantian, Pindah 3 Nov — A165 PASS), grafik gabungan (f14590 terbaca AGN-SKM-01 430 paket + AGN-SKM-02 380 paket, total 810 paket melewati batas sewa 750 paket).
- Diff intra-v12 streaming grayscale subsample 320×180 seluruh 20.013 transisi: median mean-abs 1,784; 108 transisi ≤0,05; maksimum 87,86. Diff per aksi dicatat di `action-proof.csv` sebagai bukti pendukung gerak, bukan pengganti penilaian visual. Diff antar v11↔v12 (320×180 grayscale, 20.014 frame): median 2,964; hanya 3.292 frame <0,5, jadi tidak ada aksi yang dianggap sama dengan v11 tanpa inspeksi ulang.
- Batas rig CAS tidak dihitung temuan bila gerak/kontak terbaca; melayang, salah target, aktor absen/tertutup, teleport, atau tidak terbaca pada 640×360 adalah FAIL.
- Validator struktural v12 PASS (7 beat, 52 scene, 52 visual, 250 aksi, 20.014 frame) hanya membuktikan struktur, bukan aksi tampil.

## Hitungan kategori

| Kategori | PASS | FAIL | Total |
|---|---:|---:|---:|
| ekspresi/hold | 68 | 1 | 69 |
| kontak prop | 87 | 13 | 100 |
| teks/data | 16 | 1 | 17 |
| walk | 63 | 1 | 64 |

## Hitungan beat

| Beat | PASS | FAIL | Total |
|---|---:|---:|---:|
| B01 | 36 | 0 | 36 |
| B02 | 33 | 2 | 35 |
| B03 | 37 | 0 | 37 |
| B04 | 31 | 5 | 36 |
| B05 | 28 | 6 | 34 |
| B06 | 46 | 3 | 49 |
| B07 | 23 | 0 | 23 |

Scene PASS (41): S001, S002, S003, S004, S005, S006, S007, S008, S009, S010, S011, S013, S014, S015, S016, S017, S018, S019, S020, S021, S022, S023, S025, S027, S028, S030, S031, S032, S037, S038, S039, S040, S042, S043, S044, S045, S047, S049, S050, S051, S052.

Scene FAIL (11): S012, S024, S026, S029, S033, S034, S035, S036, S041, S046, S048.

## Perbandingan dengan v11 (220 PASS / 30 FAIL, scene 34/52)

- Sembuh FAIL→PASS: **18 aksi** — A018, A020, A024, A025, A069, A150, A171, A178, A200, A203, A209, A210, A211, A233, A241, A245, A247, A250.
- Regresi PASS→FAIL (temuan baru terhadap v11): **4 aksi** — A066, A173, A214, A225.
- Tetap gagal: **12 aksi** — A067, A118, A120, A125, A127, A139, A161, A162, A163, A166, A169, A196.
- Net **+14 PASS** (220→234); scene **34→41 PASS**.

Yang sembuh: mengetuk pulpen Bu Sari kontak meja, semua menoleh Bu Sari lalu Dontol, lirikan rekan, Raka melipat tangan (A018/A020/A024/A025 — B01 kini bersih 36/36), anak kampung bubar dari pagar (A069), karung beras diletakkan di meja (A150), tutup buku + tatap ragu ke Nadia dan buku teras dipegang dua tangan (A171/A178), gaze grafik/saling pandang/Bu Sari ke Dontol dan bergantian Raka-Nadia/saling pandang kaget (A200/A203/A209/A210/A211), semua menoleh menunggu, tutup buku B07, Bu Sari mengumpulkan berkas, tepuk bahu Raka kontak, dan buku masuk saku sambil jalan keluar bareng (A233/A241/A245/A247/A250 — B07 kini bersih 23/23). Regresi baru semuanya buku/pensil kecil tanpa kontak terbaca: Dontol kecil mengambil pensil tertutup Pak Darma (A066), membaca teras buku tergeletak di bangku (A173), buku muncul di meja rapat (A214), dan menutup buku B06 tidak ditampilkan (A225).

## Pola kegagalan utama

1. **Kontak prop (13 FAIL, terbesar):** label/karung/buku agen bergerak tanpa tangan Dimas (A161–A163), paket terakhir rak absen (A169), pulpen Dontol agen absen (A166), pensil Dontol kecil tertutup (A066), buku teras/meja rapat tanpa kontak (A173/A214/A225), sampul menekuk dan jempol kolom balasan tidak terbaca (A127/A139), Nadia mengetik dan menekan tombol tanpa kontak terlihat (A118/A196).
2. **Ekspresi/gaze (1 FAIL):** sisa A125 Dontol frontal, bukan menatap dua baris laptop Nadia. Blok gaze B01/B06/B07 sembuh.
3. **Aktor absen/tertutup:** Dontol kecil menulis A067, Dontol mencatat agen A166, Dontol kecil ambil pensil A066.
4. **Teks (16/17 PASS):** sisa A120 dua baris laptop Nadia terpotong rambut, kata paket tidak utuh.
5. **Teleport/morph:** label muncul di paket tanpa ditempel (A161), karung/buku agen bergeser sendiri (A162/A163), buku kecil muncul di meja (A214) dan hilang dari meja tanpa ditutup terlihat (A225).
6. **Yang bekerja:** lokomosi/state 63/64, urutan/lokasi 52 scene, B01/B03/B07 bersih, teks layar besar/ponsel/buku-laptop agen/grafik gabungan, establishing tiap beat, serah-terima flashback, motor/helm, buka/tutup laptop dan buku di sebagian besar tempat, tepuk bahu A220/A247 kontak, kontak saku B01/B03/B06/B07.

## Daftar FAIL (16)

| ID | V | Beat | Kategori | Aktor | Verb → Target | Alasan (frame bukti di CSV) |
|---|---|---|---|---|---|---|
| A066 | V012 | B02 | kontak prop | Dontol kecil | mengambil → pensil pendek yang diserahkan bersama buku | Dontol kecil tertutup badan Pak Darma sepanjang jendela; pensil pendek merah tetap di atas buku terbuka f4778-f4826, tangan mengambil pensil tidak terbaca 640x360. |
| A067 | V012 | B02 | kontak prop | Dontol kecil | menulis → di buku kecil dengan pensil pendek tersebut | Dontol kecil tertutup Pak Darma f4826-f4866 lalu kamera ke Bu Lastri dan anak pagar f4886-f4967; menulis di buku kecil dengan pensil pendek tidak ditampilkan terbaca. |
| A118 | V024 | B04 | kontak prop | Nadia | mengetik → laptopnya | Tangan Nadia tersembunyi di belakang laptop/tepi meja f9042-f9125; gerak mengetik di keyboard tidak terbaca, teks layar muncul tanpa kontak mengetik yang terlihat. |
| A120 | V024 | B04 | teks/data | Kamera | mendekat, dua baris terbaca jelas → layar laptop Nadia | Dua baris laptop Nadia terpotong rambut Nadia di kanan f9089-f9125: terbaca AGN-SKM-01/Sep-2 Nov/430 dan AGN-SKM-02/3-30 Nov/380, kata paket dan nama Agen Sukamaju pada baris tidak terbaca utuh jelas 640x360. |
| A125 | V026 | B04 | ekspresi/hold | Dontol | diam menatap → dua baris di layar laptop Nadia | Dontol kaget frontal menatap kamera f9674-f9754, laptop Nadia di belakang kiri; tatapan diam ke dua baris layar tidak terbaca. |
| A127 | V026 | B04 | kontak prop | Dontol | menggenggam lebih erat sampai sampul menekuk sedikit → buku kecilnya (sampul cokelat) | Buku kecil miring di genggaman f9795-f9876 tetapi sampul cokelat tetap rata; menggenggam lebih erat sampai sampul menekuk sedikit tidak terbaca. |
| A139 | V029 | B04 | kontak prop | Dontol | jempol berhenti di atas kolom balasan tanpa mengetik → kolom balasan ponsel | Ponsel digenggam di samping badan f10525-f10669; jempol berhenti di atas kolom balasan tidak terlihat, area bawah layar tertutup stiker/gambar. |
| A161 | V033 | B05 | kontak prop | Dimas | menempel label → ke paket baju warga itu | Label putih muncul di atas paket baju warga f11704-f11739 tanpa tangan Dimas menempelkannya; Dimas di belakang meja, kontak tangan-label-paket tidak terbaca. |
| A162 | V033 | B05 | kontak prop | Dimas | menggeser karung beras warga paling depan → ke sisi meja dekat rak paket | Karung beras bergeser ke sisi meja dekat label f11739-f11819 tanpa kontak tangan Dimas menggesernya; tangan Dimas tidak menyentuh karung. |
| A163 | V033 | B05 | kontak prop | Dimas | menggeser buku catatan agen → dari belakang meja di samping tumpukan paket ke tengah meja menghadap Nadia dan Dontol | Buku catatan agen bergeser ke tengah meja f11819-f11939 tanpa kontak tangan Dimas mendorongnya; buku bergerak sendiri sementara tangan Dimas di meja. |
| A166 | V034 | B05 | kontak prop | Dontol | mengeluarkan pulpen dari saku dan mencatat di buku kecil → pulpen dari saku kemejanya; buku kecilnya di samping Nadia | Dontol absen/tertutup sebagian besar jendela, kamera ke Nadia/buku/laptop f12250-f12449; mengeluarkan pulpen dari saku dan mencatat di buku kecil tidak terbaca. |
| A169 | V035 | B05 | kontak prop | Dimas | menumpuk paket terakhir → ke rak paket | Paket terakhir tetap di atas meja di depan Dimas f12773-f12850; Dimas menumpuknya ke rak paket tidak terjadi. |
| A173 | V036 | B05 | walk | Dontol | duduk sendiri membaca berulang-ulang → buku kecilnya yang sudah dikeluarkan dari saku kemejanya, di teras | Dontol duduk di tepi bangku teras f13040-f13221 dengan buku kecil terbuka tergeletak di bangku di sampingnya, tidak dipegang/dibaca; membaca berulang-ulang tidak terbaca dan buku lalu berpindah ke tangan tanpa perpindahan terlihat. |
| A196 | V041 | B06 | kontak prop | Nadia | menekan tombol → laptopnya yang terbuka di depannya | Tangan Nadia tersembunyi di belakang laptop f14501-f14540; menekan tombol tidak terlihat, grafik gabungan muncul tanpa kontak. |
| A214 | V046 | B06 | kontak prop | Dontol | meletakkan buku kecilnya → di meja | Buku kecil muncul tergeletak terbuka di meja f16080-f16091 sementara Dontol tertutup profil di belakang meja; tangan meletakkan buku ke meja tidak terbaca, prop muncul tanpa kontak. |
| A225 | V048 | B06 | kontak prop | Dontol | menutup buku tulis kecil sampul cokelatnya → buku kecil di meja depannya | Buku kecil terbuka di meja f16523 lalu hilang dari meja dan Dontol berlengan terbuka f16540-f16557; gerakan menutup buku sampul cokelat tidak ditampilkan terbaca. |

## Daftar PASS (234)

A001, A002, A003, A004, A005, A006, A007, A008, A009, A010, A011, A012, A013, A014, A015, A016, A017, A018, A019, A020, A021, A022, A023, A024, A025, A026, A027, A028, A029, A030, A031, A032, A033, A034, A035, A036, A037, A038, A039, A040, A041, A042, A043, A044, A045, A046, A047, A052, A048, A049, A050, A051, A053, A054, A055, A056, A057, A058, A059, A060, A061, A062, A063, A064, A065, A068, A069, A070, A071, A072, A073, A074, A075, A076, A077, A078, A079, A080, A081, A082, A083, A084, A085, A086, A087, A088, A089, A090, A091, A092, A093, A094, A095, A096, A097, A098, A099, A100, A101, A102, A103, A104, A105, A106, A107, A108, A109, A110, A111, A112, A113, A114, A115, A116, A117, A119, A121, A122, A123, A124, A126, A128, A129, A130, A131, A132, A133, A134, A135, A136, A137, A138, A140, A141, A142, A143, A144, A145, A146, A147, A148, A149, A150, A151, A152, A153, A154, A155, A156, A157, A158, A159, A160, A164, A165, A167, A168, A170, A171, A172, A174, A175, A176, A177, A178, A179, A180, A181, A182, A183, A184, A185, A186, A187, A188, A189, A190, A191, A192, A193, A194, A195, A197, A198, A199, A200, A201, A202, A203, A204, A205, A206, A207, A208, A209, A210, A211, A212, A213, A215, A216, A217, A218, A219, A220, A221, A222, A223, A224, A226, A227, A228, A229, A230, A231, A232, A233, A234, A235, A236, A237, A238, A239, A240, A241, A242, A243, A244, A245, A246, A247, A248, A249, A250

## Kesimpulan gate

**FAIL — gate ditahan.** 16 aksi dan 11 scene belum terbukti sesuai naskah. Perbaikan prioritas: tangan Dimas pada label/karung/buku agen dan paket rak di B05 (blok terburuk, 6 FAIL), kembalikan kontak buku/pensil kecil yang regresi (A066/A173/A214/A225) tanpa merusak B01/B07 yang sudah bersih, dan sisa B04 (mengetik/teks laptop/gaze/sampul/jempol). Render final dilarang sebelum gate PASS.
