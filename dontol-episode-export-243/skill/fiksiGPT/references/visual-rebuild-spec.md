# Spesifikasi Rebuild Visual (Ricks Clips / Stikilat) — mode `--rebuild-visual`

Dokumen ini adalah spesifikasi aktif untuk mode **FULL VISUAL REBUILD**.
Berlaku bila user menulis `cf <episode> --rebuild-visual`, atau frasa
"rombak visual", "buat ulang seluruh adegan", "render ulang dari nol".

## 1. Prinsip

- `SCRIPT.md` + `script-lock.json` adalah satu-satunya sumber cerita. Jangan
  menulis ulang, memperpendek, mengubah urutan, atau mengarang kejadian.
- Rebuild = bangun ulang dari nol: karakter, rig, prop, set, staging, shot,
  gerak, kamera, transisi. **Resume normal dioverride.**
- Aset/desain/rig/data visual lama disimpan sebagai arsip, bukan fondasi.
- VO/audio/subtitle tidak dikerjakan ulang pada tugas visual ini.

## 2. Arsitektur baru (modular, direktori berversi terpisah)

| Komponen | Tanggung jawab |
|---|---|
| `characters/` | Definisi + mesh 3D orisinal: kepala, wajah, rambut/penutup kepala, torso, bahu, lengan, siku, pergelangan, tangan, panggul, paha, lutut, betis, kaki, aksesori. |
| `rig/` | Hierarki sendi, IK dua-bone, grip point, kontrol ekspresi, facing/pose depan-3/4-samping-belakang. |
| `animation/` | Locomotion (jalan, lari, duduk, bangkit, berbalik), gesture, weight shift, body mechanics, action state, timing. |
| `props/` | Model 3D + state prop, pivot/engsel/rel, grip, kontak, collision sederhana. |
| `sets/` | Lokasi 3D dari naskah: geometri, material, tekstur, cahaya, bayangan, depth, skala. |
| `shots/` | Shot list, blocking, FOV, kamera, dolly/tracking, cut, transisi. |
| `episode/` | Peta visual baru, timeline, runtime event, scene sequence, evidence, QC. |

Implementasi proof yang sudah ada di repo:
`dontol-episode-export-243/rebuild/ricksclips-engine/` (rasterizer 3D NumPy +
rig + karakter + prop + set + sinematografi + `render_proofs.py`). Bukti hasil
render: `dontol-episode-export-243/episode/rebuild-proof/`.

## 3. Persyaratan karakter & rig

- Kepala, torso, bahu, lengan, siku, pergelangan, tangan, panggul, paha,
  lutut, betis, kaki, aksesori = bagian 3D bervolume.
- Rig hierarkis/skeletal; orientasi depan, 3/4, samping, belakang benar.
- Wajah mengikuti rotasi kepala, bukan tekstur depan yang dipaksa dari samping.
- Bentuk, proporsi, pakaian, rambut, warna, ciri dirancang ulang orisinal dari
  naskah; tidak menyalin karakter/karya Ricks Clips.
- Gerak dari sendi, weight shift, langkah, kontak kaki, gerak kepala/tangan,
  follow-through; bukan mouth swap / camera move / pose per frasa.
- Tangan memegang objek dengan grip/IK yang masuk akal; objek mengikuti tangan
  saat diangkat dan kembali grounded saat dilepas.
- Konsisten dari semua sudut dan ukuran shot. Billboard/satu bidang datar
  dilarang sebagai seluruh tubuh.

## 4. Properti & set

- Properti penting = objek terpisah interaktif; bagian yang membuka/menutup/
  berputar/bergeser punya pivot/engsel/rel dan mesh terpisah (buku, laptop,
  label paket, rak, roda motor).
- Set 3D punya geometri/depth, tekstur/material, sumber cahaya terlihat,
  foreground/midground/background, skala nyata (pintu 2,1 m, pagar ~1,10 m).
- Motor: roda berputar, posisi rider, stang/grip, pijakan, gerak masuk akal.

## 5. Kamera & pementasan

- Shot plan sinematik: establishing, two/group shot, medium, close-up bukti/
  objek/emosi, tracking saat subjek bergerak, cutaway bila membantu cerita.
- Kamera bergerak karena subjek/aksi/emosi; tulis alasan naratif tiap gerak.
- Jangan: satu kamera statis untuk rentang panjang; zoom/pan/orbit dekoratif;
  satu wide yang sama untuk semua dialog; karakter kecil tenggelam; aktor
  terpotong karena fokus rata-rata; informasi penting (layar, buku, label,
  paket, wajah) terpotong; cut lokasi tanpa establishing/transisi.

## 6. Gate wajib sebelum full episode

### Gate A — Character/rig proof
- Turntable berurutan: depan, 3/4, samping, 3/4 belakang, belakang, depan
  (tokoh utama + minimal satu karakter pendukung).
- Klip animasi nyata: idle, bicara/ekspresi, menoleh, jalan samping, jalan 3/4,
  duduk/bangun, menjangkau, menggenggam, membawa, melepas prop.
- Inspeksi frame berurutan/playback.

### Gate B — World/prop proof
- Tiga lingkungan (ruang rapat kantor, rumah/halaman kampung, agen
  pengiriman) dengan depth, tekstur, cahaya, depth layering, skala, prop kontak.

### Gate C — Scene proof dari SCRIPT Dontol
1. Rapat kantor banyak karakter + dialog.
2. Perjalanan/berkendara motor + perpindahan lokasi.
3. Interaksi properti fisik: buku, laptop, paket, label, rak.

### Kriteria lulus
- Desain baru beda dari desain lama; konsisten antar-shot.
- Rotasi/sudut samping bervolume; tidak ada efek "2D dipaksa jadi 3D".
- Jalan/motor punya langkah/roda/kontak natural; tidak meluncur/clipping.
- Prop bergerak hanya karena aksi; tangan tepat; tidak tembus objek penting.
- Dunia berkedalaman, bertekstur, cahaya/bayangan/perspektif kohesif.
- Shot bervariasi dan termotivasi.
- Gerakan terlihat saat klip diputar.
- **Verifier fresh independen** (tidak menulis kode) memberi verdict, menyimpan
  bukti + daftar cacat. Implementer tidak mengisi PASS untuk karyanya sendiri.
  Tanpa verifier fresh: status gate `UNVERIFIED`/`BLOCKED`.

Maksimal dua batch perbaikan terfokus; bila masih gagal, tandai `BLOCKED`/
`FAIL` dengan bukti. Setelah Gate A/B/C PASS: **minta persetujuan visual user
pada proof sebelum animatic full episode** (approval audio bukan syarat).
Setelah disetujui: bangun ulang animatic seluruh episode, inspeksi independen,
lalu render final bila user setuju. Dilarang men-dispatch render full episode
sebelum gate tersebut.

## 7. Status yang harus dibedakan

`SKILL REVISED` · `ENGINE IMPLEMENTED` · `PROOF RENDERED` · `VISUAL GATE PASS`

## 8. Larangan & batasan

- Jangan ubah `SCRIPT.md`, `SCRIPT-BERSIH.md`, `script-lock.json`, VO,
  subtitle, file audio, master mix.
- Jangan edit source visual episode lama secara destruktif.
- Jangan pakai ElevenLabs/Gemini berbayar/layanan generatif berbayar tanpa
  persetujuan eksplisit user; koneksi akun bukan izin memakai kuota.
- Jangan klaim sudah membangun/menjalankan/menonton/meloloskan gate tanpa
  tindakan nyata.
- Jangan commit ke `main`; gunakan branch rebuild.
