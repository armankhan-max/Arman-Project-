"""flat cartoon explainers for 'The Most Dangerous Phone Batteries Ever Made'"""
import skia, math, numpy as np
from core import *
from scenes import words_at, bg_fill, draw_x, draw_check

OUT = '#1E1A1A'
CATH = '#E5594F'   # positive electrode
ANOD = '#3A3F4B'   # negative electrode
SEPC = '#F7F3EA'   # separator
POUCH = '#B9BEC7'

def P(): return skia.Path()

def at(X, p, key, default):
    return words_at(X, p.get(key), default)

def title(c, t, p, col=YEL, fg=INK):
    if p.get('title'): pill(c, p['title'], W / 2, 86, 44, col, fg, sc=pop(t, 0.0))

def glow(c, x, y, r, col, a=255):
    pp = skia.Paint()
    pp.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), max(r, 1), [C(col, int(a)), C(col, int(a * 0.35)), C(col, 0)], [0, 0.4, 1]))
    c.drawCircle(x, y, r, pp)

def flame(c, x, y, s, t, seed=0, a=255):
    """stylised flickering flame, base at (x,y)"""
    if s <= 0.01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, (col, sc_) in enumerate((('#E8401C', 1.0), ('#FF8A1F', 0.72), ('#FFD23F', 0.42))):
        fl = 1 + 0.12 * math.sin(t * 13 + seed * 1.7 + k)
        sw = math.sin(t * 7 + seed + k) * 10
        h = 150 * sc_ * fl; w = 62 * sc_
        pth = P(); pth.moveTo(-w, 0)
        pth.cubicTo(-w * 1.2, -h * 0.5, -w * 0.2 + sw, -h * 0.7, sw * 1.4, -h)
        pth.cubicTo(w * 0.3 + sw, -h * 0.65, w * 1.25, -h * 0.45, w, 0)
        pth.close()
        c.drawPath(pth, paint(col, a))
    c.restore()

def smoke(c, x, y, t, n=8, spread=120, rise=260, size=60, a=150, seed=0):
    for i in range(n):
        ph = (t * 0.45 + i / n + seed * 0.13) % 1
        xx = x + math.sin(i * 2.3 + seed) * spread * ph + math.sin(t + i) * 10
        yy = y - rise * ph
        c.drawCircle(xx, yy, size * (0.5 + ph), paint('#55585E', a * math.sin(ph * math.pi), blur=12))

def spark(c, x, y, t, t0, r=90, col=YEL):
    if t < t0: return
    k = prog(t, t0, 0.35)
    fl = 0.7 + 0.3 * math.sin(t * 50)
    glow(c, x, y, r * (1.3 + k) * fl, '#FFF4B0', 230 * (1 - 0.5 * k))
    for i in range(10):
        a = i * 36 + t * 200
        rr = r * (0.5 + 0.7 * ((t * 3 + i * 0.37) % 1))
        c.drawLine(x, y, x + rr * math.cos(math.radians(a)), y + rr * math.sin(math.radians(a)), paint(col, 230, 'stroke', 5))

def bolt_path(x0, y0, x1, y1, n=7, amp=24, seed=0):
    rng = np.random.default_rng(seed)
    pth = P(); pth.moveTo(x0, y0)
    for i in range(1, n):
        u = i / n
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        o = rng.uniform(-amp, amp)
        pth.lineTo(x0 + dx * u + nx * o, y0 + dy * u + ny * o)
    pth.lineTo(x1, y1)
    return pth

def thermo(c, x, y, val, t, label=True, h=420):
    """vertical thermometer, val 0..1"""
    c.drawRoundRect(skia.Rect.MakeXYWH(x - 30, y - h, 60, h), 30, 30, paint(WHITE))
    c.drawCircle(x, y + 20, 56, paint(WHITE))
    col = '#E8B43A' if val < 0.45 else RED
    hh = (h - 30) * clamp(val)
    c.drawRoundRect(skia.Rect.MakeXYWH(x - 16, y - hh - 10, 32, hh + 30), 16, 16, paint(col))
    c.drawCircle(x, y + 20, 42, paint(col))
    c.drawRoundRect(skia.Rect.MakeXYWH(x - 30, y - h, 60, h), 30, 30, paint(OUT, 255, 'stroke', 6))
    if label:
        deg = int(lerp(25, 800, clamp(val)))
        lx, ly, la = (x, y - h - 30, 'c') if x > 1500 else (x + 80, y - hh, 'l')
        text(c, f'{deg}°C', lx, ly, font('anton', 64), col if val > 0.45 else INK, la)

# ------------------------------------------------------------------ phone helpers
def phone_front(c, x, y, s=1.0, rot=0, screen='#1C2230', a=255, curved=True):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -170, -340, 340, 680, 46, '#15171C', a, shadow=(0, 20, 34, 170))
    c.drawRoundRect(skia.Rect.MakeXYWH(-156, -318, 312, 636), 34, 34, paint(screen, a))
    c.drawCircle(0, -298, 7, paint('#2E333C', a))
    c.restore()

def battery_icon(c, x, y, w, h, frac, col=GREEN, a=255, bolt=False, t=0):
    c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), h * 0.18, h * 0.18, paint(WHITE, a, 'stroke', h * 0.08))
    c.drawRoundRect(skia.Rect.MakeXYWH(x + w / 2, y - h * 0.2, w * 0.06, h * 0.4), 4, 4, paint(WHITE, a))
    pad = h * 0.14
    ww = (w - 2 * pad) * clamp(frac)
    c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2 + pad, y - h / 2 + pad, ww, h - 2 * pad), 6, 6, paint(col, a))
    if bolt:
        pth = P(); s = h * 0.32
        pth.moveTo(x + s * 0.2, y - s * 1.1); pth.lineTo(x - s * 0.5, y + s * 0.15); pth.lineTo(x, y + s * 0.15)
        pth.lineTo(x - s * 0.2, y + s * 1.1); pth.lineTo(x + s * 0.5, y - s * 0.15); pth.lineTo(x, y - s * 0.15); pth.close()
        c.drawPath(pth, paint(YEL, a * (0.6 + 0.4 * math.sin(t * 6))))
        c.drawPath(pth, paint(OUT, a, 'stroke', 3))

# ================================================================== CELL (inside a lithium-ion battery)
def _layers(c, x, y, w, n, gap_t=None, t=0, ions=True, sep_hl=0.0, bend=None):
    """horizontal stack centred at x,y: (cathode, sep, anode, sep) * n"""
    lh_c, lh_s, lh_a = 34, 10, 34
    unit = lh_c + lh_s + lh_a + lh_s
    tot = unit * n
    yy = y - tot / 2
    rows = []
    for i in range(n):
        rows.append(('c', yy, lh_c)); yy += lh_c
        rows.append(('s', yy, lh_s)); yy += lh_s
        rows.append(('a', yy, lh_a)); yy += lh_a
        rows.append(('s', yy, lh_s)); yy += lh_s
    for kind, ry, rh in rows:
        col = {'c': CATH, 'a': ANOD, 's': SEPC}[kind]
        if kind == 's' and sep_hl > 0:
            col = SEPC
        pth = P()
        if bend:
            # bend the right end downward by bend px (pinched corner)
            bx = x + w / 2 - 260
            pth.moveTo(x - w / 2, ry); pth.lineTo(bx, ry)
            pth.cubicTo(bx + 140, ry, bx + 200, ry + bend * 0.6, x + w / 2, ry + bend)
            pth.lineTo(x + w / 2, ry + rh + bend * (0.15 if kind != 's' else 0.0))
            pth.cubicTo(bx + 200, ry + rh + bend * 0.5, bx + 140, ry + rh, bx, ry + rh)
            pth.lineTo(x - w / 2, ry + rh); pth.close()
        else:
            pth.addRect(skia.Rect.MakeXYWH(x - w / 2, ry, w, rh))
        c.drawPath(pth, paint(col))
        if kind == 's' and sep_hl > 0:
            c.drawPath(pth, paint(YEL, 255 * sep_hl * (0.6 + 0.4 * math.sin(t * 6)), 'stroke', 4))
    if ions:
        for i in range(26):
            ph = (t * 0.35 + i * 0.137) % 1
            r = rows[(i * 4) % len(rows)]
            ix = x - w / 2 + 40 + ((i * 173) % int(w - 80))
            base = rows[(i % n) * 4][1]
            iy = base + 6 + ph * (unit - 12) * 0.9
            c.drawCircle(ix, iy, 6, paint(YEL, 220 * math.sin(ph * math.pi)))
    return rows, tot

def toon_cell(c, t, d, p, X):
    mode = p.get('mode', 'layers')
    c.clear(C(CREAM))
    title(c, t, p)
    k0 = e_out(prog(t, 0.0, 0.4))
    if mode in ('layers', 'short'):
        cx, cy, w = 860, 560, 1120
        c.save(); c.translate(cx, cy); c.scale(lerp(0.85, 1.0, k0), lerp(0.85, 1.0, k0)); c.translate(-cx, -cy)
        # pouch outline
        rrect(c, cx - w / 2 - 40, cy - 250, w + 80, 500, 40, POUCH, 255, shadow=(0, 14, 24, 120))
        sh_t = at(X, p, 'short_at', d * 0.45) if mode == 'short' else 999
        sep_hl = e_out(prog(t, at(X, p, 'sep_at', 99), 0.3)) if mode == 'layers' else 0
        rows, tot = _layers(c, cx, cy, w, 4, t=t, sep_hl=sep_hl)
        # tabs
        c.drawRect(skia.Rect.MakeXYWH(cx - w / 2 - 120, cy - 140, 90, 60), paint('#C9CED6'))
        c.drawRect(skia.Rect.MakeXYWH(cx - w / 2 - 120, cy + 80, 90, 60), paint('#8E949E'))
        text(c, '+', cx - w / 2 - 160, cy - 92, font('anton', 70), RED, 'c')
        text(c, '−', cx - w / 2 - 160, cy + 132, font('anton', 70), INK, 'c')
        if mode == 'short' and t > sh_t:
            kk = e_out(prog(t, sh_t, 0.3))
            # the separator vanishes at one spot; layers touch
            sx, sy = cx + 160, rows[5][1]
            c.drawRect(skia.Rect.MakeXYWH(sx - 40 * kk, rows[4][1] - 4, 80 * kk, 60), paint(CATH))
            c.drawRect(skia.Rect.MakeXYWH(sx - 30 * kk, sy, 60 * kk, 34), paint(ANOD))
            heat = e_in(prog(t, sh_t + 0.25, max(0.8, d - sh_t - 0.6)))
            glow(c, sx, sy, 160 + 900 * heat, '#FF6A00', 200 * clamp(heat * 1.5 + 0.2))
            spark(c, sx, sy, t, sh_t, 110)
        c.restore()
        if mode == 'layers':
            items = [('POSITIVE (+)', CATH, WHITE, rows[0][1] + 17, 'pos_at', 0.4, 300), ('NEGATIVE (−)', ANOD, WHITE, rows[2][1] + 17, 'neg_at', 0.9, 470)]
            for s_, bg, fg, yy, key, dft, py in items:
                a_ = at(X, p, key, dft)
                if t > a_: arrow(c, 1540, py, 1420, yy, e_out(prog(t, a_, 0.3)), INK, sw=6, curve=0.1, head=20)
                pill(c, s_, 1700, py, 34, bg, fg, sc=pop(t, a_))
            a_ = at(X, p, 'sep_at', 1.4)
            if t > a_: arrow(c, 1560, 640, 1420, rows[3][1] + 4, e_out(prog(t, a_, 0.4)), RED, sw=7, curve=0.2, head=24)
            pill(c, 'SEPARATOR', 1700, 660, 38, YEL, INK, sc=pop(t, a_))
            a_ = at(X, p, 'hair_at', 99)
            marker(c, 'thinner than\na human hair', 860, 930, 58, RED, -3, prog_=e_out(prog(t, a_, 0.5)))
        else:
            a_ = at(X, p, 'short_at', d * 0.45)
            stamp(c, 'SHORT CIRCUIT', 1560, 300, t, a_ + 0.3, 90, RED, -8)
            ah = at(X, p, 'heat_at', a_ + 1.0)
            if t > ah:
                pill(c, 'ALL THE ENERGY → HEAT', 860, 960, 44, RED, WHITE, sc=pop(t, ah))
    elif mode == 'pinch':
        # the casing presses the corner of the cell
        cx, cy = 820, 560
        squeeze = e_io(prog(t, at(X, p, 'tight_at', 0.6), 0.8))
        rrect(c, cx - 520, cy - 300, 1040, 600, 50, '#2B2F38', 255, shadow=(0, 16, 26, 140))
        text(c, 'PHONE CASING', cx - 480, cy - 250, font('archivo', 30), '#9AA3B2', 'l')
        # cell
        cw, ch = 900, 440
        rrect(c, cx - cw / 2, cy - ch / 2, cw, ch, 30, POUCH)
        _layers(c, cx, cy, cw - 60, 3, t=t, ions=False, bend=60 * squeeze)
        # pressing wall
        wx = cx + 470 - 80 * squeeze
        c.drawRect(skia.Rect.MakeXYWH(wx, cy - 300, 70, 600), paint('#5A606C'))
        for i in range(3):
            arrow(c, wx + 220, cy - 120 + i * 120, wx + 90, cy - 120 + i * 120, squeeze, RED, sw=8, curve=0, head=24)
        # zoom circle on corner
        kz = e_out(prog(t, at(X, p, 'corner_at', 1.6), 0.4))
        if kz > 0:
            zx, zy, zr = 1530, 330, 220 * kz
            c.save(); c.clipPath(_circ(zx, zy, zr))
            c.drawRect(skia.Rect.MakeXYWH(zx - zr, zy - zr, 2 * zr, 2 * zr), paint(POUCH))
            for j in range(5):
                yy = zy - 100 + j * 44 + (j * 14 * squeeze)
                col = CATH if j % 2 == 0 else ANOD
                c.drawLine(zx - zr, yy - 40 * squeeze, zx + zr, yy + 60 * squeeze - j * 18 * squeeze, paint(col, 255, 'stroke', 26))
            spark(c, zx + 30, zy + 20, t, at(X, p, 'corner_at', 1.6) + 0.6, 70)
            c.restore()
            c.drawCircle(zx, zy, zr, paint(RED, 255, 'stroke', 10))
            c.drawLine(zx - zr * 0.7, zy + zr * 0.7, cx + 380, cy + 150, paint(RED, 255 * kz, 'stroke', 6))
            pill(c, 'LAYERS PINCHED', zx, zy + zr + 50, 36, RED, WHITE, sc=pop(t, at(X, p, 'corner_at', 1.6) + 0.3))
        pill(c, p.get('tag', 'BATTERY A · CASING TOO TIGHT'), cx, 960, 40, YEL, INK, sc=pop(t, 0.2))
    elif mode == 'burr':
        cx, cy = W / 2 - 120, 580
        # zoomed cross-section: cathode / separator / anode with a weld tab and burr
        c.drawRect(skia.Rect.MakeXYWH(200, cy - 230, 1300, 190), paint(CATH))
        c.drawRect(skia.Rect.MakeXYWH(200, cy - 40, 1300, 26), paint(SEPC))
        c.drawRect(skia.Rect.MakeXYWH(200, cy - 14, 1300, 190), paint(ANOD))
        text(c, 'POSITIVE', 240, cy - 180, font('anton', 48), WHITE, 'l')
        text(c, 'SEPARATOR', 240, cy - 18, font('archivo', 20), INK, 'l')
        text(c, 'NEGATIVE', 240, cy + 120, font('anton', 48), WHITE, 'l')
        # weld tab
        c.drawRect(skia.Rect.MakeXYWH(cx - 120, cy - 330, 240, 120), paint('#C9CED6'))
        text(c, 'WELD', cx, cy - 255, font('anton', 44), INK, 'c')
        kb = e_io(prog(t, at(X, p, 'burr_at', 0.6), 0.9))
        tip = cy - 210 + 260 * kb
        pth = P(); pth.moveTo(cx - 34, cy - 212); pth.lineTo(cx + 6, tip); pth.lineTo(cx + 34, cy - 212); pth.close()
        c.drawPath(pth, paint('#D7DCE3')); c.drawPath(pth, paint(OUT, 255, 'stroke', 4))
        a_ = at(X, p, 'burr_at', 0.6)
        pill(c, 'WELDING BURR', cx + 330, cy - 300, 40, YEL, INK, sc=pop(t, a_ + 0.2))
        if t > a_ + 0.2: arrow(c, cx + 200, cy - 290, cx + 40, cy - 120, e_out(prog(t, a_ + 0.2, 0.3)), RED, sw=7, curve=0.2)
        if kb > 0.85:
            spark(c, cx, cy - 20, t, a_ + 0.8, 120)
            stamp(c, 'PIERCED', cx + 470, cy + 260, t, a_ + 1.0, 100, RED, -8)
        pill(c, p.get('tag', 'BATTERY B · WELDING DEFECT'), W / 2, 960, 40, YEL, INK, sc=pop(t, 0.2))

def _circ(x, y, r):
    pth = P(); pth.addCircle(x, y, r); return pth

# ================================================================== THERMAL RUNAWAY CHAIN
def toon_runaway(c, t, d, p, X):
    radial_bg(c, '#2A1612', '#0B0505')
    title(c, t, p, RED, WHITE)
    n = 6
    t0 = at(X, p, 'start_at', 0.5)
    gap = p.get('gap', max(0.25, (d - t0 - 0.6) / n))
    x0 = 330
    for i in range(n):
        x = x0 + i * 210
        kin = pop(t, 0.05 * i, 0.3)
        ti = t0 + i * gap
        heat = e_out(prog(t, ti, gap * 0.9))
        y = 640
        c.save(); c.translate(x, y); c.scale(kin, kin)
        if heat > 0.2:
            glow(c, 0, -40, 180 * heat, '#FF5A00', 160 * heat)
        col = '#6E7685' if heat <= 0 else ('#C2452D' if heat > 0.6 else '#A0634A')
        rrect(c, -70, -200, 140, 360, 30, col, 255, shadow=(0, 12, 20, 140))
        c.drawRect(skia.Rect.MakeXYWH(-40, -224, 80, 30), paint('#9AA3B2'))
        text(c, '+', 0, -110, font('anton', 60), WHITE, 'c', a=200)
        if heat > 0.5:
            flame(c, 0, -220, 0.9 * e_out(prog(t, ti + gap * 0.5, 0.3)), t, i)
            smoke(c, 0, -330, t, 5, 60, 300, 40, 110, i)
        c.restore()
        # heat wave to the next cell
        if heat > 0.4 and i < n - 1:
            kw = prog(t, ti + gap * 0.4, gap * 0.6)
            for j in range(3):
                xx = x + 70 + 70 * kw + j * 14
                c.drawArc(skia.Rect.MakeXYWH(xx - 30, 560 - 50, 60, 100), -60, 120, False, paint('#FF8A1F', 220 * (1 - kw), 'stroke', 6))
    v = e_in(prog(t, t0, max(1.0, d - t0)))
    thermo(c, 1640, 820, 0.08 + 0.92 * v, t)
    a_ = at(X, p, 'name_at', None)
    if a_ is not None:
        pill(c, 'THERMAL RUNAWAY', W / 2, 960, 52, RED, WHITE, sc=pop(t, a_))

# ================================================================== FIRE THAT RE-FLARES
def toon_reflare(c, t, d, p, X):
    radial_bg(c, '#2A1612', '#0B0505')
    title(c, t, p, RED, WHITE)
    cx, cy = 900, 720
    ka = at(X, p, 'out_at', 0.8)
    kf = at(X, p, 'flare_at', d * 0.65)
    rrect(c, cx - 150, cy - 120, 300, 200, 26, '#3A3E46', 255, shadow=(0, 12, 22, 150))
    s = 1.4
    if t > ka: s = lerp(1.4, 0.0, e_out(prog(t, ka, 0.6)))
    if t > kf: s = lerp(0.0, 1.7, e_back(prog(t, kf, 0.4)))
    flame(c, cx, cy - 110, s, t, 3)
    if ka < t < kf + 0.3:
        # extinguisher spray
        for i in range(24):
            ph = (t * 1.6 + i / 24) % 1
            c.drawCircle(lerp(1500, cx + 60, ph), lerp(420, cy - 150, ph) + math.sin(i) * 40 * ph, 16 + 20 * ph, paint(WHITE, 160 * (1 - ph)))
        rrect(c, 1500, 330, 120, 300, 30, RED)
        c.drawRect(skia.Rect.MakeXYWH(1520, 290, 80, 50), paint(INK))
    if t > kf - 0.3 or True:
        glow(c, cx, cy - 20, 220, '#FF7A00', 150 * clamp((t - kf) * 2) if t > kf else 60)
    for i in range(4):
        ph = (t * 0.6 + i / 4) % 1
        text(c, 'GAS', cx - 240 + i * 160, cy - 260 - ph * 200, font('archivo', 34), '#AAB0B8', 'c', a=200 * math.sin(ph * math.pi))
    if t > kf + 0.2:
        stamp(c, 'IT FLARES BACK UP', W / 2 + 330, 300, t, kf + 0.2, 80, RED, -8)
    pill(c, p.get('label', 'THE BATTERY MAKES ITS OWN HEAT'), W / 2, 980, 40, YEL, INK, sc=pop(t, 0.3))

# ================================================================== PLANE CUTAWAYS
def _plane_side(c, x, y, s, t):
    """747F side silhouette, nose to the right. returns nothing"""
    c.save(); c.translate(x, y); c.scale(s, s)
    body = P()
    body.moveTo(-820, -20); body.lineTo(560, -60); body.cubicTo(640, -62, 700, -150, 760, -150)
    body.cubicTo(820, -150, 880, -110, 900, -20); body.cubicTo(905, 20, 880, 60, 820, 70)
    body.lineTo(-700, 70); body.cubicTo(-780, 60, -840, 20, -820, -20); body.close()
    c.drawPath(body, paint('#E9ECEF'))
    # tail
    tail = P(); tail.moveTo(-820, -20); tail.lineTo(-900, -260); tail.lineTo(-800, -260); tail.lineTo(-640, -40); tail.close()
    c.drawPath(tail, paint('#5C3A21'))
    # wing
    wing = P(); wing.moveTo(-60, 40); wing.lineTo(-360, 200); wing.lineTo(-250, 210); wing.lineTo(120, 60); wing.close()
    c.drawPath(wing, paint('#C8CDD3'))
    c.drawPath(body, paint('#8A929C', 255, 'stroke', 5))
    c.restore()

def toon_plane(c, t, d, p, X):
    mode = p.get('mode', 'cargo')
    if mode == 'cargo':
        lin_bg(c, '#1D2A44', '#0D1422')
        title(c, t, p)
        drift = math.sin(t * 1.2) * 8
        x, y, s = W / 2 - 60, H / 2 + 60 + drift, 1.0
        _plane_side(c, x, y, s, t)
        # cutaway: main deck pallets
        deck_y = y - 20
        bat_i = 3
        ka = at(X, p, 'bat_at', 0.6)
        kfire = at(X, p, 'fire_at', ka + 0.6)
        ksm = at(X, p, 'smoke_at', 99)
        for i in range(8):
            px = x - 640 + i * 150
            col = '#B08A5A' if i != bat_i else ('#B08A5A' if t < ka else '#E8B43A')
            c.drawRoundRect(skia.Rect.MakeXYWH(px, deck_y - 30, 120, 80), 8, 8, paint(col))
            c.drawRoundRect(skia.Rect.MakeXYWH(px, deck_y - 30, 120, 80), 8, 8, paint('#5E4A30', 255, 'stroke', 4))
        bx = x - 640 + bat_i * 150 + 60
        if t > ka:
            pill(c, '81,000+ LITHIUM BATTERIES', bx, deck_y - 200, 34, YEL, INK, sc=pop(t, ka))
            arrow(c, bx, deck_y - 170, bx, deck_y - 50, e_out(prog(t, ka + 0.15, 0.3)), YEL, sw=6, curve=0, head=20)
        if t > kfire:
            sp = e_in(prog(t, kfire, max(1.0, d - kfire)))
            glow(c, bx, deck_y + 10, 140 + 500 * sp, '#FF5A00', 210)
            for j in range(-2, 3):
                fx = bx + j * 90 * (0.3 + sp)
                flame(c, fx, deck_y + 50, 0.45 + 0.25 * sp, t, j)
        if t > ksm:
            sp = e_out(prog(t, ksm, max(0.8, d - ksm - 0.3)))
            # smoke moving forward to the cockpit
            for i in range(16):
                ph = (t * 0.5 + i / 16) % 1
                sx = lerp(bx, x + 820, min(1, sp * 1.1) * (0.3 + 0.7 * ph))
                c.drawCircle(sx, deck_y - 10 + math.sin(i) * 20, 40 + 30 * ph, paint('#50545A', 190, blur=10))
            cx_ = x + 800
            c.drawCircle(cx_, y - 90, 70, paint('#3D4046', 255 * sp, blur=8))
            pill(c, 'SMOKE IN THE COCKPIT', min(cx_ - 40, W - 300), y - 290, 40, RED, WHITE, sc=pop(t, ksm + 0.3))
    else:
        # cabin cross-section with overhead bins
        c.clear(C('#1A1F2B'))
        title(c, t, p)
        cx, cy = W / 2, H / 2 + 60
        R = 430
        c.drawCircle(cx, cy, R + 24, paint('#C9CED6'))
        c.drawCircle(cx, cy, R, paint('#EDE7DC'))
        c.drawRect(skia.Rect.MakeXYWH(cx - R, cy + 180, 2 * R, R), paint('#1A1F2B'))
        c.drawRect(skia.Rect.MakeXYWH(cx - R + 30, cy + 150, 2 * R - 60, 40), paint('#6C6F78'))
        # seats + passengers
        for sx in (-300, -200, -100, 100, 200, 300):
            c.drawRoundRect(skia.Rect.MakeXYWH(cx + sx - 40, cy - 20, 80, 170), 16, 16, paint('#3B5BA5'))
            c.drawCircle(cx + sx, cy - 50, 34, paint('#E2B48C'))
            c.drawArc(skia.Rect.MakeXYWH(cx + sx - 34, cy - 86, 68, 50), 180, 180, True, paint('#4A3426'))
        # bins
        bins = [(-250, -260), (250, -260)]
        hot = p.get('hot', 1)
        ks = at(X, p, 'smoke_at', 0.8)
        kf = at(X, p, 'fire_at', 99)
        for j, (bx_, by_) in enumerate(bins):
            pth = P(); pth.moveTo(cx + bx_ - 150, cy + by_ - 70); pth.lineTo(cx + bx_ + 150, cy + by_ - 70)
            pth.lineTo(cx + bx_ + 150, cy + by_ + 60); pth.lineTo(cx + bx_ - 150, cy + by_ + 60); pth.close()
            c.drawPath(pth, paint('#D2D6DD')); c.drawPath(pth, paint('#7D838D', 255, 'stroke', 5))
            # bags
            c.drawRoundRect(skia.Rect.MakeXYWH(cx + bx_ - 130, cy + by_ - 50, 150, 90), 12, 12, paint('#6B4E3A'))
            if j == hot:
                pbx, pby = cx + bx_ + 80, cy + by_ + 10
                rrect(c, pbx - 36, pby - 22, 72, 44, 8, '#22252B')
                if t > ks:
                    hh = e_out(prog(t, ks, 0.6))
                    glow(c, pbx, pby, 120 * hh, '#FF6A00', 200)
                    smoke(c, pbx, pby - 10, t, 10, 170, 320, 50, 170 * hh, 2)
                    # smoke pours out under the bin into the cabin
                    for i in range(8):
                        ph = (t * 0.6 + i / 8) % 1
                        c.drawCircle(pbx - 60 + i * 20, pby + 70 + 160 * ph, 30 + 30 * ph, paint('#5A5E66', 150 * (1 - ph), blur=10))
                if t > kf:
                    flame(c, pbx, pby + 20, e_out(prog(t, kf, 0.4)) * 0.8, t, 5)
                    glow(c, pbx, cy - R + 20, 200 * e_out(prog(t, kf, 0.6)), '#FF4A00', 220)
        if t > ks:
            pill(c, p.get('label', 'POWER BANK IN THE OVERHEAD BIN'), cx, 980, 40, RED, WHITE, sc=pop(t, ks + 0.2))
        if p.get('hidden'):
            kh = at(X, p, 'hidden_at', d * 0.5)
            marker(c, 'nobody can\nsee it', cx + 650, cy - 300, 56, YEL, -6, prog_=e_out(prog(t, kh, 0.5)))

# ================================================================== VISIBLE vs HIDDEN
def toon_visible(c, t, d, p, X):
    c.clear(C(CREAM))
    title(c, t, p)
    for side in (0, 1):
        cx = 520 if side == 0 else 1400
        k = pop(t, 0.1 + side * at(X, p, 'b_at', 1.2), 0.4)
        if k <= 0: continue
        c.save(); c.translate(cx, 560); c.scale(k, k)
        if side == 0:
            # hand holding a smoking power bank, crew sees it
            c.drawRoundRect(skia.Rect.MakeXYWH(-60, 60, 120, 260), 40, 40, paint('#E2B48C'))
            rrect(c, -90, -60, 180, 130, 16, '#22252B')
            smoke(c, 0, -70, t, 6, 60, 220, 34, 140)
            c.drawCircle(220, -120, 60, paint('#E2B48C'))
            c.drawRect(skia.Rect.MakeXYWH(170, -60, 100, 200), paint('#1F3A6B'))
            text(c, '!', 220, -150, font('anton', 120), RED, 'c')
        else:
            rrect(c, -260, -170, 520, 220, 20, '#D2D6DD')
            c.drawRect(skia.Rect.MakeXYWH(-260, 10, 520, 40), paint('#9AA0AA'))
            rrect(c, 60, -90, 110, 70, 10, '#22252B')
            glow(c, 115, -55, 120, '#FF6A00', 180)
            smoke(c, 115, -100, t, 8, 120, 120, 40, 120)
        c.restore()
        lab = 'IN YOUR HAND: CREW SEES IT' if side == 0 else 'IN A BIN: HIDDEN'
        pill(c, lab, cx, 930, 40, GREEN if side == 0 else RED, WHITE, sc=k)
        if side == 0: draw_check(c, cx, 230, 64, t, 0.6)
        else: draw_x(c, cx, 230, 64, t, at(X, p, 'b_at', 1.2) + 0.4)

# ================================================================== CHARGER INSIDES
def _charger(c, cx, cy, s, gap, t, zap_t=None, lab=True):
    c.save(); c.translate(cx, cy); c.scale(s, s)
    rrect(c, -300, -220, 600, 440, 40, WHITE, 255, shadow=(0, 16, 28, 140))
    c.drawRoundRect(skia.Rect.MakeXYWH(-300, -220, 600, 440), 40, 40, paint('#B9BEC7', 255, 'stroke', 6))
    # prongs
    for py in (-90, 90):
        c.drawRect(skia.Rect.MakeXYWH(-380, py - 20, 90, 40), paint('#C9CED6'))
    # HV side
    hv_w = 260 - gap / 2
    c.drawRoundRect(skia.Rect.MakeXYWH(-270, -180, hv_w, 360), 20, 20, paint('#F6C9C4'))
    text(c, 'WALL', -270 + hv_w / 2, -40, font('anton', 54), RED, 'c')
    text(c, 'VOLTAGE', -270 + hv_w / 2, 20, font('anton', 54), RED, 'c')
    # LV side
    lv_x = -10 + gap / 2
    c.drawRoundRect(skia.Rect.MakeXYWH(lv_x, -180, 280 - gap / 2, 360), 20, 20, paint('#C9EED2'))
    text(c, '5 V', lv_x + (280 - gap / 2) / 2, 10, font('anton', 64), '#1E7A3C', 'c')
    # usb port
    c.drawRect(skia.Rect.MakeXYWH(280, -30, 40, 60), paint('#3A3F4B'))
    if zap_t is not None and t > zap_t:
        pth = bolt_path(-10 - gap / 2, -60, lv_x + 10, 40, 6, 16, int(t * 20))
        c.drawPath(pth, paint('#FFF4B0', 255, 'stroke', 14))
        c.drawPath(pth, paint('#6EC6FF', 255, 'stroke', 5))
        glow(c, -10, 0, 110, '#9AD8FF', 180)
    c.restore()

def toon_charger(c, t, d, p, X):
    mode = p.get('mode', 'compare')
    radial_bg(c, '#26304A', '#121722')
    title(c, t, p)
    if mode == 'inside':
        k = pop(t, 0.0, 0.4)
        _charger(c, W / 2, H / 2 + 20, 1.35 * k, 160, t)
        pill(c, 'DANGEROUS SIDE', W / 2 - 330, 200, 38, RED, WHITE, sc=pop(t, at(X, p, 'hv_at', 0.5)))
        pill(c, 'GOES TO YOUR PHONE', W / 2 + 330, 200, 38, GREEN, WHITE, sc=pop(t, at(X, p, 'lv_at', 1.2)))
    elif mode == 'compare':
        kb = at(X, p, 'b_at', 1.0)
        for side in (0, 1):
            k = pop(t, 0.05 if side == 0 else kb, 0.4)
            if k <= 0: continue
            cx = 520 if side == 0 else 1400
            gap = 150 if side == 0 else 12
            zt = at(X, p, 'zap_at', kb + 0.8) if side == 1 else None
            _charger(c, cx, 520, 1.05 * k, gap, t, zt)
            if side == 0:
                pill(c, 'REAL: SAFE GAP', cx, 880, 42, GREEN, WHITE, sc=k)
                draw_check(c, cx + 270, 250, 54, t, 0.5)
            else:
                pill(c, 'BAD FAKE: A HAIR APART', cx, 880, 42, RED, WHITE, sc=k)
                draw_x(c, cx + 270, 250, 54, t, kb + 0.5)
    else:  # zap: voltage runs down the cable into the hand
        kz = at(X, p, 'zap_at', 0.8)
        _charger(c, 360, 420, 0.75, 12, t, kz)
        cable = P(); cable.moveTo(600, 420); cable.cubicTo(900, 420, 900, 800, 1180, 760)
        c.drawPath(cable, paint(WHITE, 255, 'stroke', 18))
        if t > kz:
            u = e_out(prog(t, kz, 0.5))
            meas = skia.PathMeasure(cable, False)
            L = meas.getLength()
            for i in range(6):
                q = (u - i * 0.06)
                if q <= 0: continue
                pos, _ = meas.getPosTan(L * min(1, q))
                glow(c, pos.x(), pos.y(), 60, '#9AD8FF', 220)
        phone_front(c, 1320, 620, 0.55, 12)
        c.drawRoundRect(skia.Rect.MakeXYWH(1300, 740, 280, 140), 60, 60, paint('#E2B48C'))
        if t > kz + 0.45:
            spark(c, 1360, 760, t, kz + 0.45, 120, '#9AD8FF')
            stamp(c, 'FULL WALL VOLTAGE', W / 2 + 120, 180, t, kz + 0.6, 80, RED, -6)

# ================================================================== REAL vs FAKE BATTERY
def _bat_pack(c, cx, cy, s, kind, xray, t):
    c.save(); c.translate(cx, cy); c.scale(s, s)
    rrect(c, -200, -280, 400, 560, 28, '#2E3440', 255, shadow=(0, 16, 26, 150))
    if xray < 1:
        a = 255 * (1 - xray)
        c.drawRect(skia.Rect.MakeXYWH(-170, -200, 340, 300), paint('#E9ECEF', a))
        text(c, 'KYOCERA', 0, -100, font('anton', 64), '#2E3440', 'c', a=a)
        text(c, 'Li-ion 3.7V', 0, -30, font('archivo', 34), '#2E3440', 'c', a=a)
        text(c, 'GENUINE', 0, 50, font('archivo', 30), '#1E7A3C', 'c', a=a)
    if xray > 0:
        a = 255 * xray
        c.drawRoundRect(skia.Rect.MakeXYWH(-190, -270, 380, 540), 24, 24, paint('#0E3B5A', a))
        if kind == 'real':
            c.drawRoundRect(skia.Rect.MakeXYWH(-150, -160, 300, 380), 20, 20, paint('#7FB6E8', a))
            text(c, 'TESTED CELL', 0, 40, font('anton', 40), '#0E3B5A', 'c', a=a)
            c.drawRect(skia.Rect.MakeXYWH(-150, -250, 300, 70), paint('#3DBE5A', a))
            for i in range(6):
                c.drawRect(skia.Rect.MakeXYWH(-130 + i * 46, -236, 24, 40), paint('#1E5E2C', a))
            text(c, 'PROTECTION CIRCUIT', 0, -265, font('archivo', 22), WHITE, 'c', a=a)
        else:
            c.drawRoundRect(skia.Rect.MakeXYWH(-120, -120, 240, 300), 20, 20, paint('#B07A6A', a))
            text(c, 'CHEAP CELL', 0, 40, font('anton', 40), WHITE, 'c', a=a)
            c.drawRect(skia.Rect.MakeXYWH(-150, -250, 300, 70), paint('#000000', a * 0.0))
            text(c, 'NO PROTECTION', 0, -205, font('anton', 40), RED, 'c', a=a)
    c.restore()

def toon_fakebat(c, t, d, p, X):
    c.clear(C(CREAM))
    title(c, t, p)
    kx = e_io(prog(t, at(X, p, 'xray_at', d * 0.45), 0.6))
    for side in (0, 1):
        k = pop(t, 0.1 + 0.2 * side, 0.4)
        cx = 620 if side == 0 else 1300
        _bat_pack(c, cx, 520, k, 'real' if side == 0 else 'fake', kx, t)
        if kx > 0.9:
            if side == 0:
                pill(c, 'REAL', cx, 900, 46, GREEN, WHITE, sc=pop(t, at(X, p, 'xray_at', d * 0.45) + 0.6))
            else:
                pill(c, 'FAKE', cx, 900, 46, RED, WHITE, sc=pop(t, at(X, p, 'xray_at', d * 0.45) + 0.8))
    if kx < 0.5:
        marker(c, 'look identical', W / 2, 930, 60, RED, -3, prog_=e_out(prog(t, 0.6, 0.5)))
    else:
        pill(c, 'X-RAY', W / 2, 180, 36, INK, WHITE, sc=pop(t, at(X, p, 'xray_at', d * 0.45)))

# ================================================================== VOLTAGE DIP / THROTTLE
def toon_throttle(c, t, d, p, X):
    mode = p.get('mode', 'dip')
    c.clear(C(CREAM))
    title(c, t, p)
    if mode == 'dip':
        x0, x1, y0, y1 = 220, 1300, 220, 860
        c.drawLine(x0, y1, x1, y1, paint(INK, 255, 'stroke', 5)); c.drawLine(x0, y0, x0, y1, paint(INK, 255, 'stroke', 5))
        text(c, 'VOLTAGE', x0 - 20, y0 - 30, font('anton', 40), INK, 'l')
        cut = y0 + (y1 - y0) * 0.62
        ka = e_out(prog(t, 0.3, 0.4))
        c.drawLine(x0, cut, x0 + (x1 - x0) * ka, cut, paint(RED, 255, 'stroke', 5))
        text(c, 'SHUTDOWN LINE', x1 - 10, cut - 18, font('archivo', 28), RED, 'r', a=255 * ka)
        kp = e_io(prog(t, 0.5, max(1.0, d * 0.6)))
        n = 120
        m = max(2, int(n * kp))
        for kind, base, dip, col in (('new', 0.25, 0.22, GREEN), ('old', 0.45, 0.32, RED)):
            if kind == 'old' and t < at(X, p, 'old_at', 1.0): continue
            pth = P()
            for i in range(m):
                u = i / (n - 1)
                v = base + (dip if 0.45 < u < 0.6 else 0) * math.sin(min(1, max(0, (u - 0.45) / 0.15)) * math.pi)
                x = x0 + (x1 - x0) * u; y = y0 + (y1 - y0) * v
                if i == 0: pth.moveTo(x, y)
                else: pth.lineTo(x, y)
            c.drawPath(pth, paint(col, 255, 'stroke', 8))
        text(c, 'NEW BATTERY', x0 + 30, y0 + (y1 - y0) * 0.25 - 26, font('archivo', 30), '#1E7A3C', 'l')
        if t > at(X, p, 'old_at', 1.0):
            text(c, 'OLD BATTERY', x0 + 30, y0 + (y1 - y0) * 0.45 - 26, font('archivo', 30), RED, 'l')
        # phone on the right: goes dark when old battery dips
        off = kp > 0.55 and t > at(X, p, 'old_at', 1.0)
        phone_front(c, 1620, 560, 0.85, 0, '#000000' if off else '#2C5DA8')
        if not off:
            battery_icon(c, 1620, 560, 180, 80, 0.35, '#E8B43A')
        else:
            pill(c, 'SHUT DOWN AT 30%', 1620, 960, 36, RED, WHITE, sc=pop(t, 0.5 + max(1.0, d * 0.6) * 0.55))
        pill(c, 'POWER SPIKE', x0 + (x1 - x0) * 0.52, y0 - 10, 32, YEL, INK, sc=pop(t, 0.5 + max(1.0, d * 0.6) * 0.45))
    else:
        # speedometer for the processor
        cx, cy, r = W / 2, 650, 330
        ks = at(X, p, 'slow_at', d * 0.4)
        val = lerp(0.9, 0.3, e_io(prog(t, ks, 0.9)))
        c.save(); c.translate(cx, cy)
        for i in range(30):
            a = math.radians(180 + i * 6.2)
            col = GREEN if i > 18 else ('#E8B43A' if i > 9 else RED)
            c.drawLine(r * 0.82 * math.cos(a), r * 0.82 * math.sin(a), r * math.cos(a), r * math.sin(a), paint(col, 255, 'stroke', 16))
        a = math.radians(180 + 180 * val + math.sin(t * 9) * 1.5)
        c.drawLine(0, 0, r * 0.75 * math.cos(a), r * 0.75 * math.sin(a), paint(INK, 255, 'stroke', 14))
        c.drawCircle(0, 0, 28, paint(INK))
        c.restore()
        text(c, 'PROCESSOR SPEED', cx, cy + 120, font('anton', 64), INK, 'c')
        battery_icon(c, 300, 300, 200, 90, 0.25, RED)
        text(c, 'OLD BATTERY', 300, 420, font('anton', 44), RED, 'c')
        if t > ks + 0.6:
            stamp(c, 'SLOWED DOWN', 1560, 330, t, ks + 0.6, 90, RED, -8)
        for i, (s_, key) in enumerate((('FEWER SHUTDOWNS', 'few_at'), ('SLOWER PHONE', 'slower_at'))):
            a_ = at(X, p, key, None)
            if a_ is not None:
                pill(c, s_, 520 + i * 880, 980, 40, GREEN if i == 0 else RED, WHITE, sc=pop(t, a_))

# ================================================================== SWELLING BATTERY
def toon_swell(c, t, d, p, X):
    mode = p.get('mode', 'swell')
    radial_bg(c, '#2A2F3A', '#0C0E12')
    title(c, t, p)
    cx, cy = W / 2, H / 2 + 40
    ks = e_io(prog(t, at(X, p, 'swell_at', 0.6), max(0.8, d * 0.5)))
    # side view of a phone: screen on top, back below, battery in between (drawn big)
    L = 1200
    heat = clamp(t / max(d, 0.1) * 1.3)
    c.save(); c.translate(cx, cy + 20)
    glow(c, 0, 20, 300 + 300 * heat, '#FF5A00', 60 + 120 * heat)
    bulge = 190 * ks
    pop_k = e_out(prog(t, at(X, p, 'pop_at', 99), 0.5)) if mode == 'pop' else 0.0
    # back cover (pops off in 'pop' mode)
    c.save(); c.translate(0, 90 + 120 * pop_k); c.rotate(10 * pop_k)
    c.drawRoundRect(skia.Rect.MakeXYWH(-L / 2, 0, L, 64), 22, 22, paint('#3A3F4B'))
    c.drawRoundRect(skia.Rect.MakeXYWH(-L / 2, 0, L, 64), 22, 22, paint('#20242C', 255, 'stroke', 5))
    text(c, 'BACK', 0, 130, font('anton', 44), '#9AA3B2', 'c')
    c.restore()
    # battery pillow
    pth = P(); pth.moveTo(-L / 2 + 60, 90 + 60 * pop_k)
    pth.cubicTo(-L / 4, 30 - bulge + 60 * pop_k, L / 4, 30 - bulge + 60 * pop_k, L / 2 - 60, 90 + 60 * pop_k)
    pth.cubicTo(L / 4, 100 + 60 * pop_k + bulge * 0.4 * pop_k, -L / 4, 100 + 60 * pop_k + bulge * 0.4 * pop_k, -L / 2 + 60, 90 + 60 * pop_k)
    pth.close()
    bcol = '#C9CED6' if heat < 0.5 else '#D9B9A0'
    c.drawPath(pth, paint(bcol)); c.drawPath(pth, paint('#7D838D', 255, 'stroke', 6))
    text(c, 'BATTERY', 0, 80 - bulge * 0.35 + 60 * pop_k, font('anton', 50), INK, 'c')
    # screen lifted by bulge
    lift = max(0, bulge - 20)
    ang = -min(10, lift / 14)
    c.save(); c.translate(-L / 2, -40 - lift * 0.55); c.rotate(ang * 0.5)
    c.drawRoundRect(skia.Rect.MakeXYWH(0, -40, L, 70), 22, 22, paint('#15171C'))
    c.drawRoundRect(skia.Rect.MakeXYWH(16, -30, L - 32, 22), 9, 9, paint('#2C5DA8'))
    text(c, 'SCREEN', L / 2, -66, font('anton', 44), WHITE, 'c')
    c.restore()
    if ks > 0.5:
        for ax in (-380, -200, 200, 380):
            arrow(c, ax, -90 - lift * 0.5, ax, -230 - lift * 0.5, e_out(prog(t, at(X, p, 'swell_at', 0.6) + 0.4, 0.3)), RED, sw=9, curve=0, head=26)
    c.restore()
    pill(c, p.get('label', 'SWOLLEN BATTERY'), cx, 220, 46, RED, WHITE, sc=pop(t, at(X, p, 'label_at', 0.4)))
    if p.get('note'):
        marker(c, p['note'], cx, 1000, 56, YEL, -3, prog_=e_out(prog(t, at(X, p, 'note_at', 1.0), 0.5)))

# ================================================================== MANDATORY UPDATE
def toon_update(c, t, d, p, X):
    radial_bg(c, '#26304A', '#121722')
    title(c, t, p)
    mode = p.get('mode', 'update')
    k = pop(t, 0.0, 0.4)
    phone_front(c, 620, 560, 1.0 * k, -3, '#F4F6FA')
    if k < 0.5: return
    c.save(); c.translate(620, 560); c.rotate(-3)
    if mode == 'update':
        text(c, 'SYSTEM UPDATE', 0, -200, font('anton', 46), INK, 'c')
        rrect(c, -110, -150, 220, 50, 25, RED)
        text(c, 'MANDATORY', 0, -114, font('anton', 34), WHITE, 'c')
        kb = e_io(prog(t, 0.4, max(0.8, d * 0.5)))
        c.drawRoundRect(skia.Rect.MakeXYWH(-130, -20, 260, 30), 15, 15, paint('#D5DAE3'))
        c.drawRoundRect(skia.Rect.MakeXYWH(-130, -20, 260 * kb, 30), 15, 15, paint('#2C5DA8'))
        text(c, f'{int(kb * 100)}%', 0, 70, font('anton', 50), INK, 'c')
        text(c, 'NO OPT-OUT', 0, 200, font('archivo', 30), RED, 'c', a=255 * clamp(kb * 2 - 0.4))
    c.restore()
    # right side: battery capacity + charging speed shrink after 400 cycles
    kc = at(X, p, 'cyc_at', 0.6)
    pill(c, '400 CHARGE CYCLES', 1380, 240, 40, YEL, INK, sc=pop(t, kc))
    kr = e_io(prog(t, at(X, p, 'cut_at', kc + 0.8), 0.9))
    battery_icon(c, 1340, 470, 420, 170, lerp(1.0, 0.55, kr), lerp(0, 1, kr) > 0.5 and '#E8B43A' or GREEN)
    text(c, 'CAPACITY', 1340, 610, font('anton', 48), WHITE, 'c')
    battery_icon(c, 1340, 780, 300, 120, 0.7, '#6EC6FF', bolt=True, t=t * (1 - 0.8 * kr))
    text(c, 'CHARGING SPEED', 1340, 900, font('anton', 48), WHITE, 'c')
    if kr > 0.9:
        for yy in (470, 780):
            arrow(c, 1620, yy - 60, 1620, yy + 60, 1.0, RED, sw=10, curve=0, head=26)

# ================================================================== ENERGY PACKED IN A PHONE BATTERY
def toon_energy(c, t, d, p, X):
    radial_bg(c, '#2A1612', '#0B0505')
    title(c, t, p, RED, WHITE)
    k = pop(t, 0.0, 0.4)
    c.save(); c.translate(W / 2, H / 2 + 30); c.scale(k, k)
    rrect(c, -200, -320, 400, 640, 40, '#2E3440', 255, shadow=(0, 18, 30, 160))
    c.drawRect(skia.Rect.MakeXYWH(-80, -350, 160, 40), paint('#9AA3B2'))
    pulse = 0.85 + 0.15 * math.sin(t * 5)
    glow(c, 0, 0, 380 * pulse, '#FFB020', 120)
    pth = P(); s = 200
    pth.moveTo(s * 0.2, -s * 1.1); pth.lineTo(-s * 0.55, s * 0.15); pth.lineTo(-s * 0.02, s * 0.15)
    pth.lineTo(-s * 0.25, s * 1.1); pth.lineTo(s * 0.55, -s * 0.15); pth.lineTo(s * 0.02, -s * 0.15); pth.close()
    c.drawPath(pth, paint(YEL)); c.drawPath(pth, paint(OUT, 255, 'stroke', 8))
    c.restore()
    ka = at(X, p, 'short_at', None)
    if ka is not None and t > ka:
        spark(c, W / 2 + 230, H / 2 - 200, t, ka, 110)
        pill(c, 'ONE TINY SHORT CIRCUIT', W / 2, 980, 44, RED, WHITE, sc=pop(t, ka + 0.1))

# ================================================================== GENERIC POWER BANKS (illustration)
def _pbank(c, cx, cy, s, col, rot=0, glow_k=0.0, t=0):
    c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(s, s)
    if glow_k > 0: glow(c, 0, 0, 260, '#FF5A00', 200 * glow_k)
    rrect(c, -110, -190, 220, 380, 34, col, 255, shadow=(0, 14, 24, 150))
    c.drawRoundRect(skia.Rect.MakeXYWH(-110, -190, 220, 380), 34, 34, paint('#000000', 50, 'stroke', 6))
    c.drawRoundRect(skia.Rect.MakeXYWH(-40, -186, 80, 16), 6, 6, paint('#1A1A1A'))   # usb port
    for i in range(4):
        c.drawCircle(-36 + i * 24, 140, 7, paint('#9EF0FF' if i < 3 else '#3A4A55'))
    text(c, '10000', 0, 10, font('anton', 52), '#FFFFFF', 'c', a=200)
    text(c, 'mAh', 0, 52, font('archivo', 26), '#FFFFFF', 'c', a=170)
    if glow_k > 0.3:
        flame(c, 30, -200, 0.6 * glow_k, t, 3)
        smoke(c, 20, -300, t, 5, 50, 220, 40, 100, 4)
    c.restore()

def toon_banks(c, t, d, p, X):
    """row of generic power banks; optional stamp / one overheating"""
    bg_fill(c, t, d, p.get('bg', 'gridglow'), X)
    title(c, t, p)
    cols = p.get('cols', ['#2E3440', '#E5322B', '#2C7BE5', '#F2B705', '#3DBE5A'])
    n = p.get('n', 4)
    hot = p.get('hot')          # index of the overheating one
    hot_at = at(X, p, 'hot_at', 0.6)
    gap = 330 if n > 1 else 0
    x0 = W / 2 - gap * (n - 1) / 2
    for i in range(n):
        k = pop(t, 0.05 + 0.12 * i, 0.35)
        if k <= 0: continue
        gk = e_out(prog(t, hot_at, 0.6)) if hot == i else 0.0
        bob = math.sin(t * 1.5 + i) * 8
        _pbank(c, x0 + i * gap, H / 2 + 60 + bob, k * (1.25 if n == 1 else 0.95), cols[i % len(cols)], rot=(-6 + 4 * i) if n > 1 else -5, glow_k=gk, t=t)
    if p.get('label'):
        pill(c, p['label'], W / 2, H - 110, 40, YEL, INK, sc=pop(t, at(X, p, 'label_at', 0.4)))
    if p.get('stamp'):
        stamp(c, p['stamp'], W / 2 + 280, H / 2 - 40, t, at(X, p, 'stamp_at', d * 0.5), p.get('stamp_size', 120), RED, -12)
    if p.get('note'):
        marker(c, p['note'], W * 0.8, H * 0.22, 58, YEL, -6, prog_=e_out(prog(t, at(X, p, 'note_at', 0.8), 0.45)))
