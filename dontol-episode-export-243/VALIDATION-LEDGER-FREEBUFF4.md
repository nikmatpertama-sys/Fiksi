# Laporan lanjutan validasi Freebuff2 — Dontol2 v16 (branch validasi saja)

Laporan ini melanjutkan `VALIDATION-LEDGER-FREEBUFF3.md` tanpa menghapus
riwayat. `main` tidak disentuh.

## 1. Branch dan HEAD

- Branch: `validation/dontol-rick-clips-dadcda38`.
- HEAD awal (remote): `3265ee61bad28f83e18dc851d1040300c54392c8` (sesuai laporan Freebuff3).
- Rentang commit sesi ini: `18950136` (POV+gerak), `83dceac0` (alignment+guard),
  `230f02d6` (bersih pyc), `write-qc-gates/qc-gates` (manifest awal),
  `34d13f26` (trigger 3), `9488bdf2` (layout POV + trigger 4), commit dokumen/QC
  terakhir (lihat `git log`).
- `main` tetap `dadcda38c3e5bd35e4d8051d58905623271acec9`; tidak merge/cherry-pick/push ke main.
- `script/SCRIPT.md` dan `script/script-lock.json` tidak diubah (sha256 SCRIPT
  `c5c31e93…` sama; dicek di `episode/qc/qc-gates.json`).

## 2. File source berubah + akar masalah

| File | Akar masalah | Perubahan |
|---|---|---|
| `remotion-project/src/videos/dontol2/PhonePov.tsx` (baru) + `Bridge.tsx` | Ponsel Raka di V028–V030 hanya kartu kecil di dada Dontol; penonton harus membaca sambil menebak latar | Overlay layar penuh V029 frame 10309–10669: chat "Grup Kantor"/Raka, teks persis naskah, bubble masuk, sorot kalimat perintah, jempol mendekat lalu berhenti di atas kolom balasan (tanpa mengetik, tanpa pesan/avatar/status tambahan); potong balik ke 3D pada A140 (reaksi Dontol/Nadia, V030). |
| `remotion-project/src/videos/dontol2/world.ts` | (a) jalan hanya translasi pose; (b) kartu menoleh rotY hingga 1,02 rad memipih; (c) motor meluncur tanpa roda berputar; (d) wajah selalu terbuka | (a) bob + lean sinkron phase langkah; (b) kompensasi lebar `1/cos(yaw)` maks 1,32x; (c) roda motor (torus r=0,3 m) berputar `-jarak/0,3`; (d) kedip alami periodik kuantisasi 0/0,5/1. |
| `episode/vo-final/word-alignment.json`, `tools/voice_align_v16.py` | 71 kata gap-fill interpolasi (5%) | whisper small word_timestamps + cocok karakter ke teks terkunci; **1.408/1.413 (99,6%) langsung**, **5 gap-fill** dari transisi energi nyata, ditandai `uncertain`. |
| `remotion-project/episodes/dontol2/subtitles.ass` | 16 batas drift >0,2 dtk vs energi | 239 frasa (teks tetap sama persis script), 0 overlap, 121 batas ditempel ke onset/offset energi; 464 batas transisi energi drift median 0,043 / maks 0,20 dtk / **0 di atas 0,2**; 13 batas ucapan kontinu diverifikasi dari kata. |
| `remotion-project/scripts/merge-final.sh` + 2 salinan skill | mode final hanya cek file ada | penjaga fail-closed lewat `episode/qc/qc-gates.json`: Gate 5/6/7 wajib PASS, verifier ≠ implementer, evidence ada, SHA256 subtitle/VO/SFX/ambience/logo + kemasan `.b64` cocok. |
| `.github/workflows/render.yml` | final otomatis dipublikasikan sebagai release publik | langkah publish diberi `if: merge_mode != 'final'`; final hanya artifact terautentikasi, publikasi butuh persetujuan eksplisit user. |
| `tools/write-qc-gates.py`, `episode/qc/qc-gates.json`, `tools/qc_anim_v16.py`, `tools/audio_gate6_audit.py`, `episode/qc/AUDIO-GATE6-AUDIT.md`, `episode/qc/qc-anim-v16/*`, `fiksiGPT/CHANGELOG-STIKILAT.md` | bukti + manifest + pelajaran | lihat bagian 4/6/7. |

## 3. Before/after (bukti frame animatic)

Semua frame di `episode/qc/qc-anim-v16/evidence/` (34 JPEG). Animatic pembanding
run 6 (Freebuff3) tersimpan di luar repo (`work/anim/v6-animatic.mp4`).
Detail per item ada di `episode/qc/qc-anim-v16/VERIFIER-ANIMATIC.md`.

- **POV HP:** before = ponsel kartu kecil di dada (frame run 6 `f10140`); after = layar penuh chat (10330, 10460, 10540, 10620, 10668), cut balik reaksi 10675/10720.
- **A027:** 1938→1962→1986 papan membesar halus, teks terbaca.
- **A161:** 11658/11710/11739 label "SUKAMAJU AGN-SKM-02" tajam, DOF ikut fokus.
- **S052:** 18450/18750/19000/19500/20000 tanaman foreground kanan tidak menutupi aktor.
- **Motor:** 5020/5060/5100 helm 3D terbaca, roda berputar.
- **Jalan:** 10830/13250/13320/16200/16260/18800/19500 pose langkah + bob/lean; tidak ada kartu tipis.
- **Facing/mirror/volume:** rotY tidak lagi memipih (kompensasi lebar); belum ada rig 2.5D berlayer — **sebagian**, jujur belum setara Rick Clips.
- **Table collision, prop grip/release, ekspresi halus:** tidak ada pelanggaran baru di frame yang diperiksa; belum diaudit tuntas seluruh 52 scene.

## 4. Render animatic + QC

- Run 6 (Freebuff3, baseline): `52184367484`, release `dontol2-animatic-rcfix-run6`.
- Run 7 `52295279729` (trigger 2, source `18950136`): 89 chunk sukses walau job 56 tertahan lama di checkout; release `dontol2-animatic-rcfix2-run7` (layout POV lama, tidak dipakai sebagai hasil akhir).
- Run 8 `52299809864` (trigger 3, chunk 450, source `34d13f26`): sukses; QC frame menemukan kalimat kedua tertutup kolom balasan → layout diperbaiki.
- **Run 9 `52303651094` (trigger 4, source `9488bdf2`)**: 89/89 chunk + merge sukses, verify-chunks lolos.
  - Release PUBLIK (tag VALIDASI): https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-rcfix2c-run9/dontol2-animatic.mp4
  - 23.914.504 byte, SHA256 `7c5570be8b6356555a8e6d7c9b47102c100fa7320f90050d93f785a6c9f7f9a6`
  - h264 640x360, `30/1` fps, 20.014 frame, 667,133 dtk, silent.
- Diff run 6 → run 9: median 3,68/frame; S029 maks 97,9 (362 frame >4), S048 19,1, S016 16,3, S047 15,0, S044 14,8, S052 13,6 (`diff-v6-v16.json`, `scene-diff-v6-v16.json`).
- Full-quality 1280x720 Tahap 5 **TIDAK** dirender: menunggu Gate 5 independen PASS.
- Release lama tidak ditimpa/dihapus.

## 5. Gate status (terpisah)

| Gate | Status | Bukti/alasan |
|---|---|---|
| Gate 5 animatic | **UNVERIFIED** (self-QC PASS) | Frame + metadata + diff diperiksa sesi yang sama dengan implementer; tidak ada verifier fresh terpisah. |
| Gate 6 audio SFX/ambience | **UNVERIFIED** | SFX `-34,2 LUFS`, peak `-10,2 dBFS`; 132 event, hanya 36/250 aksi (14,4%) punya SFX ≤0,20 dtk dari contact, median jarak 2,618 dtk, 45/132 event dekat batas aksi (≤0,25 dtk) → sinkron belum terbukti. Ambience `-35,2 LUFS` (≤ VO−12), per scene −44,5…−36,6 dB RMS. Tanpa uji dengar. Tidak ada musik. |
| Gate 7 subtitle | **UNVERIFIED** (self-check PASS) | 239 frasa, 0 overlap, teks = script (1430 kata); drift energi 464 batas median 0,043 / maks 0,20 / 0 di atas 0,2; 13 batas ucapan kontinu dari kata; 1.408/1.413 kata langsung, 5 gap-fill bertanda uncertain. Verifier terpisah belum ada. |
| Gate 8 final | **BLOCKED** | Gate 5/6/7 belum PASS independen; manifest `qc-gates.json` sengaja tidak PASS; `merge_mode=final` belum dijalankan. |

## 6. Manifest final merge guard

- `episode/qc/qc-gates.json` dibuat `tools/write-qc-gates.py`: status gate,
  implementer vs verifier, evidence, SHA256 decoded + packed untuk subtitle, VO,
  SFX, ambience, logo.
- Uji: manifest hilang → tolak; file belum decode → tolak; Gate 5 UNVERIFIED →
  `final merge ditolak: gate5 status=UNVERIFIED (harus PASS)`; manifest uji
  sementara semua PASS + hash cocok → `final gate guard PASS...` lalu berhenti
  di `no chunk chunks in out/chunks/`. Jadi fail-closed bekerja; final tidak
  pernah dibuat.

## 7. Statistik audio

Lihat `episode/vo-final/alignment-report-v16.json` dan
`episode/qc/audio-gate6-audit.json` + `episode/qc/AUDIO-GATE6-AUDIT.md`.
Ringkas: kata 1.413 (1.408 langsung, 5 gap-fill uncertain); frasa 239 (0 overlap,
durasi 0,30–4,95 dtk); drift energi maks 0,20 dtk (0 >0,2); SFX 132 event,
36/250 aksi cocok contact ≤0,2 dtk; ambience memenuhi batas level, belum uji
dengar.

## 8. Link

- Branch: `validation/dontol-rick-clips-dadcda38` (commit terakhir lihat `git log`).
- Workflow run 9: https://github.com/nikmatpertama-sys/Fiksi/actions/runs/52303651094
- Release animatic PUBLIK (tag validasi): `dontol2-animatic-rcfix2c-run9`.
- Release sebelumnya tetap ada: `dontol2-animatic-rcfix-run6`, `dontol2-animatic-rcfix2-run7`, `dontol2-animatic-rcfix2b-run8`.

## 9. Masalah visual yang masih tersisa

1. Verifier independen belum ada → Gate 5 belum PASS independen; full render belum.
2. Karakter masih kartu billboard 2D; belum ada rig 2.5D berlayer dengan view
   front/3-4/side dan transisi hadap bertahap.
3. Motor: roda berputar + suspensi kecil, tetapi penunggang masih menempel kaku;
   belum ada animasi naik/turun kaki terpisah.
4. Jalan: bob/lean + stride card sudah ada, tetapi foot planting belum articulated.
5. Ekspresi: preset + kedip; belum ada morph alis/mulut halus.
6. Table collision dan grip/release prop belum diaudit tuntas seluruh scene.
7. SFX belum sinkron per aksi dan belum diuji dengar; Gate 6 tetap UNVERIFIED.
8. Tidak ada klaim setara Rick Clips; perubahan ini peningkatan terukur, bukan
   pencapaian kualitas penuh.
