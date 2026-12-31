# SELF-QC (implementer) — BUKAN verdict verifier independen

Status gate resmi tetap **UNVERIFIED** sampai verifier fresh independen yang
bisa melihat bukti memberi verdict. Percobaan memanggil agent verifier fresh
terpisah (`researcher-web`, tidak menulis kode) gagal karena agent itu tidak
punya akses ke file lokal workspace; ia mengembalikan UNVERIFIED untuk Gate
A/B/C. Itu dicatat sebagai BLOCKED, bukan PASS.

## Dua batch perbaikan terfokus (sesuai batas maksimal 2 batch)
Batch 1:
- Perbaikan engsel laptop (`props.build_laptop`): rotasi tutup sebelumnya
  menjatuhkan layar ke bawah; sekarang `rot_x(-lid_angle)` mengangkat tutup,
  layar + baris data menghadap depan.
- Komposisi C3: kamera buku lebih dekat, Dimas dipindah ke sisi meja; kamera
  laptop dipindah ke depan layar; Dontol dipindah ke sisi paket.
- Kontak tangan: target tangan Bu Sari/Raka/Dontol/Dimas ke meja, buku,
  laptop, dan paket dirapatkan; pulpen dipertebal.
- Kekayaan dunia: tanaman pot, jam dinding, kertas + pulpen di meja, gambar
  dinding (kantor); pohon, awan sore, jalan tanah (kampung); jam, poster,
  tumpukan paket (agen).
- Karakter/rendering: catchlight mata, cuff lengan baju, specular Blinn,
  ambient dinaikkan.
Batch 2:
- Kamera C3 shot 3 dinaikkan agar label di atas paket terlihat; label
  diperbesar 1.12x; efek glow tidak lagi menutupi label (sebelumnya kotak
  glow menutup kertas label sehingga label tampak gelap).
- Hasil: crop f38 menunjukkan label putih dengan header oranye, kode bar
  hitam, dan garis teks terbaca di atas paket; f32 label terbang dari tangan;
  f44 paket terangkat.

## Yang benar-benar diinspeksi (mata implementer) setelah batch 1–2
- `gate-a/turntable/sheet-dontol.png`, `sheet-nadia.png`: 6 sudut per
  karakter; volume konsisten di semua sudut; wajah/kacamata/rambut mengikuti
  rotasi kepala; tidak ada siluet runtuh garis.
- `gate-a/sheet-rig-motion.png`: 8 pose berbeda (idle, bicara, menoleh, jalan
  samping, jalan 3/4, duduk, jangkau+genggam, bawa+lepas); lengan IK mencapai
  paket; paket mengikuti tangan.
- `gate-b/b1-office.png`, `b2-yard.png`, `b3-counter.png`: dunia lebih berisi;
  karakter berada di depan pagar (b2) sehingga tidak terhalang; skala pintu
  2,1 m / pagar 1,10 m terbaca.
- `gate-c/sheet-c1-office.png`: 3 karakter, dolly-in, mulut/gestur bergerak.
- `gate-c/sheet-c2-journey.png`: motor + rider, roda berjari, wipe f28–f30,
  tiba di agen; pohon/awan menambah kedalaman.
- `gate-c/sheet-c3-props.png`: buku dibuka + halaman berputar (f00–f12),
  laptop dibuka + layar baris data menyala (f16–f31), label terbang dan
  menempel di paket (f32–f38), paket terangkat (f44).

## Cacat / kekurangan yang masih ada
1. Tangan ke buku/label masih perkiraan; ibu jari kadang sedikit menempel
   atau melayang 1–2 cm dari objek.
2. C1: pulpen Raka/Bu Sari kecil dan kurang jelas di 480×270.
3. Dunia masih flat-shaded low-poly prosedural dengan tekstur terbatas;
   belum sekaya tekstur hand-painted referensi Ricks Clips. Belum ada
   bayangan cast penuh (hanya contact blob) atau DOF.
4. Ekspresi wajah sederhana (mulut/alis/kelopak); belum 14 ekspresi.
5. Animasi diinspeksi lewat contact sheet + frame terpilih, bukan playback
   penuh; foot-slide belum diukur numerik.
6. Audio tidak dinilai (tugas visual; VO tidak dikerjakan ulang).
7. Gate A/B/C verdict independen belum ada (BLOCKED).

## Status ringkas
| Item | Status |
|---|---|
| Skill direvisi konsisten (rebuild menggantikan billboard) | PASS (self-QC + integrity 5/5) |
| Engine 3D volumetrik diimplementasikan | PASS (kode + render nyata) |
| Proof dirender ulang setelah 2 batch | PASS (self-QC, file + manifest) |
| Gate A/B/C verdict verifier fresh | UNVERIFIED / BLOCKED |
| Kualitas visual setara target Ricks Clips | BELUM (cacat 1–6) |
