#!/usr/bin/env python3
"""v18 collision & grip audit across ALL 250 actions / 52 scenes of action-events.json.
Data-level invariants (frame windows, contact keyframes, contact description, release
ordering, motion primitive supported by world.ts, hand targets inside the character card,
walk endpoints, props with attachHand vs hand target, gripDots). Geometric frame-level
verification is listed per category and limited to the animatic evidence frames; this
script does not claim pixel-level collision proof for every frame."""
import json, re, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
EV = json.loads((ROOT / "episode/animation/action-events.json").read_text())
acts = EV["actions"]
world = (ROOT / "remotion-project/src/videos/dontol2/world.ts").read_text()
scenes = collections.defaultdict(list)
rows = []; fails = []; warns = []
for a in acts:
    mo = a.get("motion") or {}
    s, c, e = a["start_frame"], a["contact_frame"], a["end_frame"]
    chk = {}
    chk["contact_in_window"] = c is not None and s <= c <= e
    chk["contact_described"] = (not a.get("requires_contact")) or bool((a.get("contact_description") or "").strip())
    kfs = [k["frame"] for k in a.get("motion_keyframes", [])]
    chk["contact_is_keyframe"] = (not a.get("requires_contact")) or (not kfs) or (c in kfs)
    rel = a.get("release_frame")
    chk["release_after_contact"] = rel is None or (s <= rel <= e + 1 and rel >= c)
    prim = mo.get("prim")
    chk["prim_supported"] = (not prim) or (f'"{prim}"' in world)
    hand_ok = True
    for k in ("dirL", "dirR"):
        v = mo.get(k)
        if v and not (-300 <= v[0] <= 300 and -20 <= v[1] <= 1000): hand_ok = False
    chk["hand_targets_in_card"] = hand_ok
    walk_ok = True
    wa = a.get("walk")
    if wa:
        for p in [wa.get("from"), wa.get("to")] + (wa.get("via") or []):
            if p and (abs(p[0]) > 6 or abs(p[2]) > 6 or abs(p[1]) > 1): walk_ok = False
    chk["walk_endpoints_sane"] = walk_ok
    attach = bool(mo.get("attachHand"))
    has_target = any(mo.get(k) is not None for k in ("prop", "prop2", "dir", "dirL", "dirR", "handToLTo", "handToRTo", "handToLProp", "handToRProp", "walk"))
    chk["grip_has_target"] = (not attach) or has_target
    bad = [k for k, v in chk.items() if not v]
    if bad: fails.append({"id": a["id"], "scene": a["scene_id"], "checks": bad, "verb": a["verb"]})
    # residual-risk categories that need visual confirmation
    risk = []
    if a.get("requires_contact") and not attach and not mo.get("gripDots") and not wa and not any(mo.get(k) for k in ("dir", "dirL", "dirR", "prop", "prop2", "handToLProp", "handToRProp", "handToLTo", "handToRTo")):
        risk.append("contact_without_explicit_hand_prop_target")
    if mo.get("gripDots"): risk.append("gripDots_manual_check")
    if mo.get("handToLProp") or mo.get("handToRProp"): risk.append("handToProp_manual_check")
    if risk: warns.append({"id": a["id"], "scene": a["scene_id"], "risks": risk, "verb": a["verb"]})
    rows.append({"id": a["id"], "scene": a["scene_id"], "actor": a["actor"], "verb": a["verb"], "requires_contact": bool(a.get("requires_contact")),
                 "contact_frame": c, "contact_description": a.get("contact_description"), "prim": prim, "checks": chk, "residual_risk": risk})
    scenes[a["scene_id"]].append(a["id"])
# duplicate id sanity
ids = [a["id"] for a in acts]
dup_ids = [i for i, n in collections.Counter(ids).items() if n > 1]
out = {"schema": "collision-grip-audit-v18", "scenes": len(scenes), "actions_checked": len(acts),
       "actions_with_contact_requirement": sum(1 for a in acts if a.get("requires_contact")),
       "fails": len(fails), "fail_details": fails, "duplicate_ids": dup_ids,
       "residual_risk_actions": len(warns), "residual_risk_details": warns,
       "invariants_checked": ["contact_in_window", "contact_described", "contact_is_keyframe", "release_after_contact", "prim_supported", "hand_targets_in_card", "walk_endpoints_sane", "grip_has_target"],
       "visual_evidence": "episode/qc/qc-anim-v18/evidence (frame-level inspection of sampled contact actions; not every one of 20.014 frames)",
       "limit": "Data-level audit cannot prove absence of mesh interpenetration; pixel checks are sampled and listed by the independent verifier.",
       "rows": rows}
(ROOT / "episode/qc/collision-grip-audit-v18.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
lines = ["# Audit collision & grip v18 (seluruh scene Dontol2)", "",
         f"- Scene: **{len(scenes)}**; aksi diperiksa: **{len(acts)}** (wajib kontak: {out['actions_with_contact_requirement']})",
         f"- Pelanggaran invariant data: **{len(fails)}**; ID duplikat: **{len(dup_ids)}**",
         f"- Aksi berisiko sisa yang perlu cek visual manual: **{len(warns)}** (lihat daftar)", "",
         "Invariant yang dicek untuk tiap aksi: contact di dalam window, deskripsi kontak ada,",
         "contact ada di motion_keyframes, release setelah contact, primitive motion didukung world.ts,",
         "target tangan di dalam kartu karakter, endpoint walk wajar, aksi grip punya target.", "",
         "Batas: audit ini level data + sampel frame animatic; bukan bukti piksel per frame untuk",
         "semua 20.014 frame.", "", "## Pelanggaran invariant", ""]
if fails:
    for f in fails: lines.append(f"- {f['id']} ({f['scene']}) {f['verb']}: {', '.join(f['checks'])}")
else: lines.append("- Tidak ada.")
lines += ["", "## Aksi berisiko sisa (perlu verifikasi frame)", ""]
for w in warns: lines.append(f"- {w['id']} ({w['scene']}) {w['verb']}: {', '.join(w['risks'])}")
(ROOT / "episode/qc/COLLISION-GRIP-AUDIT-v18.md").write_text("\n".join(lines) + "\n")
print("scenes", len(scenes), "actions", len(acts), "fails", len(fails), "warns", len(warns), "dups", dup_ids)
for f in fails[:20]: print(f)
print("risk kinds", collections.Counter(r for w in warns for r in w["risks"]))
