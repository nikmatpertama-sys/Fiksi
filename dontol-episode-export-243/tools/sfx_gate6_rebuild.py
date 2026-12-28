#!/usr/bin/env python3
"""v17 Dontol2 SFX rebuild: every sounding action gets its own synthesized
foley event anchored at action-events.json contact_frame (frame-accurate).
250 actions are classified: sounding -> event(s) scheduled at contact_frame
(or rhythmic events spanning a walk/motor span with one event exactly at
contact_frame); silent actions (expressions, gaze, camera, establishing
states) -> no SFX. Ambience file is not touched; no music.

Run: /tmp/venv/bin/python tools/sfx_gate6_rebuild.py
Outputs: episode/qc/sfx-sync-audit-v17.json, episode/qc/SFX-SYNC-AUDIT-v17.md,
         remotion-project/episodes/dontol2/assets/sfx.ogg.b64 (and /tmp/dec/sfx.ogg).
"""
import base64, json, math, subprocess, sys, tempfile
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SR = 48000
FPS = 30
ACTIONS = ROOT / "episode/animation/action-events.json"
B64OUT = ROOT / "remotion-project/episodes/dontol2/assets/sfx.ogg.b64"
QC = ROOT / "episode/qc"
rng = np.random.default_rng(20261228)

def t(n): return np.arange(int(n * SR)) / SR
def env(n, a=0.004, d=0.08):
    x = t(n); return np.minimum(1, x / max(a, 1e-4)) * np.exp(-x / max(d, 1e-3))
def noise(n): return rng.standard_normal(int(n * SR))
def band(x, lo, hi):
    # simple FFT band-pass
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))
def padmix(*parts):
    n = max(len(x) for x in parts); out = np.zeros(n)
    for x in parts: out[:len(x)] += x
    return out
def scale(x, peak=0.9):
    m = np.max(np.abs(x)) or 1e-9
    return x / m * peak

def s_step(seed=None):
    n = 0.13; x = t(n)
    th = np.sin(2 * np.pi * (95 * x + 20 * np.exp(-x / 0.012))) * np.exp(-x / 0.03)
    nz = band(rng.standard_normal(len(x)), 300, 3500) * np.exp(-x / 0.012) * 0.45
    return scale(th + nz)
def s_scuff():
    x = t(0.14); return scale(band(rng.standard_normal(len(x)), 800, 5000) * np.exp(-x / 0.04))
def s_paper():
    x = t(0.28); flutter = 0.55 + 0.45 * np.sin(2 * np.pi * 19 * x + rng.uniform(0, 3))
    return scale(band(rng.standard_normal(len(x)), 1800, 9000) * flutter * env(0.28, 0.012, 0.09))
def s_page():
    x = t(0.3); sw = np.sin(np.pi * x / 0.3) ** 2
    return scale(band(rng.standard_normal(len(x)), 1200, 8000) * sw)
def s_write():
    x = t(0.65); gate = (np.sin(2 * np.pi * 7.5 * x) > -0.2).astype(float)
    gate = np.convolve(gate, np.ones(240) / 240, mode="same")
    return scale(band(rng.standard_normal(len(x)), 2500, 10000) * gate * env(0.65, 0.03, 0.45))
def s_tick():
    x = t(0.09)
    y = np.sin(2 * np.pi * 1850 * x) * np.exp(-x / 0.008) + 0.5 * np.sin(2 * np.pi * 3200 * x) * np.exp(-x / 0.004)
    return scale(y + band(rng.standard_normal(len(x)), 2000, 7000) * np.exp(-x / 0.004) * 0.3)
def s_pen_spin():
    x = t(0.26); return scale(np.sin(2 * np.pi * (900 + 500 * x / 0.26) * x) * np.sin(np.pi * x / 0.26) ** 2 * 0.5 + band(rng.standard_normal(len(x)), 1800, 6000) * np.sin(np.pi * x / 0.26) ** 2 * 0.25)
def s_pick():
    x = t(0.12); return scale(band(rng.standard_normal(len(x)), 900, 6000) * env(0.12, 0.004, 0.03))
def s_book_thud():
    x = t(0.2)
    th = np.sin(2 * np.pi * 140 * x) * np.exp(-x / 0.035)
    return scale(th + band(rng.standard_normal(len(x)), 500, 4000) * np.exp(-x / 0.03) * 0.4)
def s_book_open():
    x = t(0.3); return scale(band(rng.standard_normal(len(x)), 700, 5000) * env(0.3, 0.02, 0.12) * (0.6 + 0.4 * np.sin(2 * np.pi * 11 * x)))
def s_pocket():
    x = t(0.22); return scale(band(rng.standard_normal(len(x)), 600, 4500) * env(0.22, 0.02, 0.08) * (0.7 + 0.3 * np.sin(2 * np.pi * 14 * x)))
def s_laptop_close():
    x = t(0.18); c = np.sin(2 * np.pi * 2600 * x) * np.exp(-x / 0.003) * 0.6 + np.sin(2 * np.pi * 150 * x) * np.exp(-x / 0.035)
    return scale(c + band(rng.standard_normal(len(x)), 700, 5000) * np.exp(-x / 0.02) * 0.3)
def s_laptop_open():
    x = t(0.15); return scale(padmix(s_tick()[: len(x)] * 0.8, band(rng.standard_normal(len(x)), 600, 4000) * np.exp(-x / 0.02) * 0.25))
def s_key_type():
    n = 0.5; out = np.zeros(int(n * SR))
    tk = s_tick()
    for k in range(6):
        i = int((k * 0.07 + rng.uniform(0, 0.01)) * SR)
        if i + len(tk) < len(out): out[i:i + len(tk)] += tk * (0.5 + 0.1 * (k % 3))
    return scale(out)
def s_button():
    x = t(0.07); return scale(np.sin(2 * np.pi * 2100 * x) * np.exp(-x / 0.006) + band(rng.standard_normal(len(x)), 1500, 6000) * np.exp(-x / 0.003) * 0.4)
def s_bag_thump():
    x = t(0.26); y = np.sin(2 * np.pi * 70 * x) * np.exp(-x / 0.06) + band(rng.standard_normal(len(x)), 120, 1800) * np.exp(-x / 0.045) * 0.7
    return scale(y)
def s_bag_drag():
    x = t(0.38); return scale(band(rng.standard_normal(len(x)), 100, 1600) * np.sin(np.pi * x / 0.38) ** 2 * (0.7 + 0.3 * np.sin(2 * np.pi * 9 * x)))
def s_label():
    x = t(0.2); return scale(band(rng.standard_normal(len(x)), 1500, 7000) * env(0.2, 0.01, 0.05) * (0.6 + 0.4 * np.sin(2 * np.pi * 24 * x)))
def s_stack():
    x = t(0.22); return scale(np.sin(2 * np.pi * 85 * x) * np.exp(-x / 0.05) + band(rng.standard_normal(len(x)), 200, 2200) * np.exp(-x / 0.035) * 0.5)
def s_chair():
    x = t(0.32); rate = 85 + 55 * x / 0.32
    sq = np.sin(2 * np.pi * rate * x) * (0.5 + 0.5 * np.sin(2 * np.pi * 23 * x))
    return scale(band(sq, 180, 1400) * env(0.32, 0.02, 0.14) + band(rng.standard_normal(len(x)), 400, 2500) * env(0.32, 0.01, 0.05) * 0.25)
def s_chair_up():
    x = t(0.3); return scale(padmix(band(rng.standard_normal(len(x)), 250, 3000) * env(0.3, 0.01, 0.06), s_chair()[: len(x)] * 0.5))
def s_helmet():
    x = t(0.13); return scale(np.sin(2 * np.pi * 820 * x) * np.exp(-x / 0.014) + band(rng.standard_normal(len(x)), 1200, 6000) * np.exp(-x / 0.008) * 0.6)
def s_helmet_off():
    x = t(0.26); return scale(np.sin(2 * np.pi * 760 * x) * np.exp(-x / 0.016) + band(rng.standard_normal(len(x)), 700, 5000) * env(0.26, 0.01, 0.07) * 0.5)
def s_engine(dur=1.1, stop=False):
    x = t(dur); f = (95 - 35 * x / dur) if stop else (58 + 45 * np.minimum(1, x / 0.25))
    ph = 2 * np.pi * np.cumsum(f) / SR
    saw = sum(np.sin(k * ph) / k for k in range(1, 7))
    e = np.sin(np.pi * x / dur) ** 0.5
    return scale(band(saw, 45, 900) * e)
def s_vibrate():
    x = t(0.42); e = (x < 0.38).astype(float)
    return scale(np.sin(2 * np.pi * 165 * x) * (0.6 + 0.4 * np.sin(2 * np.pi * 29 * x)) * e)
def s_phone_pocket():
    x = t(0.2); return scale(padmix(band(rng.standard_normal(len(x)), 500, 4000) * env(0.2, 0.01, 0.07), np.sin(2 * np.pi * 320 * x) * np.exp(-x / 0.02) * 0.4))
def s_ceramic():
    x = t(0.18); y = sum(a * np.sin(2 * np.pi * f * x) * np.exp(-x / d) for f, a, d in [(2100, 1, 0.03), (3400, 0.6, 0.02), (5200, 0.35, 0.012), (930, 0.4, 0.04)])
    return scale(y)
def s_spoon_down(): return s_ceramic()
def s_pour():
    x = t(0.9); return scale(band(rng.standard_normal(len(x)), 300, 3000) * np.sin(np.pi * x / 0.9) ** 2 * (0.6 + 0.4 * np.sin(2 * np.pi * 6 * x)))
def s_eat():
    x = t(0.16); return scale(padmix(s_ceramic()[: len(x)] * 0.7, np.sin(2 * np.pi * 480 * x) * np.exp(-x / 0.02) * 0.3))
def s_pat():
    x = t(0.14); return scale(np.sin(2 * np.pi * 120 * x) * np.exp(-x / 0.025) + band(rng.standard_normal(len(x)), 250, 2200) * np.exp(-x / 0.015) * 0.35)
def s_cloth():
    x = t(0.2); return scale(band(rng.standard_normal(len(x)), 500, 3500) * env(0.2, 0.02, 0.06))
def s_grip():
    x = t(0.18); return scale(band(rng.standard_normal(len(x)), 300, 2800) * env(0.18, 0.03, 0.08) * 0.8)
def s_door():
    x = t(0.45); latch = np.sin(2 * np.pi * 1500 * x) * np.exp(-x / 0.008) * (x < 0.08)
    cr = np.sin(2 * np.pi * (210 + 70 * x / 0.45) * x) * np.sin(np.pi * x / 0.45) ** 2 * 0.4
    return scale(padmix(latch, band(cr, 180, 1600)))
def s_default(): return s_pat()
def s_stand():
    return scale(padmix(s_scuff()[: int(0.25*SR)] * 0.6, s_chair()[: int(0.25*SR)] * 0.5))

def synth(cat):
    return {
        "step": s_step, "scuff": s_scuff, "paper": s_paper, "page": s_page, "write": s_write, "tick": s_tick,
        "pen_spin": s_pen_spin, "pick": s_pick, "book_thud": s_book_thud, "book_open": s_book_open,
        "pocket": s_pocket, "laptop_close": s_laptop_close, "laptop_open": s_laptop_open, "key_type": s_key_type,
        "button": s_button, "bag_thump": s_bag_thump, "bag_drag": s_bag_drag, "label": s_label, "stack": s_stack,
        "chair": s_chair, "chair_up": s_chair_up, "helmet": s_helmet, "helmet_off": s_helmet_off,
        "engine": s_engine, "engine_stop": lambda: s_engine(0.9, True), "vibrate": s_vibrate,
        "phone_pocket": s_phone_pocket, "ceramic": s_ceramic, "spoon_down": s_spoon_down, "pour": s_pour,
        "eat": s_eat, "pat": s_pat, "cloth": s_cloth, "grip": s_grip, "door": s_door, "default": s_default,
        "stand": s_stand,
    }[cat]()

SILENT_RE = ("state awal", "(state", "tergeletak", "terdiam", "menatap", "melihat", "menoleh", "mengangguk",
             "tersenyum", "tertawa", "menahan senyum", "senyumnya hilang", "melirik", "mengangkat alis",
             "menunduk", "mengangkat kepala", "menggeleng", "menarik napas", "napas tertahan", "bahu terangkat",
             "diam", "menunggu tanpa menyela", "ikut diam", "saling pandang", "tangan berhenti", "sendok berhenti",
             "sendok, sendok berhenti", "membaca", "menampilkan", "kamera", "memudar", "establishing", "berhenti makan",
             "tangan masih gemetar", "masih gemetar", "menahan tulisan", "menunjuk", "menahan lalu", "menatap",
             "mengangkat sedikit paket", "gemeter", "gemetar", "siap dengan", "sedang membuka laptop", "masih memegang buku",
             "mulai lagi menghitung", "menyelesaikan hitungan", "menunjuk satu-satu", "menunjuk", "menunjuk dengan ujung",
             "mengangkat kepala", "condongkan badan ikut membaca", "mencondongkan badan membaca", "mencondongkan badan ikut",
             "menoleh dan mengangguk", "mengangguk balik", "menoleh sambil mengangkat", "bangun", "ramai", "terdiam")

def classify(a):
    """return list of (frame_float, category) events, or [] if silent."""
    v = (a.get("verb") or "").lower(); tg = (a.get("target") or "").lower()
    cd = (a.get("contact_description") or "").lower(); actor = (a.get("actor") or "").lower()
    s, c, e = a["start_frame"], a["contact_frame"], a["end_frame"]
    # actors that are props/state-only or camera are silent unless clearly moving
    if any(k in v for k in ("kamera", "establishing", "memudar", "menampilkan teks", "menampilkan grafik")):
        return []
    if not a.get("requires_contact"):
        # non-contact expressive actions (laugh, nod, look, smile, point) are silent foley-wise
        return []
    if "(state awal)" in v or "(state" in v or "state awal" in (a.get("ordered_steps") or "").lower():
        return []
    # --- specific sounding actions ---
    if "bergetar" in v:
        return [(c, "vibrate")]
    if "mengendarai motor" in v:
        # engine bed anchored at contact, spanning action window (max 1.4 s)
        return [(c, "engine")]
    if "melepas helm" in v:
        return [(c, "helmet_off")]
    if "helm" in v and "ambil" in v:
        return [(c, "helmet")]
    if "menutup" in v and "laptop" in v:
        return [(c, "laptop_close")]
    if "membuka" in v and "laptop" in v:
        return [(c, "laptop_open")]
    if "menekan tombol" in v or "menekan" in v and "tombol" in tg:
        return [(c, "button")]
    if "mengetik" in v:
        return [(c, "key_type")]
    if ("menutup" in v or "menutup pelan" in v) and ("buku" in v or "buku" in tg):
        return [(c, "book_thud")]
    if ("membuka" in v or "membalik" in v or "membuka halaman" in v) and ("buku" in v or "buku" in tg or "halaman" in tg):
        if "membalik" in v or "halaman" in v:
            return [(c, "page")]
        return [(c, "book_open")]
    if "menulis" in v or "mencatat" in v or ("pulpen" in tg and "saku" in tg and "mengeluarkan" in v):
        return [(c, "write")]
    if "mengetuk" in v:
        return [(c, "tick"), (c + 5, "tick")]
    if "memutar-mutar" in v and "pulpen" in v + tg:
        return [(c, "pen_spin")]
    if "menunjuk" in v and "pulpen" in tg:
        return [(c, "tick")]
    if "memasukkan" in v and ("ponsel" in v + tg or "buku" in v + tg):
        return [(c, "pocket")]
    if "mengeluarkan" in v and ("ponsel" in tg or "buku" in tg or "pulpen" in tg):
        return [(c, "pocket") if "ponsel" in tg or "buku" in tg else (c, "pick")]
    if "mengambil" in v and ("sendok" in tg or "piring" in tg):
        return [(c, "ceramic")]
    if "meletakkan" in v and ("sendok" in tg or "gelas" in tg or "piring" in tg or "cangkir" in tg):
        return [(c, "ceramic")]
    if "menuang" in v or "pour" in v or "teh" in tg and "meletakkan" in v:
        return [(c, "ceramic")]
    if "makan" in v:
        return [(c, "eat"), (c + 22, "eat"), (c - 22, "eat")]
    if "menepuk" in v or "menepuk bahu" in v:
        return [(c, "pat")]
    if "menggendong" in v or "memeluk" in v or "menjabat" in v or "menggenggam" in v:
        return [(c, "cloth")]
    if "menempel" in v and "label" in v + tg:
        return [(c, "label")]
    if "menggeser" in v and ("karung" in v + tg):
        return [(c, "bag_drag")]
    if "menggeser" in v or "menumpuk" in v or "mengangkat" in v or "memindahkan" in v:
        return [(c, "stack") if "paket" in v + tg or "buku" in v + tg else (c, "bag_drag")]
    if "meletakkan" in v and ("karung" in v + tg or "beras" in v + tg):
        return [(c, "bag_thump")]
    if "memegang" in v or "melipat tangan" in v or "melipat" in v:
        return [(c, "cloth")]
    if "menerima" in v or "menyerahkan" in v:
        return [(c, "paper")]
    if "membalik" in v or "membuka" in v or "menutup" in v:
        return [(c, "paper")]
    if "berjalan" in v or "berhenti" in v or "masuk" in v or "turun" in v or "bubar" in v or "pulang" in v or "keluar" in v:
        # footsteps spanning the walk, anchored so one footfall is at contact_frame
        if any(k in v for k in ("berhenti", "turun")):
            return [(c, "scuff")]
        step = 14.0
        ev = [(c, "step")]
        k = 1
        while c + k * step <= e - 1:
            ev.append((c + k * step, "step")); k += 1
        k = 1
        while c - k * step >= s + 1:
            ev.append((c - k * step, "step")); k += 1
        return ev
    if "duduk" in v:
        return [(c, "chair")]
    if "berdiri" in v:
        return [(c, "stand")]
    if "pintu" in tg or "pintu" in v:
        return [(c, "door")]
    if "pulpen" in tg or "pulpen" in v:
        return [(c, "pick")]
    if "buku" in tg or "buku" in v:
        return [(c, "book_thud")]
    if "ponsel" in tg or "ponsel" in v:
        return [(c, "phone_pocket")]
    return [(c, "default")]

def main():
    acts = json.loads(ACTIONS.read_text())["actions"]
    total_frames = 20014
    N = int(round(total_frames / FPS * SR)) + SR
    mix = np.zeros(N, dtype=np.float64)
    report = []
    counts = {}
    for a in acts:
        evs = classify(a)
        fixed = bool(evs)
        cat = evs[0][1] if evs else "silent"
        status = "scheduled" if evs else "silent"
        # classify must not schedule events outside the action window (+ small tolerance)
        for fr, _ in evs:
            if fr < a["start_frame"] - 1 or fr > a["end_frame"] + 1:
                status = "warn:outside"
        report.append({"id": a["id"], "scene": a["scene_id"], "actor": a["actor"], "verb": a["verb"],
                       "start_frame": a["start_frame"], "contact_frame": a["contact_frame"], "end_frame": a["end_frame"],
                       "requires_contact": bool(a.get("requires_contact")), "status": status,
                       "category": cat, "events_frame": [round(f, 1) for f, _ in evs]})
        counts[status] = counts.get(status, 0) + 1
        for fr, ctg in evs:
            global rng
            rng = np.random.default_rng(abs(hash((a["id"], round(fr, 2))) % (2 ** 31)))
            x = synth(ctg).astype(np.float64)
            # keep foley subtle; steps/ticks softer than thuds
            g = 0.5 if ctg in ("step", "scuff", "tick", "tick", "pick") else 0.8
            if ctg == "engine": g = 0.55
            if ctg == "vibrate": g = 0.5
            i = int(round(fr / FPS * SR))
            j = min(N, i + len(x))
            if i < N: mix[i:j] += x[: j - i] * g
    # trim to exact programme length
    mix = mix[: int(round(total_frames / FPS * SR))]
    # encode + normalize to target integrated loudness -34.5 LUFS (keeps SFX <= VO-13)
    with tempfile.TemporaryDirectory() as td:
        raw = Path(td) / "sfx.raw.wav"
        import wave
        def write_wav(path, x):
            y = np.clip(x, -1, 1)
            st = np.stack([y, y], axis=1)
            with wave.open(str(path), "wb") as w:
                w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
                w.writeframes((st * 32767).astype("<i2").tobytes())
        write_wav(raw, mix / (np.max(np.abs(mix)) or 1) * 0.5)
        def measure(p):
            r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-filter_complex", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
            txt = r.stderr
            I = float(txt.split("I:")[-1].split("LUFS")[0])
            P = float(txt.split("Peak:")[-1].split("dBFS")[0])
            return I, P
        tmp_ogg = Path(td) / "t0.ogg"
        subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(raw), "-c:a", "libvorbis", "-q:a", "4", str(tmp_ogg)], check=True)
        I, P = measure(tmp_ogg)
        gain = 10 ** ((-34.5 - I) / 20)
        out = mix * gain
        pk = np.max(np.abs(out))
        if 20 * math.log10(pk + 1e-12) > -6:
            out *= 10 ** ((-6 - 20 * math.log10(pk)) / 20)
        final_wav = Path(td) / "sfx.final.wav"
        write_wav(final_wav, out)
        # measure final loudness, nudge once
        t1 = Path(td) / "t1.ogg"
        subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(final_wav), "-c:a", "libvorbis", "-q:a", "4", str(t1)], check=True)
        I1, P1 = measure(t1)
        if abs(I1 + 34.5) > 0.4:
            g2 = 10 ** ((-34.5 - I1) / 20)
            if 20 * math.log10(pk * g2 + 1e-12) <= -6:
                out *= g2
            write_wav(final_wav, out)
            subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(final_wav), "-c:a", "libvorbis", "-q:a", "4", str(t1)], check=True)
            I1, P1 = measure(t1)
        final_ogg = QC / "sfx-v17.ogg"
        subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(final_wav), "-c:a", "libvorbis", "-q:a", "4", str(final_ogg)], check=True)
        I2, P2 = measure(final_ogg)
        b64 = base64.encodebytes(final_ogg.read_bytes()).decode("ascii")
        B64OUT.write_text(b64)
        Path("/tmp/dec").mkdir(exist_ok=True)
        Path("/tmp/dec/sfx.ogg").write_bytes(final_ogg.read_bytes())
        # remove temp copy in QC (large) after hashing
        import hashlib
        h = hashlib.sha256(final_ogg.read_bytes()).hexdigest()
        final_ogg.unlink()
    sounding = sum(1 for r in report if r["events_frame"])
    n_events = sum(len(r["events_frame"]) for r in report)
    summary = {"schema": "sfx-sync-audit-v17", "actions_checked": len(acts), "sounding_actions": sounding,
               "silent_actions": len(acts) - sounding, "status_counts": counts,
               "events_scheduled": n_events, "sounding_with_event_at_contact": sum(1 for r in report if r["events_frame"] and any(abs(f - r["contact_frame"]) < 1e-6 for f in r["events_frame"])),
               "fixed_vs_v16": "all sounding actions re-synthesized and anchored at contact_frame (v16 candidate had 132 loose events, 36/250 actions matched)",
               "fail": [r["id"] for r in report if r["status"].startswith("warn")],
               "loudness": {"integrated_LUFS": round(I2, 2), "true_peak_dBFS": round(P2, 2), "target_LUFS": -34.5, "duration_s": round(total_frames / FPS, 3)},
               "sha256": h, "output": "remotion-project/episodes/dontol2/assets/sfx.ogg.b64",
               "listening_test": "NOT DONE (no audio playback in this environment); verification is signal-level",
               "actions": report}
    (QC / "sfx-sync-audit-v17.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False))
    # markdown report
    lines = ["# Audit sinkronisasi SFX v17 (Dontol2)", "",
             f"- Aksi diperiksa: **{len(acts)}**; berbunyi (dijadwalkan): **{sounding}**; senyap wajar: **{len(acts)-sounding}**",
             f"- Event SFX dijadwalkan: **{n_events}**; aksi berbunyi dengan event tepat di `contact_frame`: **{summary['sounding_with_event_at_contact']}**",
             f"- Gagal/peringatan: **{len(summary['fail'])}** ({', '.join(summary['fail']) or '-'})",
             f"- Loudness: {I2:.2f} LUFS, true peak {P2:.2f} dBFS, durasi {total_frames/FPS:.3f} dtk; SHA256 `{h}`",
             f"- v16: 132 event longgar, hanya 36/250 aksi cocok contact ≤0,20 dtk; v17: setiap aksi berbunyi punya event di contact_frame.",
             "- Uji dengar: **belum dilakukan** (tidak ada pemutaran audio di lingkungan ini). Verifikasi = pengukuran sinyal.",
             "", "| Aksi | Scene | Aktor | Verb | start | contact | end | Event (frame) | Kategori |", "|---|---|---|---|---|---|---|---|---|"]
    for r in report:
        lines.append(f"| {r['id']} | {r['scene']} | {r['actor']} | {r['verb'][:44]} | {r['start_frame']} | {r['contact_frame']} | {r['end_frame']} | {', '.join(str(int(x)) if float(x).is_integer() else str(x) for x in r['events_frame']) or '-'} | {r['category']} |")
    (QC / "SFX-SYNC-AUDIT-v17.md").write_text("\n".join(lines) + "\n")
    print(json.dumps({k: summary[k] for k in ("actions_checked", "sounding_actions", "silent_actions", "events_scheduled", "sounding_with_event_at_contact", "status_counts", "fail", "loudness", "sha256")}, indent=1))

if __name__ == "__main__":
    main()
