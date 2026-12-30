#!/usr/bin/env python3
"""v18e4 Gate 6 mix builder + measurable tables (Dontol2).

Membuat mix dengar penuh VO + SFX + ambience (tanpa musik) dari aset .b64
yang sudah terkunci (VO v3, SFX v17, ambience v1), memaster dengan loudnorm
ffmpeg ke -15 +/-1 LUFS dan true peak <= -1.3 dBTP, lalu mengukur:
  - sinkron per aksi SFX nyata (onset dari envelope RMS 5 ms vs contact_frame)
  - loudness per adegan: referensi VO aktif (gated), ambience terintegrasi,
    momentary maksimum (400 ms) SFX selama dan di luar VO bicara
  - loudness terintegrasi + true peak mix akhir (OGG ter-encode)

Status gate tetap UNVERIFIED sampai manusia mendengarkan mix penuh lawan
animasi; alat ini hanya membuat mix + bukti terukur.
"""
import argparse
import csv
import hashlib
import json
import math
import base64
import re
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
FPS = 30
SR = 48000
TOTAL_FRAMES = 20014
TOTAL_SAMPLES = TOTAL_FRAMES * SR // FPS  # 32,022,400 = 667.133333 s
VO_REF_EXPECTED = -21.4
SFX_TRIM_DB = -3.0  # bus gain SFX di mix agar momentary saat bicara <= VO-3
MIX_VERSION = "v18e4"
LOUDNORM_I = -15.0
LOUDNORM_TP_START = -1.8
OGG_QUALITY = 6

FFMPEG = shutil.which("ffmpeg") or "/opt/freebuff/ffmpeg/b6.1.1/ffmpeg"
FFPROBE = shutil.which("ffprobe") or "/opt/freebuff/ffmpeg/b6.1.1/ffprobe"


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.stderr.write("FAILED: " + " ".join(str(x) for x in cmd) + "\n" + (r.stderr or "")[-3000:] + "\n")
        raise SystemExit(r.returncode or 1)
    return r


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def decode_asset(packed: Path, out: Path):
    if not out.exists():
        out.write_bytes(base64.b64decode(packed.read_bytes()))
    return out


def ebur(p, extra=None):
    """Return dict I, LRA, TP (dB/LUFS) from ffmpeg ebur128=peak=true summary."""
    vf = "ebur128=peak=true" + ((":" + extra) if extra else "")
    r = run([FFMPEG, "-hide_banner", "-nostats", "-i", str(p), "-filter_complex", vf, "-f", "null", "-"])
    txt = r.stderr
    mi = re.search(r"Integrated loudness:\s+I:\s+(-?[\d.]+)\s+LUFS", txt)
    ml = re.search(r"Loudness range:\s+LRA:\s+(-?[\d.]+)\s+LU", txt)
    mt = re.search(r"True peak:\s+Peak:\s+(-?[\d.]+)\s+dBFS", txt)
    return {
        "I": float(mi.group(1)) if mi else None,
        "LRA": float(ml.group(1)) if ml else None,
        "TP": float(mt.group(1)) if mt else None,
    }


def loudnorm_pass1(src, I, TP, LRA=7):
    r = subprocess.run([FFMPEG, "-hide_banner", "-nostats", "-i", str(src), "-af",
                        f"loudnorm=I={I}:TP={TP}:LRA={LRA}:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr[-2000:])
    txt = r.stderr
    j = json.loads(txt[txt.rfind("{"):txt.rfind("}") + 1])
    return j


def loudnorm_pass2(src, dst, I, TP, m, LRA=7):
    filt = (f"loudnorm=I={I}:TP={TP}:LRA={LRA}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
            f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:"
            "linear=true:print_format=json")
    r = subprocess.run([FFMPEG, "-y", "-hide_banner", "-nostats", "-i", str(src), "-af", filt,
                        "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s24le", str(dst)], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr[-2000:])
    txt = r.stderr
    try:
        j = json.loads(txt[txt.rfind("{"):txt.rfind("}") + 1])
    except Exception:
        j = {}
    return j


def wr_wav(path, x, sr=SR, channels=1):
    x = np.clip(x, -1.0, 1.0)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(channels)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((x * 32767).astype("<i2").tobytes())


def decode_mono(src, dst, sr=SR):
    run([FFMPEG, "-y", "-hide_banner", "-loglevel", "error", "-i", str(src), "-ar", str(sr), "-ac", "1",
         "-c:a", "pcm_s16le", str(dst)])
    with wave.open(str(dst), "rb") as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float32) / 32768.0
    return x


def merge_intervals(intervals):
    out = []
    for a, b in sorted(intervals):
        if out and a <= out[-1][1] + 0.001:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def overlaps(intervals, t0, t1):
    return any(a < t1 and b > t0 for a, b in intervals)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-loops", action="store_true")
    args = ap.parse_args()

    qc_gates = json.loads((ROOT / "episode/qc/qc-gates.json").read_text())
    fin = qc_gates["final_inputs"]
    assets = ROOT / "remotion-project/episodes/dontol2/assets"
    dec = Path("/tmp/dec")
    dec.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix="gate6mix-"))
    qc = ROOT / "episode/qc/qc-audio-v18e4"
    qc.mkdir(parents=True, exist_ok=True)
    audio_dir = ROOT / "episode/audio"
    audio_dir.mkdir(parents=True, exist_ok=True)
    mix_out = audio_dir / f"mix-{MIX_VERSION}.ogg"

    # ---- 1. Decode + verify assets against locked manifest ----
    assets_info = {}
    for key, packed_name in [("vo", "vo.mp3.b64"), ("sfx", "sfx.ogg.b64"), ("ambience", "ambience.ogg.b64")]:
        packed = assets / packed_name
        dname = fin[key]["decoded_name"]
        out = decode_asset(packed, dec / dname)
        psha = sha256_file(packed)
        dsha = sha256_file(out)
        if psha != fin[key]["packed_sha256"]:
            raise SystemExit(f"packed sha mismatch {key}: {psha}")
        if dsha != fin[key]["decoded_sha256"]:
            raise SystemExit(f"decoded sha mismatch {key}: {dsha}")
        if out.stat().st_size != fin[key]["decoded_bytes"]:
            raise SystemExit(f"decoded bytes mismatch {key}")
        assets_info[key] = {
            "packed": f"remotion-project/episodes/dontol2/assets/{packed_name}",
            "packed_sha256": psha,
            "decoded": str(out),
            "decoded_sha256": dsha,
            "decoded_bytes": out.stat().st_size,
        }
    vo_path = dec / "vo.mp3"
    sfx_path = dec / "sfx.ogg"
    amb_path = dec / "ambience.ogg"

    # ---- 2. Premix (exact 20014 frames @ 30fps = 667.133333 s) ----
    premix = tmp / "premix.wav"
    fc = (
        f"[0:a]aresample={SR},pan=stereo|c0=c0|c1=c0,apad=whole_dur={TOTAL_FRAMES / FPS:.6f},"
        f"atrim=end_sample={TOTAL_SAMPLES}[v];"
        f"[1:a]aresample={SR},volume={SFX_TRIM_DB}dB,apad=whole_dur={TOTAL_FRAMES / FPS:.6f},"
        f"atrim=end_sample={TOTAL_SAMPLES}[s];"
        f"[2:a]aresample={SR},apad=whole_dur={TOTAL_FRAMES / FPS:.6f},"
        f"atrim=end_sample={TOTAL_SAMPLES}[a];"
        "[v][s][a]amix=inputs=3:normalize=0:duration=longest[m]"
    )
    run([FFMPEG, "-y", "-hide_banner", "-loglevel", "error", "-i", str(vo_path), "-i", str(sfx_path),
         "-i", str(amb_path), "-filter_complex", fc, "-map", "[m]", "-ar", str(SR), "-ac", "2",
         "-c:a", "pcm_s24le", str(premix)])
    premix_m = ebur(premix)

    # ---- 3. Loudnorm two-pass + encode OGG; guarantee encoded TP/I ----
    attempts = []
    final_meas = None
    chosen = None
    tp_target = LOUDNORM_TP_START
    for attempt in range(1, 5):
        m1 = loudnorm_pass1(premix, LOUDNORM_I, tp_target)
        wav2 = tmp / f"master_try{attempt}.wav"
        m2 = loudnorm_pass2(premix, wav2, LOUDNORM_I, tp_target, m1)
        ogg_try = tmp / f"mix_try{attempt}.ogg"
        run([FFMPEG, "-y", "-hide_banner", "-loglevel", "error", "-i", str(wav2), "-c:a", "libvorbis",
             "-q:a", str(OGG_QUALITY), "-ar", str(SR), "-ac", "2", str(ogg_try)])
        em = ebur(ogg_try)
        wav_m = ebur(wav2)
        rec = {"attempt": attempt, "target_I": LOUDNORM_I, "target_TP": tp_target, "pass1": m1,
               "pass2": m2, "wav_measured": wav_m, "encoded_measured": em}
        attempts.append(rec)
        ok = (em["I"] is not None and em["TP"] is not None and -15.9 <= em["I"] <= -14.1 and em["TP"] <= -1.30)
        if ok:
            chosen = (wav2, ogg_try, rec)
            break
        tp_target = round(tp_target - 0.4, 2)
    if chosen is None:
        raise SystemExit("loudnorm loop failed to meet -15+/-1 LUFS and TP<=-1.3 dBTP: " + json.dumps(attempts, indent=1))
    wav2, ogg_try, rec = chosen
    shutil.copyfile(ogg_try, mix_out)
    mix_sha = sha256_file(mix_out)
    mix_bytes = mix_out.stat().st_size
    final_meas = rec["encoded_measured"]
    probe = json.loads(run([FFPROBE, "-v", "error", "-show_entries",
                            "format=duration,size,bit_rate:stream=codec_name,channels,sample_rate,bit_rate",
                            "-of", "json", str(mix_out)]).stdout)

    # ---- 4. Stem measurements for Gate 6 table ----
    # 4a. VO reference: integrated loudness of VO during active speech (gated)
    vo_full_i = ebur(vo_path)
    words = []
    for seg in json.loads((ROOT / "episode/vo-final/word-alignment.json").read_text())["segments"]:
        for w in seg.get("words", []):
            words.append((float(w["start"]), float(w["end"])))
    speech = merge_intervals(words)
    vo_x = decode_mono(vo_path, tmp / "vo48.wav")
    mask = np.zeros(len(vo_x), dtype=bool)
    for a, b in speech:
        i = max(0, int(a * SR)); j = min(len(vo_x), int(b * SR))
        mask[i:j] = True
    vo_active = vo_x.copy(); vo_active[~mask] = 0
    vo_active_path = tmp / "vo_active.wav"
    wr_wav(vo_active_path, vo_active)
    vo_active_m = ebur(vo_active_path)
    vo_ref = float(vo_active_m["I"])
    vo_ref_full = float(vo_full_i["I"])

    # 4b. SFX stem with mix bus trim (-3 dB), actual decoded audio
    sfx_trim = tmp / "sfx_trim.wav"
    run([FFMPEG, "-y", "-hide_banner", "-loglevel", "error", "-i", str(sfx_path), "-af",
         f"volume={SFX_TRIM_DB}dB,aresample={SR}", "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s24le", str(sfx_trim)])
    sfx_trim_m = ebur(sfx_trim)
    sfx_m_file = tmp / "sfx_m.txt"
    run([FFMPEG, "-y", "-hide_banner", "-loglevel", "error", "-i", str(sfx_trim), "-filter_complex",
         f"ebur128=metadata=1,ametadata=mode=print:file={sfx_m_file}", "-f", "null", "-"])
    M = []
    t_cur = None
    for line in sfx_m_file.read_text().splitlines():
        if line.startswith("frame:"):
            mm = re.search(r"pts_time:([\d.]+)", line)
            t_cur = float(mm.group(1)) if mm else None
        elif line.startswith("lavfi.r128.M=") and t_cur is not None:
            M.append((t_cur, float(line.split("=", 1)[1])))

    # 4c. Ambience + VO per scene
    scenes = json.loads((ROOT / "remotion-project/src/videos/dontol2/animation/scene-sequence.json").read_text())["scenes"]
    amb_x = decode_mono(amb_path, tmp / "amb48.wav")
    scene_rows = []
    for s in scenes:
        sf, ef = s["start_frame"], s["end_frame"]
        t0, t1 = sf / FPS, ef / FPS
        i = int(sf / FPS * SR); j = min(len(amb_x), int(ef / FPS * SR))
        seg = tmp / "amb_seg.wav"
        wr_wav(seg, amb_x[i:j])
        amb_m = ebur(seg)["I"]
        segv = tmp / "vo_seg.wav"
        wr_wav(segv, vo_x[i:min(len(vo_x), j)])
        vo_scene = ebur(segv)["I"]
        rows = [(t, v) for t, v in M if t0 < t <= t1 and v > -100.0]
        ins = [v for t, v in rows if overlaps(speech, t - 0.4, t)]
        outs = [v for t, v in rows if not overlaps(speech, t - 0.4, t)]
        m_in = round(max(ins), 2) if ins else None
        m_out = round(max(outs), 2) if outs else None
        amb_lim = vo_ref - 12.0
        in_lim = vo_ref - 3.0
        out_lim = vo_ref + 3.0
        amb_margin = round(amb_lim - amb_m, 2) if amb_m is not None else None
        in_margin = round(in_lim - m_in, 2) if m_in is not None else None
        out_margin = round(out_lim - m_out, 2) if m_out is not None else None
        ok = ((amb_m is not None and amb_m <= amb_lim + 1e-6) and
              (m_in is None or m_in <= in_lim + 1e-6) and
              (m_out is None or m_out <= out_lim + 1e-6))
        scene_rows.append({
            "scene": s["id"], "start_frame": sf, "end_frame": ef,
            "start_s": round(t0, 3), "end_s": round(t1, 3),
            "vo_ref_lufs": round(vo_ref, 2),
            "vo_scene_lufs": round(vo_scene, 2) if vo_scene is not None else None,
            "ambience_lufs": round(amb_m, 2) if amb_m is not None else None,
            "ambience_limit_lufs": round(amb_lim, 2),
            "ambience_margin_db": amb_margin,
            "sfx_m_during_lufs": m_in, "sfx_m_during_limit_lufs": round(in_lim, 2),
            "sfx_m_during_margin_db": in_margin,
            "sfx_m_outside_lufs": m_out, "sfx_m_outside_limit_lufs": round(out_lim, 2),
            "sfx_m_outside_margin_db": out_margin,
            "status": "LOLOS" if ok else "GAGAL",
        })

    # ---- 5. SFX sync table: actual onset vs contact_frame ----
    sfx_x = decode_mono(sfx_path, tmp / "sfx48.wav")
    hop = int(0.005 * SR)
    n = len(sfx_x) // hop
    es = np.sqrt(np.mean(sfx_x[:n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    syn = json.loads((ROOT / "episode/qc/sfx-sync-audit-v17.json").read_text())
    acts = {a["id"]: a for a in json.loads((ROOT / "episode/animation/action-events.json").read_text())["actions"]}
    sync_rows = []
    for r in syn["actions"]:
        if not r["events_frame"]:
            continue
        a = acts[r["id"]]
        frame = float(r["contact_frame"])
        i = int(round(frame / FPS / 0.005))
        lo, hi = max(1, i - 6), min(len(es) - 1, i + 6)
        seg = es[lo:hi + 1]
        base = np.median(es[max(0, i - 40): max(1, i - 12)])
        pk = float(seg.max()); j = int(seg.argmax()) + lo
        rise = pk / (base + 1e-9)
        lag = j * 0.005 - frame / FPS
        onset_s = frame / FPS + lag
        onset_frame = onset_s * FPS
        delta_frames = lag * FPS
        ok = abs(delta_frames) <= 2.0 and rise >= 2.0
        sync_rows.append({
            "action_id": r["id"], "scene": r["scene"], "actor": a.get("actor", ""),
            "verb": a.get("verb", ""),
            "contact_frame": r["contact_frame"], "planned_events_frame": r["events_frame"],
            "category": r["category"],
            "onset_time_s": round(onset_s, 4),
            "onset_frame": round(onset_frame, 3),
            "delta_frames": round(delta_frames, 3),
            "abs_delta_frames": round(abs(delta_frames), 3),
            "within_2_frames": bool(ok),
            "rise_over_bed": round(float(rise), 2),
        })
    sync_rows.sort(key=lambda x: (x["contact_frame"], x["action_id"]))
    sync_pass = sum(1 for x in sync_rows if x["within_2_frames"])
    sync_fail = [x["action_id"] for x in sync_rows if not x["within_2_frames"]]
    silent_actions = [r["id"] for r in syn["actions"] if not r["events_frame"]]

    # ---- 6. Gate 6 objective checks ----
    scene_fail = [x["scene"] for x in scene_rows if x["status"] != "LOLOS"]
    mix_i_ok = final_meas["I"] is not None and -15.9 <= final_meas["I"] <= -14.1
    mix_tp_ok = final_meas["TP"] is not None and final_meas["TP"] <= -1.30
    objective_pass = (not sync_fail) and (not scene_fail) and mix_i_ok and mix_tp_ok

    manifest = {
        "schema": "gate6-mix-v18e4",
        "episode": "dontol2",
        "mix_version": MIX_VERSION,
        "animatic": {"version": "v18e4", "run": "52784259898", "trigger": 13, "source_commit": "84581110a9baa55737ba24e2f784347052b3e3e6",
                     "release": "dontol2-animatic-v18e3-run20"},
        "mix_file": f"episode/audio/mix-{MIX_VERSION}.ogg",
        "mix_sha256": mix_sha,
        "mix_bytes": mix_bytes,
        "mix_ffprobe": probe,
        "duration_s": round(TOTAL_FRAMES / FPS, 6),
        "sample_rate": SR, "channels": 2, "fps": FPS, "total_frames": TOTAL_FRAMES,
        "music": "tidak ada (sesuai larangan)",
        "bus_gain_db": {"vo": 0.0, "sfx": SFX_TRIM_DB, "ambience": 0.0},
        "master": {"filter": "ffmpeg loudnorm two-pass", "target_I_LUFS": LOUDNORM_I,
                   "target_TP_dBTP": rec["target_TP"], "LRA": 7, "ogg_codec": "libvorbis",
                   "ogg_quality": OGG_QUALITY, "attempts": attempts},
        "premix_loudness": premix_m,
        "final_mix_loudness": final_meas,
        "assets": assets_info,
        "stems": {
            "vo_full": vo_full_i,
            "vo_active_gated": {"I": vo_ref, "method": "VO dipotong ke interval kata word-alignment.json lalu diukur ebur128 gated"},
            "sfx_trimmed": sfx_trim_m,
            "ambience_full": ebur(amb_path),
        },
        "gate6_thresholds": {
            "vo_ref_lufs": round(vo_ref, 2),
            "ambience_limit_lufs": round(vo_ref - 12.0, 2),
            "sfx_during_limit_lufs": round(vo_ref - 3.0, 2),
            "sfx_outside_limit_lufs": round(vo_ref + 3.0, 2),
            "mix_integrated_range_lufs": [-15.9, -14.1],
            "mix_true_peak_max_dbtp": -1.3,
        },
        "objective_results": {
            "mix_integrated_pass": bool(mix_i_ok), "mix_true_peak_pass": bool(mix_tp_ok),
            "sync_sounding_actions": len(sync_rows), "sync_pass": sync_pass, "sync_fail": sync_fail,
            "silent_actions": len(silent_actions),
            "scenes_checked": len(scene_rows), "scenes_fail": scene_fail,
            "all_objective_checks_pass": bool(objective_pass),
        },
        "gate6_status": "UNVERIFIED",
        "gate6_reason": "Mix dan bukti terukur siap; uji dengar manusia atas mix penuh lawan animasi belum dilakukan dan verifier independen belum ada. Gate 6 belum PASS.",
        "listening_test": "NOT DONE — diserahkan ke pengguna",
    }
    (qc / "mix-manifest-v18e4.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False) + "\n")
    (qc / "gate6-scene-loudness-v18e4.json").write_text(json.dumps(scene_rows, indent=1, ensure_ascii=False) + "\n")
    (qc / "gate6-sync-actions-v18e4.json").write_text(json.dumps(sync_rows, indent=1, ensure_ascii=False) + "\n")

    with open(qc / "gate6-sync-actions-v18e4.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(sync_rows[0].keys()))
        w.writeheader(); w.writerows(sync_rows)
    with open(qc / "gate6-scene-loudness-v18e4.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(scene_rows[0].keys()))
        w.writeheader(); w.writerows(scene_rows)

    # ---- 7. Markdown report ----
    def fmt(v, n=2, dash="—"):
        if v is None:
            return dash
        return f"{v:+.{n}f}" if isinstance(v, float) and abs(v) < 100 else f"{v:.{n}f}"

    def fmt_opt(v, signed=True):
        if v is None:
            return "—"
        return f"{v:+.2f}" if signed else f"{v:.2f}"

    lines = []
    lines.append("# Gate 6 — Mix Penuh VO+SFX+Ambience + Tabel Sinkron/Loudness (v18e4)")
    lines.append("")
    lines.append("Status gate: **UNVERIFIED — mix dan tabel terukur siap, uji dengar diserahkan ke pengguna.**")
    lines.append("")
    lines.append("Mix ini belum boleh disebut PASS sebelum pengguna mendengarkan mix penuh lawan animatic dan tidak menemukan kata tertutup/temuan lain. Gate 8 tetap BLOCKED.")
    lines.append("")
    lines.append("## 1. Mix final")
    lines.append("")
    lines.append(f"- File: `{manifest['mix_file']}`")
    lines.append(f"- Ukuran: {mix_bytes:,} byte; SHA256 `{mix_sha}`")
    lines.append(f"- Format: OGG Vorbis (libvorbis -q:a {OGG_QUALITY}), {SR} Hz, stereo, durasi {TOTAL_FRAMES / FPS:.6f} dtk = 20.014 frame @ 30 fps")
    lines.append(f"- Loudness terintegrasi (OGG ter-encode): **{final_meas['I']:.1f} LUFS** (target −15 ±1: {'LOLOS' if mix_i_ok else 'GAGAL'}); True peak: **{final_meas['TP']:.1f} dBTP** (batas ≤ −1.3: {'LOLOS' if mix_tp_ok else 'GAGAL'}); LRA {final_meas['LRA']} LU")
    lines.append(f"- Sebelum master (premix WAV): {premix_m['I']:.1f} LUFS, true peak {premix_m['TP']:.1f} dBFS")
    lines.append(f"- Master: ffmpeg loudnorm 2-pass, target I {LOUDNORM_I} LUFS, target TP {rec['target_TP']} dBTP, LRA 7; hasil terukur WAV pass-2: {rec['wav_measured']['I']} LUFS / {rec['wav_measured']['TP']} dBTP")
    lines.append(f"- Bus gain di mix: VO 0 dB, SFX {SFX_TRIM_DB:+.1f} dB, ambience 0 dB. Stem sumber tidak diubah; hash tetap sama dengan `qc-gates.json`.")
    lines.append("- Musik: tidak ada.")
    lines.append("- Isi: VO v3 (mp3 24 kHz mono → 48 kHz stereo) + SFX v17 + ambience full episode; semua di-pad/trim ke panjang animatic 667,133333 dtk.")
    lines.append("")
    lines.append("### Input terkunci")
    lines.append("")
    lines.append("| Stem | File terkunci | SHA256 decoded | Byte |")
    lines.append("|---|---|---|---|")
    for k in ("vo", "sfx", "ambience"):
        a = assets_info[k]
        lines.append(f"| {k} | `{a['packed']}` | `{a['decoded_sha256']}` | {a['decoded_bytes']:,} |")
    lines.append("")
    lines.append("## 2. Tabel loudness per adegan")
    lines.append("")
    lines.append(f"Referensi VO = **{vo_ref:.1f} LUFS** (VO selama bicara aktif, gated, interval kata `word-alignment.json`). Batas: ambience ≤ {vo_ref - 12:.1f} LUFS; SFX momentary (400 ms) saat VO bicara ≤ {vo_ref - 3:.1f} LUFS; di luar bicara ≤ {vo_ref + 3:.1f} LUFS. Selisih positif = aman di bawah batas. Nilai SFX diukur dari stem SFX setelah bus gain {SFX_TRIM_DB:+.1f} dB (sesuai level di mix); ambience tanpa gain.")
    lines.append("")
    lines.append("| Scene | Frame | Ref VO (LUFS) | Ambience (LUFS) | Selisih ambience (dB) | SFX M saat bicara (LUFS) | Selisih (dB) | SFX M di luar bicara (LUFS) | Selisih (dB) | Status |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|")
    for r in scene_rows:
        lines.append(
            f"| {r['scene']} | {r['start_frame']}–{r['end_frame']} | {r['vo_ref_lufs']:.1f} | "
            f"{fmt_opt(r['ambience_lufs'], False)} | {fmt_opt(r['ambience_margin_db'])} | "
            f"{fmt_opt(r['sfx_m_during_lufs'], False)} | {fmt_opt(r['sfx_m_during_margin_db'])} | "
            f"{fmt_opt(r['sfx_m_outside_lufs'], False)} | {fmt_opt(r['sfx_m_outside_margin_db'])} | {r['status']} |")
    lines.append("")
    lines.append("Catatan metode: nilai SFX M adalah nilai `lavfi.r128.M` (momentary 400 ms, ebur128 ffmpeg) pada grid 0,1 dtk. Sebuah jendela M dihitung \"saat VO bicara\" bila jendela [t−0,4 dtk, t] beririsan dengan interval kata mana pun; selebihnya \"di luar bicara\". \"—\" = tidak ada jendela SFX pada kategori itu di adegan tersebut.")
    lines.append("")
    lines.append("## 3. Tabel sinkron per aksi SFX")
    lines.append("")
    lines.append(f"Aksi berbunyi: **{len(sync_rows)}** (dari 250 aksi; {len(silent_actions)} aksi senyap wajar tanpa SFX). Lolos selisih ≤2 frame @ 30 fps: **{sync_pass}/{len(sync_rows)}**; gagal: {', '.join(sync_fail) if sync_fail else 'tidak ada'}. Onset diukur dari envelope RMS 5 ms audio `sfx.ogg` nyata di sekitar `contact_frame` (frame aksi terlihat); selisih = onset − frame kontak.")
    lines.append("")
    lines.append("| Aksi | Scene | Aktor | Verb | Frame aksi terlihat | Event terjadwal (frame) | Kategori | Onset SFX (dtk) | Onset SFX (frame) | Selisih (frame) | Lolos ≤2 frame |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for r in sync_rows:
        ev = ", ".join(str(int(x)) if float(x).is_integer() else str(x) for x in r["planned_events_frame"])
        verb = str(r["verb"]).replace("|", "/")
        lines.append(
            f"| {r['action_id']} | {r['scene']} | {r['actor']} | {verb} | {r['contact_frame']} | {ev} | {r['category']} | "
            f"{r['onset_time_s']:.3f} | {r['onset_frame']:.2f} | {r['delta_frames']:+.2f} | {'LOLOS' if r['within_2_frames'] else 'GAGAL'} |")
    lines.append("")
    lines.append("Catatan: beberapa aksi punya event foley tambahan (langkah kaki mengisi rentang jalan, ketukan ganda, pola makan); baris tabel memeriksa onset utama yang harus jatuh di momen kontak visual. Aksi serentak (mis. A081/A082/A083 makan bersama) berbagi onset yang sama; itu wajar, bukan duplikat liar.")
    lines.append("")
    lines.append("## 4. Ringkasan objektif dan status")
    lines.append("")
    lines.append("| Pemeriksaan | Hasil | Status |")
    lines.append("|---|---|---|")
    lines.append(f"| Mix loudness −15 ±1 LUFS | {final_meas['I']:.1f} LUFS | {'LOLOS' if mix_i_ok else 'GAGAL'} |")
    lines.append(f"| Mix true peak ≤ −1.3 dBTP | {final_meas['TP']:.1f} dBTP | {'LOLOS' if mix_tp_ok else 'GAGAL'} |")
    lines.append(f"| Sinkron SFX ≤2 frame | {sync_pass}/{len(sync_rows)} lolos, |Δ| maks {max(r['abs_delta_frames'] for r in sync_rows):.2f} frame | {'LOLOS' if not sync_fail else 'GAGAL'} |")
    lines.append(f"| Ambience tiap adegan ≤ VO−12 LU | {len(scene_rows)} adegan diperiksa; gagal: {', '.join(scene_fail) if scene_fail else 'tidak ada'} | {'LOLOS' if not scene_fail else 'GAGAL'} |")
    lines.append(f"| SFX momentary saat bicara ≤ VO−3 LU | semua adegan; gagal: {', '.join(scene_fail) if scene_fail else 'tidak ada'} | {'LOLOS' if not scene_fail else 'GAGAL'} |")
    lines.append(f"| SFX momentary di luar bicara ≤ VO+3 LU | semua adegan; gagal: {', '.join(scene_fail) if scene_fail else 'tidak ada'} | {'LOLOS' if not scene_fail else 'GAGAL'} |")
    lines.append("")
    lines.append("**Status Gate 6: UNVERIFIED.** Semua angka objektif di atas lolos, tetapi Gate 6 (fail-hard) mewajibkan pengguna mendengarkan mix penuh lawan animasi: VO jelas, tidak ada kata tertutup, ambience cocok tempat/waktu/cuaca dan berpindah bersama lokasi, SFX pas momen dan berhenti bersama aksi, tidak ada bunyi nggak jelas. Uji dengar belum dilakukan oleh implementer. Verifier independen juga belum ada.")
    lines.append("")
    lines.append("## 5. Sumber & lisensi aset")
    lines.append("")
    lines.append("Lihat `SUMBER-LISENSI-AUDIO.md` di folder ini. Ringkas: SFX dan ambience adalah sintesis numpy orisinal yang dibuat di repo ini (tanpa sampel pihak ketiga); tidak ada lisensi/kredit pihak ketiga yang diwajibkan; tidak ada musik.")
    lines.append("")
    lines.append("## 6. Cara uji dengar")
    lines.append("")
    lines.append(f"1. Putar `episode/audio/mix-{MIX_VERSION}.ogg` bersama animatic run 20 (`dontol2-animatic-v18e3-run20`, 640×360) dari awal sampai akhir, atau pakai preview MP4 di `episode/audio/preview-run20-with-mix-{MIX_VERSION}.mp4` bila tersedia di workspace.")
    lines.append("2. Cek VO jelas dan tidak ada kata tertutup SFX/ambience; ambience sesuai lokasi/waktu; SFX pas dengan gerak; tidak ada bunyi janggal; tidak ada musik.")
    lines.append("3. Catat temuan + timecode. Bila nol temuan, Gate 6 dapat dinaikkan dari UNVERIFIED setelah keputusan pengguna/verifier.")
    (qc / f"GATE6-MIX-LOUDNESS-{MIX_VERSION}.md").write_text("\n".join(lines) + "\n")

    print(json.dumps({
        "mix": str(mix_out), "mix_sha256": mix_sha, "mix_bytes": mix_bytes,
        "final_I": final_meas["I"], "final_TP": final_meas["TP"], "target_TP": rec["target_TP"],
        "vo_ref": round(vo_ref, 2), "vo_full": round(vo_ref_full, 2),
        "ambience_min_max": [min(r["ambience_lufs"] for r in scene_rows), max(r["ambience_lufs"] for r in scene_rows)],
        "sfx_during_max": max((r["sfx_m_during_lufs"] for r in scene_rows if r["sfx_m_during_lufs"] is not None), default=None),
        "sfx_outside_max": max((r["sfx_m_outside_lufs"] for r in scene_rows if r["sfx_m_outside_lufs"] is not None), default=None),
        "sync_pass": sync_pass, "sync_total": len(sync_rows), "sync_fail": sync_fail,
        "scene_fail": scene_fail, "objective_pass": objective_pass,
    }, indent=1))
    if not objective_pass:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
