# File Style Kit yang direuse / diadaptasi (commit 4ddfb321838d66988846536e27f7b85e99df62a2)

| File kit | Di Fiksi | Cara |
|---|---|---|
| characters/rick.js | source/.../web/rick.js | disalin utuh, tidak diubah (LOCKED renderer) |
| engine/web/paint.js | web/paint.js | disalin utuh (tekstur lukis kanvas) |
| engine/web/motion.js | web/motion.js | disalin utuh (M.smooth, blinkAt, idle, dll.) |
| engine/web/lib/three.module.js | web/lib/three.module.js | disalin utuh (three.js r160, MIT) |
| engine/web/main_template.js + kit/engine/main.js | web/main.js | shader ink normal+depth, DOF 48-tap, sky, lampu+shadows, kartu billboard + contact blob dipertahankan; builder set ditulis ulang untuk 2 set Fiksi; kartu dibuat unlit + fog:false; ditambah foreground wipe overlay |
| engine/web/roman.js + vendor/toon.ts (toonbase) | tidak dipakai | cast Fiksi memakai rick.js, bukan cast roman kit |
| tools/render.mjs | tools/render.mjs | diadaptasi: CLI still/frames, PNG/JPEG, resume, arg resolusi/MSAA |
| tools/fonts/LilitaOne.ttf | tools/LilitaOne.ttf | dipakai di character sheet (OFL) |
| tools/study/qa_motion.py + tools/study/motion.py | qa/kit-tools/ | disalin utuh, dijalankan pada MP4 proof |
| RULEBOOK.md, docs/01,07,08 | docs/STYLE-MATCH-REVIEW.md | dipakai sebagai kriteria; isi dokumen kit tidak disalin ke ZIP |
| reference/ | tidak disalin | milik kreator; hanya path/deskripsi di style-match |
| blender/ | tidak dipakai | tidak ada Blender/GPU di environment |
