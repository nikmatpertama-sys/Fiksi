# Code review animasi Dontol2 v17 (branch validasi)

Lingkup: `toon.ts`, `cast.ts`, `world.ts`, `build.ts`, `PhonePov.tsx`,
`Bridge.tsx`, `action-events.json`, SFX generator/audit, dan penjaga final.
Fokus pada akar masalah visual yang dilaporkan.

## Akar masalah & perbaikan

| # | Temuan (root cause) | Perbaikan |
|---|---|---|
| 1 | V029 ponsel hanya kartu kecil di dada Dontol (`world.ts` still 57 / `d2Phone`), penonton membaca sambil menebak latar | `PhonePov.tsx` overlay layar penuh (v16), layout dirapikan di `9488bdf2`. |
| 2 | Kartu karakter yaw-only: saat `rotY` besar lebar kartu menyusut `cos(yaw)` (terlihat memipih) | Kompensasi `scale.x = 1/cos(yaw)` maks 1,32 (v16 `world.ts`). Berlaku juga untuk anak layer karena mewarisi skala induk. |
| 3 | Jalan hanya translasi kartu; motor meluncur tanpa roda berputar; ekspresi beku | Bob+lean langkah, roda berputar `travelled/0,3`, kedip periodik (v16). |
| 4 | Karakter satu kartu billboard datar: tidak ada pemisahan kepala/tubuh/lengan/kaki/rambut/wajah dan tidak ada kedalaman | v17: `FrontOpts.parts` menggambar tiap bagian terpisah dalam ruang desain 600×1000 yang sama; `cast.ts` membuat 5 plane anak (`legs, arms, head, hair, face`) + torso sebagai kartu utama. Tiap layer punya pivot (`layerPivots`: dagu/bahu/pinggul), offset z kecil (kedalaman), tekstur sendiri, dan gerak halus per frame (`layerPose`). Tetap 2.5D layered cutout, **bukan rig 3D**. |
| 5 | SFX kandidat v16 dibuat lepas dari `contact_frame` (132 event longgar; hanya 36/250 aksi cocok ≤0,20 dtk) | v17 `tools/sfx_gate6_rebuild.py` mengklasifikasi 250 aksi (129 berbunyi, 121 senyap wajar) dan menjadwalkan 275 foley tepat di `contact_frame` (atau langkah rhythm yang salah satunya di `contact_frame`). Ambience tidak disentuh, tanpa musik. |
| 6 | Audit SFX hanya membandingkan timestamp | `tools/sfx_audit_v17.py` men-decode OGG nyata, mendeteksi onset dari envelope RMS 5 ms: 129/129 aksi lolos, lag median 3,3 ms, maks 31,7 ms (≤1 frame). Uji dengar tetap belum bisa. |
| 7 | Tidak ada audit sistematis 250 aksi | `tools/collision_grip_audit.py`: 52 scene / 250 aksi, 8 invariant, 0 pelanggaran, 0 ID duplikat, 38 aksi ditandai risiko sisa untuk cek frame. |
| 8 | Layer cache bisa meledak memori di worker chunk | Cache bundle per aktor dibatasi 20 pose (buang 6 terlama + `dispose()`), resolusi layer 420×700 (cukup untuk animatic 640×360). |

## Catatan desain / batasan yang tidak diubah

- `bodySide` (karakter tampak samping) tetap satu kartu; layer 2.5D hanya untuk
  aktor front-view. Karakter samping sudah berupa profil sehingga tidak memipih
  saat berjalan (mirror via `scale.x`).
- Pivot layer dihitung dari pose dasar scene (`sp.mode`). Saat aksi mengubah mode
  (mis. berdiri→duduk) tekstur memakai pose baru, tetapi pivot layer tetap pose
  dasar; gerak layer hanya ±0,05 rad sehingga selisihnya tidak terlihat. Batasan
  ini dicatat, bukan disembunyikan.
- `handWorldOf` (attach prop) memakai offset kamera 0,09 m vs `handWorld` 0,05 m;
  perbedaan 4 cm ini membuat prop tergenggam sedikit di depan titik tangan dan
  sengaja tidak diubah agar kontak genggam tidak mundur ke dalam telapak.
- Kedip di `world.ts` memakai perioda tetap per aktor (bukan acak per shot);
  cukup untuk menghilangkan wajah beku, bukan animasi kelopak halus.
- SFX disintesis dari kategori verb/target, bukan rekaman foley nyata; karakter
  bunyi generik (thud, paper, click, clink, engine). Uji dengar manusia belum ada.
- Kolisi mesh per frame tidak bisa dibuktikan dari data saja; audit frame
  dilakukan pada frame bukti animatic, sisanya kebutuhan verifier independen.
