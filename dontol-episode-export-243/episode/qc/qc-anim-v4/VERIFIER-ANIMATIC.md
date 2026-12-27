# Verifier Fresh Independen — Gate Animatic fiksiGPT Tahap 5.0 J — Dontol

## Verdict akhir: **FAIL**

Satu kegagalan saja menahan gate (skill Tahap 5.0 J). Di sini kegagalannya masif: **54/250 aksi PASS, 196/250 aksi FAIL; 1/52 scene/VISUAL PASS, 51/52 FAIL.** Animatic tidak boleh lanjut ke render full. Perbaiki data/kode di owner yang benar, jalankan ulang validator, render ulang animatic full-episode, dan verifier fresh mengulang dari awal — bukan cuplikan aksi yang gagal saja.

## Metode

- Kriteria: skill `~/workspace/custom-skills/fiksiGPT/SKILL.md` Tahap 5.0, terutama **B** (cakupan: tiap aksi VISUAL wajib tampak bergerak; teks/angka persis dan terbaca; kontak tangan benar; aksi literal tidak boleh diganti simbol/montage/reaksi generik/pose diam; tidak ada aksi karangan) dan **J** (verifier fresh membaca SCRIPT.md sendiri utuh, menonton animatic full, bukti frame awal/gerak/kontak/akhir per aksi; PASS hanya 100% V, 100% A terbaca, urutan benar, prop kontinu, nol temuan).
- `SCRIPT.md` dibaca utuh dari awal sampai akhir oleh verifier (7 beat, 52 baris VISUAL, daftar properti, cek diri) sebelum menilai frame.
- File diperiksa: `qc-anim-v4/animatic-full.mp4` — ffprobe: **640×360, 30 fps, 20014 frame, 667,13 detik, silent** (sesuai syarat format J).
- Untuk **setiap** aksi A001–A250 diekstrak frame bukti pada awal, tengah (gerak), kontak, akhir dari `animation/action-events.json` (422 frame unik) dan diperiksa visual dalam contact sheet per beat di `qc-anim-v4/verifier-frames/sheet-B0*.jpg` (35 sheet, 4 frame per aksi, berlabel Axxx/Vxxx/frame).
- Audit gerak antar-frame atas **seluruh** 20014 frame (decode 160×90 grayscale, mean abs diff per frame): hanya 2 frame nyaris statis (≤0,05), 96,6% frame diff >0,5, median 1,72 — artinya gambar hampir selalu bergerak, tetapi gerak itu dominan **kamera** (pan/zoom/glide) dan ganti komposisi, bukan gerak aktor/prop. Diff karena itu tidak dihitung sebagai eksekusi aksi; ia hanya dipakai membedakan pose diam+ganti still dari gerak nyata, digabung bukti frame. Nilai diff per aksi dicatat di `action-proof.csv` (`diff_mean_abs`, `diff_max_abs`).
- 28 aksi ambigu (walk/kontak/transisi) diperiksa ulang dengan strip rapat 8 frame (`verifier-frames/dense-*.jpg`): A012, A015, A026, A037, A044, A046, A050, A055, A060, A062, A069, A071, A072, A076, A109, A110, A143, A150, A153, A154, A174, A206, A218, A223, A224, A243, A246, A250.
- Teks/data diperiksa full-res 640×360: `verifier-frames/text-f33.png`, `text-f1917.png`, `text-f7801.png`, `text-f9101.png`, `text-f10194.png`, `text-f12132.png`, `text-f14566.png`.
- `scene-sequence.json`/`action-events.json`/`visual-execution-map.md` hanya dipakai sebagai indeks frame/ID. Verdict dari naskah vs animatic. Laporan implementer tidak dipercaya dan tidak dipakai.
- Kaidah penilaian keras sesuai tugas: pose still yang berganti antar frasa **bukan** eksekusi aksi fisik bila reach/contact/release tidak terlihat; hold/ekspresi yang memang diminta naskah sah bila terbaca; gerak kamera tidak dihitung aksi. State awal (duduk/berdiri/tergeletak) PASS hanya bila tokoh/prop benar-benar terlihat pada posisi naskah.
- Verdict per baris: `qc-anim-v4/action-proof.csv` (250 baris: verdict, category, verdict_reason, proof_frames, diff) dan `qc-anim-v4/scene-proof.csv` (52 baris: verdict PASS hanya bila semua aksi V itu PASS, actions_pass/total, alasan).

## Hitungan

| Kategori | Hasil |
|---|---|
| walk | 37 PASS / 27 FAIL dari 64 |
| kontak prop | 6 PASS / 94 FAIL dari 100 |
| ekspresi/hold | 5 PASS / 64 FAIL dari 69 |
| teks/data | 6 PASS / 11 FAIL dari 17 |
| **total aksi** | **54 PASS / 196 FAIL dari 250** |
| scene/VISUAL | 1 PASS / 51 FAIL dari 52 (hanya V013 transisi+motor yang utuh) |

| Beat | Aksi |
|---|---|
| B01 Kantor, ruang rapat, Senin pagi | 4 PASS / 32 FAIL dari 36 |
| B02 Halaman rumah kampung, masa kecil | 15 PASS / 20 FAIL dari 35 |
| B03 Rumah orang tua, Senin malam | 1 PASS / 36 FAIL dari 37 |
| B04 Kantor, meja Nadia, Selasa pagi | 10 PASS / 26 FAIL dari 36 |
| B05 Agen kampung Selasa sore + teras malam | 4 PASS / 30 FAIL dari 34 |
| B06 Ruang rapat, Rabu pagi | 13 PASS / 36 FAIL dari 49 |
| B07 Ruang rapat, sebulan kemudian | 7 PASS / 16 FAIL dari 23 |

## Pola kegagalan utama (bukti, bukan kesan)

1. **Pose diam + kamera bergerak + ganti komposisi menggantikan aksi fisik.** Mayoritas aksi tangan/prop tidak punya reach→contact→release: ambil/putar pulpen (A015–A016), ambil+ketuk pulpen Bu Sari (A017–A018), tulis Jumat/tutup buku/masuk saku (A029–A036), serah-terima buku+pensil (A061–A067), sendok/makan/buku catatan (A080–A108), pulpen Nadia menunjuk dua baris (A122–A124), ponsel (A133–A142), label/karung/buku agen (A150–A171), tepuk bahu dua kali (A220, A247), tutup laptop Nadia dua kali (A227, A244). Frame awal/tengah/kontak/akhir menunjukkan pose yang sama dari kamera yang bergeser, atau komposisi lain yang muncul via cut.
2. **Tokoh/prop absen atau lokasi salah (teleport antar still).** V001 tanpa Dontol, buku/pulpennya, dan extra (A006–A008); V014 Dontol tidak pernah masuk/duduk, keluarga+piring absen (A077–A079); V015–V021 makan/buku Dimas tampil di **interior agen** lalu lompat ke teras malam (A080–A108) — lokasi masa depan bocor dan meja makan hilang; V028 pesan ponsel tampil sebagai ruang rapat tanpa ponsel/Nadia/Dontol (A134–A137); V031 establishing agen mulai di kantor Nadia, Dimas/buku/label/paket absen (A145–A149); V041–V044 Bu Sari dan Raka absen saat mereka harus bereaksi (A199–A210); V049 Dontol duduk di meja, bukan berdiri di depan ruangan (A232).
3. **Prop tidak kontinu.** Buku kecil muncul prematur di tangan Dontol kecil saat harus menghitung ulang (A051), sudah terbuka sebelum dibuka (A065), tetap terbuka/di tangan sesudah harus ditutup+masuk saku (A105–A106, A225–A226, A249–A250); helm sudah lepas sebelum dilepas (A075); laptop Nadia/Raka sudah terbuka sebelum dibuka (A112, A156, A204) dan tetap terbuka sesudah harus ditutup (A227, A244); layar presentasi tidak kosong di Rabu pagi (A185); segelas teh tidak pernah terlihat dibawa/diletakkan (A174–A175); karung beras, label, berkas Bu Sari absen (A150, A160–A162, A245).
4. **Teks/data sebagian terbaca, sebagian gagal.** Yang lolos: grafik 380 (A027, f1917) dan grafik gabungan 430+380=810 melewati batas 750 (A197–A198, f14566). Yang gagal: establishing V001 hanya label 380 yang terbaca (A009); dua baris laptop Nadia tidak terbaca jelas (A120, f9101); buku Dimas hanya halaman AGN-SKM-02/380, halaman AGN-SKM-01/430 + catatan pindah 3 November tidak tampil bergantian (A102/A165, f7801); pesan grup Raka di ponsel tidak tampil sama sekali (A135). Padahal teks-teks inilah pemicu reaksi naskah — reaksi tampil tanpa pemicu terbaca.
5. **Ekspresi/gaze/nod mayoritas tidak terbaca.** Wide shot pose diam membuat senyum hilang, geleng, angguk, lirikan, tatap khawatir/kaget, napas tertahan, bahu tegang, tangan gemetar tidak dapat dibuktikan (antara lain A013–A014, A020, A024–A025, A045, A049, A053–A054, A056, A058–A059, A084–A085, A087–A088, A114–A117, A121, A125–A128, A131, A141, A157–A159, A199–A203, A207–A212, A215–A216, A221–A222, A233, A236, A239–A240, A242, A248). Hanya 5/69 ekspresi/hold yang PASS.
6. **Yang benar-benar bergerak adalah lokomosi tertentu** — dan itu diakui PASS: Dontol kecil menyusuri/kembali karung (A046, A050), Pak Darma ke meja dan kembali (A060, A062), motor (A071–A072), Dontol masuk kantor/melewati meja/berhenti (A109–A111) dan berjalan kembali (A143), Dontol+Nadia masuk agen (A154–A155), Raka memutari meja/kembali (A218, A223), extra mulai keluar (A224, A243), Raka ke samping Dontol (A246), lid laptop Raka menutup bertahap (A206). 37/64 walk PASS; sisanya berdiri/duduk/masuk/keluar yang tidak dieksekusi (A031, A033, A055, A069, A073–A077, A153, A176, A187, A213, A217, A232, dll).
7. **Urutan indeks vs urutan tampil.** Indeks scene/V berurutan 0–51, tetapi isi frame sering mendahului/tertinggal dari V-nya (agen di Beat 3, ruang rapat di V028, kubikel di V021/V048/V049, grafik tampil sebelum layar kosong selesai). Selain itu `scene-sequence.json` S047 mulai f16009 tumpang tindih S046 yang berakhir f16132, dan jendela aksi V047 (A217–A221) berjalan bersamaan dengan akhir V046 — urutan aksi naskah (duduk→buku di meja→Raka berdiri→memutari meja→tepuk bahu) tidak bersih. Sebagai koroborasi indeks saja (bukan dasar verdict): sequence memuat 249 `still_segments` dari 49 still — konsisten dengan pola ganti-still yang terlihat di frame.

## Daftar temuan FAIL (semua)

Frame = jendela aksi dari action-events.json; bukti visual di contact sheet beat terkait + `action-proof.csv`.

### B01 — Kantor, ruang rapat, Senin pagi (32 FAIL)

| Aksi | V | Frame | Kategori | Temuan |
|---|---|---|---|---|
| A001 Bu Sari — duduk (state awal) | V001 | 0–13 | walk | Bu Sari tidak terbaca di kepala meja; frame hanya Raka+perempuan ungu di sisi meja, Dontol/extra absen |
| A002 Pulpen Bu Sari — tergeletak (state awal) | V001 | 0–13 | kontak prop | pulpen Bu Sari tidak terlihat di meja depannya |
| A003 Raka — berdiri (state awal) | V001 | 0–13 | walk | Raka tidak berdiri di sisi kiri layar; ia di belakang meja tengah |
| A004 Raka — memegang | V001 | 0–13 | kontak prop | pulpen di tangan kanan Raka tidak terlihat |
| A006 Dontol — duduk (state awal) | V001 | 0–13 | walk | Dontol absen dari frame V001 |
| A007 Pulpen Dontol — tergeletak (state awal) | V001 | 0–13 | kontak prop | buku kecil+pulpen Dontol absen |
| A008 Rekan kantor (extra kelompok) — duduk (state awal) | V001 | 0–13 | walk | extra kelompok absen dari frame V001 |
| A009 Layar presentasi — menampilkan teks terbaca | V001 | 13–53 | teks/data | hanya label AGN-SKM-02/380 yang terbaca; judul/rentang/garis batas terpotong/tidak terbaca |
| A010 Kamera — menahan lalu berpindah | V001 | 53–93 | teks/data | kamera tidak berpindah ke wajah Dontol (Dontol absen) |
| A011 Dontol — menunduk | V001 | 93–120 | ekspresi/hold | Dontol absen, menunduk tidak terlihat |
| A013 Dontol — tersenyum sebentar | V002 | 164–186 | ekspresi/hold | senyum Dontol tidak terbaca (tokoh kecil/absen di akhir jendela) |
| A014 Dontol — senyumnya hilang | V002 | 186–208 | ekspresi/hold | cast berganti; hilangnya senyum Dontol tidak terlihat |
| A015 Dontol — mengambil | V002 | 208–252 | kontak prop | tidak ada reach/grasp pulpen; buku+pulpen tidak terlihat, pose diam + kamera |
| A016 Dontol — memutar-mutar | V002 | 252–341 | kontak prop | memutar pulpen tidak terlihat; tidak ada pulpen/buku di tangan |
| A017 Bu Sari — mengambil | V003 | 1007–1057 | kontak prop | Bu Sari tidak menjangkau pulpen; frame berganti ke Dontol di kubikel lalu wide rapat |
| A018 Bu Sari — mengetuk pelan | V003 | 1057–1108 | kontak prop | ketuk meja/kontak ujung pulpen tidak terlihat |
| A019 Rekan kantor + Dontol (ruangan) — tawa berhenti | V003 | 1108–1133 | ekspresi/hold | tawa extra tidak terlihat berhenti; extra absen |
| A020 Semua tokoh di ruangan — menoleh | V003 | 1133–1209 | ekspresi/hold | semua menoleh ke Bu Sari lalu Dontol tidak terbaca; tokoh absen/pose diam |
| A021 Dontol — diam | V004 | 1396–1443 | ekspresi/hold | Dontol berdiri tersenyum menghadap kamera, bukan diam duduk di rapat |
| A022 Dontol — melihat | V004 | 1443–1491 | ekspresi/hold | Dontol menghadap kamera; grafik layar tidak jadi target pandang |
| A023 Dontol — melihat | V004 | 1491–1538 | ekspresi/hold | buku kecil tidak terlihat |
| A024 Rekan di sebelah Dontol (extra) — melirik | V004 | 1538–1562 | ekspresi/hold | lirikan rekan tidak terbaca di wide shot pose diam |
| A025 Raka — melipat tangan menunggu | V004 | 1538–1562 | ekspresi/hold | lengan Raka tidak terbaca melipat tangan menunggu |
| A026 Raka — menunjuk | V005 | 1744–1848 | kontak prop | pose menunjuk muncul via ganti komposisi f1759, tanpa pulpen dan tanpa gerak reach/point |
| A029 Dontol — menulis kata "Jumat" | V006 | 2865–2885 | kontak prop | menulis kata Jumat tidak terlihat; buku+pulpen tidak terbaca |
| A030 Dontol — tangan berhenti | V006 | 2885–2891 | kontak prop | tangan berhenti di atas kertas tidak terlihat |
| A031 Raka — kembali berjalan | V006 | 2891–2911 | walk | Raka tidak berjalan kembali ke kursinya; grup sudah duduk pose diam |
| A032 Raka — menutup | V006 | 2911–2924 | kontak prop | lid laptop tidak terlihat menutup; tidak ada kontak tangan-laptop |
| A033 Rekan kantor (extra kelompok) — mulai berdiri | V006 | 2924–2937 | walk | extra tetap duduk, tidak mulai berdiri |
| A034 Dontol — tetap duduk menatap | V006 | 2924–2937 | walk | Dontol+tulisannya tidak terbaca |
| A035 Dontol — menutup | V006 | 2937–2950 | kontak prop | menutup buku tidak terlihat |
| A036 Dontol — memasukkan | V006 | 2950–2963 | kontak prop | memasukkan buku+pulpen ke saku tidak terlihat |

### B02 — Halaman rumah kampung, masa kecil (20 FAIL)

| Aksi | V | Frame | Kategori | Temuan |
|---|---|---|---|---|
| A042 Meja kecil teras + buku kecil cokelat + pensil pendek — tergeletak (state awal) | V007 | 3160–3226 | kontak prop | meja kecil ada, buku cokelat+pensil di atasnya tidak terbaca |
| A044 Pak Darma — menepuk | V008 | 3226–3326 | kontak prop | tepuk karung/kontak tangan-karung tidak terlihat; hanya kamera bergerak |
| A045 Dontol kecil — menoleh | V008 | 3326–3425 | ekspresi/hold | menoleh ke Pak Darma tidak terbaca; kepala pose diam |
| A047 Dontol kecil — menunjuk satu-satu | V009 | 3626–3708 | kontak prop | jari menunjuk tiap karung satu-satu tidak terbaca di wide shot |
| A049 Dontol kecil — menggeleng kecil | V009 | 3749–3770 | ekspresi/hold | menggeleng kecil tidak terbaca |
| A051 Dontol kecil — mulai lagi menghitung dari awal | V009 | 3831–3893 | walk | ganti komposisi ke Dontol kecil memegang buku terbuka; menghitung ulang tidak terlihat, buku muncul prematur |
| A053 Anak-anak kampung (extra) — tertawa | V010 | 3935–3996 | ekspresi/hold | tawa anak-anak tidak terbaca |
| A054 Dontol kecil — menunduk | V010 | 3996–4027 | ekspresi/hold | menunduk tidak terbaca |
| A055 Bu Lastri — berdiri | V010 | 4027–4088 | walk | Bu Lastri tetap duduk sampai akhir jendela; berdiri tidak dieksekusi |
| A056 Bu Lastri — menoleh | V010 | 4088–4118 | ekspresi/hold | menoleh ke pagar tidak terbaca |
| A057 Dontol kecil — menyelesaikan hitungan | V011 | 4263–4307 | kontak prop | penyelesaian hitungan di karung terakhir tidak terlihat geraknya; hanya kamera mendekat |
| A058 Dontol kecil — menoleh dan mengangguk | V011 | 4307–4322 | ekspresi/hold | menoleh+mengangguk tidak terbaca |
| A059 Pak Darma — mengangguk balik | V011 | 4322–4336 | ekspresi/hold | anggukan balik tidak terbaca |
| A061 Pak Darma — mengambil | V011 | 4380–4409 | kontak prop | reach/grasp buku+pensil tidak terlihat; buku tidak berpindah ke tangan |
| A063 Pak Darma — menyerahkan | V011 | 4453–4482 | kontak prop | serah buku+pensil/kontak antar tokoh tidak terlihat; jarak tetap, buku absen |
| A064 Dontol kecil — menerima dengan dua tangan | V011 | 4482–4512 | kontak prop | menerima dua tangan tidak terlihat; buku absen di tangan Dontol kecil |
| A065 Dontol kecil — membuka | V012 | 4684–4778 | kontak prop | buku sudah terbuka di tangan sejak awal jendela; gerak membuka tidak ada |
| A066 Dontol kecil — mengambil | V012 | 4778–4826 | kontak prop | mengambil pensil tidak terlihat |
| A067 Dontol kecil — menulis | V012 | 4826–4967 | kontak prop | menulis tidak terlihat; pose memegang buku diam |
| A069 Anak-anak kampung (extra) — bubar berjalan pergi | V012 | 4826–4967 | walk | anak-anak tidak bubar berjalan; tetap di pagar/hilang via ganti frame |

### B03 — Rumah orang tua, Senin malam (36 FAIL)

| Aksi | V | Frame | Kategori | Temuan |
|---|---|---|---|---|
| A073 Dontol — berhenti | V014 | 5111–5161 | walk | motor masih bergerak; berhenti di depan rumah tidak terbaca |
| A074 Dontol — turun | V014 | 5161–5210 | walk | turun dari motor tidak dieksekusi; Dontol muncul berdiri via ganti komposisi |
| A075 Dontol — melepas helm | V014 | 5210–5260 | kontak prop | helm sudah lepas sejak awal jendela; melepas helm tidak terlihat |
| A076 Dontol — masuk berjalan | V014 | 5260–5334 | walk | Dontol bergerak ke kanan tapi tidak masuk rumah |
| A077 Dontol — duduk | V014 | 5334–5359 | walk | Dontol masih di luar; duduk di meja makan tidak terjadi di jendela |
| A078 Pak Darma, Bu Lastri, Dimas — sudah duduk (state awal) | V014 | 5359–5384 | walk | Pak Darma/Bu Lastri/Dimas di meja makan absen di jendela |
| A079 Piring+sendok x4, nasi+lauk, buku catatan agen Dimas — tergeletak (state awal) | V014 | 5359–5384 | kontak prop | piring/sendok/nasi/buku catatan absen di jendela (masih eksterior+motor) |
| A080 Dontol — mengambil sendok | V015 | 5384–5555 | kontak prop | adegan di interior agen, bukan meja makan; ambil sendok tidak terlihat |
| A081 Dontol — mulai makan | V015 | 5555–5812 | kontak prop | makan dari piring tidak terlihat; tokoh berdiri di agen |
| A082 Pak Darma — makan | V015 | 5555–5812 | kontak prop | makan Pak Darma tidak terlihat; lokasi agen salah |
| A083 Bu Lastri — makan | V015 | 5555–5812 | kontak prop | makan Bu Lastri tidak terlihat; lokasi agen salah |
| A084 Dimas — mencondongkan badan | V015 | 5812–5983 | ekspresi/hold | condong badan Dimas tidak terbaca; lokasi agen salah |
| A085 Pak Darma dan Bu Lastri — ikut menoleh menunggu jawaban | V015 | 5983–6069 | ekspresi/hold | menoleh menunggu tidak terbaca; lokasi agen salah |
| A086 Bu Lastri — meletakkan sendok | V016 | 6524–6575 | kontak prop | meletakkan sendok/kontak tidak terbaca di wide meja makan pose diam |
| A087 Bu Lastri — menatap khawatir | V016 | 6575–6600 | ekspresi/hold | tatap khawatir tidak terbaca di wide shot |
| A088 Dimas — menunduk | V016 | 6575–6600 | ekspresi/hold | Dimas menunduk ke buku catatan tidak terbaca |
| A089 Pak Darma — menyandarkan punggung | V017 | 6896–6969 | kontak prop | menyandarkan punggung tidak terlihat; ganti komposisi |
| A090 Pak Darma — bicara tenang sambil menatap | V017 | 6969–7117 | ekspresi/hold | Pak Darma absen di frame tengah/akhir; bicara menatap Dontol tidak terbaca |
| A091 Bu Lastri dan Dimas — mendengarkan | V017 | 6969–7117 | ekspresi/hold | Bu Lastri absen di frame tengah/akhir; mendengarkan tidak terbaca |
| A092 Dimas — mengambil | V018 | 7369–7386 | kontak prop | ambil buku catatan tidak terlihat; ganti ke interior agen |
| A093 Dimas — membuka | V018 | 7386–7403 | kontak prop | membuka buku di meja makan tidak terlihat; lokasi agen salah |
| A094 Dimas — membalik halaman-halaman | V018 | 7403–7428 | kontak prop | membalik halaman tidak terlihat |
| A095 Dontol — berhenti makan, sendok berhenti | V018 | 7428–7445 | kontak prop | sendok berhenti di atas piring tidak terlihat; lokasi agen salah |
| A096 Dontol — menoleh | V018 | 7428–7445 | ekspresi/hold | menoleh ke buku Dimas tidak terbaca; lokasi agen salah |
| A097 Dontol — meletakkan sendok | V019 | 7612–7634 | kontak prop | meletakkan sendok tidak terlihat; lokasi agen salah |
| A098 Dontol — mengeluarkan | V019 | 7634–7656 | kontak prop | mengeluarkan buku+pulpen dari saku tidak terlihat |
| A099 Dontol — membuka | V019 | 7656–7667 | kontak prop | membuka buku di meja tidak terlihat |
| A100 Dontol — menulis sambil menatap | V019 | 7667–7700 | kontak prop | menulis sambil menatap Dimas tidak terlihat; pose diam di agen |
| A101 Dimas — membalik buku ke halaman-halaman depan | V020 | 7700–7755 | kontak prop | Dimas membalik halaman tidak terlihat; Nadia/Dontol di agen yang tampil |
| A102 Kamera — mendekat, teks terbaca bergantian | V020 | 7755–7848 | teks/data | hanya halaman AGN-SKM-02/380 yang terbaca f7801; halaman 01/430 + catatan pindah tidak tampil bergantian |
| A103 Dimas — baru menjawab (penanda urutan) | V020 | 7848–7866 | ekspresi/hold | jawaban Dimas tidak terbaca; lokasi agen salah untuk meja makan |
| A104 Dontol — menatap | V021 | 7866–7937 | kontak prop | lokasi lompat ke teras malam; menatap tulisan di meja makan tidak dieksekusi |
| A105 Dontol — menutup | V021 | 7937–7972 | kontak prop | buku tetap terbuka; menutup tidak terlihat |
| A106 Dontol — memasukkan | V021 | 7972–8043 | kontak prop | buku tetap di tangan; masuk saku tidak terlihat |
| A107 Pak Darma dan Bu Lastri — saling pandang | V021 | 8043–8150 | ekspresi/hold | Pak Darma absen; saling pandang tidak terjadi |
| A108 Dimas — menutup pelan dan meletakkan kembali | V021 | 8043–8150 | kontak prop | Dimas absen; menutup/meletakkan buku catatan tidak terlihat |

### B04 — Kantor, meja Nadia, Selasa pagi (26 FAIL)

| Aksi | V | Frame | Kategori | Temuan |
|---|---|---|---|---|
| A112 Nadia — sedang membuka laptop (state/aksi awal) | V022 | 8401–8473 | kontak prop | laptop sudah terbuka; gerak membuka lid tidak ada |
| A114 Nadia — menoleh | V022 | 8473–8509 | ekspresi/hold | gerak menoleh Nadia tidak terlihat; arah wajah sudah sama sejak awal |
| A115 Nadia — mengangkat alis | V023 | 8766–8785 | ekspresi/hold | angkat alis tidak terbaca |
| A116 Nadia — memutar kursinya menghadap | V023 | 8785–8823 | ekspresi/hold | memutar kursi tidak terlihat; pose diam |
| A117 Nadia — tangan berhenti | V023 | 8823–8842 | kontak prop | tangan di atas keyboard tidak terlihat |
| A118 Nadia — mengetik | V024 | 9042–9077 | kontak prop | mengetik tidak terlihat; tangan tidak kontak keyboard |
| A120 Kamera — mendekat, dua baris terbaca jelas | V024 | 9077–9125 | teks/data | dua baris laptop tidak terbaca jelas f9101 (nama/rentang/tanggal kabur) |
| A121 Nadia — berhenti mengetik dan menatap layar | V024 | 9125–9148 | ekspresi/hold | Nadia menghadap kamera, bukan menatap layar; berhenti mengetik tidak terbaca |
| A122 Nadia — mengambil | V025 | 9463–9533 | kontak prop | ambil pulpen tidak terlihat; ganti komposisi ke Raka di layar presentasi |
| A123 Nadia — menunjuk dengan ujung pulpen | V025 | 9533–9603 | kontak prop | Nadia tidak menunjuk baris 380 dengan pulpen |
| A124 Nadia — menunjuk dengan ujung pulpen | V025 | 9603–9673 | kontak prop | Nadia tidak menunjuk baris 430 dengan pulpen |
| A125 Dontol — diam menatap | V026 | 9674–9754 | ekspresi/hold | Dontol menghadap kamera kaget, bukan menatap dua baris layar |
| A126 Dontol — napas tertahan | V026 | 9754–9795 | ekspresi/hold | napas tertahan tidak terbaca; ekspresi berganti via pose |
| A127 Dontol — menggenggam lebih erat sampai sampul menekuk sedikit | V026 | 9795–9876 | kontak prop | genggaman mengerat/sampul menekuk tidak terlihat; buku pose diam |
| A128 Dontol — bahu terangkat tegang | V026 | 9876–9916 | ekspresi/hold | bahu terangkat tegang tidak terbaca |
| A129 Nadia — meletakkan kembali pulpennya | V027 | 9916–9981 | kontak prop | meletakkan pulpen tidak terlihat; pulpen absen di tangan Nadia |
| A131 Dontol — mengangguk sambil tetap memegang buku kecil satu tangan | V027 | 10046–10079 | ekspresi/hold | mengangguk tidak terbaca; kepala pose diam |
| A133 Ponsel Dontol — bergetar | V028 | 10079–10102 | kontak prop | ponsel bergetar di saku tidak terlihat |
| A134 Dontol — mengeluarkan ponsel dengan tangan yang bebas | V028 | 10102–10148 | kontak prop | mengeluarkan ponsel tidak terlihat; ganti ke ruang rapat |
| A135 Kamera — mendekat, pesan terbaca jelas | V028 | 10148–10240 | teks/data | pesan Raka di ponsel tidak tampil/terbaca; frame ruang rapat |
| A136 Nadia — mencondongkan badan ikut membaca | V028 | 10240–10286 | ekspresi/hold | Nadia absen; condong ikut membaca ponsel tidak terjadi |
| A137 Dontol — wajah berubah tegang | V028 | 10286–10309 | ekspresi/hold | Dontol absen; wajah tegang tidak terlihat |
| A138 Dontol — menatap lama | V029 | 10309–10525 | ekspresi/hold | Dontol memegang ponsel tapi menatap kamera, bukan layar lama |
| A139 Dontol — jempol berhenti di atas kolom balasan tanpa mengetik | V029 | 10525–10669 | kontak prop | jempol di atas kolom balasan tidak terbaca |
| A141 Dontol — mengangguk | V030 | 10741–10760 | ekspresi/hold | mengangguk tidak terbaca |
| A142 Dontol — memasukkan kembali ponsel | V030 | 10760–10798 | kontak prop | memasukkan ponsel ke saku tidak terlihat; ponsel hilang via ganti frame |

### B05 — Agen kampung Selasa sore + teras malam (30 FAIL)

| Aksi | V | Frame | Kategori | Temuan |
|---|---|---|---|---|
| A145 Agen pengiriman sebelah balai desa sore hari — establishing lokasi (transisi pindah tempat+waktu) | V031 | 10875–10947 | teks/data | jendela mulai di kantor Nadia, bukan establishing agen; agen baru muncul belakangan |
| A146 Dimas — berdiri (state awal) | V031 | 10947–10983 | walk | Dimas absen di jendela (Nadia di kantor) |
| A147 Buku catatan agen Dimas — tergeletak (state awal) | V031 | 10947–10983 | kontak prop | buku catatan di belakang meja agen absen di jendela |
| A148 Tumpukan label kosong — tergeletak (state awal) | V031 | 10947–10983 | kontak prop | tumpukan label absen di jendela |
| A149 Paket-paket bertumpuk — bertumpuk (state awal) | V031 | 10947–10983 | kontak prop | tumpukan paket absen di jendela |
| A150 Warga paling depan (extra) — meletakkan | V031 | 10983–11054 | kontak prop | meletakkan karung beras tidak terlihat; ganti komposisi ke agen tanpa karung |
| A151 Warga berikutnya (extra, pemilik paket baju) — memegang | V031 | 10983–11054 | kontak prop | baju anak terlipat di atas paket tidak terbaca |
| A152 Warga berikutnya lagi (extra penanya ongkir) — berdiri di samping dan menunjuk | V031 | 10983–11054 | kontak prop | menunjuk papan tarif tidak terbaca |
| A153 Warga penanya ongkir (extra) — berbalik pulang berjalan tanpa membawa paket | V031 | 11054–11126 | walk | warga hilang via ganti frame; berbalik pulang berjalan tidak dieksekusi |
| A156 Nadia — membuka laptop | V031 | 11234–11306 | kontak prop | laptop sudah terbuka; gerak membuka di ujung meja tidak ada |
| A157 Dimas — mengangguk | V032 | 11429–11445 | ekspresi/hold | mengangguk Dimas tidak terbaca di wide pose diam |
| A158 Warga pemilik paket baju (extra) — menoleh sambil mengangkat sedikit paket bajunya | V032 | 11445–11476 | kontak prop | warga menoleh+mengangkat paket tidak terbaca; cast berganti |
| A159 Dimas — mengangguk | V033 | 11538–11578 | ekspresi/hold | mengangguk Dimas ke warga tidak terbaca |
| A160 Dimas — mengambil satu label | V033 | 11578–11658 | kontak prop | mengambil label dari tumpukan tidak terlihat |
| A161 Dimas — menempel label | V033 | 11658–11739 | kontak prop | menempel label ke paket baju tidak terlihat; Dimas/paket target absen |
| A162 Dimas — menggeser karung beras warga paling depan | V033 | 11739–11819 | kontak prop | menggeser karung beras tidak terlihat; karung absen |
| A163 Dimas — menggeser buku catatan agen | V033 | 11819–11939 | kontak prop | menggeser buku catatan ke tengah meja tidak terlihat |
| A164 Nadia — membalik halaman pelan-pelan sambil mencocokkan | V034 | 12094–12171 | kontak prop | membalik halaman sambil mencocokkan tidak terlihat; buku pose terbuka diam |
| A165 Kamera — mendekat, tulisan terbaca bergantian buku=laptop | V034 | 12094–12171 | teks/data | tulisan buku=laptop bergantian tidak terbaca; hanya halaman 02/380 |
| A166 Dontol — mengeluarkan pulpen dari saku dan mencatat di buku kecil | V034 | 12094–12171 | kontak prop | mengeluarkan pulpen+mencatat tidak terlihat; pose memegang buku diam |
| A167 Dimas — melayani warga berikutnya | V034 | 12094–12171 | kontak prop | Dimas melayani warga di ujung meja tidak terlihat; warga absen |
| A168 Antrean warga (extra kelompok) — mulai berkurang | V035 | 12668–12678 | walk | antrean tidak berkurang; cast sama pose diam |
| A169 Dimas — menumpuk paket terakhir | V035 | 12678–12694 | kontak prop | menumpuk paket terakhir ke rak tidak terlihat |
| A170 Dontol — memasukkan pulpen kembali | V035 | 12694–12704 | kontak prop | memasukkan pulpen ke saku tidak terlihat |
| A171 Dontol — menutup buku kecil dan menatap ragu | V035 | 12704–12714 | kontak prop | menutup buku+menatap ragu tidak terlihat |
| A172 Malam teras rumah orang tua — establishing transisi pindah tempat+waktu | V036 | 12950–13040 | teks/data | jendela mulai di agen lalu meja makan; establishing teras malam tidak bersih |
| A173 Dontol — duduk sendiri membaca berulang-ulang | V036 | 13040–13221 | walk | mulai di meja makan keluarga, bukan duduk sendiri membaca berulang di teras |
| A174 Bu Lastri — keluar berjalan membawa segelas teh | V036 | 13221–13356 | walk | Bu Lastri bergerak mendekat tapi segelas teh tidak terlihat dibawa |
| A175 Bu Lastri — meletakkan segelas teh | V036 | 13356–13447 | kontak prop | meletakkan segelas teh/kontak meja tidak terlihat; gelas absen |
| A176 Bu Lastri — duduk | V037 | 13447–13555 | walk | Bu Lastri tetap berdiri; duduk di bangku tidak dieksekusi |

### B06 — Ruang rapat, Rabu pagi (36 FAIL)

| Aksi | V | Frame | Kategori | Temuan |
|---|---|---|---|---|
| A179 Ruang rapat Rabu pagi — establishing transisi pindah tempat+waktu | V038 | 13609–13778 | teks/data | jendela mulai di teras malam, bukan establishing ruang rapat Rabu |
| A182 Laptop Raka tertutup — tergeletak (state awal) | V038 | 13778–13863 | kontak prop | laptop tertutup di depan Raka tidak terbaca |
| A185 Layar presentasi — masih kosong (state awal) | V038 | 13778–13863 | teks/data | layar tidak kosong; grafik/teks sudah tampil di akhir jendela |
| A186 Dontol — duduk memegang buku kecil di pangkuan (state awal) | V038 | 13778–13863 | walk | buku di pangkuan Dontol tidak terbaca |
| A187 Dontol — berdiri pelan | V039 | 13966–13994 | walk | Dontol tidak berdiri; tetap duduk/absen di wide |
| A188 Buku kecil Dontol — gemetar sedikit | V039 | 13994–14004 | kontak prop | buku gemetar di tangan tidak terbaca |
| A189 Dontol — membuka halaman catatannya | V039 | 14004–14023 | kontak prop | membuka halaman catatan tidak terlihat |
| A190 Dontol — menatap | V039 | 14023–14033 | ekspresi/hold | menatap Bu Sari tidak terbaca |
| A192 Raka — melipat tangan | V039 | 14033–14042 | kontak prop | Raka melipat tangan tidak terbaca |
| A193 Dontol — menoleh | V040 | 14258–14270 | ekspresi/hold | Dontol absen di frame; menoleh ke Raka tidak terlihat |
| A194 Dontol — menarik napas | V040 | 14270–14281 | ekspresi/hold | menarik napas tidak terbaca; ganti ke cast tertawa |
| A195 Dontol — kembali menatap tanpa duduk lagi | V040 | 14281–14305 | ekspresi/hold | kembali menatap Bu Sari tanpa duduk tidak terbaca |
| A196 Nadia — menekan tombol | V041 | 14501–14513 | kontak prop | menekan tombol/kontak tangan-laptop tidak terlihat |
| A199 Bu Sari — mencondongkan badan membaca | V041 | 14584–14608 | ekspresi/hold | Bu Sari absen; condong membaca layar tidak terjadi |
| A200 Raka — terdiam menatap | V041 | 14584–14608 | ekspresi/hold | Raka absen; terdiam menatap grafik tidak terlihat |
| A201 Bu Sari — membaca layar sekali lagi | V042 | 14740–14828 | ekspresi/hold | Bu Sari absen; membaca layar sekali lagi tidak terlihat |
| A202 Bu Sari — menoleh | V042 | 14828–14872 | ekspresi/hold | Bu Sari absen; menoleh ke Raka tidak terlihat |
| A203 Rekan kantor (extra kelompok) — saling pandang tanpa bicara | V042 | 14872–14916 | ekspresi/hold | extra absen; saling pandang tidak terjadi |
| A204 Raka — membuka laptopnya | V043 | 14916–14961 | kontak prop | membuka laptop tidak terlihat gerak lid-nya; ganti komposisi |
| A207 Raka — menatap canggung | V043 | 15028–15051 | ekspresi/hold | Raka menatap kamera tersenyum; Bu Sari absen, canggung tidak terbaca |
| A208 Bu Sari — mengangguk pelan | V044 | 15051–15070 | ekspresi/hold | Bu Sari absen; mengangguk tidak terlihat |
| A209 Bu Sari — menatap | V044 | 15070–15089 | ekspresi/hold | Bu Sari absen; menatap Dontol berdiri tidak terjadi |
| A210 Bu Sari — menatap bergantian | V044 | 15089–15127 | ekspresi/hold | Bu Sari absen; menatap bergantian tidak terjadi |
| A211 Dontol dan Raka — saling pandang kaget | V045 | 15541–15890 | ekspresi/hold | saling pandang kaget tidak terbaca di wide pose diam |
| A212 Nadia — menahan senyum | V045 | 15541–15890 | ekspresi/hold | menahan senyum Nadia tidak terbaca |
| A213 Dontol — duduk lagi pelan-pelan | V046 | 15890–16011 | walk | Dontol sudah duduk; duduk lagi pelan tidak dieksekusi |
| A214 Dontol — meletakkan buku kecilnya | V046 | 16011–16091 | kontak prop | meletakkan buku di meja tidak terlihat |
| A215 Tangan Dontol — masih gemetar sedikit | V046 | 16091–16132 | kontak prop | tangan gemetar tidak terbaca |
| A216 Nadia — tersenyum kecil | V046 | 16091–16132 | ekspresi/hold | senyum kecil Nadia tidak terbaca di wide |
| A217 Raka — berdiri | V047 | 16009–16024 | walk | berdiri Raka tidak terlihat geraknya; muncul berdiri via ganti frame |
| A220 Raka — menepuk bahu sekali canggung | V047 | 16132–16163 | kontak prop | tepuk bahu/kontak tangan-bahu tidak terbaca di wide pose diam |
| A221 Dontol — menoleh | V047 | 16163–16178 | ekspresi/hold | Dontol menoleh ke Raka tidak terbaca |
| A222 Raka — tertawa kecil | V048 | 16418–16437 | ekspresi/hold | tertawa kecil Raka tidak terbaca di wide |
| A225 Dontol — menutup buku tulis kecil sampul cokelatnya | V048 | 16497–16557 | kontak prop | menutup buku tidak terlihat |
| A226 Dontol — memasukkan buku ke saku kemeja | V048 | 16557–16596 | kontak prop | memasukkan buku ke saku tidak terlihat; ganti ke kubikel buku tetap di tangan |
| A227 Nadia — menutup laptopnya | V048 | 16596–16636 | kontak prop | laptop Nadia tetap terbuka; menutup tidak dieksekusi |

### B07 — Ruang rapat, sebulan kemudian (16 FAIL)

| Aksi | V | Frame | Kategori | Temuan |
|---|---|---|---|---|
| A228 Ruang rapat sebulan kemudian — establishing transisi pindah waktu | V049 | 16636–16755 | teks/data | jendela mulai di kubikel Nadia, bukan establishing rapat sebulan kemudian |
| A232 Dontol — berdiri di depan ruangan memegang buku kecil cokelat (state awal) | V049 | 16755–16814 | walk | Dontol duduk di meja, bukan berdiri di depan ruangan memegang buku |
| A233 Semua tokoh — menoleh menunggu tanpa bicara | V049 | 16814–16933 | ekspresi/hold | semua menoleh menunggu Dontol di depan tidak terbaca; Dontol duduk |
| A234 Dontol — membuka buku kecilnya | V050 | 17038–17053 | kontak prop | membuka buku tidak terlihat; Dontol/buku absen di frame |
| A235 Dontol — menulis sebentar | V050 | 17053–17084 | kontak prop | menulis sebentar tidak terlihat |
| A236 Dontol — mengangkat kepala dan menatap | V050 | 17084–17099 | ekspresi/hold | mengangkat kepala menatap Bu Sari tidak terbaca |
| A239 Bu Sari — mengangguk | V051 | 17400–17490 | ekspresi/hold | mengangguk Bu Sari tidak terbaca di wide pose diam |
| A240 Raka — menoleh dan mengangguk sekali | V051 | 17490–17671 | ekspresi/hold | Raka menoleh+mengangguk tidak terbaca |
| A241 Dontol — menutup buku kecilnya pelan-pelan | V051 | 17671–17852 | kontak prop | menutup buku tidak terlihat; ganti ke kubikel |
| A242 Dontol — tersenyum lega | V051 | 17852–17943 | ekspresi/hold | senyum lega Dontol tidak terbaca di wide |
| A244 Nadia — menutup laptopnya | V052 | 18530–18726 | kontak prop | laptop Nadia tetap terbuka; menutup tidak terlihat |
| A245 Bu Sari — mengumpulkan berkas di depannya | V052 | 18530–18726 | kontak prop | mengumpulkan berkas tidak terlihat; berkas absen |
| A247 Raka — menepuk bahu Dontol sekali | V052 | 19020–19215 | kontak prop | tepuk bahu/kontak tidak terbaca di wide pose diam |
| A248 Dontol — tersenyum | V052 | 19215–19313 | ekspresi/hold | senyum Dontol tidak terbaca di wide |
| A249 Dontol — menutup buku tulis kecil sampul cokelatnya | V052 | 19313–19411 | kontak prop | menutup buku tidak terlihat |
| A250 Dontol — memasukkan buku ke saku kemejanya sambil tetap berjalan keluar bareng Raka dan Nadia | V052 | 19411–19999 | walk | grup berjalan keluar terbaca, tapi memasukkan buku ke saku tidak terlihat; buku hilang via frame |

## Aksi PASS (54, untuk keadilan)

A005 (V001), A012 (V002), A027 (V005), A028 (V005), A037 (V007), A038 (V007), A039 (V007), A040 (V007), A041 (V007), A043 (V007), A046 (V009), A052 (V009), A048 (V009), A050 (V009), A060 (V011), A062 (V011), A068 (V012), A070 (V013), A071 (V013), A072 (V014), A109 (V022), A110 (V022), A111 (V022), A113 (V022), A119 (V024), A130 (V027), A132 (V027), A140 (V029), A143 (V030), A144 (V030), A154 (V031), A155 (V031), A177 (V037), A178 (V037), A180 (V038), A181 (V038), A183 (V038), A184 (V038), A191 (V039), A197 (V041), A198 (V041), A205 (V043), A206 (V043), A218 (V047), A219 (V047), A223 (V048), A224 (V048), A229 (V049), A230 (V049), A231 (V049), A237 (V050), A238 (V050), A243 (V052), A246 (V052).

## Kesimpulan gate

**FAIL — tahan.** Syarat J (100% V tercakup, 100% A terbaca dieksekusi, urutan benar, prop kontinu, kontak/hasil benar, tidak ada aksi karangan, tidak ada aksi yang hanya diwakili pose/camera move, file 30 fps + frame count tepat) hanya terpenuhi pada syarat file. 196 aksi gagal, 51/52 VISUAL gagal. Render full kualitas dilarang sebelum perbaikan + validator + animatic full ulang + verifier fresh ulang dari awal sampai nol temuan.
