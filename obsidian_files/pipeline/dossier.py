"""OBSIDIAN FILES style kit + shot renderer (skia).

Look: dark, desaturated documentary. Bebas Neue headlines, IBM Plex mono labels, amber accent,
red for danger, paper quote cards with a highlighter, dark-navy vector maps with amber routes,
big counting numbers, real satellite imagery with slow push-ins, Blender reconstructions,
source tag bottom-left on every shot (REAL / RECONSTRUCTION / ILLUSTRATIVE), date stamp top-right.
"""
import json
import math
import os
import re

import numpy as np
import skia

W, H = 1920, 1080
HERE = os.path.dirname(os.path.abspath(__file__))

INK = (236, 232, 225)
AMBER = (232, 163, 61)
RED = (215, 38, 43)
GREY = (150, 156, 162)
BG = (11, 15, 20)
PAPER = (239, 233, 220)

FONTS = {
    "head": "/usr/share/fonts/opentype/bebas-neue/BebasNeue-Bold.otf",
    "headr": "/usr/share/fonts/opentype/bebas-neue/BebasNeue-Regular.otf",
    "body": "/usr/share/fonts/truetype/ibm-plex/IBMPlexSans-Regular.ttf",
    "bodym": "/usr/share/fonts/truetype/ibm-plex/IBMPlexSans-Medium.ttf",
    "cond": "/usr/share/fonts/truetype/ibm-plex/IBMPlexSansCondensed-SemiBold.ttf",
    "mono": "/usr/share/fonts/truetype/ibm-plex/IBMPlexMono-Regular.ttf",
    "monom": "/usr/share/fonts/truetype/ibm-plex/IBMPlexMono-Medium.ttf",
    "doc": "/usr/share/fonts/opentype/courier-prime/Courier Prime.otf",
    "docb": "/usr/share/fonts/opentype/courier-prime/Courier Prime Bold.otf",
    "hand": "/usr/share/fonts/truetype/fifthhorseman/dkg.ttf",
}
_tf, _fonts = {}, {}


def font(kind, size):
    k = (kind, size)
    if k not in _fonts:
        if kind not in _tf:
            _tf[kind] = skia.Typeface.MakeFromFile(FONTS[kind])
        f = skia.Font(_tf[kind], size)
        f.setSubpixel(True)
        f.setEdging(skia.Font.Edging.kAntiAlias)
        _fonts[k] = f
    return _fonts[k]


def col(rgb, a=1.0):
    return skia.ColorSetARGB(int(max(0, min(1, a)) * 255), *rgb)


def paint(rgb=INK, a=1.0, stroke=None, **kw):
    p = skia.Paint(AntiAlias=True, Color=col(rgb, a))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(stroke)
    for k, v in kw.items():
        getattr(p, "set" + k)(v)
    return p


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_io(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def back(x, s=1.4):
    x = clamp(x)
    return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2


def text(c, s, x, y, f, p, align="l", track=0.0):
    if track:
        w = tw(s, f, track)
        if align == "c":
            x -= w / 2
        elif align == "r":
            x -= w
        for ch in s:
            c.drawString(ch, x, y, f, p)
            x += f.measureText(ch) + track
        return
    w = f.measureText(s)
    if align == "c":
        x -= w / 2
    elif align == "r":
        x -= w
    c.drawString(s, x, y, f, p)


def tw(s, f, track=0.0):
    return f.measureText(s) + track * max(0, len(s) - 1) if track else f.measureText(s)


def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if f.measureText(t) > maxw and cur:
            lines.append(cur)
            cur = w_
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------ images
_img = {}


def image(path):
    if path not in _img:
        _img[path] = skia.Image.open(path) if os.path.exists(path) else None
    return _img[path]


SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def draw_cover(c, img, t, dur, seed, push=1.0, alpha=1.0):
    """Ken Burns: slow push + drift, image covers the frame."""
    iw, ih = img.width(), img.height()
    base = max(W / iw, H / ih)
    rng = np.random.default_rng(seed)
    z0 = 1.0 + 0.02 * rng.random()
    z1 = z0 + (0.06 + 0.05 * rng.random()) * push
    if rng.random() < 0.25:
        z0, z1 = z1, z0  # occasional slow pull-out
    k = ease_io(t / max(dur, 0.1)) * 0.7 + 0.3 * t / max(dur, 0.1)
    z = base * (z0 + (z1 - z0) * k)
    ang = rng.random() * 6.283
    dx, dy = math.cos(ang) * 40 * push * k, math.sin(ang) * 25 * push * k
    w, h = iw * z, ih * z
    x0, y0 = (W - w) / 2 + dx, (H - h) / 2 + dy
    x0 = min(0, max(W - w, x0))
    y0 = min(0, max(H - h, y0))
    c.drawImageRect(img, skia.Rect(x0, y0, x0 + w, y0 + h), SAMP, paint(a=alpha))


def shade(c, strength=0.5, side="bl"):
    """legibility gradient behind text."""
    if side == "bl":
        sh = skia.GradientShader.MakeLinear([(0, H), (0, H * 0.35)], [col((0, 0, 0), strength * 1.3), col((0, 0, 0), 0)])
        c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=sh))
        sh = skia.GradientShader.MakeLinear([(0, 0), (W * 0.7, 0)], [col((0, 0, 0), strength), col((0, 0, 0), 0)])
        c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=sh))
    else:
        c.drawRect(skia.Rect(0, 0, W, H), paint((0, 0, 0), strength))


def vignette(c, s=0.75):
    sh = skia.GradientShader.MakeRadial((W / 2, H / 2), W * 0.72, [col((0, 0, 0), 0), col((0, 0, 0), 0), col((0, 0, 0), s)],
                                        [0.0, 0.55, 1.0])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=sh))


_grain = []


def grain(c, t, a=0.07):
    if not _grain:
        rng = np.random.default_rng(1)
        for i in range(8):
            g = (rng.normal(128, 40, (H // 2, W // 2))).clip(0, 255).astype(np.uint8)
            rgba = np.dstack([g, g, g, np.full_like(g, 255)])
            _grain.append(skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType))
    img = _grain[int(t * 24) % len(_grain)]
    p = skia.Paint(BlendMode=skia.BlendMode.kOverlay, Alpha=int(a * 255))
    c.drawImageRect(img, skia.Rect(0, 0, W, H), skia.SamplingOptions(), p)


def dark_bg(c, t, seed=0, tone=1.0):
    c.clear(col(BG))
    sh = skia.GradientShader.MakeRadial((W * 0.42, H * 0.38), W * 0.8,
                                        [col((30, 38, 48), 0.9 * tone), col((14, 18, 24), 1.0), col((5, 7, 10), 1.0)], [0, 0.5, 1])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=sh))
    # drifting dust specks
    rng = np.random.default_rng(seed)
    p = paint(INK, 0.06)
    for i in range(40):
        x = (rng.random() * W + t * (6 + 10 * rng.random())) % W
        y = (rng.random() * H - t * (3 + 4 * rng.random())) % H
        c.drawCircle(x, y, 1 + 1.5 * rng.random(), p)


# ------------------------------------------------------------------ maps
_geo = None
MAP_SEA, MAP_LAND, MAP_BORDER = (16, 25, 34), (33, 47, 60), (64, 82, 98)
VIEWS = {
    "mideast": (44, 31, 34), "med": (14, 42, 62), "europe": (16, 46, 80), "europe_s": (6, 46.5, 30),
    "sinai": (33.6, 30.0, 9), "iran": (53, 32.5, 28), "hormuz": (56.3, 26.3, 7), "natanz": (51.7, 33.3, 4.2),
    "south_ocean": (28, -40, 64), "world": (72, 12, 210),
}
MAPS = 1.15  # map raster oversize for Ken Burns


def geo():
    global _geo
    if _geo is None:
        path = os.path.join(HERE, "models", "ne10.geojson")
        if not os.path.exists(path):
            path = os.path.join(HERE, "models", "ne50.geojson")
        _geo = json.load(open(path))["features"]
    return _geo


SATVIEWS = {}  # view -> (lat, lon, zoom, image path, image width, image height); registered by the episode


def proj(view):
    if view in SATVIEWS:
        lat, lon, z, _, iw, ih = SATVIEWS[view]
        k = (W * MAPS) / iw
        n = 256 * 2 ** z

        def mx(lo, la):
            return (lo + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(la))) / math.pi) / 2 * n
        cxp, cyp = mx(lon, lat)

        def f(lo, la):
            x, y = mx(lo, la)
            return W * MAPS / 2 + (x - cxp) * k, H * MAPS / 2 + (y - cyp) * k
        f.km = n / (40075.0 * math.cos(math.radians(lat))) * k
        return f
    lon0, lat0, wdeg = VIEWS[view]
    cl = math.cos(math.radians(lat0))
    sc = (W * MAPS) / (wdeg * cl)
    cx, cy = W * MAPS / 2, H * MAPS / 2

    def f(lon, lat):
        return cx + (lon - lon0) * cl * sc, cy - (lat - lat0) * sc
    f.km = sc / 111.0
    return f


_mapimg = {}


def map_base(view, hl=()):
    key = (view, tuple(hl))
    if key in _mapimg:
        return _mapimg[key]
    f = proj(view)
    S = skia.Surface(int(W * MAPS), int(H * MAPS))
    c = S.getCanvas()
    c.clear(col(MAP_SEA))
    if view in SATVIEWS:
        img = image(SATVIEWS[view][3])
        c.drawImageRect(img, skia.Rect(0, 0, W * MAPS, H * MAPS), SAMP, paint(a=1))
        c.drawRect(skia.Rect(0, 0, W * MAPS, H * MAPS), paint((8, 12, 18), 0.45))
        snap = S.makeImageSnapshot()
        _mapimg[key] = snap
        return snap
    lon0, lat0, wdeg = VIEWS[view]
    pad = wdeg * 0.9
    land = paint(MAP_LAND)
    border = paint(MAP_BORDER, 0.9, stroke=1.2)
    hlp = paint(RED, 0.22)
    hls = paint(RED, 0.75, stroke=2.2)
    later = []
    for ft in geo():
        a3 = ft["properties"].get("ADM0_A3")
        g = ft["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        path = skia.Path()
        any_in = False
        for poly in polys:
            for ring in poly:
                xs = [p[0] for p in ring]
                ys = [p[1] for p in ring]
                if max(xs) < lon0 - pad or min(xs) > lon0 + pad or max(ys) < lat0 - pad or min(ys) > lat0 + pad:
                    continue
                any_in = True
                step = max(1, len(ring) // 4000)
                pts = [f(*ring[i]) for i in range(0, len(ring), step)]
                path.moveTo(*pts[0])
                for p in pts[1:]:
                    path.lineTo(*p)
                path.close()
        if not any_in:
            continue
        c.drawPath(path, land)
        c.drawPath(path, border)
        if a3 in hl:
            later.append(path)
    for path in later:
        c.drawPath(path, hlp)
        c.drawPath(path, hls)
    # subtle graticule
    gp = paint(INK, 0.04, stroke=1)
    for lo in range(-180, 181, 5):
        x, _ = f(lo, 0)
        c.drawLine(x, 0, x, H * MAPS, gp)
    for la in range(-80, 81, 5):
        _, y = f(0, la)
        c.drawLine(0, y, W * MAPS, y, gp)
    img = S.makeImageSnapshot()
    _mapimg[key] = img
    return img


def draw_map(c, spec, t, dur, seed):
    view = spec["view"]
    img = map_base(view, spec.get("hl", []))
    f = proj(view)
    rng = np.random.default_rng(seed)
    k = ease_io(t / max(dur, 0.1))
    z = 1 / MAPS * (1.0 + 0.07 * k + 0.02 * rng.random())
    ox = (W - W * MAPS * z) / 2
    oy = (H - H * MAPS * z) / 2
    c.save()
    c.translate(ox, oy)
    c.scale(z, z)
    c.drawImage(img, 0, 0, SAMP)
    inv = 1 / z
    # rings
    for i, (lon, lat, km) in enumerate(spec.get("rings", [])):
        x, y = f(lon, lat)
        r = km * f.km * ease(t / 1.2 - i * 0.4)
        if r <= 0:
            continue
        sh = skia.GradientShader.MakeRadial((x, y), max(r, 1), [col(RED, 0.0), col(RED, 0.16)], [0.4, 1.0])
        c.drawCircle(x, y, r, skia.Paint(Shader=sh, AntiAlias=True))
        c.drawCircle(x, y, r, paint(RED, 0.8, stroke=2.2 * inv, PathEffect=skia.DashPathEffect.Make([14 * inv, 9 * inv], 0)))
    # routes
    for i, (pts, label) in enumerate(spec.get("routes", [])):
        pp = [f(*p) for p in pts]
        path = skia.Path()
        path.moveTo(*pp[0])
        for a, b in zip(pp[1:], pp[2:] + [None]):
            path.lineTo(*a)
        pm = skia.PathMeasure(path, False)
        L = pm.getLength()
        prog = ease_io((t - 0.5 - i * 0.6) / 1.8)
        if prog > 0:
            seg = skia.Path()
            pm.getSegment(0, L * prog, seg, True)
            c.drawPath(seg, paint(AMBER, 0.25, stroke=9 * inv, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6 * inv)))
            c.drawPath(seg, paint(AMBER, 0.95, stroke=3.2 * inv, PathEffect=skia.DashPathEffect.Make([16 * inv, 9 * inv], -t * 30 * inv)))
            pos, _ = pm.getPosTan(L * prog)
            c.drawCircle(pos.x(), pos.y(), 6 * inv, paint(AMBER))
            if label and prog > 0.6:
                mid, _ = pm.getPosTan(L * 0.5)
                a = ease((prog - 0.6) / 0.3)
                fnt = font("head", 46 * inv)
                text(c, label, mid.x() + 18 * inv, mid.y() - 18 * inv, fnt, paint(AMBER, a), track=1.5 * inv)
    # marks
    for i, (name, lon, lat, sty) in enumerate(spec.get("marks", [])):
        a = ease((t - 0.25 - i * 0.25) / 0.5)
        if a <= 0:
            continue
        x, y = f(lon, lat)
        cc = RED if sty == "r" else (AMBER if sty == "o" else GREY)
        pulse = (t * 0.8 + i * 0.3) % 1.0
        c.drawCircle(x, y, (8 + 26 * pulse) * inv, paint(cc, a * (1 - pulse) * 0.8, stroke=2 * inv))
        c.drawCircle(x, y, 7 * inv, paint(cc, a))
        c.drawCircle(x, y, 7 * inv, paint((0, 0, 0), a * 0.6, stroke=1.5 * inv))
        if sty == "x":
            pa = paint(cc, a, stroke=3 * inv)
            c.drawLine(x - 10 * inv, y - 10 * inv, x + 10 * inv, y + 10 * inv, pa)
            c.drawLine(x - 10 * inv, y + 10 * inv, x + 10 * inv, y - 10 * inv, pa)
        fnt = font("head", 44 * inv)
        lx = x + 20 * inv
        if (x * z + ox) > W * 0.78:
            lx = x - 20 * inv - tw(name, fnt, 1.5 * inv)
        text(c, name, lx, y + 15 * inv, fnt, paint((0, 0, 0), a * 0.6, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4 * inv)), track=1.5 * inv)
        text(c, name, lx, y + 15 * inv, fnt, paint(INK, a), track=1.5 * inv)
    # flash (double flash)
    if spec.get("flash"):
        x, y = f(*spec["flash"])
        for t0 in (1.2, 1.65):
            d = t - t0
            if 0 <= d < 1.2:
                a = math.exp(-d * 5)
                r = (60 + 300 * d) * inv
                sh = skia.GradientShader.MakeRadial((x, y), r, [col((255, 255, 255), a), col((255, 230, 190), a * 0.3), col((255, 200, 150), 0)], [0, 0.3, 1])
                c.drawCircle(x, y, r, skia.Paint(Shader=sh))
    c.restore()


# ------------------------------------------------------------------ foreground elements
def stagger(t, i, gap=0.12, d=0.55, start=0.15):
    return ease((t - start - i * gap) / d)


def draw_head(c, e, t, dur):
    size = e.get("size", 96)
    f = font("head", size)
    lines = e["lines"]
    sub = e.get("sub")
    fs = font("head", int(size * 0.5))
    lh = size * 0.98
    total = len(lines) * lh + (size * 0.62 if sub else 0)
    pos = e.get("pos", "bl")
    x = 110
    if pos == "bl":
        y = H - 150 - total + size * 0.8
    elif pos == "tl":
        y = 170 + size * 0.8
    else:
        y = H / 2 - total / 2 + size * 0.8
    for i, ln in enumerate(lines):
        a = stagger(t, i)
        yy = y + i * lh + (1 - a) * 26
        al = "c" if pos == "c" else "l"
        xx = W / 2 if pos == "c" else x
        text(c, ln, xx, yy, f, paint((0, 0, 0), a * 0.5, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10)), align=al, track=1.0)
        text(c, ln, xx, yy, f, paint(INK, a), align=al, track=1.0)
    if sub:
        a = stagger(t, len(lines), start=0.3)
        yy = y + len(lines) * lh - size * 0.2 + fs.getSize() * 0.4 + (1 - a) * 16
        xx = W / 2 if pos == "c" else x
        text(c, sub, xx, yy, fs, paint(AMBER, a), align="c" if pos == "c" else "l", track=1.2)


def num_anim(s, t):
    m = re.match(r"^([^\d]*)(\d[\d,]*)([^\d]*)$", s)
    if not m:
        return s
    pre, digits, post = m.groups()
    v = int(digits.replace(",", ""))
    k = ease((t - 0.2) / 1.3)
    cur = int(round(v * k))
    out = f"{cur:,}" if "," in digits else str(cur)
    return pre + out + post


def draw_stat(c, e, t, dur):
    a0 = ease((t - 0.05) / 0.5)
    fl = font("mono", 24)
    text(c, e["label"], W / 2, 400, fl, paint(GREY, a0), align="c", track=3.0)
    fn = font("head", 230)
    fu = font("head", 76)
    s = num_anim(e["num"], t)
    full_w = fn.measureText(e["num"]) + (fu.measureText(" " + e["unit"]) if e["unit"] else 0)
    x = W / 2 - full_w / 2
    a = ease((t - 0.15) / 0.5)
    sc = 0.94 + 0.06 * ease((t - 0.1) / 0.8)
    c.save()
    c.translate(W / 2, 560)
    c.scale(sc, sc)
    c.translate(-W / 2, -560)
    text(c, s, x, 640, fn, paint((0, 0, 0), a * 0.5, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)))
    text(c, s, x, 640, fn, paint(INK, a))
    if e["unit"]:
        text(c, " " + e["unit"], x + fn.measureText(e["num"]), 640, fu, paint(AMBER, a), track=2)
    c.restore()
    if e.get("note"):
        a2 = ease((t - 0.9) / 0.6)
        text(c, e["note"], W / 2, 715, font("body", 32), paint(INK, a2 * 0.8), align="c")


def draw_quote(c, e, t, dur):
    f = font("cond", 56)
    maxw = 1120
    lines = wrap(e["text"], f, maxw)
    lh = 72
    pad = 64
    cw = max(f.measureText(l) for l in lines) + pad * 2
    ch = len(lines) * lh + pad * 2 + 60
    cx, cy = W / 2, H / 2
    a = ease((t - 0.05) / 0.5)
    c.save()
    c.translate(cx, cy + (1 - a) * 40)
    c.rotate(-1.2 + 0.4 * ease(t / 3))
    x0, y0 = -cw / 2, -ch / 2
    c.drawRect(skia.Rect(x0 + 10, y0 + 18, x0 + cw + 10, y0 + ch + 18),
               paint((0, 0, 0), 0.55 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22)))
    c.drawRect(skia.Rect(x0, y0, x0 + cw, y0 + ch), paint(PAPER, a))
    # paper fibre noise lines
    rng = np.random.default_rng(7)
    for i in range(30):
        yy = y0 + rng.random() * ch
        c.drawLine(x0, yy, x0 + cw, yy, paint((180, 170, 150), 0.08 * a, stroke=1))
    words_total = sum(len(l.split()) for l in lines)
    reveal = clamp((t - 0.35) / max(0.6, min(2.2, dur * 0.35))) * words_total
    # which words fall inside a highlighted phrase
    flat = " ".join(lines)
    marks = set()
    for ph in e.get("hl", []):
        j = flat.lower().find(ph.lower().strip())
        if j >= 0:
            pos = 0
            for wi, w_ in enumerate(flat.split(" ")):
                if pos + len(w_) > j and pos < j + len(ph.strip()):
                    marks.add(wi)
                pos += len(w_) + 1
    n = 0
    for i, ln in enumerate(lines):
        y = y0 + pad + 40 + i * lh
        x = x0 + pad
        for w_ in ln.split():
            ww = f.measureText(w_ + " ")
            wa = clamp(reveal - n)
            if n in marks:
                hk = ease((t - 0.6 - min(2.2, dur * 0.35)) / 0.5)
                if hk > 0:
                    c.drawRect(skia.Rect(x - 4, y - 46, x - 4 + (ww + 4) * hk, y + 12), paint(AMBER, 0.85 * a))
            text(c, w_, x, y, f, paint((22, 22, 24), a * wa))
            x += ww
            n += 1
    fy = y0 + ch - pad + 18
    c.drawLine(x0 + pad, fy - 30, x0 + cw - pad, fy - 30, paint((60, 60, 60), 0.35 * a, stroke=1.2))
    text(c, e.get("src", ""), x0 + pad, fy, font("mono", 17), paint((70, 70, 72), a), track=1.5)
    c.restore()


def draw_timeline(c, e, t, dur):
    items = e["items"]
    n = len(items)
    a0 = ease(t / 0.5)
    if e.get("title"):
        text(c, e["title"], 110, 230, font("mono", 24), paint(AMBER, a0), track=3)
    y = 560
    x0, x1 = 110, W - 110
    prog = ease((t - 0.2) / 1.2)
    c.drawLine(x0, y, x0 + (x1 - x0) * prog, y, paint(INK, 0.35, stroke=2))
    span = max(0.9, min(2.4, (dur - 1.5) / max(n, 1)))
    step = (x1 - x0) / n
    for i, (d, s) in enumerate(items):
        a = ease((t - 0.4 - i * span) / 0.5)
        if a <= 0:
            continue
        x = x0 + i * step + 10
        c.drawLine(x, y - 18, x, y + 18, paint(AMBER, a, stroke=3))
        text(c, d, x, y - 40, font("mono", 24), paint(GREY, a), track=2)
        lines = wrap(s, font("head", 50), step - 40)
        for j, ln in enumerate(lines):
            text(c, ln, x, y + 80 + j * 52 + (1 - a) * 20, font("head", 50), paint(INK, a), track=1)


def draw_list(c, e, t, dur):
    items = e["items"]
    n = len(items)
    f = font("head", 74 if n <= 4 else 62)
    lh = f.getSize() * 1.08
    total = n * lh
    y = H - 160 - total + f.getSize() * 0.8 if e.get("pos", "bl") == "bl" else H / 2 - total / 2
    if e.get("title"):
        text(c, e["title"], 110, y - f.getSize() - 10, font("mono", 24), paint(AMBER, ease(t / 0.5)), track=3)
    span = max(0.45, min(1.6, (dur * 0.65) / max(n, 1)))
    for i, s in enumerate(items):
        a = ease((t - 0.3 - i * span) / 0.45)
        if a <= 0:
            continue
        yy = y + i * lh
        c.drawRect(skia.Rect(110, yy - f.getSize() * 0.72, 116, yy - 4), paint(AMBER, a))
        text(c, s, 136 - (1 - a) * 20, yy, f, paint((0, 0, 0), a * 0.5, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10)), track=1)
        text(c, s, 136 - (1 - a) * 20, yy, f, paint(INK, a), track=1)


def draw_chapter(c, e, t, dur):
    a = ease((t - 0.1) / 0.5)
    text(c, e["num"], 110, H - 330, font("monom", 30), paint(AMBER, a), track=6)
    w = ease((t - 0.2) / 0.8)
    c.drawLine(110, H - 305, 110 + 560 * w, H - 305, paint(AMBER, 0.8, stroke=2))
    f = font("head", 150)
    lines = wrap(e["title"], f, 1500)
    for i, ln in enumerate(lines):
        aa = stagger(t, i, start=0.3)
        text(c, ln, 110, H - 170 + i * 140 - (len(lines) - 1) * 140 + (1 - aa) * 30, f, paint(INK, aa), track=2)


def draw_doc(c, e, t, dur):
    a = ease((t - 0.05) / 0.5)
    pw, ph = 1060, 860
    c.save()
    c.translate(W / 2, H / 2 + 30 + (1 - a) * 60)
    c.rotate(1.4)
    x0, y0 = -pw / 2, -ph / 2
    c.drawRect(skia.Rect(x0 + 14, y0 + 22, x0 + pw + 14, y0 + ph + 22), paint((0, 0, 0), 0.6 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26)))
    sh = skia.GradientShader.MakeRadial((0, 0), pw * 0.8, [col((236, 228, 208), a), col((214, 202, 175), a)])
    c.drawRect(skia.Rect(x0, y0, x0 + pw, y0 + ph), skia.Paint(Shader=sh))
    rng = np.random.default_rng(3)
    for i in range(160):
        c.drawCircle(x0 + rng.random() * pw, y0 + rng.random() * ph, rng.random() * 2.2, paint((120, 100, 70), 0.12 * a))
    fb = font("docb", 34)
    fr = font("doc", 34)
    text(c, e["head"], x0 + 80, y0 + 120, fb, paint((30, 28, 26), a))
    c.drawLine(x0 + 80, y0 + 150, x0 + pw - 80, y0 + 150, paint((30, 28, 26), 0.6 * a, stroke=2))
    # filler redacted lines
    for i in range(3):
        yy = y0 + 210 + i * 46
        c.drawRect(skia.Rect(x0 + 80, yy - 26, x0 + 80 + [620, 820, 480][i], yy + 4), paint((20, 20, 20), 0.85 * a))
    chars_per_s = 38
    tt = max(0, t - 0.5)
    total_chars = int(tt * chars_per_s)
    used = 0
    for i, ln in enumerate(e["lines"]):
        yy = y0 + 400 + i * 62
        nshow = clamp(total_chars - used, 0, len(ln))
        used += len(ln)
        s = ln[: int(nshow)]
        if e.get("hl") is not None and i == e["hl"] and nshow >= len(ln):
            hk = ease((t - 0.5 - used / chars_per_s) / 0.5)
            c.drawRect(skia.Rect(x0 + 74, yy - 34, x0 + 74 + (fr.measureText(ln) + 12) * hk, yy + 10), paint(AMBER, 0.75 * a))
        text(c, s, x0 + 80, yy, fr, paint((28, 26, 24), a))
    for i in range(2):
        yy = y0 + 400 + (len(e["lines"]) + i) * 62 + 30
        c.drawRect(skia.Rect(x0 + 80, yy - 26, x0 + 80 + [700, 380][i], yy + 4), paint((20, 20, 20), 0.85 * a))
    if e.get("stamp"):
        ts = 0.5 + len("".join(e["lines"])) / chars_per_s + 0.4
        k = clamp((t - ts) / 0.22)
        if k > 0:
            sc = 1.8 - 0.8 * ease(k)
            c.save()
            c.translate(x0 + pw - 270, y0 + 260)
            c.rotate(-12)
            c.scale(sc, sc)
            fs = font("docb", 64)
            w = fs.measureText(e["stamp"]) + 50
            pr = paint(RED, 0.85 * k, stroke=6)
            c.drawRect(skia.Rect(-w / 2, -55, w / 2, 30), pr)
            text(c, e["stamp"], 0, 0, fs, paint(RED, 0.85 * k), align="c")
            c.restore()
    c.restore()


def draw_compare(c, e, t, dur):
    a = ease(t / 0.5)
    c.drawLine(W / 2, 260, W / 2, 260 + 560 * ease(t / 0.8), paint(INK, 0.25, stroke=2))
    for side, (title, items) in enumerate(((e["lt"], e["litems"]), (e["rt"], e["ritems"]))):
        x = 160 if side == 0 else W / 2 + 90
        st = 0.2 + side * max(1.0, dur * 0.3)
        aa = ease((t - st) / 0.5)
        text(c, title, x, 330, font("monom", 28), paint(AMBER if side == 0 else RED, aa), track=3)
        for i, s in enumerate(items):
            ai = ease((t - st - 0.3 - i * 0.35) / 0.45)
            text(c, s, x + (1 - ai) * 20, 450 + i * 92, font("head", 72), paint(INK, ai), track=1)


def draw_hand(c, e, t, dur):
    f = font("hand", 82)
    lines = e["lines"]
    y0 = H / 2 - len(lines) * 92 / 2 + 60
    per = max(0.5, (dur * 0.7) / len(lines))
    for i, ln in enumerate(lines):
        k = clamp((t - 0.3 - i * per) / (per * 0.9))
        if k <= 0:
            continue
        w = f.measureText(ln)
        c.save()
        x = W / 2 - w / 2
        c.clipRect(skia.Rect(x - 10, y0 + i * 92 - 90, x + (w + 20) * k, y0 + i * 92 + 30))
        text(c, ln, x, y0 + i * 92, f, paint((240, 240, 236), 0.92))
        c.restore()


def draw_grid(c, e, t, dur):
    cells = e["cells"]
    for i, (n, lab) in enumerate(cells):
        cx = W / 2 + (-1 if i % 2 == 0 else 1) * 420
        cy = 390 + (i // 2) * 300
        a = ease((t - 0.2 - i * 0.6) / 0.5)
        text(c, num_anim(n, t - i * 0.6), cx, cy + 60, font("head", 150), paint(INK, a), align="c")
        text(c, lab, cx, cy + 115, font("mono", 24), paint(AMBER, a), align="c", track=3)
    if e.get("note"):
        text(c, e["note"], W / 2, H - 120, font("mono", 18), paint(GREY, ease((t - 2) / 0.5)), align="c", track=2)


def draw_title(c, e, t, dur, title):
    a = ease(t / 0.6) * (1 - ease((t - dur + 0.5) / 0.5))
    text(c, "OBSIDIAN FILES", W / 2, 330, font("monom", 28), paint(AMBER, a), align="c", track=10)
    f = font("head", 96)
    parts = re.split(r"(?<=\.)\s+", title)
    for i, p in enumerate(parts):
        aa = stagger(t, i, gap=0.3, start=0.4) * a / max(a, 1e-3) * a
        lines = wrap(p.upper(), f, 1600)
        for j, ln in enumerate(lines):
            y = 480 + i * 200 + j * 96
            text(c, ln, W / 2, y, f, paint(INK if i == 0 else RED, aa), align="c", track=2)


def draw_subscribe(c, e, t, dur):
    a = ease(t / 0.5)
    text(c, "MOST VIEWERS AREN'T SUBSCRIBED", W / 2, 330, font("mono", 26), paint(GREY, a), align="c", track=4)
    k = back((t - 0.4) / 0.6)
    bw, bh = 640 * k, 150 * k
    clicked = t > 2.6
    cc = (60, 60, 60) if clicked else RED
    c.drawRoundRect(skia.Rect(W / 2 - bw / 2, 520 - bh / 2, W / 2 + bw / 2, 520 + bh / 2), 18, 18, paint(cc, ease((t - 0.4) / 0.3)))
    if k > 0.6:
        text(c, "SUBSCRIBED" if clicked else "SUBSCRIBE", W / 2, 520 + 34, font("head", 96), paint(INK, clamp((k - 0.6) / 0.4)), align="c", track=3)
    # cursor
    if 1.4 < t < 3.6:
        p = ease((t - 1.4) / 1.0)
        cx = W / 2 + 500 - 380 * p
        cy = 820 - 280 * p
        s = 0.85 if 2.5 < t < 2.7 else 1.0
        path = skia.Path()
        pts = [(0, 0), (0, 44), (11, 34), (19, 52), (26, 49), (18, 31), (33, 31)]
        path.moveTo(cx + pts[0][0] * s, cy + pts[0][1] * s)
        for px, py in pts[1:]:
            path.lineTo(cx + px * s, cy + py * s)
        path.close()
        c.drawPath(path, paint(INK))
        c.drawPath(path, paint((0, 0, 0), 1, stroke=2))
    text(c, "IT'S FREE · IT'S HOW THE NEXT FILE FINDS YOU", W / 2, 720, font("head", 54), paint(INK, ease((t - 1.0) / 0.5)), align="c", track=2)


def draw_depth(c, e, t, dur):
    """Pickaxe cross-section: ~100 m (300 ft) to the halls vs ~200 ft bomb penetration (estimates)."""
    gx0, gx1 = 260, 1660
    top = 300
    px_per_ft = 1.65  # 330 ft -> ~545 px
    a = ease(t / 0.6)
    # mountain profile
    path = skia.Path()
    path.moveTo(gx0, top + 40)
    for i in range(0, 101):
        x = gx0 + (gx1 - gx0) * i / 100
        y = top + 40 - 150 * math.exp(-((i - 50) / 22) ** 2) - 12 * math.sin(i * 0.7)
        path.lineTo(x, y)
    path.lineTo(gx1, top + 620)
    path.lineTo(gx0, top + 620)
    path.close()
    sh = skia.GradientShader.MakeLinear([(0, top - 120), (0, top + 620)], [col((70, 64, 58), a), col((28, 26, 25), a)])
    c.drawPath(path, skia.Paint(Shader=sh, AntiAlias=True))
    # rock texture
    rng = np.random.default_rng(5)
    for i in range(260):
        x = gx0 + rng.random() * (gx1 - gx0)
        y = top + 60 + rng.random() * 540
        c.drawCircle(x, y, 1 + rng.random() * 3, paint((90, 84, 78), 0.35 * a))
    surf_y = top - 110  # summit approx
    # depth scale
    for ft in range(0, 331, 50):
        y = surf_y + ft * px_per_ft
        c.drawLine(gx0 - 40, y, gx0 - 20, y, paint(GREY, a, stroke=2))
        text(c, f"{ft} FT", gx0 - 50, y + 8, font("mono", 20), paint(GREY, a), align="r")
    # halls at ~300 ft
    hk = ease((t - 0.8) / 0.6)
    hy = surf_y + 300 * px_per_ft
    for dx in (20, 200, 380):
        c.drawRoundRect(skia.Rect(W / 2 + dx, hy - 34, W / 2 + dx + 150, hy + 20), 8, 8, paint(AMBER, 0.9 * hk))
    text(c, "DEEPEST HALLS · ~100 M / ~300 FT (EST.)", W / 2 + 290, hy + 80, font("head", 40), paint(AMBER, hk), align="c", track=1)
    # bomb penetration (from the summit)
    bk = ease((t - 2.0) / 1.6)
    by = surf_y + 200 * px_per_ft * bk
    bx = W / 2 - 40
    if bk > 0:
        c.drawLine(bx, surf_y - 80, bx, by, paint(RED, 0.9, stroke=6))
        tri = skia.Path()
        tri.moveTo(bx - 16, by - 10)
        tri.lineTo(bx + 16, by - 10)
        tri.lineTo(bx, by + 18)
        tri.close()
        c.drawPath(tri, paint(RED))
    if bk >= 1:
        k2 = ease((t - 3.7) / 0.5)
        text(c, "HEAVIEST US CONVENTIONAL BOMB", bx - 30, by - 30, font("head", 40), paint(RED, k2), align="r", track=1)
        text(c, "~200 FT (EST.)", bx - 30, by + 14, font("head", 40), paint(INK, k2), align="r", track=1)
        k3 = ease((t - 4.6) / 0.6)
        c.drawLine(bx, by + 30, bx, hy - 10, paint(INK, 0.8 * k3, stroke=2, PathEffect=skia.DashPathEffect.Make([10, 8], 0)))
        text(c, "~100 FT OF ROCK LEFT", bx - 30, (by + hy) / 2 + 30, font("head", 40), paint(INK, k3), align="r", track=1)
    text(c, "PICKAXE MOUNTAIN · CROSS-SECTION", 110, 150, font("mono", 24), paint(AMBER, a), track=3)


def draw_dial(c, e, t, dur):
    cx, cy, r = W / 2 - 300, 560, 260
    a = ease(t / 0.5)
    c.drawCircle(cx, cy, r + 14, paint((40, 44, 50), a))
    c.drawCircle(cx, cy, r, paint((20, 23, 27), a))
    c.drawCircle(cx, cy, r, paint(INK, 0.4 * a, stroke=3))
    vals = ["0.3", "1.5", "10", "50"]
    angs = [-135, -45, 45, 135]
    for v, ang in zip(vals, angs):
        rad = math.radians(ang - 90)
        x, y = cx + math.cos(rad) * (r - 70), cy + math.sin(rad) * (r - 70)
        text(c, v, x, y + 20, font("head", 64), paint(INK, a), align="c")
        c.drawLine(cx + math.cos(rad) * (r - 18), cy + math.sin(rad) * (r - 18), cx + math.cos(rad) * r, cy + math.sin(rad) * r, paint(AMBER, a, stroke=5))
    # needle cycles positions
    seq_t = max(0, t - 1.2)
    idx = min(3, int(seq_t / 1.1))
    frac = ease((seq_t - idx * 1.1) / 0.4)
    a0 = angs[max(0, idx - 1)] if idx > 0 else angs[0]
    ang = a0 + (angs[idx] - a0) * frac if idx > 0 else angs[0]
    rad = math.radians(ang - 90)
    c.drawLine(cx, cy, cx + math.cos(rad) * (r - 110), cy + math.sin(rad) * (r - 110), paint(RED, a, stroke=10, StrokeCap=skia.Paint.kRound_Cap))
    c.drawCircle(cx, cy, 22, paint(RED, a))
    text(c, "KT", cx, cy + 120, font("mono", 30), paint(GREY, a), align="c", track=6)
    tx = W / 2 + 60
    text(c, "B61-12", tx, 420, font("head", 150), paint(INK, ease((t - 0.3) / 0.5)), track=2)
    text(c, "SELECTABLE YIELD · KILOTONS", tx, 490, font("mono", 26), paint(AMBER, ease((t - 0.6) / 0.5)), track=3)
    lines = ["0.3 · 1.5 · 10 · 50", "BURIES ITSELF A FEW METERS", "BEFORE DETONATING"]
    for i, l in enumerate(lines):
        text(c, l, tx, 600 + i * 70, font("head", 58), paint(INK, ease((t - 1.4 - i * 0.6) / 0.5)), track=1)


def draw_section(c, e, t, dur):
    """earth penetrator: ground opens, fallout goes up (schematic)."""
    gy = 640
    a = ease(t / 0.5)
    sh = skia.GradientShader.MakeLinear([(0, gy), (0, H)], [col((60, 54, 48), a), col((20, 18, 17), a)])
    c.drawRect(skia.Rect(0, gy, W, H), skia.Paint(Shader=sh))
    c.drawLine(0, gy, W, gy, paint((120, 110, 100), a, stroke=3))
    bx = W / 2
    pen = ease((t - 0.6) / 0.9)
    by = gy - 400 + 460 * pen
    if t < 2.2:
        c.save()
        c.translate(bx, by)
        c.drawRoundRect(skia.Rect(-14, -110, 14, 0), 12, 12, paint((180, 182, 186)))
        c.restore()
    if pen >= 1:
        text(c, "A FEW METERS DOWN", bx + 60, gy + 60, font("head", 44), paint(INK, ease((t - 1.6) / 0.4)), track=1)
    bt = t - 2.2
    if bt > 0:
        r = 30 + 230 * ease(bt / 1.4)
        fl = math.exp(-bt * 2.2)
        shb = skia.GradientShader.MakeRadial((bx, gy + 60), r, [col((255, 245, 220), 0.95), col((255, 140, 60), 0.7), col((120, 30, 10), 0)], [0, 0.45, 1])
        c.drawCircle(bx, gy + 60, r, skia.Paint(Shader=shb))
        if fl > 0.02:
            c.drawRect(skia.Rect(0, 0, W, H), paint((255, 240, 220), fl * 0.6))
        # cracks
        rng = np.random.default_rng(9)
        ck = ease((bt - 0.3) / 0.8)
        for i in range(9):
            ang = -math.pi / 2 + (rng.random() - 0.5) * 2.4
            L = (120 + 220 * rng.random()) * ck
            p = skia.Path()
            p.moveTo(bx, gy + 40)
            x, y = bx, gy + 40
            for s in range(6):
                x += math.cos(ang + (rng.random() - 0.5)) * L / 6
                y += abs(math.sin(ang + (rng.random() - 0.5))) * L / 6 * (1 if i % 2 else -0.15)
                p.lineTo(x, max(gy, y))
            c.drawPath(p, paint((255, 160, 80), 0.7 * ck, stroke=3))
        # plume
        pk = ease((bt - 0.8) / 3.5)
        for i in range(70):
            u = (i / 70)
            hh = pk * (520 * u)
            spread = 40 + 220 * u * u * pk
            x = bx + (rng.random() - 0.5) * spread + math.sin(t * 0.7 + i) * 10
            y = gy - hh + (rng.random() - 0.5) * 30
            rr = 30 + 60 * u * pk
            c.drawCircle(x, y, rr, paint((95, 85, 78), 0.18 * pk))
        if bt > 1.6:
            text(c, "CANNOT BE CONTAINED", 110, 200, font("head", 96), paint(INK, ease((bt - 1.6) / 0.5)), track=2)
            text(c, "NATIONAL ACADEMIES OF SCIENCES · 2005", 110, 250, font("mono", 22), paint(AMBER, ease((bt - 1.9) / 0.5)), track=3)
        if bt > 3.2:
            text(c, "FALLOUT", bx + 280, gy - 380, font("head", 64), paint(RED, ease((bt - 3.2) / 0.5)), track=3)


def draw_end(c, e, t, dur, logo=None):
    a = ease(t / 0.6)
    if logo is not None:
        s = 220
        c.drawImageRect(logo, skia.Rect(W / 2 - s / 2, 150, W / 2 + s / 2, 150 + s), SAMP, paint(a=a))
    text(c, "THAT'S THIS FILE.", W / 2, 470, font("head", 80), paint(INK, a), align="c", track=3)
    # end-screen slots (YouTube end-screen elements go here)
    for i, lab in enumerate(("NEXT FILE", "SUBSCRIBE")):
        x = W / 2 - 560 + i * 600
        k = ease((t - 0.5 - i * 0.3) / 0.5)
        rect = skia.Rect(x, 560, x + 520, 560 + 292)
        c.drawRoundRect(rect, 10, 10, paint(INK, 0.35 * k, stroke=2))
        text(c, lab, x + 260, 560 + 160, font("monom", 28), paint(AMBER if i == 0 else RED, k), align="c", track=6)


FG = {"head": draw_head, "stat": draw_stat, "quote": draw_quote, "timeline": draw_timeline, "list": draw_list,
      "chapter": draw_chapter, "doc": draw_doc, "compare": draw_compare, "hand": draw_hand, "grid": draw_grid,
      "subscribe": draw_subscribe, "depth": draw_depth, "dial": draw_dial, "section": draw_section}


def draw_tag(c, tag, t):
    if not tag:
        return
    a = ease((t - 0.3) / 0.6) * 0.62
    text(c, tag.upper(), 60, H - 44, font("mono", 15), paint(INK, a), track=1.8)


def draw_date(c, date, t):
    if not date:
        return
    a = ease((t - 0.2) / 0.5)
    text(c, date, W - 60, 76, font("monom", 24), paint(INK, a * 0.85), align="r", track=3)
