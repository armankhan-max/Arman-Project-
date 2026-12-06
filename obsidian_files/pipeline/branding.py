"""Channel branding for OBSIDIAN FILES: logo, banner, watermark, and episode thumbnails.

Usage: python branding.py logo|banner|thumb <episode_dir>
"""
import math
import os
import sys

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dossier as D  # noqa: E402

OUT = os.path.join(HERE, "..", "branding")


def shard(c, cx, cy, s, glow=True):
    """Faceted obsidian shard: a tall hexagonal crystal with an amber fracture line."""
    pts = [(0, -1.0), (0.52, -0.42), (0.46, 0.62), (0, 1.0), (-0.5, 0.58), (-0.55, -0.38)]
    P = [(cx + x * s, cy + y * s) for x, y in pts]
    core = (cx + 0.06 * s, cy + 0.02 * s)
    facets = [(P[i], P[(i + 1) % 6]) for i in range(6)]
    tones = [(58, 62, 70), (30, 33, 38), (16, 18, 22), (22, 24, 29), (40, 44, 51), (70, 75, 84)]
    if glow:
        sh = skia.GradientShader.MakeRadial((cx, cy), s * 1.5, [D.col(D.AMBER, 0.22), D.col(D.AMBER, 0.0)])
        c.drawCircle(cx, cy, s * 1.5, skia.Paint(Shader=sh))
    for (a, b), tcol in zip(facets, tones):
        p = skia.Path()
        p.moveTo(*core)
        p.lineTo(*a)
        p.lineTo(*b)
        p.close()
        sh = skia.GradientShader.MakeLinear([a, core], [D.col(tcol), D.col(tuple(int(v * 0.55) for v in tcol))])
        c.drawPath(p, skia.Paint(Shader=sh, AntiAlias=True))
        c.drawLine(*core, *a, D.paint((120, 126, 136), 0.35, stroke=max(1, s * 0.008)))
    outline = skia.Path()
    outline.addPoly(P, True)
    c.drawPath(outline, D.paint((150, 156, 166), 0.55, stroke=max(1.5, s * 0.012)))
    # amber fracture
    fr = [(-0.18, -0.62), (-0.02, -0.18), (-0.14, 0.08), (0.08, 0.42), (0.02, 0.7)]
    path = skia.Path()
    path.moveTo(cx + fr[0][0] * s, cy + fr[0][1] * s)
    for x, y in fr[1:]:
        path.lineTo(cx + x * s, cy + y * s)
    c.drawPath(path, D.paint(D.AMBER, 0.45, stroke=s * 0.05, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s * 0.03)))
    c.drawPath(path, D.paint((255, 200, 120), 1.0, stroke=max(1.5, s * 0.016)))


def logo():
    os.makedirs(OUT, exist_ok=True)
    S = 1024
    s = skia.Surface(S, S)
    c = s.getCanvas()
    sh = skia.GradientShader.MakeRadial((S / 2, S * 0.45), S * 0.75, [D.col((26, 31, 38)), D.col((8, 10, 13))])
    c.drawRect(skia.Rect(0, 0, S, S), skia.Paint(Shader=sh))
    shard(c, S / 2, S * 0.43, S * 0.27)
    D.text(c, "OBSIDIAN", S / 2, S * 0.83, D.font("head", 150), D.paint(D.INK), align="c", track=10)
    D.text(c, "FILES", S / 2, S * 0.915, D.font("monom", 52), D.paint(D.AMBER), align="c", track=26)
    img = s.makeImageSnapshot()
    img.save(os.path.join(OUT, "logo_1024.png"), skia.kPNG)
    img.resize(512, 512, skia.SamplingOptions(skia.CubicResampler.Mitchell())).save(os.path.join(OUT, "logo_512.png"), skia.kPNG)
    img.resize(800, 800, skia.SamplingOptions(skia.CubicResampler.Mitchell())).save(os.path.join(OUT, "profile_800.png"), skia.kPNG)
    # watermark (transparent, 150x150 for YouTube branding watermark)
    w = skia.Surface(300, 300)
    wc = w.getCanvas()
    wc.clear(skia.ColorTRANSPARENT)
    shard(wc, 150, 140, 105, glow=False)
    w.makeImageSnapshot().resize(150, 150, skia.SamplingOptions(skia.CubicResampler.Mitchell())).save(os.path.join(OUT, "watermark_150.png"), skia.kPNG)
    print("logo done")


def banner():
    Wb, Hb = 2560, 1440
    s = skia.Surface(Wb, Hb)
    c = s.getCanvas()
    night = os.path.join(HERE, "..", "videos", "ep01_textile_to_radiation", "assets", "sat", "night_mideast.jpg")
    c.clear(D.col((6, 8, 11)))
    if os.path.exists(night):
        img = D.image(night)
        c.drawImageRect(img, skia.Rect(0, 0, Wb, Hb), D.SAMP, D.paint(a=0.55))
    sh = skia.GradientShader.MakeLinear([(0, 0), (Wb, 0)], [D.col((0, 0, 0), 0.92), D.col((0, 0, 0), 0.35), D.col((0, 0, 0), 0.92)], [0, 0.5, 1])
    c.drawRect(skia.Rect(0, 0, Wb, Hb), skia.Paint(Shader=sh))
    # safe area 1546x423 centered
    cx, cy = Wb / 2, Hb / 2
    shard(c, cx - 560, cy, 150)
    D.text(c, "OBSIDIAN FILES", cx - 400, cy + 40, D.font("head", 190), D.paint(D.INK), track=8)
    D.text(c, "WHAT THE RECORD SAYS · WHERE IT STOPS · WHAT NOBODY CAN PROVE", cx - 395, cy + 120, D.font("monom", 30), D.paint(D.AMBER), track=4)
    D.text(c, "NEW FILES EVERY WEEK", cx - 395, cy - 130, D.font("mono", 24), D.paint(D.GREY), track=8)
    s.makeImageSnapshot().save(os.path.join(OUT, "banner_2560x1440.png"), skia.kPNG)
    print("banner done")


def arrow(c, x0, y0, x1, y1, w=16, colr=D.RED):
    ang = math.atan2(y1 - y0, x1 - x0)
    L = math.hypot(x1 - x0, y1 - y0)
    c.save()
    c.translate(x0, y0)
    c.rotate(math.degrees(ang))
    p = skia.Path()
    p.moveTo(0, -w * 0.35)
    p.lineTo(L - w * 2.4, -w * 0.5)
    p.lineTo(L - w * 2.6, -w * 1.5)
    p.lineTo(L, 0)
    p.lineTo(L - w * 2.6, w * 1.5)
    p.lineTo(L - w * 2.4, w * 0.5)
    p.lineTo(0, w * 0.35)
    p.close()
    c.drawPath(p, D.paint((0, 0, 0), 0.5, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8)))
    c.drawPath(p, D.paint(colr))
    c.restore()


def thumb_text(c, white, red, x, y, size=150):
    fw = D.font("head", size)
    for i, ln in enumerate(white):
        D.text(c, ln, x + 4, y + i * size * 0.92 + 6, fw, D.paint((0, 0, 0), 0.7, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10)), track=2)
        D.text(c, ln, x, y + i * size * 0.92, fw, D.paint((255, 255, 255)), track=2)
    yr = y + len(white) * size * 0.92 + size * 0.1
    w = D.tw(red, fw, 2) + 44
    c.drawRect(skia.Rect(x - 18, yr - size * 0.86, x - 18 + w, yr + size * 0.14), D.paint((214, 25, 32)))
    D.text(c, red, x + 4, yr, fw, D.paint((255, 255, 255)), track=2)


def grade_bg(c, path, Wt, Ht, zoom=1.0, ox=0.5, oy=0.5, dark=0.25):
    img = D.image(path)
    iw, ih = img.width(), img.height()
    z = max(Wt / iw, Ht / ih) * zoom
    w, h = iw * z, ih * z
    x0, y0 = (Wt - w) * ox, (Ht - h) * oy
    c.drawImageRect(img, skia.Rect(x0, y0, x0 + w, y0 + h), D.SAMP, D.paint())
    c.drawRect(skia.Rect(0, 0, Wt, Ht), D.paint((0, 0, 0), dark))
    sh = skia.GradientShader.MakeLinear([(0, 0), (Wt * 0.6, 0)], [D.col((0, 0, 0), 0.75), D.col((0, 0, 0), 0)])
    c.drawRect(skia.Rect(0, 0, Wt, Ht), skia.Paint(Shader=sh))


def thumbs(ep):
    R = os.path.join(ep, "assets", "renders")
    out = os.path.join(ep, "thumbnails")
    os.makedirs(out, exist_ok=True)
    Wt, Ht = 1920, 1080
    specs = [
        ("A_not_a_textile_plant", "dome_dusk", (["IT WAS NEVER A"], "TEXTILE PLANT"), (1.35, 0.62, 0.55), (1010, 520, 1330, 560)),
        ("B_iran_ready_for_radiation", "tablets", (["IRAN IS GETTING"], "READY FOR THIS"), (1.15, 0.7, 0.4), (1000, 600, 1290, 430)),
        ("C_what_is_underneath", "schematic_bottom", (["WHAT'S ON THE"], "BOTTOM FLOOR?"), (1.25, 0.75, 0.6), (980, 640, 1240, 860)),
    ]
    for name, bg, (white, red), (zoom, ox, oy), arr in specs:
        s = skia.Surface(Wt, Ht)
        c = s.getCanvas()
        grade_bg(c, os.path.join(R, bg + ".png"), Wt, Ht, zoom, ox, oy)
        thumb_text(c, white, red, 80, 230, 190)
        arrow(c, *arr, w=22)
        img = s.makeImageSnapshot()
        img.save(os.path.join(out, f"thumb_{name}_1920x1080.png"), skia.kPNG)
        img.resize(1280, 720, skia.SamplingOptions(skia.CubicResampler.Mitchell())).save(os.path.join(out, f"thumb_{name}_1280x720.png"), skia.kPNG)
        print("thumb", name)


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "logo":
        logo()
    elif what == "banner":
        banner()
    elif what == "thumb":
        thumbs(sys.argv[2])
