# LAPORAN v18e3 — RESTORE FRAMING A163 & LABEL 11879

Status: **implementasi selesai; render animatic run 19 sukses 91/91 job; self-QC terarah PASS; verifier independen belum tersedia (UNVERIFIED).**
Render animatic run 19: lihat bagian 8.

## 1. Audit baseline

- Repository `nikmatpertama-sys/Fiksi`, branch `validation/dontol-rick-clips-dadcda38`.
- Baseline `a7376791` (v18e2), source render `91308128` (run 18).
- `main` tidak disentuh (`39b47f6a` sebelum dan sesudah).
- `script/SCRIPT.md` sha256 `c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4`.
- `script/script-lock.json` sha256 `2b67cc594a122e9e738e75b4fa92fbbf382b65d30eb61b8973ac0b85b82ddb36`.
- `action-events.json` (dua salinan) sha256 `7c3a69fed7994332f6a9212b01c02d597d2b97926543af1299153c2de4a5fb71` — tidak diubah.

### Riwayat run 16/17/18 dan kamera A163

| Run | Source | Kamera A163 seg2 (11849–11939) | Hasil |
|---|---|---|---|
| 16 (v18d) | `ff67b315` | `action-events`: dist 2.3, off `[-0.55,0.02,0]` (tanpa override world.ts) | framing aman baseline; label kecil |
| 17 (v18e) | `53853814` | override world.ts: dist 1.92, off `[-0.41,-0.03,0]` | label terpotong tepi kiri-bawah; dibatalkan |
| 18 (v18e2) | `91308128` | override world.ts: dist 2.10, off `[-0.50,-0.08,0]` | label masih tidak terbaca; tokoh tepi kanan lebih terpotong |

Akar masalah framing: v18e menambah override `cal` untuk `A163 seg2` di loop `camAlt` `world.ts` (zoom 2.3→2.10 lalu 1.92 di run 17). Override itu mengganti `dist`/`off` dari `action-events.json`. Framing run 16 (`dist 2.3`, `off [-0.55,0.02,0]`) adalah konfigurasi terakhir yang terbukti aman.

## 2. Perubahan yang dilakukan

1. `remotion-project/src/videos/dontol2/world.ts`
   - Hapus override `cal` A163 seg2; loop `camAlt` kembali memakai `dist`/`off` dari `action-events.json` (run 16: dist 2.3, off `[-0.55,0.02,0]`). Tidak ada zoom/pan baru.
2. `remotion-project/src/videos/dontol2/build.ts` — desain ulang tekstur `d2SingleLabel`:
   - Kanvas tetap 1024×640, isi dua baris tetap `SUKAMAJU` dan `AGN-SKM-02`.
   - Latar `#fffdf4`, border tipis 10 px `#7f1a13` (padding besar dibuang).
   - Font tebal 700 200 px Arial/sans-serif, lebar tiap baris ~96% area (980 px), stroke 14 px agar lebih tebal saat diperkecil, tinggi glyph diregangkan maksimal 1.6× (condensed) mengisi tinggi label.
   - Warna teks: `SUKAMAJU` `#8a1711` (merah gelap), `AGN-SKM-02` `#141018` (hampir hitam) — kontras tinggi.
3. `remotion-project/src/videos/dontol2/lensblur.ts` + `Bridge.tsx`
   - Tambah setter `nearScale` pada `LensBlurEffect`/`LensBlur`.
   - Hanya untuk frame A163 seg2 `11849–11939`, `nearScale` diturunkan `1.2 → 0.2`; blur latar (`cInf`) tidak diubah. Ini menghapus smear near-field DOF pada label foreground tanpa mengubah kamera.
4. `render-request.json`: trigger 12, `release_tag dontol2-animatic-v18e3`.
5. Bukti dan tool QC: `episode/qc/qc-anim-v18e3/evidence/`, `tools/qc_anim_v18e3.py`, laporan ini.

## 3. Akar masalah label 11879

1. **Tipografi lama kekecilan**: tekstur 1024×640 memakai font 136 px/108 px dengan border 20 px dan margin besar; kartu label hanya ~58 px di 640×360 sehingga tinggi glyph ~5–6 px.
2. **Near-field DOF**: label ada di foreground (lebih dekat dari bidang fokus Dontol/Dimas/buku). `cInf` scene `agen-sore` = 15 dan `nearScale` = 1.2 membuat tepi teks smear; bahkan setelah diperbesar 8× garis huruf kabur.
3. Rotasi/perspektif label (propRotZ 0.71 dari `action-events`) membuat teks miring; tidak diubah karena `action-events.json` dilarang diubah.

## 4. Pendekatan desain label yang diuji

- Uji 1: tanpa desain baru, hanya zoom kamera (run 17/18) → gagal (teks tetap blur, tokoh terpotong).
- Uji 2: desain baru (font besar/tebal/kontras, padding minimal, condensed) tanpa perubahan DOF → teks terbaca pada render tanpa lens blur, tetapi masih smear dengan DOF aktif.
- Uji 3 (dipakai): desain baru + `nearScale 0.2` hanya di A163 seg2 → `SUKAMAJU` dan `AGN-SKM-02` terbaca pada 640×360; blur latar tetap; kamera kembali ke run 16.

## 5. Hasil Target 1 — label 11879 terbaca: PASS (self-QC)

Bukti 640×360 asli (bukan hanya crop):
- `episode/qc/qc-anim-v18e3/evidence/A163-11879.png` — kedua baris terbaca.
- `episode/qc/qc-anim-v18e3/evidence/label-11879-zoom5x.png` — crop 5× untuk memeriksa bentuk huruf.
- Pembanding: `before-run16-11879.png`, `before-run18-11879.png`.
- Sekuens A163: `A163-11819.png`, `A163-11849.png`, `A163-11860.png`, `A163-11890.png`, `A163-11939.png` — label tetap utuh/terbaca; tidak ada crash/tabrakan objek.

Framing: `dist 2.3`, `off [-0.55,0.02,0]` = run 16. Dimas (topi merah) utuh di tengah; Dontol (hijau) terlihat di tepi kanan sama seperti baseline run 16 (tidak lebih terpotong seperti run 17/18). Tidak ada zoom/pan baru.

Bukti dari MP4 release run 19 (640×360, h264): `episode/qc/qc-anim-v18e3/evidence-ci/A163-11879.png` + `evidence-ci/label-11879-zoom5x.png`; sekuens `A163-11849.png`, `A163-11860.png`, `A163-11890.png`, `A163-11939.png`. Pada frame 11879 hasil CI, `SUKAMAJU` terbaca jelas; `AGN-SKM-02` terbaca (lebih lembut karena kompresi h264 640×360, tetapi bentuk hurufnya dapat dibaca).

## 6. Hasil Target 2 — label peek 12088–12105: PASS (self-QC)

- Diperiksa 640×360: `12080`, `12085`, `12088`, `12090`, `12094`, `12097`, `12100`, `12105`.
- Pada `12088`, `12090`, `12094`, `12097`, `12100`, `12105`: tidak ada kartu putih di belakang bahu/lengan Nadia. Buku `AGN-SKM-01` tetap tampil, staging Nadia/Dontol tidak berubah. Guard visibility v18e `effStill === 5` (label 12088–12120, laptop-nadia 12088–12093, laptop-agen-h01 12088–12240) tetap utuh.
- Bukti lokal: `episode/qc/qc-anim-v18e3/evidence/target2-*.png`.
- Bukti CI run 19: `episode/qc/qc-anim-v18e3/evidence-ci/peek-12088.png`, `peek-12090.png`, `peek-12094.png`, `peek-12097.png`, `peek-12100.png`, `peek-12105.png` — bersih. Frame 12094–12105 identik dengan run 18 (diff 0).

## 7. Regresi, TypeScript, kontrak

- A161: `11698`, `11710`, `11720`, `11730` — label baru terbaca, tidak menutup wajah/tabrakan. A162: `11779` — label terbaca.
- Validator kontrak animasi: **PASS** (`script_sha256=c5c31e93…bec4`, beats=7 scenes=52 visuals=52 actions=250 holds=0 fps=30 total_frames=20014).
- `npx tsc --noEmit`: **exit 0**.
- Tidak ada perubahan `action-events.json`, `SCRIPT.md`, `script-lock.json`.
- `d2SingleLabel` juga dipakai label paket di adegan lain; diff run 18 → run 19 menunjukkan 270/20014 frame berubah (ambang >8% piksel) tersebar di beberapa segmen. Sampel frame dari tiap klaster perubahan diperiksa lewat `evidence-ci/regression-contact-sheet.png`: tidak terlihat tabrakan/objek rusak. Label lain di luar A161/A162/A163 belum diverifikasi satu per satu.
- Diff animatic run 18 → run 19: `episode/qc/qc-anim-v18e3/diff-v18e2-vs-v18e3.json`; ffprobe: `episode/qc/qc-anim-v18e3/ffprobe-v18e3.json`.

## 8. Render run 19

- Workflow run `52772270412` (run number 19), branch `validation/dontol-rick-clips-dadcda38`, source `7ce30c9d`, trigger 12.
- Status: **completed / success**, 91/91 job sukses (89 chunk + Merge + verify), `updated_at 2026-12-30T15:00:12Z`.
- Release: `dontol2-animatic-v18e3-run19` — https://github.com/nikmatpertama-sys/Fiksi/releases/tag/dontol2-animatic-v18e3-run19
- MP4: https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v18e3-run19/dontol2-animatic.mp4 — 12.750.759 byte (12,16 MiB), sha256 `a0a0925f518ae7f8fa7f7c73ed73405cedd3de356e429327b79ac91b156d2696`, 640×360, h264 yuvj420p, 30 fps, 20.014 frame, durasi 667,133 dtk, silent.
- Ringkasan diff vs run 18 (`df9d37fa…fe7`, 12.715.392 byte): 270/20014 frame berubah (>8% piksel), median mean-abs-diff 1,516; klaster utama 11850–11955 (pemulihan kamera + label A163). Target 2 `12094–12105` identik (diff 0); `12088–12090` bersih. Sampel regresi lain: `evidence-ci/regression-contact-sheet.png`.

## 9. Daftar file berubah

Kode:
- `dontol-episode-export-243/remotion-project/src/videos/dontol2/world.ts`
- `dontol-episode-export-243/remotion-project/src/videos/dontol2/build.ts`
- `dontol-episode-export-243/remotion-project/src/videos/dontol2/lensblur.ts`
- `dontol-episode-export-243/remotion-project/src/videos/dontol2/Bridge.tsx`
- `dontol-episode-export-243/render-request.json`

QC/dokumen:
- `dontol-episode-export-243/episode/qc/qc-anim-v18e3/` (evidence)
- `dontol-episode-export-243/tools/qc_anim_v18e3.py`
- `dontol-episode-export-243/episode/qc/V18E3-REPORT.md`
- `dontol-episode-export-243/GITHUB-ACTIONS-RENDER.md` (riwayat run)

## 10. Verifier independen

Tidak tersedia verifier independen non-implementer. Sesuai instruksi, Gate 5 ditandai **UNVERIFIED**; semua hasil di atas adalah self-QC implementer.

## 11. Status gate

- Target 1 (framing A163 + label 11879): **PASS (self-QC)**.
- Target 2 (close-up Nadia/Dontol 12088–12105): **PASS (self-QC)**.
- Gate 5 (verifier independen): **UNVERIFIED**.
- Gate 6/7 (audio/subtitle): **UNVERIFIED**.
- Gate 8 (final 1280×720 Tahap 8): **BLOCKED**.
- Tidak merge ke `main`.

## 12. Branch dan commit

- Branch: `validation/dontol-rick-clips-dadcda38`.
- Commit source/trigger: `7ce30c9d90e6d79422d8d526234297bf049c4427`.
- Commit laporan: `lihat commit setelah 7ce30c9d` (ditambahkan bersama laporan, tool QC, diff, dan evidence CI).
