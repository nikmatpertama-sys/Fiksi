# STYLE MATCH REVIEW — Motion Foundation (Portrait Proof, SELF-QC)

- Branch: `rebuild/fiksi-threejs-motion-foundation-20270102` dari base `32edcebe81fde6bc6f111f0efae03077ce627eef`
- Proof: `scene-proof/fiksi-motion-proof-12s-1080x1920.mp4` (12,0 dtk, 30 fps, 360 frame, 1080x1920), `stills/*.png`, `scene-proof/contact-sheet.jpg`
- Status review: **SELF-QC / VISUAL GATE UNVERIFIED** — belum ada verifier independen; approval user belum ada.
- Engine: Three.js (bukan Blender/EEVEE).

## A. Identitas Style Kit (dijaga)
| Kriteria | Bukti | Status |
|---|---|---|
| Karakter tetap ilustrasi 2D, kepala putih bulat, outline cokelat tua tebal | Semua still `motion-view-*`, `motion-contact-sack.png`, `motion-walk-profile.png` | PASS (self-QC) |
| Proporsi & ciri tokoh konsisten (Dontol kecil: rambut cokelat, kemeja putih, dasi merah, celana biru; Pak Darma: topi jerami pita merah, kumis, overall; kidA rambut hitam, kidB kuncir merah) | `motion-view-*`, `motion-contact-pakdarma.png`, `motion-fence-kids.png` | PASS (self-QC) |
| Tidak diubah jadi model 3D/chibi/mascot/low-poly | `web/rick.js`, `cast.js`, `paint.js`, `motion.js` hash sama dengan base; view baru digambar 2D kanvas | PASS |
| Wajah putih murni (kartu unlit, `fog:false`, `toneMapped:false`) | still & frame | PASS |
| Environment & properti 3D toon + outline | `motion-wide-yard.png`, `motion-contact-sack.png`, `env-office-parcels.png` | PASS |

## B. Kriteria multi-arah 2D (bagian 4A prompt)
| Kriteria | Bukti | Status |
|---|---|---|
| Front, 3/4, profile, back dibuat additive (bukan memutar kartu depan) | 5 view di `web/views.js`; still `motion-view-front`, `motion-view-three-quarter`, `motion-view-profile`, `motion-view-back`, `motion-view-three-quarter-back` | PASS (self-QC) |
| Bahasa visual konsisten per view (siluet kepala, rambut/topi, baju, outline, warna, skala) | perbandingan 5 still; `stills/motion-view-*.png` | PASS (self-QC) |
| Pemilihan view dari heading relatif kamera, perpindahan halus, tidak berkedip | `view_weight` 45 derajat per view; crossfade hanya di jendela +-5 derajat sekitar sudut tengah; 39/360 frame blend; delta maks 10,1 derajat/frame tanpa cut; **tetapi** 1 frame morph abu-abu saat putar cepat (f78, f200, f265) dan wajah ganda 2-3 frame saat jalan lambat (f64-66) | PASS dengan catatan |
| Reusable untuk cast Fiksi; sebut siapa didukung | `MULTIVIEW = ['dontolkecil','pakdarma','kidA','kidB']`; karakter lain fallback kartu depan `rick.js` | PASS (terbatas 4 karakter) |

## C. Locomotion (bagian 4B)
| Kriteria | Bukti | Status |
|---|---|---|
| Perpindahan posisi nyata di ruang 3D (bukan kamera saja) | jalur Catmull-Rom 3,82 m; posisi per frame di `qa/motion-trace.json` | PASS |
| Siklus langkah kontinu: ganti kaki, ayunan lengan, bob, kepala | 13 langkah fase jalan; `gait L/R`, `swing`, `bob` di trace | PASS (self-QC) |
| Foot planting (kaki tanam tidak meluncur) | `slideMax = 0.0`, `slideEvents = 0`; 442 sampel stance, 278 sampel swing; 47 frame terakhir kedua kaki tanam | PASS |
| Panjang langkah & kecepatan konsisten; tanpa kaki melayang/menembus lantai | langkah 0,36 m; lift maks 0,075 m; vmax 0,824 m/s; tumit/kaki digambar di lantai (origin y=0) | PASS (self-QC) |
| Mulai/berhenti/belok punya akselerasi-deselerasi; settle wajar tanpa wiggle | accel 14 f, decel 20 f, settle `exp(-t*7.5)` 44 f, lalu diam; menggeleng hanya 20 f (f228-248) | PASS |
| Heading sesuai lintasan; view 2D saat berbelok | heading = tangen lintasan; 3 putaran (180 di tempat, 60 ke karung, 36 ke profile), view mengikuti | PASS |
| Skala karakter vs properti konsisten | `s` konstan (0,95 / 1,0 / 0,92); tinggi Dontol kecil 1,28 m vs karung 0,95 m + leher | PASS (self-QC) |

## D. Interaksi fisik (bagian 4C)
| Kriteria | Bukti | Status |
|---|---|---|
| Tangan mencapai & menempel titik kontak objek | `kidHandTarget` f310-346, kontak f316-340 (25 f); `pdHandTarget` f308-359, kontak f320-350 (31 f); rasio radius permukaan 1,000 | PASS (self-QC) |
| Sinkron posisi tangan, lengan, badan | lengan digambar dari bahu ke titik tangan tiap frame; badan condong kecil saat menjangkau | PASS (self-QC) |
| Objek tidak teleport/melayang/berubah ukuran | karung statis; `SACKS` tetap; tidak ada scale/posisi berubah | PASS |
| Occlusion 3D di depan 2D; bayangan kontak mengikuti | shot 2: pagar piket di depan kaki/badan bawah anak-anak, anak-anak di balik pagar, kedua tangan yang menepuk tampak di atas kepala mereka; blob + cast shadow tiap frame | PASS (self-QC) |
| Tidak ada aksi baru yang mengubah cerita; label motion test | semua aksi = Beat 2 naskah (menghitung/menepuk karung, menggeleng, anak menonton); tidak ada naskah diubah; label `isolated motion test` di `story.js` & laporan | PASS |

## E. Environment P1 (bagian 5)
| Kriteria | Bukti | Status |
|---|---|---|
| Kardus terbaca kardus/paket | `env-office-parcels.png` (tekstur kraft + label `PAKET AGN-SKM-02`) | PASS (self-QC) |
| Karung menggembung berlipat (bukan kotak) | `motion-contact-sack.png`, `motion-wide-yard.png` (lathe + lipatan + tali + label `PADI SUKAMAJU`) | PASS (self-QC) |
| Keranjang anyam meyakinkan | `stills/motion-view-profile.png` (kanan bawah), `motion-wide-yard.png` | PASS (self-QC) |
| Material/cahaya/bayangan membaik; signage terbaca | `env-office-wide.png`, `motion-fence-kids.png` | PASS (self-QC) |
| Tanpa clutter acak | keranjang 3, ayam dijauhkan dari jalur kamera | PASS (self-QC) |

## F. Framing / komposisi Portrait 9:16
| Shot | Isi | Status |
|---|---|---|
| f0 | Di luar pagar: piket + tiang gerbang di depan, Dontol kecil di jalan, rumah + 5 karung di belakang | PASS (self-QC) |
| f22-66 | Masuk celah gerbang; anak 3/4 -> profile; pagar/tiang menyapu foreground; keranjang foreground di bawah frame | PASS (self-QC) |
| f92-150 | Anak 3/4-belakang -> belakang menjauh ke arah karung; kamera mengikuti | PASS (self-QC) |
| f166-248 | Berhenti + settle, putar 180 (profile di tengah), front + menggeleng; rumah/karung latar | PASS (self-QC) |
| f274-309 | Langkah ke karung, putar ke profile menghadap kanan; karung #4 dan #5 di kanan | PASS (self-QC) |
| f310-359 | Cut: kamera y 2,55 dari luar pagar; Dontol kecil kiri (pat karung #4), anak-anak di balik piket (kepala di bawah garis kontak), Pak Darma kanan (pat karung #6); 1 cut direncanakan | PASS (self-QC) |

## G. Keterbatasan & belum diverifikasi
- `qa_motion.py` 2 FAIL (moving area 29,69%; composition change 5,98 dtk) + pull-back LOW — gate episode penuh, bukan gate proof satu beat.
- Crossfade view menyisakan 1 frame morph abu-abu (f78, f200, f265) dan 2-3 frame wajah ganda (f64-66).
- Kontak tangan diselesaikan di layar dengan slab billboard (6-7 cm di depan titik kontak untuk Dontol kecil; 0-1,5 cm Pak Darma); tidak ada IK siku; tidak ada occlusion 3D yang memotong tangan.
- Multi-view hanya 4 karakter. Kantor hanya 2 still. Latar hidup minim.
- Independent visual verification: belum. User approval: belum. Pemutaran penuh MP4 oleh manusia: belum.

## H. Rekomendasi
1. User memutar MP4 penuh + membuka `REVIEW-INDEX.html`, lalu approve atau minta revisi (framing shot 2, panjang shot, gaya crossfade).
2. Perluas `views.js` ke karakter lain sebelum episode penuh.
3. Pertimbangkan wipe/feather atau crossfade adaptif untuk menghilangkan frame morph abu-abu.
