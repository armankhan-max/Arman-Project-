import skia, numpy as np, math, os, json, functools, subprocess, hashlib
import cv2

W, H = 1920, 1080
FPS = 30
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
CACHE = f'{S}/build/cache'
os.makedirs(CACHE, exist_ok=True)

# ---------------------------------------------------------------- colours
def C(hexs, a=255):
    hexs = hexs.lstrip('#')
    if len(hexs) == 3: hexs = ''.join(ch * 2 for ch in hexs)
    return skia.Color(int(hexs[0:2], 16), int(hexs[2:4], 16), int(hexs[4:6], 16), a)

RED = '#E5322B'
DRED = '#B01E1A'
YEL = '#FFC72C'
CREAM = '#FAF1E1'
INK = '#141212'
WHITE = '#FFFFFF'
GREEN = '#3DBE5A'
NAVY = '#1B2232'
GRAY = '#8A8A8A'

# ---------------------------------------------------------------- fonts
FONTFILES = {
    'anton': 'Anton-Regular.ttf', 'bebas': 'BebasNeue-Regular.ttf', 'oswald': 'Oswald.ttf',
    'marker': 'PermanentMarker-Regular.ttf', 'archivo': 'ArchivoBlack-Regular.ttf',
    'mont': 'Montserrat.ttf', 'typew': 'SpecialElite-Regular.ttf', 'mono': 'RobotoMono.ttf',
    'inter': 'Inter.ttf', 'rock': 'RockSalt-Regular.ttf', 'cond': 'RobotoCondensed.ttf',
    'kalam': 'Kalam-Bold.ttf', 'brush': 'CaveatBrush-Regular.ttf',
}

_KEEP = []
@functools.lru_cache(None)
def typeface(name, wght=None):
    tf = skia.Typeface.MakeFromFile(f'{S}/fonts/{FONTFILES[name]}')
    if wght is not None:
        coord = [skia.FontArguments.VariationPosition.Coordinate(0x77676874, float(wght))]
        coords = skia.FontArguments.VariationPosition.Coordinates(coord)
        pos = skia.FontArguments.VariationPosition(coords)
        args = skia.FontArguments()
        args.setVariationDesignPosition(pos)
        _KEEP.append((coord, coords, pos, args))
        tf = tf.makeClone(args)
    return tf

def font(name, size, wght=None):
    f = skia.Font(typeface(name, wght), size)
    f.setSubpixel(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f

def paint(color=WHITE, a=255, style='fill', sw=0, blur=0):
    p = skia.Paint(AntiAlias=True)
    p.setColor(C(color, int(max(0, min(255, a)))) if isinstance(color, str) else color)
    if style == 'stroke':
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(sw)
        p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap)
    if blur > 0:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p

# ---------------------------------------------------------------- easing
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def lerp(a, b, t): return a + (b - a) * t
def e_out(t): t = clamp(t); return 1 - (1 - t) ** 3
def e_in(t): t = clamp(t); return t ** 3
def e_io(t): t = clamp(t); return 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2
def e_back(t, s=1.9):
    t = clamp(t); t -= 1
    return t * t * ((s + 1) * t + s) + 1
def e_elastic(t):
    t = clamp(t)
    if t in (0, 1): return t
    return 2 ** (-10 * t) * math.sin((t * 10 - 0.75) * (2 * math.pi / 3)) + 1
def prog(t, t0, d): return clamp((t - t0) / d) if d > 0 else (1.0 if t >= t0 else 0.0)
def pop(t, t0, d=0.28): return e_back(prog(t, t0, d))

# ---------------------------------------------------------------- text
def measure(s, f):
    return f.measureText(s)

def text(c, s, x, y, f, color=WHITE, align='c', a=255, stroke=None, sw=0, shadow=None, skew=0.0):
    """draw text with baseline at y. align l/c/r. shadow=(dx,dy,blur,alpha)"""
    w = f.measureText(s)
    if align == 'c': x0 = x - w / 2
    elif align == 'r': x0 = x - w
    else: x0 = x
    if skew:
        c.save(); c.translate(x0, y); c.skew(skew, 0); c.translate(-x0, -y)
    if shadow:
        dx, dy, bl, sa = shadow
        c.drawString(s, x0 + dx, y + dy, f, paint('#000000', sa * a / 255, blur=bl))
    if stroke:
        c.drawString(s, x0, y, f, paint(stroke, a, 'stroke', sw))
    c.drawString(s, x0, y, f, paint(color, a))
    if skew: c.restore()
    return w

def cap_height(f):
    m = f.getMetrics()
    return -m.fAscent * 0.72

def text_mid(c, s, x, ymid, f, color=WHITE, align='c', **kw):
    """vertically centre on ymid (cap height)"""
    return text(c, s, x, ymid + cap_height(f) / 2, f, color, align, **kw)

def rrect(c, x, y, w, h, r, color, a=255, shadow=None):
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    if shadow:
        dx, dy, bl, sa = shadow
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + dx, y + dy, w, h), r, r), paint('#000000', sa * a / 255, blur=bl))
    c.drawRRect(rr, paint(color, a))

def pill(c, s, cx, cy, size=34, bg=YEL, fg=INK, fname='archivo', rot=0, sc=1.0, a=255, padx=None, pady=None, r=None, shadow=True):
    if sc <= 0.01 or a <= 0: return
    f = font(fname, size)
    w = f.measureText(s)
    padx = size * 0.55 if padx is None else padx
    pady = size * 0.30 if pady is None else pady
    ch = cap_height(f)
    bw, bh = w + 2 * padx, ch + 2 * pady
    r = bh * 0.18 if r is None else r
    c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(sc, sc)
    rrect(c, -bw / 2, -bh / 2, bw, bh, r, bg, a, shadow=(0, 6, 10, 110) if shadow else None)
    text(c, s, 0, ch / 2, f, fg, 'c', a=a)
    c.restore()
    return bw, bh

def marker(c, s, x, y, size=58, color=YEL, rot=-6, prog_=1.0, a=255, align='c', fname='marker', shadow=True):
    """hand-written annotation that 'writes on' left->right"""
    if prog_ <= 0: return
    f = font(fname, size)
    lines = s.split('\n')
    lh = size * 1.0
    c.save(); c.translate(x, y); c.rotate(rot)
    maxw = max(f.measureText(l) for l in lines)
    totalh = lh * len(lines)
    if prog_ < 1:
        # clip reveal left to right over the whole block
        x0 = -maxw / 2 if align == 'c' else (0 if align == 'l' else -maxw)
        c.clipRect(skia.Rect.MakeXYWH(x0 - 20, -totalh, (maxw + 40) * prog_, totalh * 3))
    for i, l in enumerate(lines):
        yy = (i - (len(lines) - 1) / 2) * lh + size * 0.35
        if shadow:
            text(c, l, 0, yy, f, '#000000', align, a=a * 0.95, shadow=None, stroke='#000000', sw=size * 0.24)
        text(c, l, 0, yy, f, color, align, a=a)
    c.restore()

def wrap(s, f, maxw):
    words = s.split()
    lines, cur = [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if f.measureText(t) > maxw and cur:
            lines.append(cur); cur = w_
        else:
            cur = t
    if cur: lines.append(cur)
    return lines

# ---------------------------------------------------------------- images
_IMG = {}
def load_img(path, crop=None, maxdim=2600):
    key = (path, tuple(crop) if crop else None)
    if key in _IMG: return _IMG[key]
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if im is None:
        raise RuntimeError('cannot read ' + path)
    if im.ndim == 2: im = cv2.cvtColor(im, cv2.COLOR_GRAY2BGRA)
    elif im.shape[2] == 3: im = cv2.cvtColor(im, cv2.COLOR_BGR2BGRA)
    if im.dtype != np.uint8: im = (im / 256).astype(np.uint8)
    if crop:
        h0, w0 = im.shape[:2]
        x, y, w, h = crop  # fractions
        im = im[int(y * h0):int((y + h) * h0), int(x * w0):int((x + w) * w0)]
    h0, w0 = im.shape[:2]
    s = min(1.0, maxdim / max(h0, w0))
    if s < 1: im = cv2.resize(im, (int(w0 * s), int(h0 * s)), interpolation=cv2.INTER_AREA)
    rgba = cv2.cvtColor(im, cv2.COLOR_BGRA2RGBA)
    img = skia.Image.fromarray(np.ascontiguousarray(rgba), colorType=skia.kRGBA_8888_ColorType)
    _IMG[key] = img
    return img

def arr_to_img(a):
    return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType)

def bg_variant(path, kind='blur', crop=None, dark=0.55):
    """1920x1080 cover-fitted blurred / pixelated background, cached on disk"""
    key = hashlib.md5(f'{path}{crop}{kind}{dark}'.encode()).hexdigest()[:16]
    fn = f'{CACHE}/bg_{key}.jpg'
    if not os.path.exists(fn):
        im = cv2.imread(path, cv2.IMREAD_COLOR)
        if crop:
            h0, w0 = im.shape[:2]; x, y, w, h = crop
            im = im[int(y * h0):int((y + h) * h0), int(x * w0):int((x + w) * w0)]
        h0, w0 = im.shape[:2]
        s = max(W * 1.15 / w0, H * 1.15 / h0)
        im = cv2.resize(im, (int(w0 * s) + 1, int(h0 * s) + 1), interpolation=cv2.INTER_AREA)
        h1, w1 = im.shape[:2]
        x0, y0 = (w1 - int(W * 1.15)) // 2, (h1 - int(H * 1.15)) // 2
        im = im[y0:y0 + int(H * 1.15), x0:x0 + int(W * 1.15)]
        if kind == 'blur':
            im = cv2.GaussianBlur(im, (0, 0), 28)
        elif kind == 'pixel':
            sm = cv2.resize(im, (im.shape[1] // 46, im.shape[0] // 46), interpolation=cv2.INTER_AREA)
            im = cv2.resize(sm, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_NEAREST)
            im = cv2.GaussianBlur(im, (0, 0), 2)
        im = (im.astype(np.float32) * dark).clip(0, 255).astype(np.uint8)
        cv2.imwrite(fn, im, [cv2.IMWRITE_JPEG_QUALITY, 92])
    return load_img(fn)

SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
SAMP_FAST = skia.SamplingOptions(skia.FilterMode.kLinear)

def draw_img(c, img, x, y, w, h, a=255, samp=SAMP):
    p = skia.Paint(AntiAlias=True)
    if a < 255: p.setAlphaf(a / 255)
    c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, w, h), samp, p)

def draw_cover(c, img, zoom=1.0, cx=0.5, cy=0.5, a=255, rect=(0, 0, W, H), samp=SAMP_FAST):
    """fill rect with image (cover), zoom>1 crops in around (cx,cy) fraction of image"""
    rx, ry, rw, rh = rect
    iw, ih = img.width(), img.height()
    s = max(rw / iw, rh / ih) * zoom
    dw, dh = iw * s, ih * s
    # anchor so that image point (cx,cy) maps near rect centre but never exposes edges
    x = rx + rw / 2 - cx * dw
    y = ry + rh / 2 - cy * dh
    x = min(rx, max(rx + rw - dw, x)); y = min(ry, max(ry + rh - dh, y))
    c.save(); c.clipRect(skia.Rect.MakeXYWH(rx, ry, rw, rh))
    draw_img(c, img, x, y, dw, dh, a, samp)
    c.restore()

def card(c, img, cx, cy, w, rot=0.0, sc=1.0, border=14, a=255, shadow=True, h=None, radius=4, border_color=WHITE):
    """white-bordered photo card centred at cx,cy, image width w"""
    if sc <= 0.005: return
    iw, ih = img.width(), img.height()
    if h is None: h = w * ih / iw
    c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(sc, sc)
    bw, bh = w + 2 * border, h + 2 * border
    if shadow:
        c.drawRect(skia.Rect.MakeXYWH(-bw / 2 + 4, -bh / 2 + 16, bw, bh), paint('#000000', 150 * a / 255, blur=22))
    if border > 0:
        rrect(c, -bw / 2, -bh / 2, bw, bh, radius, border_color, a)
    # cover-fit image into w x h
    c.save(); c.clipRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h))
    s = max(w / iw, h / ih)
    draw_img(c, img, -iw * s / 2, -ih * s / 2, iw * s, ih * s, a)
    c.restore()
    c.restore()
    return bw, bh

def hazard(c, y, h=56, off=0.0, rot=-1.5, a=255, cx=W / 2, width=W * 1.3):
    """yellow/black diagonal hazard tape band centred vertically on y"""
    c.save(); c.translate(cx, y); c.rotate(rot)
    x0 = -width / 2
    c.clipRect(skia.Rect.MakeXYWH(x0, -h / 2, width, h))
    c.drawRect(skia.Rect.MakeXYWH(x0, -h / 2, width, h), paint('#111111', a))
    stripe = h * 1.25
    p = paint(YEL, a)
    k = int(width / stripe) + 4
    sh = (off * stripe * 2) % (stripe * 2)
    for i in range(-2, k):
        xx = x0 + i * stripe * 2 + sh
        path = skia.Path()
        path.moveTo(xx, h / 2); path.lineTo(xx + stripe, h / 2)
        path.lineTo(xx + stripe + h, -h / 2); path.lineTo(xx + h, -h / 2); path.close()
        c.drawPath(path, p)
    c.restore()

def vignette_img():
    fn = f'{CACHE}/vignette.png'
    if not os.path.exists(fn):
        yy, xx = np.mgrid[0:H, 0:W]
        d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        a = (np.clip((d - 0.55) / 0.9, 0, 1) ** 1.6 * 200).astype(np.uint8)
        im = np.zeros((H, W, 4), np.uint8); im[..., 3] = a
        cv2.imwrite(fn, im)
    return load_img(fn)

def radial_bg(c, inner='#3A0E0E', outer='#0E0505', cx=W / 2, cy=H / 2, r=1100):
    p = skia.Paint()
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(cx, cy), r, [C(inner), C(outer)]))
    c.drawRect(skia.Rect.MakeWH(W, H), p)

def lin_bg(c, top, bot):
    p = skia.Paint()
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, H)], [C(top), C(bot)]))
    c.drawRect(skia.Rect.MakeWH(W, H), p)

def grid_bg(c, t, glow=None, glow_r=620, base='#0B0B0D', line='#26262B'):
    """thumbnail look: near-black with faint grid + orange glow"""
    c.clear(C(base))
    if glow:
        p = skia.Paint()
        gx, gy, col = glow
        p.setShader(skia.GradientShader.MakeRadial(skia.Point(gx, gy), glow_r, [C(col, 235), C(col, 90), C(col, 0)], [0, 0.35, 1]))
        c.drawRect(skia.Rect.MakeWH(W, H), p)
    p = paint(line, 150, 'stroke', 2)
    step = 96
    off = (t * 12) % step
    for x in np.arange(-step + off, W + step, step):
        c.drawLine(x, 0, x, H, p)
    for y in np.arange(-step + off * 0.5, H + step, step):
        c.drawLine(0, y, W, y, p)
    # darken edges
    c.drawImage(vignette_img(), 0, 0)

CAM = {'on': False, 'pending': []}

def credit(c, s, a=200):
    if not s: return
    if CAM['on']:
        CAM['pending'].append((s, a)); return
    f = font('inter', 17, 500)
    w = f.measureText(s)
    text(c, s, W - 26, H - 22, f, '#FFFFFF', 'r', a=a * 0.8, shadow=(0, 1, 2, 220))

def star_path(cx, cy, r1, r2, n=5, rot=-90):
    p = skia.Path()
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        ang = math.radians(rot + i * 180 / n)
        x, y = cx + r * math.cos(ang), cy + r * math.sin(ang)
        if i == 0: p.moveTo(x, y)
        else: p.lineTo(x, y)
    p.close(); return p

def stamp(c, s, cx, cy, t, t0, size=110, color=RED, rot=-12, sub=None, solid=False):
    """rubber stamp slamming in"""
    if t < t0: return
    k = prog(t, t0, 0.22)
    sc = lerp(2.4, 1.0, e_out(k))
    a = 255 * clamp(k * 1.6)
    f = font('anton', size)
    w = f.measureText(s)
    ch = cap_height(f)
    padx, pady = size * 0.32, size * 0.22
    extra = 0
    if sub:
        fs = font('archivo', size * 0.26)
        extra = size * 0.38
    bw, bh = w + 2 * padx, ch + 2 * pady + extra
    c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(sc, sc)
    c.saveLayer(None, skia.Paint(Alphaf=a / 255 * 0.93))
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-bw / 2, -bh / 2, bw, bh), 12, 12)
    if solid: c.drawRRect(rr, paint('#FFF8EA', 240))
    c.drawRRect(rr, paint(color, 255, 'stroke', size * 0.075))
    rr2 = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-bw / 2 + size * .1, -bh / 2 + size * .1, bw - size * .2, bh - size * .2), 8, 8)
    c.drawRRect(rr2, paint(color, 255, 'stroke', size * 0.025))
    text(c, s, 0, -bh / 2 + pady + ch, f, color)
    if sub:
        text(c, sub, 0, -bh / 2 + pady + ch + extra * 0.85, fs, color)
    # grunge: knock out a few speckles
    rng = np.random.default_rng(abs(hash(s)) % 1000)
    pk = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kDstOut)
    for i in range(70):
        x = rng.uniform(-bw / 2, bw / 2); y = rng.uniform(-bh / 2, bh / 2)
        c.drawCircle(x, y, rng.uniform(1, size * 0.035), pk)
    c.restore()
    c.restore()

def arrow(c, x0, y0, x1, y1, prog_=1.0, color=RED, sw=9, curve=0.25, head=34, a=255):
    """hand-drawn style curved arrow that draws on"""
    if prog_ <= 0: return
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = x1 - x0, y1 - y0
    qx, qy = mx - dy * curve, my + dx * curve
    pts = []
    n = 40
    m = max(2, int(n * prog_))
    for i in range(m + 1):
        tt = i / n
        if tt > prog_: tt = prog_
        x = (1 - tt) ** 2 * x0 + 2 * (1 - tt) * tt * qx + tt ** 2 * x1
        y = (1 - tt) ** 2 * y0 + 2 * (1 - tt) * tt * qy + tt ** 2 * y1
        pts.append((x, y))
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    c.drawPath(p, paint(color, a, 'stroke', sw))
    if prog_ >= 0.98:
        (xa, ya), (xb, yb) = pts[-3], pts[-1]
        ang = math.atan2(yb - ya, xb - xa)
        for s_ in (-1, 1):
            hx = xb - head * math.cos(ang + s_ * 0.5)
            hy = yb - head * math.sin(ang + s_ * 0.5)
            c.drawLine(xb, yb, hx, hy, paint(color, a, 'stroke', sw))
