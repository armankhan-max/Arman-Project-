"""Animals and props, drawn with the same ink line and cel light as the cast."""
import skia as sk, random
from math import *
import rig as r
from rig import P, blob, ell, rr, part, ln, pt, thick, clamp, lerp, ease, INK


class at:
    """with at(x,y,rot,scale): ..."""
    def __init__(s, x=0, y=0, a=0, z=1, zy=None): s.v = (x, y, a, z, z if zy is None else zy)
    def __enter__(s): x, y, a, z, zy = s.v; r.C.save(); r.C.translate(x, y); r.C.rotate(a); r.C.scale(z, zy)
    def __exit__(s, *e): r.C.restore()


# ---------------------------------------------------------------- animals
def goose(ext=0, beak=0, wing=0, walk=None, angry=1, down=0, sleep=0, d=1, back=0, chew=0, hat=0):
    """Gerald. origin = ground under the body, about 250 tall"""
    T = r.T; C = r.C; W = 'fbf7f2'; O = 'f59a23'; br = sin(T * 3) * 2; C.save(); C.scale(d, 1); bob = 0
    if walk is not None: bob = -abs(sin(walk * 2 * pi)) * 8
    if not sleep:
        for s in (-1, 1):
            fx, fy = s * 16, 0
            if walk is not None: ph = walk * 2 * pi + (pi if s > 0 else 0); fx, fy = 26 * cos(ph), -18 * max(0, -sin(ph))
            part(thick(P((s * 14, -44 + bob), (fx, fy - 6)), 9), O, 5, sh=False); part(P((fx - 14, fy), (fx - 4, fy - 13), (fx + 30, fy - 2), (fx + 32, fy + 3), close=True), O, 5)
    else: C.translate(0, 40)
    C.translate(0, bob)
    if wing > .15: _wing(-1, wing, darkw=True)
    # neck + head
    nx, ny = 58 + ext * 74, -238 + ext * 78 + down * 190 + br; nx += down * 34
    if sleep: nx, ny = 6, -120
    neck = P((44, -84), (84 + ext * 20, -120 + down * 40, 34 + ext * 60 + down * 60, -170 + ext * 60 + down * 150, nx - 6, ny + 8))
    b = P((-104, -120), (-70, -112, -40, -148, 8, -142 + br), (66, -138, 82, -92, 62, -58), (40, -26, -40, -26, -70, -62), (-90, -86, -112, -104, -104, -120), close=True)
    C.drawPath(neck, pt(INK, 52)); part(b, W, 6, .22); C.drawPath(neck, pt(W, 40));
    if r.SHA: q = sk.Path(neck); q.offset(-r.LX * 12, 4); C.save(); C.clipPath(thick(neck, 40), True); s = pt(r.SHC, 18); s.setBlendMode(sk.BlendMode.kMultiply); s.setAlphaf(r.SHA); C.drawPath(q, s); C.restore()
    a = 8 + ext * 6 + down * 58 + (8 * sin(T * 16) if chew else 0)
    with at(nx, ny, a):
        up = P((20, -10), (54, -12, 70, 4), (44, 8, 18, 6), close=True); lo = P((18, 4), (44, 8, 62, 8), (44, 20, 16, 14), close=True)
        with at(18, 4, 34 * beak + (9 * abs(sin(T * 14)) if chew else 0)): r.C.translate(-18, -4); part(lo, 'd97c14', 5);
        if beak > .15: part(P((24, 6), (46, 8 + 10 * beak, 58, 4 + 24 * beak), (40, 16 * beak + 8, 24, 14), close=True), 'f0707a', 3.5, sh=False)
        with at(18, 0, -14 * beak): r.C.translate(-18, 0); part(up, O, 5.5); ln(3, (46, -4), (50, -3))
        part(ell(0, -4, 31, 28), W, 6, .24)
        if sleep: ln(6, (-4, -8), (7, 0, 16, -8))
        else:
            C.drawPath(ell(9, -9, 8.5, 11), pt(INK)); C.drawPath(ell(12, -13, 3, 3.6), pt(0xFFFFFFFF))
            if angry > .1: ln(8, (-8, -21 - 6 * (1 - angry)), (22, -21 + 9 * angry))
            elif angry < -.1: ln(6, (-4, -25), (8, -30, 19, -24))
        if hat: r.straw(-2, -26, -6, .42)
    if wing > .15: _wing(1, wing)
    else:
        part(P((-84, -112), (-20, -140, 34, -108), (30, -66, -20, -58), (-50, -62, -100, -108), close=True), 'efe8ee', 5.5, .2); [ln(4, (-52 + i * 22, -84 + i * 4), (-36 + i * 22, -72 + i * 2, -22 + i * 22, -84 + i * 2)) for i in range(3)]
    C.restore()


def _wing(s, w, darkw=False):
    f = sin(r.T * 22) * 7 * w; c = 'e9e0ec' if darkw else 'fdfafc'
    with at(-6 if s > 0 else 14, -118, (-52 - f) * w * (1 if s > 0 else .8) + 20 * (1 - w)):
        n = 6; pts = [(10, 14)]; r.C.scale(-1 if s > 0 else 1, 1) if False else None
        p = P((26, 18), (-10, -26, -60, -30), *[( -96 - i * 13, -34 + i * 13, -86 - i * 6 + 14, -18 + i * 13) for i in range(5)], (-60, 46, 26, 18), close=True); part(p, c, 6, .2)
        [ln(4, (-44, -12 + i * 11), (-82 + i * 2, -14 + i * 14)) for i in range(4)]


def cow(walk=None, gallop=0, look=0, blink=0, d=1, moo=0, bell=1, sleep=0, up=0, patch=0):
    """Duchess. origin = ground, about 420 tall, faces right"""
    C = r.C; T = r.T; W = 'fff6ea'; B = '4a2f3f' if not patch else ['8a4a34', '4a2f3f', 'b9743f'][patch % 3]; C.save(); C.scale(d, 1); bob = 0; tilt = 0
    if walk is not None: bob = -abs(sin(walk * 2 * pi)) * (8 + 34 * gallop); tilt = sin(walk * 2 * pi) * 5 * gallop
    legs = [(-118, 0), (-84, .5), (88, .28), (122, .78)]
    if sleep: C.translate(0, 105)
    else:
        for i, (lx, p0) in enumerate(legs):
            fx, fy, k = lx, 0, 0
            if walk is not None:
                ph = (walk + (p0 if not gallop else p0 * .45)) * 2 * pi; fx = lx + (34 + 52 * gallop) * cos(ph); fy = -(20 + 40 * gallop) * max(0, -sin(ph))
            q = P((lx, -150 + bob), (lerp(lx, fx, .3) + (14 if lx > 0 else -14), -80 + fy * .6 + bob * .5, fx, fy - 18)); part(thick(q, 40), W if i % 2 else r.darker(W, .9), 6, .3); part(P((fx - 23, fy), (fx - 20, fy - 28), (fx + 20, fy - 28), (fx + 25, fy), close=True), '5a3b3b', 6)
    C.translate(0, bob); C.rotate(tilt)
    # tail
    sw = sin(T * 2.6) * 22; ln(15, (-160, -250), (-206, -220, -196 + sw, -130)); C.drawPath(P((-160, -250), (-206, -220, -196 + sw, -130)), pt(W, 6)); part(ell(-196 + sw, -118, 14, 24), B, 5)
    b = P((-172, -250), (-176, -312, -110, -308), (0, -292, 110, -312), (176, -316, 178, -240), (184, -132, 110, -124), (0, -104, -110, -124), (-176, -136, -172, -250), close=True); part(b, W, 7, .2)
    C.save(); C.clipPath(b, True)
    for e in [(-120, -270, 54, 44), (10, -210, 62, 48), (120, -300, 46, 34), (-60, -130, 40, 26)]: C.drawPath(blob([(e[0] + e[2] * cos(k) * (1 + .18 * sin(k * 3 + e[0])), e[1] + e[3] * sin(k)) for k in [j * .785 for j in range(8)]]), pt(B))
    r.shade(b, .2); C.restore(); C.drawPath(b, pt(INK, 7)); part(ell(-70, -120, 30, 20), 'f6a9a9', 5.5)
    # head
    with at(196, -318 + look * 10, look * 10 + 3 * sin(T * 1.7) - tilt * .6):
        for s in (-1, 1): part(P((s * 34 - 6, -46), (s * 78, -78, s * 104, -44), (s * 84, -18, s * 34, -22), close=True), W, 6); part(P((s * 22, -58), (s * 34, -96, s * 14, -108), (s * 6, -82, s * 6, -58), close=True), 'e8d3a0', 5.5)
        h = P((-54, -40), (-52, -74, 0, -74), (52, -74, 54, -40), (52, 20, 62, 52), (56, 96, 0, 96), (-56, 96, -62, 52), (-52, 20, -54, -40), close=True); part(h, W, 7, .2); C.save(); C.clipPath(h, True); C.drawPath(ell(36, -44, 38, 44), pt(B)); C.restore(); C.drawPath(h, pt(INK, 7))
        part(ell(0, 62, 64, 38 + moo * 12), 'f8b4ae', 6, .2)
        for s in (-1, 1):
            C.drawPath(ell(s * 24, 54, 8, 10), pt(INK))
            if blink or sleep: ln(7, (s * 26 - 13, -18), (s * 26, -10, s * 26 + 13, -18))
            else:
                part(ell(s * 26, -20, 16, 19), 'ffffff', 5, sh=False); C.drawPath(ell(s * 26 + 4, -15, 8, 10), pt(INK)); C.save(); C.clipPath(ell(s * 26, -20, 16, 19), True); C.drawRect(sk.Rect.MakeLTRB(s * 26 - 20, -44, s * 26 + 20, -20), pt(W if s < 0 else B)); C.restore(); ln(6, (s * 26 - 18, -20), (s * 26 + 18, -20)); [ln(4, (s * 26 + s * 14, -20), (s * 26 + s * 23, -26 - 5 * k)) for k in (0, 1)]
        if moo > .1: part(ell(0, 80, 26, 20 * moo), '4a1238', 5, sh=False)
        else: ln(5, (-22, 80), (0, 90, 22, 80))
    if bell: ln(13, (118, -232), (164, -190, 214, -214), c=0xFFD8452B);
    if bell: part(P((150, -198), (152, -222, 168, -224), (184, -222, 186, -198), (192, -190), (144, -190), close=True), 'f2bf3a', 5.5)
    C.restore()


def scarecrow(rot=0, wob=0, face=1, hit=0, empty=False, pole=True, boots=True):
    """rot: turns about the pole (1 = full turn). origin = ground"""
    C = r.C; th = rot * 2 * pi; k = cos(th); s = .22 + .78 * abs(k); bk = k < 0; wd = '9a6a3c'
    if pole: part(rr(-9, -300, 18, 300, 4), wd, 6)
    if empty: return
    with at(0, 0, wob * 6):
        L = 170 * k; st = 'e6bf62'
        part(thick(P((-L - 14 * copysign(1, L), -330), (L + 14 * copysign(1, L), -330)), 14), wd, 5)
        for q in (-1, 1):
            x = q * L; part(thick(P((q * 20 * k, -326), (x, -330 + 4 * sin(r.T * 3 + q))), 50), '8a5a9a', 6, .3); part(P((x, -350), *[(x + q * k * (26 + (i % 2) * 20), -352 + i * 9) for i in range(6)], (x, -306), close=True), st, 5)
        for q in (-1, 1): part(thick(P((q * 24 * s, -190), (q * 26 * s, -100)), 38), '4a5f8a', 6, .3); boots and part(P((q * 26 * s - 20, -78), (q * 26 * s - 22, -106), (q * 26 * s + 18, -106), (q * 26 * s + 34 * k, -92), (q * 26 * s + 36 * k, -76), close=True), '5a3524', 5.5)
        t = P((-58 * s, -345), (58 * s, -345), (62 * s, -180), (-62 * s, -180), close=True); part(t, '8a5a9a', 6, .2);
        if not bk: part(rr(8 * s, -250, 38 * s, 40, 4), 'd8a04a', 4.5); [ln(4, (-6, -335 + i * 34), (6, -335 + i * 34)) for i in range(4)]
        part(ell(0, -338, 44, 15), 'c8452e', 5.5); part(ell(0, -408, 68, 70), 'dcbd8c', 6.5, .2)
        if not bk:
            f = sin(th) * 40
            for q in (-1, 1): ln(7, (q * 24 * s + f - 8, -422), (q * 24 * s + f + 8, -406)); ln(7, (q * 24 * s + f + 8, -422), (q * 24 * s + f - 8, -406))
            ln(6, (-30 * s + f, -384), (f, -370 + face * 8, 30 * s + f, -384)); [ln(4, (f + i * 13 * s, -386 + 5 * (2 - abs(i))), (f + i * 13 * s, -371 + 5 * (2 - abs(i)))) for i in range(-2, 3)]
            part(P((f - 8, -404), (f + 8, -404), (f, -390), close=True), 'd8653a', 4)
        r.straw(0, -462, wob * 3, .86)


# ---------------------------------------------------------------- hand props (origin = grip, pointing along +x)
def spoon(L=120, w=9, c='c88a4e', bowl=1): part(thick(P((-L * .25, 0), (L * .75, 0)), w), c, 5, .3); part(ell(L * .75 + 20 * bowl, 0, 27 * bowl, 18 * bowl), c, 5.5, .25); r.C.drawPath(ell(L * .75 + 21 * bowl, 0, 17 * bowl, 10 * bowl), pt(r.darker(c, .76)))
def lid(s=1, dents=0, sx=1):
    with at(0, 0, 0, s * sx, s):
        part(ell(0, 0, 92, 92), 'b9c2cf', 7, .16); [r.C.drawPath(ell(0, 0, q, q), pt('8f99a9', 5)) for q in (72, 46)]; part(rr(-22, -9, 44, 18, 8), '8f99a9', 5)
        g = pt(0xFFFFFFFF, 9); g.setAlphaf(.7); r.C.drawArc(sk.Rect.MakeLTRB(-80, -80, 80, 80), 200, 50, False, g); random.seed(3)
        for i in range(dents): x, y = random.uniform(-55, 55), random.uniform(-55, 55); ln(5, (x - 10, y - 4), (x, y + 7, x + 11, y - 3), c='79839a')
def tomato(s=1, a=0):
    with at(0, 0, a, s): part(ell(0, 0, 25, 22), 'e8371f', 5.5, .24); [part(thick(P((0, -18), (13 * cos(q), -18 + 8 * sin(q))), 5), '4e9a3a', 0, sh=False) for q in (0, 1.2, 2, 3.1, 4.2, 5.2)]; r.C.drawPath(ell(-8 * -r.LX, -7, 6, 4), pt('ffb59a'))
def splat(s=1, c='e8371f', seed=1, ink=True):
    random.seed(seed); q = [(s * 60 * (1 + .55 * random.random() * (i % 2)) * cos(i * pi / 8), s * 60 * (1 + .55 * random.random() * (i % 2)) * sin(i * pi / 8)) for i in range(16)]; part(blob(q), c, 5 if ink else 0); [r.C.drawPath(ell(s * random.uniform(-120, 120), s * random.uniform(-110, 110), s * random.uniform(4, 13), s * random.uniform(4, 13)), pt(c)) for i in range(9)]
def cane(): part(thick(P((0, 130), (0, -20), (0, -52, -26, -50), (-46, -46, -42, -26)), 13), 'a5622f', 5.5, .3)
def broom(L=360, donuts=0): part(thick(P((-L * .35, 0), (L * .65, 0)), 12), 'c08a50', 5, .3); [donut(L * .6 - i * 34, 0, i) for i in range(int(donuts))]
def donut(x, y, i=0, s=1, a=0):
    c = ['f58fb0', '8a4a2c', 'fbe9c4', 'f2b01e'][i % 4]
    with at(x, y, a, s):
        p = sk.Path(); p.addCircle(0, 0, 33); p.addCircle(0, 0, 11); p.setFillType(sk.PathFillType.kEvenOdd); part(p, 'e0a055', 5.5, .2); q = sk.Path(); q.addPath(blob([(28 * (1 + .1 * (k % 2)) * cos(k * .628), 27 * (1 + .1 * (k % 2)) * sin(k * .628)) for k in range(10)])); q.addCircle(0, 0, 13); q.setFillType(sk.PathFillType.kEvenOdd); r.C.drawPath(q, pt(c)); random.seed(i); [ln(4, (21 * cos(k), 21 * sin(k)), (21 * cos(k) + 5, 21 * sin(k) + random.uniform(-4, 4)), c=['5ac8ff', 'ffd34a', 'ffffff', 'e8371f'][int(k) % 4]) for k in [j * .8 for j in range(8)]]
def sword(L=250, c='dfe6f2'): part(P((14, -5), (L - 16, -3), (L, 0), (L - 16, 3), (14, 5), close=True), c, 4.5, .4); part(blob([(6, -26), (26, -18), (26, 18), (6, 26), (14, 0)]), 'f2bf3a', 5); part(rr(-34, -7, 42, 14, 6), '7a3f2c', 5)
def baguette(L=230): part(P((-L * .4, 0), (-L * .38, -24, 0, -26), (L * .5, -24, L * .55, 0), (L * .5, 24, 0, 26), (-L * .38, 24, -L * .4, 0), close=True), 'd9964a', 6, .25); [ln(6, (-L * .22 + i * L * .16, -13), (-L * .15 + i * L * .16, 9), c='f6d9a0') for i in range(5)]
def apple(s=1):
    with at(0, 0, 0, s): part(P((0, -14), (26, -30, 28, 2), (22, 30, 0, 24), (-22, 30, -28, 2), (-26, -30, 0, -14), close=True), 'd8302a', 5.5); ln(5, (0, -14), (3, -30)); part(P((3, -24), (18, -38, 24, -26), (14, -18, 3, -24), close=True), '5fa83a', 4)
def tray(sx=1):
    with at(0, 0, 0, sx, 1): part(rr(-110, -78, 220, 156, 22), 'e2703a', 7, .14); r.C.drawPath(rr(-90, -60, 180, 120, 14), pt('b84f22', 5)); g = pt(0xFFFFFFFF, 9); g.setAlphaf(.35); r.C.drawLine(-60, 40, 10, -50, g)
def dodge(c='d8302a', s=1):
    with at(0, 0, r.T * 500, s): part(ell(0, 0, 34, 34), c, 6, 0, sh=False); r.C.drawArc(sk.Rect.MakeLTRB(-22, -34, 22, 34), 90, 180, False, pt(INK, 3.5)); ln(3.5, (-34, 0), (34, 0))
    r.C.drawPath(ell(10 * r.LX, -14, 9, 6), pt('ffffff', a=.7))
def snowball(s=1): part(ell(0, 0, 24 * s, 24 * s), 'f7faff', 5, .3)
def clipb(lines=0): part(rr(-46, -62, 92, 122, 8), 'b07a45', 5.5); part(rr(-37, -48, 74, 100, 4), 'fffdf4', 4, .1); part(rr(-18, -70, 36, 18, 6), 'c3c9d4', 5); [ln(3.5, (-28, -30 + i * 14), (24, -30 + i * 14), c='a9b2c4') for i in range(5)]
def notebook(): part(P((-62, -34), (0, -24), (62, -34), (62, 44), (0, 54), (-62, 44), close=True), 'fffdf4', 5.5, .1); ln(4, (0, -24), (0, 54)); [ln(3, (-52, -20 + i * 12), (-10, -13 + i * 12), c='8a96b8') for i in range(5)]; [ln(3, (10, -13 + i * 12), (50, -20 + i * 12), c='8a96b8') for i in range(4)]; ln(9, (-62, 44), (0, 54), (62, 44), c='d8453a')
def phone(): part(rr(-20, -36, 40, 72, 8), '2f2a4a', 5); r.C.drawPath(rr(-14, -28, 28, 54, 4), pt('9fe0ff'))
def letters(): [part(rr(-34 + i * 6, -22 - i * 8, 68, 44, 3), 'fffaf0', 4.5, .1) or ln(3, (-34 + i * 6, -22 - i * 8), (i * 6, 4 - i * 8), (34 + i * 6, -22 - i * 8)) for i in range(3)]
def pie(s=1):
    with at(0, 0, 0, s): part(P((-86, -10), (-64, 34), (64, 34), (86, -10), close=True), 'c9ced8', 6); part(P((-92, -10), (-80, -56, 0, -58), (80, -56, 92, -10), (0, 8, -92, -10), close=True), 'e0a050', 6, .2); [ln(5, (-50 + i * 34, -46 + abs(i - 1.5) * 4), (-40 + i * 34, -22), c='a8662a') for i in range(4)]; [part(ell(-84 + i * 24, -8, 14, 9), 'ecb566', 4, sh=False) for i in range(8)]
def lantern(on=1):
    if on: glow(0, 62, 330, 'ffc45a', .55)
    ln(6, (-24, 22), (0, -22, 24, 22)); part(rr(-24, 18, 48, 14, 4), '5a4a55', 5); part(rr(-21, 32, 42, 56, 8), 'ffe08a', 5, sh=False); r.C.drawPath(P((0, 42), (14, 62, 0, 78), (-14, 62, 0, 42), close=True), pt('ff8a1e')); part(rr(-26, 86, 52, 13, 4), '5a4a55', 5)
def carton(): part(rr(-24, -30, 48, 62, 4), 'ffffff', 5); part(P((-24, -30), (-12, -52), (12, -52), (24, -30), close=True), '5ab0e0', 5)
def steto(): ln(6, (0, 0), (20, 40, 0, 60)); part(ell(0, 64, 13, 13), 'c3c9d4', 5)


# ---------------------------------------------------------------- big props
def pot(w=230, h=170, level=0):
    """stock pot front; origin = bottom centre"""
    part(P((-w * .5, -h), (-w * .5, -16), (-w * .48, 0, -w * .4, 0), (w * .4, 0), (w * .48, 0, w * .5, -16), (w * .5, -h), close=True), '2f66a8', 7, .16)
    for s in (-1, 1): r.C.drawPath(P((s * w * .5, -h * .72), (s * w * .66, -h * .74, s * w * .62, -h * .52), (s * w * .58, -h * .46, s * w * .5, -h * .5)), pt(INK, 19)); r.C.drawPath(P((s * w * .5, -h * .72), (s * w * .66, -h * .74, s * w * .62, -h * .52), (s * w * .58, -h * .46, s * w * .5, -h * .5)), pt('2f66a8', 9))
    part(ell(0, -h, w * .5, 26), '3b78bd', 6, sh=False); r.C.drawPath(ell(0, -h + 3, w * .45, 20), pt('d8401d')); r.C.drawPath(ell(-w * .1, -h, w * .16, 5), pt('f3804e'))
def crate(): part(rr(-90, -76, 180, 76, 6), 'b9834a', 6); [ln(5, (-90, -50 + i * 25), (90, -50 + i * 25)) for i in range(2)]; ln(5, (-60, -76), (-60, 0)); ln(5, (60, -76), (60, 0))
def pumpkin(R=200, rot=0, face=0):
    """Big Linda. origin = centre"""
    C = r.C; body_ = ell(0, 0, R * 1.08, R)
    with at(0, 0, degrees(rot)):
        part(P((-16, -R * .92), (-26, -R * 1.2, 14, -R * 1.28), (34, -R * 1.22), (12, -R * 1.12, 20, -R * .92), close=True), '6f8f3a', 7)
        part(body_, 'f0821e', 9, 0, sh=False); C.save(); C.clipPath(body_, True)
        for k in (.86, .52, .18): C.drawPath(ell(0, 0, R * 1.08 * k, R * 1.02), pt('c95c10', max(6, R * .035)))
        C.restore(); C.drawPath(body_, pt(INK, 9))
        if face: ln(R * .04, (-R * .4, -R * .2), (-R * .2, -R * .05));
        part(P((30, -R * .95), (90, -R * 1.18, 150, -R * .98), (110, -R * .78, 30, -R * .95), close=True), '5f9a3a', 6)
    r.SHA and r.shade(ell(0, 0, R * 1.08, R), .3); g = pt(0xFFFFE0A0); g.setAlphaf(.5); C.save(); C.rotate(-28 * r.LX); C.drawPath(ell(R * .1 * r.LX, -R * .72, R * .3, R * .08), g); C.restore()
def bigdoor(w=210, h=330, crack=0):
    part(rr(-w / 2, -h, w, h, 6), 'a5452f', 8, .1); [ln(4, (-w / 2 + i * w / 5, -h + 6), (-w / 2 + i * w / 5, -6), c='7c2f22') for i in range(1, 5)]
    for y in (-h * .88, -h * .5, -h * .14): part(rr(-w / 2 + 6, y - 15, w - 12, 30, 4), 'f0dfbf', 5)
    part(thick(P((-w / 2 + 24, -h * .14), (w / 2 - 24, -h * .5)), 22), 'f0dfbf', 5); part(thick(P((-w / 2 + 24, -h * .5), (w / 2 - 24, -h * .88)), 22), 'f0dfbf', 5)
    if crack > 0:
        q = [(-8, -h), (14, -h * .84), (-14, -h * .68), (18, -h * .52), (-10, -h * .36), (10, -h * .2), (-4, 0)]; n = 1 + int(crack * 5.99); ln(9, *q[:n + 1]); n > 3 and (ln(7, q[2], (-60, -h * .6)), ln(7, q[3], (66, -h * .44)))
def armor_panel(): pass
def mailbox(a=0):
    with at(0, 0, a): part(rr(-9, -150, 18, 150, 3), '9a6a3c', 6); part(P((-60, -150), (-60, -196), (-58, -226, -24, -226), (40, -226), (68, -222, 68, -190), (68, -150), close=True), '5a8fc4', 6.5); part(P((-60, -150), (-60, -196), (-54, -226, -34, -226), (-10, -220, -10, -190), (-10, -150), close=True), '7fb0dc', 5.5); part(rr(30, -250, 10, 40, 2), 'd8302a', 5); part(rr(30, -252, 30, 18, 2), 'd8302a', 5)
def scale(broken=0, needle=0):
    part(rr(-80, -34, 160, 34, 10), '7f8aa0', 6.5); part(rr(-70, -46, 140, 16, 6), '4a5268', 5.5)
    with at(0, 0): part(rr(66, -300, 20, 270, 6), 'aab4c8', 6); part(ell(76, -330, 56, 56), 'fbfaf4', 7, .14); [ln(4, (76 + 46 * cos(k), -330 + 46 * sin(k)), (76 + 36 * cos(k), -330 + 36 * sin(k))) for k in [j * .5236 for j in range(12)]]
    ln(7, (76, -330), (76 + 38 * cos(-2.2 + needle), -330 + 38 * sin(-2.2 + needle)), c='d8302a')
    if broken:
        part(P(*[(76 + (12 if i % 2 else 26) * cos(i * .55), -390 - 10 * abs(sin(i)) + (12 if i % 2 else 26) * sin(i * .55)) for i in range(12)], close=True), 'ffd34a', 5)
def bench(w=420): [part(rr(-w / 2, y, w, 26, 6), 'b5723a', 6) for y in (-190, -154, -104)]; [part(rr(s * w * .38 - 9, -186, 18, 186, 4), '4a3a4a', 6) for s in (-1, 1)]
def ptable(w=760, pies=5):
    part(rr(-w / 2 + 20, -120, 22, 120, 3), '9a6a3c', 6); part(rr(w / 2 - 42, -120, 22, 120, 3), '9a6a3c', 6); part(P((-w / 2, -150), (w / 2, -150), (w / 2 + 8, -66), *[(w / 2 + 8 - (i + .5) * (w + 16) / 12, -44 if i % 2 == 0 else -66, w / 2 + 8 - (i + 1) * (w + 16) / 12, -66) for i in range(12)], close=True), 'fbf1de', 6.5, .1); [r.C.drawRect(sk.Rect.MakeXYWH(-w / 2 + i * 60 + 8, -147, 24, 78), pt('d8452b', a=.85)) for i in range(int(w / 60))]
    for i in range(pies):
        with at(-w / 2 + (i + .5) * w / pies, -176, 0, .72): pie()
def wagon(brk=0):
    part(rr(-210, -110, 420, 46, 6), 'a5622f', 7); part(thick(P((210, -90), (330, -60)), 16), 'a5622f', 6); [part(thick(P((s * 180, -108), (s * 205, -170)), 18), 'a5622f', 6) for s in (-1, 1)]
    for s in (-1, 1):
        with at(s * 130, -52, (s < 0) * brk * -34 + r.T * 0): r.C.drawPath(ell(0, 0, 50, 50), pt(INK, 24)); r.C.drawPath(ell(0, 0, 50, 50), pt('7a4a2c', 12)); [ln(8, (0, 0), (48 * cos(k), 48 * sin(k)), c='7a4a2c') for k in [j * .785 for j in range(8)]]; part(ell(0, 0, 13, 13), 'f2bf3a', 5); (s < 0 and brk > .1) and ln(9, (-20, -46), (-4, -14), (-22, 8), (6, 48))
def armchair(back=True):
    if back: part(P((-120, 0), (-128, -250), (-120, -330, 0, -330), (120, -330, 128, -250), (120, 0), close=True), '4f7a5a', 7, .12); [ln(4, (-60 + i * 60, -260), (-56 + i * 56, -200), c='3a5c44') for i in range(3)]
    else: part(rr(-112, -112, 224, 70, 22), '5f8f6a', 7); [part(rr(s * 128 - 36, -170, 72, 170, 28), '4f7a5a', 7, .2) for s in (-1, 1)]; part(rr(-110, -56, 220, 52, 12), '456b4f', 6)
def washer(sh=0, door=0): pass
def car(c='4f8fc4', win=0, d=1, roll=0):
    C = r.C; C.save(); C.scale(d, 1); part(P((-300, -60), (-310, -140, -250, -150), (-190, -160), (-150, -260, -90, -262), (70, -262), (130, -256, 170, -160), (270, -146, 300, -120), (312, -60), close=True), c, 8, .14); part(P((-160, -160), (-128, -236, -90, -238), (-14, -238), (-14, -160), close=True), 'cdeeff', 6, sh=False); gl = P((8, -160), (8, -238), (68, -238), (110, -232, 140, -160), close=True); C.drawPath(gl, pt('4a3b55')); C.drawPath(gl, pt(INK, 6)); C.restore()
    return gl
def car2(c, win, d=1):
    C = r.C; C.save(); C.scale(d, 1); gl = P((8, -160), (8, -238), (68, -238), (110, -232, 140, -160), close=True); C.save(); C.clipPath(gl, True); C.drawRect(sk.Rect.MakeLTRB(0, -160 - 80 * win, 150, -150), pt('cdeeff', a=.75)); ln(5, (0, -160 - 80 * win), (150, -160 - 80 * win)); C.restore()
    ln(5, (0, -150), (0, -66)); part(ell(296, -112, 14, 18), 'ffe9a0', 5)
    for x in (-190, 190):
        with at(x, -52, r.T * 500): part(ell(0, 0, 54, 54), '2f2a33', 7, sh=False); part(ell(0, 0, 26, 26), 'c9ced8', 5, sh=False); [ln(5, (0, 0), (22 * cos(k), 22 * sin(k))) for k in (0, 2.09, 4.19)]
    C.restore()
def plate_door(o=0): pass
def tuba(): part(ell(0, 0, 60, 74), 'f2bf3a', 7, .2); part(ell(0, 0, 26, 36), '8a5a1e', 5, sh=False); part(P((-40, -60), (-70, -170, -110, -190), (-20, -230, 60, -190), (10, -160, 6, -66), close=True), 'f2bf3a', 7, .2); part(ell(-26, -196, 84, 26), 'ffdb6a', 7, sh=False); r.C.drawPath(ell(-26, -194, 58, 15), pt('8a5a1e'))
def drum(): part(ell(0, 0, 92, 92), 'd8452b', 7, .1); part(ell(0, 0, 74, 74), 'fff6e4', 5, .12); r.C.drawPath(ell(0, 0, 30, 30), pt('f2bf3a'));
def sweater(a=0, z=1, heavy=0):
    with at(0, 0, a, z): part(P((-60, -80), (-20, -66, 20, -66, 60, -80), (130, -20), (150, 60), (108, 72), (78, 8), (74, 96), (-74, 96), (-78, 8), (-108, 72), (-150, 60), (-130, -20), close=True), 'd63a30', 7, .12); [r.C.drawPath(P((-74, y), *[(-74 + i * 14.8, y + (8 if i % 2 else -8)) for i in range(1, 11)]), pt('ffe2b0', 8)) for y in (0, 30)]; ln(4, (-74, 80), (74, 80), c='a02820')


# ---------------------------------------------------------------- FX
def glow(x, y, R, c, a=.5):
    p = sk.Paint(AntiAlias=True); v = int(c, 16); k = lambda q: sk.Color((v >> 16) & 255, (v >> 8) & 255, v & 255, int(255 * clamp(q))); p.setShader(sk.GradientShader.MakeRadial((x, y), R, [k(a), k(a * .35), k(0)], [0, .4, 1])); p.setBlendMode(sk.BlendMode.kPlus if a <= 1 else sk.BlendMode.kSrcOver); r.C.drawCircle(x, y, R, p)
def star(x, y, s=1, c='ffd34a', n=8, a=0, t=1):
    q = [((70 if i % 2 else 34) * s * cos(i * pi / n + a), (70 if i % 2 else 34) * s * sin(i * pi / n + a)) for i in range(n * 2)]
    with at(x, y, 0, r.back(t)): part(P(*q, close=True), c, 6, sh=False); r.C.drawPath(P(*[(u * .5, v * .5) for u, v in q], close=True), pt('fffbe6'))
def lines(x, y, R0, R1, n=12, w=8, c='fff6d8', a=1, ph=0): [ln(w, (x + R0 * cos(k), y + R0 * sin(k)), (x + R1 * cos(k), y + R1 * sin(k)), c=c, a=a) for k in [ph + j * 2 * pi / n for j in range(n)]]
def puff(x, y, t, s=1, n=9, c='fff4e4', seed=0):
    if t <= 0 or t >= 1: return
    random.seed(seed); e = r.outq(t)
    for i in range(n):
        a = random.uniform(pi, 2 * pi) if seed % 2 == 0 else random.uniform(0, 2 * pi); d = random.uniform(30, 150) * s * e; R = random.uniform(18, 44) * s * (1 - t) ** .6 * (.5 + e); p = ell(x + d * cos(a), y + d * sin(a) * .7, R, R); r.C.drawPath(p, pt(c, a=.95)); r.C.drawPath(p, pt('2c1143', 4.5, .8 * (1 - t)))
def speed(n=26, a=.5, c='ffffff', cx=960, cy=540, seed=0, r0=520):
    random.seed(seed + int(r.T * 25)); p = pt(c); p.setAlphaf(a)
    for i in range(n): k = random.uniform(0, 2 * pi); d = random.uniform(r0, r0 + 220); w = random.uniform(.004, .017); r.C.drawPath(P((cx + d * cos(k), cy + d * sin(k)), (cx + 1500 * cos(k - w), cy + 1500 * sin(k - w)), (cx + 1500 * cos(k + w), cy + 1500 * sin(k + w)), close=True), p)
def hspeed(n=16, a=.45, d=1, c='ffffff'):
    random.seed(int(r.T * 25)); [ln(random.uniform(3, 8), (x, y), (x + random.uniform(180, 520), y), c=c, a=a) for x, y in [(random.uniform(-100, 1900), random.uniform(60, 1020)) for i in range(n)]]
def shout(x, y, t, d=1, c='fff6d8', n=4):
    for i in range(n):
        f = (t * 2.2 + i / n) % 1; R = 90 + 560 * f; p = pt(c, 13 * (1 - f) + 2); p.setAlphaf(.85 * (1 - f)); r.C.drawArc(sk.Rect.MakeLTRB(x - R, y - R, x + R, y + R), (-34 if d > 0 else 146), 68, False, p)
def notes(x, y, t, n=5):
    for i in range(n): f = (t * .45 + i / n) % 1; X = x + 70 * sin(f * 7 + i * 2) + (i - n / 2) * 60; Y = y - 260 * f; a = min(1, (1 - f) * 2); p = ell(X, Y, 13, 10); r.C.drawPath(p, pt('2c1143', a=a)); ln(5, (X + 11, Y), (X + 11, Y - 44), (X + 27, Y - 34), a=a)
def zzz(x, y, t):
    for i in range(3): f = (t * .4 + i / 3) % 1; s = 12 + 18 * f; X, Y = x + 60 * f + 12 * sin(f * 8), y - 130 * f; q = P((X, Y), (X + s, Y), (X, Y + s), (X + s, Y + s)); r.C.drawPath(q, pt('2c1143', 13, 1 - f)); r.C.drawPath(q, pt('ffffff', 6, 1 - f))
def snow(n=90, a=.9): random.seed(5); [r.C.drawPath(ell((random.uniform(0, 2100) + 40 * sin(r.T + i) - r.T * 50) % 2100 - 60, (random.uniform(0, 1200) + r.T * random.uniform(90, 210)) % 1180 - 50, q := random.uniform(3, 9), q), pt('ffffff', a=a)) for i in range(n)]
def rain(n=120): random.seed(6); [ln(4, (X := (random.uniform(0, 2300) - r.T * 1500) % 2300 - 100, Y := (random.uniform(0, 1300) + r.T * 2300) % 1300 - 100), (X - 34, Y + 56), c='bcd4ff', a=.5) for i in range(n)]
def feathers(x, y, t, n=9, seed=2):
    random.seed(seed)
    for i in range(n):
        k = random.uniform(0, 2 * pi); d = random.uniform(80, 300) * r.outq(t * 1.2); X = x + d * cos(k) + 24 * sin(t * 6 + i); Y = y + d * sin(k) * .6 + 190 * t * t
        with at(X, Y, 60 * sin(t * 5 + i) + i * 40): part(P((-26, 0), (0, -15, 28, 0), (0, 13, -26, 0), close=True), 'ffffff', 4, sh=False); ln(3, (-32, 0), (16, 0))
def sparks(x, y, t, n=12, seed=1, c='ffd97a'):
    random.seed(seed)
    if 0 < t < 1:
        for i in range(n): k = random.uniform(0, 2 * pi); d0, d1 = 260 * r.outq(t) * random.uniform(.5, 1), 0; d1 = d0 + 46 * (1 - t); ln(7 * (1 - t) + 1, (x + d0 * cos(k), y + d0 * sin(k)), (x + d1 * cos(k), y + d1 * sin(k)), c=c)
def confetti(t, n=80): random.seed(8); [r.C.drawRect(sk.Rect.MakeXYWH((random.uniform(0, 1920) + 50 * sin(t * 2 + i)), (random.uniform(-1100, 0) + t * random.uniform(260, 480)) % 1300 - 100, 16, 10 * abs(sin(t * 5 + i)) + 2), pt(random.choice(['d8452b', 'ffd34a', '3a8f9b', 'fbf1de', 'f58fb0']))) for i in range(n)]
