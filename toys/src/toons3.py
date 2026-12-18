"""flat cartoon explainers for 'The Most Dangerous Toys Ever Sold' (same flat style as toons.py / toons2.py)"""
import skia, math, numpy as np
from core import *
from scenes import words_at, draw_x, draw_check
from toons2 import flame, smoke, sparks, tag, hand, P, W_

SKIN = '#E8B48C'
SKY = '#BFE3F2'
GRASS = '#5DAA4A'


def kid(c, x, y, s=1.0, col='#E5322B', hair='#3A2618', t=0.0, arm=0.0, a=255):
    """simple flat child figure, feet at (x,y)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeXYWH(-34, -150, 26, 150), 12, 12, paint('#2F4E86', a))
    c.drawRoundRect(skia.Rect.MakeXYWH(8, -150, 26, 150), 12, 12, paint('#2F4E86', a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-50, -330, 100, 200), 40, 40, paint(col, a))
    c.save(); c.translate(44, -300); c.rotate(-20 - arm * 120)
    c.drawRoundRect(skia.Rect.MakeXYWH(-12, 0, 24, 130), 12, 12, paint(col, a)); c.drawCircle(0, 136, 16, paint(SKIN, a))
    c.restore()
    c.save(); c.translate(-44, -300); c.rotate(20)
    c.drawRoundRect(skia.Rect.MakeXYWH(-12, 0, 24, 130), 12, 12, paint(col, a)); c.drawCircle(0, 136, 16, paint(SKIN, a))
    c.restore()
    c.drawCircle(0, -395, 62, paint(SKIN, a))
    p = P(); p.addArc(skia.Rect.MakeXYWH(-66, -465, 132, 120), 180, 180); c.drawPath(p, paint(hair, a))
    c.drawCircle(-20, -395, 7, paint(INK, a)); c.drawCircle(20, -395, 7, paint(INK, a))
    c.restore()


def ring_target(c, x, y, s=1.0, col='#F2C230'):
    c.save(); c.translate(x, y); c.scale(s, 0.32 * s)
    c.drawCircle(0, 0, 160, paint(col, 255, 'stroke', 26))
    c.restore()


def dart(c, x, y, s=1.0, rot=0.0, col='#E5322B'):
    """lawn dart, tip pointing in +x direction (rotate to aim)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    # fins
    for sy in (-1, 1):
        p = P(); p.moveTo(-170, 0); p.lineTo(-210, 52 * sy); p.lineTo(-120, 10 * sy); p.close()
        c.drawPath(p, paint(col))
    c.drawRoundRect(skia.Rect.MakeXYWH(-200, -16, 140, 32), 12, 12, paint(col))
    c.drawRoundRect(skia.Rect.MakeXYWH(-70, -11, 120, 22), 8, 8, paint('#B9BCC2'))
    p = P(); p.moveTo(50, -13); p.lineTo(150, 0); p.lineTo(50, 13); p.close()
    c.drawPath(p, paint('#7E8794'))
    c.restore()


# ------------------------------------------------------------------ 1. LAWN DART: thrown high, comes down point first
def toon_dart(c, t, d, p, X):
    c.clear(C(SKY))
    c.drawRect(skia.Rect.MakeXYWH(0, 760, W, 320), paint(GRASS))
    c.drawRect(skia.Rect.MakeXYWH(0, 760, W, 14), paint('#4C9139'))
    k = pop(t, 0, 0.35)
    ring_target(c, 1450, 880, 1.0 * k)
    kid(c, 330, 900, 1.0 * k, arm=e_out(prog(t, 0.1, 0.5)))
    tt = W_(X, p.get('throw_at'), 0.3)
    dur = p.get('fly', 1.8)
    u = clamp((t - tt) / dur)
    if t >= tt:
        x0, y0, x1, y1 = 420, 520, 1450, 870
        x = lerp(x0, x1, u); peak = 620
        y = (1 - u) * (1 - u) * y0 + 2 * (1 - u) * u * (y0 - peak * 2) + u * u * y1
        dx = x1 - x0; dy = 2 * (1 - u) * ((y0 - peak * 2) - y0) + 2 * u * (y1 - (y0 - peak * 2))
        ang = math.degrees(math.atan2(dy, dx)) if u < 1 else 78
        if u >= 1:
            x, y = 1450 - 40, 800
        dart(c, x, y, 1.1, ang)
        if u >= 1:
            sh = clamp(1 - (t - tt - dur) / 0.3)
            c.save(); c.translate(1410, 860)
            for i in range(8):
                a_ = math.radians(180 + i * 25)
                c.drawLine(math.cos(a_) * 40, math.sin(a_) * 20, math.cos(a_) * (90 + 30 * sh), math.sin(a_) * (50 + 10 * sh), paint('#6E4E2E', 255, 'stroke', 7))
            c.restore()
    if p.get('l1', 'WHAT GOES UP...'):
        tag(c, p.get('l1', 'WHAT GOES UP...'), 960, 140, W_(X, p.get('l1_at'), tt + 0.3), t, WHITE, INK, 60)
    if t > tt + dur * 0.6:
        tag(c, p.get('l2', 'COMES DOWN POINT FIRST'), 960, 260, W_(X, p.get('l2_at'), tt + dur * 0.65), t, RED, WHITE, 62)
    if p.get('title'): tag(c, p['title'], W / 2, 60, 0.05, t, YEL, INK, 44)


# ------------------------------------------------------------------ 2. ATOMIC LAB kit contents
def trefoil(c, x, y, r, col=INK, bg=YEL, rot=0.0):
    c.drawCircle(x, y, r, paint(bg))
    c.save(); c.translate(x, y); c.rotate(rot)
    for i in range(3):
        p = P(); p.moveTo(0, 0)
        p.arcTo(skia.Rect.MakeXYWH(-r * 0.82, -r * 0.82, r * 1.64, r * 1.64), -90 + i * 120 - 30, 60, False); p.close()
        c.drawPath(p, paint(col))
    c.drawCircle(0, 0, r * 0.2, paint(bg)); c.drawCircle(0, 0, r * 0.13, paint(col))
    c.restore()


def jar(c, x, y, s=1.0, ore='#3C3A36', glow=0.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow > 0: c.drawCircle(0, 20, 120, paint('#9CFF57', 110 * glow * (0.7 + 0.3 * math.sin(t * 6)), blur=30))
    c.drawRoundRect(skia.Rect.MakeXYWH(-70, -90, 140, 190), 22, 22, paint('#DDEFF5', 160))
    c.drawRoundRect(skia.Rect.MakeXYWH(-76, -120, 152, 40), 10, 10, paint('#2B2B2E'))
    for i, (ox, oy, r) in enumerate([(-30, 50, 34), (20, 60, 30), (-5, 20, 26), (35, 25, 22)]):
        c.drawCircle(ox, oy, r, paint(ore))
    c.drawRoundRect(skia.Rect.MakeXYWH(-70, -90, 140, 190), 22, 22, paint(WHITE, 200, 'stroke', 5))
    c.restore()


def geiger(c, x, y, s=1.0, t=0.0, on=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -150, -90, 300, 180, 26, '#6F7A52', shadow=(0, 10, 18, 140))
    c.drawCircle(-50, 0, 58, paint('#F2EEDC')); c.drawCircle(-50, 0, 58, paint(INK, 255, 'stroke', 5))
    ang = -150 + (60 + 30 * math.sin(t * 23) if on else 10)
    c.drawLine(-50, 30, -50 + 52 * math.cos(math.radians(ang)), 30 + 52 * math.sin(math.radians(ang)), paint(RED, 255, 'stroke', 5))
    c.drawRoundRect(skia.Rect.MakeXYWH(40, -50, 80, 30), 8, 8, paint('#2B2B2E'))
    c.drawRoundRect(skia.Rect.MakeXYWH(150, -20, 150, 40), 18, 18, paint('#B9BCC2'))  # probe
    c.drawLine(150, 0, 120, 60, paint('#2B2B2E', 255, 'stroke', 8))
    c.restore()


def toon_atom(c, t, d, p, X):
    radial_bg(c, '#24324A', '#0B0F18')
    items = [('geiger', W_(X, p.get('geiger_at'), 0.2), 430, 380, 'GEIGER COUNTER'),
             ('cloud', W_(X, p.get('cloud_at'), 0.7), 1490, 380, 'CLOUD CHAMBER'),
             ('spin', W_(X, p.get('spin_at'), 1.2), 430, 800, 'SPINTHARISCOPE'),
             ('ore', W_(X, p.get('ore_at'), 1.7), 1490, 800, 'URANIUM ORE')]
    trefoil(c, W / 2, H / 2, 120 * pop(t, 0.0, 0.4), rot=t * 20)
    for key, at, x, y, lab in items:
        k = pop(t, at, 0.35)
        if k <= 0: continue
        c.save(); c.translate(x, y); c.scale(k, k)
        if key == 'geiger':
            geiger(c, -60, 0, 1.0, t, on=True)
        elif key == 'cloud':
            c.drawCircle(0, 0, 130, paint('#1A1F2A')); c.drawCircle(0, 0, 130, paint('#B9BCC2', 255, 'stroke', 10))
            rng = np.random.default_rng(int(t * 8))
            for i in range(6):
                a_ = rng.uniform(0, 6.28); r0 = rng.uniform(0, 40); L = rng.uniform(40, 110)
                c.drawLine(r0 * math.cos(a_), r0 * math.sin(a_), (r0 + L) * math.cos(a_), (r0 + L) * math.sin(a_), paint(WHITE, 200, 'stroke', 4, blur=2))
        elif key == 'spin':
            c.drawRoundRect(skia.Rect.MakeXYWH(-50, -120, 100, 220), 20, 20, paint('#2B2B2E'))
            c.drawCircle(0, -120, 70, paint('#0B0B0D')); c.drawCircle(0, -120, 70, paint('#B9BCC2', 255, 'stroke', 8))
            rng = np.random.default_rng(int(t * 15))
            for i in range(5):
                c.drawCircle(-40 + rng.uniform(0, 80), -160 + rng.uniform(0, 80), 4, paint('#9CFF57', 255, blur=3))
        else:
            for i in range(4):
                jar(c, -195 + i * 130, 10, 0.72, glow=1.0, t=t)
        c.restore()
        tag(c, lab, x, y + 170, at + 0.1, t, YEL, INK, 42)
    if p.get('title'): tag(c, p['title'], W / 2, 80, 0.05, t, WHITE, INK, 46)


# ------------------------------------------------------------------ 3. CLACKERS: two balls smashing, then cracking
def toon_clack(c, t, d, p, X):
    radial_bg(c, '#3A2A1A', '#0E0905')
    k = pop(t, 0, 0.35)
    ct = W_(X, p.get('crack_at'), 99)
    cx, cy = W / 2 - 160, 560
    hy = cy + 40 * math.sin(t * 9)
    sp = 1.0 + 0.6 * clamp(t / 2)
    L = 300 * k
    c.drawRoundRect(skia.Rect.MakeXYWH(cx - 26, hy - 30, 52, 60), 20, 20, paint('#E8E2D2'))
    hand(c, cx + 10, hy + 160, 0.8, rot=0)
    broken = t > ct
    ph = t * 7.5 * sp
    sv = math.sin(ph)
    for side, col in ((-1, '#E5322B'), (1, '#3D8BFF')):
        if broken:
            sv_ = math.sin(ct * 7.5 * sp)
        else:
            sv_ = sv
        bx = cx + side * L * math.sqrt(max(0.0, 1 - sv_ * sv_)) * 0.98 + side * 70 * (abs(sv_) > 0.97)
        by = hy + L * sv_
        c.drawLine(cx, hy, bx, by, paint('#F2EEDC', 255, 'stroke', 5))
        if broken and side == 1:
            u = clamp((t - ct) / 0.8)
            for i in range(9):
                aa = i * 40 + 13
                r = 30 + 380 * e_out(u)
                sx = bx + r * math.cos(math.radians(aa)); sy = by + r * math.sin(math.radians(aa))
                pth = P(); pth.moveTo(sx, sy); pth.lineTo(sx + 26, sy + 8); pth.lineTo(sx + 6, sy + 30); pth.close()
                c.drawPath(pth, paint(col, 255 * (1 - u * 0.6)))
        else:
            c.drawCircle(bx, by, 70, paint(col)); c.drawCircle(bx - 22, by - 22, 18, paint(WHITE, 160))
    if not broken and abs(sv) > 0.97:
        sparks(c, cx, hy + L * sv, t, 0.7, n=7, col=WHITE)
    tag(c, p.get('l0', 'CLACK! CLACK! CLACK!'), 1420, 300, 0.3, t, YEL, INK, 54)
    if broken:
        tag(c, p.get('l1', 'SHATTERED'), 1420, 480, ct + 0.1, t, RED, WHITE, 70)
        tag(c, p.get('l2', 'SHARP FRAGMENTS'), 1420, 630, ct + 0.5, t, WHITE, INK, 48)
    if p.get('title'): tag(c, p['title'], W / 2, 80, 0.05, t, WHITE, INK, 46)


# ------------------------------------------------------------------ 4. SNACKTIME DOLL: rollers pull in snack... then hair
def toon_doll(c, t, d, p, X):
    radial_bg(c, '#4A2238', '#12060E')
    k = pop(t, 0, 0.35)
    cx, cy = 760, 520
    c.save(); c.translate(cx, cy); c.scale(k, k)
    # head
    c.drawCircle(0, 0, 300, paint('#F2C9A8'))
    for i in range(9):  # yarn hair
        a_ = math.radians(200 + i * 18)
        c.drawCircle(300 * math.cos(a_), 300 * math.sin(a_), 70, paint('#E0A030'))
    c.drawCircle(-110, -40, 34, paint(INK)); c.drawCircle(110, -40, 34, paint(INK))
    c.drawCircle(-170, 60, 40, paint('#F08A8A', 160)); c.drawCircle(170, 60, 40, paint('#F08A8A', 160))
    # mouth with rollers
    c.drawRoundRect(skia.Rect.MakeXYWH(-120, 90, 240, 120), 50, 50, paint('#5A1A1A'))
    rot = t * 400
    for rx in (-50, 50):
        c.save(); c.translate(rx, 150); c.rotate(rot * (1 if rx < 0 else -1))
        c.drawCircle(0, 0, 44, paint('#D9D3C6'))
        for j in range(6):
            c.drawLine(0, 0, 44 * math.cos(j), 44 * math.sin(j), paint('#9A9488', 255, 'stroke', 5))
        c.restore()
    c.restore()
    mode = p.get('mode', 'snack')
    st = W_(X, p.get('at'), 0.4)
    u = e_io(prog(t, st, 1.2))
    if mode == 'snack':
        x = lerp(1500, cx + 40, u); y = lerp(700, cy + 150, u)
        c.save(); c.translate(x, y); c.rotate(-30)
        p_ = P(); p_.moveTo(0, -30); p_.lineTo(220, 0); p_.lineTo(0, 30); p_.close()
        c.drawPath(p_, paint('#FF8A1F'))
        c.drawLine(-10, 0, -60, -40, paint(GREEN, 255, 'stroke', 12)); c.drawLine(-10, 0, -60, 30, paint(GREEN, 255, 'stroke', 12))
        c.restore()
        tag(c, p.get('l1', 'IT EATS PLASTIC SNACKS'), 1420, 260, st, t, YEL, INK, 50)
    else:
        # hair strand being pulled into the mouth
        hx0, hy0 = 1700, 300
        ex = lerp(hx0, cx + 40, u); ey = lerp(hy0, cy + 150, u)
        for i in range(5):
            pth = P(); pth.moveTo(hx0 + i * 12, hy0 - 200)
            pth.cubicTo(hx0 - 100 + i * 10, hy0, ex + 200, ey - 60 + i * 8, ex, ey + i * 4)
            c.drawPath(pth, paint('#6B3E1E', 255, 'stroke', 10))
        tag(c, p.get('l1', "IT CAN'T TELL THE DIFFERENCE"), 1380, 820, st + 0.4, t, RED, WHITE, 50)
        if p.get('l2'):
            tag(c, p['l2'], 1380, 960, W_(X, p.get('l2_at'), st + 1.0), t, YEL, INK, 46)
    if p.get('title'): tag(c, p['title'], W / 2, 80, 0.05, t, WHITE, INK, 46)


# ------------------------------------------------------------------ 5. SKY DANCER: spins up, flies off unpredictably
def toon_fly(c, t, d, p, X):
    c.clear(C('#EAD9C4'))
    c.drawRect(skia.Rect.MakeXYWH(0, 840, W, 240), paint('#B48A5E'))
    k = pop(t, 0, 0.35)
    c.save(); c.translate(420, 840); c.scale(k, k)
    c.drawRoundRect(skia.Rect.MakeXYWH(-90, -90, 180, 90), 20, 20, paint('#7A3FB8'))
    c.restore()
    lt = W_(X, p.get('launch_at'), 0.4)
    u = clamp((t - lt) / p.get('fly', 1.8))
    if t < lt:
        x, y = 420, 720
    else:
        # wobbly path ending in the target (face/eye)
        x = lerp(420, 1430, e_io(u)) + 140 * math.sin(u * 9)
        y = lerp(720, 460, e_io(u)) - 260 * math.sin(u * math.pi) + 50 * math.cos(u * 13)
    # dotted trail
    if t > lt:
        for i in range(20):
            uu = u * i / 20
            tx = lerp(420, 1430, e_io(uu)) + 140 * math.sin(uu * 9)
            ty = lerp(720, 460, e_io(uu)) - 260 * math.sin(uu * math.pi) + 50 * math.cos(uu * 13)
            c.drawCircle(tx, ty, 6, paint('#7A3FB8', 150))
    # target face
    face_k = pop(t, 0.1, 0.35)
    c.save(); c.translate(1560, 470); c.scale(face_k, face_k)
    c.drawCircle(0, 0, 200, paint(SKIN))
    c.drawCircle(-70, -30, 26, paint(WHITE)); c.drawCircle(-70, -30, 13, paint(INK))
    c.drawCircle(70, -30, 26, paint(WHITE)); c.drawCircle(70, -30, 13, paint(INK))
    c.restore()
    # doll with spinning wings
    c.save(); c.translate(x, y)
    spin = t * 1400
    c.save(); c.rotate(spin)
    for s_ in (0, 180):
        c.save(); c.rotate(s_)
        p_ = P(); p_.moveTo(0, 0); p_.cubicTo(60, -40, 180, -30, 200, 0); p_.cubicTo(180, 20, 60, 30, 0, 0)
        c.drawPath(p_, paint('#FF7FC8', 220))
        c.restore()
    c.restore()
    c.drawRoundRect(skia.Rect.MakeXYWH(-14, -10, 28, 90), 12, 12, paint('#FFB1DC'))
    c.drawCircle(0, -26, 20, paint(SKIN))
    c.restore()
    tag(c, p.get('l1', 'NO CONTROL'), 960, 140, lt + 0.4, t, YEL, INK, 60)
    if u >= 1:
        sparks(c, 1490, 440, t, 1.1, col=RED)
        tag(c, p.get('l2', 'HARD PLASTIC WINGS'), 960, 270, lt + p.get('fly', 1.8), t, RED, WHITE, 56)
    if p.get('title'): tag(c, p['title'], W / 2, 60, 0.05, t, WHITE, INK, 44)


# ------------------------------------------------------------------ 6/10. MAGNETS find each other through the gut wall
def gut(c, a=255):
    pth = P()
    pth.moveTo(260, 300)
    pth.cubicTo(700, 160, 1200, 160, 1660, 300)
    pth.cubicTo(1900, 380, 1800, 560, 1500, 560)
    pth.cubicTo(1100, 560, 800, 560, 420, 560)
    pth.cubicTo(120, 560, 120, 800, 420, 820)
    pth.cubicTo(800, 840, 1200, 840, 1660, 820)
    c.drawPath(pth, paint('#C65A5A', a, 'stroke', 150))
    c.drawPath(pth, paint('#E88A80', a, 'stroke', 110))


def magnet_ball(c, x, y, r=34, col='#B9BCC2'):
    c.drawCircle(x, y, r, paint('#000000', 90, blur=8))
    c.drawCircle(x, y, r, paint(col)); c.drawCircle(x - r * 0.35, y - r * 0.35, r * 0.28, paint(WHITE, 200))


def toon_magnets(c, t, d, p, X):
    radial_bg(c, '#3A1A1A', '#100606')
    k = pop(t, 0, 0.35)
    c.save(); c.translate(W / 2, H / 2 + 40); c.scale(0.95 * k, 0.95 * k); c.translate(-W / 2, -H / 2)
    gut(c)
    mode = p.get('mode', 'two')
    if mode == 'one':
        u = (t * 0.3) % 1
        x = lerp(300, 1650, u) if u < 0.5 else lerp(1650, 400, (u - 0.5) * 2)
        y = 280 + 0 if u < 0.25 else 560 if u < 0.75 else 820
        magnet_ball(c, lerp(300, 1600, clamp(t / d)), 270)
        c.restore()
        draw_check(c, 1720, 900, 70, t, 0.6)
        tag(c, p.get('l1', 'ONE MAGNET: OFTEN PASSES'), W / 2, 980, 0.4, t, GREEN, WHITE, 52)
    else:
        at = W_(X, p.get('attract_at'), 0.5)
        u = e_in(prog(t, at, 0.7))
        y1 = lerp(330, 470, u); y2 = lerp(530, 495, u)
        x1 = 900; x2 = 900
        # field lines
        if t < at + 0.7:
            for i in range(3):
                c.drawLine(x1 - 30 + i * 30, y1 + 30, x2 - 30 + i * 30, y2 - 30, paint(YEL, 120 + 100 * math.sin(t * 12 + i), 'stroke', 4))
        magnet_ball(c, x1, y1, 40, '#D04040'); magnet_ball(c, x2, y2, 40, '#4060D0')
        if t > at + 0.7:
            pt = W_(X, p.get('hole_at'), at + 1.4)
            kh = e_out(prog(t, pt, 0.6))
            if kh > 0:
                c.drawCircle(900, 482, 90 * kh, paint('#2A0A0A', 230))
                sparks(c, 900, 482, t, 0.8, col='#FF5050')
        c.restore()
        tag(c, p.get('l1', '2+ MAGNETS FIND EACH OTHER'), W / 2, 120, at, t, YEL, INK, 52)
        if t > at + 0.7:
            tag(c, p.get('l2', 'THROUGH THE INTESTINE WALLS'), W / 2, 960, at + 0.6, t, WHITE, INK, 46)
        pt = W_(X, p.get('hole_at'), at + 1.4)
        if t > pt:
            tag(c, p.get('l3', 'HOLES IN THE GUT'), 1500, 600, pt + 0.1, t, RED, WHITE, 56)
    if p.get('title'): tag(c, p['title'], W / 2, 60, 0.05, t, WHITE, INK, 44)


# ------------------------------------------------------------------ 7. EASY-BAKE: finger into front opening, next to heating element
def toon_oven(c, t, d, p, X):
    radial_bg(c, '#2E3A2A', '#0B0F0A')
    k = pop(t, 0, 0.35)
    c.save(); c.translate(W / 2 - 200, H / 2 + 30); c.scale(k, k)
    rrect(c, -420, -300, 840, 600, 50, '#9B6BD6', shadow=(0, 16, 30, 160))
    rrect(c, -380, -260, 760, 120, 30, '#7A4FB8')
    for i in range(3): c.drawCircle(-250 + i * 120, -200, 30, paint('#FFD23F'))
    # front opening (slot)
    c.drawRoundRect(skia.Rect.MakeXYWH(-300, -60, 600, 110), 20, 20, paint('#1A1020'))
    ht = W_(X, p.get('heat_at'), 0.4)
    kh = e_out(prog(t, ht, 0.6))
    gl = 0.7 + 0.3 * math.sin(t * 8)
    c.drawRoundRect(skia.Rect.MakeXYWH(-260, 10, 520, 26), 13, 13, paint(mix(kh), 255))
    if kh > 0: c.drawRoundRect(skia.Rect.MakeXYWH(-260, 0, 520, 46), 23, 23, paint('#FF5A1F', 120 * kh * gl, blur=18))
    c.restore()
    if kh > 0: tag(c, p.get('l0', 'HEATING ELEMENT'), W / 2 - 200, 260, ht + 0.1, t, RED, WHITE, 44)
    ft = W_(X, p.get('finger_at'), 1.2)
    if t > ft - 0.7:
        u = e_out(prog(t, ft - 0.7, 0.7))
        hand(c, lerp(1500, 1010, u), lerp(900, 570, u), 0.9, rot=-90, zap=clamp((t - ft - 0.3) / 0.2) if p.get('stuck') else 0, t=t)
        if t > ft:
            tag(c, p.get('l1', 'FINGERS GET STUCK'), 1450, 260, ft + 0.1, t, YEL, INK, 54)
    if p.get('title'): tag(c, p['title'], W / 2, 60, 0.05, t, WHITE, INK, 44)


def mix(k):
    a = (0x5A, 0x5A, 0x60); b = (0xFF, 0x6A, 0x1F)
    return '#%02X%02X%02X' % tuple(int(lerp(a[i], b[i], k)) for i in range(3))


# ------------------------------------------------------------------ 8. LEAD PAINT: chips -> mouth -> brain
def toon_lead(c, t, d, p, X):
    c.clear(C(CREAM))
    k = pop(t, 0, 0.35)
    # toy block painted
    c.save(); c.translate(430, 560); c.scale(k, k); c.rotate(-6)
    rrect(c, -170, -170, 340, 340, 30, '#E5322B', shadow=(0, 14, 24, 120))
    text_mid(c, 'Pb', 0, 0, font('anton', 170), WHITE, 'c')
    c.restore()
    tag(c, p.get('l0', 'LEAD IN THE PAINT'), 430, 850, 0.3, t, INK, WHITE, 46)
    at = W_(X, p.get('mouth_at'), 1.0)
    u = e_io(prog(t, at, 0.9))
    for i in range(6):
        x = lerp(560, 960, u) + i * 14; y = lerp(500, 540, u) + (i % 3) * 18 - 200 * math.sin(u * math.pi) * 0.4
        c.drawRect(skia.Rect.MakeXYWH(x, y, 18, 14), paint('#E5322B', 255 * (1 - 0.3 * u)))
    if t > at:
        arrow(c, 620, 700, 880, 700, e_out(prog(t, at, 0.5)), INK, 10, 0.0)
        kk = pop(t, at + 0.3, 0.35)
        c.save(); c.translate(1050, 560); c.scale(kk, kk)
        c.drawCircle(0, 0, 170, paint(SKIN))
        c.drawRoundRect(skia.Rect.MakeXYWH(-50, 60, 100, 50), 25, 25, paint('#7A2A2A'))
        c.drawCircle(-55, -30, 16, paint(INK)); c.drawCircle(55, -30, 16, paint(INK))
        c.restore()
        tag(c, p.get('l1', 'KIDS PUT TOYS IN THEIR MOUTHS'), 1050, 850, at + 0.3, t, YEL, INK, 40)
    bt = W_(X, p.get('brain_at'), at + 1.2)
    if t > bt:
        arrow(c, 1250, 560, 1440, 560, e_out(prog(t, bt, 0.4)), INK, 10, 0.0)
        kb = pop(t, bt + 0.2, 0.35)
        c.save(); c.translate(1640, 560); c.scale(kb, kb)
        for (ox, oy, r) in [(-60, -30, 80), (30, -50, 85), (80, 20, 70), (-20, 40, 80), (-90, 40, 60)]:
            c.drawCircle(ox, oy, r, paint('#F39BB5'))
        for i in range(4):
            c.drawLine(-120 + i * 60, -60, -90 + i * 60, 60, paint('#C9708E', 255, 'stroke', 8))
        c.restore()
        tag(c, p.get('l2', 'BRAIN DAMAGE'), 1640, 850, bt + 0.3, t, RED, WHITE, 50)
    if p.get('title'): tag(c, p['title'], W / 2, 80, 0.05, t, INK, WHITE, 44)


# ------------------------------------------------------------------ 9. AQUA DOTS chemistry swap
def toon_ghb(c, t, d, p, X):
    radial_bg(c, '#1D2B40', '#080C14')
    mode = p.get('mode', 'swap')
    if mode == 'swap':
        a_ = W_(X, p.get('a_at'), 0.3); b_ = W_(X, p.get('b_at'), 1.4)
        ka = pop(t, a_, 0.35)
        c.save(); c.translate(W / 2, 360); c.scale(ka, ka)
        rrect(c, -520, -90, 1040, 180, 40, '#2E7D4F', shadow=(0, 10, 20, 150))
        text_mid(c, '1,5-PENTANEDIOL', 0, 0, font('anton', 96), WHITE, 'c')
        c.restore()
        if t > a_: tag(c, p.get('la', 'WHAT IT SHOULD HAVE USED'), W / 2, 210, a_ + 0.1, t, GREEN, WHITE, 40)
        if t > b_:
            draw_x(c, W / 2, 360, 120, t, b_)
            kb = pop(t, b_ + 0.2, 0.35)
            c.save(); c.translate(W / 2, 700); c.scale(kb, kb)
            rrect(c, -520, -90, 1040, 180, 40, RED, shadow=(0, 10, 20, 150))
            text_mid(c, '1,4-BUTANEDIOL', 0, 0, font('anton', 96), WHITE, 'c')
            c.restore()
            tag(c, p.get('lb', 'CHEAPER SUBSTITUTE'), W / 2, 880, b_ + 0.4, t, YEL, INK, 46)
    else:
        a_ = W_(X, p.get('a_at'), 0.2); b_ = W_(X, p.get('b_at'), 1.2)
        ka = pop(t, a_, 0.35)
        # bead -> body -> GHB
        c.save(); c.translate(380, 540); c.scale(ka, ka)
        for i, col in enumerate(['#E5322B', '#3D8BFF', '#FFC72C', '#3DBE5A']):
            c.drawCircle(-60 + (i % 2) * 120, -60 + (i // 2) * 120, 52, paint(col))
            c.drawCircle(-75 + (i % 2) * 120, -75 + (i // 2) * 120, 14, paint(WHITE, 170))
        c.restore()
        tag(c, p.get('la', '1,4-BUTANEDIOL'), 380, 780, a_ + 0.1, t, WHITE, INK, 40)
        if t > a_ + 0.4:
            arrow(c, 560, 540, 820, 540, e_out(prog(t, a_ + 0.4, 0.4)), WHITE, 10, 0.0)
            kb = pop(t, a_ + 0.6, 0.35)
            c.save(); c.translate(960, 540); c.scale(kb, kb)
            c.drawCircle(0, -150, 70, paint(SKIN))
            c.drawRoundRect(skia.Rect.MakeXYWH(-90, -80, 180, 260), 60, 60, paint(SKIN))
            c.drawCircle(0, 40, 60, paint('#E88A80'))
            c.restore()
            tag(c, p.get('lm', 'THE BODY CONVERTS IT'), 960, 820, a_ + 0.7, t, YEL, INK, 40)
        if t > b_:
            arrow(c, 1100, 540, 1340, 540, e_out(prog(t, b_, 0.4)), WHITE, 10, 0.0)
            kg = pop(t, b_ + 0.2, 0.4)
            c.save(); c.translate(1560, 540); c.scale(kg, kg)
            rrect(c, -190, -120, 380, 240, 40, RED, shadow=(0, 12, 24, 170))
            text_mid(c, 'GHB', 0, 0, font('anton', 150), WHITE, 'c')
            c.restore()
            tag(c, p.get('lb', 'THE "DATE-RAPE DRUG"'), 1560, 780, b_ + 0.5, t, WHITE, INK, 42)
    tag(c, p.get('title', 'THE GLUE IN THE BEADS' if mode == 'swap' else 'INSIDE THE BODY'), W / 2, 80, 0.05, t, WHITE, INK, 44)


# ------------------------------------------------------------------ 10. BUCKYBALLS cube of tiny magnets / fake piercing
def toon_bucky(c, t, d, p, X):
    radial_bg(c, '#2A2A30', '#0A0A0C')
    mode = p.get('mode', 'cube')
    if mode == 'cube':
        n = 6; r = 26
        u = e_io(prog(t, 0.1, 1.6))
        rng = np.random.default_rng(3)
        for i in range(n):
            for j in range(n):
                for kz in range(3):
                    gx = W / 2 + (i - n / 2 + 0.5) * 2 * r + kz * 14
                    gy = H / 2 + (j - n / 2 + 0.5) * 2 * r - kz * 14
                    sx = W / 2 + rng.uniform(-700, 700); sy = H / 2 + rng.uniform(-380, 380)
                    magnet_ball(c, lerp(sx, gx, u), lerp(sy, gy, u), r, '#C9CCD2')
        tag(c, p.get('l1', '216 RARE-EARTH MAGNETS'), W / 2, 150, W_(X, p.get('l1_at'), 0.4), t, YEL, INK, 56)
    else:
        k = pop(t, 0, 0.35)
        c.save(); c.translate(W / 2, H / 2 + 60); c.scale(k * 1.4, k * 1.4)
        c.drawCircle(0, -40, 260, paint(SKIN))
        c.drawRoundRect(skia.Rect.MakeXYWH(-120, 40, 240, 120), 60, 60, paint('#7A2A2A'))
        c.drawRoundRect(skia.Rect.MakeXYWH(-80, 90, 160, 90), 45, 45, paint('#E06A7A'))  # tongue
        c.drawCircle(-90, -90, 20, paint(INK)); c.drawCircle(90, -90, 20, paint(INK))
        magnet_ball(c, 0, 105, 16); magnet_ball(c, 0, 150, 16)
        c.restore()
        tag(c, p.get('l1', 'FAKE TONGUE PIERCING'), W / 2, 130, W_(X, p.get('l1_at'), 0.3), t, YEL, INK, 56)
        if p.get('l2'):
            tag(c, p['l2'], W / 2, 980, W_(X, p.get('l2_at'), 1.4), t, RED, WHITE, 50)
    if p.get('title'): tag(c, p['title'], W / 2, 60, 0.05, t, WHITE, INK, 44)


# ------------------------------------------------------------------ 11. HOVERBOARD battery overheats -> fire
def hoverboard(c, x, y, s=1.0, open_=0.0, heat=0.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for wx in (-330, 330):
        c.drawCircle(wx, 40, 110, paint('#1E1E1E')); c.drawCircle(wx, 40, 50, paint('#9A9A9A'))
    rrect(c, -300, -60, 600, 150, 70, '#2D2F33', shadow=(0, 14, 24, 150))
    c.drawRoundRect(skia.Rect.MakeXYWH(-250, -60, 200, 40), 18, 18, paint('#4A4D55'))
    c.drawRoundRect(skia.Rect.MakeXYWH(50, -60, 200, 40), 18, 18, paint('#4A4D55'))
    if open_ > 0:
        a = 255 * open_
        col = mix(heat)
        c.drawRoundRect(skia.Rect.MakeXYWH(-180, -20, 360, 90), 16, 16, paint('#11161C', a))
        for i in range(8):
            c.drawRoundRect(skia.Rect.MakeXYWH(-170 + i * 44, -10, 38, 70), 8, 8, paint(col, a))
        if heat > 0.3:
            c.drawRoundRect(skia.Rect.MakeXYWH(-190, -30, 380, 110), 30, 30, paint('#FF5A1F', 120 * heat * (0.7 + 0.3 * math.sin(t * 10)), blur=20))
    c.restore()


def toon_hover(c, t, d, p, X):
    radial_bg(c, '#2B3346', '#0E1118')
    k = pop(t, 0, 0.35)
    ot = W_(X, p.get('open_at'), 0.3)
    ht = W_(X, p.get('heat_at'), 1.0)
    ft = W_(X, p.get('fire_at'), 99)
    ko = e_out(prog(t, ot, 0.5)); kh = e_out(prog(t, ht, 1.0))
    hoverboard(c, W / 2, 640, 1.35 * k, ko, kh, t)
    if ko > 0: tag(c, p.get('l0', 'LITHIUM-ION BATTERY PACK'), W / 2, 380, ot + 0.1, t, YEL, INK, 46)
    if t > ht: tag(c, p.get('l1', 'CHEAP CELLS OVERHEAT'), W / 2, 960, ht + 0.2, t, RED, WHITE, 50)
    if t > ft:
        kf = clamp((t - ft) / 0.5)
        smoke(c, W / 2, 520, t, 1.4, 220 * kf, spread=1.5)
        flame(c, W / 2 - 120, 600, 1.3 * kf, t, seed=1)
        flame(c, W / 2 + 120, 600, 1.0 * kf, t, seed=4)
        sparks(c, W / 2 + 260, 560, t, 1.0, seed=3)
    if p.get('title'): tag(c, p['title'], W / 2, 80, 0.05, t, WHITE, INK, 44)


# ------------------------------------------------------------------ 12. WATER BEADS grow / block / invisible on x-ray
def toon_beads(c, t, d, p, X):
    mode = p.get('mode', 'grow')
    if mode == 'grow':
        radial_bg(c, '#1E3346', '#081018')
        k = pop(t, 0, 0.35)
        gt = W_(X, p.get('grow_at'), 0.4)
        u = e_out(prog(t, gt, 1.8))
        # glass of water
        c.save(); c.translate(W / 2 + 260, 600); c.scale(k, k)
        c.drawRect(skia.Rect.MakeXYWH(-230, -260, 460, 420), paint('#7FC6E8', 90))
        c.drawRoundRect(skia.Rect.MakeXYWH(-240, -320, 480, 490), 20, 20, paint(WHITE, 200, 'stroke', 8))
        r = lerp(16, 160, u)
        c.drawCircle(0, 0, r, paint('#3DBE9A', 230)); c.drawCircle(-r * 0.35, -r * 0.35, r * 0.25, paint(WHITE, 140))
        c.restore()
        # dry bead
        kd = pop(t, 0.1, 0.35)
        c.save(); c.translate(560, 600); c.scale(kd, kd)
        c.drawCircle(0, 0, 16, paint('#3DBE9A')); c.restore()
        tag(c, 'DRY', 560, 700, 0.2, t, WHITE, INK, 40)
        tag(c, p.get('l1', 'IN WATER: KEEPS GROWING'), W / 2 + 260, 1000, gt + 0.2, t, YEL, INK, 46)
    elif mode == 'block':
        radial_bg(c, '#3A1A1A', '#100606')
        k = pop(t, 0, 0.35)
        c.save(); c.translate(W / 2, H / 2 + 40); c.scale(0.95 * k, 0.95 * k); c.translate(-W / 2, -H / 2)
        gut(c)
        bt = W_(X, p.get('at'), 0.3)
        u = e_out(prog(t, bt, 1.8))
        x = lerp(400, 1050, clamp((t - bt) / 1.0))
        r = lerp(18, 85, u)
        c.drawCircle(x, 562, r, paint('#3DBE9A', 240)); c.drawCircle(x - r * 0.35, 562 - r * 0.35, r * 0.25, paint(WHITE, 150))
        c.restore()
        if u > 0.7:
            draw_x(c, 1200, 300, 70, t, bt + 1.4)
            tag(c, p.get('l1', 'BLOCKED'), 1200, 450, bt + 1.4, t, RED, WHITE, 70)
        tag(c, p.get('l0', 'IT KEEPS GROWING INSIDE'), W / 2, 120, bt + 0.2, t, YEL, INK, 50)
    else:  # xray
        c.clear(C('#05070A'))
        k = pop(t, 0, 0.35)
        c.save(); c.translate(W / 2, H / 2 + 20); c.scale(k, k)
        # simple x-ray torso: spine + ribs
        c.drawRoundRect(skia.Rect.MakeXYWH(-26, -420, 52, 840), 20, 20, paint('#CFD8E0', 220))
        for i in range(9):
            y = -360 + i * 70
            for sd in (-1, 1):
                pth = P(); pth.moveTo(0, y); pth.cubicTo(sd * 160, y - 40, sd * 300, y + 10, sd * 330, y + 90)
                c.drawPath(pth, paint('#AEBAC6', 170, 'stroke', 18))
        c.drawCircle(-120, 260, 60, paint('#B9C4CE', 14))   # bead: almost invisible
        c.restore()
        st = W_(X, p.get('at'), 0.6)
        if t > st:
            c.drawCircle(W / 2 - 120, H / 2 + 280, 90, paint(YEL, 255, 'stroke', 8))
            tag(c, p.get('l1', 'OFTEN INVISIBLE ON X-RAY'), W / 2 + 380, 820, st + 0.2, t, YEL, INK, 50)
    if p.get('title'): tag(c, p['title'], W / 2, 60, 0.05, t, WHITE, INK, 44)
