"""Engine 3D volumetrik minimal untuk proof visual Fiksi (Rick Clips rebuild).

Rasterizer perangkat lunak murni (NumPy + Pillow): mesh segitiga 3D, z-buffer,
Lambert + ambient + rim, kabut jarak, kamera perspektif look-at, dan bayangan
kontak planar. Tidak ada billboard/sprite 2D: semua karakter, prop, dan set
adalah geometri tiga dimensi ber-volume yang ditransformasi di ruang dunia.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np
from PIL import Image

# ------------------------------------------------------------------ helpers


def v3(x=0.0, y=0.0, z=0.0) -> np.ndarray:
    return np.array([x, y, z], dtype=np.float64)


def norm(v: np.ndarray) -> np.ndarray:
    n = float(np.linalg.norm(v))
    return v / n if n > 1e-9 else v


def rot_x(a: float) -> np.ndarray:
    c, s = math.cos(a), math.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]], dtype=np.float64)


def rot_y(a: float) -> np.ndarray:
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]], dtype=np.float64)


def rot_z(a: float) -> np.ndarray:
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], dtype=np.float64)


def hex_rgb(h: str) -> np.ndarray:
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float64) / 255.0


def smooth(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return a + (b - a) * t


# --------------------------------------------------------------- mesh builder


@dataclass
class MeshBuilder:
    """Kumpulan segitiga dunia + warna per segitiga (flat shading)."""

    tris: list = field(default_factory=list)
    cols: list = field(default_factory=list)
    emissive: list = field(default_factory=list)
    no_fog: list = field(default_factory=list)

    def tri(self, a, b, c, color, emissive=False, no_fog=False):
        self.tris.append((np.asarray(a, float), np.asarray(b, float), np.asarray(c, float)))
        self.cols.append(np.asarray(color, float))
        self.emissive.append(1.0 if emissive else 0.0)
        self.no_fog.append(1.0 if no_fog else 0.0)

    def quad(self, a, b, c, d, color, **kw):
        self.tri(a, b, c, color, **kw)
        self.tri(a, c, d, color, **kw)

    def add(self, other: "MeshBuilder", offset=None):
        """Gabungkan mesh lain; offset opsional (vektor dunia)."""
        off = v3() if offset is None else np.asarray(offset, float)
        self.tris.extend((a + off, b + off, c + off) for a, b, c in other.tris)
        self.cols.extend(other.cols)
        self.emissive.extend(other.emissive)
        self.no_fog.extend(other.no_fog)

    # --- primitives -------------------------------------------------------
    def ellipsoid(self, center, radii, color, seg_u=14, seg_v=9, rot=None,
                  emissive=False, no_fog=False):
        c = np.asarray(center, float)
        rx, ry, rz = radii if hasattr(radii, "__len__") else (radii, radii, radii)
        R = np.eye(3) if rot is None else rot
        pts = []
        for j in range(seg_v + 1):
            phi = math.pi * j / seg_v
            row = []
            for i in range(seg_u + 1):
                th = 2 * math.pi * i / seg_u
                p = v3(rx * math.sin(phi) * math.cos(th),
                       ry * math.cos(phi),
                       rz * math.sin(phi) * math.sin(th))
                row.append(c + R @ p)
            pts.append(row)
        for j in range(seg_v):
            for i in range(seg_u):
                a, b = pts[j][i], pts[j][i + 1]
                d, e = pts[j + 1][i], pts[j + 1][i + 1]
                self.tri(a, b, e, color, emissive, no_fog)
                self.tri(a, e, d, color, emissive, no_fog)

    def capsule(self, p0, p1, r0, r1, color, seg=10, emissive=False, no_fog=False):
        p0 = np.asarray(p0, float)
        p1 = np.asarray(p1, float)
        axis = p1 - p0
        L = float(np.linalg.norm(axis))
        if L < 1e-6:
            self.ellipsoid(p0, (r0, r0, r0), color, 8, 6, emissive=emissive, no_fog=no_fog)
            return
        ez = axis / L
        ref = v3(0, 1, 0) if abs(ez[1]) < 0.9 else v3(1, 0, 0)
        ex = norm(np.cross(ref, ez))
        ey = np.cross(ez, ex)
        rings = []
        for k, (p, r) in enumerate(((p0, r0), (p1, r1))):
            ring = []
            for i in range(seg):
                th = 2 * math.pi * i / seg
                ring.append(p + r * (math.cos(th) * ex + math.sin(th) * ey))
            rings.append(ring)
        for i in range(seg):
            a, b = rings[0][i], rings[0][(i + 1) % seg]
            c, d = rings[1][(i + 1) % seg], rings[1][i]
            self.quad(a, b, c, d, color, emissive=emissive, no_fog=no_fog)
        # tutup ujung dengan bola pipih agar tidak berlubang
        self.ellipsoid(p0, (r0, r0, r0), color, seg, 5, emissive=emissive, no_fog=no_fog)
        self.ellipsoid(p1, (r1, r1, r1), color, seg, 5, emissive=emissive, no_fog=no_fog)

    def box(self, center, size, color, rot=None, emissive=False, no_fog=False):
        c = np.asarray(center, float)
        hx, hy, hz = (np.asarray(size, float) / 2.0)
        R = np.eye(3) if rot is None else rot
        corners = []
        for sx in (-1, 1):
            for sy in (-1, 1):
                for sz in (-1, 1):
                    corners.append(c + R @ v3(sx * hx, sy * hy, sz * hz))
        # index: bit0=x bit1=y bit2=z
        faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1),
                 (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
        for a, b, cc, d in faces:
            self.quad(corners[a], corners[b], corners[cc], corners[d], color,
                      emissive=emissive, no_fog=no_fog)

    def cylinder(self, p0, p1, r, color, seg=16, caps=True, emissive=False, no_fog=False):
        p0 = np.asarray(p0, float)
        p1 = np.asarray(p1, float)
        axis = p1 - p0
        L = float(np.linalg.norm(axis))
        if L < 1e-6:
            return
        ez = axis / L
        ref = v3(0, 1, 0) if abs(ez[1]) < 0.9 else v3(1, 0, 0)
        ex = norm(np.cross(ref, ez))
        ey = np.cross(ez, ex)
        r0, r1 = [], []
        for i in range(seg):
            th = 2 * math.pi * i / seg
            d = r * (math.cos(th) * ex + math.sin(th) * ey)
            r0.append(p0 + d)
            r1.append(p1 + d)
        for i in range(seg):
            j = (i + 1) % seg
            self.quad(r0[i], r0[j], r1[j], r1[i], color, emissive=emissive, no_fog=no_fog)
        if caps:
            for i in range(seg):
                j = (i + 1) % seg
                self.tri(p0, r0[j], r0[i], color, emissive=emissive, no_fog=no_fog)
                self.tri(p1, r1[i], r1[j], color, emissive=emissive, no_fog=no_fog)

    def disc(self, center, r, color, axis=(0, 1, 0), seg=20, emissive=False, no_fog=False):
        c = np.asarray(center, float)
        ez = norm(np.asarray(axis, float))
        ref = v3(0, 0, 1) if abs(ez[2]) < 0.9 else v3(1, 0, 0)
        ex = norm(np.cross(ref, ez))
        ey = np.cross(ez, ex)
        ring = [c + r * (math.cos(2 * math.pi * i / seg) * ex +
                         math.sin(2 * math.pi * i / seg) * ey) for i in range(seg)]
        for i in range(seg):
            self.tri(c, ring[i], ring[(i + 1) % seg], color,
                     emissive=emissive, no_fog=no_fog)

    def contact_shadow(self, center, rx, rz, strength=0.45, base=(0.0, 0.0, 0.0), seg=18):
        """Bayangan kontak elips tipis di permukaan tanah (y konstan)."""
        c = np.asarray(center, float)
        ring = [c + v3(rx * math.cos(2 * math.pi * i / seg), 0,
                       rz * math.sin(2 * math.pi * i / seg)) for i in range(seg)]
        col = np.asarray(base, float) * strength
        for i in range(seg):
            self.tri(c, ring[i], ring[(i + 1) % seg], col, emissive=True, no_fog=True)


# ------------------------------------------------------------------ camera


@dataclass
class Camera:
    eye: np.ndarray
    target: np.ndarray
    up: np.ndarray = field(default_factory=lambda: v3(0, 1, 0))
    fov_deg: float = 42.0

    def basis(self):
        f = norm(self.target - self.eye)
        r = norm(np.cross(f, self.up))
        u = np.cross(r, f)
        return r, u, f

    def project(self, pts: np.ndarray, w: int, h: int):
        """pts (...,3) dunia -> (x, y, z_depth)."""
        r, u, f = self.basis()
        rel = pts - self.eye
        xv = rel @ r
        yv = rel @ u
        zv = rel @ f
        fl = (h / 2.0) / math.tan(math.radians(self.fov_deg) / 2.0)
        z = np.where(zv > 1e-4, zv, 1e-4)
        sx = w / 2.0 + fl * xv / z
        sy = h / 2.0 - fl * yv / z
        return sx, sy, zv


# ------------------------------------------------------------------ renderer


def render(mb: MeshBuilder, cam: Camera, w=640, h=360,
           light_dir=(0.45, 0.8, 0.35), sun_color=(1.0, 0.96, 0.88),
           ambient=0.34, rim=0.12, fog_color=(0.72, 0.80, 0.88),
           fog_start=9.0, fog_end=34.0, bg_top=(0.52, 0.72, 0.90),
           bg_bottom=(0.86, 0.90, 0.94)) -> Image.Image:
    """Rasterisasi seluruh MeshBuilder ke gambar RGB."""
    if not mb.tris:
        return Image.new("RGB", (w, h), (30, 30, 30))
    tris = np.asarray(mb.tris, dtype=np.float64)            # (n,3,3)
    cols = np.asarray(mb.cols, dtype=np.float64)            # (n,3)
    emis = np.asarray(mb.emissive, dtype=np.float64)
    nofog = np.asarray(mb.no_fog, dtype=np.float64)
    n = len(tris)

    sx, sy, zv = cam.project(tris.reshape(-1, 3), w, h)
    sx = sx.reshape(n, 3)
    sy = sy.reshape(n, 3)
    zv = zv.reshape(n, 3)

    # latar gradien vertikal
    yy = np.linspace(0, 1, h)[:, None]
    bg = (np.asarray(bg_top) * (1 - yy) + np.asarray(bg_bottom) * yy)
    img = np.repeat(bg[:, None, :], w, axis=1).astype(np.float64)
    zbuf = np.full((h, w), np.inf, dtype=np.float64)

    # pencahayaan flat per segitiga
    a = tris[:, 0]
    b = tris[:, 1]
    c = tris[:, 2]
    nrm = np.cross(b - a, c - a)
    ln = np.linalg.norm(nrm, axis=1)
    ln[ln < 1e-12] = 1.0
    nrm = nrm / ln[:, None]
    centroid = tris.mean(axis=1)
    view = norm_vec(cam.eye - centroid)
    flip = np.sum(nrm * view, axis=1) < 0
    nrm[flip] *= -1.0
    L = norm(v3(*light_dir))
    diff = np.clip(nrm @ L, 0.0, 1.0)
    rimv = np.clip(1.0 - np.abs(np.sum(nrm * view, axis=1)), 0.0, 1.0) ** 2
    shade = ambient + 0.82 * diff
    # specular Blinn sederhana untuk kilau material
    H = norm_vec(L[None, :] + view)
    spec = np.clip(np.sum(nrm * H, axis=1), 0.0, 1.0) ** 28 * 0.22
    lit = cols * (shade[:, None] * np.asarray(sun_color)[None, :]
                  + rim * rimv[:, None]) + spec[:, None] * np.asarray(sun_color)[None, :]
    lit = np.clip(lit, 0.0, 1.0)
    lit[emis > 0.5] = np.clip(cols[emis > 0.5], 0.0, 1.0)
    # kabut jarak
    depth = zv.mean(axis=1)
    fogt = np.clip((depth - fog_start) / max(1e-6, fog_end - fog_start), 0.0, 0.85)
    fogt[nofog > 0.5] = 0.0
    lit = lit * (1 - fogt[:, None]) + np.asarray(fog_color)[None, :] * fogt[:, None]

    # rasterisasi per segitiga (double-sided: tanpa backface cull)
    for i in range(n):
        if zv[i].min() < 0.08:
            continue
        x0, x1, x2 = sx[i]
        y0, y1, y2 = sy[i]
        minx = max(int(math.floor(min(x0, x1, x2))), 0)
        maxx = min(int(math.ceil(max(x0, x1, x2))), w - 1)
        miny = max(int(math.floor(min(y0, y1, y2))), 0)
        maxy = min(int(math.ceil(max(y0, y1, y2))), h - 1)
        if minx > maxx or miny > maxy:
            continue
        denom = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
        if abs(denom) < 1e-9:
            continue
        px = np.arange(minx, maxx + 1) + 0.5
        py = np.arange(miny, maxy + 1) + 0.5
        PX, PY = np.meshgrid(px, py)
        w0 = ((y1 - y2) * (PX - x2) + (x2 - x1) * (PY - y2)) / denom
        w1 = ((y2 - y0) * (PX - x2) + (x0 - x2) * (PY - y2)) / denom
        w2 = 1.0 - w0 - w1
        inside = (w0 >= -1e-4) & (w1 >= -1e-4) & (w2 >= -1e-4)
        if not inside.any():
            continue
        z = w0 * zv[i, 0] + w1 * zv[i, 1] + w2 * zv[i, 2]
        zb = zbuf[miny:maxy + 1, minx:maxx + 1]
        mask = inside & (z < zb - 1e-5)
        if not mask.any():
            continue
        zb[mask] = z[mask]
        img[miny:maxy + 1, minx:maxx + 1][mask] = lit[i]

    out = np.clip(img * 255.0, 0, 255).astype(np.uint8)
    img_pil = Image.fromarray(out, "RGB")
    # anti-alias ringan 2x downsample opsional dimatikan; tetap tajam & deterministik
    return img_pil


def norm_vec(v: np.ndarray) -> np.ndarray:
    l = np.linalg.norm(v, axis=-1, keepdims=True)
    l[l < 1e-9] = 1.0
    return v / l
