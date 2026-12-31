# SELF-QC (implementer) — BUKAN verdict verifier independen

Semua status di sini `SELF-QC`; verdict gate resmi tetap `UNVERIFIED` sampai
verifier fresh independen memeriksa bukti di folder ini.

## Yang benar-benar diinspeksi (mata implementer)
- `gate-a/turntable/sheet-dontol.png`, `sheet-nadia.png`: 6 sudut per karakter.
  - Terlihat: kepala/torso/lengan/kaki bervolume di depan, 3/4, samping,
    3/4 belakang, belakang; tidak ada siluet runtuh garis; wajah (mata, alis,
    mulut, kacamata Nadia) mengikuti rotasi kepala; rambut panjang Nadia
    konsisten; proporsi konsisten.
- `gate-a/sheet-rig-motion.png` (8 frame contoh dari 64): idle, bicara,
  menoleh, jalan samping, jalan 3/4, duduk, jangkau+genggam, bawa+lepas.
  - Terlihat: pose berbeda per aksi; lengan IK mencapai paket; paket diangkat
    mengikuti tangan; duduk dengan lutut menekuk.
  - **Belum diverifikasi**: kelancaran antar-frame seluruh 64 frame (hanya
    sampel tiap 8 frame); kemungkinan kaki meluncur sebagian di segmen jalan
    belum diukur.
- `gate-b/b1-office.png`, `b2-yard.png`, `b3-counter.png`.
  - Terlihat: meja/kursi/layar presentasi/jendela/pintu 2,1 m (kantor);
    rumah/teras/karung/pagar 1,10 m (kampung); loket/rak paket/papan
    nama/lampu (agen); karakter dan prop punya kontak dengan lantai.
  - Catatan: pagar di b2 sebagian menutupi karakter di belakangnya (masih
    terbaca sebagai bukti skala).
- `gate-c/sheet-c1-office.png`: 3 karakter duduk/berdiri, layar presentasi
  batang, dolly-in terbaca dari frame f00→f36, mulut bergerak, Raka menunjuk.
- `gate-c/sheet-c2-journey.png`: motor + rider di jalan kampung, roda berjari
  terlihat, wipe panel f28→f30, tiba di agen dengan motor terparkir.
- `gate-c/sheet-c3-props.png`: buku dibuka + halaman berputar (f00–f12),
  laptop dibuka + layar menyala (f16–f31), label terbang ke paket lalu paket
  terangkat (f32–f44).

## Cacat / kekurangan yang saya temukan sendiri
1. **C3 shot 2**: layar laptop dengan baris data tidak terbaca jelas dari
   sudut kamera; tutup terlihat gelap/miring. Perlu sudut kamera lebih ke
   depan layar atau pencahayaan emissive lebih besar.
2. **C3 shot 1 & 3**: posisi tangan terhadap buku/label masih perkiraan; pada
   beberapa frame ibu jari bisa tampak sedikit di atas objek.
3. **C1**: pulpen Raka sangat tipis dan hampir tidak terbaca di 480×270;
   kontak tangan ke meja Bu Sari belum presisi.
4. **Dunia**: masih flat-shaded prosedural, belum bertekstur hand-painted
   kaya; belum ada bayangan cast penuh (hanya contact blob), DOF, atau efek
   cahaya volumetrik. Belum setara kekayaan visual Ricks Clips.
5. **Karakter**: gaya low-poly sederhana; wajah terbaca tetapi belum sekaya
   ekspresi target (hanya mulut/alis/kelopak).
6. **Animasi**: walk cycle diuji lewat sampel, bukan playback penuh; belum
   ada analisis foot-slide numerik.
7. **Audio**: tidak dinilai (tugas visual; VO tidak dikerjakan ulang).

## Status ringkas
| Item | Status |
|---|---|
| Skill direvisi konsisten (rebuild menggantikan billboard) | PASS (self-QC + integrity 5/5) |
| Engine 3D volumetrik diimplementasikan | PASS (kode + render nyata) |
| Proof dirender (turntable, klip, still, scene) | PASS (file ada, SHA di manifest) |
| Gate A/B/C verdict verifier fresh | UNVERIFIED (verifier tidak tersedia) |
| Kualitas visual setara target Ricks Clips | BELUM (cacat 1–6 di atas) |
