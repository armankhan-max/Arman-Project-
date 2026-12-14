"""Navy 'briefing' maps from Natural Earth (public domain)."""
import skia, numpy as np, math, functools, os
import shapefile
from core import W, H, S, C, paint, clamp, lerp, e_out, e_io, prog, font, text, cap_height
from style import (ORANGE, RED, CYAN, WHITE, GRAYT, F_title, F_mono, tracked, pin, label, smooth, glow_line)

OCEAN = '#1B2838'
LAND = '#0B1117'
BORDER = '#3B4C5E'
HL_FILL = '#4B2D0F'
HL_LINE = '#E39A3B'

def merc(lat):
    lat = max(-85, min(85, lat))
    return math.degrees(math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)))

@functools.lru_cache(None)
def countries(res='50m'):
    sf = shapefile.Reader(f'{S}/assets/geo/ne_{res}_admin_0_countries/ne_{res}_admin_0_countries.shp', encoding='latin1')
    flds = [f[0] for f in sf.fields[1:]]
    out = []
    for sr in sf.iterShapeRecords():
        rec = dict(zip(flds, sr.record))
        iso = rec.get('ADM0_A3') or rec.get('ISO_A3')
        shp = sr.shape
        pts = shp.points; parts = list(shp.parts) + [len(pts)]
        p = skia.Path()
        for a, b in zip(parts[:-1], parts[1:]):
            ring = pts[a:b]
            if len(ring) < 3: continue
            p.moveTo(ring[0][0], -merc(ring[0][1]))
            for x, y in ring[1:]:
                p.lineTo(x, -merc(y))
            p.close()
        out.append((iso, rec.get('NAME', ''), p))
    return out

class View:
    def __init__(self, lon, lat, wdeg):
        self.lon, self.my, self.wdeg = lon, merc(lat), wdeg
        self.s = W / wdeg
    def xy(self, lon, lat):
        return W / 2 + (lon - self.lon) * self.s, H / 2 + (-merc(lat) + self.my) * self.s
    def matrix(self):
        m = skia.Matrix()
        m.setScaleTranslate(self.s, self.s, W / 2 - self.lon * self.s, H / 2 + self.my * self.s)
        return m

def lerp_view(v0, v1, k):
    lon = lerp(v0[0], v1[0], k); lat = lerp(v0[1], v1[1], k)
    # zoom interpolates geometrically
    wdeg = math.exp(lerp(math.log(v0[2]), math.log(v1[2]), k))
    return View(lon, lat, wdeg)

def draw_base(c, v, hl=(), hl_a=255, res=None, graticule=True, land=LAND, ocean=OCEAN, border=BORDER, hl2=()):
    c.clear(C(ocean))
    if res is None: res = '10m' if v.wdeg < 9 else '50m'
    m = v.matrix()
    scr = skia.Rect.MakeXYWH(-50, -50, W + 100, H + 100)
    pf = paint(land); pb = paint(border, 255, 'stroke', 1.3)
    hlp = []
    for iso, name, p in countries(res):
        q = skia.Path(p); q.transform(m)
        if not skia.Rect.Intersects(q.getBounds(), scr): continue
        c.drawPath(q, pf); c.drawPath(q, pb)
        if iso in hl or iso in hl2: hlp.append((iso, q))
    for iso, q in hlp:
        col_f, col_l = (HL_FILL, HL_LINE) if iso in hl else ('#3A1512', RED)
        c.drawPath(q, paint(col_f, hl_a * 0.95))
        c.drawPath(q, paint(col_l, hl_a * 0.5, 'stroke', 6, blur=6))
        c.drawPath(q, paint(col_l, hl_a, 'stroke', 2.2))
    if graticule:
        pg = paint('#FFFFFF', 10, 'stroke', 1)
        step = 10 if v.wdeg > 40 else (5 if v.wdeg > 12 else 1)
        lon0 = math.floor((v.lon - v.wdeg) / step) * step
        for lo in np.arange(lon0, v.lon + v.wdeg, step):
            x, _ = v.xy(lo, 0); c.drawLine(x, 0, x, H, pg)
        for la in np.arange(-80, 81, step):
            _, y = v.xy(0, la)
            if -10 < y < H + 10: c.drawLine(0, y, W, y, pg)

def plane_path(sz=12):
    p = skia.Path()
    pts = [(0, -1.0), (0.12, -0.55), (0.12, -0.2), (0.95, 0.25), (0.95, 0.4), (0.12, 0.15), (0.1, 0.7), (0.38, 0.92), (0.38, 1.0),
           (0, 0.88), (-0.38, 1.0), (-0.38, 0.92), (-0.1, 0.7), (-0.12, 0.15), (-0.95, 0.4), (-0.95, 0.25), (-0.12, -0.2), (-0.12, -0.55)]
    p.moveTo(pts[0][0] * sz, pts[0][1] * sz)
    for x, y in pts[1:]: p.lineTo(x * sz, y * sz)
    p.close(); return p

def b2_path(sz=40):
    """B-2 style flying wing planform, nose up (-y)"""
    pts = [(0, -0.42), (1.0, 0.22), (0.86, 0.34), (0.66, 0.22), (0.46, 0.34), (0.26, 0.22), (0.0, 0.36),
           (-0.26, 0.22), (-0.46, 0.34), (-0.66, 0.22), (-0.86, 0.34), (-1.0, 0.22)]
    p = skia.Path(); p.moveTo(pts[0][0] * sz, pts[0][1] * sz)
    for x, y in pts[1:]: p.lineTo(x * sz, y * sz)
    p.close(); return p

def ship_path(sz=26):
    """carrier top-down: long hull, angled deck"""
    pts = [(0, -1.0), (0.16, -0.7), (0.2, 0.9), (0.12, 1.0), (-0.12, 1.0), (-0.2, 0.9), (-0.24, 0.1), (-0.34, -0.25), (-0.18, -0.45)]
    p = skia.Path(); p.moveTo(pts[0][0] * sz, pts[0][1] * sz)
    for x, y in pts[1:]: p.lineTo(x * sz, y * sz)
    p.close(); return p

def draw_icon(c, path, x, y, heading_deg, color=WHITE, a=255, scale=1.0, glow=True):
    c.save(); c.translate(x, y); c.rotate(heading_deg); c.scale(scale, scale)
    if glow: c.drawPath(path, paint(color, a * 0.5, blur=5))
    c.drawPath(path, paint(color, a))
    c.restore()

def bez(a, b, curve, k):
    (x0, y0), (x1, y1) = a, b
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = x1 - x0, y1 - y0
    qx, qy = mx - dy * curve, my + dx * curve
    x = (1 - k) ** 2 * x0 + 2 * (1 - k) * k * qx + k * k * x1
    y = (1 - k) ** 2 * y0 + 2 * (1 - k) * k * qy + k * k * y1
    return x, y

def route(c, v, a_ll, b_ll, k, color=ORANGE, a=255, curve=0.18, dash=True, width=2.6, icon=None, icon_scale=1.0, head=True, trail=None):
    """animated route from a to b, k=progress 0..1"""
    if k <= 0: return None
    A = v.xy(*a_ll); B = v.xy(*b_ll)
    n = 60
    k0 = 0.0 if trail is None else max(0.0, k - trail)
    pts = [bez(A, B, curve, k0 + (k - k0) * i / n) for i in range(n + 1)]
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    pp = paint(color, a, 'stroke', width)
    if dash: pp.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
    c.drawPath(p, pp)
    hx, hy = pts[-1]
    px, py = pts[-3] if len(pts) > 3 else pts[0]
    ang = math.degrees(math.atan2(hy - py, hx - px)) + 90
    if icon is not None:
        draw_icon(c, icon, hx, hy, ang, WHITE, a, icon_scale)
    elif head and k < 1:
        c.drawCircle(hx, hy, 4.5, paint(color, a))
        c.drawCircle(hx, hy, 12, paint(color, a * 0.5, blur=8))
    return hx, hy

def burst(c, x, y, k, color='#FFD9A0', a=255, r=34):
    """interception / impact flash"""
    if k <= 0 or k >= 1: return
    c.drawCircle(x, y, r * (0.3 + 0.9 * e_out(k)), paint(color, a * (1 - k) * 0.9, blur=10))
    c.drawCircle(x, y, r * 0.35 * (1 - k), paint('#FFFFFF', a * (1 - k)))
    c.drawCircle(x, y, r * (0.4 + 1.2 * e_out(k)), paint(color, a * (1 - k) * 0.7, 'stroke', 2))
