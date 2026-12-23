"""Flat-cartoon explainer scenes for 'The Most Dangerous Frozen Street Treats Ever Sold'."""
import skia, math, numpy as np
from core import *
from scenes import words_at, bg_fill, draw_captions, draw_x, draw_check, overlays, draw_scribble_circle, fmt_num

OUT = '#1E1A1C'
SK = {'a': ('#F3C9A2', '#E2A880'), 'b': ('#C98B5E', '#AD7147'), 'c': ('#8A5A3A', '#6F452B'), 'd': ('#E9B68A', '#D0976A')}
def P(): return skia.Path()
def st(col, w): return paint(col, 255, 'stroke', w)
def grad(x0, y0, x1, y1, a, b):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], [C(a), C(b)]))
    return p
def rgrad(x, y, r, a, b):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r, [C(a), C(b)]))
    return p
def RR(x, y, w, h, r): return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
def poly(pts):
    p = P(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); return p
def rnd(i, k=1.0): return (math.sin(i * 127.1 + k * 311.7) * 43758.5453) % 1.0

BGS = {'cream': None, 'dark': ('#2B2628', '#0C0B0C'), 'maroon': ('#4A1016', '#100406'), 'green': ('#14532D', '#07180E'), 'blue': ('#123A5C', '#06121F'),
       'ice': ('#1D5C7E', '#081B2A'), 'purple': ('#3A1D5C', '#10081C'), 'brown': ('#4A2E16', '#140B05'), 'navy': ('#26304A', '#121722'), 'night': ('#1C2440', '#070A14'), 'teal': ('#0F4A4C', '#051718')}
def toonbg(c, k):
    if k == 'cream' or k is None:
        c.clear(C(CREAM))
        c.drawCircle(W / 2, H / 2, 700, rgrad(W / 2, H / 2, 700, '#FFFAF0', CREAM))
    else: radial_bg(c, *BGS[k])

def smoke(c, x, y, t, n=12, w=90, h=300, r=44, col='#FFFFFF', a=120, dx=0.0, speed=0.45):
    """rising puffs"""
    n = int(n * 1.7); r *= .86
    for i in range(n):
        ph = (t * speed + (i * 0.7548777) % 1) % 1.0
        xx = x + (((i * 0.618034 + .13) % 1) - 0.5) * w * (1 + ph) + dx * ph + math.sin(t * 1.5 + i * 2) * 12 * ph
        yy = y - ph * h
        rr = r * (0.45 + 0.95 * ph) * (0.7 + 0.6 * rnd(i, 2))
        aa = a * math.sin(math.pi * min(1, ph * 1.02 + 0.02)) ** 0.8
        c.drawCircle(xx, yy, rr, paint(col, aa, blur=rr * 0.28))

def fog(c, x, y, w, t, n=16, r=70, a=110, col='#FFFFFF', drop=50):
    """heavy fog hugging the ground, spreading sideways"""
    n = int(n * 1.6)
    for i in range(n):
        ph = (t * 0.22 + i * 0.618034) % 1.0
        side = -1 if i % 2 else 1
        xx = x + side * ph * w * (0.5 + 0.5 * rnd(i, 5))
        yy = y + drop * math.sin(ph * math.pi) + 10 * math.sin(t + i)
        rr = r * (0.5 + ph)
        c.drawCircle(xx, yy, rr, paint(col, a * math.sin(math.pi * ph), blur=rr * 0.35))

def germ(c, x, y, r, t, i=0, col='#7ED957', a=255, mood='evil', sleep=False):
    c.save(); c.translate(x + math.sin(t * 2.2 + i) * r * 0.12, y + math.cos(t * 1.9 + i * 1.7) * r * 0.12); c.rotate(math.sin(t * 1.4 + i) * 12)
    n = 9
    for k in range(n):
        an = 2 * math.pi * k / n + t * 0.3
        c.drawLine(math.cos(an) * r * 0.85, math.sin(an) * r * 0.85, math.cos(an) * r * 1.28, math.sin(an) * r * 1.28, paint(col, a, 'stroke', r * 0.13))
        c.drawCircle(math.cos(an) * r * 1.3, math.sin(an) * r * 1.3, r * 0.12, paint(col, a))
    c.drawCircle(0, 0, r, paint(col, a)); c.drawCircle(-r * 0.3, -r * 0.35, r * 0.22, paint(WHITE, a * 0.35))
    if sleep:
        for s in (-1, 1): c.drawLine(s * r * .3 - r * .16, -r * .05, s * r * .3 + r * .16, -r * .05, paint(OUT, a, 'stroke', r * .09))
        c.drawCircle(0, r * .38, r * .1, paint(OUT, a))
    else:
        for s in (-1, 1):
            c.drawCircle(s * r * .32, -r * .02, r * .2, paint(WHITE, a)); c.drawCircle(s * r * .28, r * .02, r * .1, paint(OUT, a))
            c.drawLine(s * r * .56, -r * .38, s * r * .14, -r * .2, paint(OUT, a, 'stroke', r * .1))
        m = P(); m.addArc(skia.Rect.MakeXYWH(-r * .34, r * .14, r * .68, r * .42), 10, 160); c.drawPath(m, paint(OUT, a, 'stroke', r * .1))
    c.restore()

def rod(c, x, y, L, ang, col, a=255, tail=False, t=0):
    c.save(); c.translate(x, y); c.rotate(ang)
    if tail:
        p = P(); p.moveTo(L / 2, 0)
        for k in range(1, 9): p.lineTo(L / 2 + k * L * .12, math.sin(k * 1.1 + t * 9) * L * .12)
        c.drawPath(p, paint(col, a * .8, 'stroke', L * .05))
    c.drawRRect(RR(-L / 2, -L * .19, L, L * .38, L * .19), paint(col, a)); c.drawRRect(RR(-L * .36, -L * .13, L * .5, L * .09, L * .04), paint(WHITE, a * .4))
    c.restore()

def kid(c, x, y, s=1.0, mood='happy', shirt='#3B9CE0', skin='a', hair='#5A3A22', style='boy', t=0.0, rot=0.0, body=True, arm=None, xeyes=0.0, pants='#3A4664', blue=0.0):
    """(x,y) = head centre. arm=(dx,dy) hand target for right arm. mood happy/sad/sick/faint/shock/cry/puff"""
    sk, sd = SK[skin]
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if style == 'girl':
        c.drawRRect(RR(-106, -80, 212, 150, 74), paint(hair))
        for sx in (-1, 1): c.drawOval(skia.Rect.MakeXYWH(sx * 112 - 30, 18, 60, 92), paint(hair)); c.drawCircle(sx * 104, 22, 13, paint('#FF5C7A'))
    if body:
        for sx in (-34, 34):
            c.drawRRect(RR(sx - 22, 250, 44, 120, 14), paint(pants)); c.drawRRect(RR(sx - 32 + (6 if sx > 0 else -6), 352, 62, 30, 14), paint('#2A2A2E'))
        c.drawRRect(RR(-76, 84, 152, 190, 46), paint(shirt)); c.drawRRect(RR(-76, 214, 152, 60, 20), paint('#000000', 22))
        c.save(); c.translate(-66, 112); c.rotate(14); c.drawRRect(RR(-22, 0, 40, 120, 20), paint(shirt)); c.drawCircle(-2, 128, 20, paint(sk)); c.restore()
        if arm:
            c.drawLine(62, 122, arm[0], arm[1], st(shirt, 40)); c.drawCircle(arm[0], arm[1], 22, paint(sk))
        else:
            c.save(); c.translate(66, 112); c.rotate(-14); c.drawRRect(RR(-18, 0, 40, 120, 20), paint(shirt)); c.drawCircle(2, 128, 20, paint(sk)); c.restore()
        c.drawRect(skia.Rect.MakeXYWH(-20, 66, 40, 32), paint(sd))
    c.drawCircle(-90, 6, 19, paint(sd)); c.drawCircle(90, 6, 19, paint(sd))
    c.drawCircle(0, 0, 90, paint(sk))
    if blue > 0: c.drawCircle(0, 0, 90, paint('#6FA8E8', 150 * blue))
    # hair
    h = P()
    if style in ('boy', 'man'):
        h.moveTo(-92, -8); h.cubicTo(-100, -120, 100, -130, 92, -8); h.cubicTo(70, -52, 30, -62, -10, -50); h.cubicTo(-40, -44, -76, -48, -92, -8)
    else:
        h.moveTo(-94, 10); h.cubicTo(-104, -124, 104, -124, 94, 10); h.cubicTo(80, -44, 40, -66, 0, -62); h.cubicTo(-40, -66, -80, -44, -94, 10)
    h.close(); c.drawPath(h, paint(hair))
    if mood in ('happy', 'puff'):
        c.drawCircle(-50, 30, 15, paint('#F08A8A', 150)); c.drawCircle(50, 30, 15, paint('#F08A8A', 150))
    if mood in ('sick',): c.drawCircle(0, 20, 62, paint('#7FC46A', 80))
    pe = st(OUT, 7)
    blink = (t % 3.1) < 0.12
    if xeyes > 0 or mood == 'faint':
        r = 14
        for ex in (-33, 33):
            c.drawLine(ex - r, -6 - r, ex + r, -6 + r, pe); c.drawLine(ex + r, -6 - r, ex - r, -6 + r, pe)
    elif mood == 'cry':
        for ex in (-33, 33):
            pa = P(); pa.addArc(skia.Rect.MakeXYWH(ex - 17, -12, 34, 24), 200, 140); c.drawPath(pa, pe)
            ty = (t * 120) % 70; c.drawOval(skia.Rect.MakeXYWH(ex * 1.3 - 7, 6 + ty, 14, 20), paint('#5EC2FF', 230 * (1 - ty / 70)))
    elif mood == 'shock':
        for ex in (-33, 33): c.drawCircle(ex, -8, 19, paint(WHITE)); c.drawCircle(ex, -8, 8, paint(OUT))
    elif mood == 'sleep' or blink:
        for ex in (-33, 33):
            pa = P(); pa.addArc(skia.Rect.MakeXYWH(ex - 16, -20, 32, 24), 20, 140); c.drawPath(pa, pe)
    else:
        for ex in (-33, 33): c.drawCircle(ex, -6, 11, paint(OUT)); c.drawCircle(ex + 4, -10, 4, paint(WHITE))
    if mood in ('sad', 'sick', 'shock', 'cry'):
        for s_ in (-1, 1): c.drawLine(s_ * 50, -32, s_ * 20, -44, st(OUT, 6))
    if mood == 'happy':
        m = P(); m.addArc(skia.Rect.MakeXYWH(-28, 14, 56, 44), 0, 180); m.close(); c.drawPath(m, paint('#7A2222'))
    elif mood == 'puff': c.drawOval(skia.Rect.MakeXYWH(-16, 28, 32, 30), paint('#7A2222'))
    elif mood in ('shock',): c.drawOval(skia.Rect.MakeXYWH(-20, 26, 40, 42), paint('#7A2222'))
    elif mood == 'cry': c.drawOval(skia.Rect.MakeXYWH(-24, 28, 48, 34 + 6 * math.sin(t * 14)), paint('#7A2222'))
    elif mood in ('faint', 'sleep'): c.drawLine(-14, 44, 14, 44, st(OUT, 6))
    else:
        m = P(); m.addArc(skia.Rect.MakeXYWH(-20, 34, 40, 28), 200, 140); c.drawPath(m, st(OUT, 6))
    c.restore()

def vendor(c, x, y, s, t, shirt='#F2EFE8', apron='#C8332B', skin='a', cap='#6A4B30', arm=None, stache=True, mood='happy'):
    kid(c, x, y, s, mood, shirt, skin, '#2A1A12', 'man', t, arm=arm, pants='#4A3B30')
    c.save(); c.translate(x, y); c.scale(s, s)
    if apron: c.drawRRect(RR(-52, 130, 104, 160, 14), paint(apron)); c.drawLine(-52, 132, -40, 86, st(apron, 10)); c.drawLine(52, 132, 40, 86, st(apron, 10))
    if cap: c.drawPath(poly([(-98, -44), (-80, -100), (60, -112), (98, -52), (118, -36), (-98, -36)]), paint(cap))
    if stache:
        m = P(); m.moveTo(0, 24); m.cubicTo(-14, 10, -40, 20, -52, 34); m.cubicTo(-30, 42, -10, 38, 0, 30); m.cubicTo(10, 38, 30, 42, 52, 34); m.cubicTo(40, 20, 14, 10, 0, 24); c.drawPath(m, paint('#2A1A12'))
    c.restore()

# ------------------------------------------------------------------ objects (centred at x,y)
PUFFC = ['#FF5C7A', '#FFC72C', '#5AD1FF', '#7ED957', '#FF9A3D', '#C08BFF']
def puffball(c, x, y, r, col, frost=0.0):
    c.drawCircle(x, y, r, paint(col)); c.drawCircle(x - r * .3, y - r * .3, r * .3, paint(WHITE, 110))
    if frost > 0: c.drawCircle(x, y, r, paint('#DDF4FF', 170 * frost)); 
    for k in range(5): c.drawCircle(x + r * .55 * math.cos(k * 1.3), y + r * .55 * math.sin(k * 1.3), r * .08, paint('#000000', 40))

def dragon_cup(c, x, y, s, t, smk=1.0, label=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    if smk: smoke(c, 0, -110, t, 14, 190, 330, 52, a=110 * smk)
    for i in range(11): puffball(c, -92 + (i % 6) * 37 + (18 if i > 5 else 0), -104 - (34 if i > 5 else 0), 27, PUFFC[i % 6], 0.35)
    cup = poly([(-132, -96), (132, -96), (100, 170), (-100, 170)]); c.drawPath(cup, grad(-130, 0, 130, 0, '#7A35C9', '#4D1C8F'))
    c.drawRRect(RR(-142, -112, 284, 30, 14), paint('#9B57E8'))
    if label:
        text(c, "DRAGON'S", 0, 10, font('anton', 56), YEL, 'c', stroke='#2A0F50', sw=8); text(c, 'BREATH', 0, 72, font('anton', 60), WHITE, 'c', stroke='#2A0F50', sw=8)
    # little flame
    f = P(); f.moveTo(0, 90); f.cubicTo(34, 118, 26, 150, 0, 152); f.cubicTo(-28, 150, -30, 124, 0, 90); c.drawPath(f, paint('#5AD1FF'))
    if smk:
        for sx in (-1, 1): smoke(c, sx * 120, -60, t + sx, 7, 60, -210, 34, a=90 * smk, dx=sx * 60)
    c.restore()

def ln2_tank(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRRect(RR(-120, -160, 240, 380, 60), grad(-120, 0, 120, 0, '#D8DEE4', '#8D98A3')); c.drawRect(skia.Rect.MakeXYWH(-44, -230, 88, 84), paint('#A9B3BD')); c.drawRRect(RR(-60, -262, 120, 44, 12), paint('#5B6670'))
    c.drawRRect(RR(-90, -130, 26, 300, 13), paint(WHITE, 110))
    c.drawPath(poly([(0, -70), (76, 60), (-76, 60)]), paint(YEL)); c.drawPath(poly([(0, -70), (76, 60), (-76, 60)]), st(INK, 8)); text(c, 'N₂' if False else 'N2', 0, 42, font('anton', 66), INK, 'c')
    text(c, 'LIQUID NITROGEN', 0, 130, font('anton', 32), INK, 'c')
    smoke(c, 0, -262, t, 9, 70, 190, 30, a=110)
    c.restore()

def slush_cup(c, x, y, s, t=0, col='#2FA8FF', col2='#FF3B5C', fill=1.0, melt=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    cup = poly([(-100, -120), (100, -120), (74, 180), (-74, 180)])
    c.save(); c.clipPath(cup, True)
    yy = 180 - 300 * fill
    c.drawRect(skia.Rect.MakeXYWH(-120, yy, 240, 320), grad(0, yy, 0, 180, col2, col))
    for i in range(36): c.drawCircle(-100 + 200 * rnd(i), yy + 300 * rnd(i, 2), 4 + 7 * rnd(i, 3), paint(WHITE, 90))
    c.restore()
    if fill > 0.85:
        dm = P(); dm.addArc(skia.Rect.MakeXYWH(-104, -226, 208, 214), 180, 180); dm.close(); c.drawPath(dm, paint(col2)); 
        for i in range(16): c.drawCircle(-80 + 160 * rnd(i, 7), -130 - 70 * rnd(i, 8), 6, paint(WHITE, 110))
        c.drawPath(dm, paint(WHITE, 60)); c.drawPath(dm, st('#FFFFFF', 5))
    c.drawPath(cup, paint(WHITE, 34)); c.drawPath(cup, st('#EAF6FF', 6)); c.drawRRect(RR(-112, -134, 224, 24, 12), paint('#F4FAFF'))
    c.drawLine(24, -150, 66, -300, st('#FFD93B', 20)); c.drawLine(66, -300, 118, -318, st('#FFD93B', 20))
    c.drawRRect(RR(-60, 0, 120, 74, 12), paint(WHITE, 235)); text(c, 'SLUSH', 0, 52, font('anton', 44), '#E5322B', 'c')
    c.restore()

def dryice(c, x, y, s, t, smk=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    f1 = poly([(-130, -60), (70, -60), (70, 90), (-130, 90)]); top = poly([(-130, -60), (-60, -120), (140, -120), (70, -60)]); sd = poly([(70, -60), (140, -120), (140, 30), (70, 90)])
    c.drawPath(f1, paint('#EEF6FA')); c.drawPath(top, paint(WHITE)); c.drawPath(sd, paint('#C9DCE6'))
    for p_ in (f1, top, sd): c.drawPath(p_, st('#B5CBD8', 4))
    for i in range(14): c.drawCircle(-120 + 180 * rnd(i), -50 + 130 * rnd(i, 4), 3 + 4 * rnd(i, 5), paint('#C6DAE4'))
    if smk: smoke(c, 0, -90, t, 10, 220, 200, 44, a=95 * smk); fog(c, 0, 90, 330, t, 16, 60, 120 * smk)
    c.restore()

def icecube(c, x, y, s, t, melt=0.0, col='#A9E1FF'):
    c.save(); c.translate(x, y); c.scale(s, s)
    if melt > 0: c.drawOval(skia.Rect.MakeXYWH(-170 * melt - 40, 78, 340 * melt + 80, 44), paint('#7CCBF5', 190))
    k = 1 - 0.45 * melt
    c.save(); c.translate(0, 90); c.scale(k, k); c.translate(0, -90)
    f1 = poly([(-110, -60), (70, -60), (70, 90), (-110, 90)]); top = poly([(-110, -60), (-50, -116), (130, -116), (70, -60)]); sd = poly([(70, -60), (130, -116), (130, 34), (70, 90)])
    c.drawPath(f1, paint(col, 205)); c.drawPath(top, paint('#D7F3FF', 225)); c.drawPath(sd, paint('#6FC1EC', 215))
    for p_ in (f1, top, sd): c.drawPath(p_, st('#FFFFFF', 5))
    c.drawLine(-80, -30, -80, 40, paint(WHITE, 200, 'stroke', 12))
    c.restore(); c.restore()

def snowcone(c, x, y, s, t=0, syrup=1.0, plain=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawPath(poly([(-104, -10), (104, -10), (0, 270)]), paint('#FFFFFF')); c.drawPath(poly([(-104, -10), (104, -10), (0, 270)]), st('#D8D2C4', 5))
    for i in range(3): c.drawPath(poly([(-70 + i * 60, -10), (-40 + i * 60, -10), (6, 262), (-2, 262)]), paint(['#E5322B', '#2FA8FF', '#FFC72C'][i], 190))
    dome = P(); dome.addArc(skia.Rect.MakeXYWH(-124, -168, 248, 316), 180, 180); dome.close()
    c.drawPath(dome, paint('#F2FAFF'))
    if syrup > 0 and not plain:
        c.save(); c.clipPath(dome, True)
        yb = lerp(-170, 0, syrup)
        for col, x0, x1 in (('#FF3B5C', -130, -40), ('#FFC72C', -40, 42), ('#2FA8FF', 42, 130)):
            p = P(); p.moveTo(x0, -180); p.lineTo(x1, -180); p.lineTo(x1, yb)
            p.cubicTo(x1 - 20, yb + 22, x0 + 20, yb - 20, x0, yb); p.close(); c.drawPath(p, paint(col, 215))
        c.restore()
    c.save(); c.clipPath(dome, True)
    for i in range(46): c.drawCircle(-124 + 248 * rnd(i), -160 + 160 * rnd(i, 2), 3 + 6 * rnd(i, 3), paint(WHITE, 130))
    c.restore()
    c.drawRRect(RR(-128, -18, 256, 20, 10), paint('#F2FAFF'))
    c.restore()

def lickglass(c, x, y, s, t=0, fill=1.0, cut=False, germs=0, col='#FFF3D2'):
    """thick Victorian penny-lick glass"""
    c.save(); c.translate(x, y); c.scale(s, s)
    g = P(); g.moveTo(-96, -150); g.lineTo(96, -150); g.cubicTo(92, -40, 40, 0, 26, 20); g.lineTo(26, 80); g.cubicTo(30, 104, 80, 108, 92, 132); g.lineTo(-92, 132); g.cubicTo(-80, 108, -30, 104, -26, 80); g.lineTo(-26, 20); g.cubicTo(-40, 0, -92, -40, -96, -150); g.close()
    c.drawPath(g, grad(-96, 0, 96, 0, '#CFEAF5', '#93BFD4'))
    if fill > 0:
        b = P(); b.moveTo(-78, -150); b.lineTo(78, -150); b.cubicTo(60, -104, 24, -96, 0, -94); b.cubicTo(-24, -96, -60, -104, -78, -150); b.close(); c.drawPath(b, paint(col))
        d = P(); d.addArc(skia.Rect.MakeXYWH(-84, -150 - 74 * fill, 168, 148 * fill), 180, 180); d.close(); c.drawPath(d, paint(col)); c.drawCircle(-28, -176, 14, paint(WHITE, 150))
    c.drawPath(g, st('#F4FCFF', 6)); c.drawLine(-70, -120, -48, -60, paint(WHITE, 190, 'stroke', 10))
    c.restore()
    for i in range(int(germs)):
        germ(c, x + (rnd(i, 9) - .5) * 200 * s, y - 90 * s + (rnd(i, 4) - .5) * 210 * s, (15 + 9 * rnd(i, 6)) * s * 1.3, t, i, ['#7ED957', '#B4E04C', '#59C9A5'][i % 3])

def cone(c, x, y, s, t=0, col='#FFF3D2', col2='#FF8FB1'):
    c.save(); c.translate(x, y); c.scale(s, s)
    k = poly([(-84, 0), (84, 0), (0, 250)]); c.drawPath(k, paint('#E3A457')); c.save(); c.clipPath(k, True)
    for i in range(-6, 8): c.drawLine(i * 34, -20, i * 34 + 130, 260, st('#C1803A', 5)); c.drawLine(i * 34, -20, i * 34 - 130, 260, st('#C1803A', 5))
    c.restore()
    c.drawCircle(0, -60, 98, paint(col)); c.drawCircle(-34, -98, 22, paint(WHITE, 130)); c.drawCircle(4, -172, 78, paint(col2)); c.drawCircle(-20, -200, 18, paint(WHITE, 130))
    for i in range(5): c.drawCircle(-76 + i * 38, 4, 21, paint(col))
    c.restore()

def barrow(c, x, y, s, t, sign='ICES 1d', col='#B5402F'):
    c.save(); c.translate(x, y); c.scale(s, s)
    for px in (-200, 190): c.drawRect(skia.Rect.MakeXYWH(px, -330, 14, 250), paint('#7A5230'))
    for i in range(8): 
        c.drawRect(skia.Rect.MakeXYWH(-240 + i * 62, -380, 62, 62), paint([WHITE, col][i % 2])); c.drawArc(skia.Rect.MakeXYWH(-240 + i * 62, -350, 62, 62), 0, 180, True, paint([WHITE, col][i % 2]))
    c.drawRRect(RR(-230, -90, 460, 150, 14), paint(col)); c.drawRRect(RR(-214, -74, 428, 118, 10), st('#F0C660', 6)); text(c, sign, 0, 12, font('anton', 74), '#F7E3B0', 'c')
    for bx in (-120, 10): c.drawRRect(RR(bx, -170, 100, 84, 12), paint('#C9CED3')); c.drawOval(skia.Rect.MakeXYWH(bx, -184, 100, 30), paint('#E9EDF0'))
    c.drawLine(230, -20, 330, -50, st('#7A5230', 16))
    for wx in (-130, 130):
        c.drawCircle(wx, 90, 66, st('#4A3322', 14))
        for k in range(8): a = k * math.pi / 4 + t * .6; c.drawLine(wx, 90, wx + 62 * math.cos(a), 90 + 62 * math.sin(a), st('#6A4B30', 7))
        c.drawCircle(wx, 90, 14, paint('#4A3322'))
    c.restore()

def crank(c, x, y, s, t, spin=True):
    """hand crank ice cream bucket"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawPath(poly([(-130, -90), (130, -90), (108, 170), (-108, 170)]), paint('#A9713D'))
    for i in range(-4, 5): c.drawLine(i * 28, -90, i * 24, 170, st('#8A5829', 4))
    for yy in (-50, 120): c.drawRect(skia.Rect.MakeXYWH(-128 + (yy + 50) * .07, yy, 256 - (yy + 50) * .14, 20), paint('#5F666D'))
    c.drawRRect(RR(-70, -170, 140, 90, 12), paint('#C9CED3')); c.drawRect(skia.Rect.MakeXYWH(-140, -196, 280, 32), paint('#5F666D'))
    a = t * 5 if spin else 0.6
    ex = 170 + 60 * math.cos(a) * .5; ey = -180 + 70 * math.sin(a)
    c.drawLine(120, -180, 170, -180, st('#5F666D', 18)); c.drawLine(170, -180, ex, ey, st('#3E444A', 16)); c.drawRRect(RR(ex - 14, ey - 34, 28, 68, 12), paint('#7A4A22'))
    c.restore()

def shake(c, x, y, s, t=0, col='#F08A4B', germs=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    g = poly([(-88, -170), (88, -170), (62, 170), (-62, 170)])
    c.save(); c.clipPath(g, True); c.drawRect(skia.Rect.MakeXYWH(-100, -140, 200, 320), grad(0, -140, 0, 170, col, '#D9672B')); c.restore()
    c.drawRRect(RR(-84, -158, 168, 34, 17), paint('#FFD9BC')); c.drawPath(g, paint(WHITE, 30)); c.drawPath(g, st('#F4FCFF', 7)); c.drawRRect(RR(-74, 168, 148, 20, 10), paint('#F4FCFF'))
    c.drawLine(20, -150, 60, -290, st('#E5322B', 18)); c.drawLine(-58, -120, -46, 90, paint(WHITE, 120, 'stroke', 12)); c.restore()
    for i in range(int(germs)): rod(c, x + (rnd(i) - .5) * 120 * s, y + (rnd(i, 2) - .4) * 240 * s, 42 * s, i * 57 + 20 * math.sin(t * 2 + i), '#7ED957', tail=True, t=t + i)

def mamey(c, x, y, s, cutopen=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.rotate(-18); c.drawOval(skia.Rect.MakeXYWH(-260, -90, 270, 190), paint('#8A5A36')); 
    for i in range(24): c.drawCircle(-240 + 230 * rnd(i), -70 + 150 * rnd(i, 2), 3, paint('#6B4226'))
    c.restore()
    c.save(); c.rotate(12); c.drawOval(skia.Rect.MakeXYWH(-40, -96, 290, 200), paint('#8A5A36')); c.drawOval(skia.Rect.MakeXYWH(-26, -82, 262, 172), paint('#F2703A')); c.drawOval(skia.Rect.MakeXYWH(-10, -68, 230, 144), paint('#F98A4F'))
    c.drawOval(skia.Rect.MakeXYWH(50, -34, 120, 70), paint('#3A1E12')); c.drawOval(skia.Rect.MakeXYWH(66, -26, 70, 22), paint('#7A4A30')); c.restore()
    c.restore()

def truck(c, x, y, s, t, col='#F2B21B', label='ICE CREAM', sub='HOME DELIVERY', move=True):
    c.save(); c.translate(x, y + (math.sin(t * 16) * 2.5 if move else 0)); c.scale(s, s)
    c.drawRRect(RR(-330, -250, 470, 330, 22), paint(col)); c.drawRect(skia.Rect.MakeXYWH(-330, 20, 470, 26), paint('#8A2E12')); c.drawRRect(RR(-300, -222, 410, 214, 12), paint('#000000', 18))
    cab = P(); cab.moveTo(140, -170); cab.lineTo(238, -170); cab.lineTo(300, -50); cab.lineTo(330, -30); cab.lineTo(330, 80); cab.lineTo(140, 80); cab.close(); c.drawPath(cab, paint(col))
    c.drawPath(poly([(158, -148), (228, -148), (276, -50), (158, -50)]), paint('#BFE6F7')); c.drawRect(skia.Rect.MakeXYWH(140, -170, 8, 250), paint('#000000', 50))
    text(c, label, -95, -110, font('anton', 100), '#6A1F0E', 'c'); text(c, sub, -95, -34, font('anton', 50), WHITE, 'c')
    c.drawRect(skia.Rect.MakeXYWH(-340, 70, 680, 24), paint('#3A3A3E')); c.drawCircle(322, 20, 14, paint('#FFF6C8'))
    for wx in (-210, 220):
        c.drawCircle(wx, 96, 58, paint('#1E1E20')); c.drawCircle(wx, 96, 28, paint('#C9CED3')); a = t * 9 if move else 0
        for k in range(5): c.drawLine(wx, 96, wx + 26 * math.cos(a + k * 1.257), 96 + 26 * math.sin(a + k * 1.257), st('#7B8288', 6))
    c.restore()

def van(c, x, y, s, t, holes=0.0, dark=0.0, cone_=True, move=False, flip=False):
    """1980s UK ice cream van"""
    c.save(); c.translate(x, y + (math.sin(t * 14) * 2 if move else 0)); c.scale(s, s)
    body = P(); body.moveTo(-330, -210); body.lineTo(190, -210); body.lineTo(300, -60); body.lineTo(336, -40); body.lineTo(336, 80); body.lineTo(-330, 80); body.close()
    c.drawPath(body, paint('#FBF3E4')); c.drawRect(skia.Rect.MakeXYWH(-330, 4, 666, 30), paint('#F26D9A')); c.drawRect(skia.Rect.MakeXYWH(-330, 34, 666, 46), paint('#6CC3E8'))
    c.drawPath(poly([(176, -186), (196, -186), (276, -62), (176, -62)]), paint('#A9DDF2'))
    c.drawRRect(RR(-250, -168, 270, 128, 8), paint('#4B5A66')); c.drawRRect(RR(-250, -168, 270, 128, 8), st('#E5322B', 10)); c.drawRect(skia.Rect.MakeXYWH(-270, -42, 310, 20), paint('#D8D2C4'))
    for i in range(7): c.drawPath(poly([(-270 + i * 46, -186), (-224 + i * 46, -186), (-228 + i * 46, -150), (-266 + i * 46, -150)]), paint(['#E5322B', WHITE][i % 2]))
    c.drawRRect(RR(-330, -262, 420, 56, 10), paint('#E5322B')); c.save(); c.translate(-120, 0); c.scale(-1 if flip else 1, 1); text(c, 'ICE CREAM', 0, -216, font('anton', 48), WHITE, 'c'); c.restore()
    if cone_: cone(c, 158, -300, 0.36, t)
    c.drawRect(skia.Rect.MakeXYWH(-340, 74, 684, 22), paint('#3A3A3E')); c.drawCircle(324, 12, 15, paint('#FFF6C8'))
    for wx in (-210, 210):
        c.drawCircle(wx, 98, 54, paint('#1E1E20')); c.drawCircle(wx, 98, 26, paint('#C9CED3')); a = t * 9 if move else 0
        for k in range(5): c.drawLine(wx, 98, wx + 24 * math.cos(a + k * 1.257), 98 + 24 * math.sin(a + k * 1.257), st('#7B8288', 6))
    if holes > 0:
        for hx, hy in ((206, -120), (232, -92), (196, -84)):
            c.drawCircle(hx, hy, 8, paint(OUT))
            for k in range(8): a = k * math.pi / 4 + hx; c.drawLine(hx, hy, hx + 26 * holes * math.cos(a), hy + 26 * holes * math.sin(a), st('#F4FCFF', 3))
    if dark > 0: c.drawPath(body, paint('#050814', 255 * dark))
    c.restore()

def tub(c, x, y, s, col, bad=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    d = P(); d.addArc(skia.Rect.MakeXYWH(-72, -78, 144, 100), 180, 180); d.close(); c.drawPath(d, paint(col)); c.drawCircle(-26, -52, 10, paint(WHITE, 130))
    c.drawPath(poly([(-84, -28), (84, -28), (66, 74), (-66, 74)]), paint('#F4F4F0')); c.drawRect(skia.Rect.MakeXYWH(-80, 0, 160, 34), paint(col)); c.drawRRect(RR(-90, -38, 180, 18, 8), paint(WHITE))
    c.restore()

OBJ = {'dragon': lambda c: dragon_cup(c, 300, 390, 1.2, 1.3), 'slush': lambda c: slush_cup(c, 300, 370, 1.05), 'dryice': lambda c: dryice(c, 300, 330, 1.35, 1.0),
       'snowcone': lambda c: snowcone(c, 300, 250, 1.15), 'lick': lambda c: lickglass(c, 300, 330, 1.35), 'barrow': lambda c: barrow(c, 290, 400, .85, 0), 'crank': lambda c: crank(c, 280, 320, 1.2, 0, False),
       'shake': lambda c: shake(c, 300, 340, 1.15), 'truck': lambda c: truck(c, 300, 330, .8, 0, move=False), 'cone': lambda c: cone(c, 300, 300, 1.05), 'van': lambda c: van(c, 300, 340, .8, 0), 'tank': lambda c: ln2_tank(c, 300, 340, 1.1, 1.0), 'mamey': lambda c: mamey(c, 300, 300, 1.05)}
def export(name):
    fn = f'{S}/assets/cut/{name}.png'
    s_ = skia.Surface(600, 640); c = s_.getCanvas(); c.clear(0); OBJ[name](c)
    import cv2; a = s_.toarray(colorType=skia.kBGRA_8888_ColorType); ys, xs = np.nonzero(a[..., 3] > 8); cv2.imwrite(fn, a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]); return fn

# ================================================================== SCENES
def extras(c, t, d, p, X):
    """shared title / pills / notes / stamps for toon scenes"""
    if p.get('title'): pill(c, p['title'], W / 2, 86, 46, INK if p.get('bg') in (None, 'cream') else RED, YEL if p.get('bg') in (None, 'cream') else WHITE, 'anton', rot=-1.5, sc=pop(t, 0.0))
    for q in p.get('pills', []):
        s, x, y, at = q[:4]; col = q[4] if len(q) > 4 else YEL
        fg = WHITE if col in (RED, INK, '#3B72B8', GREEN) else INK
        pill(c, s, x, y, q[5] if len(q) > 5 else 36, col, fg, sc=pop(t, words_at(X, at, 0.4)))
    if p.get('note'):
        nx, ny, nr = p.get('note_xy', (W * .8, H * .24, -7)); marker(c, p['note'], nx, ny, p.get('note_size', 66), p.get('note_color', YEL if p.get('bg') not in (None, 'cream') else RED), nr, prog_=e_out(prog(t, words_at(X, p.get('note_at'), .5), .4)))
    if p.get('stamp'):
        sx, sy = p.get('stamp_xy', (W * .76, H * .3)); stamp(c, p['stamp'], sx, sy, t, words_at(X, p.get('stamp_at'), d * .5), p.get('stamp_size', 110), p.get('stamp_color', RED), p.get('stamp_rot', -10), p.get('stamp_sub'))
    credit(c, p.get('credit'))

def toon_obj(c, t, d, p, X):
    """one or more hero objects popping in"""
    toonbg(c, p.get('bg', 'maroon'))
    for q in p['objs']:
        name, x, y, s, at = q[:5]; k = pop(t, words_at(X, at, 0.05), .4)
        if k <= 0: continue
        c.save(); c.translate(x, y + math.sin(t * 1.5 + x) * 7); c.rotate((q[5] if len(q) > 5 else 0) + math.sin(t * 1.1 + x) * 1.6); c.scale(k * s, k * s)
        {'dragon': lambda: dragon_cup(c, 0, 0, 1, t), 'slush': lambda: slush_cup(c, 0, 0, 1, t), 'dryice': lambda: dryice(c, 0, 0, 1, t), 'ice': lambda: icecube(c, 0, 0, 1, t), 'snowcone': lambda: snowcone(c, 0, 0, 1, t),
         'plaincone': lambda: snowcone(c, 0, 0, 1, t, plain=True), 'lick': lambda: lickglass(c, 0, 0, 1, t), 'emptylick': lambda: lickglass(c, 0, 0, 1, t, fill=0), 'barrow': lambda: barrow(c, 0, 0, 1, t), 'crank': lambda: crank(c, 0, 0, 1, t), 'shake': lambda: shake(c, 0, 0, 1, t),
         'mamey': lambda: mamey(c, 0, 0, 1), 'truck': lambda: truck(c, 0, 0, 1, t), 'van': lambda: van(c, 0, 0, 1, t), 'cone': lambda: cone(c, 0, 0, 1, t), 'tank': lambda: ln2_tank(c, 0, 0, 1, t),
         'germ': lambda: germ(c, 0, 0, 100, t), 'money': lambda: money(c, t), 'phone': lambda: phone(c, 0, 0, 1, t), 'glycerol': lambda: jug(c, 'GLYCEROL', '#C9E76B'), 'sugar': lambda: sugarbag(c), 'sun': lambda: sunny(c, t), 'egg': lambda: egg(c), 'ambulance': lambda: ambulance(c, 0, 0, 1, t),
         'biscuit': lambda: (dragon_cup(c, 0, 0, 1, t, label=False)), 'paan': lambda: paan(c, t), 'cocktail': lambda: cocktail(c, 0, 0, 1, t), 'gavel': lambda: gavel(c, t), 'bucket': lambda: bucket(c, t), 'lemon': lambda: lickglass(c, 0, 0, 1.2, t, col='#FFE74A'), 'vanilla': lambda: lickglass(c, 0, 0, 1.2, t, col='#FFF3D2'), 'drip': lambda: drip(c, t), 'petri': lambda: petri(c, t), 'epi': lambda: epi(c), 'icecup': lambda: tub(c, 0, 0, 1.6, '#FFF1C9'), 'target': lambda: target(c, t), 'pineapple': lambda: pineapple(c), 'bolt': lambda: bolt(c, t), 'tub': lambda: tub(c, 0, 0, 1.6, '#FF9DBB'), 'glycerolx': lambda: jug(c, 'GLYCEROL', '#C9E76B')}[name]()
        c.restore()
    if p.get('x_at') is not None: draw_x(c, *p.get('x_xy', (W / 2, H / 2)), p.get('x_r', 220), t, words_at(X, p['x_at'], d * .5))
    if p.get('check_at') is not None: draw_check(c, *p.get('check_xy', (W / 2, H / 2)), p.get('check_r', 120), t, words_at(X, p['check_at'], d * .5))
    extras(c, t, d, p, X)

def money(c, t):
    for i in range(3):
        c.save(); c.translate(i * 26 - 26, -i * 46); c.rotate(-8 + 6 * i); c.drawRRect(RR(-150, -70, 300, 140, 12), paint('#4FA66A')); c.drawRRect(RR(-134, -54, 268, 108, 8), st('#BFE8C8', 5)); c.drawCircle(0, 0, 40, paint('#BFE8C8')); text_mid(c, '£', 0, 0, font('anton', 56), '#1F5A34'); c.restore()
def jug(c, lab, col):
    c.drawRRect(RR(-100, -120, 200, 290, 34), paint('#F1F4EE')); c.drawRRect(RR(-86, -20, 172, 176, 22), paint(col)); c.drawRRect(RR(-34, -176, 68, 62, 8), paint('#E5322B')); c.drawRRect(RR(-92, 10, 184, 70, 6), paint(INK)); text(c, lab, 0, 62, font('anton', 44), WHITE, 'c'); text(c, 'E422', 0, 130, font('anton', 40), INK, 'c')
def sugarbag(c):
    c.drawPath(poly([(-104, -120), (104, -120), (120, 170), (-120, 170)]), paint(WHITE)); c.drawRect(skia.Rect.MakeXYWH(-108, -140, 216, 32), paint('#D5E3EE')); c.drawRect(skia.Rect.MakeXYWH(-114, -10, 228, 90), paint('#F26D9A')); text(c, 'SUGAR', 0, 62, font('anton', 72), WHITE, 'c')
def sunny(c, t):
    for i in range(12): a = i * math.pi / 6 + t * .4; c.drawLine(130 * math.cos(a), 130 * math.sin(a), 178 * math.cos(a), 178 * math.sin(a), st('#FFC72C', 16))
    c.drawCircle(0, 0, 104, paint('#FFB52C'))
def egg(c):
    p = P(); p.moveTo(0, -130); p.cubicTo(80, -120, 112, 20, 100, 60); p.cubicTo(80, 140, -80, 140, -100, 60); p.cubicTo(-112, 20, -80, -120, 0, -130); c.drawPath(p, paint('#F6E3CB')); c.drawCircle(-36, -40, 22, paint(WHITE, 150))
def ambulance(c, x, y, s, t, move=True):
    c.save(); c.translate(x, y + math.sin(t * 15) * 2.5); c.scale(s, s)
    c.drawRRect(RR(-320, -200, 440, 270, 18), paint('#FAFAFA')); c.drawPath(poly([(120, -140), (220, -140), (286, -30), (320, -14), (320, 70), (120, 70)]), paint('#FAFAFA')); c.drawPath(poly([(140, -120), (210, -120), (258, -30), (140, -30)]), paint('#A9DDF2'))
    c.drawRect(skia.Rect.MakeXYWH(-320, -10, 640, 34), paint(RED)); c.drawRect(skia.Rect.MakeXYWH(-142, -160, 40, 120), paint(RED)); c.drawRect(skia.Rect.MakeXYWH(-182, -120, 120, 40), paint(RED))
    on = int(t * 6) % 2; c.drawRRect(RR(-40, -232, 60, 34, 8), paint('#FF3B3B' if on else '#7A1414')); c.drawRRect(RR(30, -232, 60, 34, 8), paint('#2F6BFF' if not on else '#14296B'))
    c.drawCircle(-10 if on else 60, -215, 90, paint('#FF3B3B' if on else '#2F6BFF', 70, blur=40))
    for wx in (-200, 200): c.drawCircle(wx, 78, 52, paint('#1E1E20')); c.drawCircle(wx, 78, 24, paint('#C9CED3'))
    c.restore()
def paan(c, t):
    smoke(c, 0, -60, t, 13, 240, 300, 50, a=130); c.drawOval(skia.Rect.MakeXYWH(-230, 60, 460, 80), paint('#C9CED3')); c.drawOval(skia.Rect.MakeXYWH(-200, 62, 400, 54), paint('#E9EDF0'))
    c.drawPath(poly([(-130, 84), (0, -110), (130, 84)]), paint('#2F8A3E')); c.drawPath(poly([(-60, 84), (0, -110), (40, 84)]), paint('#3FA551')); c.drawLine(0, -100, -10, 80, st('#1F6A2C', 6)); c.drawCircle(0, -112, 20, paint(RED)); c.drawLine(30, -30, 70, 20, st('#1F6A2C', 5))
    fog(c, 0, 96, 330, t, 14, 50, 130)
def cocktail(c, x, y, s, t, fill=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    g = poly([(-90, -120), (90, -120), (66, 150), (-66, 150)]); c.save(); c.clipPath(g, True); c.drawRect(skia.Rect.MakeXYWH(-100, 150 - 230 * fill, 200, 240), grad(0, -80, 0, 150, '#5A2A12', '#2A1006')); c.restore()
    c.drawPath(g, paint(WHITE, 40)); c.drawPath(g, st('#F4FCFF', 7)); 
    if fill > .1: smoke(c, 0, -100, t, 14, 150, 330, 50, a=140); fog(c, 0, 150, 300, t, 12, 46, 110)
    c.restore()
def gavel(c, t):
    a = -30 + 30 * abs(math.sin(t * 4)) if t < 1.2 else 0
    c.drawRRect(RR(-150, 110, 300, 40, 12), paint('#6A3F20')); c.save(); c.translate(60, 60); c.rotate(a); c.drawLine(0, -20, 240, 40, st('#8A5829', 26)); c.drawRRect(RR(-90, -70, 110, 150, 14), paint('#A9713D')); c.drawRect(skia.Rect.MakeXYWH(-90, -46, 110, 14), paint('#E3B25A')); c.drawRect(skia.Rect.MakeXYWH(-90, 40, 110, 14), paint('#E3B25A')); c.restore()
def bucket(c, t):
    c.drawPath(poly([(-170, -90), (170, -90), (130, 160), (-130, 160)]), paint('#8C9197')); c.drawOval(skia.Rect.MakeXYWH(-170, -124, 340, 68), paint('#6A6F74')); c.drawOval(skia.Rect.MakeXYWH(-154, -116, 308, 52), paint('#6B7A3A'))
    for i in range(5): c.drawCircle(-110 + i * 55, -92 + 6 * math.sin(t * 2 + i), 8, paint('#A3B35E'))
    c.drawArc(skia.Rect.MakeXYWH(-170, -260, 340, 340), 200, 140, False, st('#4B5055', 9))
def petri(c, t):
    c.drawCircle(0, 0, 210, paint('#DCEBF2', 70)); c.drawCircle(0, 0, 190, paint('#F3E3A8')); 
    for i in range(26):
        k = e_out(prog(t, .2 + i * .05, .5)); a = rnd(i) * 6.283; r = 170 * math.sqrt(rnd(i, 2)); c.drawCircle(r * math.cos(a), r * math.sin(a), (6 + 14 * rnd(i, 3)) * k, paint(['#6FAF3A', '#8C6A2A', '#D9D2A0'][i % 3]))
    c.drawCircle(0, 0, 200, st('#F4FCFF', 12))
def phone(c, x, y, s, t, likes=None):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRRect(RR(-190, -370, 380, 740, 46), paint('#0E0E10')); scr = RR(-172, -350, 344, 700, 30); c.save(); c.clipRRect(scr, True)
    c.drawRect(skia.Rect.MakeXYWH(-172, -350, 344, 700), grad(0, -350, 0, 350, '#3A1D5C', '#120820')); kid(c, -10, -60, 1.0, 'puff', '#FF5C7A', 'b', '#1A1210', 'girl', t)
    for sx in (-1, 1): smoke(c, sx * 14 - 10, -40, t * 1.6 + sx, 9, 30, -170, 30, a=190, dx=sx * 130)
    for i in range(6):
        ph = (t * .55 + i / 6) % 1; heart(c, 128 + 18 * math.sin(i * 3 + t * 3), 160 - ph * 330, 16 + 8 * rnd(i), 255 * (1 - ph))
    heart(c, 128, 180, 22, 255); text(c, '#fyp  smoking snack', -150, 312, font('archivo', 24), WHITE, 'l')
    if likes: text(c, likes, 128, 232, font('archivo', 24), WHITE, 'c')
    c.restore(); c.drawRRect(RR(-60, -362, 120, 20, 10), paint('#0E0E10')); c.restore()
def heart(c, x, y, r, a=255, col='#FF3B5C'):
    p = P(); p.moveTo(x, y + r); p.cubicTo(x - 2 * r, y - r * .2, x - r, y - 1.4 * r, x, y - r * .4); p.cubicTo(x + r, y - 1.4 * r, x + 2 * r, y - r * .2, x, y + r); c.drawPath(p, paint(col, a))

# ---- dragon breath
def toon_dbreath(c, t, d, p, X):
    """kid eats a puff, fog pours out of the nose"""
    toonbg(c, p.get('bg', 'purple')); mode = p.get('mode', 'breathe')
    b = words_at(X, p.get('b_at'), .7); k = pop(t, 0, .4)
    if mode == 'breathe':
        on = t > b
        x, y = p.get('xy', (760, 440))
        kid(c, x, y, 1.5 * k, 'puff' if on else 'happy', '#FF7A3D', 'a', '#5A3A22', 'boy', t, arm=(150, 60) if not on else (150, 200))
        if not on: puffball(c, x + 1.5 * 150 - 20, y + 1.5 * 40 - 20, 34, '#FFC72C', .4); smoke(c, x + 210, y + 20, t, 7, 40, 130, 24, a=130)
        dragon_cup(c, 1420, 640, 1.0 * pop(t, .1, .4), t)
        if on:
            g = clamp((t - b) / .5)
            for sx in (-1, 1): smoke(c, x + sx * 22, y + 50, (t - b) + sx * .3 + 5, 16, 40, -260, 62 * g, a=205, dx=sx * 330, speed=.7)
    elif mode == 'dip':
        c.drawRRect(RR(560, 560, 800, 330, 40), grad(560, 0, 1360, 0, '#AEB9C3', '#707C87')); c.drawOval(skia.Rect.MakeXYWH(560, 500, 800, 130), paint('#8794A0')); c.drawOval(skia.Rect.MakeXYWH(590, 516, 740, 98), paint('#CDEBFA'))
        dip = math.sin(clamp((t - .3) / 1.0) * math.pi / 2)
        yy = lerp(170, 520, e_io(dip)); 
        for i in range(9):
            puffball(c, 830 + (i % 5) * 62 + (30 if i > 4 else 0), yy - (50 if i > 4 else 0) + 6 * math.sin(t * 6 + i), 36, PUFFC[i % 6], clamp((t - 1) / .5) * .7)
        c.drawArc(skia.Rect.MakeXYWH(770, yy - 110, 380, 220), 0, 180, False, st('#5B6670', 12)); c.drawLine(1150, yy, 1420, yy - 210, st('#5B6670', 16))
        c.save(); c.clipRect(skia.Rect.MakeXYWH(560, 566, 800, 400)); c.drawRRect(RR(560, 560, 800, 330, 40), grad(560, 0, 1360, 0, '#AEB9C3', '#707C87')); c.restore()
        text(c, 'LIQUID NITROGEN', 960, 760, font('anton', 84), INK, 'c')
        smoke(c, 960, 540, t, 20, 680, 330, 80, a=110); fog(c, 960, 600, 620, t, 20, 90, 120)
    elif mode == 'cough':
        x, y = 960, 440; sh = math.sin(t * 34) * 7 * (1 if (t % 1.0) < .5 else 0)
        kid(c, x + sh, y, 1.55, 'sick', '#FF7A3D', 'a', '#5A3A22', 'boy', t, arm=(20, 90), blue=.25)
        for i in range(3):
            ph = (t * 1.6 + i / 3) % 1; f = font('marker', 70 + 30 * ph); text(c, 'cough!', x + 250 + 190 * ph + i * 20, y - 60 - 160 * ph + 80 * i, f, WHITE, 'c', a=255 * (1 - ph))
        # lungs
        L = pop(t, .2, .4); br = 1 - .16 * abs(math.sin(t * 5)); c.save(); c.translate(440, 640); c.scale(L * br, L * br)
        for s_ in (-1, 1):
            c.save(); c.scale(s_, 1); q = P(); q.moveTo(24, -120); q.cubicTo(120, -140, 170, 40, 150, 130); q.cubicTo(110, 150, 40, 120, 26, 80); q.close(); c.drawPath(q, paint('#F07A8A')); c.drawPath(q, st('#B8323F', 8)); c.drawLine(8, -150, 60, -40, st('#C9D8F0', 12)); c.restore()
        c.drawLine(0, -220, 0, -140, st('#C9D8F0', 26)); c.restore()
    elif mode == 'ambulance':
        lin_bg(c, '#141C34', '#2B3656'); c.drawRect(skia.Rect.MakeXYWH(0, 800, W, 280), paint('#23262E'))
        for i in range(8): c.drawRect(skia.Rect.MakeXYWH((i * 300 - t * 900) % 2400 - 240, 930, 150, 14), paint(YEL))
        for i in range(12): 
            hx = (i * 210 - t * 260) % 2520 - 260; hh = 160 + 180 * rnd(i); c.drawRect(skia.Rect.MakeXYWH(hx, 800 - hh, 180, hh), paint('#1A2036'))
            for w_ in range(6): c.drawRect(skia.Rect.MakeXYWH(hx + 24 + (w_ % 3) * 50, 800 - hh + 26 + (w_ // 3) * 60, 26, 34), paint('#F6D97A', 150 if rnd(i * 7 + w_) > .4 else 30))
        ambulance(c, lerp(500, 1120, e_out(t / max(d, .1))), 760, 1.35, t)
    extras(c, t, d, p, X)

def toon_mouth(c, t, d, p, X):
    """open mouth close-up (like the reference): cold thing sticks & burns"""
    toonbg(c, p.get('bg', 'maroon')); k = pop(t, 0, .35); cx, cy = p.get('xy', (W / 2, 520))
    c.save(); c.translate(cx, cy); c.scale(k * 1.05, k * 1.05)
    c.drawOval(skia.Rect.MakeXYWH(-500, -320, 1000, 660), paint('#E0456A')); c.drawOval(skia.Rect.MakeXYWH(-440, -262, 880, 540), paint('#3A0812'))
    c.save(); q = P(); q.addOval(skia.Rect.MakeXYWH(-440, -262, 880, 540)); c.clipPath(q, True)
    c.drawOval(skia.Rect.MakeXYWH(-330, -20, 660, 420), paint('#F27C93')); c.drawOval(skia.Rect.MakeXYWH(-300, 6, 600, 380), paint('#F58FA3')); c.drawLine(0, 40, 0, 300, st('#DB6480', 7))
    for i in range(9): c.drawRRect(RR(-338 + i * 76, -292, 70, 104 - 6 * abs(i - 4), 16), paint(WHITE)); 
    hit = words_at(X, p.get('hit_at'), .6); g = clamp((t - hit) / .8)
    ix = 60; iy = lerp(-420, 96, e_out(prog(t, .15, .45)))
    kind = p.get('kind', 'puff')
    if g > 0:
        c.drawCircle(ix, 100, 150 * g, paint('#BFE9FF' if kind != 'burn' else '#7A1020', 190, blur=14)); c.drawCircle(ix, 100, 92 * g, paint('#4A0A14', 220 * g))
        for i in range(11): a = i * .571; c.drawLine(ix + 80 * g * math.cos(a), 100 + 80 * g * math.sin(a), ix + (120 + 60 * rnd(i)) * g * math.cos(a), 100 + (120 + 60 * rnd(i)) * g * math.sin(a), st('#E8F8FF', 6))
    if kind == 'dryice': dryice(c, ix, iy, .55, t, .8)
    elif kind == 'ice': icecube(c, ix, iy, .6, t)
    else: puffball(c, ix, iy, 62, '#FFC72C', .5)
    c.restore(); smoke(c, ix, 60, t, 14, 160, 330, 56, a=140); c.restore(); extras(c, t, d, p, X)

def stomach_path(s=1.0, bulge=0.0):
    p = P(); b = bulge
    p.moveTo(-70, -250); p.lineTo(-10, -250); p.cubicTo(-10, -170, 10, -140 - 30 * b, 60 + 30 * b, -150 - 50 * b); p.cubicTo(210 + 130 * b, -190 - 70 * b, 290 + 150 * b, -40, 230 + 130 * b, 90 + 60 * b)
    p.cubicTo(170 + 90 * b, 230 + 110 * b, -20, 250 + 120 * b, -130 - 60 * b, 170 + 60 * b); p.cubicTo(-190 - 30 * b, 130, -240, 160, -240, 220); p.lineTo(-300, 220); p.cubicTo(-300, 100, -220, 60 - 20 * b, -140 - 40 * b, 70); p.cubicTo(-70 - 40 * b, 60, -60 - 50 * b, 0, -70 - 60 * b, -90 - 20 * b); p.cubicTo(-74 - 20 * b, -150, -70, -200, -70, -250); p.close(); return p
def toon_stomach(c, t, d, p, X):
    """liquid drops in, gas expands, hole"""
    toonbg(c, p.get('bg', 'maroon')); cx, cy = p.get('xy', (W / 2, 540)); mode = p.get('mode', 'expand'); k = pop(t, 0, .35)
    g_at = words_at(X, p.get('g_at'), .7); h_at = words_at(X, p.get('h_at'), 99); r_at = words_at(X, p.get('r_at'), 99)
    b = e_out(prog(t, g_at, max(.8, min(2.2, h_at - g_at if h_at < 90 else d - g_at)))) if mode == 'expand' else p.get('b0', .6)
    popd = t > h_at
    if popd: b = lerp(1.0, .35, e_out(prog(t, h_at, .5)))
    shk = math.sin(t * 60) * 7 * b * (0 if popd else 1)
    alpha = 1 - e_out(prog(t, r_at, .5))
    c.save(); c.translate(cx + shk, cy); c.scale(k * 1.35, k * 1.35)
    if alpha > 0:
        c.save(); c.translate(0, -300 * (1 - alpha)); c.saveLayer(None, skia.Paint(Alphaf=alpha))
        sp = stomach_path(1, b); c.drawPath(sp, grad(-250, 0, 330, 0, '#D94F63', '#F28A93')); c.save(); c.clipPath(sp, True)
        if t < g_at + .4: c.drawOval(skia.Rect.MakeXYWH(-110, 130, 300, 100), paint('#CDEBFA'))
        for i in range(int(46 * clamp(b * 1.2))):
            a = rnd(i) * 6.28; r = 230 * math.sqrt(rnd(i, 2)) * (.6 + .6 * b); c.drawCircle(60 + r * math.cos(a) + 14 * math.sin(t * 6 + i), 20 + r * .8 * math.sin(a) + 14 * math.cos(t * 5 + i), 14 + 22 * rnd(i, 3), paint('#E9F7FF', 130))
        c.restore(); c.drawPath(sp, st('#8E1F33', 12)); 
        for i in range(4): c.drawArc(skia.Rect.MakeXYWH(120 + i * 22, -110 + i * 26, 90, 150), -60, 100, False, paint('#FFC3C9', 120, 'stroke', 8))
        if popd:
            hk = e_back(prog(t, h_at, .25)); c.save(); c.translate(205, 60); c.scale(hk, hk); c.drawPath(star_path(0, 0, 92, 50, 9, 10), paint('#5A0A16')); c.drawPath(star_path(0, 0, 66, 34, 9, 10), paint('#120205')); c.restore()
        c.restore(); c.restore()
        if popd: smoke(c, 230, 40, (t - h_at) + 4, 18, 60, 260, 60, a=170, dx=330, speed=.8)
        if t < g_at + .5 and mode == 'expand':
            yy = lerp(-420, 120, e_in(prog(t, .1, max(.35, g_at - .1)))); q = P(); q.moveTo(-40, yy - 46); q.cubicTo(-6, yy, -14, yy + 28, -40, yy + 28); q.cubicTo(-68, yy + 28, -74, yy, -40, yy - 46); c.drawPath(q, paint('#CDEBFA'))
    if alpha < 1:
        q = skia.Paint(AntiAlias=True, Color=C('#FFB9C2', int(200 * (1 - alpha)))); q.setStyle(skia.Paint.kStroke_Style); q.setStrokeWidth(8); q.setPathEffect(skia.DashPathEffect.Make([26, 18], t * 20)); c.drawPath(stomach_path(1, 0), q)
    c.restore(); extras(c, t, d, p, X)

def toon_expand(c, t, d, p, X):
    """one spoonful -> 700x balloon of gas"""
    toonbg(c, p.get('bg', 'cream')); g = words_at(X, p.get('g_at'), .9); k = pop(t, .05, .35)
    c.save(); c.translate(430, 700); c.scale(k, k); c.drawOval(skia.Rect.MakeXYWH(-110, -46, 220, 92), paint('#AEB9C3')); c.drawOval(skia.Rect.MakeXYWH(-88, -34, 176, 60), paint('#7CCBF5')); c.drawRRect(RR(-370, -14, 280, 28, 14), paint('#AEB9C3')); c.restore()
    smoke(c, 430, 660, t, 10, 120, 240, 36, col='#8FC7E8', a=120)
    pill(c, p.get('l1', '1 SPOONFUL OF LIQUID'), 400, 850, 36, '#3B72B8', WHITE, sc=pop(t, .2))
    arrow(c, 600, 640, 860, 560, e_out(prog(t, g - .25, .3)), RED, sw=14, curve=-.2, head=46)
    if t > g:
        e = e_out(prog(t, g, 1.0)); r = lerp(20, 330, e) * (1 + .012 * math.sin(t * 7))
        c.drawCircle(1330, 500, r, rgrad(1250, 380, r * 1.5, '#E3F5FF', '#6FBCE8')); c.drawCircle(1330, 500, r, st('#3B8CC0', 8)); c.drawCircle(1330 - r * .4, 500 - r * .4, r * .16, paint(WHITE, 170))
        f = font('anton', 200 * max(.2, e)); text_mid(c, f'{int(round(lerp(1, p.get("n", 700), e))):,}' + p.get('suf', '×'), 1330, 480, f, '#0F3C5C', 'c'); text_mid(c, p.get('l3', 'BIGGER'), 1330, 640, font('anton', 76 * max(.2, e)), RED, 'c')
        pill(c, p.get('l2', 'NITROGEN GAS'), 1330, 930, 40, INK, WHITE, sc=pop(t, g + .4))
    extras(c, t, d, p, X)

def toon_thermo(c, t, d, p, X):
    toonbg(c, p.get('bg', 'ice')); n0, n1 = p.get('fr', 70), p.get('to', -320); a = words_at(X, p.get('at'), .2); e = e_io(prog(t, a, p.get('dur', 1.2))); v = lerp(n0, n1, e); lo, hi = p.get('rng', (-340, 120))
    x = 520; y0, y1 = 170, 800; c.drawRRect(RR(x - 52, y0 - 40, 104, y1 - y0 + 120, 52), paint('#F4FCFF')); c.drawCircle(x, y1 + 90, 100, paint('#F4FCFF')); yy = lerp(y1, y0, (v - lo) / (hi - lo)); col = '#2F8CFF' if v < 32 else RED
    c.drawRRect(RR(x - 26, yy, 52, y1 + 60 - yy, 26), paint(col)); c.drawCircle(x, y1 + 90, 74, paint(col))
    for i in range(10): q = y0 + i * (y1 - y0) / 9; c.drawLine(x + 60, q, x + (110 if i % 3 == 0 else 88), q, st('#BFE0F0', 6))
    f = font('anton', 300); sh = math.sin(t * 50) * 4 * (e > .02 and e < .98); text(c, f'{int(round(v))}' + p.get('unit', '°F'), 1250 + sh, 600, f, WHITE, 'c', shadow=(0, 12, 22, 170))
    if p.get('sub'): text(c, p['sub'], 1250, 740, font('anton', 100), '#7CD0FF', 'c', a=255 * e_out(prog(t, words_at(X, p.get('sub_at'), a + 1), .3)))
    for i in range(24):  # snow
        ph = (t * .25 + rnd(i)) % 1; c.drawCircle(W * rnd(i, 2), H * ph, 4 + 5 * rnd(i, 3), paint(WHITE, 120 * e))
    extras(c, t, d, p, X)

def toon_mixer(c, t, d, p, X):
    """pour cream + nitrogen, cloud, ice cream"""
    toonbg(c, p.get('bg', 'ice')); n = words_at(X, p.get('n_at'), .8); cl = words_at(X, p.get('c_at'), 1.6); f_ = words_at(X, p.get('f_at'), 99)
    c.drawRect(skia.Rect.MakeXYWH(0, 860, W, 220), paint('#123247')); done = t > f_
    c.drawRRect(RR(1010, 330, 180, 540, 30), paint('#D9443A')); c.drawRRect(RR(640, 250, 560, 170, 70), paint('#E5524A')); c.drawRRect(RR(620, 830, 600, 50, 20), paint('#B8322A')); c.drawCircle(1120, 334, 26, paint('#F4F4F0'))
    if not done:
        c.save(); c.translate(790, 420); c.drawRect(skia.Rect.MakeXYWH(-12, 0, 24, 90), paint('#AEB9C3')); w = 70 * math.cos(t * 16); c.drawOval(skia.Rect.MakeXYWH(-abs(w), 80, 2 * abs(w) + 2, 190), st('#DDE3E8', 9)); c.restore()
    b = P(); b.moveTo(590, 560); b.lineTo(990, 560); b.cubicTo(980, 760, 900, 830, 790, 830); b.cubicTo(680, 830, 600, 760, 590, 560); b.close()
    if done:
        kk = e_back(prog(t, f_, .35)); 
        for i, (dx, dy, r, col) in enumerate([(-100, 0, 90, '#FFF3D2'), (100, 0, 90, '#FF9DBB'), (0, -80, 96, '#A97048')]): c.drawCircle(790 + dx, 540 + dy, r * kk, paint(col)); c.drawCircle(760 + dx, 506 + dy, 18 * kk, paint(WHITE, 130))
    c.drawPath(b, grad(590, 0, 990, 0, '#DDE3E8', '#8E9AA5')); c.drawPath(b, st('#F4FCFF', 6))
    if not done:
        if t < n + 1.2: # cream pour
            kk = clamp((t - .1) / .3); c.save(); c.translate(520, 330); c.rotate(40 * kk); c.drawRRect(RR(-70, -90, 140, 200, 20), paint(WHITE)); c.drawRect(skia.Rect.MakeXYWH(-70, -20, 140, 60), paint('#F26D9A')); text(c, 'CREAM', 0, 26, font('anton', 40), WHITE, 'c'); c.restore()
            if kk >= 1: c.drawLine(600, 380, 690, 570, st('#FFF8E8', 24))
        if t > n:
            kk = e_out(prog(t, n, .3)); c.save(); c.translate(lerp(400, 640, kk) - 220, 560); ln2_tank(c, 0, 0, .8, t); c.restore(); c.drawLine(440, 420, 660, 560, st('#CDEBFA', 18))
    if t > cl - .1 and not done: smoke(c, 790, 560, t - cl + 3, 26, 420, 420, 120, a=190, speed=.4); fog(c, 790, 850, 900, t, 26, 120, 170)
    elif not done: smoke(c, 790, 560, t, 10, 300, 240, 50, a=100)
    else: fog(c, 790, 850, 700, t, 14, 80, 110)
    extras(c, t, d, p, X)

def drip(c, t):
    c.drawLine(0, -330, 0, -260, st('#9AA3AB', 10)); c.drawRRect(RR(-110, -260, 220, 300, 40), paint('#E9F6FB')); c.save(); c.clipRRect(RR(-110, -260, 220, 300, 40), True); c.drawRect(skia.Rect.MakeXYWH(-110, -190 + 40 * min(t, 3) / 3, 220, 300), paint('#BFE6F5')); c.restore(); c.drawRRect(RR(-110, -260, 220, 300, 40), st('#FFFFFF', 7))
    c.drawRRect(RR(-92, -150, 184, 90, 10), paint(WHITE)); text(c, 'GLUCOSE', 0, -88, font('anton', 48), '#2F8A3E', 'c'); c.drawRRect(RR(-22, 40, 44, 80, 14), paint('#D6ECF5')); ph = (t * 1.6) % 1; c.drawCircle(0, 56 + 50 * ph, 7, paint('#5AB4DC')); q = P(); q.moveTo(0, 120); q.cubicTo(0, 230, 90, 210, 90, 300); c.drawPath(q, st('#BFE6F5', 9))
def epi(c):
    c.save(); c.rotate(-35); c.drawRRect(RR(-190, -44, 300, 88, 40), paint('#FFC72C')); c.drawRRect(RR(-190, -44, 70, 88, 34), paint('#3B72B8')); c.drawRRect(RR(104, -34, 60, 68, 16), paint('#E5322B')); c.drawLine(164, 0, 236, 0, st('#C9CED3', 7)); c.drawRRect(RR(-100, -26, 180, 52, 8), paint(WHITE)); text(c, 'EPINEPHRINE', -10, 12, font('anton', 32), INK, 'c'); c.restore()
def target(c, t):
    for i, col in enumerate([RED, WHITE, RED, WHITE, RED]): c.drawCircle(0, 0, 220 - i * 42, paint(col))
    c.save(); c.scale(.42, .42); egg(c); c.restore()
def pineapple(c):
    for i in range(7): a = math.radians(-150 + i * 20); c.save(); c.translate(0, -110); c.rotate(-60 + i * 20); c.drawPath(poly([(-22, 0), (22, 0), (0, -150 + 8 * abs(i - 3))]), paint(['#2F8A3E', '#3FA551'][i % 2])); c.restore()
    r = skia.Rect.MakeXYWH(-110, -120, 220, 300); c.drawOval(r, paint('#F2A72B')); q = P(); q.addOval(r); c.save(); c.clipPath(q, True)
    for i in range(-8, 9): c.drawLine(i * 40 - 160, -130, i * 40 + 160, 190, st('#C97A14', 6)); c.drawLine(i * 40 + 160, -130, i * 40 - 160, 190, st('#C97A14', 6))
    c.restore()
def bolt(c, t):
    k = 1 if (t * 5) % 1 > .25 else .75; c.save(); c.scale(k, k); q = poly([(30, -200), (-90, 30), (-6, 30), (-40, 200), (100, -50), (10, -50)]); c.drawPath(q, paint(YEL)); c.drawPath(q, st('#C98A00', 8)); c.restore()
def toon_finger(c, t, d, p, X):
    """finger touches a super-cold puff, frost creeps up"""
    toonbg(c, p.get('bg', 'ice')); h = words_at(X, p.get('hit_at'), .5); x = lerp(-500, 0, e_out(prog(t, 0, max(.25, h)))); g = e_out(prog(t, h, 1.0))
    puffball(c, 1190, 560, 130, '#FFC72C', .6); smoke(c, 1190, 470, t, 12, 200, 300, 56, a=130); c.save(); c.translate(x + (math.sin(t * 60) * 5 * (0 < t - h < .5)), 0)
    c.drawRRect(RR(-300, 420, 760, 400, 120), paint('#E2A880')); c.drawRRect(RR(-300, 400, 740, 390, 120), paint('#F3C9A2')); fg = RR(300, 480, 770, 150, 75); c.drawRRect(fg, paint('#F3C9A2'))
    for i in range(3): c.drawRRect(RR(330, 610 + i * 70, 190 - i * 20, 80, 40), paint(['#E9B68A', '#E2A880', '#DB9F76'][i]))
    c.save(); c.clipRRect(fg, True); c.drawRect(skia.Rect.MakeXYWH(1070 - 520 * g, 470, 540, 170), grad(1070 - 520 * g, 0, 1070, 0, '#F3C9A2', '#9CCBEE')); c.restore(); c.drawRRect(RR(985, 505, 74, 62, 26), paint('#FBE3D2' if g < .5 else '#D6ECFA')); c.restore()
    for i in range(int(16 * g)):
        fx, fy = 1040 - 460 * g * rnd(i), 490 + 130 * rnd(i, 2)
        for k in range(3): a = k * math.pi / 3 + i; r = 14 + 12 * rnd(i, 4); c.drawLine(fx - r * math.cos(a), fy - r * math.sin(a), fx + r * math.cos(a), fy + r * math.sin(a), st(WHITE, 4))
    extras(c, t, d, p, X)
def toon_beach(c, t, d, p, X):
    lin_bg(c, '#6CC8F2', '#D9F3FB'); c.save(); c.translate(1560, 210); c.scale(.9, .9); sunny(c, t); c.restore(); c.drawRect(skia.Rect.MakeXYWH(0, 560, W, 180), paint('#2C9CC9'))
    for i in range(14): c.drawLine(i * 150 + 40 * math.sin(t + i), 600 + (i % 3) * 44, i * 150 + 80 + 40 * math.sin(t + i), 600 + (i % 3) * 44, paint(WHITE, 130, 'stroke', 6))
    c.drawRect(skia.Rect.MakeXYWH(0, 730, W, 350), paint('#F3DDA4'))
    for px, s_ in ((230, 1.0), (1720, .85)):
        c.save(); c.translate(px, 800); c.scale(s_, s_); q = P(); q.moveTo(-22, 0); q.quadTo(20, -260, 70, -470); q.lineTo(100, -466); q.quadTo(60, -240, 26, 0); q.close(); c.drawPath(q, paint('#9A6A3A'))
        for k in range(7): c.save(); c.translate(84, -470); c.rotate(-190 + k * 34 + 3 * math.sin(t * 1.6 + k)); q = P(); q.moveTo(0, 0); q.quadTo(120, -70, 240, 30); q.quadTo(110, 0, 0, 0); c.drawPath(q, paint(['#2F8A3E', '#3FA551'][k % 2])); c.restore()
        c.restore()
    k = pop(t, 0); c.save(); c.translate(p.get('x', 900), 860); c.scale(k, k); c.drawRect(skia.Rect.MakeXYWH(-330, -380, 660, 380), paint('#FFF6E6')); c.drawRect(skia.Rect.MakeXYWH(-280, -240, 380, 150), paint('#4B5A66')); c.drawRect(skia.Rect.MakeXYWH(-300, -94, 420, 24), paint('#D9A05A')); c.drawRect(skia.Rect.MakeXYWH(160, -240, 120, 240), paint('#4FB0C9'))
    for i in range(10): c.drawPath(poly([(-350 + i * 70, -400), (-280 + i * 70, -400), (-286 + i * 70, -300), (-344 + i * 70, -300)]), paint(['#FF8FB1', WHITE][i % 2]))
    c.drawRRect(RR(-240, -500, 480, 100, 16), paint('#E5322B')); text(c, 'ICE CREAM', 0, -422, font('anton', 76), WHITE, 'c'); vendor(c, -90, -200, .5, t, stache=False, cap=None, apron=None, shirt='#FF8FB1') if False else None; cone(c, 330, -470, .7, t); c.restore()
    for i in range(p.get('nk', 2)): kid(c, 1330 + i * 170, 660, .72 * pop(t, .2 + .15 * i), p.get('mood', 'happy'), ['#C8332B', '#4FA66A'][i], ['a', 'c'][i], ['#7A4B2A', '#1A1210'][i], ['girl', 'boy'][i], t + i)
    if p.get('germs'):
        for i in range(9): germ(c, 640 + 80 * i, 420 + 60 * math.sin(i * 2 + t * 2), 30 * pop(t, words_at(X, p.get('germ_at'), .6) + i * .05), t, i)
    extras(c, t, d, p, X)
def toon_bed(c, t, d, p, X):
    radial_bg(c, '#4A4030', '#14100A'); c.drawRect(skia.Rect.MakeXYWH(0, 800, W, 280), paint('#3A2E20')); c.drawRect(skia.Rect.MakeXYWH(840, 130, 220, 220), paint('#22304A')); c.drawRect(skia.Rect.MakeXYWH(840, 130, 220, 220), st('#6A4B30', 16)); c.drawLine(950, 130, 950, 350, st('#6A4B30', 10))
    c.drawRect(skia.Rect.MakeXYWH(160, 500, 26, 380), paint('#6A4B30')); c.drawRect(skia.Rect.MakeXYWH(930, 600, 26, 280), paint('#6A4B30')); c.drawRRect(RR(170, 690, 780, 110, 20), paint('#D8CDB4')); c.drawRRect(RR(200, 620, 190, 90, 36), paint('#EFE8D6')); c.save(); c.translate(330, 640); c.rotate(-80); kid(c, 0, 0, .8, 'sleep', skin='d', hair='#2A1A12', style='man', t=t, body=False); c.restore(); c.drawRRect(RR(400, 640 + 5 * math.sin(t * 2), 540, 130, 50), paint('#7A5A48'))
    for i in range(3): ph = (t * .5 + i / 3) % 1; text(c, 'Z', 420 + 90 * ph, 560 - 170 * ph, font('anton', 40 + 50 * ph), WHITE, 'c', a=220 * math.sin(ph * math.pi))
    for i, (fn, x) in enumerate(((milk, 1160), (sugarbag, 1400), (egg, 1620))): kk = pop(t, .15 + .15 * i); c.save(); c.translate(x, 730); c.scale(.85 * kk, .85 * kk); fn(c); c.restore()
    for i in range(5): a = t * 3 + i * 1.9; fx, fy = 1390 + 330 * math.cos(a * .7 + i), 520 + 90 * math.sin(a * 1.3); c.drawCircle(fx, fy, 9, paint('#111')); c.drawOval(skia.Rect.MakeXYWH(fx - 16, fy - 14, 14, 10), paint(WHITE, 150)); c.drawOval(skia.Rect.MakeXYWH(fx + 2, fy - 14, 14, 10), paint(WHITE, 150))
    extras(c, t, d, p, X)

def toon_dance(c, t, d, p, X):
    """row of kids dancing, optionally holding cones"""
    toonbg(c, p.get('bg', 'purple')); n = p.get('n', 4); cones = p.get('cones', False)
    for i in range(n):
        x = W / 2 + (i - (n - 1) / 2) * 390; b = abs(math.sin(t * 6 + i * .8)); c.save(); c.translate(x, 860); c.rotate(math.sin(t * 6 + i * .8) * (5 if cones else 11)); k = pop(t, i * .07); c.scale(k, k)
        kid(c, 0, -400 - 40 * b, 1.05, 'happy', ['#3B9CE0', '#FFC72C', '#E5322B', '#4FA66A'][i % 4], ['a', 'b', 'd', 'c'][i % 4], ['#5A3A22', '#1A1210', '#7A4B2A', '#1A1210'][i % 4], ['boy', 'girl'][i % 2], t + i, arm=(120, 60) if cones else (130, 10))
        if cones: cone(c, 130, -390 - 40 * b, .5, t)
        c.restore()
        if not cones: mnote(c, x + 150, 240 - 60 * ((t * .8 + i * .3) % 1), YEL, 255 * math.sin(math.pi * ((t * .8 + i * .3) % 1)))
    extras(c, t, d, p, X)

# ---- slushies
def slush_machine(c, x, y, s, t, cols=('#2FA8FF', '#FF3B5C')):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRRect(RR(-330, 120, 660, 240, 26), paint('#3A4048')); c.drawRRect(RR(-300, 150, 600, 90, 14), paint('#23272D')); text(c, 'SLUSH', 0, 226, font('anton', 76), YEL, 'c')
    for i, col in enumerate(cols):
        cx = -165 + i * 330; r = RR(cx - 145, -260, 290, 380, 50); c.save(); c.clipRRect(r, True); c.drawRect(skia.Rect.MakeXYWH(cx - 150, -190, 300, 330), paint(col))
        for k in range(26): 
            ph = (t * .5 + rnd(k + i * 40)) % 1; an = ph * 6.283; c.drawCircle(cx + math.cos(an) * 120 * rnd(k, 2), -30 + math.sin(an) * 130 * rnd(k, 3), 6 + 10 * rnd(k, 5), paint(WHITE, 80))
        for k in range(3): 
            off = ((t * .8 + k / 3) % 1); xx = cx - 150 + 300 * off; q = P(); q.moveTo(xx - 40, -190); q.cubicTo(xx + 60, -80, xx - 60, 20, xx + 40, 130); c.drawPath(q, paint(WHITE, 90, 'stroke', 22))
        c.restore(); c.drawRRect(r, st('#EAF6FF', 9)); c.drawRRect(RR(cx - 120, -300, 240, 46, 14), paint('#3A4048')); c.drawLine(cx - 110, -210, cx - 110, 40, paint(WHITE, 120, 'stroke', 12))
        c.drawRRect(RR(cx - 24, 110, 48, 60, 10), paint('#AEB9C3')); c.drawRRect(RR(cx - 10, 166, 20, 40, 6), paint(RED))
    c.restore()
def toon_slush(c, t, d, p, X):
    mode = p.get('mode', 'machine'); toonbg(c, p.get('bg', 'blue' if mode == 'machine' else 'cream'))
    if mode == 'machine':
        k = pop(t, 0, .35); x = p.get('x', W / 2); slush_machine(c, x, 520, 1.25 * k, t)
        if p.get('kid'): kid(c, 1560, 600, 1.0 * pop(t, .2), 'happy', '#FFC72C', 'a', '#7A4B2A', 'girl', t, arm=(-10, 160) if False else None); slush_cup(c, 1390, 770, .5 * pop(t, .35), t)
    elif mode == 'swap':
        a = words_at(X, p.get('a_at'), .2); x_ = words_at(X, p.get('x_at'), 1.0); g = words_at(X, p.get('g_at'), 1.8); slush_cup(c, W / 2, 560, 1.35 * pop(t, 0), t)
        for fn, x, at, lab in ((sugarbag, 360, a, 'SUGAR'), (lambda q: jug(q, 'GLYCEROL', '#C9E76B'), 1560, g, 'GLYCEROL')):
            k = pop(t, at, .35)
            if k > 0: c.save(); c.translate(x, 540 + 6 * math.sin(t * 2 + x)); c.scale(1.3 * k, 1.3 * k); fn(c); c.restore(); arrow(c, x + (170 if x < 900 else -170), 600, W / 2 + (-170 if x < 900 else 170), 600, e_out(prog(t, at + .2, .3)), RED if x > 900 else '#3B72B8', sw=12, curve=-.2 if x < 900 else .2)
        if t > x_: draw_x(c, 360, 540, 170, t, x_)
    elif mode == 'freeze':
        z = words_at(X, p.get('z_at'), 1.4)
        slush_cup(c, 560, 560, 1.2 * pop(t, 0), t); pill(c, 'WITH SUGAR: SLUSHY', 560, 900, 38, GREEN, WHITE, sc=pop(t, .4))
        k = pop(t, z - .4)
        if k > 0: c.save(); c.translate(1360, 560); c.scale(1.2 * k, 1.2 * k); icecube(c, 0, 10, 1.5, t); c.restore(); pill(c, 'WITHOUT: SOLID ICE', 1360, 900, 38, RED, WHITE, sc=pop(t, z))
    extras(c, t, d, p, X)

def toon_kid(c, t, d, p, X):
    """generic kid beat: starts mood m0, switches to m1 at word (faint tilts over)"""
    toonbg(c, p.get('bg', 'maroon')); a = words_at(X, p.get('at'), d * .5); on = t > a; m = p.get('m1', 'faint') if on else p.get('m0', 'happy'); k = pop(t, 0, .35); x, y = p.get('xy', (W / 2, 420)); s = p.get('s', 1.45)
    rot = 0
    if on and p.get('m1', 'faint') == 'faint': rot = lerp(0, p.get('fall', 78), e_out(prog(t, a, .45)))
    fl = y + 380 * s; ff = rot / 80; c.save(); c.translate(x - 210 * s * ff, fl - 100 * s * ff); c.rotate(rot); kid(c, 0, -380 * s, s * k, m, p.get('shirt', '#FFC72C'), p.get('skin', 'a'), p.get('hair', '#7A4B2A'), p.get('style', 'boy'), t, arm=(118, 90) if p.get('hold') and not on else None, blue=p.get('blue', 0) * on)
    if p.get('hold') == 'slush' and not on: slush_cup(c, 118 * s + 20, -380 * s + 60 * s, .5 * s, t)
    if p.get('hold') == 'tray' and not on:
        hx, hy = 118 * s + 60, -380 * s + 60 * s; c.drawOval(skia.Rect.MakeXYWH(hx - 130, hy - 24, 260, 48), paint('#C9CED3')); [dryice(c, hx + d_, hy - 34, .24, t, .5) for d_ in (-50, 50)]
    if p.get('hold') == 'ice' and not on: dryice(c, 118 * s + 10, -380 * s + 70 * s, .4 * s, t, .8)
    if p.get('hold') == 'dragon' and not on: dragon_cup(c, 118 * s + 30, -380 * s + 60 * s, .42 * s, t)
    if p.get('hold') == 'cone' and not on: cone(c, 118 * s + 20, -380 * s + 50 * s, .42 * s, t)
    c.restore()
    if on and p.get('m1') == 'faint':
        for i in range(4): an = t * 3 + i * 1.57; c.drawPath(star_path(x + 170 * s + 110 * math.cos(an), fl - 300 * s + 34 * math.sin(an), 26, 12), paint(YEL))
    extras(c, t, d, p, X)

def toon_crash(c, t, d, p, X):
    """blood sugar line crashing"""
    radial_bg(c, '#3A0B14', '#0E0306'); x0, x1, y0, y1 = 260, 1660, 240, 880
    for i in range(6): y = lerp(y0, y1, i / 5); c.drawLine(x0, y, x1, y, paint('#FFFFFF', 26, 'stroke', 2))
    pe = paint(YEL, 200, 'stroke', 5); pe.setPathEffect(skia.DashPathEffect.Make([20, 14], 0)); yl = lerp(y1, y0, .42); c.drawLine(x0, yl, x1, yl, pe); text(c, 'DANGER LINE', x0 + 10, yl + 52, font('anton', 42), YEL, 'l')
    a = words_at(X, p.get('at'), .8); k = clamp((t / max(d * .8, .5))); path = P(); n = 160; m = max(2, int(n * k)); ka = clamp(a / max(d * .8, .5))
    for i in range(m):
        u = i / n; v = .74 + .03 * math.sin(u * 30)
        if u > ka * .9: v = lerp(v, .1, e_io((u - ka * .9) / .32))
        x, y = lerp(x0, x1, u), lerp(y1, y0, v); path.moveTo(x, y) if i == 0 else path.lineTo(x, y)
    col = GREEN if y < yl else RED; c.drawPath(path, paint(col, 90, 'stroke', 26, blur=12)); c.drawPath(path, paint(col, 255, 'stroke', 10)); c.drawCircle(x, y, 17, paint(WHITE)); text(c, p.get('lab', 'BLOOD SUGAR'), x0, y0 - 50, font('anton', 76), WHITE, 'l'); extras(c, t, d, p, X)

def toon_count(c, t, d, p, X):
    """n icons, m highlighted"""
    toonbg(c, p.get('bg', 'dark')); n, m = p['n'], p.get('m', p['n']); cols = p.get('cols', min(n, 9)); rows = math.ceil(n / cols); a0 = words_at(X, p.get('n_at'), .05); a1 = words_at(X, p.get('m_at'), d * .45); kind = p.get('kind', 'kid')
    gx = min(1560 / cols, 230); gy = p.get('gy', min(620 / rows, 250)); s = min(gx, gy * .8) / 230; y0 = p.get('y0', 520 - (rows - 1) * gy / 2)
    for i in range(n):
        r, q = divmod(i, cols); nc = cols if r < rows - 1 else n - cols * (rows - 1); x = W / 2 + (q - (nc - 1) / 2) * gx; y = y0 + r * gy; k = pop(t, a0 + i * min(.05, .8 / n), .25)
        if k <= 0: continue
        hit = i < m and t > a1 + i * min(.05, .7 / max(m, 1)); hk = e_out(prog(t, a1 + i * min(.05, .7 / max(m, 1)), .2))
        if kind == 'kid': kid(c, x, y, s * 1.15 * k, ('faint' if p.get('faint', True) else 'sick') if hit else 'happy', '#C8332B' if hit else ['#3B9CE0', '#FFC72C', '#7ED957', '#FF9A3D'][i % 4], ['a', 'b', 'd', 'c'][i % 4], ['#5A3A22', '#1A1210', '#7A4B2A'][i % 3], ['boy', 'girl'][i % 2], t + i, body=False)
        elif kind == 'person':
            col = RED if hit else '#6A6F78'; c.save(); c.translate(x, y); c.scale(s * k * 1.2, s * k * 1.2); c.drawCircle(0, -46, 34, paint(col)); b = P(); b.addArc(skia.Rect.MakeXYWH(-62, -4, 124, 150), 180, 180); b.close(); c.drawPath(b, paint(col)); c.restore()
        elif kind == 'tub':
            tub(c, x, y, s * 1.15 * k, ['#FFF3D2', '#A97048', '#FF9DBB', '#9BE0B0', '#C79BE8', '#FFD25A'][i % 6])
            if hit: draw_x(c, x, y, 62 * s, 10, 0); germ(c, x + 60 * s, y - 70 * s, 24 * s, t, i)
        elif kind == 'ice':
            c.save(); c.translate(x, y); c.scale(s * 1.0 * k, s * 1.0 * k); icecube(c, 0, 0, .8, t, col='#8CCB5E' if hit else '#A9E1FF'); c.restore()
            if hit and n <= 41: germ(c, x, y, 26 * s, t, i)
    ty = p.get('ty', 960)
    if p.get('big'): 
        kk = pop(t, a1, .3); c.save(); c.translate(W / 2, ty); c.scale(kk, kk) if kk > 0 else c.scale(0.001, .001); text(c, p['big'], 0, 0, font('anton', p.get('bsize', 110)), p.get('bcol', RED), 'c', stroke='#000', sw=9); c.restore()
    extras(c, t, d, p, X)

def toon_dryvs(c, t, d, p, X):
    toonbg(c, p.get('bg', 'night')); b = words_at(X, p.get('b_at'), 1.0)
    k = pop(t, 0, .35); c.save(); c.translate(540, 520); c.scale(1.6 * k, 1.6 * k); icecube(c, 0, 0, 1, t, melt=clamp((t - .3) / max(d, 1)) if p.get('melt', True) else 0); c.restore(); k = pop(t, b, .35)
    if k > 0: c.save(); c.translate(1380, 520); c.scale(1.6 * k, 1.6 * k); dryice(c, 0, 0, 1, t); c.restore()
    pill(c, p.get('la', 'NORMAL ICE'), 540, 840, 46, '#3B72B8', WHITE, sc=pop(t, .15)); pill(c, p.get('lb', 'DRY ICE'), 1380, 840, 46, RED, WHITE, sc=pop(t, b + .1))
    if p.get('same_at'): text_mid(c, '?', 960, 520, font('anton', 330), YEL, 'c', a=255 * clamp(prog(t, words_at(X, p['same_at'], 1.5), .2)))
    extras(c, t, d, p, X)

# ---- shaved ice
def toon_shave(c, t, d, p, X):
    toonbg(c, p.get('bg', 'teal')); s_at = words_at(X, p.get('s_at'), d * .5); blue = p.get('blue', False); k = pop(t, 0, .35)
    c.save(); c.translate(W / 2, 540); c.scale(k, k)
    c.drawRRect(RR(-330, 330, 660, 60, 18), paint('#3A4048')); c.drawRect(skia.Rect.MakeXYWH(-300, -400, 40, 740), paint('#5B6670')); c.drawRect(skia.Rect.MakeXYWH(260, -400, 40, 740), paint('#5B6670')); c.drawRRect(RR(-330, -430, 660, 60, 18), paint('#D9443A'))
    c.save(); c.translate(300, -400); a = t * 7; c.drawLine(0, 0, 90 * math.cos(a), 90 * math.sin(a), st('#D9443A', 18)); c.drawCircle(90 * math.cos(a), 90 * math.sin(a), 22, paint(YEL)); c.restore()
    j = math.sin(t * 22) * 9; hh = 210 - 20 * clamp(t / max(d, 1)); c.drawRect(skia.Rect.MakeXYWH(-14, -380, 28, 380 - hh - 60), paint('#AEB9C3')); c.drawRRect(RR(-180 + j, -70 - hh, 360, hh, 14), paint('#2F6BFF' if blue else '#BDE9FF', 235)); c.drawRRect(RR(-180 + j, -70 - hh, 360, hh, 14), st('#FFFFFF', 6)); c.drawLine(-140 + j, -40 - hh, -140 + j, -110, paint(WHITE, 190, 'stroke', 14))
    c.drawRect(skia.Rect.MakeXYWH(-280, -70, 560, 26), paint('#AEB9C3')); c.drawPath(poly([(-60, -44), (60, -44), (0, -14)]), paint('#E9EDF0'))
    for i in range(34): ph = (t * 1.8 + rnd(i)) % 1; c.drawCircle((rnd(i, 2) - .5) * 200 * (1 - .3 * ph), -30 + 150 * ph, 4 + 6 * rnd(i, 3), paint('#8FB4FF' if blue else WHITE, 230))
    snowcone(c, 0, 190, .56, t, syrup=e_out(prog(t, s_at, .7)), plain=t < s_at)
    c.restore()
    if t > s_at - .2 and not blue:
        for i, col in enumerate(['#FF3B5C', '#FFC72C', '#2FA8FF']):
            kk = pop(t, s_at - .2 + i * .12); c.save(); c.translate(1420 + i * 130, 640); c.scale(kk, kk); c.drawRRect(RR(-42, -90, 84, 220, 20), paint(col)); c.drawRRect(RR(-16, -150, 32, 66, 8), paint('#F4F4F0')); c.drawRRect(RR(-36, -10, 72, 60, 6), paint(WHITE, 220)); c.restore()
    extras(c, t, d, p, X)

def toon_germice(c, t, d, p, X):
    """germs asleep in an ice block; wake when it melts"""
    toonbg(c, p.get('bg', 'ice')); w_ = words_at(X, p.get('wake_at'), 99); m = e_out(prog(t, w_, .8)); k = pop(t, 0, .35)
    c.save(); c.translate(W / 2, 540); c.scale(2.7 * k, 2.7 * k); icecube(c, 0, 0, 1, t, melt=m * .8, col='#A9E1FF'); c.restore()
    for i in range(7):
        x, y = 760 + (i % 4) * 125, 480 + (i // 4) * 130; 
        if m > 0: x += (x - 940) * 1.1 * m; y += 60 * m - 90 * m * rnd(i)
        germ(c, x, y, 46, t if m > 0 else 0, i, ['#7ED957', '#B4E04C', '#59C9A5'][i % 3], sleep=m < .3)
        if m < .3 and i % 2 == 0:
            ph = (t * .6 + i * .3) % 1; text(c, 'z', x + 40 + 40 * ph, y - 40 - 90 * ph, font('anton', 54), WHITE, 'c', a=255 * math.sin(ph * math.pi))
    extras(c, t, d, p, X)

def toon_twoice(c, t, d, p, X):
    toonbg(c, 'cream'); b = words_at(X, p.get('b_at'), 1.0); k = pop(t, 0, .35)
    c.save(); c.translate(540, 520); c.scale(1.7 * k, 1.7 * k); icecube(c, 0, 0, 1, t); c.restore(); k = pop(t, b, .35)
    if k > 0: c.save(); c.translate(1380, 520); c.scale(1.7 * k, 1.7 * k); icecube(c, 0, 0, 1, t, col='#1F5BFF'); c.restore()
    draw_check(c, 540, 250, 70, t, .4); draw_x(c, 1380, 240, 66, t, b + .3); pill(c, 'CLEAR = EDIBLE', 540, 840, 46, GREEN, WHITE, sc=pop(t, .2)); pill(c, 'BLUE = DO NOT EAT', 1380, 840, 46, '#3B72B8', WHITE, sc=pop(t, b + .1)); extras(c, t, d, p, X)

# ---- penny lick
def toon_lick(c, t, d, p, X):
    mode = p.get('mode', 'chain'); toonbg(c, p.get('bg', 'cream' if mode != 'hero' else 'brown'))
    if mode == 'chain':
        n = 4; per = d / n; i = min(n - 1, int(t / per)); u = (t - i * per) / per
        for q in range(n):
            x = 330 + q * 420; act = q == i; kid(c, x, 520, 1.0 * pop(t, q * .06), 'happy' if q >= i else 'sick', ['#3B9CE0', '#C8332B', '#4FA66A', '#8A5AC9'][q], ['a', 'd', 'a', 'b'][q], ['#5A3A22', '#7A4B2A', '#2A1A12', '#1A1210'][q], ['boy', 'girl'][q % 2], t + q)
        gx = lerp(330 + i * 420, 330 + min(n - 1, i + 1) * 420, e_io(clamp((u - .55) / .45))) + 100; lickglass(c, gx, 640 - 60 * math.sin(clamp((u - .55) / .45) * math.pi), .62, t, fill=clamp(1 - u * 2) if u < .55 else 0, germs=2 + i * 4)
    elif mode == 'thick':
        a = words_at(X, p.get('a_at'), 1.2); lickglass(c, 640, 590, 2.0 * pop(t, 0), t); 
        kk = e_out(prog(t, a, .4)); draw_scribble_circle(c, 640, 330, 230, 110, kk); arrow(c, 1080, 420, 860, 350, kk, RED, 11); pill(c, p.get('la', 'LOOKS FULL'), 1330, 300, 48, YEL, INK, sc=pop(t, .3)); pill(c, p.get('lb', 'HOLDS ~1 OUNCE'), 1330, 440, 56, RED, WHITE, sc=pop(t, a)); pill(c, 'THE REST IS SOLID GLASS', 1330, 700, 40, INK, WHITE, sc=pop(t, a + .4)); arrow(c, 1060, 700, 760, 640, e_out(prog(t, a + .4, .3)), INK, 9)
    elif mode == 'dip':
        c.save(); c.translate(900, 690); c.scale(2.0 * pop(t, 0), 2.0 * pop(t, 0)); bucket(c, t); c.restore(); u = (math.sin(t * 3.2) + 1) / 2; y = lerp(260, 520, u); c.save(); c.clipRect(skia.Rect.MakeXYWH(0, 0, W, 520 + 40)); lickglass(c, 900, y, 1.0, t, fill=0); c.restore()
        for i in range(9): germ(c, 660 + 60 * i, 520 + 26 * math.sin(i * 2 + t * 2), 26, t, i, ['#7ED957', '#B4E04C'][i % 2])
    elif mode == 'germs':
        lickglass(c, W / 2, 600, 2.1 * pop(t, 0), t, fill=0, germs=int(lerp(2, 16, clamp(t / max(d * .8, .5)))))
    extras(c, t, d, p, X)

def toon_street(c, t, d, p, X):
    """Victorian street, vendor + barrow; shout bubble"""
    lin_bg(c, '#C9B48A', '#F0E2C0'); c.drawCircle(1500, 230, 120, paint('#F6D27A', 180, blur=20))
    for i in range(9):
        bx = i * 230 - 40 - 12 * t; hh = 380 + 170 * rnd(i); c.drawRect(skia.Rect.MakeXYWH(bx, 800 - hh, 222, hh), paint(['#9A6A4A', '#87583C', '#A67A58'][i % 3])); c.drawPath(poly([(bx - 6, 800 - hh), (bx + 228, 800 - hh), (bx + 200, 760 - hh), (bx + 22, 760 - hh)]), paint('#5B4030')); c.drawRect(skia.Rect.MakeXYWH(bx + 160, 700 - hh, 30, 70), paint('#6A4230')); smoke(c, bx + 175, 700 - hh, t + i, 5, 20, 150, 22, col='#7A6A5A', a=80)
        for w_ in range(9): c.drawRect(skia.Rect.MakeXYWH(bx + 30 + (w_ % 3) * 62, 830 - hh + (w_ // 3) * 110, 36, 60), paint('#3A2E2A' if rnd(i * 9 + w_) > .3 else '#F0C660'))
    c.drawRect(skia.Rect.MakeXYWH(0, 800, W, 280), paint('#8A7A66')); 
    for i in range(60): c.drawRRect(RR((i % 20) * 100 + (50 if (i // 20) % 2 else 0) - 40, 820 + (i // 20) * 90, 92, 80, 20), paint('#7C6D5B'))
    vx = p.get('vx', 640); barrow(c, vx + 330, 850, 1.05, t); vendor(c, vx, 540, .95, t, mood='happy')
    if p.get('kids', True): 
        for i in range(p.get('nk', 3)): kid(c, vx + 760 + i * 170, 660 + 20 * (i % 2) + 10 * math.sin(t * 6 + i), .72 * pop(t, .2 + .15 * i), 'happy', ['#6A7A9A', '#9A5A4A', '#5A7A5A'][i], ['a', 'd', 'a'][i], ['#5A3A22', '#7A4B2A', '#2A1A12'][i], ['boy', 'girl'][i % 2], t + i, pants='#4A3B30')
    if p.get('shout'):
        k = pop(t, words_at(X, p.get('shout_at'), .4), .3); c.save(); c.translate(vx - 60, 240); c.scale(k * (1 + .03 * math.sin(t * 9)), k * (1 + .03 * math.sin(t * 9))); c.rotate(-4); c.drawRRect(RR(-330, -110, 660, 190, 60), paint(WHITE)); c.drawPath(poly([(20, 70), (110, 70), (80, 170)]), paint(WHITE)); text_mid(c, p['shout'], 0, -16, font('anton', p.get('ssize', 90)), RED, 'c'); c.restore()
    extras(c, t, d, p, X)

def toon_egg(c, t, d, p, X):
    toonbg(c, 'cream'); b = words_at(X, p.get('b_at'), 1.0); kid(c, 560, 420, 1.45 * pop(t, 0), 'puff', '#F2EFE8', 'd', '#2A1A12', 'man', t, arm=(190, 40)); c.save(); c.translate(900, 480); c.rotate(90); c.scale(.62, .62); egg(c); c.restore()
    c.drawCircle(822, 480, 8, paint(OUT)); c.drawCircle(978, 480, 8, paint(OUT))
    if t > b:
        for i in range(12): ph = ((t - b) * 1.3 + i / 12) % 1; c.drawOval(skia.Rect.MakeXYWH(990 + 260 * ph, 470 + 260 * ph * ph, 44, 28), paint('#FFD25A' if i % 3 == 0 else '#FFF6DC', 230))
        c.save(); c.translate(1380, 820); c.scale(1.2, 1.0); c.drawArc(skia.Rect.MakeXYWH(-200, -120, 400, 240), 0, 180, True, paint('#C9CED3')); c.drawOval(skia.Rect.MakeXYWH(-200, -30, 400, 60), paint('#FFE9A8')); c.restore()
        for i in range(3): ph = ((t - b) * 1.5 + i / 3) % 1; c.drawArc(skia.Rect.MakeXYWH(760 - 20 * ph, 450, 40, 60), -60, 120, False, paint('#7AA7C9', 255 * (1 - ph), 'stroke', 6))
    extras(c, t, d, p, X)

def toon_scope(c, t, d, p, X):
    """microscope field of view"""
    radial_bg(c, '#23211C', '#050504'); k = pop(t, 0, .4); cx, cy, R = p.get('xy', (W / 2, 520)) + (430,); q = P(); q.addCircle(cx, cy, R * k); c.save(); c.clipPath(q, True); c.drawCircle(cx, cy, R, rgrad(cx - 80, cy - 80, R * 1.3, p.get('c0', '#F6F0C8'), p.get('c1', '#A9B86A'))); kind = p.get('kind', 'rods'); n = p.get('num', 26); gr = p.get('grow', False)
    m = n if not gr else int(lerp(3, n, e_io(t / max(d * .85, .5))))
    for i in range(m):
        a = rnd(i) * 6.283; r = R * math.sqrt(rnd(i, 2)) * .95; x = cx + r * math.cos(a) + 22 * math.sin(t * 1.3 + i); y = cy + r * math.sin(a) + 22 * math.cos(t * 1.1 + i * 2)
        if kind == 'rods': rod(c, x, y, 74 + 24 * rnd(i, 4), i * 47 + 30 * math.sin(t + i), p.get('col', '#5A8A2A'), tail=p.get('tail', False), t=t + i)
        elif kind == 'cocci':
            for j in range(5): c.drawCircle(x + 24 * math.cos(j * 1.6 + i), y + 24 * math.sin(j * 1.9 + i), 19, paint(p.get('col', '#C98A1E'))); c.drawCircle(x + 24 * math.cos(j * 1.6 + i) - 5, y + 24 * math.sin(j * 1.9 + i) - 5, 5, paint(WHITE, 130))
        elif kind == 'comma': c.save(); c.translate(x, y); c.rotate(i * 47 + 30 * math.sin(t + i)); z = P(); z.addArc(skia.Rect.MakeXYWH(-34, -34, 68, 68), 20, 130); c.drawPath(z, paint(p.get('col', '#3A6EA8'), 255, 'stroke', 24)); c.restore()
        else: germ(c, x, y, 36, t, i)
    c.restore(); c.drawCircle(cx, cy, R * k, st('#3A3834', 22)); c.drawCircle(cx, cy, R * k + 14, st('#6A675F', 6)); extras(c, t, d, p, X)

# ---- ice cream social
def toon_social(c, t, d, p, X):
    lin_bg(c, '#8FD0F2', '#E6F6FB'); c.drawCircle(1620, 190, 100, paint('#FFE27A')); c.drawRect(skia.Rect.MakeXYWH(0, 640, W, 440), paint('#7DBF5A')); c.drawOval(skia.Rect.MakeXYWH(-300, 560, 1300, 260), paint('#8CCB66')); c.drawOval(skia.Rect.MakeXYWH(900, 570, 1400, 260), paint('#86C660'))
    c.drawRect(skia.Rect.MakeXYWH(180, 330, 260, 300), paint('#FBF6EA')); c.drawPath(poly([(150, 330), (470, 330), (310, 210)]), paint('#A8473A')); c.drawPath(poly([(280, 240), (340, 240), (310, 90)]), paint('#A8473A')); c.drawRRect(RR(280, 500, 60, 130, 30), paint('#6A4230'))
    for i in range(9): c.drawPath(poly([(480 + i * 160, 260 + 30 * math.sin(i)), (560 + i * 160, 270 + 30 * math.sin(i)), (520 + i * 160, 330 + 30 * math.sin(i) + 6 * math.sin(t * 3 + i))]), paint(['#E5322B', '#FFFFFF', '#2F6BFF'][i % 3]))
    a = words_at(X, p.get('at'), 99); crank(c, 960, 700, 1.0, t, spin=t < a)
    for i, (x, y) in enumerate([(560, 640), (740, 700), (1200, 690), (1390, 640), (1580, 710), (380, 730)]):
        ti = a + i * .13; f = e_out(prog(t, ti, .4)); fl = y + 380 * .62; c.save(); c.translate(x, fl); c.rotate(lerp(0, 80 if i % 2 else -80, f)); kid(c, 0, -380 * .62 + (0 if f > 0 else 8 * math.sin(t * 5 + i)), .62, 'faint' if f > 0 else 'happy', ['#E98AA8', '#F2EFE8', '#6CA3D9', '#C9A24A', '#9A7AC9', '#5AA77A'][i], ['a', 'd', 'a', 'a', 'd', 'a'][i], ['#5A3A22', '#2A1A12', '#7A4B2A'][i % 3], ['girl', 'man'][i % 2], t + i, pants='#5A4A3E'); c.restore()
    extras(c, t, d, p, X)

def toon_vs(c, t, d, p, X):
    """two ice cream flavours: one fine, one sick"""
    toonbg(c, 'cream'); b = words_at(X, p.get('b_at'), 1.0); lickglass(c, 420, 560, 1.35 * pop(t, .05), t, col='#FFE74A'); kid(c, 760, 460, 1.0 * pop(t, .15), 'happy', '#4FA66A', 'a', '#5A3A22', 'boy', t); pill(c, 'LEMON', 590, 900, 52, '#FFE74A', INK, sc=pop(t, .1)); draw_check(c, 590, 190, 66, t, .5)
    c.drawLine(W / 2, 140, W / 2, 960, st('#D8CBB0', 8)); k = pop(t, b)
    if k > 0: lickglass(c, 1180, 560, 1.35 * k, t, col='#FFE9B8'); kid(c, 1530, 460, 1.0 * k, 'sick', '#C8332B', 'a', '#7A4B2A', 'girl', t); pill(c, 'VANILLA', 1350, 900, 52, WHITE, INK, sc=k); draw_x(c, 1350, 190, 62, t, b + .4)
    extras(c, t, d, p, X)

def toon_custard(c, t, d, p, X):
    """warm bowl of custard, clock spinning, bacteria doubling"""
    toonbg(c, 'cream'); u = clamp(t / max(d * .9, .5)); c.save(); c.translate(720, 640); k = pop(t, 0); c.scale(k, k); c.drawArc(skia.Rect.MakeXYWH(-400, -330, 800, 660), 0, 180, True, paint('#5A8AC9')); c.drawOval(skia.Rect.MakeXYWH(-400, -70, 800, 140), paint('#7AA7E0')); c.drawOval(skia.Rect.MakeXYWH(-366, -54, 732, 108), paint('#FBE08A')); c.restore()
    for i in range(int(lerp(1, 30, u ** 1.6))): germ(c, 400 + 640 * rnd(i), 620 + 60 * (rnd(i, 2) - .5) - 30 * rnd(i, 5), 24, t, i, ['#E0962A', '#C9781E'][i % 2])
    for i in range(3): q = P(); x = 560 + i * 160; q.moveTo(x, 520); 
    cx, cy = 1450, 480; c.drawCircle(cx, cy, 210, paint(WHITE)); c.drawCircle(cx, cy, 210, st(INK, 16)); 
    for i in range(12): a = i * math.pi / 6; c.drawLine(cx + 170 * math.cos(a), cy + 170 * math.sin(a), cx + 190 * math.cos(a), cy + 190 * math.sin(a), st(INK, 8))
    a = u * 4 * 2 * math.pi - math.pi / 2; c.drawLine(cx, cy, cx + 150 * math.cos(a), cy + 150 * math.sin(a), st(INK, 12)); a2 = u * 4 * 2 * math.pi / 12 - 1.2; c.drawLine(cx, cy, cx + 100 * math.cos(a2), cy + 100 * math.sin(a2), st(RED, 16)); c.drawCircle(cx, cy, 16, paint(INK)); extras(c, t, d, p, X)

# ---- mamey
def blender(c, x, y, s, t, on=True, col='#F08A4B'):
    c.save(); c.translate(x + (math.sin(t * 70) * 3 if on else 0), y); c.scale(s, s); g = poly([(-150, -300), (150, -300), (110, 110), (-110, 110)]); c.save(); c.clipPath(g, True); c.drawRect(skia.Rect.MakeXYWH(-160, -190, 320, 310), paint(col))
    for i in range(18): a = t * 9 + i; r = 120 * rnd(i, 2); c.drawCircle(r * math.cos(a), -40 + .8 * r * math.sin(a), 8 + 10 * rnd(i, 3), paint('#FFD9BC', 150))
    c.restore(); c.drawPath(g, paint(WHITE, 34)); c.drawPath(g, st('#F4FCFF', 9)); c.drawRRect(RR(-166, -344, 332, 50, 14), paint('#3A4048')); c.drawPath(poly([(-130, 116), (130, 116), (170, 290), (-170, 290)]), paint('#D9443A')); c.drawCircle(0, 210, 36, paint('#F4F4F0')); c.drawLine(0, 210, 18, 186, st(INK, 8)); c.drawLine(150, -250, 220, -230, st('#F4FCFF', 20)); c.drawLine(220, -230, 190, 20, st('#F4FCFF', 20)); c.restore()
def pulpbag(c, x, y, s, t, germs=0):
    c.save(); c.translate(x, y); c.scale(s, s); c.drawRRect(RR(-170, -200, 340, 400, 24), paint('#F2703A')); c.drawRRect(RR(-170, -200, 340, 60, 20), paint('#C9501E')); c.drawRRect(RR(-140, -110, 280, 130, 12), paint(WHITE)); text(c, 'FROZEN', 0, -50, font('anton', 62), '#3B72B8', 'c'); text(c, 'MAMEY PULP', 0, 6, font('anton', 48), '#C9501E', 'c')
    for i in range(26): c.drawCircle(-150 + 300 * rnd(i), 30 + 150 * rnd(i, 2), 5 + 6 * rnd(i, 3), paint(WHITE, 130))
    c.restore()
    for i in range(germs): rod(c, x + (rnd(i) - .5) * 280 * s, y + (rnd(i, 2) * .5 + .05) * 340 * s, 50 * s, i * 57 + 14 * math.sin(t * 2 + i), '#9BE86A', tail=True, t=t + i)
def toon_mamey(c, t, d, p, X):
    mode = p.get('mode', 'blend'); toonbg(c, p.get('bg', 'green'))
    if mode == 'blend':
        blender(c, W / 2, 520, 1.25 * pop(t, 0), t); m = words_at(X, p.get('m_at'), .3); 
        for i, (fn, x) in enumerate([(lambda: icecube(c, 0, 0, .8, t), 440), (lambda: (c.scale(.7, .7), sugarbag(c)) if False else milk(c), 1480)]): 
            k = pop(t, words_at(X, ['ice', 'milk'][i], .4 + .3 * i)); c.save(); c.translate(x, 560); c.scale(1.2 * k, 1.2 * k); fn(); c.restore()
    elif mode == 'bag':
        g = words_at(X, p.get('g_at'), 99); pulpbag(c, W / 2, 540, 1.6 * pop(t, 0), t, germs=int(10 * clamp((t - g) / .6)) if t > g else 0)
        for i in range(20): ph = (t * .2 + rnd(i)) % 1; c.drawCircle(W * rnd(i, 2), H * ph, 4 + 5 * rnd(i, 3), paint(WHITE, 130))
    extras(c, t, d, p, X)
def milk(c):
    c.drawRect(skia.Rect.MakeXYWH(-90, -100, 180, 260), paint(WHITE)); c.drawPath(poly([(-90, -100), (0, -180), (90, -100)]), paint('#E6E6E6')); c.drawRect(skia.Rect.MakeXYWH(-90, -20, 180, 90), paint('#3B82C4')); text(c, 'MILK', 0, 44, font('anton', 60), WHITE, 'c')

# ---- Schwan's
def mnote(c, x, y, col, a=255):
    c.save(); c.translate(x, y); c.rotate(10); c.drawOval(skia.Rect.MakeXYWH(-26, -16, 40, 30), paint(col, a)); c.drawLine(10, 0, 10, -84, paint(col, a, 'stroke', 8)); c.drawLine(10, -80, 46, -56, paint(col, a, 'stroke', 14)); c.restore()
def toon_road(c, t, d, p, X):
    """suburban street with delivery truck / van"""
    night = p.get('night', False); lin_bg(c, '#0D1430' if night else '#9FD8F5', '#2A3358' if night else '#EAF7FC')
    if night: c.drawCircle(1600, 180, 70, paint('#F4F0D8'))
    for i in range(8):
        hx = (i * 330 - t * (150 if p.get('move', True) else 10)) % 2640 - 330; col = ['#F2E3C6', '#D9A08A', '#B9CFE0', '#E8D27A'][i % 4]; c.drawRect(skia.Rect.MakeXYWH(hx, 420, 240, 260), paint(col)); c.drawPath(poly([(hx - 24, 420), (hx + 264, 420), (hx + 120, 300)]), paint('#7A4A3A')); c.drawRect(skia.Rect.MakeXYWH(hx + 96, 570, 50, 110), paint('#6A4230'))
        for wx in (30, 164): c.drawRect(skia.Rect.MakeXYWH(hx + wx, 470, 48, 56), paint('#FFE27A' if night else '#7FB6D6'))
        c.drawCircle(hx + 286, 590, 50, paint('#5FA84A')); c.drawRect(skia.Rect.MakeXYWH(hx + 280, 620, 12, 60), paint('#6A4230'))
        if night: c.drawRect(skia.Rect.MakeXYWH(hx - 30, 290, 360, 400), paint('#0A1026', 120))
    c.drawRect(skia.Rect.MakeXYWH(0, 680, W, 60), paint('#3E5A38' if night else '#8CCB66')); c.drawRect(skia.Rect.MakeXYWH(0, 740, W, 340), paint('#23262E' if night else '#55585F'))
    for i in range(9): c.drawRect(skia.Rect.MakeXYWH((i * 280 - t * (620 if p.get('move', True) else 0)) % 2520 - 240, 930, 150, 14), paint('#F0E6C0'))
    x = lerp(p.get('x0', 300), p.get('x1', 1100), e_out(t / max(d, .1))); (truck if p.get('veh', 'truck') == 'truck' else van)(c, x, 800, 1.15, t, move=p.get('move', True))
    if p.get('germs'): 
        for i in range(8): germ(c, x - 330 + 60 * i, 560 - 60 * abs(math.sin(t * 2 + i)), 26, t, i)
    for i in range(3 if p.get('notes', True) else 0): ph = (t * .5 + i / 3) % 1; mnote(c, x - 60 + 130 * i, 440 - 160 * ph, YEL if night else '#C8332B', 255 * math.sin(ph * math.pi))
    extras(c, t, d, p, X)

def tanker(c, x, y, s, t, fill='#FFD25A', lvl=1.0, lab='', move=True, residue=0):
    c.save(); c.translate(x, y + (math.sin(t * 15) * 2 if move else 0)); c.scale(s, s); r = RR(-470, -190, 640, 230, 110); c.drawRRect(r, paint('#C9D2DA')); inn = RR(-446, -168, 592, 186, 90); c.save(); c.clipRRect(inn, True); c.drawRect(skia.Rect.MakeXYWH(-446, -168, 592, 186), paint('#2A3038')); yy = 18 - 186 * lvl; c.drawRect(skia.Rect.MakeXYWH(-446, yy + 5 * math.sin(t * 5), 592, 200), paint(fill))
    if residue: 
        for i in range(residue): c.drawCircle(-420 + 540 * rnd(i), 4 - 16 * rnd(i, 2), 10 + 10 * rnd(i, 3), paint('#FFB52C'))
    c.restore(); c.drawRRect(inn, st('#EEF3F7', 6)); c.drawRRect(RR(-190, -214, 80, 30, 8), paint('#8E9AA5')); c.drawPath(poly([(200, -170), (300, -170), (356, -60), (372, 60), (200, 60)]), paint('#C8332B')); c.drawPath(poly([(222, -148), (290, -148), (330, -60), (222, -60)]), paint('#A9DDF2')); c.drawRect(skia.Rect.MakeXYWH(-470, 40, 850, 26), paint('#3A3A3E'))
    for wx in (-390, -270, 280): c.drawCircle(wx, 82, 48, paint('#1E1E20')); c.drawCircle(wx, 82, 22, paint('#C9CED3'))
    if lab: text_mid(c, lab, -150, -76, font('anton', 76), WHITE if lvl > .4 else '#8E9AA5', 'c', stroke='#000', sw=8)
    c.restore()
def toon_tanker(c, t, d, p, X):
    toonbg(c, p.get('bg', 'cream')); mode = p.get('mode', 'eggs'); c.drawRect(skia.Rect.MakeXYWH(0, 760, W, 14), paint('#CBBFA4')); x = lerp(-300, 1000, e_out(prog(t, 0, .6)))
    if mode == 'eggs': 
        tanker(c, x, 660, 1.25, t, '#FFC93B', 1.0, 'RAW EGG'); 
        for i in range(5): k = pop(t, .5 + i * .1); c.save(); c.translate(560 + i * 180, 250); c.rotate(10 * math.sin(t * 2 + i)); c.scale(.62 * k, .62 * k); egg(c); c.restore()
    elif mode == 'mix':
        a = words_at(X, p.get('a_at'), .9); lv = 1.0 if p.get('clean') else e_io(prog(t, a, 1.0)); tanker(c, 1000, 660, 1.25, t, '#FFF3D2', max(.08, lv), 'ICE CREAM MIX' if lv > .5 else '', move=False, residue=0 if p.get('clean') else 14)
        for i in range(0 if p.get('clean') else 10): rod(c, 480 + 640 * rnd(i, 4), 640 - 150 * lv * rnd(i, 5), 46, i * 60 + 20 * math.sin(t * 2 + i), '#5AA02A', tail=True, t=t + i)
        if t < a and not p.get('clean'): draw_scribble_circle(c, 810, 668, 430, 74, e_out(prog(t, .2, .4)))
    extras(c, t, d, p, X)

# ---- listeria
def toon_fridge(c, t, d, p, X):
    toonbg(c, p.get('bg', 'ice')); b = words_at(X, p.get('b_at'), d * .5); k = pop(t, 0)
    for j, x in enumerate((560, 1360)):
        kk = pop(t, 0 if j == 0 else b - .3)
        if kk <= 0: continue
        c.save(); c.translate(x, 500); c.scale(kk, kk); c.drawRRect(RR(-270, -360, 540, 720, 30), paint('#E9EDF0')); c.drawRRect(RR(-236, -326, 472, 652, 18), paint('#BFE0F0')); 
        for yy in (-120, 100): c.drawRect(skia.Rect.MakeXYWH(-236, yy, 472, 12), paint('#8FB8CC'))
        text(c, '38°F', 0, -280 + 34, font('anton', 44), '#3B72B8', 'c'); c.restore()
        n = 4 if j == 0 else int(lerp(3, 26, clamp((t - b) / max(d - b, .6))))
        for i in range(n): germ(c, x - 190 + 380 * rnd(i, 3 + j), 330 + 420 * rnd(i, 6), 34 if j == 0 else 38, 0 if j == 0 else t * 1.5, i, '#9FB8A8' if j == 0 else '#A8E04C', sleep=j == 0)
    pill(c, 'MOST BACTERIA', 560, 930, 44, WHITE, INK, sc=pop(t, .2)); pill(c, 'LISTERIA', 1360, 930, 56, RED, WHITE, sc=pop(t, b)); extras(c, t, d, p, X)

# ---- Glasgow
def estate(c, t, night=1.0, off=0):
    lin_bg(c, '#0B1022' if night > .5 else '#8E9AA8', '#29314E' if night > .5 else '#C9D0D6'); c.drawCircle(1560, 170, 66, paint('#F4F0D8', 230 * night))
    for i in range(6):
        bx = i * 360 - 60 + off; hh = [520, 430, 560, 470, 540, 450][i]; c.drawRect(skia.Rect.MakeXYWH(bx, 800 - hh, 320, hh), paint('#2B3047' if night > .5 else '#8A8578')); c.drawRect(skia.Rect.MakeXYWH(bx, 800 - hh, 320, 18), paint('#1D2136' if night > .5 else '#6F6A5E'))
        for w_ in range(20):
            on = rnd(i * 31 + w_) > .62; c.drawRect(skia.Rect.MakeXYWH(bx + 28 + (w_ % 4) * 72, 836 - hh + (w_ // 4) * 88, 44, 54), paint('#F6D27A' if on and night > .5 else ('#171B2E' if night > .5 else '#5C6A78')))
    c.drawRect(skia.Rect.MakeXYWH(0, 800, W, 280), paint('#1A1D28' if night > .5 else '#5C5F66')); c.drawRect(skia.Rect.MakeXYWH(0, 800, W, 16), paint('#3A3E4E'))
    if night > .5:
        for lx in (300, 1700): c.drawRect(skia.Rect.MakeXYWH(lx, 430, 12, 400), paint('#3A3E4E')); c.drawCircle(lx + 6, 430, 150, paint('#FFD98A', 60, blur=50)); c.drawCircle(lx + 6, 430, 20, paint('#FFE9B8'))
def toon_glasgow(c, t, d, p, X):
    mode = p.get('mode', 'van'); night = p.get('night', 1.0); estate(c, t, night)
    if mode == 'van':
        van(c, lerp(p.get('x0', 700), p.get('x1', 900), e_out(t / max(d, .1))), 820, 1.35, t, move=p.get('move', False))
        for i in range(p.get('nk', 0)): kid(c, 1330 + i * 150, 690 + 8 * math.sin(t * 5 + i), .7 * pop(t, .2 + i * .12), 'happy', ['#C8332B', '#3B9CE0', '#4FA66A'][i], 'a', ['#7A4B2A', '#C9682A', '#2A1A12'][i], ['girl', 'boy'][i % 2], t + i)
    elif mode == 'shop':
        van(c, 660, 820, 1.35, t); its = p.get('items', []); f = font('anton', 60)
        for i, (s, at, col) in enumerate(its): pill(c, s, 1420, 300 + i * 118, 58, col, WHITE if col != YEL else INK, 'anton', sc=pop(t, words_at(X, at, .3 + .3 * i)), rot=[-2, 2][i % 2])
    elif mode == 'clash':
        a = words_at(X, p.get('a_at'), .6); van(c, lerp(-200, 520, e_out(prog(t, 0, .4))), 830, 1.05, t, holes=e_out(prog(t, a, .2))); c.save(); c.translate(lerp(2100, 1420, e_out(prog(t, 0, .4))), 830); c.scale(-1, 1); van(c, 0, 0, 1.05, t, holes=0, cone_=False, flip=True); c.restore()
        for i in range(3):
            tt = t - a - i * .28
            if 0 <= tt < .16: c.drawPath(star_path(960 + 60 * (i - 1), 640 + 30 * i, 170, 70, 10), paint('#FFE27A')); c.drawPath(star_path(960 + 60 * (i - 1), 640 + 30 * i, 100, 40, 10), paint(WHITE)); c.drawRect(skia.Rect.MakeWH(W, H), paint(WHITE, 60))
        if t > a:
            for i in range(22): ph = clamp((t - a) / .8); an = rnd(i) * 6.28; c.drawPath(poly([(760 + 420 * ph * math.cos(an), 640 + 300 * ph * math.sin(an) + 200 * ph * ph), (780 + 420 * ph * math.cos(an), 650 + 300 * ph * math.sin(an) + 200 * ph * ph), (766 + 420 * ph * math.cos(an), 668 + 300 * ph * math.sin(an) + 200 * ph * ph)]), paint('#CFEFFF', 230 * (1 - ph)))
    elif mode == 'shot':
        a = words_at(X, p.get('a_at'), .5); z = 1.9; van(c, 640, 1060, z * 1.1, t, holes=e_out(prog(t, a, .2)))
        if 0 <= t - a < .14: c.drawRect(skia.Rect.MakeWH(W, H), paint(WHITE, 170))
    elif mode == 'fire':
        a = words_at(X, p.get('a_at'), .3); g = e_io(prog(t, a, 1.4)); c.drawRect(skia.Rect.MakeWH(W, H), paint('#FF5A1F', 40 * g * (1 + .3 * math.sin(t * 13)))); bx = 660; c.drawRect(skia.Rect.MakeXYWH(bx, 130, 600, 690), paint('#232840'))
        for w_ in range(12): c.drawRect(skia.Rect.MakeXYWH(bx + 50 + (w_ % 3) * 190, 180 + (w_ // 3) * 155, 120, 100), paint('#171B2E'))
        c.save(); c.clipRect(skia.Rect.MakeXYWH(bx, 40, 600, 360)); flames(c, bx + 300, 290, 560, 230 * g, t); c.restore(); smoke(c, bx + 300, 140, t, 16, 460, 260, 90, col='#3A3A42', a=170 * g)
        c.drawCircle(bx + 300, 260, 460, paint('#FF7A2A', 70 * g, blur=90))
    elif mode == 'family':
        c.drawRect(skia.Rect.MakeWH(W, H), paint('#05070F', 170)); a = words_at(X, p.get('a_at'), .4); hs = [1.0, 1.06, 1.04, .98, .98, .4]
        for i, h_ in enumerate(hs):
            x = 380 + i * 235; ti = a + i * p.get('gap', .3); col = '#DDE3EE'; al = 255 * clamp(prog(t, .05 + i * .06, .3)); g = e_out(prog(t, ti, .35)); y = 820
            c.save(); c.translate(x, y); c.scale(h_ * 1.2, h_ * 1.2); pt = paint('#8A93A8' if g < .5 else '#E8D9A8', al); c.drawCircle(0, -330, 54, pt); q = P(); q.addRRect(RR(-74, -262, 148, 262, 60)); c.drawPath(q, pt); c.restore()
            if g > 0: # candle
                c.drawRRect(RR(x - 13, 880, 26, 70, 6), paint('#F4EEDC', 255 * g)); fl = 1 + .15 * math.sin(t * 13 + i); q = P(); q.moveTo(x, 872 - 44 * fl * g); q.cubicTo(x + 20, 860, x + 12, 880, x, 880); q.cubicTo(x - 12, 880, x - 20, 860, x, 872 - 44 * fl * g); c.drawCircle(x, 860, 60, paint('#FFB84A', 90 * g, blur=22)); c.drawPath(q, paint('#FFC94A', 255 * g))
    extras(c, t, d, p, X)
def flames(c, x, y, w, h, t):
    if h < 4: return
    for lay, (col, k) in enumerate([('#E5322B', 1.0), ('#FF8A1F', .74), ('#FFD24A', .46)]):
        p = P(); n = 9; p.moveTo(x - w / 2, y)
        for i in range(n):
            xa = x - w / 2 + w * i / n; xb = x - w / 2 + w * (i + 1) / n; hh = h * k * (.6 + .5 * abs(math.sin(t * 7 + i * 1.7 + lay))); p.quadTo((xa + xb) / 2 + 18 * math.sin(t * 9 + i), y - hh * 1.6, xb, y - h * k * .12)
        p.lineTo(x + w / 2, y); p.close(); c.drawPath(p, paint(col))

def toon_railing(c, t, d, p, X):
    lin_bg(c, '#A9B6C6', '#E6EAEE'); c.drawRect(skia.Rect.MakeXYWH(260, 240, 1400, 420), paint('#D9CFB8')); c.drawPath(poly([(760, 240), (1160, 240), (960, 150)]), paint('#CFC4AA'))
    for i in range(12): c.drawRect(skia.Rect.MakeXYWH(310 + i * 112, 300, 56, 90), paint('#5C6A78')); c.drawRect(skia.Rect.MakeXYWH(310 + i * 112, 450, 56, 120), paint('#5C6A78'))
    c.drawRect(skia.Rect.MakeXYWH(954, 40, 10, 120), paint('#5C5F66')); c.drawRect(skia.Rect.MakeXYWH(964, 44, 110, 62), paint('#1F3A8A')); [c.drawLine(964, a, 1074, b, st(k, w_)) for k, w_ in ((WHITE, 11), (RED, 4)) for a, b in ((44, 106), (106, 44))]; c.drawLine(964, 75, 1074, 75, st(WHITE, 16)); c.drawLine(1019, 44, 1019, 106, st(WHITE, 16)); c.drawLine(964, 75, 1074, 75, st(RED, 8)); c.drawLine(1019, 44, 1019, 106, st(RED, 8))
    c.drawRect(skia.Rect.MakeXYWH(0, 660, W, 420), paint('#8E929A')); kid(c, 960, 520, 1.1 * pop(t, .05), 'sad', '#4A5568', 'a', '#6A4B30', 'man', t, arm=(130, 60))
    for i in range(24): c.drawRect(skia.Rect.MakeXYWH(20 + i * 82, 430, 16, 560), paint('#14161A')); c.drawPath(poly([(12 + i * 82, 430), (44 + i * 82, 430), (28 + i * 82, 380)]), paint('#C9A24A'))
    for yy in (500, 900): c.drawRect(skia.Rect.MakeXYWH(0, yy, W, 16), paint('#14161A'))
    for hx in (850, 1100): c.drawCircle(hx, 600, 26, paint(SK['a'][0])); c.drawOval(skia.Rect.MakeXYWH(hx - 34, 612, 68, 30), paint('#F4FCFF', 210))
    k = pop(t, .5); c.save(); c.translate(1500, 660); c.scale(k, k); c.rotate(12); c.drawPath(poly([(-50, -120), (50, -120), (60, 130), (-60, 130)]), paint(YEL)); c.drawPath(poly([(-20, -170), (20, -170), (30, -120), (-30, -120)]), paint(RED)); text(c, 'SUPER', 0, -20, font('anton', 40), INK, 'c'); text(c, 'GLUE', 0, 34, font('anton', 50), INK, 'c'); c.restore(); extras(c, t, d, p, X)

def toon_label(c, t, d, p, X):
    toonbg(c, p.get('bg', 'cream')); a = words_at(X, p.get('at'), .6); c.save(); c.translate(W / 2, 540); k = pop(t, 0); c.scale(k, k); c.rotate(-2); rrect(c, -480, -330, 960, 660, 14, WHITE, shadow=(0, 18, 34, 120)); c.drawRect(skia.Rect.MakeXYWH(-480, -330, 960, 120), paint('#3B72B8')); text(c, 'INGREDIENTS', 0, -245, font('anton', 86), WHITE, 'c')
    for i, s in enumerate(['WATER', 'FLAVOURING, COLOUR', 'GLYCEROL (E422)', 'SWEETENERS']):
        y = -130 + i * 118
        if i == 2: kk = e_out(prog(t, a, .35)); c.drawRect(skia.Rect.MakeXYWH(-430, y - 6, 720 * kk, 96), paint('#FFE27A'))
        text(c, s, -410, y + 68, font('anton', 72), RED if i == 2 and t > a else INK, 'l')
    c.restore(); draw_scribble_circle(c, 900, 660, 440, 82, e_out(prog(t, a + .2, .4))); extras(c, t, d, p, X)

def toon_phone(c, t, d, p, X):
    toonbg(c, p.get('bg', 'purple')); n = p.get('n', 1)
    for i in range(n): k = pop(t, i * .18, .35); c.save(); c.translate(W / 2 + (i - (n - 1) / 2) * 470, 540 + 10 * math.sin(t * 2 + i)); c.rotate([-5, 0, 5][i] if n > 1 else 3 * math.sin(t)); c.scale(k * .98, k * .98); phone(c, 0, 0, 1.0, t + i * .7, likes=p.get('likes')); c.restore()
    extras(c, t, d, p, X)

def toon_doctor(c, t, d, p, X):
    """doctor / scientist beat with object on table"""
    toonbg(c, p.get('bg', 'teal')); x = p.get('x', 640); kid(c, x, 420, 1.45 * pop(t, 0), p.get('mood', 'shock'), '#F7F9FA', p.get('skin', 'a'), p.get('hair', '#8A8A8E'), 'man', t, arm=(170, 130)); c.drawLine(x - 40, 560, x + 40, 560, st('#3B72B8', 10))
    if p.get('beard'): c.save(); c.translate(x, 420); c.scale(1.45, 1.45); q = P(); q.moveTo(-66, 24); q.cubicTo(-60, 110, 60, 110, 66, 24); q.cubicTo(30, 40, -30, 40, -66, 24); c.drawPath(q, paint(p.get('hair', '#8A8A8E'))); c.drawLine(-16, 52, 16, 52, st(OUT, 6)); c.restore()
    ob = p.get('obj')
    if ob: 
        k = pop(t, words_at(X, p.get('obj_at'), .3)); c.save(); c.translate(p.get('ox', 1330), p.get('oy', 560)); c.scale(k * p.get('os', 1.4), k * p.get('os', 1.4)); 
        {'dryice': lambda: dryice(c, 0, 0, 1, t), 'petri': lambda: petri(c, t), 'jar': lambda: jar(c, t), 'cone': lambda: cone(c, 0, 0, 1, t), 'bill': lambda: None, 'stomach': lambda: c.drawPath(stomach_path(1, 0), paint('#D94F63'))}[ob](); c.restore()
    extras(c, t, d, p, X)
def jar(c, t):
    c.drawRRect(RR(-100, -130, 200, 290, 34), paint('#D7F3FF', 120)); c.drawRRect(RR(-90, -40, 180, 190, 26), paint('#FFF3D2')); c.drawRRect(RR(-100, -130, 200, 290, 34), st('#F4FCFF', 8)); c.drawRRect(RR(-70, -176, 140, 52, 10), paint('#A9713D')); c.drawRect(skia.Rect.MakeXYWH(-76, 10, 152, 76), paint('#F4E6C4')); text(c, 'SAMPLE', 0, 62, font('typew', 40), INK, 'c')
