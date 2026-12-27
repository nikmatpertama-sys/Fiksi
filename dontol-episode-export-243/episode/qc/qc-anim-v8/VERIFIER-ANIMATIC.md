# Verifier Animatic — fiksiGPT 5.0 B+J Putaran 5, Dontol, Animatic v8

## Verdict

**FAIL — gate ditahan.** Aksi **175 PASS / 75 FAIL dari 250**. Scene/VISUAL **18 PASS / 34 FAIL dari 52**. PASS mensyaratkan 100% V, 100% A terbaca, urutan benar, prop kontinu, dan nol temuan; syarat itu tidak terpenuhi.

Urutan 52 scene/VISUAL dan lokasi per beat benar (B01 ruang rapat Senin, B02 flashback halaman kampung, B03 rumah orang tua Senin malam, B04 meja Nadia Selasa pagi, B05 agen kampung Selasa sore lalu teras malam, B06 ruang rapat Rabu pagi, B07 rapat sebulan kemudian). Kegagalan berada di eksekusi aksi, kontak prop, gaze, dan aktor absen di dalam scene.

## Metode

- `SCRIPT.md` dibaca utuh sebagai sumber kebenaran; tidak diubah. Skill fiksiGPT 5.0 B+J dipakai sebagai kriteria: aksi atomik harus terbaca awal → gerak → kontak/hasil → akhir; pose diam, kamera, cut, ganti state, dan teleport bukan aksi; teks/angka harus persis dan terbaca; prop state persisten.
- File diperiksa: `qc-anim-v8/animatic-full.mp4`, H.264 640×360, 30 fps, silent, 20.014 frame, 667,13 detik, MD5 `e707d97067f843badaee943d6535254d`.
- 656 frame unik diekstrak (634 frame bukti A001–A250 awal/gerak/kontak/akhir + awal/akhir scene), disusun 50 contact sheet berlabel (5 aksi × 4 frame) dan diinspeksi visual semuanya.
- 37 aksi ambigu diperiksa ulang dengan strip rapat 8 frame: A002, A007, A017, A018, A030, A033, A045, A049, A061, A063, A064, A066, A067, A069, A076, A080, A090, A098, A100, A122, A129, A134, A138, A140, A150, A157, A158, A164, A171, A186, A191, A207, A208, A209, A224, A235, A239.
- Teks diperiksa full-res 640×360: layar B01 (A009/A027), kata Jumat (A029/A034), buku Dimas B03 (A102), laptop Nadia (A120, f9101 terbaca dua baris AGN-SKM-01 430 / AGN-SKM-02 380), ponsel (A135, f10194 terbaca), buku+laptop agen (A165), grafik gabungan (A197, f14552 terbaca total 810 melewati batas 750).
- Diff intra-v8 streaming grayscale 320×180 seluruh 20.013 transisi: median mean-abs 1,669; 127 transisi ≤0,05; maksimum 88,33 pada f52→f53. Diff per aksi dicatat di `action-proof.csv` sebagai bukti pendukung gerak, bukan pengganti penilaian visual.
- Diff v7↔v8 pada 634 frame bukti: median mean-abs 24,14; nol frame identik, sehingga v8 dinilai dari nol, bukan mewarisi verdict v7.
- Batas rig CAS tidak dihitung temuan bila gerak/kontak terbaca; melayang, salah target, aktor absen, atau tidak terbaca pada 640×360 adalah FAIL.
- Validator struktural v8 PASS (52 scene, 250 aksi, 20.014 frame) hanya membuktikan struktur, bukan aksi tampil.

## Hitungan kategori

| Kategori | PASS | FAIL | Total |
|---|---:|---:|---:|
| ekspresi/hold | 43 | 26 | 69 |
| kontak prop | 57 | 43 | 100 |
| teks/data | 16 | 1 | 17 |
| walk | 59 | 5 | 64 |

## Hitungan beat

| Beat | PASS | FAIL | Total |
|---|---:|---:|---:|
| B01 | 26 | 10 | 36 |
| B02 | 32 | 3 | 35 |
| B03 | 25 | 12 | 37 |
| B04 | 26 | 10 | 36 |
| B05 | 18 | 16 | 34 |
| B06 | 32 | 17 | 49 |
| B07 | 16 | 7 | 23 |

Scene PASS (18): S001, S002, S005, S007, S009, S010, S011, S013, S014, S017, S020, S022, S028, S036, S037, S043, S046, S047.

## Perbandingan dengan v7 (161 PASS / 89 FAIL, scene 12/52)

- Sembuh FAIL→PASS: **20 aksi** — A035, A061, A063, A064, A067, A071, A075, A076, A090, A094, A100, A101, A138, A140, A147, A207, A209, A239, A241, A242.
- Regresi PASS→FAIL (temuan baru terhadap v7): **6 aksi** — A030, A080, A150, A164, A191, A235.
- Tetap gagal: **69 aksi**.
- Net **+14 PASS** (161→175); scene **12→18 PASS**.

Yang sembuh terutama serah-terima buku+pensil flashback (A061/A063/A064/A067), motor/helm/masuk rumah (A071/A075/A076), membalik halaman buku Dimas (A094/A101), dan tutup buku + senyum lega akhir (A241/A242). Regresi baru: tangan berhenti di atas kertas tertutup buku raksasa (A030), Dontol tidak mengambil sendok (A080), karung beras tidak diletakkan di meja (A150), Nadia tidak membalik buku agen (A164, buku dipegang Dimas), Nadia absen saat siap laptop (A191), dan menulis sebentar tanpa gerak menulis (A235).

## Pola kegagalan utama

1. **Kontak prop (43 FAIL, terbesar):** buku kecil berulang gagal masuk saku (A036/A106/A226/A250) dan pulpen/ponsel gagal kembali ke saku/meja (A129/A142/A170); makan tanpa sendok piring-mulut (A080–A083/A086); pulpen Nadia teleport dan tidak menunjuk dua baris (A122–A124); label/karung/buku agen bergerak tanpa tangan Dimas (A160–A163); buku Dimas tidak ditutup/diletakkan kembali (A108).
2. **Ekspresi/gaze frontal (26 FAIL):** menoleh/menatap target diganti wajah frontal atau target absen frame (A020/A022/A045/A085/A107/A190/A193/A233/A236); angguk wide shot tidak terbaca (A208/A240).
3. **Aktor absen/kamera menggantikan aksi:** Nadia absen A191, Bu Sari absen A201/A245, warga penanya tarif absen A152, Dimas tertutup paket A157/A159/A167.
4. **Teks hampir tuntas (16/17 PASS):** sisa A165 angka sama di laptop agen tidak terbaca; kata Jumat juga tidak terbaca pada A029/A034 (kategori kontak prop).
5. **Teleport/morph:** buku muncul dari dada bukan saku (A098), pulpen muncul/hilang tanpa grasp (A122/A129), halaman buku morph membesar seperti tenda saat menulis Jumat (A029/A030/A034), buku hilang dari meja tanpa ditutup (A225).
6. **Yang bekerja:** lokomosi/state 59/64, urutan/lokasi 52 scene, teks layar besar, establishing tiap beat, serah-terima flashback, motor/helm, buka/tutup laptop dan buku di beberapa tempat, tepuk bahu A220/A247 kontak.

## Daftar FAIL (75)

| ID | V | Beat | Kategori | Aktor | Verb → Target | Alasan (frame bukti di CSV) |
|---|---|---|---|---|---|---|
| A020 | V003 | B01 | ekspresi/hold | Semua tokoh di ruangan | menoleh → Bu Sari lalu Dontol | Semua tokoh tetap frontal wide shot; menoleh ke Bu Sari lalu Dontol tidak terbaca. |
| A022 | V004 | B01 | ekspresi/hold | Dontol | melihat → grafik di layar presentasi | Dontol menunduk/frontal; tatapan ke grafik layar tidak terbaca, kamera yang bergerak. |
| A024 | V004 | B01 | ekspresi/hold | Rekan di sebelah Dontol (extra) | melirik → Dontol | Rekan sebelah frontal; lirikan ke Dontol tidak terbaca. |
| A025 | V004 | B01 | ekspresi/hold | Raka | melipat tangan menunggu → none | Raka tidak melipat tangan; lengan terentang/akikimbo, pulpen di dekat telinga. |
| A029 | V006 | B01 | kontak prop | Dontol | menulis kata "Jumat" → buku kecilnya dengan pulpen yang sejak tadi di tangannya | Pulpen bergerak tetapi buku morph membesar seperti tenda; kata Jumat tidak terbaca. |
| A030 | V006 | B01 | kontak prop | Dontol | tangan berhenti → di atas kertas buku kecil | Buku raksasa miring menutup frame; tangan Dontol di atas kertas tidak terlihat. |
| A031 | V006 | B01 | walk | Raka | kembali berjalan → kursi kosongnya di sisi kiri meja | Raka tetap berdiri menunjuk di dekat kursi; berjalan kembali dan duduk tidak terbaca. |
| A032 | V006 | B01 | kontak prop | Raka | menutup → laptopnya yang sejak awal rapat terbuka di meja depannya | Laptop Raka tetap terbuka lalu cut ke buku; gerakan menutup laptop absen. |
| A034 | V006 | B01 | walk | Dontol | tetap duduk menatap → tulisannya (kata Jumat) di buku kecil | Buku raksasa menutup frame; tulisan Jumat tidak terbaca. |
| A036 | V006 | B01 | kontak prop | Dontol | memasukkan → buku kecil itu ke saku kemejanya bersama pulpennya | Buku tertutup dan pulpen berakhir di atas meja; masuk saku kemeja tidak terjadi. |
| A045 | V008 | B02 | ekspresi/hold | Dontol kecil | menoleh → Pak Darma (bapaknya) | Dontol kecil frontal menggaruk kepala; menoleh ke Pak Darma tidak terbaca. |
| A068 | V012 | B02 | ekspresi/hold | Bu Lastri | tersenyum → Dontol kecil, dari teras | Bu Lastri cemberut frontal; senyum ke Dontol kecil tidak terbaca. |
| A069 | V012 | B02 | walk | Anak-anak kampung (extra) | bubar berjalan pergi → dari balik pagar | Anak-anak muncul berdiri diam di luar pagar; bubar berjalan pergi tidak ditampilkan. |
| A080 | V015 | B03 | kontak prop | Dontol | mengambil sendok → sendok yang tergeletak di samping piringnya | Sendok tetap tergeletak di samping piring; tangan Dontol akikimbo, tidak mengambil sendok. |
| A081 | V015 | B03 | kontak prop | Dontol | mulai makan → dari piringnya dengan sendok itu | Sendok tidak bergerak dari piring ke mulut; makan tidak terbaca. |
| A082 | V015 | B03 | kontak prop | Pak Darma | makan → dari piringnya dengan sendoknya | Sendok Pak Darma tidak bergerak piring-mulut; makan tidak terbaca. |
| A083 | V015 | B03 | kontak prop | Bu Lastri | makan → dari piringnya dengan sendoknya | Sendok Bu Lastri diam di dada/meja; makan tidak terbaca. |
| A085 | V015 | B03 | ekspresi/hold | Pak Darma dan Bu Lastri | ikut menoleh menunggu jawaban → Dontol | Pak Darma dan Bu Lastri frontal; menoleh menunggu jawaban Dontol tidak terbaca. |
| A086 | V016 | B03 | kontak prop | Bu Lastri | meletakkan sendok → sendok yang tadi di tangannya ke samping piringnya | Sendok tetap di tangan/dada Bu Lastri; meletakkan di samping piring tidak terjadi. |
| A087 | V016 | B03 | ekspresi/hold | Bu Lastri | menatap khawatir → Dontol | Bu Lastri tersenyum frontal; tatapan khawatir ke Dontol tidak terbaca. |
| A092 | V018 | B03 | kontak prop | Dimas | mengambil → buku catatan agen yang tergeletak di samping piringnya | Buku catatan bergeser tanpa tangan Dimas mencapai/mengangkatnya. |
| A098 | V019 | B03 | kontak prop | Dontol | mengeluarkan → buku tulis kecil sampul cokelat dan pulpennya dari saku kemejanya | Buku kecil dan pulpen muncul di dada; asal saku kemeja tidak terbaca. |
| A106 | V021 | B03 | kontak prop | Dontol | memasukkan → buku kecil ke saku kemejanya bersama pulpennya | Buku dan pulpen berakhir di atas meja; masuk saku tidak terjadi. |
| A107 | V021 | B03 | ekspresi/hold | Pak Darma dan Bu Lastri | saling pandang → satu sama lain | Pak Darma dan Bu Lastri frontal; saling pandang tidak terbaca. |
| A108 | V021 | B03 | kontak prop | Dimas | menutup pelan dan meletakkan kembali → buku catatan agennya di samping piringnya | Buku catatan tetap terbuka miring lalu cut kantor; menutup dan meletakkan kembali absen. |
| A117 | V023 | B04 | kontak prop | Nadia | tangan berhenti → di atas keyboard laptop | Tangan Nadia tersembunyi di belakang laptop; berhenti di atas keyboard tidak terbaca. |
| A118 | V024 | B04 | kontak prop | Nadia | mengetik → laptopnya | Tangan mengetik absen; data muncul di layar tanpa gerak mengetik. |
| A122 | V025 | B04 | kontak prop | Nadia | mengambil → pulpen yang sejak tadi tergeletak di meja di samping laptopnya | Pulpen hilang dari meja lalu muncul di tangan dekat bahu; reach/grasp absen (teleport). |
| A123 | V025 | B04 | kontak prop | Nadia | menunjuk dengan ujung pulpen → baris "AGN-SKM-02, 380 paket" di layar | Ujung pulpen berada di dekat wajah/bahu Nadia, tidak menunjuk baris AGN-SKM-02 di layar. |
| A124 | V025 | B04 | kontak prop | Nadia | menunjuk dengan ujung pulpen → baris "AGN-SKM-01, 430 paket" di atasnya | Ujung pulpen tetap di dekat wajah/bahu, tidak menunjuk baris AGN-SKM-01. |
| A125 | V026 | B04 | ekspresi/hold | Dontol | diam menatap → dua baris di layar laptop Nadia | Dontol kaget frontal; tatapan ke dua baris laptop Nadia tidak terbaca. |
| A127 | V026 | B04 | kontak prop | Dontol | menggenggam lebih erat sampai sampul menekuk sedikit → buku kecilnya (sampul cokelat) | Buku diam di tangan; genggaman mengerat dan sampul menekuk tidak terbaca. |
| A129 | V027 | B04 | kontak prop | Nadia | meletakkan kembali pulpennya → meja di samping laptopnya | Pulpen hilang dari bahu lalu muncul di meja; tangan meletakkan absen (teleport). |
| A139 | V029 | B04 | kontak prop | Dontol | jempol berhenti di atas kolom balasan tanpa mengetik → kolom balasan ponsel | Jempol di atas kolom balasan tidak terlihat; ponsel digenggam tanpa detail jempol. |
| A142 | V030 | B04 | kontak prop | Dontol | memasukkan kembali ponsel → ke saku (kemejanya) | Ponsel tetap di tangan Dontol sampai akhir; masuk kembali ke saku tidak terjadi. |
| A150 | V031 | B05 | kontak prop | Warga paling depan (extra) | meletakkan → karung beras kecil di atas meja di depan Dimas | Karung beras dipegang lalu kamera cut ke papan tarif; meletakkan di meja depan Dimas tidak ditampilkan. |
| A152 | V031 | B05 | kontak prop | Warga berikutnya lagi (extra penanya ongkir) | berdiri di samping dan menunjuk → papan tarif ongkir di dinding samping meja, ke arah Dimas | Warga penanya absen; kamera hanya menampilkan papan tarif, gestur menunjuk absen. |
| A157 | V032 | B05 | ekspresi/hold | Dimas | mengangguk → Nadia, dari belakang meja agen | Dimas kecil tertutup Dontol/Nadia di foreground; angguk ke Nadia tidak terbaca. |
| A158 | V032 | B05 | kontak prop | Warga pemilik paket baju (extra) | menoleh sambil mengangkat sedikit paket bajunya → Dimas | Wajah warga tertutup paket; menoleh ke Dimas tidak terbaca meski paket terangkat sedikit. |
| A159 | V033 | B05 | ekspresi/hold | Dimas | mengangguk → warga pemilik paket baju itu | Dimas tertutup paket/absen; angguk ke warga paket baju tidak terbaca. |
| A160 | V033 | B05 | kontak prop | Dimas | mengambil satu label → dari tumpukan label kosong yang tergeletak di meja di dekat rak paket | Tumpukan label ditampilkan tetapi tangan Dimas mengambil satu label absen. |
| A161 | V033 | B05 | kontak prop | Dimas | menempel label → ke paket baju warga itu | Label muncul di paket tanpa tangan Dimas menempelkannya. |
| A162 | V033 | B05 | kontak prop | Dimas | menggeser karung beras warga paling depan → ke sisi meja dekat rak paket | Karung beras berpindah posisi tanpa tangan Dimas menggesernya. |
| A163 | V033 | B05 | kontak prop | Dimas | menggeser buku catatan agen → dari belakang meja di samping tumpukan paket ke tengah meja menghadap Nadia dan Dontol | Buku catatan bergeser di meja tanpa kontak tangan Dimas. |
| A164 | V034 | B05 | kontak prop | Nadia | membalik halaman pelan-pelan sambil mencocokkan → buku catatan agen di tengah meja dengan layar laptopnya | Halaman berubah tetapi buku dipegang Dimas; tangan Nadia akikimbo, bukan Nadia yang membalik/mencocokkan. |
| A165 | V034 | B05 | teks/data | Kamera | mendekat, tulisan terbaca bergantian buku=laptop → halaman buku dan angka sama di layar laptop | Teks buku terpotong dan angka sama di laptop tidak terbaca bergantian pada 640x360. |
| A166 | V034 | B05 | kontak prop | Dontol | mengeluarkan pulpen dari saku dan mencatat di buku kecil → pulpen dari saku kemejanya; buku kecilnya di samping Nadia | Pulpen muncul di tangan; asal saku kemeja tidak terbaca. |
| A167 | V034 | B05 | kontak prop | Dimas | melayani warga berikutnya → di ujung meja agen | Dimas tertutup paket warga; melayani warga berikutnya tidak terbaca. |
| A169 | V035 | B05 | kontak prop | Dimas | menumpuk paket terakhir → ke rak paket | Dimas diam di belakang meja; menumpuk paket terakhir ke rak absen. |
| A170 | V035 | B05 | kontak prop | Dontol | memasukkan pulpen kembali → ke saku kemejanya | Pulpen hilang dari buku/tangan; memasukkan kembali ke saku tidak ditampilkan. |
| A171 | V035 | B05 | kontak prop | Dontol | menutup buku kecil dan menatap ragu → buku kecilnya; Nadia | Buku tertutup tetapi tatapan ragu Dontol tidak mengarah ke Nadia di sampingnya. |
| A186 | V038 | B06 | walk | Dontol | duduk memegang buku kecil di pangkuan (state awal) → kursinya di meja, Nadia di sebelahnya | Buku dipegang di dada/depan wajah, bukan di pangkuan; state awal tidak sesuai. |
| A190 | V039 | B06 | ekspresi/hold | Dontol | menatap → Bu Sari | Dontol frontal, Bu Sari absen frame; tatapan ke Bu Sari tidak terbaca. |
| A191 | V039 | B06 | kontak prop | Nadia | siap dengan laptopnya → laptop terbuka di depannya, di sebelah Dontol | Nadia absen frame; yang tampil Raka dengan laptop tertutup, bukan Nadia siap dengan laptop terbuka. |
| A192 | V039 | B06 | kontak prop | Raka | melipat tangan → none | Raka tidak melipat tangan; lengan terentang/akikimbo. |
| A193 | V040 | B06 | ekspresi/hold | Dontol | menoleh → Raka | Dontol frontal wide shot; menoleh ke Raka tidak terbaca. |
| A195 | V040 | B06 | ekspresi/hold | Dontol | kembali menatap tanpa duduk lagi → Bu Sari | Dontol frontal; kembali menatap Bu Sari tidak terbaca. |
| A196 | V041 | B06 | kontak prop | Nadia | menekan tombol → laptopnya yang terbuka di depannya | Tangan Nadia menekan tombol laptop absen; grafik muncul tanpa kontak. |
| A199 | V041 | B06 | ekspresi/hold | Bu Sari | mencondongkan badan membaca → layar grafik gabungan | Bu Sari di tepi frame kaget; mencondongkan badan membaca layar tidak terbaca. |
| A200 | V041 | B06 | ekspresi/hold | Raka | terdiam menatap → grafik gabungan itu | Raka kaget frontal dengan grafik di belakangnya; tatapan ke grafik tidak terbaca. |
| A201 | V042 | B06 | ekspresi/hold | Bu Sari | membaca layar sekali lagi → layar grafik gabungan | Bu Sari absen/tepi frame; membaca layar sekali lagi tidak terbaca. |
| A203 | V042 | B06 | ekspresi/hold | Rekan kantor (extra kelompok) | saling pandang tanpa bicara → satu sama lain | Rekan kaget frontal; saling pandang tanpa bicara tidak terbaca. |
| A208 | V044 | B06 | ekspresi/hold | Bu Sari | mengangguk pelan → ruangan/Dontol | Bu Sari kecil di tepi frame; angguk pelan tidak terbaca pada 640x360. |
| A210 | V044 | B06 | ekspresi/hold | Bu Sari | menatap bergantian → Raka dan Nadia | Bu Sari frontal tersenyum; tatapan bergantian ke Raka dan Nadia tidak terbaca. |
| A211 | V045 | B06 | ekspresi/hold | Dontol dan Raka | saling pandang kaget → satu sama lain | Dontol dan Raka sama-sama kaget frontal; saling pandang tidak terbaca. |
| A212 | V045 | B06 | ekspresi/hold | Nadia | menahan senyum → di sebelah Dontol | Kepala Nadia netral di belakang meja; menahan senyum tidak terbaca. |
| A225 | V048 | B06 | kontak prop | Dontol | menutup buku tulis kecil sampul cokelatnya → buku kecil di meja depannya | Buku terbuka di tangan lalu hilang; gerakan menutup buku absen. |
| A226 | V048 | B06 | kontak prop | Dontol | memasukkan buku ke saku kemeja → saku kemejanya | Buku sudah hilang dan tangan akikimbo; memasukkan buku ke saku tidak ditampilkan. |
| A233 | V049 | B07 | ekspresi/hold | Semua tokoh | menoleh menunggu tanpa bicara → Dontol di depan ruangan | Semua tokoh kecil frontal wide shot; menoleh menunggu ke Dontol tidak terbaca. |
| A235 | V050 | B07 | kontak prop | Dontol | menulis sebentar → di buku kecilnya | Pulpen di samping buku terbuka tanpa gerak menulis di halaman. |
| A236 | V050 | B07 | ekspresi/hold | Dontol | mengangkat kepala dan menatap → Bu Sari | Dontol frontal, Bu Sari jauh/absen; mengangkat kepala menatap Bu Sari tidak terbaca. |
| A240 | V051 | B07 | ekspresi/hold | Raka | menoleh dan mengangguk sekali → Dontol | Raka kecil dan Dontol absen sebagian besar frame; menoleh dan angguk sekali tidak terbaca. |
| A244 | V052 | B07 | kontak prop | Nadia | menutup laptopnya → laptopnya di sisi meja | Laptop Nadia tetap terbuka lalu cut; gerakan menutup laptop absen. |
| A245 | V052 | B07 | kontak prop | Bu Sari | mengumpulkan berkas di depannya → berkas di meja di depan Bu Sari | Bu Sari absen frame; mengumpulkan berkas di depannya tidak ditampilkan. |
| A250 | V052 | B07 | walk | Dontol | memasukkan buku ke saku kemejanya sambil tetap berjalan keluar bareng Raka dan Nadia → saku kemejanya; pintu keluar ruangan | Buku tetap di tangan/dada saat berjalan keluar; masuk saku kemeja tidak terjadi. |

## Daftar PASS (175)

A001, A002, A003, A004, A005, A006, A007, A008, A009, A010, A011, A012, A013, A014, A015, A016, A017, A018, A019, A021, A023, A026, A027, A028, A033, A035, A037, A038, A039, A040, A041, A042, A043, A044, A046, A047, A052, A048, A049, A050, A051, A053, A054, A055, A056, A057, A058, A059, A060, A061, A062, A063, A064, A065, A066, A067, A070, A071, A072, A073, A074, A075, A076, A077, A078, A079, A084, A088, A089, A090, A091, A093, A094, A095, A096, A097, A099, A100, A101, A102, A103, A104, A105, A109, A110, A111, A112, A113, A114, A115, A116, A119, A120, A121, A126, A128, A130, A131, A132, A133, A134, A135, A136, A137, A138, A140, A141, A143, A144, A145, A146, A147, A148, A149, A151, A153, A154, A155, A156, A168, A172, A173, A174, A175, A176, A177, A178, A179, A180, A181, A182, A183, A184, A185, A187, A188, A189, A194, A197, A198, A202, A204, A205, A206, A207, A209, A213, A214, A215, A216, A217, A218, A219, A220, A221, A222, A223, A224, A227, A228, A229, A230, A231, A232, A234, A237, A238, A239, A241, A242, A243, A246, A247, A248, A249

## Kesimpulan gate

**FAIL — gate ditahan.** 75 aksi dan 34 scene belum terbukti sesuai naskah. Perbaikan prioritas: kontak saku buku/pulpen/ponsel, makan dengan sendok, pulpen Nadia menunjuk dua baris, tangan Dimas pada label/karung/buku agen, gaze menoleh/menatap ke target yang benar, dan aktor yang absen frame (A152/A191/A201/A245). Regresi A030/A080/A150/A164/A191/A235 harus dikembalikan minimal ke kondisi v7.
