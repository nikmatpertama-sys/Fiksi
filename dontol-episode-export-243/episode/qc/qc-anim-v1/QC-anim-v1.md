# QC anim-v1 (Tahap 5) — BELUM LOLOS Gate 5

File: `anim-v1.mp4` (859 MB, h264, 1280x720, 30 fps, 20014 frame, 667,13 dtk)
Render: GitHub run 51772065379, 89/89 chunk selesai, merge animation sukses.
Still pra-render Gate 5: run 51770821425, 16/16, di `qc-anim-v1/gate5-stills/`.

## Lolos terukur
- Frame persis 20014, durasi cocok VO rakitan v3 666,6 dtk + ekor 0,5 dtk.
- Audit 0,1 dtk (fps=10): tidak ada freeze >=0,13 dtk, tidak ada black frame.
- Cut hanya di pindah lokasi: ~101,8 / 179,9 / 275,7 / 366,5 / 434,7 / 456,6 dtk dst, sesuai blok segmen VO.
- Kamera creep+glide kontinu, tidak ada hold statis.
- Karakter bob/sway kontinu fase beda, tidak ada diam total >3 dtk.

## Temuan belum nol (file DITAHAN, jangan kirim user sebagai final)
1. Pose/ekspresi statis per lokasi (9 blok scene dari still v22). Tidak ada akting per frasa VO: reaksi tepat kata pemicu, aksi item per frasa, dan perubahan pose antar segmen belum dibangun.
2. Mulut tidak sinkron kata; ekspresi wajah tetap dari still scene aktif.
3. Close-up item/data still v22 (buku, laptop, label, ponsel) tidak dipakai sebagai shot terpisah di timeline.

Perbaikan yang dibutuhkan: bangun timeline akting per segmen/frasa di `anim.ts`/`world.ts` (pose, ekspresi, mulut, item per segmen VO), render ulang GitHub sebagai anim-v2, QC ulang full. Itu pekerjaan besar terpisah, bukan fix kecil.

## Insiden render yang sudah dibenerin di repo (skill tidak diubah)
- Run still 51770614046 gagal 0/16: paket apt `libegl1-mesa` tidak ada di runner baru -> diganti `libegl1` (commit 77175aa).
- Run render 51771239444 dibatalkan: ffprobe baru mengeluarkan koma di akhir hitungan frame (`225,`), verifikasi chunk selalu gagal walau frame persis -> format ffprobe diganti di 3 script (commit 162c008).
