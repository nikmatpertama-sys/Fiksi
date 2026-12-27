#!/usr/bin/env python3
"""Download + QC file animasi penuh 1280x720 Dontol v15 (Tahap 5).

Output ke episode/qc/qc-anim-v15/full/:
- ffprobe-full.json, full-qc-0.1s.json, full-vs-animatic-diff.json
- frames/*.jpg (frame bukti 1280x720 untuk pemeriksaan visual)
File penuh disimpan di episode/anim-v15.mp4 (tidak di-commit; ada di release).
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
QC15 = ROOT / "episode/qc/qc-anim-v15"
FULL = ROOT / "episode/anim-v15.mp4"
ANIM = QC15 / "animatic-full.mp4"
OUT = QC15 / "full"
RELEASE_URL = (
    "https://github.com/nikmatpertama-sys/Fiksi/releases/download/"
    "dontol2-animation-v15-run4/dontol2-animation.mp4"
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
    if FULL.is_file() and FULL.stat().st_size > 100_000_000:
        print("file penuh sudah ada:", FULL, FULL.stat().st_size)
        return
    FULL.parent.mkdir(parents=True, exist_ok=True)
    tmp = FULL.with_suffix(".part")
    print("download", RELEASE_URL, flush=True)
    done = 0
    with urllib.request.urlopen(RELEASE_URL, timeout=180) as r, tmp.open("wb") as f:
        while True:
            b = r.read(1 << 20)
            if not b:
                break
            f.write(b)
            done += len(b)
            if done % (50 << 20) < (1 << 20):
                print(f"  {done / (1 << 20):.0f} MB", flush=True)
    tmp.replace(FULL)
    print("saved", FULL, FULL.stat().st_size)


def parse_signalstats(log: pathlib.Path) -> list[tuple[float, float]]:
    rows: list[tuple[float, float]] = []
    yavg = None
    ymax = None
    for line in log.read_text().splitlines():
        if line.startswith("frame:"):
            if yavg is not None:
                rows.append((yavg, ymax or 0.0))
            yavg, ymax = None, None
        elif "signalstats.YAVG=" in line:
            yavg = float(line.split("=", 1)[1])
        elif "signalstats.YMAX=" in line:
            ymax = float(line.split("=", 1)[1])
    if yavg is not None:
        rows.append((yavg, ymax or 0.0))
    return rows


def temporal_audit(video: pathlib.Path) -> dict:
    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td)
        luma_log = td / "luma.txt"
        diff_log = td / "diff.txt"
        subprocess.run(
            ["ffmpeg", "-v", "error", "-i", str(video),
             "-vf", f"fps=10,scale=320:180,format=gray,signalstats,metadata=print:file={luma_log}",
             "-f", "null", "-"],
            check=True,
        )
        subprocess.run(
            ["ffmpeg", "-v", "error", "-i", str(video),
             "-vf", f"fps=10,scale=320:180,format=gray,tblend=all_mode=difference,signalstats,metadata=print:file={diff_log}",
             "-f", "null", "-"],
            check=True,
        )
        luma = [v[0] for v in parse_signalstats(luma_log)]
        dif = [v[0] for v in parse_signalstats(diff_log)]
    n = min(len(luma), len(dif))
    luma = luma[:n]
    dif = dif[:n]
    black = [round(i / 10, 1) for i, v in enumerate(luma) if v < 10]
    frozen = []
    i = 0
    while i < n:
        if dif[i] < 0.02:
            j = i
            while j < n and dif[j] < 0.02:
                j += 1
            if j - i >= 2:
                frozen.append([round(i / 10, 1), round(j / 10, 1)])
            i = j
        else:
            i += 1
    pops = [round(i / 10, 1) for i, v in enumerate(dif) if v > 25]
    s = sorted(dif)

    def pct(q: float) -> float:
        return round(s[min(len(s) - 1, int(q * (len(s) - 1)))], 2)

    return {
        "bins_0.1s": n,
        "black_count": len(black),
        "black_times": black[:20],
        "frozen_spans": frozen[:50],
        "diff_median": pct(0.5),
        "diff_p99": pct(0.99),
        "pop_count_gt25": len(pops),
        "pop_times_first30": pops[:30],
    }


def diff_vs_animatic() -> dict:
    with tempfile.NamedTemporaryFile("r", suffix=".txt", delete=False) as tf:
        log = pathlib.Path(tf.name)
    try:
        filt = (
            "[0:v]scale=160:90[a];[1:v]scale=160:90[b];"
            "[a][b]blend=all_mode=difference,"
            f"signalstats,metadata=print:file={log}"
        )
        subprocess.run(
            ["ffmpeg", "-v", "error", "-i", str(FULL), "-i", str(ANIM),
             "-lavfi", filt, "-f", "null", "-"],
            check=True,
        )
        rows = parse_signalstats(log)
        n = len(rows)
        yavg = [r[0] for r in rows]
        ymax = [r[1] for r in rows]
        return {
            "frames": n,
            "mean_yavg": round(sum(yavg) / max(n, 1), 4),
            "max_yavg": round(max(yavg) if yavg else 0.0, 4),
            "max_ymax": int(max(ymax) if ymax else 0),
            "frames_yavg_gt10": sum(1 for v in yavg if v > 10),
        }
    finally:
        log.unlink(missing_ok=True)


def extract_frames() -> None:
    fr_dir = OUT / "frames"
    fr_dir.mkdir(parents=True, exist_ok=True)
    frames = {
        "A125-two-shot": 9674,
        "A125-insert-layar": 9714,
        "A135-pesan-ponsel": 10171,
        "A161-label-paket": 11710,
        "A162-tangan-karung": 11779,
        "A163-buku-agen": 11900,
        "A165-buku-h01": 12300,
        "A165-laptop-h01": 12260,
        "A165-buku-h02": 12350,
        "A165-buku-catatan": 12420,
        "A165-laptop-catatan": 12435,
        "A169-tumpuk-rak": 12810,
        "A214-tangan-buku": 16075,
        "S001-establishing": 0,
        "S052-akhir": 20000,
    }
    for name, fr in frames.items():
        out = fr_dir / f"{name}-f{fr:05d}.jpg"
        if out.is_file():
            continue
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-ss", f"{fr / 30:.6f}",
             "-i", str(FULL), "-frames:v", "1", "-q:v", "2", str(out)],
            check=True,
        )
    print("frames:", len(list(fr_dir.glob("*.jpg"))))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", action="store_true")
    ap.add_argument("--no-audit", action="store_true")
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    if args.download:
        download()
    if not FULL.is_file():
        print("file penuh belum ada:", FULL, file=sys.stderr)
        return 2
    meta = {
        "file": str(FULL.relative_to(ROOT)),
        "size_bytes": FULL.stat().st_size,
        "sha256": sha256(FULL),
        "ffprobe": probe(FULL),
        "release_url": RELEASE_URL,
    }
    (OUT / "ffprobe-full.json").write_text(json.dumps(meta, indent=1) + "\n")
    streams = meta["ffprobe"]["streams"]
    v = [s for s in streams if s.get("codec_type") == "video"][0]
    a = [s for s in streams if s.get("codec_type") == "audio"]
    ok = (
        v.get("width") == 1280
        and v.get("height") == 720
        and v.get("avg_frame_rate") == "30/1"
        and str(v.get("nb_read_frames")) == "20014"
        and not a
    )
    print("probe:", v.get("codec_name"), f"{v.get('width')}x{v.get('height')}",
          v.get("avg_frame_rate"), v.get("nb_read_frames"), "audio=", len(a), "OK" if ok else "FAIL")
    if not args.no_audit:
        audit = temporal_audit(FULL)
        (OUT / "full-qc-0.1s.json").write_text(json.dumps(audit, indent=1) + "\n")
        print("audit:", {k: audit[k] for k in ("bins_0.1s", "black_count", "diff_median", "diff_p99", "pop_count_gt25")})
        if ANIM.is_file():
            dv = diff_vs_animatic()
            (OUT / "full-vs-animatic-diff.json").write_text(json.dumps(dv, indent=1) + "\n")
            print("vs animatic:", dv)
    extract_frames()
    (OUT / "status.txt").write_text("OK\n" if ok else "FORMAT_FAIL\n")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
