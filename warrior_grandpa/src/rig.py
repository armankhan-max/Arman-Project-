"""Vector character rig: round-headed cartoon cast with sphere-mapped faces, IK limbs, two-tone cel light."""
import skia as sk, random
from math import *

INK = 0xFF2C1143
C = None                       # current canvas
LX, LY, SHA, RIM = 1, -1, 0, 0  # light dir (local), shadow amount 0..1, rim amount
SHC = 0xFFC9A6CB               # multiply colour of the cel shadow
T = 0.0                        # global time (idle motion)


def setc(c):
    global C; C = c


def light(lx=1, amt=0, shc=0xFFC9A6CB, rim=0, ly=-1):
    global LX, SHA, SHC, RIM, LY; LX, SHA, SHC, RIM, LY = lx, amt, shc, rim, ly


def hx(c, a=1.0):
    if isinstance(c, int): return c
    return (int(a * 255) << 24) | int(c, 16)


def pt(c, w=0, a=1.0, cap=True):
    p = sk.Paint(AntiAlias=True, Color=hx(c, a))
    if w:
        p.setStyle(sk.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeJoin(sk.Paint.kRound_Join)
        if cap: p.setStrokeCap(sk.Paint.kRound_Cap)
    return p


def lerp(a, b, t): return a + (b - a) * t
def clamp(x, a=0, b=1): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def back(t, s=1.5): t = clamp(t) - 1; return 1 + t * t * ((s + 1) * t + s)
def outq(t): t = clamp(t); return 1 - (1 - t) ** 3


def P(*pts, close=False):
    p = sk.Path(); p.moveTo(*pts[0])
    for q in pts[1:]:
        if len(q) == 2: p.lineTo(*q)
        elif len(q) == 4: p.quadTo(*q)
        else: p.cubicTo(*q)
    if close: p.close()
    return p


def blob(pts, k=.5, close=True):
    """smooth closed curve through points"""
    n = len(pts); p = sk.Path(); m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    if close:
        p.moveTo(*m(pts[-1], pts[0]))
        for i in range(n): p.quadTo(*pts[i], *m(pts[i], pts[(i + 1) % n]))
        p.close()
    else:
        p.moveTo(*pts[0])
        for i in range(1, n - 1): p.quadTo(*pts[i], *(m(pts[i], pts[i + 1]) if i < n - 2 else pts[i + 1]))
    return p


def ell(x, y, a, b):
    p = sk.Path(); p.addOval(sk.Rect.MakeLTRB(x - a, y - b, x + a, y + b)); return p


def rr(x, y, w, h, r):
    p = sk.Path(); p.addRRect(sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(x, y, w, h), r, r)); return p


def thick(path, w):
    d = sk.Path(); pt(INK, w).getFillPath(path, d); return d


def shade(p, amt=.2, flat=False):
    """cel shadow on the side away from the light, thin rim on the lit side"""
    if SHA <= 0 and RIM <= 0: return
    b = p.getBounds(); o = min(min(b.width(), b.height()) * amt, 26)
    C.save(); C.clipPath(p, True)
    if SHA > 0:
        q = sk.Path(p); q.offset(LX * o, LY * o * .45); C.save(); C.clipPath(q, sk.ClipOp.kDifference, True)
        s = pt(SHC, a=1); s.setBlendMode(sk.BlendMode.kMultiply); s.setAlphaf(SHA); C.drawPaint(s); C.restore()
    if RIM > 0:
        q = sk.Path(p); q.offset(-LX * 7, 4); C.clipPath(q, sk.ClipOp.kDifference, True); C.drawPaint(pt(0xFFFFF4D6, a=1) if False else _rim())
    C.restore()


def _rim():
    p = sk.Paint(Color=0xFFFFF0CC); p.setAlphaf(.55 * RIM); return p


def part(p, c, w=6, amt=.2, sh=True):
    if c is not None: C.drawPath(p, pt(c) if not isinstance(c, sk.Paint) else c)
    if sh and c is not None: shade(p, amt)
    if w: C.drawPath(p, pt(INK, w))


def ln(w, *pts, c=INK, a=1.0): C.drawPath(P(*pts), pt(c, w) if a == 1 else pt('%06x' % (hx(c) & 0xFFFFFF), w, a))


def darker(c, k=.8):
    v = int(c, 16); return '%02x%02x%02x' % tuple(int(((v >> s) & 255) * k) for s in (16, 8, 0))


def lighter(c, k=.25):
    v = int(c, 16); return '%02x%02x%02x' % tuple(int(((v >> s) & 255) + (255 - ((v >> s) & 255)) * k) for s in (16, 8, 0))


# ================================================================= moods (all numeric, so expressions morph)
#        eo eye-open, lid flat upper lid, sq lower squint, big eye scale, arc happy-arc, ba brow angle(+angry), bh brow height,
#        mc mouth curve, mw width, mo base open, te teeth, bl blush, tear, sweat, vein, fur(row)
Z = dict(eo=1, lid=.12, sq=0, big=1, arc=0, ba=0, bh=0, mc=.35, mw=1, mo=0, te=0, bl=0, tear=0, sweat=0, vein=0, fur=0, skew=0)
def M(**k): d = dict(Z); d.update(k); return d
MOODS = {
    'neutral': M(), 'smile': M(mc=.8, bh=.15, bl=.2), 'happy': M(arc=1, mc=1.1, mw=1.15, mo=.35, te=.6, bh=.4, bl=.7), 'grin': M(sq=.35, mc=1.2, mw=1.35, mo=.45, te=1, bh=.3, bl=.35),
    'dry': M(lid=.5, mc=0, mw=.9, bh=-.15), 'smug': M(lid=.42, mc=.7, mw=1, bh=.05, skew=.6), 'bored': M(lid=.6, mc=-.25, mw=.8, bh=-.1),
    'angry': M(lid=.25, ba=1, bh=-.55, mc=-.7, mw=.95, fur=1, sq=.25), 'shout': M(ba=1.0, bh=-.35, sq=.3, lid=.15, mc=.1, mw=1.35, mo=.9, te=1, fur=1, vein=.7), 'scream': M(eo=.0, arc=-1, ba=.75, bh=-.2, mc=.1, mw=1.5, mo=1.25, te=1, fur=1, vein=1),
    'wow': M(big=1.22, lid=0, bh=1.0, mc=0, mw=.6, mo=.6), 'shock': M(big=1.35, lid=0, bh=1.2, ba=-.4, mc=-.2, mw=.9, mo=.8, sweat=1), 'scared': M(big=1.2, lid=0, bh=.9, ba=-.95, mc=-.8, mw=1.0, mo=.3, te=1, sweat=1),
    'worry': M(big=1.05, lid=.08, ba=-.85, bh=.5, mc=-.45, mw=.75), 'sad': M(lid=.3, ba=-1.05, bh=.35, mc=-.9, mw=.8, tear=.3), 'cry': M(eo=0, arc=.0, ba=-1.1, bh=.3, mc=-.9, mw=1.1, mo=.5, tear=1),
    'closed': M(eo=0, arc=.0, mc=.25), 'sleep': M(eo=0, arc=.0, mc=.0, mw=.6, mo=.25), 'pain': M(eo=0, arc=-1, ba=.5, bh=-.2, mc=-.7, mw=1.1, mo=.3, te=1, sweat=.6), 'strain': M(eo=.55, ba=.95, bh=-.55, sq=.45, lid=.3, mc=-.35, mw=1.25, mo=.35, te=1, sweat=1, fur=1, vein=.6),
    'determined': M(ba=.75, bh=-.45, lid=.24, sq=.15, mc=-.15, mw=.85, fur=.5), 'serious': M(ba=.35, bh=-.35, lid=.3, mc=-.12, mw=.8), 'soft': M(lid=.3, ba=-.4, bh=.25, mc=.55, mw=.85, bl=.3), 'proud': M(eo=0, arc=.8, ba=-.15, bh=.35, mc=.85, mw=1, bl=.4), 'touched': M(lid=.18, ba=-.75, bh=.5, mc=.45, mw=.8, tear=.5, big=1.08, bl=.3),
    'think': M(lid=.35, ba=.15, bh=.2, mc=-.1, mw=.55, skew=1), 'yawn': M(eo=0, arc=0, bh=.5, ba=-.3, mc=0, mw=.7, mo=1.1), 'laugh': M(arc=1, eo=.2, mc=1.0, mw=1.35, mo=.8, te=1, bh=.5, bl=.6)}

# ================================================================= cast
def HL(*kv): return kv     # hairline: (longitude, latitude) knots
SKIN = 'fff1dd'
CAST = {
    'gramps': dict(skin='fbe6cf', hair='f1edf2', top='6f8f4e', top2='f4e3c0', legs='6b5346', shoe='5a3524', T=165, L=135, A=88, W=150, H=128, cost='cardi', brow='f1edf2', browW=15, glasses=1, beard=1, bald=1, line=HL((-180, -48), (-120, -34), (-100, 0), (-88, 26), (-70, 60), (70, 60), (88, 26), (100, 0), (120, -34), (180, -48)), nose='f2b49a', prof=1),
    'baby': dict(skin=SKIN, hair='5b2a26', top='fff6e6', legs='fff6e6', shoe='fff6e6', T=80, L=30, A=40, W=100, H=100, cost='plain', brow='5b2a26', browW=8, line=HL((-180, 40), (-60, 64), (0, 74), (60, 64), (180, 40)), tuft='curl'),
    'kid3': dict(skin=SKIN, hair='5b2a26', top='ffc53a', top2='3f74b8', legs='3f74b8', shoe='d8452b', T=98, L=62, A=41, W=112, H=112, cost='overall', brow='5b2a26', browW=11, line='messy', tuft='messy'),
    'kid6': dict(skin=SKIN, hair='5b2a26', top='d63a30', top2='ffe2b0', legs='3a5a94', shoe='f3ead8', T=115, L=88, A=50, W=118, H=108, cost='knit', brow='5b2a26', browW=12, line='messy', tuft='messy'),
    'kid9': dict(skin=SKIN, hair='5b2a26', top='d63a30', top2='ffe2b0', legs='3a5a94', shoe='f3ead8', T=128, L=108, A=60, W=122, H=108, cost='knit', brow='5b2a26', browW=12, line='messy', tuft='messy'),
    'teen': dict(skin=SKIN, hair='5b2a26', top='d63a30', top2='ffe2b0', legs='34507f', shoe='f3ead8', T=158, L=150, A=88, W=138, H=112, cost='knit', brow='5b2a26', browW=13, line='messy', tuft='messy'),
    'mail': dict(skin='f7d9bb', hair='3a2a3a', top='4b8fd0', top2='2f5f9a', legs='2f4a74', shoe='2f2a33', T=175, L=165, A=92, W=150, H=125, cost='shirt', brow='3a2a3a', browW=13, line='short', cap='2f5f9a', stache='3a2a3a'),
    'coach': dict(skin='e8b48c', hair='3b2430', top='2a62b8', top2='ffffff', legs='2a62b8', shoe='f3ead8', T=185, L=160, A=95, W=176, H=138, cost='track', brow='3b2430', browW=17, line='short', cap='d8452b', stache='3b2430'),
    'mom': dict(skin=SKIN, hair='a8432a', top='1f9a8c', top2='fff1d6', legs='3f3f6b', shoe='c8553a', T=158, L=165, A=88, W=122, H=108, cost='blouse', brow='8a3524', browW=9, line='part', long=1, lash=1),
    'nurse': dict(skin='c98b62', hair='2f1b2b', top='7cc4e0', top2='ffffff', legs='7cc4e0', shoe='ffffff', T=158, L=165, A=88, W=124, H=108, cost='scrubs', brow='2f1b2b', browW=9, line='part', bun=1, lash=1, ncap=1),
    'nora': dict(skin='a9693f', hair='2b1626', top='f2b01e', top2='f6ead2', legs='2f7f78', shoe='7a3f8f', T=150, L=148, A=84, W=124, H=108, cost='jacket', brow='2b1626', browW=10, line='part', puffs=1, lash=1),
    'champ': dict(skin='ffe6cf', hair='f0c65a', top='fbfaf4', top2='c9ccd8', legs='fbfaf4', shoe='d5d8de', T=170, L=170, A=92, W=136, H=112, cost='fence', brow='c99a3a', browW=10, line='swoop', tuft='swoop'),
    'dorothy': dict(skin='fbe0cc', hair='c9b8e0', top='8f4a9a', top2='fff1d6', legs='5f3a6b', shoe='4b2f25', T=150, L=125, A=80, W=146, H=150, cost='apron', brow='9a86b8', browW=9, line='part', curls=1, lash=1, glasses=2),
    'pip': dict(skin='ffe9d2', hair='f0a030', top='ff8fa8', top2='ffffff', legs='ffe9d2', shoe='c83a5a', T=95, L=62, A=41, W=104, H=130, cost='dress', brow='c97a1e', browW=8, line='part', pig=1, lash=1),
    'driver': dict(skin='f3cda8', hair='6b6470', top='7a7f8f', top2='ffffff', legs='4b4f5f', shoe='2f2a33', T=175, L=165, A=92, W=150, H=125, cost='shirt', brow='6b6470', browW=13, line='short', glasses=3),
}
_r = random.Random(11)
for i in range(14):
    CAST[f'c{i}'] = dict(skin=['fff1dd', 'e8b48c', 'a9693f', 'fbe0cc', '7f4a30'][i % 5], hair=['3b2430', 'a8432a', 'f0c65a', '6b4128', 'c9c2cc', '2b1626', 'd9822b'][i * 3 % 7], top=['d8902b', '2a8f8c', 'b8466a', '5a6fb8', '6f8f4e', 'e0693a', '8f5a9a', 'e8c04a'][i * 5 % 8], top2='fff1d6', legs=['3f3f6b', '5a4a42', '2f5f6a'][i % 3], shoe='3b2a2a', T=[160, 110, 150][i % 3], L=[160, 90, 150][i % 3], A=[90, 60, 85][i % 3], W=136, H=118, cost=['shirt', 'knit', 'jacket'][i % 3], brow='3b2430', browW=10, line=['short', 'messy', 'part'][i % 3], tuft=['', 'messy', ''][i % 3], long=int(i % 6 == 2), bun=int(i % 6 == 5), lash=int(i % 3 == 2), stache='3b2430' if i % 9 == 0 else None)


def dress(name, **k):
    d = dict(CAST[name]); d.update(k); return d


def hairline(kind, lon):
    a = abs(lon)
    if kind == 'messy':
        if a < 72:
            z = (lon + 72) / 16.0; f = z - floor(z); tooth = (1 - abs(f - .62) / .62 if f < .62 else (1 - (f - .62) / .38)); return 44 - 20 * tooth + 6 * sin(z * 2.1) - a * .12
        if a < 96: return lerp(26, -22, (a - 72) / 24)
        return -30 - 8 * sin(lon * .16)
    if kind == 'short': return 40 if a < 62 else lerp(40, -8, (a - 62) / 22) if a < 84 else -14
    if kind == 'swoop': return 30 + 22 * sin((lon + 60) * .026) if a < 72 else lerp(38, -20, (a - 72) / 20) if a < 92 else -26
    if kind == 'part': return 58 - (abs(lon - 14) / 62) ** 1.6 * 40 if a < 78 else -34 if a > 96 else lerp(10, -34, (a - 78) / 18)
    ks = kind
    for (l0, h0), (l1, h1) in zip(ks, ks[1:]):
        if l0 <= lon <= l1: return lerp(h0, h1, (lon - l0) / (l1 - l0 + 1e-6))
    return ks[-1][1]


class Head:
    """R=100 sphere at origin; yaw/pitch in degrees; proj -> x,y,foreshortening"""
    def __init__(s, yaw, pitch): s.y, s.p = yaw, pitch
    def pr(s, lon, lat, r=100):
        a, b = radians(lon), radians(lat); x, y, z = cos(b) * sin(a), sin(b), cos(b) * cos(a)
        p = radians(s.p); y, z = y * cos(p) + z * sin(p), z * cos(p) - y * sin(p)
        w = radians(s.y); x, z = x * cos(w) + z * sin(w), z * cos(w) - x * sin(w)
        return x * r, -y * r, z
    def line(s, f, n=60):
        """curve lat=f(lon) seen from the front, left to right"""
        out = []
        for i in range(n + 1):
            ph = -90 + 180 * i / n; lon = (ph - s.y + 180) % 360 - 180; la = f(lon); out.append(s.scr(ph, la))
        return out
    def scr(s, ph, la):
        la = clamp(la + s.p * cos(radians(ph)), -88, 88); return 100 * sin(radians(ph)) * cos(radians(la)) if abs(ph) < 89.9 else copysign(100 * cos(radians(la)), ph), -100 * sin(radians(la))


def cap_path(h, f, top=True):
    q = h.line(f); p = sk.Path(); p.moveTo(*q[0]); [p.lineTo(*v) for v in q[1:]]
    a0, a1 = atan2(q[-1][1], q[-1][0]), atan2(q[0][1], q[0][0]); n = 28
    if top:
        if a1 > 0: a1 -= 2 * pi
        if a0 > pi / 2: a0 -= 2 * pi
        [p.lineTo(100.5 * cos(lerp(a0, a1, i / n)), 100.5 * sin(lerp(a0, a1, i / n))) for i in range(n + 1)]
    else:
        if a1 < 0: a1 += 2 * pi
        [p.lineTo(100.5 * cos(lerp(a0, a1, i / n)), 100.5 * sin(lerp(a0, a1, i / n))) for i in range(n + 1)]
    p.close(); return p


def tufts(h, D):
    """hair that breaks the silhouette, drawn behind the head"""
    hc = D['hair']; k = D.get('tuft')
    def spike(lon, lat, L, w, bend=0):
        x, y, z = h.pr(lon, lat); r = hypot(x, y) or 1; ux, uy = x / r, y / r; px, py = -uy, ux
        if r < 45: ux, uy, px, py = 0, -1, 1, 0
        sw = sin(T * 2.2 + lon) * 2; bx, by = x * .86, y * .86
        part(P((bx - px * w, by - py * w), (bx + ux * L * .7 - px * w * .9, by + uy * L * .7 - py * w * .9, x + ux * L + px * (bend + sw), y + uy * L + py * (bend + sw)), (bx + ux * L * .55 + px * w * .7, by + uy * L * .55 + py * w * .7, bx + px * w, by + py * w), close=True), hc, 6)
    if k == 'messy':
        for a in [(-95, 48, 34, 24, -20), (100, 46, 32, 24, 22), (-60, 74, 40, 26, -26), (70, 72, 38, 26, 28), (-10, 82, 46, 24, 16), (160, 70, 34, 26, -20)]: spike(*a)
    if k == 'curl': spike(0, 88, 34, 9, 22)
    if k == 'swoop': spike(-30, 78, 34, 34, 34); spike(30, 80, 30, 30, 34); spike(90, 60, 24, 26, 16)
    if D.get('bald'):
        for s in (-1, 1):
            x, y, z = h.pr(s * 100, 14);
            if abs(x) > 30: part(blob([(x * .75, y - 46), (x * 1.18, y - 44), (x * 1.42, y - 10), (x * 1.34, y + 26), (x * 1.08, y + 50), (x * .7, y + 40)]), hc, 6)
    if D.get('curls'):
        for i in range(11):
            a = radians(198 + i * 14.4); part(ell(98 * cos(a), 98 * sin(a) + 4, 34, 34), hc, 6)
        for s in (-1, 1): part(ell(s * 98, 34, 30, 32), hc, 6)
    if D.get('bun'): x, y, z = h.pr(180, 62); part(ell(x * 1.1, y - 34, 42, 40), hc, 6)
    if D.get('puffs'):
        for s in (-1, 1):
            x, y, z = h.pr(s * 78, 58); x, y = x * 1.45, y * 1.28; part(blob([(x + 47 * cos(j * .785 + .2) * (1.12 if j % 2 else .96), y + 45 * sin(j * .785 + .2) * (1.12 if j % 2 else .96)) for j in range(8)]), hc, 6)
            ln(10, (x * .74 - 12, y * .82), (x * .74 + 12, y * .82), c=0xFFE2503A)
    if D.get('pig'):
        for s in (-1, 1):
            x, y, z = h.pr(s * 95, 8); sw = sin(T * 2.6 + s) * 6; part(P((x * .9, y - 14), (x * 1.5, y - 30, x * 1.55 + sw, y + 34), (x * 1.5 + sw, y + 70, x * 1.2 + sw, y + 84), (x * 1.1, y + 40, x * .9, y + 16), close=True), hc, 6); part(ell(x * 1.0, y - 4, 11, 13), 'ff5a7a', 5)


def eye(x, y, sx, o, D, gx, gy, side):
    """one eye. o = morph dict"""
    ink = INK; b = o['big']; eo = o['eo'] * o.get('blink', 1); arc = o['arc']; sx = max(.2, sx)
    C.save(); C.translate(x, y); C.scale(sx, 1)
    if eo < .16:
        w = 21 * b
        if arc < -.3: ln(9, (-w * side * 1.0, -12), (w * .7 * side, 0), (-w * side * 1.0, 12))          # > <
        else: k = lerp(11, -17, clamp(arc)); ln(9, (-w, -k * .1 + 2), (0, k + 2, w, -k * .1 + 2))
        if D.get('lash') and arc > -.3: ln(6, (w * side, 2), (w * side * 1.45, -5))
    elif arc > .55:
        w = 22 * b; ln(10, (-w, 7), (0, -22, w, 7))
        if D.get('lash'): ln(6, (w * side, 5), (w * side * 1.4, -4))
    else:
        rx, ry = 21 * b, 34 * b; e = ell(0, 0, rx, ry); top = -ry + 2 * ry * clamp(o['lid'] + (1 - eo) * .8); bot = ry - ry * .8 * o['sq']
        C.save(); C.clipRect(sk.Rect.MakeLTRB(-rx * 1.6, top, rx * 1.6, bot), sk.ClipOp.kIntersect, True)
        C.drawPath(e, pt(0xFF25103C)); C.save(); C.clipPath(e, True)
        C.drawPath(ell(gx * 9, ry * .62 + gy * 6, rx * .82, ry * .62), pt(0xFF5B3A8E)); C.drawPath(ell(gx * 9, ry * .86 + gy * 6, rx * .6, ry * .42), pt(0xFF8C62C0))
        C.restore(); C.drawPath(ell(-rx * .22 + gx * 8, -ry * .34 + gy * 9, rx * .42, ry * .3), pt(0xFFFFFFFF)); C.drawPath(ell(rx * .36 + gx * 7, ry * .36 + gy * 7, rx * .2, ry * .14), pt(0xFFEFE2FF)); C.restore()
        if o['lid'] + (1 - eo) * .8 > .06:
            u = clamp((top) / ry, -1, 1); w = rx * (sqrt(1 - u * u) * .9 + .32); ln(9, (-w, top + 1), (0, top - (7 if o['lid'] < .3 else 0), w, top + 1))
        else: ln(7, (-rx * .95, -ry * .55), (0, -ry * 1.42, rx * .95, -ry * .55))
        if o['sq'] > .2: w = rx * .95; ln(5, (-w, bot + 1), (0, bot - 5, w, bot + 1))
        if D.get('lash'): ln(6, (rx * .9 * side, max(top, -ry * .5)), (rx * 1.5 * side, max(top, -ry * .5) - 10)); ln(6, (rx * .95 * side, max(top, -ry * .5) + 8), (rx * 1.5 * side, max(top, -ry * .5) + 4))
    C.restore()


def mouth(x, y, sx, o, talk, wide):
    op = clamp(o['mo'] * (1 if talk < .02 else .55) + talk * (1.0 if o['mo'] < .5 else .8), 0, 1.45); w = 25 * o['mw'] * lerp(1, .72 + .55 * wide, clamp(talk * 2)); mc = o['mc']; C.save(); C.translate(x, y); C.scale(max(.35, sx), 1); C.rotate(o['skew'] * -9)
    if op < .07: ln(8, (-w, -mc * 7), (0, mc * 13, w, -mc * 7)); C.restore(); return
    h = 44 * op; up = -mc * 5 - h * .22; p = P((-w, up + 2 - mc * 3), (0, up - 4 + mc * 5, w, up + 2 - mc * 3), (w * 1.02, up + h * .9, w * .1, up + h, 0, up + h) if False else (w * 1.05, up + h * .75, w * .55, up + h, 0, up + h), (-w * .55, up + h, -w * 1.05, up + h * .75, -w, up + 2 - mc * 3), close=True)
    C.drawPath(p, pt(0xFF4A1238)); C.save(); C.clipPath(p, True)
    C.drawPath(ell(0, up + h * 1.0, w * .62, h * .36), pt(0xFFF0707A))
    if o['te'] > .2 or op > .5: C.drawRect(sk.Rect.MakeLTRB(-w * 1.2, up - 12, w * 1.2, up + min(13, h * .28)), pt(0xFFFFFFFF))
    if o['te'] > .8 and o['mc'] < 0 and op < .6: C.drawRect(sk.Rect.MakeLTRB(-w * 1.2, up - 12, w * 1.2, up + h * 1.2), pt(0xFFFFFFFF)); ln(4, (-w, up + h * .45), (w, up + h * .45)); [ln(3, (k * w * .4, up - 9), (k * w * .4, up + h)) for k in (-2, -1, 0, 1, 2)]
    C.restore(); C.drawPath(p, pt(INK, 6.5)); C.restore()


def straw(x=0, y=-70, a=0, s=1):
    C.save(); C.translate(x, y); C.rotate(a); C.scale(s, s); part(P((-64, 0), (-60, -70, 0, -74), (60, -70, 64, 0), close=True), 'eec765', 6, .16); part(P((-65, -4), (0, 14, 65, -4), (62, -24), (0, -6, -62, -24), close=True), 'b8402f', 5)
    part(P((-128, 4), (-60, -20, 0, -8), (60, -20, 128, 4), (70, 34, 0, 32), (-70, 34, -128, 4), close=True), 'f3d27a', 6, .3)
    for i in range(-5, 6): ln(2.5, (i * 20, 4 + 8 * (1 - abs(i) / 5)), (i * 22, 22 - abs(i) * 2), c='b98a35', a=.8)
    C.restore()


def head(D, yaw=0, pitch=0, o=None, talk=0, wide=.5, gx=0, gy=0, hat=0, dirt=0, hatk=(0, 0, 0)):
    o = o or MOODS['neutral']; h = Head(yaw, pitch); hc, skin = D['hair'], D['skin']; circ = ell(0, 0, 100, 100); y = ((yaw + 180) % 360) - 180
    # ears
    tufts(h, D)
    C.drawPath(circ, pt(skin))
    backv = abs(y) > 100
    # beard under features
    if D.get('beard') and not backv:
        x, yy, z = h.pr(0, -62); j = 6 * talk
        part(blob([(x - 84, -6), (x - 92, 40), (x - 66, 92 + j), (x - 30, 122 + j), (x + 4, 134 + j), (x + 38, 120 + j), (x + 72, 90 + j), (x + 90, 38), (x + 80, -6), (x + 40, 26), (x, 34), (x - 42, 26)]), hc, 6, .12)
        C.save(); C.clipPath(circ, True); C.drawPath(cap_path(h, lambda l: -14 - 22 * max(0, cos(radians(l * 1.25))) if abs(l) < 100 else -50, False), pt(hc)); C.restore()
        for i in (-2, -1, 1, 2): ln(3.5, (x + i * 24, 66 + j), (x + i * 24 + 3 * i, 84 + j, x + i * 17, 100 + j), c='c3b7cb')
    # face
    if not backv or True:
        for s in (-1, 1):
            if o['bl'] > .02 or D.get('beard'):
                X, Y, zz = h.pr(s * 44, -16)
                if zz > .1: b = pt(0xFFFF6F6F); b.setAlphaf(.34 * max(o['bl'], .35 if D.get('beard') else 0)); b.setMaskFilter(sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle, 7)); C.drawPath(ell(X, Y, 22 * zz, 13), b)
        if not backv:
            X, Y, zz = h.pr(5 if not D.get('prof') else 6, -36 if not D.get('beard') else -40)
            if zz > .05: mouth(X, Y, zz, o, talk, wide)
        for s in (-1, 1):
            X, Y, zz = h.pr(s * 24, 1)
            if zz > .12: eye(X, Y, zz ** .8, o, D, gx, gy, s)
        if D.get('prof'):
            X, Y, zz = h.pr(0, -17)
            if zz > .05: part(ell(X * 1.02, Y, 15 * max(.6, zz), 12), D['nose'], 5)
        elif not backv:
            X, Y, zz = h.pr(0, -15)
            if zz > .1: ln(4.5, (X - 3, Y - 2), (X + 4, Y + 4, X - 4, Y + 5), a=.55)
        if D.get('stache') or D.get('beard'):
            X, Y, zz = h.pr(2, -28); w = (46 if D.get('beard') else 38) * max(.35, zz); u = talk * -4
            if zz > .05: part(P((X, Y - 9 + u), (X - w * .5, Y - 20 + u, X - w, Y + 6), (X - w * .5, Y + 16, X, Y + 5 + u), (X + w * .5, Y + 16, X + w, Y + 6), (X + w * .5, Y - 20 + u, X, Y - 9 + u), close=True), D.get('stache') or hc, 5.5, .15)
        if D.get('glasses'):
            q = []; col = {1: 0xFF6B3A1E, 2: 0xFFC83A6A, 3: 0xFF2C1143}[D['glasses']]
            for s in (-1, 1):
                X, Y, zz = h.pr(s * 24, 0)
                if zz > .1:
                    e = ell(X, Y, 36 * max(.3, zz ** .8), 38); g = pt(0xFFCFEFFF); g.setAlphaf(.22 if D['glasses'] != 3 else .9); C.drawPath(e, g if D['glasses'] != 3 else pt(0xFF3A2A4A)); C.drawPath(e, pt(col, 7)); q.append((X, Y, 36 * max(.3, zz ** .8)))
                    C.save(); C.clipPath(e, True); g = pt(0xFFFFFFFF, 9); g.setAlphaf(.34); sh = ((T * 40 + 300 * 0) % 1); C.drawLine(X - 26, Y + 22, X + 10, Y - 34, g); C.restore()
            if len(q) == 2: ln(6, (q[0][0] + q[0][2], q[0][1] - 2), ((q[0][0] + q[1][0]) / 2, q[0][1] - 11, q[1][0] - q[1][2], q[1][1] - 2), c=col)
            for s, e in ((-1, q[0] if q else None), (1, q[-1] if q else None)):
                X, Y, zz = h.pr(s * 88, 8)
                if e and zz > .05 and ((s < 0) == (e[0] < X or False) or True) and abs(X - e[0]) > e[2]: ln(6, (e[0] + s * e[2], e[1] - 4), (X, Y), c=col)
    # hair
    kind = D['line']; hair = cap_path(h, (lambda l: hairline(kind, l)))
    C.save(); C.clipPath(circ, True)
    if not D.get('bald'):
        C.drawPath(hair, pt(hc)); X, Y, zz = h.pr(180, 80);
        C.save(); C.clipPath(hair, True); sd = pt(darker(hc, .74), 4)
        for i in range(-5, 6): a = radians(-90 + i * 24); C.drawPath(P((X * .9, Y * .96), (X * .5 + 60 * cos(a), Y * .5 + 50 * sin(a) + 20, 104 * cos(radians(90 + i * 17)) * -1, 10 + 30 * cos(i * .3))), sd)
        g = pt(lighter(hc, .28)); g.setAlphaf(.75); hxx = LX * 22
        for i in range(5): C.drawPath(ell(hxx - 34 + i * 17, -66 + abs(i - 2) * 2.5 + (i % 2) * 3, 12, 9), g)
        C.restore(); C.drawPath(hair, pt(INK, 5))
    else:
        # side hair of a bald head
        for s in (-1, 1):
            q = [h.pr(s * a, b) for a, b in [(76, 22), (82, 40), (104, 48), (150, 44), (170, 10), (150, -40), (112, -46), (92, -24), (80, 0)]]
            if sum(v[2] for v in q) > -2.5 or abs(y) > 60:
                vis = [(v[0], v[1]) if v[2] > 0 else ((v[0] / (hypot(v[0], v[1]) or 1) * 104, v[1] / (hypot(v[0], v[1]) or 1) * 104)) for v in q]; p = blob(vis); C.drawPath(p, pt(hc)); C.drawPath(p, pt(INK, 5))
        if abs(y) < 70:
            g = pt(0xFFFFFFFF); g.setAlphaf(.5); C.save(); C.rotate(-24 * LX); C.drawPath(ell(LX * 8, -78, 22, 7), g); C.restore()
    # cel shadow on the ball
    if SHA > 0:
        C.save(); q = ell(LX * 40, -34, 112, 112); C.clipPath(q, sk.ClipOp.kDifference, True); s = pt(SHC); s.setBlendMode(sk.BlendMode.kMultiply); s.setAlphaf(SHA); C.drawPaint(s); C.restore()
    if RIM > 0: C.save(); q = ell(-LX * 8, 5, 100, 100); C.clipPath(q, sk.ClipOp.kDifference, True); C.drawPaint(_rim()); C.restore()
    if dirt: random.seed(4); [C.drawPath(ell(random.uniform(-80, 80), random.uniform(-70, 80), random.uniform(6, 17), random.uniform(5, 14)), pt('e2371f')) for i in range(int(16 * dirt))]
    C.restore(); C.drawPath(circ, pt(INK, 7))
    # brows ride above hair
    if not backv:
        for s in (-1, 1):
            X, Y, zz = h.pr(s * 24, 27 + o['bh'] * 9)
            if zz < .12: continue
            w = 25 * max(.35, zz); a = o['ba'] * 11; bw = D['browW']; dy = o['skew'] * -7 * s
            p = P((X - w, Y + dy + (a if s > 0 else -a) * 1.0), (X, Y + dy - 9 + (-3 if o['ba'] < .5 else 4), X + w, Y + dy + (-a if s > 0 else a) * 1.0))
            if bw >= 14: C.drawPath(p, pt(INK, bw + 9)); C.drawPath(p, pt(D['brow'], bw))
            else: C.drawPath(p, pt(darker(D['brow'], .85), bw))
        if o['fur'] > .4: X, Y, zz = h.pr(0, 22); [ln(4, (X + k * 5, Y - 6), (X + k * 4, Y + 5)) for k in (-1, 1)]
        if o['tear'] > .05:
            for s in (-1, 1):
                X, Y, zz = h.pr(s * 30, -16)
                if zz > .2:
                    f = (T * .9 + s * .23) % 1 if o['tear'] > .7 else .12 + .05 * sin(T * 3); yy = Y + f * 70; p = P((X, yy - 13), (X + 12, yy + 6, X, yy + 10), (X - 12, yy + 6, X, yy - 13), close=True); k = pt(0xFF7FD0F5); k.setAlphaf(min(1, o['tear'] * 1.6) * (1 - f * .5)); C.drawPath(p, k); C.drawPath(p, pt(INK, 3.5))
        if o['sweat'] > .3:
            for k, (sx_, sy_) in enumerate([(78, -62), (-84, -40)]): f = (T * .8 + k * .5) % 1; yy = sy_ + f * 34; p = P((sx_, yy - 12), (sx_ + 11, yy + 5, sx_, yy + 9), (sx_ - 11, yy + 5, sx_, yy - 12), close=True); C.drawPath(p, pt('9adcf7', a=1 - f)); C.drawPath(p, pt('2c1143', 3.5, 1 - f))
        if o['vein'] > .5: X, Y, zz = h.pr(44, 48); [ln(5, (X + 10 * cos(a) + 4, Y + 10 * sin(a)), (X + 3 * cos(a), Y + 3 * sin(a), X + 10 * cos(a + 1.1), Y + 10 * sin(a + 1.1)), c=0xFFD8353A) for a in (0, 1.57, 3.14, 4.71)]
    if D.get('long') and not backv:
        for s in (-1, 1):
            X, Y, zz = h.pr(s * 84, 12); X = clamp(X, -96, 96); X = X if abs(X) > 60 else copysign(92, s); sw = sin(T * 1.8 + s) * 4; part(P((X - s * 8, Y - 30), (X + s * 30, Y + 30, X + s * 16 + sw, Y + 126), (X - s * 4 + sw, Y + 140, X - s * 14 + sw, Y + 118), (X - s * 6, Y + 40, X - s * 8, Y - 30), close=True), hc, 5.5)
    if D.get('cap'):
        f = yaw * .55; part(P((-93, -36), (-96, -118, 0, -120), (96, -118, 93, -36), (0, -60, -93, -36), close=True), D['cap'], 6, .16);
        if not backv: part(P((-62 + f, -46), (f, -74, 66 + f, -44), (76 + f * 1.4, -22, 40 + f * 1.4, -22), (f, -40, -44 + f, -24), (-76 + f, -24, -62 + f, -46), close=True), darker(D['cap'], .82), 6)
    if D.get('ncap'): X, Y, zz = h.pr(0, 70); part(P((X - 48, Y + 14), (X, Y - 4, X + 48, Y + 14), (X + 56, Y - 30), (X, Y - 48, X - 56, Y - 30), close=True), 'ffffff', 6); ln(8, (X - 9, Y - 16), (X + 9, Y - 16), c=0xFFE2503A); ln(8, (X, Y - 25), (X, Y - 7), c=0xFFE2503A)
    if hat: straw(yaw * .12 + hatk[0], -72 + pitch * .3 + hatk[1], hatk[2] + yaw * .03)


# ================================================================= limbs & hands
def ik(ax, ay, bx, by, l1, l2, s):
    dx, dy = bx - ax, by - ay; d = clamp(hypot(dx, dy), abs(l1 - l2) + 2, l1 + l2 - .5); a = atan2(dy, dx); k = acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)); a2 = a + s * k
    return ax + l1 * cos(a2), ay + l1 * sin(a2), ax + d * cos(a), ay + d * sin(a)


def bone(a, b, R, n=9):
    """a fleshed bone: outline of a segment whose half-width is R(u), with round ends"""
    dx, dy = b[0] - a[0], b[1] - a[1]; L = hypot(dx, dy) or .01; th = atan2(dy, dx); ux, uy = dx / L, dy / L; p = sk.Path(); q = []
    for i in range(n + 1): u = i / n; w = R(u); q.append((a[0] + dx * u + uy * w, a[1] + dy * u - ux * w))
    w = R(1); q += [(b[0] + w * cos(th + k), b[1] + w * sin(th + k)) for k in (-1.15, -.75, -.38, 0, .38, .75, 1.15)]
    for i in range(n, -1, -1): u = i / n; w = R(u); q.append((a[0] + dx * u - uy * w, a[1] + dy * u + ux * w))
    w = R(0); q += [(a[0] + w * cos(th + k), a[1] + w * sin(th + k)) for k in (1.95, 2.35, 2.75, pi, 3.53, 3.93, 4.33)]
    p.moveTo(*q[0]); [p.lineTo(*z) for z in q[1:]]; p.close(); return p


def limb(pts, w, c, leg=False, amt=.3):
    """two bones and a real joint: upper segment, muscle on the lower one, narrow wrist / ankle, crease inside the bend"""
    p0, p1, p2 = pts
    if leg: up = bone(p0, p1, lambda u: w * (.56 - .1 * u + .02 * sin(pi * u))); lo = bone(p1, p2, lambda u: w * (.46 - .1 * u + .055 * sin(pi * min(1, u * 1.7))))
    else: up = bone(p0, p1, lambda u: w * (.51 - .075 * u + .035 * sin(pi * u))); lo = bone(p1, p2, lambda u: w * (.435 - .105 * u + .06 * sin(pi * min(1, u * 1.75))))
    p = sk.Op(up, lo, sk.PathOp.kUnion_PathOp) or up; part(p, c, 6, amt)
    ax, ay, bx, by = p0[0] - p1[0], p0[1] - p1[1], p2[0] - p1[0], p2[1] - p1[1]; la, lb = hypot(ax, ay) or 1, hypot(bx, by) or 1; ax, ay, bx, by = ax / la, ay / la, bx / lb, by / lb; cs = clamp(ax * bx + ay * by, -1, 1); bend = pi - acos(cs)
    if bend > .5 and min(la, lb) > w * .4:
        mx, my = ax + bx, ay + by; m = hypot(mx, my) or 1; mx, my = mx / m, my / m; hf = max(.35, sin(acos(cs) / 2)); d = min(w * .46 / hf, min(la, lb) * .9); k = clamp((bend - .5) / .7)
        ln(4.5, (p1[0] + mx * d, p1[1] + my * d), (p1[0] + mx * (d - w * .3 * k) + my * 2, p1[1] + my * (d - w * .3 * k) - mx * 2))
        if bend > 1: ln(3.2, (p1[0] - mx * w * .3 - my * w * .16, p1[1] - my * w * .3 + mx * w * .16), (p1[0] - mx * w * .37, p1[1] - my * w * .37, p1[0] - mx * w * .3 + my * w * .16, p1[1] - my * w * .3 - mx * w * .16), a=.5)


# ---- hand skeleton.  x: wrist -> fingertips, -y: thumb side, z: palm normal.  4 fingers of 3 bones each + thumb of 3 bones
MCP = [(25, -12.4, 27, 6.4), (28, -4.2, 30, 6.6), (27, 4.2, 28, 6.4), (23, 12, 22, 5.8)]       # knuckle x, y, finger length, half width
#  each finger: spread, flex at the 3 joints;  thumb: angle out, bend 1, bend 2, lift over the palm; roll offset
HP = {
    'open': [-24, 6, 10, 8, -8, 2, 8, 6, 7, 4, 9, 8, 23, 9, 14, 10, 58, 14, 10, 0, 0],
    'relax': [-7, 12, 20, 12, -2, 18, 26, 16, 3, 24, 30, 18, 9, 30, 32, 20, 32, 14, 12, .25, 20],
    'flat': [-5, 4, 6, 4, -1, 2, 5, 4, 3, 3, 6, 4, 8, 6, 8, 6, 40, 16, 8, .15, 14],
    'fist': [0, 84, 100, 58, 0, 88, 100, 58, 0, 90, 100, 58, 0, 92, 98, 56, 34, 44, 44, 1.0, 8],
    'grip': [0, 74, 92, 56, 0, 80, 94, 56, 0, 84, 94, 56, 0, 86, 94, 54, 34, 40, 40, .95, 8],
    'point': [-3, 3, 5, 3, 0, 82, 98, 58, 0, 86, 100, 58, 0, 90, 98, 56, 34, 38, 42, 1.0, 14],
    'thumb': [0, 84, 100, 58, 0, 88, 100, 58, 0, 90, 100, 58, 0, 92, 98, 56, 84, 4, -8, .1, 8],
    'ball': [-14, 30, 38, 26, -4, 28, 38, 28, 5, 32, 40, 28, 14, 38, 42, 28, 56, 26, 20, .6, 0]}


def hand(x, y, a, kind, skin, s=1, side=1, by=0, rx=0):
    """a: direction the hand points (deg). kind: name or a vector like HP. side 1 = far/right arm, -1 = near/left: decides which way the palm faces"""
    H = HP[kind] if isinstance(kind, str) else kind; ca, sa = cos(radians(a)), sin(radians(a))
    level = 180 * (1 - ease((ca + (.55 if side > 0 else -.35)) / .4 + .5)) if sa < .45 else 180 * (1 - ease((ca + .02) / .5 + .5))      # forearm roll keeps the thumb up
    hang = lerp(150, 28, clamp(by * 2.2 + .1)) if side > 0 else lerp(24, 150, clamp(-by * 2.2 - .1)); roll = radians(lerp(level, hang, ease((sa - .55) / .33)) + H[20] * (1 if side > 0 else -1) + rx)
    cr, sr = cos(roll), sin(roll); pj = lambda px, py, pz: (px, py * cr - side * pz * sr, py * sr + side * pz * cr); palmview = side * cr
    C.save(); C.translate(x, y); C.rotate(a); C.scale(s, s); full = sk.Path(); O = 6; items = []
    for i, (mx, my, L, w) in enumerate(MCP):
        sp, f1, f2, f3 = H[i * 4:i * 4 + 4]; q = [(mx, my, 0)]; ang = 0; c_, s_ = cos(radians(sp)), sin(radians(sp))
        for l, f in ((.44, f1), (.31, f2), (.25, f3)): ang += f; r_ = L * l; X, Y, Z = q[-1]; k = cos(radians(ang)); q.append((X + r_ * k * c_, Y + r_ * k * s_, Z + r_ * sin(radians(ang))))
        q = [pj(*z) for z in q]; zz = sum(z[2] for z in q[1:]) / 3; items.append((zz if f1 > 42 else max(zz, -1.2 + .01 * i), q, w, f1, i))
    out, b1, b2, lift = H[16:20]; q = [(0, -9, 1)]; ang = -out
    for l, f, z in ((15, 0, 6), (12, b1, 9), (10, b2, 4)): ang += f; X, Y, Z = q[-1]; q.append((X + l * cos(radians(ang)), Y + l * sin(radians(ang)), Z + z * lift))
    q = [pj(*z) for z in q]; items.append((q[-1][2] + (9 * lift if palmview > 0 else -9 * lift), q, 6.2, 0, 4))
    def digit(q, w, f1, i):
        nonlocal full
        p = P(*[(z[0], z[1]) for z in q]); C.drawPath(p, pt(INK, 2 * w + O)); g = pt(skin, 2 * w); C.drawPath(p, g); o = sk.Path(); g.getFillPath(p, o); full = sk.Op(full, o, sk.PathOp.kUnion_PathOp) or full
        if i == 4: C.drawPath(P((q[0][0] - 4, q[0][1] + 3), (q[1][0], q[1][1])), pt(skin, 2 * w)); j = 2
        else:
            if f1 < 55: C.drawPath(P((q[0][0] - 9, q[0][1]), (q[0][0] + 2.5, q[0][1])), pt(skin, 2 * w - .5))
            j = 2
        x0, y0, x1, y1 = q[j - 1][0], q[j - 1][1], q[j + 1][0], q[j + 1][1]; d = hypot(x1 - x0, y1 - y0)
        if d > 9: nx, ny = -(y1 - y0) / d, (x1 - x0) / d; ln(2.2, (q[j][0] - nx * w * .5, q[j][1] - ny * w * .5), (q[j][0] + (x1 - x0) / d * 1.6, q[j][1] + (y1 - y0) / d * 1.6, q[j][0] + nx * w * .5, q[j][1] + ny * w * .5), a=.38)      # joint crease
    items.sort(key=lambda z: z[0]); hh = lambda v: copysign(hypot(v * cr, 7.5 * sr), v * cr if abs(cr) > .02 else v)
    pl = [(-16, -9.5), (-4, -10.5), (8, -16), (20, -18.5), (29, -14), (33, -4), (32, 6), (27, 16), (14, 17), (0, 13), (-16, 9.5)]; pv = sorted([z for z in pl if z[1] < 0]), sorted([z for z in pl if z[1] >= 0], reverse=True); pp = blob([(X, hh(Y)) for X, Y in pv[0] + pv[1]]); C.drawPath(pp, pt(INK, 11))
    for z, q, w, f1, i in items: C.drawPath(P(*[(k[0], k[1]) for k in q]), pt(INK, 2 * w + 11))      # one clean outer contour
    for z, q, w, f1, i in items:
        if z < -1.5: digit(q, w, f1, i)
    C.drawPath(pp, pt(INK, O)); C.drawPath(pp, pt(skin)); full = sk.Op(full, pp, sk.PathOp.kUnion_PathOp) or full
    if palmview < -.15:       # back of the hand: knuckles
        for z, q, w, f1, i in items:
            if i < 4:
                X, Y = q[0][0], q[0][1]; k = clamp(f1 / 70)
                if k > .5: o = ell(X + 1, Y, w + 1.2, w + .6); C.drawPath(o, pt(INK, O)); C.drawPath(o, pt(skin))
        if min(it[3] for it in items if it[4] < 4) > 30: C.drawPath(P((2, hh(-11)), (24, hh(-14)), (27, 0), (24, hh(13)), (2, hh(11)), close=True), pt(skin))
        for z, q, w, f1, i in items:
            if i < 4: X, Y = q[0][0], q[0][1]; k = clamp(f1 / 70); ln(2.6, (X - 2.5 - k, Y - w * .4), (X + 1.8, Y, X - 2.5 - k, Y + w * .4), a=.4 + .3 * k) if k > .55 else None
    elif palmview > .3 and min(it[3] for it in items if it[4] < 4) < 50: ln(2.4, (6, hh(-9)), (15, 0, 6, hh(9)), a=.32); ln(2.2, (20, hh(-9)), (15, hh(2), 17, hh(11)), a=.28)
    for z, q, w, f1, i in items:
        if z >= -1.5: digit(q, w, f1, i)
    if palmview < -.15:      # knuckles of straight fingers sit on top
        for z, q, w, f1, i in items:
            if i < 4 and f1 <= 42: X, Y = q[0][0], q[0][1]; ln(2.4, (X - 3, Y - w * .42), (X + 1.6, Y, X - 3, Y + w * .42), a=.42)
    if SHA > 0: q = sk.Path(full); q.offset(LX * 5 * ca - 6 * sa, -LX * 5 * sa - 6 * ca); C.clipPath(full, True); C.clipPath(q, sk.ClipOp.kDifference, True); g = pt(SHC); g.setBlendMode(sk.BlendMode.kMultiply); g.setAlphaf(SHA * .85); C.drawPaint(g)
    C.restore()


def shoe(x, y, a, c, s=1):
    C.save(); C.translate(x, y); C.rotate(a); C.scale(s, s); part(P((-20, -26), (-24, 4), (46, 4), (52, -14, 26, -20), (12, -24, 10, -30), close=True), c, 6, .2); ln(5, (-22, -1), (46, -1), c=darker(c, .7) if isinstance(c, str) else c); C.restore()


# ================================================================= poses.  hands: (x,y) in arm lengths from the shoulder, a: hand angle, kind
#  f = front-side arm (toward facing), b = near arm
def PZ(**k):
    d = dict(lean=0, cr=0, fx=.18, fy=.93, fa=80, fk='relax', bx=-.18, by=.93, ba=100, bk='relax', fe=1, be=-1, lf=34, lb=-34, lfy=0, lby=0, tilt=0, hdx=0, hdy=0, sq=0, rise=0); d.update(k); return d
POSES = {
    'stand': PZ(), 'idle': PZ(fx=.3, fy=.88, bx=-.3, by=.88), 'hips': PZ(fx=.22, fy=.5, fa=160, fk='fist', bx=-.22, by=.5, ba=20, bk='fist', fe=-1, be=1),
    'point': PZ(fx=.98, fy=-.12, fa=-8, fk='point', lean=4), 'pointup': PZ(fx=.4, fy=-.55, fa=-85, fk='point'), 'pointlow': PZ(fx=.85, fy=.45, fa=28, fk='point', lean=6),
    'talk': PZ(fx=.62, fy=.12, fa=-40, fk='open', bx=-.2, by=.86), 'talk2': PZ(fx=.66, fy=.22, fa=-30, fk='open', bx=-.55, by=.25, ba=210, bk='open'), 'shrug': PZ(fx=.72, fy=.2, fa=-20, fk='open', bx=-.72, by=.2, ba=200, bk='open', tilt=8, hdy=8),
    'reach': PZ(fx=.95, fy=.08, fa=5, fk='open', bx=.35, by=.5, ba=20, bk='open', lean=16, cr=.1), 'grab': PZ(fx=.8, fy=.2, fa=10, fk='grip', bx=.75, by=.35, ba=10, bk='grip', be=1, lean=6), 'hold': PZ(fx=.38, fy=.4, fa=-30, fk='grip', bx=.55, by=.42, ba=-20, bk='grip', be=1),
    'swing0': PZ(fx=.1, fy=-.75, fa=-120, fk='grip', bx=.35, by=-.6, ba=-120, bk='grip', be=-1, lean=-14, lf=52, lb=-46, cr=.12), 'swing1': PZ(fx=.98, fy=.1, fa=10, fk='grip', bx=1.1, by=.2, ba=10, bk='grip', be=1, lean=18, lf=64, lb=-52, cr=.22),
    'guard': PZ(fx=.72, fy=-.02, fa=-60, fk='fist', bx=.5, by=.24, ba=-30, bk='fist', be=1, lean=4, cr=.22, lf=60, lb=-54), 'brace': PZ(fx=.62, fy=-.1, fa=-60, fk='flat', bx=.7, by=.18, ba=-50, bk='flat', be=1, lean=24, cr=.3, lf=30, lb=-104, hdx=-6),
    'breath': PZ(fx=.55, fy=.55, fa=120, fk='fist', bx=-.6, by=.5, ba=60, bk='fist', lean=-10, tilt=-10, lf=48, lb=-48, hdy=-6), 'roar': PZ(fx=.75, fy=.55, fa=70, fk='fist', bx=-.75, by=.5, ba=110, bk='fist', lean=16, tilt=-6, lf=58, lb=-58, cr=.12, hdx=8), 'cup': PZ(fx=.42, fy=-.3, fa=-100, fk='flat', bx=.1, by=-.3, ba=-80, bk='flat', be=-1, lean=8, tilt=-6),
    'cheer': PZ(fx=.45, fy=-.92, fa=-70, fk='fist', bx=-.45, by=-.92, ba=-110, bk='fist', fe=1, be=-1, rise=14), 'panic': PZ(fx=.6, fy=-.75, fa=-70, fk='open', bx=-.6, by=-.75, ba=-110, bk='open', lean=-6), 'cover': PZ(fx=.2, fy=-.45, fa=-100, fk='flat', bx=.1, by=-.4, ba=-80, bk='flat', be=1, lean=10, cr=.2), 'rub': PZ(fx=.2, fy=.9, bx=-.15, by=-.72, ba=-60, bk='open', be=-1, lean=8, tilt=8),
    'knit': PZ(fx=.32, fy=.42, fa=200, fk='grip', bx=.18, by=.44, ba=-20, bk='grip', be=1, cr=.0), 'sit': PZ(cr=.62, lf=60, lb=26, fx=.45, fy=.6, fa=20, bx=.2, by=.68, ba=30, be=1), 'cane': PZ(fx=.55, fy=.5, fa=60, fk='grip', bx=-.05, by=.9, lean=16, tilt=-6, cr=.08), 'chin': PZ(fx=.28, fy=-.12, fa=-110, fk='fist', bx=.1, by=.42, ba=10, bk='relax', be=1), 'crossed': PZ(fx=-.05, fy=.38, fa=170, fk='relax', bx=.42, by=.34, ba=-10, bk='flat', be=1),
    'carry': PZ(fx=.7, fy=.35, fa=0, fk='flat', bx=.62, by=.45, ba=0, bk='flat', be=1, lean=-4), 'ride': PZ(cr=.45, lf=30, lb=10, fx=.7, fy=.35, fa=10, fk='grip', bx=.5, by=.5, ba=10, bk='grip', be=1, lean=10), 'sneak': PZ(lean=14, cr=.25, fx=.5, fy=.25, fa=60, bx=.2, by=.3, ba=70, be=1), 'lift': PZ(fx=.3, fy=.86, fa=80, fk='grip', bx=.1, by=.9, ba=90, bk='grip', be=1, lean=26, cr=.2), 'wave': PZ(fx=.5, fy=-.8, fa=-80, fk='open'), 'write': PZ(fx=.4, fy=.35, fa=190, fk='flat', bx=.35, by=.2, ba=-40, bk='grip', be=1, tilt=8), 'arms0': PZ(fx=.1, fy=.96, bx=-.1, by=.96), 'lie': PZ(fx=.8, fy=-.3, fa=-20, fk='relax', bx=-.8, by=-.2, ba=200, bk='relax'),
}


def costume(D, W, H, Tl, by, torso):
    k = D['cost']; c, c2 = D['top'], D.get('top2', 'ffffff'); m = by * W * .34
    if D.get('_bk_view') and k not in ('knit', 'dress', 'mail'):
        if k == 'overall': C.save(); C.clipPath(torso, True); C.drawRect(sk.Rect.MakeLTRB(-W, -Tl * .5, W, 6), pt(c2)); ln(13, (-30, -Tl), (18, -Tl * .5), c=c2); ln(13, (30, -Tl), (-18, -Tl * .5), c=c2); C.restore()
        if k == 'track': C.save(); C.clipPath(torso, True); ln(8, (-W, -Tl * .62), (W, -Tl * .62), c=0xFFFFFFFF); C.restore()
        return
    C.save(); C.clipPath(torso, True)
    if k == 'knit':
        for r in range(5): y = -Tl + 34 + r * Tl * .2; q = P((-W, y)); [q.lineTo(-W * .6 + i * 12, y + (6 if i % 2 else -6)) for i in range(int(W * 1.2 / 12) + 1)]; C.drawPath(q, pt(c2 if r in (1, 2) else darker(c, .84), 8 if r in (1, 2) else 4))
        C.drawRect(sk.Rect.MakeLTRB(-W, -16, W, 4), pt(darker(c, .84))); [ln(3, (i * 12, -16), (i * 12, 4), c=darker(c, .7)) for i in range(-8, 9)]
    if k == 'cardi':
        C.drawPath(P((m - 34, -Tl - 10), (m, -Tl * .38), (m + 34, -Tl - 10), close=True), pt(c2)); C.drawPath(P((m - 34, -Tl - 10), (m, -Tl * .38), (m + 34, -Tl - 10)), pt(INK, 5)); ln(5, (m, -Tl * .38), (m, 6)); [C.drawPath(ell(m + 13, -Tl * .3 + i * 26, 5, 5), pt('5a3524')) for i in range(3)]
        for s in (-1, 1): C.drawPath(rr(m * .6 + s * W * .28 - 19, -40, 38, 30, 6), pt(INK, 4.5))
        for i in range(-9, 10): ln(2.5, (i * 11, -14), (i * 11, 4), c=darker(c, .72))
        ln(4, (m - 20, -Tl + 2), (m, -Tl + 14, m + 20, -Tl + 2), c='c8553a')
    if k == 'overall':
        C.drawRect(sk.Rect.MakeLTRB(-W, -Tl * .5, W, 6), pt(c2)); C.drawPath(rr(m - 34, -Tl * .8, 68, Tl, 8), pt(c2)); C.drawPath(rr(m - 34, -Tl * .8, 68, Tl, 8), pt(INK, 4)); ln(4, (-W, -Tl * .5), (m - 34, -Tl * .5)); ln(4, (m + 34, -Tl * .5), (W, -Tl * .5)); C.drawRect(sk.Rect.MakeLTRB(m - 32, -Tl * .5 + 1, m + 32, 6), pt(c2)); C.drawPath(rr(m - 18, -Tl * .5, 36, 24, 6), pt(darker(c2, .8), 4))
        for s in (-1, 1): ln(13, (m + s * 26, -Tl * .76), (m * .5 + s * 44, -Tl - 6), c=c2); C.drawPath(ell(m + s * 26, -Tl * .74, 6, 6), pt('ffd34a')); C.drawPath(ell(m + s * 26, -Tl * .74, 6, 6), pt(INK, 3))
    if k in ('shirt', 'fence'):
        ln(4.5, (m, -Tl), (m, 6)); [C.drawPath(ell(m + 9, -Tl + 40 + i * 30, 4, 4), pt(INK)) for i in range(4)]; C.drawPath(P((m - 26, -Tl - 4), (m, -Tl + 24), (m + 26, -Tl - 4), close=True), pt(c2)); ln(4, (m - 26, -Tl - 4), (m, -Tl + 24), (m + 26, -Tl - 4)); k == 'shirt' and C.drawPath(rr(m + W * .16, -Tl * .72, 28, 28, 5), pt(INK, 4))
        if k == 'fence': [ln(3, (-W, -Tl + i * 24), (W, -Tl + 18 + i * 24), c='c9ccd8') for i in range(-1, 9)]
    if k == 'track':
        ln(5, (m, -Tl), (m, 6), c=0xFFFFFFFF); ln(8, (-W, -Tl * .62), (m, -Tl * .5), (W, -Tl * .62), c=0xFFFFFFFF); q = P((m - 30, -Tl), (m, -Tl * .5), (m + 30, -Tl)); C.drawPath(q, pt('ffd34a', 5)); part(ell(m, -Tl * .48, 12, 9), 'd5d8de', 4)
    if k == 'blouse': C.drawPath(P((m - 30, -Tl - 4), (m, -Tl + 44), (m + 30, -Tl - 4), close=True), pt(D['skin'])); C.drawPath(P((m - 30, -Tl - 4), (m, -Tl + 44), (m + 30, -Tl - 4)), pt(INK, 4.5)); ln(4, (m, -Tl + 44), (m, 6)); random.seed(2); [C.drawPath(ell(random.uniform(-W * .5, W * .5), random.uniform(-Tl * .75, 0), 4, 4), pt(c2)) for i in range(16)]
    if k == 'scrubs': C.drawPath(P((m - 24, -Tl - 4), (m, -Tl + 34), (m + 24, -Tl - 4), close=True), pt(D['skin'])); C.drawPath(P((m - 24, -Tl - 4), (m, -Tl + 34), (m + 24, -Tl - 4)), pt(INK, 4.5)); C.drawPath(rr(m + 14, -Tl * .6, 34, 32, 5), pt(INK, 4)); C.drawPath(rr(m - 46, -Tl * .62, 24, 16, 3), pt('ffffff'))
    if k == 'jacket':
        C.drawPath(P((m - 24, -Tl - 8), (m - 20, 8), (m + 20, 8), (m + 24, -Tl - 8), close=True), pt(c2)); [ln(5, (m + s * 24, -Tl - 8), (m + s * 20, 8)) for s in (-1, 1)]; [C.drawPath(rr(m * .7 + s * W * .32 - 16, -48, 32, 26, 5), pt(INK, 4)) for s in (-1, 1)]; [ln(5, (m - 14, -Tl + 40 + i * 28), (m + 14, -Tl + 40 + i * 28), c='c8553a') for i in range(5)]
    if k == 'apron': C.drawPath(rr(m - 44, -Tl * .72, 88, Tl, 14), pt(c2)); C.drawPath(rr(m - 44, -Tl * .72, 88, Tl, 14), pt(INK, 4.5)); C.drawPath(rr(m - 24, -Tl * .3, 48, 30, 8), pt(INK, 4)); ln(6, (m - 40, -Tl * .7), (m - 20, -Tl)); ln(6, (m + 40, -Tl * .7), (m + 20, -Tl))
    if k == 'dress': [C.drawPath(ell(-W * .7 + (i % 6) * W * .28, -Tl + 26 + i // 6 * 26, 6, 6), pt(c2)) for i in range(24)]
    if k == 'mail':
        for r in range(int(Tl / 11) + 1):
            for i in range(int(W / 11) + 3): C.drawArc(sk.Rect.MakeXYWH(-W * .62 + i * 13 + (r % 2) * 6.5, -Tl + r * 11 - 6, 14, 14), 0, 180, False, pt('7f8aa0', 3))
        g = pt(0xFFFFFFFF); g.setAlphaf(.35 + .25 * sin(T * 5)); C.drawPath(P((-W, -Tl * .7), (W, -Tl * .95), (W, -Tl * .8), (-W, -Tl * .5), close=True), g)
        if D.get('rip'): [C.drawPath(P((s * W, -Tl - 20), (s * W * .22, -Tl - 8), (s * W * .3, -Tl * .72), (s * W * .16, -Tl * .55), (s * W * .34, -Tl * .4), (s * W * .2, -Tl * .2), (s * W * .32, 8), (s * W, 8), close=True), pt('d63a30')) or C.drawPath(P((s * W * .22, -Tl - 8), (s * W * .3, -Tl * .72), (s * W * .16, -Tl * .55), (s * W * .34, -Tl * .4), (s * W * .2, -Tl * .2), (s * W * .32, 8)), pt(INK, 4.5)) for s in (-1, 1)]
    C.restore()


def body(D, Q, yaw, o, talk, wide, gx, gy, hold=None, holdf=None, pre=None, hat=0, dirt=0, pitch=0, headfn=None, walk=0, wspd=0, noleg=False, armback=False, hatk=(0, 0, 0), jig=0):
    """draws at origin = ground between the feet. Q = numeric pose."""
    D['_bk_view'] = abs(((yaw + 180) % 360) - 180) > 105
    Tl, L, A, W, H = D['T'], D['L'], D['A'], D['W'], D['H']; by = clamp(sin(radians(yaw)) * .9, -1, 1); br = sin(T * 2.4 + W) * 2.2; cr = Q['cr']; bob = 0
    lf, lb, lfy, lby = Q['lf'] * W / 130, Q['lb'] * W / 130, Q['lfy'], Q['lby']; afs = [0, 0]
    if wspd:
        ph = walk * 2 * pi; st = min(74, 42 + wspd * 20) * L / 150; up = 34 * min(1.6, wspd) * L / 150
        lf = 8 + st * cos(ph); lb = -8 + st * cos(ph + pi); lfy = -up * max(0, -sin(ph)); lby = -up * max(0, -sin(ph + pi)); bob = -abs(sin(ph)) * 9 * wspd; afs = [28 * max(0, -sin(ph)), 28 * max(0, -sin(ph + pi))]
    hy = -L * (1 - .52 * cr) + bob - Q['rise']; hxp = Q['lean'] * -.35
    wd = W * (1 - .16 * abs(by)); hd = H * (1 - .14 * abs(by))
    # legs
    def leg(xf, yf, s, af):
        hx0 = hxp + s * hd * .24; LS = (L - 12) * .5; kx, ky, fx, fy = ik(hx0, hy + 4, xf, yf - 20, LS, LS, (-1 if by > .3 else 1 if by < -.3 else -s)); limb([(hx0, hy + 2), (kx, ky), (fx, fy)], 44 if L > 80 else 39, D['legs'], leg=True, amt=.28); shoe(fx, yf - 4 if not wspd else fy + 10, af, D['shoe'], .92 if L > 80 else .82)
    if not noleg: leg(lf, lfy, 1, afs[0]); leg(lb, lby, -1, afs[1])
    C.save(); C.translate(hxp, hy); C.rotate(Q['lean']); C.scale(1 + Q['sq'] * .5, 1 - Q['sq'])
    if wspd:      # arms swing against the legs, elbows bend more when running
        for k, q in (('f', pi), ('b', 0)):
            hw = clamp((Q[k + 'y'] - .55) / .25)
            if hw > 0: Q[k + 'x'] += hw * (.34 * min(1.2, wspd) * cos(ph + q) + .06); Q[k + 'y'] -= hw * (.05 + .34 * max(0, wspd - .7) + .1 * max(0, cos(ph + q))); Q[k + 'a'] += hw * (-34 * min(1.3, wspd) * cos(ph + q) - 40 * max(0, wspd - .7))
    def shoulder(s): return (s * (wd * .5 - 14) - by * 4, -Tl + 28 + br * .4)
    def arm(s, front):
        k = 'f' if front else 'b'; sx0, sy0 = shoulder(s); tx, ty = sx0 + Q[k + 'x'] * A * 2 * .98, sy0 + Q[k + 'y'] * A * 2 * .98
        ad = atan2(ty - sy0, tx - sx0); hg = ease((sin(ad) - .88) / .08); es = Q[k + 'e']; es = lerp(es, (clamp(by * 5 - .6, -1, 1) if front else clamp(1 + by * 4 + .8, -1, 1)), hg if (es > .5 if front else es < -.5) else 0)      # hanging elbows point back / out
        ex, ey, wx, wy = ik(sx0, sy0, tx, ty, A, A, es); sl = D['top'] if D['cost'] not in ('overall',) else D['top'];
        if D['cost'] == 'mail': sl = 'd63a30'
        cw = 47 if A > 75 else 41; ang = Q[k + 'a']; fnh = hold if not front else holdf
        fnh and fnh('under', wx, wy, ang)
        limb([(sx0, sy0), (ex, ey), (wx, wy)], cw, sl); a = atan2(wy - ey, wx - ex)
        fa_ = degrees(a); lim = 78 if D.get('_' + k + 'k') in ('flat', 'point') else 52; rel = (ang - fa_ + 180) % 360 - 180; ha = fa_ + clamp(rel, -lim, lim)      # wrists only bend so far
        ck = D['cost'] in ('knit', 'mail', 'cardi', 'jacket', 'track'); hs = .98 if A > 75 else .84; hx_, hy_ = wx + 14 * hs * cos(radians(ha)), wy + 14 * hs * sin(radians(ha)); hv = D.get('_' + k + 'h')
        hand(hx_, hy_, ha, hv if hv is not None else D.get('_' + k + 'k', 'relax'), D['skin'], hs, s, by)
        C.save(); C.translate(wx, wy); C.rotate(degrees(a)); ch = cw * (.36 if ck else .345) + (3 if ck else 0); part(rr(-13 if ck else -7, -ch, 19 if ck else 12, ch * 2, 7), darker(sl, .86 if ck else .93), 5); C.restore()
        fnh and fnh('over', wx + 12 * cos(radians(ang)), wy + 12 * sin(radians(ang)), ang)
    fs, bs = (1, -1)
    if D.get('long'): part(blob([(-88, -Tl - 130), (-112, -Tl - 40), (-98, -Tl + 60), (-40, -Tl + 84), (40, -Tl + 84), (98, -Tl + 60), (112, -Tl - 40), (88, -Tl - 130)]), darker(D['hair'], .84), 6)
    farfirst = abs(by) > .25 or armback
    if farfirst: arm(fs, True)
    # neck + torso
    part(rr(-19 + by * 4, -Tl - 18, 38, 40, 12), D['skin'], 5)
    skirt = D['cost'] in ('dress', 'apron'); hh = hd * (.5 if not skirt else .62)
    torso = P((-wd * .5 + 18, -Tl + br), (0, -Tl - 9 + br, wd * .5 - 18, -Tl + br), (wd * .5 + 4, -Tl + 4, wd * .5, -Tl + 40), (hh + 3, -Tl * .4, hh, -4), (hh, 8, hh - 12, 8), (0, 14 if not skirt else 22, -hh + 12, 8), (-hh, 8, -hh, -4), (-hh - 3, -Tl * .4, -wd * .5, -Tl + 40), (-wd * .5 - 4, -Tl + 4, -wd * .5 + 18, -Tl + br), close=True)
    C.drawPath(torso, pt(D['top'] if D['cost'] != 'mail' else 'aab4c8')); costume(D, wd, hd, Tl, by, torso)
    if dirt: C.save(); C.clipPath(torso, True); random.seed(9); [C.drawPath(ell(random.uniform(-60, 60), random.uniform(-Tl, 0), random.uniform(8, 20), random.uniform(7, 16)), pt('e2371f')) for i in range(int(14 * dirt))]; C.restore()
    shade(torso, .16); C.drawPath(torso, pt(INK, 6.5))
    pre and pre()
    armsover = Q['fy'] < -.05 or Q['by'] < -.05
    if not armsover:
        if not farfirst: arm(fs, True)
        arm(bs, False)
    C.save(); C.translate(by * 9 + Q['hdx'], -Tl - 78 + Q['hdy'] + br * .8); C.rotate(Q['tilt'] + jig - Q['lean'] * .62); headfn and headfn('under'); head(D, yaw, pitch, o, talk, wide, gx, gy, hat, dirt, hatk); headfn and headfn('over'); C.restore()
    if armsover:
        if not farfirst: arm(fs, True)
        arm(bs, False)
    C.restore()


def ground_shadow(x, y, w, a=.35, sk_=0):
    p = sk.Paint(AntiAlias=True, Color=0xFF1E0B33); p.setAlphaf(a); p.setMaskFilter(sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle, max(2, w * .05))); C.drawOval(sk.Rect.MakeLTRB(x - w + sk_, y - w * .17, x + w + sk_, y + w * .17), p)
