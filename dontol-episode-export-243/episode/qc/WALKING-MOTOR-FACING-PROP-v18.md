# Laporan walking, motor, character facing, prop contact v18

Data: `v18-audit.json`, `collision-grip-audit-v18.json`, frame bukti
`qc-anim-v18/evidence/`. Status di bawah adalah **self-QC**; verifikasi independen
tetap Gate 5 (UNVERIFIED).

## Character facing (menoleh)

- 55 aksi punya `rotY`/`gazeSeq` (`v18-audit.json` → `turns`).
- v18: kartu depan tidak diputar > 0,32 rad. `|yaw| > 0,38` + aktor berdiri →
  tekstur profil `bodySide` (mirror sesuai arah); duduk/jongkok tetap depan dengan
  yaw ≤ 0,32 rad tanpa kompresi berarti (skala maks 1,06).
- Bukti frame run 12: `A045-3340/3375/3405` (halaman, aktor kecil), `A096-7585/7595/7608`,
  `A193-14265/14279/14295`, `A200-14620/14644/14670` (rapat, aktor kecil di framing
  statis), pembanding v17 di `diff-v17-vs-v18.json`. Yang terlihat: siluet kepala/badan
  tidak menyempit/gepeng di frame yang diperiksa; tetapi ukuran aktor di 640×360
  membuat pergantian tekstur profil tidak bisa dinilai detail. Status: **PARTIAL**.
- Risiko sisa: swap depan→profil diskret 1 frame; bukan rig 3D.

## Walking (22 aksi walk, 30 aktor-walk)

- `v18-audit.json` → `walks`: 24 aktor-walk menyamping (`|dx| > 0,55 m`) memakai
  **side march** (kaki menapak bergantian: stance foot diam di tanah, swing cycloid;
  fase `travelled/(1,6×skala)` anti-selip), 4 front stroll (jalan ke depan/belakang),
  2 ride profil motor.
- Bukti frame run 12 yang benar-benar memuat fase langkah: `walkBuLastri-13250`
  (Dontol melangkah dalam profil memegang buku, siluet utuh; Bu Lastri stroll depan di
  belakang). Frame `walkDontol-10830/10860` ternyata tidak lagi memuat Dontol (hanya
  Nadia di meja; Dontol sudah keluar frame), `walkRaka-16200/16260/18800` dan
  `walkDontolClose-19500/19700` memperlihatkan aktor di posisi akhir/kelompok, bukan
  fase langkah. Jadi bukti visual jalan belum lengkap → status **PARTIAL**.
- Bob + lean + ayunan layer lengan/kaki aktif di kode; kontak blob ikut tokoh.

## Motor (A071, A072)

- Pengendara memakai **side ride** (duduk di jok, lutut menekuk ke pijakan, tangan
  ke stang), motor + pengendara bertranslasi dari keyframe kontrak; roda berputar
  `travelled/0,3 m` (v16 dipertahankan).
- Bukti frame: `motor-5020/5050/5080/5100` — pengendara profil samping duduk di jok,
  motor hijau + roda berjari-jari utuh, tanpa clipping. Catatan: `motor-5360` adalah
  meja makan (sesudah adegan motor), bukan frame motor. Status visual: **FIXED**.

## Prop contact (38 residual risk v17)

- Audit data 250 aksi / 52 scene ulang di v18: **0 pelanggaran invariant**, 250/250
  aksi, 38 aksi berisiko sisa (kategori sama: 30 kontak tanpa target tangan-prop
  eksplisit, 8 gripDots, 2 handToProp) — daftar + bukti frame di `RESIDUAL-RISK-v18.md`.
- Prioritas (frame run 14): A120, A162, A169, A196, A214 **FIXED**; A118 **PARTIAL**
  (close-up penuh baru frame 9084, 2 frame setelah contact 9082); A161 **FAIL** (label
  tidak terlihat di contact 11698, terpotong tepi bawah di 11720/11735, sisa label
  terpotong di A163/A162); A163 **FIXED dengan catatan** (tangan di buku, label sisa
  A161 ikut terlihat). Daftar lengkap di `RESIDUAL-RISK-v18.md` dan
  `VERIFIER-ANIMATIC-v18.md`.
- Batas: pemeriksaan piksel seluruh 20.014 frame tidak dilakukan; bukti adalah frame
  kontak + data invariant.
