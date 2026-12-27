---
name: Fiksi
description: "Pipeline produksi video Cerita Fiksi landscape 1280x720: script lock, peta aksi, scene-sequence dan action-events runtime, animatic internal full-episode 640x360 sebelum render final; skrip 1.000–1.500 kata terucap, char/art style/camera movement/QC sama persis CAS (claude-animated-shorts), VO ElevenLabs dan/atau Gemini TTS per kelompok pembicara digenerate asisten (ElevenLabs mesin eleven_v4 setting hidup stability 0,3 style 0,5 similarity 0,85, dilarang mesin multilingual; Gemini model gemini-3.8-flash-tts dengan style direction hidup natural tidak robot, tempo normal terkendali tidak kecepetan; bahasa VO dan voice wajib mengikuti bahasa naskah, tes suara maksimal 50 karakter per model/voice dan bahasanya mengikuti bahasa naskah, jeda antar dialog/narasi wajar tidak terlalu dekat, pengucapan tidak dinilai hanya dari transkrip, cek limit/kuota sebelum generate; Speechma ditolak user karena robot, jangan diulang), SFX aksi + ambience tempat wajib tanpa musik, subtitle word-aligned dari audio VO dengan prioritas sinkron suara menang atas frasa 5-8 kata/durasi tampil minimum/hilang saat jeda dan bahasa subtitle mengikuti bahasa terpilih + watermark logo transparan, komputasi berat (still/animatic/render full chunk) paralel di GitHub Actions repo render public via template references/github-render.yml, render + QC gabung, urutan akhir judul tahap diskusi dengan user sampai final lalu thumbnail lalu caption tanpa bocoran. Protokol eksekusi Muse A–E dan QC berlapis berlaku untuk semua tugas Fiksi. Use when the user says \"cf\" — jalankan pipeline ini persis tahap dan gate-nya, jangan improvisasi di luar aturan tertulis."
---

# Fiksi

Trigger: user bilang **"cf"** berarti jalankan skill Fiksi ini persis
tahap dan gate-nya di bawah, mulai dari cek kesiapan sebelum
Tahap 1, lalu Tahap 1 sampai Tahap 9 berurutan sesuai runbook
TRIGGER "cf" di bawah. File pendukung yang dirujuk skill ini apa adanya:
logo transparan `~/workspace/films/cerita-fiksi-stikilat/assets/logo-cerita-fiksi-transparent.png`,
proyek Remotion CAS `~/workspace/films/cas/`,
skill CAS `~/workspace/custom-skills/claude-animated-shorts/`.
Ketiga path itu adalah lokasi default mesin lama; bila tidak ada di
workspace yang sedang dipakai, pakai padanannya yang ada (proyek Remotion
episode seperti `remotion-project/`, folder episode `episode/`/`script/`,
template di `references/` skill ini) dan lanjutkan, jangan berhenti.
Template GitHub render portabel ada di folder skill ini:
`references/github-render.md` (perintah setup/trigger/pantau/download),
`references/github-render.yml` (workflow), dan
`references/github-render/scripts/` — salin ke repo render, jangan
improvisasi workflow dari nol.

## TRIGGER "cf" — RUNBOOK SATU PERINTAH (berlaku untuk semua cerita)

Saat user menulis **"cf"**, jalankan seluruh pipeline skill Fiksi ini
berurutan dari penulisan naskah sampai video final tanpa berhenti hanya
untuk melapor atau meminta persetujuan teknis:

1. Cek kesiapan (alat, template, path; pakai fallback path generik).
2. Tahap 1 — naskah dari input user (cerita baru) atau lanjutkan naskah
   episode yang sudah ada → Gate 1 → `SCRIPT.md` + `script-lock.json`.
3. Tahap 2 — model karakter (char CAS, sama persis).
4. Tahap 3 — dunia 3D painted + item interaksi + still dunia → Gate 3.
5. Tahap 4 — VO + timing.
6. Tahap 5 — shot plan, `scene-sequence.json`, `action-events.json`,
   `action-timeline.csv`, Visual Execution Map, validator, animatic
   internal full episode 640x360/30 fps/silent, verifier fresh, QC
   still/gerak → Gate 5 (subbagian K: untuk episode berjalan resume dari
   QC terakhir, jangan ulang produksi dari awal).
7. Tahap 6 — SFX + ambience tempat (tanpa musik).
8. Tahap 7 — subtitle word-aligned + watermark.
9. Tahap 8 — render final + QC gate akhir (audit file full).
10. Tahap 9 — judul, thumbnail, caption, serah terima.

Aturan runbook:
- "cf" berarti pipeline penuh, bukan satu tahap. Tahap yang PASS langsung
  dilanjutkan ke tahap berikutnya; jangan menunggu perintah tambahan untuk
  langkah teknis yang sudah jelas.
- "cf" tanpa nama episode = cerita/episode baru atau episode aktif yang
  naskahnya sudah ada; "cf <nama-episode>" = lanjutkan episode itu dari QC
  terakhir. Keduanya menjalankan urutan Tahap 1–9 yang sama.
- Berhenti hanya bila gate memang meminta input/diskusi user (input cerita
  baru di Tahap 1, judul di Tahap 9), kredensial layanan eksternal yang
  belum tersedia di Tahap 4, atau status BLOCKED sesuai aturan K.
- Pipeline generik untuk semua cerita baru: nama tokoh, lokasi, jumlah
  beat/scene/visual/aksi, nama episode, folder, dan nama komposisi diambil
  dari naskah episode itu; jangan menyalin data, nama file, atau struktur
  episode contoh (mis. Dontol) ke episode baru.
- Episode berjalan: lanjutkan dari QC terakhir yang tersimpan; jangan
  menulis ulang naskah, scene, aset, atau aksi yang sudah PASS.
- Setiap gate visual diverifikasi verifier fresh independen (bukan
  implementer/pembuat kode), membaca ulang `SCRIPT.md`, dan menyimpan
  verdict + bukti frame di `qc-v<N>/`. Implementer tidak mengisi verdict
  PASS/FAIL.
- Sebelum dispatch animatic/render di Tahap 5/8: repo render GitHub wajib
  disinkronkan dulu dengan template terbaru skill ini
  (`references/github-render.yml` + `references/github-render/scripts/`),
  lalu urutannya: animatic internal full episode → verifier fresh seluruh
  aksi/scene → Gate 5 PASS → render final → QC file full → Gate 8 PASS.
  Render frame berat selalu di GitHub Actions (bukan di mesin agent/cloud),
  dengan `merge_mode` yang benar (`animatic`/`animation`/`final`).
- Semua tugas Fiksi (produksi episode maupun perubahan skill/pipeline)
  mengikuti Protokol Eksekusi Muse A–E dan QC berlapis di bawah.
- Semua aturan tahap, gate, QC, larangan, dan format lama tetap berlaku
  penuh; runbook ini hanya menegaskan urutan dan pemicunya.

## Protokol eksekusi Muse A–E (wajib untuk semua tugas Fiksi)

Berlaku untuk produksi episode (`cf`) dan juga untuk perubahan skill,
referensi, validator, mirror, paket, dan dokumentasi. Rincian + template
laporan: `references/muse-protocol.md`.

- **A. Pemahaman sumber sebelum bertindak.** Sebelum perubahan berarti:
  sebut hasil yang diminta dan cakupan; periksa file sumber dan dependensi;
  bedakan bukti langsung dari asumsi dan hal belum diketahui; sebut file yang
  tidak boleh disentuh; petakan perubahan ke file terdampak dan efek hilir
  (mirror, ZIP, validator, referensi); nyatakan ambiguitas/akses yang memblokir
  sebelum lanjut. Jangan mengklaim sudah membaca file, mengakses URL,
  memeriksa gambar, atau menjalankan alat lain bila belum benar-benar
  dilakukan; hal yang tidak bisa dibuktikan ditulis `UNVERIFIED`.
- **B. Orkestrasi dan eksekusi terkendali.** Pecah tugas besar menjadi tahap
  berurutan yang bisa diverifikasi; hindari edit paralel yang saling menimpa;
  simpan ledger status (`pending`, `in_progress`, `PASS`, `FAIL`, `BLOCKED`,
  `UNVERIFIED`); ambil perubahan terkecil yang koheren; verifikasi tiap tahap
  sebelum dipakai tahap berikutnya; jangan ulangi kerja yang sudah lolos tanpa
  alasan; jangan refactor di luar cakupan.
- **C. Verifikasi berbasis bukti.** `PASS` = cek yang disebut benar-benar
  dijalankan dan lolos; `FAIL` = dijalankan dan gagal; `BLOCKED` = prasyarat/
  kemampuan tidak tersedia; `UNVERIFIED` = bukti tidak cukup. Catat sumber
  bukti (path + lokasi, perintah + output nyata, SHA, atau inspeksi media).
  Cek yang tidak ada bukan cek lolos; validator struktural bukan bukti kualitas
  visual; file ada bukan bukti terpakai; run GitHub hijau bukan bukti videonya
  bagus.
- **D. Laporan penyelesaian akurat.** Laporkan: yang diminta vs diubah, file
  utama + alasan, cek dijalankan + hasil, cek tidak dijalankan + alasan, sisa
  `FAIL`/`BLOCKED`/`UNVERIFIED`, SHA + branch bila commit benar-benar dibuat,
  lokasi paket + instruksi setup. Dilarang melaporkan selesai penuh bila
  deliverable kritis masih `BLOCKED`/`UNVERIFIED`; dilarang menutupi batasan
  dengan "semua beres".
- **E. Perlindungan proyek dan keamanan perubahan.** Konfirmasi file target
  dan perannya; pertahankan versi lama atau pakai diff Git yang aman; cek
  mirror (`fiksiGPT/` dan `dontol-episode-export-243/skill/fiksiGPT/`) dan
  referensi hilir; jangan menimpa kerja user; tinjau diff akhir untuk hapus
  tak sengaja, secret, media hasil generate, dan edit di luar cakupan.

## Arah kreatif gabungan — cerita Stikilat, visual Rick Clips

**Panduan arah, bukan gate angka baru.** Rincian dan label buktinya ada di
`references/arah-kreatif-stikilat-rick-clips.md`. Kontrak lama tetap berlaku:
landscape 1280×720, 1.000–1.500 kata terucap, tanpa musik, subtitle
word-aligned, animatic internal full-episode, gate persetujuan user, CAS look.

- **Cerita (Stikilat):** pembukaan kuat, narator orang pertama yang punya
  hubungan personal dengan tokoh (POV lain tetap boleh bila paling alami),
  bahasa percakapan, kalimat pendek jelas dengan variasi ritme, karakter lewat
  perilaku/keputusan/kebiasaan, benda atau kalimat berulang sebagai jangkar,
  eskalasi bertahap, titik terendah sunyi bila cocok, perubahan tokoh
  dibuktikan tindakan, humor alami, penutup membayar pembukaan. Pepatah
  opsional — jangan dipaksakan. Sambungan ke penonton gaya Stikilat opsional;
  CTA generik subscribe/like/share tetap dilarang.
- **Visual (Rick Clips):** karakter bergaya 2D/semi-2D sederhana yang langsung
  terbaca ditempatkan di dunia 3D painted bertekstur (sudah sesuai arsitektur
  billboard CAS + dunia 3D Fiksi); gestur, arah hadap, dan postur ekspresif;
  foreground/middle/background dan bayangan kontak; prop cerita besar terbaca;
  cahaya sinematik dan kontras terkontrol. Jangan mengganti arsitektur render
  tanpa bukti penyebab.
- **Animasi:** aksi penting harus jelas apa yang dilakukan, ke objek mana,
  arah, hadap, tumpuan berat, kontak, serta awal-aksi-hasil. Hindari kaki
  meluncur, teleport pose, tembus badan/prop, tangan meleset, prop bergerak
  tanpa sebab, hadap salah, skala/bayangan tidak cocok, dan pose statis
  berulang pengganti aksi.
- **Kamera & pacing:** shot establishing/medium/close-up dan gerak yang
  termotivasi oleh aksi/beat emosi; momen emosi boleh ditahan lebih lama;
  jangan potong tiap jumlah detik tetap. Angka framing referensi hanya panduan
  awal, bukan ambang lulus/gagal. Grammar kamera CAS Tahap 5a tetap berlaku.
- **Subtitle:** prioritas tetap sinkron kata dan keterbacaan; jumlah kata per
  kartu bukan gate tetap; jangan menutupi wajah/tangan/prop penting; gaya
  terkunci Tahap 7 tetap dipakai.
- **Audio:** tanpa musik tetap berlaku; loudness/true peak Tahap 6/8 tidak
  diubah berdasarkan asumsi tentang video referensi.

# PIPELINE PRODUKSI CERITA FIKSI

Pipeline dari awal sampai akhir untuk video Cerita Fiksi
(identitas karakter kita sendiri).

**Adopsi CAS (keputusan user 2026-12-22, QC dinyatakan user
2026-12-23):** dari skill claude-animated-shorts (CAS) yang diambil
HANYA empat hal — **char, art style, camera movement, dan QC gambar
CAS sebagai adopsi keempat** — beserta semua kebutuhan teknis
untuk menjalankannya (template, post chain, prop, script still/QA,
cara render). **Target look-nya sama persis dengan CAS, bukan
sekadar terinspirasi:** char hasil video fiksi harus sama persis
konstruksinya, style animasinya sama persis, dan movement
kameranya sama persis dengan contoh CAS. Nilai template tidak
dilonggarkan jadi "mirip-mirip"; penyimpangan hanya boleh di
tempat yang pipeline fiksi ini nyatakan eksplisit (format
landscape, identitas antar-karakter, interaksi kontinu, gerak hidup
kontinu Tahap 5, subtitle word-aligned Tahap 7, tanpa musik) dan di resolusi konflik tertulis per tahap. Bagian CAS itu **menggantikan** cara lama pipeline ini di
Tahap 2 (konstruksi karakter), Tahap 3 (background), dan bagian
kamera/gerak Tahap 5. Cara lama di tiga tempat itu tidak berlaku
lagi; penanda penggantian ini satu-satunya, supaya tidak ada dua
aturan aktif yang tabrakan.

Yang **TIDAK diambil dari CAS**: topik cerita nyata,
VO satu tone Inggris, musik march,
aturan no-caption dan isi contoh Bridge-nya. Pipeline fiksi tetap berkuasa di semua tahap
lain: skrip perumpamaan (1.000–1.500 kata terucap), VO ElevenLabs
dan/atau Gemini TTS per kelompok pembicara, narasi dan dialog
terpisah (ElevenLabs mesin `eleven_v4` setting hidup stability
0,3, style 0,5, similarity 0,85, dilarang mesin multilingual;
Gemini model `gemini-3.8-flash-tts` dengan style direction hidup
natural tidak robot dan tempo normal terkendali tidak kecepetan;
bahasa VO dan voice wajib mengikuti bahasa naskah; tes suara
maksimal 50 karakter per model/voice dan bahasanya mengikuti
bahasa naskah; jeda antar dialog/narasi wajar, tidak terlalu
dekat; pengucapan tidak dinilai hanya dari transkrip; cek
limit/kuota sebelum generate; Speechma ditolak user karena robot,
jangan diulang/ditawarkan lagi),
SFX aksi + ambience tempat wajib tanpa musik, subtitle word-aligned
dengan prioritas sinkron suara menang atas frasa 5–8 kata, durasi
tampil minimum, dan hilang saat jeda, bahasa subtitle mengikuti
bahasa terpilih, + watermark, urutan akhir judul tahap diskusi
dengan user sampai final lalu thumbnail lalu caption tanpa
bocoran, user upload sendiri.
Kesalahan yang pernah terjadi ditulis sebagai gate, supaya tidak
terulang dan user tidak jadi QC.

Prinsip yang mengikat semua tahap:

1. **Skrip adalah sumber kebenaran.** Visual mengilustrasikan skrip,
   tidak menambah kejadian, aksi, atau properti di luar skrip.
   **Satu-satunya pengecualian: foreground framing prop CAS**
   (±1/3 shot, Tahap 5a) — benda framing dekat kamera demi
   depth, bukan kejadian/aksi/properti cerita: tidak boleh
   dipakai tokoh, tidak boleh mengubah/menambah isi adegan,
   tidak menutup wajah, dan wajib terbaca atau dibuang
   (readability trap Tahap 3). Di luar pengecualian itu,
   tambahan visual apa pun di luar skrip adalah temuan QC.
2. **Seluruh interaksi dianimasikan nyambung.** Bukan cut-cut per klausa.
   Cut hanya saat pindah lokasi. Di dalam satu lokasi, interaksi berjalan
   kontinu dari awal sampai akhir adegan.
3. **Tidak ada preview klip pendek; animatic internal full-episode wajib sebelum render final.**
   Still scene kunci — minimal satu still per lokasi episode
   itu, diambil dari frame scene/lokasi itu sendiri (frame yang
   sama yang akan tampil di video, bukan komposisi karangan
   terpisah), dan seluruh karakter penting tampil di batch
   still itu (tiap karakter penting minimal di satu still
   lokasi/scene tempat ia tampil menurut skrip) — tetap
   disetujui sebelum animasi. Sesudah still lolos, buat
   **animatic internal berdurasi penuh** pada 640×360, 30 fps,
   dengan semua frame, urutan scene, kamera, karakter, properti,
   timing, dan aksi yang sama dengan versi final; hanya resolusi/
   kualitas kompresinya yang diturunkan. Animatic adalah gate
   internal wajib, bukan preview klip pendek dan bukan file untuk
   meminta persetujuan user. Render kualitas penuh dilarang sebelum
   animatic lolos pemeriksaan seluruh cerita.
   Hasil full kualitas akhir itu tetap **wajib lolos QC internal
   atas file full-nya sendiri** (Gate 5) sebelum dikirim ke user;
   persetujuan user diminta pada hasil full yang sudah lolos QC,
   bukan pada potongan preview atau animatic internal. File edit
   ulang selalu nama baru, tidak menimpa versi lama.
4. **QC FAIL-HARD sebelum kirim, bukan sesudah.** Audit frame per
   0,1 detik atas **seluruh file animasi full Tahap 5 dan seluruh
   file final full Tahap 8** (bukan hanya interaksi kunci, bukan
   strip sampel) + gate tertulis di tiap tahap. Gate 6 (SFX/
   ambience) dan Gate 7 (subtitle/watermark) yang lolos di tahapnya masing-
   masing **wajib dicek ulang di file final full Tahap 8** dalam
   audit 0,1 detik itu — lolos mix/file subtitle sebelum final
   tidak meloloskan SFX/ambience/subtitle sebagaimana tampil dan
   terdengar di file final. Audit 0,1 detik itu **mencakup
   facing**: arah hadap/view/mirror tiap karakter dicek visual
   pada tiap langkah 0,1 detik dan diverifikasi untuk **setiap
   frame** dari pose timeline/kunci view-nya, jadi checklist
   facing semua frame terbukti oleh audit itu, bukan oleh
   sampel 0,1 detik saja. Background hanya dituntut bergeser
   saat perjalanan (subjek/kendaraan bergerak atau kamera
   glide/follow mengikutinya); di adegan diam background yang
   diam **bukan cacat** dan tidak dituntut bergeser tiap
   0,1 detik. Skor verifier di bawah
   target kategori mana pun, atau angka kamera (glide/creep/
   roll/punch) di luar rentang CAS Tahap 5a, = **GAGAL**: hasil
   **DITAHAN**, tidak
   dikirim ke user sebagai hasil/final, tidak dilanjutkan ke
   tahap berikutnya, dan dilarang dikirim "dengan catatan residual".
   Fix list wajib dikerjakan, lalu render/still dan verifikasi ulang
   dengan verifier fresh, putaran sampai **semua** kategori mencapai
   target dan semua angka kamera masuk rentang CAS. QC teknis bersih (short_qa/black/frozen/loudness) tidak
   menggantikan dan tidak menutupi skor visual yang gagal.
   Putaran perbaikan itu urusan internal agent, dikerjakan
   diam-diam: skor gagal, fix list, dan status gagal **tidak
   dilaporkan ke user** dan user tidak diminta memutuskan
   lanjut/perbaiki. **Prinsip skor ini cuma buat hasil visual**
   (still dunia Gate 3, animasi Gate 5, final Gate 8): untuk
   hasil visual user hanya menerima hasil yang sudah lolos
   semua target, beserta skor lolosnya. Naskah, VO, caption,
   dan thumbnail tidak punya skor gambar dan tidak dituntut
   skor lolos; masing-masing lolos lewat gate-nya sendiri di
   bawah/tahapnya, tanpa skor. Tidak ada jalur
   pengecualian untuk mengirim hasil gagal. Bila mentok teknis
   sungguhan, yang dilaporkan hanya blocker-nya, tanpa skor
   gagal dan tanpa mengirim hasil gagal. Aturan yang sama berlaku
   untuk **naskah Tahap 1** pada kriteria terukur/jelas QC 1d:
   satu cacat terukur saja = **GAGAL**, naskah ditahan dan tidak
   dikirim ke user dalam bentuk apa pun (draft, cuplikan, atau
   "minta pendapat"), direvisi sendiri lalu di-QC ulang dari awal
   sampai nol cacat terukur. Eskalasi konflik harus berkembang secara alami dan setiap kejadian
   penting punya konsekuensi; tidak ada jumlah pengulangan yang
   dipatok secara mekanis.
   Kriteria selera (relate/terwakilkan, dialog manusia,
   seberapa personal tekanan antagonis itu, ritme, bahasa
   terasa kaku/baku) dinilai dengan batas putaran di 1d, bukan
   putaran tanpa akhir; ejekan/akibat yang ada tapi dinilai
   kurang personal tidak gagal tanpa akhir. User bukan QC
   naskah. Aturan yang sama berlaku untuk **VO Tahap 4**: QC VO
   fail-hard ketat dan looping, satu cacat saja = VO **DITAHAN**
   dan tidak dikirim ke user; perbaiki dari audio asli bila cacat
   potong/rakit, cek ulang seluruh VO dari awal, ulangi sampai nol
   temuan. Bila sumber generate-nya sendiri yang cacat, VO tetap
   ditahan dan generate ulang hanya dilakukan atas konfirmasi user.
   Aturan yang sama berlaku untuk **suara Tahap 6**: Gate 6
   fail-hard, satu temuan saja (ambience/SFX tidak cocok atau
   tidak sinkron, volume ambience/SFX menutupi VO, loudness/true
   peak di luar batas, sumber/lisensi aset tidak tercatat lengkap
   di `qc-v<N>/` episode itu) = mix **DITAHAN**, tidak dilanjutkan dan
   tidak dikirim ke user, diperbaiki lalu dicek ulang mix penuh
   dari awal looping sampai nol temuan. Aturan yang sama berlaku
   untuk **thumbnail dan caption Tahap 9**: masing-masing lolos
   lewat Gate 9-nya sendiri (thumbnail: spesifikasi file/teks/
   uji ukuran platform Tahap 9b dari still bersih tanpa subtitle
   terbakar + tidak membocorkan akhir + persetujuan user;
   caption: tidak membocorkan akhir, dibuktikan verdict verifier
   fresh + tabel rekonsiliasi kredit lawan catatan lisensi
   Tahap 6 di `qc-v<N>/`, bukan cek sendiri penulis caption)
   tanpa skor gambar — satu
   temuan/kebocoran saja = ditahan, diperbaiki/ditulis ulang,
   dicek ulang sampai nol temuan, dan yang membocorkan akhir
   dilarang dikirim ke user. Pengecualian satu-satunya: kebocoran yang sumbernya
   teks judul final hasil diskusi user sendiri tidak diperbaiki
   sepihak oleh gate/asisten — thumbnail ditahan dan judulnya
   balik ke diskusi judul Tahap 9a untuk diputuskan user
   (Gate 9 thumbnail).
5. **User upload sendiri.** Asisten menyiapkan video final + judul
   final hasil diskusi + thumbnail + caption; kredit hanya bila
   ada aset berlisensi yang mewajibkan kredit. Tidak
   upload/posting tanpa perintah eksplisit.
6. **Format fiksi tetap landscape 1280×720, dengan registry
   pixel landscape yang lengkap dan terkunci.** CAS portrait
   punya dua basis pixel yang berbeda dan keduanya wajib
   dinyatakan basisnya — istilah "720p" saja dilarang karena
   ambigu (720×1280 portrait bukan 1280×720 landscape):
   (a) parameter post CAS dispesifikasikan di **1080×1920**,
   diskalakan **output height / 1920 = 720/1920 = 0,375**;
   (b) angka gerak kamera CAS diukur di **720×1280**,
   diskalakan **720/1280 = 0,5625** supaya proporsinya lawan
   tinggi frame sama. Semua angka gate di skill ini sesudah
   prinsip ini adalah **px landscape (px_L) di frame
   1280×720**, bukan px portrait yang belum dikonversi.
   Registry-nya (nilai CAS → nilai landscape wajib):
   - **Ink dunia:** siluet 5,1 px dekat (6 m) → **1,91 px_L**,
     3,3 px jauh (90 m) → **1,24 px_L**; crease ×0,8 =
     **1,53 → 0,99 px_L**.
   - **DOF cInf:** close-up ekstrem 15–16 → **5,6–6,0 px_L**,
     close-up 12–14 → **4,5–5,3 px_L**, MS 10–12 →
     **3,8–4,5 px_L**, shot menengah-jauh 7 → **2,6 px_L**,
     golden 5 → **1,9 px_L**, wide/aerial 0; `maxCoC` 24 →
     **9,0 px_L**; disc foreground 15–24 → **5,6–9,0 px_L**.
   - **Rim kartu golden:** ±2 px di lebar 1080 →
     **±0,75 px_L** (`uPx = 720/1920 = 0,375`).
   - **Bloom:** e-fold ±30 px di tinggi 1920 →
     **±11,3 px_L** (±1,56% tinggi frame); mip chain mulai
     **640×360** (setengah frame landscape). Rumus mip
     portrait template CAS yang memaksa tinggi 1920 dilarang
     dipakai apa adanya di landscape karena mengubah ukuran
     glow lawan frame.
   - **Kamera:** peak glide 14–25 px/frame di 720×1280 →
     **7,9–14,1 px_L/frame** (durasi glide ≥ **0,133 × jarak
     px_L**); satu glide 18–40 frame karena itu hanya sanggup
     menempuh **maksimum 300,8 px_L** (14,1 × 40 / 1,875) —
     reframe di dalam lokasi yang jarak layar totalnya di atas
     itu wajib dipecah glide bertahap atau kamera mengikuti
     subjek (Tahap 5a), bukan satu glide panjang dan bukan cut;
     kick ±3 px di 720×1280 → **±1,7 px_L per
     unit** (offset gambar, bukan px/frame). Creep/punch
     %/frame, roll derajat, dan durasi frame tidak berubah
     karena bukan satuan pixel.
   - **Foreground framing:** menutup 10–25% satu tepi frame =
     **128–320 px_L** bila tepinya sisi kiri/kanan (dari
     lebar 1280) atau **72–180 px_L** bila tepinya atas/
     bawah (dari tinggi 720); tepi yang dipakai wajib
     dinyatakan, tidak cukup menulis persen saja.
   - **Watermark:** lebar 120 ±6 px_L, opacity 65 ±5%,
     margin kanan dan atas masing-masing 18 ±3 px_L
     (sudah angka landscape, digate terukur Tahap 7).
   - **FOV kamera 34–46° adalah FOV vertikal** dan tidak
     dikonversi: tinggi subjek/headroom lawan tinggi frame
     sama seperti CAS, lebar landscape memberi ruang
     horizontal tambahan yang dinilai rubrik komposisi
     landscape Tahap 5a — dilarang meng-crop frame portrait
     CAS atau menyempitkan FOV horizontal sampai komposisinya
     kembali portrait.
   Angka pixel tekstur painted (px/m, seam 12+3 px di ruang
   tekstur) dan satuan desain kartu karakter bukan pixel
   output dan tidak diskalakan registry ini. Film grain
   **OFF** (lihat Gotchas QC CAS) — tidak ada grain cell yang
   diskalakan atau dipakai di resolusi mana pun. Still dan
   final memakai registry yang sama supaya look-nya tidak
   berubah antar resolusi render; parameter pixel di luar
   registry ini yang belum dinyatakan basis dan nilai
   landscape-nya tidak boleh dipakai/digate sebelum
   ditambahkan ke registry ini.
7. **Save after every step + verifier memverifikasi setiap check
   (CAS persis).** Setiap tahap/putaran disimpan sebelum lanjut.
   Setiap look check/QC char/art/camera diverifikasi verifier
   agent terpisah yang fresh, bukan dinilai sendiri oleh pembuatnya. Mekaniknya di
   bagian Gate/QC + look-match loop CAS di bawah dan di
   Gate 3/5/8.
8. **Keputusan akhir dan suara/subtitle terkunci di prinsip ini,
   sama dengan tahapnya.** Urutan akhir wajib: **judul tahap
   diskusi dengan user sampai judul final disepakati, lalu
   thumbnail, lalu caption** — thumbnail dan caption tidak
   dibuat sebelum judul final, caption tidak dibuat sebelum
   thumbnail disetujui. **Ambience suara latar tempat wajib**
   tiap lokasi/adegan mengikuti tempat, waktu, dan cuaca
   skrip, levelnya terukur di bawah VO (batas Tahap 6), tanpa musik; SFX hanya untuk
   aksi yang memang berbunyi dan sinkron aksi terlihatnya
   dalam toleransi ≤2 frame terbukti tabel sinkron + level
   — aksi senyap wajar (kedip, ekspresi, menoleh) tanpa SFX. Sumber dan lisensi tiap aset
   ambience/SFX wajib dicatat di folder episode itu dan gate
   suara Tahap 6 fail-hard: mix cacat ditahan, tidak
   dilanjutkan, diperbaiki dan dicek ulang sampai bersih. **Prioritas subtitle tetap: (1)
   sinkron suara dari word alignment, (2) frasa 5–8 kata,
   (3) durasi tampil minimum 1,4 detik, (4) hilang saat jeda
   bicara** — frasa/durasi/jeda menyesuaikan sinkron, tidak
   pernah menggeser subtitle menjauhi kata terucap. Bahasa
   subtitle mengikuti bahasa terpilih, sama dengan
   dialog/narasi VO.
9. **Artefak tiap tahap terkunci versinya; persetujuan user
   mengunci versi persis yang disetujui.** Tiap artefak yang
   lanjut ke tahap berikutnya wajib punya identitas versi unik
   yang tidak dipakai ulang (nama versi; untuk file, checksum
   file-nya; untuk kode, snapshot versi kode yang dipakai;
   untuk judul/caption, teks persisnya) dan catatan kunci di
   folder episode (`qc-v<N>/`): tahapnya, versi/checksum-nya,
   versi input yang dipakai membuatnya, gate yang dilolosi,
   dan — bila tahap itu meminta persetujuan user — versi
   persis yang disetujui user. Artefak terkunci per tahap:
   Tahap 1 pasangan file lengkap teknis + naskah bersih satu
   versi yang sama; Tahap 2/3 kode cast + world beserta batch
   still dunia yang disetujui; Tahap 4 file VO rakitan beserta
   `vo/timing.json` + `vo/word-alignment.json` pasangannya;
   Tahap 5 file animasi full `anim-v<N>.mp4` beserta kode
   story/shot yang merendernya; Tahap 6 versi mix (mix/stem +
   tabel sinkron-level + catatan sumber/lisensi) yang dibuat
   lawan versi animasi dan VO terkunci; Tahap 7 versi file
   subtitle + gaya/watermark terkunci yang dibuat lawan versi
   VO/alignment dan animasi terkunci; Tahap 8 file final satu
   versi bernama tunggal `final-v<N>.mp4` di folder episode
   beserta daftar versi input terkunci yang digabungnya
   dan skor lolosnya — file final adalah tahap persetujuan
   user, titiknya satu: akhir Tahap 8 sesudah Gate 8 lolos,
   dan pengiriman file final untuk persetujuan itu adalah
   satu-satunya pengiriman file final (Tahap 9d tidak
   mengirim ulang file final, hanya daftar serah terima
   penutup yang memuat nama versi file final yang disetujui
   beserta skor lolosnya);
   Tahap 9 teks judul final, file thumbnail yang disetujui,
   dan teks caption yang lolos gate. Artefak terkunci tidak
   diedit/ditimpa di tempat: perubahan sekecil apa pun membuat
   versi baru dengan identitas baru, gate tahap itu diulang,
   dan persetujuan user diminta ulang bila tahap itu memang
   tahap persetujuan user — persetujuan versi lama tidak
   pindah ke versi baru walau bedanya kecil, dan diam/"next"
   untuk hal lain bukan persetujuan atas versi yang berubah.
   Tahap tanpa persetujuan user (mix Tahap 6, subtitle/
   watermark Tahap 7, caption Tahap 9) terkunci oleh lolos
   gate-nya: versi yang lolos itulah yang lanjut, menggantinya
   sesudah lolos berarti versi baru + gate ulang. Tahap
   berikutnya hanya boleh memakai versi terkunci yang sah dan
   wajib mencatat versi inputnya; input yang tidak cocok
   catatan kunci — mix dibuat lawan animasi versi lama,
   subtitle dibangun dari alignment VO versi lama, file final
   menggabung mix/subtitle yang bukan versi terkunci — =
   belum lolos gate tahap itu dan tidak boleh lanjut/render.
   Perubahan satu artefak menggugurkan artefak hilir yang
   bergantung padanya: skrip menggugurkan semua hilirnya;
   kode cast/world menggugurkan animasi, mix, cek framing
   subtitle/watermark, final, dan thumbnail; VO/timing/
   alignment menggugurkan animasi, mix, subtitle, dan final;
   animasi menggugurkan mix, cek framing subtitle/watermark,
   final, dan thumbnail; mix dan subtitle/watermark
   menggugurkan final; file final menggugurkan judul/
   thumbnail/caption yang dibuat darinya; judul final
   menggugurkan thumbnail dan caption; thumbnail menggugurkan
   caption yang dibuat sesudahnya. Artefak hilir yang gugur
   wajib dibuat/dicek ulang dari versi baru beserta gate dan
   persetujuan ulangnya — dilarang tetap memakainya diam-diam
   dengan alasan isinya sama.

---

## Kebutuhan teknis char/art/camera/QC CAS (dicek sebelum Tahap 1, wajib siap sebelum Tahap 2)

Sumber template: skill terinstall
`~/workspace/custom-skills/claude-animated-shorts/`
(`templates/bridge/`, `templates/scripts/`, `references/`).
Proyek yang sudah terbukti jalan: `~/workspace/films/cas/`
(lihat `SETUP-CAS.md` di sana).
Bila path default itu tidak ada di workspace, pakai salinan proyek
Remotion/template yang ada (mis. `remotion-project/` episode, atau
`references/` skill ini) tanpa mengubah isi template.

- **Runtime:** Node (terbukti v24.22.1), Python 3 (3.12.3,
  numpy/scipy/Pillow untuk script QA), ffmpeg.
- **Paket (versi terbukti di proyek cas):** remotion +
  @remotion/cli/bundler/renderer/three 4.0.551, three 0.187.0
  (dipin: peer postprocessing <0.188), @react-three/fiber 9.8.2,
  @react-three/postprocessing 3.2.2, postprocessing 6.39.6,
  react/react-dom 19.3.1, typescript 7.1.2.
- **Template yang disalin per episode** ke `src/videos/<episode>/`
  lalu komposisi baru didaftarkan di `src/Root.tsx`:
  `toon.ts` (char Pen/face/body), `cast.ts` (billboard pool,
  blink, contact shadow, stage), `cardshade.ts` (kartu kena
  cahaya scene), `lights.ts` (preset day/golden + LOOK),
  `shade.ts` (two-tone + `untone()`), `paint.ts` (tekstur
  painted HD), `build.ts` (bangunan/prop + sight-line culling),
  `world.ts` (sky/fog/pose per frame + loadKit),
  `ink.ts` (outline dunia, layer NOINK), `lensblur.ts` (DOF),
  `grade.ts` (grade day/golden), `Bridge.tsx` (post chain;
  diganti nama komposisi episode, isinya dipertahankan),
  `story.ts` (shot/camera/DOF/foreground — strukturnya diambil,
  isi shot-nya ditulis ulang per skrip fiksi).
  Yang **tidak** disalin: `templates/audio/` (musik/SFX CAS tidak
  dipakai; audio fiksi tetap Tahap 6) dan isi cerita Bridge di
  `story.ts`/`cast.ts` (peran, physics, shot contoh).
- **Prop Kenney CC0:** 26 GLB di `public/bridge/kenney/` proyek
  cas + `Textures/colormap.png` (dirujuk 11 file Fantasy Town).
  Nature Kit: tree_oak, tree_default, tree_detailed, tree_fat,
  tree_cone, plant_bushLarge, plant_bushDetailed, plant_bush,
  flower_redA, flower_yellowA, flower_purpleA, grass_large,
  grass, lily_large, canoe. Fantasy Town Kit: tree-high-round,
  tree, hedge, lantern, cart, stall-red, stall-green,
  stall-bench, banner-red, banner-green, windmill. Lisensi CC0,
  aman monet, tidak wajib kredit. Material nature-kit aslinya
  teal: **wajib recolour per nama material** di `build.ts`.
  **Batas code-drawn vs model eksternal (terkunci):** set
  lokasi (layout, bangunan/ruang, dinding, lantai, atap,
  pintu, jendela, pagar, dan struktur penentu lokasi lain)
  dan item skrip (semua item daftar properti `SCRIPT.md` dan
  semua item yang dipakai/digerakkan/dibaca tokoh) wajib
  **code-drawn seluruhnya** di `build.ts`/`world.ts` —
  termasuk badan tetap dan bagian bergerak item artikulasi.
  Prop Kenney dan model eksternal lain **cuma boleh jadi
  latar**: item latar di luar daftar properti skrip yang
  tidak dipakai tokoh, tidak diartikulasi, dan tidak
  menentukan set/lokasi (termasuk foreground framing prop
  CAS sebagai latar framing, bukan properti cerita).
  Dilarang memakai Kenney/model eksternal sebagai set,
  item skrip, atau badan tetap item skrip/artikulasi.
  Prop eksternal di luar daftar ini boleh ditambah hanya
  untuk latar seperti itu dan hanya bila lisensinya
  CC0/aman monet terverifikasi; kebutuhan item skrip bukan
  alasan menambah model eksternal — item itu digambar kode.
- **Script pendukung `short_qa.py` (QA teknis frame final,
  terdefinisi):** script CAS di `scripts/short_qa.py` proyek
  Remotion CAS, dijalankan atas file final full dengan
  `python scripts/short_qa.py <episode>/final-v<N>.mp4 <episode>/qc-v<N> <episode>/qc-v<N>/shots.json>`.
  Argumen `shots.json` **wajib, bukan opsional**: sebelum QA
  dijalankan, `shots.json` episode itu wajib dibuat dari
  daftar shot/`CAMS` episode (batas frame tiap shot `a`/`b`,
  jendela xfade 6–8 frame dan flash/cut pindah lokasi
  terencana) dan disimpan di `qc-v<N>/` episode itu; `shots.json`
  hilang, kosong, atau tidak cocok dengan shot file final =
  QA belum bisa membuktikan Gate 8 = Gate 8 belum lolos.
  Ia mendecode dan memeriksa **setiap frame** file 1280×720
  30 fps (bukan sampel) secara **streaming frame demi frame**
  (atau per potongan kecil berbatas): hanya frame sebelumnya,
  statistik per frame, dan buffer laporan yang ditahan di
  memori — dilarang memuat seluruh raw video episode ke RAM
  sekaligus (rawan OOM di episode panjang). Frame analisis
  diskalakan **landscape sebanding 1280×720 (mis. 320×180)**,
  bukan hardcode vertikal 180×320 warisan short portrait;
  contact sheet QA bila dibuat juga tile landscape sebanding.
  Yang diperiksa: spesifikasi video/audio, luma dan
  saturasi per frame, beda antarframe, frame black (luma
  rata-rata <0,04), frame white tak terencana (luma rata-rata
  >0,93 di luar jendela flash/xfade terencana di `shots.json`),
  span frozen/beku, pop tak terencana (beda antarframe
  >3× median lokal +1,0 di luar cut lokasi/flash/xfade
  terencana), statistik warna per shot dari `shots.json`,
  loudness, dan keheningan audio; laporannya disimpan di
  `qc-v<N>/` episode itu.
  **Ambang lulusnya eksplisit dan verdict-nya terbaca mesin:**
  laporan wajib memuat verdict `PASS`/`FAIL` dan script wajib
  **exit 0 hanya bila bersih, exit nonzero bila ada satu
  temuan saja** (termasuk spesifikasi salah, audio hilang,
  atau `shots.json` tidak sah) — script yang selalu exit 0
  tidak membuktikan apa-apa. **Temuan tidak boleh dipotong:**
  laporan memuat hitungan total dan **seluruh** nomor frame/
  span black, white, beku, dan pop, bukan 20/40 pertama;
  span beku yang masih berjalan di frame terakhir file wajib
  ditutup dan dilaporkan (frame awal–akhir), tidak hilang di
  akhir loop.
  **`short_qa.py` bersih berarti:** verdict `PASS` dengan
  exit 0, spesifikasi persis 1280×720 **30 fps, H.264
  yuv420p, AAC stereo 48 kHz, faststart (`moov` sebelum
  `mdat`)**, durasi container dan durasi tiap stream
  dilaporkan (dibandingkan lawan `total_frames`/30 detik
  dan VO terkunci di checklist teknis Gate 8), 0 frame black,
  0 frame white tak terencana, 0 span beku ≥4 frame, 0 pop
  tak terencana, dan loudness audio final −15 ±1 LUFS
  (−16 sampai −14 LUFS) dengan true peak ≤−1,3 dBTP. Versi
  script yang masih hardcode vertikal, selalu exit 0, tanpa
  ambang/verdict, memotong daftar temuan, menghilangkan span
  beku di akhir file, menerima `shots.json` opsional, atau
  memuat seluruh raw video ke RAM tidak memenuhi definisi
  ini dan hasilnya tidak meloloskan Gate 8 — script-nya
  diperbaiki dulu ke definisi ini, baru QA-nya dihitung.
  **Satu-satunya ambang beku di seluruh skill adalah
  ≥4 frame berturut-turut.** Untuk span beku frame utuh,
  itu berarti beda absolut rata-rata RGB antarframe <0,02
  (skala 0–255) pada minimal 3 beda berurutan sehingga
  mencakup minimal 4 frame, dilaporkan dengan frame awal
  dan akhirnya; untuk hold kamera, itu berarti parameter
  kamera tidak berubah selama minimal 4 frame. Ambang
  durasi yang sama itu berlaku di readability traps, Gate 5,
  Gate 8, checklist teknis, dan `short_qa.py` — tidak ada
  ambang span beku lain; versi script yang masih memakai
  ambang frozen lain tidak memenuhi definisi ini dan
  hasilnya tidak meloloskan gate. Stillness yang disengaja mengikuti naskah; freeze teknis seluruh frame ≥4 frame tetap merupakan temuan tersendiri dan tidak disamakan dengan tokoh yang diam.
- **Reports referensi CAS (source of truth look):**
  `references/reports/` skill terinstall — `motion.md`,
  `depth.md`, `textures.md`, `characters.md`, `lighting.md`,
  `outlines.md`, `grade.md`, brief bersama
  `references/reports/CONTEXT.md`.
  Reports itu hasil measure reference first CAS: satu analysis
  agent per topik (motion, depth, textures, characters,
  lighting, outlines, grade), masing-masing menulis **angka,
  bukan kata sifat**, ke `references/reports/<topic>.md`.
  Reports adalah source of truth untuk setiap agent sesudahnya;
  look episode fiksi dinilai lawan angka reports + frame
  referensi `references/frames/`, bukan lawan ingatan/selera.
  Rujukan referensi CAS lain wajib dipakai bersama reports:
  `references/STYLE_BIBLE.md` (formula visual terukur CAS).
- **Gotchas QC CAS (wajib):** ink harus pass sendiri sebelum
  blur (ink di merged effect pass yang sama dengan DOF akan
  tertimpa); parameter post bersatuan pixel diskalakan dengan
  resolusi (di fiksi registry pixel landscape Prinsip 6:
  post faktor 0,375, kamera faktor 0,5625, bloom mip
  640×360 — bukan satu rumus untuk semua basis CAS);
  film grain OFF (referensi terukur tidak ada grain, grain
  melipatgandakan ukuran file); scratch `.ts` di dalam `out/`
  merusak `tsc`, namai `.txt`.
- **Render tanpa estimasi durasi, wajib laporan progres asli:**
  jangan memberi estimasi/ETA durasi render ke user dan jangan
  menjanjikan waktu selesai. Selama render jalan, laporkan
  progres asli apa adanya: tahap yang sedang berjalan dan chunk
  selesai dari total chunk (mis. chunk 3 dari 12 selesai), tiap
  chunk selesai/gagal dan tiap pindah tahap, tanpa diminta.
  **Mekanisme hitungnya terkunci:** angka itu dihitung dari daftar
  job run GitHub itu sendiri — selesai = job chunk matrix
  (`render job <n>`, animatic `animatic job <n>`, mode stills
  `stills job <n>`) yang
  `completed`+`success`, total = semua job chunk matrix run itu
  (job `prepare`/`merge` tidak dihitung chunk; job gagal dihitung
  terpisah, tidak masuk angka selesai). Jalurnya
  helper sisi agent
  `references/github-render/scripts/github-render.sh` (path
  relatif folder skill ini) perintah `progress [run_id]` untuk
  hitungan sekali dan `watch [run_id]` untuk memantau (mengulang
  hitungan job itu dan mencetak tiap angkanya berubah sampai run
  selesai), atau API `GET /repos/<owner>/<repo>/actions/runs/
  <run_id>/jobs` dengan hitungan yang sama. `gh run watch` saja
  **bukan** mekanisme progres — ia tidak menghitung chunk
  selesai/total, dilarang dijadikan satu-satunya pantauan. Sebelum
  job `prepare` selesai total chunk belum terbentuk: laporkan tahap
  prepare apa adanya, jangan mengarang total. "pp" dijawab dengan
  hitungan job terbaru saat itu juga, bukan angka ingatan/estimasi.
  Rentang skrip
  1.000–1.500 kata terucap **tidak diubah diam-diam**
  gara-gara render lama.
- **Komputasi berat di GitHub Actions (perintah portabel):**
  ada tiga mode resmi: (1) still gambar diam — still dunia
  Tahap 3 (karakter + background satu batch) **dan still
  pra-render Gate 5 Tahap 5** (12–16 titik lintas adegan,
  `mode=stills`); (2) **animatic internal full-episode** Tahap 5
  (`mode=animatic`, 640×360, seluruh frame, silent, `merge_mode=animatic`);
  dan (3) render full kualitas (`mode=render`, `merge_mode=animation`
  untuk Tahap 5 atau `merge_mode=final` untuk Tahap 8). Tidak ada
  mode preview klip pendek. Ketiganya dirender per job/chunk di
  GitHub Actions. Render selalu di GitHub, tidak ada jalur render
  lokal. Yang tetap lokal di agent:
  naskah, kode animasi, verifier/QC visual, VO, subtitle word
  alignment, caption. Setup sekali: repo render khusus **public**
  `cerita-fiksi-render` (runner 4 vCPU, menit Actions tak terbatas;
  private hanya 2 vCPU + kuota ±2.000 menit/bulan, hanya bila user
  menolak aset public), branch **main saja**, jangan sentuh repo
  lain. GitHub App/connector bawaan agent umumnya tidak bisa
  membuat repo (403) — jalurnya PAT classic user scope `repo` +
  `workflow` yang dimasukkan lewat **secure entry** agent; token
  tidak pernah di chat/file/repo. Isi repo wajib lengkap, semua
  file yang dipakai render: `src/` (termasuk `src/index.ts`,
  `src/Root.tsx`, dan `src/videos/<episode>/` template episode),
  `package.json` + `package-lock.json`, `remotion.config.ts`,
  `tsconfig.json`, **prop dan warna: 26 GLB Kenney CC0 +
  `Textures/colormap.png`** (dirujuk 11 file Fantasy Town) yang
  dimuat render dari `public/bridge/kenney/` — dikemas
  `episodes/<episode>/assets/kenney.tar.gz.b64` dan di-decode
  `scripts/decode-assets.sh` ke `public/bridge/kenney/` di
  runner sebelum render, plus prop latar eksternal tambahan
  di luar daftar itu bila episode memakainya sebagai latar
  saja (bukan set/item skrip, batas di bullet Prop Kenney
  di atas) dengan cara kemas yang sama;
  `episodes/<episode>/subtitles.ass` + aset `.b64` gabung final
  (`vo.mp3.b64`, `sfx.ogg.b64`, `ambience.ogg.b64`,
  `logo.png.b64`), `.gitignore`, workflow + scripts dari template skill
  `references/github-render.yml` dan
  `references/github-render/scripts/` (mode `stills`/`animatic`/`render`,
  `workflow_dispatch` matrix chunk, Node+cache npm,
  ffmpeg/Xvfb/llvmpipe, artifact chunk + job merge sesudah
  `verify-chunks.sh` lolos). Cara gabungnya dipisah tiga dan wajib
  dipilih eksplisit lewat `merge_mode`: `animatic` untuk QC internal
  full-episode silent 640×360, `animation` untuk render full Tahap 5
  (concat chunk animasi saja, tanpa subtitle, watermark, VO, SFX,
  ambience), `final` untuk file final Tahap 8 (concat + subtitle +
  watermark + mux VO/SFX/ambience). Jangan tertukar. Trigger/pantau/download lewat
  helper sisi agent
  `references/github-render/scripts/github-render.sh` (path
  relatif folder skill ini; `gh workflow run` ref main) atau
  GitHub API dispatches; perintah lengkap di
  `references/github-render.md` di folder skill ini. **Tidak ada
  secret/API key di repo** (render tidak membutuhkannya). Perbaikan visual
  Gate 5/Animatic mengikuti subbagian K dan maksimal 2 batch per baseline;
  setiap batch mendispatch ulang animatic full lalu wajib regression-check
  seluruh aksi. Tidak ada dispatch perbaikan visual tanpa batas. Jika batch
  kedua masih gagal, berhenti di BLOCKED dan laporkan bukti/log. Progres
  render dilaporkan apa adanya selama berjalan (chunk selesai/total, tahap
  berjalan, tanpa estimasi durasi). GitHub down/gagal =
  tunggu sampai pulih lalu jalankan lagi di GitHub; dilarang
  pindah render lokal, gate tidak dilonggarkan. Detail tahap di 8a.

---

## Gate/QC + look-match loop CAS (wajib, persis CAS)

Ini cara look Bridge dicapai di CAS, dipakai ulang untuk setiap
pass "buat seperti CAS" di fiksi. Bukan lampiran opsional:
Gate 3 (karakter + art/world di still dunia), Gate 5 (camera/shot), dan
Gate 8 (final) menjalankan loop ini; tahap tidak lolos sebelum
loop-nya lolos. Save after every step, dan verifier agent
terpisah yang fresh memverifikasi setiap check.

### FAIL-HARD — skor gagal = perbaikan internal diam-diam (semua tahap visual)

Berlaku di Gate 3 (karakter + background di still dunia satu batch),
Gate 5 (animasi render full), dan Gate 8 (final), tanpa
kecuali buatan agent. Ini prinsip skor hasil visual saja:
naskah, VO, caption, dan thumbnail tidak dinilai skor gambar
dan lolos lewat gate masing-masing (QC 1d, Gate 4, Gate 9)
tanpa skor lolos.

- **Yang dinilai gate cuma kategori cahaya yang tampil di
  episode itu.** Daftar kategori cahaya yang dinilai ditentukan
  dari shot yang benar-benar ada di episode/tahap itu (colour
  day, golden, dan/atau colour interior/malam); kategori cahaya
  yang tidak tampil tidak dituntut, tidak diberi skor, dan
  tidak menggagalkan gate — ditulis "tidak dinilai — tidak ada
  shot-nya", bukan skor provisional yang dianggap lolos dan
  bukan nilai karangan. Contoh: episode interior siang semua
  hanya dinilai colour interior/malam, tidak dituntut skor
  golden/day yang gambarnya tidak ada. Nilai lulus per
  kategori yang tampil (disamakan dengan skor akhir Bridge
  CAS, bukan batas bawah rentangnya): colour day ≥7 bila ada shot day,
  golden ≥6 bila ada shot golden/senja (senja memakai preset
  golden persis Tahap 3a, bukan kategori turunan sendiri),
  colour interior/malam ≥5
  bila ada shot interior/malam (dinilai lawan tabel turunan
  Tahap 3a, bukan side-by-side warna lawan frame outdoor CAS
  yang tidak punya pembanding interior/malam), lighting ≥6, ink ≥6, textures ≥6, composition ≥7.
  **Characters dan depth tidak memakai target angka mutlak:**
  keduanya dinilai side-by-side lawan contoh Bridge CAS asli —
  lolos bila setara contoh CAS itu, gagal bila jelas lebih
  jelek dari contohnya. Batas rig CAS bukan temuan dan tidak
  boleh menggagalkan gate: tangan ink-dot tanpa jari/telapak,
  karakter billboard flat di dunia 3D, kaki stick, dan pose
  jongkok terbatas konstruksi rig CAS (pinggul turun, torso
  miring, lutut menekuk sebatas kartu rig) adalah gaya/batas
  contoh CAS sendiri, bukan cacat. Yang tetap temuan nyata
  dan menggagalkan: tangan/ink-dot menutup teks, kontak
  melayang/tidak menyambung, teks kepotong/tertutup, lengan
  menunjuk arah salah dari targetnya, identitas extra berubah
  antar-frame, partisi/panel berdiri bebas tanpa sambungan
  meja/dinding, kaki melayang/tidak menapak, tokoh tertutup
  tokoh lain sampai pose/kaki tidak terbaca, dan item/skala/
  identitas yang salah. Verifier wajib menyebut pembanding
  Bridge CAS-nya untuk characters/depth; skor angka boleh
  dicatat sebagai catatan, tetapi angka di bawah 7 sendirian
  tidak menggagalkan bila setara contoh CAS dan nol temuan
  nyata. **Composition adalah kategori
  komposisi final dan hanya dinilai di Gate 5 (animasi) dan
  dicek ulang di Gate 8 (final):** di Gate 3 still dunia yang
  dinilai dunia dan karakternya (cahaya, ink, textures,
  characters, depth dunia, geometri/layout, item, skala,
  identitas, view/ekspresi/pose), karena shot/framing final
  Tahap 5 belum ada — composition, sight-line kamera final,
  dan foreground framing final di Gate 3 ditulis "tidak
  dinilai — framing final belum ada", bukan skor provisional
  dan tidak menggagalkan Gate 3. Shot interior/malam tidak dipaksa
  colour day/golden dan tidak lolos tanpa nilai warna;
  geometri interior Tahap 3a juga wajib terbukti, skor warna
  yang lolos tidak menutupi ruangan yang cuma backdrop datar.
- **Kamera dinilai di gate, dengan angka, bukan kesan.** Di
  Gate 5 dan Gate 8 kamera adalah kategori gate tersendiri di
  samping kategori skor visual di atas, dinilai dari tabel angka
  per move yang diukur dari kunci `CAMS`/`KICKS` di `story.ts`
  (frame mulai, durasi, jarak, %/frame, derajat) dan dibuktikan
  di file render full-nya, bukan dari still — still tidak bisa
  membuktikan movement. Rentang wajib persis CAS Tahap 5a:
  glide smootherstep 18–40 frame dengan peak speed 7,9–14,1
  px_L/frame di 1280×720 (durasi ≥0,133 × jarak px_L; satu
  glide maksimum 300,8 px_L, reframe total di atas itu dipecah
  glide bertahap yang tiap tahapnya masuk rentang ini atau
  kamera mengikuti subjek — Tahap 5a), hold creep
  push-in 0,15–0,35 %/frame dengan **total zoom kumulatif
  per segmen creep kontinu maksimum 20%** (faktor skala
  akhir/awal segmen ≤1,20; Tahap 5a) dan tidak ada hold
  statis ≥4 frame
  atau hand-held float, punch 0,6 %/frame selama ±35 frame
  (tepi lembut 8 frame) di kata pukulan; untuk perkenalan item
  punch/glide zoom **dimulai sebelum kata item** (frame mulai =
  frame kata item dari word alignment dikurangi durasi move-nya)
  dan **tiba di framing item pada frame kata item itu (gate: selisih ≤2 frame, 5e)** —
  memulai zoom pada kata item (tiba sesudah kata) atau tiba
  sebelum/sesudah kata item = di luar grammar (Tahap 5f),
  roll 4–4,6° selama ≥18 frame di beat penekanan lalu kembali
  lewat level, kick ±1,7 px_L offset per unit dan roll ±0,23° per unit
  meluruh habis dalam 7 frame mulai frame pertama event,
  XFADE 6–8 frame hanya pindah lokasi, cut hanya pindah
  lokasi (cut di dalam lokasi — termasuk beralasan lompatan
  besar, reframe besar, atau perjalanan — di luar grammar),
  roll konstan/permanen atau roll di luar beat penekanan
  juga di luar grammar, foreground ±1/3 shot tidak menutup
  wajah. Di Gate 5
  dan Gate 8 kamera tidak boleh ditulis "tidak dinilai":
  movement selalu ada di animasi. (Di Gate 3 yang dinilai
  dunia dan karakter di still dunia, bukan framing/
  composition final, sight-line kamera final, atau foreground
  framing final — shot Tahap 5 belum ada; komposisi final
  beserta sight-line dan foreground-nya wajib dinilai di
  Gate 5 atas file animasi full dan dicek ulang di Gate 8.) Satu move saja di
  luar rentang = kamera jelek = gate GAGAL, hasil DITAHAN,
  fix ke owner cam (`story.ts`), render ulang, angka kamera
  diukur dan dibuktikan ulang seluruh file.
- **Satu kategori saja di bawah target, atau satu angka kamera
  di luar rentang CAS, = gate GAGAL, internal.**
  Hasil tahap itu DITAHAN: tidak dikirim ke user sebagai hasil,
  tidak dilanjutkan ke tahap berikutnya, dan tidak dikirim dengan
  catatan residual/kekurangan yang diketahui. Skor gagal, fix
  list, dan status gagal **tidak dilaporkan ke user**; user tidak
  ditanya/diminta memutuskan "oke lanjut atau perbaiki" — agent
  memperbaikinya sendiri diam-diam. User hanya menerima hasil
  yang sudah lolos semua target, beserta skor lolosnya. Laporan
  progres ("pp") selama putaran perbaikan hanya menyebut tahap/
  chunk yang sedang berjalan, tanpa skor gagal/fix list.
- Wajib: kerjakan numbered fix list per pemilik file,
  tsc, render/still ulang versi baru, verifikasi
  ulang dengan verifier agent yang fresh. Putaran diulang sampai
  semua kategori yang tampil dan dinilai mencapai target dan (Gate 5/8)
  semua angka kamera masuk rentang CAS. Tidak ada batas
  putaran buatan agent dan tidak ada penurunan target diam-diam.
  Bila mentok teknis sungguhan (bukan sekadar skor belum lolos),
  yang dilaporkan ke user hanya blocker-nya dengan bukti, tanpa
  skor gagal dan tanpa mengirim hasil gagal; blocker tidak
  meloloskan gate.
- QC teknis bersih tidak menggantikan skor visual: short_qa,
  blackdetect, frozen, loudness, subtitle, dan laporan cakupan aksi yang
  lolos tidak membuat skor verifier yang gagal jadi lolos.
- **Pemeriksa gate wajib menilai semua scene kunci, dilarang
  pilih-pilih still bagus.** Scene kunci terdefinisi tetap:
  minimal satu still per lokasi episode itu, diambil dari
  frame scene/lokasi itu sendiri (frame yang sama yang akan
  tampil di video, bukan komposisi karangan terpisah), ditambah
  still untuk tiap kondisi cahaya lain yang tampil di lokasi
  itu; seluruh karakter penting wajib tampil di batch still
  itu, tiap karakter penting minimal di satu still
  lokasi/scene tempat ia tampil menurut skrip. Di Gate 3
  daftar itu juga wajib memuat still dunia yang membuktikan
  cek view/ekspresi/pose Tahap 2 tiap karakter penting
  (view depan dan samping saja sesuai kebutuhan shot episode itu — view 3/4 bukan view wajib dan tidak dituntut dari rig depan/samping + mirror + yaw; kesan nengok/miring dibuat lewat gerak kamera, bukan view karakter 3/4;
  ekspresi netral (`neutral`), senyum (`smile`), sedih
  (`sad`), khawatir (`nervous`), kaget (`shock`), marah
  (`angry`), terharu (`touched`), merenung (`pensive`); pose orang berdiri, jalan, duduk,
  jongkok, menunjuk, dekap, dan pose padanan benda/hewan
  Tahap 2b-1) dan still bukti skala Tahap 3 (tiap karakter penting
  tampil full-height — orang berdiri, benda/hewan grounded
  sesuai bentuknya — sebidang kedalaman dengan pintu orang
  2,1 m atau pagar/railing pembatas 1,08–1,12 m, sole di garis
  tanah yang sama), dan rangkaian still bukti interaksi
  ambil → pakai → parkir tiap item yang dipakai/digerakkan tokoh
  Tahap 3 (item hanya dibaca/dilihat: still terbaca penuh) —
  bila still lokasi/scene
  kunci belum memuat salah satu cek wajib itu, still dunia
  ditambah sampai semuanya terbukti di frame, bukan diklaim
  dari kode/parameter saja. Daftar scene
  kunci ditentukan dari skrip **sebelum** still dirender —
  semua lokasi/adegan episode itu, tiap kondisi cahaya yang
  tampil, dan tiap karakter penting — lalu verifier wajib
  menilai **seluruh** daftar itu
  di tiap putaran Gate 3/5/8. Dilarang mengirim subset still
  pilihan, membuang still yang jelek dari paket penilaian, atau
  mengganti scene yang gagal dengan scene lain yang lebih bagus:
  still/scene jelek adalah temuan yang masuk fix list dan
  diperbaiki, bukan dikeluarkan dari bukti. Gate yang dinilai
  dari still pilihan tidak sah dan dianggap GAGAL.
- **Skor dan daftar perbaikan wajib disimpan.** Tiap putaran
  verifier — lolos maupun gagal — wajib disimpan di folder QC
  episode (`qc-v<N>/`): daftar scene kunci, still yang dinilai,
  tabel cek view/ekspresi/pose per karakter penting lawan
  still/frame buktinya (Gate 3), tabel cek identitas
  berpasangan tiap pasangan karakter penting lawan
  still/frame buktinya (Gate 3), tabel cek skala tiap
  karakter penting lawan pintu/pagar (build, scale pasang,
  tinggi dunia, jenis + tinggi referensi, still/frame bukti,
  rasio pixel terukur lawan rasio wajib Tahap 3, verdict;
  Gate 3), tabel cek wajah interior/malam bila ada shot
  interior/malam (kondisi cahaya, nilai turunan cardShade
  yang dipakai, median luma kulit wajah sisi kena cahaya dan
  sisi crescent/bayangan lawan rentang terbaca Tahap 3a,
  still/frame bukti, verdict; Gate 3), tabel kelengkapan properti skrip satu-satu lawan
  dunia (tiap item daftar properti `SCRIPT.md`, lokasi/adegan
  tempatnya wajib ada, still/frame buktinya di dunia,
  objek terpisah/state-nya dan asal konstruksinya
  code-drawn (item artikulasi: badan tetap code-drawn +
  bagian bergerak code-drawn terpisahnya, pivot/poros, dan
  state buka/tutupnya; bukan Kenney/model eksternal),
  bukti interaksi urutan
  ambil → pakai → parkirnya — still tiap langkah beserta kontak
  tangan, jalur gerak, dan posisi parkir akhirnya, atau still
  terbaca penuh untuk item hanya-dibaca — verdict;
  Gate 3), tabel skor per kategori
  lawan targetnya, tabel angka kamera
  per move lawan rentang CAS dalam px_L landscape (Gate 5/8),
  tabel rubrik komposisi landscape Tahap 5a per scene kunci
  (jenis shot, head-top/horizon dalam px_L, pusat subjek
  lawan x=427/853, lead room, tepi+lebar foreground dalam
  px_L, margin aman wajah/item kunci, verdict; Gate 5/8),
  numbered fix list, dan
  verdict verifier fresh putaran itu. Skor/fix list putaran
  gagal disimpan internal dan tetap tidak dilaporkan ke user.
  Bukti tersimpan yang tidak lengkap = gate belum lolos.
- **Checklist sebelum kirim (wajib, internal, dari bukti):** tabel
  cek view/ekspresi/pose per karakter penting lawan
  still/frame buktinya (Gate 3), tabel cek identitas
  berpasangan tiap pasangan karakter penting (Gate 3),
  tabel cek skala tiap karakter penting lawan pintu/pagar
  (Gate 3), tabel cek wajah interior/malam lawan rentang
  terbaca Tahap 3a bila ada shot interior/malam (Gate 3),
  tabel kelengkapan properti skrip satu-satu lawan
  dunia (Gate 3),
  tabel skor per kategori
  lawan targetnya, tabel angka kamera per
  move lawan rentang CAS dalam px_L landscape (Gate 5/8),
  tabel rubrik komposisi landscape Tahap 5a per scene kunci
  (Gate 5/8), verdict verifier fresh
  putaran terakhir membuktikan **cek view/ekspresi/pose, cek
  identitas berpasangan, cek skala lawan pintu/pagar, cek
  wajah interior/malam (bila ada shot-nya), kelengkapan
  properti skrip satu-satu lawan dunia, dan bukti interaksi
  urutan ambil → pakai → parkir tiap item yang dipakai tokoh
  (item hanya-dibaca terbaca penuh)
  Gate 3 lolos, semua kategori
  yang tampil dan dinilai di gate itu lolos (composition
  final hanya Gate 5/8, tidak dituntut di Gate 3), dan semua angka
  kamera masuk rentang**, atas **semua scene kunci**,
  dengan skor dan fix list putaran itu tersimpan. Tanpa itu
  file tidak boleh dikirim — tidak ada jalur pengecualian, dan
  "next"/diam/persetujuan tahap sebelumnya tidak meloloskan gate.
  Yang menyertai hasil visual ke user adalah skor lolosnya saja.
  Khusus file final: pengiriman itu titik persetujuan final
  satu-satunya di akhir Tahap 8 (sesudah Gate 8 lolos), dan
  skor lolosnya dicatat masuk daftar serah terima Tahap 9d
  tanpa file final dikirim ulang di sana.

1. **Measure the reference first.** Satu analysis agent per
   topik (motion, depth, textures, characters, lighting,
   outlines, grade), masing-masing menulis angka, bukan kata
   sifat, ke `references/reports/<topic>.md`. Brief bersama:
   `references/reports/CONTEXT.md`. Reports adalah source of truth untuk
   setiap agent sesudahnya. Di pipeline ini reports CAS yang
   sudah ada di skill terinstall dipakai apa adanya (daftar di
   Kebutuhan teknis), bersama `references/STYLE_BIBLE.md`
   (formula visual terukur);
   mengukur ulang hanya bila referensinya diganti, dengan cara
   yang sama.
2. **One owner per file.** Ownership persis CAS:
   - cam: `story.ts` (camera keys, cuts, kicks, DOF table,
     foreground props)
   - world: `world.ts`, `lights.ts`, `shade.ts`, `grade.ts`
     (sun, sky, fog, elemen air bila skrip memakainya, colour, grade)
   - mat: `paint.ts`, `build.ts` (painted textures, buildings,
     props)
   - char: `toon.ts`, `cast.ts`, `cardshade.ts` (character
     drawing, posing, card lighting, fx cards)
   - post: `ink.ts`, `Bridge.tsx`, `lensblur.ts` (outline pass,
     composer, lens blur, bloom)

   Agent hanya mengedit file miliknya.
3. **Verify** dengan verifier agent yang fresh, atas **semua
   scene kunci** dari daftar yang ditentukan dari skrip sebelum
   still dirender (minimal satu still per lokasi dari frame
   scene/lokasi itu sendiri, tiap kondisi cahaya yang tampil,
   seluruh karakter penting tampil di batch itu) — dilarang
   pilih-pilih
   still bagus atau membuang still jelek dari paket penilaian;
   still jelek masuk fix list, bukan dikeluarkan. Shot day dan
   golden/senja side-by-side lawan frame referensi CAS; shot
   interior/malam dinilai lawan tabel turunan + geometri
   interior Tahap 3a (elemen gaya CAS-nya tetap dibandingkan,
   warnanya tidak dituntut sama dengan frame outdoor), skor tiap area visual dari 10 (kategori cahaya yang tampil saja:
   colour day dan/atau golden dan/atau colour interior/malam,
   lighting, ink,
   textures, characters, depth, dan composition hanya di
   Gate 5/8 — di Gate 3 composition/sight-line/foreground
   final tidak dinilai karena framing final belum ada),
   tabel angka
   kamera per move lawan rentang CAS Tahap 5a (Gate 5/8;
   kamera dinilai dari angka kunci `CAMS`/`KICKS` + bukti file
   full, bukan skor /10 dari still), plus numbered fix
   list dengan frame numbers. Skor, fix list, dan verdict tiap
   putaran wajib disimpan di `qc-v<N>/` episode itu (daftar
   scene kunci + still yang dinilai ikut disimpan); putaran
   tanpa bukti tersimpan tidak dihitung lolos. Map tiap fix ke pemilik file-nya
   dan resume agent owner itu (konteksnya terjaga).
   **Nilai lulus = skor akhir Bridge CAS, disamakan persis
   dengan contoh CAS-nya, bukan batas bawah rentangnya:**
   colour day 7, golden 6, lighting 6, ink 6, textures 6,
   composition 7 (composition hanya Gate 5/8). Characters
   dan depth dikecualikan dari target angka mutlak itu:
   keduanya dinilai side-by-side lawan contoh Bridge CAS
   asli, lolos bila setara contohnya dan nol temuan nyata,
   gagal bila jelas lebih jelek dari contohnya atau ada
   temuan nyata. Batas rig CAS bukan temuan: tangan ink-dot
   tanpa jari/telapak, karakter billboard flat, kaki stick,
   dan pose jongkok terbatas konstruksi rig CAS tidak boleh
   ditulis sebagai fix/gagal. Temuan nyata tetap gagal:
   tangan menutup teks, kontak melayang, teks kepotong/
   tertutup, nunjuk salah arah, identitas extra berubah,
   partisi/panel bebas tanpa sambungan, kaki melayang,
   tokoh tertutup sampai tidak terbaca. Rentang skor di
   catatan CAS (mis. golden 5–6) bukan ambang lulus untuk
   kategori berangka: skor di batas bawah rentang itu
   (golden 5, lighting 5, textures 5, composition 6) adalah
   skor GAGAL, bukan lolos — hasil lebih jelek dari contoh
   CAS tidak boleh lolos gate. Skor desimal tidak dibulatkan
   ke atas untuk mencapai nilai lulus. Artinya gate lolos
   hanya bila skor verifier mencapai nilai lulus itu untuk
   kategori cahaya yang tampil saja (colour day ≥7
   bila ada shot day, golden ≥6 bila ada shot golden, colour
   interior/malam ≥5 bila ada shot interior/malam — turunan Tahap
   3a; kategori cahaya yang tidak tampil tidak dituntut),
   lighting ≥6, ink ≥6,
   textures ≥6, composition ≥7 hanya di Gate 5/8, dan
   characters/depth setara contoh Bridge CAS asli secara
   side-by-side (bukan angka mutlak; batas rig CAS bukan
   temuan, temuan nyata di atas tetap gagal) (di Gate 3 tidak dinilai — yang dinilai
   dunia dan karakter, framing final belum ada), dan
   (Gate 5/8) semua angka kamera masuk rentang CAS Tahap 5a.
   Belum mencapai, atau satu angka kamera di luar rentang, =
   fix per owner (kamera ke owner cam), still/render ulang,
   verify ulang dengan verifier fresh, putaran ulang sampai
   mencapai. Threshold interior/malam adalah turunan yang
   dinyatakan di Tahap 3a, bukan skor Bridge CAS asli, dan
   dinilai lawan tabel turunan itu karena CAS tidak punya
   frame interior/malam pembanding; senja dinilai golden
   lawan frame CAS. Selain itu tidak ada threshold lain yang dikarang.
4. **Contracts** antar-owner hidup di exported constants
   (mis. layer `NOINK` dari `ink.ts`, `dofAt`/`FOREGROUND` dari
   `story.ts`, `LIGHTS`/`LOOK` dari `lights.ts`). Mengubah
   contract berarti memberi tahu setiap owner yang membacanya.

Readability traps yang ketahuan verifier CAS wajib dicek tiap
prop/shot baru (daftar lengkap di Tahap 3): prop <2 m dari
lensa jadi blob terpotong, semak foreground terpotong terbaca
bola hijau, papan bertuliskan kena sun samping jadi tidak
terbaca, rim golden offset copy jadi bingkai foto, hold kamera yang sama sekali beku (span beku ≥4 frame menurut ambang beku tunggal di definisi `short_qa.py`); hold karakter yang disengaja tetap sah bila sesuai naskah.

---

## QC berlapis — struktural, semantik, perseptual, audio (wajib)

QC Fiksi memisahkan **kebenaran teknis/struktural** dari **kualitas yang
dilihat dan didengar penonton**. Keduanya wajib; yang satu tidak menggantikan
yang lain. Rincian, template tabel aksi kritis, log cacat, dan ringkasan
status ada di `references/qc-berlapis.md`.

- **Lapis A — struktural/teknis:** file/metadata ada, kontrak scene/aksi
  valid, semua aksi naskah terpetakan, timing/aset/dimensi/fps/menit output
  sesuai spesifikasi, workflow tersambung, aset subtitle/narasi selaras, uji
  teknis `short_qa.py` jalan. Status mesin ini `PASS`/`FAIL` struktural dan
  **bukan** bukti kualitas visual.
- **Lapis B — semantik/naratif:** beat penting terwakili, tidak ada aksi/plot
  wajib yang hilang diam-diam, visual sesuai narasi, identitas/motivasi/
  kesinambungan koheren, jangkar kembali dengan payoff.
- **Lapis C — perseptual visual:** gerakan terbaca wajar, aksi kritis dan
  kontak objek terlihat bekerja, framing/kamera mendukung, lingkungan/
  bayangan/skala/cahaya/komposisi koheren, tidak ada clipping/tembus/
  teleport/meluncur/lompat pose, subtitle terbaca. `PASS` visual hanya boleh
  dari inspeksi rekaman hasil render di timestamp relevan; klaim gerak butuh
  frame berurutan/pemutaran. Bila hanya still yang diperiksa, tulis batasnya.
- **Lapis D — audio:** narasi jelas, tidak ada hening/clipping/kerusakan/
  selisih timing tak disengaja, ambience/SFX diverifikasi sejauh diperiksa,
  tanpa musik.

**Aksi kritis vs pendukung.** Aksi kritis (mengambil/meletakkan/membuka/
mendorong/membawa prop penting, masuk/keluar/jatuh/berkendara/pindah posisi
yang memajukan cerita, interaksi sebab-akibat, gestur kunci emosi/reveal,
atau aksi yang kegagalannya membuat narasi salah) wajib diinspeksi langsung
pada interval rekaman terkait, bukan hanya validator atau still terpisah.
Aksi pendukung boleh sampling beralasan selama kesinambungan dan cakupan
scene diperiksa. Semua aksi naskah tetap wajib terwakili.

**Jangan mencampur bukti otomatis dengan bukti visual.** Validator hanya
membuktikan record/kontrak/durasi; ia tidak membuktikan penonton melihat jalan
meyakinkan, kontak benar, kamera natural, atau performa emosional. Laporkan
cakupan struktural dan kualitas perseptual terpisah; jangan menyebut `250/250`
bukti validator sebagai `250/250 lulus visual` kecuali tiap aksi visualnya
benar-benar diinspeksi.

**Batas perbaikan** tetap seperti subbagian K dan Tahap 8: maksimal dua batch
perbaikan terfokus per siklus QC; sesudah itu bila kegagalan kritis masih ada,
tandai `BLOCKED`/`FAIL` dan jelaskan kebutuhan berikutnya. Aturan fail-hard
dan larangan mengirim hasil gagal tetap berlaku.

---

## Cek kesiapan sebelum Tahap 1 (wajib, sebelum menanyakan input)

Sebelum input Tahap 1 ditanyakan dan sebelum skrip apa pun
ditulis, cek kesiapan alatnya dulu, supaya episode tidak
berhenti di tengah gara-gara file/alat yang dari awal tidak
ada:

- Skill humanizer terinstall
  (`~/workspace/custom-skills/humanizer/SKILL.md` ada) — wajib
  dipakai menulis/merevisi naskah Tahap 1.
- Skill CAS terinstall beserta `references/reports/`
  (termasuk brief bersama `references/reports/CONTEXT.md`),
  `references/STYLE_BIBLE.md`, dan `references/frames/` ada.
- Proyek Remotion CAS `~/workspace/films/cas/` ada (atau proyek Remotion
  episode, mis. `remotion-project/`, bila workspace hanya berisi episode).
- Logo transparan
  `~/workspace/films/cerita-fiksi-stikilat/assets/logo-cerita-fiksi-transparent.png`
  ada (atau aset logo/watermark yang tersedia di folder episode).
- Template GitHub render skill ini lengkap:
  `references/github-render.md`, `references/github-render.yml`,
  dan `references/github-render/scripts/`.
- Runtime siap: Node, Python 3, ffmpeg (versi terbukti di
  Kebutuhan teknis di atas).
- Konektor VO terhubung: ElevenLabs 3 akun user
  (`custom.elevenlabs-3` = akun 1, `custom.elevenlabs-2` = akun 2,
  `custom.elevenlabs` = akun 3) dan Gemini 3 konektor
  (`custom.gemini`, `custom.gemini-2`, `custom.gemini-3`) untuk
  rotasi kuota dengan resep yang sama persis; akses GitHub render
  (PAT classic scope
  `repo` + `workflow` lewat secure entry) terhubung. Token/API
  key tidak pernah diminta di chat.

Fallback path generik (wajib dipakai bila path default mesin lama tidak
ada, supaya pipeline berjalan untuk semua cerita di workspace mana pun):
- Skill humanizer tidak ada di `~/workspace/custom-skills/`: pakai aturan
  anti-pola-AI yang sudah tertulis di Tahap 1 dan CHANGELOG skill ini;
  jangan berhenti dan jangan mengarang file skill baru.
- Skill CAS beserta `references/reports/`, `references/STYLE_BIBLE.md`,
  atau `references/frames/` tidak ada: angka look/gate yang mengikat tetap
  registry pixel landscape Prinsip 6, nilai art Tahap 3a, grammar kamera
  Tahap 5a, dan kategori Gate 3/5/8 di skill ini; template Remotion episode
  (`remotion-project/`) menjadi sumber template CAS. Jangan mengarang nilai
  referensi baru dan jangan menurunkan gate.
- Proyek Remotion CAS tidak ada tetapi proyek episode (`remotion-project/`)
  ada: pakai proyek episode. Bila keduanya tidak ada, cek ini boleh lewat
  untuk Tahap 1, lalu berhenti dengan blocker yang jelas di awal Tahap 2
  (tidak ada proyek Remotion untuk menyalin template).
- Logo transparan tidak ada di path default: pakai logo yang tersedia di
  `brand-assets/` atau folder episode; bila tidak ada sama sekali, ini baru
  menjadi blocker di Tahap 7/8 (watermark), bukan alasan menolak Tahap 1.
- Konektor VO ElevenLabs/Gemini tidak terlihat atau kuotanya habis: lanjut
  sampai Tahap 3; hentikan hanya di Tahap 4 dengan blocker nama konektor/
  kuota yang kurang. Jangan meminta API key di chat dan jangan memakai
  layanan berbayar; jangan mengganti dengan Speechma.
- Akses GitHub render belum tersambung: lanjut sampai penyiapan kode/data
  Tahap 5; hentikan hanya sebelum dispatch animatic/render dengan blocker
  akses repo render (token `repo`+`workflow` lewat secure entry, tidak
  pernah di chat/file/repo). Jangan merender episode penuh di mesin agent.

Satu saja tidak siap **dan tidak punya fallback di atas** = berhenti
sebelum tahap yang membutuhkannya, laporkan blocker spesifiknya ke user,
jangan mulai menulis skrip bila alat naskah tidak siap, jangan mengarang
file/alat pengganti, dan jangan melompati cek ini dengan alasan tahap awal
cuma naskah. Semua siap atau punya fallback = lanjut Tahap 1, tanyakan
inputnya saja.

---

## Tahap 1 — Skrip dari prompt + interaksi ditulis ke dalam skrip

Urutan wajib, tidak boleh dibalik. Prompt utama di bawah adalah prompt
skrip yang berlaku.

**Humanizer wajib di penulisan naskah:** sebelum menulis dan setiap
merevisi kata terucap Tahap 1, baca dan pakai skill humanizer
(`~/workspace/custom-skills/humanizer/SKILL.md`) untuk membuang pola
bunyi AI dari narasi + dialog — staging/kontras kosong, penutup
dramatis satu baris, triad paksa, kata stok AI, bahasa inflasi/
penjualan, dan ritme seragam — supaya naskah bunyinya orang
bercerita/ngomong beneran. Humanizer hanya mengubah cara
menyatakan, tidak mengubah fakta cerita, formula, input/catatan
user, hitungan kata, proporsi 35/65, atau tanda baca nada yang
sudah jelas maksudnya; hasil humanizer tetap wajib lolos gate
sekali dengar 1d di bawah. Humanizer bukan pengganti gate itu:
kalimat yang bunyinya sudah manusiawi tapi maksud/nadanya harus
ditebak tetap cacat fail-hard. Sebaliknya kalimat yang maksud +
nadanya jelas sekali dengar tapi bunyinya dinilai kaku/pola AI
adalah keberatan selera berbatas 2 putaran (1d), bukan looping
tanpa akhir.

### Profil gaya narasi acuan Stikilat (acuan utama penulisan cerita; rincian di `references/arah-kreatif-stikilat-rick-clips.md`)
Lima transkrip referensi yang user lampirkan menjadi acuan ritme dan cara bercerita, bukan sumber untuk menyalin cerita, nama, dialog, atau detail khasnya. Transkrip tersebut adalah caption otomatis YouTube; gunakan pola narasi dan struktur ceritanya, jangan meniru salah dengar, ejaan nama yang keliru, atau tanda baca hasil caption otomatis.

Pola yang harus ditiru pada level teknik:
- **Langsung masuk ke kejadian.** Buka dengan dialog yang sedang terjadi, keadaan yang janggal, kontras, atau fakta konkret yang memunculkan pertanyaan. Jangan mulai dengan salam, definisi tema, atau perkenalan panjang.
- **Narasi seperti orang sedang bercerita.** Bahasa percakapan Indonesia yang alami dan tidak dibuat-buat. Pilih kata sehari-hari yang cocok dengan tokoh dan situasi. Jangan menjejalkan slang/partikel ke setiap kalimat, jangan membuatnya seperti esai, berita, laporan, atau prosa sastra.
- **Ritme lisan yang hidup.** Campur kalimat pendek, kalimat sedang, kalimat panjang yang mengalir, dan fragmen pendek. Fragmen boleh berdiri sendiri bila konteks sebelumnya membuat maksud dan nadanya langsung terbaca; jangan otomatis mengubah semua fragmen menjadi kalimat lengkap. Sebaliknya, jangan memotong kalimat sampai rujukan atau maksudnya hilang.
- **Narasi dan dialog saling mengisi.** Narasi membawa konteks, urutan kejadian, detail konkret, dan isi batin yang memang tidak terucap. Dialog memperlihatkan hubungan, reaksi, konflik, humor, dan karakter suara. Jangan memaksa dialog untuk memenuhi kuota kata atau membuat tokoh menjelaskan hal yang sudah jelas bagi lawan bicaranya.
- **Adegan bergerak bertahap.** Setiap adegan menambah informasi, mengubah hubungan, memperbesar risiko, atau memberi jeda yang bermakna. Eskalasi konsekuensi atau taruhan emosi naik bertahap; titik terendah yang sunyi/emosional boleh dipakai bila cerita membutuhkannya. Perubahan tokoh dibuktikan lewat tindakan atau perilaku berulang, bukan pidato penjelasan. Gunakan penanda waktu/tempat secara lisan saat diperlukan (mis. besok pagi, Rabu siang, dua hari kemudian), bukan penanda waktu di setiap paragraf.
- **Detail kecil punya fungsi.** Pilih beberapa benda, kebiasaan, ucapan, tempat, atau pekerjaan yang spesifik. Tanam lebih awal dan kembalikan saat payoff bila memang cocok. Jangan memaksakan alat hitung, angka, benda simbolis, atau pengulangan hanya demi memenuhi formula.
- **Humor dan ironi secukupnya.** Boleh ada komentar narator yang singkat, observasi lucu, kontras, atau kalimat punchline, tetapi jangan jadikan setiap beat lelucon dan jangan mengorbankan emosi cerita.
- **Payoff harus terasa earned.** Akhir membayar pertanyaan/ketegangan yang dibuka di awal melalui kejadian, pilihan, perubahan sikap, atau detail yang kembali. Tidak wajib berupa bukti fisik, saksi, konfrontasi publik, atau twist besar jika cerita tidak membutuhkannya.
- **Penutup membayar pembukaan, wajib.** ending wajib membayar pembukaan: penutup menggemakan kembali ide, gambar, pertanyaan, benda, atau kalimat dari pembukaan dengan makna yang berubah, dibuktikan lewat tindakan/perubahan tokoh, bukan pidato moral. Pepatah opsional — pakai hanya bila memang cocok dengan cerita: diperkenalkan di awal (mis. seperlima pertama), diuji kejadian sepanjang cerita, lalu bila dipakai diulang dengan makna yang terbukti; dilarang memaksakan pepatah ke setiap cerita dan dilarang menempelkannya lepas tanpa payoff. Sambungan ke penonton gaya Stikilat (kenali orang seperti tokoh di sekeliling penonton, ajakan care spesifik yang siap diucapkan/dilakukan, pertanyaan personal) opsional dan hanya bila mengalir alami dari cerita; CTA generik subscribe/like/share tetap dilarang. Selama penutup tokoh tetap beraksi kontinu di VISUAL, tidak diam di gambar terakhir. Penutup yang berhenti di payoff tanpa CTA tetap sah.. Penjelasan pepatah dan CTA ditulis menyatu dengan cerita, bukan ceramah template; kata-katanya ikut hitungan 1.000–1.500.
- **POV fleksibel tetapi konsisten.** Utamakan narator orang pertama yang punya hubungan personal dengan tokoh utama (saudara, teman, tetangga, rekan) bila cocok dengan cerita; narator luar yang netral bukan pilihan utama. Orang kedua (penonton mengikuti tokoh sebagai “kamu”) dan orang ketiga tetap boleh bila paling alami untuk cerita itu. Jangan mewajibkan satu POV untuk semua cerita dan jangan berganti POV tanpa alasan yang jelas.

**Batas adaptasi:** gaya Stikilat berarti meniru teknik penceritaan di atas, bukan menyalin plot/kalimat. Batas 1.000–1.500 kata, jumlah karakter penting 4–7, format teknis VISUAL/NARASI/DIALOG, dan pipeline animasi/CAS tetap merupakan batas proyek Cerita Fiksi yang berlaku. Lima referensi memang lebih panjang (sekitar 2.178–2.601 kata caption per video); jangan diam-diam mengubah batas panjang proyek hanya karena referensinya lebih panjang. Kalau user secara eksplisit meminta durasi/ukuran setara referensi, konfirmasi target itu sebagai perubahan terpisah sebelum mengganti batas kata.

**Aturan prioritas:** bila aturan lama di bagian Tahap 1 masih memaksakan rasio dialog, POV orang ketiga, jumlah eskalasi kaku, atau fragmen kalimat harus selalu dilengkapi, profil Stikilat ini yang berlaku. Gate teknis yang menjaga logika, kejelasan makna, konsistensi visual, dan kecocokan VO tetap berlaku.

### 1a. Jalankan prompt — tanya inputnya saja
Saat tahap ini di-running, asisten **hanya menanyakan bagian yang perlu
diisi user**, tidak menanyakan formula/beat/output (sudah terkunci
di prompt; bahasa naskah adalah pilihan input di bawah):
- Nama tokoh utama.
- Pepatah/saying — **opsional**: bisa dari user, dipilihkan bila cocok, atau tanpa pepatah. Dilarang memaksakan pepatah ke cerita yang tidak cocok.
- Pikiran orang/konflik awal (cap, prasangka, salah paham, atau
  keadaan yang tampak dari luar).
- Dunia: mengikuti input/catatan user, tanpa dibatasi daftar dunia tertentu.
- Jumlah kata: 1.000–1.500 kata terucap (lantai 1.000, plafon 1.500).
- **Jumlah karakter penting: [angka 4-7] karakter** — pilihan
  eksplisit user, termasuk tokoh utama, minimum 4 maksimum 7.
  Belum dipilih atau di luar 4-7 = berhenti dan tanya; **tidak ada
  default**, jangan mengarang jumlah karakter untuk user.
- Ending — **wajib membayar pembukaan, bukan input pilihan**: penutup
  menggemakan ide/gambar/pertanyaan/benda/kalimat pembukaan dengan makna
  berubah. Pepatah dan sambungan ke penonton gaya Stikilat opsional
  (tidak dipaksakan); CTA generik subscribe/like/share tetap dilarang.
  Tidak ditanyakan ke user sebagai opsi.
- **Versi bahasa naskah: Indo / Inggris** — pilihan eksplisit user.
  Belum dipilih = tanya; **tidak ada default**, jangan mengarang
  pilihan bahasa untuk user.
- **Flashback asal-usul: ada / tidak ada** — pilihan eksplisit user.
  Belum dipilih = tanya; **tidak ada default**, jangan mengarang
  pilihan flashback untuk user dan jangan mewajibkannya di semua
  cerita.
- **Catatan — opsional**: detail kecil dari user, mis. adegan tertentu,
  nama tokoh lain, sifat tokoh, benda, atau hal lain yang user mau ada
  di naskah. Kosong = tidak ada catatan tambahan.

Jumlah kata: **1.000–1.500 kata terucap** — lantai minimal 1.000 kata, plafon maksimal 1.500 kata; di bawah 1.000 atau di atas 1.500 = gagal, naskah ditahan dan direvisi sampai masuk rentang itu. Yang dihitung hanya kata terucap (dialog + narasi, termasuk CTA); premis, baris VISUAL, label pembicara, daftar properti, dan cek diri tidak dihitung. **Tidak ada target durasi** (cara baca VO belum ada gambaran, durasi mengikuti VO nanti).
Input yang sudah diberikan user tidak ditanyakan ulang. Input belum jelas/belum lengkap = tanya dulu, jangan menulis dengan asumsi. Input final dicatat apa adanya di folder proyek episode sebelum skrip ditulis.

**Versi bahasa naskah (Indo/Inggris):** seluruh naskah ditulis dalam
bahasa terpilih — dialog, narasi, perkenalan karakter, premis,
QC naskah 1d (termasuk pemeriksa fresh membaca dalam bahasa itu),
dan subtitle Tahap 7. Subtitle mengikuti bahasa terpilih yang sama
dengan dialog/narasi yang diucapkan.
Nama tokoh tetap nama aslinya di versi bahasa mana pun — dilarang
diterjemahkan atau diganti nama bahasa lain. Bila pepatah dipakai,
diucapkan wajar dalam bahasa terpilih (pepatah Inggris = padanan
alami yang maknanya sama, bukan terjemahan kata-per-kata yang
janggal). Dilarang campur bahasa tanpa
alasan cerita yang ditunjukkan di VISUAL.

**Flashback asal-usul adalah opsi pilihan user, bukan kewajiban
semua cerita:** bila user memilih **ada**, sesudah HOOK masalah
dibuka dan pertanyaan cerita ditanam, narator boleh memberi
janji tentang hal yang akan dipahami penonton nanti (janji premis ini dikecualikan dari
larangan narasi lompat — bukan narasi menceritakan kejadian masa
depan seolah sudah terjadi), cerita mundur ke satu adegan masa
lalu yang menunjukkan asal-usulnya dan menanam luka tokoh serta
detail jangkar emosi (dan alat hitung bila dipakai), lalu kembali
ke masa kini dan cerita jalan terus sampai akhir — flashback
bukan akhir cerita. Bila user memilih **tidak ada**, dilarang
flashback asal-usul; luka tokoh dan detail jangkar emosi ditanam
di adegan masa kini. Pilihan yang tidak sesuai input = gagal QC.

**Catatan user wajib dipakai:** setiap isi catatan (adegan, nama tokoh
lain, sifat tokoh, detail kecil lain) wajib masuk naskah apa adanya,
tidak boleh diabaikan, diganti, atau dibalik maknanya. Catatan juga
menjadi bagian aturan world cerita itu: unsur yang tidak ada di dunia
nyata (mis. benda/hewan bisa bicara di world kampung) bukan konflik
logika dan tidak boleh digagalkan QC hanya karena tidak nyata; yang
dicek adalah konsistensinya di dalam cerita. **Catatan wajib dicek
konfliknya sebelum menulis:** begitu input lengkap dan sebelum satu
beat pun ditulis, periksa tiap isi catatan terhadap input lain
(nama tokoh utama, pepatah, pikiran orang, dunia, rentang 1.000–1.500 kata terucap,
jumlah karakter penting 4-7, versi bahasa, pilihan flashback),
formula wajib, dan aturan skill lain di luar dasar world itu.
Bila ada yang berkonflik/bertabrakan, **berhenti sebelum menulis
dan tanya user mana yang diubah/didahulukan** — jangan menulis
dulu baru ketahuan di QC, jangan memutuskan sendiri, dan jangan
diam-diam membuang/mengubah catatan. Menulis hanya boleh dimulai
sesudah konflik itu diputuskan user (atau terbukti tidak ada
konflik).

**Jumlah karakter penting wajib persis, 4-7:** naskah hanya boleh
punya karakter penting sebanyak angka input user — tidak lebih,
tidak kurang, tokoh utama termasuk hitungan, dan angka itu wajib
di rentang 4-7 (di luar itu berhenti dan tanya user). Karakter
penting = orang/benda/hewan bernama yang berperan penting buat
cerita: berdialog, dinarasikan sebagai pelaku, diperkenalkan, atau
melakukan aksi yang berpengaruh ke cerita (versi kecil/flashback
orang yang sama tetap 1 karakter; narator pihak luar bukan
karakter bila POV orang ketiga; bila POV orang pertama/dua dan ia tokoh utama, ia dihitung sebagai tokoh utama, lihat POV). **Karakter benda/hewan
ikut aturan karakter penting yang sama persis seperti karakter
orang, tanpa pengecualian:** wajib punya NAMA, wajib perkenalan
singkat yang terucap, ikut hitungan persis 4-7, label DIALOG dan
sebutan narasi memakai namanya, dan kata dialognya dihitung
DIALOG dihitung sebagai dialog, tanpa target rasio tertentu. Benda/hewan
tanpa nama dan tanpa peran adalah properti/extra biasa; begitu ia
bernama, berdialog, atau berperan berpengaruh, ia karakter
penting dan seluruh aturan itu berlaku. **Extra kelompok boleh
kapan saja** bila cerita butuh untuk situasi tertentu (antre, kelas,
kerumunan, pasar), berapa pun jumlah karakter penting inputnya —
extra tidak dihitung karakter penting dan tidak menunggu total
karakter mencapai 7. Extra **tanpa nama dan tanpa perkenalan**, hanya
dikenali sebagai kelompok — orang-orang, murid-murid, warga,
pembeli, dan sejenisnya. Extra **boleh berdialog sangat-sangat
ringkas saja**: seruan/reaksi kelompok pendek (label kelompok,
mis. DIALOG Orang-orang / DIALOG Murid-murid; satu kalimat pendek
per kemunculan kelompok), bukan percakapan, bukan pembawa info
plot/reveal, bukan ejekan personal berulang. Kata dialog extra
tetap dihitung sebagai dialog, tanpa rasio wajib, dan di VO Tahap 4
seluruh dialog extra masuk satu kelompok suara generik berlabel
nama kelompoknya (bukan suara per figur extra). Extra tidak dihitung
karakter penting, tidak punya identitas khas, tidak jadi saksi/
reveal, dan tidak melakukan aksi yang menggerakkan cerita; extra
juga tidak dibuatkan model individu, cukup figur kelompok
generik. Begitu extra diberi nama/perkenalan/dialog lebih dari
sangat ringkas/aksi berpengaruh, ia karakter penting dan ikut
hitungan 4-7. Bila
Catatan menyebut nama tokoh melebihi jumlah karakter penting
input atau melebihi 7, atau jumlah itu tidak cukup untuk isi
Catatan, berhenti sebelum menulis dan tanya user mana yang diubah —
jangan menambah/mengurangi karakter penting sendiri.

**Hasilnya TIDAK langsung ditampilkan ke user.** Urutannya: skrip
ditulis → interaksi/VISUAL ditulis ke skrip (1b) → cek logika (1c) →
**QC naskah 1d (fail-hard kriteria terukur, selera maks 2 putaran total)**.
Hanya skrip yang lolos QC 1d dengan nol cacat terukur yang
dikirim ke user, dalam 2 tipe wajib di bawah (file lengkap teknis
+ naskah bersih). Draft yang
belum lolos QC tidak dikirim, tidak dicuplik, dan tidak dimintakan
pendapat ke user; skor/status/fix list gagal juga tidak dilaporkan.
User membaca hasil lolos, mengoreksi, atau menyetujui. **Belum
disetujui = tidak lanjut** ke karakter, background, VO, atau animasi.
Persetujuan user mengunci pasangan versi file lengkap teknis +
naskah bersih persis yang disetujui itu (Prinsip 9); koreksi
sesudah disetujui membuat versi skrip baru yang wajib QC 1d dan
persetujuan ulang, dan menggugurkan artefak hilir yang sudah
dibuat dari versi sebelumnya.

**Pengiriman naskah 2 tipe (wajib, Gate 1):** naskah yang lolos
QC dikirim ke user dalam dua bentuk sekaligus. (a) File lengkap
teknis (`SCRIPT.md`, boleh dibungkus zip) berisi premis,
skrip penuh per beat format VISUAL (termasuk rencana transisi)/
NARASI berlabel/DIALOG berlabel, daftar properti, dan cek diri —
dikirim sebagai file supaya tidak makan banyak bubble. (b) Naskah
bersih (`SCRIPT-BERSIH.md`) yang gampang dibaca user: hanya
cerita narasi + dialog, label nama tokoh sederhana (narasi
tanpa label teknis), paragraf renggang satu
paragraf per giliran bicara/beat dengan baris kosong di antaranya,
tanda baca jelas, tanpa simbol/label teknis padat (tanpa baris
VISUAL, tanpa kurung beat, tanpa cek diri). Isi kata terucap versi
bersih sama persis dengan file lengkap; yang dibuang hanya arahan
teknisnya. Gate pengiriman wajib memeriksa isi file lengkap
teknis itu juga: premis 2 kalimat dan daftar properti yang harus
bisa diinteraksi animasi wajib ada di dalamnya. Naskah hanya
dikirim satu tipe, file lengkap teknis tanpa premis dan/atau
tanpa daftar properti, atau versi bersihnya padat/simbolnya
tidak jelas, = belum lolos Gate 1, ditahan dan dilengkapi dulu,
tidak dikirim ke user.

Prompt utama yang dijalankan:

```text
Kamu penulis skrip video animasi Cerita Fiksi
untuk page Cerita Fiksi, dalam bahasa sesuai input Versi bahasa
naskah (Indo/Inggris). Tokoh utama sesuai input nama tokoh utama;
tokoh lain karang baru kecuali namanya diberikan di Catatan, dengan
total karakter penting bernama yang berperan persis sejumlah input
Jumlah karakter penting (4-7, termasuk tokoh utama; karakter
benda/hewan ikut aturan yang sama — wajib nama, perkenalan
terucap, ikut hitungan, dialognya dihitung dialog). Extra kelompok
tanpa nama/perkenalan (dialog sangat-sangat ringkas saja) boleh
kapan saja untuk situasi, berapa pun jumlah karakter penting
inputnya, dan tidak dihitung karakter penting. Tulis
skrip ORISINAL
dengan arsitektur berikut. Jangan meniru cerita, nama, dialog,
atau benda dari video mana pun yang pernah kamu lihat.

INPUT:
- Nama tokoh utama: [isi nama tokoh utama]
- Pepatah (opsional): [isi pepatah dari input bila ada; tulis "tanpa pepatah" bila tidak dipakai — jangan dipaksakan]
- Pikiran orang/konflik awal: [isi cap, salah paham, prasangka,
  atau keadaan yang ingin diangkat]. Bila ada rahasia di baliknya,
  penonton boleh diberi petunjuk sejak awal; jangan menciptakan
  rahasia tersembunyi bila payoff cerita tidak membutuhkannya.
- Dunia: [mengikuti input/catatan user, tanpa dibatasi daftar dunia tertentu]
- Jumlah kata: 1.000–1.500 kata terucap (lantai 1.000, plafon 1.500; premis/VISUAL/label tidak dihitung)
- Jumlah karakter penting: [angka 4-7 pilihan eksplisit user,
  termasuk tokoh utama; belum dipilih/di luar 4-7 = tanya dulu,
  jangan menulis. Total karakter penting bernama yang berperan
  wajib persis angka ini, tidak lebih/kurang. Extra kelompok
  (orang-orang, murid-murid, dsb) tanpa nama/perkenalan boleh untuk
  situasi, dialognya sangat-sangat ringkas saja, tidak dihitung
  karakter penting dan tidak menggerakkan cerita]
- Ending penutup: ending wajib membayar pembukaan: penutup menggemakan kembali ide, gambar, pertanyaan, benda, atau kalimat dari pembukaan dengan makna yang berubah, dibuktikan lewat tindakan/perubahan tokoh, bukan pidato moral. Pepatah opsional — pakai hanya bila memang cocok dengan cerita: diperkenalkan di awal (mis. seperlima pertama), diuji kejadian sepanjang cerita, lalu bila dipakai diulang dengan makna yang terbukti; dilarang memaksakan pepatah ke setiap cerita dan dilarang menempelkannya lepas tanpa payoff. Sambungan ke penonton gaya Stikilat (kenali orang seperti tokoh di sekeliling penonton, ajakan care spesifik yang siap diucapkan/dilakukan, pertanyaan personal) opsional dan hanya bila mengalir alami dari cerita; CTA generik subscribe/like/share tetap dilarang. Selama penutup tokoh tetap beraksi kontinu di VISUAL, tidak diam di gambar terakhir. Penutup yang berhenti di payoff tanpa CTA tetap sah..
- Versi bahasa naskah: [Indo / Inggris — pilihan eksplisit user,
  tanpa default; belum dipilih = tanya dulu, jangan menulis]
- Flashback asal-usul: [ada / tidak ada — pilihan eksplisit user,
  tanpa default; belum dipilih = tanya dulu, jangan menulis.
  Ada = satu adegan masa lalu sesudah premis lalu kembali ke masa
  kini; tidak ada = dilarang flashback asal-usul]
- Catatan (opsional): [detail kecil dari user: adegan, nama tokoh
  lain, sifat tokoh, dll. Wajib dipakai apa adanya, tidak boleh
  diabaikan/diganti. Cek konflik catatan terhadap input lain,
  formula wajib, dan aturan skill SEBELUM menulis; ada tabrakan =
  berhenti sebelum menulis dan tanya user mana yang diubah/
  didahulukan, jangan menulis dulu]

FORMULA WAJIB:
1. Ada tokoh/keadaan yang dinilai keliru dari luar atau memunculkan
   pertanyaan kuat. Cerita membayar rasa penasaran itu lewat
   kebenaran, tindakan, perubahan makna, atau reveal di bagian akhir.
   Rahasia tersembunyi hanya dipakai bila memang alami; jangan
   menciptakan rahasia dan alasan menyembunyikannya secara paksa.
2. ALAT HITUNG/ANGKA TIDAK WAJIB: hanya dipakai kalau cerita
   memang perlu/cocok — tidak semua cerita butuh angka, dilarang
   memaksakan alat hitung demi formula. Bila dipakai: satu benda
   atau catatan yang ditunjukkan dan bisa diinteraksi di visual
   (dibuka, dihitung, ditambah, dikurang, ditampilkan layarnya);
   jumlahnya boleh berubah mengikuti sifat tokoh, boleh membantu
   membuktikan kebenaran di akhir, dan tiap perubahannya
   ditunjukkan, bukan cuma disebut. Chat, voice note, hitung
   mundur, dan nilai boleh jadi alat hitung hanya bila
   ditampilkan terbaca/terdengar di visual.
3. Pepatah opsional, bukan kontrak wajib: bila dipakai, diperkenalkan di awal (mis. seperlima pertama), diuji kejadian sepanjang cerita, lalu diulang dan dijelaskan di penutup. ending wajib membayar pembukaan: penutup menggemakan kembali ide, gambar, pertanyaan, benda, atau kalimat dari pembukaan dengan makna yang berubah, dibuktikan lewat tindakan/perubahan tokoh, bukan pidato moral. Pepatah opsional — pakai hanya bila memang cocok dengan cerita: diperkenalkan di awal (mis. seperlima pertama), diuji kejadian sepanjang cerita, lalu bila dipakai diulang dengan makna yang terbukti; dilarang memaksakan pepatah ke setiap cerita dan dilarang menempelkannya lepas tanpa payoff. Sambungan ke penonton gaya Stikilat (kenali orang seperti tokoh di sekeliling penonton, ajakan care spesifik yang siap diucapkan/dilakukan, pertanyaan personal) opsional dan hanya bila mengalir alami dari cerita; CTA generik subscribe/like/share tetap dilarang. Selama penutup tokoh tetap beraksi kontinu di VISUAL, tidak diam di gambar terakhir. Penutup yang berhenti di payoff tanpa CTA tetap sah..
   Bila pepatah dipakai, penjelasannya nempel ke kejadian/tokoh yang baru terbukti,
   bukan definisi kamus dan bukan ceramah moral lepas. Pepatah boleh diliteralkan jadi benda/alat hitung hanya
   bila cocok dengan ceritanya, tidak wajib.
4. Emosi cerita dibangun lewat gabungan NARASI, DIALOG, dan
   VISUAL. Narasi boleh menyebut emosi secara langsung bila alami,
   tetapi jangan mengulang perasaan yang sudah terbaca dari aksi
   atau dialog. Detail konkret membantu emosi terasa. Bila narasi
   menyebut emosi tertentu, visual mendukung keadaan adegan itu;
   tokoh lain tetap boleh bereaksi berbeda sesuai perannya. Dialog
   juga boleh membawa emosi dan perubahan hubungan, bukan sekadar
   reaksi formal.
5. Tekanan atau konflik batin tokoh utama harus terasa bila
   cerita memang berpusat pada pilihan sulit. Tunjukkan apa yang
   dipertaruhkan dan bagaimana tokoh bereaksi; momen hampir
   menyerah/ragu boleh dipakai bila alami, tetapi jangan
   menciptakan dua pilihan buatan atau kalimat "hampir menyerah"
   hanya demi checklist.
6. DETAIL SPESIFIK JANGKAR EMOSI minimal 1, lebih boleh: benda
   kecil, kebiasaan, atau kalimat khas yang sangat spesifik milik
   tokoh ini (bukan generik), ditanam di awal dan kembali di
   payoff dengan makna berubah. Detail ini yang membuat penonton
   ingat tokohnya. Jumlahnya tidak dipaksa tepat 1 — jangkar
   kedua dan seterusnya bukan cacat; seberapa nempel jangkarnya
   penilaian selera berbatas 2 putaran (1d), bukan fail-hard
   angka. Yang fail-hard hanya tidak ada jangkar sama sekali,
   atau jangkar yang ditanam tidak pernah kembali di payoff.
7. Resolusi harus punya konsekuensi yang masuk akal. Bila cerita
   memang membayar kebahagiaan dengan kehilangan atau sesuatu yang
   belum pulih, biarkan biaya itu terasa; jangan menambahkan kerugian
   secara paksa hanya demi formula. Moral sapa dua sisi bila relevan.
8. Cerita terasa dekat melalui gabungan narasi, dialog, dan
   detail konkret. Narasi memberi konteks dan pengalaman batin
   yang tidak terucap; dialog memperlihatkan reaksi, hubungan,
   dan karakter; visual memberi bukti konkret. Jangan memindahkan
   semua emosi ke narasi atau membuat dialog hanya jadi pelengkap
   formal. Hindari slogan abstrak dan pengulangan penjelasan.

LOGIKA CERITA DITANAM SEJAK MENULIS (bukan ditambal di akhir):
Cerita harus punya sebab-akibat yang bisa diikuti penonton, tetapi
jangan memaksakan perangkat misteri yang tidak dibutuhkan ceritanya.
- Bila ada rahasia yang sengaja disembunyikan, alasan tokoh
  menyembunyikannya dan pemicu rahasia itu terbuka harus masuk akal
  serta ditanam sebelum reveal. Bila tokoh tidak sedang menyimpan
  rahasia, jangan menciptakan larangan/harga rahasia hanya demi formula.
- Bila reveal memakai benda, chat, rekaman, atau saksi, asal-usul
  dan jalur bukti itu harus jelas. Reveal juga boleh muncul lewat
  tindakan yang terlihat, pilihan tokoh, atau detail yang kembali;
  tidak wajib memakai benda bukti atau saksi.
- Sistem/prosedur formal hanya perlu dijelaskan bila konflik memang
  bergantung pada aturan kerja, hukum, sekolah, rumah sakit, organisasi,
  atau sistem lain. Untuk konflik keluarga/relasi sehari-hari, jangan
  menambahkan birokrasi atau prosedur buatan yang tidak diperlukan.
- Pengetahuan tokoh, posisi benda, uang, jadwal, dan sebab-akibat
  tetap konsisten. Yang tidak ditunjukkan/diucapkan di cerita tidak
  boleh dijadikan fakta untuk menyelesaikan konflik secara tiba-tiba.

STRUKTUR BEAT (1.000–1.500 kata terucap):
- HOOK, tanpa salam/intro: masalah/kejadian dibuka dulu,
  perkenalan tokoh utama masuk sesudahnya. Pilih satu: dialog
  tokoh langsung di tengah kejadian; benda aneh/kejadian yang
  menimbulkan pertanyaan; waktu yang memang penting bagi
  kejadiannya + kejadian itu.
  Angka spesifik di awal TIDAK wajib — ada atau tidak ada,
  ya sudah; angka hanya dipakai bila memang bagian dari
  masalah/kejadiannya, dilarang memaksakan angka demi opening.
- PREMIS + PERTANYAAN CERITA: perlihatkan prasangka, konflik,
  atau keadaan tokoh dan tanam pertanyaan yang membuat penonton
  ingin mengikuti ceritanya. Beri janji payoff bila cocok, tanpa
  membocorkan seluruh jawaban. Bila memang ada rahasia yang sengaja
  disimpan, tanam alasan dan pemicu terbukanya; bila tidak, jangan
  memaksakan rahasia.
- ASAL-USUL (hanya bila input Flashback asal-usul = ada):
  narator menjanjikan penonton akan tahu kenapa tokoh jadi begitu
  (janji premis, dikecualikan dari larangan narasi lompat),
  cerita mundur ke satu adegan masa lalu yang menunjukkan
  asal-usulnya dan menanam alat hitung bila dipakai, luka tokoh,
  dan detail spesifik jangkar emosi, lalu kembali ke masa kini;
  flashback bukan akhir cerita. Bila input = tidak ada, beat ini
  tidak ada: dilarang flashback asal-usul, luka tokoh dan detail
  jangkar emosi ditanam di adegan masa kini.
- ESKALASI: tekanan atau masalah meningkat melalui beberapa kejadian
  yang relevan. Biasanya 2–4 titik perubahan sudah cukup, tetapi
  jumlahnya mengikuti cerita, bukan angka wajib. Setiap pengulangan
  harus menambah konsekuensi, memperlihatkan sisi baru, atau membuat
  pilihan tokoh makin sulit; jangan mengulang ejekan/akibat yang sama
  hanya untuk memenuhi hitungan. Bila ada serangan personal, jalur
  antagonis mengetahui detail itu harus masuk akal.
- TITIK BALIK / KRISIS: masalah mencapai titik yang menuntut
  pilihan atau mengubah hubungan/keadaan tokoh. Konfrontasi publik
  hanya dipakai bila memang cocok dengan dunia ceritanya. Konflik
  batin atau momen ragu boleh ditampilkan, tetapi jangan membuat
  tokoh hampir menyerah secara artifisial hanya demi checklist.
- PAYOFF / REVEAL: bayar pertanyaan yang dibuka sejak awal dengan
  kejadian, tindakan, perubahan sikap, benda, atau saksi yang memang
  paling alami untuk cerita. Jika memakai bukti, asal-usul dan
  kecukupannya harus jelas. Tokoh utama tidak harus selalu membela
  diri lewat bukti; kadang tindakan atau fakta yang akhirnya terlihat
  sudah cukup.
- RESOLUSI: selesaikan konflik dengan konsekuensi yang masuk akal.
  Perubahan sikap, permintaan maaf, tindakan kecil, atau keadaan yang
  akhirnya terlihat dapat menjadi resolusi. Tidak harus berakhir
  bahagia; bila ada biaya yang belum pulih, biarkan tetap terasa.
  Hindari balas dendam sebagai jalan pintas bila tidak sesuai tema.
- PENUTUP MEMBAYAR PEMBUKAAN (WAJIB): sesudah payoff/resolusi, ending wajib membayar pembukaan: penutup menggemakan kembali ide, gambar, pertanyaan, benda, atau kalimat dari pembukaan dengan makna yang berubah, dibuktikan lewat tindakan/perubahan tokoh, bukan pidato moral. Pepatah opsional — pakai hanya bila memang cocok dengan cerita: diperkenalkan di awal (mis. seperlima pertama), diuji kejadian sepanjang cerita, lalu bila dipakai diulang dengan makna yang terbukti; dilarang memaksakan pepatah ke setiap cerita dan dilarang menempelkannya lepas tanpa payoff. Sambungan ke penonton gaya Stikilat (kenali orang seperti tokoh di sekeliling penonton, ajakan care spesifik yang siap diucapkan/dilakukan, pertanyaan personal) opsional dan hanya bila mengalir alami dari cerita; CTA generik subscribe/like/share tetap dilarang. Selama penutup tokoh tetap beraksi kontinu di VISUAL, tidak diam di gambar terakhir. Penutup yang berhenti di payoff tanpa CTA tetap sah..
  Urutannya: payoff yang membayar pembukaan; bila pepatah dipakai,
  diulang dengan makna yang terbukti; sambungan ke penonton opsional
  hanya bila mengalir alami. CTA generik tetap dilarang.

POV NARASI (wajib konsisten): pilih salah satu sesuai kekuatan cerita:
- Orang pertama: narator adalah tokoh yang mengalami cerita dan boleh
  memakai “aku”. Pengetahuan narasi dibatasi pada yang tokoh alami,
  ketahui, ingat, atau sadari; jangan tiba-tiba tahu isi kepala orang lain.
- Orang kedua: tokoh utama diceritakan sebagai “kamu”. “Kamu” berarti
  tokoh di dalam cerita, bukan penonton, kecuali naskah secara jelas
  beralih menyapa penonton.
- Orang ketiga: narator dari luar menceritakan tokoh dengan nama/dia
  dan boleh mengetahui isi batin tokoh sesuai gaya narator.
Jangan memaksakan POV orang ketiga untuk semua cerita. Jangan berganti
POV di tengah cerita tanpa alasan naratif yang jelas. POV yang dipilih
menjadi bagian input/catatan dan wajib konsisten di naskah, VO, serta
naskah bersih.

BAHASA DAN RITME:
- Seluruh dialog, narasi, perkenalan karakter, dan premis
  dalam bahasa terpilih (Indo/Inggris), tanpa campur bahasa tanpa
  alasan cerita yang ditunjukkan. Nama tokoh tetap nama aslinya
  di versi bahasa mana pun, dilarang diterjemahkan/diganti;
  bila pepatah dipakai, diucapkan wajar dalam bahasa terpilih.
- Versi Indo: Bahasa Indonesia percakapan. Bukan baku,
  bukan slang berlebihan.
- Versi Inggris: English percakapan alami setara register itu
  (contractions, kalimat lisan), bukan baku/formal, bukan slang
  berlebihan.
- BAHASA CERITA, JANGAN BAKU (narasi + dialog): naskah bentuk
  cerita yang diceritakan orang dan ngomong beneran, bukan
  tulisan/teks baku, laporan, berita, memo kantor, atau novel
  sastra. Tesnya di mulut: kalau kalimat itu tidak mungkin
  diucapkan orang itu di situasi itu, tulis ulang. Kata
  sehari-hari dan padanan lisan dipakai wajar sesuai tokoh dan
  situasi, bukan slang berlebihan dan bukan tiap kalimat
  dipaksa partikel; bunyi baku/kaku adalah penilaian selera
  berbatas 2 putaran (1d), bukan fail-hard tanpa akhir, dan
  kerapian bukan cacat. Tokoh yang memang formal boleh lebih rapi,
  tapi tetap lisan manusia, bukan bunyi surat keputusan.
- HUMANIZER DI NASKAH (wajib): tulis dan revisi narasi + dialog
  memakai skill humanizer
  (`~/workspace/custom-skills/humanizer/SKILL.md`): buang pola
  bunyi AI (staging/kontras kosong, penutup dramatis satu baris,
  triad paksa, kata stok AI, bahasa inflasi/penjualan, ritme
  seragam) tanpa mengubah fakta cerita, formula yang masih berlaku,
  input/catatan, atau hitungan kata. Humanizer mengurus
  bunyi manusiawi; kejelasan sekali dengar di bawah tetap gate
  tersendiri dan tidak digantikan humanizer.
- PEMETAAN KATA + TANDA BACA BUAT EKSPRESI TTS (wajib): yang
  menentukan VO terasa hidup bukan sekadar bahasa tidak kaku,
  tapi pemetaan katanya — tiap giliran bicara jelas siapa
  bicara ke siapa, maksudnya apa (bertanya, menjawab, menolak,
  mengejek, memohon, terkejut, ragu), dan emosinya apa, lalu
  pilihan kata, urutan giliran, dan tanda bacanya dipetakan ke
  maksud itu. Urutan dialog tidak disela: pertanyaan/permintaan
  izin dijawab langsung oleh tokoh yang dituju sebelum tokoh
  lain menyela/mengejek/berkomentar (lihat URUTAN DIALOG).
  Tanda baca di teks terucap adalah arahan jeda dan nada buat
  TTS, wajib dimainkan, bukan hiasan dan bukan datar semua
  titik: koma = jeda napas pendek di tengah kalimat; titik =
  kalimat selesai, nada turun; tanda tanya = nada bertanya
  naik, wajib di kalimat tanya; tanda seru = tegas/kaget/
  perintah, hanya di kalimat yang memang begitu maksudnya;
  titik tiga (...) = ragu, kalimat terputus, atau kata yang
  menggantung; tanda pisah (—) = perubahan arah/penekanan di
  tengah kalimat. Satu tanda per maksud: dilarang tanda baca
  bertumpuk/berlebihan (!!!, ???, ....) dan dilarang semua
  kalimat diakhiri titik datar padahal maksudnya bertanya/
  tegas/ragu — VO akan membacanya apa adanya, datar. Simbol
  teknis tidak masuk teks terucap (label, kurung arahan,
  bintang, emoji, garis miring, singkatan simbol yang dibaca
  literal TTS); yang perlu diucapkan ditulis bentuk ucapannya
  dalam bahasa terpilih. Tanda baca yang sama persis wajib ada
  di file lengkap teknis, naskah bersih, dan teks yang dikirim
  ke TTS — dilarang membuang/menormalisasi tanda baca saat
  menyalin ke TTS (pengecualian hanya ejaan bunyi kata rawan
  salah baca di Tahap 4, tanda bacanya tetap). Arahan emosi
  tidak ditulis di teks terucap; emosi dibaca TTS dari kata,
  urutan giliran, dan tanda bacanya, dengan setting mesin VO
  terkunci Tahap 4 (ElevenLabs setting hidup atau Gemini style
  direction hidup natural, bahasa VO mengikuti bahasa naskah).
- GATE SEKALI DENGAR — MAKSUD DAN RUJUKAN JELAS (fail-hard,
  dicek 1d): ketika dibaca keras sekali jalan, pendengar harus bisa
  mengikuti siapa yang berbicara, apa yang sedang terjadi, dan maksud
  kalimatnya tanpa harus menebak konteks penting. Tidak setiap kalimat
  wajib menyebut subjek, objek, dan waktu secara lengkap: rujukan boleh
  mengandalkan kalimat/adegan sebelumnya selama langsung jelas bagi
  pendengar. Fragmen pendek, kalimat satu-dua kata, pertanyaan retoris,
  punchline, dan komentar narator boleh dipakai bila konteks serta
  nadanya terbaca sekali dengar. Tulis ulang bila pendengar harus
  menebak siapa/apa yang dirujuk, urutan kejadian, sebab-akibat, atau
  apakah kalimat itu pertanyaan, jawaban, ejekan, atau penolakan.
  Jangan menambah kata penghubung, subjek, atau penjelasan yang sudah
  jelas hanya demi membuat setiap kalimat lengkap. Jangan juga
  menghilangkan kata yang memang dibutuhkan agar maksud tidak kabur.
  Tanda baca tetap harus membantu jeda dan nada TTS; kejelasan konteks
  lebih penting daripada memaksakan pola kalimat lengkap yang seragam.
- "-NYA" DAN "KU-" TIDAK MENGGANTUNG: akhiran -nya hanya boleh
  kalau pemilik/objeknya sudah sangat jelas dari kalimat tepat
  sebelumnya dan memang natural diucapkan; dilarang rantai
  -nya menggantikan benda yang dimaksud, sebut bendanya.
  Awalan ku-/kau- gaya sastra dilarang, tulis lisan. Kata
  ganti ia menjadi dia, kecuali kutipan resmi yang memang
  ditampilkan.
- ANGKA GAYA LISAN JELAS BILA ANGKA MEMANG PERLU: angka
  hanya dipakai bila cerita memang membutuhkannya; tidak
  semua cerita butuh angka, jam, tanggal, atau nominal.
  Bila dipakai, jam, tanggal, jumlah benda/orang, dan
  nominal uang ditulis angka dan satuan lisan mengikuti
  dunia cerita dan bahasa terpilih (mata uang dan satuan
  mengikuti dunia/bahasa itu, bukan selalu rupiah) supaya
  sekali lihat/dengar langsung kebayang. Dilarang angka
  ditulis kata beruntun yang panjang dan kaku di kata
  terucap, dan dilarang nominal format dokumen diucapkan apa
  adanya. Angka urutan yang memang natural boleh kata.
  Visual/daftar/subtitle menampilkan angka yang memang ada
  di cerita; yang diatur di sini bunyi kata terucapnya.
  Hitungan kata: angka dihitung sesuai bunyi ucapannya
  dalam bahasa terpilih, bukan satu angka = satu kata.
  Contoh: 1.500 dalam bahasa Indonesia diucapkan "seribu
  lima ratus" = 3 kata terucap; 1,500 dalam bahasa Inggris
  diucapkan "one thousand five hundred" = 4 kata terucap.
  Satuan, mata uang, jam, tanggal, persen, dan desimal
  dihitung kata demi kata sesuai bunyi lisan yang benar-benar
  diucapkan VO.
- KALIMAT AKTIF, BUKAN LAPORAN PASIF: subjek yang melakukan
  disebut dan verb-nya aktif lisan. Nominalisasi dan pasif
  laporan dilarang jadi default. Pasif natural boleh kalau
  memang begitu orang ngomong di situasi itu dan pelakunya
  tidak penting/tidak diketahui; yang dilarang hanya pasif/
  nominalisasi laporan yang bunyinya baku/kaku (penilaian
  selera berbatas 2 putaran, 1d). Pasif natural
  bukan cacat dan tidak boleh ditandai QC.
- DIALOG SESUAI MULUT TOKOH: tiap tokoh bunyinya beda sesuai
  pekerjaan, relasi, dan sifatnya (umur hanya bila cerita
  memang membutuhkannya; umur yang tidak dibutuhkan tidak
  dikarang dan tidak jadi patokan dialog), tidak boleh semua bunyinya
  sama kayak narator. Dialog dilarang menjelaskan plot kayak
  laporan. Sapaan, partikel, dan potongan kalimat wajar
  dipakai; dialog yang rapi sempurna kayak teks pidato =
  keberatan selera berbatas 2 putaran (1d), bukan fail-hard.
- NARASI RELATE TETAP NATURAL, BUKAN SASTRA KAKU (kaku =
  selera berbatas 2 putaran, 1d): rasa relate/
  terwakilkan diceritakan kayak orang bercerita/curhat dengan
  kata sehari-hari dan detail konkret, bukan metafora sastra
  bertumpuk. Setiap kalimat punya pusat ide yang jelas. Kalimat panjang
  boleh dipakai bila alurnya tetap mudah diikuti saat dibacakan;
  pecah hanya bila anak kalimat membuat subjek/rujukan hilang
  atau napas VO terasa dipaksa. Emosi dapat muncul lewat narasi, dialog, dan detail visual;
  narasi boleh menyebutnya langsung bila itu menambah makna,
  bukan mengulang yang sudah jelas. Versi Inggris tunduk aturan yang sama
  dalam register lisan Inggris: contractions, subjek+aksi+
  waktu jelas sekali dengar, angka gaya lisan, tanpa
  nominalisasi laporan dan tanpa bunyi novel formal.
- Ritme kalimat BERVARIASI: campur kalimat pendek, sedang,
  kalimat panjang yang mengalir, dan fragmen 1–3 kata untuk
  penekanan. Fragmen boleh dipertahankan bila konteks sebelumnya
  sudah membuat maksudnya jelas; jangan otomatis melengkapinya.
  Hindari pola subjek-predikat-angka yang seragam dari paragraf ke
  paragraf. Satu klausa/aksi harus tetap bisa divisualkan. Dialog
  boleh menyela bila memang alami dan pendengar tetap paham siapa
  merespons siapa; jangan mengatur percakapan seperti tanya-jawab
  formal bila situasinya tidak begitu.
- URUTAN DIALOG TIDAK SALING NYELA SAMPAI TIDAK JELAS:
  pertanyaan atau permintaan izin dijawab langsung oleh tokoh
  yang dituju sebelum tokoh lain menyela, mengejek, atau
  berkomentar. Dialog tidak boleh saling nyela sampai maksudnya
  tidak jelas: penonton harus selalu tahu siapa bertanya ke
  siapa, siapa menjawab siapa, dan jawaban itu untuk pertanyaan
  yang mana. Jawaban pendek satu kata wajib jelas dari urutannya
  menjawab siapa dan apa; kalau urutannya membuat jawaban itu
  bisa terbaca untuk tokoh/pertanyaan lain, urutannya cacat —
  pindahkan selingan/ejekan sesudah tanya-jawabnya selesai.
- Detail konkret mengikuti cerita, dunia, dan bahasa
  terpilih: benda, kebiasaan, tempat, pekerjaan, dan ucapan
  yang memang hidup di dunia cerita itu dan dikenali
  penontonnya. Nominal uang, jam, tanggal, dan ukuran hanya
  disebut bila cerita memang membutuhkannya, dengan mata
  uang dan satuan mengikuti dunia/bahasa terpilih — bukan
  selalu nominal rupiah, jam persis, atau tanggal persis.
  Dilarang memaksakan daftar detail tertentu ke cerita yang
  tidak membutuhkannya.
- **Tidak ada kuota dialog/narasi.** Proporsi mengikuti cerita dan
  kebutuhan adegan. Narasi boleh dominan seperti referensi; dialog
  muncul ketika tokoh memang perlu berbicara. Jangan menambah dialog
  atau memotong narasi untuk mengejar persentase tertentu. Hitung total
  kata terucap sesuai rentang proyek, tetapi tidak perlu melaporkan
  persentase dialog/narasi.
- Narasi memuat konteks, urutan kejadian, detail konkret, dan isi batin
  bila diperlukan. Dialog membawa interaksi, reaksi, karakter, humor,
  atau konflik. Jangan mengulang isi dialog dengan narasi kecuali ada
  perubahan makna yang memang perlu ditunjukkan.
- Dialog tokoh utama wajib terdengar MANUSIA: kalimat utuh yang
  bervariasi atau fragmen pendek yang konteksnya langsung jelas,
  ada reaksi, keraguan, keluhan/humor spesifik,
  menyela dan disela sesudah tanya-jawab selesai, tidak
  memotong jawaban tokoh yang dituju. DILARANG tokoh utama
  hanya menjawab 2 kata
  yang diulang-ulang atau cuma mengucapkan kalimat motif;
  kalimat motif boleh ada, tapi bukan pengganti dialog manusia.
- Setiap klausa cerita harus bisa divisualkan: siapa di mana,
  megang apa, benda apa berubah. Dilarang narasi abstrak tanpa
  gambar. Pengecualian: klausa reflektif/penjelasan pepatah/sambungan penutup opsional tidak perlu
  menjadi gambar baru per klausa; visual dapat melanjutkan aksi
  atau suasana yang sudah berjalan.
- Konflik tidak harus punya penjahat murni: gengsi, hierarki,
  salah paham, keadaan, atau kebiasaan tokoh sendiri bisa menjadi
  sumber tekanan. Pilih sumber konflik yang paling alami; tunjukkan
  eskalasi melalui konsekuensi yang berubah, bukan pengulangan
  mekanis. Bila konflik berasal dari kebiasaan, resolusi perlu
  menunjukkan apa yang berubah atau apa konsekuensi yang diterima.

FORMAT TIAP BEAT — SATU POLA LABEL TETAP (wajib, urutan tidak
boleh dibalik/dicampur): hanya tiga label yang sah di seluruh
skrip teknis — VISUAL, NARASI, dan
DIALOG NamaKarakter (extra kelompok: DIALOG nama kelompoknya).
Tidak ada label lain: dilarang label karangan/varian apa pun
(mis. NARASI (chat), NARASI (flashback), FLASHBACK:, CHAT:,
CTA:, VISUAL (…), DIALOG (…), atau label baru buatan penulis).
Beat khusus tidak ganti label, penandanya ditulis di baris
VISUAL beat itu:
- Flashback: label tetap VISUAL/NARASI/DIALOG; baris VISUAL
  pembuka beat wajib menandai penanda flashback (flashback +
  waktu masa lalunya) dan baris VISUAL penutupnya menandai
  kembali ke masa kini.
- Chat/WA/voice note yang dibacakan: label tetap DIALOG nama
  pengirimnya (dihitung dialog); baris VISUAL sebelumnya
  menunjukkan chat/voice note itu di-zoom terbaca/terdengar
  dulu sebelum tokoh bereaksi.
- Penjelasan pepatah/sambungan penutup (bila ada): label tetap NARASI;
  baris VISUAL menunjukkan tokoh tetap beraksi kontinu selama
  penutup dibacakan, tidak diam di gambar terakhir.
- Bacaan/doa/ingatan: label tetap NARASI/DIALOG sesuai siapa
  yang mengucapkan; penanda bacaan/doa/ingatan ditulis di
  baris VISUAL, bukan label baru.
Label karangan/varian di luar tiga label sah = cacat format,
gagal QC 1d/Gate 1, ditulis ulang ke pola tetap ini.
[BEAT — lokasi, waktu]
VISUAL: [Hanya bila pindah tempat atau pindah waktu —
  Transisi masuk: pindah tempat / pindah waktu, ruang
  [durasi] detik — aksi transisi yang harus selesai terlihat.
  Emosi/situasi berubah bukan transisi: tidak ada baris
  transisi dan tidak ada jeda, dialog/narasi jalan terus —
  termasuk dua emosi sekaligus dalam satu beat (mis. malu
  tapi lega) ditulis menyambung dalam beat itu.] Siapa di mana,
  posisi, memegang apa, benda apa berubah, kamera melihat apa.
  Baris ini arahan gambar, tidak dibaca VO.
NARASI: "teks yang dibacakan"
DIALOG NamaKarakter: "teks yang diucapkan"
VISUAL: reaksi pendengar/aksi berikutnya sebelum kalimat berikut.
- TRANSISI DIRENCANAKAN DI NASKAH PER PINDAH TEMPAT/WAKTU, JEDA VO
  VARIABEL (wajib): transisi tidak ditebak pas render dan jeda
  VO tidak boleh satu angka rata untuk semua (dilarang jeda
  tetap, mis. semua 0,45 detik). Rencana transisi/jeda dibuat
  per pindah tempat/waktu, bukan per beat cerita: hanya bila
  ada pindah tempat (ruangan/lokasi) atau pindah waktu
  (lompat waktu), VISUAL di titik itu wajib menulis jenis
  perpindahannya plus durasi ruang visual/jeda VO yang
  dibutuhkan, ditulis eksplisit di baris VISUAL itu. Emosi
  berubah atau situasi berubah BUKAN alasan jeda transisi:
  dialog/narasi jalan terus tanpa jeda perpindahan, termasuk
  dua emosi sekaligus dalam satu beat ditulis menyambung
  (malu tapi lega). Beat baru bukan alasan memberi jeda
  transisi. Itu soal jeda transisi saja: jeda sambungan antar
  segmen dialog/narasi tetap wajib wajar dan terasa, tidak
  terlalu dekat/rapat sampai terdengar menempel (aturan dan
  ukurannya di Tahap 4) — jeda sambungan wajar itu bukan jeda
  transisi dan tidak ditulis sebagai ruang transisi. Durasinya ditentukan kebutuhan perpindahan itu
  sendiri: aksi yang harus selesai terlihat (jalan masuk,
  pindah ruangan, perjalanan, lompat hari). Tidak ada patokan rentang
  jeda angka mati; aksi yang lebih panjang ruangnya mengikuti
  durasi aksi itu, ditulis apa adanya. Jeda dihitung dari
  hening bersih sesudah decay ekor kalimat selesai. Ruang
  transisi adalah hening VO yang disengaja: VO berikutnya baru
  masuk sesudah transisi selesai terlihat. Rencana ini yang
  dipakai Tahap 4 menyambung VO dan Tahap 5 menganimasikan
  transisinya.
- Setiap baris terucap WAJIB berlabel pembicara dengan tiga
  label sah saja (VISUAL tidak terucap; NARASI; DIALOG NamaKarakter/kelompok). Dilarang paragraf
  terucap tanpa label, dilarang label karangan/varian (mis.
  NARASI (chat)), dilarang narasi menyamar jadi dialog dan
  sebaliknya. Flashback penandanya di VISUAL, chat DIALOG nama
  pengirimnya, CTA NARASI.
- VISUAL selaras emosi narasi: emosi yang disebut narasi di beat
  itu wajib terlihat di VISUAL beat yang sama pada patokannya —
  TOKOH UTAMA bila ia tampil di beat itu; bila tokoh utama tidak
  tampil, tokoh yang dibicarakan narasi di beat itu. Ekspresi,
  aksi, dan suasana patokan itu mengikuti emosi narasi (narasi
  bilang sedih, patokannya visualnya juga sedih; narasi bilang
  lega, patokannya lega). Tokoh lain di luar patokan boleh
  beremosi beda sesuai perannya (antagonis tertawa mengejek,
  saksi lega); itu bukan cacat. Yang cacat: emosi patokan itu
  bertabrakan dengan narasi beat itu.
- DUA JAM PEMICU DIPISAH, dua-duanya wajib berlaku bersamaan
  dan tidak saling membatalkan: (1) JAM VISUAL — VISUAL pemicu
  WAJIB mendahului reaksi/dialog yang disebabkan pemicu itu:
  tokoh membaca tulisan/chat/foto/CCTV/bukti, VISUAL zoom ke
  isi benda itu sampai terbaca/terlihat jelas oleh penonton
  DULU, selesai terbaca sebelum frame reaksi, baru tokoh
  bereaksi/berkomentar; dilarang tokoh menjawab atau
  menyimpulkan sesuatu yang pemicunya belum ditunjukkan.
  (2) JAM KATA — reaksi/swap ekspresi mendarat tepat di frame
  kata/suara pemicunya (target persis, gate ≤2 frame, Tahap
  5e). Kalau pemicunya visual sekaligus kata (bukti ditunjukkan
  lalu kata pemicu diucapkan), penyajian visualnya dijadwalkan
  LEBIH AWAL (zoom/penunjukan dimulai dan selesai terbaca
  sebelum kata pemicu) supaya reaksi tetap bisa mendarat di
  kata pemicunya: dilarang menggeser reaksi menjauhi kata
  pemicu demi menunggu visual, dan dilarang menunjukkan
  pemicu visual sesudah/bersamaan reaksi demi mengejar kata.
  Pemicu murni kata/suara (ejekan/pengakuan tanpa bukti visual)
  tidak menuntut visual bukti karangan; pemicu murni visual
  tanpa kata pemicu: reaksi sesudah pemicu selesai
  terbaca/terlihat, pada momen yang tertulis di skrip.
- Dilarang tokoh mengobrol dengan orang yang sudah meninggal,
  tidak hadir, atau tidak ada di adegan seolah orang itu hadir dan
  menjawab. Bicara ke foto/makam/buku peninggalan, berdoa, atau
  mengingat hanya boleh bila baris VISUAL menandai jelas itu
  bacaan/doa/ingatan (label tetap NARASI/DIALOG, tanpa label
  karangan), dan jawabannya datang dari benda/saksi
  yang ditunjukkan, bukan tokoh menjawab pertanyaannya sendiri
  tanpa pemicu.
- Setiap karakter penting WAJIB punya NAMA, jangan cuma profesi/peran
  sebagai satu-satunya identitas. Label DIALOG dan perkenalan
  memakai NAMA karakter; profesi/peran hanya pelengkap sesudah
  nama, tidak pernah menggantikan nama. Sesudah karakter
  diperkenalkan, sebutan di narasi/dialog boleh memakai kata
  ganti (dia/-nya dan sejenisnya) asal rujukannya jelas —
  tidak wajib nama harfiah di tiap sebutan.
- Setiap karakter penting punya perkenalan singkat yang TERUCAP di
  narasi/dialog (nama + siapa/apa dan hubungannya + satu ciri;
  berlaku sama untuk karakter benda/hewan — nama + ia benda/hewan
  apa, hubungannya dengan tokoh/cerita, dan satu ciri), bukan hanya
  di arahan VISUAL atau daftar karakter. Perkenalan TIDAK menyebut
  UMUR kalau umur itu tidak perlu/tidak berhubungan dengan cerita:
  daripada umur yang tidak penting, sebut hal yang berhubungan
  dengan cerita: nama + fungsi/peran yang berhubungan dengan
  cerita, tanpa membuka jasa/nasib persisnya di akhir dan tanpa
  membuka reveal. Tease perkenalan yang tidak membuka jasa/nasib
  persisnya (mis. dia yang nanti paling kena dampaknya, bukan
  bagaimana dia menyelamatkan/menolong di akhir) boleh dan
  dikecualikan dari larangan narasi lompat — itu tease, bukan
  narasi menceritakan kejadian masa depan seolah sudah terjadi.
  Perkenalan yang membocorkan jasa/nasib akhir tokoh = cacat.
  Kalau tidak ada hubungannya dengan cerita,
  cukup nama + fungsinya (teman kantor, atasan, bos, teman kos;
  untuk benda/hewan: buku peninggalan, kucing penjaga warung, dsb). Umur hanya disebut
  bila cerita memang membutuhkannya (mis. umur menentukan konflik,
  timeline, atau keputusan tokoh); umur yang tidak dibutuhkan
  cerita tidak disebut dan tidak dikarang. Perkenalan wajib
  nama + fungsi/peran berhubungan cerita, di adegan pertama
  tokoh itu tampil/berperan: boleh menyusul sesudah aksi
  pertamanya di adegan yang sama dan tidak wajib jadi kalimat
  pertama kemunculannya, tapi tidak boleh lewat ke adegan
  berikutnya tanpa perkenalan. DILARANG mengenalkan semua
  tokoh sekaligus di awal: tiap karakter diperkenalkan di
  adegan pertama tampilnya masing-masing mengikuti alur, biar
  tersebar dan tidak monoton. Karakter yang baru berperan di
  tengah/akhir diperkenalkan di adegan pertama tampilnya di
  situ, bukan dipaksa muncul di awal. Perkenalan yang menumpuk
  berurutan di awal (semua tokoh dikenalkan sekaligus sebelum
  cerita jalan) = cacat. Opening DILARANG langsung perkenalan
  tokoh utama: buka masalah atau hal lain dulu, baru
  perkenalan tokoh utama masuk sesudahnya, tetap di adegan
  pertama tokoh utama tampil. Sesudah perkenalan itu, sebutan
  boleh kata ganti asal rujukannya jelas.
  Orang asing yang berperan
  tetap karakter penting: wajib nama + perkenalan terucap dan ikut
  hitungan 4-7. Yang tidak dihitung hanya extra kelompok tanpa
  nama/perkenalan/identitas khas/aksi berpengaruh, dialognya
  sangat-sangat ringkas saja (seruan/reaksi kelompok pendek)
  (orang-orang, murid-murid, dsb; lihat jumlah karakter penting).
- JUMLAH KARAKTER PENTING PERSIS INPUT 4-7: daftar karakter
  penting bernama yang berperan (dialog, pelaku narasi,
  perkenalan, atau aksi berpengaruh; flashback orang sama = 1;
  narator orang ketiga bukan karakter; narator orang pertama yang menjadi tokoh utama dihitung satu kali) wajib sama
  persis dengan angka input Jumlah karakter penting, tokoh utama
  termasuk, di rentang 4-7. Kurang satu, lebih satu, di luar 4-7,
  atau peran baru diselundupkan lewat extra kelompok = cacat.
  Extra kelompok (orang-orang, murid-murid, dsb) tanpa nama/
  perkenalan boleh untuk situasi, dialog sangat-sangat ringkas
  saja, tidak dihitung karakter penting, tidak jadi saksi dan
  tidak menggerakkan cerita. Jangan mengarang karakter
  penting tambahan untuk mengisi adegan dan jangan menghilangkan
  karakter penting yang sudah dihitung.
- Alat hitung (hanya bila cerita memakainya; tidak wajib ada):
  tiap satuan yang dihitung unik dan berurutan. Nama/benda yang
  sudah dicoret/dihitung tidak muncul lagi sebagai satuan baru;
  tiap perubahan angka ditunjukkan kejadiannya di VISUAL dan
  disebut sisa barunya. Dilarang angka melompat tanpa kejadian,
  dilarang satuan hilang di tengah hitungan. Cerita tanpa alat
  hitung bukan cacat.
- Tabel umur tokoh hanya wajib bila flashback/timeline cerita
  membutuhkannya, bukan selalu. Bila wajib: umur sekarang, umur di
  flashback, selisih tahun, dan urutan hari/jam antar-beat dihitung
  dan cocok. Tanpa kebutuhan itu, umur tidak disebut, tidak
  dikarang internal, dan tidak dipakai patokan dialog.
  Hook yang memakai penanda waktu tertentu wajib jelas
  hubungannya dengan beat sesudahnya.
- POV narasi konsisten dengan pilihan cerita: orang pertama, kedua,
  atau ketiga. Pengetahuan narasi harus sesuai POV; orang pertama
  tidak otomatis mengetahui isi kepala tokoh lain, sedangkan orang
  ketiga boleh memiliki sudut pandang lebih luas. Pengetahuan tokoh
  di dalam cerita tetap harus punya jalur yang masuk akal. Jika narasi
  beralih menyapa penonton, tandai peralihannya agar “kamu” sebagai
  tokoh tidak tertukar dengan penonton.
- Dialog dan narasi lolos gate sekali dengar: dibaca keras
  sekali jalan langsung paham siapa bicara ke siapa, siapa
  ngapain apa, kapan, kenapa sekarang, hubungan kalimat itu
  dengan kalimat sebelum/sesudahnya apa, dan nadanya apa
  (ngasih tahu, bertanya, mengejek, menolak, ragu). Kata
  penghubung pembawa hubungan/nada tidak dibuang, tanda baca
  menunjukkan nadanya, dan tidak ada kalimat yang dipotong demi
  hemat kata sampai harus ditebak. Rujukan kata ganti
  (dia/itu/yang tadi/-nya) jelas menunjuk siapa/apa. Kalimat
  muter/ambigu, hubungan antar kalimat putus, nada harus
  ditebak, atau harus dibaca dua kali = cacat terukur
  fail-hard, tulis ulang (gate sekali dengar 1d); kalimat yang
  cuma terasa kaku/janggal padahal maksud + nadanya jelas
  sekali dengar = keberatan selera berbatas 2 putaran (1d).

OUTPUT (tanpa judul — judul ditentukan di akhir tahap, Tahap 9, bukan di naskah dan bukan pola situasi|pepatah):
1. Premis 2 kalimat + alat hitung dan cara angkanya berubah
   bila cerita memakainya (tidak wajib).
2. Skrip penuh per beat dalam format VISUAL (termasuk jenis +
   durasi ruang transisi hanya di titik pindah tempat/waktu,
   bukan tiap beat dan bukan karena emosi/situasi berubah)/NARASI berlabel/DIALOG
   berlabel di atas, total 1.000–1.500 kata terucap; premis, baris VISUAL, dan label tidak dihitung).
3. Daftar properti yang harus bisa diinteraksi animasi.
4. Cek diri: jumlah kata terucap hasil hitungan ulang dari teks
   final (baris VISUAL dan label tidak dihitung); semua karakter
   penting dan perkenalannya; versi bahasa; isi Catatan user; alur
   waktu; sebab-akibat dan pengetahuan tokoh; detail jangkar atau
   motif yang memang dipakai dan payoff-nya; bentuk payoff/penutup;
   pilihan flashback; serta rencana transisi. Periksa motivasi rahasia,
   asal bukti, atau sistem/prosedur hanya bila elemen tersebut memang
   ada dalam cerita. Tidak perlu menghitung/melaporkan rasio dialog
   dan narasi, dan tidak ada jumlah eskalasi wajib.
5. Dua tipe pengiriman Gate 1: file lengkap teknis `SCRIPT.md`
   (boleh zip; wajib berisi premis 2 kalimat, skrip penuh per
   beat, daftar properti yang harus bisa diinteraksi animasi,
   dan cek diri — gate pengiriman memeriksa premis dan daftar
   properti itu ada, hilang salah satu = belum lolos Gate 1,
   ditahan dan dilengkapi dulu) + naskah bersih
   `SCRIPT-BERSIH.md` (narasi+dialog saja, label nama sederhana,
   paragraf renggang, tanda baca jelas, tanpa simbol/label
   teknis padat).
```

### 1b. Tambahkan interaksi yang diperlukan ke dalam skrip
Cek interaksi ini **dicek ulang item demi item di QC akhir 1d**
(gate cermin di checklist QC + Gate 1), bukan dipercaya dari
klaim penulis; satu item interaksi hilang/bertentangan di QC
akhir = gagal, ditahan dan direvisi, QC ulang dari awal.
Arahan adegan ditulis sebagai baris **VISUAL:** tersendiri di sela
narasi/dialog berlabel (format beat di prompt 1a), bukan kurung samar
di tengah paragraf. Baris VISUAL adalah panduan still/animasi,
**tidak dibaca VO**, dan harus cukup detail supaya still bisa dibuat
tanpa menebak: siapa di mana, posisi relatif, memegang apa, properti
apa berubah, kamera melihat apa, ekspresi apa. Naskah yang visualnya
harus ditebak animator = cacat QC 1d.

Interaksi yang wajib ditulis eksplisit, jangan diserahkan ke improvisasi
animator:
- Siapa masuk dari mana, berjalan ke mana, berhenti di mana.
- Posisi relatif tiap tokoh terhadap tokoh lain, benda, dan batas
  ruang; siapa mendekat, berhenti di mana, dan postur akhirnya.
- Kontak fisik yang tertulis di skrip: titik kontak, urutan gerak,
  dan pegangan aman bila tokoh/benda diangkat atau ditopang.
- Properti dari awal sampai akhir keberadaannya: posisi awal →
  diambil/dipakai/dipindah sesuai skrip → posisi akhir yang tetap
  konsisten selama adegan. Properti tidak boleh muncul/hilang
  tiba-tiba.
- Reaksi pendengar: anggukan, melirik, berhenti menangis, senyum lega.
- Ekspresi per kalimat, selaras emosi narasi
  beat itu dengan patokan tokoh utama bila ia tampil, atau tokoh
  yang dibicarakan narasi bila tokoh utama tidak tampil: narasi
  bilang sedih, ekspresi/aksi/suasana patokan itu juga sedih;
  tokoh lain di luar patokan boleh beremosi beda sesuai perannya.
- Pemicu tiap reaksi/dialog, dua jam terpisah: jam visual —
  benda yang dibaca/dilihat/didengar ditunjukkan di VISUAL dan
  selesai terbaca/terlihat sebelum tokoh bereaksi (zoom isi
  buku/chat/foto/CCTV/bukti sampai terbaca penonton dulu);
  jam kata — kata/suara pemicu reaksi itu tertulis jelas di
  beat-nya supaya reaksi bisa mendarat tepat di frame kata
  itu (Tahap 5e). Penyajian visual dijadwalkan lebih awal,
  bukan reaksi digeser menjauhi kata pemicunya.
- Keberadaan tiap karakter di adegan: siapa hadir, siapa tidak,
  siapa sudah meninggal; tidak ada dialog ke orang absen/meninggal
  seolah hadir (lihat format beat 1a).
- Transisi hanya pindah tempat/waktu, bukan per beat: hanya
  di titik pindah tempat/waktu, jenis perpindahannya, aksi
  transisi yang harus selesai terlihat, dan durasi ruang
  visual/jeda VO-nya ditulis eksplisit di VISUAL titik itu.
  Emosi/situasi berubah tidak ada jeda transisi — dialog/narasi
  jalan terus, termasuk dua emosi satu beat menyambung. Jeda
  transisi variabel mengikuti perpindahan itu; dilarang satu
  angka jeda rata untuk semua transisi. Jeda sambungan antar
  segmen dialog/narasi tetap wajar dan tidak terlalu dekat
  (Tahap 4), dan itu bukan jeda transisi.

### 1c. Cek logika cerita (gate logika)
Cek logika ini **dicek ulang item demi item di QC akhir 1d**
(gate cermin di checklist QC + Gate 1), bukan dipercaya dari
klaim penulis; satu item logika gagal di QC akhir = naskah
ditahan dan direvisi, QC ulang dari awal.
Dasar penilaian logika adalah **world input user dan catatan user**,
bukan dunia nyata secara mutlak. World/catatan menentukan aturan
cerita itu (termasuk unsur fantasi/fabel/benda atau hewan bicara bila
memang world atau catatan user begitu); QC memeriksa apakah cerita
konsisten dengan aturan tersebut, bukan apakah unsur itu ada di dunia
nyata. Untuk world yang memang mengikuti kehidupan nyata, konsistensi
itu dinilai dengan logika nyata yang berlaku di world tersebut.
Periksa tiap klaim/properti/aksi terhadap logika cerita sebelum visual:
- **Bohong tokoh bukan properti fisik.** Benda yang cuma disebut
  dalam kebohongan tokoh tidak boleh tampil sebagai properti di
  visual dan tidak boleh ditunjuk tokoh; kalimatnya hanya ada di
  dialog/subtitle.
- Posisi masuk akal secara ruang: tiap tokoh/properti terjangkau
  dari posisi sebelumnya lewat jalur yang masuk akal, tidak berpindah
  tanpa proses, tidak masuk ruang yang tidak dimasukinya, dan tangan
  bebas bila aksi berikutnya membutuhkannya.
- Sebab-akibat: tokoh tahu sesuatu dari mana, benda ada di mana sebelum
  dipakai, siapa memegang apa di tiap beat. Khusus antagonis
  orang: jalur ia tahu luka/detail pribadi tokoh utama wajib
  ditunjukkan (melihat/mendengar/membaca/diberi tahu siapa di
  adegan mana) sebelum ejekan personalnya; tahu tiba-tiba
  tanpa jalur = cacat.
- Tabrakan properti: tokoh dan benda tidak menempati ruang yang sama;
  susunan posisi duduk/berdiri dan bawaan dipilih satu yang konsisten.
- Angka alat hitung (hanya bila dipakai): satuan unik, berurutan,
  tidak dobel, tidak hilang, tidak melompat tanpa kejadian yang
  ditunjukkan; sisa akhir cocok dengan sisa awal dikurangi
  kejadian yang tampil. Tanpa alat hitung bukan cacat.
- Umur/timeline (hanya bila flashback/timeline membutuhkannya;
  tabel umur tokoh tidak wajib selalu): umur sekarang vs flashback
  vs selisih tahun klop;
  urutan hari/jam antar-beat tidak mundur tanpa penanda flashback;
  penanda waktu di hook cocok dengan total durasi cerita.
- Jumlah karakter penting: terhitung dari daftar nama dan totalnya
  persis angka input user di rentang 4-7, tidak lebih/kurang;
  extra kelompok (orang-orang, murid-murid, dsb) tanpa nama/
  perkenalan tidak dihitung karakter penting, dialognya hanya
  sangat-sangat ringkas, dan tidak punya identitas khas/aksi
  berpengaruh/saksi yang menyelundupkan peran baru.
- Karakter penting: semua bernama (bukan profesi saja; label
  DIALOG dan perkenalan memakai nama, profesi hanya pelengkap;
  sesudah perkenalan sebutan boleh kata ganti asal rujukannya
  jelas, tidak wajib nama harfiah tiap sebutan)
  dan perkenalan singkatnya terucap nama + fungsi di adegan
  pertama tokoh tampil/berperan (boleh menyusul sesudah aksi
  pertamanya di adegan yang sama, tidak wajib kalimat pertama
  kemunculannya, tapi lewat ke adegan berikutnya tanpa
  perkenalan = cacat);
  karakter penting yang hanya diperkenalkan di VISUAL/daftar = belum diperkenalkan.
  Perkenalan semua tokoh sekaligus / menumpuk berurutan di awal
  sebelum cerita jalan = cacat: tiap tokoh dikenalkan di adegan
  pertama tampilnya masing-masing mengikuti alur, biar tersebar
  dan tidak monoton. Perkenalan yang menyusul
  sesudah aksi pertama tokoh di adegan yang sama BUKAN cacat.
  Opening yang langsung perkenalan tokoh utama = cacat: masalah
  atau hal lain wajib dibuka dulu, baru perkenalan tokoh utama
  masuk, tetap di adegan pertama ia tampil.
  Perkenalan yang menyebut umur padahal cerita tidak
  membutuhkannya = cacat; umur hanya bila cerita butuh.
  Perkenalan wajib berisi
  nama + fungsi/peran berhubungan cerita tanpa membuka
  jasa/nasib persisnya di akhir/reveal, atau cukup nama + fungsi
  (teman kantor/atasan/bos/teman kos). Tease perkenalan yang
  tidak membuka jasa/nasib persisnya (mis. dia yang nanti paling
  kena dampaknya) boleh dan dikecualikan dari larangan narasi
  lompat. Perkenalan yang membocorkan jasa/nasib akhir tokoh =
  cacat.
- Versi bahasa: naskah seluruhnya dalam bahasa pilihan user
  (Indo/Inggris), nama tokoh tetap nama aslinya, bila pepatah dipakai
  diucapkan wajar dalam bahasa itu, tidak
  campur bahasa tanpa alasan cerita yang ditunjukkan.
- Catatan user: tiap detail catatan (adegan, nama tokoh lain, sifat
  tokoh, dll.) benar-benar terpakai apa adanya; catatan yang hilang,
  diganti, atau dibalik = cacat. Catatan menjadi bagian aturan
  world cerita, jadi unsur tidak nyata dari catatan bukan konflik
  logika; yang dicek konsistensinya. Konflik catatan vs input lain/
  formula/aturan lain di luar dasar world itu wajib sudah dicek
  sebelum menulis dan, bila ada, sudah ditanyakan ke user sebelum
  menulis — bukan baru ketahuan di QC dan bukan diputuskan sendiri.
- POV narator: ikuti pilihan orang pertama, kedua, atau ketiga yang
  ditetapkan naskah. Orang pertama hanya mengetahui hal yang
  dialami/diketahui narator tokoh; orang kedua mengikuti tokoh
  sebagai "kamu"; orang ketiga memakai narator luar. Jaga POV
  konsisten dan jangan berpindah tanpa penanda/alasan adegan.
  Informasi yang diketahui tokoh tetap harus punya jalur yang masuk
  akal. Di sambungan penutup ke penonton (bila ada), sapaan "kamu", pastikan jelas bahwa yang
  disapa adalah penonton, bukan tokoh cerita.
- Sistem/prosedur world, bukti, dan motivasi rahasia: periksa hanya
  jika elemen tersebut memang menjadi bagian konflik. Bila dipakai,
  aturan, asal bukti, serta alasan tokoh bertindak harus konsisten
  dan sudah disiapkan sebelum payoff; jangan menambahkan elemen itu
  hanya untuk mengisi checklist.
Elemen logika yang memang dipakai cerita harus ditanam sejak
penulisan; cek 1c/QC 1d memeriksa konsistensinya, bukan meminta
penulis menciptakan sistem, bukti, atau rahasia yang tidak diperlukan.

### 1d. QC naskah FAIL-HARD kriteria terukur, selera berbatas (wajib sebelum kirim)
Naskah adalah sumber kebenaran still/animasi: naskah tidak jelas =
visual mengarang. Karena itu naskah melewati QC tegas ini sebelum
ditampilkan ke user. **Satu cacat terukur/jelas saja = GAGAL**
(format/label, pemicu visual, hitungan kata, jumlah karakter
penting 4-7 persis, nama + perkenalan karakter penting, urutan
alat hitung bila dipakai, umur/timeline, bahasa, catatan user,
logika sebab-akibat/properti-uang/jadwal/pengetahuan/POV,
humanizer dipakai di penulisan naskah, gate sekali dengar
(maksud, rujukan, dan nada tidak ambigu), pemetaan kata/tanda
baca buat ekspresi TTS, serta kecocokan visual dengan kata terucap).
Proporsi dialog/narasi dan jumlah eskalasi bukan kuota wajib;
penutup yang membayar pembukaan wajib dan fail-hard; pepatah dan
sambungan ke penonton opsional, tidak dipaksakan. Naskah gagal **ditahan**: tidak dikirim ke user sebagai
draft/cuplikan/minta pendapat, tidak dilanjutkan ke tahap berikut,
dan skor/status/fix list gagal tidak dilaporkan. Penulis merevisi
sendiri, lalu QC diulang **dari awal seluruh naskah** (bukan hanya
baris yang diperbaiki, karena revisi bisa menabrak bagian lain)
sampai **nol cacat terukur**. "Cukup bagus", "mayoritas beres",
atau "sisa sedikit" bukan lolos untuk kriteria terukur.
**Kriteria selera dinilai, bukan fail-hard tanpa akhir:** relate/
terwakilkan, dialog manusia, ketajaman eskalasi, ritme,
seberapa nempel detail jangkar emosi (jumlahnya minimal 1, lebih
boleh, tidak dipaksa tepat 1),
dan bahasa terasa kaku/baku (kalimat yang maksudnya jelas sekali
dengar tapi bunyinya dinilai kaku)
dinilai pemeriksa fresh dengan keberatan yang menunjuk baris
spesifik + alasan konkret. Penulis merevisi keberatan selera
**maksimal 2 putaran total untuk semua keberatan selera** —
bukan 2 putaran per keberatan. Keberatan selera baru yang
muncul di putaran berikutnya ikut hitungan total yang sama
(tidak membuka jatah 2 putaran baru), dan keberatan selera
baru sesudah batas total habis tidak membuka putaran revisi
selera lagi. Sesudah 2 putaran total, naskah lolos
bagian selera bila unsur konkretnya terbukti ada (pengalaman hidup
+ detail konkret di narasi, emosi dipikul narasi, dialog tokoh
utama utuh bervariasi, tekanan antagonis terbukti ada
berkembang secara alami, detail jangkar emosi bila cocok
untuk cerita, humanizer sudah dipakai, dan gate sekali dengar
lolos — tiap kalimat jelas siapa ngapain kapan, hubungan antar
kalimat dan nadanya jelas, bisa diparafrase pemeriksa fresh,
dengan pemetaan kata + tanda baca sesuai maksudnya), walau
selera pemeriksa beda;
keberatan tanpa baris/
alasan konkret tidak menggagalkan. Mentok sungguhan (input di luar
4-7, blocker teknis): laporkan blocker-nya saja dan tanya user,
tanpa mengirim naskah gagal dan tanpa muter revisi. Tabrakan
catatan bukan mentok QC — itu wajib sudah dicek dan ditanyakan ke
user sebelum menulis (lihat 1a).

Cara QC (tiga langkah, ketiganya wajib). **Pemeriksa fresh =
pemeriksa baru yang bukan penulis naskah itu** (agent/orang
terpisah yang tidak menulis dan tidak ikut merevisi naskah
tersebut), membaca naskah final apa adanya tanpa penjelasan
penulis; penulis memeriksa naskahnya sendiri tidak pernah
dihitung pemeriksa fresh:
1. Penulis memeriksa naskah baris per baris lawan checklist di bawah,
   dengan tabel internal: satuan alat hitung unik berurutan bila
   alat hitung dipakai, umur
   tiap karakter di tiap masa HANYA bila flashback/timeline
   membutuhkannya (tabel umur tidak wajib selalu), timeline
   hari/jam tiap beat, daftar
   karakter penting bernama yang berperan + baris perkenalan
   terucapnya lawan angka input Jumlah karakter penting (4-7),
   extra kelompok dicatat terpisah tidak terhitung.
   Tabel yang sama wajib memuat bukti cek ulang 1b + 1c item
   demi item: peta posisi/kontak/properti awal-akhir tiap
   adegan (1b) dan jalur sebab-akibat/pengetahuan/bukti/
   motivasi rahasia tiap klaim (1c). Bukti cek ulang kosong
   atau cuma klaim "sudah dicek" = belum lolos QC.
2. Pemeriksa fresh (pemeriksa baru, bukan penulisnya — lihat
   definisi di atas) membaca naskah final apa
   adanya, tanpa penjelasan penulis, seperti user/penonton membaca
   sekali DAN menyerang logikanya, bukan membela penulis:
   menandai setiap baris yang membingungkan, tidak jelas siapa
   bicara, pemicunya belum ditunjukkan, harus dibaca dua kali,
   fondasi konflik/sistemnya tidak konsisten dengan world dan
   catatan user (bukan semata tidak ada di dunia nyata),
   bukti visualnya tidak cukup membuktikan kesimpulan, kebetulan
   bertumpuk, urutan kerja tidak wajar, asal-usul properti/uang
   hilang, jadwal/janji tidak klop, pengetahuan karakter tanpa
   jalur, narasi lompat maju-mundur (janji premis dan tease
   perkenalan yang tidak membuka jasa/nasib persisnya
   dikecualikan — bukan cacat lompat), atau interaksi 1b-nya
   putus (tokoh/properti berpindah tanpa proses, kontak/
   pegangan tidak tertulis, properti muncul/hilang tiba-tiba,
   reaksi tanpa pemicu, tokoh absen/meninggal diperlakukan
   hadir). Pemeriksa fresh mengecek ulang seluruh item 1b
   dan 1c dari naskah final apa adanya, bukan dari catatan
   penulis. Pemeriksa fresh dilarang
   mengarang penjelasan pembela ("mungkin maksudnya...", "mungkin
   tahu dari...") untuk meloloskan cacat; yang tidak tertulis di
   naskah dianggap tidak ada. Satu tanda cacat terukur saja =
   gagal, kembali ke revisi, QC ulang dari awal. Keberatan selera
   (relate/terwakilkan, dialog manusia, seberapa personal
   tekanan antagonis, ritme, bahasa terasa kaku/baku)
   wajib menunjuk baris + alasan konkret dan tunduk batas
   total maksimal 2 putaran untuk semua keberatan selera di
   atas (keberatan selera baru tidak membuka jatah baru),
   bukan tanda gagal tanpa akhir.
3. GATE SEKALI DENGAR / CEK TELINGA BACA KERAS + PARAFRASE
   (wajib, fail-hard): pemeriksa fresh membaca keras seluruh
   kata terucap urut dari awal sampai akhir sekali jalan tanpa
   mengulang kalimat yang membingungkan (atau mendengarkannya
   dibacakan sekali tanpa melihat teks), seperti penonton
   mendengar VO sekali jalan — penonton tidak bisa memutar
   ulang, jadi kalimat yang perlu didengar/dibaca dua kali
   sudah gagal di titik itu. Sesudah membaca keras, pemeriksa
   fresh memparafrase tiap kalimat terucap dengan kata sendiri:
   siapa ngapain apa, ke siapa, kapan, hubungan kalimat itu
   dengan kalimat sebelum/sesudahnya, dan nadanya apa.
   Parafrase itu dibandingkan dengan maksud tertulis beat-nya;
   kalimat yang tidak bisa diparafrase, parafrasenya beda dari
   maksud beat, atau nadanya harus ditebak pemeriksa = satu
   temuan fail-hard. Tiap kalimat terucap wajib lolos semua tes
   sekaligus: (a) sekali dengar langsung paham siapa ngapain
   apa, ke siapa, kapan, dan hubungan antar kalimatnya —
   pendengar tidak menebak subjek, objek, tense, sebab-akibat/
   kontras/urutan, atau nada; kata penghubung pembawa hubungan/
   nada tidak hilang, dan tidak ada kalimat yang dipotong demi
   hemat kata sampai hubungan/nadanya putus (fragmen pendek
   tunduk tes yang sama, bukan pengecualian: fragmen yang
   maksud/nadanya harus ditebak = cacat, tulis lengkap dengan
   subjek/penghubungnya); (b) tes
   mulut: orang beneran memang ngomong begitu di situasi itu,
   bunyinya bukan laporan/berita/memo/novel (keberatan bunyi
   kaku/baku di tes ini adalah selera berbatas 2 putaran, lihat
   di bawah); (c) satu napas:
   kalimat selesai diucapkan tanpa kehabisan napas dan tanpa
   subjek hilang di tengah. Yang ditandai: kalimat baku/kaku
   (keberatan selera berbatas 2 putaran), -nya/ku-/ia yang
   rujukannya tidak jelas, angka ditulis
   kata beruntun atau nominal format dokumen, pasif/nominalisasi
   laporan yang bunyinya baku (pasif natural yang memang begitu
   orang ngomong dan pelakunya tidak penting/tidak diketahui
   boleh, bukan cacat), fragmen pendek tanpa konteks jelas,
   dialog menyela sebelum tanya-jawab yang sedang berjalan
   selesai, dialog yang tidak sesuai mulut tokohnya, narasi
   sastra bertumpuk, dan kalimat ambigu yang harus didengar dua
   kali, dan tanda baca yang tidak sesuai maksudnya (kalimat
   tanya tanpa tanda tanya, kalimat tegas/kaget/ragu diakhiri
   titik datar, semua kalimat titik datar, tanda baca bertumpuk
   !!!/???, simbol teknis di teks terucap yang akan dibaca
   literal TTS) — tanda baca adalah arahan jeda dan nada TTS,
   jadi pemetaan kata + tanda baca yang salah/datar adalah
   cacat terukur. Keberatan cek telinga wajib mengutip barisnya
   + menyebut masalahnya + memberi arah perbaikannya. Yang
   fail-hard terukur: kalimat ambigu/harus didengar dua kali,
   kalimat yang tidak bisa diparafrase pemeriksa fresh atau
   parafrasenya beda dari maksud beat, subjek/objek/rujukan
   tidak jelas, hubungan antar kalimat putus karena kata
   penghubung/subjek dibuang, nada kalimat harus ditebak,
   kalimat dipotong demi hemat kata sampai membingungkan,
   fragmen yang maksud/nadanya harus ditebak, dialog menyela
   sebelum tanya-jawab selesai, dan tanda baca tidak sesuai
   maksud/jeda/nada — satu saja = gagal, naskah ditahan,
   kalimatnya ditulis ulang lengkap, lalu gate sekali dengar
   diulang dari awal seluruh naskah (baca keras + parafrase
   tiap kalimat) sampai nol. Yang selera
   berbatas 2 putaran: kalimat yang maksudnya jelas sekali
   dengar, urutannya tidak disela, dan tanda bacanya sesuai
   maksud, tapi bunyinya dinilai kaku/baku/terlalu rapi —
   direvisi dalam batas total maksimal 2 putaran untuk semua keberatan selera,
   sesudah itu lolos bagian ini walau pemeriksa masih menilai
   kaku; dilarang looping revisi bahasa kaku tanpa akhir.

Checklist QC naskah (kriteria terukur wajib nol cacat; kriteria selera tunduk batas total maksimal 2 putaran untuk semua keberatan selera di atas):
- [ ] Format tiap beat satu pola label tetap: hanya tiga label
      sah VISUAL / NARASI / DIALOG
      NamaKarakter (extra: DIALOG nama kelompok), urutan tidak
      dicampur, tidak ada baris terucap tanpa label, dan tidak
      ada label karangan/varian apa pun (mis. NARASI (chat),
      FLASHBACK:, CHAT:, CTA:). Flashback penandanya di baris
      VISUAL pembuka (flashback + waktu masa lalu) dan penutup
      (kembali ke masa kini); chat/WA/voice note yang dibacakan
      berlabel DIALOG nama pengirimnya; CTA berlabel NARASI;
      bacaan/doa/ingatan penandanya di VISUAL. Label di luar
      tiga label sah = gagal.
- [ ] Dua jam pemicu terpisah dan dua-duanya lolos: tidak ada
      dialog/reaksi tanpa pemicu visual yang ditunjukkan
      sebelumnya (tulisan/chat/foto/CCTV/bukti di-zoom selesai
      terbaca di VISUAL dulu, baru tokoh bereaksi), DAN kata/
      suara pemicu tiap reaksi tertulis jelas supaya reaksi
      mendarat tepat di frame kata itu (gate ≤2 frame, Tahap
      5e) — visual dijadwalkan lebih awal, reaksi tidak digeser
      menjauhi kata pemicu dan pemicu tidak ditunjukkan
      sesudah reaksi.
- [ ] INTERAKSI 1b DICEK ULANG DI QC AKHIR (gate cermin,
      satu item hilang/bertentangan = gagal): tiap adegan
      tertulis siapa masuk dari mana, berjalan ke mana,
      berhenti di mana; posisi relatif tiap tokoh terhadap
      tokoh lain, benda, dan batas ruang, siapa mendekat dan
      postur akhirnya; kontak fisik titik kontak + urutan
      gerak + pegangan aman bila tokoh/benda diangkat/
      ditopang; properti posisi awal -> diambil/dipakai/
      dipindah -> posisi akhir konsisten, tidak muncul/hilang
      tiba-tiba; reaksi pendengar tertulis; ekspresi per
      kalimat selaras emosi narasi beat itu (patokan tokoh
      utama bila tampil, tokoh dibicarakan bila tidak);
      pemicu tiap reaksi/dialog ditunjukkan selesai terbaca
      sebelum reaksi dan kata pemicunya tertulis (dua jam
      pemicu terpisah);
      keberadaan tiap karakter jelas siapa hadir/tidak/sudah
      meninggal, tidak ada dialog ke orang absen/meninggal
      seolah hadir; transisi hanya pindah tempat/waktu dengan
      jenis + durasi ruang tertulis. Animator masih harus
      menebak satu saja = gagal.
- [ ] LOGIKA 1c DICEK ULANG DI QC AKHIR (gate cermin, satu
      item gagal = naskah gagal): bohong tokoh bukan properti
      fisik (benda cuma di kebohongan tidak tampil/ditunjuk);
      posisi ruang terjangkau dari posisi sebelumnya lewat
      jalur masuk akal, tidak berpindah tanpa proses, tidak
      masuk ruang yang tidak dimasuki, tangan bebas bila aksi
      berikutnya butuh; sebab-akibat siapa tahu dari mana,
      benda di mana sebelum dipakai, siapa memegang apa tiap
      beat; tabrakan properti tidak ada, susunan duduk/berdiri
      dan bawaan satu yang konsisten; alat hitung/umur/
      timeline/jumlah karakter/perkenalan/bahasa/catatan user/
      POV narator sesuai item checklist masing-masing di
      bawah; bukti/reveal kenapa baru muncul saat itu, siapa
      memeriksa apa sejak kapan, benda bukti dari mana sampai
      ke tangan penunjuk bila memang ada bukti; motivasi dan pemicu
      rahasia bila memang ada rahasia. Item 1c yang cuma diklaim
      penulis tanpa terbukti di naskah final = gagal.
- [ ] Urutan tanya-jawab tiap adegan jelas: pertanyaan/permintaan
      izin dijawab langsung oleh yang dituju sebelum tokoh lain
      menyela/mengejek; tidak ada dialog saling nyela sampai
      maksudnya tidak jelas; jawaban pendek satu kata jelas
      menjawab siapa/apa dari urutannya. Fragmen pendek hanya
      bila konteksnya jelas dan penonton langsung paham.
- [ ] Tidak ada tokoh mengobrol dengan orang meninggal/absen seolah
      hadir; bacaan/doa/ingatan ditandai jelas di baris VISUAL
      (label tetap NARASI/DIALOG, tanpa label karangan),
      dan tidak ada tokoh menjawab pertanyaannya sendiri tanpa
      pemicu yang ditunjukkan.
- [ ] Bila alat hitung dipakai, angkanya unik dan berurutan dari
      awal sampai akhir: tidak dobel, tidak hilang, tidak
      melompat tanpa kejadian. Tanpa alat hitung bukan cacat.
- [ ] Bila flashback/timeline membutuhkannya, umur dan timeline
      klop di semua beat (sekarang, flashback, selisih tahun,
      urutan hari/jam, penanda waktu hook); tabel umur tokoh
      hanya wajib dalam keadaan itu, bukan selalu.
- [ ] Setiap karakter penting bernama, jangan cuma profesi/peran:
      label DIALOG dan perkenalan memakai nama; profesi
      hanya pelengkap sesudah nama; sesudah perkenalan sebutan
      boleh kata ganti asal rujukannya jelas.
- [ ] Setiap karakter penting punya perkenalan singkat terucap
      nama + fungsi di adegan pertama tokoh tampil/berperan
      (boleh menyusul sesudah aksi pertamanya di adegan yang
      sama, tidak wajib kalimat pertama kemunculannya, tapi
      tidak boleh lewat ke adegan berikutnya tanpa perkenalan);
      tidak ada karakter penting tanpa perkenalan, dan
      perkenalan TIDAK menumpuk semua sekaligus di awal — tiap
      tokoh di adegan pertama tampilnya masing-masing.
      Opening membuka masalah/hal lain dulu, bukan langsung
      perkenalan tokoh utama, perkenalannya tetap di adegan
      pertama ia tampil. Perkenalan tidak menyebut umur kecuali
      cerita membutuhkannya; isinya nama + fungsi/peran
      berhubungan cerita tanpa membuka jasa/nasib persisnya di
      akhir/reveal, atau cukup nama + fungsi. Tease perkenalan
      yang tidak membuka jasa/nasib persisnya (mis. dia yang
      nanti paling kena dampaknya) boleh dan dikecualikan dari
      larangan narasi lompat; perkenalan yang membocorkan
      jasa/nasib akhir tokoh = cacat.
- [ ] JUMLAH KARAKTER PENTING PERSIS INPUT 4-7: daftar karakter
      penting bernama yang berperan (berdialog, pelaku narasi,
      diperkenalkan, atau aksi berpengaruh; flashback orang sama
      dihitung 1; narator orang ketiga bukan karakter; narator orang pertama yang menjadi tokoh utama dihitung satu kali;
      tokoh utama termasuk) dihitung satu-satu dan totalnya sama
      persis dengan angka input user di rentang 4-7 — tidak lebih,
      tidak kurang. Extra kelompok (orang-orang, murid-murid, dsb)
      tanpa nama/perkenalan tidak dihitung karakter penting,
      dialognya terbukti sangat-sangat ringkas saja (seruan/reaksi
      kelompok pendek, bukan info plot/reveal/ejekan personal),
      dan tidak diselundupkan jadi peran baru (tanpa identitas
      khas, saksi, atau aksi yang menggerakkan cerita). Selisih satu
      karakter penting saja = gagal.
- [ ] Versi bahasa naskah sesuai pilihan eksplisit user
      (Indo/Inggris, tanpa default karangan): dialog, narasi,
      perkenalan, premis, dan QC seluruhnya dalam bahasa
      terpilih; nama tokoh tetap nama aslinya (tidak
      diterjemahkan/diganti), pepatah (bila dipakai) diterjemahkan
      wajar; tidak campur bahasa tanpa
      alasan cerita yang ditunjukkan di VISUAL.
- [ ] Catatan user (bila ada) terpakai seluruhnya apa adanya —
      adegan, nama tokoh lain, sifat tokoh, detail kecil lain tidak
      ada yang diabaikan/diganti/dibalik; catatan diperlakukan
      sebagai bagian aturan world cerita (unsur tidak nyata dari
      catatan bukan konflik logika, yang dicek konsistensinya);
      konflik catatan dengan input lain/formula/aturan lain di luar
      dasar world itu sudah dicek sebelum menulis dan, bila ada,
      sudah ditanyakan ke user sebelum menulis, bukan diputuskan
      sendiri dan bukan baru ketahuan di QC.
- [ ] Logika sebab-akibat rapat: tokoh tahu dari mana, benda ada di
      mana sebelum dipakai, asal bukti jelas (siapa memegang/
      memeriksa sejak kapan, bagaimana sampai ke tangan
      penunjuk bila ada bukti, dan alasan bukti baru muncul saat itu
      bila relevan; motivasi rahasia/pemicu mulai sekarang diperiksa
      bila ada rahasia; sistem/prosedur world diperiksa bila konflik
      memang bergantung padanya (siapa memeriksa/menyetujui/
      mengawasi apa, wewenang tokoh sesuai world). Elemen yang
      digunakan harus konsisten dan ditanam sejak menulis, bukan
      dijelaskan dadakan di QC.
- [ ] LOGIKA WORLD + CATATAN USER / PLAUSIBILITAS SISTEM (cacat
      logika = gagal, sama beratnya dengan cacat format): fondasi
      konflik konsisten dengan world input user dan catatan user —
      wewenang tokoh sesuai peran/jabatannya di world itu,
      sistem/prosedur dunia cerita tidak dibuat-buat atau berubah
      demi konflik (satu orang tidak menentukan segalanya tanpa
      pemeriksaan lain yang wajar ada menurut aturan world itu), dan
      kesalahan yang mestinya tertangkap sistem yang berlaku di
      world itu tidak dibiarkan lolos hanya supaya tokoh utama bisa
      menyelamatkannya. Unsur fantasi/fabel/benda atau hewan bicara
      yang berasal dari world/catatan user bukan cacat hanya karena
      tidak ada di dunia nyata; cacatnya bila aturan unsur itu
      berubah-ubah atau dipakai tidak konsisten. Penonton teliti
      bertanya "di world cerita ini memang begitu dan konsisten?"
      dan jawabannya tidak = gagal.
- [ ] BUKTI VISUAL BENAR-BENAR MEMBUKTIKAN KESIMPULAN: yang
      ditunjukkan di VISUAL cukup kuat untuk kesimpulan yang
      diucapkan sesudahnya. Nomor/kode/nama yang dibandingkan
      ditunjukkan PENUH dan terbaca, bukan potongan (mis. bukan
      hanya digit terakhir) lalu disimpulkan sama persis. Bukti
      lemah + kesimpulan pasti = gagal.
- [ ] KEBETULAN TIDAK BERTUMPUK: satu kebetulan kecil yang
      disiapkan sebabnya boleh; dua kebetulan atau lebih yang
      ditumpuk untuk menggerakkan konflik/reveal (data salah kirim
      + jumlah persis sama + datang tepat sebelum deadline, tanpa
      sebab yang ditanam) = cacat. Tiap kejadian penting punya
      sebab yang ditanam lebih awal.
- [ ] URUTAN KERJA MASUK AKAL: tokoh mengerjakan yang paling
      berisiko/penting sesuai akal sehat profesinya, atau alasan
      urutan sebaliknya ditunjukkan eksplisit (aturan atasan,
      data belum datang, antrean resmi). Yang paling mirip/berbahaya
      ditunda ke akhir tanpa alasan demi ketegangan = gagal.
- [ ] PROPERTI DAN UANG ASAL-USULNYA JELAS: tiap benda/uang yang
      berubah isi/ketebalan/kepemilikan ditunjukkan diisi/dibayar/
      dipindah dari mana, kapan, oleh siapa. Wadah/benda penyimpan
      yang awalnya kosong lalu tiba-tiba berisi berbeda-beda tanpa
      adegan pengisian = gagal. Benda untuk diri sendiri yang
      dibawa-bawa tanpa alasan wajar juga cacat.
- [ ] JADWAL DAN JANJI KONSISTEN: janji waktu (bulan depan,
      minggu depan, tanggal) dihitung lawan perubahan jadwal di
      cerita; penundaan seminggu tidak mengubah rencana bulan
      depan jadi ikut tertunda tanpa penjelasan. Deadline yang
      terlewat disebut terlewat, bukan dibungkus seolah tugas
      selesai.
- [ ] PENGETAHUAN KARAKTER ADA JALURNYA: tiap hal yang diketahui/
      diucapkan karakter (termasuk soal keluarga tokoh lain)
      ditunjukkan sumbernya — melihat, mendengar, membaca, atau
      diberi tahu di adegan sebelumnya. Tahu tiba-tiba tanpa jalur
      = gagal, walau "mungkin tahu dari kantor". Ini berlaku untuk pengetahuan tokoh di dalam cerita. Pengetahuan
      narasi mengikuti POV: narator orang ketiga boleh tahu lebih luas,
      sementara narator orang pertama/dua dibatasi sudut pandangnya. Khusus antagonis orang: jalur ia
      tahu luka/detail pribadi tokoh utama wajib terbukti di
      naskah sebelum ejekan personalnya (melihat/mendengar/
      membaca/diberi tahu siapa di adegan mana); antagonis
      menyerang luka pribadi yang jalurnya tidak ditunjukkan =
      gagal, walau lukanya bukan rahasia reveal.
- [ ] NARASI TIDAK LOMPAT MAJU-MUNDUR MEMBINGUNGKAN: urutan beat
      mengikuti waktu maju, kecuali flashback yang penandanya
      tertulis jelas di baris VISUAL beat itu (label tetap
      VISUAL/NARASI/DIALOG, tanpa label flashback karangan).
      Janji premis (penonton akan tahu kenapa tokoh jadi begitu /
      janji krisis-reveal di depan) dan tease perkenalan yang
      tidak membuka jasa/nasib persisnya (mis. dia yang nanti
      paling kena dampaknya) DIKECUALIKAN dari larangan ini —
      itu janji/tease ke penonton, bukan cacat lompat. Yang
      dilarang adalah narasi menceritakan kejadian masa depan
      seolah sudah terjadi: narasi yang merangkum seminggu ke
      depan lalu adegan berikutnya kembali ke tengah minggu itu
      = gagal; rangkuman waktu hanya untuk masa yang sudah lewat
      di titik narasi itu.
- [ ] POV narasi konsisten dengan pilihan cerita (orang pertama,
      orang kedua, atau orang ketiga); pengetahuan narasi sesuai
      POV dan tidak berganti tanpa alasan. “Kamu” sebagai tokoh
      cerita tidak tertukar dengan “kamu” yang menyapa penonton.
- [ ] HUMANIZER + PEMETAAN KATA + TANDA BACA TTS + GATE SEKALI
      DENGAR LULOS: humanizer sudah dipakai menulis/merevisi
      narasi + dialog (pola bunyi AI dibuang tanpa mengubah
      fakta/formula/hitungan; humanizer tidak menggantikan gate
      ini). Seluruh kata terucap sudah dibaca keras urut sekali
      jalan oleh pemeriksa fresh, lalu tiap kalimat diparafrase
      pemeriksa itu dengan kata sendiri dan parafrasenya cocok
      dengan maksud beat-nya. Tiap giliran bicara terpetakan:
      siapa bicara ke siapa, maksudnya apa, emosinya apa; urutan
      dialog tidak disela (pertanyaan/permintaan izin dijawab
      langsung oleh yang dituju sebelum tokoh lain menyela/
      mengejek). Tiap kalimat sekali dengar langsung paham siapa
      ngapain apa, ke siapa, kapan, hubungan dengan kalimat
      sebelum/sesudahnya apa, dan nadanya apa; kata penghubung
      pembawa hubungan/nada tidak dibuang, tidak ada kalimat
      dipotong demi hemat kata, dan fragmen pendek hanya lolos
      bila maksud + nadanya bisa diparafrase tanpa menebak.
      Tanda baca
      dimainkan sebagai arahan jeda dan nada TTS sesuai maksud
      tiap kalimat: koma jeda napas pendek, titik selesai nada
      turun, tanda tanya di kalimat tanya, tanda seru hanya di
      kalimat tegas/kaget/perintah, titik tiga di kalimat ragu/
      terputus, tanda pisah di perubahan arah/penekanan; tidak
      semua kalimat titik datar, tidak ada tanda baca bertumpuk
      (!!!/???), tidak ada simbol teknis di teks terucap yang
      dibaca literal TTS, dan tanda baca yang sama persis ada di
      file lengkap, naskah bersih, dan teks ke TTS. Cacat
      terukur fail-hard (satu saja = gagal, ditahan, ditulis
      ulang, gate sekali dengar diulang dari awal sampai nol):
      kalimat ambigu/harus didengar dua kali, kalimat tidak bisa
      diparafrase pemeriksa fresh atau parafrasenya beda dari
      maksud beat, hubungan antar kalimat putus/penghubung
      hilang, nada harus ditebak, potong kalimat demi hemat
      kata, subjek/objek/rujukan -nya/ku-/ia tidak jelas,
      fragmen yang maksud/nadanya harus ditebak, dialog menyela sebelum
      tanya-jawab selesai, pola waktu tanpa tense/objek jelas,
      angka ditulis kata beruntun atau nominal format dokumen
      diucapkan, kalimat satu napas tidak selesai, tanda baca
      tidak sesuai maksud/jeda/nada. Penilaian selera berbatas
      2 putaran (bukan fail-hard): bunyi kaku/baku/terlalu rapi,
      kata baku yang ada padanan lisannya, pasif/nominalisasi
      laporan yang bunyinya baku (pasif natural boleh, bukan
      cacat), dialog menjelaskan plot kayak laporan, narasi
      metafora sastra bertumpuk — direvisi dalam batas total maksimal 2 putaran
      untuk semua keberatan selera, sesudah itu lolos bila maksud,
      urutan, dan tanda bacanya terbukti jelas/sesuai.
- [ ] Urutan dialog jelas: pertanyaan/permintaan izin dijawab
      langsung oleh yang dituju sebelum tokoh lain menyela/
      mengejek; jawaban pendek satu kata jelas menjawab siapa/
      apa; fragmen pendek hanya bila maksud + nadanya bisa
      diparafrase pemeriksa fresh sekali dengar tanpa menebak.
- [ ] Hitungan akurat dan terverifikasi ulang dari file final
      sesudah edit terakhir: total kata terucap, kata dialog, kata
      narasi, dan persennya dihitung dari teks dengan hitungan
      tertutup (baris VISUAL dan label tidak dihitung; total =
      dialog + narasi, tidak ada kategori ketiga; angka dihitung
      sesuai bunyi ucapannya dalam bahasa terpilih, bukan satu
      angka = satu kata; chat/WA dan voice note yang dibacakan
      dihitung dialog; pepatah yang diucapkan utuh dan sambungan
      penutup (bila ada) dihitung narasi), angka yang dilaporkan sama persis
      dengan hasil hitungan, total masuk rentang 1.000–1.500 kata terucap (di bawah 1.000 atau di atas 1.500 = gagal),
      tidak ada target rasio dialog/narasi. Pastikan tiap kata terucap
      tercatat dalam file final dan hitungan totalnya benar.
- [ ] CERITA TERASA DEKAT: pengalaman hidup yang relevan
      dibangun lewat gabungan narasi, dialog, dan detail konkret.
      Narasi memberi konteks/isi batin yang tidak terucap; dialog
      menunjukkan hubungan, reaksi, dan karakter; visual memberi
      detail yang bisa dilihat. Jangan menjelaskan ulang emosi yang
      sudah jelas dari aksi/dialog dan jangan menjadikan narasi
      slogan abstrak. Yang fail-hard terukur: narasi hanya
      menjembatani waktu/tempat tanpa konteks atau detail yang
      dibutuhkan untuk memahami adegan. Seberapa kuat rasa
      terwakilkannya adalah penilaian selera berbatas 2 putaran.
- [ ] Penutup membayar pembukaan wajib: ending wajib membayar pembukaan: penutup menggemakan kembali ide, gambar, pertanyaan, benda, atau kalimat dari pembukaan dengan makna yang berubah, dibuktikan lewat tindakan/perubahan tokoh, bukan pidato moral. Pepatah opsional — pakai hanya bila memang cocok dengan cerita: diperkenalkan di awal (mis. seperlima pertama), diuji kejadian sepanjang cerita, lalu bila dipakai diulang dengan makna yang terbukti; dilarang memaksakan pepatah ke setiap cerita dan dilarang menempelkannya lepas tanpa payoff. Sambungan ke penonton gaya Stikilat (kenali orang seperti tokoh di sekeliling penonton, ajakan care spesifik yang siap diucapkan/dilakukan, pertanyaan personal) opsional dan hanya bila mengalir alami dari cerita; CTA generik subscribe/like/share tetap dilarang. Selama penutup tokoh tetap beraksi kontinu di VISUAL, tidak diam di gambar terakhir. Penutup yang berhenti di payoff tanpa CTA tetap sah..
- [ ] FORMULA WAJIB TERPENUHI SEMUA (satu saja hilang = gagal,
      naskah tidak lolos walau format/logika/bahasa bersih):
  - [ ] OPENING MASALAH DULU: HOOK tanpa salam/intro membuka
        masalah/kejadian dulu, perkenalan tokoh utama masuk
        sesudahnya; opening langsung perkenalan = gagal.
  - [ ] PERTANYAAN CERITA + PAYOFF: pembukaan menanam pertanyaan,
        konflik, atau ketegangan yang jelas; bagian akhir membayar
        hal yang dijanjikan tanpa harus memaksakan rahasia tersembunyi.
  - [ ] ASAL-USUL SESUAI PILIHAN USER: bila input flashback =
        ada, ada satu adegan masa lalu/flashback sesudah premis
        yang menunjukkan kenapa tokoh jadi begitu dan menanam
        luka tokoh serta detail jangkar emosi (dan alat hitung
        bila dipakai), lalu cerita kembali ke masa kini;
        asal-usul cuma disebut tanpa ditunjukkan = gagal. Bila
        input flashback = tidak ada, tidak ada flashback
        asal-usul dan luka/detail jangkar ditanam di masa kini.
        Flashback yang tidak sesuai pilihan user = gagal.
  - [ ] TEKANAN TOKOH TERBACA: bila konflik memaksa tokoh memilih,
        kedua pilihan dan konsekuensinya harus jelas. Bila tidak ada
        pilihan moral/batin yang relevan, jangan menciptakannya
        hanya untuk memenuhi formula.
  - [ ] BENTUK AKHIR: resolusi muncul lewat tindakan, keputusan,
        perubahan sikap, konsekuensi, atau gambar/dialog yang
        memang paling masuk akal untuk cerita. Jangan memaksa
        permintaan maaf, pembagian beban, atau perubahan perilaku
        bila itu tidak sesuai dengan karakter dan konflik.
  - [ ] PENUTUP MEMBAYAR PEMBUKAAN: pepatah opsional (bila dipakai: di awal,
        dibuktikan kejadian sepanjang cerita, lalu diulang dan dijelaskan),
        lalu ending wajib membayar pembukaan: penutup menggemakan kembali ide, gambar, pertanyaan, benda, atau kalimat dari pembukaan dengan makna yang berubah, dibuktikan lewat tindakan/perubahan tokoh, bukan pidato moral. Pepatah opsional — pakai hanya bila memang cocok dengan cerita: diperkenalkan di awal (mis. seperlima pertama), diuji kejadian sepanjang cerita, lalu bila dipakai diulang dengan makna yang terbukti; dilarang memaksakan pepatah ke setiap cerita dan dilarang menempelkannya lepas tanpa payoff. Sambungan ke penonton gaya Stikilat (kenali orang seperti tokoh di sekeliling penonton, ajakan care spesifik yang siap diucapkan/dilakukan, pertanyaan personal) opsional dan hanya bila mengalir alami dari cerita; CTA generik subscribe/like/share tetap dilarang. Selama penutup tokoh tetap beraksi kontinu di VISUAL, tidak diam di gambar terakhir. Penutup yang berhenti di payoff tanpa CTA tetap sah.
        (pepatah utuh dihitung narasi bila diucapkan narator).
  - [ ] ESKALASI: tekanan berkembang secara alami. Kejadian
        berikutnya menambah konsekuensi, informasi, atau tekanan;
        tidak ada jumlah pengulangan yang wajib dipenuhi.
- [ ] PUNCAK KONFLIK: tekanan mencapai titik ketika sesuatu
        berubah atau harus diputuskan. Konfrontasi boleh publik,
        pribadi, atau berupa konsekuensi yang datang; jangan
        memaksakan kerumunan, ejekan, atau momen hampir menyerah
        bila konflik tidak membutuhkannya.
  - [ ] PAYOFF TERASA ALAMI: pertanyaan/konflik yang ditanam
        mendapat jawaban melalui tindakan, perubahan sikap,
        detail yang kembali, dialog, bukti, saksi, atau gabungannya.
        Tokoh boleh menjelaskan diri bila itu wajar dalam adegan;
        jangan memaksa bukti/saksi atau melarang penjelasan hanya
        demi pola reveal tertentu.
  - [ ] KONSEKUENSI AKHIR: resolusi tidak menghapus sebab-akibat.
        Biaya yang belum pulih dipertahankan bila memang ditanam;
        jangan menciptakan kehilangan atau balas dendam hanya demi
        memenuhi pola akhir tertentu.
  - [ ] ANTAGONIS TIDAK JAHAT MURNI: antagonis punya alasan
        yang ditunjukkan (gengsi, hierarki, salah paham, atau
        kebiasaan tokoh sendiri adalah musuhnya), bukan jahat
        tanpa sebab; bila musuhnya kebiasaan sendiri, beat
        disesuaikan (tanpa wajib ejekan/konfrontasi/minta maaf
        orang) dan naskah yang memaksakan ketiganya demi formula
        = gagal; moral tidak menghakimi satu kelompok saja
        bila relevan.
  - [ ] DETAIL JANGKAR EMOSI: minimal 1 detail spesifik jangkar
        emosi (benda kecil/kebiasaan/kalimat khas milik tokoh
        ini, bukan generik) ditanam di awal dan kembali di
        payoff dengan makna berubah; lebih dari 1 boleh dan
        bukan cacat. Tidak ada jangkar sama sekali, atau
        jangkar ditanam tidak kembali di payoff = gagal;
        seberapa nempel jangkarnya penilaian selera berbatas
        2 putaran (1d), bukan fail-hard tepat 1.
- [ ] Checklist emosi Gate 1 di bawah lolos semua.
- [ ] Detail VISUAL cukup untuk still/animasi tanpa menebak posisi,
      properti, ekspresi, dan pemicu tiap beat.
- [ ] TRANSISI + JEDA VO VARIABEL PER PINDAH TEMPAT/WAKTU: rencana
      transisi/jeda hanya di titik pindah tempat/waktu, bukan
      tiap beat dan bukan karena emosi/situasi berubah; VISUAL
      di titik itu menulis jenis perpindahan + durasi ruang
      visual/jeda VO yang dibutuhkan. Emosi/situasi berubah
      dialog/narasi jalan terus tanpa jeda transisi, termasuk
      dua emosi satu beat. Jeda transisi mengikuti perpindahan
      itu, bukan satu angka rata untuk semua. Tiap perpindahan
      punya ruang yang cukup untuk aksinya selesai terlihat
      sebelum VO berikutnya masuk; ruang terlalu pendek,
      jenis/durasi perpindahan tidak ditulis, jeda transisi
      karena emosi/situasi berubah atau tanpa pindah
      tempat/waktu, atau jeda transisi rata satu angka = gagal.
      Jeda sambungan antar segmen dialog/narasi yang wajar dan
      tidak terlalu dekat (Tahap 4) bukan jeda transisi dan
      tidak menggagalkan kotak ini.
- [ ] PENGIRIMAN 2 TIPE siap: file lengkap teknis (premis
      2 kalimat + VISUAL + rencana transisi/label + daftar
      properti yang harus bisa diinteraksi animasi + cek diri,
      md/zip) dan naskah bersih (narasi+dialog saja, label nama
      sederhana, paragraf renggang, tanda baca jelas, tanpa
      simbol/label teknis padat), kata terucapnya sama persis.
      Gate pengiriman memeriksa premis dan daftar properti itu
      benar-benar ada di file lengkap teknis. Satu tipe saja,
      file lengkap teknis tanpa premis dan/atau tanpa daftar
      properti, atau versi bersih padat/tidak jelas = gagal,
      ditahan dan dilengkapi dulu, tidak dikirim ke user.

**Output:** skrip final 2 tipe di folder episode sesudah lolos
QC 1d: `SCRIPT.md` lengkap teknis (premis 2 kalimat + per beat
baris VISUAL termasuk rencana transisi + narasi/dialog berlabel
pembicara + daftar properti yang harus bisa diinteraksi animasi
+ cek diri; boleh dibungkus zip) dan `SCRIPT-BERSIH.md`
(narasi+dialog bersih berlabel nama sederhana, paragraf renggang,
tanda baca jelas, tanpa simbol/label teknis padat).

**Gate 1:** skrip hanya ditampilkan ke user sesudah QC naskah 1d
lolos nol cacat terukur (selera dalam batas 2 putaran), termasuk
checklist emosi berikut — yang gagal
direvisi sendiri dulu, jangan ditampilkan sebagai draft supaya user
yang jadi QC:
- [ ] Total kata terucap dihitung dari teks final (baris VISUAL
      dan label tidak dihitung). Dialog dan narasi tidak harus
      memenuhi rasio tertentu; periksa apakah tiap dialog memang
      perlu dan tidak dibuat untuk mengejar kuota.
- [ ] Dialog tokoh utama terdengar manusia (kalimat utuh
      bervariasi, reaksi/keraguan spesifik), bukan 2 kata diulang
      atau cuma kalimat motif. Penilaian selera berbatas 2 putaran
      (1d); yang terukur: dialog tokoh utama bukan hanya jawaban
      2 kata berulang/kalimat motif.
- [ ] Emosi terbaca dari gabungan narasi, dialog, dan visual.
      Narasi tidak mengulang perasaan yang sudah jelas dari aksi/
      dialog; visual mendukung emosi adegan tanpa harus menyeragamkan
      ekspresi semua tokoh yang punya peran berbeda.
- [ ] Cerita punya detail konkret dan pengalaman yang bisa
      dikenali penonton bila sesuai tema. Narasi, dialog, dan visual
      saling melengkapi; jangan mewajibkan salah satunya menjadi
      satu-satunya pembawa emosi atau rasa relate. Seberapa kuat
      efeknya adalah penilaian selera berbatas 2 putaran (1d).
- [ ] Tekanan tokoh dan konsekuensi pilihan terbaca; momen
      hampir menyerah/ragu digunakan bila alami, bukan kewajiban.
- [ ] Detail spesifik jangkar emosi minimal 1 (lebih boleh),
      ditanam awal, kembali di payoff dengan makna berubah;
      seberapa nempel penilaian selera berbatas 2 putaran (1d).
- [ ] Eskalasi konflik terasa berkembang: kejadian berikutnya
      menambah konsekuensi, informasi, atau tekanan, bukan
      mengulang beat yang sama demi memenuhi angka tertentu.
- [ ] Ritme kalimat bervariasi, bukan pola subjek-predikat-angka
      seragam. Penilaian selera berbatas 2 putaran (1d).
- [ ] Humanizer dipakai di naskah + pemetaan kata + tanda baca
      TTS + gate sekali dengar lolos (1d): pola bunyi AI sudah
      dibuang humanizer tanpa mengubah fakta/formula/hitungan;
      tiap giliran bicara jelas siapa ke siapa, maksud dan
      emosinya apa; urutan dialog tidak disela (pertanyaan/
      permintaan izin dijawab langsung oleh yang dituju); tiap
      kalimat terucap sekali dengar jelas siapa ngapain apa,
      kapan, hubungan antar kalimatnya, dan nadanya, terbukti
      pemeriksa fresh membaca keras sekali jalan lalu
      memparafrase tiap kalimat cocok dengan maksud beat-nya;
      kata penghubung tidak dibuang, tidak ada potong kalimat
      demi hemat kata, fragmen hanya lolos bila maksud + nadanya
      bisa diparafrase tanpa menebak; tanda baca dimainkan mengatur jeda dan
      nada TTS sesuai maksud tiap kalimat (koma/titik/tanda
      tanya/tanda seru/titik tiga/tanda pisah), tidak datar
      semua titik, tidak bertumpuk, tanpa simbol teknis di teks
      terucap, sama persis di file lengkap, naskah bersih, dan
      teks ke TTS; angka gaya lisan. Yang fail-hard terukur:
      kalimat ambigu/tidak bisa diparafrase, hubungan antar
      kalimat putus, nada harus ditebak, potong hemat kata,
      urutan disela, tanda baca tidak sesuai maksud. Bunyi
      kaku/baku/terlalu rapi/pola AI yang maksud + nadanya jelas
      adalah penilaian
      selera berbatas 2 putaran (1d), bukan fail-hard tanpa
      akhir; pasif natural boleh.
- [ ] Penutup membayar pembukaan wajib: ending wajib membayar pembukaan: penutup menggemakan kembali ide, gambar, pertanyaan, benda, atau kalimat dari pembukaan dengan makna yang berubah, dibuktikan lewat tindakan/perubahan tokoh, bukan pidato moral. Pepatah opsional — pakai hanya bila memang cocok dengan cerita: diperkenalkan di awal (mis. seperlima pertama), diuji kejadian sepanjang cerita, lalu bila dipakai diulang dengan makna yang terbukti; dilarang memaksakan pepatah ke setiap cerita dan dilarang menempelkannya lepas tanpa payoff. Sambungan ke penonton gaya Stikilat (kenali orang seperti tokoh di sekeliling penonton, ajakan care spesifik yang siap diucapkan/dilakukan, pertanyaan personal) opsional dan hanya bila mengalir alami dari cerita; CTA generik subscribe/like/share tetap dilarang. Selama penutup tokoh tetap beraksi kontinu di VISUAL, tidak diam di gambar terakhir. Penutup yang berhenti di payoff tanpa CTA tetap sah..
- [ ] Narasi tidak lompat maju-mundur membingungkan, dengan
      pengecualian janji premis (penonton akan tahu kenapa tokoh
      jadi begitu / janji krisis-reveal) dan tease perkenalan
      yang tidak membuka jasa/nasib persisnya (mis. dia yang
      nanti paling kena dampaknya) — keduanya bukan cacat
      lompat. Yang gagal: narasi menceritakan kejadian masa
      depan seolah sudah terjadi / merangkum ke depan lalu
      adegan berikutnya kembali ke tengah masa itu.
- [ ] Transisi direncanakan di naskah per pindah tempat/waktu
      saja, bukan per beat dan bukan karena emosi/situasi
      berubah: di titik perpindahan jenis + durasi ruang
      visual/jeda VO-nya tertulis di VISUAL, jeda variabel
      mengikuti perpindahan itu (dilarang satu angka rata),
      ruangnya cukup dan VO berikutnya tidak masuk sebelum
      transisi selesai; emosi/situasi berubah tidak ada jeda
      transisi, dialog/narasi jalan terus, dengan jeda
      sambungan antar segmen yang wajar tidak terlalu dekat
      (Tahap 4).
- [ ] Format beat satu pola label tetap di seluruh skrip
      teknis: hanya VISUAL / NARASI /
      DIALOG NamaKarakter (extra: DIALOG nama kelompok); tidak
      ada label karangan/varian (mis. NARASI (chat), FLASHBACK:,
      CHAT:, CTA:). Flashback penandanya di VISUAL, chat/WA/
      voice note DIALOG nama pengirimnya, CTA NARASI. Label di
      luar tiga label sah = gagal.
- [ ] Interaksi 1b + logika 1c sudah dicek ulang di QC akhir
      1d item demi item (gate cermin di checklist QC), bukan
      dipercaya dari klaim penulis: posisi/kontak/properti/
      reaksi/pemicu/keberadaan/transisi dan sebab-akibat/
      pengetahuan/bukti/motivasi rahasia/world+catatan terbukti
      di naskah final; satu item hilang/gagal = ditahan,
      direvisi, QC ulang dari awal, tidak dikirim ke user.
- [ ] Pengiriman 2 tipe: file lengkap teknis md/zip (tidak makan
      banyak bubble; wajib berisi premis 2 kalimat dan daftar
      properti yang harus bisa diinteraksi animasi — gate
      pengiriman memeriksa keduanya ada, hilang salah satu =
      gagal, ditahan dan dilengkapi dulu, tidak dikirim) +
      naskah bersih renggang bertanda baca jelas tanpa
      simbol/label teknis padat, kata terucap sama persis.
Sesudah QC 1d + checklist lolos nol cacat terukur (selera dalam batas 2 putaran): hasil skrip dikirim
2 tipe (file lengkap teknis + naskah bersih) bersama jumlah
kata terucap hasil hitungan terverifikasi (total masuk rentang
1.000–1.500 kata terucap), lalu user menyetujui skrip + interaksi + posisi. Tahap berikutnya (karakter, background, VO,
animasi) tidak dimulai sebelum gate ini lolos.

---

## Tahap 2 — Model karakter (char CAS, sama persis)

**Char-nya CAS persis, bukan terinspirasi.** Konstruksi di bawah
adalah konstruksi template CAS (`toon.ts`/`cast.ts`/`cardshade.ts`).

**Resolusi konflik identitas:** identitas antar-karakter tetap
mengikuti aturan fiksi user — muka, mata, mulut, warna kulit,
baju, dan aksesoris tiap karakter beda-beda dan orisinal, tidak
ada yang sama antar-karakter selain konstruksi bersama, tidak
ditiru dari contoh dan tidak diwariskan dari episode lain —
**kecuali** yang bertabrakan langsung dengan konstruksi char CAS.
Yang jadi konstruksi bersama CAS (sama untuk semua karakter):
bean-head, proporsi head-heights, plum ink thick-thin, stick
limbs + ink-dot hands, face library dan cara ekspresi dibangun,
billboard + card shading. Yang tetap beda orisinal per karakter
di dalam konstruksi itu: parameter bentuk kepala (seed blob),
bentuk/ukuran mata dan mulut dari face library tertutup 18
nama teknis Tahap 2a, alis,
rambut/penutup kepala, warna kulit, model+warna baju, bawahan,
alas kaki, aksesoris, tanda khas simetris. Jadi karakternya terbaca
keluarga CAS yang sama persis, tapi tidak ada dua karakter yang
identitasnya sama — dan itu wajib dibuktikan, bukan diklaim:
cek berpasangan Tahap 2b/Gate 3 membandingkan tiap pasangan
karakter penting pada rambut/penutup kepala, baju, warna, dan
tanda khas simetrisnya.

### 2a. Konstruksi char CAS (exact, dari template)

- **Kartu desain 600×1000 unit, soles di y=975**, digambar Canvas2D
  lewat Pen API `toon.ts`, dipasang sebagai billboard menghadap
  kamera di dunia 3D (`cast.ts`, skala SU = 0,00216 m/unit,
  1000 unit = 2,16 m). Resolusi gambar kartu per jarak (tier):
  <3,2 m 1800×3000, <6,5 m 1080×1800, <16 m 480×800, selebihnya
  240×400.
- **Kepala bean superellipse**: h/w **0,94**, mahkota agak runcing
  (nTop ±1,75), rahang penuh (nBot ±2,3), dagu menyempit
  (egg ±−0,12), satu sisi lebih menonjol ke arah hadap
  (asym ±0,06–0,10), tilt kecil per karakter (seed `headBlob`).
  Bukan elips sempurna simetris.
- **Outline plum ink `#241726`** (rentang terukur #201628–#2f1d28),
  **thick-thin ±3:1**, tebal di sisi bawah/bayangan menjauhi
  cahaya, tipis di atas. Garis detail dalam (alis, mulut, jahitan
  baju) ±0,4–0,9× outline.
- **Wajah**: mata berjarak **0,26 W** (W = lebar kepala), default
  mata lidded half-disc deadpan; varian dot/slit/shock dari face
  library. **Tanpa blush, tanpa catchlight/highlight mata**.
  Alis tebal tapered di ±0,20 W di atas mata, sudutnya bergerak
  per ekspresi; mulut dash pendek netral, grin/open dengan teeth
  box, O-mouth kaget, interior mulut #5a1e28. Fitur wajah geser
  0,08–0,15 W ke sisi arah hadap; hidung hanya tick kecil di
  view samping, tidak ada di depan. Shading wajah crescent
  lembut di sisi menjauhi cahaya (kulit ×[0,96,0,86,0,84]),
  nilai wajah di layar ±0,93 luma pada preset outdoor day/
  golden CAS — tidak crushed, tidak flat emissive. Angka
  ±0,93 itu bukan target semua kondisi cahaya: interior dan
  malam memakai turunan cardShade Tahap 3a (wajah lebih redup
  mengikuti sumber cahayanya, tetap terbaca, tidak menyala
  seperti siang dan tidak crushed). Warna kulit (albedo) dan
  crescent terlukis di kartu tidak diganti/dicat ulang per
  kondisi cahaya — yang berubah hanya uniform cardShade
  turunan Tahap 3a.
- **Face library tertutup 18 ekspresi, nama teknis lengkap,
  tidak ada varian karangan.** 14 ekspresi template CAS persis
  tipe `Expr` di `toon.ts`, terverifikasi dari template-nya —
  **neutral, stern, grin, laugh, whistle, nervous, shock,
  relief, relief_open, dazed, pained, smile, smile_closed,
  lick** — ditambah 4 ekspresi tambahan fiksi yang didefinisikan
  di bawah — **sad** (sedih), **touched** (terharu), **pensive**
  (merenung), **angry** (marah). Totalnya 18 dan hanya itu:
  peta ekspresi per kalimat fiksi (Tahap 5d) wajib memilih dari
  18 nama teknis ini; ekspresi di luar daftar, "varian orisinal"
  per karakter, dan nama emosi tanpa nama teknis di daftar ini
  dilarang — emosi cerita dipetakan ke nama teknis yang ada
  (peta wajibnya di Tahap 5d). Swap ekspresi instan 1 frame,
  ditutup kedip. Konstruksi 14 CAS mengikuti `FACE` template
  persis (mata [belakang, depan], alis [dalam, luar] offset u,
  + = turun, jenis mulut): neutral = lid/lid, [0, −1], dash;
  stern = lid/lid, [3, −2], frown; grin = happy/happy,
  [−3, −3], grin; laugh = squeeze/squeeze, [−4, −4], laugh;
  whistle = dash/dash, [−2, −4], o; nervous = small/small,
  [−3, 2], wave; shock = shock/shock, [−7, −6], O;
  relief = happy/happy, [−2, 1], smileWide; relief_open =
  happy/happy, [−2, 1], grin; dazed = spiral/spiral, [−3, 2],
  wave; pained = squeeze/lid, [−3, 2], teeth; smile =
  dot/dot, [0, −1], smirk; smile_closed = happy/happy,
  [0, −1], smile; lick = dot/dot, [0, −1], lick. Konstruksi
  4 tambahan fiksi dalam format yang sama persis, gaya ink
  yang sama: sad = lid/lid, alis [−3, 2] (ujung dalam naik),
  mulut frown kecil; touched = lid/lid, alis [−2, 1] (ujung
  dalam naik lembut), mulut smile kecil tertahan, garis basah
  tipis di bawah mata tanpa catchlight; pensive = lid/lid
  setengah lidded, alis [0, −1] datar, mulut dash kecil,
  tatapan (`look`) ke samping/bawah, kepala sedikit
  tunduk/miring; angry = slit/slit, alis [5, −3] (ujung dalam
  turun tajam), mulut teeth rapat. Ekspresi wajib dicek di
  frame Gate 3 dipetakan tetap ke nama teknis ini: netral =
  **neutral**, senyum = **smile**, sedih = **sad**, khawatir =
  **nervous**, kaget = **shock**, marah = **angry**, terharu =
  **touched**, merenung = **pensive**.
- **Badan bean/capsule vertikal**: torso sempit di atas tertutup
  kepala, terlebar di 60–70% tingginya, bawah membulat penuh.
  Dewasa **3,5 head-heights** (rentang 3,3–3,7), kaki **1,4 HH**,
  lebar torso ±0,80 W; anak **2,7–3,0 HH**. Build template
  persis `BUILD` di `toon.ts`, tidak ada build/skala antara
  karangan: **adult** (a 118, torso 1,1 HH, kaki 1,4 HH, lebar
  torso 0,80 W, total 3,5 HH), **stout** (a 118, torso 1,15 HH,
  kaki 1,32 HH, lebar torso 0,92 W, total 3,47 HH), **kid**
  (a 112, torso 0,85 HH, kaki 1,0 HH, lebar torso 0,72 W,
  total 2,85 HH). **Skala pasang di dunia terkunci per build:**
  adult dan stout dipasang `scale = 1`, kid dipasang
  `scale = 0,72` (persis penempatan kid CAS di `cast.ts`) —
  build saja tidak cukup, karena kartu kid tanpa skala pasang
  itu terbaca hampir setinggi dewasa. Dengan SU = 0,00216
  m/unit tinggi dunia dari sole sampai mahkota kepala (bukan
  topi/penutup kepala) terkunci: **adult ±1,68 m, stout
  ±1,66 m, kid ±0,96 m**. Karakter dewasa wajib adult/stout,
  karakter anak wajib kid; versi muda/flashback tokoh yang
  sama memakai kid + scale 0,72 dan versi dewasanya
  adult/stout + scale 1. Extra kelompok ikut kunci yang sama
  (dewasa scale 1, anak scale 0,72). Dilarang menaikkan/
  menurunkan scale karakter per shot demi framing — yang
  bergerak kamera, bukan tinggi tokohnya. Kunci ini dibuktikan
  lawan pintu/pagar di still dunia Gate 3 (lihat Tahap 3),
  bukan diklaim dari parameter saja. Leher tidak ada — kepala
  overlap torso atas.
  Shading torso gradien lit→shadow 1,0→0,55–0,66
  (×[0,64,0,66,0,74]), rim terang tipis di dalam tepi sisi
  bayangan pada sebagian desain.
- **Lengan dan kaki stick 1 garis ink per ruas**, tebal
  **±0,055 W**, mulai dari dalam sisi torso (tanpa bahu/siku
  membulat, tanpa bulatan sendi), **tangan ink-dot** ±0,11 W
  (bukan bola warna kulit), kaki stroke pendek ujung membulat
  0,15–0,25 W menunjuk keluar (depan) / ke depan (samping).
  Prop dipegang ink-dot di lengan tipis, outline prop
  0,6–1,0×. Detail baju maksimal ±5 elemen per torso (kancing
  dot 0,04–0,06 W, saku, ikat pinggang, kerah, garis) flat fill
  + garis dalam tipis.
- **Baju/aksesoris orisinal per karakter** digambar di kartu yang
  sama: model dan warna baju, bawahan macam-macam sesuai cerita
  (celana pendek/panjang/3/4, rok, kain, sarung — digambar
  mengikuti bean torso dan kaki stick, kaki muncul di bawah hem),
  penutup kepala/rambut (topi duduk rendah menutup 25–40% kepala,
  tepi bawah mengikuti tengkorak kurva senyum sag ±0,05 W, miring
  ikut kepala, brim menonjol ke sisi hadap), kacamata, alas kaki,
  aksesoris. Tanda khas wajib simetris (mis. kacamata, topi,
  penutup kepala, pola baju tengah): tanda khas asimetris satu
  sisi dilarang — tahi lalat/bekas luka satu pipi, belahan rambut
  satu sisi, anting/aksesoris satu sisi, dan sejenisnya — karena
  kartu dibalik utuh (mirror/yaw) saat karakter berbalik arah,
  tanda satu sisi itu berpindah sisi dan identitasnya terbaca
  berubah. Outfit tidak disalin dari contoh konstruksi
  template; contoh itu bukan desain yang dipakai.
- **Billboard + cahaya**: semua kartu di layer **NOINK** (tidak
  kena ink outline dunia, tidak memotong garis dunia), material
  `cardShade()` — tanpa emissive, kena tint cahaya scene, lantai
  terang di bayangan, gradien sisi ke arah sumber cahaya asli
  (kepala charGrad, torso bodyGrad), sisi jauh lavender.
  Nilai kartu preset CAS exact: day charTint [1,00, 0,94, 0,92],
  charShade 0,86, charGrad 0,07, bodyGrad 0,20, sideTint
  [0,92, 0,90, 0,96]; golden charTint [1,00, 0,78, 0,56],
  charShade 0,88, charGrad 0,10, bodyGrad 0,25, sideTint
  [0,85, 0,80, 0,95]; gain kartu CAS uGain 1,03 (charGain 1).
  Interior siang, interior lampu, dan malam outdoor memakai
  nilai turunan tertulis di Tahap 3a — dilarang memakai nilai
  day/golden apa adanya di interior/malam (wajah menyala
  seperti siang) dan dilarang mengarang nilai kartu lain di
  luar tabel turunan itu. **Golden rim inner saja** di tepi siluet sisi
  matahari (tidak pernah offset copy luar). Karakter menerima
  bayangan scene dan melempar bayangan siluet saat golden
  (`actorShadow`); siang bayangan kontak blob rapat di bawah
  kaki (inti ±0,5 di layar, biru-violet) + ekor lembut menjauhi
  matahari. Tidak ada karakter melayang tanpa bayangan kontak.
- **Gerak char CAS**: animasi on ones (berubah tiap frame saat
  bergerak, tanpa line boil, squash/stretch, smear).
  **Pengecualian fiksi tertulis:** aturan CAS "diam =
  pixel-identical, tanpa idle loop" TIDAK berlaku mutlak di
  fiksi — karakter fiksi hidup kontinu (kerja/idle/reaksi halus
  yang relevan skrip, Tahap 5c), tidak membeku menunggu giliran.
  Yang tetap dilarang dari CAS: line boil/squash/smear dan gerak
  filler karangan di luar skrip. Walk bob **3–7%** tinggi
  (template 5%), lean berayun **1–7°** sefase bob, langkah
  9–12 frame, stride planted **0,8 m** kaki stance menempel
  tanah tidak meluncur. Kedip tiap **0,5–2,3 detik**, 4 frame
  (half/shut/shut/half), plus satu kedip di tiap swap ekspresi.
  Gerakan mulut dan reaksi/swap ekspresi wajib sinkron dengan kata/suara VO-nya: target frame persis kata pemicunya, gate lolos selisih ≤2 frame (Tahap 5e), >2 frame gagal.

Cek view/ekspresi/pose di paragraf ini bukan gate terpisah
Tahap 2 dan tidak dinilai/dikirim sendiri di tahap ini:
semuanya wajib dibuktikan di frame still dunia dan dinilai
sebagai bagian Gate 3 Tahap 3 (lihat Gate 3 di bawah), untuk
tiap karakter penting. View karakter dicek langsung di frame
still dunia (depan dan samping saja sesuai kebutuhan shot episode
itu; view 3/4 dihapus dari daftar wajib — rig tidak memilikinya, dan kesan nengok/miring dibuat lewat gerak kamera, bukan view karakter 3/4). Rig billboard memakai view
depan/samping + mirror + yaw kartu (`viewOf`: samping bila cos
sudut jalan-ke-kamera <0,57), pilihan view dikunci per camera
key (`keyEnd`) supaya tidak pop di tengah glide. Ekspresi wajib
dicek di frame dengan nama teknisnya: netral (`neutral`),
senyum (`smile`), sedih (`sad`), khawatir (`nervous`), kaget
(`shock`), marah (`angry`), terharu (`touched`), merenung
(`pensive`) — peta tetap face library Tahap 2a, bukan nama
emosi bebas. Pose wajib dicek di frame untuk karakter orang:
berdiri, jalan, duduk, jongkok, menunjuk, dekap. Untuk
karakter benda/hewan pose wajibnya padanan Tahap 2b-1
(diam/berdiri di tempatnya, bergerak sesuai cara gerak
tertulisnya, aksi khas skripnya), bukan pose manusia
dipaksakan.
**Telapak terbuka dihapus dari pose wajib:** tangan rig CAS
hanya ink-dot ±0,11 W tanpa telapak/jari, jadi telapak
terbuka tidak bisa dibuat rig ini dan tidak dituntut gate;
gestur berhenti/menolak ditunjukkan lengan terangkat dengan
ink-dot di ujungnya, bukan telapak/jari karangan.
**Konstruksi pose dari rig CAS (`toon.ts`), bukan rig lain:**
- Duduk: view depan mode `sit` persis template — torsoBot
  turun ke sole −0,2 HH, kaki stick pinggul→lutut keluar
  (±36u, +0,2 HH)→kaki di sole, lengan turun di sisi torso
  ink-dot di torsoBot +0,04 HH, duduk di permukaan item
  (kursi/bangku/lantai) dengan bayangan kontak di permukaan
  itu. View samping memakai geometri kaki duduk `swing`:
  pinggul di permukaan duduk, paha stick maju mendatar
  (±0,98×l1), betis turun dari lutut ke kaki (IK dua ruas
  l1=l2), kaki stroke ke depan; lengan hang/push template
  sesuai aksi skrip, bukan memegang penopang yang tidak ada
  di skrip.
- Jongkok: varian kartu konstruksi sama — pinggul diturunkan
  mendekati tumit (di bawah hipY `push` 0,87×legLen), kedua
  kaki tetap menempel tanah (sole), lutut menekuk keluar
  (depan) / maju (samping, IK dua ruas l1=l2 lutut ke
  depan), torso bean miring ke depan (lean searah hadap,
  dari rotasi pinggul template), lengan stick turun ke
  depan/sisi ink-dot dekat lutut/tanah sesuai aksi skrip.
  Tidak ada bulatan sendi/siku/lutut membulat; kaki tidak
  melayang dan bayangan kontak tetap di bawah kaki.
- Menunjuk: lengan stick 5,2u lurus/diagonal ke arah
  target dengan ink-dot 5,5u di ujungnya persis di garis
  arah target (view samping: lengan `push`/`hand` target
  template; view depan: lengan depan `front:true` ke arah
  target), lengan lain hang template. Tidak ada jari
  penunjuk karangan — arah lengan + ink-dot yang menunjuk,
  dan targetnya wajib terlihat di frame yang sama.
- Dekap: kedua lengan stick digambar di depan torso
  (`front:true`, urutan gambar lengan depan template),
  menyilang/memeluk dada atau benda yang didekap, ink-dot
  tangan di sisi berlawanan dada/benda itu; torso/kepala
  bean tidak berubah konstruksinya. View samping: lengan
  dekat melingkar di depan torso ke benda/dada, lengan jauh
  lebih gelap (farArm) di belakangnya. Benda yang didekap
  tetap objek terpisah yang dipegang ink-dot, bukan nempel
  di kartu.
Pose di luar template hanya varian kartu dengan konstruksi
di atas — stick 0,055 W, ink-dot, bean torso/kepala, urutan
gambar dan warna lengan/kaki template — bukan rig lain,
bukan telapak/jari/sendi karangan. Satu
view/ekspresi/pose wajib yang hilang, tidak terbaca di frame,
atau menyimpang dari konstruksi CAS = Gate 3 gagal: still
ditahan, diperbaiki, lalu still dan ceknya diulang dari awal
dalam batch yang sama; klaim dari kode/parameter tanpa bukti
frame still dunia tidak meloloskan cek ini.

### 2b. Identitas orisinal per karakter

Muka tiap karakter beda (parameter blob kepala, bentuk mata,
alis, mulut, telinga/tanda khas simetris, rambut/penutup kepala), warna
kulit tiap karakter beda (konsisten muka, tangan ink-dot tetap
ink, dan bagian kulit lain di semua POV), baju/aksesoris
orisinal dari peran dan skrip episode itu, tidak diseragamkan
antar-karakter dan tidak diwariskan dari episode lain.
**Tanda khas asimetris dilarang, tanda khas wajib simetris:**
rig membalik kartu utuh (mirror/yaw) saat karakter berbalik
arah, jadi tanda satu sisi (tahi lalat/bekas luka satu pipi,
belahan rambut satu sisi, anting/aksesoris satu sisi) berpindah
sisi dan identitas karakter terbaca berubah. Pembeda identitas
dipakai yang simetris dan tidak berubah oleh mirror (kacamata,
topi/penutup kepala, bentuk/warna rambut tanpa belahan satu
sisi, pola baju tengah, aksesoris berpasangan/tengah).
**Cek identitas berpasangan (terukur, wajib):** identitas beda
tidak cukup diklaim per karakter — tiap pasangan karakter
penting wajib dibandingkan satu-satu (4 karakter = 6 pasangan,
7 karakter = 21 pasangan; extra kelompok generik tidak ikut,
karena tidak punya identitas individu). Tiap pasangan dicek
pada empat sumbu, dan pasangan itu hanya lolos bila keempatnya
terbaca beda di frame still dunia:
1. **Rambut/penutup kepala** — bentuk dan/atau warna beda
   terbaca (untuk benda/hewan: bentuk/siluet kepala atau
   bagian atasnya beda terbaca).
2. **Baju** — model dan/atau warna baju beda terbaca (untuk
   benda/hewan: pola/penutup permukaan utamanya beda terbaca;
   benda/hewan tanpa baju manusia tidak dipaksa berbaju).
3. **Warna** — warna kulit beda (orang) atau warna utama
   tubuh/sampul/bulu beda (benda/hewan).
4. **Tanda khas simetris** — jenis, bentuk, dan/atau warna
   tanda khas simetrisnya beda; dua karakter sama-sama tanpa
   tanda khas bukan pembeda dan tidak meloloskan sumbu ini.
Satu sumbu saja sama pada satu pasangan = pasangan itu gagal:
salah satu karakternya didesain ulang pada sumbu itu, still
diulang, dan **seluruh pasangan dicek ulang dari awal** (desain
baru bisa bertabrakan dengan karakter ketiga), bukan hanya
pasangan yang gagal. Hasilnya wajib berupa tabel cek identitas
berpasangan di `qc-v<N>/` tiap putaran Gate 3: tiap pasangan,
nilai keempat sumbu kedua karakter, still/frame buktinya, dan
verdict lolos/gagal per pasangan. Tabel tidak lengkap, pasangan
yang terlewat, atau verdict tanpa bukti frame = gate belum
lolos; klaim dari parameter kode saja tidak meloloskan.
Karakter penting orang selain tokoh utama konstruksi CAS-nya
sama persis, dibedakan proporsi usia/tinggi terkunci Tahap 2a
(adult/stout scale 1, kid scale 0,72),
identitas di atas, dan desain orisinal masing-masing. Taksonominya hanya karakter
penting (4-7, termasuk tokoh utama dan karakter benda/hewan
bernama/berperan) dan extra kelompok generik tanpa nama/
perkenalan/model individu — tidak ada kategori karakter lain
di antara keduanya. Setiap karakter penting (4-7 dari Tahap 1) dibangun langsung
sebagai kode cast episode itu (parameter Outfit/identitas di
`toon.ts`/`cast.ts`/`cardshade.ts` di
`src/videos/<episode>/` proyek Remotion CAS), persis cara CAS
asli. **Kode episode Remotion itu satu-satunya sumber cast:**
tidak ada folder `cast/` atau salinan parameter
Outfit/identitas karakter di folder episode — parameter yang
sama ditulis di dua tempat dilarang, karena dua sumber cast
pasti menyimpang; yang dirujuk gate/render selalu kode
`src/videos/<episode>/` yang terkunci versinya (Prinsip 9):
tidak ada tahap sheet karakter dan tidak ada persetujuan model
terpisah. Karakter pertama kali terlihat user di still dunia
Tahap 3 / hasil render full animasi Tahap 5, sama persis dengan
yang muncul di video. Extra kelompok tidak dibuatkan model individu dan tidak
punya identitas orisinal per orang: cukup figur kelompok generik
konstruksi CAS untuk situasi, dialognya sangat-sangat ringkas.

### 2b-1. Model karakter benda/hewan (karakter penting bukan orang)

Karakter benda/hewan yang bernama/berdialog/berperan adalah
karakter penting penuh (Tahap 1) dan wajib dibangun modelnya
di Tahap 2 ini, bukan diperlakukan sebagai properti latar dan
bukan extra. Modelnya memakai konstruksi kartu CAS yang sama
— kartu billboard menghadap kamera di dunia 3D, layer NOINK,
material `cardShade()` kena tint cahaya scene, plum ink
thick-thin, bayangan kontak di permukaan kontaknya, kedip dan
swap ekspresi instan 1 frame ditutup kedip, mulut bergerak
sinkron dialognya dalam toleransi ≤2 frame (5e) — tetapi bentuk badannya
adalah benda/hewan itu sendiri, terbaca jelas sebagai benda/
hewan apa, bukan dipaksa bean-head + torso manusia + kaki
stick manusia:

- **Benda (mis. buku bicara):** siluet benda itu digambar di
  kartu yang sama (sampul + halaman + punggung buku terbaca),
  wajah dari face library yang sama diletakkan di permukaan
  benda yang menghadap kamera (mata/alis/mulut, ekspresi nama teknis face library: `neutral`/`smile`/`sad`/
  `nervous`/`shock`/`angry`/`touched`/`pensive`),
  identitas orisinal simetris (warna sampul, pola tengah,
  penanda berpasangan/tengah — tanda satu sisi dilarang,
  mirror membaliknya). Benda bergerak hanya dengan cara yang
  konsisten dengan world/catatan user dan tertulis di skrip
  (dipegang/dibuka tokoh, melompat, membuka halaman sendiri
  bila world-nya begitu); tidak melayang tanpa sebab tertulis
  dan bayangan kontaknya mengikuti permukaan tempatnya.
- **Hewan:** siluet hewan itu digambar di kartu yang sama
  (bentuk badan/kepala/telinga/ekor terbaca sebagai hewan
  apa), wajah face library sama di kepalanya, warna/pola
  orisinal simetris, kaki/anggota gerak sesuai hewan itu
  dengan garis ink yang sama (bukan kaki stick manusia di
  bawah torso bean). Berdiri/duduk/berjalan/berlari mengikuti
  anatomi hewan itu dan aksi skrip, grounded dengan bayangan
  kontak; tidak diberi baju manusia kecuali skrip/world
  memang menuliskannya.
- **View/ekspresi/pose benda/hewan:** view depan dan samping
  saja sesuai kebutuhan shot (view 3/4 bukan wajib, nengok
  lewat kamera; mirror/yaw kartu sama seperti karakter
  orang), ekspresi wajib sama dengan nama teknisnya (`neutral`,
  `smile`, `sad`, `nervous`, `shock`, `angry`, `touched`,
  `pensive`) terbukti di
  frame still dunia Gate 3. Pose wajibnya padanan yang masuk
  akal untuk bentuknya, bukan pose manusia dipaksakan: diam/
  berdiri di tempatnya, bergerak/berpindah sesuai cara gerak
  tertulisnya, dan aksi khas skripnya (buku membuka halaman,
  hewan duduk/menoleh ke pembicara) — pose duduk/jongkok/
  menunjuk/dekap manusia tidak dituntut dari benda/hewan
  yang bentuknya tidak memilikinya. Arah pandang dan reaksinya mengikuti instruksi `VISUAL`/peta aksi;
  menoleh ke pembicara hanya bila memang ditulis. Bila ada dialog, mulut
  sinkron kata terucap dalam toleransi ≤2 frame Tahap 5e, sama seperti karakter orang.
- Benda/hewan tanpa nama dan tanpa peran tetap properti/
  extra biasa di Tahap 3, tidak dibangun model karakter di
  sini; begitu bernama/berdialog/berperan berpengaruh, ia
  karakter penting, modelnya wajib di tahap ini, ikut
  hitungan 4-7, dan dinilai di still dunia Gate 3 satu batch
  sama background seperti karakter penting lain.

### 2c. Rig karakter di Remotion

Tidak ada tahap rig terpisah: karakter episode langsung dibangun
di atas `toon.ts`/`cast.ts`/`cardshade.ts` hasil salinan template
di `src/videos/<episode>/` (Kebutuhan teknis), dengan
Outfit/parameter orisinal karakter episode itu — itu
satu-satunya sumber cast, tidak ada folder `cast/`/salinan
parameter karakter di folder episode. Tidak ada verifikasi/gate karakter terpisah di tahap ini:
karakter baru dinilai di still dunia Tahap 3, satu batch sama
background, dan penilaiannya masuk Gate 3 (lihat di bawah).

**Tidak ada gate karakter terpisah.** Tahap 2 hanya membangun
kode cast karakter; karakter tidak dinilai, tidak dikirim, dan
tidak dimintakan persetujuan sendiri di tahap ini. Penilaian
karakter (konstruksi char sama persis CAS, identitas
antar-karakter beda orisinal, view/ekspresi/pose, skor
characters) dilakukan di still dunia Tahap 3, satu batch sama
background, sebagai bagian Gate 3 di bawah.


## Tahap 3 — Dunia 3D painted CAS, item bisa diinteraksi

**Art style-nya CAS persis, bukan terinspirasi:** karakter kartu
2D flat di dunia 3D toon painted, ink outline hitam tipis di
geometri 3D, tekstur hand-painted, warna saturated, DOF lembut,
key hangat + bayangan biru/ungu. Dunia CAS ini digambar kode
three.js, bukan background AI. **Batasnya tegas:** set
lokasi dan item skrip code-drawn seluruhnya; prop Kenney
dan model eksternal lain cuma latar di luar daftar properti
skrip yang tidak dipakai tokoh dan tidak menentukan
set/lokasi (foreground framing prop CAS termasuk latar
framing itu). Model eksternal tidak pernah jadi set, item
skrip, atau badan tetap item skrip/artikulasi.

**Aturan item background (satu aturan):** item yang dipakai
tokoh wajib bisa diinteraksi — objek 3D terpisah dengan
state-nya, digerakkan karakter mengikuti aksi yang tertulis di
skrip, bukan dekorasi nempel. **Item yang dibuka/ditutup/
digeser/diputar/ditekan tokoh wajib berartikulasi beneran:**
daun pintu/jendela, tutup kotak/buku, laci, keran, tombol/
switch, dan sejenisnya dibangun minimal dua bagian — badan/
rangka tetapnya dan **bagian bergeraknya sebagai mesh/group
terpisah** dengan pivot/poros di engsel, rel geser, atau titik
tekan sebenarnya, state buka/tutupnya (sudut, jarak geser,
atau posisi tekan) tertulis dan digerakkan tokoh dengan
kontak tangan di bagian bergerak itu. **Model eksternal/GLB tidak bisa jadi item skrip sama
sekali** — termasuk prop Kenney, dan bukan cuma soal
artikulasi: item skrip wajib code-drawn seluruhnya, badan
tetap dan bagian bergeraknya sama-sama mesh/group
code-drawn terpisah menempel di pivot itu. GLB/model
eksternal hanya boleh jadi item latar yang tidak dipakai
tokoh, tidak diartikulasi, dan tidak menentukan set/lokasi. Dilarang memalsukan buka-tutup dengan menukar dua model
utuh (swap), menggeser/memutar/men-scale seluruh item,
fade, atau mengganti tekstur/gambar permukaannya.
Kendaraan/properti bergerak
diambil-digunakan-diparkir bila skrip memakainya, alat hitung
dibuka/dihitung bila dipakai, papan nama terbaca penuh dan
tidak tertutup karakter. **Daftar properti yang harus bisa
diinteraksi animasi di `SCRIPT.md` adalah daftar wajib dunia:**
tiap item di daftar itu wajib dibangun dan ada di
lokasi/adegan tempat skrip memakainya — tidak boleh hilang,
tidak boleh dihapus dari set (termasuk lewat sight-line
culling), dan tidak boleh diganti item mirip/dekorasi nempel.
Kelengkapannya diperiksa satu-satu di Gate 3 (tabel
kelengkapan properti di `qc-v<N>/`), bukan hanya mengaudit
item yang kebetulan sudah ada di set. Item latar di luar
daftar properti skrip yang tidak dipakai tokoh boleh
dihapus dari set, tidak wajib dibangun; bila dipertahankan
sebagai latar, tetap objek terpisah yang terbaca dan grounded.
Foreground framing prop CAS bukan properti skrip dan tidak
mengisi kelengkapan daftar properti. Layout volume/POV 3D beneran: bangunan
punya plinth/cornice/sill/hood/door-step/chimney relief 3D.
**Grounding berlaku untuk semua item yang tampil di set**
(item daftar properti, item yang dipakai tokoh, item latar
yang dipertahankan, dan foreground framing prop): badan
tetapnya menempel permukaan kontaknya dengan bayangan kontak
di permukaan itu dan penopang/pengikatnya terlihat masuk
akal. Bagian bergerak item artikulasi grounded lewat
engsel/rel/pengikatnya ke badan tetap — saat terbuka/
tergeser ia tetap terhubung di pivotnya, tidak melayang lepas
dari badannya, dan bayangan kontak badan tetapnya tidak
hilang. Item yang sedang dipegang tokoh grounded lewat
kontak tangan tokoh yang memegangnya, bukan dituntut
menempel tanah selama dipegang; begitu diletakkan/diparkir
ia kembali menempel permukaan akhirnya dengan bayangan
kontak. (Diaudit fail-hard di Gate 3 tahap ini; satu temuan
still ditahan.)
**Skala karakter dikunci lawan pintu dan pagar di still
dunia, bukan "proporsional" menurut kesan:** tinggi dunia
karakter terkunci Tahap 2a (adult ±1,68 m dan stout ±1,66 m
pada scale 1, kid ±0,96 m pada scale 0,72; diukur sole sampai
mahkota kepala, bukan topi/penutup kepala). Referensi ukurnya
tetap: **pintu orang tinggi bukaan/daunnya 2,1 m** (persis
`facadeHD` CAS; hood di atasnya bukan tinggi pintu) dan
**pagar/railing pembatas orang rel atasnya 1,08 m, tiangnya
1,12 m** (persis railing CAS). Rasio tinggi karakter lawan
referensi yang wajib terbaca di still bukti skala: lawan
pintu adult 0,76–0,84, stout 0,75–0,83, kid 0,43–0,48; lawan
rel atas pagar adult 1,47–1,63, stout 1,46–1,62, kid
0,84–0,93. Artinya anak tidak pernah terbaca setinggi pintu
dan dewasa tidak pernah terbaca lebih pendek dari pagar
pembatas. Bila skrip/world memang menulis pagar/gerbang yang
bukan pembatas standar (mis. pagar tinggi), tinggi referensi
itu wajib dinyatakan di tabel cek skala dan rasio wajibnya
dihitung dari tinggi dunia karakter terkunci lawan tinggi
referensi yang dinyatakan itu — skala karakternya yang tidak
boleh berubah mengikuti pagar. Karakter benda/hewan tidak
dipaksa setinggi orang: tinggi dunianya dikunci dari ukuran
benda/hewan itu menurut skrip/world, dicatat di tabel yang
sama, dan dicek lawan pintu/pagar yang sama bila tampil
sebidang; benda yang dipegang tidak dibesarkan jadi setinggi
tokohnya.
**Bukti interaksi wajib sebelum animasi — urutan ambil → pakai →
parkir:** still diam saja, dan still kedua yang cuma menunjukkan
item sudah bergerak/berubah state dari still pertama, tidak cukup
membuktikan interaksi penuhnya bisa dianimasikan. Tiap item yang
dipakai/digerakkan tokoh wajib dibuktikan urutan interaksi
penuhnya mengikuti aksi di skrip, lewat rangkaian still berurutan
**ambil → pakai → parkir** (minimal 3 still per item; still scene
kunci boleh mengisi salah satu langkah bila frame-nya memang
memenuhi langkah itu, still ditambah bila belum):
- **Ambil:** item di posisi awalnya menurut skrip, tokoh yang
  memakainya menjangkau dan ink-dot tangannya kontak di titik
  pegang yang masuk akal, item mulai terangkat/terbuka/bergerak
  dari posisi awal itu — bukan item yang tiba-tiba sudah di tangan.
- **Pakai:** item dipakai sesuai aksi skrip pada posisi/state
  pakainya, kontak tangan tokoh tetap terbaca selama pemakaian
  yang memang dipegang, dan jalur gerak dari posisi awal ke posisi
  pakai terbaca masuk akal (arah dan ketinggian nyambung, tidak
  menembus tokoh/item lain, state berubah terbaca bila skrip
  mengubahnya).
- **Parkir:** item diletakkan/diparkir/ditutup di posisi akhir
  menurut skrip, tangan tokoh melepas atau sudah lepas, item
  grounded dengan bayangan kontak di permukaan akhirnya — bukan
  berhenti melayang atau hilang dari set.
Rangkaian itu wajib tokoh yang sama dan urutannya tidak boleh
dibalik atau dilompati; item bergerak sendiri tanpa digerakkan
tokoh bukan bukti. Item yang tidak diangkat memakai padanan urutan
yang sama: pintu/laci tertutup dengan tangan di gagang → terbuka
dipakai → ditutup kembali; kendaraan diambil/dinaiki → dijalankan
→ diparkir; alat hitung diambil/dibuka → dihitung → ditutup/
diletakkan. Item yang menurut skrip hanya dibaca/dilihat dan tidak
digerakkan (papan nama, tulisan, foto) tidak dituntut still
bergerak ambil–pakai–parkir; buktinya still item itu terbaca penuh
tidak tertutup tokoh, dengan tokoh menghadap/membacanya — begitu
skrip menggerakkannya, urutan penuh di atas berlaku. Bukti ini
dipetakan per item di tabel kelengkapan properti `qc-v<N>/` (still
ambil, pakai, dan parkirnya, atau still terbaca penuh untuk item
hanya-dibaca); satu langkah hilang, kontak tangan putus, jalur
gerak tidak masuk akal, urutan salah, atau parkir tidak grounded =
Gate 3 gagal. Bukti ini bagian Gate 3 di bawah.

### 3a. Nilai art CAS exact (final look values template)

- **Light preset day:** matahari camera-relative dan frozen per
  shot, az 75 / el 48, lit [1.58, 1.5, 1.33], shade
  [0.30, 0.29, 0.36], lift [0.05, 0.06, 0.11] (tint dingin hanya
  di shade), sky top #3e7fd2 → horizon #b8d0ec, fog = warna
  horizon 25→300 m, uSat 1.08, haze biru ±15% lewat 60 m.
  Sky stops LOOK day: #b8d0ec/#9cbfea/#6a9fe0/#4f8cdb/#3373cc
  di elevasi 0/3/8/16/40°.
- **Light preset golden:** az 6 / el 7 (backlit matahari rendah),
  key ke #FFB36B ×1.5 (lit [1.5, 0.68, 0.24]), shade violet-blue
  [0.15, 0.15, 0.30] (fasad ±#444380, tidak pernah cokelat),
  sky #ffc47c → #8a6f8a, fog peach hanya lewat 50 m
  (fogFar 380), sun disc #ffcf9e + bloom, contact blob +
  bayangan kartu asli. Sky stops golden:
  #ffc47c/#f7ae78/#e8967c/#c4848e/#8a6f8a di 0/4/10/20/40°.
  **Senja memakai preset golden ini persis, bukan turunan
  interior/malam dan bukan preset karangan baru:** selama
  matahari rendah/langitnya masih golden (sky stops, key
  `#FFB36B`, shade violet-blue, dan cardShade golden di atas),
  shot senja outdoor dinilai sebagai golden (target ≥6,
  side-by-side lawan frame referensi CAS). Begitu langitnya
  sudah gelap dan key golden tidak lagi jadi sumber dominan,
  shot itu bukan senja lagi: outdoor memakai turunan malam
  outdoor, interior memakai turunan interior lampu/malam di
  bawah. Satu shot hanya satu kondisi dominan yang dinyatakan
  di daftar scene kunci; dilarang mencampur nilai golden dan
  turunan malam dalam satu shot demi meloloskan dua kategori.
  Malam dan interior lampu mengikuti aturan turunan
  interior/malam di bawah.
- **Turunan interior & malam (dinyatakan terang-terangan):**
  nilai exact CAS di atas hanya preset outdoor day dan golden;
  CAS tidak memberi preset interior/malam final yang sama
  terkuncinya. Interior dan malam di fiksi **bukan gaya baru
  dan bukan palet karangan terpisah** — diturunkan dari nilai
  CAS outdoor siang yang sama. Yang tidak diganti: albedo/
  paint, two-tone `shade.ts`, ink, DOF, post chain, dan grade
  dasar. Yang disesuaikan hanya sumber cahaya scene serta
  intensitas/warna lit/shade/lift/fog mengikuti sumber itu.
  - **Interior siang:** key datang dari jendela/pintu terbuka
    yang terlihat di scene, arah dan tint dinginnya turunan
    preset day; shade dingin day jadi basis area tak kena key.
    Area jauh dari bukaan turun intensitasnya, bukan ganti
    palet dan bukan cokelat datar.
  - **Interior lampu (termasuk interior malam berlampu):** key
    hangat lokal dari lampu yang terlihat/terbaca posisinya di
    scene, warnanya turunan key golden `#FFB36B`; area tak kena
    lampu memakai shade violet-blue golden sebagai basis.
    Cahaya tidak boleh datang dari sumber tak terlihat. Di
    interior malam, jendela/bukaan yang tampil wajib terbaca
    malam (biru gelap turunan malam, bukan langit siang/golden)
    kecuali sumber luar yang terlihat memang meneranginya.
  - **Interior malam tanpa lampu:** hanya cahaya malam dari
    jendela/pintu terbuka yang terlihat; basisnya turunan malam
    outdoor di bawah (dingin redup, bukan hitam crushed),
    aksen hangat hanya dari sumber terlihat. Kondisi ini
    dinyatakan eksplisit di daftar scene kunci supaya tidak
    dinilai sebagai interior lampu yang lampunya tidak ada.
  - **Interior senja:** sumber dominannya yang menentukan —
    cahaya senja dari jendela/pintu terbuka yang dominan
    memakai nilai golden; lampu ruangan yang dominan memakai
    turunan interior lampu. Satu set nilai saja per shot,
    dinyatakan di daftar scene kunci.
  - **Malam outdoor:** shade/lift dingin day digelapkan dan
    diturunkan intensitasnya, sky/fog turunan horizon day
    digelapkan ke biru malam — bukan hitam crushed. Aksen
    hangat hanya dari lampu/jendela/sumber lain yang terlihat,
    turunan golden.
  - **Turunan cardShade wajah/kulit (wajib, nilai tertulis):**
    karakter menerima pola cahaya turunan itu lewat cardShade
    yang sama, bukan emissive tempelan, dengan uniform kartu
    turunan berikut — diturunkan dari nilai day/golden exact
    Tahap 2a, bukan palet karangan terpisah. Warna kulit
    (albedo) dan crescent terlukis ×[0,96,0,86,0,84] di kartu
    tidak diganti/dicat ulang per kondisi; yang berubah hanya
    uniform ini. `charGain` adalah pengali gain kartu CAS:
    uGain efektif = 1,03 × charGain, disinkronkan world.ts
    dari preset seperti uniform CHAR lain; day/golden
    charGain = 1 (CAS exact, tidak berubah).
    - **Interior siang** (turunan day, key jendela/pintu):
      charTint [0,96, 0,98, 1,00] (lebih dingin dari day),
      charShade 0,84, charGrad 0,08, bodyGrad 0,22, sideTint
      [0,90, 0,91, 0,98], charGain 0,95.
    - **Interior lampu** (turunan golden, key lampu terlihat):
      charTint [1,00, 0,84, 0,66] (hangat, tidak seekstrem
      golden sunset [1,00, 0,78, 0,56]), charShade 0,85,
      charGrad 0,09, bodyGrad 0,24, sideTint [0,87, 0,84,
      0,96], charGain 0,92. Rim hangat inner hanya di tepi
      sisi lampu yang terlihat itu, bukan rim matahari.
    - **Malam outdoor dan interior malam tanpa lampu**
      (turunan shade dingin day digelapkan):
      charTint [0,82, 0,88, 1,00] (biru malam), charShade
      0,82, charGrad 0,06, bodyGrad 0,18, sideTint [0,84,
      0,86, 0,98], charGain 0,80. Tokoh yang berada di kolam
      cahaya lampu/jendela hangat yang terlihat memakai nilai
      interior lampu untuk shot itu; dilarang mencampur dua
      set nilai kartu dalam satu shot dan dilarang aksen
      hangat tanpa sumber terlihat. Senja memakai nilai
      golden persis selama langitnya masih golden (lihat
      preset golden di atas); sesudah langit gelap, nilai
      malam ini yang berlaku.
    - **Wajah tetap terbaca (terukur di still Gate 3):** median
      luma area kulit wajah sisi kena cahaya, diukur di frame
      still (tanpa ink, rambut/penutup kepala, dan fitur),
      wajib dalam rentang terhadap median luma wajah karakter
      yang sama pada preset day: interior siang 0,90–0,97×,
      interior lampu (termasuk interior malam berlampu)
      0,85–0,94×, malam outdoor dan interior malam tanpa
      lampu 0,72–0,85×.
      Di atas rentang = wajah menyala seperti siang; di bawah
      rentang = wajah terlalu gelap/crushed; dua-duanya temuan
      Gate 3. Median sisi crescent/bayangan wajah ≥0,70×
      median sisi kena cahaya (interior) dan ≥0,65× (malam),
      fitur ink mata/alis/mulut tetap kontras terbaca lawan
      kulitnya, dan piksel kulit wajah yang clipped (≥0,99
      atau ≤0,05 luma) <2% area kulit wajah. Warna kulit
      tidak boleh bergeser jadi abu/cokelat datar: tint di
      atas hanya menggeser hue mengikuti sumber cahaya,
      identitas warna kulit antar-karakter tetap beda terbaca
      di interior/malam sama seperti di day.
    Dilarang: filter gelap merata di atas preset day sebagai
    pengganti turunan ini, hitam crushed, cokelat datar,
    sumber cahaya tak terlihat, emissive wajah, dan mencat
    ulang warna kulit per kondisi cahaya.
  - **Penilaian interior/malam lawan tabel turunan ini, bukan
    lawan frame outdoor CAS:** CAS tidak punya frame interior/
    malam pembanding, jadi side-by-side warna interior/malam
    lawan frame referensi outdoor CAS dilarang dijadikan
    patokan lulus/gagal. Pembandingnya tabel berikut, ditambah
    elemen gaya yang memang sama persis CAS (paint/albedo,
    two-tone, ink, DOF, post chain, konstruksi karakter):

    | Kondisi shot | Nilai cahaya + cardShade | Kategori warna | Pembanding |
    |---|---|---|---|
    | Day outdoor | preset day exact | colour day ≥7 | side-by-side frame CAS |
    | Golden / senja outdoor | preset golden exact | golden ≥6 | side-by-side frame CAS |
    | Interior siang | turunan interior siang | colour interior/malam ≥5 | tabel turunan ini |
    | Interior lampu, termasuk interior malam berlampu | turunan interior lampu | colour interior/malam ≥5 | tabel turunan ini |
    | Interior malam tanpa lampu, malam outdoor | turunan malam | colour interior/malam ≥5 | tabel turunan ini |
    | Interior senja | golden bila cahaya jendela senja dominan; interior lampu bila lampu dominan | golden ≥6 atau colour interior/malam ≥5 mengikuti sumber dominan itu | frame CAS untuk golden; tabel turunan untuk interior lampu |

    Lighting ≥6 berlaku semua kondisi; ink/textures
    targetnya tidak berubah; characters/depth dinilai
    side-by-side lawan contoh Bridge CAS asli, bukan angka
    mutlak, dan batas rig CAS (ink-dot tanpa jari, billboard
    flat, jongkok terbatas rig) bukan temuan,
    dan composition ≥7 adalah komposisi final Gate 5/8 saja
    (tidak dinilai di still dunia Gate 3). Shot interior/malam tidak dipaksa skor
    colour day/golden dan tidak dituntut sama terang/sama
    warna dengan frame outdoor CAS; sebaliknya shot
    interior/malam juga tidak lolos hanya karena mirip frame
    outdoor — ia lolos hanya bila sumber cahayanya terlihat
    dan masuk akal, nilai turunan + cardShade tabel ini
    dipakai, tidak crushed dan tidak cokelat datar, geometri
    interior di bawah terbukti, dan wajah/kulit tiap karakter
    penting yang tampil median luma-nya dalam rentang terbaca
    kondisinya — wajah menyala seperti siang atau terlalu
    gelap/crushed adalah temuan, bukan selera. Kondisi cahaya
    tiap scene kunci wajib dinyatakan di daftar scene kunci
    dan tabel cek wajah `qc-v<N>/`; kondisi tidak dinyatakan,
    dua set nilai dicampur dalam satu shot, atau shot dinilai
    lawan pembanding yang salah (interior/malam lawan warna
    frame outdoor, senja lawan turunan malam) = gate belum
    lolos.
- **Geometri interior (wajib, interior bukan cuma cahaya):**
  ruangan interior dibangun sebagai ruang 3D beneran, bukan
  backdrop datar satu bidang di belakang karakter dan bukan
  fasad outdoor yang cahayanya digelapkan. Tiap lokasi
  interior wajib terbukti di still scene kuncinya:
  - **Kulit ruang:** lantai sebagai bidang kontak tempat
    karakter/item grounded dengan bayangan kontak; dinding
    belakang dan minimal satu dinding samping/return wall
    yang membentuk sudut ruangan terbaca; batas atas ruangan
    terbaca bila framing memuatnya (plafon, balok, atau
    pertemuan dinding–plafon), bukan dinding yang memanjang
    tanpa akhir ke atas. Dinding sisi kamera boleh dihilangkan
    sebagai cutaway supaya kamera bisa melihat ke dalam,
    tetapi sudut dan kedalaman ruang sisanya tetap terbaca —
    cutaway bukan alasan ruangan jadi satu bidang datar.
  - **Skala ruang lawan karakter terkunci Tahap 2a/3:** pintu
    orang bukaan/daun 2,1 m; tinggi plafon ruangan biasa
    2,7–3,4 m dari lantai (ruang yang menurut skrip/world
    memang lebih tinggi/rendah dinyatakan tingginya di tabel
    cek skala, skala karakter tidak berubah mengikutinya);
    ambang bawah jendela orang 0,9–1,1 m dari lantai kecuali
    jendela yang skrip/world nyatakan lain; lebar bukaan
    pintu/jalur jalan tokoh cukup dilewati karakter tanpa
    menembus kusen/perabot. Anak tidak terbaca setinggi pintu
    dan dewasa tidak terbaca mepet plafon ruangan biasa.
  - **Bukaan dan relief:** pintu/jendela punya kusen, reveal/
    ketebalan dinding terbaca di tepian bukaan, sill/hood/
    trim relief 3D seperti fasad CAS, bukan lubang flat
    bertekstur; daun pintu/jendela yang dibuka tokoh adalah
    bagian bergerak terpisah berpivot (aturan item artikulasi
    di atas). Sumber cahaya interior siang/senja adalah
    jendela/pintu terbuka yang geometrinya terlihat itu;
    sumber interior lampu adalah lampu yang terlihat
    posisinya di ruang (gantung/dinding/meja), bukan titik
    cahaya tak terlihat.
  - **Kedalaman dan layout:** ruangan punya lapisan depan–
    tengah–belakang yang terbaca (ambang/kusen/perabot depan
    yang tidak menutup wajah, area aksi tokoh, dinding/
    bukaan belakang), jalur gerak tokoh antar-posisi di
    ruangan itu bebas tabrakan, dan item daftar properti
    berada di posisi pakainya di dalam ruang itu, grounded
    di lantai/perabotnya — bukan menempel di dinding latar.
    Dinding tidak nempel tepat di belakang karakter sampai
    bayangan/kontak dan ruang geraknya hilang.
  - **Material:** dinding/lantai/plafon memakai paint/albedo
    dan two-tone CAS yang sama (tekstur painted, seam/jitter
    anti-tiling 3a), bukan bidang warna polos karangan dan
    bukan palet interior terpisah; yang membedakan interior
    dari outdoor adalah geometri ruang + sumber cahaya
    turunannya, bukan gaya gambar baru.
  Interior yang cuma backdrop datar, tanpa dinding samping/
  sudut, tanpa lantai kontak, tanpa bukaan/sumber cahaya
  terlihat, skala pintu/plafonnya salah lawan karakter, atau
  layout-nya tidak menyisakan jalur gerak tokoh = satu temuan
  = Gate 3 gagal, still ditahan dan geometrinya diperbaiki —
  skor warna/lighting yang lolos tidak menutupi geometri
  interior yang kosong.
- **Efek gambar mengikuti tempat dan waktu, wajib bersumber
  terlihat (simetris, tanpa kecuali):** efek outdoor CAS
  (debu/daun/kelopak beterbangan, kilau matahari, haze/fog
  jarak, sun disc + bloom matahari, bunting/awan/air luar
  ruangan) hanya untuk shot outdoor, dan efek siangnya
  (kilau matahari, sun disc + bloom matahari, haze/fog jarak
  terang siang) hanya untuk shot siang/golden outdoor.
  **Efek siang di shot malam = gagal**, di outdoor maupun
  interior: tidak ada kilau/sun disc/bloom matahari atau
  haze terang siang di malam hari; malam outdoor efeknya
  turunan malam saja (aksen lampu/jendela yang terlihat,
  kilau lokal dari lampu itu), bukan efek siang. Efek
  outdoor itu **tidak dipakai di interior** sebagai efek
  luar ruangan — tidak ada daun/kelopak beterbangan, kilau
  matahari, atau fog jarak di dalam ruangan. Interior memakai
  efeknya sendiri yang masuk akal dari sumber cahaya dan
  ruangan itu: berkas cahaya dari jendela/pintu terbuka yang
  terlihat, kilau/halation lokal dari lampu yang terlihat,
  uap cangkir/masakan, asap dapur, debu halus hanya di dalam
  berkas cahaya jendela, bayangan tirai/kipas yang memang ada
  di scene. Bunting/air/debu di interior bukan dilarang
  mutlak, tapi hanya sah bila sumbernya terlihat di ruangan
  itu dan relevan skrip (bunting memang terpasang di
  ruangan, air di wadah/akarium/wastafel yang terlihat, debu
  halus di dalam berkas cahaya jendela yang terlihat);
  tanpa sumber terlihat itu, ketiganya efek salah tempat.
  **Efek apa pun — outdoor, interior, siang, golden, maupun
  malam — wajib punya sumber yang terlihat/terbaca di scene
  yang sama dan relevan skrip.** Efek tanpa sumber terlihat,
  efek salah tempat (outdoor di interior atau sebaliknya),
  dan efek siang di malam masing-masing eksplisit = temuan
  QC/gate gagal: still/shot/file ditahan dan diperbaiki
  (Gate 3/Gate 5/Gate 8), bukan dikirim ke user dan tidak
  diloloskan skor verifier yang lolos.
- **Two-tone shading** `shade.ts`: albedo × mix(shade, lit,
  sunTerm dari shadow-map asli × terminator N·L lembut),
  lambert 0.35, sideK day 0.84 / golden 0.82, term day 0.2 /
  golden 0.07, bounce hangat golden [0.04, 0.02, 0]. Warna
  target on-screen (sky/fog/air) ditulis lewat `untone()`
  supaya lolos PBR-Neutral tone map persis.
- **Albedo/paint** `paint.ts`: tekstur Canvas2D HD painted
  (planksHD/beamHD/stoneHD/cobbleHD/grassHD/roofHD/facade 48 px/m)
  dengan seam dilukis sebagai tint gelap (seam papan: inti
  near-black 12 px + rim lembut 3 px), jitter per tile ±10%
  supaya repeat tidak terbaca tiling, bata variasi value ±24%
  + clinker/pale. Rumah muted brick/cream/ochre/terracotta,
  tinggi 7 / 8,4 / 9,8 m; stone warm grey/beige (saturasi
  −35% dari storybook); kayu ochre C* ±51–58 seam near-black;
  besi gelap desaturated. Tidak pernah lemon, tidak pernah
  lavender di muka lit. Fasad bukan kotak bertekstur jendela
  flat: relief 3D plinth/cornice/sill/hood/step/chimney+pot.
- **Ink outline dunia** `ink.ts`: #030303, lebar siluet
  **5,1 px dekat (6 m) → 3,3 px jauh (90 m)** di 1080×1920,
  crease ×0,8 dari sudut 35° (penuh 50°), depth jump dari 1%
  (penuh 3%), concave gain 0,7, far opacity 0,95, fog tint ink
  0,3 hanya jauh, fade 150→450 m. Hanya siluet/depth-jump/
  crease; tidak ada garis di sambungan dinding-lantai atau
  horizon. Kartu karakter di layer NOINK, tidak pernah kena
  ink dunia. Di frame fiksi 1280×720 lebarnya **1,91 px_L
  dekat → 1,24 px_L jauh, crease 1,53 → 0,99 px_L**
  (registry Prinsip 6, faktor 0,375).
- **DOF lens** `lensblur.ts` + tabel DOF Tahap 5: cInf CAS
  di 1080×1920 — close-up ekstrem 15–16, close-up 12–14,
  MS 10–12, shot menengah-jauh 7, golden 5, wide/aerial 0 —
  dan nilai landscape wajibnya **close-up ekstrem 5,6–6,0
  px_L, close-up 4,5–5,3 px_L, MS 3,8–4,5 px_L, shot
  menengah-jauh 2,6 px_L, golden 1,9 px_L, wide/aerial 0,
  maxCoC 9,0 px_L, disc foreground 5,6–9,0 px_L** (registry
  Prinsip 6). DOF aktif ±1/3 durasi (CU/MS/insert),
  establishing/wide tetap tajam, fokus di mata baris depan.
- **Post chain persis** (`Bridge.tsx` template): **ink → lens
  pre → lens main → bloom → NEUTRAL tone map → grade**, MSAA 4.
  Ink pass sendiri sebelum DOF (ink di pass gabungan DOF akan
  tertimpa), bloom hanya emissive HDR (threshold 1.0, intensity
  0.5, 6 level, radius 0.6, ADD blend; mip chain landscape
  mulai 640×360 dan e-fold glow ±11,3 px_L — registry
  Prinsip 6, bukan rumus mip portrait template), grade day/golden
  `grade.ts` (kurva/saturasi/tint/vignette fitted, bukan
  contrast-saturation karangan). **Film grain OFF** (referensi
  tidak ada grain; grain melipatgandakan ukuran file).
- **Target warna terukur:** day median luma ±0,57, non-ink p5
  ±0,23 (hitam tidak crushed), chroma lit C* p90 ±55, sky top
  ±#5e93d9 horizon 1,28× lebih terang; golden horizon peach
  #ffd08a, bayangan violet-blue.
- **Prop Kenney CC0** daftar lengkap di Kebutuhan teknis,
  recolour material teal per nama material, dipasang sebagai
  objek sendiri (`prop()` build.ts, base di y=0, skala tinggi
  meter). GLB Kenney itu model eksternal statis utuh:
  **cuma untuk latar** — item latar di luar daftar properti
  skrip yang tidak dipakai tokoh, tidak diartikulasi, dan
  tidak menentukan set/lokasi (foreground framing prop CAS
  termasuk latar framing). Set lokasi dan item skrip wajib
  code-drawn seluruhnya: daun pintu/tutup/laci/tombol yang
  dibuka/ditutup/ditekan tokoh, badan tetapnya, dan bagian
  bergeraknya tidak boleh diambil dari GLB/model eksternal;
  semuanya mesh/group code-drawn, bagian bergeraknya
  terpisah berpivot di engsel/rel/titik tekannya (aturan
  item background di atas). **Sight-line culling:** item latar di luar daftar
  properti skrip yang tidak dipakai tokoh
  dan menghalangi ray kamera ke subjek boleh dihapus dari build
  (`sightLines()` world.ts → build.ts); item daftar properti
  skrip/item yang dipakai tokoh
  tidak dihapus, posisinya digeser keluar sight-line.
  Foreground framing prop adalah pengecualian tertulis
  Prinsip 1 (framing demi depth, bukan properti cerita) dan
  dibangun di luar tes sight-line (Tahap 5).

### 3b. Bangun lokasi episode

- Satu set dunia 3D per lokasi skrip sesuai dunia/lokasi
  dari input dan naskah, layout dan
  bangunan **code-drawn** ditulis di `build.ts`/`world.ts`
  salinan template — set tidak diambil dari Kenney/model
  eksternal; model eksternal cuma latar di luar daftar
  properti yang tidak dipakai tokoh dan tidak menentukan
  set/lokasi. Look values 3a tidak diubah per lokasi. Ganti
  lokasi = ganti layout + light preset, bukan ganti style.
  Lokasi interior wajib dibangun dengan geometri interior
  Tahap 3a (kulit ruang lantai/dinding belakang+dinding
  samping/sudut/batas atas, skala pintu 2,1 m dan plafon
  2,7–3,4 m, bukaan ber-relief, kedalaman depan–tengah–
  belakang, jalur gerak bebas) — bukan backdrop datar yang
  cuma diganti cahaya interior/malamnya.
- Item skrip (daftar properti dan yang dipakai/digerakkan/
  dibaca tokoh) **code-drawn seluruhnya**, objek 3D terpisah
  ber-state dan bisa diinteraksi (aturan item background di
  atas), bukan Kenney/model eksternal termasuk badan
  tetapnya; item yang
  dibuka/ditutup/digeser/diputar/ditekan dibangun badan tetap
  + bagian bergerak terpisah berpivot di engsel/rel/titik
  tekannya, bukan model/GLB statis utuh dan bukan swap dua
  model; tiap item
  daftar properti skrip wajib dibangun di lokasi/adegan
  pemakaiannya, item latar di luar daftar itu yang tidak
  dipakai boleh dihapus. Pose dunia per frame adalah fungsi murni
  shot+frame (`world.update(id, f, camera)`).
- Elemen hidup halus dan relevan saja mengikuti skrip/scene,
  dan tiap elemen/efeknya wajib bersumber terlihat di scene
  yang sama serta sesuai tempat dan waktunya (aturan efek
  Tahap 3a): awan, asap cerobong, air, bunting/papan
  bergoyang pelan, uap cangkir, jam dinding — masing-masing
  hanya bila sumbernya (langit/cerobong/wadah/tali bunting/
  cangkir/jam itu) terlihat; efek siang di shot malam dan
  efek tanpa sumber terlihat = temuan gate. **Dilarang filler tidak relevan**
  (kucing, ayam, kupu-kupu, warga latar ramai, hati melayang)
  dan extra tidak bergerak nonstop (wave/hop tanpa henti
  dilarang). **Pengecualian fiksi tertulis:** aturan lama
  "kerumunan diam, kamera yang bergerak" tidak berlaku di fiksi —
  kerumunan/extra mengikuti aksi yang benar-benar tertulis; reaksi
  mereka sinkron dengan suara bila ditulis (Tahap 5c). Dilarang memberi
  gerakan generik hanya agar kerumunan tampak sibuk; kamera bergerak
  bukan pengganti aksi karakter.
- Integrasi karakter: kartu kena tint/gradien/bayangan scene
  (cardShade), contact blob + ekor bayangan, skala terkunci
  Tahap 2a dibuktikan lawan pintu 2,1 m / pagar pembatas
  1,08–1,12 m di still bukti skala Gate 3, foreground
  meng-occlude tepi frame/kaki tanpa menutup wajah.
- **Readability traps CAS wajib dicek tiap prop/shot:** prop
  <2 m dari lensa jadi blob terpotong (cek ulang tiap kamera
  pindah), semak foreground terpotong terbaca bola hijau
  (prop foreground harus terbaca atau dibuang), papan
  bertuliskan wajah unlit supaya terbaca, rim golden inner
  saja (offset copy = bingkai foto), hold kamera yang sama sekali beku (span beku ≥4 frame menurut ambang beku tunggal); stillness karakter yang disengaja tetap sah bila sesuai naskah.

### 3c. Perjalanan (kendaraan/jalan) di dunia 3D

- Kamera mengikuti CAS asli plek ketiplek, tidak ada aturan
  samping ketat dan tidak ada grammar kamera perjalanan
  terpisah: satu grammar kamera CAS yang sama untuk semua
  adegan (Tahap 5a), termasuk perjalanan. Cut/crossfade
  hanya pindah lokasi — lompatan besar, reframe besar, atau
  perjalanan jauh di dalam satu lokasi bukan alasan cut,
  diselesaikan smootherstep glide 18–40 frame (reframe total
  di atas 300,8 px_L dipecah glide bertahap, Tahap 5a) atau
  kamera mengikuti subjek/kendaraan. Tiap hold creep push-in
  0,15–0,35 %/frame, total zoom kumulatif per segmen creep
  kontinu maksimum 20% (faktor ≤1,20, Tahap 5a)
  (0,6 %/frame di kata pukulan), roll
  4–4,6° selama ≥18 frame hanya di beat penekanan lalu
  kembali lewat level (bukan roll konstan/permanen selama
  perjalanan atau shot), foreground prop ±1/3 shot, tanpa
  hand-held float. Adegan perjalanan memakai kamera CAS
  yang sama mengikuti gerak tokoh/kendaraan; dunia 3D lewat
  dengan parallax asli.
- Kecepatan tanah sinkron putaran roda dan gerak penggerak kendaraan;
  karakter jalan maju ke dalam frame mengecil mengikuti
  perspektif 3D asli, foreground lewat di depan, bayangan ikut.
- Cek seam/tiling tekstur painted tidak kelihatan repeat
  mencolok saat lewat (jitter per tile 3a); kalau kelihatan,
  perpanjang set atau geser fase.

**Output:** set dunia 3D per lokasi + daftar item interaktif per
lokasi + tabel kelengkapan properti skrip satu-satu lawan
dunia di `qc-v<N>/` (tiap item daftar properti `SCRIPT.md`,
lokasi/adegan pemakaiannya, still/frame buktinya di dunia,
objek terpisah/state-nya, bukti interaksi urutan
ambil → pakai → parkirnya, verdict) +
still scene kunci: minimal satu still per lokasi,
diambil dari frame scene/lokasi itu sendiri (frame yang sama
yang akan tampil di video, bukan komposisi karangan terpisah),
dengan karakter terpasang (skala, posisi item, layout volume,
POV, light preset); seluruh karakter penting wajib tampil di
batch still itu, tiap karakter penting minimal di satu still
lokasi/scene tempat ia tampil menurut skrip + still dunia
bukti cek view/ekspresi/pose wajib Tahap 2 tiap karakter
penting (ditambah bila still lokasi/scene kunci belum
memuatnya) + still bukti skala tiap karakter penting lawan
pintu/pagar (ditambah bila still lokasi/scene kunci belum
memuatnya sebidang kedalaman) + bukti interaksi tiap item
yang dipakai/digerakkan tokoh (rangkaian still berurutan
ambil → pakai → parkir; item hanya dibaca/dilihat still terbaca
penuh).

**Aturan pengiriman still (user 2026-12-22):** seluruh still
dunia (karakter + background) dikirim **sekalian dalam satu batch/album** berurutan,
user cek tinggal swipe. Dilarang kirim satu-satu berserakan.

**Gate 3 (fail-hard):** still dunia (karakter + background)
hanya boleh dikirim satu batch untuk persetujuan user sesudah
penilaian karakter di still yang sama lolos (konstruksi char
sama persis CAS untuk karakter orang — bean-head, 3,5 HH, plum
thick-thin, stick 0,055 W, ink-dot, NOINK, cardShade — dan
model kartu CAS Tahap 2b-1 untuk karakter benda/hewan
(bentuk benda/hewan terbaca, wajah face library, NOINK,
cardShade, identitas simetris, bukan badan manusia
dipaksakan) — identitas antar-karakter
beda orisinal kecuali konstruksi bersama itu, dibuktikan cek
identitas berpasangan Tahap 2b: tiap pasangan karakter penting
dicek beda rambut/penutup kepala, baju, warna, dan tanda khas
simetrisnya di frame still dunia, tabelnya tersimpan di
`qc-v<N>/` (satu pasangan sama pada satu sumbu saja, pasangan
terlewat, atau tabel tanpa bukti frame = gagal), tanda khas tiap
karakter simetris (tanda khas asimetris satu sisi = gagal,
karena mirror membaliknya saat berbalik arah), cek skala
lawan pintu/pagar lolos: tiap karakter penting terbukti di
still dunia tampil full-height (orang berdiri, benda/hewan
grounded sesuai bentuknya) sebidang kedalaman dengan
pintu orang 2,1 m atau pagar/railing pembatas 1,08–1,12 m
(sole di garis tanah yang sama, berdampingan dengan
referensinya supaya perspektif tidak memalsukan rasio),
build dan scale pasangnya terkunci Tahap 2a (adult/stout
scale 1, kid scale 0,72), dan rasio pixel sole–mahkota
kepala lawan tinggi referensi di still itu masuk rentang
wajib Tahap 3 (lawan pintu adult 0,76–0,84, stout 0,75–0,83,
kid 0,43–0,48; lawan rel atas pagar adult 1,47–1,63, stout
1,46–1,62, kid 0,84–0,93; referensi nonstandar yang
dinyatakan skrip/world dihitung dari tinggi terkunci lawan
tinggi referensi yang dinyatakan). Tabel cek skala per
karakter penting (build, scale pasang, tinggi dunia, jenis
+ tinggi referensi, still/frame bukti, rasio terukur lawan
rasio wajib, verdict) wajib tersimpan di `qc-v<N>/`; karakter
tanpa still bukti skala sebidang, rasio di luar rentang,
scale pasang diubah per shot, atau tabel tidak lengkap/
tanpa bukti frame = gagal. Cek
view/ekspresi/pose wajib Tahap 2 terbukti di frame still
dunia untuk tiap karakter penting — view depan dan samping saja
sesuai kebutuhan shot episode itu (view 3/4 bukan syarat gate; nengok lewat kamera), ekspresi netral (`neutral`), senyum (`smile`), sedih
(`sad`), khawatir (`nervous`), kaget (`shock`), marah
(`angry`), terharu (`touched`), merenung (`pensive`), dan pose
orang berdiri, jalan, duduk, jongkok, menunjuk, dekap
(telapak terbuka bukan pose wajib — tangan rig hanya ink-dot
tanpa telapak/jari) atau pose padanan benda/hewan Tahap
2b-1, masing-masing dipetakan ke still/frame buktinya di
tabel cek `qc-v<N>/` — minimal
satu still per lokasi dari frame scene/lokasi itu sendiri dan
semua karakter penting tampil di batch still ini), skor
verifier
semua kategori dunia/karakter yang tampil dan dinilai di
Gate 3 mencapai target (composition final tidak dinilai di
gate ini), kelengkapan
properti skrip satu-satu lawan dunia dan audit item
background di bawah
nol temuan, DAN bukti interaksi tiap item yang dipakai tokoh
lolos: urutan interaksi penuhnya terbukti mengikuti aksi di skrip
lewat rangkaian still berurutan ambil → pakai → parkir Tahap 3 —
kontak tangan tokoh di titik pegang saat ambil dan selama pakai
yang dipegang, jalur gerak posisi awal → posisi pakai masuk akal,
dan item terparkir grounded di posisi akhir dengan tangan
melepas/sudah lepas (item hanya dibaca/dilihat terbaca penuh
tidak tertutup) — sebelum animasi penuh dibuat. Still kedua yang
cuma menunjukkan item sudah bergerak tidak meloloskan bukti ini.
Bukti interaksi, still bukti cek view/ekspresi/pose, dan
still bukti skala lawan pintu/pagar ikut dikirim dalam batch
yang sama. Satu temuan saja — sepasang
karakter penting sama rambut/penutup kepala, baju, warna, atau
tanda khas simetrisnya, tabel cek identitas berpasangannya
tidak lengkap/tanpa bukti frame, tanda khas
asimetris satu sisi pada karakter mana pun, skala karakter
lawan pintu/pagar di luar rentang wajib Tahap 3 (anak
terbaca setinggi pintu, dewasa terbaca lebih pendek dari
pagar pembatas, atau scale pasang tidak terkunci Tahap 2a),
karakter tanpa still bukti skala sebidang kedalaman dengan
referensinya, tabel cek skala tidak lengkap/tanpa bukti
frame, wajah/kulit di shot interior/malam tidak memakai
nilai turunan cardShade Tahap 3a atau median luma wajahnya
di luar rentang terbaca (menyala seperti siang, terlalu
gelap/crushed, sisi crescent/bayangan di bawah batas, fitur
ink tidak kontras terbaca, atau kulit clipped ≥2%), tabel
cek wajah interior/malam tidak lengkap/tanpa bukti frame
padahal ada shot interior/malam, geometri interior kosong
(ruangan cuma backdrop datar satu bidang, tanpa dinding
samping/sudut, lantai kontak, bukaan/sumber cahaya terlihat,
atau skala pintu/plafon salah lawan karakter Tahap 3a),
shot senja tidak memakai preset golden persis atau shot
interior/malam dinilai lawan warna frame outdoor CAS alih-alih
tabel turunan Tahap 3a, view/
ekspresi/pose wajib hilang, tidak terbaca di frame, atau
menyimpang dari konstruksi CAS, satu item saja dari daftar
properti skrip hilang dari dunia/lokasi pemakaiannya,
diganti item mirip/dekorasi nempel, set lokasi atau item
skrip dibangun dari Kenney/model eksternal (termasuk badan
tetap item artikulasi dari GLB), Kenney/model eksternal
dipakai selain latar di luar daftar properti yang tidak
dipakai tokoh, atau tabel kelengkapan
properti tidak lengkap/tanpa bukti frame, item artikulasi
tanpa bagian bergerak terpisah berpivot di engsel/rel/titik
tekannya (model/GLB statis utuh dipakai membuka/menutup,
buka-tutup dipalsukan swap dua model utuh/geser-rotasi-scale
seluruh item/fade/tekstur, atau bagian bergeraknya melayang
lepas dari badan tetapnya saat terbuka), item melayang, tidak terbaca
bentuk/tujuannya, tidak
grounded, bukti interaksi item yang dipakai tokoh tidak lengkap
atau cacat (langkah ambil/pakai/parkir hilang, urutan salah,
kontak tangan putus, jalur gerak tidak terbaca/menembus, parkir
tidak grounded, atau item hanya-dibaca tidak terbaca penuh),
atau efek gambar tanpa sumber terlihat/salah tempat/salah
waktu (efek outdoor tanpa sumber yang terlihat di scene,
efek outdoor CAS di interior, efek interior tanpa sumber
cahaya/ruangan yang terlihat, bunting/air/debu interior
tanpa sumber terlihat di ruangan itu, atau efek siang —
kilau/sun disc/bloom matahari, haze terang siang — di shot
malam outdoor maupun interior) — still ditahan, diperbaiki, lalu diaudit dan
dibuktikan ulang dari awal; still bercacat dilarang dikirim ke
user, walau skor verifier lolos. Still semua lokasi beserta karakternya disetujui user dalam
batch yang sama (karakter konstruksi/identitasnya, art style
sama persis CAS — ink, light, paint, DOF — skala, posisi, item
bisa diinteraksi) sebelum animasi penuh; tidak ada persetujuan
karakter terpisah di luar batch ini. Persetujuan itu mengunci
batch still persis itu beserta snapshot versi kode cast + world
yang merendernya (Prinsip 9): animasi hanya boleh dibangun dari
kode terkunci itu, dan mengubah karakter/world/item sesudah
disetujui berarti batch still versi baru + Gate 3 + persetujuan
ulang, serta menggugurkan animasi, mix, cek framing
subtitle/watermark, final, dan thumbnail yang bergantung
padanya. Still day dan golden/
senja dibandingkan side-by-side lawan frame referensi CAS;
still interior/malam dinilai lawan tabel turunan + geometri
interior Tahap 3a (gaya CAS-nya dibandingkan, warnanya tidak
dituntut sama frame outdoor); yang
menyimpang diperbaiki per pemilik file (char = toon/cast/
cardshade, world = world/lights/shade/grade, mat = paint/build,
post = ink/Bridge/lensblur)
lalu still ulang. Look check CAS wajib: stills **semua scene
kunci** (minimal satu still per lokasi dari frame
scene/lokasi itu sendiri, tiap kondisi cahaya yang tampil,
seluruh karakter penting tampil di batch itu; dilarang
pilih-pilih still bagus),
side-by-side lawan frame referensi CAS untuk day/golden/
senja dan lawan tabel turunan + geometri interior Tahap 3a
untuk interior/malam, verifier agent
fresh, skor /10 kategori cahaya yang tampil saja (colour
day dan/atau golden dan/atau colour interior/malam sesuai
shot yang ada; yang tidak tampil tidak dinilai/dituntut),
lighting, ink, textures, characters, depth — tanpa
composition: still dunia Gate 3 dinilai dunia dan
karakternya saja, composition/sight-line kamera final/
foreground framing final belum ada framing finalnya dan
ditulis tidak dinilai di gate ini, wajib dinilai menyusul
di Gate 5 atas file animasi full dan dicek ulang Gate 8 +
numbered fix list ber-frame-number; skor, fix list, dan
verdict tiap putaran wajib disimpan di `qc-v<N>/`; tiap fix dipetakan ke
owner-nya dan agent owner itu di-resume, `tsc --noEmit`
filter folder proyek, putaran ulang
sampai skor kategori yang tampil mencapai nilai lulus skor akhir Bridge CAS
(disamakan dengan contoh CAS, bukan batas bawah rentangnya) (colour day ≥7 bila tampil, golden ≥6 bila
tampil, colour interior/malam ≥5 bila tampil, lighting ≥6,
ink ≥6, textures ≥6,
characters/depth setara contoh Bridge CAS asli secara
side-by-side, bukan angka mutlak — batas rig CAS bukan
temuan, temuan nyata tetap gagal; composition tidak
dituntut di Gate 3). Readability traps
CAS di atas dicek di putaran yang sama. Save after every step.

Audit item background adalah bagian Gate 3 ini, bukan pemeriksaan
terpisah di luar gate, dan wajib nol temuan sebelum kirim.
Auditnya dua arah. **Arah pertama, kelengkapan dari skrip ke
dunia:** daftar properti yang harus bisa diinteraksi animasi
di `SCRIPT.md` diperiksa satu-satu — tiap item wajib ada
sebagai objek terpisah ber-state di lokasi/adegan tempat
skrip memakainya, terbukti di still/frame dunia lokasi itu,
dan punya bukti interaksi urutan ambil → pakai → parkirnya
(item hanya dibaca/dilihat: still terbaca penuh). Tabel
kelengkapan properti
wajib tersimpan di `qc-v<N>/` tiap putaran: tiap item daftar
properti, lokasi/adegan pemakaiannya, still/frame buktinya,
objek terpisah/state-nya dan asal konstruksinya
code-drawn (item artikulasi: badan tetap code-drawn +
bagian bergerak code-drawn terpisah, pivot/poros, state
buka/tutup; bukan Kenney/model eksternal),
still ambil/pakai/parkir bukti
interaksinya (atau still terbaca penuh item hanya-dibaca), dan verdict
per item. Satu item daftar properti saja hilang dari dunia,
ada di lokasi yang salah, diganti item mirip/dekorasi
nempel/foreground framing prop, cuma diklaim ada di kode
tanpa bukti frame, item skrip dibangun dari Kenney/model
eksternal (termasuk badan tetapnya), item artikulasi
dibangun sebagai model/GLB statis utuh atau buka-tutupnya
dipalsukan swap/geser-
rotasi-scale seluruh item/fade/tekstur tanpa bagian bergerak
terpisah berpivot, atau tabelnya tidak lengkap/ada item
terlewat = satu temuan = Gate 3 gagal. Item yang hilang
tidak boleh dianggap selesai dengan menghapusnya dari
daftar properti atau dari set. **Arah kedua, item yang ada
di set:** set lokasi wajib code-drawn dan Kenney/model
eksternal hanya boleh tampil sebagai latar di luar daftar
properti skrip yang tidak dipakai tokoh dan tidak
menentukan set/lokasi — set atau item skrip dari model
eksternal adalah satu temuan = Gate 3 gagal. Tiap item
yang ada di set harus terbaca bentuk dan tujuannya sekilas dari
siluet khas dan detail penanda fungsinya. Item yang tidak jelas
bentuk/tujuannya diperbaiki sampai terbaca; item latar di
luar daftar properti skrip yang tidak dipakai
tokoh boleh dihapus saja — dilarang bentuk abstrak pengganti tanpa
penanda. Grounding wajib untuk semua item yang tampil di set
(daftar properti, dipakai tokoh, latar yang dipertahankan,
foreground framing prop): badan tetap tiap item menempel
permukaan kontaknya dengan bayangan kontak di permukaan itu,
dan penopang/pengikatnya terlihat masuk akal; bagian bergerak
item artikulasi tetap terhubung lewat engsel/rel/pengikatnya
ke badan tetap saat terbuka/tergeser (tidak melayang lepas,
bayangan kontak badan tetap tidak hilang), dan item yang
sedang dipegang grounded lewat kontak tangan pemegangnya
lalu kembali menempel permukaan akhirnya saat diletakkan.
Item melayang tanpa penopang dan tanpa bayangan
kontak, bagian bergerak item artikulasi lepas/melayang dari
badannya atau item artikulasi tanpa bagian bergerak terpisah
berpivot, item tidak terbaca, atau item tidak grounded = satu temuan
= Gate 3 gagal: still ditahan dan diperbaiki diam-diam dalam putaran
tanpa batas oleh owner file-nya masing-masing — termasuk fix
characters/karakter ke owner char (`toon.ts`, `cast.ts`,
`cardshade.ts`), bukan hanya world/mat/post — diaudit ulang sampai nol temuan, dan hanya still yang
lolos skor verifier sekaligus nol temuan audit yang boleh dikirim
satu batch ke user. Audit yang sama memeriksa bukti interaksi
urutan ambil → pakai → parkir: tiap item yang dipakai/digerakkan
tokoh harus punya rangkaian still berurutan ambil, pakai, dan
parkir dengan tokoh yang menggerakkannya sesuai aksi skrip —
kontak tangan terbaca, jalur gerak masuk akal, parkir grounded
di posisi akhir (item hanya dibaca/dilihat harus terbaca penuh
tidak tertutup, tanpa dituntut bergerak). Item tanpa bukti,
langkah urutan hilang/terbalik, kontak tangan putus, bukti item
bergerak sendiri, parkir melayang/hilang, atau item yang ternyata
tidak bisa digerakkan = satu temuan = Gate 3 gagal dengan
penahanan dan perbaikan yang sama, sebelum animasi penuh dibuat.

## Tahap 4 — VO ElevenLabs + Gemini TTS

**Perintah user yang berlaku di tahap ini:** asisten yang generate
VO per kelompok pembicara pakai ElevenLabs dan/atau Gemini TTS —
satu kelompok pembicara satu mesin terkunci di resepnya, campuran
antar tokoh boleh (mis. sebagian tokoh ElevenLabs, sebagian
Gemini), satu tokoh tidak ganti mesin di tengah episode;
Speechma ditolak user karena robot, jangan diulang/ditawarkan
lagi. ElevenLabs: mesin terkunci `eleven_v4` dengan setting hidup
stability 0,3, style 0,5, similarity 0,85, dilarang ganti
mesin/setting diam-diam, **dilarang mesin multilingual** (bunyi
robot, tidak natural). Gemini: model terkunci
`gemini-3.8-flash-tts`, voice dikunci per tokoh, arahan gaya lewat
`speech_metadata.style` (tidak pernah ditulis di teks terucap)
dengan setting hidup natural tidak robot di bawah. **Bahasa VO
wajib mengikuti bahasa naskah dan pemilihan voice wajib sesuai
bahasa naskah** — naskah bahasa Indonesia VO dan voice-nya wajib
bahasa Indonesia, naskah bahasa Inggris VO dan voice-nya wajib
bahasa Inggris, dilarang voice bahasa lain dipakai membaca
naskah; **tes suara maksimal 50 karakter per model/voice** — tiap
model/voice yang dites jatahnya hanya 50 karakter, dan **bahasa
teks tes wajib mengikuti bahasa naskah**; **cek limit/kuota
sebelum generate** — sisa limit tiap akun ElevenLabs dan kuota
Gemini dicek dan dihitung lawan kebutuhan tes + naskah sebelum
generate apa pun, generate full hanya bila cukup; **tempo bicara
terkendali, tidak kecepetan** di semua mesin; **jeda antar
dialog/narasi diperhatikan, wajar dan tidak terlalu dekat**
supaya sambungan tidak terdengar menempel/aneh, di luar jeda
transisi pindah tempat/waktu yang lebih panjang dan variabel
dari naskah; **pengucapan jangan diandalkan dari transkrip** —
transkrip tidak 100% benar, tanda transkrip bukan vonis
pengucapan; narasi dan dialog kelompok terpisah; konsistensi
suara dibuat dari voice yang dikunci per tokoh dan setting
generate-nya, di QC diukur lawan segmen pertama kelompoknya,
bukan dibenerin lewat QC sesudah kuota kebuang; QC VO fail-hard
ketat dan looping wajib, VO cacat ditahan dan tidak dikirim ke
user.

**Generate ulang VO hanya atas konfirmasi user.**

**Jalur generate:** (1) ElevenLabs lewat 3 akun user yang sudah
terhubung (`custom.elevenlabs-3` = akun 1, `custom.elevenlabs-2`
= akun 2, `custom.elevenlabs` = akun 3), mesin `eleven_v4`,
setting hidup stability 0,3, style 0,5, similarity 0,85,
speaker boost on. (2) Gemini TTS lewat 3 konektor user yang sudah
terhubung (`custom.gemini`, `custom.gemini-2`, `custom.gemini-3`),
model `gemini-3.8-flash-tts`, voice dikunci per tokoh, style
direction lewat `speech_metadata.style`. API key tidak pernah
diminta lewat chat, tidak ditulis ke skill/repo/file proyek — key
hanya di secure storage konektor. User tidak generate apa-apa;
asisten generate sendiri per kelompok pembicara lewat helper
connector, memotong hasilnya per paragraf/segmen, menyambung urut
skrip, menyimpan timing-nya. Pembagian generate antar
akun/konektor mengikuti sisa limit/kuota yang dicek sebelum
generate; voice dan setting tiap tokoh wajib sama persis di
akun/konektor mana pun. Mesin tiap kelompok pembicara dipilih
dan dikunci di `vo/VOICES.md` sebelum tes/generate pertama dan
tidak diganti tanpa persetujuan user.

**Setting Gemini hidup natural tidak robot (wajib):** style
direction di `speech_metadata.style` ditulis eksplisit per peran
dan memuat semua ini: bahasa VO sama dengan bahasa naskah
(disebut eksplisit, mis. "berbicara bahasa Indonesia natural"),
orang bercerita/ngomong beneran — hidup, hangat, ekspresif sesuai
konteks kalimatnya (tanya terdengar bertanya, jawab terdengar
menjawab, sedih/lega/tegas mengikuti maksud kalimat), intonasi
naik-turun manusiawi, artikulasi jelas, napas dan jeda antar
kalimat natural, **tempo normal terkendali, santai, tidak cepat,
tidak terburu-buru**, tidak datar, tidak robot, tidak lebay/
teatrikal. Dilarang menulis arahan tempo cepat di style (mis.
"cepat bicara") walau tokohnya digambarkan cepat bicara —
karakter cepat ditunjukkan isi kalimat dan visual, bukan tempo
VO yang dikebut. Style direction yang sama persis dipakai di
semua request peran itu; yang berubah hanya teksnya. Tanda baca
naskah tetap dipertahankan di teks terucap sebagai arahan jeda/
nada, dan style tidak pernah masuk teks terucap. Voice Gemini
tiap peran wajib terbukti bersih membaca bahasa naskah di tes
suara (jernih, tidak kresek, pengucapan kata rawan benar di
telinga, bukan cuma di transkrip) sebelum generate full.

Cara kerja — **kelompok per pembicara, sekali jalan (ide user,
wajib):** satu-satunya jalur generate VO. Dilarang generate VO
per peran/per segmen/per baris satu-satu.

- **Narasi dan dialog dipisah.** Seluruh narasi satu kelompok;
  dialog tiap tokoh penting satu kelompok sendiri. Narasi+dialog tokoh
  yang sama TIDAK digabung satu kelompok sesuai arsitektur VO proyek.
  Narasi mengikuti POV yang dipilih (orang pertama, kedua, atau ketiga),
  bukan otomatis narator pihak luar.
  **Dialog extra kelompok adalah satu kelompok suara generik
  tersendiri untuk seluruh episode** — semua seruan/reaksi extra
  yang sangat ringkas dikumpulkan ke kelompok generik yang sama,
  bukan kelompok per figur extra dan bukan digabung ke narasi atau
  dialog tokoh penting. Label tiap segmen extra tetap memakai nama
  kelompoknya di naskah (mis. `DIALOG Orang-orang`,
  `DIALOG Murid-murid`) di teks kelompok, `vo/timing.json`, dan
  word alignment, supaya asal seruannya jelas walau suaranya satu
  resep generik yang sama. Bila episode tidak punya dialog extra,
  kelompok generik ini tidak dibuat dan tidak digenerate.
  Paragraf kelompok berurutan sesuai kemunculan
  di naskah, dipisah baris kosong sebagai penanda titik potong.
- **Cek limit/kuota sebelum generate, hitung kebutuhan.**
  Sebelum tes suara maupun generate full, sisa limit tiap akun
  ElevenLabs dan kuota harian tiap konektor Gemini wajib dicek
  dulu dan kebutuhannya dihitung (ElevenLabs karakter, Gemini
  request/karakter per kelompok):
  teks tes (maksimal 50 karakter per model/voice) ditambah seluruh
  teks terucap naskah yang akan digenerate, termasuk spasi, tanda
  baca, dan ejaan bunyi hasil cek pengucapan (yang dihitung ejaan
  bunyinya, bukan ejaan asli yang digantikannya). Hasil cek dan
  hitungannya dicatat dalam tabel preflight per akun/konektor/
  request (akun/konektor, mesin, sisa limit/kuota sebelum
  generate, karakter/request yang akan dipakai, sisa sesudahnya)
  yang disimpan di `qc-v<N>/` episode itu. Kelompok Gemini yang
  teksnya panjang dipecah seminimal mungkin di batas paragraf,
  maksimal 3.500 karakter per request (plafon 4.000 bukan target),
  voice dan style direction sama persis di semua pecahannya.
  Generate hanya jalan di akun/konektor yang sisa limit/kuotanya
  cukup untuk bagian yang dibebankan ke situ; tidak cukup =
  berhenti
  dan laporkan ke user, dilarang memaksakan generate, memotong
  naskah, atau mengganti mesin/voice demi menghemat kuota.
  Preflight ini bagian Gate 4: tabel cek limit/kuota hilang, ada
  generate tanpa cek sebelumnya, atau ada akun/konektor yang
  dibebani melebihi sisa limit/kuotanya = Gate 4 belum lolos.
- **Konsistensi dari setting generate.** Satu resep per peran
  — dan satu resep suara generik untuk kelompok extra (segmennya
  tetap berlabel nama kelompoknya masing-masing) — ditulis di
  `vo/VOICES.md` sebelum
  generate pertama dan dipakai
  identik di semua request peran/kelompok itu: mesinnya
  (ElevenLabs `eleven_v4` atau Gemini `gemini-3.8-flash-tts`),
  voice/voice ID, bahasa VO dan bahasa voice, settingnya
  (ElevenLabs setting hidup stability 0,3, style 0,5, similarity
  0,85, speaker boost on; Gemini style direction hidup natural
  tidak robot tempo normal terkendali persis seperti tertulis di
  resep), format teks sama. Voice per tokoh dikunci dan dipakai
  ulang terus — identitas suara tokoh tidak berganti antar
  segmen, antar request, antar akun/konektor, maupun antar
  episode selama resepnya sama, dan satu tokoh tidak ganti mesin
  di tengah episode. **Bahasa VO dan bahasa voice wajib sesuai
  bahasa naskah:** naskah Indonesia hanya boleh memakai VO/voice
  bahasa Indonesia, naskah Inggris hanya VO/voice bahasa
  Inggris; bahasa VO/voice tiap peran dicatat di resepnya dan
  diverifikasi sebelum generate pertama. Yang berganti antar
  request hanya teksnya dan nama file output (plus
  akun/konektor bila pembagian limit/kuota mengharuskan, resep
  tetap sama persis).
- **Tes suara maksimal 50 karakter per model/voice.** Sebelum
  generate full, mesin/voice/setting yang belum disetujui user
  wajib dites dulu dengan teks maksimal 50 karakter — tiap
  model/voice yang dites jatahnya hanya 50 karakter, tidak lebih.
  **Bahasa teks tes wajib mengikuti bahasa naskah** (naskah
  Indonesia teks tesnya bahasa Indonesia, naskah Inggris teks
  tesnya bahasa Inggris), dan voice yang dites wajib voice
  bahasa yang sama dengan bahasa naskah itu. Dilarang generate
  full sebelum hasil tes disetujui user, dan dilarang tes memakai
  mesin multilingual. Tes Gemini memakai model, voice, dan style
  direction hidup natural yang sama persis dengan resep generate
  full-nya, dan dinilai di telinga: jernih tidak kresek, natural
  tidak robot, tempo tidak kecepetan, nada sesuai konteks
  kalimat tesnya, pengucapan kata rawan benar — bukan dinilai
  dari transkrip. Pengecualian batas 50 karakter hanya bila user
  eksplisit memerintahkan tes dialog utuh untuk kasus itu.
  Kuota tes ikut dihitung di preflight cek limit/kuota di atas
  dan dipakai dari akun/konektor yang sisa limit/kuotanya memang
  dialokasikan untuk tes.
- **Rotasi akun/konektor dan retry hanya bila terbukti belum
  tergenerate:** limit/kuota habis/429 di tengah jalan, pindah
  akun/konektor berikutnya dari mesin yang sama yang sisa
  limit/kuotanya cukup (dicek dulu), lanjut request yang belum
  ada dengan resep sama persis — model, voice, bahasa, dan
  setting/style direction tidak berubah karena rotasi. 503:
  tunggu dan retry di akun/konektor sama atau rotasi ke
  konektor Gemini berikutnya dengan resep sama persis. Retry/rotasi request yang sama itu hanya boleh bila
  terbukti request tersebut belum tergenerate — respons penolakan
  eksplisit sebelum audio dibuat (mis. 429 kuota ditolak atau 503
  layanan tidak tersedia) dan tidak ada file audio output/parsial
  dari request itu. Bila statusnya tidak terbukti — timeout,
  koneksi putus, error sesudah request terkirim, atau ada
  kemungkinan audio sebenarnya sudah tergenerate tetapi tidak
  diterima/tersimpan — dilarang retry/rotasi otomatis, karena itu
  generate ulang yang membuang kuota; berhenti, laporkan status
  tidak pastinya ke user, dan generate ulang hanya atas
  konfirmasi user. Bila audio output request itu ternyata ada,
  pakai audio yang ada itu, jangan generate lagi. Semua
  akun/konektor mesin itu limit/kuotanya habis/tidak cukup:
  berhenti dan laporkan ke user. Mesin, voice, bahasa, dan
  setting/style direction tidak diganti tanpa persetujuan user,
  dan mesin multilingual tetap dilarang.
- **Suara beda per peran penting**, terkunci di resepnya; extra
  bukan peran dan tidak punya suara individu — seluruh dialog
  extra memakai satu suara generik kelompok yang sama, terkunci
  di resep generiknya di `vo/VOICES.md`. Audio kelompok +
  potongan segmen + sambungan disimpan di `vo/` folder episode.
- **Cek pengucapan di telinga + peta normalisasi transkrip:**
  pengucapan dinilai mendengar audio aslinya, **jangan andalkan
  transkrip buat pengucapan karena transkrip tidak 100% benar**
  — transkrip yang membaca kata lain bukan bukti kata itu salah
  ucap, dan transkrip yang membaca kata benar bukan bukti
  pengucapannya benar. Kata rawan
  salah baca diberi ejaan bunyi di teks ke TTS (subtitle tetap
  ejaan asli), variannya dikunci sama di semua kelompok, dan
  ejaan bunyi itu yang dihitung dalam kebutuhan karakter
  preflight cek limit di atas. Bersamaan dengan itu, sebelum generate
  pertama, peta normalisasi dikunci dan disimpan bareng `vo/`:
  tiap kata/frasa yang ejaan bunyinya beda dari ejaan asli
  dicatat sebagai pasangan ejaan asli -> ejaan bunyi (termasuk
  angka/simbol yang diucapkan sebagai kata), bentuk kanonik
  pembandingnya adalah ejaan bunyi itu. Best effort, jangan
  habiskan putaran tes.
- **Pemetaan kata + tanda baca dipertahankan ke TTS:** teks tiap
  kelompok dikirim dengan tanda baca naskah apa adanya — koma,
  titik, tanda tanya, tanda seru, titik tiga, tanda pisah adalah
  arahan jeda dan nada ekspresi TTS. Dilarang membuang,
  menormalisasi, atau meratakan tanda baca jadi titik semua saat
  menyalin naskah ke teks TTS, dan dilarang menambah simbol/
  arahan emosi di teks terucap (emosi mengikuti kata, urutan
  giliran, dan tanda bacanya, dengan setting terkunci resepnya:
  ElevenLabs setting hidup stability 0,3, style 0,5, similarity
  0,85; Gemini style direction hidup natural tidak robot tempo
  normal terkendali lewat `speech_metadata.style`). Sebelum
  generate, cek tiap kelompok: tanda
  baca tiap kalimat sesuai maksudnya (tanya = tanda tanya,
  tegas/kaget = tanda seru, ragu/terputus = titik tiga), tidak
  bertumpuk, tanpa simbol teknis yang dibaca literal; tanda baca
  yang salah/datar diperbaiki di naskah dulu, bukan ditambal
  style. Urutan giliran dialog di naskah tidak disela, dan
  pengelompokan per pembicara tidak mengubah urutan maksud
  tanya-jawabnya.
- **Tempo terkendali, tidak kecepetan (wajib diukur):** tempo
  tiap segmen dihitung kata terucap per detik (angka dihitung
  bunyi ucapannya) dan dicatat per segmen di `qc-v<N>/` lawan
  median tempo kelompok/perannya. Segmen yang temponya jelas
  kecepetan — di atas 2,8 kata/detik, atau naik tajam lawan
  median kelompoknya sampai kata-kata terdengar rapat/menyatu
  di telinga — adalah temuan QC: VO ditahan, segmen itu tidak
  diloloskan diam-diam. Perbaikannya generate ulang segmen/
  kelompok itu dengan style/setting tempo normal terkendali
  yang sama atau lebih santai, hanya atas konfirmasi user bila
  sumber generate-nya yang cacat; dilarang menambal tempo dengan
  memperlambat audio jadi bunyi aneh. Tempo lambat yang konsisten
  per peran (mis. orang tua, bos yang tenang) bukan temuan
  selama artikulasinya jelas dan tidak menyeret.
- **QC VO FAIL-HARD ketat dan looping (perintah user
  2026-12-23): VO cacat ditahan, tidak dikirim ke user.**
  Sesudah generate dan sesudah dirakit, seluruh VO wajib lolos
  semua pemeriksaan ini sebelum boleh dikirim: transkrip balik
  yang sudah dinormalisasi ke ejaan bunyi lawan teks pembanding
  yang dinormalisasi dengan peta yang sama, per segmen dan per
  kelompok (tidak ada kata kelewat, kepotong, keulang, atau
  tertukar — transkrip alat bantu cek kelengkapan/urutan kata
  saja, **pengucapan dinilai mendengar audio aslinya, jangan
  andalkan transkrip buat pengucapan**), tempo per segmen tidak
  kecepetan, konsistensi
  suara diukur lawan segmen pertama kelompoknya sendiri,
  urutan segmen persis naskah, dan QC
  potong bersih 0,1 detik di bawah. Satu temuan
  saja, atau satu temuan yang belum terbukti bersih, = **GAGAL**:
  VO **DITAHAN**, tidak dikirim ke user sebagai hasil,
  tidak dilanjutkan ke tahap berikutnya, dan tidak dikirim
  dengan catatan kekurangan. Tanda dari alat transkrip wajib
  diverifikasi silang mendengar audio segmen aslinya sampai
  jelas, dan telinga yang memutuskan, bukan transkrip: terdengar
  kata memang cacat/hilang/salah ucap = gagal; terdengar kata
  aslinya utuh dan benar ucapannya walau transkrip membacanya
  lain = bukan temuan, alatnya yang salah dengar. Dilarang
  melaporkan kata sebagai meleset pengucapannya hanya karena
  transkrip membacanya lain. Selama belum jelas di telinga, VO
  tetap ditahan. Perbaikan cacat potong/rakit dikerjakan dari
  audio kelompok asli (slice/rakit ulang tanpa generate ulang),
  lalu **seluruh VO di-QC ulang dari awal**; looping tanpa batas
  putaran sampai **nol temuan**. Bila cacatnya ada di sumber
  generate itu sendiri (kata hilang/salah/keulang di audio asli
  atau suara peran bergeser) dan tidak bisa diperbaiki dari
  audio yang ada, VO tetap ditahan: laporkan blocker-nya ke user
  tanpa mengirim VO cacat itu, dan generate ulang **hanya atas
  konfirmasi user** — tidak ada generate ulang otomatis. User
  bukan QC VO.
- **Transkrip dinormalisasi ke ejaan bunyi sebelum
  dibandingkan.** Transkrip balik tidak pernah dibandingkan
  mentah-mentah lawan ejaan asli naskah: alat transkrip
  mendengar bunyi, jadi kata yang diucapkan benar dari ejaan
  bunyi bisa kembali sebagai ejaan bunyi, ejaan asli, atau
  bentuk angka/simbolnya — selisih ejaan semacam itu bukan
  temuan palsu yang boleh menggagalkan VO, dan sebaliknya
  tidak boleh menutupi kata yang memang hilang/salah. Caranya:
  transkrip dan teks pembanding (teks segmen/kelompok dari
  naskah) sama-sama diubah ke bentuk kanonik ejaan bunyi
  memakai peta normalisasi terkunci di atas — pencocokan
  frasa terpanjang dulu (frasa multi-kata dan angka yang
  diucapkan sebagai kata sebelum kata tunggal), lalu huruf
  kecil semua, tanda baca dibuang, spasi diringkas — baru
  sesudah itu dibandingkan kata per kata. Yang dibandingkan
  adalah hasil normalisasi dua-duanya; selisih yang tersisa
  sesudah normalisasi adalah tanda yang wajib diverifikasi
  mendengar audio aslinya (kata kelewat, kepotong, keulang,
  tertukar): temuan sungguhan hanya bila telinga membuktikan
  kata itu memang cacat; selisih transkrip saja, termasuk yang
  kelihatan seperti salah ucap, bukan vonis pengucapan karena
  transkrip tidak 100% benar.
  Normalisasi hanya memakai entri peta yang dikunci sebelum
  generate: varian ejaan baru yang muncul di transkrip dan
  tidak ada di peta tidak otomatis dimaafkan — wajib
  diverifikasi silang ke audio segmen aslinya; terbukti bunyi
  yang diucapkan memang kata yang dimaksud dan hanya ejaannya
  yang beda, varian itu ditambahkan ke peta beserta buktinya
  dan perbandingan diulang; terdengar kata memang cacat atau
  belum jelas di telinga, tetap temuan dan VO ditahan. Peta hilang padahal
  ada ejaan bunyi yang dipakai, atau perbandingan dilakukan
  tanpa normalisasi, = QC transkrip belum terbukti = belum
  lolos.
- **Konsistensi suara diukur lawan segmen pertama kelompoknya.**
  Segmen pertama tiap kelompok — narasi, dialog tiap tokoh
  penting, dan kelompok suara generik extra (apa pun label nama
  kelompok extra segmen itu) — adalah referensi suara terkunci
  kelompok itu. Setiap segmen berikutnya dalam kelompok yang
  sama, termasuk segmen dari request lanjutan/akun lain, wajib
  dibandingkan langsung ke referensi
  segmen pertama itu, bukan ke segmen sebelumnya, supaya
  pergeseran bertahap tidak lolos sebagai rantai yang masing-
  masing mirip tetangganya. Buktinya tabel per segmen yang
  disimpan di `qc-v<N>/` episode itu: kelompok/peran, id segmen referensi,
  median pitch (F0 frame bersuara) referensi, median pitch
  segmen yang dicek, selisihnya dalam semitone, dan verdict.
  Segmen lolos hanya bila dua-duanya terpenuhi: median
  pitch-nya dalam **±3 semitone** dari referensi, dan dengar
  A/B langsung lawan referensi identitas/registernya sama —
  kelas umur/jenis suara dan timbre orang yang sama; beda
  emosi, nada kalimat, atau tempo karena teksnya bukan
  pergeseran. Selisih median pitch >3 semitone, atau A/B
  terdengar orang/register lain walau angkanya masuk rentang,
  = satu temuan suara bergeser. Segmen yang terlalu pendek
  untuk median pitch yang andal tidak boleh lolos dari angka
  saja: A/B lawan referensi wajib dan verdict-nya dicatat di
  tabel. Tabel hilang, segmen tanpa baris perbandingan, atau
  perbandingan lawan segmen selain segmen pertama kelompoknya
  = konsistensi suara belum terbukti = QC belum lolos.
- **QC potong bersih fail-hard ketat (perintah user 2026-12-23,
  wajib sebelum kirim): cek audio setiap 0,1 detik seluruh VO
  dan looping sampai bersih.** Sesudah dirakit, seluruh file VO
  diperiksa per bin 0,1 detik **hanya untuk audio**
  (energi/waveform/hening), bukan sampel dan bukan hanya batas
  yang dicurigai. Cek 0,1 detik itu tidak mengklaim resolusi
  transkrip: transkrip tidak punya ketelitian per bin 0,1 detik
  dan tidak dinilai per bin — transkrip dinilai per segmen pada
  butir (f) di bawah, terpisah dari cek audio 0,1 detik. Tiap
  batas segmen wajib lolos semua ini:
  (a) kata terakhir segmen utuh sampai suku kata akhirnya —
  suku kata penutup benar-benar ada di segmen itu, bukan
  tertinggal di segmen berikutnya;
  (b) head segmen berikutnya bersih, tidak ada fragmen suku
  kata/ekor kata segmen sebelumnya nyangkut di awalnya;
  (c) jeda kecil di dalam kata (antar suku kata) TIDAK boleh
  disangka hening antar paragraf — titik potong hanya di
  hening yang terkonfirmasi sesudah kata terakhir utuh dan
  sebelum kata pertama segmen berikutnya utuh; ragu = geser
  titik potong ke hening sesudah kata itu selesai;
  (d) ekor decay kata terakhir selesai alami sampai hening,
  tidak dipangkas fade/potong mendadak. **Decay alami bukan
  cacat:** energi yang jatuh curam dalam satu bin 0,1 detik di
  akhir kata — termasuk letup/plosif dan konsonan penutup yang
  memang berhenti cepat — bukan temuan selama suku kata
  penutupnya utuh terdengar dan tidak ada klik potong/fade
  buatan. Temuan hanya bila suku kata penutup terpotong, decay
  dipangkas sebelum selesai alami, atau ada klik/fade buatan,
  diverifikasi dengar lawan audio kelompok aslinya; angka
  energi satu bin saja tidak menggagalkan decay alami;
  (e) jeda antar segmen adalah hening bersih sesudah decay
  selesai, terukur per bin 0,1 detik, bukan angka nominal,
  dan totalnya mengikuti rumus total hening di bawah — ekor
  hening potongan sumber hanya bukti titik potong bersih,
  bukan jeda yang dipertahankan di VO rakitan;
  (f) transkrip per segmen (bukan hanya per kelompok, dan
  bukan per bin 0,1 detik), sesudah
  dinormalisasi ke ejaan bunyi dengan peta terkunci yang sama,
  cocok dengan teks segmen itu yang dinormalisasi dengan cara
  yang sama, terutama kata pertama dan kata
  terakhirnya, sebagai alat bantu cek kelengkapan kata saja;
  kata terakhir/pertama yang ditandai transkrip wajib
  diverifikasi mendengar audio segmen aslinya — temuan hanya
  bila telinga membuktikan kata itu hilang/terpotong/salah
  ucap, bukan karena transkrip membacanya lain.
  Batas potong dicari dari hening energi (VAD) antar paragraf
  di audio kelompok asli, potong di tengah run hening itu,
  bukan titik tengah timestamp transkrip.
  Syarat titik potong: ekor hening tiap potongan segmen di
  audio sumber >= 0,15 detik sesudah decay selesai — itu
  hanya handle/bukti titik potongnya bersih, bukan syarat
  ekor hening dipertahankan di VO rakitan final. Syarat
  kirim: total hening antar segmen di VO rakitan persis rumus
  total hening di bawah, nol temuan di cek audio 0,1 detik,
  dan nol temuan kata/pengucapan yang terbukti di telinga per
  segmen (tanda transkrip yang terbukti salah dengar alat bukan
  temuan). **Satu temuan saja = slice ulang
  dari audio kelompok asli (tanpa generate ulang), rakit
  ulang, lalu cek ulang audio setiap 0,1 detik dan transkrip
  per segmen seluruh VO dari awal;
  looping tanpa batas putaran sampai nol temuan. Setiap
  slice/potong/sambung/rakit ulang — termasuk memangkas atau
  menyisipkan hening dan menggeser urutan segmen — membatalkan
  `vo/timing.json` dan `vo/word-alignment.json` sebelumnya:
  sesudah potong/sambung terakhir, timing dan word alignment
  wajib dihitung ulang dari file VO rakitan final hasil
  potongan itu, bukan digeser aritmetika dari alignment audio
  kelompok sebelum dipotong. Alignment yang lebih tua dari
  potong/sambung terakhir tidak sah dipakai Tahap 5/7.** User bukan
  QC: VO dengan temuan yang diketahui dilarang dikirim.
  Generate ulang hanya bila sumber generate-nya sendiri yang
  cacat, dan tetap hanya atas konfirmasi user.
- **Jeda antar dialog/narasi wajar + jeda transisi variabel
  dari naskah, dihitung dari hening bersih sesudah decay —
  rumus total hening antar segmen.** Potongan disambung urut
  naskah. **Jeda sambungan antar segmen wajib diperhatikan di
  semua sambungan — dialog ke dialog, dialog ke narasi, narasi
  ke dialog, narasi ke narasi — wajar, terasa, dan tidak terlalu
  dekat/rapat** sampai segmen berikutnya terdengar menempel
  aneh sesudah segmen sebelumnya (sambungan rapat sekitar
  0,08 detik terbukti terdengar tidak ada jedanya dan aneh).
  Total hening bersih antar segmen di VO rakitan, diukur dari
  decay ekor kalimat sebelumnya selesai sampai kata pertama
  segmen berikutnya mulai (termasuk hening head segmen
  berikutnya yang dipertahankan), adalah:

  total hening bersih = durasi ruang transisi terencana di
  VISUAL titik itu bila pindah tempat/waktu; jeda sambungan
  wajar bila bukan pindah tempat/waktu — patokannya 0,55 detik
  bila pembicara/role berganti dan 0,45 detik bila role yang
  sama berurutan, boleh digeser sedikit mengikuti napas/
  konteks kalimatnya selama tetap terasa wajar dan tidak
  terlalu dekat.

  Jeda sambungan wajar itu bukan jeda transisi: emosi/situasi
  berubah tetap tidak menambah jeda transisi, tapi sambungan
  segmennya tetap diberi jeda wajar di atas, tidak ditempel
  rapat. Di titik pindah tempat/waktu, ekor hening sumber
  terhitung di dalam total ruang transisi terencana, tidak
  ditambahkan di atasnya: totalnya bukan ekor hening + ruang
  transisi, dan ruang transisi tetap variabel mengikuti
  kebutuhan perpindahan itu, bukan satu angka rata. Jeda tidak
  dihitung dari akhir ucapan sebelum decay selesai dan bukan
  angka nominal yang decay-nya masih terdengar. Jeda
  dimasukkan/dipangkas pas nyambung, bukan di dalam generate,
  dan jeda bisa diatur bebas pas merakit, tidak tergantung
  durasi VO segmennya. Total hening terukur yang meleset dari
  rumus ini — sambungan bukan transisi yang terlalu dekat/
  menempel, jeda sambungan yang hilang, atau total transisi
  meleset dari durasi terencananya — = satu temuan QC.
- **Timing + word alignment disimpan.** `vo/timing.json` per
  segmen (peran, teks, file, start/end, durasi) plus per
  sambungan antar segmen (jenis sambungan: transisi pindah
  tempat/waktu, ganti pembicara/role, atau role sama berurutan;
  durasi ruang transisi terencana atau jeda sambungan wajarnya,
  total hening bersih terukurnya);
  `vo/word-alignment.json` word-level yang dihitung dari file
  VO rakitan final sesudah potong/sambung terakhir untuk
  subtitle Tahap 7 dan aksi/mulut Tahap 5. Alignment dari audio
  kelompok sebelum dipotong/disambung, atau timestamp lama yang
  hanya digeser mengikuti offset sambungan, bukan alignment
  final: tiap potong/sambung/rakit ulang sesudahnya mewajibkan
  hitung ulang alignment (dan timing) dari audio rakitan hasil
  potongan terakhir itu sebelum dipakai tahap berikutnya.

**Gate 4 (fail-hard):** hasil VO lengkap hanya boleh dikirim ke
user untuk dicek dan disetujui sesudah **semua** cek wajib
Tahap 4 ini lolos seluruhnya dengan **nol temuan** — tidak ada
cek wajib yang boleh tertinggal di luar gate, dan bukti yang
hilang berarti ceknya belum terbukti = belum lolos:

(a) **Pengelompokan:** narasi satu kelompok tersendiri, dialog
tiap tokoh penting satu kelompok sendiri (narasi+dialog tidak
digabung), seluruh dialog extra satu kelompok suara generik
tersendiri dengan label nama kelompoknya tetap di teks
kelompok, `vo/timing.json`, dan word alignment (tanpa dialog
extra = kelompok generik tidak dibuat); tidak ada generate per
peran/per segmen/per baris satu-satu.

(b) **Cek limit/kuota + preflight:** sisa limit tiap akun
ElevenLabs dan kuota tiap konektor Gemini dicek sebelum tes
suara dan sebelum generate full, kebutuhan tes (maksimal 50
karakter per model/voice, kecuali user eksplisit memerintahkan
tes dialog utuh) dan seluruh teks terucap termasuk ejaan bunyi
dihitung (request Gemini maksimal 3.500 karakter, pecah
seminimal mungkin di batas paragraf), dan tabel preflight per
akun/konektor/request tersimpan di `qc-v<N>/` episode itu
(akun/konektor, mesin, sisa limit/kuota sebelum generate,
karakter/request terpakai, sisa sesudahnya). Tabel hilang,
generate tanpa cek sebelumnya, tes melebihi batasnya, atau
akun/konektor dibebani melebihi sisa limit/kuotanya = belum
lolos.

(c) **Resep `vo/VOICES.md`:** resep tiap peran penting dan resep
generik extra tertulis di `vo/VOICES.md` sebelum generate
pertama dan dipakai identik di semua request peran/kelompok itu
(mesinnya — ElevenLabs `eleven_v4` atau Gemini
`gemini-3.8-flash-tts` — voice/voice ID, bahasa VO dan bahasa
voice, settingnya — ElevenLabs stability 0,3, style 0,5,
similarity 0,85, speaker boost on; Gemini style direction hidup
natural tidak robot tempo normal terkendali persis tertulis —
format teks); satu tokoh satu mesin terkunci, campuran mesin
antar tokoh boleh; suara antar peran penting beda, extra satu
suara generik yang sama; **bahasa VO dan bahasa voice tiap
peran wajib sesuai bahasa naskah** (naskah Indonesia VO/voice
Indonesia, naskah Inggris VO/voice Inggris) dan bahasa teks tes
suara wajib mengikuti bahasa naskah. `VOICES.md` hilang, resep
berubah antar request sekelompok, tokoh ganti mesin di tengah
episode, suara peran tertukar/sama, atau bahasa VO/voice/teks
tes tidak sesuai bahasa naskah = belum lolos.

(d) **Mesin + akun/konektor + retry:** mesin terkunci per
kelompok — ElevenLabs `eleven_v4` setting hidup stability 0,3,
style 0,5, similarity 0,85, atau Gemini `gemini-3.8-flash-tts`
style direction hidup natural tidak robot tempo normal
terkendali lewat `speech_metadata.style` — di semua request
kelompok itu, tidak diganti diam-diam (ganti mesin/voice/
bahasa/setting hanya persetujuan user) dan **mesin
multilingual dilarang**; pembagian/rotasi hanya ke
akun/konektor mesin yang sama yang sisa limit/kuotanya sudah
dicek dan cukup, dengan resep sama persis, dan retry/rotasi
request yang sama hanya bila terbukti belum tergenerate —
status tidak terbukti tidak boleh di-retry otomatis dan generate
ulang hanya atas konfirmasi user. Catatan per request
(kelompok/peran, akun/konektor, mesin, voice/voice ID, bahasa,
status retry/rotasi) tersimpan di `qc-v<N>/` episode itu;
catatan hilang, mesin/akun/konektor/voice di luar aturan ini,
atau retry tanpa bukti belum tergenerate = belum lolos.

(e) **Setting, tempo, tanda baca, ejaan bunyi:** setting
terkunci resepnya (ElevenLabs setting hidup stability 0,3,
style 0,5, similarity 0,85; Gemini style direction hidup
natural tidak robot, bahasa VO mengikuti bahasa naskah, tempo
normal terkendali tidak kecepetan, tanpa arahan tempo cepat),
arahan emosi/style tidak ditulis di teks terucap; tempo tiap
segmen terukur kata/detik di `qc-v<N>/` dan tidak ada segmen
kecepetan (di atas 2,8 kata/detik atau naik tajam lawan median
kelompoknya sampai kata terdengar rapat/menyatu); tanda baca
naskah dipertahankan apa adanya di teks TTS (tidak dibuang/
diratakan, tidak bertumpuk, tanpa simbol teknis terbaca
literal); ejaan bunyi kata rawan konsisten di semua kelompok
dan peta normalisasi terkunci tersimpan bareng `vo/` (peta
hilang padahal ejaan bunyi dipakai = belum lolos).

(f) **Transkrip alat bantu + pengucapan di telinga +
konsistensi suara + urutan:** transkrip per segmen dan per
kelompok, sesudah dinormalisasi ke ejaan bunyi memakai peta
terkunci yang sama, cocok dengan teks pembanding yang
dinormalisasi dengan peta yang sama — bukan dibandingkan mentah
lawan ejaan asli — sebagai cek kelengkapan/urutan kata saja;
**pengucapan jangan diandalkan dari transkrip** (transkrip
tidak 100% benar): tanda transkrip diverifikasi mendengar
audio aslinya dan temuan pengucapan hanya yang terbukti di
telinga, tanda yang terbukti salah dengar alat bukan temuan;
konsistensi suara terbukti diukur
lawan segmen pertama kelompoknya (tabel per segmen tersimpan
di `qc-v<N>/` episode itu: tiap segmen sesudah segmen pertama median
pitch-nya dalam ±3 semitone dari referensi segmen pertama
kelompoknya dan A/B identitas/registernya sama; segmen tanpa
baris perbandingan = belum lolos); urutan segmen persis naskah.

(g) **Potong bersih + ekor hening + total hening:** cek audio
setiap 0,1 detik seluruh VO looping sampai bersih — transkrip
dinilai per segmen, bukan per bin 0,1 detik — (kata terakhir
utuh sampai suku kata akhir, tidak ada fragmen di head segmen
berikutnya, jeda dalam kata tidak jadi titik potong, decay
alami termasuk letup/plosif bukan cacat dan hanya decay yang
dipangkas fade/potong mendadak yang temuan); ekor hening tiap
potongan segmen di audio sumber >= 0,15 detik sesudah decay
selesai sebagai handle/bukti titik potong bersih; dan total
hening bersih tiap sambungan antar segmen di VO rakitan persis
rumus total hening: durasi ruang transisi terencana di titik
pindah tempat/waktu; jeda sambungan wajar tidak terlalu dekat
di sambungan bukan transisi — patokan 0,55 detik ganti
pembicara/role dan 0,45 detik role sama berurutan, termasuk
dialog ke narasi dan narasi ke dialog — ekor hening >= 0,15
detik potongan sumber itu hanya bukti titik potong, dipangkas/
terhitung di dalam total itu, tidak ditambahkan di atasnya.
Ekor hening sumber <0,15 detik, sambungan terlalu dekat/
menempel, atau total hening meleset dari rumus = belum lolos.

(h) **Timing + word alignment:** `vo/timing.json` lengkap per
segmen (peran, teks, file, start/end, durasi) dan per sambungan
(jenis sambungan, titik mulai ruang, durasi hening bersihnya),
cocok
dengan VO rakitan final yang dikirim; `vo/word-alignment.json`
word-level lengkap untuk seluruh VO, dihitung ulang dari file
VO rakitan final sesudah potong/sambung terakhir (bukan dari
audio kelompok sebelum dipotong dan bukan timestamp lama yang
digeser aritmetika). File hilang, segmen/transisi/kata
terlewat, timing tidak cocok dengan file final, atau alignment
lebih tua dari potong/sambung terakhir = belum lolos.

Satu temuan saja pada cek mana pun di atas = VO ditahan,
diperbaiki dari audio asli bila cacat potong/rakit, lalu seluruh
VO di-QC ulang dari awal; looping tanpa batas putaran sampai nol
temuan. VO cacat dilarang dikirim ke user, dengan atau tanpa
catatan kekurangan. Bila sumber generate-nya sendiri yang cacat,
VO tetap ditahan, blocker-nya dilaporkan tanpa mengirim VO
cacat itu, dan generate ulang hanya dilakukan atas konfirmasi
user. Belum disetujui user = timing animasi belum dikunci.
Persetujuan user mengunci file VO rakitan persis itu beserta
`vo/timing.json` + `vo/word-alignment.json` pasangannya
(Prinsip 9); memotong/menyambung/mengenerate ulang VO sesudah
disetujui membuat versi VO baru yang wajib Gate 4 dan
persetujuan ulang, dan menggugurkan animasi, mix, subtitle,
dan final yang dibuat dari versi sebelumnya.
---

## Tahap 5 — Animasi interaksi kontinu + camera movement CAS

Tool: **Remotion + three.js** (@remotion/three) di proyek cas /
salinan template per episode (Kebutuhan teknis), komposisi per
episode versi baru.

**Movement kameranya CAS persis, bukan terinspirasi**, dan style
animasinya sama persis CAS (char Tahap 2, dunia/post Tahap 3).
Sesudah Gate 5.0 PASS, shot plan ditulis di `story.ts` salinan template dengan struktur
CAS: `SHOTS` (id, frame a/b, light day/golden/interior/malam
turunan Tahap 3a, mode cast, tau
waktu cerita), `XFADE`, `FLASH_AT`, `CAMS`, `KICKS`, `DOF`/
`dofAt`, `FOREGROUND`. Isi shot-nya dari skrip fiksi; grammar
kameranya tidak dilonggarkan.

### 5.0. Kontrak penerjemahan naskah ke animasi — WAJIB sebelum `story.ts`

Bagian ini adalah penghubung wajib antara `SCRIPT.md` yang sudah
terkunci dan kode animasi. Tanpanya, deskripsi adegan mudah berubah
menjadi gambar umum yang tidak menjalankan kejadian dalam naskah.
**Deskripsi visual yang bagus, still yang mirip, dan kamera yang
bergerak tidak membuktikan bahwa aksi naskah sudah dianimasikan.**

**Urutan prioritas saat ada instruksi yang tampak bertabrakan:**
1. `SCRIPT.md` episode yang sudah disetujui adalah sumber kebenaran
   kejadian dan urutannya.
2. Baris `VISUAL` adalah spesifikasi utama untuk aksi fisik, blocking,
   posisi tokoh, properti, kontak, dan apa yang harus terlihat.
3. Baris `NARASI`/`DIALOG` adalah sumber suara, kata pemicu, emosi,
   dan timing. Baris itu tidak memberi izin menambah kejadian fisik
   yang tidak ada di `VISUAL`.
4. Grammar kamera CAS, look, dan QC mengatur **cara memfilmkan**
   kejadian tersebut; semuanya tidak boleh mengubah, mengganti,
   menghilangkan, atau mendahului kejadian naskah.

#### A. Buat `animation/visual-execution-map.md` sebelum menulis animasi

Baca seluruh `SCRIPT.md` episode dari awal sampai akhir. Jangan mulai
mengubah/menulis `story.ts`, membuat keyframe, atau render sebelum peta
ini lengkap. Jangan hanya mengandalkan ringkasan, premis, judul beat,
atau ingatan dari pembacaan sebelumnya.

Peta harus berisi **setiap** beat dan **setiap** baris `VISUAL` dalam
urutan asli, tanpa satu pun yang dilewati. Beri ID stabil:
- Beat: `B01`, `B02`, dan seterusnya.
- Baris `VISUAL`: `V001`, `V002`, dan seterusnya.
- Aksi atomik yang diekstrak dari satu baris `VISUAL`: `A001`,
  `A002`, dan seterusnya.
- Baris terucap: `L001`, `L002`, dan seterusnya, untuk setiap baris
  `NARASI` dan `DIALOG`.

Satu baris `VISUAL` dapat memuat beberapa aksi. Pecah menjadi langkah
atomik sesuai tanda urutan dan makna kalimatnya; **jangan diringkas**
menjadi kalimat seperti "tokoh beraktivitas", "mereka berinteraksi",
"suasana kantor", atau "tokoh bereaksi". Untuk setiap aksi atomik,
catat sekurang-kurangnya:

| Field wajib | Isi yang harus ditulis |
|---|---|
| `source` | ID baris `VISUAL` + kutipan instruksi aslinya yang relevan |
| `actor` | Tokoh/extra yang benar-benar melakukan aksi |
| `verb` | Aksi konkret: mengambil, meletakkan, menunjuk, membuka, menoleh, berjalan, mengetuk, dan seterusnya |
| `target` | Benda/tokoh/permukaan yang menjadi sasaran aksi; tulis `none` bila memang tidak ada |
| `start_state` | Posisi, pose, tangan yang digunakan, dan keadaan awal benda sebelum aksi |
| `ordered_steps` | Urutan gerakan, termasuk reach → contact/grasp → move → release bila relevan |
| `contact` | Titik kontak tangan/kaki/benda dan frame kontak bila ada |
| `end_state` | Posisi/pose akhir tokoh dan posisi/keadaan akhir benda |
| `continuity` | Aksi/posisi sebelumnya yang harus diteruskan; jangan reset tanpa perintah naskah |
| `voice_anchor` | ID `Lxxx` atau kata/kalimat VO pemicu bila aksi memang terkait ucapan; tulis `visual-only` bila tidak ada pemicu lisan |
| `frame_window` | Diisi setelah VO final: frame mulai, frame kontak/puncak, dan frame selesai; jangan menebak sebelum word-alignment tersedia |

Buat juga dua daftar yang bisa diperiksa silang:
- **Cast/blocking ledger:** siapa hadir/tidak hadir di tiap beat, posisi relatif
  kiri/kanan/depan/belakang, arah hadap, titik masuk/keluar, dan posisi akhir.
- **Prop-state ledger:** setiap properti penting dengan ID, posisi awal,
  siapa yang memegangnya, perpindahan/penggunaan sesuai urutan naskah,
  siapa yang memegangnya sesudah aksi, dan posisi akhir. Properti tidak
  boleh teleport, berganti tangan, muncul, hilang, atau berubah isi tanpa
  instruksi `VISUAL` yang menjadi sumbernya.

#### B. Aturan cakupan — tidak boleh ada aksi yang hilang atau ditambah

- Setiap tindakan yang tertulis di `VISUAL` wajib menjadi satu atau lebih
  aksi terpisah di peta dan wajib tampak bergerak di timeline akhir.
  Contoh: "mengambil pulpen lalu menunjuk layar" bukan satu aksi umum;
  harus ada reach/grasp/lift lalu pointing dengan pulpen itu, dalam urutan.
- Jika satu baris memerintahkan beberapa tokoh atau beberapa properti
  bergerak, masing-masing dicatat sendiri. Aksi simultan hanya boleh
  simultan bila naskah memang menyatakannya atau urutannya secara jelas
  memungkinkan; jangan mengubah aksi berurutan menjadi simultan.
- Detail angka, teks papan/layar, label, isi buku/chat, warna, dan arah
  yang dinyatakan di naskah harus sama persis dan terbaca saat diminta.
  Jangan mengganti teks, mengarang isi layar, atau memakai tulisan acak.
- Semua aksi tangan harus memiliki target dan titik kontak yang benar.
  Jangan membuat tangan menyentuh benda sebelum benda itu berada dalam
  jangkauan atau sebelum benda diambil sesuai urutan.
- Jangan mengganti aksi literal dengan simbol, montage, cutaway, reaksi
  generik, atau pose diam. Jangan mengganti "menulis" menjadi sekadar
  memegang buku; jangan mengganti "meletakkan" menjadi benda menghilang.
- Tidak boleh ada aksi/gestur/prop baru hanya agar adegan terlihat ramai,
  agar karakter bergerak, atau agar angka QC terpenuhi. Jika gerakan tidak
  punya sumber `Vxxx`, gerakan itu tidak boleh dibuat.
- Baris `NARASI`/`DIALOG` dipetakan ke `Vxxx` yang sedang berlangsung atau
  ke aksi `Axxx` yang menjadi pemicunya. Bila narasi hanya menjelaskan
  pikiran/keadaan abstrak dan naskah tidak menulis tindakan baru, gunakan
  aksi yang memang sedang berlangsung, ekspresi yang sesuai, atau hold
  yang disengaja. **Jangan menciptakan gerakan, benda, lokasi, flashback,
  atau visual metaforis baru** untuk setiap kalimat narasi.
- Satu aksi dapat berlangsung di bawah beberapa kalimat VO bila memang
  begitu urutan ceritanya. Tidak ada kewajiban membuat satu aksi baru
  untuk setiap frasa VO. Sebaliknya, satu kalimat VO yang panjang tidak
  boleh menghapus beberapa langkah fisik yang sudah ditulis berurutan
  dalam `VISUAL`.
- Jika instruksi `VISUAL` memang ambigu secara material dan gerakan fisik
  tidak bisa dipastikan dari naskah, jangan mengarang. Pertahankan keadaan
  paling konservatif yang tidak menambah kejadian, catat blocker spesifik
  di peta, dan minta hanya klarifikasi yang benar-benar diperlukan.

#### C. Bentuk timeline yang wajib dihasilkan

Sesudah VO final dan word-alignment tersedia, lengkapi frame untuk setiap
aksi `Axxx`. Untuk aksi yang terkait ucapan, gunakan kata/frasa pemicu yang
benar dari alignment. Untuk aksi yang tidak diucapkan, jadwalkan menurut
urutan dan durasi yang tertulis di `VISUAL` serta ruang transisi yang telah
ditentukan di Tahap 1. Jangan menebak timestamp dan jangan membuat semua
aksi berdurasi sama.

Setiap aksi fisik harus dapat dibaca sebagai rangkaian **awal → gerak →
kontak/hasil → akhir**. Satu aksi yang memindahkan benda harus menunjukkan
benda sebelum, selama, dan sesudah perpindahan. Aksi yang panjang boleh
memiliki beberapa keyframe dan pose antara, tetapi urutannya tidak boleh
berubah. Gerakan kontinu satu lokasi tetap satu interaksi utuh; pembagian
aksi atomik adalah pembagian instruksi/timeline, **bukan alasan membuat
cut** per aksi atau per klausa.

Simpan sekurang-kurangnya:
- `animation/visual-execution-map.md` — daftar lengkap `B/V/A/L` dan
  state/urutan aksi.
- `animation/action-timeline.csv` atau tabel setara — ID aksi, sumber
  `Vxxx`, actor, start/contact/end frame, target, dan hasil yang tampak.
- `animation/coverage-report.md` — jumlah baris `VISUAL` sumber,
  jumlah aksi atomik, jumlah aksi yang sudah dipetakan ke timeline,
  jumlah aksi yang terbukti tampil, serta semua pengecualian yang
  mempunyai alasan kutipan naskah.

#### D. Gate kelengkapan sebelum render

Gate hanya PASS bila seluruh syarat ini terbukti:
1. 100% beat dan baris `VISUAL` ada di peta, urutannya sama dengan naskah.
2. 100% aksi fisik yang tertulis di `VISUAL` mempunyai ID `Axxx`,
   state awal/akhir, dan rentang frame.
3. 100% properti penting mempunyai jejak state dari awal sampai akhir
   adegan; tidak ada teleport, swap, atau perubahan tanpa sumber.
4. 100% baris `NARASI`/`DIALOG` mempunyai anchor visual yang jelas;
   anchor boleh aksi yang berlanjut atau hold yang memang sesuai isi
   naskah, bukan kewajiban menciptakan aksi baru.
5. Tidak ada aksi animasi tanpa rujukan `Vxxx`; tidak ada baris `VISUAL`
   atau langkah aksi yang hilang.
6. Dua pemeriksa membandingkan peta langsung dengan `SCRIPT.md`:
   implementer memeriksa seluruh naskah, lalu verifier fresh memeriksa
   ulang dari sumber naskah (bukan hanya menyetujui peta implementer).

Simpan daftar baris `VISUAL` yang diperiksa, total hitungan, dan verdict
PASS/FAIL. Angka coverage yang tidak 100%, peta yang hanya berupa ringkasan
scene, atau klaim "sudah sesuai naskah" tanpa tabel silang = Gate 5 belum
lolos dan render full tidak boleh dimulai.

#### E. Penerapan di `story.ts`

`story.ts` harus menyimpan hubungan langsung dari `Axxx` ke keyframe/pose
karakter dan gerak prop yang mengerjakannya. Setiap blok aksi memiliki ID
sumber komentar/data, actor, target, frame mulai-selesai, state awal-akhir,
dan urutan kontak. Jangan menaruh seluruh aksi satu beat dalam satu fungsi
pose generik atau hanya menulis daftar `SHOTS` lalu menganggap animasinya
sudah dibuat. `SHOTS` mengatur batas scene/camera; `Axxx` mengatur kejadian
fisik di dalam scene tersebut. Camera keys tidak boleh menggantikan
keyframe aksi karakter atau properti.

#### F. Kunci naskah hasil produksi Muse AI untuk setiap episode (berlaku untuk semua cerita)

`SCRIPT.md` yang menjadi sumber animasi adalah **naskah episode yang dihasilkan
Muse AI sendiri melalui Tahap 1/Gate 1 skill `Fiksi`**. Alur ini tidak
mengharuskan user mengirim atau mengunggah naskah eksternal. Skill yang sama
bertanggung jawab membuat naskah, memeriksa naskah, mengunci versi finalnya,
lalu meneruskan naskah yang sama ke seluruh tahap produksi visual/animasi.

- **Episode yang sedang berjalan:** pertahankan naskah episode yang sudah
dihasilkan Muse AI dari workflow `Fiksi` sebelumnya dan sudah ditetapkan
sebagai naskah aktif episode tersebut. `script.md`/`SCRIPT.md` yang sudah
menjadi sumber produksi tetap dipakai; jangan menulis ulang, mengganti,
meringkas, atau meminta user mengirim ulang naskah itu hanya karena skill
diperbarui. Bila file episode saat ini bernama
`script.md`, gunakan file itu dan buat salinan kerja byte-for-byte bernama
`SCRIPT.md` hanya bila struktur pipeline membutuhkan nama kanonis tersebut.
- **Episode baru:** jalankan Tahap 1 sesuai skill `Fiksi` yang aktif untuk
menghasilkan naskah baru. Loloskan seluruh pemeriksaan Gate 1, simpan hasil
final teknis sebagai `episodes/<episode>/SCRIPT.md`, lalu lanjutkan produksi.
Jangan mengambil `script.md` contoh/template dari bundle skill sebagai naskah
episode dan jangan melewati Tahap 1 pada episode baru.
- Setelah naskah Tahap 1 lolos Gate 1, Muse AI otomatis membuat
`episodes/<episode>/script-lock.json` minimal berisi:
  `{"approved":true,"source":"Muse AI Fiksi Gate 1","source_filename":"SCRIPT.md","sha256":"<SHA-256 byte SCRIPT.md>"}`.
  Ini metadata internal pipeline, bukan tugas user. Jangan meminta user
  menghitung hash, mengisi file lock, mengunggah ulang naskah, atau memilih
  sumber eksternal.
- Semua peta, timeline, kode, render, dan QC episode harus memakai salinan
  `SCRIPT.md` yang hash-nya cocok dengan `script-lock.json`. Jalankan
  validator sebelum animatic. Hash berbeda berarti ada perubahan naskah:
  hentikan render, identifikasi revisi yang memang dibuat pada Tahap 1, lalu
  bangun ulang lock dan seluruh turunan visual/animasi dari versi final baru.
  Jangan diam-diam kembali ke template, contoh, ringkasan, atau versi lama.
- Bila satu episode mempunyai beberapa draf, gunakan versi final terbaru
  yang **lolos Gate 1 dalam workflow episode itu**, bukan sekadar file dengan
  timestamp terbaru. Draf yang belum lolos Gate 1 tidak boleh menjadi sumber
  animasi. Revisi naskah yang diminta user harus kembali melewati Gate 1
  sebelum lock dan peta animasi diperbarui.
- Aturan ini generik: jumlah beat, scene, lokasi, tokoh, baris `VISUAL`,
  dan aksi mengikuti naskah tiap episode. Jangan mengasumsikan tujuh beat,
  Dontol, nama tokoh, jumlah adegan, atau struktur khusus contoh tertentu.
- Bila naskah berubah setelah pemetaan, hash lock tidak diperbarui begitu
  saja. Buat ulang source lock, seluruh peta/sequence/action/timeline,
  `story.ts`, animatic, dan semua gate Tahap 5 dari awal. Jangan membawa
  aksi atau timing dari versi naskah sebelumnya.

#### G. Kunci urutan scene secara eksplisit

Buat `animation/scene-sequence.json` sebagai data urutan yang dibaca renderer,
bukan hanya tabel dokumentasi. Format minimum:

```json
{
  "schema_version": 1,
  "script_sha256": "<hash SCRIPT.md>",
  "fps": 30,
  "total_frames": 12345,
  "beats": [
    {"id":"B01","sequence_index":0,"start_frame":0,"end_frame":899}
  ],
  "scenes": [
    {"id":"S001","beat_id":"B01","sequence_index":0,
     "start_frame":0,"end_frame":899,"visual_ids":["V001","V002"]}
  ],
  "visuals": [
    {"id":"V001","beat_id":"B01","scene_id":"S001",
     "sequence_index":0,"source_text":"<kutipan VISUAL persis>",
     "action_ids":["A001"],"start_frame":0,"end_frame":420}
  ],
  "holds": []
}
```

Itu contoh struktur, bukan jumlah beat atau frame baku. Buat semua entry
secara dinamis dari naskah episode. `sequence_index` adalah nomor urut sumber
naskah, bukan nomor urut berdasarkan lokasi, waktu kronologis dunia cerita,
kemudahan render, atau urutan file. Setiap `SHOTS`/scene pada `story.ts` wajib
membawa `sceneId`, `sequenceIndex`, `beatId`, dan `sourceVisualIds`; renderer
mengambil batas scene dan urutannya dari `scene-sequence.json`. Urutan scene,
visual, dan beat yang tampil wajib sama dengan urutan pembacaannya di
`SCRIPT.md`.

Flashback, flash-forward, montage, atau lompatan waktu hanya boleh muncul
pada titik yang memang ditulis naskah. Itu mengubah waktu di dalam cerita,
bukan posisi adegan dalam urutan penceritaan: jangan memajukan adegan dari
beat/visual masa depan, membocorkan payoff, atau menyusun ulang cerita hanya
karena scene berbagi lokasi/tokoh. Transisi yang tertulis tetap dipertahankan;
transisi yang tidak ditulis tidak boleh diciptakan. Setiap Vxxx dimasukkan
tepat satu kali ke `scenes[].visual_ids` dan muncul tepat satu kali di daftar
`visuals`, dalam urutan sumber. Setiap record visual wajib memiliki `action_ids`
yang berisi seluruh Axxx hasil atomisasi baris tersebut sesuai urutan; array
kosong hanya untuk visual non-aksi/hold dengan alasan eksplisit. Validator
mencocokkan daftar ini persis dengan `action-events.json`, agar peta visual
dan data aksi runtime tidak bisa berbeda diam-diam.

#### H. Jadikan data aksi sebagai sumber gerak runtime

Buat `animation/action-events.json`. File ini adalah **input runtime yang
menggerakkan karakter dan properti**, bukan laporan yang dibuat setelah
`story.ts`. Setiap aksi atomik harus memiliki satu record minimum:

```json
{
  "schema_version": 1,
  "script_sha256": "<hash SCRIPT.md>",
  "actions": [
    {
      "id":"A001", "source_visual_id":"V001", "beat_id":"B01",
      "scene_id":"S001", "sequence_index":0, "subsequence_index":0,
      "actor":"<nama tokoh>", "actor_id":"character-001",
      "verb":"take", "target":"<nama prop>", "target_id":"prop-001",
      "start_frame":10, "contact_frame":24, "requires_contact":true,
      "release_frame":null, "end_frame":48,
      "simultaneous_group":null, "implemented":true,
      "motion_keyframes":[
        {"frame":10,"actor_transform":{"position":[0,0,0],"pose":"reach_start"},
         "target_transform":{"position":[0,0,0],"state":"on_table"}},
        {"frame":24,"actor_transform":{"position":[0,0,0],"pose":"grasp"},
         "target_transform":{"position":[0,0,0],"state":"grasped"}},
        {"frame":48,"actor_transform":{"position":[0,0,0],"pose":"lift_end"},
         "target_transform":{"position":[0,1,0],"state":"held"}}
      ]
    }
  ]
}
```

`actor_id` dan `target_id` adalah ID runtime stabil yang menunjuk rig tokoh
serta mesh/prop sebenarnya; `target_id` boleh `null` hanya untuk aksi tanpa
target. Ganti nilai contoh dengan koordinat, rotasi, pose, pivot, dan state
yang benar-benar dipakai di scene. Minimal tiga keyframe **dengan nilai
transform/pose aktual**, bukan label aksi saja; untuk kontak wajib ada
keyframe pada frame kontak, dan aksi pemindahan benda wajib memperlihatkan
state sebelum, saat, serta setelah perpindahan. `contact_frame`/`release_frame` boleh `null`
hanya bila jenis aksi memang tidak memiliki kontak/pelepasan; jelaskan
semantiknya melalui `requires_contact` dan field geraknya. Urutan record aksi
mengikuti urutan sumber; `subsequence_index` membedakan beberapa aksi dari
satu Vxxx. `simultaneous_group` hanya diisi bila naskah memang menyatakan
atau jelas mengizinkan aksi bersamaan.

`story.ts` wajib mengimpor `scene-sequence.json` dan `action-events.json`,
lalu **benar-benar memakai** `sceneSequence.scenes` untuk membatasi scene
serta `actionEvents.actions` untuk menghitung pose/transform setiap frame.
Gunakan frame absolut Remotion (`useCurrentFrame()`/frame komposisi) dan
fungsi deterministik untuk mengevaluasi keyframe pada frame tersebut
(misalnya interpolasi posisi, rotasi, pose, dan state prop). Jangan
mengandalkan state yang bertambah setiap render, waktu dinding, urutan render,
`Math.random`, atau efek samping mutable: satu frame harus menghasilkan
hasil identik ketika dirender sendiri, dalam chunk berbeda, maupun render
full. Jika `useCurrentFrame()` dipanggil di dalam `Sequence`, ubah ke frame
absolut komposisi dengan offset parent yang benar; jangan membandingkan
frame lokal scene dengan `start_frame` global. Sekadar menulis Axxx di
komentar, mengimpor JSON tanpa menggunakannya, atau membuat
`action-timeline.csv` sesudah animasi tidak memenuhi kontrak.

Pola runtime yang wajib diwujudkan (sesuaikan nama komponen dan properti
rig yang memang ada di proyek, jangan menyalin API palsu):

```ts
const frame = useCurrentFrame(); // frame absolut komposisi
const activeScene = sceneSequence.scenes.find(
  (scene) => frame >= scene.start_frame && frame <= scene.end_frame,
);
const actionsAtFrame = actionEvents.actions
  .filter((action) => frame >= action.start_frame && frame <= action.end_frame)
  .map((action) => ({
    action,
    actorTransform: evaluateMotionKeyframes(action.motion_keyframes, frame, "actor_transform"),
    targetTransform: evaluateMotionKeyframes(action.motion_keyframes, frame, "target_transform"),
  }));
```

`evaluateMotionKeyframes` harus mengambil nilai numeric per sumbu dari
keyframe lalu menginterpolasikannya berdasarkan frame (misalnya Remotion
`interpolate(..., {extrapolateLeft:"clamp", extrapolateRight:"clamp"})`);
pose/state kategorikal memakai perpindahan diskret pada keyframe yang tepat,
bukan interpolasi teks. Hasilnya wajib benar-benar dipasang pada transform
root/bone rig karakter dan pivot/mesh properti yang tepat, bukan hanya
dihitung lalu dibuang. Render setiap tokoh dan prop memakai `actor_id`/
`target_id` stabil, bukan pencocokan nama bebas.

State properti bersifat persisten: pada frame sebelum aksi, gunakan state
awal; saat aksi, evaluasi transform yang sedang berjalan; sesudah aksi,
pertahankan end-state keyframe terakhir sampai aksi berikutnya mengubahnya.
Jangan reset posisi/ownership karena scene baru atau pergantian kamera.
Aksi simultan yang menulis transform object yang sama harus punya aturan
komposisi eksplisit dan tidak saling menimpa; konflik yang tidak dapat
diselesaikan = FAIL, bukan pilih nilai secara acak. `scene-sequence.json`
menentukan scene yang aktif, tetapi tidak boleh menjadi alasan mereset state
karakter atau properti yang memang berlanjut antar-scene.

Untuk setiap gerakan fisik, renderer harus memperagakan tahap relevannya:
- mengambil: tangan mendekat → mencapai objek → kontak/grasp → objek terangkat;
- meletakkan: objek dibawa ke target → kontak dengan permukaan → dilepas →
  objek tetap di tempat;
- menyerahkan/menerima: objek berpindah dari penguasaan satu tokoh ke tokoh
  lain pada kontak yang terlihat; tidak boleh muncul di tangan penerima lebih
  awal atau menghilang dari pemberi tanpa perpindahan;
- membuka/menutup: bagian bergerak benar-benar berputar/bergeser pada engsel,
  rel, atau pivot yang benar; bukan mengganti model utuh;
- menulis/menempel/menunjuk/menghitung: alat, tangan, dan target benar-benar
  bergerak/berkontak sesuai urutan; bukan sekadar pose memegang alat;
- berjalan/berpindah: root/body dan langkah kaki menempuh ruang dengan kaki
  menapak; bukan hanya menggeser karakter sambil kaki meluncur.

Gerak kamera, zoom, cut, crossfade, perubahan ekspresi saja, opacity fade,
pergantian still/model, atau pose awal-akhir tanpa lintasan gerak **tidak
pernah dihitung sebagai eksekusi aksi fisik**. Jangan menambahkan anatomi atau
kemampuan rig yang tidak tersedia; patuhi batas rig CAS yang sudah tercatat.
Jika aksi tertentu tidak dapat dieksekusi oleh rig/tool yang tersedia, catat
blocker spesifik dan tahan gate. Jangan menandai `implemented=true` sampai
kode benar-benar memakainya. Data timeline CSV harus diturunkan dari JSON
runtime yang sama; jangan membuat dua sumber waktu yang dapat berbeda.

#### I. Validasi struktur sebelum animatic

Jalankan validator yang disertakan dalam paket skill dari root skill:

```bash
python references/validate-animation-contract.py \
  --script episodes/<episode>/SCRIPT.md \
  --script-lock episodes/<episode>/script-lock.json \
  --sequence episodes/<episode>/animation/scene-sequence.json \
  --actions episodes/<episode>/animation/action-events.json \
  --timeline episodes/<episode>/animation/action-timeline.csv \
  --story src/videos/<episode>/story.ts
```

Sesuaikan path `--story` ke file renderer episode yang benar. Validator
memeriksa hash script, relasi beat/scene/visual/action, cakupan hold,
frame/keyframe, sinkron CSV terhadap JSON runtime, dan pemakaian data di
`story.ts`. Exit code bukan 0 = animatic dilarang. PASS validator hanya
membuktikan kontrak struktural; itu **bukan bukti visual** bahwa gerakan
benar-benar terjadi dan tidak menggantikan verifier fresh yang membaca
ulang `SCRIPT.md` lalu menonton animatic dari awal sampai akhir.

#### J. Pemeriksaan runtime wajib: animatic full-episode

Setelah still pra-render lolos dan validator PASS, render satu animatic
**seluruh durasi episode**, bukan cuplikan pendek. Gunakan `mode=animatic`,
`merge_mode=animatic` pada workflow GitHub render: 30 fps, semua frame dan
`total_frames` identik dengan final, canvas 640×360 untuk episode
1280×720, silent, tanpa melewati frame. Yang boleh diturunkan hanya skala
output ke 0,5 dan kualitas kompresi (`CRF 28`); jangan mengganti komposisi,
asset, karakter, action data, kamera, timing, atau implementasi renderer.
Animatic ini tidak dikirim ke user dan tidak meminta persetujuan user.

Simpan hasil pemeriksaan di `qc-v<N>/` sekurang-kurangnya:
- `animatic-full.mp4` — hasil gabungan lengkap yang sudah lolos verifikasi
  chunk dan berdurasi/frame persis sama dengan episode;
- `animation-contract-validator.txt` — perintah, exit code, hash script,
  hitungan beat/scene/visual/action, dan verdict validator;
- `scene-proof.csv` — setiap scene/beat, sequence index, frame awal-akhir,
  serta referensi frame bukti awal/akhir;
- `action-proof.csv` — setiap Axxx, Vxxx sumber, actor, target, frame awal,
  frame gerak, kontak/pelepasan (bila ada), frame akhir, dan verdict apakah
  aksi fisiknya terlihat utuh;
- `script-lock.json`/hash data runtime dan verdict verifier fresh.

Verifier fresh **membaca `SCRIPT.md` sendiri dari awal sampai akhir** (bukan
hanya peta implementer), kemudian menonton animatic full pada kecepatan
normal. Verifier mencocokkan satu per satu urutan beat, scene, setiap baris
VISUAL, setiap aksi atomik, tokoh yang hadir, properti, state awal-akhir,
kontak/perpindahan, dan transisi terhadap naskah. Untuk setiap aksi, bukti
frame diambil pada awal, saat gerak, kontak/pelepasan bila relevan, dan hasil
akhir. Pastikan gerakan dapat dilihat di playback normal; bukti frame statis
saja tidak cukup. Periksa juga tidak ada scene masa depan yang muncul lebih
awal, tidak ada aksi tertukar/terlewat/ditambah, objek tidak teleport, dan
kamera tidak menutupi kegagalan gerak.

**PASS hanya jika seluruh episode lolos tanpa satu temuan:** 100% Vxxx
tercakup, 100% Axxx benar-benar dieksekusi dan terbaca, scene/beat dalam
urutan naskah, properti kontinu, kontak dan hasil benar, tidak ada adegan atau
aksi karangan, tidak ada aksi yang hanya diwakili pose/camera move, dan file
animatic utuh memiliki 30 fps serta frame count tepat. Satu kegagalan = tahan.
Perbaikan Gate Animatic wajib mengikuti kebijakan perbaikan visual berbatas
pada subbagian **K** di bawah: kelompokkan temuan menurut akar penyebab,
kunci scene yang sudah stabil, lindungi aksi PASS dengan regression check,
lalu lakukan paling banyak **2 batch perbaikan**. Sesudah setiap batch,
jalankan ulang validator struktural, render ulang animatic full, dan verifier
fresh untuk seluruh episode. Tidak boleh hanya merender cuplikan aksi yang
gagal atau mengandalkan laporan implementer. Jika sesudah 2 batch masih ada
FAIL, hentikan Gate Animatic, simpan semua bukti/log, dan laporkan blocker;
**jangan mengulang otomatis, jangan melonggarkan gate, dan jangan mulai render
full kualitas**.

Setelah animatic PASS, kunci hash `SCRIPT.md`, `scene-sequence.json`,
`action-events.json`, `action-timeline.csv`, `story.ts`, komposisi Remotion,
dan versi asset/dependency yang dipakai. Render full kualitas baru boleh
dimulai sesudah lock ini dibuat. Perubahan satu saja pada naskah, urutan,
timeline, aksi, kode, komposisi, atau asset yang memengaruhi visual
membatalkan animatic PASS; ulangi validator + animatic + verifier fresh.
Render full akhir tetap wajib melewati audit file full Gate 5 di bawah;
animatic PASS tidak menggantikan QC final render.

#### K. Kebijakan perbaikan visual, scene-lock, dan regression protection — WAJIB

Kebijakan ini berlaku untuk semua episode dan semua naskah yang dibuat oleh
Muse AI melalui Tahap 1 skill ini. Ini bukan aturan khusus Dontol, bukan
berdasarkan jumlah beat/aksi tertentu, dan tidak mengubah pipeline pembuatan
naskah. Untuk episode yang sedang berjalan, lanjutkan dari hasil QC terakhir
yang benar-benar tersimpan; jangan membuat ulang naskah, scene, aset, atau
aksi yang sudah lolos.

**K1. Kunci baseline sebelum perbaikan pertama**
- Simpan snapshot baseline QC lengkap di `qc-v<N>/`: `action-proof.csv`,
  `scene-lock.json`, `failure-clusters.md`, animatic full, verifier report,
  frame evidence, serta hash `SCRIPT.md`, `scene-sequence.json`,
  `action-events.json`, `action-timeline.csv`, `story.ts`, dan asset/config
  relevan.
- Untuk pekerjaan yang sudah punya QC v12 atau versi lain, gunakan folder QC
  terakhir yang dilaporkan sebagai baseline; jangan mulai dari render ulang.
  Bila `scene-lock.json` belum ada, rekonstruksi satu kali dari kode/config
  episode yang menghasilkan baseline tersebut dan simpan sebagai snapshot.
  Jangan mengubah scene saat proses rekonstruksi.
- `scene-lock.json` mencatat per scene: kamera (transform, lens, framing,
  focus/target, move range), transform/root karakter, posisi/skala/orientasi
  properti, urutan layer/occlusion, safe-area teks layar, dan batas/layout
  penting. Nilai berasal dari project/code yang benar-benar dirender, bukan
  tebakan atau nilai ideal baru. Struktur JSON, allowlist, cluster, dan header
  CSV mengikuti contoh `references/visual-qc-repair-templates.md`.

**K2. Global scene-lock — edit sekecil mungkin**
- Setelah baseline dibuat, anggap kamera, framing, layout scene, skala dunia,
  transform karakter yang tidak bermasalah, posisi awal properti, lighting,
  dan layer sebagai LOCKED.
- Perbaikan satu aksi tidak boleh menggeser kamera, actor root, prop lain,
  framing, timing scene lain, atau layout layar secara insidental. Dilarang
  melakukan rebuild scene, retiming global, mengganti komposisi, atau
  menulis ulang `story.ts` secara luas untuk menyelesaikan satu kontak prop.
- Perubahan terhadap nilai terkunci hanya boleh dilakukan bila bukti
  menunjukkan nilai tersebut adalah akar penyebab langsung. Sebelum edit,
  catat tepat path/nilai yang diubah, scene ID, action ID terdampak, alasan,
  dan bukti pada `allowed-scene-changes.json`. Perubahan tanpa alasan dan
  action ID terkait otomatis ditolak.
- Utamakan memperbaiki mekanisme lokal yang benar: hand reach/contact/grasp,
  prop parenting/constraint/collider, urutan stacking, depth/layer occlusion,
  atau safe-area/layout teks. Jangan mengubah kamera untuk menutupi kesalahan
  parenting/interaksi tangan. Kamera hanya boleh disentuh bila kamera memang
  penyebab langsung dan perubahan itu di-allowlist serta diuji regresinya.

**K3. Kelompokkan berdasarkan akar penyebab, bukan edit per aksi secara acak**
Sebelum mengubah kode, buat `failure-clusters.md`. Setiap cluster wajib berisi:
- `root_cause_id` unik dan satu kategori utama;
- daftar `Axxx`/`Vxxx` terdampak dan scene ID;
- bukti frame yang menunjukkan gejala dan kondisi target yang benar;
- owner teknis tunggal (mis. hand rig/contact, prop physics/parenting,
  stacking/state, occlusion/layer, screen safe-area/text, camera);
- satu perubahan bersama yang memperbaiki akar penyebab;
- daftar aksi PASS yang berpotensi terdampak dan tes regresinya.

Kategori minimum: `prop_contact`, `prop_parenting`, `prop_stack_state`,
`hand_occlusion`, `screen_text_safe_area`, `scene_order`, `camera_framing`,
dan `other`. Satu aksi boleh terkait beberapa cluster hanya bila akar
penyebabnya memang berbeda. Jangan mengelompokkan gejala berbeda hanya agar
jumlah cluster terlihat sedikit. Contoh: 13 kontak prop gagal karena satu
constraint/parenting bug = satu cluster dan satu perbaikan sistemik, bukan 13
edit koordinat manual.

**K4. Regression protection wajib sebelum dan sesudah setiap batch**
- `action-proof.csv` memakai kolom kanonis minimal:
  `action_id,source_visual_id,scene_id,sequence_index,actor,target,
  start_frame,motion_frame,contact_frame,release_frame,end_frame,verdict,
  failure_category,root_cause_id,evidence_start,evidence_motion,
  evidence_contact,evidence_end,notes`. Kolom frame kontak/pelepasan boleh
  kosong hanya bila aksi memang tidak memiliki kontak/pelepasan; alasannya
  harus ditulis. Setiap Axxx hanya satu baris, urutan mengikuti naskah.
- Untuk setiap batch, bandingkan action-proof candidate terhadap baseline
  menggunakan helper:
  `python references/compare-visual-qc.py --baseline-proof qc-v<N>/action-proof.csv --candidate-proof qc-v<N+1>/action-proof.csv --baseline-lock qc-v<N>/scene-lock.json --candidate-lock qc-v<N+1>/scene-lock.json --allowlist qc-v<N+1>/allowed-scene-changes.json`.
- Helper wajib PASS sebelum verifier fresh dianggap. Semua aksi yang PASS
  pada baseline harus tetap PASS; source Vxxx, scene, actor, target, dan
  urutan aksi tidak boleh berubah. Perubahan frame/field pada aksi PASS atau
  perubahan scene-lock hanya diterima bila tercantum eksplisit di allowlist,
  memiliki alasan, dan terkait dengan action ID yang memang sedang diperbaiki.
  Aksi yang sebelumnya FAIL boleh berubah untuk diperbaiki, tetapi sumber
  Vxxx, actor, target, dan urutan ceritanya tetap harus sama dengan naskah.
- Aksi PASS yang berubah menjadi FAIL = REGRESSION; aksi hilang/duplikat,
  pemetaan sumber berubah, atau perubahan scene di luar allowlist = FAIL.
  Hentikan penerimaan batch itu, rollback hanya perubahan yang menyebabkan
  regresi, lalu koreksi dalam batch yang sama; jangan menimpa baseline.
- Untuk batch kedua, jalankan helper dua kali: bandingkan candidate dengan
  baseline QC terakhir yang diterima (agar aksi yang baru diperbaiki pada
  batch pertama juga terlindungi), lalu bandingkan lagi dengan baseline awal
  sebelum batch 1 (agar semua PASS awal tetap terlindungi). Jangan menimpa
  kedua baseline tersebut.
- Setelah regression helper PASS, jalankan verifier fresh terhadap seluruh
  animatic full dari awal sampai akhir. Regression helper tidak menggantikan
  pemeriksaan visual manual/fresh dan tidak boleh mengubah FAIL menjadi PASS
  hanya berdasarkan angka atau laporan implementer.

**K5. Maksimum 2 batch per baseline QC; tidak ada loop tanpa batas**
- Satu batch = satu kelompok perbaikan akar penyebab yang direncanakan,
  dieksekusi bersama, diikuti render animatic full, regression helper, dan
  verifier fresh untuk seluruh episode.
- Maksimum 2 batch per baseline QC. Setelah batch 1, evaluasi ulang cluster
  dan akar penyebab berdasarkan bukti baru; jangan mengulang patch yang sama.
  Batch 2 hanya boleh dilakukan jika ada root cause/fix yang berbeda atau
  revisi teknis yang jelas didukung bukti.
- Bila seluruh aksi PASS dan semua gate lolos lebih cepat, langsung berhenti
  dan lanjut sesuai pipeline. Bila masih ada satu atau lebih FAIL setelah
  batch 2, set status `BLOCKED`, simpan output/log/evidence, laporkan jumlah
  PASS/FAIL serta akar penyebab tersisa, dan hentikan pekerjaan visual.
- Dilarang dispatch render berulang otomatis, mengulang batch identik,
  membuat versi v<N> baru hanya untuk mengubah angka, meminta user memilih
  terus-menerus, menurunkan standar kontak/coverage, atau mulai render full
  kualitas ketika Gate Animatic belum PASS. Kelanjutan setelah BLOCKED
  membutuhkan instruksi baru yang membahas blocker spesifik.

**K6. Perbaikan wajib berdasarkan cacat nyata, bukan workaround visual**
- `prop_contact`: buktikan tangan mencapai prop, menyentuh target, grasp bila
  relevan, prop mengikuti tangan/constraint selama perpindahan, lalu release
  dan tetap pada end-state. Prop tidak boleh bergerak sendiri.
- `prop_stack_state`: setiap paket/benda harus mengikuti urutan ambil → pindah
  → letak → stabil; posisi akhir dan tumpukan harus terbukti. Jangan hanya
  mengubah posisi akhir tanpa memperagakan proses menumpuk.
- `hand_occlusion`: tangan yang melakukan aksi harus terlihat pada frame
  gerak/kontak; benahi depth/layer, jalur tangan, atau posisi laptop/prop
  secara lokal. Tangan yang tertutup target atau laptop tidak dihitung sebagai
  kontak yang terbukti.
- `screen_text_safe_area`: seluruh teks layar berada dalam safe-area,
  tidak terpotong, tertutup tangan/UI, dan terbaca pada playback normal.
  Jangan mengganti teks sumber dengan placeholder atau tulisan acak.
- Setelah tiap perbaikan, periksa semua aksi yang berbagi rig, prop, scene,
  kamera, atau layer—bukan hanya action ID yang awalnya FAIL.

**K7. Resume dari keadaan tersimpan**
Jika user menghentikan proses atau QC tersimpan dalam kondisi sebagian PASS,
lanjutkan dari file proyek dan `qc-v<N>` terakhir yang valid. Pertama baca
log, action-proof, cluster, animatic, scene-lock, dan perubahan sejak baseline.
Jangan mengulang Tahap 1–4, membuat ulang aset, atau render ulang scene yang
sudah lolos tanpa alasan teknis. Gunakan jumlah PASS/FAIL terakhir sebagai
baseline, perbaiki sisa FAIL dalam maksimal 2 batch, dan pertahankan semua
hasil PASS yang sudah ada. Bila bukti/log wajib tidak ditemukan, laporkan
nama file spesifik yang hilang; jangan mengasumsikan isi atau mengulang
produksi secara otomatis.

### 5a. Struktur adegan + grammar kamera CAS

- **Interaksi kontinu tetap berkuasa, satu grammar kamera
  CAS untuk semua adegan** (termasuk perjalanan Tahap 3c,
  tidak ada grammar terpisah): cut/crossfade hanya
  pindah lokasi. Di dalam lokasi satu interaksi utuh
  tanpa putus; bukan cut-cut per klausa. Resolusi konflik dengan
  CAS: hard cut CAS untuk reframe besar **hanya** dipakai di
  batas lokasi itu; lompatan besar/reframe besar/perjalanan
  jauh di dalam lokasi bukan pengecualian dan bukan alasan
  cut — diselesaikan glide bertahap (di bawah) atau kamera
  mengikuti subjek, bukan cut memutus interaksi dan bukan
  satu glide panjang di luar rentang 18–40 frame.
- **CAMS keys** `{f, dur?, cut?, s: f => {pos, look, fov, roll}}`
  per shot. Tiap move **smootherstep glide simetris 18–40 frame**
  (`glide(u)=u³(u(6u−15)+10)`, attack = release ±10 frame di
  move 23 frame), peak speed = 1,875 × jarak / durasi dijaga
  7,9–14,1 px_L/frame di 1280×720 (durasi ≥ 0,133 × jarak px_L; registry Prinsip 6).
  Reframe >±setengah lebar frame atau zoom >40%
  adalah kandidat cut CAS — di pipeline ini kandidat itu
  hanya boleh jadi cut di batas lokasi (di atas); di dalam
  lokasi reframe sebesar apa pun tetap glide bertahap/follow,
  tidak pernah cut.
  **Reframe besar dipecah, bukan dipaksa satu glide:** satu
  glide 18–40 frame pada peak 7,9–14,1 px_L/frame hanya
  sanggup jarak layar total maksimum **300,8 px_L**
  (14,1 × 40 / 1,875; durasi ≥0,133 × jarak). Reframe
  640 px_L misalnya menuntut satu glide ≥86 frame — di luar
  rentang dan mustahil digate. Reframe total di atas
  300,8 px_L wajib salah satu: (a) **glide bertahap** —
  dipecah jadi n tahap glide smootherstep berurutan,
  n = ceil(jarak total / 300,8), tiap tahap jaraknya
  ≤300,8 px_L, durasi 18–40 frame, dan peak-nya sendiri
  7,9–14,1 px_L/frame (640 px_L = 3 tahap ±213 px_L,
  tiap tahap 29–40 frame); framing akhir satu tahap adalah
  framing awal tahap berikutnya persis, tahap berikutnya
  mulai langsung tanpa hold statis, tanpa cut/XFADE, dan
  karakter tetap beraksi kontinu selama seluruh tahapan —
  waypoint di tengah bukan shot/hold baru; atau
  (b) **kamera mengikuti subjek** yang bergerak ke framing
  tujuan, dipecah dalam kunci `CAMS` yang tiap move-nya
  juga 18–40 frame dan peak-nya masuk rentang yang sama.
  Tabel angka kamera wajib memuat tiap tahap glide/follow
  itu sebagai move tersendiri (frame mulai, durasi, jarak
  tahap, peak tahap) plus jarak total reframe-nya; satu
  glide di atas 300,8 px_L, satu tahap di luar rentang,
  jeda/hold statis di waypoint, atau cut di dalam lokasi
  beralasan reframe besar = temuan kamera, file ditahan.
- **Hold tidak pernah diam:** tiap hold creep push-in (gerak
  kamera ini bukan pengganti gerak karakter dan tidak dihitung
  sebagai gerak karakter di QC diam Tahap 5c) —
  **0,15–0,35 %/frame** (dolly ke titik look, atau zoom fov
  bila lensa mepet dinding/menara), **punch ±0,6 %/frame selama
  ±35 frame** di kata pukulan, tepi lembut 8 frame. Punch/glide
  zoom perkenalan item (5f) bukan dimulai di kata item: move-nya
  **dimulai sebelum kata item** — frame mulai = frame kata item
  (word alignment) dikurangi durasi move (±35 frame untuk punch,
  18–40 frame untuk glide) — dan **tiba di framing item tepat
  pada frame kata item itu**; sesudah tiba, hold creep menemani
  masa perkenalan item. Memulai zoom tepat pada kata item
  berarti tiba ±35 frame sesudah kata dan dilarang. Tidak ada hold statis ≥4 frame, tidak ada
  hand-held float.
  **Batas total creep:** rate %/frame saja tidak cukup —
  creep 0,15–0,35 %/frame yang jalan terus 10 detik
  (300 frame di 30 fps) menumpuk zoom ±57–185%, framing
  meledak. Karena itu total zoom kumulatif **per segmen
  creep kontinu dibatasi maksimum 20%**: faktor skala
  framing akhir segmen lawan framing awal segmen
  `(1 + rate)^durasi_frame ≤ 1,20` (rate berubah di tengah
  segmen = hasil kali faktor tiap frame ≤1,20). Pada rate
  minimum 0,15 %/frame cap itu tercapai ±122 frame
  (±4,1 detik), pada rate maksimum 0,35 %/frame ±52 frame
  (±1,7 detik) — durasi segmen creep wajib dipilih supaya
  tidak melewati cap pada rate-nya. Hold yang butuh lebih
  lama dari itu wajib dipecah **sebelum** cap tercapai
  dengan glide/reframe atau kamera mengikuti subjek ke
  framing baru yang sah (move-nya sendiri masuk rentang
  CAS di atas); segmen creep sesudahnya mulai dari framing
  baru itu sebagai baseline baru. Dilarang mengakali cap
  dengan creep lanjut melewati 20%, menurunkan rate di
  bawah 0,15 %/frame, hold statis, snap/reset zoom
  diam-diam, atau memecah segmen di atas kertas tanpa
  move kamera nyata di antara segmennya. Punch
  0,6 %/frame ±35 frame adalah move penekanan tersendiri,
  bukan creep, dan tidak dihitung ke cap creep; creep
  sesudah punch diukur dari framing sesudah punch.
  Tabel angka kamera wajib memuat tiap segmen creep:
  frame mulai, frame selesai, durasi, rate %/frame, dan
  faktor zoom kumulatif segmen itu — segmen tanpa faktor
  kumulatif, atau faktornya >1,20, = temuan kamera,
  file ditahan.
- **Roll 4–4,6°** (0,07 rad) selama ≥18 frame **hanya** di
  beat penekanan, lalu kembali lewat level; di luar beat
  penekanan kamera level. Roll konstan/permanen selama
  shot/perjalanan, atau roll di luar beat penekanan, bukan
  grammar CAS dan = temuan kamera (kick roll ±0,23° per
  unit di bawah adalah offset impact terpisah, bukan roll
  shot).
- **Impact kick** `KICKS`: offset gambar flip tanda tiap frame,
  ±1,7 px_L per unit (offset gambar), roll ±0,23° per unit, meluruh habis
  dalam **7 frame**, mulai frame pertama di event
  (benturan, pintu dibanting, alat hitung jatuh). Push-in
  berhenti di hit.
- **XFADE 6–8 frame** hanya pindah tempat (dua canvas
  ditumpuk selama fade). **FLASH putih 4 frame** (opacity
  1/0,75/0,45/0,2) hanya sesudah hook/payoff yang skrip
  tandai, bukan tiap beat.
- **DOF per beat** tabel `DOF` {f, dur?, cInf, focus}: cInf
  Tahap 3a dalam px_L landscape (CU 4,5–6,0, MS 3,8–4,5,
  menengah-jauh 2,6, golden 1,9, wide 0; nilai CAS
  portrait-nya di registry Prinsip 6),
  switch di cut lokasi atau ramp mengikuti glide yang sama
  f/dur-nya, **fokus di mata baris depan** (atau item yang
  diperkenalkan, 5f), default titik look kamera.
- **FOREGROUND** prop framing dekat di **±1/3 shot**
  (pengecualian tertulis Prinsip 1 — framing demi depth,
  bukan kejadian/aksi/properti cerita, tidak dipakai tokoh): di
  0,3–0,5× jarak fokus, menutup 10–25% satu tepi frame
  (**128–320 px_L** di tepi kiri/kanan atau **72–180 px_L**
  di tepi atas/bawah, tepi yang dipakai dinyatakan di shot
  plan), tidak pernah menutup wajah, dibangun di luar
  sight-line culling, range frame di dalam satu shot saja.
  Prop <2 m dari lensa dicek ulang tiap kamera pindah
  (readability trap Tahap 3).
- **Rubrik komposisi landscape 1280×720 (wajib, dinilai
  Gate 5 dan dicek ulang Gate 8; bukan side-by-side lawan
  frame portrait CAS).** Frame portrait CAS hanya pembanding
  gaya/look (ink, paint, cahaya, konstruksi karakter);
  komposisi fiksi dinilai lawan rubrik landscape ini karena
  ruang horizontalnya beda. FOV vertikal 34–46° dipertahankan
  (Prinsip 6). Tiap scene kunci/shot final wajib lolos semua
  butir berikut, diukur dari frame finalnya:
  - **Vertikal per jenis shot** (fraksi CAS yang memang
    berlaku lawan tinggi frame, dinyatakan dalam px_L dari
    atas): head-top tokoh utama CU y≈0,28 (**±202 px_L**),
    MS y≈0,35 (**±252 px_L**), FS y≈0,38 (**±274 px_L**),
    WS y≈0,50 (**±360 px_L**); tinggi tokoh terlihat CU
    ±0,65 (**±468 px_L**), MS ±0,50 (**±360 px_L**), FS
    ±0,35 (**±252 px_L**), WS ±0,15 (**±108 px_L**), EWS
    ±0,10 (**±72 px_L**). Shot yang jenisnya tidak cocok
    dengan ukuran tokohnya dinyatakan ulang jenisnya, bukan
    diloloskan dengan label salah.
  - **Horizon** shot FS/WS/EWS level di y 0,40–0,50
    (**288–360 px_L**); tinggi kamera default 0,7–1,0×
    tinggi karakter, di luar itu hanya beat rendah/tinggi
    yang tertulis skrip.
  - **Horizontal landscape:** sumbu aksi/subjek utama memakai
    lebar frame — pusat subjek utama di antara garis
    sepertiga **x=427 dan x=853 px_L** atau dinyatakan
    alasannya (simetri kelompok, konfrontasi menghadap
    kamera, hook/payoff frontal); tokoh yang memandang/
    bergerak ke satu arah punya ruang pandang/gerak (lead
    room) lebih besar di arah hadap/geraknya daripada di
    belakangnya; dua tokoh berdialog menempati sisi
    berlawanan dari sumbu tengah dengan eyeline saling
    menyeberang, bukan bertumpuk di kolom tengah portrait.
    Kelompok disebar horizontal mengikuti kedalaman
    depan–tengah–belakang, bukan ditumpuk vertikal di
    tengah frame.
  - **Margin aman:** wajah, item kunci, dan papan/tulisan
    yang wajib terbaca tidak masuk 5% tepi frame
    (**64 px_L** kiri/kanan, **36 px_L** atas/bawah) dan
    tidak tertutup watermark kanan atas, subtitle, atau
    foreground — kecuali potongan badan yang memang jenis
    shot-nya (MS/CU memotong badan bawah) dan foreground
    framing di tepinya sendiri.
  - **Depth landscape:** foreground (bila dipakai, ±1/3
    shot, 128–320/72–180 px_L di tepinya), subjek tengah,
    dan latar terbaca sebagai tiga lapisan; sight-line
    kamera final bersih dari item latar/foreground yang
    menutup wajah/item kunci/tulisan wajib.
  Skor composition ≥7 hanya boleh diberikan bila tabel
  rubrik ini lolos semua butirnya di semua scene kunci;
  satu butir gagal = composition di bawah 7 = temuan Gate
  5/8, file ditahan dan framing diperbaiki — skor kesan
  tanpa tabel rubrik tidak meloloskan composition.
- Kamera mengikuti objek/subjek antar beat di dalam lokasi
  (follow, fly-through pintu/jendela bila staging memungkinkan)
  sebagai transisi kontinu, bukan cut.
- **Transisi memakai ruang yang direncanakan naskah:** jenis +
  durasi ruang transisi per pindah tempat/waktu saja dari
  VISUAL naskah Tahap 1 (bukan per beat, bukan karena emosi/
  situasi berubah — itu jalan terus tanpa jeda transisi, jeda
  sambungan antar segmen wajar dari Tahap 4 tetap ada), tercatat
  titik+durasi-nya di `vo/timing.json` Tahap 4, adalah ruang
  animasi transisinya (jalan masuk, pindah ruangan/lokasi,
  lompat waktu). Transisi wajib selesai terlihat di
  dalam ruang itu; VO berikutnya tidak boleh masuk sebelum
  transisi selesai. Ruang yang kurang untuk aksi transisinya =
  gagal QC Tahap 5: sederhanakan aksi
  transisinya sesuai naskah — jangan memadatkan transisi jadi
  cut buru-buru dan jangan mengarang jeda rata satu angka.

### 5b. Facing sinkron — gate paling sering gagal

- Satu arah hadap mengendalikan semua: view kartu
  depan/samping + mirror (`viewOf`, samping bila cos <0,57),
  fitur wajah geser ke sisi hadap, hidung tick sisi hadap,
  lean badan, ujung kaki, ransel/bawaan selalu di punggung,
  shading crescent dan outline tebal menjauhi cahaya.
- Pilihan view dikunci per camera key (`keyEnd`), bukan per
  frame, supaya flip depan↔samping tidak pop di tengah glide.
  Karakter berbalik = kartu dibalik utuh (mirror/yaw), tidak
  ada muka kanan badan kiri di frame mana pun, dan tidak ada
  tanda khas asimetris satu sisi yang berpindah sisi karena
  mirror itu (tanda khas wajib simetris, Tahap 2b), tidak ada rasa
  jalan mundur: stride planted 0,8 m, kaki stance menempel
  tanah, bob 3–7% terendah di contact, lean 1–7° sefase bob,
  ayunan tangan berlawanan kaki sesisi.
- POV staging skrip tetap literal: masuk jalur/ruang sempit = jalan lurus ke
  dalam searah sumbu, yang dilewati di samping bukan menghadang,
  kamera di belakang/setinggi badan melihat arah yang sama
  selama beat itu menuntutnya; grammar kamera CAS (glide/roll/
  DOF) jalan di dalam staging yang benar itu, bukan
  menggantikannya.

### 5c. Gerak natural, hanya aksi skrip, hidup kontinu

- **Aksi mengikuti `VISUAL_EXECUTION_MAP`, bukan dipaksa satu aksi per frasa VO.**
  Setiap aksi fisik `Axxx` dari baris `VISUAL` wajib muncul utuh dan
  berurutan pada frame yang dipetakan. Batas frasa/kalimat VO dipakai
  sebagai jam sinkron hanya bila ada kata atau suara pemicu yang memang
  terkait aksi itu. Satu aksi boleh berlanjut melintasi beberapa frasa VO;
  beberapa langkah fisik dalam satu baris `VISUAL` tetap harus dipisahkan
  dan ditampilkan sesuai urutan. Satu pose generik untuk menggantikan
  beberapa aksi tertulis = gagal; membuat aksi baru untuk setiap frasa
  yang tidak punya aksi tertulis = juga gagal.
- **Stillness yang disengaja bukan cacat.** Tidak ada kuota gerakan badan,
  kepala, atau tangan setiap 3 detik. Bila naskah meminta tokoh diam,
  menunggu, menahan reaksi, berpikir, mendengarkan, atau memandang sesuatu,
  diam/hold itu dipertahankan selama sesuai adegan. Dilarang menambah
  gestur, mengambil/meletakkan benda, melangkah, atau menoleh tanpa sumber
  di `VISUAL` hanya untuk memecah hold. Saat naskah menulis aktivitas
  berlanjut, aktivitas itu harus benar-benar berlanjut; saat naskah menulis
  reaksi, reaksi itu harus terlihat. Gerak mikro seperti napas/kedip boleh
  menjadi detail natural, tetapi tidak boleh disulap menjadi aksi cerita
  baru atau diklaim sebagai aksi `Axxx`.
- **Hold dan gerak kamera dinilai terpisah.** Creep/glide kamera mengikuti
  grammar CAS dan kebutuhan framing; itu tidak menggantikan aksi karakter
  yang ditulis naskah. Sebaliknya, kamera tidak wajib bergerak untuk
  menutupi diam yang memang diminta naskah. Freeze teknis seluruh frame
  ≥4 frame tetap temuan tersendiri; karakter yang sengaja diam di dalam
  frame yang hidup bukan freeze.
- **Kehadiran karakter kontinu tanpa filler.** Tokoh yang menunggu giliran
  bicara tetap mempertahankan posisi, fokus pandang, ekspresi, dan aktivitas
  yang memang sedang berlangsung. Reaksi pendengar, kerja tangan, atau
  perubahan pose hanya dibuat bila ditulis di `VISUAL`/peta aksi atau
  merupakan detail mikro yang tidak mengubah kejadian. Extra/kerumunan
  tidak wave/hop nonstop dan tidak diberi rutinitas generik; gerak mereka
  mengikuti kejadian yang benar-benar ditulis di scene. Hold yang disengaja
  boleh bertahan sesuai kebutuhan cerita.
- **Arah hadap mengikuti blocking naskah**; jangan menambahkan gerakan
  menoleh pada setiap pergantian pembicara. Menoleh/kembali ke lawan bicara
  atau item hanya dilakukan bila tertulis pada `VISUAL`/peta aksi.
  **Mulut bergerak saat dialog** wajib sinkron dengan suara/kata terucap dari
  word alignment: target frame persisnya, gate lolos selisih
  ≤2 frame (5e), >2 frame gagal;
  mulut diam saat bukan gilirannya kecuali reaksi tertulis.
- **Reaksi wajib sinkron dengan suara — dua jam pemicu
  terpisah (5e).** Jam kata: reaksi pendengar/kerumunan
  mendarat di frame kata/suara pemicunya, gate lolos selisih
  ≤2 frame (5e), >2 frame gagal. Jam visual: pemicu visual
  reaksi itu (tulisan/chat/foto/CCTV/bukti/item/kejadian yang
  dilihat tokoh) wajib sudah ditunjukkan dan selesai
  terbaca/terlihat SEBELUM frame reaksi itu. Dua-duanya
  berlaku bersamaan: penyajian/zoom pemicu visual dijadwalkan
  lebih awal supaya selesai sebelum kata pemicu, reaksi tidak
  digeser menjauhi kata pemicu demi menunggu visual, dan
  pemicu visual tidak ditunjukkan sesudah/bersamaan reaksi
  demi mengejar kata. Urutan siapa paling dekat/paling kena
  ditunjukkan lewat besar/jelasnya reaksi, bukan lewat
  geseran waktu.
- **Kamera mengikuti aksi, bukan pengganti aksi.** Glide, creep
  push-in, dan punch kamera (5a/5f) mengantar mata ke aksi yang
  memang terjadi; gerak kamera tidak membuktikan aksi karakter. Bila naskah meminta karakter diam,
  pertahankan stillness itu tanpa filler.
- Animasi on ones, tanpa line boil/squash/smear.
- Gestur hanya arahan skrip: menghampiri, berjongkok, mengusap
  air mata, ulur/genggam tangan, dan kontak fisik lain yang
  tertulis di skrip. **Dilarang** lambaian, tepuk tangan,
  hati melayang, aksi karangan di luar skrip.
- Reaksi pendengar yang tertulis di `VISUAL`/peta aksi mendarat di
  frame kata pemicunya dalam toleransi ≤2 frame (5e), dengan pemicu
  visualnya sudah selesai terbaca/terlihat sebelum frame reaksi itu
  (dua jam pemicu terpisah, 5e). Jangan menambah anggukan, lirik, atau
  swap ekspresi bila naskah tidak memerintahkannya.
- Kendaraan roda dua bila skrip memakainya: tangan ink-dot di
  kemudi, kaki mengikuti gerak penggeraknya, penumpang yang tertulis
  berpegangan aman, melambat sebelum sampai, kaki turun menahan bila
  perlu. Naik/turun kendaraan dianimasikan penuh dari posisi awal
  sampai posisi akhir — bukan disembunyikan di crossfade.
  Kamera perjalanan mengikuti CAS asli dengan satu grammar
  yang sama (Tahap 3c/5a: cut hanya pindah lokasi, roll
  hanya di beat penekanan lalu kembali lewat level),
  kecepatan tanah sinkron roda/penggeraknya.

### 5d. Ekspresi sesuai kalimat
Peta ekspresi ditulis per beat sebelum animasi, hanya memakai
18 nama teknis face library tertutup Tahap 2a (14 CAS:
neutral, stern, grin, laugh, whistle, nervous, shock, relief,
relief_open, dazed, pained, smile, smile_closed, lick; 4 fiksi:
sad, touched, pensive, angry). Nama emosi di luar daftar itu
wajib dipetakan ke nama teknis yang ada di bawah ini, dilarang
mengarang ekspresi/varian baru:
- Ngobrol biasa = **netral hangat** = **`smile`** (mata dot,
  alis [0, −1], mulut smirk); datar/deadpan tanpa kehangatan =
  **`neutral`**. Tidak ada muka marah.
- Sedih/nangis = **sad**, hanya tokoh dan momen yang skrip
  bilang sedih.
- Terharu = **touched**, hanya momen skrip yang memang
  mengharukan (pengakuan, kebaikan, payoff emosi); bukan
  pengganti sedih dan bukan senyum lega biasa.
- Merenung = **pensive**, hanya momen tokoh berpikir,
  bimbang, atau menimbang keputusan; tatapan jauh, bukan
  bengong kosong (dazed) dan bukan sedih.
- Marah = **angry**, hanya tokoh dan momen yang skrip bilang
  marah/membentak/menegur keras; bukan muka default ngobrol,
  bukan pengganti tegas (stern) atau khawatir.
  Emosi visual mengikuti emosi yang disebut narasi di beat itu,
  patokannya tokoh utama bila ia tampil atau tokoh yang
  dibicarakan narasi bila tokoh utama tidak tampil: narasi sedih
  = patokan itu visualnya sedih, narasi lega = patokan itu lega;
  emosi patokan itu bertabrakan dengan narasinya = cacat. Tokoh
  lain di luar patokan boleh beremosi beda sesuai perannya
  (antagonis tertawa, saksi lega), bukan cacat.
- Khawatir = **`nervous`** (mata small, alis [−3, 2] ujung
  dalam **naik**, mulut wave). Alis miring ke dalam bawah
  terbaca marah, dilarang untuk khawatir — bentuk itu hanya
  untuk **angry** saat skrip memang marah. Kaget = **`shock`**,
  tegas menegur tanpa marah = **`stern`**, tertawa =
  **`laugh`**, senyum lebar = **`grin`**, bengong/pusing =
  **`dazed`**, kesakitan = **`pained`**, bersiul/santai =
  **`whistle`**, menjilat bibir = **`lick`** — masing-masing
  hanya bila momen skripnya memang itu.
- Senyum = **`smile`**/**`smile_closed`**; bangga di payoff
  pengakuan/pujian yang tertulis dipetakan ke **`grin`**
  (bukan ekspresi "bangga" tersendiri — tidak ada di library),
  lega sesudahnya = **`relief`**/**`relief_open`**.
- Ekspresi berubah mengikuti momen di dalam adegan kontinu, swap
  alis/mata/mulut yang bersih.

### 5e. Timing gerakan pas dengan VO
- Gerakan animasi **sinkron persis hasil VO**: tidak kecepetan, tidak
  kelamaan, pas. VO yang sudah disetujui di Tahap 4 adalah jamnya;
  animasi mengikuti VO, bukan sebaliknya.
- **Toleransi sinkron terukur: maksimal 2 frame.** Target
  penjadwalan tetap frame persis kata/suara pemicunya dari word
  alignment; gate lolos hanya bila frame kejadian visualnya
  (mulut mulai/berhenti bergerak, reaksi/swap ekspresi mendarat,
  aksi mulai/selesai di kata/kalimatnya, punch di kata pukulan,
  zoom item tiba di framing item, SFX mulai di aksi terlihatnya)
  selisih **≤2 frame** dari frame
  kata/suara pemicunya di 30 fps (±0,067 detik). Selisih **>2
  frame** ke arah mana pun = temuan sinkron, file ditahan dan
  keyframe digeser lalu dicek ulang. Toleransi ini batas ukur
  gate, bukan izin menjadwalkan sengaja meleset; bunyi lama
  "tepat bersamaan/tidak digeser" tanpa angka berarti target
  persis dengan toleransi gate 2 frame ini. Toleransi subtitle
  tetap aturan drift start/end ≤0,2 detik Tahap 7, tidak diganti
  aturan ini.
- **Dua jam pemicu dipisah — jam visual dan jam kata tidak
  dicampur.** (1) Jam visual mengatur URUTAN PENYAJIAN:
  pemicu yang harus dilihat/dibaca tokoh dan penonton
  (tulisan/chat/foto/CCTV/bukti/item/kejadian) wajib
  ditunjukkan dan selesai terbaca/terlihat sebelum frame
  reaksi/dialog yang disebabkannya; zoom/penunjukan pemicu
  itu dijadwal mundur supaya framing terbacanya tiba sebelum
  kata pemicu reaksi, bukan dimulai di kata pemicu lalu baru
  terbaca sesudah reaksi. (2) Jam kata mengatur FRAME
  REAKSI: reaksi/swap ekspresi mendarat di frame kata/suara
  pemicunya, target persis, gate ≤2 frame seperti di atas.
  Tabrakan dua jam ini diselesaikan dengan memajukan
  penyajian visualnya (mulai zoom/tampilkan pemicu lebih
  awal, di beat/kalimat sebelumnya bila perlu), TIDAK PERNAH
  dengan menggeser reaksi >2 frame menjauhi kata pemicunya
  dan tidak pernah dengan menunjukkan pemicu sesudah reaksi.
  Pemicu murni kata/suara tanpa bukti visual tidak menuntut
  visual karangan; pemicu murni visual tanpa kata pemicu
  bereaksi sesudah pemicu selesai terbaca/terlihat pada momen
  tertulis skrip. Zoom perkenalan item Tahap 5f tetap tiba di
  kata itemnya; bila item itu sekaligus bukti yang harus
  dibaca sebelum reaksi/kesimpulan, isi buktinya wajib sudah
  terbaca sebelum kata/reaksi kesimpulannya — kata item dan
  kata kesimpulan tidak dicampur jadi satu jam.
- Bila aksi memang disebut dalam VO, kata/frasa pemicu mengatur frame
  mulai/selesai sesuai maksud kalimat dan `action-timeline.csv`. Bila aksi
  hanya tertulis di `VISUAL`, jadwalkan menurut urutan aksi dan ruang
  transisi yang tertulis; jangan mengarang pemicu kata yang tidak ada.
  Tidak ada aksi yang sudah selesai sebelum instruksi naskahnya terjadi,
  dan tidak ada aksi yang berlanjut setelah urutan naskah beralih ke hal
  lain kecuali `VISUAL` memang menyatakan aksi itu berlanjut.
- Tempo gerak menyesuaikan tempo VO untuk aksi yang terikat pada ucapan,
  tetapi bukan satu kecepatan tetap untuk semua adegan. Jeda VO tidak
  otomatis menuntut gerakan baru: lanjutkan aktivitas yang sudah ada atau
  pertahankan hold yang dimaksud cerita. Tidak ada gate diam 3 detik.
- Cek sinkron per kalimat saat QC: putar VO sambil menonton animasi,
  tandai kalimat yang gerakannya mendahului atau tertinggal, geser
  keyframe-nya sampai pas.

### 5f. Perkenalan item — zoom ke item yang disebut
- Bila skrip memperkenalkan/menyebut detail item tertentu (mis.
  pakaian, alat, alat hitung bila dipakai, properti bukti), kamera **zoom/push-in
  ke item itu** dengan timing tiba-tepat-kata: karena move-nya
  makan ±35 frame (punch) atau 18–40 frame (glide), zoom
  **wajib dimulai sebelum kata item diucapkan** — frame mulai =
  frame kata item dari word alignment dikurangi durasi move —
  dan **tiba di framing item pada frame kata item itu (gate: selisih ≤2 frame, 5e)**,
  lalu hold creep menemani sisa masa perkenalannya. Memulai
  zoom tepat saat VO menyebut itemnya dilarang: framing item
  baru tiba sesudah kata lewat. Tiba sebelum kata item juga
  dilarang (item sudah ter-zoom sebelum disebut). Mekaniknya
  kamera CAS: punch push-in ±0,6 %/frame ±35 frame (dolly,
  atau zoom fov bila lensa mepet) dan/atau glide smootherstep
  18–40 frame ke framing item, keduanya dijadwal mundur dari
  frame kata item seperti di atas; DOF fokus pindah ke item
  itu dan highlight item menyala pada frame tiba/kata item;
  reaksi karakter tetap sinkron dengan kata itemnya dalam
  toleransi ≤2 frame (5e), tidak digeser mengikuti mulai zoom.
  Tabel angka kamera wajib memuat per zoom item: frame kata
  item, frame mulai move, durasi move, frame tiba, dan selisih
  frame tiba lawan frame kata item — selisih >2 frame =
  temuan kamera.
- Item di-highlight mulai frame tiba/kata item (bukan sejak
  zoom dimulai sebelum kata): cahaya/rim lembut, item diangkat/
  ditunjuk/dipegang tokoh bila skrip memungkinkan, item terbaca jelas
  (bentuk, detail, angka bila alat hitung).
- Sesudah perkenalan selesai (kalimat item habis), kamera kembali
  halus ke framing adegan semula dan interaksi lanjut tanpa cut.
- Zoom hanya untuk item yang memang diperkenalkan skrip; jangan zoom
  ke properti latar yang tidak disebut, jangan zoom generik tiap beat.

**Gate 5 (fail-hard):** tidak ada preview klip pendek dan tidak
meminta persetujuan user pada potongan animasi. Sesudah kontrak
struktur, still QC internal, coverage 100%, skor verifier semua
kategori, serta seluruh tabel angka kamera per move (glide/creep/
roll/punch/kick/XFADE dari `CAMS`/`KICKS` lawan rentang CAS Tahap 5a)
lolos, **render animatic full-episode internal wajib dilakukan dahulu**
(`mode=animatic`, `merge_mode=animatic`). Render full kualitas
(`mode=render`, `merge_mode=animation`) dilarang sebelum animatic
PASS. Skor gagal atau satu angka kamera di luar rentang = hasil ditahan
dan fix list dikerjakan diam-diam internal; tidak dilaporkan ke user
dan tidak ditawarkan "lanjut render atau perbaiki". Laporan/kontrak wajib sebelum animatic: `script-lock.json`,
`visual-execution-map.md`, `scene-sequence.json`, `action-events.json`,
`action-timeline.csv`, dan `coverage-report.md` harus lengkap (100% baris
`VISUAL` dan 100% aksi atomik terpetakan); jalankan
`references/validate-animation-contract.py` sampai PASS dan lampirkan
juga tabel sinkron mulut/reaksi ke kata pemicu (5e). Hold/diam yang disengaja dicatat dengan
ID baris `VISUAL` yang menjadi alasannya, bukan dipaksa digerakkan.
Karakter/extra hanya boleh bereaksi atau bergerak sesuai naskah; aksi
filler untuk menghindari diam dilarang. Lalu still 12–16 titik lintas
adegan dirender
**di GitHub lewat jalur still yang sama dengan still dunia
Tahap 3** (`mode=stills`, daftar frame still-nya di
`still_frames`, satu job per still, hasil artifact di-download
untuk dicek lokal) dan dicek visual sebelum render penuh.
Still Gate 5 tidak punya jalur lokal: render lokal dilarang,
dan GitHub down/gagal = tunggu pulih lalu dispatch ulang
`mode=stills` di GitHub, sama seperti still Tahap 3 dan
render full. Tiap putaran perbaikan still ini dispatch ulang
`mode=stills` di GitHub:
facing, posisi, ekspresi, properti, papan nama, ink/
light/DOF sama persis CAS (day/golden/senja side-by-side lawan
frame referensi; interior/malam lawan tabel turunan +
geometri interior Tahap 3a). **Still pra-render ini bukan
bukti sinkron gerak:** gambar diam tidak membuktikan gerakan
mulut, reaksi/swap ekspresi, aksi, atau punch/glide zoom item
tiba pada frame kata itemnya dalam toleransi ≤2 frame (5e/5f), dan still/laporan
gerak pra-render tidak boleh dipakai meloloskan sinkron itu.
Yang dicek pra-render hanya rencana timing-nya lawan VO per
kalimat; untuk animatic full, putar file silent bersama VO terkunci
sebagai audio referensi dan catat sinkronisasi gerak/reaksi. QC render full
kualitas di bawah tetap mengulang audit frame per 0,1 detik sambil memutar
VO yang benar-benar dimux.
Perbaikan dari still QC internal tetap **fail-hard** (satu temuan
menahan render), tetapi tidak boleh looping tanpa batas. Terapkan kebijakan
perbaikan visual berbatas pada subbagian K: maksimum **2 batch perbaikan**
untuk satu baseline QC, dengan seluruh temuan dikelompokkan menurut akar
penyebab. Setiap batch wajib menjaga semua aksi PASS dan scene stabil melalui
scene-lock + regression check, lalu menjalankan ulang still/laporan gerak dan
pemeriksaan seluruh episode. Temuan sisa setelah batch kedua berarti Gate 5
berstatus BLOCKED; jangan render animatic/full kualitas, jangan menurunkan
ambang, dan jangan mengulang putaran ketiga secara otomatis.
Look check CAS wajib di gate ini: stills
**semua scene kunci episode** (daftar dari skrip sebelum still
dirender; dilarang pilih-pilih still bagus), side-by-side lawan frame referensi untuk day/golden/senja dan lawan tabel turunan + geometri interior Tahap 3a untuk interior/malam, verifier
agent fresh, skor /10 area visual dunia/karakter (composition
finalnya dinilai menyusul atas file animasi full di QC file
full di bawah, bukan dari still pra-render ini), tabel angka kamera
per move lawan rentang CAS Tahap 5a (still tidak membuktikan
movement maupun sinkron gerak/mulut/reaksi lawan suara; angka
kamera dari kunci `CAMS`/`KICKS` dan sinkron gerak dibuktikan
hanya di QC file full di bawah)
+ numbered fix list ber-frame-number, dengan skor, fix list,
dan verdict tiap putaran wajib disimpan di `qc-v<N>/`; fix kamera/shot ke owner
cam (`story.ts`), fix lain ke owner file-nya masing-masing,
agent owner di-resume, `tsc --noEmit`,
jalankan regression check dan verifier fresh seluruh episode setelah tiap
batch, dengan batas maksimum 2 batch sesuai subbagian K. Jika skor akhir
Bridge CAS/angka kamera tetap gagal setelah batch kedua, set BLOCKED dan
jangan terus looping atau mulai animatic/render full. Contract yang
diubah (`dofAt`/`FOREGROUND`/`NOINK`/`LIGHTS`/`LOOK`) wajib
diberitahukan ke semua owner pembacanya. Save after every step.
Sesudah QC still/laporan gerak di atas lolos dan regression helper PASS,
validator struktur harus PASS. Lalu render animatic full-episode internal di
GitHub (`mode=animatic`, `merge_mode=animatic`) dan jalankan gate J di atas.
Jika ada temuan, perbaiki berdasarkan cluster dalam batch yang tersisa
(maksimum 2 batch per baseline sesuai subbagian K), lalu ulangi validator +
seluruh animatic full, bukan cuplikan terpisah. Sesudah batch kedua yang masih
FAIL, hentikan di BLOCKED; jangan dispatch putaran ketiga. Simpan animatic,
`scene-proof.csv`, `action-proof.csv`, hash, dan verdict di `qc-v<N>/`.
Hanya sesudah gate animatic PASS, render animasi full kualitas
utuh dijalankan di GitHub dengan `mode=render` dan
`merge_mode=animation`: job merge hanya menggabungkan chunk
animasi terverifikasi menjadi satu file animasi (nama artifact
transport di runner `out/<episode>-animation.mp4`; sesudah
artifact di-download, file itu wajib di-rename/dipindah menjadi
nama kanonis tunggalnya `anim-v<N>.mp4` di folder episode,
`<N>` baru tiap render/edit ulang dan tidak pernah menimpa versi
lama — nama artifact transport bukan identitas versi dan tidak
dipakai untuk QC/persetujuan), tanpa subtitle,
watermark, VO, SFX, dan ambience karena SFX Tahap 6 serta
subtitle/watermark Tahap 7 belum dibuat. **Render full selesai bukan berarti
boleh dikirim: file full itu sendiri wajib melewati QC internal
atas file full sebelum dikirim ke user.** QC still sampel, laporan gerak, dan animatic internal sebelum
render tidak menggantikan QC file full kualitas ini dan bukan
bukti final sinkron gerak/mulut/reaksi lawan suara,
dan QC akhir Tahap 8 tidak jadi alasan mengirim file full
Tahap 5 yang belum bersih — user bukan QC gerak.

QC internal file full (wajib, atas file hasil render utuh,
audit frame per 0,1 detik seluruh file sambil memutar VO-nya):
- **Kesetiaan aksi ke naskah:** cocokkan seluruh aksi di file final
  terhadap `visual-execution-map.md` dan `action-timeline.csv`. Semua
  langkah fisik pada setiap baris `VISUAL` harus tampil utuh dan dalam
  urutan; setiap aksi harus punya sumber `Vxxx`; tidak boleh ada aksi
  filler/karangan, aksi yang tertukar, kontak yang salah, benda teleport,
  atau tindakan naskah yang dihilangkan. Periksa juga bahwa setiap baris
  `NARASI`/`DIALOG` memakai anchor visual yang benar, tanpa memaksa aksi
  baru untuk tiap frasa VO. Transisi selesai dalam ruang transisi yang
  tertulis; kendaraan/naik-turun dianimasikan penuh bila ada.
  Background bergeser hanya dituntut saat perjalanan —
  subjek/kendaraan bergerak menempuh ruang atau kamera
  glide/follow mengikutinya — dan saat itu arah gesernya
  wajib konsisten lawan arah gerak serta sinkron langkah/
  roda/penggeraknya. Di adegan diam (tokoh beraksi di tempat,
  termasuk hold creep) background yang diam bukan cacat,
  tidak dituntut bergeser tiap 0,1 detik, dan bukan span
  beku selama karakter/item di frame itu bergerak; span beku
  hanya frame utuh yang beku ≥4 frame (butir Diam).
- **Facing:** muka/badan/kaki satu arah di semua frame, tidak
  ada rasa jalan mundur, view tidak pop di tengah glide,
  stride planted tidak meluncur, bob/lean sefase; perubahan arah hadap
  hanya terjadi bila ada sumber `Vxxx`. Buktinya dua
  lapis dan dua-duanya wajib: (a) facing tiap karakter yang
  tampil dicek visual pada tiap langkah audit 0,1 detik
  seluruh file ini; (b) arah hadap/view/mirror tiap karakter
  diverifikasi untuk setiap frame di antara langkah itu dari
  pose timeline/kunci view-nya (satu arah hadap mengendalikan
  view/mirror/fitur wajah/lean/kaki, Tahap 5b, tanpa flip
  depan↔samping atau mirror pop di frame mana pun).
  Sampel 0,1 detik saja tanpa verifikasi antarframe itu
  tidak membuktikan facing semua frame dan tidak meloloskan
  butir ini; satu frame saja muka/badan/kaki beda arah =
  temuan, file ditahan.
- **Mulut sinkron:** mulut bergerak saat dialog dan sinkron
  dengan suara/kata terucap dari word alignment dalam
  toleransi ≤2 frame (5e), >2 frame = temuan; mulut diam saat
  bukan gilirannya kecuali reaksi tertulis.
- **Reaksi:** dua jam pemicu dicek terpisah dan dua-duanya
  wajib lolos — jam kata: reaksi pendengar/kerumunan dan swap
  ekspresi mendarat di frame kata/suara pemicunya dalam
  toleransi ≤2 frame (5e), >2 frame = temuan; jam visual:
  pemicu visual reaksi itu sudah ditunjukkan dan selesai
  terbaca/terlihat sebelum frame reaksinya (pemicu tampil
  sesudah/bersamaan reaksi, atau reaksi digeser >2 frame
  demi menunggu visual, = temuan); ekspresi sesuai
  kalimat/emosi narasi beat itu.
- **Stillness dan freeze:** hold karakter yang disengaja sah hanya bila
  cocok dengan naskah/aksi pendengaran/penantian yang sedang berlangsung;
  jangan menambah gestur untuk memecahnya. Hold yang tidak punya alasan
  cerita atau yang menyembunyikan aksi tertulis adalah temuan. Freeze
  teknis seluruh frame ≥4 frame tetap gagal sesuai ambang tunggal; ini
  terpisah dari karakter yang sengaja diam sementara latar/kamera/frame
  tetap hidup.
- **Item:** item yang dipakai/disebut tokoh tampil, terbaca,
  grounded, digerakkan tokohnya mengikuti aksi skrip (kontak
  tangan tepat sasaran, urutan ambil-pakai-letakkan benar;
  item dibuka/ditutup/digeser/diputar/ditekan bergerak hanya
  lewat bagian bergerak terpisahnya berputar/bergeser di
  pivot engsel/rel/titik tekannya dengan kontak tangan di
  bagian itu — bukan swap model utuh dan bukan seluruh item
  yang bergeser/berputar),
  zoom/punch perkenalan item dimulai sebelum kata item
  (frame mulai = frame kata item − durasi move) dan tiba di
  framing item pada frame kata item itu dalam toleransi
  ≤2 frame (5e) (bukan mulai di kata item lalu tiba jauh
  sesudahnya, bukan tiba jauh sebelum kata),
  dan kamera kembali halus sesudah perkenalannya.
- **Kamera:** movement sama persis CAS, diukur angkanya per
  move di file full ini lawan rentang Tahap 5a — glide
  smootherstep 18–40 frame, peak speed 7,9–14,1 px_L/frame
  di 1280×720, satu glide maksimum 300,8 px_L dan reframe
  total di atas itu terbukti dipecah glide bertahap yang
  tiap tahapnya masuk rentang (waypoint tanpa hold statis/
  cut, karakter tetap beraksi) atau kamera mengikuti subjek
  (Tahap 5a); hold creep push-in 0,15–0,35 %/frame dengan
  total zoom kumulatif per segmen creep kontinu ≤20%
  (faktor akhir/awal ≤1,20, terbukti di tabel angka kamera;
  hold lebih lama dipecah glide/reframe/follow sebelum cap
  tercapai — Tahap 5a) (tidak ada hold
  statis ≥4 frame, tidak ada hand-held float); punch
  0,6 %/frame selama ±35 frame di kata pukulan (frame impact selisih ≤2 frame dari kata pukulan, 5e), dan
  punch/glide zoom item dimulai sebelum kata item lalu tiba
  di framing item pada frame kata item dalam toleransi ≤2 frame (5e/5f);
  roll 4–4,6° selama ≥18 frame di beat penekanan lalu kembali
  lewat level; kick ±1,7 px_L dan roll ±0,23° per unit meluruh
  habis 7 frame mulai frame pertama impact; XFADE 6–8 frame
  hanya pindah lokasi, cut hanya pindah lokasi (cut di
  dalam lokasi beralasan lompatan/reframe besar/perjalanan
  = temuan; roll konstan/permanen atau di luar beat
  penekanan = temuan), foreground
  ±1/3 shot tidak menutup wajah, DOF fokus di mata/item yang
  diperkenalkan. Satu move di luar rentang = temuan kamera,
  file ditahan.
- **Komposisi final:** komposisi shot final dinilai di
  animasi ini, bukan di still dunia Gate 3, dan dinilai
  lawan **rubrik komposisi landscape 1280×720 Tahap 5a**,
  bukan side-by-side lawan frame portrait CAS (frame CAS
  hanya pembanding gaya/look). Verifier fresh memberi skor
  composition ≥7 hanya bila tabel rubrik landscape per
  scene kunci lolos semua butirnya (vertikal head-top/
  tinggi tokoh/horizon dalam px_L per jenis shot, pusat
  subjek lawan garis sepertiga x=427/853 dan lead room,
  margin aman 64/36 px_L, foreground ±1/3 shot selebar
  128–320 atau 72–180 px_L di tepinya terbaca atau dibuang
  dan tidak menutup wajah, sight-line kamera final bersih).
  Composition di bawah 7, satu butir rubrik gagal,
  sight-line final tertutup, atau foreground final menutup
  wajah/item kunci = temuan, file ditahan. Tabel rubrik dan
  skor composition ini disimpan di `qc-v<N>/` bersama skor
  kategori lain; lolos Gate 3 tidak pernah meloloskan
  komposisi final.
- **Efek gambar:** tiap efek di file full bersumber terlihat
  di scene yang sama, sesuai tempat dan waktunya (Tahap 3a):
  tidak ada efek outdoor/interior tanpa sumber terlihat,
  tidak ada efek outdoor CAS di interior, dan tidak ada efek
  siang (kilau/sun disc/bloom matahari, haze terang siang)
  di shot malam. Satu efek saja tanpa sumber/salah tempat/
  efek siang di malam = temuan, file ditahan.

**Loop fail-hard QC file full:** satu temuan saja pada isi
QC di atas = file full **DITAHAN**, tidak dikirim ke user
sebagai hasil/preview, tidak dilanjutkan ke tahap berikutnya,
dan tidak dikirim dengan catatan kekurangan. Perbaikan QC visual Tahap 5
mengikuti subbagian K: maksimum **2 batch per baseline**, setiap batch
memperbaiki cluster akar penyebab, membuat versi render baru, menjalankan
regression helper, lalu QC ulang **seluruh file full dari awal**. Semua aksi
PASS dan scene yang sudah terkunci wajib tetap PASS/tidak berubah tanpa
allowlist beralasan. Jika setelah batch kedua masih ada temuan, set BLOCKED,
simpan bukti/log dan laporkan blocker; jangan looping tanpa batas atau
mengirim file gagal. Hanya file full yang lolos QC internal ini yang dikirim
ke user untuk persetujuan, beserta skor lolosnya. Animatic internal bukan
preview untuk user; tidak ada preview klip pendek pada tahap mana pun.
Penolakan user atas hasil full berarti perbaikan dan render
ulang versi baru, dan hasil full baru itu wajib melewati QC
internal file full yang sama dari awal sebelum dikirim lagi
untuk dinilai user. **Belum disetujui user = tidak lanjut ke
Tahap 6/7.** Persetujuan user mengunci file `anim-v<N>.mp4`
persis itu beserta kode story/shot yang merendernya
(Prinsip 9): SFX/ambience Tahap 6 dan cek framing subtitle/
watermark Tahap 7 wajib dibuat lawan versi animasi terkunci
itu, dan mengubah animasi sesudah disetujui berarti
`anim-v<N+1>.mp4` + QC file full + persetujuan ulang, serta
menggugurkan mix, cek framing subtitle/watermark, final,
dan thumbnail yang bergantung padanya.

---

### 5g. Arah visual, animasi, kamera, subtitle, dan audio (Rick Clips + Stikilat)

Panduan arah; rincian di `references/arah-kreatif-stikilat-rick-clips.md`.
Semua gate CAS/angka Tahap 5a–5f tetap berlaku; bagian ini mengatur kualitas
yang dilihat penonton dan tidak menambah ambang angka baru.

- **Karakter sederhana di dunia dimensional.** Karakter 2D/semi-2D bergaya
  CAS (kepala besar kontras, wajah garis sederhana, badan ringkas, anggota
  tipis, identitas lewat pakaian/aksesori) ditempatkan meyakinkan di dunia 3D
  painted: foreground/middle/background terpisah, bayangan kontak, kaki
  menapak, skala dan perspektif benar, prop cerita besar dan terbaca. Rasio
  kepala referensi bukan gate. Jangan mengganti arsitektur render tanpa bukti
  penyebab (pahami rig/billboard/pose yang ada dan uji perbaikan terkecil
  dulu).
- **Animasi menyampaikan aksi.** Untuk setiap aksi penting: apa yang
  dilakukan, objek yang disentuh, arah dan maksud gerakan, arah hadap, tumpuan
  berat, kontak, serta awal-aksi-hasil. Jalan, lari, merangkak, duduk,
  menjangkau, mengambil, membawa, mendorong, membuka, berbalik, jatuh, dan
  berkendara tidak boleh diwakili gerakan generik yang sama. Hindari kaki
  meluncur, teleport pose, tembus badan/prop, tangan meleset, prop bergerak
  tanpa sebab, hadap salah, skala/bayangan tidak cocok, dan pose statis
  berulang pengganti aksi.
- **Komposisi.** Satu ide/aksi visual jelas per scene; foreground dan
  kedalaman mengarahkan perhatian tanpa mengacak-acak frame; utamakan perilaku
  dan bukti visual dibanding reaksi generik saat narasi menyebut aksi
  spesifik; cutaway/detail lingkungan hanya bila memperjelas cerita atau
  transisi.
- **Kamera sinematik termotivasi.** Establishing/wide, medium, close-up,
  push-in, pan, tilt, tracking, orbit, aerial dipakai sesuai kebutuhan;
  gerak kamera mengikuti aksi dan beat emosi, bukan dekorasi. Durasi shot dan
  frekuensi perubahan framing mengikuti kebutuhan pemahaman dan emosi — bukan
  gate "cut tiap N detik".
- **Subtitle dan audio.** Prioritas sinkron kata + keterbacaan; jumlah kata
  per kartu bukan gate tetap; gaya terkunci Tahap 7 tetap. Tanpa musik tetap
  berlaku dan target loudness tidak diubah karena asumsi tentang referensi.

---

## Tahap 6 — SFX + ambience tempat, tanpa musik

- **Musik dihapus, tidak perlu.** Tidak ada lagu latar, tidak ada
  musik ambient, tidak ada kredit musik. Yang ada VO + SFX aksi +
  ambience suara latar tempat. Musik march dan template audio CAS
  **tidak diambil**.
- **Arah referensi bukan dasar perubahan mastering.** Klaim musik/SFX
  video referensi belum terverifikasi; target loudness/true peak Tahap 6/8
  tetap berlaku tanpa bukti baru.
- **Ambience mengikuti tempat adegan, wajib ada.** Tiap lokasi/
  adegan punya suara latar tempatnya sendiri yang hidup di bawah
  VO: keramaian pasar di pasar, hujan bila adegannya hujan,
  jangkrik dan sunyi malam di luar ruangan malam, dengung ruangan
  dan bunyi jauh yang wajar di dalam ruangan, dan seterusnya
  mengikuti tempat, waktu, dan cuaca yang tertulis di skrip.
  Ambience berubah/berpindah bersama perpindahan lokasi atau
  waktu adegan, tidak jalan terus menembus lokasi lain, dan
  tidak ada ambience acak yang tidak cocok tempatnya. Sumber
  ambience adalah tempat adegan itu sendiri, jadi bunyinya boleh
  dari luar frame (keramaian, hujan, jangkrik) asal memang bunyi
  wajar tempat itu; ambience bukan pengganti musik dan levelnya
  masuk batas terukur di bawah (≤ referensi VO −12 LU),
  tidak menutupi kata.
- **SFX hanya untuk aksi yang memang berbunyi, sinkron aksi
  animasi yang terlihat.** Aksi yang secara wajar mengeluarkan
  bunyi punya bunyi pasangannya di momen aksinya: target frame
  persis aksi terlihatnya, gate lolos selisih ≤2 frame di 30 fps
  (toleransi sinkron Tahap 5e), >2 frame = temuan Gate 6:
  bunyi kendaraan mengikuti geraknya, saklar berbunyi pas ditekan,
  pintu berbunyi pas dibuka/ditutup, langkah kaki pas kaki menapak,
  dan seterusnya mengikuti item yang diinteraksi di skrip.
  Aksi senyap wajar tidak diberi SFX: kedip, swap ekspresi,
  menoleh/melihat, gerakan mulut bicara (suaranya VO), napas,
  dan gerak badan/tangan yang tidak menyentuh/menggerakkan benda
  berbunyi berjalan senyap — memberi bunyi pada aksi senyap
  seperti itu adalah temuan Gate 6, bukan kelengkapan.
- SFX aksi mulai dan berhenti bersama aksinya: kendaraan berhenti
  bunyi geraknya berhenti, jalan berhenti langkah berhenti. Tidak
  ada SFX aksi tanpa sumber visual, tidak ada aksi yang memang
  berbunyi tanpa bunyi, dan tidak ada SFX untuk aksi senyap
  wajar. Aturan sumber visual ini untuk SFX aksi; ambience tempat
  mengikuti aturan ambience di atas.
- **Jalur ambience masuk merge final wajib eksplisit, bukan
  aset lepas per adegan.** Ambience semua adegan dirakit di
  tahap ini menjadi satu stem ambience full episode
  `audio/ambience.ogg` di folder episode (stem SFX-nya
  `audio/sfx.ogg`, mix dengar Gate 6 `audio/mix-v<N>.ogg`): timeline-nya sama persis dengan VO/animasi
  terkunci (mulai di detik 0 episode, durasi full episode,
  ambience tiap adegan masuk/berpindah di batas lokasi/waktu
  adegannya, tidak ada lubang tanpa ambience di adegan yang
  wajib berambience). Stem inilah yang dikemas
  `episodes/<episode>/assets/ambience.ogg.b64` di repo render,
  di-decode `scripts/decode-assets.sh` menjadi
  `episodes/<episode>/decoded/ambience.ogg`, lalu masuk
  `merge_mode=final` sebagai input audio ketiga
  `scripts/merge-final.sh` dan di-mix bersama VO + SFX
  (`amix=inputs=3`). Ambience yang hanya ada sebagai file
  per adegan, hanya terdengar di mix dengar lokal, atau tidak
  dikemas `ambience.ogg.b64` = belum punya jalur masuk merge
  = Gate 6 belum lolos; merge final tanpa file ambience itu
  wajib gagal, bukan jalan tanpa ambience.
- **Sumber dan lisensi ambience/SFX wajib dicatat di
  `qc-v<N>/` episode itu** (satu-satunya lokasi QC): tiap aset
  ambience dan SFX yang dipakai dicatat sumbernya (dari mana
  diambilnya) dan lisensinya (nama lisensi, boleh monet atau
  tidak, wajib kredit atau tidak). Bila wajib kredit, catatan
  itu wajib memuat **teks kredit persis** yang harus tampil
  (nama pencipta/sumber + lisensi sebagaimana dituntut
  sumber/lisensinya), bukan cuma tanda "wajib kredit" — teks
  persis inilah yang direkonsiliasi Gate 9 caption Tahap 9c,
  dan catatan wajib kredit tanpa teks persisnya = catatan
  belum lengkap. Aset yang sumber/lisensinya
  tidak jelas, atau lisensinya tidak aman monet, tidak dipakai —
  diganti aset lain yang jelas, bukan dipakai dulu baru dicatat
  belakangan. Kewajiban kredit dari catatan ini yang menentukan
  kredit di caption Tahap 9c.
- **Level mix terukur, bukan kesan "lebih pelan".** Mix akhir
  loudnorm **−15 ±1 LUFS** terintegrasi (−16 sampai −14 LUFS),
  true peak ≤ −1,3 dBTP. Referensi VO adalah loudness
  terintegrasi stem VO selama bicara aktif (gated) episode itu.
  Di tiap adegan: loudness terintegrasi stem ambience
  **≤ referensi VO −12 LU**; loudness momentary maksimum
  (jendela 400 ms) stem SFX selama VO bicara **≤ referensi
  VO −3 LU**, dan di luar bicara **≤ referensi VO +3 LU**.
  Narator/dialog tetap jelas terdengar dan tidak ada kata yang
  tertutup bunyi latar atau efek; angka masuk rentang tetapi
  kata tertutup tetap temuan.
- **Bukti sinkron + level wajib berupa tabel terukur** di
  `qc-v<N>/`: per SFX aksi — frame aksi terlihat, waktu onset
  SFX, selisihnya dalam frame (lolos ≤2 frame di 30 fps,
  >2 frame = temuan); per adegan — referensi VO, loudness
  ambience + selisihnya, momentary maksimum SFX selama dan di
  luar bicara + selisihnya; plus loudness terintegrasi dan true
  peak mix. SFX/adegan tanpa baris tabel, atau tabel tanpa
  angka selisih, = sinkron/level belum terbukti = Gate 6 belum
  lolos. Kesan dengar saja tidak meloloskan sinkron/level.

**Gate 6 (fail-hard):** dengarkan mix penuh lawan animasi dan
cek semuanya: VO jelas dan level ambience/SFX masuk batas
terukur di atas di tiap adegan (ambience ≤ referensi VO −12 LU,
SFX momentary ≤ referensi VO −3 LU selama bicara dan
≤ referensi VO +3 LU di luar bicara; tidak ada kata tertutup),
ambience tiap adegan ada
dan cocok tempat/waktu/cuacanya serta berpindah bersama
lokasinya, stem ambience full episode `ambience.ogg`
(timeline sama persis VO/animasi terkunci, siap dikemas
`ambience.ogg.b64` untuk merge final) ada dan lengkap
tanpa lubang, tiap aksi yang memang berbunyi bunyinya pas di
momennya dalam toleransi sinkron ≤2 frame terbukti tabel
sinkron + level dan berhenti bersama aksinya, tidak ada SFX tanpa
sumber visual, tidak ada SFX untuk aksi senyap wajar (kedip/
ekspresi/menoleh dan sejenisnya),
tidak ada bunyi nggak jelas, tidak ada musik, loudness mix
−15 ±1 LUFS dan true peak ≤ −1,3 dBTP, dan catatan sumber + lisensi
semua aset ambience/SFX di `qc-v<N>/` episode itu lengkap. Satu temuan
saja = Gate 6 **GAGAL**, mix **DITAHAN**: tidak dilanjutkan ke
tahap berikutnya dan tidak dikirim ke user sebagai hasil atau
dengan catatan kekurangan. Perbaiki (ganti aset, atur volume,
geser bunyi ke momen aksinya, lengkapi catatan), lalu dengarkan
dan cek ulang mix penuh dari awal, ulangi looping sampai nol
temuan. Hanya mix yang lolos Gate 6 yang lanjut ke Tahap 7.
Lolos Gate 6 di tahap ini tidak final: SFX/ambience wajib dicek
ulang sebagaimana terdengar di file final full Tahap 8 (audit
frame per 0,1 detik seluruh file sambil memutar audio final);
temuan SFX/ambience di file final = Gate 8 gagal, file ditahan.
Mix yang lolos Gate 6 terkunci versinya (Prinsip 9) sebagai mix
yang dibuat lawan versi animasi dan VO terkunci yang tercatat
di catatan kuncinya; mix yang dibuat lawan animasi/VO versi
lain belum lolos Gate 6. Mengganti aset, timing, atau level
sesudah lolos berarti versi mix baru + Gate 6 ulang, dan
menggugurkan file final yang sudah menggabung mix sebelumnya.

---

## Tahap 7 — Subtitle word-aligned dan watermark

- Subtitle dalam **bahasa terpilih (Indo/Inggris), sama dengan
  bahasa dialog/narasi yang diucapkan** — versi Indo subtitle
  Bahasa Indonesia, versi Inggris subtitle Bahasa Inggris;
  dilarang subtitle beda bahasa dari suara VO-nya. Subtitle
  dibakar di frame animasi
  (aturan no-caption CAS tidak diambil),
  **frasa pendek saja, bukan kalimat panjang** (keputusan user
  2026-12-22: contoh subtitle kalimat penuh dinilai kepanjangan).
  Ejaan asli yang benar, bukan ejaan bunyi TTS.
- **Timing dari word-level alignment audio VO, wajib.** Start/end
  tiap frasa subtitle diambil dari `vo/word-alignment.json`
  (Tahap 4): start = start kata pertama frasa, end = end kata
  terakhir frasa. **DILARANG membagi waktu segmen secara
  proporsional** menurut panjang karakter, jumlah kata, atau
  panjang frasa di dalam segmen, dan dilarang interpolasi linear
  antar ujung segmen — cara itu yang membuat subtitle drift dari
  kata terucap. Word alignment belum ada = buat dulu dari audio
  VO rakitan final, subtitle tidak jalan dari estimasi. VO
  dipotong/disambung/dirakit ulang sesudah alignment dibuat =
  alignment lama gugur dan wajib dihitung ulang dari audio
  rakitan hasil potong/sambung terakhir sebelum subtitle
  dibuat/dicek; subtitle tidak boleh dibangun dari alignment
  sebelum potongan terakhir.
- **Prioritas subtitle: sinkron suara menang.** Bila aturan
  subtitle saling bertabrakan, urutannya tetap: (1) sinkron
  dengan kata terucap dari word alignment, (2) frasa 5-8 kata,
  (3) durasi tampil minimum 1,4 detik, (4) hilang saat jeda
  bicara. Aturan nomor 2-4 adalah target yang menyesuaikan;
  ketiganya tidak boleh menggeser start/end subtitle menjauhi
  kata terucapnya, menahan subtitle sesudah katanya selesai,
  memunculkan kata sebelum terucap, atau membuat overlap.
- **Frasa target 5-8 kata**, dipotong di batas klausa/frasa
  bicara alami dan tidak menyeberang ganti pembicara. Frasa di
  luar 5-8 kata boleh hanya bila memaksakan 5-8 kata merusak
  sinkron suara, menyeberang pembicara, atau memotong klausa
  secara tidak alami; pengecualian itu tercatat di laporan QC
  subtitle dan bukan kegagalan bila sinkronnya terjaga.
- **Jumlah kata per kartu bukan gate tetap.** Frasa 5–8 kata adalah
  target yang menyesuaikan sinkron dan keterbacaan; referensi berbeda-beda
  (1–3 kata di vertikal, frasa lebih panjang di landscape), jadi jangan
  memaksa satu jumlah kata persis untuk setiap kartu. Pecah di satuan tutur
  alami, jangan menutupi wajah/tangan/prop penting/aksi kritis, jaga margin
  aman, dan verifikasi timing dari audio nyata.
- **Durasi tampil target minimum 1,4 detik** per frasa, hanya
  sejauh kata terucapnya sendiri memang selama itu. Frasa yang
  kata terucapnya lebih singkat **tidak ditahan** sampai 1,4
  detik: subtitle hilang mengikuti end kata terakhirnya, walau
  durasi tampilnya <1,4 detik. Pengecualian tercatat di laporan
  QC subtitle dan bukan kegagalan bila sinkronnya terjaga.
- **Hilang saat jeda bicara** adalah target di bawah sinkron
  suara: subtitle hilang mengikuti end kata terakhir frasa dan
  frasa berikutnya baru muncul di kata pertamanya. Aturan ini
  tidak boleh dipakai untuk memotong subtitle sebelum kata
  terakhirnya selesai terucap atau menggeser start frasa
  berikutnya menjauhi kata pertamanya.
- **Drift maksimum 0,2 detik dari kata terucap di audio,
  tanpa pengecualian:** selisih start subtitle dengan bunyi
  awal kata pertama frasa di file VO rakitan final ≤0,2 detik,
  dan end subtitle dengan bunyi akhir kata terakhir frasa di
  audio itu ≤0,2 detik. Drift diukur lawan audio-nya, bukan
  lawan `vo/word-alignment.json` yang dipakai membangun
  subtitle itu: mengukur subtitle lawan alignment-nya sendiri
  itu melingkar — alignment yang salah akan tetap terlihat
  drift 0 dan lolos palsu. Tidak ada penahanan minimum 1,4
  detik atau aturan lain yang boleh melewati batas drift ini.
- **File ASS wajib dibuat di tahap ini, bukan diasumsikan ada:**
  hasil Tahap 7 adalah file `subtitles.ass` di folder episode,
  dibuat dari frasa + timing word alignment di atas dan gaya
  terkunci di bawah — berisi `[Script Info]` dengan
  `PlayResX=1280`/`PlayResY=720`, satu style terkunci di
  `[V4+ Styles]`, dan satu event `Dialogue` per frasa subtitle
  di `[Events]` (start/end persis timing frasanya, teks ejaan
  asli bahasa terpilih, maksimal 2 baris; override tag yang
  mengubah gaya terkunci dilarang). File inilah satu-satunya
  sumber subtitle yang dibakar merge final: salinannya di repo
  render `episodes/<episode>/subtitles.ass` wajib identik
  persis (checksum sama) dengan versi terkunci Gate 7 ini.
  File ASS belum dibuat, event frasa hilang/berlebih lawan
  daftar frasa, atau salinan repo beda checksum = Gate 7
  belum lolos dan render final belum boleh jalan — subtitle
  tidak boleh lahir dari format lain (SRT/VTT/teks lepas) atau
  dibuat dadakan di job merge.
- **QC subtitle sebelum final (wajib, terukur, dilaporkan):**
  ukur dari file `subtitles.ass` final itu lawan bunyi kata di audio VO
  rakitan final — awal/akhir kata pertama dan terakhir tiap
  frasa diverifikasi langsung dari audio itu (alignment segar
  atas audio rakitan final dan/atau cek dengar/waveform),
  terpisah dari file alignment yang dipakai membangun
  subtitle — dan laporkan
  — drift maksimum start dan end lawan audio (detik), durasi tampil minimum
  dan median, jumlah frasa berdurasi <1,4 detik, jumlah frasa di
  luar 5-8 kata, dan jumlah overlap antar frasa. Yang menggagalkan
  QC hanya pelanggaran prioritas sinkron suara: drift start/end
  >0,2 detik, kata tampil sebelum terucap atau tertahan sesudah
  selesai terucap melewati batas drift, dan overlap antar frasa
  (harus 0). Bahasa subtitle juga wajib sama dengan bahasa
  terpilih dan dialog/narasi yang diucapkan; subtitle beda
  bahasa dari suara VO adalah kegagalan QC. Frasa <1,4 detik, frasa di luar 5-8 kata, atau
  penyimpangan hilang-saat-jeda yang terjadi demi menjaga sinkron
  suara dicatat sebagai pengecualian prioritas, bukan kegagalan.
  Laporan disimpan di `qc-v<N>/` episode itu. Subtitle yang persis
  mengikuti alignment tetapi meleset dari bunyi kata di audio
  tetap pelanggaran drift — yang salah alignment-nya, dan
  alignment itu dihitung ulang dari audio rakitan final.
  Ada pelanggaran sinkron
  = perbaiki alignment/potongan frasa dulu, bukan render final.
- **Gaya subtitle terkunci dan terukur (file ASS
  `subtitles.ass`, `PlayResX=1280`, `PlayResY=720`):**
  `Fontname=Noto Sans` (font yang diinstall workflow render),
  `Fontsize=38`, `Bold=-1`, `PrimaryColour=&H00FFFFFF` (putih),
  `OutlineColour=&H00000000` (hitam), `BorderStyle=1`,
  `Outline=3`, `Shadow=2`, `Alignment=2` (bawah-tengah),
  `MarginL=64`, `MarginR=64`, `MarginV=36`, `ScaleX=100`,
  `ScaleY=100`, `Spacing=0`. Toleransi render: ukuran glyph
  terukur 36–40 px_L, outline 2,5–3,5 px_L. Maksimal 2 baris
  per frasa, lebar baris terpanjang ≤1.152 px_L (90% lebar
  frame), tidak ada teks terpotong tepi frame. Nilai gaya di
  luar ini — font lain, ukuran di luar toleransi, tanpa
  outline hitam, posisi bukan bawah-tengah, margin berubah —
  adalah temuan Gate 7, bukan pilihan bebas per episode.
- Speaker ketahuan dari mulut + subtitle; tanpa label nama kecuali
  skrip membutuhkan.
- Watermark memakai **logo Cerita Fiksi yang disetujui user
  2026-12-22** ("nah boleh"): file transparan
  `~/workspace/films/cerita-fiksi-stikilat/assets/logo-cerita-fiksi-transparent.png` (logo Cerita Fiksi
  yang disetujui user; background putih
  dibuang, **diblend nyatu ke frame, bukan ditempel stiker kotak**).
  Ukuran **120 ±6 px_L lebar** di frame 1280×720 (tinggi
  mengikuti rasio aspek file logo, dilarang stretch),
  **opacity 65 ±5%**, kanan atas margin kanan dan atas
  masing-masing **18 ±3 px_L**, konsisten semua episode dan
  tampil di seluruh durasi file final.
- **Bukti keterbacaan + watermark sebelum final (wajib,
  disimpan di `qc-v<N>/` episode itu):** (1) tabel gaya subtitle
  dari file ASS final (semua nilai gaya terkunci di atas,
  jumlah baris maksimum, lebar baris terpanjang terukur);
  (2) verifikasi file logo: path persis di atas, file ada,
  PNG berkanal alpha dengan background transparan (alpha sudut
  = 0, bukan kotak putih/opak), dimensi dan rasio aspek
  tercatat; (3) still komposit contoh pada ukuran final
  1280×720 — minimal satu per lokasi dan per kondisi cahaya
  yang tampil (day/golden/interior/malam) — dengan subtitle
  contoh frasa terpanjang dan watermark terpasang persis nilai
  final, membuktikan teks terbaca jelas lawan background
  terang maupun gelap, tidak terpotong, dan subtitle maupun
  watermark tidak menutup wajah, item kunci, atau
  papan/tulisan wajib terbaca. Bukti hilang, still contoh
  tidak mencakup lokasi/kondisi cahaya yang tampil, atau satu
  nilai di luar toleransi = Gate 7 belum lolos, render final
  belum boleh jalan.

**Gate 7:** file `subtitles.ass` episode sudah dibuat di
tahap ini (satu event `Dialogue` per frasa, gaya terkunci,
salinan repo render identik checksum) dan laporan QC subtitle
membuktikan prioritas sinkron
suara terpenuhi sebelum render final Tahap 8: drift start/end
lawan bunyi kata di audio VO rakitan final maks ≤0,2 detik
(bukan lawan file alignment pembangun subtitle-nya, dan
alignment itu sendiri hasil hitung ulang sesudah
potong/sambung VO terakhir), overlap = 0, dan bahasa subtitle sama dengan
bahasa terpilih (Indo/Inggris) serta dialog/narasi yang
diucapkan. Frasa 5-8 kata, durasi tampil
minimum 1,4 detik, dan hilang saat jeda bicara dipenuhi sejauh
tidak merusak sinkron; penyimpangannya demi sinkron tercatat
sebagai pengecualian prioritas dan tidak menggagalkan gate.
**Keterbacaan subtitle dan watermark ikut digate di Gate 7,
bukan hanya sinkron:** gaya ASS persis nilai terkunci di atas
(Noto Sans Bold 38, putih, outline hitam 3, bawah-tengah,
margin 64/64/36, maks 2 baris, lebar baris ≤1.152 px_L) dan
watermark persis nilai terkunci (file logo transparan yang
disetujui, lebar 120 ±6 px_L tanpa stretch, opacity 65 ±5%,
margin kanan/atas 18 ±3 px_L, blend alpha tanpa kotak stiker),
dibuktikan tabel gaya, verifikasi file logo, dan still
komposit contoh per lokasi/kondisi cahaya sebagaimana di
atas. Satu nilai di luar toleransi, file logo salah/tidak
transparan, teks tidak terbaca/terpotong, atau
subtitle/watermark menutup wajah/item kunci/tulisan wajib
terbaca = Gate 7 gagal, file ditahan, diperbaiki dan dicek
ulang sampai nol temuan sebelum render final.
Lolos Gate 7 di tahap ini tidak final: subtitle terbakar dan
watermark wajib dicek ulang **sebagai gambar terbakar di frame
file final itu sendiri** full Tahap 8 (audit frame per 0,1
detik seluruh file sambil memutar VO final, plus bukti frame
terbakar yang diekstrak dari file final) — tabel gaya ASS dan
still komposit contoh sebelum final bukan bukti subtitle
terbakar dan tidak meloloskan cek itu; yang dinilai piksel
teks sebagaimana terbakar di frame final: sinkron kata,
overlap, keterbacaan gaya terkunci, bahasa, dan watermark
terukur di frame final;
temuan subtitle/watermark di file final = Gate 8 gagal, file
ditahan. Subtitle + watermark yang lolos Gate 7 terkunci
versinya (Prinsip 9) sebagai versi yang dibuat lawan VO/
alignment dan animasi terkunci yang tercatat di catatan
kuncinya; hanya versi terkunci itu yang boleh masuk merge
final Tahap 8. Mengganti teks/timing/gaya subtitle atau
watermark sesudah lolos berarti versi baru + Gate 7 ulang,
dan menggugurkan file final yang sudah menggabung versi
sebelumnya.

---

## Tahap 8 — Render + QC gate akhir

Render adalah hasil akhir video, dan QC adalah bagian dari tahap ini,
bukan tahap terpisah: file hasil render wajib lolos QC di bawah ini
sebelum dikirim ke user. **Titik persetujuan user atas file
final hanya satu: akhir tahap ini, sesudah Gate 8 lolos** —
file final yang lolos — nama kanonis tunggalnya
`final-v<N>.mp4` di folder episode (rename dari artifact di
8a) — beserta skor lolosnya dikirim ke user
satu kali untuk persetujuan, dan pengiriman itu satu-satunya
pengiriman file final. Belum disetujui user = tidak lanjut
Tahap 9; persetujuan user mengunci file final versi persis
itu beserta skor lolosnya (Prinsip 9). Tahap 9d bukan titik
persetujuan kedua dan tidak mengirim ulang file final. Gagal QC = perbaiki, render ulang versi baru,
QC ulang seluruh file, loop sampai bersih. Render final hanya
boleh menggabung input terkunci yang tercatat (Prinsip 9):
versi animasi yang disetujui user, versi VO yang disetujui
user, versi mix yang lolos Gate 6, dan versi subtitle/
watermark yang lolos Gate 7, persis sebagaimana catatan
kuncinya. Satu input saja bukan versi terkunci atau tidak
cocok catatan kunci = render final belum boleh jalan; input
itu dikembalikan ke tahapnya untuk digate/disetujui ulang
dulu, bukan digabung apa adanya.

### 8a. Render

- **Format final terkunci:** 1280×720 landscape, **30 fps**,
  video **H.264 yuv420p**, audio **AAC stereo 48 kHz**,
  **faststart** (atom `moov` sebelum `mdat`). **Durasi final
  = durasi animasi terkunci, yaitu `total_frames`/30 detik**,
  toleransi container ±1 frame (0,034 detik); durasi stream
  video dan audio final selisihnya ≤1 frame. Lawan VO: VO
  terkunci wajib muat utuh di dalam durasi itu — kata
  terakhir beserta decay-nya selesai sebelum file berakhir,
  dan VO/stem SFX/ambience yang lebih panjang dari durasi
  animasi adalah temuan yang menggagalkan merge, bukan
  dipotong. **`-shortest` dilarang** di merge final karena
  memotong ekor stream yang lebih panjang diam-diam; audio
  yang lebih pendek di-pad hening sampai durasi animasi.
  Bukan 2K CAS; semua parameter pixel memakai
  **registry pixel landscape Prinsip 6** (post CAS faktor
  0,375 dari 1080×1920, gerak kamera faktor 0,5625 dari
  720×1280, bloom mip 640×360), jadi look sama persis di
  ukuran fiksi dan tidak ada angka portrait yang dipakai
  mentah di frame landscape.
- **Tanpa estimasi durasi render:** jangan melaporkan estimasi/
  ETA atau menjanjikan waktu selesai sebelum/selama render.
  Yang wajib adalah laporan progres asli selama render jalan:
  tahap berjalan dan chunk selesai dari total chunk, dihitung dari
  job chunk matrix run itu (`completed`+`success` lawan total job
  chunk; helper sisi agent
  `references/github-render/scripts/github-render.sh`
  (path relatif folder skill ini) perintah `progress`/`watch`,
  atau API jobs run, bukan `gh run watch` saja — mekanisme
  lengkap di bullet Render tanpa estimasi durasi di atas),
  dilaporkan tiap chunk selesai/gagal dan tiap pindah tahap.
- **Episode panjang terdefinisi: `total_frames` > 4.500 frame**
  (durasi > 150 detik di 30 fps, di atas plafon lama
  20 chunk × 225 frame) — definisi ini berlaku di seluruh
  skill, termasuk risiko OOM `short_qa.py` di Kebutuhan
  teknis. **Render chunked di GitHub wajib untuk semua
  render full, episode panjang maupun bukan** (acuan
  `chunk_frames` 225): tidak ada jalur render/concat/mux
  manual lokal. Memotong frame range per chunk, memverifikasi
  jumlah frame tiap chunk dengan ffprobe, menangani chunk
  gagal, dan menggabungkan chunk adalah langkah internal
  workflow template di runner (`render-chunk.sh`,
  `verify-chunks.sh`, `merge-final.sh`), bukan resep yang
  dijalankan agent sendiri di lokal — concat/mux manual
  lokal dilarang karena bisa membuang subtitle, watermark,
  SFX, atau ambience dari file final. File final hanya
  lahir dari job merge workflow `merge_mode=final`, file
  animasi Tahap 5 hanya dari `merge_mode=animation`; ffmpeg
  lokal hanya untuk QC/decode pemeriksaan, tidak pernah
  untuk merakit file animasi/final. **Workflow
  sanggup episode panjang:** matrix chunk dihitung dinamis dari
  `total_frames`/`chunk_frames` sampai batas matrix GitHub 256
  chunk (`max-parallel: 20`), bukan plafon tetap 20 chunk
  (20 × 225 frame = 150 detik saja, di bawah durasi episode
  1.000–1.500 kata). Bila `chunk_frames` menghasilkan >256
  chunk, chunk efektif dinaikkan otomatis secukupnya
  (`ceil(total_frames/256)`) dan **chunk efektif yang sama
  diteruskan ke job merge**, jadi `verify-chunks.sh` memeriksa
  ukuran chunk yang benar-benar dirender — menaikkan
  `chunk_frames` tidak merusak verify, dan tidak ada default
  225 yang diam-diam dipakai merge. **Chunk gagal/crash
  browser di-retry chunk itu saja** lewat input workflow
  `only_chunk=<indeks chunk 0-based>` dengan
  `total_frames`/`chunk_frames` sama persis run asalnya
  (chunk efektif dihitung ulang cara yang sama, range frame
  identik): run retry hanya menjalankan satu job chunk itu,
  job merge dilewati, dan artifact chunk tunggalnya
  (`animatic-<indeks>` untuk animatic atau `render-<indeks>`
  untuk render kualitas) diverifikasi jumlah frame-nya persis
  range-nya lalu menggantikan chunk gagal — bukan dispatch
  ulang seluruh episode hanya karena satu chunk gagal.
  `only_chunk` kosong = semua chunk + merge seperti biasa;
  `only_chunk` di luar rentang atau di mode stills = run
  gagal di job `prepare`. Di tahap ini
  gabungnya wajib lengkap (`merge_mode=final`): subtitle dibakar,
  watermark ditempel, lalu VO/SFX/ambience di-mux; gabung animasi
  saja hanya untuk render full Tahap 5.
- **GitHub Actions (jalur komputasi berat resmi):** cakupannya
  tiga mode: (1) still gambar diam — still dunia Tahap 3
  (karakter + background satu batch) dan still pra-render
  Gate 5 Tahap 5, keduanya `mode=stills`; (2) animatic
  internal full-episode 640×360/30 fps, `mode=animatic` dan
  `merge_mode=animatic`; (3) render full kualitas per chunk
  (`mode=render`, `merge_mode=animation` untuk Tahap 5,
  `merge_mode=final` untuk Tahap 8). Tidak ada mode preview
  klip pendek. Ketiganya dijalankan paralel di
  repo render
  public `cerita-fiksi-render` memakai template skill
  `references/github-render.yml` + `references/github-render/`
  (termasuk `render-animatic-chunk.sh`) dan
  `references/validate-animation-contract.py`
  (perintah lengkap: `references/github-render.md`). Workflow
  `workflow_dispatch` saja, mode `stills`/`animatic`/`render` dan
  `merge_mode` `animatic`/`animation`/`final`, matrix chunk dinamis
  (dihitung job `prepare` dari `total_frames`/`chunk_frames`,
  sampai 256 chunk, `max-parallel: 20`; `only_chunk` untuk retry
  animatic/render satu chunk tanpa merge; chunk efektif dinaikkan
  otomatis hanya bila perlu supaya tidak melewati 256), tiap job
  setup Node (cache npm) + ffmpeg/Xvfb/llvmpipe, render
  concurrency 1, upload artifact; job merge menerima
  `CHUNK_FRAMES` chunk efektif yang sama dari `prepare` dan
  hanya jalan sesudah `verify-chunks.sh` membuktikan chunk
  lengkap, tiap chunk persis chunk efektif itu, dan total frame
  persis. `merge_mode=animatic` menghasilkan video QC internal silent
  640×360; `merge_mode=animation` hanya concat animasi Tahap 5;
  `merge_mode=final` wajib concat + subtitle + watermark + mux
  VO/SFX/ambience Tahap 8.
  Prasyarat repo tahap ini eksplisit: `.gitignore` di root repo
  render disalin dari template skill
  `references/github-render/gitignore.template`, dan
  `scripts/decode-assets.sh` di repo render (disalin dari
  template skill `references/github-render/scripts/`) wajib ada
  dan dijalankan workflow di runner sebelum render/merge untuk
  men-decode aset `.b64` episode (Kenney serta VO/SFX/ambience/
  logo gabung final); `.gitignore` atau script decode itu
  hilang = repo belum siap dispatch, bukan alasan decode/rakit
  manual lokal. Agent men-trigger/pantau/download via helper
  sisi agent `references/github-render/scripts/github-render.sh`
  (path relatif folder skill ini, bukan `scripts/` repo render)
  atau GitHub API, hasil tetap QC lokal sebelum ke user. Setup sekali + PAT scope `repo`+`workflow` lewat secure
  entry, token/secret tidak pernah masuk chat/file/repo, branch
  main saja, jangan sentuh repo lain. Perbaikan visual Gate 5/Animatic mengikuti subbagian K dan maksimal
  2 batch per baseline; setiap batch mendispatch ulang animatic full lalu
  wajib regression-check seluruh aksi. Tidak ada dispatch perbaikan visual
  tanpa batas. Jika batch kedua masih gagal, berhenti di BLOCKED dan
  laporkan bukti/log; progres render dilaporkan apa adanya. Render selalu di GitHub, tidak ada jalur render
  lokal. GitHub down/gagal = tunggu sampai pulih lalu jalankan
  lagi di GitHub; dilarang pindah render lokal, gate tidak
  dilonggarkan.
- **Satu nama dan lokasi file final: `final-v<N>.mp4` di
  folder episode** (`films/cerita-fiksi-stikilat/<episode>/`),
  bukan `anim-v<N>.mp4` (itu file animasi Tahap 5 saja) dan
  bukan di `out/<episode>/` proyek CAS. Job merge di runner
  menghasilkan nama transport `out/<episode>-final.mp4` di
  dalam artifact merged; nama transport itu bukan identitas
  versi. **Rename wajib sesudah download:** sebelum QC Gate 8,
  file hasil download artifact itu di-rename/dipindah menjadi
  `films/cerita-fiksi-stikilat/<episode>/final-v<N>.mp4`,
  dengan `<N>` nomor versi baru tiap render/edit ulang
  (render ulang sesudah gagal QC atau ditolak user =
  `final-v<N+1>.mp4`), tidak pernah menimpa versi yang sudah
  ada/dikirim/dinilai user — bila nama tujuan sudah ada, naikkan
  `<N>`, jangan overwrite. Checksum catatan kunci (Prinsip 9)
  dihitung atas file sesudah rename itu, dan QC Gate 8,
  pengiriman persetujuan, serta daftar serah terima Tahap 9d
  hanya menyebut `final-v<N>.mp4` itu; salinan bernama
  `<episode>-final.mp4` tidak disimpan sebagai file final
  kedua di folder episode maupun proyek CAS.
- Catat durasi, ukuran, dan loudness hasil render.

### 8b. QC gate akhir (wajib sebelum kirim)

Loop fail-hard: cek → perbaiki → render ulang versi baru → cek
ulang seluruh file → ulangi sampai semua skor kategori mencapai
target, semua angka kamera (glide/creep/roll/punch/kick/XFADE)
masuk rentang CAS Tahap 5a, dan checklist bersih. Satu angka
kamera di luar rentang = kamera jelek = file DITAHAN, fix ke
owner cam, render ulang, angka diukur ulang seluruh file. Tidak ada jalur pengecualian untuk
mengirim hasil gagal, dengan catatan residual atau tanpa. Putaran
perbaikan dikerjakan diam-diam internal: skor gagal/fix list/
status gagal tidak dilaporkan ke user. Yang sampai ke user hanya
file render yang lolos semua target, beserta skor lolosnya,
dikirim satu kali di titik persetujuan final akhir tahap ini.
Mentok teknis sungguhan dilaporkan blocker-nya saja, tanpa skor
gagal dan tanpa file gagal. QC teknis bersih tidak menggantikan
skor visual.

#### Audit frame per 0,1 detik — file final full
Audit frame per 0,1 detik atas **seluruh file final full dari
awal sampai akhir** sambil memutar audio finalnya (VO + SFX +
ambience sebagaimana ter-mux) dan membaca subtitle terbakarnya.
Bukan hanya interaksi kunci, bukan strip sampel pilihan, dan
bukan mengandalkan lolos Gate 5/6/7 sebelumnya: audit yang sama
sudah wajib atas seluruh file animasi full Tahap 5, dan di tahap
ini diulang atas file final karena subtitle, watermark, dan
audio baru menyatu di file ini. Sepanjang audit verifikasi:
- Gerak/facing/kontak: facing muka/badan/kaki satu arah di
  semua frame — dicek visual pada tiap langkah audit
  0,1 detik ini **dan** diverifikasi untuk setiap frame di
  antaranya dari pose timeline/kunci view tiap karakter
  (sampel 0,1 detik saja tidak membuktikan facing semua
  frame), tidak
  ada rasa jalan mundur, kaki menapak tidak meluncur, stride
  bergantian, background hanya dituntut bergeser saat
  perjalanan (subjek/kendaraan bergerak atau kamera
  glide/follow mengikutinya), dan saat itu bergeser tiap
  0,1 detik dengan arah konsisten serta sinkron langkah/
  roda/penggeraknya; di adegan diam background yang diam
  bukan cacat, tidak dituntut bergeser tiap 0,1 detik, dan
  bukan span beku selama karakter/item di frame itu
  bergerak (span beku hanya frame utuh beku ≥4 frame),
  kontak tangan tepat sasaran sesuai
  aksi skrip, tidak ada lengan melar/sendi bengkok aneh/karakter
  melayang tanpa bayangan kontak, hold karakter yang disengaja sesuai naskah bukan cacat; aksi tertulis yang hilang atau aksi tanpa sumber `Vxxx` adalah temuan. Tidak ada span beku seluruh frame ≥4 frame (ambang beku tunggal).
- Mulut/reaksi sinkron suara/kata pemicunya dalam toleransi
  ≤2 frame (5e), >2 frame = temuan, DAN pemicu visual tiap
  reaksi sudah ditunjukkan selesai terbaca/terlihat sebelum
  frame reaksinya (dua jam pemicu terpisah, 5e; pemicu
  sesudah reaksi atau reaksi digeser demi visual = temuan),
  arah hadap/facing sesuai blocking di `visual-execution-map.md`, ekspresi
  sesuai kalimat/emosi narasi beat itu, zoom/punch item dimulai sebelum kata item
  dan tiba di framing item pada frame kata itemnya dalam toleransi ≤2 frame (5e/5f).
- Kamera per move masuk rentang CAS Tahap 5a di file final ini,
  termasuk tiap tahap glide/follow reframe besar di atas
  300,8 px_L (satu glide panjang di luar 18–40 frame =
  temuan); cut/XFADE hanya pindah lokasi, roll hanya beat
  penekanan.
- **SFX/ambience (cek ulang Gate 6 di file final):** tiap aksi
  yang memang berbunyi bunyinya pas di momennya dan berhenti
  bersama aksinya, tidak ada SFX tanpa sumber visual, tidak ada
  SFX untuk aksi senyap wajar (kedip/ekspresi/menoleh dan
  sejenisnya), ambience tiap
  adegan ada dan cocok tempat/waktu/cuaca serta berpindah
  bersama lokasinya, level ambience/SFX masuk batas terukur
  Tahap 6 di tiap adegan (ambience ≤ referensi VO −12 LU, SFX
  momentary ≤ referensi VO −3 LU selama bicara dan ≤ referensi
  VO +3 LU di luar bicara; tidak ada kata tertutup), sinkron
  SFX ≤2 frame terbukti tabel sinkron + level, tidak ada musik,
  loudness −15 ±1 LUFS dan true peak ≤ −1,3 dBTP di audio final.
- **Subtitle terbakar (cek ulang Gate 7 di file final):**
  subtitle tampil sinkron bunyi kata terucap di audio final
  (drift start/end ≤0,2 detik lawan audio final itu di frame
  final, bukan lawan file word alignment), overlap = 0,
  hilang saat jeda sejauh tidak merusak sinkron, bahasa sama
  dengan bahasa terpilih, gaya terbakar persis nilai terkunci
  Gate 7 (Noto Sans Bold ukuran glyph 36–40 px_L, putih,
  outline hitam 2,5–3,5 px_L, bawah-tengah margin 64/64/36
  px_L, maks 2 baris, lebar baris ≤1.152 px_L, tidak
  terpotong), terbaca jelas di semua background dan tidak
  menutup wajah/item kunci/tulisan wajib terbaca; watermark
  logo transparan yang disetujui tampil seluruh durasi di
  kanan atas, lebar 120 ±6 px_L tanpa stretch, opacity
  65 ±5%, margin kanan/atas 18 ±3 px_L, blend alpha tanpa
  kotak stiker dan tidak menutup wajah/item kunci. Cek ini
  atas gambar terbakarnya, bukan atas file ASS-nya: bukti
  wajib frame yang diekstrak dari file final itu sendiri pada
  ukuran 1280×720, disimpan di `qc-v<N>/` — minimal satu
  frame per lokasi dan per kondisi cahaya yang tampil dengan
  subtitle menyala, frame frasa terpanjang, dan frame sesaat
  sesudah frasa hilang saat jeda — diperiksa visual: teks
  terbakar persis frasa event ASS-nya (tidak hilang, ganda,
  mojibake/tofu, atau font terganti), ukuran glyph/outline/
  margin terukur dari piksel terbakar masuk toleransi Gate 7,
  dan subtitle benar-benar hilang di frame jeda. Nilai di
  file ASS, laporan QC Gate 7, atau still komposit contoh
  sebelum final tidak menggantikan bukti frame terbakar ini;
  bukti frame hilang atau satu frame bukti cacat = temuan.
Satu temuan saja di audit ini = Gate 8 gagal: file final
DITAHAN, diperbaiki, render ulang versi baru nama baru, lalu
audit 0,1 detik diulang atas seluruh file final baru dari awal,
looping sampai nol temuan.

#### Pelaporan QC berlapis (wajib)
Selain checklist di bawah, laporan QC file full wajib memisahkan hasil
lapisan A (struktural/teknis), B (semantik/naratif), C (perseptual visual),
dan D (audio) memakai template `references/qc-berlapis.md`. Cantumkan
tabel inspeksi aksi kritis (ID aksi, scene, timecode, harapan, yang
terlihat, bukti klip/frame berurutan, status) dan log cacat/perbaikan.
Verdict validator `250/250` atau cakupan struktural lain tidak boleh
ditulis sebagai lulus visual; aksi kritis tanpa inspeksi rekaman =
`UNVERIFIED`, bukan `PASS`. Bila seluruh video tidak ditinjau, tulis
batasnya. Penggabungan status akhir memakai kosakata
`PASS`/`FAIL`/`BLOCKED`/`UNVERIFIED` yang sama dengan Protokol Muse A–E.

#### Checklist gate tertulis

**Tiap kotak checklist wajib bukti terukur tersendiri, disimpan
di `qc-v<N>/` episode itu.** Kotak hanya boleh tercentang dari
tabel/laporan buktinya sendiri — baris per item/beat/karakter/
segmen yang dicek, frame atau timecode di file final, nilai
terukur lawan ambang/targetnya, dan verdict per baris — bukan
dari ingatan, kesan, klaim "sudah dicek", atau centang tanpa
rujukan bukti. Tabel bukti hilang, baris yang wajib ada hilang,
atau satu baris tanpa nilai/verdict = kotak itu belum terbukti
= Gate 8 belum lolos. **Skor verifier hanya membuktikan look**
(kategori visual yang dinilainya); skor look yang lolos tidak
membuktikan dan tidak meloloskan kotak non-look — skrip/logika,
facing, ekspresi, aksi hanya dari skrip, VO/SFX/ambience, papan
nama, subtitle/watermark, dan teknis masing-masing wajib bukti
terukurnya sendiri di bawah, dan verifier fresh deep audit
mengecek tabel bukti itu lawan file final, bukan hanya memberi
skor look.

- [ ] Skrip: semua beat dan arahan interaksi tampil, urutan benar,
      terbukti tabel pemetaan beat di `qc-v<N>/` — tiap beat/arahan
      interaksi skrip terkunci satu baris (beat, rentang frame/
      timecode tampilnya di file final, verdict); beat/arahan
      hilang, tampil di luar urutan skrip, atau baris tabel hilang
      = temuan, kotak tidak tercentang.
- [ ] Logika: tidak ada properti bohong jadi fisik, properti konsisten
      dari muncul sampai posisi akhir/hilang, terbukti tabel
      properti di `qc-v<N>/` — tiap properti skrip satu baris
      (frame muncul, frame/state tiap interaksi, frame posisi
      akhir/hilang, verdict); properti berubah wujud/state tanpa
      sebab terlihat, hilang/berpindah tanpa aksi, atau baris
      hilang = temuan.
- [ ] Karakter sama persis CAS: bean-head h/w 0,94, dewasa
      3,5 HH kaki 1,4 HH, skala terkunci Tahap 2a lawan
      pintu/pagar Gate 3 (adult/stout scale 1 ±1,68/±1,66 m,
      kid scale 0,72 ±0,96 m; anak tidak setinggi pintu,
      dewasa tidak lebih pendek dari pagar pembatas),
      plum ink #241726 thick-thin ±3:1,
      stick limbs ±0,055 W, ink-dot hands, mata 0,26 W tanpa
      blush/catchlight, face library, billboard NOINK,
      cardShade + golden rim inner, contact blob; identitas
      muka/mata/mulut/warna kulit/baju/aksesoris beda orisinal
      antar-karakter, tidak ditiru, bawahan macam-macam sesuai
      cerita (celana/rok/kain/sarung); terbukti tabel cek
      view/ekspresi/pose, identitas berpasangan, dan skala
      Gate 3 di `qc-v<N>/` plus frame file final tiap karakter
      penting — angka di atas tanpa tabel/frame itu tidak
      mencentang kotak ini.
- [ ] Facing sinkron semua frame, terbukti audit 0,1 detik
      file final (cek visual tiap langkah 0,1 detik +
      verifikasi arah hadap/view/mirror tiap karakter untuk
      setiap frame dari pose timeline/kunci view-nya; sampel
      0,1 detik saja tidak cukup); view tidak pop di tengah
      glide, stride planted tidak meluncur, bob/lean sefase;
      laporan auditnya di `qc-v<N>/` per bin/segmen dialog
      (karakter, pembicara yang dituju, facing/view teramati,
      verdict) dengan jumlah frame facing salah = 0, pop view
      di tengah glide = 0, stride planted meluncur = 0
      kejadian, bob/lean di luar fase = 0 kejadian.
- [ ] Ekspresi sesuai kalimat; tidak ada muka marah ngobrol biasa;
      terbukti tabel ekspresi per kalimat/frasa VO di `qc-v<N>/`
      — tiap kalimat/frasa yang mengubah ekspresi satu baris
      (karakter, frame kata pemicu dari word alignment, nama
      ekspresi dari library tertutup 18 Tahap 2, frame swap
      teramati di file final, selisih frame lawan kata pemicu
      ≤2 frame, verdict); ekspresi di luar library = 0, swap
      selisih >2 frame = 0, muka marah di dialog biasa tanpa
      pemicu marah di skrip = 0 kejadian. Baris hilang untuk
      kalimat ber-ekspresi = belum terbukti.
- [ ] Aksi hanya dari skrip; tidak ada filler; terbukti tabel
      aksi atomik `Axxx` di `qc-v<N>/` — tiap aksi visual
      karakter/item di file final satu baris (frame mulai/
      kontak/selesai, pelaku, target, aksi, `Vxxx` sumber,
      state awal/akhir, verdict); aksi tanpa baris skrip = 0,
      aksi filler/pengisi tanpa fungsi skrip = 0, beat aksi
      skrip yang tidak tampil = 0. Aksi yang tidak ada baris
      tabelnya tidak boleh dianggap dari skrip.
- [ ] Art style sama persis CAS: dunia 3D painted, ink
      landscape 1,91→1,24 px_L (registry Prinsip 6), light day/golden
      exact dan interior/malam turunan Tahap 3a (gaya sama,
      cahaya disesuaikan sumbernya), two-tone, paint HD seam
      tint, fog= horizon, DOF
      per beat fokus mata, post ink→lens→bloom→NEUTRAL→grade
      MSAA4 grain OFF, Kenney recolour (Kenney/model eksternal
      cuma latar; set + item skrip code-drawn seluruhnya),
      sight-line culling,
      item yang dipakai tokoh objek 3D terpisah bisa diinteraksi dan
      grounded, urutan interaksinya terbukti sebelum animasi
      (rangkaian still ambil → pakai → parkir, item hanya-dibaca
      terbaca penuh, Gate 3), kelengkapan properti
      skrip diperiksa satu-satu lawan dunia — tiap item daftar
      properti `SCRIPT.md` ada di lokasi pemakaiannya dengan
      bukti frame dan tabel kelengkapannya di `qc-v<N>/`
      (Gate 3),
      efek gambar mengikuti tempat dan waktu dan wajib
      bersumber terlihat (efek outdoor/interior tanpa sumber
      terlihat di scene yang sama gagal; efek outdoor CAS
      tidak di interior; interior efek sendiri dari sumber
      cahaya/ruangannya yang terlihat; efek siang — kilau/
      sun disc/bloom matahari, haze terang siang — di shot
      malam gagal);
      tracking perjalanan kamera CAS sinkron roda/penggeraknya
      hanya saat perjalanan (background bergeser arah
      konsisten); adegan diam background diam bukan cacat.
- [ ] Camera movement sama persis CAS, terbukti dari tabel
      angka per move (frame mulai, durasi, jarak, %/frame,
      derajat) yang diukur dari kunci `CAMS`/`KICKS` dan
      dibuktikan di file final, bukan dari kesan/still: glide
      smootherstep 18–40 frame, peak speed 7,9–14,1 px_L/frame
      di 1280×720, satu glide maksimum 300,8 px_L (reframe
      total di atas itu dipecah glide bertahap tiap tahap
      masuk rentang atau kamera mengikuti subjek, Tahap 5a),
      hold creep 0,15–0,35 %/frame dengan total zoom
      kumulatif per segmen creep kontinu ≤20% (faktor
      akhir/awal ≤1,20 di tabel angka kamera; hold lebih
      lama dipecah glide/reframe/follow sebelum cap
      tercapai, Tahap 5a), punch 0,6 %/frame
      selama ±35 frame di kata pukulan (impact ≤2 frame, 5e) dan punch/glide zoom
      item yang dimulai sebelum kata item lalu tiba di framing
      item pada frame kata itemnya dalam toleransi ≤2 frame (frame kata/mulai/
      durasi/tiba di tabel angka kamera, Tahap 5f), roll 4–4,6°
      selama ≥18 frame di beat penekanan lalu kembali lewat
      level, kick ±1,7 px_L dan roll ±0,23° per unit meluruh habis
      7 frame di impact, XFADE 6–8 frame hanya pindah
      lokasi, cut hanya pindah lokasi (bukan lompatan/
      reframe besar/perjalanan di dalam lokasi), tidak ada
      roll konstan/permanen atau roll di luar beat
      penekanan, foreground ±1/3 shot tidak menutup wajah,
      gerakan mulut/reaksi sinkron dengan suara dalam
      toleransi ≤2 frame (5e), tidak ada hold statis
      ≥4 frame dan tidak ada hand-held float.
- [ ] VO jelas, mulut mengikuti, terbukti tabel VO di `qc-v<N>/`
      — transkrip ternormalisasi per segmen cocok teks terucap
      sebagai cek kelengkapan kata dan pengucapan terbukti di
      telinga, bukan dari transkrip saja (Gate 4), word
      alignment mencakup 100% kata terucap, dan
      per segmen dialog frame mulut mulai/berhenti selisih ≤2
      frame lawan bunyi kata di audio final (jumlah segmen
      meleset >2 frame = 0); kesan "jelas" tanpa tabel itu
      tidak mencentang kotak ini. SFX/ambience dicek ulang di
      file final full dalam audit 0,1 detik (bukan hanya lolos
      Gate 6): SFX sinkron tiap aksi yang memang berbunyi
      (aksi senyap wajar tanpa SFX), ambience
      cocok tempat tiap adegan dan berpindah bersama lokasinya,
      level ambience/SFX masuk batas terukur Tahap 6 (ambience
      ≤ referensi VO −12 LU, SFX momentary ≤ referensi VO −3 LU
      selama bicara dan ≤ referensi VO +3 LU di luar bicara;
      tidak ada kata tertutup), sinkron SFX ≤2 frame terbukti
      tabel sinkron + level,
      tanpa musik; sumber + lisensi semua aset ambience/SFX
      tercatat lengkap di folder episode (Gate 6 fail-hard lolos).
- [ ] Gerak setia pada naskah: 100% aksi `Axxx` dari seluruh baris
      `VISUAL` tampil sesuai urutan; tiap aksi punya source `Vxxx` dan
      frame mulai/kontak/selesai; tidak ada aksi tertulis yang hilang,
      tidak ada filler/aksi tanpa sumber; hold yang disengaja sesuai
      naskah tetap dipertahankan. Kepala menoleh ke pembicara hanya saat
      instruksi/reaksi itu memang tertulis, mulut bergerak saat dialog,
      reaksi sinkron dengan kata pemicunya dalam toleransi ≤2 frame (5e).
- [ ] Subtitle terbakar dicek ulang di file final full dalam
      audit 0,1 detik (bukan hanya lolos Gate 7): subtitle dalam
      bahasa terpilih (Indo/Inggris), sama
      dengan dialog/narasi yang diucapkan, dari word alignment
      audio VO (bukan bagi proporsional segmen), prioritas
      sinkron suara menang atas
      target frasa 5-8 kata, durasi tampil min 1,4 detik, dan
      hilang saat jeda bicara: QC subtitle dilaporkan — drift
      start/end lawan bunyi kata di audio final maks ≤0,2 detik
      (bukan lawan file alignment-nya sendiri; alignment hasil
      hitung ulang sesudah potong/sambung VO terakhir),
      overlap = 0, durasi min + median
      dan pengecualian prioritas tercatat;
      gaya subtitle terbakar persis nilai terkunci Gate 7
      (Noto Sans Bold 38/glyph 36–40 px_L, putih, outline
      hitam 3/2,5–3,5 px_L, bawah-tengah margin 64/64/36,
      maks 2 baris, lebar baris ≤1.152 px_L, terbaca dan
      tidak menutup wajah/item kunci), terbukti frame gambar
      terbakar yang diekstrak dari file final sendiri dan
      disimpan di `qc-v<N>/` (per lokasi/kondisi cahaya,
      frasa terpanjang, frame jeda sesudah frasa hilang;
      teks persis event `subtitles.ass`, tidak hilang/ganda/
      mojibake/tofu/font terganti) — file ASS/still contoh
      sebelum final bukan bukti terbakar; watermark logo
      transparan
      `~/workspace/films/cerita-fiksi-stikilat/assets/logo-cerita-fiksi-transparent.png`
      lebar 120 ±6 px_L tanpa stretch / opacity 65 ±5% /
      margin kanan-atas 18 ±3 px_L, blend kanan atas tanpa
      kotak stiker seluruh durasi; papan nama/tulisan wajib
      terbaca terbukti tabel papan nama di `qc-v<N>/` — tiap
      papan/tulisan yang skrip wajibkan terbaca satu baris
      (teks persisnya, frame rentang terbacanya di file final,
      still crop ukuran final 1280×720 yang membuktikan teks
      terbaca penuh, tertutup subtitle/watermark/foreground
      = 0 frame pada rentang itu, verdict); papan wajib tanpa
      baris/still bukti, teks tidak terbaca penuh, atau
      tertutup pada rentang bacanya = temuan. Bila episode
      tidak punya papan/tulisan wajib terbaca, tabel menyatakan
      itu eksplisit.
- [ ] Teknis: format/durasi final terbukti tabel ffprobe di
      `qc-v<N>/` — 1280×720, 30 fps, H.264 yuv420p, AAC
      stereo 48 kHz, faststart (`moov` sebelum `mdat`),
      durasi container = `total_frames`/30 detik ±1 frame,
      selisih durasi stream video–audio ≤1 frame, VO
      terkunci muat utuh (kata terakhir + decay selesai
      sebelum file berakhir, ekor tidak terpotong;
      `-shortest` tidak dipakai), loudness −15 ±1 LUFS dan
      true peak ≤ −1,3 dBTP; satu nilai di luar itu =
      temuan. Tiap chunk
      terverifikasi frame-nya, `shots.json` episode dibuat
      dari daftar shot/`CAMS` sebelum QA,
      `short_qa.py`
      bersih menurut definisi script pendukung (verdict
      `PASS` + exit 0, analisis landscape streaming,
      spesifikasi 1280×720 30 fps H.264 yuv420p + AAC stereo
      48 kHz faststart, 0 black, 0 white tak
      terencana, 0 span beku ≥4 frame termasuk span di akhir
      file, 0 pop tak terencana, daftar temuan lengkap tidak
      dipotong, loudness −15 ±1 LUFS dan true peak
      ≤ −1,3 dBTP; pop hanya di
      cut lokasi terencana di `shots.json`),
      deep audit verifier fresh sesudahnya lolos nilai lulus
      skor Bridge CAS, blackdetect 0 segmen hitam, tidak ada
      span beku ≥4 frame (ambang beku tunggal),
      loudness −15 ±1 LUFS dan true peak ≤ −1,3 dBTP.
#### QA final CAS (wajib, persis CAS)

- `shots.json` episode dibuat dulu dari daftar shot/`CAMS`
  (batas shot, xfade, flash/cut pindah lokasi terencana),
  lalu `short_qa.py` dijalankan dengan `shots.json` itu dan
  dinilai persis menurut definisi script pendukung di
  Kebutuhan teknis: setiap frame file final diperiksa
  streaming dengan frame analisis landscape untuk black,
  white tak terencana, span beku ≥4 frame (ambang beku
  tunggal, termasuk span yang berakhir di frame terakhir),
  dan pop tak terencana, plus spesifikasi, statistik per
  shot, loudness, dan keheningan audio. Laporan QA lengkap
  (verdict `PASS`/`FAIL`, seluruh temuan tanpa dipotong)
  disimpan di `qc-v<N>/` episode itu; yang meloloskan hanya
  verdict `PASS` dengan exit 0 — exit nonzero, verdict
  `FAIL`, `shots.json` hilang/tidak cocok, atau versi script
  yang belum memenuhi definisi landscape/streaming/exit-code
  itu = temuan Gate 8.
- Perbaiki apa pun yang ditemukan QA itu, lalu jalankan deep
  audit sesudahnya — audit oleh verifier agent terpisah yang
  fresh atas **semua scene kunci** (dilarang pilih-pilih still
  bagus), side-by-side lawan frame referensi untuk day/golden/
  senja dan lawan tabel turunan + geometri interior Tahap 3a
  untuk interior/malam,
  skor /10 semua area visual yang tampil mencapai nilai lulus
  skor akhir Bridge CAS (disamakan dengan contoh CAS, bukan
  batas bawah rentangnya) (colour day ≥7 bila tampil,
  golden ≥6 bila tampil, colour interior/malam ≥5 bila
  tampil — kategori cahaya yang tidak tampil tidak dituntut —
  lighting ≥6, ink ≥6,
  textures ≥6, composition ≥7, characters/depth setara
  contoh Bridge CAS asli secara side-by-side bukan angka
  mutlak — batas rig CAS bukan temuan, temuan nyata tetap
  gagal —
  komposisi final dicek ulang di file final ini lawan
  rubrik komposisi landscape Tahap 5a (tabel rubrik per
  scene kunci dalam px_L tersimpan di `qc-v<N>/`, bukan
  side-by-side lawan frame portrait CAS), termasuk
  sight-line kamera final dan foreground framing final
  tidak menutup wajah/item kunci) dan
  tabel angka kamera per move semua masuk rentang CAS Tahap
  5a (glide/creep/roll/punch/kick/XFADE; kamera tidak dinilai
  dari still),
  numbered fix list ber-frame-number, dengan skor, fix list,
  dan verdict tiap putaran wajib disimpan di `qc-v<N>/`,
  dipetakan ke owner file
  dan agent owner itu di-resume lewat look-match loop
  (`tsc --noEmit` → still/verify ulang). Temuan deep audit yang
  mengubah gambar berarti render ulang versi baru dan QA final
  ini diulang seluruh file.
- Save after every step. Deep audit verifier fresh di atas
  adalah check independen terakhir Gate 8: skor, fix list,
  dan verdict-nya disimpan di `qc-v<N>/` sebagai bukti akhir.
  Tidak ada verifier tambahan yang memverifikasi verifier atau
  check terakhir itu sendiri (tidak ada regres tanpa ujung).

**Gate 8:** audit frame per 0,1 detik atas seluruh file final
full, mencakup facing semua frame (cek visual tiap langkah
0,1 detik + verifikasi antarframe dari pose timeline/kunci
view; background diam di adegan diam bukan cacat)
(termasuk cek ulang SFX/ambience Gate 6 dan subtitle
terbakar + watermark Gate 7 sebagaimana tampil/terdengar di file final)
nol temuan, semua kotak checklist gate tertulis tercentang
dari bukti terukur tersendirinya di `qc-v<N>/` (tabel per
kotak: skrip/logika, karakter, facing, ekspresi, aksi hanya
dari skrip, art style, kamera, VO/SFX/ambience, gerak,
subtitle/watermark/papan nama, teknis — baris, frame/timecode,
nilai lawan ambang, verdict per baris), bukan dari ingatan/
kesan/klaim, dan bukan dari skor verifier: skor verifier hanya
membuktikan look dan tidak meloloskan kotak non-look mana pun,
`short_qa.py` bersih (verdict `PASS`,
exit 0, `shots.json` episode sah, laporan temuan lengkap),
format/durasi final persis terkunci (1280×720, 30 fps,
H.264 yuv420p, AAC stereo 48 kHz, faststart, durasi =
`total_frames`/30 detik ±1 frame, VO utuh tidak terpotong
ekornya, loudness −15 ±1 LUFS, true peak ≤ −1,3 dBTP;
tabel ffprobe di `qc-v<N>/`),
dan deep audit
verifier fresh lolos nilai lulus skor Bridge CAS di semua
kategori yang tampil (kategori cahaya yang tidak tampil tidak
dituntut) dan semua angka kamera masuk rentang CAS.
Gagal satu kategori saja, atau satu angka kamera di luar
rentang, = hasil DITAHAN, perbaiki fix list,
render ulang versi baru, verifikasi verifier fresh, dan ulangi QC
seluruh file sampai lolos, diam-diam internal tanpa melaporkan
skor gagal/fix list ke user; checklist sebelum kirim (tabel skor
vs target + tabel angka kamera vs rentang CAS + verdict fresh
+ semua kategori yang tampil lolos + tabel bukti terukur tiap
kotak checklist gate tertulis di atas, termasuk ekspresi,
aksi hanya dari skrip, VO/SFX/ambience, dan papan nama) wajib
terpenuhi
sebelum file dikirim satu kali untuk persetujuan user di
titik persetujuan final akhir tahap ini, dan yang menyertai
file ke user hanya skor lolosnya. **Belum disetujui user =
tidak lanjut Tahap 9.** Ditolak user = file final versi baru
+ Gate 8 ulang seluruh file + persetujuan ulang atas versi
baru itu; persetujuan versi lama tidak pindah ke versi baru.
Persetujuan user mengunci file final versi persis itu beserta
skor lolosnya dan daftar versi input terkunci yang
digabungnya (Prinsip 9); Tahap 9 hanya boleh bekerja dari
file final yang sudah disetujui dan terkunci itu, dan skor
lolosnya wajib masuk daftar serah terima Tahap 9d tanpa file
final dikirim ulang di sana. Mengganti input atau file final sesudah lolos
berarti file final versi baru + Gate 8 ulang, dan
menggugurkan judul/thumbnail/caption yang dibuat dari versi
sebelumnya.

---

## Tahap 9 — Judul, thumbnail, caption dan serah terima

### 9a. Judul — tahap diskusi dengan user

- Judul ditentukan di tahap akhir ini, sesudah file final
  disetujui user di titik persetujuan final akhir Tahap 8,
  bukan di awal/naskah dan bukan pola situasi|pepatah.
- Judul adalah **tahap diskusi dengan user**: asisten mengajukan
  calon judul, user yang memilih/mengoreksi/menentukan judul
  finalnya. Judul tidak ditentukan asisten sendiri.
- Thumbnail dan caption **tidak dibuat/dikirim sebelum judul
  final disepakati user** di diskusi ini.
- Judul final yang disepakati terkunci teks persisnya
  (Prinsip 9) dan disimpan di `JUDUL.md` folder episode; mengubah judul sesudah disepakati berarti
  diskusi dan kesepakatan ulang, dan menggugurkan thumbnail
  serta caption yang memakai judul sebelumnya.
- **Jalan pulang judul bocor:** bila Gate 9 thumbnail menemukan
  kebocoran akhir yang sumbernya teks judul final itu sendiri,
  judul kembali ke diskusi tahap ini — asisten menunjukkan
  bagian judul yang membocorkan apa, lalu user yang
  memilih/mengoreksi/menentukan judul final penggantinya.
  Selama judul pengganti belum disepakati, thumbnail ditahan
  dan caption tidak dibuat; judul final lama tidak dipakai di
  thumbnail/serah terima. Judul pengganti yang disepakati
  terkunci teks persisnya menggantikan kunci lama, thumbnail
  dibuat ulang dari judul itu dan Gate 9 thumbnail diulang
  dari awal.

### 9b. Thumbnail — sesudah judul final, sebelum caption

- Thumbnail dibuat sesudah judul final disepakati dan sebelum
  caption, dengan teks judul final di atas still scene kunci.
- **Still thumbnail adalah still bersih:** frame scene kunci yang
  sama komposisinya dengan frame yang muncul di video, diambil
  dari file animasi terkunci Tahap 5 (sebelum subtitle/watermark
  dibakar) atau dirender ulang frame yang sama lewat jalur still
  GitHub — **bukan** frame yang diekstrak dari file final Tahap 8,
  karena frame final membawa subtitle terbakar dan watermark.
  Nomor frame sumbernya dicatat; still yang memuat subtitle
  terbakar, watermark, atau teks lain dari video dilarang dipakai.
- **Spesifikasi file thumbnail terkunci:** tepat 1280×720,
  PNG atau JPG sRGB, ukuran file ≤2 MB, disimpan sebagai
  `thumbnail-v<N>.png` (atau `.jpg`) di folder episode; nama
  versi baru tiap edit ulang. Rasio selain 16:9, still
  di-stretch, atau file di atas 2 MB = belum lolos.
- **Spesifikasi teks judul terkunci:** teks judul final persis
  hasil diskusi 9a (kata tambahan di luar judul hanya bila tidak
  membocorkan akhir), font Noto Sans Bold (font yang diinstall
  workflow render), ukuran glyph 72–120 px_L dipilih sebesar
  mungkin yang muat, maksimal 3 baris, lebar blok teks
  ≤1.152 px_L dengan margin aman ≥64 px_L kiri/kanan dan
  ≥36 px_L atas/bawah, tidak terpotong tepi frame. Teks putih
  dengan outline hitam ≥6 px_L dan/atau panel scrim gelap di
  belakang blok teks; kontras teks lawan latar/scrim tepat di
  belakangnya ≥4,5:1 terukur. Teks tidak menutupi wajah tokoh
  atau scene kunci, dan wajah/teks tidak ditaruh di pojok kanan
  bawah tempat badge durasi platform menimpa thumbnail.
- **Uji ukuran platform wajib:** thumbnail final di-downscale
  ke 320×180 dan diperiksa pada ukuran itu — seluruh kata judul
  terbaca sekali lihat, wajah tokoh utama terbaca, tidak ada
  teks yang menyatu dengan latar. Bukti uji (file 320×180),
  nomor frame still bersih sumbernya, tabel spesifikasi file
  (dimensi, format, ukuran byte), dan angka kontrasnya disimpan
  di `qc-v<N>/`; bukti hilang = belum terbukti = belum lolos.
- Thumbnail dikirim ke user untuk **persetujuan user**; caption
  tidak dibuat/dikirim sebelum thumbnail disetujui user. Ditolak =
  perbaiki (still/komposisi/kata tambahan di luar judul final)
  dan kirim ulang versi baru — teks judul finalnya sendiri tidak
  diganti sepihak; judul yang bermasalah balik ke diskusi 9a.
  Persetujuan user mengunci file thumbnail persis itu
  (Prinsip 9); mengubah still/kata tambahan/komposisinya
  sesudah disetujui berarti versi baru + Gate 9 thumbnail +
  persetujuan ulang, dan menggugurkan caption yang dibuat
  sesudahnya.

**Gate 9 thumbnail — spesifikasi + tidak membocorkan akhir
(fail-hard):**

- Sebelum dikirim, thumbnail dicek lawan spesifikasi 9b:
  still bersih tanpa subtitle terbakar/watermark dari frame
  sumber tercatat, file tepat 1280×720 PNG/JPG sRGB ≤2 MB,
  teks judul final persis dengan font/ukuran/baris/margin/
  kontras ≥4,5:1 masuk spesifikasi, dan uji downscale 320×180
  lolos terbaca. Satu nilai di luar spesifikasi, still dari
  frame final bersubtitle, atau bukti uji hilang = gate gagal,
  thumbnail ditahan dan diperbaiki sampai nol temuan.
- Thumbnail (still + teks judul) juga dicek terhadap
  akhir cerita: dilarang membocorkan inti/jawaban cerita, reveal,
  rahasia tokoh, penyelesaian krisis, atau payoff/akhirnya —
  termasuk lewat pilihan still scene akhir/reveal.
- Satu kebocoran saja = gate gagal dan thumbnail yang
  membocorkan akhir dilarang dikirim ke user. Perbaikannya
  mengikuti sumber kebocorannya:
  - Kebocoran dari still/komposisi/kata tambahan di luar judul
    final: thumbnail ditahan, diganti still/komposisi/kata
    tambahannya, dicek ulang dari awal sampai nol kebocoran.
  - Kebocoran dari teks judul final hasil diskusi user sendiri:
    gate/asisten **dilarang mengganti, memotong, atau
    memparafrase judul final itu sendiri** — judul final adalah
    keputusan user di diskusi 9a, bukan teks yang boleh diedit
    gate. Thumbnail ditahan dan judulnya balik ke diskusi judul
    9a (jalan pulang judul bocor): asisten menunjukkan
    kebocorannya, user menentukan judul final pengganti,
    thumbnail dibuat ulang dari judul pengganti yang disepakati,
    lalu gate ini diulang dari awal sampai nol kebocoran.
    Caption tidak dibuat sebelum judul pengganti disepakati dan
    thumbnail barunya lolos gate ini + disetujui user.

### 9c. Caption — sesudah thumbnail disetujui

- Caption dibuat sesudah thumbnail disetujui user: menggoda,
  rangkuman premis + pertanyaan komen untuk engagement.
- Kredit masuk caption hanya bila episode itu memakai aset berlisensi
  kredit (musik sudah dihapus dari pipeline, jadi tidak ada kredit
  musik), diambil dari catatan sumber + lisensi ambience/SFX di
  `qc-v<N>/` episode itu (Tahap 6): aset yang catatannya mewajibkan
  kredit wajib dikreditkan di caption dengan **teks kredit persis**
  dari catatannya, aset tanpa kewajiban kredit tidak dikreditkan.
  Kredit platform lain tidak dicampur. Kredit tidak ditulis dari
  ingatan/asumsi lisensi — hanya dari catatan Tahap 6 itu.

**Gate 9 — caption tidak membocorkan akhir + kredit terverifikasi
(fail-hard):**

- **Dicek verifier fresh, bukan penulis caption sendiri.** Sebelum
  dikirim, caption dicek terhadap akhir cerita oleh verifier fresh
  yang bukan penulis/reviser caption itu, membaca teks caption
  apa adanya lawan skrip terkunci (inti/jawaban cerita, reveal,
  rahasia tokoh, penyelesaian krisis, payoff/akhirnya): caption
  dilarang membocorkan satu pun darinya. Cek sendiri penulis
  caption tidak meloloskan gate ini.
- **Bukti verdict wajib disimpan di `qc-v<N>/`:** tabel per
  kalimat/baris caption — teks barisnya, unsur akhir yang
  dicek lawan baris itu, verdict per baris (bocor/tidak) —
  plus verdict akhir verifier fresh atas teks caption persis
  yang dicek. Tabel/verdict hilang, baris caption tanpa baris
  tabel, atau verdict atas teks caption versi lain = belum
  terbukti = Gate 9 belum lolos.
- **Kredit direkonsiliasi dua arah lawan catatan Tahap 6**,
  dibuktikan tabel di `qc-v<N>/` yang sama: tiap aset
  ambience/SFX yang dipakai — sumber, lisensi, wajib kredit
  atau tidak, teks kredit persis dari catatannya, dan baris
  kredit di caption yang memuatnya. Lolos hanya bila: aset
  wajib kredit semuanya tampil di caption dengan teks persis
  catatannya; tidak ada baris kredit di caption tanpa aset
  wajib kredit di catatan; aset tanpa kewajiban kredit tidak
  dikreditkan. Catatan Tahap 6 hilang/tidak lengkap (termasuk
  wajib kredit tanpa teks persisnya), aset dipakai tanpa baris
  tabel, atau teks kredit caption beda dari catatannya = kredit
  belum terverifikasi = Gate 9 gagal — catatannya dilengkapi
  dari sumber/lisensinya dulu (bukan kredit dikarang), lalu
  rekonsiliasi diulang.
- Satu kebocoran atau satu selisih kredit saja = Gate 9 gagal:
  caption ditahan, ditulis ulang/diperbaiki, dicek ulang dari
  awal oleh verifier fresh sampai nol kebocoran dan rekonsiliasi
  kredit bersih. Caption yang membocorkan akhir atau kreditnya
  belum terverifikasi dilarang dikirim ke user.
- Gate ini hanya untuk caption; judul ditentukan lewat diskusi
  9a, bukan gate.
- Caption yang lolos gate ini terkunci teks persisnya
  (Prinsip 9) dan disimpan di `CAPTION.md` folder episode; mengubah teksnya sesudah lolos berarti Gate 9
  caption diulang atas teks baru itu.

### 9d. Serah terima

- **Serah terima hanya sekali, sebagai daftar penutup di tahap
  ini — bukan pengiriman ulang.** File final sudah dikirim
  satu kali di titik persetujuan final akhir Tahap 8 dan
  thumbnail sudah dikirim untuk persetujuannya di 9b; keduanya
  tidak dikirim/dilampirkan ulang di sini, dan still scene
  kunci tidak diserahkan lagi. Daftar serah terima wajib
  memuat, persis versi terkunci yang tercatat (Prinsip 9):
  nama versi file final `final-v<N>.mp4` yang disetujui user
  di akhir Tahap 8,
  **skor lolos file final itu per kategori yang tampil**
  (skor yang menyertai pengiriman persetujuan Tahap 8, dicatat
  ulang di daftar ini — daftar tanpa skor lolos = serah
  terima belum lengkap), judul final hasil diskusi 9a, nama
  versi thumbnail yang disetujui user di 9b, dan caption yang
  lolos Gate 9 caption siap salin sebagai bubble plain text
  tersendiri. Yang masuk daftar hanya versi terkunci yang
  tercatat — file/teks terbaru yang belum lolos gate atau
  belum disetujui user tidak boleh menggantikan versi
  terkunci di serah terima, dan tidak ada titik persetujuan
  file final kedua di tahap ini.
- **User upload sendiri** ke page Cerita Fiksi. Asisten tidak upload,
  tidak posting, tidak komen/DM otomatis.

---

## Struktur folder per episode

Satu peta folder untuk semua output nyata pipeline — output
yang tidak punya tempat di peta ini berarti strukturnya belum
lengkap, bukan outputnya disimpan bebas. Path `films/cerita-fiksi-stikilat/`
di bawah adalah root default mesin lama; di workspace lain root episode
mengikuti proyek yang ada (mis. `<folder-episode>/`, dengan `script/`,
`episode/`, `remotion-project/`), dan nama `<episode>` selalu nama episode
itu sendiri, bukan nama episode contoh. **Bukti QC/gate hanya
satu lokasi: `qc-v<N>/` di folder episode** (still bukti,
laporan gerak/QC, skor, fix list, verdict, tabel bukti,
`shots.json`, laporan `short_qa.py`, catatan kunci Prinsip 9,
catatan sumber/lisensi). Tidak ada folder QC kedua: bukan
"folder qc" tanpa versi, bukan `qa/` di proyek Remotion, bukan
tabel bukti yang disimpan bareng file produksi — file produksi
(audio, resep, peta normalisasi, stem, subtitle) tinggal di
tempat produksinya di bawah, bukti gate-nya di `qc-v<N>/`.
**Cast satu sumber:** parameter Outfit/identitas karakter hanya
di kode episode Remotion `src/videos/<episode>/`
(`toon.ts`/`cast.ts`/`cardshade.ts`); tidak ada folder `cast/`
atau salinan parameter karakter di folder episode.

```
films/cerita-fiksi-stikilat/
  assets/
    logo-cerita-fiksi-transparent.png
                               <- logo transparan yang disetujui user
                                  (sumber bersama semua episode)
  <episode>/
    SCRIPT.md                  <- skrip lengkap teknis Tahap 1 (premis +
                                  VISUAL + narasi/dialog + daftar
                                  properti + cek diri), satu versi
                                  berpasangan dengan SCRIPT-BERSIH.md
    SCRIPT-BERSIH.md           <- naskah bersih renggang Tahap 1
                                  (narasi+dialog, label nama sederhana)
    vo/
      VOICES.md                <- resep suara per peran + generik extra
      <kelompok/segmen>.mp3    <- audio kelompok pembicara + potongan
                                  segmen + sambungan + VO rakitan final
      timing.json              <- timing per segmen/transisi VO rakitan
      word-alignment.json      <- word alignment dari VO rakitan final
      peta-normalisasi.md      <- peta ejaan asli -> ejaan bunyi terkunci
                                  (input QC kelengkapan kata; pengucapan
                                  dinilai di telinga, bukan transkrip saja)
    audio/
      sfx.ogg                  <- stem SFX full episode Tahap 6
      ambience.ogg             <- stem ambience full episode Tahap 6
                                  (dikemas ambience.ogg.b64 ke repo)
      mix-v<N>.ogg             <- mix dengar Gate 6 versi terkunci
                                  (VO + SFX + ambience lawan animasi/
                                  VO terkunci; nama baru tiap versi)
    subtitles.ass              <- file ASS subtitle Tahap 7 (satu Dialogue
                                  per frasa, gaya terkunci; salinan repo
                                  episodes/<episode>/subtitles.ass
                                  identik checksum)
    assets/
      logo.png                 <- salinan logo yang dipakai episode ini,
                                  identik checksum dengan logo disetujui
                                  di assets/ bersama (dikemas
                                  logo.png.b64 ke repo render)
    anim-v<N>.mp4              <- animasi full Tahap 5, nama baru tiap
                                  edit ulang
    final-v<N>.mp4             <- file final Tahap 8 hasil merge final,
                                  nama versi baru tiap edit ulang
    JUDUL.md                   <- teks judul final persis hasil diskusi
                                  Tahap 9a (terkunci; pengganti judul
                                  bocor menggantikan isinya sesudah
                                  disepakati user)
    thumbnail-v<N>.png/.jpg    <- thumbnail Tahap 9b 1280x720, nama baru
                                  tiap edit ulang
    CAPTION.md                 <- teks caption persis yang lolos Gate 9
                                  Tahap 9c, siap salin
    qc-v<N>/                   <- SATU-SATUNYA lokasi bukti QC/gate:
                                  catatan kunci artefak (Prinsip 9),
                                  daftar scene kunci + still dunia
                                  Gate 3 + still pra-render Gate 5 +
                                  still bukti interaksi/skala/identitas/
                                  wajah + still komposit subtitle/
                                  watermark + frame subtitle terbakar
                                  dari file final + bukti uji thumbnail
                                  320x180, laporan gerak/diam (termasuk
                                  rentang penutup (sambungan penonton/CTA bila ada) + extra), laporan QC
                                  VO/subtitle, tabel preflight +
                                  catatan request + tabel konsistensi
                                  suara, tabel sinkron+level SFX/
                                  ambience + catatan sumber/lisensi/
                                  teks kredit, skor verifier + fix list
                                  + verdict tiap putaran semua gate,
                                  tabel bukti checklist Gate 8,
                                  shots.json + laporan short_qa.py
                                  lengkap, tabel ffprobe final, tabel
                                  verdict caption + rekonsiliasi kredit
  (proyek Remotion CAS: ~/workspace/films/cas/)
    src/videos/<episode>/      <- SATU-SATUNYA sumber cast + world +
                                  shot episode: salinan templates/bridge
                                  (toon/cast/cardshade/lights/shade/
                                  paint/build/world/ink/lensblur/grade/
                                  story + komposisi episode), parameter
                                  Outfit/identitas karakter hanya di
                                  sini, isi shot/cast/world ditulis
                                  ulang dari skrip fiksi
    public/bridge/kenney/      <- 26 GLB Kenney CC0 + Textures/colormap.png
    scripts/                   <- short_qa.py (QA teknis frame final,
                                  definisi di Kebutuhan teknis; laporan
                                  dan shots.json-nya di qc-v<N>/ episode,
                                  bukan folder qa/ di proyek ini)
    out/<episode>/             <- scratch render lokal sementara saja
                                  (chunk/artifact unduhan sebelum
                                  dipindah ke folder episode); bukan
                                  lokasi QC dan bukan rumah file
                                  animasi/final/still terkunci
```
