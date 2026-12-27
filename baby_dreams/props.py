"""Contoured 2D props that share the characters' cel shading. Units match rig.py (kid = 290 units tall)."""
import math, random, skia
from rig import *
S = math.sin; C = math.cos
def ov(x, y, rx, ry): return skia.Path().addOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry))
def rr(x0, y0, x1, y1, r=8): return skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r))
def line(cv, pts, col, w, ink=True):
    p = smooth(pts, False) if len(pts) > 2 else poly(pts, False)
    if ink: cv.drawPath(p, P(INK, w + 7))
    cv.drawPath(p, P(col, w))
def baby_in(cv, who, t, x, y, s=1., **k):
    cv.save(); cv.translate(x, y); cv.scale(s, s); figure(cv, who, t, **k); cv.restore()
def wheel(cv, x, y, r, a):
    shape(cv, ov(x, y, r, r), '#3A3350', depth=4); shape(cv, ov(x, y, r * .55, r * .55), '#D7D3E6', 3, depth=2)
    for i in range(5): an = a + i * 1.2566; cv.drawLine(x, y, x + r * .5 * C(an), y + r * .5 * S(an), P(INK, 2.6))
def stroller(cv, t, col='#E8453C', who=None, roll=0., empty=False, **k):
    """origin on the ground, handle to the left"""
    a = t * roll
    line(cv, [(-120, -205), (-86, -170), (10, -62)], '#C9C6DA', 7); line(cv, [(78, -62), (-52, -24)], '#C9C6DA', 7); line(cv, [(-40, -90), (66, -24)], '#C9C6DA', 7)
    shape(cv, limb([(-134, -205), (-108, -207)], [8, 8]), '#3A3350', 4)
    hood = skia.Path(); hood.moveTo(-72, -132); hood.cubicTo(-104, -252, -20, -286, 14, -232); hood.cubicTo(-22, -212, -38, -176, -36, -132); hood.close()
    inner = smooth([(-60, -130), (-52, -220), (12, -236), (58, -190), (86, -128)]); shape(cv, inner, mul(col, .5))
    if who: baby_in(cv, who, t, 26, -92, .92, **k)
    shape(cv, hood, col, depth=12)
    for q in ((-62, -226, -56, -150), (-30, -250, -44, -170)): cv.drawLine(q[0], q[1], q[2], q[3], P(INK, 2.6, .5))
    b = smooth([(-80, -134), (0, -126), (98, -134), (92, -92), (58, -62), (-40, -62), (-74, -92)]); shape(cv, b, col, depth=12); line(cv, [(-78, -134), (0, -126), (96, -134)], '#FFF4E2', 7)
    if who: 
        for sd in (-1, 1): hand(cv, 14 + sd * 34, -130, 1.5, 'grip', .55, sd, baby=True) if k.get('pose') in ('bsit', None) else None
    wheel(cv, -52, -22, 22, a); wheel(cv, 68, -22, 22, a)
def duck(cv, t, leak=0., mood='happy', **k):
    """giant inflatable duck, about 1000 units tall"""
    q = 1 + .012 * S(t * 3) + leak * .06 * S(t * 40); cv.save(); cv.scale(q, 2 - q); Y = '#FFCB1F'
    shape(cv, smooth([(-390, -300), (-560, -420), (-520, -250), (-380, -140)]), Y, 12, depth=26)
    shape(cv, smooth([(-420, -250), (-300, -400), (0, -400), (330, -420), (470, -260), (380, -60), (0, 0), (-330, -50)]), Y, 13, depth=60)
    shape(cv, ov(190, -590, 245, 235), Y, 13, depth=50)
    b = smooth([(390, -600), (520, -640), (600, -570), (500, -520), (395, -530)]); shape(cv, b, '#FF7A2E', 11, depth=18); line(cv, [(400, -565), (500, -578), (590, -572)], '#C24A14', 4, False)
    for x in (165, 330): cv.drawPath(ov(x, -650, 26, 40), P(INK)); cv.drawPath(ov(x - 8, -666, 11, 15), P(0xFFFFFFFF))
    shape(cv, smooth([(-240, -300), (-60, -330), (110, -260), (40, -140), (-150, -120), (-260, -190)]), '#FFB400', 10, depth=30)
    for p in ([(-400, -240), (-100, -80), (200, -60), (430, -180)], [(20, -760), (120, -640), (100, -420)]): cv.drawPath(smooth(p, False), P(INK, 5, .28))
    cv.drawPath(ov(110, -760, 50, 22), P(0xAAFFFFFF)); shape(cv, rr(-30, -14, 30, 22, 8), '#FF7A2E', 7)
    cv.restore()
def rope(cv, t, x0=0, y0=0, x1=100, y1=-300, sag=0, w=7, col='#E8D2A0', wob=0, **k):
    m = ((x0 + x1) / 2 + wob * S(t * 13), (y0 + y1) / 2 + sag); p = skia.Path(); p.moveTo(x0, y0); p.quadTo(m[0], m[1], x1, y1); cv.drawPath(p, P(INK, w + 7)); cv.drawPath(p, P(col, w))
    q = P(mul(col, .7), w * .55); q.setPathEffect(skia.DashPathEffect.Make([3, 9], 0)); cv.drawPath(p, q)
def kite(cv, t, col='#E53935', tail=True, taped=False, wob=1., limp=0, **k):
    cv.save(); cv.rotate(4 * S(t * 3.1) * wob); m = '#FFFFFF' if col != '#FFFFFF' else '#EEE'
    if tail:
        pts = [(10 * S(t * 5 + i * .9) * i * .55 * wob, 118 + i * 32) for i in range(7)]; line(cv, pts, '#F4E9D8', 3.5)
        for i in (1, 3, 5):
            x, y = pts[i]
            for sd in (-1, 1): shape(cv, poly([(x, y), (x + sd * 21, y - 11), (x + sd * 21, y + 11)]), ['#FFD23F', '#4FA3F0', '#FFFFFF'][i // 2], 3, depth=2)
    k_ = [(0, -140), (92, -30), (0, 118), (-92, -30)]; shape(cv, poly(k_), col, 6, depth=10)
    for a, b in (((0, -140), (92, -30)), ((0, 118), (-92, -30))): cv.drawPath(poly([(0, -30), a, b]), P(mul(col, .78)))
    cv.drawLine(0, -140, 0, 118, P(INK, 5)); cv.drawLine(-92, -30, 92, -30, P(INK, 5)); cv.drawPath(poly(k_), P(INK, 6))
    if taped:
        for x, y, a in ((30, -80, 40), (-30, 30, -35), (-46, -52, 15)):
            cv.save(); cv.translate(x, y); cv.rotate(a); r = skia.Rect.MakeLTRB(-26, -8, 26, 8); cv.drawRect(r, P(INK, 4)); cv.drawRect(r, P('#F6E7BE')); cv.restore()
    cv.restore()
def cart(cv, t, **k):
    line(cv, [(0, -150), (0, -330)], '#EDE6F4', 9)
    um = skia.Path(); um.moveTo(-160, -300); um.quadTo(0, -440, 160, -300); um.close(); shape(cv, um, '#E8453C', 6)
    for i in (-1, 1): p = skia.Path(); p.moveTo(i * 95, -300); p.quadTo(i * 60, -360, 0, -370); p.quadTo(i * 20, -340, i * 32, -300); p.close(); cv.drawPath(p, P('#FFF4E2')); cv.drawPath(p, P(INK, 3))
    shape(cv, rr(-130, -165, 130, -40, 14), '#FFC93C', 6); shape(cv, rr(-140, -178, 140, -156, 8), '#EDE6F4', 5)
    shape(cv, limb([(-60, -96), (60, -104)], [24, 24]), '#E9A45A'); shape(cv, limb([(-72, -104), (72, -112)], [15, 15]), '#C8492F'); line(cv, [(-56, -108), (-30, -122), (-8, -106), (18, -124), (52, -110)], '#FFD23F', 6, False)
    wheel(cv, -78, -30, 32, t * 5); wheel(cv, 78, -30, 32, t * 5)
def trampoline(cv, t, dip=0, **k):
    for x in (-210, -80, 80, 210): line(cv, [(x, -95), (x * 1.04, 0)], '#8D88A8', 9)
    d = 30 * abs(S(t * 6)) if not dip else dip; shape(cv, ov(0, -98, 252, 40), '#3E8FE0', 7, depth=6); p = ov(0, -98, 208, 28); shape(cv, p, '#2A2344', 4, depth=5); cv.drawPath(ov(0, -98 + d * .4, 90, 10 + d * .2), P(0x44FFFFFF))
def cake(cv, t, squish=0, **k):
    cv.save(); cv.scale(1 + squish * .5, 1 - squish * .6); shape(cv, rr(-92, -70, 92, 0, 14), '#FFF3E6', 5); shape(cv, smooth([(-96, -72), (0, -88), (96, -72), (88, -40), (60, -48), (30, -30), (0, -46), (-34, -28), (-64, -46), (-90, -36)]), '#FF8FB4', 5)
    for i in range(5): shape(cv, ov(-64 + i * 32, -88, 11, 11), '#E53935', 3, depth=3)
    cv.restore()
def blanket(cv, t, **k):
    p = poly([(-210, 0), (-150, -58), (170, -58), (230, 0)]); shape(cv, p, '#F5F0F8', 5, depth=3); cv.save(); cv.clipPath(p, skia.ClipOp.kIntersect, True)
    for i in range(6): cv.drawPath(poly([(-210 + i * 74, 0), (-150 + i * 54, -58), (-124 + i * 54, -58), (-174 + i * 74, 0)]), P(0x99E8453C))
    for y in (-46, -22): cv.drawRect(skia.Rect.MakeLTRB(-240, y, 240, y + 11), P(0x77E8453C))
    cv.restore(); shape(cv, ov(-60, -40, 50, 15), '#4FA3F0', 5, depth=4); shape(cv, smooth([(-96, -44), (-70, -70), (-40, -66), (-24, -44)]), '#F2DE9A', 4, depth=4)
def sandwich(cv, t, fall=0., **k):
    shape(cv, rr(-64, 6, 64, 26, 10), '#E0A862', 5); cv.save(); cv.translate(fall * 44, fall * fall * 190); cv.rotate(fall * 40)
    shape(cv, smooth([(-70, 4), (-40, -8), (0, 2), (40, -8), (72, 4), (40, 14), (0, 8), (-40, 14)]), '#7CC44A', 4, depth=3); shape(cv, rr(-56, -10, 56, 0, 4), '#FFD23F', 4, depth=3); shape(cv, rr(-52, -22, 52, -10, 6), '#F0838F', 4, depth=3); cv.restore()
    shape(cv, smooth([(-64, -20), (-58, -48), (0, -58), (58, -48), (64, -20)]), '#EDB870', 5)
def cup(cv, t, spill=0., col='#FFE066', **k):
    if spill: shape(cv, smooth([(-12, -62), (-50 * spill, -110 * spill - 40), (10, -90 - 50 * spill), (60 * spill, -120 * spill), (20, -64)]), col, 4)
    shape(cv, poly([(-24, -64), (24, -64), (18, 0), (-18, 0)]), '#BFEFFF', 5); cv.drawPath(poly([(-20, -46), (20, -46), (16, -4), (-16, -4)]), P(col)); line(cv, [(4, -50), (16, -98)], '#E8453C', 5)
def shoe(cv, t, **k): sho = smooth([(-14, -8), (3, -13), (17, -4), (31, 1), (33, 9), (10, 10), (-14, 10)]); cv.save(); cv.scale(3, 3); shape(cv, sho, '#F5B82E', 2, depth=3); cv.drawLine(-13, 8, 31, 8, P(0xFFFFFFFF, 4)); cv.drawLine(5, -8, 12, -2, P(0xFFFFFFFF, 2.2)); cv.drawLine(11, -6, 18, 0, P(0xFFFFFFFF, 2.2)); cv.restore()
def frisbee(cv, t, **k): cv.save(); cv.rotate(-12 + 5 * S(t * 30)); shape(cv, ov(0, 0, 62, 15), '#FF5A8A', 5, depth=5); cv.drawPath(ov(0, -4, 36, 6), P(0x66FFFFFF)); cv.restore()
def realduck(cv, t, flap=1, **k):
    shape(cv, smooth([(-70, 0), (-40, -30), (20, -28), (60, -6), (30, 22), (-30, 22)]), '#A9825A'); w = S(t * 16) * 46 * flap; shape(cv, smooth([(-30, -10), (-10, -40 - w), (30, -30 - w), (26, -4)]), '#7E5B3C', 4)
    shape(cv, ov(72, -34, 28, 26), '#2F8F5B', 5); shape(cv, smooth([(94, -38), (130, -32), (128, -20), (94, -22)]), '#F2A93A', 4); cv.drawCircle(78, -40, 9, P(0xFFFFFFFF)); cv.drawCircle(81, -40, 4.5, P(INK)); line(cv, [(48, -12), (62, -6)], '#FFFFFF', 5, False)
def ducktarp(cv, t, **k):
    b = 4 * S(t * 3); shape(cv, smooth([(-520, 0), (-470, -90 - b), (-330, -70), (-220, -150 + b), (-60, -110), (90, -170 - b), (240, -110), (380, -130 + b), (500, -60), (540, 0)]), '#FFCB1F', 9, depth=30)
    for p in ([(-400, -20), (-340, -60), (-230, -120)], [(-60, -20), (0, -80), (90, -140)], [(260, -20), (320, -70), (380, -100)]): cv.drawPath(smooth(p, False), P(INK, 5, .35))
    cv.drawPath(ov(-250, -96, 18, 26), P(INK)); cv.drawPath(ov(-256, -106, 7, 9), P(0xFFFFFFFF)); shape(cv, smooth([(-420, -44), (-520, -64), (-560, -30), (-450, -14)]), '#FF7A2E', 7)
def highchair(cv, t, who='MILO', draw=0, mess=1, **k):
    for x, x2 in ((-62, -92), (62, 92)): line(cv, [(x, -170), (x2, 0)], '#F0E6D8', 11)
    line(cv, [(-80, -70), (80, -70)], '#F0E6D8', 8); shape(cv, rr(-72, -330, 72, -160, 24), '#4FB8A0', 6); baby_in(cv, who, t, 0, -186, 1., **k); tray(cv, t, mess, draw)
    for sd in (-1, 1): pass
def tray(cv, t, mess=1, draw=0, **k):
    shape(cv, smooth([(-128, -196), (0, -206), (128, -196), (134, -172), (0, -160), (-134, -172)]), '#FFFFFF', 6, depth=6)
    if mess:
        for i, (x, y, r) in enumerate(((-80, -188, 13), (-40, -180, 9), (70, -186, 14), (100, -180, 8))): shape(cv, ov(x, y, r * 1.5, r * .7), '#FF8A2A', 3, depth=2)
def traytop(cv, t, g=1., wipe=0., **k):
    """tray seen from above with the carrot kite"""
    shape(cv, rr(-520, -300, 520, 300, 90), '#FBF7F2', 10, depth=20); cv.save()
    if wipe: cv.clipRect(skia.Rect.MakeLTRB(-600 + 1200 * wipe, -400, 700, 400), skia.ClipOp.kIntersect, True)
    pts = [(0, -210), (130, -50), (0, 150), (-130, -50), (0, -210)]; w = 24
    def seg(a, b, g):
        if g <= 0: return
        n = 10; q = [(lerp(a[0], b[0], i / n * g) + 5 * S(i * 2.1), lerp(a[1], b[1], i / n * g) + 5 * C(i * 1.7)) for i in range(n + 1)]; cv.drawPath(smooth(q, False), P('#D9601A', w + 6)); cv.drawPath(smooth(q, False), P('#FF8A2A', w)); 
    for i in range(4): seg(pts[i], pts[i + 1], clamp(g * 6 - i))
    seg((0, -200), (0, 140), clamp(g * 6 - 4)); seg((0, 160), (90, 250), clamp(g * 6 - 5)); cv.restore()
    for x, y, r in ((-380, 120, 40), (-330, -160, 26), (360, 170, 46), (400, -120, 24)): shape(cv, smooth([(x - r, y), (x, y - r * .8), (x + r, y - 4), (x + r * .3, y + r * .7), (x - r * .6, y + r * .6)]), '#FF8A2A', 5, depth=5)
def spoon(cv, t, food=1, **k):
    line(cv, [(0, 0), (120, -20)], '#D9D6EA', 11); shape(cv, ov(-26, 5, 32, 20), '#D9D6EA', 5)
    if food: shape(cv, smooth([(-54, 0), (-30, -22), (4, -4), (-20, 10)]), '#FF8A2A', 4)
def plate_(cv, t, brk=0., **k):
    if brk <= 0: shape(cv, ov(0, 0, 80, 22), '#FFFFFF', 5); cv.drawPath(ov(0, -2, 50, 12), P(INK, 2.5, .3)); return
    r = random.Random(2)
    for i in range(12): a = i * .5236 + r.uniform(-.2, .2); d = brk * r.uniform(120, 340); x, y = d * C(a), -abs(S(a)) * d * .9 + brk * brk * 200 - 10; cv.save(); cv.translate(x, min(0, y)); cv.rotate(brk * r.uniform(-400, 400)); shape(cv, poly([(-22, 10), (6, -24), (26, 12)]), '#FFFFFF', 5, depth=4); cv.restore()
def crib(cv, t, who=None, front=True, roll=0, blanket=True, bunny=True, **k):
    W = 175; wood = '#E7C08A'
    for i in range(9): x = -W + 14 + i * (2 * W - 28) / 8; line(cv, [(x, -205), (x, -70)], mul(wood, .8), 7)
    line(cv, [(-W, -208), (W, -208)], mul(wood, .85), 13); shape(cv, rr(-W, -98, W, -62, 10), '#F5F0F8', 5)
    if blanket: shape(cv, smooth([(-150, -96), (-90, -122), (20, -108), (120, -118), (155, -96), (100, -80), (-100, -80)]), '#8FC7F0', 5)
    if bunny: bunnyp(cv, t, -118, -124, .62)
    if who: baby_in(cv, who, t, 10, -92, .95, **k)
    for i in range(9):
        x = -W + 8 + i * (2 * W - 16) / 8; line(cv, [(x, -168 if who else -190), (x, -54)], wood, 8)
    line(cv, [(-W, -170 if who else -192), (W, -170 if who else -192)], wood, 15); line(cv, [(-W, -52), (W, -52)], wood, 13)
    for x in (-W, W): line(cv, [(x, -226), (x, -24)], wood, 16); wheel(cv, x, -14, 14, t * roll)
def bunnyp(cv, t, x=0, y=0, s=1., **k):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    for sd in (-1, 1): shape(cv, limb([(sd * 14, -30), (sd * 24, -84)], [12, 10]), '#F3DDE6', 5, depth=4)
    shape(cv, ov(0, 34, 34, 38), '#F3DDE6', 5); shape(cv, ov(0, -14, 36, 32), '#F3DDE6', 5); 
    for sd in (-1, 1): cv.drawCircle(sd * 12, -18, 5, P(INK))
    cv.drawPath(ov(0, -6, 5, 4), P('#F0708A')); cv.restore()
def sleeper(cv, t, who='DAD', yaw=.3, mood='sleep', bl='#C4506A', snore=1, talk=None, **k):
    """head on a pillow with the blanket rising and falling"""
    c = CAST[who]; b = 7 * S(t * 1.6); shape(cv, rr(-130, -96, 130, 4, 40), '#FFFFFF', 5); cv.save(); cv.translate(0, -78); cv.rotate(-8 + 1.5 * S(t * 1.6)); head(cv, c, 62, yaw, mood, (0, 0), talk if talk is not None else (.3 + .3 * S(t * 1.6) if snore else None), t, 3); cv.restore()
    shape(cv, smooth([(-215, 90), (-190, 0 - b), (-100, -26 - b), (0, -22 - b), (100, -26 - b), (190, 0 - b), (215, 90)]), bl, 6, depth=18); line(cv, [(-186, 0 - b), (-100, -24 - b), (0, -20 - b), (100, -24 - b), (186, 0 - b)], '#FFF4F6', 14)
def cat(cv, t, pose='sit', mood='flat', col='#F0943A', talk=None, **k):
    if pose == 'sit':
        ta = [(46, -18), (92, -28), (104 + 9 * S(t * 2.4), -74), (86 + 14 * S(t * 2.4), -106)]; line(cv, ta, col, 16); shape(cv, smooth([(-44, 0), (-40, -60), (-22, -104), (22, -104), (44, -56), (52, 0)]), col, 5)
        for x in (-20, 14): shape(cv, ov(x, -4, 17, 10), '#FFF1DF', 4, depth=2)
        hx, hy = -4, -132
    else:
        shape(cv, smooth([(-90, 0), (-80, -44), (0, -58), (74, -42), (92, 0)]), col, 5); line(cv, [(80, -8), (40, 4), (-20, 2)], col, 15); hx, hy = -74, -44
    for sd in (-1, 1): shape(cv, poly([(hx + sd * 40, hy - 8), (hx + sd * 38, hy - 62), (hx + sd * 6, hy - 38)]), col, 5, depth=4)
    shape(cv, ov(hx, hy, 47, 39), col, 5)
    for i in (-1, 0, 1): cv.drawLine(hx + i * 11, hy - 36, hx + i * 8, hy - 20, P('#B85E16', 5))
    for sd in (-1, 1):
        if mood == 'sleep': p = skia.Path(); p.moveTo(hx + sd * 18 - 9, hy); p.quadTo(hx + sd * 18, hy + 7, hx + sd * 18 + 9, hy); cv.drawPath(p, P(INK, 3.6))
        else:
            cv.drawPath(ov(hx + sd * 18, hy - 1, 9, 11), P(INK)); cv.drawCircle(hx + sd * 18 - 3, hy - 5, 3.5, P(0xFFFFFFFF))
            if mood == 'flat': cv.drawRect(skia.Rect.MakeLTRB(hx + sd * 18 - 13, hy - 14, hx + sd * 18 + 13, hy - 4), P(col)); cv.drawLine(hx + sd * 18 - 11, hy - 4, hx + sd * 18 + 11, hy - 4, P(INK, 3.6))
        for q in (0, 7): cv.drawLine(hx + sd * 30, hy + 10 + q, hx + sd * 62, hy + 6 + q * 1.6, P(INK, 2.2))
    cv.drawPath(ov(hx, hy + 11, 5, 4), P('#F0708A'))
def table(cv, t, w=300, **k):
    for x in (-w * .82, w * .82): line(cv, [(x, -120), (x * 1.05, 0)], '#B9763F', 13)
    shape(cv, rr(-w, -140, w, -112, 8), '#D3925A', 6)
def phone(cv, t, ring=1, glow='#7FE3C0', face=True, **k):
    cv.save(); cv.rotate(5 * S(t * 46) * ring * (S(t * 5) > -.2)); shape(cv, rr(-62, -120, 62, 120, 20), '#2A2344', 7); r = rr(-52, -100, 52, 100, 10); cv.drawPath(r, P(glow))
    if face: cv.save(); cv.clipPath(r, skia.ClipOp.kIntersect, True); cv.translate(0, -8); cv.scale(.55, .55); head(cv, CAST['SISTER'], 62, .2, 'normal', (0, 0), None, t, 2); cv.restore()
    for x, c in ((-26, '#E8453C'), (26, '#3FBF5A')): shape(cv, ov(x, 70, 15 + 2 * S(t * 8) * ring, 15 + 2 * S(t * 8) * ring), c, 3, depth=3)
    cv.restore()
    if ring:
        for i in range(3):
            u = (t * 1.6 + i / 3) % 1
            for sd in (0, 180): cv.drawArc(skia.Rect.MakeLTRB(-110 - u * 80, -110 - u * 80, 110 + u * 80, 110 + u * 80), sd - 28, 56, False, P(0xFFFFFFFF, 7, (1 - u) * .8))
def mower(cv, t, who='DAD', horse_=False, **k):
    j = 3 * S(t * 40); cv.save(); cv.translate(0, j)
    if horse_: horse(cv, t, -10, -150, .82, drive=True)
    else: baby_in(cv, who, t, -26, -76, .82, pose=k.get('pose', 'sittalk'), mood=k.get('mood', 'panic'), yaw=.6, talk=None)
    shape(cv, smooth([(-150, -40), (-140, -92), (-60, -96), (-30, -70), (40, -76), (60, -118), (150, -108), (172, -60), (160, -34)]), '#E53935', 6, depth=12); line(cv, [(40, -80), (20, -150)], '#3A3350', 8); shape(cv, ov(16, -154, 30, 10), '#3A3350', 4); shape(cv, ov(160, -84, 11, 12), '#FFF3B0', 4); cv.restore()
    wheel(cv, -92, -38, 40, t * 14); wheel(cv, 104, -28, 29, t * 18)
    for i in range(7): u = (t * 2.2 + i / 7) % 1; cv.drawPath(ov(-150 - u * 190, -26 - u * 90 * S(i * 2 + 1) ** 2, 7, 4), P('#6CCB3F', 0, 1 - u))
def horse(cv, t, x=0, y=0, s=1., drive=False, **k):
    cv.save(); cv.translate(x, y); cv.scale(s, s); c = '#A8693E'; m = '#4A2A1C'; w = t * 13
    if not drive:
        for i, (hx, ph) in enumerate(((-90, 0), (-70, 2.4), (74, 1.2), (92, 3.6))): a = S(w + ph) * .7; kx, ky = hx + 62 * S(a), -122 + 62 * C(a); shape(cv, limb([(hx, -140), (kx, ky), (kx + 52 * S(a - .5 - .3 * C(w + ph)), ky + 56 * C(a - .5))], [22, 15, 12]), c, 5)
        shape(cv, smooth([(-128, -150), (-100, -218), (0, -206), (100, -222), (124, -160), (60, -116), (-80, -114)]), c, 6, depth=14); line(cv, [(-120, -190), (-170, -200 + 14 * S(w)), (-196, -150 + 20 * S(w))], m, 20)
        nx, ny = 104, -196
    else:
        shape(cv, smooth([(-54, 90), (-60, -10), (-20, -40), (34, -34), (52, 20), (54, 90)]), c, 6); shape(cv, limb([(20, 0), (62, 34), (52, 10)], [17, 14, 12]), c, 5); nx, ny = 10, -20
    shape(cv, limb([(nx, ny), (nx + 34, ny - 84)], [36, 28]), c, 6, depth=8); shape(cv, limb([(nx + 34, ny - 96), (nx + 100, ny - 62)], [33, 25]), c, 6, depth=8); shape(cv, ov(nx + 106, ny - 58, 26, 23), '#C9936A', 4, depth=5)
    for i in range(5): shape(cv, ov(nx - 20 + i * 9, ny - 30 - i * 24, 18, 15), m, 3, depth=3)
    shape(cv, poly([(nx + 14, ny - 120), (nx + 20, ny - 162), (nx + 40, ny - 122)]), c, 5); cv.drawPath(ov(nx + 56, ny - 98, 9, 12), P(INK)); cv.drawCircle(nx + 53, ny - 103, 4, P(0xFFFFFFFF)); cv.drawCircle(nx + 118, ny - 62, 3.5, P(INK)); line(cv, [(nx + 90, ny - 38), (nx + 108, ny - 38), (nx + 124, ny - 46)], INK, 3.5, False); line(cv, [(nx + 44, ny - 116), (nx + 68, ny - 112)], INK, 5, False)
    cv.restore()
def sardine(cv, t, **k):
    cv.save(); cv.rotate(4 * S(t * 2)); shape(cv, smooth([(-420, 0), (-240, -110), (60, -126), (300, -60), (370, 0), (300, 60), (60, 118), (-240, 100)]), '#8FB6D9', 11, depth=40); shape(cv, smooth([(-390, 0), (-540, -120), (-500, 0), (-540, 120)]), '#6A93BC', 10)
    for i in range(5):
        for j in range(3): cv.drawArc(skia.Rect.MakeLTRB(-220 + i * 70, -70 + j * 46, -170 + i * 70, -24 + j * 46), -80, 160, False, P(INK, 4, .4))
    cv.drawCircle(270, -20, 26, P(0xFFFFFFFF)); cv.drawCircle(270, -20, 26, P(INK, 7)); cv.drawCircle(276, -18, 12, P(INK)); cv.restore()
def invoice(cv, t, **k):
    cv.save(); cv.rotate(5 * S(t * 9)); w = t * 12
    for sd in (0, 1): a = S(w + sd * 3.14) * .7; shape(cv, limb([(-40 + 80 * sd, 170), (-40 + 80 * sd + 80 * S(a), 170 + 90 * C(a))], [16, 14]), '#E8E2F2', 5)
    pts = [(-150, -230), (150, -230), (150, 180)] + [(150 - i * 25, 180 + (18 if i % 2 else 0)) for i in range(1, 13)]; shape(cv, poly(pts), '#FFFFFF', 8, depth=14)
    for i in range(5): line(cv, [(-110, -20 + i * 34), (60 + 30 * S(i * 2), -20 + i * 34)], '#B9B4D0', 9, False); line(cv, [(100, -20 + i * 34), (122, -20 + i * 34)], '#E8453C', 9, False)
    for sd in (-1, 1): cv.drawPath(ov(sd * 50, -130, 20, 26), P(INK)); cv.drawCircle(sd * 50 - 6, -140, 7, P(0xFFFFFFFF)); line(cv, [(sd * 84, -186), (sd * 26, -164)], INK, 12, False)
    m = poly([(-70, -84)] + [(-70 + i * 14, -84 + (22 if i % 2 else 0)) for i in range(11)] + [(70, -56), (0, -40), (-70, -56)]); cv.drawPath(m, P('#5A1038')); cv.drawPath(m, P(INK, 6)); cv.restore()
def tooth(cv, t, **k): shape(cv, smooth([(-34, -40), (0, -30), (34, -40), (40, 0), (24, 48), (6, 14), (-6, 14), (-24, 48), (-40, 0)]), '#FFFFFF', 6)
def padlock(cv, t, sh=0., **k):
    cv.save(); cv.rotate(sh * 9 * S(t * 26)); cv.drawPath(smooth([(-58, -20), (-60, -110), (0, -160), (60, -110), (58, -20)], False), P(INK, 40)); cv.drawPath(smooth([(-58, -20), (-60, -110), (0, -160), (60, -110), (58, -20)], False), P('#C9C6DA', 26)); shape(cv, rr(-104, -46, 104, 130, 26), '#F2B93A', 9, depth=20); cv.drawPath(union([ov(0, 26, 21, 21), poly([(-10, 30), (10, 30), (17, 84), (-17, 84)])]), P(INK)); cv.drawPath(ov(-60, -14, 20, 9), P(0x99FFFFFF)); cv.restore()
def fork(cv, t, **k):
    line(cv, [(0, 0), (190, 60)], '#D9D6EA', 13)
    for i in (-1, 0, 1): line(cv, [(0, i * 13), (-62, i * 13 - 19)], '#D9D6EA', 7)
def clip(cv, t, **k): line(cv, [(150, 40), (20, 6), (-40, -6), (-70, -4)], '#D9D6EA', 8)
def door(cv, t, **k):
    for i in range(6): shape(cv, rr(-150 + i * 50, -520, -102 + i * 50, 0, 4), '#2A6E50', 4, depth=5)
    for y in (-450, -90): shape(cv, rr(-156, y, 152, y + 44, 5), '#33805E', 5)
def planks(cv, t, g=0., **k):
    r = random.Random(5)
    for i in range(16): a = r.uniform(-3.0, -.14); d = g * r.uniform(200, 760); cv.save(); cv.translate(d * C(a), -200 + d * S(a) + g * g * 420); cv.rotate(g * r.uniform(-500, 500) + r.uniform(0, 180)); L = r.uniform(50, 150); shape(cv, rr(-L, -15, L, 15, 3), r.choice(['#2A6E50', '#33805E', '#B9804F']), 5, depth=4); cv.restore()
def handprints(cv, t, n=5, g=1., **k):
    """baby crawl marks receding in perspective"""
    for i in range(int(n * g) + (g > 0)):
        s = .82 ** i; y = -(1 - s) * 520; x = 60 * S(i * 1.1) * s
        for sd in (-1, 1):
            cv.save(); cv.translate(x + sd * 62 * s, y); cv.scale(s, s * .5); cv.rotate(-90)
            for q in ([ov(0, 0, 20, 17)] + [limb([(14, -14 + j * 9), (38, -20 + j * 13)], [5.5, 5]) for j in range(4)]): cv.drawPath(q, P('#8A6A48'))
            cv.restore(); cv.save(); cv.translate(x + sd * 48 * s, y + 66 * s); cv.scale(s, s * .5); cv.drawPath(ov(0, 0, 24, 30), P('#8A6A48')); cv.restore()
def jacket(cv, t, **k):
    for sd in (-1, 1): shape(cv, limb([(sd * 70, -150), (sd * 104, -50)], [26, 21]), '#A8743E', 5)
    shape(cv, smooth([(-94, -170), (0, -186), (94, -170), (86, 0), (-86, 0)]), '#A8743E', 6, depth=14); cv.drawLine(0, -180, 0, -2, P(INK, 4)); 
    for sd in (-1, 1): shape(cv, poly([(sd * 6, -184), (sd * 44, -176), (sd * 30, -120), (sd * 4, -100)]), '#8A5C2E', 4); shape(cv, rr(sd * 48 - 26, -66, sd * 48 + 26, -26, 5), '#96662F', 4, depth=4)
def peppermint(cv, t, **k):
    for sd in (-1, 1): shape(cv, poly([(sd * 36, 0), (sd * 74, -22), (sd * 74, 22)]), '#DDF5FF', 5)
    p = ov(0, 0, 42, 42); shape(cv, p, '#FFFFFF', 6)
    for i in range(6): a = i * 1.047; q = skia.Path(); q.moveTo(0, 0); q.quadTo(26 * C(a), 26 * S(a), 40 * C(a + .35), 40 * S(a + .35)); q.lineTo(40 * C(a + .8), 40 * S(a + .8)); q.quadTo(24 * C(a + .5), 24 * S(a + .5), 0, 0); cv.drawPath(q, P('#E53935'))
def photo(cv, t, n=0, w=230, h=180, rot=0, **k):
    """framed snapshots, all drawn: 0 grandpa with the kid on his shoulders, 1 kite flying, 2 cards, 3 grandpa laughing"""
    cv.save(); cv.rotate(rot); r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2); cv.drawRect(r.makeOutset(13, 13), P(INK, 9)); cv.drawRect(r.makeOutset(13, 13), P('#FFFDF6')); cv.save(); cv.clipRect(r)
    g = skia.GradientShader.MakeLinear([(0, -h / 2), (0, h * .2)], [hexc('#5FB4F5'), hexc('#DDF3FF')]); cv.drawRect(r, skia.Paint(Shader=g)); cv.drawPath(smooth([(-w, h * .22), (-w * .2, h * .1), (w * .3, h * .2), (w, h * .08), (w, h), (-w, h)]), P('#5DBB46'))
    if n == 0: cv.save(); cv.translate(0, h * .84); cv.scale(.44, .44); figure(cv, 'GRANDPA', 1, 'stand', 'laugh', .15); cv.translate(0, -262); figure(cv, 'KID', 1, 'cheer', 'laugh', .1, hide_legs=True); cv.restore()
    elif n == 1: cv.save(); cv.translate(-w * .2, h * .52); cv.scale(.3, .3); figure(cv, 'KID', 1, 'string', 'happy', .4); cv.restore(); cv.save(); cv.translate(w * .24, -h * .16); cv.scale(.36, .36); kite(cv, 1); cv.restore()
    elif n == 2: 
        cv.save(); cv.translate(-w * .18, h * .8); cv.scale(.42, .42); figure(cv, 'GRANDPA', 1, 'hold', 'dry', .5); cv.restore(); cv.save(); cv.translate(w * .26, h * .72); cv.scale(.42, .42); figure(cv, 'KID', 1, 'point', 'wow', -.5); cv.restore()
    else: cv.save(); cv.translate(0, h * .98); cv.scale(.66, .66); figure(cv, 'GRANDPA', 1, 'wave', 'laugh', .2); cv.restore()
    cv.restore(); cv.drawRect(r, P(INK, 4)); shape(cv, ov(0, -h / 2 - 13, 9, 9), '#E53935', 4, depth=3); cv.restore()
def coat(cv, t, **k):
    line(cv, [(0, -330), (0, -300)], '#C9C6DA', 7); shape(cv, smooth([(-90, -290), (0, -312), (90, -290), (112, -20), (-112, -20)]), '#6A5AA8', 7, depth=16); cv.drawLine(0, -300, 0, -24, P(INK, 4))
    for sd in (-1, 1): shape(cv, limb([(sd * 88, -270), (sd * 122, -90)], [26, 20]), '#6A5AA8', 6)
def sock(cv, t, **k): shape(cv, smooth([(-22, -84), (22, -84), (20, -30), (62, -10), (56, 16), (0, 18), (-24, -6)]), '#E8453C', 5); shape(cv, rr(-27, -96, 27, -74, 6), '#FFFFFF', 4)
def desk(cv, t, **k):
    shape(cv, rr(-230, -150, 230, 0, 8), '#B9763F', 7); shape(cv, rr(-250, -168, 250, -142, 8), '#D3925A', 6); shape(cv, rr(-70, -262, 60, -172, 8), '#D9D6EA', 6); cv.drawRect(skia.Rect.MakeLTRB(-58, -250, 48, -184), P('#3E77C9'))
    for i in range(6): shape(cv, rr(110, -180 - i * 9, 210, -172 - i * 9, 2), '#FFFFFF', 3, depth=2)
def clapper(cv, t, n=5, **k):
    for i in range(n): s = abs(S(t * 11 + i)) * 24; x = (i - (n - 1) / 2) * 200; hand(cv, x - 20 - s, 0, -1.2, 'flat', 1.7, 1, t=t); hand(cv, x + 20 + s, 0, -1.95, 'flat', 1.7, -1, t=t)
def beach(cv, t, **k):
    r = skia.Rect.MakeLTRB(-1400, -900, 1400, 900); g = skia.GradientShader.MakeLinear([(0, -700), (0, 60)], [hexc('#FF9E6B'), hexc('#FFE3A8')]); cv.drawRect(r, skia.Paint(Shader=g)); cv.drawCircle(260, -110, 120, P('#FFF6CF')); cv.drawRect(skia.Rect.MakeLTRB(-1400, -40, 1400, 230), P('#2FA9C9'))
    for i in range(16): y = -20 + i * 15; x = 260 + 90 * S(i * 2.3 + t); cv.drawLine(x - 60 - i * 3, y, x + 60 + i * 3, y, P(0xFFFFF0C0, 5, .6))
    cv.drawPath(smooth([(-1500, 200 + 12 * S(t)), (-500, 180 + 14 * S(t + 1)), (400, 215 + 12 * S(t + 2)), (1500, 190), (1500, 1100), (-1500, 1100)]), P('#FFFFFF')); cv.drawPath(smooth([(-1500, 226 + 12 * S(t)), (-500, 206 + 14 * S(t + 1)), (400, 241 + 12 * S(t + 2)), (1500, 216), (1500, 1100), (-1500, 1100)]), P('#F6D798'))
    line(cv, [(-560, 420), (-520, 100), (-440, -230)], '#A8693E', 34)
    for i in range(6): a = -2.9 + i * .52 + .05 * S(t * 1.5 + i); shape(cv, smooth([(-440, -230), (-440 + 150 * C(a), -290 + 130 * S(a)), (-440 + 330 * C(a), -200 + 200 * S(a) + 60), (-440 + 160 * C(a), -240 + 130 * S(a) + 34)]), '#3E9A4A', 6)
def lounger(cv, t, **k):
    for x in (-150, 130): line(cv, [(x, -30), (x, 26)], '#B9763F', 11)
    shape(cv, limb([(-190, -140), (-90, -46), (190, -40)], [19, 19, 19]), '#FFFFFF', 6)
def ladderless(cv, t, **k): pass
def splash(cv, t, g=0., **k):
    """a thrown sheet of water: drops leave at different speeds and thin out"""
    for i in range(14):
        a = -math.pi * (i + .5 + .3 * S(i * 5)) / 14; v = .45 + .75 * abs(S(i * 3.7 + 1)); d = 20 + (.18 + g) * 300 * v; x, y = d * C(a), d * S(a) * 1.25 + g * g * 420; r = (8 + 15 * abs(S(i * 2.3))) * (1.05 - .75 * g)
        cv.save(); cv.translate(x, y); cv.rotate(math.degrees(a) + 90); shape(cv, smooth([(0, -r * 1.7), (r * .8, r * .1), (0, r), (-r * .8, r * .1)]), '#BFEFFF', 4, depth=3); cv.restore()
def drops(cv, t, g=0., col='#FFE066', n=12, **k):
    for i in range(n):
        a = -math.pi * (i + .5 + .35 * S(i * 5)) / n; v = .4 + .8 * abs(S(i * 7 + 1)); d = 14 + (.15 + g) * 300 * v; r = 6 + 10 * abs(S(i * 2.9))
        cv.save(); cv.translate(d * C(a), d * S(a) * 1.15 + g * g * 420); cv.rotate(i * 47 + g * 220); shape(cv, ov(0, 0, r, r * 1.35), col, 4, depth=3); cv.restore()
def castlefloor(cv, t, **k):
    b = 10 * S(t * 7); shape(cv, smooth([(-900, 200), (-900, -30), (-600, -60 + b), (-300, -36), (0, -62 - b), (300, -36), (600, -60 + b), (900, -30), (900, 200)]), '#FF5A6E', 9, depth=20)
    for x in range(-750, 900, 300): cv.drawLine(x, -20, x + 10, 200, P(INK, 5, .4))
def grassclump(cv, t, n=26, w=150, col=('#2F8F2C', '#4FB53A', '#6CCB3F'), h=26, **k):
    r = random.Random(int(w))
    for i in range(n): x = r.uniform(-w, w); H = h * r.uniform(.5, 1.2); b = r.uniform(-9, 9) + 2.5 * S(t * 2 + x * .05); p = skia.Path(); p.moveTo(x - 3, 3); p.quadTo(x + b * .3, -H * .6, x + b, -H); p.quadTo(x + b * .3 + 4, -H * .5, x + 3, 3); p.close(); cv.drawPath(p, P(r.choice(col)))
def confetti(cv, t, u=0., **k):
    r = random.Random(3)
    for i in range(90): x = r.uniform(-1000, 1000); y = -700 + (t * r.uniform(160, 320) + r.uniform(0, 1500)) % 1500; cv.save(); cv.translate(x + 20 * S(t * 3 + i), y); cv.rotate(t * 200 + i * 40); cv.drawRect(skia.Rect.MakeXYWH(-9, -5, 18, 10), P(r.choice(['#F04F4F', '#FFD23F', '#3FA9F5', '#7ED957', '#FF8FC0']))); cv.restore()
def mudlines(cv, t, g=1., **k):
    for sd in (-1, 1): line(cv, [(sd * 40, 0), (sd * 40 + g * 700 * .9, -g * 90)], '#3A2430', 20, False)
def ring_(cv, t, col='#FFD23F', **k): shape(cv, ov(0, 0, 96, 30), col, 6, depth=8); cv.drawPath(ov(0, -5, 56, 13), P(INK, 4)); cv.drawPath(ov(0, -4, 54, 12), P('#4FC3EA'))
def heart(cv, t, col='#FF5A7A', **k):
    p = skia.Path(); p.moveTo(0, 40); p.cubicTo(-80, -10, -40, -70, 0, -28); p.cubicTo(40, -70, 80, -10, 0, 40); p.close(); shape(cv, p, col, 6)
def spool(cv, t, spin=12, **k): shape(cv, limb([(-46, 0), (46, 0)], [9, 9]), '#C08A55', 4); shape(cv, rr(-26, -20, 26, 20, 7), '#F4E9D8', 5); [cv.drawLine(-18 + ((i * 9 + t * spin * 4) % 38), -18, -22 + ((i * 9 + t * spin * 4) % 38), 18, P(INK, 2, .5)) for i in range(4)]
TALK = {}
def flight(cv, t, kid=1, kmood='panic', omood='wow', opose='bsit', leak=0., kpose='hang', noshoe=1, **k):
    a = 5 * S(t * 1.9); cv.save(); cv.scale(.62, .62); cv.translate(0, -420); duck(cv, t, leak); cv.restore()
    cv.save(); cv.translate(0, -262); cv.rotate(a); rope(cv, t, 0, 0, 40, 330, 0); 
    if kid: rope(cv, t, 0, 0, -150, 250, 10); cv.save(); cv.translate(-118, 560); figure(cv, 'KID', t, kpose, kmood, .4, talk=TALK.get('KID'), noshoe=noshoe or None, lt=1); cv.restore()
    cv.translate(60, 545); cv.rotate(-a * .5 + 5 * S(t * 2.4)); stroller(cv, t, who='OTIS', pose=opose, mood=omood, yaw=-.35, talk=TALK.get('OTIS'), lt=1); cv.restore()
def drag(cv, t, mood='panic', slide=1, **k):
    cv.save(); cv.translate(470, -430); cv.rotate(38); kite(cv, t, wob=2.4); cv.restore(); rope(cv, t, 420, -360, 40, -26, 20, 4, wob=9); cv.save(); cv.translate(0, 0); cv.rotate(-7 + 5 * S(t * 17)); figure(cv, 'MILO', t, 'bwave', mood, .5, talk=TALK.get('MILO'), lt=1); cv.restore()
    for i in range(7): u = (t * 2.6 + i / 7) % 1; cv.drawPath(ov(-60 - u * 230, -10 - 120 * u * (1 - u) * (1 + S(i * 3)), 9 - 6 * u, 9 - 6 * u), P('#9FC3E8', 0, 1 - u))
def strollers(cv, t, n=6, dx=190, happy=1, **k):
    r = random.Random(8); cs = ['#3E8FE0', '#E8453C', '#8A5FC2', '#2FA58B', '#F0A92E', '#E86AA0']; w = ['B4', 'B1', 'B2', 'B3', 'B1', 'B4', 'B2']
    for i in range(n): cv.save(); cv.translate((i - (n - 1) / 2) * dx, 12 * (i % 2)); stroller(cv, t + i, cs[i % 6], who=w[i % 7], pose=['bwave', 'btalk', 'bsit'][i % 3] if happy < 2 else 'bwave', mood=['happy', 'wow', 'laugh', 'dry'][i % 4] if happy < 2 else 'laugh', yaw=-.3 if i % 2 else .3, lt=1); cv.restore()
def floaters(cv, t, who='B1', mood='happy', pose='bwave', yaw=.2, col='#FFD23F', **k):
    b = 6 * S(t * 2.2 + len(mood)); cv.translate(0, b); cv.save(); cv.clipRect(skia.Rect.MakeLTRB(-300, -400, 300, -4)); figure(cv, who, t, pose, mood, yaw, talk=TALK.get(who), lt=1); cv.restore()
    p = skia.Op(ov(0, 0, 100, 30), ov(0, -12, 58, 15), skia.PathOp.kDifference_PathOp); shape(cv, p, col, 6, depth=8); cv.drawPath(smooth([(-140, 26 + 3 * S(t * 3)), (-70, 34), (0, 28 + 3 * S(t * 3)), (70, 34), (140, 26)], False), P(0xBBFFFFFF, 5))
def rowphotos(cv, t, lit=0, **k):
    for i, (x, y, r) in enumerate(((-330, -60, -5), (-20, 20, 3), (310, -70, -3), (-250, 210, 4), (240, 200, 5))): cv.save(); cv.translate(x, y); photo(cv, t, (1, 0, 2, 3, 1)[i], 250, 190, r); cv.restore()
def slumpkite(cv, t, **k): cv.save(); cv.rotate(-24); kite(cv, t, wob=.15); cv.restore()
def heldbaby(mood='happy', pose='bsit', yaw=-.3, who='MILO', s=.62, x=16, y=-6):
    def f(cv, S_, q, t): cv.save(); cv.translate(x, y); cv.scale(s, s); figure(cv, who, t, pose, mood, yaw, talk=TALK.get(who), lt=1); cv.restore()
    return f
def held(name, s=1., dx=0, dy=0, rot=0, **kw):
    def f(cv, S_, q, t): x, y = S_[1][0] + q['R'][0] + dx, S_[1][1] + q['R'][1] + dy; cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s); REG[name](cv, t, **kw); cv.restore()
    return f
def pullrope(dx=300, dy=-60, back=60, w=5):
    """the string runs through both fists: a short loose end behind, a tight line to (dx, dy) in front"""
    def f(cv, S_, q, t):
        a, b = [(S_[k][0] + q[n][0], S_[k][1] + q[n][1]) for k, n in ((-1, 'L'), (1, 'R'))]; a, b = (a, b) if a[0] < b[0] else (b, a); j = 5 * S(t * 31); rope(cv, t, b[0], b[1], b[0] + dx, b[1] + dy + j, 0, w, wob=4); rope(cv, t, a[0], a[1], b[0], b[1], 0, w); rope(cv, t, a[0], a[1], a[0] - back * .5, a[1] + back, 18, w, wob=6)
    return f
REG = {k: v for k, v in globals().items() if callable(v) and getattr(v, '__module__', '') == __name__}
if __name__ == '__main__':
    import sys
    s = skia.Surface(1920, 1080); cv = s.getCanvas(); cv.clear(0xFF6FBF5A)
    L = [('stroller', dict(who='OTIS', pose='bwave', mood='shout', yaw=.3), 1), ('duck', {}, .28), ('kite', dict(taped=True), 1), ('cart', {}, .7), ('trampoline', {}, .6), ('cake', {}, 1), ('blanket', {}, .6), ('sandwich', dict(fall=.4), 1.2), ('highchair', dict(pose='bsit', mood='happy', yaw=.2), .8), ('crib', dict(who='MILO', pose='bsit', mood='sad', yaw=.3), .75),
         ('sleeper', {}, .8), ('cat', {}, 1.2), ('mower', {}, .8), ('horse', {}, .75), ('mower', dict(horse_=True), .8), ('sardine', {}, .3), ('invoice', {}, .5), ('padlock', {}, .9), ('photo', {}, .9), ('photo', dict(n=2), .9), ('phone', {}, .9), ('jacket', {}, 1.), ('realduck', {}, 1.2), ('ducktarp', {}, .25), ('traytop', {}, .26), ('handprints', {}, .5), ('cup', dict(spill=.7), 1), ('peppermint', {}, 1), ('bunnyp', {}, 1), ('coat', {}, .6)]
    for i, (n, k, z) in enumerate(L):
        cv.save(); cv.translate(120 + (i % 8) * 238, 240 + (i // 8) * 262); cv.scale(z * .8, z * .8); cv.translate(0, {'kite': -60, 'sandwich': -60, 'sardine': -200, 'invoice': -160, 'padlock': -110, 'photo': -100, 'phone': -130, 'traytop': -300, 'peppermint': -60, 'bunnyp': -60}.get(n, 0)); REG[n](cv, 1.3, **k); cv.restore()
    s.makeImageSnapshot().save(sys.argv[1], skia.kPNG)
