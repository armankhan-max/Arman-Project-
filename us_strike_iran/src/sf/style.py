"""'Special File' look: dark intelligence-briefing documentary style.
Satellite imagery, wireframe terrain, navy maps, paper transcript cards, mono tags."""
import skia, numpy as np, math, os, functools, hashlib, json
import cv2
from core import (W, H, FPS, S, CACHE, C, font, paint, clamp, lerp, e_out, e_in, e_io, prog, measure, text,
                  cap_height, wrap, load_img, arr_to_img, draw_img, SAMP, SAMP_FAST)

BG = '#0A0C10'
ORANGE = '#F2A43A'
AMBER = '#E8952E'
RED = '#E5432F'
CYAN = '#5CCFE6'
TEAL = '#2C8FA6'
GREEN = '#5FE08A'
CREAM = '#EEE5D0'
INK = '#1B1A18'
GRAYT = '#9AA3AD'
WHITE = '#FFFFFF'

def F_title(size, w=500): return font('oswald', size, w)
def F_mono(size, w=None): return font('mono', size, w)
def F_body(size, w=400): return font('inter', size, w)
def F_cond(size, w=500): return font('cond', size, w)

def smooth(t): t = clamp(t); return t * t * (3 - 2 * t)

def tracked(c, s, x, y, f, color=WHITE, a=255, spacing=0.0, align='l', shadow=None):
    """text with letter spacing (px). returns width"""
    ws = [f.measureText(ch) for ch in s]
    total = sum(ws) + spacing * max(0, len(s) - 1)
    if align == 'c': x -= total / 2
    elif align == 'r': x -= total
    p = paint(color, a)
    ps = paint('#000000', a * (shadow or 0) / 255, blur=3) if shadow else None
    xx = x
    for ch, wch in zip(s, ws):
        if ps: c.drawString(ch, xx + 1, y + 2, f, ps)
        c.drawString(ch, xx, y, f, p)
        xx += wch + spacing
    return total

def fade_in_out(t, d, fi=0.35, fo=0.0):
    a = clamp(t / fi) if fi > 0 else 1.0
    if fo > 0: a *= clamp((d - t) / fo)
    return a

# ------------------------------------------------------------------ tags / chrome
def tag_tl(c, s, a=255, color=GREEN):
    if not s: return
    f = F_mono(15, 500)
    w = sum(f.measureText(ch) for ch in s) + 1.6 * (len(s) - 1)
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(34, 30, w + 22, 30), 3, 3)
    c.drawRRect(rr, paint('#05080A', a * 0.62))
    tracked(c, s, 45, 51, f, color, a, 1.6)

def tag_tr(c, s, a=255, color=RED):
    if not s: return
    f = F_mono(14, 500)
    w = sum(f.measureText(ch) for ch in s) + 1.6 * (len(s) - 1)
    x = W - 34 - w - 22
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, 30, w + 22, 28), 2, 2)
    c.drawRRect(rr, paint('#05080A', a * 0.55))
    c.drawRRect(rr, paint(color, a * 0.85, 'stroke', 1.4))
    tracked(c, s, x + 11, 49, f, color, a, 1.6)

def tag_date(c, s, a=255):
    """top-right plain mono date (map style)"""
    if not s: return
    f = F_mono(20, 500)
    tracked(c, s, W - 40, 56, f, '#DDE3EA', a, 2.0, 'r', shadow=200)

def tag_bl(c, s, a=255, color=GRAYT):
    if not s: return
    f = F_mono(13, 500)
    c.drawRect(skia.Rect.MakeXYWH(36, H - 44, 8, 8), paint(ORANGE, a))
    tracked(c, s, 54, H - 35, f, color, a * 0.92, 1.4, shadow=220)

# ------------------------------------------------------------------ grain + vignette
_GRAIN = []
def grain(c, t, amount=13):
    if not _GRAIN:
        rng = np.random.default_rng(7)
        for k in range(6):
            n = rng.normal(128, 40, (H // 2, W // 2)).clip(0, 255).astype(np.uint8)
            n = cv2.resize(n, (W, H), interpolation=cv2.INTER_LINEAR)
            rgba = np.dstack([n, n, n, np.full_like(n, 255)])
            _GRAIN.append(arr_to_img(rgba))
    img = _GRAIN[int(t * 24) % len(_GRAIN)]
    p = skia.Paint(); p.setBlendMode(skia.BlendMode.kOverlay); p.setAlphaf(amount / 255)
    c.drawImage(img, 0, 0, SAMP_FAST, p)

def vignette(c, strength=1.0):
    fn = f'{CACHE}/sf_vig.png'
    if not os.path.exists(fn):
        yy, xx = np.mgrid[0:H, 0:W]
        d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        a = (np.clip((d - 0.45) / 1.0, 0, 1) ** 1.5 * 235).astype(np.uint8)
        im = np.zeros((H, W, 4), np.uint8); im[..., 3] = a
        cv2.imwrite(fn, im)
    p = skia.Paint(); p.setAlphaf(clamp(strength))
    c.drawImage(load_img(fn), 0, 0, SAMP_FAST, p)

def bottom_shade(c, a=255, h=420):
    p = skia.Paint()
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, H - h), skia.Point(0, H)], [C('#000000', 0), C('#000000', int(a * 0.8))]))
    c.drawRect(skia.Rect.MakeXYWH(0, H - h, W, h), p)

def left_shade(c, a=255, w=1100):
    p = skia.Paint()
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(w, 0)], [C('#000000', int(a * 0.75)), C('#000000', 0)]))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, w, H), p)

# ------------------------------------------------------------------ graded images
GRADED = {}
def graded(name, grade='sat'):
    key = (name, grade)
    if key in GRADED: return GRADED[key]
    path = name if '/' in name else f'{S}/assets/sat/{name}.png'
    fn = f'{CACHE}/g_{hashlib.md5((path + grade + "v5").encode()).hexdigest()[:14]}.png'
    if not os.path.exists(fn):
        im = cv2.imread(path, cv2.IMREAD_COLOR).astype(np.float32) / 255
        lo = np.percentile(im, 0.6, axis=(0, 1)); hi = np.percentile(im, 99.6, axis=(0, 1))
        lo = 0.5 * lo + 0.5 * lo.mean(); hi = 0.5 * hi + 0.5 * hi.mean()   # half-neutralise colour cast
        im = np.clip((im - lo) / (hi - lo + 1e-6), 0, 1)
        g = im.mean(2, keepdims=True)
        if grade in ('sat', 'satdim', 'satdark'):
            sat = float(np.clip(0.22 / max(1e-3, float(np.abs(im - g).mean()) * 4), 0.45, 0.8))
            im = g + (im - g) * sat
            im = im ** 1.1
            im = im * np.array([0.95, 0.99, 1.03])        # BGR: slightly warm
            im = 0.5 + (im - 0.5) * 1.08
            if grade == 'satdim': im *= 0.62
            if grade == 'satdark': im *= 0.38
        elif grade == 'cool':
            im = g + (im - g) * 0.85
            im = im ** 1.05 * 0.95
        elif grade in ('bw', 'bwdark'):
            im = np.repeat(g, 3, 2) ** 1.1
            im = 0.5 + (im - 0.5) * 1.25
            if grade == 'bwdark': im *= 0.45
        elif grade == 'night':
            im = np.repeat(g, 3, 2) ** 1.4 * np.array([1.0, 0.75, 0.55]) * 0.5
        elif grade == 'blur':
            im = cv2.GaussianBlur(im, (0, 0), 14) * 0.32
        im = np.clip(im, 0, 1)
        h0, w0 = im.shape[:2]
        if w0 < 2400:   # upscale once for crisp zooms
            s = 2400 / w0
            im = cv2.resize(im, (int(w0 * s), int(h0 * s)), interpolation=cv2.INTER_CUBIC)
            bl = cv2.GaussianBlur(im, (0, 0), 1.2)
            im = np.clip(im + (im - bl) * 0.6, 0, 1)
        cv2.imwrite(fn, (im * 255).astype(np.uint8))
    img = load_img(fn, maxdim=4000)
    GRADED[key] = img
    return img

def sat_meta(name):
    fn = f'{S}/assets/sat/{name}.json'
    return json.load(open(fn)) if os.path.exists(fn) else {}

class ImgCam:
    """cover-fit an image with zoom around a centre point (image fractions)."""
    def __init__(self, img, zoom, cx, cy, rot=0.0):
        iw, ih = img.width(), img.height()
        s = max(W / iw, H / ih) * zoom
        self.s, self.iw, self.ih = s, iw, ih
        dw, dh = iw * s, ih * s
        # keep the frame inside the image
        hx, hy = (W / 2) / dw, (H / 2) / dh
        self.cx = clamp(cx, hx, 1 - hx); self.cy = clamp(cy, hy, 1 - hy)
        self.img = img; self.rot = rot
    def to_screen(self, u, v):
        x = W / 2 + (u - self.cx) * self.iw * self.s
        y = H / 2 + (v - self.cy) * self.ih * self.s
        if self.rot:
            r = math.radians(self.rot); dx, dy = x - W / 2, y - H / 2
            x = W / 2 + dx * math.cos(r) - dy * math.sin(r); y = H / 2 + dx * math.sin(r) + dy * math.cos(r)
        return x, y
    def draw(self, c, a=255):
        x0 = W / 2 - self.cx * self.iw * self.s
        y0 = H / 2 - self.cy * self.ih * self.s
        c.save()
        if self.rot:
            c.translate(W / 2, H / 2); c.rotate(self.rot); c.translate(-W / 2, -H / 2)
        draw_img(c, self.img, x0, y0, self.iw * self.s, self.ih * self.s, a, SAMP)
        c.restore()

# ------------------------------------------------------------------ labels
def pin(c, x, y, a=255, color=ORANGE, r=6, pulse_t=None):
    if pulse_t is not None:
        k = (pulse_t % 1.6) / 1.6
        c.drawCircle(x, y, r + 26 * k, paint(color, a * 0.6 * (1 - k), 'stroke', 2))
    c.drawCircle(x, y, r + 3, paint('#000000', a * 0.5, blur=3))
    c.drawCircle(x, y, r, paint(color, a))

def label(c, x, y, s, sub=None, a=255, side='r', size=30, color=WHITE, subcolor=ORANGE, dot=True, lead=None, dotcolor=ORANGE, t=None):
    """point label: dot at (x,y), text to the side; optional leader line offset lead=(dx,dy)"""
    if a <= 1: return
    if dot: pin(c, x, y, a, dotcolor, 5.5)
    tx, ty = x, y
    if lead:
        dx, dy = lead
        k = 1.0
        c.drawLine(x, y, x + dx * k, y + dy * k, paint('#FFFFFF', a * 0.85, 'stroke', 1.6))
        tx, ty = x + dx, y + dy
    f = F_title(size, 500)
    al = 'l' if side == 'r' else ('r' if side == 'l' else 'c')
    off = 14 if side == 'r' else (-14 if side == 'l' else 0)
    yy = ty + cap_height(f) / 2 if side in ('r', 'l') else ty - 16
    tracked(c, s.upper(), tx + off, yy, f, color, a, 0.6, al, shadow=230)
    if sub:
        fs = F_mono(14, 500)
        tracked(c, sub.upper(), tx + off, yy + 24, fs, subcolor, a, 1.2, al, shadow=230)

def lower_title(c, t, s, sub=None, at=0.0, a=255, size=64, color=WHITE, subcolor='#D8DDE2', x=70, y=None, lines=None):
    """big Oswald statement bottom-left (reference 'A TEXTILE PLANT.')"""
    k = prog(t, at, 0.45)
    if k <= 0: return
    al = a * smooth(k)
    rows = lines or [(s, color)]
    f = F_title(size, 500)
    lh = size * 1.12
    y = y if y is not None else H - 120 - (len(rows) - 1) * lh - (34 if sub else 0)
    dy = (1 - e_out(k)) * 18
    for i, (row, col) in enumerate(rows):
        tracked(c, row.upper(), x, y + i * lh + dy, f, col, al, 0.8, shadow=230)
    if sub:
        fs = F_body(22, 400)
        text(c, sub, x + 2, y + (len(rows) - 1) * lh + 44 + dy, fs, subcolor, 'l', a=al * 0.9, shadow=(0, 1, 3, 220))

def center_title(c, t, rows, at=0.0, a=255, sub=None, gap=1.15, y=None, subsize=17, subcolor=GRAYT, mono_sub=True):
    """rows: [(text, size, color)] centred block"""
    k = prog(t, at, 0.5)
    if k <= 0: return
    al = a * smooth(k)
    tot = sum(r[1] * gap for r in rows)
    yy = (y if y is not None else H / 2) - tot / 2
    sc = lerp(1.04, 1.0, e_out(k))
    c.save(); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
    for row in rows:
        s_, size, col = row[:3]
        w8 = row[3] if len(row) > 3 else 500
        f = F_title(size, w8)
        yy += size * gap
        tracked(c, s_, W / 2, yy - size * gap * 0.22, f, col, al, size * 0.012, 'c', shadow=200)
    if sub:
        fs = F_mono(subsize, 500) if mono_sub else F_body(subsize + 4)
        tracked(c, sub, W / 2, yy + 36, fs, subcolor, al * 0.9, 1.6 if mono_sub else 0, 'c')
    c.restore()

def box_mark(c, x0, y0, x1, y1, a=255, color=RED, label_=None, k=1.0):
    """red rectangle highlight that draws on"""
    if k <= 0: return
    p = skia.Path()
    per = 2 * ((x1 - x0) + (y1 - y0))
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
    L = per * k; p.moveTo(*pts[0]); acc = 0
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        seg = math.hypot(bx - ax, by - ay)
        if acc + seg >= L:
            r = (L - acc) / seg; p.lineTo(ax + (bx - ax) * r, ay + (by - ay) * r); break
        p.lineTo(bx, by); acc += seg
    c.drawPath(p, paint(color, a, 'stroke', 2.6))
    if label_ and k > 0.6:
        f = F_mono(15, 600)
        w = sum(f.measureText(ch) for ch in label_) + 1.4 * len(label_)
        c.drawRect(skia.Rect.MakeXYWH(x0, y0 - 30, w + 16, 26), paint(color, a * smooth((k - 0.6) / 0.4)))
        tracked(c, label_, x0 + 8, y0 - 11, f, WHITE, a * smooth((k - 0.6) / 0.4), 1.4)

def glow_line(c, pts, color=WHITE, width=4, a=255, glow=14, glow_color=None):
    if len(pts) < 2: return
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    gc = glow_color or color
    c.drawPath(p, paint(gc, a * 0.55, 'stroke', width * 3.2, blur=glow))
    c.drawPath(p, paint(gc, a * 0.8, 'stroke', width * 1.8, blur=glow * 0.35))
    c.drawPath(p, paint(color, a, 'stroke', width))

def dark_bg(c, t=0, base=BG, grid=True, glow=None):
    c.clear(C(base))
    if glow:
        gx, gy, col, r = glow
        p = skia.Paint()
        p.setShader(skia.GradientShader.MakeRadial(skia.Point(gx, gy), r, [C(col, 70), C(col, 0)]))
        c.drawRect(skia.Rect.MakeWH(W, H), p)
    if grid:
        pg = paint('#18202A', 120, 'stroke', 1)
        step = 64
        for x in range(0, W + step, step): c.drawLine(x, 0, x, H, pg)
        for y in range(0, H + step, step): c.drawLine(0, y, W, y, pg)
