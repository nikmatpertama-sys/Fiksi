# Gate 6 — Mix Penuh VO+SFX+Ambience + Tabel Sinkron/Loudness (v18e4)

Status gate: **UNVERIFIED — mix dan tabel terukur siap, uji dengar diserahkan ke pengguna.**

Mix ini belum boleh disebut PASS sebelum pengguna mendengarkan mix penuh lawan animatic dan tidak menemukan kata tertutup/temuan lain. Gate 8 tetap BLOCKED.

## 1. Mix final

- File: `episode/audio/mix-v18e4.ogg`
- Ukuran: 12,957,575 byte; SHA256 `6070f02486ce26355af4ed21be50e1de7babce48eabafe15a37cb9c382a733d6`
- Format: OGG Vorbis (libvorbis -q:a 6), 48000 Hz, stereo, durasi 667.133333 dtk = 20.014 frame @ 30 fps
- Loudness terintegrasi (OGG ter-encode): **-15.0 LUFS** (target −15 ±1: LOLOS); True peak: **-1.4 dBTP** (batas ≤ −1.3: LOLOS); LRA 2.6 LU
- Sebelum master (premix WAV): -18.3 LUFS, true peak -0.6 dBFS
- Master: ffmpeg loudnorm 2-pass, target I -15.0 LUFS, target TP -1.8 dBTP, LRA 7; hasil terukur WAV pass-2: -15.0 LUFS / -1.8 dBTP
- Bus gain di mix: VO 0 dB, SFX -3.0 dB, ambience 0 dB. Stem sumber tidak diubah; hash tetap sama dengan `qc-gates.json`.
- Musik: tidak ada.
- Isi: VO v3 (mp3 24 kHz mono → 48 kHz stereo) + SFX v17 + ambience full episode; semua di-pad/trim ke panjang animatic 667,133333 dtk.

### Input terkunci

| Stem | File terkunci | SHA256 decoded | Byte |
|---|---|---|---|
| vo | `remotion-project/episodes/dontol2/assets/vo.mp3.b64` | `5762df08ec44f4c81a28cb32f82c07cf349ea9aef3b4738ba774bffe62901455` | 5,957,925 |
| sfx | `remotion-project/episodes/dontol2/assets/sfx.ogg.b64` | `b49a9a4dacdeac39ef3abcd005e7526567db74016dd1764add11939e937da5f5` | 526,175 |
| ambience | `remotion-project/episodes/dontol2/assets/ambience.ogg.b64` | `ca1882b5d2c7c90b5ab62686303ff46a22bffdc150768c28121a4e46a5a589c0` | 10,282,789 |

## 2. Tabel loudness per adegan

Referensi VO = **-21.4 LUFS** (VO selama bicara aktif, gated, interval kata `word-alignment.json`). Batas: ambience ≤ -33.4 LUFS; SFX momentary (400 ms) saat VO bicara ≤ -24.4 LUFS; di luar bicara ≤ -18.4 LUFS. Selisih positif = aman di bawah batas. Nilai SFX diukur dari stem SFX setelah bus gain -3.0 dB (sesuai level di mix); ambience tanpa gain.

| Scene | Frame | Ref VO (LUFS) | Ambience (LUFS) | Selisih ambience (dB) | SFX M saat bicara (LUFS) | Selisih (dB) | SFX M di luar bicara (LUFS) | Selisih (dB) | Status |
|---|---|---|---|---|---|---|---|---|---|
| S001 | 0–120 | -21.4 | -37.90 | +4.50 | -35.77 | +11.37 | — | — | LOLOS |
| S002 | 120–1006 | -21.4 | -37.80 | +4.40 | -26.26 | +1.86 | — | — | LOLOS |
| S003 | 1007–1395 | -21.4 | -38.00 | +4.60 | -40.07 | +15.67 | -43.91 | +25.51 | LOLOS |
| S004 | 1396–1743 | -21.4 | -37.90 | +4.50 | -32.45 | +8.05 | — | — | LOLOS |
| S005 | 1744–2864 | -21.4 | -37.90 | +4.50 | -43.45 | +19.05 | — | — | LOLOS |
| S006 | 2865–2963 | -21.4 | -38.00 | +4.60 | -29.07 | +4.67 | — | — | LOLOS |
| S007 | 2963–3226 | -21.4 | -38.70 | +5.30 | -35.07 | +10.67 | -60.66 | +42.26 | LOLOS |
| S008 | 3226–3625 | -21.4 | -40.80 | +7.40 | -34.93 | +10.53 | — | — | LOLOS |
| S009 | 3626–3934 | -21.4 | -38.40 | +5.00 | -35.46 | +11.06 | -35.46 | +17.06 | LOLOS |
| S010 | 3935–4262 | -21.4 | -38.80 | +5.40 | -33.72 | +9.32 | — | — | LOLOS |
| S011 | 4263–4683 | -21.4 | -39.50 | +6.10 | -32.99 | +8.59 | -34.99 | +16.59 | LOLOS |
| S012 | 4684–4967 | -21.4 | -39.50 | +6.10 | -27.99 | +3.59 | -38.84 | +20.44 | LOLOS |
| S013 | 4967–5012 | -21.4 | -40.30 | +6.90 | -39.99 | +15.59 | -27.28 | +8.88 | LOLOS |
| S014 | 5012–5384 | -21.4 | -38.70 | +5.30 | -31.26 | +6.86 | -26.00 | +7.60 | LOLOS |
| S015 | 5384–6523 | -21.4 | -42.40 | +9.00 | -25.58 | +1.18 | -25.58 | +7.18 | LOLOS |
| S016 | 6524–6895 | -21.4 | -42.30 | +8.90 | -33.85 | +9.45 | — | — | LOLOS |
| S017 | 6896–7368 | -21.4 | -42.40 | +9.00 | -35.35 | +10.95 | — | — | LOLOS |
| S018 | 7369–7611 | -21.4 | -42.40 | +9.00 | -28.75 | +4.35 | -28.75 | +10.35 | LOLOS |
| S019 | 7612–7700 | -21.4 | -42.80 | +9.40 | -28.86 | +4.46 | -33.85 | +15.45 | LOLOS |
| S020 | 7700–7866 | -21.4 | -42.40 | +9.00 | -29.23 | +4.83 | -42.05 | +23.65 | LOLOS |
| S021 | 7866–8150 | -21.4 | -42.40 | +9.00 | -33.86 | +9.46 | — | — | LOLOS |
| S022 | 8150–8765 | -21.4 | -37.80 | +4.40 | -38.66 | +14.26 | -38.23 | +19.83 | LOLOS |
| S023 | 8766–9041 | -21.4 | -37.80 | +4.40 | -34.96 | +10.56 | — | — | LOLOS |
| S024 | 9042–9462 | -21.4 | -38.00 | +4.60 | -32.07 | +7.67 | -34.88 | +16.48 | LOLOS |
| S025 | 9463–9673 | -21.4 | -38.00 | +4.60 | -39.17 | +14.77 | — | — | LOLOS |
| S026 | 9674–9916 | -21.4 | -38.00 | +4.60 | -33.40 | +9.00 | — | — | LOLOS |
| S027 | 9916–10079 | -21.4 | -37.90 | +4.50 | -31.50 | +7.10 | — | — | LOLOS |
| S028 | 10080–10309 | -21.4 | -37.80 | +4.40 | -27.84 | +3.44 | -31.92 | +13.52 | LOLOS |
| S029 | 10309–10741 | -21.4 | -37.90 | +4.50 | -33.57 | +9.17 | — | — | LOLOS |
| S030 | 10741–10875 | -21.4 | -38.00 | +4.60 | -32.83 | +8.43 | -34.58 | +16.18 | LOLOS |
| S031 | 10875–11428 | -21.4 | -41.20 | +7.80 | -30.95 | +6.55 | -39.00 | +20.60 | LOLOS |
| S032 | 11429–11537 | -21.4 | -42.30 | +8.90 | -34.85 | +10.45 | — | — | LOLOS |
| S033 | 11538–12093 | -21.4 | -40.60 | +7.20 | -31.01 | +6.61 | — | — | LOLOS |
| S034 | 12094–12667 | -21.4 | -40.30 | +6.90 | -28.50 | +4.10 | -29.44 | +11.04 | LOLOS |
| S035 | 12668–12949 | -21.4 | -40.90 | +7.50 | -34.78 | +10.38 | -34.78 | +16.38 | LOLOS |
| S036 | 12950–13447 | -21.4 | -44.60 | +11.20 | -31.21 | +6.81 | -39.73 | +21.33 | LOLOS |
| S037 | 13447–13609 | -21.4 | -43.30 | +9.90 | -32.73 | +8.33 | — | — | LOLOS |
| S038 | 13609–13965 | -21.4 | -37.80 | +4.40 | — | — | — | — | LOLOS |
| S039 | 13966–14257 | -21.4 | -37.70 | +4.30 | -30.12 | +5.72 | — | — | LOLOS |
| S040 | 14258–14500 | -21.4 | -37.90 | +4.50 | -33.91 | +9.51 | — | — | LOLOS |
| S041 | 14501–14739 | -21.4 | -38.10 | +4.70 | -35.74 | +11.34 | -58.37 | +39.97 | LOLOS |
| S042 | 14740–14916 | -21.4 | -37.70 | +4.30 | — | — | — | — | LOLOS |
| S043 | 14916–15051 | -21.4 | -38.00 | +4.60 | -35.76 | +11.36 | -36.42 | +18.02 | LOLOS |
| S044 | 15052–15540 | -21.4 | -37.80 | +4.40 | — | — | — | — | LOLOS |
| S045 | 15541–15890 | -21.4 | -37.80 | +4.40 | — | — | — | — | LOLOS |
| S046 | 15891–16131 | -21.4 | -37.80 | +4.40 | -33.16 | +8.76 | -37.84 | +19.44 | LOLOS |
| S047 | 16132–16417 | -21.4 | -37.90 | +4.50 | -34.24 | +9.84 | -34.36 | +15.96 | LOLOS |
| S048 | 16418–16636 | -21.4 | -38.00 | +4.60 | -33.03 | +8.63 | -33.04 | +14.64 | LOLOS |
| S049 | 16636–17037 | -21.4 | -37.80 | +4.40 | — | — | — | — | LOLOS |
| S050 | 17038–17399 | -21.4 | -37.80 | +4.40 | -30.12 | +5.72 | -34.82 | +16.42 | LOLOS |
| S051 | 17400–17943 | -21.4 | -37.80 | +4.40 | -35.20 | +10.80 | -77.77 | +59.37 | LOLOS |
| S052 | 17943–20013 | -21.4 | -37.80 | +4.40 | -32.38 | +7.98 | -37.85 | +19.45 | LOLOS |

Catatan metode: nilai SFX M adalah nilai `lavfi.r128.M` (momentary 400 ms, ebur128 ffmpeg) pada grid 0,1 dtk. Sebuah jendela M dihitung "saat VO bicara" bila jendela [t−0,4 dtk, t] beririsan dengan interval kata mana pun; selebihnya "di luar bicara". "—" = tidak ada jendela SFX pada kategori itu di adegan tersebut.

## 3. Tabel sinkron per aksi SFX

Aksi berbunyi: **129** (dari 250 aksi; 121 aksi senyap wajar tanpa SFX). Lolos selisih ≤2 frame @ 30 fps: **129/129**; gagal: tidak ada. Onset diukur dari envelope RMS 5 ms audio `sfx.ogg` nyata di sekitar `contact_frame` (frame aksi terlihat); selisih = onset − frame kontak.

| Aksi | Scene | Aktor | Verb | Frame aksi terlihat | Event terjadwal (frame) | Kategori | Onset SFX (dtk) | Onset SFX (frame) | Selisih (frame) | Lolos ≤2 frame |
|---|---|---|---|---|---|---|---|---|---|---|
| A004 | S001 | Raka | memegang | 6 | 6 | cloth | 0.230 | 6.90 | +0.90 | LOLOS |
| A015 | S002 | Dontol | mengambil | 230 | 230 | pick | 7.675 | 230.25 | +0.25 | LOLOS |
| A016 | S002 | Dontol | memutar-mutar | 296 | 296 | pen_spin | 9.895 | 296.85 | +0.85 | LOLOS |
| A017 | S003 | Bu Sari | mengambil | 1032 | 1032 | pick | 34.405 | 1032.15 | +0.15 | LOLOS |
| A018 | S003 | Bu Sari | mengetuk pelan | 1082 | 1082, 1087 | tick | 36.065 | 1081.95 | -0.05 | LOLOS |
| A025 | S004 | Raka | melipat tangan menunggu | 1550 | 1550 | cloth | 51.685 | 1550.55 | +0.55 | LOLOS |
| A026 | S005 | Raka | menunjuk | 1796 | 1796 | tick | 59.865 | 1795.95 | -0.05 | LOLOS |
| A029 | S006 | Dontol | menulis kata "Jumat" | 2880 | 2880 | write | 96.030 | 2880.90 | +0.90 | LOLOS |
| A031 | S006 | Raka | kembali berjalan | 2912 | 2912 | step | 97.070 | 2912.10 | +0.10 | LOLOS |
| A032 | S006 | Raka | menutup | 2928 | 2928 | paper | 97.610 | 2928.30 | +0.30 | LOLOS |
| A033 | S006 | Rekan kantor (extra kelompok) | mulai berdiri | 2938 | 2938 | stand | 97.950 | 2938.50 | +0.50 | LOLOS |
| A035 | S006 | Dontol | menutup | 2947 | 2947 | book_thud | 98.235 | 2947.05 | +0.05 | LOLOS |
| A036 | S006 | Dontol | memasukkan | 2958 | 2958 | pocket | 98.615 | 2958.45 | +0.45 | LOLOS |
| A044 | S008 | Pak Darma | menepuk | 3276 | 3276 | pat | 109.200 | 3276.00 | +0.00 | LOLOS |
| A046 | S009 | Dontol kecil | berjalan pelan menyusuri | 3667 | 3667, 3681, 3695, 3653, 3639 | step | 122.235 | 3667.05 | +0.05 | LOLOS |
| A048 | S009 | Dontol kecil | berhenti | 3728 | 3728 | scuff | 124.270 | 3728.10 | +0.10 | LOLOS |
| A052 | S009 | Pak Darma | menunggu tanpa menyela | 3759 | 3759 | default | 125.300 | 3759.00 | +0.00 | LOLOS |
| A050 | S009 | Dontol kecil | kembali berjalan | 3800 | 3800, 3814, 3828, 3786, 3772 | step | 126.670 | 3800.10 | +0.10 | LOLOS |
| A055 | S010 | Bu Lastri | berdiri | 4063 | 4063 | stand | 135.445 | 4063.35 | +0.35 | LOLOS |
| A060 | S011 | Pak Darma | berjalan | 4358 | 4358, 4372, 4344 | step | 145.270 | 4358.10 | +0.10 | LOLOS |
| A061 | S011 | Pak Darma | mengambil | 4394 | 4394 | book_thud | 146.465 | 4393.95 | -0.05 | LOLOS |
| A062 | S011 | Pak Darma | kembali berjalan | 4431 | 4431, 4445, 4417 | step | 147.700 | 4431.00 | +0.00 | LOLOS |
| A063 | S011 | Pak Darma | menyerahkan | 4545 | 4545 | paper | 151.530 | 4545.90 | +0.90 | LOLOS |
| A064 | S011 | Dontol kecil | menerima dengan dua tangan | 4615 | 4615 | paper | 153.845 | 4615.35 | +0.35 | LOLOS |
| A065 | S012 | Dontol kecil | membuka | 4731 | 4731 | book_open | 157.720 | 4731.60 | +0.60 | LOLOS |
| A066 | S012 | Dontol kecil | mengambil | 4802 | 4802 | book_thud | 160.075 | 4802.25 | +0.25 | LOLOS |
| A067 | S012 | Dontol kecil | menulis | 4896 | 4896 | write | 163.200 | 4896.00 | +0.00 | LOLOS |
| A069 | S012 | Anak-anak kampung (extra) | bubar berjalan pergi | 4896 | 4896, 4910, 4924, 4938, 4952, 4966, 4882, 4868, 4854, 4840 | step | 163.200 | 4896.00 | +0.00 | LOLOS |
| A071 | S013 | Dontol dewasa | mengendarai motor meninggalkan kota | 4998 | 4998 | engine | 166.630 | 4998.90 | +0.90 | LOLOS |
| A072 | S014 | Dontol | mengendarai motor | 5061 | 5061 | engine | 168.730 | 5061.90 | +0.90 | LOLOS |
| A073 | S014 | Dontol | berhenti | 5136 | 5136 | scuff | 171.200 | 5136.00 | +0.00 | LOLOS |
| A074 | S014 | Dontol | turun | 5185 | 5185 | scuff | 172.835 | 5185.05 | +0.05 | LOLOS |
| A075 | S014 | Dontol | melepas helm | 5235 | 5235 | helmet_off | 174.500 | 5235.00 | +0.00 | LOLOS |
| A076 | S014 | Dontol | masuk berjalan | 5297 | 5297, 5311, 5325, 5283, 5269 | step | 176.570 | 5297.10 | +0.10 | LOLOS |
| A077 | S014 | Dontol | duduk | 5346 | 5346 | chair | 178.215 | 5346.45 | +0.45 | LOLOS |
| A080 | S015 | Dontol | mengambil sendok | 5469 | 5469 | ceramic | 182.300 | 5469.00 | +0.00 | LOLOS |
| A081 | S015 | Dontol | mulai makan | 5683 | 5683, 5705, 5661 | eat | 189.435 | 5683.05 | +0.05 | LOLOS |
| A082 | S015 | Pak Darma | makan | 5683 | 5683, 5705, 5661 | eat | 189.435 | 5683.05 | +0.05 | LOLOS |
| A083 | S015 | Bu Lastri | makan | 5683 | 5683, 5705, 5661 | eat | 189.435 | 5683.05 | +0.05 | LOLOS |
| A086 | S016 | Bu Lastri | meletakkan sendok | 6549 | 6549 | ceramic | 218.300 | 6549.00 | +0.00 | LOLOS |
| A089 | S017 | Pak Darma | menyandarkan punggung | 6932 | 6932 | default | 231.065 | 6931.95 | -0.05 | LOLOS |
| A092 | S018 | Dimas | mengambil | 7402 | 7402 | ceramic | 246.735 | 7402.05 | +0.05 | LOLOS |
| A093 | S018 | Dimas | membuka | 7473 | 7473 | book_open | 249.125 | 7473.75 | +0.75 | LOLOS |
| A094 | S018 | Dimas | membalik halaman-halaman | 7544 | 7544 | page | 251.495 | 7544.85 | +0.85 | LOLOS |
| A097 | S019 | Dontol | meletakkan sendok | 7623 | 7623 | ceramic | 254.100 | 7623.00 | +0.00 | LOLOS |
| A098 | S019 | Dontol | mengeluarkan | 7645 | 7645 | write | 254.865 | 7645.95 | +0.95 | LOLOS |
| A099 | S019 | Dontol | membuka | 7661 | 7661 | book_open | 255.385 | 7661.55 | +0.55 | LOLOS |
| A100 | S019 | Dontol | menulis sambil menatap | 7683 | 7683 | write | 256.130 | 7683.90 | +0.90 | LOLOS |
| A101 | S020 | Dimas | membalik buku ke halaman-halaman depan | 7727 | 7727 | page | 257.595 | 7727.85 | +0.85 | LOLOS |
| A105 | S021 | Dontol | menutup | 7954 | 7954 | book_thud | 265.135 | 7954.05 | +0.05 | LOLOS |
| A106 | S021 | Dontol | memasukkan | 8007 | 8007 | pocket | 266.915 | 8007.45 | +0.45 | LOLOS |
| A108 | S021 | Dimas | menutup pelan dan meletakkan kembali | 8096 | 8096 | book_thud | 269.875 | 8096.25 | +0.25 | LOLOS |
| A109 | S022 | Dontol | berjalan masuk kantor membawa buku kecilnya | 8204 | 8204, 8218, 8232, 8246, 8190, 8176, 8162 | step | 273.470 | 8204.10 | +0.10 | LOLOS |
| A110 | S022 | Dontol | melewati berjalan | 8311 | 8311, 8325, 8339, 8353, 8297, 8283, 8269 | step | 277.035 | 8311.05 | +0.05 | LOLOS |
| A111 | S022 | Dontol | berhenti | 8383 | 8383 | scuff | 279.435 | 8383.05 | +0.05 | LOLOS |
| A116 | S023 | Nadia | memutar kursinya menghadap | 8835 | 8835 | default | 294.500 | 8835.00 | +0.00 | LOLOS |
| A119 | S024 | Dontol | berdiri memegang buku kecil satu tangan | 9059 | 9059 | cloth | 301.985 | 9059.55 | +0.55 | LOLOS |
| A118 | S024 | Nadia | mengetik | 9082 | 9082 | key_type | 302.740 | 9082.20 | +0.20 | LOLOS |
| A122 | S025 | Nadia | mengambil | 9498 | 9498 | pick | 316.600 | 9498.00 | +0.00 | LOLOS |
| A123 | S025 | Nadia | menunjuk dengan ujung pulpen | 9568 | 9568 | pick | 318.945 | 9568.35 | +0.35 | LOLOS |
| A124 | S025 | Nadia | menunjuk dengan ujung pulpen | 9638 | 9638 | pick | 321.275 | 9638.25 | +0.25 | LOLOS |
| A127 | S026 | Dontol | menggenggam lebih erat sampai sampul menekuk sedikit | 9835 | 9835 | cloth | 327.860 | 9835.80 | +0.80 | LOLOS |
| A129 | S027 | Nadia | meletakkan kembali pulpennya | 9948 | 9948 | pick | 331.600 | 9948.00 | +0.00 | LOLOS |
| A130 | S027 | Nadia | tetap duduk dan kembali menghadap laptop terbuka | 10013 | 10013 | chair | 333.785 | 10013.55 | +0.55 | LOLOS |
| A131 | S027 | Dontol | mengangguk sambil tetap memegang buku kecil satu tangan | 10062 | 10062 | cloth | 335.420 | 10062.60 | +0.60 | LOLOS |
| A133 | S028 | Ponsel Dontol | bergetar | 10091 | 10091 | vibrate | 336.370 | 10091.10 | +0.10 | LOLOS |
| A134 | S028 | Dontol | mengeluarkan ponsel dengan tangan yang bebas | 10125 | 10125 | phone_pocket | 337.510 | 10125.30 | +0.30 | LOLOS |
| A136 | S028 | Nadia | mencondongkan badan ikut membaca | 10263 | 10263 | phone_pocket | 342.110 | 10263.30 | +0.30 | LOLOS |
| A138 | S029 | Dontol | menatap lama | 10417 | 10417 | phone_pocket | 347.245 | 10417.35 | +0.35 | LOLOS |
| A141 | S030 | Dontol | mengangguk | 10750 | 10750 | default | 358.335 | 10750.05 | +0.05 | LOLOS |
| A142 | S030 | Dontol | memasukkan kembali ponsel | 10779 | 10779 | pocket | 359.315 | 10779.45 | +0.45 | LOLOS |
| A143 | S030 | Dontol | berjalan kembali | 10827 | 10827, 10841, 10855, 10813, 10799 | step | 360.900 | 10827.00 | +0.00 | LOLOS |
| A144 | S030 | Nadia | tetap duduk bekerja, laptop masih terbuka | 10865 | 10865 | chair | 362.180 | 10865.40 | +0.40 | LOLOS |
| A150 | S031 | Warga paling depan (extra) | meletakkan | 11018 | 11018 | bag_thump | 367.275 | 11018.25 | +0.25 | LOLOS |
| A151 | S031 | Warga berikutnya (extra, pemilik paket baju) | memegang | 11018 | 11018 | cloth | 367.275 | 11018.25 | +0.25 | LOLOS |
| A153 | S031 | Warga penanya ongkir (extra) | berbalik pulang berjalan tanpa membawa paket | 11090 | 11090, 11104, 11118, 11076, 11062 | step | 369.665 | 11089.95 | -0.05 | LOLOS |
| A154 | S031 | Dontol | masuk berjalan memegang buku kecil | 11180 | 11180 | cloth | 372.680 | 11180.40 | +0.40 | LOLOS |
| A155 | S031 | Nadia | masuk berjalan membawa laptop | 11180 | 11180, 11194, 11208, 11222, 11166, 11152, 11138 | step | 372.680 | 11180.40 | +0.40 | LOLOS |
| A156 | S031 | Nadia | membuka laptop | 11270 | 11270 | laptop_open | 375.665 | 11269.95 | -0.05 | LOLOS |
| A157 | S032 | Dimas | mengangguk | 11454 | 11454 | default | 381.800 | 11454.00 | +0.00 | LOLOS |
| A158 | S032 | Warga pemilik paket baju (extra) | menoleh sambil mengangkat sedikit paket bajunya | 11508 | 11508 | stack | 383.600 | 11508.00 | +0.00 | LOLOS |
| A160 | S033 | Dimas | mengambil satu label | 11618 | 11618 | default | 387.265 | 11617.95 | -0.05 | LOLOS |
| A161 | S033 | Dimas | menempel label | 11698 | 11698 | label | 389.945 | 11698.35 | +0.35 | LOLOS |
| A162 | S033 | Dimas | menggeser karung beras warga paling depan | 11779 | 11779 | bag_drag | 392.665 | 11779.95 | +0.95 | LOLOS |
| A163 | S033 | Dimas | menggeser buku catatan agen | 11879 | 11879 | stack | 395.970 | 11879.10 | +0.10 | LOLOS |
| A164 | S034 | Nadia | membalik halaman pelan-pelan sambil mencocokkan | 12269 | 12269 | page | 408.995 | 12269.85 | +0.85 | LOLOS |
| A166 | S034 | Dontol | mengeluarkan pulpen dari saku dan mencatat di buku kecil | 12308 | 12308 | write | 410.295 | 12308.85 | +0.85 | LOLOS |
| A167 | S034 | Dimas | melayani warga berikutnya | 12557 | 12557 | default | 418.565 | 12556.95 | -0.05 | LOLOS |
| A168 | S035 | Antrean warga (extra kelompok) | mulai berkurang | 12714 | 12714 | default | 423.800 | 12714.00 | +0.00 | LOLOS |
| A169 | S035 | Dimas | menumpuk paket terakhir | 12805 | 12805 | stack | 426.835 | 12805.05 | +0.05 | LOLOS |
| A170 | S035 | Dontol | memasukkan pulpen kembali | 12880 | 12880, 12894, 12908, 12866, 12852 | step | 429.335 | 12880.05 | +0.05 | LOLOS |
| A171 | S035 | Dontol | menutup buku kecil dan menatap ragu | 12930 | 12930 | book_thud | 431.000 | 12930.00 | +0.00 | LOLOS |
| A173 | S036 | Dontol | duduk sendiri membaca berulang-ulang | 13130 | 13130 | chair | 437.680 | 13130.40 | +0.40 | LOLOS |
| A174 | S036 | Bu Lastri | keluar berjalan membawa segelas teh | 13288 | 13288, 13302, 13316, 13330, 13344, 13274, 13260, 13246, 13232 | step | 442.935 | 13288.05 | +0.05 | LOLOS |
| A175 | S036 | Bu Lastri | meletakkan segelas teh | 13401 | 13401 | default | 446.700 | 13401.00 | +0.00 | LOLOS |
| A176 | S037 | Bu Lastri | duduk | 13501 | 13501 | chair | 450.050 | 13501.50 | +0.50 | LOLOS |
| A178 | S037 | Dontol | masih memegang buku kecil dengan dua tangan | 13582 | 13582 | cloth | 452.755 | 13582.65 | +0.65 | LOLOS |
| A187 | S039 | Dontol | berdiri pelan | 14013 | 14013 | stand | 467.105 | 14013.15 | +0.15 | LOLOS |
| A188 | S039 | Buku kecil Dontol | gemetar sedikit | 14080 | 14080 | default | 469.335 | 14080.05 | +0.05 | LOLOS |
| A189 | S039 | Dontol | membuka halaman catatannya | 14133 | 14133 | page | 471.130 | 14133.90 | +0.90 | LOLOS |
| A191 | S039 | Nadia | siap dengan laptopnya | 14231 | 14231 | default | 474.365 | 14230.95 | -0.05 | LOLOS |
| A192 | S039 | Raka | melipat tangan | 14231 | 14231 | cloth | 474.365 | 14230.95 | -0.05 | LOLOS |
| A195 | S040 | Dontol | kembali menatap tanpa duduk lagi | 14390 | 14390 | chair | 479.675 | 14390.25 | +0.25 | LOLOS |
| A196 | S041 | Nadia | menekan tombol | 14520 | 14520 | button | 484.000 | 14520.00 | +0.00 | LOLOS |
| A199 | S041 | Bu Sari | mencondongkan badan membaca | 14644 | 14644 | default | 488.135 | 14644.05 | +0.05 | LOLOS |
| A204 | S043 | Raka | membuka laptopnya | 14938 | 14938 | laptop_open | 497.935 | 14938.05 | +0.05 | LOLOS |
| A206 | S043 | Raka | menutup lagi laptopnya | 15005 | 15005 | laptop_close | 500.170 | 15005.10 | +0.10 | LOLOS |
| A213 | S046 | Dontol | duduk lagi pelan-pelan | 15951 | 15951 | chair | 531.715 | 15951.45 | +0.45 | LOLOS |
| A214 | S046 | Dontol | meletakkan buku kecilnya | 16051 | 16051 | book_thud | 535.035 | 16051.05 | +0.05 | LOLOS |
| A217 | S047 | Raka | berdiri | 16145 | 16145 | stand | 538.175 | 16145.25 | +0.25 | LOLOS |
| A218 | S047 | Raka | berjalan memutari ujung meja | 16219 | 16219, 16233, 16247, 16261, 16275, 16205, 16191, 16177, 16163 | step | 540.635 | 16219.05 | +0.05 | LOLOS |
| A219 | S047 | Raka | berhenti | 16289 | 16289 | scuff | 542.970 | 16289.10 | +0.10 | LOLOS |
| A220 | S047 | Raka | menepuk bahu sekali canggung | 16329 | 16329 | pat | 544.300 | 16329.00 | +0.00 | LOLOS |
| A223 | S048 | Raka | kembali berjalan | 16467 | 16467, 16481, 16495, 16453, 16439 | step | 548.900 | 16467.00 | +0.00 | LOLOS |
| A224 | S048 | Rekan kantor (extra kelompok) | mulai berdiri dan keluar ruangan berjalan | 16527 | 16527, 16541, 16555, 16513, 16499 | step | 550.900 | 16527.00 | +0.00 | LOLOS |
| A225 | S048 | Dontol | menutup buku tulis kecil sampul cokelatnya | 16527 | 16527 | book_thud | 550.900 | 16527.00 | +0.00 | LOLOS |
| A226 | S048 | Dontol | memasukkan buku ke saku kemeja | 16576 | 16576 | pocket | 552.550 | 16576.50 | +0.50 | LOLOS |
| A227 | S048 | Nadia | menutup laptopnya | 16616 | 16616 | laptop_close | 553.870 | 16616.10 | +0.10 | LOLOS |
| A234 | S050 | Dontol | membuka buku kecilnya | 17076 | 17076 | book_open | 569.220 | 17076.60 | +0.60 | LOLOS |
| A235 | S050 | Dontol | menulis sebentar | 17168 | 17168 | write | 572.295 | 17168.85 | +0.85 | LOLOS |
| A237 | S050 | Raka | diam menunggu di kursinya, tidak menyela | 17336 | 17336 | default | 577.865 | 17335.95 | -0.05 | LOLOS |
| A241 | S051 | Dontol | menutup buku kecilnya pelan-pelan | 17761 | 17761 | book_thud | 592.035 | 17761.05 | +0.05 | LOLOS |
| A243 | S052 | Rekan kantor (extra kelompok) | berdiri dan keluar ruangan satu-satu berjalan | 18236 | 18236, 18250, 18264, 18278, 18292, 18306, 18320, 18334, 18348, 18362, 18376, 18390, 18404, 18418, 18432, 18446, 18460, 18474, 18488, 18502, 18516, 18222, 18208, 18194, 18180, 18166, 18152, 18138, 18124, 18110, 18096, 18082, 18068, 18054, 18040, 18026, 18012, 17998, 17984, 17970, 17956 | step | 607.870 | 18236.10 | +0.10 | LOLOS |
| A244 | S052 | Nadia | menutup laptopnya | 18628 | 18628 | laptop_close | 620.935 | 18628.05 | +0.05 | LOLOS |
| A245 | S052 | Bu Sari | mengumpulkan berkas di depannya | 18628 | 18628 | default | 620.935 | 18628.05 | +0.05 | LOLOS |
| A246 | S052 | Raka | berjalan ke samping Dontol | 18873 | 18873, 18887, 18901, 18915, 18929, 18943, 18957, 18971, 18985, 18999, 19013, 18859, 18845, 18831, 18817, 18803, 18789, 18775, 18761, 18747, 18733 | step | 629.100 | 18873.00 | +0.00 | LOLOS |
| A247 | S052 | Raka | menepuk bahu Dontol sekali | 19117 | 19117 | pat | 637.235 | 19117.05 | +0.05 | LOLOS |
| A249 | S052 | Dontol | menutup buku tulis kecil sampul cokelatnya | 19362 | 19362 | book_thud | 645.400 | 19362.00 | +0.00 | LOLOS |
| A250 | S052 | Dontol | memasukkan buku ke saku kemejanya sambil tetap berjalan keluar bareng Raka dan Nadia | 19705 | 19705 | pocket | 656.855 | 19705.65 | +0.65 | LOLOS |

Catatan: beberapa aksi punya event foley tambahan (langkah kaki mengisi rentang jalan, ketukan ganda, pola makan); baris tabel memeriksa onset utama yang harus jatuh di momen kontak visual. Aksi serentak (mis. A081/A082/A083 makan bersama) berbagi onset yang sama; itu wajar, bukan duplikat liar.

## 4. Ringkasan objektif dan status

| Pemeriksaan | Hasil | Status |
|---|---|---|
| Mix loudness −15 ±1 LUFS | -15.0 LUFS | LOLOS |
| Mix true peak ≤ −1.3 dBTP | -1.4 dBTP | LOLOS |
| Sinkron SFX ≤2 frame | 129/129 lolos, |Δ| maks 0.95 frame | LOLOS |
| Ambience tiap adegan ≤ VO−12 LU | 52 adegan diperiksa; gagal: tidak ada | LOLOS |
| SFX momentary saat bicara ≤ VO−3 LU | semua adegan; gagal: tidak ada | LOLOS |
| SFX momentary di luar bicara ≤ VO+3 LU | semua adegan; gagal: tidak ada | LOLOS |

**Status Gate 6: UNVERIFIED.** Semua angka objektif di atas lolos, tetapi Gate 6 (fail-hard) mewajibkan pengguna mendengarkan mix penuh lawan animasi: VO jelas, tidak ada kata tertutup, ambience cocok tempat/waktu/cuaca dan berpindah bersama lokasi, SFX pas momen dan berhenti bersama aksi, tidak ada bunyi nggak jelas. Uji dengar belum dilakukan oleh implementer. Verifier independen juga belum ada.

## 5. Sumber & lisensi aset

Lihat `SUMBER-LISENSI-AUDIO.md` di folder ini. Ringkas: SFX dan ambience adalah sintesis numpy orisinal yang dibuat di repo ini (tanpa sampel pihak ketiga); tidak ada lisensi/kredit pihak ketiga yang diwajibkan; tidak ada musik.

## 6. Cara uji dengar

1. Putar `episode/audio/mix-v18e4.ogg` bersama animatic run 20 (`dontol2-animatic-v18e3-run20`, 640×360) dari awal sampai akhir, atau pakai preview MP4 di `episode/audio/preview-run20-with-mix-v18e4.mp4` bila tersedia di workspace.
2. Cek VO jelas dan tidak ada kata tertutup SFX/ambience; ambience sesuai lokasi/waktu; SFX pas dengan gerak; tidak ada bunyi janggal; tidak ada musik.
3. Catat temuan + timecode. Bila nol temuan, Gate 6 dapat dinaikkan dari UNVERIFIED setelah keputusan pengguna/verifier.
