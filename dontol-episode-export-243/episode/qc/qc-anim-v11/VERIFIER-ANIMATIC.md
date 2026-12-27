# Verifier Animatic — fiksiGPT 5.0 B+J Putaran 8, Dontol, Animatic v11

## Verdict

**FAIL — gate ditahan.** Aksi **220 PASS / 30 FAIL dari 250**. Scene/VISUAL **34 PASS / 18 FAIL dari 52**. PASS mensyaratkan 100% V, 100% A terbaca, urutan benar, prop kontinu, dan nol temuan; syarat itu tidak terpenuhi.

Urutan 52 scene/VISUAL dan lokasi per beat benar (B01 ruang rapat Senin, B02 flashback halaman kampung, B03 rumah orang tua Senin malam, B04 meja Nadia Selasa pagi, B05 agen kampung Selasa sore lalu teras malam, B06 ruang rapat Rabu pagi, B07 rapat sebulan kemudian). Tidak ada aksi hilang/tertukar urutan antar-scene dan tidak ada aksi tambahan yang mengubah cerita; kegagalan berada di eksekusi di dalam jendela aksi: kontak tangan Dimas pada label/karung/buku agen, gaze frontal/wide, aktor absen frame karena kamera pindah, dan buku akhir tidak masuk saku.

## Metode

- `SCRIPT.md` dibaca utuh sebagai sumber kebenaran; tidak diubah (SHA-256 `c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4`, cocok validator). Skill fiksiGPT 5.0 B+J dipakai sebagai kriteria: aksi atomik harus terbaca awal → gerak → kontak/hasil → akhir; pose diam, kamera, cut, ganti state, dan teleport bukan aksi; teks/angka harus persis dan terbaca; prop state persisten dan kontinu.
- File diperiksa: `qc-anim-v11/animatic-full.mp4`, H.264 640×360, 30 fps, silent, 20.014 frame, 667,13 detik, MD5 `5939199af4d6c9f98a2163f7f2480e99` (cocok README-v11).
- 656 frame unik diekstrak (frame bukti A001–A250 awal/gerak/kontak/akhir + awal/akhir scene), disusun 50 contact sheet berlabel (5 aksi × 4 frame) dan diinspeksi visual semuanya.
- 41 aksi ambigu/gagal diperiksa ulang dengan strip rapat 8 frame merata di jendela aksinya: A015, A018, A020, A024, A025, A030, A031, A032, A036, A053, A066, A067, A068, A069, A108, A118, A125, A127, A139, A150, A158, A161, A162, A163, A166, A169, A171, A178, A196, A199, A200, A203, A209, A210, A211, A225, A233, A241, A245, A247, A250.
- Teks diperiksa full-res 640×360: layar B01 (f1917 terbaca Agen Sukamaju/September-November/AGN-SKM-02/380 paket/batas sewa 750 paket), buku Dimas B03 (f7778 terbaca AGN-SKM-01 total 430, bergantian kode baru dan Pindah 3 Nov), laptop Nadia (f9101-f9620 dua baris tidak terbaca jelas, angka tertutup rambut/lengan — A120 FAIL), ponsel (f10194 terbaca Grup Kantor — Raka: agen tutup Jumat ini, Dontol data terakhir dibereskan), buku+laptop agen (f12269 buku Agen Sukamaju, f12330 laptop AGN-SKM-01 430 paket, f12370 buku AGN-SKM-02 3-30 Nov total 380, f12449 Pindah 3 Nov — A165 PASS), grafik gabungan (f14590 terbaca AGN-SKM-01 430 + AGN-SKM-02 380, total 810 paket melewati batas sewa 750 paket).
- Diff intra-v11 streaming grayscale 320×180 seluruh 20.013 transisi: median mean-abs 1,514; 157 transisi ≤0,05; maksimum 86,86. Diff per aksi dicatat di `action-proof.csv` sebagai bukti pendukung gerak, bukan pengganti penilaian visual. Diff antar v10↔v11 besar di hampir semua frame (median 2,832; hanya 10 frame <0,5), jadi tidak ada aksi yang dianggap sama dengan v10 tanpa inspeksi ulang.
- Batas rig CAS tidak dihitung temuan bila gerak/kontak terbaca; melayang, salah target, aktor absen, teleport, atau tidak terbaca pada 640×360 adalah FAIL.
- Validator struktural v11 PASS (7 beat, 52 scene, 52 visual, 250 aksi, 20.014 frame) hanya membuktikan struktur, bukan aksi tampil.

## Hitungan kategori

| Kategori | PASS | FAIL | Total |
|---|---:|---:|---:|
| ekspresi/hold | 59 | 10 | 69 |
| kontak prop | 83 | 17 | 100 |
| teks/data | 16 | 1 | 17 |
| walk | 62 | 2 | 64 |

## Hitungan beat

| Beat | PASS | FAIL | Total |
|---|---:|---:|---:|
| B01 | 32 | 4 | 36 |
| B02 | 33 | 2 | 35 |
| B03 | 37 | 0 | 37 |
| B04 | 31 | 5 | 36 |
| B05 | 26 | 8 | 34 |
| B06 | 43 | 6 | 49 |
| B07 | 18 | 5 | 23 |

Scene PASS (34): S001, S002, S005, S006, S007, S008, S009, S010, S011, S013, S014, S015, S016, S017, S018, S019, S020, S021, S022, S023, S025, S027, S028, S030, S032, S036, S038, S039, S040, S043, S046, S047, S048, S050.

## Perbandingan dengan v10 (209 PASS / 41 FAIL, scene 25/52)

- Sembuh FAIL→PASS: **20 aksi** — A030, A036, A045, A068, A082, A087, A107, A117, A122, A129, A152, A158, A164, A165, A167, A170, A186, A193, A225, A244.
- Regresi PASS→FAIL (temuan baru terhadap v10): **9 aksi** — A067, A069, A118, A120, A150, A178, A241, A245, A247.
- Tetap gagal: **21 aksi**.
- Net **+11 PASS** (209→220); scene **25→34 PASS**.

Yang sembuh terutama kontak saku buku B01 (A036), tangan di atas kertas (A030), gaze Dontol kecil/Bu Lastri/Pak Darma-Bu Lastri/Dontol ke Raka (A045/A068/A107/A193), Pak Darma makan dan Bu Lastri khawatir (A082/A087), tangan Nadia di keyboard, pulpen Nadia ambil/letak tanpa teleport, dan laptop Nadia akhir ditutup (A117/A122/A129/A244), warga menunjuk tarif dan mengangkat paket (A152/A158), Nadia membalik buku agen, teks buku=laptop bergantian, Dimas melayani, pulpen Dontol kembali ke saku (A164/A165/A167/A170), buku di pangkuan (A186), dan menutup buku B06 (A225). Regresi baru semuanya aktor/kontak hilang karena kamera atau pose: Dontol kecil menulis dan anak bubar absen frame (A067/A069), Nadia mengetik dan teks laptopnya tidak terbaca (A118/A120), karung beras diletakkan tidak ditampilkan (A150), buku teras tidak dipegang dua tangan (A178), buku B07 tidak ditutup (A241), Bu Sari mengumpulkan berkas absen (A245), dan tepuk bahu Raka tidak kontak (A247).

## Pola kegagalan utama

1. **Kontak prop (17 FAIL, terbesar):** label/karung/buku agen bergerak tanpa tangan Dimas (A161–A163), pulpen Dontol agen dan paket terakhir rak absen (A166/A169), buku akhir tidak masuk saku (A250), mengetuk pulpen Bu Sari tanpa kontak (A018), jempol kolom balasan dan sampul menekuk tidak terbaca (A127/A139), Nadia menekan tombol tanpa kontak (A196).
2. **Ekspresi/gaze frontal/wide (10 FAIL):** menoleh/menatap target diganti wajah frontal, aktor kecil wide, atau target absen frame (A020/A024/A125/A171/A200/A203/A209/A210/A211/A233); melipat tangan Raka tidak terjadi (A025).
3. **Aktor absen/kamera menggantikan aksi:** Dontol kecil menulis A067, anak bubar A069, karung beras A150, Bu Sari berkas A245, Dontol A209, Nadia A210.
4. **Teks (16/17 PASS):** sisa A120 dua baris laptop Nadia tidak terbaca jelas; A165 sembuh.
5. **Teleport/morph:** label muncul di paket tanpa ditempel (A161), karung/buku agen bergeser sendiri (A162/A163).
6. **Yang bekerja:** lokomosi/state 62/64, urutan/lokasi 52 scene, B03 bersih 37/37, teks layar besar/ponsel/buku-laptop agen, establishing tiap beat, serah-terima flashback, motor/helm, buka/tutup laptop dan buku di beberapa tempat, tepuk bahu A220 kontak, kontak saku B01/B03/B04/B06.

## Daftar FAIL (30)

| ID | V | Beat | Kategori | Aktor | Verb → Target | Alasan (frame bukti di CSV) |
|---|---|---|---|---|---|---|
| A018 | V003 | B01 | kontak prop | Bu Sari | mengetuk pelan → meja dengan ujung pulpen itu | Pulpen merah vertikal di tepi meja, tangan Bu Sari tidak memegang ujungnya dan tidak ada gerak mengetuk menyentuh meja pada strip f1057-f1108. |
| A020 | V003 | B01 | ekspresi/hold | Semua tokoh di ruangan | menoleh → Bu Sari lalu Dontol | Wide shot; urutan semua menoleh ke Bu Sari lalu Dontol tidak terbaca, wajah kecil frontal/profil campur f1133-f1209. |
| A024 | V004 | B01 | ekspresi/hold | Rekan di sebelah Dontol (extra) | melirik → Dontol | Rekan sebelah frontal diam f1538-f1548 lalu kamera pindah ke Raka; lirikan ke Dontol sebagai gerak tidak terbaca. |
| A025 | V004 | B01 | ekspresi/hold | Raka | melipat tangan menunggu → none | Raka berdiri lengan di sisi badan di belakang kursi f1552-f1562, tidak melipat tangan menunggu. |
| A067 | V012 | B02 | kontak prop | Dontol kecil | menulis → di buku kecil dengan pensil pendek tersebut | Dontol kecil absen frame sepanjang jendela sesudah f4826; kamera hanya Bu Lastri di teras f4846-f4967, menulis dengan pensil tidak ditampilkan. |
| A069 | V012 | B02 | walk | Anak-anak kampung (extra) | bubar berjalan pergi → dari balik pagar | Anak-anak absen frame sepanjang jendela; kamera hanya Bu Lastri f4846-f4967, bubar berjalan pergi dari pagar tidak ditampilkan. |
| A118 | V024 | B04 | kontak prop | Nadia | mengetik → laptopnya | Tangan Nadia terangkat di sisi kepala/bahu f9042-f9125, tidak mengetik di keyboard laptop; layar berubah tanpa kontak mengetik. |
| A120 | V024 | B04 | teks/data | Kamera | mendekat, dua baris terbaca jelas → layar laptop Nadia | Dua baris laptop Nadia tidak terbaca jelas 640x360; kode/angka 430 dan 380 tertutup rambut/lengan f9101-f9620, kamera tidak cukup dekat. |
| A125 | V026 | B04 | ekspresi/hold | Dontol | diam menatap → dua baris di layar laptop Nadia | Dontol kaget frontal menatap kamera, laptop di belakang kiri; tatapan ke dua baris layar tidak terbaca f9674-f9754. |
| A127 | V026 | B04 | kontak prop | Dontol | menggenggam lebih erat sampai sampul menekuk sedikit → buku kecilnya (sampul cokelat) | Buku diam di tangan/dada f9795-f9876; genggaman mengerat dan sampul menekuk tidak terbaca. |
| A139 | V029 | B04 | kontak prop | Dontol | jempol berhenti di atas kolom balasan tanpa mengetik → kolom balasan ponsel | Ponsel digenggam di samping badan f10525-f10669; jempol berhenti di atas kolom balasan tidak terlihat. |
| A150 | V031 | B05 | kontak prop | Warga paling depan (extra) | meletakkan → karung beras kecil di atas meja di depan Dimas | Warga memegang karung beras f10983 lalu kamera pindah ke warga penanya tarif f10993-f11054; meletakkan karung di meja depan Dimas tidak ditampilkan. |
| A161 | V033 | B05 | kontak prop | Dimas | menempel label → ke paket baju warga itu | Label muncul di paket baju warga tanpa tangan Dimas menempelkannya; Dimas di belakang meja jauh dari paket f11658-f11739. |
| A162 | V033 | B05 | kontak prop | Dimas | menggeser karung beras warga paling depan → ke sisi meja dekat rak paket | Karung beras bergeser ke sisi meja dekat label tanpa kontak tangan Dimas menggesernya f11739-f11819. |
| A163 | V033 | B05 | kontak prop | Dimas | menggeser buku catatan agen → dari belakang meja di samping tumpukan paket ke tengah meja menghadap Nadia dan Dontol | Buku catatan agen bergeser ke tengah meja tanpa kontak tangan Dimas f11819-f11939. |
| A166 | V034 | B05 | kontak prop | Dontol | mengeluarkan pulpen dari saku dan mencatat di buku kecil → pulpen dari saku kemejanya; buku kecilnya di samping Nadia | Dontol absen/tertutup sebagian besar jendela; kamera ke Nadia/buku/laptop f12250-f12449, mengeluarkan pulpen dari saku dan mencatat tidak terbaca. |
| A169 | V035 | B05 | kontak prop | Dimas | menumpuk paket terakhir → ke rak paket | Paket tetap di atas meja dekat label/beras f12773-f12837; Dimas menumpuk paket terakhir ke rak absen. |
| A171 | V035 | B05 | kontak prop | Dontol | menutup buku kecil dan menatap ragu → buku kecilnya; Nadia | Buku tertutup tetapi tatapan ragu Dontol frontal f12910-f12949, tidak mengarah ke Nadia. |
| A178 | V037 | B05 | kontak prop | Dontol | masih memegang buku kecil dengan dua tangan → buku kecilnya | Buku kecil terbuka di bangku teras, tangan Dontol di pinggang f13555-f13609; memegang buku dengan dua tangan tidak terjadi. |
| A196 | V041 | B06 | kontak prop | Nadia | menekan tombol → laptopnya yang terbuka di depannya | Tangan Nadia tersembunyi di belakang laptop f14501-f14540; menekan tombol absen, grafik muncul tanpa kontak. |
| A200 | V041 | B06 | ekspresi/hold | Raka | terdiam menatap → grafik gabungan itu | Raka kaget frontal dengan grafik di belakangnya f14609-f14680; tatapan ke grafik tidak terbaca. |
| A203 | V042 | B06 | ekspresi/hold | Rekan kantor (extra kelompok) | saling pandang tanpa bicara → satu sama lain | Rekan kaget frontal f14872-f14916; saling pandang tanpa bicara tidak terbaca. |
| A209 | V044 | B06 | ekspresi/hold | Bu Sari | menatap → Dontol yang masih berdiri memegang buku kecilnya | Dontol absen frame sepanjang jendela f15120-f15220; tatapan Bu Sari ke Dontol berdiri memegang buku tidak ditampilkan. |
| A210 | V044 | B06 | ekspresi/hold | Bu Sari | menatap bergantian → Raka dan Nadia | Nadia absen frame; tatapan Bu Sari hanya ke arah Raka f15220-f15340, bergantian Raka-Nadia tidak terbaca. |
| A211 | V045 | B06 | ekspresi/hold | Dontol dan Raka | saling pandang kaget → satu sama lain | Shot terpisah Dontol/Raka kaget frontal f15541-f15890; saling pandang kaget satu sama lain tidak terbaca. |
| A233 | V049 | B07 | ekspresi/hold | Semua tokoh | menoleh menunggu tanpa bicara → Dontol di depan ruangan | Hanya Nadia/rekan terlihat di kiri, Bu Sari dan Raka absen frame f16814-f16933; semua tokoh menoleh menunggu ke Dontol tidak terbaca. |
| A241 | V051 | B07 | kontak prop | Dontol | menutup buku kecilnya pelan-pelan → buku kecil terbuka di tangannya | Buku kecil tetap terbuka halaman putih sepanjang jendela f17697-f17852; menutup pelan-pelan tidak terjadi. |
| A245 | V052 | B07 | kontak prop | Bu Sari | mengumpulkan berkas di depannya → berkas di meja di depan Bu Sari | Bu Sari absen frame hampir sepanjang jendela f18530-f18698; mengumpulkan berkas di depannya tidak ditampilkan. |
| A247 | V052 | B07 | kontak prop | Raka | menepuk bahu Dontol sekali → bahu Dontol | Raka mengecil di belakang kursi, tangannya tidak menyentuh bahu Dontol f19020-f19215; tepuk bahu sekali tidak terbaca. |
| A250 | V052 | B07 | walk | Dontol | memasukkan buku ke saku kemejanya sambil tetap berjalan keluar bareng Raka dan Nadia → saku kemejanya; pintu keluar ruangan | Buku tetap di dada/tangan saat berjalan keluar bareng Raka dan Nadia f19411-f19999; masuk saku kemeja tidak terjadi. |

## Daftar PASS (220)

A001, A002, A003, A004, A005, A006, A007, A008, A009, A010, A011, A012, A013, A014, A015, A016, A017, A019, A021, A022, A023, A026, A027, A028, A029, A030, A031, A032, A033, A034, A035, A036, A037, A038, A039, A040, A041, A042, A043, A044, A045, A046, A047, A052, A048, A049, A050, A051, A053, A054, A055, A056, A057, A058, A059, A060, A061, A062, A063, A064, A065, A066, A068, A070, A071, A072, A073, A074, A075, A076, A077, A078, A079, A080, A081, A082, A083, A084, A085, A086, A087, A088, A089, A090, A091, A092, A093, A094, A095, A096, A097, A098, A099, A100, A101, A102, A103, A104, A105, A106, A107, A108, A109, A110, A111, A112, A113, A114, A115, A116, A117, A119, A121, A122, A123, A124, A126, A128, A129, A130, A131, A132, A133, A134, A135, A136, A137, A138, A140, A141, A142, A143, A144, A145, A146, A147, A148, A149, A151, A152, A153, A154, A155, A156, A157, A158, A159, A160, A164, A165, A167, A168, A170, A172, A173, A174, A175, A176, A177, A179, A180, A181, A182, A183, A184, A185, A186, A187, A188, A189, A190, A191, A192, A193, A194, A195, A197, A198, A199, A201, A202, A204, A205, A206, A207, A208, A212, A213, A214, A215, A216, A217, A218, A219, A220, A221, A222, A223, A224, A225, A226, A227, A228, A229, A230, A231, A232, A234, A235, A236, A237, A238, A239, A240, A242, A243, A244, A246, A248, A249

## Kesimpulan gate

**FAIL — gate ditahan.** 30 aksi dan 18 scene belum terbukti sesuai naskah. Perbaikan prioritas: tangan Dimas pada label/karung/buku agen dan paket rak di B05 (blok terburuk, 8 FAIL), gaze menoleh/menatap ke target yang benar tanpa wide/frontal/target absen, dan kembalikan 9 regresi minimal ke kondisi v10 (terutama kamera jangan meninggalkan aktor A067/A069/A150/A245 dan kontak A118/A178/A241/A247). Render final dilarang sebelum gate PASS.
