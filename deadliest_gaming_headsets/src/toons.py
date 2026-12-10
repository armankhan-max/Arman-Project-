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


# ==================================================================================== HEADSETS TOPIC
def person_side(c, x, y, s=1.0, lean=0.0, headset=None, skin='#E8B48E', shirt='#3B5B8C', t=0.0):
    """flat side-profile person (bust), facing right. lean in degrees (forward = +)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeXYWH(-120, 60, 240, 300), 90, 90, paint(shirt))
    c.save(); c.translate(0, 70); c.rotate(lean)
    c.drawRoundRect(skia.Rect.MakeXYWH(-34, -70, 68, 90), 20, 20, paint(skin))          # neck
    c.drawCircle(10, -150, 95, paint(skin))                                                # head
    hp = P(); hp.moveTo(-85, -150); hp.cubicTo(-90, -260, 90, -280, 105, -170); hp.lineTo(40, -200); hp.cubicTo(0, -190, -40, -160, -85, -150); hp.close()
    c.drawPath(hp, paint('#3A2A20'))
    c.drawCircle(95, -150, 10, paint(skin))  # nose bump
    if headset == 'audio':
        band = P(); band.addArc(skia.Rect.MakeXYWH(-95, -260, 200, 200), 180, 180)
        c.drawPath(band, paint('#1E1E22', 255, 'stroke', 22))
        c.drawRoundRect(skia.Rect.MakeXYWH(-40, -200, 70, 110), 30, 30, paint('#1E1E22'))
        c.drawRoundRect(skia.Rect.MakeXYWH(-30, -188, 50, 86), 22, 22, paint(RED))
    elif headset == 'vr':
        c.drawRoundRect(skia.Rect.MakeXYWH(40, -205, 110, 90), 22, 22, paint('#F2F2F2'))
        c.drawRoundRect(skia.Rect.MakeXYWH(40, -205, 110, 90), 22, 22, paint('#9A9A9A', 255, 'stroke', 5))
        c.drawLine(-90, -170, 45, -165, paint('#444444', 255, 'stroke', 18))
    else:
        c.drawCircle(70, -165, 10, paint(OUT))
    c.restore()
    c.restore()

def toon_vboy(c, t, d, p, X):
    """Virtual Boy on its stand + a hunched player; symptom pills pop on words"""
    c.clear(C(CREAM))
    k = pop(t, 0.0, 0.4)
    # table
    c.drawRoundRect(skia.Rect.MakeXYWH(120, 760, 1000, 40), 12, 12, paint('#B98A5A'))
    c.drawRect(skia.Rect.MakeXYWH(180, 800, 30, 200), paint('#8E6640')); c.drawRect(skia.Rect.MakeXYWH(1030, 800, 30, 200), paint('#8E6640'))
    # device on bipod
    c.save(); c.translate(760, 560); c.scale(k, k)
    c.drawLine(-60, 40, -110, 200, paint('#2A2A2A', 255, 'stroke', 16)); c.drawLine(60, 40, 110, 200, paint('#2A2A2A', 255, 'stroke', 16))
    body = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-190, -70, 380, 120), 40, 40)
    c.drawRRect(body, paint('#B5121B')); c.drawRect(skia.Rect.MakeXYWH(-190, -10, 380, 60), paint('#202020'))
    c.drawRoundRect(skia.Rect.MakeXYWH(-205, -80, 80, 140), 30, 30, paint('#202020'))
    c.restore()
    lean = lerp(0, 24, e_io(prog(t, 0.3, 1.2)))
    person_side(c, 470, 520, 1.15 * k, lean=lean, t=t)
    # red view bubble
    kb = pop(t, 0.5, 0.4)
    if kb > 0:
        c.save(); c.translate(1440, 330); c.scale(kb, kb)
        c.drawRoundRect(skia.Rect.MakeXYWH(-300, -170, 600, 340), 30, 30, paint('#000000'))
        pr = paint('#FF1A1A', 230, 'stroke', 4)
        for i in range(9):
            z = ((t * 0.6 + i / 9) % 1)
            w = lerp(40, 560, z); h = lerp(20, 300, z)
            c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), paint('#FF1A1A', 255 * z, 'stroke', 3))
        for i in range(-4, 5):
            c.drawLine(0, 0, i * 70, 170, pr)
        text(c, 'RED ON BLACK', 0, 150, font('anton', 40), '#FF1A1A', 'c')
        c.restore()
    for i, (s_, at) in enumerate(p.get('syms', [])):
        ta = words_at(X, at, 0.8 + 0.5 * i)
        pill(c, s_, 1440, 600 + i * 92, 46, RED if i % 2 == 0 else INK, WHITE, sc=pop(t, ta), rot=[-3, 2, -2, 3][i % 4])
    if p.get('title'): pill(c, p['title'], W / 2, 80, 44, YEL, INK, sc=pop(t, 0.05))

def battery_cell(c, x, y, s, heat, swell, t, label='Li-ion'):
    c.save(); c.translate(x, y); c.scale(s, s)
    col = C('#3DBE5A') if heat < 0.4 else (C('#E8B43A') if heat < 0.75 else C('#E5322B'))
    bw = 220 * (1 + 0.22 * swell); bh = 420
    c.drawRoundRect(skia.Rect.MakeXYWH(-40, -bh / 2 - 34, 80, 40), 10, 10, paint('#888888'))
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-bw / 2, -bh / 2, bw, bh), 60 + 40 * swell, 60 + 40 * swell)
    c.drawRRect(rr, paint('#2A2A2E'))
    c.save(); c.clipRRect(rr)
    lvl = 0.75
    pp = skia.Paint(AntiAlias=True, Color=col)
    c.drawRect(skia.Rect.MakeXYWH(-bw / 2, bh / 2 - bh * lvl, bw, bh * lvl), pp)
    c.restore()
    c.drawRRect(rr, paint('#111111', 255, 'stroke', 10))
    text_mid(c, label, 0, 0, font('anton', 54), WHITE, 'c')
    c.restore()

def flames(c, x, y, s, t, a=255):
    for i in range(7):
        ph = (t * 2.2 + i * 0.37) % 1
        fx = x + (i - 3) * 38 * s
        fh = (120 + 80 * math.sin(i * 1.7 + t * 9)) * s * (1 - ph * 0.3)
        pth = P(); pth.moveTo(fx - 34 * s, y); pth.quadTo(fx - 30 * s, y - fh * 0.6, fx, y - fh); pth.quadTo(fx + 30 * s, y - fh * 0.6, fx + 34 * s, y); pth.close()
        c.drawPath(pth, paint('#FF7A1A', a * 0.9))
        pth2 = P(); pth2.moveTo(fx - 18 * s, y); pth2.quadTo(fx - 14 * s, y - fh * 0.35, fx, y - fh * 0.55); pth2.quadTo(fx + 14 * s, y - fh * 0.35, fx + 18 * s, y); pth2.close()
        c.drawPath(pth2, paint('#FFD23A', a))

def thermometer(c, x, y, v, t):
    c.drawRoundRect(skia.Rect.MakeXYWH(x - 30, y - 300, 60, 330), 30, 30, paint(WHITE))
    c.drawRoundRect(skia.Rect.MakeXYWH(x - 30, y - 300, 60, 330), 30, 30, paint(INK, 255, 'stroke', 6))
    col = '#3DBE5A' if v < 0.4 else ('#E8B43A' if v < 0.75 else '#E5322B')
    c.drawCircle(x, y + 40, 52, paint(col)); c.drawCircle(x, y + 40, 52, paint(INK, 255, 'stroke', 6))
    hh = 280 * v
    c.drawRoundRect(skia.Rect.MakeXYWH(x - 14, y + 20 - hh, 28, hh + 20), 14, 14, paint(col))

def toon_battery(c, t, d, p, X):
    """lithium cell heats, swells, catches fire"""
    c.clear(C(CREAM))
    k = pop(t, 0.0, 0.4)
    th = words_at(X, p.get('heat_at'), 0.4)
    heat = e_io(prog(t, th, max(0.8, d * 0.45)))
    sw = e_io(prog(t, words_at(X, p.get('swell_at'), th + 0.6), 0.7)) if p.get('swell', True) else 0
    shake = (math.sin(t * 70) * 6 * heat) if heat > 0.6 else 0
    battery_cell(c, W / 2 - 120 + shake, 560, 1.15 * k, heat, sw, t, p.get('label', 'Li-ion'))
    fa = words_at(X, p.get('fire_at'), d * 0.7) if p.get('fire', True) else 99
    if t > fa:
        kf = e_out(prog(t, fa, 0.4))
        c.drawCircle(W / 2 - 120, 330, 260 * kf, paint('#FF6A00', 70 * kf, blur=60))
        flames(c, W / 2 - 120, 330, 1.3 * kf, t)
        pill(c, p.get('fire_lab', 'THERMAL RUNAWAY'), W / 2 - 120, 940, 50, RED, WHITE, sc=pop(t, fa + 0.15))
    thermometer(c, 1420, 620, heat, t)
    tags = p.get('tags', [])
    for i, (s_, at) in enumerate(tags):
        pill(c, s_, 300, 300 + i * 110, 42, [RED, INK, '#E8B43A'][i % 3], WHITE, sc=pop(t, words_at(X, at, 0.6 + 0.4 * i)), rot=[-4, 3, -2][i % 3])
    if p.get('title'): pill(c, p['title'], W / 2, 80, 44, YEL, INK, sc=pop(t, 0.05))

def toon_shock(c, t, d, p, X):
    """wall socket -> charger -> cable -> phone -> earbud wire -> person"""
    c.clear(C(CREAM))
    k = pop(t, 0.0, 0.4)
    fail = words_at(X, p.get('fail_at'), d * 0.45)
    kf = prog(t, fail, 0.25)
    # wall + socket
    c.drawRect(skia.Rect.MakeXYWH(0, 0, 150, H), paint('#D9CFC0'))
    c.drawRoundRect(skia.Rect.MakeXYWH(60, 440, 140, 180), 20, 20, paint(WHITE)); c.drawRoundRect(skia.Rect.MakeXYWH(60, 440, 140, 180), 20, 20, paint('#888', 255, 'stroke', 5))
    c.drawCircle(105, 530, 12, paint(INK)); c.drawCircle(155, 530, 12, paint(INK))
    # charger brick
    cx0 = 330
    c.save(); c.translate(cx0, 530); c.scale(k, k)
    c.drawRoundRect(skia.Rect.MakeXYWH(-110, -80, 220, 160), 24, 24, paint('#F4F4F4' if kf <= 0 else '#F4F4F4'))
    c.drawRoundRect(skia.Rect.MakeXYWH(-110, -80, 220, 160), 24, 24, paint('#777', 255, 'stroke', 5))
    text_mid(c, 'CHARGER', 0, 0, font('anton', 40), INK, 'c')
    if kf > 0:
        pc = paint(INK, 255, 'stroke', 6)
        c.drawLine(-60, -80, -20, -20, pc); c.drawLine(-20, -20, -50, 30, pc); c.drawLine(-50, 30, 10, 80, pc)
    c.restore()
    # cable path to phone
    cab = P(); cab.moveTo(440, 530); cab.cubicTo(600, 700, 760, 360, 900, 520)
    c.drawPath(cab, paint('#333333', 255, 'stroke', 12))
    # phone
    c.save(); c.translate(980, 520)
    c.drawRoundRect(skia.Rect.MakeXYWH(-80, -150, 160, 300), 24, 24, paint('#1E1E22'))
    c.drawRoundRect(skia.Rect.MakeXYWH(-68, -132, 136, 250), 14, 14, paint('#3B82C4'))
    c.restore()
    # earphone wire to head
    wire = P(); wire.moveTo(980, 370); wire.cubicTo(1050, 200, 1250, 260, 1380, 420)
    c.drawPath(wire, paint(WHITE, 255, 'stroke', 9)); c.drawPath(wire, paint('#999', 255, 'stroke', 2))
    person_side(c, 1560, 520, 1.0, lean=-4, headset=None, t=t)
    c.drawCircle(1500, 430, 22, paint(WHITE)); c.drawCircle(1500, 430, 22, paint('#999', 255, 'stroke', 3))
    # voltage labels
    if kf <= 0:
        pill(c, p.get('safe', '≈ 5 VOLTS'), 980, 760, 48, GREEN, WHITE, sc=pop(t, words_at(X, p.get('safe_at'), 0.5)))
    else:
        pill(c, p.get('bad', 'MAINS VOLTAGE'), 640, 800, 52, RED, WHITE, sc=pop(t, fail))
        # current pulses travelling
        for path_, off in ((cab, 0.0), (wire, 0.5)):
            meas = skia.PathMeasure(path_, False)
            L = meas.getLength()
            for j in range(4):
                u = ((t - fail) * 1.4 + j / 4 + off) % 1
                pos, tan = meas.getPosTan(L * u)
                c.drawCircle(pos.x(), pos.y(), 26, paint('#FFD23A', 120, blur=10)); c.drawCircle(pos.x(), pos.y(), 12, paint('#FFE680'))
        # bolt at head
        if t > fail + 0.6:
            kb = pop(t, fail + 0.6, 0.25)
            c.save(); c.translate(1640, 230); c.scale(kb, kb)
            bp = P(); bp.moveTo(0, -90); bp.lineTo(-50, 10); bp.lineTo(-5, 10); bp.lineTo(-30, 100); bp.lineTo(55, -20); bp.lineTo(8, -20); bp.lineTo(30, -90); bp.close()
            c.drawPath(bp, paint('#FFD23A')); c.drawPath(bp, paint(INK, 255, 'stroke', 5))
            c.restore()
    if p.get('title'): pill(c, p['title'], W / 2, 80, 44, YEL, INK, sc=pop(t, 0.05))

def toon_room(c, t, d, p, X):
    """top-down living room, VR player wanders into a glass table"""
    c.clear(C('#E9DFCF'))
    k = pop(t, 0.0, 0.4)
    # walls
    c.drawRect(skia.Rect.MakeXYWH(300, 120, 1320, 840), paint('#F6EFE2'))
    c.drawRect(skia.Rect.MakeXYWH(300, 120, 1320, 840), paint('#5A4E44', 255, 'stroke', 26))
    # sofa, tv
    c.drawRoundRect(skia.Rect.MakeXYWH(380, 780, 520, 140), 30, 30, paint('#7A8FB8'))
    c.drawRoundRect(skia.Rect.MakeXYWH(1100, 150, 360, 40), 8, 8, paint('#222'))
    # glass table
    hit = words_at(X, p.get('hit_at'), d * 0.6)
    tx, ty, tw, th = 1060, 520, 300, 180
    broke = t > hit
    c.drawRoundRect(skia.Rect.MakeXYWH(tx, ty, tw, th), 10, 10, paint('#9FD8F0', 170))
    c.drawRoundRect(skia.Rect.MakeXYWH(tx, ty, tw, th), 10, 10, paint('#4AA3C8', 255, 'stroke', 6))
    if not broke:
        pill(c, 'GLASS TABLE', tx + tw / 2, ty + th + 50, 34, WHITE, INK, sc=pop(t, words_at(X, p.get('table_at'), 0.6)))
    # path
    pts = [(560, 400), (700, 340), (860, 480), (980, 560), (tx + 60, ty + 80)]
    path = P(); path.moveTo(*pts[0])
    for q in pts[1:]: path.lineTo(*q)
    meas = skia.PathMeasure(path, False); L = meas.getLength()
    u = e_io(prog(t, 0.3, max(0.5, hit - 0.3)))
    pe = paint('#B9AC98', 255, 'stroke', 6); pe.setPathEffect(skia.DashPathEffect.Make([16, 14], 0))
    c.drawPath(path, pe)
    pos, tan = meas.getPosTan(L * u)
    # person top-down: shoulders + head + headset
    ang = math.degrees(math.atan2(tan.y(), tan.x()))
    c.save(); c.translate(pos.x(), pos.y()); c.rotate(ang + 90); c.scale(k, k)
    if broke: c.rotate(30 * e_out(prog(t, hit, 0.3)))
    c.drawOval(skia.Rect.MakeXYWH(-70, -30, 140, 60), paint('#C0504D'))
    c.drawCircle(0, 0, 36, paint('#3A2A20'))
    c.drawRoundRect(skia.Rect.MakeXYWH(-34, -46, 68, 30), 10, 10, paint(WHITE)); c.drawRoundRect(skia.Rect.MakeXYWH(-34, -46, 68, 30), 10, 10, paint(INK, 255, 'stroke', 3))
    c.restore()
    if broke:
        kb = e_out(prog(t, hit, 0.3))
        rng = np.random.default_rng(3)
        cxh, cyh = tx + 80, ty + 90
        for i in range(14):
            a = rng.uniform(0, 2 * math.pi); r = rng.uniform(60, 200) * kb
            c.drawLine(cxh, cyh, cxh + r * math.cos(a), cyh + r * math.sin(a) * 0.7, paint('#2A6F8F', 255, 'stroke', 4))
        c.drawCircle(cxh, cyh, 220 * kb, paint(RED, 60 * (1 - prog(t, hit, 1.2)), blur=30))
        stamp(c, p.get('stamp', 'FATAL'), 1350, 830, t, hit + 0.25, 110, RED, -8)
    # "inside the headset" bubble
    if p.get('bubble', True):
        kb2 = pop(t, words_at(X, p.get('bubble_at'), 0.5), 0.4)
        if kb2 > 0:
            c.save(); c.translate(560, 260); c.scale(kb2, kb2)
            c.drawRoundRect(skia.Rect.MakeXYWH(-200, -100, 400, 200), 30, 30, paint('#1A1F3A'))
            for i in range(30):
                rng2 = (i * 97) % 360
                c.drawCircle(-180 + (i * 53) % 360, -80 + (i * 37) % 160, 3, paint(WHITE, 200))
            c.drawCircle(80, 20, 50, paint('#6A7BFF'))
            text(c, "WHAT HE SEES", 0, 90, font('anton', 30), YEL, 'c')
            c.restore()
    if p.get('title'): pill(c, p['title'], W / 2, 60, 40, YEL, INK, sc=pop(t, 0.05))

def hair_cell(c, x, y, s, bend, dead, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    body = '#F2A7A0' if dead < 0.5 else '#BDB4AE'
    c.drawRoundRect(skia.Rect.MakeXYWH(-45, 0, 90, 200), 40, 40, paint(body))
    c.drawCircle(0, 140, 22, paint('#C9605A' if dead < 0.5 else '#8E8680'))
    for j, hgt in enumerate((70, 95, 120)):
        xx = -25 + j * 25
        if dead >= 0.5:
            # broken stubs lying down
            c.drawLine(xx, 0, xx + 30, 12, paint('#8E8680', 255, 'stroke', 9))
            continue
        a = math.radians(bend * 25 + math.sin(t * 8 + j) * bend * 6)
        c.drawLine(xx, 0, xx + hgt * math.sin(a), -hgt * math.cos(a), paint('#7A3C38', 255, 'stroke', 9))
    c.restore()

def toon_ear(c, t, d, p, X):
    """inner-ear hair cells: loud sound bends them, some die and never grow back"""
    radial_bg(c, '#2A3248', '#10141E')
    k = pop(t, 0.0, 0.4)
    la = words_at(X, p.get('loud_at'), 0.4)
    amp = lerp(0.25, 1.0, e_io(prog(t, la, 0.6)))
    # sound wave
    wp = P()
    for i in range(0, 201):
        x = 120 + i * 8.4
        y = 260 + math.sin(i * 0.25 - t * 14) * 110 * amp * (0.6 + 0.4 * math.sin(i * 0.05))
        if i == 0: wp.moveTo(x, y)
        else: wp.lineTo(x, y)
    c.drawPath(wp, paint(YEL if amp < 0.7 else RED, 255 * k, 'stroke', 8))
    da = words_at(X, p.get('dmg_at'), d * 0.55)
    dead_set = {1, 3, 4, 6}
    for i in range(8):
        dead = 1.0 if (i in dead_set and t > da + i * 0.08) else 0.0
        hair_cell(c, 330 + i * 180, 620, 1.2 * k, amp if dead < 0.5 else 0, dead, t)
    c.drawRect(skia.Rect.MakeXYWH(200, 860, 1520, 30), paint('#C9B7A8', 200 * k))
    pill(c, p.get('label', 'HAIR CELLS IN YOUR INNER EAR'), W / 2, 980, 42, WHITE, INK, sc=pop(t, 0.3))
    if t > da:
        stamp(c, p.get('stamp', "DON'T GROW BACK"), W / 2, 470, t, da + 0.4, 96, RED, -6)

def toon_db(c, t, d, p, X):
    """three kids' headphones vs the 85 dB line; one blows through it"""
    c.clear(C(CREAM))
    x0, x1 = 360, 1620
    ybase, ytop = 900, 180
    def yv(db): return ybase - (db - 40) / (110 - 40) * (ybase - ytop)
    for db in range(40, 111, 10):
        c.drawLine(x0 - 30, yv(db), x1, yv(db), paint('#E2D8C8', 255, 'stroke', 2))
        text(c, f'{db}', x0 - 50, yv(db) + 12, font('anton', 34), '#9A8F7A', 'r')
    text(c, 'dB', x0 - 50, ytop - 40, font('anton', 40), INK, 'r')
    vals = p.get('vals', [(78, 'A'), (83, 'B'), (101, 'C')])
    for i, (v, lab) in enumerate(vals):
        at = words_at(X, p.get('over_at') if v > 85 else None, 0.4 + 0.35 * i) if v > 85 else 0.4 + 0.35 * i
        kk = e_out(prog(t, at, 0.8))
        x = x0 + 200 + i * 400
        hh = (ybase - yv(v)) * kk
        col = GREEN if v <= 85 else RED
        rrect(c, x - 90, ybase - hh, 180, hh, 10, col)
        # headphone icon on top
        c.save(); c.translate(x, ybase - hh - 70)
        pa = P(); pa.addArc(skia.Rect.MakeXYWH(-60, -60, 120, 120), 180, 180)
        c.drawPath(pa, paint(INK, 255, 'stroke', 14)); c.drawRoundRect(skia.Rect.MakeXYWH(-74, -4, 34, 56), 14, 14, paint(['#F49A9A', '#7FB6E8', '#F6C744'][i % 3]))
        c.drawRoundRect(skia.Rect.MakeXYWH(40, -4, 34, 56), 14, 14, paint(['#F49A9A', '#7FB6E8', '#F6C744'][i % 3]))
        c.restore()
        if kk > 0.95 and v > 85:
            pill(c, f'{v} dB', x, ybase - hh + 60, 46, WHITE, RED, sc=pop(t, at + 0.8))
    yl = yv(85)
    pe = paint(RED, 255, 'stroke', 7); pe.setPathEffect(skia.DashPathEffect.Make([22, 14], 0))
    c.drawLine(x0 - 30, yl, x1, yl, pe)
    pill(c, p.get('limit', '85 dB LIMIT ON THE BOX'), x1 - 230, yl - 46, 34, RED, WHITE, sc=pop(t, 0.2))
    if p.get('title'): pill(c, p['title'], W / 2, 80, 44, YEL, INK, sc=pop(t, 0.05))

def toon_face(c, t, d, p, X):
    """front face wearing a VR headset; headset lifts to reveal an irritated ring"""
    c.clear(C(CREAM))
    k = pop(t, 0.0, 0.4)
    off = words_at(X, p.get('off_at'), d * 0.35)
    ko = e_io(prog(t, off, 0.6))
    cx, cy = W / 2, 560
    c.save(); c.translate(cx, cy); c.scale(k, k)
    c.drawRoundRect(skia.Rect.MakeXYWH(-150, 230, 300, 200), 60, 60, paint('#3B5B8C'))
    c.drawRect(skia.Rect.MakeXYWH(-50, 180, 100, 90), paint('#E8B48E'))
    c.drawOval(skia.Rect.MakeXYWH(-200, -260, 400, 500), paint('#E8B48E'))
    hp = P(); hp.moveTo(-205, -40); hp.cubicTo(-230, -330, 230, -330, 205, -40); hp.cubicTo(150, -200, -150, -200, -205, -40); hp.close()
    c.drawPath(hp, paint('#3A2A20'))
    # rash ring (revealed)
    if ko > 0.2:
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-185, -110, 370, 150), 60, 60)
        c.drawRRect(rr, paint('#E0574F', 150 * ko, 'stroke', 34))
        rng = np.random.default_rng(5)
        for i in range(40):
            a = rng.uniform(0, 2 * math.pi)
            x = 185 * math.cos(a) * rng.uniform(0.85, 1.05); y = -35 + 80 * math.sin(a) * rng.uniform(0.85, 1.1)
            c.drawCircle(x, y, rng.uniform(5, 11), paint('#C0392B', 220 * ko))
    # eyes, mouth
    for ex in (-80, 80):
        c.drawCircle(ex, -35, 16, paint(OUT))
    pm = P(); pm.addArc(skia.Rect.MakeXYWH(-50, 70, 100, 60), 200 if ko > 0.5 else 20, 140)
    c.drawPath(pm, paint(OUT, 255, 'stroke', 8))
    # headset
    hy = lerp(0, -460, ko)
    c.save(); c.translate(0, hy)
    c.drawRoundRect(skia.Rect.MakeXYWH(-230, -140, 460, 200), 60, 60, paint('#F4F4F4'))
    c.drawRoundRect(skia.Rect.MakeXYWH(-230, -140, 460, 200), 60, 60, paint('#A0A0A0', 255, 'stroke', 6))
    c.drawRoundRect(skia.Rect.MakeXYWH(-200, 40, 400, 26), 12, 12, paint('#2A2A2A'))
    c.drawCircle(-120, -40, 10, paint('#2A2A2A')); c.drawCircle(120, -40, 10, paint('#2A2A2A'))
    c.restore()
    c.restore()
    for i, (s_, at) in enumerate(p.get('tags', [])):
        ta = words_at(X, at, off + 0.5 + 0.35 * i)
        pill(c, s_, [380, 1540, 380, 1540, 380, 1540][i % 6], 330 + (i // 2) * 170, 46, RED, WHITE, sc=pop(t, ta), rot=[-4, 4][i % 2])
    if p.get('title'): pill(c, p['title'], W / 2, 80, 44, YEL, INK, sc=pop(t, 0.05))

def hexagon(c, x, y, r, col, a=255, sw=0):
    pth = P()
    for i in range(6):
        ang = math.radians(60 * i + 30)
        if i == 0: pth.moveTo(x + r * math.cos(ang), y + r * math.sin(ang))
        else: pth.lineTo(x + r * math.cos(ang), y + r * math.sin(ang))
    pth.close()
    c.drawPath(pth, paint(col, a, 'stroke', sw) if sw else paint(col, a))

def toon_chem(c, t, d, p, X):
    """ear-cup plastic -> molecules drifting to skin; heat + sweat speed it up"""
    c.clear(C(CREAM))
    k = pop(t, 0.0, 0.4)
    # skin side (right)
    c.drawRect(skia.Rect.MakeXYWH(1180, 0, 740, H), paint('#E8B48E'))
    c.drawRect(skia.Rect.MakeXYWH(1180, 0, 24, H), paint('#D9A07A'))
    text(c, 'SKIN', 1550, 160, font('anton', 70), '#9C5E3C', 'c')
    # ear cup (left)
    c.save(); c.translate(560, 540); c.scale(k, k)
    c.drawRoundRect(skia.Rect.MakeXYWH(-260, -340, 420, 680), 140, 140, paint('#2A2A2E'))
    c.drawRoundRect(skia.Rect.MakeXYWH(120, -300, 140, 600), 70, 70, paint('#4A4A50'))
    text_mid(c, 'PLASTIC', -50, 0, font('anton', 70), WHITE, 'c')
    c.restore()
    ha = words_at(X, p.get('heat_at'), d * 0.5)
    kh = e_out(prog(t, ha, 0.5))
    speed = 0.25 + 0.75 * kh
    labs = p.get('mols', ['BPA', 'BPS', 'PHTHALATES'])
    for i in range(9):
        ph = (t * speed * 0.5 + i / 9) % 1
        x = lerp(760, 1300, ph); y = 260 + (i * 71) % 560 + math.sin(t * 2 + i) * 20
        a = 255 * min(1, ph * 4) * min(1, (1 - ph) * 3)
        hexagon(c, x, y, 34, '#7A4FD0', a)
        hexagon(c, x, y, 34, '#4A2A90', a, 4)
        if i % 3 == 0:
            text(c, labs[(i // 3) % len(labs)], x, y - 46, font('anton', 30), '#4A2A90', 'c', a=a)
    if kh > 0:
        for i in range(3):
            yy = 220 + i * 40
            wp = P()
            for j in range(40):
                x = 860 + j * 8; y = yy + math.sin(j * 0.5 + t * 6 + i) * 12
                if j == 0: wp.moveTo(x, y)
                else: wp.lineTo(x, y)
            c.drawPath(wp, paint(RED, 200 * kh, 'stroke', 6))
        for i in range(5):
            ph = (t * 0.7 + i / 5) % 1
            c.drawOval(skia.Rect.MakeXYWH(1240 + i * 70, 300 + ph * 600, 26, 38), paint('#6EC6FF', 220 * (1 - ph)))
        pill(c, p.get('heat_lab', 'HEAT + SWEAT'), 1010, 120, 46, RED, WHITE, sc=pop(t, ha))
    if p.get('title'): pill(c, p['title'], W / 2, 980, 44, YEL, INK, sc=pop(t, 0.05))

def toon_ped(c, t, d, p, X):
    """person with headphones walking; train horn waves bounce off the 'bubble'"""
    c.clear(C('#DDE7EE'))
    k = pop(t, 0.0, 0.4)
    c.drawRect(skia.Rect.MakeXYWH(0, 780, W, 300), paint('#9E968A'))
    for i in range(24):
        c.drawRect(skia.Rect.MakeXYWH(i * 90 - (t * 0) % 90, 820, 40, 120), paint('#6E5A44'))
    c.drawRect(skia.Rect.MakeXYWH(0, 840, W, 14), paint('#555')); c.drawRect(skia.Rect.MakeXYWH(0, 910, W, 14), paint('#555'))
    # train from right
    tx = lerp(W + 200, 1250, e_out(prog(t, 0.2, max(1.0, d * 0.7))))
    c.save(); c.translate(tx, 560)
    c.drawRoundRect(skia.Rect.MakeXYWH(0, 0, 900, 260), 40, 40, paint('#C8102E'))
    c.drawRoundRect(skia.Rect.MakeXYWH(40, 40, 160, 100), 16, 16, paint('#BFE3F5'))
    c.drawCircle(30, 200, 22, paint('#FFE680')); c.drawCircle(30, 200, 50, paint('#FFE680', 90, blur=16))
    c.restore()
    # horn waves
    for i in range(4):
        ph = (t * 0.9 + i / 4) % 1
        r = 60 + ph * 520
        pa = P(); pa.addArc(skia.Rect.MakeXYWH(tx - r, 640 - r, 2 * r, 2 * r), 150, 60)
        c.drawPath(pa, paint(INK, 200 * (1 - ph), 'stroke', 8))
    # person walking with headphones + bubble
    px = 640 + math.sin(t * 0.5) * 10
    person_side(c, px, 430, 1.0, lean=4, headset='audio', t=t)
    bb = pop(t, words_at(X, p.get('bubble_at'), 0.6), 0.4)
    if bb > 0:
        c.drawCircle(px + 10, 300, 260 * bb, paint('#6EC6FF', 50))
        c.drawCircle(px + 10, 300, 260 * bb, paint('#3B82C4', 200, 'stroke', 6))
    if p.get('label'):
        pill(c, p['label'], px + 10, 80, 48, RED, WHITE, sc=pop(t, words_at(X, p.get('label_at'), 0.9)))

def toon_gearvr(c, t, d, p, X):
    """a phone slides into a headset; the phone starts to glow hot"""
    c.clear(C(CREAM))
    k = pop(t, 0.0, 0.4)
    c.save(); c.translate(W / 2, 600); c.scale(k * 1.1, k * 1.1)
    c.drawRoundRect(skia.Rect.MakeXYWH(-360, -170, 720, 340), 90, 90, paint('#F2F2F2'))
    c.drawRoundRect(skia.Rect.MakeXYWH(-360, -170, 720, 340), 90, 90, paint('#9A9A9A', 255, 'stroke', 8))
    c.drawRoundRect(skia.Rect.MakeXYWH(-420, -60, 60, 120), 20, 20, paint('#333'))
    c.drawRoundRect(skia.Rect.MakeXYWH(360, -60, 60, 120), 20, 20, paint('#333'))
    ia = words_at(X, p.get('in_at'), 0.5)
    ki = e_out(prog(t, ia, 0.6))
    py = lerp(-700, 0, ki)
    ha = words_at(X, p.get('hot_at'), 99)
    kh = e_io(prog(t, ha, 0.8))
    if kh > 0:
        c.drawRoundRect(skia.Rect.MakeXYWH(-330 - 40 * kh, -140 - 40 * kh + py, 660 + 80 * kh, 280 + 80 * kh), 50, 50, paint('#FF5A1F', 160 * kh, blur=30 * kh + 1))
    c.drawRoundRect(skia.Rect.MakeXYWH(-320, -130 + py, 640, 260), 34, 34, paint('#1E1E22'))
    c.drawRoundRect(skia.Rect.MakeXYWH(-300, -112 + py, 600, 224), 20, 20, paint('#2D5BBA' if kh < 0.5 else '#B0301E'))
    text_mid(c, p.get('phone', 'NOTE 7'), 0, py, font('anton', 90), WHITE, 'c')
    c.restore()
    if kh > 0.3:
        thermometer(c, 1650, 640, kh, t)
        pill(c, p.get('hot_lab', 'INCHES FROM YOUR EYES'), W / 2, 960, 46, RED, WHITE, sc=pop(t, ha + 0.3))
    if p.get('title'): pill(c, p['title'], W / 2, 100, 44, YEL, INK, sc=pop(t, 0.05))

def toon_drive(c, t, d, p, X):
    """top-down road: one second at 60 mph = ~27 m"""
    c.clear(C('#7FA36A'))
    c.drawRect(skia.Rect.MakeXYWH(0, 360, W, 360), paint('#3C3C40'))
    for i in range(14):
        x = (i * 180 - t * 400) % (W + 180) - 90
        c.drawRect(skia.Rect.MakeXYWH(x, 532, 100, 16), paint(WHITE))
    go = words_at(X, p.get('go_at'), 0.6)
    kg = e_io(prog(t, go, 1.0))
    x0, x1 = 300, 1600
    cx = lerp(x0, x1, kg)
    # distance bracket
    if kg > 0:
        c.drawLine(x0, 300, cx, 300, paint(YEL, 255, 'stroke', 8))
        c.drawLine(x0, 270, x0, 330, paint(YEL, 255, 'stroke', 8))
        if kg > 0.98:
            c.drawLine(x1, 270, x1, 330, paint(YEL, 255, 'stroke', 8))
            pill(c, p.get('dist', '≈ 27 METERS'), (x0 + x1) / 2, 220, 58, YEL, INK, sc=pop(t, go + 1.0))
    c.save(); c.translate(cx, 620)
    c.drawRoundRect(skia.Rect.MakeXYWH(-120, -60, 240, 120), 30, 30, paint('#B8BCC4'))
    c.drawRoundRect(skia.Rect.MakeXYWH(-40, -52, 90, 104), 18, 18, paint('#33415C'))
    c.restore()
    pill(c, p.get('speed', '60 MPH'), 300, 860, 50, INK, WHITE, sc=pop(t, 0.2))
    pill(c, p.get('time', '1 SECOND'), 1600, 860, 50, RED, WHITE, sc=pop(t, go))

def toon_luckey(c, t, d, p, X):
    """front view of a headset with three charge modules + a photosensor"""
    radial_bg(c, '#3A1414', '#0E0505')
    k = pop(t, 0.0, 0.45)
    fa = words_at(X, p.get('flash_at'), 99)
    flash = (fa < t < fa + 1.2) and (int((t - fa) * 8) % 2 == 0)
    c.save(); c.translate(W / 2, 600); c.scale(k * 1.15, k * 1.15)
    c.drawRoundRect(skia.Rect.MakeXYWH(-420, -180, 840, 380), 110, 110, paint('#2A2A2E'))
    c.drawRoundRect(skia.Rect.MakeXYWH(-420, -180, 840, 380), 110, 110, paint('#555', 255, 'stroke', 8))
    c.drawRoundRect(skia.Rect.MakeXYWH(-360, -120, 720, 260), 60, 60, paint('#FF1A1A' if flash else '#0E1020'))
    if not flash:
        text_mid(c, p.get('screen', 'GAME'), 0, 10, font('anton', 110), '#3A4060', 'c')
    ca = words_at(X, p.get('charges_at'), 0.4)
    for i in range(3):
        kk = pop(t, ca + i * 0.15, 0.3)
        if kk <= 0: continue
        c.save(); c.translate(-230 + i * 230, -230); c.scale(kk, kk)
        c.drawRoundRect(skia.Rect.MakeXYWH(-70, -50, 140, 100), 14, 14, paint('#4A4A50'))
        c.drawRoundRect(skia.Rect.MakeXYWH(-70, -50, 140, 100), 14, 14, paint('#888', 255, 'stroke', 4))
        on = flash or (int(t * 2 + i) % 2 == 0)
        c.drawCircle(40, -20, 12, paint(RED if on else '#551111'))
        c.restore()
    sa = words_at(X, p.get('sensor_at'), 99)
    ks = pop(t, sa, 0.3)
    if ks > 0:
        c.save(); c.translate(330, 140); c.scale(ks, ks)
        c.drawCircle(0, 0, 34, paint('#111')); c.drawCircle(0, 0, 20, paint('#3B82C4')); c.drawCircle(-6, -6, 6, paint(WHITE))
        c.restore()
    c.restore()
    if ks > 0: pill(c, 'PHOTOSENSOR', W / 2 + 460, 900, 40, WHITE, INK, sc=ks)
    if t > ca + 0.3: pill(c, '3 EXPLOSIVE CHARGES', W / 2, 150, 48, RED, WHITE, sc=pop(t, ca + 0.3))
    if p.get('stamp') and t > fa:
        stamp(c, p['stamp'], W / 2 - 300, 880, t, fa + 0.5, 100, RED, -8)
