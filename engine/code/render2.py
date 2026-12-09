# Extra scene types (Mr. Company-style light scenes + upgrades) on top of render.py
import math, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
import render as R
from render import *  # noqa

INK = (22, 22, 26)
FONTS['pop'] = FD + 'Poppins-Bold.ttf'; FONTS['popx'] = FD + 'Poppins-ExtraBold.ttf'; FONTS['pops'] = FD + 'Poppins-SemiBold.ttf'

def light_bg():
    def mk():
        y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
        r = np.sqrt((x - 0.5) ** 2 + (y - 0.42) ** 2 * 1.4)
        v = 246 - 40 * np.clip(r, 0, 1) ** 1.5
        a = np.stack([v, v, v + 2], -1)
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    return cached('lightbg', mk).copy()

def ul_title(base, text, t, y=120, size=84, ul_words=None, color=INK):
    """Mr. Company style: black bold title with red underline under key words."""
    p = eo(prog(t, 0.05, 0.45))
    words = text.split(); f = F('pop', size); sp = f.getlength(' ')
    tw = sum(f.getlength(w) for w in words) + sp * (len(words) - 1); x = W / 2 - tw / 2
    ulw = set(ul_words or [])
    for i, w in enumerate(words):
        im = text_img(w, 'pop', size, color, shadow=False)
        ww = f.getlength(w)
        paste(base, im, x + ww / 2, y - 20 * (1 - p), alpha=p)
        if w in ulw:
            pu = eo(prog(t, 0.45, 0.8))
            ImageDraw.Draw(base).rectangle((x, y + size * 0.52, x + ww * pu, y + size * 0.52 + 10), fill=RED)
        x += ww + sp

def rounded_card(name, w, h, t, d, radius=34):
    src = load_photo(name, int(w * 1.1), int(h * 1.1), grade=False)
    if src is None: return None
    p = t / max(d, 0.1); s = 1.0 + 0.07 * p
    cw, ch = w / s, h / s; cx, cy = src.width / 2 + (p - 0.5) * 24, src.height / 2
    crop = src.resize((w, h), Image.BILINEAR, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2))
    key = ('rcmask', w, h, radius)
    m = cached(key, lambda: _rmask(w, h, radius))
    card = Image.new('RGBA', (w + 120, h + 120), (0, 0, 0, 0))
    sh = cached(('rcsh', w, h, radius), lambda: _rshadow(w, h, radius))
    card.alpha_composite(sh)
    c = crop.convert('RGBA'); c.putalpha(m)
    card.alpha_composite(c, (60, 50))
    return card

def _rmask(w, h, r):
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); return m

def _rshadow(w, h, r):
    sh = Image.new('RGBA', (w + 120, h + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((60, 75, 60 + w, 75 + h), r, fill=(0, 0, 0, 110))
    return sh.filter(ImageFilter.GaussianBlur(22))

def sc_card(t, d, p, fi):
    b = light_bg()
    ul_title(b, p['title'], t, y=110, ul_words=p['title'].split()[-1:])
    card = rounded_card(p['img'], 1080, 640, t, d)
    pp = eo(prog(t, 0.05, 0.5))
    if card is not None:
        paste(b, card, W / 2, 575 + 60 * (1 - pp), alpha=pp, scale=0.94 + 0.06 * pp)
        c = credit(p['img'])
        if c: paste(b, text_img(c, 'interm', 20, (90, 90, 90), shadow=False), W - 30, H - 30, alpha=0.7, anchor='r')
    if p.get('tags'): tags_row(b, p['tags'], t, 0.7, 965)
    return b, dict(zoom=1.0 + 0.03 * t / d, grain=4, light=True)

def sc_title2(t, d, p, fi):
    b = light_bg()
    p1 = eo(prog(t, 0.1, 0.5))
    paste(b, text_img(p['line1'], 'popx', 120, INK, shadow=False), W / 2, 430 - 30 * (1 - p1), alpha=p1)
    p2 = eo(prog(t, 0.45, 0.85))
    im = text_img(p['line2'], 'popx', 96, RED, shadow=False)
    paste(b, im, W / 2, 590 + 30 * (1 - p2), alpha=p2)
    pu = eo(prog(t, 0.9, 1.4))
    ImageDraw.Draw(b).rectangle((W / 2 - im.width / 2, 660, W / 2 - im.width / 2 + im.width * pu, 672), fill=INK)
    fl = clamp(1 - t / 0.2) * 0.7
    return b, dict(zoom=1.0 + 0.04 * t / d, grain=4, light=True, flash=fl)

def sc_chapter(t, d, p, fi):
    b = bg('black')
    pn = eo(prog(t, 0.05, 0.4))
    num = text_img(f"{p['num']:02d}", 'anton', 520, (40, 36, 40), shadow=False)
    paste(b, num, 560 - 60 * (1 - pn), H / 2, alpha=pn)
    paste(b, text_img(f"CHAPTER {p['num']}", 'bebas', 64, RED, shadow=False, spacing=8), 760, 400, alpha=eo(prog(t, 0.2, 0.5)), anchor='l')
    p2 = eo(prog(t, 0.3, 0.7))
    nm = text_img(p['name'], 'anton', 120, WHITE)
    sc = min(1.0, 1050 / nm.width)
    paste(b, nm, 760 + 40 * (1 - p2), 520, alpha=p2, anchor='l', scale=sc)
    ImageDraw.Draw(b).rectangle((765, 600, 765 + 600 * eo(prog(t, 0.5, 0.9)), 607), fill=RED)
    paste(b, text_img(p['years'], 'bebas', 60, (190, 185, 180), shadow=False, spacing=4), 765, 660, alpha=prog(t, 0.7, 1.0), anchor='l')
    fl = clamp(1 - t / 0.15) * 0.9
    out = prog(t, d - 0.25, d)
    return b, dict(zoom=1.0 + 0.04 * t / d, grain=12, flash=max(fl, out * 0.8))

def sc_versus(t, d, p, fi):
    b = light_bg(); ul_title(b, p['title'], t, y=110, ul_words=p['title'].split()[-1:])
    (na, va), (nb, vb) = p['a'], p['b_']
    pc = eo(prog(t, 0.4, 2.2))
    dr = ImageDraw.Draw(b)
    for i, (nm, v, col) in enumerate([(na, va, (0, 140, 70)), (nb, vb, RED)]):
        cx = W / 2 + (i - 0.5) * 760
        pi = eo(prog(t, 0.2 + i * 0.2, 0.6 + i * 0.2))
        bh = 520 * (v / max(va, vb)) * pc
        dr.rounded_rectangle((cx - 150, 930 - bh, cx + 150, 930), 18, fill=col)
        paste(b, text_img(fmt_num(v * pc), 'popx', 96, INK, shadow=False), cx, 930 - bh - 70, alpha=pi)
        paste(b, text_img(nm, 'pop', 60, INK, shadow=False), cx, 990, alpha=pi)
    if pc > 0.98:
        pw = prog(t, 2.3, 2.6)
        paste(b, pill('#1 IN THE WORLD', YEL, INK, 46), W / 2 - 380, 260, alpha=clamp(pw * 3), scale=0.8 + 0.2 * back(pw))
    return b, dict(zoom=1.0 + 0.03 * t / d, grain=4, light=True)

def sc_linechart(t, d, p, fi):
    b = light_bg(); ul_title(b, p['title'], t, y=110, ul_words=p['title'].split()[-1:])
    pts = p['pts']; x0, x1, y0, y1 = 260, 1720, 900, 260
    ys = [v for _, v in pts]; lo, hi = min(ys) * 0.9, max(ys) * 1.03
    if len(pts) <= 3: lo = 0
    yr0, yr1 = pts[0][0], pts[-1][0]
    def P(yr, v): return (x0 + (x1 - x0) * (yr - yr0) / max(1, yr1 - yr0), y0 - (y0 - y1) * (v - lo) / (hi - lo))
    dr = ImageDraw.Draw(b)
    for k in range(5):
        yy = y0 - (y0 - y1) * k / 4; dr.line((x0, yy, x1, yy), fill=(205, 205, 210), width=2)
        paste(b, text_img(fmt_num(lo + (hi - lo) * k / 4), 'pops', 30, (110, 110, 115), shadow=False), x0 - 20, yy, anchor='r')
    vd = p.get('_vd', d); pl = eio(prog(t, 0.4, 0.4 + min(vd * 0.8, 4.5)))
    xy = [P(a, v) for a, v in pts]
    n = len(xy); upto = pl * (n - 1)
    peak = p.get('peak', 0)
    for i in range(n - 1):
        if i > upto: break
        fr = clamp(upto - i)
        xa, ya = xy[i]; xb, yb = xy[i + 1]
        col = RED if i >= peak else (0, 140, 70)
        dr.line((xa, ya, xa + (xb - xa) * fr, ya + (yb - ya) * fr), fill=col, width=10)
    for i, (xx, yy) in enumerate(xy):
        if i > upto + 0.01: break
        dr.ellipse((xx - 13, yy - 13, xx + 13, yy + 13), fill=WHITE, outline=INK, width=5)
        paste(b, text_img(str(pts[i][0]), 'pops', 32, (90, 90, 95), shadow=False), xx, y0 + 40)
        if i == peak or i == n - 1:
            lab = ('PEAK: ' if i == peak else '') + fmt_num(pts[i][1])
            paste(b, pill(lab, YEL if i == peak else RED, INK if i == peak else WHITE, 40), xx, yy - 60)
    return b, dict(zoom=1.0 + 0.025 * t / d, grain=4, light=True)

def sc_bars(t, d, p, fi):
    b = light_bg(); ul_title(b, p['title'], t, y=110, ul_words=p['title'].split()[-1:])
    bars = p['bars']; n = len(bars); mx = max(v for _, v in bars) * 1.1
    bw = 220; gap = 120; tot = n * bw + (n - 1) * gap; x = W / 2 - tot / 2
    dr = ImageDraw.Draw(b); vd = p.get('_vd', d)
    for i, (lab, v) in enumerate(bars):
        t0 = 0.3 + i * min(0.8, vd * 0.7 / n); pi = eo(prog(t, t0, t0 + 0.7))
        bh = 560 * v / mx * pi
        dr.rounded_rectangle((x, 920 - bh, x + bw, 920), 16, fill=RED if i == int(np.argmax([vv for _, vv in bars])) else (60, 60, 66))
        if pi > 0.05: paste(b, text_img('-' + fmt_num(v * pi), 'popx', 64, INK, shadow=False), x + bw / 2, 920 - bh - 50)
        paste(b, text_img(lab, 'pop', 50, INK, shadow=False), x + bw / 2, 975, alpha=clamp(pi * 3))
        x += bw + gap
    return b, dict(zoom=1.0 + 0.03 * t / d, grain=4, light=True)

def sc_pie(t, d, p, fi):
    b = light_bg(); ul_title(b, p['title'], t, y=110, ul_words=p['title'].split()[-2:])
    cx, cy, r = 700, 590, 330
    dr = ImageDraw.Draw(b)
    dr.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(215, 215, 220))
    vd = p.get('_vd', d); a0 = -90
    cols = [RED, (240, 150, 30)]
    for i, (lab, v) in enumerate(p['slices']):
        t0 = 0.6 + i * vd * 0.3; pi = eo(prog(t, t0, t0 + 0.8))
        ang = 360 * v / 100 * 3.0 * pi  # exaggerate x3 for visibility? keep honest below
        ang = 360 * v / 100 * pi
        if ang > 0.5: dr.pieslice((cx - r - 18 * (i == 0), cy - r, cx + r, cy + r), a0, a0 + ang, fill=cols[i])
        a0 += 360 * v / 100
        ly = 450 + i * 130
        paste(b, text_img(f"{v:g}%", 'popx', 90, cols[i], shadow=False), 1200, ly, anchor='l', alpha=clamp(pi * 2))
        paste(b, text_img(lab, 'pop', 54, INK, shadow=False), 1430, ly + 6, anchor='l', alpha=clamp(pi * 2))
    dr.ellipse((cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55), fill=(240, 240, 242))
    pt = prog(t, vd * 0.6, vd * 0.6 + 0.4)
    paste(b, text_img(p['total'], 'popx', 110, RED, shadow=False), cx, cy - 10, alpha=pt)
    paste(b, text_img('= ' + p['total'] + ' OFF THE TOP', 'popx', 66, INK, shadow=False), 1200, 770, anchor='l', alpha=pt)
    return b, dict(zoom=1.0 + 0.03 * t / d, grain=4, light=True)

def sc_price(t, d, p, fi):
    b = light_bg()
    tag = cached(('tag', p['new']), lambda: _tag(p['new']))
    pp = prog(t, 0.2, 0.5)
    if p.get('old'):
        po = eo(prog(t, 0.0, 0.3))
        paste(b, text_img(p['old'], 'popx', 170, (140, 140, 145), shadow=False), W / 2 - 520, H / 2 - 40, alpha=po)
        ps = eo(prog(t, 0.35, 0.6)); dr = ImageDraw.Draw(b)
        dr.line((W / 2 - 680, H / 2 - 10, W / 2 - 680 + 330 * ps, H / 2 - 80 + 0 * ps), fill=RED, width=16)
        paste(b, text_img('->', 'popx', 140, INK, shadow=False), W / 2 - 230, H / 2 - 40, alpha=ps)
        cx = W / 2 + 280; pp = prog(t, 0.6, 0.9)
    else:
        cx = W / 2
    paste(b, tag, cx, H / 2 - 20, scale=1.4 - 0.4 * back(pp), alpha=clamp(pp * 3), rot=-8 + 3 * math.sin(t * 1.5))
    paste(b, text_img(p['label'], 'popx', 90, INK, shadow=False), W / 2, 860, alpha=eo(prog(t, 0.8, 1.2)))
    if p.get('sub'): paste(b, pill(p['sub'], RED, WHITE, 44), W / 2, 970, alpha=prog(t, 1.1, 1.4))
    return b, dict(zoom=1.0 + 0.03 * t / d, grain=4, light=True)

def _tag(txt):
    w, h = 620, 380; im = Image.new('RGBA', (w + 80, h + 80), (0, 0, 0, 0))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    poly = [(40, 40 + h / 2), (40 + 140, 40), (40 + w, 40), (40 + w, 40 + h), (40 + 140, 40 + h)]
    sd.polygon([(x, y + 16) for x, y in poly], fill=(0, 0, 0, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im); d.polygon(poly, fill=YEL); d.ellipse((120, 40 + h / 2 - 22, 164, 40 + h / 2 + 22), fill=(240, 240, 242))
    f = F('popx', 190 if len(txt) < 4 else 150); d.text((40 + 140 + (w - 140) / 2 - f.getlength(txt) / 2, 40 + h / 2 - 140 if len(txt) < 4 else 40 + h / 2 - 110), txt, font=f, fill=INK)
    return im

def sc_cannibal(t, d, p, fi):
    b = bg('dark'); title_top(b, p['title'], t)
    rng = random.Random(3); dr = ImageDraw.Draw(b)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for x in range(160, W - 160, 120): dl.line((x, 200, x, 1000), fill=(70, 64, 70, 255), width=3)
    for y in range(220, 1000, 110): dl.line((160, y, W - 160, y), fill=(70, 64, 70, 255), width=3)
    b.alpha_composite(lay)
    n = int(4 + 40 * eio(prog(t, 0.3, min(d * 0.8, 4.5))))
    pts = [(rng.uniform(300, W - 300), rng.uniform(300, 950)) for _ in range(44)]
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
    for (x, y) in pts[:n]: do.ellipse((x - 170, y - 170, x + 170, y + 170), fill=(214, 32, 39, 34), outline=(214, 32, 39, 120), width=2)
    b.alpha_composite(ov)
    for i, (x, y) in enumerate(pts[:n]):
        dr.ellipse((x - 16, y - 16, x + 16, y + 16), fill=YEL, outline=INK, width=4)
    paste(b, pill(f"{n} STORES  /  SAME CUSTOMERS", RED, WHITE, 46), W / 2, 1010, alpha=prog(t, 0.6, 1.0))
    return b, dict(zoom=1.0 + 0.04 * t / d)

def sc_ruler(t, d, p, fi):
    b = bg('dark'); title_top(b, p['title'], t)
    x0, inch = 280, 115; y = 640
    dr = ImageDraw.Draw(b)
    pr = eo(prog(t, 0.1, 0.6))
    dr.rectangle((x0 - 40, y, x0 + 12 * inch + 40, y + 130), fill=(235, 200, 40))
    for k in range(0, 12 * 8 + 1):
        xx = x0 + k * inch / 8; hh = 70 if k % 8 == 0 else (45 if k % 4 == 0 else 25)
        dr.line((xx, y, xx, y + hh), fill=INK, width=4 if k % 8 == 0 else 2)
        if k % 8 == 0: dr.text((xx - 10, y + 76), str(k // 8), font=F('anton', 40), fill=INK)
    ps = eo(prog(t, 0.5, 1.4)); L = 11 * inch * ps
    sand = cached('sandwich', _sandwich)
    if L > 10: paste(b, sand.resize((int(L), sand.height)), x0, y - 90, anchor='l')
    pg = prog(t, 1.6, 2.0)
    if pg > 0:
        gx0, gx1 = x0 + 11 * inch, x0 + 12 * inch
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).rectangle((gx0, y - 180, gx1, y + 130), fill=(214, 32, 39, int(110 * pg)), outline=RED, width=6)
        b.alpha_composite(ov)
        paste(b, pill('1 INCH MISSING', RED, WHITE, 50), (gx0 + gx1) / 2 - 140, 960, alpha=clamp(pg * 2), scale=0.8 + 0.2 * back(pg))
    paste(b, pill('JANUARY 2013  /  AUSTRALIA', YEL, INK, 40), 500, 300, alpha=prog(t, 0.6, 1.0))
    return b, dict(zoom=1.0 + 0.04 * t / d)

def _sandwich():
    w, h = 1300, 170; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 70, w, 160), 45, fill=(196, 140, 70))
    d.rounded_rectangle((10, 56, w - 10, 86), 14, fill=(90, 170, 60))
    d.rounded_rectangle((14, 44, w - 14, 70), 12, fill=(220, 60, 50))
    d.rounded_rectangle((8, 30, w - 8, 56), 12, fill=(250, 200, 60))
    d.rounded_rectangle((0, 0, w, 44), 40, fill=(210, 150, 80))
    for k in range(20): d.ellipse((40 + k * 62, 10, 50 + k * 62, 18), fill=(240, 220, 170))
    return im

def sc_article(t, d, p, fi):
    b = light_bg()
    cw, ch = 1440, 860
    card = Image.new('RGBA', (cw, ch), (255, 255, 255, 255)); dc = ImageDraw.Draw(card)
    dc.rectangle((0, 0, cw, 64), fill=(232, 232, 236))
    for k, c in enumerate([(240, 90, 80), (240, 190, 60), (90, 200, 90)]): dc.ellipse((24 + k * 34, 22, 44 + k * 34, 42), fill=c)
    dc.rounded_rectangle((150, 14, cw - 40, 50), 18, fill=WHITE)
    dc.text((176, 18), 'https://news.example/' + p['site'].lower().replace(' ', '-'), font=F('interm', 24), fill=(120, 120, 125))
    fm = F('old', 60); dc.text((cw / 2 - fm.getlength(p['site']) / 2, 92), p['site'], font=fm, fill=INK)
    dc.line((60, 180, cw - 60, 180), fill=(200, 200, 200), width=2)
    hl_words = set(p.get('hl', '').replace('"', '').split())
    hf = F('pop', 62); lines = wrap_words(p['head'].split(), 'pop', 62, cw - 160)
    y = 215
    for ln in lines:
        dc.text((80, y), ' '.join(ln), font=hf, fill=INK); y += 80
    dc.text((80, y + 10), p['date'] + '  ·  5 min read', font=F('interm', 28), fill=(130, 130, 135)); y += 80
    bf = F('interm', 40); bl = wrap_words(p['body'].split(), 'interm', 40, cw - 160)
    ph = eo(prog(t, 1.0, 1.8))
    boxes = []; yy = y
    for ln in bl:
        x = 80
        for w_ in ln:
            ww = bf.getlength(w_)
            if w_.strip('".,') in hl_words or w_.replace('"', '').strip('.,') in hl_words: boxes.append((x - 4, yy - 2, x + ww + 4, yy + 50))
            x += ww + bf.getlength(' ')
        yy += 60
    tot = sum(bx[2] - bx[0] for bx in boxes) or 1; acc = 0
    for bx in boxes:
        wd = bx[2] - bx[0]; fr = clamp((ph * tot - acc) / wd); acc += wd
        if fr > 0: dc.rectangle((bx[0], bx[1], bx[0] + wd * fr, bx[3]), fill=(255, 226, 60))
    for ln in bl:
        dc.text((80, y), ' '.join(ln), font=bf, fill=(50, 50, 55)); y += 60
    for k in range(4):
        dc.rectangle((80, y + 30 + k * 40, cw - 80 - (k * 97 % 300), y + 48 + k * 40), fill=(225, 225, 228))
    m = cached(('artm', cw, ch), lambda: _rmask(cw, ch, 24)); card.putalpha(m)
    full = Image.new('RGBA', (cw + 120, ch + 120), (0, 0, 0, 0)); full.alpha_composite(cached(('rcsh', cw, ch, 24), lambda: _rshadow(cw, ch, 24)))
    full.alpha_composite(card, (60, 50))
    pp = eo(prog(t, 0, 0.45)); z = 1.0 + 0.12 * eio(prog(t, 0.6, d))
    paste(b, full, W / 2, H / 2 + 40 + 60 * (1 - pp), alpha=pp, scale=0.92 * z)
    return b, dict(zoom=1.0, grain=4, light=True)

def sc_tags_burst(t, d, p, fi):
    b = bg('dark'); title_top(b, p['title'], t)
    rng = random.Random(8); items = p['items']; vd = p.get('_vd', d)
    pos = [(560, 380), (1360, 380), (420, 600), (960, 560), (1500, 600), (700, 820), (1240, 820)]
    for i, it in enumerate(items):
        t0 = 0.2 + i * min(0.45, vd * 0.8 / len(items)); pi = prog(t, t0, t0 + 0.3)
        last = i == len(items) - 1
        pl = pill(it, RED if last else (YEL if i % 2 == 0 else WHITE), WHITE if last else INK, 64 if last else 54)
        x, y = pos[i % len(pos)]
        paste(b, pl, x, y, alpha=clamp(pi * 3), scale=(0.6 + 0.4 * back(pi)) * (1.15 if last else 1), rot=rng.uniform(-6, 6))
    return b, dict(zoom=1.0 + 0.04 * t / d)

def sc_versus3(t, d, p, fi):
    b = light_bg(); ul_title(b, p['title'], t, y=110, ul_words=p['title'].split()[-1:])
    dr = ImageDraw.Draw(b); vd = p.get('_vd', d)
    for i, it in enumerate(p['items']):
        cx = W / 2 + (i - 1) * 520; t0 = 0.4 + i * vd * 0.2; pi = eo(prog(t, t0, t0 + 0.4))
        bx = box_img(it, 420, 300, WHITE, INK, 64)
        paste(b, bx, cx, 560 + 40 * (1 - pi), alpha=pi)
        ay = 820 - 40 * eo(prog(t, t0 + 0.3, t0 + 0.8))
        if pi > 0.3:
            dr.polygon([(cx, ay - 50), (cx - 50, ay + 10), (cx + 50, ay + 10)], fill=(0, 150, 70))
            dr.rectangle((cx - 18, ay + 10, cx + 18, ay + 70), fill=(0, 150, 70))
            paste(b, text_img('GROWING', 'pop', 40, (0, 130, 60), shadow=False), cx, ay + 110, alpha=pi)
    return b, dict(zoom=1.0 + 0.03 * t / d, grain=4, light=True)

def sc_comment(t, d, p, fi):
    b = light_bg()
    cw, ch = 1300, 420
    pp = eo(prog(t, 0, 0.4))
    card = Image.new('RGBA', (cw, ch), (255, 255, 255, 255)); dc = ImageDraw.Draw(card)
    dc.ellipse((50, 50, 150, 150), fill=RED); dc.text((86, 70), 'Y', font=F('popx', 56), fill=WHITE)
    dc.text((180, 52), '@you', font=F('pop', 40), fill=INK); dc.text((310, 60), 'just now', font=F('interm', 30), fill=(140, 140, 145))
    q = p['q']; n = int(len(q) * prog(t, 0.5, 0.5 + min(2.0, d * 0.4)))
    for k, ln in enumerate(wrap_words(q[:n].split(), 'pops', 54, cw - 240)):
        dc.text((180, 120 + k * 70), ' '.join(ln), font=F('pops', 54), fill=INK)
    lk = prog(t, d * 0.6, d * 0.6 + 0.2)
    dc.text((180, 320), ('▲ ' if False else '') + f"LIKE  {int(1 + 2400 * eo(prog(t, d * 0.6, d * 0.95))):,}", font=F('pop', 36), fill=RED if lk > 0 else (130, 130, 135))
    dc.text((560, 320), 'REPLY', font=F('pop', 36), fill=(130, 130, 135))
    card.putalpha(cached(('cmm', cw, ch), lambda: _rmask(cw, ch, 30)))
    full = Image.new('RGBA', (cw + 120, ch + 120), (0, 0, 0, 0)); full.alpha_composite(cached(('rcsh', cw, ch, 30), lambda: _rshadow(cw, ch, 30))); full.alpha_composite(card, (60, 50))
    ul_title(b, 'TELL ME IN THE COMMENTS', t, y=200, ul_words=['COMMENTS'])
    paste(b, full, W / 2, H / 2 + 80 + 50 * (1 - pp), alpha=pp)
    return b, dict(zoom=1.0 + 0.03 * t / d, grain=4, light=True)

# upgraded memorial: real photo when we have one
_old_mem = R.sc_memorial
def sc_memorial(t, d, p, fi):
    if not p.get('img') or load_photo(p['img'], 380, 480) is None: return _old_mem(t, d, p, fi)
    b, opt = _old_mem(t, d, dict(p, img=None), fi)
    ph = load_photo(p['img'], 380, 480, grade=False)
    ph = ImageOps.grayscale(ph).convert('RGBA')
    paste(b, ph, W / 2 - 400, H / 2 + 0, alpha=eo(prog(t, 0, 0.8)))
    return b, opt

# stat with decimals / suffix and store icon
_old_icon = R.icon
def icon(kind, s, col):
    if kind != 'store': return _old_icon(kind, s, col)
    def mk():
        im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.polygon([(s * 0.1, s * 0.35), (s * 0.5, s * 0.08), (s * 0.9, s * 0.35)], fill=col)
        d.rectangle((s * 0.16, s * 0.35, s * 0.84, s * 0.95), fill=col)
        return im
    return cached(('icon', kind, s, col), mk)
R.icon = icon

def sc_stat(t, d, p, fi):
    if not p.get('dec') and not p.get('suffix'): return R.sc_stat(t, d, p, fi)
    b = bg('red'); pc = eo(prog(t, 0.2, min(d * 0.6, 2.6)))
    v = p['num'] * pc; txt = p.get('prefix', '') + f"{v:.{p.get('dec', 0)}f}" + p.get('suffix', '')
    ps = prog(t, 0.1, 0.4)
    paste(b, text_img(txt, 'anton', 260, YEL, stroke=3, sfill=(40, 20, 0)), W / 2, 450, scale=1.25 - 0.25 * back(ps), alpha=clamp(ps * 3))
    pl = eo(prog(t, 0.5, 0.9)); paste(b, text_img(p['label'], 'anton', 96, WHITE), W / 2, 660 + 30 * (1 - pl), alpha=pl)
    if p.get('sub'):
        pu = prog(t, 0.9, 1.2); paste(b, pill(p['sub'], RED, WHITE, 44), W / 2, 790, alpha=clamp(pu * 3), scale=0.8 + 0.2 * back(pu))
    return b, dict(zoom=1.0 + 0.03 * t / d)

for k, v in list(globals().items()):
    if k.startswith('sc_'): R.SCENES[k[3:]] = v

# ---- upgraded frame pipeline: documentary drift + whip-in transition + softer look on light scenes
def render_frame(beat, t, d, fi):
    img, opt = R.SCENES[beat['v']](t, d, beat, fi)
    z = opt.get('zoom', 1.0)
    if beat['v'] not in ('chapter',): z *= 1.0 + 0.025 * (1 - eo(prog(t, 0, 0.3)))
    sh = opt.get('shake', (0, 0))
    drift = (math.sin(t * 0.9 + fi * 0.0) * 5 + math.sin(t * 2.3) * 1.5, math.cos(t * 0.7) * 4)
    sh = (sh[0] + drift[0], sh[1] + drift[1])
    if opt.get('light'):
        global_v = R.VIG
        R.VIG = LIGHTVIG
        out = R.post(img, fi, zoom=max(z, 1.02), grain=opt.get('grain', 4), shake=sh, flash=opt.get('flash', 0), tint=opt.get('tint'))
        R.VIG = global_v
    else:
        out = R.post(img, fi, zoom=max(z, 1.02), grain=opt.get('grain', 8.0), shake=sh, flash=opt.get('flash', 0), tint=opt.get('tint'))
    # whip-in: first 5 frames slide in with horizontal motion blur
    k = int(round(t * FPS))
    if k < 5 and beat['v'] not in ('cold_open',):
        s = (1 - k / 5) ** 2
        off = int(260 * s)
        a = out.astype(np.float32); acc = np.zeros_like(a)
        taps = 7
        for j in range(taps):
            acc += np.roll(a, off - int(j * 60 * s), axis=1)
        out = (acc / taps).astype(np.uint8)
    return out

LIGHTVIG = (1 - (1 - R.VIG) * 0.35).astype(np.float32)
R.render_frame = render_frame

_old_mw = R.SCENES['map_world']
def sc_map_world2(t, d, p, fi):
    b, opt = _old_mw(t, d, p, fi)
    if p.get('pin'):
        x, y = world_proj(*p['pin']); dr = ImageDraw.Draw(b)
        if t > 0.8:
            for k in range(3):
                rr = ((t * 1.2 + k / 3) % 1) * 110
                dr.ellipse((x - rr, y - rr, x + rr, y + rr), outline=(255, 230, 120, int(255 * (1 - rr / 110))), width=5)
            dr.ellipse((x - 16, y - 16, x + 16, y + 16), fill=YEL, outline=(20, 20, 20), width=4)
    return b, opt
R.SCENES['map_world'] = sc_map_world2
