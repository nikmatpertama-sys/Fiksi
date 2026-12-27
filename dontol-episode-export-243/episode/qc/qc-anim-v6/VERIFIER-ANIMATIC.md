# Verifier Animatic — fiksiGPT Tahap 5.0 B+J Putaran 3 (v6)

## Verdict akhir: FAIL — gate ditahan

Aksi **117 PASS / 133 FAIL dari 250**. Scene/VISUAL **2 PASS / 50 FAIL dari 52** (PASS hanya S005/V005 dan S013/V013). Syarat PASS gate adalah 100% V001–V052, 100% A001–A250 terbaca, urutan benar, prop kontinu, nol temuan. Syarat itu tidak terpenuhi.

## Metode

- `SCRIPT.md` dibaca utuh; skill fiksiGPT Tahap 5.0 B+J jadi kriteria: aksi literal harus bergerak terbaca, kontak tangan tepat target, reach→contact→lift / bawa→kontak→lepas, serah-terima menunjukkan perpindahan penguasaan, buka/tutup pada pivot, teks persis terbaca; pose/kamera/cut/ganti model bukan aksi.
- Animatic `qc-anim-v6/animatic-full.mp4` 640×360, 30 fps, 20.014 frame, 667,13 detik, MD5 `9da26e61666fae67ea7e833f2c9242b2`. Frame bukti awal/gerak/kontak/akhir tiap A001–A250 diperiksa visual dalam 50 contact sheet (5 aksi × 4 frame).
- Aksi ambigu diperiksa ulang dengan strip rapat 8 frame: A001, A004, A007, A011, A042, A063, A077, A086, A093, A097, A112, A134, A161, A164, A175, A188, A204, A220, A239, A247.
- Teks diperiksa full-res 640×360: layar rapat f23, laptop Nadia f9101, ponsel f10194, buku agen 02 f12239, catatan pindah f12449, grafik gabungan f14552.
- Diff antar-frame intra-v6 dihitung streaming grayscale 320×180 untuk seluruh 20.014 frame (median 1,242; 134 transisi ≤0,05; maks 89,538 di f14) dan ditulis per aksi di CSV sebagai bukti pendukung gerak, bukan pengganti penilaian visual. Diff v5↔v6 median 57,991 — v6 render yang berbeda total, bukan tambalan kecil.
- Batas rig CAS billboard tidak dihitung temuan bila gerak/kontak terbaca; kontak melayang, salah target, atau tidak terbaca di 640×360 tetap FAIL.

## Hitungan

| Kategori | PASS | FAIL | Total |
|---|---:|---:|---:|
| walk | 53 | 11 | 64 |
| kontak prop | 28 | 72 | 100 |
| ekspresi/hold | 22 | 47 | 69 |
| teks/data | 14 | 3 | 17 |

| Beat | PASS | FAIL | Total |
|---|---:|---:|---:|
| B01 | 18 | 18 | 36 |
| B02 | 22 | 13 | 35 |
| B03 | 9 | 28 | 37 |
| B04 | 15 | 21 | 36 |
| B05 | 16 | 18 | 34 |
| B06 | 23 | 26 | 49 |
| B07 | 14 | 9 | 23 |

## Perbandingan v5 (79 PASS / 171 FAIL, scene 1/52)

- Sembuh (FAIL v5 → PASS v6): **48** — A003, A006, A008, A011, A013, A014, A019, A023, A026, A028, A030, A033, A042, A053, A054, A059, A074, A077, A086, A097, A103, A104, A126, A134, A135, A141, A151, A153, A155, A156, A161, A182, A187, A189, A204, A205, A206, A213, A216, A222, A227, A232, A234, A241, A242, A244, A247, A248.
- Regresi (PASS v5 → FAIL v6): **10** — A037, A068, A091, A093, A109, A112, A119, A140, A180, A229.
- Tetap gagal: **123** aksi. Net +38 PASS, tetapi 133 FAIL tersisa.
- Sembuh penting: pesan grup Raka di ponsel kini terbaca penuh (A135), Dontol benar-benar berdiri di rapat Rabu (A187) dan di depan ruangan sebulan kemudian (A232), grafik 810 tidak lagi tampil di establishing sebulan kemudian (A228), laptop Raka dibuka/dilihat/ditutup (A204–A206), tepuk bahu penutup kontak (A247).
- Regresi penting: transisi flashback terbalik — kampung tampil f2963 sebelum fade (A037); Bu Lastri tidak tersenyum ke Dontol kecil (A068); buku catatan Dimas ganti state tertutup→terbuka tanpa pivot/tangan (A093); Dontol tidak berjalan masuk kantor (A109); laptop Nadia sudah terbuka menampilkan data sebelum dibuka/diketik (A112, merusak urutan A118/A120); Bu Sari berdiri, bukan duduk kepala meja, di rapat Rabu dan sebulan kemudian (A180, A229).
- Temuan baru/berlanjut yang menonjol di v6: ponsel tertinggal melayang di lantai kantor f10856 setelah gagal masuk saku (A142); karung beras teleport ke meja agen (A162); gelas teh diletakkan di bangku, bukan meja kecil (A175); helm lepas sebelum aksi melepas dan Dontol kembali di atas motor (A075).

## Pola kegagalan utama

1. **Kontak prop masih runtuh: 28 PASS / 72 FAIL dari 100.** Pulpen Bu Sari/Dontol/Nadia tidak terbaca diambil, diputar, menunjuk, atau diletakkan (A002, A004, A007, A015–A018, A113, A122–A124, A129); serah-terima buku+pensil tanpa kontak penerima dan pensil absen (A061, A063, A064, A066, A067); makan tanpa sendok ke piring/mulut (A080–A083); buku kecil berulang kali gagal ditutup/dimasukkan saku (A035, A036, A105, A106, A171, A214, A225, A226, A249, A250); label/karung/buku agen tanpa tangan penggerak (A160, A162, A163, A169); tepuk bahu rapat Rabu tidak kontak (A220).
2. **Ekspresi/gaze frontal: 22 PASS / 47 FAIL dari 69.** Menoleh/menatap target naskah berulang kali diganti wajah frontal ke kamera atau target di luar frame (A020, A022, A024, A045, A056, A058, A084, A085, A087, A088, A090, A096, A114, A125, A138, A140, A177, A190, A193, A195, A199–A203, A207, A209–A212, A221, A233, A236, A239, A240). Angguk, geleng, gemetar, bahu tegang, napas tertahan sebagian besar tidak terbaca (A049, A128, A157, A159, A188, A194, A208, A215).
3. **State awal salah posisi/prop absen.** Bu Sari berdiri bukan duduk kepala meja di tiga rapat (A001, A180, A229); pulpen-pulpen state awal absen (A002, A007, A113); buku di pangkuan Dontol tidak terbaca (A186); buku catatan agen di belakang meja tidak terbaca (A147).
4. **Teks pemicu belum lengkap bergantian.** Layar 380 (A009), dua baris laptop Nadia (A120), pesan ponsel (A135), grafik 810 (A197) terbaca. Tetapi halaman buku Dimas di meja makan hanya 01/430 — belakang 02/380 dan catatan pindah tidak bergantian (A102); di agen teks buku bergantian terbaca namun angka sama di laptop tidak ditampilkan (A164, A165); kata Jumat tidak pernah terbaca (A029, A034).
5. **Teleport/morph/ganti state.** Transisi flashback terbalik (A037); helm (A075); buku muncul terbuka dari saku (A098, A099); buku catatan ganti state (A093); karung beras teleport (A162); ponsel tertinggal melayang (A142); cast hilang di cut akhir jendela (A107, A108).
6. **Yang bekerja:** lokomosi/state 53/64, establishing dan urutan 52 scene secara lokasi benar, teks layar besar, berdiri/duduk Dontol, buka/tutup laptop dan buku kecil di beberapa titik, keluar-masuk ruangan.

## Daftar FAIL (133)

- A001 (V001/B01, walk) Bu Sari — duduk (state awal) → kursi kepala meja: Bu Sari berdiri di kiri meja f0-f6, bukan duduk di kursi kepala meja; f13 hilang dari frame
- A002 (V001/B01, kontak prop) Pulpen Bu Sari — tergeletak (state awal) → meja di depan Bu Sari: pulpen Bu Sari tidak terbaca di meja depannya f0-f13
- A004 (V001/B01, kontak prop) Raka — memegang → pulpen Raka di tangan kanan: tangan Raka terangkat f0-f13 tetapi pulpen di tangan kanan tidak terbaca pada 640x360
- A007 (V001/B01, kontak prop) Pulpen Dontol — tergeletak (state awal) → di atas buku kecil terbuka Dontol: buku kecil terbuka terlihat di meja, pulpen di atasnya tidak terbaca f0-f13
- A015 (V002/B01, kontak prop) Dontol — mengambil → pulpen yang tergeletak di atas buku kecilnya: tangan Dontol menyebar, pulpen tidak terlihat diambil dari atas buku f208-f252
- A016 (V002/B01, kontak prop) Dontol — memutar-mutar → pulpen itu di atas buku kecilnya: pulpen absen, tidak ada gerakan memutar-mutar di atas buku f252-f341
- A017 (V003/B01, kontak prop) Bu Sari — mengambil → pulpen yang sejak awal rapat tergeletak di meja di depannya: Bu Sari berdiri jauh dari meja, tidak menjangkau pulpen di depannya f1007-f1057
- A018 (V003/B01, kontak prop) Bu Sari — mengetuk pelan → meja dengan ujung pulpen itu: tidak ada ujung pulpen menyentuh meja; Bu Sari berdiri diam f1057-f1108
- A020 (V003/B01, ekspresi/hold) Semua tokoh di ruangan — menoleh → Bu Sari lalu Dontol: wajah-wajah frontal, tidak ada menoleh ke Bu Sari lalu Dontol terbaca f1133-f1209
- A022 (V004/B01, ekspresi/hold) Dontol — melihat → grafik di layar presentasi: pandangan Dontol frontal/turun, bukan ke grafik di layar belakangnya f1443-f1491
- A024 (V004/B01, ekspresi/hold) Rekan di sebelah Dontol (extra) — melirik → Dontol: extra di sebelah Dontol frontal, lirikan ke Dontol tidak terbaca f1538-f1562
- A025 (V004/B01, ekspresi/hold) Raka — melipat tangan menunggu → none: Raka di belakang, lipat tangan menunggu tidak terlihat f1538-f1562
- A029 (V006/B01, kontak prop) Dontol — menulis kata "Jumat" → buku kecilnya dengan pulpen yang sejak tadi di tangannya: pulpen tegak di buku tetapi gerakan menulis dan kata Jumat tidak terbaca f2865-f2885
- A031 (V006/B01, walk) Raka — kembali berjalan → kursi kosongnya di sisi kiri meja: Raka tetap berdiri menunjuk di samping kursi, tidak berjalan kembali duduk f2891-f2911
- A032 (V006/B01, kontak prop) Raka — menutup → laptopnya yang sejak awal rapat terbuka di meja depannya: laptop Raka tetap terbuka f2911-f2924, tidak ditutup
- A034 (V006/B01, walk) Dontol — tetap duduk menatap → tulisannya (kata Jumat) di buku kecil: Dontol duduk menunduk ke buku, tetapi tulisan Jumat di buku tidak terlihat f2924-f2937
- A035 (V006/B01, kontak prop) Dontol — menutup → buku kecilnya: buku kecil tetap terbuka di meja f2937-f2950
- A036 (V006/B01, kontak prop) Dontol — memasukkan → buku kecil itu ke saku kemejanya bersama pulpennya: buku tetap di meja f2950-f2956 lalu cut kampung; masuk saku tidak dieksekusi
- A037 (V007/B02, teks/data) Gambar ruang rapat — memudar (transisi pindah waktu) → halaman rumah kampung sore hari, masa SD Dontol: f2963 sudah halaman kampung sebelum fade gelap f3061; ruang rapat tidak memudar, urutan transisi terbalik
- A044 (V008/B02, kontak prop) Pak Darma — menepuk → karung padi paling ujung: tangan Pak Darma terangkat ke kepala/samping badan, tidak menepuk karung ujung f3226-f3326
- A045 (V008/B02, ekspresi/hold) Dontol kecil — menoleh → Pak Darma (bapaknya): Dontol kecil frontal, Pak Darma tidak dalam frame, menoleh tidak terbaca f3326-f3425
- A049 (V009/B02, ekspresi/hold) Dontol kecil — menggeleng kecil → none: kepala hanya miring sedih, gelengan kecil tidak terbaca f3749-f3770
- A056 (V010/B02, ekspresi/hold) Bu Lastri — menoleh → ke arah pagar (anak-anak): Bu Lastri frontal marah, menoleh ke pagar tidak terbaca f4100-f4160
- A058 (V011/B02, ekspresi/hold) Dontol kecil — menoleh dan mengangguk → Pak Darma: Dontol kecil frontal; menoleh ke Pak Darma dan angguk tidak terbaca f4307-f4322
- A061 (V011/B02, kontak prop) Pak Darma — mengambil → buku tulis kecil sampul cokelat beserta pensil pendek di atas meja kecil: buku+pensil tetap di meja f4380-f4409, tangan akimbo; reach-grasp-lift absen, pensil tidak ikut
- A063 (V011/B02, kontak prop) Pak Darma — menyerahkan → buku itu dengan pensil pendek terjepit di atas sampulnya ke Dontol kecil: buku berpindah ke sisi Dontol tanpa kontak tangan penerima; pensil terjepit di sampul absen f4513-f4580
- A064 (V011/B02, kontak prop) Dontol kecil — menerima dengan dua tangan → buku + pensil pendek dari Pak Darma: buku di samping Dontol, diterima dua tangan tidak terlihat f4580-f4650
- A066 (V012/B02, kontak prop) Dontol kecil — mengambil → pensil pendek yang diserahkan bersama buku: pensil pendek absen di buku terbuka f4778-f4826
- A067 (V012/B02, kontak prop) Dontol kecil — menulis → di buku kecil dengan pensil pendek tersebut: tidak ada pensil dan gerakan menulis di buku f4826-f4967
- A068 (V012/B02, ekspresi/hold) Bu Lastri — tersenyum → Dontol kecil, dari teras: Bu Lastri cemberut sepanjang jendela, senyum ke Dontol kecil absen f4826-f4967
- A069 (V012/B02, walk) Anak-anak kampung (extra) — bubar berjalan pergi → dari balik pagar: anak-anak tetap di balik pagar f4967, bubar berjalan pergi absen
- A075 (V014/B03, kontak prop) Dontol — melepas helm → helmnya: helm sudah lepas sejak f5210 dan melayang di belakang; f5260 Dontol kembali di atas motor, urutan rusak
- A076 (V014/B03, walk) Dontol — masuk berjalan → ke dalam rumah orang tua menuju meja makan: Dontol berjalan di halaman membawa helm, masuk ke dalam rumah tidak terlihat f5260-f5334
- A079 (V014/B03, kontak prop) Piring+sendok x4, nasi+lauk, buku catatan agen Dimas — tergeletak (state awal) → meja makan: piring di depan Pak Darma/Bu Lastri/Dimas/kursi Dontol, sendok di samping tiap piring, nasi+lauk di tengah, buku besar catatan agen di samping piring Dimas: piring, nasi/lauk, buku biru Dimas terlihat, tetapi sendok x4 di tiap piring tidak terbaca f5359-f5384
- A080 (V015/B03, kontak prop) Dontol — mengambil sendok → sendok yang tergeletak di samping piringnya: sendok muncul di tangan Dontol f5555 tanpa reach ke samping piring f5384-f5555
- A081 (V015/B03, kontak prop) Dontol — mulai makan → dari piringnya dengan sendok itu: sendok diam di dada, tidak ke piring/mulut f5555-f5812
- A082 (V015/B03, kontak prop) Pak Darma — makan → dari piringnya dengan sendoknya: sendok Pak Darma diam di tangan, gerakan makan absen f5555-f5812
- A083 (V015/B03, kontak prop) Bu Lastri — makan → dari piringnya dengan sendoknya: sendok Bu Lastri diam di tangan, gerakan makan absen f5555-f5812
- A084 (V015/B03, ekspresi/hold) Dimas — mencondongkan badan → ke arah Dontol: Dimas frontal diam, condong ke Dontol absen f5812-f5983
- A085 (V015/B03, ekspresi/hold) Pak Darma dan Bu Lastri — ikut menoleh menunggu jawaban → Dontol: Pak Darma dan Bu Lastri frontal, menoleh menunggu ke Dontol absen f5983-f6069
- A087 (V016/B03, ekspresi/hold) Bu Lastri — menatap khawatir → Dontol: Bu Lastri tersenyum frontal, Dontol di luar frame; tatap khawatir absen f6575-f6600
- A088 (V016/B03, ekspresi/hold) Dimas — menunduk → buku catatan agen yang tergeletak di samping piringnya: Dimas tegak frontal, buku catatan tidak dalam frame; menunduk absen f6575-f6600
- A089 (V017/B03, kontak prop) Pak Darma — menyandarkan punggung → sandaran kursinya: Pak Darma diam tegak, sandar punggung ke kursi absen f6896-f6969
- A090 (V017/B03, ekspresi/hold) Pak Darma — bicara tenang sambil menatap → Dontol: mulut Pak Darma bergerak tetapi gaze frontal dan Dontol absen frame f6969-f7117
- A091 (V017/B03, ekspresi/hold) Bu Lastri dan Dimas — mendengarkan → Pak Darma: Bu Lastri terlihat, Dimas absen frame; mendengarkan berdua tidak terbukti f6969-f7117
- A092 (V018/B03, kontak prop) Dimas — mengambil → buku catatan agen yang tergeletak di samping piringnya: buku biru diam di meja, tangan Dimas akimbo; mengambil absen f7369-f7440
- A093 (V018/B03, kontak prop) Dimas — membuka → buku catatan agen di meja di depannya: buku tertutup f7470 langsung terbuka f7480 tanpa tangan/pivot; ganti state, bukan membuka
- A094 (V018/B03, kontak prop) Dimas — membalik halaman-halaman → buku catatan agen terbuka: halaman tetap AGN-SKM-01 430, membalik halaman absen f7510-f7580
- A095 (V018/B03, kontak prop) Dontol — berhenti makan, sendok berhenti → di atas piringnya: sendok berhenti di dada, bukan di atas piring f7580-f7611
- A096 (V018/B03, ekspresi/hold) Dontol — menoleh → buku catatan agen Dimas: Dontol frontal kaget, menoleh ke buku Dimas absen f7580-f7611
- A098 (V019/B03, kontak prop) Dontol — mengeluarkan → buku tulis kecil sampul cokelat dan pulpennya dari saku kemejanya: buku kecil muncul terbuka di tangan f7639 tanpa keluar dari saku kemeja
- A099 (V019/B03, kontak prop) Dontol — membuka → buku kecil itu di meja: buku kecil sudah terbuka sejak awal jendela f7656-f7667
- A100 (V019/B03, kontak prop) Dontol — menulis sambil menatap → buku kecil dengan pulpen itu; pandangan ke Dimas: pulpen diam di buku kecil, gerakan menulis dan tatap ke Dimas absen f7667-f7700
- A101 (V020/B03, kontak prop) Dimas — membalik buku ke halaman-halaman depan → buku catatan agen terbuka di meja depannya: halaman tetap depan 01/430, membalik buku absen f7700-f7755
- A102 (V020/B03, teks/data) Kamera — mendekat, teks terbaca bergantian → halaman depan, halaman belakang, catatan pindah: hanya halaman 01/430 terbaca; halaman belakang 02/380 dan catatan pindah 3 November tidak bergantian f7755-f7848
- A105 (V021/B03, kontak prop) Dontol — menutup → buku kecil itu: buku kecil tetap terbuka f7937-f7972
- A106 (V021/B03, kontak prop) Dontol — memasukkan → buku kecil ke saku kemejanya bersama pulpennya: buku kecil tetap di meja/tangan, masuk saku bersama pulpen absen f7972-f8043
- A107 (V021/B03, ekspresi/hold) Pak Darma dan Bu Lastri — saling pandang → satu sama lain: orang tua frontal lalu cut kantor f8150; saling pandang absen
- A108 (V021/B03, kontak prop) Dimas — menutup pelan dan meletakkan kembali → buku catatan agennya di samping piringnya: buku catatan tetap terbuka f8043-f8096 lalu cut kantor; menutup+meletakkan absen
- A109 (V022/B04, walk) Dontol — berjalan masuk kantor membawa buku kecilnya → pintu masuk kantor -> area meja kerja: Dontol sudah di dalam kantor diam di belakang monitor, buku tidak terbaca; berjalan masuk absen f8150-f8258
- A112 (V022/B04, kontak prop) Nadia — sedang membuka laptop (state/aksi awal) → laptop di mejanya: laptop Nadia sudah terbuka menampilkan data sejak f8401; sedang membuka tidak dieksekusi
- A113 (V022/B04, kontak prop) Pulpen Nadia — tergeletak (state awal) → meja di samping laptopnya: pulpen Nadia tidak terlihat di meja samping laptop f8401-f8473
- A114 (V022/B04, ekspresi/hold) Nadia — menoleh → Dontol yang berhenti di samping mejanya: Nadia kaget frontal, Dontol di luar frame; menoleh absen f8473-f8509
- A116 (V023/B04, ekspresi/hold) Nadia — memutar kursinya menghadap → Dontol: Nadia frontal diam, kursi tidak terlihat berputar menghadap Dontol f8800-f8870
- A117 (V023/B04, kontak prop) Nadia — tangan berhenti → di atas keyboard laptop: tangan Nadia tidak terlihat di atas keyboard f8870-f8920
- A118 (V024/B04, kontak prop) Nadia — mengetik → laptopnya: tangan absen dan data sudah tampil; mengetik tidak dieksekusi f9042-f9125
- A119 (V024/B04, ekspresi/hold) Dontol — berdiri memegang buku kecil satu tangan → di samping meja Nadia: Dontol absen frame hanya lengan di tepi; berdiri memegang buku samping meja tidak terbukti f9042-f9077
- A121 (V024/B04, ekspresi/hold) Nadia — berhenti mengetik dan menatap layar → layar laptopnya: Nadia kaget frontal, tangan absen; berhenti mengetik+menatap layar absen f9125-f9200
- A122 (V025/B04, kontak prop) Nadia — mengambil → pulpen yang sejak tadi tergeletak di meja di samping laptopnya: lengan Nadia bergerak keluar, pulpen absen; mengambil absen f9463-f9533
- A123 (V025/B04, kontak prop) Nadia — menunjuk dengan ujung pulpen → baris "AGN-SKM-02, 380 paket" di layar: tidak ada pulpen menunjuk baris 380 di layar f9533-f9603
- A124 (V025/B04, kontak prop) Nadia — menunjuk dengan ujung pulpen → baris "AGN-SKM-01, 430 paket" di atasnya: tidak ada pulpen menunjuk baris 430 di layar f9603-f9673
- A125 (V026/B04, ekspresi/hold) Dontol — diam menatap → dua baris di layar laptop Nadia: Dontol kaget frontal, laptop di belakang kiri; diam menatap dua baris absen f9674-f9754
- A127 (V026/B04, kontak prop) Dontol — menggenggam lebih erat sampai sampul menekuk sedikit → buku kecilnya (sampul cokelat): buku diam di dada, genggaman mengerat dan sampul menekuk absen f9795-f9876
- A128 (V026/B04, ekspresi/hold) Dontol — bahu terangkat tegang → none: wajah tegang berkeringat tetapi bahu terangkat tidak terbaca f9876-f9916
- A129 (V027/B04, kontak prop) Nadia — meletakkan kembali pulpennya → meja di samping laptopnya: pulpen Nadia absen, meletakkan kembali absen f9916-f9981
- A133 (V028/B04, kontak prop) Ponsel Dontol — bergetar → di saku kemejanya: ponsel di saku tidak terlihat bergetar f10080-f10102
- A138 (V029/B04, ekspresi/hold) Dontol — menatap lama → layar ponselnya: gaze Dontol frontal, ponsel di samping badan; menatap lama layar absen f10309-f10525
- A139 (V029/B04, kontak prop) Dontol — jempol berhenti di atas kolom balasan tanpa mengetik → kolom balasan ponsel: jempol dan kolom balasan tidak terlihat f10525-f10669
- A140 (V029/B04, ekspresi/hold) Nadia — menatap menunggu → Dontol: Nadia mata tertutup/frontal, Dontol di luar frame f10669-f10741
- A142 (V030/B04, kontak prop) Dontol — memasukkan kembali ponsel → ke saku (kemejanya): ponsel turun ke samping badan f10798, tidak masuk saku; f10856 ponsel tertinggal melayang di lantai kantor
- A147 (V031/B05, kontak prop) Buku catatan agen Dimas — tergeletak (state awal) → di belakang meja di samping tumpukan paket: buku catatan di belakang meja samping tumpukan paket tidak terbaca f10947-f10983
- A150 (V031/B05, kontak prop) Warga paling depan (extra) — meletakkan → karung beras kecil di atas meja di depan Dimas: karung beras dipegang warga, tidak diletakkan di meja depan Dimas f10983-f11054
- A152 (V031/B05, kontak prop) Warga berikutnya lagi (extra penanya ongkir) — berdiri di samping dan menunjuk → papan tarif ongkir di dinding samping meja, ke arah Dimas: warga penanya tidak terlihat menunjuk papan tarif f10983-f11054
- A157 (V032/B05, ekspresi/hold) Dimas — mengangguk → Nadia, dari belakang meja agen: Dimas tertutup warga di depannya, angguk ke Nadia tidak terbaca f11429-f11480
- A158 (V032/B05, kontak prop) Warga pemilik paket baju (extra) — menoleh sambil mengangkat sedikit paket bajunya → Dimas: paket baju diam dipegang, menoleh+mengangkat sedikit absen f11480-f11537
- A159 (V033/B05, ekspresi/hold) Dimas — mengangguk → warga pemilik paket baju itu: Dimas tertutup warga, angguk tidak terbaca f11538-f11578
- A160 (V033/B05, kontak prop) Dimas — mengambil satu label → dari tumpukan label kosong yang tergeletak di meja di dekat rak paket: tumpukan label diam, tangan Dimas tidak menjangkau mengambil satu label f11578-f11658
- A162 (V033/B05, kontak prop) Dimas — menggeser karung beras warga paling depan → ke sisi meja dekat rak paket: karung beras muncul di meja dekat label f11779 tanpa digeser Dimas; teleport prop
- A163 (V033/B05, kontak prop) Dimas — menggeser buku catatan agen → dari belakang meja di samping tumpukan paket ke tengah meja menghadap Nadia dan Dontol: buku catatan tidak terbaca digeser ke tengah meja menghadap Nadia/Dontol f11819-f11939
- A164 (V034/B05, kontak prop) Nadia — membalik halaman pelan-pelan sambil mencocokkan → buku catatan agen di tengah meja dengan layar laptopnya: halaman berubah 01 ke 02 ke Pindah 3 Nov, tetapi tangan Nadia tidak membalik dan laptop untuk mencocokkan absen frame f12094-f12449
- A165 (V034/B05, teks/data) Kamera — mendekat, tulisan terbaca bergantian buku=laptop → halaman buku dan angka sama di layar laptop: teks buku bergantian terbaca, tetapi angka sama di layar laptop tidak ditampilkan bergantian f12094-f12449
- A166 (V034/B05, kontak prop) Dontol — mengeluarkan pulpen dari saku dan mencatat di buku kecil → pulpen dari saku kemejanya; buku kecilnya di samping Nadia: pulpen keluar saku dan mencatat di buku kecil absen f12171-f12449
- A167 (V034/B05, kontak prop) Dimas — melayani warga berikutnya → di ujung meja agen: Dimas tertutup warga, melayani warga berikutnya tidak terbaca f12450-f12667
- A169 (V035/B05, kontak prop) Dimas — menumpuk paket terakhir → ke rak paket: Dimas diam di belakang meja, menumpuk paket terakhir ke rak absen f12760-f12850
- A170 (V035/B05, kontak prop) Dontol — memasukkan pulpen kembali → ke saku kemejanya: pulpen absen, memasukkan kembali ke saku absen f12850-f12910
- A171 (V035/B05, kontak prop) Dontol — menutup buku kecil dan menatap ragu → buku kecilnya; Nadia: buku kecil tetap terbuka, gaze frontal; menutup+menatap ragu ke Nadia absen f12910-f12949
- A175 (V036/B05, kontak prop) Bu Lastri — meletakkan segelas teh → meja kecil di samping Dontol: gelas teh diletakkan di bangku samping Dontol f13378, meja kecil absen; target permukaan salah
- A177 (V037/B05, walk) Bu Lastri — menatap → anaknya Dontol: Bu Lastri tersenyum frontal di samping Dontol, menatap anaknya tidak terbaca f13555-f13609
- A180 (V038/B06, walk) Bu Sari — duduk (state awal) → kepala meja: Bu Sari berdiri di tepi kiri f13820, bukan duduk kepala meja
- A186 (V038/B06, walk) Dontol — duduk memegang buku kecil di pangkuan (state awal) → kursinya di meja, Nadia di sebelahnya: Dontol kecil di kanan meja, buku di pangkuan tidak terbaca f13778-f13863
- A188 (V039/B06, kontak prop) Buku kecil Dontol — gemetar sedikit → di tangan Dontol yang berdiri: buku diam di tangan, gemetar tidak terbaca; hanya keringat f14060-f14100
- A190 (V039/B06, ekspresi/hold) Dontol — menatap → Bu Sari: Dontol frontal, Bu Sari absen frame f14170-f14210
- A192 (V039/B06, kontak prop) Raka — melipat tangan → none: Raka kecil di belakang meja, lipat tangan tidak terlihat f14210-f14257
- A193 (V040/B06, ekspresi/hold) Dontol — menoleh → Raka: Dontol frontal tegang, menoleh ke Raka absen f14258-f14300
- A194 (V040/B06, ekspresi/hold) Dontol — menarik napas → none: ekspresi berubah tetapi tarikan napas tidak terbaca f14300-f14360
- A195 (V040/B06, ekspresi/hold) Dontol — kembali menatap tanpa duduk lagi → Bu Sari: Dontol tetap berdiri tetapi gaze frontal dan Bu Sari absen f14360-f14420
- A196 (V041/B06, kontak prop) Nadia — menekan tombol → laptopnya yang terbuka di depannya: tangan Nadia absen; layar tampil tanpa tekan tombol terbaca f14501-f14540
- A199 (V041/B06, ekspresi/hold) Bu Sari — mencondongkan badan membaca → layar grafik gabungan: Bu Sari berdiri kaget di kiri, condong membaca layar absen f14609-f14680
- A200 (V041/B06, ekspresi/hold) Raka — terdiam menatap → grafik gabungan itu: Raka frontal di meja, layar di belakangnya; terdiam menatap grafik absen f14609-f14680
- A201 (V042/B06, ekspresi/hold) Bu Sari — membaca layar sekali lagi → layar grafik gabungan: Bu Sari berdiri frontal marah, membaca layar sekali lagi absen f14740-f14828
- A202 (V042/B06, ekspresi/hold) Bu Sari — menoleh → Raka: Bu Sari frontal, menoleh ke Raka absen f14828-f14872
- A203 (V042/B06, ekspresi/hold) Rekan kantor (extra kelompok) — saling pandang tanpa bicara → satu sama lain: extra kaget frontal, saling pandang absen f14872-f14916
- A207 (V043/B06, ekspresi/hold) Raka — menatap canggung → Bu Sari: Raka canggung berkeringat tetapi gaze frontal dan Bu Sari absen f15028-f15051
- A208 (V044/B06, ekspresi/hold) Bu Sari — mengangguk pelan → ruangan/Dontol: Bu Sari tersenyum diam, angguk pelan tidak terbaca f15052-f15120
- A209 (V044/B06, ekspresi/hold) Bu Sari — menatap → Dontol yang masih berdiri memegang buku kecilnya: Dontol berdiri memegang buku terlihat f15143, tetapi gaze Bu Sari frontal f15120-f15220
- A210 (V044/B06, ekspresi/hold) Bu Sari — menatap bergantian → Raka dan Nadia: gaze Bu Sari frontal, menatap bergantian Raka-Nadia absen f15220-f15340
- A211 (V045/B06, ekspresi/hold) Dontol dan Raka — saling pandang kaget → satu sama lain: Dontol di tepi frame, Raka frontal; saling pandang kaget absen f15541-f15890
- A212 (V045/B06, ekspresi/hold) Nadia — menahan senyum → di sebelah Dontol: Nadia kecil kaget, menahan senyum tidak terbaca f15541-f15890
- A214 (V046/B06, kontak prop) Dontol — meletakkan buku kecilnya → di meja: buku tetap di tangan/pangkuan Dontol, tidak diletakkan di meja f16011-f16091
- A215 (V046/B06, kontak prop) Tangan Dontol — masih gemetar sedikit → di meja/dekat buku: tangan diam memegang buku, gemetar tidak terbaca f16091-f16131
- A220 (V047/B06, kontak prop) Raka — menepuk bahu sekali canggung → bahu Dontol: kepalan Raka terangkat f16300-f16360, tidak pernah kontak bahu Dontol
- A221 (V047/B06, ekspresi/hold) Dontol — menoleh → Raka: Dontol tersenyum frontal, menoleh ke Raka absen f16360-f16417
- A225 (V048/B06, kontak prop) Dontol — menutup buku tulis kecil sampul cokelatnya → buku kecil di meja depannya: buku di meja depan Dontol tidak terbaca ditutup f16497-f16557
- A226 (V048/B06, kontak prop) Dontol — memasukkan buku ke saku kemeja → saku kemejanya: buku muncul di dada/wajah Dontol f16596, masuk saku kemeja absen
- A229 (V049/B07, walk) Bu Sari — duduk (state awal) → kepala meja: Bu Sari berdiri di kiri meja, bukan duduk kepala meja f16755-f16814
- A233 (V049/B07, ekspresi/hold) Semua tokoh — menoleh menunggu tanpa bicara → Dontol di depan ruangan: tokoh-tokoh frontal kecil, menoleh menunggu ke Dontol tidak terbaca f16814-f16933
- A235 (V050/B07, kontak prop) Dontol — menulis sebentar → di buku kecilnya: pulpen absen, buku terbuka diam; menulis sebentar absen f17120-f17220
- A236 (V050/B07, ekspresi/hold) Dontol — mengangkat kepala dan menatap → Bu Sari: kepala Dontol tegak frontal, Bu Sari absen frame f17220-f17280
- A239 (V051/B07, ekspresi/hold) Bu Sari — mengangguk → Dontol/Raka: Bu Sari diam tersenyum, angguk tidak terbaca f17400-f17490
- A240 (V051/B07, ekspresi/hold) Raka — menoleh dan mengangguk sekali → Dontol: Raka frontal tersenyum diam, menoleh+angguk sekali ke Dontol absen f17490-f17671
- A245 (V052/B07, kontak prop) Bu Sari — mengumpulkan berkas di depannya → berkas di meja di depan Bu Sari: berkas diam di meja jauh, Bu Sari tidak mengumpulkan berkas di depannya f18530-f18726
- A249 (V052/B07, kontak prop) Dontol — menutup buku tulis kecil sampul cokelatnya → buku kecil di tangannya: buku sudah tertutup sejak awal jendela f19313-f19411
- A250 (V052/B07, walk) Dontol — memasukkan buku ke saku kemejanya sambil tetap berjalan keluar bareng Raka dan Nadia → saku kemejanya; pintu keluar ruangan: berjalan keluar bersama Raka+Nadia terbaca, tetapi buku tetap di tangan f19999, tidak masuk saku

## Daftar PASS (117)

A003, A005, A006, A008, A009, A010, A011, A012, A013, A014, A019, A021, A023, A026, A027, A028, A030, A033, A038, A039, A040, A041, A042, A043, A046, A047, A052, A048, A050, A051, A053, A054, A055, A057, A059, A060, A062, A065, A070, A071, A072, A073, A074, A077, A078, A086, A097, A103, A104, A110, A111, A115, A120, A126, A130, A131, A132, A134, A135, A136, A137, A141, A143, A144, A145, A146, A148, A149, A151, A153, A154, A155, A156, A161, A168, A172, A173, A174, A176, A178, A179, A181, A182, A183, A184, A185, A187, A189, A191, A197, A198, A204, A205, A206, A213, A216, A217, A218, A219, A222, A223, A224, A227, A228, A230, A231, A232, A234, A237, A238, A241, A242, A243, A244, A246, A247, A248

## Kesimpulan gate

FAIL. v6 jauh lebih baik dari v5 (+38 aksi, scene 1→2 PASS), tetapi 133 aksi dan 50 scene masih gagal, termasuk kontak prop inti, gaze, state Bu Sari, teks bergantian buku/laptop, dan beberapa teleport. Animatic belum boleh lanjut sebagai bukti Tahap 5.0; perbaiki temuan di atas lalu verifier fresh putaran berikutnya menilai ulang dari naskah.
