import skia, math, numpy as np
from core import *
from scenes import words_at, bg_fill, draw_captions, draw_x, draw_check, overlays

SKIN = '#F3C9A2'; SKIN_D = '#E2A880'; HAIR = '#7A4B2A'; PINKC = '#F49A9A'
ONESIE = '#7FB6E8'; OUT = '#2B2323'

def P(): return skia.Path()

def baby(c, x, y, s=1.0, mood='calm', rot=0.0, onesie=ONESIE, body=True, t=0.0, xeyes=0.0):
    """simple flat cartoon baby, (x,y)=head centre"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if body:
        # body/onesie
        c.drawRoundRect(skia.Rect.MakeXYWH(-62, 70, 124, 150), 55, 55, paint(onesie))
        # arms
        c.drawRoundRect(skia.Rect.MakeXYWH(-98, 92, 46, 90), 22, 22, paint(onesie))
        c.drawRoundRect(skia.Rect.MakeXYWH(52, 92, 46, 90), 22, 22, paint(onesie))
        c.drawCircle(-76, 186, 20, paint(SKIN)); c.drawCircle(76, 186, 20, paint(SKIN))
        # legs
        c.drawRoundRect(skia.Rect.MakeXYWH(-55, 196, 48, 80), 22, 22, paint(onesie))
        c.drawRoundRect(skia.Rect.MakeXYWH(7, 196, 48, 80), 22, 22, paint(onesie))
        c.drawOval(skia.Rect.MakeXYWH(-60, 262, 54, 32), paint(SKIN)); c.drawOval(skia.Rect.MakeXYWH(6, 262, 54, 32), paint(SKIN))
    # ears
    c.drawCircle(-86, 8, 20, paint(SKIN_D)); c.drawCircle(86, 8, 20, paint(SKIN_D))
    # head
    c.drawCircle(0, 0, 88, paint(SKIN))
    # hair curl
    hp = P(); hp.moveTo(-10, -86); hp.cubicTo(-30, -118, 20, -128, 18, -100); hp.cubicTo(16, -88, 0, -92, 4, -100)
    c.drawPath(hp, paint(HAIR, 255, 'stroke', 9))
    # cheeks
    c.drawCircle(-50, 26, 16, paint(PINKC, 170)); c.drawCircle(50, 26, 16, paint(PINKC, 170))
    pe = paint(OUT, 255, 'stroke', 7)
    if xeyes > 0:
        r = 16 * xeyes
        pr = paint(RED, 255, 'stroke', 9)
        for ex in (-32, 32):
            c.drawLine(ex - r, -10 - r, ex + r, -10 + r, pr); c.drawLine(ex + r, -10 - r, ex - r, -10 + r, pr)
    elif mood == 'sleep':
        for ex in (-32, 32):
            pa = P(); pa.addArc(skia.Rect.MakeXYWH(ex - 16, -22, 32, 26), 20, 140); c.drawPath(pa, pe)
    elif mood == 'cry':
        for ex in (-32, 32):
            pa = P(); pa.addArc(skia.Rect.MakeXYWH(ex - 16, -16, 32, 24), 200, 140); c.drawPath(pa, pe)
        # tears
        for ex in (-40, 40):
            ty = (t * 120) % 70
            c.drawOval(skia.Rect.MakeXYWH(ex - 8 + (6 if ex > 0 else -6), 4 + ty, 14, 20), paint('#6EC6FF', 230 * (1 - ty / 70)))
    else:
        c.drawCircle(-32, -8, 10, paint(OUT)); c.drawCircle(32, -8, 10, paint(OUT))
        c.drawCircle(-29, -11, 3.5, paint(WHITE)); c.drawCircle(35, -11, 3.5, paint(WHITE))
    # mouth
    if mood == 'cry':
        open_ = 0.7 + 0.3 * math.sin(t * 14)
        c.drawOval(skia.Rect.MakeXYWH(-20, 30, 40, 34 * open_), paint('#7A2222'))
    elif mood == 'sleep':
        c.drawCircle(0, 44, 6, paint('#B06060'))
    else:
        pm = P(); pm.addArc(skia.Rect.MakeXYWH(-16, 26, 32, 24), 20, 140); c.drawPath(pm, paint(OUT, 255, 'stroke', 6))
    c.restore()

def zzz(c, x, y, t, col=WHITE):
    f = font('anton', 54)
    for i in range(3):
        ph = (t * 0.7 + i / 3) % 1
        text(c, 'z', x + ph * 60 + i * 10, y - ph * 110, f, col, 'c', a=255 * math.sin(ph * math.pi))

def bottle_shape(c, x, y, s=1, col='#E9DDC8', label=None, liquid='#8B4513', fill=0.7, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    # amber glass old medicine bottle
    body = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-90, -120, 180, 260), 26, 26)
    c.drawRRect(body, paint('#B8742A', 235))
    c.save(); c.clipRRect(body)
    c.drawRect(skia.Rect.MakeXYWH(-90, 140 - 260 * fill, 180, 260 * fill), paint('#7A3E10', 230))
    c.restore()
    c.drawRect(skia.Rect.MakeXYWH(-34, -190, 68, 74), paint('#B8742A', 235))
    c.drawRoundRect(skia.Rect.MakeXYWH(-42, -228, 84, 44), 8, 8, paint('#5A4030'))
    c.drawRect(skia.Rect.MakeXYWH(-70, -110, 18, 220), paint(WHITE, 60))
    if label:
        c.drawRect(skia.Rect.MakeXYWH(-78, -60, 156, 130), paint('#F4E6C4'))
        c.drawRect(skia.Rect.MakeXYWH(-78, -60, 156, 130), paint('#5A4030', 255, 'stroke', 4))
        for i, ln in enumerate(label.split('\n')):
            text(c, ln, 0, -22 + i * 40, font('typew', 30 if i else 26), '#3A2A1A', 'c')
    c.restore()

# ------------------------------------------------------------------ INCLINED SLEEPER
def toon_incline(c, t, d, p, X):
    mode = p.get('mode', 'compare')
    c.clear(C(CREAM))
    if mode == 'compare':
        # left: flat crib  right: incline
        for side in (0, 1):
            cx = 520 if side == 0 else 1400
            k = pop(t, 0.1 + side * words_at(X, p.get('b_at'), 1.2) * 0 + (0 if side == 0 else words_at(X, p.get('b_at'), 1.4)), 0.4)
            if k <= 0: continue
            c.save(); c.translate(cx, 640); c.scale(k, k)
            ang = 0 if side == 0 else -28
            c.save(); c.rotate(ang)
            c.drawRoundRect(skia.Rect.MakeXYWH(-330, 40, 660, 60), 18, 18, paint('#D9CFC0'))
            c.drawRoundRect(skia.Rect.MakeXYWH(-330, 40, 660, 20), 10, 10, paint('#BFB3A2'))
            c.restore()
            if side == 0:
                baby(c, -180, -10, 0.62, 'sleep', rot=-90, t=t)
            else:
                baby(c, -170, -40, 0.62, 'sleep', rot=-90 - 28, t=t)
            # stand legs
            if side == 1:
                c.drawLine(-260, 240, -120, 60, paint('#9C9384', 255, 'stroke', 14))
                c.drawLine(260, 240, 140, -60, paint('#9C9384', 255, 'stroke', 14))
            c.restore()
            lab = p.get('la', 'FLAT, ON THEIR BACK') if side == 0 else p.get('lb', 'PROPPED UP')
            pill(c, lab, cx, 900, 40, GREEN if side == 0 else RED, WHITE, sc=k)
            if side == 0: draw_check(c, cx, 300, 70, t, 0.6)
            else: draw_x(c, cx, 300, 70, t, words_at(X, p.get('x_at'), 1.8))
        if p.get('title'): pill(c, p['title'], W / 2, 90, 44, YEL, INK, sc=pop(t, 0.0))
    else:
        # slump: head flexes forward on an incline, airway narrows
        kin = e_io(prog(t, words_at(X, p.get('slump_at'), d * 0.45), 0.9))
        c.save(); c.translate(760, 600)
        c.rotate(-30)
        c.drawRoundRect(skia.Rect.MakeXYWH(-420, 140, 860, 70), 26, 26, paint('#F0A8C0'))
        c.drawRoundRect(skia.Rect.MakeXYWH(-440, 100, 80, 120), 30, 30, paint('#F0A8C0'))
        c.restore()
        # side-profile baby: body + head that rotates forward
        c.save(); c.translate(760, 600); c.rotate(-30)
        c.drawRoundRect(skia.Rect.MakeXYWH(-250, 20, 360, 120), 60, 60, paint(ONESIE))
        c.drawRoundRect(skia.Rect.MakeXYWH(90, 50, 170, 70), 35, 35, paint(ONESIE))
        # head pivot at neck (-250,60)
        c.save(); c.translate(-250, 70); c.rotate(lerp(0, 38, kin))
        c.drawCircle(-90, -30, 100, paint(SKIN))
        c.drawCircle(-40, -80, 14, paint(OUT))  # eye closed-ish
        hp = P(); hp.moveTo(-160, -110); hp.cubicTo(-190, -150, -120, -160, -130, -120); c.drawPath(hp, paint(HAIR, 255, 'stroke', 9))
        c.drawCircle(-12, -10, 12, paint(SKIN_D))  # nose
        # airway tube from mouth to neck
        c.restore()
        # airway diagram (in neck) drawn as tube whose width shrinks
        wid = lerp(30, 4, kin)
        tube = P(); tube.moveTo(-270, 30); tube.cubicTo(-240, 60, -200, 70, -120, 70)
        c.drawPath(tube, paint('#FFB3B3', 255, 'stroke', 44))
        c.drawPath(tube, paint('#C0392B' if kin > 0.6 else '#E57373', 255, 'stroke', wid))
        c.restore()
        if kin > 0.55:
            ka = e_out(prog(t, words_at(X, p.get('slump_at'), d * 0.45) + 0.6, 0.3))
            pill(c, 'AIRWAY PINCHED', 1300, 300, 48, RED, WHITE, sc=ka)
            arrow(c, 1250, 360, 640, 540, ka, RED)
        pill(c, 'CHIN TO CHEST', 1300, 820, 40, YEL, INK, sc=pop(t, words_at(X, p.get('slump_at'), d * 0.45) + 0.2))
        if p.get('title'): pill(c, p['title'], W / 2, 90, 44, INK, WHITE, sc=pop(t, 0.0))

# ------------------------------------------------------------------ SOOTHING SYRUP
def toon_syrup(c, t, d, p, X):
    mode = p.get('mode', 'spoon')
    radial_bg(c, '#3B2A1F', '#140C08')
    if mode == 'spoon':
        k = pop(t, 0, 0.4)
        bottle_shape(c, 470, 600, 1.15 * k, label="SOOTHING\nSYRUP\nfor children", fill=0.75)
        ts = words_at(X, p.get('spoon_at'), d * 0.35)
        ks = e_io(prog(t, ts, 0.8))
        asleep = t > ts + 0.9
        baby(c, 1380, 470, 1.0 * pop(t, 0.15, 0.4), 'sleep' if asleep else 'cry', t=t)
        if asleep: zzz(c, 1500, 320, t)
        # spoon travels
        sx = lerp(600, 1300, ks); sy = lerp(380, 520, ks) - math.sin(ks * math.pi) * 160
        if 0 < ks < 1 or (t > ts and t < ts + 1.1):
            c.save(); c.translate(sx, sy); c.rotate(-15)
            c.drawOval(skia.Rect.MakeXYWH(-50, -22, 100, 44), paint('#CFCFD6'))
            c.drawOval(skia.Rect.MakeXYWH(-38, -14, 76, 28), paint('#7A3E10'))
            c.drawRoundRect(skia.Rect.MakeXYWH(-220, -8, 175, 16), 8, 8, paint('#CFCFD6'))
            c.restore()
        lab = 'ONE SPOONFUL' if not asleep else 'OUT LIKE A LIGHT'
        pill(c, lab, W / 2, 930, 44, YEL, INK, sc=pop(t, ts if not asleep else ts + 0.9))
    elif mode == 'dose':
        k = pop(t, 0, 0.4)
        bottle_shape(c, 560, 580, 1.35 * k, label="1 FL. OZ.\n≈ 65 mg\nMORPHINE", fill=0.8)
        ka = words_at(X, p.get('n_at'), 0.9)
        kk = prog(t, ka, 0.8)
        if t > ka:
            f = font('anton', 260)
            text(c, fmt(65 * e_out(kk)), 1330, 590, f, RED, 'c', shadow=(0, 10, 20, 200))
            text(c, 'MILLIGRAMS', 1330, 700, font('anton', 80), WHITE, 'c')
            text(c, 'OF MORPHINE', 1330, 790, font('anton', 80), YEL, 'c')
            text(c, 'IN EVERY FLUID OUNCE', 1330, 860, font('anton', 44), '#BBBBBB', 'c')
    elif mode == 'sugar':
        # opioid + sugar = syrup
        k1 = pop(t, 0.1); k2 = pop(t, words_at(X, p.get('b_at'), 0.9)); k3 = pop(t, words_at(X, p.get('c_at'), 1.6))
        f = font('anton', 90)
        # poppy (opioid) icon
        c.save(); c.translate(430, 520); c.scale(k1, k1)
        for i in range(5):
            a = i * 72 + t * 10
            c.drawCircle(70 * math.cos(math.radians(a)), 70 * math.sin(math.radians(a)), 80, paint('#D63A2F'))
        c.drawCircle(0, 0, 50, paint('#2A1A12'))
        c.restore()
        if k1 > 0: text(c, 'OPIOID', 430, 760, f, WHITE, 'c', a=255 * clamp(k1))
        if k2 > 0:
            text(c, '+', 760, 560, font('anton', 160), YEL, 'c', a=255 * clamp(k2))
            c.save(); c.translate(1060, 520); c.scale(k2, k2)
            for i in range(9):
                xx = (i % 3 - 1) * 70; yy = (i // 3 - 1) * 70
                c.save(); c.translate(xx, yy); c.rotate(12 * i)
                c.drawRect(skia.Rect.MakeXYWH(-30, -30, 60, 60), paint('#F5F5F5')); c.drawRect(skia.Rect.MakeXYWH(-30, -30, 60, 60), paint('#CCCCCC', 255, 'stroke', 3))
                c.restore()
            c.restore()
            text(c, 'SUGAR', 1060, 760, f, WHITE, 'c', a=255 * clamp(k2))
        if k3 > 0:
            text(c, '=', 1330, 560, font('anton', 160), YEL, 'c', a=255 * clamp(k3))
            bottle_shape(c, 1600, 560, 0.85 * k3, label="BABY\nMEDICINE", fill=0.7)

def fmt(v): return f'{int(round(v))}'

# ------------------------------------------------------------------ BREATHING MONITOR
def toon_breath(c, t, d, p, X):
    c.clear(C('#0E1512'))
    # monitor frame
    rrect(c, 160, 160, W - 320, H - 320, 30, '#1C2622', shadow=(0, 20, 40, 160))
    c.drawRect(skia.Rect.MakeXYWH(200, 200, W - 400, H - 400), paint('#07100C'))
    for gx in range(200, W - 200, 60): c.drawLine(gx, 200, gx, H - 200, paint('#123020', 255, 'stroke', 1))
    for gy in range(200, H - 200, 60): c.drawLine(200, gy, W - 200, gy, paint('#123020', 255, 'stroke', 1))
    # waveform slowing
    path = P()
    x0, x1 = 220, W - 220
    head = x0 + (x1 - x0) * ((t / max(d, .1)) * 1.0)
    phase = 0.0
    first = True
    for x in np.arange(x0, head, 4):
        u = (x - x0) / (x1 - x0)
        freq = lerp(2.4, 0.5, u)
        amp = lerp(150, 40, u)
        phase += freq * 4 / 100.0
        y = H / 2 + amp * math.sin(phase * 2 * math.pi)
        if first: path.moveTo(x, y); first = False
        else: path.lineTo(x, y)
    col = '#3BFF8A' if t < d * 0.55 else '#FF4D3B'
    c.drawPath(path, paint(col, 255, 'stroke', 7))
    c.drawPath(path, paint(col, 90, 'stroke', 20, blur=8))
    rate = int(lerp(40, 10, clamp(t / max(d, .1))))
    text(c, 'BREATHING', 260, 270, font('anton', 54), col, 'l')
    text(c, f'{rate}', W - 260, 300, font('anton', 120), col, 'r')
    text(c, 'BREATHS / MIN', W - 260, 350, font('anton', 34), '#88AA99', 'r')

# ------------------------------------------------------------------ BABY CAGE
def toon_cage(c, t, d, p, X):
    # sky
    lin_bg(c, '#9FD3F0', '#E8F4FA')
    pan = e_io(prog(t, words_at(X, p.get('pan_at'), d * 0.55), 1.2)) * p.get('pan', 1)
    oy = -pan * 520
    c.save(); c.translate(0, oy)
    # building facade
    bx, bw = 0, 1100
    c.drawRect(skia.Rect.MakeXYWH(bx, -200, bw, 2400), paint('#B5563D'))
    # bricks
    pb = paint('#9C4733', 255, 'stroke', 3)
    for yy in range(-200, 2200, 36):
        c.drawLine(bx, yy, bx + bw, yy, pb)
        off = 0 if (yy // 36) % 2 else 40
        for xx in range(bx + off, bx + bw, 80): c.drawLine(xx, yy, xx, yy + 36, pb)
    # windows grid
    floors = [80, 520, 960, 1400]
    for i, fy in enumerate(floors):
        for wx in (140, 560):
            c.drawRect(skia.Rect.MakeXYWH(wx - 12, fy - 12, 324, 284), paint('#EDE4D3'))
            c.drawRect(skia.Rect.MakeXYWH(wx, fy, 300, 260), paint('#2E3B4A'))
            c.drawLine(wx + 150, fy, wx + 150, fy + 260, paint('#EDE4D3', 255, 'stroke', 10))
            c.drawLine(wx, fy + 130, wx + 300, fy + 130, paint('#EDE4D3', 255, 'stroke', 10))
            c.drawRect(skia.Rect.MakeXYWH(wx - 24, fy + 266, 348, 22), paint('#D9CFC0'))
    # street at bottom
    c.drawRect(skia.Rect.MakeXYWH(0, 1840, W, 400), paint('#4A4A4A'))
    c.drawRect(skia.Rect.MakeXYWH(0, 1820, W, 30), paint('#9A9A9A'))
    for i in range(6):
        cx_ = (i * 420 + t * 260) % (W + 400) - 200
        c.drawRoundRect(skia.Rect.MakeXYWH(cx_, 1880, 220, 70), 20, 20, paint(['#D94A3A', '#3A7BD9', '#E8B43A'][i % 3]))
        c.drawCircle(cx_ + 50, 1955, 22, paint('#222')); c.drawCircle(cx_ + 170, 1955, 22, paint('#222'))
    # cage sliding out of second window of floor 0
    ks = e_out(prog(t, words_at(X, p.get('cage_at'), 0.3), 0.7))
    wx, fy = 560, 80
    cw, ch = 380, 300
    cx0 = lerp(wx + 20, wx + 300, ks)
    cy0 = fy + 40
    # brackets
    if ks > 0.05:
        c.drawLine(wx + 300, fy + 300, cx0 + cw * 0.9, cy0 + ch, paint('#333', 255, 'stroke', 10))
    # cage
    c.save(); c.clipRect(skia.Rect.MakeXYWH(wx + 300 if ks < 0.99 else 0, -400, 3000, 3000))
    c.drawRect(skia.Rect.MakeXYWH(cx0, cy0, cw, ch), paint('#000000', 30))
    baby(c, cx0 + cw * 0.5, cy0 + ch * 0.45, 0.62, p.get('mood', 'calm'), t=t, rot=math.sin(t * 2) * 4)
    pw = paint('#2A2A2A', 255, 'stroke', 5)
    for gx in np.arange(cx0, cx0 + cw + 1, 34): c.drawLine(gx, cy0, gx, cy0 + ch, pw)
    for gy in np.arange(cy0, cy0 + ch + 1, 34): c.drawLine(cx0, gy, cx0 + cw, gy, pw)
    rp = P(); rp.moveTo(cx0 - 20, cy0); rp.lineTo(cx0 + cw / 2, cy0 - 70); rp.lineTo(cx0 + cw + 20, cy0); rp.close()
    c.drawPath(rp, paint('#6B6B6B'))
    c.drawRect(skia.Rect.MakeXYWH(cx0, cy0 + ch - 14, cw, 14), paint('#6B6B6B'))
    c.restore()
    c.restore()
    if p.get('label'):
        pill(c, p['label'], 1500, 200, 46, YEL, INK, sc=pop(t, words_at(X, p.get('label_at'), 0.6)))
    if pan > 0.5:
        # height marker
        kk = e_out(prog(t, words_at(X, p.get('pan_at'), d * 0.55) + 0.8, 0.4))
        x = 1500
        c.drawLine(x, 150, x, lerp(150, 980, kk), paint(YEL, 255, 'stroke', 8))
        if kk > 0.95: pill(c, p.get('hlabel', '4 FLOORS UP'), x, 560, 46, YEL, INK, sc=pop(t, words_at(X, p.get('pan_at'), d * 0.55) + 1.2))
    credit(c, p.get('credit'))

# ------------------------------------------------------------------ WALKER
def walker_draw(c, x, y, s=1.0, rot=0, t=0, babymood='calm'):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    baby(c, 0, -230, 0.55, babymood, t=t, body=True)
    # tray ring
    c.drawRoundRect(skia.Rect.MakeXYWH(-170, -120, 340, 46), 20, 20, paint('#E8473B'))
    c.drawCircle(-80, -128, 18, paint(YEL)); c.drawCircle(60, -130, 14, paint('#3BA0E8'))
    # legs frame
    c.drawLine(-150, -80, -190, 40, paint('#BBBBBB', 255, 'stroke', 14))
    c.drawLine(150, -80, 190, 40, paint('#BBBBBB', 255, 'stroke', 14))
    c.drawRoundRect(skia.Rect.MakeXYWH(-230, 30, 460, 40), 20, 20, paint('#E8473B'))
    for wx in (-200, -70, 70, 200):
        c.drawCircle(wx, 86, 22, paint('#333'))
        a = t * 12
        c.drawLine(wx, 86, wx + 14 * math.cos(a), 86 + 14 * math.sin(a), paint('#999', 255, 'stroke', 4))
    c.restore()

def toon_walker(c, t, d, p, X):
    mode = p.get('mode', 'zoom')
    c.clear(C(CREAM))
    floor_y = 860
    if mode == 'zoom':
        c.drawRect(skia.Rect.MakeXYWH(0, floor_y, W, H - floor_y), paint('#D9C7A8'))
        u = t / max(d, .1)
        x = lerp(-300, W + 300, e_io(u))
        for i in range(5):
            yy = floor_y - 300 + i * 50
            c.drawLine(x - 300 - i * 30, yy, x - 520 - i * 30, yy, paint('#B8A88C', 255 * (1 - abs(u - 0.5) * 1.5), 'stroke', 8))
        walker_draw(c, x, floor_y - 90, 1.0, rot=-4, t=t)
        if p.get('label'): pill(c, p['label'], W / 2, 120, 46, YEL, INK, sc=pop(t, 0.2))
    elif mode == 'reach':
        # counter with stove + coffee at hand height
        c.drawRect(skia.Rect.MakeXYWH(0, floor_y, W, H - floor_y), paint('#D9C7A8'))
        c.drawRect(skia.Rect.MakeXYWH(820, 480, 1100, floor_y - 480), paint('#8C6A4A'))
        c.drawRect(skia.Rect.MakeXYWH(800, 460, 1140, 34), paint('#E6E0D6'))
        # stove + pot
        c.drawRect(skia.Rect.MakeXYWH(1000, 520, 300, 300), paint('#2E2E2E'))
        c.drawRoundRect(skia.Rect.MakeXYWH(1020, 370, 240, 100), 10, 10, paint('#A0A0A8'))
        c.drawRect(skia.Rect.MakeXYWH(980, 400, 40, 16), paint('#555'))
        for i in range(3):
            ph = (t * 0.8 + i / 3) % 1
            c.drawCircle(1100 + i * 40 + math.sin(ph * 6) * 10, 360 - ph * 140, 18 + ph * 14, paint('#FFFFFF', 160 * (1 - ph)))
        # coffee mug
        c.drawRoundRect(skia.Rect.MakeXYWH(1480, 380, 100, 90), 12, 12, paint(WHITE))
        c.drawCircle(1590, 420, 24, paint(WHITE, 255, 'stroke', 10))
        for i in range(2):
            ph = (t * 0.9 + i / 2) % 1
            c.drawCircle(1520 + i * 30, 360 - ph * 90, 10 + ph * 8, paint('#FFFFFF', 150 * (1 - ph)))
        ku = e_out(prog(t, 0.0, 1.0))
        walker_draw(c, lerp(200, 620, ku), floor_y - 90, 1.0, t=t)
        # reaching arm line
        labs = p.get('labels', [('THE STOVE', 1150, 300, None), ('HOT COFFEE', 1530, 300, None)])
        for i, (s_, x_, y_, at) in enumerate(labs):
            pill(c, s_, x_, y_ - 60, 36, RED, WHITE, sc=pop(t, words_at(X, at, 0.5 + i * 0.5)))
        # hand height line
        kk = e_out(prog(t, words_at(X, p.get('h_at'), 0.3), 0.5))
        pe = paint(RED, 255, 'stroke', 5); pe.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
        c.drawLine(380, 520, lerp(380, 1900, kk), 520, pe)
        if kk > 0.9: marker(c, 'hand height', 560, 470, 46, RED, -4)
    elif mode == 'stairs':
        # stairs on right going down
        top_y = 620
        c.drawRect(skia.Rect.MakeXYWH(0, top_y, 1100, H - top_y), paint('#D9C7A8'))
        for i in range(8):
            c.drawRect(skia.Rect.MakeXYWH(1100 + i * 110, top_y + i * 70, 110 * (8 - i) + 300, 70), paint('#C2A98A'))
            c.drawLine(1100 + i * 110, top_y + i * 70, 1100 + i * 110 + 110 * (8 - i) + 300, top_y + i * 70, paint('#9E8467', 255, 'stroke', 4))
        ts = words_at(X, p.get('fall_at'), d * 0.35)
        u1 = e_in(prog(t, 0, max(0.3, ts)))
        x = lerp(200, 1080, u1)
        rot = 0; yy = top_y - 90
        if t > ts:
            k = prog(t, ts, 1.0)
            x = 1080 + k * 520
            yy = top_y - 90 + (k ** 1.6) * 420 + abs(math.sin(k * 12)) * -30 * (1 - k)
            rot = k * 70
        walker_draw(c, x, yy, 0.8, rot=rot, t=t, babymood='cry' if t > ts else 'calm')
        if t > ts + 0.4:
            pill(c, p.get('label', '3 OUT OF 4: STAIRS'), W / 2, 150, 48, RED, WHITE, sc=pop(t, ts + 0.4))

# ------------------------------------------------------------------ MURDER BOTTLE
def tube_bottle(c, x, y, s, t, germs=0.0, milk=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    # flat glass bottle (banana shaped) lying down
    body = P()
    body.moveTo(-320, 40); body.cubicTo(-330, -120, 200, -150, 280, -40); body.cubicTo(320, 20, 280, 90, 200, 100)
    body.cubicTo(60, 120, -300, 140, -320, 40); body.close()
    c.drawPath(body, paint('#DDEFF5', 200))
    c.save(); c.clipPath(body)
    c.drawRect(skia.Rect.MakeXYWH(-400, lerp(140, -60, milk), 800, 400), paint('#FFFDF2'))
    c.restore()
    c.drawPath(body, paint('#8FB8C8', 255, 'stroke', 6))
    c.drawLine(-200, -70, 120, -90, paint(WHITE, 160, 'stroke', 10))
    # stopper
    c.drawRoundRect(skia.Rect.MakeXYWH(270, -80, 70, 70), 12, 12, paint('#2B2B2B'))
    # long tube
    tube = P(); tube.moveTo(330, -50); tube.cubicTo(520, -260, 760, -40, 640, 160); tube.cubicTo(560, 300, 760, 380, 880, 300)
    c.drawPath(tube, paint('#3A2A22', 255, 'stroke', 30))
    c.drawPath(tube, paint('#6E5446', 255, 'stroke', 18))
    # milk / germs inside tube
    c.drawPath(tube, paint('#F2EBD8', 255 * milk, 'stroke', 9))
    if germs > 0:
        meas = skia.PathMeasure(tube, False)
        L = meas.getLength()
        rng = np.random.default_rng(3)
        n = int(80 * germs)
        for i in range(n):
            pos = rng.uniform(0, L)
            pt, tan = meas.getPosTan(pos)
            off = rng.uniform(-8, 8)
            c.drawCircle(pt.x() + off, pt.y() + off * 0.5, rng.uniform(4, 8) * (0.8 + 0.2 * math.sin(t * 6 + i)), paint('#5DBB3F'))
    # teat
    c.save(); c.translate(880, 300); c.rotate(-30)
    c.drawRoundRect(skia.Rect.MakeXYWH(0, -26, 70, 52), 26, 26, paint('#C98A5A'))
    c.drawRoundRect(skia.Rect.MakeXYWH(-14, -34, 24, 68), 8, 8, paint('#3A2A22'))
    c.restore()
    c.restore()

def toon_tube(c, t, d, p, X):
    mode = p.get('mode', 'parts')
    c.clear(C(CREAM)) if mode != 'germs' else radial_bg(c, '#20302A', '#0B110E')
    k = pop(t, 0, 0.4)
    germs = 0.0
    if mode == 'germs':
        germs = clamp(t / max(d, .1) * 1.3)
    tube_bottle(c, 760, 520, 0.95 * k, t, germs=germs, milk=1.0)
    if mode == 'parts':
        labs = p.get('labels', [('GLASS BOTTLE', 560, 760, None), ('LONG RUBBER TUBE', 1320, 260, None), ('TEAT', 1680, 880, None)])
        for i, (s_, x_, y_, at) in enumerate(labs):
            pill(c, s_, x_, y_, 40, YEL if i != 1 else RED, INK if i != 1 else WHITE, sc=pop(t, words_at(X, at, 0.6 + 0.5 * i)))
    elif mode == 'clean':
        pill(c, 'IMPOSSIBLE TO CLEAN', 1320, 220, 46, RED, WHITE, sc=pop(t, words_at(X, p.get('l_at'), 0.6)))
        # brush that can't get in
        kk = e_io(prog(t, 0.4, 1.4))
        c.save(); c.translate(lerp(1500, 1450, math.sin(kk * 10) * 0.5 + 0.5), 420); c.rotate(-40)
        c.drawRoundRect(skia.Rect.MakeXYWH(-20, -200, 40, 260), 14, 14, paint('#8C5A3A'))
        c.drawRect(skia.Rect.MakeXYWH(-50, 60, 100, 120), paint('#E8D7A8'))
        c.restore()
        draw_x(c, 1450, 420, 70, t, 1.4)
    elif mode == 'germs':
        # clock + thermometer
        hrs = int(lerp(0, 48, clamp(t / max(d, .1))))
        pill(c, f'{hrs} HOURS', 300, 140, 50, WHITE, INK, sc=pop(t, 0.1))
        f = font('anton', 54)
        if t > 0.6: pill(c, 'BACTERIA', 1500, 160, 46, GREEN, WHITE, sc=pop(t, 0.6))

# ------------------------------------------------------------------ BABY TV
def toon_tv(c, t, d, p, X):
    c.clear(C('#2B2440'))
    # wall + floor
    c.drawRect(skia.Rect.MakeXYWH(0, 820, W, 300), paint('#3E3358'))
    # TV
    k = pop(t, 0, 0.4)
    c.save(); c.translate(1150, 470); c.scale(k, k)
    rrect(c, -420, -300, 840, 600, 40, '#5A4A3A', shadow=(0, 20, 40, 160))
    c.drawRoundRect(skia.Rect.MakeXYWH(-370, -250, 640, 500), 50, 50, paint('#101018'))
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-370, -250, 640, 500), 50, 50))
    cols = ['#FF5252', '#FFC52C', '#3BC2FF', '#7CFF6B', '#FF7BE5']
    for i in range(7):
        ph = t * (0.6 + i * 0.13) + i
        x = -50 + 230 * math.sin(ph * 1.3 + i); y = 120 * math.cos(ph * 1.7 + i * 2)
        s = 60 + 20 * math.sin(ph * 3)
        col = cols[i % 5]
        if i % 3 == 0: c.drawCircle(x, y, s * 0.6, paint(col))
        elif i % 3 == 1: c.drawRect(skia.Rect.MakeXYWH(x - s / 2, y - s / 2, s, s), paint(col))
        else:
            tp = P(); tp.moveTo(x, y - s * 0.6); tp.lineTo(x + s * 0.6, y + s * 0.5); tp.lineTo(x - s * 0.6, y + s * 0.5); tp.close(); c.drawPath(tp, paint(col))
    # music notes
    fn = font('anton', 60)
    for i in range(3):
        ph = (t * 0.5 + i / 3) % 1
        text(c, '♪', -250 + i * 180, 200 - ph * 380, fn, WHITE, 'c', a=255 * math.sin(ph * math.pi))
    c.restore()
    c.drawCircle(330, -120, 26, paint('#2B2B2B')); c.drawCircle(330, -30, 26, paint('#2B2B2B'))
    for i in range(6): c.drawLine(300, 60 + i * 24, 360, 60 + i * 24, paint('#2B2B2B', 255, 'stroke', 6))
    c.drawLine(-250, 300, -330, 380, paint('#5A4A3A', 255, 'stroke', 18)); c.drawLine(250, 300, 330, 380, paint('#5A4A3A', 255, 'stroke', 18))
    c.restore()
    # baby from behind (silhouette-ish) watching
    baby(c, 420, 700, 0.95, 'calm', t=t)
    if p.get('mode') == 'smarter':
        ks = words_at(X, p.get('s_at'), d * 0.4)
        kb = pop(t, ks, 0.4)
        if kb > 0:
            c.save(); c.translate(420, 470); c.scale(kb, kb)
            c.drawCircle(0, -60, 70, paint('#F7A8C8'))
            for i in range(4):
                c.drawCircle(-40 + i * 27, -60 + (i % 2) * 20 - 10, 30, paint('#F7A8C8'))
            text(c, '+IQ', 0, -40, font('anton', 60), RED, 'c')
            c.restore()
            marker(c, 'smarter?', 420, 270, 70, YEL, -8, prog_=e_out(prog(t, ks + 0.3, 0.4)))

# ------------------------------------------------------------------ PHONE APP
def toon_phone(c, t, d, p, X):
    radial_bg(c, '#2A2F3A', '#0C0E12')
    mode = p.get('mode', 'cry')
    shake = 0
    if mode in ('shake',):
        shake = math.sin(t * 40) * 26 * (0.6 + 0.4 * math.sin(t * 3))
    k = pop(t, 0, 0.35)
    c.save(); c.translate(W / 2 + shake, H / 2 + 20); c.rotate(shake * 0.3); c.scale(k, k)
    rrect(c, -230, -440, 460, 880, 70, '#111214', shadow=(0, 24, 40, 180))
    c.drawRoundRect(skia.Rect.MakeXYWH(-200, -360, 400, 720), 16, 16, paint('#FBF3E4'))
    c.drawCircle(0, 400, 30, paint('#2A2A2E', 255, 'stroke', 5))
    c.save(); c.clipRect(skia.Rect.MakeXYWH(-200, -360, 400, 720))
    xe = e_out(prog(t, words_at(X, p.get('x_at'), 99), 0.3)) if mode == 'x' else 0
    baby(c, 0, -40, 1.1, 'cry' if mode != 'x' else 'calm', t=t, xeyes=xe, body=True)
    c.restore()
    # app header bar
    c.drawRect(skia.Rect.MakeXYWH(-200, -360, 400, 60), paint('#3A3A3A'))
    text(c, 'BABY SHAKER', 0, -318, font('anton', 34), WHITE, 'c')
    c.restore()
    if mode == 'shake':
        for s_ in (-1, 1):
            for i in range(3):
                x = W / 2 + s_ * (300 + i * 40)
                c.drawLine(x, H / 2 - 80 + i * 20, x, H / 2 + 80 - i * 20, paint(WHITE, 200 - i * 50, 'stroke', 8))
    if p.get('price'):
        pill(c, '99¢', W / 2 + 330, 260, 60, YEL, INK, sc=pop(t, words_at(X, p.get('price_at'), 0.6)), rot=8)
    if p.get('label'):
        pill(c, p['label'], W / 2, H - 80, 40, YEL, INK, sc=pop(t, words_at(X, p.get('label_at'), 0.5)))
    credit(c, p.get('credit'))

# ------------------------------------------------------------------ AMBER NECKLACE
def toon_necklace(c, t, d, p, X):
    c.clear(C(CREAM))
    mode = p.get('mode', 'claim')
    k = pop(t, 0, 0.4)
    # big baby head & shoulders
    c.save(); c.translate(W / 2 - 200, 520); c.scale(2.2 * k, 2.2 * k)
    c.drawRoundRect(skia.Rect.MakeXYWH(-140, 90, 280, 200), 90, 90, paint(ONESIE))
    c.drawRect(skia.Rect.MakeXYWH(-36, 60, 72, 60), paint(SKIN))
    c.restore()
    baby(c, W / 2 - 200, 400, 2.2 * k, 'sleep' if mode == 'sleep' else 'calm', body=False, t=t)
    # necklace beads around neck
    glow = 0.5 + 0.5 * math.sin(t * 3)
    for i in range(15):
        a = math.radians(200 - i * 14.5)
        x = W / 2 - 200 + 150 * math.cos(a) * k
        y = 640 + 60 * math.sin(a) * k + 10
        c.drawCircle(x, y, 18 * k, paint('#E08A1E'))
        c.drawCircle(x - 5, y - 5, 6 * k, paint('#FFE0A0', 200))
    if mode == 'claim':
        ka = words_at(X, p.get('a_at'), 0.8)
        kk = e_out(prog(t, ka, 0.5))
        for i in range(6):
            ph = (t * 0.6 + i / 6) % 1
            x = W / 2 - 200 - 120 + i * 48
            c.drawCircle(x, 640 - ph * -40, 8, paint('#FFB347', 230 * kk * (1 - ph)))
        if kk > 0:
            pill(c, 'SUCCINIC ACID', 1400, 420, 48, YEL, INK, sc=pop(t, ka))
            arrow(c, 1300, 470, 1000, 620, kk, RED)
        if p.get('q'):
            marker(c, '?', 1690, 400, 120, RED, 8, prog_=e_out(prog(t, words_at(X, p['q'], d * 0.6), 0.3)))
    elif mode == 'warn':
        pill(c, 'STRANGULATION', 1420, 420, 52, RED, WHITE, sc=pop(t, words_at(X, p.get('s_at'), 0.5)))
        pill(c, 'CHOKING', 1420, 560, 52, RED, WHITE, sc=pop(t, words_at(X, p.get('c_at'), 1.2)))

# ------------------------------------------------------------------ MILK NURSE / FORMULA
def person(c, x, y, s, dress='#FFFFFF', hat=False, skin='#C98B5E', hair='#2A1A12', t=0, hold=None):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeXYWH(-90, 60, 180, 330), 60, 60, paint(dress))
    c.drawRect(skia.Rect.MakeXYWH(-60, 380, 40, 130), paint(skin)); c.drawRect(skia.Rect.MakeXYWH(20, 380, 40, 130), paint(skin))
    c.drawCircle(0, 0, 70, paint(skin))
    c.drawOval(skia.Rect.MakeXYWH(-76, -80, 152, 90), paint(hair))
    c.drawCircle(-24, 0, 8, paint('#1A1A1A')); c.drawCircle(24, 0, 8, paint('#1A1A1A'))
    pm = P(); pm.addArc(skia.Rect.MakeXYWH(-20, 16, 40, 26), 20, 140); c.drawPath(pm, paint('#1A1A1A', 255, 'stroke', 5))
    if hat:
        c.drawRoundRect(skia.Rect.MakeXYWH(-60, -110, 120, 50), 10, 10, paint(WHITE))
        c.drawRect(skia.Rect.MakeXYWH(-12, -102, 24, 34), paint(RED)); c.drawRect(skia.Rect.MakeXYWH(-24, -92, 48, 14), paint(RED))
    c.restore()

def formula_can(c, x, y, s=1.0, label='FORMULA', rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeXYWH(-80, -110, 160, 220), 14, 14, paint('#F2F2F2'))
    c.drawRect(skia.Rect.MakeXYWH(-80, -60, 160, 100), paint('#3B82C4'))
    c.drawRoundRect(skia.Rect.MakeXYWH(-86, -124, 172, 26), 8, 8, paint('#BFBFBF'))
    text(c, label, 0, 2, font('anton', 32), WHITE, 'c')
    c.restore()

def toon_nurse(c, t, d, p, X):
    c.clear(C(CREAM))
    mode = p.get('mode', 'visit')
    k1 = pop(t, 0.0, 0.4); k2 = pop(t, 0.2, 0.4)
    if mode == 'visit':
        person(c, 600, 380, 1.15 * k1, dress='#FFFFFF', hat=True, skin='#E9C09A', hair='#5A3A22')
        person(c, 1350, 380, 1.15 * k2, dress='#D96A4A', skin='#8A5A3A')
        baby(c, 1350, 560, 0.45 * k2, 'sleep', t=t)
        kc = e_out(prog(t, words_at(X, p.get('can_at'), 1.2), 0.8))
        formula_can(c, lerp(720, 1180, kc), 520 - math.sin(kc * math.pi) * 80, 0.9 * k1)
        pill(c, '"MILK NURSE"', 600, 150, 44, RED, WHITE, sc=pop(t, words_at(X, p.get('n_at'), 0.4)))
        pill(c, 'FREE SAMPLE', 950, 330, 38, YEL, INK, sc=pop(t, words_at(X, p.get('f_at'), 1.6)))
    elif mode == 'dry':
        person(c, 700, 380, 1.15 * k1, dress='#D96A4A', skin='#8A5A3A')
        baby(c, 700, 560, 0.45 * k1, 'cry', t=t)
        # supply gauge
        lv = 1 - e_io(prog(t, 0.4, max(1.0, d * 0.45)))
        rrect(c, 1180, 250, 140, 520, 20, '#DDD4C4')
        rrect(c, 1195, 265 + 490 * (1 - lv), 110, 490 * lv, 14, '#7FB6E8' if lv > 0.3 else RED)
        text(c, 'MILK', 1250, 820, font('anton', 50), INK, 'c')
        text(c, 'SUPPLY', 1250, 870, font('anton', 50), INK, 'c')
        ks = words_at(X, p.get('buy_at'), d * 0.6)
        if t > ks:
            formula_can(c, 1600, 520, pop(t, ks), 'FORMULA')
            pill(c, '$$$', 1600, 330, 60, GREEN, WHITE, sc=pop(t, ks + 0.25), rot=8)
    elif mode == 'water':
        # dirty water source
        c.drawRect(skia.Rect.MakeXYWH(0, 700, W, 380), paint('#8A7A4A'))
        for i in range(12):
            x = (i * 170 + t * 40) % (W + 100) - 50
            c.drawOval(skia.Rect.MakeXYWH(x, 740 + (i % 3) * 90, 120, 26), paint('#6E6236'))
        # bottle being filled
        kb = pop(t, 0.1, 0.4)
        c.save(); c.translate(W / 2, 430); c.scale(kb, kb)
        c.drawRoundRect(skia.Rect.MakeXYWH(-90, -160, 180, 340), 40, 40, paint('#E8F4F8', 230))
        lvl = e_out(prog(t, 0.3, 1.2))
        c.drawRect(skia.Rect.MakeXYWH(-90, 180 - 300 * lvl, 180, 300 * lvl), paint('#A39462', 230))
        c.drawRoundRect(skia.Rect.MakeXYWH(-60, -230, 120, 80), 30, 30, paint('#E0A070'))
        c.restore()
        for i in range(int(20 * lvl)):
            rng = np.random.default_rng(i)
            c.drawCircle(W / 2 + rng.uniform(-70, 70), 430 + rng.uniform(-100, 160), rng.uniform(4, 8), paint('#4CAF50', 220))
        pill(c, 'CONTAMINATED WATER', W / 2, 140, 48, RED, WHITE, sc=pop(t, words_at(X, p.get('w_at'), 0.6)))

def toon_dilute(c, t, d, p, X):
    c.clear(C(CREAM))
    k = pop(t, 0, 0.4)
    # two bottles: normal vs diluted
    for side in (0, 1):
        cx = 620 if side == 0 else 1300
        kk = pop(t, 0.1 + side * words_at(X, p.get('b_at'), 1.0), 0.4)
        if kk <= 0: continue
        c.save(); c.translate(cx, 560); c.scale(kk, kk)
        c.drawRoundRect(skia.Rect.MakeXYWH(-110, -200, 220, 420), 50, 50, paint('#EEF6F9', 240))
        col = '#F6E6B8' if side == 0 else '#EEF0E2'
        c.drawRect(skia.Rect.MakeXYWH(-108, -120, 216, 340), paint(col))
        c.drawRoundRect(skia.Rect.MakeXYWH(-110, -200, 220, 420), 50, 50, paint('#9CC3D2', 255, 'stroke', 6))
        c.drawRoundRect(skia.Rect.MakeXYWH(-70, -290, 140, 100), 36, 36, paint('#E0A070'))
        c.restore()
        sc_n = '3 SCOOPS' if side == 0 else '1 SCOOP'
        pill(c, sc_n, cx, 900, 44, GREEN if side == 0 else RED, WHITE, sc=kk)
        # scoops icons
        n = 3 if side == 0 else 1
        for i in range(n):
            c.drawCircle(cx - (n - 1) * 45 + i * 90, 230, 32 * kk, paint('#FFFFFF')); c.drawCircle(cx - (n - 1) * 45 + i * 90, 230, 32 * kk, paint('#CCC', 255, 'stroke', 4))
    if t > words_at(X, p.get('b_at'), 1.0) + 0.5:
        marker(c, 'watered down', 1520, 420, 60, RED, -10, prog_=e_out(prog(t, words_at(X, p.get('b_at'), 1.0) + 0.5, 0.5)))

# ------------------------------------------------------------------ NITROGEN TEST TRICK
def gauge(c, x, y, r, val, label, t):
    c.save(); c.translate(x, y)
    for i in range(20):
        a = math.radians(180 + i * 9)
        col = RED if i < 8 else ('#E8B43A' if i < 12 else GREEN)
        c.drawLine(r * 0.8 * math.cos(a), r * 0.8 * math.sin(a), r * math.cos(a), r * math.sin(a), paint(col, 255, 'stroke', 14))
    a = math.radians(180 + 180 * val)
    c.drawLine(0, 0, r * 0.75 * math.cos(a), r * 0.75 * math.sin(a), paint(INK, 255, 'stroke', 10))
    c.drawCircle(0, 0, 18, paint(INK))
    text(c, label, 0, 80, font('anton', 48), INK, 'c')
    c.restore()

def milk_carton(c, x, y, s=1.0, label='MILK'):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRect(skia.Rect.MakeXYWH(-90, -120, 180, 260), paint(WHITE))
    pt = P(); pt.moveTo(-90, -120); pt.lineTo(0, -200); pt.lineTo(90, -120); pt.close(); c.drawPath(pt, paint('#E6E6E6'))
    c.drawRect(skia.Rect.MakeXYWH(-90, -40, 180, 90), paint('#3B82C4'))
    text(c, label, 0, 20, font('anton', 50), WHITE, 'c')
    c.drawRect(skia.Rect.MakeXYWH(-90, -120, 180, 260), paint('#BBBBBB', 255, 'stroke', 4))
    c.restore()

def toon_nitro(c, t, d, p, X):
    c.clear(C(CREAM))
    mode = p.get('mode', 'water')
    k = pop(t, 0, 0.4)
    if mode == 'water':
        milk_carton(c, 560, 520, 1.3 * k)
        # water pouring in
        kw = e_out(prog(t, 0.4, 1.0))
        c.save(); c.translate(820, 260)
        c.drawRoundRect(skia.Rect.MakeXYWH(-60, -80, 120, 160), 20, 20, paint('#BFE3F5'))
        c.restore()
        if kw > 0:
            for i in range(10):
                y = 340 + ((t * 300 + i * 40) % 250)
                c.drawCircle(780 - (y - 340) * 0.5, y, 10, paint('#6EC6FF', 200))
        marker(c, 'stretched', 560, 860, 56, RED, -5, prog_=e_out(prog(t, 0.8, 0.4)))
        gauge(c, 1350, 600, 230, lerp(0.75, 0.2, e_io(prog(t, words_at(X, p.get('fail_at'), d * 0.6), 0.6))), 'PROTEIN TEST', t)
        if t > words_at(X, p.get('fail_at'), d * 0.6) + 0.5:
            stamp(c, 'FAIL', 1350, 380, t, words_at(X, p.get('fail_at'), d * 0.6) + 0.5, 100, RED, -8)
    elif mode == 'nitrogen':
        # test measures N not protein
        f = font('anton', 160)
        kk = pop(t, 0.2, 0.4)
        c.save(); c.translate(W / 2, 470); c.scale(kk, kk)
        text(c, 'PROTEIN', 0, 0, f, GRAY, 'c')
        c.restore()
        ks = words_at(X, p.get('n_at'), 1.6)
        if t > ks:
            k2 = e_out(prog(t, ks, 0.3))
            c.drawLine(W / 2 - 330, 420, W / 2 - 330 + 660 * k2, 420, paint(RED, 255, 'stroke', 16))
            kn = pop(t, ks + 0.2, 0.4)
            c.save(); c.translate(W / 2, 760); c.scale(kn, kn)
            text(c, 'NITROGEN', 0, 0, f, RED, 'c', shadow=(0, 8, 14, 120))
            c.restore()
            c.save(); c.translate(1600, 300); c.scale(kn, kn)
            c.drawCircle(0, 0, 90, paint('#3B82C4'))
            text_mid(c, 'N', 0, 0, font('anton', 110), WHITE, 'c')
            c.restore()
    elif mode == 'melamine':
        milk_carton(c, 480, 540, 1.2 * k)
        kb = pop(t, 0.3, 0.4)
        c.save(); c.translate(900, 470); c.scale(kb, kb); c.rotate(-20)
        c.drawRoundRect(skia.Rect.MakeXYWH(-110, -140, 220, 280), 20, 20, paint('#E6E6E6'))
        c.drawRect(skia.Rect.MakeXYWH(-110, -40, 220, 80), paint(INK))
        text(c, 'MELAMINE', 0, 14, font('anton', 44), WHITE, 'c')
        c.restore()
        # powder falling
        if t > 0.7:
            for i in range(28):
                ph = (t * 1.2 + i / 28) % 1
                c.drawCircle(700 - ph * 160 + (i % 5) * 8, 520 + ph * 120, 6, paint(WHITE))
        # N atoms floating
        for i in range(6):
            ph = (t * 0.4 + i / 6) % 1
            c.save(); c.translate(760 + (i - 3) * 50, 300 - ph * 200)
            c.drawCircle(0, 0, 26, paint('#3B82C4', 255 * math.sin(ph * math.pi)))
            text_mid(c, 'N', 0, 0, font('anton', 30), WHITE, 'c', a=255 * math.sin(ph * math.pi))
            c.restore()
        kp = e_io(prog(t, words_at(X, p.get('pass_at'), d * 0.5), 0.7))
        gauge(c, 1450, 600, 230, lerp(0.2, 0.92, kp), 'PROTEIN TEST', t)
        if kp > 0.95:
            stamp(c, 'PASS', 1450, 380, t, words_at(X, p.get('pass_at'), d * 0.5) + 0.7, 100, GREEN, -8)

def toon_kidney(c, t, d, p, X):
    radial_bg(c, '#3A1414', '#0E0505')
    k = pop(t, 0, 0.45)
    c.save(); c.translate(W / 2, H / 2 + 20); c.scale(k * 1.3, k * 1.3)
    kp = P()
    kp.moveTo(0, -260); kp.cubicTo(200, -270, 260, -60, 200, 120); kp.cubicTo(150, 260, -60, 290, -110, 170)
    kp.cubicTo(-140, 100, -30, 60, -40, 0); kp.cubicTo(-50, -60, -150, -80, -140, -160); kp.cubicTo(-120, -240, -60, -255, 0, -260); kp.close()
    c.drawPath(kp, paint('#B5453A'))
    c.drawPath(kp, paint('#7A2620', 255, 'stroke', 10))
    ns = int(clamp((t - 0.6) / max(0.5, d * 0.5)) * 9)
    rng = np.random.default_rng(7)
    for i in range(ns):
        x, y = rng.uniform(-30, 140), rng.uniform(-150, 160)
        s = rng.uniform(18, 34) * pop(t, 0.6 + i * 0.2, 0.25)
        st = P()
        for j in range(7):
            a = j / 7 * 2 * math.pi
            rr = s * (0.75 + 0.25 * rng.uniform())
            if j == 0: st.moveTo(x + rr * math.cos(a), y + rr * math.sin(a))
            else: st.lineTo(x + rr * math.cos(a), y + rr * math.sin(a))
        st.close()
        c.drawPath(st, paint('#F2E6C8')); c.drawPath(st, paint('#BFA97A', 255, 'stroke', 4))
    c.restore()
    pill(c, 'KIDNEY STONES', W / 2, 110, 52, YEL, INK, sc=pop(t, words_at(X, p.get('at_'), 0.5)))

# ------------------------------------------------------------------ REFUND
def toon_refund(c, t, d, p, X):
    c.clear(C(CREAM))
    n = int(clamp((t - 0.3) / 0.35, 0, 4))
    for i in range(4):
        ta = 0.3 + i * words_at(X, p.get('step'), 0.35)
        kk = pop(t, ta, 0.3)
        if kk <= 0: continue
        x = 420 + i * 360
        c.save(); c.translate(x, 470); c.scale(kk, kk); c.rotate(t * 30 + i * 40)
        c.drawCircle(0, 0, 150, paint('#D8DCE6')); c.drawCircle(0, 0, 150, paint('#A0A8B8', 255, 'stroke', 6))
        pp = skia.Paint(AntiAlias=True)
        pp.setShader(skia.GradientShader.MakeSweep(0, 0, [C('#FF9AA2'), C('#B5EAD7'), C('#C7CEEA'), C('#FFDAC1'), C('#FF9AA2')]))
        pp.setAlphaf(0.6)
        c.drawCircle(0, 0, 140, pp)
        c.drawCircle(0, 0, 28, paint(CREAM))
        c.restore()
        pill(c, '$15.99', x, 690, 46, GREEN, WHITE, sc=kk)
    kk = pop(t, words_at(X, p.get('max_at'), 2.0), 0.35)
    pill(c, 'UP TO 4 PER HOUSEHOLD', W / 2, 870, 48, INK, WHITE, sc=kk)
    pill(c, 'REFUND', W / 2, 140, 60, YEL, INK, sc=pop(t, 0.05))

# ------------------------------------------------------------------ SPIN-OFF BANKRUPTCY
def toon_spinoff(c, t, d, p, X):
    c.clear(C(CREAM))
    k = pop(t, 0, 0.4)
    # parent company block
    rrect(c, 260, 300, 560, 420, 20, '#C8102E' if False else '#3A3A3A', shadow=(0, 14, 30, 120))
    text_mid(c, 'J&J', 540, 470, font('anton', 140), WHITE, 'c')
    text_mid(c, 'PARENT COMPANY', 540, 620, font('anton', 44), '#BBBBBB', 'c')
    ks = e_out(prog(t, words_at(X, p.get('s_at'), 0.8), 0.7))
    x = lerp(540, 1350, ks)
    if ks > 0:
        rrect(c, x - 230, 330, 460, 360, 20, '#7A7A7A', shadow=(0, 14, 30, 120))
        text_mid(c, 'SPIN-OFF', x, 470, font('anton', 90), WHITE, 'c')
        text_mid(c, 'TALC CLAIMS', x, 590, font('anton', 44), YEL, 'c')
    kb = words_at(X, p.get('b_at'), d * 0.5)
    if t > kb:
        stamp(c, 'BANKRUPT', 1350, 520, t, kb, 110, RED, -10)
    if p.get('rejected'):
        for i in range(3):
            ra = words_at(X, p.get('rejected'), d * 0.6) + i * 0.3
            stamp(c, 'REJECTED', 600 + i * 380, 860, t, ra, 70, RED, [-8, 6, -4][i])


# ================================================================== CANDY TOONS
CHOC = '#6B3A1F'; CHOC_D = '#4A2412'; MILKW = '#F6EEDF'; CAPS = '#FFC72C'; CAPS_D = '#E0A800'

def egg_half(c, w, h, top=True, col=CHOC, inner=MILKW):
    pth = P()
    r = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
    if top: pth.addArc(r, 180, 180)
    else: pth.addArc(r, 0, 180)
    pth.close()
    c.drawPath(pth, paint(inner))
    c.save(); c.clipPath(pth)
    c.drawOval(skia.Rect.MakeXYWH(-w / 2 + 14, -h / 2 + 14, w - 28, h - 28), paint(col))
    c.restore()

def toy_fig(c, x, y, s=1.0, rot=0, col='#3BA0E8'):
    """tiny generic toy robot"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeXYWH(-30, -70, 60, 50), 12, 12, paint(col))
    c.drawCircle(-12, -48, 7, paint(WHITE)); c.drawCircle(12, -48, 7, paint(WHITE))
    c.drawCircle(-12, -48, 3, paint(INK)); c.drawCircle(12, -48, 3, paint(INK))
    c.drawLine(0, -70, 0, -88, paint(INK, 255, 'stroke', 4)); c.drawCircle(0, -90, 6, paint(RED))
    c.drawRoundRect(skia.Rect.MakeXYWH(-36, -18, 72, 60), 10, 10, paint(RED))
    c.drawRoundRect(skia.Rect.MakeXYWH(-30, 42, 22, 30), 6, 6, paint(col)); c.drawRoundRect(skia.Rect.MakeXYWH(8, 42, 22, 30), 6, 6, paint(col))
    c.drawRoundRect(skia.Rect.MakeXYWH(-56, -10, 18, 44), 8, 8, paint(col)); c.drawRoundRect(skia.Rect.MakeXYWH(38, -10, 18, 44), 8, 8, paint(col))
    c.restore()

def capsule(c, x, y, s=1.0, open_=0.0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.save(); c.translate(0, -open_ * 120); c.rotate(-open_ * 25)
    c.drawRoundRect(skia.Rect.MakeXYWH(-80, -110, 160, 110), 70, 70, paint(CAPS)); c.drawRect(skia.Rect.MakeXYWH(-80, -40, 160, 40), paint(CAPS))
    c.drawRoundRect(skia.Rect.MakeXYWH(-60, -95, 26, 60), 12, 12, paint(WHITE, 90))
    c.restore()
    c.drawRoundRect(skia.Rect.MakeXYWH(-80, 0, 160, 110), 70, 70, paint(CAPS_D)); c.drawRect(skia.Rect.MakeXYWH(-80, 0, 160, 40), paint(CAPS_D))
    c.restore()

def toon_egg(c, t, d, p, X):
    mode = p.get('mode', 'open')
    grid_bg(c, t, glow=(W / 2, H * 0.55, '#FF8A1F'), glow_r=640)
    if mode == 'open':
        k0 = pop(t, 0.0, 0.4)
        ko = e_out(prog(t, words_at(X, p.get('open_at'), 0.9), 0.6))
        kc = e_out(prog(t, words_at(X, p.get('toy_at'), 1.8), 0.5))
        c.save(); c.translate(W / 2, 600); c.scale(k0, k0); c.rotate(math.sin(t * 2) * 2)
        c.drawOval(skia.Rect.MakeXYWH(-230, 300, 460, 50), paint('#000000', 140, blur=20))
        # bottom half
        c.save(); c.translate(0, 0); egg_half(c, 440, 560, top=False); c.restore()
        if ko > 0.05:
            capsule(c, 0, -lerp(0, 190, ko), 0.95, open_=kc)
            if kc > 0.2:
                toy_fig(c, 0, -lerp(190, 420, kc), lerp(0.4, 1.5, kc), rot=math.sin(t * 3) * 8)
        c.save(); c.translate(lerp(0, -300, ko), lerp(0, -260, ko)); c.rotate(lerp(0, -40, ko)); egg_half(c, 440, 560, top=True); c.restore()
        c.restore()
        labs = [(p.get('l1', 'CHOCOLATE SHELL'), 0.2, (420, 300)), (p.get('l2', 'PLASTIC CAPSULE'), words_at(X, p.get('open_at'), 0.9) + 0.3, (1500, 420)), (p.get('l3', 'A TOY INSIDE'), words_at(X, p.get('toy_at'), 1.8) + 0.3, (1500, 240))]
        for s_, a_, (x_, y_) in labs:
            pill(c, s_, x_, y_, 44, YEL if s_ != labs[2][0] else RED, INK if s_ != labs[2][0] else WHITE, sc=pop(t, a_))
    elif mode == 'law':
        k0 = pop(t, 0.0, 0.4)
        c.save(); c.translate(W / 2 - 330, 600); c.scale(k0 * 0.9, k0 * 0.9)
        egg_half(c, 440, 560, top=False)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(-300, -400, 600, 400)); c.restore()
        egg_half(c, 440, 560, top=True)
        # x-ray window
        c.drawCircle(0, 0, 150, paint('#101418'))
        c.drawCircle(0, 0, 150, paint(WHITE, 255, 'stroke', 8))
        toy_fig(c, 0, 10, 1.3)
        c.restore()
        f = font('anton', 74)
        ka = e_out(prog(t, 0.25, 0.3)); kb = e_out(prog(t, words_at(X, p.get('b_at'), 1.0), 0.3))
        text(c, 'FOOD', 1270, 420, f, WHITE, 'c', a=255 * ka)
        text(c, '+', 1270, 520, f, YEL, 'c', a=255 * kb)
        text(c, 'NON-FOOD OBJECT', 1270, 620, f, RED, 'c', a=255 * kb)
        text(c, 'HIDDEN INSIDE', 1270, 720, font('anton', 60), WHITE, 'c', a=255 * kb)
        stamp(c, p.get('stamp', 'NOT ALLOWED'), 1270, 860, t, words_at(X, p.get('stamp_at'), d * 0.6), 100, RED, -8, p.get('stamp_sub'))
    elif mode == 'joy':
        k1 = pop(t, 0.0, 0.4); k2 = pop(t, words_at(X, p.get('b_at'), 0.8), 0.4)
        for side, k in ((0, k1), (1, k2)):
            if k <= 0: continue
            cx = 640 if side == 0 else 1280
            c.save(); c.translate(cx, 620); c.scale(k, k)
            # half-egg tub (white/pink)
            pth = P(); pth.addArc(skia.Rect.MakeXYWH(-200, -260, 400, 520), 0, 180); pth.close()
            c.drawPath(pth, paint('#F4F0EA'))
            c.drawRect(skia.Rect.MakeXYWH(-210, -14, 420, 28), paint(RED if side == 0 else '#3BA0E8'))
            if side == 0:
                c.drawOval(skia.Rect.MakeXYWH(-170, -50, 340, 80), paint('#E8D2B0'))
                for i in range(2): c.drawCircle(-50 + i * 100, -20, 32, paint(CHOC))
                c.drawRoundRect(skia.Rect.MakeXYWH(90, -230, 26, 200), 12, 12, paint('#F4F0EA', 255)); c.drawOval(skia.Rect.MakeXYWH(70, -270, 66, 80), paint('#F4F0EA'))
            else:
                capsule(c, 0, -40, 0.7)
                toy_fig(c, 0, -210, 0.9, rot=math.sin(t * 3) * 6)
            c.restore()
            pill(c, 'CANDY' if side == 0 else 'TOY', cx, 920, 46, YEL, INK, sc=k)
        if k2 > 0:
            c.drawLine(W / 2, 260, W / 2, 900, paint(WHITE, 200, 'stroke', 6))
            pill(c, p.get('title', 'TWO SEPARATE SEALED HALVES'), W / 2, 150, 46, GREEN, WHITE, sc=pop(t, words_at(X, p.get('b_at'), 0.8) + 0.3))

# ------------------------------------------------------------------ POP ROCKS
def toon_pop(c, t, d, p, X):
    mode = p.get('mode', 'crystal')
    radial_bg(c, '#3A1550', '#12061A')
    if mode == 'crystal':
        k = pop(t, 0, 0.4)
        c.save(); c.translate(W / 2 - 200, H / 2 + 20); c.scale(k * 1.6, k * 1.6); c.rotate(math.sin(t) * 3)
        pth = P(); pts = [(-180, -40), (-80, -170), (90, -150), (190, -20), (120, 150), (-110, 160)]
        pth.moveTo(*pts[0]); [pth.lineTo(*q) for q in pts[1:]]; pth.close()
        c.drawPath(pth, paint('#FF4FA3', 235)); c.drawPath(pth, paint('#FFFFFF', 120, 'stroke', 6))
        rng = np.random.default_rng(3)
        ts = words_at(X, p.get('burst_at'), d * 0.45)
        for i in range(26):
            bx, by = rng.uniform(-140, 140), rng.uniform(-120, 120)
            r = rng.uniform(8, 20)
            bt = ts + i * 0.06
            if t < bt:
                c.drawCircle(bx, by, r, paint(WHITE, 200, 'stroke', 3))
            elif t < bt + 0.25:
                q = (t - bt) / 0.25
                for a in range(8):
                    ang = a * math.pi / 4
                    c.drawLine(bx + math.cos(ang) * r * (1 + q), by + math.sin(ang) * r * (1 + q), bx + math.cos(ang) * r * (1 + 2.6 * q), by + math.sin(ang) * r * (1 + 2.6 * q), paint(YEL, 255 * (1 - q), 'stroke', 4))
        c.restore()
        pill(c, 'TRAPPED CO2 BUBBLES', 1380, 330, 44, YEL, INK, sc=pop(t, 0.35))
        if t > ts:
            f = font('anton', 150)
            for i in range(3):
                tt = ts + 0.15 + i * 0.35
                if t < tt: continue
                kk = e_back(prog(t, tt, 0.25))
                c.save(); c.translate(1300 + i * 140, 560 + i * 120); c.rotate(-10 + i * 9); c.scale(kk, kk)
                text(c, 'POP!', 0, 50, f, [YEL, '#FF4FA3', WHITE][i], 'c', stroke=INK, sw=12)
                c.restore()
    elif mode == 'myth':
        k1 = pop(t, 0.0); k2 = pop(t, words_at(X, p.get('b_at'), 0.7)); k3 = pop(t, words_at(X, p.get('c_at'), 1.4))
        f = font('anton', 84)
        # candy pack
        c.save(); c.translate(380, 520); c.scale(k1, k1); c.rotate(-6)
        rrect(c, -130, -180, 260, 360, 18, '#FF4FA3', shadow=(0, 10, 20, 150))
        text(c, 'POPPING', 0, -40, font('anton', 54), WHITE, 'c'); text(c, 'CANDY', 0, 30, font('anton', 64), YEL, 'c')
        c.restore()
        if k2 > 0:
            text(c, '+', 720, 560, font('anton', 170), YEL, 'c', a=255 * clamp(k2))
            c.save(); c.translate(1000, 520); c.scale(k2, k2)
            rrect(c, -95, -190, 190, 380, 30, '#D92B2B', shadow=(0, 10, 20, 150))
            c.drawRect(skia.Rect.MakeXYWH(-95, -60, 190, 120), paint(WHITE, 230)); text(c, 'SODA', 0, 25, font('anton', 66), '#D92B2B', 'c')
            c.restore()
        if k3 > 0:
            text(c, '=', 1300, 560, font('anton', 170), YEL, 'c', a=255 * clamp(k3))
            c.save(); c.translate(1600, 520); c.scale(k3, k3)
            for i in range(10):
                a = i * 36 + t * 40
                c.drawLine(0, 0, 200 * math.cos(math.radians(a)), 200 * math.sin(math.radians(a)), paint(YEL, 255, 'stroke', 16))
            c.drawCircle(0, 0, 120, paint('#FF7A1F'))
            text(c, 'BOOM?', 0, 30, font('anton', 90), WHITE, 'c', stroke=INK, sw=8)
            c.restore()
        if p.get('x_at') is not None:
            draw_x(c, 1600, 520, 190, t, words_at(X, p.get('x_at'), d * 0.7))
            pill(c, 'MYTH', 1600, 820, 54, RED, WHITE, sc=pop(t, words_at(X, p.get('x_at'), d * 0.7) + 0.2))

# ------------------------------------------------------------------ CANDY CIGARETTE
def toon_cig(c, t, d, p, X):
    radial_bg(c, '#2B3A4A', '#0D131A')
    k = pop(t, 0, 0.4)
    c.save(); c.translate(W / 2 - 120, H / 2 + 60); c.rotate(-14); c.scale(k, k)
    c.drawRoundRect(skia.Rect.MakeXYWH(-420, -32, 840, 64), 30, 30, paint('#FFFFFF'))
    c.drawRoundRect(skia.Rect.MakeXYWH(330, -32, 90, 64), 26, 26, paint('#E5322B'))
    c.drawRect(skia.Rect.MakeXYWH(330, -32, 20, 64), paint('#E5322B'))
    for i in range(14): c.drawCircle(-380 + i * 50, (i % 3 - 1) * 10, 4, paint('#E8E2D6'))
    c.restore()
    # powder 'smoke' puffs from tip
    tb = words_at(X, p.get('blow_at'), 0.6)
    if t > tb:
        rng = np.random.default_rng(5)
        for i in range(40):
            ph = ((t - tb) * 0.6 + i / 40) % 1
            ang = rng.uniform(-0.5, 0.4)
            x = 1180 + ph * 420 * math.cos(ang) + math.sin(t * 2 + i) * 20
            y = 330 - ph * 260 + rng.uniform(-30, 30)
            c.drawCircle(x, y, 18 + ph * 50, paint('#FFFFFF', 90 * (1 - ph), blur=10))
    pill(c, p.get('l1', 'CHALKY SUGAR STICK'), 520, 260, 44, YEL, INK, sc=pop(t, 0.3))
    pill(c, p.get('l2', 'POWDER "SMOKE"'), 1500, 830, 44, WHITE, INK, sc=pop(t, tb + 0.3))

# ------------------------------------------------------------------ JELLY CUP CHOKING
def toon_jelly(c, t, d, p, X):
    mode = p.get('mode', 'throat')
    c.clear(C(CREAM))
    if mode == 'compare':
        for side in (0, 1):
            cx = 560 if side == 0 else 1360
            k = pop(t, 0.1 + side * 0.2 if side == 0 else words_at(X, p.get('b_at'), 1.2), 0.4)
            if k <= 0: continue
            c.save(); c.translate(cx, 560); c.scale(k, k)
            u = clamp((t - (0.6 if side == 0 else words_at(X, p.get('b_at'), 1.2) + 0.4)) / 1.6)
            if side == 0:
                # gelatin melting
                hh = lerp(220, 70, u); ww = lerp(240, 380, u)
                c.drawRoundRect(skia.Rect.MakeXYWH(-ww / 2, 120 - hh, ww, hh), 60 * (1 - u) + 20, 60 * (1 - u) + 20, paint('#F2557A', 220))
                for i in range(4):
                    dy = ((t * 80 + i * 40) % 120) * u
                    c.drawOval(skia.Rect.MakeXYWH(-120 + i * 70, 130 + dy, 18, 28), paint('#F2557A', 200 * (1 - dy / 120)))
            else:
                wob = math.sin(t * 6) * 6
                c.drawRoundRect(skia.Rect.MakeXYWH(-120 - wob / 2, -100, 240 + wob, 220), 70, 70, paint('#E5322B', 240))
                c.drawRoundRect(skia.Rect.MakeXYWH(-80, -80, 50, 90), 25, 25, paint(WHITE, 110))
            c.drawLine(-260, 130, 260, 130, paint('#BBB0A0', 255, 'stroke', 8))
            c.restore()
            pill(c, 'GELATIN: MELTS' if side == 0 else 'KONJAC: STAYS FIRM', cx, 860, 44, GREEN if side == 0 else RED, WHITE, sc=k)
        pill(c, p.get('title', 'IN YOUR MOUTH'), W / 2, 110, 44, YEL, INK, sc=pop(t, 0.0))
        return
    # side-profile head + throat; jelly shoots back and blocks airway
    k0 = pop(t, 0, 0.4)
    ts = words_at(X, p.get('shoot_at'), d * 0.3)
    u = e_in(prog(t, ts, 0.5))
    c.save(); c.translate(820, 560); c.scale(k0, k0)
    # head
    c.drawCircle(0, -120, 230, paint(SKIN))
    hp = P(); hp.addArc(skia.Rect.MakeXYWH(-235, -355, 470, 470), 180, 200); c.drawPath(hp, paint(HAIR))
    c.drawCircle(150, -150, 16, paint(OUT))
    c.drawOval(skia.Rect.MakeXYWH(-60, -150, 70, 90), paint(SKIN_D))  # ear
    # neck
    c.drawRect(skia.Rect.MakeXYWH(-90, 60, 200, 360), paint(SKIN))
    # mouth cavity + throat (cutaway)
    c.drawRoundRect(skia.Rect.MakeXYWH(40, -20, 200, 90), 40, 40, paint('#8E2F3A'))
    thr = P(); thr.moveTo(80, 20); thr.cubicTo(20, 30, 10, 80, 10, 160); thr.lineTo(10, 420)
    c.drawPath(thr, paint('#8E2F3A', 255, 'stroke', 70))
    # airway (trachea) in front
    c.drawPath(thr, paint('#F7B7B7', 255, 'stroke', 30))
    # jelly blob
    if t > ts - 0.4:
        jx = lerp(330, 20, u); jy = lerp(20, 170, u)
        c.drawRoundRect(skia.Rect.MakeXYWH(jx - 45, jy - 40, 90, 80), 34, 34, paint('#E5322B'))
        c.drawRoundRect(skia.Rect.MakeXYWH(jx - 30, jy - 30, 22, 36), 10, 10, paint(WHITE, 120))
    # cup at lips
    kc = 1 - e_out(prog(t, ts + 0.3, 0.4))
    c.save(); c.translate(lerp(300, 460, 1 - kc), 20); c.rotate(-90)
    pc = P(); pc.moveTo(-70, -10); pc.lineTo(70, -10); pc.lineTo(50, 120); pc.lineTo(-50, 120); pc.close()
    c.drawPath(pc, paint('#FFFFFF', 220)); c.drawPath(pc, paint('#BBBBBB', 255, 'stroke', 4))
    c.restore()
    c.restore()
    if t > ts:
        pill(c, 'SQUEEZE', 1350, 300, 46, YEL, INK, sc=pop(t, ts - 0.2))
    if u >= 1:
        kb = words_at(X, p.get('block_at'), ts + 0.6)
        pill(c, p.get('lab', 'AIRWAY BLOCKED'), 1350, 700, 56, RED, WHITE, sc=pop(t, kb))
        arrow(c, 1200, 680, 900, 740, e_out(prog(t, kb, 0.4)), RED)

# ------------------------------------------------------------------ GUT (sugar alcohol)
def toon_gut(c, t, d, p, X):
    radial_bg(c, '#3A1E2A', '#12080C')
    k = pop(t, 0, 0.4)
    c.save(); c.translate(W / 2, H / 2 + 40); c.scale(k, k)
    # intestine as thick wavy tube
    pth = P(); pth.moveTo(-600, -150)
    for i in range(1, 7):
        pth.cubicTo(-600 + i * 200 - 100, -150 + (260 if i % 2 else -40), -600 + i * 200 - 60, -150 + (260 if i % 2 else -40), -600 + i * 200, -150 + (120 if i % 2 else 0))
    c.drawPath(pth, paint('#E98A9A', 255, 'stroke', 150))
    c.drawPath(pth, paint('#C9606F', 255, 'stroke', 110))
    # gummy bears travelling
    me = pth.__class__  # noqa
    meas = skia.PathMeasure(pth, False)
    L = meas.getLength()
    for i in range(5):
        u = ((t * 0.12 + i * 0.2) % 1)
        pos, tan = meas.getPosTan(u * L)
        c.drawCircle(pos.x(), pos.y(), 24, paint(['#FF4F4F', '#FFC72C', '#3DBE5A', '#FF8A1F', '#E5E5E5'][i], 230))
        c.drawCircle(pos.x() - 14, pos.y() - 18, 10, paint(['#FF4F4F', '#FFC72C', '#3DBE5A', '#FF8A1F', '#E5E5E5'][i], 230))
        c.drawCircle(pos.x() + 14, pos.y() - 18, 10, paint(['#FF4F4F', '#FFC72C', '#3DBE5A', '#FF8A1F', '#E5E5E5'][i], 230))
    # water drops flowing in
    tw = words_at(X, p.get('water_at'), 0.8)
    if t > tw:
        for i in range(14):
            ph = ((t - tw) * 0.8 + i / 14) % 1
            x = -560 + (i % 7) * 180
            y0 = -420 if i < 7 else 420
            y = lerp(y0, -60 if i < 7 else 120, ph)
            c.drawOval(skia.Rect.MakeXYWH(x - 12, y - 18, 24, 34), paint('#6EC6FF', 230 * (1 - ph * 0.6)))
    # fermentation bubbles
    tf = words_at(X, p.get('ferment_at'), 1.6)
    if t > tf:
        rng = np.random.default_rng(9)
        for i in range(30):
            ph = ((t - tf) * 0.7 + rng.uniform()) % 1
            x = rng.uniform(-560, 560); y = rng.uniform(-60, 160) - ph * 80
            c.drawCircle(x, y, 6 + ph * 14, paint(WHITE, 200 * (1 - ph), 'stroke', 3))
    c.restore()
    pill(c, 'NOT FULLY ABSORBED', W / 2, 120, 46, YEL, INK, sc=pop(t, 0.2))
    pill(c, 'PULLS IN WATER', 520, 940, 42, '#6EC6FF', INK, sc=pop(t, tw))
    pill(c, 'FERMENTS', 1400, 940, 42, RED, WHITE, sc=pop(t, tf))

# ------------------------------------------------------------------ LOOKALIKE (candy vs drug)
def bag(c, x, y, s, col, label, sub, rot=0, a=255):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    pth = P(); pth.moveTo(-170, -230); pth.lineTo(170, -230); pth.lineTo(190, 230); pth.lineTo(-190, 230); pth.close()
    c.drawPath(pth, paint('#000000', 120, blur=20))
    c.drawPath(pth, paint(col, a))
    for i in range(10): c.drawLine(-170 + i * 38, -230, -160 + i * 38, -200, paint(WHITE, 90, 'stroke', 3))
    text(c, label, 0, -40, font('anton', 96), WHITE, 'c', stroke=INK, sw=8)
    text(c, sub, 0, 40, font('archivo', 34), YEL, 'c')
    for i in range(5):
        c.drawCircle(-110 + i * 55, 140 + math.sin(i) * 10, 26, paint(['#FF4F4F', '#FFC72C', '#3DBE5A', '#FF8A1F', '#B04FFF'][i]))
    c.restore()

def bottle_juice(c, x, y, s, col, label, sub):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -140, -200, 280, 400, 26, col, shadow=(0, 12, 24, 150))
    c.drawRect(skia.Rect.MakeXYWH(60, -260, 20, 80), paint(WHITE))
    text(c, label, 0, -20, font('anton', 76), WHITE, 'c', stroke=INK, sw=6)
    text(c, sub, 0, 50, font('archivo', 30), YEL, 'c')
    c.drawCircle(-60, 120, 34, paint('#FFC72C')); c.drawCircle(10, 130, 30, paint('#FF4F4F')); c.drawCircle(70, 115, 26, paint('#3DBE5A'))
    c.restore()

def toon_lookalike(c, t, d, p, X):
    kind = p.get('kind', 'bag')
    grid_bg(c, t, glow=(W / 2, H * 0.55, '#B04FFF'), glow_r=700)
    k1 = pop(t, 0.0, 0.4); k2 = pop(t, 0.25, 0.4)
    tr = words_at(X, p.get('reveal_at'), d * 0.55)
    kr = e_out(prog(t, tr, 0.35))
    draw = bag if kind == 'bag' else bottle_juice
    l1, s1 = p.get('a', ('GUMMIES', 'FRUIT FLAVOR'))
    for i, (kk, x) in enumerate(((k1, 600), (k2, 1320))):
        if kk <= 0: continue
        draw(c, x, 560, kk * 1.15, p.get('col', '#E5322B'), l1, s1, *(( [-4 if i == 0 else 4] ) if kind == 'bag' else []))
    pill(c, p.get('q', 'WHICH ONE IS CANDY?'), W / 2, 120, 50, YEL, INK, sc=pop(t, 0.35))
    if kr > 0:
        pill(c, p.get('ra', 'CANDY'), 600, 930, 50, GREEN, WHITE, sc=kr)
        pill(c, p.get('rb', 'THC EDIBLE'), 1320, 930, 50, RED, WHITE, sc=kr)
        stamp(c, p.get('stamp', 'DRUG'), 1320, 560, t, tr + 0.15, 130, RED, -12)

# ------------------------------------------------------------------ PIXY STRAW + CYANIDE
def toon_straw(c, t, d, p, X):
    radial_bg(c, '#2A1010', '#0A0404')
    k = pop(t, 0, 0.4)
    tc = words_at(X, p.get('cy_at'), 1.0); kc = e_out(prog(t, tc, 0.6))
    ts = words_at(X, p.get('staple_at'), 2.0); ks = pop(t, ts, 0.25)
    c.save(); c.translate(W / 2, H / 2 + 40); c.rotate(-8); c.scale(k, k)
    L, Wd = 1400, 90
    c.drawRoundRect(skia.Rect.MakeXYWH(-L / 2, -Wd / 2, L, Wd), 20, 20, paint('#F4EFE4'))
    cols = ['#FF4FA3', '#3BA0E8', '#FFC72C', '#3DBE5A']
    for i in range(0, int(L), 70):
        c.drawRect(skia.Rect.MakeXYWH(-L / 2 + i, -Wd / 2, 30, Wd), paint(cols[(i // 70) % 4], 200))
    # top section (right end) turns into poison
    seg = 260
    if kc > 0:
        c.drawRoundRect(skia.Rect.MakeXYWH(L / 2 - seg, -Wd / 2, seg, Wd), 20, 20, paint('#7A0F0F', 255 * kc))
        text(c, 'CN', L / 2 - seg / 2, 22, font('anton', 64), WHITE, 'c', a=255 * kc)
        c.drawLine(L / 2 - seg, -Wd / 2 - 40, L / 2, -Wd / 2 - 40, paint(YEL, 255 * kc, 'stroke', 6))
        text(c, 'TOP 2 INCHES', L / 2 - seg / 2, -Wd / 2 - 60, font('anton', 44), YEL, 'c', a=255 * kc)
    if ks > 0:
        c.save(); c.translate(L / 2 - 20, 0); c.scale(ks, ks)
        c.drawLine(0, -70, 0, 70, paint('#C8C8C8', 255, 'stroke', 10)); c.drawLine(-14, -70, 0, -70, paint('#C8C8C8', 255, 'stroke', 10)); c.drawLine(-14, 70, 0, 70, paint('#C8C8C8', 255, 'stroke', 10))
        c.restore()
    c.restore()
    pill(c, p.get('l1', '21-INCH CANDY STRAW'), W / 2, 200, 48, YEL, INK, sc=pop(t, 0.2))
    if ks > 0: pill(c, 'STAPLED SHUT', 1450, 860, 46, RED, WHITE, sc=ks)
    if kc > 0: pill(c, 'CYANIDE', 520, 860, 52, RED, WHITE, sc=pop(t, tc + 0.2))
