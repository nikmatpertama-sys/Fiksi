# Failure clusters — baseline v12 (234 PASS / 16 FAIL, scene 41/52) → batch 1 v13

Baseline: `qc-anim-v12/VERIFIER-ANIMATIC.md` + `action-proof.csv`, commit
4542720e, run 51947112020, animatic 640x360 20014 frame. Scene-lock
rekonstruksi: `qc-anim-v12/scene-lock.json` (story.ts STILLS +
scene-sequence.json + action-events.json motion, tanpa mengubah visual).
Batch 1 hanya mengedit motion per-aksi FAIL di `action-events.json`
(kedua salinan identik: cas + episode) dan satu tweak `world.ts` ter-gate
prim `grip` (hanya A127). Kamera/framing/layout global tidak diubah;
perubahan kamera hanya segmen/fokus di dalam jendela aksi FAIL (dan segmen
simultan yang berbagi jendela), tercatat di `allowed-scene-changes.json`.
Scene bersih B01/B03/B07 tidak disentuh.

## RC-01 — hand_occlusion: aktor tertutup / kamera meninggalkan aksi
- Aksi: A066, A067 (S012/V012), A166 (S034/V034). Segmen simultan terkait:
  A068, A069 (PASS, S012), A164, A165 (PASS, S034).
- Bukti: Dontol kecil tertutup Pak Darma f4778–4866 (body persisten A065
  [2.7,0,0] menaruhnya segaris di belakang Pak Darma), kamera pindah ke
  Bu Lastri/anak pagar f4886–4967; Dontol mencatat agen absen, kamera ke
  buku/laptop f12250–12449.
- Akar: offset body persisten + pembagian segmen kamera simultan yang
  memotong jendela kontak; pulpen/buku A166 muncul terlambat (showAt/swapAt).
- Owner: motion data (body/cam segment/attach timing).
- Batch fix: A066/A067 body digeser ke depan-kiri Pak Darma, kamera rapat
  1.45, segmen menulis diperpanjang sampai f4905 (A068 f4906–4935,
  A069 f4936–4967 tetap tampil); A166 pulpen+buku tampil lebih awal,
  tangan menulis lebih besar, segmen kamera Dontol A165 diperpanjang
  f12171–12290 dan segmen teks buku/laptop sesudahnya dipadatkan tetap
  ±35 frame per halaman.
- Risiko regresi PASS: A065 (openBook, body awal), A068, A069, A164, A165,
  A170, A171 (body Dontol agen sama). Periksa ulang S012, S034 penuh.

## RC-02 — hand_occlusion: tangan Nadia di belakang laptop
- Aksi: A118 (S024/V024), A196 (S041/V041).
- Bukti: tangan mengetik tersembunyi belakang laptop/tepi meja
  f9042–9125; menekan tombol tidak terlihat f14501–14540.
- Akar: titik tangan kartu `dir both` berada di bidang kartu di belakang
  mesh laptop; tidak ada dirL/dirR eksplisit di sisi keyboard.
- Owner: motion data (jalur tangan lokal, bukan kamera global).
- Batch fix: dirL/dirR eksplisit lebar di kedua sisi keyboard dengan
  osilasi type/tap yang sudah ada, kamera aksi sedikit lebih rapat.
- Risiko regresi PASS: A119 (hold Dontol simultan), A121, A197/A198
  (layar presentasi). Periksa S024, S041.

## RC-03 — screen_text_safe_area: teks laptop terpotong rambut
- Aksi: A120 (S024/V024).
- Bukti: dua baris AGN-SKM-01/02 f9089–9125, kata "paket" terpotong
  rambut Nadia di kanan.
- Akar: fokus kamera close-up menaruh tepi kanan layar di bawah rambut.
- Owner: motion data (camOff/camDist lokal aksi kamera ini saja).
- Batch fix: camDist 0.72, camOff digeser sehingga laptop menjauhi rambut
  dan teks lebih besar; teks sumber tidak diubah.
- Risiko regresi PASS: A118/A119 (jendela sama), A121. Periksa S024.

## RC-04 — other: gaze frontal, bukan ke laptop
- Aksi: A125 (S026/V026).
- Bukti: Dontol kaget frontal menatap kamera f9674–9754, laptop di
  belakang kiri.
- Akar: rotY/look/head kurang tegas pada 640x360.
- Owner: motion data (gaze).
- Batch fix: rotY/look/head dipertegas ke arah laptop, tangan kiri
  menunjuk sisi laptop, kamera aksi lebih rapat.
- Risiko regresi PASS: A124 (point Nadia), A126, A127. Periksa S026.

## RC-05 — prop_contact: genggam/jempol/buku teras tidak terbaca
- Aksi: A127 (S026), A139 (S029), A173 (S036).
- Bukti: sampul cokelat tetap rata f9795–9876; jempol di kolom balasan
  tidak terlihat f10525–10669; buku tergeletak di bangku, tidak dipegang
  f13040–13221 (body persisten agen menggeser Dontol dari bangku, prop
  buku tidak di-attach ke tangan).
- Akar: grip hanya menggerakkan tangan tanpa deformasi sampul; jempol
  dot kecil di belakang/bawah ponsel; hold teras tanpa attachHand dan
  body persisten sisa scene agen.
- Owner: motion data + world.ts prim `grip` (squeeze sampul, hanya A127).
- Batch fix: sampul menyempit/menekuk mengikuti genggaman; ponsel naik,
  jempol dot di depan kolom balasan bawah layar, kamera rapat; Dontol
  kembali duduk di bangku memegang buku terbuka dua tangan (attach).
- Risiko regresi PASS: A126, A128, A138, A140, A172, A174, A178.
  Periksa S026, S029, S036.

## RC-06 — prop_contact: tangan Dimas tidak menyentuh prop counter
- Aksi: A161, A162, A163 (S033/V033), A169 (S035/V035).
- Bukti: label muncul tanpa tangan f11704–11739; karung dan buku agen
  bergeser sendiri f11739–11939; paket terakhir tetap di meja
  f12773–12850.
- Akar: body Dimas berakhir jauh dari prop target, attachOff menaruh prop
  menutupi tangan, dan posisi akhir attach tidak sama dengan propTo
  sehingga prop melompat/teleport di akhir jendela.
- Owner: motion data (body chain Dimas, hand dir, attachOff, propTo).
- Batch fix: rantai body Dimas mengikuti prop (label→paket baju,
  karung→sisi meja, buku agen→tengah meja, paket→tumpukan rak), tangan
  di tepi prop terlihat, attach end = propTo (tanpa lompat), kamera aksi
  rapat ke Dimas+prop.
- Risiko regresi PASS: A159, A160 (ambil label), A164, A167 (serve,
  bodyFrom mengikuti akhir A163), A168, A170. Periksa S033–S035.

## RC-07 — prop_contact: buku kecil muncul/hilang tanpa kontak
- Aksi: A214 (S046/V046), A225 (S048/V048).
- Bukti: buku muncul di meja f16080–16091, Dontol tertutup profil;
  buku hilang dari meja f16523–16557 tanpa gerakan menutup.
- Akar: Dontol di ujung meja terpotong frame kamera aksi; swap/hide
  buku terjadi sebelum hinge menutup terbaca dan kamera segmen pertama
  fokus extra.
- Owner: motion data (body lokal, kamera segmen, swap/hinge timing).
- Batch fix: Dontol bergeser ke posisi terlihat di samping meja selama
  place→close (persisten sampai akhir B06, kontinuitas A215/A221),
  kamera rapat Dontol+buku, swap/hide digeser sesudah hinge menutup.
- Risiko regresi PASS: A213 (sit), A215, A216, A221, A224 (walk rekan
  simultan), A226 (pocketIn). Periksa S046, S048. B07 tidak disentuh.
