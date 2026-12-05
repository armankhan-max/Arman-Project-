import numpy as np, math, random, json, os, sys, subprocess, functools
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance, ImageChops

S = os.environ.get('SCR', '/tmp/claude-0/s/564541579254/scratchpad')
W, H = 1920, 1080
FPS = 30
RED = (214, 32, 39); YEL = (255, 204, 0); CREAM = (241, 233, 216); WHITE = (244, 242, 236)
DARK = (14, 11, 13); GREY = (125, 122, 128); GREEN = (80, 255, 120)
FD = S + '/fonts/'
FONTS = dict(anton=FD + 'Anton-Regular.ttf', bebas=FD + 'BebasNeue-Regular.ttf', type=FD + 'SpecialElite-Regular.ttf',
             courier=FD + 'CourierPrime-Bold.ttf', inter='/usr/share/fonts/opentype/inter/Inter-Bold.otf',
             interm='/usr/share/fonts/opentype/inter/Inter-Medium.otf', serif=FD + 'PlayfairDisplay.ttf',
             old=FD + 'OldStandard-Bold.ttf', oswald=FD + 'Oswald.ttf', black=FD + 'ArchivoBlack-Regular.ttf')

@functools.lru_cache(maxsize=None)
def F(name, size):
    f = ImageFont.truetype(FONTS[name], int(size))
    if name in ('serif', 'oswald'):
        try: f.set_variation_by_name('Bold' if name == 'oswald' else 'Black')
        except Exception: pass
    return f

def clamp(x, a=0., b=1.): return max(a, min(b, x))
def prog(t, a, b): return clamp((t - a) / max(1e-6, (b - a)))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eio(x): x = clamp(x); return x * x * (3 - 2 * x)
def back(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

# ---------------------------------------------------------------- caches
_cache = {}
def cached(key, fn):
    if key not in _cache: _cache[key] = fn()
    return _cache[key]

def text_img(text, font, size, fill=WHITE, stroke=0, sfill=(0, 0, 0), shadow=True, spacing=0):
    key = ('txt', text, font, size, fill, stroke, sfill, shadow, spacing)
    def mk():
        f = F(font, size)
        if spacing:
            ws = [f.getlength(c) + spacing for c in text]; tw = int(sum(ws)) + 2 * stroke + 20
        else:
            tw = int(f.getlength(text)) + 2 * stroke + 20
        asc, desc = f.getmetrics(); th = asc + desc + 2 * stroke + 20
        pad = 30 if shadow else 0
        im = Image.new('RGBA', (tw + pad * 2, th + pad * 2), (0, 0, 0, 0))
        def draw_on(d, col, off=(0, 0), sw=stroke):
            if spacing:
                x = pad + 10 + stroke + off[0]
                for c in text:
                    d.text((x, pad + 10 + stroke + off[1]), c, font=f, fill=col, stroke_width=sw, stroke_fill=col if col != fill else sfill)
                    x += f.getlength(c) + spacing
            else:
                d.text((pad + 10 + stroke + off[0], pad + 10 + stroke + off[1]), text, font=f, fill=col, stroke_width=sw, stroke_fill=col if col != fill else sfill)
        if shadow:
            sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); draw_on(ImageDraw.Draw(sh), (0, 0, 0, 170), (0, 8), stroke + 2)
            sh = sh.filter(ImageFilter.GaussianBlur(10)); im = Image.alpha_composite(im, sh)
        draw_on(ImageDraw.Draw(im), fill)
        bb = im.getbbox() or (0, 0, 1, 1)
        return im.crop(bb)
    return cached(key, mk)

def set_alpha(im, a):
    if a >= 0.999: return im
    im = im.copy(); al = im.getchannel('A').point(lambda v: int(v * a)); im.putalpha(al); return im

def paste(base, im, cx, cy, scale=1.0, alpha=1.0, rot=0.0, anchor='c'):
    if alpha <= 0.003 or scale <= 0.01: return
    if abs(scale - 1) > 1e-3:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    if rot: im = im.rotate(rot, Image.BICUBIC, expand=True)
    im = set_alpha(im, alpha)
    if anchor == 'c': x, y = int(cx - im.width / 2), int(cy - im.height / 2)
    elif anchor == 'l': x, y = int(cx), int(cy - im.height / 2)
    elif anchor == 'r': x, y = int(cx - im.width), int(cy - im.height / 2)
    elif anchor == 'tl': x, y = int(cx), int(cy)
    base.alpha_composite(im, (x, y)) if (x >= 0 and y >= 0 and x + im.width <= base.width and y + im.height <= base.height) else _safe_comp(base, im, x, y)

def _safe_comp(base, im, x, y):
    l = Image.new('RGBA', base.size, (0, 0, 0, 0)); l.paste(im, (x, y)); base.alpha_composite(l)

def pill(text, bg=YEL, fg=(15, 15, 15), size=44, font='anton', padx=26, pady=10, radius=10):
    key = ('pill', text, bg, fg, size, font)
    def mk():
        t = text_img(text, font, size, fg, shadow=False)
        w, h = t.width + padx * 2, t.height + pady * 2
        im = Image.new('RGBA', (w + 30, h + 30), (0, 0, 0, 0))
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((15, 21, 15 + w, 21 + h), radius, fill=(0, 0, 0, 150))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(6)))
        ImageDraw.Draw(im).rounded_rectangle((15, 15, 15 + w, 15 + h), radius, fill=bg)
        im.alpha_composite(t, (15 + padx, 15 + pady)); return im
    return cached(key, mk)

# ---------------------------------------------------------------- backgrounds / post
def make_bg(kind='dark'):
    def mk():
        y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
        top = np.array([28, 18, 22]) if kind != 'black' else np.array([10, 10, 12])
        bot = np.array([8, 6, 8])
        g = top[None, None, :] * (1 - y[..., None]) + bot[None, None, :] * y[..., None]
        g = np.broadcast_to(g, (H, W, 3)).copy()
        r = np.sqrt((x - 0.5) ** 2 * 1.0 + (y - 0.45) ** 2 * 1.6)
        glow = np.clip(1 - r * 1.5, 0, 1) ** 2
        col = np.array([90, 14, 20]) if kind == 'red' else np.array([45, 16, 22])
        if kind == 'green': col = np.array([10, 60, 25])
        if kind == 'blue': col = np.array([10, 30, 60])
        g += glow[..., None] * col[None, None, :]
        im = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).convert('RGBA')
        if kind != 'black':
            gl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(gl)
            for xx in range(0, W, 64): d.line((xx, 0, xx, H), fill=(255, 255, 255, 9))
            for yy in range(0, H, 64): d.line((0, yy, W, yy), fill=(255, 255, 255, 9))
            im = Image.alpha_composite(im, gl)
        return im
    return cached(('bg', kind), mk)

def bg(kind='dark'): return make_bg(kind).copy()

_rng = np.random.default_rng(7)
GRAIN = [(_rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32)) for _ in range(8)]
def _vig():
    y = np.linspace(-1, 1, H)[:, None]; x = np.linspace(-1, 1, W)[None, :]
    r = np.sqrt(x ** 2 * 0.9 + y ** 2 * 1.1)
    return (1 - np.clip((r - 0.55) / 0.9, 0, 1) ** 1.6 * 0.62).astype(np.float32)[..., None]
VIG = _vig()

def post(img, fi, zoom=1.0, grain=9.0, shake=(0, 0), flash=0.0, tint=None):
    if img.mode != 'RGB': img = img.convert('RGB')
    if zoom != 1.0 or shake != (0, 0):
        if shake != (0, 0): zoom = max(zoom, 1.04)
        cw, ch = W / zoom, H / zoom
        x0 = min(max(0, (W - cw) / 2 + shake[0]), W - cw); y0 = min(max(0, (H - ch) / 2 + shake[1]), H - ch)
        img = img.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
    a = np.asarray(img).astype(np.float32)
    g = GRAIN[fi % 8]; g = np.repeat(np.repeat(g, 2, 0), 2, 1)
    a = a * VIG + g[..., None] * grain
    fl = 1.0 + (0.035 if (fi * 7919) % 23 == 0 else 0) - (0.03 if (fi * 104729) % 31 == 0 else 0)
    a *= fl
    if tint is not None: a = a * (1 - tint[1]) + np.array(tint[0], np.float32) * tint[1]
    if flash > 0: a = a * (1 - flash) + 255 * flash
    return np.clip(a, 0, 255).astype(np.uint8)

# ---------------------------------------------------------------- images
IMGMAP = json.load(open(S + '/code/imgmap.json')) if os.path.exists(S + '/code/imgmap.json') else {}
META = json.load(open(S + '/img/meta.json')) if os.path.exists(S + '/img/meta.json') else {}

def load_photo(name, w, h, grade=True):
    def mk():
        fn = IMGMAP.get(name)
        if not fn or not os.path.exists(S + '/img/' + fn): return None
        im = Image.open(S + '/img/' + fn).convert('RGB')
        im = ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(0.5, 0.4))
        if grade:
            im = ImageEnhance.Color(im).enhance(0.8); im = ImageEnhance.Contrast(im).enhance(1.12)
            a = np.asarray(im).astype(np.float32)
            a = a * np.array([1.02, 0.98, 0.94]) * 0.92
            im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
        return im
    return cached(('photo', name, w, h, grade), mk)

def credit(name):
    fn = IMGMAP.get(name); m = META.get(fn or '', {})
    if not m: return None
    a = m.get('artist', '') or 'Unknown'
    a = a.replace('\n', ' ')[:40]
    return f"Image: {a} / " + ("Internet Archive" if "Prelinger" in a else "Wikimedia Commons") + f" ({m.get('lic', '')})"

def draw_credit(base, name):
    c = credit(name)
    if c: paste(base, text_img(c, 'interm', 20, (200, 200, 200), shadow=False), W - 30, H - 30, alpha=0.55, anchor='r')

def photo_card(name, w, h, t, d, border=14, kb=True):
    src = load_photo(name, int(w * 1.12), int(h * 1.12))
    if src is None: return None
    p = t / max(d, 0.1)
    ox = int((src.width - w) * (0.15 + 0.7 * p)); oy = int((src.height - h) * 0.5)
    if kb:
        s = 1.0 + 0.08 * p
        cw, ch = w / s, h / s
        cx, cy = src.width / 2 + (p - 0.5) * 30, src.height / 2
        crop = src.resize((w, h), Image.BILINEAR, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2))
    else:
        crop = src.crop((ox, oy, ox + w, oy + h))
    card = Image.new('RGBA', (w + border * 2 + 60, h + border * 2 + 60), (0, 0, 0, 0))
    sh = Image.new('RGBA', card.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((30, 42, 30 + w + border * 2, 42 + h + border * 2), fill=(0, 0, 0, 190))
    card = Image.alpha_composite(card, sh.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(card).rectangle((30, 30, 30 + w + border * 2, 30 + h + border * 2), fill=(236, 232, 224))
    card.paste(crop, (30 + border, 30 + border))
    return card

# ---------------------------------------------------------------- reusable pieces
def tape_strip(length, h=70, offset=0, text=None):
    key = ('tape', length, h, text)
    def mk():
        L = length + 400
        im = Image.new('RGBA', (L, h), YEL + (255,)); d = ImageDraw.Draw(im)
        for x in range(-h, L + h, 90):
            d.polygon([(x, h), (x + 45, h), (x + 45 + h, 0), (x + h, 0)], fill=(18, 18, 18, 255))
        if text:
            f = F('anton', int(h * 0.62)); x = 40
            while x < L:
                tw = f.getlength(text)
                d.rectangle((x - 16, 6, x + tw + 16, h - 6), fill=YEL)
                d.text((x, h * 0.12), text, font=f, fill=(15, 15, 15)); x += tw + 380
        sh = Image.new('RGBA', (L, h + 40), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 24, L, h + 24), fill=(0, 0, 0, 160))
        sh = sh.filter(ImageFilter.GaussianBlur(8)); sh.alpha_composite(im, (0, 10)); return sh
    im = cached(key, mk)
    o = int(offset) % 360
    return im.crop((o, 0, o + length, im.height))

def stamp_img(text, color=RED, size=150, sub=None):
    key = ('stamp', text, color, size, sub)
    def mk():
        f = F('anton', size); tw = int(f.getlength(text)); asc, desc = f.getmetrics()
        pad = 40; w = tw + pad * 2; h = asc + desc + pad
        if sub: h += int(size * 0.35)
        im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((10, 10, 10 + w, 10 + h), 14, outline=color + (255,), width=12)
        d.text((10 + pad, 10 + pad * 0.3), text, font=f, fill=color + (255,))
        if sub:
            fs = F('bebas', int(size * 0.3)); sw = fs.getlength(sub)
            d.text((10 + w / 2 - sw / 2, 10 + h - size * 0.42), sub, font=fs, fill=color + (255,))
        rng = np.random.default_rng(len(text) * 31)
        m = (rng.random((im.height, im.width)) > 0.12).astype(np.uint8) * 255
        m = Image.fromarray(m).filter(ImageFilter.GaussianBlur(1.2)).point(lambda v: 255 if v > 150 else int(v * 0.6))
        al = ImageChops.multiply(im.getchannel('A'), m); im.putalpha(al)
        return im
    return cached(key, mk)

def stamp_anim(base, text, t, t0, cx, cy, rot=-8, size=150, color=RED, sub=None):
    if t < t0: return 0
    p = prog(t, t0, t0 + 0.22)
    sc = 2.6 - 1.6 * eo(p)
    paste(base, stamp_img(text, color, size, sub), cx, cy, scale=sc, alpha=clamp(p * 2), rot=rot)
    return clamp(1 - (t - t0) / 0.35) if t - t0 < 0.35 else 0

def title_top(base, text, t, color=YEL, y=110, size=78):
    p = eo(prog(t, 0.05, 0.45))
    paste(base, text_img(text, 'anton', size, color, shadow=True), W / 2, y - 30 * (1 - p), alpha=p)

def kicker(base, text, t, y=90):
    p = eo(prog(t, 0, 0.4))
    im = text_img(text, 'bebas', 46, (230, 230, 230), shadow=False, spacing=4)
    bw = int((im.width + 60) * p)
    d = ImageDraw.Draw(base); d.rectangle((W / 2 - bw / 2, y - 34, W / 2 + bw / 2, y + 30), fill=(18, 14, 16, 230))
    d.rectangle((W / 2 - bw / 2, y - 34, W / 2 - bw / 2 + 8, y + 30), fill=RED)
    if p > 0.6: paste(base, im, W / 2 + 4, y, alpha=prog(p, 0.6, 1))

def tags_row(base, tags, t, start, y, gap=24, step=0.25):
    ims = [pill(tg, YEL if i % 2 == 0 else RED, (15, 15, 15) if i % 2 == 0 else WHITE, 40) for i, tg in enumerate(tags)]
    tot = sum(i.width for i in ims) + gap * (len(ims) - 1); x = W / 2 - tot / 2
    for i, im in enumerate(ims):
        p = prog(t, start + i * step, start + i * step + 0.3)
        paste(base, im, x + im.width / 2, y + 20 * (1 - eo(p)), scale=0.7 + 0.3 * back(p), alpha=clamp(p * 3))
        x += im.width + gap

def fmt_num(v): return f"{int(round(v)):,}"

def silhouette(w, h, col=(60, 58, 62)):
    key = ('sil', w, h, col)
    def mk():
        im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        hr = w * 0.22
        d.ellipse((w / 2 - hr, h * 0.12, w / 2 + hr, h * 0.12 + hr * 2.3), fill=col)
        d.rectangle((w / 2 - hr * 0.45, h * 0.12 + hr * 2.0, w / 2 + hr * 0.45, h * 0.12 + hr * 2.6), fill=col)
        d.rounded_rectangle((w * 0.08, h * 0.12 + hr * 2.45, w * 0.92, h * 1.2), int(w * 0.25), fill=col)
        return im
    return cached(key, mk)

def icon(kind, s, col):
    key = ('icon', kind, s, col)
    def mk():
        im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        if kind in ('person', 'baby'):
            hr = s * (0.2 if kind == 'person' else 0.24)
            d.ellipse((s / 2 - hr, s * 0.05, s / 2 + hr, s * 0.05 + 2 * hr), fill=col)
            top = s * 0.05 + 2 * hr + s * 0.04
            d.rounded_rectangle((s * 0.2, top, s * 0.8, s * 0.98), int(s * 0.18), fill=col)
        elif kind == 'bottle':
            d.rectangle((s * 0.42, s * 0.05, s * 0.58, s * 0.3), fill=col)
            d.rounded_rectangle((s * 0.28, s * 0.28, s * 0.72, s * 0.98), int(s * 0.12), fill=col)
        return im
    return cached(key, mk)

# ---------------------------------------------------------------- scene types
def sc_cold_open(t, d, p, fi):
    b = bg('black'); lines = p['lines']
    for i, ln in enumerate(lines):
        t0 = 0.2 + i * 1.3; n = int(clamp((t - t0) / 0.9) * len(ln))
        if n <= 0: continue
        s = ln[:n]; im = text_img(s, 'courier', 50, (225, 225, 220), shadow=False)
        full = text_img(ln, 'courier', 50, (225, 225, 220), shadow=False)
        paste(b, im, W / 2 - full.width / 2, H / 2 - 50 + i * 90, anchor='l')
        if n < len(ln) or (int(t * 3) % 2 == 0 and i == len(lines) - 1):
            ImageDraw.Draw(b).rectangle((W / 2 - full.width / 2 + im.width + 6, H / 2 - 50 + i * 90 - 26, W / 2 - full.width / 2 + im.width + 30, H / 2 - 50 + i * 90 + 26), fill=(225, 225, 220))
    return b, dict(grain=12, zoom=1.0)

def sc_title(t, d, p, fi):
    b = bg('red')
    off = t * 60
    for k, (y, rot) in enumerate([(130, 4), (H - 130, -4)]):
        st = tape_strip(W + 400, 64, off if k == 0 else -off, 'DO NOT DRINK')
        pp = eo(prog(t, 0.0, 0.5))
        paste(b, st, W / 2 + (1 - pp) * (W if k == 0 else -W), y, rot=rot)
    p1 = eo(prog(t, 0.15, 0.5)); paste(b, text_img('THE DEADLIEST', 'anton', 120, WHITE), W / 2, 330 - 40 * (1 - p1), alpha=p1)
    p2 = prog(t, 0.35, 0.6)
    sc = 1.6 - 0.6 * back(p2)
    gl = (fi % 9 == 0 and t < d - 0.3)
    big = text_img('DRINKS', 'anton', 300, RED, stroke=4, sfill=(60, 0, 0))
    if gl:
        paste(b, text_img('DRINKS', 'anton', 300, (0, 220, 255), shadow=False), W / 2 - 14, 560, scale=sc, alpha=0.5 * p2)
    paste(b, big, W / 2 + (10 if gl else 0), 560, scale=sc, alpha=clamp(p2 * 2))
    p3 = eo(prog(t, 0.6, 0.9)); paste(b, text_img('EVER SOLD', 'anton', 120, WHITE), W / 2, 800 + 40 * (1 - p3), alpha=p3)
    fl = clamp(1 - (t - 0.35) / 0.25) * 0.5 if t > 0.35 else 0
    return b, dict(flash=fl, zoom=1.0 + 0.04 * t / d)

def sc_case_card(t, d, p, fi):
    b = Image.new('RGBA', (W, H), CREAM + (255,))
    # paper texture lines
    tex = cached('cardtex', lambda: Image.fromarray((np.random.default_rng(3).normal(0, 6, (H, W))).clip(-20, 20).astype(np.int8).astype(np.uint8)))
    pr = eo(prog(t, 0, 0.35))
    xe = int(-900 + (860 + 900) * pr)
    d_ = ImageDraw.Draw(b)
    d_.polygon([(0, 0), (xe + 120, 0), (xe - 60, H), (0, H)], fill=RED)
    num = text_img(f"#{p['num']}", 'anton', 420, WHITE, stroke=0)
    pn = prog(t, 0.2, 0.45)
    paste(b, num, xe / 2 + 10 - 30, H / 2 - 40, scale=1.4 - 0.4 * back(pn), alpha=clamp(pn * 2.5))
    rx = 960
    p1 = eo(prog(t, 0.35, 0.7))
    paste(b, text_img('CASE FILE', 'bebas', 60, (70, 60, 60), shadow=False, spacing=6), rx, 300, alpha=p1, anchor='l')
    nm = text_img(p['name'], 'anton', 150 if len(p['name']) < 12 else 120, (22, 18, 20), shadow=False)
    paste(b, nm, rx - 40 * (1 - p1), 420, alpha=p1, anchor='l')
    p2 = eo(prog(t, 0.55, 0.9))
    cr = text_img(p['crime'], 'anton', 64, RED, shadow=False)
    sc = min(1.0, 880 / cr.width)
    paste(b, cr, rx - 40 * (1 - p2), 545, scale=sc, alpha=p2, anchor='l')
    d_.rectangle((rx, 600, rx + int(820 * p2), 606), fill=(22, 18, 20))
    p3 = prog(t, 0.8, 1.1)
    paste(b, pill(p['years'], (22, 18, 20), WHITE, 46), rx + 10, 670, alpha=clamp(p3 * 2), scale=0.8 + 0.2 * back(p3), anchor='l')
    st = tape_strip(W + 300, 76, t * 120, None)
    paste(b, st, W / 2, H - 70 + 120 * (1 - eo(prog(t, 0.1, 0.5))))
    fl = clamp(1 - t / 0.18) * 0.8
    out = prog(t, d - 0.25, d)
    return b, dict(flash=max(fl, out * 0.9), zoom=1.0 + 0.03 * t / d, grain=6)

def sc_photo(t, d, p, fi):
    b = bg('dark')
    title_top(b, p['title'], t)
    card = photo_card(p['img'], 1060, 640, t, d)
    pp = eo(prog(t, 0.05, 0.5))
    if card is not None:
        paste(b, card, W / 2, 560 + 60 * (1 - pp), alpha=pp, rot=-1.5 + 0.8 * t / d, scale=0.96 + 0.04 * pp)
        draw_credit(b, p['img'])
    else:
        paste(b, text_img(p['title'], 'anton', 160, WHITE), W / 2, 540, alpha=pp)
    if p.get('tags'): tags_row(b, p['tags'], t, 0.7, 960)
    return b, dict(zoom=1.0 + 0.035 * t / d)

def sc_compare(t, d, p, fi):
    b = bg('dark'); title_top(b, p['title'], t)
    bars = p['bars']; mx = max(max(v for _, v in bars), p.get('limit') or 0) * 1.1
    n = len(bars); x0, x1 = 620, 1760; top = 260; rowh = min(170, 640 / n)
    dr = ImageDraw.Draw(b)
    for i, (lab, v) in enumerate(bars):
        y = top + i * rowh + rowh / 2
        pi = eo(prog(t, 0.4 + i * 0.45, 1.2 + i * 0.45))
        col = RED if i == p.get('hi') else (200, 196, 190)
        li = text_img(lab, 'anton', 44, WHITE if i == p.get('hi') else (200, 200, 200), shadow=False)
        paste(b, li, x0 - 30, y, anchor='r', alpha=clamp(pi * 3))
        bw = (x1 - x0) * v / mx * pi
        dr.rectangle((x0, y - rowh * 0.3, x0 + bw, y + rowh * 0.3), fill=col)
        if pi > 0.05:
            vt = text_img(f"{fmt_num(v * pi)} {p.get('unit', '')}", 'anton', 46, YEL if i == p.get('hi') else WHITE)
            paste(b, vt, x0 + bw + 20, y, anchor='l')
    if p.get('limit'):
        pl = prog(t, 0.6 + n * 0.45, 1.0 + n * 0.45)
        if pl > 0:
            lx = x0 + (x1 - x0) * p['limit'] / mx
            for yy in range(int(top - 20), int(top + n * rowh + 10), 26):
                if yy < top - 20 + (n * rowh + 30) * pl: dr.line((lx, yy, lx, yy + 14), fill=YEL, width=5)
            paste(b, pill(f"FDA DAILY LIMIT: {p['limit']} MG", YEL, (15, 15, 15), 36), lx, top + n * rowh + 50, alpha=pl)
    return b, dict(zoom=1.0 + 0.02 * t / d)

def sc_stat(t, d, p, fi):
    b = bg('red' if p['num'] > 1000 else 'dark')
    ic = p.get('icon')
    pc = eo(prog(t, 0.2, min(d * 0.6, 2.6)))
    if ic:
        cols, rows = 24, 7; s = 62
        nshow = int(cols * rows * pc)
        for k in range(cols * rows):
            r, c = divmod(k, cols)
            col = (120, 30, 34) if k < nshow else (40, 34, 38)
            paste(b, icon(ic, s - 10, col), 80 + c * 74 + s / 2, 140 + r * 112 + s / 2, alpha=0.55, anchor='c')
    val = p['num'] * pc
    txt = p.get('prefix', '') + fmt_num(val)
    ps = prog(t, 0.1, 0.4)
    paste(b, text_img(txt, 'anton', 260, YEL, stroke=3, sfill=(40, 20, 0)), W / 2, 450, scale=1.25 - 0.25 * back(ps), alpha=clamp(ps * 3))
    pl = eo(prog(t, 0.5, 0.9))
    paste(b, text_img(p['label'], 'anton', 96, WHITE), W / 2, 660 + 30 * (1 - pl), alpha=pl)
    if p.get('sub'):
        pu = prog(t, 0.9, 1.2)
        paste(b, pill(p['sub'], RED, WHITE, 44), W / 2, 790, alpha=clamp(pu * 3), scale=0.8 + 0.2 * back(pu))
    return b, dict(zoom=1.0 + 0.03 * t / d)

def wrap_words(words, font, size, maxw, space=None):
    f = F(font, size); sp = space or f.getlength(' ') * 1.1
    lines = [[]]; w = 0
    for wd in words:
        ww = f.getlength(wd)
        if lines[-1] and w + sp + ww > maxw: lines.append([]); w = 0
        w += (sp if lines[-1] else 0) + ww; lines[-1].append(wd)
    return lines

def sc_kinetic(t, d, p, fi):
    b = bg('green' if p.get('glow') else 'dark')
    if p.get('kicker'): kicker(b, p['kicker'], t)
    words = p['text'].split(); hi = set(p.get('hi', []))
    size = 170 if len(p['text']) < 22 else (140 if len(p['text']) < 40 else 118)
    lines = wrap_words(words, 'anton', size, 1640)
    f = F('anton', size); sp = f.getlength(' ') * 1.1; lh = size * 1.18
    vd = p.get('_vd', d)
    nw = len(words); idx = 0
    y0 = H / 2 + 30 - lh * (len(lines) - 1) / 2
    for li, ln in enumerate(lines):
        tw = sum(f.getlength(w) for w in ln) + sp * (len(ln) - 1); x = W / 2 - tw / 2
        for wd in ln:
            t0 = 0.1 + (idx / max(1, nw)) * min(vd * 0.75, 3.2)
            pw = prog(t, t0, t0 + 0.18)
            col = (GREEN if p.get('glow') else YEL) if wd in hi else WHITE
            if wd in hi and idx % 2 == 1 and not p.get('glow'): col = RED if len(hi) > 1 else YEL
            im = text_img(wd, 'anton', size, col, stroke=2 if wd in hi else 0, sfill=(0, 0, 0))
            ww = f.getlength(wd)
            paste(b, im, x + ww / 2, y0 + li * lh, scale=1.35 - 0.35 * eo(pw), alpha=clamp(pw * 2.5))
            x += ww + sp; idx += 1
    return b, dict(zoom=1.0 + 0.045 * t / d)

def sc_label(t, d, p, fi):
    b = bg('dark')
    pw, ph = 900, 820
    lab = Image.new('RGBA', (pw, ph), (250, 248, 240, 255)); dl = ImageDraw.Draw(lab)
    dl.rectangle((0, 0, pw, ph), outline=(20, 20, 20), width=8)
    dl.text((40, 30), 'INGREDIENTS:', font=F('black', 60), fill=(20, 20, 20))
    dl.rectangle((40, 112, pw - 40, 124), fill=(20, 20, 20))
    hi = p['hi']; ys = []
    for i, ln in enumerate(p['lines']):
        y = 150 + i * 80; ys.append(y)
        if i == hi:
            ph_ = eo(prog(t, 1.0, 1.6)); fw = F('inter', 44).getlength(ln)
            dl.rectangle((32, y - 6, 32 + (fw + 20) * ph_, y + 60), fill=(255, 225, 40))
        dl.text((40, y), ln, font=F('inter', 44), fill=(25, 25, 25))
    pp = eo(prog(t, 0, 0.5))
    z = 1.0 + 0.5 * eio(prog(t, 1.4, 2.6))
    cy_focus = ys[hi] + 30
    lab_s = lab
    cx = W / 2; cy = H / 2 + 40 + (ph / 2 - cy_focus) * (z - 1)
    paste(b, lab_s, cx, cy + 80 * (1 - pp), scale=0.95 * z, alpha=pp, rot=1.5)
    pc = prog(t, 2.0, 2.6)
    if pc > 0:
        dr = ImageDraw.Draw(b)
        ry = H / 2 + 40 + (cy_focus - ph / 2) * 0.95 * z + (ph / 2 - cy_focus) * (z - 1) - 10
        cxr = cx; rw = 520 * z; rh = 70 * z
        n = int(60 * pc)
        pts = [(cxr + rw * math.cos(-math.pi / 2 + 2 * math.pi * k / 60 * 1.05), ry + rh * math.sin(-math.pi / 2 + 2 * math.pi * k / 60 * 1.05)) for k in range(n + 1)]
        if len(pts) > 1: dr.line(pts, fill=RED, width=10, joint='curve')
    return b, dict(zoom=1.0)

def box_img(text, w, h, bg_=CREAM, fg=(20, 20, 20), size=44):
    key = ('box', text, w, h, bg_, fg, size)
    def mk():
        im = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0))
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((20, 28, 20 + w, 28 + h), 14, fill=(0, 0, 0, 170))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(8)))
        ImageDraw.Draw(im).rounded_rectangle((20, 20, 20 + w, 20 + h), 14, fill=bg_)
        ws = text.split(); lines = wrap_words(ws, 'anton', size, w - 40)
        f = F('anton', size); lh = size * 1.15; y = 20 + h / 2 - lh * len(lines) / 2
        dd = ImageDraw.Draw(im)
        for ln in lines:
            s = ' '.join(ln); dd.text((20 + w / 2 - f.getlength(s) / 2, y), s, font=f, fill=fg); y += lh
        return im
    return cached(key, mk)

def arrow(dr, x0, y, x1, col=YEL, w=8):
    dr.line((x0, y, x1 - 18, y), fill=col, width=w)
    dr.polygon([(x1, y), (x1 - 26, y - 18), (x1 - 26, y + 18)], fill=col)

def sc_flow(t, d, p, fi):
    b = bg('dark'); title_top(b, p['title'], t)
    st = p['steps']; n = len(st); bw = 330; gap = 110
    tot = n * bw + (n - 1) * gap; x = W / 2 - tot / 2
    dr = ImageDraw.Draw(b); vd = p.get('_vd', d)
    for i, s in enumerate(st):
        t0 = 0.3 + i * min(0.9, vd * 0.7 / n)
        pi = prog(t, t0, t0 + 0.3)
        bad = (i == p.get('bad'))
        im = box_img(s, bw, 200, RED if bad else CREAM, WHITE if bad else (20, 20, 20), 50)
        shake = (math.sin(t * 60) * 6 if bad and 0 < t - t0 < 0.5 else 0)
        paste(b, im, x + bw / 2 + shake, H / 2 + 40 + 40 * (1 - eo(pi)), alpha=clamp(pi * 3), scale=0.85 + 0.15 * back(pi))
        if i < n - 1:
            pa = prog(t, t0 + 0.3, t0 + 0.6)
            if pa > 0: arrow(dr, x + bw + 12, H / 2 + 40, x + bw + 12 + (gap - 24) * pa, YEL)
        x += bw + gap
    return b, dict(zoom=1.0 + 0.03 * t / d)

def sc_body(t, d, p, fi):
    b = bg('blue'); title_top(b, p['title'], t)
    cx, top = W / 2 - 250, 200
    body = cached('bodyfig', lambda: _body_fig())
    pp = eo(prog(t, 0, 0.5))
    paste(b, body, cx, 620, alpha=pp)
    pts = {'THYROID': (cx, 395), 'HEART': (cx + 35, 500), 'BODY FAT': (cx - 10, 650)}
    dr = ImageDraw.Draw(b)
    for i, part in enumerate(p['parts']):
        t0 = 0.8 + i * 0.9; pi = prog(t, t0, t0 + 0.4)
        if pi <= 0: continue
        x, y = pts.get(part, (cx, 500 + i * 100))
        r = 18 + 8 * math.sin(t * 6 + i)
        dr.ellipse((x - r, y - r, x + r, y + r), outline=RED, width=6); dr.ellipse((x - 9, y - 9, x + 9, y + 9), fill=RED)
        lx = x + 120 + 280 * eo(pi); ly = 330 + i * 190
        dr.line((x + 20, y, x + 100, ly, lx, ly), fill=(240, 240, 240), width=4)
        paste(b, pill(part, YEL if i != 1 else RED, (15, 15, 15) if i != 1 else WHITE, 56), lx + 10, ly, anchor='l', alpha=clamp(pi * 2))
    return b, dict(zoom=1.0 + 0.03 * t / d)

def _body_fig():
    w, h = 520, 900; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = (90, 150, 210, 110); o = (140, 200, 255, 230)
    d.ellipse((w / 2 - 70, 0, w / 2 + 70, 170), fill=c, outline=o, width=4)
    d.rectangle((w / 2 - 32, 160, w / 2 + 32, 215), fill=c, outline=o, width=4)
    d.rounded_rectangle((w / 2 - 150, 205, w / 2 + 150, 560), 60, fill=c, outline=o, width=4)
    d.rounded_rectangle((w / 2 - 225, 220, w / 2 - 160, 560), 30, fill=c, outline=o, width=4)
    d.rounded_rectangle((w / 2 + 160, 220, w / 2 + 225, 560), 30, fill=c, outline=o, width=4)
    d.rounded_rectangle((w / 2 - 140, 540, w / 2 - 15, 900), 40, fill=c, outline=o, width=4)
    d.rounded_rectangle((w / 2 + 15, 540, w / 2 + 140, 900), 40, fill=c, outline=o, width=4)
    return im.filter(ImageFilter.GaussianBlur(0.6))

def paper(w, h, seed=1):
    def mk():
        rng = np.random.default_rng(seed)
        a = np.ones((h, w, 3), np.float32) * np.array([238, 230, 210], np.float32)
        a += rng.normal(0, 5, (h, w, 1))
        yy = np.linspace(-1, 1, h)[:, None]; xx = np.linspace(-1, 1, w)[None, :]
        a *= (1 - 0.12 * (xx ** 2 + yy ** 2))[..., None]
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    return cached(('paper', w, h, seed), mk)

def sc_doc(t, d, p, fi):
    b = bg('dark')
    pw, ph = 1250, 820
    doc = paper(pw, ph, 2).copy(); dd = ImageDraw.Draw(doc)
    dd.rectangle((0, 0, pw, 110), fill=(30, 26, 26))
    dd.text((50, 22), p['title'], font=F('courier', 56), fill=(240, 236, 226))
    dd.text((pw - 330, 120), f"FILE NO. {7000 + len(p['title']) * 37}", font=F('courier', 30), fill=(120, 40, 40))
    vd = p.get('_vd', d); lines = p['lines']
    per = min(vd * 0.7, 6) / len(lines)
    for i, ln in enumerate(lines):
        t0 = 0.4 + i * per; n = int(len(ln) * prog(t, t0, t0 + per * 0.85))
        if n > 0: dd.text((60, 200 + i * 95), ln[:n], font=F('type', 46), fill=(30, 28, 30))
    if p.get('redact'):
        pass
    pp = eo(prog(t, 0, 0.45))
    st = None
    paste(b, doc.copy(), W / 2, H / 2 + 20 + 60 * (1 - pp), alpha=pp, rot=-1.2)
    sh = 0
    if p.get('stamp'):
        t0 = 0.4 + len(lines) * per + 0.15
        sh = stamp_anim(b, p['stamp'], t, t0, W / 2 + 330, H / 2 + 260, rot=-12, size=120)
    return b, dict(zoom=1.0 + 0.03 * t / d, shake=(math.sin(fi * 2.1) * 10 * sh, math.cos(fi * 1.7) * 10 * sh))

def doc_stamp_time(p, d):
    vd = p.get('_vd', d); per = min(vd * 0.7, 6) / len(p['lines'])
    return 0.4 + len(p['lines']) * per + 0.15

def sc_timeline(t, d, p, fi):
    b = bg('dark'); title_top(b, p['title'], t)
    pts = p['pts']; n = len(pts); dr = ImageDraw.Draw(b)
    y = H / 2 + 60; x0, x1 = 220, W - 220
    pl = eo(prog(t, 0.2, 1.2)); dr.line((x0, y, x0 + (x1 - x0) * pl, y), fill=(200, 196, 190), width=6)
    vd = p.get('_vd', d)
    for i, (yr, lab) in enumerate(pts):
        x = W / 2 if n == 1 else x0 + 140 + (x1 - x0 - 280) * i / (n - 1)
        t0 = 0.6 + i * min(1.4, vd * 0.75 / n); pi = prog(t, t0, t0 + 0.35)
        if pi <= 0: continue
        r = 22 * back(pi); col = RED if i == n - 1 else YEL
        dr.ellipse((x - r, y - r, x + r, y + r), fill=col); dr.ellipse((x - r * 0.4, y - r * 0.4, x + r * 0.4, y + r * 0.4), fill=DARK)
        paste(b, text_img(yr, 'anton', 92, col), x, y - 110 - 20 * (1 - eo(pi)), alpha=clamp(pi * 2))
        ws = lab.split(); lines = wrap_words(ws, 'anton', 46, 420)
        for k, ln in enumerate(lines):
            paste(b, text_img(' '.join(ln), 'anton', 46, WHITE), x, y + 90 + k * 56, alpha=clamp(pi * 2))
    return b, dict(zoom=1.0 + 0.03 * t / d)

# --- maps
def _load_geo():
    w = json.load(open(S + '/geo/world.json')); u = json.load(open(S + '/geo/us.json'))
    return w, u
GEO = None
def geo():
    global GEO
    if GEO is None: GEO = _load_geo()
    return GEO

def polys(geom):
    if geom['type'] == 'Polygon': return [geom['coordinates'][0]]
    return [pg[0] for pg in geom['coordinates']]

EU = ["Austria", "Belgium", "Bulgaria", "Croatia", "Cyprus", "Czech Republic", "Denmark", "Estonia", "Finland", "France", "Germany", "Greece", "Hungary", "Ireland", "Italy", "Latvia", "Lithuania", "Luxembourg", "Malta", "Netherlands", "Poland", "Portugal", "Romania", "Slovakia", "Slovenia", "Spain", "Sweden"]

def world_proj(lon, lat, box=(110, 200, 1810, 1000)):
    x0, y0, x1, y1 = box
    return x0 + (lon + 170) / 360 * (x1 - x0), y0 + (78 - lat) / (78 + 56) * (y1 - y0)

def world_layers(hi):
    key = ('world', tuple(hi))
    def mk():
        wj, _ = geo()
        base = Image.new('RGBA', (W, H), (0, 0, 0, 0)); hl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        db, dh = ImageDraw.Draw(base), ImageDraw.Draw(hl)
        names = set()
        for h_ in hi: names |= set(EU) if h_ == 'European Union' else {h_}
        for ft in wj['features']:
            nm = ft['properties'].get('name', '')
            if nm == 'Antarctica': continue
            for ring in polys(ft['geometry']):
                pts = [world_proj(lo, la) for lo, la in ring]
                if len(pts) < 3: continue
                db.polygon(pts, fill=(58, 52, 58), outline=(95, 88, 95))
                if nm in names or (nm == 'United States of America' and 'USA' in names): dh.polygon(pts, fill=RED + (255,), outline=(255, 120, 120))
        return base, hl
    return cached(key, mk)

def sc_map_world(t, d, p, fi):
    b = bg('dark'); title_top(b, p['title'], t, y=100)
    base, hl = world_layers(p['hi'])
    pp = eo(prog(t, 0, 0.5)); b.alpha_composite(set_alpha(base, pp))
    ph = prog(t, 0.6, 1.0)
    if ph > 0: b.alpha_composite(set_alpha(hl, ph * (0.75 + 0.25 * math.sin(t * 5))))
    if p.get('tags'): tags_row(b, p['tags'], t, 1.0, 960, step=0.35)
    if p.get('extra'):
        pe = prog(t, 2.2, 2.6)
        paste(b, pill(p['extra'], YEL, (15, 15, 15), 64), 420, 820, alpha=clamp(pe * 3), scale=0.8 + 0.2 * back(pe))
    return b, dict(zoom=1.0 + 0.04 * t / d)

def us_proj(lon, lat, box=(260, 210, 1660, 0)):
    x0, y0, x1, _ = box
    sx = (x1 - x0) / 59.0
    return x0 + (lon + 125) * sx, y0 + (50 - lat) * sx / 0.8

def us_layers(hi):
    key = ('us', tuple(hi))
    def mk():
        _, uj = geo()
        base = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(base)
        hls = {}
        for ft in uj['features']:
            nm = ft['properties']['name']
            if nm in ('Alaska', 'Hawaii', 'Puerto Rico'): continue
            for ring in polys(ft['geometry']):
                pts = [us_proj(lo, la) for lo, la in ring]
                d.polygon(pts, fill=(58, 52, 58), outline=(110, 102, 110))
            if nm in hi:
                l = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(l)
                for ring in polys(ft['geometry']):
                    dl.polygon([us_proj(lo, la) for lo, la in ring], fill=RED + (255,), outline=(255, 140, 140))
                hls[nm] = l.crop(l.getbbox()), l.getbbox()
        return base, hls
    return cached(key, mk)

def sc_map_us(t, d, p, fi):
    b = bg('dark'); title_top(b, p['title'], t, y=100)
    base, hls = us_layers(p['hi'])
    pp = eo(prog(t, 0, 0.5)); b.alpha_composite(set_alpha(base, pp))
    vd = p.get('_vd', d)
    for i, nm in enumerate(p['hi']):
        if nm not in hls: continue
        im, bb = hls[nm]; t0 = 0.5 + i * min(0.5, vd * 0.6 / len(p['hi']))
        ph = prog(t, t0, t0 + 0.3)
        if ph > 0:
            b.alpha_composite(set_alpha(im, ph * (0.8 + 0.2 * math.sin(t * 5 + i))), (bb[0], bb[1]))
    if p.get('pin'):
        x, y = us_proj(*p['pin']); pi = prog(t, 0.9, 1.2); dr = ImageDraw.Draw(b)
        if pi > 0:
            for k in range(3):
                rr = ((t * 1.2 + k / 3) % 1) * 90
                dr.ellipse((x - rr, y - rr, x + rr, y + rr), outline=(255, 230, 120, int(255 * (1 - rr / 90))), width=4)
            dr.ellipse((x - 16, y - 16, x + 16, y + 16), fill=YEL, outline=(20, 20, 20), width=4)
    if p.get('tags'): tags_row(b, p['tags'], t, 1.0, 985, step=0.35)
    return b, dict(zoom=1.0 + 0.04 * t / d)

def sc_stamp(t, d, p, fi):
    def bgim():
        ph = load_photo(p['img'], W, H, grade=False)
        if ph is None: return bg('red')
        ph = ImageEnhance.Color(ph).enhance(0.25); ph = ImageEnhance.Brightness(ph).enhance(0.38)
        return ph.filter(ImageFilter.GaussianBlur(3)).convert('RGBA')
    b = cached(('stampbg', p['img']), bgim).copy()
    t0 = min(0.6, d * 0.2)
    sh = stamp_anim(b, p['text'], t, t0, W / 2, H / 2 - 20, rot=-7, size=200 if len(p['text']) < 9 else 160)
    ps = prog(t, t0 + 0.5, t0 + 0.9)
    paste(b, text_img(p['sub'], 'anton', 64, WHITE), W / 2, H / 2 + 200, alpha=ps)
    return b, dict(zoom=1.0 + 0.04 * t / d, shake=(math.sin(fi * 2.3) * 16 * sh, math.cos(fi * 1.9) * 16 * sh), flash=sh * 0.25)

def stamp_time(p, d): return min(0.6, d * 0.2)

def sc_next(t, d, p, fi):
    b = bg('black'); off = t * 140
    for k, (y, rot) in enumerate([(120, 2.5), (H - 110, -2.5)]):
        st = tape_strip(W + 400, 80, off if k == 0 else -off, 'NEXT CASE')
        pp = eo(prog(t, 0, 0.4))
        paste(b, st, W / 2 + (1 - pp) * (W if k == 0 else -W), y, rot=rot)
    pq = prog(t, 0.2, 0.5)
    gl = (fi % 7 in (0, 1))
    q = text_img('?', 'anton', 420, RED, stroke=4, sfill=(50, 0, 0))
    if gl: paste(b, text_img('?', 'anton', 420, (0, 210, 255), shadow=False), W / 2 - 18, H / 2 - 50, alpha=0.5 * clamp(pq * 2))
    paste(b, q, W / 2 + (14 if gl else 0), H / 2 - 50, scale=1.3 - 0.3 * back(pq), alpha=clamp(pq * 2))
    vd = p.get('_vd', d)
    tt = p['teaser']; n = int(len(tt) * prog(t, vd * 0.45, vd * 0.45 + 0.8))
    if n > 0:
        full = text_img(tt, 'anton', 84, WHITE)
        paste(b, text_img(tt[:n], 'anton', 84, WHITE), W / 2 - full.width / 2, H - 290, anchor='l')
    return b, dict(zoom=1.0 + 0.05 * t / d, grain=12)

def draw_can(name, style='can'):
    def mk():
        if style == 'can':
            w, h = 360, 760; im = Image.new('RGBA', (w, h + 40), (0, 0, 0, 0))
            x = np.linspace(0, 1, w); shade = (0.55 + 0.45 * np.sin(x * math.pi) ** 0.6 + 0.35 * np.exp(-((x - 0.3) / 0.05) ** 2))
            body = np.zeros((h, w, 4), np.uint8)
            base_col = np.array([40, 30, 90]); band = np.array([200, 30, 120])
            for yy in range(h):
                c = band if 0.25 < yy / h < 0.8 else base_col
                body[yy, :, :3] = np.clip(c[None, :] * shade[:, None], 0, 255); body[yy, :, 3] = 255
            bi = Image.fromarray(body)
            m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w, h), 40, fill=255)
            im.paste(bi, (0, 20), m)
            d = ImageDraw.Draw(im); d.ellipse((10, 0, w - 10, 50), fill=(190, 190, 195), outline=(120, 120, 125), width=3)
            t_ = text_img(name, 'anton', 130, WHITE, shadow=False).rotate(90, expand=True)
            im.alpha_composite(t_, (int(w / 2 - t_.width / 2), int(h / 2 + 20 - t_.height / 2)))
        else:
            w, h = 300, 760; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            d.rectangle((115, 0, 185, 60), fill=(60, 40, 30)); d.rectangle((120, 50, 180, 200), fill=(110, 60, 20, 235))
            d.rounded_rectangle((20, 180, w - 20, h), 50, fill=(110, 60, 20, 235))
            d.rectangle((40, 330, w - 40, 610), fill=(232, 220, 190)); d.rectangle((40, 330, w - 40, 610), outline=(120, 30, 20), width=6)
            f = F('old', 46)
            for k, s in enumerate(name.split()):
                d.text((w / 2 - f.getlength(s) / 2, 370 + k * 70), s, font=f, fill=(120, 30, 20))
            d.text((w / 2 - F('type', 30).getlength('EXTRACT') / 2, 530), 'EXTRACT', font=F('type', 30), fill=(40, 30, 20))
        return im
    return cached(('can', name, style), mk)

def sc_can(t, d, p, fi):
    b = bg('red'); can = draw_can(p['name'], p.get('style', 'can'))
    pc = eo(prog(t, 0, 0.5))
    paste(b, can, 560, H / 2 + 30 + 100 * (1 - pc), alpha=pc, rot=4 * math.sin(t * 0.8))
    vd = p.get('_vd', d); sp = p['specs']; dr = ImageDraw.Draw(b)
    for i, (v, lab) in enumerate(sp):
        t0 = 0.5 + i * min(0.9, vd * 0.75 / len(sp)); pi = prog(t, t0, t0 + 0.3)
        y = 220 + i * (680 / len(sp)) + 40
        if pi <= 0: continue
        dr.line((760, y, 760 + 120 * eo(pi), y), fill=YEL, width=5)
        paste(b, text_img(v, 'anton', 96, YEL), 910, y, anchor='l', alpha=clamp(pi * 2))
        vw = text_img(v, 'anton', 96, YEL).width
        paste(b, text_img(lab, 'anton', 64, WHITE), 930 + vw, y + 6, anchor='l', alpha=clamp(pi * 2))
    return b, dict(zoom=1.0 + 0.03 * t / d)

def sc_equation(t, d, p, fi):
    b = bg('dark'); items = p['items']; n = len(items)
    ims = [text_img(s, 'anton', 120, YEL if s in '=+' else WHITE) for s in items]
    tot = sum(i.width for i in ims) + 50 * (n - 1); x = W / 2 - tot / 2
    vd = p.get('_vd', d)
    for i, im in enumerate(ims):
        t0 = 0.2 + i * min(0.55, vd * 0.8 / n); pi = prog(t, t0, t0 + 0.25)
        if items[i] not in '=+':
            bx = box_img('', im.width + 60, 200, (30, 26, 30))
            paste(b, bx, x + im.width / 2, H / 2, alpha=clamp(pi * 3), scale=0.8 + 0.2 * back(pi))
        paste(b, im, x + im.width / 2, H / 2, alpha=clamp(pi * 3), scale=0.8 + 0.2 * back(pi))
        x += im.width + 50
    return b, dict(zoom=1.0 + 0.04 * t / d)

def sc_headline(t, d, p, fi):
    b = bg('dark')
    pw, ph = 1500, 1000
    def mk():
        im = paper(pw, ph, 5).copy(); dd = ImageDraw.Draw(im)
        f = F('old', 92); s = p['paper']; dd.text((pw / 2 - f.getlength(s) / 2, 30), s, font=f, fill=(25, 22, 22))
        dd.line((50, 150, pw - 50, 150), fill=(25, 22, 22), width=4); dd.line((50, 158, pw - 50, 158), fill=(25, 22, 22), width=1)
        dd.text((60, 166), p['date'], font=F('courier', 30), fill=(40, 40, 40))
        dd.text((pw - 60 - F('courier', 30).getlength('PRICE 5 CENTS'), 166), 'PRICE 5 CENTS', font=F('courier', 30), fill=(40, 40, 40))
        dd.line((50, 212, pw - 50, 212), fill=(25, 22, 22), width=2)
        return im
    base = cached(('paper_hd', p['paper'], p['date']), mk).copy(); dd = ImageDraw.Draw(base)
    words = p['head'].split(); hf = 'serif'; hs = 104 if len(p['head']) < 40 else 90
    lines = wrap_words(words, hf, hs, pw - 140); f = F(hf, hs); lh = hs * 1.12
    hlw = set(p.get('hl', '').split())
    ph_ = eo(prog(t, 1.1, 1.8)); y = 240
    hl_boxes = []
    for ln in lines:
        s = ' '.join(ln); x = pw / 2 - f.getlength(s) / 2
        for wd in ln:
            ww = f.getlength(wd)
            if wd in hlw: hl_boxes.append((x - 6, y + hs * 0.18, x + ww + 6, y + hs * 1.12))
            x += ww + f.getlength(' ')
        y += lh
    if hl_boxes and ph_ > 0:
        tot = sum(bx[2] - bx[0] for bx in hl_boxes); acc = 0
        for bx in hl_boxes:
            wd = bx[2] - bx[0]; frac = clamp((ph_ * tot - acc) / wd); acc += wd
            if frac > 0: dd.rectangle((bx[0], bx[1], bx[0] + wd * frac, bx[3]), fill=(255, 222, 40))
    y = 240
    for ln in lines:
        s = ' '.join(ln); dd.text((pw / 2 - f.getlength(s) / 2, y), s, font=f, fill=(18, 16, 16)); y += lh
    sf_ = F('interm', 38); sl = wrap_words(p['sub'].split(), 'interm', 38, pw - 220)
    y += 20
    for ln in sl:
        s = ' '.join(ln); dd.text((pw / 2 - sf_.getlength(s) / 2, y), s, font=sf_, fill=(60, 55, 55)); y += 50
    y += 30
    rng = random.Random(4)
    for col in range(3):
        cx0 = 70 + col * (pw - 140) / 3
        for k in range(int((ph - y - 30) / 26)):
            dd.rectangle((cx0, y + k * 26, cx0 + (pw - 140) / 3 - 40 - rng.randint(0, 120) * (k % 5 == 4), y + k * 26 + 10), fill=(150, 145, 140))
    pp = eo(prog(t, 0, 0.5))
    z = 1.0 + 0.25 * eio(prog(t, 0.3, d))
    paste(b, base, W / 2, H / 2 + 260 * (z - 1) + 90 + 80 * (1 - pp), scale=0.98 * z, alpha=pp, rot=-1.5)
    return b, dict(zoom=1.0)

def sc_micro(t, d, p, fi):
    b = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    def mkfield():
        a = np.zeros((H, W, 3), np.float32); yy, xx = np.mgrid[0:H, 0:W]
        r = np.sqrt((xx - W / 2) ** 2 + (yy - H / 2) ** 2)
        m = np.clip((480 - r) / 30, 0, 1)
        a[..., 0] = 30 * m; a[..., 1] = 70 * m; a[..., 2] = 40 * m
        return Image.fromarray(a.astype(np.uint8)).convert('RGBA'), Image.fromarray((m * 255).astype(np.uint8))
    field, mask = cached('microfield', mkfield)
    b = field.copy()
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    rng = random.Random(11); n = int(18 + 40 * eo(prog(t, 0, d * 0.8)))
    for k in range(n):
        x = W / 2 + rng.uniform(-460, 460) + math.sin(t * 0.8 + k) * 20; y = H / 2 + rng.uniform(-460, 460) + math.cos(t * 0.7 + k * 1.3) * 20
        ang = rng.uniform(0, math.pi) + t * 0.2 * (1 if k % 2 else -1); L = rng.uniform(40, 70); wd = 22
        dx, dy = math.cos(ang) * L / 2, math.sin(ang) * L / 2
        dl.line((x - dx, y - dy, x + dx, y + dy), fill=(160, 255, 140, 230), width=wd)
        dl.ellipse((x - dx - wd / 2, y - dy - wd / 2, x - dx + wd / 2, y - dy + wd / 2), fill=(160, 255, 140, 230))
        dl.ellipse((x + dx - wd / 2, y + dy - wd / 2, x + dx + wd / 2, y + dy + wd / 2), fill=(160, 255, 140, 230))
    lay = lay.filter(ImageFilter.GaussianBlur(2.5))
    lay.putalpha(ImageChops.multiply(lay.getchannel('A'), mask))
    b.alpha_composite(lay)
    dr = ImageDraw.Draw(b); dr.ellipse((W / 2 - 490, H / 2 - 490, W / 2 + 490, H / 2 + 490), outline=(30, 30, 30), width=20)
    pp = eo(prog(t, 0.4, 0.9))
    paste(b, text_img(p['title'], 'anton', 110, YEL, stroke=2), 380, 220, alpha=pp)
    paste(b, pill(p['sub'], RED, WHITE, 40), 380, 340, alpha=pp)
    return b, dict(zoom=1.0 + 0.06 * t / d)

def sc_memorial(t, d, p, fi):
    b = bg('black'); dr = ImageDraw.Draw(b)
    glow = cached('memglow', lambda: _radial(900, (60, 50, 40)))
    b.alpha_composite(glow, (int(W / 2 - 450), int(H / 2 - 520)))
    pf = eo(prog(t, 0, 0.8))
    fr = Image.new('RGBA', (420, 520), (0, 0, 0, 0)); df = ImageDraw.Draw(fr)
    df.rectangle((0, 0, 420, 520), fill=(28, 26, 28)); df.rectangle((0, 0, 420, 520), outline=(150, 140, 120), width=10)
    fr.alpha_composite(silhouette(300, 400, (55, 52, 56)), (60, 110))
    paste(b, fr, W / 2 - 400, H / 2, alpha=pf)
    p1 = eo(prog(t, 0.4, 1.2))
    paste(b, text_img(p['name'], 'anton', 110, WHITE), W / 2 - 120, H / 2 - 100, alpha=p1, anchor='l')
    paste(b, text_img(p['sub'], 'bebas', 64, YEL, spacing=3), W / 2 - 120, H / 2 + 10, alpha=prog(t, 1.0, 1.6), anchor='l')
    paste(b, text_img(p['place'], 'bebas', 54, (190, 185, 180), spacing=3), W / 2 - 120, H / 2 + 90, alpha=prog(t, 1.4, 2.0), anchor='l')
    dr.rectangle((W / 2 - 120, H / 2 - 30, W / 2 - 120 + 600 * p1, H / 2 - 24), fill=RED)
    return b, dict(zoom=1.0 + 0.03 * t / d, grain=11)

def _radial(s, col):
    a = np.zeros((s, s, 4), np.uint8); yy, xx = np.mgrid[0:s, 0:s]
    r = np.sqrt((xx - s / 2) ** 2 + (yy - s / 2) ** 2) / (s / 2)
    al = np.clip(1 - r, 0, 1) ** 2 * 255
    a[..., 0], a[..., 1], a[..., 2], a[..., 3] = col[0], col[1], col[2], al
    return Image.fromarray(a)

def sc_verdict(t, d, p, fi):
    b = bg('dark')
    sh = stamp_anim(b, p['verdict'], t, 0.3, W / 2, 330, rot=-4, size=230)
    rows = [("CHARGES", p['counts']), ("PENALTY", p['fine']), ("YEAR", p['year'])]
    for i, (k, v) in enumerate(rows):
        pi = eo(prog(t, 1.1 + i * 0.45, 1.5 + i * 0.45)); y = 610 + i * 120
        paste(b, text_img(k, 'bebas', 60, (170, 165, 160), spacing=4), W / 2 - 40, y, anchor='r', alpha=pi)
        paste(b, text_img(v, 'anton', 80, YEL if i == 1 else WHITE), W / 2 + 40 - 30 * (1 - pi), y, anchor='l', alpha=pi)
    ImageDraw.Draw(b).line((W / 2, 560, W / 2, 560 + 360 * eo(prog(t, 1.0, 1.6))), fill=RED, width=5)
    return b, dict(zoom=1.0 + 0.03 * t / d, shake=(math.sin(fi * 2.3) * 14 * sh, 0), flash=sh * 0.2)

def sc_fountain(t, d, p, fi):
    b = bg('dark'); title_top(b, 'THE SELF-SERVE STATION', t)
    labs = p['labels']; n = len(labs); bw = 320; gap = 50; tot = n * bw + (n - 1) * gap; x = W / 2 - tot / 2
    dr = ImageDraw.Draw(b)
    dr.rectangle((x - 60, 300, x + tot + 60, 860), fill=(46, 44, 48)); dr.rectangle((x - 60, 300, x + tot + 60, 330), fill=(80, 78, 84))
    dr.rectangle((x - 60, 840, x + tot + 60, 900), fill=(30, 28, 30))
    vd = p.get('_vd', d)
    for i, l in enumerate(labs):
        hi = i == p['hi']
        pi = prog(t, 0.2 + i * 0.25, 0.5 + i * 0.25)
        cx = x + bw / 2
        col = (238, 220, 120) if 'LEMON' in l else ((150, 90, 40) if 'TEA' in l else (170, 200, 230))
        if hi: col = (255, 230, 60)
        dr.rounded_rectangle((x, 380, x + bw, 560), 16, fill=col if pi > 0.5 else (70, 68, 72))
        dr.rectangle((cx - 22, 560, cx + 22, 640), fill=(150, 150, 155))
        lab = text_img(l, 'anton', 40 if len(l) < 12 else 34, (20, 20, 20), shadow=False)
        paste(b, lab, cx, 470, alpha=clamp(pi * 2), scale=min(1, (bw - 30) / lab.width))
        if hi:
            ph = prog(t, vd * 0.45, vd * 0.45 + 0.35)
            if ph > 0:
                rr = 10 + 6 * math.sin(t * 8)
                dr.rounded_rectangle((x - rr, 380 - rr, x + bw + rr, 560 + rr), 20, outline=RED, width=8)
                paste(b, pill('CAFFEINATED', RED, WHITE, 46), cx, 760, alpha=clamp(ph * 3), scale=0.8 + 0.2 * back(ph))
        x += bw + gap
    return b, dict(zoom=1.0 + 0.03 * t / d)

def ecg(x):
    ph = x % 1.0
    v = 0.0
    v += 0.12 * math.exp(-((ph - 0.15) / 0.035) ** 2)
    v -= 0.15 * math.exp(-((ph - 0.3) / 0.012) ** 2)
    v += 1.0 * math.exp(-((ph - 0.33) / 0.014) ** 2)
    v -= 0.25 * math.exp(-((ph - 0.36) / 0.014) ** 2)
    v += 0.28 * math.exp(-((ph - 0.62) / 0.06) ** 2)
    return v

def monitor_bg():
    def mk():
        im = Image.new('RGBA', (W, H), (4, 12, 8, 255)); d = ImageDraw.Draw(im)
        for x in range(0, W, 48): d.line((x, 0, x, H), fill=(20, 60, 35), width=1 if x % 240 else 2)
        for y in range(0, H, 48): d.line((0, y, W, y), fill=(20, 60, 35), width=1 if y % 240 else 2)
        return im
    return cached('monbg', mk)

def draw_ecg(b, t, flat_at=None, col=(90, 255, 140)):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    head = (t * 520) % W; pts = []
    for xx in range(0, int(head), 4):
        tt = xx / 520 + (int(t * 520 / W) * W) / 520
        v = ecg(tt * 1.1)
        if flat_at is not None and tt > flat_at: v = 0
        pts.append((xx, H / 2 + 80 - v * 280))
    if len(pts) > 1: dl.line(pts, fill=col + (255,), width=6, joint='curve')
    glow = lay.filter(ImageFilter.GaussianBlur(8))
    b.alpha_composite(glow); b.alpha_composite(lay)
    if pts:
        x, y = pts[-1]; ImageDraw.Draw(b).ellipse((x - 10, y - 10, x + 10, y + 10), fill=(220, 255, 230))

def sc_ekg(t, d, p, fi):
    b = monitor_bg().copy(); draw_ecg(b, t)
    paste(b, text_img(p['title'], 'anton', 110, YEL, stroke=2), W / 2, 170, alpha=eo(prog(t, 0.2, 0.6)))
    paste(b, pill(p['sub'], RED, WHITE, 48), W / 2, 910, alpha=prog(t, 1.5, 1.9))
    hr = 72 + int(10 * math.sin(t * 2))
    paste(b, text_img(f'HR {hr}', 'courier', 60, (90, 255, 140), shadow=False), W - 120, 90, anchor='r')
    return b, dict(zoom=1.0, grain=10)

def sc_flatline(t, d, p, fi):
    b = monitor_bg().copy(); fa = d * 0.35 / 1.1 * 1.1
    red = prog(t, d * 0.4, d * 0.55)
    draw_ecg(b, t, flat_at=d * 0.4, col=(int(90 + 160 * red), int(255 - 200 * red), int(140 - 100 * red)))
    if t > d * 0.5:
        paste(b, text_img('CARDIAC ARREST', 'anton', 150, RED, stroke=3), W / 2, 220, alpha=prog(t, d * 0.5, d * 0.6))
    hr = '0' if t > d * 0.45 else '148'
    paste(b, text_img(f'HR {hr}', 'courier', 60, (255, 80, 80) if hr == '0' else (90, 255, 140), shadow=False), W - 120, 90, anchor='r')
    return b, dict(zoom=1.0, grain=10, tint=((120, 0, 0), 0.18 * red))

def sc_mugshot(t, d, p, fi):
    b = bg('black'); dr = ImageDraw.Draw(b)
    def wall():
        im = Image.new('RGBA', (W, H), (34, 34, 38, 255)); d_ = ImageDraw.Draw(im)
        for k, y in enumerate(range(140, 1000, 70)):
            d_.line((300, y, 1620, y), fill=(90, 90, 96), width=2 if k % 2 else 4)
            if k % 2 == 0: d_.text((240, y - 22), f"{7 - k // 2}'", font=F('bebas', 44), fill=(140, 140, 146))
        return im
    b = cached('mugwall', wall).copy()
    names = p.get('names') or [p['name']]
    n = len(names)
    for i, nm in enumerate(names):
        cx = W / 2 + (i - (n - 1) / 2) * 560
        pi = eo(prog(t, 0.1 + i * 0.3, 0.6 + i * 0.3))
        paste(b, silhouette(440, 640, (14, 14, 16)), cx, 640 + 40 * (1 - pi), alpha=pi)
        pl = Image.new('RGBA', (460, 120), (12, 12, 12, 255)); dp = ImageDraw.Draw(pl)
        f = F('courier', 44 if len(nm) < 16 else 36); dp.text((230 - f.getlength(nm) / 2, 30), nm, font=f, fill=(235, 235, 235))
        paste(b, pl, cx, 900, alpha=prog(t, 0.4 + i * 0.3, 0.8 + i * 0.3))
        paste(b, text_img('NO PHOTO ON FILE', 'bebas', 34, (150, 150, 150), shadow=False, spacing=3), cx, 420, alpha=0.6 * pi)
    if p.get('tags'): tags_row(b, p['tags'], t, 0.9, 120, step=0.4)
    if p.get('place'): paste(b, pill(p['place'], YEL, (15, 15, 15), 44), W / 2, 120, alpha=prog(t, 0.6, 1.0))
    # flash like a camera
    fl = 0.6 * clamp(1 - abs(t - 0.5) / 0.08)
    return b, dict(zoom=1.0 + 0.03 * t / d, flash=fl)

def sc_skull(t, d, p, fi):
    b = Image.new('RGBA', (W, H), (2, 8, 18, 255))
    sk = cached('skull', _skull)
    lay = sk.copy()
    dl = ImageDraw.Draw(lay)
    rng = random.Random(5)
    nh = int(14 * prog(t, d * 0.25, d * 0.8))
    for k in range(nh):
        x, y, r = rng.randint(130, 470), rng.randint(60, 300), rng.randint(14, 34)
        dl.ellipse((x - r, y - r, x + r, y + r), fill=(0, 0, 0, 0))
    jaw = prog(t, d * 0.5, d * 0.9)
    if jaw > 0:
        dl.rectangle((100, 470, 500, 640), fill=(0, 0, 0, int(0)))
    g = lay.filter(ImageFilter.GaussianBlur(10))
    cx, cy = W / 2 + 260, H / 2 + 20
    paste(b, g, cx, cy, scale=1.3, alpha=0.9); paste(b, lay, cx, cy, scale=1.3)
    if jaw > 0:
        jw = cached('jaw', _jaw)
        paste(b, jw, cx, cy + 260 * 1.3 / 1.3 + 160 + 120 * eio(jaw), scale=1.3, alpha=1 - jaw, rot=-20 * jaw)
    else:
        paste(b, cached('jaw', _jaw), cx, cy + 290, scale=1.3)
    paste(b, text_img(p['title'], 'anton', 110, (120, 220, 255), stroke=2), 480, 300, alpha=eo(prog(t, 0.2, 0.6)))
    paste(b, pill('RADIUM-226 + RADIUM-228', RED, WHITE, 40), 480, 420, alpha=prog(t, 0.8, 1.2))
    sc = (t * 300) % H
    ImageDraw.Draw(b).rectangle((0, sc, W, sc + 6), fill=(120, 220, 255, 40))
    return b, dict(zoom=1.0 + 0.04 * t / d, grain=12)

def _skull():
    im = Image.new('RGBA', (600, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = (190, 235, 255, 235)
    d.ellipse((90, 20, 510, 420), fill=c)
    d.rounded_rectangle((170, 300, 430, 500), 60, fill=c)
    d.ellipse((165, 230, 285, 340), fill=(0, 0, 0, 0)); d.ellipse((315, 230, 435, 340), fill=(0, 0, 0, 0))
    d.polygon([(300, 350), (270, 420), (330, 420)], fill=(0, 0, 0, 0))
    for k in range(7): d.rectangle((205 + k * 28, 450, 225 + k * 28, 500), fill=(0, 0, 0, 0))
    for k in range(7): d.rectangle((205 + k * 28, 455, 228 + k * 28, 498), outline=(0, 0, 0, 0), fill=c)
    return im

def _jaw():
    im = Image.new('RGBA', (600, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = (190, 235, 255, 235)
    d.rounded_rectangle((180, 0, 420, 150), 70, fill=c)
    for k in range(7): d.rectangle((205 + k * 28, 4, 228 + k * 28, 46), fill=(10, 20, 30, 255))
    for k in range(7): d.rectangle((207 + k * 28, 6, 226 + k * 28, 44), fill=c)
    return im

def sc_records(t, d, p, fi):
    b = bg('dark'); title_top(b, 'THE SOUND OF AN EPIDEMIC', t)
    for i, ti in enumerate(p['titles']):
        cx = W / 2 + (i - 0.5) * 760; pi = eo(prog(t, 0.2 + i * 0.5, 0.7 + i * 0.5))
        rec = cached(('rec', ti), lambda ti=ti: _record(ti))
        paste(b, rec, cx, H / 2 + 60 + 60 * (1 - pi), alpha=pi, rot=-t * 140 * (1 if i else -1))
        paste(b, text_img(ti, 'anton', 64, YEL), cx, 960, alpha=pi)
    return b, dict(zoom=1.0 + 0.03 * t / d)

def _record(title):
    s = 600; im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, s, s), fill=(14, 14, 16))
    for r in range(120, 296, 7): d.ellipse((s / 2 - r, s / 2 - r, s / 2 + r, s / 2 + r), outline=(34, 34, 38), width=2)
    d.ellipse((s / 2 - 110, s / 2 - 110, s / 2 + 110, s / 2 + 110), fill=(150, 30, 30))
    f = F('bebas', 34)
    for k, w_ in enumerate(title.split()[:3]):
        d.text((s / 2 - f.getlength(w_) / 2, s / 2 - 70 + k * 40), w_, font=f, fill=(240, 220, 180))
    d.ellipse((s / 2 - 8, s / 2 - 8, s / 2 + 8, s / 2 + 8), fill=(0, 0, 0))
    d.arc((40, 40, s - 40, s - 40), 200, 240, fill=(80, 80, 90), width=6)
    return im

def sc_stat3(t, d, p, fi):
    b = bg('red'); items = p['items']; vd = p.get('_vd', d)
    for i, (v, lab) in enumerate(items):
        cx = W / 2 + (i - 1) * 600; t0 = 0.2 + i * vd * 0.3
        pi = prog(t, t0, t0 + 0.3); pc = eo(prog(t, t0, t0 + 1.2))
        col = RED if i == 2 else YEL
        paste(b, text_img(fmt_num(v * pc), 'anton', 170 if v > 999 else 220, col, stroke=3, sfill=(30, 0, 0)), cx, H / 2 - 40, alpha=clamp(pi * 3), scale=1.2 - 0.2 * back(pi))
        paste(b, text_img(lab, 'anton', 70, WHITE), cx, H / 2 + 120, alpha=clamp(pi * 3))
    return b, dict(zoom=1.0 + 0.03 * t / d)

def sc_board(t, d, p, fi):
    def cork():
        rng = np.random.default_rng(9)
        a = np.ones((H, W, 3), np.float32) * np.array([62, 42, 30]); a += rng.normal(0, 14, (H, W, 1))
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1)).convert('RGBA')
        return im
    b = cached('cork', cork).copy()
    names = [('dew', 'BVO'), ('loko', 'FOUR LOKO'), ('odwalla', 'ODWALLA'), ('panera', 'PANERA'), ('radithor', 'RADITHOR'), ('proh', 'JAKE'), ('sanlu', 'SANLU')]
    pos = [(260, 260), (700, 200), (1220, 200), (1660, 260), (300, 800), (960, 840), (1620, 800)]
    center = (W / 2, H / 2 - 20)
    dr = ImageDraw.Draw(b)
    for i, ((nm, lab), (x, y)) in enumerate(zip(names, pos)):
        ps = prog(t, 0.8 + i * 0.2, 1.3 + i * 0.2)
        if ps > 0:
            ex = x + (center[0] - x) * eo(ps); ey = y + (center[1] - y) * eo(ps)
            dr.line((x, y, ex, ey), fill=(200, 20, 30), width=5)
    for i, ((nm, lab), (x, y)) in enumerate(zip(names, pos)):
        pi = eo(prog(t, i * 0.12, 0.4 + i * 0.12))
        card = cached(('pol', nm), lambda nm=nm, lab=lab: _polaroid(nm, lab))
        paste(b, card, x, y, alpha=pi, rot=((i * 37) % 11 - 5), scale=0.9 + 0.1 * pi)
        dr.ellipse((x - 12, y - 150, x + 12, y - 126), fill=(220, 30, 30))
    pc = prog(t, 2.2, 2.6)
    paste(b, box_img('THE PATTERN', 420, 130, YEL, (15, 15, 15), 72), center[0], center[1], alpha=clamp(pc * 3), scale=0.8 + 0.2 * back(pc))
    return b, dict(zoom=1.0 + 0.05 * t / d)

def _polaroid(nm, lab):
    w, h = 300, 330; im = Image.new('RGBA', (w + 30, h + 30), (0, 0, 0, 0))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((15, 22, 15 + w, 22 + h), fill=(0, 0, 0, 160))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(7)))
    d = ImageDraw.Draw(im); d.rectangle((15, 15, 15 + w, 15 + h), fill=(240, 238, 230))
    ph = load_photo(nm, w - 30, 230)
    if ph is not None: im.paste(ph, (30, 30))
    else: d.rectangle((30, 30, w, 260), fill=(40, 36, 38))
    f = F('anton', 44); d.text((15 + w / 2 - f.getlength(lab) / 2, 268), lab, font=f, fill=(25, 22, 22))
    return im

def sc_list(t, d, p, fi):
    b = bg('dark'); items = p['items']; vd = p.get('_vd', d); dr = ImageDraw.Draw(b)
    for i, it in enumerate(items):
        t0 = 0.2 + i * vd * 0.3; pi = eo(prog(t, t0, t0 + 0.35)); y = 330 + i * 200
        paste(b, text_img(it, 'anton', 104, WHITE), 420 - 40 * (1 - pi), y, alpha=pi, anchor='l')
        px = prog(t, t0 + 0.3, t0 + 0.5)
        if px > 0:
            cx = 320; s = 48 * px
            dr.line((cx - s, y - s, cx + s, y + s), fill=RED, width=16); dr.line((cx - s, y + s, cx + s, y - s), fill=RED, width=16)
    return b, dict(zoom=1.0 + 0.03 * t / d)

def sc_end(t, d, p, fi):
    b = bg('red')
    paste(b, text_img('CASE FILE STATUS', 'bebas', 64, (200, 195, 190), spacing=6), W / 2, 170, alpha=eo(prog(t, 0, 0.4)))
    sh = stamp_anim(b, 'OPEN', t, 0.5, W / 2, 420, rot=-5, size=170, color=YEL)
    pb = prog(t, 1.2, 1.5); clicked = t > 2.6
    btn = pill('SUBSCRIBED' if clicked else 'SUBSCRIBE', (90, 90, 95) if clicked else RED, WHITE, 90, padx=60, pady=24, radius=20)
    paste(b, btn, W / 2, 720, alpha=clamp(pb * 3), scale=(0.8 + 0.2 * back(pb)) * (0.92 if 2.5 < t < 2.65 else 1))
    if t > 1.6:
        pc = eio(prog(t, 1.6, 2.5)); cx = W / 2 + 500 - 480 * pc + 60; cy = 950 - 220 * pc
        cur = cached('cursor', _cursor); paste(b, cur, cx, cy, anchor='tl')
    out = prog(t, d - 1.0, d)
    return b, dict(zoom=1.0 + 0.03 * t / d, tint=((0, 0, 0), out), shake=(math.sin(fi * 2.3) * 10 * sh, 0))

def _cursor():
    im = Image.new('RGBA', (70, 100), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(4, 4), (4, 80), (24, 62), (38, 94), (50, 88), (36, 58), (62, 58)], fill=WHITE, outline=(0, 0, 0), width=3)
    return im

SCENES = {k[3:]: v for k, v in globals().items() if k.startswith('sc_')}
SCENES['mugshot2'] = sc_mugshot

def render_frame(beat, t, d, fi):
    fn = SCENES[beat['v']]
    img, opt = fn(t, d, beat, fi)
    # quick punch-in at beat start
    z = opt.get('zoom', 1.0)
    if beat['v'] not in ('case_card',):
        z *= 1.0 + 0.025 * (1 - eo(prog(t, 0, 0.25)))
    fl = opt.get('flash', 0.0)
    return post(img, fi, zoom=z, grain=opt.get('grain', 8.0), shake=opt.get('shake', (0, 0)), flash=fl, tint=opt.get('tint'))

def render_beat(args):
    i, beat, d, outp, fi0 = args
    n = int(round(d * FPS))
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', outp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(n):
        t = k / FPS
        fr = render_frame(beat, t, d, fi0 + k)
        if k < 3 and beat['v'] != 'cold_open':  # tiny fade-from-dark cut softener
            fr = (fr.astype(np.float32) * (0.55 + 0.15 * k)).astype(np.uint8)
        pr.stdin.write(fr.tobytes())
    pr.stdin.close(); pr.wait()
    open(outp + '.ok', 'w').write('ok')
    return i, n

# ---------------------------------------------------------------- archival B-roll
CLIPS = {}
def load_clip(src, ss, d):
    key = (src, ss, round(d, 2))
    if key in CLIPS: return CLIPS[key]
    n = int(d * FPS) + 2
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', S + '/broll/' + src, '-t', str(d + 0.2),
           '-vf', f'fps={FPS},scale=960:720,crop=960:540:0:90,eq=contrast=1.15:brightness=-0.03', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    raw = subprocess.run(cmd, capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 540, 960, 3)
    CLIPS.clear(); CLIPS[key] = fr
    return fr

def sc_video(t, d, p, fi):
    fr = load_clip(p['src'], p['ss'], d)
    k = min(len(fr) - 1, int(t * FPS))
    a = fr[k].astype(np.float32)
    a = a * np.array([1.06, 1.0, 0.9]) * 0.85
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR).convert('RGBA')
    dr = ImageDraw.Draw(im)
    bh = 120
    dr.rectangle((0, 0, W, bh), fill=(0, 0, 0)); dr.rectangle((0, H - bh, W, H), fill=(0, 0, 0))
    if p.get('title'):
        pt = eo(prog(t, 0.3, 0.8))
        dr.rectangle((110, H - bh - 230, 110 + 10, H - bh - 230 + 120 * pt), fill=RED)
        paste(im, text_img(p['title'], 'anton', 104, WHITE), 150 - 30 * (1 - pt), H - bh - 190, alpha=pt, anchor='l')
        if p.get('tags'):
            x = 150
            for i, tg in enumerate(p['tags']):
                pi = prog(t, 0.8 + i * 0.3, 1.1 + i * 0.3)
                pl = pill(tg, YEL if i % 2 == 0 else RED, (15, 15, 15) if i % 2 == 0 else WHITE, 40)
                paste(im, pl, x, H - bh - 80, alpha=clamp(pi * 3), anchor='l'); x += pl.width + 10
    paste(im, text_img('ARCHIVAL FOOTAGE', 'bebas', 30, (200, 200, 200), shadow=False, spacing=3), W - 60, bh + 40, alpha=0.6, anchor='r')
    return im, dict(zoom=1.0 + 0.05 * t / d, grain=16)

SCENES['video'] = sc_video
