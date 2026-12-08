"""Senior News thumbnail (channel style): channel header on top, heavy black/yellow text bars, person on a blue gradient,
fact strip at the bottom.  Real people's names/faces and invented social stats are never used.

python thumbnail.py "NEW $24,700|TAX DEDUCTION|FOR SENIORS 65+|IRS 2027 RULES!" thumb_senior
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
AN = os.path.join(HERE, "assets", "fonts", "Anton-Regular.ttf")
INTER_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
INTER_X = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
W, H = 1920, 1080
YEL, BLK = (255, 196, 0), (0, 0, 0)


def background():
    x = np.arange(W, dtype=np.float32)[None, :].repeat(H, 0)
    t = np.clip((x - 760) / 760, 0, 1) ** 1.2
    c0, c1 = np.array([255, 255, 255], np.float32), np.array([28, 62, 190], np.float32)
    im = c0[None, None, :] * (1 - t[..., None]) + c1[None, None, :] * t[..., None]
    y = np.arange(H, dtype=np.float32)[:, None].repeat(W, 1)
    im *= (1 - 0.18 * (y / H) ** 2 * np.clip((x - 900) / 900, 0, 1))[..., None]
    return Image.fromarray(np.clip(im, 0, 255).astype(np.uint8))


def put_photo(im, name):
    ph = Image.open(os.path.join(HERE, "assets", "photos", name + ".png")).convert("RGB")
    ph = ph.resize((int(ph.width * H / ph.height), H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 70, 2))
    x0 = W - ph.width + 120
    ramp = np.clip(np.arange(ph.width) / 260.0, 0, 1) ** 1.4
    a = (np.ones((ph.height, ph.width), np.float32) * ramp[None, :] * 255).astype(np.uint8)
    # cool the photo toward the blue backdrop a little
    arr = np.asarray(ph, np.float32)
    arr[..., 2] *= 1.06
    arr[..., 0] *= 0.95
    ph = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    im.paste(ph, (x0, 0), Image.fromarray(a))


def header(d, im):
    # channel avatar
    cx, cy, r = 150, 150, 82
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(205, 35, 40), outline=(255, 255, 255), width=6)
    f = ImageFont.truetype(AN, 52)
    d.text((cx, cy - 22), "SENIOR", font=f, fill="white", anchor="mm")
    d.text((cx, cy + 28), "NEWS", font=f, fill=(255, 226, 110), anchor="mm")
    nx = cx + r + 36
    fn = ImageFont.truetype(INTER_X, 84)
    d.text((nx, cy - 30), "Senior News", font=fn, fill=(15, 20, 35), anchor="lm")
    tw = d.textlength("Senior News", font=fn)
    bx, by = nx + tw + 44, cy - 30
    d.ellipse([bx - 30, by - 30, bx + 30, by + 30], fill=(205, 35, 40))
    d.line([(bx - 14, by + 1), (bx - 3, by + 13), (bx + 17, by - 12)], fill="white", width=8, joint="curve")
    d.text((nx, cy + 44), "@SeniorNewsUSA", font=ImageFont.truetype(INTER_B, 56), fill=(110, 118, 130), anchor="lm")


def bars(d, lines, x=70, y0=272, bh=152, gap=12, maxw=1230):
    cap_target = 114
    y = y0
    for k, ln in enumerate(lines):
        yellow = k in (0, len(lines) - 1)
        size = 300
        while size > 40:
            f = ImageFont.truetype(AN, size)
            cap = -f.getbbox("H", anchor="ls")[1]
            if cap <= cap_target and f.getlength(ln) <= maxw - 60:
                break
            size -= 2
        tw = f.getlength(ln)
        cap = -f.getbbox("H", anchor="ls")[1]
        d.rectangle([x, y, x + tw + 60, y + bh], fill=YEL if yellow else BLK)
        d.text((x + 30, y + (bh + cap) / 2), ln, font=f, fill=BLK if yellow else "white", anchor="ls")
        y += bh + gap
    return y


def icon_doc(d, x, y, s):
    d.rectangle([x, y, x + s * 0.8, y + s], outline=(15, 20, 35), width=5)
    for i in range(3):
        d.line([(x + 10, y + 20 + i * 18), (x + s * 0.8 - 10, y + 20 + i * 18)], fill=(15, 20, 35), width=4)


def icon_check(d, x, y, s):
    d.ellipse([x, y, x + s, y + s], outline=(15, 20, 35), width=5)
    d.line([(x + s * 0.25, y + s * 0.52), (x + s * 0.43, y + s * 0.72), (x + s * 0.76, y + s * 0.3)], fill=(15, 20, 35), width=6, joint="curve")


def icon_cal(d, x, y, s):
    d.rectangle([x, y + 8, x + s, y + s], outline=(15, 20, 35), width=5)
    d.line([(x, y + 28), (x + s, y + 28)], fill=(15, 20, 35), width=5)
    for dx in (s * 0.28, s * 0.72):
        d.line([(x + dx, y), (x + dx, y + 16)], fill=(15, 20, 35), width=5)


def strip(d, im, items, y=978, x=70):
    f = ImageFont.truetype(INTER_B, 46)
    for fn, text in items:
        tw = d.textlength(text, font=f)
        pw = tw + 62 + 50
        d.rounded_rectangle([x, y - 12, x + pw, y + 78], 28, fill=(255, 255, 255))
        fn(d, x + 24, y + 6, 54)
        d.text((x + 24 + 54 + 16, y + 33), text, font=f, fill=(15, 20, 35), anchor="lm")
        x += pw + 22


def make(lines, photo, out_base, items=None):
    im = background()
    put_photo(im, photo)
    d = ImageDraw.Draw(im)
    header(d, im)
    bars(d, lines)
    strip(d, im, items or [(icon_doc, "Rev. Proc. 2026-35"), (icon_check, "Official 2027 numbers"), (icon_cal, "Updated Dec 2026")])
    d.rectangle([0, 0, W - 1, H - 1], outline=(215, 30, 35), width=14)
    im.save(out_base + "_1920x1080.png")
    im.resize((1280, 720), Image.LANCZOS).save(out_base + "_1280x720.png")


if __name__ == "__main__":
    lines = (sys.argv[1] if len(sys.argv) > 1 else "NEW $24,700|TAX DEDUCTION|FOR SENIORS 65+|IRS 2027 RULES!").split("|")
    photo = sys.argv[2] if len(sys.argv) > 2 else "thumb_senior"
    make(lines, photo, os.path.join(HERE, "thumbnail"))
