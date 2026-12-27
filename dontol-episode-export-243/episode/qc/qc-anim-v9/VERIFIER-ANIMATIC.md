# Verifier Animatic — fiksiGPT 5.0 B+J Putaran 6, Dontol, Animatic v9

## Verdict

**FAIL — gate ditahan.** Aksi **198 PASS / 52 FAIL dari 250**. Scene/VISUAL **23 PASS / 29 FAIL dari 52**. PASS mensyaratkan 100% V, 100% A terbaca, urutan benar, prop kontinu, dan nol temuan; syarat itu tidak terpenuhi.

Urutan 52 scene/VISUAL dan lokasi per beat benar (B01 ruang rapat Senin, B02 flashback halaman kampung, B03 rumah orang tua Senin malam, B04 meja Nadia Selasa pagi, B05 agen kampung Selasa sore lalu teras malam, B06 ruang rapat Rabu pagi, B07 rapat sebulan kemudian). Kegagalan berada di eksekusi aksi, kontak prop/saku, gaze, dan aktor absen di dalam scene. Tidak ada aksi hilang/tertukar urutan antar-scene; yang hilang adalah eksekusi di dalam jendela aksinya, dan beberapa prop teleport/morph (pulpen A122/A129, buku dari dada A098/A106, buku agen membesar A107/A108).

## Metode

- `SCRIPT.md` dibaca utuh sebagai sumber kebenaran; tidak diubah. Skill fiksiGPT 5.0 B+J dipakai sebagai kriteria: aksi atomik harus terbaca awal → gerak → kontak/hasil → akhir; pose diam, kamera, cut, ganti state, dan teleport bukan aksi; teks/angka harus persis dan terbaca; prop state persisten dan kontinu.
- File diperiksa: `qc-anim-v9/animatic-full.mp4`, H.264 640×360, 30 fps, silent, 20.014 frame, 667,13 detik, MD5 `d10062c30d934b40b18484736eb2e896`.
- 656 frame unik diekstrak (frame bukti A001–A250 awal/gerak/kontak/akhir + awal/akhir scene), disusun 50 contact sheet berlabel (5 aksi × 4 frame) dan diinspeksi visual semuanya.
- 31 aksi ambigu diperiksa ulang dengan strip rapat 8 frame: A015, A018, A020, A022, A024, A030, A033, A045, A082, A083, A118, A119, A123, A124, A135, A157, A159, A163, A190, A192, A193, A195, A199, A201, A209, A212, A224, A235, A236, A240, A241.
- Teks diperiksa full-res 640×360: layar B01 (A009/A027 terbaca Agen Sukamaju/AGN-SKM-02/380/batas 750), kata JUMAT (A029/A034, f2895 terbaca), buku Dimas B03 (A102 terbaca bergantian), laptop Nadia (A120, f9101 terbaca dua baris AGN-SKM-01 430 / AGN-SKM-02 380), ponsel (A135 tidak tampil; ponsel baru muncul A138/A139), buku+laptop agen (A165, f12269 buku terpotong dan laptop hanya AGN-SKM-02 380), grafik gabungan (A197, f14552 terbaca total 810 melewati batas 750).
- Diff intra-v9 streaming grayscale 320×180 seluruh 20.013 transisi: median mean-abs 1,756; 140 transisi ≤0,05; maksimum 88,24. Diff per aksi dicatat di `action-proof.csv` sebagai bukti pendukung gerak, bukan pengganti penilaian visual.
- Batas rig CAS tidak dihitung temuan bila gerak/kontak terbaca; melayang, salah target, aktor absen, teleport, atau tidak terbaca pada 640×360 adalah FAIL.
- Validator struktural v9 PASS (52 scene, 250 aksi, 20.014 frame) hanya membuktikan struktur, bukan aksi tampil.

## Hitungan kategori

| Kategori | PASS | FAIL | Total |
|---|---:|---:|---:|
| ekspresi/hold | 54 | 15 | 69 |
| kontak prop | 70 | 30 | 100 |
| teks/data | 15 | 2 | 17 |
| walk | 59 | 5 | 64 |

## Hitungan beat

| Beat | PASS | FAIL | Total |
|---|---:|---:|---:|
| B01 | 28 | 8 | 36 |
| B02 | 32 | 3 | 35 |
| B03 | 32 | 5 | 37 |
| B04 | 27 | 9 | 36 |
| B05 | 20 | 14 | 34 |
| B06 | 40 | 9 | 49 |
| B07 | 19 | 4 | 23 |

Scene PASS (23): S001, S002, S005, S007, S009, S010, S011, S013, S014, S015, S017, S018, S020, S022, S036, S037, S039, S040, S043, S046, S047, S050, S051.

## Perbandingan dengan v8 (175 PASS / 75 FAIL, scene 18/52)

- Sembuh FAIL→PASS: **29 aksi** — A022, A029, A031, A034, A080, A081, A082, A083, A085, A086, A092, A118, A123, A124, A157, A159, A190, A191, A192, A193, A195, A199, A201, A208, A212, A225, A235, A236, A240.
- Regresi PASS→FAIL (temuan baru terhadap v8): **6 aksi** — A018, A033, A119, A135, A209, A224.
- Tetap gagal: **46 aksi**.
- Net **+23 PASS** (175→198); scene **18→23 PASS**.

Yang sembuh terutama makan dengan sendok (A080–A083/A086), menulis+menatap JUMAT (A029/A034), pulpen Nadia menunjuk dua baris (A123/A124), mengetik Nadia (A118), angguk Dimas (A157/A159), dan blok B06/B07 gaze/angguk (A190–A195/A199/A201/A208/A212/A225/A235/A236/A240). Regresi baru: ketuk meja Bu Sari tanpa kontak (A018), rekan tidak mulai berdiri (A033), Dontol absen di meja Nadia (A119), pesan ponsel tidak tampil (A135), tatapan Bu Sari ke Dontol hilang karena pan (A209), dan rekan tidak keluar ruangan (A224).

## Pola kegagalan utama

1. **Kontak prop (30 FAIL, terbesar):** buku/pulpen/ponsel gagal masuk-keluar saku (A036/A098/A106/A142/A166/A170/A226/A250), pulpen Nadia teleport (A122/A129), label/karung/buku agen bergerak tanpa tangan Dimas (A160–A163), Nadia tidak membalik buku agen (A164), buku Dimas tidak ditutup/diletakkan kembali (A108).
2. **Ekspresi/gaze frontal (15 FAIL):** menoleh/menatap target diganti wajah frontal atau target absen frame (A020/A024/A045/A125/A171/A200/A203/A210/A211/A233); senyum/khawatir tertukar (A068/A087).
3. **Aktor absen/kamera menggantikan aksi:** Dontol absen A119, ponsel absen A135, warga penanya tarif absen A152, Bu Sari absen A210, rekan tidak berdiri/keluar A033/A224.
4. **Teks (15/17 PASS):** sisa A135 pesan ponsel tidak tampil dan A165 angka sama buku=laptop tidak terbaca bergantian.
5. **Teleport/morph:** buku muncul dari dada bukan saku (A098/A106), pulpen muncul/hilang tanpa grasp (A122/A129), buku agen morph membesar (A107/A108), buku hilang dari meja tanpa masuk saku (A226).
6. **Yang bekerja:** lokomosi/state 59/64, urutan/lokasi 52 scene, teks layar besar, establishing tiap beat, serah-terima flashback, motor/helm, makan sendok, buka/tutup laptop dan buku di beberapa tempat, tepuk bahu A220/A247 kontak.

## Daftar FAIL (52)

| ID | V | Beat | Kategori | Aktor | Verb → Target | Alasan (frame bukti di CSV) |
|---|---|---|---|---|---|---|
| A018 | V003 | B01 | kontak prop | Bu Sari | mengetuk pelan → meja dengan ujung pulpen itu | Pulpen Bu Sari terangkat vertikal di samping kepala; ujung pulpen tidak menyentuh/mengetuk meja pada strip rapat f1042-f1123. |
| A020 | V003 | B01 | ekspresi/hold | Semua tokoh di ruangan | menoleh → Bu Sari lalu Dontol | Semua tokoh tetap frontal wide shot; urutan menoleh ke Bu Sari lalu Dontol tidak terbaca. |
| A024 | V004 | B01 | ekspresi/hold | Rekan di sebelah Dontol (extra) | melirik → Dontol | Rekan sebelah berbalik/frontal dan Dontol absen frame; lirikan ke Dontol tidak terbaca. |
| A025 | V004 | B01 | ekspresi/hold | Raka | melipat tangan menunggu → none | Raka duduk lengan terentang, tidak melipat tangan menunggu. |
| A030 | V006 | B01 | kontak prop | Dontol | tangan berhenti → di atas kertas buku kecil | Buku terbuka dengan JUMAT terbaca tetapi tangan Dontol berhenti di atas kertas tidak terlihat. |
| A032 | V006 | B01 | kontak prop | Raka | menutup → laptopnya yang sejak awal rapat terbuka di meja depannya | Laptop Raka tetap terbuka lalu kamera pindah; gerakan menutup laptop absen. |
| A033 | V006 | B01 | walk | Rekan kantor (extra kelompok) | mulai berdiri → kursi masing-masing mengelilingi meja | Tidak ada rekan yang mulai berdiri; kamera pindah ke Dontol/buku, semua tetap duduk. |
| A036 | V006 | B01 | kontak prop | Dontol | memasukkan → buku kecil itu ke saku kemejanya bersama pulpennya | Buku tertutup berakhir di atas meja; memasukkan buku+pulpen ke saku kemeja tidak terjadi. |
| A045 | V008 | B02 | ekspresi/hold | Dontol kecil | menoleh → Pak Darma (bapaknya) | Dontol kecil menggaruk kepala frontal/menunduk; menoleh ke Pak Darma tidak terbaca. |
| A068 | V012 | B02 | ekspresi/hold | Bu Lastri | tersenyum → Dontol kecil, dari teras | Bu Lastri cemberut frontal dari teras; senyum ke Dontol kecil tidak terbaca. |
| A069 | V012 | B02 | walk | Anak-anak kampung (extra) | bubar berjalan pergi → dari balik pagar | Anak-anak muncul berdiri diam; bubar berjalan pergi dari balik pagar tidak ditampilkan. |
| A087 | V016 | B03 | ekspresi/hold | Bu Lastri | menatap khawatir → Dontol | Bu Lastri tersenyum ke arah Dontol; tatapan khawatir tidak terbaca. |
| A098 | V019 | B03 | kontak prop | Dontol | mengeluarkan → buku tulis kecil sampul cokelat dan pulpennya dari saku kemejanya | Buku kecil+pulpen muncul di dada/meja; asal saku kemeja tidak terbaca (teleport). |
| A106 | V021 | B03 | kontak prop | Dontol | memasukkan → buku kecil ke saku kemejanya bersama pulpennya | Buku hilang ke dada dengan tangan akikimbo; masuk saku kemeja bersama pulpen tidak terbaca. |
| A107 | V021 | B03 | ekspresi/hold | Pak Darma dan Bu Lastri | saling pandang → satu sama lain | Pak Darma dan Bu Lastri frontal; saling pandang tidak terbaca, buku agen morph membesar. |
| A108 | V021 | B03 | kontak prop | Dimas | menutup pelan dan meletakkan kembali → buku catatan agennya di samping piringnya | Buku catatan agen tetap terbuka membesar lalu cut kantor; Dimas menutup+meletakkan kembali absen. |
| A117 | V023 | B04 | kontak prop | Nadia | tangan berhenti → di atas keyboard laptop | Tangan Nadia tersembunyi di belakang laptop; berhenti di atas keyboard tidak terbaca. |
| A119 | V024 | B04 | ekspresi/hold | Dontol | berdiri memegang buku kecil satu tangan → di samping meja Nadia | Dontol absen seluruh jendela aksi; hanya Nadia di meja, berdiri memegang buku di samping meja tidak ditampilkan. |
| A122 | V025 | B04 | kontak prop | Nadia | mengambil → pulpen yang sejak tadi tergeletak di meja di samping laptopnya | Pulpen hilang dari meja lalu muncul di tangan Nadia; reach/grasp absen (teleport). |
| A125 | V026 | B04 | ekspresi/hold | Dontol | diam menatap → dua baris di layar laptop Nadia | Dontol kaget frontal, laptop di belakang kiri; tatapan ke dua baris layar tidak terbaca. |
| A127 | V026 | B04 | kontak prop | Dontol | menggenggam lebih erat sampai sampul menekuk sedikit → buku kecilnya (sampul cokelat) | Buku diam di tangan; genggaman mengerat dan sampul menekuk tidak terbaca. |
| A129 | V027 | B04 | kontak prop | Nadia | meletakkan kembali pulpennya → meja di samping laptopnya | Pulpen di dekat wajah lalu muncul di meja; tangan meletakkan kembali absen (teleport). |
| A135 | V028 | B04 | teks/data | Kamera | mendekat, pesan terbaca jelas → layar ponsel Dontol | Ponsel/pesan Raka tidak tampil pada jendela aksi; kamera hanya wajah Dontol+Nadia, teks pesan tidak terbaca. |
| A139 | V029 | B04 | kontak prop | Dontol | jempol berhenti di atas kolom balasan tanpa mengetik → kolom balasan ponsel | Ponsel raksasa digenggam; jempol berhenti di atas kolom balasan tidak terlihat. |
| A142 | V030 | B04 | kontak prop | Dontol | memasukkan kembali ponsel → ke saku (kemejanya) | Ponsel hilang dari tangan; memasukkan kembali ke saku tidak ditampilkan. |
| A150 | V031 | B05 | kontak prop | Warga paling depan (extra) | meletakkan → karung beras kecil di atas meja di depan Dimas | Karung beras dipegang warga lalu hilang; meletakkan di meja depan Dimas tidak ditampilkan. |
| A152 | V031 | B05 | kontak prop | Warga berikutnya lagi (extra penanya ongkir) | berdiri di samping dan menunjuk → papan tarif ongkir di dinding samping meja, ke arah Dimas | Warga penanya absen menunjuk papan tarif; gestur menunjuk ke Dimas tidak ada. |
| A158 | V032 | B05 | kontak prop | Warga pemilik paket baju (extra) | menoleh sambil mengangkat sedikit paket bajunya → Dimas | Wajah warga frontal tertutup paket; menoleh ke Dimas tidak terbaca meski paket terangkat. |
| A160 | V033 | B05 | kontak prop | Dimas | mengambil satu label → dari tumpukan label kosong yang tergeletak di meja di dekat rak paket | Tumpukan label ditampilkan tetapi tangan Dimas mengambil satu label absen. |
| A161 | V033 | B05 | kontak prop | Dimas | menempel label → ke paket baju warga itu | Label/paket berubah tanpa tangan Dimas menempel label ke paket baju. |
| A162 | V033 | B05 | kontak prop | Dimas | menggeser karung beras warga paling depan → ke sisi meja dekat rak paket | Karung beras berpindah di meja tanpa kontak tangan Dimas menggesernya. |
| A163 | V033 | B05 | kontak prop | Dimas | menggeser buku catatan agen → dari belakang meja di samping tumpukan paket ke tengah meja menghadap Nadia dan Dontol | Buku catatan agen bergeser di meja tanpa kontak tangan Dimas. |
| A164 | V034 | B05 | kontak prop | Nadia | membalik halaman pelan-pelan sambil mencocokkan → buku catatan agen di tengah meja dengan layar laptopnya | Halaman berubah tetapi Nadia akikimbo; bukan Nadia yang membalik/mencocokkan buku dengan laptop. |
| A165 | V034 | B05 | teks/data | Kamera | mendekat, tulisan terbaca bergantian buku=laptop → halaman buku dan angka sama di layar laptop | Teks buku terpotong dan laptop hanya satu baris terbaca; angka sama buku=laptop bergantian tidak terbaca 640x360. |
| A166 | V034 | B05 | kontak prop | Dontol | mengeluarkan pulpen dari saku dan mencatat di buku kecil → pulpen dari saku kemejanya; buku kecilnya di samping Nadia | Pulpen muncul di tangan; asal saku kemeja tidak terbaca meski mencatat terlihat. |
| A167 | V034 | B05 | kontak prop | Dimas | melayani warga berikutnya → di ujung meja agen | Dimas tertutup paket/warga foreground; melayani warga berikutnya tidak terbaca. |
| A169 | V035 | B05 | kontak prop | Dimas | menumpuk paket terakhir → ke rak paket | Dimas bergerak di belakang meja; menumpuk paket terakhir ke rak absen. |
| A170 | V035 | B05 | kontak prop | Dontol | memasukkan pulpen kembali → ke saku kemejanya | Pulpen hilang dari buku/tangan; memasukkan kembali ke saku tidak ditampilkan. |
| A171 | V035 | B05 | kontak prop | Dontol | menutup buku kecil dan menatap ragu → buku kecilnya; Nadia | Buku tertutup tetapi tatapan ragu Dontol frontal, tidak mengarah ke Nadia. |
| A186 | V038 | B06 | walk | Dontol | duduk memegang buku kecil di pangkuan (state awal) → kursinya di meja, Nadia di sebelahnya | Buku dipegang vertikal di dada/perut, bukan di pangkuan; state awal tidak sesuai. |
| A196 | V041 | B06 | kontak prop | Nadia | menekan tombol → laptopnya yang terbuka di depannya | Tangan Nadia di dekat kepala/samping laptop; menekan tombol laptop absen, grafik muncul tanpa kontak. |
| A200 | V041 | B06 | ekspresi/hold | Raka | terdiam menatap → grafik gabungan itu | Raka kaget frontal dengan grafik di belakangnya; tatapan ke grafik tidak terbaca. |
| A203 | V042 | B06 | ekspresi/hold | Rekan kantor (extra kelompok) | saling pandang tanpa bicara → satu sama lain | Rekan kaget frontal; saling pandang tanpa bicara tidak terbaca. |
| A209 | V044 | B06 | ekspresi/hold | Bu Sari | menatap → Dontol yang masih berdiri memegang buku kecilnya | Bu Sari keluar frame/kamera pan wide; tatapan ke Dontol berdiri tidak terbaca. |
| A210 | V044 | B06 | ekspresi/hold | Bu Sari | menatap bergantian → Raka dan Nadia | Bu Sari absen frame; tatapan bergantian ke Raka dan Nadia tidak ditampilkan. |
| A211 | V045 | B06 | ekspresi/hold | Dontol dan Raka | saling pandang kaget → satu sama lain | Raka absen, Dontol kaget frontal; saling pandang kaget tidak terbaca. |
| A224 | V048 | B06 | walk | Rekan kantor (extra kelompok) | mulai berdiri dan keluar ruangan berjalan → pintu keluar ruang rapat | Tidak ada rekan berdiri/keluar ruangan pada jendela aksi; kamera ke Nadia/Dontol dan buku. |
| A226 | V048 | B06 | kontak prop | Dontol | memasukkan buku ke saku kemeja → saku kemejanya | Buku sudah hilang dan tangan menunjuk/akikimbo; memasukkan buku ke saku tidak ditampilkan. |
| A233 | V049 | B07 | ekspresi/hold | Semua tokoh | menoleh menunggu tanpa bicara → Dontol di depan ruangan | Semua tokoh kecil frontal wide shot; menoleh menunggu ke Dontol tidak terbaca. |
| A244 | V052 | B07 | kontak prop | Nadia | menutup laptopnya → laptopnya di sisi meja | Laptop Nadia tetap terbuka lalu cut; gerakan menutup laptop absen. |
| A245 | V052 | B07 | kontak prop | Bu Sari | mengumpulkan berkas di depannya → berkas di meja di depan Bu Sari | Bu Sari duduk diam, berkas di meja; mengumpulkan berkas tidak ditampilkan. |
| A250 | V052 | B07 | walk | Dontol | memasukkan buku ke saku kemejanya sambil tetap berjalan keluar bareng Raka dan Nadia → saku kemejanya; pintu keluar ruangan | Buku tetap di tangan/dada saat berjalan keluar; masuk saku kemeja tidak terjadi. |

## Daftar PASS (198)

A001, A002, A003, A004, A005, A006, A007, A008, A009, A010, A011, A012, A013, A014, A015, A016, A017, A019, A021, A022, A023, A026, A027, A028, A029, A031, A034, A035, A037, A038, A039, A040, A041, A042, A043, A044, A046, A047, A052, A048, A049, A050, A051, A053, A054, A055, A056, A057, A058, A059, A060, A061, A062, A063, A064, A065, A066, A067, A070, A071, A072, A073, A074, A075, A076, A077, A078, A079, A080, A081, A082, A083, A084, A085, A086, A088, A089, A090, A091, A092, A093, A094, A095, A096, A097, A099, A100, A101, A102, A103, A104, A105, A109, A110, A111, A112, A113, A114, A115, A116, A118, A120, A121, A123, A124, A126, A128, A130, A131, A132, A133, A134, A136, A137, A138, A140, A141, A143, A144, A145, A146, A147, A148, A149, A151, A153, A154, A155, A156, A157, A159, A168, A172, A173, A174, A175, A176, A177, A178, A179, A180, A181, A182, A183, A184, A185, A187, A188, A189, A190, A191, A192, A193, A194, A195, A197, A198, A199, A201, A202, A204, A205, A206, A207, A208, A212, A213, A214, A215, A216, A217, A218, A219, A220, A221, A222, A223, A225, A227, A228, A229, A230, A231, A232, A234, A235, A236, A237, A238, A239, A240, A241, A242, A243, A246, A247, A248, A249

## Kesimpulan gate

**FAIL — gate ditahan.** 52 aksi dan 29 scene belum terbukti sesuai naskah. Perbaikan prioritas: kontak saku buku/pulpen/ponsel, tangan Dimas pada label/karung/buku agen, Nadia membalik buku agen, gaze menoleh/menatap ke target yang benar, dan aktor/prop yang absen frame (A119/A135/A152/A210). Regresi A018/A033/A119/A135/A209/A224 harus dikembalikan minimal ke kondisi v8. Render final dilarang sebelum gate PASS.
