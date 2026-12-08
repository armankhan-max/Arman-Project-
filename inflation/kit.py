"""Shared scene pieces: price tags, dissolves, name cards, quote cards, data series."""
import math

import numpy as np
import skia

from gfx import *  # noqa: F401,F403
from gfx import (W, H, CX, CY, WHITE, GREY, DIM, GOLD, RED, PINK, CYAN, PURPLE, GREEN, ORANGE, FAINT, text, text_w,
                 rrect, circle, line, dot, poly, draw_path, polyline, clamp, lerp, smooth, ease_out, prog, fade,
                 back_out, fillp, stroke, mixc)


def tag(cv, x, y, label, c=PINK, a=1.0, size=40, scale=1.0, rot=0.0):
    """Price tag with a hole, centred on (x, y)."""
    if a <= 0.003:
        return
    cv.save()
    cv.translate(x, y)
    cv.rotate(rot)
    cv.scale(scale, scale)
    tw = max(text_w(label, size, "bold"), size * 1.6) + size * 1.4
    th = size * 1.7
    pts = [(-tw / 2, -th / 2), (tw / 2 - th * 0.35, -th / 2), (tw / 2, 0), (tw / 2 - th * 0.35, th / 2),
           (-tw / 2, th / 2), (-tw / 2, -th / 2)]
    draw_path(cv, poly(pts, True), c, 3, a, True, fill=c, fill_a=0.09)
    circle(cv, tw / 2 - th * 0.38, 0, size * 0.12, c, 2, a, False)
    text(cv, label, -th * 0.18, size * 0.36, size, c, a, "bold", glow=0.35)
    cv.restore()


def particles_from_rect(cv, x, y, w, h, t, c=GOLD, n=90, seed=1, a=1.0, rise=260):
    """Dissolve: dots drift up and out of a rectangle. t = 0..1 progress."""
    if t <= 0 or a <= 0.003:
        return
    rng = np.random.default_rng(seed)
    px = rng.uniform(x - w / 2, x + w / 2, n)
    py = rng.uniform(y - h / 2, y + h / 2, n)
    vx = rng.uniform(-60, 60, n)
    vy = -rng.uniform(rise * 0.4, rise, n)
    d = rng.uniform(0, 0.4, n)
    for i in range(n):
        u = clamp((t - d[i]) / 0.6)
        if u <= 0:
            continue
        al = a * (1 - u) * 0.9
        dot(cv, (px[i] + vx[i] * u, py[i] + vy[i] * u), 2.6 * (1 - u * 0.5), c, al)


def name_card(cv, x, y, year, name, sub=None, a=1.0, c=GOLD):
    text(cv, year, x, y, 54, c, a, "bold", glow=0.4)
    text(cv, name, x, y + 64, 42, WHITE, a, "semibold")
    if sub:
        text(cv, sub, x, y + 106, 26, GREY, a)


def quote_card(cv, x, y, quote_lines, author, a=1.0, chars=None, c=WHITE, size=46, hl=None, hl_a=0.0):
    """Centred serif-italic quote. hl = set of words to highlight in red (others dim by hl_a)."""
    lh = size * 1.45
    shown = chars
    y0 = y - (len(quote_lines) - 1) * lh / 2
    mw = max(text_w(s, size, "serifi") for s in quote_lines)
    text(cv, "“", x - mw / 2 - 50, y0 + 20, 140, GOLD, a * 0.6, "serif")
    for i, s in enumerate(quote_lines):
        yy = y0 + i * lh
        if hl:
            # draw word by word for highlighting
            f_w = text_w(s, size, "serifi")
            xx = x - f_w / 2
            for word in s.split(" "):
                ww = text_w(word + " ", size, "serifi")
                key = word.strip(",.").lower()
                isk = key in hl
                cc = RED if isk else c
                al = a if isk else a * (1 - hl_a * 0.7)
                text(cv, word, xx, yy, size, cc, al, "serifi", align="left", glow=0.5 if isk and hl_a > 0 else 0)
                xx += ww
        else:
            n = None
            if shown is not None:
                n = shown
                shown -= len(s) + 1
            text(cv, s, x, yy, size, c, a, "serifi", chars=n)
    text(cv, "— " + author, x, y0 + len(quote_lines) * lh + 20, 30, GOLD, a, "semibold")


def headers(cv, a=1.0, la=1.0, ra=1.0, y=250):
    """Debt | Inflation split-screen headers and divider."""
    text(cv, "DEBT", 480, y, 54, CYAN, a * la, "bold", glow=0.5)
    text(cv, "INFLATION", 1440, y, 54, RED, a * ra, "bold", glow=0.5)
    line(cv, (960, 200), (960, 980), (90, 95, 110), 2, a * 0.8, False)


def digits_spin(cv, x, y, n_digits, t, size=64, c=CYAN, a=1.0, lock=0.0, seed=0):
    """Rolling digit counter like a slot machine; 'lock' 0..1 freezes digits from the left."""
    s = ""
    rnd = (int(t * 24) * 7919 + seed * 104729)
    for i in range(n_digits):
        if i / n_digits < lock:
            d = (seed * 31 + i * 17) % 10
        else:
            d = (rnd // (i + 1) + i * 3) % 10
        s += str(d)
        if (n_digits - i - 1) % 3 == 0 and i != n_digits - 1:
            s += ","
    text(cv, "$" + s, x, y, size, c, a, "mono", glow=0.4)


def year_label(cv, x, y, year, a=1.0, c=PURPLE, size=64):
    text(cv, str(int(year)), x, y, size, c, a, "bold", glow=0.5)


# ------------------------------------------------------------------ data
# US CPI-U annual averages (1982-84 = 100); 2026 is an estimate.
CPI = {1913: 9.9, 1915: 10.1, 1917: 12.8, 1918: 15.1, 1919: 17.3, 1920: 20.0, 1921: 17.9, 1922: 16.8, 1925: 17.5,
       1929: 17.1, 1930: 16.7, 1931: 15.2, 1932: 13.7, 1933: 13.0, 1935: 13.7, 1940: 14.0, 1942: 16.3, 1945: 18.0,
       1946: 19.5, 1947: 22.3, 1948: 24.1, 1950: 24.1, 1955: 26.8, 1960: 29.6, 1965: 31.5, 1970: 38.8, 1973: 44.4,
       1975: 53.8, 1978: 65.2, 1980: 82.4, 1982: 96.5, 1985: 107.6, 1990: 130.7, 1995: 152.4, 2000: 172.2,
       2005: 195.3, 2008: 215.3, 2010: 218.1, 2015: 237.0, 2020: 258.8, 2021: 271.0, 2022: 292.7, 2023: 304.7,
       2024: 313.7, 2025: 322.0, 2026: 330.0}


def cpi_series(y0=1913, y1=2026, step=0.25):
    ks = sorted(CPI)
    ys = np.arange(y0, y1 + 1e-9, step)
    vals = np.interp(ys, ks, [CPI[k] for k in ks])
    return ys, vals


# Berlin bread price (marks per loaf), log-interpolated between widely cited points
BREAD = [(1922.95, 160), (1923.0, 250), (1923.5, 3465), (1923.7, 1_512_000), (1923.87, 200e9)]


def bread_price(x):
    xs = [p[0] for p in BREAD]
    ls = [math.log10(p[1]) for p in BREAD]
    return 10 ** float(np.interp(x, xs, ls))


def big_num(v):
    if v >= 1e12:
        return f"{v / 1e12:.1f} trillion"
    return f"{int(round(v)):,}"
