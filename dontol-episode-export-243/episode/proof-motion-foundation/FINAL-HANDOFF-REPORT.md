# FIKSI — FINAL HANDOFF REPORT (audit Freebuff1 → GitHub)

- Tanggal audit: 2027-01-02
- Repository: `nikmatpertama-sys/Fiksi`
- Branch kerja: `rebuild/fiksi-threejs-motion-foundation-20270102`
- Base satu-parent: `32edcebe81fde6bc6f111f0efae03077ce627eef`
- Commit pekerjaan yang diaudit: `477ef5d549158b651f0028a37c139871e719e80b`
- Commit laporan ini: commit berikutnya di HEAD branch (lihat [daftar commit branch](https://github.com/nikmatpertama-sys/Fiksi/commits/rebuild/fiksi-threejs-motion-foundation-20270102)); laporan tidak mengubah source atau hasil render.
- Status keseluruhan: **PROOF 12 dtk, BUKAN EPISODE PENUH — SELF-QC / UNVERIFIED.** Bukti pendukung utama ada, tetapi ada 2 FAIL gate `qa_motion.py`, artefak visual crossfade yang lebih luas dari klaim laporan lama, dan beberapa kontradiksi dokumentasi (bagian 14).

Tautan penting:

- [Commit pekerjaan 477ef5d5](https://github.com/nikmatpertama-sys/Fiksi/commit/477ef5d549158b651f0028a37c139871e719e80b)
- [Branch kerja](https://github.com/nikmatpertama-sys/Fiksi/tree/rebuild/fiksi-threejs-motion-foundation-20270102)
- [Laporan ini di GitHub](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/FINAL-HANDOFF-REPORT.md)
- [MP4 proof](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/scene-proof/fiksi-motion-proof-12s-1080x1920.mp4)
- [Contact sheet](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/scene-proof/contact-sheet.jpg)
- [Review index offline](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/REVIEW-INDEX.html)

---

## 1. Ringkasan kondisi pekerjaan terakhir

Pekerjaan terakhir menambahkan fondasi gerak Three.js untuk Fiksi dan merendernya sebagai proof Portrait 9:16:

- **Satu commit** setelah base: `477ef5d5` (84 file berubah: 81 file baru, 3 file diubah; tidak ada file dihapus).
- **Proof**: 12,000 dtk, 1080×1920, 30 fps, 360 frame, H.264 High yuv420p, 8.524.643 byte, **hanya video, tanpa audio**.
- **Isi**: 2 shot (`walk` f0–309, `yard` f310–359). Dontol kecil berjalan 3,82 m, berhenti, berputar 180°, menggeleng, melangkah ke karung, lalu menepuk karung #4; Pak Darma menepuk karung #6; kidA dan kidB menonton dari balik pagar piket.
- **Yang ditambahkan**: `web/views.js` (5 view 2D: front, 3/4, profile, 3/4-belakang, back), `web/locomotion.js` (kaki tanam di koordinat dunia), timeline/kamera proof baru di `web/story.js`, integrasi di `web/main.js`, perbaikan environment P1 (karung goni membengkak, keranjang anyam, kardus kraft, gerbang 0,7 m), paket bukti di `episode/proof-motion-foundation/`.
- **Engine**: Three.js saja. Tidak ada Blender/EEVEE, tidak ada file `.blend`.
- **Naskah dan renderer terkunci**: `SCRIPT.md`, `SCRIPT-BERSIH.md`, `script-lock.json`, `web/rick.js`, `web/cast.js`, `web/paint.js`, `web/motion.js` **identik dengan base** (diverifikasi ulang di audit ini).
- **Batas**: proof, bukan episode penuh. Audio/VO/subtitle tidak disentuh. Selector Portrait/Landscape tetap tidak diimplementasikan. Tidak ada verifier independen; pemutaran penuh oleh manusia belum tercatat.
- **Kondisi GitHub sebelum laporan ini**: remote `main` = `39b47f6ac7fac992922b53631b400a778ab1b2e0` (tidak berubah); remote branch kerja = local HEAD = `477ef5d549158b651f0028a37c139871e719e80b`; working tree bersih (sebelum file laporan ini dibuat).

## 2. Repository, branch, base SHA, HEAD SHA

| Item | Nilai |
|---|---|
| Repository | `https://github.com/nikmatpertama-sys/Fiksi` |
| Branch kerja | `rebuild/fiksi-threejs-motion-foundation-20270102` |
| Base (satu-parent) | `32edcebe81fde6bc6f111f0efae03077ce627eef` (parent: `01da764d609b70c3b9f3b83b0591bcc28d1b2979`) |
| HEAD yang diaudit | `477ef5d549158b651f0028a37c139871e719e80b` — `Add Three.js multi-view motion foundation proof (12 s Portrait, self-QC)` |
| Author/committer | `Freebuff <noreply@freebuff.com>`, 2027-01-02T12:33:36+00:00 |
| HEAD remote sebelum laporan | `477ef5d549158b651f0028a37c139871e719e80b` (sama dengan lokal) |
| `main` remote | `39b47f6ac7fac992922b53631b400a778ab1b2e0` (tidak disentuh) |
| HEAD setelah laporan ini | commit laporan di branch yang sama; remote disamakan sebelum sesi berakhir (lihat [commit list](https://github.com/nikmatpertama-sys/Fiksi/commits/rebuild/fiksi-threejs-motion-foundation-20270102)) |
| PR / merge | Tidak ada |

## 3. Riwayat commit yang relevan

1. `01da764d` — `Rebuild visual Fiksi dengan Ricks Clips Style Kit (proof 16,5 dtk, self-QC)` (nenek dari base).
2. `32edcebe` — `Upgrade environment 3D + integrasi 2D/3D, proof Portrait 1080x1920 (self-QC)` (base tugas motion foundation; menyimpan baseline `episode/proof-environment/`).
3. `477ef5d5` — `Add Three.js multi-view motion foundation proof (12 s Portrait, self-QC)` (satu-satunya commit pekerjaan yang diaudit).
4. Commit dokumentasi berikutnya — berisi `FINAL-HANDOFF-REPORT.md` ini.

Tidak ada commit lain di branch ini setelah `477ef5d5` sebelum laporan ini dibuat.

## 4. Daftar lengkap file yang berubah di `477ef5d5`

Total **84 file** (`git diff --name-status 32edcebe..477ef5d5`): 81 `A`, 3 `M`, 0 `D`.

### 4.1 Source aplikasi (6 file)

| Status | Path |
|---|---|
| M | `dontol-episode-export-243/rebuild/fiksi-ricksclips-faithful/README.md` |
| A | `dontol-episode-export-243/rebuild/fiksi-ricksclips-faithful/docs/MOTION-FOUNDATION-REPORT.md` |
| A | `dontol-episode-export-243/rebuild/fiksi-ricksclips-faithful/web/locomotion.js` |
| M | `dontol-episode-export-243/rebuild/fiksi-ricksclips-faithful/web/main.js` |
| M | `dontol-episode-export-243/rebuild/fiksi-ricksclips-faithful/web/story.js` |
| A | `dontol-episode-export-243/rebuild/fiksi-ricksclips-faithful/web/views.js` |

`web/index.html` tidak diubah. Tidak ada file terkunci yang berubah.

### 4.2 Paket proof `dontol-episode-export-243/episode/proof-motion-foundation/` (78 file)

**Root dokumen (8):**
`BRANCH-AND-SHA.txt`, `LOCKED-FILES-SHA256.txt`, `MANIFEST.json`, `README-REVIEW-FIRST.md`, `REPORT.md`, `REVIEW-INDEX.html`, `SHA256SUMS.txt`, `STYLE-MATCH-REVIEW.md`.

**Lisensi (2):** `UPSTREAM-LICENSES/LICENSE-StyleRicksClipskit-MIT.txt`, `UPSTREAM-LICENSES/THIRD_PARTY_NOTICES.md`.

**Log (2):** `logs/render.log`, `logs/renderB.log`.

**QA (10):** `qa/BASELINE-COMPARE.md`, `qa/QA-MOTION-BASELINE-RAW.txt`, `qa/QA-MOTION-RAW.txt`, `qa/decode-check.txt`, `qa/ffprobe.txt`, `qa/frame-scan-summary.txt`, `qa/frame-scan.json`, `qa/metrics-motion.json`, `qa/metrics-video.json`, `qa/motion-trace.json`.

**Scene proof (38):**
- `scene-proof/fiksi-motion-proof-12s-1080x1920.mp4`
- `scene-proof/contact-sheet.jpg`
- `scene-proof/sequential/f0000.jpg` sampai `scene-proof/sequential/f0350.jpg` kelipatan 10 (36 file: f0000, f0010, f0020, f0030, f0040, f0050, f0060, f0070, f0080, f0090, f0100, f0110, f0120, f0130, f0140, f0150, f0160, f0170, f0180, f0190, f0200, f0210, f0220, f0230, f0240, f0250, f0260, f0270, f0280, f0290, f0300, f0310, f0320, f0330, f0340, f0350).

**Salinan source (6):** `source/changes-vs-base.patch`, `source/tools/render.mjs`, `source/web/locomotion.js`, `source/web/main.js`, `source/web/story.js`, `source/web/views.js`.

**Stills (12):**
`stills/env-office-parcels.png`, `stills/env-office-wide.png`, `stills/motion-contact-pakdarma.png`, `stills/motion-contact-sack.png`, `stills/motion-fence-kids.png`, `stills/motion-view-back.png`, `stills/motion-view-front.png`, `stills/motion-view-profile.png`, `stills/motion-view-three-quarter-back.png`, `stills/motion-view-three-quarter.png`, `stills/motion-walk-profile.png`, `stills/motion-wide-yard.png`.

**Ditambahkan oleh audit ini (tidak termasuk 84 file di atas):**
`FINAL-HANDOFF-REPORT.md` (file ini). `MANIFEST.json` dan `SHA256SUMS.txt` tidak mencantumkan dirinya sendiri dan tidak mencantumkan laporan ini; itu sebabnya `MANIFEST.json` berisi 76 file sedangkan folder proof berisi 78 file sebelum laporan ini.

## 5. Penjelasan perubahan setiap file penting

| File | Peran dan isi | Fallback / catatan |
|---|---|---|
| `web/views.js` (baru, 348 baris) | Drawer karakter 2D multi-arah additive. 5 view: `front`, `three-quarter`, `profile`, `three-quarter-back`, `back`. Impor hanya `CAST` dari `cast.js` (tidak mengubah `rick.js`/`cast.js`). Warna, outline, kepala putih, rambut/topi/pakaian per view; ekspresi mengikuti `rick.js`; `MULTIVIEW = ['dontolkecil','pakdarma','kidA','kidB']`; `viewName(delta)`, `drawCharView(g, who, delta, o)`, `K_UNIT`, `ORIGIN_Y`, `SCALE`. Crossfade memakai overlay alpha di kanvas sementara 1200×2000. | Karakter di luar `MULTIVIEW` memakai kartu depan `rick.js` lewat jalur lama `a.draw`. Gaya rambut `curly`, `spiky`, `long`, `bun` hanya komentar dan jatuh ke bentuk standar. Outfit selain `school`, `overalls`, `tee` jatuh ke blok bawah generik. |
| `web/locomotion.js` (baru, 93 baris) | `buildWalker({frames, bodyAt, s, K, stepLen, turnStepDeg, liftH, lat, bobAmp})` menghitung gait deterministik untuk semua frame. Kaki ditanam di koordinat dunia; target langkah dihitung dari badan + heading frame berikutnya; berhenti hanya mendaratkan kaki yang sedang ayun, tidak memulai langkah baru. Menghasilkan `L/R {dx, lift}`, `bob`, `swing`, `delta`, `sgn`, `drive`, `moving`, dan `stats {slideMax, slideEvents, stanceFrames, swingFrames, steps}`. Ekspor `deltaToCam`, `wrapDeg`, `rad`. | Tidak ada IK. Gait hanya untuk Dontol kecil; Pak Darma dan anak-anak statis. `slideMax/slideEvents` diukur dari data gait sendiri, bukan dari pelacakan piksel independen. |
| `web/story.js` (diubah, 272 baris) | Rencana proof 12,0 dtk / 360 frame / 30 fps / 2 shot. `SHOTS`, `LIGHTS`, `CAMS.walk` (f0–309, FOV 50→33, kamera masuk gerbang) dan `CAMS.yard` (f310–359, y 2,55, FOV 35→34). `dofAt`, `SACKS`/`SACK_X`/`sackRadius`/`sackPoint`, timeline `T`, lintasan Catmull-Rom `P0..P4` (tanpa duplikasi endpoint), `walkS`, `kidBody`, `KID_WALKER`, `kidHandTarget` (karung #4, ang −40°, t0 0,68, amp 0,045), `pdHandTarget` (karung #6, ang −25°, t0 0,74, amp 0,05), posisi anak `KIDA_POS`/`KIDB_POS`, `actorsAt`, `fxAt` (kosong), `STILLS`, `STILL_LIGHTS`. | Rencana lama 16,5 dtk/495 frame sudah diganti; `fxAt` selalu `[]`. Only `MULTIVIEW` diimpor tetapi tidak dipakai langsung di file ini. |
| `web/main.js` (diubah, 652 baris) | Engine set 3D Three.js (adaptasi Style Kit): material toon, tekstur lukis, sky, lampu bayangan, pass ink normal+depth, DOF, kartu billboard unlit, contact blob, kamera. `drawActors` memakai `drawCharView` untuk aktor `views:true` di `MULTIVIEW` dan mengubah `handWorld` menjadi `handR` lokal (proyeksi layar). P1 environment: karung goni `LatheGeometry` membengkak + lipatan + leher + tali + label `PADI SUKAMAJU`; keranjang anyam (hoop, tiang, dua gagang, gundukan padi); kardus kraft; pagar dengan celah gerbang 0,7 m (x 58,9–59,6) dan tiang gerbang; papan `AGEN SUKAMAJU` di x 56,35; 4 ayam dijauhkan dari jalur kamera. `window.qcTrace()`, `window.renderStill`, override kamera/cahaya still. | Set kantor lama masih ada di file dan dipakai 2 still (`env-office-*`) tetapi tidak muncul di timeline video. Blok karung lama hanya dikomentari (`/* LEGACY-SACKS ... */`), tidak dihapus. Tangan 2D ditempatkan lewat proyeksi lokal, bukan fisika 3D. Tidak ada selector Portrait/Landscape, audio, atau subtitle di kode aplikasi. |
| `README.md` (diubah) | Bagian "Motion foundation (2027-01-02)" ditambahkan di bawah README lama. | Bagian "Arsitektur implementasi" di atasnya masih mendeskripsikan proof 16,5 dtk/5 shot/wipe kantor→kampung yang sudah tidak sesuai `story.js` terbaru (lihat bagian 14). |
| `docs/MOTION-FOUNDATION-REPORT.md` (baru) | Ringkasan modul, timeline, cara render ulang, dan rujukan ke `REPORT.md`. | Sama dengan laporan proof; ikut mewarisi klaim crossfade yang keliru. |
| `episode/proof-motion-foundation/**` (baru) | Paket bukti mandiri: MP4, contact sheet, 36 frame sekuensial, 12 still, 10 file QA, laporan, salinan source, log, lisensi, hash. | `MANIFEST.json` hanya mencantumkan 76 file (tanpa dirinya, tanpa `SHA256SUMS.txt`, tanpa laporan ini). `BRANCH-AND-SHA.txt` ditulis sebelum commit dan berisi "see git log -1" untuk SHA commit. |

## 6. Arsitektur dan mekanisme yang sudah diterapkan

Alur render per frame:

1. `story.js` menentukan shot, kamera (`camAt`), DOF, cahaya, dan state aktor per frame (`actorsAt`) secara deterministik (tanpa akumulasi state antar-frame).
2. Untuk Dontol kecil, `kidBody(f)` memberi posisi/heading; `KID_WALKER` (dihitung di load dari semua frame) memberi pose gait `{L, R, bob, swing, delta}`.
3. `actorsAt(f, camPos)` menghitung sudut relatif kamera `delta = heading − atan2(camX − x, camZ − z)`, memilih/mencampur view 2D, dan mengisi target tangan dunia (`kidHandTarget`/`pdHandTarget`) untuk kontak karung.
4. `main.js → drawActors` menempatkan kartu billboard di dunia, memutar menghadap kamera, menggambar contact blob dan cast shadow, lalu memanggil `drawCharView` untuk aktor multi-view. Target tangan dunia diproyeksikan ke koordinat lokal kanvas (`handR`); lengan digambar dari bahu ke tangan itu.
5. Render Three.js: scene → target warna (MSAA), pass normal+depth untuk ink outline, pass DOF, komposit akhir. Tidak ada pass audio.
6. `window.qcTrace()` mengembalikan 360 baris jejak (posisi, heading, delta, view, gait, bob, target tangan, status kontak) untuk QC.

Mekanisme yang benar-benar ada di kode:

- **Multi-view**: 5 gambar terpisah per karakter, dipilih dari `|delta| / 45°`; blend hanya di dekat sudut tengah antar-view (±5°/45° dalam satuan indeks) dengan smoothstep alpha; mirror untuk `delta < 0`.
- **Foot planting**: selama fase stance, posisi dunia kaki (`plant`) tidak berubah; `dx` lokal dihitung ulang dari `plant` dan body/heading tiap frame. Fase swing memakai interpolasi halus dari plant lama ke target plant baru. `turnStepDeg = 26°`, langkah jalan 0,36 m, lift 0,075 m, `lat = 0,075 m`.
- **Stop / settle**: drive gait hanya dari perubahan posisi + perubahan heading; saat drive ~0, hanya kaki yang sudah swing yang diselesaikan (maks tambahan 0,11 fase). Settle setelah jalan memakai amplop `exp(-t·7,5)` untuk bob/lean/headTilt. Menggeleng 2 siklus di f228–248 (`headDx` 7,5 px, `headTilt` 4,5°).
- **Kamera**: `walk` mulai di luar pagar (posisi [59,42; 1,72; 5,75]) masuk melalui celah gerbang 0,7 m, berakhir di [58,98; 1,30; 0,96]; `yard` cut ke [61,05; 2,55; 6,90] look [60,95; 0,95; −3,10]. Ada napas kamera kecil (0,008 m) dan roll `0,5·sin(0,045f)+0,2·sin(0,11f+1)` (maks 0,699°).
- **Environment P1**: semua 6 karung memakai geometri lathe + deformasi lipatan; label bidang di z lokal 0,368; 3 keranjang anyam; kardus kraft di kantor; pagar piket memiliki celah nyata 0,7 m; 4 ayam beranimasi; awan bergerak.
- **Label motion test**: komentar `story.js` menyatakan ini *"isolated motion test — bukan perubahan naskah"* di dalam Beat 2; tidak ada aksi/karakter/prop baru di luar beat.

## 7. Hasil visual yang benar-benar tersedia

| Bukti | Lokasi | Keterangan |
|---|---|---|
| MP4 proof | [scene-proof/fiksi-motion-proof-12s-1080x1920.mp4](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/scene-proof/fiksi-motion-proof-12s-1080x1920.mp4) | 12,000 dtk, 360 frame, 1080×1920, 30 fps, H.264 High yuv420p, 8.524.643 byte, SHA-256 `fd69a49f8ef3e97218b9427d22819acf0fbb0461dbdd9dfab606e57b5db3061f`; hanya 1 stream video (tanpa audio) |
| Contact sheet | [scene-proof/contact-sheet.jpg](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/scene-proof/contact-sheet.jpg) | 12 frame kunci berlabel: f0, f22, f50, f92, f120, f150, f207, f232, f262, f288, f310, f336 |
| Frame sekuensial | [scene-proof/sequential/](https://github.com/nikmatpertama-sys/Fiksi/tree/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/scene-proof/sequential) | 36 frame, tiap 10 frame (540×960) |
| 12 still | [stills/](https://github.com/nikmatpertama-sys/Fiksi/tree/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/stills) | 1080×1920: 5 view karakter, walk profile, 2 kontak tangan, fence kids, wide yard, 2 kantor |
| Review index | [REVIEW-INDEX.html](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/REVIEW-INDEX.html) | Galeri offline dengan pemutar MP4 dan gambar relatif |

Yang dibuka langsung saat audit ini:

- Contact sheet (12 frame) dan frame sekuensial tersimpan `f0060`, `f0080`, `f0200`, `f0330`.
- Still `motion-contact-sack.png`, `motion-contact-pakdarma.png`, `motion-fence-kids.png`.
- Frame tambahan yang diekstrak dari MP4 (tidak tersimpan di repo, tetapi dapat direproduksi dari MP4): f64, f65, f66, f78, f100, f108, f110, f117, f200, f201, f265, f310.

Temuan visual konkret:

1. **Multi-arah dan siluet**: front (f232), 3/4 (f50), profile (f207), 3/4-belakang (f310), dan back (f60/f80/f200) terbaca sebagai gambar berbeda; tidak ada kartu yang menjadi garis tipis. Identitas 2D (kepala putih, outline cokelat tua, pakaian) terjaga.
2. **Crossfade — lebih luas dari klaim laporan lama**:
   - f64, f65, f66: wajah/badan ganda transparan (3 frame; sesuai klaim lama).
   - f78: morph abu-abu jelas dengan dua arah kepala bercampur (sesuai klaim lama).
   - **f101–f116: 16 frame berturut-turut berada di blend 6%–95% antara `three-quarter-back` dan `back`; pada f108 dan f110 terlihat lengan dan kaki ganda transparan.** Ini tidak disebut di laporan lama, yang menyatakan "1–4 frame per transisi".
   - f201: blend 45% (profile ↔ 3/4-belakang), tampak bayangan wajah pudar; tidak disebut laporan lama.
   - **f200 dan f265 bersih**: f200 adalah 3/4-belakang murni (delta 118,38°; blend 100% ke view belakang), f265 hanya blend 5% (delta 107,99°). Klaim lama bahwa f200/f265 adalah "frame morph abu-abu" tidak didukung bukti.
3. **Kontak tangan**:
   - Still `motion-contact-sack.png` (f322): Dontol kecil profile, telapak tangan tampak menempel di permukaan karung #4 dekat label. Terbaca cukup jelas.
   - Still `motion-contact-pakdarma.png` (f336): Pak Darma 3/4 menghadap kamera, lengan lurus ke bawah, tangan menyatu dengan badan/karung di sisi kanan; kontak ke karung #6 **kurang terbaca secara visual** tanpa membuka data target. Ini keterbatasan bukti visual, bukan berarti target tidak ada.
   - `motion-fence-kids.png`: kepala anak-anak sangat besar di tengah depan dan menutupi sebagian badan tokoh; tangan Dontol kecil terlihat di kiri kepala anak, tangan Pak Darma kurang jelas.
   - f330 (shot yard): kedua target tangan berada sedikit di atas garis puncak kepala anak-anak (terlihat di frame), tetapi tokoh utama kecil (~21% tinggi frame) dan kepala anak-anak mendominasi tengah/bawah frame.
4. **Occlusion/skala**: pagar piket menutupi badan bawah anak-anak; anak-anak berada di belakang pagar; Dontol kecil dan Pak Darma berada di belakang anak-anak. Skala kartu konstan (Dontol kecil 0,95; Pak Darma 1,0; anak 0,92).
5. **Kamera**: tidak ada zoom/pan berlebihan; satu cut di f310 terlihat jelas (MAD 49,487). f310 adalah cut, bukan morph.
6. **Environment P1**: karung membengkak dan berlabel `PADI / SUKAMAJU` terlihat di frame; keranjang anyam terlihat di foreground; 2 still kantor memperlihatkan kardus kraft dan label paket; gerbang 0,7 m terlihat di f0–f50.

## 8. Hasil QC lengkap dengan angka aktual

### 8.1 Syntax / load

| Pemeriksaan | Hasil | Bukti |
|---|---|---|
| `node --check web/views.js` | OK | dijalankan ulang di audit ini |
| `node --check web/locomotion.js` | OK | dijalankan ulang di audit ini |
| `node --check web/story.js` | OK | dijalankan ulang di audit ini |
| `node --check web/main.js` | OK | dijalankan ulang di audit ini |
| Halaman proof dimuat tanpa `pageerror` dan 360 frame + still dirender | Dilaporkan lulus pada pekerjaan asli; log `render.log` dan `renderB.log` tidak memuat baris `ERR`/`page error` | Tidak dirender ulang di audit ini (tidak perlu render ulang); log: [render.log](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/logs/render.log), [renderB.log](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/logs/renderB.log) |

### 8.2 FFprobe dan decode penuh (diulang di audit)

| Metrik | Nilai aktual |
|---|---|
| Codec | h264, profile High |
| Resolusi | 1080×1920 |
| Pixel format | yuv420p |
| `r_frame_rate` / `avg_frame_rate` | 30/1 / 30/1 |
| `nb_frames` / `nb_read_frames` | 360 / 360 |
| Durasi stream / format | 12,000000 s / 12,000000 s |
| Bitrate stream / format | 5.679.588 / 5.683.095 bps |
| Ukuran | 8.524.643 byte |
| Stream | hanya 1 stream: `0,h264,video` (tidak ada audio) |
| `ffmpeg -v error -xerror -i <mp4> -f null -` | exit 0, stderr 0 byte |
| SHA-256 MP4 | `fd69a49f8ef3e97218b9427d22819acf0fbb0461dbdd9dfab606e57b5db3061f` (cocok `MANIFEST.json`) |
| SHA-256 contact sheet | `0e20a04c01ad64f4c69ca40af9c73d6dd897f87c2f525c00cd2a002b7f8428ce` (cocok `MANIFEST.json`) |

File: [ffprobe.txt](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/ffprobe.txt), [decode-check.txt](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/decode-check.txt).

### 8.3 Scan 360 frame

Sumber: [frame-scan.json](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/frame-scan.json) dan [frame-scan-summary.txt](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/frame-scan-summary.txt).

| Metrik | Nilai aktual |
|---|---|
| Frame | 360 |
| Freeze frame | 0 (`[]`) |
| Pop event | 0 (`[]`) |
| Cut frame | f310, MAD 49,487 (270×480) |
| MAD non-cut | median 3,205; p95 12,968; maks 20,181 (f78) |
| Rentang luma | 57,31–103,85 |
| Flag flicker (lonjakan luma > 1,2) | 19 event: f9–11, f13, f14, f18, f64–66, f77–79, f201–202, f208, f261, f266, f308–309 |
| Interpretasi | Event luma = perubahan konten (pagar/tiang menyapu lensa, crossfade, membalik badan). **Audit ini menemukan sebagian event (f64–66, f78, f201) adalah artefak crossfade, bukan kedipan render.** Tidak ada frame kosong/gagal. |

### 8.4 `qa_motion.py` (gate Style Kit; dijalankan ulang di audit, hasil identik)

Sumber: [QA-MOTION-RAW.txt](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/QA-MOTION-RAW.txt). Skrip: `dontol-episode-export-243/episode/proof-environment/qa/qa_motion.py`.

| Metrik | Nilai aktual | Target | Status |
|---|---|---|---|
| anything moving % | 100,00 | ≥ 95 | PASS |
| local (non-camera) moving % | 100,00 | ≥ 91 | PASS |
| dead frames % | 0,00 | ≤ 4,5 | PASS |
| longest dead stretch s | 0,00 | ≤ 0,7 | PASS |
| avg moving area % | 29,69 | ≥ 30 | **FAIL** (−0,31) |
| composition change every s | 5,98 | ≤ 2,2 | **FAIL** (proof 12 dtk, 1 cut = 2 event komposisi) |
| hard cuts | 0,00 | ≤ 2 | PASS (cut f310 tidak terdeteksi detektor histogram karena palet sama) |
| camera roll frames % (advisory) | 30,36 | ≥ 25 | ok |
| pull-back frames % (advisory) | 0,28 | ≥ 14 | **LOW** |

Catatan audit penting:

- Skrip mencetak `RESULT: 2 FAIL(S)` tetapi **exit code proses 0**. Jangan mengandalkan exit code untuk gate ini; baca output.
- Header skrip menyebut `359 frames` karena membandingkan 359 pasang frame berurutan dari 360 frame; ffprobe tetap 360 frame.
- Gate ini ditulis untuk episode penuh banyak shot; proof satu beat dengan satu cut memang sulit memenuhi `composition change`. Tidak ada upaya mengubah ambang atau menambah shot palsu. Dua FAIL tetap FAIL dan tidak diklaim PASS.

### 8.5 Perbandingan baseline (`32edcebe` / `episode/proof-environment/`)

Sumber: [BASELINE-COMPARE.md](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/BASELINE-COMPARE.md), [QA-MOTION-BASELINE-RAW.txt](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/QA-MOTION-BASELINE-RAW.txt).

| Metrik | Baseline (16,5 dtk, 495 frame, 5 shot) | Proof baru (12,0 dtk, 360 frame, 2 shot) |
|---|---|---|
| anything moving % | 100,00 | 100,00 |
| local moving % | 100,00 | 100,00 |
| dead frames % | 0,00 | 0,00 |
| avg moving area % | 39,43 | 29,69 |
| composition change every s | 1,37 | 5,98 |
| hard cuts | 1,00 | 0,00 (scan sendiri: cut f310) |
| camera roll frames % | 76,92 | 30,36 |
| pull-back frames % | 32,59 | 0,28 |
| Hasil | PASS | 2 FAIL + LOW |

Baseline adalah proof environment 16,5 dtk (5 shot, kamera terbang, wipe) dengan `scene-proof/fiksi-env-proof-16s-1080x1920.mp4` (SHA-256 `ab477e3cd5ae073ff5669ca5d7f912cf6eb7db57661149a3caa3f3172985bd10`). Baseline tidak punya multi-view, foot planting, putaran, settle, atau kontak tangan; proof baru punya itu semua dengan angka di bawah.

### 8.6 Metrik gerak (`metrics-motion.json` dan `motion-trace.json`)

Sumber: [metrics-motion.json](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/metrics-motion.json), [motion-trace.json](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/motion-trace.json).

| Metrik | Nilai aktual |
|---|---|
| Frame / fps / shot / cut | 360 / 30 / 2 (`walk`, `yard`) / f310 |
| Jarak jalan | 3,82 m |
| Kecepatan puncak | 0,824 m/s |
| Akselerasi / deselerasi | 14 frame / 20 frame |
| Panjang langkah | 0,36 m |
| Langkah total / fase jalan | 31 / 13 |
| Kaki sliding | `slideMax = 0 m`, `slideEvents = 0` |
| Sampel stance / swing | 442 / 278 |
| Kedua kaki tanam setelah putaran ke-3 | 47 frame (f313–359; f310–312 kaki kanan masih mendarat) |
| Heading maks per frame | 10,15°/frame |
| Perubahan view (delta) maks per frame | 10,12°/frame tanpa cut (di cut f310: 18,75°) |
| Total putaran halus | 360° |
| Cakupan view Dontol kecil (`metrics-motion.json`, berbobot blend) | front 40,5%; 3/4 77,8%; profile 76,3%; 3/4-belakang 82,1%; back 83,3% (jumlah 360%). Hitung frame per view dari trace dengan `viewName` (pembulatan tanpa bobot): front 40, 3/4 78, profile 77, 3/4-belakang 81, back 84 |
| Blend frame | 39 menurut `metrics-motion.json`; hitung ulang audit dari trace: 40 frame dengan 0 < t < 1 (perbedaan 1 frame di batas); rincian penting di bagian 14 |
| Run view murni terpanjang | front 39, 3/4 63, profile 50, 3/4-belakang 40, back 74 frame |
| Kontak Dontol kecil | 25 frame (f316–340), tinggi tangan 0,603–0,646 m, gerak tepuk 0,0428 m, rasio radius permukaan 1,000 |
| Kontak Pak Darma | 31 frame (f320–350), tinggi 0,656–0,703 m, gerak tepuk 0,0472 m, rasio radius permukaan 1,000 |
| Target tangan ada sepanjang kontak | ya untuk keduanya |
| Skala | Dontol kecil 0,95; Pak Darma 1,0; anak-anak 0,92 (dari `story.js`) |
| Kamera (dari trace, dihitung audit) | `walk`: maks 5,216 m/s, rata-rata 0,494 m/s; `yard`: maks 0,187 m/s, rata-rata 0,102 m/s |
| FOV | walk 33–50; yard 34–35 |
| Roll kamera (dari rumus `story.js`) | maks 0,699° |

Catatan: `metrics-motion.json` mencantumkan `camera.mean_speed_m_s = 0.44` dan `views.coverage_frames` berupa persentase; angka `0.44` tidak dapat direproduksi dari trace (lihat bagian 14), sedangkan `coverage_frames` adalah persentase cakupan per view (total 360 frame per view jika dihitung dari trace: front 40, three-quarter 78, profile 77, three-quarter-back 81, back 84).

### 8.7 Metrik video

Sumber: [metrics-video.json](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/metrics-video.json), resep 36×64 RGB.

| Metrik | Nilai |
|---|---|
| decoded frames | 360 |
| fps / durasi / resolusi | 30 / 12,0 s / 1080×1920 |
| luma_mean | 0,3224 |
| luma_p05 / p95 | 0,2592 / 0,3750 |
| black frames (luma < 0,02) | 0 |
| saturation_mean | 0,3010 |
| frame_diff_mean | 3,53 |
| frozen frames (diff < 0,2) | 0 |
| max_frame_diff | 44,95 (di cut f310) |

### 8.8 File terkunci (verifikasi ulang di audit)

| File | SHA-256 aktual | Status vs base |
|---|---|---|
| `dontol-episode-export-243/script/SCRIPT.md` | `c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4` | sama |
| `dontol-episode-export-243/script/SCRIPT-BERSIH.md` | `5d0c6f684baef233bf3b03ac09f3d98911101101e7e41ca16b3c3bfad356a2de` | sama |
| `dontol-episode-export-243/script/script-lock.json` | `2b67cc594a122e9e738e75b4fa92fbbf382b65d30eb61b8973ac0b85b82ddb36` | sama |
| `.../web/rick.js` | `9dcd7c763cb8675d07283d19c53ff7c79063aa08a2052f490cdc384d173e334a` | sama |
| `.../web/cast.js` | `f6da9ebf340a1828eb7eb9858abb3f1471f49eaf8bc703688bd2fa6604ad1ddc` | sama |
| `.../web/paint.js` | `90b342fc03a632aa192dc98debf2bcc2d6f8e33f5d3ffc2093360c1a90d65a71` | sama |
| `.../web/motion.js` | `d895b4d0531fbd1126596e8a558801660edab305c7bfd2d0544dcb64c4e4ffcd` | sama |

Bukti: [LOCKED-FILES-SHA256.txt](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/LOCKED-FILES-SHA256.txt). Tidak ada perubahan audio/VO/subtitle/master mix. Tidak ada selector Portrait/Landscape. `main` tidak berubah.

## 9. Semua PASS, FAIL, warning, dan error

**PASS (didukung bukti):**

- Syntax 4 file source: OK.
- Decode penuh 360 frame: exit 0, stderr 0 byte; ffprobe cocok 360/360, 30 fps, 1080×1920, 12,000 dtk.
- `qa_motion.py`: moving 100%, local 100%, dead 0%, longest dead 0 s, hard cuts 0.
- File terkunci: SHA-256 sama dengan base; script hash sama dengan nilai terkunci.
- Motion trace: slideMax 0, slideEvents 0, 31 langkah, 47 frame kedua kaki tanam setelah putaran, 25 + 31 frame kontak dengan rasio permukaan 1,000.
- Scan: 0 freeze, 0 pop, 1 cut direncanakan f310.
- Satu stream video saja (tanpa audio), tidak ada selector di kode aplikasi.
- Bukti visual: 5 view berbeda, berjalan, berhenti, putar 180°, menggeleng, kontak karung, occlusion pagar/anak, environment P1.

**FAIL (tidak diklaim PASS):**

- `qa_motion.py` `avg moving area %`: 29,69 vs target ≥ 30.
- `qa_motion.py` `composition change every s`: 5,98 vs target ≤ 2,2.
- `pull-back frames %`: 0,28 vs advisory ≥ 14 (LOW, bukan FAIL keras tetapi tidak memenuhi advisory).

**Warning / kelemahan yang terdokumentasi:**

- Crossfade view meninggalkan wajah ganda f64–66, morph abu-abu f78, **lengan/kaki ganda f101–116 (16 frame)**, dan blend sebagian f201. Laporan lama tidak menyebut f101–116/f201 dan salah menyebut f200/f265.
- Kontak tangan adalah proyeksi layar; kartu Dontol kecil berada sekitar 6,4–6,7 cm di depan titik kontak (z), Pak Darma sekitar 0,16–0,8 cm; tidak ada IK siku; lengan lurus.
- Tangan Pak Darma kurang terbaca dalam still `motion-contact-pakdarma.png` dan `motion-fence-kids.png`.
- Multi-view hanya 4 karakter; rambut/outfit tertentu fallback.
- Shot yard: kepala anak-anak mendominasi tengah/bawah frame; tokoh utama kecil (~21% tinggi frame).
- Kantor hanya 2 still; tidak di video; latar hidup minim (4 ayam + awan); `fxAt` kosong.
- `qa_motion.py` exit code 0 meski ada 2 FAIL; jangan pakai exit code sebagai gate.
- 19 flag flicker luma belum dipetakan satu per satu ke artefak/aksi di semua frame; audit hanya memeriksa sampel frame yang diekstrak dari MP4.

**Error runtime yang terlihat:** tidak ada di log render (`render.log`, `renderB.log` tidak memuat `ERR`/page error), tidak ada error FFmpeg. Tidak dilakukan render ulang untuk menguji load halaman di audit ini.

## 10. Masalah yang sudah diperbaiki (relatif terhadap baseline `32edcebe`)

- Kartu 2D satu arah diganti 5 view additive untuk 4 karakter; heading negatif di-mirror; view dipilih dari heading relatif kamera.
- Kartu yang diputar datar (tipis) pada baseline diganti siluet 2D per arah.
- Tidak ada langkah/floating card: gait dengan kaki ditanam di dunia (`slideMax 0`), fase swing/stance, bob, ayunan lengan, langkah putar.
- Tidak ada berhenti/putar/menggeleng: ditambahkan deselerasi 20 frame, settle teredam, putaran 180° di tempat, menggeleng 2 siklus, langkah ke karung.
- Tidak ada kontak tangan: target tangan Dontol kecil dan Pak Darma dikunci ke permukaan karung #4/#6 dengan gerak tepuk terukur, lalu lepas.
- Occlusion/yard: kamera shot 2 dinaikkan ke y 2,55; anak-anak dipindah ke balik pagar; papan `AGEN SUKAMAJU` dipindah ke x 56,35; ayam dijauhkan dari jalur kamera; lengan yang menepuk terlihat di atas kepala anak pada f330.
- Environment P1: karung kotak → lathe membengkak berlipat + tali + label; keranjang low-poly → anyaman dengan hoop/tiang/gagang; kardus tekstur kayu → kraft + label; pagar tanpa bukaan → celah gerbang 0,7 m dengan tiang.
- Bug logika yang sudah diperbaiki sebelum commit (terlihat di source sekarang): rumus `dx` lokal tanpa faktor `sgn` ganda; stop logic tidak lagi memulai langkah baru saat badan diam (hanya menyelesaikan swing yang sedang berjalan).

## 11. Masalah yang belum terselesaikan

1. **2 FAIL gate `qa_motion.py` + pull-back LOW** — konsekuensi proof satu beat; bukan gate episode penuh, tetapi tetap belum lulus.
2. **Crossfade ghosting/double exposure** — f64–66, f78, f101–116, f201. Terutama f101–116 adalah 16 frame berturut-turut dengan lengan/kaki ganda saat berjalan.
3. **Kontak tangan berbasis proyeksi layar** — offset z kartu Dontol kecil ~6,5 cm; dari sudut samping ekstrem ilusi kontak akan pecah; tidak ada occlusion 3D yang memotong tangan; tidak ada IK siku.
4. **Keterbacaan kontak Pak Darma** — target ada dan terukur, tetapi secara visual lengan lurus menyatu dengan badan/karung di still dan frame yard.
5. **Komposisi shot yard** — kepala anak-anak besar di tengah/bawah; tokoh utama kecil; tangan Pak Darma kurang menonjol.
6. **Multi-view terbatas 4 karakter** — `dontol`, `raka`, `busari`, `nadia`, `dimas`, dan rekan kantor masih kartu depan `rick.js`; rambut `curly/spiky/long/bun` dan outfit di luar 3 jenis fallback.
7. **Kantor tidak di video** — hanya 2 still; P1 kardus kraft tidak terlihat di MP4 proof.
8. **Latar hidup minim** — hanya 4 ayam + awan; `fxAt` kosong.
9. **Dokumentasi tidak konsisten** — lihat bagian 14; beberapa klaim laporan lama salah/berlebihan.
10. **Belum ada verifikasi independen / approval user / pemutaran penuh manusia.**
11. **Baseline 16,5 dtk tidak dapat direproduksi langsung dari `story.js` HEAD** karena rencana shot sudah diganti; baseline hanya tersimpan sebagai artefak di `proof-environment/` (bisa direproduksi dari base `32edcebe`).
12. **`MANIFEST.json`/`SHA256SUMS.txt` tidak mencakup laporan ini** dan tidak mencantumkan dirinya sendiri; `BRANCH-AND-SHA.txt` masih berisi placeholder "see git log -1".

## 12. Keterbatasan implementasi

- **Karakter tetap 2D cut-out**: kartu selalu billboard menghadap kamera; tidak ada rotasi 3D, tidak ada bayangan volume karakter selain blob dan cast shadow kartu.
- **Tangan/IK**: hanya satu target `handR`; lengan digambar dari bahu ke titik target dengan kurva sederhana; tidak ada sendi siku, pergelangan, atau tumbukan fisik.
- **Kontak objek**: diverifikasi lewat target matematis (`sackPoint`) dan proyeksi layar, bukan simulasi fisik; objek statis (tidak goyang saat ditepuk).
- **Gait**: deterministik dan sederhana (satu siklus sinus/bob); langkah putar 26°/langkah; tidak ada variasi langkah, kelelahan, atau langkah ganda.
- **View**: hanya 5 arah; blend berbasis alpha 2D; tidak ada morphing bentuk; mirroring seluruh kanvas untuk delta negatif.
- **Render**: satu lingkungan headless Chromium SwiftShader di VM; kualitas GPU/browser lain belum diuji; MSAA 0 untuk frame video (msaa 2 untuk still).
- **Timeline**: 2 shot, 1 cut, 12 dtk, 360 frame; tidak ada naskah/audio/VO/subtitle; selector Portrait/Landscape belum ada.
- **Environment**: sebagian set kantor lama masih ada di `main.js`; hanya sebagian environment yang tampil di video; 2 still kantor tidak membuktikan seluruh set kantor dalam gerak.
- **QC**: pengukuran slide/kontak berasal dari trace internal aplikasi, bukan pengukuran visual independen; frame scan memakai downscale 270×480 (luma/MAD) dan 36×64 (metrik video); tidak ada unit test atau CI.

## 13. Hal yang belum diverifikasi

- Verifikasi independen (manusia atau agen lain) atas MP4 dan QC.
- Pemutaran penuh 360 frame oleh manusia; audit ini hanya membuka contact sheet, 4 frame sekuensial tersimpan, 3 still, dan 12 frame yang diekstrak dari MP4.
- Semua 19 flag luma sudah dipetakan ke penyebab pastinya; baru sebagian yang dicek visual.
- Klaim foot planting di luar data trace (misalnya pengukuran piksel kaki terhadap tanah).
- Perilaku di browser interaktif, GPU nyata, dan browser selain Chromium headless.
- Halaman proof dimuat ulang dari nol di audit ini (tidak dilakukan karena tidak perlu render ulang).
- Dukungan cast selain 4 karakter multi-view; semua view untuk `dontol`, `raka`, `busari`, `nadia`, `dimas`, dan rekan kantor.
- Kualitas visual environment P1 dalam gerak (kardus kraft hanya 2 still; keranjang/karung hanya terlihat di beberapa frame).
- Kebenaran penuh seluruh kontradiksi dokumentasi selain yang tercantum di bagian 14.
- Integritas `SHA256SUMS.txt` setelah laporan ini ditambahkan (file laporan tidak termasuk daftar hash).

## 14. Perbedaan atau kontradiksi dokumentasi

| No | Klaim di dokumen | Bukti aktual | Penilaian |
|---|---|---|---|
| 1 | `STYLE-MATCH-REVIEW.md`, `README-REVIEW-FIRST.md`, `REPORT.md`: crossfade "1–4 frame per transisi", blend 39 frame | Trace + frame MP4: f101–f116 (16 frame berturut-turut) berada pada blend 6%–95%; f108/f110 menunjukkan lengan dan kaki ganda. Hitung ulang trace: 40 frame dengan 0 < t < 1 (f100/f117 di batas sangat kecil). `metrics-motion.json` menulis 39. | **Dokumen salah/understate.** Faktanya ada blend panjang 16 frame. |
| 2 | `REPORT.md`, `README-REVIEW-FIRST.md`, `STYLE-MATCH-REVIEW.md`: "1 frame morph abu-abu saat putar cepat (f78, f200, f265)" | f78: morph kuat (terkonfirmasi). f200: 3/4-belakang murni (delta 118,38°, t=1, gambar bersih). f265: blend 5% (delta 107,99°, gambar praktis bersih). f201: blend 45% (delta 111,98°, wajah pudar). | **Sebagian salah.** f200/f265 tidak mendukung klaim; f201 dan f101–116 terlewat. |
| 3 | `BASELINE-COMPARE.md` bagian 4: "slab billboard 10–14 cm di depan titik kontak" | `REPORT.md`: 6–7 cm (Dontol kecil), 0–1,5 cm (Pak Darma). Trace: f322/f330/f336 selisih z kartu vs target = 6,44–6,66 cm (Dontol kecil) dan 0,16–0,80 cm (Pak Darma). | **`BASELINE-COMPARE.md` salah; `REPORT.md` didukung bukti.** |
| 4 | `metrics-motion.json`: `camera.mean_speed_m_s = 0.44`; `REPORT.md`: walk mean 0,49 m/s, yard mean 0,10 m/s | Hitung ulang dari `motion-trace.json`: walk max 5,216 / mean 0,494; yard max 0,187 / mean 0,102. `metrics-motion.json` max 5,216 cocok, tetapi mean 0,44 tidak cocok dengan cara hitung per-shot maupun gabungan. | **`REPORT.md` didukung trace; angka mean di `metrics-motion.json` tidak dapat direproduksi.** |
| 5 | `REPORT.md`: "roll kecil (0,5 derajat)" | Kode `story.js`: `0.5*sin(0.045f)+0.2*sin(0.11f+1)`; maks 0,699° pada f0–359. | **Minor understate** (0,5 vs 0,699). |
| 6 | `README.md` bagian "Arsitektur implementasi": `story.js` proof 16,5 dtk, 5 shot, wipe kantor→kampung, video 540×960 | Bagian baru README dan kode `story.js`: 12,0 dtk, 2 shot, 360 frame, 1080×1920, tanpa wipe di timeline. | **Bagian lama README basi.** Yang didukung kode: bagian "Motion foundation" yang baru. |
| 7 | `BRANCH-AND-SHA.txt`: "Commit SHA: see git log -1" | SHA pekerjaan = `477ef5d549158b651f0028a37c139871e719e80b`; laporan ini menjadi commit berikutnya. | **Placeholder, bukan kontradiksi**, tetapi tidak praktis. |
| 8 | `MANIFEST.json`: 76 file; folder proof berisi 78 file sebelum laporan ini | Selisih 2 = `MANIFEST.json` dan `SHA256SUMS.txt` sendiri (tidak dicantumkan). Semua 76 file yang dicantumkan cocok ukuran + SHA-256. | **Konsisten jika dipahami sebagai daftar file yang di-hash**, tetapi bisa membingungkan. |
| 9 | `QA-MOTION-RAW.txt`: "359 frames" | ffprobe: 360 frame; `qa_motion.py` menghitung 359 diff frame berurutan. | **Bukan kontradiksi** (definisi metrik), tetapi perlu dijelaskan. |
| 10 | `REPORT.md`: hard cuts 0 di `qa_motion.py`; scan f310 MAD 49,5 | Kedua angka benar untuk metode berbeda: histogram gate tidak menganggap cut palet-sama sebagai hard cut; scan piksel mendeteksi cut. | **Bukan kontradiksi**; sudah dijelaskan di laporan lama. |
| 11 | `REPORT.md`: "47 frame terakhir kedua kaki tanam" setelah f310 | Trace: f310–312 kaki kanan masih turun (lift 27,0 → 11,8), f313–359 (47 frame) kedua kaki tanam. | **Didukung bukti**, tetapi "47 frame terakhir" berarti mulai f313, bukan f310. |
| 12 | `QA-MOTION-RAW.txt` exit code | `qa_motion.py` mencetak 2 FAIL tetapi keluar dengan kode 0. | **Perlu diwaspadai**; gate harus membaca teks hasil, bukan exit code. |

## 15. Daftar pekerjaan yang masih diperlukan

1. Perbaiki crossfade multi-view (feather/wipe, blend adaptif berdasarkan kecepatan delta, atau view antara) dan tambahkan pemeriksaan frame otomatis untuk ghosting; target: hilangkan f64–66, f78, f101–116, f201.
2. Perbaiki keterbacaan kontak tangan: pertimbangkan IK 2-tulang, occlusion 3D, dan framing shot yard; verifikasi ulang Pak Darma.
3. Perbaiki dokumentasi yang kontradiktif (README bagian lama, `REPORT.md`/`STYLE-MATCH`/`README-REVIEW` soal f200/f265 dan "1–4 frame", `BASELINE-COMPARE` offset 10–14 cm, `metrics-motion.json` mean kamera, roll 0,5°).
4. Perluas `views.js` ke karakter lain dan gaya rambut/outfit yang belum didukung; tambahkan dalil cakupan view.
5. Perbaiki komposisi shot yard (posisi/ukuran anak, tinggi kamera, foreground) tanpa mengubah naskah.
6. Siapkan QC independen (verifier manusia/agen lain) dan pemutaran penuh; jangan menyebut final sebelum ada approval.
7. Setelah disetujui, perluas timeline ke beat lain/episode penuh; pertahankan label motion test dan batas naskah.
8. Baru setelah fondasi stabil: pertimbangkan environment kantor dalam gerak, latar hidup tambahan, dan selector Portrait/Landscape sesuai instruksi produk (saat ini tetap dilarang/tidak diimplementasikan).
9. Jangan mengejar 2 FAIL gate episode dengan mengubah ambang atau menambah shot palsu; evaluasi ulang gate untuk konteks proof atau capai angka gate secara jujur di episode penuh.

## 16. Rekomendasi urutan pekerjaan untuk Freebuff2 (berdasarkan bukti, tanpa mengerjakan sekarang)

1. **Verifikasi dulu, jangan render ulang buta**: buka MP4 + `REVIEW-INDEX.html`; cek f64–66, f78, f101–116, f201, f322, f336, f330; baca `FINAL-HANDOFF-REPORT.md` ini dan `qa/motion-trace.json`.
2. **Perbaiki crossfade ghosting** (prioritas tertinggi karena merusak gerak jalan yang sudah diklaim PASS): ubah aturan blend di `views.js`/`drawCharView`, uji ulang dengan ekstraksi frame di sekitar semua sudut tengah (22,5°, 67,5°, 112,5°, 157,5°) dan tambahkan metrik jumlah frame blend per transisi.
3. **Perbaiki bukti kontak tangan**: tambahkan IK sederhana/pose lengan tekuk, atur framing yard agar Pak Darma dan Dontol kecil sama-sama terbaca, verifikasi target tangan + tampilan visual; perbarui still `motion-contact-pakdarma.png` dan `motion-contact-sack.png`.
4. **Rapikan dokumentasi**: sinkronkan README, REPORT, STYLE-MATCH, README-REVIEW, BASELINE-COMPARE, metrik mean kamera, roll, dan daftar frame morph; pertahankan angka FAIL apa adanya.
5. **Perluas multi-view** ke karakter yang belum didukung dan gaya rambut/outfit; pertahankan file terkunci dan naskah tanpa perubahan.
6. **Jalankan QC ulang**: `node --check`, full decode, scan frame, `qa_motion.py`, motion trace, hash file terkunci; minta verifier independen dan pemutaran penuh manusia.
7. **Baru setelah approval**: rencanakan perluasan ke episode penuh/beat lain dan environment kantor dalam gerak. Jangan sentuh `main`, jangan buat PR/merge, jangan ubah file terkunci, jangan implementasikan selector sebelum diminta.

---

## Tautan lengkap bukti (branch kerja)

**Source:**
- [web/views.js](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/rebuild/fiksi-ricksclips-faithful/web/views.js)
- [web/locomotion.js](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/rebuild/fiksi-ricksclips-faithful/web/locomotion.js)
- [web/story.js](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/rebuild/fiksi-ricksclips-faithful/web/story.js)
- [web/main.js](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/rebuild/fiksi-ricksclips-faithful/web/main.js)
- [docs/MOTION-FOUNDATION-REPORT.md](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/rebuild/fiksi-ricksclips-faithful/docs/MOTION-FOUNDATION-REPORT.md)

**Laporan lama:**
- [REPORT.md](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/REPORT.md)
- [README-REVIEW-FIRST.md](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/README-REVIEW-FIRST.md)
- [STYLE-MATCH-REVIEW.md](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/STYLE-MATCH-REVIEW.md)
- [BRANCH-AND-SHA.txt](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/BRANCH-AND-SHA.txt)
- [LOCKED-FILES-SHA256.txt](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/LOCKED-FILES-SHA256.txt)
- [MANIFEST.json](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/MANIFEST.json)
- [SHA256SUMS.txt](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/SHA256SUMS.txt)

**QC:**
- [BASELINE-COMPARE.md](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/BASELINE-COMPARE.md)
- [QA-MOTION-RAW.txt](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/QA-MOTION-RAW.txt)
- [QA-MOTION-BASELINE-RAW.txt](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/QA-MOTION-BASELINE-RAW.txt)
- [ffprobe.txt](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/ffprobe.txt)
- [decode-check.txt](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/decode-check.txt)
- [frame-scan.json](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/frame-scan.json)
- [frame-scan-summary.txt](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/frame-scan-summary.txt)
- [metrics-motion.json](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/metrics-motion.json)
- [metrics-video.json](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/metrics-video.json)
- [motion-trace.json](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/qa/motion-trace.json)

**Bukti visual:**
- [MP4 proof](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/scene-proof/fiksi-motion-proof-12s-1080x1920.mp4)
- [contact-sheet.jpg](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/scene-proof/contact-sheet.jpg)
- [sequential (36 frame)](https://github.com/nikmatpertama-sys/Fiksi/tree/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/scene-proof/sequential)
- [stills (12)](https://github.com/nikmatpertama-sys/Fiksi/tree/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/stills)
- [REVIEW-INDEX.html](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/REVIEW-INDEX.html)
- [source changes-vs-base.patch](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-motion-foundation/source/changes-vs-base.patch)
- [baseline proof-environment MP4](https://github.com/nikmatpertama-sys/Fiksi/blob/rebuild/fiksi-threejs-motion-foundation-20270102/dontol-episode-export-243/episode/proof-environment/scene-proof/fiksi-env-proof-16s-1080x1920.mp4)
