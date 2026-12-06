"""Thumbnails v2, in the reference style: a vivid real image, two lines of huge condensed caps
(white line + white-on-red box), a thin red arrow, and a red ellipse or glowing outline.

python thumbs_v2.py <episode_dir>
Raw (ungraded) tiles come from sat.grab; the grade here is a warm, high-contrast "golden hour" look.
"""
import json
import math
import os
import sys

import numpy as np
import skia
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dossier as D  # noqa: E402
import sat  # noqa: E402

W, H = 1920, 1080
RED = (226, 22, 32)
GW, GH = 2400, 1350


def warm_grade(img, strength=1.0, gamma=1.25):
    """Desert at golden hour: keep the real colours, push them warm, mild contrast, light from top-right."""
    a = np.asarray(img).astype(np.float32) / 255
    lum = a @ np.array([0.3, 0.59, 0.11], np.float32)
    lo, hi = np.percentile(lum, 0.5), np.percentile(lum, 99.8)
    nl = np.clip((lum - lo) / max(hi - lo, 1e-3), 0, 1)
    nl = nl ** gamma
    nl = nl * nl * (3 - 2 * nl) * 0.3 + nl * 0.7
    a = a * (nl / np.maximum(lum, 1e-3))[..., None]
    a = a * np.array([1.16, 0.88, 0.62], np.float32)
    l2 = (a @ np.array([0.3, 0.59, 0.11], np.float32))[..., None]
    a = l2 + (a - l2) * 1.2
    h, w = lum.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.clip(((xx / w) * 0.6 + (1 - yy / h) * 0.5), 0, 1)
    a = a * (1 + ((0.6 + 0.55 * d)[..., None] - 1) * strength)
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(2, 60, 2))


def to_skia(pil):
    return skia.Image.fromarray(np.dstack([np.asarray(pil.convert("RGB")), np.full(pil.size[::-1], 255, np.uint8)]),
                                colorType=skia.kRGBA_8888_ColorType)


def place(c, img, cx, cy, zoom):
    """Draw a GWxGH image scaled so that pixel (cx,cy) of it lands at canvas centre; returns mapper."""
    s = max(W / GW, H / GH) * zoom
    ox, oy = W / 2 - cx * s, H / 2 - cy * s
    ox = min(0, max(W - GW * s, ox))
    oy = min(0, max(H - GH * s, oy))
    c.drawImageRect(img, skia.Rect(ox, oy, ox + GW * s, oy + GH * s), D.SAMP, D.paint())
    return lambda x, y: (ox + x * s, oy + y * s)


def text_scrim(c):
    sh = skia.GradientShader.MakeRadial((260, 180), 1100, [D.col((0, 0, 0), 0.62), D.col((0, 0, 0), 0.0)])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=sh))


def vignette(c):
    sh = skia.GradientShader.MakeRadial((W / 2, H / 2), W * 0.72, [D.col((0, 0, 0), 0), D.col((0, 0, 0), 0.55)], [0.55, 1])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=sh))


def title(c, white, red, x=78, y=235, size=218):
    f = D.font("head", size)
    tr = 1
    blur = skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9)
    D.text(c, white, x + 5, y + 7, f, D.paint((0, 0, 0), 0.8, MaskFilter=blur), track=tr)
    D.text(c, white, x, y, f, D.paint((250, 250, 250)), track=tr)
    yr = y + size * 0.95
    w = D.tw(red, f, tr) + 52
    box = skia.Rect(x - 22, yr - size * 0.84, x - 22 + w, yr + size * 0.12)
    c.drawRect(box.makeOffset(6, 8), D.paint((0, 0, 0), 0.55, MaskFilter=blur))
    c.drawRect(box, D.paint(RED))
    D.text(c, red, x + 4, yr, f, D.paint((255, 255, 255)), track=tr)
    return box


def arrow(c, x0, y0, x1, y1, w=9):
    ang = math.atan2(y1 - y0, x1 - x0)
    L = math.hypot(x1 - x0, y1 - y0)
    c.save()
    c.translate(x0, y0)
    c.rotate(math.degrees(ang))
    p = skia.Path()
    p.moveTo(0, -w * 0.25)
    p.lineTo(L - w * 3.2, -w * 0.55)
    p.lineTo(L - w * 3.6, -w * 1.9)
    p.lineTo(L, 0)
    p.lineTo(L - w * 3.6, w * 1.9)
    p.lineTo(L - w * 3.2, w * 0.55)
    p.lineTo(0, w * 0.25)
    p.close()
    c.drawPath(p, D.paint((0, 0, 0), 0.55, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6)))
    c.drawPath(p, D.paint(RED))
    c.restore()


def point_at(c, box, cx, cy, rx, ry, fx=0.55, w=10):
    """Arrow from under the red box to the edge of the target ellipse."""
    x0, y0 = box.left() + box.width() * fx, box.bottom() + 34
    dx, dy = cx - x0, cy - y0
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    edge = 1 / math.sqrt((ux / rx) ** 2 + (uy / ry) ** 2)
    arrow(c, x0, y0, cx - ux * (edge + 14), cy - uy * (edge + 14), w)


def ellipse(c, cx, cy, rx, ry, rot=-8):
    c.save()
    c.translate(cx, cy)
    c.rotate(rot)
    r = skia.Rect(-rx, -ry, rx, ry)
    c.drawOval(r, D.paint((0, 0, 0), 0.5, stroke=14, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 7)))
    c.drawOval(r, D.paint(RED, 0.5, stroke=16, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10)))
    c.drawOval(r, D.paint(RED, stroke=8))
    c.restore()


def finish(c, s, out, name):
    img = s.makeImageSnapshot()
    img.save(os.path.join(out, f"thumb_{name}_1920x1080.png"), skia.kPNG)
    img.resize(1280, 720, skia.SamplingOptions(skia.CubicResampler.Mitchell())).save(
        os.path.join(out, f"thumb_{name}_1280x720.png"), skia.kPNG)
    print("thumb", name)


def thumb_dimona(out):
    lat, lon, z = 31.0014, 35.1446, 15
    raw = sat.grab(lat, lon, z)
    img = to_skia(warm_grade(raw))
    s = skia.Surface(W, H)
    c = s.getCanvas()
    m = place(c, img, GW * 0.47, GH * 0.43, 1.28)
    vignette(c)
    text_scrim(c)
    cx, cy = m(GW * 0.522, GH * 0.465)
    ellipse(c, cx, cy, 175, 120, -12)
    box = title(c, "ISRAEL CALLED IT A", "TEXTILE PLANT")
    point_at(c, box, cx, cy, 175, 120, 0.5)
    finish(c, s, out, "A_not_a_textile_plant")


def thumb_iran(out):
    lat, lon, z = 35.5, 43.0, 6
    raw = sat.grab(lat, lon, z, src="night")
    a = np.asarray(raw).astype(np.float32) / 255
    a = np.clip(a * 1.25, 0, 1) ** 1.05
    img = to_skia(Image.fromarray((a * 255).astype(np.uint8)))
    cpx, cpy = sat.deg2px(lat, lon, z)

    def ll(lo, la):
        x, y = sat.deg2px(la, lo, z)
        return x - cpx + GW / 2, y - cpy + GH / 2

    s = skia.Surface(W, H)
    c = s.getCanvas()
    m = place(c, img, GW * 0.5, GH * 0.5, 1.0)
    gj = json.load(open(os.path.join(HERE, "models", "ne50.geojson")))
    path = skia.Path()
    for ft in gj["features"]:
        if ft["properties"].get("ADM0_A3") != "IRN":
            continue
        g = ft["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for poly in polys:
            ring = poly[0]
            if len(ring) < 30:
                continue
            for i, (lo, la) in enumerate(ring):
                x, y = m(*ll(lo, la))
                (path.moveTo if i == 0 else path.lineTo)(x, y)
            path.close()
    # dim everything outside, darken inside so the border pops
    c.save()
    c.clipPath(path, skia.ClipOp.kDifference, True)
    c.drawRect(skia.Rect(0, 0, W, H), D.paint((0, 0, 0), 0.38))
    c.restore()
    c.drawPath(path, D.paint((40, 0, 0), 0.25))
    for wdt, al, bl in [(34, 0.35, 22), (16, 0.7, 8), (5, 1.0, 0)]:
        kw = {"MaskFilter": skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, bl)} if bl else {}
        p = D.paint((255, 40, 40) if bl == 0 else RED, al, stroke=wdt, **kw)
        p.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(path, p)
    # fallout plume drifting east from Natanz
    nx, ny = m(*ll(51.73, 33.72))
    rng = np.random.default_rng(7)
    for k in range(70):
        t = k / 70
        px = nx + t * 430 + rng.normal(0, 18 + 60 * t)
        py = ny - t * 120 + rng.normal(0, 14 + 55 * t)
        r = 18 + 95 * t
        col = (255, int(150 - 90 * t), int(40 - 30 * t))
        c.drawCircle(px, py, r, D.paint(col, 0.16 * (1 - t) + 0.05,
                                         MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * 0.6)))
    c.drawCircle(nx, ny, 60, D.paint((255, 150, 40), 0.65, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 30)))
    c.drawCircle(nx, ny, 16, D.paint((255, 235, 190), 1.0, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6)))
    text_scrim(c)
    box = title(c, "IRAN IS GETTING", "READY FOR RADIATION", y=200, size=170)
    point_at(c, box, nx, ny, 40, 40, 0.42)
    finish(c, s, out, "B_iran_ready_for_radiation")


def thumb_pickaxe(out):
    lat, lon, z = 33.71, 51.735, 14
    raw = sat.grab(lat, lon, z)
    img = to_skia(warm_grade(raw, 0.85, 0.85))
    s = skia.Surface(W, H)
    c = s.getCanvas()
    m = place(c, img, GW * 0.36, GH * 0.42, 1.3)
    vignette(c)
    text_scrim(c)
    cx, cy = m(GW * 0.33, GH * 0.65)
    ellipse(c, cx, cy, 250, 130, -32)
    box = title(c, "WHAT'S INSIDE", "THIS MOUNTAIN?")
    point_at(c, box, cx, cy, 250, 130, 0.6)
    finish(c, s, out, "C_what_is_underneath")


if __name__ == "__main__":
    ep = sys.argv[1]
    out = os.path.join(ep, "thumbnails")
    os.makedirs(out, exist_ok=True)
    which = sys.argv[2:] or ["A", "B", "C"]
    if "A" in which:
        thumb_dimona(out)
    if "B" in which:
        thumb_iran(out)
    if "C" in which:
        thumb_pickaxe(out)
