"""Split-screen thumbnail: Iran map (left) + slanted satellite-photo panel (right), text bottom-left.
usage: python3 thumb9.py OUT.jpg PHOTO.jpg [TOP] [BOTTOM] [PIN_LAT PIN_LON PIN_LABEL]"""
import os, sys, math, numpy as np, cv2, shapefile
S = os.environ['VIDEO_WORK']
from PIL import Image, ImageDraw, ImageFont, ImageFilter
out, photo = sys.argv[1], sys.argv[2]
TOP = sys.argv[3] if len(sys.argv) > 3 else 'NUCLEAR'; BOT = sys.argv[4] if len(sys.argv) > 4 else 'DESTROYED'
plat, plon, plab = (float(sys.argv[5]), float(sys.argv[6]), sys.argv[7]) if len(sys.argv) > 7 else (32.65, 51.67, 'ISFAHAN')
W, H, sc = 1920, 1080, 0.6
def px(lat, lon, z=7):
    n = 2 ** z * 256; x = (lon + 180) / 360 * n
    y = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n
    return x, y
bx0, by0 = px(42, 38)
cx_, cy_ = px(31.0, 54.0); cx_ -= bx0; cy_ -= by0
x0 = cx_ - 0.25 * W / sc; y0 = cy_ - 0.5 * H / sc
def P(lat, lon):
    x, y = px(lat, lon); return ((x - bx0 - x0) * sc, (y - by0 - y0) * sc)
im = cv2.imread(f'{S}/assets/sat/eox_mideast.png')
im = cv2.warpAffine(im, np.float32([[sc, 0, -x0 * sc], [0, sc, -y0 * sc]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
f = im.astype(np.float32) / 255; g = f.mean(2, keepdims=True)
f = np.repeat(g, 3, 2) ** 1.9 * np.array([1.2, 0.95, 0.75]) * 0.42
img = Image.fromarray((np.clip(f, 0, 1) * 255).astype(np.uint8)[:, :, ::-1]).convert('RGBA')
lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
sfh = shapefile.Reader(f'{S}/assets/geo/ne_50m_admin_0_countries/ne_50m_admin_0_countries', encoding='latin1')
for sr in sfh.shapeRecords():
    if sr.record['ADM0_A3'] != 'IRN': continue
    pts = sr.shape.points; parts = list(sr.shape.parts) + [len(pts)]
    for a, b in zip(parts[:-1], parts[1:]):
        poly = [P(lat, lon) for lon, lat in pts[a:b]]
        d.polygon(poly, fill=(255, 140, 40, 85)); d.line(poly + [poly[0]], fill=(255, 170, 60, 255), width=5)
img = Image.alpha_composite(img, lay)
arr = np.asarray(img.convert('RGB')).astype(np.float32) / 255
yy, xx = np.mgrid[0:H, 0:W]; arr *= np.clip(1 - 0.6 * (((xx / W - 0.35) ** 2 + (yy / H - 0.5) ** 2) * 1.6), 0.25, 1)[..., None]
img = Image.fromarray((arr * 255).astype(np.uint8)).convert('RGBA')
# slanted photo panel
poly = [(1010, 0), (W, 0), (W, H), (820, H)]
ph = Image.open(photo).convert('RGB'); s = max(1150 / ph.width, H / ph.height)
ph = ph.resize((int(ph.width * s), int(ph.height * s)), Image.LANCZOS)
ph = ph.crop((max(0, ph.width - 1150) // 2, 0, max(0, ph.width - 1150) // 2 + 1150, H))
pa = np.asarray(ph).astype(np.float32) / 255; pa = 0.5 + (pa - 0.5) * 1.12
ph = Image.fromarray((np.clip(pa, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
mask = Image.new('L', (W, H), 0); ImageDraw.Draw(mask).polygon(poly, fill=255)
canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0)); canvas.paste(ph, (W - 1150, 0))
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).polygon([(x - 14, y) for x, y in poly], fill=(0, 0, 0, 200))
img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
img.paste(canvas, (0, 0), mask)
d = ImageDraw.Draw(img)
d.line([(1010, 0), (820, H)], fill=(255, 255, 255, 255), width=12)
# pin + label on the map
tx, ty = P(plat, plon)
d.ellipse((tx - 30, ty - 30, tx + 30, ty + 30), outline=(227, 24, 44, 255), width=10)
d.ellipse((tx - 8, ty - 8, tx + 8, ty + 8), fill=(227, 24, 44, 255))
fm = ImageFont.truetype(f'{S}/fonts/RobotoMono.ttf', 34); 
try: fm.set_variation_by_name('Bold')
except Exception: pass
d.rectangle((tx + 40, ty - 24, tx + 40 + d.textlength(plab, font=fm) + 24, ty + 22), fill=(0, 0, 0, 200)); d.text((tx + 52, ty - 20), plab, font=fm, fill=(255, 255, 255, 255))
# text bottom-left
def font(sz):
    ft = ImageFont.truetype(f'{S}/fonts/Oswald.ttf', sz)
    try: ft.set_variation_by_name('Regular')
    except Exception: pass
    return ft
F = font(200)
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((66, 566), TOP, font=F, fill=(0, 0, 0, 230))
img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
d = ImageDraw.Draw(img); d.text((60, 556), TOP, font=F, fill=(255, 255, 255, 255))
tw = d.textlength(BOT, font=F); bx = (60, 800, 60 + tw + 70, 1010)
d.rectangle(bx, fill=(227, 24, 44, 255)); d.text((bx[0] + 35, bx[1] - 32), BOT, font=F, fill=(255, 255, 255, 255))
img.convert('RGB').resize((1280, 720), Image.LANCZOS).save(out, quality=94)
