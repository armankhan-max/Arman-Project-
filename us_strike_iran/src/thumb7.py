"""Iran map + circular photo callout + 'DESTROYED' thumbnail.
usage: python3 thumb7.py OUT.jpg [PHOTO.jpg]   (PHOTO = your own / licensed image shown in the circle)"""
import os, sys, math, numpy as np, cv2, shapefile
S = os.environ['VIDEO_WORK']
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, sc = 1920, 1080, 0.9
def px(lat, lon, z=7):
    n = 2 ** z * 256; x = (lon + 180) / 360 * n
    y = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n
    return x, y
bx0, by0 = px(42, 38)
cx_, cy_ = px(32.2, 54.5); cx_ -= bx0; cy_ -= by0
x0 = cx_ - W / 2 / sc; y0 = cy_ - H / 2 / sc
def P(lat, lon):
    x, y = px(lat, lon); return ((x - bx0 - x0) * sc, (y - by0 - y0) * sc)
im = cv2.imread(f'{S}/assets/sat/eox_mideast.png')
im = cv2.warpAffine(im, np.float32([[sc, 0, -x0 * sc], [0, sc, -y0 * sc]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
f = im.astype(np.float32) / 255; g = f.mean(2, keepdims=True)
f = np.repeat(g, 3, 2) ** 2.0 * np.array([1.25, 0.95, 0.7]) * 0.45
img = Image.fromarray((np.clip(f, 0, 1) * 255).astype(np.uint8)[:, :, ::-1]).convert('RGBA')
lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
sf = shapefile.Reader(f'{S}/assets/geo/ne_50m_admin_0_countries/ne_50m_admin_0_countries', encoding='latin1')
for sr in sf.shapeRecords():
    if sr.record['ADM0_A3'] != 'IRN': continue
    pts = sr.shape.points; parts = list(sr.shape.parts) + [len(pts)]
    for a, b in zip(parts[:-1], parts[1:]):
        poly = [P(lat, lon) for lon, lat in pts[a:b]]
        d.polygon(poly, fill=(242, 120, 40, 70)); d.line(poly + [poly[0]], fill=(255, 150, 50, 255), width=5)
img = Image.alpha_composite(img, lay)
arr = np.asarray(img.convert('RGB')).astype(np.float32) / 255
yy, xx = np.mgrid[0:H, 0:W]; arr *= np.clip(1 - 0.6 * (((xx / W - 0.5) ** 2 + (yy / H - 0.5) ** 2) * 1.8), 0.3, 1)[..., None]
img = Image.fromarray((arr * 255).astype(np.uint8)).convert('RGBA')
lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
RED = (227, 24, 44, 255); WHITE = (255, 255, 255, 255)
tx, ty = P(30.0, 52.6)                      # Isfahan area (illustrative location)
ccx, ccy, R = 1440, 400, 320                  # big photo circle
# small target ring on the map + connector
d.line((tx, ty, ccx - R * 0.8, ccy + R * 0.55), fill=RED, width=10)
d.ellipse((tx - 34, ty - 34, tx + 34, ty + 34), outline=RED, width=10)
# photo circle
if len(sys.argv) > 2 and os.path.exists(sys.argv[2]):
    ph = Image.open(sys.argv[2]).convert('RGB'); s = max(2 * R / ph.width, 2 * R / ph.height)
    ph = ph.resize((int(ph.width * s), int(ph.height * s)), Image.LANCZOS)
    l = (ph.width - 2 * R) // 2; t = (ph.height - 2 * R) // 2; ph = ph.crop((l, t, l + 2 * R, t + 2 * R))
else:
    ph = Image.new('RGB', (2 * R, 2 * R), (25, 25, 30))
mask = Image.new('L', (2 * R, 2 * R), 0); ImageDraw.Draw(mask).ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=255)
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((ccx - R + 8, ccy - R + 12, ccx + R + 8, ccy + R + 12), fill=(0, 0, 0, 190))
lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
lay.paste(ph.convert('RGBA'), (ccx - R, ccy - R), mask)
d = ImageDraw.Draw(lay); d.ellipse((ccx - R, ccy - R, ccx + R, ccy + R), outline=RED, width=16)
# text
VAR = os.environ.get('TEXTVAR', 'Regular')
def font(sz):
    ft = ImageFont.truetype(f'{S}/fonts/Oswald.ttf', sz)
    try: ft.set_variation_by_name(VAR)
    except Exception: pass
    return ft
F = font(190)
s2 = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(s2).text((106, 66), 'AIRCRAFT', font=F, fill=(0, 0, 0, 220))
lay.alpha_composite(s2.filter(ImageFilter.GaussianBlur(10)))
d = ImageDraw.Draw(lay); d.text((100, 56), 'AIRCRAFT', font=F, fill=WHITE)
_m = ImageFont.truetype(f'{S}/fonts/Oswald.ttf', 190); _m.set_variation_by_name('Medium')
bw = d.textlength('DESTROYED', font=_m) + 70; tw = d.textlength('DESTROYED', font=F)
bx = (100, 285, 100 + bw, 485)
d.rectangle(bx, fill=RED); d.text((bx[0] + (bw - tw) / 2, bx[1] - 32), 'DESTROYED', font=F, fill=WHITE)
img = Image.alpha_composite(img, lay).convert('RGB')
img.resize((1280, 720), Image.LANCZOS).save(sys.argv[1], quality=94)
