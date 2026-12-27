# Verifier Animatic — fiksiGPT Tahap 5.0 B+J Putaran 4 (v7)

## Verdict akhir: FAIL — gate ditahan

Aksi **161 PASS / 89 FAIL dari 250**. Scene/VISUAL **12 PASS / 40 FAIL dari 52** (PASS: S001, S002, S005, S007, S009, S010, S022, S028, S036, S037, S046, S047). Syarat PASS gate adalah 100% V001–V052, 100% A001–A250 terbaca, urutan benar, prop kontinu, nol temuan. Syarat itu tidak terpenuhi; animatic belum boleh lanjut ke render final.

## Metode

- `SCRIPT.md` dibaca utuh (tidak diubah); skill fiksiGPT 5.0 B+J jadi kriteria: aksi literal harus bergerak terbaca awal→gerak→kontak/hasil→akhir, kontak tangan tepat target, reach→contact→lift / bawa→kontak→lepas, serah-terima menunjukkan perpindahan penguasaan, buka/tutup pada pivot, teks persis terbaca sebelum reaksi; pose/kamera/cut/ganti model bukan aksi.
- Animatic `qc-anim-v7/animatic-full.mp4` 640×360, 30 fps, silent, 20.014 frame, 667,13 detik, MD5 `f050b934606d7c877e68067234aa7694`. Frame bukti awal/gerak/kontak/akhir tiap A001–A250 (634 frame unik) diperiksa visual dalam 50 contact sheet (5 aksi × 4 frame, berlabel Axxx+frame).
- Aksi ambigu diperiksa ulang dengan strip rapat 8 frame: A002, A007, A015, A016, A017, A018, A020, A025, A029, A033, A044, A049, A058, A061, A063, A066, A067, A071, A079, A080, A084, A086, A088, A089, A092, A099, A105, A114, A116, A122, A128, A150, A156, A161, A164, A166, A186, A188, A194, A208, A209, A215, A220, A224, A235, A239, A241, A244, A245.
- Teks diperiksa full-res 640×360: layar rapat 380 f23 (Agen Sukamaju / September-November / AGN-SKM-02 380 paket di bawah batas sewa 750 paket — terbaca), laptop Nadia f9101 (AGN-SKM-01 Sep-2 Nov 430 paket; AGN-SKM-02 3-30 Nov 380 paket — terbaca, singkatan bulan), ponsel f10194 (Grup Kantor, Raka: agen tutup Jumat ini, Dontol data terakhir dibereskan — terbaca), buku agen di agen f12239 (laptop hanya parsial SKM-02/paket — tidak terbaca bergantian), grafik gabungan f14552 (Agen Sukamaju September-November, total 810 paket, AGN-SKM-01 430 + AGN-SKM-02 380 melewati batas 750 — terbaca). Kata "Jumat" di buku kecil tidak terbaca pada crop full-res f2895.
- Diff antar-frame intra-v7 dihitung streaming grayscale 320×180 untuk seluruh 20.014 frame (median mean-abs 1,355; 160 transisi ≤0,05; maks 88,796 pada transisi f1985→f1986) dan ditulis per aksi di CSV sebagai bukti pendukung gerak, bukan pengganti penilaian visual. Diff v6↔v7 per frame median 35,919, nol frame identik (≤0,05) — v7 render berbeda total, sehingga PASS v6 dinilai ulang dari nol, bukan diwarisi.
- Urutan 52 scene/VISUAL dan lokasi per beat benar (tidak ada scene masa depan mendahului); kegagalan adalah eksekusi aksi/kontak/gaze/prop di dalam scene, bukan urutan scene. `frames-changed.json` berisi tepat 133 ID FAIL v6.
- Batas rig CAS billboard tidak dihitung temuan bila gerak/kontak terbaca; kontak melayang, salah target, aktor absen frame, atau tidak terbaca di 640×360 tetap FAIL.
- Tidak ada render ulang, perubahan kode, naskah, skill, atau zip dalam verifikasi ini; hanya `action-proof.csv`, `scene-proof.csv`, dan file ini yang diisi/ditulis di `qc-anim-v7/`.

## Hitungan

| Kategori | PASS | FAIL | Total |
|---|---:|---:|---:|
| ekspresi/hold | 36 | 33 | 69 |
| kontak prop | 52 | 48 | 100 |
| teks/data | 16 | 1 | 17 |
| walk | 57 | 7 | 64 |

| Beat | PASS | FAIL | Total |
|---|---:|---:|---:|
| B01 | 26 | 10 | 36 |
| B02 | 27 | 8 | 35 |
| B03 | 20 | 17 | 37 |
| B04 | 24 | 12 | 36 |
| B05 | 19 | 15 | 34 |
| B06 | 31 | 18 | 49 |
| B07 | 14 | 9 | 23 |

## Perbandingan v6 (117 PASS / 133 FAIL, scene 2/52)

- Sembuh (FAIL v6 → PASS v7): **50** — A001, A002, A004, A007, A015, A016, A017, A018, A037, A044, A049, A056, A058, A066, A079, A080, A084, A088, A089, A091, A093, A095, A096, A099, A102, A105, A109, A112, A113, A114, A116, A119, A121, A128, A133, A150, A164, A175, A177, A180, A188, A194, A202, A214, A215, A220, A221, A229, A235, A249.
- Regresi (PASS v6 → FAIL v7): **6** — A071, A086, A161, A241, A242, A244.
- Tetap gagal: **83** aksi. Net +44 PASS; scene 2 → 12 PASS, tetapi 89 FAIL tersisa.
- Sembuh penting: state awal rapat Senin (Bu Sari duduk kepala meja A001, pulpen-pulpen A002/A004/A007), ambil+putar pulpen Dontol (A015/A016), ambil+ketuk pulpen Bu Sari (A017/A018), transisi flashback kini rapat→gelap→kampung (A037), tepuk karung (A044), geleng (A049), teks buku Dimas bergantian 01/430 → 02/380 → catatan pindah (A102), Dontol jalan masuk kantor membawa buku (A109), laptop Nadia tertutup→terbuka (A112) dengan pulpen di meja (A113), ponsel bergetar terlihat di saku (A133), karung beras diletakkan ke meja (A150), halaman buku agen dibalik Nadia (A164), teh diletakkan di meja kecil (A175), Bu Sari duduk kepala meja Rabu dan sebulan kemudian (A180/A229), buku gemetar (A188/A215), tepuk bahu Rabu kini kontak (A220), menulis sebentar sebulan kemudian (A235), tutup buku penutup (A249).
- Regresi penting: Dontol dewasa tidak terlihat mengendarai motor meninggalkan kota, motor parsial tanpa pengendara (A071); Bu Lastri tidak meletakkan sendok, sendok tetap di tangan (A086); label muncul di paket tanpa tangan Dimas menempel (A161); Dontol di luar frame saat menutup buku dan tersenyum lega sebulan kemudian, kamera menahan tanaman (A241/A242); Nadia absen saat menutup laptopnya di akhir (A244).

## Pola kegagalan utama

1. **Kontak prop masih terbesar: 52 PASS / 48 FAIL dari 100.** Serah-terima buku+pensil flashback tanpa reach/kontak penerima (A061/A063/A064); makan tanpa sendok ke piring/mulut (A081–A083) dan sendok Bu Lastri tidak diletakkan (A086); buku kecil berulang kali gagal masuk saku (A036/A106/A226/A250) dan pulpen gagal kembali ke saku/meja (A129/A170); pulpen Nadia hilang dari meja tanpa grasp lalu tidak menunjuk dua baris layar (A122–A124); label/karung/buku agen bergerak tanpa tangan Dimas (A160–A163); buku catatan Dimas bergeser sendiri (A092) dan tidak ditutup/diletakkan kembali (A108); helm lepas sebelum aksi melepas (A075).
2. **Ekspresi/gaze frontal: 36 PASS / 33 FAIL dari 69.** Menoleh/menatap target naskah berulang kali diganti wajah frontal atau target jauh/absen frame (A020/A022/A024/A045/A085/A087/A090/A125/A138/A140/A190/A193/A195/A199–A203/A207/A209–A212/A233/A236/A240). Angguk Bu Sari/Raka di wide shot tidak terbaca 640×360 (A208/A239).
3. **Aktor absen frame / kamera menggantikan aksi.** Dontol absen pada tutup buku+senyum lega (A241/A242), Nadia absen pada tutup laptop akhir (A244), pengendara absen (A071), orang tua saling pandang tanpa Pak Darma (A107). Kamera ke layar/tanaman/zoom-out tidak dihitung eksekusi.
4. **Teks pemicu hampir tuntas: 16 PASS / 1 FAIL dari 17.** Layar 380, dua baris laptop Nadia, pesan ponsel, buku Dimas bergantian, dan grafik 810 terbaca. Sisa: angka sama di laptop saat pencocokan di agen tidak terbaca bergantian (A165); di luar kategori teks, kata "Jumat" tidak terbaca (A029/A034).
5. **Teleport/morph/ganti state.** Buku muncul di pinggang Pak Darma (A061) lalu di tangan Dontol kecil tanpa serah-terima; buku kecil muncul dari tangan bukan saku (A098) dan hilang dari meja tanpa ditutup (A225); karung/buku agen bergeser tanpa penggerak (A162/A163); ponsel tetap menggantung di pinggang sesudah gagal masuk saku (A142, terbawa jalan A143); halaman buku morph seperti tenda saat menulis Jumat (A029).
6. **Yang bekerja:** lokomosi/state 57/64, urutan dan lokasi 52 scene, teks layar besar, establishing tiap beat, buka/tutup laptop dan buku di beberapa titik, keluar-masuk ruangan, tepuk bahu dua kali kontak (A220/A247).

## Daftar FAIL (89)

- A020 (V003/B01, ekspresi/hold) Semua tokoh di ruangan — menoleh → Bu Sari lalu Dontol: wajah-wajah frontal f1133-f1209; menoleh ke Bu Sari lalu Dontol tidak terbaca, kamera zoom-out bukan aksi
- A022 (V004/B01, ekspresi/hold) Dontol — melihat → grafik di layar presentasi: kamera pindah ke layar f1455-f1467; gaze Dontol frontal/turun, tidak melihat grafik
- A024 (V004/B01, ekspresi/hold) Rekan di sebelah Dontol (extra) — melirik → Dontol: extra sebelah Dontol frontal f1538-f1562; lirikan ke Dontol tidak terbaca
- A025 (V004/B01, ekspresi/hold) Raka — melipat tangan menunggu → none: Raka di belakang tangan terangkat memegang pulpen f1538-f1562; lipat tangan menunggu absen
- A029 (V006/B01, kontak prop) Dontol — menulis kata "Jumat" → buku kecilnya dengan pulpen yang sejak tadi di tangannya: pulpen bergerak di halaman f2865-f2895 tetapi kata Jumat tidak pernah terbaca; halaman morph seperti tenda
- A031 (V006/B01, walk) Raka — kembali berjalan → kursi kosongnya di sisi kiri meja: Raka tetap berdiri menunjuk di samping kursi f2902-f2922; berjalan kembali dan duduk absen
- A032 (V006/B01, kontak prop) Raka — menutup → laptopnya yang sejak awal rapat terbuka di meja depannya: laptop Raka tetap terbuka f2922-f2934; menutup absen
- A034 (V006/B01, walk) Dontol — tetap duduk menatap → tulisannya (kata Jumat) di buku kecil: Dontol duduk menunduk f2934-f2942 tetapi tulisan Jumat di buku tidak terlihat
- A035 (V006/B01, kontak prop) Dontol — menutup → buku kecilnya: buku kecil tetap terbuka di meja f2942-f2952; menutup absen
- A036 (V006/B01, kontak prop) Dontol — memasukkan → buku kecil itu ke saku kemejanya bersama pulpennya: buku tetap terbuka di meja f2952-f2963; masuk saku bersama pulpen absen
- A045 (V008/B02, ekspresi/hold) Dontol kecil — menoleh → Pak Darma (bapaknya): Dontol kecil frontal f3326-f3425; menoleh ke Pak Darma tidak terbaca
- A061 (V011/B02, kontak prop) Pak Darma — mengambil → buku tulis kecil sampul cokelat beserta pensil pendek di atas meja kecil: buku+pensil di meja f4380 lalu muncul di pinggang Pak Darma f4397 tanpa reach/grasp/lift; tangan akimbo
- A063 (V011/B02, kontak prop) Pak Darma — menyerahkan → buku itu dengan pensil pendek terjepit di atas sampulnya ke Dontol kecil: buku tetap di pinggang Pak Darma f4513-f4580; serah ke Dontol kecil dan pensil terjepit sampul absen
- A064 (V011/B02, kontak prop) Dontol kecil — menerima dengan dua tangan → buku + pensil pendek dari Pak Darma: Dontol kecil tidak menerima dengan dua tangan f4580-f4650; buku tetap di Pak Darma
- A067 (V012/B02, kontak prop) Dontol kecil — menulis → di buku kecil dengan pensil pendek tersebut: Dontol kecil kecil di balik karung f4826-f4967; pensil dan gerakan menulis di buku tidak terbaca
- A068 (V012/B02, ekspresi/hold) Bu Lastri — tersenyum → Dontol kecil, dari teras: Bu Lastri cemberut lalu hilang dari frame f4826-f4967; tersenyum ke Dontol kecil absen
- A069 (V012/B02, walk) Anak-anak kampung (extra) — bubar berjalan pergi → dari balik pagar: anak-anak tetap di balik pagar f4826-f4967; bubar berjalan pergi absen
- A071 (V013/B02, walk) Dontol dewasa — mengendarai motor meninggalkan kota → jalan keluar kota, sore hari: motor parsial di tepi kiri f4985-f5012, pengendara Dontol dewasa absen; mengendarai meninggalkan kota tidak terbukti
- A075 (V014/B03, kontak prop) Dontol — melepas helm → helmnya: helm sudah lepas dan melayang di belakang kepala sejak f5210; f5260 Dontol kembali duduk di motor, urutan melepas rusak
- A076 (V014/B03, walk) Dontol — masuk berjalan → ke dalam rumah orang tua menuju meja makan: Dontol duduk di motor f5260-f5297 lalu hilang; berjalan masuk rumah menuju meja makan absen
- A081 (V015/B03, kontak prop) Dontol — mulai makan → dari piringnya dengan sendok itu: sendok diam di dada Dontol f5555-f5812; sendok ke piring/mulut absen
- A082 (V015/B03, kontak prop) Pak Darma — makan → dari piringnya dengan sendoknya: sendok Pak Darma diam di tangan f5555-f5812; gerakan makan absen
- A083 (V015/B03, kontak prop) Bu Lastri — makan → dari piringnya dengan sendoknya: sendok Bu Lastri diam di tangan f5555-f5812; gerakan makan absen
- A085 (V015/B03, ekspresi/hold) Pak Darma dan Bu Lastri — ikut menoleh menunggu jawaban → Dontol: Pak Darma dan Bu Lastri frontal f5983-f6069; menoleh menunggu ke Dontol absen
- A086 (V016/B03, kontak prop) Bu Lastri — meletakkan sendok → sendok yang tadi di tangannya ke samping piringnya: sendok tetap di tangan Bu Lastri f6524-f6575 (sendok lain sudah di meja); meletakkan ke samping piring absen
- A087 (V016/B03, ekspresi/hold) Bu Lastri — menatap khawatir → Dontol: Bu Lastri tersenyum frontal f6575-f6600; tatap khawatir ke Dontol absen
- A090 (V017/B03, ekspresi/hold) Pak Darma — bicara tenang sambil menatap → Dontol: mulut Pak Darma bergerak tetapi gaze frontal f6969-f7117; menatap Dontol absen
- A092 (V018/B03, kontak prop) Dimas — mengambil → buku catatan agen yang tergeletak di samping piringnya: buku catatan bergeser sendiri ke Dimas f7369-f7440; tangan Dimas akimbo, mengambil tanpa kontak
- A094 (V018/B03, kontak prop) Dimas — membalik halaman-halaman → buku catatan agen terbuka: halaman tetap AGN-SKM-01/430 f7510-f7580; membalik halaman-halaman absen
- A098 (V019/B03, kontak prop) Dontol — mengeluarkan → buku tulis kecil sampul cokelat dan pulpennya dari saku kemejanya: buku kecil muncul di tangan Dontol f7634-f7656 tanpa keluar saku kemeja; pulpen bersama absen
- A100 (V019/B03, kontak prop) Dontol — menulis sambil menatap → buku kecil dengan pulpen itu; pandangan ke Dimas: pulpen diam di buku kecil dan gaze bukan ke Dimas f7667-f7700; menulis sambil menatap Dimas absen
- A101 (V020/B03, kontak prop) Dimas — membalik buku ke halaman-halaman depan → buku catatan agen terbuka di meja depannya: halaman tetap depan 01/430 f7700-f7755; membalik ke halaman-halaman depan absen
- A106 (V021/B03, kontak prop) Dontol — memasukkan → buku kecil ke saku kemejanya bersama pulpennya: buku kecil tetap di tangan Dontol f7972-f8043; masuk saku bersama pulpen absen
- A107 (V021/B03, ekspresi/hold) Pak Darma dan Bu Lastri — saling pandang → satu sama lain: Pak Darma absen, Bu Lastri frontal lalu cut kantor f8043-f8150; saling pandang absen
- A108 (V021/B03, kontak prop) Dimas — menutup pelan dan meletakkan kembali → buku catatan agennya di samping piringnya: buku catatan tetap terbuka f8043-f8096 lalu cut; menutup pelan dan meletakkan kembali samping piring absen
- A117 (V023/B04, kontak prop) Nadia — tangan berhenti → di atas keyboard laptop: tangan Nadia absen di balik meja/laptop f8870-f8920; tangan berhenti di atas keyboard tidak terbukti
- A118 (V024/B04, kontak prop) Nadia — mengetik → laptopnya: tangan absen dan data sudah tampil sejak laptop dibuka; mengetik f9042-f9125 absen, urutan data mendahului ketik
- A122 (V025/B04, kontak prop) Nadia — mengambil → pulpen yang sejak tadi tergeletak di meja di samping laptopnya: pulpen kuning hilang dari meja f9463-f9533 tanpa reach/grasp tangan Nadia terbaca
- A123 (V025/B04, kontak prop) Nadia — menunjuk dengan ujung pulpen → baris "AGN-SKM-02, 380 paket" di layar: tidak ada pulpen menunjuk baris AGN-SKM-02/380 di layar f9533-f9603
- A124 (V025/B04, kontak prop) Nadia — menunjuk dengan ujung pulpen → baris "AGN-SKM-01, 430 paket" di atasnya: tidak ada pulpen menunjuk baris AGN-SKM-01/430 di layar f9603-f9673
- A125 (V026/B04, ekspresi/hold) Dontol — diam menatap → dua baris di layar laptop Nadia: Dontol kaget frontal, laptop jauh di kiri f9674-f9754; diam menatap dua baris absen
- A127 (V026/B04, kontak prop) Dontol — menggenggam lebih erat sampai sampul menekuk sedikit → buku kecilnya (sampul cokelat): buku diam di dada f9795-f9876; genggaman mengerat dan sampul menekuk absen
- A129 (V027/B04, kontak prop) Nadia — meletakkan kembali pulpennya → meja di samping laptopnya: pulpen Nadia tidak kembali terlihat di meja samping laptop f9916-f9981; meletakkan kembali absen
- A138 (V029/B04, ekspresi/hold) Dontol — menatap lama → layar ponselnya: gaze Dontol frontal, ponsel di samping badan f10309-f10525; menatap lama layar absen
- A139 (V029/B04, kontak prop) Dontol — jempol berhenti di atas kolom balasan tanpa mengetik → kolom balasan ponsel: jempol dan kolom balasan tidak terlihat f10525-f10669
- A140 (V029/B04, ekspresi/hold) Nadia — menatap menunggu → Dontol: Nadia frontal f10669-f10741; menatap menunggu ke Dontol absen
- A142 (V030/B04, kontak prop) Dontol — memasukkan kembali ponsel → ke saku (kemejanya): ponsel tetap menggantung di pinggang f10760-f10798; masuk saku absen
- A147 (V031/B05, kontak prop) Buku catatan agen Dimas — tergeletak (state awal) → di belakang meja di samping tumpukan paket: buku catatan di belakang meja samping tumpukan paket tidak terbaca f10947-f10983
- A152 (V031/B05, kontak prop) Warga berikutnya lagi (extra penanya ongkir) — berdiri di samping dan menunjuk → papan tarif ongkir di dinding samping meja, ke arah Dimas: warga penanya tidak terlihat menunjuk papan tarif ongkir f10983-f11054
- A157 (V032/B05, ekspresi/hold) Dimas — mengangguk → Nadia, dari belakang meja agen: Dimas tertutup warga/paket di depannya f11429-f11480; angguk ke Nadia tidak terbaca
- A158 (V032/B05, kontak prop) Warga pemilik paket baju (extra) — menoleh sambil mengangkat sedikit paket bajunya → Dimas: paket baju diam dipegang, warga frontal f11480-f11537; menoleh sambil mengangkat sedikit absen
- A159 (V033/B05, ekspresi/hold) Dimas — mengangguk → warga pemilik paket baju itu: Dimas tertutup warga f11538-f11578; angguk ke warga paket baju tidak terbaca
- A160 (V033/B05, kontak prop) Dimas — mengambil satu label → dari tumpukan label kosong yang tergeletak di meja di dekat rak paket: tumpukan label diam, tangan Dimas tidak menjangkau mengambil satu label f11578-f11658
- A161 (V033/B05, kontak prop) Dimas — menempel label → ke paket baju warga itu: label putih muncul di paket baju f11658-f11739 tanpa tangan Dimas menempel; kontak absen
- A162 (V033/B05, kontak prop) Dimas — menggeser karung beras warga paling depan → ke sisi meja dekat rak paket: karung beras bergeser di meja f11739-f11819 tanpa tangan Dimas; teleport/geser tanpa penggerak
- A163 (V033/B05, kontak prop) Dimas — menggeser buku catatan agen → dari belakang meja di samping tumpukan paket ke tengah meja menghadap Nadia dan Dontol: buku catatan muncul di tengah meja f11819-f11939 tanpa digeser Dimas; kontak penggerak absen
- A165 (V034/B05, teks/data) Kamera — mendekat, tulisan terbaca bergantian buku=laptop → halaman buku dan angka sama di layar laptop: teks buku bergantian tetapi angka sama di layar laptop tidak terbaca bergantian f12094-f12449 (laptop hanya SKM-02/paket parsial f12239)
- A166 (V034/B05, kontak prop) Dontol — mengeluarkan pulpen dari saku dan mencatat di buku kecil → pulpen dari saku kemejanya; buku kecilnya di samping Nadia: pulpen hijau muncul di tangan di atas buku f12171-f12449 tanpa keluar saku; mencatat dari saku tidak terbukti
- A167 (V034/B05, kontak prop) Dimas — melayani warga berikutnya → di ujung meja agen: Dimas tertutup warga f12450-f12667; melayani warga berikutnya di ujung meja tidak terbaca
- A169 (V035/B05, kontak prop) Dimas — menumpuk paket terakhir → ke rak paket: Dimas diam di belakang meja f12760-f12850; menumpuk paket terakhir ke rak absen
- A170 (V035/B05, kontak prop) Dontol — memasukkan pulpen kembali → ke saku kemejanya: pulpen tetap di tangan/buku f12850-f12910; memasukkan kembali ke saku absen
- A171 (V035/B05, kontak prop) Dontol — menutup buku kecil dan menatap ragu → buku kecilnya; Nadia: buku menutup f12949 tetapi gaze Dontol frontal, bukan menatap ragu ke Nadia f12910-f12949
- A186 (V038/B06, walk) Dontol — duduk memegang buku kecil di pangkuan (state awal) → kursinya di meja, Nadia di sebelahnya: Dontol kecil jauh di kanan meja f13778-f13863; buku kecil di pangkuan tidak terbaca 640x360
- A190 (V039/B06, ekspresi/hold) Dontol — menatap → Bu Sari: Dontol frontal, Bu Sari absen frame dekat f14170-f14210; menatap Bu Sari absen
- A192 (V039/B06, kontak prop) Raka — melipat tangan → none: Raka hanya kepala di belakang meja f14210-f14257; lipat tangan tidak terlihat
- A193 (V040/B06, ekspresi/hold) Dontol — menoleh → Raka: Dontol frontal tegang f14258-f14300; menoleh ke Raka absen
- A195 (V040/B06, ekspresi/hold) Dontol — kembali menatap tanpa duduk lagi → Bu Sari: Dontol tetap berdiri tetapi gaze frontal f14360-f14420; kembali menatap Bu Sari absen
- A196 (V041/B06, kontak prop) Nadia — menekan tombol → laptopnya yang terbuka di depannya: tangan Nadia absen; layar tampil f14501-f14540 tanpa tekan tombol terbaca
- A199 (V041/B06, ekspresi/hold) Bu Sari — mencondongkan badan membaca → layar grafik gabungan: Bu Sari kaget frontal di kiri f14609-f14680; condong membaca layar absen
- A200 (V041/B06, ekspresi/hold) Raka — terdiam menatap → grafik gabungan itu: Raka frontal, layar di belakangnya f14609-f14680; terdiam menatap grafik absen
- A201 (V042/B06, ekspresi/hold) Bu Sari — membaca layar sekali lagi → layar grafik gabungan: Bu Sari gaze turun/frontal f14740-f14828; membaca layar sekali lagi absen
- A203 (V042/B06, ekspresi/hold) Rekan kantor (extra kelompok) — saling pandang tanpa bicara → satu sama lain: extra kaget frontal f14872-f14916; saling pandang tanpa bicara absen
- A207 (V043/B06, ekspresi/hold) Raka — menatap canggung → Bu Sari: Raka canggung frontal, Bu Sari di tepi/absen f15028-f15051; menatap canggung ke Bu Sari absen
- A208 (V044/B06, ekspresi/hold) Bu Sari — mengangguk pelan → ruangan/Dontol: Bu Sari jauh kecil f15052-f15120; angguk pelan tidak terbaca 640x360
- A209 (V044/B06, ekspresi/hold) Bu Sari — menatap → Dontol yang masih berdiri memegang buku kecilnya: Bu Sari jauh kecil frontal f15120-f15220; menatap Dontol berdiri tidak terbaca
- A210 (V044/B06, ekspresi/hold) Bu Sari — menatap bergantian → Raka dan Nadia: gaze Bu Sari frontal jauh f15220-f15340; menatap bergantian Raka-Nadia absen
- A211 (V045/B06, ekspresi/hold) Dontol dan Raka — saling pandang kaget → satu sama lain: Dontol kaget frontal, Raka kecil jauh f15541-f15890; saling pandang kaget absen
- A212 (V045/B06, ekspresi/hold) Nadia — menahan senyum → di sebelah Dontol: Nadia kecil kaget f15541-f15890; menahan senyum tidak terbaca
- A225 (V048/B06, kontak prop) Dontol — menutup buku tulis kecil sampul cokelatnya → buku kecil di meja depannya: buku terbuka di meja f16497 lalu hilang f16557; menutup buku di meja depan tidak terbaca
- A226 (V048/B06, kontak prop) Dontol — memasukkan buku ke saku kemeja → saku kemejanya: buku absen, Dontol hanya kepala di meja f16557-f16596; memasukkan buku ke saku absen
- A233 (V049/B07, ekspresi/hold) Semua tokoh — menoleh menunggu tanpa bicara → Dontol di depan ruangan: tokoh-tokoh frontal kecil f16814-f16933; menoleh menunggu ke Dontol tidak terbaca
- A236 (V050/B07, ekspresi/hold) Dontol — mengangkat kepala dan menatap → Bu Sari: kepala Dontol tegak frontal, Bu Sari jauh/absen f17220-f17280; menatap Bu Sari absen
- A239 (V051/B07, ekspresi/hold) Bu Sari — mengangguk → Dontol/Raka: Bu Sari jauh kecil f17400-f17490; angguk tidak terbaca 640x360
- A240 (V051/B07, ekspresi/hold) Raka — menoleh dan mengangguk sekali → Dontol: Raka frontal tersenyum diam f17490-f17671; menoleh dan angguk sekali ke Dontol absen
- A241 (V051/B07, kontak prop) Dontol — menutup buku kecilnya pelan-pelan → buku kecil terbuka di tangannya: Dontol di luar frame, kamera menahan tanaman f17671-f17852; menutup buku pelan absen
- A242 (V051/B07, ekspresi/hold) Dontol — tersenyum lega → ruangan/Bu Sari: Dontol absen frame f17852-f17943; tersenyum lega absen
- A244 (V052/B07, kontak prop) Nadia — menutup laptopnya → laptopnya di sisi meja: Nadia absen frame f18530-f18726; menutup laptopnya tidak terbukti (laptop tepi kanan tanpa aktor)
- A245 (V052/B07, kontak prop) Bu Sari — mengumpulkan berkas di depannya → berkas di meja di depan Bu Sari: berkas diam di pangkuan Bu Sari f18530-f18726; mengumpulkan berkas di depannya absen
- A250 (V052/B07, walk) Dontol — memasukkan buku ke saku kemejanya sambil tetap berjalan keluar bareng Raka dan Nadia → saku kemejanya; pintu keluar ruangan: berjalan keluar bersama terbaca tetapi buku tetap di tangan f19411-f19999; masuk saku kemeja absen

## Daftar PASS (161)

A001, A002, A003, A004, A005, A006, A007, A008, A009, A010, A011, A012, A013, A014, A015, A016, A017, A018, A019, A021, A023, A026, A027, A028, A030, A033, A037, A038, A039, A040, A041, A042, A043, A044, A046, A047, A048, A049, A050, A051, A052, A053, A054, A055, A056, A057, A058, A059, A060, A062, A065, A066, A070, A072, A073, A074, A077, A078, A079, A080, A084, A088, A089, A091, A093, A095, A096, A097, A099, A102, A103, A104, A105, A109, A110, A111, A112, A113, A114, A115, A116, A119, A120, A121, A126, A128, A130, A131, A132, A133, A134, A135, A136, A137, A141, A143, A144, A145, A146, A148, A149, A150, A151, A153, A154, A155, A156, A164, A168, A172, A173, A174, A175, A176, A177, A178, A179, A180, A181, A182, A183, A184, A185, A187, A188, A189, A191, A194, A197, A198, A202, A204, A205, A206, A213, A214, A215, A216, A217, A218, A219, A220, A221, A222, A223, A224, A227, A228, A229, A230, A231, A232, A234, A235, A237, A238, A243, A246, A247, A248, A249

## Kesimpulan gate

FAIL. v7 jauh lebih baik dari v6 (+44 aksi, scene 2→12 PASS, 50 sembuh lawan 6 regresi), tetapi 89 aksi dan 40 scene masih gagal, termasuk kontak prop inti, gaze frontal, aktor absen frame, dan prop teleport/tidak masuk saku. Animatic belum boleh lanjut sebagai bukti Tahap 5.0; perbaiki temuan di atas lalu verifier fresh putaran berikutnya menilai ulang dari naskah.
