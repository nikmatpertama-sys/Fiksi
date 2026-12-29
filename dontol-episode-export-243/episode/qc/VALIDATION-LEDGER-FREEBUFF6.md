# Ledger validasi v18 (Freebuff6) — Dontol2

Tanggal: 2026-12-28. Branch kerja: `validation/dontol-rick-clips-dadcda38`.
Semua status di bawah = self-QC implementer; verifier independen belum ada.

## 1. Aturan yang dijaga

- `script/SCRIPT.md` sha256 `c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4` — **tidak berubah** (dicek ulang 2026-12-28).
- `script/script-lock.json` sha256 `2b67cc594a122e9e738e75b4fa92fbbf382b65d30eb61b8973ac0b85b82ddb36` — **tidak berubah**.
- Dialog, cerita, naskah, VO, subtitle, desain karakter, aset: tidak diubah. Perubahan data hanya anchor A161 di `action-events.json` (dua salinan identik, sha256 `1c3cf74060ec273a998f521a09125800b7c79ff0e8f8e7924a2a60f600891cf8`).
- Tidak ada PASS palsu: Gate 5/6/7 tetap **UNVERIFIED** (tidak ada verifier terpisah, tidak ada uji dengar); Gate 8 **BLOCKED**.

## 2. Commit di branch validasi

| Commit | Isi |
|---|---|
| `776a42e7` | v18: profil samping saat menoleh/jalan samping, kamera statis + close-up informasi saja, dip transisi lokasi, anchor label A161 (percobaan 1) |
| `37446a57` | v18b: anchor label A161 dipindah tepat di muka paket baju (`propTo [2.5,-0.39,0.64]`, `attachOff [0.18,0.04,0]`, `handToLTo [-0.6,0.63,-0.36]`, `handToRTo [-0.24,0.63,-0.36]`), `render-request.json` trigger 7 |

## 3. Insiden `main` (harus diketahui maintainer)

- Push pertama v18 memakai `cloud_git push` **tanpa parameter branch**, sehingga HEAD (`776a42e7`) terdorong ke `main` (main sempat `dadcda38..776a42e7`).
- Tidak ada kredensial git untuk force-push; `cloud_git` menolak non-fast-forward. Mitigasi: commit `39b47f6a` ("Kembalikan isi main ke dadcda38...") di-push ke `main`. Tree `39b47f6a` **identik** dengan `dadcda38` (`f5b8acf0aa86682ab271baf4413e345e9f0fa6cd`), tetapi SHA `main` sekarang `39b47f6a` dan histori berisi 2 commit tambahan (`776a42e7`, `39b47f6a`).
- Akibat samping: run 11 (main, 776a42e7) dan run 13 (main, 39b47f6a) ikut berjalan; release run 13 `dontol2-animatic-rcfix2d-run13` merender kode lama `dadcda38` (tidak dipakai).
- **Tindakan maintainer**: `git push --force-with-lease origin dadcda38c3e5bd35e4d8051d58905623271acec9:main` (atau reset main di GitHub ke `dadcda38`). Branch validasi tidak terpengaruh.

## 4. Render animatic v18

- Run 12 `52349049561` (validasi, commit `776a42e7`, trigger 6): 91/91 job sukses. Release `dontol2-animatic-v18-run12`:
  https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v18-run12/dontol2-animatic.mp4
  640×360, 30 fps, 20.014 frame, 667,133 dtk, silent, 12.712.703 byte, sha256 `dd78d68393f3da32b173a0cb06d7e60d3f634f73c17eb19c862cdf3082d3ee81`.
  Inspeksi frame run 12 → A161 label masih tertutup sebagian → dipicu v18b.
- Run 14 `52362963701` (validasi, commit `37446a57`, trigger 7): **91/91 job sukses** (89 chunk + merge + verify-chunks; job 84 sempat tertahan lama di langkah apt-get lalu selesai). Release `dontol2-animatic-v18-run14`:
  https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v18-run14/dontol2-animatic.mp4
  12.715.137 byte, sha256 `13a8837c62df482bef93265b7eca919a7553106af25d7fd1549edb780f4e8e9b`, 640×360, 30 fps, 20.014 frame, 667,133 dtk, silent, 91/91 job sukses. Inspeksi frame run 14: A120/A162/A169/A196/A214 membaik; A161 masih FAIL (label terpotong tepi bawah, tidak terlihat saat contact) — lihat `VERIFIER-ANIMATIC-v18.md`.
- Animatic = 640×360 internal QC, silent. Full 1280×720 Tahap 5 dan final Tahap 8 **belum dirender** (Gate 5/6/7 belum PASS independen; `merge-final.sh` fail-closed).

## 5. Deliverable dan bukti

| Deliverable | File | Status |
|---|---|---|
| Kode v18 | commit `776a42e7` + `37446a57` (`world.ts`, `cast.ts`, `action-events.json` x2, `render-request.json`) | selesai, `npx tsc --noEmit` exit 0 |
| Animatic v18 penuh | `episode/qc/qc-anim-v18/animatic-full.mp4` (gitignored) + release run 14 | lihat §4 |
| Perbandingan v17 vs v18 | `qc-anim-v18/diff-v17-vs-v18.json`, `scene-diff-v17-vs-v18.json`, `diff-v6-vs-v18.json`, `scene-diff-v6-vs-v18.json`, `VERIFIER-ANIMATIC-v18.md` | ada; lihat ringkasan |
| Frame sebelum/sesudah | `qc-anim-v17/evidence/` vs `qc-anim-v18/evidence/` (termasuk A118/A120, turn, walk, motor, cut, static, 38×4 residual) | ada |
| Audit 250 aksi | `collision-grip-audit-v18.json`, `COLLISION-GRIP-AUDIT-v18.md`, `RESIDUAL-RISK-v18.md` | 0 pelanggaran data; status visual per aksi dicatat |
| 38 residual risk | `RESIDUAL-RISK-v18.md` + 152 frame bukti | 8 prioritas diperiksa frame; 30 state diperiksa frame contact (4 lembar kontak); detail before/after/end belum |
| Kamera + transisi | `v18-audit.json`, `CAMERA-TRANSITION-v18.md` | 249→45 aksi, 266→62 segmen (−76,7%), 9 cut ber-dip |
| Walking/motor/facing/prop | `v18-audit.json`, `WALKING-MOTOR-FACING-PROP-v18.md`, `VISUAL-COMPLAINTS-v18.md` | motor FIXED; jalan dan facing PARTIAL (bukti belum lengkap) |
| Gate 5–8 | `qc-gates.json` | Gate 5/6/7 UNVERIFIED, Gate 8 BLOCKED |

## 6. Cara verifikasi (ringkas)

- Data: `python3 tools/collision_grip_audit_v18.py`, `python3 tools/v18_audit.py`.
- Render: `python3 tools/qc_anim_v18.py --download` (ffprobe, diff 20.014 frame vs v17 & v6, ekstraksi frame bukti).
- Pemeriksaan visual: frame dibaca langsung (self-QC), bukan penilaian verifier independen.
- Yang **tidak** diverifikasi: uji dengar SFX/mix (Gate 6), verifikasi naskah/sync independen (Gate 7), verifikasi visual independen (Gate 5), semua piksel 20.014 frame, fase langkah Dontol/Raka, detail 30 aksi state sebelum/sesudah/selesai.
