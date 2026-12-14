"""3D-look YouTube thumbnail, 1280x720, rendered locally with skia."""
import skia, numpy as np, os, math
from PIL import Image, ImageFilter, ImageEnhance

S = os.environ['VIDEO_WORK']
W, H = 1280, 720
FONT = skia.Typeface.MakeFromFile(f'{S}/fonts/Anton-Regular.ttf')


def sk_img(pil):
    a = np.array(pil.convert('RGBA'))
    return skia.Image.fromarray(a, colorType=skia.kRGBA_8888_ColorType)


def P(color=0xFFFFFFFF, **k):
    p = skia.Paint(AntiAlias=True, Color=color)
    for a, b in k.items(): setattr(p, a, b) if False else None
    return p


surf = skia.Surface(W, H)
c = surf.getCanvas()

# ---------------------------------------------------------------- background: real fire, darkened + graded
fire = Image.open(f'{S}/build/fire_52312.jpg').convert('RGB').resize((W, H))
fire = ImageEnhance.Brightness(fire).enhance(0.55)
fire = fire.filter(ImageFilter.GaussianBlur(3))
c.drawImage(sk_img(fire), 0, 0)
# dark cool gradient on right half so the bike pops
p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (W, 0)], [0x00000000, 0x66000814, 0xF0060A14], [0, 0.45, 1]))
c.drawRect(skia.Rect(0, 0, W, H), p)
# vignette
p = skia.Paint(Shader=skia.GradientShader.MakeRadial((W * 0.42, H * 0.55), W * 0.75, [0x00000000, 0xD0000000], [0.45, 1]))
c.drawRect(skia.Rect(0, 0, W, H), p)

# ---------------------------------------------------------------- perspective floor grid (3D stage)
hor = 520
for i in range(-14, 15):
    x0 = W * 0.42 + i * 40
    x1 = W * 0.42 + i * 190
    g = skia.Paint(AntiAlias=True, Color=skia.Color(255, 120, 40, 70), StrokeWidth=1.5, Style=skia.Paint.kStroke_Style)
    c.drawLine(x0, hor, x1, H, g)
for k in range(9):
    y = hor + (H - hor) * (k / 8) ** 1.8
    g = skia.Paint(AntiAlias=True, Color=skia.Color(255, 120, 40, 50 + k * 8), StrokeWidth=1.5, Style=skia.Paint.kStroke_Style)
    c.drawLine(0, y, W, y, g)


def place(path, cx, base_y, h, rot=0, glow=(255, 90, 20), shadow=True, flip=False):
    im = Image.open(path).convert('RGBA')
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    w = h * im.width / im.height
    img = sk_img(im)
    c.save(); c.translate(cx, base_y); c.rotate(rot)
    if shadow:   # contact shadow on the floor
        sp = skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, 200), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
        c.drawOval(skia.Rect(-w * 0.48, -16, w * 0.48, 22), sp)
    # rim glow: blurred silhouette tinted
    gp = skia.Paint(ImageFilter=skia.ImageFilters.DropShadowOnly(0, 0, 14, 14, skia.Color(*glow, 255)))
    c.drawImageRect(img, skia.Rect(-w / 2, -h, w / 2, 0), skia.SamplingOptions(skia.FilterMode.kLinear), gp)
    # 3D drop shadow toward back-right
    dp = skia.Paint(ImageFilter=skia.ImageFilters.DropShadow(10, 12, 10, 10, skia.Color(0, 0, 0, 170)))
    c.drawImageRect(img, skia.Rect(-w / 2, -h, w / 2, 0), skia.SamplingOptions(skia.FilterMode.kLinear), dp)
    c.restore()
    return w


# ---------------------------------------------------------------- products
# real flames rising behind the e-bike (alpha from brightness)
fl = Image.open(f'{S}/build/fire_52312.jpg').convert('RGB').resize((760, 430))
a_ = np.array(fl).astype(np.float32); lum = a_.max(axis=2)
alpha = np.clip((lum - 40) * 1.6, 0, 255)
yy = np.linspace(0, 1, 430)[:, None]; alpha *= np.clip(yy * 1.6, 0, 1)
rgba = np.dstack([a_, alpha]).astype(np.uint8)
c.drawImageRect(sk_img(Image.fromarray(rgba, 'RGBA')), skia.Rect(90, 250, 850, 680), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=0.95))
place(f'{S}/assets/cut/penny_man.png', 985, 700, 500, rot=2, glow=(255, 200, 80))
place(f'{S}/assets/cut/ebike.png', 470, 690, 400, rot=-3, glow=(255, 70, 10))
place(f'{S}/assets/cut/crank.png', 790, 690, 200, rot=12, glow=(120, 200, 255))

# ---------------------------------------------------------------- 3D extruded headline
def text3d(txt, x, y, size, face_top, face_bot, side, depth=16, skew=-0.08, rot=-4):
    f = skia.Font(FONT, size)
    path = skia.TextBlob.MakeFromString(txt, f)
    c.save(); c.translate(x, y); c.rotate(rot); c.skew(skew, 0)
    # soft shadow behind block
    sp = skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, 220), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12))
    c.drawTextBlob(path, depth + 6, depth + 10, sp)
    # extrusion
    for i in range(depth, 0, -1):
        k = i / depth
        col = skia.Color(int(side[0] * (1 - 0.45 * k)), int(side[1] * (1 - 0.45 * k)), int(side[2] * (1 - 0.45 * k)), 255)
        c.drawTextBlob(path, i * 0.9, i, skia.Paint(AntiAlias=True, Color=col))
    # black outline
    op = skia.Paint(AntiAlias=True, Color=skia.Color(10, 10, 10, 255), Style=skia.Paint.kStroke_Style, StrokeWidth=size * 0.06, StrokeJoin=skia.Paint.kRound_Join)
    c.drawTextBlob(path, 0, 0, op)
    # glossy face gradient
    gp = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, -size * 0.8), (0, 0)], [face_top, face_bot]))
    c.drawTextBlob(path, 0, 0, gp)
    # highlight sheen on top third
    hp = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, -size * 0.82), (0, -size * 0.45)], [0x90FFFFFF, 0x00FFFFFF]))
    c.drawTextBlob(path, 0, 0, hp)
    c.restore()
    return f.measureText(txt)


text3d("DON'T", 42, 150, 150, 0xFFFFFFFF, 0xFFE3E3E3, (150, 150, 160), depth=14)
text3d('RIDE THESE', 40, 300, 150, 0xFFFFE45C, 0xFFFFA800, (170, 60, 0), depth=16)

# ---------------------------------------------------------------- red 3D arrow to the battery
def arrow(x0, y0, x1, y1, wdt=26):
    ang = math.atan2(y1 - y0, x1 - x0)
    L = math.hypot(x1 - x0, y1 - y0)
    pth = skia.Path()
    hw, hl = wdt * 1.9, wdt * 2.3
    pts = [(0, -wdt / 2), (L - hl, -wdt / 2), (L - hl, -hw), (L, 0), (L - hl, hw), (L - hl, wdt / 2), (0, wdt / 2)]
    pth.moveTo(*pts[0])
    for q in pts[1:]: pth.lineTo(*q)
    pth.close()
    c.save(); c.translate(x0, y0); c.rotate(math.degrees(ang))
    for i in range(8, 0, -1):
        c.drawPath(pth.makeOffset(i * 0.7, i) if hasattr(pth, 'makeOffset') else pth, skia.Paint(AntiAlias=True, Color=skia.Color(110, 0, 0, 255)))
    c.drawPath(pth, skia.Paint(AntiAlias=True, Color=skia.Color(10, 10, 10, 255), Style=skia.Paint.kStroke_Style, StrokeWidth=7))
    c.drawPath(pth, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, -hw), (0, hw)], [0xFFFF5A4A, 0xFFC50F0F])))
    c.restore()


arrow(640, 360, 520, 520)

# ---------------------------------------------------------------- stamp on the e-bike
def stamp(txt, x, y, size, rot):
    f = skia.Font(FONT, size)
    tw = f.measureText(txt)
    c.save(); c.translate(x, y); c.rotate(rot)
    r = skia.Rect(-tw / 2 - 18, -size * 0.95, tw / 2 + 18, size * 0.22)
    c.drawRoundRect(r.makeOffset(5, 6), 8, 8, skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, 150)))
    c.drawRoundRect(r, 8, 8, skia.Paint(AntiAlias=True, Color=skia.Color(214, 24, 24, 255)))
    c.drawRoundRect(r.makeInset(6, 6), 6, 6, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF, Style=skia.Paint.kStroke_Style, StrokeWidth=3))
    c.drawString(txt, -tw / 2, 0, f, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF))
    c.restore()


stamp('BANNED', 1040, 600, 58, -8)
stamp('ON FIRE', 300, 640, 54, 6)

img = surf.makeImageSnapshot()
img.save(f'{S}/deliver/thumbnail.png', skia.kPNG)
print('ok')
