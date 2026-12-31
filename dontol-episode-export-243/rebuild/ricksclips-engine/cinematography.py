"""Sinematografi: kamera look-at, dolly, cut, transisi wipe, dan komposit proof."""
from __future__ import annotations

import math
import os
import subprocess

import numpy as np
from PIL import Image, ImageDraw

from engine3d import Camera, smooth, v3


def cam_look(eye, target, fov=42.0) -> Camera:
    return Camera(eye=np.asarray(eye, float), target=np.asarray(target, float), fov_deg=fov)


def cam_lerp(c0: Camera, c1: Camera, t) -> Camera:
    t = smooth(t)
    return Camera(eye=c0.eye + (c1.eye - c0.eye) * t,
                  target=c0.target + (c1.target - c0.target) * t,
                  fov_deg=c0.fov_deg + (c1.fov_deg - c0.fov_deg) * t)


def wipe_transition(a: Image.Image, b: Image.Image, t: float, color=(24, 20, 26)) -> Image.Image:
    """Wipe panel gelap bergerak: t 0 = frame A, 1 = frame B."""
    w, h = a.size
    out = a.copy()
    # panel menutup dari kiri sampai tengah (t<0.5), lalu membuka ke kanan (t>=0.5)
    if t < 0.5:
        cover = smooth(t / 0.5)
        x = int(w * cover)
        out.paste(Image.new("RGB", (x, h), color), (0, 0))
    else:
        reveal = smooth((t - 0.5) / 0.5)
        out = b.copy()
        x = int(w * (1.0 - reveal))
        out.paste(Image.new("RGB", (x, h), color), (0, 0))
    return out


def label_sheet(images, labels, cols, cell, path, pad=6, header="", title_h=22):
    """Contact sheet berlabel (untuk bukti turntable / frame berurutan)."""
    rows = int(math.ceil(len(images) / cols))
    W = cols * cell[0] + (cols + 1) * pad
    H = rows * (cell[1] + title_h) + (rows + 1) * pad + (26 if header else 0)
    sheet = Image.new("RGB", (W, H), (24, 22, 26))
    dr = ImageDraw.Draw(sheet)
    y = 8
    if header:
        dr.text((pad, y), header, fill=(240, 235, 220))
        y += 26
    for i, (im, lb) in enumerate(zip(images, labels)):
        r, c = divmod(i, cols)
        x = pad + c * (cell[0] + pad)
        yy = y + r * (cell[1] + title_h + pad)
        sheet.paste(im.resize(cell), (x, yy))
        dr.text((x + 2, yy + cell[1] + 4), lb, fill=(230, 226, 214))
    sheet.save(path)


def encode_mp4(frames_dir: str, pattern: str, fps: int, out_path: str):
    cmd = ["ffmpeg", "-y", "-v", "error", "-framerate", str(fps), "-i",
           os.path.join(frames_dir, pattern), "-c:v", "libx264", "-pix_fmt", "yuv420p",
           "-crf", "18", out_path]
    subprocess.run(cmd, check=True)


def draw_caption(im: Image.Image, text: str, sub: str = "") -> Image.Image:
    out = im.copy()
    dr = ImageDraw.Draw(out)
    dr.rectangle([0, out.height - 26, out.width, out.height], fill=(16, 15, 18))
    dr.text((8, out.height - 21), text, fill=(240, 236, 220))
    if sub:
        dr.text((8, 6), sub, fill=(255, 240, 170))
    return out
