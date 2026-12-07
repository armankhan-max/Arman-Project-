"""Senior News thumbnail: white text card + yellow highlight + red frame, surprised senior on a flag background.

python thumbnail.py "LINE 1|LINE 2|LINE 3|HIGHLIGHT LINE" "BADGE TEXT" photo_name
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, "assets", "fonts")
INTER_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"


def flag_bg(w, h):
    im = Image.new("RGB", (w, h), (255, 255, 255))
    d = ImageDraw.Draw(im)
    sh = h / 13
    for i in range(13):
        if i % 2 == 0:
            d.rectangle([0, i * sh, w, (i + 1) * sh], fill=(190, 30, 45))
    d.rectangle([0, 0, w * 0.42, sh * 7], fill=(30, 50, 110))
    for r in range(9):
        for c in range(11 if r % 2 == 0 else 10):
            x = 18 + c * (w * 0.42 - 30) / 10.5 + (0 if r % 2 == 0 else 14)
            y = 14 + r * (sh * 7 - 24) / 8.5
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(255, 255, 255))
    return im.filter(ImageFilter.GaussianBlur(6))


def make(lines, badge, photo, out_base):
    W, H = 1920, 1080
    im = flag_bg(W, H)
    # senior photo on the right, faded into the flag on its left edge
    ph = Image.open(os.path.join(HERE, "assets", "photos", photo + ".png")).convert("RGB")
    ph_h = H
    ph = ph.resize((int(ph.width * ph_h / ph.height), ph_h), Image.LANCZOS)
    ph = ph.filter(ImageFilter.UnsharpMask(2, 80, 2))
    x0 = W - ph.width + 150
    mask = Image.new("L", ph.size, 255)
    md = np.asarray(mask, np.float32)
    ramp = np.clip(np.arange(ph.width) / 150.0, 0, 1)
    md = (md * ramp[None, :]).astype(np.uint8)
    im.paste(ph, (x0, 0), Image.fromarray(md))
    # vignette
    v = Image.new("L", (W, H), 0)
    vd = ImageDraw.Draw(v)
    vd.rectangle([0, 0, W, H], fill=0)
    arr = np.asarray(im, np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vig = 1 - 0.25 * (((xx - W * 0.6) / W) ** 2 + ((yy - H / 2) / H) ** 2) * 2
    im = Image.fromarray(np.clip(arr * vig[..., None], 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    # text card
    cx0, cy0, cx1, cy1 = 60, 70, 1120, 1010
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).rounded_rectangle([cx0 + 14, cy0 + 18, cx1 + 14, cy1 + 18], 36, fill=150)
    im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([cx0, cy0, cx1, cy1], 36, fill=(255, 255, 255), outline=(20, 20, 20), width=6)
    # badge row
    fb = ImageFont.truetype(INTER_B, 46)
    d.ellipse([cx0 + 50, cy0 + 50, cx0 + 140, cy0 + 140], fill=(205, 35, 40))
    d.text((cx0 + 95, cy0 + 96), "!", font=ImageFont.truetype(INTER_B, 64), fill="white", anchor="mm")
    d.text((cx0 + 165, cy0 + 72), badge, font=fb, fill=(20, 20, 20), anchor="lm")
    d.text((cx0 + 165, cy0 + 122), "Official 2027 numbers", font=ImageFont.truetype(INTER_B, 32), fill=(110, 110, 110), anchor="lm")
    # headline lines
    avail = cx1 - cx0 - 100
    AN = os.path.join(F, "Anton-Regular.ttf")

    def layout(scale):
        y = cy0 + 190
        items = []
        for k, ln in enumerate(lines):
            last = k == len(lines) - 1
            size = 210
            while size > 60:
                if ImageFont.truetype(AN, size).getbbox(ln)[2] <= avail - (40 if last else 0):
                    break
                size -= 4
            size = int(min(size, 150 if not last else 175) * scale)
            f = ImageFont.truetype(AN, size)
            bb = d.textbbox((cx0 + 50, y), ln, font=f)
            dy = bb[1] - y
            y0 = y - dy + (20 if last else 0)  # align glyph tops to the running y
            bb = d.textbbox((cx0 + 50, y0), ln, font=f)
            items.append((ln, f, y0, bb, last))
            y = bb[3] + (26 if not last else 30)
        return items, items[-1][3][3] + 26

    sc = 1.0
    items, bottom = layout(sc)
    while bottom > cy1 - 30 and sc > 0.5:
        sc -= 0.03
        items, bottom = layout(sc)
    for ln, f, y0, bb, last in items:
        if last:
            d.rectangle([bb[0] - 18, bb[1] - 18, bb[2] + 18, bb[3] + 20], fill=(255, 214, 0))
        d.text((cx0 + 50, y0), ln, font=f, fill=(15, 15, 15) if not last else (200, 20, 25))
    # red frame around everything
    d.rounded_rectangle([6, 6, W - 7, H - 7], 30, outline=(215, 30, 35), width=14)
    im.save(out_base + "_1920x1080.png")
    im.resize((1280, 720), Image.LANCZOS).save(out_base + "_1280x720.png")


if __name__ == "__main__":
    lines = (sys.argv[1] if len(sys.argv) > 1 else "NEW 2027 IRS RULES:|SENIORS 65+ CAN|NOW DEDUCT|$24,700!").split("|")
    badge = sys.argv[2] if len(sys.argv) > 2 else "IRS 2027 UPDATE"
    photo = sys.argv[3] if len(sys.argv) > 3 else "thumb_senior"
    make(lines, badge, photo, os.path.join(HERE, "thumbnail"))
