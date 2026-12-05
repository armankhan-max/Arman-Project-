"""Detective-style pin board: sepia photos pinned to cork, red string between pins, paper notes.
usage: python board.py out.png seed "img1;img2;..." "note1;note2;..." """
import sys, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
W, H = 2400, 1350
out, seed = sys.argv[1], int(sys.argv[2])
imgs = [p for p in sys.argv[3].split(";") if p]
notes = [n for n in sys.argv[4].split(";") if n] if len(sys.argv) > 4 else []
r = np.random.default_rng(seed)
# cork texture
base = np.array([120, 88, 58], np.float32)
n = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 2) * 14
n += cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 40) * 10
spk = (r.random((H, W)) < 0.02) * r.normal(-30, 12, (H, W))
cork = np.clip(base[None, None] + (n + spk)[..., None], 0, 255).astype(np.uint8)
board = Image.fromarray(cork, "RGB").convert("RGBA")

def sepia(p, w):
    im = Image.open(p).convert("L")
    im = ImageOps.autocontrast(im, cutoff=1)
    h = int(w * im.height / im.width)
    if h > w * 1.1:
        im = ImageOps.fit(im, (w, int(w * 1.1))); h = int(w * 1.1)
    else:
        im = im.resize((w, h), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32) / 255
    rgb = np.stack([a * 0.93 + 0.06, a * 0.84 + 0.05, a * 0.68 + 0.04], -1)
    return Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8))

def drop(card, ang, x, y):
    card = card.rotate(ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", card.size, (0, 0, 0, 0)); sh.putalpha(card.split()[3].point(lambda v: int(v * 0.6)))
    sh = sh.filter(ImageFilter.GaussianBlur(12))
    board.alpha_composite(sh, (x + 14, y + 18)); board.alpha_composite(card, (x, y))
    return card.size

pins = []
k = len(imgs)
slots = [(0.06, 0.08), (0.38, 0.05), (0.68, 0.1), (0.1, 0.52), (0.42, 0.5), (0.72, 0.55)]
r.shuffle(slots)
for i, p in enumerate(imgs[:6]):
    w = int(r.uniform(560, 660))
    ph = sepia(p, w)
    bw = 26
    card = Image.new("RGBA", (ph.width + 2 * bw, ph.height + 2 * bw + 50), (236, 228, 210, 255))
    card.paste(ph, (bw, bw))
    sx, sy = slots[i]
    x, y = int(sx * W + r.uniform(-30, 30)), int(sy * H + r.uniform(-20, 20))
    cw, ch = drop(card, r.uniform(-6, 6), x, y)
    pins.append((x + cw // 2, y + 22))
for j, t in enumerate(notes[:5]):
    f = ImageFont.truetype("fonts/Caveat.ttf", 64)
    try: f.set_variation_by_name("Bold")
    except Exception: pass
    tw = int(ImageDraw.Draw(board).textlength(t, font=f)) + 60
    note = Image.new("RGBA", (tw, 110), (238, 226, 180, 255))
    ImageDraw.Draw(note).text((30, 18), t, font=f, fill=(40, 30, 24))
    px, py = pins[j % len(pins)] if pins else (W // 2, H // 2)
    x = int(min(W - tw - 20, max(20, px + r.uniform(-120, 160))))
    y = int(min(H - 130, max(20, py + r.uniform(260, 420))))
    cw, ch = drop(note, r.uniform(-5, 5), x, y)
    pins.append((x + cw // 2, y + 16))
d = ImageDraw.Draw(board)
order = list(range(len(pins))); r.shuffle(order)
for a, b in zip(order, order[1:] + order[:1]):
    (x0, y0), (x1, y1) = pins[a], pins[b]
    sag = 40
    pts = [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + sag * math.sin(math.pi * t)) for t in np.linspace(0, 1, 30)]
    d.line(pts, fill=(60, 10, 8), width=7); d.line(pts, fill=(170, 28, 24), width=4)
for (x, y) in pins:
    d.ellipse((x - 15, y - 15, x + 15, y + 15), fill=(150, 25, 22)); d.ellipse((x - 6, y - 9, x + 2, y - 1), fill=(240, 170, 150))
img = np.asarray(board.convert("RGB")).astype(np.float32)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
vig = 1 - 0.5 * np.clip(np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2) * 1.6 - 0.3, 0, 1)
Image.fromarray(np.clip(img * vig[..., None], 0, 255).astype(np.uint8)).save(out)
print(out)
