# QC anim-v2 (Tahap 5)

File: anim-v2.mp4 (720 MB, h264 1280x720 30fps, 20014 frame, 667,13 dtk, tanpa subtitle/watermark/VO/SFX)
Render GitHub run 51784530253: 89/89 chunk sukses, merge animation sukses.
Still pra-render Gate 5: run 51781907346 16/16, putaran 2 run 51782867408 16/16 di qc-anim-v2/gate5-stills-r2/.

## Akting per frasa (perbaikan dari anim-v1)
- 233 frasa VO (kalimat/klausa, maks 4,4 dtk), scene still v22 berganti per frasa: pose/ekspresi/item berganti antar segmen, bukan 9 blok statis.
- Mulut pembicara buka/tutup sinkron energi kata VO rakitan v3 per frame (RMS per frame di anim.ts ENERGY), gestur bob/tilt mengikuti energi; pendengar sway + menoleh bergantian tiap frasa.
- Reaksi pendengar tepat 17 kata pemicu (ketawa, bodoh, 380, 750, Jumat, Lama, ganti, 430, ditutup, Cocok, 810, tetap, Maaf, kosong).
- Close-up item/data sebagai shot terpisah: layar 380 (seg 9/43/65), layar 810 (seg 66/78), buku agen halaman 01/02 (seg 35/53/54/55), ponsel close (seg 44/47), label tempel (seg 52), catatan (seg 59), pulpen ketuk (seg 4/12/67).
- Kamera: creep 0,15%/frame maks 60 frame, glide smootherstep 24 frame antar framing satu set, cut hanya pindah lokasi/set. Framing 1,14x lebih lebar dari still supaya kepala/teks tidak kepotong creep.
- Layar 810 hanya tampil sesudah reveal (seg 66+); sebelum itu layar 380/blank.

## QC terukur file full
- Audit 0,1 dtk: 6671 bin, 0 black, 0 frozen span, diff median 6,38. Beda besar antar bin = pergantian frasa/glide terencana (233 frasa).
- Verifier fresh putaran 2 (16 still): colour day 7,5-8, golden 8, interior-malam 6-6,5, lighting 6,5-8, ink 7,5-8, textures 7-8, composition 7-8 kecuali 2 still (6,5 dan 6) yang frasanya sudah diganti scene sesudahnya (seg 43 -> nadia-pulpen-laptop, seg 55 -> buku-agen-halaman-01) dan terverifikasi di frame file full f-319.5/f-412.0. Characters/depth setara Bridge CAS di 14/16, 2 di bawah adalah still seg 55 lama yang sudah diganti.
- Sisa temuan minor verifier yang tidak menggagalkan skor: pointer menutup sebagian angka 3 di papan 380 satu frame, kap lampu menutup teks INFO, wajah extra tepi frame satu frasa. Dicatat apa adanya.

## Progres render asli
- Still r1 16/16, still r2 16/16, render v2 awal dibatalkan di 17/89 (temuan verifier), render berikutnya dibatalkan di 48/89 (fix komposisi seg 43/55), render final 89/89 + merge sukses.
