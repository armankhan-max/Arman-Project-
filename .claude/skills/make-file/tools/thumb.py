import os, hashlib, numpy as np, cv2, sys
sys.path.insert(0, os.path.join(os.environ['VIDEO_WORK'], 'tools/sf'))
from PIL import Image, ImageDraw, ImageFont
import style
S = os.environ['VIDEO_WORK']
style.graded('pickaxe_2026', 'sat')
fn = f"{style.CACHE}/g_{hashlib.md5((f'{S}/assets/sat/pickaxe_2026.png' + 'sat' + 'v5').encode()).hexdigest()[:14]}.png"
im = cv2.imread(fn); im = cv2.resize(im, (1920, 1080), interpolation=cv2.INTER_CUBIC)
h, w = im.shape[:2]; z = 1.5; cw, ch = int(w / z), int(h / z); x0 = 0; y0 = 137
im = cv2.resize(im[y0:y0 + ch, x0:x0 + cw], (1920, 1080), interpolation=cv2.INTER_CUBIC)
f = im.astype(np.float32) / 255
f = 0.5 + (f - 0.5) * 1.15; f *= 1.2
xs = np.linspace(0, 1, 1920)[None, :, None]; ys = np.linspace(0, 1, 1080)[:, None, None]
f *= (0.18 + 0.82 * np.clip((xs - 0.0) / 0.55, 0, 1) ** 1.2)
f *= np.clip(1 - 0.5 * (((xs - 0.5) ** 2 + (ys - 0.5) ** 2) * 2.2), 0.4, 1)
img = Image.fromarray(np.clip(f * 255, 0, 255).astype(np.uint8)[:, :, ::-1]).convert('RGB')
d = ImageDraw.Draw(img)
def font(name, size, var=None):
    ft = ImageFont.truetype(f'{S}/fonts/{name}', size)
    if var:
        try: ft.set_variation_by_name(var)
        except Exception: pass
    return ft
Fm = font('RobotoMono.ttf', 30, 'Bold'); Ft = font('Oswald.ttf', 235, 'Bold'); Fs = font('Oswald.ttf', 70, 'Bold')
def T(xy, s, ft, fill, st=5):
    d.text(xy, s, font=ft, fill=fill, stroke_width=st, stroke_fill=(0, 0, 0))
d.rectangle((64, 56, 620, 108), fill=(12, 40, 24)); d.text((82, 64), 'SENTINEL-2 · 12 NOV 2026', font=Fm, fill=(95, 224, 138))
T((64, 190), 'IS THE US', Ft, (255, 255, 255)); T((64, 420), 'ABOUT TO', Ft, (255, 255, 255)); T((64, 650), 'STRIKE IRAN?', Ft, (229, 67, 47))
# orange kicker under title block
d.rectangle((64, 128, 70, 190), fill=(242, 164, 58))
T((90, 118), "HERE'S WHAT YOU'D SEE", Fs, (242, 164, 58), 3)
# red target box on the mountain
bx = (1010, 290, 1600, 700)
d.rectangle(bx, outline=(229, 67, 47), width=7)
d.rectangle((bx[0], bx[1] - 54, bx[0] + 430, bx[1]), fill=(229, 67, 47)); d.text((bx[0] + 14, bx[1] - 46), 'PICKAXE MOUNTAIN', font=Font if False else font('RobotoMono.ttf', 34, 'Bold'), fill=(255, 255, 255))
out = sys.argv[1]
img.resize((1280, 720), Image.LANCZOS).save(out, quality=93)
