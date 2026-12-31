"""Tiga lingkungan 3D baru dari naskah Dontol untuk proof Gate B/C."""
from __future__ import annotations

import math

import numpy as np

from engine3d import MeshBuilder, hex_rgb, rot_x, rot_y, rot_z, v3
from props import (build_chair, build_laptop, build_package, build_shelf,
                   build_table)


def _floor_grid(mb: MeshBuilder, x0, x1, z0, z1, y, cell, col_a, col_b, alt="row"):
    nx = max(1, int(round((x1 - x0) / cell)))
    nz = max(1, int(round((z1 - z0) / cell)))
    dx = (x1 - x0) / nx
    dz = (z1 - z0) / nz
    for i in range(nx):
        for k in range(nz):
            a = (i + k) % 2 if alt == "check" else (k % 2)
            col = col_a if a == 0 else col_b
            mb.quad(v3(x0 + i * dx, y, z0 + k * dz), v3(x0 + (i + 1) * dx, y, z0 + k * dz),
                    v3(x0 + (i + 1) * dx, y, z0 + (k + 1) * dz), v3(x0 + i * dx, y, z0 + (k + 1) * dz),
                    col)


def add_plant(mb: MeshBuilder, pos, scale=1.0, pot="#b5643c"):
    x, y, z = pos
    mb.cylinder(v3(x, y, z), v3(x, y + 0.34 * scale, z), 0.20 * scale, hex_rgb(pot), seg=14)
    mb.ellipsoid(v3(x, y + 0.36 * scale, z), (0.21 * scale, 0.04 * scale, 0.21 * scale), hex_rgb("#4a3324"), 12, 5)
    for k, (dx, dy, dz, r) in enumerate(((0, 0.72, 0, 0.34), (-0.24, 0.62, 0.08, 0.25),
                                         (0.22, 0.60, -0.10, 0.27), (0.05, 0.98, 0.05, 0.24))):
        mb.ellipsoid(v3(x + dx * scale, y + dy * scale, z + dz * scale),
                     (r * scale, r * 0.82 * scale, r * scale), hex_rgb("#3f7f45") * (0.9 + 0.08 * (k % 3)), 12, 7)
    mb.contact_shadow(v3(x, 0.006, z), 0.30 * scale, 0.30 * scale, 0.4)


def add_wall_clock(mb: MeshBuilder, x, y, z, r=0.24, face="#f4efe2", rim="#5a4632"):
    mb.disc(v3(x, y, z), r, hex_rgb(rim), axis=(0, 0, 1), seg=22)
    mb.disc(v3(x, y, z + 0.02), r * 0.86, hex_rgb(face), axis=(0, 0, 1), seg=22)
    mb.box(v3(x, y + 0.06, z + 0.035), (0.028, r * 0.55, 0.02), hex_rgb("#26232b"))
    mb.box(v3(x + 0.06, y - 0.02, z + 0.035), (r * 0.55, 0.028, 0.02), hex_rgb("#26232b"))


def add_tree(mb: MeshBuilder, pos, scale=1.0, leaf="#3f7c3a", trunk="#6b4a2e"):
    x, y, z = pos
    mb.cylinder(v3(x, y, z), v3(x + 0.12 * scale, y + 2.0 * scale, z - 0.05 * scale),
                0.18 * scale, hex_rgb(trunk), seg=10)
    for k, (dx, dy, dz, r) in enumerate(((0, 2.55, 0, 1.15), (-0.75, 2.2, 0.2, 0.8),
                                         (0.8, 2.3, -0.15, 0.85), (0.1, 3.25, -0.1, 0.78),
                                         (-0.2, 2.1, -0.65, 0.72))):
        mb.ellipsoid(v3(x + dx * scale, y + dy * scale, z + dz * scale),
                     (r * scale, r * 0.82 * scale, r * scale),
                     hex_rgb(leaf) * (0.86 + 0.07 * (k % 3)), 14, 8)
    mb.contact_shadow(v3(x, 0.006, z), 1.2 * scale, 1.0 * scale, 0.42)


def build_office(mb: MeshBuilder):
    """Ruang rapat kantor pengiriman: meja, kursi, layar presentasi, pintu 2,1 m."""
    wall_top = hex_rgb("#efe3c8")
    wall_low = hex_rgb("#2f6f55")
    trim = hex_rgb("#7a4a2a")
    # lantai papan kayu
    _floor_grid(mb, -6.0, 6.0, -4.5, 5.0, 0.0, 0.42, hex_rgb("#9a6b3e"), hex_rgb("#8a5d34"), "row")
    # dinding belakang + wainscot
    mb.quad(v3(-6, 0, -3.4), v3(6, 0, -3.4), v3(6, 3.1, -3.4), v3(-6, 3.1, -3.4), wall_top)
    mb.quad(v3(-6, 0, -3.38), v3(6, 0, -3.38), v3(6, 1.05, -3.38), v3(-6, 1.05, -3.38), wall_low)
    mb.box(v3(0, 1.08, -3.37), (12.0, 0.07, 0.06), trim)
    # dinding samping kiri
    mb.quad(v3(-6, 0, 5), v3(-6, 0, -3.4), v3(-6, 3.1, -3.4), v3(-6, 3.1, 5), wall_top)
    mb.quad(v3(-5.98, 0, 5), v3(-5.98, 0, -3.4), v3(-5.98, 1.05, -3.4), v3(-5.98, 1.05, 5), wall_low)
    # pintu 2,1 m (bukti skala)
    mb.box(v3(4.4, 1.05, -3.36), (1.06, 2.10, 0.10), hex_rgb("#8a5a34"))
    mb.box(v3(4.4, 1.05, -3.30), (0.92, 2.02, 0.06), hex_rgb("#a06a3c"))
    mb.box(v3(4.82, 1.02, -3.25), (0.05, 0.16, 0.05), hex_rgb("#e0c060"))
    mb.box(v3(4.4, 2.14, -3.32), (1.16, 0.08, 0.12), trim)
    # jendela dengan langit pagi (emissive)
    for x in (-3.6, 1.6):
        mb.box(v3(x, 1.95, -3.36), (1.7, 1.25, 0.06), hex_rgb("#e9eef2"))
        mb.box(v3(x, 1.95, -3.32), (1.52, 1.08, 0.04), hex_rgb("#a9d4ef"), emissive=True)
        mb.box(v3(x, 1.95, -3.30), (0.05, 1.08, 0.03), hex_rgb("#f4f1e8"))
    # papan presentasi / layar: bingkai + layar gelap + judul/batang
    sx, sy, sz = -0.6, 1.95, -3.30
    mb.box(v3(sx, sy, sz), (2.55, 1.50, 0.08), hex_rgb("#2a2c33"))
    mb.box(v3(sx, sy, sz + 0.05), (2.38, 1.34, 0.03), hex_rgb("#16324a"), emissive=True)
    mb.box(v3(sx - 0.55, sy + 0.50, sz + 0.075), (1.05, 0.14, 0.02), hex_rgb("#ffd95e"), emissive=True)
    # grafik batang "380 paket" rendah + garis batas 750
    for k, h in enumerate((0.25, 0.30, 0.22, 0.27)):
        mb.box(v3(sx - 0.85 + k * 0.22, sy - 0.48 + h / 2, sz + 0.075), (0.13, h, 0.02),
               hex_rgb("#4fc3f7"), emissive=True)
    mb.box(v3(sx - 0.05, sy - 0.02, sz + 0.075), (0.95, 0.035, 0.02), hex_rgb("#ff6b6b"), emissive=True)
    for k in range(3):
        mb.box(v3(sx + 0.72, sy + 0.30 - k * 0.22, sz + 0.075), (0.62, 0.07, 0.02),
               hex_rgb("#cfe8ff"), emissive=True)
    # lampu langit-langit
    for x in (-2.2, 2.2):
        mb.box(v3(x, 3.05, -0.4), (1.5, 0.05, 0.5), hex_rgb("#fff7dd"), emissive=True)
    # meja rapat + kursi
    build_table(mb, (0.0, 0.0, 0.1), size=(2.7, 0.08, 1.15), height=0.76)
    chairs = [((0.0, 0, -1.02), 0.0), ((1.55, 0, 0.12), -math.pi / 2),
              ((-1.55, 0, 0.12), math.pi / 2), ((-0.9, 0, 0.82), math.pi),
              ((0.9, 0, 0.82), math.pi)]
    for (cpos, cyaw) in chairs:
        build_chair(mb, cpos, cyaw, seat_h=0.45)
    # buku kecil + laptop di meja + kertas, pulpen, tanaman, jam dinding
    build_laptop(mb, v3(-0.95, 0.76, 0.05), yaw=0.12, open_frac=1.0)
    for k, (px, pz, yaw) in enumerate(((0.45, 0.42, 0.2), (0.62, 0.34, -0.15), (-0.25, 0.48, 0.05))):
        mb.box(v3(px, 0.766, pz), (0.21, 0.006, 0.29), hex_rgb("#f4efe2"), rot=rot_y(yaw))
        mb.box(v3(px + 0.02, 0.770, pz + 0.03), (0.13, 0.004, 0.02), hex_rgb("#8a857c"), rot=rot_y(yaw))
    mb.cylinder(v3(-0.25, 0.772, 0.40), v3(-0.10, 0.772, 0.47), 0.012, hex_rgb("#2b3a55"), seg=8)
    add_plant(mb, (-5.1, 0, -2.7), 1.15)
    add_plant(mb, (5.2, 0, -2.5), 0.95)
    add_wall_clock(mb, 2.8, 2.45, -3.36, 0.25)
    for k in range(3):
        mb.box(v3(3.2 + k * 0.3, 1.85 + 0.04 * (k % 2), -3.36), (0.22, 0.30, 0.03),
               hex_rgb("#d9c9a8") if k % 2 == 0 else hex_rgb("#c9b48e"), rot=rot_y(0.03 * (k - 1)))
    return {
        "table": v3(0, 0.76, 0.1),
        "laptop": v3(-0.95, 0.76, 0.05),
        "book": v3(1.10, 0.76, 0.28),
        "seat_head": v3(0.0, 0.0, -1.02),
        "seat_dontol": v3(1.55, 0.0, 0.12),
        "stand_raka": v3(-1.65, 0.0, -0.55),
        "screen": v3(sx, sy, sz),
        "door": v3(4.4, 0.0, -3.36),
    }


def build_yard(mb: MeshBuilder):
    """Halaman rumah kampung sore: rumah, teras, karung padi, pagar 1,08-1,12 m."""
    # tanah halaman (rumput + jalur tanah)
    _floor_grid(mb, -8.0, 8.0, -6.0, 9.0, 0.0, 1.0, hex_rgb("#6f8a3f"), hex_rgb("#64803a"), "check")
    mb.quad(v3(-1.4, 0.01, 1.2), v3(1.8, 0.01, 1.2), v3(2.8, 0.01, 7.5), v3(-2.4, 0.01, 7.5),
            hex_rgb("#b58b56"))
    # rumah panggung sederhana
    wallc = hex_rgb("#d9b47a")
    roofc = hex_rgb("#7a3b2a")
    mb.box(v3(-2.6, 1.7, -3.6), (4.6, 3.0, 3.0), wallc)
    mb.box(v3(-2.6, 3.3, -3.6), (5.1, 0.30, 3.5), roofc)
    mb.box(v3(-2.6, 3.65, -3.6), (4.2, 0.30, 2.6), roofc * 1.08)
    # pintu rumah 2,1 m
    mb.box(v3(-1.2, 1.05, -2.08), (0.95, 2.10, 0.08), hex_rgb("#6b4226"))
    mb.box(v3(-1.2, 1.05, -2.03), (0.82, 2.00, 0.05), hex_rgb("#8a5a34"))
    mb.box(v3(-0.86, 1.02, -2.0), (0.05, 0.14, 0.05), hex_rgb("#e0c060"))
    # jendela
    mb.box(v3(-3.6, 1.75, -2.08), (1.0, 1.0, 0.08), hex_rgb("#e8eef2"))
    mb.box(v3(-3.6, 1.75, -2.03), (0.85, 0.85, 0.04), hex_rgb("#a9d4ef"), emissive=True)
    mb.box(v3(-3.6, 1.75, -2.0), (0.04, 0.85, 0.03), hex_rgb("#f4f1e8"))
    # teras panggung + tangga
    mb.box(v3(-2.6, 0.28, -1.3), (5.0, 0.55, 1.7), hex_rgb("#9a6b3e"))
    mb.box(v3(-2.6, 0.55, -1.3), (5.0, 0.06, 1.7), hex_rgb("#b58350"))
    for k in range(2):
        mb.box(v3(0.35, 0.14 + k * 0.18, -0.75 + k * 0.28), (0.9, 0.06, 0.3), hex_rgb("#8a5a34"))
    # bangku teras + meja kecil
    mb.box(v3(-3.4, 0.78, -1.35), (1.5, 0.10, 0.45), hex_rgb("#7a4a2a"))
    for dx in (-0.62, 0.62):
        mb.box(v3(-3.4 + dx, 0.58, -1.35), (0.10, 0.42, 0.40), hex_rgb("#6a3e22"))
    mb.box(v3(-1.75, 0.82, -1.20), (0.65, 0.07, 0.45), hex_rgb("#7a4a2a"))
    for dx in (-0.25, 0.25):
        for dz in (-0.16, 0.16):
            mb.box(v3(-1.75 + dx, 0.67, -1.20 + dz), (0.06, 0.30, 0.06), hex_rgb("#6a3e22"))
    # karung padi berjejer (6 karung)
    for k in range(6):
        x = 0.7 + k * 0.55
        z = 0.4 + 0.06 * (k % 2)
        c = hex_rgb("#d9c38e") if k % 2 == 0 else hex_rgb("#cfb77e")
        mb.ellipsoid(v3(x, 0.34, z), (0.29, 0.38, 0.25), c, 14, 8)
        mb.ellipsoid(v3(x, 0.72, z), (0.12, 0.10, 0.12), c * 0.9, 8, 5)
        mb.box(v3(x, 0.80, z), (0.09, 0.05, 0.09), hex_rgb("#8a6a3f"))
        mb.contact_shadow(v3(x, 0.006, z), 0.34, 0.28, 0.40)
    # pagar 1,10 m di sisi kanan (bukti skala)
    for k in range(9):
        x = -1.5 + k * 0.75
        mb.box(v3(x, 0.55, 3.0), (0.10, 1.10, 0.10), hex_rgb("#8a6a45"))
    for y in (0.42, 0.90):
        mb.box(v3(1.5, y, 3.0), (7.0, 0.08, 0.06), hex_rgb("#9a7850"))
    # pepohonan dan awan sore untuk kedalaman
    add_tree(mb, (-6.0, 0, -4.8), 1.25)
    add_tree(mb, (5.6, 0, -4.4), 1.05)
    add_tree(mb, (-5.2, 0, 5.6), 0.95)
    for (cx, cy, cz, sx, sy, sz) in ((-3.2, 5.4, -9.5, 1.9, 0.62, 1.0),
                                     (2.0, 6.2, -10.5, 2.4, 0.72, 1.1),
                                     (5.5, 5.0, -9.0, 1.6, 0.55, 0.9)):
        mb.ellipsoid(v3(cx, cy, cz), (sx, sy, sz), hex_rgb("#f6e3cf"), 14, 7,
                     emissive=True, no_fog=True)
    return {
        "door": v3(-1.2, 0.0, -2.08),
        "bench": v3(-3.4, 0.84, -1.35),
        "small_table": v3(-1.75, 0.86, -1.20),
        "sacks": [v3(0.7 + k * 0.55, 0.0, 0.4 + 0.06 * (k % 2)) for k in range(6)],
        "fence_center": v3(1.5, 0.0, 3.0),
        "stand_darma": v3(2.9, 0.0, 1.0),
        "stand_kecil": v3(0.2, 0.0, 1.35),
        "stand_ibu": v3(-2.4, 0.0, 0.2),
    }


def build_counter(mb: MeshBuilder):
    """Agen pengiriman Sukamaju: loket, rak paket, papan nama, meja kerja."""
    _floor_grid(mb, -6.0, 6.0, -5.0, 6.0, 0.0, 0.55, hex_rgb("#c9c2b2"), hex_rgb("#bcb5a4"), "check")
    wallc = hex_rgb("#e6d8b8")
    lowc = hex_rgb("#2f6f55")
    mb.quad(v3(-6, 0, -3.2), v3(6, 0, -3.2), v3(6, 3.2, -3.2), v3(-6, 3.2, -3.2), wallc)
    mb.quad(v3(-6, 0, -3.18), v3(6, 0, -3.18), v3(6, 1.15, -3.18), v3(-6, 1.15, -3.18), lowc)
    mb.quad(v3(-6, 0, 6), v3(-6, 0, -3.2), v3(-6, 3.2, -3.2), v3(-6, 3.2, 6), wallc)
    mb.quad(v3(6, 0, -3.2), v3(6, 0, 6), v3(6, 3.2, 6), v3(6, 3.2, -3.2), wallc)
    # papan nama merah "AGEN SUKAMAJU" (huruf sebagai relief terang)
    mb.box(v3(-0.4, 2.55, -3.12), (3.2, 0.62, 0.10), hex_rgb("#b8322a"))
    mb.box(v3(-0.4, 2.55, -3.06), (3.05, 0.48, 0.03), hex_rgb("#cf3b31"))
    for k in range(11):
        x = -1.65 + k * 0.25
        w = 0.14 if k in (3, 9) else 0.17
        mb.box(v3(x, 2.55, -3.03), (w, 0.24, 0.02), hex_rgb("#fff6e0"), emissive=True)
    # pintu gudang 2,1 m
    mb.box(v3(4.5, 1.08, -3.14), (1.1, 2.10, 0.10), hex_rgb("#7a4a2a"))
    mb.box(v3(4.5, 1.08, -3.08), (0.96, 2.00, 0.06), hex_rgb("#9a6b3e"))
    mb.box(v3(4.92, 1.02, -3.03), (0.05, 0.16, 0.05), hex_rgb("#e0c060"))
    # loket utama
    mb.box(v3(0.4, 0.56, -0.85), (2.9, 1.10, 0.72), hex_rgb("#8a5a34"))
    mb.box(v3(0.4, 1.12, -0.85), (3.05, 0.08, 0.86), hex_rgb("#b58350"))
    mb.box(v3(0.4, 0.60, -0.48), (2.7, 0.55, 0.04), hex_rgb("#a06a3c"))
    # meja kerja kiri (tempat buku catatan & laptop)
    build_table(mb, (-2.9, 0.0, -1.4), size=(1.5, 0.07, 0.8), height=0.76)
    build_laptop(mb, v3(-2.65, 0.76, -1.35), yaw=0.15, open_frac=1.0)
    # rak paket kiri-belakang dan kanan
    build_shelf(mb, v3(-4.6, 0.0, -2.2), yaw=math.pi / 2, w=1.8, h=2.1, d=0.45, rows=4)
    build_shelf(mb, v3(3.2, 0.0, -2.45), yaw=0.0, w=1.9, h=2.1, d=0.45, rows=4)
    # meja packing kanan dengan paket + label
    build_table(mb, (2.3, 0.0, 0.1), size=(1.1, 0.07, 0.75), height=0.78, color="#9a6b3e")
    # detail dinding & lantai: jam, poster, tumpukan paket siap kirim
    add_wall_clock(mb, -3.2, 2.55, -3.14, 0.24)
    for k in range(2):
        mb.box(v3(1.2 + k * 0.5, 1.95, -3.15), (0.36, 0.50, 0.03), hex_rgb("#f1e7cc"))
        mb.box(v3(1.2 + k * 0.5, 2.03, -3.12), (0.26, 0.10, 0.02), hex_rgb("#b8322a"))
        for j in range(3):
            mb.box(v3(1.2 + k * 0.5, 1.92 - j * 0.07, -3.12), (0.24, 0.025, 0.02), hex_rgb("#7a7168"))
    for k, (px, pz, sz2) in enumerate(((-1.6, 0.9, 0.34), (-1.25, 1.05, 0.28), (3.6, 0.6, 0.32))):
        mb.box(v3(px, sz2 / 2, pz), (0.42, sz2, 0.36),
               hex_rgb(("#c8a165", "#b98b52", "#d4b37a")[k]), rot=rot_y(0.2 * k))
        mb.box(v3(px, sz2 + 0.01, pz), (0.40, 0.02, 0.06), hex_rgb("#d9c39a"), rot=rot_y(0.2 * k))
        mb.contact_shadow(v3(px, 0.006, pz), 0.34, 0.30, 0.42)
    # lampu gantung
    for x in (-2.2, 0.4, 2.6):
        mb.cylinder(v3(x, 3.2, -0.8), v3(x, 2.75, -0.8), 0.015, hex_rgb("#333333"), seg=6)
        mb.ellipsoid(v3(x, 2.72, -0.8), (0.22, 0.10, 0.22), hex_rgb("#fff3c4"), 12, 6, emissive=True)
    return {
        "counter": v3(0.4, 1.16, -0.85),
        "counter_front": v3(0.4, 0.0, -0.30),
        "work_table": v3(-2.9, 0.76, -1.4),
        "laptop": v3(-2.65, 0.76, -1.35),
        "pack_table": v3(2.3, 0.78, 0.1),
        "shelf_left": v3(-4.6, 0.0, -2.2),
        "shelf_right": v3(3.2, 0.0, -2.45),
        "door": v3(4.5, 0.0, -3.14),
        "sign": v3(-0.4, 2.55, -3.12),
        "stand_left": v3(0.0, 0.0, 0.2),
        "stand_right": v3(1.0, 0.0, 0.25),
    }
