Animatic v15 Dontol — batch lanjutan atas v14 (243 PASS / 7 FAIL, scene 47/52).
Diminta pengguna: tuntaskan 7 FAIL tanpa merusak 243 PASS; SCRIPT.md tetap.
Baseline: episode/qc/qc-anim-v14 (VERIFIER-ANIMATIC.md, scene-lock.json).
Naskah script/SCRIPT.md tidak diubah (sha256
c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4) dan
script/script-lock.json tidak diubah.
Sumber perubahan data: patch-v15.py (membaca v14-baseline/action-events.json,
menulis episode/animation/action-events.json + salinan runtime
remotion-project/src/videos/dontol2/animation/action-events.json).
Kode: remotion-project/src/videos/dontol2/world.ts (medan generik MotionPrim:
stageMove, propMoves, resetActors + window from/to, stageHands,
handToL/RFrom/To, handToL/RProp/Off, propRotX+span, camAlt) dan story.ts
(tipe medan). Tidak ada perubahan global kamera/layout; hanya aksi pada
S026, S033, S034, S035, S046 (+pendukung A160, A164, A166, A167).
Validator struktural PASS (animation-contract-validator.txt; beats=7 scenes=52
visuals=52 actions=250 holds=0 fps=30 total_frames=20014).
Typecheck `npx tsc --noEmit` bersih.
Regression helper (compare-visual-qc.py, baseline lock v14 → candidate lock
v15, allowlist allowed-scene-changes.json): exit 1, 250 aksi baseline
direkonstruksi 243 PASS/7 FAIL, candidate 243 PASS/7 FAIL (verdict tidak
diisi implementer; file proof sama dipakai dua sisi untuk memeriksa lock),
regresi PASS→FAIL 0, perubahan scene-lock 498, di-allowlist 494; 4 path
global (/action_events_sha256 /baseline /story_ts_sha256 /world_ts_sha256)
tetap ditolak helper karena helper mensyaratkan token scene di path — bukan
perubahan scene tak tercatat. Detail: regression-check.txt.
action-proof.csv dan scene-proof.csv KOSONG (header saja): implementer tidak
menilai PASS/FAIL; verifier fresh wajib menonton animatic full (atau strip
bukti frame di evidence/) dan mengisi verdict sendiri.
animatic-full.mp4 v15 BELUM dirender: (1) aturan skill melarang render full
sebelum gate animatic PASS oleh verifier fresh; (2) tidak ada GitHub
Actions/remote di workspace ini; (3) render lokal sangat lambat: benchmark remotion 6 frame
(f12300-12305, 0.5, swangle) = 53 dtk termasuk ~45 dtk bundling/launch,
marjinal ~1,3 dtk/frame -> 20014 frame estimasi ~7 jam di sandbox 2 vCPU
ini, tidak cukup dalam satu sesi. Yang tersedia: animatic-full.mp4 v14 (baseline, MD5
b0dd3f9ff2b701cdd72bd5815fe40c42) + 22 still v15 di evidence/ (frame
bukti 7 aksi target + A166/A164 pendukung, dirender 640x360 scale 0.5
dengan font DejaVu lokal sehingga teks canvas ikut terender).
Tidak ada SFX/ambience/subtitle/watermark di export; hanya VO
episode/vo-final/vo-dontol-rakitan-v3.mp3.
Status: candidate menunggu verifier fresh. Bila PASS: render animatic v15
lalu render final 1280x720 (perlu mesin/CI lebih cepat dari sandbox ini).
