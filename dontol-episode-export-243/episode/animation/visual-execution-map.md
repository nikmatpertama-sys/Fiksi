# Visual Execution Map — Dontol (tong kosong nyaring bunyinya)

Sumber kejadian: `SCRIPT.md` episode `running-2026-12-24-stikilat-revisi-ending-v2` (terkunci). Kontrak: skill fiksiGPT Tahap 5.0 (`animation/visual-execution-map.md`). Timing: `vo-rakitan-v3/timing.json`, 89 segmen, durasi 666,617 detik, 30 fps = frame 0–19999 (frame akhir VO 19998,5 dibulatkan 19999). Baris terucap L001–L089 cocok 1:1 urutan dan teks persis dengan segmen timing idx 0–88 (terverifikasi programatis, 0 mismatch).

## Aturan penjadwalan frame yang dipakai

- Frame = round(detik × 30). `frame_window` tiap aksi = frame mulai / frame kontak-puncak (tengah rentang aksi) / frame selesai.
- Aksi dalam satu baris VISUAL diurutkan sesuai urutan kalimat naskah; aksi yang dinyatakan simultan/kelompok memakai rentang yang sama (kolom `sim`). Bobot durasi berbeda per aksi (jalan/menulis/close-up teks lebih lama daripada angguk/lirik); tidak semua aksi sama durasi.
- Transisi pindah tempat/waktu dijadwalkan di gap VO sebelum segmen berikutnya (gap 3–5 detik di timing.json), establishing berlanjut di bawah narasi pertama adegan baru. Aksi reaksi dijadwalkan sesudah baris pemicunya; teks layar/buku/ponsel dijadwalkan terbaca sebelum tokoh bereaksi/menjelaskan angka.
- Narasi abstrak tanpa tindakan baru di naskah dipetakan ke aksi yang sedang berlangsung/hold (lihat kolom anchor tiap L), tanpa menciptakan gerakan/benda/lokasi baru.
- **Batas ketepatan:** timing.json hanya berisi timing per segmen, bukan word-alignment per kata. Frame kontak di peta ini adalah jadwal segmen-level; klaim sinkron kata pemicu ±2 frame (Tahap 5e) belum bisa dibuktikan dari file ini dan wajib dicek dari word-alignment/audio sebelum render final diklaim lolos.

## Blocker / kompresi timing yang tercatat (tidak dikarang hilang)

- **B-01 V001 vs L001:** VO mulai di detik 0,00 tanpa pre-roll, padahal V001 meminta tulisan layar ditahan terbaca *sebelum* pindah ke wajah Dontol dan Raka bicara L001. Peta menjadwalkan establishing+hold teks+glide wajah di dalam rentang L001 (frame 0–120). Kalau hold terbaca harus benar-benar sebelum suara pertama, perlu pre-roll sunyi dan seluruh frame VO bergeser; keputusan itu di luar peta ini.
- **B-02 V013+V014:** naskah menulis ruang transisi 2 detik (kembali masa kini) + 5 detik (pulang kampung) = 7 detik, tetapi gap VO sebelum L024 hanya 5,00 detik. Peta memadatkan fade+motor keluar kota ke 1,5 detik pertama gap dan melanjutkan perjalanan motor di bawah narasi L024 sampai Dontol duduk di meja makan.
- **B-03 V006 dan V030:** aksi sesudah rapat (Raka jalan kembali, tutup laptop bunyi keras, rekan berdiri, Dontol tutup buku masuk saku) harus selesai sebelum gap transisi V007; jalan kembali Dontol ke mejanya (V030) harus selesai sebelum gap transisi V031, dan Raka memutari ujung meja (V047) harus selesai sebelum minta maaf L074 sehingga jalannya dimulai di ekor narasi L073. Semuanya dijadwalkan rapat/simultan sebagian di bawah dialog terakhir adegan. Jalan tetap wajib terlihat penuh, tidak boleh diganti cut/teleport untuk menghemat frame.
- **B-04 V020:** teks buku AGN-SKM-01/02 + catatan pindah harus terbaca bergantian sebelum Dimas menjawab L036, tetapi gap sesudah L035 hanya 0,55 detik. Peta memperpanjang pembacaan teks ke awal rentang L036; jawaban Dimas secara visual baru sesudah teks terbaca.
- **B-05 V052:** narasi penutup L084–L089 berdurasi 68,07 detik sesudah pepatah, sementara aksi tertulisnya adalah pembubaran rapat dan jalan keluar bertiga. Sesuai perintah naskah tokoh beraksi kontinu selama narasi penutup, keluar satu-satu dan jalan keluar Dontol+Raka+Nadia disebar kontinu sampai frame akhir; ruangan tidak boleh kosong di awal CTA lalu diam.
- **B-06 Pulpen Beat 7 (V050):** naskah menulis Dontol menulis sebentar di buku kecil sebulan kemudian tanpa menulis asal pulpennya. Peta tidak menciptakan aksi mengambil pulpen baru; pulpen sudah di tangan bersama buku sejak establishing V049.
- **B-07 Buku ditutup dua kali (V051+V052):** naskah menulis Dontol menutup buku pelan-pelan (V051) lalu menutup buku lagi sebelum masuk saku sambil jalan (V052). Peta mencatat keduanya apa adanya; V052 adalah memastikan tertutup rapat, bukan membuka lagi tanpa sumber.

## Ringkasan hitungan

- Beat: 7 (B01–B07)
- Baris VISUAL: 52 (V001–V052)
- Aksi atomik: 250 (A001–A250)
- Baris terucap: 89 (L001–L089) = 89 segmen timing
- Aksi jalan/pindah tempat wajib: 22 (daftar di bagian akhir)
- Coverage peta: 52/52 baris VISUAL, 250/250 aksi atomik ber-ID dan ber-frame, 89/89 baris terucap ber-anchor = 100%.

## Peta urut naskah (B / V / A / L)


### B01 — BEAT 1 — Kantor pengiriman, ruang rapat, Senin pagi


#### V001 (B01) frame 0–120 · voice_anchor: L001 (dialog Raka berjalan di atas establishing; lihat Blocker B-01)

> VISUAL asli: Ruang rapat kantor pengiriman, pagi hari. Bu Sari duduk di kepala meja dengan pulpennya tergeletak di meja di depannya, Raka berdiri di sisi kiri layar presentasi memegang pulpennya di tangan kanan, laptop Raka terbuka di meja di depan kursi kosongnya di sisi kiri meja, dekat tempat Raka berdiri, Dontol duduk di ujung kanan meja dengan buku tulis kecil sampul cokelat terbuka di depannya dan pulpennya tergeletak di atas buku kecil itu, rekan-rekan kantor lain duduk mengelilingi meja sebagai extra kelompok. Di layar terbaca judul "Agen Sukamaju", kode "AGN-SKM-02", rentang "September-November", batang total "380 paket" yang jauh di bawah garis bertuliskan "batas sewa 750 paket", kamera menahan tulisan-tulisan itu terbaca jelas sebelum pindah ke wajah Dontol yang menunduk ke buku kecilnya.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A001 | V001 | Bu Sari → duduk (state awal) → kursi kepala meja | berdiri/di luar frame sebelum adegan | sudah duduk di kepala meja sejak frame pertama; postur menghadap meja/ruangan | kontak duduk: badan-kursi kepala meja | duduk di kepala meja, pulpen tergeletak di meja di depannya | state awal Beat 1; pulpen TIDAK di tangan sampai V003 | L001 (dialog Raka berjalan di atas establishing; lihat Blocker B-01) | 0/6/13 | est |
| A002 | V001 | Pulpen Bu Sari → tergeletak (state awal) → meja di depan Bu Sari | di meja | tergeletak diam, terlihat | kontak pulpen-permukaan meja | tetap tergeletak di depan Bu Sari | diambil Bu Sari di V003 | L001 (dialog Raka berjalan di atas establishing; lihat Blocker B-01) | 0/6/13 | est |
| A003 | V001 | Raka → berdiri (state awal) → sisi kiri layar presentasi | di sisi kiri layar | berdiri presentasi menghadap ruangan/Bu Sari | kontak kaki-lantai | berdiri di sisi kiri layar | tetap berdiri sampai V006 kembali ke kursinya | L001 (dialog Raka berjalan di atas establishing; lihat Blocker B-01) | 0/6/13 | est |
| A004 | V001 | Raka → memegang → pulpen Raka di tangan kanan | pulpen di tangan kanan sejak awal rapat | genggaman tangan kanan dipertahankan selama establishing + L001 | kontak telapak/jari tangan kanan-badan pulpen Raka | pulpen tetap di tangan kanan Raka | pulpen yang sama dipakai menunjuk di V005; tidak pernah diletakkan di Beat 1 | L001 (dialog Raka berjalan di atas establishing; lihat Blocker B-01) | 0/6/13 | est |
| A005 | V001 | Laptop Raka → terbuka (state awal) → meja di depan kursi kosong Raka sisi kiri meja | terbuka di meja, dekat tempat Raka berdiri | layar terbuka menghadap kursi kosong Raka; tidak disentuh | kontak alas laptop-meja | tetap terbuka di depan kursi kosong Raka | ditutup Raka di V006 sesudah ia kembali duduk | L001 (dialog Raka berjalan di atas establishing; lihat Blocker B-01) | 0/6/13 | est |
| A006 | V001 | Dontol → duduk (state awal) → ujung kanan meja | duduk di ujung kanan meja | duduk menghadap meja; buku kecil sampul cokelat terbuka di depannya | kontak duduk: badan-kursi ujung kanan | duduk, buku kecil terbuka di depannya | posisi ini dipertahankan sepanjang Beat 1 | L001 (dialog Raka berjalan di atas establishing; lihat Blocker B-01) | 0/6/13 | est |
| A007 | V001 | Pulpen Dontol → tergeletak (state awal) → di atas buku kecil terbuka Dontol | tergeletak di atas halaman buku | diam di atas buku, terlihat | kontak pulpen-halaman buku kecil | tetap di atas buku kecil | diambil Dontol di V002 | L001 (dialog Raka berjalan di atas establishing; lihat Blocker B-01) | 0/6/13 | est |
| A008 | V001 | Rekan kantor (extra kelompok) → duduk (state awal) → mengelilingi meja rapat | duduk mengelilingi meja | duduk sebagai kelompok; tanpa dialog | kontak duduk: badan-kursi masing-masing | duduk mengelilingi meja | tertwa di V002; berdiri di V006 | L001 (dialog Raka berjalan di atas establishing; lihat Blocker B-01) | 0/6/13 | est |
| A009 | V001 | Layar presentasi → menampilkan teks terbaca → judul/kode/rentang/batang/garis batas | layar menyala | tampilkan persis: "Agen Sukamaju", "AGN-SKM-02", "September-November", batang total "380 paket" jauh di bawah garis "batas sewa 750 paket" | none (teks layar) | seluruh tulisan terbaca jelas | grafik yang sama ditunjuk Raka di V005 | L001 (dialog Raka berjalan di atas establishing; lihat Blocker B-01) | 13/33/53 | - |
| A010 | V001 | Kamera → menahan lalu berpindah → tulisan layar -> wajah Dontol | framing tulisan layar | hold tulisan terbaca jelas -> glide/pindah ke wajah Dontol yang menunduk ke buku kecilnya | none | framing wajah Dontol menunduk ke buku kecil | Dontol tetap menunduk; L001 Raka terdengar | L001 (dialog Raka berjalan di atas establishing; lihat Blocker B-01) | 53/73/93 | - |
| A011 | V001 | Dontol → menunduk → buku kecilnya | duduk ujung kanan, kepala tegak | kepala turun, pandangan ke buku kecil terbuka | none | menunduk ke buku kecil | dipertahankan masuk V002 | L001 (dialog Raka berjalan di atas establishing; lihat Blocker B-01) | 93/106/120 | - |

- **L001** (DIALOG Raka, segmen timing idx 0, 0.00–3.99 dtk, frame 0–120) anchor visual: V001 establishing; Raka bicara — "Kalau nunggu Dontol jawab, rapatnya bisa lanjut besok pagi."

#### V002 (B01) frame 120–341 · voice_anchor: L002 (narasi tawa); putaran pulpen berlanjut sebagai hold L003-L004

> VISUAL asli: Rekan-rekan kantor tertawa, Dontol ikut tersenyum sebentar lalu senyumnya hilang, tangannya mengambil pulpen yang tergeletak di atas buku kecilnya lalu memutar-mutar pulpen itu di atas buku kecilnya.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A012 | V002 | Rekan kantor (extra kelompok) → tertawa → Dontol/ejekan Raka L001 | duduk mengelilingi meja | tawa kelompok sesudah L001 selesai | none | tertawa, lalu mereda di V003 | reaksi hanya sesudah L001, tidak mendahului | L002 (narasi tawa); putaran pulpen berlanjut sebagai hold L003-L004 | 120/142/164 | - |
| A013 | V002 | Dontol → tersenyum sebentar → rekan-rekan kantor | menunduk ke buku kecil | angkat wajah sedikit -> senyum singkat | none | tersenyum sebentar | langsung diikuti senyum hilang | L002 (narasi tawa); putaran pulpen berlanjut sebagai hold L003-L004 | 164/175/186 | - |
| A014 | V002 | Dontol → senyumnya hilang → none | tersenyum sebentar | senyum memudar -> wajah datar/menunduk lagi | none | tidak tersenyum, menunduk | memicu ambil pulpen | L002 (narasi tawa); putaran pulpen berlanjut sebagai hold L003-L004 | 186/197/208 | - |
| A015 | V002 | Dontol → mengambil → pulpen yang tergeletak di atas buku kecilnya | pulpen di atas buku kecil terbuka; tangan Dontol bebas | reach tangan ke pulpen di atas buku -> grasp -> lift dari halaman | kontak jari-pulpen Dontol di atas buku kecil | pulpen di tangan Dontol, buku tetap terbuka di meja | pulpen yang sama dari V001; tidak teleport ke tangan | L002 (narasi tawa); putaran pulpen berlanjut sebagai hold L003-L004 | 208/230/252 | - |
| A016 | V002 | Dontol → memutar-mutar → pulpen itu di atas buku kecilnya | pulpen tergenggam di atas buku | putar pulpen berulang di atas buku kecil selama L002 dan berlanjut hold L003-L004 | kontak jari-pulpen terus-menerus; pulpen di atas buku, tidak menulis | tetap memutar pulpen di atas buku | berhenti/digantikan menulis kata Jumat di V006; selama L003-L004 tidak ada aksi baru | L002 (narasi tawa); putaran pulpen berlanjut sebagai hold L003-L004 | 252/296/341 | - |

- **L002** (NARASI, segmen timing idx 1, 4.54–11.36 dtk, frame 136–341) anchor visual: V002 berlanjut/hold (tanpa aksi baru) — "Orang-orang ketawa. Aku juga ketawa, tapi cuma sebentar, karena aku memang belum menjawab apa-apa."

- **L003** (NARASI, segmen timing idx 2, 11.81–19.95 dtk, frame 354–598) anchor visual: V002 berlanjut/hold (tanpa aksi baru) — "Namaku Dontol. Di kantor pengiriman tempatku kerja, aku yang paling sering dibilang lemot, kadang sekalian dibilang bodoh."

- **L004** (NARASI, segmen timing idx 3, 20.40–33.56 dtk, frame 612–1007) anchor visual: V002 berlanjut/hold (tanpa aksi baru) — "Padahal aku bukan tidak bisa kerja. Aku cuma tidak bisa menjawab sebelum kepalaku selesai memeriksa jawabannya, dan di ruangan yang serba cepat itu, diam sebentar saja sudah kedengaran seperti tidak tahu apa-apa."

#### V003 (B01) frame 1007–1209 · voice_anchor: visual-only pemicu L006; berjalan di bawah L005 (perkenalan Bu Sari)

> VISUAL asli: Bu Sari mengambil pulpen yang sejak awal rapat tergeletak di meja di depannya, lalu mengetuk meja pelan dengan ujung pulpen itu, tawa di ruangan berhenti, semua menoleh ke Bu Sari lalu ke Dontol.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A017 | V003 | Bu Sari → mengambil → pulpen yang sejak awal rapat tergeletak di meja di depannya | duduk kepala meja; pulpen tergeletak di depannya (V001) | reach -> grasp pulpen di meja -> lift | kontak jari-pulpen Bu Sari di permukaan meja | pulpen Bu Sari di tangannya | pulpen yang sama dari V001 | visual-only pemicu L006; berjalan di bawah L005 (perkenalan Bu Sari) | 1007/1032/1057 | - |
| A018 | V003 | Bu Sari → mengetuk pelan → meja dengan ujung pulpen itu | pulpen tergenggam di atas meja | turunkan ujung pulpen -> kontak ketuk pelan di meja -> angkat sedikit | kontak ujung pulpen-permukaan meja (frame kontak = puncak aksi) | pulpen terangkat dari meja, tetap di tangan Bu Sari | ketukan ini menghentikan tawa | visual-only pemicu L006; berjalan di bawah L005 (perkenalan Bu Sari) | 1057/1082/1108 | - |
| A019 | V003 | Rekan kantor + Dontol (ruangan) → tawa berhenti → none | tawa V002 sudah mereda, sisa suasana tawa | tawa berhenti total sesudah ketukan | none | ruangan diam | diam dipertahankan masuk pertanyaan L006 | visual-only pemicu L006; berjalan di bawah L005 (perkenalan Bu Sari) | 1108/1120/1133 | - |
| A020 | V003 | Semua tokoh di ruangan → menoleh → Bu Sari lalu Dontol | pandangan tersebar | menoleh ke Bu Sari -> lalu menoleh ke Dontol, berurutan | none | pandangan tertuju ke Dontol | urutan dua arah pandang tidak dibalik/dis simultankan | visual-only pemicu L006; berjalan di bawah L005 (perkenalan Bu Sari) | 1133/1171/1209 | - |

- **L005** (NARASI, segmen timing idx 4, 34.01–40.30 dtk, frame 1020–1209) anchor visual: V003 berlanjut/hold (tanpa aksi baru) — "Bu Sari itu atasanku. Dia yang memutuskan agen mana yang diteruskan dan agen mana yang ditutup."

- **L006** (DIALOG Bu Sari, segmen timing idx 5, 40.85–46.52 dtk, frame 1226–1396) anchor visual: V003 berlanjut/hold (tanpa aksi baru) — "Dontol, menurutmu agen di kampungmu itu masih layak dipertahankan atau tidak?"

#### V004 (B01) frame 1396–1562 · voice_anchor: visual-only sesudah L006; Dontol menjawab L007 sesudahnya

> VISUAL asli: Dontol diam, melihat grafik di layar, lalu melihat catatan di buku kecilnya. rekan di sebelah Dontol meliriknya, Raka melipat tangan menunggu.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A021 | V004 | Dontol → diam → none | duduk ujung kanan, pulpen di tangan di atas buku | diam, tidak langsung menjawab pertanyaan L006 | none | tetap diam sesaat | diam ini yang dijawab L007 | visual-only sesudah L006; Dontol menjawab L007 sesudahnya | 1396/1419/1443 | - |
| A022 | V004 | Dontol → melihat → grafik di layar presentasi | menunduk ke buku | angkat kepala -> pandangan ke grafik 380/750 di layar | none | menatap grafik layar | grafik sama V001/V005 | visual-only sesudah L006; Dontol menjawab L007 sesudahnya | 1443/1467/1491 | - |
| A023 | V004 | Dontol → melihat → catatan di buku kecilnya | menatap grafik layar | turunkan pandangan dari layar -> ke catatan buku kecil terbuka | none | menatap buku kecil | urutan layar dulu, buku kemudian | visual-only sesudah L006; Dontol menjawab L007 sesudahnya | 1491/1514/1538 | - |
| A024 | V004 | Rekan di sebelah Dontol (extra) → melirik → Dontol | duduk di sebelah Dontol | lirikan ke Dontol | none | melirik Dontol | extra tanpa dialog | visual-only sesudah L006; Dontol menjawab L007 sesudahnya | 1538/1550/1562 | sim |
| A025 | V004 | Raka → melipat tangan menunggu → none | berdiri sisi kiri layar, pulpen tangan kanan | lipat tangan menunggu; pulpen tetap tergenggam tangan kanan | kontak lengan-tangan terlipat; jari-pulpen Raka tetap | tangan terlipat, menunggu jawaban Dontol | tetap berdiri; pulpen tidak diletakkan | visual-only sesudah L006; Dontol menjawab L007 sesudahnya | 1538/1550/1562 | sim |

- **L007** (DIALOG Dontol, segmen timing idx 6, 47.07–52.07 dtk, frame 1412–1562) anchor visual: V004 berlanjut/hold (tanpa aksi baru) — "Saya belum berani bilang layak atau tidak, Bu. Datanya mau saya cek sekali lagi."

- **L008** (DIALOG Raka, segmen timing idx 7, 52.62–57.59 dtk, frame 1579–1728) anchor visual: V004 berlanjut/hold (tanpa aksi baru) — "Nah, itu dia. Ditanya apa, jawabnya cek dulu."

- **L009** (NARASI, segmen timing idx 8, 58.14–64.96 dtk, frame 1744–1949) anchor visual: V004 berlanjut/hold (tanpa aksi baru) — "Raka rekan seniorku. Presentasinya selalu paling cepat, dan suaranya paling kedengaran satu ruangan."

#### V005 (B01) frame 1744–2055 · voice_anchor: L009 (perkenalan Raka) -> L010 (angka 380/750); teks terbaca sebelum/sejalan angka disebut

> VISUAL asli: Raka menunjuk grafik batang yang rendah di layar dengan pulpen yang sejak awal rapat dipegangnya di tangan kanan, kamera mendekat sampai tulisan "Agen Sukamaju", kode "AGN-SKM-02", rentang "September-November", nilai "380 paket", dan garis "batas sewa 750 paket" di layar terbaca jelas, baru kembali ke Raka.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A026 | V005 | Raka → menunjuk → grafik batang rendah di layar dengan pulpen tangan kanan | berdiri sisi kiri layar, tangan terlipat menunggu (V004), pulpen di tangan kanan | buka lipatan tangan -> angkat tangan kanan berpulpen -> arahkan ujung pulpen ke batang rendah di layar | kontak jari-pulpen Raka; ujung pulpen menunjuk batang, tidak menyentuh layar kecuali staging mengharuskan | ujung pulpen tertuju ke batang 380 | pulpen yang sama sejak V001 | L009 (perkenalan Raka) -> L010 (angka 380/750); teks terbaca sebelum/sejalan angka disebut | 1744/1796/1848 | - |
| A027 | V005 | Kamera → mendekat (close-up teks) → layar presentasi | framing Raka+layar | glide mendekat sampai "Agen Sukamaju", "AGN-SKM-02", "September-November", "380 paket", garis "batas sewa 750 paket" terbaca jelas; hold terbaca | none | tulisan layar terbaca jelas memenuhi framing | teks persis V001; tidak diganti | L009 (perkenalan Raka) -> L010 (angka 380/750); teks terbaca sebelum/sejalan angka disebut | 1848/1917/1986 | - |
| A028 | V005 | Kamera → kembali → Raka | close-up tulisan layar | glide kembali ke framing Raka sesudah tulisan terbaca | none | Raka kembali terlihat presentasi | baru sesudah itu L010 berjalan penuh | L009 (perkenalan Raka) -> L010 (angka 380/750); teks terbaca sebelum/sejalan angka disebut | 1986/2020/2055 | - |

- **L010** (DIALOG Raka, segmen timing idx 9, 65.51–79.49 dtk, frame 1965–2385) anchor visual: V005 berlanjut/hold (tanpa aksi baru) — "Data tiga bulan terakhir jelas, Bu. Paketnya cuma 380 paket, padahal batas supaya sewanya tertutup 750 paket. Kalau diteruskan, kita cuma bayar sewa tempat."

- **L011** (NARASI, segmen timing idx 10, 80.04–84.70 dtk, frame 2401–2541) anchor visual: V005 berlanjut/hold (tanpa aksi baru) — "Agen yang dia maksud ada di kampungku. Yang jaga adikku sendiri."

- **L012** (NARASI, segmen timing idx 11, 85.15–93.96 dtk, frame 2554–2819) anchor visual: V005 berlanjut/hold (tanpa aksi baru) — "Kalau aku langsung membela, kedengarannya pasti seperti membela keluarga sendiri. Kalau aku diam saja, agen itu bisa ditutup hari Jumat."

- **L013** (DIALOG Bu Sari, segmen timing idx 12, 94.51–98.76 dtk, frame 2835–2963) anchor visual: V006 (menulis Jumat terpicu kata Jumat L013) — "Keputusannya Jumat. Kalau ada data lain, bawa sebelum itu."

#### V006 (B01) frame 2865–2963 · voice_anchor: L013 kata "Jumat" pemicu menulis; sisa aksi sesudah rapat, sebelum transisi V007 (lihat Blocker B-03)

> VISUAL asli: Dontol menulis kata Jumat di buku kecilnya dengan pulpen yang sejak tadi di tangannya, lalu tangannya berhenti di atas kertas. Raka kembali ke kursi kosongnya di sisi kiri meja lalu menutup laptopnya yang sejak awal rapat terbuka di meja depannya, dengan bunyi keras, rekan-rekan mulai berdiri, Dontol tetap duduk menatap tulisannya, lalu menutup buku kecilnya dan memasukkan buku itu ke saku kemejanya bersama pulpennya.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A029 | V006 | Dontol → menulis kata "Jumat" → buku kecilnya dengan pulpen yang sejak tadi di tangannya | duduk ujung kanan; buku terbuka; pulpen di tangan (V002) | ujung pulpen turun ke halaman -> tulis kata Jumat -> angkat | kontak ujung pulpen-halaman buku kecil | kata "Jumat" tertulis di buku kecil | pulpen yang sama sejak V002; kata persis "Jumat" | L013 kata "Jumat" pemicu menulis; sisa aksi sesudah rapat, sebelum transisi V007 (lihat Blocker B-03) | 2865/2875/2885 | - |
| A030 | V006 | Dontol → tangan berhenti → di atas kertas buku kecil | baru selesai menulis | tangan berhenti melayang di atas kertas, pulpen tetap tergenggam | none (melayang di atas kertas) | tangan berhenti di atas kertas | jeda sebelum menutup buku | L013 kata "Jumat" pemicu menulis; sisa aksi sesudah rapat, sebelum transisi V007 (lihat Blocker B-03) | 2885/2888/2891 | - |
| A031 | V006 | Raka → kembali berjalan → kursi kosongnya di sisi kiri meja | berdiri sisi kiri layar presentasi | berjalan dari sisi layar ke kursi kosongnya di sisi kiri meja -> sampai di kursi | kontak kaki-lantai sepanjang jalan | tiba di kursi kosong sisi kiri meja | WAJIB jalan terlihat; tidak teleport dari layar ke kursi | L013 kata "Jumat" pemicu menulis; sisa aksi sesudah rapat, sebelum transisi V007 (lihat Blocker B-03) | 2891/2901/2911 | - |
| A032 | V006 | Raka → menutup → laptopnya yang sejak awal rapat terbuka di meja depannya | laptop terbuka di depan kursi Raka (V001); Raka tiba di kursinya | reach tutup layar laptop -> turunkan sampai tertutup, bunyi keras | kontak tangan-tutup layar laptop; kontak tutup-alas laptop saat bunyi keras | laptop Raka tertutup di meja depannya | laptop yang sama V001; bunyi keras sinkron frame kontak | L013 kata "Jumat" pemicu menulis; sisa aksi sesudah rapat, sebelum transisi V007 (lihat Blocker B-03) | 2911/2917/2924 | - |
| A033 | V006 | Rekan kantor (extra kelompok) → mulai berdiri → kursi masing-masing mengelilingi meja | duduk mengelilingi meja | mulai berdiri dari kursi masing-masing | kontak kaki-lantai; lepas kontak duduk | berdiri/mulai meninggalkan meja | simultan kelompok; Dontol TIDAK ikut berdiri | L013 kata "Jumat" pemicu menulis; sisa aksi sesudah rapat, sebelum transisi V007 (lihat Blocker B-03) | 2924/2930/2937 | sim |
| A034 | V006 | Dontol → tetap duduk menatap → tulisannya (kata Jumat) di buku kecil | duduk ujung kanan, tangan berhenti di atas kertas | tetap duduk, pandangan ke tulisan, sementara rekan berdiri | none | tetap duduk menatap tulisan | kontras wajib: Dontol tidak berdiri bersama rekan | L013 kata "Jumat" pemicu menulis; sisa aksi sesudah rapat, sebelum transisi V007 (lihat Blocker B-03) | 2924/2930/2937 | sim |
| A035 | V006 | Dontol → menutup → buku kecilnya | buku terbuka di meja, pulpen di tangan | tutup sampul buku kecil sampai rapat | kontak tangan-sampul buku kecil | buku kecil tertutup, pulpen tetap di tangan | sebelum masuk saku | L013 kata "Jumat" pemicu menulis; sisa aksi sesudah rapat, sebelum transisi V007 (lihat Blocker B-03) | 2937/2943/2950 | - |
| A036 | V006 | Dontol → memasukkan → buku kecil itu ke saku kemejanya bersama pulpennya | buku tertutup + pulpen di tangan; duduk | angkat buku+pulpen -> masukkan ke saku kemeja -> tangan lepas | kontak buku/pulpen-mulut saku kemeja | buku kecil + pulpen Dontol di saku kemeja | state saku ini dibawa ke Beat 3 (dikeluarkan V019); Beat 2 flashback memakai versi masa kecil terpisah | L013 kata "Jumat" pemicu menulis; sisa aksi sesudah rapat, sebelum transisi V007 (lihat Blocker B-03) | 2950/2956/2963 | - |

### B02 — BEAT 2 — Halaman rumah di kampung, masa kecil Dontol


#### V007 (B02) frame 2963–3226 · voice_anchor: transisi ruang 3 detik di gap sebelum L014; establishing berlanjut di bawah L014

> VISUAL asli: Transisi masuk: pindah waktu, ruang 3 detik — flashback ke masa Dontol masih sekolah dasar, gambar ruang rapat memudar ke halaman rumah di kampung pada sore hari, karung-karung padi berjejer di tanah, Dontol kecil berdiri di depan karung, Pak Darma berdiri di samping karung terakhir, Bu Lastri duduk di bangku teras, di samping bangku itu ada meja kecil teras dengan buku tulis kecil sampul cokelat dan pensil pendek tergeletak di atasnya, anak-anak kampung menonton dari balik pagar sebagai extra kelompok.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A037 | V007 | Gambar ruang rapat → memudar (transisi pindah waktu) → halaman rumah kampung sore hari, masa SD Dontol | ruang rapat Beat 1 | fade ruang rapat -> halaman rumah kampung sore hari terungkap | none | halaman rumah kampung sore hari | satu-satunya cut/fade pindah waktu Beat 2 | transisi ruang 3 detik di gap sebelum L014; establishing berlanjut di bawah L014 | 2963/3061/3160 | - |
| A038 | V007 | Karung-karung padi → berjejer (state awal) → tanah halaman rumah | halaman kosong | karung padi berjejer di tanah terlihat | kontak karung-tanah | jejeran karung padi di tanah | dihitung Dontol kecil V009; karung terakhir ditepuk V008 | transisi ruang 3 detik di gap sebelum L014; establishing berlanjut di bawah L014 | 3160/3193/3226 | est |
| A039 | V007 | Dontol kecil → berdiri (state awal) → di depan karung-karung padi | di halaman | berdiri di depan jejeran karung menghadap karung/Pak Darma | kontak kaki-tanah | berdiri di depan karung | posisi awal hitung V009 | transisi ruang 3 detik di gap sebelum L014; establishing berlanjut di bawah L014 | 3160/3193/3226 | est |
| A040 | V007 | Pak Darma → berdiri (state awal) → di samping karung terakhir | di halaman | berdiri di samping karung paling ujung/terakhir | kontak kaki-tanah | berdiri di samping karung terakhir | menepuk karung itu V008 | transisi ruang 3 detik di gap sebelum L014; establishing berlanjut di bawah L014 | 3160/3193/3226 | est |
| A041 | V007 | Bu Lastri → duduk (state awal) → bangku teras | di teras | duduk di bangku teras | kontak duduk: badan-bangku teras | duduk di bangku teras | berdiri di V010 | transisi ruang 3 detik di gap sebelum L014; establishing berlanjut di bawah L014 | 3160/3193/3226 | est |
| A042 | V007 | Meja kecil teras + buku kecil cokelat + pensil pendek → tergeletak (state awal) → meja kecil teras di samping bangku Bu Lastri | buku+pencil di atas meja kecil | buku tulis kecil sampul cokelat dan pensil pendek tergeletak di atas meja kecil, terlihat | kontak buku-meja kecil; pensil-meja kecil | buku+pencil di atas meja kecil teras | diambil Pak Darma V011; tidak muncul tiba-tiba di tangan | transisi ruang 3 detik di gap sebelum L014; establishing berlanjut di bawah L014 | 3160/3193/3226 | est |
| A043 | V007 | Anak-anak kampung (extra kelompok) → menonton (state awal) → dari balik pagar | di balik pagar | menonton dari balik pagar sebagai kelompok | kontak kaki-tanah di balik pagar | di balik pagar menonton | seruan L018, tertawa V010, bubar V012 | transisi ruang 3 detik di gap sebelum L014; establishing berlanjut di bawah L014 | 3160/3193/3226 | est |

- **L014** (NARASI, segmen timing idx 13, 101.76–107.53 dtk, frame 3053–3226) anchor visual: V007 flashback establishing — "Aku memang dari dulu begitu. Bukan baru di kantor ini saja orang gemas menunggu aku bicara."

#### V008 (B02) frame 3226–3425 · voice_anchor: visual-only; L015 perkenalan Pak Darma di atasnya

> VISUAL asli: Pak Darma menepuk karung padi paling ujung, Dontol kecil menoleh ke bapaknya.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A044 | V008 | Pak Darma → menepuk → karung padi paling ujung | berdiri di samping karung terakhir | angkat tangan -> tepuk karung paling ujung -> tangan lepas | kontak telapak tangan-permukaan karung terakhir | tangan lepas dari karung, tetap berdiri di sampingnya | karung yang sama dengan state V007 | visual-only; L015 perkenalan Pak Darma di atasnya | 3226/3276/3326 | - |
| A045 | V008 | Dontol kecil → menoleh → Pak Darma (bapaknya) | berdiri di depan karung, menghadap karung | putar kepala ke arah Pak Darma | none | menoleh ke Pak Darma | sesudah tepukan, sebelum perintah L016 | visual-only; L015 perkenalan Pak Darma di atasnya | 3326/3375/3425 | - |

- **L015** (NARASI, segmen timing idx 14, 107.98–114.18 dtk, frame 3239–3425) anchor visual: V008 berlanjut/hold (tanpa aksi baru) — "Bapakku namanya Pak Darma. Dulu beliau yang mengurus padi keluarga kami sebelum dijual ke pembeli."

- **L016** (DIALOG Pak Darma, segmen timing idx 15, 114.73–120.87 dtk, frame 3442–3626) anchor visual: V008 berlanjut/hold (tanpa aksi baru) — "Dontol, hitung karungnya sekali lagi. Yang ini mau dibawa pembeli sore nanti."

#### V009 (B02) frame 3626–3893 · voice_anchor: L017 narasi menghitung; selesai sebelum seruan L018

> VISUAL asli: Dontol kecil berjalan pelan menyusuri jejeran karung, menunjuk satu-satu dengan jarinya, berhenti di tengah, menggeleng kecil, lalu kembali ke karung pertama dan mulai lagi dari awal. Pak Darma menunggu tanpa menyela.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A046 | V009 | Dontol kecil → berjalan pelan menyusuri → jejeran karung padi | berdiri di depan karung pertama, menoleh ke Pak Darma | berjalan pelan sejajar jejeran karung dari karung pertama ke arah tengah/akhir | kontak kaki-tanah bergantian sepanjang jalan | bergerak menyusuri jejeran karung | WAJIB jalan terlihat menyusuri, bukan geser/teleport | L017 narasi menghitung; selesai sebelum seruan L018 | 3626/3667/3708 | walk |
| A047 | V009 | Dontol kecil → menunjuk satu-satu → tiap karung dengan jarinya | berjalan menyusuri karung | sambil berjalan: tunjuk karung 1 -> karung berikutnya -> satu-satu berurutan | none (jari menunjuk tiap karung; tanpa kontak wajib) | jari tertuju bergantian ke tiap karung yang dilewati | hitungan urut, tidak melompat karung | L017 narasi menghitung; selesai sebelum seruan L018 | 3626/3667/3708 | walk |
| A048 | V009 | Dontol kecil → berhenti → di tengah jejeran karung | berjalan+menunjuk sampai tengah | langkah berhenti di tengah; jari turun | kontak kedua kaki-tanah (berhenti) | berhenti di tengah jejeran | titik berhenti tengah wajib terlihat | L017 narasi menghitung; selesai sebelum seruan L018 | 3708/3728/3749 | - |
| A049 | V009 | Dontol kecil → menggeleng kecil → none | berhenti di tengah | geleng kepala kecil | none | selesai menggeleng, masih di tengah | sebelum kembali | L017 narasi menghitung; selesai sebelum seruan L018 | 3749/3759/3770 | - |
| A050 | V009 | Dontol kecil → kembali berjalan → karung pertama | berhenti di tengah jejeran | berbalik -> berjalan kembali menyusuri jejeran ke karung pertama | kontak kaki-tanah bergantian sepanjang jalan balik | tiba lagi di karung pertama | WAJIB jalan balik terlihat; arah berlawanan dari jalan pergi | L017 narasi menghitung; selesai sebelum seruan L018 | 3770/3800/3831 | - |
| A051 | V009 | Dontol kecil → mulai lagi menghitung dari awal → jejeran karung dari karung pertama | di karung pertama | tunjuk karung pertama lagi -> mulai hitung ulang menyusuri | none (jari menunjuk karung pertama) | hitungan ulang dimulai dari awal | hitungan ulang ini yang selesai di V011 | L017 narasi menghitung; selesai sebelum seruan L018 | 3831/3862/3893 | - |
| A052 | V009 | Pak Darma → menunggu tanpa menyela → Dontol kecil | berdiri di samping karung terakhir | tetap berdiri menunggu, tidak menyela, selama hitungan V009 | kontak kaki-tanah | tetap di samping karung terakhir | simultan dengan seluruh V009; posisi tidak berubah | L017 narasi menghitung; selesai sebelum seruan L018 | 3626/3759/3893 | wait |

- **L017** (NARASI, segmen timing idx 16, 121.42–129.22 dtk, frame 3643–3877) anchor visual: V009 berlanjut/hold (tanpa aksi baru) — "Aku menghitung pelan-pelan sambil menunjuk satu-satu. Di tengah jalan aku berhenti, lalu mulai lagi dari awal."

- **L018** (DIALOG Anak-anak, segmen timing idx 17, 129.77–131.18 dtk, frame 3893–3935) anchor visual: V009 berlanjut/hold (tanpa aksi baru) — "Lama banget, sih!"

#### V010 (B02) frame 3935–4118 · voice_anchor: sesudah seruan L018; L019 perkenalan Bu Lastri di atasnya

> VISUAL asli: Anak-anak di balik pagar tertawa, Dontol kecil menunduk, Bu Lastri berdiri dari bangku teras dan menoleh ke arah pagar.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A053 | V010 | Anak-anak kampung (extra) → tertawa → Dontol kecil, dari balik pagar | menonton dari balik pagar | tertawa kelompok dari balik pagar | none | tertawa di balik pagar | sesudah L018, bukan sebelumnya | sesudah seruan L018; L019 perkenalan Bu Lastri di atasnya | 3935/3965/3996 | - |
| A054 | V010 | Dontol kecil → menunduk → none | menghitung ulang di jejeran karung | kepala menunduk | none | menunduk | reaksi tawa anak-anak | sesudah seruan L018; L019 perkenalan Bu Lastri di atasnya | 3996/4011/4027 | - |
| A055 | V010 | Bu Lastri → berdiri → dari bangku teras | duduk di bangku teras (V007) | bangkit berdiri dari bangku teras | kontak kaki-lantai teras; lepas kontak duduk | berdiri di teras di samping bangku | bangku yang sama V007 | sesudah seruan L018; L019 perkenalan Bu Lastri di atasnya | 4027/4057/4088 | - |
| A056 | V010 | Bu Lastri → menoleh → ke arah pagar (anak-anak) | berdiri di teras | putar kepala/badan ke arah pagar | none | menoleh ke pagar | sebelum membela L020 | sesudah seruan L018; L019 perkenalan Bu Lastri di atasnya | 4088/4103/4118 | - |

- **L019** (NARASI, segmen timing idx 18, 131.73–136.73 dtk, frame 3952–4102) anchor visual: V010 berlanjut/hold (tanpa aksi baru) — "Ibuku, Bu Lastri, yang biasanya paling cepat membela aku kalau sudah begitu."

- **L020** (DIALOG Bu Lastri, segmen timing idx 19, 137.28–142.10 dtk, frame 4118–4263) anchor visual: V010 berlanjut/hold (tanpa aksi baru) — "Biarin dia hitung. Salah hitung lebih repot daripada lama sedikit."

#### V011 (B02) frame 4263–4512 · voice_anchor: L021 narasi hasil hitungan; penyerahan buku selesai sebelum L022

> VISUAL asli: Dontol kecil menyelesaikan hitungannya di karung terakhir, menoleh ke Pak Darma dan mengangguk. Pak Darma mengangguk balik, berjalan ke meja kecil teras di samping bangku Bu Lastri, mengambil buku tulis kecil sampul cokelat beserta pensil pendek yang tergeletak di atas meja itu, kembali ke Dontol kecil, lalu menyerahkan buku itu dengan pensil pendek terjepit di atas sampulnya, Dontol menerimanya dengan dua tangan.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A057 | V011 | Dontol kecil → menyelesaikan hitungan → karung terakhir | hitungan ulang berjalan dari karung pertama (V009), sempat menunduk V010 | lanjutkan hitung/tunjuk sampai karung terakhir -> berhenti di karung terakhir | none (jari menunjuk karung terakhir) | hitungan selesai di karung terakhir | melanjutkan hitungan ulang V009, bukan hitungan baru dari nol tanpa jalan | L021 narasi hasil hitungan; penyerahan buku selesai sebelum L022 | 4263/4285/4307 | - |
| A058 | V011 | Dontol kecil → menoleh dan mengangguk → Pak Darma | di karung terakhir | menoleh ke Pak Darma -> angguk | none | menatap Pak Darma, selesai mengangguk | sebelum angguk balik | L021 narasi hasil hitungan; penyerahan buku selesai sebelum L022 | 4307/4314/4322 | - |
| A059 | V011 | Pak Darma → mengangguk balik → Dontol kecil | berdiri di samping karung terakhir | angguk membalas Dontol kecil | none | selesai mengangguk balik | sesudah angguk Dontol | L021 narasi hasil hitungan; penyerahan buku selesai sebelum L022 | 4322/4329/4336 | - |
| A060 | V011 | Pak Darma → berjalan → meja kecil teras di samping bangku Bu Lastri | di samping karung terakhir di halaman | berjalan dari karung terakhir ke meja kecil teras | kontak kaki-tanah/lantai bergantian sepanjang jalan | tiba di meja kecil teras | WAJIB jalan terlihat halaman->teras | L021 narasi hasil hitungan; penyerahan buku selesai sebelum L022 | 4336/4358/4380 | - |
| A061 | V011 | Pak Darma → mengambil → buku tulis kecil sampul cokelat beserta pensil pendek di atas meja kecil | buku+pencil tergeletak di meja kecil (V007); Pak Darma tiba di meja | reach -> grasp buku+pencil dari permukaan meja -> lift keduanya | kontak jari-buku dan jari-pensil di atas meja kecil | buku+pencil di tangan Pak Darma | benda yang sama dari state V007 | L021 narasi hasil hitungan; penyerahan buku selesai sebelum L022 | 4380/4394/4409 | - |
| A062 | V011 | Pak Darma → kembali berjalan → Dontol kecil di karung terakhir | di meja kecil teras memegang buku+pencil | berjalan kembali dari teras ke Dontol kecil sambil membawa buku+pencil | kontak kaki-tanah bergantian; kontak jari-buku/pensil dipertahankan | tiba di depan Dontol kecil membawa buku+pencil | WAJIB jalan balik terlihat; buku tidak teleport ke Dontol | L021 narasi hasil hitungan; penyerahan buku selesai sebelum L022 | 4409/4431/4453 | - |
| A063 | V011 | Pak Darma → menyerahkan → buku itu dengan pensil pendek terjepit di atas sampulnya ke Dontol kecil | memegang buku+pencil di depan Dontol kecil | ulurkan buku dengan pensil terjepit di atas sampul -> Dontol menerima -> Pak Darma melepas | kontak tangan Pak Darma-buku, lalu tangan Dontol-buku/pensil; pensil terjepit di atas sampul | buku+pencil berpindah ke Dontol kecil | pensil di atas sampul, bukan di tangan terpisah | L021 narasi hasil hitungan; penyerahan buku selesai sebelum L022 | 4453/4467/4482 | - |
| A064 | V011 | Dontol kecil → menerima dengan dua tangan → buku + pensil pendek dari Pak Darma | berdiri di karung terakhir, tangan bebas | kedua tangan naik -> grasp buku dari bawah/samping -> pegang dua tangan | kontak kedua telapak/jari-buku (pensil terjepit di sampul) | memegang buku+pencil dengan dua tangan | penerimaan dua tangan wajib terlihat | L021 narasi hasil hitungan; penyerahan buku selesai sebelum L022 | 4482/4497/4512 | - |

- **L021** (NARASI, segmen timing idx 20, 142.65–149.84 dtk, frame 4280–4495) anchor visual: V011 berlanjut/hold (tanpa aksi baru) — "Hasil hitunganku sama dengan hitungan Bapak. Tidak ada yang istimewa, cuma aku tidak mau menyebut angka sebelum yakin."

- **L022** (DIALOG Pak Darma, segmen timing idx 21, 150.39–156.13 dtk, frame 4512–4684) anchor visual: V011 berlanjut/hold (tanpa aksi baru) — "Kalau kepala lagi penuh, tulis dulu di sini. Nanti mulutmu menyusul."

#### V012 (B02) frame 4684–4967 · voice_anchor: L023 narasi kebiasaan buku; aksi menulis di bawahnya

> VISUAL asli: Dontol kecil membuka buku tulis kecil itu, mengambil pensil pendek yang tadi diserahkan Pak Darma bersama buku itu, lalu menulis dengan pensil pendek tersebut, Bu Lastri tersenyum dari teras, anak-anak di pagar bubar berjalan pergi.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A065 | V012 | Dontol kecil → membuka → buku tulis kecil itu | memegang buku dua tangan, pensil terjepit di sampul | buka sampul buku -> halaman terbuka | kontak jari-sampul/halaman buku | buku kecil terbuka di tangan Dontol kecil | buku yang sama dari V011 | L023 narasi kebiasaan buku; aksi menulis di bawahnya | 4684/4731/4778 | - |
| A066 | V012 | Dontol kecil → mengambil → pensil pendek yang diserahkan bersama buku | pensil terjepit di atas sampul buku terbuka | ambil pensil dari atas sampul -> grasp pensil untuk menulis | kontak jari-pensil pendek | pensil di tangan menulis Dontol kecil, buku tetap dipegang | pensil yang sama dari V007/V011 | L023 narasi kebiasaan buku; aksi menulis di bawahnya | 4778/4802/4826 | - |
| A067 | V012 | Dontol kecil → menulis → di buku kecil dengan pensil pendek tersebut | buku terbuka, pensil di tangan | ujung pensil ke halaman -> gerakan menulis | kontak ujung pensil-halaman buku | sedang/selesai menulis di buku pertamanya | menulis terlihat, bukan sekadar memegang buku | L023 narasi kebiasaan buku; aksi menulis di bawahnya | 4826/4896/4967 | sim |
| A068 | V012 | Bu Lastri → tersenyum → Dontol kecil, dari teras | berdiri di teras menoleh pagar (V010) | senyum dari teras ke arah Dontol kecil | none | tersenyum dari teras | simultan menulis | L023 narasi kebiasaan buku; aksi menulis di bawahnya | 4826/4896/4967 | sim |
| A069 | V012 | Anak-anak kampung (extra) → bubar berjalan pergi → dari balik pagar | di balik pagar tertawa (V010) | berbalik -> berjalan pergi bubar dari pagar | kontak kaki-tanah sepanjang jalan pergi | pergi/bubar dari pagar | WAJIB jalan pergi terlihat; tidak hilang mendadak | L023 narasi kebiasaan buku; aksi menulis di bawahnya | 4826/4896/4967 | sim |

- **L023** (NARASI, segmen timing idx 22, 156.68–165.57 dtk, frame 4700–4967) anchor visual: V012 berlanjut/hold (tanpa aksi baru) — "Buku kecil itu sudah ganti berkali-kali sejak hari itu. Kebiasaannya yang tidak ganti. Aku menulis dulu, baru berani bicara."

#### V013 (B02) frame 4967–5012 · voice_anchor: transisi ruang 2 detik tertulis, tetapi gap VO gabungan hanya 5 detik untuk V013+V014 (Blocker B-02)

> VISUAL asli: Transisi masuk: pindah waktu, ruang 2 detik — kembali ke masa kini, halaman rumah kampung memudar, Dontol dewasa terlihat mengendarai motor meninggalkan kota pada sore hari.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A070 | V013 | Gambar halaman kampung masa kecil → memudar (transisi pindah waktu) → masa kini | halaman kampung flashback | fade halaman kampung -> masa kini terungkap | none | masa kini | jangan makan seluruh gap; V014 butuh ruang motor | transisi ruang 2 detik tertulis, tetapi gap VO gabungan hanya 5 detik untuk V013+V014 (Blocker B-02) | 4967/4976/4985 | - |
| A071 | V013 | Dontol dewasa → mengendarai motor meninggalkan kota → jalan keluar kota, sore hari | masa kini terungkap | Dontol dewasa terlihat mengendarai motor meninggalkan kota sore hari | kontak tangan-setang motor; badan-jok motor; roda-jalan | motor bergerak meninggalkan kota | motor+helm yang sama lanjut V014; helm terpasang saat berkendara | transisi ruang 2 detik tertulis, tetapi gap VO gabungan hanya 5 detik untuk V013+V014 (Blocker B-02) | 4985/4998/5012 | - |

### B03 — BEAT 3 — Rumah orang tua di kampung, Senin malam


#### V014 (B03) frame 5012–5384 · voice_anchor: gap transisi 5 detik + L024 narasi pulang kampung; duduk di meja makan sebelum V015

> VISUAL asli: Transisi masuk: pindah tempat dan pindah waktu, ruang 5 detik — Dontol mengendarai motor di jalan antar-kecamatan sampai berhenti di depan rumah orang tuanya di kampung, ia turun, melepas helm, lalu masuk dan duduk di meja makan. Di meja sudah ada Pak Darma, Bu Lastri, dan Dimas, di depan Pak Darma, Bu Lastri, Dimas, dan kursi yang diduduki Dontol masing-masing ada piring makan dengan sendok tergeletak di samping piring itu, nasi dan lauk ada di tengah meja, dan di samping piring Dimas tergeletak buku tulis besar catatan agen yang baru ia bawa pulang dari agen.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A072 | V014 | Dontol → mengendarai motor → jalan antar-kecamatan menuju rumah orang tua di kampung | mengendarai motor meninggalkan kota (V013) | motor berjalan di jalan antar-kecamatan menuju kampung | kontak tangan-setang; roda-jalan | mendekati rumah orang tua | perjalanan terlihat bergerak, bukan cut langsung di rumah | gap transisi 5 detik + L024 narasi pulang kampung; duduk di meja makan sebelum V015 | 5012/5061/5111 | - |
| A073 | V014 | Dontol → berhenti → di depan rumah orang tuanya di kampung | motor bergerak di jalan | motor melambat -> berhenti di depan rumah orang tua | kontak roda-tanah berhenti; kaki menopang | motor berhenti di depan rumah | titik berhenti depan rumah wajib | gap transisi 5 detik + L024 narasi pulang kampung; duduk di meja makan sebelum V015 | 5111/5136/5161 | - |
| A074 | V014 | Dontol → turun → dari motor | duduk di motor berhenti | turun dari jok -> berdiri di samping motor | kontak kaki-tanah; lepas kontak jok | berdiri di samping motor di depan rumah | sebelum lepas helm | gap transisi 5 detik + L024 narasi pulang kampung; duduk di meja makan sebelum V015 | 5161/5185/5210 | - |
| A075 | V014 | Dontol → melepas helm → helmnya | berdiri di samping motor, helm terpasang | kedua tangan ke helm -> lepas helm dari kepala | kontak tangan-helm | helm terlepas di tangan Dontol | helm tidak hilang; dibawa/diletakkan tidak tertulis -> pertahankan di tangan sampai masuk, jangan inventarisasi baru | gap transisi 5 detik + L024 narasi pulang kampung; duduk di meja makan sebelum V015 | 5210/5235/5260 | - |
| A076 | V014 | Dontol → masuk berjalan → ke dalam rumah orang tua menuju meja makan | berdiri di depan rumah memegang helm | berjalan masuk rumah -> menuju meja makan | kontak kaki-lantai sepanjang jalan masuk | tiba di kursi meja makan | WAJIB jalan masuk terlihat | gap transisi 5 detik + L024 narasi pulang kampung; duduk di meja makan sebelum V015 | 5260/5297/5334 | - |
| A077 | V014 | Dontol → duduk → kursi meja makan (kursinya) | berdiri di samping kursi meja makan | duduk di kursi yang di depannya ada piring+sendok | kontak duduk: badan-kursi meja makan | duduk di meja makan | posisi makan V015 | gap transisi 5 detik + L024 narasi pulang kampung; duduk di meja makan sebelum V015 | 5334/5346/5359 | - |
| A078 | V014 | Pak Darma, Bu Lastri, Dimas → sudah duduk (state awal) → meja makan rumah orang tua | di meja makan | sudah ada/duduk di meja saat Dontol masuk | kontak duduk: badan-kursi masing-masing | duduk di meja makan | Dimas pertama tampil di sini; perkenalan terucap L025 | gap transisi 5 detik + L024 narasi pulang kampung; duduk di meja makan sebelum V015 | 5359/5371/5384 | est |
| A079 | V014 | Piring+sendok x4, nasi+lauk, buku catatan agen Dimas → tergeletak (state awal) → meja makan: piring di depan Pak Darma/Bu Lastri/Dimas/kursi Dontol, sendok di samping tiap piring, nasi+lauk di tengah, buku besar catatan agen di samping piring Dimas | di atas meja makan | semua terlihat pada establishing: 4 piring, sendok di samping tiap piring, nasi+lauk tengah meja, buku catatan agen di samping piring Dimas | kontak piring/sendok/buku-permukaan meja | state awal meja makan lengkap | sendok diambil V015; buku diambil Dimas V018; tidak ada yang teleport | gap transisi 5 detik + L024 narasi pulang kampung; duduk di meja makan sebelum V015 | 5359/5371/5384 | est |

- **L024** (NARASI, segmen timing idx 23, 170.57–179.46 dtk, frame 5117–5384) anchor visual: V014 perjalanan motor -> duduk meja makan — "Senin sore aku pulang ke kampung. Di jalan, kalimat Raka muter terus di kepalaku, padahal aku sudah hafal bunyinya."

#### V015 (B03) frame 5384–6069 · voice_anchor: L025-L026 narasi perkenalan Dimas/anak pertama di atas makan; selesai sebelum dialog L027

> VISUAL asli: Dontol mengambil sendok yang tergeletak di samping piringnya dan mulai makan, Pak Darma dan Bu Lastri juga makan dari piring masing-masing dengan sendok masing-masing, Dimas mencondongkan badan ke arah Dontol, Pak Darma dan Bu Lastri ikut menoleh menunggu jawaban.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A080 | V015 | Dontol → mengambil sendok → sendok yang tergeletak di samping piringnya | duduk di meja; sendok di samping piringnya (V014) | reach -> grasp sendok di samping piring -> lift | kontak jari-sendok Dontol di samping piring | sendok di tangan Dontol | sendoknya sendiri, bukan sendok orang lain | L025-L026 narasi perkenalan Dimas/anak pertama di atas makan; selesai sebelum dialog L027 | 5384/5469/5555 | - |
| A081 | V015 | Dontol → mulai makan → dari piringnya dengan sendok itu | sendok tergenggam | sendok ke piring -> ambil makanan -> ke mulut, berulang | kontak sendok-makanan di piring; sendok-mulut | sedang makan | makan berlanjut sebagai hold L025-L026 | L025-L026 narasi perkenalan Dimas/anak pertama di atas makan; selesai sebelum dialog L027 | 5555/5683/5812 | eat |
| A082 | V015 | Pak Darma → makan → dari piringnya dengan sendoknya | duduk di meja; sendok di samping piringnya | ambil sendoknya -> makan dari piringnya berulang | kontak jari-sendok Pak Darma; sendok-piring/mulut | sedang makan | simultan makan keluarga | L025-L026 narasi perkenalan Dimas/anak pertama di atas makan; selesai sebelum dialog L027 | 5555/5683/5812 | eat |
| A083 | V015 | Bu Lastri → makan → dari piringnya dengan sendoknya | duduk di meja; sendok di samping piringnya | ambil sendoknya -> makan dari piringnya berulang | kontak jari-sendok Bu Lastri; sendok-piring/mulut | sedang makan | sendok ini yang diletakkan V016 | L025-L026 narasi perkenalan Dimas/anak pertama di atas makan; selesai sebelum dialog L027 | 5555/5683/5812 | eat |
| A084 | V015 | Dimas → mencondongkan badan → ke arah Dontol | duduk di meja di samping buku catatan agen | condongkan badan ke arah Dontol menunggu jawaban | none | badan condong ke Dontol | sebelum bertanya L027 | L025-L026 narasi perkenalan Dimas/anak pertama di atas makan; selesai sebelum dialog L027 | 5812/5897/5983 | - |
| A085 | V015 | Pak Darma dan Bu Lastri → ikut menoleh menunggu jawaban → Dontol | makan dari piring masing-masing | berhenti sejenak menoleh ke Dontol menunggu | none | menoleh ke Dontol menunggu | simultan condong Dimas | L025-L026 narasi perkenalan Dimas/anak pertama di atas makan; selesai sebelum dialog L027 | 5983/6026/6069 | sim2 |

- **L025** (NARASI, segmen timing idx 24, 179.91–190.02 dtk, frame 5397–5701) anchor visual: V015 berlanjut/hold (tanpa aksi baru) — "Dimas itu adikku yang jaga agen pengiriman di kampung. Aku anak pertama dari empat bersaudara, dan Dimas yang paling sering meneleponku kalau ada urusan kampung."

- **L026** (NARASI, segmen timing idx 25, 190.47–201.75 dtk, frame 5714–6052) anchor visual: V015 berlanjut/hold (tanpa aksi baru) — "Sebagai anak pertama, aku yang biasanya disuruh jadi contoh buat adik-adikku. Masalahnya, contoh yang dicap paling bodoh di kantor itu rasanya tidak meyakinkan buat siapa-siapa."

- **L027** (DIALOG Dimas, segmen timing idx 26, 202.30–206.25 dtk, frame 6069–6188) anchor visual: V015 berlanjut/hold (tanpa aksi baru) — "Tadi di telepon Abang bilang kantor mau nutup agen. Beneran, Bang?"

- **L028** (DIALOG Dontol, segmen timing idx 27, 206.80–211.95 dtk, frame 6204–6358) anchor visual: V015 berlanjut/hold (tanpa aksi baru) — "Belum diputuskan. Raka usul ditutup, Bu Sari minta data lain sebelum Jumat."

- **L029** (DIALOG Dimas, segmen timing idx 28, 212.50–217.46 dtk, frame 6375–6524) anchor visual: V015 berlanjut/hold (tanpa aksi baru) — "Kalau tutup, warga sini kirim paket harus ke kecamatan sebelah. Jauh, Bang."

#### V016 (B03) frame 6524–6600 · voice_anchor: visual-only sebelum dialog Bu Lastri L030

> VISUAL asli: Bu Lastri meletakkan sendok yang tadi di tangannya ke samping piringnya, menatap Dontol dengan khawatir, Dimas menunduk ke buku catatan agen yang tergeletak di samping piringnya.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A086 | V016 | Bu Lastri → meletakkan sendok → sendok yang tadi di tangannya ke samping piringnya | sendok di tangan Bu Lastri (V015 makan) | turunkan sendok -> letakkan di samping piringnya -> lepas | kontak sendok-permukaan meja di samping piring Bu Lastri | sendok Bu Lastri tergeletak di samping piringnya, tangan bebas | sendok yang sama dari V015 | visual-only sebelum dialog Bu Lastri L030 | 6524/6549/6575 | - |
| A087 | V016 | Bu Lastri → menatap khawatir → Dontol | meletakkan sendok | tatapan khawatir ke Dontol | none | menatap Dontol khawatir | ekspresi selaras dialog L030 | visual-only sebelum dialog Bu Lastri L030 | 6575/6587/6600 | sim |
| A088 | V016 | Dimas → menunduk → buku catatan agen yang tergeletak di samping piringnya | badan condong ke Dontol (V015) | tundukkan kepala, pandangan ke buku catatan agen di samping piringnya | none | menunduk ke buku catatan agen | buku masih tergeletak; diambil V018 | visual-only sebelum dialog Bu Lastri L030 | 6575/6587/6600 | sim |

- **L030** (DIALOG Bu Lastri, segmen timing idx 29, 218.01–224.55 dtk, frame 6540–6736) anchor visual: V029 (tatap ponsel) -> V030 mulai di L049 — "Kamu jangan asal membela cuma karena itu adikmu. Nanti orang kantor makin tidak percaya sama kamu."

- **L031** (DIALOG Dontol, segmen timing idx 30, 225.10–229.85 dtk, frame 6753–6896) anchor visual: V016 berlanjut/hold (tanpa aksi baru) — "Itu yang aku pikirkan dari tadi, Bu. Aku takut kedengaran membela keluarga."

#### V017 (B03) frame 6896–7117 · voice_anchor: dialog Pak Darma L032 di atas aksi ini

> VISUAL asli: Pak Darma menyandarkan punggungnya, bicara tenang sambil menatap Dontol, Bu Lastri dan Dimas mendengarkan.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A089 | V017 | Pak Darma → menyandarkan punggung → sandaran kursinya | duduk makan/menoleh di meja | sandarkan punggung ke kursi, postur tenang | kontak punggung-sandaran kursi | punggung bersandar | sebelum/selama bicara L032 | dialog Pak Darma L032 di atas aksi ini | 6896/6932/6969 | - |
| A090 | V017 | Pak Darma → bicara tenang sambil menatap → Dontol | punggung bersandar | tatap Dontol, bicara tenang (mulut sinkron L032) | none | menatap Dontol | voice anchor L032 | dialog Pak Darma L032 di atas aksi ini | 6969/7043/7117 | sim |
| A091 | V017 | Bu Lastri dan Dimas → mendengarkan → Pak Darma | Bu Lastri menatap Dontol; Dimas menunduk ke buku | perhatian ke Pak Darma mendengarkan | none | mendengarkan Pak Darma | simultan L032; tanpa dialog tumpang | dialog Pak Darma L032 di atas aksi ini | 6969/7043/7117 | sim |

- **L032** (DIALOG Pak Darma, segmen timing idx 31, 230.40–237.23 dtk, frame 6912–7117) anchor visual: V017 berlanjut/hold (tanpa aksi baru) — "Kalau memang datanya salah, tunjukkan salahnya di mana. Kalau datanya benar, ya sudah, terima."

- **L033** (NARASI, segmen timing idx 32, 237.78–245.63 dtk, frame 7133–7369) anchor visual: V017 berlanjut/hold (tanpa aksi baru) — "Bapak ngomongnya gampang. Aku yang nanti harus berdiri di depan orang-orang yang sudah menganggap aku paling bodoh di ruangan itu."

#### V018 (B03) frame 7369–7445 · voice_anchor: visual-only sebelum dialog Dimas L034

> VISUAL asli: Dimas mengambil buku catatan agen yang tergeletak di samping piringnya, membuka buku itu di meja di depannya dan membalik halaman-halamannya, Dontol berhenti makan dengan sendoknya berhenti di atas piringnya dan menoleh ke buku itu.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A092 | V018 | Dimas → mengambil → buku catatan agen yang tergeletak di samping piringnya | buku besar tergeletak di samping piring Dimas (V014/V016) | reach -> grasp buku catatan agen -> lift dari meja | kontak jari-buku catatan agen di samping piring Dimas | buku catatan agen di tangan Dimas | buku yang sama dari state V014 | visual-only sebelum dialog Dimas L034 | 7369/7377/7386 | - |
| A093 | V018 | Dimas → membuka → buku catatan agen di meja di depannya | buku di tangan Dimas | letakkan buku di meja depannya -> buka sampul/halaman | kontak buku-meja; jari-halaman buku | buku terbuka di meja depan Dimas | di meja, bukan di pangkuan | visual-only sebelum dialog Dimas L034 | 7386/7394/7403 | - |
| A094 | V018 | Dimas → membalik halaman-halaman → buku catatan agen terbuka | buku terbuka di depan Dimas | balik halaman satu-satu | kontak jari-tepi halaman; halaman jatuh ke sisi lain | halaman berganti | membalik terlihat, bukan lompat halaman tanpa gerak | visual-only sebelum dialog Dimas L034 | 7403/7415/7428 | - |
| A095 | V018 | Dontol → berhenti makan, sendok berhenti → di atas piringnya | makan dengan sendoknya (V015) | gerakan makan berhenti; sendok berhenti melayang di atas piring | none (sendok melayang di atas piring, tetap tergenggam) | sendok berhenti di atas piring Dontol | sendok belum diletakkan; itu V019 | visual-only sebelum dialog Dimas L034 | 7428/7436/7445 | sim |
| A096 | V018 | Dontol → menoleh → buku catatan agen Dimas | sendok berhenti di atas piring | putar kepala ke buku Dimas | none | menoleh ke buku catatan agen | simultan berhenti makan | visual-only sebelum dialog Dimas L034 | 7428/7436/7445 | sim |

- **L034** (DIALOG Dimas, segmen timing idx 33, 246.18–253.72 dtk, frame 7385–7612) anchor visual: V018 berlanjut/hold (tanpa aksi baru) — "Padahal sejak pindah ke sebelah balai desa sebulan lalu, antrean sore makin panjang. Kode agennya juga ganti waktu itu, Bang."

#### V019 (B03) frame 7612–7700 · voice_anchor: dialog Dontol L035 di akhir aksi menulis/menatap Dimas

> VISUAL asli: Dontol meletakkan sendoknya di samping piringnya, mengeluarkan buku tulis kecil sampul cokelat dan pulpennya dari saku kemejanya, membuka buku itu di meja dan menulis dengan pulpen itu sambil menatap Dimas.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A097 | V019 | Dontol → meletakkan sendok → sendoknya di samping piringnya | sendok berhenti di atas piring (V018) | turunkan sendok -> letakkan di samping piringnya -> lepas | kontak sendok-meja di samping piring Dontol | sendok Dontol tergeletak di samping piringnya | sendok yang sama V015/V018 | dialog Dontol L035 di akhir aksi menulis/menatap Dimas | 7612/7623/7634 | - |
| A098 | V019 | Dontol → mengeluarkan → buku tulis kecil sampul cokelat dan pulpennya dari saku kemejanya | buku+pulpen di saku kemeja sejak V006; tangan bebas sesudah letakkan sendok | tangan ke saku kemeja -> keluarkan buku kecil + pulpen | kontak tangan-buku/pulpen di mulut saku kemeja | buku kecil + pulpen di tangan Dontol | state saku V006 diteruskan; tidak muncul dari meja | dialog Dontol L035 di akhir aksi menulis/menatap Dimas | 7634/7645/7656 | - |
| A099 | V019 | Dontol → membuka → buku kecil itu di meja | buku+pulpen di tangan | letakkan buku di meja -> buka halaman | kontak buku-meja makan; jari-halaman | buku kecil terbuka di meja | sebelum menulis | dialog Dontol L035 di akhir aksi menulis/menatap Dimas | 7656/7661/7667 | - |
| A100 | V019 | Dontol → menulis sambil menatap → buku kecil dengan pulpen itu; pandangan ke Dimas | buku terbuka di meja, pulpen di tangan | tulis di buku kecil sambil menatap Dimas (bergantian tulis/tatap) | kontak ujung pulpen-halaman buku kecil | sedang menulis, menatap Dimas | menulis terlihat sebelum bertanya L035 | dialog Dontol L035 di akhir aksi menulis/menatap Dimas | 7667/7683/7700 | - |

- **L035** (DIALOG Dontol, segmen timing idx 34, 254.27–256.66 dtk, frame 7628–7700) anchor visual: V019 berlanjut/hold (tanpa aksi baru) — "Kode lamanya masih dipakai buat apa?"

#### V020 (B03) frame 7700–7866 · voice_anchor: teks buku terbaca bergantian SEBELUM Dimas menjawab L036 (Blocker B-04: ruang sempit)

> VISUAL asli: Dimas membalik buku catatan agen ke halaman-halaman depan, kamera mendekat sampai tulisan di halaman depan "Agen Sukamaju - AGN-SKM-01", tulisan di halaman belakang "Agen Sukamaju - AGN-SKM-02", dan catatan di atas halaman kode baru "Pindah ke sebelah balai desa, 3 November" terbaca bergantian, baru Dimas menjawab.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A101 | V020 | Dimas → membalik buku ke halaman-halaman depan → buku catatan agen terbuka di meja depannya | buku terbuka halaman belakang/tengah (V018) | balik halaman mundur ke halaman-halaman depan | kontak jari-tepi halaman | tiba di halaman depan buku | arah balik berlawanan V018 | teks buku terbaca bergantian SEBELUM Dimas menjawab L036 (Blocker B-04: ruang sempit) | 7700/7727/7755 | - |
| A102 | V020 | Kamera → mendekat, teks terbaca bergantian → halaman depan, halaman belakang, catatan pindah | framing meja makan/buku | glide mendekat -> terbaca bergantian: halaman depan "Agen Sukamaju - AGN-SKM-01", halaman belakang "Agen Sukamaju - AGN-SKM-02", catatan di atas halaman kode baru "Pindah ke sebelah balai desa, 3 November"; hold tiap teks terbaca | none | ketiga tulisan terbaca bergantian | teks persis naskah; urutan depan->belakang->catatan | teks buku terbaca bergantian SEBELUM Dimas menjawab L036 (Blocker B-04: ruang sempit) | 7755/7801/7848 | - |
| A103 | V020 | Dimas → baru menjawab (penanda urutan) → Dontol | teks buku sudah terbaca | Dimas menjawab L036 hanya sesudah teks terbaca | none | menjawab L036 | reaksi/jawaban tidak mendahului pemicu teks | teks buku terbaca bergantian SEBELUM Dimas menjawab L036 (Blocker B-04: ruang sempit) | 7848/7857/7866 | - |

- **L036** (DIALOG Dimas, segmen timing idx 35, 257.21–262.20 dtk, frame 7716–7866) anchor visual: V020 berlanjut/hold (tanpa aksi baru) — "Aku tidak tahu. Di buku tulisanku, kiriman sebelum pindah masih pakai kode lama."

#### V021 (B03) frame 7866–8150 · voice_anchor: L037 narasi malam itu di atas penutupan buku

> VISUAL asli: Dontol menatap tulisannya sendiri di buku kecil, lalu menutup buku itu dan memasukkannya ke saku kemejanya bersama pulpennya, Pak Darma dan Bu Lastri saling pandang, Dimas menutup buku catatan agennya pelan dan meletakkannya kembali di samping piringnya.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A104 | V021 | Dontol → menatap → tulisannya sendiri di buku kecil | buku kecil terbuka di meja (V019) | pandangan turun ke tulisan sendiri, tatap sesaat | none | menatap tulisannya | sebelum menutup | L037 narasi malam itu di atas penutupan buku | 7866/7901/7937 | - |
| A105 | V021 | Dontol → menutup → buku kecil itu | buku terbuka di meja, pulpen di tangan/dekat buku | tutup sampul buku kecil | kontak tangan-sampul buku | buku kecil tertutup | sebelum masuk saku | L037 narasi malam itu di atas penutupan buku | 7937/7954/7972 | - |
| A106 | V021 | Dontol → memasukkan → buku kecil ke saku kemejanya bersama pulpennya | buku tertutup + pulpen | angkat buku+pulpen -> masukkan ke saku kemeja -> lepas | kontak buku/pulpen-mulut saku kemeja | buku+pulpen kembali di saku kemeja | state saku dibawa ke Beat 4 (buku di tangan V022/V024: pengeluaran di luar adegan antar-beat, lihat ledger) | L037 narasi malam itu di atas penutupan buku | 7972/8007/8043 | - |
| A107 | V021 | Pak Darma dan Bu Lastri → saling pandang → satu sama lain | duduk di meja makan | bertukar pandang | none | saling pandang | simultan penutupan buku | L037 narasi malam itu di atas penutupan buku | 8043/8096/8150 | sim |
| A108 | V021 | Dimas → menutup pelan dan meletakkan kembali → buku catatan agennya di samping piringnya | buku terbuka di meja depan Dimas (V020) | tutup buku pelan -> geser/letakkan kembali di samping piringnya -> lepas | kontak tangan-sampul buku; buku-meja di samping piring Dimas | buku catatan agen tertutup di samping piring Dimas | kembali ke posisi state V014; dibawa kembali ke agen sebelum Beat 5 (antar-beat) | L037 narasi malam itu di atas penutupan buku | 8043/8096/8150 | sim |

- **L037** (NARASI, segmen timing idx 36, 262.75–271.66 dtk, frame 7882–8150) anchor visual: V021 berlanjut/hold (tanpa aksi baru) — "Malam itu aku belum berani berharap apa-apa. Tapi untuk pertama kalinya sejak rapat pagi, ada yang bisa kucek, bukan cuma kurasakan."

### B04 — BEAT 4 — Kantor pengiriman, meja Nadia, Selasa pagi


#### V022 (B04) frame 8150–8509 · voice_anchor: transisi ruang 4 detik gap sebelum L038 + L038 narasi Nadia; berhenti di meja Nadia sebelum L039

> VISUAL asli: Transisi masuk: pindah tempat dan pindah waktu, ruang 4 detik — pagi berikutnya Dontol berjalan masuk kantor membawa buku kecilnya, melewati meja-meja kerja, lalu berhenti di samping meja Nadia yang sedang membuka laptop, pulpen Nadia tergeletak di meja di samping laptopnya, Nadia menoleh ke Dontol.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A109 | V022 | Dontol → berjalan masuk kantor membawa buku kecilnya → pintu masuk kantor -> area meja kerja | pagi berikutnya, di pintu masuk kantor; buku kecil di tangan | berjalan masuk kantor sambil membawa/memegang buku kecil | kontak kaki-lantai sepanjang jalan; jari-buku kecil | masuk area meja kerja membawa buku | WAJIB jalan masuk terlihat; buku di tangan (dikeluarkan dari saku antar-beat) | transisi ruang 4 detik gap sebelum L038 + L038 narasi Nadia; berhenti di meja Nadia sebelum L039 | 8150/8204/8258 | - |
| A110 | V022 | Dontol → melewati berjalan → meja-meja kerja | di area meja kerja membawa buku | berjalan melewati meja-meja kerja menuju meja Nadia | kontak kaki-lantai bergantian | mendekati meja Nadia | WAJIB jalan melewati meja terlihat, bukan cut ke meja Nadia | transisi ruang 4 detik gap sebelum L038 + L038 narasi Nadia; berhenti di meja Nadia sebelum L039 | 8258/8311/8365 | - |
| A111 | V022 | Dontol → berhenti → di samping meja Nadia | berjalan melewati meja kerja | langkah berhenti di samping meja Nadia, tetap memegang buku kecil | kontak kedua kaki-lantai (berhenti); jari-buku | berdiri di samping meja Nadia | titik berhenti samping meja wajib | transisi ruang 4 detik gap sebelum L038 + L038 narasi Nadia; berhenti di meja Nadia sebelum L039 | 8365/8383/8401 | - |
| A112 | V022 | Nadia → sedang membuka laptop (state/aksi awal) → laptop di mejanya | duduk di mejanya, laptop di depan | membuka laptop di mejanya | kontak tangan-tutup layar laptop Nadia | laptop Nadia terbuka di mejanya | laptop yang sama dipakai V024, dibawa Beat 5, Beat 6 | transisi ruang 4 detik gap sebelum L038 + L038 narasi Nadia; berhenti di meja Nadia sebelum L039 | 8401/8437/8473 | est |
| A113 | V022 | Pulpen Nadia → tergeletak (state awal) → meja di samping laptopnya | di meja Nadia | tergeletak di samping laptop, terlihat | kontak pulpen-meja Nadia | tergeletak di samping laptop Nadia | diambil V025, diletakkan kembali V027 | transisi ruang 4 detik gap sebelum L038 + L038 narasi Nadia; berhenti di meja Nadia sebelum L039 | 8401/8437/8473 | est |
| A114 | V022 | Nadia → menoleh → Dontol yang berhenti di samping mejanya | membuka laptop | menoleh ke Dontol | none | menoleh ke Dontol | sebelum Dontol bicara L039 | transisi ruang 4 detik gap sebelum L038 + L038 narasi Nadia; berhenti di meja Nadia sebelum L039 | 8473/8491/8509 | - |

- **L038** (NARASI, segmen timing idx 37, 275.66–283.08 dtk, frame 8270–8492) anchor visual: V022 jalan masuk kantor -> berhenti meja Nadia — "Nadia teman satu timku yang paling rapi soal data. Kalau ada angka yang tidak cocok, dia biasanya yang pertama sadar."

- **L039** (DIALOG Dontol, segmen timing idx 38, 283.63–292.19 dtk, frame 8509–8766) anchor visual: V022 berlanjut/hold (tanpa aksi baru) — "Nad, aku minta tolong cek satu hal. Agen Sukamaju di kampungku, yang dijaga adikku Dimas, itu pernah ganti kode waktu pindah tempat."

#### V023 (B04) frame 8766–8842 · voice_anchor: dialog Nadia L040 di atas reaksi ini

> VISUAL asli: Nadia mengangkat alis, memutar kursinya menghadap Dontol, tangan berhenti di atas keyboard.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A115 | V023 | Nadia → mengangkat alis → Dontol | duduk menoleh ke Dontol, laptop terbuka | alis terangkat | none | alis terangkat | reaksi permintaan L039 | dialog Nadia L040 di atas reaksi ini | 8766/8775/8785 | - |
| A116 | V023 | Nadia → memutar kursinya menghadap → Dontol | duduk di kursi meja menghadap laptop | putar kursi badan menghadap Dontol di samping meja | kontak duduk: badan-kursi berputar; kaki-lantai | kursi+badan menghadap Dontol | putaran kursi terlihat | dialog Nadia L040 di atas reaksi ini | 8785/8804/8823 | - |
| A117 | V023 | Nadia → tangan berhenti → di atas keyboard laptop | tangan dekat keyboard | tangan berhenti melayang di atas keyboard, tidak mengetik | none (melayang di atas keyboard) | tangan berhenti di atas keyboard | belum mengetik; mengetik V024 | dialog Nadia L040 di atas reaksi ini | 8823/8832/8842 | - |

- **L040** (DIALOG Nadia, segmen timing idx 39, 292.74–294.75 dtk, frame 8782–8842) anchor visual: V023 berlanjut/hold (tanpa aksi baru) — "Kamu mau membela agen adikmu, ya?"

- **L041** (DIALOG Dontol, segmen timing idx 40, 295.30–301.39 dtk, frame 8859–9042) anchor visual: V023 berlanjut/hold (tanpa aksi baru) — "Aku mau tahu datanya lengkap atau tidak. Kalau ternyata memang sepi, aku tidak akan maksa."

#### V024 (B04) frame 9042–9148 · voice_anchor: visual-only; dua baris terbaca sebelum Nadia menyebutnya L042

> VISUAL asli: Nadia mengetik di laptopnya, Dontol berdiri di samping mejanya memegang buku kecil di satu tangan. Kamera mendekat ke layar laptop sampai dua baris terbaca jelas: baris atas "Agen Sukamaju - AGN-SKM-01, September-2 November, 430 paket", baris bawah "Agen Sukamaju - AGN-SKM-02, 3 November-30 November, 380 paket", Nadia berhenti mengetik dan menatap layar.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A118 | V024 | Nadia → mengetik → laptopnya | duduk menghadap Dontol, tangan di atas keyboard (V023) | putar kembali ke laptop -> ketik di keyboard mencari data | kontak jari-tombol keyboard laptop | sedang mengetik di laptop | mengetik terlihat, bukan layar berubah sendiri | visual-only; dua baris terbaca sebelum Nadia menyebutnya L042 | 9042/9059/9077 | sim |
| A119 | V024 | Dontol → berdiri memegang buku kecil satu tangan → di samping meja Nadia | berdiri di samping meja membawa buku (V022) | tetap berdiri di samping meja, buku kecil tergenggam satu tangan, menunggu | kontak kaki-lantai; jari-buku kecil satu tangan | berdiri memegang buku satu tangan | tangan satunya bebas (dipakai keluarkan ponsel V028) | visual-only; dua baris terbaca sebelum Nadia menyebutnya L042 | 9042/9059/9077 | sim |
| A120 | V024 | Kamera → mendekat, dua baris terbaca jelas → layar laptop Nadia | framing Nadia+Dontol+meja | glide ke layar -> terbaca jelas baris atas "Agen Sukamaju - AGN-SKM-01, September-2 November, 430 paket", baris bawah "Agen Sukamaju - AGN-SKM-02, 3 November-30 November, 380 paket"; hold terbaca | none | dua baris kode terbaca jelas | teks persis; atas 01/430, bawah 02/380 tidak tertukar | visual-only; dua baris terbaca sebelum Nadia menyebutnya L042 | 9077/9101/9125 | - |
| A121 | V024 | Nadia → berhenti mengetik dan menatap layar → layar laptopnya | sedang mengetik | jari berhenti dari keyboard -> tatap layar dua baris | none (lepas kontak keyboard) | berhenti mengetik, menatap layar | sebelum bicara L042 | visual-only; dua baris terbaca sebelum Nadia menyebutnya L042 | 9125/9136/9148 | - |

- **L042** (DIALOG Nadia, segmen timing idx 41, 301.94–313.25 dtk, frame 9058–9398) anchor visual: V024 berlanjut/hold (tanpa aksi baru) — "Lho. Ini ada dua kode dengan nama agen yang sama. Di tiga bulan yang sama, kode lama masih mencatat 430 paket sebelum pindah, kode baru mulai sesudahnya."

- **L043** (DIALOG Dontol, segmen timing idx 42, 313.80–315.42 dtk, frame 9414–9463) anchor visual: V024 berlanjut/hold (tanpa aksi baru) — "Raka kemarin pakai yang mana?"

#### V025 (B04) frame 9463–9674 · voice_anchor: dialog Nadia L044 menjelaskan sambil menunjuk

> VISUAL asli: Nadia mengambil pulpen yang sejak tadi tergeletak di meja di samping laptopnya, lalu menunjuk baris "AGN-SKM-02, 380 paket" di layar dengan ujung pulpen itu, lalu menunjuk baris "AGN-SKM-01, 430 paket" di atasnya.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A122 | V025 | Nadia → mengambil → pulpen yang sejak tadi tergeletak di meja di samping laptopnya | pulpen tergeletak di samping laptop (V022); Nadia duduk | reach -> grasp pulpen di meja -> lift | kontak jari-pulpen Nadia di permukaan meja | pulpen Nadia di tangannya | pulpen yang sama dari state V022 | dialog Nadia L044 menjelaskan sambil menunjuk | 9463/9498/9533 | - |
| A123 | V025 | Nadia → menunjuk dengan ujung pulpen → baris "AGN-SKM-02, 380 paket" di layar | pulpen tergenggam, layar dua baris terbuka | angkat pulpen -> ujung pulpen tertuju ke baris bawah AGN-SKM-02 380 | kontak jari-pulpen; ujung pulpen menunjuk baris 02 | menunjuk baris 380 | urutan: 02 dulu | dialog Nadia L044 menjelaskan sambil menunjuk | 9533/9568/9603 | - |
| A124 | V025 | Nadia → menunjuk dengan ujung pulpen → baris "AGN-SKM-01, 430 paket" di atasnya | ujung pulpen di baris 02 bawah | pindahkan ujung pulpen ke atas -> tertuju ke baris AGN-SKM-01 430 | kontak jari-pulpen; ujung pulpen menunjuk baris 01 | menunjuk baris 430 | urutan: 01 sesudah 02; arah naik terlihat | dialog Nadia L044 menjelaskan sambil menunjuk | 9603/9638/9673 | - |

- **L044** (DIALOG Nadia, segmen timing idx 43, 315.97–322.45 dtk, frame 9479–9674) anchor visual: V025 berlanjut/hold (tanpa aksi baru) — "Yang baru saja, yang 380 paket itu. Kiriman sebelum pindah tidak ikut kehitung."

#### V026 (B04) frame 9674–9916 · voice_anchor: L045 narasi jantung berisik di atas reaksi Dontol

> VISUAL asli: Dontol diam menatap dua baris di layar laptop Nadia, napasnya tertahan, tangannya menggenggam buku kecilnya lebih erat sampai sampul cokelatnya menekuk sedikit, bahunya terangkat tegang.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A125 | V026 | Dontol → diam menatap → dua baris di layar laptop Nadia | berdiri di samping meja memegang buku satu tangan | diam, pandangan terkunci ke dua baris layar | none | menatap dua baris layar | sesudah penjelasan L044 | L045 narasi jantung berisik di atas reaksi Dontol | 9674/9714/9754 | - |
| A126 | V026 | Dontol → napas tertahan → none | menatap layar | napas tertahan, dada berhenti sesaat | none | napas tertahan | reaksi fisik tertulis, wajib terlihat | L045 narasi jantung berisik di atas reaksi Dontol | 9754/9774/9795 | - |
| A127 | V026 | Dontol → menggenggam lebih erat sampai sampul menekuk sedikit → buku kecilnya (sampul cokelat) | buku tergenggam satu tangan (V024) | genggaman mengerat -> sampul cokelat menekuk sedikit | kontak jari/telapak-sampul buku; sampul menekuk | buku tergenggam erat, sampul sedikit menekuk | buku yang sama; tekukan sedikit, bukan rusak | L045 narasi jantung berisik di atas reaksi Dontol | 9795/9835/9876 | - |
| A128 | V026 | Dontol → bahu terangkat tegang → none | menatap layar, menggenggam buku erat | bahu terangkat tegang | none | bahu tegang terangkat | simultan genggaman erat | L045 narasi jantung berisik di atas reaksi Dontol | 9876/9896/9916 | - |

- **L045** (NARASI, segmen timing idx 44, 323.00–330.55 dtk, frame 9690–9916) anchor visual: V026 berlanjut/hold (tanpa aksi baru) — "Jantungku langsung berisik, tapi aku menahan diri. Dua kode di layar belum cukup kalau buku di agen tidak cocok."

#### V027 (B04) frame 9916–10079 · voice_anchor: dialog Nadia L046 rencana sore; keduanya belum berangkat

> VISUAL asli: Nadia meletakkan pulpennya kembali di meja di samping laptopnya, tetap duduk di kursinya dan kembali menghadap laptopnya yang masih terbuka di depannya, Dontol mengangguk sambil tetap memegang buku kecilnya di satu tangan, keduanya belum berangkat karena rencana mencocokkan buku Dimas baru sore nanti.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A129 | V027 | Nadia → meletakkan kembali pulpennya → meja di samping laptopnya | pulpen di tangan Nadia menunjuk baris 01 (V025) | turunkan pulpen -> letakkan di meja di samping laptop -> lepas | kontak pulpen-meja di samping laptop Nadia | pulpen Nadia tergeletak kembali di samping laptop | kembali ke posisi state V022 | dialog Nadia L046 rencana sore; keduanya belum berangkat | 9916/9948/9981 | - |
| A130 | V027 | Nadia → tetap duduk dan kembali menghadap laptop terbuka → kursinya, laptop di depannya | duduk menghadap Dontol/layar | tetap duduk di kursi -> putar badan/kursi kembali menghadap laptop yang masih terbuka | kontak duduk: badan-kursi | duduk menghadap laptop terbuka | TIDAK menutup laptop, TIDAK mengambil tas, TIDAK berangkat pagi itu | dialog Nadia L046 rencana sore; keduanya belum berangkat | 9981/10013/10046 | - |
| A131 | V027 | Dontol → mengangguk sambil tetap memegang buku kecil satu tangan → Nadia | berdiri di samping meja, buku tergenggam erat (V026) | angguk; buku tetap tergenggam satu tangan | kontak jari-buku kecil dipertahankan | selesai mengangguk, buku tetap di satu tangan | tangan satunya tetap bebas untuk ponsel V028 | dialog Nadia L046 rencana sore; keduanya belum berangkat | 10046/10062/10079 | sim |
| A132 | V027 | Dontol dan Nadia → belum berangkat (state penahan) → meja Nadia | rencana cocokkan buku sore nanti | keduanya tetap di meja Nadia; tidak ada gerakan berangkat | none | tetap di kantor meja Nadia | penahan eksplisit naskah; keberangkatan baru Beat 5 | dialog Nadia L046 rencana sore; keduanya belum berangkat | 10046/10062/10079 | sim |

- **L046** (DIALOG Nadia, segmen timing idx 45, 331.10–335.96 dtk, frame 9933–10079) anchor visual: V027 berlanjut/hold (tanpa aksi baru) — "Kita cocokkan sama buku Dimas sore ini. Kalau angkanya nyambung, baru kita bawa ke Bu Sari."

#### V028 (B04) frame 10079–10309 · voice_anchor: pesan Raka L047 terdengar/terbaca; teks ponsel terbaca sebelum reaksi penuh

> VISUAL asli: Ponsel Dontol bergetar di saku kemejanya, ia mengeluarkannya dengan tangan yang bebas sementara buku kecilnya tetap tergenggam di tangan satunya, kamera mendekat ke layar ponsel sampai pesan grup kantor dari Raka yang ditujukan ke Dontol terbaca jelas, Nadia mencondongkan badan dari kursinya ikut membaca dari samping Dontol, wajah Dontol berubah tegang.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A133 | V028 | Ponsel Dontol → bergetar → di saku kemejanya | ponsel di saku kemeja; buku di satu tangan, tangan lain bebas | getaran ponsel di saku terlihat/terdengar | kontak ponsel-saku kemeja (getar) | ponsel bergetar di saku | pemicu mengeluarkan ponsel | pesan Raka L047 terdengar/terbaca; teks ponsel terbaca sebelum reaksi penuh | 10079/10090/10102 | - |
| A134 | V028 | Dontol → mengeluarkan ponsel dengan tangan yang bebas → dari saku kemejanya | buku kecil tetap tergenggam di tangan satunya | tangan bebas ke saku -> keluarkan ponsel -> pegang ponsel; buku tetap di tangan lain | kontak jari-ponsel di mulut saku; kontak jari-buku dipertahankan di tangan lain | ponsel di tangan bebas, buku di tangan satunya | dua benda dua tangan terpisah, tidak tertukar | pesan Raka L047 terdengar/terbaca; teks ponsel terbaca sebelum reaksi penuh | 10102/10125/10148 | - |
| A135 | V028 | Kamera → mendekat, pesan terbaca jelas → layar ponsel Dontol | framing Dontol+Nadia di meja | glide ke layar ponsel -> pesan grup kantor dari Raka yang ditujukan ke Dontol terbaca jelas: "Tim, agen kampung siap-siap ditutup Jumat ini, ya. Dontol, data terakhir wilayahmu tolong dibereskan."; hold terbaca | none | pesan Raka terbaca jelas di layar ponsel | teks persis L047; pengirim Raka, ditujukan ke Dontol | pesan Raka L047 terdengar/terbaca; teks ponsel terbaca sebelum reaksi penuh | 10148/10194/10240 | - |
| A136 | V028 | Nadia → mencondongkan badan ikut membaca → layar ponsel dari samping Dontol, dari kursinya | duduk di kursi menghadap laptop (V027) | condongkan badan dari kursi ke samping Dontol -> baca layar ponsel | kontak duduk: badan-kursi (tetap duduk) | condong membaca ponsel dari samping | tetap dari kursi, tidak berdiri berangkat | pesan Raka L047 terdengar/terbaca; teks ponsel terbaca sebelum reaksi penuh | 10240/10263/10286 | - |
| A137 | V028 | Dontol → wajah berubah tegang → layar ponsel/pesan Raka | memegang ponsel+buku | ekspresi wajah berubah tegang sesudah membaca | none | wajah tegang | reaksi sesudah teks terbaca | pesan Raka L047 terdengar/terbaca; teks ponsel terbaca sebelum reaksi penuh | 10286/10297/10309 | - |

- **L047** (DIALOG Raka, segmen timing idx 46, 336.51–343.64 dtk, frame 10095–10309) anchor visual: V028 berlanjut/hold (tanpa aksi baru) — "Tim, agen kampung siap-siap ditutup Jumat ini, ya. Dontol, data terakhir wilayahmu tolong dibereskan."

#### V029 (B04) frame 10309–10741 · voice_anchor: L048 narasi mau membalas di atas tatapan ponsel

> VISUAL asli: Dontol menatap layar ponselnya lama, jempolnya berhenti di atas kolom balasan tanpa mengetik apa-apa, Nadia menatap Dontol menunggu.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A138 | V029 | Dontol → menatap lama → layar ponselnya | ponsel di tangan bebas, wajah tegang (V028) | tatap layar ponsel lama tanpa mengetik | kontak jari-ponsel dipertahankan | menatap layar ponsel | durasi lama di bawah L048 | L048 narasi mau membalas di atas tatapan ponsel | 10309/10417/10525 | - |
| A139 | V029 | Dontol → jempol berhenti di atas kolom balasan tanpa mengetik → kolom balasan ponsel | menatap layar ponsel | jempol naik ke atas kolom balasan -> berhenti melayang, tidak mengetik apa-apa | none (jempol melayang di atas kolom balasan; TANPA kontak ketik) | jempol berhenti, kolom balasan kosong | tidak ada teks balasan tercipta | L048 narasi mau membalas di atas tatapan ponsel | 10525/10597/10669 | - |
| A140 | V029 | Nadia → menatap menunggu → Dontol | condong membaca dari kursi (V028) | pandangan ke Dontol menunggu | none | menatap Dontol menunggu | simultan tatapan ponsel | L048 narasi mau membalas di atas tatapan ponsel | 10669/10705/10741 | sim |

- **L048** (NARASI, segmen timing idx 47, 344.19–357.49 dtk, frame 10326–10725) anchor visual: V029 berlanjut/hold (tanpa aksi baru) — "Raka sudah mengumumkannya seolah keputusannya selesai, padahal Bu Sari bilang Jumat. Aku mau membalas, tapi kalau aku membalas sekarang tanpa bukti yang cocok, aku cuma akan kedengaran membela adikku lagi."

- **L049** (DIALOG Nadia, segmen timing idx 48, 358.04–362.49 dtk, frame 10741–10875) anchor visual: V030 (angguk/saku/jalan kembali di bawah dialog Nadia) — "Jangan dibalas dulu. Sore ini kita buktikan, besok kamu yang bicara di rapat."

#### V030 (B04) frame 10741–10875 · voice_anchor: dialog Nadia L049; jalan kembali harus selesai sebelum transisi V031 (Blocker B-03)

> VISUAL asli: Dontol mengangguk, memasukkan ponselnya kembali ke saku, buku kecilnya tetap tergenggam di tangan satunya, lalu berjalan kembali ke mejanya sendiri, sementara Nadia tetap duduk bekerja di mejanya dengan laptop yang masih terbuka sampai waktu berangkat ke agen sore nanti.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A141 | V030 | Dontol → mengangguk → Nadia | menatap ponsel, jempol di atas kolom balasan (V029) | angguk menyetujui jangan dibalas | kontak jari-ponsel+buku dipertahankan | selesai mengangguk | sebelum memasukkan ponsel | dialog Nadia L049; jalan kembali harus selesai sebelum transisi V031 (Blocker B-03) | 10741/10750/10760 | - |
| A142 | V030 | Dontol → memasukkan kembali ponsel → ke saku (kemejanya) | ponsel di tangan bebas; buku di tangan satunya | ponsel masuk saku -> tangan lepas; buku tetap tergenggam di tangan satunya | kontak ponsel-mulut saku; kontak jari-buku dipertahankan | ponsel di saku, buku tetap di satu tangan | kolom balasan tetap tidak terketik | dialog Nadia L049; jalan kembali harus selesai sebelum transisi V031 (Blocker B-03) | 10760/10779/10798 | - |
| A143 | V030 | Dontol → berjalan kembali → mejanya sendiri | berdiri di samping meja Nadia memegang buku | berbalik -> berjalan kembali ke mejanya sendiri sambil memegang buku | kontak kaki-lantai bergantian sepanjang jalan; jari-buku | tiba/kembali ke arah mejanya sendiri | WAJIB jalan kembali terlihat; bukan hilang dari meja Nadia | dialog Nadia L049; jalan kembali harus selesai sebelum transisi V031 (Blocker B-03) | 10798/10827/10856 | - |
| A144 | V030 | Nadia → tetap duduk bekerja, laptop masih terbuka → mejanya | duduk di kursi, laptop terbuka (V027) | tetap duduk bekerja di meja dengan laptop terbuka sampai waktu berangkat sore | kontak duduk: badan-kursi; jari-keyboard bila bekerja | duduk bekerja, laptop terbuka | simultan Dontol pergi; Nadia tidak ikut jalan pagi itu | dialog Nadia L049; jalan kembali harus selesai sebelum transisi V031 (Blocker B-03) | 10856/10865/10875 | sim |

### B05 — BEAT 5 — Agen pengiriman di kampung, Selasa sore


#### V031 (B05) frame 10875–11306 · voice_anchor: transisi ruang 4 detik gap sebelum L050 + L050 narasi antrean; masuk agen selesai sebelum L051

> VISUAL asli: Transisi masuk: pindah tempat dan pindah waktu, ruang 4 detik — sore hari di agen pengiriman sebelah balai desa, Dimas berdiri di belakang meja agen, buku tulis besar catatan agennya yang pagi tadi ia bawa kembali dari rumah tergeletak di belakang meja di samping tumpukan paket, tumpukan label kosong tergeletak di meja di dekat rak paket, paket-paket bertumpuk di sisi meja, warga antre di depan meja sebagai extra kelompok: warga paling depan meletakkan karung beras kecil di atas meja di depan Dimas, warga berikutnya memegang baju anak terlipat di atas paketnya yang belum ditutup, warga berikutnya lagi berdiri di samping papan tarif ongkir di dinding samping meja sambil menunjuk papan itu ke arah Dimas lalu berbalik pulang tanpa membawa paket. Dontol masuk dari pintu memegang buku kecilnya dan Nadia masuk membawa laptopnya, keduanya berhenti di sisi meja yang kosong, Nadia membuka laptopnya di ujung meja.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A145 | V031 | Agen pengiriman sebelah balai desa sore hari → establishing lokasi (transisi pindah tempat+waktu) → agen, meja agen, rak paket, papan tarif | kantor pagi Beat 4 | fade/cut pindah tempat+waktu -> agen sore sebelah balai desa terungkap | none | agen sore hari | satu-satunya cut pindah lokasi Beat 5 awal | transisi ruang 4 detik gap sebelum L050 + L050 narasi antrean; masuk agen selesai sebelum L051 | 10875/10911/10947 | - |
| A146 | V031 | Dimas → berdiri (state awal) → di belakang meja agen | di agen | berdiri di belakang meja agen menghadap antrean | kontak kaki-lantai belakang meja | berdiri di belakang meja agen | melayani dari belakang meja | transisi ruang 4 detik gap sebelum L050 + L050 narasi antrean; masuk agen selesai sebelum L051 | 10947/10965/10983 | est |
| A147 | V031 | Buku catatan agen Dimas → tergeletak (state awal) → di belakang meja di samping tumpukan paket | dibawa kembali dari rumah pagi tadi (antar-beat dari V021) | tergeletak di belakang meja di samping tumpukan paket, terlihat | kontak buku-meja belakang/samping tumpukan paket | tergeletak di belakang meja samping tumpukan paket | digeser Dimas ke tengah meja V033 | transisi ruang 4 detik gap sebelum L050 + L050 narasi antrean; masuk agen selesai sebelum L051 | 10947/10965/10983 | est |
| A148 | V031 | Tumpukan label kosong → tergeletak (state awal) → meja di dekat rak paket | di meja agen | tumpukan label kosong tergeletak di dekat rak paket | kontak label-meja | tergeletak di dekat rak paket | satu label diambil V033 | transisi ruang 4 detik gap sebelum L050 + L050 narasi antrean; masuk agen selesai sebelum L051 | 10947/10965/10983 | est |
| A149 | V031 | Paket-paket bertumpuk → bertumpuk (state awal) → sisi meja agen | di agen | paket bertumpuk di sisi meja | kontak paket-meja/paket lain | tumpukan paket di sisi meja | paket terakhir ditumpuk ke rak V035 | transisi ruang 4 detik gap sebelum L050 + L050 narasi antrean; masuk agen selesai sebelum L051 | 10947/10965/10983 | est |
| A150 | V031 | Warga paling depan (extra) → meletakkan → karung beras kecil di atas meja di depan Dimas | antre paling depan memegang karung beras kecil | angkat karung beras kecil -> letakkan di atas meja di depan Dimas -> lepas | kontak tangan-karung beras; karung-permukaan meja | karung beras kecil di atas meja depan Dimas | ilustrasi narasi beras L050; digeser V033 | transisi ruang 4 detik gap sebelum L050 + L050 narasi antrean; masuk agen selesai sebelum L051 | 10983/11018/11054 | queue |
| A151 | V031 | Warga berikutnya (extra, pemilik paket baju) → memegang → baju anak terlipat di atas paketnya yang belum ditutup | antre berikutnya | memegang paket belum ditutup dengan baju anak terlipat di atasnya | kontak tangan-paket/baju terlipat | memegang paket baju belum ditutup | figur yang sama bicara L052 dan paketnya dilabeli V033 | transisi ruang 4 detik gap sebelum L050 + L050 narasi antrean; masuk agen selesai sebelum L051 | 10983/11018/11054 | queue |
| A152 | V031 | Warga berikutnya lagi (extra penanya ongkir) → berdiri di samping dan menunjuk → papan tarif ongkir di dinding samping meja, ke arah Dimas | antre di samping papan tarif | berdiri di samping papan tarif ongkir -> menunjuk papan itu ke arah Dimas | none (jari menunjuk papan tarif) | menunjuk papan tarif ke Dimas | ilustrasi narasi tanya ongkir L050 | transisi ruang 4 detik gap sebelum L050 + L050 narasi antrean; masuk agen selesai sebelum L051 | 10983/11018/11054 | queue |
| A153 | V031 | Warga penanya ongkir (extra) → berbalik pulang berjalan tanpa membawa paket → meninggalkan agen | menunjuk papan tarif | berbalik -> berjalan pulang tanpa membawa paket | kontak kaki-lantai sepanjang jalan pulang | pergi tanpa paket | WAJIB jalan pulang terlihat; tangan kosong | transisi ruang 4 detik gap sebelum L050 + L050 narasi antrean; masuk agen selesai sebelum L051 | 11054/11090/11126 | - |
| A154 | V031 | Dontol → masuk berjalan memegang buku kecil → dari pintu agen ke sisi meja yang kosong | di luar pintu agen; buku kecil di tangan | berjalan masuk dari pintu memegang buku kecil -> berhenti di sisi meja yang kosong | kontak kaki-lantai sepanjang jalan masuk; jari-buku kecil | berhenti di sisi meja kosong memegang buku | WAJIB jalan masuk terlihat | transisi ruang 4 detik gap sebelum L050 + L050 narasi antrean; masuk agen selesai sebelum L051 | 11126/11180/11234 | enter |
| A155 | V031 | Nadia → masuk berjalan membawa laptop → dari pintu agen ke sisi meja yang kosong | di luar pintu membawa laptopnya | berjalan masuk membawa laptop -> berhenti di sisi meja kosong bersama Dontol | kontak kaki-lantai; tangan-laptop Nadia | berhenti di sisi meja kosong membawa laptop | WAJIB jalan masuk terlihat; laptop yang sama Beat 4 | transisi ruang 4 detik gap sebelum L050 + L050 narasi antrean; masuk agen selesai sebelum L051 | 11126/11180/11234 | enter |
| A156 | V031 | Nadia → membuka laptop → di ujung meja agen | membawa laptop tertutup di sisi meja | letakkan laptop di ujung meja -> buka layar laptop | kontak laptop-ujung meja; tangan-tutup layar | laptop Nadia terbuka di ujung meja agen | dipakai mencocokkan V034 | transisi ruang 4 detik gap sebelum L050 + L050 narasi antrean; masuk agen selesai sebelum L051 | 11234/11270/11306 | - |

- **L050** (NARASI, segmen timing idx 49, 366.49–376.32 dtk, frame 10995–11290) anchor visual: V031 antrean agen + masuk Dontol/Nadia — "Sore itu agennya ramai seperti kata Dimas. Ada yang kirim beras, ada yang kirim baju buat anaknya di kota, ada juga yang cuma tanya ongkir lalu pulang."

- **L051** (DIALOG Dontol, segmen timing idx 50, 376.87–380.97 dtk, frame 11306–11429) anchor visual: V031 berlanjut/hold (tanpa aksi baru) — "Dim, ini Nadia, teman kantorku yang bantu cek data agen."

#### V032 (B05) frame 11429–11476 · voice_anchor: visual-only; warga bicara L052 sesudah mengangkat paket

> VISUAL asli: Dimas mengangguk ke Nadia dari belakang meja agen, lalu warga berikutnya yang memegang baju anak terlipat di atas paketnya yang belum ditutup menoleh ke Dimas sambil mengangkat paket bajunya sedikit.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A157 | V032 | Dimas → mengangguk → Nadia, dari belakang meja agen | berdiri belakang meja (V031) | angguk ke Nadia sesudah perkenalan L051 | kontak kaki-lantai belakang meja | selesai mengangguk ke Nadia | sebelum warga menyela | visual-only; warga bicara L052 sesudah mengangkat paket | 11429/11437/11445 | - |
| A158 | V032 | Warga pemilik paket baju (extra) → menoleh sambil mengangkat sedikit paket bajunya → Dimas | memegang baju anak terlipat di atas paket belum ditutup (V031) | menoleh ke Dimas -> angkat paket bajunya sedikit | kontak tangan-paket baju dipertahankan | menoleh ke Dimas, paket baju terangkat sedikit | figur sama V031; pemicu dialog L052 | visual-only; warga bicara L052 sesudah mengangkat paket | 11445/11460/11476 | - |

- **L052** (DIALOG Warga, segmen timing idx 51, 381.52–384.61 dtk, frame 11446–11538) anchor visual: V032 berlanjut/hold (tanpa aksi baru) — "Bang Dimas, paketku jangan sampai ketinggalan, ya!"

- **L053** (NARASI, segmen timing idx 52, 385.16–397.41 dtk, frame 11555–11922) anchor visual: V032 berlanjut/hold (tanpa aksi baru) — "Dimas mengenal hampir semua orang yang antre itu. Dia tahu paket siapa yang harus didahulukan dan rumah siapa yang jalannya becek kalau hujan, hal-hal yang tidak pernah muncul di grafik presentasi Raka."

#### V033 (B05) frame 11538–11939 · voice_anchor: L053 narasi Dimas mengenal warga di atas pelayanan; buku di tengah sebelum L054

> VISUAL asli: Dimas mengangguk ke warga pemilik paket baju itu, mengambil satu label dari tumpukan label kosong yang tergeletak di meja di dekat rak paket, lalu menempel label itu ke paket bajunya, lalu Dimas menggeser karung beras warga paling depan ke sisi meja dekat rak paket, sesudah itu Dimas menggeser buku catatan agennya dari belakang meja di samping tumpukan paket ke tengah meja menghadap Nadia dan Dontol.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A159 | V033 | Dimas → mengangguk → warga pemilik paket baju itu | berdiri belakang meja | angguk membalas warga paket baju | none | selesai mengangguk ke warga | sesudah L052 | L053 narasi Dimas mengenal warga di atas pelayanan; buku di tengah sebelum L054 | 11538/11558/11578 | - |
| A160 | V033 | Dimas → mengambil satu label → dari tumpukan label kosong yang tergeletak di meja di dekat rak paket | tumpukan label di meja dekat rak (V031) | reach ke tumpukan label -> ambil satu label -> lift | kontak jari-label teratas tumpukan | satu label di tangan Dimas | label dari tumpukan state V031, bukan muncul di tangan | L053 narasi Dimas mengenal warga di atas pelayanan; buku di tengah sebelum L054 | 11578/11618/11658 | - |
| A161 | V033 | Dimas → menempel label → ke paket baju warga itu | label di tangan; paket baju dipegang warga/di meja | bawa label ke paket baju -> tempelkan label ke paket -> tekan/lepas | kontak label-permukaan paket baju; jari-label | label menempel di paket baju warga | paket yang sama V031/V032 | L053 narasi Dimas mengenal warga di atas pelayanan; buku di tengah sebelum L054 | 11658/11698/11739 | - |
| A162 | V033 | Dimas → menggeser karung beras warga paling depan → ke sisi meja dekat rak paket | karung beras kecil di atas meja depan Dimas (V031) | dorong/geser karung beras menyusuri permukaan meja ke sisi dekat rak | kontak tangan-karung beras; karung bergeser di permukaan meja | karung beras di sisi meja dekat rak paket | geser terlihat di atas meja, bukan teleport | L053 narasi Dimas mengenal warga di atas pelayanan; buku di tengah sebelum L054 | 11739/11779/11819 | - |
| A163 | V033 | Dimas → menggeser buku catatan agen → dari belakang meja di samping tumpukan paket ke tengah meja menghadap Nadia dan Dontol | buku tergeletak di belakang meja samping tumpukan paket (V031) | geser buku menyusuri meja dari belakang/samping tumpukan paket ke tengah meja -> hadapkan ke Nadia+Dontol | kontak tangan-buku; buku bergeser di permukaan meja | buku catatan agen di tengah meja menghadap Nadia+Dontol | sesudah label+karung; urutan naskah dipertahankan | L053 narasi Dimas mengenal warga di atas pelayanan; buku di tengah sebelum L054 | 11819/11879/11939 | - |

- **L054** (DIALOG Dimas, segmen timing idx 53, 397.96–403.15 dtk, frame 11939–12094) anchor visual: V033 berlanjut/hold (tanpa aksi baru) — "Yang sebelum pindah di halaman depan, Kak Nadia. Yang sesudah pindah mulai dari sini."

#### V034 (B05) frame 12094–12171 · voice_anchor: teks buku/laptop terbaca bergantian sebelum kesimpulan L055-L056

> VISUAL asli: Nadia membalik halaman buku catatan agen pelan-pelan sambil mencocokkan dengan layar laptopnya, kamera mendekat sampai tulisan di buku itu terbaca bergantian dengan angka yang sama di layar laptop: halaman depan "Agen Sukamaju - AGN-SKM-01, September-2 November, total 430 paket", halaman berikutnya "Agen Sukamaju - AGN-SKM-02, 3 November-30 November, total 380 paket", dan catatan "Pindah ke sebelah balai desa, 3 November", Dontol mengeluarkan pulpennya dari saku kemejanya dan mencatat dengan pulpen itu di buku kecilnya di samping Nadia, Dimas melayani warga berikutnya di ujung meja.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A164 | V034 | Nadia → membalik halaman pelan-pelan sambil mencocokkan → buku catatan agen di tengah meja dengan layar laptopnya | buku di tengah meja (V033); laptop terbuka di ujung meja (V031) | balik halaman buku pelan-pelan -> bandingkan tiap halaman dengan layar laptop | kontak jari-tepi halaman buku | halaman berganti, pencocokan berjalan | membalik + mencocokkan simultan | teks buku/laptop terbaca bergantian sebelum kesimpulan L055-L056 | 12094/12132/12171 | sim |
| A165 | V034 | Kamera → mendekat, tulisan terbaca bergantian buku=laptop → halaman buku dan angka sama di layar laptop | framing meja agen | glide mendekat -> terbaca bergantian: halaman depan "Agen Sukamaju - AGN-SKM-01, September-2 November, total 430 paket", halaman berikutnya "Agen Sukamaju - AGN-SKM-02, 3 November-30 November, total 380 paket", catatan "Pindah ke sebelah balai desa, 3 November", dengan angka sama di layar laptop; hold terbaca | none | tulisan buku dan laptop terbaca cocok bergantian | teks persis; 430 halaman depan, 380 halaman berikutnya | teks buku/laptop terbaca bergantian sebelum kesimpulan L055-L056 | 12094/12132/12171 | sim |
| A166 | V034 | Dontol → mengeluarkan pulpen dari saku dan mencatat di buku kecil → pulpen dari saku kemejanya; buku kecilnya di samping Nadia | buku kecil di tangan (V031); pulpen di saku kemeja sejak V021 | keluarkan pulpen dari saku -> buka/pegang buku kecil -> catat dengan pulpen di buku kecil di samping Nadia | kontak tangan-pulpen di mulut saku; ujung pulpen-halaman buku kecil | sedang mencatat di buku kecil samping Nadia | pulpen yang sama; mencatat terlihat | teks buku/laptop terbaca bergantian sebelum kesimpulan L055-L056 | 12094/12132/12171 | sim |
| A167 | V034 | Dimas → melayani warga berikutnya → di ujung meja agen | berdiri belakang meja sesudah menggeser buku | bergeser melayani warga berikutnya di ujung meja selama pencocokan | kontak kaki-lantai belakang meja; tangan-paket warga bila melayani | melayani di ujung meja | simultan pencocokan; tidak menghalangi buku/laptop | teks buku/laptop terbaca bergantian sebelum kesimpulan L055-L056 | 12094/12132/12171 | sim |

- **L055** (DIALOG Nadia, segmen timing idx 54, 403.70–408.26 dtk, frame 12111–12248) anchor visual: V034 berlanjut/hold (tanpa aksi baru) — "Cocok. Tanggal pindahnya sama, jumlah di buku juga sama dengan di sistem."

- **L056** (DIALOG Nadia, segmen timing idx 55, 408.71–414.90 dtk, frame 12261–12447) anchor visual: V034 berlanjut/hold (tanpa aksi baru) — "Kalau digabung, 810 paket. Sudah lewat batas 750 paket."

- **L057** (NARASI, segmen timing idx 56, 415.45–422.26 dtk, frame 12464–12668) anchor visual: V034 berlanjut/hold (tanpa aksi baru) — "Agen itu memang tidak seramai agen di kota. Tapi dia juga tidak sesepi yang kelihatan di presentasi Raka."

#### V035 (B05) frame 12668–12714 · voice_anchor: visual-only sebelum dialog Dontol L058

> VISUAL asli: Antrean warga mulai berkurang, Dimas menumpuk paket terakhir ke rak, Dontol memasukkan pulpennya kembali ke saku kemejanya, menutup buku kecilnya dan menatap Nadia dengan ragu.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A168 | V035 | Antrean warga (extra kelompok) → mulai berkurang → depan meja agen | antre ramai V031 | antrean menyusut, warga berkurang dari depan meja | kontak kaki-lantai warga yang pergi | antrean berkurang | berkurang terlihat, bukan hilang sekaligus | visual-only sebelum dialog Dontol L058 | 12668/12673/12678 | sim |
| A169 | V035 | Dimas → menumpuk paket terakhir → ke rak paket | di belakang meja agen; paket terakhir di meja/sisi meja | angkat paket terakhir -> bawa ke rak -> tumpuk di rak -> lepas | kontak tangan-paket terakhir; paket-rak/tumpukan di rak | paket terakhir tertumpuk di rak | paket terakhir, bukan paket baju berlabel kecuali staging sama | visual-only sebelum dialog Dontol L058 | 12678/12686/12694 | - |
| A170 | V035 | Dontol → memasukkan pulpen kembali → ke saku kemejanya | pulpen di tangan mencatat (V034); buku kecil di tangan lain/depan | pulpen masuk saku kemeja -> lepas | kontak pulpen-mulut saku kemeja | pulpen di saku kemeja | sebelum menutup buku | visual-only sebelum dialog Dontol L058 | 12694/12699/12704 | - |
| A171 | V035 | Dontol → menutup buku kecil dan menatap ragu → buku kecilnya; Nadia | buku kecil terbuka/terpegang sesudah mencatat | tutup buku kecil -> tatap Nadia dengan ragu | kontak tangan-sampul buku kecil | buku tertutup, menatap Nadia ragu | sebelum bicara L058 | visual-only sebelum dialog Dontol L058 | 12704/12709/12714 | - |

- **L058** (DIALOG Dontol, segmen timing idx 57, 422.81–425.86 dtk, frame 12684–12776) anchor visual: V035 berlanjut/hold (tanpa aksi baru) — "Berarti besok aku harus ngomong di rapat."

- **L059** (DIALOG Nadia, segmen timing idx 58, 426.41–431.66 dtk, frame 12792–12950) anchor visual: V035 berlanjut/hold (tanpa aksi baru) — "Iya. Kamu yang menemukan awalnya, kamu yang jelaskan. Aku bantu kalau ada yang tanya data."

#### V036 (B05) frame 12950–13447 · voice_anchor: transisi ruang 3 detik gap sebelum L060 + L060 narasi membaca berulang

> VISUAL asli: Transisi masuk: pindah tempat dan pindah waktu, ruang 3 detik — malam harinya di teras rumah orang tua, Dontol duduk sendiri membaca buku kecilnya yang sudah ia keluarkan dari saku kemejanya berulang-ulang, Bu Lastri keluar dari pintu membawa segelas teh dan meletakkannya di meja kecil di samping Dontol.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A172 | V036 | Malam teras rumah orang tua → establishing transisi pindah tempat+waktu → teras rumah orang tua malam hari | agen sore Beat 5 | fade/cut pindah tempat+waktu -> teras malam terungkap | none | teras malam hari | cut hanya pindah lokasi/waktu | transisi ruang 3 detik gap sebelum L060 + L060 narasi membaca berulang | 12950/12995/13040 | - |
| A173 | V036 | Dontol → duduk sendiri membaca berulang-ulang → buku kecilnya yang sudah dikeluarkan dari saku kemejanya, di teras | duduk sendiri di teras; buku kecil sudah keluar dari saku | duduk membaca buku kecil -> balik/reread halaman berulang-ulang | kontak duduk: badan-bangku/kursi teras; jari-halaman buku | membaca buku kecil berulang-ulang | membaca berulang terlihat di bawah L060, bukan satu tatapan | transisi ruang 3 detik gap sebelum L060 + L060 narasi membaca berulang | 13040/13130/13221 | sim |
| A174 | V036 | Bu Lastri → keluar berjalan membawa segelas teh → dari pintu rumah ke meja kecil di samping Dontol | di dalam rumah; segelas teh di tangan | berjalan keluar dari pintu membawa segelas teh -> tiba di meja kecil samping Dontol | kontak kaki-lantai teras sepanjang jalan; tangan-gelas teh | tiba di samping Dontol membawa teh | WAJIB jalan keluar terlihat; gelas tidak teleport ke meja | transisi ruang 3 detik gap sebelum L060 + L060 narasi membaca berulang | 13221/13288/13356 | - |
| A175 | V036 | Bu Lastri → meletakkan segelas teh → meja kecil di samping Dontol | memegang gelas teh di samping Dontol | turunkan gelas -> letakkan di meja kecil samping Dontol -> lepas | kontak gelas teh-permukaan meja kecil | segelas teh di meja kecil samping Dontol | meja kecil teras yang sama keluarga; teh tetap di meja | transisi ruang 3 detik gap sebelum L060 + L060 narasi membaca berulang | 13356/13401/13447 | - |

- **L060** (NARASI, segmen timing idx 59, 434.66–448.22 dtk, frame 13040–13447) anchor visual: V036 teras malam, baca berulang + teh — "Di rumah, aku membaca catatanku berulang-ulang. Ibu sudah tahu besok aku bicara di rapat, soalnya tadi sore aku cerita ke dia. Semakin kubaca, semakin aku takut salah ngomong di depan Raka."

#### V037 (B05) frame 13447–13609 · voice_anchor: dialog Bu Lastri L061 di atas duduk di samping

> VISUAL asli: Bu Lastri duduk di bangku sebelah Dontol, menatap anaknya yang masih memegang buku kecil itu dengan dua tangan.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A176 | V037 | Bu Lastri → duduk → bangku sebelah Dontol | berdiri di samping Dontol sesudah meletakkan teh (V036) | duduk di bangku sebelah Dontol | kontak duduk: badan-bangku sebelah Dontol | duduk di bangku sebelah Dontol | bangku sebelah, bukan bangku Dontol | dialog Bu Lastri L061 di atas duduk di samping | 13447/13501/13555 | - |
| A177 | V037 | Bu Lastri → menatap → anaknya Dontol | duduk di bangku sebelah | tatap Dontol | none | menatap Dontol | simultan dialog L061 | dialog Bu Lastri L061 di atas duduk di samping | 13555/13582/13609 | sim |
| A178 | V037 | Dontol → masih memegang buku kecil dengan dua tangan → buku kecilnya | membaca buku kecil berulang (V036) | tetap memegang buku kecil dengan dua tangan selama Bu Lastri bicara | kontak kedua tangan-buku kecil | memegang buku dua tangan | buku tidak diletakkan/dimasukkan saku di adegan ini | dialog Bu Lastri L061 di atas duduk di samping | 13555/13582/13609 | sim |

- **L061** (DIALOG Bu Lastri, segmen timing idx 60, 448.77–453.63 dtk, frame 13463–13609) anchor visual: V037 berlanjut/hold (tanpa aksi baru) — "Kamu tidak harus terdengar pintar besok. Sampaikan saja yang sudah kamu cek."

### B06 — BEAT 6 — Kantor pengiriman, ruang rapat, Rabu pagi


#### V038 (B06) frame 13609–13863 · voice_anchor: transisi ruang 3 detik gap sebelum L062 + L062 narasi; semua duduk sebelum L063

> VISUAL asli: Transisi masuk: pindah tempat dan pindah waktu, ruang 3 detik — Rabu pagi di ruang rapat yang sama, Bu Sari duduk di kepala meja, Raka duduk di sisi kiri meja dengan laptopnya yang masih tertutup tergeletak di meja depannya, Nadia duduk di sebelah Dontol dengan laptop terbuka, rekan-rekan kantor duduk mengelilingi meja sebagai extra kelompok, layar presentasi masih kosong, Dontol duduk memegang buku kecilnya di pangkuan.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A179 | V038 | Ruang rapat Rabu pagi → establishing transisi pindah tempat+waktu → ruang rapat yang sama, Rabu pagi | teras malam Beat 5 | fade/cut pindah tempat+waktu -> ruang rapat Rabu pagi terungkap | none | ruang rapat Rabu pagi | ruang sama Beat 1, hari berbeda | transisi ruang 3 detik gap sebelum L062 + L062 narasi; semua duduk sebelum L063 | 13609/13693/13778 | - |
| A180 | V038 | Bu Sari → duduk (state awal) → kepala meja | di ruang rapat | duduk di kepala meja | kontak duduk: badan-kursi kepala meja | duduk di kepala meja | posisi sama Beat 1 | transisi ruang 3 detik gap sebelum L062 + L062 narasi; semua duduk sebelum L063 | 13778/13820/13863 | est |
| A181 | V038 | Raka → duduk (state awal) → sisi kiri meja | di ruang rapat | duduk di sisi kiri meja | kontak duduk: badan-kursi sisi kiri | duduk sisi kiri meja | berbeda Beat 1: kini duduk, bukan berdiri presentasi | transisi ruang 3 detik gap sebelum L062 + L062 narasi; semua duduk sebelum L063 | 13778/13820/13863 | est |
| A182 | V038 | Laptop Raka tertutup → tergeletak (state awal) → meja di depan Raka, masih tertutup | di meja depan Raka | laptop tertutup tergeletak di meja depannya | kontak laptop-meja | laptop Raka tertutup di meja depannya | dibuka V043 lalu ditutup lagi | transisi ruang 3 detik gap sebelum L062 + L062 narasi; semua duduk sebelum L063 | 13778/13820/13863 | est |
| A183 | V038 | Nadia → duduk dengan laptop terbuka (state awal) → di sebelah Dontol | di ruang rapat | duduk di sebelah Dontol, laptop terbuka di depannya | kontak duduk: badan-kursi; laptop-meja | duduk sebelah Dontol, laptop terbuka | laptop yang sama Beat 4/5; tombol ditekan V041 | transisi ruang 3 detik gap sebelum L062 + L062 narasi; semua duduk sebelum L063 | 13778/13820/13863 | est |
| A184 | V038 | Rekan kantor (extra kelompok) → duduk (state awal) → mengelilingi meja | di ruang rapat | duduk mengelilingi meja sebagai kelompok | kontak duduk: badan-kursi masing-masing | duduk mengelilingi meja | saling pandang V042, berdiri keluar V048 | transisi ruang 3 detik gap sebelum L062 + L062 narasi; semua duduk sebelum L063 | 13778/13820/13863 | est |
| A185 | V038 | Layar presentasi → masih kosong (state awal) → layar ruang rapat | layar menyala kosong | layar presentasi masih kosong, belum ada grafik gabungan | none | layar kosong | grafik gabungan baru tampil V041; jangan tampilkan 810 sebelum itu | transisi ruang 3 detik gap sebelum L062 + L062 narasi; semua duduk sebelum L063 | 13778/13820/13863 | est |
| A186 | V038 | Dontol → duduk memegang buku kecil di pangkuan (state awal) → kursinya di meja, Nadia di sebelahnya | di ruang rapat | duduk memegang buku kecil di pangkuan | kontak duduk: badan-kursi; tangan-buku kecil di pangkuan | duduk, buku kecil di pangkuan | berdiri V039 membawa buku ini | transisi ruang 3 detik gap sebelum L062 + L062 narasi; semua duduk sebelum L063 | 13778/13820/13863 | est |

- **L062** (NARASI, segmen timing idx 61, 456.63–461.55 dtk, frame 13699–13846) anchor visual: V038 establishing — "Semalam aku sudah kirim pesan ke Bu Sari, pagi ini aku bawa data lain ke rapat."

- **L063** (DIALOG Bu Sari, segmen timing idx 62, 462.10–465.52 dtk, frame 13863–13966) anchor visual: V038 berlanjut/hold (tanpa aksi baru) — "Dontol, kamu bilang ada data lain. Silakan."

#### V039 (B06) frame 13966–14042 · voice_anchor: visual-only; Dontol bicara L064 sesudah berdiri/menatap Bu Sari

> VISUAL asli: Dontol berdiri pelan, buku kecilnya gemetar sedikit di tangannya, ia membuka halaman catatannya dan menatap Bu Sari, Nadia siap dengan laptopnya, Raka melipat tangan.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A187 | V039 | Dontol → berdiri pelan → dari kursinya di meja rapat | duduk memegang buku di pangkuan (V038) | bangkit berdiri pelan dari kursi sambil memegang buku kecil | kontak kaki-lantai; lepas kontak duduk; jari-buku kecil | berdiri di samping kursinya memegang buku | berdiri pelan terlihat; tetap berdiri sampai V046 duduk lagi | visual-only; Dontol bicara L064 sesudah berdiri/menatap Bu Sari | 13966/13980/13994 | - |
| A188 | V039 | Buku kecil Dontol → gemetar sedikit → di tangan Dontol yang berdiri | tergenggam di tangan Dontol | buku gemetar sedikit di tangannya | kontak jari-buku kecil (getar) | buku gemetar sedikit | getar kecil, bukan jatuh | visual-only; Dontol bicara L064 sesudah berdiri/menatap Bu Sari | 13994/13999/14004 | sim |
| A189 | V039 | Dontol → membuka halaman catatannya → buku kecilnya | berdiri memegang buku tertutup/di pangkuan tadi | buka buku ke halaman catatan | kontak jari-halaman buku kecil | halaman catatan terbuka | catatan dari pencocokan Beat 5 | visual-only; Dontol bicara L064 sesudah berdiri/menatap Bu Sari | 14004/14013/14023 | - |
| A190 | V039 | Dontol → menatap → Bu Sari | berdiri, halaman catatan terbuka | angkat pandangan menatap Bu Sari | none | menatap Bu Sari | sebelum bicara L064 | visual-only; Dontol bicara L064 sesudah berdiri/menatap Bu Sari | 14023/14028/14033 | - |
| A191 | V039 | Nadia → siap dengan laptopnya → laptop terbuka di depannya, di sebelah Dontol | duduk sebelah Dontol laptop terbuka (V038) | siap di laptop, tangan siap menekan tombol nanti | kontak duduk: badan-kursi; tangan dekat laptop | siap dengan laptop | simultan Dontol berdiri; tombol baru V041 | visual-only; Dontol bicara L064 sesudah berdiri/menatap Bu Sari | 14033/14037/14042 | sim2 |
| A192 | V039 | Raka → melipat tangan → none | duduk sisi kiri meja, laptop tertutup di depannya | lipat tangan menunggu/menantang | kontak lengan-tangan terlipat | tangan terlipat | simultan; laptop Raka tetap tertutup | visual-only; Dontol bicara L064 sesudah berdiri/menatap Bu Sari | 14033/14037/14042 | sim2 |

- **L064** (DIALOG Dontol, segmen timing idx 63, 466.07–472.05 dtk, frame 13982–14162) anchor visual: V039 berlanjut/hold (tanpa aksi baru) — "Saya mulai dari yang salah dulu, Bu. Presentasi Senin kemarin hanya memakai kode agen yang baru."

- **L065** (DIALOG Raka, segmen timing idx 64, 472.60–475.27 dtk, frame 14178–14258) anchor visual: V039 berlanjut/hold (tanpa aksi baru) — "Karena kode lamanya sudah tidak dipakai, Tol."

#### V040 (B06) frame 14258–14305 · voice_anchor: visual-only di antara interupsi Raka L065 dan jawaban Dontol L066

> VISUAL asli: Dontol menoleh ke Raka, menarik napas, lalu kembali menatap Bu Sari tanpa duduk lagi.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A193 | V040 | Dontol → menoleh → Raka | berdiri menatap Bu Sari (V039) | putar kepala menoleh ke Raka | none | menoleh ke Raka | reaksi interupsi L065 | visual-only di antara interupsi Raka L065 dan jawaban Dontol L066 | 14258/14264/14270 | - |
| A194 | V040 | Dontol → menarik napas → none | menoleh ke Raka, berdiri memegang buku | tarik napas terlihat | none | selesai menarik napas | sebelum kembali menatap Bu Sari | visual-only di antara interupsi Raka L065 dan jawaban Dontol L066 | 14270/14275/14281 | - |
| A195 | V040 | Dontol → kembali menatap tanpa duduk lagi → Bu Sari | menoleh Raka, berdiri | kembalikan pandangan ke Bu Sari; tetap berdiri, tidak duduk | kontak kaki-lantai (tetap berdiri); jari-buku kecil | berdiri menatap Bu Sari | TIDAK duduk; jawaban L066 sambil berdiri | visual-only di antara interupsi Raka L065 dan jawaban Dontol L066 | 14281/14293/14305 | - |

- **L066** (DIALOG Dontol, segmen timing idx 65, 475.82–483.38 dtk, frame 14275–14501) anchor visual: V040 berlanjut/hold (tanpa aksi baru) — "Betul, sudah tidak dipakai. Tapi kiriman sebelum agen pindah tercatat di kode lama, jadi harus ikut dihitung."

#### V041 (B06) frame 14501–14608 · voice_anchor: grafik gabungan terbaca sebelum Nadia menjelaskan L067

> VISUAL asli: Nadia menekan tombol di laptopnya, layar presentasi menampilkan grafik gabungan dengan tulisan terbaca jelas: judul "Agen Sukamaju, September-November", dua bagian batang "AGN-SKM-01: 430 paket" dan "AGN-SKM-02: 380 paket", total "810 paket" yang melewati garis "batas sewa 750 paket", kamera menahan tulisan-tulisan itu sampai terbaca jelas, Bu Sari mencondongkan badan membaca layar, Raka terdiam menatap grafik itu.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A196 | V041 | Nadia → menekan tombol → laptopnya yang terbuka di depannya | duduk sebelah Dontol siap laptop (V039) | jari menekan tombol laptop | kontak jari-tombol laptop Nadia | tombol tertekan | pemicu layar gabungan; bukan layar berubah sendiri | grafik gabungan terbaca sebelum Nadia menjelaskan L067 | 14501/14507/14513 | - |
| A197 | V041 | Layar presentasi → menampilkan grafik gabungan terbaca jelas → judul/dua bagian batang/total/garis batas | layar masih kosong (V038) | grafik gabungan tampil: judul "Agen Sukamaju, September-November", "AGN-SKM-01: 430 paket", "AGN-SKM-02: 380 paket", total "810 paket" melewati garis "batas sewa 750 paket" | none (teks/grafik layar) | grafik gabungan tampil penuh | teks/angka persis; 810 melewati 750 terlihat | grafik gabungan terbaca sebelum Nadia menjelaskan L067 | 14513/14531/14549 | - |
| A198 | V041 | Kamera → menahan tulisan sampai terbaca jelas → layar grafik gabungan | framing ruang rapat | hold/glide menahan tulisan grafik sampai terbaca jelas | none | tulisan grafik terbaca jelas | terbaca sebelum reaksi/penjelasan penuh L067 | grafik gabungan terbaca sebelum Nadia menjelaskan L067 | 14549/14566/14584 | - |
| A199 | V041 | Bu Sari → mencondongkan badan membaca → layar grafik gabungan | duduk kepala meja | condongkan badan ke arah layar membaca grafik | kontak duduk: badan-kursi kepala meja | condong membaca layar | reaksi sesudah grafik tampil | grafik gabungan terbaca sebelum Nadia menjelaskan L067 | 14584/14596/14608 | sim |
| A200 | V041 | Raka → terdiam menatap → grafik gabungan itu | duduk sisi kiri, tangan terlipat (V039) | terdiam, pandangan terkunci ke grafik | none | terdiam menatap grafik | simultan Bu Sari membaca | grafik gabungan terbaca sebelum Nadia menjelaskan L067 | 14584/14596/14608 | sim |

- **L067** (DIALOG Nadia, segmen timing idx 66, 483.93–491.35 dtk, frame 14518–14740) anchor visual: V041 berlanjut/hold (tanpa aksi baru) — "Ini gabungannya, Bu, 810 paket dalam tiga bulan yang sama. Buku agennya juga sudah kami cocokkan kemarin sore."

#### V042 (B06) frame 14740–14916 · voice_anchor: dialog Bu Sari L068 di atas pembacaan ulang/ menoleh Raka

> VISUAL asli: Bu Sari membaca layar sekali lagi, lalu menoleh ke Raka, rekan-rekan kantor saling pandang tanpa bicara.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A201 | V042 | Bu Sari → membaca layar sekali lagi → layar grafik gabungan | condong membaca layar (V041) | baca ulang grafik 430+380=810 melewati 750 | none | selesai membaca ulang | sebelum menoleh Raka | dialog Bu Sari L068 di atas pembacaan ulang/ menoleh Raka | 14740/14784/14828 | - |
| A202 | V042 | Bu Sari → menoleh → Raka | membaca layar | putar kepala menoleh ke Raka | none | menoleh ke Raka | pemicu pertanyaan L068 ke Raka | dialog Bu Sari L068 di atas pembacaan ulang/ menoleh Raka | 14828/14850/14872 | - |
| A203 | V042 | Rekan kantor (extra kelompok) → saling pandang tanpa bicara → satu sama lain | duduk mengelilingi meja | bertukar pandang diam, tanpa dialog | none | saling pandang diam | simultan; extra tetap tanpa dialog | dialog Bu Sari L068 di atas pembacaan ulang/ menoleh Raka | 14872/14894/14916 | sim |

- **L068** (DIALOG Bu Sari, segmen timing idx 67, 491.90–497.19 dtk, frame 14757–14916) anchor visual: V042 berlanjut/hold (tanpa aksi baru) — "Kalau digabung, jumlahnya lewat batas sewa. Kenapa kode lamanya bisa tertinggal?"

#### V043 (B06) frame 14916–15051 · voice_anchor: dialog Raka L069 sesudah menutup laptop lagi/menatap Bu Sari canggung

> VISUAL asli: Raka membuka laptopnya yang sejak awal rapat tergeletak tertutup di meja depannya, melihat layar sebentar, lalu menutupnya lagi dan menatap Bu Sari dengan canggung.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A204 | V043 | Raka → membuka laptopnya → laptop yang sejak awal rapat tergeletak tertutup di meja depannya | duduk sisi kiri; laptop tertutup di meja depan (V038) | reach tutup laptop -> buka layar laptop | kontak tangan-tutup layar laptop Raka | laptop Raka terbuka di meja depannya | laptop yang sama state V038 | dialog Raka L069 sesudah menutup laptop lagi/menatap Bu Sari canggung | 14916/14938/14961 | - |
| A205 | V043 | Raka → melihat layar sebentar → layar laptopnya | laptop baru terbuka | pandangan ke layar laptop sebentar | none | melihat layar laptop | sebelum menutup lagi | dialog Raka L069 sesudah menutup laptop lagi/menatap Bu Sari canggung | 14961/14972/14983 | - |
| A206 | V043 | Raka → menutup lagi laptopnya → laptopnya | laptop terbuka di meja depan | turunkan tutup layar sampai tertutup lagi | kontak tangan-tutup layar; tutup-alas laptop | laptop Raka tertutup lagi di meja depannya | buka->lihat->tutup berurutan, tidak dilompati | dialog Raka L069 sesudah menutup laptop lagi/menatap Bu Sari canggung | 14983/15005/15028 | - |
| A207 | V043 | Raka → menatap canggung → Bu Sari | menutup laptop lagi | angkat pandangan menatap Bu Sari canggung | none | menatap Bu Sari canggung | sebelum/selama mengaku L069 | dialog Raka L069 sesudah menutup laptop lagi/menatap Bu Sari canggung | 15028/15039/15051 | - |

- **L069** (DIALOG Raka, segmen timing idx 68, 497.74–501.68 dtk, frame 14932–15051) anchor visual: V043 berlanjut/hold (tanpa aksi baru) — "Saya tarik dari data kantor, Bu. Saya kira datanya sudah lengkap."

#### V044 (B06) frame 15051–15127 · voice_anchor: visual-only sebelum keputusan Bu Sari L070

> VISUAL asli: Bu Sari mengangguk pelan, menatap Dontol yang masih berdiri memegang buku kecilnya, lalu menatap Raka dan Nadia bergantian.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A208 | V044 | Bu Sari → mengangguk pelan → ruangan/Dontol | menoleh Raka (V042) | angguk pelan | none | selesai mengangguk pelan | sebelum keputusan | visual-only sebelum keputusan Bu Sari L070 | 15051/15060/15070 | - |
| A209 | V044 | Bu Sari → menatap → Dontol yang masih berdiri memegang buku kecilnya | mengangguk pelan | pandangan ke Dontol berdiri memegang buku | none | menatap Dontol berdiri | Dontol belum duduk (baru V046) | visual-only sebelum keputusan Bu Sari L070 | 15070/15079/15089 | - |
| A210 | V044 | Bu Sari → menatap bergantian → Raka dan Nadia | menatap Dontol | pandangan berpindah Raka -> Nadia bergantian | none | menatap Raka/Nadia bergantian | urutan bergantian terlihat sebelum L070-L071 | visual-only sebelum keputusan Bu Sari L070 | 15089/15108/15127 | - |

- **L070** (DIALOG Bu Sari, segmen timing idx 69, 502.23–509.95 dtk, frame 15067–15299) anchor visual: V044 berlanjut/hold (tanpa aksi baru) — "Saya putuskan sekarang, agen tetap buka dan tidak ditutup Jumat ini. Laporan bulan depan harus pakai data gabungan."

- **L071** (DIALOG Bu Sari, segmen timing idx 70, 510.40–518.03 dtk, frame 15312–15541) anchor visual: V044 berlanjut/hold (tanpa aksi baru) — "Raka, Dontol, kalian berdua perbaiki datanya minggu ini. Bulan depan Dontol yang presentasikan laporan agennya."

#### V045 (B06) frame 15541–15890 · voice_anchor: L072 narasi agen selamat di atas reaksi kaget

> VISUAL asli: Dontol dan Raka saling pandang kaget, Nadia menahan senyum di sebelah Dontol.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A211 | V045 | Dontol dan Raka → saling pandang kaget → satu sama lain | Dontol berdiri memegang buku; Raka duduk sisi kiri laptop tertutup | bertukar pandang kaget sesudah penugasan L071 | none | saling pandang kaget | reaksi sesudah L071, bukan sebelumnya | L072 narasi agen selamat di atas reaksi kaget | 15541/15715/15890 | sim |
| A212 | V045 | Nadia → menahan senyum → di sebelah Dontol | duduk sebelah Dontol laptop terbuka | tahan senyum di sebelah Dontol | none | menahan senyum | simultan pandang kaget | L072 narasi agen selamat di atas reaksi kaget | 15541/15715/15890 | sim |

- **L072** (NARASI, segmen timing idx 71, 518.58–529.67 dtk, frame 15558–15890) anchor visual: V045 berlanjut/hold (tanpa aksi baru) — "Agennya selamat, tapi aku tidak lolos begitu saja. Bulan depan aku harus berdiri lagi di depan ruangan ini, dan kali ini semua orang sudah menunggu aku bicara."

#### V046 (B06) frame 15890–16132 · voice_anchor: L073 narasi duduk lagi di atas aksi duduk

> VISUAL asli: Dontol duduk lagi pelan-pelan, meletakkan buku kecilnya di meja, tangannya masih gemetar sedikit, Nadia tersenyum kecil di sebelahnya.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A213 | V046 | Dontol → duduk lagi pelan-pelan → kursinya di meja rapat | berdiri memegang buku kecil sejak V039 | turun duduk pelan-pelan ke kursinya | kontak duduk: badan-kursi; kaki-lantai | duduk lagi di kursinya | mengakhiri berdiri V039-V045 | L073 narasi duduk lagi di atas aksi duduk | 15890/15950/16011 | - |
| A214 | V046 | Dontol → meletakkan buku kecilnya → di meja | buku kecil di tangan saat duduk | letakkan buku kecil di meja depannya -> lepas | kontak buku kecil-permukaan meja | buku kecil di meja depan Dontol | diambil/ditutup V048 | L073 narasi duduk lagi di atas aksi duduk | 16011/16051/16091 | - |
| A215 | V046 | Tangan Dontol → masih gemetar sedikit → di meja/dekat buku | meletakkan buku | tangan gemetar sedikit sesudah meletakkan buku | none/kontak ringan tangan-meja | tangan gemetar sedikit | getar sama motif V039, kini sesudah lega | L073 narasi duduk lagi di atas aksi duduk | 16091/16111/16132 | sim |
| A216 | V046 | Nadia → tersenyum kecil → di sebelah Dontol | menahan senyum (V045), duduk sebelah Dontol | senyum kecil terlepas | none | tersenyum kecil di sebelah Dontol | simultan Dontol duduk | L073 narasi duduk lagi di atas aksi duduk | 16091/16111/16132 | sim |

- **L073** (NARASI, segmen timing idx 72, 530.12–537.72 dtk, frame 15904–16132) anchor visual: V046 berlanjut/hold (tanpa aksi baru) — "Aku duduk lagi pelan-pelan. Tanganku masih gemetar, tapi kali ini bukan karena aku tidak tahu harus bilang apa."

#### V047 (B06) frame 16009–16178 · voice_anchor: visual-only; Raka minta maaf L074 sesudah menepuk bahu/berhenti di samping Dontol

> VISUAL asli: Raka berdiri, berjalan memutari ujung meja dan berhenti di samping kursi Dontol, menepuk bahu Dontol sekali dengan canggung, Dontol menoleh ke Raka.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A217 | V047 | Raka → berdiri → dari kursinya sisi kiri meja | duduk sisi kiri, laptop tertutup di meja depan | bangkit berdiri dari kursi | kontak kaki-lantai; lepas kontak duduk | berdiri di sisi kiri meja | awal jalan memutari meja | visual-only; Raka minta maaf L074 sesudah menepuk bahu/berhenti di samping Dontol | 16009/16016/16024 | - |
| A218 | V047 | Raka → berjalan memutari ujung meja → ujung meja rapat menuju kursi Dontol | berdiri sisi kiri meja | berjalan memutari ujung meja (lintasan mengelilingi ujung, bukan menembus meja) menuju sisi Dontol | kontak kaki-lantai bergantian sepanjang lintasan memutari ujung meja | tiba di sisi kursi Dontol | WAJIB jalan memutari ujung meja terlihat penuh | visual-only; Raka minta maaf L074 sesudah menepuk bahu/berhenti di samping Dontol | 16024/16070/16117 | - |
| A219 | V047 | Raka → berhenti → di samping kursi Dontol | berjalan memutari ujung meja | langkah berhenti di samping kursi Dontol yang duduk | kontak kedua kaki-lantai (berhenti) | berdiri di samping kursi Dontol | titik berhenti samping kursi wajib | visual-only; Raka minta maaf L074 sesudah menepuk bahu/berhenti di samping Dontol | 16117/16124/16132 | - |
| A220 | V047 | Raka → menepuk bahu sekali canggung → bahu Dontol | berdiri di samping kursi Dontol | angkat tangan -> tepuk bahu Dontol sekali canggung -> tangan lepas | kontak telapak tangan-bahu Dontol (satu kali) | tangan lepas dari bahu Dontol | sekali saja, bukan berulang | visual-only; Raka minta maaf L074 sesudah menepuk bahu/berhenti di samping Dontol | 16132/16147/16163 | - |
| A221 | V047 | Dontol → menoleh → Raka | duduk, buku di meja, tangan gemetar (V046) | putar kepala menoleh ke Raka di samping kursinya | none | menoleh ke Raka | sesudah tepukan bahu, sebelum maaf L074 | visual-only; Raka minta maaf L074 sesudah menepuk bahu/berhenti di samping Dontol | 16163/16170/16178 | - |

- **L074** (DIALOG Raka, segmen timing idx 73, 538.27–542.65 dtk, frame 16148–16280) anchor visual: V047 berlanjut/hold (tanpa aksi baru) — "Tol, di rapat Senin aku kelewatan ngomongnya. Maaf, ya."

- **L075** (DIALOG Dontol, segmen timing idx 74, 543.20–547.25 dtk, frame 16296–16418) anchor visual: V047 berlanjut/hold (tanpa aksi baru) — "Tidak apa-apa. Aku juga memang lama kalau disuruh jawab langsung."

#### V048 (B06) frame 16418–16636 · voice_anchor: L076 narasi Raka cepat/Dontol menulis di atas pembubaran rapat

> VISUAL asli: Raka tertawa kecil dan kembali ke kursinya, rekan-rekan kantor mulai berdiri dan keluar ruangan, Dontol menutup buku tulis kecil sampul cokelatnya dan memasukkannya ke saku kemeja, Nadia menutup laptopnya di sebelahnya.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A222 | V048 | Raka → tertawa kecil → Dontol/ruangan | berdiri di samping kursi Dontol sesudah maaf | tawa kecil | none | tertawa kecil | sesudah jawaban Dontol L075 | L076 narasi Raka cepat/Dontol menulis di atas pembubaran rapat | 16418/16427/16437 | - |
| A223 | V048 | Raka → kembali berjalan → kursinya sisi kiri meja | berdiri di samping kursi Dontol | berjalan kembali ke kursinya (lintasan balik mengelilingi meja) | kontak kaki-lantai bergantian sepanjang jalan kembali | tiba di kursinya | WAJIB jalan kembali terlihat; tidak teleport ke kursi | L076 narasi Raka cepat/Dontol menulis di atas pembubaran rapat | 16437/16467/16497 | - |
| A224 | V048 | Rekan kantor (extra kelompok) → mulai berdiri dan keluar ruangan berjalan → pintu keluar ruang rapat | duduk mengelilingi meja | berdiri dari kursi -> berjalan keluar ruangan | kontak kaki-lantai sepanjang jalan keluar; lepas kontak duduk | keluar ruangan | WAJIB jalan keluar terlihat; simultan aksi Dontol/Nadia | L076 narasi Raka cepat/Dontol menulis di atas pembubaran rapat | 16497/16527/16557 | sim |
| A225 | V048 | Dontol → menutup buku tulis kecil sampul cokelatnya → buku kecil di meja depannya | duduk; buku kecil di meja (V046) | ambil/pegang buku di meja -> tutup sampulnya | kontak tangan-sampul buku kecil | buku kecil tertutup di tangan Dontol | buku yang sama V046 | L076 narasi Raka cepat/Dontol menulis di atas pembubaran rapat | 16497/16527/16557 | sim |
| A226 | V048 | Dontol → memasukkan buku ke saku kemeja → saku kemejanya | buku tertutup di tangan | masukkan buku ke saku kemeja -> lepas | kontak buku-mulut saku kemeja | buku kecil di saku kemeja Dontol | state saku dibawa ke Beat 7 (di tangan V049 antar-beat sebulan) | L076 narasi Raka cepat/Dontol menulis di atas pembubaran rapat | 16557/16576/16596 | - |
| A227 | V048 | Nadia → menutup laptopnya → laptop terbuka di sebelah Dontol | duduk sebelah Dontol laptop terbuka sejak V038 | turunkan tutup layar laptop sampai tertutup | kontak tangan-tutup layar laptop Nadia; tutup-alas | laptop Nadia tertutup | simultan pembubaran; laptop sama Beat 4/5/6 | L076 narasi Raka cepat/Dontol menulis di atas pembubaran rapat | 16596/16616/16636 | sim |

- **L076** (NARASI, segmen timing idx 75, 547.80–554.53 dtk, frame 16434–16636) anchor visual: V048 berlanjut/hold (tanpa aksi baru) — "Raka tetap paling cepat bicara di kantor kami. Aku tetap menulis dulu di buku kecilku sebelum berani menjawab."

### B07 — BEAT 7 — Kantor pengiriman, ruang rapat, sebulan kemudian


#### V049 (B07) frame 16636–16933 · voice_anchor: transisi ruang 3 detik gap sebelum L077 + L077 narasi sebulan kemudian; semua menunggu sebelum L078

> VISUAL asli: Transisi masuk: pindah waktu, ruang 3 detik — sebulan kemudian di ruang rapat yang sama, Bu Sari duduk di kepala meja, Raka dan Nadia duduk di sisi meja, rekan-rekan kantor duduk mengelilingi meja sebagai extra kelompok, Dontol berdiri di depan ruangan memegang buku tulis kecil sampul cokelatnya, semua menoleh ke Dontol dan menunggu tanpa bicara.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A228 | V049 | Ruang rapat sebulan kemudian → establishing transisi pindah waktu → ruang rapat yang sama sebulan kemudian | ruang rapat Rabu Beat 6 | fade/cut pindah waktu -> ruang rapat sama sebulan kemudian terungkap | none | ruang rapat sebulan kemudian | cut hanya pindah waktu | transisi ruang 3 detik gap sebelum L077 + L077 narasi sebulan kemudian; semua menunggu sebelum L078 | 16636/16695/16755 | - |
| A229 | V049 | Bu Sari → duduk (state awal) → kepala meja | di ruang rapat | duduk di kepala meja | kontak duduk: badan-kursi kepala meja | duduk kepala meja | posisi konsisten | transisi ruang 3 detik gap sebelum L077 + L077 narasi sebulan kemudian; semua menunggu sebelum L078 | 16755/16784/16814 | est |
| A230 | V049 | Raka dan Nadia → duduk (state awal) → sisi meja | di ruang rapat | Raka dan Nadia duduk di sisi meja | kontak duduk: badan-kursi masing-masing | duduk di sisi meja | Nadia laptopnya ada untuk ditutup V052; Raka menunggu V050 | transisi ruang 3 detik gap sebelum L077 + L077 narasi sebulan kemudian; semua menunggu sebelum L078 | 16755/16784/16814 | est |
| A231 | V049 | Rekan kantor (extra kelompok) → duduk (state awal) → mengelilingi meja | di ruang rapat | duduk mengelilingi meja sebagai kelompok | kontak duduk: badan-kursi masing-masing | duduk mengelilingi meja | keluar satu-satu V052 | transisi ruang 3 detik gap sebelum L077 + L077 narasi sebulan kemudian; semua menunggu sebelum L078 | 16755/16784/16814 | est |
| A232 | V049 | Dontol → berdiri di depan ruangan memegang buku kecil cokelat (state awal) → depan ruangan rapat | di depan ruangan | berdiri di depan ruangan memegang buku tulis kecil sampul cokelatnya | kontak kaki-lantai depan ruangan; jari-buku kecil | berdiri depan ruangan memegang buku | berbeda Beat 6 awal duduk; kini presenter | transisi ruang 3 detik gap sebelum L077 + L077 narasi sebulan kemudian; semua menunggu sebelum L078 | 16755/16784/16814 | est |
| A233 | V049 | Semua tokoh → menoleh menunggu tanpa bicara → Dontol di depan ruangan | duduk di meja/kepala meja | semua menoleh ke Dontol dan menunggu tanpa bicara | none | menoleh menunggu Dontol diam | keheningan menunggu wajib sebelum L078 | transisi ruang 3 detik gap sebelum L077 + L077 narasi sebulan kemudian; semua menunggu sebelum L078 | 16814/16873/16933 | - |

- **L077** (NARASI, segmen timing idx 76, 557.53–563.89 dtk, frame 16726–16917) anchor visual: V049 establishing — "Sebulan kemudian, aku berdiri lagi di ruangan yang sama buat presentasikan laporan agen Sukamaju."

- **L078** (DIALOG Bu Sari, segmen timing idx 77, 564.44–567.93 dtk, frame 16933–17038) anchor visual: V049 berlanjut/hold (tanpa aksi baru) — "Dontol, bulan ini agen Sukamaju bagaimana?"

#### V050 (B07) frame 17038–17114 · voice_anchor: visual-only; Dontol menjawab L079 sesudah menulis/mengangkat kepala

> VISUAL asli: Dontol membuka buku kecilnya, menulis sebentar, lalu mengangkat kepala dan menatap Bu Sari. Raka diam menunggu di kursinya, tidak menyela, dan rekan-rekan kantor ikut diam mendengarkan.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A234 | V050 | Dontol → membuka buku kecilnya → buku kecil di tangannya di depan ruangan | berdiri depan ruangan memegang buku tertutup (V049) | buka sampul/halaman buku kecil | kontak jari-halaman buku kecil | buku kecil terbuka | sebelum menulis sebentar | visual-only; Dontol menjawab L079 sesudah menulis/mengangkat kepala | 17038/17045/17053 | - |
| A235 | V050 | Dontol → menulis sebentar → di buku kecilnya | buku terbuka di tangan depan ruangan | gerakan menulis sebentar di buku (pulpen di tangan; asal pulpen tidak ditulis di Beat 7 -> jangan tampilkan pengambilan baru, pulpen sudah di tangan bersama buku sejak establishing) | kontak ujung pulpen-halaman buku kecil; jari-buku | selesai menulis sebentar | menulis dulu baru menjawab: urutan inti pepatah | visual-only; Dontol menjawab L079 sesudah menulis/mengangkat kepala | 17053/17068/17084 | - |
| A236 | V050 | Dontol → mengangkat kepala dan menatap → Bu Sari | menulis di buku, kepala menunduk | angkat kepala -> tatap Bu Sari | none | menatap Bu Sari siap menjawab | sebelum L079 | visual-only; Dontol menjawab L079 sesudah menulis/mengangkat kepala | 17084/17091/17099 | - |
| A237 | V050 | Raka → diam menunggu di kursinya, tidak menyela → Dontol | duduk sisi meja (V049) | tetap duduk diam menunggu, tidak menyela selama Dontol menulis/menjawab | kontak duduk: badan-kursi | duduk diam menunggu | kontras Beat 1; simultan menulis Dontol | visual-only; Dontol menjawab L079 sesudah menulis/mengangkat kepala | 17099/17106/17114 | sim |
| A238 | V050 | Rekan kantor (extra kelompok) → ikut diam mendengarkan → Dontol | duduk mengelilingi meja | diam mendengarkan, tanpa tawa/selaan | none | diam mendengarkan | simultan; tidak ada tawa Beat 7 ini | visual-only; Dontol menjawab L079 sesudah menulis/mengangkat kepala | 17099/17106/17114 | sim |

- **L079** (DIALOG Dontol, segmen timing idx 78, 568.48–573.68 dtk, frame 17054–17210) anchor visual: V050 berlanjut/hold (tanpa aksi baru) — "Bulan ini datanya sudah gabungan, Bu, dan jumlahnya tetap lewat batas sewanya."

- **L080** (DIALOG Raka, segmen timing idx 79, 574.23–579.99 dtk, frame 17227–17400) anchor visual: V050 berlanjut/hold (tanpa aksi baru) — "Datanya sudah aku cek bareng Dontol kemarin, Bu. Kali ini tidak ada kode yang tertinggal."

#### V051 (B07) frame 17400–17943 · voice_anchor: L081-L083 narasi menunggu + pepatah "Tong kosong nyaring bunyinya" di atas reaksi lega

> VISUAL asli: Bu Sari mengangguk, Raka menoleh ke Dontol dan mengangguk sekali, Dontol menutup buku kecilnya pelan-pelan dan tersenyum lega.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A239 | V051 | Bu Sari → mengangguk → Dontol/Raka | duduk kepala meja | angguk sesudah laporan L079-L080 | none | selesai mengangguk | sesudah Raka membenarkan L080 | L081-L083 narasi menunggu + pepatah "Tong kosong nyaring bunyinya" di atas reaksi lega | 17400/17445/17490 | - |
| A240 | V051 | Raka → menoleh dan mengangguk sekali → Dontol | duduk sisi meja diam menunggu (V050) | menoleh ke Dontol -> angguk sekali | none | menatap Dontol, selesai angguk sekali | sekali saja | L081-L083 narasi menunggu + pepatah "Tong kosong nyaring bunyinya" di atas reaksi lega | 17490/17580/17671 | - |
| A241 | V051 | Dontol → menutup buku kecilnya pelan-pelan → buku kecil terbuka di tangannya | berdiri depan ruangan, buku terbuka sesudah menulis V050 | tutup buku pelan-pelan sampai rapat | kontak tangan-sampul buku kecil | buku kecil tertutup di tangan Dontol | ditutup lagi final di V052 sesudah tepukan Raka (naskah menulis menutup dua kali: V051 dan V052; staging: V051 tutup pelan, V052 pastikan tertutup sebelum saku) | L081-L083 narasi menunggu + pepatah "Tong kosong nyaring bunyinya" di atas reaksi lega | 17671/17761/17852 | - |
| A242 | V051 | Dontol → tersenyum lega → ruangan/Bu Sari | menutup buku pelan | senyum lega | none | tersenyum lega | di bawah narasi pepatah L083 | L081-L083 narasi menunggu + pepatah "Tong kosong nyaring bunyinya" di atas reaksi lega | 17852/17897/17943 | - |

- **L081** (NARASI, segmen timing idx 80, 580.54–589.58 dtk, frame 17416–17687) anchor visual: V051 berlanjut/hold (tanpa aksi baru) — "Raka masih bicara paling cepat di kantor kami, tapi pagi itu dia menunggu sampai aku selesai bicara, dan tidak ada satu orang pun yang ketawa."

- **L082** (NARASI, segmen timing idx 81, 590.03–595.75 dtk, frame 17701–17872) anchor visual: V051 berlanjut/hold (tanpa aksi baru) — "Aku tetap menulis dulu sebelum menjawab, karena memang begitu caraku memastikan jawabanku benar."

- **L083** (NARASI, segmen timing idx 82, 596.20–598.10 dtk, frame 17886–17943) anchor visual: V051 berlanjut/hold (tanpa aksi baru) — "Tong kosong nyaring bunyinya."

#### V052 (B07) frame 17943–19999 · voice_anchor: L084-L089 narasi penutup+CTA; tokoh beraksi kontinu selama narasi penutup (Blocker B-05: rentang 68,07 detik)

> VISUAL asli: Rapat selesai, rekan-rekan kantor berdiri dan keluar ruangan satu-satu, Nadia menutup laptopnya, Bu Sari mengumpulkan berkas di depannya, Raka berjalan ke samping Dontol dan menepuk bahunya sekali, Dontol tersenyum, menutup buku tulis kecil sampul cokelatnya, lalu memasukkan buku itu ke saku kemejanya sambil tetap berjalan keluar ruangan bareng Raka dan Nadia, tokoh-tokoh tetap beraksi kontinu selama narasi penutup.

| ID | source | actor → verb → target | start_state | ordered_steps | contact | end_state | continuity | voice_anchor | frame_window mulai/kontak/selesai | sim |
|---|---|---|---|---|---|---|---|---|---|---|
| A243 | V052 | Rekan kantor (extra kelompok) → berdiri dan keluar ruangan satu-satu berjalan → pintu keluar ruang rapat | duduk mengelilingi meja (V049/V050) | berdiri satu-satu berurutan -> berjalan keluar ruangan satu-satu, tersebar kontinu selama narasi penutup agar ruangan tidak kosong mendadak di awal CTA | kontak kaki-lantai tiap rekan sepanjang jalan keluar; lepas kontak duduk berurutan | keluar ruangan satu-satu | WAJIB jalan keluar satu-satu terlihat; bukan hilang serentak | L084-L089 narasi penutup+CTA; tokoh beraksi kontinu selama narasi penutup (Blocker B-05: rentang 68,07 detik) | 17943/18236/18530 | exit |
| A244 | V052 | Nadia → menutup laptopnya → laptopnya di sisi meja | duduk sisi meja, laptop terbuka | turunkan tutup layar laptop sampai tertutup | kontak tangan-tutup layar laptop Nadia; tutup-alas | laptop Nadia tertutup | sebelum berjalan keluar bersama | L084-L089 narasi penutup+CTA; tokoh beraksi kontinu selama narasi penutup (Blocker B-05: rentang 68,07 detik) | 18530/18628/18726 | prep |
| A245 | V052 | Bu Sari → mengumpulkan berkas di depannya → berkas di meja di depan Bu Sari | duduk kepala meja, berkas tersebar di depannya | kumpulkan berkas di depannya menjadi satu tumpukan/genggaman | kontak tangan-berkas di permukaan meja | berkas terkumpul di depan Bu Sari | berkas hanya di aksi ini; jangan inventarisasi isi berkas | L084-L089 narasi penutup+CTA; tokoh beraksi kontinu selama narasi penutup (Blocker B-05: rentang 68,07 detik) | 18530/18628/18726 | prep |
| A246 | V052 | Raka → berjalan ke samping Dontol → samping Dontol di depan ruangan | duduk sisi meja (V051 menoleh/angguk) | bangkit -> berjalan ke samping Dontol di depan ruangan | kontak kaki-lantai sepanjang jalan ke samping Dontol | berdiri di samping Dontol | WAJIB jalan terlihat; lintasan dari kursi sisi meja ke depan ruangan | L084-L089 narasi penutup+CTA; tokoh beraksi kontinu selama narasi penutup (Blocker B-05: rentang 68,07 detik) | 18726/18873/19020 | - |
| A247 | V052 | Raka → menepuk bahu Dontol sekali → bahu Dontol | berdiri di samping Dontol | angkat tangan -> tepuk bahu Dontol sekali -> lepas | kontak telapak tangan-bahu Dontol (satu kali) | tangan lepas dari bahu | sekali; gema V047 tanpa canggung tertulis | L084-L089 narasi penutup+CTA; tokoh beraksi kontinu selama narasi penutup (Blocker B-05: rentang 68,07 detik) | 19020/19117/19215 | - |
| A248 | V052 | Dontol → tersenyum → Raka | berdiri depan ruangan memegang buku tertutup (V051) | senyum membalas tepukan Raka | none | tersenyum | sesudah tepukan | L084-L089 narasi penutup+CTA; tokoh beraksi kontinu selama narasi penutup (Blocker B-05: rentang 68,07 detik) | 19215/19264/19313 | - |
| A249 | V052 | Dontol → menutup buku tulis kecil sampul cokelatnya → buku kecil di tangannya | buku sudah ditutup pelan V051 | pastikan buku tertutup rapat (tekan sampul sampai rapat) sebelum masuk saku | kontak tangan-sampul buku kecil | buku kecil tertutup rapat | pengulangan tutup V051/V052 dicatat apa adanya, bukan aksi buku terbuka lagi tanpa sumber | L084-L089 narasi penutup+CTA; tokoh beraksi kontinu selama narasi penutup (Blocker B-05: rentang 68,07 detik) | 19313/19362/19411 | - |
| A250 | V052 | Dontol → memasukkan buku ke saku kemejanya sambil tetap berjalan keluar bareng Raka dan Nadia → saku kemejanya; pintu keluar ruangan | berdiri samping Raka memegang buku tertutup; Nadia laptop tertutup | mulai berjalan keluar bersama Raka+Nadia -> sambil berjalan masukkan buku ke saku kemeja -> terus berjalan keluar bertiga kontinu sampai akhir narasi L089 | kontak kaki-lantai ketiganya sepanjang jalan keluar; kontak buku-mulut saku kemeja saat memasukkan sambil berjalan | Dontol+Raka+Nadia berjalan keluar bersama, buku di saku kemeja Dontol | WAJIB jalan keluar bertiga terlihat dan kontinu selama CTA; memasukkan buku SAMBIL berjalan, bukan berhenti dulu | L084-L089 narasi penutup+CTA; tokoh beraksi kontinu selama narasi penutup (Blocker B-05: rentang 68,07 detik) | 19411/19705/19999 | - |

- **L084** (NARASI, segmen timing idx 83, 598.55–612.44 dtk, frame 17956–18373) anchor visual: V052 keluar kontinu — "Raka memang paling nyaring di ruangan itu, tapi pagi itu datanya yang kosong. Sedangkan aku yang paling lama bicara, bukan karena kepalaku kosong. Aku cuma harus memeriksa jawabanku dulu sebelum berani mengucapkannya."

- **L085** (NARASI, segmen timing idx 84, 612.89–626.99 dtk, frame 18387–18810) anchor visual: V052 keluar kontinu — "Kalau di sekitarmu ada orang yang lama menjawab, jangan langsung kamu cap dia bodoh. Mungkin kepalanya lagi bekerja, tapi mulutnya belum menyusul. Mungkin dia takut salah, karena sekali dia bicara, orang langsung menertawakannya."

- **L086** (NARASI, segmen timing idx 85, 627.44–633.58 dtk, frame 18823–19007) anchor visual: V052 keluar kontinu — "Dia bukan tidak punya jawaban. Dia cuma butuh waktu yang tidak pernah dikasih orang-orang di sekitarnya."

- **L087** (NARASI, segmen timing idx 86, 634.03–646.90 dtk, frame 19021–19407) anchor visual: V052 keluar kontinu — "Besok kalau kamu ketemu orang seperti aku, tunggu sampai dia selesai bicara. Jangan dipotong, jangan diketawain. Kalau dia kelihatan bingung, tanya saja pelan-pelan, \"Kamu mau nulis dulu?\""

- **L088** (NARASI, segmen timing idx 87, 647.35–650.90 dtk, frame 19420–19527) anchor visual: V052 keluar kontinu — "Kadang satu kalimat itu cukup buat bikin dia berani menjawab."

- **L089** (NARASI, segmen timing idx 88, 651.35–666.62 dtk, frame 19540–19999) anchor visual: V052 keluar kontinu sampai frame akhir — "Di sekitarmu, siapa orang yang paling sering dibilang lemot padahal belum tentu dia bodoh? Tulis di komentar. Dan kalau kamu kenal orang yang selalu lama menjawab, kirim cerita ini ke dia. Biar dia tahu, diamnya bukan berarti kosong."

## Cast / blocking ledger

| Beat | Hadir | Posisi relatif & arah hadap | Masuk / keluar | Posisi akhir beat |
|---|---|---|---|---|
| B01 ruang rapat Senin pagi | Bu Sari, Raka, Dontol, rekan kantor (extra) | Bu Sari kepala meja; Raka berdiri sisi kiri layar; Dontol duduk ujung kanan meja; rekan mengelilingi meja; laptop Raka di depan kursi kosong sisi kiri | Semua sudah di ruangan pada V001; akhir: Raka jalan kembali ke kursi sisi kiri, rekan mulai berdiri, Dontol tetap duduk | Dontol duduk, buku+pulpen di saku kemeja; Raka di kursinya, laptop tertutup; rekan berdiri |
| B02 halaman kampung flashback | Dontol kecil, Pak Darma, Bu Lastri, anak-anak kampung (extra) | Karung berjejer di tanah; Dontol kecil di depan karung; Pak Darma di samping karung terakhir; Bu Lastri bangku teras; meja kecil di samping bangku; anak-anak balik pagar | Fade masuk masa SD; anak-anak bubar jalan pergi V012; fade keluar V013 | Dontol kecil memegang buku+pencil menulis; Bu Lastri berdiri di teras tersenyum; anak-anak pergi |
| B03 rumah orang tua Senin malam | Dontol, Pak Darma, Bu Lastri, Dimas | Meja makan: 4 piring+sendok, nasi+lauk tengah, buku agen di samping piring Dimas | Dontol motor berhenti depan rumah, turun, lepas helm, jalan masuk, duduk; yang lain sudah di meja | Semua duduk meja makan; buku+pulpen Dontol kembali saku; buku agen tertutup di samping piring Dimas |
| B04 meja Nadia Selasa pagi | Dontol, Nadia (Raka hanya pesan ponsel L047) | Nadia duduk mejanya laptop terbuka, pulpen di samping laptop; Dontol berdiri di samping meja memegang buku satu tangan | Dontol jalan masuk kantor melewati meja-meja, berhenti samping meja Nadia; akhir jalan kembali ke mejanya sendiri | Dontol pergi ke mejanya, ponsel+buku: ponsel saku, buku di tangan; Nadia tetap duduk bekerja laptop terbuka |
| B05 agen kampung Selasa sore + teras malam | Dimas, Dontol, Nadia, warga antre (extra: pemilik beras, pemilik paket baju, penanya ongkir); lalu Dontol+Bu Lastri di teras | Dimas belakang meja agen; antre depan meja; papan tarif dinding samping; rak paket sisi meja; Dontol+Nadia berhenti sisi meja kosong, laptop Nadia ujung meja | Warga penanya ongkir berbalik pulang tanpa paket; Dontol+Nadia jalan masuk dari pintu; cut malam teras: Bu Lastri jalan keluar pintu bawa teh | Agen: antre berkurang, paket terakhir di rak, buku agen di tengah meja; teras: Dontol+Bu Lastri duduk bangku sebelah, teh di meja kecil, buku dua tangan Dontol |
| B06 ruang rapat Rabu pagi | Bu Sari, Raka, Nadia, Dontol, rekan kantor (extra) | Bu Sari kepala meja; Raka duduk sisi kiri laptop tertutup depannya; Nadia sebelah Dontol laptop terbuka; Dontol awal duduk buku di pangkuan lalu berdiri; layar awal kosong | Semua sudah duduk V038; akhir rekan berdiri keluar, Raka jalan kembali kursinya | Dontol duduk, buku di saku kemeja; Nadia laptop tertutup; Raka kembali kursinya; rekan keluar |
| B07 ruang rapat sebulan kemudian | Bu Sari, Raka, Nadia, Dontol, rekan kantor (extra) | Bu Sari kepala meja; Raka+Nadia sisi meja; rekan mengelilingi; Dontol berdiri depan ruangan memegang buku | Semua menunggu menoleh Dontol; akhir rekan keluar satu-satu, Raka jalan ke samping Dontol, Dontol+Raka+Nadia jalan keluar bareng | Bertiga berjalan keluar kontinu, buku Dontol di saku kemeja; Bu Sari berkas terkumpul; laptop Nadia tertutup |

Tokoh absen yang tidak boleh muncul: Nadia/Raka/Bu Sari tidak ada di B02/B03; Dimas/Pak Darma/Bu Lastri tidak ada di B04/B06/B07; Raka di B04 hanya pesan ponsel, bukan hadir fisik.

## Prop-state ledger

| ID properti | Posisi awal | Perpindahan / pemegang berurutan (sumber V) | Posisi akhir |
|---|---|---|---|
| P01 Buku kecil cokelat Dontol dewasa | Terbuka di meja depan Dontol ujung kanan, pulpen di atasnya (V001) | Ditulis kata Jumat V006 -> ditutup -> saku kemeja V006; dikeluarkan saku meja makan V019 -> dibuka/ditulis -> ditutup -> saku V021; di tangan masuk kantor V022 -> digenggam satu tangan V024 -> erat sampul menekuk V026 -> tetap satu tangan V027-V030; di tangan masuk agen V031 -> dicatat V034 -> ditutup V035; dikeluarkan saku dibaca berulang teras V036 -> dua tangan V037; pangkuan V038 -> berdiri gemetar/dibuka V039 -> di meja V046 -> ditutup/saku V048; di tangan depan ruangan V049 -> dibuka/ditulis V050 -> ditutup pelan V051 -> dipastikan tertutup -> saku sambil jalan keluar V052 | Saku kemeja Dontol sambil berjalan keluar |
| P02 Pulpen Dontol | Tergeletak di atas buku kecil V001 | Diambil+diputar V002 -> menulis Jumat V006 -> saku bersama buku V006; keluar saku V019 menulis -> saku V021; keluar saku mencatat agen V034 -> saku V035; Beat 6/7 tidak ditulis dipakai (B-06) | Saku kemeja (terakhir tertulis V035) |
| P03 Pulpen Bu Sari | Tergeletak meja depan Bu Sari V001 | Diambil V003 -> ketuk meja V003 | Di tangan Bu Sari (tidak ditulis diletakkan lagi) |
| P04 Pulpen Raka | Di tangan kanan Raka sejak awal V001 | Tetap di tangan kanan lipat tangan V004 -> menunjuk grafik V005 | Di tangan kanan Raka Beat 1 (tidak ditulis diletakkan) |
| P05 Pulpen Nadia | Tergeletak meja samping laptop V022 | Diambil V025 -> tunjuk baris 02 lalu 01 V025 -> diletakkan kembali samping laptop V027 | Tergeletak di meja Nadia |
| P06 Layar presentasi | Grafik 380 di bawah garis 750, teks Agen Sukamaju/AGN-SKM-02/September-November V001 | Ditunjuk V005; Beat 6 awal kosong V038 -> grafik gabungan 430+380=810 melewati 750 tampil V041 -> dibaca ulang V042 | Grafik gabungan tampil Beat 6; Beat 7 tidak ditulis |
| P07 Laptop Raka | Terbuka meja depan kursi kosong sisi kiri V001 | Ditutup bunyi keras V006; Beat 6 tertutup di meja depan Raka V038 -> dibuka V043 -> dilihat -> ditutup lagi V043 | Tertutup di meja depan Raka |
| P08 Laptop Nadia | Dibuka di mejanya V022, dua baris 01/430 dan 02/380 V024 | Tetap terbuka meja Nadia V027/V030 (tidak ditutup/berangkat pagi); dibawa masuk agen dibuka ujung meja V031 -> cocokkan V034; Beat 6 terbuka sebelah Dontol V038 -> tombol grafik V041 -> ditutup V048; Beat 7 ditutup V052 | Tertutup, dibawa/bersama Nadia jalan keluar V052 |
| P09 Karung padi berjejer | Berjejer di tanah halaman V007 | Karung terakhir ditepuk V008 -> ditunjuk/dihitung menyusuri V009 -> hitungan selesai karung terakhir V011 | Tetap berjejer di halaman flashback |
| P10 Buku kecil + pensil pendek masa kecil | Tergeletak di meja kecil teras samping bangku Bu Lastri V007 | Diambil Pak Darma V011 -> dibawa jalan kembali -> diserahkan pensil terjepit di sampul -> diterima dua tangan Dontol kecil V011 -> dibuka, pensil diambil, menulis V012 | Di tangan Dontol kecil menulis |
| P11 Motor + helm Dontol | Dikendarai meninggalkan kota V013 | Jalan antar-kecamatan, berhenti depan rumah, Dontol turun, helm dilepas V014 | Motor berhenti depan rumah; helm terlepas di tangan Dontol saat masuk (peletakan helm tidak tertulis, jangan inventarisasi) |
| P12 Piring+sendok x4, nasi+lauk | Piring depan tiap orang, sendok samping tiap piring, nasi+lauk tengah meja V014 | Sendok Dontol/Pak Darma/Bu Lastri diambil+makan V015; sendok Bu Lastri diletakkan samping piring V016; sendok Dontol berhenti di atas piring V018 -> diletakkan samping piring V019 | Sendok Bu Lastri+Dontol di samping piring masing-masing; piring/nasi/lauk tetap di meja |
| P13 Buku besar catatan agen Dimas | Tergeletak samping piring Dimas meja makan V014 | Diambil/dibuka/dibalik V018 -> halaman depan/belakang+catatan pindah terbaca V020 -> ditutup diletakkan kembali samping piring V021; dibawa kembali ke agen antar-beat -> tergeletak belakang meja samping tumpukan paket V031 -> digeser tengah meja V033 -> dibalik/dicocokkan Nadia V034 (430/380+catatan pindah) | Di tengah meja agen sesudah pencocokan |
| P14 Label kosong + paket baju + karung beras + papan tarif + rak | Label tergeletak meja dekat rak, paket bertumpuk sisi meja, papan tarif dinding samping V031 | Karung beras diletakkan meja depan Dimas V031 -> digeser sisi dekat rak V033; paket baju dipegang warga V031 -> diangkat V032 -> ditempeli satu label dari tumpukan V033; papan tarif ditunjuk penanya ongkir V031 lalu ia pulang tanpa paket; paket terakhir ditumpuk ke rak V035 | Label menempel paket baju; karung beras sisi dekat rak; paket terakhir di rak |
| P15 Segelas teh + bangku/meja kecil teras malam | Teh dibawa Bu Lastri keluar pintu V036 | Diletakkan meja kecil samping Dontol V036; Bu Lastri duduk bangku sebelah V037 | Teh di meja kecil samping Dontol |
| P16 Ponsel Dontol | Bergetar di saku kemeja V028 | Dikeluarkan tangan bebas (buku tetap tangan lain) -> pesan Raka terbaca V028 -> jempol berhenti di atas kolom balasan tanpa mengetik V029 -> dimasukkan kembali saku V030 | Di saku, balasan tidak terketik |
| P17 Berkas Bu Sari | Di meja depan Bu Sari Beat 7 akhir | Dikumpulkan V052 | Terkumpul di depan Bu Sari |

Tidak ada properti yang boleh teleport/berganti tangan/muncul/hilang/berubah isi di luar baris V pada ledger ini. Perpindahan antar-beat yang tidak terlihat (buku agen rumah->agen, buku Dontol saku->tangan masuk kantor/agen, laptop Nadia kantor->agen->ruang rapat) terjadi di cut pindah tempat/waktu dan state awal adegan berikutnya tertulis di V pembuka beat itu.


## Daftar aksi jalan / pindah tempat yang wajib ada

Total 22 aksi. Semuanya wajib terlihat bergerak di timeline; menggantinya dengan cut, geser posisi, atau pose diam = aksi hilang.

- A031 (V006, frame 2891–2911): Raka → kembali berjalan → kursi kosongnya di sisi kiri meja
- A046 (V009, frame 3626–3708): Dontol kecil → berjalan pelan menyusuri → jejeran karung padi
- A050 (V009, frame 3770–3831): Dontol kecil → kembali berjalan → karung pertama
- A060 (V011, frame 4336–4380): Pak Darma → berjalan → meja kecil teras di samping bangku Bu Lastri
- A062 (V011, frame 4409–4453): Pak Darma → kembali berjalan → Dontol kecil di karung terakhir
- A069 (V012, frame 4826–4967): Anak-anak kampung (extra) → bubar berjalan pergi → dari balik pagar
- A071 (V013, frame 4985–5012): Dontol dewasa → mengendarai motor meninggalkan kota → jalan keluar kota, sore hari
- A072 (V014, frame 5012–5111): Dontol → mengendarai motor → jalan antar-kecamatan menuju rumah orang tua di kampung
- A076 (V014, frame 5260–5334): Dontol → masuk berjalan → ke dalam rumah orang tua menuju meja makan
- A109 (V022, frame 8150–8258): Dontol → berjalan masuk kantor membawa buku kecilnya → pintu masuk kantor -> area meja kerja
- A110 (V022, frame 8258–8365): Dontol → melewati berjalan → meja-meja kerja
- A143 (V030, frame 10798–10856): Dontol → berjalan kembali → mejanya sendiri
- A153 (V031, frame 11054–11126): Warga penanya ongkir (extra) → berbalik pulang berjalan tanpa membawa paket → meninggalkan agen
- A154 (V031, frame 11126–11234): Dontol → masuk berjalan memegang buku kecil → dari pintu agen ke sisi meja yang kosong
- A155 (V031, frame 11126–11234): Nadia → masuk berjalan membawa laptop → dari pintu agen ke sisi meja yang kosong
- A174 (V036, frame 13221–13356): Bu Lastri → keluar berjalan membawa segelas teh → dari pintu rumah ke meja kecil di samping Dontol
- A218 (V047, frame 16024–16117): Raka → berjalan memutari ujung meja → ujung meja rapat menuju kursi Dontol
- A223 (V048, frame 16437–16497): Raka → kembali berjalan → kursinya sisi kiri meja
- A224 (V048, frame 16497–16557): Rekan kantor (extra kelompok) → mulai berdiri dan keluar ruangan berjalan → pintu keluar ruang rapat
- A243 (V052, frame 17943–18530): Rekan kantor (extra kelompok) → berdiri dan keluar ruangan satu-satu berjalan → pintu keluar ruang rapat
- A246 (V052, frame 18726–19020): Raka → berjalan ke samping Dontol → samping Dontol di depan ruangan
- A250 (V052, frame 19411–19999): Dontol → memasukkan buku ke saku kemejanya sambil tetap berjalan keluar bareng Raka dan Nadia → saku kemejanya; pintu keluar ruangan

## Verdict Gate 5.0 (peta)

- Coverage peta: **100%** — 52/52 VISUAL, seluruh aksi atomik ber-ID Axxx dengan start/contact/end state dan frame_window, 89/89 baris terucap ber-anchor, cast/blocking dan prop-state ledger lengkap.
- Peta ini bukan bukti animasi sudah dibuat. `story.ts` wajib menyimpan hubungan Axxx -> keyframe/pose/prop sesuai Tahap 5.0 E, dan coverage-report kolom "terbukti tampil" baru bisa diisi sesudah render/QC frame.
- Blocker B-01 s.d. B-07 di atas adalah kompresi/ambiguitas timing dari naskah+VO apa adanya; blocker itu tidak menghapus aksi apa pun dari peta, tetapi render yang mengabaikannya (mis. hold teks V001 sesudah L001 selesai, jalan diganti cut, ruangan kosong selama CTA) tidak lolos gate.

