# Mr. Company style thumbnail with 3D-shaded props (code-rendered, no AI credits)
import sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.ndimage import distance_transform_edt, gaussian_filter
S = '/tmp/claude-0/s/564541579254/scratchpad/v2/'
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

# ---------------- cup (lit cylinder)
def cup():
    w, h = 400, 640
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float64)
    taper = 1 - 0.12 * (yy / h)
    u = (xx - w / 2) / (w / 2 * taper)                       # -1..1 across cylinder
    mask = (np.abs(u) <= 1).astype(np.float64)
    uc = np.clip(u, -1, 1); nx = uc; nz = np.sqrt(1 - uc ** 2); ny = np.full_like(uc, -0.06)
    theta = np.arcsin(uc)                                      # unwrap label
    lab_x = (theta / (math.pi / 2) * 0.5 + 0.5)                # 0..1 on visible half
    alb = np.ones((h, w, 3)) * np.array([246, 245, 240.])
    band = (yy > 210 - 60 * lab_x) & (yy < 420 - 60 * lab_x)
    alb[band] = [0, 138, 72]
    yb = (yy >= 420 - 60 * lab_x) & (yy < 455 - 60 * lab_x)
    alb[yb] = [255, 196, 18]
    # text on label (warped)
    t = Image.new('L', (800, 200), 0); ImageDraw.Draw(t).text((400 - font('Poppins-ExtraBold.ttf', 120).getlength('FRESH') / 2, 20), 'FRESH', font=font('Poppins-ExtraBold.ttf', 120), fill=255)
    ta = np.asarray(t).astype(np.float64) / 255
    tx = np.clip((lab_x * 800).astype(int), 0, 799); ty = np.clip((yy - (250 - 60 * lab_x)).astype(int), 0, 199)
    inside = (yy - (250 - 60 * lab_x) >= 0) & (yy - (250 - 60 * lab_x) < 200)
    tv = np.where(inside, ta[ty, tx], 0)[..., None]
    alb = alb * (1 - tv) + 255 * tv
    c = light(nx, ny, nz, alb, spec=0.9, shin=60, amb=0.45, rim=0.15)
    # glossy vertical highlight strip + condensation droplets
    hl = np.exp(-((u + 0.45) / 0.07) ** 2) * 0.55
    c = np.clip(c + hl[..., None] * 255, 0, 255)
    img = np.dstack([c, mask * 255]).astype(np.uint8)
    im = Image.fromarray(img, 'RGBA')
    d = ImageDraw.Draw(im)
    for k in range(70):
        x = rng.uniform(40, w - 40); y = rng.uniform(40, h - 40); r = rng.uniform(2, 6)
        if abs((x - w / 2) / (w / 2 * (1 - 0.12 * y / h))) > 0.9: continue
        d.ellipse((x - r, y - r * 1.3, x + r, y + r * 1.3), fill=(255, 255, 255, 110))
        d.ellipse((x - r * 0.4, y - r * 0.9, x + r * 0.1, y - r * 0.3), fill=(255, 255, 255, 230))
    out = Image.new('RGBA', (w + 40, h + 230), (0, 0, 0, 0)); out.alpha_composite(im, (20, 200))
    # lid: lit ellipse dome
    lw, lh = w + 40, 120
    ly, lx = np.mgrid[0:lh, 0:lw].astype(np.float64)
    ex = (lx - lw / 2) / (lw / 2); ey = (ly - lh / 2) / (lh / 2)
    lm = (ex ** 2 + ey ** 2 <= 1)
    lnz = np.sqrt(np.clip(1 - ex ** 2 - ey ** 2, 0, 1)); lc = light(ex * 0.9, ey * 0.9 - 0.3, lnz, np.ones((lh, lw, 3)) * [232, 234, 238.], spec=1.0, shin=30, amb=0.5)
    lid = Image.fromarray(np.dstack([lc, lm * 255]).astype(np.uint8), 'RGBA'); out.alpha_composite(lid, (0, 150))
    # straw: lit cylinder
    sw, sh_ = 38, 300; sy, sx = np.mgrid[0:sh_, 0:sw].astype(np.float64); su = (sx - sw / 2) / (sw / 2)
    sc = light(su, np.zeros_like(su), np.sqrt(np.clip(1 - su ** 2, 0, 1)), np.ones((sh_, sw, 3)) * [240, 240, 240.], spec=1, shin=50)
    stripe = ((sy + sx * 0.8) % 60 < 22)[..., None]
    sc = np.where(stripe, sc * np.array([1, 0.25, 0.25]), sc)
    straw = Image.fromarray(np.dstack([sc, (np.abs(su) <= 1) * 255]).astype(np.uint8), 'RGBA').rotate(-14, expand=True, resample=Image.BICUBIC)
    out2 = Image.new('RGBA', out.size, (0, 0, 0, 0)); out2.alpha_composite(straw, (w // 2 + 10, -10)); out2.alpha_composite(out)
    return out2

# ---------------- cookies (height-map relief)
def cookie(r, seed):
    s = 2 * r + 20; yy, xx = np.mgrid[0:s, 0:s].astype(np.float64)
    dist = np.sqrt((xx - s / 2) ** 2 + (yy - s / 2) ** 2) / r
    edge = fbm(s, s, 4, 6, seed) * 0.06
    mask = (dist < 1 + edge).astype(np.float64)
    dome = np.sqrt(np.clip(1 - (dist / (1 + edge)) ** 2, 0, 1)) * 0.35
    tex = fbm(s, s, 5, 10, seed + 1); cracks = np.clip(-fbm(s, s, 3, 5, seed + 2), 0, None) ** 2
    hm = dome + tex * 0.05 - cracks * 0.06
    alb = np.ones((s, s, 3)) * np.array([222, 160, 82.])
    alb *= (1.08 - 0.35 * dist[..., None] ** 3)                   # browner rim
    alb *= (1 + tex[..., None] * 0.12)
    r2 = np.random.default_rng(seed); chips = np.zeros((s, s))
    for _ in range(16):
        a = r2.uniform(0, 6.28); rd = r2.uniform(0, r * 0.78); cx, cy = s / 2 + math.cos(a) * rd, s / 2 + math.sin(a) * rd
        cr = r2.uniform(10, 19)
        cd = np.sqrt(((xx - cx) / 1.1) ** 2 + (yy - cy) ** 2) / cr
        chips = np.maximum(chips, np.clip(1 - cd ** 2, 0, 1))
    hm = hm + chips * 0.12
    alb = alb * (1 - (chips > 0.05)[..., None]) + np.array([62, 34, 20.]) * (chips > 0.05)[..., None]
    hm = gaussian_filter(hm, 1.0)
    nx, ny, nz = normals_from_height(hm, s * 0.32)
    spec = 0.15 + 0.6 * (chips > 0.05)
    c = light(nx, ny, nz, alb * 1.08, spec=0.7, shin=30, amb=0.6, rim=0.05)
    c = alb * 0 + c
    sp_extra = 0  # already in light()
    c = np.clip(c * (0.9 + 0.1 * spec[..., None]), 0, 255)
    return Image.fromarray(np.dstack([c, mask * 255]).astype(np.uint8), 'RGBA')

def cookie_stack():
    out = Image.new('RGBA', (560, 560), (0, 0, 0, 0))
    for (cx, cy, r, sd) in [(330, 190, 150, 3), (210, 250, 160, 5), (280, 360, 180, 9)]:
        ck = cookie(r, sd)
        sh = ck.getchannel('A').filter(ImageFilter.GaussianBlur(14)); blk = Image.new('RGBA', ck.size, (0, 0, 0, 255)); blk.putalpha(sh.point(lambda v: int(v * 0.45)))
        out.alpha_composite(blk, (int(cx - ck.width / 2 + 8), int(cy - ck.height / 2 + 14)))
        out.alpha_composite(ck, (int(cx - ck.width / 2), int(cy - ck.height / 2)))
    return out

# ---------------- crown (bevelled metallic gold + gems)
def crown():
    w, h = 460, 300
    m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m)
    d.polygon([(20, 285), (20, 90), (115, 175), (230, 30), (345, 175), (440, 90), (440, 285)], fill=255)
    for cx, cy in [(20, 90), (230, 30), (440, 90)]: d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=255)
    ma = np.asarray(m).astype(np.float64) / 255
    dt = distance_transform_edt(ma); hm = np.clip(dt / 18, 0, 1) ** 0.6
    band = np.zeros_like(ma); band[215:285, 20:440] = 1
    hm = hm + gaussian_filter(band, 3) * 0.6
    hm = gaussian_filter(hm, 1.5)
    nx, ny, nz = normals_from_height(hm, 60)
    gold = np.ones((h, w, 3)) * np.array([236, 172, 38.])
    c = light(nx, ny, nz, gold, spec=1.6, shin=35, metal=True, rim=0.3)
    im = Image.fromarray(np.dstack([c, ma * 255]).astype(np.uint8), 'RGBA')
    # gems: lit spheres
    for cx, cy, col, r in [(115, 250, (200, 20, 35), 24), (230, 250, (25, 80, 210), 28), (345, 250, (200, 20, 35), 24), (230, 30, (240, 240, 255), 16), (20, 90, (240, 240, 255), 14), (440, 90, (240, 240, 255), 14)]:
        s = 2 * r; yy, xx = np.mgrid[0:s, 0:s].astype(np.float64); ex = (xx - r) / r; ey = (yy - r) / r
        gm = ex ** 2 + ey ** 2 <= 1; gz = np.sqrt(np.clip(1 - ex ** 2 - ey ** 2, 0, 1))
        gc = light(ex, ey, gz, np.ones((s, s, 3)) * np.array(col, float), spec=2.0, shin=80, amb=0.3, rim=0.4)
        im.alpha_composite(Image.fromarray(np.dstack([gc, gm * 255]).astype(np.uint8), 'RGBA'), (cx - r, cy - r))
    return im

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
for t_, x_, y_, r_ in [("fake tuna?", 70, 300, 8), ("not bread", 1600, 270, -7), ("11 inches", 1560, 420, 6), ("closing", 560, 330, -6)]:
    bg.alpha_composite(tag(t_, r_), (x_, y_))

sand = Image.open(S + 'img/cut0.png').convert('RGBA')
sand = sand.resize((1120, int(sand.height * 1120 / sand.width)), Image.LANCZOS)
sa = np.asarray(sand).astype(np.float64)
rgb = sa[..., :3]; g_dom = (rgb[..., 1] > rgb[..., 0] + 4)
rgb[g_dom] = gaussian_filter(rgb, (4, 4, 0))[g_dom] * np.array([1.05, 0.92, 0.85])
sa[..., 3] = np.where(sa[..., 3] < 140, 0, sa[..., 3])
sa[..., :3] = np.clip((rgb - 128) * 1.1 + 134, 0, 255)
sand = Image.fromarray(sa.astype(np.uint8), 'RGBA')
c = cup(); ck = cookie_stack(); cr = crown().rotate(-9, expand=True, resample=Image.BICUBIC)
drop(bg, c, 150, 250, op=0.8)
drop(bg, ck, 1370, 500, op=0.8)
drop(bg, sand, 400, 590, op=0.85)
drop(bg, cr, 810, 390, blur=16, off=14, contact=False, op=0.8)

# rim light on products from the glow (subtle warm edge)
# ---- big white lowercase word with period + red arrow (Steve style)
d = ImageDraw.Draw(bg)
f = font('Poppins-ExtraBold.ttf', 230); word = 'stale.'
tw = f.getlength(word); tx = W / 2 - tw / 2; ty = -10
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((tx, ty + 12), word, font=f, fill=(0, 0, 0, 200))
bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
d.text((tx, ty), word, font=f, fill=(250, 250, 250), stroke_width=3, stroke_fill=(20, 20, 30))
# hand-drawn red arrow pointing at the sandwich
pts = [(1450, 470), (1420, 530), (1375, 585), (1320, 630)]
d.line(pts, fill=(235, 30, 40), width=20, joint='curve')
ex, ey = pts[-1]; ang = math.atan2(ey - pts[-2][1], ex - pts[-2][0])
hd = [(ex + 40 * math.cos(ang), ey + 40 * math.sin(ang)), (ex + 38 * math.cos(ang + 2.4), ey + 38 * math.sin(ang + 2.4)), (ex + 38 * math.cos(ang - 2.4), ey + 38 * math.sin(ang - 2.4))]
d.polygon(hd, fill=(235, 30, 40))
bg.convert('RGB').save(sys.argv[1], quality=95)
