# GitHub Actions render — perintah portabel skill fiksi

Dokumen ini supaya AI agent mana pun yang menjalankan skill fiksi bisa
memindahkan komputasi berat ke GitHub Actions tanpa mengulang masalah
yang sama: render lokal berjam-jam, izin GitHub App yang tidak bisa
membuat repo, dan token yang bocor ke chat/repo.

## Prinsip

- **Komputasi berat jalan di GitHub Actions, paralel:** ada tiga mode resmi.
  (1) Still gambar diam — still dunia Tahap 3 dan still pra-render Gate 5,
  `mode=stills`; (2) **animatic internal satu episode penuh** sebelum render
  kualitas akhir, `mode=animatic` + `merge_mode=animatic`, 640×360/30 fps,
  semua frame, silent; (3) render kualitas penuh `mode=render`, dengan
  `merge_mode=animation` untuk animasi Tahap 5 atau `merge_mode=final` untuk
  file final Tahap 8. Animatic bukan preview klip pendek dan tidak dikirim
  kepada user. Tidak ada mode preview klip pendek.
- **Animatic adalah gate runtime, bukan render alternatif:** komposisi,
  karakter, properti, urutan scene, gerakan, kamera, timing, dan jumlah frame
  harus sama dengan kualitas akhir. Yang diturunkan hanya skala output ke
  0,5 dan kualitas kompresi CRF 28. Full render dilarang sebelum verifier
  fresh menyatakan animatic seluruh episode sesuai `SCRIPT.md`.
- **Cara gabung dipisah tiga:** animatic wajib `merge_mode=animatic`
  (concat animatic full, silent 640×360); render animasi Tahap 5 wajib
  `merge_mode=animation` (concat chunk animasi saja, tanpa subtitle/
  watermark/VO/SFX/ambience); file final Tahap 8 wajib `merge_mode=final`
  (concat + subtitle + watermark + mux VO/SFX/ambience). Jangan tertukar.
- **Mikir, menilai, dan VO tetap lokal di agent:** naskah, kode animasi,
  verifier/QC visual, generate VO, subtitle word alignment, caption.
  GitHub tidak mempercepat itu dan tidak boleh memegang API key-nya.
- **Template repo render: hanya `workflow_dispatch`** (manual/API), tidak
  pernah dari push. Loop perbaikan QC jalan terus, termasuk render ulang
  animatic full setiap putaran, tanpa menunggu perintah user tiap putaran;
  gate laporan progres asli render di SKILL.md (chunk selesai/total, tahap
  berjalan, tanpa estimasi durasi) tetap berlaku selama render berjalan.
- **Repo episode (varian Fiksi): `workflow_dispatch` + push-request
  eksplisit.** Perbedaan nyata ini tidak disembunyikan: lihat bagian
  "Varian repo episode: push-request" di bawah. Push kode biasa tetap tidak
  pernah memicu render.

## Varian repo episode: push-request

Repo episode (mis. `nikmatpertama-sys/Fiksi`, workflow
`.github/workflows/render.yml`) menyalin template ini lalu menambah satu
pintu masuk agar agen tanpa token GitHub bisa meminta render. Bedanya dengan
template repo render:

- **`workflow_dispatch`** tetap cara manual/API dengan input yang sama
  seperti template, ditambah `release_tag` (prefix tag release hasil merge).
- **Push-request** hanya terpicu oleh `push` ke branch **`main` atau
  `validation/**`** yang mengubah **satu file**:
  `dontol-episode-export-243/render-request.json`. Push ke file lain atau
  branch lain tidak memicu render; tidak ada render otomatis per push kode.
- **Field request yang dibaca** (saat event push): `mode`, `merge_mode`,
  `episode`, `composition`, `total_frames`, `chunk_frames`, `still_frames`,
  `only_chunk`, `release_tag`. Aturan validasinya sama dengan input
  `workflow_dispatch` (mis. `mode=animatic` wajib `merge_mode=animatic`;
  `mode=render` wajib `merge_mode=animation` atau `final`).
- **Efek samping publikasi:** job merge varian ini membuat GitHub Release
  dengan tag `<release_tag>-run<run_number>` dan mengunggah hasil gabungan
  sebagai asset. Bila repo publik, asset itu **dapat diakses publik** tanpa
  login dan tetap ada sesudah run. Ini disengaja untuk serah terima hasil ke
  user, tetapi harus disebutkan sebelum memicu release baru.
- **Repo render khusus tetap memakai template manual-only**; jangan menyalin
  trigger push-request ke repo render khusus.

## Setup sekali (agent baru / mesin baru)

1. **Repo render khusus, public.** Buat repo baru bernama
   `cerita-fiksi-render` (atau nama setara) di akun user, **public**:
   runner public 4 vCPU dan menit Actions tak terbatas, jadi paling
   cepat dan gratis. Repo private hanya 2 vCPU dan kuota ±2.000
   menit/bulan; pakai private hanya kalau user menolak aset episode
   terlihat public, dan sampaikan konsekuensi kecepatannya. Repo ini
   khusus render — **jangan sentuh repo lain milik user**, branch
   **main saja**.
2. **Token:** GitHub App/connector bawaan agent umumnya tidak punya
   izin membuat repo baru (403 `Resource not accessible by
   integration`) — itu normal, jangan diulang-ulang. Jalurnya:
   user membuat **Personal Access Token classic** di GitHub
   (Settings → Developer settings → Personal access tokens → Tokens
   classic) dengan scope **`repo` + `workflow`** saja, lalu
   memasukkannya lewat **secure entry** agent (kartu/link aman
   penyimpanan kredensial agent itu). **Token tidak pernah dikirim di
   chat, tidak pernah ditulis ke file, dan tidak pernah masuk repo.**
   Agent memakai token hanya sebagai header `Authorization: Bearer`
   ke `api.github.com` / `gh` CLI.
3. **Isi repo wajib lengkap** (semua file yang dipakai render):
   - `src/` proyek Remotion episode + `src/index.ts`, `src/Root.tsx`,
     `src/videos/<episode>/` template episode
   - `package.json` + `package-lock.json`, `remotion.config.ts`,
     `tsconfig.json`
   - **Prop dan warna (opsional, hanya bila episode memakai prop
     latar Kenney):** 26 GLB Kenney CC0 + `Textures/colormap.png`
     (dirujuk 11 file Fantasy Town), dimuat render dari
     `public/bridge/kenney/`; dikemas sebagai
     `episodes/<episode>/assets/kenney.tar.gz.b64` dan di-decode
     `scripts/decode-assets.sh` ke `public/bridge/kenney/` di runner
     sebelum render. Prop tambahan di luar daftar itu bila episode
     memakainya ikut dikemas dengan cara yang sama. Bila episode tidak
     memakai prop latar Kenney, paket ini tidak wajib; tanpa prop +
     colormap itu render berjalan tanpa prop/warnanya.
   - `.github/workflows/render.yml` — salin dari template skill
     `references/github-render.yml`
   - `scripts/` — salin dari template skill
     `references/github-render/scripts/` (`render-chunk.sh`,
     `render-animatic-chunk.sh`, `render-still.sh`, `decode-assets.sh`,
     `verify-chunks.sh`, `merge-final.sh`; `github-render.sh` untuk
     sisi agent, boleh ikut atau tetap lokal)
   - `.gitignore` — salin dari
     `references/github-render/gitignore.template`
   - `episodes/<episode>/subtitles.ass` dan aset binary yang
     dibutuhkan gabung final (VO, SFX, ambience, logo) serta render
     (prop) dikemas teks `.b64` di
     `episodes/<episode>/assets/` dengan nama baku `vo.mp3.b64`,
     `sfx.ogg.b64`, `ambience.ogg.b64`, `logo.png.b64`,
     `kenney.tar.gz.b64`, supaya repo
     bisa di-push sebagai UTF-8 saja dan binary mentah tidak
     ter-commit. `scripts/decode-assets.sh` men-decode-nya di runner.
   - **Tidak ada secret/API key apa pun di repo.** Render tidak
     membutuhkannya. Yang masuk repo hanya kode + aset episode yang
     boleh public.
4. Push ke branch `main`, lalu verifikasi workflow terdaftar:
   `gh workflow list --repo <owner>/cerita-fiksi-render` atau
   `GET /repos/<owner>/cerita-fiksi-render/actions/workflows`.
   Verifikasi ≠ menjalankan; berhenti di sini sampai user memerintah
   render.

## Menjalankan (sesudah perintah user; tanpa estimasi durasi, laporkan progres asli selama render jalan)

Helper sisi agent ada di template
`references/github-render/scripts/github-render.sh` (butuh `gh` CLI
terlogin, atau `GH_TOKEN` dari secure entry):

```bash
export REPO=<owner>/cerita-fiksi-render

# Gate internal sebelum render penuh: satu animatic full episode 640x360
bash github-render.sh dispatch animatic <episode> <CompositionId> <total_frames> 225 "0" animatic

# Render full Tahap 5 sesudah animatic PASS: matrix chunk + gabung animasi saja
bash github-render.sh dispatch render <episode> <CompositionId> <total_frames> 225 "0" animation

# Render final Tahap 8: matrix chunk paralel + gabung lengkap
bash github-render.sh dispatch render <episode> <CompositionId> <total_frames> 225 "0" final

# Still dunia Tahap 3 (karakter + background satu batch) dan still
# pra-render Gate 5 Tahap 5: jalur still yang sama, satu job per still
bash github-render.sh dispatch stills <episode> <CompositionId> <total_frames> 225 "0,150,300,450"

# Retry satu chunk animatic yang gagal saja (contoh chunk 17; merge dilewati)
bash github-render.sh dispatch animatic <episode> <CompositionId> <total_frames> 225 "0" animatic 17
# Retry satu chunk render kualitas yang gagal saja
bash github-render.sh dispatch render <episode> <CompositionId> <total_frames> 225 "0" animation 17

# Progres asli run terakhir, sekali hitung: chunk selesai dari total
bash github-render.sh progress

# Pantau run terakhir sampai selesai: mencetak progres chunk
# selesai/total tiap angkanya berubah (bukan gh run watch)
bash github-render.sh watch

# Download semua artifact run terakhir
bash github-render.sh download
```

Tanpa `gh`, pakai GitHub API langsung dengan token dari secure entry:

```bash
curl -X POST \
  -H "Authorization: Bearer $GH_TOKEN" \
  -H "Accept: application/vnd.github+json" \
  https://api.github.com/repos/<owner>/cerita-fiksi-render/actions/workflows/render.yml/dispatches \
  -d '{"ref":"main","inputs":{"mode":"animatic","merge_mode":"animatic","episode":"<episode>","composition":"<CompositionId>","total_frames":"3306","chunk_frames":"225"}}'
```

Contoh API di atas untuk animatic internal. Untuk animasi full Tahap 5,
set `mode=render` dan `merge_mode=animation`; untuk file final Tahap 8,
set `mode=render` dan `merge_mode=final`.

Pantau progres: `GET /repos/<owner>/<repo>/actions/runs` untuk
run_id, lalu hitung dari `GET /repos/<owner>/<repo>/actions/runs/
<run_id>/jobs` (paginate) — selesai = job chunk matrix
(`render job <n>` / `animatic job <n>` / `stills job <n>`) yang `completed`+`success`,
total = semua job chunk matrix run itu (job `prepare`/`merge` tidak
dihitung chunk; job gagal dihitung terpisah, tidak masuk angka
selesai) — dan ulangi hitungan itu sampai `status=completed` pada
`GET /repos/<owner>/<repo>/actions/runs/<run_id>`. Helper
`github-render.sh progress`/`watch` melakukan hitungan persis itu;
`gh run watch` saja bukan mekanisme progres karena tidak menghitung
chunk selesai/total. Sebelum job `prepare` selesai total chunk
belum terbentuk: laporkan tahap prepare, jangan mengarang total.
Download artifact:
`GET /repos/<owner>/<repo>/actions/runs/<run_id>/artifacts`, lalu
unduh `archive_download_url` tiap artifact dengan header Authorization
yang sama. Token tidak dicetak ke log/chat dalam bentuk apa pun.

## Wajib sinkronkan template sebelum animatic pertama

Setiap kali skill ini membawa revisi pada workflow atau skrip render,
agent wajib memperbarui hanya file yang relevan di repo render dari paket
skill: `.github/workflows/render.yml` dari `references/github-render.yml`
dan file-file yang disebut pada daftar setup di atas. Untuk repo episode
yang memakai varian push-request, komentar workflow episode dan dokumen ini
harus sama-sama menyebut: `workflow_dispatch` (manual/API), push-request
(branch `main`/`validation/**`, hanya file request), field request yang
dibaca, dan efek samping release asset publik. Jangan menimpa kode
episode, aset, secrets, atau workflow lain. Verifikasi `git diff` agar
perubahan terbatas pada template render terkait; commit/push ke branch
`main`, lalu pastikan workflow `render.yml` terbaru terdaftar sebelum
menjalankan animatic. Jangan menjalankan animatic dengan template lama.

## Di dalam workflow (template `references/github-render.yml`)

- Input: `mode` (`stills`/`animatic`/`render`), `merge_mode`
  (`animatic` untuk gate internal, `animation` untuk animasi full Tahap 5,
  `final` untuk Tahap 8), `episode`,
  `composition`, `total_frames`, `chunk_frames`, `still_frames`,
  `only_chunk` (kosong = semua chunk + merge).
- **Episode panjang = `total_frames` > 4.500 frame** (durasi
  > 150 detik di 30 fps). Animatic dan render full selalu chunked lewat
  workflow ini, episode panjang maupun bukan; tidak ada
  resep render/concat/mux manual lokal — memotong chunk,
  ffprobe verify, dan concat/mux hanya langkah internal
  script template di runner, dan file final hanya lahir
  dari job merge `merge_mode=final` (concat manual lokal
  bisa membuang subtitle/watermark/SFX/ambience).
- **Matrix dinamis, sanggup episode panjang:** job `prepare`
  menghitung jumlah chunk dari `total_frames`/`chunk_frames`
  (mode stills: dari jumlah `still_frames`) dan membuat matrix
  sebanyak itu, sampai batas matrix GitHub 256 job, jalan
  `max-parallel: 20` di `ubuntu-latest`. Tidak ada plafon tetap
  20 chunk (dulu 20 × 225 frame = 150 detik saja). Episode
  12 menit (21.600 frame) = 96 chunk @225, semua ter-render.
  Bila `chunk_frames` yang diminta menghasilkan >256 chunk,
  chunk efektif dinaikkan otomatis secukupnya menjadi
  `ceil(total_frames/256)`; chunk efektif itu yang dirender.
- **Chunk efektif diteruskan ke merge:** job `prepare`
  mengeluarkan `chunk_frames` efektif dan workflow meneruskannya
  sebagai `CHUNK_FRAMES` yang sama persis ke job work dan job
  merge, jadi `verify-chunks.sh` di merge memeriksa ukuran chunk
  yang benar-benar dirender. Menaikkan `chunk_frames` (manual
  atau otomatis di atas) tidak lagi merusak verify; script
  render/verify tidak punya default 225 yang bisa diam-diam
  beda. Nama chunk animasi `chunk-000.mp4` dan animatic `animatic-000.mp4`;
  merge mengurutkan numerik, jadi chunk ke-100 tidak mendahului chunk ke-20.
- Tiap job: checkout → setup Node 24 dengan cache npm → install
  ffmpeg + Xvfb + Mesa llvmpipe → `npm ci` → decode aset `.b64` →
  render dengan `xvfb-run -a` + `LEMO_ANGLE=gl`, concurrency 1 →
  upload artifact. Satu versi kode/backend yang sama untuk semua job.
- Mode `animatic` memakai `render-animatic-chunk.sh`: `--scale 0.5`,
  `--crf 28`, `--muted`, tanpa melewati frame. Untuk canvas episode
  1280x720 hasil wajib 640x360, tetap 30 fps dan jumlah frame harus
  persis `total_frames`; mode ini hanya dapat digabung dengan
  `merge_mode=animatic`. `verify-chunks.sh` memverifikasi seluruh chunk
  animatic dengan prefix `animatic-` sebelum merge. Hasil gabungan
  `out/<episode>-animatic.mp4` dinormalisasi ulang ke CFR 30 fps saat merge
  (concat MP4 `-c copy` dapat menggeser `avg_frame_rate` pada batas chunk),
  lalu wajib silent, 640x360, 30/1 fps, dan jumlah frame tepat; ia adalah
  artefak QC internal, bukan file animasi yang diserahkan.
- Job merge (mode animatic/render): download artifact chunk →
  **`verify-chunks.sh` wajib lolos dulu** dengan `CHUNK_FRAMES`
  chunk efektif dari job `prepare` (chunk lengkap tanpa lubang,
  tiap chunk persis chunk efektif itu, total persis target), lalu
  bercabang menurut `merge_mode`: `animatic` concat animatic menjadi
  `<episode>-animatic.mp4` (silent 640×360); `animation` hanya concat
  chunk animasi menjadi `<episode>-animation.mp4`; `final` decode aset
  `.b64` dulu (`vo.mp3.b64`, `sfx.ogg.b64`, `ambience.ogg.b64`,
  `logo.png.b64` → `episodes/<episode>/decoded/`), lalu concat →
  bakar subtitle + watermark + mux VO/SFX/ambience (stem
  ambience full episode dari `ambience.ogg.b64` itu input audio
  ketiga merge; file-nya hilang = merge final gagal, bukan jalan
  tanpa ambience) menjadi
  `<episode>-final.mp4`. Hasil merge diunggah sebagai artifact; ketiga
  nama output itu nama transport di runner/artifact saja, bukan
  identitas versi. **Rename wajib sesudah download:** file
  `<episode>-animation.mp4` di-rename/dipindah menjadi
  `films/cerita-fiksi-stikilat/<episode>/anim-v<N>.mp4` dan file
  `<episode>-final.mp4` menjadi satu-satunya nama/lokasi
  kanonis file final,
  `films/cerita-fiksi-stikilat/<episode>/final-v<N>.mp4`,
  `<N>` baru tiap render/edit ulang, tidak pernah menimpa versi
  lama (nama tujuan sudah ada = naikkan `<N>`). QC, catatan
  kunci/checksum, persetujuan user, dan serah terima hanya
  memakai nama kanonis sesudah rename itu; salinan bernama
  transport tidak disimpan sebagai file kedua. Chunk
  kurang/rusak = retry chunk itu saja lewat input
  `only_chunk=<indeks chunk 0-based>` dengan `total_frames` dan
  `chunk_frames` yang sama persis dengan run asalnya (chunk
  efektif dihitung ulang cara yang sama, jadi range frame-nya
  identik); jangan dispatch ulang seluruh episode hanya karena
  satu chunk gagal, dan jangan gabung chunk yang belum
  terverifikasi. Run retry hanya menjalankan satu job chunk itu
  dan job merge dilewati — artifact-nya `animatic-<indeks>`
  berisi `animatic-<indeks 3 digit>.mp4` untuk mode animatic,
  atau `render-<indeks>` berisi `chunk-<indeks 3 digit>.mp4`
  untuk mode render; sesudah diverifikasi jumlah frame-nya persis
  range-nya, chunk itu menggantikan chunk gagal. `only_chunk` di
  luar rentang chunk atau dipakai di mode stills = run gagal di
  job `prepare`.
- Artifact chunk disimpan 7 hari, merged 30 hari. Hasil akhir tetap
  di-download agent dan QC lokal sebelum dikirim ke user; artifact
  hijau bukan bukti kualitas visual.

## Aturan keras

- Branch `main` saja; jangan sentuh repo/branch lain milik user.
- Loop perbaikan QC jalan terus, termasuk render ulang tiap putaran, tanpa menunggu perintah user tiap putaran.
- Secret/token/API key tidak masuk repo, chat, log, atau artifact.
- Tanpa estimasi durasi render; selama render jalan wajib laporkan progres asli (chunk selesai/total, tahap berjalan), dihitung dari job chunk matrix run itu lewat `github-render.sh progress`/`watch` atau API jobs run — bukan `gh run watch` saja, yang tidak menghitung chunk selesai/total.
- **Render selalu di GitHub, tidak ada jalur render lokal.**
  GitHub down/gagal (kuota, runner error, artifact hilang) =
  tunggu sampai pulih lalu jalankan lagi di GitHub; dilarang
  pindah render lokal. Kegagalan GitHub tidak mengubah aturan
  kualitas/gate apa pun.
