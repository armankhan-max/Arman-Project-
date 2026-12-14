"""Thumbnail, 'big white line + red box + red arrow + red ellipse' style, on real Sentinel-2 imagery.
usage: python3 thumb2.py OUT.jpg"""
import os, sys, math, hashlib, numpy as np, cv2
S = os.environ['VIDEO_WORK']
sys.path.insert(0, f'{S}/tools/sf')
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import style
style.graded('pickaxe_2026', 'sat')
fn = f"{style.CACHE}/g_{hashlib.md5((f'{S}/assets/sat/pickaxe_2026.png' + 'sat' + 'v5').encode()).hexdigest()[:14]}.png"
im = cv2.imread(fn); H0, W0 = im.shape[:2]
cw = 1200; ch = 675; x0 = 212; y0 = 150
im = cv2.resize(im[y0:y0 + ch, x0:x0 + cw], (1920, 1080), interpolation=cv2.INTER_CUBIC)
f = im.astype(np.float32) / 255
g = f.mean(2, keepdims=True); f = g + (f - g) * 1.35            # punchier colour
f = 0.5 + (f - 0.5) * 1.3; f *= 1.2
f *= np.array([0.92, 1.0, 1.1])                                  # warm (BGR)
xs = np.linspace(0, 1, 1920)[None, :, None]; ys = np.linspace(0, 1, 1080)[:, None, None]
f *= np.clip(0.35 + 0.65 * (ys / 0.55), 0.35, 1) ** 1.0 * 0.0 + np.clip(0.30 + 0.70 * (ys - 0.0) / 0.6, 0.3, 1)   # dark top for text
f *= np.clip(1 - 0.55 * (((xs - 0.5) ** 2 + (ys - 0.5) ** 2) * 2.0), 0.35, 1)
img = Image.fromarray(np.clip(f * 255, 0, 255).astype(np.uint8)[:, :, ::-1]).convert('RGB')
def font(name, size, var=None):
    ft = ImageFont.truetype(f'{S}/fonts/{name}', size)
    if var:
        try: ft.set_variation_by_name(var)
        except Exception: pass
    return ft
RED = (227, 24, 44); WHITE = (255, 255, 255)
F = font('Oswald.ttf', 205, 'Bold')
lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
# drop shadow text
def shadow_text(xy, s, fill):
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    sd.text((xy[0] + 6, xy[1] + 8), s, font=F, fill=(0, 0, 0, 200))
    sh = sh.filter(ImageFilter.GaussianBlur(10)); lay.alpha_composite(sh)
    ImageDraw.Draw(lay).text(xy, s, font=F, fill=fill)
shadow_text((110, 40), 'IS THE US ABOUT TO', WHITE + (255,))
# red box
tw = d.textlength('STRIKE IRAN?', font=F)
bx = (110, 325, 110 + tw + 90, 325 + 235)
d.rectangle(bx, fill=RED + (255,))
d.text((bx[0] + 45, bx[1] - 22), 'STRIKE IRAN?', font=F, fill=WHITE + (255,))
# ellipse around the tunnel entrances
cx, cy, rx, ry = 1340, 810, 470, 195
d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=RED + (255,), width=13)
# arrow
ax0, ay0, ax1, ay1 = 830, 660, 1000, 765
d.line((ax0, ay0, ax1, ay1), fill=RED + (255,), width=16)
ang = math.atan2(ay1 - ay0, ax1 - ax0); L = 70
p = [(ax1 + 18 * math.cos(ang), ay1 + 18 * math.sin(ang)),
     (ax1 - L * math.cos(ang - 0.45), ay1 - L * math.sin(ang - 0.45)),
     (ax1 - L * math.cos(ang + 0.45), ay1 - L * math.sin(ang + 0.45))]
d.polygon(p, fill=RED + (255,))
img = Image.alpha_composite(img.convert('RGBA'), lay).convert('RGB')
img.resize((1280, 720), Image.LANCZOS).save(sys.argv[1], quality=94)
