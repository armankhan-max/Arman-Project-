"""Reusable line-art props: atoms, hands, walls, people, stars, planets, icons."""
import math
import random

import numpy as np

from engine import (CYAN, GOLD, PINK, VIOLET, ORANGE, GREEN, RED, WHITE, GREY, DIM, W, H,
                    clamp, lerp, ease_out, ease_in_out, back_out, ramp, mix)


class Sc:
    """Scene timing helper: sentence start times relative to the scene start."""

    def __init__(self, dur, starts, ends):
        self.dur, self.st, self.en = dur, starts, ends

    def s(self, i):
        if i < len(self.st):
            return self.st[i]
        return self.dur

    def e(self, i):
        return self.en[min(i, len(self.en) - 1)]

    def p(self, t, i, d=0.8, off=0.0, fn=ease_out):
        return ramp(t, self.s(i) + off, d, fn)

    def frac(self, t, i):
        """progress through sentence i (0..1)."""
        a, b = self.s(i), self.e(i)
        return clamp((t - a) / max(0.01, b - a))


# ------------------------------------------------------------------ atoms
def nucleus(g, x, y, r=7, a=1.0, c=GOLD):
    g.glow_dot(x, y, r, c, a, halo=4.5)


def electron(g, x, y, r=6, a=1.0, c=CYAN):
    g.glow_dot(x, y, r, c, a, halo=4.0)


def atom_cloud(g, x, y, R, t, a=1.0, c=CYAN, nc=GOLD, nr=None, seed=0, dots=40, sharp=1.0):
    """quantum picture: soft probability cloud + flickering sample points + tiny nucleus."""
    if a <= 0:
        return
    g.radial(x, y, R, c, 0.32 * a, stops=(0.0, 0.45, 1.0), alphas=(0.55, 0.25, 0.0))
    rng = random.Random(seed * 1000 + int(t * 14))
    for _ in range(dots):
        rr = abs(rng.gauss(0, R * 0.38))
        if rr > R:
            continue
        ang = rng.uniform(0, 6.283)
        g.fill_circle(x + rr * math.cos(ang), y + rr * math.sin(ang), 1.6, mix(c, WHITE, 0.4), 0.6 * a)
    nucleus(g, x, y, nr if nr else max(2.5, R * 0.06), a * sharp, nc)


def atom_orbits(g, x, y, R, t, a=1.0, c=CYAN, nc=GOLD, n=3, speed=1.0, rot0=0.0):
    """the classic (wrong) 'solar system' atom."""
    for k in range(n):
        rot = rot0 + k * 180 / n
        g.ellipse(x, y, R, R * 0.34, c, 1.6, a * 0.6, glow=0.5, rot=rot)
        ph = t * speed * (1.4 + 0.3 * k) + k * 2.1
        ex, ey = R * math.cos(ph), R * 0.34 * math.sin(ph)
        rr = math.radians(rot)
        electron(g, x + ex * math.cos(rr) - ey * math.sin(rr), y + ex * math.sin(rr) + ey * math.cos(rr), 5, a, c)
    nucleus(g, x, y, R * 0.09, a, nc)


def pudding(g, x, y, R, t, a=1.0):
    g.circle(x, y, R, PINK, 2.5, a, fill=PINK, fill_a=0.10 * a)
    g.radial(x, y, R, PINK, 0.25 * a)
    rng = random.Random(4)
    for _ in range(9):
        ang, rr = rng.uniform(0, 6.28), R * math.sqrt(rng.uniform(0.02, 0.8))
        ex = x + rr * math.cos(ang) + 3 * math.sin(t * 2 + ang)
        ey = y + rr * math.sin(ang) + 3 * math.cos(t * 1.7 + ang)
        electron(g, ex, ey, 5, a)
        g.text("−", ex, ey - 12, 18, CYAN, a * 0.8)


# ------------------------------------------------------------------ hand, wall, people
def wall(g, x, y, w, h, a=1.0, c=ORANGE, brick=60):
    g.rect(x, y, w, h, c, 2.5, a, fill=c, fill_a=0.05 * a)
    rows = int(h // (brick * 0.5))
    for r in range(1, rows):
        yy = y + r * brick * 0.5
        if yy >= y + h - 2:
            break
        g.line(x, yy, x + w, yy, c, 1.2, a * 0.5, glow=0)
    for r in range(rows):
        off = (brick / 2) if r % 2 else 0
        xx = x + off + brick
        while xx < x + w - 2:
            y0 = y + r * brick * 0.5
            g.line(xx, y0, xx, min(y + h, y0 + brick * 0.5), c, 1.2, a * 0.5, glow=0)
            xx += brick


def arm_hand(g, tipx, cy, s=1.0, a=1.0, c=CYAN):
    """forearm coming from the left, flat open hand pressing to the right; tipx = palm x."""
    pts_top = [(tipx - 620 * s, cy - 40 * s), (tipx - 150 * s, cy - 34 * s), (tipx - 95 * s, cy - 70 * s)]
    pts_bot = [(tipx - 620 * s, cy + 52 * s), (tipx - 160 * s, cy + 50 * s), (tipx - 90 * s, cy + 92 * s)]
    g.poly(pts_top, c, 3, a)
    g.poly(pts_bot, c, 3, a)
    # palm (vertical, pressed flat)
    g.poly([(tipx - 95 * s, cy - 70 * s), (tipx - 40 * s, cy - 130 * s), (tipx, cy - 140 * s),
            (tipx, cy + 120 * s), (tipx - 90 * s, cy + 92 * s)], c, 3, a)
    # finger lines
    for k, fy in enumerate((-140, -70, 0, 60)):
        g.line(tipx - 8 * s, cy + fy * s + 18 * s, tipx - 70 * s, cy + fy * s + 30 * s, c, 1.6, a * 0.6, glow=0.3)
    # thumb
    g.poly([(tipx - 95 * s, cy - 70 * s), (tipx - 70 * s, cy - 110 * s), (tipx - 30 * s, cy - 150 * s)], c, 2.5, a * 0.8)


def stick(g, x, y, s=1.0, c=CYAN, a=1.0, wave=0.0, sit=False):
    """stick person standing with feet at (x, y)."""
    hy = y - 150 * s
    g.circle(x, hy, 18 * s, c, 2.6, a)
    if sit:
        g.line(x, hy + 18 * s, x, y - 70 * s, c, 2.6, a)
        g.poly([(x, y - 70 * s), (x + 55 * s, y - 70 * s), (x + 55 * s, y)], c, 2.6, a)
        g.poly([(x, y - 70 * s), (x + 45 * s, y - 66 * s), (x + 50 * s, y)], c, 2.6, a)
        g.poly([(x, hy + 45 * s), (x + 38 * s, y - 85 * s)], c, 2.6, a)
        return
    g.line(x, hy + 18 * s, x, y - 60 * s, c, 2.6, a)
    g.line(x, y - 60 * s, x - 22 * s, y, c, 2.6, a)
    g.line(x, y - 60 * s, x + 22 * s, y, c, 2.6, a)
    g.line(x, hy + 45 * s, x - 30 * s, y - 70 * s, c, 2.6, a)
    ang = -0.6 - 0.5 * math.sin(wave * 6) if wave else 0.9
    g.line(x, hy + 45 * s, x + 40 * s * math.cos(ang), hy + 45 * s + 40 * s * math.sin(ang) + 25 * s * (not wave), c, 2.6, a)


def chair(g, x, y, s=1.0, c=GOLD, a=1.0):
    g.poly([(x - 10 * s, y - 165 * s), (x - 10 * s, y)], c, 2.6, a)
    g.poly([(x - 10 * s, y - 70 * s), (x + 75 * s, y - 70 * s), (x + 75 * s, y)], c, 2.6, a)


# ------------------------------------------------------------------ cosmos
def sun(g, x, y, r, t, a=1.0, c=GOLD):
    g.radial(x, y, r * 3.2, c, 0.35 * a)
    g.radial(x, y, r * 1.3, mix(c, WHITE, 0.3), 0.9 * a, stops=(0, 0.7, 1), alphas=(1, 0.8, 0))
    g.circle(x, y, r, mix(c, WHITE, 0.4), 2, a * 0.9)


def earth(g, x, y, r, a=1.0, t=0.0, c=CYAN):
    g.circle(x, y, r, c, 2.4, a, fill=(20, 60, 90), fill_a=0.5 * a)
    for k in range(1, 3):
        g.line(x - r * math.sqrt(1 - (k / 3) ** 2), y - r * k / 3, x + r * math.sqrt(1 - (k / 3) ** 2), y - r * k / 3, c, 1, a * 0.35, glow=0)
        g.line(x - r * math.sqrt(1 - (k / 3) ** 2), y + r * k / 3, x + r * math.sqrt(1 - (k / 3) ** 2), y + r * k / 3, c, 1, a * 0.35, glow=0)
    for k in range(3):
        ph = (t * 0.2 + k / 3) % 1.0
        rx = r * math.cos(ph * math.pi)
        g.ellipse(x, y, abs(rx) + 0.1, r, c, 1, a * 0.3, glow=0)


def black_hole(g, x, y, r, t, a=1.0):
    g.radial(x, y, r * 3, ORANGE, 0.35 * a)
    g.ellipse(x, y, r * 2.4, r * 0.5, GOLD, 4, a, rot=-8)
    g.fill_circle(x, y, r, (0, 0, 0), a)
    g.circle(x, y, r * 1.05, ORANGE, 2, a * 0.8)
    g.arc(x, y - r * 0.05, r * 1.35, 190, 350, GOLD, 3, a * 0.8)


def sugar_cube(g, x, y, s, a=1.0, c=WHITE, glow=1.0):
    """isometric cube line drawing centred at x,y."""
    dx, dy = s * 0.87, s * 0.5
    top = [(x, y - s), (x + dx, y - s + dy), (x, y - s + 2 * dy), (x - dx, y - s + dy)]
    g.poly(top + [top[0]], c, 2.5, a, glow, fill=c, fill_a=0.10 * a)
    g.poly([(x - dx, y - s + dy), (x - dx, y + dy), (x, y + 2 * dy), (x + dx, y + dy), (x + dx, y - s + dy)], c, 2.5, a, glow,
           fill=c, fill_a=0.05 * a)
    g.line(x, y - s + 2 * dy, x, y + 2 * dy, c, 2.5, a, glow)


def check(g, x, y, s=1.0, c=GREEN, a=1.0, p=1.0):
    g.partial([(x - 18 * s, y), (x - 5 * s, y + 14 * s), (x + 20 * s, y - 16 * s)], p, c=c, w=4, a=a)


def cross(g, x, y, s=1.0, c=PINK, a=1.0, p=1.0):
    g.partial([(x - 16 * s, y - 16 * s), (x + 16 * s, y + 16 * s)], p * 2, c=c, w=4, a=a)
    g.partial([(x + 16 * s, y - 16 * s), (x - 16 * s, y + 16 * s)], p * 2 - 1, c=c, w=4, a=a)


def bar(g, x, y, w, frac, c=CYAN, a=1.0, label=None, value=None, lc=None):
    g.line(x, y, x + w, y, DIM, 2, a, glow=0)
    if frac > 0.002:
        g.line(x, y, x + w * clamp(frac), y, c, 5, a)
    if label:
        g.text(label, x - 20, y + 8, 26, lc or c, a, align="right")
    if value:
        g.text(value, x + w + 24, y + 8, 26, WHITE, a, align="left")


def year(g, s, x, y, a=1.0, sub=None, c=GOLD, size=110):
    g.text(s, x, y, size, c, a, weight=600, glow=0.6)
    if sub:
        g.text(sub, x, y + 60, 32, WHITE, a * 0.9)


def wavy(g, x1, y1, x2, y2, amp=8, n=6, c=PINK, w=2.5, a=1.0, ph=0.0, frac=1.0):
    L = math.dist((x1, y1), (x2, y2))
    ang = math.atan2(y2 - y1, x2 - x1)
    pts = []
    steps = 60
    for i in range(steps + 1):
        u = i / steps
        d = amp * math.sin(u * n * 2 * math.pi + ph)
        px, py = lerp(x1, x2, u), lerp(y1, y2, u)
        pts.append((px - d * math.sin(ang), py + d * math.cos(ang)))
    g.partial(pts, frac, c=c, w=w, a=a)


def bell(g, x, y, s=1.0, c=GOLD, a=1.0, swing=0.0):
    g.push(rot=swing, cx=x, cy=y - 40 * s)
    g.poly([(x - 36 * s, y + 20 * s), (x - 28 * s, y - 10 * s), (x - 26 * s, y - 40 * s), (x - 10 * s, y - 56 * s),
            (x + 10 * s, y - 56 * s), (x + 26 * s, y - 40 * s), (x + 28 * s, y - 10 * s), (x + 36 * s, y + 20 * s)], c, 3, a, close=True)
    g.circle(x, y + 30 * s, 7 * s, c, 3, a)
    g.circle(x, y - 64 * s, 6 * s, c, 2.5, a)
    g.pop()


def rng_points(n, seed, x0, y0, x1, y1):
    r = random.Random(seed)
    return [(r.uniform(x0, x1), r.uniform(y0, y1)) for _ in range(n)]
