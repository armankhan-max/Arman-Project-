# v3 upgrades: 3D perspective cards, extruded 3D countdown numbers, odometer counters, spinning
# newspaper, evidence board with strings, floating product hero, email card, better kinetic text,
# varied transitions (glitch / zoom-blur / whip), dust particles, light leaks, chromatic aberration.
import math, random, os, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps, ImageChops
import render as R
import render2 as R2
from render import *  # noqa
from render2 import light_bg, ul_title, rounded_card, _rmask, _rshadow, INK

PINK = (230, 40, 110)

# ------------------------------------------------------------------ perspective helpers
def _coeffs(src, dst):
    A = []; Bv = []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); Bv.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); Bv.append(v)
    return np.linalg.solve(np.array(A, float), np.array(Bv, float)).tolist()

def persp(im, ry=0.0, rx=0.0, f=1800.0):
    """rotate an RGBA image around its vertical (ry) / horizontal (rx) axis, in degrees."""
    if abs(ry) < 0.05 and abs(rx) < 0.05: return im
    w, h = im.size; a = math.radians(ry); b = math.radians(rx)
    pts = []
    for (x, y) in [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]:
        x1 = x * math.cos(a); z1 = x * math.sin(a)
        y2 = y * math.cos(b) - z1 * math.sin(b); z2 = y * math.sin(b) + z1 * math.cos(b)
        s = f / (f + z2); pts.append((x1 * s, y2 * s))
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    ox, oy = min(xs), min(ys); ow, oh = int(max(xs) - ox) + 2, int(max(ys) - oy) + 2
    dst = [(x - ox, y - oy) for x, y in pts]
    src = [(0, 0), (w, 0), (w, h), (0, h)]
    return im.transform((ow, oh), Image.PERSPECTIVE, _coeffs(src, dst), Image.BICUBIC)

def sweep(im, pos, width=0.12, strength=90):
    """glossy diagonal light sweep across an RGBA image; pos 0..1"""
    if pos <= -0.2 or pos >= 1.2: return im
    w, h = im.size
    g = (np.add.outer(np.linspace(0, 0.35, h, dtype=np.float32), np.linspace(0, 1, w, dtype=np.float32)) / 1.35)
    band = np.exp(-((g - pos) / width) ** 2) * strength
    lay = Image.fromarray(np.clip(band, 0, 255).astype(np.uint8))
    lay = ImageChops.multiply(lay, im.getchannel('A'))
    out = im.copy(); white = Image.new('RGBA', (w, h), (255, 255, 255, 0)); white.putalpha(lay)
    out.alpha_composite(white); return out

def extrude_text(text, font, size, col, depth=22, side=(110, 10, 18), stroke=0):
    def mk():
        front = text_img(text, font, size, col, stroke=stroke, sfill=(40, 0, 0), shadow=False)
        sidei = text_img(text, font, size, side, stroke=stroke, sfill=side, shadow=False)
        w, h = front.width + depth + 40, front.height + depth + 40
        im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        sh = Image.new('RGBA', (w, h), (0, 0, 0, 0)); sh.paste((0, 0, 0, 200), (20 + depth + 8, 20 + depth + 14), sidei.getchannel('A'))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
        for k in range(depth, 0, -1):
            sh_ = 0.55 + 0.45 * (1 - k / depth)
            layer = Image.new('RGBA', sidei.size, tuple(int(c * sh_) for c in side) + (255,)); layer.putalpha(sidei.getchannel('A'))
            im.alpha_composite(layer, (20 + k, 20 + k))
        im.alpha_composite(front, (20, 20))
        # top-left bevel highlight
        a = np.asarray(front.getchannel('A')).astype(np.float32) / 255
        edge = np.clip(a - np.roll(np.roll(a, 4, 0), 4, 1), 0, 1) * 120
        hl = Image.new('RGBA', front.size, (255, 255, 255, 0)); hl.putalpha(Image.fromarray(edge.astype(np.uint8)))
        im.alpha_composite(hl, (20, 20))
        return im
    return cached(('extrude', text, font, size, col, depth, side), mk)

def fit_img(path, maxw, maxh):
    def mk():
        if not os.path.exists(path): return None
        im = Image.open(path).convert('RGBA'); sc = min(maxw / im.width, maxh / im.height)
        return im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
    return cached(('fit', path, maxw, maxh), mk)

def img_path(name):
    if not name: return None
    for p in [S + f'/img/{name}_cut.png', S + f'/img/prop_{name}.png']:
        if os.path.exists(p): return p
    return None

def photo_or_prop(name, w, h):
    """photo crop if we have one, otherwise a code-rendered prop on a dark card"""
    ph = load_photo(name, w, h, grade=False) if name else None
    if ph is not None: return ph.convert('RGBA')
    def mk():
        card = Image.new('RGBA', (w, h), (0, 0, 0, 255))
        a = np.zeros((h, w, 3), np.float32); yy, xx = np.mgrid[0:h, 0:w]
        r = np.sqrt(((xx - w / 2) / w) ** 2 + ((yy - h * 0.55) / h) ** 2)
        a[:] = np.array([20, 16, 26]); a += (np.clip(1 - r * 1.8, 0, 1) ** 2)[..., None] * np.array([120, 30, 60])
        card = Image.fromarray(a.astype(np.uint8)).convert('RGBA')
        pp = img_path(name)
        if pp:
            pr = Image.open(pp).convert('RGBA'); pr.thumbnail((int(w * 0.85), int(h * 0.85)), Image.LANCZOS)
            card.alpha_composite(pr, ((w - pr.width) // 2, (h - pr.height) // 2))
        return card
    return cached(('pprop', name, w, h), mk)

def dark_photo_bg(name, tint=(90, 10, 20), dim=0.28, blur=6):
    def mk():
        ph = load_photo(name, W, H, grade=False) if name else None
        if ph is None: return bg('red')
        ph = ImageEnhance.Color(ph).enhance(0.3).filter(ImageFilter.GaussianBlur(blur))
        a = np.asarray(ph).astype(np.float32) * dim + np.array(tint, np.float32) * 0.5
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    return cached(('dpbg', name, tint, dim, blur), mk).copy()

def glow_bg(col=(150, 30, 70), cy=0.55):
    def mk():
        y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
        a = np.zeros((H, W, 3), np.float32) + np.array([16, 14, 28], np.float32)
        r = np.sqrt((x - 0.5) ** 2 + ((y - cy) * 1.3) ** 2)
        a += (np.clip(1 - r * 1.9, 0, 1) ** 2)[..., None] * np.array(col, np.float32)
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
        gl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(gl)
        for xx in range(0, W, 64): d.line((xx, 0, xx, H), fill=(255, 255, 255, 12))
        for yy in range(0, H, 64): d.line((0, yy, W, yy), fill=(255, 255, 255, 12))
        return Image.alpha_composite(im, gl)
    return cached(('glowbg', col, cy), mk).copy()

def lower_third(b, title, t, tags=None, y=860):
    pt = eo(prog(t, 0.3, 0.8)); dr = ImageDraw.Draw(b)
    dr.rectangle((110, y - 70, 120, y - 70 + 130 * pt), fill=RED)
    im = text_img(title, 'anton', 96, WHITE); sc = min(1.0, 1500 / im.width)
    paste(b, im, 150 - 30 * (1 - pt), y - 8, alpha=pt, anchor='l', scale=sc)
    if tags:
        x = 150
        for i, tg in enumerate(tags):
            pi = prog(t, 0.8 + i * 0.3, 1.1 + i * 0.3)
            pl = pill(tg, YEL if i % 2 == 0 else RED, (15, 15, 15) if i % 2 == 0 else WHITE, 40)
            paste(b, pl, x + pl.width / 2, y + 100 + 14 * (1 - eo(pi)), alpha=clamp(pi * 3), scale=0.85 + 0.15 * back(pi)); x += pl.width + 8

# ------------------------------------------------------------------ scenes
def sc_title3(t, d, p, fi):
    b = bg('red')
    off = t * 70
    for k, (y, rot) in enumerate([(120, 3.5), (H - 120, -3.5)]):
        st = tape_strip(W + 400, 64, off if k == 0 else -off, 'DO NOT EAT')
        pp = eo(prog(t, 0.0, 0.5)); paste(b, st, W / 2 + (1 - pp) * (W if k == 0 else -W), y, rot=rot)
    p1 = eo(prog(t, 0.1, 0.45)); paste(b, text_img(p['l1'], 'anton', 120, WHITE), W / 2, 300 - 40 * (1 - p1), alpha=p1)
    word = p['big']; f = F('anton', 300); x = W / 2 - f.getlength(word) / 2
    for i, ch in enumerate(word):
        t0 = 0.3 + i * 0.07; pc = prog(t, t0, t0 + 0.35)
        im = extrude_text(ch, 'anton', 300, (235, 30, 40), depth=26, side=(120, 8, 16))
        cw = f.getlength(ch)
        if pc > 0:
            im2 = sweep(im, (t - 1.2) / 1.4) if t > 1.1 else im
            paste(b, im2, x + cw / 2 + 13, 560 - 300 * (1 - back(pc)) * (1 if i % 2 else 0.6), alpha=clamp(pc * 3), rot=(1 - eo(pc)) * (12 if i % 2 else -12))
        x += cw
    if 0.9 < t < d - 0.3 and fi % 11 in (0, 1):
        paste(b, text_img(word, 'anton', 300, (0, 220, 255), shadow=False), W / 2 - 16, 560, alpha=0.35)
    p3 = eo(prog(t, 0.8, 1.1)); paste(b, text_img(p['l3'], 'anton', 120, WHITE), W / 2, 810 + 40 * (1 - p3), alpha=p3)
    fl = clamp(1 - abs(t - 0.62) / 0.12) * 0.5
    return b, dict(flash=fl, zoom=1.0 + 0.05 * t / d, grain=10)

def sc_case3d(t, d, p, fi):
    b = dark_photo_bg(p.get('img'), dim=0.22)
    dr = ImageDraw.Draw(b)
    # left slab
    pr = eo(prog(t, 0, 0.35)); xe = int(-900 + 1680 * pr)
    slab = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(slab)
    ds.polygon([(0, 0), (xe * 0.55 + 120, 0), (xe * 0.55 - 60, H), (0, H)], fill=(150, 16, 26, 235))
    b.alpha_composite(slab)
    # 3D number rotating in
    num = extrude_text(f"#{p['num']}", 'anton', 430, WHITE, depth=34, side=(70, 8, 14))
    pn = prog(t, 0.15, 0.75)
    if pn > 0:
        ry = 75 * (1 - back(pn)) - 14 - 6 * math.sin(t * 0.7)
        im = persp(num, ry=ry, rx=4 * math.sin(t * 0.9))
        im = sweep(im, (t - 0.9) / 1.0, strength=110)
        paste(b, im, 470, H / 2 - 30, alpha=clamp(pn * 2.5), scale=0.9 + 0.1 * eo(pn))
    rx = 960
    p1 = eo(prog(t, 0.35, 0.7))
    kk = f"CASE FILE  /  #{p['num']:02d}"; nk = int(len(kk) * prog(t, 0.35, 0.8))
    paste(b, text_img(kk[:max(1, nk)], 'courier', 44, (230, 200, 200), shadow=False), rx, 250, alpha=p1, anchor='l')
    words = p['name'].split(); lines = wrap_words(words, 'anton', 120, 860)
    for k, ln in enumerate(lines):
        pk = eo(prog(t, 0.4 + k * 0.12, 0.8 + k * 0.12))
        paste(b, text_img(' '.join(ln), 'anton', 120, WHITE), rx - 50 * (1 - pk), 360 + k * 135, alpha=pk, anchor='l')
    yb = 360 + len(lines) * 135
    p2 = eo(prog(t, 0.7, 1.0))
    dr.rectangle((rx, yb - 30, rx + int(820 * p2), yb - 24), fill=RED)
    pc = prog(t, 0.85, 1.15)
    cr = pill('⚠ ' + p['crime'] if False else p['crime'], RED, WHITE, 58)
    paste(b, cr, rx + cr.width / 2, yb + 50, alpha=clamp(pc * 3), scale=0.8 + 0.2 * back(pc))
    py = prog(t, 1.05, 1.35)
    yp = pill(p['years'], (20, 18, 20), WHITE, 46)
    paste(b, yp, rx + yp.width / 2, yb + 150, alpha=clamp(py * 3), scale=0.8 + 0.2 * back(py))
    # scanline
    sy = (t * 420) % (H + 200) - 100
    dr.rectangle((0, sy, W, sy + 3), fill=(255, 255, 255, 40))
    st = tape_strip(W + 300, 76, t * 140, 'CAUTION')
    paste(b, st, W / 2, H - 60 + 140 * (1 - eo(prog(t, 0.1, 0.5))), rot=-1.2)
    fl = clamp(1 - t / 0.16) * 0.85
    out = prog(t, d - 0.22, d)
    return b, dict(flash=max(fl, out * 0.9), zoom=1.0 + 0.035 * t / d, grain=9, dark=True)

def sc_photo3d(t, d, p, fi):
    name = p['img']
    b = dark_photo_bg(name, tint=(30, 10, 20), dim=0.3, blur=18)
    cw, ch = 1100, 640
    src = photo_or_prop(name, int(cw * 1.1), int(ch * 1.1))
    pk = t / max(d, 0.1); s = 1.0 + 0.07 * pk
    w2, h2 = cw / s, ch / s; cx, cy = src.width / 2 + (pk - 0.5) * 26, src.height / 2
    crop = src.resize((cw, ch), Image.BILINEAR, box=(cx - w2 / 2, cy - h2 / 2, cx + w2 / 2, cy + h2 / 2))
    card = Image.new('RGBA', (cw + 24, ch + 24), (238, 234, 226, 255))
    card.paste(crop.convert('RGB'), (12, 12))
    card.putalpha(cached(('rmask', cw + 24, ch + 24), lambda: _rmask(cw + 24, ch + 24, 26)))
    card = sweep(card, (t - 0.5) / 1.6, 0.1, 70)
    pp = eo(prog(t, 0, 0.6))
    ry = 24 * (1 - pp) + 9 - 16 * eio(prog(t, 0, d)); rx = -5 + 3 * math.sin(t * 0.6)
    im = persp(card, ry=ry, rx=rx)
    sh = Image.new('RGBA', (im.width + 160, im.height + 160), (0, 0, 0, 0)); sh.paste((0, 0, 0, 190), (80, 110), im.getchannel('A'))
    sh = sh.resize((sh.width // 4, sh.height // 4)).filter(ImageFilter.GaussianBlur(6)).resize(sh.size, Image.BILINEAR)
    cxp, cyp = W / 2 + 120, 430 + 50 * (1 - pp)
    paste(b, sh, cxp, cyp + 10, alpha=pp, scale=0.9)
    paste(b, im, cxp, cyp, alpha=pp, scale=0.9)
    lower_third(b, p['title'], t, p.get('tags'))
    draw_credit(b, name)
    return b, dict(zoom=1.0 + 0.03 * t / d, grain=8, dark=True)

def sc_hero(t, d, p, fi):
    b = glow_bg((160, 30, 70))
    pth = img_path(p['img'])
    pt = eo(prog(t, 0.05, 0.45))
    ti = text_img(p['title'], 'anton', 104, WHITE); sc = min(1.0, 1500 / ti.width)
    paste(b, ti, W / 2, 120 - 30 * (1 - pt), alpha=pt, scale=sc)
    ImageDraw.Draw(b).rectangle((W / 2 - ti.width * sc / 2, 186, W / 2 - ti.width * sc / 2 + ti.width * sc * eo(prog(t, 0.4, 0.9)), 196), fill=RED)
    cx, cy = W / 2, 600
    if pth:
        im = fit_img(pth, 700, 640)
        pe = prog(t, 0.1, 0.7)
        bob = math.sin(t * 1.7) * 12
        ry = 22 * math.sin(t * 0.8) + 40 * (1 - eo(pe))
        im2 = persp(im, ry=ry, rx=4 * math.sin(t * 1.1))
        # floor shadow
        shw = int(im.width * 0.8)
        sh = cached(('herosh', shw), lambda: _ellipse_shadow(shw, 90))
        paste(b, sh, cx, cy + im.height / 2 + 30, alpha=eo(pe) * (0.85 - bob / 80), scale=1 - bob / 300)
        paste(b, im2, cx, cy + bob + 200 * (1 - back(pe)), alpha=clamp(pe * 2.5), rot=2 * math.sin(t * 0.9))
        hw, hh = im.width / 2, im.height / 2
    else:
        hw, hh = 300, 300
    co = p.get('callouts', [])
    anchors = [(-1, -0.45), (1, 0.0), (-1, 0.5)]
    dr = ImageDraw.Draw(b)
    vd = p.get('_vd', d)
    for i, txt in enumerate(co[:3]):
        sx, sy = anchors[i]; t0 = 0.8 + i * min(0.8, vd * 0.6 / max(1, len(co)))
        pl = prog(t, t0, t0 + 0.4)
        if pl <= 0: continue
        px, py = cx + sx * hw * 0.55, cy + sy * hh * 0.8
        lx, ly = cx + sx * (hw + 170), py - 40
        ex, ey = px + (lx - px) * eo(pl), py + (ly - py) * eo(pl)
        dr.line((px, py, ex, ey), fill=WHITE, width=4)
        rr = 9 + 3 * math.sin(t * 6 + i); dr.ellipse((px - rr, py - rr, px + rr, py + rr), fill=YEL, outline=(20, 20, 20), width=3)
        pc = prog(t, t0 + 0.3, t0 + 0.6)
        lab = pill(txt, YEL if i != 1 else RED, (15, 15, 15) if i != 1 else WHITE, 46)
        paste(b, lab, lx + sx * lab.width / 2, ly, alpha=clamp(pc * 3), scale=0.8 + 0.2 * back(pc))
    return b, dict(zoom=1.0 + 0.04 * t / d, grain=7, dark=True)

def _ellipse_shadow(w, h):
    im = Image.new('RGBA', (w + 80, h + 80), (0, 0, 0, 0)); ImageDraw.Draw(im).ellipse((40, 40, 40 + w, 40 + h), fill=(0, 0, 0, 200))
    return im.filter(ImageFilter.GaussianBlur(22))

def _cork():
    rng = np.random.default_rng(9)
    a = np.ones((H + 120, W + 200, 3), np.float32) * np.array([88, 62, 42]); a += rng.normal(0, 16, (H + 120, W + 200, 1))
    sp = rng.random((H + 120, W + 200)) > 0.985; a[sp] *= 0.6
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1)).convert('RGBA')
    y = np.linspace(-1, 1, H + 120)[:, None]; x = np.linspace(-1, 1, W + 200)[None, :]
    v = (1 - 0.5 * np.clip(np.sqrt(x ** 2 + y ** 2) - 0.3, 0, 1)).astype(np.float32)
    arr = np.asarray(im).astype(np.float32); arr[..., :3] *= v[..., None]
    return Image.fromarray(arr.astype(np.uint8))

def _polaroid3(name, lab):
    w, h = 340, 380
    im = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((20, 30, 20 + w, 30 + h), fill=(0, 0, 0, 170))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(9)))
    dd = ImageDraw.Draw(im); dd.rectangle((20, 20, 20 + w, 20 + h), fill=(242, 240, 232))
    ph = photo_or_prop(name, w - 36, 270)
    im.alpha_composite(ph, (38, 38))
    f = F('anton', 46); dd.text((20 + w / 2 - f.getlength(lab) / 2, 318), lab, font=f, fill=(25, 22, 22))
    return im

def sc_evidence(t, d, p, fi):
    cork = cached('cork3', _cork)
    ox = int(60 + 40 * math.sin(t * 0.3)); oy = int(40 + 20 * t / d)
    b = cork.crop((ox, oy, ox + W, oy + H))
    items = p['items']; n = len(items)
    cols = 3; pos = [(390 + (k % cols) * 570 + (40 if k // cols else -20), 360 + (k // cols) * 420) for k in range(n)]
    vd = p.get('_vd', d)
    # strings
    dr = ImageDraw.Draw(b)
    order = list(range(n))
    for k in range(n - 1):
        t0 = 0.6 + k * min(0.4, vd * 0.5 / n); ps = eo(prog(t, t0, t0 + 0.4))
        if ps <= 0: continue
        (x0, y0), (x1, y1) = pos[order[k]], pos[order[k + 1]]
        y0 -= 150; y1 -= 150
        pts = []
        for j in range(21):
            u = j / 20 * ps; x = x0 + (x1 - x0) * u; y = y0 + (y1 - y0) * u + 60 * math.sin(math.pi * u) * (0.5 if abs(y1 - y0) < 50 else 0.2)
            pts.append((x, y))
        dr.line(pts, fill=(170, 10, 20), width=6); dr.line([(x, y - 2) for x, y in pts], fill=(230, 60, 60), width=2)
    for k, (name, lab) in enumerate(items):
        x, y = pos[k]; pi = prog(t, k * 0.12, 0.45 + k * 0.12)
        if pi <= 0: continue
        card = cached(('pol3', name, lab), lambda name=name, lab=lab: _polaroid3(name, lab))
        rot = ((k * 37) % 9 - 4) + (1 - eo(pi)) * 14
        paste(b, card, x, y - 60 * (1 - eo(pi)), alpha=clamp(pi * 2.5), rot=rot, scale=1.15 - 0.15 * eo(pi))
        if pi > 0.6:
            dr.ellipse((x - 14, y - 164, x + 14, y - 136), fill=(220, 30, 30)); dr.ellipse((x - 6, y - 158, x + 1, y - 151), fill=(255, 150, 150))
    pt = eo(prog(t, 0.0, 0.4))
    tb = box_img(p['title'], 900, 110, YEL, (15, 15, 15), 66)
    paste(b, tb, W / 2, 70 - 80 * (1 - pt), alpha=pt, rot=-1)
    if p.get('final'):
        pc = prog(t, max(1.6, vd * 0.7), max(1.6, vd * 0.7) + 0.3)
        paste(b, stamp_img(p['final'], RED, 120), W / 2, H / 2 + 20, alpha=clamp(pc * 3), scale=2 - back(pc), rot=-6)
    return b, dict(zoom=1.0 + 0.05 * t / d, grain=8)

def sc_tags_burst3(t, d, p, fi):
    b = glow_bg((120, 20, 30), 0.5)
    pt = eo(prog(t, 0.05, 0.4))
    paste(b, text_img(p['title'], 'anton', 96, WHITE), W / 2, 130 - 30 * (1 - pt), alpha=pt)
    items = p['items']; vd = p.get('_vd', d)
    rng = random.Random(len(items) * 7 + len(p['title']))
    slots = [(470, 360), (1450, 340), (960, 520), (420, 720), (1480, 720), (960, 880), (960, 320)]
    for i, it in enumerate(items):
        x, y = slots[i % len(slots)]; t0 = 0.3 + i * min(0.7, vd * 0.75 / len(items))
        pi = prog(t, t0, t0 + 0.35)
        if pi <= 0: continue
        col = [RED, YEL, WHITE][i % 3]; fg = WHITE if col == RED else (15, 15, 15)
        pl = pill(it, col, fg, 92, padx=40, pady=16)
        rot = rng.uniform(-7, 7)
        shake = math.sin((t - t0) * 70) * 8 * clamp(1 - (t - t0) / 0.3)
        paste(b, pl, x + shake + math.sin(t * 0.8 + i) * 6, y + math.cos(t * 0.7 + i) * 5, alpha=clamp(pi * 3), scale=1.6 - 0.6 * back(pi), rot=rot)
    return b, dict(zoom=1.0 + 0.04 * t / d, grain=8, dark=True)

def _digit_strip(size, col):
    f = F('anton', size); asc, desc = f.getmetrics(); dh = int(size * 1.08)
    dw = int(max(f.getlength(str(k)) for k in range(10))) + 20
    im = Image.new('RGBA', (dw, dh * 11), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k in range(11):
        s = str(k % 10); d.text((dw / 2 - f.getlength(s) / 2, k * dh + (dh - asc - desc) / 2), s, font=f, fill=col, stroke_width=3, stroke_fill=(40, 20, 0))
    return im, dw, dh

def sc_counter(t, d, p, fi):
    b = bg('red' if p['num'] >= 1000 else 'dark')
    num = int(p['num']); s = f"{num:,}" + p.get('suffix', '')
    size = 250 if len(s) <= 6 else 200
    strip, dw, dh = cached(('dstrip', size), lambda: _digit_strip(size, YEL))
    f = F('anton', size)
    widths = [dw if c.isdigit() else f.getlength(c) + 10 for c in s]
    tot = sum(widths); x = W / 2 - tot / 2; y = 430 - dh / 2
    digits = [i for i, c in enumerate(s) if c.isdigit()]
    box = Image.new('RGBA', (int(tot) + 40, dh), (0, 0, 0, 0))
    bx = 20
    for i, c in enumerate(s):
        if c.isdigit():
            di = digits.index(i); t0 = 0.2 + di * 0.12; t1 = t0 + 1.0 + 0.25 * di
            pr = eo(prog(t, t0, t1)); spins = 2 + (len(digits) - di) // 2
            pos = (int(c) + 10 * spins) * pr; fr = pos % 10
            yy = fr * dh
            crop = strip.crop((0, int(yy), dw, int(yy) + dh))
            speed = (1 - pr) * 3
            if speed > 0.3: crop = crop.filter(ImageFilter.BoxBlur(0)).resize((dw, max(1, dh // 3))).resize((dw, dh))
            box.alpha_composite(crop, (int(bx), 0))
        else:
            pc = prog(t, 0.6, 0.9)
            ci = text_img(c, 'anton', size, YEL, stroke=3, sfill=(40, 20, 0), shadow=False)
            if pc > 0: box.alpha_composite(set_alpha(ci, pc), (int(bx), int(dh / 2 - ci.height / 2 + 10)))
        bx += widths[i]
    # fade top/bottom edges of the rolling window
    m = cached(('cmask', box.width, dh), lambda: Image.fromarray((np.clip(np.minimum(np.linspace(0, 1, dh), np.linspace(1, 0, dh)) * 6, 0, 1)[:, None] * 255 * np.ones((1, box.width))).astype(np.uint8)))
    box.putalpha(ImageChops.multiply(box.getchannel('A'), m))
    sh = Image.new('RGBA', box.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 170), (0, 0), box.getchannel('A'))
    pin = prog(t, 0.0, 0.3)
    paste(b, sh.filter(ImageFilter.GaussianBlur(10)), W / 2 + 6, 440, alpha=pin)
    paste(b, box, W / 2, 430, alpha=pin)
    pl = eo(prog(t, 0.5, 0.9)); paste(b, text_img(p['label'], 'anton', 96, WHITE), W / 2, 680 + 30 * (1 - pl), alpha=pl)
    if p.get('sub'):
        pu = prog(t, 1.0, 1.3); paste(b, pill(p['sub'], RED if p['num'] < 1000 else (20, 18, 20), WHITE, 44), W / 2, 800, alpha=clamp(pu * 3), scale=0.8 + 0.2 * back(pu))
    return b, dict(zoom=1.0 + 0.04 * t / d, dark=True)

def _paper_img(p):
    pw, ph = 1500, 1000
    old = p.get('old')
    im = paper(pw, ph, 5 if not old else 8).copy(); dd = ImageDraw.Draw(im)
    if old:
        a = np.asarray(im.convert("RGB")).astype(np.float32); a *= np.array([1.0, 0.93, 0.78]); im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA"); dd = ImageDraw.Draw(im)
    f = F('old', 86 if len(p['paper']) < 24 else 70); s = p['paper']; dd.text((pw / 2 - f.getlength(s) / 2, 34), s, font=f, fill=(25, 22, 22))
    dd.line((50, 150, pw - 50, 150), fill=(25, 22, 22), width=4); dd.line((50, 158, pw - 50, 158), fill=(25, 22, 22), width=1)
    dd.text((60, 168), p['date'], font=F('courier', 30), fill=(40, 40, 40))
    dd.line((50, 212, pw - 50, 212), fill=(25, 22, 22), width=2)
    words = p['head'].split(); hs = 104 if len(p['head']) < 40 else 88
    lines = wrap_words(words, 'serif', hs, pw - 140); f = F('serif', hs); lh = hs * 1.12
    hlw = set(p.get('hl', '').split()); boxes = []; y = 240
    for ln in lines:
        s = ' '.join(ln); x = pw / 2 - f.getlength(s) / 2
        for wd in ln:
            ww = f.getlength(wd)
            if wd in hlw: boxes.append((x - 6, y + hs * 0.18, x + ww + 6, y + hs * 1.12))
            x += ww + f.getlength(' ')
        dd.text((pw / 2 - f.getlength(s) / 2, y), s, font=f, fill=(18, 16, 16)); y += lh
    sf_ = F('interm', 38); y += 20
    for ln in wrap_words(p['sub'].split(), 'interm', 38, pw - 220):
        s = ' '.join(ln); dd.text((pw / 2 - sf_.getlength(s) / 2, y), s, font=sf_, fill=(60, 55, 55)); y += 50
    y += 30; rng = random.Random(4)
    for col in range(3):
        cx0 = 70 + col * (pw - 140) / 3
        for k in range(int((ph - y - 30) / 26)):
            dd.rectangle((cx0, y + k * 26, cx0 + (pw - 140) / 3 - 40 - rng.randint(0, 120) * (k % 5 == 4), y + k * 26 + 10), fill=(150, 145, 140))
    return im, boxes, lines, hs, lh

def sc_paper_spin(t, d, p, fi):
    b = bg('dark')
    base, boxes, lines, hs, lh = cached(('pspin', p['head'], p['paper']), lambda: _paper_img(p))
    im = base
    ph_ = eo(prog(t, 1.2, 1.9))
    if boxes and ph_ > 0:
        im = base.copy(); lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        tot = sum(bx[2] - bx[0] for bx in boxes); acc = 0
        for bx in boxes:
            wd = bx[2] - bx[0]; frac = clamp((ph_ * tot - acc) / wd); acc += wd
            if frac > 0: dl.rectangle((bx[0], bx[1], bx[0] + wd * frac, bx[3]), fill=(255, 222, 40, 120))
        im = Image.alpha_composite(im, lay)
    ps = prog(t, 0.0, 0.75)
    if ps < 1:
        e = eo(ps); ang = 900 * (1 - e) - 3; sc = 0.05 + 0.93 * e
        small = im.resize((im.width // 2, im.height // 2), Image.BILINEAR)
        for j, w_ in enumerate([0.35, 0.65, 1.0]):
            e2 = eo(max(0, ps - 0.03 * (2 - j))); a2 = 900 * (1 - e2) - 3
            paste(b, small, W / 2, H / 2 + 40, scale=(0.05 + 0.93 * e2) * 2, rot=a2, alpha=w_ * clamp(ps * 4))
        return b, dict(zoom=1.0, grain=9, dark=True)
    z = 1.0 + 0.22 * eio(prog(t, 0.9, d))
    paste(b, im, W / 2, H / 2 + 40 + 230 * (z - 1), scale=0.98 * z, rot=-3 + 1.5 * eio(prog(t, 0.75, d)))
    sh = clamp(1 - (t - 0.75) / 0.25) if t > 0.75 else 0
    return b, dict(zoom=1.0, grain=9, shake=(math.sin(fi * 2.1) * 12 * sh, math.cos(fi * 1.7) * 12 * sh), flash=0.25 * sh, dark=True)

def sc_email(t, d, p, fi):
    b = bg('dark')
    cw, ch = 1300, 720
    def frame():
        im = Image.new('RGBA', (cw, ch), (250, 250, 252, 255)); dd = ImageDraw.Draw(im)
        dd.rectangle((0, 0, cw, 70), fill=(232, 233, 238))
        for k, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]): dd.ellipse((26 + k * 36, 24, 48 + k * 36, 46), fill=c)
        dd.text((cw / 2 - F('pops', 30).getlength('Inbox') / 2, 16), 'Inbox', font=F('pops', 30), fill=(90, 90, 96))
        rows = [('From:', p['frm']), ('To:', p['to']), ('Subject:', p['subj'])]
        for i, (k, v) in enumerate(rows):
            y = 100 + i * 62
            dd.text((50, y), k, font=F('pops', 34), fill=(130, 130, 140)); dd.text((230, y), v, font=F('pop', 34), fill=INK)
            dd.line((50, y + 54, cw - 50, y + 54), fill=(225, 225, 230), width=2)
        return im
    im = cached(('emailf', p['frm'], p['subj']), frame).copy(); dd = ImageDraw.Draw(im)
    txt = p['text']; vd = p.get('_vd', d)
    n = int(len(txt) * prog(t, 0.6, 0.6 + min(2.4, vd * 0.45)))
    f = F('pops', 58); lines = wrap_words(txt.split(), 'pops', 58, cw - 140)
    hl = p.get('hl', ''); hl_end = len(hl)
    ph_ = eo(prog(t, 0.6 + min(2.4, vd * 0.45) + 0.2, 0.6 + min(2.4, vd * 0.45) + 0.7))
    y = 330; shown = 0
    for li, ln in enumerate(lines):
        s = ' '.join(ln); k = max(0, min(len(s), n - shown)); shown += len(s) + 1
        if li == 0 and hl and ph_ > 0:
            wv = f.getlength(hl); dd.rectangle((66, y + 6, 66 + (wv + 10) * ph_, y + 78), fill=(255, 222, 40))
        if k > 0: dd.text((70, y), s[:k], font=f, fill=INK)
        if 0 < k < len(s) or (k == len(s) and n < len(txt) and shown - 1 >= n):
            cx = 70 + f.getlength(s[:k]) + 4
            if int(t * 4) % 2 == 0: dd.rectangle((cx, y + 10, cx + 5, y + 76), fill=INK)
        y += 86
    im.putalpha(cached(('emask', cw, ch), lambda: _rmask(cw, ch, 22)))
    full = Image.new('RGBA', (cw + 120, ch + 120), (0, 0, 0, 0)); full.alpha_composite(cached(('rcsh', cw, ch, 22), lambda: _rshadow(cw, ch, 22))); full.alpha_composite(im, (60, 50))
    pp = eo(prog(t, 0, 0.5))
    ry = 18 * (1 - pp) - 4 + 3 * math.sin(t * 0.5)
    full = persp(full, ry=ry, rx=-3)
    z = 1 + 0.08 * eio(prog(t, 0.6, d))
    paste(b, full, W / 2, H / 2 + 30 + 60 * (1 - pp), alpha=pp, scale=z)
    if ph_ >= 1:
        pr = prog(t, 0.6 + min(2.4, vd * 0.45) + 0.7, 0.6 + min(2.4, vd * 0.45) + 1.2)
        paste(b, pill('READ IN COURT', RED, WHITE, 50), W / 2 + 430, 180, alpha=clamp(pr * 3), scale=0.8 + 0.2 * back(pr), rot=6)
    return b, dict(zoom=1.0 + 0.02 * t / d, grain=7, dark=True)

# better kinetic text: words spring in with tilt, key words get a wiping highlight box
def sc_kinetic(t, d, p, fi):
    b = bg('dark')
    if p.get('kicker'): kicker(b, p['kicker'], t)
    words = p['text'].split(); hi = set(p.get('hi', []))
    size = 170 if len(p['text']) < 22 else (140 if len(p['text']) < 40 else 118)
    lines = wrap_words(words, 'anton', size, 1640)
    f = F('anton', size); sp = f.getlength(' ') * 1.15; lh = size * 1.25
    vd = p.get('_vd', d); nw = len(words); idx = 0
    y0 = H / 2 + 40 - lh * (len(lines) - 1) / 2
    dr = ImageDraw.Draw(b); hcount = 0
    for li, ln in enumerate(lines):
        tw = sum(f.getlength(w) for w in ln) + sp * (len(ln) - 1); x = W / 2 - tw / 2
        for wd in ln:
            t0 = 0.1 + (idx / max(1, nw)) * min(vd * 0.7, 3.0)
            pw = prog(t, t0, t0 + 0.22); ww = f.getlength(wd)
            if wd in hi:
                pb = eo(prog(t, t0 + 0.1, t0 + 0.4))
                col_box = RED if hcount % 2 == 0 else YEL
                if pb > 0:
                    dr.rectangle((x - 14, y0 + li * lh - size * 0.52, x - 14 + (ww + 28) * pb, y0 + li * lh + size * 0.52), fill=col_box)
                col = WHITE if col_box == RED else (15, 15, 15)
                hcount += 1
            else:
                col = WHITE
            im = text_img(wd, 'anton', size, col, shadow=wd not in hi)
            paste(b, im, x + ww / 2, y0 + li * lh + 30 * (1 - eo(pw)), scale=1.3 - 0.3 * back(pw), alpha=clamp(pw * 2.5), rot=(1 - eo(pw)) * 8)
            x += ww + sp; idx += 1
    return b, dict(zoom=1.0 + 0.05 * t / d, dark=True)

# dark comment card (keeps the crime-doc look at the end)
for k, v in list(globals().items()):
    if k.startswith('sc_') and getattr(v, '__module__', '') == __name__: R.SCENES[k[3:]] = v

# ------------------------------------------------------------------ frame pipeline
_rng = np.random.default_rng(21)
DUST = [(_rng.uniform(0, W), _rng.uniform(0, H), _rng.uniform(1.5, 4.5), _rng.uniform(-12, 12), _rng.uniform(-20, -4), _rng.uniform(0, 6.28)) for _ in range(55)]
def _dot(r):
    s = int(r * 6) + 2; im = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    ImageDraw.Draw(im).ellipse((s / 2 - r, s / 2 - r, s / 2 + r, s / 2 + r), fill=(255, 235, 210, 150))
    return im.filter(ImageFilter.GaussianBlur(r * 0.8))
DOTS = {k: _dot(k) for k in (2, 3, 4)}

def add_dust(img, T):
    for (x, y, r, vx, vy, ph) in DUST:
        xx = (x + vx * T + 20 * math.sin(T * 0.4 + ph)) % W; yy = (y + vy * T) % H
        a = 0.35 + 0.35 * math.sin(T * 1.3 + ph)
        dot = DOTS[min(4, max(2, int(round(r))))]
        if a > 0.05:
            if 0 <= xx < W - dot.width and 0 <= yy < H - dot.height: img.alpha_composite(set_alpha(dot, a), (int(xx), int(yy)))

def _leak():
    w, h = W // 4, H // 4
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    out = np.zeros((h, w * 3, 3), np.float32)
    rng = np.random.default_rng(5)
    for k in range(7):
        cx = rng.uniform(0, w * 3); cy = rng.uniform(-0.2, 1.2) * h; r = rng.uniform(0.25, 0.5) * h
        col = np.array([[255, 120, 40], [255, 60, 90], [255, 190, 90]][k % 3], np.float32)
        X, Y = np.meshgrid(np.arange(w * 3), np.arange(h))
        out += np.exp(-(((X - cx) / (r * 1.6)) ** 2 + ((Y - cy) / r) ** 2))[..., None] * col
    return np.clip(out, 0, 255)
LEAK = _leak()

def render_frame(beat, t, d, fi):
    img, opt = R.SCENES[beat['v']](t, d, beat, fi)
    dark = not opt.get('light')
    T = fi / FPS
    if dark and beat['v'] not in ('video', 'micro', 'ekg', 'flatline'):
        img = img.copy() if img.mode == 'RGBA' else img.convert('RGBA'); add_dust(img, T)
    z = opt.get('zoom', 1.0)
    if beat['v'] not in ('chapter', 'case3d'): z *= 1.0 + 0.025 * (1 - eo(prog(t, 0, 0.3)))
    sh = opt.get('shake', (0, 0))
    drift = (math.sin(t * 0.9) * 5 + math.sin(t * 2.3) * 1.5, math.cos(t * 0.7) * 4)
    sh = (sh[0] + drift[0], sh[1] + drift[1])
    if opt.get('light'):
        gv = R.VIG; R.VIG = R2.LIGHTVIG
        out = R.post(img, fi, zoom=max(z, 1.02), grain=opt.get('grain', 4), shake=sh, flash=opt.get('flash', 0), tint=opt.get('tint'))
        R.VIG = gv
    else:
        out = R.post(img, fi, zoom=max(z, 1.02), grain=opt.get('grain', 8.0), shake=sh, flash=opt.get('flash', 0), tint=opt.get('tint'))
    if dark:
        # drifting light leak (very subtle) + chromatic fringe
        lk = LEAK; off = int((T * 14) % (lk.shape[1] - W // 4))
        crop = lk[:, off:off + W // 4]
        inten = 0.10 + 0.06 * math.sin(T * 0.37)
        up = np.asarray(Image.fromarray(crop.astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32)
        o = out.astype(np.float32); o = o + up * inten * (1 - o / 255)
        o[..., 0] = np.roll(o[..., 0], 2, axis=1); o[..., 2] = np.roll(o[..., 2], -2, axis=1)
        out = np.clip(o, 0, 255).astype(np.uint8)
    k = int(round(t * FPS)); v = beat['v']; idx = beat.get('_i', 0)
    if k < 6 and v in ('case3d', 'title3'):
        # digital glitch in: displaced slices + RGB split
        rng = np.random.default_rng(fi); s = 1 - k / 6
        o = out.copy()
        for _ in range(int(10 * s) + 2):
            y0 = rng.integers(0, H - 40); hh = rng.integers(8, 60); dx = int(rng.integers(-180, 180) * s)
            o[y0:y0 + hh] = np.roll(o[y0:y0 + hh], dx, axis=1)
        o[..., 0] = np.roll(o[..., 0], int(24 * s), axis=1); o[..., 2] = np.roll(o[..., 2], -int(24 * s), axis=1)
        out = o
    elif k < 5 and v in ('kinetic', 'counter', 'stat', 'stat3', 'verdict', 'stamp'):
        # zoom-blur punch in
        s = (1 - k / 5) ** 2; a = out.astype(np.float32); acc = a.copy(); im = Image.fromarray(out)
        for j in range(1, 5):
            zz = 1 + 0.06 * j * s; cw, ch = W / zz, H / zz
            acc += np.asarray(im.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))).astype(np.float32)
        out = (acc / 5).astype(np.uint8)
    elif k < 5 and v not in ('cold_open', 'paper_spin'):
        # whip pan, alternating direction
        s = (1 - k / 5) ** 2; dirn = 1 if idx % 2 == 0 else -1
        off = int(260 * s) * dirn; a = out.astype(np.float32); acc = np.zeros_like(a)
        for j in range(7): acc += np.roll(a, off - int(j * 60 * s) * dirn, axis=1)
        out = (acc / 7).astype(np.uint8)
    return out

R.render_frame = render_frame
