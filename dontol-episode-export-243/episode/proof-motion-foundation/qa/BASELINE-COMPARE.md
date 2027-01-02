# BASELINE vs PROOF — angka mentah (SELF-QC)

Baseline = `episode/proof-environment/` (commit `32edcebe`, 16,5 dtk, 495 frame, 5 shot, kamera satu penerbangan, kartu 2D depan saja).
Proof baru = `episode/proof-motion-foundation/` (12,0 dtk, 360 frame, 2 shot, karakter multi-arah, locomotion + kontak tangan).

## 1. `qa_motion.py` (gate Style Kit; target gate ditulis untuk episode penuh banyak shot)

| Metrik | Baseline (16,5 dtk) | Proof baru (12,0 dtk) | Target gate | Status baru |
|---|---|---|---|---|
| anything moving % | 100.00 | 100.00 | >= 95 | PASS |
| local (non-camera) moving % | 100.00 | 100.00 | >= 91 | PASS |
| dead frames % | 0.00 | 0.00 | <= 4.5 | PASS |
| longest dead stretch s | 0.00 | 0.00 | <= 0.7 | PASS |
| avg moving area % | 39.43 | 29.69 | >= 30 | **FAIL (-0.31)** |
| composition change every s | 1.37 | 5.98 | <= 2.2 | **FAIL** |
| hard cuts | 1 | 0 | <= 2 | PASS |
| camera roll frames % (advisory) | 76.92 | 30.36 | >= 25 | ok |
| pull-back frames % (advisory) | 32.59 | 0.28 | >= 14 | LOW |

Catatan jujur:
- Dua FAIL berasal dari sifat proof: satu beat naskah (12 dtk, 1 cut = 2 event komposisi -> 12/2 = 6,0 dtk), karakter kecil di halaman luas (area bergerak 29,69% vs ambang 30%), kamera tenang tanpa pull-back. Gate ini mengukur daya tarik episode penuh (banyak shot, banyak aktor), bukan kualitas gerakan. Tidak diakali dengan menambah shot/aksi palsu.
- Baseline lulus karena terdiri dari 5 shot + wipe + kamera terbang, bukan karena gerakan karakter lebih benar (baseline tidak punya langkah, belok, atau kontak tangan sama sekali).
- `hard cuts 0` di proof baru: cut f310 tetap ada (scan sendiri: MAD 49,5 di f310), tetapi detektor histogram `qa_motion.py` tidak menganggapnya hard cut karena kedua shot berbagi palet rumah yang sama.
- Raw: `QA-MOTION-RAW.txt` (baru), `QA-MOTION-BASELINE-RAW.txt` (baseline).

## 2. Metrik video (resep sama dengan `proof-environment/qa/metrics.json`)

| Metrik | Baseline | Proof baru |
|---|---|---|
| decoded frames | 495 | 360 |
| fps | 30 | 30 |
| durasi | 16.5 s | 12.0 s |
| resolusi | 1080x1920 | 1080x1920 |
| luma_mean | 0.4954 | 0.3224 |
| luma_p05 / p95 | 0.1752 / 0.9318 | 0.2592 / 0.3750 |
| black frames (luma < 0.02) | 0 | 0 |
| saturation_mean | 0.4471 | 0.3010 |
| frame_diff_mean | 13.7 | 3.53 |
| frozen frames (diff < 0.2) | 0 | 0 |
| max_frame_diff | 65.84 | 44.95 (di cut f310) |

Luma lebih rendah karena shot halaman kampung sore (kamera lebih dekat ke tanah/karung, tanpa langit kantor) — bukan karena error render.

## 3. Apa yang benar-benar membaik vs baseline

| Aspek | Baseline (32edcebe) | Proof baru |
|---|---|---|
| Arah karakter | 1 kartu depan (`rick.js`), diputar datar; profil/back tidak ada | 5 view 2D per karakter (front, 3/4, profile, 3/4-back, back), dipilih dari heading relatif kamera, crossfade 1-4 frame (39/360 frame di zona blend, `motion-trace.json`) |
| Jalan | kartu bergeser/berpose; tidak ada foot planting | 13 langkah fase jalan (31 langkah total termasuk langkah putar), 3,82 m, panjang langkah 0,36 m, `slideMax=0.0 m`, `slideEvents=0` (kaki ditanam di koordinat dunia) |
| Belok | tidak ada | 3 putaran halus di tempat/tujuan (total 360 derajat heading), delta view maksimum 10,1 derajat/frame tanpa cut |
| Berhenti | pose diam | deselerasi 20 frame + settle teredam (bob/lean/head tilt meluruh, `exp(-t*7.5)`), 47 frame terakhir kedua kaki diam |
| Kontak tangan | tidak ada | Dontol kecil menepuk karung #4 (x=60,30): 25 frame kontak (f316-340), target selalu di permukaan karung (rasio radius 1,000), lepas perlahan sampai f346; Pak Darma menepuk karung #6 (x=62,20): 31 frame kontak (f320-350), rasio 1,000 |
| Occlusion/scale/bayangan | pagar & keranjang di beberapa still | shot 2 dari luar pagar (kamera y 2,55): pagar piket menutupi kaki/badan bawah anak-anak, kedua tangan yang menepuk tampak di atas kepala mereka & pagar; bayangan kontak + cast shadow mengikuti posisi tiap frame |
| Environment P1 | kardus tekstur kayu, karung kotak, keranjang low-poly | kardus kraft, karung goni membengkak berlipat + label `PADI SUKAMAJU`, keranjang anyam (hoop, tiang, gagang, butir padi) |

## 4. Yang belum membaik / masih tersisa
- 2 FAIL gate gaya episode penuh (avg moving area, composition change) + kamera tidak pull-back.
- Crossfade view: pada transisi cepat terlihat 1 frame "morph" abu-abu (f78, f200, f265) dan 2-3 frame wajah ganda saat jalan lambat (f64-66).
- Tangan karakter 2D tidak punya IK siku; lengan lurus saat menjangkau (gaya Ricks).
- Kartu 2D tetap billboard (tidak ikut miring); tangan menempel di permukaan karung secara proyeksi layar (slab billboard 10-14 cm di depan titik kontak, lihat REPORT bagian keterbatasan).
- Kaki saat berbelok di tempat: langkah silang kecil (26 derajat per langkah) — sudah tanam, tetapi Ayam/background life minim; area bergerak kecil.
- Belum ada verifikasi independen / approval user. Pemutaran penuh oleh manusia: belum.
