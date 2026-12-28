# QC animatic v17 Dontol2 (self-QC; BUKAN verifier independen)

Status: **self-QC PASS untuk item yang diperiksa; Gate 5 / 6 / 7 tetap
UNVERIFIED karena verifier terpisah belum ada. Gate 8 BLOCKED.** Tidak ada
klaim review independen.

## File yang diperiksa

- Animatic: `episode/qc/qc-anim-v17/animatic-full.mp4` (di-ignore git, 24.086.172 byte)
- Release asset PUBLIK (tag validasi, bukan final):
  https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-rcfix2d-run10/dontol2-animatic.mp4
- GitHub Actions run 10 `52313605536`, commit source `be5ea1e2` (trigger 5), **91/91 job sukses** (89 chunk + merge + verify).
- SHA256 `d4f2cfabb27e0f68822de84f8048e26553d9f09d31ec0f04dee3f4751cd8b4e8`
- ffprobe: h264, 640×360, `30/1` fps, **20.014 frame**, 667,133 dtk, `yuvj420p`, tanpa audio (animatic internal silent).

## Perubahan v17 yang dibuktikan

1. **Layered character views (2.5D)**: aktor front-view kini tersusun dari
   kartu torso + 5 plane anak (`legs, arms, head, hair, face`) dengan tekstur
   sendiri, pivot (`layerPivots`: dagu/bahu/pinggul), offset kedalaman z
   0,002–0,006 m, dan gerak halus per frame (`layerPose`). Frame bukti:
   - `evidence/A161Dimas-11680.jpg` — Dimas di meja agen: kepala/rambut/wajah,
     lengan, torso, kaki komposit rapat tanpa celah; label & paket tetap.
   - `evidence/V030reaction-10720.jpg` — Dontol tegang + Nadia: tidak ada garis
     sambung atau bagian hilang.
   - `evidence/A235Dontol-17180.jpg` — Dontol berdiri memegang buku + pulpen:
     lengan depan di atas torso, buku tetap di tangan.
   - `evidence/A250Dontol-19600.jpg`, `evidence/walkDontolClose-19500.jpg` —
     jalan keluar: layer lengan/kaki bergerak, siluet tidak memipih.
   - `evidence/V028phone-10140.jpg` — Dontol mengeluarkan ponsel, Nadia duduk.
   - Pasangan sebelum (run 9): `evidence/before-run9-*.jpg`.
2. **Perubahan terukur run 9 → run 10** (`diff-run9-vs-run10.json`, 320×180
   grayscale): piksel berubah terkonsentrasi di karakter, latar tetap.
   - frame 17180: mean 3,98 / maks 106 / 11,1% piksel >8
   - frame 10720: mean 3,16 / maks 147 / 6,6%
   - frame 19500: mean 2,87 / maks 139 / 5,5%
   - frame 11680: mean 3,35 / maks 106 / 8,9%
   - frame 1938 (papan, tanpa aktor): mean 1,55 / maks 25 / 2,0% (noise encode)
3. **POV HP Raka V029 tetap utuh**: `evidence/V029pov-10330/10460/10540/10620/10668.jpg`
   teks persis naskah, bubble tidak tertutup, jempol berhenti di atas kolom
   balasan; potong balik reaksi `V030reaction-10675/10720.jpg`.
4. **SFX v17**: laporan `episode/qc/SFX-SYNC-AUDIT-v17.md`,
   `sfx-sync-audit-v17.json`, `sfx-signal-audit-v17.json`. 129/129 aksi berbunyi
   lolos deteksi onset ±1 frame (lag median 3,3 ms, maks 31,7 ms). Tidak ada
   uji dengar; SFX tidak masuk animatic (animatic internal silent) — mix final
   belum dibuat.

## Perbandingan v6 → v17 (`diff-v6-v16.json`)

Median per frame ~3,7; S029 maks 97,8 (POV), S048 32,6, S016 21,3, S006 15,0,
S052 14,0 (layer + gerak). Background statis.

## Yang masih belum beres / terblokir

1. **Verifier independen tidak tersedia** di lingkungan sesi ini (hanya sesi
   implementer; tidak ada agen/penilai terpisah). Gate 5 belum PASS independen;
   full 1280×720 Tahap 5 dan final Gate 8 tidak dirender.
2. **Karakter tetap 2.5D layered cutout, bukan rig 3D**: layer tidak punya
   mesh/skeleton 3D; sisi samping (`bodySide`) masih satu kartu; mode dinamis
   (duduk/berdiri) memakai pivot pose dasar; tidak ada morph ekspresi halus.
3. **Uji dengar SFX belum ada**; Gate 6 UNVERIFIED. Mix VO+SFX+ambience ke
   video final belum dibuat/diperiksa.
4. **Audit collision/grip level data 0 pelanggaran, tetapi 38 aksi ditandai
   risiko sisa** (30 kontak tanpa target tangan/prop eksplisit, 8 gripDots,
   2 handToProp); verifikasi piksel semua frame belum ada.
