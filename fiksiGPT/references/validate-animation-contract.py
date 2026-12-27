#!/usr/bin/env python3
"""Fail-hard structural validator for Fiksi animation source/timeline data.

This checks bookkeeping and deterministic wiring. It does NOT replace the
independent human/agent review of SCRIPT.md against the rendered animatic.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any


def fail(message: str) -> None:
    raise ValueError(message)


def read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001 - produce a useful validation error
        fail(f"Tidak bisa membaca JSON {path}: {exc}")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def normalized(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def require(condition: bool, message: str) -> None:
    if not condition:
        fail(message)


def as_int(value: Any, label: str) -> int:
    require(isinstance(value, int) and not isinstance(value, bool), f"{label} harus integer")
    return value


def unique_ids(rows: list[dict[str, Any]], key: str, label: str) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for row in rows:
        value = row.get(key)
        require(isinstance(value, str) and value.strip(), f"{label}: {key} kosong/tidak valid")
        require(value not in result, f"{label}: ID duplikat {value}")
        result[value] = row
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--script", required=True, type=Path, help="SCRIPT.md yang dikunci")
    parser.add_argument("--script-lock", required=True, type=Path, help="script-lock.json")
    parser.add_argument("--sequence", required=True, type=Path, help="animation/scene-sequence.json")
    parser.add_argument("--actions", required=True, type=Path, help="animation/action-events.json")
    parser.add_argument("--timeline", required=True, type=Path, help="animation/action-timeline.csv")
    parser.add_argument("--story", required=True, type=Path, help="story.ts yang merender episode")
    args = parser.parse_args()

    for path in (args.script, args.script_lock, args.sequence, args.actions, args.timeline, args.story):
        require(path.is_file(), f"File wajib tidak ditemukan: {path}")

    script_hash = sha256(args.script)
    lock = read_json(args.script_lock)
    require(isinstance(lock.get("source_filename"), str) and lock["source_filename"].strip(),
            "script-lock.json harus mencatat source_filename naskah yang dipilih")
    require(lock.get("sha256") == script_hash,
            "HASH SCRIPT BERUBAH: script-lock.json tidak cocok dengan SCRIPT.md; peta/timeline harus dibuat ulang")
    require(lock.get("approved") is True,
            "SCRIPT BELUM DIKUNCI: script-lock.json harus menyatakan approved=true")

    sequence = read_json(args.sequence)
    events = read_json(args.actions)
    require(sequence.get("schema_version") == 1, "scene-sequence.json schema_version harus 1")
    require(sequence.get("script_sha256") == script_hash,
            "Hash naskah di scene-sequence.json tidak cocok dengan SCRIPT.md")
    require(events.get("schema_version") == 1, "action-events.json harus berupa objek schema_version=1")
    require(events.get("script_sha256") == script_hash,
            "Hash naskah di action-events.json tidak cocok dengan SCRIPT.md")

    fps = as_int(sequence.get("fps"), "scene-sequence.fps")
    total_frames = as_int(sequence.get("total_frames"), "scene-sequence.total_frames")
    require(fps == 30, f"FPS episode harus 30, ditemukan {fps}")
    require(total_frames > 0, "total_frames harus > 0")

    beats = sequence.get("beats")
    scenes = sequence.get("scenes")
    visuals = sequence.get("visuals")
    holds = sequence.get("holds", [])
    action_rows = events.get("actions")
    for label, rows in (("beats", beats), ("scenes", scenes), ("visuals", visuals),
                        ("holds", holds), ("actions", action_rows)):
        require(isinstance(rows, list), f"{label} harus berupa array")
    require(beats and scenes and visuals, "Beat, scene, dan visual tidak boleh kosong")

    beat_by_id = unique_ids(beats, "id", "beats")
    scene_by_id = unique_ids(scenes, "id", "scenes")
    visual_by_id = unique_ids(visuals, "id", "visuals")
    action_by_id = unique_ids(action_rows, "id", "actions")

    # Source chronology must be strictly increasing. Time jumps are represented
    # at their written position, not by reordering source sequence indices.
    def ordered(rows: list[dict[str, Any]], label: str) -> None:
        indices = [as_int(row.get("sequence_index"), f"{label}.sequence_index") for row in rows]
        require(indices == sorted(indices), f"Urutan {label} tidak sama dengan urutan naskah")
        require(len(indices) == len(set(indices)), f"sequence_index {label} harus unik")

    ordered(beats, "beats")
    ordered(scenes, "scenes")
    ordered(visuals, "visuals")
    beat_order = {row["id"]: as_int(row.get("sequence_index"), f"{row['id']}.sequence_index") for row in beats}
    scene_order = {row["id"]: as_int(row.get("sequence_index"), f"{row['id']}.sequence_index") for row in scenes}
    visual_order = {row["id"]: as_int(row.get("sequence_index"), f"{row['id']}.sequence_index") for row in visuals}
    previous_start = -1
    for beat in beats:
        start = as_int(beat.get("start_frame"), f"{beat['id']}.start_frame")
        end = as_int(beat.get("end_frame"), f"{beat['id']}.end_frame")
        require(0 <= start <= end < total_frames, f"Frame beat {beat['id']} tidak valid")
        require(start >= previous_start, "Frame beat mundur dari urutan naskah")
        previous_start = start

    script_text = normalized(args.script.read_text(encoding="utf-8", errors="replace"))
    visual_ids_in_scenes: list[str] = []
    previous_scene_start = -1
    for scene in scenes:
        require(scene.get("beat_id") in beat_by_id, f"Scene {scene['id']} merujuk beat yang tidak ada")
        start = as_int(scene.get("start_frame"), f"{scene['id']}.start_frame")
        end = as_int(scene.get("end_frame"), f"{scene['id']}.end_frame")
        require(0 <= start <= end < total_frames, f"Frame scene {scene['id']} di luar episode")
        require(start >= previous_scene_start, "Frame scene mundur dari urutan naskah")
        previous_scene_start = start
        beat = beat_by_id[scene["beat_id"]]
        require(beat["start_frame"] <= start and end <= beat["end_frame"],
                f"Rentang scene {scene['id']} keluar dari rentang beat")
        ids = scene.get("visual_ids")
        require(isinstance(ids, list) and ids, f"Scene {scene['id']} harus memuat visual_ids")
        require(beat_order[scene["beat_id"]] <= scene_order[scene["id"]],
                f"Scene {scene['id']} mendahului beat sumbernya")
        visual_ids_in_scenes.extend(ids)

    previous_visual_start = -1
    for visual in visuals:
        vid = visual["id"]
        require(visual.get("beat_id") in beat_by_id, f"Visual {vid} merujuk beat yang tidak ada")
        require(visual.get("scene_id") in scene_by_id, f"Visual {vid} merujuk scene yang tidak ada")
        source_text = visual.get("source_text")
        require(isinstance(source_text, str) and normalized(source_text), f"Visual {vid} source_text kosong")
        require(normalized(source_text) in script_text,
                f"Kutipan sumber {vid} tidak ditemukan di SCRIPT.md; jangan ubah/karang kutipan")
        start = as_int(visual.get("start_frame"), f"{vid}.start_frame")
        end = as_int(visual.get("end_frame"), f"{vid}.end_frame")
        require(0 <= start <= end < total_frames, f"Frame visual {vid} di luar episode")
        require(start >= previous_visual_start, "Frame VISUAL mundur dari urutan naskah")
        previous_visual_start = start
        beat = beat_by_id[visual["beat_id"]]
        require(beat["start_frame"] <= start and end <= beat["end_frame"],
                f"Rentang visual {vid} keluar dari rentang beat")
        scene = scene_by_id[visual["scene_id"]]
        require(scene["beat_id"] == visual["beat_id"], f"Beat visual {vid} tidak cocok dengan scene")
        require(scene_order[visual["scene_id"]] <= visual_order[vid],
                f"Visual {vid} mendahului scene sumbernya")
        require(scene["start_frame"] <= start <= end <= scene["end_frame"],
                f"Rentang visual {vid} keluar dari rentang scene")

    require(len(visual_ids_in_scenes) == len(set(visual_ids_in_scenes)),
            "Satu Vxxx dimasukkan ke lebih dari satu scene")
    require(set(visual_ids_in_scenes) == set(visual_by_id),
            "Daftar visual_ids pada scene tidak sama persis dengan daftar Vxxx")
    for scene in scenes:
        ids = scene["visual_ids"]
        require(ids == sorted(ids, key=lambda vid: visual_order.get(vid, -1)),
                f"Urutan visual_ids pada scene {scene['id']} tidak mengikuti naskah")

    holds_by_visual: dict[str, dict[str, Any]] = {}
    for hold in holds:
        vid = hold.get("source_visual_id")
        require(vid in visual_by_id, f"Hold merujuk Vxxx yang tidak ada: {vid}")
        require(vid not in holds_by_visual, f"Hold duplikat untuk {vid}")
        require(isinstance(hold.get("reason"), str) and hold["reason"].strip(),
                f"Hold {vid} harus punya alasan naskah yang jelas")
        holds_by_visual[vid] = hold

    # `action_ids` on each Vxxx is the mapping contract between the visual
    # execution map and the runtime events consumed by story.ts.
    expected_action_ids: dict[str, list[str]] = {}
    for vid, visual in visual_by_id.items():
        declared = visual.get("action_ids")
        require(isinstance(declared, list),
                f"Visual {vid} wajib memiliki action_ids (array; [] hanya untuk non-action/hold)")
        require(all(isinstance(aid, str) and aid.strip() for aid in declared),
                f"Visual {vid}: action_ids berisi ID kosong/tidak valid")
        require(len(declared) == len(set(declared)),
                f"Visual {vid}: action_ids duplikat")
        expected_action_ids[vid] = declared

    actions_by_visual: dict[str, list[dict[str, Any]]] = {}
    action_sequence_indices: list[int] = []
    for action in action_rows:
        aid = action["id"]
        vid = action.get("source_visual_id")
        require(vid in visual_by_id, f"Aksi {aid} tidak punya sumber Vxxx yang valid")
        require(action.get("beat_id") == visual_by_id[vid]["beat_id"], f"Beat aksi {aid} tidak cocok")
        require(action.get("scene_id") == visual_by_id[vid]["scene_id"], f"Scene aksi {aid} tidak cocok")
        require(action.get("sequence_index") == visual_order[vid],
                f"Aksi {aid}: sequence_index harus sama dengan urutan Vxxx sumber")
        subsequence = as_int(action.get("subsequence_index"), f"{aid}.subsequence_index")
        require(subsequence >= 0, f"Aksi {aid}: subsequence_index harus >= 0")
        action_sequence_indices.append(as_int(action.get("sequence_index"), f"{aid}.sequence_index"))
        require(isinstance(action.get("actor"), str) and action["actor"].strip(), f"Aksi {aid}: actor kosong")
        require(isinstance(action.get("actor_id"), str) and action["actor_id"].strip(), f"Aksi {aid}: actor_id runtime kosong")
        require(isinstance(action.get("verb"), str) and action["verb"].strip(), f"Aksi {aid}: verb kosong")
        require("target" in action and "target_id" in action,
                f"Aksi {aid}: field target dan target_id wajib ada (target_id null bila tanpa target)")
        if action.get("target") == "none":
            require(action.get("target_id") is None, f"Aksi {aid}: target_id harus null saat target=none")
        else:
            require(isinstance(action.get("target_id"), str) and action["target_id"].strip(),
                    f"Aksi {aid}: target_id runtime kosong untuk aksi bertarget")
        start = as_int(action.get("start_frame"), f"{aid}.start_frame")
        end = as_int(action.get("end_frame"), f"{aid}.end_frame")
        require(0 <= start < end < total_frames, f"Rentang frame aksi {aid} tidak valid")
        visual = visual_by_id[vid]
        require(visual["start_frame"] <= start <= end <= visual["end_frame"],
                f"Rentang aksi {aid} keluar dari rentang visual sumber {vid}")
        requires_contact = action.get("requires_contact") is True
        contact = action.get("contact_frame")
        if requires_contact:
            contact = as_int(contact, f"{aid}.contact_frame")
            require(start <= contact <= end, f"Frame kontak aksi {aid} di luar rentang aksi")
        elif contact is not None:
            contact = as_int(contact, f"{aid}.contact_frame")
            require(start <= contact <= end, f"Frame kontak aksi {aid} di luar rentang aksi")
        release = action.get("release_frame")
        if release is not None:
            release = as_int(release, f"{aid}.release_frame")
            require(start <= release <= end, f"Frame release aksi {aid} di luar rentang aksi")
        keyframes = action.get("motion_keyframes")
        require(isinstance(keyframes, list) and len(keyframes) >= 3,
                f"Aksi {aid} harus memiliki minimal 3 motion_keyframes nyata")
        for item in keyframes:
            require(isinstance(item, dict), f"Aksi {aid}: setiap motion_keyframe harus berupa objek")
            require(any(k in item for k in ("position", "rotation", "scale", "actor_pose", "actor_position", "actor_rotation", "actor_scale", "actor_transform", "target_transform", "hand_pose", "body_pose", "target_position", "target_rotation", "target_scale", "pivot_rotation", "prop_state", "contact_state", "gait")),
                    f"Aksi {aid}: setiap keyframe harus memuat data transform/pose aktual")
        kf = [as_int(item.get("frame"), f"{aid}.keyframe.frame") for item in keyframes]
        require(kf == sorted(kf) and len(kf) == len(set(kf)),
                f"Keyframe aksi {aid} harus berurutan dan unik")
        require(kf[0] == start and kf[-1] == end,
                f"Keyframe pertama/terakhir aksi {aid} harus sama dengan start/end frame")
        if requires_contact:
            require(contact in kf, f"Frame kontak aksi {aid} wajib punya keyframe eksplisit")
        if release is not None:
            require(release in kf, f"Frame release aksi {aid} wajib punya keyframe eksplisit")
        require(action.get("implemented") is True,
                f"Aksi {aid} belum ditandai implemented=true setelah dihubungkan ke renderer")
        actions_by_visual.setdefault(vid, []).append(action)

    require(action_sequence_indices == sorted(action_sequence_indices),
            "Urutan actions dalam action-events.json tidak mengikuti sequence_index naskah")
    for vid, group in actions_by_visual.items():
        subs = [as_int(row.get("subsequence_index"), f"{row['id']}.subsequence_index") for row in group]
        require(subs == sorted(subs) and len(subs) == len(set(subs)),
                f"Urutan subsequence_index pada aksi {vid} tidak unik/terurut")
        starts = [as_int(row.get("start_frame"), f"{row['id']}.start_frame") for row in group]
        require(starts == sorted(starts), f"Urutan start_frame aksi dari {vid} berlawanan dengan urutan langkah naskah")

    # Every VISUAL must map exactly to the runtime action IDs, or carry an
    # explicitly justified non-action visual/hold record.
    for vid, visual in visual_by_id.items():
        actual_ids = [action["id"] for action in actions_by_visual.get(vid, [])]
        require(expected_action_ids[vid] == actual_ids,
                f"Visual {vid}: action_ids pada scene-sequence.json tidak sama persis/urut dengan action-events.json")
        if not actual_ids:
            reason = visual.get("non_action_reason")
            require(vid in holds_by_visual or (isinstance(reason, str) and reason.strip()),
                    f"Visual {vid} tidak punya Axxx atau alasan non-action/hold yang eksplisit")

    # Check CSV is a faithful evidence index of the runtime action data.
    with args.timeline.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))
    require(set((rows[0].keys() if rows else [])) >=
            {"action_id", "source_visual_id", "start_frame", "contact_frame", "end_frame"},
            "action-timeline.csv wajib memiliki header action_id/source_visual_id/start_frame/contact_frame/end_frame")
    csv_by_id = unique_ids(rows, "action_id", "action-timeline.csv") if rows else {}
    require(set(csv_by_id) == set(action_by_id),
            "ID action-timeline.csv tidak sama persis dengan action-events.json")
    for aid, action in action_by_id.items():
        row = csv_by_id[aid]
        for field, expected in (("source_visual_id", action["source_visual_id"]),
                                ("start_frame", action["start_frame"]),
                                ("contact_frame", "" if action.get("contact_frame") is None else action["contact_frame"]),
                                ("end_frame", action["end_frame"])):
            require(str(row.get(field, "")) == str(expected),
                    f"action-timeline.csv tidak sinkron pada {aid}.{field}")

    story = args.story.read_text(encoding="utf-8", errors="replace")
    code_only = re.sub(r"/\*.*?\*/|//[^\n]*", " ", story, flags=re.S)
    require(re.search(r"import\s+\w+\s+from\s+['\"][^'\"]*action-events\.json['\"]", code_only),
            "story.ts wajib mengimpor action-events.json")
    require(re.search(r"import\s+\w+\s+from\s+['\"][^'\"]*scene-sequence\.json['\"]", code_only),
            "story.ts wajib mengimpor scene-sequence.json")
    require(re.search(r"actionEvents\s*\.\s*actions\s*\.", code_only),
            "story.ts wajib mengiterasi/mencari actionEvents.actions untuk runtime")
    require(all(re.search(r"\.\s*" + field + r"\b", code_only) for field in
                ("source_visual_id", "actor_id", "target_id", "start_frame", "end_frame")),
            "story.ts wajib memakai sumber visual, actor, target, serta batas frame aksi")
    require(re.search(r"sceneSequence\s*\.\s*scenes\s*\.", code_only),
            "story.ts wajib memakai sceneSequence.scenes untuk urutan/batas scene")
    require(re.search(r"\.motion_keyframes\s*\.", code_only) is not None,
            "story.ts wajib mengambil motion_keyframes dari actionEvents runtime")
    require(re.search(r"useCurrentFrame\s*\(", code_only) is not None,
            "story.ts wajib memakai useCurrentFrame() untuk frame absolut")
    require(re.search(r"interpolate\s*\(", code_only) is not None,
            "story.ts wajib menginterpolasi gerak dari keyframe secara deterministik")
    require("Math.random" not in code_only,
            "Math.random dilarang: render per chunk wajib deterministik untuk setiap absolute frame")

    print("PASS — animation contract struktural")
    print(f"script_sha256={script_hash}")
    print(f"beats={len(beats)} scenes={len(scenes)} visuals={len(visuals)} actions={len(action_rows)} holds={len(holds)}")
    print(f"fps={fps} total_frames={total_frames}")
    print("CATATAN: PASS ini hanya validasi struktur; verifier fresh tetap wajib mencocokkan SCRIPT.md dengan animatic full.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ValueError as exc:
        print(f"FAIL — {exc}", file=sys.stderr)
        raise SystemExit(1)
