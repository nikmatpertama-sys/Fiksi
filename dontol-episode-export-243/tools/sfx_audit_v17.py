#!/usr/bin/env python3
"""Signal-level verification of SFX v17 against action-events.json.
Decodes the real sfx.ogg (ffmpeg), computes 5 ms RMS envelope, and for every
scheduled event checks that an energy onset exists within +-1 frame of the
action contact_frame (and reports measured lag). Also checks duplicates and
event level against VO level. No listening test is claimed."""
import json, subprocess, tempfile, wave
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
SFX = Path("/tmp/dec/sfx.ogg")
VO = Path("/tmp/dec/vo.mp3")
EV = json.loads((ROOT / "episode/qc/sfx-sync-audit-v17.json").read_text())
ACTS = {a["id"]: a for a in json.loads((ROOT / "episode/animation/action-events.json").read_text())["actions"]}
SR = 48000
def decode(p, wav):
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), str(wav)], check=True)
    with wave.open(str(wav), "rb") as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float64) / 32768
    return x
with tempfile.TemporaryDirectory() as td:
    x = decode(SFX, Path(td) / "s.wav")
    v = decode(VO, Path(td) / "v.wav")
hop = int(0.005 * SR)
def env(a):
    n = len(a) // hop
    return np.sqrt(np.mean(a[: n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
es, ev = env(x), env(v)
def onset_near(frame, radii=6):
    i = int(round(frame / 30 / 0.005))
    lo, hi = max(1, i - radii), min(len(es) - 1, i + radii)
    if hi <= lo: return None, 0.0
    seg = es[lo:hi + 1]
    base = np.median(es[max(0, i - 40): max(1, i - 12)])
    pk = float(seg.max()); j = int(seg.argmax()) + lo
    rise = pk / (base + 1e-9)
    return (j * 0.005 - frame / 30), rise
res = []; fail = []
for r in EV["actions"]:
    if not r["events_frame"]: continue
    # primary event = one at contact_frame
    lag, rise = onset_near(r["contact_frame"])
    ok = bool(lag is not None and abs(lag) <= 1 / 30 + 0.0025 and rise >= 2.0)
    rec = {"id": r["id"], "contact_frame": r["contact_frame"], "category": r["category"], "measured_onset_lag_ms": None if lag is None else round(lag * 1000, 1), "rise_over_bed": round(rise, 2), "pass": ok}
    res.append(rec)
    if not ok: fail.append(rec["id"])
# duplicates: same category and same frame from different actions within 1 frame
seen = {}; dups = []
for r in EV["actions"]:
    for i, f in enumerate(r["events_frame"]):
        cat = r["category"]
        k = (cat, round(f))
        if k in seen and seen[k] != r["id"]: dups.append([seen[k], r["id"], cat, round(f)])
        seen[k] = r["id"]
# SFX vs VO level at contact frames (should stay well below VO)
idx = np.array([min(len(es) - 1, int(r["contact_frame"] / 30 / 0.005)) for r in EV["actions"] if r["events_frame"]])
rms_sfx = float(np.mean(es[idx])); rms_vo = float(np.mean(ev[np.minimum(idx, len(ev) - 1)]))
out = {"schema": "sfx-signal-audit-v17", "method": "ffmpeg decode + 5 ms RMS envelope onset detection around contact_frame; no listening test",
       "sounding_actions_checked": len(res), "pass": sum(1 for r in res if r["pass"]), "fail": len(fail), "failed_ids": fail,
       "lag_ms_median": round(float(np.median([abs(r["measured_onset_lag_ms"]) for r in res if r["measured_onset_lag_ms"] is not None])), 1),
       "lag_ms_max": round(float(np.max([abs(r["measured_onset_lag_ms"]) for r in res if r["measured_onset_lag_ms"] is not None])), 1),
       "duplicates_same_category_same_frame": len(dups), "duplicate_examples": dups[:10],
       "rms_sfx_at_contact_dBFS": round(20 * np.log10(rms_sfx), 1), "rms_vo_at_contact_dBFS": round(20 * np.log10(rms_vo), 1),
       "silent_actions": EV["silent_actions"], "listening_test": "NOT DONE", "per_action": res}
(ROOT / "episode/qc/sfx-signal-audit-v17.json").write_text(json.dumps(out, indent=1))
print(json.dumps({k: out[k] for k in out if k != "per_action"}, indent=1))
