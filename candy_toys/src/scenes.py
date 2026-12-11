import skia, math, numpy as np, json, os, re, functools
from core import *
from video import Reader

STOP = set('a an the and or of to in on at for with by from as is was were be been it its this that these those they them their there then than but so if into over under about after before since just only even very also more most much many some any all every one two three four five six seven eight nine ten would could should can will had has have did does do not no yes up out down off what which who whom when where why how our your you we i he she his her him my me'.split())

EMPH = set()  # filled by edl

def norm(w): return re.sub(r"[^a-z0-9'$%.]", '', w.lower()).strip(".'")

# ================================================================ captions
def chunks(words, maxw=3, maxc=17):
    out, cur = [], []
    for w in words:
        cur.append(w)
        txt = ' '.join(x[2] for x in cur)
        end = w[2][-1] in '.,?!;:'
        if len(cur) >= maxw or len(txt) >= maxc or end:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def pick_emph(ch):
    for w in ch:
        n = norm(w[2])
        if n in EMPH or re.search(r'\d', n): return w
    cand = [w for w in ch if norm(w[2]) not in STOP and len(norm(w[2])) >= 5]
    if len(ch) >= 2 and cand:
        return max(cand, key=lambda w: len(w[2]))
    return None

def draw_captions(c, t, words, y=948, size=76):
    if not words: return
    chs = chunks(words)
    for i, ch in enumerate(chs):
        t0 = ch[0][0]
        t1 = chs[i + 1][0][0] if i + 1 < len(chs) else ch[-1][1] + 0.35
        if t1 - ch[-1][1] > 0.6: t1 = ch[-1][1] + 0.45
        if not (t0 - 0.02 <= t < t1): continue
        em = pick_emph(ch)
        f = font('anton', size)
        toks = [w[2].upper().replace('’', "'") for w in ch]
        toks = [re.sub(r'[,;:]$', '', s) for s in toks]
        widths = [f.measureText(s) for s in toks]
        sp = f.measureText(' ')
        tot = sum(widths) + sp * (len(toks) - 1)
        k = prog(t, t0, 0.10)
        sc = lerp(0.82, 1.0, e_back(k, 2.4))
        c.save(); c.translate(W / 2, y); c.scale(sc, sc)
        x = -tot / 2
        for w, s, ww in zip(ch, toks, widths):
            col = YEL if (em is w) else WHITE
            text(c, s, x, 0, f, col, 'l', stroke='#000000', sw=11, shadow=(0, 5, 8, 160))
            x += ww + sp
        c.restore()
        break

# ================================================================ scene base helpers
def words_at(X, key, default=None):
    """local time of first spoken word matching key (string) in shot; numbers pass through"""
    if key is None: return default
    if isinstance(key, (int, float)): return float(key)
    mo = re.match(r'^(.*?)([+-]\d+(?:\.\d+)?)$', key)
    if mo and mo.group(1):
        return words_at(X, mo.group(1), default) + float(mo.group(2))
    k = norm(key)
    occ = 0
    m = re.match(r'(.*)#(\d+)$', key)
    if m: k = norm(m.group(1)); occ = int(m.group(2))
    n = 0
    for w in X.words_all:
        if norm(w[2]).startswith(k):
            if n == occ: return w[0]
            n += 1
    return default if default is not None else 0.0

def bg_fill(c, t, d, spec, X):
    """spec: 'dark' | 'maroon' | 'cream' | 'navy' | 'grid' | ('blur', path) | ('pixel', path) | ('vid', clip, ss)"""
    if spec is None or spec == 'dark':
        radial_bg(c, '#2A2526', '#0C0B0B')
    elif spec == 'maroon':
        radial_bg(c, '#4A1212', '#120505')
    elif spec == 'cream':
        c.clear(C(CREAM))
    elif spec == 'navy':
        radial_bg(c, '#26304A', '#121722')
    elif spec == 'grid':
        grid_bg(c, t)
    elif spec == 'gridglow':
        grid_bg(c, t, glow=(W / 2, H * 0.55, '#FF5A1F'))
    elif isinstance(spec, (tuple, list)) and spec[0] in ('blur', 'pixel'):
        img = bg_variant(spec[1], spec[0], spec[2] if len(spec) > 2 else None, dark=0.5)
        z = 1.0 + 0.06 * (t / max(d, 0.1))
        c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
        draw_img(c, img, -(img.width() - W) / 2, -(img.height() - H) / 2, img.width(), img.height(), samp=SAMP_FAST)
        c.restore()
    elif isinstance(spec, (tuple, list)) and spec[0] == 'vid':
        r = X.reader('bg', spec[1], spec[2] if len(spec) > 2 else 0, grade='dark')
        img = r.next()
        draw_img(c, img, 0, 0, W, H, samp=SAMP_FAST)
        c.drawRect(skia.Rect.MakeWH(W, H), paint('#000000', 120))
    else:
        c.clear(C('#111111'))

# ================================================================ VIDEO
def sc_vid(c, t, d, p, X):
    grade = p.get('grade')
    r = X.reader('v', p['clip'], p.get('ss', 0.0), speed=p.get('speed', 1.0), grade=grade,
                 hflip=p.get('hflip', False), crop=p.get('crop'))
    img = r.next()
    u = t / max(d, 0.1)
    mv = p.get('mv', 'in')
    z0, z1 = {'in': (1.0, 1.13), 'out': (1.14, 1.0), 'l': (1.12, 1.12), 'r': (1.12, 1.12), 'u': (1.12, 1.12), 'd': (1.12, 1.12), 'still': (1.04, 1.06)}.get(mv, (1.0, 1.1))
    z = lerp(z0, z1, e_io(u) if mv in ('l', 'r', 'u', 'd') else u)
    z *= 1 + 0.06 * (1 - e_out(prog(t, 0, 0.22)))   # punch-in on every cut
    dx = dy = 0
    amp = W * 0.05
    if mv == 'l': dx = lerp(amp, -amp, e_io(u))
    if mv == 'r': dx = lerp(-amp, amp, e_io(u))
    if mv == 'u': dy = lerp(H * 0.05, -H * 0.05, e_io(u))
    if mv == 'd': dy = lerp(-H * 0.05, H * 0.05, e_io(u))
    fx, fy = p.get('focus', (0.5, 0.5))
    c.save()
    c.translate(W * fx + dx, H * fy + dy); c.scale(z, z); c.translate(-W * fx, -H * fy)
    draw_img(c, img, 0, 0, W, H, samp=SAMP_FAST)
    c.restore()
    c.drawImage(vignette_img(), 0, 0)
    overlays(c, t, d, p, X)
    chap_chip(c, p)
    if p.get('cap', True):
        draw_captions(c, t, X.words)

def chap_chip(c, p):
    n = p.get('chap')
    if not n: return
    f = font('anton', 34)
    s = f'#{n}'
    w = f.measureText(s)
    rrect(c, 34, 34, w + 34, 54, 6, RED, 235)
    text(c, s, 51, 75, f, WHITE, 'l')
    f2 = font('anton', 26)
    text(c, '/ 12', 51 + w + 30, 72, f2, WHITE, 'l', a=200, shadow=(0, 2, 4, 200))

def overlays(c, t, d, p, X):
    """common optional overlays: top pill, label pill, marker note, stamp, credit"""
    if p.get('top'):
        t0 = words_at(X, p.get('top_at'), 0.15)
        pill(c, p['top'], W / 2, 70, 34, WHITE, INK, sc=pop(t, t0), rot=p.get('top_rot', 0))
    if p.get('label'):
        t0 = words_at(X, p.get('label_at'), 0.3)
        lx, ly = p.get('label_xy', (W / 2, H - 150 if p.get('cap', True) and p.get('type') == 'vid' else H - 95))
        if p.get('type') == 'vid' and p.get('cap', True): ly = 120 if not p.get('top') else 150
        pill(c, p['label'], lx, ly, 36, YEL, INK, sc=pop(t, t0))
    if p.get('note'):
        nx, ny, nr = p.get('note_xy', (W * 0.76, H * 0.24, -7))
        t0 = words_at(X, p.get('note_at'), 0.5)
        marker(c, p['note'], nx, ny, p.get('note_size', 60), p.get('note_color', YEL), nr, prog_=e_out(prog(t, t0, 0.45)))
    if p.get('stamp'):
        st = p['stamp']
        t0 = words_at(X, p.get('stamp_at'), d * 0.45)
        sx, sy = p.get('stamp_xy', (W * 0.5, H * 0.5))
        stamp(c, st, sx, sy, t, t0, p.get('stamp_size', 120), p.get('stamp_color', RED), p.get('stamp_rot', -12), p.get('stamp_sub'))
    credit(c, p.get('credit'))

# ================================================================ PHOTO CARD
def sc_photo(c, t, d, p, X):
    path = p['img']
    crop = p.get('crop')
    bgk = p.get('bg', 'blur')
    if bgk in ('blur', 'pixel'):
        bg_fill(c, t, d, (bgk, path, crop), X)
    else:
        bg_fill(c, t, d, bgk, X)
    img = load_img(path, crop)
    iw, ih = img.width(), img.height()
    ar = iw / ih
    maxw, maxh = p.get('maxw', 1180), p.get('maxh', 700)
    w = min(maxw, maxh * ar)
    cx, cy = p.get('at', (W / 2, H / 2 + 10))
    t0 = words_at(X, p.get('at_t'), 0.0)
    anim = p.get('anim', 'pop')
    k = prog(t, t0, 0.36)
    sc = 1.0
    ox = oy = 0
    if anim == 'pop': sc = lerp(0.6, 1.0, e_back(k, 1.6))
    elif anim == 'slideL': ox = lerp(-W, 0, e_out(k))
    elif anim == 'slideR': ox = lerp(W, 0, e_out(k))
    elif anim == 'up': oy = lerp(H, 0, e_out(k))
    elif anim == 'none': pass
    if t < t0: sc = 0
    u = t / max(d, 0.1)
    drift = p.get('drift', 0.045)
    sc *= 1.0 + drift * u
    rot = p.get('rot', -1.8) + p.get('rotv', 0.8) * u
    # optional push into a focus region
    zf = p.get('zoomto')
    if zf:
        fx, fy, zz, zt = zf  # focus fraction in image, zoom factor, start time (word/num)
        zt0 = words_at(X, zt, d * 0.5)
        kz = e_io(prog(t, zt0, 0.6))
        sc *= lerp(1, zz, kz)
        ox += -(fx - 0.5) * w * (lerp(1, zz, kz) - 1)
        oy += -(fy - 0.5) * (w / ar) * (lerp(1, zz, kz) - 1)
    card(c, img, cx + ox, cy + oy, w, rot, sc, border=p.get('border', 14))
    hh = w / ar * sc
    if p.get('top'):
        ta = words_at(X, p.get('top_at'), 0.25)
        pill(c, p['top'], cx + ox, cy + oy - hh / 2 - 6, 30, WHITE, INK, sc=pop(t, ta), rot=rot * 0.6)
    if p.get('label'):
        la = words_at(X, p.get('label_at'), 0.45)
        pill(c, p['label'], cx + ox, cy + oy + hh / 2 + 8, 34, p.get('label_bg', YEL), p.get('label_fg', INK), sc=pop(t, la), rot=rot * 0.6)
    if p.get('label2'):
        la = words_at(X, p.get('label2_at'), 0.9)
        pill(c, p['label2'], cx + ox, cy + oy + hh / 2 + 70, 30, p.get('label2_bg', WHITE), INK, sc=pop(t, la), rot=rot * 0.6)
    if p.get('note'):
        nx, ny, nr = p.get('note_xy', (cx + w * 0.5 + 40, cy - hh * 0.32, -8))
        na = words_at(X, p.get('note_at'), 0.7)
        marker(c, p['note'], nx, ny, p.get('note_size', 56), p.get('note_color', YEL), nr, prog_=e_out(prog(t, na, 0.5)), align=p.get('note_align', 'c'))
    if p.get('arrow'):
        ax0, ay0, ax1, ay1 = p['arrow']
        aa = words_at(X, p.get('arrow_at'), 0.8)
        arrow(c, ax0, ay0, ax1, ay1, e_out(prog(t, aa, 0.4)), p.get('arrow_color', RED))
    if p.get('circle'):
        x, y, rx, ry = p['circle']
        ca = words_at(X, p.get('circle_at'), 0.8)
        draw_scribble_circle(c, x, y, rx, ry, e_out(prog(t, ca, 0.5)))
    if p.get('stamp'):
        sa = words_at(X, p.get('stamp_at'), d * 0.5)
        sx, sy = p.get('stamp_xy', (cx + w * 0.28, cy + hh * 0.22))
        stamp(c, p['stamp'], sx, sy, t, sa, p.get('stamp_size', 110), p.get('stamp_color', RED), p.get('stamp_rot', -12), p.get('stamp_sub'))
    credit(c, p.get('credit'))

def draw_scribble_circle(c, x, y, rx, ry, pr, color=RED, sw=8):
    if pr <= 0: return
    path = skia.Path()
    n = 60
    m = int(n * 1.15 * pr)
    for i in range(m + 1):
        a = -math.pi * 0.6 + i / n * 2 * math.pi
        rr = 1 + 0.06 * math.sin(i * 0.4)
        px, py = x + rx * rr * math.cos(a), y + ry * rr * math.sin(a)
        if i == 0: path.moveTo(px, py)
        else: path.lineTo(px, py)
    c.drawPath(path, paint(color, 255, 'stroke', sw))

# ================================================================ multiple cards
def sc_photos(c, t, d, p, X):
    bg_fill(c, t, d, p.get('bg', 'dark'), X)
    items = p['items']  # list of dict(img, label, at, crop, credit)
    n = len(items)
    gap = 60
    maxw = p.get('maxw', (W - 200 - gap * (n - 1)) / n)
    maxh = p.get('maxh', 560)
    xs = [W / 2 + (i - (n - 1) / 2) * (maxw + gap) for i in range(n)]
    for i, it in enumerate(items):
        img = load_img(it['img'], it.get('crop'))
        ar = img.width() / img.height()
        w = min(maxw, maxh * ar)
        ta = words_at(X, it.get('at'), 0.15 + i * 0.35)
        k = prog(t, ta, 0.34)
        if t < ta: continue
        sc = lerp(0.55, 1, e_back(k, 1.6)) * (1 + 0.03 * t / max(d, .1))
        rot = it.get('rot', [-3, 2.5, -1.5, 3][i % 4])
        cy = H / 2 + it.get('dy', 0)
        card(c, img, xs[i], cy, w, rot, sc, border=12)
        hh = w / ar * sc
        if it.get('label'):
            la = words_at(X, it.get('label_at'), ta + 0.3)
            pill(c, it['label'], xs[i], cy + hh / 2 + 10, 30, it.get('label_bg', YEL), it.get('label_fg', INK), sc=pop(t, la), rot=rot * .5)
        if it.get('top'):
            pill(c, it['top'], xs[i], cy - hh / 2 - 6, 26, WHITE, INK, sc=pop(t, ta + 0.2), rot=rot * .5)
        if it.get('x'):
            xa = words_at(X, it.get('x'), d * 0.6)
            draw_x(c, xs[i], cy, w * 0.4, t, xa)
        if it.get('check'):
            xa = words_at(X, it.get('check'), d * 0.6)
            draw_check(c, xs[i], cy, w * 0.3, t, xa)
    if p.get('title'):
        pill(c, p['title'], W / 2, 80, 40, YEL, INK, sc=pop(t, 0.05))
    overlays(c, t, d, {k: v for k, v in p.items() if k in ('note', 'note_xy', 'note_at', 'stamp', 'stamp_at', 'stamp_xy', 'credit', 'stamp_sub', 'stamp_size')}, X)

def draw_x(c, cx, cy, r, t, t0, color=RED):
    if t < t0: return
    k1 = e_out(prog(t, t0, 0.15)); k2 = e_out(prog(t, t0 + 0.12, 0.15))
    pp = paint(color, 255, 'stroke', r * 0.16)
    c.drawLine(cx - r, cy - r, cx - r + 2 * r * k1, cy - r + 2 * r * k1, pp)
    if k2 > 0: c.drawLine(cx + r, cy - r, cx + r - 2 * r * k2, cy - r + 2 * r * k2, pp)

def draw_check(c, cx, cy, r, t, t0, color=GREEN):
    if t < t0: return
    k = e_out(prog(t, t0, 0.25))
    path = skia.Path()
    pts = [(cx - r, cy), (cx - r * 0.3, cy + r * 0.7), (cx + r, cy - r * 0.8)]
    path.moveTo(*pts[0])
    if k < 0.4:
        q = k / 0.4
        path.lineTo(lerp(pts[0][0], pts[1][0], q), lerp(pts[0][1], pts[1][1], q))
    else:
        path.lineTo(*pts[1]); q = (k - 0.4) / 0.6
        path.lineTo(lerp(pts[1][0], pts[2][0], q), lerp(pts[1][1], pts[2][1], q))
    c.drawPath(path, paint(color, 255, 'stroke', r * 0.2))

# ================================================================ CUTOUT PRODUCT
def sc_cut(c, t, d, p, X):
    bg = p.get('bg', 'gridglow')
    bg_fill(c, t, d, bg, X)
    img = load_img(p['img'])
    ar = img.width() / img.height()
    h = p.get('h', 680)
    w = h * ar
    if w > 1100: w = 1100; h = w / ar
    cx, cy = p.get('at', (W / 2, H / 2 + 40))
    k = prog(t, 0.0, 0.45)
    sc = lerp(0.7, 1.0, e_back(k, 1.5)) * (1 + 0.05 * t / max(d, .1))
    bob = math.sin(t * 1.6) * 8
    c.save(); c.translate(cx, cy + bob); c.scale(sc, sc); c.rotate(p.get('rot', 0) + math.sin(t * 0.9) * 1.2)
    # soft shadow on floor
    c.drawOval(skia.Rect.MakeXYWH(-w * 0.42, h / 2 - 18, w * 0.84, 40), paint('#000000', 150, blur=18))
    draw_img(c, img, -w / 2, -h / 2, w, h)
    c.restore()
    overlays(c, t, d, p, X)
    if p.get('cap'): draw_captions(c, t, X.words)

# ================================================================ ITEM CARD (#N)
def sc_item(c, t, d, p, X):
    c.clear(C(CREAM))
    k = e_out(prog(t, 0, 0.32))
    # red diagonal panel
    xr = lerp(-900, 0, k)
    path = skia.Path()
    path.moveTo(xr - 10, -10); path.lineTo(xr + 760, -10); path.lineTo(xr + 560, H + 10); path.lineTo(xr - 10, H + 10); path.close()
    c.drawPath(path, paint(RED))
    # subtle texture lines in red panel
    for i in range(0, 14):
        c.drawLine(xr + i * 60 - 200, H + 10, xr + i * 60 + 100, -10, paint('#FFFFFF', 10, 'stroke', 18))
    # big number
    kn = pop(t, 0.12, 0.38)
    f = font('anton', 360)
    c.save(); c.translate(xr + 300, H / 2 + 20); c.scale(kn, kn)
    text(c, f"#{p['n']}", 0, 130, f, '#000000', 'c', a=90, skew=-0.12)  # shadow layer
    text(c, f"#{p['n']}", -14, 116, f, WHITE, 'c', skew=-0.12)
    c.restore()
    # right panel text
    kb = e_out(prog(t, 0.22, 0.35))
    x0 = 860
    f1 = font('anton', 96)
    f2 = font('anton', 128)
    l1 = p.get('l1', '')
    l2 = p.get('l2', '')
    lines2 = wrap(l2, f2, 980)
    ytop = H / 2 - (len(lines2) * 130 + 100) / 2 + 80
    text(c, l1, x0 + lerp(140, 0, kb), ytop, f1, INK, 'l', a=255 * kb)
    for i, ln in enumerate(lines2):
        kk = e_out(prog(t, 0.34 + i * 0.08, 0.35))
        text(c, ln, x0 + lerp(160, 0, kk), ytop + 140 + i * 132, f2, RED, 'l', a=255 * kk)
    if p.get('year'):
        ky = pop(t, 0.6)
        fy = font('archivo', 40)
        yy = ytop + 140 + (len(lines2) - 1) * 132 + 82
        wy = fy.measureText(p['year'])
        pill(c, p['year'], x0 + wy / 2 + 26, yy, 40, INK, WHITE, sc=ky)
    # hazard tape bottom
    kh = e_out(prog(t, 0.05, 0.4))
    hazard(c, H - 40 + lerp(120, 0, kh), 62, off=t * 0.6, rot=-1.2)

# ================================================================ TITLE (thumbnail look + hazard)
TAGS = [('banned?', 300, 250, -8), ('recalled', 210, 560, 6), ('choking?', 330, 820, -10), ('toxic?', 1640, 330, 9), ('rumors', 1600, 760, -6), ('deadly?', 1700, 560, 4)]

def float_tags(c, t, tags=TAGS, t0=0.0, a=235, size=40):
    f = font('inter', size, 700)
    for i, (s, x, y, r) in enumerate(tags):
        kk = pop(t, t0 + 0.12 * i, 0.3)
        if kk <= 0: continue
        bob = math.sin(t * 1.3 + i) * 7
        c.save(); c.translate(x, y + bob); c.rotate(r + math.sin(t * 0.7 + i) * 1.5); c.scale(kk, kk)
        w = f.measureText(s)
        rrect(c, -w / 2 - 20, -size * 0.75, w + 40, size * 1.45, 6, '#5A5A5E', a * 0.85, shadow=(0, 6, 10, 120))
        text(c, s, 0, size * 0.32, f, '#141414', 'c', a=a)
        c.restore()

def sc_title(c, t, d, p, X):
    grid_bg(c, t, glow=(W / 2, H / 2, '#E0461A'), glow_r=lerp(300, 760, e_out(prog(t, 0, 0.8))))
    float_tags(c, t, t0=0.4)
    kt = e_out(prog(t, 0.0, 0.35))
    hazard(c, 52 + lerp(-140, 0, kt), 70, off=t * 0.5, rot=-1.8)
    hazard(c, H - 52 + lerp(140, 0, kt), 70, off=-t * 0.5, rot=-1.8)
    f1 = font('anton', 84); f2 = font('anton', 190); f3 = font('anton', 120); f4 = font('anton', 104)
    rows = [('THE MOST', f1, WHITE, 0.15, 290), ('CONTROVERSIAL', f2, RED, 0.45, 500), (p.get('subject', 'BABY PRODUCTS'), f3, WHITE, 0.95, 650), ('EVER SOLD', f4, YEL, 1.35, 785)]
    for s, f, col, t0, y in rows:
        k = prog(t, t0, 0.3)
        if k <= 0: continue
        sc = lerp(1.6, 1.0, e_out(k))
        c.save(); c.translate(W / 2, y); c.scale(sc, sc)
        text(c, s, 0, 0, f, col, 'c', a=255 * clamp(k * 2), stroke='#000000' if col != RED else '#2A0505', sw=10, shadow=(0, 10, 16, 200))
        c.restore()

def sc_thumb(c, t, d, p, X):
    """recreation of the video thumbnail: three products, 'not for babies.'"""
    grid_bg(c, t, glow=(W / 2, H * 0.58, '#FF4E12'), glow_r=lerp(200, 640, e_out(prog(t, 0.1, 0.7))))
    float_tags(c, t, p.get('tags', [('banned?', 170, 330, -8), ('recalled', 150, 560, 6), ('unsafe', 190, 800, -10), ('toxic?', 1760, 430, 9), ('madness', 1740, 720, -6)]), t0=0.9, size=38)
    prods = p.get('prods') or [(f'{S}/assets/cut/powder2.png', 430, 720, 430, 0.0), (f'{S}/assets/cut/rnp.png', W / 2, 690, 560, 0.25), (f'{S}/assets/cut/walker_pink.png', 1480, 735, 400, 0.5)]
    for path, x, y, h, t0 in prods:
        img = load_img(path)
        ar = img.width() / img.height()
        k = prog(t, t0, 0.45)
        if k <= 0: continue
        sc = lerp(0.5, 1.0, e_back(k, 1.5)) * (1 + 0.04 * t / max(d, .1))
        hh = h; ww = hh * ar
        c.save(); c.translate(x, y + math.sin(t * 1.4 + x) * 5); c.scale(sc, sc)
        c.drawOval(skia.Rect.MakeXYWH(-ww * 0.45, hh / 2 - 22, ww * 0.9, 44), paint('#000000', 170, blur=16))
        draw_img(c, img, -ww / 2, -hh / 2, ww, hh)
        c.restore()
    kt = prog(t, 0.35, 0.35)
    if kt > 0:
        f = font('mont', 210, 900)
        sc = lerp(1.25, 1.0, e_out(kt))
        c.save(); c.translate(W / 2, 250); c.scale(sc, sc)
        text(c, p.get('line', 'not for babies.'), 0, 0, f, WHITE, 'c', a=255 * clamp(kt * 2), shadow=(0, 12, 22, 200))
        c.restore()
    arrow(c, 600, 330, 790, 470, e_out(prog(t, 1.1, 0.4)), RED, sw=11, curve=-0.3, head=36)

# ================================================================ TEASER (next up)
def sc_teaser(c, t, d, p, X):
    radial_bg(c, '#4A1111', '#0E0404')
    kt = e_out(prog(t, 0, 0.3))
    hazard(c, 70 + lerp(-150, 0, kt), 56, off=t * 0.5, rot=-2.5)
    # "NEXT UP" label box over tape
    f = font('anton', 56)
    lab = p.get('kicker', 'NEXT UP')
    w = f.measureText(lab)
    c.save(); c.translate(W / 2, 70 + lerp(-150, 0, kt)); c.rotate(-2.5)
    rrect(c, -w / 2 - 26, -40, w + 52, 80, 4, '#111111')
    text(c, lab, 0, 22, f, YEL, 'c')
    c.restore()
    # question mark silhouette
    kq = pop(t, 0.15, 0.4)
    pulse = 1 + 0.03 * math.sin(t * 5)
    fq = font('anton', 420)
    c.save(); c.translate(W / 2, H / 2 + 40); c.scale(kq * pulse, kq * pulse)
    c.drawCircle(0, -20, 230, paint('#000000', 90, blur=60))
    sil = p.get('sil')
    if sil:
        img = load_img(sil)
        ar = img.width() / img.height(); hh = 400; ww = hh * ar
        if ww > 520: ww = 520; hh = ww / ar
        c.saveLayer(None, skia.Paint(Alphaf=0.75))
        draw_img(c, img, -ww / 2, -hh / 2 - 30, ww, hh)
        c.drawRect(skia.Rect.MakeXYWH(-ww / 2 - 5, -hh / 2 - 35, ww + 10, hh + 10), skia.Paint(Color=C('#3A2E2E'), BlendMode=skia.BlendMode.kSrcIn))
        c.restore()
    text(c, '?', 0, 130, fq, RED, 'c', shadow=(0, 14, 30, 200))
    c.restore()
    # caption of spoken line
    draw_captions(c, t, X.words, y=H - 120, size=80)

# ================================================================ BIG KINETIC TEXT
def sc_big(c, t, d, p, X):
    bg_fill(c, t, d, p.get('bg', 'maroon'), X)
    rows = p['rows']  # list of (text, color, size, at[, font])
    sizes = []
    for r in rows:
        f = font(r[4] if len(r) > 4 else 'anton', r[2])
        wdt = f.measureText(r[0])
        sz = r[2] * min(1.0, (W - 200) / max(wdt, 1))
        sizes.append(sz)
    gaps = [0.3 * min(a, b) + 8 for a, b in zip(sizes, sizes[1:])]
    tot = sum(0.86 * s_ for s_ in sizes) + sum(gaps)
    y = H / 2 - tot / 2 + p.get('dy', 0)
    shake = 0
    for i, r in enumerate(rows):
        s_, col, size = r[0], r[1], sizes[i]
        at = words_at(X, r[3] if len(r) > 3 else None, 0.1 + i * 0.3)
        if i == 0: at = min(at, 0.3)   # never open on an empty screen
        base = y + 0.86 * size
        cy = base - 0.43 * size
        y = base + (gaps[i] if i < len(gaps) else 0)
        k = prog(t, at, 0.22)
        if k <= 0: continue
        if t - at < 0.25 and size > 150: shake = max(shake, (1 - (t - at) / 0.25) * 12)
        sc = lerp(1.9, 1.0, e_out(k)) if size >= 150 else lerp(0.6, 1.0, e_back(k, 2))
        f = font(r[4] if len(r) > 4 else 'anton', size)
        c.save(); c.translate(W / 2 + math.sin(t * 90) * shake, cy); c.scale(sc, sc)
        text(c, s_, 0, 0.43 * size, f, col, 'c', a=255 * clamp(k * 2.5), stroke='#000000' if p.get('outline', True) else None, sw=size * 0.07, shadow=(0, 8, 16, 170))
        c.restore()
    overlays(c, t, d, p, X)

# ================================================================ STATS
def fmt_num(target, k):
    m = re.match(r'^([^\d]*)([\d,\.]+)(.*)$', target)
    if not m: return target
    pre, num, post = m.groups()
    dec = len(num.split('.')[1]) if '.' in num else 0
    val = float(num.replace(',', ''))
    cur = val * e_out(k)
    if dec: s = f'{cur:,.{dec}f}'
    else: s = f'{int(round(cur)):,}'
    if ',' not in num: s = s.replace(',', '')
    return pre + s + post

def sc_stat(c, t, d, p, X):
    bg_fill(c, t, d, p.get('bg', 'dark'), X)
    items = p['items']  # (value, label, color, at)
    n = len(items)
    size = p.get('size', 150 if n <= 2 else 120)
    gap = size * 1.12
    y0 = H / 2 - (n - 1) * gap / 2 + p.get('dy', 30)
    if p.get('title'):
        ft = font('anton', 58)
        kt = e_out(prog(t, 0, 0.3))
        text(c, p['title'], W / 2, y0 - gap * 0.55 - size * 0.55 - 10, ft, '#D8D2C8', 'c', a=255 * kt)
    fl = font('anton', size * 0.38)
    fv = font('anton', size)
    # layout: right-aligned numbers at xc, labels left aligned
    xc = W / 2 + p.get('xshift', -40)
    for i, it in enumerate(items):
        val, lab, col = it[0], it[1], it[2]
        at = words_at(X, it[3] if len(it) > 3 else None, 0.2 + i * 0.5)
        if i == 0: at = min(at, 0.3)
        if t < at: continue
        k = prog(t, at, p.get('count', 0.9))
        y = y0 + i * gap
        sc = lerp(0.7, 1, e_back(prog(t, at, 0.25)))
        c.save(); c.translate(xc, y); c.scale(sc, sc)
        text(c, fmt_num(val, k) if p.get('countup', True) else val, -10, size * 0.36, fv, col, 'r', shadow=(0, 6, 12, 160))
        lines = lab.split('\n')
        for j, ln in enumerate(lines):
            text(c, ln, 14, size * 0.36 - (len(lines) - 1 - j) * size * 0.4, fl, WHITE, 'l')
        c.restore()
    credit(c, p.get('credit'))

# ================================================================ BAR CHART
def sc_bars(c, t, d, p, X):
    c.clear(C(CREAM))
    title = p.get('title')
    if title: pill(c, title, W / 2, 92, 44, YEL, INK, sc=pop(t, 0.05))
    bars = p['bars']  # (label, value, color, at)
    vmax = p.get('vmax', max(b[1] for b in bars) * 1.1)
    x0, x1 = p.get('x0', 330), W - 220
    y0 = 220
    bh = min(120, (H - 330) / len(bars) - 34)
    fl = font('anton', 46); fv = font('anton', 56)
    for i, b in enumerate(bars):
        lab, val, col = b[0], b[1], b[2]
        at = words_at(X, b[3] if len(b) > 3 else None, 0.3 + i * 0.6)
        if t < at: continue
        k = e_out(prog(t, at, 0.7))
        y = y0 + i * (bh + 40)
        text_mid(c, lab, x0 - 24, y + bh / 2, fl, INK, 'r')
        ww = (x1 - x0) * val / vmax * k
        rrect(c, x0, y, max(ww, 4), bh, 8, col)
        text_mid(c, fmt_num(f"{val:g}", k) + ' ' + p.get('unit', ''), x0 + ww + 18, y + bh / 2, fv, col, 'l')
    if p.get('limit'):
        lv, llab, lat = p['limit']
        at = words_at(X, lat, d * 0.6)
        if t >= at:
            k = e_out(prog(t, at, 0.4))
            x = x0 + (x1 - x0) * lv / vmax
            ytop = y0 - 30; ybot = y0 + len(bars) * (bh + 40)
            pe = paint(GREEN, 255, 'stroke', 7)
            pe.setPathEffect(skia.DashPathEffect.Make([18, 12], 0))
            c.drawLine(x, ytop, x, lerp(ytop, ybot, k), pe)
            pill(c, llab, x + 10, ybot + 34, 32, GREEN, WHITE, sc=pop(t, at + 0.2))
    credit(c, p.get('credit'), )

# ================================================================ MAP
@functools.lru_cache(None)
def geo(kind):
    if kind == 'states':
        g = json.load(open(f'{S}/assets/geo/ne_110m_admin_1_states_provinces.geojson'))
    elif kind == 'c50':
        g = json.load(open(f'{S}/assets/geo/ne_50m_admin_0_countries.geojson'))
    else:
        g = json.load(open(f'{S}/assets/geo/ne_110m_admin_0_countries.geojson'))
    return g['features']

def proj(lon, lat, view):
    lon0, lon1, lat0, lat1 = view
    # equirectangular with cos(lat) correction
    midlat = math.radians((lat0 + lat1) / 2)
    sx = W / ((lon1 - lon0) * math.cos(midlat))
    sy = H / (lat1 - lat0)
    s = min(sx, sy)
    cxl = (lon0 + lon1) / 2; cyl = (lat0 + lat1) / 2
    return W / 2 + (lon - cxl) * math.cos(midlat) * s, H / 2 - (lat - cyl) * s

CONT = {}
def _cont():
    for f in geo('c110'):
        pr = f['properties']
        CONT[pr.get('ADM0_A3')] = pr.get('CONTINENT') if pr.get('SUBREGION') != 'Central America' else 'Central America'
_cont()

@functools.lru_cache(None)
def geo_paths(kind, view):
    out = []
    for f in geo(kind):
        g = f['geometry']
        if g is None: continue
        polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        path = skia.Path()
        for poly in polys:
            for ring in poly:
                for j, (lon, lat) in enumerate(ring):
                    x, y = proj(lon, lat, view)
                    if j == 0: path.moveTo(x, y)
                    else: path.lineTo(x, y)
                path.close()
        props = f['properties']
        key = props.get('ADM0_A3') or props.get('adm0_a3')
        name = props.get('NAME') or props.get('name')
        out.append((key, name, path))
    return out

VIEWS = {
    'world': (-170, 190, -58, 82), 'us': (-127, -65, 23, 51), 'canada': (-145, -50, 38, 75),
    'china': (70, 140, 15, 55), 'uk': (-14, 8, 48.5, 60), 'europe': (-12, 30, 35, 62),
    'swiss': (-2, 20, 40, 52), 'globalsouth': (-120, 160, -45, 45),
}

def sc_map(c, t, d, p, X):
    radial_bg(c, '#232B3D', '#10141E')
    kind = p.get('kind', 'world')
    view = VIEWS[kind] if isinstance(kind, str) else tuple(kind)
    src = p.get('src', 'c110')
    k0 = e_out(prog(t, 0, 0.5))
    z = lerp(1.08, 1.0, k0) * (1 + 0.04 * t / max(d, .1))
    hl = set(p.get('hl', []))
    hl_at = words_at(X, p.get('hl_at'), 0.5)
    kh = e_out(prog(t, hl_at, 0.35))
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    for key, name, path in geo_paths(src, view):
        on = key in hl or name in hl or '*' in hl or (CONT.get(key) in hl)
        col = '#3A4560'
        c.drawPath(path, paint(col, 255 * k0))
        if on and kh > 0:
            pulse = 0.85 + 0.15 * math.sin(t * 4)
            c.drawPath(path, paint(RED, 255 * kh * pulse))
        c.drawPath(path, paint('#1A2030', 255 * k0, 'stroke', 1.6))
    if p.get('states'):
        for key, name, path in geo_paths('states', view):
            on = name in set(p['states'])
            if on and kh > 0:
                c.drawPath(path, paint(RED, 255 * kh))
            c.drawPath(path, paint('#1A2030', 200 * k0, 'stroke', 1.2))
    c.restore()
    for i, m in enumerate(p.get('pins', [])):
        lon, lat, lab = m[0], m[1], m[2]
        at = words_at(X, m[3] if len(m) > 3 else None, 0.6 + 0.3 * i)
        if t < at: continue
        x, y = proj(lon, lat, view)
        x = W / 2 + (x - W / 2) * z; y = H / 2 + (y - H / 2) * z
        kk = e_back(prog(t, at, 0.3))
        dy = lerp(-80, 0, e_out(prog(t, at, 0.25)))
        c.save(); c.translate(x, y + dy); c.scale(kk, kk)
        c.drawCircle(0, 0, 40 * (1 + 0.6 * ((t * 1.2) % 1)), paint(YEL, 120 * (1 - (t * 1.2) % 1)))
        path = skia.Path(); path.moveTo(0, 0); path.lineTo(-22, -38); path.lineTo(22, -38); path.close()
        c.drawPath(path, paint(YEL)); c.drawCircle(0, -52, 26, paint(YEL)); c.drawCircle(0, -52, 10, paint('#1A1A1A'))
        c.restore()
        if lab:
            pill(c, lab, x, y + 46, 30, WHITE, INK, sc=pop(t, at + 0.15))
    if p.get('title'):
        ft = font('anton', 74)
        kt = e_out(prog(t, 0.05, 0.35))
        text(c, p['title'], W / 2, 120, ft, YEL, 'c', a=255 * kt, shadow=(0, 6, 12, 180))
    for i, lab in enumerate(p.get('labels', [])):
        x, y, s, at = lab
        a_ = words_at(X, at, 0.8)
        pill(c, s, x, y, 34, RED, WHITE, sc=pop(t, a_))
    credit(c, 'Map data: Natural Earth (public domain)')

# ================================================================ CASE FILE
def sc_case(c, t, d, p, X):
    bg_fill(c, t, d, p.get('bg', 'dark'), X)
    k = e_out(prog(t, 0, 0.45))
    fw, fh = 1240, 720
    cx, cy = W / 2, H / 2 + lerp(H, 0, k) + 20
    rot = -1.5
    c.save(); c.translate(cx, cy); c.rotate(rot)
    # back of folder + tab
    rrect(c, -fw / 2, -fh / 2 - 10, 380, 70, 10, '#D9B871', shadow=(0, 10, 30, 140))
    rrect(c, -fw / 2, -fh / 2 + 40, fw, fh, 10, '#E2C27E', shadow=(0, 20, 40, 170))
    ftab = font('anton', 36)
    text(c, p.get('title', 'THE CASE'), -fw / 2 + 30, -fh / 2 + 34, ftab, '#4A3A1A', 'l')
    # paper sheet
    rrect(c, -fw / 2 + 50, -fh / 2 + 90, fw - 100, fh - 120, 6, '#FBF7EC')
    # lines
    fl = font('inter', 22, 600); fv = font('archivo', 40)
    yy = -fh / 2 + 160
    for i, f_ in enumerate(p.get('fields', [])):
        lab, val = f_[0], f_[1]
        at = words_at(X, f_[2] if len(f_) > 2 else None, 0.5 + i * 0.6)
        if t >= at:
            kk = prog(t, at, max(0.25, len(val) * 0.03))
            text(c, lab.upper(), -fw / 2 + 100, yy, fl, '#9A8F7A', 'l')
            n = int(len(val) * kk)
            text(c, val[:n].upper(), -fw / 2 + 100, yy + 50, fv, INK, 'l')
        c.drawLine(-fw / 2 + 100, yy + 70, (fw / 2 - 100) if not p.get('img') else 120, yy + 70, paint('#DDD5C3', 255, 'stroke', 2))
        yy += 118
    if p.get('img'):
        img = load_img(p['img'], p.get('crop'))
        ar = img.width() / img.height()
        ww = 330; hh = ww / ar
        if hh > 420: hh = 420; ww = hh * ar
        card(c, img, fw / 2 - 260, -60, ww, 3, 1.0, border=10)
        # paper clip
        c.drawRoundRect(skia.Rect.MakeXYWH(fw / 2 - 290, -60 - hh / 2 - 40, 30, 90), 14, 14, paint('#9A9A9A', 255, 'stroke', 6))
    c.restore()
    if p.get('stamp'):
        at = words_at(X, p.get('stamp_at'), d * 0.6)
        stamp(c, p['stamp'], W / 2 + 330, H / 2 + 210, t, at, p.get('stamp_size', 120), p.get('stamp_color', RED), -10, p.get('stamp_sub'))
    credit(c, p.get('credit'))

# ================================================================ QUOTE
def sc_quote(c, t, d, p, X):
    bg_fill(c, t, d, p.get('bg', 'dark'), X)
    fq = font('archivo', p.get('size', 64))
    maxw = p.get('maxw', 1300)
    has_img = bool(p.get('img'))
    x_text = W / 2 + (200 if has_img else 0)
    if has_img:
        img = load_img(p['img'], p.get('crop'))
        ar = img.width() / img.height(); ww = min(520, 600 * ar)
        card(c, img, 430, H / 2, ww, -3, pop(t, 0.05), border=12)
        maxw = 1050
        x_text = 1250
    lines = wrap('“' + p['text'] + '”', fq, maxw)
    lh = p.get('size', 64) * 1.3
    y0 = H / 2 - (len(lines) - 1) * lh / 2
    total = sum(len(l) for l in lines)
    start = min(words_at(X, p.get('at'), 0.15), 0.25)
    rd = p.get('reveal', max(0.6, (d - start) * 0.7))
    kchar = prog(t, start, rd) * total
    done = 0
    for i, ln in enumerate(lines):
        y = y0 + i * lh
        w = fq.measureText(ln)
        x = x_text - w / 2
        # per-word fade
        for mw in re.finditer(r'\S+', ln):
            wpos = done + mw.start()
            a = clamp((kchar - wpos) / 6)
            if a <= 0: continue
            xx = x + fq.measureText(ln[:mw.start()])
            col = YEL if any(norm(mw.group()) == norm(h) for h in p.get('hl', [])) else WHITE
            text(c, mw.group(), xx, y + lh * 0.3, fq, col, 'l', a=255 * a, shadow=(0, 4, 8, 150))
        done += len(ln)
    if p.get('who'):
        fw_ = font('anton', 40)
        kk = e_out(prog(t, start + rd * 0.6, 0.3))
        text(c, '— ' + p['who'], x_text, y0 + len(lines) * lh + 30, fw_, '#BBBBBB', 'c', a=255 * kk)
    credit(c, p.get('credit'))

# ================================================================ HEADLINE / DOCUMENT CARD
def sc_headline(c, t, d, p, X):
    bg_fill(c, t, d, p.get('bg', 'dark'), X)
    k = pop(t, 0.0, 0.35)
    cw = p.get('w', 1240)
    fh = font('archivo', p.get('size', 54))
    lines = wrap(p['text'], fh, cw - 120)
    lh = p.get('size', 54) * 1.28
    img = load_img(p['img'], p.get('crop')) if p.get('img') else None
    ih = 0
    if img is not None:
        ih = min(380, (cw - 80) / (img.width() / img.height()))
    chh = 90 + len(lines) * lh + 60 + (ih + 30 if img is not None else 0)
    z = 1 + 0.035 * t / max(d, .1)
    c.save(); c.translate(W / 2, H / 2 + 10); c.rotate(p.get('rot', -1.2)); c.scale(k * z, k * z)
    rrect(c, -cw / 2, -chh / 2, cw, chh, 8, WHITE, shadow=(0, 20, 40, 160))
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-cw / 2, -chh / 2, cw, 70), 8, 8))
    c.drawRect(skia.Rect.MakeXYWH(-cw / 2, -chh / 2, cw, 70), paint(p.get('head_color', RED)))
    c.restore()
    fs = font('archivo', 28)
    text(c, p.get('src', ''), -cw / 2 + 40, -chh / 2 + 46, fs, WHITE, 'l')
    text(c, p.get('date', ''), cw / 2 - 40, -chh / 2 + 46, font('inter', 26, 600), WHITE, 'r')
    y = -chh / 2 + 70 + 50 + lh * 0.6
    for ln in lines:
        text(c, ln, -cw / 2 + 60, y, fh, INK, 'l'); y += lh
    if img is not None:
        iw = ih * img.width() / img.height()
        c.save(); c.clipRect(skia.Rect.MakeXYWH(-cw / 2 + 40, y - lh * 0.3, cw - 80, ih))
        s = max((cw - 80) / img.width(), ih / img.height())
        draw_img(c, img, -img.width() * s / 2, y - lh * 0.3 + ih / 2 - img.height() * s / 2, img.width() * s, img.height() * s)
        c.restore()
    c.restore()
    # highlight marker over a phrase (drawn after) - simple underline sweep beneath the card text
    if p.get('stamp'):
        at = words_at(X, p.get('stamp_at'), d * 0.55)
        stamp(c, p['stamp'], W / 2 + cw * 0.3, H / 2 + chh * 0.3, t, at, p.get('stamp_size', 100), p.get('stamp_color', RED), -10)
    if p.get('note'):
        nx, ny, nr = p.get('note_xy', (W * 0.8, H * 0.15, -6))
        marker(c, p['note'], nx, ny, 54, YEL, nr, prog_=e_out(prog(t, words_at(X, p.get('note_at'), 0.8), 0.45)))
    credit(c, p.get('credit'))

def sc_doc(c, t, d, p, X):
    """document scan on dark bg, pushes into highlighted region, yellow highlighter sweeps"""
    bg_fill(c, t, d, p.get('bg', 'dark'), X)
    img = load_img(p['img'], p.get('crop'))
    ar = img.width() / img.height()
    h = p.get('h', 940); w = h * ar
    if w > 1500: w = 1500; h = w / ar
    k = pop(t, 0, 0.35)
    fx, fy, zz = p.get('focus', (0.5, 0.5, 1.0))
    zt = words_at(X, p.get('focus_at'), 0.6)
    kz = e_io(prog(t, zt, 0.8))
    z = lerp(1.0, zz, kz) * (1 + 0.03 * t / max(d, .1))
    c.save()
    c.translate(W / 2 - (fx - 0.5) * w * z * kz, H / 2 - (fy - 0.5) * h * z * kz); c.scale(z * k, z * k); c.rotate(p.get('rot', 1.0))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2 + 6, -h / 2 + 18, w, h), paint('#000000', 160, blur=24))
    draw_img(c, img, -w / 2, -h / 2, w, h)
    for hb in p.get('hl', []):
        x, y, ww, hh = hb[:4]
        at = words_at(X, hb[4] if len(hb) > 4 else None, 0.8)
        kk = e_out(prog(t, at, 0.4))
        if kk > 0:
            pr = skia.Paint(AntiAlias=True, Color=C('#FFD21F', 120), BlendMode=skia.BlendMode.kMultiply)
            c.drawRect(skia.Rect.MakeXYWH(-w / 2 + x * w, -h / 2 + y * h, ww * w * kk, hh * h), pr)
    c.restore()
    if p.get('label'):
        pill(c, p['label'], W / 2, H - 90, 36, YEL, INK, sc=pop(t, words_at(X, p.get('label_at'), 0.4)))
    if p.get('top'):
        pill(c, p['top'], W / 2, 70, 34, WHITE, INK, sc=pop(t, 0.2))
    if p.get('note'):
        nx, ny, nr = p.get('note_xy', (W * 0.82, H * 0.2, -8))
        marker(c, p['note'], nx, ny, 58, YEL, nr, prog_=e_out(prog(t, words_at(X, p.get('note_at'), 0.9), 0.45)))
    if p.get('stamp'):
        stamp(c, p['stamp'], *p.get('stamp_xy', (W * 0.7, H * 0.7)), t, words_at(X, p.get('stamp_at'), d * 0.6), p.get('stamp_size', 110), p.get('stamp_color', RED), -10, p.get('stamp_sub'))
    credit(c, p.get('credit'))

# ================================================================ TIMELINE
def sc_timeline(c, t, d, p, X):
    c.clear(C(CREAM))
    if p.get('title'): pill(c, p['title'], W / 2, 110, 46, YEL, INK, sc=pop(t, 0.05))
    ev = p['events']  # (year, label, at)
    n = len(ev)
    x0, x1 = 240, W - 240
    y = H / 2 + 40
    k0 = e_out(prog(t, 0.1, 0.6))
    c.drawLine(x0 - 60, y, lerp(x0 - 60, x1 + 60, k0), y, paint('#2A2A2A', 255, 'stroke', 6))
    fy = font('anton', 74); fl = font('anton', 40)
    for i, e in enumerate(ev):
        x = x0 + (x1 - x0) * (i / max(1, n - 1))
        at = words_at(X, e[2] if len(e) > 2 else None, 0.4 + i * 0.6)
        if t < at:
            c.drawCircle(x, y, 10, paint('#BBB5A8'))
            continue
        kk = pop(t, at, 0.3)
        c.drawCircle(x, y, 22 * kk, paint(RED))
        c.drawCircle(x, y, 9 * kk, paint(CREAM))
        up = i % 2 == 0
        yy = y - 70 if up else y + 120
        text(c, e[0], x, yy, fy, RED, 'c', a=255 * clamp(kk))
        lines = e[1].split('\n')
        for j, ln in enumerate(lines):
            text(c, ln, x, (yy + 58 + j * 46) if not up else (yy - 100 - (len(lines) - 1 - j) * 46), fl, INK, 'c', a=255 * clamp(kk))

# ================================================================ LIST
def sc_list(c, t, d, p, X):
    bg_fill(c, t, d, p.get('bg', 'dark'), X)
    dark = p.get('bg', 'dark') != 'cream'
    if p.get('title'): pill(c, p['title'], W / 2, 150, 46, RED, WHITE, sc=pop(t, 0.05), padx=28)
    items = p['items']
    fl = font('anton', p.get('size', 72))
    lh = p.get('size', 72) * 1.45
    y0 = H / 2 - (len(items) - 1) * lh / 2 + 50
    maxw = max(fl.measureText(it[0]) for it in items)
    x0 = W / 2 - maxw / 2 + 30
    for i, it in enumerate(items):
        at = words_at(X, it[1] if len(it) > 1 else None, 0.3 + i * 0.6)
        if t < at: continue
        kk = e_out(prog(t, at, 0.3))
        y = y0 + i * lh
        c.drawCircle(x0 - 70, y, 34 * pop(t, at), paint(RED))
        text_mid(c, str(i + 1), x0 - 70, y, font('archivo', 36), WHITE, 'c')
        text_mid(c, it[0], x0 + lerp(60, 0, kk), y, fl, WHITE if dark else INK, 'l', a=255 * kk)
        if len(it) > 2 and it[2]:
            at2 = words_at(X, it[2], d)
            if t >= at2:
                kx = e_out(prog(t, at2, 0.25))
                w = fl.measureText(it[0])
                c.drawLine(x0 - 10, y, x0 - 10 + (w + 20) * kx, y, paint(RED, 255, 'stroke', 9))

# ================================================================ OUTRO
def sc_outro(c, t, d, p, X):
    grid_bg(c, t, glow=(W / 2, H * 0.45, '#E0461A'), glow_r=700)
    float_tags(c, t, t0=0.2)
    f = font('anton', 120)
    k = pop(t, 0.1, 0.4)
    c.save(); c.translate(W / 2, 330); c.scale(k, k)
    text(c, p.get('l1', 'THANKS FOR WATCHING'), 0, 0, f, WHITE, 'c', stroke='#000', sw=8, shadow=(0, 10, 18, 200))
    c.restore()
    # subscribe button
    at = words_at(X, p.get('sub_at'), 0.8)
    kb = pop(t, at, 0.35)
    if kb > 0:
        c.save(); c.translate(W / 2, 600); c.scale(kb, kb)
        clicked = t > at + 1.3
        rrect(c, -260, -70, 520, 140, 70, '#606060' if clicked else '#E62117', shadow=(0, 12, 24, 170))
        text_mid(c, 'SUBSCRIBED' if clicked else 'SUBSCRIBE', 0, 0, font('anton', 70), WHITE, 'c')
        c.restore()
        if at + 0.8 < t < at + 1.6:
            # cursor
            kk = e_io(prog(t, at + 0.8, 0.5))
            x = lerp(W / 2 + 400, W / 2 + 120, kk); y = lerp(820, 640, kk)
            draw_cursor(c, x, y, 1.0 - 0.15 * (prog(t, at + 1.3, 0.1) > 0) * (t < at + 1.45))
    credit(c, p.get('credit'))

def draw_cursor(c, x, y, s=1.0):
    path = skia.Path()
    pts = [(0, 0), (0, 60), (15, 46), (26, 70), (36, 65), (25, 42), (45, 42)]
    path.moveTo(*pts[0])
    for q in pts[1:]: path.lineTo(*q)
    path.close()
    c.save(); c.translate(x, y); c.scale(s * 1.4, s * 1.4)
    c.drawPath(path, paint(WHITE)); c.drawPath(path, paint('#000000', 255, 'stroke', 3))
    c.restore()


# ================================================================ VIDEO IN A CARD (archival / vertical footage)
@functools.lru_cache(None)
def frame_jpg(clip, ss):
    from video import clip_path
    fn = f'{CACHE}/fr_{hashlib.md5(f"{clip}{ss}".encode()).hexdigest()[:12]}.jpg'
    if not os.path.exists(fn):
        import subprocess
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss + 0.5:.2f}', '-i', clip_path(clip), '-frames:v', '1', '-q:v', '3', fn])
    return fn

def sc_vcard(c, t, d, p, X):
    clip = p['clip']; ss = p.get('ss', 0.0)
    bgk = p.get('bg', 'blur')
    if bgk in ('blur', 'pixel'):
        bg_fill(c, t, d, (bgk, frame_jpg(clip, ss)), X)
    else:
        bg_fill(c, t, d, bgk, X)
    from video import probe, clip_path
    vw, vh, _, _ = probe(clip_path(clip))
    crop = p.get('crop')
    if crop:
        vw, vh = vw * crop[2], vh * crop[3]
    ar = vw / vh
    capd = bool(p.get('cap'))
    maxw, maxh = p.get('maxw', 1020 if capd else 1150), p.get('maxh', 600 if capd else 720)
    w = min(maxw, maxh * ar); h = w / ar
    r = X.reader('v', clip, ss, speed=p.get('speed', 1.0), grade=p.get('grade'), crop=crop, size=(int(w) // 2 * 2, int(h) // 2 * 2))
    img = r.next()
    k = prog(t, 0, 0.34)
    sc = lerp(0.6, 1.0, e_back(k, 1.6)) * (1 + 0.045 * t / max(d, .1))
    rot = p.get('rot', -1.8) + 0.8 * t / max(d, .1)
    cx, cy = p.get('at', (W / 2, H / 2 - 50 if capd else H / 2 + 10))
    card(c, img, cx, cy, w, rot, sc, border=14, h=h)
    hh = h * sc
    if p.get('top'):
        pill(c, p['top'], cx, cy - hh / 2 - 6, 30, WHITE, INK, sc=pop(t, words_at(X, p.get('top_at'), 0.25)), rot=rot * .6)
    if p.get('label'):
        pill(c, p['label'], cx, cy + hh / 2 + 8, 34, YEL, INK, sc=pop(t, words_at(X, p.get('label_at'), 0.45)), rot=rot * .6)
    if p.get('note'):
        nx, ny, nr = p.get('note_xy', (cx + w * 0.5 + 30, cy - hh * 0.3, -8))
        marker(c, p['note'], nx, ny, p.get('note_size', 56), YEL, nr, prog_=e_out(prog(t, words_at(X, p.get('note_at'), 0.7), 0.5)))
    if p.get('stamp'):
        stamp(c, p['stamp'], *p.get('stamp_xy', (cx + w * 0.28, cy + hh * 0.22)), t, words_at(X, p.get('stamp_at'), d * 0.5), p.get('stamp_size', 110), p.get('stamp_color', RED), -12, p.get('stamp_sub'))
    credit(c, p.get('credit'))
    if p.get('cap'): draw_captions(c, t, X.words)

# ================================================================ STOCK DROP CHART
def sc_stock(c, t, d, p, X):
    radial_bg(c, '#1E2430', '#0B0E14')
    x0, x1, y0, y1 = 220, W - 220, 260, H - 200
    pg = paint('#2C3442', 255, 'stroke', 2)
    for i in range(6):
        y = y0 + (y1 - y0) * i / 5
        c.drawLine(x0, y, x1, y, pg)
    rng = np.random.default_rng(11)
    n = 120
    vals = [0.62]
    for i in range(1, n):
        v = vals[-1] + rng.normal(0, 0.012)
        vals.append(v)
    drop_i = int(n * 0.78)
    for i in range(drop_i, n):
        vals[i] = vals[i] - 0.25 * min(1, (i - drop_i) / 4)
    k = e_io(prog(t, 0.1, max(0.6, d * 0.65)))
    m = max(2, int(n * k))
    path = skia.Path()
    for i in range(m):
        x = x0 + (x1 - x0) * i / (n - 1)
        y = y1 - (y1 - y0) * vals[i]
        if i == 0: path.moveTo(x, y)
        else: path.lineTo(x, y)
    col = GREEN if m < drop_i + 2 else RED
    c.drawPath(path, paint(col, 255, 'stroke', 7))
    c.drawPath(path, paint(col, 80, 'stroke', 22, blur=10))
    text(c, p.get('title', 'STOCK'), x0, y0 - 50, font('anton', 64), WHITE, 'l')
    if m >= drop_i + 4:
        xe = x0 + (x1 - x0) * (m - 1) / (n - 1); ye = y1 - (y1 - y0) * vals[m - 1]
        pill(c, p.get('drop', '-10%'), min(xe + 40, x1 - 60), ye + 80, 70, RED, WHITE, sc=pop(t, 0.1 + max(0.6, d * 0.65) * (drop_i + 4) / n))
    if p.get('date'):
        text(c, p['date'], x1, y0 - 50, font('anton', 48), YEL, 'r')
