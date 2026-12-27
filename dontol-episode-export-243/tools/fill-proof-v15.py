#!/usr/bin/env python3
"""Bangun action-proof.csv + scene-proof.csv v15 dari baseline v14 + keputusan verifier.

Input:
- episode/qc/qc-anim-v14/action-proof.csv, scene-proof.csv (baseline 243 PASS/7 FAIL)
- episode/qc/qc-anim-v15/verifier-decisions.json (diisi verifier fresh setelah cek visual)
- episode/qc/qc-anim-v15/regression-diff-v14-v15.json (bukti frame-diff)
Semua aksi yang berubah MATERIAL di luar keputusan verifier = error (tidak boleh
diam-diam PASS). Baseline v14 di-reencode sehingga frame-diff punya noise ~1-2
YAVG (kadang spike 1 frame di batas aksi); aksi dinilai material bila
mean_yavg >= 3.0 atau max_ymax >= 150. Aksi noise-level tetap PASS baseline
dengan catatan angka diff eksplisit.
"""
from __future__ import annotations

import csv
import json
import pathlib
import sys

MATERIAL_MEAN_YAVG = 3.0
MATERIAL_MAX_YMAX = 150


def is_material(diff_entry: dict) -> bool:
    if int(diff_entry.get("changed_frames", 0)) <= 0:
        return False
    return (
        float(diff_entry.get("mean_yavg", 0)) >= MATERIAL_MEAN_YAVG
        or int(diff_entry.get("max_ymax", 0)) >= MATERIAL_MAX_YMAX
    )

ROOT = pathlib.Path(__file__).resolve().parent.parent
QC14 = ROOT / "episode/qc/qc-anim-v14"
QC15 = ROOT / "episode/qc/qc-anim-v15"
ACTIONS = ROOT / "episode/animation/action-events.json"
SEQ = ROOT / "episode/animation/scene-sequence.json"


def main() -> int:
    dec_path = QC15 / "verifier-decisions.json"
    diff_path = QC15 / "regression-diff-v14-v15.json"
    if not dec_path.is_file():
        print("verifier-decisions.json belum ada", file=sys.stderr)
        return 2
    decisions = json.loads(dec_path.read_text(encoding="utf-8"))
    action_dec = decisions.get("actions", {})
    scene_dec = decisions.get("scenes", {})
    diff = json.loads(diff_path.read_text(encoding="utf-8")) if diff_path.is_file() else {}
    action_diff = diff.get("action_diff", {})
    actions = json.loads(ACTIONS.read_text(encoding="utf-8"))["actions"]
    scenes = json.loads(SEQ.read_text(encoding="utf-8"))["scenes"]

    base_rows = list(csv.DictReader((QC14 / "action-proof.csv").open(encoding="utf-8-sig")))
    if len(base_rows) != len(actions):
        print(f"baseline rows {len(base_rows)} != actions {len(actions)}", file=sys.stderr)
        return 2
    hdr = list(base_rows[0].keys())
    for col in ("verdict", "category", "verdict_reason", "diff_mean_abs", "diff_max_abs", "proof_frames"):
        assert col in hdr, col

    out_rows = []
    for row in base_rows:
        aid = row["action_id"]
        d = action_diff.get(aid, {})
        changed = int(d.get("changed_frames", 0))
        material = is_material(d)
        row["diff_mean_abs"] = f"{d.get('mean_yavg', 0):.4f}" if d else row.get("diff_mean_abs", "")
        row["diff_max_abs"] = f"{d.get('max_ymax', 0)}" if d else row.get("diff_max_abs", "")
        if aid in action_dec:
            dec = action_dec[aid]
            row["verdict"] = dec["verdict"].upper()
            row["category"] = dec.get("category", row.get("category", ""))
            row["verdict_reason"] = dec["verdict_reason"]
            if dec.get("proof_frames"):
                row["proof_frames"] = dec["proof_frames"]
            row["verdict_reason"] += (
                f" [v15 frame-diff: {changed}/{d.get('frames', 0)} frame berubah, mean_yavg {d.get('mean_yavg', 0)}, max_ymax {d.get('max_ymax', 0)}]"
            )
        else:
            if row["verdict"].upper() != "PASS":
                print(f"ERROR: aksi FAIL baseline {aid} tidak punya keputusan verifier", file=sys.stderr)
                return 1
            if material:
                print(
                    f"ERROR: aksi {aid} berubah material di v15 (mean_yavg {d.get('mean_yavg', 0)}, max_ymax {d.get('max_ymax', 0)}, {changed}/{d.get('frames', 0)} frame) tanpa keputusan verifier",
                    file=sys.stderr,
                )
                return 1
            row["verdict"] = "PASS"
            if changed > 0:
                note = (
                    f" [v15: audit frame-diff hanya noise encoding/batas aksi (mean_yavg {d.get('mean_yavg', 0)} < {MATERIAL_MEAN_YAVG}, max_ymax {d.get('max_ymax', 0)} < {MATERIAL_MAX_YMAX}, {changed}/{d.get('frames', 0)} frame berubah); tidak ada perubahan material; verdict v14 dipertahankan]"
                )
            else:
                note = (
                    f" [v15: identik dengan baseline di audit frame-diff (0/{d.get('frames', 0)} frame berubah); verdict v14 dipertahankan]"
                )
            row["verdict_reason"] = row.get("verdict_reason", "") + note
        out_rows.append(row)

    with (QC15 / "action-proof.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=hdr)
        w.writeheader()
        w.writerows(out_rows)

    by_id = {r["action_id"]: r for r in out_rows}
    scene_actions: dict[str, list[str]] = {}
    for a in actions:
        scene_actions.setdefault(a["scene_id"], []).append(a["id"])

    base_scene = list(csv.DictReader((QC14 / "scene-proof.csv").open(encoding="utf-8-sig")))
    shdr = list(base_scene[0].keys())
    seq_by_id = {s["id"]: s for s in scenes}
    scene_rows = []
    for row in base_scene:
        sid = row["scene_id"]
        ids = scene_actions.get(sid, [])
        npass = sum(by_id[a]["verdict"] == "PASS" for a in ids)
        s = seq_by_id[sid]
        verdict = "PASS" if ids and npass == len(ids) else "FAIL"
        reason = (
            f"Semua {len(ids)} aksi PASS; urutan/lokasi/prop kontinu."
            if verdict == "PASS"
            else f"{len(ids) - npass} dari {len(ids)} aksi FAIL."
        )
        material_changed = sum(1 for a in ids if is_material(action_diff.get(a, {})))
        noise_changed = sum(
            1
            for a in ids
            if int(action_diff.get(a, {}).get("changed_frames", 0)) > 0
            and not is_material(action_diff.get(a, {}))
        )
        if material_changed == 0 and noise_changed == 0:
            reason += " v15: frame-diff audit tidak berubah dari v14."
        elif material_changed == 0:
            reason += (
                f" v15: {noise_changed} aksi hanya diff noise encoding/batas aksi (bukan perubahan material); verdict v14 dipertahankan."
            )
        else:
            reason += f" v15: {material_changed} aksi berubah material dan diperiksa visual pada frame bukti."
            if noise_changed:
                reason += f" {noise_changed} aksi lain hanya diff noise encoding/batas aksi."
        if sid in scene_dec:
            verdict = scene_dec[sid]["verdict"].upper()
            reason = scene_dec[sid]["verdict_reason"]
        row["verdict"] = verdict
        row["actions_pass"] = str(npass)
        row["actions_total"] = str(len(ids))
        row["start_frame"] = str(s["start_frame"])
        row["end_frame"] = str(s["end_frame"])
        row["proof_frame_start"] = str(s["start_frame"])
        row["proof_frame_end"] = str(s["end_frame"])
        row["verdict_reason"] = reason
        scene_rows.append(row)
    with (QC15 / "scene-proof.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=shdr)
        w.writeheader()
        w.writerows(scene_rows)

    apass = sum(r["verdict"] == "PASS" for r in out_rows)
    spass = sum(r["verdict"] == "PASS" for r in scene_rows)
    print(f"action-proof: {apass}/{len(out_rows)} PASS; scene-proof: {spass}/{len(scene_rows)} PASS")
    if apass != len(out_rows) or spass != len(scene_rows):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
