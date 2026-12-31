# LAPORAN REBUILD VISUAL FIKSI — Ricks Clips / Stikilat

**Status keseluruhan: PARTIAL** — `SKILL REVISED` + `ENGINE IMPLEMENTED` +
`PROOF RENDERED`; **`VISUAL GATE PASS` belum tercapai** (Gate A/B/C berstatus
UNVERIFIED karena verifier fresh independen tidak tersedia di environment ini).
Jangan minta animatic full episode dulu.

## Branch & titik awal
- Repo `nikmatpertama-sys/Fiksi`, branch kerja `rebuild/ricksclips-visual-engine`.
- Titik awal `main` remote: `39b47f6a` (tidak di-commit langsung; `main` tidak disentuh).
- Commit implementasi + bukti: HEAD branch `rebuild/ricksclips-visual-engine`
  (273 file, +12.883/-46; SHA final di `git log -1` dan email terminal);
  commit ini tidak di-merge ke `main`.
- `SCRIPT.md` sha256 `c5c31e93…afbec4` dan `script/script-lock.json`
  `2b67cc59…bddb36` tidak berubah.

## File skill/referensi yang diubah
- `fiksiGPT/SKILL.md` (kanonis baru di akar repo; disalin byte-identik ke mirror
  `skill/fiksiGPT/` = `dontol-episode-export-243/skill/fiksiGPT/`): frontmatter,
  runbook `cf` (override resume + larangan full render), bagian baru
  **MODE FULL VISUAL REBUILD** (mode, arsitektur, Gate A/B/C, larangan aset
  lama), Tahap 2 (rig volumetrik aktif; 2a/2c ARSIP/SUPERSEDED untuk rebuild),
  Tahap 3, Gate 3, Gate/QC, checklist final.
- `fiksiGPT/references/visual-rebuild-spec.md` (baru).
- `fiksiGPT/references/arah-kreatif-stikilat-rick-clips.md` (billboard jadi
  arsip; aturan "jangan ganti arsitektur" tidak berlaku di rebuild).
- `fiksiGPT/references/qc-berlapis.md` (kriteria perseptual turntable,
  klip animasi, prop contact, kamera/pementasan + tabel Gate A/B/C).
- `fiksiGPT/references/muse-protocol.md` (perlindungan mode rebuild).
- `fiksiGPT/README.md`, `fiksiGPT/CHANGELOG-STIKILAT.md`.
- `fiksiGPT/references/check-skill-integrity.py` (path mirror disesuaikan
  dengan struktur repo nyata: `skill/fiksiGPT/`).
- `fiksi1.zip` di akar repo dibuat ulang (21 entri, isi identik byte-per-byte
  dengan `fiksiGPT/`).

## Keputusan arsitektur baru & bagaimana mengatasi kegagalan billboard
- Billboard lama: satu bidang datar menghadap kamera diputar/mirror seolah 3D
  → siluet runtuh tipis di samping, wajah tidak mengikuti kepala, pose 2D
  dipaksa bergerak di ruang 3D.
- Arsitektur baru: mesh 3D bervolume (ellipsoid/capsule/box/cylinder) dengan
  **rig skeletal hierarkis + IK dua-bone** untuk tangan/kaki, wajah menempel
  pada matriks rotasi kepala, kepala/torso/panggul/lengan/kaki sendi nyata,
  prop berengsel/pivot (buku, laptop, label, roda motor), set 3D ber-depth,
  kamera perspektif look-at + dolly/cut/wipe.
- Mode `cf <episode> --rebuild-visual` mengoverride resume: aset, rig, set,
  data visual lama tidak diwariskan, disimpan sebagai arsip.

## Engine 3D volumetrik — benar-benar diimplementasikan
Lokasi: `rebuild/ricksclips-engine/` (di repo ini: root repo).
- `engine3d.py`: MeshBuilder (ellipsoid, capsule, box, cylinder, disc,
  contact shadow), kamera perspektif look-at, rasterizer z-buffer NumPy,
  Lambert + ambient + rim, kabut jarak, output PNG 640×360 dsb.
- `rig.py`: `Rig`, `Pose`, `solve_skeleton`, `two_bone_ik`, walk phase,
  duduk, duduk→berdiri, IK tangan/kaki.
- `characters.py`: 6 karakter orisinal dari SCRIPT.md (Dontol, Nadia, Raka,
  Bu Sari, Dimas, Pak Darma): rambut/penutup kepala, kacamata, kemeja, saku
  buku, wajah (mata, pupil, alis, mulut buka/tutup, pipi, hidung, telinga),
  sepatu, kancing, bayangan kontak.
- `props.py`: buku bersampul dengan engsel punggung + halaman berputar;
  laptop dengan tutup berengsel + baris data layar emissive; paket kardus +
  label fisik (header, kode bar, garis teks); rak + paket; meja; kursi; motor
  dengan dua roda berjari berputar, stang/grip, jok, pijakan, lampu, knalpot.
- `sets.py`: ruang rapat kantor (meja, kursi, layar presentasi batang 380 vs
  garis 750, jendela, pintu 2,1 m, lampu); halaman kampung (rumah, teras,
  bangku, meja kecil, 6 karung padi, pagar 1,10 m, tanah/rumput); agen
  Sukamaju (loket, rak paket, papan nama, meja kerja, laptop, meja packing,
  lampu gantung, pintu 2,1 m).
- `cinematography.py`: kamera look-at, interpolasi dolly, wipe transisi,
  contact sheet berlabel, encoder mp4 H.264.
- `render_proofs.py`: menghasilkan seluruh bukti di `episode/rebuild-proof/`.

## Bukti yang benar-benar dihasilkan (self-QC)
Direktori `episode/rebuild-proof/`:
- **Gate A**:
  - `gate-a/turntable/`: Dontol dan Nadia, 6 sudut berurutan (0°, 45°, 90°,
    135°, 180°, 0°) — 12 frame + `sheet-dontol.png`, `sheet-nadia.png`.
  - `gate-a/motion/` + `gate-a/rig-motion.mp4` (64 frame, 12 fps, 480×360):
    idle/kedip, bicara+gestur, menoleh, jalan samping, jalan 3/4, duduk,
    jangkau+genggam paket, bawa+lepas paket. `sheet-rig-motion.png`.
- **Gate B**: `gate-b/b1-office.png`, `b2-yard.png`, `b3-counter.png`
  (640×360) dengan karakter untuk bukti skala.
- **Gate C**:
  - `gate-c/c1-office.mp4` (45 frame, 15 fps, 480×270): rapat kantor, 3
    karakter (Bu Sari mengetuk meja, Raka menunjuk layar dengan pulpen,
    Dontol menulis di buku), dolly-in termotivasi. `sheet-c1-office.png`.
  - `gate-c/c2-journey.mp4` (45 frame, 15 fps): Dontol berkendara motor
    melewati halaman kampung (roda berputar, tangan di grip, kaki di pijakan),
    wipe panel, tiba di agen Sukamaju dan bertemu Dimas. `sheet-c2-journey.png`.
  - `gate-c/c3-props.mp4` (48 frame, 15 fps): tiga cut — buku catatan agen
    dibuka + halaman berputar; laptop dibuka + layar menyala + tangan
    menunjuk; label ditempel ke paket lalu paket diangkat. `sheet-c3-props.png`.
- `manifest.json`: daftar artefak, ukuran, SHA-256.

## Hasil verifier fresh per gate
Percobaan memanggil agent verifier fresh terpisah (`researcher-web`, tidak
menulis kode) gagal karena agent itu tidak punya akses ke file lokal; ia
mengembalikan UNVERIFIED untuk ketiga gate. Status resmi tetap BLOCKED/UNVERIFIED.

| Gate | Verdict verifier fresh | Bukti |
|---|---|---|
| A — Character/rig | **UNVERIFIED** (verifier fresh tidak bisa melihat file lokal; self-QC ada di `SELF-QC.md`) | turntable + klip rig |
| B — World/prop | **UNVERIFIED** (idem) | 3 still dunia |
| C — Scene proof | **UNVERIFIED** (idem) | 3 klip scene |

Tidak ada verdict PASS yang diklaim implementer. Dua batch perbaikan
terfokus sudah dijalankan (batas maksimal 2):
- Batch 1: engsel laptop diperbaiki (tutup terangkat, layar + baris data
  terlihat), komposisi/kamera C3 dan kontak tangan dirapatkan, pulpen
  dipertebal, dunia ditambah tanaman/jam/kertas/gambar/pohon/awan/poster/
  tumpukan paket, karakter ditambah catchlight mata + cuff + specular.
- Batch 2: kamera C3 shot 3 dinaikkan, label 1,12x, glow tidak lagi menutupi
  kertas label → label putih + header oranye + kode bar + garis teks terlihat
  di atas paket (crop f38), paket terangkat f44.

Cacat yang masih ada setelah 2 batch (detail di `SELF-QC.md`): kontak tangan
ke buku/label masih perkiraan 1–2 cm; pulpen kecil di C1; dunia masih
flat-shaded low-poly prosedural (belum tekstur kaya, belum cast shadow/DOF);
ekspresi wajah sederhana; animasi diinspeksi lewat sampel frame, bukan
playback penuh; foot-slide belum diukur.

## Mirror / ZIP / integrity checker
- `skill/fiksiGPT/` = mirror byte-identik dengan `fiksiGPT/` (21 file).
- `fiksi1.zip` = 21 entri, akar `fiksiGPT/`, identik byte-per-byte.
- `python3 fiksiGPT/references/check-skill-integrity.py --root .` → **5/5 PASS**:
  frontmatter; 11 referensi lokal ada; mirror identik; ZIP valid & sinkron;
  0 pola secret.
- `python3 -m py_compile` untuk checker, validator, compare-visual-qc, dan
  seluruh modul engine → exit 0.

## Sengaja tidak diubah
- `script/SCRIPT.md`, `script/script-lock.json`, VO/audio/subtitle/master mix.
- Source visual episode lama (`remotion-project/src/videos/dontol2/`,
  `dontol/`, `anton/`, `anton_char/`, `bridge/`, `wobble/`), `render-request.json`,
  workflow GitHub Actions (tidak di-dispatch; tidak ada render full episode).
- `main` tidak disentuh/di-merge.

## Error, kekurangan, item UNVERIFIED
- Verifier fresh independen: **BLOCKED** (tidak ada agent verifier terpisah di
  environment ini; hanya self-QC).
- Gate A/B/C: **UNVERIFIED** sampai verifier fresh memeriksa bukti.
- Kualitas visual vs target Ricks Clips: engine proof memakai rasterizer
  sederhana flat-shaded; belum ada tekstur hand-painted kaya, bayangan cast
  penuh (baru contact blob), DOF, atau detail lingkungan setara referensi.
  Ini kekurangan nyata, bukan klaim PASS.
- **Sudah diperbaiki di batch 1–2:** engsel laptop (layar + baris data
  terlihat), komposisi kamera C3, label di atas paket terlihat jelas,
  kekayaan dunia (tanaman, jam, kertas, gambar, pohon, awan, poster, paket),
  catchlight/cuff/specular. **Sisa:** kontak tangan-buku/label masih
  perkiraan 1–2 cm; pulpen kecil di C1; dunia tetap flat-shaded low-poly.
- Tidak ada playback video dengan penonton manusia; inspeksi self-QC memakai
  contact sheet + frame terpilih (bukan seluruh 202 frame satu per satu).
- Tidak ada commit ke `main`; tidak ada PR/merge.

## Apakah user aman meminta animatic full episode?
**Belum.** Gate A/B/C belum PASS (UNVERIFIED). Yang aman: meninjau proof di
`episode/rebuild-proof/` (turntable, klip rig, 3 still dunia, 3 klip scene) dan
menunjuk verifier fresh independen yang bisa melihat bukti untuk memberi
verdict. Setelah gate lulus + user menyetujui proof visual, baru animatic full
episode dibangun ulang dari peta visual baru.
