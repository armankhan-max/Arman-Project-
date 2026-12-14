"""flat cartoons that explain the mechanism for 'The Most Dangerous Street Foods Ever Sold'"""
import skia, math, numpy as np
from core import *
from scenes import words_at, bg_fill, draw_captions, draw_x, draw_check, overlays
from toons import baby, person, P, OUT, SKIN, SKIN_D, HAIR

GERM = '#5DBB3F'
MEAT = '#B5652E'; MEAT_D = '#7E3F17'; RAW = '#F2A0A8'

def germs(c, cx, cy, rx, ry, n, t, seed=1, col=GERM, r=(6, 11), a=255):
    rng = np.random.default_rng(seed)
    for i in range(int(n)):
        ang = rng.uniform(0, 2 * math.pi); rr = math.sqrt(rng.uniform(0, 1))
        x = cx + rx * rr * math.cos(ang) + 3 * math.sin(t * 3 + i)
        y = cy + ry * rr * math.sin(ang) + 3 * math.cos(t * 2.6 + i)
        s = rng.uniform(*r) * (0.9 + 0.1 * math.sin(t * 6 + i))
        c.drawCircle(x, y, s, paint(col, a))
        c.drawCircle(x - s * 0.3, y - s * 0.3, s * 0.3, paint('#B8F09A', a * 0.7))

def title_pill(c, t, p, y=96, size=44, bg=YEL, fg=INK):
    if p.get('title'): pill(c, p['title'], W / 2, y, size, bg, fg, sc=pop(t, 0.0))

# ------------------------------------------------------------------ SHAWARMA SPIT
def spit_cone(c, x, y, s, t, cut=0.0, raw_core=True, glow=1.0):
    """vertical doner cone centred at x,y (s=scale). cut: 0..1 reveals a cutaway of the raw core"""
    c.save(); c.translate(x, y); c.scale(s, s)
    # heater panel behind
    rrect(c, 230, -330, 70, 620, 16, '#3A3A3A')
    for i in range(6):
        c.drawRoundRect(skia.Rect.MakeXYWH(244, -300 + i * 100, 42, 70), 10, 10, paint('#FF6A1A', 160 + 90 * glow * (0.5 + 0.5 * math.sin(t * 4 + i))))
    # skewer
    c.drawRect(skia.Rect.MakeXYWH(-8, -400, 16, 820), paint('#9A9AA2'))
    # cone (wide top, narrow bottom)
    cone = P(); cone.moveTo(-210, -300); cone.lineTo(210, -300); cone.lineTo(130, 300); cone.lineTo(-130, 300); cone.close()
    c.drawPath(cone, paint(MEAT))
    c.save(); c.clipPath(cone)
    ph = (t * 40) % 60
    for i in range(-2, 14):
        yy = -320 + i * 60 + ph * 0.0
        c.drawLine(-240, yy + (t * 25) % 60, 240, yy + 20 + (t * 25) % 60, paint(MEAT_D, 200, 'stroke', 10))
    # browned right side facing heater
    sh = skia.Paint(AntiAlias=True)
    sh.setShader(skia.GradientShader.MakeLinear([skia.Point(-210, 0), skia.Point(210, 0)], [C('#000000', 70), C('#000000', 0), C('#3A1A05', 120)]))
    c.drawRect(skia.Rect.MakeXYWH(-260, -320, 520, 640), sh)
    if cut > 0:
        # cutaway wedge showing pink raw core
        k = e_out(cut)
        wedge = P(); wedge.moveTo(0, -300); wedge.lineTo(-210 * k, -300); wedge.lineTo(-130 * k, 300); wedge.lineTo(0, 300); wedge.close()
        c.drawPath(wedge, paint('#C98250'))
        if raw_core:
            core = P(); core.moveTo(0, -300); core.lineTo(-150 * k, -300); core.lineTo(-85 * k, 300); core.lineTo(0, 300); core.close()
            c.drawPath(core, paint(RAW))
    c.restore()
    c.drawPath(cone, paint('#4A2510', 255, 'stroke', 6))
    # top cap
    c.drawOval(skia.Rect.MakeXYWH(-215, -320, 430, 44), paint('#8A8A92'))
    c.restore()

def toon_spit(c, t, d, p, X):
    mode = p.get('mode', 'spin')
    c.clear(C(CREAM))
    k = pop(t, 0, 0.4)
    if mode == 'spin':
        cut_at = words_at(X, p.get('cut_at'), d * 0.45)
        spit_cone(c, 760, 560, 0.95 * k, t, cut=prog(t, cut_at, 0.6))
        # heat arrows from heater
        for i in range(3):
            ph = (t * 1.3 + i / 3) % 1
            x = 1110 - ph * 110
            c.drawLine(x, 380 + i * 160, x - 40, 380 + i * 160, paint('#FF6A1A', 255 * (1 - ph), 'stroke', 10))
        pill(c, 'HEAT FROM THE OUTSIDE', 1460, 330, 40, '#FF6A1A', WHITE, sc=pop(t, words_at(X, p.get('heat_at'), 0.5)))
        if t > cut_at:
            pill(c, 'INSIDE: UNDERCOOKED?', 1460, 640, 44, RED, WHITE, sc=pop(t, cut_at + 0.3))
            arrow(c, 1300, 690, 700, 640, e_out(prog(t, cut_at + 0.4, 0.4)), RED)
    elif mode == 'germs':
        spit_cone(c, 560, 560, 0.85 * k, t, cut=1.0, glow=0.2)
        g_at = words_at(X, p.get('g_at'), 0.5)
        n = 4 + 90 * clamp((t - g_at) / max(0.8, d - g_at - 0.4)) ** 1.6 if t > g_at else 4
        germs(c, 505, 560, 60, 230, n, t, seed=3)
        # clock
        hrs = int(lerp(1, 8, clamp((t - g_at) / max(0.8, d - g_at))))
        cx, cy = 1420, 470
        kk = pop(t, 0.2, 0.4)
        c.save(); c.translate(cx, cy); c.scale(kk, kk)
        c.drawCircle(0, 0, 170, paint(WHITE)); c.drawCircle(0, 0, 170, paint(INK, 255, 'stroke', 12))
        a = t * 2.5
        c.drawLine(0, 0, 120 * math.sin(a), -120 * math.cos(a), paint(INK, 255, 'stroke', 10))
        c.drawLine(0, 0, 70 * math.sin(a / 12), -70 * math.cos(a / 12), paint(RED, 255, 'stroke', 14))
        c.drawCircle(0, 0, 14, paint(INK))
        c.restore()
        pill(c, f'{hrs} HOURS OUT', cx, 720, 46, INK, WHITE, sc=kk)
        pill(c, 'BACTERIA MULTIPLY', cx, 830, 46, GREEN, WHITE, sc=pop(t, g_at + 0.3))
    elif mode == 'mayo':
        # mayo jar + raw egg + sun
        e_at = words_at(X, p.get('egg_at'), 0.3)
        s_at = words_at(X, p.get('sun_at'), d * 0.5)
        ke = pop(t, e_at, 0.4)
        c.save(); c.translate(560, 560); c.scale(k, k)
        jar = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-170, -180, 340, 380), 40, 40)
        c.drawRRect(jar, paint('#E8F2F6', 230))
        c.save(); c.clipRRect(jar)
        c.drawRect(skia.Rect.MakeXYWH(-170, -110, 340, 320), paint('#FFF6D6'))
        c.restore()
        c.drawRRect(jar, paint('#9CC3D2', 255, 'stroke', 7))
        c.drawRoundRect(skia.Rect.MakeXYWH(-150, -230, 300, 60), 14, 14, paint('#2E6FB0'))
        c.drawRect(skia.Rect.MakeXYWH(-130, -30, 260, 100), paint(WHITE))
        text(c, 'MAYO', 0, 45, font('anton', 70), INK, 'c')
        c.restore()
        # cracked raw egg dripping in
        if ke > 0:
            c.save(); c.translate(560, 250); c.scale(ke, ke)
            c.drawOval(skia.Rect.MakeXYWH(-120, -70, 110, 140), paint('#F5EBDD')); c.drawOval(skia.Rect.MakeXYWH(10, -70, 110, 140), paint('#F5EBDD'))
            drip = (t * 0.8) % 1
            c.drawCircle(0, 40 + drip * 120, 26, paint('#FFB020'))
            c.restore()
            pill(c, 'RAW EGG', 560, 120, 44, YEL, INK, sc=ke)
        # sun + thermometer
        ks = pop(t, s_at, 0.4)
        if ks > 0:
            c.save(); c.translate(1380, 330); c.scale(ks, ks); c.rotate(t * 20)
            for i in range(12):
                a = math.radians(i * 30)
                c.drawLine(130 * math.cos(a), 130 * math.sin(a), 180 * math.cos(a), 180 * math.sin(a), paint('#FFB020', 255, 'stroke', 16))
            c.drawCircle(0, 0, 105, paint('#FFC72C'))
            c.restore()
            pill(c, 'LEFT OUT IN THE HEAT', 1380, 600, 44, RED, WHITE, sc=pop(t, s_at + 0.2))
            if t > s_at + 0.5:
                germs(c, 560, 600, 120, 110, 60 * clamp((t - s_at - 0.5) / 1.5), t, seed=9)
                pill(c, 'SALMONELLA RISK', 1380, 720, 44, GREEN, WHITE, sc=pop(t, s_at + 0.8))
    title_pill(c, t, p)

# ------------------------------------------------------------------ GUTTER OIL PIPELINE
def drain(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -130, -90, 260, 180, 14, '#4A4A48')
    for i in range(6): c.drawRect(skia.Rect.MakeXYWH(-110 + i * 40, -70, 20, 140), paint('#1E1E1C'))
    for i in range(5):
        ph = (t * 0.7 + i / 5) % 1
        c.drawOval(skia.Rect.MakeXYWH(-120 + i * 50, 70 + ph * 30, 40, 16), paint('#6B5A2A', 200 * (1 - ph)))
    c.restore()

def bucket(c, x, y, s, fill='#6B5A2A'):
    c.save(); c.translate(x, y); c.scale(s, s)
    b = P(); b.moveTo(-110, -100); b.lineTo(110, -100); b.lineTo(85, 120); b.lineTo(-85, 120); b.close()
    c.drawPath(b, paint('#3A78C2'))
    c.drawOval(skia.Rect.MakeXYWH(-110, -118, 220, 40), paint(fill))
    c.drawPath(b, paint('#24507F', 255, 'stroke', 6))
    pa = P(); pa.addArc(skia.Rect.MakeXYWH(-110, -200, 220, 200), 180, 180); c.drawPath(pa, paint('#555', 255, 'stroke', 7))
    c.restore()

def pot(c, x, y, s, t, liquid='#8A6A1A'):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeXYWH(-150, -90, 300, 200), 30, 30, paint('#8E8E96'))
    c.drawOval(skia.Rect.MakeXYWH(-150, -110, 300, 50), paint(liquid))
    for i in range(5):
        ph = (t * 1.1 + i / 5) % 1
        c.drawCircle(-100 + i * 50, -100 - ph * 60, 10 + ph * 10, paint('#F0E6C8', 200 * (1 - ph)))
    c.drawRect(skia.Rect.MakeXYWH(-190, -60, 40, 18), paint('#555')); c.drawRect(skia.Rect.MakeXYWH(150, -60, 40, 18), paint('#555'))
    # flames
    for i in range(5):
        fl = 30 + 14 * math.sin(t * 9 + i)
        f = P(); xx = -100 + i * 50
        f.moveTo(xx - 18, 130); f.quadTo(xx, 130 - fl * 2, xx + 18, 130); f.close()
        c.drawPath(f, paint('#FF7A1A'))
    c.restore()

def oil_bottle(c, x, y, s, label='COOKING OIL', shine=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    body = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-85, -120, 170, 280), 36, 36)
    c.drawRRect(body, paint('#E8B830', 230))
    c.drawRect(skia.Rect.MakeXYWH(-30, -190, 60, 80), paint('#E8B830', 230))
    c.drawRoundRect(skia.Rect.MakeXYWH(-38, -228, 76, 46), 10, 10, paint('#C0392B'))
    c.drawRect(skia.Rect.MakeXYWH(-85, -30, 170, 100), paint(WHITE))
    lines = label.split(' ', 1)
    for i, ln in enumerate(lines):
        text(c, ln, 0, 12 + i * 44, font('anton', 38), '#2E6FB0', 'c')
    if shine: c.drawRect(skia.Rect.MakeXYWH(-65, -100, 16, 230), paint(WHITE, 90))
    c.restore()

def wok(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    pa = P(); pa.addArc(skia.Rect.MakeXYWH(-160, -120, 320, 220), 0, 180); pa.close()
    c.drawPath(pa, paint('#2B2B2B'))
    c.drawRect(skia.Rect.MakeXYWH(150, -20, 150, 24), paint('#5A3A22'))
    c.drawOval(skia.Rect.MakeXYWH(-150, -20, 300, 40), paint('#D9A23A'))
    for i in range(4):
        ph = (t * 1.4 + i / 4) % 1
        c.drawCircle(-90 + i * 60, -30 - ph * 90, 10 + ph * 14, paint('#FFFFFF', 150 * (1 - ph)))
    c.restore()

def toon_gutter(c, t, d, p, X):
    c.clear(C(CREAM))
    steps = p.get('steps', [('SEWERS + DRAINS', None), ('COLLECTED', None), ('FILTERED + BOILED', None), ('"COOKING OIL"', None), ('YOUR FOOD', None)])
    xs = [230, 610, 990, 1370, 1720]
    y = 560
    for i, (lab, at) in enumerate(steps):
        ta = words_at(X, at, 0.1 + i * 0.5)
        if i == 0: ta = min(ta, 0.25)
        kk = pop(t, ta, 0.4)
        if kk <= 0: continue
        if i > 0:
            ka = e_out(prog(t, ta - 0.15, 0.3))
            c.drawLine(xs[i - 1] + 130, y, lerp(xs[i - 1] + 130, xs[i] - 130, ka), y, paint(INK, 255, 'stroke', 8))
            if ka > 0.95:
                hp = P(); hp.moveTo(xs[i] - 120, y); hp.lineTo(xs[i] - 150, y - 18); hp.lineTo(xs[i] - 150, y + 18); hp.close(); c.drawPath(hp, paint(INK))
        if i == 0: drain(c, xs[i], y, 0.9 * kk, t)
        elif i == 1: bucket(c, xs[i], y, 0.85 * kk)
        elif i == 2: pot(c, xs[i], y, 0.75 * kk, t)
        elif i == 3: oil_bottle(c, xs[i], y, 0.85 * kk)
        else: wok(c, xs[i], y + 30, 0.75 * kk, t)
        pill(c, lab, xs[i], 830 if i % 2 == 0 else 300, 34, RED if i in (0, 3) else YEL, WHITE if i in (0, 3) else INK, sc=kk)
    title_pill(c, t, p)

# ------------------------------------------------------------------ LIQUID NITROGEN
def cereal_cup(c, x, y, s, t, smoke=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    cup = P(); cup.moveTo(-150, -120); cup.lineTo(150, -120); cup.lineTo(110, 160); cup.lineTo(-110, 160); cup.close()
    c.drawPath(cup, paint(WHITE)); c.drawPath(cup, paint('#BBBBBB', 255, 'stroke', 6))
    cols = ['#FF5A8A', '#FFC72C', '#4AC2FF', '#7CDB5A', '#B47CFF']
    rng = np.random.default_rng(4)
    for i in range(14):
        c.drawCircle(rng.uniform(-120, 120), -130 - rng.uniform(0, 70), 32, paint(cols[i % 5]))
    for i in range(7):
        ph = (t * 0.6 + i / 7) % 1
        r = 40 + ph * 90
        c.drawCircle(-100 + i * 34 + math.sin(t + i) * 20, -190 - ph * 260, r, paint('#FFFFFF', 150 * (1 - ph) * smoke, blur=12))
    c.restore()

def toon_ln2(c, t, d, p, X):
    mode = p.get('mode', 'cup')
    if mode == 'cup':
        radial_bg(c, '#26304A', '#0E1220')
        k = pop(t, 0, 0.4)
        cereal_cup(c, 620, 620, 1.2 * k, t)
        # kid head breathing smoke
        kb = pop(t, words_at(X, p.get('kid_at'), 0.5), 0.4)
        if kb > 0:
            baby(c, 1380, 470, 1.1 * kb, 'calm', body=False, t=t)
            for i in range(8):
                ph = (t * 0.9 + i / 8) % 1
                c.drawCircle(1380 - 60 - ph * 380, 520 + math.sin(t * 2 + i) * 30 - ph * 60, 20 + ph * 70, paint('#FFFFFF', 170 * (1 - ph), blur=10))
            pill(c, p.get('label', '"DRAGON\'S BREATH"'), 1380, 820, 48, YEL, INK, sc=pop(t, words_at(X, p.get('label_at'), 0.7)))
    elif mode == 'cold':
        c.clear(C('#0E1A2A'))
        k = pop(t, 0, 0.4)
        c.save(); c.translate(620, 560); c.scale(k, k)
        rrect(c, -50, -380, 100, 640, 50, WHITE)
        c.drawCircle(0, 290, 95, paint(WHITE))
        lv = e_io(prog(t, 0.3, max(0.8, d * 0.5)))
        top = lerp(-330, 180, lv)
        c.drawRect(skia.Rect.MakeXYWH(-26, top, 52, 300 - top), paint('#3BA0FF'))
        c.drawCircle(0, 290, 72, paint('#3BA0FF'))
        c.restore()
        val = int(round(lerp(20, -196, lv)))
        text(c, f'{val}°C', 1250, 560, font('anton', 260), '#9AD8FF', 'c', shadow=(0, 10, 20, 200))
        if lv > 0.98:
            pill(c, 'FREEZES SKIN ALMOST INSTANTLY', 1250, 740, 44, '#3BA0FF', WHITE, sc=pop(t, words_at(X, p.get('skin_at'), d * 0.6)))
        # frost crystals
        rng = np.random.default_rng(2)
        for i in range(int(30 * lv)):
            x, y = rng.uniform(0, W), rng.uniform(0, H)
            s = rng.uniform(8, 22)
            for a in (0, 60, 120):
                c.drawLine(x - s * math.cos(math.radians(a)), y - s * math.sin(math.radians(a)), x + s * math.cos(math.radians(a)), y + s * math.sin(math.radians(a)), paint('#CFEFFF', 120, 'stroke', 3))
    elif mode == 'expand':
        c.clear(C(CREAM))
        k = pop(t, 0, 0.4)
        e_at = words_at(X, p.get('e_at'), 0.8)
        ke = e_out(prog(t, e_at, 1.4))
        # drop
        c.save(); c.translate(480, 560); c.scale(k, k)
        dp = P(); dp.moveTo(0, -90); dp.cubicTo(60, -10, 70, 60, 0, 80); dp.cubicTo(-70, 60, -60, -10, 0, -90)
        c.drawPath(dp, paint('#3BA0FF'))
        c.restore()
        text(c, '1 DROP OF LIQUID', 480, 740, font('anton', 48), INK, 'c', a=255 * k)
        if t > e_at:
            c.drawLine(640, 560, lerp(640, 840, ke), 560, paint(INK, 255, 'stroke', 10))
            r = lerp(40, 330, ke)
            for i in range(9):
                a = i / 9 * 2 * math.pi + t * 0.3
                c.drawCircle(1350 + r * 0.45 * math.cos(a), 540 + r * 0.4 * math.sin(a), r * 0.6, paint('#DDEFFA', 200))
            text(c, f'×{int(round(lerp(1, 700, ke)))}', 1350, 590, font('anton', 200), RED, 'c', shadow=(0, 8, 16, 120))
            pill(c, 'THAT MUCH GAS', 1350, 930, 44, RED, WHITE, sc=pop(t, e_at + 0.6))
    elif mode == 'stomach':
        radial_bg(c, '#3A1414', '#0E0505')
        k = pop(t, 0, 0.4)
        b_at = words_at(X, p.get('b_at'), d * 0.4)
        kb = e_io(prog(t, b_at, 1.2))
        c.save(); c.translate(W / 2, 560); c.scale(k * lerp(1.0, 1.35, kb), k * lerp(1.0, 1.25, kb))
        st = P()
        st.moveTo(-60, -260); st.cubicTo(-40, -150, 200, -200, 230, -20); st.cubicTo(260, 160, 60, 260, -80, 200)
        st.cubicTo(-200, 150, -150, 40, -60, 20); st.cubicTo(-20, -40, -110, -150, -100, -260); st.close()
        c.drawPath(st, paint('#E88A8A'))
        c.drawPath(st, paint('#8A2A2A', 255, 'stroke', 10))
        c.restore()
        for i in range(10):
            ph = (t * 1.5 + i / 10) % 1
            a = i / 10 * 2 * math.pi
            c.drawCircle(W / 2 + math.cos(a) * 120 * (0.4 + ph), 560 + math.sin(a) * 100 * (0.4 + ph), 14, paint(WHITE, 200 * (1 - ph)))
        if kb > 0.5:
            pill(c, 'NOWHERE TO GO', W / 2, 140, 52, RED, WHITE, sc=pop(t, b_at + 0.6))
    title_pill(c, t, p)

# ------------------------------------------------------------------ PANI PURI POT
def puri(c, x, y, s, germ=0.0, t=0.0, seed=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawCircle(0, 0, 70, paint('#E0A24A'))
    c.drawCircle(0, 0, 70, paint('#B8782A', 255, 'stroke', 6))
    c.drawOval(skia.Rect.MakeXYWH(-34, -40, 68, 40), paint('#8A5A1A'))
    c.drawCircle(-24, -24, 12, paint('#FFFFFF', 80))
    c.restore()
    if germ > 0: germs(c, x, y, 50 * s, 50 * s, 8 * germ, t, seed=seed, r=(4, 7))

def toon_pani(c, t, d, p, X):
    c.clear(C(CREAM))
    k = pop(t, 0, 0.4)
    h_at = words_at(X, p.get('hand_at'), 0.8)
    g_at = words_at(X, p.get('g_at'), d * 0.5)
    # pot
    c.save(); c.translate(700, 620); c.scale(k, k)
    pt = P(); pt.moveTo(-300, -120); pt.cubicTo(-380, 120, -220, 300, 0, 300); pt.cubicTo(220, 300, 380, 120, 300, -120); pt.close()
    c.drawPath(pt, paint('#B5562E'))
    c.drawOval(skia.Rect.MakeXYWH(-300, -160, 600, 90), paint('#7A3518'))
    c.drawOval(skia.Rect.MakeXYWH(-270, -150, 540, 70), paint('#7FA845'))
    for i in range(3): c.drawLine(-260, 20 + i * 70, 260, 20 + i * 70, paint('#8E3E1E', 255, 'stroke', 8))
    c.restore()
    # hand dipping
    kh = e_io(prog(t, h_at, 0.7))
    if t > h_at:
        hy = lerp(120, 440, kh) - 60 * max(0, math.sin((t - h_at - 0.7) * 3)) * (t > h_at + 0.7)
        c.save(); c.translate(760, hy)
        c.drawRoundRect(skia.Rect.MakeXYWH(-60, -500, 120, 420), 40, 40, paint('#C98B5E'))
        c.drawRoundRect(skia.Rect.MakeXYWH(-80, -110, 160, 150), 60, 60, paint('#C98B5E'))
        c.restore()
        pill(c, 'HANDS IN THE WATER', 1450, 170, 44, RED, WHITE, sc=pop(t, h_at + 0.3))
    if t > g_at:
        germs(c, 700, 495, 240, 25, 70 * clamp((t - g_at) / 1.2), t, seed=5, r=(5, 9))
    # puris row on the right
    for i in range(4):
        ta = g_at + 0.4 + i * 0.25
        kk = pop(t, 0.3 + i * 0.12, 0.35)
        if kk <= 0: continue
        puri(c, 1350 + (i % 2) * 200, 380 + (i // 2) * 250, 0.95 * kk, germ=clamp((t - ta) / 0.6) if t > ta else 0, t=t, seed=i + 11)
    if t > g_at + 1.0:
        pill(c, 'EVERY PURI GETS A DOSE', 1450, 920, 44, GREEN, WHITE, sc=pop(t, g_at + 1.0))
    title_pill(c, t, p)

# ------------------------------------------------------------------ COTTON CANDY DYE
def candy(c, x, y, s, col, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRect(skia.Rect.MakeXYWH(-8, 40, 16, 300), paint('#E9D8B8'))
    for pn in (paint(INK, 255, 'stroke', 14), paint(col)):   # ink outline first, fill over it
        for i in range(9):
            a = i / 9 * 2 * math.pi
            c.drawCircle(70 * math.cos(a + t * 0.2), -60 + 70 * math.sin(a + t * 0.2), 90, pn)
        c.drawCircle(0, -60, 110, pn)
    c.restore()

def toon_dye(c, t, d, p, X):
    mode = p.get('mode', 'pour')
    c.clear(C(CREAM))
    k = pop(t, 0, 0.4)
    if mode == 'pour':
        p_at = words_at(X, p.get('pour_at'), 0.6)
        kp = e_out(prog(t, p_at, 0.9))
        col = '#F7F2F0' if kp <= 0 else ('#FF5FA8' if kp > 0.6 else '#FFB3D6')
        candy(c, 1250, 520, 1.3 * k, col, t)
        # dye bottle tilting
        c.save(); c.translate(600, 380); c.rotate(lerp(0, 55, kp)); c.scale(k, k)
        rrect(c, -110, -170, 220, 320, 30, '#E8E8EE')
        c.drawRect(skia.Rect.MakeXYWH(-108, -60, 216, 210), paint('#E0207A'))
        c.drawRect(skia.Rect.MakeXYWH(-40, -240, 80, 80), paint('#E8E8EE'))
        c.drawRect(skia.Rect.MakeXYWH(-90, -40, 180, 110), paint(WHITE))
        text(c, 'RHODAMINE', 0, 0, font('anton', 34), INK, 'c'); text(c, 'B', 0, 50, font('anton', 46), RED, 'c')
        c.restore()
        if 0 < kp < 1 or (t > p_at and t < p_at + 2.0):
            for i in range(8):
                ph = (t * 2 + i / 8) % 1
                c.drawCircle(lerp(820, 1150, ph), 420 + ph * ph * 120, 12, paint('#E0207A'))
        pill(c, 'INDUSTRIAL DYE', 600, 760, 46, RED, WHITE, sc=pop(t, words_at(X, p.get('ind_at'), 0.9)))
    elif mode == 'uses':
        items = p.get('items', [('TEXTILES', None), ('PAPER', None), ('LEATHER', None)])
        xs = [420, 960, 1500]
        for i, (lab, at) in enumerate(items):
            ta = words_at(X, at, 0.2 + i * 0.4)
            if i == 0: ta = min(ta, 0.25)
            kk = pop(t, ta, 0.4)
            if kk <= 0: continue
            c.save(); c.translate(xs[i], 500); c.scale(kk, kk)
            if i == 0:  # shirt
                sp = P(); sp.moveTo(-140, -150); sp.lineTo(-60, -180); sp.quadTo(0, -130, 60, -180); sp.lineTo(140, -150); sp.lineTo(200, -40)
                sp.lineTo(130, -10); sp.lineTo(110, -60); sp.lineTo(110, 180); sp.lineTo(-110, 180); sp.lineTo(-110, -60); sp.lineTo(-130, -10); sp.lineTo(-200, -40); sp.close()
                c.drawPath(sp, paint('#E0207A'))
            elif i == 1:  # paper stack
                for j in range(4):
                    c.save(); c.rotate(-6 + j * 4)
                    c.drawRect(skia.Rect.MakeXYWH(-130, -170 + j * 6, 260, 340), paint('#FF7FBF' if j == 3 else '#FFD1E8'))
                    c.restore()
            else:  # boot
                bp = P(); bp.moveTo(-60, -180); bp.lineTo(60, -180); bp.lineTo(60, 60); bp.lineTo(170, 90); bp.quadTo(200, 170, 150, 170); bp.lineTo(-60, 170); bp.close()
                c.drawPath(bp, paint('#B0306A'))
            c.restore()
            pill(c, lab, xs[i], 800, 44, INK, WHITE, sc=kk)
        if p.get('x_at') is not None:
            pill(c, 'NOT FOR FOOD', W / 2, 140, 54, RED, WHITE, sc=pop(t, words_at(X, p.get('x_at'), d * 0.6)))
    elif mode == 'compare':
        candy(c, 640, 520, 1.25 * pop(t, 0.0, 0.4), '#F7F2F0', t)
        candy(c, 1280, 520, 1.25 * pop(t, 0.3, 0.4), '#FF3FA0', t)
        pill(c, 'WHITE: STILL ALLOWED', 640, 920, 42, GREEN, WHITE, sc=pop(t, 0.4))
        pill(c, 'GLOWING PINK?', 1280, 920, 42, RED, WHITE, sc=pop(t, words_at(X, p.get('pink_at'), d * 0.5)))
        if t > words_at(X, p.get('pink_at'), d * 0.5): draw_x(c, 1280, 420, 110, t, words_at(X, p.get('pink_at'), d * 0.5) + 0.3)
        draw_check(c, 640, 420, 90, t, 0.6)
    title_pill(c, t, p)

# ------------------------------------------------------------------ FAKE MUTTON
def animal(c, kind, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    col = {'rat': '#7A7A80', 'fox': '#D9782E', 'mink': '#4A3A30'}[kind]
    body = skia.Rect.MakeXYWH(-120, -60, 240, 130)
    c.drawOval(body, paint(col))
    hx = 140
    hp = P(); hp.moveTo(hx - 50, -50); hp.lineTo(hx + 80, 10); hp.lineTo(hx - 40, 50); hp.close(); c.drawPath(hp, paint(col))
    c.drawCircle(hx - 20, -40 if kind != 'rat' else -30, 26 if kind == 'rat' else 22, paint(col))
    if kind == 'fox':
        ep = P(); ep.moveTo(hx - 40, -40); ep.lineTo(hx - 20, -100); ep.lineTo(hx, -40); ep.close(); c.drawPath(ep, paint(col))
        tl = P(); tl.moveTo(-110, 0); tl.cubicTo(-200, -40, -260, 40, -200, 80); tl.cubicTo(-170, 40, -140, 40, -110, 30); tl.close()
        c.drawPath(tl, paint(col)); c.drawCircle(-215, 70, 18, paint(WHITE))
    else:
        tl = P(); tl.moveTo(-115, 10); tl.cubicTo(-200, 0 + 20 * math.sin(t * 3), -240, 60, -290, 40)
        c.drawPath(tl, paint('#C9A0A0' if kind == 'rat' else col, 255, 'stroke', 10 if kind == 'rat' else 26))
    c.drawCircle(hx + 10, -10, 8, paint('#111111'))
    c.drawCircle(hx + 78, 10, 9, paint('#222222'))
    for lx in (-70, 60): c.drawRect(skia.Rect.MakeXYWH(lx, 50, 22, 50), paint(col))
    c.restore()

def meat_roll(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(5):
        c.save(); c.translate(-140 + i * 70, 0); c.rotate(-8)
        c.drawOval(skia.Rect.MakeXYWH(-60, -110, 120, 220), paint('#C0453A'))
        for j in range(4):
            pa = P(); pa.addArc(skia.Rect.MakeXYWH(-50 + j * 8, -90 + j * 14, 100 - j * 16, 180 - j * 28), 0, 360)
            c.drawPath(pa, paint('#F4E6DC', 255, 'stroke', 5))
        c.restore()
    c.restore()

def toon_meat(c, t, d, p, X):
    c.clear(C(CREAM))
    an = p.get('animals', [('RAT', None), ('FOX', None), ('MINK', None)])
    for i, (lab, at) in enumerate(an):
        ta = words_at(X, at, 0.1 + i * 0.35)
        if i == 0: ta = min(ta, 0.05)
        kk = pop(t, ta, 0.35)
        if kk <= 0: continue
        y = 250 + i * 270
        animal(c, lab.lower(), 440, y, 0.8 * kk, t)
        pill(c, lab, 120, y + 70, 38, INK, WHITE, sc=kk)
    a_at = words_at(X, p.get('add_at'), d * 0.4)
    if t > a_at:
        adds = [('GELATIN', '#F2E6B8'), ('NITRATES', '#DDEFFA'), ('RED COLORING', '#E0303A')]
        for i, (lab, col) in enumerate(adds):
            kk = pop(t, a_at + i * 0.25, 0.3)
            pill(c, lab, 960, 340 + i * 150, 40, col, INK if i < 2 else WHITE, sc=kk)
        ka = e_out(prog(t, a_at, 0.4))
        c.drawLine(700, 560, lerp(700, 790, ka), 560, paint(INK, 255, 'stroke', 10))
        c.drawLine(1130, 560, lerp(1130, 1240, ka), 560, paint(INK, 255, 'stroke', 10))
    r_at = words_at(X, p.get('roll_at'), d * 0.65)
    if t > r_at:
        meat_roll(c, 1560, 540, pop(t, r_at, 0.4), t)
        pill(c, '"MUTTON"', 1560, 800, 54, YEL, INK, sc=pop(t, r_at + 0.2))
        if p.get('stamp'): stamp(c, p['stamp'], 1560, 300, t, r_at + 0.6, 100, RED, -10)
    title_pill(c, t, p)

def toon_freezer(c, t, d, p, X):
    c.clear(C('#14202E'))
    k = pop(t, 0, 0.4)
    c.save(); c.translate(W / 2 - 260, 560); c.scale(k, k)
    rrect(c, -330, -300, 660, 600, 30, '#DDE6EE', shadow=(0, 20, 40, 160))
    c.drawRect(skia.Rect.MakeXYWH(-290, -260, 580, 520), paint('#AFC6D8'))
    for i in range(3):
        c.drawRoundRect(skia.Rect.MakeXYWH(-250 + i * 170, -60, 150, 260), 18, 18, paint('#B7564A'))
        c.drawRoundRect(skia.Rect.MakeXYWH(-250 + i * 170, -60, 150, 260), 18, 18, paint('#F2FAFF', 150, 'stroke', 8))
    rng = np.random.default_rng(1)
    for i in range(40):
        c.drawCircle(rng.uniform(-290, 290), rng.uniform(-260, 260), rng.uniform(2, 6), paint(WHITE, 200))
    c.restore()
    # year counter
    y0, y1 = p.get('years', (1975, 2015))
    ky = e_io(prog(t, words_at(X, p.get('y_at'), 0.5), max(0.8, d * 0.5)))
    yr = int(lerp(y0, y1, ky))
    text(c, str(yr), 1430, 520, font('anton', 220), '#9AD8FF', 'c', shadow=(0, 10, 18, 200))
    text(c, 'STILL FROZEN', 1430, 620, font('anton', 60), WHITE, 'c', a=255 * k)
    if p.get('stamp'):
        stamp(c, p['stamp'], 1430, 820, t, words_at(X, p.get('stamp_at'), d * 0.7), 100, RED, -8)
    title_pill(c, t, p)

# ------------------------------------------------------------------ THROAT / CHOKING
def toon_throat(c, t, d, p, X):
    """side-profile head + neck: food travels and lodges at the airway entrance"""
    food = p.get('food', 'mochi')
    c.clear(C(CREAM))
    k = pop(t, 0, 0.4)
    c.save(); c.translate(820, 520); c.scale(k * 1.05, k * 1.05)
    # head profile
    hp = P()
    hp.moveTo(-60, -330); hp.cubicTo(120, -360, 230, -260, 240, -140); hp.lineTo(290, -70); hp.lineTo(245, -40)
    hp.cubicTo(250, 10, 240, 60, 200, 80); hp.lineTo(120, 90); hp.lineTo(120, 420); hp.lineTo(-140, 420); hp.lineTo(-140, 120)
    hp.cubicTo(-260, 40, -250, -280, -60, -330); hp.close()
    c.drawPath(hp, paint('#F3C9A2'))
    c.drawPath(hp, paint('#C98F6A', 255, 'stroke', 6))
    # mouth cavity + tubes
    mouth = P(); mouth.moveTo(240, -30); mouth.cubicTo(150, -30, 60, -20, 20, 40)
    c.drawPath(mouth, paint('#C0505A', 255, 'stroke', 40))
    # airway (front, trachea) and food pipe (back, oesophagus)
    air = P(); air.moveTo(30, 60); air.lineTo(60, 420)
    eso = P(); eso.moveTo(-10, 60); eso.lineTo(-60, 420)
    c.drawPath(eso, paint('#D98A70', 255, 'stroke', 44))
    c.drawPath(air, paint('#A8D8F0', 255, 'stroke', 48))
    for i in range(7):
        yy = 120 + i * 45
        x = 30 + (yy - 60) / 360 * 30
        c.drawLine(x - 22, yy, x + 22, yy, paint('#6FA8C8', 255, 'stroke', 6))
    c.restore()
    pill(c, 'AIRWAY', 1010, 900, 34, '#3BA0FF', WHITE, sc=pop(t, 0.3))
    pill(c, 'FOOD PIPE', 660, 900, 34, '#D98A70', WHITE, sc=pop(t, 0.45))
    s_at = words_at(X, p.get('stuck_at'), d * 0.45)
    km = e_io(prog(t, s_at - 0.8, 0.8))
    # food item travels from lips to laryngeal inlet
    fx = lerp(1100, 860, km); fy = lerp(490, 590, km)
    if food == 'octopus':
        c.save(); c.translate(fx, fy)
        tp = P(); tp.moveTo(80, 0)
        for j in range(12):
            tp.lineTo(80 - j * 14, 8 * math.sin(t * 8 + j))
        c.drawPath(tp, paint('#B04A6A', 255, 'stroke', 26))
        for j in range(5): c.drawCircle(70 - j * 30, 14, 7, paint('#F0B8C8'))
        c.restore()
    else:
        col = '#FBF8F2' if food == 'mochi' else '#F2E6D0'
        c.save(); c.translate(fx, fy); c.rotate(math.sin(t * 2) * 4)
        if food == 'momo':
            mp = P(); mp.moveTo(-60, 30); mp.cubicTo(-70, -40, -10, -55, 0, -50); mp.cubicTo(10, -55, 70, -40, 60, 30); mp.close()
            c.drawPath(mp, paint(col)); c.drawPath(mp, paint('#C9B89A', 255, 'stroke', 5))
            for j in range(4): c.drawLine(-30 + j * 20, -40, -20 + j * 14, 10, paint('#C9B89A', 255, 'stroke', 4))
        else:
            c.drawOval(skia.Rect.MakeXYWH(-65, -40, 130, 80), paint(col)); c.drawOval(skia.Rect.MakeXYWH(-65, -40, 130, 80), paint('#D8D0C0', 255, 'stroke', 5))
        c.restore()
    if t > s_at:
        pulse = 0.5 + 0.5 * math.sin(t * 10)
        c.drawCircle(860, 590, 90, paint(RED, 90 + 80 * pulse, 'stroke', 12))
        pill(c, p.get('stuck_label', 'BLOCKS THE AIRWAY'), 1450, 330, 50, RED, WHITE, sc=pop(t, s_at + 0.2))
        arrow(c, 1380, 390, 940, 570, e_out(prog(t, s_at + 0.3, 0.4)), RED)
    if p.get('label'):
        pill(c, p['label'], 1450, 760, 42, YEL, INK, sc=pop(t, words_at(X, p.get('label_at'), 0.6)))
    title_pill(c, t, p)

# ------------------------------------------------------------------ LIVER FLUKE
def fish_icon(c, x, y, s, col='#8FA8B8', t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect.MakeXYWH(-150, -60, 260, 120), paint(col))
    tl = P(); tl.moveTo(100, 0); tl.lineTo(190, -60 + 10 * math.sin(t * 5)); tl.lineTo(190, 60 + 10 * math.sin(t * 5)); tl.close(); c.drawPath(tl, paint(col))
    c.drawCircle(-100, -15, 12, paint(WHITE)); c.drawCircle(-100, -15, 6, paint('#111'))
    c.restore()

def worm(c, x, y, s, t, ph=0.0, col='#E8D4A0'):
    c.save(); c.translate(x, y); c.scale(s, s)
    wp = P(); wp.moveTo(-40, 0)
    for j in range(9): wp.lineTo(-40 + j * 10, 6 * math.sin(t * 6 + ph + j * 0.8))
    c.drawPath(wp, paint(col, 255, 'stroke', 14))
    c.drawPath(wp, paint('#A88A50', 255, 'stroke', 3))
    c.restore()

def toon_fluke(c, t, d, p, X):
    mode = p.get('mode', 'cycle')
    c.clear(C(CREAM))
    k = pop(t, 0, 0.4)
    if mode == 'cycle':
        fish_icon(c, 380, 520, 1.2 * k, t=t)
        pill(c, 'RAW FISH', 380, 760, 42, YEL, INK, sc=k)
        w_at = words_at(X, p.get('w_at'), 0.8)
        kw = pop(t, w_at, 0.4)
        if kw > 0:
            c.drawCircle(960, 520, 190 * kw, paint(WHITE)); c.drawCircle(960, 520, 190 * kw, paint(INK, 255, 'stroke', 8))
            for i in range(3): worm(c, 960 + (i - 1) * 40, 480 + i * 40, 2.0 * kw, t, ph=i)
            pill(c, 'LIVER FLUKE', 960, 790, 42, RED, WHITE, sc=kw)
            text(c, 'REAL SIZE: ABOUT 1 CM', 960, 860, font('anton', 30), '#8A8A8A', 'c', a=255 * clamp(kw))
            c.drawLine(560, 520, lerp(560, 740, e_out(prog(t, w_at, 0.3))), 520, paint(INK, 255, 'stroke', 8))
        l_at = words_at(X, p.get('l_at'), d * 0.6)
        kl = pop(t, l_at, 0.4)
        if kl > 0:
            c.drawLine(1180, 520, lerp(1180, 1330, e_out(prog(t, l_at, 0.3))), 520, paint(INK, 255, 'stroke', 8))
            liver(c, 1580, 520, 0.8 * kl, t)
            pill(c, 'BILE DUCTS', 1580, 790, 42, INK, WHITE, sc=kl)
    else:  # 'duct': worms living in ducts for years, inflammation grows into a tumour
        liver(c, 860, 540, 1.6 * k, t, worms=True)
        y_at = words_at(X, p.get('y_at'), 0.6)
        ky = clamp((t - y_at) / max(0.8, d - y_at - 0.3))
        yrs = int(lerp(1, 20, ky)) if t > y_at else 0
        if t > y_at:
            pill(c, f'{yrs} YEARS', 1560, 240, 56, INK, WHITE, sc=pop(t, y_at))
        i_at = words_at(X, p.get('i_at'), d * 0.4)
        if t > i_at:
            ki = e_out(prog(t, i_at, 1.2))
            pulse = 0.85 + 0.15 * math.sin(t * 5)
            c.drawCircle(820, 520, 140 * ki * pulse, paint('#E0302A', 110, blur=30))
            pill(c, 'INFLAMMATION', 1560, 420, 46, '#E07A1A', WHITE, sc=pop(t, i_at))
        c_at = words_at(X, p.get('c_at'), d * 0.75)
        if t > c_at:
            kc = pop(t, c_at, 0.4)
            c.drawCircle(820, 520, 70 * kc, paint('#7A1010'))
            pill(c, 'CANCER', 1560, 600, 64, RED, WHITE, sc=kc)
            arrow(c, 1460, 640, 900, 560, e_out(prog(t, c_at + 0.2, 0.4)), RED)
    title_pill(c, t, p)

def liver(c, x, y, s, t, worms=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    lp = P()
    lp.moveTo(-260, -60); lp.cubicTo(-200, -190, 120, -200, 250, -120); lp.cubicTo(300, -80, 260, 10, 160, 60)
    lp.cubicTo(40, 130, -160, 150, -240, 60); lp.cubicTo(-280, 20, -280, -20, -260, -60); lp.close()
    c.drawPath(lp, paint('#8E3A2E'))
    c.drawPath(lp, paint('#5A1E16', 255, 'stroke', 6))
    # ducts
    dp = P(); dp.moveTo(-200, -40); dp.cubicTo(-100, 0, -30, 20, 20, 60); dp.moveTo(150, -100); dp.cubicTo(80, -40, 40, 20, 20, 60); dp.lineTo(10, 180)
    c.drawPath(dp, paint('#6FBF4A', 255, 'stroke', 16))
    if worms:
        for i in range(4):
            u = (t * 0.08 + i / 4) % 1
            worm(c, lerp(-170, 0, u), lerp(-30, 50, u), 0.6, t, ph=i, col='#F2E2B0')
    c.restore()

# ------------------------------------------------------------------ TV DEMO (eat it on TV)
def toon_tvdish(c, t, d, p, X):
    c.clear(C('#2B2440'))
    c.drawRect(skia.Rect.MakeXYWH(0, 840, W, 240), paint('#3E3358'))
    k = pop(t, 0, 0.4)
    c.save(); c.translate(W / 2, 470); c.scale(k, k)
    rrect(c, -520, -330, 1040, 660, 40, '#1A1A1E', shadow=(0, 20, 40, 160))
    c.drawRect(skia.Rect.MakeXYWH(-470, -280, 940, 560), paint('#7FB6E8'))
    c.save(); c.clipRect(skia.Rect.MakeXYWH(-470, -280, 940, 560))
    c.drawRect(skia.Rect.MakeXYWH(-470, 120, 940, 200), paint('#8A5A3A'))
    person(c, -60, -110, 0.85, dress='#2B3A55', skin='#E2B48A', hair='#1A1A1A')
    # plate of ceviche
    c.drawOval(skia.Rect.MakeXYWH(-250, 110, 300, 70), paint(WHITE))
    for i in range(7):
        c.drawCircle(-170 + i * 24, 135 + (i % 2) * 8, 16, paint('#F4E6DC' if i % 3 else '#7FBF4A'))
    # fork bobbing to mouth
    fb = (math.sin(t * 2.2) + 1) / 2
    c.drawLine(-120, lerp(130, -40, fb), -40, lerp(130, -110, fb), paint('#CFCFD6', 255, 'stroke', 10))
    c.restore()
    c.drawCircle(-500, -300, 0, paint(RED))
    rrect(c, 300, -260, 150, 50, 8, RED)
    text(c, 'LIVE', 375, -222, font('anton', 38), WHITE, 'c')
    c.restore()
    kb = pop(t, words_at(X, p.get('safe_at'), d * 0.5), 0.35)
    if kb > 0:
        c.save(); c.translate(1380, 230); c.scale(kb, kb)
        rrect(c, -220, -70, 440, 140, 30, WHITE, shadow=(0, 8, 16, 140))
        bp = P(); bp.moveTo(-120, 60); bp.lineTo(-180, 130); bp.lineTo(-60, 60); bp.close(); c.drawPath(bp, paint(WHITE))
        text_mid(c, p.get('say', '"IT\'S SAFE!"'), 0, 0, font('anton', 64), INK, 'c')
        c.restore()
    if p.get('label'):
        pill(c, p['label'], W / 2, 970, 44, YEL, INK, sc=pop(t, words_at(X, p.get('label_at'), 0.5)))

# ------------------------------------------------------------------ DEHYDRATION GAUGE
def toon_dehyd(c, t, d, p, X):
    radial_bg(c, '#1E2A38', '#0B0F16')
    k = pop(t, 0, 0.4)
    lv = 1 - 0.8 * e_io(prog(t, 0.5, max(1.0, d * 0.7)))
    c.save(); c.translate(700, 560); c.scale(k, k)
    dp = P(); dp.moveTo(0, -330); dp.cubicTo(200, -80, 240, 120, 0, 280); dp.cubicTo(-240, 120, -200, -80, 0, -330); dp.close()
    c.drawPath(dp, paint('#2A3A50'))
    c.save(); c.clipPath(dp)
    top = lerp(280, -330, lv)
    c.drawRect(skia.Rect.MakeXYWH(-260, top + 8 * math.sin(t * 3), 520, 700), paint('#3BA0FF' if lv > 0.4 else '#E0503A'))
    c.restore()
    c.drawPath(dp, paint(WHITE, 255, 'stroke', 8))
    c.restore()
    text(c, f'{int(lv * 100)}%', 700, 600, font('anton', 140), WHITE, 'c', shadow=(0, 6, 12, 200))
    hrs = lerp(0, p.get('hours', 12), clamp(t / max(d, 0.1)))
    text(c, f'{int(hrs)} HOURS', 1360, 480, font('anton', 150), YEL, 'c', shadow=(0, 8, 16, 200))
    pill(c, 'SEVERE DEHYDRATION', 1360, 640, 46, RED, WHITE, sc=pop(t, words_at(X, p.get('d_at'), 0.8)))
