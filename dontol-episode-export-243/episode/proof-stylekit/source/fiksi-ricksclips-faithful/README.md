# FIKSI — rebuild visual dengan Ricks Clips Style Kit (proof)

Fondasi produksi visual Fiksi yang memakai **Ricks Clips Style Kit** (`Nbill27/StyleRicksClipskit`, commit `4ddfb321838d66988846536e27f7b85e99df62a2`, MIT) sebagai blueprint langsung.

## Status kejujuran
- Ini **proof**, bukan full episode. Full episode tidak dirender.
- Reviewer independen manusia tidak tersedia di sesi ini. Semua gerbang di bawah adalah **self-QC** dan ditandai `UNVERIFIED — SELF-QC`.
- Audio/VO/subtitle/master mix **tidak disentuh** dan tidak termasuk proof (video proof tanpa audio).
- Video utama Ricks Clips (`https://www.youtube.com/watch?v=uvpU0esVoKc`) **NOT VIEWED**: environment tanpa browser/YouTube. Blueprint operasional = file Style Kit.

## Yang dipakai dari Style Kit (MIT — copyright notice + lisensi dipertahankan)
| Komponen kit | Dipakai di Fiksi | Perubahan |
|---|---|---|
| `characters/rick.js` (renderer karakter terkunci) | `web/rick.js` + `web/cast.js` | tidak diubah isinya; cast Fiksi memanggil `rick()` lewat kanvas 2D (`@napi-rs/canvas` untuk sheet, browser canvas untuk kartu di scene). Tambahan `pen`/`notebook` digambar di `cast.js`. |
| `engine/web` (three.js r160, `paint.js`, `motion.js`, shader ink normal+depth, DOF, sky, lampu, kartu billboard + contact blob) | `web/main.js`, `web/paint.js`, `web/motion.js`, `web/lib/three.module.js` | `main.js` ditulis ulang untuk set Fiksi; pass ink/DOF/sky/lampu/kartu dipertahankan dari kit. Kartu karakter dibuat unlit + `fog:false` (`RULEBOOK.md` D20: muka putih murni). |
| `tools/render.mjs`, `tools/sheet.py` | `tools/render.mjs`, `tools/sheets.mjs` | render headless Chromium (SwiftShader); sheet karakter via `@napi-rs/canvas`. |
| `RULEBOOK.md`, `docs/01_STYLE_BIBLE.md`, `docs/07_RICKS_DEEP_STUDY.md`, `docs/08_SET_QUALITY_STUDY.md` | `docs/STYLE-MATCH-REVIEW.md` | dipakai sebagai kriteria; tidak disalin ke ZIP distribusi (referensi milik kit). |
| `tools/study/qa_motion.py` + `tools/study/motion.py` | dijalankan pada MP4 proof | tidak diubah. |
| `blender/` + EEVEE | **TIDAK DIPAKAI** | environment tanpa Blender/GPU. Set 3D dibangun di engine three.js kit (geometri + tekstur lukis + ink outline), seperti jalur pratinjau kit. Ini keterbatasan yang dicatat, bukan klaim setara Blender. |

Reference sheet/frame milik Ricks Clips di `reference/` **tidak** disalin ke paket ZIP; style-match hanya mencantumkan path + commit + deskripsi.

## Arsitektur implementasi
- `web/rick.js` — renderer karakter 2D (kit, locked).
- `web/cast.js` — cast Fiksi dari `SCRIPT.md`: Dontol, Dontol kecil, Raka, Bu Sari, Nadia, Dimas, Pak Darma, 4 rekan kantor, 2 anak kampung. Kostum/palet sesuai naskah; muka tetap putih.
- `web/story.js` — rencana shot proof 16,5 s / 30 fps: Beat 1 ruang rapat (layar `Agen Sukamaju` / `AGN-SKM-02` / `September–November` / `380 paket` vs `batas sewa 750 paket`; Raka meledek; rekan tertawa; Dontol tersenyum lalu pudar, ambil pulpen dan memutar; Raka menunjuk grafik; Bu Sari mengetuk meja; semua menoleh) → Beat 2 halaman kampung (Dontol kecil menghitung karung, berhenti di tengah, menggeleng; Pak Darma menepuk karung terakhir; anak-anak menonton dari balik pagar).
- `web/main.js` — set 3D:
  - **Ruang rapat** (interior): lantai papan, dinding plester + wainscot, jendela ber-trim/mullion dengan halaman+rumah+pohon 3D di luar, meja panjang + 8 kursi berwarna, layar presentasi bertuliskan data SCRIPT, papan `PETA AGEN SUKAMAJU`, `PROSEDUR`, `KODE AGEN`, poster `KIRIM CEPAT`, kalender `JUMAT`, lemari arsip + binder, dispenser air, tumpukan paket, rak gantungan, lampu gantung, jam dinding 3D berjarum bergerak, debu, tanaman goyang.
  - **Halaman kampung** (eksterior): rumah plester beratap genteng + cerobong, teras + tiang, bangku, meja kecil + buku cokelat + pensil, 6 karung padi (label `PADI / SUKAMAJU`), pagar piket, papan `RUMAH PAK DARMA` + `AGEN SUKAMAJU`, pohon/pisang/semak, rumah kampung jauh, bukit, gunung, awan bergerak, 4 ayam mematuk/berjalan, anak-anak di balik pagar.
- Transisi: kamera satu penerbangan kontinu; perpindahan kantor→kampung memakai **foreground wipe** (tepi lemari dekat lensa) yang menutup frame saat kamera berpindah set.
- Kartu karakter = satu-satunya elemen 2D. Semua properti/FX/partikel = geometri 3D ber-ink (aturan D22b).

## Upgrade environment v2 (proof Portrait 1080×1920)
- Branch `rebuild/fiksi-ricksclips-environment-upgrade` dari handoff `01da764d609b70c3b9f3b83b0591bcc28d1b2979`. Proof baru: `dontol-episode-export-243/episode/proof-environment/` (11 still 1080×1920 + MP4 16,5 dtk 30 fps 495 frame + frame berurutan + QA). Proof v1 `episode/proof-stylekit/` dipertahankan utuh sebagai arsip.
- `web/main.js`: set kantor & kampung diperkaya (balok plafon, kipas, panel lampu, kerai, luar jendela: jalan/lampu/rumah/pohon/jemuran, fotokopi `SIAP`, rak paket, hand truck, papan TUGAS, timbangan + kardus berlabel, rol lakban/label; kampung: tiang + kabel, kelapa, pisang, jemuran, sepeda, keranjang padi, kayu bakar, bunga, batu jalan, rumah jauh, gunung/awan diperhalus, sign `RUMAH PAK DARMA` di bawah kanopi), material kayu/beton/kaca baru, lighting matahari terarah + fill, bayangan kontak kuat.
- Integrasi 2D/3D: coworker & Bu Sari `pose:'sit'`; occluder 3D di depan kartu (troli paket di medium Dontol, pagar di depan anak kampung, keranjang di depan Dontol kecil); DOF dikurangi; blokir aktor & meja 4,4 m ditata ulang untuk 9:16.
- `web/story.js`: FOV wide 70°, kamera lebih dekat/rendah; macro chart utuh; kamera baru untuk Raka, Bu Sari, reverse Dontol, detail timbangan, detail karung, karakter kampung, wide kampung; transisi tanpa cut (pull-back lewat koridor, wipe lemari); `STILLS` 11 preset.
- Status: **SELF-QC / VISUAL GATE UNVERIFIED**. Blender/EEVEE tetap **UNAVAILABLE**. Rincian: `docs/ENVIRONMENT-UPGRADE-REPORT.md`, `docs/STYLE-MATCH-REVIEW.md`.

## Cara render ulang
```bash
# butuh: node >= 22, playwright + chromium (headless shell), @napi-rs/canvas, ffmpeg, python3 + numpy + pillow
node tools/sheets.mjs out/sheets
node tools/render.mjs "$PWD/web" still  out/stills "office-macro-chart,office-wide,office-medium-group,office-detail-scale,office-medium-dontol,office-medium-raka,office-medium-busari,office-reverse-dontol,kampung-detail-sacks,kampung-character,kampung-wide" 0.95 1080 1920 2
RESUME=1 node tools/render.mjs "$PWD/web" frames out/frames 0-494 1 0.9 1080 1920 0
ffmpeg -framerate 30 -i out/frames/f%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 17 -preset slow -movflags +faststart out/proof.mp4
python3 qa/qa_motion.py out/proof.mp4   # kit: tools/study/qa_motion.py + motion.py
```
Di VM ini Chromium headless butuh pustaka sistem tambahan (diekspor lewat `LD_LIBRARY_PATH` + `FONTCONFIG_FILE` ke font DejaVu/Lilita). Di PC biasa cukup `npx playwright install chromium`. Render penuh 1080×1920 butuh diam-diam ±30–35 menit 1 proses di 4 vCPU SwiftShader (jangan paralel berlebihan; 4 proses justru lebih lambat).

## Batas yang diketahui
- Proof video 1080×1920, 30 fps, 495 frame, tanpa audio & tanpa caption bakar (VO terkunci tidak dipakai ulang di proof).
- Blender/EEVEE **tidak tersedia** di runtime ini; set tetap three.js Style Kit, bukan setara Blender penuh (kerapatan set & material masih di bawah referensi `docs/08`).
- Tampilan samping/belakang karakter tidak ada (`rick.js` kartu depan, locked).
- Render full episode, skill/mirror produksi penuh, dan perubahan `SCRIPT.md`/`script-lock.json` tidak dilakukan.
- Reviewer visual independen & approval user: belum (`VISUAL GATE UNVERIFIED`).
