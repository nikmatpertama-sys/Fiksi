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
