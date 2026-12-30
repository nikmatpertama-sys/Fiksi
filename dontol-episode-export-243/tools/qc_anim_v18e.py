#!/usr/bin/env python3
"""QC animatic v18e (run 17): download release asset, ffprobe, diff vs run 16 (v18d),
extract evidence frames for label 11879 + label peek 12090 + continuity/regression.
Does not write a verdict; collects evidence only.
Usage: python3 tools/qc_anim_v18e.py [--download] [--baseline PATH]
"""
import argparse, hashlib, json, pathlib, subprocess, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
QC = ROOT / "episode/qc/qc-anim-v18e"
NEW = QC / "animatic-full.mp4"
EVID = QC / "evidence"
RELEASE_URL = "https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v18e-run17/dontol2-animatic.mp4"
BASELINE_DEFAULT = "/tmp/v18e/run16.mp4"


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def probe(p):
    return json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-count_frames",
        "-show_entries", "format=duration,size:stream=codec_type,codec_name,width,height,avg_frame_rate,nb_read_frames,pix_fmt",
        "-of", "json", str(p)], text=True))


def download():
    if NEW.is_file() and NEW.stat().st_size > 1_000_000:
        print("sudah ada:", NEW); return
    QC.mkdir(parents=True, exist_ok=True)
    tmp = NEW.with_suffix(".part")
    print("download", RELEASE_URL, flush=True)
    with urllib.request.urlopen(RELEASE_URL, timeout=300) as r, open(tmp, "wb") as f:
        while True:
            b = r.read(1 << 20)
            if not b: break
            f.write(b)
    tmp.rename(NEW)
    print("ok", NEW.stat().st_size)


FRAMES = {
    # target 1: label 11879 (A163 seg2)
    "A163-11849": 11849, "A163-11855": 11855, "A163-11860": 11860, "A163-11870": 11870,
    "A163-11879": 11879, "A163-11888": 11888, "A163-11900": 11900, "A163-11910": 11910,
    "A163-11920": 11920, "A163-11930": 11930, "A163-11939": 11939,
    # target 2: label peek 12090 (close-up Dontol/Nadia)
    "peek-12080": 12080, "peek-12085": 12085, "peek-12088": 12088, "peek-12090": 12090,
    "peek-12094": 12094, "peek-12097": 12097, "peek-12100": 12100, "peek-12105": 12105,
    # continuity
    "cont-A162-11779": 11779, "cont-A162-11819": 11819, "cont-A163-11939": 11939,
    "cont-A164-12094": 12094, "cont-A165-12120": 12120, "cont-A165-12121": 12121,
    "cont-A165-12241": 12241, "cont-A165-12250": 12250,
    # regression: A161 label, book action, A167 serve, wide before close-up
    "reg-A161-11698": 11698, "reg-A161-11720": 11720, "reg-A161-11735": 11735,
    "reg-A163-11860": 11860, "reg-wide-12087": 12087, "reg-A167-12500": 12500,
    "reg-A167-12600": 12600,
}


def extract():
    EVID.mkdir(parents=True, exist_ok=True)
    for name, fr in FRAMES.items():
        out = EVID / f"{name}.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(NEW), "-vf",
                        f"select=eq(n\\,{fr})", "-vsync", "0", "-frames:v", "1", str(out)], check=True)
    print("frames", len(FRAMES))


def frame_diff(old, w=320, h=180):
    def stream(p):
        return subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"scale={w}:{h},format=gray",
                                 "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    import numpy as np
    a = stream(NEW); b = stream(old)
    n = w * h
    diffs = []
    while True:
        ba = a.stdout.read(n); bb = b.stdout.read(n)
        if len(ba) < n or len(bb) < n: break
        x = np.frombuffer(ba, dtype=np.uint8).astype(np.int16)
        y = np.frombuffer(bb, dtype=np.uint8).astype(np.int16)
        d = np.abs(x - y)
        diffs.append([round(float(d.mean()), 3), int(d.max()), round(float((d > 8).mean() * 100), 2)])
    a.wait(); b.wait()
    return diffs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", action="store_true")
    ap.add_argument("--baseline", default=BASELINE_DEFAULT)
    a = ap.parse_args()
    if a.download: download()
    QC.mkdir(parents=True, exist_ok=True)
    meta = {"release_url": RELEASE_URL, "size": NEW.stat().st_size, "sha256": sha256(NEW),
            "probe": probe(NEW)}
    (QC / "ffprobe-v18e.json").write_text(json.dumps(meta, indent=1))
    print("sha256", meta["sha256"], "size", meta["size"])
    base = pathlib.Path(a.baseline)
    if base.is_file():
        diffs = frame_diff(base)
        out = {"baseline": str(base), "baseline_sha256": sha256(base),
               "median_mean": sorted(d[0] for d in diffs)[len(diffs) // 2],
               "changed_frames": {str(i): d for i, d in enumerate(diffs) if d[2] > 8},
               "frames": len(diffs)}
        (QC / "diff-v18d-vs-v18e.json").write_text(json.dumps(out, indent=1))
        print("diff frames", len(diffs), "median", out["median_mean"], "changed", len(out["changed_frames"]))
    extract()


if __name__ == "__main__":
    main()
