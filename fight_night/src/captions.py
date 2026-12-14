"""Reels-style burned-in captions: short word groups that pop in, the spoken
word lit up in yellow. Devanagari is shaped with raqm."""
import re
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
FONTS = {
    'en': ('/home/user/Arman-Project-/.claude/skills/make-video/fonts/Montserrat.ttf', 84, 'Black'),
    'hi': ('/tmp/claude-0/s/206879061992/scratchpad/fonts/Mukta-ExtraBold.ttf', 100, None),
}
WHITE = (255, 255, 255, 255)
YELLOW = (255, 212, 31, 255)
CY = 1255            # caption centre line (clear of the Shorts UI at the bottom)
MAXW = 940
PAD = 40


def font(lang):
    path, size, var = FONTS[lang]
    f = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)
    if var:
        f.set_variation_by_name(var)
    return f


PAIRS = {'blood'}


def chunks_for_line(words, lang, maxn=3):
    """group (start, end, text) words into 1-3 word chunks, breaking at punctuation"""
    weak = {'the', 'a', 'an', 'your', 'to', 'on', 'at', 'and', 'into', 'his', 'of'} if lang == 'en' else set()
    # Hindi: postpositions / helper verbs stay with the word before them
    attach = {'में', 'को', 'से', 'के', 'की', 'का', 'तक', 'पर', 'ने', 'है', 'हैं', 'देता', 'देती',
              'जाती', 'जाता', 'ही', 'नहीं'} if lang == 'hi' else set()
    out, cur = [], []
    for wi, w in enumerate(words):
        cur.append(w)
        brk = re.search(r'[,.!?।…]$', w[2]) is not None
        nxt = words[wi + 1][2].strip('.,!?।…') if wi + 1 < len(words) else ''
        if len(cur) >= maxn or brk:
            carry = []
            if not brk and len(cur) > 1 and nxt in attach:
                carry = [cur.pop()]          # keep "खून में", "बढ़ा देता" together
            elif not brk and len(cur) > 1 and cur[-1][2].lower() in weak:
                carry = [cur.pop()]          # don't leave "the / your / a" hanging
            elif not brk and len(cur) > 1 and cur[-1][2].lower() in PAIRS:
                carry = [cur.pop()]          # keep "blood pressure" together
            out.append(cur)
            cur = carry
    if cur:
        out.append(cur)
    # a lone punctuated word ("down,") joins the group before it
    merged = []
    for ch in out:
        if merged and len(ch) == 1 and len(merged[-1]) <= 3 and re.search(r'[,.!?।…]$', ch[0][2]) \
                and not re.search(r'[,.!?।…]$', merged[-1][-1][2]) and len(''.join(w[2] for w in merged[-1] + ch)) <= 22:
            merged[-1] = merged[-1] + ch
        else:
            merged.append(ch)
    out = merged
    # avoid a lonely 1-word chunk at the end when the previous one has room
    if len(out) >= 2 and len(out[-1]) == 1 and len(out[-2]) < maxn and not re.search(r'[,.!?।…]$', out[-2][-1][2]):
        out[-2] += out.pop()
    return out


def disp(text, lang):
    t = text.strip()
    t = re.sub(r'\.\.\.$', '…', t)
    t = t.rstrip('.,।') if not t.endswith('…') else t
    return t.upper() if lang == 'en' else t


def render_chunk(words, active, lang, f):
    texts = [disp(w[2], lang) for w in words]
    space = f.getlength(' ')
    widths = [f.getlength(t) for t in texts]
    # wrap into lines no wider than MAXW
    lines, cur, cw = [], [], 0
    for i, wd in enumerate(widths):
        add = wd if not cur else cw + space + wd
        if cur and add > MAXW:
            lines.append(cur)
            cur, cw = [i], wd
        else:
            cur.append(i)
            cw = add
    lines.append(cur)
    asc, desc = f.getmetrics()
    lh = int((asc + desc) * (1.02 if lang == 'en' else 1.0))
    bw = int(max(sum(widths[i] for i in ln) + space * (len(ln) - 1) for ln in lines)) + 2 * PAD
    bh = lh * len(lines) + 2 * PAD
    img = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
    shadow = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    ds = ImageDraw.Draw(shadow)
    sw = 9 if lang == 'en' else 10
    for li, ln in enumerate(lines):
        lw = sum(widths[i] for i in ln) + space * (len(ln) - 1)
        x = (bw - lw) / 2
        y = PAD + li * lh
        for i in ln:
            col = YELLOW if i == active else WHITE
            ds.text((x, y + 7), texts[i], font=f, fill=(0, 0, 0, 150), stroke_width=sw, stroke_fill=(0, 0, 0, 150))
            d.text((x, y), texts[i], font=f, fill=col, stroke_width=sw, stroke_fill=(0, 0, 0, 255))
            x += widths[i] + space
    shadow = shadow.filter(ImageFilter.GaussianBlur(7))
    out = Image.alpha_composite(shadow, img)
    return np.array(out)


class Captioner:
    def __init__(self, lines, lang):
        """lines: list of {'words': [[start, end, text], ...], 'end': t}"""
        self.f = font(lang)
        self.lang = lang
        self.events = []    # (t0, t1, chunk_words, active_idx_fn)
        for li, ln in enumerate(lines):
            chs = chunks_for_line(ln['words'], lang)
            for ci, ch in enumerate(chs):
                t0 = ch[0][0] - 0.04
                if ci + 1 < len(chs):
                    t1 = chs[ci + 1][0][0] - 0.04
                else:
                    t1 = ln['end'] + 0.22
                    if li + 1 < len(lines):
                        t1 = min(t1, lines[li + 1]['words'][0][0] - 0.06)
                self.events.append((t0, t1, ch))
        self.cache = {}

    def image(self, ei, active):
        k = (ei, active)
        if k not in self.cache:
            self.cache[k] = render_chunk(self.events[ei][2], active, self.lang, self.f)
        return self.cache[k]

    def overlay(self, frame, t):
        for ei, (t0, t1, ch) in enumerate(self.events):
            if t0 <= t < t1:
                active = 0
                for i, w in enumerate(ch):
                    if t >= w[0] - 0.02:
                        active = i
                img = self.image(ei, active)
                # pop-in: 0.80 -> 1.0 with a little overshoot (back-out)
                u = min(1.0, (t - t0) / 0.16)
                c1 = 1.9
                sc = 0.80 + 0.20 * (1 + (c1 + 1) * (u - 1) ** 3 + c1 * (u - 1) ** 2)
                alpha_mul = min(1.0, (t - t0) / 0.06)
                fade_out = min(1.0, max(0.0, (t1 - t) / 0.06))
                alpha_mul *= fade_out
                if abs(sc - 1.0) > 1e-3:
                    img = cv2.resize(img, (max(1, int(img.shape[1] * sc)), max(1, int(img.shape[0] * sc))), interpolation=cv2.INTER_LINEAR)
                h, w = img.shape[:2]
                x0 = W // 2 - w // 2
                y0 = CY - h // 2
                xa, ya = max(0, x0), max(0, y0)
                xb, yb = min(W, x0 + w), min(H, y0 + h)
                sub = img[ya - y0:yb - y0, xa - x0:xb - x0].astype(np.float32)
                a = sub[:, :, 3:4] / 255.0 * alpha_mul
                roi = frame[ya:yb, xa:xb].astype(np.float32)
                frame[ya:yb, xa:xb] = (roi * (1 - a) + sub[:, :, :3] * a).astype(np.uint8)
                break
        return frame
