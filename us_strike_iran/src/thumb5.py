import os, sys, math, numpy as np, cv2
S = os.environ['VIDEO_WORK']
from PIL import Image, ImageDraw, ImageFont, ImageFilter
im = cv2.imread(f'{S}/assets/sat/eox_iran.png'); h, w = im.shape[:2]
# lon/lat -> pixel (Web Mercator, z7)
def px(lat, lon, z=7):
    n = 2 ** z * 256; x = (lon + 180) / 360 * n
    y = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n
    return x, y
bx0, by0 = px(40, 44); nx, ny = px(33.72, 51.73); nx -= bx0; ny -= by0
# crop so Natanz sits upper-right
W, H = 1920, 1080; sc = 1.9
cw, ch = W / sc, H / sc
x0 = nx - 0.66 * cw; y0 = ny - 0.36 * ch
M = np.float32([[sc, 0, -x0 * sc], [0, sc, -y0 * sc]])
im = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
f = im.astype(np.float32) / 255
g = f.mean(2, keepdims=True)
f = np.repeat(g, 3, 2) ** 2.0 * np.array([1.25, 0.95, 0.7]) * 0.5      # night, blue (BGR)
# sea darker
f *= 0.9
xs = np.linspace(0, 1, W)[None, :, None]; ys = np.linspace(0, 1, H)[:, None, None]
f *= np.clip(1 - 0.75 * (((xs - 0.55) ** 2 + (ys - 0.4) ** 2) * 1.6), 0.18, 1)
f *= np.clip(0.55 + 0.45 * (1 - ys), 0.4, 1) if False else 1
# glow + plume
gx, gy = nx and (nx - x0) * sc, (ny - y0) * sc
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
glow = np.exp(-(((xx - gx) ** 2 + (yy - gy) ** 2) / (2 * 22 ** 2)))
glow2 = np.exp(-(((xx - gx) ** 2 + (yy - gy) ** 2) / (2 * 90 ** 2)))
plume = np.zeros((H, W), np.float32)
rng = np.random.default_rng(3)
for k in range(46):
    t = np.linspace(0, 1, 60); a = rng.uniform(-0.5, 0.35)
    xsx = gx + t * rng.uniform(380, 780); ysy = gy + a * t * 300 - np.sin(t * 3 + k) * 40 * t + t ** 2 * rng.uniform(-40, 160)
    pts = np.stack([xsx, ysy], 1).astype(np.int32)
    cv2.polylines(plume, [pts], False, float(rng.uniform(0.25, 0.7)), int(rng.uniform(5, 18)), cv2.LINE_AA)
plume = cv2.GaussianBlur(plume, (0, 0), 14) * 1.5
fade = np.exp(-np.clip(xx - gx, 0, None) / 650)
plume *= fade
col = np.array([0.12, 0.45, 1.0], np.float32)          # BGR orange
f += plume[..., None] * col * 0.75 + glow2[..., None] * col * 0.55 + glow[..., None] * np.array([0.6, 0.9, 1.0]) * 1.2
img = Image.fromarray((np.clip(f, 0, 1) * 255).astype(np.uint8)[:, :, ::-1]).convert('RGB')
def font(sz):
    ft = ImageFont.truetype(f'{S}/fonts/Oswald.ttf', sz)
    try: ft.set_variation_by_name('Medium')
    except Exception: pass
    return ft
F = font(165); RED = (227, 24, 44)
lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((106, 535), 'IRAN PREPARES', font=F, fill=(0, 0, 0, 220))
lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
d.text((100, 525), 'IRAN PREPARES', font=F, fill=(255, 255, 255, 255))
tw = d.textlength('FOR RADIATION', font=F)
bx = (100, 745, 100 + tw + 70, 745 + 195)
d.rectangle(bx, fill=RED + (255,)); d.text((bx[0] + 35, bx[1] - 30), 'FOR RADIATION', font=F, fill=(255, 255, 255, 255))
# arrow to the glow
ang = math.atan2(-1, -1.6)
ax1, ay1 = gx + 55 * math.cos(ang + math.pi) * -1 + 0, gy + 55 * 0.0
ax1, ay1 = gx + 60, gy + 50
ax0, ay0 = ax1 + 330, ay1 + 200
ang = math.atan2(ay1 - ay0, ax1 - ax0)
d.line((ax0, ay0, ax1, ay1), fill=RED + (255,), width=16)
L = 70; p = [(ax1 + 18 * math.cos(ang), ay1 + 18 * math.sin(ang)), (ax1 - L * math.cos(ang - 0.45), ay1 - L * math.sin(ang - 0.45)), (ax1 - L * math.cos(ang + 0.45), ay1 - L * math.sin(ang + 0.45))]
d.polygon(p, fill=RED + (255,))
img = Image.alpha_composite(img.convert('RGBA'), lay).convert('RGB')
img.resize((1280, 720), Image.LANCZOS).save(sys.argv[1], quality=94)
