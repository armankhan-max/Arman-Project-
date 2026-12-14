"""flat 2D cartoon scenes for 'The Most Dangerous Bicycles Ever Sold'"""
import skia, math, numpy as np
from core import *
from scenes import words_at, bg_fill, draw_captions, draw_x, draw_check, overlays

OUT = '#231F1F'
SKIN = '#E9B48A'; SHIRT = '#2F7DD1'; PANTS = '#2B2D42'; SHOE = '#1A1A1A'
STEEL = '#3A3F47'; CHROME = '#C9CED6'; TIRE = '#1E1E22'; WOOD = '#A0662F'; WOOD_D = '#7A4A1E'
GROUND = '#D9C7A8'; GROUND_D = '#BFA882'

def P(): return skia.Path()

def sp(color, w, a=255):
    return paint(color, a, 'stroke', w)

# ------------------------------------------------------------------ primitives
def wheel(c, x, y, r, rot=0.0, tire_w=None, spokes=18, rim=CHROME, tire=TIRE, hub=STEEL, wood=False, a=255):
    tw = tire_w if tire_w is not None else max(10, r * 0.085)
    if wood:
        c.drawCircle(x, y, r, sp(WOOD_D, tw * 1.3, a))
        c.drawCircle(x, y, r - tw * 0.9, sp(WOOD, tw * 0.5, a))
        for i in range(10):
            an = rot + i * math.pi / 5
            c.drawLine(x, y, x + (r - tw) * math.cos(an), y + (r - tw) * math.sin(an), sp(WOOD, max(4, r * 0.05), a))
        c.drawCircle(x, y, r * 0.14, paint(WOOD_D, a))
        return
    c.drawCircle(x, y, r - tw / 2, sp(tire, tw, a))
    c.drawCircle(x, y, r - tw * 1.15, sp(rim, max(3, tw * 0.35), a))
    pk = sp('#9AA0A8', max(1.5, r * 0.008), a)
    for i in range(spokes):
        an = rot + i * 2 * math.pi / spokes
        c.drawLine(x + r * 0.07 * math.cos(an + 1.2), y + r * 0.07 * math.sin(an + 1.2),
                   x + (r - tw * 1.2) * math.cos(an), y + (r - tw * 1.2) * math.sin(an), pk)
    c.drawCircle(x, y, max(6, r * 0.075), paint(hub, a))
    c.drawCircle(x, y, max(3, r * 0.03), paint(CHROME, a))

def tube(c, a, b, w, col=None, a_=255):
    c.drawLine(a[0], a[1], b[0], b[1], sp(col or RED, w, a_))

def ik(h, f, l1, l2, sign=1):
    dx, dy = f[0] - h[0], f[1] - h[1]
    d = math.hypot(dx, dy)
    d = min(d, l1 + l2 - 0.5); d = max(d, abs(l1 - l2) + 0.5)
    base = math.atan2(dy, dx)
    cosv = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)
    th = math.acos(max(-1, min(1, cosv)))
    an = base - sign * th
    return (h[0] + l1 * math.cos(an), h[1] + l1 * math.sin(an))

def limb(c, a, b, l1, l2, sign, w, col, end=None, end_r=0):
    j = ik(a, b, l1, l2, sign)
    p = P(); p.moveTo(*a); p.lineTo(*j); p.lineTo(*b)
    c.drawPath(p, sp(col, w))
    if end: c.drawCircle(b[0], b[1], end_r, paint(end))
    return j

def rider_draw(c, hip, hands, feet, look=0.0, shirt=SHIRT, pants=PANTS, skin=SKIN, hat=None, lean=None, mood='calm', helmet=False, scale=1.0):
    """side-view flat rider facing right. hip/hands/feet in local coords"""
    s = scale
    tl = 250 * s
    hx, hy = hip
    # shoulder: toward hands, up
    if lean is None:
        ang = math.atan2(hands[1] - hy, hands[0] - hx)
        lean = max(-math.pi * 0.62, min(-math.pi * 0.18, ang - 0.55))
    sh = (hx + tl * math.cos(lean), hy + tl * math.sin(lean))
    # back leg first (darker)
    limb(c, hip, feet[1], 210 * s, 205 * s, -1, 46 * s, '#1E2030', end=SHOE, end_r=20 * s)
    # torso
    tp = P(); tp.moveTo(hx, hy); tp.lineTo(*sh)
    c.drawPath(tp, sp(shirt, 92 * s))
    # back arm
    limb(c, (sh[0] - 6 * s, sh[1] + 6 * s), hands, 140 * s, 130 * s, 1, 32 * s, _dark(shirt), end=skin, end_r=15 * s)
    # front leg
    limb(c, hip, feet[0], 210 * s, 205 * s, -1, 48 * s, pants, end=SHOE, end_r=21 * s)
    # head
    hd = (sh[0] + 30 * s * math.cos(lean + 0.9) + 22 * s, sh[1] - 62 * s)
    c.drawLine(sh[0], sh[1], hd[0] - 8 * s, hd[1] + 30 * s, sp(skin, 30 * s))
    c.drawCircle(hd[0], hd[1], 54 * s, paint(skin))
    if helmet:
        hp = P(); hp.addArc(skia.Rect.MakeXYWH(hd[0] - 60 * s, hd[1] - 64 * s, 120 * s, 110 * s), 180, 180); hp.close()
        c.drawPath(hp, paint(YEL))
    elif hat == 'bowler':
        c.drawOval(skia.Rect.MakeXYWH(hd[0] - 70 * s, hd[1] - 46 * s, 140 * s, 22 * s), paint('#1A1A1A'))
        c.drawRoundRect(skia.Rect.MakeXYWH(hd[0] - 44 * s, hd[1] - 96 * s, 88 * s, 60 * s), 30 * s, 30 * s, paint('#1A1A1A'))
    elif hat == 'cap':
        c.drawRoundRect(skia.Rect.MakeXYWH(hd[0] - 52 * s, hd[1] - 62 * s, 104 * s, 40 * s), 20 * s, 20 * s, paint(RED))
        c.drawRoundRect(skia.Rect.MakeXYWH(hd[0] + 20 * s, hd[1] - 36 * s, 60 * s, 12 * s), 6 * s, 6 * s, paint(DRED))
    else:
        c.drawArc(skia.Rect.MakeXYWH(hd[0] - 56 * s, hd[1] - 58 * s, 112 * s, 80 * s), 180, 200, True, paint('#3A2418'))
    # face
    if mood == 'scared':
        c.drawCircle(hd[0] + 26 * s, hd[1] - 4 * s, 9 * s, paint(WHITE)); c.drawCircle(hd[0] + 28 * s, hd[1] - 4 * s, 4 * s, paint(OUT))
        c.drawOval(skia.Rect.MakeXYWH(hd[0] + 22 * s, hd[1] + 16 * s, 20 * s, 24 * s), paint('#7A2222'))
    else:
        c.drawCircle(hd[0] + 28 * s, hd[1] - 4 * s, 6 * s, paint(OUT))
        pm = P(); pm.addArc(skia.Rect.MakeXYWH(hd[0] + 14 * s, hd[1] + 10 * s, 30 * s, 18 * s), 20, 120); c.drawPath(pm, sp(OUT, 4 * s))
    # front arm
    limb(c, sh, hands, 140 * s, 130 * s, 1, 34 * s, shirt, end=skin, end_r=16 * s)
    return sh, hd

def _dark(col):
    cc = col.lstrip('#'); r, g, b = int(cc[0:2], 16), int(cc[2:4], 16), int(cc[4:6], 16)
    return '#%02X%02X%02X' % (int(r * .72), int(g * .72), int(b * .72))

# ------------------------------------------------------------------ bikes (local coords: ground y=0, facing right)
GEO = {
    'safety': dict(R=170, rh=(-300, -170), fh=(300, -170), bb=(-30, -140), seat=(-120, -455), bar=(258, -455), head=((215, -410), (238, -320)), crank=70),
    'ebike': dict(R=170, rh=(-300, -170), fh=(300, -170), bb=(-30, -140), seat=(-120, -455), bar=(258, -470), head=((215, -410), (238, -320)), crank=70),
    'track': dict(R=170, rh=(-290, -170), fh=(300, -170), bb=(-20, -150), seat=(-110, -470), bar=(272, -430), head=((228, -420), (246, -330)), crank=70),
    'penny': dict(R=300, rh=(-380, -62), fh=(70, -300), bb=(70, -300), seat=(18, -655), bar=(118, -670), head=((80, -640), (74, -560)), crank=78),
    'chopper': dict(R=150, rh=(-300, -165), fh=(330, -122), bb=(-40, -125), seat=(-150, -405), bar=(200, -610), head=((232, -380), (252, -290)), crank=64),
    'draisine': dict(R=150, rh=(-290, -150), fh=(290, -150), bb=(0, -150), seat=(-60, -370), bar=(300, -470), head=((300, -360), (300, -470)), crank=0),
    'spin': dict(R=120, rh=(-260, -40), fh=(250, -220), bb=(0, -250), seat=(-130, -505), bar=(215, -540), head=((150, -330), (190, -500)), crank=70),
}

def bike_points(kind, crank_ang):
    g = GEO[kind]
    bb = g['bb']; L = g['crank']
    p1 = (bb[0] + L * math.cos(crank_ang), bb[1] + L * math.sin(crank_ang))
    p2 = (bb[0] - L * math.cos(crank_ang), bb[1] - L * math.sin(crank_ang))
    return g, p1, p2

def bike_draw(c, kind, wrot=0.0, crank_ang=0.0, col=RED, fwrot=None, front_brake=True, battery=False, glow=0.0, lever=None, seat_drop=0.0, crack=0.0, no_front=False):
    g, p1, p2 = bike_points(kind, crank_ang)
    rh, fh, bb, seat = g['rh'], g['fh'], g['bb'], g['seat']
    ht, hb = g['head']
    fr = wrot if fwrot is None else fwrot
    if kind == 'penny':
        wheel(c, rh[0], rh[1], 62, wrot * 4.8, tire_w=12, spokes=10)
        if not no_front: wheel(c, fh[0], fh[1], g['R'], fr, tire_w=20, spokes=36)
        bp = P(); bp.moveTo(ht[0] - 4, ht[1] + 10); bp.cubicTo(-120, -660, -300, -420, rh[0] + 10, rh[1] - 30)
        c.drawPath(bp, sp(STEEL, 26))
        c.drawLine(rh[0] + 10, rh[1] - 30, rh[0], rh[1], sp(STEEL, 14))
        c.drawLine(ht[0], ht[1], fh[0] + 8, fh[1], sp(STEEL, 18))
        # step
        c.drawLine(-230, -300, -200, -300, sp(STEEL, 10))
        # saddle
        c.drawRoundRect(skia.Rect.MakeXYWH(seat[0] - 52, seat[1] - 6, 104, 26), 12, 12, paint('#3A2418'))
        c.drawLine(ht[0], ht[1], g['bar'][0] - 30, g['bar'][1] + 8, sp(STEEL, 12))
        c.drawLine(g['bar'][0] - 60, g['bar'][1] + 10, g['bar'][0] + 8, g['bar'][1], sp(STEEL, 12))
        c.drawCircle(g['bar'][0] + 8, g['bar'][1], 12, paint('#5A3A22'))
        # cranks on hub
        c.drawLine(fh[0], fh[1], p1[0], p1[1], sp(CHROME, 12)); c.drawLine(fh[0], fh[1], p2[0], p2[1], sp('#8A8F96', 12))
        for pp in (p1, p2): c.drawRoundRect(skia.Rect.MakeXYWH(pp[0] - 20, pp[1] - 8, 40, 16), 4, 4, paint('#222'))
        return g, p1, p2
    if kind == 'draisine':
        wheel(c, rh[0], rh[1], g['R'], wrot, wood=True, tire_w=16)
        wheel(c, fh[0], fh[1], g['R'], fr, wood=True, tire_w=16)
        beam = P(); beam.moveTo(-360, -330); beam.cubicTo(-120, -390, 120, -390, 330, -360)
        c.drawPath(beam, sp(WOOD, 38)); c.drawPath(beam, sp(WOOD_D, 6))
        c.drawLine(rh[0], rh[1], rh[0] + 10, -335, sp(WOOD_D, 16)); c.drawLine(fh[0], fh[1], 300, -360, sp(WOOD_D, 16))
        c.drawLine(300, -360, 300, -470, sp(WOOD_D, 16)); c.drawLine(250, -470, 340, -470, sp(WOOD_D, 14))
        c.drawRoundRect(skia.Rect.MakeXYWH(seat[0] - 80, seat[1] - 18, 160, 30), 14, 14, paint('#5A3A22'))
        c.drawRoundRect(skia.Rect.MakeXYWH(120, -420, 80, 40), 10, 10, paint('#5A3A22'))  # arm rest
        return g, p1, p2
    if kind == 'spin':
        # base + legs
        c.drawRoundRect(skia.Rect.MakeXYWH(-330, -34, 220, 34), 16, 16, paint('#2A2A2E'))
        c.drawRoundRect(skia.Rect.MakeXYWH(140, -34, 220, 34), 16, 16, paint('#2A2A2E'))
        c.drawLine(-220, -30, -40, -250, sp('#2F3136', 46))
        c.drawLine(250, -30, 40, -250, sp('#2F3136', 46))
        # flywheel housing
        c.drawCircle(fh[0], fh[1], g['R'], paint('#C8CCD2'))
        c.drawCircle(fh[0], fh[1], g['R'] * 0.72, paint('#DADDE2'))
        for i in range(3):
            an = wrot * 2 + i * 2.1
            c.drawLine(fh[0], fh[1], fh[0] + 70 * math.cos(an), fh[1] + 70 * math.sin(an), sp('#A8ADB5', 8))
        c.drawCircle(fh[0], fh[1], 16, paint('#555'))
        # front post to bars
        c.drawLine(80, -300, ht[1] if False else 190, -500, sp('#2F3136', 40))
        c.drawLine(190, -500, g['bar'][0], g['bar'][1], sp('#2F3136', 22))
        c.drawRoundRect(skia.Rect.MakeXYWH(g['bar'][0] - 30, g['bar'][1] - 14, 70, 28), 12, 12, paint('#1A1A1A'))
        # screen
        c.save(); c.translate(205, -600); c.rotate(-12)
        c.drawRoundRect(skia.Rect.MakeXYWH(-70, -50, 140, 92), 10, 10, paint('#111'))
        c.drawRoundRect(skia.Rect.MakeXYWH(-62, -42, 124, 76), 6, 6, paint('#E5322B' if glow > 0 else '#2D3A55'))
        c.restore()
        # seat post (can crack/drop)
        post_top = (-115, -470 + seat_drop)
        c.drawLine(-60, -260, -100, -420, sp('#2F3136', 40))
        if crack < 1:
            c.drawLine(-100, -420, post_top[0], post_top[1], sp('#9AA0A8', 22))
        c.save(); c.translate(0, seat_drop); c.rotate(seat_drop * 0.08)
        c.drawRoundRect(skia.Rect.MakeXYWH(seat[0] - 62, seat[1] + 18, 124, 30), 14, 14, paint('#111'))
        c.restore()
        if 0 < crack:
            k = min(1, crack)
            cp = P(); cx_, cy_ = -103, -428
            cp.moveTo(cx_ - 16, cy_ - 4); cp.lineTo(cx_ - 4, cy_ + 3); cp.lineTo(cx_ + 2, cy_ - 6); cp.lineTo(cx_ + 18, cy_ + 2)
            c.drawPath(cp, sp('#FFFFFF', 4, 255 * k)); c.drawPath(cp, sp(RED, 2, 255 * k))
        # crank
        c.drawCircle(bb[0], bb[1], 36, paint('#555'))
        c.drawLine(bb[0], bb[1], p1[0], p1[1], sp('#888', 12)); c.drawLine(bb[0], bb[1], p2[0], p2[1], sp('#666', 12))
        for pp in (p1, p2): c.drawRoundRect(skia.Rect.MakeXYWH(pp[0] - 22, pp[1] - 8, 44, 16), 4, 4, paint('#222'))
        return g, p1, p2
    # ---- diamond / chopper / ebike / track
    R = g['R']
    fat = 1.5 if kind == 'ebike' else 1.0
    wheel(c, rh[0], rh[1], R if kind != 'chopper' else 165, wrot, tire_w=(16 if kind != 'chopper' else 22) * fat, spokes=20 if kind != 'track' else 24)
    if not no_front: wheel(c, fh[0], fh[1], R if kind != 'chopper' else 122, fr * (1.35 if kind == 'chopper' else 1), tire_w=(16 if kind != 'chopper' else 22) * fat, spokes=20 if kind != 'track' else 24)
    tw = 20
    # disc rotor (front)
    if kind in ('safety', 'ebike') and front_brake:
        c.drawCircle(fh[0], fh[1], 48, sp('#A9AEB5', 10))
    # chain
    c.drawLine(bb[0], bb[1] - 36, rh[0], rh[1] - 18, sp('#555', 5)); c.drawLine(bb[0], bb[1] + 36, rh[0], rh[1] + 18, sp('#555', 5))
    if kind == 'chopper':
        tube(c, rh, bb, tw, col); tube(c, bb, hb, tw + 4, col)
        tube(c, (-80, -330), ht, tw, col)
        tube(c, rh, (-110, -330), tw - 4, col); tube(c, bb, (-110, -330), tw, col)
        tube(c, hb, fh, 16, CHROME)
        # ape hanger bars
        bp = P(); bp.moveTo(ht[0], ht[1]); bp.lineTo(ht[0] + 10, ht[1] - 40); bp.cubicTo(ht[0] - 20, -560, g['bar'][0] - 10, -620, g['bar'][0] - 40, -600)
        c.drawPath(bp, sp(CHROME, 14))
        c.drawRoundRect(skia.Rect.MakeXYWH(g['bar'][0] - 70, g['bar'][1] - 2, 50, 22), 10, 10, paint('#111'))
        # long seat + sissy bar
        c.drawLine(-330, -400, -360, -560, sp(CHROME, 12)); c.drawLine(-360, -560, -300, -560, sp(CHROME, 12)); c.drawLine(-300, -560, -300, -405, sp(CHROME, 12))
        c.drawRoundRect(skia.Rect.MakeXYWH(-360, -420, 330, 46), 22, 22, paint('#111'))
        c.drawRoundRect(skia.Rect.MakeXYWH(-350, -414, 310, 14), 7, 7, paint('#3A3A3A'))
        # gear lever (stick shift) on top tube
        lx, ly = 70, -352
        glowc = RED if (lever or 0) > 0 else '#111'
        if lever:
            c.drawCircle(lx, ly - 58, 46 + 10 * math.sin(lever * 12), paint(RED, 90 * min(1, lever)))
        c.drawLine(lx, ly, lx + 6, ly - 58, sp(CHROME, 12))
        c.drawCircle(lx + 6, ly - 62, 16, paint(glowc))
        c.drawRoundRect(skia.Rect.MakeXYWH(lx - 40, ly - 12, 80, 24), 8, 8, paint('#222'))
    else:
        top = (seat[0] + 15, seat[1] + 45)
        tube(c, rh, bb, tw - 6, col); tube(c, bb, top, tw, col); tube(c, top, ht, tw - 2, col); tube(c, bb, hb, tw + 4, col)
        tube(c, rh, (top[0] + 6, top[1] + 10), tw - 8, col); tube(c, ht, hb, tw + 6, _dark(col) if col.startswith('#') else col)
        tube(c, hb, fh, 15, CHROME if kind == 'track' else '#2A2A2E')
        # seat post + saddle
        c.drawLine(top[0], top[1], seat[0], seat[1] + 12, sp('#888', 12))
        sp_ = P(); sp_.moveTo(seat[0] - 64, seat[1]); sp_.cubicTo(seat[0] - 20, seat[1] - 18, seat[0] + 40, seat[1] - 8, seat[0] + 58, seat[1] + 6)
        sp_.lineTo(seat[0] - 60, seat[1] + 18); sp_.close(); c.drawPath(sp_, paint('#111'))
        # stem + bars
        c.drawLine(ht[0], ht[1], ht[0] + 10, ht[1] - 32, sp('#888', 12))
        if kind == 'track':
            bp = P(); bp.moveTo(ht[0] + 6, ht[1] - 30); bp.lineTo(g['bar'][0] + 10, g['bar'][1] - 10)
            bp.cubicTo(g['bar'][0] + 60, g['bar'][1], g['bar'][0] + 50, g['bar'][1] + 70, g['bar'][0] + 10, g['bar'][1] + 60)
            c.drawPath(bp, sp('#222', 14))
        else:
            c.drawLine(ht[0] + 10, ht[1] - 32, g['bar'][0], g['bar'][1], sp('#222', 14))
            c.drawRoundRect(skia.Rect.MakeXYWH(g['bar'][0] - 10, g['bar'][1] - 11, 46, 22), 10, 10, paint('#111'))
            if front_brake:  # brake lever
                c.drawLine(g['bar'][0] + 18, g['bar'][1] + 6, g['bar'][0] + 52, g['bar'][1] + 38, sp('#777', 7))
        if kind == 'ebike' or battery:
            c.save(); c.translate((bb[0] + hb[0]) / 2, (bb[1] + hb[1]) / 2); c.rotate(math.degrees(math.atan2(hb[1] - bb[1], hb[0] - bb[0])))
            if glow > 0:
                c.drawRoundRect(skia.Rect.MakeXYWH(-130, -58, 260, 72), 18, 18, paint('#FF5A1F', 200 * min(1, glow), blur=26))
            c.drawRoundRect(skia.Rect.MakeXYWH(-120, -50, 240, 56), 14, 14, paint('#2A2A2E'))
            c.drawRoundRect(skia.Rect.MakeXYWH(-110, -44, 60, 12), 6, 6, paint(GREEN if glow <= 0 else RED))
            c.restore()
            c.drawCircle(rh[0], rh[1], 40, paint('#2A2A2E'))
    # crank + chainring
    c.drawCircle(bb[0], bb[1], 40, sp('#777', 8))
    c.drawLine(bb[0], bb[1], p1[0], p1[1], sp(CHROME, 12)); c.drawLine(bb[0], bb[1], p2[0], p2[1], sp('#8A8F96', 12))
    for pp in (p1, p2): c.drawRoundRect(skia.Rect.MakeXYWH(pp[0] - 22, pp[1] - 8, 44, 16), 4, 4, paint('#222'))
    return g, p1, p2

def rider_on(c, kind, g, p1, p2, t=0, **kw):
    seat = g['seat']; bar = g['bar']
    hip = (seat[0] + 4, seat[1] - 18)
    hands = (bar[0] + (8 if kind != 'chopper' else -50), bar[1] + (0 if kind != 'chopper' else 8))
    if kind == 'draisine':
        # feet run on the ground alternately
        ph = t * 3.2
        f1 = (-40 + 130 * math.sin(ph), -8 - max(0, 60 * math.cos(ph)))
        f2 = (-40 - 130 * math.sin(ph), -8 - max(0, -60 * math.cos(ph)))
        return rider_draw(c, hip, hands, (f1, f2), **kw)
    if kind == 'penny':
        hip = (seat[0] + 6, seat[1] - 16)
    return rider_draw(c, hip, hands, (p1, p2), **kw)

# ------------------------------------------------------------------ fx
def flame(c, x, y, s, t, seed=0, a=255):
    rng = (seed * 7.13) % 1
    for layer, (col, sc) in enumerate([('#E5322B', 1.0), ('#FF7A1A', 0.74), ('#FFC72C', 0.48), ('#FFF3B0', 0.24)]):
        fl = 1 + 0.12 * math.sin(t * 13 + seed * 3 + layer) + 0.07 * math.sin(t * 23 + seed)
        hh = 220 * s * sc * fl; ww = 120 * s * sc
        sway = math.sin(t * 6 + seed * 2 + layer * 0.6) * 22 * s * sc
        p = P()
        p.moveTo(x - ww / 2, y)
        p.cubicTo(x - ww * 0.75, y - hh * 0.45, x - ww * 0.1 + sway * 0.5, y - hh * 0.6, x + sway, y - hh)
        p.cubicTo(x + ww * 0.25 + sway * 0.4, y - hh * 0.55, x + ww * 0.8, y - hh * 0.4, x + ww / 2, y)
        p.close()
        c.drawPath(p, paint(col, a * (0.92 if layer else 0.85)))

def smoke(c, x, y, s, t, n=6, a=150, col='#3A3A3A', rise=320):
    for i in range(n):
        ph = (t * 0.45 + i / n) % 1
        r = (40 + 90 * ph) * s
        c.drawCircle(x + math.sin(i * 2.1 + t) * 40 * s * ph, y - ph * rise * s, r, paint(col, a * (1 - ph) * min(1, ph * 4)))

def sparks(c, x, y, t, t0, n=14, r=160, col=YEL):
    if t < t0: return
    k = prog(t, t0, 0.45)
    if k >= 1: return
    for i in range(n):
        an = i * 2 * math.pi / n + 0.3 * math.sin(i * 7)
        r1 = r * e_out(k) * (0.6 + 0.4 * ((i * 37) % 10) / 10)
        r0 = r1 * 0.55
        c.drawLine(x + r0 * math.cos(an), y + r0 * math.sin(an), x + r1 * math.cos(an), y + r1 * math.sin(an), sp(col, 7 * (1 - k)))

def burst(c, x, y, t, t0, r=150, col=WHITE):
    if t < t0: return
    k = prog(t, t0, 0.3)
    if k >= 1: return
    c.drawCircle(x, y, r * e_out(k), paint(col, 230 * (1 - k)))
    sparks(c, x, y, t, t0, 16, r * 1.6, YEL)

def speed_lines(c, t, y0, y1, a=120, col='#BFA882', n=9, speed=2400):
    for i in range(n):
        yy = lerp(y0, y1, i / max(1, n - 1)) + math.sin(i * 3.1) * 20
        L = 160 + (i * 53) % 180
        x = W + 200 - ((t * speed + i * 397) % (W + 600))
        c.drawLine(x, yy, x + L, yy, sp(col, 6, a))

def ground(c, y, t, speed=0.0, col=GROUND, dash=GROUND_D):
    c.drawRect(skia.Rect.MakeXYWH(0, y, W, H - y), paint(col))
    c.drawLine(0, y, W, y, sp(dash, 6))
    off = (t * speed) % 240
    for i in range(-1, 10):
        x = i * 240 - off
        c.drawLine(x, y + 60, x + 120, y + 60, sp('#FFFFFF', 8, 150))

def shake_off(t, t0, amp=18, dur=0.35):
    if t < t0 or t > t0 + dur: return 0.0, 0.0
    k = 1 - (t - t0) / dur
    return math.sin(t * 95) * amp * k, math.cos(t * 77) * amp * k

def title_pill(c, t, p, y=92, bg=YEL, fg=INK):
    if p.get('title'): pill(c, p['title'], W / 2, y, 44, bg, fg, sc=pop(t, 0.0))

def tag(c, s, x, y, t, at, bg=RED, fg=WHITE, size=40, rot=0):
    pill(c, s, x, y, size, bg, fg, sc=pop(t, at), rot=rot)

# ================================================================== HEADER (wheel stops, rider goes over the bars)
def toon_header(c, t, d, p, X):
    kind = p.get('kind', 'penny')
    bg = p.get('bg', 'cream')
    if bg == 'cream': c.clear(C(CREAM))
    else: bg_fill(c, t, d, bg, X)
    gy = 900
    th = words_at(X, p.get('hit_at'), d * 0.4)
    moving = t < th
    spd = 1500
    ox, oy = shake_off(t, th + 0.42, 22)
    c.save(); c.translate(ox, oy)
    ground(c, gy, min(t, th), spd)
    g = GEO[kind]
    sc_ = p.get('s', 0.95 if kind != 'penny' else 0.82)
    bx = p.get('x', 760)
    fx = bx + (g['fh'][0] + g['R'] * (0 if kind != 'chopper' else 0)) * sc_
    contact = (bx + g['fh'][0] * sc_, gy)
    cause = p.get('cause', 'rock')
    # obstacle scrolls in to the contact point at th
    if cause == 'rock':
        rx = contact[0] + 40 + (th - t) * spd if t < th else contact[0] + 40
        if rx < W + 100:
            rp = P(); rp.moveTo(rx - 50, gy); rp.cubicTo(rx - 50, gy - 60, rx + 40, gy - 70, rx + 55, gy); rp.close()
            c.drawPath(rp, paint('#8C8478')); c.drawPath(rp, sp('#6B645A', 5))
    if moving:
        speed_lines(c, t, gy - 650, gy - 120, 110)
    # the front wheel stops; frame + rider pitch forward about the front hub
    hub = (bx + g['fh'][0] * sc_, gy + g['fh'][1] * sc_)
    ang = 0.0
    if t >= th:
        k = prog(t, th, 0.32)
        ang = 68 * e_in(k)
        if t > th + 0.62:
            ang = 68 * (1 - e_in(prog(t, th + 0.62, 0.38)))
    wrot = min(t, th) * spd / (g['R'] * sc_)
    cr = min(t, th) * 7.0
    if kind == 'penny': cr = wrot
    c.save()
    c.translate(hub[0], hub[1]); c.rotate(ang); c.translate(-hub[0], -hub[1])
    c.translate(bx, gy); c.scale(sc_, sc_)
    gg, p1, p2 = bike_draw(c, kind, wrot, cr, col=p.get('col', RED), no_front=True)
    c.restore()
    c.save(); c.translate(bx, gy); c.scale(sc_, sc_)
    fr_ = g['R'] if kind != 'chopper' else 122
    wheel(c, g['fh'][0], g['fh'][1], fr_, wrot, tire_w=20 if kind == 'penny' else (24 if kind == 'ebike' else 16), spokes=36 if kind == 'penny' else 20)
    c.restore()
    # rider rides with the bike, then is launched over the bars and lands head-first
    seat = gg['seat']; bar = gg['bar']
    hipl = (seat[0] + 6, seat[1] - 16)
    keyp = [hipl, (hipl[0] + 60, hipl[1] - 390), (hipl[0] + 150, hipl[1] - 300), (bar[0], bar[1] + 20), (hipl[0] + 210, hipl[1] - 330)]
    def xf(q, rg, tx_, ty_):
        vx = bx + sc_ * q[0] - hub[0]; vy = gy + sc_ * q[1] - hub[1]
        ca, sa = math.cos(math.radians(rg)), math.sin(math.radians(rg))
        return (hub[0] + vx * ca - vy * sa + tx_, hub[1] + vx * sa + vy * ca + ty_)
    c.save()
    rang = ang; tx = ty = 0
    if t > th + 0.1:
        k2 = prog(t, th + 0.1, 0.5)
        a0 = 68 * e_in(prog(th + 0.1, th, 0.32))
        RE = 100
        rang = lerp(a0, RE, e_out(k2))
        tx = 140 * e_out(k2)
        tyf = (gy - 14) - max(xf(q, RE, 140, 0)[1] for q in keyp)
        ty = tyf * e_in(k2) - 90 * math.sin(math.pi * min(1, k2 * 1.1))
        low = max(xf(q, rang, tx, ty)[1] for q in keyp)
        if low > gy - 14: ty -= low - (gy - 14)
    c.translate(hub[0] + tx, hub[1] + ty); c.rotate(rang); c.translate(-hub[0], -hub[1])
    c.translate(bx, gy); c.scale(sc_, sc_)
    rider_on(c, kind, gg, p1, p2, t, hat=p.get('hat'), mood='scared' if t > th else 'calm', shirt=p.get('shirt', SHIRT), helmet=p.get('helmet', False))
    c.restore()
    c.restore()
    contact = (hub[0], gy)
    # cause markers
    if cause == 'qr' and t >= th - 0.05:
        burst(c, contact[0], gy - g['R'] * sc_, t, th, 120, '#FFFFFF')
        tag(c, 'LEVER JAMS IN THE ROTOR', contact[0], gy - g['R'] * sc_ - 200, t, th + 0.05, RED, WHITE, 40)
    if cause == 'brake' and t >= th - 0.05:
        burst(c, contact[0], gy - g['R'] * sc_, t, th, 120, '#FFFFFF')
        tag(c, 'FRONT WHEEL GRABS', contact[0], gy - g['R'] * sc_ - 200, t, th + 0.05, RED, WHITE, 40)
    if cause == 'rock':
        burst(c, contact[0] + 30, gy - 40, t, th, 110, '#FFFFFF')
    # landing impact
    if t > th + 0.5:
        lp = xf(keyp[1], 100, 140, (gy - 14) - max(xf(q, 100, 140, 0)[1] for q in keyp))
        burst(c, lp[0], gy - 30, t, th + 0.6, 170, '#FFFFFF')
    if p.get('label'):
        la = words_at(X, p.get('label_at'), th + 0.55)
        marker(c, p['label'], W * 0.74, 230, 92, RED, -6, prog_=e_out(prog(t, la, 0.4)))
    title_pill(c, t, p)

# ================================================================== PENNY-FARTHING explainers
def toon_penny(c, t, d, p, X):
    mode = p.get('mode', 'size')
    c.clear(C(CREAM))
    gy = 930
    if mode == 'size':
        k = pop(t, 0.0, 0.45)
        sc_ = 0.78 * k
        cx = 820
        c.save(); c.translate(cx, gy); c.scale(sc_, sc_)
        g, p1, p2 = bike_draw(c, 'penny', t * 0.6, t * 0.6)
        if p.get('rider', True):
            rider_on(c, 'penny', g, p1, p2, t, hat='bowler', shirt='#7A2E2E')
        c.restore()
        ground(c, gy, 0)
        # dimension line for the wheel height
        kd = e_out(prog(t, words_at(X, p.get('dim_at'), 0.6), 0.5))
        if kd > 0:
            x = cx + (70 + 300 + 70) * sc_
            ytop = gy - 600 * sc_
            c.drawLine(x, gy, x, lerp(gy, ytop, kd), sp(RED, 8))
            c.drawLine(x - 26, gy, x + 26, gy, sp(RED, 8))
            if kd > 0.95:
                c.drawLine(x - 26, ytop, x + 26, ytop, sp(RED, 8))
                pill(c, p.get('dim', 'UP TO ~5 FT'), x + 150, (gy + ytop) / 2, 46, RED, WHITE, sc=pop(t, words_at(X, p.get('dim_at'), 0.6) + 0.45))
        if p.get('pedal_at') is not None:
            ka = words_at(X, p.get('pedal_at'), 1.0)
            hx, hy = cx + 70 * sc_, gy - 300 * sc_
            c.drawCircle(hx, hy, 110 * (1 + 0.06 * math.sin(t * 8)), sp(YEL, 10, 255 * clamp((t - ka) * 4)))
            arrow(c, 380, 330, hx - 110, hy - 30, e_out(prog(t, ka, 0.4)), RED, sw=10)
            pill(c, 'PEDALS BOLTED TO THE WHEEL', 400, 270, 40, INK, WHITE, sc=pop(t, ka))
        if p.get('seat_at') is not None:
            ka = words_at(X, p.get('seat_at'), 1.0)
            sx, sy = cx + 18 * sc_, gy - 700 * sc_
            arrow(c, 1440, 230, sx + 70, sy + 60, e_out(prog(t, ka, 0.4)), RED, sw=10, curve=0.2)
            pill(c, 'RIDER ABOVE THE AXLE', 1480, 180, 40, RED, WHITE, sc=pop(t, ka))
            pe = sp(RED, 5); pe.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
            if t > ka: c.drawLine(cx + 70 * sc_, sy + 40, cx + 70 * sc_, lerp(sy + 40, gy - 300 * sc_, e_out(prog(t, ka, 0.6))), pe)
    elif mode == 'turn':
        # one pedal turn = one wheel turn. small wheel vs big wheel distance
        ka = words_at(X, p.get('go_at'), 0.5)
        u = e_io(prog(t, ka, 1.6))
        rows = [(330, 60, 'SMALL WHEEL', '#7FB6E8'), (880, 230, 'GIANT WHEEL', RED)]
        for i, (yy, r, lab, col) in enumerate(rows):
            k = pop(t, 0.1 + i * 0.25, 0.4)
            if k <= 0: continue
            x0 = 260
            dist = 2 * math.pi * r * u * 0.6
            c.drawLine(120, yy, W - 120, yy, sp(GROUND_D, 6))
            c.drawLine(x0, yy + 30, x0 + dist, yy + 30, sp(col, 14))
            wx = x0 + r + dist
            wheel(c, wx, yy - r, r * k, u * 2 * math.pi * 0.6 + 0.2, tire_w=max(10, r * 0.07), spokes=16 if r < 100 else 32)
            # crank on hub
            an = u * 2 * math.pi * 0.6
            c.drawLine(wx, yy - r, wx + 50 * math.cos(an), yy - r + 50 * math.sin(an), sp(INK, 10))
            pill(c, lab, x0 + 60, yy + 95, 34, col, WHITE if col == RED else INK, sc=k)
        pill(c, '1 PEDAL TURN = 1 WHEEL TURN', W / 2, 110, 46, YEL, INK, sc=pop(t, 0.05))
        if u > 0.9:
            marker(c, 'way faster!', 1640, 520, 80, RED, -8, prog_=e_out(prog(t, ka + 1.5, 0.4)))
    elif mode == 'legs':
        # downhill coasting with legs over the handlebars
        c.save(); c.translate(W / 2, H / 2 + 60); c.rotate(14); c.translate(-W / 2, -(H / 2 + 60))
        ground(c, gy - 80, t, 1800)
        sc_ = 0.6
        c.translate(860, gy - 80); c.scale(sc_, sc_)
        g, p1, p2 = bike_draw(c, 'penny', t * 4, 0)
        seat = g['seat']; bar = g['bar']
        hip = (seat[0] + 8, seat[1] - 18)
        feet = ((bar[0] + 170, bar[1] + 40), (bar[0] + 150, bar[1] + 60))
        rider_draw(c, hip, (bar[0] + 8, bar[1]), feet, hat='bowler', shirt='#7A2E2E', lean=-math.pi * 0.62)
        c.restore()
        speed_lines(c, t, 200, 800, 140, '#BFA882', 10, 3000)
        tag(c, 'LEGS OVER THE BARS', W / 2, 120, t, words_at(X, p.get('l_at'), 0.3), RED, WHITE, 46)
        ka = words_at(X, p.get('f_at'), d * 0.6)
        marker(c, 'land feet-first?', 1450, 860, 62, INK, -5, prog_=e_out(prog(t, ka, 0.45)), shadow=False)
    elif mode == 'rover':
        # penny vs safety side by side
        for i, kind in enumerate(('penny', 'safety')):
            at = 0.05 if i == 0 else words_at(X, p.get('b_at'), 0.6)
            k = pop(t, at, 0.4)
            if k <= 0: continue
            cx = 560 if i == 0 else 1380
            sc_ = (0.7 if kind == 'penny' else 0.88) * k
            c.save(); c.translate(cx, gy); c.scale(sc_, sc_)
            g, p1, p2 = bike_draw(c, kind, t * 2, t * 2, col='#2F7DD1')
            rider_on(c, kind, g, p1, p2, t, hat='bowler', shirt='#7A2E2E' if kind == 'penny' else '#3D6B3D')
            c.restore()
            pill(c, 'PENNY-FARTHING' if i == 0 else 'ROVER "SAFETY" (1885)', cx, 110, 40, RED if i == 0 else GREEN, WHITE, sc=k)
            if i == 0: draw_x(c, cx + 220, 300, 60, t, words_at(X, p.get('x_at'), d * 0.7))
            else: draw_check(c, cx + 240, 300, 60, t, at + 0.5)
        ground(c, gy, 0)
        # centre of mass markers
        for i, (cx, cy) in enumerate(((560 + 15, gy - 470), (1380 - 60, gy - 360))):
            at = words_at(X, p.get('m_at'), 1.2)
            kk = pop(t, at + 0.2 * i, 0.3)
            if kk > 0:
                c.drawCircle(cx, cy, 26 * kk, paint(YEL)); c.drawCircle(cx, cy, 26 * kk, sp(INK, 5))
                c.drawLine(cx - 26 * kk, cy, cx + 26 * kk, cy, sp(INK, 4)); c.drawLine(cx, cy - 26 * kk, cx, cy + 26 * kk, sp(INK, 4))
        if t > words_at(X, p.get('m_at'), 99):
            pill(c, 'LOW + BETWEEN THE WHEELS', 1380, 980, 36, GREEN, WHITE, sc=pop(t, words_at(X, p.get('m_at'), 1.2) + 0.3))

# ================================================================== QUICK RELEASE close-up
def toon_qr(c, t, d, p, X):
    radial_bg(c, '#2A2F3A', '#0F1218')
    cx, cy = W / 2 - 40, H / 2 + 40
    ts = words_at(X, p.get('swing_at'), d * 0.35)
    tl = words_at(X, p.get('lock_at'), d * 0.65)
    spin = 0 if t > tl else 1
    rot = (min(t, tl)) * 5.0
    # fork leg
    c.drawLine(cx - 40, -40, cx - 10, cy - 10, sp('#5A6070', 70))
    # rotor
    r = 300
    c.save(); c.translate(cx, cy); c.rotate(math.degrees(rot))
    c.drawCircle(0, 0, r, paint('#B9BEC6'))
    c.drawCircle(0, 0, r - 46, paint('#2A2F3A'))
    for i in range(6):
        c.save(); c.rotate(i * 60)
        pp = P(); pp.moveTo(60, -22); pp.lineTo(r - 40, -40); pp.lineTo(r - 40, 40); pp.lineTo(60, 22); pp.close()
        c.drawPath(pp, paint('#B9BEC6'))
        c.restore()
    for i in range(24):
        an = i * 2 * math.pi / 24
        c.drawCircle((r - 23) * math.cos(an), (r - 23) * math.sin(an), 9, paint('#2A2F3A'))
    c.drawCircle(0, 0, 70, paint('#5A5F68'))
    c.restore()
    if spin and t < tl:
        for i in range(3):
            a0 = -t * 300 + i * 120
            pa = P(); pa.addArc(skia.Rect.MakeXYWH(cx - r - 30, cy - r - 30, 2 * r + 60, 2 * r + 60), a0, 40)
            c.drawPath(pa, sp('#FFFFFF', 6, 90))
    # hub axle
    c.drawCircle(cx, cy, 44, paint('#2A2A2E'))
    # QR lever: pivots at hub, swings open (angle) towards rotor
    k1 = e_out(prog(t, 0.2, 0.5))
    ksw = e_in(prog(t, ts, max(0.3, tl - ts)))
    ang = lerp(-160, -60, k1) + lerp(0, 105, ksw)
    c.save(); c.translate(cx, cy); c.rotate(ang)
    lp = P(); lp.moveTo(0, -18); lp.lineTo(330, -34); lp.cubicTo(370, -34, 370, 34, 330, 34); lp.lineTo(0, 18); lp.close()
    c.drawPath(lp, paint('#1A1A1A')); c.drawPath(lp, sp('#4A4A4A', 4))
    c.restore()
    c.drawCircle(cx, cy, 22, paint(CHROME))
    if t >= tl:
        sparks(c, cx + 230, cy + 170, t, tl, 18, 220)
        burst(c, cx + 220, cy + 160, t, tl, 140)
        tag(c, 'WHEEL STOPS DEAD', W / 2 + 420, 200, t, tl + 0.1, RED, WHITE, 52, -4)
    pill(c, p.get('title', 'QUICK RELEASE LEVER'), 430, 130, 44, YEL, INK, sc=pop(t, 0.05))
    if t > ts and t < tl:
        tag(c, 'LEFT OPEN', 1480, 820, t, ts, WHITE, INK, 40)
    tag(c, 'DISC BRAKE ROTOR', 1500, 560, t, words_at(X, p.get('rotor_at'), 0.6), INK, WHITE, 36)

# ================================================================== BATTERY: thermal runaway
def cell(c, x, y, w, h, heat, t, i):
    col = '#3B82C4'
    if heat > 0:
        r = int(lerp(59, 229, min(1, heat))); g_ = int(lerp(130, 50, min(1, heat))); b = int(lerp(196, 43, min(1, heat)))
        col = '#%02X%02X%02X' % (r, g_, b)
    if heat > 0.3:
        c.drawRoundRect(skia.Rect.MakeXYWH(x - 14, y - 14, w + 28, h + 28), 22, 22, paint('#FF6A00', 160 * min(1, heat), blur=18))
    c.drawRoundRect(skia.Rect.MakeXYWH(x, y, w, h), 14, 14, paint(col))
    c.drawRoundRect(skia.Rect.MakeXYWH(x + w * 0.3, y - 10, w * 0.4, 14), 4, 4, paint('#9AA0A8'))
    c.drawRect(skia.Rect.MakeXYWH(x + 8, y + 10, 10, h - 20), paint('#FFFFFF', 60))
    if heat > 1.05:
        flame(c, x + w / 2, y, 0.55 * min(1.6, heat - 0.2), t, i)

def toon_battery(c, t, d, p, X):
    mode = p.get('mode', 'runaway')
    radial_bg(c, '#2A2526', '#0C0B0B')
    if mode == 'runaway':
        cols, rows = 7, 3
        w, h, gx, gyy = 120, 230, 30, 40
        tw_ = cols * w + (cols - 1) * gx; th_ = rows * h + (rows - 1) * gyy
        x0 = W / 2 - tw_ / 2; y0 = H / 2 - th_ / 2 + 70
        rrect(c, x0 - 50, y0 - 60, tw_ + 100, th_ + 110, 30, '#1E1E22')
        c.drawRoundRect(skia.Rect.MakeXYWH(x0 - 50, y0 - 60, tw_ + 100, th_ + 110), 30, 30, sp('#55595F', 6))
        t0 = words_at(X, p.get('hot_at'), 0.6)
        start = (1, 1)
        rate = p.get('rate', 2.6)
        for r in range(rows):
            for q in range(cols):
                dist = math.hypot(q - start[0], (r - start[1]) * 1.1)
                heat = max(0.0, (t - t0) * rate * 0.55 - dist * 0.55) if t > t0 else 0
                if (q, r) == start and t > t0: heat = max(heat, min(1.4, (t - t0) * 1.6))
                cell(c, x0 + q * (w + gx), y0 + r * (h + gyy), w, h, heat, t, q * 3 + r)
        kmax = max(0.0, (t - t0) * rate * 0.55)
        if kmax > 2.2:
            smoke(c, W / 2, y0 - 40, 2.2, t, 8, 120)
        # temperature readout
        temp = int(25 + 600 * clamp((t - t0) / max(0.8, d - t0 - 0.3))) if t > t0 else 25
        pill(c, f'{temp}°C', 1660, 140, 54, RED if temp > 120 else '#3B82C4', WHITE, sc=pop(t, 0.2))
        tag(c, 'ONE DAMAGED CELL', x0 + w * 1.5 + gx, y0 - 120, t, t0 + 0.1, YEL, INK, 38)
        tag(c, 'THERMAL RUNAWAY', W / 2, 1010, t, words_at(X, p.get('run_at'), d * 0.6), RED, WHITE, 56)
    elif mode == 'room':
        # apartment cross-section: door on left, e-bike charging beside it, person on the right
        c.clear(C('#2B2B33'))
        c.drawRect(skia.Rect.MakeXYWH(120, 160, W - 240, 760), paint('#E8DCC8'))
        c.drawRect(skia.Rect.MakeXYWH(120, 840, W - 240, 80), paint('#B89A74'))
        # door
        c.drawRect(skia.Rect.MakeXYWH(200, 430, 220, 410), paint('#8C5A2E')); c.drawCircle(390, 640, 12, paint(YEL))
        pill(c, 'EXIT', 310, 400, 30, GREEN, WHITE, sc=pop(t, 0.1))
        # window + bed
        c.drawRect(skia.Rect.MakeXYWH(1380, 300, 300, 220), paint('#9CC8E8')); c.drawRect(skia.Rect.MakeXYWH(1380, 300, 300, 220), sp('#FFFFFF', 12))
        c.drawRoundRect(skia.Rect.MakeXYWH(1240, 700, 520, 140), 20, 20, paint('#5A7BB5'))
        c.drawRoundRect(skia.Rect.MakeXYWH(1250, 670, 160, 60), 20, 20, paint('#FFFFFF'))
        # person sleeping
        c.drawCircle(1330, 660, 50, paint(SKIN))
        # e-bike near the door
        tf = words_at(X, p.get('fire_at'), d * 0.4)
        gl = clamp((t - tf + 0.6) * 1.5) if t > tf - 0.6 else 0
        c.save(); c.translate(720, 840); c.scale(0.62, 0.62)
        bike_draw(c, 'ebike', 0, 0.6, col='#3A6EA5', glow=gl)
        c.restore()
        # charger cable
        c.drawLine(600, 760, 540, 830, sp('#111', 6)); c.drawRoundRect(skia.Rect.MakeXYWH(520, 820, 40, 30), 6, 6, paint('#EEE'))
        tag(c, 'CHARGING OVERNIGHT', 720, 330, t, words_at(X, p.get('ch_at'), 0.3), YEL, INK, 38)
        if t > tf:
            k = prog(t, tf, 1.6)
            for i in range(7):
                fx = 560 + i * 50 + math.sin(i) * 20
                flame(c, fx, 840, 0.6 + 1.6 * e_out(k) * (0.7 + 0.3 * math.sin(i * 2.3)), t, i)
            if k > 0.35:
                for i in range(5):
                    flame(c, 240 + i * 44, 840, 1.2 * e_out(prog(t, tf + 0.6, 1.2)), t, i + 9)
            smoke(c, 600, 500, 3.0, t, 8, 170, '#2A2A2A', 120)
            c.drawRect(skia.Rect.MakeXYWH(120, 160, W - 240, 760), paint('#000000', 60 * k))
            if k > 0.5:
                arrow(c, 1200, 600, 480, 600, e_out(prog(t, tf + 0.9, 0.4)), WHITE, sw=10, curve=-0.15)
                draw_x(c, 420, 600, 70, t, tf + 1.3)
                tag(c, 'THE ONLY WAY OUT', W / 2 + 120, 230, t, tf + 1.2, RED, WHITE, 46)

# ================================================================== CHOPPER
def toon_chopper(c, t, d, p, X):
    mode = p.get('mode', 'lever')
    c.clear(C(CREAM))
    gy = 930
    if mode == 'parts':
        k = pop(t, 0.0, 0.45)
        sc_ = 1.15 * k
        c.save(); c.translate(W / 2 + 40, gy - 40); c.scale(sc_, sc_)
        g, p1, p2 = bike_draw(c, 'chopper', t * 0.5, t * 0.5, col='#F28C1A', lever=(t - words_at(X, p.get('gear_at'), 99)) if t > words_at(X, p.get('gear_at'), 99) else None)
        c.restore()
        ground(c, gy - 40, 0)
        labs = p.get('labs', [])
        for s_, x, y, at, ax, ay in labs:
            ka = words_at(X, at, 0.5)
            pill(c, s_, x, y, 34, INK, WHITE, sc=pop(t, ka))
            arrow(c, x, y + 30 * (1 if ay > y else -1), ax, ay, e_out(prog(t, ka + 0.1, 0.35)), RED, sw=8, head=26)
    elif mode == 'lever':
        ts = words_at(X, p.get('stop_at'), d * 0.4)
        ox, oy = shake_off(t, ts + 0.32, 16)
        c.save(); c.translate(ox, oy)
        ground(c, gy, min(t, ts), 1100 if t < ts else 0)
        sc_ = 1.0
        c.save(); c.translate(800, gy); c.scale(sc_, sc_)
        g, p1, p2 = bike_draw(c, 'chopper', min(t, ts) * 6, min(t, ts) * 6, col='#F28C1A', lever=(t - ts) if t > ts else None)
        # rider slides forward on hard stop
        k = e_in(prog(t, ts, 0.3))
        seat = g['seat']; bar = g['bar']
        hip = (lerp(seat[0] + 4, 70, k), lerp(seat[1] - 18, -360, k))
        rider_draw(c, hip, (bar[0] - 50, bar[1] + 8), (p1, p2), shirt='#3D6B3D', mood='scared' if t > ts else 'calm', hat='cap')
        c.restore()
        c.restore()
        if t < ts: speed_lines(c, t, 250, 800, 110)
        if t > ts + 0.3:
            burst(c, 870, gy - 400, t, ts + 0.3, 120, '#FFFFFF')
            tag(c, 'GEAR LEVER', 1260, 260, t, ts + 0.35, RED, WHITE, 52, -3)
            arrow(c, 1180, 300, 920, gy - 420, e_out(prog(t, ts + 0.45, 0.35)), RED, sw=10)
        tag(c, 'HARD STOP', 360, 140, t, ts, INK, WHITE, 44)
    elif mode == 'twoup':
        wob = math.sin(t * 7) * 4
        ground(c, gy, t, 900)
        c.save(); c.translate(860, gy); c.rotate(wob)
        g, p1, p2 = bike_draw(c, 'chopper', t * 5, t * 5, col='#7A3DB8')
        seat = g['seat']; bar = g['bar']
        # passenger behind
        rider_draw(c, (-300, -420), (-130, -470), ((-260, -150), (-300, -150)), shirt='#E5322B', lean=-math.pi * 0.5, scale=0.88)
        rider_draw(c, (seat[0] + 4, seat[1] - 18), (bar[0] - 50, bar[1] + 8), (p1, p2), shirt='#3D6B3D', hat='cap')
        c.restore()
        tag(c, '+1 PASSENGER', 520, 220, t, words_at(X, p.get('p_at'), 0.4), YEL, INK, 46)
        marker(c, 'wobbly', 1500, 300, 80, RED, -8, prog_=e_out(prog(t, words_at(X, p.get('w_at'), d * 0.6), 0.4)))

# ================================================================== SEAT POST SNAP (exercise bike)
def toon_seatpost(c, t, d, p, X):
    c.clear(C('#EDE6DA'))
    c.drawRect(skia.Rect.MakeXYWH(0, 880, W, 200), paint('#B89A74'))
    c.drawRect(skia.Rect.MakeXYWH(1320, 180, 420, 300), paint('#2A2F3A'))  # tv/window
    c.drawRect(skia.Rect.MakeXYWH(1340, 200, 380, 260), paint('#4A6FA5'))
    ts = words_at(X, p.get('snap_at'), d * 0.45)
    crack = clamp((t - (ts - 0.5)) / 0.5) if t > ts - 0.5 else 0
    drop = 0.0
    if t > ts:
        drop = 230 * e_in(prog(t, ts, 0.25))
    ox, oy = shake_off(t, ts + 0.25, 16)
    c.save(); c.translate(820 + ox, 880 + oy)
    cr = t * (8 if t < ts else 1.5)
    g, p1, p2 = bike_draw(c, 'spin', t * 6, cr, seat_drop=drop, crack=crack if t < ts else 1.0, glow=1 if t > ts else 0)
    seat = g['seat']
    hip = (seat[0] + 2, seat[1] - 6 + drop)
    rider_draw(c, hip, (g['bar'][0] + 4, g['bar'][1]), (p1, p2), shirt='#E5322B', pants='#222', mood='scared' if t > ts else 'calm', lean=None)
    c.restore()
    if crack > 0 and t < ts:
        c.drawCircle(820 - 103, 880 - 428, 50 + 8 * math.sin(t * 20), sp(RED, 6))
    if t > ts:
        burst(c, 820 - 110, 880 - 300, t, ts + 0.22, 130)
        tag(c, 'SEAT POST SNAPS', W / 2, 130, t, ts + 0.05, RED, WHITE, 56)
    else:
        tag(c, p.get('pre', 'MID-WORKOUT'), W / 2, 130, t, 0.1, YEL, INK, 46)

# ================================================================== DRAISINE (running machine)
def toon_drais(c, t, d, p, X):
    mode = p.get('mode', 'ride')
    c.clear(C(CREAM))
    gy = 900
    if mode == 'ride':
        ground(c, gy, t, 600)
        c.save(); c.translate(860, gy); c.scale(1.0, 1.0)
        g, p1, p2 = bike_draw(c, 'draisine', t * 4, 0)
        rider_on(c, 'draisine', g, p1, p2, t, hat='bowler', shirt='#2E5A3A')
        c.restore()
        tag(c, 'NO PEDALS', 520, 200, t, words_at(X, p.get('np_at'), 0.4), RED, WHITE, 52, -3)
        ka = words_at(X, p.get('f_at'), d * 0.5)
        if t > ka:
            for i, xx in enumerate((760, 900)):
                arrow(c, xx + 60, gy + 60, xx - 120, gy + 60, e_out(prog(t, ka + i * 0.1, 0.3)), RED, sw=8, curve=0.0, head=24)
            tag(c, 'PUSH WITH YOUR FEET', 1400, 980, t, ka, INK, WHITE, 36)
    elif mode == 'sidewalk':
        # road (muddy, ruts) vs sidewalk with pedestrians
        c.drawRect(skia.Rect.MakeXYWH(0, 760, W, 320), paint('#8A6A48'))
        for i in range(6):
            yy = 800 + i * 45
            pp = P(); pp.moveTo(0, yy)
            for xx in range(0, W + 80, 80): pp.lineTo(xx, yy + math.sin(xx * 0.02 + i) * 10)
            c.drawPath(pp, sp('#6E5236', 6))
        c.drawRect(skia.Rect.MakeXYWH(0, 640, W, 120), paint('#CFC6B6'))
        for xx in range(0, W, 160): c.drawLine(xx, 640, xx, 760, sp('#B7AD9B', 4))
        tag(c, 'MUDDY ROAD', 300, 960, t, 0.2, '#5A3E22', WHITE, 34)
        tag(c, 'SIDEWALK', 960, 120, t, words_at(X, p.get('sw_at'), 0.6), YEL, INK, 50)
        if t > words_at(X, p.get('sw_at'), 0.6): arrow(c, 960, 170, 960, 600, e_out(prog(t, words_at(X, p.get('sw_at'), 0.6), 0.4)), INK, sw=8)
        th = words_at(X, p.get('hit_at'), d * 0.6)
        u = e_io(prog(t, 0.2, max(0.4, th - 0.2)))
        rx = lerp(-200, 980, u) if t < th else 980 + 60 * e_out(prog(t, th, 0.3))
        # pedestrians
        for i, (px, col) in enumerate(((1200, '#6A3D8C'), (1560, '#8C3D3D'))):
            fall = 0
            if i == 0 and t > th: fall = 70 * e_out(prog(t, th, 0.35))
            c.save(); c.translate(px, 720); c.rotate(fall); c.scale(0.55, 0.55)
            from toons import person
            person(c, 0, -470, 1.0, dress=col, skin='#E2B08A', hair='#3A2418', hat=False)
            c.restore()
        c.save(); c.translate(rx, 740); c.scale(0.55, 0.55)
        g, p1, p2 = bike_draw(c, 'draisine', t * 6, 0)
        rider_on(c, 'draisine', g, p1, p2, t * 1.6, hat='bowler', shirt='#2E5A3A')
        c.restore()
        if t > th:
            burst(c, 1180, 520, t, th, 120)
            tag(c, 'CRASH', 1200, 300, t, th + 0.05, RED, WHITE, 56, -5)

# ================================================================== CRANK: bonded halves separate
def toon_crank(c, t, d, p, X):
    radial_bg(c, '#2A2F3A', '#0F1218')
    mode = p.get('mode', 'bond')
    cx, cy = W / 2 + 40, H / 2 + 40
    ang = -18
    tsep = words_at(X, p.get('sep_at'), d * 0.4)
    tsnap = words_at(X, p.get('snap_at'), 999)
    sep = e_io(prog(t, tsep, 1.0)) if t > tsep else 0
    snapped = t > tsnap
    k0 = pop(t, 0.0, 0.4)
    c.save(); c.translate(cx, cy); c.rotate(ang); c.scale(k0, k0)
    L = 980; Hh = 120
    # spindle end (left) + chainring hint
    c.drawCircle(-L / 2, 0, 230, sp('#3A3F47', 40))
    for i in range(5):
        an = i * 2 * math.pi / 5
        c.drawLine(-L / 2, 0, -L / 2 + 210 * math.cos(an), 210 * math.sin(an), sp('#4A4F57', 40))
    # top half
    gap = 26 * sep
    def half(sign, off):
        pp = P()
        pp.moveTo(-L / 2, sign * 4); pp.lineTo(L / 2 - 30, sign * 4)
        pp.cubicTo(L / 2 + 40, sign * 4, L / 2 + 40, sign * (Hh * 0.55), L / 2 - 30, sign * (Hh * 0.55))
        pp.lineTo(-L / 2, sign * Hh)
        pp.close()
        c.save(); c.translate(0, sign * off)
        c.drawPath(pp, paint('#2E3238'))
        c.drawPath(pp, sp('#6A707A', 4))
        hl = P(); hl.moveTo(-L / 2 + 20, sign * (Hh * 0.7)); hl.lineTo(L / 2 - 60, sign * (Hh * 0.38))
        c.drawPath(hl, sp('#FFFFFF', 6, 40))
        c.restore()
    if snapped:
        # outer part falls away
        k = prog(t, tsnap, 0.8)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(-L / 2 - 300, -400, L * 0.62 + 300, 800))
        half(-1, gap); half(1, gap)
        c.restore()
        c.save(); c.translate(L * 0.12 + 200 * k, 500 * k * k); c.rotate(60 * k)
        c.clipRect(skia.Rect.MakeXYWH(L * 0.12, -400, L, 800))
        c.translate(-L * 0.12, 0)
        half(-1, gap); half(1, gap)
        c.drawRoundRect(skia.Rect.MakeXYWH(L / 2 - 60, -40, 200, 80), 10, 10, paint('#111'))
        c.restore()
    else:
        half(-1, gap); half(1, gap)
        # pedal
        c.drawLine(L / 2 - 20, 0, L / 2 + 60, 0, sp(CHROME, 20))
        c.drawRoundRect(skia.Rect.MakeXYWH(L / 2 + 40, -40, 200, 80), 10, 10, paint('#111'))
    # bond line
    kb = e_out(prog(t, words_at(X, p.get('bond_at'), 0.5), 0.6))
    if kb > 0 and not snapped:
        c.drawLine(-L / 2, 0, -L / 2 + (L - 40) * kb, 0, sp(YEL, 10 * (1 - sep) + 2))
    # hollow inside reveal
    if p.get('hollow_at') is not None:
        kh = e_out(prog(t, words_at(X, p.get('hollow_at'), 1.0), 0.5))
        if kh > 0 and not snapped:
            c.drawRoundRect(skia.Rect.MakeXYWH(-L / 2 + 220, -Hh * 0.55, (L - 520) * kh, Hh * 1.1 - 10), 30, 30, paint('#0E1014', 230))
    # cracks along the bond
    if sep > 0 and not snapped:
        for i in range(7):
            xx = -L / 2 + 160 + i * 110
            if sep * 8 < i: break
            cp = P(); cp.moveTo(xx, 0); cp.lineTo(xx + 20, -18 - 10 * (i % 2)); cp.lineTo(xx + 34, -6); cp.lineTo(xx + 52, -28)
            c.drawPath(cp, sp(RED, 5))
    c.restore()
    if snapped:
        burst(c, cx + 80, cy + 30, t, tsnap, 160)
    tag(c, p.get('title', 'HOLLOWTECH CRANK ARM'), 430, 120, t, 0.05, YEL, INK, 42)
    if kb > 0.9 and t < tsep + 0.2:
        tag(c, 'TWO HALVES, BONDED', 1450, 870, t, words_at(X, p.get('bond_at'), 0.5) + 0.5, INK, WHITE, 38)
    if sep > 0.2 and not snapped:
        tag(c, 'BOND SEPARATES', 1450, 870, t, tsep + 0.3, RED, WHITE, 42)
    if snapped:
        tag(c, 'SNAP', 1450, 300, t, tsnap + 0.05, RED, WHITE, 70, -6)

# ================================================================== FIXED GEAR + stopping distance
def toon_fixed(c, t, d, p, X):
    mode = p.get('mode', 'nobrake')
    c.clear(C(CREAM))
    gy = 930
    if mode == 'nobrake':
        k = pop(t, 0, 0.4)
        ground(c, gy, t, 900)
        c.save(); c.translate(W / 2 + 20, gy); c.scale(1.12 * k, 1.12 * k)
        g, p1, p2 = bike_draw(c, 'track', t * 5, t * 5, col='#1F1F1F', front_brake=False)
        c.restore()
        # X marks where brakes would be
        kx = words_at(X, p.get('x_at'), 0.6)
        draw_x(c, W / 2 + 20 + 300 * 1.12, gy - 170 * 1.12 - 120, 50, t, kx)
        draw_x(c, W / 2 + 20 - 290 * 1.12, gy - 170 * 1.12 - 120, 50, t, kx + 0.25)
        tag(c, 'NO BRAKES', W / 2, 140, t, kx, RED, WHITE, 56)
        if p.get('fixed_at') is not None:
            kf = words_at(X, p.get('fixed_at'), 1.0)
            tag(c, 'FIXED REAR WHEEL', 520, 360, t, kf, INK, WHITE, 38)
            arrow(c, 560, 400, W / 2 + 20 - 290 * 1.12 + 40, gy - 190, e_out(prog(t, kf + 0.1, 0.35)), RED, sw=8)
    elif mode == 'stop':
        lanes = [(430, 'WITH A FRONT BRAKE', GREEN, 0.48), (800, 'NO FRONT BRAKE', RED, 0.98)]
        tg = words_at(X, p.get('go_at'), 0.3)
        pedx = 1320
        for i, (yy, lab, col, frac) in enumerate(lanes):
            c.drawRect(skia.Rect.MakeXYWH(0, yy + 6, W, 20), paint(GROUND_D))
            kk = e_out(prog(t, tg, 1.5))
            x0 = 160; x1 = x0 + (pedx - 140 - x0) * frac + (60 if i else 0)
            x = lerp(x0, x1, kk)
            c.drawLine(x0, yy + 40, x, yy + 40, sp(col, 10))
            c.save(); c.translate(x, yy); c.scale(0.36, 0.36)
            g, p1, p2 = bike_draw(c, 'track', x * 0.02, x * 0.02, col='#222222', front_brake=(i == 0))
            rider_on(c, 'track', g, p1, p2, t, shirt=col)
            c.restore()
            pill(c, lab, 380, yy - 230, 36, col, WHITE, sc=pop(t, 0.1 + i * 0.2))
            if i == 0 and kk > 0.98: draw_check(c, x + 200, yy - 120, 40, t, tg + 1.5)
        # pedestrian crossing line
        pe = sp(INK, 6); pe.setPathEffect(skia.DashPathEffect.Make([20, 14], 0))
        c.drawLine(pedx, 200, pedx, 900, pe)
        from toons import person
        person(c, pedx + 90, 560, 0.4, dress='#6A3D8C', skin='#E2B08A', hair='#3A2418')
        if t > tg + 1.5:
            burst(c, pedx - 40, 660, t, tg + 1.5, 120)
        tag(c, 'SAME SPEED: ~18 MPH', W / 2, 110, t, 0.0, YEL, INK, 44)

# ================================================================== SINCLAIR C5 vs truck
def c5_draw(c, x, y, s, t, mast=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    # body: low white teardrop
    bp = P(); bp.moveTo(-260, -30); bp.cubicTo(-250, -150, 40, -190, 230, -90); bp.cubicTo(270, -60, 260, -20, 220, -10); bp.lineTo(-240, -10); bp.close()
    c.drawPath(bp, paint('#F4F4F2')); c.drawPath(bp, sp('#BDBDBD', 5))
    c.drawRect(skia.Rect.MakeXYWH(-240, -40, 470, 18), paint('#2A2A2A'))
    for wx, r in ((-170, 45), (190, 38)):
        wheel(c, wx, -r + 2, r, t * 6, tire_w=14, spokes=8)
    # driver
    c.drawCircle(-60, -200, 40, paint(SKIN))
    c.drawLine(-80, -160, -120, -60, sp('#2F7DD1', 46))
    c.drawLine(-60, -150, 40, -140, sp(SKIN, 16))
    if mast > 0:
        mh = 320 * e_out(mast)
        c.drawLine(-230, -60, -230, -60 - mh, sp('#888', 6))
        fp = P(); fp.moveTo(-230, -60 - mh); fp.lineTo(-130, -60 - mh + 25); fp.lineTo(-230, -60 - mh + 50); fp.close()
        c.drawPath(fp, paint('#FF7A1A'))
    c.restore()

def truck_draw(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeXYWH(-900, -620, 760, 540), 10, 10, paint('#5A6E8C'))
    c.drawRoundRect(skia.Rect.MakeXYWH(-130, -560, 300, 480), 30, 30, paint('#E5322B'))
    c.drawRoundRect(skia.Rect.MakeXYWH(-90, -520, 220, 170), 14, 14, paint('#BFE0F5'))
    c.drawRect(skia.Rect.MakeXYWH(-900, -100, 1080, 40), paint('#333'))
    for wx in (-760, -560, 60):
        c.drawCircle(wx, -40, 70, paint('#1E1E22')); c.drawCircle(wx, -40, 30, paint('#999'))
    # driver head
    c.drawCircle(20, -430, 40, paint(SKIN))
    c.restore()

def toon_c5(c, t, d, p, X):
    c.clear(C('#CFE3EE'))
    gy = 900
    c.drawRect(skia.Rect.MakeXYWH(0, gy, W, H - gy), paint('#5A5E66'))
    off = (t * 300) % 300
    for i in range(-1, 9):
        c.drawLine(i * 300 - off, gy + 90, i * 300 - off + 150, gy + 90, sp('#FFFFFF', 10))
    k = pop(t, 0.0, 0.4)
    truck_draw(c, 760, gy, 1.0)
    c5_draw(c, 1320, gy, 1.0 * k, t, mast=prog(t, words_at(X, p.get('mast_at'), 999), 0.5))
    # sightline from truck driver
    ks = e_out(prog(t, words_at(X, p.get('see_at'), 0.8), 0.6))
    if ks > 0:
        pe = sp(RED, 6); pe.setPathEffect(skia.DashPathEffect.Make([22, 14], 0))
        x0, y0 = 790, gy - 430
        c.drawLine(x0, y0, lerp(x0, 1800, ks), lerp(y0, gy - 160, ks), pe)
        if ks > 0.95:
            tag(c, "DRIVER CAN'T SEE YOU", 1250, 220, t, words_at(X, p.get('see_at'), 0.8) + 0.5, RED, WHITE, 44)
    kb = words_at(X, p.get('bump_at'), 0.5)
    if t > kb:
        pe = sp(YEL, 6); pe.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
        c.drawLine(1000, gy - 160, 1700, gy - 160, pe)
        tag(c, 'BUMPER HEIGHT', 1560, gy - 230, t, kb, YEL, INK, 36)

# ================================================================== SPEEDOMETER (e-bike limit vs e-moto)
def toon_speedo(c, t, d, p, X):
    radial_bg(c, '#232B3D', '#0C1018')
    cx, cy, r = W / 2, H / 2 + 140, 430
    vmax = p.get('vmax', 100)
    # dial ticks
    for i in range(0, vmax + 1, 5):
        an = math.radians(150 + 240 * i / vmax)
        big = i % 10 == 0
        r0 = r - (46 if big else 24)
        col = '#3DBE5A' if i <= 20 else ('#FFC72C' if i <= 28 else RED)
        c.drawLine(cx + r0 * math.cos(an), cy + r0 * math.sin(an), cx + r * math.cos(an), cy + r * math.sin(an), sp(col, 8 if big else 4))
        if big:
            text_mid(c, str(i), cx + (r - 100) * math.cos(an), cy + (r - 100) * math.sin(an), font('anton', 40), '#D8DCE4', 'c')
    # legal band arc
    kl = e_out(prog(t, words_at(X, p.get('legal_at'), 0.3), 0.6))
    if kl > 0:
        pa = P(); pa.addArc(skia.Rect.MakeXYWH(cx - r - 40, cy - r - 40, 2 * r + 80, 2 * r + 80), 150, 240 * 28 / vmax * kl)
        c.drawPath(pa, sp(GREEN, 22, 220))
        if kl > 0.9: tag(c, 'LEGAL E-BIKE: 20-28 MPH', cx - 520, cy - r + 20, t, words_at(X, p.get('legal_at'), 0.3) + 0.5, GREEN, WHITE, 36)
    # needle target sequence: list of (value, at)
    seq = p.get('seq', [(45, 0.5)])
    val = 0.0
    for v, at in seq:
        ta = words_at(X, at, 0.5)
        if t > ta:
            val = lerp(val, v, e_out(prog(t, ta, 0.8)))
    jitter = math.sin(t * 40) * 0.6 if val > 30 else 0
    an = math.radians(150 + 240 * (val + jitter) / vmax)
    c.drawLine(cx, cy, cx + (r - 30) * math.cos(an), cy + (r - 30) * math.sin(an), sp(RED, 14))
    c.drawCircle(cx, cy, 34, paint('#1A1A1A')); c.drawCircle(cx, cy, 34, sp(RED, 6))
    text(c, f'{int(round(val))}', cx, cy + 210, font('anton', 170), WHITE if val < 30 else RED, 'c', shadow=(0, 8, 16, 200))
    text(c, 'MPH', cx, cy + 270, font('anton', 50), '#9AA3B5', 'c')
    if p.get('title'): pill(c, p['title'], W / 2, 90, 44, YEL, INK, sc=pop(t, 0.0))

# ================================================================== VALUE CRASH ($1.65B -> $13.2M)
def toon_value(c, t, d, p, X):
    radial_bg(c, '#2A2526', '#0C0B0B')
    base = 900
    k1 = 1.0 if p.get('pre') else e_out(prog(t, 0.1, 0.8))
    h1 = 640 * k1
    rrect(c, 520, base - h1, 300, h1, 10, GREEN)
    text(c, '$1.65B', 670, base - h1 - 30, font('anton', 96), GREEN, 'c', a=255 * k1)
    text(c, '2021', 670, base + 70, font('anton', 56), '#BBBBBB', 'c')
    ta = words_at(X, p.get('sold_at'), d * 0.5)
    k2 = e_out(prog(t, ta, 0.5))
    if t > ta:
        h2 = max(6, 640 * 13.2 / 1650) * k2
        rrect(c, 1100, base - h2, 300, h2, 4, RED)
        text(c, '$13.2M', 1250, base - h2 - 30, font('anton', 96), RED, 'c', a=255 * k2)
        text(c, '2026', 1250, base + 70, font('anton', 56), '#BBBBBB', 'c')
        arrow(c, 860, base - 600, 1180, base - 120, e_out(prog(t, ta + 0.2, 0.5)), RED, sw=12, curve=-0.2, head=40)
        stamp(c, '-99%', 1460, 330, t, ta + 0.6, 150, RED, -10)
    c.drawLine(420, base, 1500, base, sp('#666666', 6))
    if p.get('title'): pill(c, p['title'], W / 2, 90, 44, YEL, INK, sc=pop(t, 0.0))

# ================================================================== FIRE BARS (NYC battery fires by year)
def toon_firebars(c, t, d, p, X):
    radial_bg(c, '#2A1A16', '#0C0807')
    data = p['data']  # (label, value, at)
    vmax = max(v for _, v, _ in data) * 1.1
    n = len(data)
    base = 920; x0 = 250; bw = 210; x1 = 1430 if p.get('dead_at') is not None else W - 250; gap = (x1 - x0 - n * bw) / max(1, n - 1)
    for i, (lab, v, at) in enumerate(data):
        ta = words_at(X, at, 0.3 + i * 0.6)
        if i == 0: ta = min(ta, 0.3)
        if t < ta: continue
        k = e_out(prog(t, ta, 0.6))
        h = 500 * v / vmax * k
        x = x0 + i * (bw + gap)
        rrect(c, x, base - h, bw, h, 8, '#E5322B' if i == n - 1 else '#C2501E')
        flame(c, x + bw / 2, base - h + 4, 0.45 + 0.6 * v / vmax, t, i, a=230)
        text(c, fmt_num(str(v), k), x + bw / 2, base - h - 130 - 100 * v / vmax, font('anton', 84), WHITE, 'c', shadow=(0, 6, 12, 200))
        text(c, lab, x + bw / 2, base + 72, font('anton', 60), '#D8D2C8', 'c')
    c.drawLine(x0 - 60, base, x1 + 60, base, sp('#777777', 6))
    if p.get('title'): pill(c, p['title'], W / 2, 90, 44, YEL, INK, sc=pop(t, 0.0))
    if p.get('dead_at') is not None:
        ta = words_at(X, p.get('dead_at'), d * 0.8)
        stamp(c, str(p.get('dead', '18 DEAD')), 1680, 470, t, ta, 110, RED, 8, sub=p.get('dead_sub'))

def fmt_num(target, k):
    from scenes import fmt_num as fn
    return fn(target, k)
