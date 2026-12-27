#!/usr/bin/env python3
"""Bangun artefak qc-anim-v15 dari lock v14 + action-events runtime v15.
Tidak mengarang verdict: action-proof.csv kandidat tetap header saja (verifier fresh).
"""
import csv, hashlib, json, pathlib, shutil

root = pathlib.Path(__file__).resolve().parent
qc14 = root / "episode/qc/qc-anim-v14"
qc15 = root / "episode/qc/qc-anim-v15"
qc15.mkdir(parents=True, exist_ok=True)
base_dir = root / "v14-baseline"
base_dir.mkdir(exist_ok=True)

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

acts = json.loads((root / "episode/animation/action-events.json").read_text(encoding="utf-8"))
byid = {a["id"]: a for a in acts["actions"]}
lock = json.loads((qc14 / "scene-lock.json").read_text(encoding="utf-8"))
lock["baseline"] = "qc-anim-v14 243 PASS/7 FAIL scene 47/52 (verifier fresh v14); batch v15 perbaikan 7 FAIL"
lock["action_events_sha256"] = sha(root / "episode/animation/action-events.json")
lock["story_ts_sha256"] = sha(root / "remotion-project/src/videos/dontol2/story.ts")
lock["world_ts_sha256"] = sha(root / "remotion-project/src/videos/dontol2/world.ts")

CHANGED = ["A125", "A160", "A161", "A162", "A163", "A164", "A165", "A166", "A167", "A169", "A214"]
for sid, sc in lock["scenes"].items():
    for aid, entry in sc.get("actions", {}).items():
        if aid in CHANGED and aid in byid:
            entry["motion"] = byid[aid]["motion"]
(qc15 / "scene-lock.json").write_text(json.dumps(lock, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

allow = {
    "action_changes": [],
    "scene_changes": [
        {"scene_id": "S026", "paths": ["/scenes/S026/actions/A125/motion"], "action_ids": ["A125"],
         "reason": "A125 v15: kamera two-shot Dontol+laptop (dist2.5 off0.1) lalu insert layar laptop (dist0.8) lalu kembali two-shot; rotY -0.5; reset tangan/badan Nadia (resetActors) supaya pena A124 tidak menutup layar; tangan kiri tetap memegang buku"},
        {"scene_id": "S033", "paths": ["/scenes/S033/actions/A160/motion", "/scenes/S033/actions/A161/motion",
                                        "/scenes/S033/actions/A162/motion", "/scenes/S033/actions/A163/motion"],
         "action_ids": ["A161", "A162", "A163"],
         "reason": "S033 v15: warga beras (extra:21) menyingkir ke sudut rak (A160 stageMove); A161 extra:22 mengulur tangan (stageHands) memegang paket di kanan, Dimas di kanan-belakang counter menempel label (handTo + propRotX, attach L sampai 0.55, label tampil showAfter) ke muka paket; A162 tangan mengikuti karung (handToProp) + kamera dekat; A163 kamera off -1.0 menjauhi Dontol/Nadia, tangan mengikuti buku"},
        {"scene_id": "S034", "paths": ["/scenes/S034/actions/A164/motion", "/scenes/S034/actions/A165/motion",
                                        "/scenes/S034/actions/A166/motion", "/scenes/S034/actions/A167/motion"],
         "action_ids": ["A165"],
         "reason": "S034 v15: Nadia geser kanan (body 0.45) + tangan ke sudut halaman (handTo); Dontol bergeser ke kiri (stageMove A164, A166 bodyFrom=body) dan Nadia ke kanan (stageMove A165) supaya kamera dekat buku/laptop bebas tubuh; camAlt buku dist1.6 dan laptop dist0.9 off-0.3 (layar terbaca), segmen buku/laptop bergantian h01/h02/catatan; A167 melayani extra:22 di kanan (badan/tangan direset ke arah kanan, rotY 0.45)"},
        {"scene_id": "S035", "paths": ["/scenes/S035/actions/A169/motion"],
         "action_ids": ["A169"],
         "reason": "S035 v15: A169 Dimas membawa paket terakhir (attach both dari 0.28) berjalan ke rak paket dan menumpuknya di rak (handTo ke slot rak, propTo rak, kamera dekat rak)"},
        {"scene_id": "S046", "paths": ["/scenes/S046/actions/A214/motion"], "action_ids": ["A214"],
         "reason": "S046 v15: A214 tangan Dontol memakai handTo (dari dada ke meja) di atas permukaan meja, buku terbuka menempel di tangan sampai swap 0.65 ke buku-kecil-meja di meja, buku tidak hilang/membesar, tangan tetap di buku"},
    ],
}
(qc15 / "allowed-scene-changes.json").write_text(json.dumps(allow, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# Baseline proof v14 direkonstruksi dari proof v13 + 4 aksi sembuh v14 (README v14).
rows = list(csv.DictReader((root / "episode/qc/qc-anim-v13/action-proof.csv").open(encoding="utf-8-sig")))
healed_v14 = {"A118", "A119", "A120", "A196"}
hdr = list(rows[0].keys())
for r in rows:
    if r["action_id"] in healed_v14:
        r["verdict"] = "PASS"
        r["verdict_reason"] = "Sembuh di v14 (README v14: 239->243 PASS; batch 2). " + r.get("verdict_reason", "")
out = base_dir / "action-proof-v14-reconstructed.csv"
with out.open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=hdr)
    w.writeheader()
    w.writerows(rows)
print("reconstructed v14 baseline proof:", sum(r["verdict"] == "PASS" for r in rows), "PASS")
# Candidate proof: header saja (implementer tidak menilai PASS/FAIL).
with (qc15 / "action-proof.csv").open("w", encoding="utf-8", newline="") as f:
    csv.DictWriter(f, fieldnames=hdr).writeheader()
with (qc15 / "scene-proof.csv").open("w", encoding="utf-8", newline="") as f:
    f.write("scene_id,beat_id,beat_title,sequence_index,visual_ids,start_frame,end_frame,proof_frame_start,proof_frame_end,verdict,actions_pass,actions_total,verdict_reason\n")
print("qc-anim-v15 lock + allowlist + proofs written")
