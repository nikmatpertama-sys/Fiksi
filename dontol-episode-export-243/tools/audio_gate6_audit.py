#!/usr/bin/env python3
"""Audit objektif SFX + ambience kandidat Dontol2 (Gate 6 belum PASS tanpa uji dengar).
Input: decoded ogg (dari episodes/dontol2/assets/*.b64 via decode-assets.sh) di
/tmp/dec/sfx.ogg, /tmp/dec/ambience.ogg (atau argumen --sfx/--amb).
Output JSON: episode/qc/audio-gate6-audit.json
Metode: RMS 10 ms; event SFX = gumpalan aktif (> max-28 dB, jeda >=0,25 dtk);
cocokkan awal event ke contact_frame/30 dan start_frame/30 action-events.json;
level ambience per scene vs batas VO-12 dB. Tidak ada klaim uji dengar.
"""
import argparse, json, pathlib, subprocess, tempfile, wave
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent

def to_wav(src, dst, sr):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-ac", "1", "-ar", str(sr), "-c:a", "pcm_s16le", str(dst)], check=True)

def load(p):
    w = wave.open(str(p), "rb"); sr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    return sr, x

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sfx", default="/tmp/dec/sfx.ogg")
    ap.add_argument("--amb", default="/tmp/dec/ambience.ogg")
    ap.add_argument("--out", default=str(ROOT / "episode/qc/audio-gate6-audit.json"))
    a = ap.parse_args()
    tmp = pathlib.Path(tempfile.mkdtemp())
    acts = json.load(open(ROOT / "remotion-project/src/videos/dontol2/animation/action-events.json"))["actions"]
    scenes = json.load(open(ROOT / "remotion-project/src/videos/dontol2/animation/scene-sequence.json"))["scenes"]
    # ---- SFX ----
    to_wav(a.sfx, tmp / "sfx.wav", 48000)
    sr, x = load(tmp / "sfx.wav")
    hop = int(sr * 0.01); n = len(x) // hop
    rms = np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    db = 20 * np.log10(rms + 1e-9)
    thr = max(float(db.max()) - 28.0, -52.0)
    act = db > thr
    ev = []; i = 0
    while i < len(act):
        if act[i]:
            j = i
            while j < len(act) and (act[j] or (j + 25 < len(act) and act[j:j + 25].any())):
                j += 1
            ev.append((round(i * 0.01, 2), round(j * 0.01, 2), round(float(db[i:j].max()), 2)))
            i = j
        else:
            i += 1
    times = np.array([e[0] for e in ev])
    contacts = np.array([a["contact_frame"] / 30.0 for a in acts])
    starts = np.array([a["start_frame"] / 30.0 for a in acts])
    dd = np.array([float(np.min(np.abs(times - t0))) for t0 in contacts])
    matched_actions = int(np.sum(dd <= 0.20))
    near_events = int(sum(1 for t0 in times if min(float(np.min(np.abs(contacts - t0))), float(np.min(np.abs(starts - t0)))) <= 0.25))
    # ---- Ambience ----
    to_wav(a.amb, tmp / "amb.wav", 16000)
    sr2, a2 = load(tmp / "amb.wav")
    h2 = int(sr2 * 0.1); n2 = len(a2) // h2
    r2 = np.sqrt(np.mean(a2[:n2 * h2].reshape(n2, h2) ** 2, axis=1) + 1e-12)
    d2 = 20 * np.log10(r2 + 1e-9)
    lev = []
    for s in scenes:
        i0 = int(s["start_frame"] / 30.0 * 10); i1 = max(i0 + 1, int(s["end_frame"] / 30.0 * 10))
        lev.append({"scene": s["id"], "db": round(float(np.mean(d2[i0:i1])), 1)})
    out = {
        "gate6_status": "UNVERIFIED",
        "reason": "tidak ada sarana uji dengar manusia dan belum ada verifier terpisah; audit ini hanya objektif (level + posisi)",
        "sfx": {
            "duration_s": round(len(x) / sr, 2),
            "sample_peak_db": round(float(db.max()), 1),
            "p99_frame_db": round(float(np.percentile(db, 99)), 1),
            "events_detected": len(ev),
            "event_duration_s_median": round(float(np.median([e[1] - e[0] for e in ev])), 2),
            "event_duration_s_max": round(float(np.max([e[1] - e[0] for e in ev])), 2),
            "actions_total": len(acts),
            "actions_with_sfx_within_0_20s_of_contact": matched_actions,
            "actions_matched_pct": round(100.0 * matched_actions / len(acts), 1),
            "contact_distance_median_s": round(float(np.median(dd)), 3),
            "sfx_events_within_0_25s_of_action_boundary": near_events,
            "sfx_events_near_pct": round(100.0 * near_events / max(1, len(ev)), 1),
            "finding": "SFX kandidat hanya sebagian kecil yang jatuh dekat batas aksi; sinkronisasi per aksi BELUM terbukti -> Gate 6 bukan PASS",
        },
        "ambience": {
            "duration_s": round(len(a2) / sr2, 2),
            "scene_level_db_min": min(v["db"] for v in lev),
            "scene_level_db_max": max(v["db"] for v in lev),
            "scenes": len(lev),
            "limit_note": "VO -21.3 LUFS; ambience -35.2 LUFS (<= VO-12 = -33.3) menurut ebur128 ffmpeg",
        },
        "music": "tidak ada (sesuai larangan)",
    }
    json.dump(out, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
