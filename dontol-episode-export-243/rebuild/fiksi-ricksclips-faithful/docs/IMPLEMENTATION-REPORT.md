# FIKSI — Laporan Implementasi Rebuild Visual Ricks Clips Style Kit (PROOF, SELF-QC, UNVERIFIED)

## Status keseluruhan
**PARTIAL — PROOF berjalan, SELF-QC, UNVERIFIED.** Bukan PASS visual independen. Full episode **tidak** dirender.

## Repo, branch, SHA
- Repo Fiksi: `https://github.com/nikmatpertama-sys/Fiksi`
- Base: `main` lokal `21353d1e` (origin/main `39b47f6a`; `main` tidak disentuh, tidak ada merge/PR).
- Branch kerja: `rebuild/fiksi-ricksclips-faithful-stylekit` (worktree terpisah dari branch `rebuild/ricksclips-visual-engine`).
- `SCRIPT.md` sha256 `c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4` — **tidak berubah**.
- `script/script-lock.json` sha256 `2b67cc594a122e9e738e75b4fa92fbbf382b65d30eb61b8973ac0b85b82ddb36` — **tidak berubah**.

## Style Kit (blueprint)
- Repo: `https://github.com/Nbill27/StyleRicksClipskit`
- Commit: `4ddfb321838d66988846536e27f7b85e99df62a2` (clone depth 1, 2026-01-01)
- Lisensi: MIT (`LICENSE`, `THIRD_PARTY_NOTICES.md` dipertahankan dan disalin ke paket). three.js r160 MIT; font Lilita One OFL.
- Diaudit: `README.md`, `RULEBOOK.md`, `AGENTS.md`, `docs/01_STYLE_BIBLE.md`, `docs/07_RICKS_DEEP_STUDY.md`, `docs/08_SET_QUALITY_STUDY.md`, `characters/rick.js`, `characters/rick_ext.js`, `engine/web/*`, `kit/engine/main.js`, `kit/example/soldier/story.js`, `tools/study/qa_motion.py`, `tools/study/motion.py`, `tools/render.mjs`, `kit/tools/setup.sh`, `blender/README.md`, `LICENSE`, `THIRD_PARTY_NOTICES.md`.
- Repo pendukung `zaikaman/ricksclips-style`: tidak dipakai sebagai blueprint (tidak di-clone).
- Video utama `https://www.youtube.com/watch?v=uvpU0esVoKc`: **NOT VIEWED** — environment tanpa browser/YouTube.

## Keputusan arsitektur
1. **Renderer karakter = `characters/rick.js` dipakai langsung (tidak diubah isinya).** Cast Fiksi di `web/cast.js` memanggil `rick(ctx, outfit, opts)`: Dontol, Dontol kecil, Raka, Bu Sari, Nadia, Dimas, Pak Darma, 4 rekan kantor, 2 anak kampung. Kostum/warna dari identitas SCRIPT (kemeja putih + dasi merah Dontol, kemeja/pulpen Raka, jas marun Bu Sari, hoodie hijau Nadia, overall Dimas/Pak Darma, topi jerami Pak Darma). Tidak ada chibi/mascot/low-poly/2D prosedural pengganti.
2. **Dunia 3D memakai engine three.js Style Kit** (bukan Blender: tidak tersedia di environment). Pass ink normal+depth, DOF 48-tap, sky shader, lampu+shadow, kartu billboard unlit + contact blob dipertahankan dari kit. Semua elemen non-karakter (set, props, partikel debu, ayam, FX ring? — ring/tanda tawa = kartu FX 2D) adalah mesh 3D ber-ink.
3. **Kartu karakter unlit, `fog:false`, tint putih** → muka tetap putih murni (RULEBOOK D20). Tidak ada grade/tint scene pada muka.
4. **Dua set dari SCRIPT**:
   - **Ruang rapat kantor pengiriman** (Beat 1, Senin pagi): lantai papan, dinding plester + wainscot, jendela ber-trim/mullion dengan halaman+rumah+pohon 3D di luar, meja panjang + 8 kursi berwarna, layar presentasi dengan teks SCRIPT terbaca (`Agen Sukamaju`, `AGN-SKM-02`, `September - November`, batang `380 paket`, garis `batas sewa 750 paket`), papan `PETA AGEN SUKAMAJU`, `PROSEDUR`, `KODE AGEN`, poster `KIRIM CEPAT`, kalender `JUMAT`, lemari arsip + binder, dispenser air, tumpukan paket berlabel `PAKET / AGN-SKM-02`, rak gantungan, lampu gantung, jam dinding 3D berjarum, debu, tanaman.
   - **Halaman rumah kampung** (Beat 2, sore hari): rumah plester + atap genteng + cerobong, teras + tiang, bangku, meja kecil dengan buku cokelat + pensil, 6 karung padi berlabel `PADI / SUKAMAJU`, pagar piket, papan `RUMAH PAK DARMA` dan `AGEN SUKAMAJU`, pohon/pisang/semak, rumah kampung jauh, bukit, gunung, awan bergerak, 4 ayam mematuk/berjalan, anak-anak di balik pagar.
5. **Shot plan 16,5 dtk / 30 fps / 495 frame, satu penerbangan kamera kontinu** (`web/story.js`):
   - Shot 1 `chart` f0–104: macro layar (teks SCRIPT terbaca) → pull-back cepat ke wide ruang rapat; Raka berdiri memegang pulpen menunjuk, rekan di meja, Bu Sari & Dontol di ujung meja.
   - Shot 2 `laugh` f105–214: kamera meluncur ke Dontol; rekan tertawa (mulut, lompatan kecil, FX tawa), Dontol tersenyum lalu senyumnya pudar, mengambil pulpen dan memutarnya, keringat gugup.
   - Shot 3 `point` f215–319: kamera menyapu ke Raka yang menunjuk grafik dengan pulpen, lalu ke macro layar (pull-back/gerak kamera, tanpa cut).
   - Shot 4 `knock` f320–409: Bu Sari mengetuk meja (ring + getaran kamera); tawa berhenti; semua menoleh ke Bu Sari lalu ke Dontol; kamera reverse ke Dontol (Dontol melihat Bu Sari lalu layar, memegang buku lebih erat).
   - Shot 5 `kampung` f410–494: foreground wipe (tepi lemari dekat lensa) menutup frame; kamera pindah ke halaman kampung: Dontol kecil berjalan menunjuk karung, berhenti di tengah, menggeleng, mulai lagi; Pak Darma menepuk karung terakhir; anak-anak menonton dari balik pagar dan tertawa; ayam mematuk; kamera pull-back ke wide kampung.
   - Tanpa hard cut. Roll kamera berubah + handheld noise. Layar/text semua berasal dari SCRIPT; tidak ada dialog/kejadian baru.
6. **Cast extra**: 4 rekan kantor (tertawa → diam) dan 2 anak kampung; ≥3 karakter di layar di mayoritas frame.
7. **Proof skala**: stills 1080×1920; video proof 540×960 (SwiftShader ±3 dtk/frame di VM 2 core). Jarak wide kantor memakai FOV 76–82° agar 9:16 memuat semua aktor + layar.

## File Fiksi yang diubah (branch baru)
- Baru: `dontol-episode-export-243/rebuild/fiksi-ricksclips-faithful/` (web: main.js, story.js, cast.js, rick.js, paint.js, motion.js, lib/three.module.js; tools: render.mjs, sheets.mjs, package_proof.py, LilitaOne.ttf; docs; licenses; package.json; proof/).
- Baru: `dontol-episode-export-243/episode/proof-stylekit/` (salinan bukti).
- Diubah: `fiksiGPT/SKILL.md`, `fiksiGPT/CHANGELOG-STIKILAT.md`, `fiksiGPT/references/visual-stylekit-proof.md` (baru), mirror `dontol-episode-export-243/skill/fiksiGPT/` sama, `fiksi1.zip` root repo dibangun ulang dari `fiksiGPT/`.
- **Tidak diubah**: `dontol-episode-export-243/script/SCRIPT.md`, `SCRIPT-BERSIH.md`, `script-lock.json`, seluruh `episode/` lama, `remotion-project/`, audio/VO/subtitle, `main`, branch `rebuild/ricksclips-visual-engine` dan arsip eksperimen lama.

## Kemiripan style (ringkas; detail + mismatch di `style-match/`)
- Karakter: PASS bentuk/linework/rasio/ekspresi/treatment (rick.js langsung; muka putih).
- Dunia 3D ber-ink dengan 4+ keluarga warna, terang, signage in-world, living environment: PARTIAL (kerapatan di bawah bar `docs/08`).
- Komposit kartu 2D dalam set 3D: PARTIAL (bayangan kontak, cast shadow, skala, billboard; belum ada occlusion properti di depan kartu).
- Kamera kontinu, komposisi baru ≤2,2 dtk, wipe transisi, tanpa hard cut: PASS untuk struktur; FOV wide kantor lebar.
- Aksi literal + reaksi + prop + parallax: PASS.
- Captions/audio/glow pasca: tidak ada di proof.
- Character sheet format kit: PARTIAL (roster, palet, ekspresi, pose, prop, skala; tanpa tampak samping/belakang karena rick.js kartu depan).

## QA
- `tools/study/qa_motion.py` (kit, tidak diubah) dijalankan pada MP4 proof 540×960 30 fps 495 frame: **RESULT: PASS** 7/7 target (anything moving 99,60%; local moving 98,18%; dead 0,40%; longest dead 0,03 s; avg moving area 37,05%; composition change 2,06 s; hard cuts 2). Advisory roll 56,48% ok, pull-back 29,35% ok. Output mentah: `qa/QA-RAW.txt`. Self-run; bukan verifier independen.

## File yang belum diverifikasi / NOT TESTED
- Verifikasi visual oleh reviewer manusia independen: **NOT DONE** (tidak tersedia).
- Pemutaran MP4 di perangkat user: **NOT TESTED** di sini (hanya ffprobe/qa_motion + ekstraksi frame).
- Browser interaktif: halaman style-match adalah HTML statis offline; tidak ada tes lintas-browser.
- Blender/EEVEE set pipeline: **NOT USED**.
- Render full episode: **NOT DONE**.

## Email
Laporan terminal dikirim via Gmail konektor ke alamat dari profil Gmail aktif (bukan hardcode). Konfirmasi ID pesan dicatat di ringkasan akhir.
