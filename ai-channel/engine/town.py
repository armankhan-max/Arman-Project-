"""Reusable sets: the perspective street, the wide town with the hill, the living room, the river view.

Static parts are rendered once into images (cached per process) and replayed every frame.
"""
import math

import numpy as np

from gfx import (W, H, HOUSE_COLS, ROOF_COLS, mix, sky, stars, hills, skyline, house, tree, lamp, datacenter, rect,
                 poly, glow, circle, line, shade_rect, linear, vgrad, raster, rrect, sun, moon)

VPX, VPY = 960, 540
_cache = {}


def cached(key, fn):
    if key not in _cache:
        _cache[key] = raster(fn)
    return _cache[key]


# ------------------------------------------------------------------ perspective street
def _street_houses(c, tod, lit, side, seed, t=0.0, cold=True):
    rng = np.random.default_rng(seed)
    ks = [0.16, 0.22, 0.30, 0.40, 0.53, 0.70, 0.92, 1.2]
    win = "#7fd0ff" if cold else "#ffd27a"
    night = tod in ("night", "dusk")
    for i, k in enumerate(ks):
        s = k
        yb = VPY + (1010 - VPY) * k
        hw = int(rng.integers(150, 200))
        hh = int(rng.integers(150, 230))
        gap = 250 * k + 330 * k
        if side < 0:
            x = VPX - gap - hw * s - 40 * k
        else:
            x = VPX + gap + 40 * k
        body = HOUSE_COLS[(i * 3 + seed) % len(HOUSE_COLS)]
        if night:
            body = mix(body, "#1b2448", 0.55)
        elif tod == "dawn":
            body = mix(body, "#3a3f5e", 0.3)
        house(c, x, yb, hw * s, hh * s, body=body, roof=ROOF_COLS[(i + seed) % 4], win=win, win_a=lit,
              seed=i + seed * 10, t=t)
        # tree between houses
        tx = x - 50 * k if side > 0 else x + hw * s + 50 * k
        tree(c, tx, yb + 6 * k, 1.1 * k, color=mix("#5e7454", "#26304f", 0.5 if night else 0.15),
             trunk="#3a3035", bare=(i % 3 == 1))


def street(tod="morning", lit=1.0, cold=True, seed=2, people=False):
    """Static perspective street (no animation). Animated window flicker is skipped on purpose."""
    key = ("street", tod, round(lit, 2), cold, seed)

    def draw(c):
        sky(c, tod, VPY + 20)
        if tod in ("night", "dusk"):
            stars(c, 0, 120, y1=VPY - 60, a=0.8 if tod == "night" else 0.35)
        hills(c, VPY + 10, 26, mix("#6e7591", "#1b2448", 0.6 if tod in ("night", "dusk") else 0.15), seed=4)
        skyline(c, VPY + 12, mix("#5d6482", "#141b3a", 0.6 if tod in ("night", "dusk") else 0.2), seed=9, hmin=10,
                hmax=60, wmin=14, wmax=30, x0=700, x1=1220, lights="#7fd0ff" if lit > 0.5 else None)
        datacenter(c, VPX + 200, VPY + 6, 0.32, 0.0, 1.0)
        # ground
        g = "#7c8a72" if tod not in ("night", "dusk") else "#2a3352"
        if tod == "dawn":
            g = "#5a6070"
        shade_rect(c, 0, VPY, W, H - VPY, linear(0, VPY, 0, H, [mix(g, "#c9c2b5", 0.3), g]))
        # sidewalks + road
        sw = "#b8b0a4" if tod not in ("night", "dusk") else "#3b4466"
        rd = "#6d6f7e" if tod not in ("night", "dusk") else "#272e4d"
        poly(c, [(VPX - 26, VPY), (VPX + 26, VPY), (W + 380, H), (-380, H)], sw)
        poly(c, [(VPX - 14, VPY), (VPX + 14, VPY), (1440, H), (480, H)], rd)
        # centre dashes
        for k in range(14):
            k1 = (k / 14) ** 1.6
            k2 = ((k + 0.45) / 14) ** 1.6
            y1, y2 = VPY + (H - VPY) * k1, VPY + (H - VPY) * k2
            poly(c, [(VPX - 1 - 6 * k1, y1), (VPX + 1 + 6 * k1, y1), (VPX + 1 + 6 * k2, y2), (VPX - 1 - 6 * k2, y2)],
                 "#d8d2c4", 0.55)
        _street_houses(c, tod, lit, -1, seed, cold=cold)
        _street_houses(c, tod, lit, 1, seed + 3, cold=cold)
        # lamps
        for k in (0.35, 0.6, 0.95):
            yb = VPY + (1010 - VPY) * k
            lamp(c, VPX - 270 * k - 40, yb, k * 1.3, on=1.0 if tod in ("night", "dusk", "dawn") else 0.0)
            lamp(c, VPX + 270 * k + 40, yb, k * 1.3, on=1.0 if tod in ("night", "dusk", "dawn") else 0.0)
        shade_rect(c, 0, VPY - 40, W, 120, linear(0, VPY - 40, 0, VPY + 80, ["#ffffff", "#ffffff"], None, [0, 0.0]))

    return cached(key, draw)


def street_y(k):
    return VPY + (1010 - VPY) * k


# ------------------------------------------------------------------ wide town (side view) with the hill
def wide_town(tod="morning", lit=1.0, dc_x=1380, dc_y=430, dc_s=1.0, seed=5):
    key = ("wide", tod, round(lit, 2), dc_x, dc_y, dc_s, seed)
    night = tod in ("night", "dusk")

    def draw(c):
        sky(c, tod, 760)
        if night:
            stars(c, 0, 140, y1=500, a=0.9 if tod == "night" else 0.3)
        hills(c, 560, 40, mix("#7a8098", "#1b2448", 0.6 if night else 0.2), seed=2)
        # the hill with the data centre
        p = []
        for x in range(0, W + 20, 20):
            y = dc_y + 40 + 0.00055 * (x - dc_x) ** 2
            p.append((x, min(y, 900)))
        poly(c, [(0, H)] + p + [(W, H)], mix("#6f7a74", "#1e2846", 0.6 if night else 0.25))
        datacenter(c, dc_x, dc_y + 40 + 2, dc_s, 0.0, 1.0)
        hills(c, 740, 24, mix("#7e8a76", "#243056", 0.6 if night else 0.2), seed=8)
        rng = np.random.default_rng(seed)
        x = -40
        i = 0
        while x < W + 40:
            hw = rng.uniform(150, 220)
            hh = rng.uniform(150, 230)
            body = HOUSE_COLS[i % len(HOUSE_COLS)]
            if night:
                body = mix(body, "#1b2448", 0.55)
            house(c, x, 900, hw, hh, body=body, roof=ROOF_COLS[i % 4], win="#7fd0ff", win_a=lit, seed=i)
            x += hw + rng.uniform(30, 90)
            if i % 2 == 0:
                tree(c, x - 25, 905, 1.0, color=mix("#5e7454", "#26304f", 0.5 if night else 0.1), trunk="#3a3035")
            i += 1
        ground = "#7c8a72" if not night else "#28314f"
        rect(c, 0, 900, W, H - 900, ground)
        rect(c, 0, 900, W, 14, mix(ground, "#000000", 0.15))
        rect(c, 0, 960, W, 60, "#b8b0a4" if not night else "#3b4466")

    return cached(key, draw)


# ------------------------------------------------------------------ living room
def room(tod="dawn", lamp_on=True):
    key = ("room", tod, lamp_on)

    def draw(c):
        vgrad(c, 0, 0, W, H, "#4a4660", "#3a364d")
        # window
        wx, wy, ww, wh = 1180, 170, 460, 420
        c.save()
        c.clipRect(__import__("skia").Rect.MakeXYWH(wx, wy, ww, wh))
        sky(c, tod, wy + wh, wx, ww)
        hills(c, wy + wh - 60, 20, "#5f6681", seed=3, x0=wx, x1=wx + ww)
        skyline(c, wy + wh - 40, "#4a516e", seed=4, x0=wx, x1=wx + ww, hmin=40, hmax=150, lights="#7fd0ff")
        datacenter(c, wx + ww * 0.7, wy + wh - 120, 0.35, 0.0, 1.0)
        c.restore()
        rect(c, wx - 18, wy - 18, ww + 36, 18, "#2a2638")
        rect(c, wx - 18, wy + wh, ww + 36, 26, "#2a2638")
        rect(c, wx - 18, wy, 18, wh, "#2a2638")
        rect(c, wx + ww, wy, 18, wh, "#2a2638")
        rect(c, wx + ww / 2 - 6, wy, 12, wh, "#2a2638")
        # light pool from window
        poly(c, [(wx, wy + wh), (wx + ww, wy + wh), (wx + ww - 200, 1000), (wx - 420, 1000)], "#c3a99b", 0.07)
        # floor
        vgrad(c, 0, 860, W, H - 860, "#2c2838", "#1f1c2a")
        rect(c, 0, 856, W, 8, "#24202f")
        # shelf with old things
        rect(c, 160, 360, 420, 14, "#2a2638")
        for k, col in enumerate(("#9a5a50", "#5b6a8a", "#c4a46a", "#4f7a78")):
            rect(c, 190 + k * 44, 300, 32, 60, col)
        circle(c, 470, 330, 30, "#c9c2b5")
        circle(c, 470, 330, 22, "#3a364d")
        # table
        rect(c, 520, 700, 640, 22, "#5a4038")
        rect(c, 560, 722, 18, 140, "#4a3430")
        rect(c, 1100, 722, 18, 140, "#4a3430")
        if lamp_on:
            glow(c, 300, 560, 300, "#ffcf8a", 0.16)
            rect(c, 296, 600, 8, 260, "#2a2638")
            poly(c, [(250, 600), (350, 600), (325, 530), (275, 530)], "#d9b98a")

    return cached(key, draw)


# ------------------------------------------------------------------ river view (two towns)
def river(tod="dusk"):
    key = ("river", tod)

    def draw(c):
        sky(c, tod, 640)
        stars(c, 0, 80, y1=380, a=0.4)
        sun(c, 1500, 560, 60, "#ffd9a0", 0.9, "#ff9a5a")
        hills(c, 600, 30, "#5a4a6a", seed=6)
        # other town (warm, prosperous)
        skyline(c, 640, "#6a4a5a", seed=21, x0=1000, x1=1920, hmin=40, hmax=150, wmin=30, wmax=70, lights="#ffd27a")
        rect(c, 980, 636, 940, 30, "#5a4256")
        # river
        shade_rect(c, 0, 660, W, 120, linear(0, 660, 0, 780, ["#c47a6a", "#2d2f55"]))
        for k in range(26):
            y = 675 + k * 4.2
            line(c, 200 + (k * 137) % 1400, y, 260 + (k * 137) % 1400 + 40 * (k % 3), y, "#ffd0a0", 1.5)
        # our bank (cold)
        rect(c, 0, 770, W, H - 770, "#22294a")
        rng = np.random.default_rng(4)
        x = -20
        i = 0
        while x < 980:
            hw, hh = rng.uniform(120, 170), rng.uniform(120, 190)
            house(c, x, 900, hw, hh, body=mix(HOUSE_COLS[i % 8], "#1b2448", 0.6), roof="#1a2038", win="#7fd0ff",
                  win_a=0.9, seed=i)
            x += hw + rng.uniform(20, 60)
            i += 1
        rect(c, 0, 900, W, H - 900, "#1e2542")

    return cached(key, draw)
