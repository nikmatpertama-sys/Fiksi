# Perubahan skill — acuan gaya narasi Stikilat

Perubahan difokuskan pada penulisan naskah Tahap 1 dan pemeriksaan yang langsung memengaruhi naskah.

> **Status riwayat (27 Desember 2026):** Bagian atau butir berlabel **SUPERSEDED** di bawah adalah riwayat dan bukan aturan aktif. Acuan aktif ada di `fiksiGPT/SKILL.md`, `references/arah-kreatif-stikilat-rick-clips.md`, `references/qc-berlapis.md`, dan `references/muse-protocol.md`: storytelling Stikilat, visual Rick Clips, CAS sebagai arsip/default teknis opsional.

## Yang disesuaikan
- Menambahkan profil gaya berdasarkan lima transkrip referensi: pembukaan langsung ke kejadian, bahasa percakapan, ritme kalimat bervariasi, dialog yang terasa hidup, adegan yang bergerak bertahap, detail kecil yang kembali sebagai payoff, dan penutup yang mengikuti cerita.
- Mengizinkan POV orang pertama, kedua, atau ketiga selama konsisten dengan informasi yang diketahui narator.
- Menghapus kuota/rasio dialog dan narasi. Porsi ditentukan kebutuhan cerita.
- Menjadikan CTA opsional. Jika tidak ada CTA, naskah berhenti pada payoff cerita.
- Melonggarkan kewajiban konflik batin eksplisit, konfrontasi publik, bukti fisik/saksi, rahasia tersembunyi, dan bentuk resolusi yang harus seragam. Elemen-elemen tersebut diperiksa ketat bila memang digunakan, bukan dipaksakan ke setiap cerita.
- Memperbaiki gate baca-keras agar fragmen pendek dan kalimat lisan boleh dipakai jika rujukan serta nadanya langsung jelas. Kalimat panjang juga boleh selama alurnya tetap mudah diikuti saat dibacakan.
- Menyesuaikan pemeriksaan gerak/diam pada pipeline render: rentang CTA hanya dicek jika naskah memang memiliki CTA.

## Yang sengaja dipertahankan
- Batas proyek 1.000–1.500 kata terucap.
- Pilihan jumlah karakter penting 4–7.
- Format teknis label `VISUAL`, `NARASI`, dan `DIALOG`.
- Pemeriksaan konsistensi sebab-akibat, properti, waktu, pengetahuan tokoh, tanda baca, dan kecocokan VO.
- Seluruh file referensi render, konfigurasi YAML, dan skrip shell. Tidak ada perubahan pada file pipeline render selain instruksi CTA kondisional di `SKILL.md`.

## Catatan referensi
Lima transkrip sumber adalah caption otomatis YouTube. Pola penceritaan yang diadaptasi, bukan salah dengar, ejaan nama, atau tanda baca otomatisnya. Referensi video lebih panjang daripada batas proyek yang dipertahankan; batas jumlah kata tidak diubah diam-diam.


## Revisi fiksiGPT — kesetiaan animasi terhadap naskah

### Masalah yang diperbaiki
- Tahap 5 sebelumnya meminta aksi untuk setiap frasa VO sekaligus melarang aksi di luar naskah. Kombinasi ini dapat mendorong gerakan pengisi ketika narasi tidak memerintahkan tindakan fisik.
- Gate karakter tidak boleh diam lebih dari 3 detik memaksa gerakan terus-menerus, termasuk saat naskah membutuhkan tokoh menunggu, mendengarkan, berpikir, atau menahan reaksi.
- Daftar `SHOTS`/kamera dan QA gerak belum memiliki kontrak data yang memaksa setiap baris `VISUAL` diurai menjadi langkah aksi, state properti, dan rentang frame yang bisa dicocokkan kembali ke `SCRIPT.md`.

### Perubahan
- Nama skill dipertahankan sebagai `fiksiGPT` pada metadata dan judul utama.
- Menambahkan kontrak wajib `VISUAL_EXECUTION_MAP`: ID untuk setiap beat, baris `VISUAL`, aksi atomik, dan baris VO; peta blocking tokoh, state properti, urutan gerak, titik kontak, serta timing frame.
- Menambahkan Gate coverage 100% untuk seluruh baris `VISUAL` dan aksi atomik, verifikasi independen dengan membandingkan ulang ke naskah asli, serta laporan cakupan sebelum render.
- Memisahkan fungsi naskah, timing VO, dan grammar kamera. Kamera hanya memfilmkan kejadian; tidak menggantikan aksi.
- Menghapus kuota gerak karakter 3 detik dan kewajiban membuat aksi baru per frasa VO. Stillness yang memang diminta cerita sah; freeze teknis seluruh frame tetap diperiksa terpisah.
- Memperbarui Gate 5 dan audit file full agar memeriksa aksi yang hilang, aksi yang tertukar, prop teleport, aksi tanpa sumber naskah, dan filler.

### File yang berubah
- `SKILL.md`
- Semua file referensi GitHub render dipertahankan tanpa perubahan.


## Revisi fiksiGPT — script lock, runtime action data, dan animatic gate

### Penambahan khusus visual/animasi Tahap 5
- Menetapkan naskah hasil Tahap 1/Gate 1 Muse AI sebagai sumber animasi. Episode berjalan tetap memakai `script.md`/`SCRIPT.md` yang sudah dihasilkan workflow sebelumnya (tanpa membuat ulang naskah aktif); episode baru tetap ditulis Muse AI menggunakan skill aktif. SHA-256 lock dibuat otomatis oleh Muse AI setelah Gate 1, bukan meminta user mengirim naskah eksternal atau mengerjakan hash.
- Menjadikan jumlah beat/scene/visual dinamis per naskah; menambahkan `scene-sequence.json` yang dibaca renderer agar urutan penceritaan tidak dapat disusun ulang berdasarkan lokasi atau waktu dunia cerita. Flashback tetap berada di titik yang ditulis naskah.
- Menambahkan `action-events.json` sebagai data runtime yang benar-benar menggerakkan karakter/properti per frame absolut, dengan keyframe transform/pose, kontak, release, urutan, dan state objek. Timeline CSV wajib diturunkan dari data runtime yang sama.
- Menambahkan `validate-animation-contract.py` untuk memeriksa hash script, coverage dan hubungan beat/scene/visual/action, frame/keyframe, konsistensi CSV, serta pemakaian data aksi/scene oleh `story.ts`.
- Menambahkan gate animatic **full episode** 640×360/30 fps/silent sebelum render kualitas penuh. Verifier fresh membaca `SCRIPT.md` lagi dan memeriksa urutan seluruh scene serta bukti awal-gerak-kontak/hasil untuk setiap aksi. Perbaikan wajib mengulang animatic full dan QC dari awal.
- Menambahkan mode GitHub Actions `animatic`, chunk renderer, verifikasi frame/dimensi/fps/audio, normalisasi CFR 30 fps saat merge silent, retry satu chunk, serta dokumentasi sinkronisasi template. Larangan preview klip pendek tetap berlaku.

### Batas perubahan
Perubahan dibatasi pada kontrak sumber naskah dan penerjemahannya ke gerak/urutan visual Tahap 5 serta file pendukung render animatic yang diperlukan. Aturan VO, suara, dan tahap produksi lain yang tidak terkait tidak diubah.

## Revisi lanjutan — pencegahan regresi dan batas QC visual

- Menambahkan scene-lock per episode untuk mengunci kamera/framing, transform karakter, state properti, layer occlusion, dan safe-area teks yang sudah stabil.
- Menambahkan pengelompokan temuan menurut akar penyebab (`failure-clusters.md`) agar satu bug sistemik diperbaiki sebagai satu batch, bukan melalui edit koordinat acak per aksi.
- Menambahkan format action-proof terstandar dan helper `references/compare-visual-qc.py` untuk mendeteksi aksi PASS yang berubah menjadi FAIL, aksi hilang/duplikat, perubahan sumber/aktor/target/urutan, serta perubahan scene-lock tanpa allowlist beralasan.
- Menetapkan maksimal 2 batch per baseline untuk perbaikan visual Tahap 5/Animatic dan QC file animasi full. Jika masih gagal, Muse AI wajib berhenti dengan status `BLOCKED`, menyimpan bukti/log, dan tidak merender atau mengirim hasil yang belum lolos.
- Menambahkan mekanisme resume dari QC terakhir agar episode aktif tidak mengulang naskah, aset, atau aksi yang sudah berhasil.
- Tidak mengubah aturan VO, naskah Tahap 1, look/style CAS, tahapan suara, subtitle, atau tahap lain yang tidak terkait dengan perbaikan visual/animasi ini. **SUPERSEDED** untuk status look/style CAS: sejak 27 Desember 2026 CAS bukan target estetika aktif; lihat `SKILL.md` Prioritas aturan dan Tahap 5g.
- Menambahkan `references/compare-visual-qc.py` dan `references/visual-qc-repair-templates.md` sebagai alat/format standar untuk pemeriksaan regresi dan dokumentasi perubahan scene.

## Revisi Fiksi — nama skill Fiksi, runbook "cf" end-to-end, path generik

- Nama skill ditetapkan tetap **Fiksi** (`name: Fiksi`, judul dokumen `# Fiksi`, rujukan skill di badan dokumen disesuaikan). Seluruh aturan lama dipertahankan tanpa perubahan isi.
- Menambahkan bagian **TRIGGER "cf" — RUNBOOK SATU PERINTAH**: trigger "cf" menjalankan seluruh pipeline berurutan dari Tahap 1 (naskah) sampai Tahap 9 (judul, thumbnail, caption, serah terima), otomatis lanjut setelah tiap tahap PASS, dan hanya berhenti di gate yang memang meminta input user atau status BLOCKED.
- Menegaskan pipeline generik untuk semua cerita baru: nama tokoh, lokasi, jumlah beat/scene/visual/aksi, nama episode, folder, dan komposisi mengikuti naskah episode; data episode contoh tidak disalin. Episode berjalan resumed dari QC terakhir.
- Menambahkan fallback path generik: path default mesin lama (`~/workspace/films/...`, `~/workspace/custom-skills/...`) dipakai bila ada; bila tidak, dipakai proyek Remotion episode (`remotion-project/`), folder episode, dan template di `references/` skill.
- Seluruh file referensi (validator, compare-visual-qc, github-render, perbaikan visual) dipertahankan.

## Revisi Fiksi — runbook "cf" lengkap untuk semua cerita (fallback + verifier independen + GitHub Actions)

- Menegaskan runbook "cf" untuk episode baru maupun lanjutan ("cf" / "cf <nama-episode>"): urutan Tahap 1–9 tetap, berhenti hanya di gate input/diskusi user, kredensial layanan yang belum ada, atau BLOCKED.
- Menambahkan aturan runbook: setiap gate visual diverifikasi verifier fresh independen yang membaca ulang `SCRIPT.md` dan menyimpan verdict + bukti di `qc-v<N>/`; implementer tidak mengisi verdict PASS/FAIL.
- Menambahkan urutan wajib di runbook sebelum render: sinkronkan repo render GitHub dengan template terbaru skill, lalu animatic full → verifier fresh → Gate 5 PASS → render final → QC file full → Gate 8 PASS. Render frame berat selalu di GitHub Actions dengan `merge_mode` yang benar.
- Menambahkan fallback path generik pada cek kesiapan supaya pipeline berjalan di workspace tanpa skill humanizer/CAS referensi lama: aturan anti-pola-AI dan angka look/gate di skill ini tetap mengikat; konektor VO dan akses GitHub hanya memblokir tahap yang membutuhkannya. **SUPERSEDED** untuk "angka look/gate ... tetap mengikat": angka visual CAS adalah default opsional, bukan gate; acuan aktif adalah rubrik Rick Clips.
- Menegaskan struktur folder generik: root episode mengikuti proyek yang ada; `films/cerita-fiksi-stikilat/` hanya default mesin lama; nama `<episode>` bukan nama episode contoh.
- Tidak mengubah aturan VO, QC, gaya visual, naskah, atau template render.

- Memperbaiki template workflow render: paket Ubuntu `libegl1-mesa` tidak tersedia di runner (ganti ke `libegl1` seperti workflow render yang terbukti jalan).

- Memperbaiki script template render agar tahan output ffprobe CSV berakhiran koma (`-of csv=p=0` di ffmpeg baru): `sed 's/,$//'` pada hitung frame/FPS/audio dan `sed 's/[,x]$//'` pada dimensi di `render-animatic-chunk.sh`, `render-chunk.sh`, `verify-chunks.sh`, `merge-final.sh` (disamakan dengan script yang terbukti jalan di repo render).

- Memperbaiki `compare-visual-qc.py`: metadata provenance di akar scene-lock (`baseline`, `*_sha256`, `version`, dll.) tidak lagi dihitung sebagai perubahan scene-lock yang wajib di-allowlist; perubahan non-scene lain tetap dilaporkan. Ini membuat regression-check PASS bersih untuk perubahan kode/data yang memang di-allowlist di semua episode.


## Revisi Fiksi — perombakan arah cerita Stikilat + visual Rick Clips, Protokol Muse A–E, QC berlapis (27 Desember 2026)

Revisi ini memakai laporan `laporan-lengkap-rick-clips-stikilat-protokol-v2.md` sebagai bahan riset. Label laporan dipertahankan: `[PENGAMATAN]` = fakta terukur/terlihat, `[INTERPRETASI]` = analisis/usulan, `[BELUM DIKETAHUI]`/`[UNVERIFIED]` = belum terbukti, `[FAIL]` = kegagalan. Usulan laporan tidak otomatis dijadikan gate.

### Arah kreatif
- **Cerita (Stikilat):** narator orang pertama yang punya hubungan personal diutamakan bila cocok (POV lain tetap boleh), bahasa percakapan, kalimat pendek jelas dengan variasi ritme, karakter lewat perilaku, benda/kalimat jangkar, eskalasi bertahap, titik terendah sunyi, perubahan dibuktikan tindakan, humor alami, penutup membayar pembukaan.
- **Visual/animasi/kamera/subtitle (Rick Clips):** karakter 2D/semi-2D sederhana di dunia 3D painted bertekstur (sudah sesuai arsitektur billboard CAS + dunia 3D Fiksi), aksi harus menyampaikan apa yang dilakukan/ke objek mana/arah/hadap/kontak/awal-aksi-hasil, komposisi satu ide per scene, kamera sinematik termotivasi, subtitle sinkron + terbaca. Panduan lengkap di `references/arah-kreatif-stikilat-rick-clips.md` dan ringkasannya di `SKILL.md` + Tahap 5g.

### Konflik yang diputuskan (prioritas: kebutuhan user > kontrak Fiksi terverifikasi > bukti laporan)

> **SUPERSEDED** untuk urutan prioritas: urutan aktif adalah kebutuhan user > cerita Stikilat + visual Rick Clips > kontrak teknis pipeline > nilai CAS sebagai arsip (lihat `SKILL.md` Prioritas aturan).
- **Pepatah wajib -> opsional.** Aturan lama Tahap 1 memaksa pepatah sebagai kontrak dan input wajib. Laporan menyatakan pepatah opsional dan tidak boleh dipaksakan; aturan lama direvisi agar pepatah hanya dipakai bila cocok (diperkenalkan di awal, diuji, lalu diulang dengan payoff).
- **Penutup hidup wajib + CTA Stikilat -> penutup membayar pembukaan wajib; CTA ke penonton opsional.** Aturan lama mewajibkan penjelasan pepatah + CTA gaya Stikilat di setiap cerita. Direvisi: penutup wajib memantulkan pembukaan; pepatah dan sambungan ke penonton opsional; CTA generik subscribe/like/share tetap dilarang. Label `NARASI`/`VISUAL` untuk penutup tetap berlaku bila sambungan itu dipakai.
- **Durasi/format/vertikal tidak diubah.** Usulan laporan 8–12 menit / 1.200–1.700 kata / vertikal / 145–160 kata/menit tidak diadopsi; tetap landscape 1280×720 dan 1.000–1.500 kata terucap.
- **Musik tidak ditambah.** Usulan musik latar dari laporan ditolak; aturan tanpa musik tetap. Klaim musik/SFX referensi berstatus `[UNVERIFIED]` dan tidak dijadikan dasar perubahan loudness/mastering.
- **Gerbang angka baru tidak dibuat.** Rasio kepala 40–50%, framing 2–4 detik, shot emosi 6–12 detik, dan jumlah kata subtitle tetap bukan gate. Angka itu panduan awal, bukan syarat lulus.
- **Preview klip pendek tidak ditambahkan.** Usulan preview kompres untuk persetujuan ditolak karena bertabrakan dengan larangan preview klip pendek dan gate animatic internal full-episode; gate persetujuan user tetap.
- **Arsitektur CAS tidak diganti.** Laporan menyarankan evaluasi, bukan rewrite 3D penuh; pipeline CAS/billboard + dunia 3D painted dipertahankan, dengan kewajiban memahami rig yang ada dan menguji perbaikan terkecil sebelum mengganti arsitektur.

### Protokol eksekusi dan QC
- Menambahkan **Protokol Eksekusi Muse A–E** ke `SKILL.md` dan `references/muse-protocol.md`: pemahaman sumber sebelum bertindak, orkestrasi + ledger status, verifikasi berbasis bukti dengan kosakata `PASS`/`FAIL`/`BLOCKED`/`UNVERIFIED`, laporan penyelesaian akurat, perlindungan proyek + cek mirror/diff. Berlaku untuk semua tugas Fiksi, termasuk perubahan skill/pipeline.
- Menambahkan **QC berlapis** di `SKILL.md` dan `references/qc-berlapis.md`: lapisan A struktural/teknis, B semantik/naratif, C perseptual visual, D audio; aksi kritis wajib diinspeksi pada interval rekaman (aksi pendukung boleh sampling beralasan); validator/`250/250` tidak boleh ditulis sebagai lulus visual; template tabel inspeksi aksi kritis, log cacat/perbaikan, dan ringkasan status; batas 2 batch perbaikan tetap.
- Menambahkan catatan pelaporan QC berlapis di Tahap 8b. Alat yang ada (`validate-animation-contract.py`, `compare-visual-qc.py`, `short_qa.py`) tetap dipakai dan sudah menyatakan batasnya sebagai bukti struktural.
- Menambahkan pedoman jumlah kata subtitle bukan gate tetap dan larangan menutupi wajah/tangan/prop/aksi kritis di Tahap 7.

### File ditambah / diubah
- Diubah: `fiksiGPT/SKILL.md` (frontmatter, runbook `cf`, bagian Protokol Muse A–E + Arah kreatif gabungan, profil Stikilat, input 1a, prompt Tahap 1, QC 1d/checklist, Tahap 5g baru, Tahap 6, Tahap 7, QC berlapis, Tahap 8b).
- Ditambah: `fiksiGPT/references/muse-protocol.md`, `fiksiGPT/references/qc-berlapis.md`, `fiksiGPT/references/arah-kreatif-stikilat-rick-clips.md`, `fiksiGPT/README.md`, `fiksiGPT/references/check-skill-integrity.py`.
- Diubah: `fiksiGPT/CHANGELOG-STIKILAT.md`.
- Disinkronkan: mirror `dontol-episode-export-243/skill/fiksiGPT/` dan paket `fiksi1.zip`.
- Tidak diubah: naskah, narasi, aset, source animasi, render v15, dan artefak rilis Dontol (`dontol-episode-export-243/episode/`, `script/`, `remotion-project/`, `dontol-episode-export-243-upload.zip`). Tidak ada workflow render yang dijalankan.

### Pemeriksaan
- Cek integritas `references/check-skill-integrity.py`: frontmatter, tautan referensi lokal, kesamaan mirror byte-per-byte, isi ZIP, dan pemindaian pola secret.
- Cek sintaks Python (`py_compile`) untuk validator dan helper yang diubah/ditambah.
- Cek struktur Markdown (heading, tautan referensi baru) dan review diff akhir.
- Tidak dijalankan: render/animatic episode apa pun (di luar cakupan dan dilarang untuk tugas ini); inspeksi visual video referensi tidak diulang di sini — temuan visual berasal dari laporan yang sudah menyatakan metode dan batasnya.

### Batasan dan item tertunda
- Panduan Rick Clips belum diuji pada episode baru; efeknya ke kualitas visual baru bisa dinilai pada produksi berikutnya.
- Klaim tentang musik/SFX, model suara, kontak prop per frame, dan gerak kamera persis video referensi tetap `[UNVERIFIED]` di laporan dan tidak dijadikan gate.
- Bobot relatif penilaian selera naskah terhadap arah Stikilat baru tetap penilaian verifier fresh berbatas 2 putaran selera; tidak ada skor otomatis baru.


## Follow-up fix — satu arah kreatif (Stikilat + Rick Clips), CAS diturunkan ke arsip, checker ketat (27 Desember 2026)

> **SUPERSEDED sebagian:** butir yang menyebut registry pixel landscape sebagai kontrak teknis mengikat dan lock/default visual CAS sebagai default teknis sudah dilonggarkan di bagian Pembersihan dan Review ulang di bawah. Status CAS sebagai arsip, checker ketat, dan riwayat ini tetap berlaku.

Perbaikan terfokus atas revisi sebelumnya; commit awal `de01c12`, dikerjakan langsung di `main`. Bagian ini menggantikan butir revisi sebelumnya yang bertentangan (mis. yang masih menyebut CAS look sebagai target aktif atau gate tampilan).

### Prioritas dan status CAS
- Menambahkan bagian **"Prioritas aturan"** di `SKILL.md` dan `references/arah-kreatif-stikilat-rick-clips.md`: (1) kebutuhan kreatif user, (2) cerita Stikilat + visual/animasi/komposisi/kamera Rick Clips, (3) kontrak teknis pipeline, (4) nilai tampilan CAS lama sebagai catatan arsip.
- **Kontrak teknis dipertahankan:** skema data, action-events, `scene-sequence`, facing sync (`viewOf`/`keyEnd`), integritas frame/timing, registry pixel landscape, kompatibilitas render, nama ekspresi face library, kode cast satu sumber, template GitHub render, `short_qa.py`.
- **Lock gaya CAS diturunkan/ dihapus sebagai syarat:** "char/art style/camera movement/QC sama persis CAS", skor akhir Bridge CAS, side-by-side lawan contoh CAS sebagai ambang lulus, proporsi/ink/palet/lighting/DOF/pose/CAS sebagai gate tampilan, "cut hanya di batas lokasi" sebagai syarat mutlak, dan skor kategori CAS. Nilai tersebut tetap ada sebagai default teknis/arsip; "CAS look" hanya aktif bila user memintanya eksplisit.
- Rick Clips menjadi arah aktif di Tahap 2, 3, 5, 5g, Gate 3/5/8, checklist final, dan QA final; angka kamera Tahap 5a menjadi default teknis yang boleh diadaptasi selama deterministik, termotivasi, dan tercatat di tabel kamera.

### Duplikasi dan aturan penutup
- Menambahkan **"Aturan kanonik penutup, pepatah, dan CTA"** di `SKILL.md`; enam salinan panjang yang berulang diganti rujukan singkat. Pepatah opsional, sambungan/CTA ke penonton opsional, CTA generik subscribe/like/share tetap dilarang, penutup wajib membayar pembukaan, penutup tanpa CTA tetap sah.
- Memperbaiki punctuation ganda `sah..` di seluruh `SKILL.md`.

### Checker integritas
- `references/check-skill-integrity.py` ditulis ulang: mirror dan ZIP wajib ada (hilang = FAIL, exit 1); daftar + isi byte mirror dan ZIP dicek; ZIP memeriksa validitas, akar `fiksiGPT/`, entri ganda, entri di luar akar, file ekstra/hilang, entri cache/.pyc; secret scan tetap jalan; flag `--skip-mirror`/`--skip-zip` eksplisit dicetak SKIP (bukan PASS).
- Diuji dengan fixture sementara: 1 kasus valid PASS dan 13 kasus negatif (mirror hilang, ZIP hilang, isi mirror beda, file mirror ekstra/hilang, isi ZIP beda, entri ZIP ganda, file ZIP ekstra/hilang, entri di luar akar, SKILL.md kanonis hilang, referensi lokal hilang, mirror+ZIP hilang) semuanya exit 1 dengan alasan tercetak.

### Renderer / runtime
- Inspeksi `dontol-episode-export-243/remotion-project/src/videos/dontol2/` (dan salinan episode lain): semuanya sumber episode Dontol/spesifik episode (dilindungi, tidak diubah). Script generik di paket skill (`github-render/scripts`, validator, helper QC) tidak berisi logika tampilan CAS. Tidak ada perubahan kode runtime generik; kualitas visual Rick Clips tetap `UNVERIFIED` sampai ada render yang diinspeksi visual.

### File diubah
- `fiksiGPT/SKILL.md`, `fiksiGPT/CHANGELOG-STIKILAT.md`, `fiksiGPT/README.md`, `fiksiGPT/references/arah-kreatif-stikilat-rick-clips.md`, `fiksiGPT/references/qc-berlapis.md`, `fiksiGPT/references/check-skill-integrity.py`.
- Disinkronkan: mirror `dontol-episode-export-243/skill/fiksiGPT/` dan `fiksi1.zip`.
- Tidak diubah: naskah, narasi, scene data, aset, source animasi, render/animatic Dontol, `dontol-episode-export-243-upload.zip`, workflow GitHub Actions (tidak dijalankan).


## Pembersihan sisa lock gaya CAS di SKILL.md (27 Desember 2026)

> **SUPERSEDED sebagian oleh bagian Review ulang di bawah:** syarat cardShade/median luma, preset golden, registry pixel "mengikat", dan angka kamera wajib sudah dihapus/dilonggarkan di Review ulang. Riwayat dipertahankan.

- Menghapus penilaian side-by-side lawan report/frame referensi CAS (Prinsip 6, Tahap 3a, look check Gate 3, komposisi Gate 5/8).
- Mengubah registry pixel landscape, nilai art Tahap 3a (preset, turunan interior/malam, cardShade, panduan luma, target warna), post chain, rubrik komposisi Tahap 5a, gerak kamera/hold, dan gaya animasi (on ones, line boil/squash/smear, ink kartu) menjadi default opsional, bukan syarat lulus.
- Mempertahankan kontrak teknis pipeline (skema data, facing sync, timing, animatic full, subtitle word-aligned, ambience tanpa musik) dan arah kreatif Stikilat + Rick Clips.
- Disinkronkan: mirror `dontol-episode-export-243/skill/fiksiGPT/` dan `fiksi1.zip`; checker integritas dijalankan ulang.
- Tidak diubah: naskah, narasi, scene data, aset, source/animatic/render Dontol, `dontol-episode-export-243-upload.zip`, workflow GitHub Actions (tidak dijalankan).

## Review ulang sisa lock CAS di SKILL.md (27 Desember 2026)

- Menghapus syarat lulus bergaya CAS yang tersisa: nilai cardShade/median luma dan preset golden senja sebagai syarat Gate 3, registry pixel sebagai kontrak "mengikat" (Prioritas aturan, fallback, Tahap 8a), dan angka kamera 5a sebagai angka wajib.
- Menyelaraskan kontradiksi: hold kamera statis disengaja tidak lagi disebut freeze; glide/hold/cut di luar default boleh bila termotivasi dan tercatat; zoom item yang mulai tepat di kata item tidak otomatis dilarang (selaras Tahap 5a); rubrik komposisi 5a di Gate 8 menjadi panduan default opsional.
- Disinkronkan: mirror `dontol-episode-export-243/skill/fiksiGPT/` dan `fiksi1.zip`; checker integritas dijalankan ulang.
- Tidak diubah: naskah, narasi, scene data, aset, source/animatic/render Dontol, `dontol-episode-export-243-upload.zip`, workflow GitHub Actions (tidak dijalankan).

## Eksekusi pembersihan final lock estetika CAS (27 Desember 2026)

- Menjadikan tabel rubrik komposisi landscape 5a dalam px_L sebagai default opsional di daftar bukti Gate/QC; bukan lagi tabel wajib untuk lolos.
- Melonggarkan creep/punch/roll/XFADE/FLASH/foreground dan angka kamera 5a menjadi default teknis opsional. Penyimpangan yang termotivasi dan tercatat lolos; angka di luar default tanpa catatan = sinyal untuk dicek, bukan otomatis gagal.
- Menegaskan on ones, line boil, squash/stretch, smear, dan teknik animasi lain sebagai pilihan opsional, bukan kewajiban atau larangan CAS.
- Menyelaraskan opsi tercatat mulai zoom/punch item tepat di kata item dengan gate sinkron 5e, Gate 5, dan Gate 8.
- Menghapus sisa palet/ink/preset keras di Tahap 3a (larangan lemon/lavender, garis ink tetap, campur golden-malam, key hangat + bayangan biru/ungu) menjadi default opsional atau sinyal untuk dicek.
- Memperbaiki definisi span beku: hold kamera statis yang disengaja tidak dihitung beku; hapus kalimat bahwa parameter kamera tidak berubah = span beku.
- Menjadikan paket prop Kenney + colormap opsional di `references/github-render.md` dan kebutuhan teknis; recolour hanya dilakukan bila prop itu dipakai sebagai latar.
- Menandai bagian/butir CHANGELOG lama sebagai SUPERSEDED tanpa menghapus riwayat; menambah status arah (Stikilat + Rick Clips) di README.
- Kontrak teknis dipertahankan: skema data, action-events, scene-sequence, facing sync, timing/frame, registry pixel default opsional, animatic full, subtitle word-aligned, ambience tanpa musik, geometri interior, efek bersumber terlihat, dan QC teknis.
- Disinkronkan: mirror `dontol-episode-export-243/skill/fiksiGPT/` dan `fiksi1.zip`; checker integritas + uji negatif dijalankan.
- Tidak diubah: naskah, narasi, scene data, aset, source/animatic/render Dontol, `dontol-episode-export-243-upload.zip`, workflow GitHub Actions (tidak dijalankan).

## ROMBAK VISUAL — mode FULL VISUAL REBUILD (Ricks Clips / Stikilat, 31 Des 2026)

Perubahan arsitektur aktif untuk permintaan rebuild visual (bukan audit kecil).

### Keputusan
- Mode baru `cf <episode> --rebuild-visual` (frasa "rombak visual"/"buat ulang
  seluruh adegan"/"render ulang dari nol") mengoverride resume normal; aset,
  rig, set, staging, kamera, dan data visual lama tidak diwariskan, disimpan
  sebagai arsip.
- Karakter aktif rebuild = mesh 3D bervolume + rig skeletal + IK/grip, wajah
  mengikuti rotasi kepala, prop berengsel/pivot, set 3D ber-depth. Billboard
  2D/semi-2D dan `toon.ts`/`cast.ts`/`cardshade.ts`/`world.ts`/`story.ts`
  berstatus ARSIP/SUPERSEDED untuk rebuild.
- Gate baru A (turntable + klip rig), B (3 dunia/prop), C (3 scene proof dari
  SCRIPT Dontol). Dilarang render full episode sebelum Gate A/B/C lulus
  verifier fresh independen + persetujuan visual user.
- Aturan lama "jangan langsung mengganti arsitektur" dan "menolak ganti
  pipeline 3D penuh" tidak berlaku di mode rebuild.
- `qc-berlapis.md`: tambah kriteria perseptual turntable multi-angle, klip
  animasi diputar, prop contact, kualitas kamera/pementasan, konsistensi
  antar-shot; status visual tidak bisa PASS dari still-only/validator.
- `muse-protocol.md`: perlindungan mode rebuild (override resume, arsip lama
  aman, status SKILL REVISED/ENGINE IMPLEMENTED/PROOF RENDERED/VISUAL GATE PASS).
- Referensi baru `references/visual-rebuild-spec.md`.

### Engine proof yang diimplementasikan (bukan sekadar dokumen)
- `dontol-episode-export-243/rebuild/ricksclips-engine/`: `engine3d.py`
  (rasterizer z-buffer, Lambert/ambient/rim, fog, kamera perspektif),
  `rig.py` (skeleton + IK dua-bone), `characters.py` (6 karakter 3D orisinal
  dari naskah), `props.py` (buku/laptop berengsel, paket+label, rak, meja,
  kursi, motor beroda), `sets.py` (kantor, halaman kampung, agen),
  `cinematography.py`, `render_proofs.py`.
- Bukti self-QC: `dontol-episode-export-243/episode/rebuild-proof/` —
  turntable Dontol/Nadia 6 sudut, klip rig 64 frame, 3 still dunia, 3 klip
  scene (rapat kantor, motor+pindah lokasi, interaksi properti). Laporan:
  `episode/rebuild-proof/LAPORAN-REBUILD.md`.
- **Verifier fresh independen belum tersedia di environment ini**, jadi gate
  A/B/C berstatus UNVERIFIED (self-QC), bukan VISUAL GATE PASS.

### File diubah / ditambah
- `fiksiGPT/SKILL.md`, `fiksiGPT/README.md`, `fiksiGPT/CHANGELOG-STIKILAT.md`,
  `fiksiGPT/references/arah-kreatif-stikilat-rick-clips.md`,
  `fiksiGPT/references/qc-berlapis.md`, `fiksiGPT/references/muse-protocol.md`,
  `fiksiGPT/references/visual-rebuild-spec.md` (baru),
  `fiksiGPT/references/check-skill-integrity.py` (path mirror repo nyata).
- Mirror `skill/fiksiGPT/` disinkronkan; `fiksi1.zip` di akar repo dibuat ulang.
- Tidak diubah: `SCRIPT.md`, `script-lock.json`, VO/audio/subtitle, source
  episode lama, workflow render (tidak di-dispatch).

### Batch perbaikan proof (31 Des 2026)
- Batch 1: perbaiki rotasi engsel laptop (`props.build_laptop`), komposisi dan
  kamera C3 (buku/laptop/label), target kontak tangan, tebal pulpen, kekayaan
  set (tanaman, jam, kertas, gambar, pohon, awan, poster, tumpukan paket),
  catchlight mata, cuff lengan, specular Blinn.
- Batch 2: kamera shot 3 C3 dinaikkan, label 1,12x, glow tidak lagi menutupi
  label (label putih + header oranye + kode bar + garis teks terlihat di atas
  paket). Batas dua batch terpakai; sisa cacat dicatat di
  `episode/rebuild-proof/SELF-QC.md`.
- Verifier fresh terpisah (`researcher-web`, tidak menulis kode) dipanggil
  tetapi tidak punya akses file lokal → Gate A/B/C tetap UNVERIFIED/BLOCKED.
