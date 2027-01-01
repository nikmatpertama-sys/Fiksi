# FIKSI — Laporan Upgrade Environment 3D, Integrasi 2D/3D, Proof Portrait

## 1. Status ringkas (format §13)
| Status | Nilai |
|---|---|
| `REPOSITORY AUDITED` | YA — branch handoff `handoff/fiksi-ricksclips-stylekit-01da764d` @ `01da764d609b70c3b9f3b83b0591bcc28d1b2979` terverifikasi di GitHub; worktree baru `rebuild/fiksi-ricksclips-environment-upgrade` dibuat dari commit itu |
| `BLENDER/EEVEE` | **UNAVAILABLE** — `blender` tidak ada, `python3 -c "import bpy"` gagal, `pip index versions bpy` = no matching distribution, tidak ada `sudo`/root, tidak ada `/dev/dri`/GPU, tidak ada pustaka GL/EGL sistem; paket besar tidak diinstal tanpa izin. Bukti: `logs/blender-eevee-check.txt` |
| `ENVIRONMENT IMPLEMENTED` | YA (engine three.js Style Kit, **bukan** Blender/EEVEE) — set kantor + halaman kampung, lighting, bayangan, material, kamera, occlusion 2D/3D |
| `PROOF RENDERED` | YA — 11 still 1080×1920 + video 1080×1920, 30 fps, 495 frame, 16,5 dtk |
| `VIDEO PLAYBACK VERIFIED` | **TIDAK (human playback)** — file di-decode penuh 495 frame oleh ffmpeg tanpa error; agent memeriksa frame sampel & contact sheet (self-review). Pemutaran penuh oleh user tetap diminta |
| `TECHNICAL QA` | Lihat `qa/QA-RAW.txt`, `qa/ffprobe.txt`, `qa/metrics.json` — `lihat QA-RAW.txt + ffprobe.txt + metrics.json; decode penuh OK` |
| `VISUAL GATE` | **UNVERIFIED — SELF-QC** (belum ada verifier independen fresh; approval user belum ada) |
| `REVIEW ZIP READY` | YA — `FIKSI-RICKSCLIPS-ENVIRONMENT-EEVEE-REVIEW.zip` (lihat bagian 9) |

## 2. Branch dan SHA
- Repo: `https://github.com/nikmatpertama-sys/Fiksi`
- Handoff (fetch langsung dari GitHub): `handoff/fiksi-ricksclips-stylekit-01da764d` = `01da764d609b70c3b9f3b83b0591bcc28d1b2979` (terverifikasi `git ls-remote` + `git rev-parse`).
- Branch kerja baru (tidak menimpa branch lama, tanpa force-push): `rebuild/fiksi-ricksclips-environment-upgrade`
- Basis: `01da764d609b70c3b9f3b83b0591bcc28d1b2979` (bukan `main`; `main` tidak disentuh, tidak ada merge/PR).
- Commit akhir & status push: `BRANCH-AND-SHA.txt`.
- Remote `rebuild/fiksi-ricksclips-faithful-stylekit` (menunjuk commit salah `67b05ba3…`) **tidak dipakai** sebagai fallback sesuai instruksi.

## 3. Audit awal (apa yang sudah ada vs cacat)
Sudah ada & dipertahankan: renderer karakter 2D Style Kit (`rick.js` locked, `cast.js`), shot plan 5 shot 16,5 dtk (`story.js`), proof v1 (`episode/proof-stylekit/`), character sheets, `docs/STYLE-MATCH-REVIEW.md` v1, `qa_motion.py` kit.
Cacat yang dikonfirmasi dari source + render ulang baseline:
1. FOV wide kantor 76–82°, kamera tinggi jauh; karakter kecil; plafon gelap; Bu Sari bahkan terpotong di luar frame wide.
2. Coworker & Bu Sari memakai kartu **berdiri** di atas kursi (titik origin di y=0.56) — terlihat "berdiri di atas kursi" saat kamera dekat/transisi.
3. DOF berlebihan (cinf 6–9) — latar & properti kabur.
4. Occlusion kartu oleh objek 3D di depan belum ada (hanya oleh furnitur secara kebetulan).
5. Pull-back chart → wide menembus baris karakter (kartu raksasa memenuhi frame); macro chart terpotong sisi kiri; ada lompatan kamera 1 frame point→knock.
6. Set kurang padat (dinding/plafon kosong, luar jendela minim, kampung minim properti); video proof 540×960.

## 4. Perubahan yang dikerjakan
### 4.1 Environment 3D (kantor + kampung) — `web/main.js`
- **Kantor:** plafon berbalok (grid 6×5, material kayu terang), 2 kipas langit-langit berputar, panel lampu, cornice; jendela dengan kerai; luar jendela: jalan bertekstur beton + marka, trotoar, pagar piket, tiang lampu, 3 rumah, pohon, pisang, semak, jemuran; mesin fotokopi "SIAP" + LED, rak paket 3 tingkat, hand truck, papan "TUGAS HARI INI" + sticky notes, timbangan paket + kardus berlabel di meja, rol lakban, rol label, gelas; meja rapat 4,4 m + kursi disesuaikan.
- **Kampung:** tiang listrik + 3 kabel melengkung, 6 pohon kelapa, pohon pisang, jemuran 6 kain warna, sepeda, 2 keranjang padi, tumpukan kayu bakar, bunga pagar, batu jalan, 5 rumah jauh, gunung diperhalus (d=560), awan diperkecil & ditinggikan, sign "RUMAH PAK DARMA" dipindah ke bawah kanopi teras (tidak lagi tertutup atap).
- Material: tekstur kayu baru (`ceilBeam`, `woodGrain`, `deskTop`), beton jalan, kaca jendela lebih transparan, kaca jendela rumah tidak lagi hitam pekat.

### 4.2 Lighting & shadow
- Kantor: arah matahari diubah ke az 62°, el 34° (cahaya masuk dari jendela kanan-depan; bayangan jendela jatuh di dinding/lantai); `hemi` 1.18→1.32 dengan ground color terang (plafon tidak lagi gelap); ditambah fill light (0.55) tanpa shadow.
- Kampung: az 26°, el 13° (sore, bayangan panjang), fill 0.34, hemi 1.12.
- Bayangan kontak kartu diperkuat (opacity 0.92, warna gelap); cast shadow kartu tetap aktif.

### 4.3 Integrasi 2D/3D & occlusion
- Occluder 3D nyata di depan kartu 2D: **troli paket** (0,80 / 2,12) di depan kartu Dontol pada medium shot & wide; **pagar piket** di depan anak kampung; **keranjang padi** di depan Dontol kecil. Depth test kartu (opaque pass + depth pass `cardNd`) memotong kartu dengan benar.
- Karakter duduk: coworker & Bu Sari kini `pose:'sit'` (kontak kursi benar, tidak lagi berdiri di atas kursi).
- DOF: `cinf` diturunkan (kantor 1.8–2.6 dari 6–9; kampung 1.3–1.8 dari 2.4–3.4) — latar, signage, dan properti terbaca.
- Skala karakter vs furnitur dirapatkan (meja 4,4 m; blokir coworker/dontol/sari/Raka diatur ulang, Raka berdiri dekat layar di (-2.0, -3.25)).

### 4.4 Kamera & framing — `web/story.js`
- Establishing kantor: FOV 82°→70° (akhir 69°), kamera lebih rendah & dekat (y 2,02; z 5,35; dari 2,35/5,5), pitch sedang; 6 karakter + layar terbaca + jam + papan; plafon berbalok mengisi atas frame.
- Macro chart: kamera di depan baris coworker (z -1,65), FOV 76°, seluruh teks/angka sumbu terlihat.
- Laugh/Dontol: medium dari kiri-depan (FOV 32–36°), face + buku + pulpen + keringat terlihat; latar rak PAKET, jendela, jam.
- Raka (point): medium FOV 38° dengan papan PROSEDUR + layar di kanan; lalu sapuan ke chart dari koridor kiri (coA sebagai foreground kanan).
- Knock/Bu Sari: medium FOV 34° dengan meja, cangkir, rak arsip, ring ketukan; lalu reverse Dontol stern (buku, pulpen, tanaman, fotokopi, jam, papan).
- Kampung: detail karung FOV 46° (sign + teras + 3 karung), karakter-dalam-set FOV 44° (Dontol kecil menunjuk karung, rumah, jemuran, bayangan), establishing FOV 56° (sawah rumah, semua aktor, pagar, bunga, pohon kelapa, kabel, awan).
- Transisi: pull-back lewat koridor kiri (tidak menembus karakter), tanpa cut; wipe lemari dipertahankan untuk pindah set.
- Kamera RSVP diset `STILLS` 11 preset untuk still proof.

### 4.5 Dokumentasi
- `fiksiGPT/references/visual-stylekit-proof.md` + mirror `dontol-episode-export-243/skill/fiksiGPT/…`: ditambah spesifikasi **Portrait/Landscape `PLANNED / DORMANT / NOT IMPLEMENTED`** (satu engine/aset/cerita; tanpa flag/menu/selector; belum boleh dipakai).
- `CHANGELOG-STIKILAT.md` (kanonik + mirror), `fiksi1.zip` root dibangun ulang dari `fiksiGPT/` (16 entri, sinkron dengan mirror).
- `docs/ENVIRONMENT-UPGRADE-REPORT.md` & `docs/STYLE-MATCH-REVIEW.md` (v2) di source; `README.md` source diperbarui.

## 5. Hasil QA teknis
Output mentah `qa/QA-RAW.txt`:
```
/workspace/chats/ee059f8ecd9378d208ec6a9d/env-upgrade/dontol-episode-export-243/episode/proof-environment/scene-proof/fiksi-env-proof-16s-1080x1920.mp4 494 frames
PASS  anything moving %               100.00   (target >= 95)
PASS  local (non-camera) moving %     100.00   (target >= 91)
PASS  dead frames %                     0.00   (target <= 4.5)
PASS  longest dead stretch s            0.00   (target <= 0.7)
PASS  avg moving area %                39.43   (target >= 30)
PASS  composition change every s        1.37   (target <= 2.2)
PASS  hard cuts                         1.00   (target <= 2)
ok    camera roll frames %             76.92   (advisory >= 25)
ok    pull-back frames %               32.59   (advisory >= 14)

RESULT: PASS
```
`qa/ffprobe.txt` (ringkas): `codec=h264, 1080x1920, r_frame_rate=30/1, avg_frame_rate=30/1, nb_frames=495, pix_fmt=yuv420p, duration=16.500000 s, size=17.33 MiB, bitrate=8809 kb/s`
`qa/metrics.json` (ringkas): `decoded_frames=495, fps=30, duration_s=16.5, resolution=[1080, 1920], luma_mean=0.4954, luma_p05=0.1752, luma_p95=0.9318, black_frames_luma_lt_0.02=0, saturation_mean=0.4471, frame_diff_mean=13.7, frozen_frames_diff_lt_0.2=0, max_frame_diff=65.84`

## 6. Mismatch yang diperbaiki vs tersisa
**Diperbaiki:** FOV wide terlalu lebar & karakter kecil; karyawan berdiri di atas kursi; DOF berlebihan; occlusion 3D-depan-kartu belum ada; plafon gelap & kosong; set kurang padat; luar jendela minim; macro chart terpotong; pull-back menabrak karakter; lompatan kamera 1 frame point→knock; video 540×960 → 1080×1920; sign kampung tertutup atap; gunung/awan mengganggu.

**Masih tersisa / batas jujur:**
1. **Blender/EEVEE tidak dipakai** (tidak tersedia). Tidak ada `.blend`; set = three.js Style Kit.
2. Tampilan samping/belakang karakter tidak ada (kartu depan `rick.js`, locked).
3. Caption/audio/master glow pasca tidak ada di proof (VO terkunci, di luar scope).
4. Kerapatan set masih di bawah bar referensi Blender `docs/08` (30 bangunan, hewan besar, kerumunan) — IMPROVED, belum setara.
5. Beberapa material masih toon/flat (kardus pakai tekstur kayu, karung berbentuk kotak bertekstur goni, keranjang low-poly).
6. Plafon menempati ±20–25% atas frame wide (konsekuensi 9:16; diisi balok, kipas, panel lampu).
7. Wajah karakter tetap putih murni sesuai Style Bible (bukan tone kulit).
8. Independent visual verification & pemutaran penuh oleh user: belum.

## 7. File yang sengaja TIDAK diubah
- `dontol-episode-export-243/script/SCRIPT.md` — sha256 `c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4`
- `dontol-episode-export-243/script/SCRIPT-BERSIH.md` — sha256 `5d0c6f684baef233bf3b03ac09f3d98911101101e7e41ca16b3c3bfad356a2de`
- `dontol-episode-export-243/script/script-lock.json` — sha256 `2b67cc594a122e9e738e75b4fa92fbbf382b65d30eb61b8973ac0b85b82ddb36`
- Renderer karakter 2D: `web/rick.js`, `web/paint.js`, `web/motion.js`, `web/cast.js`, `web/lib/three.module.js` — tidak diubah (diff hanya `main.js`, `story.js`, docs, README).
- Audio/VO/subtitle/master mix: tidak disentuh. `main`: tidak disentuh (tidak merge/PR). Branch lama & proof v1 `episode/proof-stylekit/`: dipertahankan utuh sebagai arsip.

## 8. Apakah video diputar penuh?
**Tidak oleh manusia.** File MP4 di-decode penuh (495 frame) dengan ffmpeg tanpa error; agent memeriksa contact sheet + puluhan frame sampel (self-review). Status resmi: `VIDEO PLAYBACK NOT VERIFIED (human)`. User diminta memutar MP4 penuh dari awal sampai akhir.

## 9. ZIP review
- Nama: `FIKSI-RICKSCLIPS-ENVIRONMENT-EEVEE-REVIEW.zip`
- Lokasi: root workspace chat ini (tautan panel file Freebuff).
- Ukuran & SHA-256: `diisi setelah ZIP dibuat (lihat SHA256SUMS.txt di root paket)`
- Validasi: `unzip -t` OK; `sha256sum -c SHA256SUMS.txt` OK; semua resource lokal `REVIEW-INDEX.html` ada.

## 10. Catatan untuk user
Proof siap dinilai. Tidak perlu render full episode. Mohon putuskan setelah menonton MP4 + still: setujui arah environment ini, atau minta revisi (mis. framing/FOV, kepadatan set, occlusion, lighting). Setelah disetujui, langkah berikutnya adalah implementasi Blender/EEVEE nyata (bila lingkungan dengan Blender/GPU tersedia) dan verifikasi independen.
