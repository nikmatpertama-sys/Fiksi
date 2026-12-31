"""Rig skeletal hierarkis + IK dua-bone untuk karakter volumetrik."""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

from engine3d import norm, rot_x, rot_y, rot_z, v3


@dataclass
class Rig:
    """Proporsi dasar (meter) untuk tinggi 1.68 m; diskalakan per karakter."""

    height: float = 1.68
    shoulder_w: float = 0.21
    hip_w: float = 0.09
    ankle_y: float = 0.07
    knee_y: float = 0.48
    hip_y: float = 0.88
    chest_y: float = 1.28
    neck_y: float = 1.40
    head_r: float = 0.20

    @property
    def s(self) -> float:
        return self.height / 1.68

    @property
    def l_upper_arm(self) -> float:
        return 0.28 * self.s

    @property
    def l_forearm(self) -> float:
        return 0.26 * self.s

    @property
    def l_thigh(self) -> float:
        return (self.hip_y - self.knee_y) * self.s

    @property
    def l_shin(self) -> float:
        return (self.knee_y - self.ankle_y) * self.s


def two_bone_ik(root, target, l1, l2, pole):
    """Kembalikan posisi sendi tengah (siku/lutut) untuk IK dua-bone."""
    root = np.asarray(root, float)
    target = np.asarray(target, float)
    dvec = target - root
    d = float(np.linalg.norm(dvec))
    dmax = (l1 + l2) * 0.999
    dmin = abs(l1 - l2) + 1e-3
    if d < 1e-6:
        dvec, d = v3(0, -1, 0), 1e-3
    dirv = dvec / max(d, 1e-9)
    d = max(dmin, min(dmax, d))
    a = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    h = math.sqrt(max(l1 * l1 - a * a, 0.0))
    pole = np.asarray(pole, float)
    perp = pole - dirv * float(np.dot(pole, dirv))
    if float(np.linalg.norm(perp)) < 1e-6:
        perp = np.cross(dirv, v3(1, 0, 0))
    perp = norm(perp)
    mid = root + dirv * a + perp * h
    eff_target = root + dirv * d
    return mid, eff_target


@dataclass
class Pose:
    pos: np.ndarray = field(default_factory=lambda: v3(0, 0, 0))
    yaw: float = 0.0
    crouch: float = 0.0
    lean: float = 0.0
    torso_twist: float = 0.0
    head_yaw: float = 0.0
    head_pitch: float = 0.0
    sit: bool = False
    seat_y: float = 0.46
    walk_phase: float | None = None
    stride: float = 0.26
    hand_l: np.ndarray | None = None
    hand_r: np.ndarray | None = None
    elbow_pole_l: np.ndarray | None = None
    elbow_pole_r: np.ndarray | None = None
    foot_l: np.ndarray | None = None
    foot_r: np.ndarray | None = None
    mouth_open: float = 0.0
    brow: float = 0.0
    look_x: float = 0.0
    look_y: float = 0.0
    blink: float = 0.0
    arm_swing: float = 0.0


@dataclass
class Skeleton:
    pelvis: np.ndarray
    chest: np.ndarray
    neck: np.ndarray
    head: np.ndarray
    head_rot: np.ndarray
    shoulder_l: np.ndarray
    shoulder_r: np.ndarray
    elbow_l: np.ndarray
    elbow_r: np.ndarray
    wrist_l: np.ndarray
    wrist_r: np.ndarray
    hip_l: np.ndarray
    hip_r: np.ndarray
    knee_l: np.ndarray
    knee_r: np.ndarray
    ankle_l: np.ndarray
    ankle_r: np.ndarray
    foot_l: np.ndarray
    foot_r: np.ndarray
    forward: np.ndarray
    right: np.ndarray
    yaw: float


def solve_skeleton(rig: Rig, pose: Pose) -> Skeleton:
    s = rig.s
    yaw = pose.yaw
    R = rot_y(yaw)
    fwd = R @ v3(0, 0, 1)
    right = R @ v3(1, 0, 0)
    base = np.asarray(pose.pos, float)

    if pose.sit:
        pelvis_local = v3(0, pose.seat_y + 0.07 * s, 0)
    else:
        pelvis_local = v3(0, rig.hip_y * s - pose.crouch, 0)
    if pose.walk_phase is not None:
        th = 2 * math.pi * pose.walk_phase
        pelvis_local[1] += 0.018 * s * abs(math.sin(th * 2)) - 0.01 * s
    pelvis = base + R @ pelvis_local

    torso_len = (rig.chest_y - rig.hip_y) * s
    chest_local = pelvis_local + rot_y(pose.torso_twist) @ v3(0, torso_len, pose.lean * 0.22 * s)
    chest = base + R @ chest_local
    neck_local = chest_local + rot_y(pose.torso_twist) @ v3(0, (rig.neck_y - rig.chest_y) * s, pose.lean * 0.06 * s)
    neck = base + R @ neck_local
    head_rot = rot_y(yaw + pose.head_yaw + pose.torso_twist * 0.5) @ rot_z(pose.lean * 0.25) @ rot_x(pose.head_pitch)
    head = neck + head_rot @ v3(0, rig.head_r * 0.92, 0)

    sh_off = rig.shoulder_w * s
    chest_off = rig.shoulder_w * s
    shoulder_l = chest + R @ rot_y(pose.torso_twist) @ v3(-sh_off, 0.02 * s, 0)
    shoulder_r = chest + R @ rot_y(pose.torso_twist) @ v3(+sh_off, 0.02 * s, 0)

    # --- tangan: target IK atau pose menggantung / ayun -------------------
    def arm_target(side: int):
        sx = -1 if side < 0 else 1
        if side < 0 and pose.hand_l is not None:
            return np.asarray(pose.hand_l, float)
        if side > 0 and pose.hand_r is not None:
            return np.asarray(pose.hand_r, float)
        hang = base + R @ v3(sx * (rig.shoulder_w + 0.11) * s,
                             rig.hip_y * s - 0.04 * s,
                             0.05 * s)
        if pose.walk_phase is not None:
            th = 2 * math.pi * pose.walk_phase
            swing = pose.stride * 1.15 * math.sin(th) * (-sx)
            hang = hang + fwd * swing + v3(0, 0.04 * s * abs(math.sin(th)), 0)
        elif pose.sit:
            hang = base + R @ v3(sx * (rig.shoulder_w + 0.06) * s,
                                 pose.seat_y * 0.72, 0.26 * s)
        elif abs(pose.arm_swing) > 1e-4 or abs(pose.torso_twist) > 1e-4 or pose.mouth_open > 0.05:
            # gestur bicara ringan: lengan bawah terangkat sedikit
            hang = base + R @ v3(sx * (rig.shoulder_w + 0.09) * s,
                                 rig.hip_y * s + 0.02 * s + 0.06 * pose.arm_swing,
                                 0.16 * s + 0.10 * pose.arm_swing)
        return hang

    def leg_target(side: int):
        sx = -1 if side < 0 else 1
        if side < 0 and pose.foot_l is not None:
            return np.asarray(pose.foot_l, float)
        if side > 0 and pose.foot_r is not None:
            return np.asarray(pose.foot_r, float)
        ank = rig.ankle_y * s
        if pose.sit:
            return base + R @ v3(sx * rig.hip_w * 1.15 * s, ank, 0.34 * s)
        if pose.walk_phase is not None:
            th = 2 * math.pi * pose.walk_phase
            if side < 0:
                z = pose.stride * math.sin(th)
                lift = max(0.0, math.cos(th)) * 0.11 * s
            else:
                z = -pose.stride * math.sin(th)
                lift = max(0.0, -math.cos(th)) * 0.11 * s
            return base + R @ v3(sx * rig.hip_w * 1.25 * s, ank + lift, z)
        return base + R @ v3(sx * rig.hip_w * 1.25 * s, ank, 0.0)

    pole_arm_l = pose.elbow_pole_l if pose.elbow_pole_l is not None else (R @ v3(-0.6, -0.2, -0.6))
    pole_arm_r = pose.elbow_pole_r if pose.elbow_pole_r is not None else (R @ v3(0.6, -0.2, -0.6))
    tl = arm_target(-1)
    tr = arm_target(+1)
    el_l, wr_l = two_bone_ik(shoulder_l, tl, rig.l_upper_arm * s, rig.l_forearm * s, pole_arm_l)
    el_r, wr_r = two_bone_ik(shoulder_r, tr, rig.l_upper_arm * s, rig.l_forearm * s, pole_arm_r)

    hip_l = pelvis + R @ v3(-rig.hip_w * s, 0, 0)
    hip_r = pelvis + R @ v3(+rig.hip_w * s, 0, 0)
    fl = leg_target(-1)
    fr = leg_target(+1)
    # lutut menekuk ke depan (arah hadap) saat duduk/jalan
    kn_l, an_l = two_bone_ik(hip_l, fl, rig.l_thigh * s, rig.l_shin * s, fwd + v3(0, 0.3, 0))
    kn_r, an_r = two_bone_ik(hip_r, fr, rig.l_thigh * s, rig.l_shin * s, fwd + v3(0, 0.3, 0))

    return Skeleton(
        pelvis=pelvis, chest=chest, neck=neck, head=head, head_rot=head_rot,
        shoulder_l=shoulder_l, shoulder_r=shoulder_r,
        elbow_l=el_l, elbow_r=el_r, wrist_l=wr_l, wrist_r=wr_r,
        hip_l=hip_l, hip_r=hip_r, knee_l=kn_l, knee_r=kn_r,
        ankle_l=an_l, ankle_r=an_r, foot_l=an_l + fwd * 0.05 * s + v3(0, -rig.ankle_y * s + 0.035 * s, 0),
        foot_r=an_r + fwd * 0.05 * s + v3(0, -rig.ankle_y * s + 0.035 * s, 0),
        forward=fwd, right=right, yaw=yaw,
    )
