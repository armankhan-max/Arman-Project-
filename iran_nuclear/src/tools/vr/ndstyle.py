"""Shared look for the 'intelligence file' news-documentary style."""
import skia, numpy as np, math, os, cv2, functools, hashlib
from core import *

BG0 = '#0F1620'; BG1 = '#080B10'
OR = '#E9A13B'; ORD = '#8C5A1E'; CY = '#5CC6DA'; RD = '#E2493F'; CR = '#ECE4D0'; TXT = '#E9EDF0'; MUT = '#7D8A99'; INKC = '#1C1A17'
COLS = {'orange': OR, 'cyan': CY, 'red': RD, 'white': TXT, 'gray': '#9AA4AE', 'cream': CR}
def col(c): return COLS.get(c, c)

_DBG = {}
def dark_bg(c, t=0, cx=W * 0.5, cy=H * 0.45):
    if 'img' not in _DBG:
        surf = skia.Surface(W, H); cc = surf.getCanvas()
        p = skia.Paint()
        p.setShader(skia.GradientShader.MakeRadial(skia.Point(cx, cy), 1250, [C('#141D29'), C(BG1)]))
        cc.drawRect(skia.Rect.MakeWH(W, H), p)
        _DBG['img'] = surf.makeImageSnapshot()
    c.drawImage(_DBG['img'], 0, 0)

def tracked(c, s, x, y, f, color=TXT, a=255, track=0.12, align='l'):
    """letter-spaced text (mono labels)"""
    size = f.getSize(); sp = size * track
    widths = [f.measureText(ch) for ch in s]
    tw = sum(widths) + sp * max(0, len(s) - 1)
    if align == 'c': x -= tw / 2
    elif align == 'r': x -= tw
    p = paint(color, a)
    for ch, wd in zip(s, widths):
        c.drawString(ch, x, y, f, p); x += wd + sp
    return tw

def tracked_w(s, f, track=0.12):
    return sum(f.measureText(ch) for ch in s) + f.getSize() * track * max(0, len(s) - 1)

def mono(size, w=500): return font('mono', size, w)
def osw(size, w=600): return font('oswald', size, w)
def cond(size, w=700): return font('cond', size, w)

def grain(c, t, a=1.0):
    pass   # applied in post()

def vignette(c, strength=1.0):
    pass   # applied in post()

_POST = {}
def post(a, t):
    """a: HxWx4 uint8 RGBA (modified in place) -> vignette + film grain"""
    if not _POST:
        yy, xx = np.mgrid[0:H, 0:W]
        d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        v = np.clip((d - 0.5) / 0.95, 0, 1) ** 1.7 * 0.62
        m = (255 * (1 - v)).astype(np.uint8)
        _POST['vig'] = np.ascontiguousarray(np.repeat(m[..., None], 4, axis=2))
        _POST['vig'][..., 3] = 255
        rng = np.random.default_rng(7); ns = []
        for i in range(6):
            n = rng.normal(0, 4.2, (H // 2, W // 2)).astype(np.float32)
            n = cv2.resize(n, (W, H), interpolation=cv2.INTER_NEAREST)
            pos = np.clip(n, 0, 255).astype(np.uint8); neg = np.clip(-n, 0, 255).astype(np.uint8)
            pos4 = np.zeros((H, W, 4), np.uint8); neg4 = np.zeros((H, W, 4), np.uint8)
            for ch in range(3): pos4[..., ch] = pos; neg4[..., ch] = neg
            ns.append((pos4, neg4))
        _POST['noise'] = ns
    cv2.multiply(a, _POST['vig'], dst=a, scale=1 / 255)
    pos, neg = _POST['noise'][int(t * 24) % 6]
    cv2.add(a, pos, dst=a); cv2.subtract(a, neg, dst=a)
    return a

def fade_in(t, d=0.35): return e_out(prog(t, 0, d))

def hud(c, shot, a=200):
    """tiny corner labels like an intelligence file"""
    f = mono(15, 500)
    ch = shot.get('chapter', '')
    if ch: tracked(c, ch, 40, 44, f, MUT, a, 0.18)
    src = shot.get('src_line')
    if src:
        c.drawRect(skia.Rect.MakeXYWH(40, H - 46, 8, 8), paint(ORD if 'MAP' in src else '#55606C', a))
        tracked(c, src, 58, H - 38, mono(14, 500), '#5E6A77', a, 0.2)

def tag_box(c, s, t, color=RD, x=None, y=36):
    f = mono(16, 500)
    w = tracked_w(s, f, 0.16)
    x = W - 40 - w - 24 if x is None else x
    a = 255 * fade_in(t - 0.2, 0.4)
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w + 24, 32), 3, 3)
    c.drawRRect(rr, paint(color, a * 0.8, 'stroke', 1.6))
    tracked(c, s, x + 12, y + 22, f, color, a * 0.9, 0.16)

def caption(c, t, s, sub=None, x=70, y=H - 120, size=58, t0=0.25):
    if not s: return
    k = e_out(prog(t, t0, 0.6))
    a = 255 * k
    f = osw(size, 600)
    c.save(); c.translate(0, (1 - k) * 18)
    text(c, s, x, y, f, TXT, 'l', a=a, shadow=(0, 2, 8, 160))
    if sub:
        tracked(c, sub, x + 2, y + 40, mono(18, 500), '#A8B1BA', a * 0.9, 0.16)
    c.restore()

def credit_line(c, s, a=170):
    if s: tracked(c, s, W - 40, H - 30, mono(13, 500), '#8E99A4', a, 0.1, 'r')

def typewriter(s, t, t0, dur):
    n = int(len(s) * clamp((t - t0) / max(dur, 0.01)))
    return s[:n], n < len(s)

def cream_card(c, x, y, w, h, rot=-0.8, a=255):
    c.save(); c.translate(x + w / 2, y + h / 2); c.rotate(rot); c.translate(-w / 2, -h / 2)
    c.drawRect(skia.Rect.MakeXYWH(6, 26, w, h), paint('#000000', 150 * a / 255, blur=28))
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(w, h)], [C('#EFE7D3', int(a)), C('#E6DCC4', int(a))]))
    c.drawRect(skia.Rect.MakeWH(w, h), p)
    return  # caller must c.restore()

def sat_grade(path, warm=True):
    """sepia/desaturated satellite look, cached"""
    key = hashlib.md5((path + str(warm)).encode()).hexdigest()[:12]
    fn = f'{CACHE}/sat_{key}.png'
    if not os.path.exists(fn):
        im = cv2.imread(path, cv2.IMREAD_COLOR).astype(np.float32) / 255
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
        g = np.clip((g - np.percentile(g, 1)) / (np.percentile(g, 99.5) - np.percentile(g, 1) + 1e-6), 0, 1)
        g = g ** 1.15
        if warm:
            lo = np.array([0.07, 0.10, 0.14]); hi = np.array([0.80, 0.88, 0.95])  # BGR: dark brown -> warm cream
        else:
            lo = np.array([0.16, 0.11, 0.07]); hi = np.array([0.95, 0.90, 0.84])
        tone = lo + (hi - lo) * g[..., None]
        out = 0.78 * tone + 0.22 * im
        # upscale for smoother push-ins
        h0, w0 = out.shape[:2]
        s = max(1.0, 2600 / w0)
        out = cv2.resize(out, (int(w0 * s), int(h0 * s)), interpolation=cv2.INTER_CUBIC)
        out = cv2.GaussianBlur(out, (0, 0), 0.6)
        cv2.imwrite(fn, np.clip(out * 255, 0, 255).astype(np.uint8))
    return load_img(fn)

def blur_bg(path, dark=0.45):
    return bg_variant(path, 'blur', None, dark)
