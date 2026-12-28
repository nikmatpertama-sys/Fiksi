# Audit sinkronisasi SFX v17 (Dontol2)

- Aksi diperiksa: **250**; berbunyi (dijadwalkan): **129**; senyap wajar: **121**
- Event SFX dijadwalkan: **275**; aksi berbunyi dengan event tepat di `contact_frame`: **129**
- Gagal/peringatan: **0** (-)
- Loudness: -32.30 LUFS, true peak -6.30 dBFS, durasi 667.133 dtk; SHA256 `b49a9a4dacdeac39ef3abcd005e7526567db74016dd1764add11939e937da5f5`
- v16: 132 event longgar, hanya 36/250 aksi cocok contact ≤0,20 dtk; v17: setiap aksi berbunyi punya event di contact_frame.
- Uji dengar: **belum dilakukan** (tidak ada pemutaran audio di lingkungan ini). Verifikasi = pengukuran sinyal.

| Aksi | Scene | Aktor | Verb | start | contact | end | Event (frame) | Kategori |
|---|---|---|---|---|---|---|---|---|
| A001 | S001 | Bu Sari | duduk (state awal) | 0 | 6 | 13 | - | silent |
| A002 | S001 | Pulpen Bu Sari | tergeletak (state awal) | 0 | 6 | 13 | - | silent |
| A003 | S001 | Raka | berdiri (state awal) | 0 | 6 | 13 | - | silent |
| A004 | S001 | Raka | memegang | 0 | 6 | 13 | 6 | cloth |
| A005 | S001 | Laptop Raka | terbuka (state awal) | 0 | 6 | 13 | - | silent |
| A006 | S001 | Dontol | duduk (state awal) | 0 | 6 | 13 | - | silent |
| A007 | S001 | Pulpen Dontol | tergeletak (state awal) | 0 | 6 | 13 | - | silent |
| A008 | S001 | Rekan kantor (extra kelompok) | duduk (state awal) | 0 | 6 | 13 | - | silent |
| A009 | S001 | Layar presentasi | menampilkan teks terbaca | 13 | 33 | 53 | - | silent |
| A010 | S001 | Kamera | menahan lalu berpindah | 53 | 73 | 93 | - | silent |
| A011 | S001 | Dontol | menunduk | 93 | 106 | 120 | - | silent |
| A012 | S002 | Rekan kantor (extra kelompok) | tertawa | 120 | 142 | 164 | - | silent |
| A013 | S002 | Dontol | tersenyum sebentar | 164 | 175 | 186 | - | silent |
| A014 | S002 | Dontol | senyumnya hilang | 186 | 197 | 208 | - | silent |
| A015 | S002 | Dontol | mengambil | 208 | 230 | 252 | 230 | pick |
| A016 | S002 | Dontol | memutar-mutar | 252 | 296 | 341 | 296 | pen_spin |
| A017 | S003 | Bu Sari | mengambil | 1007 | 1032 | 1057 | 1032 | pick |
| A018 | S003 | Bu Sari | mengetuk pelan | 1057 | 1082 | 1108 | 1082, 1087 | tick |
| A019 | S003 | Rekan kantor + Dontol (ruangan) | tawa berhenti | 1108 | 1120 | 1133 | - | silent |
| A020 | S003 | Semua tokoh di ruangan | menoleh | 1133 | 1171 | 1209 | - | silent |
| A021 | S004 | Dontol | diam | 1396 | 1419 | 1443 | - | silent |
| A022 | S004 | Dontol | melihat | 1443 | 1467 | 1491 | - | silent |
| A023 | S004 | Dontol | melihat | 1491 | 1514 | 1538 | - | silent |
| A024 | S004 | Rekan di sebelah Dontol (extra) | melirik | 1538 | 1550 | 1562 | - | silent |
| A025 | S004 | Raka | melipat tangan menunggu | 1538 | 1550 | 1562 | 1550 | cloth |
| A026 | S005 | Raka | menunjuk | 1744 | 1796 | 1848 | 1796 | tick |
| A027 | S005 | Kamera | mendekat (close-up teks) | 1848 | 1917 | 1986 | - | silent |
| A028 | S005 | Kamera | kembali | 1986 | 2020 | 2055 | - | silent |
| A029 | S006 | Dontol | menulis kata "Jumat" | 2865 | 2880 | 2895 | 2880 | write |
| A030 | S006 | Dontol | tangan berhenti | 2895 | 2898 | 2902 | - | silent |
| A031 | S006 | Raka | kembali berjalan | 2902 | 2912 | 2922 | 2912 | step |
| A032 | S006 | Raka | menutup | 2922 | 2928 | 2934 | 2928 | paper |
| A033 | S006 | Rekan kantor (extra kelompok) | mulai berdiri | 2934 | 2938 | 2942 | 2938 | stand |
| A034 | S006 | Dontol | tetap duduk menatap | 2934 | 2938 | 2942 | - | silent |
| A035 | S006 | Dontol | menutup | 2942 | 2947 | 2952 | 2947 | book_thud |
| A036 | S006 | Dontol | memasukkan | 2952 | 2958 | 2963 | 2958 | pocket |
| A037 | S007 | Gambar ruang rapat | memudar (transisi pindah waktu) | 2963 | 3061 | 3160 | - | silent |
| A038 | S007 | Karung-karung padi | berjejer (state awal) | 3160 | 3193 | 3226 | - | silent |
| A039 | S007 | Dontol kecil | berdiri (state awal) | 3160 | 3193 | 3226 | - | silent |
| A040 | S007 | Pak Darma | berdiri (state awal) | 3160 | 3193 | 3226 | - | silent |
| A041 | S007 | Bu Lastri | duduk (state awal) | 3160 | 3193 | 3226 | - | silent |
| A042 | S007 | Meja kecil teras + buku kecil cokelat + pensil pendek | tergeletak (state awal) | 3160 | 3193 | 3226 | - | silent |
| A043 | S007 | Anak-anak kampung (extra kelompok) | menonton (state awal) | 3160 | 3193 | 3226 | - | silent |
| A044 | S008 | Pak Darma | menepuk | 3226 | 3276 | 3326 | 3276 | pat |
| A045 | S008 | Dontol kecil | menoleh | 3326 | 3375 | 3425 | - | silent |
| A046 | S009 | Dontol kecil | berjalan pelan menyusuri | 3626 | 3667 | 3708 | 3667, 3681, 3695, 3653, 3639 | step |
| A047 | S009 | Dontol kecil | menunjuk satu-satu | 3626 | 3667 | 3708 | - | silent |
| A052 | S009 | Pak Darma | menunggu tanpa menyela | 3626 | 3759 | 3893 | 3759 | default |
| A048 | S009 | Dontol kecil | berhenti | 3708 | 3728 | 3749 | 3728 | scuff |
| A049 | S009 | Dontol kecil | menggeleng kecil | 3749 | 3759 | 3770 | - | silent |
| A050 | S009 | Dontol kecil | kembali berjalan | 3770 | 3800 | 3831 | 3800, 3814, 3828, 3786, 3772 | step |
| A051 | S009 | Dontol kecil | mulai lagi menghitung dari awal | 3831 | 3862 | 3893 | - | silent |
| A053 | S010 | Anak-anak kampung (extra) | tertawa | 3935 | 3965 | 3996 | - | silent |
| A054 | S010 | Dontol kecil | menunduk | 3996 | 4011 | 4027 | - | silent |
| A055 | S010 | Bu Lastri | berdiri | 4027 | 4063 | 4100 | 4063 | stand |
| A056 | S010 | Bu Lastri | menoleh | 4100 | 4130 | 4160 | - | silent |
| A057 | S011 | Dontol kecil | menyelesaikan hitungan | 4263 | 4285 | 4307 | - | silent |
| A058 | S011 | Dontol kecil | menoleh dan mengangguk | 4307 | 4314 | 4322 | - | silent |
| A059 | S011 | Pak Darma | mengangguk balik | 4322 | 4329 | 4336 | - | silent |
| A060 | S011 | Pak Darma | berjalan | 4336 | 4358 | 4380 | 4358, 4372, 4344 | step |
| A061 | S011 | Pak Darma | mengambil | 4380 | 4394 | 4409 | 4394 | book_thud |
| A062 | S011 | Pak Darma | kembali berjalan | 4409 | 4431 | 4453 | 4431, 4445, 4417 | step |
| A063 | S011 | Pak Darma | menyerahkan | 4513 | 4545 | 4580 | 4545 | paper |
| A064 | S011 | Dontol kecil | menerima dengan dua tangan | 4580 | 4615 | 4650 | 4615 | paper |
| A065 | S012 | Dontol kecil | membuka | 4684 | 4731 | 4778 | 4731 | book_open |
| A066 | S012 | Dontol kecil | mengambil | 4778 | 4802 | 4826 | 4802 | book_thud |
| A067 | S012 | Dontol kecil | menulis | 4826 | 4896 | 4967 | 4896 | write |
| A068 | S012 | Bu Lastri | tersenyum | 4826 | 4896 | 4967 | - | silent |
| A069 | S012 | Anak-anak kampung (extra) | bubar berjalan pergi | 4826 | 4896 | 4967 | 4896, 4910, 4924, 4938, 4952, 4966, 4882, 4868, 4854, 4840 | step |
| A070 | S013 | Gambar halaman kampung masa kecil | memudar (transisi pindah waktu) | 4967 | 4985 | 5012 | - | silent |
| A071 | S013 | Dontol dewasa | mengendarai motor meninggalkan kota | 4985 | 4998 | 5012 | 4998 | engine |
| A072 | S014 | Dontol | mengendarai motor | 5012 | 5061 | 5111 | 5061 | engine |
| A073 | S014 | Dontol | berhenti | 5111 | 5136 | 5161 | 5136 | scuff |
| A074 | S014 | Dontol | turun | 5161 | 5185 | 5210 | 5185 | scuff |
| A075 | S014 | Dontol | melepas helm | 5210 | 5235 | 5260 | 5235 | helmet_off |
| A076 | S014 | Dontol | masuk berjalan | 5260 | 5297 | 5334 | 5297, 5311, 5325, 5283, 5269 | step |
| A077 | S014 | Dontol | duduk | 5334 | 5346 | 5359 | 5346 | chair |
| A078 | S014 | Pak Darma, Bu Lastri, Dimas | sudah duduk (state awal) | 5359 | 5371 | 5384 | - | silent |
| A079 | S014 | Piring+sendok x4, nasi+lauk, buku catatan agen Dimas | tergeletak (state awal) | 5359 | 5371 | 5384 | - | silent |
| A080 | S015 | Dontol | mengambil sendok | 5384 | 5469 | 5555 | 5469 | ceramic |
| A081 | S015 | Dontol | mulai makan | 5555 | 5683 | 5812 | 5683, 5705, 5661 | eat |
| A082 | S015 | Pak Darma | makan | 5555 | 5683 | 5812 | 5683, 5705, 5661 | eat |
| A083 | S015 | Bu Lastri | makan | 5555 | 5683 | 5812 | 5683, 5705, 5661 | eat |
| A084 | S015 | Dimas | mencondongkan badan | 5812 | 5897 | 5983 | - | silent |
| A085 | S015 | Pak Darma dan Bu Lastri | ikut menoleh menunggu jawaban | 5983 | 6026 | 6069 | - | silent |
| A086 | S016 | Bu Lastri | meletakkan sendok | 6524 | 6549 | 6575 | 6549 | ceramic |
| A087 | S016 | Bu Lastri | menatap khawatir | 6575 | 6587 | 6600 | - | silent |
| A088 | S016 | Dimas | menunduk | 6575 | 6587 | 6600 | - | silent |
| A089 | S017 | Pak Darma | menyandarkan punggung | 6896 | 6932 | 6969 | 6932 | default |
| A090 | S017 | Pak Darma | bicara tenang sambil menatap | 6969 | 7043 | 7117 | - | silent |
| A091 | S017 | Bu Lastri dan Dimas | mendengarkan | 6969 | 7043 | 7117 | - | silent |
| A092 | S018 | Dimas | mengambil | 7369 | 7402 | 7440 | 7402 | ceramic |
| A093 | S018 | Dimas | membuka | 7440 | 7473 | 7510 | 7473 | book_open |
| A094 | S018 | Dimas | membalik halaman-halaman | 7510 | 7544 | 7580 | 7544 | page |
| A095 | S018 | Dontol | berhenti makan, sendok berhenti | 7580 | 7595 | 7611 | - | silent |
| A096 | S018 | Dontol | menoleh | 7580 | 7595 | 7611 | - | silent |
| A097 | S019 | Dontol | meletakkan sendok | 7612 | 7623 | 7634 | 7623 | ceramic |
| A098 | S019 | Dontol | mengeluarkan | 7634 | 7645 | 7656 | 7645 | write |
| A099 | S019 | Dontol | membuka | 7656 | 7661 | 7667 | 7661 | book_open |
| A100 | S019 | Dontol | menulis sambil menatap | 7667 | 7683 | 7700 | 7683 | write |
| A101 | S020 | Dimas | membalik buku ke halaman-halaman depan | 7700 | 7727 | 7755 | 7727 | page |
| A102 | S020 | Kamera | mendekat, teks terbaca bergantian | 7755 | 7801 | 7848 | - | silent |
| A103 | S020 | Dimas | baru menjawab (penanda urutan) | 7848 | 7857 | 7866 | - | silent |
| A104 | S021 | Dontol | menatap | 7866 | 7901 | 7937 | - | silent |
| A105 | S021 | Dontol | menutup | 7937 | 7954 | 7972 | 7954 | book_thud |
| A106 | S021 | Dontol | memasukkan | 7972 | 8007 | 8043 | 8007 | pocket |
| A107 | S021 | Pak Darma dan Bu Lastri | saling pandang | 8043 | 8096 | 8150 | - | silent |
| A108 | S021 | Dimas | menutup pelan dan meletakkan kembali | 8043 | 8096 | 8150 | 8096 | book_thud |
| A109 | S022 | Dontol | berjalan masuk kantor membawa buku kecilnya | 8150 | 8204 | 8258 | 8204, 8218, 8232, 8246, 8190, 8176, 8162 | step |
| A110 | S022 | Dontol | melewati berjalan | 8258 | 8311 | 8365 | 8311, 8325, 8339, 8353, 8297, 8283, 8269 | step |
| A111 | S022 | Dontol | berhenti | 8365 | 8383 | 8401 | 8383 | scuff |
| A112 | S022 | Nadia | sedang membuka laptop (state/aksi awal) | 8401 | 8437 | 8473 | - | silent |
| A113 | S022 | Pulpen Nadia | tergeletak (state awal) | 8401 | 8437 | 8473 | - | silent |
| A114 | S022 | Nadia | menoleh | 8473 | 8491 | 8509 | - | silent |
| A115 | S023 | Nadia | mengangkat alis | 8766 | 8782 | 8800 | - | silent |
| A116 | S023 | Nadia | memutar kursinya menghadap | 8800 | 8835 | 8870 | 8835 | default |
| A117 | S023 | Nadia | tangan berhenti | 8870 | 8894 | 8920 | - | silent |
| A118 | S024 | Nadia | mengetik | 9042 | 9082 | 9125 | 9082 | key_type |
| A119 | S024 | Dontol | berdiri memegang buku kecil satu tangan | 9042 | 9059 | 9077 | 9059 | cloth |
| A120 | S024 | Kamera | mendekat, dua baris terbaca jelas | 9077 | 9101 | 9125 | - | silent |
| A121 | S024 | Nadia | berhenti mengetik dan menatap layar | 9125 | 9161 | 9200 | - | silent |
| A122 | S025 | Nadia | mengambil | 9463 | 9498 | 9533 | 9498 | pick |
| A123 | S025 | Nadia | menunjuk dengan ujung pulpen | 9533 | 9568 | 9603 | 9568 | pick |
| A124 | S025 | Nadia | menunjuk dengan ujung pulpen | 9603 | 9638 | 9673 | 9638 | pick |
| A125 | S026 | Dontol | diam menatap | 9674 | 9714 | 9754 | - | silent |
| A126 | S026 | Dontol | napas tertahan | 9754 | 9774 | 9795 | - | silent |
| A127 | S026 | Dontol | menggenggam lebih erat sampai sampul menekuk | 9795 | 9835 | 9876 | 9835 | cloth |
| A128 | S026 | Dontol | bahu terangkat tegang | 9876 | 9896 | 9916 | - | silent |
| A129 | S027 | Nadia | meletakkan kembali pulpennya | 9916 | 9948 | 9981 | 9948 | pick |
| A130 | S027 | Nadia | tetap duduk dan kembali menghadap laptop ter | 9981 | 10013 | 10046 | 10013 | chair |
| A131 | S027 | Dontol | mengangguk sambil tetap memegang buku kecil  | 10046 | 10062 | 10079 | 10062 | cloth |
| A132 | S027 | Dontol dan Nadia | belum berangkat (state penahan) | 10046 | 10062 | 10079 | - | silent |
| A133 | S028 | Ponsel Dontol | bergetar | 10080 | 10091 | 10102 | 10091 | vibrate |
| A134 | S028 | Dontol | mengeluarkan ponsel dengan tangan yang bebas | 10102 | 10125 | 10148 | 10125 | phone_pocket |
| A135 | S028 | Kamera | mendekat, pesan terbaca jelas | 10148 | 10194 | 10240 | - | silent |
| A136 | S028 | Nadia | mencondongkan badan ikut membaca | 10240 | 10263 | 10286 | 10263 | phone_pocket |
| A137 | S028 | Dontol | wajah berubah tegang | 10286 | 10297 | 10309 | - | silent |
| A138 | S029 | Dontol | menatap lama | 10309 | 10417 | 10525 | 10417 | phone_pocket |
| A139 | S029 | Dontol | jempol berhenti di atas kolom balasan tanpa  | 10525 | 10597 | 10669 | - | silent |
| A140 | S029 | Nadia | menatap menunggu | 10669 | 10705 | 10741 | - | silent |
| A141 | S030 | Dontol | mengangguk | 10741 | 10750 | 10760 | 10750 | default |
| A142 | S030 | Dontol | memasukkan kembali ponsel | 10760 | 10779 | 10798 | 10779 | pocket |
| A143 | S030 | Dontol | berjalan kembali | 10798 | 10827 | 10856 | 10827, 10841, 10855, 10813, 10799 | step |
| A144 | S030 | Nadia | tetap duduk bekerja, laptop masih terbuka | 10856 | 10865 | 10875 | 10865 | chair |
| A145 | S031 | Agen pengiriman sebelah balai desa sore hari | establishing lokasi (transisi pindah tempat+ | 10875 | 10911 | 10947 | - | silent |
| A146 | S031 | Dimas | berdiri (state awal) | 10947 | 10965 | 10983 | - | silent |
| A147 | S031 | Buku catatan agen Dimas | tergeletak (state awal) | 10947 | 10965 | 10983 | - | silent |
| A148 | S031 | Tumpukan label kosong | tergeletak (state awal) | 10947 | 10965 | 10983 | - | silent |
| A149 | S031 | Paket-paket bertumpuk | bertumpuk (state awal) | 10947 | 10965 | 10983 | - | silent |
| A150 | S031 | Warga paling depan (extra) | meletakkan | 10983 | 11018 | 11054 | 11018 | bag_thump |
| A151 | S031 | Warga berikutnya (extra, pemilik paket baju) | memegang | 10983 | 11018 | 11054 | 11018 | cloth |
| A152 | S031 | Warga berikutnya lagi (extra penanya ongkir) | berdiri di samping dan menunjuk | 10983 | 11018 | 11054 | - | silent |
| A153 | S031 | Warga penanya ongkir (extra) | berbalik pulang berjalan tanpa membawa paket | 11054 | 11090 | 11126 | 11090, 11104, 11118, 11076, 11062 | step |
| A154 | S031 | Dontol | masuk berjalan memegang buku kecil | 11126 | 11180 | 11234 | 11180 | cloth |
| A155 | S031 | Nadia | masuk berjalan membawa laptop | 11126 | 11180 | 11234 | 11180, 11194, 11208, 11222, 11166, 11152, 11138 | step |
| A156 | S031 | Nadia | membuka laptop | 11234 | 11270 | 11306 | 11270 | laptop_open |
| A157 | S032 | Dimas | mengangguk | 11429 | 11454 | 11480 | 11454 | default |
| A158 | S032 | Warga pemilik paket baju (extra) | menoleh sambil mengangkat sedikit paket baju | 11480 | 11508 | 11537 | 11508 | stack |
| A159 | S033 | Dimas | mengangguk | 11538 | 11558 | 11578 | - | silent |
| A160 | S033 | Dimas | mengambil satu label | 11578 | 11618 | 11658 | 11618 | default |
| A161 | S033 | Dimas | menempel label | 11658 | 11698 | 11739 | 11698 | label |
| A162 | S033 | Dimas | menggeser karung beras warga paling depan | 11739 | 11779 | 11819 | 11779 | bag_drag |
| A163 | S033 | Dimas | menggeser buku catatan agen | 11819 | 11879 | 11939 | 11879 | stack |
| A164 | S034 | Nadia | membalik halaman pelan-pelan sambil mencocok | 12094 | 12269 | 12449 | 12269 | page |
| A165 | S034 | Kamera | mendekat, tulisan terbaca bergantian buku=la | 12094 | 12269 | 12449 | - | silent |
| A166 | S034 | Dontol | mengeluarkan pulpen dari saku dan mencatat d | 12171 | 12308 | 12449 | 12308 | write |
| A167 | S034 | Dimas | melayani warga berikutnya | 12450 | 12557 | 12667 | 12557 | default |
| A168 | S035 | Antrean warga (extra kelompok) | mulai berkurang | 12668 | 12714 | 12760 | 12714 | default |
| A169 | S035 | Dimas | menumpuk paket terakhir | 12760 | 12805 | 12850 | 12805 | stack |
| A170 | S035 | Dontol | memasukkan pulpen kembali | 12850 | 12880 | 12910 | 12880, 12894, 12908, 12866, 12852 | step |
| A171 | S035 | Dontol | menutup buku kecil dan menatap ragu | 12910 | 12930 | 12949 | 12930 | book_thud |
| A172 | S036 | Malam teras rumah orang tua | establishing transisi pindah tempat+waktu | 12950 | 12995 | 13040 | - | silent |
| A173 | S036 | Dontol | duduk sendiri membaca berulang-ulang | 13040 | 13130 | 13221 | 13130 | chair |
| A174 | S036 | Bu Lastri | keluar berjalan membawa segelas teh | 13221 | 13288 | 13356 | 13288, 13302, 13316, 13330, 13344, 13274, 13260, 13246, 13232 | step |
| A175 | S036 | Bu Lastri | meletakkan segelas teh | 13356 | 13401 | 13447 | 13401 | default |
| A176 | S037 | Bu Lastri | duduk | 13447 | 13501 | 13555 | 13501 | chair |
| A177 | S037 | Bu Lastri | menatap | 13555 | 13582 | 13609 | - | silent |
| A178 | S037 | Dontol | masih memegang buku kecil dengan dua tangan | 13555 | 13582 | 13609 | 13582 | cloth |
| A179 | S038 | Ruang rapat Rabu pagi | establishing transisi pindah tempat+waktu | 13609 | 13693 | 13778 | - | silent |
| A180 | S038 | Bu Sari | duduk (state awal) | 13778 | 13820 | 13863 | - | silent |
| A181 | S038 | Raka | duduk (state awal) | 13778 | 13820 | 13863 | - | silent |
| A182 | S038 | Laptop Raka tertutup | tergeletak (state awal) | 13778 | 13820 | 13863 | - | silent |
| A183 | S038 | Nadia | duduk dengan laptop terbuka (state awal) | 13778 | 13820 | 13863 | - | silent |
| A184 | S038 | Rekan kantor (extra kelompok) | duduk (state awal) | 13778 | 13820 | 13863 | - | silent |
| A185 | S038 | Layar presentasi | masih kosong (state awal) | 13778 | 13820 | 13863 | - | silent |
| A186 | S038 | Dontol | duduk memegang buku kecil di pangkuan (state | 13778 | 13820 | 13863 | - | silent |
| A187 | S039 | Dontol | berdiri pelan | 13966 | 14013 | 14060 | 14013 | stand |
| A188 | S039 | Buku kecil Dontol | gemetar sedikit | 14060 | 14080 | 14100 | 14080 | default |
| A189 | S039 | Dontol | membuka halaman catatannya | 14100 | 14133 | 14170 | 14133 | page |
| A190 | S039 | Dontol | menatap | 14170 | 14190 | 14210 | - | silent |
| A191 | S039 | Nadia | siap dengan laptopnya | 14210 | 14231 | 14257 | 14231 | default |
| A192 | S039 | Raka | melipat tangan | 14210 | 14231 | 14257 | 14231 | cloth |
| A193 | S040 | Dontol | menoleh | 14258 | 14279 | 14300 | - | silent |
| A194 | S040 | Dontol | menarik napas | 14300 | 14327 | 14360 | - | silent |
| A195 | S040 | Dontol | kembali menatap tanpa duduk lagi | 14360 | 14390 | 14420 | 14390 | chair |
| A196 | S041 | Nadia | menekan tombol | 14501 | 14520 | 14540 | 14520 | button |
| A197 | S041 | Layar presentasi | menampilkan grafik gabungan terbaca jelas | 14513 | 14552 | 14590 | - | silent |
| A198 | S041 | Kamera | menahan tulisan sampai terbaca jelas | 14590 | 14599 | 14608 | - | silent |
| A199 | S041 | Bu Sari | mencondongkan badan membaca | 14609 | 14644 | 14680 | 14644 | default |
| A200 | S041 | Raka | terdiam menatap | 14609 | 14644 | 14680 | - | silent |
| A201 | S042 | Bu Sari | membaca layar sekali lagi | 14740 | 14784 | 14828 | - | silent |
| A202 | S042 | Bu Sari | menoleh | 14828 | 14850 | 14872 | - | silent |
| A203 | S042 | Rekan kantor (extra kelompok) | saling pandang tanpa bicara | 14872 | 14894 | 14916 | - | silent |
| A204 | S043 | Raka | membuka laptopnya | 14916 | 14938 | 14961 | 14938 | laptop_open |
| A205 | S043 | Raka | melihat layar sebentar | 14961 | 14972 | 14983 | - | silent |
| A206 | S043 | Raka | menutup lagi laptopnya | 14983 | 15005 | 15028 | 15005 | laptop_close |
| A207 | S043 | Raka | menatap canggung | 15028 | 15039 | 15051 | - | silent |
| A208 | S044 | Bu Sari | mengangguk pelan | 15052 | 15084 | 15120 | - | silent |
| A209 | S044 | Bu Sari | menatap | 15120 | 15167 | 15220 | - | silent |
| A210 | S044 | Bu Sari | menatap bergantian | 15220 | 15280 | 15340 | - | silent |
| A211 | S045 | Dontol dan Raka | saling pandang kaget | 15541 | 15715 | 15890 | - | silent |
| A212 | S045 | Nadia | menahan senyum | 15541 | 15715 | 15890 | - | silent |
| A213 | S046 | Dontol | duduk lagi pelan-pelan | 15891 | 15951 | 16011 | 15951 | chair |
| A214 | S046 | Dontol | meletakkan buku kecilnya | 16011 | 16051 | 16091 | 16051 | book_thud |
| A215 | S046 | Tangan Dontol | masih gemetar sedikit | 16091 | 16111 | 16131 | - | silent |
| A216 | S046 | Nadia | tersenyum kecil | 16091 | 16111 | 16131 | - | silent |
| A217 | S047 | Raka | berdiri | 16132 | 16145 | 16160 | 16145 | stand |
| A218 | S047 | Raka | berjalan memutari ujung meja | 16160 | 16219 | 16280 | 16219, 16233, 16247, 16261, 16275, 16205, 16191, 16177, 16163 | step |
| A219 | S047 | Raka | berhenti | 16280 | 16289 | 16300 | 16289 | scuff |
| A220 | S047 | Raka | menepuk bahu sekali canggung | 16300 | 16329 | 16360 | 16329 | pat |
| A221 | S047 | Dontol | menoleh | 16360 | 16387 | 16417 | - | silent |
| A222 | S048 | Raka | tertawa kecil | 16418 | 16427 | 16437 | - | silent |
| A223 | S048 | Raka | kembali berjalan | 16437 | 16467 | 16497 | 16467, 16481, 16495, 16453, 16439 | step |
| A224 | S048 | Rekan kantor (extra kelompok) | mulai berdiri dan keluar ruangan berjalan | 16497 | 16527 | 16557 | 16527, 16541, 16555, 16513, 16499 | step |
| A225 | S048 | Dontol | menutup buku tulis kecil sampul cokelatnya | 16497 | 16527 | 16557 | 16527 | book_thud |
| A226 | S048 | Dontol | memasukkan buku ke saku kemeja | 16557 | 16576 | 16596 | 16576 | pocket |
| A227 | S048 | Nadia | menutup laptopnya | 16596 | 16616 | 16636 | 16616 | laptop_close |
| A228 | S049 | Ruang rapat sebulan kemudian | establishing transisi pindah waktu | 16636 | 16695 | 16755 | - | silent |
| A229 | S049 | Bu Sari | duduk (state awal) | 16755 | 16784 | 16814 | - | silent |
| A230 | S049 | Raka dan Nadia | duduk (state awal) | 16755 | 16784 | 16814 | - | silent |
| A231 | S049 | Rekan kantor (extra kelompok) | duduk (state awal) | 16755 | 16784 | 16814 | - | silent |
| A232 | S049 | Dontol | berdiri di depan ruangan memegang buku kecil | 16755 | 16784 | 16814 | - | silent |
| A233 | S049 | Semua tokoh | menoleh menunggu tanpa bicara | 16814 | 16873 | 16933 | - | silent |
| A234 | S050 | Dontol | membuka buku kecilnya | 17038 | 17076 | 17120 | 17076 | book_open |
| A235 | S050 | Dontol | menulis sebentar | 17120 | 17168 | 17220 | 17168 | write |
| A236 | S050 | Dontol | mengangkat kepala dan menatap | 17220 | 17248 | 17280 | - | silent |
| A237 | S050 | Raka | diam menunggu di kursinya, tidak menyela | 17280 | 17336 | 17399 | 17336 | default |
| A238 | S050 | Rekan kantor (extra kelompok) | ikut diam mendengarkan | 17280 | 17336 | 17399 | - | silent |
| A239 | S051 | Bu Sari | mengangguk | 17400 | 17445 | 17490 | - | silent |
| A240 | S051 | Raka | menoleh dan mengangguk sekali | 17490 | 17580 | 17671 | - | silent |
| A241 | S051 | Dontol | menutup buku kecilnya pelan-pelan | 17671 | 17761 | 17852 | 17761 | book_thud |
| A242 | S051 | Dontol | tersenyum lega | 17852 | 17897 | 17943 | - | silent |
| A243 | S052 | Rekan kantor (extra kelompok) | berdiri dan keluar ruangan satu-satu berjala | 17943 | 18236 | 18530 | 18236, 18250, 18264, 18278, 18292, 18306, 18320, 18334, 18348, 18362, 18376, 18390, 18404, 18418, 18432, 18446, 18460, 18474, 18488, 18502, 18516, 18222, 18208, 18194, 18180, 18166, 18152, 18138, 18124, 18110, 18096, 18082, 18068, 18054, 18040, 18026, 18012, 17998, 17984, 17970, 17956 | step |
| A244 | S052 | Nadia | menutup laptopnya | 18530 | 18628 | 18726 | 18628 | laptop_close |
| A245 | S052 | Bu Sari | mengumpulkan berkas di depannya | 18530 | 18628 | 18726 | 18628 | default |
| A246 | S052 | Raka | berjalan ke samping Dontol | 18726 | 18873 | 19020 | 18873, 18887, 18901, 18915, 18929, 18943, 18957, 18971, 18985, 18999, 19013, 18859, 18845, 18831, 18817, 18803, 18789, 18775, 18761, 18747, 18733 | step |
| A247 | S052 | Raka | menepuk bahu Dontol sekali | 19020 | 19117 | 19215 | 19117 | pat |
| A248 | S052 | Dontol | tersenyum | 19215 | 19264 | 19313 | - | silent |
| A249 | S052 | Dontol | menutup buku tulis kecil sampul cokelatnya | 19313 | 19362 | 19411 | 19362 | book_thud |
| A250 | S052 | Dontol | memasukkan buku ke saku kemejanya sambil tet | 19411 | 19705 | 19999 | 19705 | pocket |
