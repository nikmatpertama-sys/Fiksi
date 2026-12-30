# LAPORAN v18e — label 11879 + label peek 12090

Status: **BELUM SELESAI PENUH** (target 2 PASS self-QC, target 1 FAIL keterbacaan; Gate 5–8 tidak berubah).
Self-QC, bukan verifier independen.

## Baseline
- Branch `validation/dontol-rick-clips-dadcda38`, baseline `ff67b315` (v18d, run 16).
- `main` tidak disentuh. `script/SCRIPT.md` sha256 `c5c31e93…afbec4`, `script/script-lock.json` `2b67cc59…bdd36` tetap.
- `action-events.json` (kedua salinan) tidak diubah.

## Perubahan file
- `remotion-project/src/videos/dontol2/world.ts` (satu-satunya file kode):
  1. Kalibrasi kamera A163 segmen 2 (11849–11939) di loop `camAlt`: `dist 2.3 → 2.10`, `off [-0.55,0.02,0] → [-0.50,-0.08,0]`. Data kamera tidak diubah.
  2. Penjaga visibility close-up V034 (still 5, mulai 12088): `label` dimatikan 12088–12120, `laptop-nadia` dimatikan 12088–12093, `laptop-agen-h01` dimatikan 12088–12240.
- `render-request.json`: `release_tag dontol2-animatic-v18e2`, `trigger 11`.

## Akar masalah target 2 (label peek 12088–12097)
Ditentukan dari kode + frame run 15/16:
- Label A161 (menempel ke tangan `extra:22`, `persistUntil 13609`) sudah **tidak terlihat**: keluar frame kiri pada 12088, dan sudah di-hide oleh `hideProps ["laptop-nadia","label"]` milik A164 sejak 12094.
- Kartu putih di belakang bahu/lengan Nadia adalah **layar laptop**: `laptop-nadia` (menampilkan AGN-SKM-01/02) tampil 12088–12093 selama glide close-up A165, lalu `laptop-agen-h01` (layar putih) mengintip 12094–12098. Ini juga ada di run 14/15 (bukan akibat v18c).
- Fix: matikan ketiganya di jendela close-up (lihat atas). Label tetap tampil di wide sebelum 12088 (11860/11879/12087).

## Hasil target
### Target 1 — label 11879 terbaca: **FAIL**
- Frame 11879 (run 18): kartu label utuh di dalam frame, ukuran ~63–66 px (run 16 ~58 px). Kedua baris `SUKAMAJU` dan `AGN-SKM-02` **tetap tidak terbaca** di 640×360 (bahkan setelah diperbesar 8×, garis huruf masih kabur).
- Percobaan run 17 (`dist 1.92`, `off [-0.41,-0.03,0]`): kartu ~72–80 px tetapi label terpotong tepi kiri-bawah dan Dimas terpotong → dibatalkan (tidak dipakai).
- Keterbatasan: label (x≈-0.9 m) dan Dimas/Dontol terpisah ~1.5–2 m di bidang yang sama. Jarak kamera yang cukup agar 2 baris terbaca (~0.9–1.0 m dari label, kartu ≥ ~100 px) membuat Dimas/Dontol keluar frame. Tanpa mengubah geometri/skala label (dilarang) dan tanpa mengorbankan framing, target ini tidak tercapai. Tidak ada perubahan destruktif yang dipertahankan.
- Bukti: `qc-anim-v18e2/evidence/A163-11849..11939.png` vs `before-run16-11879.png`.

### Target 2 — tidak ada kartu/label mengintip di close-up 12088–12097: **PASS (self-QC)**
- Run 18: 12088, 12090, 12094, 12097, 12100, 12105 bersih; tidak ada kartu putih di belakang bahu/lengan Nadia. Buku AGN-SKM-01 (A165) tetap tampil, staging Nadia/Dontol tidak berubah (hanya visibility laptop/label).
- Bukti: `qc-anim-v18e2/evidence/peek-*.png` vs `before-run16-12088/12090/12097.png`.

### Kontinuitas & regresi
- Diff 20.014 frame v18d→v18e2: perubahan terkonsentrasi di 11850–11955 (kamera A163 seg2 + ekor glide) dan 12082–12121 (close-up). Di luar itu hanya 1–10 frame tersebar (ambang diff kecil, encoder chunk).
- A162→A163 dan A163→A164→A165: framing tetap; A161 (11698/11720), wide 12087, A167 12500/12600 tidak berubah.
- Dimas di tepi kanan frame 11879 sedikit lebih terpotong dibanding run 16 (zoom 1.1×); Dontol tetap wajar.

## Render
- Run 18 `52759645008` (source `91308128`, trigger 11): **91/91 job sukses**.
- Release `dontol2-animatic-v18e2-run18`: https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v18e2-run18/dontol2-animatic.mp4
  - 12.715.392 byte, sha256 `df9d37fae31f3aba6ee8871cd8af771497bb324c4cfe3235ff9ecbde630adfe7`, 640×360, 30 fps, 20.014 frame, silent.
- Run 17 `52750041995` (source `53853814`) sukses, release `dontol2-animatic-v18e-run17` (sha256 `94cad116…b785c`) — kalibrasi berlebih, dibatalkan.
- Commit: `53853814` (v18e, run 17), `91308128` (v18e2, run 18).

## Gate & pekerjaan belum selesai
- Gate 5 (verifier independen): UNVERIFIED. Gate 6/7 (audio/subtitle): UNVERIFIED. Gate 8 (final 1280×720): BLOCKED.
- 30 residual action state, 38 residual risk v18, audit 250 aksi collision-grip: belum diperiksa ulang.
- Tidak merge ke `main`.
