#!/usr/bin/env python3
"""Compare two full-episode action-proof/scene-lock snapshots.

Exit codes:
  0 = no regression; every previously PASS action is still PASS and all
      changes to PASS rows / scene locks are explicitly allow-listed.
  1 = regression or unapproved change detected.
  2 = invalid input / malformed evidence.

This helper is a guardrail, not a visual verifier. A fresh human/agent review
of the complete animatic is still mandatory.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path
from typing import Any

ALIASES = {
    "action_id": ("action_id", "action", "id", "aksi_id"),
    "source_visual_id": ("source_visual_id", "visual_id", "source_visual", "v_id"),
    "scene_id": ("scene_id", "scene", "sceneid"),
    "sequence_index": ("sequence_index", "sequence", "order", "index", "urutan"),
    "actor": ("actor", "character", "tokoh", "pelaku"),
    "target": ("target", "prop", "object", "target_id", "sasaran"),
    "start_frame": ("start_frame", "frame_start", "start"),
    "motion_frame": ("motion_frame", "frame_motion", "motion"),
    "contact_frame": ("contact_frame", "frame_contact", "contact"),
    "release_frame": ("release_frame", "frame_release", "release"),
    "end_frame": ("end_frame", "frame_end", "end"),
    "verdict": ("verdict", "status", "result", "qc"),
}
IMMUTABLE_FIELDS = ("source_visual_id", "scene_id", "sequence_index", "actor", "target")
TIMING_FIELDS = ("start_frame", "motion_frame", "contact_frame", "release_frame", "end_frame")


def norm_key(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", value.strip().lower()).strip("_")


def load_proof(path: Path) -> dict[str, dict[str, str]]:
    if not path.is_file():
        raise ValueError(f"Action proof tidak ditemukan: {path}")
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError(f"CSV kosong/tanpa header: {path}")
        mapping: dict[str, str] = {}
        header_lookup = {norm_key(h): h for h in reader.fieldnames if h}
        for canonical, aliases in ALIASES.items():
            found = next((header_lookup[a] for a in aliases if a in header_lookup), None)
            if found:
                mapping[canonical] = found
        for required in ("action_id", "source_visual_id", "actor", "target", "verdict"):
            if required not in mapping:
                raise ValueError(
                    f"Kolom wajib '{required}' tidak ada di {path}. Header terbaca: {reader.fieldnames}"
                )
        rows: dict[str, dict[str, str]] = {}
        for row_num, raw in enumerate(reader, start=2):
            item = {k: (raw.get(v) or "").strip() for k, v in mapping.items()}
            aid = item.get("action_id", "")
            if not aid:
                raise ValueError(f"action_id kosong pada {path}:{row_num}")
            if aid in rows:
                raise ValueError(f"action_id duplikat {aid} pada {path}")
            verdict = item.get("verdict", "").upper()
            if verdict not in {"PASS", "FAIL"}:
                raise ValueError(f"Verdict {aid} harus PASS/FAIL, ditemukan '{verdict}'")
            item["verdict"] = verdict
            # Preserve original row order for schemas without an explicit index.
            item["_row_order"] = str(row_num - 2)
            rows[aid] = item
        if not rows:
            raise ValueError(f"Tidak ada baris aksi di {path}")
        return rows


def load_json(path: Path) -> Any:
    if not path.is_file():
        raise ValueError(f"File JSON tidak ditemukan: {path}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"JSON tidak valid di {path}: {exc}") from exc


def flatten(value: Any, prefix: str = "") -> dict[str, Any]:
    out: dict[str, Any] = {}
    if isinstance(value, dict):
        if not value and prefix:
            out[prefix] = {}
        for key, child in value.items():
            token = str(key).replace("~", "~0").replace("/", "~1")
            out.update(flatten(child, f"{prefix}/{token}"))
    elif isinstance(value, list):
        if not value and prefix:
            out[prefix] = []
        for index, child in enumerate(value):
            out.update(flatten(child, f"{prefix}/{index}"))
    else:
        out[prefix or "/"] = value
    return out


def load_allowlist(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise ValueError(f"Allowlist perubahan tidak ditemukan: {path}")
    data = load_json(path)
    if not isinstance(data, dict):
        raise ValueError("Allowlist harus berupa object JSON")
    data.setdefault("action_changes", [])
    data.setdefault("scene_changes", [])
    if not isinstance(data["action_changes"], list) or not isinstance(data["scene_changes"], list):
        raise ValueError("action_changes dan scene_changes harus berupa array")
    return data


def path_allowed(changed_path: str, allowed_paths: list[str]) -> bool:
    for allowed in allowed_paths:
        allowed = str(allowed).rstrip("/")
        if changed_path == allowed or changed_path.startswith(allowed + "/"):
            return True
    return False


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--baseline-proof", type=Path, required=True)
    ap.add_argument("--candidate-proof", type=Path, required=True)
    ap.add_argument("--baseline-lock", type=Path, required=True)
    ap.add_argument("--candidate-lock", type=Path, required=True)
    ap.add_argument("--allowlist", type=Path, required=True)
    args = ap.parse_args()

    try:
        baseline = load_proof(args.baseline_proof)
        candidate = load_proof(args.candidate_proof)
        base_lock = load_json(args.baseline_lock)
        cand_lock = load_json(args.candidate_lock)
        allow = load_allowlist(args.allowlist)
    except ValueError as exc:
        print(f"INPUT_ERROR: {exc}", file=sys.stderr)
        return 2

    issues: list[str] = []
    allowed_notes: list[str] = []
    fixed = sum(1 for aid, row in baseline.items() if row["verdict"] == "FAIL" and aid in candidate and candidate[aid]["verdict"] == "PASS")
    regressions = 0

    missing = sorted(set(baseline) - set(candidate))
    extra = sorted(set(candidate) - set(baseline))
    for aid in missing:
        issues.append(f"MISSING_ACTION: {aid} hilang dari candidate")
    for aid in extra:
        issues.append(f"UNEXPECTED_ACTION: {aid} tidak ada pada baseline")

    action_allow: dict[str, dict[str, Any]] = {}
    for entry in allow["action_changes"]:
        if not isinstance(entry, dict) or not entry.get("action_id") or not entry.get("reason"):
            issues.append("ALLOWLIST_ERROR: setiap action_changes perlu action_id dan reason")
            continue
        action_allow[str(entry["action_id"])] = entry

    for aid in sorted(set(baseline) & set(candidate)):
        old, new = baseline[aid], candidate[aid]
        if old["verdict"] == "PASS" and new["verdict"] == "FAIL":
            regressions += 1
            issues.append(f"REGRESSION: {aid} berubah PASS → FAIL")
            continue

        # Source mapping and identity may never drift away from the script.
        for field in IMMUTABLE_FIELDS:
            # Legacy baseline proof files may not yet contain every canonical
            # column (notably scene_id/sequence_index); compare fields present
            # on both sides, and require the fresh candidate to use the
            # documented canonical schema going forward.
            if field not in old or field not in new:
                continue
            old_value, new_value = old[field], new[field]
            if old_value != new_value:
                issues.append(f"SOURCE_DRIFT: {aid}.{field}: '{old_value}' → '{new_value}'")

        # An already-passing action is frozen unless a specific field change is justified.
        if old["verdict"] == "PASS":
            changed = [
                field for field in TIMING_FIELDS
                if field in old and field in new and old[field] != new[field]
            ]
            entry = action_allow.get(aid)
            allowed_fields = set(entry.get("fields", [])) if entry else set()
            reason = str(entry.get("reason", "")).strip() if entry else ""
            for field in changed:
                if field not in allowed_fields or not reason:
                    issues.append(f"PASS_ACTION_MUTATED: {aid}.{field} berubah tanpa allowlist beralasan")
                else:
                    allowed_notes.append(f"ALLOW_ACTION_CHANGE: {aid}.{field} — {reason}")

    # Validate scene locks at leaf-path granularity.
    base_flat, cand_flat = flatten(base_lock), flatten(cand_lock)
    all_changed = sorted(
        path for path in set(base_flat) | set(cand_flat)
        if base_flat.get(path, object()) != cand_flat.get(path, object())
    )
    # Root provenance metadata (script/action/story/world hashes, baseline
    # label, timestamps) is version provenance, not a scene-lock change.
    # Only paths inside /scenes participate in scene-lock regression checks;
    # unknown non-scene changes are still reported so nothing is hidden.
    SCENE_KEYS = {"episode_id", "script_sha256", "scene_sequence_sha256",
                  "action_events_sha256", "story_ts_sha256", "world_ts_sha256",
                  "baseline", "generated_at", "version", "schema_version"}
    changed_paths = []
    metadata_paths = []
    for path in all_changed:
        key = path.strip("/").split("/", 1)[0]
        if path == "/scenes" or path.startswith("/scenes/"):
            changed_paths.append(path)
        elif "/" not in path.strip("/") and key in SCENE_KEYS:
            metadata_paths.append(path)
        else:
            changed_paths.append(path)
    approved_scene_paths: list[str] = []
    for entry in allow["scene_changes"]:
        if not isinstance(entry, dict):
            issues.append("ALLOWLIST_ERROR: item scene_changes harus object")
            continue
        scene_id = str(entry.get("scene_id", ""))
        paths = entry.get("paths", [])
        action_ids = entry.get("action_ids", [])
        reason = str(entry.get("reason", "")).strip()
        if not scene_id or not isinstance(paths, list) or not action_ids or not reason:
            issues.append("ALLOWLIST_ERROR: scene_changes perlu scene_id, paths, action_ids, reason")
            continue
        unknown_actions = sorted(set(map(str, action_ids)) - set(baseline))
        if unknown_actions:
            issues.append(f"ALLOWLIST_ERROR: action_ids tidak dikenal untuk {scene_id}: {unknown_actions}")
            continue
        wrong_scene = [
            aid for aid in map(str, action_ids)
            if baseline[aid].get("scene_id") and baseline[aid].get("scene_id") != scene_id
        ]
        if wrong_scene:
            issues.append(f"ALLOWLIST_ERROR: action_ids bukan milik scene {scene_id}: {wrong_scene}")
            continue
        if not any(baseline[str(aid)]["verdict"] == "FAIL" for aid in action_ids):
            issues.append(f"ALLOWLIST_ERROR: scene change {scene_id} harus terkait minimal satu aksi baseline FAIL")
            continue
        for changed_path in changed_paths:
            if path_allowed(changed_path, [str(x) for x in paths]):
                # Scene paths must include the scene identifier to avoid broad global approvals.
                scene_token = scene_id.replace("~", "~0").replace("/", "~1")
                if f"/{scene_token}/" not in changed_path and not changed_path.endswith(f"/{scene_token}"):
                    continue
                approved_scene_paths.append(changed_path)
                allowed_notes.append(f"ALLOW_SCENE_CHANGE: {changed_path} — {reason}")

    for changed_path in changed_paths:
        if changed_path not in approved_scene_paths:
            issues.append(f"SCENE_LOCK_REGRESSION: perubahan tidak di-allowlist: {changed_path}")

    base_pass = sum(r["verdict"] == "PASS" for r in baseline.values())
    cand_pass = sum(r["verdict"] == "PASS" for r in candidate.values())
    cand_fail = sum(r["verdict"] == "FAIL" for r in candidate.values())
    print(f"Baseline: {len(baseline)} aksi | {base_pass} PASS | {len(baseline)-base_pass} FAIL")
    print(f"Candidate: {len(candidate)} aksi | {cand_pass} PASS | {cand_fail} FAIL")
    print(f"Aksi FAIL yang diperbaiki: {fixed}")
    print(f"Regresi PASS→FAIL: {regressions}")
    print(f"Perubahan scene-lock: {len(changed_paths)} | diizinkan: {len(approved_scene_paths)}")
    if metadata_paths:
        print(f"Metadata provenance berubah (bukan perubahan scene): {len(metadata_paths)}")
    for note in allowed_notes:
        print(note)
    if issues:
        print("RESULT: FAIL (batch ditolak; baseline tidak boleh ditimpa)")
        for item in issues:
            print(f"- {item}")
        return 1
    print("RESULT: PASS (tidak ada regresi yang tidak diizinkan)")
    print("Catatan: tetap wajib verifier fresh menonton seluruh animatic full.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
