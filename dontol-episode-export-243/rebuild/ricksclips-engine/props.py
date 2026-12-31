"""Prop 3D interaktif: buku berengsel, laptop berengsel, paket + label, rak,
meja, kursi, motor dengan roda berputar. Semua punya pivot/state nyata."""
from __future__ import annotations

import math

import numpy as np

from engine3d import MeshBuilder, hex_rgb, rot_x, rot_y, rot_z, v3

DARK = hex_rgb("#1c1a1f")
CREAM = hex_rgb("#f3ecd8")


def _xf(pos, yaw, R=None):
    """Transform dunia untuk titik lokal: rotasi opsional lalu yaw lalu translasi."""
    Rz = rot_y(yaw)
    if R is not None:
        Rz = Rz @ R
    pos = np.asarray(pos, float)

    def f(p):
        return pos + Rz @ np.asarray(p, float)

    return f, Rz


def build_book(mb: MeshBuilder, pos, yaw=0.0, open_frac=0.0, flip=0.0,
               cover="#6b4226", pages=CREAM, scale=1.0, tilt=None):
    """Buku bersampul dengan engsel punggung sejati.

    open_frac 0 = tertutup, 1 = terbuka penuh. flip 0..1 = satu halaman
    berputar dari kanan ke kiri.
    """
    W, H, T = 0.085 * scale, 0.115 * scale, 0.012 * scale
    cov = hex_rgb(cover)
    Rl = tilt if tilt is not None else np.eye(3)
    f, _ = _xf(pos, yaw, Rl)
    # sampul kiri (diam) + halaman kiri
    c = f((-W / 2, T, 0))
    mb.box(c, (W, 0.008 * scale, H * 2), cov, rot=rot_y(yaw) @ Rl)
    mb.box(f((-W / 2, T + 0.006 * scale, 0)), (W * 0.96, 0.006 * scale, H * 1.86),
           hex_rgb("#fffaf0") if open_frac > 0.05 else pages * 0.92, rot=rot_y(yaw) @ Rl)
    # sampul kanan berengsel pada sumbu z di x=0
    th = math.pi * (1.0 - 0.96 * open_frac)
    Rh = rot_z(-th)  # engsel punggung buku
    Rtot = Rl @ Rh
    rc = f(Rh @ v3(W / 2, T, 0))
    mb.box(rc, (W, 0.008 * scale, H * 2), cov, rot=rot_y(yaw) @ Rtot)
    if open_frac > 0.05:
        pc = f(Rh @ v3(W / 2, T + 0.006 * scale, 0))
        mb.box(pc, (W * 0.94, 0.006 * scale, H * 1.86), hex_rgb("#fffaf0"),
               rot=rot_y(yaw) @ Rtot)
        # garis tulisan di kedua halaman (relief, terbaca sebagai teks)
        for side, x0 in ((-1, -W * 0.80), (1, W * 0.12)):
            for k in range(5):
                if side > 0:
                    p = Rh @ v3(x0 + W * 0.66, T + 0.011 * scale, -H * 0.62 + k * H * 0.26)
                else:
                    p = v3(x0 + W * 0.66, T + 0.011 * scale, -H * 0.62 + k * H * 0.26)
                ln = 0.055 * scale if k != 4 else 0.034 * scale
                mb.box(f(p), (ln, 0.004 * scale, 0.016 * scale), hex_rgb("#6f6a63"),
                       rot=rot_y(yaw) @ Rtot, emissive=False)
        if 0.02 < flip < 0.98:
            ang = math.pi * (1.0 - flip) * 0.92
            Rf = rot_z(ang)
            p = f(Rf @ v3(W / 2, T + 0.016 * scale, 0))
            mb.box(p, (W * 0.90, 0.004 * scale, H * 1.78), hex_rgb("#fffdf5"),
                   rot=rot_y(yaw) @ Rl @ Rf)
    # punggung buku
    mb.box(f((0, T, 0)), (0.020 * scale, 0.022 * scale, H * 2.02), cov * 0.8, rot=rot_y(yaw) @ Rl)
    # pita penanda
    if open_frac > 0.5:
        mb.box(f((0.01 * scale, T - 0.05 * scale, H * 0.75)),
               (0.014 * scale, 0.004 * scale, 0.12 * scale), hex_rgb("#c0392b"),
               rot=rot_y(yaw) @ Rl)


def build_laptop(mb: MeshBuilder, pos, yaw=0.0, open_frac=0.0, screen_on=True,
                 body="#3c4048", accent="#ffd95e"):
    """Laptop berengsel: alas + keyboard, tutup berputar pada engsel belakang."""
    f, _ = _xf(pos, yaw)
    bw, bd, bt = 0.34, 0.235, 0.022
    bodyc = hex_rgb(body)
    mb.box(f((0, bt / 2, 0)), (bw, bt, bd), bodyc, rot=rot_y(yaw))
    mb.box(f((0, bt + 0.004, 0.02)), (bw * 0.86, 0.004, bd * 0.66), hex_rgb("#23262c"), rot=rot_y(yaw))
    for i in range(4):
        for k in range(9):
            mb.box(f((-bw * 0.37 + i * bw * 0.075 + 0.02, bt + 0.008, -bd * 0.22 + k * 0.019)),
                   (0.026, 0.004, 0.014), hex_rgb("#565b66"), rot=rot_y(yaw))
    mb.box(f((0, bt + 0.007, 0.035)), (0.10, 0.005, 0.06), hex_rgb("#6d7482"), rot=rot_y(yaw))
    # tutup: engsel di z=-bd/2, y=bt
    th = math.radians(95.0) * (1.0 - open_frac) + math.radians(8.0) * open_frac
    # saat tertutup (open=0) tutup terlipat di atas alas; saat buka th kecil dari vertikal
    lid_angle = math.radians(5.0) + open_frac * math.radians(100.0)  # 5 derajat dari alas datar -> buka
    # gunakan rotasi sekitar sumbu x di engsel: tutup awalnya menjulur ke +z
    hinge = v3(0, bt + 0.006, -bd / 2)
    Rl = rot_x(-lid_angle) if False else rot_x(lid_angle)

    def lidpt(p):
        return hinge + rot_x(lid_angle) @ np.asarray(p, float)

    lh, lw, lt = 0.215, bw, 0.012
    # permukaan luar tutup
    c = f(lidpt((0, lt / 2, lh / 2)))
    mb.box(c, (lw, lt, lh), bodyc, rot=rot_y(yaw) @ rot_x(lid_angle))
    if screen_on and open_frac > 0.25:
        sc = f(lidpt((0, -0.004, lh / 2 + 0.004)))
        mb.box(sc, (lw * 0.88, 0.006, lh * 0.82), hex_rgb("#12314f"),
               rot=rot_y(yaw) @ rot_x(lid_angle), emissive=True)
        # baris data di layar (dua baris kode agen)
        for k, col in enumerate(("#7fd4ff", "#ffd95e", "#9ef0a0", "#ff9e9e")):
            p = f(lidpt((-lw * 0.36, -0.010, lh * 0.22 + k * lh * 0.14)))
            mb.box(p, (lw * (0.72 - k * 0.08), 0.004, lh * 0.075),
                   hex_rgb(col), rot=rot_y(yaw) @ rot_x(lid_angle), emissive=True)
        p = f(lidpt((0, -0.012, lh * 0.86)))
        mb.box(p, (lw * 0.42, 0.004, lh * 0.055), hex_rgb(accent),
               rot=rot_y(yaw) @ rot_x(lid_angle), emissive=True)
    # engsel
    mb.cylinder(f((-bw * 0.44, bt + 0.006, -bd / 2)), f((bw * 0.44, bt + 0.006, -bd / 2)),
                0.011, hex_rgb("#20232a"), seg=10)
    return f


def build_label(mb: MeshBuilder, center, yaw=0.0, scale=1.0, tilt=None, glow=0.0):
    """Label pengiriman fisik: kertas putih + kode bar + garis teks relief."""
    f, _ = _xf(center, yaw, tilt)
    w, h = 0.17 * scale, 0.115 * scale
    mb.box(f((0, 0, 0)), (w, 0.006 * scale, h), hex_rgb("#fbf7ec"), rot=rot_y(yaw) @ (tilt if tilt is not None else np.eye(3)))
    # header oranye + kode bar
    mb.box(f((-w * 0.18, 0.006 * scale, h * 0.30)), (w * 0.56, 0.004 * scale, h * 0.18),
           hex_rgb("#e07a1f"), rot=rot_y(yaw) @ (tilt if tilt is not None else np.eye(3)))
    for k in range(6):
        mb.box(f((-w * 0.36 + k * w * 0.14, 0.006 * scale, -h * 0.16)),
               (w * 0.07, 0.004 * scale, h * 0.34), hex_rgb("#23202b"),
               rot=rot_y(yaw) @ (tilt if tilt is not None else np.eye(3)))
    mb.box(f((0, 0.006 * scale, -h * 0.40)), (w * 0.72, 0.004 * scale, h * 0.055),
           hex_rgb("#6a655f"), rot=rot_y(yaw) @ (tilt if tilt is not None else np.eye(3)))
    if glow > 0.01:
        mb.box(f((0, 0.008 * scale, 0)), (w * 1.05, 0.003 * scale, h * 1.08),
               hex_rgb("#ffe17a") * glow, rot=rot_y(yaw) @ (tilt if tilt is not None else np.eye(3)), emissive=True)


def build_package(mb: MeshBuilder, pos, yaw=0.0, size=(0.34, 0.24, 0.28),
                  color="#c8a165", label_center=None, label_yaw=None, tape=True):
    """Paket kardus 3D. label_center None = tanpa label; vektor = posisi label."""
    sx, sy, sz = size
    f, _ = _xf(pos, yaw)
    cb = hex_rgb(color)
    mb.box(f((0, sy / 2, 0)), (sx, sy, sz), cb, rot=rot_y(yaw))
    if tape:
        mb.box(f((0, sy + 0.004, 0)), (sx * 1.01, 0.008, 0.055), hex_rgb("#d9c39a"), rot=rot_y(yaw))
        mb.box(f((0, sy + 0.004, 0)), (0.055, 0.008, sz * 1.01), hex_rgb("#d9c39a"), rot=rot_y(yaw))
    # garis lipatan
    mb.box(f((0, sy / 2, sz / 2 + 0.002)), (sx * 0.98, 0.010, 0.006), cb * 0.72, rot=rot_y(yaw))
    if label_center is not None:
        build_label(mb, label_center, yaw=label_yaw if label_yaw is not None else yaw, scale=1.0)
    return f


def build_table(mb: MeshBuilder, center, size=(1.8, 0.06, 0.85), height=0.76,
                color="#8a5a34", leg_color="#5f3d22"):
    cx, cy, cz = center
    top = hex_rgb(color)
    legs = hex_rgb(leg_color)
    mb.box(v3(cx, height - 0.03, cz), (size[0], 0.06, size[2]), top)
    mb.box(v3(cx, height - 0.17, cz), (size[0] * 0.92, 0.12, 0.03), legs * 0.9)
    hx, hz = size[0] / 2 - 0.08, size[2] / 2 - 0.08
    for sx in (-1, 1):
        for sz in (-1, 1):
            mb.box(v3(cx + sx * hx, (height - 0.06) / 2, cz + sz * hz),
                   (0.07, height - 0.06, 0.07), legs)


def build_chair(mb: MeshBuilder, pos, yaw=0.0, seat_h=0.45, color="#7a4a2a",
                back=True, fabric="#b5643c"):
    f, _ = _xf(pos, yaw)
    wood = hex_rgb(color)
    fab = hex_rgb(fabric)
    mb.box(f((0, seat_h, 0)), (0.44, 0.055, 0.44), fab)
    for sx in (-1, 1):
        for sz in (-1, 1):
            mb.box(f((sx * 0.18, seat_h / 2, sz * 0.18)), (0.045, seat_h, 0.045), wood)
    if back:
        mb.box(f((0, seat_h + 0.30, -0.20)), (0.42, 0.42, 0.05), fab)
        for sx in (-1, 1):
            mb.box(f((sx * 0.18, seat_h + 0.18, -0.20)), (0.045, 0.40, 0.045), wood)


def build_shelf(mb: MeshBuilder, center, yaw=0.0, w=1.6, h=2.0, d=0.45,
                color="#8a6a45", rows=4, packages=True):
    f, _ = _xf(center, yaw)
    wood = hex_rgb(color)
    for sy in (-1, 1):
        mb.box(f((sy * (w / 2 - 0.025), h / 2, 0)), (0.05, h, d), wood)
    mb.box(f((0, h - 0.025, 0)), (w, 0.05, d), wood)
    mb.box(f((0, 0.03, 0)), (w, 0.06, d), wood * 0.9)
    mb.box(f((0, h / 2, -d / 2 + 0.02)), (w, h, 0.035), wood * 0.75)
    for r in range(1, rows):
        y = 0.06 + (h - 0.10) * r / rows
        mb.box(f((0, y, 0)), (w, 0.045, d), wood)
    if packages:
        cols = ["#c8a165", "#b98b52", "#d4b37a", "#c09458"]
        for r in range(rows):
            y = 0.08 + (h - 0.10) * r / rows
            n = 3 if r % 2 == 0 else 2
            for k in range(n):
                x = -w / 2 + 0.14 + k * (w - 0.28) / max(1, n - 1 if n > 1 else 1)
                sx = 0.20 + 0.03 * ((k + r) % 3)
                sy = 0.15 + 0.035 * ((r + k) % 3)
                mb.box(f((x, y + sy / 2, 0.01)), (sx, sy, 0.30),
                       hex_rgb(cols[(r * 2 + k) % len(cols)]), rot=rot_y(yaw))


def build_motorcycle(mb: MeshBuilder, pos, yaw=0.0, wheel_rot=0.0,
                     body="#c0392b"):
    """Motor 3D: dua roda berputar, rangka, stang, jok, pijakan, lampu.

    Mengembalikan dict titik dunia: grip_l, grip_r, peg_l, peg_r, seat.
    """
    f, R = _xf(pos, yaw)
    red = hex_rgb(body)
    dark = hex_rgb("#22252b")
    metal = hex_rgb("#9aa3ad")

    def wheel(zc, r=0.31):
        c = v3(0, r, zc)
        # ban: dua silinder pipih + velg
        axis = R @ v3(1, 0, 0)
        p0 = pos + R @ (c - v3(0.065, 0, 0))
        p1 = pos + R @ (c + v3(0.065, 0, 0))
        mb.cylinder(p0, p1, r, dark, seg=22)
        rim0 = pos + R @ (c - v3(0.070, 0, 0))
        rim1 = pos + R @ (c + v3(0.070, 0, 0))
        mb.cylinder(rim0, rim1, r * 0.55, metal, seg=16)
        # jari-jari berputar: 6 palang
        for k in range(6):
            a = wheel_rot + k * math.pi / 3
            d = v3(0, math.sin(a), math.cos(a)) * (r * 0.78)
            q0 = pos + R @ (c + d - v3(0.074, 0, 0))
            q1 = pos + R @ (c + d + v3(0.074, 0, 0))
            mb.cylinder(q0, q1, 0.022, metal * 0.9, seg=6)

    wheel(0.62, 0.31)
    wheel(-0.62, 0.31)
    # rangka
    mb.capsule(f((0, 0.58, -0.42)), f((0, 0.88, 0.12)), 0.055, 0.070, red, seg=10)
    mb.capsule(f((0, 0.44, 0.12)), f((0, 0.62, 0.52)), 0.045, 0.045, red, seg=8)
    mb.capsule(f((0, 0.62, -0.60)), f((0, 0.92, -0.35)), 0.040, 0.040, dark, seg=8)
    # tangki
    mb.ellipsoid(f((0, 0.84, 0.14)), (0.13, 0.15, 0.28), red, 12, 7, rot=R)
    # jok
    mb.box(f((0, 0.83, -0.28)), (0.24, 0.09, 0.52), dark, rot=R)
    # stang bagian depan
    mb.capsule(f((0, 0.62, 0.56)), f((0, 1.02, 0.42)), 0.035, 0.032, metal, seg=8)
    bar_c = f((0, 1.04, 0.42))
    mb.cylinder(pos + R @ v3(-0.30, 1.04, 0.42), pos + R @ v3(0.30, 1.04, 0.42),
                0.022, metal, seg=10)
    grip_l = pos + R @ v3(-0.32, 1.04, 0.42)
    grip_r = pos + R @ v3(0.32, 1.04, 0.42)
    # lampu depan
    mb.ellipsoid(f((0, 0.95, 0.62)), (0.085, 0.085, 0.075), hex_rgb("#fff2b0"), 10, 6,
                 rot=R, emissive=True)
    # spakbor
    mb.ellipsoid(f((0, 0.66, 0.62)), (0.075, 0.045, 0.30), red, 10, 5, rot=R)
    # knalpot
    mb.capsule(f((0.14, 0.36, -0.10)), f((0.16, 0.40, -0.72)), 0.045, 0.050, metal, seg=10)
    # pijakan kaki
    for sx in (-1, 1):
        mb.box(f((sx * 0.24, 0.36, -0.06)), (0.10, 0.035, 0.12), dark, rot=R)
    peg_l = pos + R @ v3(-0.28, 0.38, -0.06)
    peg_r = pos + R @ v3(0.28, 0.38, -0.06)
    seat = pos + R @ v3(0, 0.87, -0.26)
    # bayangan kontak
    mb.contact_shadow(v3(pos[0], 0.006, pos[2]), 0.55, 1.05, 0.5)
    return {"grip_l": grip_l, "grip_r": grip_r, "peg_l": peg_l, "peg_r": peg_r,
            "seat": seat, "front": pos + R @ v3(0, 0, 0.65)}
