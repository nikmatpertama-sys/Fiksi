# FIKSI — Laporan Three.js Motion Foundation (Proof Portrait 9:16, SELF-QC)

## 1. Status ringkas
| Item | Nilai |
|---|---|
| Repo | `nikmatpertama-sys/Fiksi` |
| Branch | `rebuild/fiksi-threejs-motion-foundation-20270102` (baru; tanpa force-push; `main` tidak disentuh; tanpa merge/PR) |
| Base | `32edcebe81fde6bc6f111f0efae03077ce627eef` (satu-parent) |
| Commit akhir | lihat `BRANCH-AND-SHA.txt` dan laporan chat (commit SHA dibuat setelah file ini) |
| Status | **COMPLETED — proof, bukan episode penuh; SELF-QC / UNVERIFIED** |
| Engine | **Three.js saja** (web/three module kit). Blender/EEVEE tidak dicari, tidak dipasang, tidak dipakai. |
| Proof | 12,0 dtk, 9:16, 1080x1920, 30 fps, 360 frame, H.264 yuv420p, tanpa audio |
| File | `scene-proof/fiksi-motion-proof-12s-1080x1920.mp4` (8.524.643 byte), `scene-proof/contact-sheet.jpg`, `scene-proof/sequential/f0000..f0350.jpg` (tiap 10 frame), `stills/*.png` (12 still 1080x1920) |
| Verifier | **SELF-QC / UNVERIFIED** — tidak ada verifier independen; approval user belum ada; pemutaran penuh oleh manusia belum |

Label naskah: semua gerakan di proof ini adalah **isolated motion test — bukan perubahan naskah**, diambil di dalam Beat 2 (`Dontol kecil menghitung karung, berhenti di tengah, menggeleng; Pak Darma menepuk karung terakhir; anak-anak menonton dari balik pagar`).

## 2. Isi proof (2 shot, 360 frame)
- **Shot 1 `walk` (f0-309, 10,33 dtk)** — kamera mulai di luar pagar piket dan melihat Dontol kecil di jalan kampung (tertutup sebagian pagar & tiang gerbang), masuk lewat celah gerbang 0,7 m, lalu mengikuti di dalam halaman:
  - f10-166: jalan 3,82 m (P0 -> P3), 13 langkah fase jalan, langkah 0,36 m, akselerasi 14 frame, deselerasi 20 frame; heading mengikuti lintasan (3/4 -> 3/4-belakang -> belakang).
  - f166-182: berhenti + settle teredam (bob/lean/head tilt meluruh `exp(-t*7.5)`, 2 langkah sisa mendarat lalu diam).
  - f182-228: berputar 180 derajat di tempat (back -> 3/4-back -> profile -> 3/4 -> front), langkah putar 26 derajat per langkah, kaki tetap tanam.
  - f228-248: "menggeleng" 2 siklus (kepala `headDx 7.5 px`, `headTilt 4.5 deg`, ekspresi `think`), lalu diam.
  - f248-300: berputar ke arah karung lalu 1 langkah ke P4 (f274-300).
  - f300-309: berputar ke profile menghadap kanan, tangan kanan mulai ke karung #4.
- **Shot 2 `yard` (f310-359, 1,67 dtk)** — cut ke medium dari luar pagar piket, kamera meninjau sedikit dari atas (y 2,55; FOV 35->34) supaya kedua tangan yang menepuk terlihat di atas pagar dan kepala anak-anak:
  - Dontol kecil (profile, kiri) menepuk karung #4: kontak f316-340 (25 frame), lepas f341-346.
  - Pak Darma (3/4, kanan) menepuk karung #6: kontak f320-350 (31 frame).
  - Anak-anak (kidA, kidB) menonton dari balik pagar; pagar piket menutupi kaki & badan bawah anak-anak; Dontol kecil & Pak Darma berdiri di belakang mereka, kedua tangan yang menepuk karung tampak di atas garis kepala anak-anak dan pagar.

## 3. Apa yang benar-benar sudah terbukti (dengan angka)
Angka mentah: `qa/metrics-motion.json`, `qa/motion-trace.json` (dari `window.qcTrace()`), `qa/frame-scan.json`, `qa/metrics-video.json`, `qa/ffprobe.txt`, `qa/decode-check.txt`, `qa/QA-MOTION-RAW.txt`.

| Kriteria proof (bagian 6 prompt) | Bukti | Status |
|---|---|---|
| Beberapa langkah penuh, kaki tidak sliding | 13 langkah fase jalan, 3,82 m; walker `slideMax=0.0 m`, `slideEvents=0`, 442 sampel stance, 278 sampel swing; 31 langkah total (termasuk putaran) | PASS |
| Belok/berputar memperlihatkan front, 3/4, profile, back tanpa garis | 5 view 2D per karakter (front, 3/4, profile, 3/4-back, back); cakupan frame: front 40,5 / 3/4 77,8 / profile 76,3 / 3/4-back 82,1 / back 83,3; run view murni terpanjang 39/63/50/40/74 frame; blend 39 frame (1-4 frame per transisi); perubahan delta maks 10,12 derajat/frame (tanpa cut) | PASS (self-QC) |
| Berhenti dengan settle natural | deselerasi 20 frame; setelah putaran terakhir (f310-359) 47 frame kedua kaki tanam; settle teredam 44 frame pertama setelah langkah | PASS |
| Minimal 1 kontak tangan mencapai & mempertahankan kontak | Dontol kecil: 25 frame kontak (f316-340), tinggi tangan 0,603-0,646 m, gerak tepuk 4,3 cm, target di permukaan karung (rasio radius 1,000); Pak Darma: 31 frame kontak (f320-350), 0,656-0,703 m, gerak 4,7 cm, rasio 1,000 | PASS (self-QC) |
| Occlusion, skala, bayangan kontak | Shot 2 (kamera y 2,55): pagar piket di depan kaki/badan bawah anak-anak; kedua tangan yang menepuk (y 0,60-0,70 m) tampak di atas garis kepala anak-anak & pagar; skala aktor konstan (`s=0.95` Dontol kecil, `1.0` Pak Darma, `0.92` anak); bayangan kontak (blob) + cast shadow kartu mengikuti posisi tiap frame | PASS (self-QC) |
| Kamera tidak zoom/pan berlebihan | Shot 1: FOV 50->33, kecepatan kamera maks 5,22 m/s (saat masuk gerbang, rata-rata 0,49 m/s), satu cut; Shot 2: FOV 35->34, kamera hampir diam (maks 0,19 m/s, rata-rata 0,10 m/s); roll kecil (0,5 derajat) | PASS (self-QC) |

## 4. Karakter yang didukung multi-arah
- **Didukung (5 view 2D):** `dontolkecil` (Dontol kecil), `pakdarma`, `kidA`, `kidB`. Daftar: `web/views.js` -> `MULTIVIEW`.
- **Belum didukung:** `dontol`, `raka`, `busari`, `nadia`, `dimas`, dan rekan kantor — tetap memakai kartu depan `rick.js` (locked). Tidak diklaim dukungan universal.
- Identitas 2D dipertahankan: kepala putih bulat, outline cokelat tua tebal, badan pill, rambut/topi/pakaian sesuai `cast.js` (Dontol kecil: rambut cokelat, kemeja putih, dasi merah, celana biru; Pak Darma: topi jerami pita merah, kumis, overall; anak: rambut hitam/cokelat, kuncir untuk kidB). File `rick.js`, `cast.js`, `paint.js`, `motion.js` tidak diubah dan tidak dipanggil ulang untuk view baru (modul baru menggambar ulang dengan bahasa visual yang sama).

## 5. Perubahan file (di branch ini)
| File | Status | Alasan |
|---|---|---|
| `dontol-episode-export-243/rebuild/fiksi-ricksclips-faithful/web/views.js` | BARU | Sistem view 2D multi-arah additive: 5 arah, rambut/topi/pakaian per arah, ekspresi, mirror untuk heading negatif, crossfade berbasis heading relatif kamera; `MULTIVIEW`, `viewName`, `K_UNIT`, `ORIGIN_Y`, `SCALE` |
| `.../web/locomotion.js` | BARU | `buildWalker()`: gait dengan kaki ditanam di koordinat dunia (target ayun dihitung dari badan + heading saat mendarat), tidak mulai langkah baru setelah badan berhenti, bob, ayunan lengan; `deltaToCam`, `wrapDeg` |
| `.../web/story.js` | DIUBAH | Rencana shot proof baru 12 dtk / 360 frame / 2 shot, kamera, DOF, layout karung + `sackPoint()`, timeline `T`, jalur Dontol kecil (Catmull-Rom), `kidBody`, `KID_WALKER`, target tangan `kidHandTarget`/`pdHandTarget`, `actorsAt`, `fxAt`, `STILLS`, `STILL_LIGHTS` |
| `.../web/main.js` | DIUBAH | Integrasi minimal: `drawActors` memakai `drawCharView` untuk aktor multi-view + kunci tangan ke titik kontak dunia; P1 environment: karung lathe membengkak + lipatan + tali + label `PADI SUKAMAJU`, keranjang anyam (hoop, tiang, gagang, butir), kardus kraft, gerbang pagar 0,7 m, papan `AGEN SUKAMAJU` dipindah ke seksi pagar kiri; ayam dijauhkan dari jalur kamera; `window.qcTrace()`; override kamera/cahaya untuk still (`STILLS`, `STILL_LIGHTS`) |
| `dontol-episode-export-243/episode/proof-motion-foundation/**` | BARU | Paket proof: MP4, contact sheet, frame sekuensial (tiap 10), 12 still, laporan, QC mentah, salinan source, hash |
| `.../rebuild/fiksi-ricksclips-faithful/docs/MOTION-FOUNDATION-REPORT.md`, `README.md` | BARU / DIUBAH | Laporan source + cara render ulang |
| `.../rebuild/fiksi-ricksclips-faithful/web/index.html` | tidak diubah | sudah memuat `main.js` (ES module); `story.js` mengimpor `views.js` & `locomotion.js` |

## 6. Perbaikan environment P1 yang ikut masuk (dari cacat `proof-environment/REPORT.md`)
- **Karung:** `LatheGeometry` profil menggembung (perut 0,30 + 0,075 sin) dengan cincin lipatan, leher mengecil, tali + simpul, label `PADI / SUKAMAJU` di bidang depan, tekstur goni; semua 6 karung memakai geometri baru (blok karung lama di-nonaktifkan, tidak dihapus).
- **Keranjang:** badan anyam lathe + 2 hoop bambu + rim, 14 tiang, 2 gagang, gundukan padi.
- **Kardus:** tekstur kraft bergelombang + label paket (bukan tekstur kayu).
- **Pagar/gerbang:** tiang gerbang di tepi celah 0,7 m; rel pagar dipisah agar ada bukaan nyata.
- **Signage:** `PADI SUKAMAJU`, `PAKET AGN-SKM-02`, `Agen Sukamaju`, papan `AGEN SUKAMAJU` tetap terbaca.
- Kantor tidak dirender ulang di video proof ini; dua still kantor disertakan (`stills/env-office-parcels.png`, `stills/env-office-wide.png`) untuk memeriksa kardus kraft.

## 7. QC teknis (SELF-QC)
### 7.1 Syntax / build
`node --check` pada `story.js`, `locomotion.js`, `main.js`, `views.js`: OK. Halaman proof dimuat tanpa error (`pageerror` kosong) saat render 360 frame & 12 still.

### 7.2 FFmpeg (decode penuh)
- Codec `h264` (High), 1080x1920, `yuv420p`, `r_frame_rate=30/1`, `avg_frame_rate=30/1`, `nb_frames=360`, durasi 12,000000 s, bit_rate 5.679.588 bps (format 5.683.095 bps), ukuran 8.524.643 byte.
- `ffmpeg -v error -xerror -i fiksi-motion-proof-12s-1080x1920.mp4 -f null -`: **exit 0**, stderr 0 byte; `ffprobe -count_frames`: `nb_read_frames=360` (cocok dengan 360 frame render).
- Detail: `qa/ffprobe.txt`, `qa/decode-check.txt`.

### 7.3 Scan seluruh 360 frame (`qa/frame-scan.json`, ringkasan `qa/frame-scan-summary.txt`)
- Freeze frame: **0**. Pop-in: **0** (tidak ada lonjakan MAD > 3,5 di luar cut; MAD median 3,205, p95 12,968, maks non-cut 20,181 di f78 = kamera mendekat ke anak yang membalik dari 3/4 ke belakang).
- Cut f310: MAD 49,5 (270x480) — cut direncanakan (satu-satunya cut; `qa_motion.py` tidak menandainya sebagai hard cut karena kedua shot berbagi palet rumah yang sama).
- Flicker: skrip menandai 19 frame dengan lonjakan luma > 1,2 (skala 0-255, gambar 270x480): f9-18 (tiang/piket pagar menyapu lensa saat masuk gerbang), f64-66 (kamera melewati keranjang + crossfade view), f77-79 (anak membalik punggung & membesar di frame), f201-202, f208, f261, f266, f308-309 (crossfade view saat berputar + wajah putih tertutup rambut). Semua diperiksa visual pada strip frame: perubahan konten, bukan kedipan render (tidak ada frame kosong/gagal).
- Luma rentang 57,3..103,9 (270x480). Metrik video 36x64 (`qa/metrics-video.json`): luma_mean 0,3224, p05 0,2592, p95 0,3750, saturasi 0,3010, frame_diff_mean 3,53, frozen 0, black 0, max_frame_diff 44,95 (di cut).

### 7.4 `qa_motion.py` (gate Style Kit) — angka mentah
```
file: fiksi-motion-proof-12s-1080x1920.mp4, 359 diff frames
PASS  anything moving %               100.00   (target >= 95)
PASS  local (non-camera) moving %     100.00   (target >= 91)
PASS  dead frames %                     0.00   (target <= 4.5)
PASS  longest dead stretch s            0.00   (target <= 0.7)
FAIL  avg moving area %                29.69   (target >= 30)
FAIL  composition change every s        5.98   (target <= 2.2)
PASS  hard cuts                         0.00   (target <= 2)
ok    camera roll frames %             30.36   (advisory >= 25)
LOW   pull-back frames %                0.28   (advisory >= 14)
RESULT: 2 FAIL(S)
```
Dua FAIL dijelaskan di `qa/BASELINE-COMPARE.md`: proof = satu beat/12 dtk dengan 1 cut (2 event komposisi -> 6,0 dtk/event) dan aksi kecil di halaman luas (area bergerak 29,69% vs ambang 30%); gate ini ditulis untuk episode penuh banyak shot. Tidak ditambal dengan shot/aksi palsu; tidak diklaim PASS.

### 7.5 Perbandingan baseline
Lihat `qa/BASELINE-COMPARE.md` (angka `qa_motion.py` + metrik video baseline `32edcebe` vs proof baru). Ringkas: baseline lulus gate karena 5 shot + wipe kamera terbang, tetapi tidak punya multi-view, foot planting, putaran, settle, maupun kontak tangan; proof baru punya semua itu dengan angka di bagian 3, dengan 2 FAIL gate gaya episode penuh.

### 7.6 File terkunci (hash sebelum = sesudah, `LOCKED-FILES-SHA256.txt`)
- `dontol-episode-export-243/script/SCRIPT.md` — `c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4` (tetap)
- `dontol-episode-export-243/script/SCRIPT-BERSIH.md` — `5d0c6f684baef233bf3b03ac09f3d98911101101e7e41ca16b3c3bfad356a2de` (tetap)
- `dontol-episode-export-243/script/script-lock.json` — `2b67cc594a122e9e738e75b4fa92fbbf382b65d30eb61b8973ac0b85b82ddb36` (tetap)
- `web/rick.js`, `web/cast.js`, `web/paint.js`, `web/motion.js` — SHA-256 identik dengan base `32edcebe` (diff kosong).
- Audio/VO/subtitle/master mix: tidak disentuh. Portrait/Landscape selector: tetap `PLANNED / DORMANT / NOT IMPLEMENTED` (tidak ada flag/selector baru).

## 8. Cara menjalankan ulang proof
Dari root repo, di folder `dontol-episode-export-243/rebuild/fiksi-ricksclips-faithful/` (butuh Node >= 22, Playwright + Chromium headless shell, ffmpeg, python3 + numpy + PIL):
```bash
# 1) still 1080x1920
node tools/render.mjs "$PWD/web" still  out/stills "motion-walk-profile,motion-view-three-quarter,motion-view-profile,motion-view-back,motion-view-front,motion-view-three-quarter-back,motion-contact-sack,motion-contact-pakdarma,motion-fence-kids,motion-wide-yard,env-office-parcels,env-office-wide" 0.95 1080 1920 2
# 2) 360 frame (bisa dipecah dua proses paralel, RESUME=1 melanjutkan yang sudah ada)
RESUME=1 node tools/render.mjs "$PWD/web" frames out/frames "0-359" 1 0.92 1080 1920 0
# 3) encode
ffmpeg -y -v error -framerate 30 -i out/frames/f%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 17 -preset slow -movflags +faststart out/fiksi-motion-proof-12s-1080x1920.mp4
# 4) QC
python3 qa_motion.py out/fiksi-motion-proof-12s-1080x1920.mp4   # gate Style Kit
# window.qcTrace() di halaman (lihat source/tools atau qa/motion-trace.json) memberi jejak per frame
```
Di VM ini Chromium dijalankan lewat wrapper `env-sysroot/run.sh` (LD_LIBRARY_PATH + FONTCONFIG_FILE) dan Playwright dipasang di root workspace; di mesin biasa cukup `node tools/render.mjs ...` setelah `npm i playwright && npx playwright install chromium`. Waktu render terukur di VM ini: still 5,6-10,9 dtk/item; frame 1080x1920 msaa 0: 5,6-7,8 dtk/frame per proses (dua proses paralel ~3,3-5 dtk/frame gabungan).

## 9. Keterbatasan & masalah yang tersisa
1. **Gate `qa_motion.py` 2 FAIL** (avg moving area 29,69% ; composition change 5,98 dtk) dan pull-back LOW — konsekuensi proof satu beat; bukan gate episode penuh.
2. **Crossfade view:** transisi antar view memakai overlay alpha 1-4 frame; pada transisi cepat terlihat 1 frame "morph" abu-abu (f78, f200, f265) dan wajah ganda 2-3 frame saat jalan lambat (f64-66). Tidak berkedip, tetapi bukan morph bersih.
3. **Billboard 2D:** kartu selalu menghadap kamera; tangan dikunci ke titik kontak dunia secara proyeksi layar. Bidang kartu Dontol kecil (z=-3,02) berada 6-7 cm di depan titik kontak permukaan karung (z=-3,084..-3,089); Pak Darma nyaris sebidang (0-1,5 cm). Dari kamera proof tangan tampak menempel di permukaan karung tanpa celah/menembus; dari sudut samping ekstrem ilusi ini akan pecah.
4. **Lengan tanpa IK:** lengan lurus (gaya Ricks) saat menjangkau; tidak ada tekukan siku.
5. **Kaki saat berputar:** langkah putar 26 derajat per langkah (kaki tanam, tidak sliding) tetapi bentuknya sederhana (silang pendek); tidak ada langkah ganda/menyeret.
6. **Occlusion shot 2:** kamera y 2,55 dari luar pagar; piket menutupi kaki & badan bawah anak-anak, dan anak-anak (kepala besar) berdiri di depan bagian tengah halaman. Tangan yang menepuk (y 0,60-0,70 m) tampak di atas kepala mereka & pagar, tetapi tokoh utama hanya ~21% tinggi frame di 1080p. Still close-up `motion-contact-sack.png` & `motion-contact-pakdarma.png` memperlihatkan kontak dari dekat.
7. **Latar hidup minim:** hanya 4 ayam (dijauhkan dari jalur kamera) + awan; tidak ada aktor latar tambahan karena tidak ada di naskah beat ini.
8. **Kantor:** tidak ikut dirender di video; hanya 2 still untuk memeriksa kardus kraft.
9. **Dukungan multi-view terbatas 4 karakter** (lihat bagian 4).
10. **Verifikasi:** SELF-QC / UNVERIFIED; belum ada verifier independen, approval user, atau pemutaran penuh oleh manusia. Agent hanya decode penuh + scan frame + review still/contact sheet/strip.

## 10. Langkah teknis berikutnya
1. User memutar MP4 penuh + membuka `REVIEW-INDEX.html`/contact sheet, lalu approve atau minta revisi (framing shot 2, durasi, view art).
2. Bila disetujui: perluas `views.js` ke karakter lain (`dontol`, `raka`, `busari`, `nadia`, `dimas`) dan ganti aturan campuran `MULTIVIEW`.
3. Pertimbangkan crossfade hanya saat heading lambat atau morph berbasis feathered wipe untuk menghilangkan frame "morph" abu-abu.
4. Pertimbangkan IK 2-tulang sederhana untuk lengan yang menjangkau.
5. Verifikasi independen (agent/proses lain) sebelum menyebut fondasi visual final.
