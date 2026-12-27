Animatic v14 Dontol — batch 2 (terakhir) perbaikan atas v13 (239 PASS/11 FAIL, scene 45/52).
Commit: 024b55112d573f2e0915478a8c7bd8bc2e9bf75f (parent 2a85e637bb41539185eaca8faa861464fba0cacd)
Run GitHub: 51958050793, chunk 89/89 success, Merge (animatic) success, conclusion success.
Overlay push 3 file berubah: src/videos/dontol2/world.ts, src/videos/dontol2/story.ts,
src/videos/dontol2/animation/action-events.json. Workflow tidak ditimpa.
Dispatch mode=animatic merge_mode=animatic episode=dontol2-animatic composition=Dontol2Anim
total_frames=20014 chunk_frames=225. Render full kualitas TIDAK dijalankan.
File: animatic-full.mp4, H.264 640x360, 30 fps, silent, 20014 frame, 667.133 detik.
MD5: b0dd3f9ff2b701cdd72bd5815fe40c42
SCRIPT.md SHA-256 tetap c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4.
Validator struktural PASS (animation-contract-validator.txt). Typecheck tsc --noEmit bersih.
Mekanisme batch2 beda dari batch1: gripDots dot tangan di permukaan prop/keyboard
ter-parent prop selama perpindahan (world.ts pool grip-dot-v14, story.ts tipe gripDots
+ camAlt.off); prop counter A161/A162/A163/A169 lepas attach-ke-tangan, slide/lift
jalur dunia; kunci kamera simultan A118=A119; body Dimas belakang counter mengikuti
prop; rotY profil persisten A214 direset. Hanya scene S024 S026 S033 S034 S035 S041 S046,
13 aksi motion berubah (11 FAIL + kontinuitas A121/A167). Sembuh batch1 tidak disentuh.
Candidate: scene-lock.json + allowed-scene-changes.json + failure-clusters.md.
Regression helper (regression-check.txt): 261/265 path scene-lock ter-allowlist;
4 path global (/action_events_sha256 /story_ts_sha256 /world_ts_sha256 /baseline)
tetap ditolak helper walau tercatat di allowlist, karena helper mensyaratkan token
scene di path — bukan perubahan scene tak tercatat.
action-proof.csv dan scene-proof.csv kosong (header saja) untuk verifier fresh.
Status: BELUM ada verdict. Implementer tidak menilai PASS/FAIL. Render full DILARANG
sebelum gate PASS. Batch perbaikan habis (2/2); bila verifier fresh masih FAIL,
berhenti BLOCKED sesuai skill, jangan dispatch batch ketiga.
