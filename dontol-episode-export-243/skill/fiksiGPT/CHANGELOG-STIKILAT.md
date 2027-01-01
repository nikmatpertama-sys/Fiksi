# Perubahan skill — acuan gaya narasi Stikilat

Perubahan difokuskan pada penulisan naskah Tahap 1 dan pemeriksaan yang langsung memengaruhi naskah.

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
- Tidak mengubah aturan VO, naskah Tahap 1, look/style CAS, tahapan suara, subtitle, atau tahap lain yang tidak terkait dengan perbaikan visual/animasi ini.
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
- Menambahkan fallback path generik pada cek kesiapan supaya pipeline berjalan di workspace tanpa skill humanizer/CAS referensi lama: aturan anti-pola-AI dan angka look/gate di skill ini tetap mengikat; konektor VO dan akses GitHub hanya memblokir tahap yang membutuhkannya.
- Menegaskan struktur folder generik: root episode mengikuti proyek yang ada; `films/cerita-fiksi-stikilat/` hanya default mesin lama; nama `<episode>` bukan nama episode contoh.
- Tidak mengubah aturan VO, QC, gaya visual, naskah, atau template render.

- Memperbaiki template workflow render: paket Ubuntu `libegl1-mesa` tidak tersedia di runner (ganti ke `libegl1` seperti workflow render yang terbukti jalan).

- Memperbaiki script template render agar tahan output ffprobe CSV berakhiran koma (`-of csv=p=0` di ffmpeg baru): `sed 's/,$//'` pada hitung frame/FPS/audio dan `sed 's/[,x]$//'` pada dimensi di `render-animatic-chunk.sh`, `render-chunk.sh`, `verify-chunks.sh`, `merge-final.sh` (disamakan dengan script yang terbukti jalan di repo render).

- Memperbaiki `compare-visual-qc.py`: metadata provenance di akar scene-lock (`baseline`, `*_sha256`, `version`, dll.) tidak lagi dihitung sebagai perubahan scene-lock yang wajib di-allowlist; perubahan non-scene lain tetap dilaporkan. Ini membuat regression-check PASS bersih untuk perubahan kode/data yang memang di-allowlist di semua episode.


## Revisi — mode rebuild visual Ricks Clips Style Kit (proof)
- Menambahkan mode **REBUILD VISUAL — RICKS CLIPS STYLE KIT**: pin repo `Nbill27/StyleRicksClipskit` + commit SHA + lisensi MIT, karakter 2D card dari `characters/rick.js`, dunia/props/FX 3D ber-ink, muka putih murni, proof 15–30 dtk + character sheets + set proof + style-match review + QA `qa_motion.py` + ZIP bukti.
- Menambahkan referensi `references/visual-stylekit-proof.md` (aturan inti, implementasi terbukti, keterbatasan jujur).
- Implementasi proof: `dontol-episode-export-243/rebuild/fiksi-ricksclips-faithful/` dan bukti `dontol-episode-export-243/episode/proof-stylekit/` (self-QC, `UNVERIFIED`; verifier independen fresh belum tersedia).
- Tidak mengubah aturan Tahap 1–9, VO, subtitle, atau naskah.

## Revisi — upgrade environment 3D + integrasi 2D/3D (proof Portrait, self-QC)
- Branch kerja `rebuild/fiksi-ricksclips-environment-upgrade` dari handoff `handoff/fiksi-ricksclips-stylekit-01da764d` (SHA `01da764d609b70c3b9f3b83b0591bcc28d1b2979`).
- Upgrade set 3D (kantor + halaman kampung) di `web/main.js`: plafon berbalok + kipas langit-langit, jendela dengan jalan/lampu/rumah/pohon/jemuran di luar, rak paket, mesin fotokopi, troli paket (occluder 3D di depan kartu 2D), papan tugas, kerai jendela; kampung: tiang listrik + kabel, pohon kelapa, pisang, jemuran, sepeda, keranjang padi, kayu bakar, bunga, batu jalan, rumah jauh, gunung lebih halus.
- Integrasi 2D/3D: karakter duduk memakai `pose:'sit'`, bayangan kontak + cast shadow, occlusion objek 3D di depan kartu 2D (troli paket di medium Dontol, pagar di depan anak kampung, keranjang di depan Dontol kecil), DOF dikurangi supaya latar tetap terbaca.
- Kamera/framing: FOV kantor wide diturunkan ke 69–70° (dari 76–82°), kamera lebih dekat/rendah, karakter lebih besar; kamera ulang untuk shot Raka, chart, knock, kampung; transisi tanpa cut (pull-back lewat koridor, wipe lemari).
- Proof Portrait baru 1080×1920, 30 fps, 495 frame di `dontol-episode-export-243/episode/proof-environment/`; status tetap self-QC `UNVERIFIED`.
- Menambah spesifikasi dormant Portrait/Landscape (`PLANNED / DORMANT / NOT IMPLEMENTED`) di `references/visual-stylekit-proof.md`; tidak ada selector/flag pada `cf`, tidak ada render Landscape.
- Blender/EEVEE tetap TIDAK tersedia (tidak ada executable, tidak ada modul `bpy`, tidak ada akses root/GPU) — dicatat sebagai blocker.
- `SCRIPT.md`, `SCRIPT-BERSIH.md`, `script-lock.json`, audio/VO/subtitle, `main`, dan renderer karakter 2D (`rick.js`, `paint.js`, `motion.js`, `cast.js`) tidak diubah.
