"""Environments, drawn once per worker into a cached image (with optional depth-of-field blur)."""
import math
import random

import skia

from core import (W, H, C, P, INK, clamp, lerp, mix, rect, grad_rect, rrect, circle, ellipse, line, path_poly,
                  shader_paint, linear, radial, text, glow, soft_shadow)

MX, MY = 240, 135          # margin drawn around the 1920x1080 world so camera moves never show edges
SW, SH = W + 2 * MX, H + 2 * MY
FLOOR_Y = 760


def floor_planks(c, y0, top, bot, plank="#00000010", vx=960, n=22):
    grad_rect(c, -MX, y0, SW, H + MY - y0, top, bot)
    for i in range(-n, n + 1):
        x = vx + i * 140
        c.drawLine(vx + (x - vx) * 0.35, y0, x * 1.0 + (x - vx) * 1.4, H + MY, P("#000000", 2, 0.08))
    for k in range(6):
        y = y0 + (H + MY - y0) * (k / 6) ** 1.6
        c.drawLine(-MX, y, W + MX, y, P("#000000", 1.5, 0.05))
    # contact shadow along the wall
    grad_rect(c, -MX, y0, SW, 40, "#1d1430", "#1d1430", a=0.0)
    c.drawRect(skia.Rect.MakeLTRB(-MX, y0, W + MX, y0 + 50), shader_paint(linear(0, y0, 0, y0 + 50,
                                                                                 ["#1d1430", "#1d1430"],
                                                                                 None, 0.18)))
    c.drawRect(skia.Rect.MakeLTRB(-MX, y0, W + MX, y0 + 50),
               shader_paint(linear(0, y0, 0, y0 + 50, ["#000000", "#00000000"])) if False else P("#000000", a=0.0))


def baseboard(c, y0, col="#f4f0f8"):
    rect(c, -MX, y0 - 26, SW, 26, col)
    line(c, -MX, y0 - 26, W + MX, y0 - 26, "#000000", 2, 0.08)
    c.drawRect(skia.Rect.MakeLTRB(-MX, y0, W + MX, y0 + 36), shader_paint(
        skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y0 + 36)],
                                       [C("#1b1030", 0.22), C("#1b1030", 0.0)])))


def wall(c, top, bot, y1=FLOOR_Y):
    grad_rect(c, -MX, -MY, SW, y1 + MY, top, bot)


def window(c, x, y, w, h, sky=("#9fd3ff", "#e8f6ff"), night=False, curtains="#f2b8c6", t=0):
    rrect(c, x - 14, y - 14, w + 28, h + 28, 8, "#f7f3fb", stroke=INK, sw=4)
    if night:
        grad_rect(c, x, y, w, h, "#0d1638", "#24306a")
        circle(c, x + w * 0.72, y + h * 0.28, 34, "#fff6d8")
        glow(c, x + w * 0.72, y + h * 0.28, 110, "#fff6d8", 0.35)
        rnd = random.Random(int(x))
        for _ in range(18):
            circle(c, x + rnd.random() * w, y + rnd.random() * h * 0.6, 2, "#ffffff", 0.8)
    else:
        grad_rect(c, x, y, w, h, sky[0], sky[1])
        for k in range(3):
            ellipse(c, x + w * (0.2 + 0.3 * k), y + h * (0.3 + 0.1 * k), 60, 22, "#ffffff", 0.85)
        # rooftops
        for k in range(5):
            rect(c, x + k * w / 5, y + h * 0.72 - (k % 2) * 30, w / 5 - 6, h * 0.3, "#c9d6ea")
    line(c, x + w / 2, y, x + w / 2, y + h, "#f7f3fb", 10)
    line(c, x, y + h / 2, x + w, y + h / 2, "#f7f3fb", 10)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P(INK, 4))
    if curtains:
        for sgn, cx_ in ((-1, x - 40), (1, x + w + 40)):
            p = skia.Path()
            p.moveTo(cx_ - 55, y - 40)
            p.lineTo(cx_ + 55, y - 40)
            p.quadTo(cx_ + 30, y + h * 0.6, cx_ + 60, y + h + 60)
            p.lineTo(cx_ - 60, y + h + 60)
            p.quadTo(cx_ - 20, y + h * 0.5, cx_ - 55, y - 40)
            c.drawPath(p, P(curtains))
            for k in range(3):
                c.drawLine(cx_ - 30 + k * 30, y - 30, cx_ - 36 + k * 34, y + h + 50, P(mix(curtains, "#000000", 0.2),
                                                                                    3, 0.6))
            c.drawPath(p, P(INK, 4))
        line(c, x - 110, y - 42, x + w + 110, y - 42, "#8a6a52", 8)


def light_shaft(c, x, y, w, h, ang=0.55, a=0.22, col="#fff3c4"):
    p = skia.Path()
    p.moveTo(x, y)
    p.lineTo(x + w, y)
    p.lineTo(x + w + h * ang, y + h)
    p.lineTo(x + h * ang, y + h)
    p.close()
    pt = shader_paint(linear(x, y, x + h * ang * 0.5, y + h, [col, col], None, a))
    pt.setShader(skia.GradientShader.MakeLinear([skia.Point(x, y), skia.Point(x + h * ang * 0.4, y + h)],
                                                [C(col, a), C(col, 0)]))
    pt.setBlendMode(skia.BlendMode.kScreen)
    c.drawPath(p, pt)


def frame_pic(c, x, y, w, h, kind="family", col="#c99a5b"):
    rrect(c, x - 10, y - 10, w + 20, h + 20, 4, col, stroke=INK, sw=4)
    grad_rect(c, x, y, w, h, "#ffe6b3", "#ffc9a8")
    if kind == "family":
        # tiny cartoon: mom carrying small lea on shoulders, both smiling
        cx_, cy_ = x + w / 2, y + h * 0.62
        rect(c, cx_ - 18, cy_, 36, h * 0.4, "#3e3b52")
        circle(c, cx_, cy_ - 6, 20, "#ffffff", stroke=INK, sw=2.5)
        c.drawArc(skia.Rect.MakeLTRB(cx_ - 20, cy_ - 26, cx_ + 20, cy_ + 14), 180, 180, True, P("#5e1a2b"))
        circle(c, cx_, cy_ - 30, 8, "#5e1a2b")
        circle(c, cx_, cy_ - 52, 15, "#ffffff", stroke=INK, sw=2.5)
        c.drawArc(skia.Rect.MakeLTRB(cx_ - 15, cy_ - 67, cx_ + 15, cy_ - 37), 180, 180, True, P("#4b2a26"))
        for (yy, rr) in ((cy_ - 2, 20), (cy_ - 48, 15)):
            c.drawArc(skia.Rect.MakeLTRB(cx_ - 7, yy - 2, cx_ + 7, yy + 8), 0, 180, False, P(INK, 2.5))
    elif kind == "family2":
        cx_, cy_ = x + w / 2, y + h * 0.62
        for dx, hc, rr in ((-24, "#5e1a2b", 20), (22, "#4b2a26", 17)):
            rect(c, cx_ + dx - 16, cy_ + 10, 32, h * 0.4, "#3e3b52" if dx < 0 else "#25b8a8")
            circle(c, cx_ + dx, cy_ - 6, rr, "#ffffff", stroke=INK, sw=2.5)
            c.drawArc(skia.Rect.MakeLTRB(cx_ + dx - rr, cy_ - 6 - rr, cx_ + dx + rr, cy_ - 6 + rr), 180, 180, True,
                      P(hc))
            c.drawArc(skia.Rect.MakeLTRB(cx_ + dx - 8, cy_ - 4, cx_ + dx + 8, cy_ + 8), 0, 180, False, P(INK, 2.5))
    elif kind == "art":
        circle(c, x + w * 0.3, y + h * 0.35, h * 0.18, "#ffcf4a")
        p = path_poly([(x, y + h), (x + w * 0.45, y + h * 0.45), (x + w, y + h)])
        c.drawPath(p, P("#7bc96f"))
    elif kind == "cert":
        rect(c, x, y, w, h, "#fffdf6")
        for k in range(4):
            line(c, x + 14, y + 20 + k * 14, x + w - 14, y + 20 + k * 14, "#9a8f7a", 3)


def plant(c, x, y, s=1.0):
    rrect(c, x - 34 * s, y - 60 * s, 68 * s, 60 * s, 10 * s, "#e07a4f", stroke=INK, sw=4)
    for k in range(7):
        a = math.radians(-150 + k * 20)
        ex, ey = x + math.cos(a) * 90 * s, y - 60 * s + math.sin(a) * 110 * s
        p = skia.Path()
        p.moveTo(x, y - 60 * s)
        p.quadTo((x + ex) / 2 + 20 * s, (y - 60 * s + ey) / 2, ex, ey)
        p.quadTo((x + ex) / 2 - 20 * s, (y - 60 * s + ey) / 2, x, y - 60 * s)
        c.drawPath(p, P("#4f9d5a"))
        c.drawPath(p, P(INK, 3))


def door(c, x, y, w, h, col="#f3efe9", open_=0.0, dark="#3a2f4a"):
    rect(c, x - 16, y - 16, w + 32, h + 16, "#e6dfd3")
    c.drawRect(skia.Rect.MakeXYWH(x - 16, y - 16, w + 32, h + 16), P(INK, 4))
    rect(c, x, y, w, h, dark)
    ow = w * (1 - 0.85 * open_)
    p = path_poly([(x, y), (x + ow, y + 10 * open_), (x + ow, y + h - 10 * open_), (x, y + h)])
    c.drawPath(p, P(col))
    c.drawPath(p, P(INK, 4))
    if open_ < 0.6:
        circle(c, x + ow - 26, y + h * 0.52, 9, "#d4a84a", stroke=INK, sw=3)
        rrect(c, x + 24, y + 30, ow - 48, h * 0.35, 6, mix(col, "#000000", 0.05), stroke=mix(col, "#000000", 0.2),
              sw=3)


def bed(c, x, y, w, h, blanket="#25b8a8", pillow="#ffffff", frame_c="#a8784e"):
    rrect(c, x - 20, y - h * 0.95, 60, h * 1.2, 16, frame_c, stroke=INK, sw=4)
    rrect(c, x, y - h * 0.45, w, h * 0.7, 18, "#ffffff", stroke=INK, sw=4)
    rrect(c, x + 30, y - h * 0.62, 170, 70, 30, pillow, stroke=INK, sw=4)
    p = skia.Path()
    p.moveTo(x + 150, y - h * 0.42)
    p.quadTo(x + w * 0.6, y - h * 0.55, x + w + 6, y - h * 0.4)
    p.lineTo(x + w + 6, y + h * 0.28)
    p.lineTo(x + 140, y + h * 0.28)
    p.close()
    c.drawPath(p, shader_paint(linear(x, y - h * 0.5, x, y + h * 0.3, [mix(blanket, "#ffffff", 0.15), blanket])))
    c.drawPath(p, P(INK, 4))
    for k in range(3):
        c.drawLine(x + 220 + k * 120, y - h * 0.4, x + 200 + k * 130, y + h * 0.25, P(mix(blanket, "#000000", 0.15),
                                                                                    3, 0.6))
    rrect(c, x - 10, y + h * 0.25, w + 30, 40, 10, frame_c, stroke=INK, sw=4)


def desk(c, x, y, w, col="#c99a6b", h=120):
    rrect(c, x, y - h, w, 26, 6, col, stroke=INK, sw=4)
    rect(c, x + 14, y - h + 26, 18, h - 26, mix(col, "#000000", 0.25))
    rect(c, x + w - 32, y - h + 26, 18, h - 26, mix(col, "#000000", 0.25))


def lamp(c, x, y, on=True, col="#ffcf6b"):
    line(c, x, y, x, y - 90, "#4a4458", 7)
    ellipse(c, x, y, 34, 9, "#4a4458")
    p = path_poly([(x - 46, y - 90), (x + 46, y - 90), (x + 26, y - 150), (x - 26, y - 150)])
    c.drawPath(p, P(col))
    c.drawPath(p, P(INK, 4))
    if on:
        glow(c, x, y - 100, 200, "#ffd98a", 0.35)


def ceiling_lights(c, xs, y=-40, col="#fff7e0"):
    for x in xs:
        rrect(c, x - 90, y, 180, 18, 8, col)
        glow(c, x, y + 30, 220, col, 0.25)


def poster(c, x, y, w, h, bg, fg, rot=0, kind="star"):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    rrect(c, -w / 2, -h / 2, w, h, 6, bg, stroke=INK, sw=4)
    if kind == "star":
        pts = []
        for k in range(10):
            rr = (w * 0.3 if k % 2 == 0 else w * 0.13)
            a = math.radians(-90 + k * 36)
            pts.append((math.cos(a) * rr, math.sin(a) * rr))
        c.drawPath(path_poly(pts), P(fg))
    elif kind == "music":
        circle(c, -10, 20, w * 0.12, fg)
        line(c, w * 0.02, 20, w * 0.02, -h * 0.3, fg, 6)
        line(c, w * 0.02, -h * 0.3, w * 0.22, -h * 0.22, fg, 6)
    elif kind == "lines":
        for k in range(4):
            line(c, -w * 0.35, -h * 0.3 + k * h * 0.18, w * 0.35, -h * 0.3 + k * h * 0.18, fg, 5)
    c.restore()


def fairy_lights(c, x1, x2, y, sag=60, n=14):
    p = skia.Path()
    p.moveTo(x1, y)
    p.quadTo((x1 + x2) / 2, y + sag * 2, x2, y)
    c.drawPath(p, P("#5a5068", 2.5))
    cols = ["#ffd166", "#ff8fab", "#8be9fd", "#b9fbc0"]
    for i in range(n):
        k = (i + 0.5) / n
        bx = lerp(x1, x2, k)
        by = (1 - k) ** 2 * y + 2 * (1 - k) * k * (y + sag * 2) + k * k * y
        glow(c, bx, by + 8, 26, cols[i % 4], 0.5)
        circle(c, bx, by + 8, 6, cols[i % 4])


def shelf(c, x, y, w, books=True):
    rect(c, x, y, w, 16, "#a8784e")
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 16), P(INK, 3))
    if books:
        rnd = random.Random(int(x + y))
        bx = x + 10
        cols = ["#e94f64", "#5d6ee8", "#f4b942", "#25b8a8", "#8d6aa8", "#ff8fab"]
        while bx < x + w - 30:
            bw = rnd.randint(16, 28)
            bh = rnd.randint(60, 90)
            rect(c, bx, y - bh, bw, bh, cols[rnd.randint(0, 5)])
            c.drawRect(skia.Rect.MakeXYWH(bx, y - bh, bw, bh), P(INK, 2.5))
            bx += bw + 2


# ------------------------------------------------------------------ sets
def set_lea_room(c, night=False):
    wall(c, "#c8c0ea", "#a99fd6")
    # wallpaper dots
    for i in range(-2, 24):
        for j in range(-1, 9):
            circle(c, i * 96 + (j % 2) * 48, j * 96, 5, "#ffffff", 0.25)
    window(c, 640, 170, 380, 330, night=night)
    door(c, -160, 250, 240, 510)
    shelf(c, 1180, 300, 260)
    poster(c, 1580, 260, 150, 200, "#ffd6e0", "#ff6f91", 4, "music")
    poster(c, 330, 250, 140, 180, "#d6f5ff", "#4cc9f0", -5, "star")
    fairy_lights(c, 120, 1240, 120)
    baseboard(c, FLOOR_Y)
    floor_planks(c, FLOOR_Y, "#d9a57a", "#b9825a")
    # rug
    ellipse(c, 900, 960, 420, 90, "#ff9fb8", 0.9, stroke=INK, sw=4)
    ellipse(c, 900, 960, 330, 62, "#ffc2d1", 0.9)
    desk(c, 220, 820, 330)
    lamp(c, 300, 700, on=not night)
    rrect(c, 410, 650, 110, 52, 6, "#3a3550", stroke=INK, sw=3)       # laptop
    bed(c, 1300, 820, 560, 200)
    # nightstand + alarm clock
    rrect(c, 1190, 700, 100, 120, 8, "#a8784e", stroke=INK, sw=4)
    rrect(c, 1206, 640, 70, 56, 10, "#2b2840", stroke=INK, sw=3)
    if not night:
        light_shaft(c, 640, 170, 380, 800, 0.55, 0.25)


def set_hallway(c, night=False):
    vx, vy = 960, 470
    grad_rect(c, -MX, -MY, SW, SH, "#efe1cc", "#e2cdb0")
    # back wall
    rect(c, 700, 260, 520, 420, "#f4e6cf")
    c.drawRect(skia.Rect.MakeXYWH(700, 260, 520, 420), P(INK, 3, 0.4))
    door(c, 860, 330, 200, 350, col="#ffffff")
    # side walls
    c.drawPath(path_poly([(-MX, -MY), (700, 260), (700, 680), (-MX, H + MY)]), P("#e6d2b4"))
    c.drawPath(path_poly([(W + MX, -MY), (1220, 260), (1220, 680), (W + MX, H + MY)]), P("#dcc6a6"))
    # floor
    c.drawPath(path_poly([(-MX, H + MY), (700, 680), (1220, 680), (W + MX, H + MY)]), P("#b9825a"))
    c.drawPath(path_poly([(420, H + MY), (840, 680), (1080, 680), (1500, H + MY)]), P("#7a3b52"))
    c.drawPath(path_poly([(470, H + MY), (850, 680), (1070, 680), (1450, H + MY)]), P("#9b4a68", 4))
    # ceiling
    c.drawPath(path_poly([(-MX, -MY), (700, 260), (1220, 260), (W + MX, -MY)]), P("#f7efe3"))
    for k in range(3):
        y = 60 + k * 70
        glow(c, 960, y + 40 * k, 160 - k * 30, "#fff2c8", 0.45)
        ellipse(c, 960, y + 40 * k - 30, 70 - k * 15, 14 - k * 3, "#fff8e8")
    # frames on the left wall (perspective-ish)
    frame_pic(c, 250, 330, 170, 210, "family")
    frame_pic(c, 520, 360, 90, 120, "art", col="#8a6a52")
    frame_pic(c, 1500, 330, 150, 190, "cert", col="#8a6a52")
    c.drawRect(skia.Rect.MakeLTRB(-MX, -MY, W + MX, H + MY), shader_paint(
        radial(960, 470, 1300, ["#000000", "#000000"], [0.4, 1.0], [0.0, 0.35])))


def set_mom_room(c, night=True):
    wall(c, "#7c4a63", "#5e3550")
    for i in range(-2, 22):
        line(c, i * 110, -MY, i * 110, FLOOR_Y, "#ffffff", 2, 0.06)
    window(c, 1340, 170, 300, 300, night=night, curtains="#3e2a48")
    frame_pic(c, 760, 230, 200, 140, "art", col="#c9a25e")
    baseboard(c, FLOOR_Y, "#e8dce6")
    floor_planks(c, FLOOR_Y, "#8c5e45", "#6d4532")
    bed(c, 420, 840, 720, 230, blanket="#8a1f3a", pillow="#f3e8ee", frame_c="#4a2c38")
    rrect(c, 230, 700, 140, 140, 8, "#4a2c38", stroke=INK, sw=4)
    lamp(c, 300, 700, on=True, col="#ffd9a0")
    # stack of bills on the nightstand
    for k in range(5):
        rrect(c, 252 + k * 3, 686 - k * 10, 90, 14, 2, "#fffdf6" if k % 2 else "#ffe3e3", stroke=INK, sw=2)
    rrect(c, 1500, 560, 300, 200, 10, "#4a2c38", stroke=INK, sw=4)   # dresser
    for k in range(3):
        circle(c, 1650, 600 + k * 55, 7, "#d4a84a")


def set_bathroom(c):
    grad_rect(c, -MX, -MY, SW, SH, "#cfe9f2", "#b3d8e6")
    for i in range(-3, 26):
        line(c, i * 90, -MY, i * 90, H + MY, "#ffffff", 3, 0.7)
    for j in range(-2, 16):
        line(c, -MX, j * 90, W + MX, j * 90, "#ffffff", 3, 0.7)
    # mirror frame (reflection drawn by the scene)
    rrect(c, 560, 120, 800, 640, 40, "#e9e4ef", stroke=INK, sw=6)
    rrect(c, 590, 150, 740, 580, 26, "#d9eef6")
    # sink counter
    rrect(c, 420, 820, 1080, 80, 14, "#f6f3f8", stroke=INK, sw=5)
    rect(c, 470, 900, 980, 300, "#e2dce9")
    c.drawRect(skia.Rect.MakeXYWH(470, 900, 980, 300), P(INK, 4))
    ellipse(c, 960, 850, 160, 26, "#dcd3e6", stroke=INK, sw=4)
    line(c, 960, 790, 960, 830, "#9aa5b8", 14)
    rrect(c, 1180, 760, 50, 70, 10, "#ff9fb8", stroke=INK, sw=3)
    rrect(c, 650, 770, 40, 60, 8, "#8be9fd", stroke=INK, sw=3)


MIRROR = (590, 150, 740, 580)


def set_kitchen(c, night=False):
    wall(c, "#ffe7b8", "#f6d394", y1=700)
    for i in range(-3, 26):
        for j in range(4):
            rect(c, i * 80 + (j % 2) * 40, 470 + j * 40, 76, 36, "#ffffff", 0.35)
    window(c, 760, 160, 400, 260, night=night, curtains=None)
    # upper cabinets
    for k in range(4):
        rrect(c, 120 + k * 150, 120, 140, 230, 10, "#7fb7a8", stroke=INK, sw=4)
        circle(c, 120 + k * 150 + 120, 330, 6, "#ffffff")
    for k in range(3):
        rrect(c, 1250 + k * 150, 120, 140, 230, 10, "#7fb7a8", stroke=INK, sw=4)
    # counter
    rect(c, -MX, 610, SW, 30, "#f4f0f8")
    c.drawRect(skia.Rect.MakeLTRB(-MX, 610, W + MX, 640), P(INK, 4))
    rect(c, -MX, 640, SW, 120, "#6aa596")
    for k in range(-1, 14):
        c.drawRect(skia.Rect.MakeXYWH(k * 160 + 10, 655, 140, 95), P(INK, 3, 0.4))
    # fridge
    rrect(c, 1650, 120, 260, 640, 20, "#f1f4f8", stroke=INK, sw=5)
    line(c, 1650, 360, 1910, 360, INK, 4)
    line(c, 1680, 200, 1680, 320, "#9aa5b8", 10)
    line(c, 1680, 400, 1680, 560, "#9aa5b8", 10)
    # floor tiles
    grad_rect(c, -MX, 760, SW, H + MY - 760, "#efe9f5", "#d6cde4")
    for i in range(-6, 30):
        c.drawLine(960 + (i * 120 - 960) * 0.5, 760, 960 + (i * 120 - 960) * 1.6, H + MY, P("#000000", 2, 0.07))
    for k in range(5):
        y = 760 + (H + MY - 760) * (k / 5) ** 1.5
        c.drawLine(-MX, y, W + MX, y, P("#000000", 2, 0.07))
    c.drawRect(skia.Rect.MakeLTRB(-MX, 760, W + MX, 800), shader_paint(
        skia.GradientShader.MakeLinear([skia.Point(0, 760), skia.Point(0, 800)],
                                       [C("#1b1030", 0.25), C("#1b1030", 0.0)])))
    if not night:
        light_shaft(c, 760, 160, 400, 900, 0.3, 0.18)


def set_office(c):
    wall(c, "#d7e1ee", "#bccbe0", y1=720)
    # big windows with city
    for k in range(4):
        x = 80 + k * 470
        grad_rect(c, x, 90, 420, 420, "#8ec5ff", "#d9ecff")
        rnd = random.Random(k)
        for b in range(6):
            bw = rnd.randint(40, 90)
            bh = rnd.randint(120, 300)
            bx = x + rnd.randint(0, 330)
            rect(c, bx, 510 - bh, bw, bh, "#9fb4cf")
            for yy in range(510 - bh + 14, 500, 28):
                rect(c, bx + 8, yy, bw - 16, 8, "#ffffff", 0.4)
        c.drawRect(skia.Rect.MakeXYWH(x, 90, 420, 420), P("#7a889e", 10))
        for b in range(1, 12):
            line(c, x, 90 + b * 35, x + 420, 90 + b * 35, "#ffffff", 4, 0.35)  # blinds
    ceiling_lights(c, [300, 760, 1220, 1680], y=20)
    rect(c, -MX, 700, SW, 30, "#aab7c9")
    grad_rect(c, -MX, 720, SW, H + MY - 720, "#8e9bb0", "#717e95")
    for i in range(-6, 30):
        c.drawLine(960 + (i * 140 - 960) * 0.45, 720, 960 + (i * 140 - 960) * 1.7, H + MY, P("#000000", 2, 0.06))
    # background desks + monitors + workers silhouettes
    for k in range(5):
        x = 60 + k * 400
        rrect(c, x, 600, 300, 22, 5, "#e9edf3", stroke=INK, sw=3)
        rrect(c, x + 90, 500, 130, 90, 8, "#2b3446", stroke=INK, sw=3)
        rect(c, x + 100, 510, 110, 70, "#5fb3ff", 0.6)
        line(c, x + 155, 590, x + 155, 600, INK, 6)
    plant(c, 1860, 720, 1.2)
    plant(c, 40, 720, 1.0)


def set_meeting(c):
    wall(c, "#e9edf5", "#cdd6e6", y1=720)
    rrect(c, 520, 90, 880, 500, 16, "#1d2333", stroke=INK, sw=6)
    rect(c, 545, 115, 830, 450, "#f7f9fc")
    ceiling_lights(c, [480, 960, 1440], y=10)
    grad_rect(c, -MX, 720, SW, H + MY - 720, "#6e6a8a", "#55516e")
    rrect(c, 140, 800, 1640, 70, 20, "#8a5a3c", stroke=INK, sw=5)
    plant(c, 160, 720, 1.1)
    plant(c, 1760, 720, 1.1)


SCREEN = (545, 115, 830, 450)


def set_classroom(c):
    wall(c, "#f3e3c4", "#e8d1a8", y1=740)
    rrect(c, 420, 110, 1080, 420, 12, "#2f5e4e", stroke="#8a6a52", sw=18)
    # math on the board
    f = "CaveatBrush-Regular"
    text(c, "3x² − 12x + 9 = 0", 760, 250, 64, "#f4f4f0", face=f)
    text(c, "x = ?", 700, 360, 64, "#f4f4f0", face=f)
    text(c, "√(144) · 2³ = ?", 1180, 440, 54, "#f4f4f0", face=f)
    c.drawLine(470, 470, 900, 480, P("#ffffff", 4, 0.3))
    for k in range(2):
        window(c, 60 + k * 1590, 140, 220, 380, curtains=None)
    baseboard(c, 740, "#c9a87c")
    floor_planks(c, 740, "#c99872", "#a97a55")
    ceiling_lights(c, [480, 960, 1440], y=10)
    rect(c, 1560, 560, 120, 180, "#2f5e4e", 0.0)


def set_school_hall(c):
    wall(c, "#e3eef6", "#c9dbe8", y1=760)
    cols = ["#3a8fd8", "#2fb08a", "#3a8fd8", "#e9a23b", "#3a8fd8", "#2fb08a"]
    for k in range(-2, 18):
        x = k * 130
        rrect(c, x, 230, 124, 520, 6, cols[k % 6], stroke=INK, sw=4)
        for v in range(4):
            line(c, x + 30, 270 + v * 14, x + 94, 270 + v * 14, "#000000", 4, 0.25)
        rrect(c, x + 96, 470, 12, 50, 4, "#d7dde6", stroke=INK, sw=2)
    poster(c, 520, 150, 260, 90, "#fff6d6", "#e94f64", 0, "lines")
    poster(c, 1400, 150, 260, 90, "#ffd6e0", "#5d6ee8", 0, "lines")
    grad_rect(c, -MX, 760, SW, H + MY - 760, "#d3d9e6", "#b4bdd0")
    for k in range(5):
        y = 760 + (H + MY - 760) * (k / 5) ** 1.5
        c.drawLine(-MX, y, W + MX, y, P("#ffffff", 3, 0.25))
    ceiling_lights(c, [300, 960, 1620], y=0)


def set_void(c, top="#1b1535", bot="#07050f"):
    c.drawRect(skia.Rect.MakeXYWH(-MX, -MY, SW, SH), shader_paint(radial(960, 540, 1300, [top, bot], [0, 1])))


def set_front(c):
    """Front door / entrance with stairs (where the heel fall happens)."""
    wall(c, "#e8dfd0", "#d4c6b0")
    door(c, 1250, 230, 280, 530, col="#7a3b52")
    rect(c, 1300, 300, 180, 120, "#ffe9a8", 0.0)
    rrect(c, 300, 560, 260, 26, 6, "#a8784e", stroke=INK, sw=4)
    for k in range(4):
        rrect(c, 320 + k * 60, 480, 40, 80, 8, ["#25b8a8", "#8a1f3a", "#ffcf4a", "#3e3b52"][k], stroke=INK, sw=3)
    frame_pic(c, 760, 260, 180, 220, "family")
    baseboard(c, FLOOR_Y)
    floor_planks(c, FLOOR_Y, "#c99872", "#a97a55")
    ellipse(c, 960, 930, 500, 80, "#7a3b52", 0.9, stroke=INK, sw=4)


SETS = {
    "lea_room": lambda c: set_lea_room(c, False),
    "lea_room_n": lambda c: set_lea_room(c, True),
    "hallway": set_hallway,
    "mom_room": lambda c: set_mom_room(c, True),
    "mom_room_d": lambda c: set_mom_room(c, False),
    "bathroom": set_bathroom,
    "kitchen": lambda c: set_kitchen(c, False),
    "kitchen_n": lambda c: set_kitchen(c, True),
    "office": set_office,
    "meeting": set_meeting,
    "classroom": set_classroom,
    "school_hall": set_school_hall,
    "void": set_void,
    "front": set_front,
}

_cache = {}


def set_image(name, blur=0.0):
    key = (name, round(blur, 1))
    if key in _cache:
        return _cache[key]
    if (name, 0.0) not in _cache:
        s = skia.Surface(SW, SH)
        c = s.getCanvas()
        c.clear(C("#000000"))
        c.translate(MX, MY)
        SETS[name](c)
        _cache[(name, 0.0)] = s.makeImageSnapshot()
    if blur <= 0:
        return _cache[(name, 0.0)]
    base = _cache[(name, 0.0)]
    s = skia.Surface(SW, SH)
    c = s.getCanvas()
    p = skia.Paint()
    p.setImageFilter(skia.ImageFilters.Blur(blur, blur, skia.TileMode.kClamp))
    c.drawImage(base, 0, 0, skia.SamplingOptions(), p)
    _cache[key] = s.makeImageSnapshot()
    return _cache[key]


def draw_set(c, name, blur=0.0):
    img = set_image(name, blur)
    c.drawImage(img, -MX, -MY, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kNone))
