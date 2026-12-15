"""flat cartoon explainers for 'The Most Dangerous Phone Chargers Ever Sold' (same flat style as toons.py)"""
import skia, math, numpy as np
from core import *
from scenes import words_at, bg_fill, draw_x, draw_check, overlays

OUT = '#2B2323'
PLASTIC = '#F4F1EA'
PLASTIC_D = '#D9D3C6'
DARKG = '#2A2D33'
BLUE = '#3D8BFF'


def P(): return skia.Path()


def W_(X, key, default):
    return words_at(X, key, default)


# ------------------------------------------------------------------ shared drawing helpers
def bolt(c, x, y, s=1.0, col=YEL, a=255, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    p = P()
    pts = [(10, -60), (-26, 6), (-2, 6), (-14, 60), (26, -10), (2, -10), (18, -60)]
    p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close()
    c.drawPath(p, paint('#000000', a * 0.5, blur=6))
    c.drawPath(p, paint(col, a))
    c.drawPath(p, paint('#1A1A1A', a, 'stroke', 3))
    c.restore()


def sparks(c, x, y, t, s=1.0, n=9, col=YEL, seed=0):
    rng = np.random.default_rng(abs(int(seed)) * 7 + int(t * 12))
    for i in range(n):
        ang = rng.uniform(0, 2 * math.pi)
        r0 = rng.uniform(8, 20) * s; r1 = r0 + rng.uniform(25, 70) * s
        c.drawLine(x + r0 * math.cos(ang), y + r0 * math.sin(ang), x + r1 * math.cos(ang), y + r1 * math.sin(ang),
                   paint(col, 230, 'stroke', rng.uniform(3, 7) * s))
    c.drawCircle(x, y, 14 * s, paint(WHITE, 230, blur=6))


def flame(c, x, y, s, t, a=255, seed=0):
    """flickering cartoon flame, base at (x,y)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, (col, sc_) in enumerate([('#E5322B', 1.0), ('#FF8A1F', 0.72), ('#FFD23F', 0.45)]):
        fl = 1 + 0.08 * math.sin(t * 17 + k * 2 + seed) + 0.05 * math.sin(t * 29 + seed)
        w = 70 * sc_; h = 170 * sc_ * fl
        sway = math.sin(t * 6 + seed + k) * 10 * sc_
        p = P()
        p.moveTo(-w, 0)
        p.cubicTo(-w * 1.1, -h * 0.45, -w * 0.2 + sway, -h * 0.6, sway * 1.5, -h)
        p.cubicTo(w * 0.3 + sway, -h * 0.6, w * 1.15, -h * 0.4, w, 0)
        p.cubicTo(w * 0.6, w * 0.55, -w * 0.6, w * 0.55, -w, 0)
        p.close()
        c.drawPath(p, paint(col, a))
    c.restore()


def smoke(c, x, y, t, s=1.0, a=200, seed=0, spread=1.0):
    for i in range(7):
        ph = (t * 0.45 + i / 7 + seed * 0.13) % 1
        xx = x + math.sin(i * 2.3 + seed) * 40 * s * spread + ph * 60 * s * spread * (1 if i % 2 else -1)
        yy = y - ph * 260 * s
        r = (40 + ph * 90) * s
        c.drawCircle(xx, yy, r, paint('#5A5A5E', a * math.sin(ph * math.pi), blur=14 * s))


def wall_socket(c, x, y, s=1.0, kind='eu'):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -150, -150, 300, 300, 30, '#ECE7DC', shadow=(0, 10, 20, 120))
    c.drawRoundRect(skia.Rect.MakeXYWH(-150, -150, 300, 300), 30, 30, paint('#C9C2B4', 255, 'stroke', 4))
    if kind == 'eu':
        c.drawCircle(0, 0, 95, paint('#D8D1C3'))
        c.drawCircle(-38, 0, 13, paint('#2A2A2A')); c.drawCircle(38, 0, 13, paint('#2A2A2A'))
    else:
        c.drawRoundRect(skia.Rect.MakeXYWH(-40, -40, 14, 50), 4, 4, paint('#2A2A2A'))
        c.drawRoundRect(skia.Rect.MakeXYWH(26, -40, 14, 50), 4, 4, paint('#2A2A2A'))
        c.drawCircle(0, 50, 14, paint('#2A2A2A'))
    c.restore()


def phone(c, x, y, s=1.0, rot=0.0, screen='#18202C', t=0.0, batt=None, bolt_on=False, glow=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if glow > 0:
        c.drawRoundRect(skia.Rect.MakeXYWH(-140, -270, 280, 540), 50, 50, paint('#FF3B1F', 200 * glow, blur=40))
    rrect(c, -120, -250, 240, 500, 40, '#121316', shadow=(0, 16, 26, 160))
    c.drawRoundRect(skia.Rect.MakeXYWH(-120, -250, 240, 500), 40, 40, paint('#5A6270', 255, 'stroke', 4))
    c.drawRoundRect(skia.Rect.MakeXYWH(-106, -232, 212, 464), 26, 26, paint(screen))
    c.drawRoundRect(skia.Rect.MakeXYWH(-30, -224, 60, 14), 7, 7, paint('#000000'))
    if batt is not None:
        # battery icon centred on screen
        bw, bh = 120, 56
        c.drawRoundRect(skia.Rect.MakeXYWH(-bw / 2, -bh / 2, bw, bh), 10, 10, paint(WHITE, 255, 'stroke', 6))
        c.drawRect(skia.Rect.MakeXYWH(bw / 2 + 2, -12, 10, 24), paint(WHITE))
        col = GREEN if batt > 0.25 else RED
        c.drawRoundRect(skia.Rect.MakeXYWH(-bw / 2 + 8, -bh / 2 + 8, (bw - 16) * clamp(batt), bh - 16), 5, 5, paint(col))
        text(c, f'{int(round(batt * 100))}%', 0, 90, font('anton', 64), WHITE, 'c')
        if bolt_on: bolt(c, 0, -110, 0.8)
    c.restore()


def brick(c, x, y, s=1.0, col=PLASTIC, rot=0, label=None, open_=0.0, t=0.0, live=0.0):
    """cube USB charger seen from the side, prongs on the left. open_ lifts the front cover off"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    # prongs
    c.drawRoundRect(skia.Rect.MakeXYWH(-230, -70, 110, 26), 8, 8, paint('#B9BCC2'))
    c.drawRoundRect(skia.Rect.MakeXYWH(-230, 44, 110, 26), 8, 8, paint('#B9BCC2'))
    # inner board (visible when cover opens)
    c.drawRoundRect(skia.Rect.MakeXYWH(-120, -150, 260, 300), 30, 30, paint('#2F6B3F'))
    for i, (bx, by, bw, bh, bc) in enumerate([(-90, -110, 70, 90, '#1E1E1E'), (10, -120, 100, 60, '#C9A24A'), (-80, 20, 60, 60, '#3A62C9'),
                                              (10, -30, 40, 110, '#1E1E1E'), (70, 0, 40, 40, '#9A9A9A')]):
        c.drawRoundRect(skia.Rect.MakeXYWH(bx, by, bw, bh), 6, 6, paint(bc))
    if live > 0:
        pulse = 0.6 + 0.4 * math.sin(t * 14)
        c.drawRoundRect(skia.Rect.MakeXYWH(-110, -140, 120, 280), 20, 20, paint('#FF5A1F', 150 * live * pulse, blur=18))
        for yy in (-100, 0, 90):
            sparks(c, -70 + (yy % 50), yy, t, 0.6 * live, n=6, seed=yy)
    # cover
    oy = -lerp(0, 520, e_out(open_)); orot = lerp(0, -24, e_out(open_))
    c.save(); c.translate(0, oy); c.rotate(orot)
    rrect(c, -120, -150, 260, 300, 30, col, shadow=(0, 12, 24, 140))
    c.drawRoundRect(skia.Rect.MakeXYWH(-120, -150, 260, 300), 30, 30, paint(PLASTIC_D, 255, 'stroke', 4))
    c.drawRect(skia.Rect.MakeXYWH(100, -40, 40, 80), paint('#3A3A3A'))  # usb port
    if label:
        text(c, label, 10, 20, font('anton', 54), '#9A9488', 'c')
    c.restore()
    c.restore()


def hand(c, x, y, s=1.0, rot=0.0, col='#E8B48C', zap=0.0, t=0.0):
    """simple flat hand reaching (fingers pointing up/right)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    sk = col
    if zap > 0:
        sk = '#FF6B4A' if int(t * 16) % 2 else col
    c.drawRoundRect(skia.Rect.MakeXYWH(-60, 40, 120, 260), 50, 50, paint('#4A6FA5'))  # sleeve
    c.drawRoundRect(skia.Rect.MakeXYWH(-70, -60, 140, 140), 60, 60, paint(sk))
    for i, (fx, fh) in enumerate([(-52, 110), (-20, 135), (12, 130), (42, 105)]):
        c.drawRoundRect(skia.Rect.MakeXYWH(fx, -60 - fh + 20, 28, fh), 14, 14, paint(sk))
    c.drawRoundRect(skia.Rect.MakeXYWH(48, -10, 80, 30), 15, 15, paint(sk))  # thumb
    if zap > 0:
        for i in range(6):
            ang = i * 60 + t * 200
            r = 150 + 20 * math.sin(t * 30 + i)
            c.drawLine(0, 0, r * math.cos(math.radians(ang)), r * math.sin(math.radians(ang)), paint(YEL, 200 * zap, 'stroke', 6))
    c.restore()


def laptop(c, x, y, s=1.0, screen='#18202C', dead=0.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -300, -330, 600, 380, 18, '#2C2F36', shadow=(0, 14, 26, 150))
    scr = screen if dead < 0.5 else '#050505'
    c.drawRect(skia.Rect.MakeXYWH(-276, -308, 552, 334), paint(scr))
    p = P(); p.moveTo(-340, 50); p.lineTo(340, 50); p.lineTo(380, 110); p.lineTo(-380, 110); p.close()
    c.drawPath(p, paint('#B9BDC6'))
    c.drawRect(skia.Rect.MakeXYWH(-80, 60, 160, 16), paint('#9EA3AD'))
    c.restore()


def battery_cell(c, x, y, s=1.0, heat=0.0, t=0.0, swell=0.0):
    """pouch lithium cell. heat 0..1 colours it green->yellow->red"""
    if heat < 0.5: col = mix_hex('#3DBE5A', '#FFC72C', heat * 2)
    else: col = mix_hex('#FFC72C', '#E5322B', (heat - 0.5) * 2)
    c.save(); c.translate(x, y); c.scale(s, s)
    sw = 1 + 0.12 * swell
    c.save(); c.scale(1, sw)
    if heat > 0.55:
        c.drawRoundRect(skia.Rect.MakeXYWH(-190, -270, 380, 540), 40, 40, paint('#FF4A1F', 200 * (heat - 0.55) / 0.45, blur=40))
    rrect(c, -170, -250, 340, 500, 36, '#DADDE2', shadow=(0, 12, 24, 140))
    c.drawRoundRect(skia.Rect.MakeXYWH(-140, -220, 280, 440), 24, 24, paint(col))
    c.restore()
    c.drawRoundRect(skia.Rect.MakeXYWH(-90, -300, 50, 60), 6, 6, paint('#B9BCC2'))
    c.drawRoundRect(skia.Rect.MakeXYWH(40, -300, 50, 60), 6, 6, paint('#B9BCC2'))
    text(c, 'Li-ion', 0, 30, font('anton', 90), WHITE, 'c', a=230)
    c.restore()


def mix_hex(a, b, k):
    k = clamp(k)
    a = a.lstrip('#'); b = b.lstrip('#')
    ca = [int(a[i:i + 2], 16) for i in (0, 2, 4)]; cb = [int(b[i:i + 2], 16) for i in (0, 2, 4)]
    return '#' + ''.join(f'{int(round(x + (y - x) * k)):02X}' for x, y in zip(ca, cb))


def wifi(c, x, y, t, s=1.0, col=BLUE, a=255):
    for i in range(3):
        ph = (t * 1.4 - i * 0.25) % 1
        r = (40 + i * 45) * s
        p = P(); p.addArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), -135, 90)
        c.drawPath(p, paint(col, a * (0.35 + 0.65 * (1 - ph)), 'stroke', 12 * s))
    c.drawCircle(x, y, 12 * s, paint(col, a))


def tag(c, s, x, y, at, t, bg=YEL, fg=INK, size=40, rot=0):
    pill(c, s, x, y, size, bg, fg, sc=pop(t, at), rot=rot)


# ------------------------------------------------------------------ 1. INSIDE A CHARGER (isolation barrier)
def toon_inside(c, t, d, p, X):
    mode = p.get('mode', 'split')
    c.clear(C(CREAM))
    if mode == 'split':
        k = pop(t, 0.0, 0.35)
        c.save(); c.translate(W / 2, H / 2 + 40); c.scale(k, k)
        rrect(c, -760, -300, 1520, 600, 40, '#FFFFFF', shadow=(0, 16, 30, 120))
        c.drawRoundRect(skia.Rect.MakeXYWH(-740, -280, 700, 560), 28, 28, paint('#FBE1DB'))
        c.drawRoundRect(skia.Rect.MakeXYWH(40, -280, 700, 560), 28, 28, paint('#DDF3E2'))
        # AC sine on left
        ka = e_out(prog(t, W_(X, p.get('wall_at'), 0.5), 0.5))
        path = P()
        for i in range(0, 121):
            xx = -680 + 560 * i / 120 * ka
            yy = -20 + math.sin(i / 120 * math.pi * 6 + t * 8) * 90
            if i == 0: path.moveTo(xx, yy)
            else: path.lineTo(xx, yy)
        c.drawPath(path, paint(RED, 255, 'stroke', 12))
        # DC flat line on right
        kd = e_out(prog(t, W_(X, p.get('phone_at'), 1.4), 0.5))
        c.drawLine(100, 40, 100 + 560 * kd, 40, paint(GREEN, 255, 'stroke', 12))
        # barrier
        kb = e_out(prog(t, W_(X, p.get('bar_at'), 0.2), 0.45))
        c.drawRoundRect(skia.Rect.MakeXYWH(-24, lerp(280, -290, kb), 48, 580 * kb), 12, 12, paint(BLUE))
        c.restore()
        f = font('anton', 64)
        if t > W_(X, p.get('wall_at'), 0.5):
            tag(c, 'WALL SIDE', W / 2 - 390, 200, W_(X, p.get('wall_at'), 0.5), t, RED, WHITE, 44)
            big_n = font('anton', 120)
            text(c, p.get('v1', 'UP TO 240V'), W / 2 - 390, H / 2 + 260, big_n, RED, 'c', a=255 * clamp(prog(t, W_(X, p.get('v1_at'), 0.9), 0.3) * 2))
        if t > W_(X, p.get('phone_at'), 1.4):
            tag(c, 'PHONE SIDE', W / 2 + 390, 200, W_(X, p.get('phone_at'), 1.4), t, GREEN, WHITE, 44)
            text(c, p.get('v2', '5V'), W / 2 + 390, H / 2 + 260, font('anton', 120), GREEN, 'c', a=255 * clamp(prog(t, W_(X, p.get('v2_at'), 1.6), 0.3) * 2))
        tag(c, 'INSULATION BARRIER', W / 2, H - 70, W_(X, p.get('bar_at'), 0.2) + 0.2, t, BLUE, WHITE, 40)
        if p.get('title'): tag(c, p['title'], W / 2, 80, 0.05, t, YEL, INK, 46)
    elif mode == 'compare':
        for side in (0, 1):
            cx = 520 if side == 0 else 1400
            at = 0.1 if side == 0 else W_(X, p.get('b_at'), 1.0)
            k = pop(t, at, 0.4)
            if k <= 0: continue
            c.save(); c.translate(cx, 560); c.scale(k, k)
            rrect(c, -330, -230, 660, 460, 34, '#FFFFFF', shadow=(0, 14, 26, 120))
            c.drawRoundRect(skia.Rect.MakeXYWH(-310, -210, 300, 420), 24, 24, paint('#FBE1DB'))
            c.drawRoundRect(skia.Rect.MakeXYWH(10, -210, 300, 420), 24, 24, paint('#DDF3E2'))
            if side == 0:
                c.drawRoundRect(skia.Rect.MakeXYWH(-30, -220, 60, 440), 12, 12, paint(BLUE))
            else:
                # thin, gappy barrier + parts squeezed close
                kk = e_out(prog(t, W_(X, p.get('thin_at'), 1.6), 0.5))
                wdt = lerp(60, 10, kk)
                for yy in range(-220, 220, 70):
                    c.drawRect(skia.Rect.MakeXYWH(-wdt / 2, yy, wdt, 46), paint(BLUE))
                c.drawRoundRect(skia.Rect.MakeXYWH(-70 + 40 * kk, -60, 50, 120), 8, 8, paint('#1E1E1E'))
                c.drawRoundRect(skia.Rect.MakeXYWH(20 - 40 * kk + 10, -60, 50, 120), 8, 8, paint('#C9A24A'))
                kz = prog(t, W_(X, p.get('none_at'), 99), 0.2)
                if kz > 0:
                    sparks(c, 0, 0, t, 0.9, seed=3)
            c.restore()
            pill(c, 'REAL' if side == 0 else 'FAKE', cx, 220, 54, GREEN if side == 0 else RED, WHITE, sc=k)
            lab = p.get('la', 'THICK INSULATION') if side == 0 else p.get('lb', 'CORNERS CUT')
            pill(c, lab, cx, 880, 38, INK, WHITE, sc=pop(t, at + 0.3))
            if side == 0: draw_check(c, cx + 300, 330, 50, t, 0.5)
            else: draw_x(c, cx + 300, 330, 50, t, W_(X, p.get('x_at'), at + 0.6))
    else:  # 'fail': fake charger -> bolt travels down cable -> phone -> hand
        k = pop(t, 0.0, 0.35)
        wall_socket(c, 200, 470, 0.9 * k, 'us')
        brick(c, 430, 470, 0.75 * k, label='', t=t)
        # cable path from charger to phone
        pts = [(540, 470), (760, 470), (900, 760), (1150, 760), (1300, 640)]
        cp = P(); cp.moveTo(*pts[0]); cp.cubicTo(760, 470, 800, 780, 1000, 780); cp.cubicTo(1180, 780, 1240, 700, 1300, 640)
        c.drawPath(cp, paint('#F2F2F2', 255, 'stroke', 18)); c.drawPath(cp, paint('#BDBDBD', 255, 'stroke', 3))
        ph = 0.95 * k
        phone(c, 1400, 470, ph * 0.8, rot=-12, t=t)
        hz = prog(t, W_(X, p.get('hand_at'), d * 0.75), 0.3)
        hand(c, 1520, 720, 0.9, rot=-20, zap=hz, t=t)
        ft = W_(X, p.get('fail_at'), 0.6)
        kf = prog(t, ft, max(0.8, d * 0.5))
        if t > ft:
            # travelling bolt along cable
            meas = skia.PathMeasure(cp, False)
            L = meas.getLength()
            pos, _tan = meas.getPosTan(L * min(1, kf * 1.3))
            if pos is not None:
                bolt(c, pos.x(), pos.y(), 1.0, rot=10)
            sparks(c, 470, 470, t, 0.8, seed=1)
            # glow on cable behind bolt
            seg = P(); meas.getSegment(0, L * min(1, kf * 1.3), seg, True)
            c.drawPath(seg, paint(YEL, 200, 'stroke', 14, blur=4))
        tag(c, p.get('l1', 'WALL VOLTAGE'), 470, 250, ft + 0.1, t, RED, WHITE, 42)
        tag(c, p.get('l2', 'INTO THE PHONE'), 1400, 140, W_(X, p.get('phone_at'), ft + 0.6), t, YEL, INK, 42)
        tag(c, p.get('l3', 'INTO YOUR HAND'), 1460, 980, W_(X, p.get('hand_at'), d * 0.75), t, RED, WHITE, 46)


# ------------------------------------------------------------------ 2. NOKIA: cover comes loose (side view, plugged into wall)
def wall_slab(c, x1=330):
    c.drawRect(skia.Rect.MakeXYWH(0, 0, x1, H), paint('#D9CBB3'))
    for i in range(0, H, 90):
        c.drawLine(0, i, x1, i, paint('#C9BA9F', 255, 'stroke', 3))
    c.drawRect(skia.Rect.MakeXYWH(x1 - 26, 380, 26, 320), paint('#EFE8DA'))
    c.drawRect(skia.Rect.MakeXYWH(x1 - 4, 0, 8, H), paint('#B7A688'))


def toon_shell(c, t, d, p, X):
    radial_bg(c, '#2B3346', '#0E1118')
    wall_slab(c, 330)
    k = pop(t, 0.0, 0.35)
    ot = W_(X, p.get('open_at'), 0.8)
    ko = prog(t, ot, 0.7) if p.get('mode') != 'closed' else 0
    lv = clamp((t - ot - 0.3) / 0.4) if (t > ot and ko > 0) else 0
    brick(c, 330 + 230 * 1.25, 540, 1.25 * k, col=p.get('col', '#2D2F33'), open_=ko * 0.6, t=t, live=lv)
    if lv > 0:
        tag(c, p.get('l1', 'LIVE PARTS EXPOSED'), 1330, 300, ot + 0.5, t, RED, WHITE, 52)
    elif p.get('l0'):
        tag(c, p['l0'], 1330, 300, 0.3, t, YEL, INK, 48)
    ht = W_(X, p.get('hand_at'), 99)
    if t > ht - 0.6:
        kh = e_out(prog(t, ht - 0.6, 0.6))
        zap = clamp((t - ht) / 0.2) if t > ht else 0
        hand(c, lerp(1750, 1060, kh), lerp(1050, 760, kh), 0.95, rot=-55, zap=zap, t=t)
        if zap > 0:
            bolt(c, 880, 640, 1.4, rot=-20)
            tag(c, 'ELECTRIC SHOCK', 1330, 980, ht + 0.1, t, YEL, INK, 50)
    if p.get('title'): tag(c, p['title'], W / 2 + 150, 80, 0.05, t, YEL, INK, 46)


# ------------------------------------------------------------------ 3. APPLE PLUG breaks off, part stays in the wall
def toon_plug(c, t, d, p, X):
    radial_bg(c, '#2B3346', '#0E1118')
    wall_slab(c, 380)
    k = pop(t, 0.0, 0.35)
    bt = W_(X, p.get('break_at'), d * 0.45)
    kb = e_io(prog(t, bt, 0.6))
    off = lerp(0, 520, kb)
    # brick (white power adapter)
    c.save(); c.translate(712 + off, 540); c.scale(k, k)
    rrect(c, -160, -230, 380, 460, 60, '#F7F7F7', shadow=(0, 16, 30, 160))
    c.drawRoundRect(skia.Rect.MakeXYWH(-160, -230, 380, 460), 60, 60, paint('#D5D5D5', 255, 'stroke', 4))
    c.restore()
    # plug head ("duckhead") stays in the wall once broken
    hx = 380 + (0 if kb > 0.02 else 0)
    c.save(); c.translate(hx, 540); c.scale(k, k)
    rrect(c, 0, -110, 170, 220, 22, '#EDEDED', shadow=(0, 8, 16, 120))
    c.restore()
    if kb > 0.02:
        jag = P(); jag.moveTo(hx + 170, 430)
        for i in range(9):
            jag.lineTo(hx + 170 + (14 if i % 2 else -8), 430 + i * 27.5)
        c.drawPath(jag, paint('#9A9A9A', 255, 'stroke', 6))
        pulse = 0.6 + 0.4 * math.sin(t * 12)
        for yy in (500, 580):
            c.drawRoundRect(skia.Rect.MakeXYWH(hx + 160, yy - 10, 70, 20), 6, 6, paint('#C9CDD3'))
            c.drawRoundRect(skia.Rect.MakeXYWH(hx + 160, yy - 18, 80, 36), 12, 12, paint('#FF6A1F', 170 * pulse, blur=12))
        sparks(c, hx + 240, 540, t, 0.7, seed=5)
        tag(c, p.get('l1', 'BROKEN OFF · STILL LIVE'), 700, 250, bt + 0.4, t, RED, WHITE, 50)
    if p.get('title'): tag(c, p['title'], W / 2 + 150, 80, 0.05, t, YEL, INK, 46)
    if p.get('hand_at'):
        ht = W_(X, p.get('hand_at'), 99)
        if t > ht - 0.5:
            kh = e_out(prog(t, ht - 0.5, 0.5))
            zap = clamp((t - ht) / 0.2) if t > ht else 0
            hand(c, lerp(1500, 860, kh), lerp(1050, 760, kh), 0.9, rot=-50, zap=zap, t=t)


# ------------------------------------------------------------------ 4. USB-C CABLE: miswired / too much power
def toon_cable(c, t, d, p, X):
    mode = p.get('mode', 'fry')
    c.clear(C(CREAM))
    k = pop(t, 0.0, 0.35)
    brick(c, 330, 600, 0.75 * k, label='', t=t)
    laptop(c, 1440, 640, 0.95 * k, dead=1.0 if (mode == 'fry' and t > W_(X, p.get('fry_at'), d * 0.5) + 0.5) else 0.0, t=t)
    # cable
    cp = P(); cp.moveTo(440, 600); cp.cubicTo(700, 600, 760, 860, 960, 860); cp.cubicTo(1080, 860, 1100, 700, 1120, 690)
    c.drawPath(cp, paint('#2A2A2A', 255, 'stroke', 22))
    # magnifier showing wires
    mt = W_(X, p.get('wire_at'), 0.5)
    km = pop(t, mt, 0.4) if (mode == 'fry' or p.get('wire_at') is not None) else 0
    if km > 0:
        c.save(); c.translate(760, 330); c.scale(km, km)
        c.drawCircle(0, 0, 210, paint(WHITE, 255)); c.drawCircle(0, 0, 210, paint('#2A2A2A', 255, 'stroke', 14))
        c.drawLine(140, 150, 230, 240, paint('#2A2A2A', 255, 'stroke', 26))
        c.save(); c.clipPath(_circle(0, 0, 200))
        wired = prog(t, W_(X, p.get('mis_at'), mt + 0.8), 0.6)
        cols = [RED, '#1A1A1A', '#3D8BFF', GREEN]
        for i, col in enumerate(cols):
            y0 = -90 + i * 60
            y1 = y0 if (wired <= 0 or i > 1) else (-90 + (1 - i) * 60)
            yy1 = lerp(y0, y1, e_io(wired))
            path = P(); path.moveTo(-220, y0); path.cubicTo(-40, y0, 40, yy1, 220, yy1)
            c.drawPath(path, paint(col, 255, 'stroke', 26))
        c.restore()
        c.restore()
        if wired > 0.5:
            tag(c, p.get('l1', 'MISWIRED'), 760, 600, W_(X, p.get('mis_at'), mt + 0.8) + 0.3, t, RED, WHITE, 50, rot=-4)
    if mode == 'pull':
        # too much power: big arrows from charger into laptop/phone, charger glows red
        kt = prog(t, W_(X, p.get('pull_at'), 0.8), 0.5)
        if kt > 0:
            meas = skia.PathMeasure(cp, False); L = meas.getLength()
            for i in range(6):
                u = ((t * 0.8 + i / 6) % 1)
                pos, _ = meas.getPosTan(L * u)
                c.drawCircle(pos.x(), pos.y(), 16, paint(YEL))
            c.drawRoundRect(skia.Rect.MakeXYWH(160, 440, 260, 320), 40, 40, paint('#FF3B1F', 140 * clamp(kt) * (0.7 + 0.3 * math.sin(t * 9)), blur=30))
            tag(c, p.get('l2', '"GIVE ME MORE POWER"'), 1440, 220, W_(X, p.get('pull_at'), 0.8), t, YEL, INK, 44)
            tag(c, p.get('l3', 'CHARGER OVERLOADED'), 330, 900, W_(X, p.get('pull_at'), 0.8) + 0.6, t, RED, WHITE, 40)
    if mode == 'fry':
        ft = W_(X, p.get('fry_at'), d * 0.5)
        if t > ft:
            meas = skia.PathMeasure(cp, False); L = meas.getLength()
            u = clamp((t - ft) / 0.5)
            pos, _ = meas.getPosTan(L * u)
            if u < 1: bolt(c, pos.x(), pos.y(), 1.1)
            if t > ft + 0.5:
                smoke(c, 1440, 420, t, 1.0, 200)
                sparks(c, 1150, 690, t, 0.9, seed=8)
                tag(c, p.get('l4', 'LAPTOP: FRIED'), 1440, 900, ft + 0.6, t, RED, WHITE, 50)


def _circle(x, y, r):
    pth = P(); pth.addCircle(x, y, r); return pth


# ------------------------------------------------------------------ 5. THERMAL RUNAWAY
def toon_runaway(c, t, d, p, X):
    radial_bg(c, '#2A2526', '#0C0B0B')
    t0 = W_(X, p.get('heat_at'), 0.3)
    h = clamp((t - t0) / max(0.8, p.get('dur', d * 0.7)))
    h = h ** 1.6
    k = pop(t, 0, 0.35)
    shake = (math.sin(t * 70) * 10 * clamp((h - 0.7) / 0.3)) if h > 0.7 else 0
    battery_cell(c, W / 2 - 160 + shake, H / 2 + 60, 0.95 * k, heat=h, t=t, swell=clamp((h - 0.6) / 0.4))
    # thermometer
    tx, ty = 1380, 240
    c.drawRoundRect(skia.Rect.MakeXYWH(tx - 34, ty, 68, 560), 34, 34, paint('#EFEFEF'))
    c.drawCircle(tx, ty + 600, 70, paint('#EFEFEF'))
    col = mix_hex('#FFC72C', '#E5322B', h)
    c.drawCircle(tx, ty + 600, 52, paint(col))
    fill = 520 * clamp(0.08 + h)
    c.drawRoundRect(skia.Rect.MakeXYWH(tx - 18, ty + 560 - fill, 36, fill + 30), 18, 18, paint(col))
    for i in range(6):
        c.drawLine(tx + 40, ty + 60 + i * 90, tx + 70, ty + 60 + i * 90, paint('#BDBDBD', 255, 'stroke', 5))
    if p.get('arrows', True) and h > 0.15:
        a_ = clamp((h - 0.15) * 3)
        for i in range(3):
            ph = (t * 1.2 + i / 3) % 1
            text(c, '▲', tx + 150, ty + 520 - ph * 400, font('anton', 70), RED, 'c', a=255 * a_ * math.sin(ph * math.pi))
    stg = p.get('stages', [('DAMAGED OR BADLY MADE', 0.0), ('OVERHEATS', 0.3), ('HEATS ITSELF UP', 0.55), ('VENTS · FIRE · EXPLOSION', 0.85)])
    for s_, th in stg:
        if h >= th:
            last = s_
    try:
        lab = last
    except NameError:
        lab = stg[0][0]
    tag(c, lab, W / 2, H - 70, t0 if lab == stg[0][0] else 0, t, RED if h > 0.5 else YEL, WHITE if h > 0.5 else INK, 48)
    if h > 0.82:
        sm = clamp((h - 0.82) / 0.18)
        smoke(c, W / 2 - 160, 230, t, 1.3, 220 * sm)
        flame(c, W / 2 - 160, 310, 1.2 * sm, t, 255 * sm)
    if p.get('title'): tag(c, p['title'], W / 2, 80, 0.05, t, YEL, INK, 46)


# ------------------------------------------------------------------ 6. O.MG cable: hidden implant + wifi
def toon_omg(c, t, d, p, X):
    mode = p.get('mode', 'reveal')
    radial_bg(c, '#16202E', '#06090D')
    k = pop(t, 0, 0.35)
    if mode == 'reveal':
        # giant usb-a plug, x-ray circle reveals chip
        c.save(); c.translate(W / 2 - 80, H / 2 + 20); c.scale(k, k)
        c.drawRoundRect(skia.Rect.MakeXYWH(-520, -120, 560, 240), 30, 30, paint('#F2F2F2'))
        c.drawRect(skia.Rect.MakeXYWH(40, -90, 300, 180), paint('#C9CDD3'))
        c.drawRect(skia.Rect.MakeXYWH(80, -50, 220, 40), paint('#E2E5E9'))
        c.drawRect(skia.Rect.MakeXYWH(-1200, -34, 680, 68), paint('#F2F2F2'))
        xr = e_out(prog(t, W_(X, p.get('xray_at'), 0.6), 0.5))
        if xr > 0:
            c.save(); c.clipPath(_circle(-260, 0, 230 * xr))
            c.drawRect(skia.Rect.MakeXYWH(-560, -260, 700, 520), paint('#0D2A1E'))
            c.drawRoundRect(skia.Rect.MakeXYWH(-420, -70, 200, 140), 10, 10, paint('#1E1E1E'))
            for i in range(6):
                c.drawRect(skia.Rect.MakeXYWH(-410 + i * 32, -90, 14, 20), paint('#C9A24A'))
                c.drawRect(skia.Rect.MakeXYWH(-410 + i * 32, 70, 14, 20), paint('#C9A24A'))
            text(c, 'Wi-Fi', -320, 16, font('anton', 44), GREEN, 'c')
            p2 = P(); p2.moveTo(-200, -40); p2.lineTo(-80, -40); p2.lineTo(-80, -120)
            for j in range(4):
                p2.lineTo(-60 + j * 30, -120); p2.lineTo(-60 + j * 30, -150); p2.lineTo(-45 + j * 30, -150); p2.lineTo(-45 + j * 30, -120)
            c.drawPath(p2, paint('#C9A24A', 255, 'stroke', 6))
            c.restore()
            c.drawCircle(-260, 0, 230 * xr, paint(GREEN, 255, 'stroke', 10))
            wifi(c, -260, -280, t, 1.1, GREEN, 255 * xr)
        c.restore()
        tag(c, p.get('l1', 'HIDDEN IMPLANT'), W / 2, H - 120, W_(X, p.get('xray_at'), 0.6) + 0.4, t, GREEN, INK, 48)
        if p.get('title'): tag(c, p['title'], W / 2, 80, 0.05, t, YEL, INK, 46)
    else:
        laptop(c, 640, 600, 0.95 * k, screen='#0B0F14', t=t)
        # cable into laptop side
        c.drawRect(skia.Rect.MakeXYWH(930, 610, 140, 26), paint('#F2F2F2'))
        cp = P(); cp.moveTo(1070, 623); cp.cubicTo(1160, 623, 1140, 860, 1260, 900)
        c.drawPath(cp, paint('#F2F2F2', 255, 'stroke', 14))
        c.drawCircle(1000, 623, 30, paint(GREEN, 160 * (0.6 + 0.4 * math.sin(t * 6)), blur=10))
        at = W_(X, p.get('atk_at'), 0.5)
        # attacker phone
        ka = pop(t, at, 0.4)
        phone(c, 1560, 470, 0.85 * ka, rot=8, screen='#3A1014', t=t, glow=0.35 * ka)
        if ka > 0.5:
            c.save(); c.translate(1560, 470); c.rotate(8)
            text(c, '>_', 0, 20, font('mono', 90), RED, 'c', a=255 * clamp((ka - 0.5) * 2))
            c.restore()
        if t > at:
            wifi(c, 1060, 560, t, 1.0, GREEN)
            for i in range(4):
                u = ((t * 0.9 + i / 4) % 1)
                x = lerp(1480, 1080, u); y = lerp(420, 590, u)
                c.drawCircle(x, y, 9, paint(GREEN, 255 * math.sin(u * math.pi)))
        # terminal typing on laptop
        lines = p.get('lines', ['> connected', '> open terminal', '> run commands...', '> as if typing on', '  YOUR keyboard'])
        tt = W_(X, p.get('type_at'), at + 0.5)
        if t > tt:
            n = int((t - tt) * 26)
            fnt = font('mono', 34)
            done = 0
            for i, ln in enumerate(lines):
                if done >= n: break
                s_ = ln[:max(0, n - done)]
                text(c, s_, 380, 340 + i * 50, fnt, GREEN, 'l')
                done += len(ln)
        tag(c, p.get('l1', 'ATTACKER NEARBY'), 1560, 920, at + 0.3, t, RED, WHITE, 42)
        if p.get('l2'):
            tag(c, p['l2'], 640, 160, W_(X, p.get('l2_at'), tt + 0.8), t, YEL, INK, 44)


# ------------------------------------------------------------------ 7. JUICE JACKING kiosk
def toon_juice(c, t, d, p, X):
    mode = p.get('mode', 'data')
    c.clear(C(CREAM))
    k = pop(t, 0, 0.35)
    # kiosk
    c.save(); c.translate(430, 560); c.scale(k, k)
    rrect(c, -190, -380, 380, 760, 30, '#2E3440', shadow=(0, 16, 30, 140))
    c.drawRoundRect(skia.Rect.MakeXYWH(-160, -350, 320, 120), 16, 16, paint('#4C9AFF'))
    text(c, 'FREE', 0, -300, font('anton', 54), WHITE, 'c')
    text(c, 'CHARGING', 0, -246, font('anton', 40), WHITE, 'c')
    for i in range(4):
        c.drawRoundRect(skia.Rect.MakeXYWH(-110, -160 + i * 110, 220, 70), 10, 10, paint('#1B1F27'))
        c.drawRect(skia.Rect.MakeXYWH(-50, -138 + i * 110, 100, 26), paint('#8A93A3'))
    c.restore()
    phone(c, 1460, 520, 0.95 * k, rot=6, t=t)
    cp = P(); cp.moveTo(500, 500); cp.cubicTo(800, 500, 900, 900, 1150, 860); cp.cubicTo(1330, 830, 1360, 800, 1420, 780)
    c.drawPath(cp, paint('#F2F2F2', 255, 'stroke', 26)); c.drawPath(cp, paint('#BDBDBD', 255, 'stroke', 3))
    meas = skia.PathMeasure(cp, False); L = meas.getLength()
    # power dots -> phone
    pa = W_(X, p.get('power_at'), 0.4)
    if t > pa:
        for i in range(6):
            u = ((t * 0.7 + i / 6) % 1)
            pos, _ = meas.getPosTan(L * u)
            bolt(c, pos.x(), pos.y() - 34, 0.35)
        tag(c, 'POWER', 960, 1000, pa, t, YEL, INK, 42)
    da = W_(X, p.get('data_at'), 99)
    if t > da:
        blocked = mode == 'block'
        for i in range(5):
            u = ((t * 0.55 + i / 5) % 1)
            uu = 1 - u
            if blocked and uu > 0.55:
                continue
            pos, _ = meas.getPosTan(L * uu)
            rrect(c, pos.x() - 22, pos.y() + 14, 44, 30, 4, '#3D8BFF')
            text(c, '01', pos.x(), pos.y() + 38, font('mono', 20), WHITE, 'c')
        if blocked:
            pos, _ = meas.getPosTan(L * 0.6)
            c.drawCircle(pos.x(), pos.y(), 60, paint(GREEN))
            draw_check(c, pos.x(), pos.y(), 32, t, da + 0.2, WHITE)
            tag(c, p.get('lb', 'CHARGE-ONLY CABLE: DATA BLOCKED'), W / 2 + 120, 150, da + 0.2, t, GREEN, WHITE, 42)
        else:
            tag(c, 'DATA', 700, 380, da, t, '#3D8BFF', WHITE, 42)
            if p.get('skull_at'):
                sa = W_(X, p.get('skull_at'), da + 0.6)
                ks = pop(t, sa, 0.35)
                if ks > 0:
                    c.save(); c.translate(1460, 470); c.scale(ks, ks)
                    c.drawCircle(0, 0, 90, paint(RED))
                    text(c, 'MALWARE?', 0, 160, font('anton', 50), RED, 'c')
                    c.drawCircle(-30, -10, 20, paint(WHITE)); c.drawCircle(30, -10, 20, paint(WHITE))
                    c.drawRect(skia.Rect.MakeXYWH(-30, 30, 60, 30), paint(WHITE))
                    c.restore()
    if p.get('title'): tag(c, p['title'], W / 2, 80, 0.05, t, YEL, INK, 46)


# ------------------------------------------------------------------ 8. NOTE 7 charge cap
def toon_cap(c, t, d, p, X):
    mode = p.get('mode', 'cap')
    radial_bg(c, '#26304A', '#121722')
    k = pop(t, 0, 0.35)
    if mode == 'cap':
        ft = W_(X, p.get('fill_at'), 0.3)
        lvl = lerp(0.12, 0.6, e_out(prog(t, ft, 1.4)))
        phone(c, W / 2 - 300, H / 2 + 20, 1.35 * k, t=t, batt=lvl, bolt_on=True)
        if lvl > 0.58:
            tag(c, p.get('l1', 'MAX 60%'), W / 2 + 330, H / 2 - 60, ft + 1.4, t, YEL, INK, 80)
            tag(c, p.get('l2', 'LESS CHARGE = LESS FIRE RISK'), W / 2 + 330, H / 2 + 90, W_(X, p.get('l2_at'), ft + 1.8), t, WHITE, INK, 40)
            # lock icon
            kl = pop(t, ft + 1.5, 0.3)
            c.save(); c.translate(W / 2 + 330, H / 2 - 260); c.scale(kl, kl)
            c.drawRoundRect(skia.Rect.MakeXYWH(-60, -20, 120, 100), 14, 14, paint(YEL))
            p_ = P(); p_.addArc(skia.Rect.MakeXYWH(-40, -80, 80, 110), 180, 180); c.drawPath(p_, paint(YEL, 255, 'stroke', 16))
            c.restore()
    elif mode == 'zero':
        phone(c, W / 2 - 300, H / 2 + 20, 1.35 * k, t=t, batt=0.0, bolt_on=True)
        draw_x(c, W / 2 - 300, H / 2 - 120, 90, t, W_(X, p.get('x_at'), 0.5))
        tag(c, p.get('l1', 'CHARGING DISABLED'), W / 2 + 360, H / 2, W_(X, p.get('x_at'), 0.5) + 0.2, t, RED, WHITE, 64)
    else:  # squeeze: battery corner pinched by casing -> short
        st = W_(X, p.get('sq_at'), 0.4)
        ks = e_io(prog(t, st, 0.8))
        c.save(); c.translate(W / 2 - 200, H / 2 + 40); c.scale(k, k)
        rrect(c, -330, -300, 660, 600, 30, '#3A3F4B')
        c.drawRoundRect(skia.Rect.MakeXYWH(-290, -260 + 0, 580 - 50 * ks, 520), 20, 20, paint('#2FA25A'))
        # layers
        for i in range(7):
            yy = -220 + i * 62
            c.drawLine(-260, yy, 260 - 60 * ks * (1 if i < 3 else 0), yy - (30 * ks if i < 3 else 0), paint('#1E5E37', 255, 'stroke', 8))
        # casing pressing from top-right
        c.drawRect(skia.Rect.MakeXYWH(200 - 60 * ks, -320, 160, 200 + 40 * ks), paint('#6A7080'))
        if ks > 0.8:
            sparks(c, 230, -190, t, 1.1, seed=2)
        c.restore()
        tag(c, p.get('l1', 'SQUEEZED TOO TIGHT'), W / 2 + 460, 320, st + 0.4, t, YEL, INK, 46)
        tag(c, p.get('l2', 'SHORT CIRCUIT'), W / 2 + 460, 460, st + 0.9, t, RED, WHITE, 52)
    if p.get('title'): tag(c, p['title'], W / 2, 80, 0.05, t, YEL, INK, 46)


# ------------------------------------------------------------------ 9. ANKER recall: write RECALLED -> photo -> recycle not trash
def toon_recallsteps(c, t, d, p, X):
    c.clear(C(CREAM))
    k = pop(t, 0, 0.35)
    img = load_img(p['img'])
    ar = img.width() / img.height()
    hh = 330; ww = hh * ar
    if ww > 560: ww = 560; hh = ww / ar
    cx, cy = 420, 540
    c.save(); c.translate(cx, cy); c.scale(k, k); c.rotate(-3)
    draw_img(c, img, -ww / 2, -hh / 2, ww, hh)
    c.restore()
    wt = W_(X, p.get('write_at'), 0.5)
    marker(c, 'RECALLED', cx, cy - 10, 86, RED, -10, prog_=e_out(prog(t, wt, 0.7)), shadow=False)
    tag(c, '1. WRITE "RECALLED"', cx, 860, wt, t, YEL, INK, 38)
    pt = W_(X, p.get('photo_at'), wt + 1.0)
    kp = pop(t, pt, 0.3)
    if kp > 0:
        c.save(); c.translate(960, 520); c.scale(kp, kp)
        rrect(c, -130, -90, 260, 180, 24, '#2A2A2A')
        c.drawCircle(0, 0, 60, paint('#5A6A80')); c.drawCircle(0, 0, 36, paint('#1A1A1A'))
        c.drawRect(skia.Rect.MakeXYWH(-90, -120, 80, 36), paint('#2A2A2A'))
        c.restore()
        fl = clamp(1 - (t - pt - 0.15) / 0.25) if t > pt + 0.15 else 0
        if fl > 0: c.drawRect(skia.Rect.MakeWH(W, H), paint(WHITE, 200 * fl))
        tag(c, '2. TAKE A PHOTO', 960, 860, pt, t, YEL, INK, 38)
    dt = W_(X, p.get('dispose_at'), pt + 1.0)
    kd = pop(t, dt, 0.3)
    if kd > 0:
        # trash can (X) and recycling (check)
        c.save(); c.translate(1430, 430); c.scale(kd * 0.8, kd * 0.8)
        c.drawRoundRect(skia.Rect.MakeXYWH(-90, -60, 180, 220), 16, 16, paint('#7A7F8A'))
        c.drawRect(skia.Rect.MakeXYWH(-110, -90, 220, 30), paint('#5A5F6A'))
        c.restore()
        draw_x(c, 1430, 470, 70, t, dt + 0.2)
        c.save(); c.translate(1700, 430); c.scale(kd * 0.8, kd * 0.8)
        c.drawCircle(0, 30, 120, paint(GREEN))
        for i in range(3):
            c.save(); c.rotate(i * 120)
            pa = P(); pa.addArc(skia.Rect.MakeXYWH(-70, -40, 140, 140), 200, 80); c.drawPath(pa, paint(WHITE, 255, 'stroke', 16))
            c.restore()
        c.restore()
        tag(c, 'NOT THE TRASH', 1430, 250, dt + 0.2, t, RED, WHITE, 34)
        tag(c, 'BATTERY RECYCLING', 1700, 680, W_(X, p.get('facility_at'), dt + 0.5), t, GREEN, WHITE, 34)
        tag(c, '3. DISPOSE SAFELY', 1560, 860, dt, t, YEL, INK, 38)
    credit(c, p.get('credit'))


# ------------------------------------------------------------------ 10. GARBAGE TRUCK fire
def toon_truck(c, t, d, p, X):
    c.clear(C('#BFE3F2'))
    c.drawRect(skia.Rect.MakeXYWH(0, 820, W, 260), paint('#7C858F'))
    for i in range(8):
        c.drawRect(skia.Rect.MakeXYWH(((i * 300 - t * 260) % (W + 300)) - 150, 930, 140, 16), paint(WHITE, 200))
    k = pop(t, 0, 0.35)
    c.save(); c.translate(W / 2 + 40, 640); c.scale(k, k)
    rrect(c, -520, -260, 700, 360, 24, '#2F9E57')
    rrect(c, 180, -170, 300, 270, 30, '#F2F2F2')
    c.drawRect(skia.Rect.MakeXYWH(260, -140, 170, 110), paint('#8FD0EE'))
    for wx in (-380, -80, 330):
        c.drawCircle(wx, 120, 78, paint('#1E1E1E')); c.drawCircle(wx, 120, 34, paint('#9A9A9A'))
    text(c, 'TRASH', -170, -60, font('anton', 90), WHITE, 'c')
    c.restore()
    ft = W_(X, p.get('fire_at'), 0.6)
    kf = clamp((t - ft) / 0.5) if t > ft else 0
    if kf > 0:
        smoke(c, W / 2 - 200, 360, t, 1.4, 220 * kf, spread=1.6)
        flame(c, W / 2 - 300, 400, 1.3 * kf, t, seed=1)
        flame(c, W / 2 - 100, 400, 1.0 * kf, t, seed=4)
        tag(c, p.get('l1', 'LITHIUM BATTERY + CRUSHER = FIRE'), W / 2, 120, ft + 0.2, t, RED, WHITE, 46)


# ------------------------------------------------------------------ 11. PLANE CABIN fire in overhead bin
def toon_cabin(c, t, d, p, X):
    mode = p.get('mode', 'fire')
    c.clear(C('#1B2232'))
    k = e_out(prog(t, 0, 0.4))
    # fuselage tube
    c.save(); c.translate(W / 2, H / 2 + 40)
    tube = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-900, -330, 1800, 660), 320, 320)
    c.drawRRect(tube, paint('#E8ECF2'))
    c.save(); c.clipRRect(tube)
    c.drawRect(skia.Rect.MakeXYWH(-900, -330, 1800, 660), paint('#F4F6F9'))
    c.drawRect(skia.Rect.MakeXYWH(-900, 220, 1800, 120), paint('#5C6B82'))  # floor
    # windows
    for i in range(14):
        x = -800 + i * 125
        c.drawRoundRect(skia.Rect.MakeXYWH(x, -90, 54, 80), 26, 26, paint('#9CC9F0'))
    # overhead bins
    for i in range(7):
        x = -840 + i * 250
        c.drawRoundRect(skia.Rect.MakeXYWH(x, -270, 230, 130), 18, 18, paint('#D4DAE3'))
        c.drawRoundRect(skia.Rect.MakeXYWH(x, -270, 230, 130), 18, 18, paint('#AEB7C4', 255, 'stroke', 4))
    # seats + heads
    for i in range(12):
        x = -800 + i * 140
        c.drawRoundRect(skia.Rect.MakeXYWH(x, 20, 70, 200), 20, 20, paint('#3B5BA9'))
        c.drawCircle(x + 10, 40, 34, paint(['#E8B48C', '#B07A52', '#F3C9A2', '#7A4B2A'][i % 4]))
    bin_x = -840 + 5 * 250
    ft = W_(X, p.get('fire_at'), 0.4)
    kf = clamp((t - ft) / 0.4) if t > ft else 0
    if kf > 0:
        glow = 0.7 + 0.3 * math.sin(t * 10)
        c.drawRoundRect(skia.Rect.MakeXYWH(bin_x - 20, -290, 270, 170), 30, 30, paint('#FF5A1F', 220 * kf * glow, blur=30))
        flame(c, bin_x + 115, -150, 0.9 * kf, t, seed=2)
        sm = clamp((t - ft) / max(1.0, d * 0.7))
        for j in range(9):
            sx = bin_x + 100 - j * 190 * sm
            c.drawCircle(sx, -220 + math.sin(t * 2 + j) * 20, 120 + 30 * sm, paint('#3A3A40', 190 * sm * kf, blur=30))
    c.restore()
    c.drawRRect(tube, paint('#B5BECB', 255, 'stroke', 10))
    c.restore()
    if kf > 0:
        tag(c, p.get('l1', 'OVERHEAD BIN'), W / 2 + bin_x + 115, 140, ft + 0.1, t, RED, WHITE, 44)
    if p.get('l2'):
        tag(c, p['l2'], W / 2, H - 70, W_(X, p.get('l2_at'), ft + 1.0), t, YEL, INK, 46)
    if p.get('title'): tag(c, p['title'], W / 2, 70, 0.05, t, YEL, INK, 46)


# ------------------------------------------------------------------ 12. SUBSCRIBE / LIKE call to action
def toon_subcta(c, t, d, p, X):
    grid_bg(c, t, glow=(W / 2, H * 0.55, '#E0461A'), glow_r=lerp(260, 680, e_out(prog(t, 0, 0.7))))
    la = W_(X, p.get('like_at'), 0.5)
    sa = W_(X, p.get('sub_at'), 1.4)
    # like button
    kl = pop(t, 0.05, 0.35)
    liked = t > la + 0.25
    c.save(); c.translate(W / 2 - 420, H / 2 + 40); c.scale(kl * (1.12 if la < t < la + 0.18 else 1.0), kl)
    rrect(c, -200, -95, 400, 190, 95, '#2B2B2E' if not liked else '#1F6FEB', shadow=(0, 12, 24, 170))
    thumb_icon(c, -80, 0, 1.0, WHITE)
    text_mid(c, 'LIKE', 60, 0, font('anton', 76), WHITE, 'c')
    c.restore()
    # subscribe button
    ks = pop(t, 0.2, 0.35)
    subbed = t > sa + 0.25
    c.save(); c.translate(W / 2 + 300, H / 2 + 40); c.scale(ks * (1.12 if sa < t < sa + 0.18 else 1.0), ks)
    rrect(c, -330, -95, 660, 190, 95, '#606060' if subbed else '#E62117', shadow=(0, 12, 24, 170))
    text_mid(c, 'SUBSCRIBED' if subbed else 'SUBSCRIBE', 0, 0, font('anton', 80), WHITE, 'c')
    c.restore()
    # bell
    kb = pop(t, sa + 0.4, 0.3)
    if kb > 0:
        ring = math.sin(t * 30) * 14 * clamp(1 - (t - sa - 0.6) / 0.8) if t > sa + 0.6 else 0
        c.save(); c.translate(W / 2 + 760, H / 2 + 40); c.rotate(ring); c.scale(kb, kb)
        bell_icon(c, 0, 0, 1.0, YEL)
        c.restore()
    # cursor: moves to like, then to subscribe
    if t > la - 0.45:
        if t < sa - 0.45:
            u = e_io(prog(t, la - 0.45, 0.4)); x = lerp(W / 2 - 100, W / 2 - 400, u); y = lerp(900, H / 2 + 70, u)
            press = la < t < la + 0.15
        else:
            u = e_io(prog(t, sa - 0.45, 0.4)); x = lerp(W / 2 - 400, W / 2 + 320, u); y = H / 2 + 70
            press = sa < t < sa + 0.15
        draw_cursor_(c, x, y, 0.85 if press else 1.0)
    f = font('anton', 74)
    kt = e_out(prog(t, 0.1, 0.35))
    text(c, p.get('title', 'BEFORE WE PLUG IN...'), W / 2, 250, f, WHITE, 'c', a=255 * kt, stroke='#000', sw=7, shadow=(0, 8, 14, 180))
    if p.get('sub'):
        kk = e_out(prog(t, W_(X, p.get('sub_at2'), 1.2), 0.35))
        text(c, p['sub'], W / 2, 860, font('anton', 54), YEL, 'c', a=255 * kk, stroke='#000', sw=6)


def thumb_icon(c, x, y, s, col):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeXYWH(-46, -10, 22, 56), 6, 6, paint(col))
    p = P(); p.moveTo(-18, -10); p.lineTo(4, -52); p.cubicTo(14, -68, 32, -58, 26, -40); p.lineTo(20, -18); p.lineTo(46, -18)
    p.cubicTo(60, -18, 64, -4, 56, 6); p.cubicTo(62, 16, 56, 28, 50, 30); p.cubicTo(54, 40, 46, 50, 38, 50); p.lineTo(-18, 46); p.close()
    c.drawPath(p, paint(col))
    c.restore()


def bell_icon(c, x, y, s, col):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = P(); p.moveTo(-70, 50); p.cubicTo(-50, 20, -60, -60, 0, -70); p.cubicTo(60, -60, 50, 20, 70, 50); p.close()
    c.drawPath(p, paint(col)); c.drawCircle(0, 64, 16, paint(col)); c.drawCircle(0, -78, 10, paint(col))
    c.restore()


def draw_cursor_(c, x, y, s=1.0):
    path = P()
    pts = [(0, 0), (0, 60), (15, 46), (26, 70), (36, 65), (25, 42), (45, 42)]
    path.moveTo(*pts[0])
    for q in pts[1:]: path.lineTo(*q)
    path.close()
    c.save(); c.translate(x, y); c.scale(s * 1.6, s * 1.6)
    c.drawPath(path, paint(WHITE)); c.drawPath(path, paint('#000000', 255, 'stroke', 3))
    c.restore()
