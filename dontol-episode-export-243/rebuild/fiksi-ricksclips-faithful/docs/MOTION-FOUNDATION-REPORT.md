# MOTION FOUNDATION — Three.js (ringkasan source)

Proof: `dontol-episode-export-243/episode/proof-motion-foundation/` (MP4, contact sheet, 12 still, QC mentah, salinan source).
Laporan lengkap: `episode/proof-motion-foundation/REPORT.md`. Status: **SELF-QC / UNVERIFIED**, proof (bukan episode penuh), label **isolated motion test — bukan perubahan naskah**.

## Modul baru / diubah
| File | Isi |
|---|---|
| `web/views.js` (baru) | 5 view 2D per karakter (front, 3/4, profile, 3/4-belakang, back), rambut/topi/pakaian per view, ekspresi sama dengan `rick.js`, mirror untuk heading negatif, crossfade hanya di +-5 derajat sekitar sudut tengah (`drawCharView`), `MULTIVIEW`, `viewName`, `K_UNIT`, `ORIGIN_Y`, `SCALE` |
| `web/locomotion.js` (baru) | `buildWalker({frames, bodyAt, s, stepLen, turnStepDeg, liftH, lat, bobAmp})`: kaki ditanam di koordinat dunia; target ayun dihitung dari badan+heading saat mendarat; setelah badan berhenti hanya kaki yang sedang ayun yang mendarat (tidak mulai langkah baru); `deltaToCam`, `wrapDeg` |
| `web/story.js` | Rencana 12,0 s / 360 f / 2 shot (`walk` f0-309, `yard` f310-359), kamera `CAMS`, DOF, karung + `sackPoint()`, timeline `T`, jalur Catmull-Rom, `kidBody`, `KID_WALKER`, `kidHandTarget`, `pdHandTarget`, `actorsAt`, `fxAt`, `STILLS`, `STILL_LIGHTS` |
| `web/main.js` | `drawActors` -> `drawCharView` + kunci tangan (`handWorld` -> `handR` lokal); P1 env (karung lathe, keranjang anyam, kardus kraft, gerbang 0,7 m, papan `AGEN SUKAMAJU` di pagar kiri, ayam dijauhkan); `window.qcTrace()`; override kamera/cahaya still |
| `web/rick.js`, `cast.js`, `paint.js`, `motion.js` | **tidak diubah** (SHA-256 sama dengan base `32edcebe`) |

## Timeline (frame @30 fps)
- 10-166 jalan (3,82 m, 13 langkah, accel 14 f, decel 20 f) · 166-182 berhenti + settle · 182-228 putar 180° di tempat · 228-248 menggeleng (2 siklus) · 248-274 putar ke arah karung · 274-300 1 langkah ke P4 · 300-310 putar ke profile · 310 cut ke shot 2 · 316-340 kontak tangan Dontol kecil di karung #4 · 320-350 kontak Pak Darma di karung #6 · 346 tangan Dontol kecil lepas.

## Cara render ulang
```bash
# dari folder ini; butuh node >= 22, playwright + chromium, ffmpeg, python3 + numpy + PIL
node tools/render.mjs "$PWD/web" still  out/stills "motion-walk-profile,motion-view-three-quarter,motion-view-profile,motion-view-back,motion-view-front,motion-view-three-quarter-back,motion-contact-sack,motion-contact-pakdarma,motion-fence-kids,motion-wide-yard,env-office-parcels,env-office-wide" 0.95 1080 1920 2
RESUME=1 node tools/render.mjs "$PWD/web" frames out/frames "0-359" 1 0.92 1080 1920 0
ffmpeg -y -v error -framerate 30 -i out/frames/f%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 17 -preset slow -movflags +faststart out/fiksi-motion-proof-12s-1080x1920.mp4
python3 ../episode/proof-environment/qa/qa_motion.py out/fiksi-motion-proof-12s-1080x1920.mp4
```
Di VM tanpa pustaka sistem: jalankan lewat wrapper `env-sysroot/run.sh` (LD_LIBRARY_PATH + FONTCONFIG_FILE) seperti waktu proof dibuat. `window.qcTrace()` di halaman memberi jejak per frame (posisi, heading, delta/view, gait, bob, target tangan).

## Keterbatasan
Lihat `episode/proof-motion-foundation/REPORT.md` bagian 9 (gate `qa_motion.py` 2 FAIL, frame morph abu-abu saat crossfade, tangan diselesaikan di proyeksi layar, tanpa IK siku, multi-view 4 karakter, self-QC).
