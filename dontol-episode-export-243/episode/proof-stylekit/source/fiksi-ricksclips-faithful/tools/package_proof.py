#!/usr/bin/env python3
"""Assemble display proof folder + ZIP for FIKSI Ricks Clips Style Kit rebuild.
usage: python3 tools/package_proof.py <work_dir> <out_zip>
work_dir must contain: frames/f0000..f0494.jpg, proof.mp4, contact-sheet.jpg, stills-final/*.png, sheets/*.png, qa/QA-RAW.txt
"""
import sys, os, json, shutil, hashlib, zipfile, datetime, html

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.dirname(HERE)                      # rebuild/fiksi-ricksclips-faithful
REPO = os.path.abspath(os.path.join(P, '..', '..', '..'))  # fiksi-faithful worktree root
W = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(REPO, 'work')
OUTZIP = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(REPO, '..', 'FIKSI-RICKSCLIPS-FAITHFUL-STYLEKIT-PROOF.zip')
PROOF = os.path.join(P, 'proof')
KIT_COMMIT = '4ddfb321838d66988846536e27f7b85e99df62a2'
KIT_REPO = 'https://github.com/Nbill27/StyleRicksClipskit'

def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()

def copy(src, rel):
    dst = os.path.join(PROOF, rel); os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(src, dst)

if os.path.isdir(PROOF): shutil.rmtree(PROOF)
os.makedirs(PROOF)

# ---- assets ----
sheets = sorted(f for f in os.listdir(os.path.join(W, 'sheets')) if f.endswith('.png'))
for f in sheets: copy(os.path.join(W, 'sheets', f), 'character-sheets/' + f)
stills = sorted(f for f in os.listdir(os.path.join(W, 'stills-final')) if f.endswith('.png'))
for f in stills: copy(os.path.join(W, 'stills-final', f), 'set-stills/' + f)
copy(os.path.join(W, 'proof.mp4'), 'scene-proof/fiksi-proof-scene-16s-540x960.mp4')
copy(os.path.join(W, 'contact-sheet.jpg'), 'scene-proof/contact-sheet.jpg')
for f, name in [(52, 'shot1-chart'), (160, 'shot2-laugh-dontol'), (268, 'shot3-raka-point'), (365, 'shot4-busari-knock'), (455, 'shot5-kampung')]:
    copy(os.path.join(W, 'frames', f'f{f:04d}.jpg'), f'scene-proof/mid-shot-stills/{name}-f{f:04d}.jpg')
for f in range(0, 495, 5):
    copy(os.path.join(W, 'frames', f'f{f:04d}.jpg'), f'scene-proof/sequential-frames/f{f:04d}.jpg')
copy(os.path.join(W, 'qa', 'QA-RAW.txt'), 'qa/QA-RAW.txt')
for f in ('qa_motion.py', 'motion.py'):
    src = os.path.join(W, 'qa', 'kit-tools', f)
    if os.path.exists(src): copy(src, 'qa/kit-tools/' + f)
# licenses + pinned
for f in ('LICENSE-StyleRicksClipskit-MIT.txt', 'THIRD_PARTY_NOTICES.md'):
    copy(os.path.join(P, f), f)
# source code
for rel in ['README.md', 'package.json']:
    copy(os.path.join(P, rel), 'source/fiksi-ricksclips-faithful/' + rel)
for sub in ('web', 'tools', 'docs'):
    for root, dirs, files in os.walk(os.path.join(P, sub)):
        for f in sorted(files):
            src = os.path.join(root, f); r = os.path.relpath(src, P)
            if 'node_modules' in r.split(os.sep): continue
            copy(src, 'source/fiksi-ricksclips-faithful/' + r)
# skill revisions
for rel in ('SKILL.md', 'CHANGELOG-STIKILAT.md', 'references/visual-stylekit-proof.md'):
    copy(os.path.join(REPO, 'fiksiGPT', rel), 'skill-revisions/' + rel)

# ---- pinned source / reused files ----
open(os.path.join(PROOF, 'PINNED-SOURCE.txt'), 'w').write(f"""FIKSI — Ricks Clips Style Kit rebuild (proof)
Style Kit repo : {KIT_REPO}
Style Kit commit: {KIT_COMMIT}  (depth-1 clone 2026-01-01)
License        : MIT (copyright (c) 2026 the kit contributors); LICENSE + THIRD_PARTY_NOTICES.md kept in this package.
Fiksi repo     : https://github.com/nikmatpertama-sys/Fiksi
Branch base    : main @ 21353d1e (local main in workspace; origin/main @ 39b47f6a)
Work branch    : rebuild/fiksi-ricksclips-faithful-stylekit
SCRIPT.md      : sha256 c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4 (unchanged)
script-lock    : sha256 2b67cc594a122e9e738e75b4fa92fbbf382b65d30eb61b8973ac0b85b82ddb36 (unchanged)
Primary video  : https://www.youtube.com/watch?v=uvpU0esVoKc — NOT VIEWED (no browser/YouTube in environment)
Reference repo : https://github.com/zaikaman/ricksclips-style — not used as blueprint (only cross-check source named in prompt)
""")
open(os.path.join(PROOF, 'REUSED-KIT-FILES.md'), 'w').write(f"""# File Style Kit yang direuse / diadaptasi (commit {KIT_COMMIT})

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
""")

# ---- style-match review page (offline, no reference media copied) ----
still_info = [
 ('office-wide', 'Wide ruang rapat — seluruh meja, 6 karakter, layar, papan, jendela+luar 3D', 'docs/08 set bar (arsitektur, clutter, signage, cahaya), RULEBOOK G36/G37', 'Set belum sepadat referensi; FOV 82° mendistorsi meja; karakter kecil (kepala ≈4–5% lebar vs median 7%)'),
 ('office-macro-chart', 'Macro layar presentasi — teks SCRIPT terbaca', 'Ricks pull-back reveal macro→wide (docs/07 §2.3), RULEBOOK E27', 'Tidak ada properti fisik berlabel di depan layar; hanya 1 layar'),
 ('office-medium-dontol', 'Medium Dontol — buku cokelat, pulpen, keringat, ekspresi nervous', 'Style Bible §1 (muka putih, alis, outline); RULEBOOK D20/D21', 'Tidak ada occlusion properti 3D di depan kartu'),
 ('office-medium-raka', 'Medium Raka — menunjuk dengan pulpen, poster PROSEDUR/KODE AGEN', 'Style Bible §1; RULEBOOK D22b (props 3D)', 'Tangan menunjuk mengarah ke papan, bukan tepat ke batang grafik di layar'),
 ('office-medium-busari', 'Medium Bu Sari — mengetuk meja (cincin FX)', 'docs/07 §3 layer A+E; RULEBOOK E25', 'Ring FX 2D (kartu), bukan FX 3D penuh (D22b idealnya 3D)'),
 ('office-reverse-dontol', 'Reverse Dontol — menoleh ke Bu Sari, jendela + halaman 3D', 'docs/08 deep background (jendela berisi dunia)', "Ekspresi stern belum tentu terbaca menoleh karena kartu billboard"),
 ('kampung-wide', 'Wide halaman kampung — rumah, teras, karung, pagar, anak, ayam, awan', 'docs/08 (arsitektur, ground, clutter, kehidupan, atmosphere)', 'Kerapatan di bawah referensi; hanya 4 ayam; tanpa cuaca/waktu berubah'),
 ('kampung-detail-sacks', 'Detail karung padi + pagar + anak kampung', 'docs/08 hero props macro; RULEBOOK G37 signage', 'Tidak semua karung menampilkan label; belum ada animasi karung jatuh/bergeser'),
]
cards = ''
for fid, desc, kitref, mismatch in still_info:
    fname = fid + '.png'
    if not os.path.exists(os.path.join(PROOF, 'set-stills', fname)): continue
    cards += f"""<article><div class="im"><img src="../set-stills/{fname}" alt="{fid}" loading="lazy"></div><div class="txt">
<h2>{fid}</h2><p><b>Proof Fiksi:</b> {html.escape(desc)}</p>
<p><b>Acuan Style Kit:</b> {html.escape(kitref)}<br><span class="mono">commit {KIT_COMMIT[:12]}; file: RULEBOOK.md, docs/01_STYLE_BIBLE.md, docs/07_RICKS_DEEP_STUDY.md, docs/08_SET_QUALITY_STUDY.md, characters/sheets/roster.jpg, reference/set-study/*.jpg, reference/ricks-study/*.jpg (tidak disalin; hanya rujukan)</span></p>
<p class="mm"><b>Mismatch:</b> {html.escape(mismatch)}</p></div></article>"""
review_md = open(os.path.join(P, 'docs', 'STYLE-MATCH-REVIEW.md')).read()
mm_rows = ''.join(f'<tr><td>{i+1}</td><td>{html.escape(t)}</td></tr>' for i, t in enumerate([
 'Tampak samping/belakang karakter tidak ada (rick.js hanya kartu depan).',
 'Kerapatan set di bawah bar docs/08 (tanpa Blender/EEVEE, tekstur prosedural, clutter terbatas).',
 'Wide kantor memperlihatkan dinding/plafon lapang.',
 'FOV kantor 76–82° mendistorsi perspektif meja.',
 'Karakter kecil di wide shot (kepala ≈4–5% lebar frame vs median Ricks 7%).',
 'Belum ada occlusion kartu oleh objek 3D di depan.',
 'Transisi kantor→kampung memakai foreground wipe, bukan moving dissolve 6–10 frame.',
 'Video proof 540×960, bukan 1080×1920 (SwiftShader ±3 dtk/frame).',
 'Tanpa caption dan audio (VO terkunci; di luar scope proof).',
 'Face glow pasca (screen 0.4) belum diterapkan.',
 'Warna muka semua tokoh putih (locked style), bukan variasi warna kulit.',
]))
page = f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>FIKSI — STYLE-MATCH REVIEW (PRIVATE, UNVERIFIED)</title>
<style>
:root{{color-scheme:dark}}*{{box-sizing:border-box}}body{{margin:0;background:#0f1216;color:#e8e6e1;font:15px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}}
header{{padding:18px 16px 12px;background:#151a21;border-bottom:1px solid #2a323d}}
h1{{margin:0 0 4px;font-size:19px;letter-spacing:.3px}} .sub{{color:#9fb0c3;font-size:13px}}
.badge{{display:inline-block;margin-top:8px;padding:4px 9px;border-radius:999px;background:#3a2a12;color:#ffd58a;font-weight:700;font-size:12px;border:1px solid #7a5a22}}
main{{padding:14px 12px 40px;max-width:1200px;margin:0 auto}}
article{{display:grid;grid-template-columns:minmax(160px,300px) 1fr;gap:14px;background:#151a21;border:1px solid #262e38;border-radius:12px;padding:12px;margin:0 0 12px}}
.im img{{width:100%;height:auto;display:block;border-radius:8px;background:#000}}
h2{{margin:0 0 6px;font-size:16px;color:#8fd0f5}} p{{margin:0 0 8px}} .mm{{color:#ffb4a8}} .mono{{font-family:ui-monospace,Menlo,monospace;font-size:12px;color:#93a3b5}}
table{{width:100%;border-collapse:collapse;margin:8px 0 20px;font-size:13px}} td,th{{border:1px solid #2a323d;padding:6px 8px;text-align:left;vertical-align:top}} th{{background:#1a2129}}
a{{color:#8fd0f5}} .note{{color:#9fb0c3;font-size:13px;margin:6px 0 14px}} @media(max-width:640px){{article{{grid-template-columns:1fr}}}}
</style></head><body>
<header><h1>FIKSI — STYLE-MATCH REVIEW</h1>
<div class="sub">Proof Fiksi vs Ricks Clips Style Kit · branch rebuild/fiksi-ricksclips-faithful-stylekit · kit commit {KIT_COMMIT[:12]}</div>
<div class="badge">PRIVATE · SELF-QC · UNVERIFIED — BUKAN PASS INDEPENDEN</div></header>
<main>
<p class="note">Halaman privat untuk menilai proof berdampingan dengan acuan Style Kit. Media referensi milik kreator <b>tidak disalin</b> ke paket ini; hanya path file + commit Style Kit yang dicantumkan. Video utama Ricks Clips <span class="mono">https://www.youtube.com/watch?v=uvpU0esVoKc</span> <b>NOT VIEWED</b> di environment ini.</p>
{cards}
<h2 style="color:#ffd58a">Mismatch log (ringkas)</h2>
<table><tr><th>#</th><th>Mismatch konkret / alasan teknis</th></tr>{mm_rows}</table>
<p class="note">Dokumen lengkap: <a href="MISMATCH-LOG.md">MISMATCH-LOG.md</a> · MP4: <a href="../scene-proof/fiksi-proof-scene-16s-540x960.mp4">scene-proof (16,5 dtk)</a> · QA mentah: <a href="../qa/QA-RAW.txt">QA-RAW.txt</a></p>
</main></body></html>"""
os.makedirs(os.path.join(PROOF, 'style-match'), exist_ok=True)
open(os.path.join(PROOF, 'style-match', 'index.html'), 'w').write(page)
open(os.path.join(PROOF, 'style-match', 'MISMATCH-LOG.md'), 'w').write(review_md)

# ---- reports ----
copy(os.path.join(P, 'docs', 'IMPLEMENTATION-REPORT.md'), 'IMPLEMENTATION-REPORT.md')
open(os.path.join(PROOF, 'README-REVIEW-FIRST.txt'), 'w').write(f"""FIKSI — RICKS CLIPS STYLE KIT PROOF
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
4. Bandingkan dengan RULEBOOK.md / docs/01 / docs/07 / docs/08 Style Kit (commit {KIT_COMMIT}).
5. Verifikasi integritas: sha256sum -c SHA256SUMS.txt
""")

# ---- manifest + checksums ----
files = []
for root, dirs, fs in os.walk(PROOF):
    dirs.sort()
    for f in sorted(fs):
        if f in ('MANIFEST.json', 'SHA256SUMS.txt'): continue
        p = os.path.join(root, f); rel = os.path.relpath(p, PROOF).replace(os.sep, '/')
        files.append({'path': rel, 'bytes': os.path.getsize(p), 'sha256': sha256(p)})
files.sort(key=lambda x: x['path'])
manifest = {
    'package': 'FIKSI-RICKSCLIPS-FAITHFUL-STYLEKIT-PROOF', 'status': 'PROOF — SELF-QC — UNVERIFIED',
    'generated_utc': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'kit': {'repo': KIT_REPO, 'commit': KIT_COMMIT, 'license': 'MIT'},
    'fiksi_branch': 'rebuild/fiksi-ricksclips-faithful-stylekit', 'fiksi_base_local_main': '21353d1e', 'origin_main': '39b47f6a',
    'script_sha256': 'c5c31e9303d457eab8540d892bd17c978548661ad80cd8b76218826df9afbec4',
    'script_lock_sha256': '2b67cc594a122e9e738e75b4fa92fbbf382b65d30eb61b8973ac0b85b82ddb36',
    'primary_video': 'NOT VIEWED', 'full_episode_rendered': False, 'audio_included': False,
    'proof': {'fps': 30, 'frames': 495, 'seconds': 16.5, 'video': '540x960', 'stills': '1080x1920', 'shots': 5,
              'sets': ['ruang rapat kantor pengiriman (Beat 1)', 'halaman rumah kampung (Beat 2)']},
    'counts': {'files': len(files), 'character_sheets': len([f for f in files if f['path'].startswith('character-sheets/')]),
               'set_stills': len([f for f in files if f['path'].startswith('set-stills/')]),
               'sequential_frames': len([f for f in files if f['path'].startswith('scene-proof/sequential-frames/')])},
    'files': files,
}
open(os.path.join(PROOF, 'MANIFEST.json'), 'w').write(json.dumps(manifest, indent=1, ensure_ascii=False))
sums = []
for f in files: sums.append(f"{f['sha256']}  {f['path']}")
sums.append(f"{sha256(os.path.join(PROOF, 'MANIFEST.json'))}  MANIFEST.json")
open(os.path.join(PROOF, 'SHA256SUMS.txt'), 'w').write('\n'.join(sums) + '\n')

# ---- ZIP ----
os.makedirs(os.path.dirname(OUTZIP), exist_ok=True)
TOP = 'FIKSI-RICKSCLIPS-FAITHFUL-STYLEKIT-PROOF'
with zipfile.ZipFile(OUTZIP, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for root, dirs, fs in os.walk(PROOF):
        dirs.sort()
        for f in sorted(fs):
            p = os.path.join(root, f); rel = os.path.relpath(p, PROOF).replace(os.sep, '/')
            z.write(p, TOP + '/' + rel)
print('proof files:', len(files), 'zip:', OUTZIP, os.path.getsize(OUTZIP), 'bytes', 'sha256', sha256(OUTZIP))
