"""Render proof Gate A/B/C untuk engine visual rebuild (tanpa full episode).

Menghasilkan: still turntable, klip animasi rig, 3 still dunia, 3 klip scene,
contact sheet, dan manifest JSON di episode/rebuild-proof/.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import sys
import time

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from characters import CHARS, build_character, hand_anchor
from cinematography import (cam_lerp, cam_look, draw_caption, encode_mp4,
                            label_sheet, wipe_transition)
from engine3d import Camera, MeshBuilder, render, rot_x, rot_y, v3
from props import (build_book, build_chair, build_label, build_laptop,
                   build_motorcycle, build_package, build_shelf, build_table)
from rig import Pose
from sets import build_counter, build_office, build_yard

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "episode", "rebuild-proof")
MAN = {"generated_by": "rebuild/ricksclips-engine/render_proofs.py", "clips": {},
       "stills": [], "self_qc_notes": []}


def ensure(*parts):
    p = os.path.join(OUT, *parts)
    os.makedirs(p, exist_ok=True)
    return p


def wsave(im: Image.Image, *parts):
    p = os.path.join(OUT, *parts)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    im.save(p)
    MAN["stills"].append({"path": os.path.relpath(p, ROOT), "size": list(im.size)})
    return p


# ===================================================================== GATE A
def gate_a_turntable():
    d = ensure("gate-a", "turntable")
    sheet_rows = []
    for name in ("dontol", "nadia"):
        ch = CHARS[name]
        imgs, labs = [], []
        for k, ang in enumerate((0, 45, 90, 135, 180, 0)):
            mb = MeshBuilder()
            # lantai netral + grid ringan untuk membaca volume & kontak
            for i in range(-3, 4):
                col = (0.62, 0.58, 0.52) if i % 2 == 0 else (0.58, 0.54, 0.48)
                mb.quad(v3(i, 0, -3), v3(i + 1, 0, -3), v3(i + 1, 0, 3), v3(i, 0, 3), col)
            build_character(mb, ch, Pose(pos=v3(0, 0, 0), yaw=math.radians(ang),
                                         mouth_open=0.0, brow=0.2))
            cam = Camera(eye=v3(0, 1.05, 3.1), target=v3(0, 0.92, 0), fov_deg=36)
            im = render(mb, cam, 420, 480, light_dir=(0.5, 0.85, 0.45), ambient=0.42)
            im = draw_caption(im, f"{ch.name} — yaw {ang}°", f"Gate A turntable {ch.name}")
            p = os.path.join(d, f"{name}-{k}-{ang:03d}.png")
            wsave(im, "gate-a", "turntable", f"{name}-{k}-{ang:03d}.png")
            imgs.append(im)
            labs.append(f"{ch.name} yaw {ang}°")
        label_sheet(imgs, labs, 6, (280, 320), os.path.join(d, f"sheet-{name}.png"),
                    header=f"GATE A — TURNTABLE VOLUMETRIK {ch.name.upper()} "
                           f"(depan, 3/4, samping, 3/4 belakang, belakang, depan)")
        MAN["stills"].append({"path": os.path.relpath(os.path.join(d, f"sheet-{name}.png"), ROOT)})


def gate_a_motion():
    fd = ensure("gate-a", "motion")
    W, H, FPS = 480, 360, 12
    frames = []
    for f in range(64):
        mb = MeshBuilder()
        # lantai + meja kecil untuk aksi ambil/lepas
        for i in range(-3, 4):
            mb.quad(v3(i * 0.6, 0, -1.5), v3((i + 1) * 0.6, 0, -1.5),
                    v3((i + 1) * 0.6, 0, 2.5), v3(i * 0.6, 0, 2.5),
                    (0.60, 0.57, 0.50) if i % 2 == 0 else (0.56, 0.53, 0.46))
        build_table(mb, (1.05, 0, 0.25), size=(1.1, 0.06, 0.62), height=0.70,
                    color="#8a5a34", leg_color="#5f3d22")
        pkg_base = v3(1.10, 0.70, 0.25)
        pose = Pose()
        label_txt = ""
        pkg_center = None
        carry = False
        if f < 8:  # idle: napas, sway, kedip
            k = f / 8.0
            pose = Pose(pos=v3(0, 0, 0), yaw=0.25, lean=0.04 * math.sin(2 * math.pi * k),
                        mouth_open=0.0, blink=1.0 if 4 <= f <= 5 else 0.0,
                        arm_swing=0.15 * math.sin(2 * math.pi * k))
            label_txt = "idle / napas / kedip"
        elif f < 16:  # bicara + ekspresi
            k = (f - 8) / 8.0
            pose = Pose(pos=v3(0, 0, 0), yaw=0.25, mouth_open=0.25 + 0.5 * abs(math.sin(math.pi * k * 2)),
                        brow=0.6 * abs(math.sin(math.pi * k)), arm_swing=0.9,
                        hand_r=v3(-0.30, 1.08 + 0.05 * math.sin(math.pi * k * 2), 0.32),
                        look_x=0.4)
            label_txt = "bicara / ekspresi / gestur tangan"
        elif f < 24:  # menoleh kiri -> kanan
            k = (f - 16) / 8.0
            pose = Pose(pos=v3(0, 0, 0), yaw=0.25, head_yaw=-0.65 + 1.3 * k,
                        head_pitch=-0.06 * math.sin(math.pi * k), look_x=-0.7 + 1.4 * k)
            label_txt = "menoleh (kepala + wajah ikut rotasi 3D)"
        elif f < 32:  # jalan menyamping
            k = (f - 24) / 8.0
            pose = Pose(pos=v3(-1.0 + 0.9 * k, 0, 0.35), yaw=math.pi / 2,
                        walk_phase=k, stride=0.26, arm_swing=0.0)
            label_txt = "jalan menyamping (fase langkah, kaki menapak)"

        elif f < 40:  # jalan 3/4
            k = (f - 32) / 8.0
            pose = Pose(pos=v3(-0.9 + 0.8 * k, 0, 0.95 - 0.55 * k), yaw=math.pi / 4,
                        walk_phase=k, stride=0.24)
            label_txt = "jalan 3/4 (stride, bob, ayun lengan)"
        elif f < 48:  # duduk
            k = (f - 40) / 8.0
            pose = Pose(pos=v3(0.1, 0, 0.15), yaw=0.1, sit=True, seat_y=0.46,
                        mouth_open=0.0)
            label_txt = "duduk (panggul di kursi, lutut menekuk, kaki di lantai)"
            build_chair(mb, (0.1, 0, 0.15), 0.1, seat_h=0.45)
        elif f < 56:  # menjangkau -> menggenggam paket di meja
            k = (f - 48) / 8.0
            hand = v3(1.02 - 0.05 * k, 1.08 - 0.10 * k, 0.30)
            pose = Pose(pos=v3(0.25, 0, 0.30), yaw=math.pi / 2,
                        hand_r=hand, hand_l=v3(0.15, 0.95, 0.45), lean=0.10 * k)
            label_txt = "menjangkau lalu menggenggam paket (IK dua-bone)"
            pkg_center = pkg_base + v3(0, 0.14, 0)
            if k > 0.55:
                carry = True
        else:  # membawa lalu melepas ke meja
            k = (f - 56) / 8.0
            if k < 0.75:
                hand = v3(1.02, 0.98, 0.30) + v3(-0.55 * k, 0.22 * math.sin(math.pi * k),
                                                  -0.05 * k)
                pose = Pose(pos=v3(0.25, 0, 0.30), yaw=math.pi / 2 + 0.25 * k,
                            hand_r=hand, hand_l=v3(0.10, 0.95, 0.42))
                pkg_center = hand + v3(0, -0.10, 0)
                label_txt = "membawa paket (prop mengikuti tangan)"
                carry = True
            else:
                kk = (k - 0.75) / 0.25
                hand = v3(0.61, 1.02, 0.27) + v3(-0.12 * kk, -0.02 * kk, 0.0)
                pose = Pose(pos=v3(0.25, 0, 0.30), yaw=math.pi / 2 + 0.25,
                            hand_r=hand, hand_l=v3(0.10, 0.95, 0.42))
                pkg_center = v3(0.68, 0.86 + 0.0, 0.30)
                label_txt = "melepas paket (prop kembali ke tumpuan)"

        sk = build_character(mb, CHARS["dontol"], pose, shadow=True)
        if pkg_center is None:
            pkg_center = pkg_base + v3(0, 0.14, 0)
        build_package(mb, pkg_center - v3(0, 0.14, 0), yaw=0.2, size=(0.30, 0.22, 0.24))
        if carry:
            lbl = hand_anchor(sk, "r", CHARS["dontol"].rig) + v3(0, 0.10, 0)
            build_label(mb, lbl, yaw=math.pi / 2, scale=0.8)
        cam = cam_look((2.15, 1.55, 3.25), (0.35, 0.95, 0.25), 42)
        im = render(mb, cam, W, H, ambient=0.42)
        im = draw_caption(im, f"Gate A klip rig — {label_txt}", f"frame {f:02d}/63")
        im.save(os.path.join(fd, f"f{f:03d}.png"))
        if f % 8 == 0:
            frames.append(im)
    encode_mp4(fd, "f%03d.png", FPS, os.path.join(OUT, "gate-a", "rig-motion.mp4"))
    label_sheet(frames, [f"f{i*8:02d}" for i in range(len(frames))], 4, (300, 225),
                os.path.join(OUT, "gate-a", "sheet-rig-motion.png"),
                header="GATE A — KUPASAN KLIP RIG (tiap 8 frame): idle, bicara, menoleh, "
                       "jalan samping, jalan 3/4, duduk, jangkau+genggam, bawa+lepas")
    MAN["clips"]["gate-a/rig-motion.mp4"] = {"fps": FPS, "frames": 64, "size": [W, H]}


# ===================================================================== GATE B
def gate_b_stills():
    W, H = 640, 360
    # B1 kantor
    mb = MeshBuilder()
    a = build_office(mb)
    build_character(mb, CHARS["bu_sari"], Pose(pos=a["seat_head"], yaw=0.0, sit=True, seat_y=0.45,
                                               hand_r=v3(0.18, 0.86, -0.70), mouth_open=0.35))
    build_character(mb, CHARS["dontol"], Pose(pos=a["seat_dontol"], yaw=-math.pi / 2, sit=True,
                                              seat_y=0.45, hand_r=v3(1.02, 0.88, 0.12),
                                              head_pitch=0.25))
    build_character(mb, CHARS["raka"], Pose(pos=a["stand_raka"], yaw=1.05,
                                            hand_r=v3(-1.18, 1.42, -1.02), mouth_open=0.3))
    build_book(mb, v3(1.12, 0.765, 0.16), yaw=math.pi / 2 + 0.1, open_frac=1.0)
    im = render(mb, cam_look((2.7, 1.75, 4.9), (0.15, 1.15, -0.85), 48), W, H, ambient=0.42)
    wsave(draw_caption(im, "Gate B — ruang rapat kantor (Dontol 1,68 m vs pintu 2,1 m)",
                       "geometri 3D: meja, kursi, layar presentasi, jendela, lampu"), "gate-b", "b1-office.png")

    # B2 halaman kampung
    mb = MeshBuilder()
    b = build_yard(mb)
    build_character(mb, CHARS["dimas"], Pose(pos=v3(0.25, 0, 3.75), yaw=0.30, mouth_open=0.0))
    build_character(mb, CHARS["pak_darma"], Pose(pos=v3(2.05, 0, 3.45), yaw=-0.50,
                                                hand_r=v3(1.62, 1.08, 3.62), mouth_open=0.25))
    build_character(mb, CHARS["bu_sari"], Pose(pos=(3.3, 0, 3.72), yaw=0.15, mouth_open=0.1))
    build_book(mb, v3(-1.75, 0.865, -1.20), yaw=0.15, open_frac=0.0, cover="#6b4226", scale=0.9)
    im = render(mb, cam_look((2.7, 1.68, 7.5), (0.65, 1.02, 1.85), 45), W, H,
                ambient=0.44, sun_color=(1.0, 0.90, 0.72), fog_color=(0.90, 0.78, 0.66))
    wsave(draw_caption(im, "Gate B — halaman kampung sore (pagar 1,10 m, pintu 2,1 m)",
                       "karung padi, teras, bangku, meja kecil, rumah, jalan tanah"), "gate-b", "b2-yard.png")

    # B3 agen pengiriman
    mb = MeshBuilder()
    c = build_counter(mb)
    build_character(mb, CHARS["dimas"], Pose(pos=v3(0.4, 0, -1.48), yaw=0.0,
                                            hand_r=v3(0.72, 1.26, -0.70), mouth_open=0.25))
    build_character(mb, CHARS["dontol"], Pose(pos=v3(-0.35, 0, 0.35), yaw=math.pi * 0.96,
                                             hand_r=v3(-0.05, 1.0, 0.05)))
    build_package(mb, v3(2.30, 0.79, 0.10), yaw=0.1, size=(0.34, 0.24, 0.28))
    build_label(mb, v3(2.36, 1.05, 0.02), yaw=0.1, scale=1.0)
    build_book(mb, v3(2.05, 0.785, 0.22), yaw=0.35, open_frac=0.9, cover="#3f5f8a")
    im = render(mb, cam_look((2.9, 1.72, 3.35), (0.25, 1.10, -0.95), 50), W, H, ambient=0.42)
    wsave(draw_caption(im, "Gate B — agen pengiriman Sukamaju (rak, loket, papan nama, pintu 2,1 m)",
                       "paket + label, buku catatan, laptop, lampu gantung"), "gate-b", "b3-counter.png")


# ===================================================================== GATE C
def _blink(f, start=6, dur=2):
    return 1.0 if start <= f < start + dur else 0.0


def gate_c1_office():
    fd = ensure("gate-c", "c1")
    W, H, FPS, N = 480, 270, 15, 45
    thumbs = []
    for f in range(N):
        k = f / (N - 1)
        mb = MeshBuilder()
        a = build_office(mb)
        beat = math.sin(2 * math.pi * k * 2.2)
        # Bu Sari mengetuk meja dengan pulpen
        sari = Pose(pos=a["seat_head"], yaw=0.0, sit=True, seat_y=0.45,
                    hand_r=v3(0.12 + 0.02 * beat, 0.845 + 0.04 * max(0, beat), -0.68),
                    hand_l=v3(-0.28, 0.86, -0.66),
                    mouth_open=0.15 + 0.55 * max(0, math.sin(2 * math.pi * k * 3)),
                    head_yaw=0.22 * math.sin(2 * math.pi * k + 0.6),
                    look_x=0.35, blink=_blink(f, 14))
        sk_sari = build_character(mb, CHARS["bu_sari"], sari)
        palm_s = hand_anchor(sk_sari, "r", CHARS["bu_sari"].rig)
        mb.capsule(palm_s, palm_s + v3(-0.05, -0.055, 0.09), 0.016, 0.011, (0.12, 0.10, 0.16), seg=8)
        # Raka menunjuk layar dengan pulpen di tangan kanan
        raka = Pose(pos=a["stand_raka"], yaw=1.05,
                    hand_r=v3(-1.18, 1.44 + 0.05 * math.sin(f * 0.3), -1.04),
                    hand_l=v3(-1.92, 0.95, -0.32),
                    mouth_open=0.15 + 0.55 * max(0, math.sin(2 * math.pi * k * 3 + 2.0)),
                    head_yaw=-0.28, look_x=-0.5, blink=_blink(f, 22))
        sk_raka = build_character(mb, CHARS["raka"], raka)
        palm_r = hand_anchor(sk_raka, "r", CHARS["raka"].rig)
        pen_tip = palm_r + v3(0.24, 0.14, -0.24) * (0.9 + 0.1 * math.sin(f * 0.4))
        mb.capsule(palm_r, pen_tip, 0.018, 0.012, (0.10, 0.10, 0.14), seg=8)
        # Dontol menulis di buku kecil
        dont = Pose(pos=a["seat_dontol"], yaw=-math.pi / 2, sit=True, seat_y=0.45,
                    hand_r=v3(1.03 + 0.025 * math.sin(f * 0.8), 0.87, 0.10 + 0.03 * math.cos(f * 0.8)),
                    hand_l=v3(1.12, 0.865, 0.30),
                    mouth_open=0.10 * max(0, math.sin(2 * math.pi * k * 3 + 4.0)),
                    head_pitch=0.30, head_yaw=0.1 * math.sin(f * 0.2), blink=_blink(f, 8))
        sk_d = build_character(mb, CHARS["dontol"], dont)
        palm_d = hand_anchor(sk_d, "r", CHARS["dontol"].rig)
        mb.capsule(palm_d, palm_d + v3(0.02, 0.10, -0.12), 0.016, 0.010, (0.10, 0.10, 0.14), seg=8)
        build_book(mb, v3(1.12, 0.765, 0.16), yaw=math.pi / 2 + 0.12, open_frac=1.0,
                   flip=(f % 24) / 24.0 if 20 < f < 32 else 0.0)
        c0 = cam_look((0.55, 1.95, 4.65), (0.05, 1.15, -0.75), 46)
        c1 = cam_look((0.85, 1.62, 2.95), (0.55, 1.14, -0.42), 42)
        cam = cam_lerp(c0, c1, k)
        im = render(mb, cam, W, H, ambient=0.42)
        im = draw_caption(im, "Gate C1 — rapat kantor: Bu Sari mengetuk meja, Raka menunjuk layar, Dontol menulis",
                          f"f{f:02d} dolly-in termotivasi · dialog 3 karakter")
        im.save(os.path.join(fd, f"f{f:03d}.png"))
        if f % 9 == 0:
            thumbs.append(im)
    encode_mp4(fd, "f%03d.png", FPS, os.path.join(OUT, "gate-c", "c1-office.mp4"))
    label_sheet(thumbs, [f"f{i*9:02d}" for i in range(len(thumbs))], 3, (400, 225),
                os.path.join(OUT, "gate-c", "sheet-c1-office.png"),
                header="GATE C1 — RUANG RAPAT: three-shot coverage, dolly-in, aksi mengetuk/menunjuk/menulis")
    MAN["clips"]["gate-c/c1-office.mp4"] = {"fps": FPS, "frames": N, "size": [W, H]}


def gate_c2_journey():
    fd = ensure("gate-c", "c2")
    W, H, FPS, N = 480, 270, 15, 45
    thumbs = []
    park_pos = v3(2.55, 0, 1.55)
    c_city = cam_look((2.4, 1.62, 3.6), (0.55, 1.10, -0.65), 46)

    def frame_village(f):
        mb = MeshBuilder()
        b = build_yard(mb)
        x = -4.6 + 0.32 * f
        z = 5.15
        moto = build_motorcycle(mb, v3(x, 0, z), yaw=math.pi / 2, wheel_rot=f * 0.55)
        rider = Pose(pos=v3(x, 0, z), yaw=math.pi / 2, sit=True, seat_y=0.80,
                     hand_l=moto["grip_l"], hand_r=moto["grip_r"],
                     foot_l=moto["peg_l"], foot_r=moto["peg_r"],
                     lean=0.10, head_yaw=-0.05, mouth_open=0.0, blink=_blink(f, 10))
        build_character(mb, CHARS["dontol"], rider)
        build_book(mb, moto["seat"] + v3(0, 0.10, -0.44), yaw=math.pi / 2,
                   open_frac=0.0, cover="#6b4226", scale=0.85)  # buku di saku/jok belakang
        cam = cam_look((x + 1.5, 1.42, z + 3.15), (x + 0.25, 1.0, z - 0.05), 44)
        im = render(mb, cam, W, H, ambient=0.44, sun_color=(1.0, 0.90, 0.72),
                    fog_color=(0.90, 0.78, 0.66))
        return draw_caption(im, "Gate C2 — Dontol berkendara motor melewati halaman kampung",
                            f"f{f:02d} roda berputar, rider duduk di jok, tangan di grip")

    def frame_city(f):
        mb = MeshBuilder()
        c = build_counter(mb)
        build_motorcycle(mb, park_pos, yaw=2.25, wheel_rot=0.0)
        dimas = Pose(pos=v3(0.4, 0, -1.48), yaw=0.0, hand_r=v3(0.72, 1.26, -0.70),
                     mouth_open=0.25 * abs(math.sin(f * 0.4)), blink=_blink(f, 2))
        build_character(mb, CHARS["dimas"], dimas)
        pose = Pose(pos=v3(0.45, 0, 0.42), yaw=math.pi * 0.96,
                    hand_r=v3(0.12, 1.00, 0.08), hand_l=v3(0.80, 0.92, 0.30),
                    head_yaw=-0.1 * math.sin(f * 0.2), blink=_blink(f, 4))
        sk = build_character(mb, CHARS["dontol"], pose)
        palm = hand_anchor(sk, "r", CHARS["dontol"].rig)
        build_book(mb, palm + v3(0.0, -0.02, -0.02), yaw=math.pi * 0.96, open_frac=0.0,
                   cover="#6b4226", scale=0.92, tilt=rot_x(0.55))
        im = render(mb, c_city, W, H, ambient=0.42)
        return draw_caption(im, "Gate C2 — tiba di agen Sukamaju: turun dari motor, menemui Dimas",
                            f"f{f:02d} pindah lokasi lewat wipe panel termotivasi")

    for f in range(N):
        if f < 27:
            im = frame_village(f)
        elif f < 32:
            t = (f - 27) / 4.0
            im = wipe_transition(frame_village(26), frame_city(32), t)
        else:
            im = frame_city(f)
        im.save(os.path.join(fd, f"f{f:03d}.png"))
        if f in (0, 9, 18, 27, 28, 30, 36):
            thumbs.append(im)
    encode_mp4(fd, "f%03d.png", FPS, os.path.join(OUT, "gate-c", "c2-journey.mp4"))
    labels = [f"f{f:02d}" for f in (0, 9, 18, 27, 28, 30, 36)]
    label_sheet(thumbs, labels, 3, (400, 225),
                os.path.join(OUT, "gate-c", "sheet-c2-journey.png"),
                header="GATE C2 — PERJALANAN MOTOR + PINDAH LOKASI (wipe) ke agen Sukamaju")
    MAN["clips"]["gate-c/c2-journey.mp4"] = {"fps": FPS, "frames": N, "size": [W, H]}


def gate_c3_props():
    fd = ensure("gate-c", "c3")
    W, H, FPS, N = 480, 270, 15, 48
    thumbs = []
    for f in range(N):
        mb = MeshBuilder()
        c = build_counter(mb)
        if f < 16:
            # CUT 1: buku catatan agen dibuka, halaman dibalik (engsel nyata)
            k = f / 15.0
            open_frac = 0.10 + 0.90 * min(1.0, f / 7.0)
            flip = 0.0 if f < 8 else min(1.0, (f - 8) / 6.0)
            bx, bz = 2.12, 0.10
            build_book(mb, v3(bx, 0.787, bz), yaw=0.25, open_frac=open_frac, flip=flip,
                       cover="#3f5f8a")
            pose = Pose(pos=v3(1.40, 0, 0.58), yaw=1.92,
                        hand_r=v3(bx - 0.04 + 0.06 * (1 - k), 0.99 + 0.05 * (1 - flip), bz + 0.13),
                        hand_l=v3(1.72, 0.88, 0.50),
                        head_pitch=0.34, mouth_open=0.25, blink=_blink(f, 5))
            build_character(mb, CHARS["dimas"], pose)
            cam = cam_look((3.08, 1.06, 1.00), (2.06, 0.86, 0.12), 31)
            cap = "Gate C3 — buku catatan agen dibuka; engsel sampul + halaman berputar"
        elif f < 32:
            # CUT 2: laptop dibuka, layar menyala, Dimas menunjuk baris data
            k = (f - 16) / 15.0
            open_frac = 0.15 + 0.85 * min(1.0, k * 2.2)
            build_laptop(mb, c["laptop"], yaw=0.15, open_frac=open_frac, screen_on=True)
            pose = Pose(pos=v3(-3.30, 0, -0.92), yaw=1.32,
                        hand_r=v3(-2.70, 1.05 + 0.02 * math.sin(f * 0.7), -1.12),
                        hand_l=v3(-2.98, 0.88, -0.86),
                        head_yaw=-0.18, head_pitch=0.12, mouth_open=0.3 * abs(math.sin(f * 0.5)),
                        blink=_blink(f, 24))
            build_character(mb, CHARS["dimas"], pose)
            cam = cam_look((-1.62, 1.24, -0.30), (-2.62, 1.02, -1.34), 37)
            cap = "Gate C3 — laptop dibuka (tutup berengsel, layar menyala), tangan menunjuk baris"
        else:
            # CUT 3: label ditempel ke paket lalu paket diangkat ke rak
            k = (f - 32) / 15.0
            pkg_p = v3(2.30, 0.79 + 0.34 * min(1.0, max(0.0, (k - 0.45) / 0.5)), 0.10)
            build_package(mb, pkg_p, yaw=0.1, size=(0.34, 0.24, 0.28))
            label_fixed = v3(pkg_p[0] + 0.03, pkg_p[1] + 0.262, pkg_p[2] - 0.02)
            hand_pick = v3(2.10, 1.14, 0.34)
            if k < 0.42:
                lt = k / 0.42
                tt = lt * lt * (3 - 2 * lt)
                lpos = hand_pick + (label_fixed - hand_pick) * tt
                build_label(mb, lpos, yaw=0.1, scale=1.12, glow=0.8 * (1 - abs(2 * lt - 1)))
                hand_r = hand_pick + (label_fixed - hand_pick) * tt + v3(0, 0.05, 0)
            else:
                build_label(mb, label_fixed, yaw=0.1, scale=1.12, glow=max(0.0, 0.9 - 2.0 * (k - 0.42)))
                hand_r = pkg_p + v3(0.14, 0.16, 0.16)
            pose = Pose(pos=v3(1.42, 0, 0.74), yaw=2.24,
                        hand_r=hand_r, hand_l=pkg_p + v3(-0.20, 0.14, 0.14),
                        lean=0.10 + 0.10 * k, head_pitch=0.25, mouth_open=0.15,
                        blink=_blink(f, 36))
            build_character(mb, CHARS["dontol"], pose)
            cam = cam_look((3.36, 1.72, 1.30), (2.28, 0.93, 0.12), 36)
            cap = "Gate C3 — label ditempel ke paket, lalu paket diangkat (prop mengikuti tangan)"
        im = render(mb, cam, W, H, ambient=0.42)
        im = draw_caption(im, cap, f"f{f:02d} · cut terencana per properti")
        im.save(os.path.join(fd, f"f{f:03d}.png"))
        if f in (0, 6, 12, 16, 24, 31, 32, 38, 44):
            thumbs.append(im)
    encode_mp4(fd, "f%03d.png", FPS, os.path.join(OUT, "gate-c", "c3-props.mp4"))
    label_sheet(thumbs, [f"f{f:02d}" for f in (0, 6, 12, 16, 24, 31, 32, 38, 44)], 3, (400, 225),
                os.path.join(OUT, "gate-c", "sheet-c3-props.png"),
                header="GATE C3 — INTERAKSI PROPERTI: buku berengsel, laptop berengsel, label paket, angkat paket")
    MAN["clips"]["gate-c/c3-props.mp4"] = {"fps": FPS, "frames": N, "size": [W, H]}


def main():
    t0 = time.time()
    os.makedirs(OUT, exist_ok=True)
    which = sys.argv[1:] or ["all"]
    def want(x): return "all" in which or x in which
    if want("a-turn"):
        gate_a_turntable(); print("A turn done", round(time.time() - t0, 1), flush=True)
    if want("a-motion"):
        gate_a_motion(); print("A motion done", round(time.time() - t0, 1), flush=True)
    if want("b"):
        gate_b_stills(); print("B done", round(time.time() - t0, 1), flush=True)
    if want("c1"):
        gate_c1_office(); print("C1 done", round(time.time() - t0, 1), flush=True)
    if want("c2"):
        gate_c2_journey(); print("C2 done", round(time.time() - t0, 1), flush=True)
    if want("c3"):
        gate_c3_props(); print("C3 done", round(time.time() - t0, 1), flush=True)
    mp = os.path.join(OUT, "manifest.json")
    MAN["elapsed_sec"] = round(time.time() - t0, 1)
    # hash artefak
    arts = {}
    for base, _, files in os.walk(OUT):
        for fn in sorted(files):
            if fn == "manifest.json":
                continue
            fp = os.path.join(base, fn)
            if fn.endswith((".mp4", ".png")) and "/f" not in base[-3:] and not fn.startswith("f"):
                with open(fp, "rb") as fh:
                    arts[os.path.relpath(fp, ROOT)] = {"bytes": os.path.getsize(fp),
                                                       "sha256": hashlib.sha256(fh.read()).hexdigest()}
    MAN["artifacts"] = arts
    with open(mp, "w") as fh:
        json.dump(MAN, fh, indent=1)


if __name__ == "__main__":
    main()
