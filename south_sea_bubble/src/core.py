import os, math, functools, hashlib, json
import numpy as np, cv2, skia

W, H, FPS = 1920, 1080, 30
WK = '/tmp/claude-0/s/318970908325/scratchpad/work2'
CACHE = f'{WK}/build/cache'
os.makedirs(CACHE, exist_ok=True)

GOLD = '#E3B85C'
GOLD2 = '#F5D78E'
CREAM = '#ECE3D2'
INK = '#1A1612'
WHITE = '#FFFFFF'

FONTS = {'cinzel': 'Cinzel.ttf', 'play': 'Playfair.ttf', 'gar': 'EBGaramond.ttf', 'gari': 'EBGaramondItalic.ttf',
         'corm': 'Cormorant.ttf', 'sans': 'OpenSans.ttf', 'anton': 'Anton-Regular.ttf'}


def C(h, a=255):
    h = h.lstrip('#')
    return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(max(0, min(255, a))))


_TF = {}
def font(name, size, wght=None):
    key = (name, wght)
    if key not in _TF:
        tf = skia.Typeface.MakeFromFile(f'{WK}/fonts/{FONTS[name]}')
        if wght is not None:
            coord = [skia.FontArguments.VariationPosition.Coordinate(0x77676874, float(wght))]
            coords = skia.FontArguments.VariationPosition.Coordinates(coord)
            pos = skia.FontArguments.VariationPosition(coords)
            args = skia.FontArguments(); args.setVariationDesignPosition(pos)
            _TF[('keep', key)] = (coord, coords, pos, args)
            tf = tf.makeClone(args)
        _TF[key] = tf
    f = skia.Font(_TF[key], size)
    f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


def paint(color=WHITE, a=255, stroke=0, blur=0):
    p = skia.Paint(AntiAlias=True)
    p.setColor(C(color, a))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke)
        p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def clamp(x, a=0., b=1.): return max(a, min(b, x))
def e_out(t): t = clamp(t); return 1 - (1 - t) ** 3
def e_io(t): t = clamp(t); return 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2
def e_sine(t): t = clamp(t); return 0.5 - 0.5 * math.cos(math.pi * t)
def prog(t, t0, d): return clamp((t - t0) / d) if d > 0 else float(t >= t0)


def text(c, s, x, y, f, color=WHITE, align='c', a=255, shadow=True, spacing=0, grad=None):
    if spacing:
        ws = [f.measureText(ch) + spacing for ch in s]
        w = sum(ws) - spacing
    else:
        w = f.measureText(s)
    x0 = x - w / 2 if align == 'c' else (x - w if align == 'r' else x)
    if a <= 0: return w
    def draw(p, dx=0, dy=0):
        if spacing:
            xx = x0
            for ch, cw in zip(s, ws):
                c.drawString(ch, xx + dx, y + dy, f, p); xx += cw
        else:
            c.drawString(s, x0 + dx, y + dy, f, p)
    if shadow:
        draw(paint('#000000', a * 0.75, blur=f.getSize() * 0.09), 0, f.getSize() * 0.04)
    p = paint(color, a)
    if grad:
        sz = f.getSize()
        p.setShader(skia.GradientShader.MakeLinear([(0, y - sz * 0.8), (0, y)], [C(grad[0], a), C(grad[1], a)]))
    draw(p)
    return w


def wrap(s, f, maxw):
    out, cur = [], ''
    for w_ in s.split():
        t = (cur + ' ' + w_).strip()
        if f.measureText(t) > maxw and cur: out.append(cur); cur = w_
        else: cur = t
    if cur: out.append(cur)
    return out


# ------------------------------------------------------------- images
def grade(img, kind):
    """img: float32 RGB 0..1"""
    if kind == 'sepia':
        g = img @ np.array([0.299, 0.587, 0.114], np.float32)
        tone = np.stack([g * 1.07 + 0.03, g * 0.95 + 0.015, g * 0.78], -1)
        img = np.clip(tone, 0, 1)
    elif kind == 'bw':
        g = img @ np.array([0.299, 0.587, 0.114], np.float32)
        img = np.stack([g * 1.0 + 0.01, g * 0.99 + 0.005, g * 0.95], -1)
    elif kind == 'warm':
        img = np.clip(img * np.array([1.06, 1.0, 0.9], np.float32) + np.array([0.015, 0.008, 0], np.float32), 0, 1)
    elif kind == 'cool':
        img = np.clip(img * np.array([0.93, 1.0, 1.07], np.float32), 0, 1)
    elif kind == 'dark':
        img = img * 0.55
    # gentle S-curve contrast
    img = np.clip(img, 0, 1)
    img = img + 0.08 * np.sin((img - 0.5) * math.pi) * 0.5
    return np.clip(img, 0, 1)


_IMC = {}
def load(path, kind='none', crop=None, maxw=2700):
    """returns uint8 RGB image, graded, cached"""
    key = (path, kind, tuple(crop) if crop else None, maxw)
    if key in _IMC: return _IMC[key]
    h = hashlib.md5(repr(key).encode()).hexdigest()[:14]
    fn = f'{CACHE}/im_{h}.jpg'
    if os.path.exists(fn):
        im = cv2.cvtColor(cv2.imread(fn), cv2.COLOR_BGR2RGB)
    else:
        im = cv2.imread(path, cv2.IMREAD_COLOR)
        if im is None: raise RuntimeError('cannot read ' + path)
        if crop:
            h0, w0 = im.shape[:2]; x, y, w, hh = crop
            im = im[int(y * h0):int((y + hh) * h0), int(x * w0):int((x + w) * w0)]
        h0, w0 = im.shape[:2]
        s = maxw / max(w0, h0 * 16 / 9)
        im = cv2.resize(im, (max(2, int(w0 * s)), max(2, int(h0 * s))), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LANCZOS4)
        if s > 1.25:  # restore some crispness on upscaled sources
            bl = cv2.GaussianBlur(im, (0, 0), 1.2 * min(s, 3))
            im = cv2.addWeighted(im, 1.6, bl, -0.6, 0)
        im = cv2.cvtColor(im, cv2.COLOR_BGR2RGB).astype(np.float32) / 255
        if kind != 'none': im = grade(im, kind)
        im = (im * 255).astype(np.uint8)
        cv2.imwrite(fn, cv2.cvtColor(im, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 93])
    if len(_IMC) > 60: _IMC.clear()
    _IMC[key] = im
    return im


def cover_affine(iw, ih, zoom, fx, fy):
    """matrix mapping source -> 1920x1080 so the image covers the frame scaled by zoom;
    fx, fy in 0..1 choose the focus (0=left/top, 1=right/bottom of available slack)"""
    s = max(W / iw, H / ih) * zoom
    sw, sh = iw * s, ih * s
    tx = -(sw - W) * fx
    ty = -(sh - H) * fy
    return np.array([[s, 0, tx], [0, s, ty]], np.float32)


MOVES = {
    'in': ((1.0, .5, .5), (1.13, .5, .5)),
    'out': ((1.14, .5, .5), (1.0, .5, .5)),
    'l2r': ((1.12, 0.1, .5), (1.12, 0.9, .5)),
    'r2l': ((1.12, 0.9, .5), (1.12, 0.1, .5)),
    'up': ((1.12, .5, 0.9), (1.12, .5, 0.1)),
    'down': ((1.12, .5, 0.1), (1.12, .5, 0.9)),
    'inl': ((1.0, .3, .5), (1.15, .2, .45)),
    'inr': ((1.0, .7, .5), (1.15, .8, .45)),
    'inup': ((1.0, .5, .4), (1.15, .5, .2)),
    'still': ((1.06, .5, .5), (1.09, .5, .5)),
}


def kb(img, u, move='in', focus=None):
    """Ken Burns frame. u in 0..1"""
    ih, iw = img.shape[:2]
    a, b = MOVES[move] if isinstance(move, str) else move
    if focus:  # shift both ends toward a focus point
        a = (a[0], focus[0], focus[1]); b = (b[0], focus[0], focus[1])
    k = e_sine(u) * 0.85 + u * 0.15
    z = a[0] + (b[0] - a[0]) * k
    fx = a[1] + (b[1] - a[1]) * k
    fy = a[2] + (b[2] - a[2]) * k
    M = cover_affine(iw, ih, z, fx, fy)
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def blurbg(path, kind='none', crop=None, dark=0.5):
    key = hashlib.md5(repr((path, kind, crop, dark)).encode()).hexdigest()[:14]
    fn = f'{CACHE}/bb_{key}.jpg'
    if os.path.exists(fn):
        return load(fn, 'none', maxw=2200)
    im = load(path, kind, crop, maxw=1200)
    ih, iw = im.shape[:2]
    M = cover_affine(iw, ih, 1.15, .5, .5)
    big = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    big = cv2.GaussianBlur(big, (0, 0), 28)
    big = (big.astype(np.float32) * dark).astype(np.uint8)
    cv2.imwrite(fn, cv2.cvtColor(big, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92])
    return load(fn, 'none', maxw=2200)


# ------------------------------------------------------------- video
class Vid:
    _open = {}

    def __init__(self, path):
        self.path = path
        cap = cv2.VideoCapture(path)
        self.fps = cap.get(cv2.CAP_PROP_FPS) or 30
        self.n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        self.cap = cap; self.pos = -1; self.last = None

    @classmethod
    def get(cls, path):
        if path not in cls._open:
            if len(cls._open) > 6:
                for k in list(cls._open)[:3]:
                    cls._open[k].cap.release(); del cls._open[k]
            cls._open[path] = Vid(path)
        return cls._open[path]

    def frame(self, tsec):
        idx = int(tsec * self.fps) % max(1, self.n - 2)
        if idx == self.pos and self.last is not None:
            return self.last
        if idx < 3 and self.pos > idx:
            self.cap.release(); self.cap = cv2.VideoCapture(self.path); self.pos = -1
        if idx != self.pos + 1:
            if idx <= self.pos or idx > self.pos + 40:
                self.cap.set(cv2.CAP_PROP_POS_FRAMES, idx); self.pos = idx - 1
            while self.pos + 1 < idx:
                self.cap.grab(); self.pos += 1
        ok, fr = self.cap.read()
        if not ok:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0); self.pos = -1
            ok, fr = self.cap.read()
            if not ok: return self.last
        self.pos = idx
        fr = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)
        if fr.shape[1] != W:
            fr = cv2.resize(fr, (W, int(fr.shape[0] * W / fr.shape[1])), interpolation=cv2.INTER_AREA)
        self.last = fr
        return fr


def vid_frame(path, tsec, u, zoom=(1.0, 1.1), kind='none', speed=1.0):
    fr = Vid.get(path).frame(tsec * speed)
    z = zoom[0] + (zoom[1] - zoom[0]) * u
    M = cover_affine(fr.shape[1], fr.shape[0], z, .5, .5)
    out = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if kind != 'none':
        out = fast_grade(out, kind)
    return out


_LUTS = {}
def fast_grade(img, kind):
    if kind not in _LUTS:
        x = np.arange(256, dtype=np.float32) / 255
        if kind == 'sepia':
            mats = np.array([[0.299 * 1.07, 0.587 * 1.07, 0.114 * 1.07], [0.299 * .95, 0.587 * .95, 0.114 * .95], [0.299 * .78, 0.587 * .78, 0.114 * .78]], np.float32)
            off = np.array([0.03, 0.015, 0.0]) * 255
        elif kind == 'bw':
            mats = np.array([[0.299, 0.587, 0.114], [0.299 * .99, 0.587 * .99, 0.114 * .99], [0.299 * .95, 0.587 * .95, 0.114 * .95]], np.float32); off = np.zeros(3)
        elif kind == 'warm':
            mats = np.diag([1.06, 1.0, 0.9]).astype(np.float32); off = np.array([4, 2, 0.])
        elif kind == 'cool':
            mats = np.diag([0.93, 1.0, 1.07]).astype(np.float32); off = np.zeros(3)
        else:
            mats = np.eye(3, dtype=np.float32) * 0.55; off = np.zeros(3)
        y = np.clip(x + 0.04 * np.sin((x - 0.5) * math.pi), 0, 1)
        lut = (y * 255).astype(np.uint8)
        _LUTS[kind] = (np.hstack([mats, off[:, None]]).astype(np.float32), lut)
    M, lut = _LUTS[kind]
    out = cv2.transform(img, M)
    return cv2.LUT(out, lut)


# ------------------------------------------------------------- finishing
_VIG = None
def vignette():
    global _VIG
    if _VIG is None:
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
        _VIG = (1 - 0.38 * np.clip(d - 0.55, 0, 1) ** 1.4)[..., None].astype(np.float32)
    return _VIG

_VU = None
def finish(fr, fi):
    global _VU, _GU
    if _VU is None:
        v = vignette()[..., 0]
        _VU = np.dstack([v, v, v]).astype(np.float32)
        rng = np.random.default_rng(5)
        _GU = [np.clip(128 + rng.normal(0, 9, (H // 2, W // 2, 1)), 0, 255).astype(np.uint8) for _ in range(6)]
        _GU = [cv2.resize(np.dstack([g, g, g]), (W, H), interpolation=cv2.INTER_NEAREST) for g in _GU]
    out = cv2.multiply(fr, _VU, dtype=cv2.CV_8U)
    return cv2.addWeighted(out, 1.0, _GU[fi % 6], 0.07, -0.07 * 128)

_GR = None
def grain(fi):
    global _GR
    if _GR is None:
        rng = np.random.default_rng(3)
        _GR = [cv2.GaussianBlur(rng.normal(0, 5.5, (H // 2, W // 2)).astype(np.float32), (0, 0), 0.6) for _ in range(6)]
        _GR = [cv2.resize(g, (W, H), interpolation=cv2.INTER_NEAREST)[..., None] for g in _GR]
    return _GR[fi % 6]


def to_skia(arr):
    rgba = np.dstack([arr, np.full(arr.shape[:2], 255, np.uint8)])
    return rgba


def draw_over(arr, fn):
    """run skia drawing fn(canvas) over an RGB uint8 frame"""
    rgba = np.ascontiguousarray(np.dstack([arr, np.full(arr.shape[:2], 255, np.uint8)]))
    surf = skia.Surface(rgba, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    with surf as c:
        fn(c)
    return rgba[..., :3]
