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

`push` ke `main` yang mengubah `dontol-episode-export-243/render-request.json`
menjalankan workflow dengan nilai dari file itu. `workflow_dispatch` manual
dengan input template yang sama juga tetap tersedia.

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
`https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v15-run3/dontol2-animatic.mp4`.

## Progres asli

Hitung job chunk dari API run (job `prepare`/`merge` tidak dihitung):

```
GET https://api.github.com/repos/nikmatpertama-sys/Fiksi/actions/runs/<run_id>/jobs
```

Atau dari skill: `REPO=nikmatpertama-sys/Fiksi bash fiksiGPT/references/github-render/scripts/github-render.sh progress <run_id>`
(butuh `gh` untuk helper; tanpa `gh` pakai API di atas).
