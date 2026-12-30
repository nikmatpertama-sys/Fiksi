#!/usr/bin/env python3
"""QC animatic v18e4 (run 20): download release asset, ffprobe, diff vs run 19
(v18e3), extract evidence frames for A163 full-body framing, label 11879,
target 2 12088-12105, and regression samples. Collects evidence only.
Usage: python3 tools/qc_anim_v18e4.py [--download]
"""
import argparse, hashlib, json, pathlib, subprocess, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
QC = ROOT / "episode/qc/qc-anim-v18e4"
NEW = pathlib.Path("/tmp/v18e4probe/run20.mp4")
EVID = QC / "evidence-ci"
RELEASE_URL = "https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v18e3-run20/dontol2-animatic.mp4"
BASELINE_URL = "https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v18e3-run19/dontol2-animatic.mp4"
BASELINE_DEFAULT = "/tmp/v18e3/run19.mp4"
FFMPEG = "/opt/freebuff/ffmpeg/b6.1.1/ffmpeg"
FFPROBE = "/opt/freebuff/ffmpeg/b6.1.1/ffprobe"


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def probe(p):
    return json.loads(subprocess.check_output([
        FFPROBE, "-v", "error", "-count_frames",
        "-show_entries", "format=duration,size:stream=codec_type,codec_name,width,height,avg_frame_rate,nb_read_frames,pix_fmt",
        "-of", "json", str(p)], text=True))


def fetch(url, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.is_file() and dest.stat().st_size > 1_000_000:
        print("sudah ada:", dest, flush=True); return
    tmp = dest.with_suffix(".part")
    print("download", url, flush=True)
    with urllib.request.urlopen(url, timeout=300) as r, open(tmp, "wb") as f:
        while True:
            b = r.read(1 << 20)
            if not b: break
            f.write(b)
    tmp.rename(dest)
    print("ok", dest.stat().st_size, flush=True)


FRAMES = {
    "A163-11819": 11819, "A163-11825": 11825, "A163-11830": 11830,
    "A163-11840": 11840, "A163-11848": 11848, "A163-11849": 11849,
    "A163-11850": 11850, "A163-11853": 11853, "A163-11856": 11856,
    "A163-11860": 11860, "A163-11870": 11870, "A163-11879": 11879,
    "A163-11890": 11890, "A163-11900": 11900, "A163-11910": 11910,
    "A163-11920": 11920, "A163-11930": 11930, "A163-11939": 11939,
    "peek-12080": 12080, "peek-12085": 12085, "peek-12088": 12088,
    "peek-12090": 12090, "peek-12094": 12094, "peek-12097": 12097,
    "peek-12100": 12100, "peek-12105": 12105,
    "reg-A161-11698": 11698, "reg-A161-11720": 11720, "reg-A161-11735": 11735,
    "reg-A162-11779": 11779, "reg-wide-12087": 12087,
    "reg-A165-12120": 12120, "reg-A165-12121": 12121, "reg-A167-12500": 12500,
}


def extract():
    EVID.mkdir(parents=True, exist_ok=True)
    for name, fr in FRAMES.items():
        out = EVID / f"{name}.png"
        subprocess.run([FFMPEG, "-v", "error", "-y", "-i", str(NEW), "-vf",
                        f"select=eq(n\\,{fr})", "-vsync", "0", "-frames:v", "1", str(out)], check=True)
    print("frames", len(FRAMES))


def frame_diff(old, w=320, h=180):
    def stream(p):
        return subprocess.Popen([FFMPEG, "-v", "error", "-i", str(p), "-vf", f"scale={w}:{h},format=gray",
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
    if a.download:
        fetch(RELEASE_URL, NEW)
        base_p = pathlib.Path(a.baseline)
        if not base_p.is_file():
            fetch(BASELINE_URL, base_p)
    QC.mkdir(parents=True, exist_ok=True)
    meta = {"release_url": RELEASE_URL, "size": NEW.stat().st_size, "sha256": sha256(NEW),
            "probe": probe(NEW)}
    (QC / "ffprobe-v18e4.json").write_text(json.dumps(meta, indent=1))
    print("sha256", meta["sha256"], "size", meta["size"])
    base = pathlib.Path(a.baseline)
    if base.is_file():
        diffs = frame_diff(base)
        out = {"baseline": str(base), "baseline_sha256": sha256(base),
               "median_mean": sorted(d[0] for d in diffs)[len(diffs) // 2],
               "changed_frames": {str(i): d for i, d in enumerate(diffs) if d[2] > 8},
               "frames": len(diffs)}
        (QC / "diff-v18e3-vs-v18e4.json").write_text(json.dumps(out, indent=1))
        print("diff frames", len(diffs), "median", out["median_mean"], "changed", len(out["changed_frames"]))
    extract()


if __name__ == "__main__":
    main()
