"""Props & science pictures (no lettering anywhere)."""
from toon import *
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
def lin(x0, y0, x1, y1, cols, pos=None): return skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], [q if isinstance(q, int) else C(q) for q in cols], pos)
def rad(x, y, r, cols, pos=None): return skia.GradientShader.MakeRadial(skia.Point(x, y), r, [q if isinstance(q, int) else C(q) for q in cols], pos)
def full(c, sh, a=1., mode=None):
    p = skia.Paint(Shader=sh); p.setAlphaf(a)
    if mode: p.setBlendMode(mode)
    c.drawRect(skia.Rect(-300, -300, W + 300, H + 300), p)
def glow(c, x, y, r, col, a=.6, mode=skia.BlendMode.kScreen):
    p = skia.Paint(Shader=rad(x, y, r, [C(col, a), C(col, a * .35), C(col, 0)], [0, .4, 1])); p.setBlendMode(mode); c.drawCircle(x, y, r, p)
class at:
    def __init__(s, c, x, y, k=1., rot=0, a=1., ky=None): s.c, s.v = c, (x, y, k, rot, a, ky)
    def __enter__(s):
        x, y, k, r, a, ky = s.v; s.n = s.c.save(); s.c.translate(x, y); s.c.rotate(r); s.c.scale(k, ky or k)
        if a < .999: s.c.saveLayerAlpha(None, int(clamp(a) * 255))
    def __exit__(s, *_): s.c.restoreToCount(s.n)
def pop(u, t0, d=.12): return back((u - t0) / d) if u > t0 else 0
# ---------------- backdrops
def bokeh(c, t, a='#1a1448', b='#4a2a86', dots='#8a7aff', n=26, seed=1):
    full(c, rad(W / 2, H * .45, W * .75, [b, a])); R = random.Random(seed)
    for i in range(n):
        x = (R.uniform(0, W) + t * R.uniform(-14, 14)) % (W + 300) - 150; y = R.uniform(0, H) + 20 * math.sin(t * .5 + i); r = R.uniform(16, 120); glow(c, x, y, r, dots, R.uniform(.1, .3))
def dust(c, t, n=26, col='#fff0c8', a=.35, seed=3):
    R = random.Random(seed)
    for i in range(n):
        x = (R.uniform(0, W) + t * R.uniform(4, 22)) % W; y = (R.uniform(0, H) - t * R.uniform(3, 16)) % H; r = R.uniform(1.5, 5); c.drawCircle(x, y, r, P(col, a=a * (.5 + .5 * math.sin(t * R.uniform(.6, 1.6) + i))))
def petals(c, t, n=34, col='#ffc0d8', seed=5):
    R = random.Random(seed)
    for i in range(n):
        s = R.uniform(.6, 1.5); x = (R.uniform(0, W) + t * R.uniform(20, 70)) % (W + 80) - 40; y = (R.uniform(0, H) + t * R.uniform(50, 120)) % (H + 80) - 40
        with at(c, x, y, s, t * 60 * R.uniform(-1, 1) + i * 40, ky=s * (.5 + .4 * math.sin(t * 2 + i))): shape(c, ell(0, 0, 13, 8), col, 0, sh=ell(5, 4, 9, 6), shade='#f08ab0')
def snowfall(c, t, n=80, seed=6):
    R = random.Random(seed)
    for i in range(n): x = (R.uniform(0, W) + 30 * math.sin(t + i) + t * 25) % W; y = (R.uniform(0, H) + t * R.uniform(60, 150)) % H; c.drawCircle(x, y, R.uniform(2, 7), P('#ffffff', a=.8))
def bubbles(c, t, x, y, n=16, seed=4):
    R = random.Random(seed)
    for i in range(n):
        ph = (t * R.uniform(.25, .5) + R.random()) % 1; r = R.uniform(6, 22) * (.5 + ph); px = x + R.uniform(-90, 90) + 20 * math.sin(t * 3 + i); py = y - ph * 620; c.drawCircle(px, py, r, P('#d8f8ff', a=.22 * (1 - ph))); c.drawCircle(px, py, r, P('#ffffff', 3.5, .75 * (1 - ph))); c.drawCircle(px - r * .3, py - r * .35, r * .2, P('#ffffff', a=.9 * (1 - ph)))
def rays(c, t, x, y, col='#ffe08a', n=14, r=1300, a=.25, sp=6):
    c.save(); c.translate(x, y); c.rotate(t * sp)
    for i in range(n): c.rotate(360 / n); c.drawPath(poly([(0, 0), (r, -r * math.tan(math.pi / n / 2)), (r, r * math.tan(math.pi / n / 2))]), skia.Paint(AntiAlias=True, Shader=rad(0, 0, r, [C(col, a), C(col, 0)])))
    c.restore()
def stars(c, t, n=140, seed=8):
    R = random.Random(seed)
    for i in range(n): c.drawCircle(R.uniform(-60, W + 60), R.uniform(-60, H + 60), R.uniform(1, 3.4), P('#ffffff', a=.35 + .5 * abs(math.sin(t * R.uniform(.5, 1.5) + i))))
# ---------------- held props (origin at hand)
def phone(c, t, ring=False, lit=True, k=1.):
    with at(c, 0, 4, k, 8 + (math.sin(t * 60) * 5 if ring else 0)):
        shape(c, rr(-27, -62, 54, 106, 11), '#2a2f48', 7); shape(c, rr(-21, -52, 42, 84, 6), '#9adcff' if lit else '#4a5270', 0, sh=poly([(-21, 32), (21, -20), (21, 32)]), shade='#6ab8f0'); c.drawCircle(0, 38, 3.5, P('#8a93b0'))
        if lit: glow(c, 0, -10, 130, '#8ad4ff', .45)
def ringwaves(c, x, y, t, col='#ffe08a'):
    for i in range(3):
        ph = (t * 1.1 + i / 3) % 1
        for k in (-1, 1): c.drawPath(path(('M', x + k * (70 + ph * 90), y - 40 - ph * 40), ('Q', x + k * (95 + ph * 125), y, x + k * (70 + ph * 90), y + 40 + ph * 40)), P(col, 9 * (1 - ph) + 2, 1 - ph))
def cup(c, t, col='#e8593b'):
    shape(c, ell(27, 0, 15, 17), col, 6); c.drawPath(ell(27, 0, 7, 9), P(INK)); shape(c, rr(-24, -26, 48, 52, 9), col, 7, sh=ell(20, 10, 20, 40)); shape(c, ell(0, -26, 24, 7), '#6a3a2a', 5); steam(c, 0, -36, t)
def steam(c, x, y, t):
    for i in (-1, 1): c.drawPath(path(('M', x + i * 9, y), ('C', x + i * 9 + 14 * math.sin(t * 2 + i), y - 24, x + i * 9 - 14 * math.sin(t * 2 + i), y - 46, x + i * 9 + 6 * math.sin(t * 2), y - 74)), P('#ffffff', 6, .5))
def medal(c, t):
    with at(c, 0, 10, 1, math.sin(t * 2.4) * 7):
        c.drawPath(poly([(-16, -10), (-34, -96), (-10, -96), (6, -6)]), P(INK, 12)); c.drawPath(poly([(-16, -10), (-34, -96), (-10, -96), (6, -6)]), P('#e0483a')); c.drawPath(poly([(16, -10), (34, -96), (10, -96), (-6, -6)]), P(INK, 12)); c.drawPath(poly([(16, -10), (34, -96), (10, -96), (-6, -6)]), P('#4a78c8'))
        shape(c, ell(0, 26, 38), '#ffcf3f', 7, sh=ell(16, 40, 32, 30), shade='#e89a2a'); c.drawPath(ell(0, 26, 27), P('#e89a2a', 5)); c.drawPath(star(0, 26, 17), P('#fff2b8'))
def candle(c, t): pass
def paper(c, t):
    with at(c, 0, 0, 1, -6):
        shape(c, rr(-48, -70, 96, 122, 6), '#ffffff', 7, sh=poly([(-48, 52), (48, 10), (48, 52)]))
        for i in range(5): c.drawLine(-32, -46 + i * 19, 18 + (i * 29 % 17), -46 + i * 19, P(['#e0483a', '#8a93b0', '#8a93b0', '#4f9d94', '#8a93b0'][i], 6))
def bag(c, t, lvl=1., gold=0., k=1.):
    """blood bag, origin top centre"""
    with at(c, 0, 0, k, math.sin(t * 1.4) * 2.5):
        if gold: glow(c, 0, 90, 230, '#ffcf4a', .55 * gold)
        c.drawLine(0, -26, 0, 0, P(INK, 10)); b = rr(-58, 0, 116, 168, 26); shape(c, b, '#f4e4ea', 8); c.save(); c.clipPath(b, skia.ClipOp.kIntersect, True); y = 160 - 138 * lvl
        c.drawPath(path(('M', -60, y), *[('Q', -60 + 15 + i * 30, y + 7 * math.sin(t * 3 + i * 2), -60 + 30 + i * 30, y) for i in range(4)], ('L', 60, 180), ('L', -60, 180), close=True), P('#d0203a')); c.drawRect(skia.Rect(20, y, 60, 180), P('#8a1038', a=.5)); 
        if gold:
            for i in range(9): ph = (t * .3 + i / 9) % 1; c.drawPath(star(-46 + i * 11.5, 160 - ph * 130 * lvl, 9, t + i, 4, .3), P('#ffe88a', a=1 - ph))
        c.drawRect(skia.Rect(-46, 0, -34, 170), P('#ffffff', a=.4)); c.restore(); shape(c, rr(-15, 164, 30, 24, 6), '#cfd6dc', 6)
def tube(c, pts, t, fill=1., col='#d0203a', w=11):
    p = path(('M', *pts[0]), ('C', *pts[1], *pts[2], *pts[3])); c.drawPath(p, P(INK, w + 11)); c.drawPath(p, P('#f4e4ea', w)); 
    if fill > 0:
        q = skia.PathMeasure(p, False); s = skia.Path(); q.getSegment(0, q.getLength() * clamp(fill), s, True); c.drawPath(s, P(col, w - 3))
        L_ = q.getLength()
        for i in range(8):
            d = ((t * .28 + i / 8) % 1) * L_
            if d < L_ * fill: m = q.getPosTan(d); c.drawCircle(m[0].x(), m[0].y(), 3.4, P('#ff8a9a'))
def drip(c, x, y0, y1, t, sp=.9):
    ph = (t * sp) % 1; y = lerp(y0, y1, ph * ph); c.drawPath(path(('M', x, y - 24), ('C', x + 17, y, x + 13, y + 17, x, y + 17), ('C', x - 13, y + 17, x - 17, y, x, y - 24), close=True), P(INK, 10)); c.drawPath(path(('M', x, y - 24), ('C', x + 17, y, x + 13, y + 17, x, y + 17), ('C', x - 13, y + 17, x - 17, y, x, y - 24), close=True), P('#e0304a')); c.drawCircle(x - 4, y + 3, 4, P('#ffffff', a=.8))
# ---------------- baby
def baby(c, x, y, k, emo, t, yawn=0., look=(0, 0)):
    d = dict(CH['gabkid'], style='none', kind='gown'); e = dict(E[emo])
    if yawn: e = dict(e, mo=yawn, lu=max(e['lu'], yawn), mw=.6, mc=0)
    with at(c, x, y, k, math.sin(t * 1.2) * 1.5):
        shape(c, path(('M', -120, 20), ('C', -160, 120, -120, 250, 0, 262), ('C', 120, 250, 160, 120, 120, 20), ('Q', 0, 70, -120, 20), close=True), '#9ad4e8', 9, sh=ell(110, 150, 90, 170)); c.drawPath(path(('M', -110, 60), ('Q', 10, 170, 120, 130)), P(INK, 6)); 
        for i in range(9): c.drawPath(star(-80 + i * 37 % 170, 100 + i * 53 % 130, 10), P('#ffffff', a=.7))
        c.translate(0, -52); shape(c, ell(0, 6, 128, 122), '#9ad4e8', 9, sh=ell(60, 60, 110, 110)); head(c, d, 100, e, t, 0, look, None, .3, 7); shape(c, path(('M', -8, -94), ('Q', -26, -128, 6, -134), ('Q', 26, -122, 8, -112)), d['hair'], 0); c.drawPath(path(('M', -8, -94), ('Q', -26, -128, 6, -134), ('Q', 26, -122, 10, -110)), P(INK, 13)); c.drawPath(path(('M', -8, -94), ('Q', -26, -128, 6, -134), ('Q', 26, -122, 10, -110)), P(d['hair'], 6))
# ---------------- vehicles / sport
def wheel(c, x, y, r, t, v=1.):
    c.drawCircle(x, y, r, P(INK, 20)); c.drawCircle(x, y, r, P('#4a5270', 7)); c.save(); c.translate(x, y); c.rotate(t * 300 * v)
    for i in range(8): c.rotate(45); c.drawLine(0, 0, 0, r, P('#cfd6e4', 2.5))
    c.restore(); c.drawCircle(x, y, 10, P(INK))
def cyclist(c, who, x, y, k, t, emo='happy', v=1., bikecol='#ffd23f', talk=None):
    d = CH[who]; bob = math.sin(t * 9 * v) * 4
    with at(c, x, y, k):
        c.drawPath(ell(0, 6, 250, 20), P('#1a1030', a=.35)); wheel(c, -150, -84, 80, t, v); wheel(c, 150, -84, 80, t, v)
        bb = (-14, -84); seat = (-62, -238); bar = (112, -246); a = t * 5.2 * v
        def leg(ph, sh):
            px, py = bb[0] + 36 * math.cos(a + ph), bb[1] + 36 * math.sin(a + ph); ex, ey, tx, ty = ik(seat[0] + 6, seat[1] - 8 + bob, px, py - 14, 108, 104, -1); limb(c, seat[0] + 6, seat[1] - 8 + bob, ex, ey, tx, ty, 44, mix(d['pants'], INK, sh), 7.5); shape(c, path(('M', tx - 22, ty + 18), ('Q', tx - 26, ty - 14, tx, ty - 14), ('Q', tx + 40, ty - 6, tx + 44, ty + 18), close=True), d['shoe'], 7)
        leg(math.pi, .35)
        for q in ((bb, seat), (seat, (bar[0] - 8, bar[1] + 26)), (bb, (bar[0] - 4, bar[1] + 40)), (bb, (-150, -84)), (seat, (-150, -84)), (bar, (150, -84))): c.drawLine(*q[0], *q[1], P(INK, 25))
        for q in ((bb, seat), (seat, (bar[0] - 8, bar[1] + 26)), (bb, (bar[0] - 4, bar[1] + 40)), (bb, (-150, -84)), (seat, (-150, -84)), (bar, (150, -84))): c.drawLine(*q[0], *q[1], P(bikecol, 11))
        shape(c, rr(seat[0] - 34, seat[1] - 10, 68, 18, 9), '#3a2a4a', 6); c.drawPath(path(('M', *bar), ('L', bar[0] + 30, bar[1] - 8), ('Q', bar[0] + 62, bar[1] + 14, bar[0] + 30, bar[1] + 34)), P(INK, 22)); c.drawPath(path(('M', *bar), ('L', bar[0] + 30, bar[1] - 8), ('Q', bar[0] + 62, bar[1] + 14, bar[0] + 30, bar[1] + 34)), P('#e8ecf4', 9)); leg(0, 0)
        sx, sy = 40, -402 + bob; body = path(('M', seat[0] - 26, seat[1] + 4 + bob), ('C', seat[0] - 50, seat[1] - 90, sx - 80, sy - 30, sx + 4, sy - 22), ('C', sx + 60, sy - 6, sx + 52, sy + 60, sx + 4, sy + 84), ('L', seat[0] + 40, seat[1] + 6 + bob), close=True); shape(c, body, d['top'], 7.5, sh=ell(20, -270, 80, 90)); c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True); c.drawLine(-120, -330, 60, -260, P(d['inner'], 42)); c.restore()
        ex, ey, tx, ty = ik(sx + 8, sy + 16, bar[0] + 30, bar[1] - 14, 96, 92, 1); limb(c, sx + 8, sy + 16, ex, ey, tx, ty, 42, d['sleeve'], 7.5); hand(c, tx + 8, ty + 4, -60, .9, SK[d['skin']], 'fist', -1, 7.5)
        with at(c, sx + 42, sy - 88, 1, 4 + bob): head(c, d, 104, E[emo], t, .75, (.7, 0), talk, .2, 7.5); helmet(c, 104, d['top'])
def helmet(c, r, col):
    shape(c, path(('M', -r * 1.02, -r * .42), ('C', -r * 1.1, -r * 1.35, r * .9, -r * 1.5, r * 1.1, -r * .5), ('Q', 0, -r * .72, -r * 1.02, -r * .42), close=True), '#ffffff', 7.5, sh=ell(r * .6, -r * .6, r * .8, r * .4))
    for i in (-1, 0, 1): c.drawPath(path(('M', i * r * .42 - r * .1, -r * .72), ('Q', i * r * .34 - r * .05, -r * 1.0, i * r * .3 + r * .1, -r * 1.12)), P(col, 15))
def skier(c, x, y, k, t):
    d = CH['skieur']; a = math.sin(t * 5)
    with at(c, x, y, k):
        c.drawPath(ell(0, 10, 230, 18), P('#3a4a8a', a=.35))
        for q, s in ((-1, .3), (1, 0)): 
            o = q * a * 60; c.drawPath(path(('M', -190 + o, 4), ('L', 170 + o, 4), ('Q', 215 + o, 0, 225 + o, -24)), P(INK, 21)); c.drawPath(path(('M', -190 + o, 4), ('L', 170 + o, 4), ('Q', 215 + o, 0, 225 + o, -24)), P('#e0483a', 9)); limb(c, -10, -200, 44 + o * .6, -110, o, -22, 48, mix(d['pants'], INK, s), 7.5); shape(c, rr(o - 26, -34, 62, 34, 12), d['shoe'], 7)
        hx, hy = 150 - a * 70, -250; c.drawLine(hx, hy, hx - 130, 0, P(INK, 15)); c.drawLine(hx, hy, hx - 130, 0, P('#ffd23f', 6))
        body = path(('M', -50, -190), ('C', -70, -300, -20, -390, 40, -396), ('C', 100, -380, 80, -260, 40, -186), close=True); shape(c, body, d['top'], 7.5, sh=ell(60, -260, 50, 110)); c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True); c.drawLine(-90, -300, 110, -270, P('#ffffff', 34)); c.restore()
        ex, ey, tx, ty = ik(36, -360, hx, hy, 96, 92, 1); limb(c, 36, -360, ex, ey, tx, ty, 42, d['top'], 7.5); hand(c, tx, ty, -40, .9, '#e8434f', 'fist', -1, 7.5)
        with at(c, 74, -468, 1, a * 3): head(c, d, 104, E['serious'], t, .7, (.7, 0), None, .1, 7.5)
def car(c, x, y, k, t, who=None, emo='serious', col='#e0483a'):
    with at(c, x, y + math.sin(t * 14) * 2, k):
        p = skia.Paint(AntiAlias=True, Shader=lin(300, 0, 1050, 0, [C('#fff2b8', .75), C('#fff2b8', 0)])); p.setBlendMode(skia.BlendMode.kScreen); c.drawPath(poly([(300, -110), (1050, -190), (1050, 40), (300, -78)]), p)
        c.drawPath(ell(0, 6, 350, 24), P('#0a0620', a=.5)); cab = path(('M', -190, -168), ('C', -160, -310, -110, -330, -10, -330), ('C', 90, -330, 140, -260, 180, -168), close=True); shape(c, cab, col, 9); win = path(('M', -156, -174), ('C', -132, -286, -96, -300, -10, -300), ('C', 72, -300, 112, -246, 146, -174), close=True); c.drawPath(win, P('#28346a')); c.save(); c.clipPath(win, skia.ClipOp.kIntersect, True); c.drawPath(win, skia.Paint(Shader=lin(0, -300, 0, -170, ['#3a4a90', '#8a6a9a'])))
        if who: 
            with at(c, 26, -196, .62): head(c, CH[who], 108, E[emo], t, .7, (.6, 0), None, .4, 9)
        c.drawPath(poly([(-120, -300), (-70, -300), (-140, -170), (-190, -170)]), P('#ffffff', a=.16)); c.restore(); c.drawLine(-24, -300, -24, -170, P(INK, 20)); c.drawLine(-24, -300, -24, -170, P(col, 6)); c.drawPath(win, P(INK, 7))
        shape(c, path(('M', -300, -70), ('C', -310, -170, -260, -178, -190, -180), ('L', 180, -180), ('C', 270, -170, 318, -150, 312, -66), ('L', 300, -44), ('L', -290, -44), close=True), col, 9, sh=ell(0, -40, 420, 60), hi=rr(-250, -168, 430, 12, 6)); c.drawLine(-24, -176, -24, -60, P(INK, 6)); shape(c, rr(20, -150, 40, 12, 6), '#ffe0c0', 5); shape(c, ell(296, -118, 18, 22), '#fff6c8', 7); shape(c, rr(-308, -140, 20, 34, 6), '#ff5a4a', 7); glow(c, 296, -118, 110, '#fff0a8', .9); glow(c, -300, -120, 90, '#ff4a3a', .6)
        for q in (-180, 184): c.drawCircle(q, -44, 54, P(INK)); c.drawCircle(q, -44, 40, P('#4a4460')); wheel(c, q, -44, 26, t, 2.2)
# ---------------- science
BASE = ['#ff7a5a', '#5ad8c8', '#ffd04a', '#a88aff']
def dna(c, x, y, L_, amp, t, turns=2.2, a=1., gold=(), ang=-14, gap=None, r=17, n=44):
    with at(c, x, y, 1, ang, a):
        it = []
        for i in range(n):
            u = i / (n - 1); px = (u - .5) * L_; th = u * turns * 2 * math.pi + t * .9; y1, z1 = amp * math.sin(th), math.cos(th); q = abs(u - gap) < .06 if gap is not None else False
            if q: continue
            it.append((0, i, px, y1, z1)); it.append((z1, i, px, y1, z1)); it.append((-z1, i, px, -y1, -z1))
        it.sort(key=lambda q: q[0]); seen = {}
        for z, i, px, yy, zz in it:
            if z == 0 or (i, 'b') not in seen:
                if (i, 'b') not in seen and i % 2 == 0 and z >= -.01:
                    seen[(i, 'b')] = 1; g = i in gold; c1, c2 = (BASE[i * 7 % 4], BASE[(i * 7 + 2) % 4]) if not g else ('#fff0a0', '#ffd23f'); c.drawLine(px, -yy, px, yy, P(INK, 17)); c.drawLine(px, -yy, px, 0, P(c1, 9)); c.drawLine(px, 0, px, yy, P(c2, 9))
                    if g: glow(c, px, 0, 170 + 30 * math.sin(t * 5), '#ffd23f', .8)
                if z == 0: continue
            k = .78 + .22 * zz; col = mix('#4a5ac8', '#8ae8ff', (zz + 1) / 2) if yy == yy else 0; c.drawCircle(px, yy, r * k + 5, P(INK)); c.drawCircle(px, yy, r * k, P(col)); c.drawCircle(px - r * .3, yy - r * .35, r * .28 * k, P('#ffffff', a=.85))
def beads(c, t, y, odd=None, k=1., sp=60, n=26, seed=2, appear=1.):
    R = random.Random(seed)
    for i in range(n):
        x = (i * 96 * k - t * sp) % (n * 96 * k) - 200; co = BASE[R.randrange(4)]; yy = y + 14 * math.sin(x * .006 + t); hot = odd and i in odd and appear > 0; c.drawLine(x - 48 * k, yy, x + 48 * k, yy, P(INK, 20 * k)); c.drawLine(x - 48 * k, yy, x + 48 * k, yy, P('#8a93d8', 8 * k))
        if hot: glow(c, x, yy, 160 * k * appear, '#ffe04a', .9); co = '#ffe04a'
        rr_ = (34 if not hot else 34 + 10 * appear * abs(math.sin(t * 4))) * k
        if hot: shape(c, star(x, yy, rr_ * 1.5, t), co, 7 * k, sh=ell(x + 12, yy + 18, 40 * k, 26 * k), shade='#f0a020')
        else: shape(c, ell(x, yy, rr_), co, 7 * k, sh=ell(x + 12 * k, yy + 16 * k, 32 * k, 28 * k)); c.drawCircle(x - 11 * k, yy - 13 * k, 8 * k, P('#ffffff', a=.8))
def rbc(c, x, y, r, rot=0, col='#e0304a', o2=0, spikes=0, t=0, gold=0, ow=7):
    with at(c, x, y, 1, rot):
        if gold: glow(c, 0, 0, r * 2.2, '#ffcf4a', .7 * gold); col = mix(col, '#ffb52a', gold)
        for i in range(spikes):
            a = i * 2 * math.pi / spikes; bx, by = math.cos(a) * r, math.sin(a) * r * .84; c.drawLine(bx, by, bx * 1.24, by * 1.24, P(INK, 14)); shape(c, ell(bx * 1.3, by * 1.3, r * .11), ['#5ad8c8', '#ffd04a', '#a88aff'][i % 3], 5)
        shape(c, ell(0, 0, r, r * .84), col, ow, sh=ell(r * .3, r * .42, r, r * .62), hi=ell(-r * .4, -r * .56, r * .34, r * .13)); c.drawPath(ell(0, r * .02, r * .5, r * .36), P(mix(col, '#5a0a2a', .4))); c.drawPath(ell(0, r * .1, r * .42, r * .26), P(mix(col, '#5a0a2a', .15)))
        for i in range(o2): a = i * 2.4 + t; c.drawCircle(math.cos(a) * r * .75, math.sin(a) * r * .6, r * .15, P(INK)); c.drawCircle(math.cos(a) * r * .75, math.sin(a) * r * .6, r * .11, P('#9ae8ff'))
def vessel(c, t, n=16, o2=0, gold=0, sp=1., dark=0):
    full(c, rad(W * .5, H * .5, W * .7, ['#ffb08a' if not gold else '#fff0a8', '#e0506a' if not gold else '#f0a040', '#7a1a4a', '#2a0a30'], [0, .22, .62, 1])); R = random.Random(9)
    for i in range(7): ph = ((i / 7 + t * .12 * sp) % 1) ** 2.2; r = 60 + ph * 1500; c.drawPath(ell(W / 2, H / 2, r * 1.25, r * .8), P('#ffc0a8', 5 + ph * 46, .16))
    L_ = []
    for i in range(n): ph = (R.random() + t * .16 * sp * R.uniform(.8, 1.2)) % 1; L_.append((ph, R.uniform(0, 6.28), R.uniform(.25, 1), R.uniform(0, 360)))
    for ph, a, d, ro in sorted(L_): z = ph ** 2.4; rbc(c, W / 2 + math.cos(a) * d * z * 1500, H / 2 + math.sin(a) * d * z * 950, 12 + z * 230, ro + t * 40, o2=o2 if z > .02 else 0, t=t, gold=gold, ow=2 + z * 7)
_land = None
def land():
    global _land
    if _land is None: _land = [[(math.radians(a), math.radians(b)) for a, b, *_ in r] for f in json.load(open(HERE + '/geo/land.json'))['features'] for r in ([f['geometry']['coordinates'][0]] if f['geometry']['type'] == 'Polygon' else [p[0] for p in f['geometry']['coordinates']])]
    return _land
def proj(lo, la, l0, p0): return math.cos(la) * math.sin(lo - l0), math.sin(la) * math.cos(p0) - math.cos(la) * math.sin(p0) * math.cos(lo - l0), math.sin(la) * math.sin(p0) + math.cos(la) * math.cos(p0) * math.cos(lo - l0)
def globe(c, x, y, r, lon, lat=18, night=False, pts=(), t=0, halo='#6ac8ff'):
    glow(c, x, y, r * 1.5, halo, .7); shape(c, ell(x, y, r), '#3a9ae0' if not night else '#22408a', 9); c.save(); c.clipPath(ell(x, y, r), skia.ClipOp.kIntersect, True); l0, p0 = math.radians(lon), math.radians(lat)
    for ring in land():
        q = []; vis = False
        for lo, la in ring:
            X, Y, Z = proj(lo, la, l0, p0)
            if Z < 0: n = math.hypot(X, Y) or 1; X, Y = X / n * 1.01, Y / n * 1.01
            else: vis = True
            q.append((x + X * r, y - Y * r))
        if vis: p = poly(q); c.drawPath(p, P(INK, r * .022, .55)); c.drawPath(p, P('#7ac85a' if not night else '#4a7a8a'))
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=rad(x - r * .35, y - r * .4, r * 1.5, [C('#ffffff', .28), C('#ffffff', 0), C('#1a0a4a', .75)], [0, .35, 1]))); c.restore()
    for lo, la, col, k in pts:
        X, Y, Z = proj(math.radians(lo), math.radians(la), l0, p0)
        if Z > .05: px, py = x + X * r, y - Y * r; glow(c, px, py, r * .2 * k * (1 + .2 * math.sin(t * 5 + lo)), col, 1); c.drawCircle(px, py, r * .03 * k + 4, P(INK)); c.drawCircle(px, py, r * .03 * k, P(col))
def xray(c, x, y, k, t, dense=1., what='arm'):
    """skeleton arm glowing on a light box"""
    b = lambda q: mix('#7ab0d8', '#ffffff', q)
    with at(c, x, y, k):
        def bone(x0, y0, x1, y1, w):
            a = math.atan2(y1 - y0, x1 - x0); 
            for col, e in ((INK, 9), (b(dense), 0)):
                c.drawLine(x0, y0, x1, y1, P(col, w + e)); 
                for (X, Y) in ((x0, y0), (x1, y1)):
                    for s in (-1, 1): c.drawCircle(X - math.sin(a) * w * .42 * s, Y + math.cos(a) * w * .42 * s, w * .5 + e / 2, P(col))
            c.drawLine(lerp(x0, x1, .1), lerp(y0, y1, .1) - w * .2, lerp(x0, x1, .9), lerp(y0, y1, .9) - w * .2, P('#ffffff', w * .16, .8))
        if dense > .5: glow(c, 0, 0, 420, '#cfeeff', .6 + .15 * math.sin(t * 3))
        bone(-330, 34, -70, 30, 40); bone(-60, 8, 110, -8, 24); bone(-60, 48, 110, 34, 24)
        for i in range(5):
            a = -.55 + i * .26; x0, y0 = 150, -26 + i * 18
            for j in range(3): l = (62, 44, 32)[j] * (1 if i else .8); x1, y1 = x0 + math.cos(a) * l, y0 + math.sin(a) * l; bone(x0, y0, x1, y1, 13 - j * 2); x0, y0 = x1 + math.cos(a) * 16, y1 + math.sin(a) * 16
def bonecut(c, x, y, k, t, dense):
    with at(c, x, y, k):
        shape(c, rr(-330, -120, 660, 240, 60), '#fff2dc', 10, sh=ell(60, 130, 420, 70)); c.save(); c.clipPath(rr(-300, -92, 600, 184, 44), skia.ClipOp.kIntersect, True); c.drawRect(skia.Rect(-300, -92, 300, 92), P(mix('#e88a6a', '#fff2dc', dense * .55))); R = random.Random(3)
        for i in range(60): px, py = R.uniform(-300, 300), R.uniform(-92, 92); c.drawCircle(px, py, R.uniform(14, 30) * lerp(1, .28, dense), P(mix('#b84a4a', '#e8a88a', dense)))
        for i in range(int(46 * dense)): px, py = R.uniform(-290, 290), R.uniform(-85, 85); c.drawPath(poly([(px - 22, py - 11), (px + 22, py - 11), (px + 22, py + 11), (px - 22, py + 11)]), P('#fff8e8')); c.drawPath(poly([(px - 22, py - 11), (px + 22, py - 11), (px + 22, py + 11), (px - 22, py + 11)]), P('#d8b088', 3))
        c.restore(); c.drawPath(rr(-300, -92, 600, 184, 44), P(INK, 6))
def artery(c, y, t, plaque, h=230, sp=1., x0=-60, x1=W + 60):
    def edge(x, s): return y + s * (h - plaque * h * .62 * math.exp(-((x - W * .52) / 270) ** 2) * (1 + .1 * math.sin(x * .05)))
    xs = range(int(x0), int(x1) + 1, 30); top = [(x, edge(x, -1)) for x in xs]; bot = [(x, edge(x, 1)) for x in xs]; shape(c, poly([(x0, y - h - 62)] + [(x1, y - h - 62), (x1, y + h + 62), (x0, y + h + 62)]), '#e8707a', 9); c.drawRect(skia.Rect(x0, y - h - 8, x1, y + h + 8), P('#ffd04a' if plaque > .05 else '#ffb0a8')); lum = poly(top + bot[::-1]); c.drawPath(lum, P(INK, 12)); c.drawPath(lum, skia.Paint(AntiAlias=True, Shader=lin(0, y - h, 0, y + h, ['#7a1a3a', '#b83050', '#7a1a3a'])))
    if plaque > .05:
        R = random.Random(4)
        for i in range(34): px = W * .52 + R.uniform(-330, 330); s = R.choice([-1, 1]); e = edge(px, s); py = lerp(e, y + s * h, R.uniform(.2, .95)); c.drawCircle(px, py, R.uniform(8, 20), P('#f0a830'))
    c.save(); c.clipPath(lum, skia.ClipOp.kIntersect, True); R = random.Random(5); v = sp * (1 - .75 * plaque)
    for i in range(15): x = (R.uniform(0, W + 240) + t * 420 * v) % (W + 240) - 120; f = (edge(x, 1) - y) / h; rbc(c, x, y + R.uniform(-.68, .68) * h * f, 50, t * 60 + i * 30)
    c.restore()
def house(c, x, y, k, t, alarm=0, dark=0, fire=0):
    with at(c, x, y, k):
        shape(c, rr(-190, -250, 380, 250, 8), mix('#f3dfb8', '#4a4a8a', dark), 10, sh=ell(170, -90, 110, 260)); shape(c, poly([(-240, -240), (0, -430), (240, -240)]), mix('#d8593b', '#4a2a5a', dark), 10, sh=ell(170, -260, 150, 90)); shape(c, rr(-44, -150, 88, 150, 10), mix('#7a4a30', '#2a2050', dark), 8); shape(c, ell(24, -72, 6), '#ffd23f', 4)
        for q in (-1, 1):
            shape(c, rr(q * 120 - 38, -190, 76, 76, 6), '#ffb04a' if fire else mix('#ffe8a0', '#2a3a78', dark), 8); c.drawLine(q * 120, -190, q * 120, -114, P(INK, 6)); c.drawLine(q * 120 - 38, -152, q * 120 + 38, -152, P(INK, 6))
            if fire:
                for i in range(3): flame(c, q * 120 - 24 + i * 24, -110, .42 + .1 * math.sin(t * 9 + i * 2), t + i)
        if alarm: 
            p = .5 + .5 * math.sin(t * 12); glow(c, 0, -330, 300, '#ff3a3a', .4 + .6 * p); shape(c, path(('M', -38, -306), ('C', -40, -376, 40, -376, 38, -306), close=True), mix('#c82a3a', '#ff7a6a', p), 8); shape(c, rr(-50, -308, 100, 20, 8), '#e8ecf4', 7); ringwaves(c, 0, -335, t, '#ffd0a0')
        elif alarm == 0 and dark: c.drawPath(ell(0, -322, 40), P('#fff0c8', 6, .8)); c.drawLine(-16, -338, 16, -306, P('#ff6a5a', 9)); c.drawLine(16, -338, -16, -306, P('#ff6a5a', 9))
def flame(c, x, y, k, t):
    with at(c, x, y, k):
        w = 14 * math.sin(t * 9)
        for s, col in ((1, '#ff7a2a'), (.62, '#ffd23f')): p = path(('M', 0, 0), ('C', -70 * s, 0, -66 * s, -80 * s, -20 * s + w * .4, -120 * s), ('Q', -10 * s, -90 * s, 6 * s + w, -170 * s), ('C', 40 * s, -110 * s, 78 * s, -40 * s, 0, 0), close=True); shape(c, p, col, 9 if s == 1 else 0)
def knob(c, x, y, k, v, t):
    with at(c, x, y, k):
        for i in range(11): a = math.radians(-220 + i * 26); on = i / 10 <= v; c.drawLine(math.cos(a) * 190, math.sin(a) * 190, math.cos(a) * 224, math.sin(a) * 224, P(INK, 26)); c.drawLine(math.cos(a) * 190, math.sin(a) * 190, math.cos(a) * 224, math.sin(a) * 224, P(mix('#5ad8a0', '#ff4a4a', i / 10) if on else '#5a5a80', 13))
        shape(c, ell(0, 0, 150), '#e8ecf4', 11, sh=ell(50, 60, 140, 120)); shape(c, ell(0, 0, 104), '#c4cce0', 6, sh=ell(-20, -30, 90, 80), shade='#dfe6f4'); a = math.radians(-220 + v * 260); c.drawLine(math.cos(a) * 50, math.sin(a) * 50, math.cos(a) * 128, math.sin(a) * 128, P('#e0483a', 20))
def clockface(c, x, y, k, h, m=None, col='#fff8e6', rim='#e0483a'):
    m = (h % 1) * 60 if m is None else m
    with at(c, x, y, k):
        shape(c, ell(0, 0, 200), rim, 11, sh=ell(50, 60, 190, 170)); shape(c, ell(0, 0, 164), col, 7, sh=None)
        for i in range(12): a = i * math.pi / 6; r0 = 122 if i % 3 == 0 else 134; c.drawLine(math.sin(a) * r0, -math.cos(a) * r0, math.sin(a) * 146, -math.cos(a) * 146, P(INK, 12 if i % 3 == 0 else 6))
        a = h * math.pi / 6; c.drawLine(0, 0, math.sin(a) * 76, -math.cos(a) * 76, P(INK, 19)); a = m * math.pi / 30; c.drawLine(0, 0, math.sin(a) * 116, -math.cos(a) * 116, P(INK, 12)); c.drawCircle(0, 0, 14, P(rim))
def heart(c, x, y, k, t, col='#ff4a5a', beat=1., gl=1.):
    b = 1 + beat * (.09 * max(0, math.sin(t * 5.5)) ** 3 + .05 * max(0, math.sin(t * 5.5 - 1)) ** 3)
    with at(c, x, y, k * b):
        if gl: glow(c, 0, 0, 330, col, .55 * gl)
        shape(c, path(('M', 0, 130), ('C', -210, -10, -150, -160, -62, -140), ('Q', -18, -134, 0, -86), ('Q', 18, -134, 62, -140), ('C', 150, -160, 210, -10, 0, 130), close=True), col, 10, sh=ell(60, 70, 150, 110), hi=ell(-78, -84, 34, 20))
def pen(c, x, y, k, rot=0):
    with at(c, x, y, k, rot): shape(c, rr(-150, -34, 260, 68, 30), '#f4f8fc', 9, sh=ell(0, 40, 200, 34)); shape(c, rr(-60, -34, 80, 68, 6), '#5ab8d8', 7); shape(c, rr(108, -20, 44, 40, 8), '#cfd6dc', 8); c.drawLine(152, 0, 196, 0, P(INK, 9)); shape(c, rr(-182, -20, 36, 40, 9), '#e0483a', 8)
def stairs(c, x, y, k, t, scared=1.):
    with at(c, x, y, k):
        pts = [(-420, 0)]
        for i in range(6): pts += [(-420 + i * 130, -i * 92 - 92), (-290 + i * 130, -i * 92 - 92)]
        pts += [(360, 0)]; sh = 5 * math.sin(t * 40) * scared; c.translate(sh, 0); shape(c, poly(pts), '#c98a50', 10, sh=poly([(-420, 0), (360, -430), (360, 0)]))
        for i in range(6): shape(c, rr(-432 + i * 130, -i * 92 - 106, 150, 24, 8), '#e8b070', 7)
        e = E['scared']; d = CH['radio']
        for q in (-1, 1): eye(c, 170 + q * 58, -170, 150, e, (-.7, -.2), q, {}, '#c98a50', .3, t)
        mouth(c, 170, -84, 130, E['scared'], None, '#c98a50', {})
        for q in (-1, 1): c.drawLine(170 + q * 36, -232 , 170 + q * 88, -214, P(INK, 12))
def brain(c, x, y, k, t, fade=0., gold=0.):
    with at(c, x, y, k):
        if gold: glow(c, 0, 0, 430, '#ffd23f', .7 * gold)
        col = mix('#ff9aa8', '#7a7a9a', fade); p = skia.Path()
        for a, b, r in ((-150, -40, 110), (-80, -120, 110), (30, -140, 115), (130, -90, 110), (180, 10, 100), (110, 80, 95), (-10, 70, 110), (-130, 60, 100)): p.addCircle(a, b, r)
        p.addRect(skia.Rect(-120, -120, 130, 90)); p = skia.Simplify(p) or p; shape(c, path(('M', 40, 120), ('Q', 60, 220, 110, 250), ('L', 160, 230), ('Q', 130, 170, 140, 110), close=True), mix(col, INK, .15), 10); shape(c, p, col, 10, sh=ell(80, 130, 250, 110))
        for q in ((-200, -20, -120, -80, -60, -10), (-120, -150, -40, -80, 40, -140), (60, -60, 120, -120, 190, -50), (-90, 60, -10, 10, 60, 70), (100, 40, 160, 0, 220, 50), (-20, -60, 20, -20, 70, -20)): c.drawPath(path(('M', q[0], q[1]), ('Q', *q[2:])), P(mix(col, INK, .55), 9))
        R = random.Random(2)
        for i in range(16): a, b = R.uniform(-190, 190), R.uniform(-170, 110); on = R.random() > fade * 1.05; glow(c, a, b, 60, '#ffe88a', (.55 + .4 * math.sin(t * 3 + i)) if on else 0)
def scale(c, x, y, k, tilt, t):
    """returns pan positions"""
    with at(c, x, y, k):
        shape(c, rr(-150, -30, 300, 34, 12), '#c98a30', 9); shape(c, rr(-13, -470, 26, 446, 8), '#e8b04a', 9); a = math.radians(tilt); L_ = 330; ax, ay = -math.cos(a) * L_, -math.sin(a) * L_ - 460; bx, by = math.cos(a) * L_, math.sin(a) * L_ - 460; c.drawLine(ax, ay, bx, by, P(INK, 34)); c.drawLine(ax, ay, bx, by, P('#ffcf5a', 16)); shape(c, ell(0, -460, 30), '#ffcf5a', 9)
        for px, py in ((ax, ay), (bx, by)):
            for q in (-1, 1): c.drawLine(px, py, px + q * 120, py + 190, P(INK, 7))
            shape(c, path(('M', px - 145, py + 188), ('Q', px, py + 290, px + 145, py + 188), close=True), '#ffcf5a', 9, sh=ell(px + 50, py + 230, 110, 40), shade='#d8922a')
    return (x + ax * k, y + (ay + 188) * k), (x + bx * k, y + (by + 188) * k)
def miniface(c, x, y, r, i, t, emo='neutral', lit=0., dim=0.):
    d = CH['x%d' % (i % 24)]; 
    if lit: glow(c, x, y, r * 2.7, '#ffd23f', lit)
    with at(c, x, y + 3 * math.sin(t * 1.5 + i), 1, a=1 - dim): shape(c, rr(-r * .8, r * .7, r * 1.6, r * 1.6, r * .5), d['top'], r * .09); head(c, d, r, E[emo], t, math.sin(i * 2.1) * .4, None or (math.sin(t * .6 + i), 0), None, (i * 37 % 97) / 97, r * .08)
def skyline(c, kind, w, h, t):
    R = random.Random(kind); c.drawRect(skia.Rect(0, 0, w, h), skia.Paint(Shader=lin(0, 0, 0, h, ['#141a52', '#5a3a8a', '#e8708a'], [0, .6, 1])))
    for i in range(40): c.drawCircle(R.uniform(0, w), R.uniform(0, h * .5), R.uniform(1, 3), P('#ffffff', a=.7))
    c.drawCircle(w * .78, h * .16, 40, P('#fff2c8')); col = '#1c1a4a'
    for i in range(16):
        bw = R.uniform(50, 100); bh = R.uniform(.1, .32) * h * (1.5 if kind == 2 else 1 if kind else .75); x = i / 15 * w - bw / 2; c.drawRect(skia.Rect(x, h - bh, x + bw, h), P(mix(col, '#3a2a6a', R.random())))
        for a in range(int(bw / 18)):
            for b in range(int(bh / 26)):
                if R.random() < .35: c.drawRect(skia.Rect(x + 6 + a * 18, h - bh + 8 + b * 26, x + 14 + a * 18, h - bh + 20 + b * 26), P('#ffd36a'))
    if kind == 0:  # iron tower
        x, b = w * .4, h; top = h * .3; p = path(('M', x - 110, b), ('Q', x - 26, b - 230, x - 6, top), ('L', x + 6, top), ('Q', x + 26, b - 230, x + 110, b), ('L', x + 64, b), ('Q', x, b - 130, x - 64, b), close=True); c.drawPath(p, P('#e8a04a', 8)); c.drawPath(p, P('#5a3a5a')); 
        for yy, ww in ((b - 150, 62), (b - 290, 32)): c.drawRect(skia.Rect(x - ww, yy, x + ww, yy + 14), P('#e8a04a'))
        glow(c, x, top, 120, '#ffe08a', .8)
    elif kind == 1:  # pagoda + mount
        c.drawPath(poly([(w * .1, h * .72), (w * .5, h * .34), (w * .95, h * .72)]), P('#6a6ab0')); c.drawPath(poly([(w * .37, h * .465), (w * .5, h * .34), (w * .64, h * .465), (w * .55, h * .44), (w * .49, h * .48), (w * .43, h * .44)]), P('#f4f0ff'))
        for i in range(4): y = h - 60 - i * 76; ww = 130 - i * 22; c.drawRect(skia.Rect(w * .5 - ww * .6, y - 40, w * .5 + ww * .6, y + 40), P('#e8705a')); c.drawPath(path(('M', w * .5 - ww * 1.15, y - 30), ('Q', w * .5 - ww * .5, y - 50, w * .5, y - 86), ('Q', w * .5 + ww * .5, y - 50, w * .5 + ww * 1.15, y - 30), close=True), P('#2a1f45'))
    else:  # bridge
        x = w * .5; c.drawLine(0, h - 110, w, h - 110, P('#e8a04a', 14)); c.drawLine(x - 70, h - 40, x + 50, h * .4, P('#f0e0d0', 16)); c.drawLine(x + 70, h - 40, x - 50, h * .4, P('#f0e0d0', 16))
        for i in range(9):
            for q in (-1, 1): c.drawLine(x - q * 50 + q * 0, h * .4 + i * 22, x + q * (60 + i * 32), h - 112, P('#ffe08a', 3, .8))
def bigphone(c, x, y, k, t, ring=1.):
    with at(c, x, y, k, math.sin(t * 46) * 5 * ring * (1 if (t * .8) % 1 < .6 else 0)):
        shape(c, rr(-72, -150, 144, 292, 26), '#2a2f48', 10); shape(c, rr(-58, -128, 116, 240, 14), '#8ad4ff', 0, sh=poly([(-58, 112), (58, -40), (58, 112)]), shade='#5aa8e8'); shape(c, ell(0, -40, 36), '#ffffff', 0); miniicon(c, 0, -40, 24); shape(c, ell(-30, 72, 20), '#ff5a5a', 0); shape(c, ell(30, 72, 20), '#4ad88a', 0); glow(c, 0, 0, 300, '#8ad4ff', .4)
def miniicon(c, x, y, r): c.drawCircle(x, y - r * .35, r * .45, P('#8a93b0')); c.drawPath(path(('M', x - r * .8, y + r * .9), ('Q', x, y - r * .3, x + r * .8, y + r * .9), close=True), P('#8a93b0'))
def monitorline(c, x, y, w, t, flat=0., col='#4affa0'):
    pts = []
    for i in range(140): u = i / 139; ph = (u * 3.2 - t * .9) % 1; v = 0; v += -120 * math.exp(-((ph - .5) / .018) ** 2) + 46 * math.exp(-((ph - .54) / .02) ** 2) - 18 * math.exp(-((ph - .3) / .05) ** 2); pts.append((x + u * w, y + v * (1 - flat)))
    c.drawPath(poly(pts, False), P(col, 26, .22)); c.drawPath(poly(pts, False), P(col, 9))
def cherry(c, x, y, k, rot=0):
    with at(c, x, y, k, rot): c.drawPath(path(('M', -30, 0), ('Q', -10, -70, 20, -100), ('Q', 30, -60, 40, 8)), P(INK, 13)); c.drawPath(path(('M', -30, 0), ('Q', -10, -70, 20, -100), ('Q', 30, -60, 40, 8)), P('#5a9a4a', 6)); shape(c, ell(-32, 20, 30), '#e0203a', 7, sh=ell(-20, 34, 28, 24)); shape(c, ell(42, 30, 30), '#e0203a', 7, sh=ell(54, 44, 28, 24)); c.drawCircle(-42, 10, 7, P('#ffffff', a=.9)); c.drawCircle(32, 20, 7, P('#ffffff', a=.9))
def photo(c, x, y, k, whos, t, fade=0., rot=0):
    """framed photograph of characters"""
    with at(c, x, y, k, rot):
        shape(c, rr(-250, -190, 500, 380, 10), '#a8683c', 11, sh=ell(100, 190, 300, 80)); b = rr(-214, -154, 428, 308, 4); shape(c, b, '#ffe8c0', 7); c.save(); c.clipPath(b, skia.ClipOp.kIntersect, True); c.drawRect(skia.Rect(-214, -154, 214, 154), skia.Paint(Shader=lin(0, -154, 0, 154, ['#9ad8f8', '#ffe8c0']))); c.drawPath(ell(0, 220, 420, 130), P('#8ac85a')); n = len(whos)
        for i, (w, e) in enumerate(whos): q = CH[w]['size']; char(c, w, (i - (n - 1) / 2) * (190 if n < 3 else 142), (0 if q > .9 else 40) + headh(w) * .62, .62, 'idle', e, t * .2, f=.25 - .5 * (i > 0), shadow=False)
        if fade: c.drawRect(skia.Rect(-214, -154, 214, 154), P('#f4ecdc', a=fade))
        c.restore(); c.drawPath(b, P(INK, 7))
def blanket(c, x, y, w, h, col, t, ow=9):
    br = 5 * math.sin(t * 1.9); shape(c, path(('M', x - w / 2, y + 40), ('C', x - w * .42, y - 26 - br, x - w * .2, y - 34 - br, x, y - 30 - br), ('C', x + w * .2, y - 34 - br, x + w * .42, y - 26 - br, x + w / 2, y + 40), ('L', x + w * .56, y + h), ('L', x - w * .56, y + h), close=True), col, ow, sh=path(('M', x + w * .2, y - 60), ('Q', x + w * .3, y + h * .5, x + w * .22, y + h), ('L', x + w, y + h), ('L', x + w, y - 60), close=True)); shape(c, path(('M', x - w / 2 - 8, y + 42), ('C', x - w * .42, y - 32 - br, x + w * .42, y - 32 - br, x + w / 2 + 8, y + 42), ('L', x + w / 2 + 10, y + 104), ('C', x + w * .42, y + 30 - br, x - w * .42, y + 30 - br, x - w / 2 - 10, y + 104), close=True), '#fff8ec', ow)
    for q in (-.28, .05, .33): c.drawPath(path(('M', x + q * w, y + 90), ('Q', x + q * w + 24, y + h * .5, x + q * w - 10, y + h * .9)), P(mix(col, INK, .5), 5))
def pillow(c, x, y, w, h): shape(c, path(('M', x - w / 2, y - h * .4), ('Q', x, y - h * .62, x + w / 2, y - h * .4), ('Q', x + w * .56, y, x + w / 2, y + h * .42), ('Q', x, y + h * .56, x - w / 2, y + h * .42), ('Q', x - w * .56, y, x - w / 2, y - h * .4), close=True), '#fff8ec', 9, sh=ell(x + w * .2, y + h * .4, w * .5, h * .4))
def hands(c, x, y, k, t, s1='pale', s2='olive', c1='#f6ead2', c2='#f6c84a', sq=0.):
    """close-up: two hands holding"""
    with at(c, x, y, k * (1 - .03 * sq * abs(math.sin(t * 2)))):
        limb(c, -640, 190, -360, 150, -90, 40, 150, c1, 10); limb(c, 640, 210, 380, 160, 110, 46, 120, c2, 10); a, b = SK[s1], SK[s2]
        shape(c, ell(-60, 20, 120, 88), a, 10, sh=ell(-20, 70, 120, 60)); shape(c, ell(56, 8, 92, 72), b, 10, sh=ell(80, 50, 90, 50))
        for i in range(4): shape(c, rr(-96 + i * 6, -58 + i * 36, 130 - i * 10, 36, 18), b, 8)
        shape(c, path(('M', -40, -40), ('C', 0, -120, 90, -120, 130, -50), ('C', 140, -20, 110, 0, 90, -16), ('C', 60, -60, 30, -50, 0, -4), close=True), a, 9, sh=ell(100, -20, 60, 40))
