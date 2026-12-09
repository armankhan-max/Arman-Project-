# Steve Talks Food style thumbnail: dark grid + glow, one big lowercase word, tags, red arrow, 3D-lit props
import sys, os, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.ndimage import distance_transform_edt, gaussian_filter
S = os.environ['SCR'] + '/'
W, H = 1920, 1080
rng = np.random.default_rng(7)
L = np.array([-0.45, -0.55, 0.70]); L /= np.linalg.norm(L)      # key light from upper-left-front
V = np.array([0, 0, 1.0]); Hh = (L + V) / np.linalg.norm(L + V)
def font(n, s): return ImageFont.truetype(S + 'fonts/' + n, s)

def fbm(h, w, oct=5, base=8, seed=0):
    r = np.random.default_rng(seed); out = np.zeros((h, w))
    for o in range(oct):
        s = base * 2 ** o
        n = r.normal(0, 1, (int(h / max(1, h / s)) + 2, int(w / max(1, w / s)) + 2))
        n = np.array(Image.fromarray(n.astype(np.float32)).resize((w, h), Image.BICUBIC))
        out += n / 2 ** o
    return out / 2

def light(nx, ny, nz, albedo, spec=0.4, shin=40, amb=0.35, rim=0.25, metal=None):
    n = np.stack([nx, ny, nz], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-6
    dif = np.clip(n @ L, 0, 1)[..., None]
    sp = np.clip(n @ Hh, 0, 1)[..., None] ** shin * spec
    rm = (1 - np.clip(n[..., 2:3], 0, 1)) ** 3 * rim
    if metal is not None:   # simple studio env: bright top, dark bottom, bright band
        ry = n[..., 1:2]
        env = 0.55 - 0.45 * ry + 0.6 * np.exp(-((ry + 0.35) / 0.12) ** 2)
        c = albedo * (0.25 + 0.75 * env) * (0.5 + 0.7 * dif) + sp * 255 + rm * 200
    else:
        c = albedo * (amb + (1 - amb) * dif) + sp * 255 + rm * 255
    return np.clip(c, 0, 255)

def normals_from_height(hm, strength):
    gy, gx = np.gradient(hm * strength)
    return -gx, -gy, np.ones_like(hm)

def drop(base, im, x, y, blur=26, off=24, op=0.55, contact=True):
    a = im.getchannel('A')
    sh = Image.new('RGBA', (im.width + 160, im.height + 160), (0, 0, 0, 0))
    blk = Image.new('RGBA', im.size, (0, 0, 0, 255)); blk.putalpha(a.point(lambda v: int(v * op)))
    sh.alpha_composite(blk, (80, 80 + off)); base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)), (x - 80, y - 80))
    if contact:   # tight contact shadow under the object's bottom edge
        bb = a.getbbox(); cs = Image.new('RGBA', base.size, (0, 0, 0, 0))
        ImageDraw.Draw(cs).ellipse((x + bb[0] + 20, y + bb[3] - 18, x + bb[2] - 20, y + bb[3] + 22), fill=(0, 0, 0, 150))
        base.alpha_composite(cs.filter(ImageFilter.GaussianBlur(12)))
    base.alpha_composite(im, (x, y))


# ---- Steve-style background: dark navy grid + glow behind products
yy, xx = np.mgrid[0:H, 0:W].astype(np.float64)
r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.62) / H) ** 2 * 1.6)
base = np.stack([18 + 0 * r, 16 + 0 * r, 34 + 0 * r], -1)
glow = np.clip(1 - r * 1.9, 0, 1) ** 1.6
base += glow[..., None] * np.array([150, 40, 70.])
grid = ((xx % 64 < 2) | (yy % 64 < 2)).astype(np.float64)
base += grid[..., None] * (14 + 30 * glow[..., None]) * np.array([0.8, 0.8, 1.2])
floor = np.clip((yy - H * 0.82) / (H * 0.18), 0, 1)
base = base * (1 - 0.35 * floor[..., None])
vig = 1 - np.clip((np.sqrt(((xx - W / 2) / W) ** 2 * 1.2 + ((yy - H / 2) / H) ** 2) - 0.35) / 0.5, 0, 1) ** 1.5 * 0.7
base *= vig[..., None]
bg = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert('RGBA')

def tag(text, rot):
    f = font('Poppins-SemiBold.ttf', 40); tw = int(f.getlength(text))
    im = Image.new('RGBA', (tw + 40, 64), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, tw + 39, 63), 8, fill=(40, 36, 46, 235), outline=(90, 84, 100, 255), width=2)
    d.text((20, 6), text, font=f, fill=(200, 196, 205))
    return im.rotate(rot, expand=True, resample=Image.BICUBIC)
for t_, x_, y_, r_ in [("arsenic?", 60, 300, 8), ("cyanide", 1640, 280, -7), ("banned", 1150, 930, 6), ("1 chip", 90, 900, -6)]:
    bg.alpha_composite(tag(t_, r_), (x_, y_))


P = S + 'img/'
def ld(n, h):
    im = Image.open(P + f'prop_{n}.png').convert('RGBA'); return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
jl = ld('jelly', 300); px = ld('pixy', 520).rotate(-8, expand=True, resample=Image.BICUBIC); ic = ld('bluebell', 470)
hb = ld('humbug', 330); cf = ld('onechip', 680).rotate(-7, expand=True, resample=Image.BICUBIC)
drop(bg, px, 1300, 300, op=0.7, contact=False)
drop(bg, jl, 180, 430, op=0.7)
drop(bg, ic, 1380, 520, op=0.75)
drop(bg, cf, 700, 280, op=0.85)
drop(bg, hb, 330, 700, op=0.75, contact=False)
d = ImageDraw.Draw(bg)
f = font('Poppins-ExtraBold.ttf', 230); word = 'lethal.'
tw = f.getlength(word); tx = W / 2 - tw / 2; ty = -20
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((tx, ty + 12), word, font=f, fill=(0, 0, 0, 220))
bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
d.text((tx, ty), word, font=f, fill=(250, 250, 250), stroke_width=3, stroke_fill=(20, 20, 30))
pts = [(1330, 330), (1260, 380), (1190, 440), (1120, 500)]
d.line(pts, fill=(235, 30, 40), width=22, joint='curve')
ex, ey = pts[-1]; ang = math.atan2(ey - pts[-2][1], ex - pts[-2][0])
hd = [(ex + 44 * math.cos(ang), ey + 44 * math.sin(ang)), (ex + 42 * math.cos(ang + 2.4), ey + 42 * math.sin(ang + 2.4)), (ex + 42 * math.cos(ang - 2.4), ey + 42 * math.sin(ang - 2.4))]
d.polygon(hd, fill=(235, 30, 40))
bg.convert('RGB').save(sys.argv[1], quality=95)
