# Code-rendered 3D-lit props (no AI): pixy straws, humbugs, jelly cups, coffin box
import math, numpy as np, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.ndimage import distance_transform_edt, gaussian_filter
S = '/tmp/claude-0/s/564541579254/scratchpad/v3/'
L = np.array([-0.45, -0.55, 0.70]); L /= np.linalg.norm(L)
V = np.array([0, 0, 1.0]); Hh = (L + V) / np.linalg.norm(L + V)
def font(n, s): return ImageFont.truetype(S + 'fonts/' + n, s)

def light(nx, ny, nz, albedo, spec=0.4, shin=40, amb=0.35, rim=0.25):
    n = np.stack([nx, ny, nz], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-6
    dif = np.clip(n @ L, 0, 1)[..., None]
    sp = np.clip(n @ Hh, 0, 1)[..., None] ** shin * spec
    rm = (1 - np.clip(n[..., 2:3], 0, 1)) ** 3 * rim
    return np.clip(albedo * (amb + (1 - amb) * dif) + sp * 255 + rm * 255, 0, 255)

def rgba(c, m): return Image.fromarray(np.dstack([c, np.clip(m, 0, 1) * 255]).astype(np.uint8), 'RGBA')

def drop(im, blur=18, off=(14, 22), a=150):
    out = Image.new('RGBA', (im.width + 120, im.height + 120), (0, 0, 0, 0))
    sh = Image.new('RGBA', out.size, (0, 0, 0, 0)); al = im.getchannel('A').point(lambda v: v * a // 255)
    sh.paste((0, 0, 0, 255), (60 + off[0], 60 + off[1]), al)
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur))); out.alpha_composite(im, (60, 60)); return out

# ---------- pixy straw (paper tube with diagonal stripes, crimped ends)
def straw(col1, col2, w=80, h=760, seed=0):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float64)
    end = np.clip(np.minimum(yy, h - yy) / 40, 0, 1)
    rad = (0.55 + 0.45 * end) * w / 2
    u = (xx - w / 2) / rad; m = (np.abs(u) <= 1).astype(float)
    uc = np.clip(u, -1, 1); nz = np.sqrt(1 - uc ** 2)
    th = np.arcsin(uc)
    stripe = ((yy / 46 + th / math.pi * 1.2) % 1) < 0.5
    alb = np.where(stripe[..., None], np.array(col1, float), np.array(col2, float))
    crimp = (end < 1) * (np.sin(xx * 0.9) * 0.4)
    c = light(uc + crimp, np.full_like(uc, -0.05), nz, alb, spec=0.35, shin=25, amb=0.42, rim=0.2)
    # paper fibre noise
    c = np.clip(c + np.random.default_rng(seed).normal(0, 4, c.shape), 0, 255)
    return rgba(c, m)

def pixy():
    cv = Image.new('RGBA', (900, 900), (0, 0, 0, 0))
    for k, (c1, c2, rot, dx) in enumerate([((240, 60, 140), (250, 240, 245), 18, -150), ((40, 150, 240), (250, 245, 240), -4, 0), ((150, 70, 220), (255, 230, 80), -24, 150)]):
        s = straw(c1, c2, seed=k).rotate(rot, Image.BICUBIC, expand=True)
        cv.alpha_composite(s, (450 + dx - s.width // 2, 450 - s.height // 2))
    return drop(cv.crop(cv.getbbox()))

# ---------- humbug (glossy striped pillow sweet)
def humbug(w=260, h=200, seed=0, dark=(70, 38, 22), light_=(238, 226, 205)):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float64)
    ex = (xx - w / 2) / (w / 2); ey = (yy - h / 2) / (h / 2)
    r = np.sqrt(np.abs(ex) ** 2.6 + np.abs(ey) ** 2.6)          # pillow (superellipse)
    m = np.clip((1 - r) * 40, 0, 1)
    hz = np.sqrt(np.clip(1 - r ** 2, 0, 1))
    hm = gaussian_filter(hz, 3)
    gy, gx = np.gradient(hm * 60)
    ang = 0.5
    sv = ((xx * math.cos(ang) + yy * math.sin(ang)) / 26) % 1
    stripe = sv < 0.45
    alb = np.where(stripe[..., None], np.array(dark, float), np.array(light_, float))
    c = light(-gx, -gy, np.ones_like(hm), alb, spec=1.4, shin=70, amb=0.45, rim=0.3)
    # second soft highlight for boiled-sugar gloss
    hl = np.exp(-(((ex + 0.35) / 0.25) ** 2 + ((ey + 0.4) / 0.14) ** 2)) * 160
    c = np.clip(c + hl[..., None], 0, 255)
    return rgba(c, m)

def humbugs():
    cv = Image.new('RGBA', (1000, 700), (0, 0, 0, 0)); rng = np.random.default_rng(3)
    pos = [(250, 430, 12), (520, 470, -18), (770, 420, 25), (390, 260, -30), (650, 250, 8), (520, 360, 40)]
    for k, (x, y, r) in enumerate(pos):
        hb = drop(humbug(seed=k), 10, (6, 12), 170).rotate(r, Image.BICUBIC, expand=True)
        cv.alpha_composite(hb, (x - hb.width // 2, y - hb.height // 2))
    return cv.crop(cv.getbbox())

# ---------- jelly cup (translucent glossy cup with foil lid)
def jelly(col, w=230, h=220):
    hh = h + 70
    yy, xx = np.mgrid[0:hh, 0:w].astype(np.float64)
    y0 = 35
    t = np.clip((yy - y0) / h, 0, 1)
    rad = (w / 2) * (1 - 0.22 * t)
    u = (xx - w / 2) / rad
    body = (np.abs(u) <= 1) & (yy >= y0) & (yy <= y0 + h)
    bot = ((xx - w / 2) / (w / 2 * 0.78)) ** 2 + ((yy - (y0 + h)) / 16) ** 2 <= 1
    m = (body | bot).astype(float)
    uc = np.clip(u, -1, 1); nz = np.sqrt(1 - uc ** 2)
    alb = np.ones((hh, w, 3)) * np.array(col, float)
    alb *= (0.75 + 0.35 * nz[..., None])           # translucent glow in the middle
    ridges = (np.sin(xx / w * 40) * 0.08)
    c = light(uc + ridges, np.full_like(uc, 0.15), nz, alb, spec=1.3, shin=60, amb=0.6, rim=0.35)
    hl = np.exp(-((u + 0.5) / 0.08) ** 2) * 0.6 * (t < 0.9)
    c = np.clip(c + hl[..., None] * 255, 0, 255)
    im = rgba(c, m)
    # foil lid ellipse
    lw, lh = w + 10, 70
    ly, lx = np.mgrid[0:lh, 0:lw].astype(np.float64)
    ex = (lx - lw / 2) / (lw / 2); ey = (ly - lh / 2) / (lh / 2)
    lm = (ex ** 2 + ey ** 2 <= 1).astype(float)
    nzl = np.sqrt(np.clip(1 - ex ** 2 - ey ** 2, 0, 1)) + 1.5
    foil = np.ones((lh, lw, 3)) * np.array([236, 236, 240.])
    tex = np.random.default_rng(1).normal(0, 1, (lh, lw)); tex = gaussian_filter(tex, 2) * 2
    lc = light(ex * 0.3 + tex * 0.2, ey * 0.3 - 0.2, nzl, foil, spec=1.2, shin=20, amb=0.55)
    lid = rgba(lc, lm)
    dl = ImageDraw.Draw(lid); f = font('Poppins-ExtraBold.ttf', 26)
    dl.text((lw / 2 - f.getlength('JELLY') / 2, lh / 2 - 18), 'JELLY', font=f, fill=tuple(int(v * 0.8) for v in col))
    out = Image.new('RGBA', (lw, hh), (0, 0, 0, 0)); out.alpha_composite(im, (5, 0)); out.alpha_composite(lid, (0, 0))
    return out

def jellies():
    cv = Image.new('RGBA', (900, 600), (0, 0, 0, 0))
    for (col, x, y) in [((230, 40, 60), 230, 300), ((60, 190, 70), 660, 310), ((255, 140, 20), 445, 360)]:
        j = drop(jelly(col), 12, (8, 16), 160)
        cv.alpha_composite(j, (x - j.width // 2, y - j.height // 2))
    return cv.crop(cv.getbbox())

# ---------- coffin box (matte black, bevelled, red label)
def coffin(w=420, h=640):
    pts = [(w * 0.32, 0), (w * 0.68, 0), (w, h * 0.28), (w * 0.8, h), (w * 0.2, h), (0, h * 0.28)]
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).polygon(pts, fill=255)
    ma = np.asarray(m) > 0
    dist = distance_transform_edt(ma)
    hm = np.clip(dist / 28, 0, 1) ** 0.6
    hm = gaussian_filter(hm, 1.5)
    gy, gx = np.gradient(hm * 30)
    alb = np.ones((h, w, 3)) * np.array([196, 22, 34.])
    c = light(-gx, -gy, np.ones_like(hm), alb, spec=0.7, shin=30, amb=0.5, rim=0.1)
    im = rgba(c, ma.astype(float))
    d = ImageDraw.Draw(im)
    f = font('Poppins-ExtraBold.ttf', 74); f2 = font('Poppins-ExtraBold.ttf', 40)
    for txt, yy, ff, col in [('ONE', 0.30, f, (255, 255, 255)), ('CHIP', 0.43, f, (255, 255, 255)), ('CHALLENGE', 0.58, f2, (255, 225, 60))]:
        d.text((w / 2 - ff.getlength(txt) / 2 + 3, h * yy + 4), txt, font=ff, fill=(60, 0, 0))
        d.text((w / 2 - ff.getlength(txt) / 2, h * yy), txt, font=ff, fill=col)
    # skull-ish warning circle
    cx, cy = w / 2, h * 0.16
    d.ellipse((cx - 34, cy - 34, cx + 34, cy + 34), outline=(255, 255, 255), width=6)
    d.line((cx - 20, cy - 20, cx + 20, cy + 20), fill=(255, 255, 255), width=6); d.line((cx - 20, cy + 20, cx + 20, cy - 20), fill=(255, 255, 255), width=6)
    return drop(im)

if __name__ == '__main__':
    os.makedirs(S + 'img', exist_ok=True)
    pixy().save(S + 'img/prop_pixy.png'); humbugs().save(S + 'img/prop_humbug.png')
    jellies().save(S + 'img/prop_jelly.png'); coffin().save(S + 'img/prop_coffin.png'); coffin().save(S + 'img/prop_onechip.png')
    sheet = Image.new('RGBA', (1920, 700), (40, 36, 46, 255)); x = 0
    for n in ['pixy', 'humbug', 'jelly', 'coffin']:
        im = Image.open(S + f'img/prop_{n}.png'); im.thumbnail((470, 680)); sheet.alpha_composite(im, (x, 10)); x += 480
    sheet.convert('RGB').save(S + 'dl/props.jpg'); print('ok')

# ---------- ice cream: lit tub with two glossy scoops
def sphere(r, col, seed=0):
    s = 2 * r; yy, xx = np.mgrid[0:s, 0:s].astype(np.float64)
    ex = (xx - r) / r; ey = (yy - r) / r; rr = ex ** 2 + ey ** 2
    m = np.clip((1 - rr) * 30, 0, 1)
    nz = np.sqrt(np.clip(1 - rr, 0, 1))
    bump = gaussian_filter(np.random.default_rng(seed).normal(0, 1, (s, s)), 4) * 6
    gy, gx = np.gradient(bump)
    alb = np.ones((s, s, 3)) * np.array(col, float)
    c = light(ex + gx, ey + gy, nz, alb, spec=0.5, shin=25, amb=0.5, rim=0.25)
    # wavy bottom edge (scoop lip)
    ang = np.arctan2(ey, ex); edge = 0.92 + 0.05 * np.sin(ang * 14)
    m = m * (np.sqrt(rr) < edge)
    return rgba(c, m)

def icecream():
    w, h = 420, 330
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float64)
    t = yy / h; rad = (w / 2) * (1 - 0.18 * t); u = (xx - w / 2) / rad
    m = (np.abs(u) <= 1).astype(float); uc = np.clip(u, -1, 1); nz = np.sqrt(1 - uc ** 2)
    alb = np.ones((h, w, 3)) * np.array([245, 242, 236.])
    band = (yy > 90) & (yy < 230); alb[band] = [30, 70, 160]
    c = light(uc, np.full_like(uc, 0.05), nz, alb, spec=0.8, shin=50, amb=0.45, rim=0.2)
    tub = rgba(c, m); d = ImageDraw.Draw(tub); f = font('Poppins-ExtraBold.ttf', 64)
    d.text((w / 2 - f.getlength('ICE CREAM') / 2, 118), 'ICE CREAM', font=f, fill=(255, 255, 255))
    cv = Image.new('RGBA', (560, 680), (0, 0, 0, 0))
    for (r, col, x, y, sd) in [(150, (250, 236, 205), 200, 210, 1), (140, (130, 70, 40), 350, 230, 2), (135, (245, 170, 190), 270, 110, 3)]:
        sp = sphere(r, col, sd); cv.alpha_composite(sp, (x - r, y - r))
    cv.alpha_composite(tub, (70, 300))
    return drop(cv.crop(cv.getbbox()))

if __name__ == '__main__':
    icecream().save(S + 'img/prop_bluebell.png')
