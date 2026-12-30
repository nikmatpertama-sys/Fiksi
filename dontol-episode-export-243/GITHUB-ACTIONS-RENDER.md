# GitHub Actions render — proyek episode Dontol v15

Alur render memakai template skill Fiksi (`fiksiGPT/references/github-render.yml`
dan `fiksiGPT/references/github-render/scripts/`) yang disalin ke repo ini:

- Workflow: `.github/workflows/render.yml` (salinan template skill, disesuaikan
  hanya pada lokasi proyek Remotion `dontol-episode-export-243/remotion-project`
  dan pemicu `push` untuk `dontol-episode-export-243/render-request.json`
  supaya bisa jalan dari agen tanpa token).
- Script runner: `remotion-project/scripts/` (`render-animatic-chunk.sh`,
  `render-chunk.sh`, `render-still.sh`, `verify-chunks.sh`, `merge-final.sh`,
  `decode-assets.sh`) — salinan persis template skill.
- Repo render utama tetap `nikmatpertama-sys/cerita-fiksi-render`; proyek ini
  memakai workflow yang sama untuk eksekusi.

## Pemicu

1. `workflow_dispatch` (manual/API): input sama seperti template skill
ditambah `release_tag` (prefix tag release hasil merge).
2. Push-request (khusus repo episode ini): `push` ke branch **`main` atau
`validation/**`** yang hanya mengubah
`dontol-episode-export-243/render-request.json` menjalankan workflow dengan
nilai dari file itu. Push kode ke file lain tidak memicu render. Field yang
dibaca: `mode`, `merge_mode`, `episode`, `composition`, `total_frames`,
`chunk_frames`, `still_frames`, `only_chunk`, `release_tag`.

Efek samping: job merge memublikasikan hasil gabungan sebagai GitHub Release
asset **publik** (tag `<release_tag>-run<run_number>`) bila repo publik.
Dokumentasi lengkap: `fiksiGPT/references/github-render.md` bagian "Varian
repo episode: push-request".

```json
{
  "mode": "animatic",
  "merge_mode": "animatic",
  "episode": "dontol2",
  "composition": "Dontol2Anim",
  "total_frames": 20014,
  "chunk_frames": 225,
  "still_frames": "0",
  "only_chunk": "",
  "release_tag": "dontol2-animatic-v15"
}
```

- Animatic internal full episode (Gate Animatic): `mode=animatic`,
  `merge_mode=animatic`, 640x360, 30 fps, silent, 20014 frame, 89 chunk @225.
- Retry satu chunk: isi `only_chunk` dengan indeks 0-based; merge dilewati.
- Render full Tahap 5: `mode=render`, `merge_mode=animation`, 1280x720.
- File final Tahap 8: `mode=render`, `merge_mode=final` (butuh
  `episodes/dontol2/subtitles.ass` + `assets/*.b64` di proyek Remotion).

## Hasil

Job matriks = `animatic job <n>` / `render job <n>`, job gabung =
`Merge (<merge_mode>)`. Job merge wajib lolos `verify-chunks.sh` dulu.
Hasil gabungan diunggah sebagai artifact GitHub (butuh login) dan release asset
publik di tag `<release_tag>-run<run_number>` dengan nama
`<episode>-<merge_mode>.mp4`, mis.
`https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v15-run3/dontol2-animatic.mp4`
(animatic) dan release asset render penuh: lihat riwayat run di bawah.

## Riwayat run v15

- Run 1 `52048666477`: gagal (paket Ubuntu `libegl1-mesa` tidak ada) → fix
  template ke `libegl1`.
- Run 2 `52048834718`: gagal (parsing CSV ffprobe kena trailing comma) → fix
  `sed 's/,$//'` di script template + proyek.
- Run 3 `52050270327` (animatic): **sukses**, 89/89 chunk, merge animatic,
  release `dontol2-animatic-v15-run3` → diverifikasi PASS (250/250 aksi,
  52/52 scene) oleh verifier fresh.
- Run 4 `52057081159` (render penuh 1280x720 Tahap 5): **sukses**, 89/89
  chunk + merge animation + verify-chunks, release asset publik
  `https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animation-v15-run4/dontol2-animation.mp4`
  (538.371.483 byte, 1280x720, 30 fps, 20.014 frame, silent). QC:
  `episode/qc/qc-anim-v15/full/QC-full-v15.md`.
- Tahap 8 final (`merge_mode=final`) BELUM bisa dijalankan: export tidak
  berisi aset Tahap 6/7 (SFX, ambience, subtitle word-aligned, logo `.b64`).

## Progres asli

Hitung job chunk dari API run (job `prepare`/`merge` tidak dihitung):

```
GET https://api.github.com/repos/nikmatpertama-sys/Fiksi/actions/runs/<run_id>/jobs
```

Atau dari skill: `REPO=nikmatpertama-sys/Fiksi bash fiksiGPT/references/github-render/scripts/github-render.sh progress <run_id>`
(butuh `gh` untuk helper; tanpa `gh` pakai API di atas).

## Riwayat run v16 (branch validasi/dontol-rick-clips-dadcda38)

- Run 7 `52295279729` (trigger 2, source `18950136`): 89 chunk sukses; job 56 tertahan lama di checkout lalu selesai; release `dontol2-animatic-rcfix2-run7` (layout POV lama, tidak dipakai).
- Run 8 `52299809864` (trigger 3, chunk 450, source `34d13f26`): sukses; QC frame menemukan teks kedua POV tertutup kolom balasan.
- Run 9 `52303651094` (trigger 4, source `9488bdf2`, chunk 225): 89/89 chunk + merge sukses, verify-chunks lolos. Release PUBLIK tag validasi `dontol2-animatic-rcfix2c-run9`: https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-rcfix2c-run9/dontol2-animatic.mp4 (23.914.504 byte, sha256 `7c5570be…f7f9a6`, 640x360, 30 fps, 20.014 frame, silent). QC self: `episode/qc/qc-anim-v16/VERIFIER-ANIMATIC.md`.
- Full 1280x720 Tahap 5 dan final Tahap 8 BELUM dirender: Gate 5/6/7 belum PASS independen; `merge-final.sh` final sekarang fail-closed lewat `episode/qc/qc-gates.json`, dan workflow tidak memublikasikan final otomatis.

## Riwayat run v17 (branch validasi/dontol-rick-clips-dadcda38)

- Run 10 `52313605536` (trigger 5, source `be5ea1e2`, chunk 225): 91/91 job sukses (89 chunk + merge + verify-chunks). Release PUBLIK tag validasi `dontol2-animatic-rcfix2d-run10`: https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-rcfix2d-run10/dontol2-animatic.mp4 (24.086.172 byte, sha256 `d4f2cfab…8b4e8`, 640x360, 30 fps, 20.014 frame, silent). Isi: layered 2.5D character views + UI POV tetap.
- SFX v17 (`sfx.ogg.b64`) belum masuk animatic (internal silent); mix final belum dibuat.
- Full 1280x720 Tahap 5 dan final Tahap 8 BELUM dirender: Gate 5/6/7 belum PASS independen; verifier independen belum tersedia.

## Riwayat run v18 (branch validation/dontol-rick-clips-dadcda38)

- Run 10 `52313605536` (trigger 5, source `be5ea1e2`): baseline v17, 91/91 job sukses.
- Insiden: push v18 pertama (`cloud_git push` tanpa parameter branch) mendorong `776a42e7` ke `main`. Mitigasi: commit `39b47f6a` di-push ke `main` dengan tree identik `dadcda38` (`f5b8acf0…`); SHA main sekarang `39b47f6a` + 2 commit tambahan. Maintainer perlu force-reset main ke `dadcda38` (lihat `episode/qc/VALIDATION-LEDGER-FREEBUFF6.md` §3).
- Run 11 `52348714407` (main, source `776a42e7`): sukses; efek samping insiden, tidak dipakai.
- Run 12 `52349049561` (validasi, source `776a42e7`, trigger 6, chunk 225): sukses. Release `dontol2-animatic-v18-run12`: https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v18-run12/dontol2-animatic.mp4 (12.712.703 byte, sha256 `dd78d683…d3ee81`, 640×360, 30 fps, 20.014 frame, silent). Inspeksi frame: A161 label masih tertutup sebagian → v18b.
- Run 13 `52349560457` (main, source `39b47f6a`): sukses; efek samping insiden (kode = isi dadcda38), release `dontol2-animatic-rcfix2d-run13` tidak dipakai.
- Run 14 `52362963701` (validasi, source `37446a57`, trigger 7, chunk 225): **91/91 job sukses** (job 84 tertahan lama di apt-get lalu selesai). Release `dontol2-animatic-v18-run14`: https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v18-run14/dontol2-animatic.mp4 — 12.715.137 byte, sha256 `13a8837c62df482bef93265b7eca919a7553106af25d7fd1549edb780f4e8e9b`, 640×360, 30 fps, 20.014 frame, silent. Inspeksi frame: A161 masih FAIL (label terpotong tepi bawah); A118 PARTIAL.
- Full 1280×720 Tahap 5 dan final Tahap 8 BELUM dirender: Gate 5/6/7 belum PASS independen; `merge-final.sh` fail-closed; verifier independen belum tersedia.

## v18e / v18e2 (30 Des 2026)
- Run 17 `52750041995` (validasi, source `53853814`, trigger 10): 91/91 sukses. Release `dontol2-animatic-v18e-run17`: https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v18e-run17/dontol2-animatic.mp4 (12.709.545 byte, sha256 `94cad1165b676dc0a1b14095d57905bf9c3b8d02aa6cb5a7a67fa2c47a6b785c`). Label peek 12088–12097 bersih, tetapi kalibrasi A163 (dist 1.92) memotong label di tepi kiri-bawah → dibatalkan.
- Run 18 `52759645008` (validasi, source `91308128`, trigger 11): 91/91 sukses. Release `dontol2-animatic-v18e2-run18`: https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v18e2-run18/dontol2-animatic.mp4 (12.715.392 byte, sha256 `df9d37fae31f3aba6ee8871cd8af771497bb324c4cfe3235ff9ecbde630adfe7`, 640×360, 30 fps, 20.014 frame, silent). Laporan: `episode/qc/V18E-REPORT.md`.

## v18e3 (30 Des 2026)
- Run 19 `52772270412` (validasi, source `7ce30c9d`, trigger 12): **91/91 job sukses** (89 chunk + Merge + verify), selesai `2026-12-30T15:00:12Z`. Release `dontol2-animatic-v18e3-run19`: https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v18e3-run19/dontol2-animatic.mp4 (12.750.759 byte, sha256 `a0a0925f518ae7f8fa7f7c73ed73405cedd3de356e429327b79ac91b156d2696`, 640×360, h264 yuvj420p, 30 fps, 20.014 frame, silent). Isi: framing A163 dikembalikan ke run 16 (dist 2.3, off `[-0.55,0.02,0]`), label `d2SingleLabel` didesain ulang, `nearScale` 0.2 hanya A163 11849–11939. Laporan: `episode/qc/V18E3-REPORT.md`. Gate 5/6/7 tetap UNVERIFIED; Gate 8 BLOCKED.

## v18e4 (30 Des 2026)
- Run 20 `52784259898` (validasi, source `84581110`, trigger 13): **91/91 job sukses** (job 60 sempat lama di install apt lalu selesai), `created_at 2026-12-30T15:46:57Z`, `updated_at 2026-12-30T16:48:15Z`. Release `dontol2-animatic-v18e3-run20`: https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v18e3-run20/dontol2-animatic.mp4 (12.625.695 byte, sha256 `4505e05757fed579465046313f4f8e7e400be7ee2f2c49b7d5ec547c65eff46c`, 640×360, h264 yuvj420p, 30 fps, 20.014 frame, silent). Isi: kamera A163 (11819–11939) memakai anchor statis full-body `(0.25,0.66,-0.95)` + `dist 3.0` sehingga Dontol/Nadia utuh dengan ruang aman; skala label paket `setAgenGeser` 1.42→1.85; label redesign + `nearScale` 0.2 dipertahankan; Target 2 guard tidak diubah. Target 1 & Target 2 PASS self-QC; Gate 5/6/7 UNVERIFIED; Gate 8 BLOCKED. Laporan: `episode/qc/V18E4-REPORT.md`.
