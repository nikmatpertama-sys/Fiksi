"""Definisi karakter 3D orisinal dari SCRIPT.md Dontol (rebuild visual).

Setiap karakter adalah mesh volumetrik (kepala, wajah, rambut, torso, lengan,
tangan, panggul, paha, lutut, betis, kaki, aksesori) yang dibangun ulang tiap
frame dari rig skeletal. Tidak ada kartu billboard atau tekstur depan datar:
fitur wajah menempel pada rotasi kepala 3D.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from engine3d import MeshBuilder, hex_rgb, rot_x, rot_y, rot_z, v3
from rig import Pose, Rig, Skeleton, solve_skeleton


@dataclass
class Character:
    name: str
    rig: Rig
    skin: str
    shirt: str
    pants: str
    shoes: str
    hair: str
    hair_style: str = "short"   # short | long | bun | cap
    glasses: bool = False
    accent: str = "#ffffff"     # kerah/aksesori
    pocket_book: bool = False


CHARS = {
    "dontol": Character("Dontol", Rig(1.68), "#c98a45", "#0e7f76", "#233247",
                        "#2a211c", "#1f1b1a", "short", False, "#f0e6c8", True),
    "nadia": Character("Nadia", Rig(1.60), "#b97a44", "#6b3fb5", "#2a2440",
                       "#1d1a1f", "#15131a", "long", True, "#ead9ff"),
    "raka": Character("Raka", Rig(1.75), "#d09a66", "#2f5fa8", "#1f2b3d",
                      "#31241c", "#3a2a1e", "short", False, "#dbe7ff"),
    "bu_sari": Character("Bu Sari", Rig(1.58), "#dbaa80", "#8c2f39", "#3a2530",
                         "#2b1f1d", "#3b3230", "bun", True, "#ffe3d9"),
    "dimas": Character("Dimas", Rig(1.72), "#c68a4c", "#2f8f4e", "#2c3a2d",
                       "#2a221d", "#241f1c", "cap", False, "#fff3c4"),
    "pak_darma": Character("Pak Darma", Rig(1.66), "#b87a3f", "#8a6a3f", "#3d3226",
                           "#2b221b", "#55504a", "short", False, "#e9dcc0"),
}


def _local_to_world(head, head_rot, p):
    return head + head_rot @ np.asarray(p, float)


def build_character(mb: MeshBuilder, ch: Character, pose: Pose,
                    shadow: bool = True, detail: bool = True) -> Skeleton:
    """Bangun mesh karakter ke MeshBuilder; kembalikan Skeleton (posisi sendi)."""
    sk = solve_skeleton(ch.rig, pose)
    s = ch.rig.s
    R_face = sk.head_rot
    head = sk.head
    R_head = ch.rig.head_r * s

    skin = hex_rgb(ch.skin)
    shirt = hex_rgb(ch.shirt)
    pants = hex_rgb(ch.pants)
    shoes = hex_rgb(ch.shoes)
    hairc = hex_rgb(ch.hair)
    acc = hex_rgb(ch.accent)
    dark = hex_rgb("#1c1a1f")

    # ------------------------------------------------------------ kaki
    for ankle, foot, knee, hip in ((sk.ankle_l, sk.foot_l, sk.knee_l, sk.hip_l),
                                   (sk.ankle_r, sk.foot_r, sk.knee_r, sk.hip_r)):
        mb.capsule(ankle, knee, 0.050 * s, 0.060 * s, pants, seg=8)
        mb.capsule(knee, hip, 0.064 * s, 0.075 * s, pants, seg=8)
        mb.ellipsoid(ankle, (0.062 * s, 0.060 * s, 0.060 * s), pants, 8, 5)
        mb.ellipsoid(foot + v3(0, 0.005 * s, 0), (0.070 * s, 0.048 * s, 0.135 * s),
                     shoes, 10, 6, rot=rot_y(sk.yaw))
        # sol sepatu lebih terang
        mb.ellipsoid(foot + v3(0, -0.030 * s, 0), (0.072 * s, 0.018 * s, 0.138 * s),
                     hex_rgb("#d9d2c4") * 0.85, 10, 4, rot=rot_y(sk.yaw))

    # ------------------------------------------------------------ panggul & torso
    mb.ellipsoid(sk.pelvis, (0.165 * s, 0.13 * s, 0.125 * s), pants, 12, 7)
    mb.ellipsoid(sk.pelvis + v3(0, 0.10 * s, 0), (0.170 * s, 0.10 * s, 0.130 * s), pants, 12, 6)
    mb.capsule(sk.pelvis + v3(0, 0.10 * s, 0), sk.chest, 0.150 * s, 0.185 * s, shirt, seg=14)
    mb.ellipsoid(sk.chest + v3(0, -0.015 * s, 0), (0.205 * s, 0.155 * s, 0.135 * s),
                 shirt, 14, 8, rot=rot_y(sk.yaw))
    # sabuk
    mb.ellipsoid(sk.pelvis + v3(0, 0.08 * s, 0), (0.168 * s, 0.030 * s, 0.128 * s),
                 hex_rgb("#3b2c1e"), 12, 5)
    # kerah kemeja
    mb.ellipsoid(sk.neck + v3(0, -0.035 * s, 0), (0.095 * s, 0.040 * s, 0.085 * s),
                 acc, 10, 5)
    mb.capsule(sk.chest + v3(0, 0.09 * s, 0), sk.neck, 0.060 * s, 0.052 * s, skin, seg=10)
    # kancing & saku
    if detail:
        for k in (0.28, 0.45, 0.62):
            p = sk.chest + (sk.pelvis - sk.chest) * k + sk.forward * 0.125 * s
            mb.ellipsoid(p, (0.017 * s, 0.017 * s, 0.012 * s), acc * 0.92, 6, 4)
        if ch.pocket_book:
            p = sk.chest + sk.forward * 0.128 * s + sk.right * 0.085 * s + v3(0, -0.06 * s, 0)
            mb.box(p, (0.085 * s, 0.075 * s, 0.012 * s), shirt * 0.82,
                   rot=rot_y(sk.yaw) @ rot_z(0.08))

    # ------------------------------------------------------------ lengan & tangan
    for shoulder, elbow, wrist, side in ((sk.shoulder_l, sk.elbow_l, sk.wrist_l, -1),
                                         (sk.shoulder_r, sk.elbow_r, sk.wrist_r, +1)):
        mb.ellipsoid(shoulder, (0.075 * s, 0.072 * s, 0.075 * s), shirt, 10, 6)
        mb.capsule(shoulder, elbow, 0.058 * s, 0.050 * s, shirt, seg=10)
        mb.ellipsoid(elbow, (0.052 * s, 0.052 * s, 0.052 * s), shirt, 8, 5)
        # ujung lengan baju (cuff) lalu lengan bawah kulit
        cuff = elbow + (wrist - elbow) * 0.12
        mb.ellipsoid(cuff, (0.057 * s, 0.057 * s, 0.057 * s), shirt * 0.86, 8, 5)
        mb.capsule(elbow, wrist, 0.045 * s, 0.038 * s, skin, seg=9)
        handdir = wrist - elbow
        handdir = handdir / max(1e-9, float(np.linalg.norm(handdir)))
        palm = wrist + handdir * 0.045 * s
        mb.ellipsoid(palm, (0.058 * s, 0.060 * s, 0.058 * s), skin, 10, 6)
        # ibu jari sederhana (menempel pada sumbu grip)
        thumb_base = palm + sk.right * side * (-0.035 * s) + sk.forward * 0.02 * s
        mb.capsule(thumb_base, thumb_base + sk.forward * 0.045 * s + v3(0, 0.02 * s, 0),
                   0.020 * s, 0.016 * s, skin, seg=6)

    # ------------------------------------------------------------ kepala
    mb.ellipsoid(head, (R_head, R_head * 0.98, R_head * 0.95), skin, 18, 12, rot=R_face)
    # telinga
    for sx in (-1, 1):
        ear = _local_to_world(head, R_face, (sx * R_head * 0.97, -0.005 * s, 0))
        mb.ellipsoid(ear, (0.035 * s, 0.050 * s, 0.030 * s), skin * 0.97, 8, 5, rot=R_face)

    # ------------------------------------------------------------ rambut / penutup kepala
    if ch.hair_style in ("short", "long", "bun"):
        cap = _local_to_world(head, R_face, (0, R_head * 0.36, -R_head * 0.13))
        mb.ellipsoid(cap, (R_head * 1.03, R_head * 0.84, R_head * 1.00), hairc, 16, 10, rot=R_face)
        # poni kecil di dahi
        fringe = _local_to_world(head, R_face, (0, R_head * 0.64, R_head * 0.55))
        mb.ellipsoid(fringe, (R_head * 0.70, R_head * 0.20, R_head * 0.30), hairc, 12, 6, rot=R_face)
    if ch.hair_style == "long":
        top = _local_to_world(head, R_face, (0, -R_head * 0.35, -R_head * 0.55))
        bot = sk.chest + sk.forward * (-0.10 * s) + v3(0, -0.02 * s, 0)
        mb.capsule(top, bot, 0.165 * s, 0.190 * s, hairc, seg=12)
        for sx in (-1, 1):
            p0 = _local_to_world(head, R_face, (sx * R_head * 0.82, -R_head * 0.45, -R_head * 0.05))
            p1 = sk.chest + sk.forward * (-0.02 * s) + sk.right * sx * 0.15 * s + v3(0, -0.06 * s, 0)
            mb.capsule(p0, p1, 0.060 * s, 0.050 * s, hairc, seg=8)
    if ch.hair_style == "bun":
        bun = _local_to_world(head, R_face, (0, R_head * 0.78, -R_head * 0.80))
        mb.ellipsoid(bun, (R_head * 0.44, R_head * 0.40, R_head * 0.44), hairc, 10, 6, rot=R_face)
    if ch.hair_style == "cap":
        # topi kerja agen (Darma/Dimas): mahkota + lidah topi
        crown = _local_to_world(head, R_face, (0, R_head * 0.66, 0))
        mb.ellipsoid(crown, (R_head * 1.08, R_head * 0.42, R_head * 1.06), hex_rgb("#c8442e"), 14, 7, rot=R_face)
        brim = _local_to_world(head, R_face, (0, R_head * 0.58, R_head * 0.92))
        mb.ellipsoid(brim, (R_head * 0.72, R_head * 0.060, R_head * 0.48), hex_rgb("#b03a26"), 12, 5, rot=R_face)
        cap_band = _local_to_world(head, R_face, (0, R_head * 0.48, R_head * 0.10))
        mb.ellipsoid(cap_band, (R_head * 1.09, R_head * 0.12, R_head * 1.07), hex_rgb("#f2e6c8"), 14, 5, rot=R_face)

    # ------------------------------------------------------------ wajah (mengikuti rotasi kepala)
    ex = 0.078 * s
    ey = 0.035 * s
    ez = R_head * 0.855
    for sx in (-1, 1):
        eye_c = _local_to_world(head, R_face, (sx * ex, ey, ez))
        mb.ellipsoid(eye_c, (0.038 * s, 0.050 * s, 0.030 * s),
                     hex_rgb("#f7f3ea"), 10, 6, rot=R_face)
        look = _local_to_world(head, R_face,
                               (sx * ex + pose.look_x * 0.018 * s,
                                ey + pose.look_y * 0.018 * s, ez + 0.024 * s))
        mb.ellipsoid(look, (0.019 * s, 0.024 * s, 0.014 * s), dark, 8, 5, rot=R_face)
        glint = _local_to_world(head, R_face,
                                (sx * ex + pose.look_x * 0.018 * s + 0.011 * s,
                                 ey + pose.look_y * 0.018 * s + 0.015 * s, ez + 0.033 * s))
        mb.ellipsoid(glint, (0.006 * s, 0.007 * s, 0.005 * s), hex_rgb("#ffffff"), 6, 4, rot=R_face)
        if pose.blink > 0.05:
            lid_c = _local_to_world(head, R_face, (sx * ex, ey + 0.025 * s * (1 - pose.blink), ez + 0.012 * s))
            mb.ellipsoid(lid_c, (0.042 * s, 0.052 * s * pose.blink, 0.034 * s), skin, 10, 5, rot=R_face)
        # alis
        brow_y = ey + 0.085 * s + pose.brow * 0.035 * s
        tilt = rot_z(-sx * 0.14)
        brow_c = _local_to_world(head, R_face, (sx * ex, brow_y, R_head * 0.92))
        mb.box(brow_c, (0.078 * s, 0.017 * s, 0.024 * s), hairc * 0.75, rot=R_face @ tilt)
        # pipi hangat
        cheek = _local_to_world(head, R_face, (sx * 0.125 * s, -0.06 * s, R_head * 0.78))
        mb.ellipsoid(cheek, (0.040 * s, 0.028 * s, 0.030 * s), skin * 1.06, 8, 5, rot=R_face)

    # hidung
    nose = _local_to_world(head, R_face, (0, -0.02 * s, R_head * 0.955))
    mb.ellipsoid(nose, (0.030 * s, 0.040 * s, 0.040 * s), skin * 0.95, 9, 6, rot=R_face)

    # mulut
    mo = max(0.0, min(1.0, pose.mouth_open))
    mouth_c = _local_to_world(head, R_face, (0, -0.090 * s, R_head * 0.905))
    mb.ellipsoid(mouth_c, ((0.050 + 0.022 * mo) * s, (0.011 + 0.052 * mo) * s, 0.024 * s),
                 hex_rgb("#5a2320"), 12, 6, rot=R_face)
    if mo > 0.25:
        teeth = _local_to_world(head, R_face, (0, -0.078 * s, R_head * 0.915))
        mb.ellipsoid(teeth, (0.036 * s, 0.012 * s, 0.014 * s), hex_rgb("#f4f0e4"), 8, 4, rot=R_face)
    if mo < 0.15:
        # garis senyum tipis
        for sx in (-1, 1):
            p = _local_to_world(head, R_face, (sx * 0.062 * s, -0.072 * s, R_head * 0.90))
            mb.ellipsoid(p, (0.020 * s, 0.008 * s, 0.012 * s), skin * 0.72, 6, 4, rot=R_face)

    if ch.glasses:
        frame = hex_rgb("#23202b")
        gz = R_head * 0.99
        for sx in (-1, 1):
            cx = sx * ex
            for dy, hh in ((0.048 * s, 0.012 * s), (-0.030 * s, 0.012 * s)):
                c = _local_to_world(head, R_face, (cx, ey + dy, gz))
                mb.box(c, (0.105 * s, hh, 0.016 * s), frame, rot=R_face)
            for dx in (-0.052 * s, 0.052 * s):
                c = _local_to_world(head, R_face, (cx + dx, ey + 0.009 * s, gz))
                mb.box(c, (0.012 * s, 0.085 * s, 0.016 * s), frame, rot=R_face)
        bridge = _local_to_world(head, R_face, (0, ey + 0.030 * s, gz + 0.004))
        mb.box(bridge, (0.055 * s, 0.012 * s, 0.014 * s), frame, rot=R_face)
        for sx in (-1, 1):
            arm = _local_to_world(head, R_face, (sx * R_head * 0.96, ey + 0.038 * s, R_head * 0.55))
            mb.capsule(arm, _local_to_world(head, R_face, (sx * R_head * 0.99, ey + 0.02 * s, 0)),
                       0.010 * s, 0.010 * s, frame, seg=6)

    if shadow:
        gy = 0.006
        mb.contact_shadow(v3(sk.pelvis[0], gy, sk.pelvis[2]), 0.36 * s, 0.30 * s, 0.52)
    return sk


def hand_anchor(sk: Skeleton, side: str, rig: Rig, forward_off: float = 0.055) -> np.ndarray:
    """Titik grip palm (dunia) untuk menempelkan prop ke tangan."""
    if side == "l":
        wrist, elbow = sk.wrist_l, sk.elbow_l
    else:
        wrist, elbow = sk.wrist_r, sk.elbow_r
    d = wrist - elbow
    d = d / max(1e-9, float(np.linalg.norm(d)))
    return wrist + d * (forward_off * rig.s)


def head_anchor(sk: Skeleton) -> np.ndarray:
    return sk.head
