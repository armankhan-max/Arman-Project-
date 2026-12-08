# Mr. Company style thumbnail
import sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
S = '/tmp/claude-0/s/564541579254/scratchpad/v2/'
W, H = 1920, 1080
def font(n, s): return ImageFont.truetype(S + 'fonts/' + n, s)
# background: soft light grey radial
y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
r = np.sqrt((x - 0.5) ** 2 + (y - 0.55) ** 2 * 1.3)
v = 250 - 52 * np.clip(r, 0, 1) ** 1.3
bg = Image.fromarray(np.clip(np.stack([v, v, v + 1], -1), 0, 255).astype(np.uint8)).convert('RGBA')

def shade_h(w, h, base, hi=1.25, lo=0.62):
    xx = np.linspace(0, 1, w)
    s = lo + (hi - lo) * np.exp(-((xx - 0.32) / 0.28) ** 2) + 0.15 * np.exp(-((xx - 0.85) / 0.06) ** 2)
    a = np.ones((h, w, 3)) * np.array(base)[None, None, :] * s[None, :, None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def cup():
    w, h = 470, 760; im = Image.new('RGBA', (w + 40, h + 260), (0, 0, 0, 0))
    body = Image.new('RGBA', (w, h)); m = Image.new('L', (w, h), 0)
    ImageDraw.Draw(m).polygon([(0, 0), (w, 0), (w - 60, h), (60, h)], fill=255)
    wb = shade_h(w, h, (246, 246, 244)).convert('RGBA')
    band = shade_h(w, h, (0, 140, 75)).convert('RGBA'); bm = Image.new('L', (w, h), 0)
    ImageDraw.Draw(bm).polygon([(0, 260), (w, 150), (w, 430), (0, 540)], fill=255)
    wb.paste(band, (0, 0), bm)
    yb = shade_h(w, h, (255, 196, 20)).convert('RGBA'); ym = Image.new('L', (w, h), 0)
    ImageDraw.Draw(ym).polygon([(0, 540), (w, 430), (w, 480), (0, 590)], fill=255)
    wb.paste(yb, (0, 0), ym)
    body.paste(wb, (0, 0), m)
    im.alpha_composite(body, (20, 230))
    d = ImageDraw.Draw(im)
    # lid
    lid = shade_h(w + 40, 70, (235, 235, 238)).convert('RGBA'); lm = Image.new('L', (w + 40, 70), 0)
    ImageDraw.Draw(lm).rounded_rectangle((0, 0, w + 39, 69), 30, fill=255); im.paste(lid, (0, 175), lm)
    dome = shade_h(w - 40, 70, (225, 225, 230)).convert('RGBA'); dm = Image.new('L', (w - 40, 70), 0)
    ImageDraw.Draw(dm).ellipse((0, 0, w - 41, 140), fill=255); im.paste(dome, (40, 115), dm)
    # straw
    st = shade_h(46, 300, (240, 240, 240)).convert('RGBA'); im.alpha_composite(st.rotate(-12, expand=True), (w // 2 + 20, -20))
    f = font('Poppins-ExtraBold.ttf', 74); t = Image.new('RGBA', (w, 120), (0, 0, 0, 0))
    ImageDraw.Draw(t).text((w / 2 - f.getlength('FRESH') / 2, 10), 'FRESH', font=f, fill=(255, 255, 255))
    im.alpha_composite(t.rotate(5, expand=False), (20, 230 + 270))
    return im

def cookies():
    out = Image.new('RGBA', (520, 520), (0, 0, 0, 0)); rng = np.random.default_rng(4)
    for k, (cx, cy, rr) in enumerate([(260, 330, 185), (200, 230, 160), (320, 180, 150)][::-1]):
        c = Image.new('RGBA', (rr * 2 + 20, rr * 2 + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
        yy, xx = np.mgrid[0:rr * 2 + 20, 0:rr * 2 + 20]; dist = np.sqrt((xx - rr - 10) ** 2 + (yy - rr - 10) ** 2) / rr
        base = np.array([214, 160, 92]) * (1.1 - 0.35 * dist[..., None] ** 2) + rng.normal(0, 8, (rr * 2 + 20, rr * 2 + 20, 1))
        a = np.clip(base, 0, 255).astype(np.uint8); al = (dist < 1).astype(np.uint8) * 255
        c = Image.fromarray(np.dstack([a, al]))
        d = ImageDraw.Draw(c)
        for j in range(14):
            ang = rng.uniform(0, 6.28); rd = rng.uniform(0, rr * 0.8); px, py = rr + 10 + math.cos(ang) * rd, rr + 10 + math.sin(ang) * rd
            s = rng.uniform(10, 20); d.ellipse((px - s, py - s * 0.8, px + s, py + s * 0.8), fill=(70, 40, 25))
        out.alpha_composite(c, (int(cx - rr - 10), int(cy - rr - 10)))
    return out

def crown():
    w, h = 420, 260; im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m)
    d.polygon([(10, 250), (10, 70), (100, 150), (210, 20), (320, 150), (410, 70), (410, 250)], fill=255)
    g = shade_h(w, h, (238, 182, 40), hi=1.3, lo=0.7).convert('RGBA'); im.paste(g, (0, 0), m)
    dd = ImageDraw.Draw(im)
    dd.rectangle((10, 195, 410, 250), fill=(200, 140, 20))
    for cx, col in [(100, (210, 30, 40)), (210, (30, 90, 200)), (320, (210, 30, 40))]: dd.ellipse((cx - 22, 200, cx + 22, 244), fill=col)
    for cx, cy in [(10, 70), (210, 20), (410, 70)]: dd.ellipse((cx - 18, cy - 18, cx + 18, cy + 18), fill=(250, 215, 90))
    return im

def drop(base, im, x, y, blur=28, off=26, op=120):
    sh = Image.new('RGBA', (im.width + 160, im.height + 160), (0, 0, 0, 0))
    a = im.getchannel('A').point(lambda v: op if v > 20 else 0)
    blk = Image.new('RGBA', im.size, (0, 0, 0, 255)); blk.putalpha(a); sh.alpha_composite(blk, (80, 80 + off))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)), (x - 80, y - 80))
    base.alpha_composite(im, (x, y))

sand = Image.open(S + 'img/cut0.png'); sand = sand.resize((1100, int(sand.height * 1100 / sand.width)), Image.LANCZOS)
c = cup().resize((int(510 * 0.8), int(1020 * 0.8)), Image.LANCZOS)
ck = cookies()
drop(bg, c, 150, 250)
drop(bg, ck, 1390, 470)
drop(bg, sand, 410, 560)
cr = crown().rotate(-8, expand=True, resample=Image.BICUBIC)
drop(bg, cr, 830, 390, blur=16, off=14)
# title
d = ImageDraw.Draw(bg)
words = [("it's", False), ("not", False), ("Fresh", True)]
f = font('Poppins-Bold.ttf', 150); sp = f.getlength(' ')
tw = sum(f.getlength(w) for w, _ in words) + sp * 2; x = W / 2 - tw / 2; yy = 40
for w, ul in words:
    d.text((x, yy), w, font=f, fill=(20, 20, 22))
    if ul: d.rounded_rectangle((x, yy + 190, x + f.getlength(w), yy + 204), 6, fill=(220, 30, 40))
    x += f.getlength(w) + sp
bg.convert('RGB').save(sys.argv[1], quality=94)
