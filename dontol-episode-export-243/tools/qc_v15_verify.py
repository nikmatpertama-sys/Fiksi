#!/usr/bin/env python3
"""Verifier tooling v15 Dontol: metadata, frame diff v14->v15, evidence frames.

Tidak mengisi verdict; hanya mengumpulkan bukti dari file animatic sendiri.
Usage: python3 tools/qc_v15_verify.py [--download] [--frames]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
QC14 = ROOT / "episode/qc/qc-anim-v14"
QC15 = ROOT / "episode/qc/qc-anim-v15"
V14 = QC14 / "animatic-full.mp4"
V15 = QC15 / "animatic-full.mp4"
RELEASE_URL = (
    "https://github.com/nikmatpertama-sys/Fiksi/releases/download/"
    "dontol2-animatic-v15-run3/dontol2-animatic.mp4"
)


def sha256(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def probe(p: pathlib.Path) -> dict:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-show_entries",
            "format=duration,size:stream=codec_type,codec_name,width,height,avg_frame_rate,nb_read_frames",
            "-count_frames", "-of", "json", str(p),
        ],
        text=True,
    )
    return json.loads(out)


def download() -> None:
    if V15.is_file() and V15.stat().st_size > 1_000_000:
        print("v15 animatic sudah ada:", V15)
        return
    V15.parent.mkdir(parents=True, exist_ok=True)
    tmp = V15.with_suffix(".part")
    print("download", RELEASE_URL)
    with urllib.request.urlopen(RELEASE_URL, timeout=120) as r, tmp.open("wb") as f:
        while True:
            b = r.read(1 << 20)
            if not b:
                break
            f.write(b)
    tmp.replace(V15)
    print("saved", V15, V15.stat().st_size)


def frame_diffs() -> dict[int, tuple[float, int]]:
    """Per-frame YAVG/YMAX of |v15-v14| using ffmpeg signalstats."""
    with tempfile.NamedTemporaryFile("r", suffix=".txt", delete=False) as tf:
        log = pathlib.Path(tf.name)
    try:
        filt = (
            "[0:v]scale=160:90[a];[1:v]scale=160:90[b];"
            "[a][b]blend=all_mode=difference,"
            f"signalstats,metadata=print:file={log}"
        )
        subprocess.run(
            ["ffmpeg", "-v", "error", "-i", str(V15), "-i", str(V14),
             "-lavfi", filt, "-f", "null", "-"],
            check=True,
        )
        out: dict[int, tuple[float, int]] = {}
        cur = None
        yavg = 0.0
        ymax = 0
        for line in log.read_text().splitlines():
            m = re.match(r"frame:(\d+)", line)
            if m:
                if cur is not None:
                    out[cur] = (yavg, ymax)
                cur = int(m.group(1))
                yavg, ymax = 0.0, 0
            elif "signalstats.YAVG=" in line:
                yavg = float(line.split("=", 1)[1])
            elif "signalstats.YMAX=" in line:
                ymax = int(float(line.split("=", 1)[1]))
        if cur is not None:
            out[cur] = (yavg, ymax)
        return out
    finally:
        log.unlink(missing_ok=True)


def compress(nums: list[int]) -> list[list[int]]:
    if not nums:
        return []
    out = []
    s = p = nums[0]
    for x in nums[1:]:
        if x == p + 1:
            p = x
        else:
            out.append([s, p])
            s = p = x
    out.append([s, p])
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", action="store_true")
    ap.add_argument("--frames", action="store_true")
    args = ap.parse_args()
    if args.download:
        download()
    if not V15.is_file():
        print("v15 animatic belum ada", file=sys.stderr)
        return 2

    meta = {
        "v14": probe(V14),
        "v15": probe(V15),
        "v15_sha256": sha256(V15),
        "v14_sha256": sha256(V14),
    }
    (QC15 / "ffprobe-v15.json").write_text(json.dumps(meta, indent=1) + "\n")

    acts = json.loads((ROOT / "episode/animation/action-events.json").read_text())["actions"]
    seq = json.loads((ROOT / "episode/animation/scene-sequence.json").read_text())
    scenes = seq["scenes"]
    diffs = frame_diffs()

    changed_frames = [i for i, (avg, mx) in sorted(diffs.items()) if avg >= 0.15 or mx >= 12]

    def stats(lo: int, hi: int) -> dict:
        vals = [diffs.get(i, (0.0, 0))[0] for i in range(lo, hi + 1)]
        mx = [diffs.get(i, (0.0, 0))[1] for i in range(lo, hi + 1)]
        changed = sum(1 for i in range(lo, hi + 1) if diffs.get(i, (0.0, 0))[0] >= 0.15 or diffs.get(i, (0.0, 0))[1] >= 12)
        return {
            "mean_yavg": round(sum(vals) / max(len(vals), 1), 4),
            "max_yavg": round(max(vals) if vals else 0.0, 4),
            "max_ymax": int(max(mx) if mx else 0),
            "changed_frames": changed,
            "frames": len(vals),
        }

    action_diff = {a["id"]: stats(a["start_frame"], a["end_frame"]) for a in acts}
    scene_diff = {s["id"]: stats(s["start_frame"], s["end_frame"]) for s in scenes}
    report = {
        "frames_compared": len(diffs),
        "changed_frames_total": len(changed_frames),
        "changed_frame_ranges": compress(changed_frames),
        "actions_changed": {k: v for k, v in action_diff.items() if v["changed_frames"] > 0},
        "scenes_changed": {k: v for k, v in scene_diff.items() if v["changed_frames"] > 0},
        "action_diff": action_diff,
        "scene_diff": scene_diff,
    }
    (QC15 / "regression-diff-v14-v15.json").write_text(json.dumps(report, indent=1) + "\n")
    print("frames", len(diffs), "changed", len(changed_frames))
    print("actions changed:", {k: (v["changed_frames"], v["frames"], v["max_yavg"]) for k, v in report["actions_changed"].items()})
    print("scenes changed:", {k: (v["changed_frames"], v["frames"]) for k, v in report["scenes_changed"].items()})

    if args.frames:
        ev = QC15 / "evidence-v15"
        ev.mkdir(exist_ok=True)
        targets = {
            "A125": [9674, 9690, 9714, 9725, 9740, 9754],
            "A160": [11578, 11600, 11618, 11640, 11658],
            "A161": [11658, 11680, 11698, 11710, 11720, 11739],
            "A162": [11739, 11760, 11779, 11800, 11819],
            "A163": [11819, 11840, 11860, 11879, 11900, 11920, 11939],
            "A164": [12094, 12140, 12200, 12269],
            "A165": [12120, 12140, 12190, 12210, 12240, 12260, 12281, 12300, 12320, 12333, 12350, 12360, 12373, 12390, 12411, 12420, 12431, 12435, 12442, 12449],
            "A166": [12171, 12230, 12308, 12445],
            "A167": [12450, 12500, 12557, 12600, 12667],
            "A169": [12760, 12785, 12805, 12810, 12830, 12850],
            "A214": [16011, 16020, 16031, 16051, 16060, 16075, 16091],
        }
        for aid, frames in targets.items():
            for fr in frames:
                out = ev / f"{aid}-f{fr:05d}.jpg"
                if out.is_file():
                    continue
                subprocess.run(
                    ["ffmpeg", "-v", "error", "-y", "-ss", f"{fr/30:.6f}",
                     "-i", str(V15), "-frames:v", "1", "-q:v", "2", str(out)],
                    check=True,
                )
        print("evidence frames:", sum(len(v) for v in targets.values()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
