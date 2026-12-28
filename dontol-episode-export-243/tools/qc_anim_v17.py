#!/usr/bin/env python3
"""QC animatic v17 Dontol (run 10, layered character + SFX v17): download, ffprobe, diff vs animatic v6,
ekstrak frame bukti (POV HP, potong balik reaksi, motor, jalan, A027, A161, S052).
Tidak mengisi verdict; hanya mengumpulkan bukti.
Usage: /tmp/venv/bin/python tools/qc_anim_v16.py [--download]
"""
import argparse, hashlib, json, pathlib, subprocess, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
QC = ROOT / "episode/qc/qc-anim-v17"
OLD = ROOT.parent / "work/anim/v6-animatic.mp4"
NEW = QC / "animatic-full.mp4"
EVID = QC / "evidence"
RELEASE_URL = "https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-rcfix2d-run10/dontol2-animatic.mp4"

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
    with urllib.request.urlopen(RELEASE_URL, timeout=180) as r, open(tmp, "wb") as f:
        while True:
            b = r.read(1 << 20)
            if not b: break
            f.write(b)
    tmp.rename(NEW)
    print("ok", NEW.stat().st_size)

def frame_diff(w=320, h=180):
    def stream(p):
        return subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"scale={w}:{h},format=gray",
                                 "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    import numpy as np
    a = stream(NEW); b = stream(OLD)
    n = w * h
    diffs = []
    while True:
        ba = a.stdout.read(n); bb = b.stdout.read(n)
        if len(ba) < n or len(bb) < n: break
        x = np.frombuffer(ba, dtype=np.uint8).astype(np.int16)
        y = np.frombuffer(bb, dtype=np.uint8).astype(np.int16)
        d = np.abs(x - y)
        diffs.append([round(float(d.mean()), 3), int(d.max())])
    a.wait(); b.wait()
    return diffs

def extract(frames):
    EVID.mkdir(parents=True, exist_ok=True)
    for name, fr in frames.items():
        out = EVID / f"{name}.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{fr/30:.6f}", "-i", str(NEW),
                        "-frames:v", "1", "-q:v", "2", str(out)], check=True)
    print("frames", len(frames))

EVIDENCE = {
    "V028phone-10140": 10140, "V028phone-10240": 10240,
    "V029pov-10330": 10330, "V029pov-10380": 10380, "V029pov-10460": 10460,
    "V029pov-10540": 10540, "V029pov-10620": 10620, "V029pov-10668": 10668,
    "V030reaction-10675": 10675, "V030reaction-10720": 10720, "V030walk-10820": 10820,
    "A027-1938": 1938, "A027-1962": 1962, "A027-1986": 1986,
    "A161-11658": 11658, "A161-11710": 11710, "A161-11739": 11739,
    "motor-5020": 5020, "motor-5060": 5060, "motor-5100": 5100,
    "walkBuLastri-13250": 13250, "walkBuLastri-13320": 13320,
    "walkRaka-16200": 16200, "walkRaka-16260": 16260,
    "walkDontol-10830": 10830, "walkRakaClose-18800": 18800, "walkDontolClose-19500": 19500,
    "A140Dontol-11670": 11670, "A161Dimas-11680": 11680, "A235Dontol-17180": 17180, "A250Dontol-19600": 19600, "S052-18450": 18450, "S052-18750": 18750, "S052-19000": 19000, "S052-19500b": 19500,
    "S052-20000": 20000, "S033-11880": 11880, "S046-16075": 16075,
}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", action="store_true")
    a = ap.parse_args()
    if a.download: download()
    if not NEW.is_file():
        print("animatic belum ada; jalankan dengan --download setelah release siap"); sys.exit(2)
    QC.mkdir(parents=True, exist_ok=True)
    meta = probe(NEW); meta["sha256"] = sha256(NEW)
    (QC / "ffprobe-v16.json").write_text(json.dumps(meta, indent=1) + "\n")
    print(json.dumps(meta, indent=1))
    if OLD.is_file():
        diffs = frame_diff()
        json.dump({"fps": 30, "frames": len(diffs), "note": "mean/max abs diff grayscale 320x180 vs animatic v6 (run 6)", "per_frame": diffs},
                  open(QC / "diff-v6-v16.json", "w"))
        ss = json.load(open(ROOT / "episode/animation/scene-sequence.json"))["scenes"]
        rows = []
        for s in ss:
            seg = diffs[s["start_frame"]:s["end_frame"] + 1]
            if not seg: continue
            mx = max(d[0] for d in seg); big = sum(1 for d in seg if d[0] > 4.0)
            rows.append({"scene": s["id"], "visual": s["visual_ids"], "frames": [s["start_frame"], s["end_frame"]],
                         "mean_diff_max": round(mx, 2), "frames_diff_gt4": big})
        json.dump(rows, open(QC / "scene-diff-v6-v16.json", "w"), indent=1)
        print("frames compared", len(diffs), "top scenes:")
        for r in sorted(rows, key=lambda r: -r["mean_diff_max"])[:15]:
            print(r)
    extract(EVIDENCE)

if __name__ == "__main__":
    main()
