"""flat cartoon explainers for 'The Most Dangerous Noodles Ever Sold' (same flat style as toons.py)"""
import skia, math, numpy as np
from core import *
from scenes import words_at, bg_fill, draw_x, draw_check
from toons import person, P

NOODLE = '#F2C46B'; NOODLE_D = '#C9963C'; BROTH = '#E8742A'; CHILI = '#D8261C'


def noodle_block(c, x, y, s=1.0, rot=0, col=NOODLE):
    """wavy instant-noodle brick"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -150, -95, 300, 190, 26, col, shadow=(0, 10, 18, 110))
    pe = paint(NOODLE_D, 255, 'stroke', 7)
    for r in range(6):
        pth = P(); yy = -70 + r * 28
        pth.moveTo(-135, yy)
        for i in range(1, 15):
            pth.lineTo(-135 + i * 19.3, yy + (9 if i % 2 else -9))
        c.drawPath(pth, pe)
    c.restore()


def wavy_noodles(c, x, y, w, h, t, col=NOODLE, sw=10, n=7, broken=0.0, seed=1, a=255):
    """strands of noodles inside a box; broken 0..1 chops them into short bits"""
    rng = np.random.default_rng(seed)
    pe = paint(col, a, 'stroke', sw)
    pe.setStrokeCap(skia.Paint.kRound_Cap)
    for r in range(n):
        yy = y + (r + 0.5) * h / n
        ph = rng.uniform(0, 6)
        pts = []
        for i in range(41):
            xx = x + w * i / 40
            pts.append((xx, yy + math.sin(i * 0.7 + ph + t * 1.2) * h / n * 0.35))
        if broken <= 0.02:
            pth = P(); pth.moveTo(*pts[0])
            for q in pts[1:]: pth.lineTo(*q)
            c.drawPath(pth, pe)
        else:
            seg = max(2, int(lerp(40, 3, broken)))
            for s0 in range(0, 40, seg):
                if rng.uniform() < broken * 0.45: continue
                pth = P(); pth.moveTo(*pts[s0])
                for q in pts[s0 + 1:min(41, s0 + seg)]: pth.lineTo(*q)
                c.drawPath(pth, paint(col, a * (1 - 0.35 * broken), 'stroke', sw * (1 - 0.35 * broken)))


def steam(c, x, y, t, n=3, a=150, spread=60, hgt=160):
    for i in range(n):
        ph = (t * 0.6 + i / n) % 1
        pth = P()
        x0 = x + (i - (n - 1) / 2) * spread
        pth.moveTo(x0, y)
        for j in range(1, 12):
            yy = y - j * hgt / 11 * (0.4 + ph)
            pth.lineTo(x0 + math.sin(j * 0.8 + t * 3 + i) * 14, yy)
        c.drawPath(pth, paint('#FFFFFF', a * math.sin(ph * math.pi), 'stroke', 8))


def noodle_cup(c, x, y, s=1.0, rot=0.0, label='NOODLES', lid=0.0, fill=0.75, pivot='base'):
    """tall tapered noodle cup. (x,y) = bottom centre. rot in degrees around bottom-right edge if pivot='edge'"""
    c.save(); c.translate(x, y); c.scale(s, s)
    if pivot == 'edge':
        c.translate(70, 0); c.rotate(rot); c.translate(-70, 0)
    else:
        c.rotate(rot)
    body = P(); body.moveTo(-70, 0); body.lineTo(70, 0); body.lineTo(105, -330); body.lineTo(-105, -330); body.close()
    c.drawPath(body, paint('#FFFFFF'))
    c.save(); c.clipPath(body, doAntiAlias=True)
    c.drawRect(skia.Rect.MakeXYWH(-120, -250, 240, 120), paint(RED))
    _f = font('anton', 46); _w = _f.measureText(label)
    if _w > 150: _f = font('anton', 46 * 150 / _w)
    text(c, label, 0, -175, _f, WHITE, 'c')
    c.drawRect(skia.Rect.MakeXYWH(-120, -120, 240, 10), paint('#F2B22C'))
    c.restore()
    c.drawPath(body, paint('#B8B0A4', 255, 'stroke', 5))
    # rim + lid
    c.drawRoundRect(skia.Rect.MakeXYWH(-112, -342, 224, 18), 8, 8, paint('#E6E0D6'))
    if lid > 0:
        c.save(); c.translate(-108, -340); c.rotate(-75 * lid)
        c.drawRoundRect(skia.Rect.MakeXYWH(0, -10, 216, 14), 6, 6, paint('#D9D2C6'))
        c.restore()
    c.restore()


def bowl(c, x, y, s=1.0, broth=BROTH, chili=0.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect.MakeXYWH(-230, -60, 460, 110), paint(broth))
    wavy_noodles(c, -190, -50, 380, 70, t, NOODLE, 9, 4, seed=3)
    rng = np.random.default_rng(5)
    for i in range(int(40 * chili)):
        c.drawCircle(rng.uniform(-180, 180), rng.uniform(-40, 30), rng.uniform(4, 8), paint(CHILI))
    pth = P(); pth.moveTo(-235, -5); pth.cubicTo(-220, 170, 220, 170, 235, -5); pth.close()
    c.drawPath(pth, paint('#1C1C1E'))
    c.drawPath(pth, paint('#3A3A3E', 255, 'stroke', 4))
    c.drawRect(skia.Rect.MakeXYWH(-80, 120, 160, 22), paint('#1C1C1E'))
    c.restore()


def chili_icon(c, x, y, s=1.0, rot=0, a=255):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    pth = P(); pth.moveTo(-10, -60); pth.cubicTo(40, -50, 40, 40, -5, 70); pth.cubicTo(5, 20, -30, -20, -10, -60); pth.close()
    c.drawPath(pth, paint(CHILI, a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-16, -78, 22, 22), 6, 6, paint('#3E8E3A', a))
    c.restore()


# ------------------------------------------------------------------ CUP NOODLES
def toon_cup(c, t, d, p, X):
    c.clear(C(CREAM))
    mode = p.get('mode', 'tip')
    k = pop(t, 0, 0.4)
    if mode == 'invent':
        ta = words_at(X, p.get('cup_at'), d * 0.45)
        kb = e_out(prog(t, ta, 0.6))
        # block falls into cup
        noodle_cup(c, W / 2 + 260, 860, 1.25 * pop(t, ta - 0.2, 0.35), label='CUP NOODLES')
        bx = lerp(W / 2 - 420, W / 2 + 260, kb); by = lerp(520, 520 - 120 * math.sin(kb * math.pi) + 0, kb) if kb < 1 else 470
        if kb < 0.98:
            noodle_block(c, bx, by, 1.15 * k * lerp(1, 0.6, kb), rot=lerp(0, 25, kb))
        pill(c, p.get('l1', '1958: CHICKEN RAMEN'), W / 2 - 420, 300, 44, INK, WHITE, sc=pop(t, 0.1))
        pill(c, p.get('l2', '1971: CUP NOODLES'), W / 2 + 260, 200, 44, RED, WHITE, sc=pop(t, ta + 0.3))
        return
    ang_t = words_at(X, p.get('tip_at'), d * 0.4)
    ka = e_io(prog(t, ang_t, 0.8))
    ang = 23 * ka
    fall = e_in(prog(t, ang_t + 1.0, 0.45)) if p.get('fall', True) else 0
    ang += 67 * fall
    cx, cy = 820, 900
    # table
    c.drawRect(skia.Rect.MakeXYWH(0, cy, W, H - cy), paint('#C9A27A'))
    c.drawRect(skia.Rect.MakeXYWH(0, cy, W, 10), paint('#A9825A'))
    noodle_cup(c, cx, cy, 1.25 * k, rot=ang, pivot='edge')
    if ang < 5:
        steam(c, cx, cy - 450, t)
    # angle arc
    if ka > 0 and fall < 0.2:
        ex = cx + 70 * 1.25
        pa = P(); pa.addArc(skia.Rect.MakeXYWH(ex - 300, cy - 300, 600, 600), -90, ang)
        c.drawPath(pa, paint(RED, 255, 'stroke', 7))
        c.drawLine(ex, cy, ex, cy - 330, paint(INK, 160, 'stroke', 4))
        text(c, f'{int(round(ang))}°', ex + 150, cy - 330, font('anton', 110), RED, 'c', shadow=(0, 6, 10, 80))
    if fall > 0.6:
        rng = np.random.default_rng(2)
        ks = e_out(prog(t, ang_t + 1.4, 0.5))
        for i in range(26):
            xx = cx + 200 + rng.uniform(0, 650) * ks
            c.drawOval(skia.Rect.MakeXYWH(xx, cy - 18 + rng.uniform(-6, 6), rng.uniform(30, 90) * ks, 16), paint('#E9A04A', 230))
        wavy_noodles(c, cx + 260, cy - 40, 420 * ks, 36, t, NOODLE, 8, 2, seed=4)
    pill(c, p.get('label', 'TIPS AT JUST 23°'), 1420, 260, 52, RED, WHITE, sc=pop(t, ang_t + 0.6))


# ------------------------------------------------------------------ CAPSAICIN METER
def toon_heat(c, t, d, p, X):
    radial_bg(c, '#4A1111', '#0E0404')
    mode = p.get('mode', 'meter')
    k = pop(t, 0, 0.4)
    if mode == 'meter':
        # thermometer
        x, y0, y1 = 760, 180, 860
        rrect(c, x - 60, y0, 120, y1 - y0, 60, '#2A2020')
        c.drawCircle(x, y1, 100, paint('#2A2020'))
        lv = e_out(prog(t, words_at(X, p.get('fill_at'), 0.3), max(0.8, d * 0.5))) * p.get('level', 0.92)
        c.drawCircle(x, y1, 80, paint(CHILI))
        top = y1 - (y1 - y0 - 60) * lv
        rrect(c, x - 36, top, 72, y1 - top, 36, CHILI)
        for i, (lab, frac, col) in enumerate(p.get('marks', [('MILD', 0.15, '#FFC72C'), ('HOT', 0.45, '#FF8A2C'), ('3x SPICY', 0.92, RED)])):
            yy = y1 - (y1 - y0 - 60) * frac
            c.drawLine(x + 70, yy, x + 120, yy, paint(WHITE, 200, 'stroke', 5))
            if lv >= frac - 0.02:
                pill(c, lab, x + 120 + font('archivo', 40).measureText(lab) / 2 + 40, yy, 40, col, INK if col != RED else WHITE, sc=pop(t, 0.0) )
        for i in range(5):
            chili_icon(c, 1450 + (i % 2) * 120, 260 + i * 140, 1.0 * pop(t, 0.2 + i * 0.12), rot=-20 + i * 9)
        if p.get('val'):
            kv = pop(t, words_at(X, p.get('val_at'), d * 0.6), 0.35)
            c.save(); c.translate(1200, 520); c.scale(kv, kv)
            text(c, p['val'], 0, 40, font('anton', 170), YEL, 'c', stroke='#000', sw=10)
            text(c, p.get('val_lab', 'CAPSAICIN / PACKET'), 0, 120, font('anton', 48), WHITE, 'c')
            c.restore()
    elif mode == 'kid':
        # adult vs child tolerance
        person(c, 640, 300, 1.15 * k, dress='#3B82C4', skin='#E9C09A', hair='#3A2A1A')
        ka = pop(t, words_at(X, p.get('kid_at'), 0.6), 0.4)
        person(c, 1280, 520, 0.7 * ka, dress='#F2B22C', skin='#E9C09A', hair='#5A3A22')
        for (xx, yy, frac, lab, a_) in ((640, 880, 1.0, 'ADULT', 0.2), (1280, 880, 0.35, 'CHILD', words_at(X, p.get('kid_at'), 0.6))):
            kk = e_out(prog(t, a_ + 0.3, 0.6))
            rrect(c, xx - 180, yy, 360, 46, 23, '#2A2020')
            rrect(c, xx - 180, yy, 360 * frac * kk, 46, 23, CHILI)
            text(c, lab, xx, yy + 110, font('anton', 54), WHITE, 'c', a=255 * kk)
        pill(c, p.get('title', 'HOW MUCH HEAT THE BODY CAN TAKE'), W / 2, 110, 44, YEL, INK, sc=pop(t, 0.05))


# ------------------------------------------------------------------ PILL CAMERA: INSTANT vs HOMEMADE
def stomach_path(s=1.0):
    pth = P()
    pth.moveTo(-60 * s, -220 * s)
    pth.cubicTo(-40 * s, -120 * s, 180 * s, -170 * s, 190 * s, 20 * s)
    pth.cubicTo(200 * s, 180 * s, 30 * s, 230 * s, -60 * s, 170 * s)
    pth.cubicTo(-140 * s, 120 * s, -110 * s, 40 * s, -150 * s, 0 * s)
    pth.cubicTo(-180 * s, -40 * s, -110 * s, -120 * s, -100 * s, -220 * s)
    pth.close()
    return pth


def toon_gut(c, t, d, p, X):
    c.clear(C(CREAM))
    k = pop(t, 0, 0.4)
    tb = words_at(X, p.get('break_at'), d * 0.35)
    kb = e_io(prog(t, tb, max(0.8, d * 0.4)))
    for side, (cx, lab, col) in enumerate(((560, 'INSTANT', RED), (1360, 'HOMEMADE', GREEN))):
        kk = pop(t, side * 0.2, 0.4)
        c.save(); c.translate(cx, 540); c.scale(kk, kk)
        sp = stomach_path(1.5)
        c.drawPath(sp, paint('#F4B4A8'))
        c.save(); c.clipPath(sp, doAntiAlias=True)
        wavy_noodles(c, -200, -120, 420, 300, t, NOODLE, 11, 8, broken=(0.0 if side == 0 else kb), seed=7 + side)
        c.restore()
        c.drawPath(sp, paint('#C96F62', 255, 'stroke', 10))
        # pill camera
        cam_x = -40 + math.sin(t * 1.3 + side) * 60; cam_y = 40 + math.cos(t * 1.1 + side) * 40
        c.drawRoundRect(skia.Rect.MakeXYWH(cam_x - 34, cam_y - 18, 68, 36), 18, 18, paint('#E8E8EE'))
        c.drawRoundRect(skia.Rect.MakeXYWH(cam_x - 34, cam_y - 18, 68, 36), 18, 18, paint('#7A7A88', 255, 'stroke', 4))
        c.drawCircle(cam_x + 22, cam_y, 9, paint(RED if int(t * 3) % 2 else '#FFB0A8'))
        c.restore()
        pill(c, lab, cx, 880, 54, col, WHITE, sc=kk)
    # clock
    hrs = 2 * kb
    c.save(); c.translate(W / 2 - 0, 190)
    c.drawCircle(0, 0, 80, paint(WHITE)); c.drawCircle(0, 0, 80, paint(INK, 255, 'stroke', 8))
    a = math.radians(-90 + 360 * (hrs % 1)); c.drawLine(0, 0, 60 * math.cos(a), 60 * math.sin(a), paint(INK, 255, 'stroke', 7))
    a2 = math.radians(-90 + 30 * hrs); c.drawLine(0, 0, 40 * math.cos(a2), 40 * math.sin(a2), paint(RED, 255, 'stroke', 9))
    c.restore()
    pill(c, ('PILL CAMERA' if hrs < 0.05 else f'{hrs:.1f} HOURS') if kb < 1 else '2 HOURS', W / 2, 310, 38, INK, WHITE, sc=k)
    if kb > 0.95 and p.get('note', True):
        marker(c, 'still intact', 560, 200, 58, RED, -6, prog_=e_out(prog(t, tb + max(0.8, d * 0.4), 0.5)))


# ------------------------------------------------------------------ SODIUM BAR
def toon_salt(c, t, d, p, X):
    c.clear(C(CREAM))
    k = pop(t, 0, 0.4)
    pill(c, p.get('title', 'DAILY SODIUM LIMIT'), W / 2, 130, 50, YEL, INK, sc=pop(t, 0.05))
    x0, x1, y = 260, W - 260, 600
    rrect(c, x0, y - 50, x1 - x0, 100, 50, '#DDD4C4')
    tf = words_at(X, p.get('fill_at'), 0.5)
    kf = e_out(prog(t, tf, max(0.8, d * 0.45)))
    frac = p.get('frac', 0.85)
    rrect(c, x0, y - 50, max(100, (x1 - x0) * frac * kf), 100, 50, RED if kf > 0.6 else '#E8742A')
    c.drawLine(x1, y - 90, x1, y + 90, paint(INK, 255, 'stroke', 8))
    text(c, p.get('lim', '100%'), x1, y + 160, font('anton', 60), INK, 'c')
    text(c, p.get('lab', 'ONE PACKET'), x0 + (x1 - x0) * frac * kf / 2 + 50, y + 22, font('anton', 60), WHITE, 'c', a=255 * clamp(kf * 2))
    # sachet pouring
    c.save(); c.translate(560, 330); c.rotate(-30); c.scale(k, k)
    rrect(c, -90, -60, 180, 120, 10, '#F2B22C', shadow=(0, 6, 10, 80))
    text(c, 'SEASONING', 0, 12, font('anton', 34), INK, 'c')
    c.restore()
    if kf < 1:
        for i in range(16):
            ph = (t * 1.6 + i / 16) % 1
            c.drawCircle(610 + ph * 30 + (i % 4) * 6, 380 + ph * 140, 7, paint(WHITE))
            c.drawCircle(610 + ph * 30 + (i % 4) * 6, 380 + ph * 140, 7, paint('#BBBBBB', 255, 'stroke', 2))


# ------------------------------------------------------------------ FAMILY OF 12 (Jixi)
def toon_family(c, t, d, p, X):
    radial_bg(c, '#2A2526', '#0C0B0B')
    n = 12
    eat = set(p.get('eat', [0, 1, 2, 3, 4, 5, 7, 9, 10]))
    te = words_at(X, p.get('no_at'), 99)
    td = words_at(X, p.get('die_at'), 99)
    for i in range(n):
        row, col = divmod(i, 6)
        x = 330 + col * 252; y = 330 + row * 380
        kk = pop(t, 0.05 * i, 0.3)
        s = 0.55 if i not in (6, 8, 11) else 0.45
        dead = i in eat and t > td + 0.12 * list(sorted(eat)).index(i)
        dress = ['#3B82C4', '#D96A4A', '#4CAF50', '#9C6ADE', '#F2B22C', '#E85A8A'][i % 6]
        if dead: dress = '#555555'
        c.save(); c.saveLayer(None, skia.Paint(Alphaf=0.45 if dead else 1.0))
        person(c, x, y, s * kk, dress=dress, skin='#E9C09A' if not dead else '#9A9A9A', hair='#2A1A12')
        c.restore(); c.restore()
        if dead:
            draw_x(c, x, y + 60, 70, t, td + 0.12 * list(sorted(eat)).index(i))
        if i not in eat and t > te:
            pill(c, "DIDN'T EAT", x, y + 330 * s + 40, 26, GREEN, WHITE, sc=pop(t, te))
    pill(c, p.get('title', 'ONE FAMILY · 12 PEOPLE'), W / 2, 90, 46, YEL, INK, sc=pop(t, 0.05))
    if t > td + 1.2:
        pill(c, p.get('dead_lab', '9 DEAD'), W / 2, H - 70, 60, RED, WHITE, sc=pop(t, td + 1.2))


# ------------------------------------------------------------------ TOXIN: grow / cook / cell
def bacteria(c, x, y, r, rot, col='#6BBF59', a=255):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRoundRect(skia.Rect.MakeXYWH(-r * 1.6, -r * 0.7, r * 3.2, r * 1.4), r * 0.7, r * 0.7, paint(col, a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-r * 1.6, -r * 0.7, r * 3.2, r * 1.4), r * 0.7, r * 0.7, paint('#2E6B25', a, 'stroke', 3))
    c.restore()


def toxin_mol(c, x, y, r, t, a=255):
    pth = P()
    for j in range(6):
        aa = math.radians(60 * j + t * 40)
        px, py = x + r * math.cos(aa), y + r * math.sin(aa)
        if j == 0: pth.moveTo(px, py)
        else: pth.lineTo(px, py)
    pth.close()
    c.drawPath(pth, paint(RED, a))
    c.drawPath(pth, paint('#6A0D0A', a, 'stroke', 4))


def toon_toxin(c, t, d, p, X):
    mode = p.get('mode', 'grow')
    rng = np.random.default_rng(3)
    if mode == 'grow':
        c.clear(C(CREAM))
        k = pop(t, 0, 0.4)
        # tub of noodles / batter
        c.save(); c.translate(W / 2 - 200, 600); c.scale(k, k)
        rrect(c, -330, -200, 660, 400, 30, '#E8E0D0', shadow=(0, 12, 24, 100))
        c.save(); c.clipRect(skia.Rect.MakeXYWH(-310, -180, 620, 360))
        wavy_noodles(c, -310, -180, 620, 360, t * 0.3, '#F6EEDC' if p.get('rice', True) else NOODLE, 22, 9, seed=11)
        nb = int(clamp((t - 0.4) / max(0.8, d * 0.6)) * 60)
        for i in range(nb):
            bacteria(c, rng.uniform(-290, 290), rng.uniform(-160, 160), 12 * pop(t, 0.4 + i * 0.03), rng.uniform(0, 180))
        c.restore()
        c.restore()
        # thermometer + droplets
        pill(c, p.get('l1', 'WARM'), 1450, 380, 50, '#E8742A', WHITE, sc=pop(t, words_at(X, p.get('warm_at'), 0.5)))
        pill(c, p.get('l2', 'DAMP'), 1450, 520, 50, '#3B82C4', WHITE, sc=pop(t, words_at(X, p.get('damp_at'), 0.8)))
        pill(c, p.get('l3', 'TOO LONG'), 1450, 660, 50, RED, WHITE, sc=pop(t, words_at(X, p.get('long_at'), 1.1)))
        pill(c, p.get('title', 'BURKHOLDERIA GLADIOLI'), W / 2, 110, 42, INK, WHITE, sc=pop(t, 0.05))
    elif mode == 'cook':
        radial_bg(c, '#2A2526', '#0C0B0B')
        # flame
        for i in range(9):
            ph = (t * 2 + i / 9) % 1
            fx = W / 2 - 200 + i * 50
            c.drawOval(skia.Rect.MakeXYWH(fx - 22, 820 - 90 * (1 - ph), 44, 90 * (1 - ph) + 20), paint(['#FFC72C', '#FF8A2C', RED][i % 3], 230))
        # wok
        pth = P(); pth.moveTo(W / 2 - 360, 620); pth.cubicTo(W / 2 - 300, 860, W / 2 + 300, 860, W / 2 + 360, 620); pth.close()
        c.drawPath(pth, paint('#2E2E33')); c.drawRect(skia.Rect.MakeXYWH(W / 2 + 350, 610, 260, 26), paint('#2E2E33'))
        c.save(); c.clipPath(pth, doAntiAlias=True)
        wavy_noodles(c, W / 2 - 330, 600, 660, 160, t * 2, '#F6EEDC', 18, 4, seed=2)
        c.restore()
        for i in range(7):
            x = W / 2 - 260 + i * 85 + math.sin(t * 3 + i) * 12
            y = 560 - abs(math.sin(t * 2.5 + i)) * 120
            toxin_mol(c, x, y, 30 * pop(t, 0.2 + i * 0.1), t + i)
        kk = words_at(X, p.get('stay_at'), d * 0.4)
        pill(c, p.get('l1', 'HEAT-STABLE'), W / 2, 200, 60, RED, WHITE, sc=pop(t, kk))
        if p.get('l2'):
            pill(c, p['l2'], W / 2, 320, 44, YEL, INK, sc=pop(t, words_at(X, p.get('l2_at'), kk + 0.8)))
    elif mode == 'cell':
        radial_bg(c, '#26304A', '#121722')
        k = pop(t, 0, 0.4)
        c.save(); c.translate(700, 540); c.scale(k, k)
        c.drawOval(skia.Rect.MakeXYWH(-330, -250, 660, 500), paint('#E9A7B8', 230))
        c.drawOval(skia.Rect.MakeXYWH(-330, -250, 660, 500), paint('#B5677D', 255, 'stroke', 10))
        c.drawCircle(-80, -40, 80, paint('#9C4F68'))
        # battery
        lv = 1 - e_io(prog(t, words_at(X, p.get('drain_at'), 0.6), max(1.0, d * 0.45)))
        rrect(c, 60, -60, 220, 120, 16, '#222')
        rrect(c, 280, -25, 20, 50, 6, '#222')
        rrect(c, 72, -48, 196 * lv, 96, 10, GREEN if lv > 0.5 else (YEL if lv > 0.2 else RED))
        c.restore()
        for i in range(5):
            toxin_mol(c, 420 + i * 90, 200 + math.sin(t * 2 + i) * 20, 24 * pop(t, 0.3 + i * 0.1), t + i)
        pill(c, p.get('title', "CUTS THE CELL'S ENERGY"), 700, 110, 44, YEL, INK, sc=pop(t, 0.05))
        for i, (lab, at) in enumerate(p.get('organs', [('LIVER', 'liver'), ('KIDNEYS', 'kidneys'), ('BRAIN', 'brain')])):
            pill(c, lab, 1480, 380 + i * 150, 60, RED, WHITE, sc=pop(t, words_at(X, at, 1.0 + i * 0.4)))


# ------------------------------------------------------------------ FRESH vs FORMALIN days
def toon_days(c, t, d, p, X):
    c.clear(C(CREAM))
    tf = words_at(X, p.get('f_at'), d * 0.4)
    for side, (cx, lab, col) in enumerate(((600, 'NORMAL', GREEN), (1320, 'WITH FORMALIN', RED))):
        kk = pop(t, 0.1 + side * (tf if side else 0), 0.4)
        if kk <= 0: continue
        c.save(); c.translate(cx, 520); c.scale(kk, kk)
        # clear plastic bag
        pth = P(); pth.moveTo(-180, -220); pth.lineTo(180, -220); pth.lineTo(210, 230); pth.lineTo(-210, 230); pth.close()
        c.drawPath(pth, paint('#FFFFFF', 160))
        c.save(); c.clipPath(pth, doAntiAlias=True)
        wavy_noodles(c, -200, -160, 400, 380, t * 0.4, NOODLE, 14, 9, seed=5 + side)
        if side == 0:
            km = clamp((t - 1.0) / max(1.0, d * 0.5))
            rng = np.random.default_rng(9)
            for i in range(int(40 * km)):
                c.drawCircle(rng.uniform(-180, 180), rng.uniform(-150, 210), rng.uniform(8, 20), paint('#6E8B3D', 200))
        c.restore()
        c.drawPath(pth, paint('#9AA4AA', 255, 'stroke', 5))
        c.drawRect(skia.Rect.MakeXYWH(-60, -260, 120, 40), paint('#9AA4AA'))
        c.restore()
        if side == 0:
            dd = 1 + int(clamp((t - 1.0) / max(1.0, d * 0.5)) * 0.99)
            pill(c, f'{dd} DAY', cx, 880, 50, col, WHITE, sc=kk)
        else:
            dd = 1 + int(clamp((t - tf - 0.4) / max(1.0, d * 0.45)) * 6)
            pill(c, f'{dd} DAYS', cx, 880, 50, col, WHITE, sc=kk)
        pill(c, lab, cx, 150, 44, INK, WHITE, sc=kk)


# ------------------------------------------------------------------ ETHYLENE OXIDE fumigation
def toon_gas(c, t, d, p, X):
    c.clear(C(CREAM))
    k = pop(t, 0, 0.4)
    # spice / seed pile
    c.save(); c.translate(W / 2, 760); c.scale(k, k)
    pth = P(); pth.moveTo(-420, 120); pth.cubicTo(-300, -180, 300, -180, 420, 120); pth.close()
    c.drawPath(pth, paint('#D9A441'))
    rng = np.random.default_rng(4)
    for i in range(120):
        x = rng.uniform(-380, 380); y = rng.uniform(-90, 110)
        if y > -100 + abs(x) * 0.45 - 40: c.drawOval(skia.Rect.MakeXYWH(x, y, 14, 9), paint('#B5822A'))
    c.restore()
    # gas cloud
    kg = e_out(prog(t, words_at(X, p.get('gas_at'), 0.5), 0.8))
    for i in range(14):
        ph = (t * 0.25 + i / 14) % 1
        x = W / 2 - 500 + (i * 83) % 1000 + math.sin(t + i) * 30
        y = 420 - ph * 120
        c.drawCircle(x, y, 90 * kg, paint('#B9D7E8', 120 * kg))
    # bacteria killed
    kx = words_at(X, p.get('kill_at'), 1.0)
    for i, (bx, by) in enumerate(((560, 300), (960, 240), (1360, 300))):
        bacteria(c, bx, by, 22 * pop(t, 0.2 + i * 0.1), 20 * i, '#6BBF59')
        draw_x(c, bx, by, 60, t, kx + i * 0.15)
    pill(c, p.get('title', 'ETHYLENE OXIDE GAS'), W / 2, 100, 52, INK, WHITE, sc=pop(t, 0.05))
    if p.get('stamp'):
        stamp(c, p['stamp'], W / 2 + 420, 560, t, words_at(X, p.get('stamp_at'), d * 0.6), 100, RED, -10)
