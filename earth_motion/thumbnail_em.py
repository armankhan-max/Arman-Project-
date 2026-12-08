"""Thumbnail and channel logo, drawn with the video's own engine.

  python thumbnail_em.py   -> thumbnail_1920x1080.png, thumbnail_1280x720.png, logo_800.png, logo_wordmark.png
"""
import math
import os
import sys

import cv2
import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from engine import (W, H, Fr, Cam, CYAN, GOLD, MAG, WHITE, GREY, globe, earth_matrix, axes3, stars, rz)  # noqa: E402
from scenes_c import logo  # noqa: E402


def thumbnail():
    s = skia.Surface(W, H)
    s.getCanvas().clear(skia.Color(0, 0, 0))
    fr = Fr(s.getCanvas(), 0.0)
    fr.cam = Cam(target=(0, 0, 0.0), dist=8.6, az=-58, el=16, fov=36, shift=(470, 20))
    stars(fr, 1.0, 3.0)
    # Earth's wavy path through space, sweeping in from the lower left
    xs = np.linspace(-60, 1060, 800)
    k = (xs + 60) / 1120
    amp = 12 + 70 * k ** 1.6
    ys = 1000 - 230 * k ** 1.3 + amp * np.sin(xs / 38.0 - 1.0)
    for i in range(0, len(xs) - 20, 20):
        fr.poly2(xs[i:i + 21], ys[i:i + 21], GOLD, 2.0 + 3.0 * float(k[i]), 0.25 + 0.75 * float(k[i]), 1.0)
    M = earth_matrix(1.9, 23.4, 180)
    axes3(fr, L=3.3, colors=(CYAN, GOLD, MAG), a=0.8, ticks=False, label_a=0.0, w=3.0, Lz=3.0)
    globe(fr, (0, 0, 0), 2.3, M, 1.0, 1.0, 0.45, sun_dir=np.array([-0.4, -1.0, 0.5]), glow=0.9, lw=2.8)
    # text block
    fr.text(80, 300, "1,330,000", 178, GOLD, 1.0, "black", "left", glow=0.12)
    fr.text(88, 420, "km/h", 80, WHITE, 1.0, "bold", "left", glow=0.05)
    fr.text(80, 640, "...or ZERO?", 150, MAG, 1.0, "black", "left", glow=0.15)
    img = fr.finish(s, bloom=1.0)
    # slight vignette for depth
    yy, xx = np.mgrid[0:H, 0:W]
    vig = 1.0 - 0.35 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 2
    img = np.clip(img.astype(np.float32) * vig[..., None], 0, 255).astype(np.uint8)
    cv2.imwrite(os.path.join(HERE, "thumbnail_1920x1080.png"), img)
    cv2.imwrite(os.path.join(HERE, "thumbnail_1280x720.png"), cv2.resize(img, (1280, 720), interpolation=cv2.INTER_AREA))


def logo_png(size=800, wordmark=False):
    s = skia.Surface(W, H)
    s.getCanvas().clear(skia.Color(4, 6, 12))
    fr = Fr(s.getCanvas(), 0.0)
    if wordmark:
        logo(fr, W / 2, 430, 210, 1.0, 1.1)
        fr.text(W / 2, 800, "FRAME ZERO", 120, WHITE, 1.0, "black", glow=0.25)
        fr.text(W / 2, 880, "physics, from where you stand", 40, GREY, 1.0, "med")
        img = fr.finish(s, bloom=1.1)
        cv2.imwrite(os.path.join(HERE, "logo_wordmark.png"), img)
        return
    logo(fr, W / 2, H / 2, 360, 1.0, 1.1)
    img = fr.finish(s, bloom=1.1)
    crop = img[:, (W - H) // 2:(W + H) // 2]
    cv2.imwrite(os.path.join(HERE, f"logo_{size}.png"), cv2.resize(crop, (size, size), interpolation=cv2.INTER_AREA))


if __name__ == "__main__":
    thumbnail()
    logo_png(800)
    logo_png(wordmark=True)
    print("done")
