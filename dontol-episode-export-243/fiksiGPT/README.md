# Fiksi — paket skill portabel

Folder `fiksiGPT/` adalah skill Fiksi lengkap: pipeline produksi video Cerita
Fiksi landscape 1280×720 dari Tahap 1 (naskah) sampai Tahap 9 (judul,
thumbnail, caption, serah terima), dengan trigger **`cf`**.

Status arah: **Stikilat** untuk cerita, **Rick Clips** untuk visual,
karakter, animasi, komposisi, dan kamera. Nilai CAS lama adalah
arsip/default teknis opsional, bukan gate estetika; kontrak teknis
renderer tetap berlaku.

## Isi paket

| Path | Fungsi |
|---|---|
| `SKILL.md` | Skill utama: runbook `cf`, Protokol Muse A–E, arah kreatif Stikilat/Rick Clips, Tahap 1–9, gate, QC berlapis. |
| `CHANGELOG-STIKILAT.md` | Riwayat perubahan skill dan keputusan konflik. |
| `references/muse-protocol.md` | Protokol eksekusi A–E, kosakata status, template laporan. |
| `references/qc-berlapis.md` | QC lapisan struktural/semantik/perseptual/audio, aksi kritis, template bukti. |
| `references/arah-kreatif-stikilat-rick-clips.md` | Panduan arah cerita Stikilat + visual/kamera/subtitle Rick Clips, prioritas aturan, status CAS, label bukti; aturan lama billboard tidak berlaku di mode rebuild. |
| `references/visual-rebuild-spec.md` | Spec mode FULL VISUAL REBUILD (`cf <episode> --rebuild-visual`): arsitektur 3D modular, larangan aset lama, Gate A/B/C, persetujuan user. |
| `references/visual-qc-repair-templates.md` | Template `scene-lock.json`, `allowed-scene-changes.json`, `failure-clusters.md`, `action-proof.csv`. |
| `references/validate-animation-contract.py` | Validator struktural kontrak animasi (bukan bukti visual). |
| `references/compare-visual-qc.py` | Pemeriksa regresi aksi/scene-lock antar baseline. |
| `references/check-skill-integrity.py` | Cek integritas paket: frontmatter, tautan referensi, mirror wajib, ZIP wajib, secret. |
| `references/github-render.md`, `github-render.yml`, `github-render/` | Template GitHub Actions render (stills/animatic/render, merge `animatic`/`animation`/`final`). |

## Cara pasang

1. Salin seluruh folder `fiksiGPT/` ke lokasi skill mesin yang dipakai, mis.
   `~/workspace/custom-skills/fiksiGPT/` (lokasi default lama) atau lokasi
   skill lain yang dibaca agent. Jangan menyalin `SKILL.md` saja: seluruh isi
   `references/` wajib ikut karena dirujuk langsung oleh `SKILL.md`.
2. Pastikan `SKILL.md` berada tepat di `fiksiGPT/SKILL.md` dan semua path
   `references/...` ada relatif terhadap folder skill itu.
3. Prasyarat pipeline (lihat bagian "Cek kesiapan" di `SKILL.md`): Node,
   Python 3, ffmpeg; referensi teknis lama (opsional) dan humanizer bila
   tersedia di mesin; repo render GitHub terpisah untuk komputasi berat;
   kredensial VO hanya lewat secure entry (jangan di file/chat/repo).
4. Pemicu: tulis **`cf`** untuk pipeline penuh, atau **`cf <nama-episode>`**
   untuk melanjutkan episode dari QC terakhir. Untuk merombak fondasi visual
   dari naskah, tulis **`cf <nama-episode> --rebuild-visual`** (atau "rombak
   visual"/"buat ulang seluruh adegan"): mode ini mengoverride resume aset
   lama, mewajibkan karakter 3D bervolume ber-rig, dan **melarang render full
   episode sebelum Gate A/B/C lulus verifier fresh + persetujuan visual user**.
   Status akhir wajib membedakan `SKILL REVISED`, `ENGINE IMPLEMENTED`,
   `PROOF RENDERED`, dan `VISUAL GATE PASS`.
5. Jalankan cek integritas dari root repo:

   ```bash
   python fiksiGPT/references/check-skill-integrity.py --root .
   ```

   Skrip memeriksa frontmatter, keberadaan file yang dirujuk `SKILL.md`,
   daftar dan isi mirror (`skill/fiksiGPT/` di repo ini = mirror
   `dontol-episode-export-243/skill/fiksiGPT/`),
   validitas dan isi ZIP `fiksi1.zip` (termasuk nama entri ganda, file
   ekstra/hilang, entri di luar akar `fiksiGPT/`), dan pola secret
   sederhana. Mirror dan ZIP wajib ada; keduanya hilang = FAIL. Exit 0 =
   semua PASS. Flag `--skip-mirror` / `--skip-zip` hanya untuk mode
   eksplisit dan dicetak SKIP, bukan PASS.

## Paket ZIP

`fiksi1.zip` di root repo adalah paket distribusi skill. Isinya folder
`fiksiGPT/` lengkap dan harus identik dengan folder kanonis setelah perubahan
apa pun. Perbarui ZIP sesudah file sumber final, lalu jalankan ulang cek
integritas.

## Yang tidak termasuk

- Data episode, naskah, aset, atau render episode Dontol (ada di folder
  `dontol-episode-export-243/` dan bukan bagian paket skill).
- `node_modules`, cache, file sementara, atau media hasil render.
- Secret, token, API key, atau kredensial.

## Versi

Versi dan keputusan perubahan dicatat di `CHANGELOG-STIKILAT.md`.
