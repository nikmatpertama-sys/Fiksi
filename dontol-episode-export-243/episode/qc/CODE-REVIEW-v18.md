# Code review v18 — perbaikan keluhan visual Dontol2

Lingkup: `toon.ts`, `cast.ts`, `world.ts`, `action-events.json` (salinan episode +
remotion-project identik), `render-request.json`. Branch
`validation/dontol-rick-clips-dadcda38`. Tidak ada perubahan pada `script/SCRIPT.md`
(sha256 `c5c31e93…bec4`) maupun `script/script-lock.json` (sha256 `2b67cc59…ddb36`).

## Akar masalah dan perbaikan v18

| # | Keluhan / temuan | Penyebab di kode v17 | Perbaikan v18 |
|---|---|---|---|
| 1 | Karakter gepeng seperti garis saat menoleh | `world.ts` memutar kartu billboard `rotation.y = b.ry + yawOff` sampai ±1,02 rad lalu menutupinya dengan `scale.x = 1/cos(yaw)` maks 1,32; siluet tetap terkompresi `cos(yaw)` | Putaran kartu dibatasi ±0,32 rad (kompensasi maks 1,06). Bila `|yawOff| > 0,38` dan aktor bukan duduk/jongkok, `world.ts` mengganti tekstur ke **profil samping `bodySide`** (cache `profileTex`, 420×700) dan mirror lewat `scale.x` tanda `yawOff`. Tidak ada lagi kartu diputar miring > 18°. Duduk/jongkok tetap depan dengan yaw kecil. |
| 2 | Terlalu banyak zoom/pan kamera | `world.ts` `framing()` menjalankan creep zoom 0,15%/frame siklus 90 frame + goyang sinus; kamera director aktif di **249/250 aksi** (266 segmen termasuk camAlt), glide 24 frame yang belum selesai di `contact_frame` (u=0,67 saat sampai), plus push-in 3,5% per aksi | Kamera default **statis** di framing still (1,14× lebih lebar). Creep zoom, goyang sinus, push-in per aksi dihapus. Kamera director hanya untuk aksi berinformasi visual (`camera`, `establishing`, `camAlt`, `gripDots`, `handTo*`, `propTo`): **45 aksi / 62 segmen** (−76,7% segmen). Glide 18 frame **selesai tepat di awal kunci**, kembali ke framing still 18 frame sesudah kunci. |
| 3 | Perpindahan lokasi membingungkan | Hanya dua cut naskah (V007, V013) punya fade; cut lain (motor→rumah, rumah→agen, agen→teras, teras→rapat, rapat→sebulan) pindah still langsung | `world.ts` menambah **dip-hitam 8 frame** di setiap cut yang mengganti lokasi (`LOC`) atau nama scene still, memakai `contractStillAt(t)` untuk menemukan frame cut; fade naskah V007/V013 dipertahankan. Establishing wide tetap dipakai di awal lokasi (A145/A172/A179/A228) karena `prim=establishing` tetap memakai kamera director. |
| 4 | Jalan menyamping/motor kurang natural | Aktor front-view berjalan memakai kartu depan `stroll` dengan yaw 0,3 rad; naik motor tetap memakai kartu depan `stroll` | `cast.ts` `walkTex` menerima `sideMode`; `world.ts` memilih **side march** untuk jalan dengan `|dx| > 0,55 m` (fase anti-selip `travelled/(1,6×skala)`), **side ride** untuk motor (lutut menekuk ke pijakan, tangan ke stang), selain itu front stroll dengan yaw maks 0,26. Roda motor tetap berputar `travelled/0,3` (v16). `layerPose` ayunan lengan/kaki jalan diperkuat (0,075/0,045 rad). |
| 5 | Tangan/label tidak kontak (A161) | `propTo` label `[2.64,-0.16,0.9]` menaruh label di z=0,0 (1,7 m di depan Dimas, dekat kamera → terpotong di tepi bawah frame); target tangan `handTo*To` z=-0,18 dan `attachOff` z=+0,16 juga di depan paket | `action-events.json` A161 (dua salinan identik, sha256 `13e407e0…c72`): `propTo [2.52,-0.14,0.48]`, `handToLTo [-0.40,0.92,-0.42]`, `handToRTo [-0.02,0.90,-0.42]`, `attachOff [-0.15,0.04,-0.02]` → titik tempel = muka paket warga (hw `(-0.42,0.88,-0.57)` + muka z≈-0,42); sesudah `attachUntil` label berhenti tepat di titik yang sama. |
| 6 | Gerak tangan/prop prioritas lain | Data audit v17 menandai 8 aksi gripDots + 2 handToProp | Kamera close-up untuk aksi-aksi itu kini tiba **sebelum** `contact_frame` (glide selesai di awal kunci). Aksi lain: lihat `COLLISION-GRIP-AUDIT-v18.md` dan `RESIDUAL-RISK-v18.md` untuk status per aksi. |

## Catatan desain / batasan yang tidak diklaim

- Tetap **2.5D layered cutout**, bukan rig 3D. Profil samping adalah gambar `bodySide`
  yang ditukar (bukan morph/rig); perpindahan depan→profil terjadi saat |yaw| melewati
  0,38 rad (ambang diskret, bisa terlihat sebagai swap 1 frame pada menoleh cepat).
- Aktor duduk/jongkok tidak punya mode side `bodySide`, jadi tidak di-swap ke profil;
  yaw-nya dibatasi 0,32 rad + kompensasi 1,06 sehingga tidak memipih.
- Kamera statis memakai framing still yang sudah dikomposisi Gate 3 (wide 1,14×);
  aksi kontak dekat tetap memakai framing close-up director.
- `A161` diubah di data `action-events.json` (bukan script/dialog); hash kedua salinan
  sama. Kontrak `script_sha256` tidak berubah.
- Semua status visual final ada di `qc-anim-v18/VERIFIER-ANIMATIC-v18.md` (self-QC,
  bukan verifier independen).
