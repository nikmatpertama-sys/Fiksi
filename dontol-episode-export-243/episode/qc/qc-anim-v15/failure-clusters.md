# Failure clusters — v14 (243 PASS / 7 FAIL, scene 47/52) → batch lanjutan v15

Baseline: `qc-anim-v14/VERIFIER-ANIMATIC.md` (243 PASS / 7 FAIL; FAIL: A125,
A161, A162, A163, A165, A169, A214; scene gagal S026, S033, S034, S035, S046).
Naskah `script/SCRIPT.md` tidak diubah (sha256 c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4).
v14 menyatakan batch perbaikan habis (2/2) dan BLOCKED; batch v15 ini
dikerjakan atas instruksi baru pengguna untuk menuntaskan 7 FAIL tersebut.
Semua perubahan lokal: action-events (lewat `patch-v15.py`), `world.ts`
(medan generik MotionPrim baru: stageMove, propMoves, resetActors+window
frame, stageHands, handToL/RFrom/To, handToL/RProp/Off, propRotX+span,
camAlt), `story.ts` (tipe medan). Tidak ada perubahan global kamera/layout
milik 243 aksi PASS; hanya aksi di 5 scene gagal + pendukungnya (A160, A164,
A166, A167) yang berubah.

## V15-01 — camera_framing/gaze: A125 Dontol tidak menatap layar laptop
- Bukti v14: f9674–f9754 Dontol frontal, laptop kecil jauh kiri belakang.
- Akar: kamera frontal dist1.55 fokus Dontol saja; rotY 0.
- Fix: camAlt A125: 9674–9706 two-shot Dontol+laptop dist2.5 off0.1;
  9707–9736 insert laptop dist0.8 fokus laptop-nadia y0.98; 9737–9754
  two-shot; rotY -0.5; resetActors Nadia (tangan pena A124 tidak menutup
  layar); tangan kiri Dontol tetap memegang buku.
- Bukti v15: f09690 (two-shot), f09714 (insert layar: "Data Pengiriman Agen /
  AGN-SKM-01 / Sep-2 Nov: 430 paket / AGN-SKM-02 / 3-30 Nov: 380 paket").

## V15-02 — prop_parenting: A161 label tidak menempel ke paket baju
- Bukti v14: label meluncur di meja lalu hilang, Dimas tertutup warga/karung.
- Akar: A158 meng-attach paket-baju ke tangan extra:22, sehingga stageMove
  warga ikut menggeser paket; label tidak terikat ke paket.
- Fix: extra:21 ditutup (stageMove A160 ke sudut rak -3.9,-1.0, keluar
  semua kamera S033–S034); extra:22 mengulur tangan (stageHands kiri
  [45,400] kanan [245,400]) memegang paket di kanan; label = attachHand L
  posisi dunia relatif paket (propTo [2.80,-0.20,0.70], attachScale 1.35)
  + propRotX 1.5708 (muka label menghadap kamera), tampil showAfter dari u0; tangan Dimas
  (handTo [-0.20,0.94,-0.18] & [0.02,0.90,-0.18] span 0.15–0.55) menekan label di
  muka paket; gripDots di sudut label; Dimas body berakhir (0.30,-1.15) di
  belakang counter.
- Bukti v15: f11710–f11750 (label terbaca di muka paket, kedua tangan
  Dimas di label).

## V15-03 — prop_parenting: A162 tangan Dimas tidak di karung
- Bukti v14: karung bergeser, tangan Dimas di sisi badan/tertutup.
- Akar: tangan tidak mengikuti prop; karung & Dimas terpisah.
- Fix: handToLProp/RProp "karung-beras-warga" (off [-0.27,0.50,0.18] /
  [0.27,0.52,0.18]) mulai dari posisi label (From A161) span 0–0.25;
  gripDots di atas karung; kamera dekat karung+Dimas (dist1.95 camY1.12).
- Bukti v15: f11760–f11819 (kedua tangan di atas karung, karung bergeser
  ke sisi kiri dekat rak; f11780).

## V15-04 — camera_framing: A163 buku agen tidak sampai ke Dontol
- Bukti v14: buku bergeser f11819–f11864 lalu kamera ke Dontol/Nadia;
  hasil tengah meja tidak terbaca, Dontol tidak membaca judul.
- Akar: buku berhenti di x0.85 tepat di belakang Dontol (z-0.48) menurut
  arah kamera sehingga Dontol menutupi buku; kamera off -0.45 terlalu dekat
  Dontol; kamera off -1.0 membuang Dontol & paket menutupi buku.
- Fix: buku (buku-catatan-agen-tertutup, "Agen Sukamaju") digeser ke
  (-0.45,1.02,-1.18) (propTo 1.10) di tengah-kiri meja, bebas dari kartu
  "Catatan" Dontol dan tumpukan paket; A163 camAlt:
  11819–11848 dist2.2 fokus Dimas+Dontol+buku off-0.2; 11849–11939
  dist2.3 fokus Dontol+Dimas+buku y1.05 off-0.55 (buku di kanan-tengah,
  Dimas di kiri belakang counter, Dontol di kanan membaca buku; paket
  extra:22 foreground bawah-kiri tidak menutup buku); tangan Dimas
  handToProp buku (off [0.15,0.10,-0.05]/[0.42,0.10,-0.05]) + gripDots.
- Bukti v15: f11840–f11939.

## V15-05 — hand_occlusion/text: A165 buku/laptop tidak bergantian terbaca
- Bukti v14: halaman buku terpotong lengan/tangan Nadia; catatan pindah
  tidak terbaca utuh; laptop jelas.
- Akar: tubuh & lengan Nadia (di depan laptop) + Dontol (di depan buku)
  menutup buku/laptop saat kamera dekat; satu kamera untuk semua segmen.
- Fix: A164 Nadia body (1.65,-0.55) + handToL ke sudut halaman
  (1.33,0.98,-1.0) (pageflip handbook, tangan di halaman); A164
  stageMove Dontol 0→-0.40 (0.75→0.35,-0.40, bebas dari paket extra:22)
  + propMoves buku-kecil-cokelat mengikuti Dontol (sampai swap A166);
  A166 bodyFrom=body [-0.40,0,0.08];
  A165 stageMove Nadia 1.65→2.55,-0.60 (span 0–0.18); resetActors Nadia
  hands ber-window frame di segmen laptop (12241–12280, 12311–12332,
  12373–12410, 12431–12449) supaya lengan tidak menutup layar; A165 camAlt:
  12094–12120 two-shot Nadia+Dontol+buku dist2.35; 12121–12240 closeup
  Dontol menulis (dist1.35); 12241–12280 laptop h01 dist0.9 off-0.3;
  12281–12310 buku h01 dist1.6 off0.15; 12311–12332 laptop h01; 12333–12372
  buku h02; 12373–12410 laptop h02; 12411–12430 buku catatan; 12431–12441
  laptop catatan; 12442–12449 closeup Dontol menulis.
- Bukti v15: f12100/f12140/f12170 (two-shot & Dontol), f12210/f12300 (buku
  h01 utuh), f12260/f12320 (laptop h01 utuh), f12350/f12360 (buku h02 utuh),
  f12390/f12400 (laptop h02 utuh), f12420 (buku catatan utuh + laptop),
  f12435 (laptop catatan utuh), f12445 (Dontol menulis).

## V15-06 — prop_parenting: A169 paket terakhir tidak sampai ke rak
- Bukti v14: paket terangkat di depan wajah Dimas, berakhir di meja bukan
  rak; tangan menumpuk tidak terbaca.
- Akar: propTo/attach berakhir di meja; kamera tidak menunjukkan rak.
- Fix: Dimas (A167 end -1.45,-1.29) jalan ke rak (-3.20,-2.75), body
  (-2.65,0,-1.01); paket-terakhir attach both tangan dari u0.28 sampai
  u0.8, propTo (-1.40,0.45,-2.18) berakhir di slot rak tier r=1; handTo
  From (-2.52/-2.18,1.12,-1.0) To (-3.90/-3.60,1.50,-3.08) span 0.2–0.78;
  camAlt 12760–12792 dist2.5 y1.15 off[-0.35,0,-0.1], 12793–12850 dist1.9
  y1.35 off[-0.35,0,-0.25].
- Bukti v15: f12765–f12845 (paket di tangan Dimas, lalu ditumpuk di rak
  dengan kedua tangan).

## V15-07 — prop_parenting: A214 buku kecil hilang/muncul sendiri
- Bukti v14: buku di tangan bawah meja f16011, hilang f16031, muncul kecil
  di meja f16051, membesar terbuka f16071–f16091; tangan bertolak pinggang.
- Akar: swap prop tanpa jembatan tangan; tangan tidak di buku; buku terbuka
  attach terpisah dari buku meja.
- Fix: A214 handToL/R From (dada) [1.35/1.65,1.12,-1.0] ke meja
  [1.41/1.70,0.86,-1.02] span 0–0.62 (tangan di buku saat buku turun ke
  meja); body tetap (-0.55,-0.1,0.35) untuk kontinuitas A225; swap ke
  buku-kecil-meja pada u0.65 (buku terbuka di meja di bawah tangan);
  camDist 1.8 camY 0.98.
- Bukti v15: f16020/f16045/f16060/f16075/f16091.

## Risiko / pemeriksaan verifier fresh
- S026: A124/A126/A127; S033: A159, A160, A164; S034: A164, A167, A168;
  S035: A167, A168, A170, A171; S046: A213, A225; semua aksi sembuh v14
  (A118 A119 A120 A196 A066 A067 A127 A139 A166 A173 A225).
- action-proof.csv & scene-proof.csv kandidat kosong (header saja):
  implementer tidak menilai PASS/FAIL; verifier fresh wajib menonton
  animatic full (atau minimal strip frame bukti tiap aksi di atas + scene
  tetangga) sebelum verdict.

## Keadaan akhir parameter v15 (setelah verifikasi still)

- A161: label attachHand L, attachOff [-0.15,0.06,0.16], propTo
  [2.64,-0.16,0.90], rotX 1.5708, attachScale 1.35; Dimas body berakhir
  (-0.55,-1.15) (body [0.0,0,0.59]) supaya terlihat di belakang counter;
  A162 bodyFrom [0.0,0,0.59]; kamera A161 camDist 2.05 camY 1.15
  camOff [-0.2,0.06,0]; extra:22 memegang paket dengan tangan terulur
  (stageHands). Bukti: evidence/A161-label-f11710/f11730.jpg.
- A162: handToProp karung + gripDots; bukti evidence/A162-tangan-karung-f11790.jpg.
- A163: extra:22 stageMove ke kiri [-0.68,0,-0.08] span 0-0.25 (paket
  menyingkir dari tengah); buku agen berakhir (-0.45,1.02,-1.18)
  (propTo 1.10); camAlt 11819-11848 & 11849-11939. Bukti:
  evidence/A163-buku-agen-f11880/f11900/f11925.jpg (judul "Agen Sukamaju"
  terbaca, tangan Dimas di buku, Dontol menoleh membacanya).
- A164/A165/A166: Dontol stageMove 0 -> -0.40 dalam span 0-0.20 A164
  (0.75 -> 0.35, bebas dari paket extra:22) + propMoves buku-kecil-cokelat
  mengikuti Dontol; A164 hideProps ["laptop-nadia","label"] hideAt 0
  (label S033 tidak tertinggal di S034); A166 bodyFrom=body
  [-0.40,0,0.08]; A165 stageMove Nadia 1.65 -> 2.55,-0.60 span 0-0.18 +
  resetActors hands ber-window di segmen laptop; camAlt: 12094-12120
  two-shot, 12121-12190 closeup Dontol (dist1.5 y1.10), 12191-12240
  closeup Dontol menulis, 12241-12280 laptop h01, 12281-12310 buku h01,
  12311-12332 laptop h01, 12333-12372 buku h02, 12373-12410 laptop h02,
  12411-12430 buku catatan, 12431-12441 laptop catatan, 12442-12449
  closeup Dontol menulis. Bukti: evidence/A165-*.jpg + A166-*.jpg +
  S034-Dontol-Catatan-f12140.jpg.
- A167: stageMove extra:22 kembali dari [-0.68,0,-0.08] ke [0,0,0]
  span 0-0.35; A168 baseline mengembalikan warga (terlihat di f12690-12750).
- A169 & A214: tidak berubah dari uraian di atas; bukti evidence/A169-*.jpg,
  evidence/A214-*.jpg.
