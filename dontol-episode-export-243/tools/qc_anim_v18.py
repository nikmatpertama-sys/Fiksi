#!/usr/bin/env python3
"""QC animatic v18 Dontol (run 12, visual defect repair): download release asset,
ffprobe, diff vs run10 (v17) and v6, extract before/contact/after/end evidence for
all 38 residual-risk actions, the priority prop actions, turn/walk/motor/transition frames.
Does not write a verdict; collects evidence only.
Usage: python3 tools/qc_anim_v18.py [--download]
"""
import argparse, hashlib, json, pathlib, subprocess, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
QC = ROOT / "episode/qc/qc-anim-v18"
V17 = ROOT / "episode/qc/qc-anim-v17/animatic-full.mp4"
V6 = ROOT.parent / "work/anim/v6-animatic.mp4"
NEW = QC / "animatic-full.mp4"
EVID = QC / "evidence"
RELEASE_URL = "https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-v18-run14/dontol2-animatic.mp4"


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


def extract(frames):
    EVID.mkdir(parents=True, exist_ok=True)
    for name, fr in frames.items():
        out = EVID / f"{name}.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{int(fr) / 30:.6f}", "-i", str(NEW),
                        "-frames:v", "1", "-q:v", "2", str(out)], check=True)
    print("frames", len(frames))


def build_frames():
    ev = json.loads((ROOT / "episode/animation/action-events.json").read_text())
    acts = {a["id"]: a for a in ev["actions"]}
    risk = json.loads((ROOT / "episode/qc/collision-grip-audit-v17.json").read_text())["residual_risk_details"]
    fr = {}
    for r in risk:
        a = acts[r["id"]]
        s, c, e = a["start_frame"], a["contact_frame"], a["end_frame"]
        before = max(s, c - 6) if c is not None else max(s, s + 1)
        after = min(e, (c + 6) if c is not None else s + 12)
        fr[f"{r['id']}-before-{before}"] = before
        if c is not None: fr[f"{r['id']}-contact-{c}"] = c
        fr[f"{r['id']}-after-{after}"] = after
        fr[f"{r['id']}-end-{e}"] = e
    extra = {
        # priority prop actions, more frames around contact
        "A161-11688": 11688, "A161-11698": 11698, "A161-11704": 11704, "A161-11720": 11720, "A161-11735": 11735,
        "A162-11770": 11770, "A162-11779": 11779, "A162-11795": 11795,
        "A163-11860": 11860, "A163-11879": 11879, "A163-11910": 11910, "A163-11939": 11939,
        "A118-9060": 9060, "A118-9082": 9082, "A118-9100": 9100,
        "A120-9085": 9085, "A120-9101": 9101,
        "A196-14508": 14508, "A196-14520": 14520, "A196-14532": 14532,
        "A214-16030": 16030, "A214-16051": 16051, "A214-16064": 16064, "A214-16080": 16080, "A214-16091": 16091,
        "A169-12760": 12760, "A169-12790": 12790, "A169-12820": 12820, "A169-12844": 12844,
        # turns (profile swap)
        "A045-3340": 3340, "A045-3375": 3375, "A045-3405": 3405,
        "A096-7585": 7585, "A096-7595": 7595, "A096-7608": 7608,
        "A193-14265": 14265, "A193-14279": 14279, "A193-14295": 14295,
        "A200-14620": 14620, "A200-14644": 14644, "A200-14670": 14670,
        # walk/motor
        "motor-5020": 5020, "motor-5050": 5050, "motor-5080": 5080, "motor-5100": 5100,
        "motor-5360": 5360, "walkDontol-10830": 10830, "walkDontol-10860": 10860,
        "walkBuLastri-13250": 13250, "walkBuLastri-13320": 13320,
        "walkRaka-16200": 16200, "walkRaka-16260": 16260, "walkRaka-18800": 18800,
        "walkDontolClose-19500": 19500, "walkDontolClose-19700": 19700,
        # camera static samples
        "static-150": 150, "static-1200": 1200, "static-2000": 2000, "static-6000": 6000,
        "static-10000": 10000, "static-14000": 14000, "static-17000": 17000,
        # POV phone must stay intact
        "V029pov-10330": 10330, "V029pov-10460": 10460, "V029pov-10540": 10540, "V029pov-10620": 10620,
    }
    fr.update(extra)
    # transitions: 4 frames around every still cut
    for c in json.loads((ROOT / "episode/qc/v18-audit.json").read_text())["transitions"]:
        if not c["dip_v18"]: continue
        t = c["frame"]
        for off in (-5, 0, 4, 10):
            fr[f"cut-{t}-{off:+d}"] = max(0, t + off)
    return fr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", action="store_true")
    a = ap.parse_args()
    if a.download: download()
    if not NEW.is_file():
        print("animatic belum ada; jalankan dengan --download setelah release siap"); sys.exit(2)
    QC.mkdir(parents=True, exist_ok=True)
    meta = probe(NEW); meta["sha256"] = sha256(NEW)
    (QC / "ffprobe-v18.json").write_text(json.dumps(meta, indent=1) + "\n")
    print(json.dumps(meta, indent=1))
    for tag, old in (("v17", V17), ("v6", V6)):
        if not old.is_file(): continue
        diffs = frame_diff(old)
        json.dump({"fps": 30, "frames": len(diffs), "note": f"mean/max abs diff grayscale 320x180 v18 vs {tag}; third = pct pixels >8",
                   "per_frame": diffs}, open(QC / f"diff-{tag}-vs-v18.json", "w"))
        ss = json.load(open(ROOT / "episode/animation/scene-sequence.json"))["scenes"]
        rows = []
        for s in ss:
            seg = diffs[s["start_frame"]:s["end_frame"] + 1]
            if not seg: continue
            rows.append({"scene": s["id"], "frames": [s["start_frame"], s["end_frame"]],
                         "mean_diff_max": round(max(d[0] for d in seg), 2),
                         "pct_gt8_max": round(max(d[2] for d in seg), 2),
                         "frames_diff_gt4": sum(1 for d in seg if d[0] > 4.0)})
        json.dump(rows, open(QC / f"scene-diff-{tag}-vs-v18.json", "w"), indent=1)
        print(tag, "frames compared", len(diffs), "top:",
              [(r["scene"], r["mean_diff_max"], r["pct_gt8_max"]) for r in sorted(rows, key=lambda r: -r["mean_diff_max"])[:8]])
    extract(build_frames())


if __name__ == "__main__":
    main()
