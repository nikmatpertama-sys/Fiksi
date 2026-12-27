# Verifier Animatic — fiksiGPT 5.0 B+J Putaran 7, Dontol, Animatic v10

## Verdict

**FAIL — gate ditahan.** Aksi **209 PASS / 41 FAIL dari 250**. Scene/VISUAL **25 PASS / 27 FAIL dari 52**. PASS mensyaratkan 100% V, 100% A terbaca, urutan benar, prop kontinu, dan nol temuan; syarat itu tidak terpenuhi.

Urutan 52 scene/VISUAL dan lokasi per beat benar (B01 ruang rapat Senin, B02 flashback halaman kampung, B03 rumah orang tua Senin malam, B04 meja Nadia Selasa pagi, B05 agen kampung Selasa sore lalu teras malam, B06 ruang rapat Rabu pagi, B07 rapat sebulan kemudian). Tidak ada aksi hilang/tertukar urutan antar-scene dan tidak ada aksi tambahan yang mengubah cerita; kegagalan berada di eksekusi di dalam jendela aksi: kontak prop/saku, gaze frontal/wide, aktor absen frame, dan teleport pulpen Nadia.

## Metode

- `SCRIPT.md` dibaca utuh sebagai sumber kebenaran; tidak diubah. Skill fiksiGPT 5.0 B+J dipakai sebagai kriteria: aksi atomik harus terbaca awal → gerak → kontak/hasil → akhir; pose diam, kamera, cut, ganti state, dan teleport bukan aksi; teks/angka harus persis dan terbaca; prop state persisten dan kontinu.
- File diperiksa: `qc-anim-v10/animatic-full.mp4`, H.264 640×360, 30 fps, silent, 20.014 frame, 667,13 detik, MD5 `2708b71341f1287d50e2e7a61d1f4b4b` (cocok README-v10).
- 656 frame unik diekstrak (frame bukti A001–A250 awal/gerak/kontak/akhir + awal/akhir scene), disusun 50 contact sheet berlabel (5 aksi × 4 frame) dan diinspeksi visual semuanya.
- 53 aksi ambigu/gagal diperiksa ulang dengan strip rapat 8 frame merata di jendela aksinya: A018, A020, A024, A025, A030, A032, A033, A036, A045, A068, A069, A082, A087, A098, A099, A106, A107, A108, A117, A122, A125, A129, A135, A139, A142, A150, A152, A158, A160, A161, A162, A163, A164, A166, A167, A169, A170, A171, A186, A193, A196, A200, A203, A209, A210, A211, A224, A225, A226, A233, A244, A245, A250.
- Teks diperiksa full-res 640×360: layar B01 (A009/A027 terbaca Agen Sukamaju/September-November/AGN-SKM-02/380 paket/batas sewa 750 paket), buku Dimas B03 (A102 terbaca bergantian AGN-SKM-01 total 430 / AGN-SKM-02 total 380 / Pindah 3 Nov), laptop Nadia (A120 terbaca dua baris AGN-SKM-01 430 / AGN-SKM-02 380), ponsel (A135 f10194 terbaca Grup Kantor — Raka: agen tutup Jumat ini, Dontol data terakhir dibereskan), buku+laptop agen (A165 f12269 buku hanya 'Agen Sukamaju', laptop absen — FAIL), grafik gabungan (A197 terbaca AGN-SKM-01 430 + AGN-SKM-02 380, total 810 paket melewati batas sewa 750 paket).
- Diff intra-v10 streaming grayscale 320×180 seluruh 20.013 transisi: median mean-abs 1,545; 165 transisi ≤0,05; maksimum 87,86. Diff per aksi dicatat di `action-proof.csv` sebagai bukti pendukung gerak, bukan pengganti penilaian visual. Diff antar v9↔v10 besar di hampir semua frame (median 4,83), jadi tidak ada aksi yang dianggap sama dengan v9 tanpa inspeksi ulang.
- Batas rig CAS tidak dihitung temuan bila gerak/kontak terbaca; melayang, salah target, aktor absen, teleport, atau tidak terbaca pada 640×360 adalah FAIL.
- Validator struktural v10 PASS (7 beat, 52 scene, 52 visual, 250 aksi, 20.014 frame) hanya membuktikan struktur, bukan aksi tampil.

## Hitungan kategori

| Kategori | PASS | FAIL | Total |
|---|---:|---:|---:|
| ekspresi/hold | 54 | 15 | 69 |
| kontak prop | 77 | 23 | 100 |
| teks/data | 16 | 1 | 17 |
| walk | 62 | 2 | 64 |

## Hitungan beat

| Beat | PASS | FAIL | Total |
|---|---:|---:|---:|
| B01 | 30 | 6 | 36 |
| B02 | 33 | 2 | 35 |
| B03 | 34 | 3 | 37 |
| B04 | 30 | 6 | 36 |
| B05 | 22 | 12 | 34 |
| B06 | 40 | 9 | 49 |
| B07 | 20 | 3 | 23 |

Scene PASS (25): S001, S002, S005, S007, S009, S010, S011, S013, S014, S017, S018, S019, S020, S022, S024, S028, S030, S036, S037, S039, S043, S046, S047, S050, S051.

## Perbandingan dengan v9 (198 PASS / 52 FAIL, scene 23/52)

- Sembuh FAIL→PASS: **14 aksi** — A032, A033, A069, A098, A106, A108, A119, A135, A142, A150, A160, A224, A226, A245.
- Regresi PASS→FAIL (temuan baru terhadap v9): **3 aksi** — A082, A193, A225.
- Tetap gagal: **38 aksi**.
- Net **+11 PASS** (198→209); scene **23→25 PASS**.

Yang sembuh terutama kontak saku buku/ponsel (A098/A106/A142/A226), laptop Raka menutup (A032), rekan mulai berdiri/keluar (A033/A224), anak bubar (A069), Dontol hadir di meja Nadia (A119), pesan ponsel terbaca (A135), karung beras diletakkan (A150), Dimas mengambil label (A160), buku agen ditutup kembali (A108), dan Bu Sari mengumpulkan berkas (A245). Regresi baru: Pak Darma absen frame saat makan (A082), Dontol absen frame saat menoleh ke Raka (A193), dan menutup buku Dontol tertutup kamera rekan keluar (A225).

## Pola kegagalan utama

1. **Kontak prop (23 FAIL, terbesar):** pulpen Nadia teleport ambil/letak (A122/A129), label/karung/buku agen bergerak tanpa tangan Dimas (A161–A163), Nadia tidak membalik buku agen (A164), pulpen Dontol agen tak terlihat keluar/masuk saku (A166/A170), buku rapat awal/akhir tidak masuk saku (A036/A250), laptop Nadia akhir tidak ditutup (A244).
2. **Ekspresi/gaze frontal/wide (15 FAIL):** menoleh/menatap target diganti wajah frontal, aktor kecil wide, atau target absen frame (A020/A024/A045/A107/A125/A171/A193/A200/A203/A209/A210/A211/A233); senyum/khawatir tertukar (A068/A087).
3. **Aktor absen/kamera menggantikan aksi:** Pak Darma A082, Dontol A193, warga penanya tarif A152, Dimas melayani A167, menutup buku A225.
4. **Teks (16/17 PASS):** sisa A165 angka sama buku=laptop tidak terbaca bergantian di agen.
5. **Teleport/morph:** pulpen Nadia muncul/hilang tanpa grasp (A122/A129), buku hilang dari meja tanpa masuk saku (A036), buku agen morph membesar saat saling pandang (A107).
6. **Yang bekerja:** lokomosi/state 62/64, urutan/lokasi 52 scene, teks layar besar dan ponsel, establishing tiap beat, serah-terima flashback, motor/helm, buka/tutup laptop dan buku di beberapa tempat, tepuk bahu A220/A247 kontak, kontak saku yang sembuh di B03/B04/B06.

## Daftar FAIL (41)

| ID | V | Beat | Kategori | Aktor | Verb → Target | Alasan (frame bukti di CSV) |
|---|---|---|---|---|---|---|
| A018 | V003 | B01 | kontak prop | Bu Sari | mengetuk pelan → meja dengan ujung pulpen itu | Pulpen Bu Sari naik-turun vertikal di samping kursi; ujung pulpen tidak menyentuh/mengetuk meja pada strip f1057-f1108. |
| A020 | V003 | B01 | ekspresi/hold | Semua tokoh di ruangan | menoleh → Bu Sari lalu Dontol | Wide shot; urutan semua menoleh ke Bu Sari lalu Dontol tidak terbaca, wajah kecil frontal/profil campur f1133-f1209. |
| A024 | V004 | B01 | ekspresi/hold | Rekan di sebelah Dontol (extra) | melirik → Dontol | Rekan sebelah sudah berpose profil sejak awal lalu kamera pergi ke Raka; lirikan ke Dontol sebagai gerak tidak terbaca f1538-f1562. |
| A025 | V004 | B01 | ekspresi/hold | Raka | melipat tangan menunggu → none | Raka berdiri lengan di sisi badan, tidak melipat tangan menunggu f1552-f1562. |
| A030 | V006 | B01 | kontak prop | Dontol | tangan berhenti → di atas kertas buku kecil | Buku terbuka tetapi tangan Dontol tersembunyi di belakang meja/buku; berhenti di atas kertas tidak terlihat f2895-f2902. |
| A036 | V006 | B01 | kontak prop | Dontol | memasukkan → buku kecil itu ke saku kemejanya bersama pulpennya | Buku tertutup bergeser/hilang di atas meja; memasukkan buku+pulpen ke saku kemeja tidak terjadi f2952-f2963. |
| A045 | V008 | B02 | ekspresi/hold | Dontol kecil | menoleh → Pak Darma (bapaknya) | Dontol kecil kecil/frontal di seberang karung; menoleh ke Pak Darma tidak terbaca f3326-f3425. |
| A068 | V012 | B02 | ekspresi/hold | Bu Lastri | tersenyum → Dontol kecil, dari teras | Bu Lastri kecil dari teras, ekspresi cemberut/datar; senyum ke Dontol kecil tidak terbaca f4826-f4886. |
| A082 | V015 | B03 | kontak prop | Pak Darma | makan → dari piringnya dengan sendoknya | Pak Darma terpotong/absen di tepi kiri frame sepanjang jendela; yang terlihat makan sendok adalah Bu Lastri/Dontol, bukan Pak Darma f5555-f5812. |
| A087 | V016 | B03 | ekspresi/hold | Bu Lastri | menatap khawatir → Dontol | Bu Lastri tersenyum ke arah Dontol; tatapan khawatir tidak terbaca f6575-f6600. |
| A107 | V021 | B03 | ekspresi/hold | Pak Darma dan Bu Lastri | saling pandang → satu sama lain | Pak Darma dan Bu Lastri frontal wide; saling pandang tidak terbaca, buku agen morph membesar f8043-f8150. |
| A117 | V023 | B04 | kontak prop | Nadia | tangan berhenti → di atas keyboard laptop | Tangan Nadia tersembunyi di belakang laptop; berhenti di atas keyboard tidak terbaca f8870-f8920. |
| A122 | V025 | B04 | kontak prop | Nadia | mengambil → pulpen yang sejak tadi tergeletak di meja di samping laptopnya | Pulpen hilang dari meja lalu muncul di tangan Nadia dekat bahu; reach/grasp ke titik pulpen di meja absen (teleport) f9463-f9533. |
| A125 | V026 | B04 | ekspresi/hold | Dontol | diam menatap → dua baris di layar laptop Nadia | Dontol kaget frontal, laptop di belakang kiri; tatapan ke dua baris layar tidak terbaca f9674-f9754. |
| A127 | V026 | B04 | kontak prop | Dontol | menggenggam lebih erat sampai sampul menekuk sedikit → buku kecilnya (sampul cokelat) | Buku diam di tangan/dada; genggaman mengerat dan sampul menekuk tidak terbaca. |
| A129 | V027 | B04 | kontak prop | Nadia | meletakkan kembali pulpennya → meja di samping laptopnya | Pulpen di dekat wajah lalu muncul di meja; tangan meletakkan kembali ke titik samping laptop absen (teleport) f9916-f9981. |
| A139 | V029 | B04 | kontak prop | Dontol | jempol berhenti di atas kolom balasan tanpa mengetik → kolom balasan ponsel | Ponsel digenggam di samping badan; jempol berhenti di atas kolom balasan tidak terlihat f10525-f10669. |
| A152 | V031 | B05 | kontak prop | Warga berikutnya lagi (extra penanya ongkir) | berdiri di samping dan menunjuk → papan tarif ongkir di dinding samping meja, ke arah Dimas | Warga penanya di kanan berdiri diam; menunjuk papan tarif ongkir ke arah Dimas tidak terbaca pada 640x360 f10983-f11054. |
| A158 | V032 | B05 | kontak prop | Warga pemilik paket baju (extra) | menoleh sambil mengangkat sedikit paket bajunya → Dimas | Paket terangkat tetapi wajah warga frontal tertutup paket; menoleh ke Dimas tidak terbaca f11480-f11537. |
| A161 | V033 | B05 | kontak prop | Dimas | menempel label → ke paket baju warga itu | Label/paket berubah tanpa tangan Dimas menempel label ke paket baju warga di foreground f11658-f11739. |
| A162 | V033 | B05 | kontak prop | Dimas | menggeser karung beras warga paling depan → ke sisi meja dekat rak paket | Karung beras berpindah ke sisi meja tanpa kontak tangan Dimas menggesernya f11739-f11819. |
| A163 | V033 | B05 | kontak prop | Dimas | menggeser buku catatan agen → dari belakang meja di samping tumpukan paket ke tengah meja menghadap Nadia dan Dontol | Buku catatan agen bergeser di meja tanpa kontak tangan Dimas f11819-f11939. |
| A164 | V034 | B05 | kontak prop | Nadia | membalik halaman pelan-pelan sambil mencocokkan → buku catatan agen di tengah meja dengan layar laptopnya | Halaman buku berubah tetapi Nadia mengangkat lengan tanpa menyentuh buku; bukan Nadia yang membalik/mencocokkan f12094-f12449. |
| A165 | V034 | B05 | teks/data | Kamera | mendekat, tulisan terbaca bergantian buku=laptop → halaman buku dan angka sama di layar laptop | Full-res f12269 buku hanya terbaca 'Agen Sukamaju', laptop absen frame; angka sama buku=laptop bergantian tidak terbaca 640x360. |
| A166 | V034 | B05 | kontak prop | Dontol | mengeluarkan pulpen dari saku dan mencatat di buku kecil → pulpen dari saku kemejanya; buku kecilnya di samping Nadia | Pulpen/buku kecil Dontol tertutup paket foreground; mengeluarkan pulpen dari saku dan mencatat tidak terbaca f12171-f12449. |
| A167 | V034 | B05 | kontak prop | Dimas | melayani warga berikutnya → di ujung meja agen | Dimas tertutup paket/warga foreground; melayani warga berikutnya di ujung meja tidak terbaca f12450-f12667. |
| A169 | V035 | B05 | kontak prop | Dimas | menumpuk paket terakhir → ke rak paket | Paket tetap di atas meja dekat label/beras; Dimas menumpuk paket terakhir ke rak absen f12760-f12850. |
| A170 | V035 | B05 | kontak prop | Dontol | memasukkan pulpen kembali → ke saku kemejanya | Pulpen tidak terlihat; memasukkan pulpen kembali ke saku kemeja tidak ditampilkan f12850-f12910. |
| A171 | V035 | B05 | kontak prop | Dontol | menutup buku kecil dan menatap ragu → buku kecilnya; Nadia | Buku tertutup tetapi tatapan ragu Dontol frontal, tidak mengarah ke Nadia f12910-f12949. |
| A186 | V038 | B06 | walk | Dontol | duduk memegang buku kecil di pangkuan (state awal) → kursinya di meja, Nadia di sebelahnya | Buku di pangkuan tidak terlihat tertutup meja; state awal duduk memegang buku di pangkuan tidak terbukti f13778-f13863. |
| A193 | V040 | B06 | ekspresi/hold | Dontol | menoleh → Raka | Dontol absen frame (hanya lengan tepi di belakang Nadia); menoleh ke Raka tidak ditampilkan f14258-f14300. |
| A196 | V041 | B06 | kontak prop | Nadia | menekan tombol → laptopnya yang terbuka di depannya | Tangan Nadia tersembunyi di belakang laptop; menekan tombol absen, grafik muncul tanpa kontak f14501-f14540. |
| A200 | V041 | B06 | ekspresi/hold | Raka | terdiam menatap → grafik gabungan itu | Raka kaget frontal dengan grafik di belakangnya; tatapan ke grafik tidak terbaca f14609-f14680. |
| A203 | V042 | B06 | ekspresi/hold | Rekan kantor (extra kelompok) | saling pandang tanpa bicara → satu sama lain | Rekan kaget frontal; saling pandang tanpa bicara tidak terbaca f14872-f14916. |
| A209 | V044 | B06 | ekspresi/hold | Bu Sari | menatap → Dontol yang masih berdiri memegang buku kecilnya | Wide shot, Bu Sari kecil di kiri; tatapan ke Dontol berdiri memegang buku tidak terbaca f15120-f15220. |
| A210 | V044 | B06 | ekspresi/hold | Bu Sari | menatap bergantian → Raka dan Nadia | Wide shot kecil; tatapan bergantian Bu Sari ke Raka dan Nadia tidak terbaca f15220-f15340. |
| A211 | V045 | B06 | ekspresi/hold | Dontol dan Raka | saling pandang kaget → satu sama lain | Wide shot; Dontol dan Raka berjauhan frontal, saling pandang kaget tidak terbaca f15541-f15890. |
| A225 | V048 | B06 | kontak prop | Dontol | menutup buku tulis kecil sampul cokelatnya → buku kecil di meja depannya | Kamera mengikuti rekan keluar; Dontol kecil di kanan, gerakan menutup buku di meja tidak terbaca f16497-f16557. |
| A233 | V049 | B07 | ekspresi/hold | Semua tokoh | menoleh menunggu tanpa bicara → Dontol di depan ruangan | Semua tokoh kecil wide shot; menoleh menunggu ke Dontol di depan ruangan tidak terbaca f16814-f16933. |
| A244 | V052 | B07 | kontak prop | Nadia | menutup laptopnya → laptopnya di sisi meja | Laptop Nadia tetap terbuka lalu cut ke Bu Sari; tangan menutup laptop absen f18530-f18726. |
| A250 | V052 | B07 | walk | Dontol | memasukkan buku ke saku kemejanya sambil tetap berjalan keluar bareng Raka dan Nadia → saku kemejanya; pintu keluar ruangan | Buku tetap di dada/tangan saat berjalan keluar bareng Raka dan Nadia; masuk saku kemeja tidak terjadi f19411-f19999. |

## Daftar PASS (209)

A001, A002, A003, A004, A005, A006, A007, A008, A009, A010, A011, A012, A013, A014, A015, A016, A017, A019, A021, A022, A023, A026, A027, A028, A029, A031, A032, A033, A034, A035, A037, A038, A039, A040, A041, A042, A043, A044, A046, A047, A052, A048, A049, A050, A051, A053, A054, A055, A056, A057, A058, A059, A060, A061, A062, A063, A064, A065, A066, A067, A069, A070, A071, A072, A073, A074, A075, A076, A077, A078, A079, A080, A081, A083, A084, A085, A086, A088, A089, A090, A091, A092, A093, A094, A095, A096, A097, A098, A099, A100, A101, A102, A103, A104, A105, A106, A108, A109, A110, A111, A112, A113, A114, A115, A116, A118, A119, A120, A121, A123, A124, A126, A128, A130, A131, A132, A133, A134, A135, A136, A137, A138, A140, A141, A142, A143, A144, A145, A146, A147, A148, A149, A150, A151, A153, A154, A155, A156, A157, A159, A160, A168, A172, A173, A174, A175, A176, A177, A178, A179, A180, A181, A182, A183, A184, A185, A187, A188, A189, A190, A191, A192, A194, A195, A197, A198, A199, A201, A202, A204, A205, A206, A207, A208, A212, A213, A214, A215, A216, A217, A218, A219, A220, A221, A222, A223, A224, A226, A227, A228, A229, A230, A231, A232, A234, A235, A236, A237, A238, A239, A240, A241, A242, A243, A245, A246, A247, A248, A249

## Kesimpulan gate

**FAIL — gate ditahan.** 41 aksi dan 27 scene belum terbukti sesuai naskah. Perbaikan prioritas: tangan Dimas/Nadia pada label/karung/buku agen di B05 (blok terburuk, 12 FAIL), gaze menoleh/menatap ke target yang benar tanpa wide/frontal, pulpen Nadia grasp/letak tanpa teleport, dan aktor yang absen frame (A082/A152/A167/A193). Regresi A082/A193/A225 harus dikembalikan minimal ke kondisi v9. Render final dilarang sebelum gate PASS.
