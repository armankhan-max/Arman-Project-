"""motion-graphics scenes for 'The Most Dangerous Brain Chemical Ever Discovered'
flat 2D cartoon + pseudo-3D molecule renders, same palette as the reference video"""
import skia, math, numpy as np, functools
from core import *
from scenes import words_at, bg_fill, draw_captions, draw_x, draw_check, overlays, fmt_num

def P(): return skia.Path()
DOPA = '#FFC72C'      # dopamine particle colour (yellow, matches key-word colour)
NEON = '#FF5A1F'
BLUE = '#3B82F6'
OUTL = '#141212'

def neuro_bg(c, t, tint='#2A1215', base='#0B0B0D'):
    """dark grid + soft glow, same family as the title/thumb background"""
    grid_bg(c, t, glow=(W / 2, H * 0.55, tint), glow_r=900, base=base, line='#202027')

def head_label(c, s, t, t0=0.05, y=86, bg=YEL, fg=INK, size=40):
    pill(c, s, W / 2, y, size, bg, fg, sc=pop(t, t0))

# =====================================================================  3D MOLECULE
CPK = {'C': ('#4A4E57', 0.40), 'H': ('#ECECEC', 0.25), 'O': ('#E5322B', 0.38), 'N': ('#3B6CF0', 0.39)}

def _ring(cx, cy, r=1.4, a0=0):
    return [(cx + r * math.cos(math.radians(a0 + 60 * k)), cy + r * math.sin(math.radians(a0 + 60 * k))) for k in range(6)]

def _dir(a): return (math.cos(math.radians(a)), math.sin(math.radians(a)))

def _add(p, d, L): return (p[0] + d[0] * L, p[1] + d[1] * L)

@functools.lru_cache(None)
def molecule(name):
    """returns (atoms[(el,x,y,z)], bonds[(i,j,order)]) roughly planar, with hydrogens"""
    A = []; B = []
    def at(el, xy, z=0.0):
        A.append([el, xy[0], xy[1], z]); return len(A) - 1
    def bd(i, j, o=1): B.append((i, j, o))
    ring = _ring(0, 0)
    R = [at('C', p) for p in ring]
    for k in range(6): bd(R[k], R[(k + 1) % 6], 2 if k % 2 == 0 else 1)
    subs = {}
    if name in ('dopamine', 'ldopa', 'amph'):
        ca = at('C', _add(ring[0], _dir(0), 1.5)); bd(R[0], ca)
        cb = at('C', _add(A[ca][1:3], _dir(60), 1.53)); bd(ca, cb)
        if name == 'amph':
            n = at('N', _add(A[cb][1:3], _dir(120), 1.47)); bd(cb, n)
            me = at('C', _add(A[cb][1:3], _dir(0), 1.53)); bd(cb, me)
        else:
            n = at('N', _add(A[cb][1:3], _dir(0), 1.47)); bd(cb, n)
        if name == 'ldopa':
            cc = at('C', _add(A[cb][1:3], _dir(120), 1.52), 0.3); bd(cb, cc)
            o1 = at('O', _add(A[cc][1:3], _dir(180), 1.22), 0.3); bd(cc, o1, 2)
            o2 = at('O', _add(A[cc][1:3], _dir(60), 1.33), 0.4); bd(cc, o2)
        if name in ('dopamine', 'ldopa'):
            o3 = at('O', _add(ring[2], _dir(120), 1.36)); bd(R[2], o3)
            o4 = at('O', _add(ring[3], _dir(180), 1.36)); bd(R[3], o4)
    elif name == 'mptp':
        ring2 = _ring(4.2, 0, 1.4, 0)
        R2 = []
        for k in range(6):
            R2.append(at('N' if k == 0 else 'C', ring2[k]))
        for k in range(6): bd(R2[k], R2[(k + 1) % 6], 2 if k == 2 else 1)
        # connect phenyl (R[0] at angle 0) to ring2 vertex 3 (angle 180)
        bd(R[0], R2[3])
        me = at('C', _add(ring2[0], _dir(0), 1.47)); bd(R2[0], me)
    # hydrogens -------------------------------------------------------
    nb = {i: [] for i in range(len(A))}
    for i, j, o in B: nb[i].append((j, o)); nb[j].append((i, o))
    valence = {'C': 4, 'N': 3, 'O': 2}
    heavy = len(A)
    for i in range(heavy):
        el = A[i][0]
        used = sum(o for _, o in nb[i])
        nh = valence[el] - used
        if nh <= 0: continue
        px, py, pz = A[i][1:]
        vs = []
        for j, _ in nb[i]:
            dx, dy = A[j][1] - px, A[j][2] - py
            L = math.hypot(dx, dy) or 1
            vs.append((dx / L, dy / L))
        ax = -sum(v[0] for v in vs); ay = -sum(v[1] for v in vs)
        L = math.hypot(ax, ay)
        if L < 1e-3: ax, ay = -vs[0][1], vs[0][0]; L = 1
        ax /= L; ay /= L
        bl = 1.0 if el != 'C' else 1.09
        if nh == 1:
            if el == 'O':
                # bend the O-H a little off-axis
                ang = math.atan2(ay, ax) + 0.6
                A.append(['H', px + math.cos(ang) * bl, py + math.sin(ang) * bl, 0.1]); B.append((i, len(A) - 1, 1))
            else:
                A.append(['H', px + ax * bl, py + ay * bl, 0.0]); B.append((i, len(A) - 1, 1))
        else:
            perp = (-ay, ax)
            for k in range(nh):
                if nh == 2:
                    zz = 0.85 if k == 0 else -0.85
                    hx, hy = ax * 0.55, ay * 0.55
                else:
                    ang = 2 * math.pi * k / 3
                    zz = 0.8 * math.cos(ang); s_ = 0.8 * math.sin(ang)
                    hx, hy = ax * 0.45 + perp[0] * s_, ay * 0.45 + perp[1] * s_
                n_ = math.sqrt(hx * hx + hy * hy + zz * zz)
                A.append(['H', px + hx / n_ * bl, py + hy / n_ * bl, pz + zz / n_ * bl]); B.append((i, len(A) - 1, 1))
    arr = np.array([[a[1], a[2], a[3]] for a in A], float)
    arr -= arr.mean(axis=0)
    return [a[0] for a in A], arr, B

def draw_molecule(c, name, cx, cy, scale, ry, rx=0.35, a=255, glow=True, tint=None, k_build=1.0):
    els, xyz, bonds = molecule(name)
    # rotation
    cy_, sy_ = math.cos(ry), math.sin(ry)
    cx_, sx_ = math.cos(rx), math.sin(rx)
    X = xyz[:, 0] * cy_ + xyz[:, 2] * sy_
    Z = -xyz[:, 0] * sy_ + xyz[:, 2] * cy_
    Y = xyz[:, 1] * cx_ - Z * sx_
    Z = xyz[:, 1] * sx_ + Z * cx_
    f = 14.0
    persp = f / (f + Z)
    PX = cx + X * scale * persp
    PY = cy + Y * scale * persp
    n = len(els)
    shown = int(math.ceil(n * k_build))
    order = []
    for i, j, o in bonds:
        if i < shown and j < shown:
            order.append(((Z[i] + Z[j]) / 2 + 0.01, 'b', (i, j, o)))
    for i in range(min(n, shown)):
        order.append((Z[i] - 0.02, 'a', i))
    order.sort(key=lambda q: -q[0])
    if glow:
        p = skia.Paint()
        gcol = tint or NEON
        p.setShader(skia.GradientShader.MakeRadial(skia.Point(cx, cy), scale * 4.2, [C(gcol, int(120 * a / 255)), C(gcol, 0)]))
        c.drawCircle(cx, cy, scale * 4.2, p)
    for _, kind, it in order:
        if kind == 'b':
            i, j, o = it
            w = scale * 0.14 * (persp[i] + persp[j]) / 2
            offs = [0.0] if o == 1 else [-0.55, 0.55]
            dx, dy = PX[j] - PX[i], PY[j] - PY[i]
            L = math.hypot(dx, dy) or 1
            nx, ny = -dy / L, dx / L
            for of in offs:
                ox, oy = nx * of * w * 1.25, ny * of * w * 1.25
                mx, my = (PX[i] + PX[j]) / 2, (PY[i] + PY[j]) / 2
                for (ax, ay, bx, by, el) in ((PX[i], PY[i], mx, my, els[i]), (mx, my, PX[j], PY[j], els[j])):
                    col = CPK[el][0] if not tint else tint
                    ww = w * (0.8 if o == 2 else 1.0)
                    c.drawLine(ax + ox, ay + oy, bx + ox, by + oy, paint('#000000', a * 0.6, 'stroke', ww + 4))
                    c.drawLine(ax + ox, ay + oy, bx + ox, by + oy, paint(col, a, 'stroke', ww))
                    c.drawLine(ax + ox - nx * ww * 0.18, ay + oy - ny * ww * 0.18, bx + ox - nx * ww * 0.18, by + oy - ny * ww * 0.18,
                               paint('#FFFFFF', a * 0.28, 'stroke', ww * 0.3))
        else:
            i = it
            col, rr = CPK[els[i]]
            if tint and els[i] == 'C': col = tint
            r = rr * scale * persp[i]
            x, y = PX[i], PY[i]
            c.drawCircle(x + r * 0.12, y + r * 0.18, r * 1.04, paint('#000000', a * 0.45, blur=r * 0.25 + 1))
            sh = skia.Paint(AntiAlias=True)
            base = C(col, int(a))
            hi = skia.Color4f.FromColor(C(col));
            light = C('#FFFFFF', int(a))
            dark = C('#000000', int(a))
            sh.setShader(skia.GradientShader.MakeRadial(skia.Point(x - r * 0.38, y - r * 0.42), r * 1.55,
                                                        [light, base, C(col, int(a)), dark], [0.0, 0.28, 0.72, 1.0]))
            c.drawCircle(x, y, r, sh)
            c.drawCircle(x - r * 0.35, y - r * 0.4, r * 0.18, paint('#FFFFFF', a * 0.65, blur=r * 0.08 + 0.5))
    return PX, PY, els

def toon_molecule(c, t, d, p, X):
    """rotating 3D ball-and-stick molecule with name + formula"""
    neuro_bg(c, t, p.get('glow', '#3A1410'))
    name = p.get('mol', 'dopamine')
    k = e_out(prog(t, 0.0, 0.5))
    build = e_out(prog(t, 0.0, p.get('build', 0.01)))
    sc = p.get('size', 112) * lerp(0.6, 1.0, e_back(prog(t, 0, 0.5), 1.4))
    ry = p.get('ry0', 0.0) + 0.75 * math.sin(t * p.get('spin', 0.8) + 0.4)
    cx, cy = p.get('at', (W / 2 + p.get('dx', 0), H / 2 + 50))
    draw_molecule(c, name, cx, cy, sc, ry, 0.35 + 0.12 * math.sin(t * 0.7), a=255 * clamp(k * 1.5), tint=p.get('tint'), k_build=max(build, 0.02))
    if p.get('title'):
        kt = pop(t, words_at(X, p.get('title_at'), 0.15), 0.35)
        f = font('anton', p.get('title_size', 120))
        c.save(); c.translate(W / 2, p.get('title_y', 180)); c.scale(kt, kt)
        text(c, p['title'], 0, 0, f, p.get('title_color', WHITE), 'c', stroke='#000', sw=8, shadow=(0, 10, 18, 200))
        c.restore()
    if p.get('formula'):
        kf = pop(t, words_at(X, p.get('formula_at'), 0.6), 0.3)
        pill(c, p['formula'], W / 2, H - 110, 44, YEL, INK, sc=kf)
    overlays(c, t, d, p, X)

# =====================================================================  SYNAPSE
REC_X = [560, 760, 960, 1160, 1360]
TR_X = [330, 1590]
MEM_Y = 430      # presynaptic membrane
POST_Y = 690     # postsynaptic membrane

def _noise(i, t, a=1.0):
    return (math.sin(t * 1.7 * a + i * 1.3) + math.sin(t * 2.9 * a + i * 2.1) * 0.5)

def draw_terminal(c, t, empty=False):
    # presynaptic bouton (top)
    path = P()
    path.moveTo(160, -20); path.lineTo(160, 300)
    path.cubicTo(160, 470, 380, MEM_Y, 960, MEM_Y)
    path.cubicTo(1540, MEM_Y, 1760, 470, 1760, 300); path.lineTo(1760, -20); path.close()
    c.drawPath(path, paint('#5A2A3A' if not empty else '#333036'))
    c.drawPath(path, paint('#FF8FA3' if not empty else '#6A6670', 200, 'stroke', 10))
    # postsynaptic (bottom)
    p2 = P()
    p2.moveTo(120, H + 20); p2.lineTo(120, 860)
    p2.cubicTo(120, 720, 360, POST_Y, 960, POST_Y)
    p2.cubicTo(1560, POST_Y, 1800, 720, 1800, 860); p2.lineTo(1800, H + 20); p2.close()
    c.drawPath(p2, paint('#24324F'))
    c.drawPath(p2, paint('#7FB0FF', 200, 'stroke', 10))

def vesicles(c, t, empty=False):
    rng = np.random.default_rng(3)
    for i in range(9):
        x = 420 + i * 135 + math.sin(t * 1.1 + i) * 8
        y = 230 + (i % 3) * 55 + math.cos(t * 0.9 + i) * 6
        c.drawCircle(x, y, 48, paint('#8E4A63' if not empty else '#4A4650'))
        c.drawCircle(x, y, 48, paint('#FFB3C1' if not empty else '#777', 200, 'stroke', 5))
        if not empty:
            for j in range(6):
                a = j * 1.05 + t * 0.6
                c.drawCircle(x + 22 * math.cos(a), y + 22 * math.sin(a), 7, paint(DOPA))

def receptor(c, x, lit=0.0, a=255, fake=False):
    c.save(); c.translate(x, POST_Y + 6)
    col = '#A9C8FF'
    pth = P(); pth.moveTo(-46, 40); pth.lineTo(-46, -26); pth.lineTo(-20, -26); pth.lineTo(-20, 6); pth.lineTo(20, 6); pth.lineTo(20, -26); pth.lineTo(46, -26); pth.lineTo(46, 40); pth.close()
    c.drawPath(pth, paint(col, a))
    if lit > 0:
        c.drawCircle(0, 0, 70, paint(RED if fake else DOPA, 120 * lit * a / 255, blur=26))
        c.drawPath(pth, paint(RED if fake else DOPA, 200 * lit * a / 255, 'stroke', 6))
    c.restore()

def transporter(c, x, blocked=0.0):
    c.save(); c.translate(x, MEM_Y + (x < W / 2 and -40 or -40))
    rrect(c, -34, -46, 68, 92, 18, '#E8A54B')
    c.drawRect(skia.Rect.MakeXYWH(-10, -46, 20, 92), paint('#6B3E10'))
    if blocked > 0:
        c.save(); c.scale(blocked, blocked)
        rrect(c, -50, -24, 100, 48, 24, WHITE, shadow=(0, 6, 10, 150))
        c.drawRect(skia.Rect.MakeXYWH(0, -24, 50, 48), paint(RED))
        rrect(c, -50, -24, 100, 48, 24, '#000000', 0, None)
        c.restore()
    c.restore()

def toon_synapse(c, t, d, p, X):
    """mode: normal | cocaine | amph | agonist | down | none"""
    mode = p.get('mode', 'normal')
    c.clear(C('#0D0A10'))
    # faint fluid in cleft
    pc = skia.Paint(); pc.setShader(skia.GradientShader.MakeLinear([skia.Point(0, MEM_Y), skia.Point(0, POST_Y)], [C('#1C1424'), C('#141A2A')]))
    c.drawRect(skia.Rect.MakeXYWH(0, MEM_Y - 60, W, POST_Y - MEM_Y + 120), pc)
    empty = mode == 'none'
    draw_terminal(c, t, empty)
    vesicles(c, t, empty)
    kb = e_out(prog(t, words_at(X, p.get('block_at'), 0.6), 0.35)) if mode == 'cocaine' else 0.0
    for x in TR_X: transporter(c, x, kb)
    # receptors
    nrec = len(REC_X)
    gone = 0
    if mode == 'down':
        kd = prog(t, words_at(X, p.get('down_at'), 0.5), max(0.8, d * 0.6))
        gone = int(kd * 3.01)
    rate = {'normal': 7.0, 'cocaine': 7.0, 'amph': 18.0, 'agonist': 3.0, 'down': 8.0, 'none': 0.0, 'antagonist': 7.0}[mode]
    kant = words_at(X, p.get('fake_at'), 0.4) + 0.9 if mode == 'antagonist' else 1e9
    life = 1.3
    rel = []
    n = int(rate * (t + 0.5))
    lit = [0.0] * nrec
    count = 0
    for i in range(n):
        t0 = i / max(rate, 0.01) - 0.5
        age = t - t0
        if age < 0: continue
        sx = 420 + (i * 137) % 1080
        tx = 300 + (i * 211) % 1320
        trap = mode == 'cocaine' and t0 > words_at(X, p.get('block_at'), 0.6) - 1.0
        if mode == 'amph' or trap:
            L = 99
        else:
            L = life
        if age < 0.35:
            u = e_out(age / 0.35)
            x = lerp(sx, sx + (tx - sx) * 0.3, u); y = lerp(MEM_Y - 10, MEM_Y + 60, u)
        elif age < L:
            u = (age - 0.35)
            x = sx + (tx - sx) * 0.3 + _noise(i, age, 1.0) * 90 + math.sin(i) * u * 40
            y = MEM_Y + 60 + (POST_Y - MEM_Y - 120) * (0.5 + 0.45 * math.sin(age * 2.2 + i))
            x = clamp(x, 220, 1700)
            # binding glow on nearest receptor
            j = min(range(nrec), key=lambda q: abs(REC_X[q] - x))
            if y > POST_Y - 90 and abs(REC_X[j] - x) < 70 and j >= gone and mode != 'agonist' and t < kant:
                lit[j] = max(lit[j], 1.0)
        elif age < L + 0.5:
            u = e_io((age - L) / 0.5)
            tr = TR_X[0] if (i % 2) else TR_X[1]
            x0 = clamp(sx + (tx - sx) * 0.3 + _noise(i, L, 1.0) * 90, 220, 1700)
            y0 = MEM_Y + 60 + (POST_Y - MEM_Y - 120) * (0.5 + 0.45 * math.sin(L * 2.2 + i))
            x = lerp(x0, tr, u); y = lerp(y0, MEM_Y - 40, u)
        else:
            continue
        count += 1
        c.drawCircle(x, y, 24, paint(DOPA, 90, blur=10))
        c.drawCircle(x, y, 14, paint(DOPA))
        c.drawCircle(x - 4, y - 4, 5, paint('#FFFFFF', 200))
    if mode == 'agonist':
        ka = words_at(X, p.get('fake_at'), 0.4)
        for j, rx in enumerate(REC_X):
            tj = ka + j * 0.18
            if t < tj: continue
            u = e_out(prog(t, tj, 0.4))
            y = lerp(MEM_Y + 40, POST_Y - 34, u)
            c.save(); c.translate(rx, y); c.rotate(20 * (1 - u))
            rrect(c, -36, -18, 72, 36, 18, WHITE, shadow=(0, 4, 8, 140))
            c.drawRect(skia.Rect.MakeXYWH(0, -18, 36, 36), paint(RED))
            c.restore()
            if u >= 1: lit[j] = 0.7 + 0.3 * math.sin(t * 8 + j)
    if mode == 'antagonist':
        ka = words_at(X, p.get('fake_at'), 0.4)
        for j, rx in enumerate(REC_X):
            tj = ka + j * 0.15
            if t < tj: continue
            u = e_out(prog(t, tj, 0.4))
            y = lerp(MEM_Y + 40, POST_Y - 40, u)
            c.save(); c.translate(rx, y); c.rotate(-25 * (1 - u))
            rrect(c, -46, -22, 92, 44, 10, BLUE, shadow=(0, 4, 8, 140))
            c.drawLine(-30, 0, 30, 0, paint(WHITE, 255, 'stroke', 8))
            c.restore()
            if u >= 1: lit[j] = 0.0
        if t > ka + 0.8:
            pill(c, p.get('fake_label', 'RECEPTORS BLOCKED'), W / 2, (MEM_Y + POST_Y) / 2, 52, BLUE, WHITE, sc=pop(t, ka + 0.8))
    for j, rx in enumerate(REC_X):
        a = 255
        if j < gone:
            continue
        if mode == 'down' and j == gone:
            kd = prog(t, words_at(X, p.get('down_at'), 0.5), max(0.8, d * 0.6))
            a = 255 * (1 - ((kd * 3.01) % 1))
        receptor(c, rx, lit[j], a, fake=(mode == 'agonist'))
    # labels -------------------------------------------------------------
    f = font('anton', 40)
    text(c, 'SENDING NEURON', 200, 70, f, '#FFB3C1', 'l', a=200)
    text(c, 'RECEIVING NEURON', 200, H - 40, f, '#A9C8FF', 'l', a=200)
    if p.get('title'):
        pill(c, p['title'], W / 2, 70, 44, p.get('title_bg', YEL), INK, sc=pop(t, 0.05))
    if mode == 'cocaine' and kb > 0:
        pill(c, p.get('block_label', 'RECYCLING BLOCKED'), TR_X[1] - 120, MEM_Y + 110, 34, RED, WHITE, sc=pop(t, words_at(X, p.get('block_at'), 0.6) + 0.2))
    if p.get('counter'):
        cnt = count if mode != 'none' else 0
        text(c, f'{cnt}', W - 170, H - 120, font('anton', 120), DOPA, 'r', shadow=(0, 6, 12, 200))
        text(c, 'DOPAMINE IN THE GAP', W - 170, H - 60, font('anton', 34), WHITE, 'r')
    if mode == 'none':
        kk = pop(t, words_at(X, p.get('none_at'), 0.5), 0.35)
        pill(c, p.get('none_label', 'NO DOPAMINE'), W / 2, (MEM_Y + POST_Y) / 2, 64, RED, WHITE, sc=kk)
    if mode == 'down':
        pill(c, 'RECEPTORS DISAPPEAR', W / 2, (MEM_Y + POST_Y) / 2, 52, RED, WHITE, sc=pop(t, words_at(X, p.get('down_at'), 0.5) + 0.3))
    overlays(c, t, d, {k: v for k, v in p.items() if k in ('note', 'note_xy', 'note_at', 'stamp', 'stamp_at', 'stamp_xy', 'stamp_size', 'credit')}, X)

# =====================================================================  RAT + LEVER
def rat_draw(c, x, y, s=1.0, t=0.0, press=0.0, slump=0.0, electrode=True, flip=False, white=True, eye_x=0.0):
    body = '#F2EEE8' if white else '#9A8F86'
    shade = '#D9D2C8' if white else '#7C7169'
    pink = '#F3A5B1'
    c.save(); c.translate(x, y + 30 * slump * s); c.scale(-s if flip else s, s * (1 - 0.22 * slump))
    c.rotate(lerp(0, 4, slump))
    # tail
    tp = P(); tp.moveTo(-150, 40)
    tp.cubicTo(-260, 60 + 20 * math.sin(t * 3), -300, -40, -380, 10 + 15 * math.sin(t * 2.3))
    c.drawPath(tp, paint(pink, 255, 'stroke', 14))
    # hind leg
    c.drawOval(skia.Rect.MakeXYWH(-150, 20, 120, 90), paint(shade))
    c.drawOval(skia.Rect.MakeXYWH(-130, 92, 70, 22), paint(pink))
    # body
    lift = press * 40 * (1 - slump)
    c.save(); c.rotate(-press * 14 * (1 - slump))
    c.drawOval(skia.Rect.MakeXYWH(-190, -90, 330, 190), paint(body))
    c.drawOval(skia.Rect.MakeXYWH(-190, -90, 330, 190), paint(OUTL, 60, 'stroke', 4))
    # head
    c.save(); c.translate(150, -40 - lift * 0.3)
    hp = P(); hp.moveTo(-60, -60); hp.cubicTo(20, -80, 110, -10, 120, 20); hp.cubicTo(100, 50, 0, 70, -60, 60); hp.close()
    c.drawPath(hp, paint(body)); c.drawPath(hp, paint(OUTL, 60, 'stroke', 4))
    c.drawCircle(118, 20, 12, paint(pink))
    for k in (-1, 1):
        c.drawLine(110, 24, 170, 24 + k * 16, paint('#BBBBBB', 255, 'stroke', 2))
    # ear
    c.drawOval(skia.Rect.MakeXYWH(-50, -100, 70, 80), paint(body)); c.drawOval(skia.Rect.MakeXYWH(-38, -88, 46, 56), paint(pink))
    # eye
    if slump > 0.6:
        c.drawLine(28, -8, 52, -8, paint(OUTL, 255, 'stroke', 5))
    else:
        c.drawCircle(40, -8, 12, paint('#C0182A')); c.drawCircle(37 + eye_x, -11, 4, paint('#FFFFFF'))
    if electrode:
        rrect(c, -30, -100, 40, 34, 6, '#555B66')
        c.drawLine(-10, -100, -10, -150, paint('#555B66', 255, 'stroke', 8))
    c.restore()
    # front paw (reaches up when pressing)
    fx, fy = 120 + press * 30, 60 - press * 90
    c.drawLine(90, 40, fx, fy, paint(shade, 255, 'stroke', 26))
    c.drawCircle(fx, fy, 16, paint(pink))
    c.restore()
    c.restore()

def spark(c, x, y, k, size=60, col=YEL):
    if k <= 0: return
    rng = np.random.default_rng(int(x + y))
    for i in range(7):
        a = i / 7 * 2 * math.pi + k
        L = size * (0.5 + 0.5 * k)
        pth = P(); pth.moveTo(x, y)
        mx = x + math.cos(a) * L * 0.5 + math.sin(a) * 10; my = y + math.sin(a) * L * 0.5 - math.cos(a) * 10
        pth.lineTo(mx, my); pth.lineTo(x + math.cos(a) * L, y + math.sin(a) * L)
        c.drawPath(pth, paint(col, 255 * k, 'stroke', 5))
    c.drawCircle(x, y, size * 0.5 * k, paint(col, 120 * k, blur=12))

def toon_rat(c, t, d, p, X):
    """mode: lever | food | grid | exhaust ; counter=(target,label)"""
    mode = p.get('mode', 'lever')
    neuro_bg(c, t, '#2A1A10')
    floor = 840
    # box
    rrect(c, 150, 170, W - 300, floor - 170 + 30, 24, '#17171B')
    c.drawRect(skia.Rect.MakeXYWH(150, floor, W - 300, 30), paint('#2E2E36'))
    # floor grid
    if mode == 'grid':
        for gx in range(170, W - 170, 34):
            c.drawLine(gx, floor + 2, gx, floor + 28, paint('#8A8A96', 255, 'stroke', 6))
        for i in range(5):
            ph = (t * 3 + i * 0.37) % 1
            sx = 200 + ((i * 397 + int(t * 3) * 211) % 1100)
            spark(c, sx, floor + 4, 1 - ph, 50, '#7FD3FF')
        pill(c, 'ELECTRIFIED FLOOR', 560, floor + 80, 38, '#7FD3FF', INK, sc=pop(t, words_at(X, p.get('grid_at'), 0.3)))
    # lever
    lx, ly = 1560, 580
    period = p.get('period', 0.42)
    slow = 1.0
    if mode == 'exhaust':
        ke = prog(t, words_at(X, p.get('ex_at'), d * 0.35), max(0.8, d * 0.5))
        period = lerp(0.42, 1.6, ke); slump = e_io(prog(t, words_at(X, p.get('ex_at'), d * 0.35) + d * 0.3, 0.8))
    else:
        slump = 0.0
    ph = (t % period) / period
    press = (math.sin(ph * math.pi) ** 2) if slump < 0.6 else 0.0
    if mode == 'grid':
        ratx = lerp(420, 1110, e_io(prog(t, 0.1, max(1.0, d * 0.55))))
        press = 0.0 if ratx < 1100 else press
    else:
        ratx = 1110
    rrect(c, lx - 20, ly - 200, 60, 260, 10, '#3A3A44')
    c.save(); c.translate(lx, ly); c.rotate(-press * 22)
    rrect(c, -140, -14, 150, 28, 10, '#C9CED8')
    c.restore()
    # light over lever
    c.drawCircle(lx + 10, ly - 160, 22, paint(YEL if press > 0.6 else '#4A4A3A'))
    if press > 0.6: c.drawCircle(lx + 10, ly - 160, 50, paint(YEL, 120, blur=18))
    # wire from ceiling to rat head
    rat_y = floor - 140
    hx, hy = ratx + 140 * 1.1, rat_y - 40 * 1.1 - 150
    if p.get('electrode', True):
        w_ = P(); w_.moveTo(hx, 170); w_.cubicTo(hx - 60, 260, hx + 60, hy - 120, hx, hy + 20)
        c.drawPath(w_, paint('#666C78', 255, 'stroke', 5))
    # food bowl
    if mode == 'food':
        bx = 520
        c.drawOval(skia.Rect.MakeXYWH(bx - 130, floor - 70, 260, 80), paint('#6B6B76'))
        for i in range(14):
            c.drawCircle(bx - 90 + (i * 37) % 180, floor - 62 - (i % 3) * 14, 16, paint('#C58A3A'))
        tx = words_at(X, p.get('x_at'), 0.7)
        pill(c, 'FOOD', bx, floor - 160, 40, WHITE, INK, sc=pop(t, 0.2))
        draw_x(c, bx, floor - 60, 110, t, tx)
    rat_draw(c, ratx, rat_y, 1.1, t, press, slump, p.get('electrode', True))
    if press > 0.75 and slump < 0.6 and p.get('electrode', True):
        spark(c, hx, hy + 10, (press - 0.75) * 4, 70)
    # counter
    if p.get('counter'):
        target, lab = p['counter']
        k0 = words_at(X, p.get('count_at'), 0.2)
        kk = prog(t, k0, max(0.8, d - k0 - 0.3))
        val = int(target * e_out(kk)) if mode != 'exhaust' else int(target * kk)
        rrect(c, 230, 220, 470, 190, 14, '#0B0B0D', shadow=(0, 8, 16, 150))
        text(c, f'{val:,}', 680, 340, font('anton', 120), DOPA, 'r')
        text(c, lab, 680, 390, font('anton', 32), WHITE, 'r')
    if p.get('title'):
        pill(c, p['title'], W / 2, 110, 44, YEL, INK, sc=pop(t, 0.05))
    if mode == 'exhaust' and slump > 0.5:
        marker(c, 'exhausted', 1180, 470, 70, YEL, -8, prog_=e_out(prog(t, words_at(X, p.get('ex_at'), d * 0.35) + d * 0.35, 0.5)))
    overlays(c, t, d, {k: v for k, v in p.items() if k in ('note', 'note_xy', 'note_at', 'stamp', 'stamp_at', 'stamp_xy', 'stamp_size', 'credit')}, X)

# =====================================================================  BUTTON BOX (patient B-19)
def toon_button(c, t, d, p, X):
    neuro_bg(c, t, '#2A1020')
    k = pop(t, 0, 0.4)
    c.save(); c.translate(W / 2 - 120, H / 2 + 120); c.scale(k, k)
    rrect(c, -380, -150, 760, 300, 26, '#5B4A3A', shadow=(0, 20, 40, 180))
    rrect(c, -360, -130, 720, 260, 20, '#6E5A47')
    period = 0.32
    ph = (t % period) / period
    pr = math.sin(ph * math.pi) ** 2
    for i, bx in enumerate((-220, 0, 220)):
        active = i == 1
        depth = pr * 14 if active else 0
        c.drawCircle(bx, 10 + depth, 78, paint('#2A221A'))
        c.drawCircle(bx, depth, 70, paint(RED if active else '#9A8A72'))
        c.drawCircle(bx - 20, -22 + depth, 20, paint('#FFFFFF', 90))
    text(c, 'STIMULATOR', 0, 120, font('typew', 34), '#E8D8B8', 'c')
    # hand pressing the middle button
    fy = lerp(-250, -95, pr)
    c.drawRoundRect(skia.Rect.MakeXYWH(-30, fy - 190, 60, 200), 30, 30, paint('#E2B08A'))
    c.drawRoundRect(skia.Rect.MakeXYWH(-22, fy - 26, 44, 30), 14, 14, paint('#F4D3BC'))
    c.drawRoundRect(skia.Rect.MakeXYWH(-40, fy - 330, 190, 170), 70, 70, paint('#E2B08A'))
    for j in range(3):
        c.drawRoundRect(skia.Rect.MakeXYWH(34 + j * 34, fy - 190, 34, 70), 17, 17, paint('#D49E78'))
    c.drawRoundRect(skia.Rect.MakeXYWH(-10, fy - 480, 150, 170), 30, 30, paint('#3A4A6A'))
    c.restore()
    # head in profile, brain glowing on every press
    hx, hy = 1500, 430
    hp = P()
    hp.moveTo(hx - 150, hy + 330); hp.lineTo(hx - 120, hy + 140)
    hp.cubicTo(hx - 230, hy + 40, hx - 220, hy - 200, hx - 40, hy - 230)
    hp.cubicTo(hx + 120, hy - 250, hx + 200, hy - 130, hx + 190, hy - 20)
    hp.lineTo(hx + 240, hy + 50); hp.lineTo(hx + 190, hy + 70)
    hp.cubicTo(hx + 200, hy + 120, hx + 180, hy + 160, hx + 120, hy + 170)
    hp.lineTo(hx + 90, hy + 330); hp.close()
    c.drawPath(hp, paint('#2B2B36')); c.drawPath(hp, paint('#5A5A6E', 255, 'stroke', 6))
    gl = 0.35 + 0.65 * max(0, (pr - 0.4) / 0.6)
    c.drawCircle(hx - 20, hy - 70, 150, paint(DOPA, 110 * gl, blur=50))
    draw_brain(c, hx - 20, hy - 70, 0.33, t, a=255)
    if pr > 0.6:
        spark(c, hx + 10, hy - 50, (pr - 0.6) * 2.5, 110)
    wp = P(); wp.moveTo(W / 2 - 120 + 380 * k, H / 2 + 100); wp.cubicTo(1200, 820, 1250, 380, hx - 40, hy - 90)
    c.drawPath(wp, paint('#888', 255, 'stroke', 6))
    if p.get('counter'):
        target, lab = p['counter']
        k0 = words_at(X, p.get('count_at'), 0.2)
        kk = prog(t, k0, max(0.8, d - k0 - 0.2))
        val = int(target * e_out(kk))
        rrect(c, 160, 160, 520, 200, 14, '#0B0B0D', shadow=(0, 8, 16, 150))
        text(c, f'{val:,}', 640, 290, font('anton', 130), DOPA, 'r')
        text(c, lab, 640, 340, font('anton', 34), WHITE, 'r')
    if p.get('title'):
        pill(c, p['title'], W / 2, 80, 44, YEL, INK, sc=pop(t, 0.05))
    overlays(c, t, d, {k: v for k, v in p.items() if k in ('note', 'note_xy', 'note_at', 'stamp', 'stamp_at', 'stamp_xy', 'stamp_size', 'credit')}, X)

# =====================================================================  BRAIN + PATHWAYS
@functools.lru_cache(None)
def brain_path(cx, cy, s):
    """side-view cartoon brain (facing right)"""
    pts = []
    n = 90
    for i in range(n):
        a = i / n * 2 * math.pi
        rx, ry = 420, 300
        r = 1 + 0.035 * math.sin(a * 11) + 0.02 * math.sin(a * 17 + 1)
        x = math.cos(a) * rx * r
        y = math.sin(a) * ry * r
        if y > 0: y *= 0.75   # flatter underside
        pts.append((cx + x * s, cy + y * s))
    pth = P(); pth.moveTo(*pts[0])
    for q in pts[1:]: pth.lineTo(*q)
    pth.close()
    return pth

def draw_brain(c, cx, cy, s, t, col='#E89AA8', a=255, gyri=True, stem=True):
    bp = brain_path(cx, cy, s)
    # cerebellum + stem
    c.drawOval(skia.Rect.MakeXYWH(cx - 360 * s, cy + 90 * s, 260 * s, 170 * s), paint('#C77B8A', a))
    if stem: c.drawRoundRect(skia.Rect.MakeXYWH(cx - 120 * s, cy + 150 * s, 110 * s, 300 * s), 50 * s, 50 * s, paint('#C77B8A', a))
    c.drawPath(bp, paint(col, a))
    if gyri:
        c.save(); c.clipPath(bp, skia.ClipOp.kIntersect, True)
        pg = paint('#C46676', a * 0.85, 'stroke', 8 * s)
        ph = paint('#F6C1CB', a * 0.5, 'stroke', 4 * s)
        for i in range(9):
            y0 = cy - 260 * s + i * 62 * s
            pth = P(); first = True
            for xx in np.arange(cx - 440 * s, cx + 440 * s, 8):
                yy = y0 + 16 * s * math.sin((xx - cx) / (38 * s) + i * 1.7) + 10 * s * math.sin((xx - cx) / (17 * s) + i)
                if first: pth.moveTo(xx, yy); first = False
                else: pth.lineTo(xx, yy)
            c.drawPath(pth, pg)
            c.save(); c.translate(0, -7 * s); c.drawPath(pth, ph); c.restore()
        # lateral fissure + central sulcus
        lf = P(); lf.moveTo(cx + 260 * s, cy + 60 * s); lf.cubicTo(cx + 80 * s, cy + 20 * s, cx - 60 * s, cy - 10 * s, cx - 200 * s, cy - 70 * s)
        c.drawPath(lf, paint('#8E3A4C', a, 'stroke', 12 * s))
        cs = P(); cs.moveTo(cx + 10 * s, cy - 300 * s); cs.cubicTo(cx - 20 * s, cy - 200 * s, cx + 30 * s, cy - 120 * s, cx - 10 * s, cy - 10 * s)
        c.drawPath(cs, paint('#8E3A4C', a, 'stroke', 10 * s))
        c.restore()
        # glossy highlight
        hl = skia.Paint(AntiAlias=True)
        hl.setShader(skia.GradientShader.MakeRadial(skia.Point(cx - 120 * s, cy - 200 * s), 420 * s, [C('#FFFFFF', int(70 * a / 255)), C('#FFFFFF', 0)]))
        c.drawPath(bp, hl)
    c.drawPath(bp, paint('#5A2030', a, 'stroke', 8 * s))

def bez(p0, p1, p2, u):
    return ((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0], (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1])

def toon_brain(c, t, d, p, X):
    """mode: reward | electrode | nine | motor | dying | flood"""
    mode = p.get('mode', 'reward')
    neuro_bg(c, t, '#2A1030')
    cx, cy, s = W / 2 + 40, H / 2 + 10, 1.25
    k = e_back(prog(t, 0, 0.45), 1.3)
    c.save(); c.translate(cx, cy); c.scale(lerp(0.7, 1, k), lerp(0.7, 1, k)); c.translate(-cx, -cy)
    draw_brain(c, cx, cy, s, t, a=255 * clamp(prog(t, 0, 0.3) * 2))
    VTA = (cx - 40 * s, cy + 150 * s); NAC = (cx + 170 * s, cy + 90 * s); PFC = (cx + 330 * s, cy - 60 * s)
    SN = (cx - 80 * s, cy + 160 * s); STR = (cx + 20 * s, cy - 10 * s)
    SEP = (cx + 120 * s, cy + 30 * s)
    def pathway(a_, b_, mid, t0, col=DOPA, inten=1.0):
        kk = e_out(prog(t, t0, 0.6))
        if kk <= 0: return
        pth = P(); pth.moveTo(*a_)
        m = 40
        for i in range(1, int(m * kk) + 1):
            pth.lineTo(*bez(a_, mid, b_, i / m))
        c.drawPath(pth, paint(col, 90 * inten, 'stroke', 30, blur=10))
        c.drawPath(pth, paint(col, 255, 'stroke', 9))
        for j in range(int(6 * inten)):
            u = ((t * 0.7 * inten) + j / (6 * inten)) % 1
            if u > kk: continue
            x, y = bez(a_, mid, b_, u)
            c.drawCircle(x, y, 12, paint(WHITE))
            c.drawCircle(x, y, 24, paint(col, 150, blur=8))
    def node(pt, lab, t0, dx=0, dy=-60, col=DOPA):
        kk = pop(t, t0, 0.3)
        if kk <= 0: return
        c.drawCircle(pt[0], pt[1], 26 * kk, paint(col))
        c.drawCircle(pt[0], pt[1], 50 * kk, paint(col, 90, blur=14))
        if lab: pill(c, lab, pt[0] + dx, pt[1] + dy, 30, WHITE, INK, sc=kk)
    if mode in ('reward', 'flood'):
        inten = 3.0 if mode == 'flood' else 1.0
        col = RED if mode == 'flood' else DOPA
        a1 = words_at(X, p.get('a_at'), 0.3)
        node(VTA, 'VTA', a1, -40, 70, col)
        pathway(VTA, NAC, (cx + 40 * s, cy + 200 * s), a1 + 0.2, col, inten)
        node(NAC, 'NUCLEUS ACCUMBENS', a1 + 0.7, 60, 80, col)
        pathway(NAC, PFC, (cx + 300 * s, cy + 80 * s), a1 + 1.0, col, inten)
        node(PFC, 'PREFRONTAL CORTEX', a1 + 1.5, -40, -70, col)
        if mode == 'flood':
            c.drawPath(brain_path(cx, cy, s), paint(RED, 70 + 40 * math.sin(t * 9), blur=30))
    elif mode == 'motor':
        a1 = words_at(X, p.get('a_at'), 0.3)
        node(SN, 'SUBSTANTIA NIGRA', a1, -80, 80)
        pathway(SN, STR, (cx - 120 * s, cy + 40 * s), a1 + 0.3)
        node(STR, 'STRIATUM (MOVEMENT)', a1 + 0.9, 0, -70)
    elif mode == 'dying':
        a1 = words_at(X, p.get('a_at'), 0.3)
        kd = prog(t, a1 + 0.4, max(0.8, d * 0.55))
        rng = np.random.default_rng(5)
        n = 40
        dead = 0
        for i in range(n):
            x = SN[0] + rng.normal(0, 40) * s; y = SN[1] + rng.normal(0, 22) * s
            alive = (i / n) >= kd * p.get('kill', 0.9)
            if not alive: dead += 1
            c.drawCircle(x, y, 9, paint(DOPA if alive else '#3A3A3A'))
            if alive: c.drawCircle(x, y, 16, paint(DOPA, 80, blur=6))
        pill(c, 'DOPAMINE CELLS', SN[0] - 60, SN[1] + 120, 34, WHITE, INK, sc=pop(t, a1))
        if p.get('pct') and dead > 0:
            text(c, f'-{int(100 * dead / n)}%', SN[0] + 260, SN[1] + 150, font('anton', 110), RED, 'l', shadow=(0, 6, 12, 200))
    elif mode in ('electrode', 'nine'):
        pts = [SEP] if mode == 'electrode' else [
            (cx + 120 * s, cy + 30 * s), (cx + 40 * s, cy - 80 * s), (cx - 120 * s, cy - 40 * s), (cx + 220 * s, cy - 120 * s), (cx - 40 * s, cy + 80 * s),
            (cx + 260 * s, cy + 40 * s), (cx - 220 * s, cy - 130 * s), (cx + 60 * s, cy - 200 * s), (cx - 260 * s, cy + 20 * s)]
        a1 = words_at(X, p.get('a_at'), 0.25)
        for i, pt in enumerate(pts):
            ti = a1 + i * (0.22 if mode == 'nine' else 0)
            kk = e_out(prog(t, ti, 0.4))
            if kk <= 0: continue
            top = (pt[0] + 60, cy - 420 * s)
            tip = (lerp(top[0], pt[0], kk), lerp(top[1], pt[1], kk))
            c.drawLine(top[0], top[1] - 200, tip[0], tip[1], paint('#C9CED8', 255, 'stroke', 8))
            c.drawLine(top[0], top[1] - 200, tip[0], tip[1], paint('#FFFFFF', 120, 'stroke', 3))
            if kk >= 1:
                ph = (t * 3 + i * 0.3) % 1
                c.drawCircle(tip[0], tip[1], 40 + 30 * ph, paint(DOPA, 180 * (1 - ph), blur=8))
                c.drawCircle(tip[0], tip[1], 12, paint(DOPA))
        if mode == 'nine':
            nn = min(9, max(0, int((t - a1) / 0.22) + 1)) if t >= a1 else 0
            text(c, f'{nn}', W - 200, 300, font('anton', 200), DOPA, 'r', shadow=(0, 8, 16, 200))
            text(c, 'ELECTRODES', W - 200, 360, font('anton', 44), WHITE, 'r')
    c.restore()
    if p.get('title'):
        pill(c, p['title'], W / 2, 80, 44, YEL, INK, sc=pop(t, 0.05))
    overlays(c, t, d, {k: v for k, v in p.items() if k in ('note', 'note_xy', 'note_at', 'stamp', 'stamp_at', 'stamp_xy', 'stamp_size', 'credit', 'label', 'label_at', 'label_xy')}, X)

# =====================================================================  SCHULTZ: PREDICTION ERROR
def toon_spikes(c, t, d, p, X):
    """three rows: before learning / after learning / juice never came"""
    c.clear(C('#0A0F0C'))
    for gx in range(0, W, 60): c.drawLine(gx, 0, gx, H, paint('#10231A', 255, 'stroke', 1))
    for gy in range(0, H, 60): c.drawLine(0, gy, W, gy, paint('#10231A', 255, 'stroke', 1))
    rows = p.get('rows', [('BEFORE LEARNING', 'juice', 0.1), ('AFTER LEARNING', 'light', 'stopped'), ('JUICE NEVER CAME', 'dip', 'never')])
    n = len(rows)
    x0, x1 = 520, W - 140
    LX, JX = x0 + (x1 - x0) * 0.25, x0 + (x1 - x0) * 0.68
    top = 190
    rh = (H - top - 70) / max(n, 1)
    green = '#3BFF8A'
    # header icons
    kb = pop(t, 0.05, 0.3)
    c.save(); c.translate(LX, 120); c.scale(kb, kb)
    c.drawCircle(0, 0, 34, paint(YEL)); c.drawCircle(0, 0, 70, paint(YEL, 90, blur=20))
    text(c, 'LIGHT', 0, 80, font('anton', 34), YEL, 'c')
    c.restore()
    c.save(); c.translate(JX, 120); c.scale(kb, kb)
    dp = P(); dp.moveTo(0, -40); dp.cubicTo(30, -5, 30, 30, 0, 32); dp.cubicTo(-30, 30, -30, -5, 0, -40); dp.close()
    c.drawPath(dp, paint('#FF9F1C'))
    text(c, 'JUICE', 0, 80, font('anton', 34), '#FF9F1C', 'c')
    c.restore()
    pe = paint('#FFFFFF', 70, 'stroke', 3); pe.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
    c.drawLine(LX, 190, LX, H - 60, pe); c.drawLine(JX, 190, JX, H - 60, pe)
    for r, (lab, kind, at) in enumerate(rows):
        t0 = words_at(X, at, 0.2 + r * 0.8)
        if t < t0: continue
        ka = e_out(prog(t, t0, 0.35))
        y = top + r * rh + rh * 0.62
        text(c, lab, 80, y - 10, font('anton', 46), WHITE, 'l', a=255 * ka)
        # baseline activity trace
        reveal = e_io(prog(t, t0 + 0.1, 0.9))
        xe = lerp(x0, x1, reveal)
        pth = P(); first = True
        rng = np.random.default_rng(r + 3)
        for x in np.arange(x0, xe, 6):
            base = 0
            def bump(cx_, h_, w_=26):
                return h_ * math.exp(-((x - cx_) / w_) ** 2)
            if kind == 'juice': base += bump(JX + 30, 110)
            if kind in ('light', 'dip'): base += bump(LX + 30, 110)
            if kind == 'dip': base -= bump(JX + 40, 40, 60)
            jitter = rng.uniform(-6, 6)
            yy = y - base - jitter
            if first: pth.moveTo(x, yy); first = False
            else: pth.lineTo(x, yy)
        c.drawPath(pth, paint(green, 255 * ka, 'stroke', 5))
        c.drawPath(pth, paint(green, 70 * ka, 'stroke', 16, blur=6))
        if kind == 'dip' and xe > JX + 40:
            pill(c, 'BELOW NORMAL', JX + 40, y + 60, 30, RED, WHITE, sc=pop(t, t0 + 0.75))
        if kind == 'juice' and xe > JX + 40:
            pill(c, 'FIRES FOR THE JUICE', JX + 230, y - 110, 28, YEL, INK, sc=pop(t, t0 + 0.75))
        if kind == 'light' and xe > LX + 40:
            pill(c, 'FIRES FOR THE PROMISE', LX + 30, y - 150, 28, YEL, INK, sc=pop(t, t0 + 0.4))
            if xe > JX + 20:
                pill(c, 'NOTHING', JX + 30, y - 60, 28, WHITE, INK, sc=pop(t, t0 + 0.7))
    if p.get('title'):
        pill(c, p['title'], W / 2, 50, 36, YEL, INK, sc=pop(t, 0.05))
    credit(c, p.get('credit', 'Illustration based on Schultz, Dayan & Montague, Science (1997)'))

# =====================================================================  BALANCE (pleasure / pain)
def toon_balance(c, t, d, p, X):
    """mode: tip | stuck | reset"""
    mode = p.get('mode', 'tip')
    neuro_bg(c, t, '#1A1A30')
    cx, cy = W / 2, 560
    a0 = words_at(X, p.get('hit_at'), 0.4)
    if mode == 'tip':
        k1 = e_out(prog(t, a0, 0.4))
        k2 = e_io(prog(t, a0 + 0.9, 1.0))
        ang = -16 * k1 + 30 * k2
        ang = clamp(ang, -16, 14)
    elif mode == 'stuck':
        ang = 14 + 1.5 * math.sin(t * 2)
    else:
        kr = e_io(prog(t, a0, max(1.0, d * 0.6)))
        ang = lerp(14, 0, kr)
    # fulcrum
    tri = P(); tri.moveTo(cx, cy); tri.lineTo(cx - 90, cy + 260); tri.lineTo(cx + 90, cy + 260); tri.close()
    c.drawPath(tri, paint('#C9CED8'))
    c.drawRect(skia.Rect.MakeXYWH(cx - 260, cy + 258, 520, 24), paint('#8A8F99'))
    c.save(); c.translate(cx, cy); c.rotate(ang)
    rrect(c, -620, -16, 1240, 32, 12, '#E8E8EE')
    for side, lab, col in ((-1, 'PLEASURE', GREEN), (1, 'PAIN', RED)):
        x = side * 560
        c.save(); c.translate(x, 0); c.rotate(-ang)
        c.drawLine(-120, 170, 0, 0, paint('#C9CED8', 255, 'stroke', 4)); c.drawLine(120, 170, 0, 0, paint('#C9CED8', 255, 'stroke', 4))
        pan = P(); pan.moveTo(-160, 170); pan.lineTo(160, 170); pan.quadTo(0, 260, -160, 170); pan.close()
        c.drawPath(pan, paint(col))
        text(c, lab, 0, 330, font('anton', 64), col, 'c', stroke='#000', sw=6)
        # weights
        if side == -1 and mode == 'tip' and t > a0:
            kk = e_back(prog(t, a0 - 0.2, 0.3))
            rrect(c, -60, 170 - 100 * kk, 120, 90, 12, GREEN)
            text(c, '+', 0, 170 - 100 * kk + 70, font('anton', 80), WHITE, 'c')
        if side == 1 and (mode in ('stuck', 'reset') or (mode == 'tip' and t > a0 + 0.8)):
            nblk = 3 if mode == 'stuck' else (3 if mode == 'reset' else 1)
            for b in range(nblk):
                kk = e_back(prog(t, (a0 + 0.8 if mode == 'tip' else 0.1) + b * 0.25, 0.3))
                a_ = 255
                if mode == 'reset':
                    a_ = 255 * (1 - clamp(prog(t, a0 + b * 0.6, 0.6)))
                rrect(c, -60 + (b - 1) * 70 * (nblk > 1), 170 - 100 * kk - (b % 2) * 0, 60 if nblk > 1 else 120, 90, 12, RED, a_)
        c.restore()
    c.restore()
    if mode == 'reset' and p.get('days'):
        kd = prog(t, a0, max(1.0, d * 0.6))
        rrect(c, W - 420, 140, 260, 260, 20, WHITE, shadow=(0, 10, 20, 160))
        c.drawRect(skia.Rect.MakeXYWH(W - 420, 140, 260, 70), paint(RED))
        text(c, 'DAYS', W - 290, 195, font('anton', 48), WHITE, 'c')
        text(c, str(int(1 + 29 * kd)), W - 290, 360, font('anton', 140), INK, 'c')
    if p.get('title'):
        pill(c, p['title'], W / 2, 90, 44, YEL, INK, sc=pop(t, 0.05))
    overlays(c, t, d, {k: v for k, v in p.items() if k in ('note', 'note_xy', 'note_at', 'stamp', 'stamp_at', 'stamp_xy', 'credit')}, X)

# =====================================================================  PHONE = SLOT MACHINE
ICONS = ['heart', 'chat', 'bell', 'play', 'none']
def icon(c, kind, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if kind == 'heart':
        h = P(); h.moveTo(0, 40); h.cubicTo(-80, -10, -40, -70, 0, -30); h.cubicTo(40, -70, 80, -10, 0, 40); h.close()
        c.drawPath(h, paint('#FF2D55'))
    elif kind == 'chat':
        rrect(c, -50, -40, 100, 70, 20, '#34C759'); tri = P(); tri.moveTo(-20, 28); tri.lineTo(-36, 50); tri.lineTo(0, 28); tri.close(); c.drawPath(tri, paint('#34C759'))
    elif kind == 'bell':
        b = P(); b.moveTo(-40, 25); b.lineTo(40, 25); b.lineTo(30, 10); b.lineTo(30, -15); b.cubicTo(30, -55, -30, -55, -30, -15); b.lineTo(-30, 10); b.close()
        c.drawPath(b, paint(YEL)); c.drawCircle(0, 34, 10, paint(YEL))
    elif kind == 'play':
        rrect(c, -55, -40, 110, 80, 18, RED); tr = P(); tr.moveTo(-14, -20); tr.lineTo(22, 0); tr.lineTo(-14, 20); tr.close(); c.drawPath(tr, paint(WHITE))
    else:
        c.drawCircle(0, 0, 40, paint('#5A5A66')); c.drawLine(-18, 14, 18, 14, paint('#22222A', 255, 'stroke', 6))
        c.drawCircle(-14, -8, 5, paint('#22222A')); c.drawCircle(14, -8, 5, paint('#22222A'))
    c.restore()

def phone_frame(c, cx, cy, w=520, h=980):
    rrect(c, cx - w / 2 - 22, cy - h / 2 - 22, w + 44, h + 44, 70, '#1B1B20', shadow=(0, 30, 60, 200))
    rrect(c, cx - w / 2, cy - h / 2, w, h, 52, '#F4F4F6')
    rrect(c, cx - 70, cy - h / 2 + 14, 140, 30, 15, '#1B1B20')

def toon_phone(c, t, d, p, X):
    """mode: slot | feed | badges"""
    mode = p.get('mode', 'slot')
    neuro_bg(c, t, '#2A1015')
    cx, cy = p.get('cx', W / 2), H / 2 + 20
    k = e_back(prog(t, 0, 0.45), 1.3)
    c.save(); c.translate(cx, cy + 20); c.scale(lerp(0.5, 0.8, k), lerp(0.5, 0.8, k)); c.translate(-cx, -cy)
    phone_frame(c, cx, cy)
    if mode == 'slot':
        # pull-to-refresh lever on the right
        a0 = words_at(X, p.get('pull_at'), 0.4)
        pull = math.sin(clamp((t - a0) / 0.5) * math.pi) if t > a0 else 0
        lx = cx + 330
        c.drawRoundRect(skia.Rect.MakeXYWH(lx - 12, cy - 260 + pull * 220, 24, 260 - pull * 220 + 40), 12, 12, paint('#C9CED8'))
        c.drawCircle(lx, cy - 270 + pull * 220, 40, paint(RED))
        # reels
        reels_y = cy - 40
        rrect(c, cx - 230, reels_y - 110, 460, 220, 24, '#1B1B20')
        for r in range(3):
            rx = cx - 150 + r * 150
            stop = a0 + 0.6 + r * 0.45
            if t < a0:
                idx = (r * 2) % 5; off = 0
            elif t < stop:
                sp = (t - a0) * 14
                idx = int(sp + r) % 5; off = (sp % 1) * 140
            else:
                idx = p.get('result', [0, 0, 4])[r]; off = 0
            c.save(); c.clipRect(skia.Rect.MakeXYWH(rx - 65, reels_y - 100, 130, 200))
            rrect(c, rx - 65, reels_y - 100, 130, 200, 14, '#FFFFFF')
            icon(c, ICONS[idx], rx, reels_y + off, 1.0)
            icon(c, ICONS[(idx + 1) % 5], rx, reels_y + off - 140, 1.0)
            c.restore()
        text(c, 'PULL TO REFRESH', cx, cy + 200, font('anton', 46), INK, 'c')
        res = p.get('result', [0, 0, 4])
        if t > a0 + 1.6:
            win = res[0] == res[1] == res[2]
            pill(c, 'JACKPOT!' if win else 'TRY AGAIN?', cx, cy + 320, 48, GREEN if win else RED, WHITE, sc=pop(t, a0 + 1.6))
    elif mode in ('feed', 'badges'):
        # scrolling feed
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx - 260, cy - 490, 520, 980), 52, 52))
        sc_ = t * 420
        for i in range(-1, 9):
            y = cy - 420 + i * 300 - (sc_ % 300)
            ii = i + int(sc_ // 300)
            rrect(c, cx - 230, y, 460, 270, 18, WHITE, shadow=(0, 4, 8, 60))
            hue = ['#FFB3C1', '#A9C8FF', '#B5F0C8', '#FFE29A', '#D7B5FF'][ii % 5]
            c.drawRect(skia.Rect.MakeXYWH(cx - 230, y + 50, 460, 170), paint(hue))
            c.drawCircle(cx - 195, y + 26, 16, paint('#8A8A96'))
            icon(c, 'heart', cx - 190, y + 245, 0.35)
            text(c, f'{(ii * 37) % 900 + 12}', cx - 160, y + 256, font('anton', 30), INK, 'l')
        c.restore()
        if mode == 'badges':
            items = [('heart', 1, -330, -300), ('chat', 3, 330, -120), ('bell', 12, -340, 120), ('play', 99, 330, 330)]
            for j, (ic, nm, dx, dy) in enumerate(items):
                tj = words_at(X, p.get('b_at'), 0.3) + j * 0.35
                kk = e_back(prog(t, tj, 0.3), 2.2)
                if kk <= 0: continue
                c.save(); c.translate(cx + dx, cy + dy + math.sin(t * 3 + j) * 6); c.scale(kk, kk)
                c.drawCircle(0, 0, 70, paint(WHITE)); icon(c, ic, 0, 0, 0.7)
                c.drawCircle(48, -48, 34, paint('#FF3B30'))
                text_mid(c, str(nm), 48, -48, font('anton', 38), WHITE, 'c')
                c.restore()
    c.restore()
    if p.get('title'):
        pill(c, p['title'], W / 2, 70, 44, YEL, INK, sc=pop(t, 0.05))
    if p.get('side'):
        for j, (s_, at) in enumerate(p['side']):
            pill(c, s_, 330 if j % 2 == 0 else W - 330, 360 + j * 150, 44, [YEL, WHITE, RED, YEL][j % 4], INK if j % 4 != 2 else WHITE, sc=pop(t, words_at(X, at, 0.3 + j * 0.4)))
    overlays(c, t, d, {k: v for k, v in p.items() if k in ('note', 'note_xy', 'note_at', 'stamp', 'stamp_at', 'stamp_xy', 'credit')}, X)

# =====================================================================  MOUSE + FOOD (dopamine-deficient mice)
def toon_mouse(c, t, d, p, X):
    """mode: starve | ldopa | sugar"""
    mode = p.get('mode', 'starve')
    neuro_bg(c, t, '#10202A')
    floor = 880
    c.drawRect(skia.Rect.MakeXYWH(0, floor, W, H - floor), paint('#1A1A22'))
    bx = 1380
    c.drawOval(skia.Rect.MakeXYWH(bx - 190, floor - 90, 380, 110), paint('#6B6B76'))
    food_left = 1.0
    if mode == 'ldopa':
        ka = words_at(X, p.get('shot_at'), 0.5)
        food_left = 1 - 0.6 * clamp(prog(t, ka + 1.2, max(0.8, d - ka - 1.4)))
    for i in range(int(16 * food_left)):
        c.drawCircle(bx - 140 + (i * 53) % 280, floor - 80 - (i % 3) * 18, 23, paint('#C58A3A'))
    if mode == 'sugar':
        food_left = 0
    energy = 1.0
    slump = 0.0; mx = 560; press = 0.0; eye = 0.0
    if mode == 'starve':
        ke = prog(t, words_at(X, p.get('weak_at'), 0.3), max(1.0, d * 0.7))
        energy = lerp(1, 0.08, ke); slump = e_io(clamp((ke - 0.4) / 0.6))
    elif mode == 'ldopa':
        ka = words_at(X, p.get('shot_at'), 0.5)
        if t < ka + 0.6:
            energy = 0.08; slump = 1.0
        else:
            ku = e_out(prog(t, ka + 0.6, 0.6))
            energy = lerp(0.08, 1.0, ku); slump = 1 - ku
            mx = lerp(560, bx - 400, e_io(prog(t, ka + 0.9, 0.7)))
            press = abs(math.sin(t * 9)) * ku
        # syringe
        ks = e_out(prog(t, ka, 0.4)) * (1 - e_out(prog(t, ka + 0.9, 0.3)))
        if ks > 0:
            c.save(); c.translate(lerp(260, 520, ks), lerp(380, 560, ks)); c.rotate(35)
            rrect(c, -150, -24, 220, 48, 10, '#E8EEF6'); c.drawRect(skia.Rect.MakeXYWH(-130, -16, 150, 32), paint(DOPA))
            c.drawLine(70, 0, 150, 0, paint('#C9CED8', 255, 'stroke', 6)); c.drawRect(skia.Rect.MakeXYWH(-190, -30, 40, 60), paint('#9AA3B2'))
            c.restore()
            pill(c, 'L-DOPA', 420, 340, 44, DOPA, INK, sc=pop(t, ka))
    rat_draw(c, mx, floor - 150, 1.0, t, press * 0.5, slump, electrode=False, white=False)
    if mode == 'sugar':
        # face close-up reaction: liked it vs wanted it
        a1 = words_at(X, p.get('like_at'), 0.6); a2 = words_at(X, p.get('want_at'), 1.4)
        c.drawCircle(mx + 190, floor - 300, 34, paint(WHITE))
        c.drawCircle(mx + 190, floor - 300, 80, paint(WHITE, 60, blur=20))
        pill(c, 'SUGAR', mx + 190, floor - 390, 40, WHITE, INK, sc=pop(t, 0.3))
        pill(c, 'LIKED IT', 1250, 300, 60, GREEN, WHITE, sc=pop(t, a1))
        draw_check(c, 1560, 300, 60, t, a1 + 0.1)
        pill(c, 'WANTED IT', 1250, 460, 60, RED, WHITE, sc=pop(t, a2))
        draw_x(c, 1560, 460, 50, t, a2 + 0.1)
    # energy / dopamine bar
    if mode != 'sugar':
        rrect(c, 140, 150, 560, 70, 35, '#2A2A33')
        col = GREEN if energy > 0.5 else (YEL if energy > 0.25 else RED)
        rrect(c, 150, 160, 540 * energy, 50, 25, col)
        text(c, p.get('bar', 'DOPAMINE'), 160, 270, font('anton', 40), WHITE, 'l')
    if p.get('title'):
        pill(c, p['title'], W / 2, 80, 44, YEL, INK, sc=pop(t, 0.05))
    overlays(c, t, d, {k: v for k, v in p.items() if k in ('note', 'note_xy', 'note_at', 'stamp', 'stamp_at', 'stamp_xy', 'stamp_size', 'credit')}, X)

# =====================================================================  DIAL (too little / too much)
def toon_dial(c, t, d, p, X):
    neuro_bg(c, t, '#2A1A10')
    cx, cy, r = W / 2, 840, 460
    zones = p.get('zones', [('TOO LITTLE', BLUE), ('NORMAL', GREEN), ('TOO MUCH', RED)])
    k = e_out(prog(t, 0, 0.4))
    for i, (lab, col) in enumerate(zones):
        a0 = 180 + i * 60; a1 = a0 + 60 * k
        arc = P(); arc.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), a0 + 1, (a1 - a0) - 2)
        c.drawPath(arc, paint(col, 255, 'stroke', 90))
        am = math.radians(a0 + 30)
        text(c, lab, cx + (r + 110) * math.cos(am), cy + (r + 110) * math.sin(am) + 20, font('anton', 52), col, 'c', stroke='#000', sw=6)
    for i, s_ in enumerate(p.get('sub', [])):
        if not s_: continue
        am = math.radians(180 + i * 60 + 30)
        text(c, s_, cx + (r - 150) * math.cos(am), cy + (r - 150) * math.sin(am) + 14, font('anton', 40), WHITE, 'c', a=255 * clamp(prog(t, 0.5, 0.4)))
    # needle path keyed to words: [(value 0..1, at)]
    val = 0.5
    for v, at in p.get('moves', [(0.5, 0.0)]):
        ta = words_at(X, at, 0.3)
        if t >= ta:
            val = v
    # smooth: interpolate from previous
    prev = 0.5
    cur = 0.5; tcur = 0
    for v, at in p.get('moves', [(0.5, 0.0)]):
        ta = words_at(X, at, 0.3)
        if t >= ta: prev, cur, tcur = cur, v, ta
    vv = lerp(prev, cur, e_back(prog(t, tcur, 0.45), 1.6))
    shake = math.sin(t * 40) * 0.006 * (vv > 0.8 or vv < 0.2)
    ang = math.radians(180 + 180 * (vv + shake))
    c.drawLine(cx, cy, cx + (r - 40) * math.cos(ang), cy + (r - 40) * math.sin(ang), paint(WHITE, 255, 'stroke', 16))
    c.drawCircle(cx, cy, 44, paint(WHITE)); c.drawCircle(cx, cy, 20, paint(INK))
    if p.get('title'):
        pill(c, p['title'], W / 2, 90, 48, YEL, INK, sc=pop(t, 0.05))
    overlays(c, t, d, {k: v for k, v in p.items() if k in ('note', 'note_xy', 'note_at', 'stamp', 'stamp_at', 'stamp_xy', 'credit')}, X)

# =====================================================================  DOPAMINE METER (vertical tubes)
def toon_meter(c, t, d, p, X):
    neuro_bg(c, t, '#2A1010')
    bars = p['bars']   # (label, value_pct, color, at)
    vmax = p.get('vmax', 550)
    n = len(bars)
    bw = 220; gap = 140
    x0 = W / 2 - (n * bw + (n - 1) * gap) / 2
    ybot, ytop = 900, 220
    # baseline line
    yb = ybot - (ybot - ytop) * 100 / vmax
    pe = paint(WHITE, 160, 'stroke', 4); pe.setPathEffect(skia.DashPathEffect.Make([16, 10], 0))
    c.drawLine(x0 - 80, yb, x0 + n * bw + (n - 1) * gap + 80, yb, pe)
    text(c, 'NORMAL', x0 - 90, yb + 12, font('anton', 34), WHITE, 'r', a=200)
    for i, b in enumerate(bars):
        lab, val, col = b[0], b[1], b[2]
        at = words_at(X, b[3] if len(b) > 3 else None, 0.3 + i * 0.6)
        x = x0 + i * (bw + gap)
        rrect(c, x, ytop - 20, bw, ybot - ytop + 20, 30, '#1C1C22')
        c.drawRoundRect(skia.Rect.MakeXYWH(x, ytop - 20, bw, ybot - ytop + 20), 30, 30, paint('#3A3A44', 255, 'stroke', 4))
        text(c, lab, x + bw / 2, ybot + 70, font('anton', 48), WHITE, 'c')
        if t < at:
            h = (ybot - ytop) * 100 / vmax
            c.drawRect(skia.Rect.MakeXYWH(x + 10, ybot - h, bw - 20, h), paint(col, 120))
            continue
        k = e_out(prog(t, at, 0.9))
        v = lerp(100, val, k)
        h = (ybot - ytop) * min(v, vmax) / vmax
        # liquid with wave
        lp = P(); lp.moveTo(x + 10, ybot)
        for xx in np.arange(x + 10, x + bw - 9, 6):
            lp.lineTo(xx, ybot - h + 6 * math.sin(xx * 0.05 + t * 6))
        lp.lineTo(x + bw - 10, ybot); lp.close()
        c.drawPath(lp, paint(col))
        c.drawPath(lp, paint(col, 90, blur=16))
        lab2 = p.get('fmt', '{:.0f}%').format(v)
        if len(b) > 4: lab2 = fmt_num(b[4], k)
        text(c, lab2, x + bw / 2, ybot - h - 30, font('anton', 70), col, 'c', stroke='#000', sw=6)
    if p.get('title'):
        pill(c, p['title'], W / 2, 90, 44, YEL, INK, sc=pop(t, 0.05))
    credit(c, p.get('credit'))

# =====================================================================  FIGURE (frozen / awake / tics)
def figure(c, x, y, s, t, mode='frozen', col='#E8D8C8'):
    c.save(); c.translate(x, y); c.scale(s, s)
    if mode == 'frozen':
        la = [10, 15, -5, 5]; bob = 0; tilt = 4
    elif mode == 'awake':
        w = math.sin(t * 6)
        la = [30 * w, -30 * w, -40 + 25 * w, 20 - 25 * w]; bob = abs(math.sin(t * 6)) * -10; tilt = 0
    else:   # tics
        rng = np.random.default_rng(int(t * 7))
        la = [rng.uniform(-80, 80) for _ in range(4)]; bob = rng.uniform(-14, 14); tilt = rng.uniform(-12, 12)
    c.translate(0, bob); c.rotate(tilt)
    def limb(ax, ay, ang, L, wdt):
        c.save(); c.translate(ax, ay); c.rotate(ang)
        c.drawRoundRect(skia.Rect.MakeXYWH(-wdt / 2, 0, wdt, L), wdt / 2, wdt / 2, paint(col))
        c.restore()
    limb(-30, 150, la[0], 170, 46); limb(30, 150, la[1], 170, 46)
    c.drawRoundRect(skia.Rect.MakeXYWH(-70, -60, 140, 230), 60, 60, paint(col))
    limb(-62, -40, la[2] + 10, 160, 40); limb(62, -40, -la[3] - 10, 160, 40)
    c.drawCircle(0, -120, 62, paint(col))
    if mode == 'frozen':
        c.drawLine(-26, -124, -8, -124, paint(INK, 255, 'stroke', 6)); c.drawLine(8, -124, 26, -124, paint(INK, 255, 'stroke', 6))
    else:
        c.drawCircle(-18, -126, 8, paint(INK)); c.drawCircle(18, -126, 8, paint(INK))
        sm = P(); sm.addArc(skia.Rect.MakeXYWH(-20, -110, 40, 26), 20, 140); c.drawPath(sm, paint(INK, 255, 'stroke', 5))
    c.restore()

def toon_figure(c, t, d, p, X):
    """mode sequence keyed to words: seq=[(mode, at), ...]"""
    neuro_bg(c, t, '#1A2030')
    mode = 'frozen'; tm = 0
    for m, at in p.get('seq', [('frozen', 0)]):
        ta = words_at(X, at, 0.0)
        if t >= ta: mode, tm = m, ta
    col = {'frozen': '#9CC7E8', 'awake': '#F3C9A2', 'tics': '#F3A07A'}[mode]
    figure(c, W / 2, 560, 1.4, t, mode, col)
    if mode == 'frozen':
        # ice shards
        for i in range(8):
            a = i / 8 * 2 * math.pi + 0.3
            c.drawLine(W / 2 + 280 * math.cos(a), 560 + 300 * math.sin(a), W / 2 + 330 * math.cos(a), 560 + 350 * math.sin(a), paint('#9CC7E8', 160, 'stroke', 6))
    lab = {'frozen': p.get('l_frozen', 'FROZEN'), 'awake': p.get('l_awake', 'AWAKE'), 'tics': p.get('l_tics', 'OUT OF CONTROL')}[mode]
    colp = {'frozen': BLUE, 'awake': GREEN, 'tics': RED}[mode]
    pill(c, lab, W / 2, 140, 64, colp, WHITE, sc=pop(t, tm, 0.3))
    # dopamine level bar
    lvl = {'frozen': 0.1, 'awake': 0.5, 'tics': 0.95}[mode]
    rrect(c, W - 260, 260, 70, 600, 35, '#2A2A33')
    hh = 580 * lvl
    rrect(c, W - 250, 850 - hh, 50, hh, 25, colp)
    text(c, 'DOPAMINE', W - 225, 920, font('anton', 34), WHITE, 'c')
    overlays(c, t, d, {k: v for k, v in p.items() if k in ('note', 'note_xy', 'note_at', 'credit')}, X)

# =====================================================================  PARANOIA (meaning everywhere)
def toon_meaning(c, t, d, p, X):
    """dark street scene with objects that light up as 'signs'"""
    c.clear(C('#08080B'))
    lin_bg(c, '#0B0E18', '#151020')
    items = p.get('items', [('CAR', 'car'), ('GLANCE', 'eye'), ('SONG', 'radio')])
    xs = [W * 0.22, W * 0.5, W * 0.78]
    for i, (lab, kind) in enumerate(items):
        at = words_at(X, p.get('ats', [0.2, 0.8, 1.4])[i], 0.2 + i * 0.6)
        if t < at: continue
        k = e_back(prog(t, at, 0.35))
        x, y = xs[i], H / 2 + 40
        glow = 0.6 + 0.4 * math.sin(t * 7 + i)
        c.drawCircle(x, y, 220, paint(RED, 70 * glow, blur=50))
        c.save(); c.translate(x, y); c.scale(k, k)
        if kind == 'car':
            rrect(c, -160, -40, 320, 90, 30, '#C9CED8'); rrect(c, -90, -100, 180, 70, 24, '#C9CED8')
            c.drawCircle(-90, 60, 36, paint('#2A2A33')); c.drawCircle(90, 60, 36, paint('#2A2A33'))
        elif kind == 'eye':
            e = P(); e.moveTo(-160, 0); e.quadTo(0, -120, 160, 0); e.quadTo(0, 120, -160, 0); e.close()
            c.drawPath(e, paint(WHITE)); c.drawCircle(math.sin(t * 2) * 30, 0, 52, paint('#3A6A9A')); c.drawCircle(math.sin(t * 2) * 30, 0, 24, paint(INK))
        else:
            rrect(c, -150, -90, 300, 180, 20, '#B06A3A'); c.drawCircle(-60, 10, 56, paint('#3A2A1A'))
            for j in range(4): c.drawLine(30, -40 + j * 26, 120, -40 + j * 26, paint('#3A2A1A', 255, 'stroke', 8))
            for j in range(3):
                ph = (t * 1.2 + j / 3) % 1
                text(c, '♪', 160 + ph * 80, -60 - ph * 120, font('inter', 60, 700), YEL, 'c', a=255 * (1 - ph))
        c.restore()
        pill(c, lab, x, y + 230, 44, WHITE, INK, sc=k)
        marker(c, 'a message?', x, y - 230, 50, RED, -6, prog_=e_out(prog(t, at + 0.3, 0.4)))
    if p.get('title'):
        pill(c, p['title'], W / 2, 90, 44, YEL, INK, sc=pop(t, 0.05))

# =====================================================================  PIGEON + RANDOM REWARD (Skinner)
def toon_pigeon(c, t, d, p, X):
    neuro_bg(c, t, '#2A2010')
    floor = 820
    c.drawRect(skia.Rect.MakeXYWH(300, floor, W - 600, 20), paint('#3A3A44'))
    # key
    kx, ky = 1250, 520
    c.drawCircle(kx, ky, 46, paint('#2A2A33'));
    period = 0.3
    ph = (t % period) / period
    peck = math.sin(ph * math.pi) ** 2
    lit = peck > 0.7
    c.drawCircle(kx, ky, 36, paint(RED if lit else '#7A2020'))
    # pigeon
    px, py = 900, floor - 170
    c.save(); c.translate(px, py)
    c.drawOval(skia.Rect.MakeXYWH(-200, -110, 340, 220), paint('#8A93A6'))
    c.drawOval(skia.Rect.MakeXYWH(-200, -60, 240, 140), paint('#6E7790'))
    c.save(); c.translate(120, -100); c.rotate(-25 + peck * 35); c.translate(peck * 140, peck * 20)
    c.drawCircle(0, 0, 70, paint('#7D879C'))
    c.drawCircle(20, -16, 12, paint('#FF7A00')); c.drawCircle(22, -16, 5, paint(INK))
    bk = P(); bk.moveTo(60, -6); bk.lineTo(110, 10); bk.lineTo(60, 22); bk.close(); c.drawPath(bk, paint('#E8C08A'))
    c.drawOval(skia.Rect.MakeXYWH(-50, 20, 100, 60), paint('#5FA88A', 200))
    c.restore()
    c.drawLine(-40, 100, -50, 170, paint('#E07A6A', 255, 'stroke', 10)); c.drawLine(20, 100, 30, 170, paint('#E07A6A', 255, 'stroke', 10))
    c.restore()
    # random grain drops
    rng = np.random.default_rng(9)
    drops = sorted(rng.uniform(0, max(d, 1), 6))
    for j, td in enumerate(drops):
        if t > td:
            u = clamp((t - td) / 0.5)
            c.drawCircle(1420, lerp(300, floor - 14, e_in(u)), 12, paint('#E8C08A'))
            if u < 0.4: pill(c, 'REWARD!', 1550, 300, 34, GREEN, WHITE, sc=pop(t, td, 0.2))
    pill(c, '?  RANDOM  ?', W / 2, 150, 52, YEL, INK, sc=pop(t, 0.1))
    if p.get('counter'):
        text(c, f'{int(t / period):,}', 520, 330, font('anton', 120), DOPA, 'c')
        text(c, 'PECKS', 520, 390, font('anton', 40), WHITE, 'c')
    credit(c, p.get('credit'))

# =====================================================================  TEXT 3D helper + 3D title variant
def text3d(c, s, x, y, f, face=WHITE, side='#6A0F0B', depth=18, align='c', a=255, stroke='#000000', sw=8, dx=0.55, dy=0.85, grad=None):
    for i in range(depth, 0, -1):
        text(c, s, x + i * dx, y + i * dy, f, side, align, a=a)
    if stroke:
        text(c, s, x, y, f, face, align, a=a, stroke=stroke, sw=sw)
    if grad:
        w = f.measureText(s)
        x0 = x - w / 2 if align == 'c' else (x - w if align == 'r' else x)
        pp = skia.Paint(AntiAlias=True)
        m = f.getMetrics()
        pp.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y + m.fAscent), skia.Point(0, y)], [C(grad[0], int(a)), C(grad[1], int(a))]))
        c.drawString(s, x0, y, f, pp)
    else:
        text(c, s, x, y, f, face, align, a=a)

# =====================================================================  TITLE CARD + THUMBNAIL (3D look)
from scenes import float_tags
DTAGS = [('addictive?', 300, 250, -8), ('1954', 200, 560, 6), ('madness', 330, 830, -10), ('frozen', 1640, 300, 9), ('gambling?', 1610, 780, -6), ('rats', 1720, 560, 4)]

def toon_title(c, t, d, p, X):
    grid_bg(c, t, glow=(W / 2, H / 2, '#E0461A'), glow_r=lerp(300, 760, e_out(prog(t, 0, 0.8))))
    # faint molecule turning behind the words
    draw_molecule(c, 'dopamine', W / 2, H / 2 + 60, 120, 0.3 * math.sin(t * 0.8), 0.35, a=45, glow=False)
    float_tags(c, t, DTAGS, t0=0.5)
    kt = e_out(prog(t, 0.0, 0.35))
    hazard(c, 52 + lerp(-140, 0, kt), 70, off=t * 0.5, rot=-1.8)
    hazard(c, H - 52 + lerp(140, 0, kt), 70, off=-t * 0.5, rot=-1.8)
    rows = [('THE MOST', font('anton', 84), WHITE, 0.15, 285, None),
            ('DANGEROUS', font('anton', 200), RED, 0.45, 500, ('#FF8A6A', '#E5322B')),
            ('BRAIN CHEMICAL', font('anton', 120), WHITE, 0.95, 650, None),
            ('EVER DISCOVERED', font('anton', 104), YEL, 1.35, 785, None)]
    for s, f, col, t0, y, grad in rows:
        k = prog(t, t0, 0.3)
        if k <= 0: continue
        sc = lerp(1.6, 1.0, e_out(k))
        c.save(); c.translate(W / 2, y); c.scale(sc, sc)
        if grad:
            text3d(c, s, 0, 0, f, col, '#5A0805', depth=16, a=255 * clamp(k * 2), stroke='#2A0505', sw=10, grad=grad)
        else:
            text3d(c, s, 0, 0, f, col, '#2A2A30', depth=8, a=255 * clamp(k * 2), stroke='#000000', sw=10)
        c.restore()

def thumb_draw(c, t, still=False):
    """the thumbnail composition; t=99 gives the finished frame"""
    grid_bg(c, t, glow=(1330, 560, '#FF4E12'), glow_r=lerp(200, 720, e_out(prog(t, 0.1, 0.7))))
    float_tags(c, t, [('addictive?', 150, 960, -6), ('1954', 820, 990, 5), ('madness', 1780, 90, 8), ('gambling?', 1180, 80, -5)], t0=0.9, size=38)
    # glossy brain behind, glowing core
    kb = e_back(prog(t, 0.0, 0.5), 1.4)
    if kb > 0:
        c.save(); c.translate(1470, 560); c.scale(kb, kb); c.translate(-1470, -560)
        c.drawCircle(1460, 520, 430, paint('#FF7A1A', 120, blur=90))
        draw_brain(c, 1480, 500, 0.86, t, stem=False)
        c.drawCircle(1440, 560, 210, paint(DOPA, 170, blur=70))
        c.restore()
    # golden molecule in front
    km = e_back(prog(t, 0.25, 0.5), 1.5)
    if km > 0:
        draw_molecule(c, 'dopamine', 1470, 590, 78 * km, 0.35 + 0.25 * math.sin(t * 0.9), 0.3, tint=DOPA)
    # 3D words
    kt = prog(t, 0.35, 0.35)
    if kt > 0:
        sc = lerp(1.25, 1.0, e_out(kt))
        c.save(); c.translate(500, 330); c.scale(sc, sc)
        text3d(c, "you're", 0, 0, font('mont', 190, 900), WHITE, '#3A3A44', depth=14, a=255 * clamp(kt * 2), stroke='#000000', sw=12)
        c.restore()
        c.save(); c.translate(520, 610); c.scale(sc, sc)
        text3d(c, 'hooked.', 0, 0, font('mont', 230, 900), YEL, '#7A2A05', depth=22, a=255 * clamp(kt * 2), stroke='#1A0A02', sw=14, grad=('#FFE27A', '#FF7A1A'))
        c.restore()
    arrow(c, 760, 790, 1150, 720, e_out(prog(t, 1.1, 0.4)), RED, sw=18, curve=0.35, head=52)

def toon_thumb(c, t, d, p, X):
    thumb_draw(c, t)

def toon_people(c, t, d, p, X):
    """row of n figures, k of them turn red on a word: '1 in 6'"""
    neuro_bg(c, t, '#2A1015')
    n = p.get('n', 6); k = p.get('k', 1)
    at = words_at(X, p.get('at'), 0.6)
    gap = min(260, 1500 / n)
    x0 = W / 2 - gap * (n - 1) / 2
    for i in range(n):
        kk = pop(t, 0.05 + 0.07 * i, 0.3)
        if kk <= 0: continue
        hot = i >= n - k and t >= at + 0.1 * (i - (n - k))
        col = RED if hot else '#C9CED8'
        bob = math.sin(t * 2 + i) * 4
        c.save(); c.translate(x0 + i * gap, 560 + bob); c.scale(kk, kk)
        if hot: c.drawCircle(0, 0, 160, paint(RED, 70, blur=40))
        c.drawCircle(0, -150, 52, paint(col))
        c.drawRoundRect(skia.Rect.MakeXYWH(-62, -90, 124, 190), 50, 50, paint(col))
        c.drawRoundRect(skia.Rect.MakeXYWH(-52, 80, 44, 150), 22, 22, paint(col)); c.drawRoundRect(skia.Rect.MakeXYWH(8, 80, 44, 150), 22, 22, paint(col))
        c.restore()
    if p.get('big'):
        kb = pop(t, at + 0.2, 0.35)
        c.save(); c.translate(W / 2, 950); c.scale(kb, kb)
        text3d(c, p['big'], 0, 0, font('anton', 120), YEL, '#5A3A05', depth=8, stroke='#000', sw=8)
        c.restore()
    if p.get('title'):
        pill(c, p['title'], W / 2, 90, 44, YEL, INK, sc=pop(t, 0.05))
