# Verifier Gate Animatic Dontol v13

## Verdict gate: FAIL — gate ditahan

Animatic v13 belum lolos Gate Animatic. Aksi **239 PASS / 11 FAIL dari 250**. Scene/VISUAL **45 PASS / 7 FAIL dari 52**. Syarat PASS adalah 250/250 aksi dan 52/52 scene, jadi render full kualitas tetap dilarang. v13 adalah batch perbaikan 1 atas baseline v12; keputusan batch 2 ada di parent/user, bukan verifier.

## Metode

- `SCRIPT.md` dibaca utuh sebagai sumber kebenaran (SHA-256 `c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4`, tidak diubah).
- File candidate diverifikasi sendiri: `qc-anim-v13/animatic-full.mp4` 640x360, 30 fps, 20014 frame, 667.133 detik, silent, MD5 `fb4f81243031996139346818d518f7f1`.
- 656 frame bukti unik diekstrak (awal/gerak/kontak/akhir per aksi A001-A250 + awal/akhir scene), disusun 50 contact sheet berlabel (5 aksi x 4 frame), diinspeksi visual semuanya dari awal sampai akhir episode.
- 47 aksi ambigu/FAIL v12/tetangga berisiko regresi diperiksa strip rapat 8 frame merata dalam jendela aksinya.
- Teks diperiksa full-res 640x360 satu per satu: layar B01 f1917 terbaca utuh, buku Dimas B03 f7778, laptop Nadia B04 f9125 terpotong, ponsel B04 f10194 terbaca, buku+laptop agen B05 f12269/f12409, grafik gabungan B06 f14590 terbaca utuh.
- Diff intra-v13 dan diff v12 lawan v13 (grayscale 320x180, 20014 frame; median mean-abs 1.922, 208 aksi berubah >=0.5) dipakai sebagai bukti pendukung saja, bukan pengganti penilaian visual. Karena perubahan visual luas, tidak ada aksi yang dianggap sama dengan v12 tanpa inspeksi ulang.
- Batas rig CAS tidak dihitung temuan bila gerak/kontak terbaca. Kontak tangan tidak terlihat, prop bergerak sendiri, teks terpotong, dan aktor tertutup/absen dihitung FAIL.
- Urutan 52 scene dan lokasi per beat benar; tidak ada aksi hilang/tertukar antar-scene atau aksi tambahan pengubah cerita. Kegagalan ada di eksekusi dalam jendela aksi.

## Hitungan

| Kategori | PASS | FAIL | Total |
|---|---:|---:|---:|
| ekspresi/hold | 67 | 2 | 69 |
| kontak prop | 93 | 7 | 100 |
| teks/data | 15 | 2 | 17 |
| walk | 64 | 0 | 64 |

| Beat | PASS | FAIL |
|---|---:|---:|
| B01 | 36 | 0 |
| B02 | 35 | 0 |
| B03 | 37 | 0 |
| B04 | 32 | 4 |
| B05 | 29 | 5 |
| B06 | 47 | 2 |
| B07 | 23 | 0 |

Scene FAIL (7): S024, S026, S033, S034, S035, S041, S046.
Scene PASS (45): S001, S002, S003, S004, S005, S006, S007, S008, S009, S010, S011, S012, S013, S014, S015, S016, S017, S018, S019, S020, S021, S022, S023, S025, S027, S028, S029, S030, S031, S032, S036, S037, S038, S039, S040, S042, S043, S044, S045, S047, S048, S049, S050, S051, S052.

## Perbandingan lawan v12

- v12: aksi 234 PASS / 16 FAIL, scene 41 PASS / 11 FAIL. v13: aksi 239 PASS / 11 FAIL, scene 45 PASS / 7 FAIL. Net aksi +5 PASS, scene +4 PASS.
- Sembuh FAIL ke PASS (7): A066, A067, A127, A139, A166, A173, A225.
- Regresi PASS ke FAIL (2): A119, A165.
- Tetap gagal (9): A118, A120, A125, A161, A162, A163, A169, A196, A214.
- Scene sembuh (4): S012, S029, S036, S048. Scene tetap FAIL (7): S024, S026, S033, S034, S035, S041, S046. Tidak ada scene PASS v12 yang menjadi FAIL di v13; S034 tetap FAIL tetapi aksi penyebabnya berganti dari A166 (sembuh) menjadi A165 (regresi).

## Daftar FAIL

| ID | Visual | Beat | Scene | Kategori | Aktor | Aksi | Alasan |
|---|---|---|---|---|---|---|---|
| A118 | V024 | B04 | S024 | kontak prop | Nadia | mengetik -> laptopnya | Tangan Nadia terlihat di sisi laptop (satu kepalan terangkat di samping layar f9042-f9125, tangan lain di belakang badan); tidak ada kontak jari/tangan ke keyboard dan gerak mengetik tidak terbaca. Frame bukti: 9042;9062;9082;9125. |
| A119 | V024 | B04 | S024 | ekspresi/hold | Dontol | berdiri memegang buku kecil satu tangan -> di samping meja Nadia | REGRESI. Dontol hampir seluruhnya di luar frame kanan sepanjang f9042-f9077; hanya lengan dan tepi buku kecil yang terlihat, berdiri memegang buku satu tangan di samping meja Nadia tidak terbaca. Frame bukti: 9042;9050;9059;9077. |
| A120 | V024 | B04 | S024 | teks/data | Kamera | mendekat, dua baris terbaca jelas -> layar laptop Nadia | Kamera mendekat tetapi layar laptop terpotong rambut/badan Nadia di kanan f9084-f9125; full-res f9125 hanya terbaca 'AGN-SK...' dan '3-30 Nov...', nama Agen Sukamaju dan kata paket pada dua baris tidak utuh. Frame bukti: 9077;9089;9101;9125. |
| A125 | V026 | B04 | S026 | ekspresi/hold | Dontol | diam menatap -> dua baris di layar laptop Nadia | Dontol kaget frontal menatap kamera di kanan frame f9674-f9754, laptop Nadia jauh di kiri belakang meja; tatapan diam ke dua baris layar tidak terbaca. Frame bukti: 9674;9694;9714;9754. |
| A161 | V033 | B05 | S033 | kontak prop | Dimas | menempel label -> ke paket baju warga itu | Dimas absen dari frame sesudah f11658; label putih meluncur di bawah paket baju f11681-f11739 tanpa tangan menempel, dan label berakhir di bawah paket, bukan menempel padanya. Frame bukti: 11658;11678;11698;11739. |
| A162 | V033 | B05 | S033 | kontak prop | Dimas | menggeser karung beras warga paling depan -> ke sisi meja dekat rak paket | Karung beras bergerak/meluncur dan melayang di depan meja f11750-f11819 tanpa kontak tangan Dimas yang terlihat; prop bergerak sendiri. Frame bukti: 11739;11759;11779;11819. |
| A163 | V033 | B05 | S033 | kontak prop | Dimas | menggeser buku catatan agen -> dari belakang meja di samping tumpukan paket ke tengah meja menghadap Nadia dan Dontol | Buku catatan agen biru bergeser di atas meja f11836-f11853 tanpa tangan Dimas menyentuh tepinya, lalu kamera meninggalkan aksi ke Dontol/Nadia f11888-f11939; kontak dan hasil akhir di tengah meja tidak terbaca. Frame bukti: 11819;11849;11879;11939. |
| A165 | V034 | B05 | S034 | teks/data | Kamera | mendekat, tulisan terbaca bergantian buku=laptop -> halaman buku dan angka sama di layar laptop | REGRESI. Teks buku agen tidak utuh terbaca bergantian: f12269 buku tertutup buku kecil Dontol di foreground, f12297 halaman terpotong Nadia ('AGN-SKM-0... total 430 pa...'), catatan pindah tidak terbaca; hanya laptop f12409 'AGN-SKM-02 380 paket' yang jelas. Frame bukti: 12094;12181;12269;12449. |
| A169 | V035 | B05 | S035 | kontak prop | Dimas | menumpuk paket terakhir -> ke rak paket | Dimas di belakang karung beras di meja f12773-f12837; paket terakhir tidak terangkat dan tidak ditumpuk ke rak paket, karung tetap di atas meja. Frame bukti: 12760;12782;12805;12850. |
| A196 | V041 | B06 | S041 | kontak prop | Nadia | menekan tombol -> laptopnya yang terbuka di depannya | Kedua kepalan Nadia terangkat di sisi laptop f14501-f14540 tanpa kontak ke tombol/keyboard; grafik gabungan muncul di layar presentasi tanpa kontak menekan yang terlihat. Frame bukti: 14501;14510;14520;14540. |
| A214 | V046 | B06 | S046 | kontak prop | Dontol | meletakkan buku kecilnya -> di meja | Buku kecil muncul berdiri di atas meja f16034 lalu terbuka tergeletak f16091, Dontol hanya profil tipis di belakang pilar; tangan meletakkan buku tidak terlihat. Frame bukti: 16011;16031;16051;16091. |

## Pola kegagalan

- Tangan di sisi prop, bukan menyentuh prop: A118 dan A196 (kepalan terangkat di samping laptop, tidak ada kontak keyboard/tombol).
- Teks terpotong aktor/kamera: A120 (rambut Nadia) dan A165 (buku agen tertutup buku kecil Dontol dan badan Nadia).
- Aktor absen/tertutup dalam jendela aksinya: A119 (Dontol di luar frame), A125 (gaze frontal, laptop jauh), A161 (Dimas absen), A214 (Dontol di belakang pilar).
- Prop bergerak tanpa kontak tangan: A162 (karung beras melayang), A163 (buku agen bergeser), A169 (paket tidak pernah ditumpuk ke rak).

## Regression helper

Perintah dijalankan persis seperti tugas, output lengkap di `qc-anim-v13/regression-check.txt`. Hasil: **RESULT: FAIL (batch ditolak; baseline tidak boleh ditimpa)**, exit code 1. Helper membaca format CSV v12/v13 apa adanya (tidak gagal format): baseline 250 aksi 234 PASS/16 FAIL, candidate 250 aksi 239 PASS/11 FAIL, aksi FAIL yang diperbaiki 7, regresi PASS ke FAIL 2 (A119, A165). Perubahan scene-lock 275, diizinkan 265; sisanya ditolak helper, termasuk perubahan tidak di-allowlist pada `/action_events_sha256`, `/world_ts_sha256`, kamera A068/A069 di S012, `camAlt` A165 dan `bodyFrom` A167 di S034, serta A178/aktor Dontol di S037, plus error allowlist (scene change S012/S034/S037 harus terkait minimal satu aksi baseline FAIL; action_ids A127 bukan milik scene S012). Verdict verifier tidak diubah demi helper.

## Daftar PASS

A001, A002, A003, A004, A005, A006, A007, A008, A009, A010, A011, A012, A013, A014, A015, A016, A017, A018, A019, A020, A021, A022, A023, A024, A025, A026, A027, A028, A029, A030, A031, A032, A033, A034, A035, A036, A037, A038, A039, A040, A041, A042, A043, A044, A045, A046, A047, A052, A048, A049, A050, A051, A053, A054, A055, A056, A057, A058, A059, A060, A061, A062, A063, A064, A065, A066, A067, A068, A069, A070, A071, A072, A073, A074, A075, A076, A077, A078, A079, A080, A081, A082, A083, A084, A085, A086, A087, A088, A089, A090, A091, A092, A093, A094, A095, A096, A097, A098, A099, A100, A101, A102, A103, A104, A105, A106, A107, A108, A109, A110, A111, A112, A113, A114, A115, A116, A117, A121, A122, A123, A124, A126, A127, A128, A129, A130, A131, A132, A133, A134, A135, A136, A137, A138, A139, A140, A141, A142, A143, A144, A145, A146, A147, A148, A149, A150, A151, A152, A153, A154, A155, A156, A157, A158, A159, A160, A164, A166, A167, A168, A170, A171, A172, A173, A174, A175, A176, A177, A178, A179, A180, A181, A182, A183, A184, A185, A186, A187, A188, A189, A190, A191, A192, A193, A194, A195, A197, A198, A199, A200, A201, A202, A203, A204, A205, A206, A207, A208, A209, A210, A211, A212, A213, A215, A216, A217, A218, A219, A220, A221, A222, A223, A224, A225, A226, A227, A228, A229, A230, A231, A232, A233, A234, A235, A236, A237, A238, A239, A240, A241, A242, A243, A244, A245, A246, A247, A248, A249, A250.

## Kesimpulan

Gate Animatic v13 **FAIL dan ditahan**: 239/250 aksi PASS, 45/52 scene PASS, 11 aksi FAIL (9 tetap gagal dari v12, 2 regresi baru), regression helper FAIL. Baseline v12 tidak boleh ditimpa dan render full kualitas tidak boleh dimulai. Perbaikan berikutnya harus menyentuh kontak tangan A118/A196, safe-area teks A120/A165, kehadiran/gaze aktor A119/A125, kontak tangan Dimas A161-A163/A169, dan kontak meletakkan buku A214, tanpa menggeser aksi PASS lain.
