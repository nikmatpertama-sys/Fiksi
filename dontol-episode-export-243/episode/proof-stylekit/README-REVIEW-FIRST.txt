FIKSI — RICKS CLIPS STYLE KIT PROOF
===================================
BACA INI DULU.

Status: PROOF (bukan full episode). SELF-QC. UNVERIFIED — bukan PASS independen.
Full episode: BELUM DIRENDER. Video utama Ricks Clips: NOT VIEWED. Audio/VO/subtitle: tidak disentuh, tidak termasuk proof.
SCRIPT.md sha256 c5c31e93…afbec4 dan script-lock.json 2b67cc59…bddb36 tidak berubah.

Isi paket:
- README-REVIEW-FIRST.txt      : file ini
- IMPLEMENTATION-REPORT.md     : laporan implementasi + keputusan arsitektur + keterbatasan
- PINNED-SOURCE.txt            : repo + commit Style Kit + lisensi + SHA naskah
- REUSED-KIT-FILES.md          : daftar file kit yang direuse/diadaptasi
- LICENSE-StyleRicksClipskit-MIT.txt, THIRD_PARTY_NOTICES.md
- character-sheets/            : 8 sheet karakter + roster (rick.js, format kit)
- set-stills/                  : 8 still 1080x1920 (2 set: ruang rapat, halaman kampung)
- scene-proof/fiksi-proof-scene-16s-540x960.mp4 : scene proof 16,5 dtk 30 fps (satu kamera kontinu)
- scene-proof/contact-sheet.jpg, mid-shot-stills/, sequential-frames/ (tiap 5 frame)
- style-match/index.html       : halaman perbandingan privat (buka di browser, offline; tanpa media referensi)
- style-match/MISMATCH-LOG.md  : daftar mismatch konkret + alasan teknis
- qa/QA-RAW.txt                : output mentah tools/study/qa_motion.py dari kit
- source/                      : kode engine/integrasi Fiksi + tools + docs
- skill-revisions/             : SKILL.md, CHANGELOG-STIKILAT.md, references/visual-stylekit-proof.md
- MANIFEST.json + SHA256SUMS.txt : ukuran + SHA-256 semua file

Cara cek:
1. Buka style-match/index.html di browser (offline).
2. Putar scene-proof/*.mp4.
3. Cek character-sheets/ dan set-stills/.
4. Bandingkan dengan RULEBOOK.md / docs/01 / docs/07 / docs/08 Style Kit (commit 4ddfb321838d66988846536e27f7b85e99df62a2).
5. Verifikasi integritas: sha256sum -c SHA256SUMS.txt
