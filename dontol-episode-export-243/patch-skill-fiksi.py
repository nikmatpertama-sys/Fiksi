#!/usr/bin/env python3
"""Terapkan pembaruan skill: nama tetap Fiksi, runbook cf end-to-end, path generik."""
import pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent  # /workspace/chats/<id>
skill_dir = root / "fiksiGPT"
p = skill_dir / "SKILL.md"
t = p.read_text(encoding="utf-8")

assert t.startswith("---\nname: fiksiGPT\n"), t[:40]
t = t.replace("---\nname: fiksiGPT\n", "---\nname: Fiksi\n", 1)
t = t.replace("\n# fiksiGPT\n", "\n# Fiksi\n", 1)

old_intro = """Trigger: user bilang **\"cf\"** berarti jalankan skill ini persis
tahap dan gate-nya di bawah, mulai dari cek kesiapan sebelum
Tahap 1, lalu menanyakan input Tahap 1 saja. File pendukung yang dirujuk skill ini apa adanya:
logo transparan `~/workspace/films/cerita-fiksi-stikilat/assets/logo-cerita-fiksi-transparent.png`,
proyek Remotion CAS `~/workspace/films/cas/`,
skill CAS `~/workspace/custom-skills/claude-animated-shorts/`.
Template GitHub render portabel ada di folder skill ini:
`references/github-render.md` (perintah setup/trigger/pantau/download),
`references/github-render.yml` (workflow), dan
`references/github-render/scripts/` — salin ke repo render, jangan
improvisasi workflow dari nol.
"""
new_intro = """Trigger: user bilang **"cf"** berarti jalankan skill Fiksi ini persis
tahap dan gate-nya di bawah, mulai dari cek kesiapan sebelum
Tahap 1, lalu Tahap 1 sampai Tahap 9 berurutan sesuai runbook
TRIGGER "cf" di bawah. File pendukung yang dirujuk skill ini apa adanya:
logo transparan `~/workspace/films/cerita-fiksi-stikilat/assets/logo-cerita-fiksi-transparent.png`,
proyek Remotion CAS `~/workspace/films/cas/`,
skill CAS `~/workspace/custom-skills/claude-animated-shorts/`.
Ketiga path itu adalah lokasi default mesin lama; bila tidak ada di
workspace yang sedang dipakai, pakai padanannya yang ada (proyek Remotion
episode seperti `remotion-project/`, folder episode `episode/`/`script/`,
template di `references/` skill ini) dan lanjutkan, jangan berhenti.
Template GitHub render portabel ada di folder skill ini:
`references/github-render.md` (perintah setup/trigger/pantau/download),
`references/github-render.yml` (workflow), dan
`references/github-render/scripts/` — salin ke repo render, jangan
improvisasi workflow dari nol.

## TRIGGER "cf" — RUNBOOK SATU PERINTAH (berlaku untuk semua cerita)

Saat user menulis **"cf"**, jalankan seluruh pipeline skill Fiksi ini
berurutan dari penulisan naskah sampai video final tanpa berhenti hanya
untuk melapor atau meminta persetujuan teknis:

1. Cek kesiapan (alat, template, path; pakai fallback path generik).
2. Tahap 1 — naskah dari input user (cerita baru) atau lanjutkan naskah
   episode yang sudah ada → Gate 1 → `SCRIPT.md` + `script-lock.json`.
3. Tahap 2 — model karakter (char CAS, sama persis).
4. Tahap 3 — dunia 3D painted + item interaksi + still dunia → Gate 3.
5. Tahap 4 — VO + timing.
6. Tahap 5 — shot plan, `scene-sequence.json`, `action-events.json`,
   `action-timeline.csv`, Visual Execution Map, validator, animatic
   internal full episode 640x360/30 fps/silent, verifier fresh, QC
   still/gerak → Gate 5 (subbagian K: untuk episode berjalan resume dari
   QC terakhir, jangan ulang produksi dari awal).
7. Tahap 6 — SFX + ambience tempat (tanpa musik).
8. Tahap 7 — subtitle word-aligned + watermark.
9. Tahap 8 — render final + QC gate akhir (audit file full).
10. Tahap 9 — judul, thumbnail, caption, serah terima.

Aturan runbook:
- "cf" berarti pipeline penuh, bukan satu tahap. Tahap yang PASS langsung
  dilanjutkan ke tahap berikutnya; jangan menunggu perintah tambahan untuk
  langkah teknis yang sudah jelas.
- Berhenti hanya bila gate memang meminta input/diskusi user (input cerita
  baru di Tahap 1, judul di Tahap 9) atau status BLOCKED sesuai aturan K.
- Pipeline generik untuk semua cerita baru: nama tokoh, lokasi, jumlah
  beat/scene/visual/aksi, nama episode, folder, dan nama komposisi diambil
  dari naskah episode itu; jangan menyalin data, nama file, atau struktur
  episode contoh (mis. Dontol) ke episode baru.
- Episode berjalan: lanjutkan dari QC terakhir yang tersimpan; jangan
  menulis ulang naskah, scene, aset, atau aksi yang sudah PASS.
- Semua aturan tahap, gate, QC, larangan, dan format lama tetap berlaku
  penuh; runbook ini hanya menegaskan urutan dan pemicunya.
"""
assert old_intro in t
t = t.replace(old_intro, new_intro, 1)

# nama skill di badan dokumen
t = t.replace("skill `fiksiGPT`", "skill `Fiksi`")
t = t.replace("`fiksiGPT` yang aktif", "`Fiksi` yang aktif")
t = t.replace("workflow `fiksiGPT`", "workflow `Fiksi`")
t = t.replace("source\":\"Muse AI fiksiGPT Gate 1\"", "source\":\"Muse AI Fiksi Gate 1\"")

old_k = """Sumber template: skill terinstall
`~/workspace/custom-skills/claude-animated-shorts/`
(`templates/bridge/`, `templates/scripts/`, `references/`).
Proyek yang sudah terbukti jalan: `~/workspace/films/cas/`
(lihat `SETUP-CAS.md` di sana).
"""
new_k = """Sumber template: skill terinstall
`~/workspace/custom-skills/claude-animated-shorts/`
(`templates/bridge/`, `templates/scripts/`, `references/`).
Proyek yang sudah terbukti jalan: `~/workspace/films/cas/`
(lihat `SETUP-CAS.md` di sana).
Bila path default itu tidak ada di workspace, pakai salinan proyek
Remotion/template yang ada (mis. `remotion-project/` episode, atau
`references/` skill ini) tanpa mengubah isi template.
"""
assert old_k in t
t = t.replace(old_k, new_k, 1)

old_c = """- Proyek Remotion CAS `~/workspace/films/cas/` ada.
- Logo transparan
  `~/workspace/films/cerita-fiksi-stikilat/assets/logo-cerita-fiksi-transparent.png`
  ada.
"""
new_c = """- Proyek Remotion CAS `~/workspace/films/cas/` ada (atau proyek Remotion
  episode, mis. `remotion-project/`, bila workspace hanya berisi episode).
- Logo transparan
  `~/workspace/films/cerita-fiksi-stikilat/assets/logo-cerita-fiksi-transparent.png`
  ada (atau aset logo/watermark yang tersedia di folder episode).
"""
assert old_c in t
t = t.replace(old_c, new_c, 1)
p.write_text(t, encoding="utf-8")

# references/validate-animation-contract.py docstring
vp = skill_dir / "references/validate-animation-contract.py"
vt = vp.read_text(encoding="utf-8").replace("Fail-hard structural validator for fiksiGPT animation", "Fail-hard structural validator for Fiksi animation")
vp.write_text(vt, encoding="utf-8")

# CHANGELOG
cp = skill_dir / "CHANGELOG-STIKILAT.md"
ct = cp.read_text(encoding="utf-8")
ct += """
## Revisi Fiksi — nama skill Fiksi, runbook "cf" end-to-end, path generik

- Nama skill ditetapkan tetap **Fiksi** (`name: Fiksi`, judul dokumen `# Fiksi`, rujukan skill di badan dokumen disesuaikan). Seluruh aturan lama dipertahankan tanpa perubahan isi.
- Menambahkan bagian **TRIGGER "cf" — RUNBOOK SATU PERINTAH**: trigger "cf" menjalankan seluruh pipeline berurutan dari Tahap 1 (naskah) sampai Tahap 9 (judul, thumbnail, caption, serah terima), otomatis lanjut setelah tiap tahap PASS, dan hanya berhenti di gate yang memang meminta input user atau status BLOCKED.
- Menegaskan pipeline generik untuk semua cerita baru: nama tokoh, lokasi, jumlah beat/scene/visual/aksi, nama episode, folder, dan komposisi mengikuti naskah episode; data episode contoh tidak disalin. Episode berjalan resumed dari QC terakhir.
- Menambahkan fallback path generik: path default mesin lama (`~/workspace/films/...`, `~/workspace/custom-skills/...`) dipakai bila ada; bila tidak, dipakai proyek Remotion episode (`remotion-project/`), folder episode, dan template di `references/` skill.
- Seluruh file referensi (validator, compare-visual-qc, github-render, perbaikan visual) dipertahankan.
"""
cp.write_text(ct, encoding="utf-8")
print("SKILL OK", len(t), "chars")
