# Failure clusters — v13 (239 PASS / 11 FAIL, scene 45/52) → batch 2 v14 (terakhir)

Baseline: `qc-anim-v13/VERIFIER-ANIMATIC.md`, commit 2a85e637, run 51954440028.
Batch 1 menggeser motion/kamera segmen tetapi tangan aktor tidak terikat ke
prop dan aktor keluar frame. Batch 2 memakai mekanisme beda: dot tangan
kontak (`gripDots`, world.ts pool `grip-dot-v14`) dipasang di permukaan
prop/keyboard dan ter-parent ke prop selama perpindahan; prop counter
bergerak di jalur dunia (propFrom→propTo) bukan attach-ke-tangan yang
menaruh prop di bidang kartu belakang counter; kunci kamera simultan
disamakan; body aktor di belakang counter mengikuti prop; rotY profil
persisten direset. Hanya scene S024 S026 S033 S034 S035 S041 S046.
Sembuh batch 1 (A066 A067 A127 A139 A166 A173 A225) tidak disentuh.
B01/B03/B07 bersih tidak disentuh. SCRIPT.md/skill tidak diubah.

## B2-01 — hand_occlusion/keyboard: kepalan di sisi laptop
- Aksi: A118, A120 (S024), A196 (S041). Bukti v13: f9042-9125, f14501-14540.
- Akar: dirL/dirR lebar batch1 menaruh kepalan di sisi layar; tidak ada
  titik kontak di permukaan keyboard.
- Fix: gripDots dua titik di atas keyboard (bob mengetik/menekan), dirL/dirR
  dihitung handTo ke titik keyboard, body Nadia S024 geser +0.18x supaya
  rambut bebas teks A120 (A121 body kontinuitas kembali), kamera A196
  Nadia+laptop dist1.6 camY1.0 (sebelumnya camY1.45).
- Risiko: A119, A121, A197/A198. Periksa S024, S041.

## B2-02 — camera_framing: aktor simultan keluar frame (regresi A119) + gaze A125
- Aksi: A119 (S024), A125 (S026). Bukti: Dontol luar frame kanan f9042-9077;
  frontal f9674-9754 kepala terpotong, laptop jauh kiri.
- Akar: kunci kamera simultan beda dist — yang terkecil (A118 Nadia saja)
  menang, Dontol terbuang; A125 dist1.55 terlalu rapat.
- Fix: A118/A119 kunci identik dist2.35 fokus Nadia+Dontol+laptop; A125
  dist2.6 fokus Dontol+Nadia+laptop, rotY-0.8/look-1.6/head12, tangan kiri
  menunjuk laptop.
- Risiko: A121, A124, A126, A127. Periksa S024, S026.

## B2-03 — prop_parenting: prop counter bergerak tanpa tangan, Dimas absen
- Aksi: A161, A162, A163 (S033), A169 (S035). Bukti: f11658-11939, f12760-12850.
- Akar: attachHand menimpa posisi prop ke titik tangan kartu (belakang
  counter/tertutup), attachOff besar membuat prop meluncur sendiri; body
  Dimas berakhir di depan counter/tertutup karung; kamera rapat membuang aktor.
- Fix: attachHand dilepas untuk 4 aksi ini; prop slide/lift jalur dunia
  propFrom→propTo (label ke muka paket baju, karung ke sisi rak, buku agen
  ke tengah meja 0.85, paket ke tumpukan rak -1.98/1.45); gripDot(s)
  ter-parent prop di tepi/sisi; body Dimas belakang counter mengikuti prop
  (stroll terbaca); kamera Dimas+prop dist2.6-3.0 mengikuti prop.
  A167 bodyFrom kontinuitas akhir A163.
- Risiko: A159, A160, A164, A167, A168, A170. Periksa S033-S035.

## B2-04 — screen_text_safe_area: teks buku agen tertutup foreground (regresi A165)
- Aksi: A165 (S034). Bukti: f12269 buku kecil Dontol menutup, f12297 Nadia memotong.
- Akar: segmen kamera Dontol mencatat terlalu panjang (12171-12290) dan
  segmen teks dist1.5 membiarkan aktor foreground besar menutup halaman.
- Fix: camAlt Dontol 12171-12230 dist1.25; segmen teks buku/laptop
  bergantian dist0.85 + off (kamera di antara aktor foreground dan buku,
  halaman memenuhi frame), catatan akhir dist1.9. camAlt.off didukung world.ts.
- Risiko: A164, A166 (sembuh, jangan dirusak), A167. Periksa S034 penuh.

## B2-05 — hand_occlusion: profil pilar persisten A214
- Aksi: A214 (S046). Bukti: f16011-16091 Dontol profil tipis belakang pilar.
- Akar: rotY profil A211 (-0.72, persistUntil16636) tidak direset A213/A214,
  kartu Dontol menyempit jadi pilar; swap buku ke meja tanpa tangan terlihat.
- Fix: A214 rotY0, facing1/look0.8 ke buku, dirL/dirR ke sudut buku meja,
  gripDots mengikuti buku kecil lalu titik meja, swap/attachUntil0.65,
  kamera Dontol+buku+buku-meja dist2.0. Body akhir tetap [-0.55,-0.1,0.35]
  supaya A225 sembuh tidak teleport.
- Risiko: A213, A215, A216, A221, A225. Periksa S046, S048.
