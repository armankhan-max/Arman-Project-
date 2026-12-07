import numpy as np, math
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
h = Image.open('hand_cut.png').convert('RGBA')
ha = np.asarray(h, np.float32)
A = ha[..., 3] / 255
W0, H0 = h.size
cx = 440
rows = np.nonzero(A[:, cx] > 0.5)[0]; top, bot = rows.min(), rows.max()
# skin tone from the wrist area
reg = ha[top + 40:bot - 20, cx - 40:cx][A[top + 40:bot - 20, cx - 40:cx] > 0.9][:, :3]
skin = np.median(reg, 0); print('skin', skin, top, bot)
ext = 1300; ch = H0 + 900; cw = W0 + ext
slope = 0.55
L = ext + 300
yy, xx = np.mgrid[0:ch, 0:cw].astype(np.float32)
t = xx - (cx - 30)
ytop = top + 48 + t * slope - 40 * np.sin(np.clip(t / 700, 0, 1) * math.pi / 2)
ybot = bot - 8 + t * slope + 45 * np.sin(np.clip(t / 700, 0, 1) * math.pi / 2)
v = (yy - ytop) / (ybot - ytop)
inside = (t >= 0) & (v >= 0) & (v <= 1)
# soft edges
edge = np.clip(np.minimum(v, 1 - v) * (ybot - ytop) / 3.0, 0, 1)
alpha = inside * edge
# cylindrical shading, light from top-left
sh = 0.78 + 0.34 * np.sin(np.clip(v, 0, 1) * math.pi) ** 0.8 - 0.14 * np.clip(v, 0, 1)
r = np.random.default_rng(2)
g = r.random((ch // 6 + 2, cw // 6 + 2)).astype(np.float32)
g = np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((cw, ch), Image.BICUBIC), np.float32) / 255
fine = r.random((ch, cw)).astype(np.float32)
fine = ndi.gaussian_filter(fine, 0.8)
tone = sh * (0.97 + 0.05 * g) * (0.985 + 0.03 * fine)
rgb = np.clip(skin[None, None, :] * tone[..., None], 0, 255)
# warmer/redder toward edges
rgb[..., 0] = np.clip(rgb[..., 0] * (1 + 0.04 * (1 - np.sin(np.clip(v, 0, 1) * math.pi))), 0, 255)
arm = np.dstack([rgb, alpha * 255]).astype(np.uint8)
canvas = Image.fromarray(arm, 'RGBA')
# hand on top, feathered into the arm near its right side
hf = ha.copy()
fx = np.clip((W0 - 6 - np.arange(W0)) / 70.0, 0, 1)
fx = np.where(np.arange(W0) < cx - 30, 1.0, np.maximum(fx, 0))
hf[..., 3] *= fx[None, :]
hand = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); hand.paste(Image.fromarray(hf.astype(np.uint8), 'RGBA'), (0, 0))
canvas.alpha_composite(hand)
sc = 1.55
im = canvas.resize((int(cw * sc), int(ch * sc)), Image.LANCZOS)
rgb2 = im.convert('RGB').filter(ImageFilter.UnsharpMask(2, 40, 2)); rgb2.putalpha(im.getchannel('A'))
bb = rgb2.getbbox(); rgb2 = rgb2.crop((0, 0, bb[2], bb[3]))
rgb2.save('hand_arm.png')
v2 = Image.new('RGBA', rgb2.size, (250, 250, 250, 255)); v2.alpha_composite(rgb2); v2.convert('RGB').resize((rgb2.width // 4, rgb2.height // 4)).save('hand_arm_view.jpg')
print(rgb2.size)
