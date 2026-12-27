# Verifier Fresh Independen — Gate Animatic fiksiGPT Tahap 5.0 J Putaran 2 — Dontol
## Verdict akhir: **FAIL**
Satu kegagalan saja menahan gate (skill Tahap 5.0 J). Putaran 2 membaik dari putaran 1 (54 PASS/196 FAIL) menjadi **79/250 aksi PASS, 171/250 aksi FAIL; 1/52 scene/VISUAL PASS (hanya V013), 51/52 FAIL**, tetapi syarat PASS (100% V tercakup, 100% A terbaca dieksekusi, urutan benar, prop kontinu, nol temuan) jauh dari terpenuhi. Animatic tidak boleh lanjut ke render full. Perbaiki data/kode di owner yang benar, jalankan ulang validator, render ulang animatic full-episode, dan verifier fresh mengulang dari awal — bukan cuplikan aksi yang gagal saja.
## Metode
- Kriteria: skill `~/workspace/custom-skills/fiksiGPT/SKILL.md` Tahap 5.0, terutama **B** (tiap aksi VISUAL wajib tampak bergerak; teks/angka persis dan terbaca; kontak tangan benar; aksi literal tidak diganti simbol/montage/reaksi generik/pose diam; tidak ada aksi karangan) dan **J** (verifier fresh membaca SCRIPT.md sendiri utuh, menonton animatic full, bukti frame awal/gerak/kontak/akhir per aksi; PASS hanya 100% V, 100% A terbaca, urutan benar, prop kontinu, nol temuan).
- `SCRIPT.md` dibaca utuh dari awal sampai akhir oleh verifier putaran 2 (7 beat, 52 baris VISUAL, daftar properti, cek diri) sebelum menilai frame. Naskah tidak diubah.
- File diperiksa: `qc-anim-v5/animatic-full.mp4` — ffprobe: **640x360, 30 fps, 20014 frame, 667,13 detik, silent** (format J terpenuhi). MD5 berbeda dari v4; perbandingan frame-per-frame v4-vs-v5 (320x180 grayscale) median mean-abs-diff 43,39 dan 0 frame identik — ini render yang benar-benar baru, bukan file lama, sehingga tiap temuan putaran 1 diperiksa ulang dari visual v5, bukan diasumsikan.
- Untuk **setiap** aksi A001-A250 diekstrak frame bukti awal/gerak/kontak/akhir dari `animation/action-events.json` (635 frame unik) dan diperiksa visual dalam 32 contact sheet berlabel Axxx/Vxxx/frame (4 frame per aksi).
- Audit gerak antar-frame atas **seluruh** 20014 frame (320x180 grayscale, mean abs diff per frame): hanya 2 frame nyaris statis (<=0,05), 99,2% frame diff >0,5, median 2,46, maksimum 68,30 di f10875 (cut ke agen). Gambar hampir selalu bergerak, tetapi gerak dominan kamera (pan/zoom/glide/cut reframe) — diff tidak dihitung sebagai eksekusi aksi; nilai per aksi dicatat di `action-proof.csv` (`diff_mean_abs`, `diff_max_abs`).
- 32 aksi ambigu (walk/kontak/ekspresi/state) diperiksa ulang dengan strip rapat 8 frame: A010, A012, A021, A043, A047, A051, A055, A057, A065, A076, A093, A112, A115, A131, A134, A136, A137, A141, A148, A150, A155, A164, A167, A173, A177, A180, A200, A205, A206, A217, A220, A246.
- Teks/data diperiksa full-res 640x360 pada f33, f1917, f7801, f9101, f10194, f12132, f14566, f16755.
- `scene-sequence.json`: 52 scene/52 visual berurutan V001-V052, frame 0-20013, tumpang tindih hanya frame batas bersama; `still_segments` turun dari 249 (49 still, putaran 1) menjadi 81 (36 still) — konsisten dengan berkurangnya ganti-still, tetapi pose diam + kamera tetap menggantikan mayoritas aksi tangan/ekspresi. Indeks hanya dipakai sebagai peta frame/ID; verdict dari naskah vs animatic. Laporan perbaikan implementer tidak dipercaya dan tidak dipakai.
- Kaidah keras sesuai tugas: pose still berganti bukan eksekusi; hold/ekspresi yang diminta naskah sah bila terbaca; kamera bukan aksi; batas rig CAS billboard bukan temuan bila kontak/gerak terbaca, kontak melayang/tangan salah target tetap FAIL.
- Verdict per baris: `qc-anim-v5/action-proof.csv` (250 baris) dan `qc-anim-v5/scene-proof.csv` (52 baris; scene PASS hanya bila semua aksi V itu PASS).
## Hitungan
| Kategori | Putaran 2 (v5) | Putaran 1 (v4) |
|---|---|---|
| walk | 45 PASS / 19 FAIL dari 64 | 37 PASS / 27 FAIL |
| kontak prop | 10 PASS / 90 FAIL dari 100 | 6 PASS / 94 FAIL |
| ekspresi/hold | 11 PASS / 58 FAIL dari 69 | 5 PASS / 64 FAIL |
| teks/data | 13 PASS / 4 FAIL dari 17 | 6 PASS / 11 FAIL |
| **total aksi** | **79 PASS / 171 FAIL dari 250** | 54 PASS / 196 FAIL |
| scene/VISUAL | 1 PASS / 51 FAIL dari 52 (hanya V013) | 1 PASS / 51 FAIL (hanya V013) |

| Beat | Putaran 2 |
|---|---|
| B01 Kantor, ruang rapat, Senin pagi | 6 PASS / 30 FAIL dari 36 |
| B02 Halaman rumah kampung, masa kecil | 20 PASS / 15 FAIL dari 35 |
| B03 Rumah orang tua, Senin malam | 5 PASS / 32 FAIL dari 37 |
| B04 Kantor, meja Nadia, Selasa pagi | 15 PASS / 21 FAIL dari 36 |
| B05 Agen kampung Selasa sore + teras malam | 11 PASS / 23 FAIL dari 34 |
| B06 Ruang rapat, Rabu pagi | 14 PASS / 35 FAIL dari 49 |
| B07 Ruang rapat, sebulan kemudian | 8 PASS / 15 FAIL dari 23 |

## Temuan putaran 1: sembuh, tetap, regresi
- **Sembuh (FAIL v4 -> PASS v5), 31 aksi:** A009, A010, A021, A047, A051, A055, A057, A065, A073, A078, A091, A093, A112, A115, A120, A131, A136, A137, A145, A146, A148, A149, A168, A172, A173, A174, A176, A179, A185, A217, A228. Yang paling material: teks layar rapat lengkap terbaca sejak establishing (A009/A010), Dontol diam duduk (A021), menunjuk karung + hitung ulang tanpa buku prematur (A047/A051), Bu Lastri benar-benar berdiri (A055), buku kecil masa kecil benar-benar dibuka (A065), motor berhenti (A073), keluarga sudah duduk di meja makan yang benar (A078), buku catatan dibuka di meja makan (A093), lid laptop Nadia membuka (A112), dua baris laptop Nadia terbaca full-res (A120), establishing agen/teras malam/ruang rapat Rabu benar sejak frame pertama jendelanya (A145/A172/A179), layar Rabu benar-benar kosong (A185), Raka benar-benar berdiri (A217), establishing sebulan kemudian di ruang rapat (A228). Lokasi bocor putaran 1 (agen di Beat 3, ruang rapat di V028, kubikel di V021/V048/V049) tidak terulang.
- **Regresi (PASS v4 -> FAIL v5), 6 aksi:** A028 (kamera tidak kembali dari close-up Raka), A113 (pulpen Nadia tidak terlihat di samping laptop), A155 (Nadia masuk agen tanpa laptop terlihat dibawa), A177 (Bu Lastri tertutup tiang, menatap Dontol tidak terbaca), A205/A206 (lihat/tutup laptop Raka tidak terbaca; laptop Raka absen, yang terlihat laptop Nadia). Walk yang dulu PASS lainnya tetap PASS (A037-A041, A043, A046, A048, A050, A052, A060, A062, A068, A070-A072, A109-A111, A119, A130, A132, A140, A143, A144, A154, A178, A180, A181, A183, A184, A191, A197, A198, A218, A219, A223, A224, A229-A231, A237, A238, A243, A246).
- **Tetap gagal:** 165 dari 196 temuan putaran 1 masih FAIL di v5 (lihat daftar per aksi di bawah; alasan diperbarui dari frame v5).

## Pola kegagalan utama v5 (bukti, bukan kesan)

1. **Wide shot ruang rapat adalah kuburan aksi.** Beat 1/6/7 hampir selalu satu wide yang sama: tokoh tiny, wajah frontal, prop (pulpen, buku kecil, berkas, laptop Raka) di bawah ambang baca. Akibatnya ambil/putar/ketuk pulpen (A015-A018), tulis Jumat + tutup buku + masuk saku (A029-A036), lipat tangan, lirik, menoleh bersama, angguk, senyum, tepuk bahu dua kali (A220, A247), tutup laptop Nadia dua kali (A227, A244), kumpul berkas (A245) semuanya tidak terbaca. Dontol tidak pernah berdiri di rapat Rabu (A187, A195, A209) maupun di depan ruangan sebulan kemudian (A232) — ia duduk terus, jadi poros visual Beat 6/7 tidak dieksekusi.
2. **Kontak prop masih 10/100 PASS.** Yang sembuh hanya yang kebetulan close-up (lid laptop Nadia A112, buku masa kecil A065, buku catatan A093). Serah-terima buku+pensil masa kecil (A061/A063/A064), sendok/makan (A080-A086), pulpen Nadia menunjuk dua baris (A122-A124), label/karung/buku agen (A150, A160-A163), ponsel keluar/masuk saku (A134, A142), teh diletakkan (A175) tetap tanpa reach->contact->release yang terbaca; prop sering absen (pulpen semua tokoh, pensil, karung beras di meja, berkas) atau sudah dalam state akhir sejak awal jendela (laptop Nadia di agen A156, helm A075, Dontol sudah duduk A077/A213).
3. **Ekspresi/gaze 11/69 PASS.** Close-up meja Nadia membuktikan ekspresi bisa terbaca (alis A115, wajah tegang A137, angguk A131), tetapi di luar itu senyum/geleng/angguk/lirik/khawatir/napas/bahu/gemetar mayoritas hilang di wide shot, dan gaze hampir selalu frontal ke kamera, bukan ke target naskah (grafik A022, buku A023, layar laptop A121/A125, ponsel A138, grafik gabungan A200).
4. **Teks pemicu: 2 dari 4 sembuh.** Layar rapat 380 (A009/A027) dan dua baris laptop Nadia (A120) kini terbaca, grafik gabungan 810 tetap terbaca (A197/A198). Yang tetap gagal persis pemicu reaksi: halaman buku Dimas tidak bergantian depan 01/430 - belakang 02/380 - catatan pindah 3 November (A102, A165; hanya satu halaman tampil), dan pesan grup Raka di ponsel tidak terbaca (A135, f10194). Reaksi tampil tanpa pemicu terbaca.
5. **Teleport/morph belum bersih.** Cast ruang rapat hilang di f13 (A001/A006/A008), hilang-muncul di A017-A019 dan A031; Bu Lastri muncul di akhir A103; cast agen hilang-muncul dan identitas figur berubah antar frame di A159-A163; buku Dontol berganti state (terbuka putih/tertutup cokelat) tanpa aksi; grafik total 810 rapat Rabu masih tampil di layar pada establishing sebulan kemudian (A228, f16755) — prop tidak kontinu antar beat. Urutan indeks scene sendiri benar; yang salah adalah isi frame terhadap V-nya.
6. **Yang benar-benar bergerak tetap lokomosi dan state** — 45/64 walk PASS: menyusuri/menghitung karung, motor, masuk kantor/agen, memutari meja, extra keluar, antrean berkurang. Perbaikan putaran 2 nyata di establishing, lokasi, dan teks layar; belum menyentuh inti masalah putaran 1: aksi tangan, kontak, dan ekspresi di dalam ruangan.

## Daftar temuan FAIL (semua, 171)

Frame = jendela aksi dari action-events.json; bukti visual frame awal/gerak/kontak/akhir di `action-proof.csv` (`proof_frames`).

### B01 — Kantor, ruang rapat, Senin pagi (30 FAIL)

| Aksi | V | Frame | Kategori | Temuan |
|---|---|---|---|---|
| A001 Bu Sari — duduk (state awal) | V001 | 0-13 | walk | cast duduk hilang di f13; state kepala meja tidak kontinu sepanjang jendela |
| A002 Pulpen Bu Sari — tergeletak (state awal) | V001 | 0-13 | kontak prop | pulpen Bu Sari tidak terlihat di meja depannya (wide, prop absen) |
| A003 Raka — berdiri (state awal) | V001 | 0-13 | walk | Raka tidak berdiri di sisi kiri layar; figur kiri bukan Raka merah yang tampil belakangan |
| A004 Raka — memegang | V001 | 0-13 | kontak prop | pulpen di tangan kanan Raka tidak terlihat |
| A006 Dontol — duduk (state awal) | V001 | 0-13 | walk | Dontol duduk kanan f0-6 lalu hilang f13 (teleport cast) |
| A007 Pulpen Dontol — tergeletak (state awal) | V001 | 0-13 | kontak prop | buku kecil terbuka+pulpen Dontol tidak terlihat di meja |
| A008 Rekan kantor (extra kelompok) — duduk (state awal) | V001 | 0-13 | walk | extra duduk f0-6 lalu hilang f13 (teleport cast) |
| A011 Dontol — menunduk | V001 | 93-120 | ekspresi/hold | menunduk ke buku tidak terbaca; Dontol kecil, buku absen |
| A013 Dontol — tersenyum sebentar | V002 | 164-186 | ekspresi/hold | senyum sebentar tidak terbaca di wide shot |
| A014 Dontol — senyumnya hilang | V002 | 186-208 | ekspresi/hold | hilangnya senyum tidak terbaca di wide shot |
| A015 Dontol — mengambil | V002 | 208-252 | kontak prop | reach/grasp pulpen tidak terlihat; buku+pulpen absen di tangan |
| A016 Dontol — memutar-mutar | V002 | 252-341 | kontak prop | memutar pulpen tidak terlihat; pulpen absen |
| A017 Bu Sari — mengambil | V003 | 1007-1057 | kontak prop | Bu Sari tidak terlihat menjangkau/mengambil pulpen; cast hilang di akhir jendela |
| A018 Bu Sari — mengetuk pelan | V003 | 1057-1108 | kontak prop | ketuk meja kontak ujung pulpen tidak terlihat; Bu Sari absen di frame kontak |
| A019 Rekan kantor + Dontol (ruangan) — tawa berhenti | V003 | 1108-1133 | ekspresi/hold | tawa berhenti tidak terbaca; cast muncul lagi via ganti komposisi |
| A020 Semua tokoh di ruangan — menoleh | V003 | 1133-1209 | ekspresi/hold | semua menoleh ke Bu Sari lalu Dontol tidak terbaca (wajah frontal tiny) |
| A022 Dontol — melihat | V004 | 1443-1491 | ekspresi/hold | Dontol menghadap kamera, layar di belakangnya; gaze bukan ke grafik |
| A023 Dontol — melihat | V004 | 1491-1538 | ekspresi/hold | buku kecil tidak terlihat; gaze bukan ke catatan |
| A024 Rekan di sebelah Dontol (extra) — melirik | V004 | 1538-1562 | ekspresi/hold | lirikan rekan tidak terbaca di wide shot |
| A025 Raka — melipat tangan menunggu | V004 | 1538-1562 | ekspresi/hold | melipat tangan menunggu tidak terbaca |
| A026 Raka — menunjuk | V005 | 1744-1848 | kontak prop | menunjuk grafik dengan pulpen tidak ada dalam jendela; close-up menunjuk baru muncul di A027 |
| A028 Kamera — kembali | V005 | 1986-2055 | teks/data | kamera tidak kembali; framing tetap close-up Raka+layar sepanjang jendela (regresi v4 PASS) |
| A029 Dontol — menulis kata "Jumat" | V006 | 2865-2885 | kontak prop | menulis kata Jumat tidak terbaca; buku+pulpen tiny/absen |
| A030 Dontol — tangan berhenti | V006 | 2885-2891 | kontak prop | tangan berhenti di atas kertas tidak terlihat |
| A031 Raka — kembali berjalan | V006 | 2891-2911 | walk | Raka tidak berjalan kembali; cast muncul sudah duduk |
| A032 Raka — menutup | V006 | 2911-2924 | kontak prop | lid laptop menutup/kontak tangan tidak terbaca |
| A033 Rekan kantor (extra kelompok) — mulai berdiri | V006 | 2924-2937 | walk | extra tetap duduk, tidak mulai berdiri |
| A034 Dontol — tetap duduk menatap | V006 | 2924-2937 | walk | tulisan Jumat/buku tidak terlihat untuk ditatap |
| A035 Dontol — menutup | V006 | 2937-2950 | kontak prop | menutup buku tidak terlihat |
| A036 Dontol — memasukkan | V006 | 2950-2963 | kontak prop | memasukkan buku+pulpen ke saku tidak terlihat |

### B02 — Halaman rumah kampung, masa kecil (15 FAIL)

| Aksi | V | Frame | Kategori | Temuan |
|---|---|---|---|---|
| A042 Meja kecil teras + buku kecil cokelat + pensil pendek — tergeletak (state awal) | V007 | 3160-3226 | kontak prop | meja kecil ada, buku cokelat+pensil di atasnya tidak terbaca |
| A044 Pak Darma — menepuk | V008 | 3226-3326 | kontak prop | tepuk karung/kontak tangan-karung tidak terbaca |
| A045 Dontol kecil — menoleh | V008 | 3326-3425 | ekspresi/hold | menoleh ke Pak Darma tidak terbaca |
| A049 Dontol kecil — menggeleng kecil | V009 | 3749-3770 | ekspresi/hold | menggeleng kecil tidak terbaca |
| A053 Anak-anak kampung (extra) — tertawa | V010 | 3935-3996 | ekspresi/hold | tawa anak-anak tidak terbaca |
| A054 Dontol kecil — menunduk | V010 | 3996-4027 | ekspresi/hold | menunduk tidak terbaca |
| A056 Bu Lastri — menoleh | V010 | 4100-4160 | ekspresi/hold | menoleh ke pagar tidak terbaca |
| A058 Dontol kecil — menoleh dan mengangguk | V011 | 4307-4322 | ekspresi/hold | menoleh+mengangguk tidak terbaca |
| A059 Pak Darma — mengangguk balik | V011 | 4322-4336 | ekspresi/hold | anggukan balik tidak terbaca |
| A061 Pak Darma — mengambil | V011 | 4380-4409 | kontak prop | reach/grasp buku+pensil dari meja tidak terlihat; buku tidak berpindah ke tangan Pak Darma |
| A063 Pak Darma — menyerahkan | V011 | 4513-4580 | kontak prop | serah buku+pensil tidak terlihat; buku absen di antara kedua tokoh |
| A064 Dontol kecil — menerima dengan dua tangan | V011 | 4580-4650 | kontak prop | menerima dua tangan tidak terlihat; buku absen di tangan Dontol kecil pada jendela ini |
| A066 Dontol kecil — mengambil | V012 | 4778-4826 | kontak prop | mengambil pensil tidak terlihat; pensil absen |
| A067 Dontol kecil — menulis | V012 | 4826-4967 | kontak prop | menulis dengan pensil tidak terlihat; pensil absen, pose memegang buku |
| A069 Anak-anak kampung (extra) — bubar berjalan pergi | V012 | 4826-4967 | walk | anak-anak tetap di pagar, tidak bubar berjalan pergi |

### B03 — Rumah orang tua, Senin malam (32 FAIL)

| Aksi | V | Frame | Kategori | Temuan |
|---|---|---|---|---|
| A074 Dontol — turun | V014 | 5161-5210 | walk | Dontol belum turun dari motor di akhir jendela (masih duduk di motor f5210) |
| A075 Dontol — melepas helm | V014 | 5210-5260 | kontak prop | helm sudah lepas sejak awal jendela f5210; melepas helm terjadi sebelum jendelanya (urutan tertukar dengan turun) |
| A076 Dontol — masuk berjalan | V014 | 5260-5334 | walk | Dontol berjalan di halaman lalu cut ke interior; masuk ke dalam rumah tidak dieksekusi terlihat |
| A077 Dontol — duduk | V014 | 5334-5359 | walk | Dontol sudah duduk di awal jendela interior; gerak duduk tidak ada |
| A079 Piring+sendok x4, nasi+lauk, buku catatan agen Dimas — tergeletak (state awal) | V014 | 5359-5384 | kontak prop | piring/lauk terlihat, tetapi sendok x4 dan buku catatan Dimas di samping piringnya tidak terbaca |
| A080 Dontol — mengambil sendok | V015 | 5384-5555 | kontak prop | mengambil sendok tidak terbaca di wide meja makan |
| A081 Dontol — mulai makan | V015 | 5555-5812 | kontak prop | makan sendok-ke-mulut tidak terbaca |
| A082 Pak Darma — makan | V015 | 5555-5812 | kontak prop | makan Pak Darma tidak terbaca |
| A083 Bu Lastri — makan | V015 | 5555-5812 | kontak prop | makan Bu Lastri tidak terbaca |
| A084 Dimas — mencondongkan badan | V015 | 5812-5983 | ekspresi/hold | condong badan Dimas tidak terbaca |
| A085 Pak Darma dan Bu Lastri — ikut menoleh menunggu jawaban | V015 | 5983-6069 | ekspresi/hold | menoleh menunggu jawaban tidak terbaca (wajah frontal) |
| A086 Bu Lastri — meletakkan sendok | V016 | 6524-6575 | kontak prop | meletakkan sendok/kontak tidak terbaca |
| A087 Bu Lastri — menatap khawatir | V016 | 6575-6600 | ekspresi/hold | tatap khawatir tidak terbaca |
| A088 Dimas — menunduk | V016 | 6575-6600 | ekspresi/hold | menunduk ke buku catatan tidak terbaca; buku absen di sisinya |
| A089 Pak Darma — menyandarkan punggung | V017 | 6896-6969 | kontak prop | menyandarkan punggung tidak terlihat; pose sama |
| A090 Pak Darma — bicara tenang sambil menatap | V017 | 6969-7117 | ekspresi/hold | gaze Pak Darma frontal, bukan menatap Dontol |
| A092 Dimas — mengambil | V018 | 7369-7440 | kontak prop | buku catatan sudah di tengah meja/di sisi Dontol; Dimas mengambil dari samping piringnya tidak terlihat |
| A094 Dimas — membalik halaman-halaman | V018 | 7510-7580 | kontak prop | membalik halaman-halaman tidak terlihat; halaman statis |
| A095 Dontol — berhenti makan, sendok berhenti | V018 | 7580-7611 | kontak prop | sendok tidak berhenti di atas piring di tangan Dontol (sendok di piring, tangan di buku) |
| A096 Dontol — menoleh | V018 | 7580-7611 | ekspresi/hold | Dontol tidak menoleh ke buku; wajah frontal kaget |
| A097 Dontol — meletakkan sendok | V019 | 7612-7634 | kontak prop | meletakkan sendok tidak terlihat; tangan Dontol di buku besar |
| A098 Dontol — mengeluarkan | V019 | 7634-7656 | kontak prop | mengeluarkan buku kecil+pulpen dari saku tidak terlihat; buku besar sudah terbuka di meja |
| A099 Dontol — membuka | V019 | 7656-7667 | kontak prop | membuka buku kecil tidak terlihat sebagai gerak; buku sudah terbuka |
| A100 Dontol — menulis sambil menatap | V019 | 7667-7700 | kontak prop | menulis sambil menatap Dimas tidak terbaca; gaze frontal, gerak pulpen tidak terlihat |
| A101 Dimas — membalik buku ke halaman-halaman depan | V020 | 7700-7755 | kontak prop | Dimas membalik ke halaman depan tidak terlihat; halaman tetap AGN-SKM-02 |
| A102 Kamera — mendekat, teks terbaca bergantian | V020 | 7755-7848 | teks/data | hanya halaman AGN-SKM-02/380 terbaca f7801; halaman depan 01/430 dan catatan pindah 3 November tidak tampil bergantian |
| A103 Dimas — baru menjawab (penanda urutan) | V020 | 7848-7866 | ekspresi/hold | jawaban Dimas tidak terbaca; Bu Lastri muncul via ganti komposisi di akhir jendela |
| A104 Dontol — menatap | V021 | 7866-7937 | kontak prop | menatap tulisan sendiri tidak terbaca di wide; buku tiny |
| A105 Dontol — menutup | V021 | 7937-7972 | kontak prop | menutup buku tidak terlihat |
| A106 Dontol — memasukkan | V021 | 7972-8043 | kontak prop | memasukkan buku+pulpen ke saku tidak terlihat |
| A107 Pak Darma dan Bu Lastri — saling pandang | V021 | 8043-8150 | ekspresi/hold | saling pandang Pak Darma-Bu Lastri tidak terbaca (frontal) |
| A108 Dimas — menutup pelan dan meletakkan kembali | V021 | 8043-8150 | kontak prop | Dimas menutup+meletakkan buku catatan tidak terlihat; cut ke kantor di akhir jendela |

### B04 — Kantor, meja Nadia, Selasa pagi (21 FAIL)

| Aksi | V | Frame | Kategori | Temuan |
|---|---|---|---|---|
| A113 Pulpen Nadia — tergeletak (state awal) | V022 | 8401-8473 | kontak prop | pulpen Nadia di samping laptop tidak terlihat (regresi v4 PASS) |
| A114 Nadia — menoleh | V022 | 8473-8509 | ekspresi/hold | Nadia tidak menoleh; wajah frontal sepanjang jendela |
| A116 Nadia — memutar kursinya menghadap | V023 | 8800-8870 | ekspresi/hold | memutar kursi menghadap Dontol tidak terlihat; Nadia frontal terus |
| A117 Nadia — tangan berhenti | V023 | 8870-8920 | kontak prop | tangan berhenti di atas keyboard tidak terlihat |
| A118 Nadia — mengetik | V024 | 9042-9125 | kontak prop | mengetik tidak terlihat; tangan tidak kontak keyboard |
| A121 Nadia — berhenti mengetik dan menatap layar | V024 | 9125-9200 | ekspresi/hold | Nadia frontal, bukan menatap layar; berhenti mengetik tidak terbaca |
| A122 Nadia — mengambil | V025 | 9463-9533 | kontak prop | mengambil pulpen tidak terlihat; pulpen absen |
| A123 Nadia — menunjuk dengan ujung pulpen | V025 | 9533-9603 | kontak prop | menunjuk baris 380 dengan ujung pulpen tidak terjadi; tangan tidak ke layar, pulpen absen |
| A124 Nadia — menunjuk dengan ujung pulpen | V025 | 9603-9673 | kontak prop | menunjuk baris 430 dengan ujung pulpen tidak terjadi; tangan tidak ke layar, pulpen absen |
| A125 Dontol — diam menatap | V026 | 9674-9754 | ekspresi/hold | Dontol frontal kaget, gaze bukan ke dua baris layar |
| A126 Dontol — napas tertahan | V026 | 9754-9795 | ekspresi/hold | napas tertahan tidak terbaca; ekspresi berganti senyum/kaget |
| A127 Dontol — menggenggam lebih erat sampai sampul menekuk sedikit | V026 | 9795-9876 | kontak prop | genggaman mengerat/sampul menekuk tidak terlihat |
| A128 Dontol — bahu terangkat tegang | V026 | 9876-9916 | ekspresi/hold | bahu terangkat tegang tidak terbaca |
| A129 Nadia — meletakkan kembali pulpennya | V027 | 9916-9981 | kontak prop | meletakkan pulpen kembali tidak terlihat; pulpen absen |
| A133 Ponsel Dontol — bergetar | V028 | 10080-10102 | kontak prop | ponsel bergetar di saku tidak terlihat |
| A134 Dontol — mengeluarkan ponsel dengan tangan yang bebas | V028 | 10102-10148 | kontak prop | mengeluarkan ponsel dari saku tidak terlihat; ponsel muncul di tangan setinggi wajah f10115 tanpa reach ke saku |
| A135 Kamera — mendekat, pesan terbaca jelas | V028 | 10148-10240 | teks/data | pesan grup Raka di ponsel tidak terbaca f10194 (teks tiny kabur) |
| A138 Dontol — menatap lama | V029 | 10309-10525 | ekspresi/hold | Dontol frontal, gaze bukan ke layar ponsel yang di samping badan |
| A139 Dontol — jempol berhenti di atas kolom balasan tanpa mengetik | V029 | 10525-10669 | kontak prop | jempol di atas kolom balasan tidak terbaca |
| A141 Dontol — mengangguk | V030 | 10741-10760 | ekspresi/hold | mengangguk tidak terbaca; yang berubah zoom kamera+ekspresi |
| A142 Dontol — memasukkan kembali ponsel | V030 | 10760-10798 | kontak prop | ponsel masih di tangan di akhir jendela; masuk saku tidak terlihat |

### B05 — Agen kampung Selasa sore + teras malam (23 FAIL)

| Aksi | V | Frame | Kategori | Temuan |
|---|---|---|---|---|
| A147 Buku catatan agen Dimas — tergeletak (state awal) | V031 | 10947-10983 | kontak prop | buku catatan tergeletak di belakang meja samping paket tidak terbaca |
| A150 Warga paling depan (extra) — meletakkan | V031 | 10983-11054 | kontak prop | karung beras tetap di depan warga, tidak diletakkan di meja di depan Dimas |
| A151 Warga berikutnya (extra, pemilik paket baju) — memegang | V031 | 10983-11054 | kontak prop | baju anak terlipat di atas paket belum ditutup tidak terbaca |
| A152 Warga berikutnya lagi (extra penanya ongkir) — berdiri di samping dan menunjuk | V031 | 10983-11054 | kontak prop | menunjuk papan tarif tidak terbaca |
| A153 Warga penanya ongkir (extra) — berbalik pulang berjalan tanpa membawa paket | V031 | 11054-11126 | walk | warga penanya ongkir tidak berbalik pulang berjalan; tetap di tempat |
| A155 Nadia — masuk berjalan membawa laptop | V031 | 11126-11234 | walk | Nadia masuk berjalan tetapi laptop yang dibawa tidak terlihat (regresi v4 PASS) |
| A156 Nadia — membuka laptop | V031 | 11234-11306 | kontak prop | laptop Nadia sudah terbuka di ujung meja sejak awal jendela; gerak membuka tidak ada |
| A157 Dimas — mengangguk | V032 | 11429-11480 | ekspresi/hold | mengangguk Dimas tidak terbaca |
| A158 Warga pemilik paket baju (extra) — menoleh sambil mengangkat sedikit paket bajunya | V032 | 11480-11537 | kontak prop | menoleh+mengangkat paket baju tidak terbaca |
| A159 Dimas — mengangguk | V033 | 11538-11578 | ekspresi/hold | mengangguk Dimas tidak terbaca; cast Dontol/Nadia hilang via ganti komposisi |
| A160 Dimas — mengambil satu label | V033 | 11578-11658 | kontak prop | mengambil satu label dari tumpukan tidak terlihat; identitas figur berubah antar frame |
| A161 Dimas — menempel label | V033 | 11658-11739 | kontak prop | menempel label ke paket baju tidak terlihat; kontak label-paket absen |
| A162 Dimas — menggeser karung beras warga paling depan | V033 | 11739-11819 | kontak prop | menggeser karung beras tidak terlihat; karung absen di meja |
| A163 Dimas — menggeser buku catatan agen | V033 | 11819-11939 | kontak prop | menggeser buku catatan ke tengah meja oleh Dimas tidak terlihat; buku muncul di tengah, cast muncul lagi |
| A164 Nadia — membalik halaman pelan-pelan sambil mencocokkan | V034 | 12094-12449 | kontak prop | membalik halaman sambil mencocokkan tidak terlihat; buku terbuka statis di tangan Nadia |
| A165 Kamera — mendekat, tulisan terbaca bergantian buku=laptop | V034 | 12094-12449 | teks/data | tulisan buku=laptop tidak tampil bergantian; hanya halaman 01/430 di buku f12132, halaman 02/380+catatan pindah tidak bergantian terbaca |
| A166 Dontol — mengeluarkan pulpen dari saku dan mencatat di buku kecil | V034 | 12171-12449 | kontak prop | mengeluarkan pulpen dari saku+mencatat tidak terlihat; pulpen absen |
| A167 Dimas — melayani warga berikutnya | V034 | 12450-12667 | kontak prop | melayani warga berikutnya generik; aksi layanan/kontak tidak terbaca |
| A169 Dimas — menumpuk paket terakhir | V035 | 12760-12850 | kontak prop | menumpuk paket terakhir ke rak tidak terlihat; Dimas tidak memindahkan paket |
| A170 Dontol — memasukkan pulpen kembali | V035 | 12850-12910 | kontak prop | memasukkan pulpen ke saku tidak terlihat; pulpen absen |
| A171 Dontol — menutup buku kecil dan menatap ragu | V035 | 12910-12949 | kontak prop | menutup buku+menatap ragu tidak terlihat; buku tetap terbuka |
| A175 Bu Lastri — meletakkan segelas teh | V036 | 13356-13447 | kontak prop | segelas teh masih di tangan Bu Lastri; meletakkan di meja kecil samping Dontol tidak terjadi, meja kecil absen |
| A177 Bu Lastri — menatap | V037 | 13555-13609 | walk | Bu Lastri tertutup tiang di sisi bangku; menatap Dontol tidak terbaca (regresi v4 PASS) |

### B06 — Ruang rapat, Rabu pagi (35 FAIL)

| Aksi | V | Frame | Kategori | Temuan |
|---|---|---|---|---|
| A182 Laptop Raka tertutup — tergeletak (state awal) | V038 | 13778-13863 | kontak prop | laptop Raka tertutup di depannya tidak terbaca; laptop yang terlihat terbuka milik Nadia |
| A186 Dontol — duduk memegang buku kecil di pangkuan (state awal) | V038 | 13778-13863 | walk | buku kecil di pangkuan Dontol tidak terlihat |
| A187 Dontol — berdiri pelan | V039 | 13966-14060 | walk | Dontol tidak berdiri pelan; tetap duduk di wide shot |
| A188 Buku kecil Dontol — gemetar sedikit | V039 | 14060-14100 | kontak prop | buku gemetar di tangan tidak terbaca; buku absen |
| A189 Dontol — membuka halaman catatannya | V039 | 14100-14170 | kontak prop | membuka halaman catatan tidak terlihat |
| A190 Dontol — menatap | V039 | 14170-14210 | ekspresi/hold | menatap Bu Sari tidak terbaca; Dontol duduk frontal |
| A192 Raka — melipat tangan | V039 | 14210-14257 | kontak prop | Raka melipat tangan tidak terbaca |
| A193 Dontol — menoleh | V040 | 14258-14300 | ekspresi/hold | menoleh ke Raka tidak terbaca |
| A194 Dontol — menarik napas | V040 | 14300-14360 | ekspresi/hold | menarik napas tidak terbaca |
| A195 Dontol — kembali menatap tanpa duduk lagi | V040 | 14360-14420 | ekspresi/hold | Dontol duduk terus; kembali menatap tanpa duduk lagi tidak dieksekusi |
| A196 Nadia — menekan tombol | V041 | 14501-14540 | kontak prop | menekan tombol/kontak tangan-laptop tidak terlihat; cut ke close-up layar |
| A199 Bu Sari — mencondongkan badan membaca | V041 | 14609-14680 | ekspresi/hold | Bu Sari condong membaca layar tidak terbaca; absen di close-up, tiny di wide |
| A200 Raka — terdiam menatap | V041 | 14609-14680 | ekspresi/hold | Raka frontal tegang, gaze bukan ke grafik di belakangnya |
| A201 Bu Sari — membaca layar sekali lagi | V042 | 14740-14828 | ekspresi/hold | Bu Sari membaca layar sekali lagi tidak terbaca |
| A202 Bu Sari — menoleh | V042 | 14828-14872 | ekspresi/hold | Bu Sari menoleh ke Raka tidak terbaca |
| A203 Rekan kantor (extra kelompok) — saling pandang tanpa bicara | V042 | 14872-14916 | ekspresi/hold | extra saling pandang tidak terbaca (frontal tiny) |
| A204 Raka — membuka laptopnya | V043 | 14916-14961 | kontak prop | Raka membuka laptopnya tidak terlihat; laptop di meja adalah laptop Nadia yang terbuka |
| A205 Raka — melihat layar sebentar | V043 | 14961-14983 | kontak prop | Raka melihat layar laptopnya tidak terbaca; laptop Raka absen (regresi v4 PASS) |
| A206 Raka — menutup lagi laptopnya | V043 | 14983-15028 | kontak prop | Raka menutup lagi laptopnya tidak terlihat; laptop Nadia tetap terbuka (regresi v4 PASS) |
| A207 Raka — menatap canggung | V043 | 15028-15051 | ekspresi/hold | menatap canggung ke Bu Sari tidak terbaca |
| A208 Bu Sari — mengangguk pelan | V044 | 15052-15120 | ekspresi/hold | Bu Sari mengangguk pelan tidak terbaca |
| A209 Bu Sari — menatap | V044 | 15120-15220 | ekspresi/hold | Dontol tidak berdiri memegang buku; ia duduk, gaze Bu Sari tidak terbaca |
| A210 Bu Sari — menatap bergantian | V044 | 15220-15340 | ekspresi/hold | menatap bergantian Raka-Nadia tidak terbaca |
| A211 Dontol dan Raka — saling pandang kaget | V045 | 15541-15890 | ekspresi/hold | saling pandang kaget Dontol-Raka tidak terbaca |
| A212 Nadia — menahan senyum | V045 | 15541-15890 | ekspresi/hold | menahan senyum Nadia tidak terbaca di wide |
| A213 Dontol — duduk lagi pelan-pelan | V046 | 15891-16011 | walk | Dontol sudah duduk; duduk lagi pelan tidak dieksekusi |
| A214 Dontol — meletakkan buku kecilnya | V046 | 16011-16091 | kontak prop | meletakkan buku di meja tidak terlihat; buku absen |
| A215 Tangan Dontol — masih gemetar sedikit | V046 | 16091-16131 | kontak prop | tangan gemetar tidak terbaca |
| A216 Nadia — tersenyum kecil | V046 | 16091-16131 | ekspresi/hold | senyum kecil Nadia tidak terbaca di wide |
| A220 Raka — menepuk bahu sekali canggung | V047 | 16300-16360 | kontak prop | tepuk bahu sekali: kontak tangan-bahu Dontol tidak terbaca di wide |
| A221 Dontol — menoleh | V047 | 16360-16417 | ekspresi/hold | Dontol menoleh ke Raka tidak terbaca |
| A222 Raka — tertawa kecil | V048 | 16418-16437 | ekspresi/hold | tertawa kecil Raka tidak terbaca |
| A225 Dontol — menutup buku tulis kecil sampul cokelatnya | V048 | 16497-16557 | kontak prop | menutup buku tidak terlihat |
| A226 Dontol — memasukkan buku ke saku kemeja | V048 | 16557-16596 | kontak prop | memasukkan buku ke saku tidak terlihat |
| A227 Nadia — menutup laptopnya | V048 | 16596-16636 | kontak prop | laptop Nadia tetap terbuka di akhir jendela; menutup tidak dieksekusi |

### B07 — Ruang rapat, sebulan kemudian (15 FAIL)

| Aksi | V | Frame | Kategori | Temuan |
|---|---|---|---|---|
| A232 Dontol — berdiri di depan ruangan memegang buku kecil cokelat (state awal) | V049 | 16755-16814 | walk | Dontol duduk di meja, bukan berdiri di depan ruangan memegang buku |
| A233 Semua tokoh — menoleh menunggu tanpa bicara | V049 | 16814-16933 | ekspresi/hold | semua menoleh menunggu Dontol di depan tidak terbaca; Dontol duduk |
| A234 Dontol — membuka buku kecilnya | V050 | 17038-17120 | kontak prop | membuka buku kecil tidak terlihat; Dontol duduk tiny |
| A235 Dontol — menulis sebentar | V050 | 17120-17220 | kontak prop | menulis sebentar tidak terlihat |
| A236 Dontol — mengangkat kepala dan menatap | V050 | 17220-17280 | ekspresi/hold | mengangkat kepala menatap Bu Sari tidak terbaca |
| A239 Bu Sari — mengangguk | V051 | 17400-17490 | ekspresi/hold | Bu Sari mengangguk tidak terbaca |
| A240 Raka — menoleh dan mengangguk sekali | V051 | 17490-17671 | ekspresi/hold | Raka menoleh+mengangguk sekali tidak terbaca |
| A241 Dontol — menutup buku kecilnya pelan-pelan | V051 | 17671-17852 | kontak prop | menutup buku pelan tidak terlihat |
| A242 Dontol — tersenyum lega | V051 | 17852-17943 | ekspresi/hold | senyum lega tidak terbaca di wide |
| A244 Nadia — menutup laptopnya | V052 | 18530-18726 | kontak prop | laptop Nadia tetap terbuka; menutup tidak dieksekusi |
| A245 Bu Sari — mengumpulkan berkas di depannya | V052 | 18530-18726 | kontak prop | mengumpulkan berkas tidak terlihat; berkas absen |
| A247 Raka — menepuk bahu Dontol sekali | V052 | 19020-19215 | kontak prop | tepuk bahu Dontol: kontak tangan-bahu tidak terbaca di wide |
| A248 Dontol — tersenyum | V052 | 19215-19313 | ekspresi/hold | senyum Dontol ke Raka tidak terbaca |
| A249 Dontol — menutup buku tulis kecil sampul cokelatnya | V052 | 19313-19411 | kontak prop | menutup buku tidak terlihat; buku absen di tangan |
| A250 Dontol — memasukkan buku ke saku kemejanya sambil tetap berjalan keluar bareng Raka dan Nadia | V052 | 19411-19999 | walk | memasukkan buku ke saku sambil berjalan keluar bareng tidak terlihat; trio tidak keluar ruangan tuntas, buku absen |

## Aksi PASS (79, untuk keadilan)

A005, A009, A010, A012, A021, A027, A037, A038, A039, A040, A041, A043, A046, A047, A052, A048, A050, A051, A055, A057, A060, A062, A065, A068, A070, A071, A072, A073, A078, A091, A093, A109, A110, A111, A112, A115, A119, A120, A130, A131, A132, A136, A137, A140, A143, A144, A145, A146, A148, A149, A154, A168, A172, A173, A174, A176, A178, A179, A180, A181, A183, A184, A185, A191, A197, A198, A217, A218, A219, A223, A224, A228, A229, A230, A231, A237, A238, A243, A246.

## Kesimpulan gate

**FAIL — tahan.** Syarat J (100% V tercakup, 100% A terbaca dieksekusi, urutan benar, prop kontinu, kontak/hasil benar, tidak ada aksi karangan, tidak ada aksi yang hanya diwakili pose/camera move, file 30 fps + frame count tepat) hanya terpenuhi pada syarat file dan urutan indeks scene. 171 aksi gagal, 51/52 VISUAL gagal, 6 regresi dari putaran 1. Render full kualitas dilarang sebelum perbaikan + validator + animatic full ulang + verifier fresh ulang dari awal sampai nol temuan.
