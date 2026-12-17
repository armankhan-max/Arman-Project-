import math, os, json, functools
import numpy as np, cv2, skia
from core import *

A = f'{WK}/assets'


def P(name):
    """resolve an asset short name to a path"""
    if name.startswith('/'): return name
    for d in ('img', 'mk', 'pre'):
        for ext in ('', '.jpg', '.png', '.jpeg', '.mp4'):
            p = f'{A}/{d}/{name}{ext}'
            if os.path.exists(p): return p
    raise FileNotFoundError(name)


def is_vid(name):
    return P(name).endswith('.mp4')


# ------------------------------------------------------------- base layers
def base(sh, u, lt):
    """full-frame background picture for a shot (image or video)"""
    src = sh['src']; g = sh.get('g', 'none')
    if is_vid(src):
        return vid_frame(P(src), sh.get('off', 0) + lt, u, sh.get('zoom', (1.0, 1.1)), g, sh.get('speed', 1.0))
    if sh.get('frame'):
        return framed(sh, u)
    img = load(P(src), g, sh.get('crop'))
    return kb(img, u, sh.get('mv', 'in'), sh.get('focus'))


def framed(sh, u):
    """photo print on a blurred copy of itself (for portraits / odd shapes)"""
    src = P(sh['src']); g = sh.get('g', 'none')
    bg = blurbg(src, g, sh.get('crop'), 0.42)
    ih, iw = bg.shape[:2]
    out = kb(bg, u, 'still')
    img = load(src, g, sh.get('crop'), maxw=2000)
    ih, iw = img.shape[:2]
    maxh, maxw = H * 0.80, W * 0.70
    s = min(maxh / ih, maxw / iw) * (0.96 + 0.06 * e_sine(u))
    w, h = int(iw * s), int(ih * s)
    cx = W / 2 + sh.get('dx', 0) + (u - .5) * sh.get('drift', 30)
    cy = H / 2 + sh.get('dy', 0)
    rgba = np.ascontiguousarray(np.dstack([out, np.full((H, W), 255, np.uint8)]))
    surf = skia.Surface(rgba, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    sk = skia.Image.fromarray(np.ascontiguousarray(np.dstack([img, np.full(img.shape[:2], 255, np.uint8)])), colorType=skia.kRGBA_8888_ColorType)
    with surf as c:
        c.save(); c.translate(cx, cy); c.rotate(sh.get('rot', 0))
        bd = 14
        c.drawRect(skia.Rect.MakeXYWH(-w / 2 - bd + 8, -h / 2 - bd + 18, w + 2 * bd, h + 2 * bd), paint('#000000', 150, blur=22))
        c.drawRect(skia.Rect.MakeXYWH(-w / 2 - bd, -h / 2 - bd, w + 2 * bd, h + 2 * bd), paint('#EFE8DA'))
        c.drawImageRect(sk, skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), skia.SamplingOptions(skia.FilterMode.kLinear))
        c.restore()
    return rgba[..., :3]


# ------------------------------------------------------------- overlays (drawn with skia over base)
def glyph_reveal(c, s, x, y, f, color, lt, t0, stag=0.045, dur=0.55, rise=34, align='c', grad=None, shadow=True, spacing=0):
    """per-character staggered fade + rise (kinetic type)"""
    full = f.measureText(s) if not spacing else sum(f.measureText(ch) + spacing for ch in s) - spacing
    x0 = x - full / 2 if align == 'c' else (x - full if align == 'r' else x)
    xx = x0
    for i, ch in enumerate(s):
        k = e_out(prog(lt, t0 + i * stag, dur))
        if spacing:
            cx = xx; xx += f.measureText(ch) + spacing
        else:
            cx = x0 + f.measureText(s[:i])
        if k <= 0 or ch == ' ': continue
        text(c, ch, cx, y + (1 - k) * rise, f, color, 'l', a=255 * k, shadow=shadow, grad=grad)
    return full


def word_reveal(c, s, x, y, f, color, lt, t0, stag=0.07, dur=0.5, rise=14, align='c', shadow=True):
    words = s.split(' ')
    full = f.measureText(s)
    x0 = x - full / 2 if align == 'c' else (x - full if align == 'r' else x)
    pos = 0
    for i, w_ in enumerate(words):
        k = e_out(prog(lt, t0 + i * stag, dur))
        cx = x0 + f.measureText(' '.join(words[:i]) + (' ' if i else ''))
        if k > 0: text(c, w_, cx, y + (1 - k) * rise, f, color, 'l', a=255 * k, shadow=shadow)
    return full


def radial_dim(c, cx, cy, r, a):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial((cx, cy), r, [C('#000000', a), C('#000000', a * 0.35)]))
    c.drawRect(skia.Rect.MakeWH(W, H), p)


def motes(c, lt, n=22, seed=1, a=1.0):
    """slow drifting gold dust / bokeh"""
    rng = np.random.default_rng(seed)
    for i in range(n):
        x0, y0 = rng.uniform(0, W), rng.uniform(0, H)
        sp, r, ph = rng.uniform(12, 40), rng.uniform(2, 7), rng.uniform(0, 6.28)
        x = (x0 + math.sin(lt * 0.6 + ph) * 30) % W
        y = (y0 - lt * sp) % H
        al = (0.35 + 0.65 * (0.5 + 0.5 * math.sin(lt * 1.3 + ph))) * 120 * a
        c.drawCircle(x, y, r, paint(GOLD2, al, blur=r * 0.9))


def ov_number(c, sh, lt, dur):
    """big number + caption centred, kinetic per-glyph reveal, gold rule, drifting motes"""
    y = H / 2 + sh.get('dy', 0)
    k0 = e_out(prog(lt, 0.0, 0.5))
    radial_dim(c, W / 2, y - 40, 1100, 150 * k0)
    motes(c, lt, a=k0)
    num = sh['num']
    if sh.get('count'):
        k = e_out(prog(lt, 0.15, min(1.6, dur * 0.45)))
        pre, val, suf = sh['count']
        v = val * k
        num = pre + (f'{v:,.0f}' if val >= 100 else (f'{v:.1f}' if val != int(val) else f'{v:.0f}')) + suf
    f = font('play', sh.get('size', 190), 800)
    gold = sh.get('gold')
    sc = 1.06 - 0.06 * e_out(prog(lt, 0.1, 1.2))
    c.save(); c.translate(W / 2, y); c.scale(sc, sc)
    # soft glow behind the figure
    kg = e_out(prog(lt, 0.3, 0.8))
    if kg > 0:
        gp = paint(GOLD if gold else '#FFFFFF', 60 * kg, blur=f.getSize() * 0.22)
        c.drawString(num, -f.measureText(num) / 2, 0, f, gp)
    if sh.get('count'):
        a = e_out(prog(lt, 0.1, 0.5)) * 255
        text(c, num, 0, 0, f, GOLD2 if gold else WHITE, a=a, grad=(GOLD2, GOLD) if gold else None)
        tw = f.measureText(num)
    else:
        tw = glyph_reveal(c, num, 0, 0, f, GOLD2 if gold else WHITE, lt, 0.12, stag=0.06, dur=0.6, rise=40,
                          grad=(GOLD2, GOLD) if gold else None)
    c.restore()
    # gold rule drawing out from centre
    kr = e_io(prog(lt, 0.45, 0.8))
    half = (tw * sc / 2 + 40) * kr
    ry = y + 34
    c.drawLine(W / 2 - half, ry, W / 2 + half, ry, paint(GOLD, 230, stroke=2.5))
    if kr > 0:
        c.drawCircle(W / 2 - half, ry, 4, paint(GOLD2, 255 * kr)); c.drawCircle(W / 2 + half, ry, 4, paint(GOLD2, 255 * kr))
    if sh.get('cap'):
        fc = font('gar', 46, 500)
        lines = wrap(sh['cap'], fc, 1100)
        for i, l in enumerate(lines):
            word_reveal(c, l, W / 2, y + 96 + i * 54, fc, '#F2ECE0', lt, 0.7 + i * 0.25)


def ov_chapter(c, sh, lt, dur):
    """gold ellipse ring around chapter title + crossing gold lines"""
    c.drawRect(skia.Rect.MakeWH(W, H), paint('#000000', 120))
    f = font('sans', 62, 600)
    tw = f.measureText(sh['title'])
    rx, ry = tw / 2 + 70, 62
    cx, cy = W / 2, H / 2
    k = e_io(prog(lt, 0.1, 1.1))
    # ring
    p = paint(GOLD, 255 * min(1, k * 3), stroke=4)
    path = skia.Path(); path.addOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry))
    meas = skia.PathMeasure(path, False); L = meas.getLength()
    seg = skia.Path(); meas.getSegment(0, L * k, seg, True)
    c.drawPath(seg, paint('#000000', 120, stroke=8, blur=6)); c.drawPath(seg, p)
    p2 = paint(GOLD, 200 * k, stroke=3)
    path2 = skia.Path(); path2.addOval(skia.Rect.MakeLTRB(cx - rx - 14, cy - ry + 8, cx + rx + 10, cy + ry - 6))
    m2 = skia.PathMeasure(path2, False); L2 = m2.getLength(); s2 = skia.Path(); m2.getSegment(L2 * 0.45, L2 * (0.45 + 0.5 * k), s2, True)
    c.drawPath(s2, p2)
    # crossing lines from corners
    kk = e_out(prog(lt, 0.0, 1.2))
    for (x0, y0, x1, y1) in ((-40, 40, 380, 330), (W + 40, H - 40, W - 380, H - 330), (W - 120, -20, W - 300, 220), (120, H + 20, 300, H - 220)):
        c.drawLine(x0, y0, x0 + (x1 - x0) * kk, y0 + (y1 - y0) * kk, paint(GOLD, 230, stroke=3))
    a = e_out(prog(lt, 0.35, 0.7)) * 255
    motes(c, lt, n=26, seed=7, a=a / 255)
    glyph_reveal(c, sh['title'], cx, cy + 22, f, WHITE, lt, 0.35, stag=0.03, dur=0.5, rise=22)
    # light glint sweeping across the title
    g = prog(lt, 1.3, 0.9)
    if 0 < g < 1:
        gx = cx - tw / 2 - 200 + (tw + 400) * g
        gp = skia.Paint(AntiAlias=True)
        gp.setShader(skia.GradientShader.MakeLinear([(gx - 90, 0), (gx + 90, 0)], [C('#FFF6DA', 0), C('#FFF6DA', 230), C('#FFF6DA', 0)]))
        c.drawString(sh['title'], cx - tw / 2, cy + 22, f, gp)
    if sh.get('num'):
        fn = font('cinzel', 30, 700)
        text(c, sh['num'], cx, cy - ry - 34, fn, GOLD2, a=a, spacing=6)


def ov_date(c, sh, lt, dur):
    """'January 1 / 1849' bottom-left: gold bar grows, glyphs rise, subtitle slides"""
    k = e_out(prog(lt, 0.15, 0.7))
    y = H - 150
    x = 132
    sh_ = skia.Rect.MakeXYWH(0, H - 360, 1200, 360)
    p = paint('#000000', 1); p.setShader(skia.GradientShader.MakeLinear([(0, H - 360), (0, H)], [C('#000000', 0), C('#000000', int(170 * k))]))
    c.drawRect(sh_, p)
    kb_ = e_out(prog(lt, 0.15, 0.6))
    c.drawRect(skia.Rect.MakeXYWH(104, y + 66 - 150 * kb_, 5, 150 * kb_), paint(GOLD, 240))
    f1 = font('gar', 92, 600); f2 = font('gar', 46, 500)
    glyph_reveal(c, sh['d1'], x, y, f1, WHITE, lt, 0.3, stag=0.035, dur=0.5, rise=26, align='l')
    if sh.get('d2'):
        k2 = e_out(prog(lt, 0.75, 0.7))
        text(c, sh['d2'], x + 4 - 40 * (1 - k2), y + 58, f2, GOLD2, 'l', a=255 * k2)


def ov_label(c, sh, lt, dur):
    """callout tag with a leader line pointing to a spot (reference: '6666 BRAND')"""
    px, py = sh.get('pt', (W * 0.5, H * 0.55))
    lx, ly = sh.get('pos', (px + 260, py - 170))
    k = e_out(prog(lt, 0.25, 0.5))
    a = e_out(prog(lt, 0.5, 0.4)) * 255
    c.drawCircle(px, py, 9 * k, paint(WHITE, 255 * k))
    c.drawCircle(px, py, 18 * k, paint(WHITE, 90 * k, stroke=3))
    pu = (lt * 0.8) % 1.0
    if k >= 1: c.drawCircle(px, py, 18 + 46 * pu, paint(WHITE, 160 * (1 - pu), stroke=2.5))
    mx, my = px + (lx - px) * k, py + (ly - py) * k
    c.drawLine(px, py, mx, my, paint(WHITE, 240, stroke=3))
    f = font('sans', 34, 700)
    tw = f.measureText(sh['label'])
    bx = lx - 14 if lx >= px else lx - tw - 22
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(bx, ly - 30, tw + 36, 58), 8, 8)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(bx + 3, ly - 25, tw + 36, 58), 8, 8), paint('#000000', a * 0.5, blur=8))
    c.drawRRect(r, paint('#F4EFE6', a))
    text(c, sh['label'], bx + 18, ly + 12, f, '#16120E', 'l', a=a, shadow=False)


def ov_caption(c, sh, lt, dur):
    """lower-left place caption in serif with a gold rule that draws in"""
    fade = (1 - prog(lt, dur - 0.4, 0.4))
    k = e_out(prog(lt, 0.3, 0.6)) * fade
    f = font('gar', 44, 500)
    p = paint('#000000', 1)
    p.setShader(skia.GradientShader.MakeLinear([(0, H - 260), (0, H)], [C('#000000', 0), C('#000000', int(150 * k))]))
    c.drawRect(skia.Rect.MakeXYWH(0, H - 260, W, 260), p)
    tw = f.measureText(sh['cap'])
    kl = e_io(prog(lt, 0.25, 0.7)) * fade
    c.drawLine(80, H - 52, 80 + (tw + 30) * kl, H - 52, paint(GOLD, 220 * fade, stroke=2))
    if fade > 0:
        c.saveLayerAlpha(None, int(255 * fade))
        word_reveal(c, sh['cap'], 80, H - 70, f, WHITE, lt, 0.35, stag=0.08, align='l')
        c.restore()


def ov_quote(c, sh, lt, dur):
    """centred serif sentence, word-by-word, with gold quotation marks"""
    k0 = e_out(prog(lt, 0.0, 0.5))
    radial_dim(c, W / 2, H / 2, 1200, 160 * k0)
    f = font('gar', 58, 500) if not sh.get('ital') else font('gari', 60, 500)
    lines = wrap(sh['q'], f, 1250)
    y0 = H / 2 - (len(lines) - 1) * 40 + 10
    kq = e_out(prog(lt, 0.05, 0.6))
    fq = font('play', 220, 800)
    text(c, '\u201c', W / 2, y0 - 70 + (1 - kq) * 30, fq, GOLD, a=150 * kq, shadow=False)
    nw = 0
    for i, l in enumerate(lines):
        word_reveal(c, l, W / 2, y0 + i * 80, f, '#F4EEE2', lt, 0.25 + nw * 0.06, stag=0.06)
        nw += len(l.split())
    if sh.get('by'):
        t1 = 0.35 + nw * 0.06
        a = e_out(prog(lt, t1, 0.6)) * 255
        yb = y0 + len(lines) * 80 + 20
        kl = e_io(prog(lt, t1, 0.7))
        c.drawLine(W / 2 - 60 * kl, yb - 44, W / 2 + 60 * kl, yb - 44, paint(GOLD, 220, stroke=2))
        text(c, sh['by'], W / 2, yb, font('cinzel', 34, 700), GOLD2, a=a, spacing=3)


OVERLAYS = {'number': ov_number, 'chapter': ov_chapter, 'date': ov_date, 'label': ov_label,
            'caption': ov_caption, 'quote': ov_quote}


# ------------------------------------------------------------- composite full-frame scenes
def sc_panel(sh, u, lt, dur):
    """picture left, cream info panel right with title and bullets (reference: 'Ranch Self-Sufficiency')"""
    img = load(P(sh['src']), sh.get('g', 'none'), sh.get('crop'))
    full = kb(img, u, sh.get('mv', 'in'))
    k = e_out(prog(lt, 0.05, 0.6))
    pw = int(W * 0.47)
    x0 = W - int(pw * k)
    def d(c):
        c.drawRect(skia.Rect.MakeXYWH(x0 - 30, 0, 30, H), paint('#000000', 70, blur=14))
        c.drawRect(skia.Rect.MakeXYWH(x0, 0, W - x0 + 2, H), paint('#E6DDCB'))
        ft = font('play', 66, 700)
        lines = wrap(sh['title'], ft, pw - 160)
        y = 300 if len(sh['items']) > 2 else 380
        a = e_out(prog(lt, 0.4, 0.5)) * 255
        for li, l in enumerate(lines):
            word_reveal(c, l, x0 + 80, y, ft, '#231C14', lt, 0.4 + li * 0.2, stag=0.08, rise=18, align='l', shadow=False); y += 78
        c.drawLine(x0 + 82, y - 30, x0 + 82 + 140 * e_out(prog(lt, 0.6, 0.6)), y - 30, paint('#A27A2C', 255, stroke=4))
        y += 40
        fb = font('gar', 40, 500)
        n = len(sh['items'])
        step = max(0.35, (dur - 1.6) / max(1, n))
        for i, it in enumerate(sh['items']):
            ai = e_out(prog(lt, 0.9 + i * step, 0.45)) * 255
            for j, l in enumerate(wrap(it, fb, pw - 190)):
                if j == 0: c.drawCircle(x0 + 92, y - 13, 6, paint('#A27A2C', ai))
                text(c, l, x0 + 116 + 30 * (1 - ai / 255), y, fb, '#3B3127', 'l', a=ai, shadow=False); y += 50
            y += 14
    return draw_over(full, d)


def grid_bg(lt):
    key = 'gridbg'
    fn = f'{CACHE}/grid.png'
    if not os.path.exists(fn):
        im = np.zeros((H, W, 3), np.float32)
        y, x = np.mgrid[0:H, 0:W]
        glow = np.exp(-(((x - W * 0.5) / (W * 0.55)) ** 2 + ((y - H * 1.0) / (H * 0.7)) ** 2))
        im += glow[..., None] * np.array([0.55, 0.22, 0.05])
        im += 0.03
        for gx in range(0, W, 120): im[:, gx:gx + 2] += 0.16
        for gy in range(0, H, 120): im[gy:gy + 2, :] += 0.16
        cv2.imwrite(fn, (np.clip(im, 0, 1)[..., ::-1] * 255).astype(np.uint8))
    return load(fn, 'none', maxw=2200)


def sc_pair(sh, u, lt, dur):
    """two framed photos on a dark grid with gold labels (reference grid boards)"""
    bg = kb(grid_bg(lt), u, 'in')
    items = sh['items']
    n = len(items)
    imgs = [load(P(s), g, cr, maxw=1400) for (s, g, cr, _) in items]
    def d(c):
        slotw = 760 if n == 2 else 520
        gap = 90
        tot = n * slotw + (n - 1) * gap
        for i, (im, (_, _, _, lab)) in enumerate(zip(imgs, items)):
            k = e_out(prog(lt, 0.1 + i * 0.35, 0.6))
            ih, iw = im.shape[:2]
            s = min(slotw / iw, 470 / ih)
            w, h = iw * s * (0.85 + 0.15 * k), ih * s * (0.85 + 0.15 * k)
            cx = W / 2 - tot / 2 + slotw / 2 + i * (slotw + gap)
            cy = H / 2 - 30 + (1 - k) * 40 - (u - .5) * 16
            sk = skia.Image.fromarray(np.ascontiguousarray(np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])), colorType=skia.kRGBA_8888_ColorType)
            c.save(); c.translate(cx, cy)
            pa = paint('#000000', 160 * k, blur=20)
            c.drawRect(skia.Rect.MakeXYWH(-w / 2 - 10, -h / 2 - 4, w + 20, h + 28), pa)
            c.drawRect(skia.Rect.MakeXYWH(-w / 2 - 10, -h / 2 - 10, w + 20, h + 20), paint('#F3EEE4', 255 * k))
            ip = skia.Paint(AntiAlias=True); ip.setAlphaf(k)
            c.drawImageRect(sk, skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), skia.SamplingOptions(skia.FilterMode.kLinear), ip)
            f = font('sans', 28, 700)
            tw = f.measureText(lab)
            la = e_out(prog(lt, 0.5 + i * 0.35, 0.5)) * 255
            c.drawRect(skia.Rect.MakeXYWH(-tw / 2 - 16, h / 2 + 34, tw + 32, 44), paint('#C9962F', la))
            text(c, lab, 0, h / 2 + 66, f, '#1B140B', a=la, shadow=False)
            c.restore()
    return draw_over(bg, d)


# ------------------------------------------------------------- maps
import shapefile
_LAND = None
def land_polys():
    global _LAND
    if _LAND is None:
        r = shapefile.Reader(f'{A}/geo/ne_50m_land.shp')
        _LAND = []
        for s in r.shapes():
            pts = s.points; parts = list(s.parts) + [len(pts)]
            for i in range(len(parts) - 1):
                _LAND.append(np.array(pts[parts[i]:parts[i + 1]], np.float64))
    return _LAND

_CTRY = None
def country(name):
    global _CTRY
    if _CTRY is None:
        r = shapefile.Reader(f'{A}/geo/ne_50m_admin_0_countries.shp')
        flds = [f[0] for f in r.fields[1:]]
        _CTRY = {}
        for sr in r.shapeRecords():
            nm = sr.record[flds.index('NAME')]
            pts = sr.shape.points; parts = list(sr.shape.parts) + [len(pts)]
            _CTRY[nm] = [np.array(pts[parts[i]:parts[i + 1]]) for i in range(len(parts) - 1)]
    return _CTRY.get(name, [])


def merc(lon, lat):
    lat = np.clip(lat, -80, 84)
    return lon, np.degrees(np.log(np.tan(np.pi / 4 + np.radians(lat) / 2)))


def map_base(view, hi=()):
    """parchment map raster for a lon/lat view box, cached. view=(lon0,lat0,lon1,lat1)"""
    key = hashlib.md5(repr((view, hi)).encode()).hexdigest()[:12]
    fn = f'{CACHE}/map_{key}.png'
    MW, MH = int(W * 1.25), int(H * 1.25)
    if not os.path.exists(fn):
        lon0, lat0, lon1, lat1 = view
        x0, y0 = merc(lon0, lat0); x1, y1 = merc(lon1, lat1)
        # keep 16:9
        cxm, cym = (x0 + x1) / 2, (y0 + y1) / 2
        spanx = max(x1 - x0, (y1 - y0) * 16 / 9); spany = spanx * 9 / 16
        sx = MW / spanx
        def tr(p):
            mx, my = merc(p[:, 0], p[:, 1])
            return np.stack([(mx - (cxm - spanx / 2)) * sx, (cym + spany / 2 - my) * sx], -1)
        sea = np.full((MH, MW, 3), (205, 214, 205), np.uint8)
        # paper texture
        rng = np.random.default_rng(1)
        noise = cv2.GaussianBlur(rng.normal(0, 1, (MH // 4, MW // 4)).astype(np.float32), (0, 0), 3)
        noise = cv2.resize(noise, (MW, MH))[..., None]
        img = sea.astype(np.float32) + noise * 14
        mask = np.zeros((MH, MW), np.uint8)
        for poly in land_polys():
            q = tr(poly)
            if (q[:, 0].max() < -50 or q[:, 0].min() > MW + 50 or q[:, 1].max() < -50 or q[:, 1].min() > MH + 50): continue
            cv2.fillPoly(mask, [np.round(q * 4).astype(np.int32)], 255, cv2.LINE_AA, shift=2)
        landc = np.array((236, 226, 200), np.float32)
        m = mask[..., None].astype(np.float32) / 255
        img = img * (1 - m) + (landc + noise[..., :] * 16) * m
        # coast lines (water ripple lines like old maps)
        edges = cv2.morphologyEx(mask, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8))
        for r_, a_ in ((9, 0.10), (18, 0.06)):
            dil = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r_ + 1, 2 * r_ + 1)))
            ring = cv2.morphologyEx(dil, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)).astype(np.float32)[..., None] / 255
            img = img * (1 - ring * a_ * 3) + np.array((120, 140, 140), np.float32) * ring * a_ * 3
        for nm in hi:
            hm = np.zeros((MH, MW), np.uint8)
            for poly in country(nm):
                cv2.fillPoly(hm, [np.round(tr(poly) * 4).astype(np.int32)], 255, cv2.LINE_AA, shift=2)
            hmf = hm[..., None].astype(np.float32) / 255
            img = img * (1 - hmf * 0.75) + np.array((201, 160, 72), np.float32) * hmf * 0.75
        e = edges.astype(np.float32)[..., None] / 255
        img = img * (1 - e * 0.7) + np.array((110, 92, 70), np.float32) * e * 0.7
        cv2.imwrite(fn, np.clip(img, 0, 255).astype(np.uint8)[..., ::-1])
        json.dump({'cx': cxm, 'cy': cym, 'spanx': spanx, 'spany': spany, 'sx': sx}, open(fn + '.json', 'w'))
    meta = json.load(open(fn + '.json'))
    return load(fn, 'none', maxw=3000), meta


def sc_map(sh, u, lt, dur):
    img, m = map_base(tuple(sh['view']), tuple(sh.get('hi', ())))
    mh, mw = img.shape[:2]
    z = 1.0 + 0.08 * e_sine(u)
    s = max(W / mw, H / mh) * z
    tx = (W - mw * s) / 2; ty = (H - mh * s) / 2
    M = np.array([[s, 0, tx], [0, s, ty]], np.float32)
    fr = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    fr = (fr.astype(np.float32) * vignette()).astype(np.uint8)
    def pt(lon, lat):
        mx, my = merc(np.array([lon]), np.array([lat]))
        px = (mx[0] - (m['cx'] - m['spanx'] / 2)) * m['sx']
        py = (m['cy'] + m['spany'] / 2 - my[0]) * m['sx']
        r = mw / int(W * 1.25)
        return px * r * s + tx, py * r * s + ty
    pts = [pt(*p[:2]) for p in sh['pts']]
    def d(c):
        # route
        if len(pts) >= 2 and sh.get('route', True):
            path = skia.Path(); path.moveTo(*pts[0])
            for (ax, ay), (bx, by) in zip(pts[:-1], pts[1:]):
                mx_, my_ = (ax + bx) / 2, (ay + by) / 2
                dx, dy = bx - ax, by - ay
                bend = sh.get('bend', 0.22)
                path.quadTo(mx_ - dy * bend, my_ + dx * bend - abs(dx) * 0.05, bx, by)
            meas = skia.PathMeasure(path, False)
            L = 0; segs = []
            while True:
                segs.append(meas.getLength()); L += meas.getLength()
                if not meas.nextContour(): break
            k = e_io(prog(lt, 0.5, max(1.0, dur * 0.55)))
            seg = skia.Path()
            meas = skia.PathMeasure(path, False); meas.getSegment(0, meas.getLength() * k, seg, True)
            c.drawPath(seg, paint('#5A4330', 110, stroke=9, blur=4))
            c.drawPath(seg, paint('#7A5A35', 255, stroke=5))
            # moving head
            pos, tan = meas.getPosTan(meas.getLength() * k)
            if 0 < k < 1: c.drawCircle(pos.x(), pos.y(), 9, paint('#3B2A1A'))
        for i, ((x, y), p) in enumerate(zip(pts, sh['pts'])):
            ti = 0.3 if i == 0 else 0.5 + max(1.0, dur * 0.55) * i / max(1, len(pts) - 1)
            k = e_out(prog(lt, ti, 0.4))
            if k <= 0: continue
            c.drawCircle(x, y, 13 * k, paint('#3B2A1A', 255))
            c.drawCircle(x, y, 6 * k, paint('#E9C46A', 255))
            if len(p) > 2 and p[2]:
                f = font('sans', 28, 600)
                tw = f.measureText(p[2])
                side = p[3] if len(p) > 3 else 'r'
                bx = x + 22 if side == 'r' else x - tw - 46
                by = y - 62 if side in ('r', 'l') else y + 20
                a = k * 255
                c.drawLine(x, y, bx + (0 if side == 'r' else tw + 24), by + 22, paint('#3B2A1A', a, stroke=2))
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(bx, by, tw + 24, 44), 6, 6), paint('#2A211A', a * 0.92))
                text(c, p[2], bx + 12, by + 32, f, '#F5EFE3', 'l', a=a, shadow=False)
        if sh.get('title'):
            a = e_out(prog(lt, 0.2, 0.6)) * 255
            f = font('cinzel', 44, 700)
            text(c, sh['title'], W / 2, 110, f, '#3B2A1A', a=a, shadow=False, spacing=4)
    return draw_over(fr, d)


# ------------------------------------------------------------- documents
def sc_doc(sh, u, lt, dur):
    """aged paper page of text, camera drifts, key phrase gets highlighted (reference ending)"""
    fn = f'{CACHE}/paper.png'
    if not os.path.exists(fn):
        rng = np.random.default_rng(7)
        n = cv2.GaussianBlur(rng.normal(0, 1, (H // 3, W // 3)).astype(np.float32), (0, 0), 6)
        n = cv2.resize(n, (W, H))[..., None]
        y, x = np.mgrid[0:H, 0:W]
        v = (1 - 0.25 * (((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2))[..., None]
        im = (np.array((233, 225, 207), np.float32) + n * 9) * v
        cv2.imwrite(fn, np.clip(im, 0, 255).astype(np.uint8)[..., ::-1])
    bg = load(fn, 'none', maxw=2200)
    z = 1.0 + 0.10 * e_sine(u)
    M = cover_affine(W, H, z, .5, .3 + .4 * u)
    paper = cv2.warpAffine(bg, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    def d(c):
        c.save()
        c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2 - (u - .5) * 60)
        if sh.get('head'):
            text(c, sh['head'], 200, 180, font('play', 52, 700), '#2B2118', 'l', shadow=False)
            c.drawLine(200, 205, 1720, 205, paint('#2B2118', 200, stroke=2))
        f = font('gar', 50, 500)
        y = 310
        hl = sh.get('hl', '')
        for para in sh['body']:
            for l in wrap(para, f, 1450):
                if hl and hl in l:
                    i0 = l.index(hl)
                    x0 = 210 + f.measureText(l[:i0]); w_ = f.measureText(hl)
                    k = e_io(prog(lt, sh.get('hlt', 1.0), 0.8))
                    c.drawRect(skia.Rect.MakeXYWH(x0 - 6, y - 44, (w_ + 12) * k, 62), paint('#F2C94C', 170))
                text(c, l, 210, y, f, '#3A2F25', 'l', shadow=False); y += 68
            y += 28
        c.restore()
    return draw_over(paper, d)


# ------------------------------------------------------------- title / outro
def sc_title(sh, u, lt, dur):
    img = load(P(sh['src']), sh.get('g', 'warm'))
    fr = kb(img, u, 'in')
    fr = (fr.astype(np.float32) * 0.55).astype(np.uint8)
    def d(c):
        p = paint('#000000', 1)
        p.setShader(skia.GradientShader.MakeLinear([(0, H * 0.35), (0, H)], [C('#000000', 0), C('#000000', 190)]))
        c.drawRect(skia.Rect.MakeWH(W, H), p)
        a1 = e_out(prog(lt, 0.2, 0.8)) * 255
        f1 = font('cinzel', 64, 700)
        text(c, sh['h1'], W / 2, H / 2 - 40, f1, WHITE, a=a1, spacing=6)
        k = e_out(prog(lt, 0.6, 1.0))
        f2 = font('cinzel', sh.get('h2s', 170), 900)
        c.save(); c.translate(W / 2, H / 2 + 150); sc = 1.15 - 0.15 * k; c.scale(sc, sc)
        tw2 = glyph_reveal(c, sh['h2'], 0, 0, f2, GOLD, lt, 0.6, stag=0.09, dur=0.8, rise=60, grad=(GOLD2, '#B8862E'), spacing=8)
        g = prog(lt, 2.1, 1.1)
        if 0 < g < 1:
            gx = -tw2 / 2 - 250 + (tw2 + 500) * g
            gp = skia.Paint(AntiAlias=True)
            gp.setShader(skia.GradientShader.MakeLinear([(gx - 120, -150), (gx + 120, 0)], [C('#FFF8E2', 0), C('#FFF8E2', 210), C('#FFF8E2', 0)]))
            xx = -tw2 / 2
            for ch in sh['h2']:
                c.drawString(ch, xx, 0, f2, gp); xx += f2.measureText(ch) + 8
        c.restore()
        motes(c, lt, n=30, seed=11, a=e_out(prog(lt, 0.3, 1.0)))
        lw = 700 * e_out(prog(lt, 1.0, 0.9))
        c.drawLine(W / 2 - lw, H / 2 + 5, W / 2 + lw, H / 2 + 5, paint(GOLD, 200, stroke=2))
        if sh.get('h3'):
            text(c, sh['h3'], W / 2, H / 2 + 240, font('gari', 46, 500), '#EDE3CF', a=e_out(prog(lt, 1.4, 0.8)) * 255)
    return draw_over(fr, d)


def sc_outro(sh, u, lt, dur):
    img = load(P(sh['src']), sh.get('g', 'warm'))
    fr = kb(img, u, 'in')
    fr = (fr.astype(np.float32) * 0.35).astype(np.uint8)
    def d(c):
        a = e_out(prog(lt, 0.2, 0.7)) * 255
        text(c, 'THANKS FOR WATCHING', W / 2, 330, font('cinzel', 84, 800), GOLD2, a=a, spacing=5, grad=(GOLD2, GOLD))
        # subscribe button
        k = e_out(prog(lt, 0.8, 0.5))
        clicked = lt > 3.2
        bw, bh = 520, 120
        c.save(); c.translate(W / 2, 560)
        sc = 0.6 + 0.4 * k
        if 3.0 < lt < 3.4: sc *= 0.93
        c.scale(sc, sc)
        col = '#CC0000' if not clicked else '#3A3A3A'
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-bw / 2 + 4, -bh / 2 + 10, bw, bh), 18, 18), paint('#000000', 150 * k, blur=14))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-bw / 2, -bh / 2, bw, bh), 18, 18), paint(col, 255 * k))
        text(c, 'SUBSCRIBED' if clicked else 'SUBSCRIBE', 0, 22, font('sans', 54, 800), WHITE, a=255 * k, shadow=False)
        c.restore()
        # cursor
        if 1.6 < lt < 4.6:
            mk = e_io(prog(lt, 1.6, 1.3))
            cx, cy = W / 2 + 420 - 300 * mk, 760 - 180 * mk
            path = skia.Path(); path.moveTo(cx, cy); path.lineTo(cx, cy + 56); path.lineTo(cx + 15, cy + 42); path.lineTo(cx + 27, cy + 66)
            path.lineTo(cx + 36, cy + 61); path.lineTo(cx + 24, cy + 38); path.lineTo(cx + 44, cy + 38); path.close()
            c.drawPath(path, paint(WHITE)); c.drawPath(path, paint('#000000', 255, stroke=3))
        # bell
        bk = e_out(prog(lt, 3.6, 0.5))
        if bk > 0:
            bx, by = W / 2 + 330, 560
            sw = math.sin(lt * 18) * 14 * (1 - prog(lt, 3.6, 1.4))
            c.save(); c.translate(bx, by); c.rotate(sw); c.scale(bk, bk)
            bp = skia.Path(); bp.moveTo(-30, 26); bp.quadTo(-30, -34, 0, -38); bp.quadTo(30, -34, 30, 26); bp.lineTo(38, 34); bp.lineTo(-38, 34); bp.close()
            c.drawPath(bp, paint(WHITE)); c.drawCircle(0, 44, 9, paint(WHITE)); c.restore()
        a3 = e_out(prog(lt, 4.2, 0.6)) * 255
        text(c, 'Music by Kevin MacLeod (incompetech.com) · CC BY 4.0', W / 2, 950, font('gar', 34, 500), '#D9CFBC', a=a3)
    return draw_over(fr, d)


SCENES = {'panel': sc_panel, 'pair': sc_pair, 'map': sc_map, 'doc': sc_doc, 'title': sc_title, 'outro': sc_outro}


def render_shot(sh, lt, dur, fi):
    u = clamp(lt / max(dur, 0.01))
    k = sh['k']
    if k in SCENES:
        fr = SCENES[k](sh, u, lt, dur)
    else:
        fr = base(sh, u, lt)
        ovs = sh.get('ov', [])
        if ovs or sh.get('credit'):
            def d(c):
                for ov in ovs:
                    OVERLAYS[ov['t']](c, ov, lt - ov.get('at', 0), dur - ov.get('at', 0))
                if sh.get('credit'):
                    text(c, sh['credit'], W - 24, H - 22, font('sans', 17, 500), '#FFFFFF', 'r', a=170)
            fr = draw_over(fr, d)
    return fr


def sc_chart(sh, u, lt, dur):
    """animated line / bar chart on a dark grid (Nikkei fall, hidden losses)"""
    bg = kb(grid_bg(lt), u, 'in')
    bg = (bg.astype(np.float32) * 0.8).astype(np.uint8)
    def d(c):
        x0, y0, x1, y1 = 260, 250, 1680, 880
        vals = sh['vals']; labs = sh.get('labs', [''] * len(vals))
        lo, hi = sh.get('range', (min(vals) * 0.9, max(vals) * 1.05))
        if sh.get('title'):
            text(c, sh['title'], W / 2, 150, font('cinzel', 50, 700), GOLD2, a=e_out(prog(lt, 0.1, 0.6)) * 255, spacing=3)
        for k in range(5):
            yy = y1 - (y1 - y0) * k / 4
            c.drawLine(x0, yy, x1, yy, paint('#FFFFFF', 40, stroke=1))
        k = e_io(prog(lt, 0.4, max(1.2, dur * 0.6)))
        n = len(vals)
        if sh.get('bars'):
            bw = (x1 - x0) / n * 0.55
            for i, (v, lb) in enumerate(zip(vals, labs)):
                kk = e_out(prog(lt, 0.4 + i * (dur * 0.6 / n), 0.6))
                cx = x0 + (x1 - x0) * (i + 0.5) / n
                h = (y1 - y0) * (v - lo) / (hi - lo) * kk
                p = paint('#B23A2A', 255)
                p.setShader(skia.GradientShader.MakeLinear([(0, y1 - h), (0, y1)], [C('#E0533F'), C('#7A1E14')]))
                c.drawRect(skia.Rect.MakeXYWH(cx - bw / 2, y1 - h, bw, h), p)
                a = kk * 255
                text(c, sh['fmt'].format(v), cx, y1 - h - 22, font('play', 54, 800), WHITE, a=a)
                text(c, lb, cx, y1 + 56, font('sans', 32, 600), '#E9E2D6', a=a)
        else:
            pts = [(x0 + (x1 - x0) * i / (n - 1), y1 - (y1 - y0) * (v - lo) / (hi - lo)) for i, v in enumerate(vals)]
            path = skia.Path(); path.moveTo(*pts[0])
            for q in pts[1:]: path.lineTo(*q)
            meas = skia.PathMeasure(path, False); seg = skia.Path(); meas.getSegment(0, meas.getLength() * k, seg, True)
            col = sh.get('col', '#E0533F')
            c.drawPath(seg, paint(col, 120, stroke=14, blur=8)); c.drawPath(seg, paint(col, 255, stroke=6))
            pos, _ = meas.getPosTan(meas.getLength() * k)
            c.drawCircle(pos.x(), pos.y(), 12, paint(WHITE))
            for i, lb in enumerate(labs):
                if lb: text(c, lb, pts[i][0], y1 + 56, font('sans', 30, 600), '#E9E2D6', a=255 * e_out(prog(lt, 0.3, 0.5)))
            vi = min(n - 1, int(k * (n - 1) + 0.5))
            text(c, sh['fmt'].format(vals[vi]), pos.x() + 30, pos.y() - 30, font('play', 56, 800), WHITE, 'l')
            if sh.get('mark'):
                mi, ml = sh['mark']
                if k * (n - 1) >= mi:
                    a = e_out(prog(lt, 0.4 + max(1.2, dur * 0.6) * mi / (n - 1), 0.5)) * 255
                    mx = pts[mi][0]
                    c.drawLine(mx, y0 - 20, mx, y1, paint(GOLD, a, stroke=3))
                    f = font('sans', 30, 700); tw = f.measureText(ml)
                    c.drawRect(skia.Rect.MakeXYWH(mx - tw / 2 - 14, y0 - 74, tw + 28, 48), paint('#C9962F', a))
                    text(c, ml, mx, y0 - 39, f, '#1B140B', a=a, shadow=False)
    return draw_over(bg, d)

SCENES['chart'] = sc_chart
