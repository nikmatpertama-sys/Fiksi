# Referensi — Rebuild Visual Fiksi dengan Ricks Clips Style Kit (proof)

Dipakai bila user meminta rebuild visual Fiksi memakai **Ricks Clips Style Kit** sebagai blueprint, bukan gaya turunan/interpretasi baru.

## Blueprint (pin)
- Repo: `https://github.com/Nbill27/StyleRicksClipskit`
- Commit dipakai: `4ddfb321838d66988846536e27f7b85e99df62a2` (clone 2026-01-01)
- Lisensi: MIT (`LICENSE`, `THIRD_PARTY_NOTICES.md` kit dipertahankan; three.js MIT; font Lilita One OFL).
- Video utama Ricks Clips `https://www.youtube.com/watch?v=uvpU0esVoKc`: **NOT VIEWED** di session ini (tidak ada browser/YouTube); jangan pernah mengaku menonton.

## Aturan inti yang mengikat
1. Karakter = 2D card dari `characters/rick.js` (LOCKED, tidak diedit isinya): kepala bulat putih, outline cokelat tebal, badan pir, tungkai cokelat, alis selalu tampak. Dilarang chibi/mascot/low-poly/2D prosedural pengganti.
2. Hanya karakter yang 2D. Semua set/props/FX/partikel = geometri 3D ber-ink (RULEBOOK D22b).
3. Muka karakter putih murni: kartu unlit, tanpa tint/fog/grade scene (D20).
4. Motion = 7 lapisan (A story action, B face, C body, D reactors, E props/FX, F living environment, G parallax); tiap shot ≥4 lapisan termasuk A/D + F + G. Aksi literal mengikuti kata naskah. Tanpa wiggle prosedural pengganti akting (E23–E27).
5. Kamera = satu penerbangan kontinu, tidak parkir, komposisi baru ≤2.2 dtk lewat gerak kamera, hard cut ≤2, roll drift (RULEBOOK F28–F33).
6. Set = bar `docs/08_SET_QUALITY_STUDY.md`: arsitektur nyata, ground bertekstur + clutter 3D, props di tiap sudut, sesuatu yang hidup, haze/DOF, cahaya/weather sesuai cerita, signage in-world 3–6.
7. Bright ≈0.64, ≥4 keluarga warna per frame, muka tetap putih (G34–G36, D20).
8. QA motion wajib: `python3 tools/study/qa_motion.py <preview.mp4>`; laporkan angka mentah; PASS/FAIL apa adanya.
9. Naskah Fiksi (`script/SCRIPT.md` sha256 `c5c31e93…afbec4`, `script/script-lock.json` `2b67cc59…bddb36`) tidak boleh berubah; cerita, tokoh, props, urutan kejadian dari naskah. VO/audio/subtitle/master mix di luar scope rebuild visual.
10. Verifier independen fresh wajib untuk PASS visual. Bila hanya implementer: tulis `self-QC` dan `UNVERIFIED`, jangan klaim independent PASS.

## Implementasi yang terbukti berjalan (branch `rebuild/fiksi-ricksclips-faithful-stylekit`)
- Kode: `dontol-episode-export-243/rebuild/fiksi-ricksclips-faithful/` (`web/main.js` set 3D + pass ink/DOF kit, `web/story.js` shot plan, `web/cast.js` cast Fiksi di atas `rick.js`, `tools/render.mjs`, `tools/sheets.mjs`).
- Proof: `dontol-episode-export-243/episode/proof-stylekit/` (MP4 16,5 dtk 540×960, contact sheet, mid-shot stills, sequential frames, character sheets 1080×1400, set stills 1080×1920, style-match review, QA raw, manifest + SHA-256).
- Keterbatasan yang harus ditulis jujur di laporan: tanpa Blender/EEVEE (set three.js kit), video 540×960 (bukan 1080×1920), tanpa audio/caption, tanpa tampak samping/belakang `rick.js`, kerapatan set belum setara bar `docs/08`, occlusion kartu oleh objek 3D belum diimplementasikan.

## Jangan
- Jangan render full episode tanpa perintah user.
- Jangan ubah `main`, merge, atau buka PR tanpa perintah user.
- Jangan pakai ElevenLabs/Gemini/TTS/image-video API berbayar.
- Jangan salin video/audio/frame milik kanal Ricks Clips ke paket ZIP; style-match hanya mencantumkan path/commit/deskripsi referensi.

## Format Portrait / Landscape — `PLANNED / DORMANT / NOT IMPLEMENTED`

Status: rencana arsitektur masa depan saja. **Pemilihan format belum tersedia, belum berfungsi, belum diuji, dan belum boleh dipakai oleh user.**

- Format yang kelak dapat dipilih saat menjalankan workflow `cf`:
  - **Portrait**: 9:16, target output 1080×1920.
  - **Landscape**: 16:9, target output 1920×1080.
- Prinsip desain masa depan: **satu engine, satu set aset/karakter, satu sumber cerita** (`SCRIPT.md` + `script-lock.json`). Pilihan format kelak hanya menyesuaikan camera framing, blocking, safe area, komposisi, dan resolusi — bukan menggandakan engine, pipeline, scene, camera rig, atau aset.
- Proof tugas environment (branch `rebuild/fiksi-ricksclips-environment-upgrade`) tetap **Portrait 9:16, 1080×1920**. Tidak ada proof Landscape, tidak ada selector format, dan tidak ada render multi-format pada tugas ini.
- **Kapan boleh diaktifkan:** hanya setelah user menyatakan fondasi visual dan skill Fiksi final/disetujui. Implementasi pemilih format pada `cf`, framing/blocking adaptif, safe area, output dimensi, dan pengujian nyata untuk kedua format adalah tugas terpisah di masa depan.

### Larangan ahora (sampai fitur diaktifkan)
- Jangan menambah argumen, flag, menu, prompt interaktif, atau pilihan format pada perintah `cf`.
- Jangan membuat UI selector atau konfigurasi aktif Portrait/Landscape.
- Jangan membuat render Landscape, proof kedua, atau test multi-format.
- Jangan mengklaim fitur ini tersedia, berfungsi, atau sudah diuji.
