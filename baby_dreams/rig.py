"""Character rig: round ivory heads, wide clavicles, jointed arms, real finger bones and knuckles."""
import math, random, skia
INK = 0xFF2B0F5C
IVORY = 0xFFFFFDFE
def hexc(c, a=255):
    if isinstance(c, int): return c
    c = c.lstrip('#'); return (a << 24) | int(c, 16)
def mul(c, k, blue=1.0):
    c = hexc(c); r, g, b = (c >> 16) & 255, (c >> 8) & 255, c & 255
    f = lambda v, q: max(0, min(255, int(v * q)))
    return (c & 0xFF000000) | f(r, k) << 16 | f(g, k) << 8 | f(b, min(1.3, k * blue))
def mix(a, b, u):
    a, b = hexc(a), hexc(b); o = 0
    for s in (24, 16, 8, 0): o |= int(((a >> s) & 255) * (1 - u) + ((b >> s) & 255) * u) << s
    return o
def P(color, w=0, a=None):
    p = skia.Paint(AntiAlias=True, Color=hexc(color))
    if a is not None: p.setAlphaf(a)
    if w:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w)
        p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p
clamp = lambda v, a=0., b=1.: max(a, min(b, v))
lerp = lambda a, b, u: a + (b - a) * u
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def back(u): u = clamp(u); c = 1.9; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
def area(p):
    v = [p.getPoint(i) for i in range(p.countPoints())]; return sum(a.fX * b.fY - b.fX * a.fY for a, b in zip(v, v[1:] + v[:1]))
def union(paths):
    """same-direction nonzero stack: overlaps never cancel and there is no boolean solver to fail"""
    o = skia.Path(); o.setFillType(skia.PathFillType.kWinding)
    for q in paths: (o.addPath if area(q) >= 0 else o.reverseAddPath)(q)
    return o
def poly(pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if close: p.close()
    return p
def smooth(pts, close=True):
    """Catmull-Rom path through pts."""
    n = len(pts); p = skia.Path(); p.moveTo(*pts[0])
    g = (lambda i: pts[i % n]) if close else (lambda i: pts[max(0, min(n - 1, i))])
    for i in range(n if close else n - 1):
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        p.cubicTo(b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (d[0] - b[0]) / 6, c[1] - (d[1] - b[1]) / 6, c[0], c[1])
    if close: p.close()
    return p
def limb(pts, ws):
    """Tapered capsule chain."""
    ps = []
    for (a, b, wa, wb) in zip(pts, pts[1:], ws, ws[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1e-3; nx, ny = -dy / L, dx / L
        ps.append(poly([(a[0] + nx * wa, a[1] + ny * wa), (b[0] + nx * wb, b[1] + ny * wb), (b[0] - nx * wb, b[1] - ny * wb), (a[0] - nx * wa, a[1] - ny * wa)]))
    ps += [skia.Path().addCircle(q[0], q[1], w) for q, w in zip(pts, ws)]
    return union(ps)
def ring(x, y, an, hw, hh):
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-hw, -hh, hw, hh), hw * .7, hw * .7)); m = skia.Matrix(); m.setRotate(math.degrees(an)); m.postTranslate(x, y); p.transform(m); return p
def shape(cv, path, col, lw=4.6, light=(-1, -1), sh=.76, depth=9, hi=True, ink=INK, blue=1.12):
    """Cel shaded fill plus dark contour."""
    col = hexc(col); b = path.getBounds()
    if lw: cv.drawPath(path, P(ink, lw * 2))
    cv.save(); cv.clipPath(path, skia.ClipOp.kIntersect, True)
    cv.drawPath(path, P(mul(col, sh, blue)))
    cv.save(); cv.translate(light[0] * depth, light[1] * depth * .55); cv.drawPath(path, P(col)); cv.restore()
    if hi:
        g = skia.GradientShader.MakeLinear([(b.left(), b.top()), (b.right(), b.bottom())], [skia.Color(255, 255, 255, 46), skia.Color(255, 255, 255, 0), skia.Color(40, 0, 90, 40)], [0, .5, 1])
        cv.drawPath(path, skia.Paint(AntiAlias=True, Shader=g))
    cv.restore()
def ik(a, t, l1, l2, bend):
    dx, dy = t[0] - a[0], t[1] - a[1]; d = clamp(math.hypot(dx, dy), abs(l1 - l2) + 1, l1 + l2 - .5)
    an = math.atan2(dy, dx); c = clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1); m = l1 * c; o = l1 * math.sqrt(1 - c * c) * bend
    el = (a[0] + m * math.cos(an) - o * math.sin(an), a[1] + m * math.sin(an) + o * math.cos(an)); h = (a[0] + d * math.cos(an), a[1] + d * math.sin(an))
    return el, h
# ---------------------------------------------------------------- hand: palm + 3-phalanx fingers + knuckles
# finger: (base x, base y, angle, length, curl)  hand points along +x, thumb side is -y
HP = {
 'open': [(-32, 25, .05), (-10, 29, .04), (10, 28, .04), (32, 23, .06), (-78, 21, .1)],
 'relax': [(-12, 23, .35), (-2, 26, .42), (8, 25, .48), (20, 21, .5), (-52, 19, .3)],
 'fist': [(-6, 21, 1.5), (0, 22, 1.55), (6, 21, 1.55), (12, 19, 1.5), (-20, 20, .9)],
 'grip': [(-10, 22, 1.05), (-2, 24, 1.1), (6, 23, 1.15), (14, 20, 1.15), (-38, 20, .7)],
 'point': [(-4, 30, .02), (2, 21, 1.5), (8, 20, 1.55), (14, 18, 1.5), (-30, 19, .9)],
 'thumb': [(-6, 21, 1.5), (0, 22, 1.55), (6, 21, 1.55), (12, 19, 1.5), (-92, 26, .02)],
 'flat': [(-8, 26, .06), (-2, 29, .05), (4, 28, .05), (11, 24, .08), (-46, 21, .15)],
}
def hand(cv, x, y, ang, pose='relax', s=1., flip=1, skin=IVORY, t=0, back_=True, lw=4.2, baby=False):
    A = HP.get(pose, HP['relax']); cv.save(); cv.translate(x, y); cv.rotate(math.degrees(ang)); cv.scale(s, s * flip)
    k = .72 if baby else 1; w = 5.6 if not baby else 5.4
    palm = smooth([(-7, -10), (6, -13), (17, -12), (22, -3), (21, 8), (14, 14), (2, 13), (-7, 9)])
    bx = [(18, -10), (21, -3.6), (20.5, 3.4), (16.5, 9.6), (4, -11)]
    fingers = []; joints = []
    for n, ((a, L, c), (fx, fy)) in enumerate(zip(A, bx)):
        a = math.radians(a) + .05 * math.sin(t * 3.1 + n * .8) * (c < 1.3); L *= k; px, py = fx, fy; pts = [(px, py)]; tot = 0
        for seg, cc in ((.44, .55), (.32, 1.0), (.24, .75)):
            tot += c * cc; f = max(.25, 1 - .32 * min(tot, 2.2)) if c > .9 else 1
            aa = a + tot * (1 if n < 4 else .8); px += L * seg * math.cos(aa) * f; py += L * seg * math.sin(aa) * f; pts.append((px, py))
        ww = w * (1.08 if n == 4 else 1 - .06 * abs(n - 1.3)); fingers.append(limb(pts, [ww, ww * .98, ww * .93, ww * .85])); joints.append((pts, a))
    order = [4, 3, 2, 1, 0]
    full = union([palm] + fingers)
    cv.drawPath(full, P(INK, lw * 2 / max(s, .01) * .9))
    shape(cv, palm, skin, 0, depth=4, sh=.8)
    for n in order:
        cv.drawPath(fingers[n], P(INK, 3.1)); shape(cv, fingers[n], skin, 0, depth=2.4, sh=.8, hi=False)
        pts, a = joints[n]
        # erase the contour where the finger meets the palm
        cv.save(); cv.clipPath(palm, skia.ClipOp.kIntersect, True); cv.drawCircle(pts[0][0] - 2.5, pts[0][1], w * .92, P(skin)); cv.restore()
    if back_ and not baby:   # knuckles and tendons
        for n in range(4):
            pts, a = joints[n]; q = pts[0]; r = 3.4
            cv.drawArc(skia.Rect.MakeLTRB(q[0] - r - 1, q[1] - r, q[0] + r - 1, q[1] + r), 110, 140, False, P(INK, 1.8, .7))
            if A[n][2] < 1.2:
                j = pts[1]; na = a + math.pi / 2
                cv.drawLine(j[0] - 2.6 * math.cos(na), j[1] - 2.6 * math.sin(na), j[0] + 2.6 * math.cos(na), j[1] + 2.6 * math.sin(na), P(INK, 1.4, .38))
    cv.restore()
# ---------------------------------------------------------------- cast
CAST = {
 'KID': dict(kind='kid', top='#EE3524', style='bomber', leg='#1F5A60', shoe='#F5B82E', hair=None, cuff='#FFF3D6', stripe='#FFF3D6'),
 'DAD': dict(kind='adult', top='#4F8A5B', style='shirt', leg='#3B4468', shoe='#6A4630', hair='#5A3220', hs='short', stub=1),
 'MOM': dict(kind='adult', top='#E08A4A', style='cardigan', leg='#46558C', shoe='#A8443F', hair='#A3341C', hs='bob', fem=1),
 'GRANDPA': dict(kind='adult', top='#A8743E', style='jacket', leg='#5A5148', shoe='#4A3326', hair='#C6C1D4', hs='bald', stache='#EDEAF2', glasses=1, bandage=1),
 'DUCKMAN': dict(kind='adult', top='#E8B62E', style='shirt', leg='#5B6BA6', shoe='#C9483E', hair='#2A1B3D', hs='curly', stub=0),
 'BAKER': dict(kind='adult', top='#F3EDE4', style='apron', leg='#55617F', shoe='#3A2E44', hair='#F6F2EE', hs='chef', stache='#3A2024', big=1.22),
 'TIRED': dict(kind='adult', top='#8D7BB8', style='cardigan', leg='#3E4468', shoe='#4D3B66', hair='#4A2A1C', hs='bun', fem=1, tired=1),
 'SUIT': dict(kind='adult', top='#7D8496', style='jacket', leg='#5C6274', shoe='#33303F', hair='#E0B24A', hs='bob', fem=1, glasses=1),
 'GRANNY': dict(kind='adult', top='#C2578A', style='cardigan', leg='#7A6C98', shoe='#7A3F5A', hair='#DAD5E6', hs='bun', fem=1, glasses=1),
 'POLICE': dict(kind='adult', top='#2C4C8C', style='shirt', leg='#26345C', shoe='#1D1A2C', hair='#24345E', hs='cap'),
 'DENTIST': dict(kind='adult', top='#DDF2F0', style='jacket', leg='#8CB6B8', shoe='#E7E7EF', hair='#20304A', hs='bob', fem=1),
 'SISTER': dict(kind='adult', top='#D9546A', style='cardigan', leg='#44406B', shoe='#3B2C58', hair='#4A2A1C', hs='bob', fem=1),
 'GIRL': dict(kind='kid', top='#F2A23A', style='shirt', leg='#3F9A8D', shoe='#C94A55', hair='#7A3A1E', hs='bun', fem=1),
 'P1': dict(kind='adult', top='#D65A3C', style='shirt', leg='#4A5684', shoe='#3B2E4A', hair='#3A2418', hs='short'),
 'P2': dict(kind='adult', top='#3FA08E', style='cardigan', leg='#54497A', shoe='#6B3340', hair='#D99A2E', hs='bob', fem=1),
 'P3': dict(kind='adult', top='#7C5BC4', style='shirt', leg='#3D4A5E', shoe='#30283C', hair='#1E1630', hs='curly'),
 'MILO': dict(kind='baby', top='#F6C945', hair=None, tuft='#5A3220', pat='star'),
 'OTIS': dict(kind='baby', top='#58B96B', hair=None, tuft='#2A1B3D', pat='stripe', curl=1),
 'B1': dict(kind='baby', top='#EF7E9B', hair=None, tuft='#E0A030', pat='dot', cheeks=1),
 'B2': dict(kind='baby', top='#F08A3C', hair='#A3341C', hs='bun', pat='stripe'),
 'B3': dict(kind='baby', top='#A9A0D8', hair=None, tuft='#4A2A1C', pat='star'),
 'B4': dict(kind='baby', top='#4FB3D9', hair='#2A1B3D', hs='curly', pat='dot'),
}
DIM = {
 'kid': dict(R=62, sh=68, hip=42, tor=96, leg=90, ua=51, fa=50, aw=15.5, lw=18.5, hs=.86),
 'adult': dict(R=62, sh=88, hip=52, tor=134, leg=136, ua=70, fa=70, aw=18, lw=21.5, hs=1.0),
 'baby': dict(R=56, sh=40, hip=30, tor=56, leg=34, ua=25, fa=23, aw=11.5, lw=13.5, hs=.68),
}
# ---------------------------------------------------------------- face
MOODS = {  # brow angle, brow height, eye open, eye scale, mouth
 'normal': (.02, 0, .82, 1, 'flat'), 'dry': (.0, 3, .48, 1, 'smirk'), 'happy': (-.1, -5, .95, 1.05, 'smile'), 'laugh': (-.16, -8, 0, 1, 'grin'),
 'wow': (-.12, -13, 1.12, 1.18, 'o'), 'scared': (-.42, -9, 1.15, 1.12, 'wobble'), 'sad': (-.42, -2, .78, 1.02, 'frown'), 'cry': (-.46, -3, .0, 1, 'wail'),
 'angry': (.42, 7, .72, 1, 'frown'), 'shout': (.36, 3, 1, 1.05, 'yell'), 'closed': (0, 0, 0, 1, 'flat'), 'sleep': (-.1, -2, 0, 1, 'smile'), 'think': (.2, -4, .7, 1, 'side'),
 'tender': (-.24, -4, .8, 1.06, 'smile'), 'panic': (-.36, -13, 1.2, 1.12, 'yell'), 'tears': (-.44, -4, .86, 1.08, 'frown'), 'determined': (.3, 5, .8, 1, 'flat'),
}
def mouth(cv, kind, open_, k=1.):
    """drawn around origin; open_ 0..1 is speech aperture (or None when not talking)"""
    ink = P(INK, 4.2)
    def hole(w, h, teeth=True, tongue=True):
        p = skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w, -h * .45, w, h), w * .95, h * .72))
        cv.drawPath(p, P(INK, 5)); cv.drawPath(p, P(0xFF5A1038)); cv.save(); cv.clipPath(p, skia.ClipOp.kIntersect, True)
        if tongue: cv.drawOval(skia.Rect.MakeLTRB(-w * .75, h * .45, w * .75, h * 1.7), P(0xFFF0708A))
        if teeth and h > 9: cv.drawRect(skia.Rect.MakeLTRB(-w, -h, w, -h * .45 + h * .3), P(0xFFFFFFFF))
        cv.restore()
    if open_ is not None and open_ > .1:
        big = kind in ('yell', 'wail', 'grin', 'o'); h = (6 + 17 * open_) * (1.35 if big else 1); w = 8 + 7 * (1 - abs(open_ - .5)) + (6 if big else 0)
        if kind in ('smile', 'grin', 'smirk'): w += 4
        hole(w * k, h * k); return
    if kind in ('yell', 'wail') : hole(17 * k, 21 * k); return
    if kind == 'o': hole(8 * k, 11 * k, False, False); return
    if kind == 'grin':
        p = skia.Path(); p.moveTo(-21 * k, -5); p.quadTo(0, 2, 21 * k, -5); p.quadTo(17 * k, 20 * k, 0, 20 * k); p.quadTo(-17 * k, 20 * k, -21 * k, -5); p.close()
        cv.drawPath(p, P(INK, 5)); cv.drawPath(p, P(0xFF5A1038)); cv.save(); cv.clipPath(p, skia.ClipOp.kIntersect, True); cv.drawOval(skia.Rect.MakeLTRB(-13, 9, 13, 30), P(0xFFF0708A)); cv.drawRect(skia.Rect.MakeLTRB(-22, -8, 22, 3), P(0xFFFFFFFF)); cv.restore(); return
    p = skia.Path()
    if kind == 'smile': p.moveTo(-14 * k, -2); p.quadTo(0, 11 * k, 14 * k, -2)
    elif kind == 'smirk': p.moveTo(-10 * k, 3); p.quadTo(4, 6, 13 * k, -4)
    elif kind == 'frown': p.moveTo(-11 * k, 6); p.quadTo(0, -5 * k, 11 * k, 6)
    elif kind == 'wobble': p.moveTo(-14 * k, 3); p.quadTo(-9 * k, -4, -4 * k, 2); p.quadTo(1 * k, 7, 6 * k, 1); p.quadTo(10 * k, -3, 14 * k, 3)
    elif kind == 'side': p.moveTo(-3, 1); p.lineTo(12 * k, -2)
    else: p.moveTo(-9 * k, 0); p.lineTo(9 * k, 0)
    cv.drawPath(p, ink)
def head(cv, c, R, yaw, mood, look, talk, t, seed, blink=True, wet=False):
    """origin = head centre. yaw -1..1 (sign = facing), |yaw|>1.3 means seen from behind."""
    skin = c.get('skin', IVORY); behind = abs(yaw) > 1.3
    base = skia.Path().addOval(skia.Rect.MakeLTRB(-R, -R * .985, R, R * .985))
    hs = c.get('hs'); hair = c.get('hair')
    if hair and hs in ('bob',):
        d = math.sin(yaw) * R * .1
        bobp = smooth([(-R * 1.05 - d, -R * .2), (-R * .82, -R * .86), (0, -R * 1.13), (R * .82, -R * .86), (R * 1.05 - d, -R * .2), (R * 1.1 - d, R * .42), (R * 1.0, R * .74), (R * .78, R * .70), (0, R * .5), (-R * .78, R * .70), (-R * 1.0, R * .74), (-R * 1.1 - d, R * .42)])
        shape(cv, bobp, hair, depth=10)
    if hair and hs == 'bun':
        shape(cv, skia.Path().addCircle(-math.sin(yaw) * R * .25, -R * 1.2, R * .36), hair, depth=7)
    if hair and hs == 'curly':
        ps = [skia.Path().addCircle(math.cos(a) * R * .93, -R * .22 + math.sin(a) * R * .86, R * .34) for a in [math.pi * (1 + i / 6) for i in range(7)]]
        shape(cv, union(ps), hair, depth=7)
    cv.drawPath(base, P(INK, 10)); cv.drawPath(base, P(skin)); cv.save(); cv.clipPath(base, skia.ClipOp.kIntersect, True)
    cr = skia.Path(); cr.setFillType(skia.PathFillType.kEvenOdd); cr.addRect(skia.Rect.MakeLTRB(-R * 1.2, -R * 1.2, R * 1.2, R * 1.2)); cr.addOval(skia.Rect.MakeLTRB(-R * .84, -R * 1.06, R * 1.2, R * .93)); cv.drawPath(cr, P('#EBDDF4'))
    cv.drawPath(base, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((R * .1, -R * .1), R * 1.12, [0x00B9A2E0, 0x00B9A2E0, 0x55B9A2E0], [0, .72, 1]))); cv.restore()
    sx = lambda u: R * math.sin(clamp(u + yaw * .62, -1.5, 1.5))
    brows = []
    if not behind:
        bo, by, op, es, mk = MOODS.get(mood, MOODS['normal'])
        ph = (t * 1000 + seed * 733) % 3300
        if blink and mood not in ('wow', 'panic') and op > .2 and ph < 130: op = .04
        # cheeks
        ca = .5 if c.get('kind') == 'baby' or c.get('cheeks') else .22
        for sd in (-1, 1):
            x = sx(sd * .62); cv.drawOval(skia.Rect.MakeLTRB(x - 12, 14, x + 12, 28), skia.Paint(AntiAlias=True, Color=skia.Color(255, 110, 130, int(255 * ca)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4)))
        baby = c.get('kind') == 'baby'; ey = 4 if not baby else 10; ew, eh = (9.5, 14.5) if not baby else (10.5, 15)
        for sd in (-1, 1):
            a = sd * .37; x = sx(a); sq = max(.35, math.cos(clamp(a + yaw * .62, -1.4, 1.4))) ** .6; w = ew * es * sq; h = eh * es
            if op < .1:
                p = skia.Path(); f = -1 if mood in ('laugh', 'happy') else 1
                p.moveTo(x - w * 1.25, ey - 1 * f); p.quadTo(x, ey + 9 * f, x + w * 1.25, ey - 1 * f); cv.drawPath(p, P(INK, 4.4))
                if c.get('fem'): cv.drawLine(x + sd * w * 1.2, ey, x + sd * w * 1.7, ey + 3, P(INK, 3))
            else:
                gx, gy = look[0] * 4, look[1] * 4
                o = skia.Rect.MakeLTRB(x - w + gx, ey - h + gy, x + w + gx, ey + h + gy); cv.save()
                if op < .95:
                    top = ey - h + gy + 2 * h * (1 - op); sl = clamp(-bo * 12.5, -5.5, 5.5) * sd; lx = x + gx * .4; tl = lambda q: top + sl * (q - lx) / (w * 1.15); cv.clipPath(poly([(x - 30, tl(x - 30)), (x + 30, tl(x + 30)), (x + 30, ey + 44), (x - 30, ey + 44)]), skia.ClipOp.kIntersect, True)
                cv.drawOval(o, P(INK)); g = skia.GradientShader.MakeLinear([(0, o.top()), (0, o.bottom())], [0x00000000, 0x997A4BE0]); cv.drawOval(o.makeInset(1.5, 1.5), skia.Paint(AntiAlias=True, Shader=g))
                cv.drawOval(skia.Rect.MakeXYWH(x + gx - w * .62, ey + gy - h * .62, w * .78, h * .6), P(0xFFFFFFFF)); cv.drawCircle(x + gx + w * .4, ey + gy + h * .42, w * .2, P(0xFFFFFFFF))
                cv.restore()
                if op < .95: cv.drawLine(lx - w * 1.5, top - sl * 1.3, lx + w * 1.5, top + sl * 1.3, P(INK, 5.2))
                if c.get('fem'): cv.drawLine(x + sd * w * .8, ey - h * .5 + 2 * h * (1 - min(op, 1)) * .7, x + sd * w * 1.75, ey - h * .85 + 2 * h * (1 - min(op, 1)) * .7, P(INK, 3.2))
            if c.get('tired') or mood == 'tired':
                p = skia.Path(); p.moveTo(x - w, ey + h + 3); p.quadTo(x, ey + h + 9, x + w, ey + h + 3); cv.drawPath(p, P(0xFF9A7BC0, 3))
            # brow
            by0 = ey - eh - 13 + by; dy = math.sin(bo) * 15 * -sd; bw = 14 * sq + 2; bcol = INK if not (c.get('stache') and hair != '#F6F2EE') else 0xFF8D86A6
            b = skia.Path(); b.moveTo(x - bw, by0 + (-dy if 1 else 0)); b.quadTo(x, by0 - 5, x + bw, by0 + dy)
            brows.append((b, P(bcol, 7 if not baby else 5)))
        # nose hint, mouth
        mx = sx(0); my = 32 if not baby else 35
        if c.get('stub'):
            cv.save(); cv.clipPath(base, skia.ClipOp.kIntersect, True); q = skia.Path().addOval(skia.Rect.MakeLTRB(mx - 46, 14, mx + 46, 92)); cv.drawPath(q, skia.Paint(AntiAlias=True, Color=skia.Color(90, 50, 60, 42), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5))); cv.restore()
        cv.save(); cv.translate(mx, my + (5 if c.get('stache') else 0)); mouth(cv, mk, talk, .9 if baby else 1); cv.restore()
        if baby and mk == 'grin': cv.drawRect(skia.Rect.MakeXYWH(mx - 4, my - 3, 8, 7), P(0xFFFFFFFF))
        if c.get('stache'):
            for sd in (-1, 1):
                w = 1 + .06 * math.sin(t * 14) * (talk is not None)
                m_ = smooth([(mx, 21), (mx + sd * 14, 20), (mx + sd * 30 * w, 29), (mx + sd * 34 * w, 36), (mx + sd * 18, 34), (mx, 30)]); shape(cv, m_, c['stache'], 3, depth=3)
        if c.get('glasses'):
            for sd in (-1, 1):
                x = sx(sd * .37); r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 17, ey - 17, x + 17, ey + 18), 13, 13); cv.drawRRect(r, P(0x30BFE8FF)); cv.drawRRect(r, P(INK, 4.2)); cv.drawLine(x - 9, ey - 9, x - 3, ey - 12, P(0xCCFFFFFF, 2.6))
            cv.drawLine(sx(-.37) + 17, ey, sx(.37) - 17, ey, P(INK, 4))
        if mood in ('cry', 'tears') or wet:
            for sd in (-1, 1):
                x = sx(sd * .42)
                if mood == 'cry':
                    p = skia.Path(); p.moveTo(x - 5, ey + 6); p.quadTo(x - 8 + 2 * math.sin(t * 9), 34, x - 4, 54); p.lineTo(x + 5, 54); p.quadTo(x + 7 + 2 * math.sin(t * 9 + 1), 34, x + 5, ey + 6); p.close()
                    cv.save(); cv.clipPath(base, skia.ClipOp.kIntersect, True); cv.drawPath(p, P(0xD88FDCFF)); cv.restore()
                u = (t * .75 + sd * .23 + seed * .1) % 1; y = ey + 16 + u * 44; rr = 5.5 * min(1, u * 5)
                d = skia.Path(); d.moveTo(x, y - rr * 1.9); d.quadTo(x + rr * 1.2, y, x, y + rr); d.quadTo(x - rr * 1.2, y, x, y - rr * 1.9); cv.drawPath(d, P(0xFF3E86D8, 2.4)); cv.drawPath(d, P(0xFFA9E6FF))
    # hair cap
    if hair:
        full = base if hs not in ('bob', 'curly') else union([base, bobp if hs == 'bob' else union(ps)]); cv.save(); cv.clipPath(full, skia.ClipOp.kIntersect, True); d = math.sin(clamp(yaw, -1.5, 1.5)) * R
        if behind and hs == 'bald':
            cap = skia.Path(); cap.moveTo(-R * 1.3, -R * .34)
            for q in range(7): x_ = -R * 1.05 + q * R * .3; cap.quadTo(x_ + R * .1, -R * (.42 - .11 * min(q, 6 - q)) - R * .1, x_ + R * .3, -R * (.30 - .11 * min(q + 1, 5 - q if q < 5 else 0)))
            cap.lineTo(R * 1.3, R * 1.3); cap.lineTo(-R * 1.3, R * 1.3); cap.close()
        elif behind and hs == 'short': cap = smooth([(-R * 1.3, -R * 1.3), (R * 1.3, -R * 1.3), (R * 1.3, R * .2), (R * .84, R * .52), (R * .4, R * .74), (0, R * .8), (-R * .4, R * .74), (-R * .84, R * .52), (-R * 1.3, R * .2)])
        elif behind: cap = skia.Path().addRect(skia.Rect.MakeLTRB(-R, -R * 1.2, R, R * (.3 if hs in ('short', 'cap', 'chef', 'bald') else 1.1)))
        elif hs == 'bob':
            cap = skia.Path(); cap.moveTo(-R * .86, R * .6); cap.quadTo(-R * .98 + d * .2, R * .2, -R * .84 + d * .2, -R * .1); cap.quadTo(-R * .5 + d * .4, -R * .40, R * .16 + d * .3, -R * .70); cap.quadTo(R * .72 + d * .25, -R * .5, R * .9 + d * .15, -R * .08); cap.quadTo(R * .99 + d * .1, R * .2, R * .86, R * .6); cap.lineTo(R * .8, R * .8); cap.lineTo(R * 1.4, R * .9); cap.lineTo(R * 1.4, -R * 1.4); cap.lineTo(-R * 1.4, -R * 1.4); cap.lineTo(-R * 1.4, R * .9); cap.lineTo(-R * .8, R * .8); cap.close()
        elif hs == 'bald':
            cap = skia.Path(); cap.moveTo(-R * 1.2, R * .22); cap.lineTo(-R * .86 + d * .16, R * .2); cap.quadTo(-R * .86, -R * .3, -R * .98, -R * .5); cap.lineTo(-R * 1.3, -R * .5); cap.close()
            cap.moveTo(R * 1.2, R * .22); cap.lineTo(R * .86 + d * .16, R * .2); cap.quadTo(R * .86, -R * .3, R * .98, -R * .5); cap.lineTo(R * 1.3, -R * .5); cap.close()
        elif hs in ('cap', 'chef'): cap = skia.Path().addRect(skia.Rect.MakeLTRB(-R * 1.1, -R * 1.2, R * 1.1, -R * .5))
        else:
            cap = skia.Path(); cap.moveTo(-R * 1.1, -R * .12); cap.quadTo(-R * .78 + d * .3, -R * .62, d * .35, -R * .6); cap.quadTo(R * .78 + d * .3, -R * .6, R * 1.1, -R * .14); cap.lineTo(R * 1.6, -R * .1); cap.lineTo(R * 1.6, -R * 1.6); cap.lineTo(-R * 1.6, -R * 1.6); cap.lineTo(-R * 1.6, -R * .1); cap.close()
        cv.drawPath(cap, P(INK, 7)); shape(cv, cap, hair, 0, depth=12)
        if behind and hs == 'bald': [cv.drawLine(k * R * .2, R * (.22 - .05 * abs(k)), k * R * .17, R * (.62 - .05 * abs(k)), P(INK, 2.2, .3)) for k in range(-4, 5)]
        rnd = random.Random(7)
        for i in range(9):
            a = -2.7 + i * .27; x0 = math.cos(a) * R * .95; y0 = math.sin(a) * R * .95
            if hs != 'bald' and hs not in ('cap', 'chef'): cv.drawLine(x0, y0, x0 * .8 + d * .1, y0 * .78 + rnd.uniform(0, 6), P(INK, 1.8, .28))
        cv.restore()
        if hs not in ('bob', 'curly'): cv.drawPath(base, P(INK, 5))
        if hs == 'cap':
            top_ = smooth([(-R * 1.05, -R * .48), (-R * 1.12, -R * .95), (0, -R * 1.32), (R * 1.12, -R * .95), (R * 1.05, -R * .48)]); shape(cv, top_, hair, depth=9)
            if not behind: shape(cv, smooth([(-R * .7 + d * .5, -R * .5), (d * .55, -R * .62), (R * .7 + d * .5, -R * .5), (d * .6, -R * .28)]), mul(hair, .6)); shape(cv, skia.Path().addCircle(d * .5, -R * .85, 9), '#F2C53D', 3)
        if hs == 'chef':
            shape(cv, union([skia.Path().addCircle(x, -R * 1.38, R * .44) for x in (-R * .5, 0, R * .5)] + [skia.Path().addRect(skia.Rect.MakeLTRB(-R * .72, -R * 1.3, R * .72, -R * .55))]), hair, depth=9)
    for b_, p_ in brows: cv.drawPath(b_, p_)
    if c.get('tuft') and not hair:
        d = math.sin(clamp(yaw, -1.5, 1.5)) * R * .25; sw = 3 * math.sin(t * 2.3 + seed)
        for a, L in ((-.35, 20), (0, 27), (.38, 18)):
            p = skia.Path(); x0 = d + a * 22; y0 = -R * .95; p.moveTo(x0 - 5, y0 + 3); p.quadTo(x0 + a * 18 - 3, y0 - L * .6, x0 + a * 34 + sw + d * .2, y0 - L); p.quadTo(x0 + a * 18 + 5, y0 - L * .4, x0 + 5, y0 + 3); p.close(); cv.drawPath(p, P(INK, 5)); cv.drawPath(p, P(c['tuft']))
# ---------------------------------------------------------------- poses: joints in body units, origin at feet midpoint, y up is negative
GEST = [(.50, .10, 'open'), (.78, -.12, 'open'), (.36, .34, 'flat'), (.62, -.42, 'open'), (.24, .12, 'relax'), (.86, .22, 'open'), (.44, -.20, 'point'), (.58, .30, 'open')]
def gest(T, seed, per=.62, lo=0):
    """beat gestures: the hand snaps to a new place on a beat, overshoots, settles and keeps a little life"""
    n = math.floor(T / per); f = T / per - n; r = lambda i: GEST[int(abs(math.sin(i * 12.9898 + seed * 4.1) * 43758.5)) % len(GEST)]
    a, b = r(n - 1), r(n)
    if a == b: b = GEST[(GEST.index(b) + 3) % len(GEST)] if (n % 2) else b
    u = back(clamp(f / .42)); x, y = lerp(a[0], b[0], u), lerp(a[1], b[1], u) - .10 * math.sin(math.pi * clamp(f / .42)); return x + .02 * math.sin(T * 7), y + lo + .025 * math.sin(T * 5.3), b[2] if f > .16 else a[2]
def pose_at(name, t, D, seed=0):
    """returns dict(root(x,y), lean, tilt, yawadd, L,R hand targets rel. to own shoulder, hl,hr hand pose, fl,fr feet, sq squash)"""
    A = D['ua'] + D['fa']; Lg = D['leg']; s = math.sin; c = math.cos; T = t + seed * .37; br = s(T * 2.1)
    q = dict(root=(0, 0), lean=0, tilt=1.2 * s(T * 1.1), L=(-.16 * A, .93 * A), R=(.16 * A, .93 * A), hl='relax', hr='relax', fl=(-D['hip'] * .56, 0), fr=(D['hip'] * .6, 0), br=br, shr=0, sit=0)
    def st(**k): q.update(k)
    if name == 'talk': g = gest(T, seed); st(R=(g[0] * A, g[1] * A), hr=g[2], L=((-.22 + .05 * s(T * 2.1)) * A, (.84 + .03 * s(T * 2.9)) * A), tilt=4 * s(T * 2.6), lean=1.6 * s(T * 1.9), shr=3 - g[1] * 8)
    elif name == 'talk2': g = gest(T, seed); h_ = gest(T + .16, seed + 5); st(R=(g[0] * A, g[1] * A), L=(-h_[0] * A, h_[1] * A), hr=g[2], hl=h_[2] if h_[2] != 'point' else 'open', tilt=4 * s(T * 2.6), lean=1.8 * s(T * 1.9), shr=6)
    elif name == 'point': st(R=((.88 + .08 * abs(s(T * 5.5))) * A, (-.12 + .04 * s(T * 5.5)) * A), hr='point', lean=4, shr=4)
    elif name == 'pointup': st(R=((.35 + .05 * s(T * 6.5)) * A, (-.72 + .09 * abs(s(T * 5))) * A), tilt=3 * s(T * 2.6), hr='point', shr=10)
    elif name == 'pointdown': st(R=(.6 * A, .62 * A), hr='point', lean=5, tilt=7)
    elif name == 'think': st(R=(-.12 * A, -.02 * A), hr='relax', L=(.55 * A, .52 * A), hl='relax', tilt=6)
    elif name == 'cross': st(R=(-.62 * A, .5 * A), L=(.44 * A, .46 * A), hr='relax', hl='fist')
    elif name == 'hips': st(tilt=3 * s(T * 2.2), lean=1.4 * s(T * 1.7), R=(.12 * A, .62 * A), L=(-.12 * A, .62 * A), hr='fist', hl='fist')
    elif name == 'panic': st(R=((.5 + .1 * s(T * 21)) * A, (-.62 + .1 * c(T * 17)) * A), L=((-.5 + .1 * s(T * 19)) * A, (-.62 + .1 * c(T * 23)) * A), hr='open', hl='open', shr=12, lean=1.5 * s(T * 15))
    elif name == 'cheer': st(R=((.36 + .05 * s(T * 9)) * A, -.86 * A), L=((-.36 + .05 * s(T * 9 + 1)) * A, -.86 * A), hr='open', hl='open', shr=13, root=(0, -abs(s(T * 7)) * 16))
    elif name == 'holdhead': st(R=(-.1 * A, -.42 * A), L=(.1 * A, -.42 * A), hr='open', hl='open', shr=11, lean=1.2 * s(T * 13))
    elif name == 'mouthcover': st(R=(-.44 * A, -.12 * A), L=(.44 * A, -.1 * A), hr='flat', hl='flat', shr=9)
    elif name == 'reach': st(R=((.96 + .02 * s(T * 12)) * A, -.2 * A), L=(-.45 * A, .5 * A), hr='open', hl='open', lean=14, shr=7)
    elif name == 'reachup': st(R=(.2 * A, -.97 * A), L=(-.3 * A, .5 * A), hr='open', shr=16, lean=3)
    elif name == 'hold': st(tilt=2.5 * s(T * 2), R=(.05 * A, .42 * A), L=(-.05 * A, .42 * A), hr='grip', hl='grip')
    elif name == 'holdR': st(R=(.42 * A, .2 * A), hr='grip')
    elif name == 'holdup': st(R=(.5 * A, -.52 * A), hr='grip', shr=8)
    elif name == 'cradle': st(R=(-.42 * A, .74 * A), L=(.42 * A, .8 * A), hr='flat', hl='flat', tilt=9, lean=1.2 * s(T * 1.7))
    elif name == 'phone': st(R=(.22 * A, -.24 * A), hr='grip', tilt=6)
    elif name == 'push': st(R=(.78 * A, .28 * A), L=(.95 * A, .3 * A), hr='grip', hl='grip', lean=9)
    elif name == 'slump': st(L=(-.02 * A, .97 * A), R=(.02 * A, .97 * A), tilt=13, lean=5, shr=-7)
    elif name == 'sob': st(R=(-.4 * A, -.16 * A), L=(.4 * A, .5 * A), hr='relax', tilt=11 + 2 * s(T * 13), lean=5 + 1.2 * s(T * 13), shr=5)
    elif name == 'thumb': st(R=((.52 + .05 * s(T * 6)) * A, (.04 + .06 * s(T * 6)) * A), hr='thumb')
    elif name in ('walk', 'run', 'sprint'):
        f = {'walk': 6.2, 'run': 12.5, 'sprint': 15.5}[name]; w = T * f; am = {'walk': .3, 'run': .62, 'sprint': .78}[name] * Lg; up = {'walk': .13, 'run': .42, 'sprint': .55}[name] * Lg
        st(fl=(am * s(w), -max(0, c(w)) * up), fr=(am * s(w + math.pi), -max(0, c(w + math.pi)) * up), root=(0, -abs(s(w)) * (5 if name == 'walk' else 13)), lean=3 if name == 'walk' else 13)
        sw = {'walk': .32, 'run': .62, 'sprint': .7}[name]
        if name == 'walk': st(L=(-sw * s(w) * A, .88 * A), R=(sw * s(w) * A, .88 * A), tilt=2 * s(w))
        else: st(L=((-sw * s(w) + .16) * A, (.42 - .3 * s(w) * -1) * A * .8), R=((sw * s(w) + .16) * A, (.42 - .3 * s(w)) * A * .8), hl='fist', hr='fist', tilt=-5 + 2 * s(w * 2), shr=4)
    elif name == 'runhold': q.update(pose_at('sprint', t, D, seed)); st(R=(.62 * A, -.5 * A), L=(-.4 * A, .5 * A), hr='grip', hl='fist', shr=9)
    elif name == 'jump': st(fl=(-.42 * Lg, -.5 * Lg), fr=(.36 * Lg, -.3 * Lg), R=((.66 + .05 * s(T * 14)) * A, -.62 * A), L=(-.6 * A, (-.42 + .06 * s(T * 13)) * A), hr='open', hl='open', lean=9, shr=11)
    elif name == 'dive': st(fl=(-.3 * Lg, -.08 * Lg), fr=(.1 * Lg, -.22 * Lg), R=(.3 * A, -.94 * A), L=(-.05 * A, -.92 * A), hr='open', hl='open', lean=0, shr=15)
    elif name == 'hang': st(fl=(-.25 * Lg + 9 * s(T * 5), .02 * Lg - 8), fr=(.25 * Lg + 9 * s(T * 5 + 1), .0), R=(-.12 * A, -.97 * A), L=(-.45 * A + 7 * s(T * 4), .55 * A), hr='grip', hl='open', shr=16, lean=4 * s(T * 2.4))
    elif name == 'crouch': st(root=(0, Lg * .42), lean=13, R=(.55 * A, .42 * A), L=(.1 * A, .72 * A), hr='relax', hl='relax')
    elif name == 'kneel': st(root=(0, Lg * .6), sit=2, R=(.12 * A, .72 * A), L=(-.12 * A, .72 * A))
    elif name == 'kneelhug': st(root=(0, Lg * .6), sit=2, R=(.62 * A, .25 * A), L=(.58 * A, .5 * A), hr='flat', hl='flat', tilt=10, lean=6, shr=6)
    elif name == 'hug': st(R=(-.52 * A, .3 * A), L=(.52 * A, .42 * A), hr='flat', hl='flat', tilt=9, shr=7)
    elif name == 'sit': st(root=(0, Lg * .84), sit=1, R=(.3 * A, .72 * A), L=(-.12 * A, .78 * A))
    elif name == 'sitknees': st(root=(0, Lg * .84), sit=3, R=(.44 * A, .5 * A), L=(.36 * A, .56 * A), hr='relax', hl='relax', lean=5, tilt=6)
    elif name == 'sitpoint': st(root=(0, Lg * .84), sit=1, R=(.92 * A, .02 * A), hr='point', shr=4)
    elif name == 'sittalk': st(root=(0, Lg * .84), sit=1, R=(gest(T, seed)[0] * A, gest(T, seed)[1] * A), hr=gest(T, seed)[2], L=(-.12 * A, .78 * A), tilt=4 * s(T * 2.4))
    elif name == 'pull': st(R=(.62 * A, .22 * A), L=(.7 * A, .32 * A), hr='grip', hl='grip', lean=-15 + 2 * s(T * 16), fl=(-.05 * Lg, 0), fr=(.55 * Lg, 0))
    elif name == 'string': st(R=(.55 * A, (-.1 + .05 * s(T * 3)) * A), L=(.38 * A, (.16 + .05 * s(T * 3 + 1)) * A), hr='grip', hl='grip', lean=-6, tilt=-9, fl=(-.34 * Lg, 0), fr=(.34 * Lg, 0))
    elif name == 'ballet': st(R=(-.3 * A, -.86 * A), L=(.3 * A, -.86 * A), hr='relax', hl='relax', fl=(-.1 * Lg, 0), fr=(.14 * Lg, -.48 * Lg), shr=14, root=(0, -12))
    elif name == 'shrug': k_ = .07 * abs(s(T * 4.4)); st(R=(.6 * A, (.24 - k_) * A), L=(-.6 * A, (.24 - k_) * A), hr='open', hl='open', shr=11 + 50 * k_, tilt=8 + 3 * s(T * 2.2))
    elif name == 'hushed': st(R=(-.2 * A, -.12 * A), hr='point', tilt=5, lean=3)
    elif name == 'wave': st(R=((.52 + .14 * s(T * 9)) * A, -.6 * A), hr='open', shr=8)
    elif name == 'swim': st(R=((.5 + .3 * s(T * 6)) * A, (-.1 + .3 * c(T * 6)) * A), L=((-.5 + .3 * s(T * 6 + 3)) * A, (-.1 + .3 * c(T * 6 + 3)) * A), hr='flat', hl='flat', lean=8)
    # babies
    elif name == 'bsit': st(root=(0, Lg * .7), sit=1, R=(.4 * A, .5 * A), L=(-.4 * A, .5 * A), hr='relax', hl='relax', tilt=3 * s(T * 1.7))
    elif name == 'bwave': st(root=(0, Lg * .7), sit=1, R=((.7 + .1 * s(T * 13)) * A, (-.62 + .1 * c(T * 11)) * A), L=((-.7 + .1 * s(T * 12)) * A, (-.55 + .1 * c(T * 14)) * A), hr='open', hl='open', tilt=4 * s(T * 6))
    elif name == 'btalk': st(root=(0, Lg * .7), sit=1, R=((gest(T, seed)[0] * .6 + .42) * A, (gest(T, seed)[1] + .02) * A), L=(-(gest(T + .2, seed + 3)[0] * .5 + .3) * A, (gest(T + .2, seed + 3)[1] * .7 + .3) * A), hr=gest(T, seed)[2], hl='open', tilt=6 * s(T * 2.7), lean=2.5 * s(T * 2.2))
    elif name == 'bpoint': st(root=(0, Lg * .7), sit=1, R=(.98 * A, -.12 * A), L=(-.4 * A, .5 * A), hr='point', tilt=4 * s(T * 3))
    elif name == 'bhold': st(root=(0, Lg * .7), sit=1, R=(.02 * A, .42 * A), L=(-.02 * A, .42 * A), hr='grip', hl='grip')
    return q
def blend(a, b, u):
    o = {}
    for k in a:
        x, y = a[k], b[k]
        if isinstance(x, tuple): o[k] = (lerp(x[0], y[0], u), lerp(x[1], y[1], u))
        elif isinstance(x, (int, float)) and k != 'sit': o[k] = lerp(x, y, u)
        else: o[k] = y if u > .5 else x
    return o
def resolve(spec, t, D, seed, lt, dur):
    q = _resolve(spec, t, D, seed, lt, dur)
    if lt < .36 and not q['sit'] == 2:
        A = D['ua'] + D['fa']; k = 1 - back(clamp((lt + .06) / .36))
        for h, sd in (('R', 1), ('L', -1)): x, y = q[h]; q[h] = (lerp(x, sd * .3 * A, k * .55), lerp(y, .6 * A, k * .55))
        q['lean'] += 5 * k; q['shr'] -= 7 * k; q['tilt'] -= 6 * k
    return q
def _resolve(spec, t, D, seed, lt, dur):
    """'a>b@0.4' = go from a to b at 40% of the shot, with overshoot."""
    if '>' not in spec: return pose_at(spec, t, D, seed)
    a, b = spec.split('>'); at = .35
    if '@' in b: b, at = b.split('@'); at = float(at)
    u = (lt - at * dur) / .26
    if u <= 0: return pose_at(a, t, D, seed)
    return blend(pose_at(a, t, D, seed), pose_at(b, t, D, seed), back(u) if u < 1 else 1)
# ---------------------------------------------------------------- whole figure
def torso(cv, c, D, sh, hip, tor, dy, yaw, behind, t, top_y, w=1):
    """wide clavicle line -> ribs -> waist"""
    st = c.get('style'); col = c['top']; y0 = -tor; fem = c.get('fem'); big = c.get('big', 1); sh *= 1 - .1 * abs(math.sin(min(abs(yaw), 1.5)));
    waist = hip * (.96 if fem else 1.1) * (big ** 2)
    slope = 13 + (4 if D is DIM['adult'] else 0); lift = dy
    pts = [(-15, y0 - 4), (-sh * .55, y0 + 2 - lift * .3), (-sh * .97, y0 + slope - lift), (-sh * .98, y0 + slope + 17 - lift * .6), (-sh * .84, y0 + tor * .46), (-waist * 1.1, y0 + tor * .76), (-hip * 1.2 * big, 2), (hip * 1.2 * big, 2), (waist * 1.1, y0 + tor * .76), (sh * .84, y0 + tor * .46), (sh * .98, y0 + slope + 17 - lift * .6), (sh * .97, y0 + slope - lift), (sh * .55, y0 + 2 - lift * .3), (15, y0 - 4)]
    p = smooth(pts); shape(cv, p, col, depth=13)
    cv.save(); cv.clipPath(p, skia.ClipOp.kIntersect, True); d = math.sin(clamp(yaw, -1.5, 1.5)) * sh * .28 * (0 if behind else 1)
    f = P(INK, 2.6, .55); y1 = y0 + slope
    # clavicle bones: two long lines running shoulder to neck, plus the sternal notch
    for sd in (-1, 1):
        q = skia.Path(); q.moveTo(sd * sh * .86, y1 + 5 - lift * .8); q.quadTo(sd * sh * .5, y1 + 2 - lift * .4, d * .5 + sd * 9, y0 + 25); cv.drawPath(q, P(INK, 3, .5));
        q = skia.Path(); q.moveTo(sd * sh * .84, y1 + 9 - lift * .8); q.quadTo(sd * sh * .5, y1 + 7 - lift * .4, d * .5 + sd * 11, y0 + 29); cv.drawPath(q, P(0xFFFFFFFF, 2.4, .2))
        cv.drawLine(sd * waist * .98, y0 + tor * .74, sd * waist * .76, y0 + tor * .78, P(INK, 2.4, .35))
    if st == 'bomber':
        yy = y0 + tor * .40; b_ = smooth([(-sh * 1.2, yy + 2), (0, yy + 7), (sh * 1.2, yy + 2)], False); cv.drawPath(b_, P(INK, 14)); cv.drawPath(b_, P(c['stripe'], 9)) if not behind else None
        if behind: cv.drawPath(b_, P(col, 15))
        rb = skia.Rect.MakeLTRB(-sh * 1.2, -11, sh * 1.2, 6); cv.drawRect(rb, P(c['cuff'])); cv.drawLine(-sh * 1.2, -12, sh * 1.2, -12, P(INK, 3.4)); [cv.drawLine(x, -9, x, 2, P(INK, 1.7, .4)) for x in range(-60, 61, 8)]
    if behind:
        [star(cv, 0, y0 + tor * .44, 17, '#FFC93C', True)] if st == 'bomber' else [cv.drawArc(skia.Rect.MakeLTRB(-6, y0 + 34 + i * 19, 6, y0 + 45 + i * 19), 20, 140, False, P(INK, 2.4, .32)) for i in range(4)]   # star or spine
        for sd in (-1, 1):   # shoulder blades
            q = skia.Path(); q.moveTo(sd * sh * .24, y0 + tor * .2); q.quadTo(sd * sh * .36, y0 + tor * .42, sd * sh * .62, y0 + tor * .4); cv.drawPath(q, P(INK, 3, .6))
    elif st == 'hoodie':
        k = smooth([(d - hip * .72, -6), (d - hip * .62, -tor * .3), (d - hip * .36, -tor * .38), (d + hip * .36, -tor * .38), (d + hip * .62, -tor * .3), (d + hip * .72, -6)], False); cv.drawPath(k, P(INK, 3.2, .8))
        cv.drawRect(skia.Rect.MakeLTRB(-sh, -7, sh, 4), P(mul(col, .72))); cv.drawLine(-sh, -8, sh, -8, P(INK, 2.6, .7))
    elif st == 'bomber':
        cv.drawLine(d, y0 + 30, d, -12, P(INK, 7)); cv.drawLine(d, y0 + 30, d, -12, P(c['stripe'], 2.6))
        for sd in (-1, 1): cv.drawLine(d + sd * 17, y0 + tor * .66, d + sd * 33, y0 + tor * .74, P(INK, 3.2, .75))
    elif st in ('cardigan', 'jacket'):
        inner = '#F7F1E8' if st == 'cardigan' else '#E9E2F2'; v = poly([(d - 17, y0 - 8), (d + 17, y0 - 8), (d + 9, y0 + tor * .55), (d + 11, 6), (d - 11, 6), (d - 9, y0 + tor * .55)]); cv.drawPath(v, P(INK, 7)); cv.drawPath(v, P(inner))
        if st == 'jacket':
            for sd in (-1, 1): l_ = poly([(d + sd * 15, y0 - 6), (d + sd * 36, y0 + 24), (d + sd * 25, y0 + 33), (d + sd * 9, y0 + tor * .5)]); cv.drawPath(l_, P(INK, 5)); cv.drawPath(l_, P(mul(col, .86)))
            cv.drawLine(d + sh * .32, y0 + tor * .4, d + sh * .56, y0 + tor * .39, P(INK, 3, .7))
        for i in range(3): cv.drawCircle(d + 17, y0 + tor * (.58 + .15 * i), 3, P(INK))
    elif st == 'shirt':
        v = poly([(d - 15, y0 - 8), (d + 15, y0 - 8), (d, y0 + 22)]); cv.drawPath(v, P(INK, 6)); cv.drawPath(v, P(IVORY))
        cv.drawLine(d, y0 + 22, d, 4, P(INK, 2.6, .5))
        for i in range(4): cv.drawCircle(d + 5, y0 + 36 + i * 23, 2.6, P(INK, 0, .8))
    elif st == 'apron':
        a = smooth([(d - 32, y0 + 34), (d + 32, y0 + 34), (d + 48, y0 + tor * .6), (d + 50, 8), (d - 50, 8), (d - 48, y0 + tor * .6)]); shape(cv, a, '#D9634F', 3.2, depth=8)
        for sd in (-1, 1): cv.drawLine(d + sd * 28, y0 + 36, sd * 18, y0 - 6, P('#D9634F', 7))
    cv.restore()
    if not behind: chest(cv, c, sh, y0, slope, lift, d, col, st)
def clavicle(cv, x0, y0, x1, y1, sd):
    """one collar bone: S-shaped tapered bone, soft hollow above it, cast shadow under it"""
    L = x1 - x0; up = lambda u: -math.sin(u * 2 * math.pi) * 2.6; n = 12; top, bot = [], []
    for i in range(n + 1):
        u = i / n; w = lerp(5.4, 3.4, u) - 1.4 * math.sin(math.pi * u) + (1.2 if i == 0 else 0); x = x0 + L * u; y = lerp(y0, y1, u) + up(u); top.append((x, y - w)); bot.append((x, y + w))
    body = smooth(top + bot[::-1])
    cv.drawPath(smooth([(x, y + 5) for x, y in top[2:]] + [(x, y + 7) for x, y in bot[::-1]]), P('#B9ACDC', 0, .75))          # shadow under
    cv.drawPath(smooth([(x, y - 1) for x, y in top[3:]] + [(x, y - 9 * math.sin(math.pi * (n - i) / n) - 1) for i, (x, y) in enumerate(top[3:][::-1])]), P('#C9BEE6', 0, .55))   # hollow above
    cv.drawPath(body, P('#FFFDFA')); cv.drawPath(smooth(bot, False), P(INK, 3.1)); cv.drawPath(smooth(top[2:], False), P(INK, 2, .55))
    cv.drawArc(skia.Rect.MakeLTRB(x0 - 6, y0 - 6.5, x0 + 6, y0 + 6.5), 90 if sd > 0 else -90, 180, False, P(INK, 2.8, .85))
def chest(cv, c, sh, y0, slope, lift, d, col, st):
    """boat neckline: bare neck, sternal notch, long collar bones running out to the shoulder points"""
    k = d * .45; W2 = sh * .60; dp = 41
    nk = smooth([(k - W2 * .55, y0 - 8), (k - W2, y0 + slope * .55 + 3 - lift * .4), (k - W2 * .62, y0 + dp * .72), (k, y0 + dp), (k + W2 * .62, y0 + dp * .72), (k + W2, y0 + slope * .55 + 3 - lift * .4), (k + W2 * .55, y0 - 8)])
    cv.drawPath(nk, P(INK, 14)); cv.drawPath(nk, P(c.get('cuff') or (mul(col, 1.1) if st != 'apron' else '#FFFFFF'), 8)); shape(cv, nk, IVORY, 1.6, depth=3, sh=.9)
    cv.save(); cv.clipPath(nk, skia.ClipOp.kIntersect, True)
    for sd in (-1, 1):
        q = skia.Path(); q.moveTo(k + sd * 25, y0 - 6); q.quadTo(k + sd * 16, y0 + 12, k + sd * 6, y0 + 21); cv.drawPath(q, P(INK, 2.4, .5))   # neck tendon
        clavicle(cv, k + sd * 9, y0 + 25, k + sd * W2 * 1.06, y0 + slope * .5 + 9 - lift * .5, sd)
    cv.drawLine(k, y0 + 36, k, y0 + dp, P(INK, 2, .4))
    cv.restore()
    if st == 'hoodie':
        for sd in (-1, 1):
            x = d * .7 + sd * 17; yy = y0 + 84; cv.drawLine(k + sd * 17, y0 + dp - 3, x, yy, P(INK, 7)); cv.drawLine(k + sd * 17, y0 + dp - 3, x, yy, P(c['cord'], 3.8)); cv.drawLine(x, yy - 4, x, yy + 5, P(0xFFFFFFFF, 4.4))
def figure(cv, who, t, pose='stand', mood='normal', yaw=.35, look=(0, 0), talk=None, seed=0, lt=0, dur=2, wet=False, over=None, hide_legs=False, hold=None, tiltadd=0, noshoe=None):
    """draws at origin (feet). facing: yaw>0 = right. `hold(cv, handR, handL, t)` draws a prop between far and near arm."""
    c = dict(CAST[who]); c.update(over or {}); c.update(stripe=None, cuff=None) if c.get('style') != 'bomber' and who == 'KID' else None; D = DIM[c['kind']]; baby = c['kind'] == 'baby'; big = c.get('big', 1); behind = abs(yaw) > 1.3; seed = seed or sum(map(ord, who)) % 17
    fx = 1 if yaw >= 0 else -1; q = resolve(pose, t, D, seed, lt, dur); ql = resolve(pose, t - .055, D, seed, lt - .055, dur)
    q['L'], q['R'] = ql['L'], ql['R']   # hands trail the body
    qt = resolve(pose, t - .09, D, seed, lt - .09, dur); q['tilt'] = qt['tilt'] + (talk or 0) * 3.4 * math.sin(t * 8.5 + seed); q['lean'] += (talk or 0) * 1.5 * math.sin(t * 5 + seed)
    pop = 1 + .045 * math.exp(-lt * 9) * math.cos(lt * 24) if lt < .6 else 1
    cv.save(); cv.scale(fx * (2 - pop), pop); y = abs(yaw)
    R, sh, hip, tor, leg = D['R'], D['sh'] * (1.06 if big > 1 else 1), D['hip'], D['tor'], D['leg']
    rx, ry = q['root']; hipy = -leg + ry
    # legs
    if not hide_legs:
        for sd, foot in ((-1, q['fl']), (1, q['fr'])):
            h = (rx + sd * hip * .55, hipy - 4); lw = D['lw'] * (1.1 if big > 1 else 1)
            if q['sit'] == 1:
                L_ = leg * .5; sp = .5 if baby else .3
                if baby: kn = (h[0] + sd * 14 + 8, -8); f = (h[0] + sd * 26 + 10, -9)
                else: L_ = leg * .62; kn = (h[0] + L_ * 1.0 + sd * 14, -L_ * .72 - (9 if sd < 0 else 0)); f = (h[0] + L_ * 1.95 + sd * 17, -12)
            elif q['sit'] == 3: kn = (h[0] + leg * .5 + sd * 7, -leg * .66); f = (h[0] + leg * .62 + sd * 12, -6)
            elif q['sit'] == 2: kn = (h[0] + 14 + sd * 5, -11); f = (h[0] - leg * .42 + sd * 5, -9)
            else:
                tg = (rx * .4 + foot[0], foot[1] - 17); kn, f = ik(h, tg, (leg - 11) / 2, (leg - 11) / 2, -1)
            if baby: shape(cv, limb([h, kn, f], [lw * 1.08, lw * .96, lw * .84]), c.get('leg', c['top']), depth=6)
            else: cf = (lerp(kn[0], f[0], .3) - 2, lerp(kn[1], f[1], .3)); shape(cv, limb([h, (lerp(h[0], kn[0], .4), lerp(h[1], kn[1], .4)), kn, cf, f], [lw * 1.1, lw * 1.04, lw * .92, lw * .94, lw * .84]), c.get('leg', c['top']), depth=6)
            if not baby and q['sit'] != 2:   # knee cap and fold
                cv.drawArc(skia.Rect.MakeLTRB(kn[0] - 7, kn[1] - 11, kn[0] + 11, kn[1] + 9), 10, 160, False, P(INK, 2.4, .45)); cv.drawLine(kn[0] + 3, kn[1] + 16, lerp(kn[0], f[0], .75) + 3, lerp(kn[1], f[1], .75), P(INK, 2, .16))
            cv.save(); cv.translate(f[0], f[1] + (8 if q['sit'] == 0 else 0))
            if q['sit'] == 2: cv.rotate(80)
            elif q['sit'] == 1 and not baby: cv.rotate(-50)
            elif foot[1] < -4: cv.rotate(min(48, -foot[1] * .8))
            bare = c.get('barefoot') or (noshoe and sd == noshoe)
            if baby: shape(cv, smooth([(-9, -8), (6, -10), (15, -3), (15, 8), (-8, 9)]), mul(c['top'], 1.1) if not bare else IVORY, 4, depth=4)
            elif bare:
                shape(cv, smooth([(-12, -8), (4, -11), (22, -2), (28, 6), (16, 10), (-12, 10)]), IVORY, 4, depth=4)
                for i in range(3): cv.drawLine(19 + i * 3, 0 + i * 2, 24 + i * 2, 4 + i, P(INK, 1.6, .6))
            else:
                sho = smooth([(-14, -8), (3, -13), (17, -4), (31, 1), (33, 9), (10, 10), (-14, 10)]); shape(cv, sho, c['shoe'], depth=4); cv.drawLine(-13, 8, 31, 8, P(0xFFFFFFFF, 4.6)); cv.drawLine(5, -8, 12, -2, P(0xFFFFFFFF, 2.6)); cv.drawLine(11, -6, 18, 0, P(0xFFFFFFFF, 2.6))
            cv.restore()
    cv.translate(rx, hipy); cv.rotate(q['lean']); br = q['br'] * 1.3; cv.scale(1, 1 + br * .006)
    lift = q['shr'] + br * .8; slope = 13 + (4 if c['kind'] == 'adult' else 0)
    if baby: slope = 9
    S = {-1: (-sh * .84, -tor + slope + 11 - lift), 1: (sh * .84, -tor + slope + 11 - lift)}
    sleeve = c['top'] if c.get('style') != 'apron' else '#F3EDE4'
    def arm(sd):
        a = S[sd]; k = 'R' if sd > 0 else 'L'; tg = (a[0] + q[k][0], a[1] + q[k][1]); A_ = D['ua'] + D['fa']; u_, v_ = q[k][0] * sd / A_, q[k][1] / A_
        el, h = ik(a, tg, D['ua'], D['fa'], sd * clamp(max((u_ - .22) * 7, (-.1 - v_) * 6), -1, 1))
        aw = D['aw'] * (1.15 if big > 1 else 1); an = math.atan2(h[1] - el[1], h[0] - el[0]); w = (h[0] - 7 * math.cos(an), h[1] - 7 * math.sin(an))
        hn = q['hr' if sd > 0 else 'hl']; hx, hy = h[0] + 5 * math.cos(an), h[1] + 5 * math.sin(an)
        short = c.get('short')
        if short: shape(cv, limb([a, el, w], [aw * .8, aw * .72, aw * .6]), IVORY, depth=4); shape(cv, limb([a, (lerp(a[0], el[0], .75), lerp(a[1], el[1], .75))], [aw * 1.14, aw * 1.1]), sleeve, depth=5)
        else:
            if baby: shape(cv, limb([a, el, w], [aw * 1.1, aw * .94, aw * .8]), sleeve, depth=6)
            else:
                ca, sa = math.cos(an), math.sin(an); cr = math.atan2(el[1] - a[1], el[0] - a[0]); bx, by = math.cos(cr) - ca, math.sin(cr) - sa; bl = math.hypot(bx, by); fold = clamp(bl / .9); bx, by = (bx / bl, by / bl) if bl > .05 else (0, 0); long_ = True
                mid = (lerp(a[0], el[0], .45), lerp(a[1], el[1], .45)); f1 = (lerp(el[0], w[0], .34), lerp(el[1], w[1], .34)); tip = (el[0] + bx * aw * .34, el[1] + by * aw * .34)
                un = (-sa * sd, ca * sd); e_ = (w[0] - 9 * ca, w[1] - 9 * sa); wb = (w[0] + 1 * ca + un[0] * aw * .2, w[1] + 1 * sa + un[1] * aw * .2)
                sl_ = union([limb([a, mid, el, f1, e_], [aw * 1.14, aw * 1.0, aw * .9, aw * .92, aw * .78]), limb([el, tip], [aw * .72, aw * .58])]); shape(cv, sl_, sleeve, depth=6)
                cv.save(); cv.clipPath(sl_, skia.ClipOp.kIntersect, True)
                nx, ny = -math.sin(cr), math.cos(cr); q_ = -1 if ny > 0 else 1
                if c.get('stripe'): m_ = (lerp(a[0], el[0], .62), lerp(a[1], el[1], .62)); cv.drawLine(m_[0] - nx * 30, m_[1] - ny * 30, m_[0] + nx * 30, m_[1] + ny * 30, P(INK, 14)); cv.drawLine(m_[0] - nx * 30, m_[1] - ny * 30, m_[0] + nx * 30, m_[1] + ny * 30, P(c['stripe'], 9))
                cv.drawLine(a[0] + nx * q_ * aw * .45, a[1] + ny * q_ * aw * .45, lerp(a[0], el[0], .5) + nx * q_ * aw * .4, lerp(a[1], el[1], .5) + ny * q_ * aw * .4, P(0xFFFFFFFF, 4.4, .30)); cv.restore()
                wr = union([limb([e_, (w[0] + 6 * ca, w[1] + 6 * sa)], [aw * .5, aw * .5]), skia.Path().addCircle(wb[0], wb[1], aw * .36)]); shape(cv, wr, IVORY, depth=3); cuff_after = (e_, wb, ca, sa, an)
                if fold > .2: cv.drawArc(skia.Rect.MakeLTRB(tip[0] - bx * 3 - aw * .4, tip[1] - by * 3 - aw * .4, tip[0] - bx * 3 + aw * .4, tip[1] - by * 3 + aw * .4), math.degrees(math.atan2(-by, -bx)) - 70, 140, False, P(INK, 2.4, .6 * fold))   # elbow bone
                # shoulder point (acromion) and deltoid seam
                cv.drawArc(skia.Rect.MakeLTRB(a[0] - aw * .98, a[1] - aw * .98, a[0] + aw * .98, a[1] + aw * .98), math.degrees(cr) - 60, 120, False, P(INK, 2.2, .2)); cv.drawArc(skia.Rect.MakeLTRB(a[0] - aw * .5, a[1] - aw * .86, a[0] + aw * .5, a[1] + aw * .1), 200, 140, False, P(0xFFFFFFFF, 2.8, .4))
        cuff_after = None if baby or short else cuff_after
        fl = 1 if (sd > 0) != (abs(an) > 1.75) else -1
        if hn in ('point', 'thumb') : fl = 1 if abs(an) < 1.6 else -1
        hand(cv, hx, hy, an, hn, D['hs'] * (1.12 if big > 1 else 1), fl, t=t + sd, baby=baby)
        if cuff_after:   # erase the edge between palm and wrist, then the ribbed cuff on top
            e_, wb, ca, sa, an_ = cuff_after; cv.drawLine(w[0] - 3 * ca, w[1] - 3 * sa, hx + 3 * ca, hy + 3 * sa, P(IVORY, aw * .86)); cv.drawArc(skia.Rect.MakeLTRB(wb[0] - aw * .26, wb[1] - aw * .26, wb[0] + aw * .26, wb[1] + aw * .26), math.degrees(an_) + (20 if sd > 0 else 200), 150, False, P(INK, 2, .55))
            cu = ring(e_[0], e_[1], an_, aw * .44, aw * .86); cc_ = c.get('cuff') or mul(sleeve, .84); shape(cv, cu, cc_, 4.2, depth=3)
            for z in (-.5, 0, .5): px_, py_ = e_[0] - sa * z * aw, e_[1] + ca * z * aw; cv.drawLine(px_ - 3.4 * ca, py_ - 3.4 * sa, px_ + 3.4 * ca, py_ + 3.4 * sa, P(INK, 1.7, .45))
        if c.get('bandage') and sd > 0:
            cv.save(); cv.translate(hx, hy); cv.rotate(math.degrees(an)); cv.scale(D['hs'], D['hs'] * fl); cv.rotate(-62); r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(14, -8, 25, 8), 4, 4); cv.drawRRect(r, P(INK, 4)); cv.drawRRect(r, P('#F2C39A')); cv.drawLine(19, -3, 20, 3, P('#D99A6C', 3)); cv.restore()
        return hx, hy, an
    front = [-1, 1] if not behind else []
    # far arm goes behind the torso only when it is not reaching across
    hands = {}
    if q['L'][0] <= .2 * D['ua']: hands[-1] = arm(-1); front = [1]
    if behind: hands[1] = arm(1); front = []
    if baby:
        p = smooth([(-13, -tor - 3), (-sh * .95, -tor + 9 - lift), (-sh * .98, -tor + 24), (-hip * 1.12, -10), (-hip * .8, 9), (hip * .8, 9), (hip * 1.12, -10), (sh * .98, -tor + 24), (sh * .95, -tor + 9 - lift), (13, -tor - 3)])
        shape(cv, p, c['top'], depth=8); cv.save(); cv.clipPath(p, skia.ClipOp.kIntersect, True); hi = mix(c['top'], 0xFFFFFFFF, .6)
        if c.get('pat') == 'stripe':
            for i in range(5): cv.drawLine(-60, -tor + 14 + i * 14, 60, -tor + 14 + i * 14, P(hi, 5))
        else:
            for i in range(12):
                x, yy = -36 + (i % 4) * 22 + (i // 4 % 2) * 11, -tor + 14 + (i // 4) * 19
                if c.get('pat') == 'dot': cv.drawCircle(x, yy, 4, P(hi))
                else: star(cv, x, yy, 6, hi)
        for sd in (-1, 1): cv.drawLine(sd * sh * .82, -tor + 14 - lift * .6, sd * 8, -tor + 11, P(INK, 2.4, .45))
        cv.restore()
        if not c.get('nobib') and who == 'MILO': pass
    else: torso(cv, c, D, sh, hip, tor, lift, yaw if not behind else 3, behind, t, 0)
    hy = -tor - R * (.92 if not baby else .76)
    cv.save(); cv.translate(math.sin(min(y, 1.5)) * 5, hy + R * .8); cv.rotate(q['tilt'] + tiltadd); cv.translate(0, -R * .8)
    hc = c if not behind else c; head(cv, hc, R, y if not behind else 3, mood, (look[0] * fx, look[1]), talk, t, seed, wet=wet); cv.restore()
    if hold and front:
        cv.save(); hold(cv, S, q, t); cv.restore()
    for sd in front: hands[sd] = arm(sd)
    cv.restore(); return hands
def star(cv, x, y, r, col, ink=False):
    p = poly([(x + (r if i % 2 == 0 else r * .45) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * .45) * math.cos(i * math.pi / 5)) for i in range(10)])
    if ink: cv.drawPath(p, P(INK, 5))
    cv.drawPath(p, P(col))
if __name__ == '__main__':
    s = skia.Surface(1920, 1080); cv = s.getCanvas(); cv.clear(0xFF6FBF5A)
    cv.scale(1.0, 1.0)
    row = [('KID', 'stand', 'normal', .35), ('KID', 'point', 'shout', .5), ('KID', 'sprint', 'panic', .7), ('KID', 'talk2', 'wow', -.3), ('KID', 'stand', 'normal', 3), ('DAD', 'talk', 'normal', .3), ('MOM', 'hug', 'tender', -.2), ('GRANDPA', 'string', 'happy', .4)]
    for i, (w, p, m, y) in enumerate(row):
        cv.save(); cv.translate(130 + i * 238, 480); cv.scale(1.15, 1.15); figure(cv, w, 1.3, p, m, y, talk=.6 if m == 'shout' else None, lt=1); cv.restore()
    row = [('MILO', 'bsit', 'happy', .2), ('OTIS', 'bwave', 'shout', .3), ('B1', 'btalk', 'dry', -.3), ('BAKER', 'ballet', 'closed', .2), ('KID', 'crouch', 'sad', .6), ('KID', 'sitknees', 'tears', .5), ('DUCKMAN', 'panic', 'panic', .1), ('KID', 'thumb', 'happy', .2)]
    for i, (w, p, m, y) in enumerate(row):
        cv.save(); cv.translate(130 + i * 238, 1010); cv.scale(1.1, 1.1); figure(cv, w, 1.3, p, m, y, talk=.8 if m == 'shout' else None, lt=1); cv.restore()
    import sys; s.makeImageSnapshot().save(sys.argv[1], skia.kPNG)
