"""Reference-style thumbnail: inset photo with orange frame (top-left), big white+orange text (bottom-left),
person on the right fading into a dark blurred background. Film-photo finish to hide the AI look.
usage: thumb_style.py inset.png person.png bg.png "LINE ONE" "LINE TWO" out.jpg"""
import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
inset_p, person_p, bg_p, l1, l2, out = sys.argv[1:7]
W, H = 1920, 1080
ORANGE = (255, 122, 24)

def load(p):
    return cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB).astype(np.float32) / 255

def photo_finish(a, seed, grain=0.035):
    """De-AI: lower saturation, slight S-curve, local contrast, film grain, tiny blur on micro detail."""
    g = a.mean(2, keepdims=True)
    a = g + (a - g) * 0.75
    a = cv2.GaussianBlur(a, (0, 0), 0.6)
    bl = cv2.GaussianBlur(a, (0, 0), 6)
    a = np.clip(a + 0.35 * (a - bl), 0, 1)
    a = a * a * (3 - 2 * a) * 0.35 + a * 0.65
    r = np.random.default_rng(seed)
    n = cv2.GaussianBlur(r.normal(0, 1, a.shape[:2]).astype(np.float32), (0, 0), 0.7)
    return np.clip(a + grain * n[..., None], 0, 1)

def cover(a, w, h, fy=0.5):
    ih, iw = a.shape[:2]; s = max(w / iw, h / ih)
    a = cv2.resize(a, (int(iw * s) + 1, int(ih * s) + 1), interpolation=cv2.INTER_LANCZOS4)
    y0 = int((a.shape[0] - h) * fy); x0 = (a.shape[1] - w) // 2
    return a[y0:y0 + h, x0:x0 + w]

# background: dark, blurred
bg = cover(load(bg_p), W, H)
bg = cv2.GaussianBlur(bg, (0, 0), 9) * 0.45
# person on the right, fading left
pr = load(person_p); ph, pw = pr.shape[:2]
pwid = int(pw * H / ph)
per = photo_finish(cv2.resize(pr, (pwid, H), interpolation=cv2.INTER_LANCZOS4), 2)
x0 = W - pwid
m = np.clip((np.arange(pwid) - pwid * 0.30) / (pwid * 0.22), 0, 1)[None, :, None]
bg[:, x0:] = bg[:, x0:] * (1 - m) + per * m
canvas = photo_finish(bg, 1, 0.03)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
vig = 1 - 0.55 * np.clip(np.sqrt(((xx - W * 0.55) / W) ** 2 + ((yy - H / 2) / H) ** 2) * 1.7 - 0.25, 0, 1)
canvas *= vig[..., None]
img = Image.fromarray((canvas * 255).astype(np.uint8)).convert("RGBA")

# inset
iw, ih = 990, 570
ins = photo_finish(cover(load(inset_p), iw, ih), 3, 0.03)
ins = Image.fromarray((ins * 255).astype(np.uint8))
fr = 10
frame = Image.new("RGBA", (iw + 2 * fr, ih + 2 * fr), (0, 0, 0, 0))
d = ImageDraw.Draw(frame)
d.rounded_rectangle((0, 0, iw + 2 * fr - 1, ih + 2 * fr - 1), 22, fill=ORANGE + (255,))
mask = Image.new("L", (iw, ih), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, iw - 1, ih - 1), 16, fill=255)
frame.paste(ins, (fr, fr), mask)
sh = Image.new("RGBA", frame.size, (0, 0, 0, 0)); sh.putalpha(frame.split()[3].point(lambda v: int(v * 0.7)))
sh = sh.filter(ImageFilter.GaussianBlur(16))
img.alpha_composite(sh, (44, 40)); img.alpha_composite(frame, (30, 22))

# text
def fit(text, maxw, size):
    while True:
        f = ImageFont.truetype("fonts_anton.ttf", size)
        if ImageDraw.Draw(img).textlength(text, font=f) <= maxw or size < 60: return f
        size -= 4
f1 = fit(l1, 1150, 170); f2 = fit(l2, 1150, 215)
d = ImageDraw.Draw(img)
y1 = 610
for (t, f, col, y) in [(l1, f1, (255, 255, 255), y1), (l2, f2, ORANGE, y1 + 185)]:
    shl = Image.new("RGBA", img.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(shl)
    ds.text((60 + 8, y + 10), t, font=f, fill=(0, 0, 0, 220))
    shl = shl.filter(ImageFilter.GaussianBlur(10)); img.alpha_composite(shl)
    d = ImageDraw.Draw(img)
    d.text((60, y), t, font=f, fill=col, stroke_width=4, stroke_fill=(15, 12, 10))
out_img = img.convert("RGB")
out_img.save(out, quality=94)
out_img.resize((1280, 720), Image.LANCZOS).save(out.replace(".jpg", "_1280x720.jpg"), quality=92)
print(out)
