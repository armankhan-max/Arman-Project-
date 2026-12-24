"""flat cartoon explainers for the street-food video. signature: toon_x(c, t, d, p, X)"""
import skia, math, numpy as np
from core import *
from scenes import words_at, bg_fill, draw_captions, draw_x, draw_check, overlays

OUT = '#2B2323'
SKINS = ['#F3C9A2', '#D9A06B', '#A96B3F', '#F6D7B8']
def P(): return skia.Path()
def R(x, y, w, h): return skia.Rect.MakeXYWH(x, y, w, h)
def rr(c, x, y, w, h, r, col, a=255): c.drawRoundRect(R(x, y, w, h), r, r, paint(col, a))
def oval(c, x, y, w, h, col, a=255): c.drawOval(R(x - w / 2, y - h / 2, w, h), paint(col, a))
def poly(c, pts, col, a=255, stroke=None, sw=6):
    q = P(); q.moveTo(*pts[0])
    for z in pts[1:]: q.lineTo(*z)
    q.close(); c.drawPath(q, paint(col, a))
    if stroke: c.drawPath(q, paint(stroke, a, 'stroke', sw))
def shadow(c, x, y, w): c.drawOval(R(x - w / 2, y - 22, w, 44), paint('#000000', 120, blur=16))
def at(X, p, k, dflt): return words_at(X, p.get(k), dflt)

class tf:
    """with tf(c,x,y,s,rot):"""
    def __init__(s, c, x=0, y=0, sc=1.0, rot=0.0): s.a = (c, x, y, sc, rot)
    def __enter__(s):
        c, x, y, sc, rot = s.a; c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(sc, 1e-4), max(sc, 1e-4))
    def __exit__(s, *e): s.a[0].restore()

def title(c, t, s, y=110, size=74, col=YEL):
    if not s: return
    k = e_out(prog(t, 0.02, 0.3))
    text(c, s, W / 2, y - (1 - k) * 60, font('anton', size), col, 'c', a=255 * k, stroke='#000000', sw=9, shadow=(0, 6, 12, 180))

def steam(c, x, y, t, n=4, w=200, h=230, col=WHITE, a=120, sw=16):
    for i in range(n):
        ph = (t * 0.55 + i / n) % 1
        x0 = x - w / 2 + w * i / max(1, n - 1)
        q = P(); q.moveTo(x0, y - ph * 60)
        yy = y - ph * 60
        for j in range(1, 13):
            q.lineTo(x0 + math.sin(j * 0.75 + t * 3 + i) * 16, yy - h * j / 12)
        c.drawPath(q, paint(col, a * math.sin(ph * math.pi), 'stroke', sw, blur=5))

def drops(c, x, y, t, col, n=5, w=260, h=160, r=9):
    for i in range(n):
        ph = (t * 0.9 + i * 0.37) % 1
        oval(c, x - w / 2 + w * ((i * 0.618) % 1), y + ph * h, r, r * 1.7, col, 255 * (1 - ph))

# ---------------------------------------------------------------- people
def person(c, x, y, s=1.0, shirt='#4B79A8', skin=0, hair='#33241C', coat=False, mood='smile', arm=0.0, t=0.0, hat=None, look=0, sweat=False, blink=0, item=None):
    """waist-up flat person, (x,y) = head centre. arm 0..1 raises right arm to the mouth holding item(c)"""
    sk = SKINS[skin % 4] if isinstance(skin, int) else skin
    with tf(c, x, y, s):
        b = '#FFFFFF' if coat else shirt
        rr(c, -34, 60, 68, 70, 20, sk)
        rr(c, -130, 105, 260, 330, 70, b)
        if coat:
            poly(c, [(-34, 106), (34, 106), (0, 190)], '#8FB8D8')
            c.drawLine(0, 190, 0, 430, paint('#C9CED6', 255, 'stroke', 5))
            rr(c, 40, 230, 60, 56, 6, '#EEF1F5'); c.drawLine(52, 226, 52, 256, paint(RED, 255, 'stroke', 7))
            q = P(); q.moveTo(-60, 108); q.cubicTo(-70, 220, -10, 220, -14, 250); c.drawPath(q, paint('#3A3F48', 255, 'stroke', 8)); c.drawCircle(-14, 258, 14, paint('#8A929E'))
        # left arm
        c.drawPath(_arm(-112, 150, -150, 260, -110, 360), paint(b if not coat else '#F1F3F7', 255, 'stroke', 52)); c.drawCircle(-110, 366, 26, paint(sk))
        c.drawCircle(-78, 6, 18, paint(sk)); c.drawCircle(78, 6, 18, paint(sk))
        rr(c, -78, -88, 156, 176, 74, sk)
        if hat == 'chef':
            rr(c, -66, -130, 132, 56, 10, WHITE); 
            for dx in (-48, 0, 48): c.drawCircle(dx, -146, 40, paint(WHITE))
        elif hat == 'cap':
            q = P(); q.addArc(R(-84, -112, 168, 130), 180, 180); q.close(); c.drawPath(q, paint('#C0392B')); rr(c, -96, -54, 150, 18, 9, '#8E2A1F')
        elif hat == 'police':
            poly(c, [(-92, -70), (92, -70), (112, -126), (0, -150), (-112, -126)], '#1E2B4A'); rr(c, -90, -76, 180, 24, 10, '#101A30'); c.drawPath(star_path(0, -106, 20, 9), paint(YEL))
        else:
            q = P(); q.addArc(R(-84, -104, 168, 150), 180, 180); q.close(); c.drawPath(q, paint(hair))
        ex = look * 9
        for sx in (-30, 30):
            if mood == 'yum': 
                q = P(); q.addArc(R(sx - 15, -14, 30, 24), 200, 140); c.drawPath(q, paint(OUT, 255, 'stroke', 7))
            else:
                c.drawCircle(sx + ex, 0, 9, paint(OUT))
        for sx in (-1, 1):
            dy = {'worry': -6 * sx * 0 - 34, 'mad': -30}.get(mood, -30)
            tilt = {'worry': -8, 'mad': 9, 'shock': 0}.get(mood, 0)
            c.drawLine(sx * 46, dy - tilt * 0 + (6 if mood == 'worry' else (-6 if mood == 'mad' else 0)), sx * 16, dy + (-6 if mood == 'worry' else (6 if mood == 'mad' else 0)), paint(hair, 255, 'stroke', 8))
        if mood in ('smile', 'yum'):
            q = P(); q.addArc(R(-26, 18, 52, 38), 15, 150); c.drawPath(q, paint(OUT, 255, 'stroke', 7))
        elif mood == 'eat':
            oval(c, 0, 42, 34, 14 + 16 * abs(math.sin(t * 9)), '#7A2222')
        elif mood == 'shock': oval(c, 0, 46, 30, 40, '#7A2222')
        else:
            q = P(); q.addArc(R(-24, 38, 48, 30), 200, 140); c.drawPath(q, paint(OUT, 255, 'stroke', 7))
        if sweat: oval(c, 66, -40 + (t * 60) % 50, 14, 24, '#7CC8FF')
        # right arm
        hx, hy = lerp(120, 62, arm), lerp(360, 78, arm)
        c.drawPath(_arm(112, 150, lerp(160, 190, arm), lerp(260, 230, arm), hx, hy), paint(b if not coat else '#F1F3F7', 255, 'stroke', 52))
        if item:
            with tf(c, hx - 20 * arm, hy - 14, 1.0): item(c)
        c.drawCircle(hx, hy + 6, 26, paint(sk))

def _arm(x0, y0, x1, y1, x2, y2):
    q = P(); q.moveTo(x0, y0); q.quadTo(x1, y1, x2, y2); return q

# ---------------------------------------------------------------- food drawings (origin = centre)
def f_hotdog(c, s=1.0, rot=-8, must=1.0):
    with tf(c, 0, 0, s, rot):
        rr(c, -190, -20, 380, 92, 46, '#C98A45'); rr(c, -215, -52, 430, 74, 37, '#B4432B'); rr(c, -200, -44, 400, 16, 8, '#D8674A')
        rr(c, -190, 4, 380, 76, 38, '#E3A65C')
        q = P(); q.moveTo(-185, -28)
        n = int(60 * must)
        for i in range(1, n + 1): q.lineTo(-185 + 370 * i / 60, -26 + 14 * math.sin(i * 0.75))
        c.drawPath(q, paint('#FFCB2E', 255, 'stroke', 13))

def f_fries(c, s=1.0, n=13, rise=1.0):
    with tf(c, 0, 0, s):
        rng = np.random.default_rng(4)
        for i in range(n):
            x = -120 + 240 * i / (n - 1); h = 150 + rng.uniform(0, 90)
            with tf(c, x, 0, 1, (x / 120) * 13 + rng.uniform(-5, 5)):
                rr(c, -15, -h * rise, 30, h + 40, 5, ['#F6C544', '#EDB22F', '#FBD468'][i % 3]); rr(c, -15, -h * rise, 9, h + 30, 4, '#FFE394', 170)
        poly(c, [(-150, -20), (150, -20), (30, 330), (-30, 330)], '#FFFFFF')
        c.save(); q = P(); q.moveTo(-150, -20); q.lineTo(150, -20); q.lineTo(30, 330); q.lineTo(-30, 330); q.close(); c.clipPath(q, True)
        for i in range(-5, 8): c.drawLine(i * 52, -40, i * 52 - 60, 360, paint(RED, 255, 'stroke', 22))
        c.restore()

def f_sauce_tray(c, s=1.0, sauce=1.0):
    with tf(c, 0, 0, s):
        poly(c, [(-250, -40), (250, -40), (200, 110), (-200, 110)], '#F4EFE4'); poly(c, [(-200, 110), (200, 110), (195, 96), (-195, 96)], '#D9D2C2')
        for i in range(6):
            x = -180 + i * 72; oval(c, x, -48 - (i % 2) * 14, 92, 76, '#A8472C'); oval(c, x, -54 - (i % 2) * 14, 66, 50, '#C9674A')
        if sauce > 0:
            c.save(); c.clipRect(R(-260, -160, 520 * sauce, 200))
            q = P(); q.moveTo(-210, -60); 
            for i in range(1, 25): q.lineTo(-210 + 420 * i / 24, -76 + 14 * math.sin(i * 1.1))
            for i in range(24, -1, -1): q.lineTo(-210 + 420 * i / 24, -30 + 16 * math.sin(i * 1.7))
            q.close(); c.drawPath(q, paint('#C5281C'))
            rng = np.random.default_rng(2)
            for i in range(60): c.drawCircle(rng.uniform(-200, 200), rng.uniform(-82, -24), rng.uniform(2, 5), paint('#F2A81D'))
            c.restore()

def f_bun(c, s=1.0, gap=0.0, ball=True, chut=1.0):
    with tf(c, 0, 0, s):
        rr(c, -170, 44 + gap * 0.5, 340, 74, 30, '#E0A254')
        if chut > 0: rr(c, -150, 34 + gap * 0.4, 300 * chut, 18, 9, '#4F9B3B')
        if ball:
            c.drawCircle(0, -4, 88, paint('#D98E22')); 
            for a in range(0, 360, 40): c.drawCircle(62 * math.cos(math.radians(a)), -4 + 62 * math.sin(math.radians(a)), 9, paint('#F1B345'))
        q = P(); q.addArc(R(-176, -130 - gap, 352, 220), 180, 180); q.close(); c.drawPath(q, paint('#D8913F')); rr(c, -176, -36 - gap, 352, 26, 12, '#F0CE96')
        q = P(); q.addArc(R(-130, -112 - gap, 160, 110), 200, 70); c.drawPath(q, paint('#F2C283', 255, 'stroke', 14))

def bowl(c, s=1.0, col='#C0392B', inside=None, rim='#F4EFE4'):
    with tf(c, 0, 0, s):
        q = P(); q.moveTo(-260, 0); q.cubicTo(-250, 190, -120, 240, -90, 240); q.lineTo(90, 240); q.cubicTo(120, 240, 250, 190, 260, 0); q.close()
        c.drawPath(q, paint(col)); rr(c, -100, 226, 200, 30, 10, col)
        q2 = P(); q2.moveTo(-226, 60); q2.lineTo(226, 60); c.drawPath(q2, paint(rim, 200, 'stroke', 10))
        oval(c, 0, 0, 520, 130, rim); oval(c, 0, 4, 480, 106, inside or '#D9822B')

def f_noodles(c, s=1.0, t=0.0, col='#C0392B', soup='#C9531F', top=True):
    with tf(c, 0, 0, s):
        bowl(c, 1.0, col, soup)
        for i in range(9):
            q = P(); y = -12 + 34 * math.sin(i * 2.1) * 0.6
            q.moveTo(-190 + i * 14, y)
            for j in range(1, 20): q.lineTo(-190 + i * 14 + j * (15), y + 10 * math.sin(j * 0.9 + i + t * 1.5))
            c.drawPath(q, paint(['#F6D88A', '#EFC868'][i % 2], 255, 'stroke', 11))
        if top:
            for x, y in ((-110, -8), (90, 14), (150, -14), (-30, 26)): oval(c, x, y, 44, 14, '#4F9B3B')
            oval(c, 30, -18, 110, 44, WHITE); oval(c, 30, -18, 48, 26, '#F2A21D')
        c.drawLine(40, -20, 260, -250, paint('#7A4B2A', 255, 'stroke', 12)); c.drawLine(80, -10, 300, -230, paint('#7A4B2A', 255, 'stroke', 12))

def f_puri(c, s=1.0, crack=0.0, fill=0.0, water=0.0, t=0.0):
    with tf(c, 0, 0, s):
        c.drawCircle(0, 0, 170, paint('#D9973B')); 
        rng = np.random.default_rng(3)
        for i in range(26):
            a, r_ = rng.uniform(0, 6.28), rng.uniform(20, 150); c.drawCircle(r_ * math.cos(a), r_ * math.sin(a), rng.uniform(5, 13), paint('#C07F27', 180))
        q = P(); q.addArc(R(-130, -130, 180, 160), 190, 80); c.drawPath(q, paint('#F6CF8A', 230, 'stroke', 16))
        if crack > 0:
            pts = [(80 * crack * math.cos(a) * (1.15 if i % 2 else 0.85), -96 + 44 * crack * math.sin(a) * (1.2 if i % 2 else 0.8)) for i, a in enumerate(np.linspace(0, 6.28, 15)[:-1])]
            poly(c, pts, '#3B2410')
            c.save(); q = P(); q.moveTo(*pts[0]); [q.lineTo(*z) for z in pts[1:]]; q.close(); c.clipPath(q, True)
            if fill > 0:
                for i in range(8): c.drawCircle(-60 + i * 18, -78 + (1 - fill) * 60, 18, paint(['#F0D48A', '#E3BE63', '#7A4B2A'][i % 3]))
            if water > 0: c.drawRect(R(-100, -140 + (1 - water) * 100, 200, 120), paint('#5FAE3A', 200))
            c.restore()

def f_tofu(c, s=1.0, col='#C98A3D'):
    with tf(c, 0, 0, s):
        for x, y, r_ in ((-95, 10, -6), (75, 22, 5), (-10, -72, 2)):
            with tf(c, x, y, 1, r_):
                rr(c, -80, -48, 160, 110, 16, col); rr(c, -80, -48, 160, 34, 14, '#E5B164')
                for i in range(6): c.drawCircle(-60 + i * 24, 20 + (i % 2) * 18, 6, paint('#9A6424'))

def f_gimbap(c, s=1.0):
    with tf(c, 0, 0, s):
        c.drawCircle(0, 0, 120, paint('#18261C')); c.drawCircle(0, 0, 104, paint('#FBF8EE'))
        for i in range(30):
            a = i * 2.4; r_ = 60 + (i * 13) % 40; oval(c, r_ * math.cos(a), r_ * math.sin(a), 18, 9, '#E9E3D0')
        rr(c, -44, -44, 42, 42, 6, '#F08C2A'); rr(c, 4, -44, 42, 42, 6, '#F7D13B'); rr(c, -44, 6, 42, 42, 6, '#3E8E41'); rr(c, 4, 6, 42, 42, 6, '#F4C64A')

def leaf(c, s=1.0, rot=0, col='#3F9142', fold=0.0):
    with tf(c, 0, 0, s, rot):
        w = lerp(210, 90, fold)
        q = P(); q.moveTo(0, 230); q.cubicTo(-w * 1.5, 110, -w * 1.2, -200, -50, -170); q.quadTo(-10, -160, 0, -130); q.quadTo(10, -160, 50, -170); q.cubicTo(w * 1.2, -200, w * 1.5, 110, 0, 230); q.close()
        c.drawPath(q, paint(col)); c.drawPath(q, paint('#2E6E33', 255, 'stroke', 7)); c.drawLine(0, -130, 0, 220, paint('#8CC98B', 255, 'stroke', 7))
        for i in range(4):
            for sx in (-1, 1): c.drawLine(0, 150 - i * 70, sx * w * 0.8, 70 - i * 60, paint('#6FB572', 220, 'stroke', 5))

def poppy(c, s=1.0, t=0.0, i=0):
    with tf(c, 0, 0, s, 3 * math.sin(t * 1.4 + i)):
        c.drawLine(0, 0, 0, 260, paint('#4E7F3C', 255, 'stroke', 12))
        poly(c, [(0, 200), (-90, 130), (-40, 210)], '#5C9447'); poly(c, [(0, 230), (90, 160), (40, 240)], '#5C9447')
        oval(c, 0, -20, 104, 120, '#8FB36B'); 
        for k in range(-2, 3): 
            q = P(); q.addArc(R(-52 + abs(k) * 4 + k * 12, -78, 104 - abs(k) * 8, 116), 60 if k < 0 else 80, 40); c.drawPath(q, paint('#7A9E58', 200, 'stroke', 4))
        for a in range(-60, 61, 20): 
            with tf(c, 0, -78, 1, a): rr(c, -9, -30, 18, 34, 8, '#A9C487')
        rr(c, -54, -88, 108, 16, 8, '#C9DBA9')

def brain(c, s=1.0, col='#E9A3A3', glow=0.0, gcol='#FFC72C', t=0.0):
    with tf(c, 0, 0, s):
        for x, y, r_ in ((-120, 10, 100), (-60, -70, 100), (40, -86, 100), (120, -30, 96), (110, 50, 80), (-60, 60, 90), (30, 40, 110)): c.drawCircle(x, y, r_, paint(col))
        rr(c, 40, 90, 70, 120, 26, '#D98F8F')
        for (x, y, w, h, a, b) in ((-190, -60, 130, 100, 190, 140), (-90, -150, 140, 110, 200, 150), (30, -160, 140, 120, 200, 160), (60, -60, 140, 100, 170, 140), (-140, 20, 150, 90, 10, 140), (-20, -40, 150, 110, 20, 150)):
            q = P(); q.addArc(R(x, y, w, h), a, b); c.drawPath(q, paint('#C97C7C', 255, 'stroke', 10))
        if glow > 0:
            r_ = 54 + 8 * math.sin(t * 9); c.drawCircle(10, 10, r_ * 2.4 * glow, paint(gcol, 130 * min(1, glow), blur=34)); c.drawCircle(10, 10, r_ * min(1, glow), paint(gcol, 255 * min(1, glow)))

# ================================================================ 1. HOT DOG
def _stand(c, x, y, name, price, col, s=1.0, pk=1.0):
    with tf(c, x, y, s):
        shadow(c, 0, 330, 640)
        rr(c, -270, 60, 540, 270, 10, '#8B5A2B'); 
        for i in range(6): c.drawRect(R(-270 + i * 90, 60, 6, 270), paint('#6E4520'))
        rr(c, -290, 30, 580, 44, 8, '#A9713A'); c.drawRect(R(-250, -170, 18, 210), paint('#5E3B1B')); c.drawRect(R(232, -170, 18, 210), paint('#5E3B1B'))
        for i in range(8): 
            poly(c, [(-320 + i * 80, -170), (-240 + i * 80, -170), (-250 + i * 80 + 5, -90), (-330 + i * 80 + 25, -90)], col if i % 2 == 0 else WHITE)
        rr(c, -240, -260, 480, 92, 10, INK); text_mid(c, name, 0, -214, font('anton', 62), WHITE)
        if pk > 0:
            with tf(c, 0, 185, pk): c.drawCircle(0, 0, 104, paint(YEL)); text_mid(c, price, 0, 0, font('anton', 100), INK)

def toon_prices(c, t, d, p, X):
    lin_bg(c, '#7CC3E8', '#F2DDB0'); c.drawRect(R(0, 850, W, 240), paint('#E3C48A'))
    b = at(X, p, 'b_at', 0.4)
    k = e_out(prog(t, 0, 0.35)); _stand(c, 500 - (1 - k) * 300, 520, "FELTMAN'S", '10¢', '#C0392B', 1.05)
    if t > b:
        kb = pop(t, b, 0.35); _stand(c, 1400, 560, "NATHAN'S", '5¢', '#3E8E41', 0.8 * kb, pop(t, b + 0.15, 0.3))
    if p.get('half_at') is not None:
        h = words_at(X, p['half_at'], 1.2)
        if t > h: stamp(c, 'HALF PRICE', 1400, 260, t, h, 90)
    credit(c, None)

def toon_doctors(c, t, d, p, X):
    lin_bg(c, '#7CC3E8', '#F2DDB0'); c.drawRect(R(0, 880, W, 200), paint('#E3C48A'))
    _stand(c, W / 2, 400, "NATHAN'S", '5¢', '#3E8E41', 0.95)
    ca = at(X, p, 'coat_at', 0.2); ea = at(X, p, 'eat_at', 1.0)
    for i, x in enumerate((330, 690, 1230, 1590)):
        k = e_back(prog(t, ca + i * 0.12, 0.35), 1.4)
        if k <= 0: continue
        arm = e_io(prog(t, ea + i * 0.1, 0.4)) * (0.9 + 0.1 * math.sin(t * 6 + i))
        person(c, x, 640 + (1 - k) * 500 + 6 * math.sin(t * 3 + i), 0.95, coat=True, skin=i, mood='eat' if arm > 0.6 else 'smile', arm=arm, t=t + i, hair=['#33241C', '#6B4226', '#1E1A18', '#8A8A8A'][i], item=lambda c: f_hotdog(c, 0.42))
    title(c, t, p.get('title'))
    if p.get('stamp'): stamp(c, p['stamp'], W / 2, 520, t, at(X, p, 'stamp_at', 1.0), 120)

def toon_whatsinside(c, t, d, p, X):
    bg_fill(c, t, d, 'maroon', X)
    with tf(c, W / 2, H / 2 + 60, 1.7 * pop(t, 0, 0.35)): f_hotdog(c, 1.0, -6 + math.sin(t * 2))
    f = font('anton', 170)
    for i, (x, y) in enumerate(((330, 330), (1590, 300), (300, 860), (1620, 850), (960, 260))):
        k = pop(t, 0.1 + 0.22 * i, 0.3)
        with tf(c, x, y + 12 * math.sin(t * 2 + i), k, (-14, 12, 9, -10, 0)[i]): text_mid(c, '?', 0, 0, f, YEL if i % 2 else RED)
    title(c, t, p.get('title'), 950, 80)

# ================================================================ 2. FRIES
def toon_fishfry(c, t, d, p, X):
    lin_bg(c, '#BFD9EA', '#EAF4FA')
    poly(c, [(0, 420), (400, 250), (800, 420), (1200, 230), (1700, 420), (1920, 330), (1920, 560), (0, 560)], '#A9BECC')
    fz = at(X, p, 'freeze_at', 0.3)
    c.drawRect(R(0, 540, W, 540), paint('#3E7FA8')); k = e_out(prog(t, fz, 0.6))
    if k > 0:
        c.drawRect(R(0, 540, W * k, 540), paint('#CFE9F6', 235))
        rng = np.random.default_rng(8)
        for i in range(9):
            x, y = rng.uniform(80, 1800), rng.uniform(600, 1000)
            if x < W * k: 
                q = P(); q.moveTo(x, y); q.lineTo(x + 70, y + 24); q.lineTo(x + 120, y - 6); q.lineTo(x + 190, y + 30); c.drawPath(q, paint(WHITE, 230, 'stroke', 5))
    m = at(X, p, 'cut_at', 99)
    n = 5
    for i in range(n):
        x = 340 + i * 310; y = 780 + 12 * math.sin(t * 2.4 + i)
        km = e_io(prog(t, m + i * 0.12, 0.35))
        if km < 0.5:
            with tf(c, x, y, 1.0 * (1 - km), 0):
                oval(c, 0, 0, 170, 76, '#6C8EA4'); poly(c, [(70, 0), (130, -44), (130, 44)], '#557386'); c.drawCircle(-52, -8, 8, paint(INK))
        else:
            with tf(c, x, y, 1.5 * (km - 0.5) * 2 * 0.8, -10 + i * 5): rr(c, -90, -20, 180, 40, 8, '#F6C544'); poly(c, [(80, 0), (126, -36), (126, 36)], '#EDB22F'); c.drawCircle(-62, -4, 7, paint(INK))
    if t < m and p.get('x_at') is not None: draw_x(c, W / 2, 780, 150, t, words_at(X, p['x_at'], 1.0))
    title(c, t, p.get('title'), 130, 84)

def toon_frytwice(c, t, d, p, X):
    bg_fill(c, t, d, 'dark', X)
    a2 = at(X, p, 'two_at', d * 0.5)
    for i, (x, lab, sub, tt, col) in enumerate(((520, 'FRY #1', 'COOKS THE INSIDE', 0.0, '#F3E2A6'), (1400, 'FRY #2', 'MAKES IT SHATTER', a2, '#E9A82B'))):
        k = pop(t, tt, 0.35)
        if k <= 0: continue
        with tf(c, x, 600, k):
            shadow(c, 0, 250, 560); 
            rng = np.random.default_rng(i)
            for j in range(7):
                with tf(c, -150 + j * 50, -30 - 14 * abs(math.sin(t * 4 + j)), 1, -12 + j * 4): rr(c, -16, -130, 32, 190, 5, col); rr(c, -16, -130, 9, 180, 4, WHITE, 90)
            rr(c, -260, 0, 520, 240, 30, '#7D8590'); rr(c, -280, -20, 560, 44, 16, '#A8B0BA'); rr(c, 250, 30, 150, 34, 14, '#3A3F48')
            for j in range(9):
                ph = (t * 1.4 + j * 0.3) % 1; c.drawCircle(-210 + j * 52, 0 - ph * 40, 9 * (1 - ph) + 4, paint('#F7D774', 230 * (1 - ph)))
            text_mid(c, lab, 0, 130, font('anton', 96), WHITE)
        pill(c, sub, x, 910, 40, YEL, INK, sc=pop(t, tt + 0.25))
        steam(c, x, 420, t, 4, 260, 170)

def toon_brainbars(c, t, d, p, X):
    bg_fill(c, t, d, 'navy', X)
    b = at(X, p, 'both_at', d * 0.55); g = e_out(prog(t, b, 0.6))
    with tf(c, 560, 560, 1.55 * pop(t, 0, 0.4)): brain(c, 1.0, glow=0.35 * e_out(prog(t, 0.2, 0.5)) + 0.95 * g, t=t)
    pill(c, 'REWARD CENTER', 560, 950, 36, YEL, INK, sc=pop(t, 0.4))
    for i, (lab, v, col, t0) in enumerate((('FAT', 0.42, '#8FB8D8', 0.2), ('CARBS', 0.45, '#8FB8D8', 0.45), ('FAT + CARBS', 1.0, RED, b))):
        x = 1130 + i * 250; k = e_back(prog(t, t0, 0.55), 1.3)
        h = 580 * v * k; rr(c, x - 85, 860 - h, 170, max(h, 4), 12, col)
        text(c, lab, x, 930, font('anton', 42), WHITE, 'c')
    if g > 0.2: c.drawPath(star_path(1630, 215, 60 + 6 * math.sin(t * 8), 26), paint(YEL))
    credit(c, 'Based on: DiFeliceantonio et al., Cell Metabolism (2018). Bars are illustrative')

def toon_snackbid(c, t, d, p, X):
    bg_fill(c, t, d, 'dark', X)
    A = [('MOSTLY FAT', '#F2D16B', 'fat_at', 0.1), ('MOSTLY CARBS', '#E0A254', 'carb_at', 0.6), ('BOTH', RED, 'both_at', 1.2)]
    for i, (lab, col, key, df) in enumerate(A):
        t0 = min(at(X, p, key, df), 0.2) if i == 0 else at(X, p, key, df); k = pop(t, t0, 0.35)
        if k <= 0: continue
        x = 400 + i * 560
        with tf(c, x, 520, k):
            rr(c, -210, -240, 420, 460, 26, '#FAF1E1')
            if i == 0: 
                poly(c, [(-130, 60), (110, 60), (150, -60)], '#F7C948'); poly(c, [(-130, 60), (110, 60), (110, 120), (-130, 120)], '#EDB52F'); [c.drawCircle(xx, yy, r_, paint('#C98F17')) for xx, yy, r_ in ((-60, 92, 14), (30, 96, 18), (60, 20, 12))]
            elif i == 1: 
                rr(c, -130, -70, 260, 190, 50, '#C98A45'); rr(c, -112, -50, 224, 152, 40, '#F4DDAF')
            else: 
                with tf(c, 0, -20, 0.62): f_fries(c)
        pill(c, lab, x, 800, 44, col, INK if i < 2 else WHITE, sc=k)
    title(c, t, p.get('title'), 130)

def toon_cone(c, t, d, p, X):
    bg_fill(c, t, d, 'gridglow', X)
    k = e_back(prog(t, 0, 0.45), 1.4)
    with tf(c, W / 2, 500 + 8 * math.sin(t * 2), 1.45 * k, 3 * math.sin(t * 1.2)): f_fries(c, rise=e_back(prog(t, 0.1, 0.6), 1.5))
    overlays(c, t, d, p, X)
    if p.get('cap'): draw_captions(c, t, X.words)

# ================================================================ 3. VADA PAV
def toon_vadabuild(c, t, d, p, X):
    bg_fill(c, t, d, 'gridglow', X)
    a = [min(at(X, p, 'ball_at', 0.1), 0.15), at(X, p, 'batter_at', 1.0), at(X, p, 'bun_at', 2.2), at(X, p, 'chut_at', 3.0)]
    kb = e_out(prog(t, a[2], 0.4)); y = H / 2 + 30
    if t > a[2]:
        with tf(c, W / 2, y, 2.0): f_bun(c, 1, gap=lerp(260, 0, kb), ball=True, chut=e_out(prog(t, a[3], 0.35)))
    else:
        with tf(c, W / 2, y, 2.0 * pop(t, a[0], 0.35)):
            c.drawCircle(0, 0, 88, paint('#EACB6A'))
            for i in range(14): c.drawCircle(60 * math.cos(i * 1.9) * ((i % 3 + 1) / 3), 60 * math.sin(i * 1.9) * ((i % 3 + 1) / 3), 7, paint('#4F9B3B' if i % 2 else '#C0392B'))
            kk = prog(t, a[1], 0.4)
            if kk > 0:
                c.save(); c.clipRect(R(-100, 100 - 200 * kk, 200, 200 * kk)); c.drawCircle(0, 0, 92, paint('#D98E22')); [c.drawCircle(64 * math.cos(z), 64 * math.sin(z), 9, paint('#F1B345')) for z in np.arange(0, 6.2, 0.7)]; c.restore()
    labs = p.get('labs', ('SPICY POTATO', 'BATTER + HOT OIL', 'SOFT BUN', 'GARLIC CHUTNEY'))
    pos = ((420, 330), (1510, 330), (400, 800), (1510, 800))
    for l, t0, (x, yy) in zip(labs, a, pos): pill(c, l, x, yy, 46, YEL, INK, sc=pop(t, t0 + 0.1), rot=(-4 if x < W / 2 else 4))

def toon_stack(c, t, d, p, X):
    """CARBS + CARBS + OIL"""
    bg_fill(c, t, d, 'dark', X)
    rows = p['rows']; x = W / 2
    for i, (s, col, key) in enumerate(rows):
        t0 = words_at(X, key, 0.2 + i * 0.4); t0 = min(t0, 0.2) if i == 0 else t0; k = prog(t, t0, 0.25)
        if k <= 0: continue
        yy = 250 + i * 190
        with tf(c, x, yy, lerp(1.7, 1, e_out(k)), (-2, 1.5, -1)[i % 3]):
            rr(c, -520, -80, 1040, 160, 20, col); text_mid(c, s, 0, 0, font('anton', 110), WHITE if col != YEL else INK)
    if p.get('stamp'): stamp(c, p['stamp'], W / 2 + 300, 830, t, at(X, p, 'stamp_at', 2), 120)

def toon_train(c, t, d, p, X):
    c.clear(C('#C8D3DB'))
    rr(c, -20, 120, W + 40, 560, 0, '#E3E8EC')
    for i in range(3):
        x = 80 + i * 640; rr(c, x, 180, 520, 330, 30, '#7CC3E8'); c.save(); c.clipRRect(skia.RRect.MakeRectXY(R(x, 180, 520, 330), 30, 30))
        off = (t * 1400) % 900
        for j in range(-1, 4): 
            xx = 80 + j * 450 - off + 900; rr(c, xx, 260 + (j % 2) * 40, 230, 300, 6, ['#B8876A', '#8C6E8A', '#D9B26A'][j % 3]); [c.drawRect(R(xx + 24 + q * 64, 300 + (j % 2) * 40, 30, 40), paint('#F6E6B0')) for q in range(3)]
        c.restore(); c.drawRoundRect(R(x, 180, 520, 330), 30, 30, paint('#8A96A0', 255, 'stroke', 12))
    c.drawLine(0, 90, W, 90, paint('#6B7680', 255, 'stroke', 16))
    b = 5 * math.sin(t * 16)
    for i, x in enumerate((330, 960, 1560)):
        c.drawLine(x - 130, 90, x - 130, 250, paint('#6B7680', 255, 'stroke', 8))
        arm = 0.55 + 0.45 * math.sin(t * 2.6 + i * 1.7); arm = clamp(arm * 1.3)
        person(c, x, 520 + b * (1 if i % 2 else -1), 1.25, shirt=['#4B79A8', '#C77B30', '#5B8E5A'][i], skin=i % 2 + 1, mood='eat' if arm > .7 else 'smile', arm=arm, t=t + i, item=lambda c: f_bun(c, 0.4))
    overlays(c, t, d, p, X)
    if p.get('cap', True): draw_captions(c, t, X.words)

# ================================================================ 4. CURRYWURST
def toon_saucemix(c, t, d, p, X):
    bg_fill(c, t, d, 'dark', X)
    a, b, m = min(at(X, p, 'k_at', 0.1), 0.2), at(X, p, 'c_at', 0.8), at(X, p, 'm_at', d * 0.7)
    km = e_io(prog(t, m, 0.45))
    if km < 1:
        with tf(c, lerp(480, W / 2, km), 560, 1.25 * pop(t, a) * (1 - km * .8), 6 * math.sin(t * 2)):
            rr(c, -80, -120, 160, 330, 34, '#C5281C'); poly(c, [(-46, -120), (46, -120), (14, -230), (-14, -230)], WHITE); rr(c, -62, -20, 124, 130, 10, WHITE); text_mid(c, 'KETCHUP', 0, 45, font('anton', 34), '#C5281C')
        with tf(c, lerp(1440, W / 2, km), 560, 1.25 * pop(t, b) * (1 - km * .8), -6 * math.sin(t * 2)):
            rr(c, -100, -140, 200, 340, 18, '#E0A21D'); rr(c, -108, -170, 216, 50, 12, '#7A4B2A'); rr(c, -82, -40, 164, 150, 8, '#FFF3D0'); text_mid(c, 'CURRY', 0, 12, font('anton', 50), INK); text_mid(c, 'POWDER', 0, 66, font('anton', 40), INK)
            for i in range(8): c.drawCircle(-80 + i * 23, -200 - 20 * abs(math.sin(t * 3 + i)), 6, paint('#F2B52E'))
        if t > b: text_mid(c, '+', W / 2, 560, font('anton', 260), WHITE, a=255 * (1 - km))
    if km > 0:
        with tf(c, W / 2, 600, 2.0 * e_back(km, 1.4)): f_sauce_tray(c, 1, e_out(prog(t, m + 0.2, 0.6)))
        steam(c, W / 2, 420, t, 4, 420, 200)
    title(c, t, p.get('title'), 130)
    if p.get('note'): marker(c, p['note'], W / 2, 930, 60, YEL, -3, prog_=e_out(prog(t, at(X, p, 'note_at', 1), .4)))

def toon_recipe(c, t, d, p, X):
    """recipe card that burns away"""
    bg_fill(c, t, d, 'maroon', X)
    b = at(X, p, 'burn_at', d * 0.5); k = e_io(prog(t, b, 1.1))
    c.save(); c.clipRect(R(0, 0, W, 960 - 860 * k))
    with tf(c, W / 2, H / 2, pop(t, 0, .35), -3):
        rr(c, -420, -330, 840, 660, 10, '#F8EED6'); text_mid(c, 'CHILLUP', 0, -240, font('anton', 110), '#C5281C')
        for i, l in enumerate(('ketchup', 'curry powder', '???', '???')): text(c, l, -330, -90 + i * 100, font('typew', 58), INK, 'l'); c.drawLine(-340, -70 + i * 100, 340, -70 + i * 100, paint('#CDBF9C', 255, 'stroke', 3))
        stamp(c, 'TOP SECRET', 190, 180, t, 0.25, 74)
    c.restore()
    if 0 < k < 1:
        y = 960 - 860 * k
        for i in range(26):
            x = 520 + i * 35; hh = 90 + 60 * abs(math.sin(t * 9 + i * 1.7))
            q = P(); q.moveTo(x - 34, y + 24); q.quadTo(x - 26, y - hh * .5, x, y - hh); q.quadTo(x + 26, y - hh * .5, x + 34, y + 24); q.close(); c.drawPath(q, paint(['#FF7A1A', '#FFC72C', '#E5322B'][i % 3], 225))
    if k >= 0.9 or p.get('gone'):
        kk = pop(t, b + 1.0, .3); 
        with tf(c, W / 2, H / 2, kk): text_mid(c, 'GONE.', 0, 0, font('anton', 260), YEL, stroke='#000000', sw=16)

def toon_sausagecars(c, t, d, p, X):
    c.clear(C(CREAM))
    pill(c, p.get('title', 'VOLKSWAGEN · 2024'), W / 2, 90, 44, INK, WHITE, sc=pop(t, 0.02))
    s_at, c_at = min(at(X, p, 's_at', 0.1), .2), at(X, p, 'c_at', 1.0)
    def row(y, n, t0, fn, val, col, tot):
        for i in range(n):
            k = pop(t, t0 + i * 0.05, 0.2)
            if k > 0:
                with tf(c, 200 + i * 122, y, k): fn(c, i)
        kk = prog(t, t0, 0.5)
        if kk > 0: text(c, f'{val * e_out(kk):.1f} MILLION', 140, y - 95, font('anton', 96), col, 'l'); text(c, tot, 700, y - 95, font('anton', 60), INK, 'l')
    row(430, 13, s_at, lambda c, i: (rr(c, -56, -24, 112, 48, 24, '#B4432B'), rr(c, -46, -16, 80, 10, 5, '#E08A6A')), 8.5, RED, 'CURRYWURSTS')
    def car(c, i):
        rr(c, -56, -10, 112, 38, 12, '#2F6FB0'); poly(c, [(-34, -8), (-20, -36), (22, -36), (38, -8)], '#2F6FB0'); poly(c, [(-24, -10), (-14, -30), (18, -30), (28, -10)], '#CBE4F5'); [c.drawCircle(x, 30, 13, paint(INK)) for x in (-32, 32)]
    row(830, 8, c_at, car, 5.2, '#2F6FB0', 'CARS (VW BRAND)')
    credit(c, 'Source: Volkswagen AG, 2024 figures')

# ================================================================ 5. PAD THAI
def toon_ricebowl(c, t, d, p, X):
    bg_fill(c, t, d, 'dark', X)
    m = at(X, p, 'm_at', d * .5); k = e_io(prog(t, m, .5))
    x = lerp(W / 2, 470, k)
    with tf(c, x, 520, 1.2 * pop(t, 0, .35)):
        bowl(c, 1, '#2F6FB0', '#FFFFFF')
        for i in range(60): 
            a = i * 2.4; r_ = (i / 60) ** .5; oval(c, 220 * r_ * math.cos(a), 4 + 46 * r_ * math.sin(a) - 40 * (1 - r_), 26, 12, ['#FFFFFF', '#EDE9DC'][i % 2])
    pill(c, '1 BOWL OF RICE', x, 900, 42, WHITE, INK, sc=pop(t, .2))
    if k > 0.3:
        arrow(c, 780, 560, 960, 560, e_out(prog(t, m + .1, .3)), YEL, 16, 0.15, 44)
        for i in range(2):
            kk = pop(t, m + .3 + i * .22, .3)
            with tf(c, 1180 + i * 440, 480 + i * 60, .78 * kk): f_noodles(c, 1, t, '#C0392B', '#E3B25A')
        pill(c, '2 BOWLS OF NOODLES', 1400, 900, 42, YEL, INK, sc=pop(t, m + .6))

def toon_poster(c, t, d, p, X):
    """retro government poster"""
    bg_fill(c, t, d, 'dark', X)
    k = e_back(prog(t, 0, .4), 1.4)
    with tf(c, W / 2, H / 2 + (1 - k) * 600, 1.0 + .03 * t, -2):
        rr(c, -640, -450, 1280, 900, 8, '#F1DFB3'); rr(c, -610, -420, 1220, 840, 4, '#C5281C')
        c.save(); c.clipRect(R(-610, -420, 1220, 840))
        for i in range(24):
            a0 = i * 15 + t * 4
            if i % 2 == 0: poly(c, [(0, 60)] + [(1200 * math.cos(math.radians(a)), 60 + 1200 * math.sin(math.radians(a))) for a in (a0, a0 + 15)], '#E0532F')
        with tf(c, 0, 40, .95): f_noodles(c, 1, t, '#1E3A6B', '#E3B25A')
        c.restore()
        rr(c, -610, -420, 1220, 150, 0, '#F1DFB3'); text_mid(c, p.get('top', 'ORDER OF THE STATE'), 0, -345, font('anton', 84), INK)
        rr(c, -610, 290, 1220, 130, 0, '#1E3A6B')
        ks = prog(t, at(X, p, 's_at', .8), .3)
        if ks > 0: 
            with tf(c, 0, 355, lerp(1.5, 1, e_out(ks))): text_mid(c, p.get('slogan', '"NOODLE IS YOUR LUNCH"'), 0, 0, font('anton', 100), YEL)

def toon_tastes(c, t, d, p, X):
    bg_fill(c, t, d, 'gridglow', X)
    with tf(c, W / 2, H / 2 + 60, 1.25 * pop(t, 0, .35)): f_noodles(c, 1, t, '#1E3A6B', '#E3903A')
    for i, (s, col, x, y) in enumerate((('SWEET', '#F06EA9', 360, 300), ('SOUR', '#B9D531', 1560, 300), ('SALTY', '#8FD3F4', 330, 800), ('SAVORY', '#E8833A', 1590, 800))):
        k = pop(t, words_at(X, s.lower(), .2 + .3 * i) - (.15 if i == 0 else 0), .28)
        with tf(c, x, y, k, (-6, 5, 5, -5)[i]):
            c.drawCircle(0, 0, 150 + 6 * math.sin(t * 5 + i), paint(col)); c.drawCircle(0, 0, 150, paint(WHITE, 255, 'stroke', 8)); text_mid(c, s, 0, 0, font('anton', 82), INK)

# ================================================================ 6. DONER
def spit(c, s=1.0, t=0.0, shave=0.0, carve=False):
    with tf(c, 0, 0, s):
        rr(c, -14, -420, 28, 840, 10, '#9AA3AD'); rr(c, -200, 380, 400, 44, 14, '#6B7680')
        for i in range(13):
            y = -320 + i * 52; w = 330 - i * 15 + 16 * math.sin(i * 2.3 + t * 2.2)
            rr(c, -w / 2, y, w, 58, 22, ['#9C4A24', '#B65C2C', '#8A3F1E'][i % 3])
            hx = -w / 2 + (w * .8) * ((t * .35 + i * .13) % 1); rr(c, hx, y + 12, 46, 14, 7, '#E39A55', 200)
        for i in range(6):
            ph = (t * .8 + i / 6) % 1; oval(c, -100 + i * 40, 350 + ph * 40 - 40, 10, 20, '#F0B14A', 230 * (1 - ph))

def toon_doner(c, t, d, p, X):
    bg_fill(c, t, d, 'maroon', X)
    for i in range(4): c.drawRect(R(1240, 230 + i * 160, 90, 110), paint('#FF6A1A', 170 + 60 * math.sin(t * 6 + i))); c.drawRect(R(1240, 230 + i * 160, 90, 110), paint('#FF6A1A', 120, blur=40))
    with tf(c, W / 2, 540, 1.05 * pop(t, 0, .35)): spit(c, 1, t)
    sh_ = at(X, p, 'shave_at', d * .6)
    if t > sh_:
        ph = (t - sh_) * 1.6 % 1; y = lerp(230, 760, ph)
        with tf(c, 720, y, 1, 10): rr(c, -330, -16, 330, 30, 8, '#DDE3E8'); rr(c, -480, -24, 160, 46, 16, '#3A2A20')
        for i in range(6):
            q = (t * 1.3 + i / 6) % 1; 
            with tf(c, 700 - 60 * q, 500 + 420 * q, 1, i * 50 + t * 200): rr(c, -36, -9, 72, 18, 8, '#B65C2C')
    steam(c, W / 2 + 40, 160, t, 3, 200, 130)
    overlays(c, t, d, p, X)

def toon_fifteen(c, t, d, p, X):
    c.clear(C(CREAM)); pill(c, p.get('title', 'PER PERSON, PER YEAR'), W / 2, 92, 44, INK, WHITE, sc=pop(t, .02))
    for i in range(15):
        k = pop(t, .08 + i * .06, .22); x = 420 + (i % 5) * 270; y = 280 + (i // 5) * 215
        if k <= 0: continue
        with tf(c, x, y, k, -8 + (i % 3) * 8): wrap_doner(c, .62)
    n = min(15, int(max(0, (t - .08) / .06)) + 1); 
    with tf(c, W / 2, 940, 1): text_mid(c, f'~{n} EACH', 0, 0, font('anton', 130), RED)
    if p.get('note'): marker(c, p['note'], 1560, 930, 62, INK, -6, prog_=e_out(prog(t, at(X, p, 'note_at', 1), .4)), shadow=False)

def wrap_doner(c, s=1.0):
    with tf(c, 0, 0, s):
        for i in range(7): oval(c, -90 + i * 30, -52 - (i % 2) * 18, 66, 50, ['#B65C2C', '#5FAE3A', '#F4EFE4', '#C0392B'][i % 4])
        q = P(); q.moveTo(-140, -50); q.quadTo(0, -8, 140, -50); q.cubicTo(150, 90, 60, 140, 0, 140); q.cubicTo(-60, 140, -150, 90, -140, -50); q.close(); c.drawPath(q, paint('#E3B26A')); c.drawPath(q, paint('#C58F45', 255, 'stroke', 6))
        for i in range(5): c.drawCircle(-70 + i * 36, 40 + (i % 2) * 34, 7, paint('#C58F45'))

def toon_pricetag(c, t, d, p, X):
    """doner with a price tag; mode rise / cap"""
    bg_fill(c, t, d, 'maroon' if p.get('mode') == 'rise' else 'navy', X)
    with tf(c, 560, 560 + 6 * math.sin(t * 2), 2.3 * pop(t, 0, .35), -6): wrap_doner(c)
    if p.get('mode') == 'rise':
        k = e_io(prog(t, .1, max(.6, at(X, p, 'r_at', d * .6)))); v = lerp(3.0, 7.2, k); col = RED if v > 6.5 else YEL
    else:
        a = at(X, p, 'r_at', d * .4); k = e_io(prog(t, a - .3, .45)); v = lerp(7.2, 4.9, k); col = GREEN if k > .9 else RED
    with tf(c, 1300, 540, 1, 4 + 2 * math.sin(t * 3)):
        poly(c, [(-420, 0), (-300, -190), (420, -190), (420, 190), (-300, 190)], '#FAF1E1'); c.drawCircle(-320, 0, 26, paint(INK)); text_mid(c, f'€{v:.2f}', 70, 0, font('anton', 230), col)
    if p.get('mode') == 'rise': arrow(c, 1000, 930, 1620, 800, e_out(prog(t, .3, .6)), RED, 18, .1, 56)
    if p.get('stamp'): stamp(c, p['stamp'], 1300, 860, t, at(X, p, 'stamp_at', 1), 100, p.get('stamp_color', RED), -6)
    title(c, t, p.get('title'), 150)

def toon_shout(c, t, d, p, X):
    bg_fill(c, t, d, 'navy', X)
    for i, x in enumerate((260, 700, 1220, 1660)): person(c, x, 760 + 14 * abs(math.sin(t * 7 + i)), 1.0, shirt=['#C0392B', '#E0A21D', '#4B79A8', '#5B8E5A'][i], skin=i, mood='shock', hair=['#33241C', '#B5762F', '#1E1A18', '#6B4226'][i], t=t)
    k = pop(t, .05, .35)
    with tf(c, W / 2, 300, k, -1.5):
        rr(c, -780, -190, 1560, 340, 50, WHITE); poly(c, [(-120, 140), (40, 140), (-90, 250)], WHITE)
        a = at(X, p, 'q_at', .1); s1, s2 = p.get('q', ('WHEN IS THE DÖNER', '3 EUROS AGAIN?!'))
        text_mid(c, s1, 0, -95, font('anton', 104), INK); k2 = prog(t, at(X, p, 'q2_at', .8), .25)
        if k2 > 0: 
            with tf(c, 0, 50, lerp(1.5, 1, e_out(k2))): text_mid(c, s2, 0, 0, font('anton', 136), RED)

# ================================================================ 7. PANI PURI
def toon_puri(c, t, d, p, X):
    bg_fill(c, t, d, 'gridglow', X)
    a = [at(X, p, 'crack_at', .5), at(X, p, 'fill_at', 1.2), at(X, p, 'water_at', 2.0)]
    kw = e_out(prog(t, a[2], .5))
    with tf(c, W / 2, H / 2 + 60, 1.85 * pop(t, 0, .35), 1.5 * math.sin(t * 2)): f_puri(c, 1, e_out(prog(t, a[0], .2)), e_out(prog(t, a[1], .35)), kw, t)
    if kw > 0 and t < a[2] + 1.6:
        q = P(); q.moveTo(1420, 130); q.quadTo(1100, 150, W / 2 + 10, H / 2 - 110); c.drawPath(q, paint('#6CBF45', 235, 'stroke', 34)); drops(c, W / 2, H / 2 - 160, t, '#6CBF45', 7, 420, 200, 16)
    pos = ((400, 330), (400, 780), (1540, 560))
    for s, t0, (x, y) in zip(p.get('labs', ('CRACKED OPEN', 'STUFFED WITH POTATO', 'FLOODED')), a, pos): pill(c, s, x, y, 46, YEL, INK, sc=pop(t, t0 + .05), rot=(-4 if x < W / 2 else 4))

def toon_onebite(c, t, d, p, X):
    bg_fill(c, t, d, 'maroon', X)
    b = at(X, p, 'bite_at', d * .65); k = e_io(prog(t, b - .15, .35)); op = 1 - e_io(prog(t, b + .25, .2))
    with tf(c, 1180, 560, 1.0):
        c.drawCircle(0, 0, 380, paint('#D9A06B')); 
        for sx in (-130, 130):
            c.drawCircle(sx, -150, 26, paint(OUT)); c.drawLine(sx - 50, -230, sx + 50, -240, paint('#33241C', 255, 'stroke', 18))
        q = P(); q.addArc(R(-390, -400, 780, 560), 185, 170); q.close(); c.drawPath(q, paint('#33241C'))
        c.drawCircle(-130, -120, 26, paint(OUT)); c.drawCircle(130, -120, 26, paint(OUT))
        if op > .05: oval(c, 0, 120, 330, 300 * op, '#5E1717'); oval(c, 0, 120 + 80 * op, 200, 90 * op, '#E06A6A')
        else: 
            q = P(); q.addArc(R(-90, 60, 180, 110), 20, 140); c.drawPath(q, paint(OUT, 255, 'stroke', 16)); 
            for sx in (-1, 1): c.drawCircle(sx * 230, 90 + 6 * math.sin(t * 20), 84, paint('#E3AF7C'))
    if k < 1:
        with tf(c, lerp(430, 1180, k), lerp(600, 680, k), lerp(1.2, .8, k), t * 20): f_puri(c, 1, 1, 1, 1, t)
    title(c, t, p.get('title'), 120, 90)
    if t > b + .25: 
        with tf(c, 420, 560, pop(t, b + .25, .3), -8): text_mid(c, 'CRUNCH!', 0, 0, font('anton', 170), YEL, stroke='#000000', sw=14)

def toon_seq(c, t, d, p, X):
    """4 sensations on a 3-second bar"""
    bg_fill(c, t, d, 'dark', X)
    it = p['items']; n = len(it)
    for i, (s, col, key) in enumerate(it):
        t0 = words_at(X, key, .2 + i * .5); t0 = min(t0, .2) if i == 0 else t0; k = pop(t, t0, .25); x = W / 2 + (i - (n - 1) / 2) * 430
        if k <= 0: continue
        with tf(c, x, 460, k): c.drawCircle(0, 0, 185 + 6 * math.sin(t * 7 + i), paint(col)); text_mid(c, s, 0, 0, font('anton', 88), INK if col not in (RED,) else WHITE)
    kb = prog(t, .1, d * .85); rr(c, 200, 780, W - 400, 60, 30, '#3A3436'); rr(c, 200, 780, max(60, (W - 400) * kb), 60, 30, RED); text(c, p.get('foot', '3 SECONDS'), W / 2, 950, font('anton', 90), YEL, 'c')

def toon_loop(c, t, d, p, X):
    """endless conveyor of puris to a mouth: no plate, no portion, no stop"""
    bg_fill(c, t, d, 'dark', X)
    for i in range(6):
        x = (i * 380 + t * 420) % 2280 - 200; y = 720 - 70 * abs(math.sin(x / 190 * 1.57)); 
        with tf(c, x, y, .62, t * 70): f_puri(c, 1, 1, 1, 1, t)
    c.drawLine(0, 850, W, 850, paint('#5A4A3A', 255, 'stroke', 26))
    for i, (s, key) in enumerate(p['items']):
        t0 = words_at(X, key, .2 + i * .4); t0 = min(t0, .2) if i == 0 else t0; k = e_out(prog(t, t0, .22)); x = W / 2 + (i - (len(p['items']) - 1) / 2) * 560
        if k <= 0: continue
        with tf(c, x, 300, lerp(1.6, 1, k)): text_mid(c, s, 0, 0, font('anton', 96), WHITE, a=255 * k); draw_x(c, 0, 0, 0.001, t, 99); c.drawLine(-190, 0, -190 + 380 * e_out(prog(t, t0 + .2, .2)), 0, paint(RED, 255, 'stroke', 16))
    text_mid(c, p.get('foot', 'JUST ONE MORE'), W / 2, 960, font('anton', 84), YEL)

def toon_dye(c, t, d, p, X):
    bg_fill(c, t, d, 'cream', X)
    b, y, m = min(at(X, p, 'b_at', .2), .3), at(X, p, 'y_at', .8), at(X, p, 'm_at', 1.8); k = e_io(prog(t, m, .5))
    for i, (x0, col, lab, t0) in enumerate(((560, '#2B6FE0', 'BLUE', b), (1360, '#F7C81E', 'YELLOW', y))):
        kk = pop(t, t0, .3); x = lerp(x0, W / 2 + (-170 if i == 0 else 170), k)
        if kk > 0:
            with tf(c, x, 540, kk): c.drawCircle(0, 0, 270 + 5 * math.sin(t * 5), paint(col)); 
            if k < .3: text_mid(c, lab, x, 540, font('anton', 100), WHITE if i == 0 else INK)
    if k > .3:
        a = prog(t, m + .3, .3); 
        with tf(c, W / 2, 540, e_back(a, 1.6)): c.drawCircle(0, 0, 350, paint('#3FB53A')); text_mid(c, '"FRESH"', 0, -50, font('anton', 130), WHITE); text_mid(c, 'GREEN', 0, 100, font('anton', 150), YEL)
        drops(c, W / 2, 860, t, '#3FB53A', 8, 500, 160, 18)
    pill(c, p.get('title', 'SYNTHETIC DYES'), W / 2, 92, 46, INK, WHITE, sc=pop(t, .02))

def toon_queue(c, t, d, p, X):
    lin_bg(c, '#F0A35A', '#5B2B4A'); c.drawRect(R(0, 900, W, 200), paint('#3B2233'))
    with tf(c, 1640, 560, .95): _stand(c, 0, 0, p.get('sign', 'PANI PURI'), p.get('price', '₹20') if False else 'HOT', '#C0392B', .9, 0)
    for i in range(7):
        x = 1290 - i * 215 + 14 * math.sin(t * 2 + i); k = e_out(prog(t, i * .06, .3))
        person(c, x - (1 - k) * 400, 600 + 8 * abs(math.sin(t * 4 + i)), .78, shirt=['#4B79A8', '#C77B30', '#5B8E5A', '#8E4B8A', '#C0392B', '#2F8F8A', '#D9A21D'][i], skin=(i % 3), hair=['#1E1A18', '#33241C'][i % 2], mood='smile', look=1, t=t)
    overlays(c, t, d, p, X)
    if p.get('cap', True): draw_captions(c, t, X.words)

# ================================================================ 8. STINKY TOFU
def toon_smell(c, t, d, p, X):
    """city block; green smell travelling to a nose"""
    lin_bg(c, '#23304A', '#5B4A6A')
    for i in range(9): 
        h = 330 + (i * 97) % 260; x = i * 220 - 30; rr(c, x, 860 - h, 205, h + 20, 4, ['#2E3B58', '#37456A', '#28324C'][i % 3]); 
        for r_ in range(int(h // 90)):
            for q in range(3): c.drawRect(R(x + 26 + q * 58, 890 - h + r_ * 84, 30, 42), paint('#F6D98A', 200 if (i + r_ + q) % 3 else 40))
    c.drawRect(R(0, 860, W, 220), paint('#1D2233'))
    with tf(c, 1580, 740, 1.05): f_tofu(c)
    k = e_io(prog(t, .1, d * .7))
    for i in range(5):
        q = P(); y0 = 560 + i * 62; q.moveTo(1500, y0 + 30)
        xe = lerp(1500, 420, k)
        for j in range(1, 50):
            x = lerp(1500, xe, j / 49); q.lineTo(x, y0 + 26 * math.sin(x / 90 + t * 4 + i))
        c.drawPath(q, paint('#A7D93A', 170, 'stroke', 20, blur=4))
    person(c, 300, 560, 1.15, shirt='#C77B30', skin=0, mood='shock' if k > .85 else 'smile', look=1, t=t, sweat=k > .85)
    overlays(c, t, d, p, X)
    if p.get('cap'): draw_captions(c, t, X.words)

def toon_indole(c, t, d, p, X):
    """indole molecule C8H7N"""
    bg_fill(c, t, d, 'navy', X)
    k = pop(t, 0, .4); 
    with tf(c, 620, 560, 1.25 * k, 6 * math.sin(t * .9)):
        hexa = [(-120 + 130 * math.cos(math.radians(a)), 130 * math.sin(math.radians(a))) for a in range(30, 390, 60)]
        pent = [hexa[0], hexa[5], (100, -120), (190, -5), (105, 115)]
        pent = [(-7, -65), (115, -105), (190, 0), (115, 105), (-7, 65)]
        lw = paint(WHITE, 255, 'stroke', 14)
        for a, b in zip(hexa, hexa[1:] + hexa[:1]): c.drawLine(*a, *b, lw)
        for a, b in zip(pent, pent[1:]): c.drawLine(*a, *b, lw)
        for a in hexa + [pent[1], pent[2]]: c.drawCircle(*a, 30, paint('#5A6680')); c.drawCircle(*a, 30, paint(WHITE, 255, 'stroke', 5))
        c.drawCircle(115, 105, 44, paint('#2F6FB0')); c.drawCircle(115, 105, 44, paint(WHITE, 255, 'stroke', 5)); text_mid(c, 'N', 115, 105, font('anton', 52), WHITE)
    text(c, 'INDOLE', 1320, 470, font('anton', 190), YEL, 'c', a=255 * e_out(prog(t, .15, .3)))
    s = at(X, p, 's_at', d * .5); kk = pop(t, s, .35)
    if kk > 0:
        with tf(c, 1320, 770, 1.15 * kk, 5 * math.sin(t * 5)):
            for (y, w, h) in ((110, 330, 120), (30, 250, 110), (-46, 160, 96)): oval(c, 0, y, w, h, '#7A4B24')
            poly(c, [(-50, -76), (50, -76), (20, -150)], '#7A4B24')
            for sx in (-46, 46): c.drawCircle(sx, 20, 26, paint(WHITE)); c.drawCircle(sx + 4, 22, 12, paint(INK))
            q = P(); q.addArc(R(-50, 40, 100, 60), 15, 150); c.drawPath(q, paint(WHITE, 255, 'stroke', 10))
        steam(c, 1320, 640, t, 3, 300, 60, '#A7D93A', 200, 14)
    credit(c, p.get('credit'))

def toon_jar(c, t, d, p, X):
    """tofu cubes in brine, days counting"""
    bg_fill(c, t, d, 'dark', X)
    with tf(c, W / 2, 560, pop(t, 0, .35)):
        rr(c, -330, -330, 660, 700, 60, '#BFD9C8', 60); c.save(); c.clipRRect(skia.RRect.MakeRectXY(R(-330, -330, 660, 700), 60, 60))
        g = e_io(prog(t, .2, d * .8)); c.drawRect(R(-330, -230, 660, 600), paint('#8FA83A' if g > .4 else '#A9C06A', 170 + 60 * g))
        for i in range(8):
            with tf(c, -210 + (i % 4) * 140, -80 + (i // 4) * 210 + 12 * math.sin(t * 1.6 + i), 1, 8 * math.sin(t + i)): rr(c, -56, -50, 112, 100, 12, '#F3EDD6' if g < .5 else '#C9C38A')
        for i in range(14):
            ph = (t * .5 + i * .23) % 1; c.drawCircle(-290 + (i * 97) % 580, 340 - 560 * ph, 8 + i % 3 * 4, paint(WHITE, 130 * (1 - ph)))
        c.restore(); c.drawRoundRect(R(-330, -330, 660, 700), 60, 60, paint(WHITE, 160, 'stroke', 12)); rr(c, -350, -400, 700, 90, 20, '#8B5A2B')
    n = int(lerp(1, p.get('days', 90), e_io(prog(t, .2, d * .8)))); text(c, f'DAY {n}', 1590, 560, font('anton', 130), YEL, 'c')
    steam(c, W / 2, 170, t, 4, 420, 110, '#A7D93A', 170, 16)
    pill(c, p.get('title', 'FERMENTED BRINE'), 330, 540, 44, YEL, INK, sc=pop(t, .3), rot=-5)

def toon_meter(c, t, d, p, X):
    """brain: DANGER -> FINE -> AMAZING"""
    ph = [min(words_at(X, k, i * d / 3), .2) if i == 0 else words_at(X, k, i * d / 3) for i, k in enumerate(p['at'])]
    st = sum(t >= x for x in ph) - 1; st = max(st, 0)
    cols = [('#4A1212', '#120505'), ('#26304A', '#121722'), ('#5A3A08', '#160E02')][st]; radial_bg(c, *cols)
    with tf(c, 600, 540, 1.7 + (.06 * math.sin(t * (22 if st == 0 else 5)))): brain(c, 1, glow=[.9, .3, 1.35][st], gcol=[RED, '#8FD3F4', YEL][st], t=t)
    for i, (s, col) in enumerate(p.get('labs', (('DANGER!', RED), ("WAIT... I'M FINE", '#8FD3F4'), ('AMAZING', YEL)))):
        k = e_out(prog(t, ph[i], .22))
        if k > 0: 
            with tf(c, 1390, 330 + i * 210, lerp(1.6, 1, k)): f = font('anton', 130 if len(s) < 10 else 92); text_mid(c, s, 0, 0, f, col if i == st else '#777777')

# ================================================================ 9. MAYAK
def toon_gimbaprow(c, t, d, p, X):
    bg_fill(c, t, d, 'gridglow', X)
    rr(c, 260, 640, 1400, 60, 26, '#8B5A2B'); 
    for i in range(5):
        k = pop(t, i * .08, .28)
        with tf(c, 480 + i * 210, 520, .85 * k, 6 * math.sin(t * 1.5 + i)): f_gimbap(c)
    dp = at(X, p, 'dip_at', 99)
    if t > dp - .3:
        kk = pop(t, dp - .3, .3)
        with tf(c, 1600, 850, .6 * kk): bowl(c, 1, '#F4EFE4', '#7A3E10', '#D9D2C2')
    overlays(c, t, d, p, X)

def toon_neon(c, t, d, p, X):
    """shop sign; the word DRUG gets taken down"""
    bg_fill(c, t, d, 'dark', X)
    x_at = at(X, p, 'off_at', 99); fl = 1 if t > .5 else (1 if int(t * 22) % 3 else .3)
    rr(c, 240, 260, 1440, 460, 30, '#1C1418'); c.drawRoundRect(R(240, 260, 1440, 460), 30, 30, paint('#FF4FA0', 255 * fl, 'stroke', 14)); c.drawRoundRect(R(240, 260, 1440, 460), 30, 30, paint('#FF4FA0', 120 * fl, 'stroke', 34, blur=20))
    f = font('anton', 230); s2 = p.get('w2', 'GIMBAP'); w1 = f.measureText('DRUG '); tot = w1 + f.measureText(s2); s0 = min(1, 1280 / tot); x0 = W / 2 - tot * s0 / 2
    with tf(c, x0, 490, s0):
        text_mid(c, s2, w1, 0, f, '#7CF0FF', 'l', a=255 * fl)
        k = e_in(prog(t, x_at, .55))
        with tf(c, 0, 640 * k, 1, 24 * k): text_mid(c, 'DRUG', 0, 0, f, '#FFE34F' if t < x_at else '#777777', 'l', a=255 * fl)
    if p.get('stamp'): stamp(c, p['stamp'], W / 2, 860, t, at(X, p, 'stamp_at', 1.5), 110, p.get('stamp_color', RED), -4)
    title(c, t, p.get('title'), 150)

def toon_kid(c, t, d, p, X):
    bg_fill(c, t, d, 'navy', X)
    person(c, 520, 600, 1.5, shirt='#F0C02E', skin=0, mood='yum', hair='#1E1A18', t=t)
    k = pop(t, at(X, p, 'a_at', .2), .3) if p.get('a_at') else pop(t, .2, .3)
    with tf(c, 1290, 460, k, 2):
        rr(c, -500, -260, 1000, 500, 60, WHITE); c.drawCircle(-520, 230, 40, paint(WHITE)); c.drawCircle(-590, 310, 22, paint(WHITE))
        text_mid(c, 'NARCOTICS', 0, -120, font('anton', 150), INK); text_mid(c, '=', 0, 10, font('anton', 110), GRAY)
        kk = pop(t, at(X, p, 'b_at', 1.0), .3)
        with tf(c, 0, 140, kk): text_mid(c, 'DELICIOUS?', 0, 0, font('anton', 150), RED)

# ================================================================ 10. MALATANG
def toon_receptor(c, t, d, p, X):
    """key fits a receptor on a nerve/brain cell. key label, lock label, result"""
    bg_fill(c, t, d, p.get('bg', 'maroon'), X)
    ka = at(X, p, 'key_at', .2); fire = at(X, p, 'fire_at', d * .6); k = e_io(prog(t, max(ka, .1), .6))
    # membrane
    for i in range(34):
        x = 30 + i * 58; c.drawCircle(x, 690 + 8 * math.sin(t * 3 + i * .6), 26, paint('#E0A58A')); c.drawCircle(x, 760 + 8 * math.sin(t * 3 + i * .6), 26, paint('#D08D72')); 
    on = t > fire
    c.drawRect(R(0, 780, W, 300), paint('#5B2230' if not on else '#B5301C'))
    if on: 
        for i in range(3): c.drawCircle(W / 2, 860, ((t - fire) * 900 + i * 260) % 1100, paint('#FFC72C', 90, 'stroke', 26))
    rr(c, W / 2 - 190, 560, 380, 300, 40, '#3E7FB8' if not on else '#FF7A1A'); c.drawRect(R(W / 2 - 70, 550, 140, 130), paint('#201318'))
    names = p.get('keys', [('CAPSAICIN', RED)])
    for i, (nm, col) in enumerate(names):
        t0 = ka if i == 0 else words_at(X, p.get('key2_at'), 1.5); kk = e_io(prog(t, t0, .55))
        x = lerp(W / 2 - 700 + i * 1400, W / 2, kk) if i == len(names) - 1 or len(names) == 1 else (lerp(W / 2 - 700, W / 2, kk) if t < words_at(X, p.get('key2_at'), 1.5) - .1 else lerp(W / 2, W / 2 - 600, e_io(prog(t, words_at(X, p.get('key2_at'), 1.5) - .1, .35))))
        y = lerp(260, 560, kk) if (len(names) == 1 or i == 1 or t < words_at(X, p.get('key2_at'), 1.5) - .1) else 330
        if t < t0 - .3 and i > 0: continue
        with tf(c, x, y, 1): rr(c, -62, 0, 124, 120, 10, col); rr(c, -210, -110, 420, 124, 30, col); text_mid(c, nm, 0, -48, font('anton', 62), WHITE if col != YEL else INK)
    pill(c, p.get('lock', 'HEAT RECEPTOR'), W / 2, 905, 44, WHITE, INK, sc=pop(t, .15))
    if p.get('result') and on: 
        with tf(c, W / 2, 180, pop(t, fire, .3)): text_mid(c, p['result'], 0, 0, font('anton', 130), YEL, stroke='#000000', sw=12)
    credit(c, p.get('credit'))

def toon_buzz(c, t, d, p, X):
    """lips buzzing + 50 Hz wave"""
    bg_fill(c, t, d, 'dark', X)
    a = at(X, p, 'hz_at', d * .5); on = t > a if p.get('hz_at') else True
    jit = 7 * math.sin(t * 95) if (on or p.get('buzz')) else 0
    with tf(c, 560 + jit, 540, 1.6 * pop(t, 0, .35)):
        q = P(); q.moveTo(-230, 0); q.cubicTo(-150, -110, -60, -130, 0, -80); q.cubicTo(60, -130, 150, -110, 230, 0); q.cubicTo(120, -30, -120, -30, -230, 0); q.close(); c.drawPath(q, paint('#D8485A'))
        q = P(); q.moveTo(-230, 0); q.cubicTo(-120, 150, 120, 150, 230, 0); q.cubicTo(120, 24, -120, 24, -230, 0); q.close(); c.drawPath(q, paint('#E8697A'))
        q = P(); q.addArc(R(-110, 36, 160, 60), 40, 80); c.drawPath(q, paint(WHITE, 170, 'stroke', 10))
        for sx in (-1, 1):
            for i in range(3): 
                q = P(); q.addArc(R(sx * (250 + i * 34) - 40, -80 - i * 16, 80, 160 + i * 32), 90 if sx < 0 else -90, 180); c.drawPath(q, paint(YEL, 230 - i * 60, 'stroke', 10))
    q = P(); amp = 110 if on else 18
    for i in range(180):
        x = 1060 + i * 4.2; y = 400 + amp * math.sin(i * .22 + t * 30); q.moveTo(x, y) if i == 0 else q.lineTo(x, y)
    c.drawPath(q, paint(YEL, 90, 'stroke', 26, blur=12)); c.drawPath(q, paint(YEL, 255, 'stroke', 10))
    if p.get('hz_at') and on: 
        kk = prog(t, a, .5); text_mid(c, f'{int(50 * e_out(kk))} HZ', 1440, 740, font('anton', 270), RED, stroke='#000000', sw=14)
    elif p.get('sub'): text_mid(c, p['sub'], 1440, 740, font('anton', p.get('sub_size', 110)), WHITE)
    title(c, t, p.get('title'), 140); credit(c, p.get('credit'))

def toon_mala(c, t, d, p, X):
    a, b = min(at(X, p, 'ma_at', .3), 9), at(X, p, 'la_at', 1.5)
    c.clear(C('#141B33')); c.drawRect(R(W / 2, 0, W / 2, H), paint('#7A1410'))
    for (t0, x, s, sub, col, sh_) in ((a, W / 4, 'MA', 'NUMB', '#8FD3F4', 1), (b, 3 * W / 4, 'LA', 'SPICY', YEL, 0)):
        k = e_out(prog(t, t0, .25))
        j = 6 * math.sin(t * 90) if sh_ and k > 0 else 0
        with tf(c, x + j, 470, lerp(1.8, 1, k) if k > 0 else 1): text_mid(c, s, 0, 0, font('anton', 380), col, a=255 * max(k, .18))
        if k > 0: pill(c, sub, x, 800, 74, WHITE, INK, sc=pop(t, t0 + .15))
    for i in range(12):
        ph = (t * .8 + i * .29) % 1; x = W / 2 + 60 + (i * 83) % 860; c.drawCircle(x, H - ph * 420, 26 * (1 - ph), paint(['#FF7A1A', '#FFC72C'][i % 2], 200 * (1 - ph)))
    for i in range(8): 
        r_ = ((t * 260 + i * 130) % 1040); c.save(); c.clipRect(R(0, 0, W / 2, H)); c.drawCircle(W / 4, 470, r_, paint('#8FD3F4', 40, 'stroke', 6)); c.restore()

# ================================================================ 11. PAAN
def toon_paan(c, t, d, p, X):
    bg_fill(c, t, d, 'gridglow', X)
    ks = [min(at(X, p, 'leaf_at', .1), .2), at(X, p, 'spice_at', 1), at(X, p, 'lime_at', 2), at(X, p, 'nut_at', 3)]
    with tf(c, W / 2, 560, 1.75 * pop(t, ks[0], .35), 2 * math.sin(t * 1.3)):
        leaf(c)
        k = pop(t, ks[1], .25); 
        for i in range(9): c.drawCircle(-70 + (i * 37) % 130, -60 + (i * 53) % 110, 11 * k, paint(['#C0392B', '#E0A21D', '#F06EA9'][i % 3]))
        k = pop(t, ks[2], .25); oval(c, 20, 60, 120 * k, 50 * k, '#FFFFFF')
        k = pop(t, ks[3], .3)
        if k > 0:
            for (x, y) in ((-50, 20), (54, -10), (0, 90)):
                with tf(c, x, y, k): c.drawCircle(0, 0, 40, paint('#8A5A34')); c.drawCircle(0, 0, 33, paint('#E3C6A0')); [c.drawLine(0, 0, 30 * math.cos(z), 30 * math.sin(z), paint('#8A5A34', 255, 'stroke', 5)) for z in (0.3, 1.6, 2.7, 4.0, 5.2)]
    pos = ((420, 330), (1500, 330), (430, 800), (1490, 800))
    for s, t0, (x, y), i in zip(('BETEL LEAF', 'SPICES + SWEETS', 'SLAKED LIME', 'ARECA NUT'), ks, pos, range(4)): pill(c, s, x, y, 48 if i < 3 else 60, YEL if i < 3 else RED, INK if i < 3 else WHITE, sc=pop(t, t0 + .1), rot=(-4 if x < W / 2 else 4))

def toon_redmouth(c, t, d, p, X):
    bg_fill(c, t, d, 'dark', X)
    k = e_io(prog(t, at(X, p, 'red_at', d * .5), .6)); ch = abs(math.sin(t * 8))
    with tf(c, W / 2, 520, 1.9): 
        c.drawCircle(0, 0, 230, paint('#D9A06B')); q = P(); q.addArc(R(-236, -240, 472, 330), 185, 170); q.close(); c.drawPath(q, paint('#33241C'))
        for sx in (-80, 80): c.drawCircle(sx, -50, 17, paint(OUT))
        colr = '#%02X%02X%02X' % (int(lerp(0x9A, 0xD8, k)), int(lerp(0x4A, 0x10, k)), int(lerp(0x3A, 0x18, k)))
        oval(c, 0, 80, 170, 60 + 40 * ch, colr); rr(c, -60, 58 - 12 * ch, 120, 20, 8, '#FFF6EA' if k < .5 else '#E8A090')
        if k > 0: 
            for sx in (-130, 130): c.drawCircle(sx, 40, 44, paint('#E5322B', 120 * k))
    b = at(X, p, 'buzz_at', 99)
    if t > b: 
        for i in range(3): c.drawCircle(W / 2, 470, 500 + ((t * 260 + i * 120) % 360), paint(YEL, 110, 'stroke', 12))
    overlays(c, t, d, p, X)
    if p.get('cap', True): draw_captions(c, t, X.words)

def toon_booth(c, t, d, p, X):
    """neon glass betel-nut booth on a highway at night"""
    lin_bg(c, '#0B1026', '#2A1B45'); c.drawRect(R(0, 800, W, 280), paint('#15151C'))
    for i in range(8): x = (i * 300 - t * 700) % 2400 - 200; c.drawRect(R(x, 930, 160, 14), paint(YEL, 230))
    for i in range(3):
        x = (t * 900 + i * 800) % 2600 - 300; rr(c, x, 850, 230, 60, 20, '#30364A'); c.drawCircle(x + 225, 880, 14, paint('#FFF3B0')); c.drawCircle(x + 260, 880, 60, paint('#FFF3B0', 70, blur=24))
    with tf(c, W / 2, 470, pop(t, 0, .35)):
        rr(c, -360, -210, 720, 540, 12, '#7CF0FF', 60); c.save(); c.clipRect(R(-360, -210, 720, 540)); person(c, 0, 0, .85, shirt='#F06EA9', skin=0, hair='#1E1A18', mood='smile', t=t); c.restore(); rr(c, -360, 200, 720, 130, 8, '#E9EEF5')
        c.drawRoundRect(R(-360, -210, 720, 540), 12, 12, paint('#BFF6FF', 255, 'stroke', 10)); c.drawLine(-120, -210, -120, 200, paint('#BFF6FF', 150, 'stroke', 5)); c.drawLine(120, -210, 120, 200, paint('#BFF6FF', 150, 'stroke', 5))
        for i in range(12): 
            on = (int(t * 6) + i) % 3; col = ['#FF4FA0', '#7CFF6B', '#FFE34F'][on]; a = math.radians(180 + i * 180 / 11); c.drawLine(120 * math.cos(a) * 1.6, -230 + 90 * math.sin(a), 330 * math.cos(a) * 1.2, -230 + 230 * math.sin(a), paint(col, 255, 'stroke', 14)); c.drawLine(120 * math.cos(a) * 1.6, -230 + 90 * math.sin(a), 330 * math.cos(a) * 1.2, -230 + 230 * math.sin(a), paint(col, 90, 'stroke', 34, blur=14))
        rr(c, -260, 220, 520, 90, 12, '#1C1418'); text_mid(c, 'BETEL NUT', 0, 265, font('anton', 66), '#7CFF6B')
    overlays(c, t, d, p, X)
    if p.get('cap', True): draw_captions(c, t, X.words)

def toon_chop(c, t, d, p, X):
    """areca palms cut down, farmer paid"""
    lin_bg(c, '#BFE3F0', '#E9F3D2'); c.drawRect(R(0, 820, W, 260), paint('#7FA650'))
    a = at(X, p, 'cut_at', .8)
    for i in range(5):
        x = 260 + i * 260; k = e_in(prog(t, a + i * .22, .6))
        c.drawRect(R(x - 16, 780, 32, 60), paint('#8A6B4A'))
        with tf(c, x, 790, 1, 88 * k):
            rr(c, -14, -500, 28, 510, 8, '#A98B66'); [c.drawLine(-14, -60 - q * 60, 14, -60 - q * 60, paint('#8A6B4A', 255, 'stroke', 5)) for q in range(7)]
            for g in range(8): 
                an = math.radians(200 + g * 20); q = P(); q.moveTo(0, -500); q.quadTo(130 * math.cos(an), -500 + 130 * math.sin(an) - 40, 220 * math.cos(an), -470 + 120 * math.sin(an)); c.drawPath(q, paint('#3F9142', 255, 'stroke', 22))
            [c.drawCircle(-20 + q * 13, -478, 12, paint('#E0A21D')) for q in range(4)]
    b = at(X, p, 'pay_at', .3); k = pop(t, b, .3); person(c, 1640, 600, 1.0, shirt='#5B8E5A', skin=1, hat='cap', mood='smile', t=t)
    with tf(c, 1640, 330, k, -5): rr(c, -170, -70, 340, 140, 12, '#3DBE5A'); text_mid(c, 'NT$', 0, 0, font('anton', 96), WHITE)
    overlays(c, t, d, p, X)

# ================================================================ 12. POPPY NOODLES
def toon_drugtest(c, t, d, p, X):
    bg_fill(c, t, d, 'dark', X)
    n = p.get('n', 1); a = at(X, p, 'pos_at', d * .6)
    for i in range(n):
        x = W / 2 + (i - (n - 1) / 2) * 430; k = pop(t, .05 + i * .1, .35)
        with tf(c, x, 520, k * (1.25 if n == 1 else .95), -3 + i * 3):
            rr(c, -130, -330, 260, 660, 40, WHITE); rr(c, -60, -190, 120, 260, 20, '#E4E9EE'); rr(c, -44, 170, 88, 90, 14, '#D2D8DE')
            text_mid(c, 'OPIATES', 0, -255, font('archivo', 36), INK)
            c.drawRect(R(-50, -120, 100, 16), paint('#C2185B', 255 * prog(t, .3, .4)))
            c.drawRect(R(-50, 0, 100, 16), paint('#C2185B', 255 * prog(t, a + i * .12, .2)))
    if p.get('stamp'): stamp(c, p['stamp'], W / 2 + (330 if n == 1 else 0), 760, t, a + .1, 140)
    title(c, t, p.get('title'), 110)

def toon_powder(c, t, d, p, X):
    """poppy buds -> powder -> bowl"""
    bg_fill(c, t, d, 'maroon', X)
    a, b, m = min(at(X, p, 'bud_at', .1), .3), at(X, p, 'grind_at', 1.5), at(X, p, 'mix_at', 2.6)
    k = pop(t, a, .35)
    for i in range(3):
        with tf(c, 260 + i * 110, 560, .95 * k): poppy(c, 1, t, i)
    if p.get('price') and t > at(X, p, 'price_at', 1): pill(c, p['price'], 370, 930, 46, YEL, INK, sc=pop(t, at(X, p, 'price_at', 1)))
    if t > b:
        kb = pop(t, b, .3); arrow(c, 590, 600, 740, 600, e_out(prog(t, b - .1, .25)), WHITE, 14, .1, 40)
        with tf(c, 960, 640, kb):
            q = P(); q.addArc(R(-150, -110, 300, 290), 0, 180); q.close(); c.drawPath(q, paint('#8A929E')); oval(c, 0, 34, 300, 70, '#B7BEC8'); oval(c, 0, 34, 250, 48, '#8C6E3F')
            with tf(c, 30, 10, 1, 24 + 16 * math.sin(t * 9)): rr(c, -24, -220, 48, 230, 22, '#DDE3E8')
    if t > m:
        km = pop(t, m, .3); arrow(c, 1140, 600, 1290, 600, e_out(prog(t, m - .1, .25)), WHITE, 14, .1, 40)
        with tf(c, 1560, 620, .85 * km): f_noodles(c, 1, t); 
        rng = np.random.default_rng(5)
        for i in range(26):
            ph = (t * 1.1 + rng.uniform()) % 1; c.drawCircle(1430 + rng.uniform(0, 240), 330 + ph * 280, 6, paint('#C9A05A', 255 * (1 - ph)))
    title(c, t, p.get('title'), 140)

def toon_policestop(c, t, d, p, X):
    lin_bg(c, '#0B1026', '#26304A'); c.drawRect(R(0, 800, W, 280), paint('#181A22'))
    s = e_out(prog(t, .0, 1.0)); x = lerp(-700, 640, s)
    fl = int(t * 5) % 2
    c.drawCircle(1500, 520, 420, paint(RED if fl else '#2B6FE0', 90, blur=80)); c.drawCircle(x + 300, 780, 200, paint('#FFF3B0', 60, blur=50))
    with tf(c, x, 720, 1.5):
        rr(c, -240, -60, 480, 120, 34, '#B9BEC6'); poly(c, [(-150, -56), (-90, -150), (90, -150), (170, -56)], '#B9BEC6'); poly(c, [(-120, -60), (-78, -132), (-6, -132), (-6, -60)], '#26304A'); poly(c, [(10, -60), (10, -132), (80, -132), (138, -60)], '#26304A')
        c.drawCircle(50, -88, 26, paint('#F3C9A2')); [c.drawCircle(q, 62, 46, paint('#101015')) or c.drawCircle(q, 62, 22, paint('#8A929E')) for q in (-150, 150)]; c.drawCircle(236, -10, 16, paint('#FFF3B0'))
    k = e_back(prog(t, .5, .4), 1.4); person(c, 1500, 480 + (1 - k) * 700, 1.25, shirt='#1E2B4A', skin=0, hat='police', mood='neutral', look=-1, arm=.0, t=t)
    overlays(c, t, d, p, X)
    if p.get('cap', True): draw_captions(c, t, X.words)

def toon_family(c, t, d, p, X):
    bg_fill(c, t, d, 'maroon', X)
    for i, x in enumerate((430, 960, 1490)):
        k = e_back(prog(t, i * .1, .35), 1.4); person(c, x, 430 + (1 - k) * 700, 1.1, shirt=['#4B79A8', '#C77B30', '#5B8E5A'][i], skin=0, hair=['#1E1A18', '#5A5A5A', '#1E1A18'][i], mood='eat', t=t + i * .4)
        with tf(c, x, 800, .55): f_noodles(c, 1, t + i)
    steam(c, W / 2, 740, t, 6, 1200, 160)
    rr(c, 0, 930, W, 160, 0, '#5E3B1B')
    overlays(c, t, d, p, X)
    if p.get('cap', True): draw_captions(c, t, X.words)

def toon_roof(c, t, d, p, X):
    lin_bg(c, '#F7C48A', '#F3E2C0'); 
    for i in range(7): rr(c, i * 290 - 40, 560 - (i * 83) % 160, 250, 700, 4, ['#C9A98C', '#B8967A', '#D6BBA0'][i % 3])
    c.drawRect(R(0, 790, W, 300), paint('#8C6E5A')); c.drawRect(R(0, 780, W, 26), paint('#A98B74'))
    n = 26
    for i in range(n):
        k = pop(t, i * .035, .3); x = 60 + (i * 73) % 1800; y = 570 + (i % 3) * 70
        with tf(c, x, y, (.62 + .1 * (i % 3)) * k): poppy(c, 1, t, i)
    kk = prog(t, .1, 1.0); text_mid(c, f'~{int(900 * e_out(kk))}', W / 2, 200, font('anton', 240), RED, stroke='#000000', sw=14); 
    pill(c, p.get('label', 'POPPY PLANTS'), W / 2, 380, 56, YEL, INK, sc=pop(t, .3))

def toon_seasoning(c, t, d, p, X):
    """hot pot with 'just seasoning' speech bubble"""
    bg_fill(c, t, d, 'maroon', X)
    person(c, 480, 560, 1.4, shirt='#8E4B8A', skin=0, hair='#1E1A18', mood='smile', t=t)
    with tf(c, 1350, 760, 1.05): bowl(c, 1, '#3A3F48', '#C5281C', '#8A929E'); [oval(c, -170 + i * 58, -4 + (i % 2) * 24, 60, 26, ['#F0D48A', '#5FAE3A', '#C97C7C'][i % 3]) for i in range(7)]
    steam(c, 1350, 700, t, 5, 380, 220)
    with tf(c, 1180, 290, pop(t, at(X, p, 'q_at', .2), .3), -2): rr(c, -470, -130, 940, 250, 60, WHITE); poly(c, [(-400, 90), (-270, 110), (-440, 200)], WHITE); text_mid(c, '"JUST SEASONING"', 0, -4, font('anton', 120), INK)

def toon_dose(c, t, d, p, X):
    """tiny dose in a big bowl"""
    bg_fill(c, t, d, 'navy', X)
    with tf(c, W / 2, 560, 1.7 * pop(t, 0, .35)): f_noodles(c, 1, t, '#C0392B', '#C9531F', top=False)
    a = at(X, p, 'dose_at', .5); k = pop(t, a, .3)
    if k > 0: c.drawCircle(820, 560, 16 * k, paint('#FFFFFF')); draw = e_out(prog(t, a + .1, .4)); arrow(c, 430, 300, 790, 530, draw, YEL, 12, -.2, 38); marker(c, 'the dose', 380, 250, 90, YEL, -6, prog_=e_out(prog(t, a, .35)))
    if p.get('stamp'): stamp(c, p['stamp'], 1400, 420, t, at(X, p, 'stamp_at', 1.5), 130, YEL, -8)

# ================================================================ OUTRO
def toon_formula(c, t, d, p, X):
    bg_fill(c, t, d, 'gridglow', X)
    it = p['items']; n = len(it)
    for i, (s, col, key) in enumerate(it):
        t0 = words_at(X, key, .2 + .4 * i); t0 = min(t0, .2) if i == 0 else t0; k = prog(t, t0, .22)
        if k <= 0: continue
        x = W / 2 + (i - (n - 1) / 2) * 355; 
        with tf(c, x, 430, lerp(1.7, 1, e_out(k)), (-3, 2, -2, 3, -2)[i % 5]): rr(c, -150, -110, 300, 220, 24, col); text_mid(c, s, 0, 0, font('anton', 96), INK if col != RED else WHITE)
        if i: text_mid(c, '+', x - 177, 430, font('anton', 90), WHITE)
    j = at(X, p, 'eq_at', d * .8); k = prog(t, j, .25)
    if k > 0:
        with tf(c, W / 2, 780, lerp(1.7, 1, e_out(k))): text_mid(c, p.get('eq', '= ONE MORE BITE'), 0, 0, font('anton', 190), YEL, stroke='#000000', sw=14)

def toon_trap(c, t, d, p, X):
    """mouse trap with food as bait; snaps"""
    bg_fill(c, t, d, 'maroon', X)
    s = at(X, p, 'snap_at', d * .75); k = e_in(prog(t, s, .12))
    with tf(c, W / 2 + (10 * math.sin(t * 80) * (1 - prog(t, s, .4)) if t > s else 0), 640, 1.25 * pop(t, 0, .35)):
        shadow(c, 0, 170, 900); poly(c, [(-430, 60), (430, 60), (480, 160), (-480, 160)], '#C99A5B'); poly(c, [(-480, 160), (480, 160), (480, 200), (-480, 200)], '#A87B40')
        with tf(c, 150, 0, .75): f_hotdog(c, 1, -4)
        c.drawCircle(-60, 90, 30, paint('#8A929E'))
        a = math.radians(lerp(200, 352, k)); ex, ey = -60 + 330 * math.cos(a), 90 + 330 * math.sin(a) * .8
        c.drawLine(-60, 80, ex, ey, paint('#C9D0D8', 255, 'stroke', 18)); c.drawLine(-60, 100, ex + 20, ey + 26, paint('#C9D0D8', 255, 'stroke', 18)); c.drawLine(ex, ey, ex + 22, ey + 28, paint('#C9D0D8', 255, 'stroke', 18))
    if p.get('rows'):
        for i, (tx, col, key) in enumerate(p['rows']):
            t0 = words_at(X, key, .2 + i); t0 = min(t0, .2) if i == 0 else t0; kk = e_out(prog(t, t0, .25))
            if kk > 0: 
                with tf(c, W / 2, 170 + i * 150, lerp(1.5, 1, kk)): text_mid(c, tx, 0, 0, font('anton', 100 + i * 40), col, stroke='#000000', sw=12)

def toon_teststrip(c, t, d, p, X): toon_drugtest(c, t, d, p, X)
