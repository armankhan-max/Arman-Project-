"""flat cartoon explainers for 'The Most Controversial GTA Missions Ever Released'.
Same flat style as toons.py: cream / dark backgrounds, chunky shapes, pills, stamps, word-synced pops."""
import skia, math, numpy as np
from core import *
from scenes import words_at, bg_fill, draw_captions, draw_x, draw_check, overlays

OUT = '#2B2323'
SKIN = '#E8B38E'
STEEL = '#9AA3AD'

def P(): return skia.Path()

def at(X, p, key, default):
    return words_at(X, p.get(key), default)

def title_pill(c, t, p, dark=False):
    if p.get('title'):
        pill(c, p['title'], W / 2, 92, 44, YEL if not p.get('title_red') else RED, INK if not p.get('title_red') else WHITE, sc=pop(t, 0.0))

def bgk(c, t, d, p, X, default='cream'):
    bg_fill(c, t, d, p.get('bg', default), X)

# ------------------------------------------------------------------ generic game case (our own design, no real cover art)
def game_case(c, x, y, s, title1, title2, col='#1C1C22', accent=RED, t=0.0, rot=0.0, art='city'):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    w, h = 420, 560
    c.drawRect(skia.Rect.MakeXYWH(-w / 2 + 10, -h / 2 + 24, w, h), paint('#000000', 150, blur=24))
    rrect(c, -w / 2, -h / 2, w, h, 14, col)
    # spine shine
    rrect(c, -w / 2, -h / 2, 26, h, 8, '#FFFFFF', 30)
    # art window
    c.save(); c.clipRect(skia.Rect.MakeXYWH(-w / 2 + 40, -h / 2 + 150, w - 70, h - 190))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), paint(accent))
    rng = np.random.default_rng(len(title1) + len(title2))
    if art == 'city':
        for i in range(12):
            bw = rng.uniform(26, 60); bh = rng.uniform(80, 300)
            bx = -w / 2 + 40 + i * 34
            c.drawRect(skia.Rect.MakeXYWH(bx, h / 2 - 40 - bh, bw, bh), paint('#141414', 235))
            for wy in range(int(bh // 26)):
                if rng.random() < 0.45:
                    c.drawRect(skia.Rect.MakeXYWH(bx + 8, h / 2 - 40 - bh + 12 + wy * 26, 8, 10), paint(YEL, 200))
        c.drawCircle(80, -40, 70, paint('#FFFFFF', 60))
    elif art == 'palm':
        c.drawCircle(0, 40, 120, paint('#FFB347', 230))
        for k in range(5):
            c.drawRect(skia.Rect.MakeXYWH(-w / 2 + 40, 60 + k * 26, w, 10), paint(accent))
        tr = P(); tr.moveTo(-60, h / 2); tr.quadTo(-80, 20, -40, -70); c.drawPath(tr, paint('#141414', 255, 'stroke', 16))
        for a in range(6):
            ang = math.radians(-160 + a * 32)
            lp = P(); lp.moveTo(-40, -70); lp.quadTo(-40 + 70 * math.cos(ang + 0.3), -70 + 70 * math.sin(ang + 0.3) - 20, -40 + 120 * math.cos(ang), -70 + 120 * math.sin(ang))
            c.drawPath(lp, paint('#141414', 255, 'stroke', 14))
    c.restore()
    ft = font('anton', 54)
    text(c, title1, 0, -h / 2 + 78, ft, WHITE, 'c')
    f2 = font('anton', 44)
    text(c, title2, 0, -h / 2 + 128, f2, YEL, 'c')
    c.restore()

def toon_gamebox(c, t, d, p, X):
    """generic game case that pops in, optional disc slides out, optional stamp"""
    bgk(c, t, d, p, X, 'gridglow')
    k = prog(t, 0.0, 0.45)
    sc = lerp(0.6, 1.0, e_back(k, 1.5)) * (1 + 0.05 * t / max(d, .1))
    bob = math.sin(t * 1.6) * 8
    cx = p.get('x', W / 2)
    if p.get('disc'):
        kd = e_out(prog(t, at(X, p, 'disc_at', 0.4), 0.5))
        dx = cx + 180 * kd
        c.save(); c.translate(dx, H / 2 + 30 + bob); c.rotate(t * 90)
        c.drawCircle(0, 0, 230, paint('#D8DCE2'))
        p2 = skia.Paint(AntiAlias=True)
        p2.setShader(skia.GradientShader.MakeSweep(0, 0, [C('#FF6B6B', 140), C('#6BCBFF', 140), C('#B6FF6B', 140), C('#FF6B6B', 140)]))
        c.drawCircle(0, 0, 228, p2)
        c.drawCircle(0, 0, 70, paint('#EEF0F3')); c.drawCircle(0, 0, 26, paint('#2A2A2A'))
        c.restore()
        cx -= 120 * kd
    game_case(c, cx, H / 2 + 30 + bob, sc, p.get('t1', 'GRAND THEFT AUTO'), p.get('t2', ''), accent=p.get('accent', RED), art=p.get('art', 'city'), rot=p.get('rot', -3))
    if p.get('year'):
        pill(c, p['year'], cx, H / 2 + 360, 40, INK, WHITE, sc=pop(t, at(X, p, 'year_at', 0.4)))
    overlays(c, t, d, p, X)
    if p.get('cap'): draw_captions(c, t, X.words)

# ------------------------------------------------------------------ tools menu
def icon_pliers(c, s):
    pp = paint('#5A6470', 255, 'stroke', 22 * s)
    a = P(); a.moveTo(-70 * s, 90 * s); a.quadTo(-20 * s, 20 * s, 10 * s, -20 * s); a.lineTo(40 * s, -90 * s)
    b = P(); b.moveTo(70 * s, 90 * s); b.quadTo(20 * s, 20 * s, -10 * s, -20 * s); b.lineTo(-40 * s, -90 * s)
    c.drawPath(a, paint(RED, 255, 'stroke', 30 * s)); c.drawPath(b, paint(RED, 255, 'stroke', 30 * s))
    a2 = P(); a2.moveTo(10 * s, -20 * s); a2.lineTo(40 * s, -90 * s); c.drawPath(a2, pp)
    b2 = P(); b2.moveTo(-10 * s, -20 * s); b2.lineTo(-40 * s, -90 * s); c.drawPath(b2, pp)
    c.drawCircle(0, -18 * s, 12 * s, paint('#2A2A2A'))

def icon_battery(c, s):
    rrect(c, -90 * s, -55 * s, 180 * s, 120 * s, 10 * s, '#2E2E33')
    rrect(c, -60 * s, -75 * s, 30 * s, 22 * s, 4 * s, RED); rrect(c, 30 * s, -75 * s, 30 * s, 22 * s, 4 * s, '#555')
    text_mid(c, '+', -45 * s, -10 * s, font('anton', 50 * s), RED, 'c'); text_mid(c, '−', 45 * s, -10 * s, font('anton', 50 * s), WHITE, 'c')
    zz = P(); zz.moveTo(-10 * s, 10 * s); zz.lineTo(15 * s, 10 * s); zz.lineTo(-5 * s, 50 * s); zz.lineTo(25 * s, 20 * s); zz.lineTo(0, 20 * s); zz.lineTo(15 * s, -10 * s); zz.close()
    c.drawPath(zz, paint(YEL))

def icon_wrench(c, s):
    c.save(); c.rotate(-40)
    rrect(c, -18 * s, -20 * s, 36 * s, 150 * s, 16 * s, '#7D8794')
    c.drawCircle(0, -50 * s, 50 * s, paint('#7D8794'))
    c.drawRect(skia.Rect.MakeXYWH(-16 * s, -110 * s, 32 * s, 60 * s), paint(CREAM))
    c.restore()

def icon_bucket(c, s):
    pth = P(); pth.moveTo(-80 * s, -60 * s); pth.lineTo(80 * s, -60 * s); pth.lineTo(60 * s, 80 * s); pth.lineTo(-60 * s, 80 * s); pth.close()
    c.drawPath(pth, paint('#4F86C6'))
    c.drawOval(skia.Rect.MakeXYWH(-80 * s, -75 * s, 160 * s, 30 * s), paint('#9FD3FF'))
    arc = P(); arc.addArc(skia.Rect.MakeXYWH(-80 * s, -150 * s, 160 * s, 160 * s), 200, 140)
    c.drawPath(arc, paint('#33373D', 255, 'stroke', 8 * s))

ICONS = {'pliers': icon_pliers, 'battery': icon_battery, 'wrench': icon_wrench, 'bucket': icon_bucket}

def toon_menu(c, t, d, p, X):
    bgk(c, t, d, p, X, 'cream')
    title_pill(c, t, p)
    items = p.get('items', [('pliers', 'PLIERS', 'pliers'), ('battery', 'CAR BATTERY', 'battery'), ('wrench', 'WRENCH', 'wrench'), ('bucket', 'WATER', 'bucket')])
    n = len(items)
    gap = 400
    xs = [W / 2 + (i - (n - 1) / 2) * gap for i in range(n)]
    sel = None
    if p.get('cycle_at') is not None:
        ct = at(X, p, 'cycle_at', 0.5)
        if t >= ct: sel = int((t - ct) / 0.38) % n
    for i, (ic, lab, key) in enumerate(items):
        ta = words_at(X, key, 0.15 + i * 0.4)
        if i == 0: ta = min(ta, 0.3)
        k = pop(t, ta, 0.32)
        if k <= 0: continue
        cy = H / 2 + 10
        c.save(); c.translate(xs[i], cy); c.scale(k, k)
        on = sel == i
        rrect(c, -165, -190, 330, 380, 22, RED if on else WHITE, shadow=(0, 12, 22, 120))
        rrect(c, -150, -175, 300, 250, 16, '#F3EBDD' if not on else '#C9271F')
        c.save(); c.translate(0, -50); ICONS[ic](c, 1.0); c.restore()
        text_mid(c, lab, 0, 130, font('anton', 46), WHITE if on else INK, 'c')
        c.restore()
    if p.get('note'):
        overlays(c, t, d, {k_: v for k_, v in p.items() if k_.startswith('note')}, X)

# ------------------------------------------------------------------ controller (button by button)
def controller(c, x, y, s, t, press=None):
    c.save(); c.translate(x, y); c.scale(s, s)
    body = P()
    body.moveTo(-300, -60); body.cubicTo(-300, -140, -180, -150, -120, -120); body.lineTo(120, -120)
    body.cubicTo(180, -150, 300, -140, 300, -60); body.cubicTo(330, 120, 300, 200, 230, 190)
    body.cubicTo(170, 185, 150, 90, 100, 80); body.lineTo(-100, 80); body.cubicTo(-150, 90, -170, 185, -230, 190)
    body.cubicTo(-300, 200, -330, 120, -300, -60); body.close()
    c.drawPath(body, paint('#000000', 120, blur=20))
    c.drawPath(body, paint('#2B2D33'))
    # dpad
    rrect(c, -230, -50, 100, 34, 6, '#555A63'); rrect(c, -197, -84, 34, 100, 6, '#555A63')
    cols = ['#3DBE5A', '#E5322B', '#4F86C6', '#FFC72C']
    pos = [(180, 20), (230, -30), (130, -30), (180, -80)]
    for i, ((bx, by), col) in enumerate(zip(pos, cols)):
        on = press == i
        c.drawCircle(bx, by, 30 if not on else 26, paint(col if on else '#3A3D44'))
        c.drawCircle(bx, by, 30, paint(col, 255, 'stroke', 5))
        if on: c.drawCircle(bx, by, 52, paint(col, 90, blur=10))
    c.drawCircle(-70, 50, 40, paint('#1A1B1F')); c.drawCircle(70, 50, 40, paint('#1A1B1F'))
    c.restore()

def toon_controller(c, t, d, p, X):
    bgk(c, t, d, p, X, 'dark')
    title_pill(c, t, p)
    k = pop(t, 0.0, 0.4)
    press = int(t / 0.22) % 4 if t > at(X, p, 'press_at', 0.5) else None
    shake = math.sin(t * 60) * 4 if press is not None else 0
    controller(c, W / 2 + shake, H / 2 + 60, 1.45 * k, t, press)
    for i, (s_, key) in enumerate(p.get('words', [])):
        ta = words_at(X, key, 0.6 + i * 0.5)
        pill(c, s_, W / 2 + (i - (len(p['words']) - 1) / 2) * 520, 200, 48, RED if i == len(p['words']) - 1 else WHITE, WHITE if i == len(p['words']) - 1 else INK, sc=pop(t, ta))
    overlays(c, t, d, p, X)

# ------------------------------------------------------------------ man tied to chair (silhouette under a lamp)
def toon_chair(c, t, d, p, X):
    radial_bg(c, '#2E2424', '#0A0808')
    # lamp cone
    sw = 1 + 0.02 * math.sin(t * 2.0)
    cone = P(); cone.moveTo(W / 2 - 40, 120); cone.lineTo(W / 2 + 40, 120); cone.lineTo(W / 2 + 420 * sw, H - 60); cone.lineTo(W / 2 - 420 * sw, H - 60); cone.close()
    c.drawPath(cone, paint('#FFE7A8', 46))
    c.drawLine(W / 2, 0, W / 2, 110, paint('#444', 255, 'stroke', 6))
    pth = P(); pth.moveTo(W / 2 - 60, 150); pth.lineTo(W / 2 + 60, 150); pth.lineTo(W / 2 + 30, 105); pth.lineTo(W / 2 - 30, 105); pth.close()
    c.drawPath(pth, paint('#3A3A3A')); c.drawCircle(W / 2, 152, 18, paint('#FFF3C4'))
    c.drawOval(skia.Rect.MakeXYWH(W / 2 - 330, H - 120, 660, 70), paint('#000000', 160, blur=14))
    k = pop(t, 0.0, 0.4)
    c.save(); c.translate(W / 2, H - 60); c.scale(k * 1.25, k * 1.25)
    # chair
    col = '#141010'
    rrect(c, -150, -520, 40, 460, 10, col); rrect(c, 110, -520, 40, 460, 10, col)
    rrect(c, -170, -250, 340, 40, 10, col)
    rrect(c, -150, -210, 22, 210, 6, col); rrect(c, 128, -210, 22, 210, 6, col)
    # person
    bob = math.sin(t * 2.4) * 4
    rrect(c, -105, -520 + bob, 210, 290, 60, '#231B1B')
    c.drawCircle(0, -590 + bob, 80, paint('#231B1B'))
    rrect(c, -100, -250, 70, 220, 30, '#231B1B'); rrect(c, 30, -250, 70, 220, 30, '#231B1B')
    # ropes
    for yy in (-440, -360):
        c.drawLine(-160, yy + bob, 160, yy + 14 + bob, paint('#C9A86A', 255, 'stroke', 12))
    c.restore()
    if p.get('bubble'):
        ta = at(X, p, 'bubble_at', 0.6)
        kb = pop(t, ta, 0.3)
        if kb > 0:
            c.save(); c.translate(W / 2 + 430, 300); c.scale(kb, kb)
            f = font('anton', 52)
            lines = p['bubble'].split('\n')
            ww = max(f.measureText(l) for l in lines) + 70; hh = 70 * len(lines) + 40
            rrect(c, -ww / 2, -hh / 2, ww, hh, 30, WHITE, shadow=(0, 10, 20, 150))
            tail = P(); tail.moveTo(-ww / 2 + 60, hh / 2 - 4); tail.lineTo(-ww / 2 - 10, hh / 2 + 70); tail.lineTo(-ww / 2 + 130, hh / 2 - 4); tail.close()
            c.drawPath(tail, paint(WHITE))
            for i, l in enumerate(lines):
                text_mid(c, l, 0, -hh / 2 + 55 + i * 70, f, INK, 'c')
            c.restore()
    if p.get('q'):
        kq = pop(t, at(X, p, 'q_at', 0.5), 0.3)
        c.save(); c.translate(W / 2 - 420, 330); c.scale(kq, kq); c.rotate(-8)
        text(c, p['q'], 0, 0, font('anton', 120), RED, 'c', shadow=(0, 8, 16, 180))
        c.restore()
    overlays(c, t, d, p, X)

# ------------------------------------------------------------------ heart monitor: flatline, then adrenaline
def toon_heart(c, t, d, p, X):
    radial_bg(c, '#4E1414', '#170606')
    flat_t = at(X, p, 'flat_at', d * 0.3)
    back_t = at(X, p, 'back_at', d * 0.65)
    x0, x1, yb = 160, W - 160, H / 2 + 40
    speed = 520
    pts = []
    def ecg(u):
        ph = u % 1.0
        if ph < 0.42: return 0
        if ph < 0.47: return -(ph - 0.42) / 0.05 * 60
        if ph < 0.52: return -60 + (ph - 0.47) / 0.05 * 330
        if ph < 0.57: return 270 - (ph - 0.52) / 0.05 * 330
        if ph < 0.62: return -60 + (ph - 0.57) / 0.05 * 60
        return 0
    T0 = 2.2  # trace already running when the shot starts
    head = x0 + ((t + T0) * speed) % (x1 - x0)
    for xi in range(int(x0), int(x1), 4):
        dist = (head - xi) % (x1 - x0)
        tt = t + T0 - dist / speed
        if tt < 0: continue
        tl = tt - T0
        amp = 1.0 if (tl < flat_t or tl > back_t) else 0.0
        y = yb - ecg(tt * 1.3) * amp * 0.9
        pts.append((xi, y, dist))
    col = RED if not (flat_t <= t <= back_t) else '#FF4040'
    col2 = GREEN if t > back_t else col
    for a, b in zip(pts, pts[1:]):
        if b[0] - a[0] > 8: continue
        fade = clamp(1 - a[2] / (x1 - x0))
        c.drawLine(a[0], a[1], b[0], b[1], paint(col2, 255 * fade ** 0.6, 'stroke', 6))
    c.drawCircle(head, yb, 9, paint(WHITE))
    # bpm box
    bpm = 0 if flat_t <= t <= back_t else (92 + int(6 * math.sin(t * 3)) if t > back_t else 88)
    rrect(c, W - 330, 60, 250, 110, 12, '#000000', 180)
    text(c, 'BPM', W - 300, 105, font('inter', 26, 700), '#AAAAAA', 'l')
    text(c, str(bpm), W - 110, 150, font('anton', 80), GREEN if bpm else RED, 'r')
    if flat_t <= t <= back_t:
        pill(c, p.get('flat_lab', 'HEART STOPS'), W / 2, H - 170, 48, RED, WHITE, sc=pop(t, flat_t + 0.1))
    if t > back_t:
        ks = pop(t, back_t - 0.1, 0.35)
        c.save(); c.translate(W / 2 - 520, 250); c.rotate(-30); c.scale(ks, ks)
        rrect(c, -40, -150, 80, 260, 14, '#E8F1F8'); rrect(c, -40, -40, 80, 150, 10, '#FFE066')
        rrect(c, -12, 110, 24, 90, 4, '#BFC6CE'); rrect(c, -60, -175, 120, 30, 8, '#7D8794')
        c.restore()
        pill(c, p.get('back_lab', 'ADRENALINE'), W / 2, H - 170, 48, GREEN, WHITE, sc=pop(t, back_t))
        if p.get('after'):
            pill(c, p['after'], W / 2, H - 90, 36, YEL, INK, sc=pop(t, at(X, p, 'after_at', back_t + 0.6)))
    title_pill(c, t, p)

# ------------------------------------------------------------------ hidden code / locked folder
def toon_code(c, t, d, p, X):
    c.clear(C('#0E1117'))
    rng = np.random.default_rng(7)
    fm = font('mono', 26)
    scroll = t * 60
    for i in range(40):
        y = 80 + i * 36 - (scroll % 36)
        rr = np.random.default_rng(abs(i + int(scroll // 36)))
        s_ = ' '.join(f'{rr.integers(0, 256):02X}' for _ in range(22))
        text(c, s_, 60, y, fm, '#2E5D3A', 'l', a=160)
    # window
    k = pop(t, 0.0, 0.35)
    c.save(); c.translate(W / 2, H / 2 + 20); c.scale(k, k)
    rrect(c, -560, -320, 1120, 640, 16, '#1A1F29', shadow=(0, 20, 40, 200))
    rrect(c, -560, -320, 1120, 60, 16, '#252B37')
    for i, col in enumerate(['#FF5F56', '#FFBD2E', '#27C93F']):
        c.drawCircle(-520 + i * 36, -290, 11, paint(col))
    text(c, p.get('path', 'GAME FILES'), 0, -280, font('inter', 26, 600), '#9AA3AD', 'c')
    files = p.get('files', ['audio', 'models', 'textures', 'scripts', 'missions'])
    for i, fn in enumerate(files):
        y = -200 + i * 70
        fa = 0.15 + i * 0.12
        if t < fa: continue
        a = clamp((t - fa) / 0.2)
        rrect(c, -500, y, 44, 34, 5, '#E3B341', a * 255)
        text(c, fn, -430, y + 28, font('mono', 32), '#C9D1D9', 'l', a=255 * a)
    # hidden locked folder
    lt = at(X, p, 'lock_at', 0.8)
    kl = pop(t, lt, 0.35)
    if kl > 0:
        c.save(); c.translate(300, 40); c.scale(kl, kl)
        glow = 0.6 + 0.4 * math.sin(t * 5)
        c.drawCircle(0, 0, 200, paint(RED, 70 * glow, blur=40))
        rrect(c, -150, -100, 300, 210, 14, '#B88A1E'); rrect(c, -150, -130, 130, 50, 10, '#B88A1E'); rrect(c, -150, -80, 300, 190, 14, '#E3B341')
        ut = at(X, p, 'unlock_at', 99)
        ku = e_out(prog(t, ut, 0.4))
        # padlock
        c.save(); c.translate(0, 20)
        sh = P(); sh.addArc(skia.Rect.MakeXYWH(-45, -110 - 40 * ku, 90, 110), 180, 180)
        c.drawPath(sh, paint('#C9CED6', 255, 'stroke', 18))
        if ku > 0.01:
            pass
        rrect(c, -70, -55, 140, 110, 14, '#7D8794')
        c.drawCircle(0, -10, 14, paint('#2B2D33')); c.drawRect(skia.Rect.MakeXYWH(-6, -10, 12, 30), paint('#2B2D33'))
        c.restore()
        c.restore()
        pill(c, p.get('lock_lab', 'LOCKED AWAY'), 300 + W / 2, H / 2 + 220, 40, RED if ku < 0.5 else GREEN, WHITE, sc=pop(t, lt + 0.2))
    c.restore()
    title_pill(c, t, p)
    overlays(c, t, d, {k_: v for k_, v in p.items() if k_.startswith(('note', 'stamp'))}, X)

# ------------------------------------------------------------------ rating box (generic, not the real logo)
def rating_box(c, x, y, s, letter, word, age, col=WHITE):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -150, -210, 300, 420, 16, '#111111', shadow=(0, 14, 28, 170))
    rrect(c, -132, -192, 264, 300, 10, col)
    text_mid(c, letter, 0, -40, font('anton', 220), '#111111', 'c')
    text_mid(c, word, 0, 155, font('anton', 52), WHITE, 'c')
    c.restore()

def toon_rating(c, t, d, p, X):
    bgk(c, t, d, p, X, 'dark')
    title_pill(c, t, p)
    ka = pop(t, 0.0, 0.35)
    flip = at(X, p, 'flip_at', d * 0.5)
    kf = e_io(prog(t, flip, 0.35))
    rating_box(c, W / 2 - 400, H / 2 + 40, ka * 1.4, 'M', 'MATURE 17+', WHITE)
    if t >= flip:
        draw_x(c, W / 2 - 400, H / 2 + 40, 190, t, flip)
        arrow(c, W / 2 - 150, H / 2 + 40, W / 2 + 150, H / 2 + 40, e_out(prog(t, flip, 0.3)), YEL, sw=12, curve=-0.15)
        rating_box(c, W / 2 + 400, H / 2 + 40, 1.4 * pop(t, flip + 0.15, 0.35), 'AO', 'ADULTS ONLY', '#FFFFFF')
    if p.get('stamp'):
        stamp(c, p['stamp'], W / 2 + 400, H / 2 + 330, t, at(X, p, 'stamp_at', d * 0.8), 90, RED, -10)

# ------------------------------------------------------------------ store shelf, games disappear
def toon_shelf(c, t, d, p, X):
    bgk(c, t, d, p, X, 'cream')
    title_pill(c, t, p)
    # shelves
    for row in range(2):
        y = 430 + row * 330
        rrect(c, 160, y, W - 320, 26, 6, '#8C6A43')
        rrect(c, 160, y + 26, W - 320, 14, 4, '#6E5233')
    stores = p.get('stores', [])
    gone_keys = [s_[1] for s_ in stores]
    gone_times = [words_at(X, k_, d * (0.3 + 0.2 * i)) for i, k_ in enumerate(gone_keys)]
    cols = ['#1C1C22', '#2A1A40', '#14303A']
    for row in range(2):
        for j in range(9):
            x = 240 + j * 168
            y = 430 + row * 330
            grp = min(len(stores) - 1, j // 3) if stores else 0
            tg = gone_times[grp] if stores else 99
            kg = e_in(prog(t, tg + 0.05 * (j % 3) + row * 0.05, 0.35))
            if kg >= 1: continue
            kp = pop(t, 0.05 + 0.03 * (j + row * 9), 0.3)
            c.save(); c.translate(x, y - 132 - kg * 40); c.scale(1.2 * kp * (1 - kg * 0.3), 1.2 * kp * (1 - kg * 0.3))
            a = 255 * (1 - kg)
            rrect(c, -66, -110, 132, 220, 8, cols[(j + row) % 3], a)
            rrect(c, -50, -40, 100, 120, 4, RED, a * 0.9)
            text_mid(c, 'GTA', 0, -75, font('anton', 34), WHITE, 'c', a=a)
            c.restore()
    for i, (name, key) in enumerate(stores):
        x = 240 + (i * 3 + 1) * 168
        pill(c, name, x, 900, 40, INK, WHITE, sc=pop(t, gone_times[i] - 0.15))
    if p.get('stamp'):
        stamp(c, p['stamp'], W / 2, H / 2 + 20, t, at(X, p, 'stamp_at', d * 0.8), 150, RED, -10)

# ------------------------------------------------------------------ house at night, door closes, camera stays outside
def toon_house(c, t, d, p, X):
    lin_bg(c, '#0D1430', '#24204A')
    for i in range(40):
        rng = np.random.default_rng(i)
        x, y = rng.uniform(0, W), rng.uniform(0, 420)
        c.drawCircle(x, y, rng.uniform(1.5, 3.5), paint(WHITE, 120 + 100 * math.sin(t * 2 + i)))
    c.drawCircle(1600, 170, 70, paint('#FFF3C4', 230))
    c.drawRect(skia.Rect.MakeXYWH(0, 860, W, 220), paint('#141A2E'))
    k = pop(t, 0.0, 0.4)
    c.save(); c.translate(W / 2, 860); c.scale(k, k)
    rrect(c, -380, -420, 760, 420, 6, '#3B2E4A')
    roof = P(); roof.moveTo(-440, -410); roof.lineTo(0, -680); roof.lineTo(440, -410); roof.close()
    c.drawPath(roof, paint('#2A2036'))
    lit = 0.85 + 0.15 * math.sin(t * 3.1)
    for wx in (-260, 160):
        rrect(c, wx, -330, 110, 110, 6, '#FFD66B', 255 * lit)
        c.drawLine(wx + 55, -330, wx + 55, -220, paint('#3B2E4A', 255, 'stroke', 8))
    # door
    dt = at(X, p, 'door_at', d * 0.45)
    kd = e_io(prog(t, dt, 0.5))
    rrect(c, -80, -260, 160, 260, 6, '#FFD66B')
    c.save(); c.translate(-80, -260)
    c.scale(lerp(0.15, 1.0, kd), 1)
    rrect(c, 0, 0, 160, 260, 6, '#6B3E26')
    c.drawCircle(130, 140, 8, paint(YEL))
    c.restore()
    if kd < 0.6:
        # two silhouettes at door
        for sx in (-30, 40):
            c.drawCircle(sx, -200, 24, paint('#120D18')); rrect(c, sx - 26, -176, 52, 176, 20, '#120D18')
    c.restore()
    if p.get('bubble'):
        kb = pop(t, at(X, p, 'bubble_at', 0.5), 0.3)
        if kb > 0 and kd < 0.5:
            c.save(); c.translate(W / 2 + 260, 360); c.scale(kb, kb)
            f = font('anton', 56)
            ww = f.measureText(p['bubble']) + 70
            rrect(c, -ww / 2, -55, ww, 110, 34, WHITE, shadow=(0, 10, 20, 150))
            tl = P(); tl.moveTo(-ww / 2 + 50, 50); tl.lineTo(-ww / 2 - 10, 120); tl.lineTo(-ww / 2 + 120, 50); tl.close(); c.drawPath(tl, paint(WHITE))
            text_mid(c, p['bubble'], 0, 0, f, INK, 'c')
            c.restore()
    if kd > 0.9 and p.get('after'):
        pill(c, p['after'], W / 2, 140, 44, YEL, INK, sc=pop(t, dt + 0.5))
        # camera icon staying outside
        kc = pop(t, dt + 0.7, 0.3)
        c.save(); c.translate(W / 2 + 600, 700); c.scale(kc, kc)
        rrect(c, -90, -60, 180, 120, 18, '#222'); c.drawCircle(0, 0, 42, paint('#555')); c.drawCircle(0, 0, 26, paint('#88B4FF'))
        rrect(c, -60, -82, 60, 26, 6, '#222'); c.drawCircle(70, -40, 8, paint(RED, 255 * (0.5 + 0.5 * math.sin(t * 8))))
        c.restore()

# ------------------------------------------------------------------ police car repaint
def car_side(c, x, y, s, body, stripe=None, lights=False, t=0.0, taxi=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect.MakeXYWH(-330, 90, 660, 50), paint('#000000', 110, blur=14))
    shell = P(); shell.moveTo(-330, 60); shell.lineTo(-330, -10); shell.quadTo(-320, -40, -250, -50)
    shell.lineTo(-150, -60); shell.lineTo(-90, -140); shell.lineTo(120, -140); shell.lineTo(190, -60); shell.lineTo(300, -50)
    shell.quadTo(335, -40, 335, 0); shell.lineTo(335, 60); shell.close()
    c.drawPath(shell, paint(body))
    if stripe:
        c.drawRect(skia.Rect.MakeXYWH(-330, -5, 665, 30), paint(stripe))
    win = P(); win.moveTo(-130, -64); win.lineTo(-80, -125); win.lineTo(10, -125); win.lineTo(10, -64); win.close()
    c.drawPath(win, paint('#9ED0FF'))
    win2 = P(); win2.moveTo(30, -64); win2.lineTo(30, -125); win2.lineTo(110, -125); win2.lineTo(165, -64); win2.close()
    c.drawPath(win2, paint('#9ED0FF'))
    if lights:
        on = int(t * 6) % 2
        rrect(c, -50, -170, 50, 30, 6, '#E5322B' if on else '#6E1A17'); rrect(c, 0, -170, 50, 30, 6, '#2B7BE5' if not on else '#17336E')
        c.drawCircle(-25 if on else 25, -155, 60, paint('#E5322B' if on else '#2B7BE5', 70, blur=20))
    if taxi:
        rrect(c, -45, -178, 90, 38, 8, '#FFC72C'); text_mid(c, 'TAXI', 0, -159, font('anton', 26), INK, 'c')
    for wx in (-200, 200):
        c.drawCircle(wx, 60, 62, paint('#1A1A1A')); c.drawCircle(wx, 60, 28, paint('#9AA3AD'))
    c.restore()

def toon_policecar(c, t, d, p, X):
    bgk(c, t, d, p, X, 'cream')
    title_pill(c, t, p)
    rt = at(X, p, 'paint_at', d * 0.55)
    kr = e_io(prog(t, rt, 0.6))
    k = pop(t, 0.0, 0.4)
    x = W / 2 + math.sin(t * 1.2) * 10
    car_side(c, x, H / 2 + 80, 1.5 * k, '#F4F6FA', '#2B5BB8', True, t)
    if kr > 0:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(0, 0, W * kr + 1, H))
        car_side(c, x, H / 2 + 80, 1.5 * k, '#F4F6FA', None, True, t)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(0, H / 2 + 80 - 25, W, 200)); car_side(c, x, H / 2 + 80, 1.5 * k, '#141414', None, False, t); c.restore()
        c.restore()
        # paint roller sweeping
        rx = W * kr
        if kr < 1:
            rrect(c, rx - 20, 330, 40, 420, 12, '#E5322B'); c.drawLine(rx, 330, rx + 60, 250, paint('#555', 255, 'stroke', 10))
    pill(c, p.get('la', 'BLUE & WHITE'), W / 2 - 330, H - 140, 42, '#2B5BB8', WHITE, sc=pop(t, 0.3))
    if t > rt:
        pill(c, p.get('lb', 'REPAINTED'), W / 2 + 330, H - 140, 42, INK, WHITE, sc=pop(t, rt + 0.3))

# ------------------------------------------------------------------ taxi robbery (generic)
def wanted_stars(c, x, y, n, t, t0, total=5):
    for i in range(total):
        on = i < n and t >= t0 + i * 0.15
        k = pop(t, t0 + i * 0.15, 0.25) if on else 1
        c.save(); c.translate(x + i * 78, y); c.scale(k if on else 1, k if on else 1)
        c.drawPath(star_path(0, 0, 34, 15), paint(YEL if on else '#000000', 255 if on else 90))
        c.drawPath(star_path(0, 0, 34, 15), paint('#111111', 255, 'stroke', 5))
        c.restore()

def stick(c, x, y, s, col='#2B2323', pose=0.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawCircle(0, -150, 34, paint(col))
    rrect(c, -30, -115, 60, 120, 24, col)
    pp = paint(col, 255, 'stroke', 20)
    c.drawLine(-12, 0, -30 - pose * 20, 110, pp); c.drawLine(12, 0, 30 + pose * 20, 110, pp)
    c.drawLine(-26, -95, -70, -30 + pose * 40, pp); c.drawLine(26, -95, 70 + pose * 30, -60 - pose * 30, pp)
    c.restore()

def toon_taxi(c, t, d, p, X):
    mode = p.get('mode', 'steal')
    bgk(c, t, d, p, X, 'cream')
    title_pill(c, t, p)
    c.drawRect(skia.Rect.MakeXYWH(0, 760, W, 320), paint('#3B3B40'))
    for i in range(12):
        c.drawRect(skia.Rect.MakeXYWH(i * 200 - (t * 160) % 200 * (1 if mode == 'drive' else 0), 900, 110, 14), paint('#EDEDED'))
    k = pop(t, 0.0, 0.35)
    if mode == 'steal':
        t1 = words_at(X, p.get('a1', 'pull'), 0.4); t2 = words_at(X, p.get('a2', 'car'), 1.2); t3 = words_at(X, p.get('a3', 'money'), 2.0)
        drive = e_in(prog(t, t3 + 0.3, 1.2))
        car_side(c, W / 2 - 80 + drive * 1400, 700, 1.25 * k, '#FFC72C', '#111111', False, t, taxi=True)
        # driver pulled out
        kd = e_out(prog(t, t1, 0.5))
        if t > t1:
            stick(c, W / 2 - 330 - kd * 260, 760, 1.0, '#5A4A4A', pose=1, rot=-25 * kd)
            pill(c, 'DRIVER OUT', W / 2 - 600, 440, 38, WHITE, INK, sc=pop(t, t1 + 0.1))
        if t > t2 and drive < 0.05:
            stick(c, W / 2 - 300, 760, 1.0, '#141414', pose=0.5)
        if t > t2: pill(c, 'TAKE THE CAR', W / 2, 400, 38, WHITE, INK, sc=pop(t, t2))
        if t > t3:
            pill(c, 'TAKE THE MONEY', W / 2 + 520, 440, 38, GREEN, WHITE, sc=pop(t, t3))
            for i in range(6):
                kk = e_out(prog(t, t3 + i * 0.07, 0.5))
                x = W / 2 + 520 + (i - 2.5) * 50; y = 560 - kk * 60 + i * 6
                rrect(c, x - 40, y - 20, 80, 40, 6, '#3DBE5A', 255 * clamp(kk * 3)); text_mid(c, '$', x, y, font('anton', 30), WHITE, 'c', a=255 * clamp(kk * 3))
        if p.get('stars'):
            wanted_stars(c, W - 520, 120, p['stars'], t, words_at(X, p.get('stars_at'), 1.0))
    else:
        car_side(c, W / 2 + math.sin(t * 2) * 6, 700, 1.25 * k, '#FFC72C', '#111111', False, t, taxi=True)
        if p.get('stars'):
            wanted_stars(c, W / 2 - 160, 200, p['stars'], t, words_at(X, p.get('stars_at'), 0.6))
        if p.get('lab'):
            pill(c, p['lab'], W / 2, 330, 44, INK, WHITE, sc=pop(t, words_at(X, p.get('lab_at'), 0.5)))

# ------------------------------------------------------------------ drunk driving view (swaying)
def toon_drunk(c, t, d, p, X):
    sway = at(X, p, 'sway_at', 0.3)
    ks = e_out(prog(t, sway, 0.8))
    ang = math.sin(t * 1.7) * 7 * ks
    dx = math.sin(t * 1.1) * 90 * ks
    def scene(cc, off, alpha):
        cc.save(); cc.translate(W / 2 + dx + off, H / 2); cc.rotate(ang); cc.translate(-W / 2, -H / 2)
        lin_bg(cc, '#0B1026', '#1E1840') if alpha == 255 else None
        # road perspective
        road = P(); road.moveTo(W / 2 - 60, 430); road.lineTo(W / 2 + 60, 430); road.lineTo(W + 300, H + 200); road.lineTo(-300, H + 200); road.close()
        cc.drawPath(road, paint('#2E2E36', alpha))
        for i in range(8):
            z = ((t * 1.6 + i / 8) % 1)
            y = 430 + (H - 430) * z ** 2
            wdt = 6 + 40 * z ** 2; hh = 10 + 80 * z ** 2
            cc.drawRect(skia.Rect.MakeXYWH(W / 2 - wdt / 2, y, wdt, hh), paint(YEL, alpha))
        # city lights at horizon
        for i in range(30):
            rng = np.random.default_rng(i)
            x = rng.uniform(0, W); hgt = rng.uniform(60, 260)
            cc.drawRect(skia.Rect.MakeXYWH(x, 430 - hgt, rng.uniform(40, 90), hgt), paint('#14182C', alpha))
        cc.restore()
    lin_bg(c, '#0B1026', '#1E1840')
    scene(c, 0, 255)
    if ks > 0.05:
        c.saveLayer(None, skia.Paint(Alphaf=0.35 * ks))
        scene(c, 40 * ks, 255)
        c.restore()
    # dashboard + wheel
    c.drawRect(skia.Rect.MakeXYWH(0, H - 180, W, 180), paint('#0E0E12'))
    c.save(); c.translate(W / 2, H + 40); c.rotate(ang * 3)
    c.drawCircle(0, 0, 300, paint('#1C1C22', 255, 'stroke', 48))
    c.drawLine(-280, 0, 280, 0, paint('#1C1C22', 255, 'stroke', 40))
    c.restore()
    if p.get('taxi'):
        kt = pop(t, at(X, p, 'taxi_at', 0.5), 0.3)
        c.save(); c.translate(W / 2, 220); c.scale(kt, kt)
        rrect(c, -360, -70, 720, 140, 14, '#000000', 200)
        text_mid(c, 'TOO DRUNK TO DRIVE?', 0, -22, font('anton', 48), WHITE, 'c')
        text_mid(c, 'TAKE A TAXI', 0, 34, font('anton', 48), YEL, 'c')
        c.restore()
    if p.get('cops'):
        ct = at(X, p, 'cops_at', d * 0.6)
        if t > ct:
            on = int(t * 6) % 2
            c.drawRect(skia.Rect.MakeWH(W, H), paint('#E5322B' if on else '#2B7BE5', 50))
            wanted_stars(c, W - 480, 90, 2, t, ct)
    if p.get('lab'):
        pill(c, p['lab'], W / 2, 120 if not p.get('taxi') else H - 260, 44, RED, WHITE, sc=pop(t, at(X, p, 'lab_at', 0.4)))
    if p.get('cap'): draw_captions(c, t, X.words)

# ------------------------------------------------------------------ handheld dual-screen console with trading chart
def toon_handheld(c, t, d, p, X):
    bgk(c, t, d, p, X, 'cream')
    title_pill(c, t, p)
    k = pop(t, 0.0, 0.4)
    c.save(); c.translate(W / 2, H / 2 + 40); c.scale(k * 1.0, k * 1.0); c.rotate(math.sin(t * 1.2) * 1.5)
    # top half
    rrect(c, -360, -420, 720, 400, 40, '#D9DDE3', shadow=(0, 16, 30, 140))
    rrect(c, -300, -380, 600, 330, 12, '#101418')
    # hinge + bottom half
    rrect(c, -360, -10, 720, 400, 40, '#C9CED6', shadow=(0, 16, 30, 140))
    rrect(c, -240, 30, 480, 320, 12, '#101418')
    rrect(c, -330, 120, 60, 20, 4, '#555A63'); rrect(c, -310, 100, 20, 60, 4, '#555A63')
    for i, (bx, by) in enumerate([(300, 130), (330, 100), (270, 100), (300, 70)]):
        c.drawCircle(bx, by, 14, paint('#555A63'))
    mode = p.get('mode', 'chart')
    # top screen content
    c.save(); c.clipRect(skia.Rect.MakeXYWH(-300, -380, 600, 330))
    if mode == 'cute':
        for i, (lab, col) in enumerate([('PUPPIES', '#FFB3C7'), ('PUZZLES', '#A8E6CF'), ('BRAIN TRAINING', '#FFD3A5')]):
            ta = words_at(X, ['puppies', 'puzzles', 'brain'][i], 0.3 + 0.4 * i)
            kk = pop(t, ta, 0.3)
            if kk <= 0: continue
            c.save(); c.translate(0, -330 + i * 105); c.scale(kk, kk)
            rrect(c, -260, -40, 520, 84, 14, col); text_mid(c, lab, 0, 2, font('anton', 48), INK, 'c')
            c.restore()
    else:
        # price line
        n = 60
        kk = clamp(t / max(0.8, d * 0.7))
        m = max(2, int(n * kk))
        pts = []
        for i in range(m):
            v = 0.5 + 0.35 * math.sin(i * 0.35) * (1 if i < 30 else -1) + 0.08 * math.sin(i * 1.7)
            pts.append((-280 + 560 * i / (n - 1), -90 - 260 * v))
        path = P(); path.moveTo(*pts[0])
        for q in pts[1:]: path.lineTo(*q)
        c.drawPath(path, paint(GREEN if m < 30 else RED, 255, 'stroke', 7))
    c.restore()
    # bottom screen: buy / sell
    c.save(); c.clipRect(skia.Rect.MakeXYWH(-240, 30, 480, 320))
    if mode == 'chart':
        b_at = words_at(X, p.get('buy_at', 'buy'), 0.3); s_at = words_at(X, p.get('sell_at', 'sell'), 0.9)
        kb = pop(t, b_at, 0.3); ks = pop(t, s_at, 0.3)
        if kb > 0:
            c.save(); c.translate(-115, 190); c.scale(kb, kb); rrect(c, -95, -60, 190, 120, 14, GREEN); text_mid(c, 'BUY LOW', 0, 0, font('anton', 40), WHITE, 'c'); c.restore()
        if ks > 0:
            c.save(); c.translate(115, 190); c.scale(ks, ks); rrect(c, -95, -60, 190, 120, 14, RED); text_mid(c, 'SELL HIGH', 0, 0, font('anton', 40), WHITE, 'c'); c.restore()
    elif mode == 'email':
        ke = pop(t, words_at(X, p.get('mail_at', 'email'), 0.3), 0.3)
        c.save(); c.translate(0, 190); c.scale(ke, ke)
        rrect(c, -150, -90, 300, 180, 12, WHITE)
        env = P(); env.moveTo(-150, -90); env.lineTo(0, 20); env.lineTo(150, -90); c.drawPath(env, paint('#999', 255, 'stroke', 8))
        c.restore()
        if ke > 0.5:
            c.drawCircle(150, 80, 30, paint(RED)); text_mid(c, '1', 150, 80, font('anton', 36), WHITE, 'c')
    c.restore()
    c.restore()
    if mode == 'email':
        for i, (lab, key, col) in enumerate([('PRICES CRASH', 'crash', GREEN), ('PRICES SPIKE', 'spike', RED)]):
            pill(c, lab, [360, W - 360][i], H / 2 + 40, 44, col, WHITE, sc=pop(t, words_at(X, key, 1.0 + i * 0.5)))
    overlays(c, t, d, {k_: v for k_, v in p.items() if k_.startswith(('note', 'stamp', 'label'))}, X)

# ------------------------------------------------------------------ petition with signature counter
def toon_petition(c, t, d, p, X):
    bgk(c, t, d, p, X, 'dark')
    title_pill(c, t, p)
    k = pop(t, 0.0, 0.4)
    c.save(); c.translate(W / 2, H / 2 + 40); c.scale(k, k); c.rotate(-1.5)
    rrect(c, -520, -380, 1040, 760, 14, WHITE, shadow=(0, 20, 40, 170))
    rrect(c, -520, -380, 1040, 90, 14, RED)
    text_mid(c, p.get('head', 'PETITION'), -470, -335, font('anton', 52), WHITE, 'l')
    fl = font('inter', 30, 600)
    for i in range(6):
        c.drawLine(-460, -200 + i * 60, 460 - (i % 3) * 120, -200 + i * 60, paint('#DDDDDD', 255, 'stroke', 14))
    tgt = p.get('n', 40000)
    ct = at(X, p, 'count_at', 0.3)
    kc = e_out(prog(t, ct, p.get('count', 1.6)))
    val = int(tgt * kc)
    text(c, f'{val:,}', 0, 250, font('anton', 170), RED, 'c')
    text(c, 'SIGNATURES', 0, 320, font('anton', 48), INK, 'c')
    rrect(c, -460, 60, 920, 26, 13, '#EEEEEE'); rrect(c, -460, 60, 920 * kc, 26, 13, GREEN)
    c.restore()
    # flying signature cards
    for i in range(10):
        tt = (t * 1.3 + i * 0.13) % 1.0
        if t < ct: break
        x = lerp(-100 if i % 2 else W + 100, W / 2, e_out(tt)); y = lerp(200 + i * 70, H / 2 + 200, e_out(tt))
        a = 255 * (1 - tt)
        rrect(c, x - 40, y - 26, 80, 52, 6, '#FFFFFF', a)
        sg = P(); sg.moveTo(x - 28, y + 6); sg.cubicTo(x - 14, y - 16, x, y + 18, x + 26, y - 8)
        c.drawPath(sg, paint('#2B5BB8', a, 'stroke', 4))
    overlays(c, t, d, {k_: v for k_, v in p.items() if k_.startswith(('note', 'stamp'))}, X)

# ------------------------------------------------------------------ payphone with mission prompts
def toon_payphone(c, t, d, p, X):
    bgk(c, t, d, p, X, 'dark')
    title_pill(c, t, p)
    k = pop(t, 0.0, 0.4)
    ring = at(X, p, 'ring_at', 0.2)
    shake = math.sin(t * 70) * 6 if (t > ring and (t - ring) % 1.2 < 0.5) else 0
    c.save(); c.translate(560 + shake, H / 2 + 60); c.scale(k, k)
    rrect(c, -170, -380, 340, 760, 20, '#B8241E', shadow=(0, 18, 30, 170))
    rrect(c, -140, -350, 280, 70, 10, '#7A1612'); text_mid(c, 'PHONE', 0, -315, font('anton', 48), WHITE, 'c')
    rrect(c, -120, -250, 240, 420, 14, '#2B2D33')
    rrect(c, -95, -230, 70, 260, 30, '#111111')
    for r_ in range(4):
        for col in range(3):
            rrect(c, 10 + col * 36, -180 + r_ * 50, 28, 36, 6, '#9AA3AD')
    c.drawLine(-60, 30, -60, 200, paint('#111111', 255, 'stroke', 8))
    c.restore()
    if t > ring:
        for i in range(3):
            ph = ((t - ring) * 1.5 + i / 3) % 1
            c.drawArc(skia.Rect.MakeXYWH(560 - 120 - ph * 160, H / 2 - 360 - ph * 160, 240 + ph * 320, 240 + ph * 320), -70, 50, False, paint(YEL, 255 * (1 - ph), 'stroke', 8))
    for i, (s_, key) in enumerate(p.get('lines', [])):
        ta = words_at(X, key, 0.5 + i * 0.6)
        kk = pop(t, ta, 0.3)
        if kk <= 0: continue
        c.save(); c.translate(1260, 330 + i * 190); c.scale(kk, kk)
        f = font('anton', 60)
        ww = f.measureText(s_) + 80
        rrect(c, -ww / 2, -60, ww, 120, 20, WHITE, shadow=(0, 10, 20, 150))
        text_mid(c, s_, 0, 0, f, INK, 'c')
        c.restore()

# ------------------------------------------------------------------ top-down pixel city (1997 style, our own drawing)
def toon_pixelcity(c, t, d, p, X):
    c.clear(C('#2E6B35'))
    cell = 60
    z = 1 + 0.05 * t / max(d, .1)
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    rng = np.random.default_rng(3)
    for gx in range(0, W // cell + 1):
        for gy in range(0, H // cell + 1):
            road = (gx % 6 == 2) or (gy % 5 == 2)
            col = '#3A3A3A' if road else ['#7D7468', '#8E8070', '#6E665C', '#A39684'][int(rng.integers(0, 4))]
            c.drawRect(skia.Rect.MakeXYWH(gx * cell, gy * cell, cell - (0 if road else 3), cell - (0 if road else 3)), paint(col))
            if road and gx % 6 == 2 and gy % 2 == 0 and not gy % 5 == 2:
                c.drawRect(skia.Rect.MakeXYWH(gx * cell + 27, gy * cell + 10, 6, 40), paint('#D8D8D8'))
    # cars
    for i in range(10):
        lane_v = i % 2 == 0
        sp = 120 + i * 20
        if lane_v:
            x = (2 + 6 * (i % 3)) * cell + 10; y = ((t * sp + i * 300) % (H + 200)) - 100
            c.drawRect(skia.Rect.MakeXYWH(x, y, 36, 64), paint(['#E5322B', '#FFC72C', '#4F86C6', '#FFFFFF'][i % 4]))
        else:
            y = (2 + 5 * (i % 2)) * cell + 12; x = ((t * sp + i * 400) % (W + 200)) - 100
            c.drawRect(skia.Rect.MakeXYWH(x, y, 64, 36), paint(['#E5322B', '#FFC72C', '#4F86C6', '#FFFFFF'][i % 4]))
    # pedestrians
    for i in range(30):
        r2 = np.random.default_rng(100 + i)
        x = r2.uniform(0, W); y = r2.uniform(0, H)
        x += math.sin(t * 2 + i) * 20
        c.drawRect(skia.Rect.MakeXYWH(x, y, 10, 10), paint(['#FFE0B0', '#8B5A2B', '#222'][i % 3]))
    c.restore()
    c.drawImage(vignette_img(), 0, 0)
    if p.get('frenzy'):
        ft = at(X, p, 'frenzy_at', 0.3)
        kf = pop(t, ft, 0.3)
        c.save(); c.translate(W / 2, 170); c.scale(kf, kf)
        rrect(c, -330, -70, 660, 140, 14, '#000000', 210)
        text_mid(c, 'KILL FRENZY', 0, -18, font('anton', 64), RED, 'c')
        rem = max(0, 99 - int(max(0, t - ft) * 9))
        text_mid(c, f'0:{rem:02d}', 0, 40, font('mono', 40), YEL, 'c')
        c.restore()
    if p.get('label'):
        pill(c, p['label'], W / 2, H - 110, 40, YEL, INK, sc=pop(t, at(X, p, 'label_at', 0.4)))
    if p.get('top'):
        pill(c, p['top'], W / 2, 80, 40, WHITE, INK, sc=pop(t, 0.1))

# ------------------------------------------------------------------ gavel slam
def toon_gavel(c, t, d, p, X):
    bgk(c, t, d, p, X, 'navy')
    title_pill(c, t, p)
    st = at(X, p, 'slam_at', 0.6)
    k = pop(t, 0.0, 0.35)
    ang = 45 - 45 * e_in(prog(t, st - 0.2, 0.2))
    hit = t >= st
    shake = (1 - clamp((t - st) / 0.3)) * 14 * math.sin(t * 90) if hit else 0
    c.save(); c.translate(shake, 0)
    # block
    rrect(c, W / 2 - 160, 760, 320, 70, 10, '#6E4325'); rrect(c, W / 2 - 200, 820, 400, 40, 10, '#4E2F1A')
    c.save(); c.translate(W / 2 + 330, 700); c.rotate(ang); c.scale(k, k)
    rrect(c, -480, -24, 420, 48, 20, '#8B5A2B')
    rrect(c, -560, -95, 170, 190, 26, '#6E4325'); rrect(c, -570, -75, 190, 30, 8, '#C99A5E'); rrect(c, -570, 45, 190, 30, 8, '#C99A5E')
    c.restore()
    if hit:
        kk = e_out(prog(t, st, 0.35))
        for i in range(8):
            a = math.radians(-180 + i * 25)
            r0, r1 = 120, 120 + 140 * kk
            c.drawLine(W / 2 + r0 * math.cos(a), 770 + r0 * math.sin(a), W / 2 + r1 * math.cos(a), 770 + r1 * math.sin(a), paint(YEL, 255 * (1 - kk * 0.6), 'stroke', 10))
    c.restore()
    if p.get('text'):
        kt = pop(t, st, 0.3)
        c.save(); c.translate(W / 2, 330); c.scale(kt, kt)
        text(c, p['text'], 0, 40, font('anton', p.get('size', 150)), p.get('color', WHITE), 'c', stroke='#000', sw=10, shadow=(0, 10, 18, 200))
        c.restore()
    if p.get('sub'):
        pill(c, p['sub'], W / 2, 480, 40, YEL, INK, sc=pop(t, at(X, p, 'sub_at', st + 0.3)))

# ------------------------------------------------------------------ calendar flip
def toon_calendar(c, t, d, p, X):
    bgk(c, t, d, p, X, 'dark')
    title_pill(c, t, p)
    k = pop(t, 0.0, 0.4)
    c.save(); c.translate(W / 2, H / 2 + 50); c.scale(k, k); c.rotate(-2)
    rrect(c, -300, -330, 600, 640, 24, WHITE, shadow=(0, 20, 40, 180))
    rrect(c, -300, -330, 600, 170, 24, RED); c.drawRect(skia.Rect.MakeXYWH(-300, -200, 600, 40), paint(RED))
    for x in (-160, 160):
        rrect(c, x - 16, -370, 32, 90, 14, '#444')
    text_mid(c, p.get('month', 'SEPTEMBER'), 0, -245, font('anton', 90), WHITE, 'c')
    text_mid(c, p.get('day', '11'), 0, 70, font('anton', 300), INK, 'c')
    text_mid(c, p.get('year', '2001'), 0, 250, font('anton', 60), '#777', 'c')
    c.restore()
    if p.get('stamp'):
        stamp(c, p['stamp'], W / 2 + 330, H / 2 + 260, t, at(X, p, 'stamp_at', d * 0.6), 100, RED, -10)

# ------------------------------------------------------------------ pie (1 percent)
def toon_pie(c, t, d, p, X):
    bgk(c, t, d, p, X, 'cream')
    title_pill(c, t, p)
    pct = p.get('pct', 1.0)
    k = pop(t, 0.0, 0.4)
    st = at(X, p, 'slice_at', d * 0.4)
    ks = e_out(prog(t, st, 0.5))
    cx, cy, r = W / 2 - 250, H / 2 + 50, 300
    c.save(); c.translate(cx, cy); c.scale(k, k)
    c.drawCircle(0, 0, r, paint('#2B2D33'))
    ang = 360 * pct / 100 * max(ks, 0.0001)
    off = 60 * ks
    c.save(); c.translate(off * math.cos(math.radians(-90 + ang / 2)), off * math.sin(math.radians(-90 + ang / 2)))
    pth = P(); pth.moveTo(0, 0); pth.arcTo(skia.Rect.MakeXYWH(-r, -r, 2 * r, 2 * r), -90, max(ang, 3.6 * ks), False); pth.close()
    c.drawPath(pth, paint(RED))
    c.restore()
    c.restore()
    if ks > 0:
        text(c, f'{pct:g}%', W / 2 + 330, H / 2 + 60, font('anton', 260), RED, 'c', shadow=(0, 10, 18, 120))
        text(c, p.get('lab', 'OF THE GAME CHANGED'), W / 2 + 330, H / 2 + 150, font('anton', 54), INK, 'c', a=255 * ks)

# ------------------------------------------------------------------ THUMBNAIL look (also used as the 'thumb' shot after the cold open)
THUMB_TAGS = [('censored', 210, 490, -8), ('sued', 1740, 480, 8), ('pulled', 230, 1000, 5), ('AO rated', 1700, 1000, -6), ('protested', 960, 1010, 3)]

def toon_thumb(c, t, d, p, X):
    from scenes import float_tags
    still = p.get('still', False)
    grid_bg(c, t, glow=(W / 2, H * 0.60, '#FF4E12'), glow_r=lerp(200, 700, e_out(prog(t, 0.1, 0.7))) if not still else 700)
    float_tags(c, t, THUMB_TAGS, t0=0.9 if not still else -5, size=40)
    # objects
    books = p.get('layout') == 'books'
    k1 = prog(t, 0.0, 0.45) if not still else 1
    if books:
        # two side boxes, tilted outward, behind the centre box
        game_case(c, 455, 735, 0.80, 'VICE CITY', 'SUED', accent='#E8458B', rot=-12, art='palm')
        game_case(c, W - 455, 735, 0.80, 'SAN ANDREAS', 'HOT COFFEE?', accent='#F08A24', rot=12, art='palm')
    elif k1 > 0:
        s1 = lerp(0.5, 1.0, e_back(k1, 1.5))
        controller(c, 400, 760, 0.92 * s1, t, press=None)
    k2 = prog(t, 0.2, 0.45) if not still else 1
    if k2 > 0:
        game_case(c, W / 2, 690, 0.92 * lerp(0.5, 1.0, e_back(k2, 1.5)), 'GRAND THEFT AUTO', '', accent=RED, rot=-4)
    k3 = prog(t, 0.4, 0.45) if not still else 1
    if k3 > 0 and not books:
        car_side(c, 1530, 790, 0.82 * lerp(0.5, 1.0, e_back(k3, 1.5)), '#F4F6FA', '#141414', True, t if not still else 0.0)
    kt = prog(t, 0.35, 0.35) if not still else 1
    if kt > 0:
        f = font('mont', 300, 900)
        sc = lerp(1.3, 1.0, e_out(kt))
        c.save(); c.translate(W / 2, 330); c.scale(sc, sc); c.rotate(-3)
        text(c, 'BANNED', 0, 0, f, RED, 'c', a=255 * clamp(kt * 2), stroke=WHITE, sw=22, shadow=(0, 16, 26, 220))
        text(c, 'BANNED', 0, 0, f, RED, 'c', a=255 * clamp(kt * 2))
        c.restore()
    if books:
        arrow(c, 1330, 470, 1175, 560, 1, YEL, sw=13, curve=-0.35, head=40)
    else:
        arrow(c, 1420, 500, 1150, 600, e_out(prog(t, 1.1, 0.4)) if not still else 1, YEL, sw=13, curve=-0.35, head=40)
