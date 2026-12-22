"""Scene library for the Iran news documentary (intelligence-file look)."""
import glob, math, os, functools
import numpy as np, skia, cv2
from core import *
from ndstyle import *
from ndmap import sc_mapv

SAT = f'{S}/assets/sat'
IMG = f'{S}/assets/img'

def sat_path(name, year=None):
    fs = sorted(glob.glob(f'{SAT}/{name}_*.png'))
    if not fs: raise RuntimeError('no sat ' + name)
    if year:
        m = [f for f in fs if os.path.basename(f).split('_')[1].startswith(str(year))]
        if m: return m[-1]
        # closest year
        ys = [int(os.path.basename(f).split('_')[1][:4]) for f in fs]
        return fs[int(np.argmin([abs(y - int(year)) for y in ys]))]
    return fs[-1]

SITE = {  # (fx, fy) of the main facility in each crop
 'natanz': (0.47, 0.36), 'pickaxe': (0.27, 0.40), 'fordow': (0.50, 0.47), 'isfahan': (0.52, 0.47), 'tehran': (0.5, 0.5),
 'kharg': (0.6, 0.55), 'aludeid': (0.5, 0.5), 'bushehr': (0.5, 0.5), 'arak': (0.5, 0.5), 'qom': (0.5, 0.5), 'bandarabbas': (0.5, 0.5),
}
SITE2 = {'natanz': (0.30, 0.61)}  # pickaxe tunnels inside the natanz crop

def draw_sat(c, img, t, d, zoom=(1.0, 1.15), focus=(0.5, 0.5)):
    k = t / max(d, 0.1)
    z = lerp(zoom[0], zoom[1], 0.5 * k + 0.5 * e_io(k))
    iw, ih = img.width(), img.height()
    s = max(W / iw, H / ih) * z
    fx, fy = focus
    x = W / 2 - fx * iw * s; y = H / 2 - fy * ih * s
    x = min(0, max(W - iw * s, x)); y = min(0, max(H - ih * s, y))
    draw_img(c, img, x, y, iw * s, ih * s, 255, SAMP_FAST)
    return lambda fx_, fy_: (x + fx_ * iw * s, y + fy_ * ih * s)

def leader_label(c, t, px, py, label, sub=None, t0=0.5, dx=90, dy=-90):
    k = e_out(prog(t, t0, 0.5))
    if k <= 0: return
    a = 255 * k
    c.drawCircle(px, py, 6, paint(OR, a)); c.drawCircle(px, py, 18, paint(OR, a * 0.7, 'stroke', 2))
    ex, ey = px + dx * k, py + dy * k
    c.drawLine(px, py, ex, ey, paint(TXT, a * 0.9, 'stroke', 2))
    c.drawLine(ex, ey, ex + 30 * k * (1 if dx > 0 else -1), ey, paint(TXT, a * 0.9, 'stroke', 2))
    al = 'l' if dx > 0 else 'r'; tx = ex + (40 if dx > 0 else -40)
    text(c, label, tx, ey + 12, osw(38, 600), TXT, al, a=a, shadow=(0, 2, 8, 220))
    if sub: tracked(c, sub, tx, ey + 42, mono(16, 500), '#E7D9BE', a, 0.12, al)

def sc_sat(c, t, d, sh, X):
    path = sat_path(sh['name'], sh.get('year'))
    img = sat_grade(path)
    focus = sh.get('focus') or SITE.get(sh['name'], (0.5, 0.5))
    to = draw_sat(c, img, t, d, sh.get('zoom', (1.0, 1.15)), focus)
    vignette(c, 0.8)
    yr = os.path.basename(path).split('_')[1][:4]
    if sh.get('big_year'):
        k = fade_in(t - 0.15, 0.5)
        text(c, sh.get('label', yr), W - 70, H - 80, osw(150, 500), '#F1E6D0', 'r', a=230 * k, shadow=(0, 4, 18, 200))
        if sh.get('sublabel'): tracked(c, sh['sublabel'], W - 74, H - 40, mono(18, 500), '#F1E6D0', 220 * k, 0.14, 'r')
    elif sh.get('label'):
        px, py = to(*SITE.get(sh['name'], (0.5, 0.5)))
        dx = 110 if px < W * 0.6 else -110
        leader_label(c, t, px, py, sh['label'], sh.get('sublabel'), 0.45, dx, -100)
        if sh.get('label2') and sh['name'] in SITE2:
            px, py = to(*SITE2[sh['name']])
            leader_label(c, t, px, py, sh['label2'], None, 1.2, -dx, 90)
    hud(c, dict(sh, src_line=f'IMAGERY · COPERNICUS SENTINEL-2 · {yr}'))
    caption(c, t, sh.get('caption'), sh.get('sub'))
    credit_line(c, f'CONTAINS MODIFIED COPERNICUS SENTINEL DATA {yr}')

def sc_split2(c, t, d, sh, X):
    dark_bg(c)
    names = [(sh['a'], '2025-05'), (sh['b'], '2025-06-30')]
    paths = [sorted(glob.glob(f'{SAT}/{sh["a"]}_*.png'))[0], sorted(glob.glob(f'{SAT}/{sh["b"]}_*.png'))[-1]]
    labs = [sh.get('y1', ''), sh.get('y2', '')]
    gap = 14; pw = (W - 120 - gap) / 2; ph = pw * 0.6
    for i, p_ in enumerate(paths):
        img = sat_grade(p_)
        k = e_out(prog(t, 0.1 + i * 0.5, 0.6))
        x = 60 + i * (pw + gap); y = (H - ph) / 2 + (1 - k) * 40
        c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y, pw, ph))
        z = 1.25 + 0.08 * t / d
        iw, ih = img.width(), img.height(); s = max(pw / iw, ph / ih) * z
        fx, fy = SITE.get(sh['a'], (0.5, 0.5))
        draw_img(c, img, x + pw / 2 - fx * iw * s, y + ph / 2 - fy * ih * s, iw * s, ih * s, 255 * k)
        c.restore()
        c.drawRect(skia.Rect.MakeXYWH(x, y, pw, ph), paint('#D8CCB0', 120 * k, 'stroke', 2))
        tracked(c, labs[i], x, y - 18, mono(20, 600), OR if i else TXT, 255 * k, 0.14)
    hud(c, dict(sh, src_line='IMAGERY · COPERNICUS SENTINEL-2'))
    credit_line(c, 'CONTAINS MODIFIED COPERNICUS SENTINEL DATA 2025')
    vignette(c, 0.6)

# ------------------------------------------------------------------ quote card
def sc_quote(c, t, d, sh, X):
    bg = sh.get('bg')
    if bg and bg.startswith('blur:'):
        img = blur_bg(sat_path(bg[5:]), 0.42)
        z = 1.0 + 0.03 * t / d
        draw_cover(c, img, z)
    else:
        dark_bg(c)
    txt = sh['text']
    f = cond(58 if len(txt) < 70 else (50 if len(txt) < 130 else 44), 600)
    maxw = 1120
    lines = wrap('"' + txt + '"', f, maxw)
    lh = f.getSize() * 1.22
    cw = 1280; chh = 210 + lh * len(lines)
    k = e_out(prog(t, 0, 0.45))
    sc = lerp(0.96, 1.0, k) + 0.02 * t / d
    c.save(); c.translate(W / 2, H / 2 + (1 - k) * 30); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
    x0, y0 = (W - cw) / 2, (H - chh) / 2
    cream_card(c, x0, y0, cw, chh, rot=sh.get('rot', -0.9), a=255 * k)
    ink = '#2B2722'
    tracked(c, sh.get('meta', ''), 44, 56, mono(16, 500), '#6C655B', 255 * k, 0.14)
    tracked(c, sh.get('kind', ''), cw - 44, 50, mono(16, 500), '#6C655B', 255 * k, 0.14, 'r')
    # typewriter
    full = '\n'.join(lines)
    tdur = min(d * 0.62, max(0.8, len(full) * 0.034))
    shown, typing = typewriter(full, t, 0.35, tdur)
    y = 100 + lh * 0.8
    sl = shown.split('\n')
    for i, l in enumerate(sl):
        text(c, l, 44, y + i * lh, f, ink, 'l')
    if typing or int(t * 2.2) % 2 == 0:
        lw = f.measureText(sl[-1]) if sl else 0
        c.drawRect(skia.Rect.MakeXYWH(46 + lw + 4, y + (len(sl) - 1) * lh - f.getSize() * 0.78, 3, f.getSize() * 0.9), paint(ink, 220))
    c.drawLine(44, chh - 74, cw - 44, chh - 80, paint('#8D857A', 200 * k, 'stroke', 1.4))
    tracked(c, sh.get('src', ''), 46, chh - 38, mono(17, 500), '#5D564C', 255 * fade_in(t - 0.6, 0.5), 0.13)
    c.restore(); c.restore()
    vignette(c, 0.7)

# ------------------------------------------------------------------ big words
def sc_big(c, t, d, sh, X):
    dark_bg(c)
    l1 = sh['text']; l2 = sh.get('line2')
    c1 = col(sh.get('col1', 'white')); c2 = col(sh.get('col2', 'orange'))
    size = sh.get('size', 120 if len(l1) < 14 else 96)
    f1 = osw(size, 600)
    k1 = e_out(prog(t, 0.05, 0.55)); k2 = e_out(prog(t, 0.45, 0.55))
    yc = H / 2 + (0 if l2 else 25)
    if sh.get('kicker'):
        tracked(c, sh['kicker'], W / 2, yc - size * (1.05 if l2 else 0.85) - 10, mono(20, 600), OR, 255 * fade_in(t, 0.4), 0.2, 'c')
    c.save(); c.translate(0, (1 - k1) * 20)
    text(c, l1, W / 2, yc - (size * 0.12 if l2 else 0), f1, c1, 'c', a=255 * k1, shadow=(0, 4, 18, 160))
    c.restore()
    if l2:
        f2 = osw(size, 600)
        c.save(); c.translate(0, (1 - k2) * 20)
        text(c, l2, W / 2, yc + size * 0.98, f2, c2, 'c', a=255 * k2, shadow=(0, 4, 18, 160))
        c.restore()
    if sh.get('sub'):
        yy = yc + (size * 1.55 if l2 else size * 0.6)
        tracked(c, sh['sub'], W / 2, yy, mono(19, 500), '#8D99A6', 255 * fade_in(t - 0.7, 0.5), 0.16, 'c')
    vignette(c, 0.6)

def fmt_num(v, dec):
    return f'{v:,.{dec}f}'

def sc_stat(c, t, d, sh, X):
    dark_bg(c)
    v = sh['value']; dec = sh.get('dec', 0)
    k = e_out(prog(t, 0.1, min(1.6, d * 0.5)))
    suf = sh.get('suffix', ''); suf = (' ' + suf) if suf[:1].isalpha() else suf
    s = sh.get('prefix', '') + fmt_num(v * k, dec) + suf
    f = osw(190, 600)
    text(c, s, W / 2, H / 2 + 40, f, OR, 'c', a=255 * fade_in(t, 0.3), shadow=(0, 6, 30, 150))
    if sh.get('label'): text(c, sh['label'], W / 2, H / 2 + 120, osw(44, 600), TXT, 'c', a=255 * fade_in(t - 0.4, 0.4))
    if sh.get('sub'): tracked(c, sh['sub'], W / 2, H / 2 + 165, mono(18, 500), '#8592A0', 255 * fade_in(t - 0.7, 0.4), 0.14, 'c')
    vignette(c, 0.6)

def sc_chap(c, t, d, sh, X):
    dark_bg(c)
    k = e_out(prog(t, 0.05, 0.7))
    if sh.get('num'):
        tracked(c, f'FILE {sh["num"]}', 120, H / 2 - 78, mono(22, 600), OR, 255 * k, 0.3)
    c.drawLine(120, H / 2 - 56, 120 + 900 * k, H / 2 - 56, paint('#3A4654', 255, 'stroke', 1.5))
    c.save(); c.translate((1 - k) * -30, 0)
    text(c, sh['title'], 116, H / 2 + 60, osw(120, 600), TXT, 'l', a=255 * k, shadow=(0, 4, 20, 150))
    c.restore()
    if sh.get('sub'): tracked(c, sh['sub'], 122, H / 2 + 112, mono(20, 500), '#8592A0', 255 * fade_in(t - 0.5, 0.5), 0.2)
    vignette(c, 0.6)

def sc_title(c, t, d, sh, X):
    img = sat_grade(sat_path(sh.get('bg', 'natanz')))
    draw_sat(c, img, t, d, (1.15, 1.32), SITE.get(sh.get('bg', 'natanz')))
    c.drawRect(skia.Rect.MakeWH(W, H), paint('#05080C', 150))
    vignette(c, 1.0)
    k = e_out(prog(t, 0.1, 0.8))
    # scan line
    yl = H / 2 - 120
    c.drawLine(0, yl, W * k, yl, paint('#9FD8E6', 180, 'stroke', 2)); c.drawLine(0, yl, W * k, yl, paint(CY, 120, 'stroke', 8, blur=6))
    tracked(c, 'SPECIAL FILE · IRAN · DEC 2026', W / 2, yl - 26, mono(20, 600), OR, 255 * k, 0.28, 'c')
    text(c, sh['t1'], W / 2, H / 2 + 60, osw(190, 600), TXT, 'c', a=255 * k, shadow=(0, 6, 30, 200))
    k2 = e_out(prog(t, 0.6, 0.7))
    text(c, sh['t2'], W / 2, H / 2 + 150, osw(48, 500), OR, 'c', a=255 * k2)
    credit_line(c, 'CONTAINS MODIFIED COPERNICUS SENTINEL DATA 2025')

def sc_timeline(c, t, d, sh, X):
    dark_bg(c)
    ev = sh['events']; hi = sh.get('hi', 0)
    n = len(ev); x0, x1 = 220, W - 220; y = H / 2 + 40
    k = e_out(prog(t, 0, 0.8))
    tracked(c, sh.get('kicker', ''), x0, y - 230, mono(20, 600), OR, 255 * k, 0.24)
    c.drawLine(x0, y, x0 + (x1 - x0) * k, y, paint('#3C4958', 255, 'stroke', 3))
    for i, (dt, lab) in enumerate(ev):
        x = x0 + (x1 - x0) * (i / max(1, n - 1))
        kk = e_out(prog(t, 0.2 + i * 0.12, 0.4))
        on = i == hi; past = i < hi
        colr = OR if on else ('#AEB7C0' if past else '#56626F')
        c.drawCircle(x, y, (16 if on else 9) * kk, paint(colr, 255))
        if on:
            q = (t % 1.6) / 1.6; c.drawCircle(x, y, 16 + 30 * q, paint(OR, 200 * (1 - q), 'stroke', 2))
        text(c, dt, x, y - 50, osw(86 if on else 54, 600), colr, 'c', a=255 * kk)
        tracked(c, lab, x, y + 60, mono(19 if on else 16, 600), TXT if on else '#6E7A87', 255 * kk, 0.14, 'c')
    if hi > 0:
        xa = x0 + (x1 - x0) * ((hi - 1) / max(1, n - 1)); xb = x0 + (x1 - x0) * (hi / max(1, n - 1))
        u = e_io(prog(t, 0.2, 0.9))
        c.drawLine(xa, y, xa + (xb - xa) * u, y, paint(OR, 255, 'stroke', 4))
    vignette(c, 0.6)

def sc_bars(c, t, d, sh, X):
    dark_bg(c)
    rows = sh['rows']; mx = sh.get('maxv') or max(r[1] for r in rows)
    x0 = 170; maxw = 1250; y = H / 2 - len(rows) * 75 + 10
    tracked(c, sh.get('kicker', ''), x0, y - 70, mono(20, 600), CY, 255 * fade_in(t, 0.4), 0.2)
    text(c, sh.get('title', ''), x0 - 2, y - 14, osw(64, 600), TXT, 'l', a=255 * fade_in(t, 0.4))
    y += 70
    for i, (lab, v, vt, cc) in enumerate(rows):
        t0 = 0.4 + i * 0.55
        k = e_out(prog(t, t0, 0.9))
        a = 255 * clamp((t - t0) / 0.3)
        text(c, lab, x0, y, osw(42, 500), '#DDE3E8', 'l', a=a)
        bw = maxw * (0.5 if sh.get('sep') else v / mx) * k
        c.drawRect(skia.Rect.MakeXYWH(x0, y + 20, max(2, bw), 42), paint(col(cc), a))
        text(c, vt, x0 + bw + 20, y + 56, osw(44, 600), col(cc), 'l', a=a)
        y += 150
    vignette(c, 0.6)

def sc_check(c, t, d, sh, X):
    dark_bg(c)
    items = sh['items']; upto = sh.get('upto', len(items))
    x0 = 260; y = H / 2 - len(items) * 52 + 50
    tracked(c, sh.get('title', ''), x0, y - 80, mono(24, 600), OR, 255 * fade_in(t, 0.4), 0.22)
    for i, (lab, st, kind) in enumerate(items):
        if i >= upto: break
        prev = i < (sh.get('prev') if sh.get('prev') is not None else upto - 1)
        t0 = 0 if prev else 0.3 + (i - (upto - 1)) * 0.0
        k = 1.0 if prev else e_out(prog(t, 0.3, 0.5))
        a = 255 * k
        yy = y + i * 104
        c.drawRect(skia.Rect.MakeXYWH(x0, yy - 30, 30, 30), paint('#8592A0', a, 'stroke', 2))
        cc = {'yes': OR, 'no': RD, 'unk': '#9AA4AE'}[kind]
        if kind == 'yes':
            p = skia.Path(); p.moveTo(x0 + 6, yy - 15); p.lineTo(x0 + 13, yy - 7); p.lineTo(x0 + 26, yy - 25)
            c.drawPath(p, paint(cc, a, 'stroke', 4))
        elif kind == 'no':
            c.drawLine(x0 + 7, yy - 23, x0 + 23, yy - 7, paint(cc, a, 'stroke', 4)); c.drawLine(x0 + 23, yy - 23, x0 + 7, yy - 7, paint(cc, a, 'stroke', 4))
        else:
            c.drawLine(x0 + 8, yy - 15, x0 + 22, yy - 15, paint(cc, a, 'stroke', 4))
        text(c, lab, x0 + 60, yy, osw(54, 500), TXT, 'l', a=a)
        tracked(c, st, W - 260, yy - 6, mono(26, 600), cc, a, 0.16, 'r')
        c.drawLine(x0, yy + 30, W - 260, yy + 30, paint('#273240', a, 'stroke', 1.2))
    vignette(c, 0.6)

# ------------------------------------------------------------------ terrain
@functools.lru_cache(None)
def dem(name):
    a = np.load(f'{S}/assets/dem/{name}.npy')
    a = cv2.resize(a, (120, 90), interpolation=cv2.INTER_AREA)
    a = cv2.GaussianBlur(a, (0, 0), 0.8)
    return (a - a.min()) / (a.max() - a.min() + 1e-6)

def sc_terrain(c, t, d, sh, X):
    c.clear(C('#070B10'))
    dark_bg(c)
    z = dem(sh['name'])
    rows, cols = z.shape
    yaw = math.radians(-18 + 10 * t / d); pitch = math.radians(28)
    camd = 5.2; fl = 1500
    hscale = 0.55
    def proj(i, j, hz):
        x = (j / (cols - 1) - 0.5) * 4.0; y = (i / (rows - 1) - 0.5) * 3.0; zz = hz
        xr = x * math.cos(yaw) - y * math.sin(yaw); yr = x * math.sin(yaw) + y * math.cos(yaw)
        yc = yr * math.cos(pitch) - zz * math.sin(pitch); zc = yr * math.sin(pitch) + zz * math.cos(pitch)
        depth = camd + yc
        return W / 2 + xr * fl / depth, H * 0.52 - zc * fl / depth, depth
    k = e_out(prog(t, 0, 1.2))
    for i in range(0, rows, 2):
        pts = [proj(i, j, z[i, j] * hscale * k) for j in range(cols)]
        pth = skia.Path(); pth.moveTo(pts[0][0], pts[0][1]); [pth.lineTo(q[0], q[1]) for q in pts[1:]]
        dep = pts[cols // 2][2]
        a = clamp(1.25 - (dep - 3.5) / 3.5) * 200
        c.drawPath(pth, paint('#4FB3C9', a, 'stroke', 1.4))
    # tunnel under the ridge
    ci = rows // 2; js = [int(cols * f) for f in (0.22, 0.4, 0.6, 0.78)]
    tun = [proj(ci + (2 if n % 2 else -1), j, (z[ci, j] * hscale - 0.42) * k) for n, j in enumerate(js)]
    kt = e_io(prog(t, 0.9, 1.2))
    if kt > 0:
        pth = skia.Path(); pth.moveTo(tun[0][0], tun[0][1])
        for q in tun[1:]: pth.lineTo(q[0], q[1])
        pm = skia.PathMeasure(pth, False); L = pm.getLength(); seg = skia.Path(); pm.getSegment(0, L * kt, seg, True)
        c.drawPath(seg, paint('#BFEFFF', 120, 'stroke', 12, blur=8)); c.drawPath(seg, paint('#F2FBFF', 255, 'stroke', 4))
    if sh.get('shafts'):
        for n, j in enumerate([int(cols * 0.45), int(cols * 0.52)]):
            top = proj(ci, j, z[ci, j] * hscale * k + 0.05); bot = proj(ci, j, (z[ci, j] * hscale - 0.42) * k)
            ks = e_out(prog(t, 1.4 + n * 0.5, 0.8))
            c.drawLine(top[0], top[1], top[0] + (bot[0] - top[0]) * ks, top[1] + (bot[1] - top[1]) * ks, paint(OR, 255, 'stroke', 4))
            if ks >= 1:
                q = ((t - 2.2 - n * 0.5) % 1.4) / 1.4
                c.drawCircle(bot[0], bot[1], 6 + 34 * q, paint(OR, 230 * (1 - q), 'stroke', 3))
    tracked(c, sh.get('kicker', 'SCHEMATIC · NOT TO SCALE'), 60, 70, mono(16, 500), MUT, 200, 0.18)
    text(c, sh.get('label', ''), 60, H - 110, osw(64, 600), TXT, 'l', a=255 * fade_in(t - 0.3, 0.5))
    if sh.get('sub'): tracked(c, sh['sub'], 62, H - 68, mono(18, 500), '#A8B1BA', 255 * fade_in(t - 0.5, 0.5), 0.14)
    credit_line(c, 'TERRAIN · COPERNICUS DEM GLO-30 · RELIEF EXAGGERATED')
    vignette(c, 0.7)

# ------------------------------------------------------------------ bomb diagrams
def bomb_shape(c, x, y, L, Hh, a=255, cut=0.0):
    c.save(); c.translate(x, y)
    body = skia.Path()
    body.moveTo(-L / 2, -Hh / 2); body.lineTo(L / 2 - Hh * 0.9, -Hh / 2)
    body.quadTo(L / 2 + Hh * 0.1, -Hh / 2, L / 2, 0); body.quadTo(L / 2 + Hh * 0.1, Hh / 2, L / 2 - Hh * 0.9, Hh / 2)
    body.lineTo(-L / 2, Hh / 2); body.close()
    p = skia.Paint(AntiAlias=True)
    if cut > 0:
        p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -Hh / 2), skia.Point(0, Hh / 2)], [C('#3A3F45', a), C('#24282C', a)]))
    else:
        p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -Hh / 2), skia.Point(0, Hh / 2)], [C('#C9CCC4', a), C('#8E918B', a), C('#5E615D', a)], [0, 0.45, 1]))
    c.drawPath(body, p)
    # fins
    for sgn in (-1, 1):
        f = skia.Path(); f.moveTo(-L / 2 + Hh * 0.2, sgn * Hh / 2); f.lineTo(-L / 2 - Hh * 0.4, sgn * Hh * 1.25); f.lineTo(-L / 2 - Hh * 0.05, sgn * Hh * 1.25); f.lineTo(-L / 2 + Hh * 0.9, sgn * Hh / 2); f.close()
        c.drawPath(f, paint('#7F837E' if cut == 0 else '#2E3338', a))
    if cut == 0:
        c.drawRect(skia.Rect.MakeXYWH(L * 0.05, -Hh / 2, Hh * 0.28, Hh), paint('#D7A12F', a))
    else:
        c.drawPath(body, paint('#8C949C', a, 'stroke', 3))
        c.drawRect(skia.Rect.MakeXYWH(-L * 0.18, -Hh * 0.18, L * 0.42 * cut, Hh * 0.36), paint('#F2C35C', a))
        c.drawRect(skia.Rect.MakeXYWH(-L * 0.18, -Hh * 0.18, L * 0.42 * cut, Hh * 0.36), paint('#F2C35C', a * 0.5, blur=10))
    c.restore()

def sc_bomb(c, t, d, sh, X):
    dark_bg(c)
    kind = sh['kind']
    k = e_out(prog(t, 0, 0.9))
    L, Hh = 1050, 120
    bx = W / 2 + (1 - k) * 700
    tracked(c, 'GBU-57A/B · MASSIVE ORDNANCE PENETRATOR', 80, 110, mono(18, 600), CY, 255 * fade_in(t, 0.4), 0.18)
    text(c, 'GBU-57', 78, 90, osw(60, 600), TXT, 'l', a=255 * fade_in(t, 0.4))
    if kind == 'xsection':
        bomb_shape(c, bx, H / 2, L, Hh, 255, cut=e_out(prog(t, 0.6, 1.0)))
        ka = fade_in(t - 1.2, 0.5)
        c.drawLine(W / 2 - 300, H / 2 - Hh / 2, W / 2 - 360, H / 2 - 170, paint(TXT, 200 * ka, 'stroke', 2))
        tracked(c, 'HARDENED STEEL CASING', W / 2 - 360, H / 2 - 185, mono(18, 600), TXT, 255 * ka, 0.14, 'c')
        c.drawLine(W / 2 + 60, H / 2 + 20, W / 2 + 160, H / 2 + 170, paint(OR, 220 * ka, 'stroke', 2))
        tracked(c, 'EXPLOSIVE FILL · ≈5,300 LB', W / 2 + 160, H / 2 + 200, mono(18, 600), OR, 255 * ka, 0.14, 'c')
        text(c, 'BUILT TO GO OFF INSIDE', W / 2, H - 140, osw(44, 600), OR, 'c', a=255 * fade_in(t - 1.8, 0.5))
    else:
        bomb_shape(c, bx, H / 2, L, Hh, 255)
        if kind == 'weight':
            stat_k = e_out(prog(t, 0.3, 1.2))
            text(c, f'{30000 * stat_k:,.0f} LB', W / 2, H / 2 + 230, osw(110, 600), OR, 'c', a=255 * fade_in(t - 0.2, 0.3))
            tracked(c, '≈ 13,600 KG · ABOUT 6.2 M LONG', W / 2, H / 2 + 275, mono(18, 500), '#8592A0', 255 * fade_in(t - 0.6, 0.4), 0.16, 'c')
        else:
            tracked(c, 'FIRST COMBAT USE · 22 JUNE 2025', W / 2, H / 2 + 200, mono(20, 600), '#A7B1BB', 255 * fade_in(t - 0.8, 0.5), 0.16, 'c')
    vignette(c, 0.6)

# ------------------------------------------------------------------ icon grids
def icon_glyph(c, kind, x, y, s, colr, a):
    if kind == 'bomb':
        c.save(); c.translate(x, y); c.rotate(90); bomb_shape(c, 0, 0, s * 2.2, s * 0.5, a); c.restore()
        c.drawRect(skia.Rect.MakeXYWH(x - s * 0.25, y - s * 1.1, s * 0.5, s * 2.0), paint(colr, a * 0.0))
        c.drawCircle(x, y + s * 1.25, s * 0.18, paint(colr, a))
    elif kind == 'core':
        c.drawCircle(x, y, s * 0.62, paint(colr, a * 0.25, blur=10)); c.drawCircle(x, y, s * 0.5, paint(colr, a))
        c.drawCircle(x - s * 0.15, y - s * 0.15, s * 0.16, paint('#FFF1D6', a * 0.8))

PIECE_LABELS = ['MATERIAL', 'MACHINES', 'KNOWLEDGE']
def piece_glyph(c, i, x, y, s, colr, a, t):
    if i == 0:
        c.drawCircle(x, y, s * 0.55, paint(colr, a, 'stroke', 5))
        for j in range(3):
            c.save(); c.translate(x, y); c.rotate(j * 60 + t * 20); c.drawOval(skia.Rect.MakeXYWH(-s * 0.9, -s * 0.32, s * 1.8, s * 0.64), paint(colr, a, 'stroke', 3)); c.restore()
        c.drawCircle(x, y, s * 0.14, paint(colr, a))
    elif i == 1:
        for j in range(3):
            xx = x + (j - 1) * s * 0.55
            c.drawRoundRect(skia.Rect.MakeXYWH(xx - s * 0.18, y - s * 0.75, s * 0.36, s * 1.5), 10, 10, paint(colr, a, 'stroke', 4))
            ph = (t * 3 + j) % 1
            c.drawLine(xx - s * 0.16, y - s * 0.7 + ph * s * 1.4, xx + s * 0.16, y - s * 0.7 + ph * s * 1.4, paint(colr, a * 0.7, 'stroke', 3))
    else:
        p = skia.Path(); p.addCircle(x, y - s * 0.25, s * 0.42)
        c.drawPath(p, paint(colr, a, 'stroke', 5))
        c.drawArc(skia.Rect.MakeXYWH(x - s * 0.75, y + s * 0.25, s * 1.5, s * 1.1), 180, 180, False, paint(colr, a, 'stroke', 5))
        for j in range(5):
            ang = t * 2 + j * 1.25
            c.drawCircle(x + math.cos(ang) * s * 0.2, y - s * 0.25 + math.sin(ang) * s * 0.2, 4, paint(colr, a))

def sc_icons(c, t, d, sh, X):
    dark_bg(c)
    n = sh['n']; kind = sh['kind']
    if kind == 'pieces':
        hi = sh.get('hi')
        for i in range(3):
            x = W / 2 + (i - 1) * 420; y = H / 2 - 60
            k = e_out(prog(t, 0.1 + i * 0.25, 0.5))
            on = hi is None or hi == i
            colr = OR if (hi == i) else ('#C9D1D8' if on else '#3E4955')
            piece_glyph(c, i, x, y, 95 * (1.12 if hi == i else 1.0), colr, 255 * k, t)
            tracked(c, PIECE_LABELS[i], x, y + 170, mono(22, 600), colr, 255 * k, 0.2, 'c')
        text(c, sh.get('label', ''), W / 2, 170, osw(64, 600), TXT, 'c', a=255 * fade_in(t, 0.4))
        if sh.get('sub'): tracked(c, sh['sub'], W / 2, H - 150, mono(19, 500), '#8592A0', 255 * fade_in(t - 0.4, 0.4), 0.16, 'c')
    else:
        split = sh.get('split', n)
        cols_ = min(n, 7) if kind == 'bomb' else min(n, 5)
        rows_ = math.ceil(n / cols_)
        sp = 150 if kind == 'bomb' else 170
        for i in range(n):
            r, cc = divmod(i, cols_)
            x = W / 2 + (cc - (cols_ - 1) / 2) * sp; y = H / 2 - 80 + (r - (rows_ - 1) / 2) * (200 if kind == 'bomb' else 160)
            k = e_out(prog(t, 0.2 + i * 0.12, 0.35))
            colr = OR if i < split else CY
            if kind == 'bomb':
                c.save(); c.translate(x, y); c.scale(k, k)
                pth = skia.Path(); pth.addRoundRect(skia.Rect.MakeXYWH(-16, -48, 32, 80), 16, 16); c.drawPath(pth, paint(colr, 255))
                c.drawRect(skia.Rect.MakeXYWH(-16, 0, 32, 8), paint('#0F1620', 200))
                c.drawRect(skia.Rect.MakeXYWH(-24, 32, 48, 10), paint(colr, 255))
                c.restore()
            else:
                icon_glyph(c, kind, x, y, 60 * k, colr, 255)
        text(c, sh.get('label', ''), W / 2, H - 200, osw(60, 600), OR, 'c', a=255 * fade_in(t - 0.5, 0.4))
        if sh.get('sub'): tracked(c, sh['sub'], W / 2, H - 150, mono(19, 500), '#8592A0', 255 * fade_in(t - 0.7, 0.4), 0.16, 'c')
    vignette(c, 0.6)

# ------------------------------------------------------------------ people
COUNTRY = {'trump': 'UNITED STATES', 'vance': 'UNITED STATES', 'eisenkot': 'ISRAEL', 'khamenei': 'IRAN', 'mojtaba': 'IRAN', 'pezeshkian': 'IRAN',
           'araghchi': 'IRAN', 'rezaei': 'IRAN', 'grossi': 'IAEA · UNITED NATIONS', 'generic_scientist': 'IRAN'}
def initials(nm):
    ws = [w for w in nm.replace('.', ' ').split() if w.isalpha()]
    return (ws[0][0] + ws[-1][0]) if len(ws) > 1 else ws[0][:2]

def sc_photo(c, t, d, sh, X):
    dark_bg(c)
    k = e_out(prog(t, 0.05, 0.6))
    pw, ph = 520, 660
    px, py = 230, (H - ph) / 2
    c.save(); c.translate(px + pw / 2, py + ph / 2 + (1 - k) * 30); sc_ = 1 + 0.025 * t / d; c.scale(sc_, sc_); c.rotate(-1.4)
    c.drawRect(skia.Rect.MakeXYWH(-pw / 2 + 8, -ph / 2 + 24, pw, ph), paint('#000000', 170, blur=26))
    pp = skia.Paint(AntiAlias=True)
    pp.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -ph / 2), skia.Point(0, ph / 2)], [C('#EDE5D2', int(255 * k)), C('#E2D7BF', int(255 * k))]))
    c.drawRect(skia.Rect.MakeXYWH(-pw / 2, -ph / 2, pw, ph), pp)
    c.drawRect(skia.Rect.MakeXYWH(-pw / 2, -ph / 2, pw, 10), paint('#B23A2E', 255 * k))
    tracked(c, 'SUBJECT FILE', -pw / 2 + 34, -ph / 2 + 58, mono(18, 700), '#5C554B', 255 * k, 0.26)
    tracked(c, sh.get('kicker', 'PROFILE').upper(), pw / 2 - 34, -ph / 2 + 58, mono(16, 500), '#7A7266', 255 * k, 0.2, 'r')
    c.drawLine(-pw / 2 + 34, -ph / 2 + 80, pw / 2 - 34, -ph / 2 + 80, paint('#9C9486', 255 * k, 'stroke', 1.4))
    cy_ = -40
    c.drawCircle(0, cy_, 150, paint('#2B2722', 235 * k, 'stroke', 3))
    c.drawCircle(0, cy_, 138, paint('#2B2722', 120 * k, 'stroke', 1))
    q = (t * 0.25) % 1
    c.drawArc(skia.Rect.MakeXYWH(-165, cy_ - 165, 330, 330), q * 360, 40, False, paint('#B23A2E', 220 * k, 'stroke', 3))
    text_mid(c, initials(sh['name']), 0, cy_, osw(150, 600), '#2B2722', 'c', a=255 * k)
    tracked(c, COUNTRY.get(sh['key'], ''), 0, ph / 2 - 120, mono(20, 700), '#B23A2E', 255 * k, 0.26, 'c')
    for j in range(3):
        c.drawLine(-pw / 2 + 34, ph / 2 - 80 + j * 18, -pw / 2 + 34 + (pw - 68) * (0.9 - j * 0.25), ph / 2 - 80 + j * 18, paint('#A79F91', 200 * k, 'stroke', 6))
    c.restore()
    kx = e_out(prog(t, 0.35, 0.6))
    nx = px + pw + 130
    tracked(c, 'PROFILE', nx, H / 2 - 100, mono(20, 600), OR, 255 * kx, 0.26)
    nm = sh['name']; f = osw(92 if len(nm) < 16 else 78, 600)
    lines = wrap(nm, f, W - nx - 90)
    for i, l in enumerate(lines):
        text(c, l, nx - 4 + (1 - kx) * 30, H / 2 + i * f.getSize() * 1.05, f, TXT, 'l', a=255 * kx, shadow=(0, 4, 16, 160))
    for i, l in enumerate(wrap(sh.get('role', ''), mono(20, 500), W - nx - 140)):
        tracked(c, l, nx, H / 2 + 60 + (len(lines) - 1) * f.getSize() + i * 32, mono(20, 500), '#A9B3BC', 255 * fade_in(t - 0.6, 0.5), 0.14)
    vignette(c, 0.7)

PHOTO_CREDITS = {}
_GRAY = {}
def gray_img(path):
    if path in _GRAY: return _GRAY[path]
    fn = f'{CACHE}/gray_{os.path.basename(path)}.png'
    if not os.path.exists(fn):
        im = cv2.imread(path, cv2.IMREAD_COLOR).astype(np.float32) / 255
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)[..., None]
        tone = np.concatenate([g * 0.92, g * 0.97, g * 1.0], axis=2)  # BGR, slightly warm
        out = 0.82 * tone + 0.18 * im
        cv2.imwrite(fn, np.clip(out * 255, 0, 255).astype(np.uint8))
    _GRAY[path] = load_img(fn); return _GRAY[path]

def sc_roster(c, t, d, sh, X):
    dark_bg(c)
    rows = sh['rows']
    y0r = H / 2 - len(rows) * 80 + 60
    tracked(c, sh.get('title', ''), 220, y0r - 100, mono(24, 600), RD, 255 * fade_in(t, 0.4), 0.24)
    for i, (nm, role) in enumerate(rows):
        y = y0r + i * 160
        t0 = 0.3 + i * 0.7
        k = e_out(prog(t, t0, 0.5)); a = 255 * k
        text(c, nm, 220, y, osw(84, 600), TXT, 'l', a=a)
        tracked(c, role, 224, y + 44, mono(20, 500), '#8D99A6', a, 0.16)
        ks = e_io(prog(t, t0 + 0.6, 0.5))
        wn = osw(84, 600).measureText(nm)
        c.drawLine(214, y - 30, 214 + (wn + 14) * ks, y - 30, paint(RD, 230, 'stroke', 7))
    vignette(c, 0.6)

def sc_doc(c, t, d, sh, X):
    dark_bg(c)
    k = e_out(prog(t, 0, 0.5))
    cw, chh = 1150, 220 + 86 * len(sh['lines'])
    c.save(); c.translate(W / 2, H / 2 + (1 - k) * 40); s_ = 1.0 + 0.03 * t / d; c.scale(s_, s_); c.rotate(0.8); c.translate(-cw / 2, -chh / 2)
    c.drawRect(skia.Rect.MakeXYWH(8, 26, cw, chh), paint('#000000', 160, blur=26))
    c.drawRect(skia.Rect.MakeWH(cw, chh), paint('#EEE7D6', 255 * k))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, cw, 12), paint('#B23A2E', 255 * k))
    text(c, sh['title'], 60, 92, osw(46, 600), '#24211D', 'l', a=255 * k)
    tracked(c, sh.get('sub', ''), 62, 128, mono(16, 500), '#6C655B', 255 * k, 0.14)
    c.drawLine(60, 150, cw - 60, 150, paint('#9C9486', 255 * k, 'stroke', 1.5))
    f = font('typew', 38)
    for i, l in enumerate(sh['lines']):
        y = 220 + i * 86
        t0 = 0.4 + i * 0.45
        shown, _ = typewriter(l, t, t0, len(l) * 0.03)
        if i == sh.get('hl'):
            kh = e_io(prog(t, t0 + len(l) * 0.03 + 0.2, 0.6))
            c.drawRect(skia.Rect.MakeXYWH(56, y - 38, (f.measureText(l) + 12) * kh, 52), paint('#F4D35E', 200))
        text(c, shown, 62, y, f, '#2A2622', 'l')
    c.restore()
    if sh.get('stamp'):
        stamp(c, sh['stamp'], W / 2 + 360, H / 2 + chh / 2 - 60, t, max(1.6, d * 0.55), size=64, color=RD, rot=-10)
    vignette(c, 0.6)

def sc_docfile(c, t, d, sh, X):
    dark_bg(c)
    k = e_out(prog(t, 0, 0.6))
    fw, fh = 1100, 640
    c.save(); c.translate(W / 2, H / 2 + (1 - k) * 50); c.rotate(-1.0); c.translate(-fw / 2, -fh / 2)
    c.drawRect(skia.Rect.MakeXYWH(10, 30, fw, fh), paint('#000000', 170, blur=30))
    tab = skia.Path(); tab.moveTo(0, 40); tab.lineTo(0, -10); tab.lineTo(330, -10); tab.lineTo(370, 40); tab.close()
    c.drawPath(tab, paint('#C9A86A', 255 * k))
    c.drawRect(skia.Rect.MakeXYWH(0, 30, fw, fh - 30), paint('#D8B97C', 255 * k))
    tracked(c, sh['title'], 30, 24, mono(20, 700), '#4A3A1F', 255 * k, 0.26)
    tracked(c, sh.get('sub', ''), fw - 40, 80, mono(18, 600), '#5C4927', 255 * k, 0.2, 'r')
    for i, l in enumerate(sh.get('lines', [])):
        kk = e_out(prog(t, 0.6 + i * 0.5, 0.4))
        y = 220 + i * 120
        tracked(c, f'0{i + 1}', 80, y, mono(26, 700), '#8A3B22', 255 * kk, 0.1)
        text(c, l, 170, y + 4, osw(64, 600), '#2E2516', 'l', a=255 * kk)
    c.restore()
    vignette(c, 0.6)

def sc_night(c, t, d, sh, X):
    lin_bg(c, '#0B1024', '#2E2236')
    rng = np.random.default_rng(5)
    for i in range(160):
        x, y = rng.uniform(0, W), rng.uniform(0, H * 0.6)
        tw = 0.6 + 0.4 * math.sin(t * 2 + i)
        c.drawCircle(x, y, rng.uniform(0.6, 1.6), paint('#FFFFFF', 140 * tw))
    p = skia.Path(); p.moveTo(0, H)
    for x in np.linspace(0, W, 60):
        y = H * 0.70 - 70 * math.sin(x / 380 + 0.6) - 35 * math.sin(x / 140 + 2) - 20 * math.sin(x / 60)
        p.lineTo(x + t * 4, y)
    p.lineTo(W, H); p.close()
    c.drawPath(p, paint('#06070B'))
    if sh.get('tag'): tag_box(c, sh['tag'], t, '#8592A0')
    k = e_out(prog(t, 0.2, 0.8))
    text(c, sh['text'], 72, H - 120, osw(84, 600), '#D9DEE3', 'l', a=255 * k, shadow=(0, 4, 18, 200))
    grain(c, t, 1.0)

def sc_toon(c, t, d, sh, X):
    dark_bg(c)
    tracked(c, 'HOW ENRICHMENT WORKS · SCHEMATIC', 80, 90, mono(18, 600), CY, 255 * fade_in(t, 0.4), 0.18)
    n = 8; x0 = 260; sp = (W - 520) / (n - 1)
    for i in range(n):
        x = x0 + i * sp; y = H / 2 - 40
        k = e_out(prog(t, 0.1 + i * 0.08, 0.4))
        c.drawRoundRect(skia.Rect.MakeXYWH(x - 34, y - 170 * k, 68, 340 * k), 30, 30, paint('#C9D1D8', 255, 'stroke', 3))
        for j in range(4):
            ph = ((t * 2.5 + j / 4 + i * 0.13) % 1)
            yy = y - 150 + ph * 300
            if k > 0.95: c.drawLine(x - 28, yy, x + 28, yy - 18, paint('#5CC6DA', 150, 'stroke', 2))
        if i < n - 1:
            c.drawLine(x + 40, y + 120, x + sp - 40, y + 120, paint('#56626F', 255 * k, 'stroke', 2))
    # atoms flowing
    rng = np.random.default_rng(2)
    for j in range(60):
        u = (t * 0.12 + j / 60) % 1
        x = 140 + u * (W - 280); y = H / 2 + 220 + rng.uniform(-30, 30)
        is235 = j % 9 == 0
        frac = u  # share of U-235 grows along the cascade
        colr = OR if (is235 or rng.uniform() < frac * 0.6) else '#7D8A99'
        c.drawCircle(x, y, 7 if colr == OR else 6, paint(colr, 230))
    tracked(c, 'U-238', 140, H / 2 + 300, mono(20, 600), '#9AA4AE', 255, 0.16)
    tracked(c, 'U-235 ↑', W - 140, H / 2 + 300, mono(20, 600), OR, 255, 0.16, 'r')
    text(c, 'CASCADE', W / 2, H - 70, osw(44, 600), TXT, 'c', a=255 * fade_in(t - 0.5, 0.5))
    vignette(c, 0.6)

def sc_endcard(c, t, d, sh, X):
    dark_bg(c)
    k = e_out(prog(t, 0.1, 0.7))
    tracked(c, 'END OF SPECIAL FILE', W / 2, 200, mono(22, 600), OR, 255 * k, 0.3, 'c')
    c.drawRect(skia.Rect.MakeXYWH(420, 330, 620, 350), paint('#3A4654', 255 * k, 'stroke', 2))
    tracked(c, 'NEXT FILE · COMING SOON', 440, 310, mono(16, 600), MUT, 255 * k, 0.2)
    text(c, 'DESTROYED?', 730, 520, osw(70, 600), '#C9D1D8', 'c', a=200 * k)
    cx, cy = 1370, 505
    kk = e_out(prog(t, 0.6, 0.8))
    c.drawArc(skia.Rect.MakeXYWH(cx - 110, cy - 110, 220, 220), -90, 360 * kk, False, paint(OR, 255, 'stroke', 4))
    tracked(c, 'SUBSCRIBE', cx, cy + 170, mono(20, 700), TXT, 255 * kk, 0.24, 'c')
    pt = skia.Path(); pt.moveTo(cx - 26, cy - 40); pt.lineTo(cx + 44, cy); pt.lineTo(cx - 26, cy + 40); pt.close()
    c.drawPath(pt, paint(OR, 255 * kk))
    tracked(c, 'MUSIC · KEVIN MACLEOD (INCOMPETECH.COM) · CC BY 4.0', W / 2, H - 120, mono(15, 500), '#6E7A87', 220 * fade_in(t - 1, 0.6), 0.14, 'c')
    tracked(c, 'MAPS · NATURAL EARTH  ·  IMAGERY · CONTAINS MODIFIED COPERNICUS SENTINEL DATA', W / 2, H - 90, mono(15, 500), '#6E7A87', 220 * fade_in(t - 1, 0.6), 0.14, 'c')
    vignette(c, 0.6)

SCENES = {k[3:]: v for k, v in dict(globals()).items() if k.startswith('sc_')}
