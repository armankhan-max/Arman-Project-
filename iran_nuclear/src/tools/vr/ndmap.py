"""Dark navy Natural Earth maps with animated pins, routes, missile arcs and ships."""
import json, math, functools, os, hashlib
import numpy as np, skia
from core import *
from ndstyle import *

GEO = f'{S}/assets/geo'
OCEAN = '#17293B'; LAND = '#0E141B'; BORD = '#2B3846'; COAST = '#3A5068'

def merc_y(lat):
    lat = max(-85, min(85, lat))
    return math.degrees(math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)))

@functools.lru_cache(None)
def countries(res):
    d = json.load(open(f'{GEO}/ne_{res}_admin_0_countries.geojson'))
    out = {}
    for f in d['features']:
        pr = f['properties']
        iso = pr.get('ADM0_A3') or pr.get('ISO_A3')
        g = f['geometry']
        polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        path = skia.Path()
        for poly in polys:
            for ring in poly:
                for k, (x, y) in enumerate(ring):
                    yy = merc_y(y)
                    if k == 0: path.moveTo(x, -yy)
                    else: path.lineTo(x, -yy)
                path.close()
        out.setdefault(iso, skia.Path()).addPath(path)
    return out

PINS = {
 'tehran': (51.389, 35.689, 'TEHRAN'), 'isfahan': (51.67, 32.65, 'ISFAHAN'), 'natanz': (51.727, 33.724, 'NATANZ'),
 'fordow': (50.996, 34.885, 'FORDOW'), 'qom': (50.88, 34.64, 'QOM'), 'bushehr': (50.89, 28.83, 'BUSHEHR'), 'arak': (49.24, 34.37, 'ARAK'),
 'mashhad': (59.6, 36.3, 'MASHHAD'), 'shiraz': (52.53, 29.59, 'SHIRAZ'), 'bandarabbas': (56.27, 27.18, 'BANDAR ABBAS'),
 'ahvaz': (48.67, 31.32, 'AHVAZ'), 'kharg': (50.32, 29.25, 'KHARG ISLAND'), 'aludeid': (51.315, 25.118, 'AL UDEID'),
 'alisalem': (47.52, 29.35, 'ALI AL SALEM'), 'aldhafra': (54.55, 24.25, 'AL DHAFRA'), 'bahrain5': (50.6, 26.21, 'FIFTH FLEET HQ'),
 'shuaiba': (48.13, 29.04, 'CAMP ARIFJAN'), 'muwaffaq': (36.78, 31.83, 'MUWAFFAQ SALTI AB'), 'raslaffan': (51.55, 25.91, 'RAS LAFFAN'),
 'telaviv': (34.78, 32.08, 'TEL AVIV'), 'haifa': (34.99, 32.79, 'HAIFA'), 'beersheba': (34.79, 31.25, 'BEERSHEBA'),
 'whiteman': (-93.55, 38.73, 'WHITEMAN AFB'), 'doral': (-80.34, 25.81, 'DORAL'), 'islamabad': (73.05, 33.68, 'ISLAMABAD'),
 'versailles': (2.12, 48.80, 'VERSAILLES'), 'galle': (80.22, 6.03, 'GALLE'), 'nakhchivan': (45.41, 39.21, 'NAKHCHIVAN'),
 'hengam': (55.88, 26.65, 'HENGAM ISLAND'), 'un': (-73.97, 40.75, 'UN HEADQUARTERS'), 'pickaxe': (51.735, 33.705, 'PICKAXE MTN'),
 'jask': (57.77, 25.64, 'JASK'), 'vienna': (16.37, 48.21, 'VIENNA · IAEA'), 'washington': (-77.04, 38.9, 'WASHINGTON'), 'diego': (72.42, -7.31, 'DIEGO GARCIA'),
}
VIEWS = {
 'iran': (53.5, 32.4, 23), 'gulf': (52.0, 27.3, 15), 'hormuz': (56.9, 25.9, 6.2), 'mideast': (46.5, 29.0, 40),
 'israel_iran': (43.5, 32.0, 27), 'israel': (35.0, 31.6, 5.2), 'iran_iraq': (48.0, 33.0, 22), 'us_fl': (-81.0, 26.8, 11),
 'us_mo': (-92.0, 38.0, 26), 'us': (-97.0, 38.0, 62), 'us_ny': (-74.0, 40.7, 5.5), 'pacific': (205.0, 27.0, 150),
 'atlantic': (-20.0, 33.0, 160), 'kuwait': (47.9, 29.3, 4.2), 'qatar': (51.3, 25.4, 3.2), 'jordan': (36.6, 31.3, 6.5),
 'pak': (64.0, 30.5, 26), 'pak_iran': (60.0, 30.0, 30), 'europe_fr': (2.5, 48.5, 12), 'world_oil': (55.0, 22.0, 150),
 'range': (45.0, 38.0, 75), 'world_nk': (75.0, 28.0, 210), 'indian': (68.0, 4.0, 52), 'caucasus': (46.0, 38.8, 10),
 'lebanon': (35.7, 33.3, 3.6), 'uae_coast': (56.2, 25.3, 3.8), 'world_iaea': (34.0, 40.0, 72),
}
VIEW_PINS = {'us_fl': ['doral'], 'world_iaea': ['vienna'], 'europe_fr': ['versailles'], 'us_ny': ['un']}

R = {
 'rising_lion': [[(34.9, 31.9), (39, 33.6), (45, 34.6), (51.39, 35.69)], [(34.9, 31.6), (40, 32.5), (46, 33.2), (51.73, 33.72)],
                 [(35.0, 32.3), (40, 34.2), (45.5, 35.2), (50.99, 34.88)]],
 'decoy': [[(266.45, 38.73), (240, 36), (215, 30), (185, 22), (144.79, 13.44)]],
 'midnight_hammer': [[(-93.55, 38.73), (-75, 36.5), (-50, 35.5), (-25, 36.5), (-6, 36.0), (12, 35.5), (30, 33.5), (42, 33.8), (50.99, 34.88)]],
 'oil_flows': [[(56.4, 26.5), (58.5, 24.0), (62, 21), (72, 15), (80, 6.5), (95, 6), (105, 4), (112, 12), (121, 25)],
               [(56.4, 26.5), (58.5, 24.0), (60, 20), (55, 14), (45, 12.6), (42.5, 14.5), (38, 21), (33.5, 27.5), (32.5, 30), (30, 33), (20, 35), (5, 37.5)],
               [(56.4, 26.5), (58.5, 24.0), (62, 21), (70, 19.5), (72.8, 19.0)]],
}
AR = {
 'iran_israel': [((47.0, 34.2), (34.8, 32.1)), ((48.3, 33.2), (35.0, 32.8)), ((46.5, 35.6), (34.8, 31.25)), ((49.0, 34.0), (34.9, 32.5)), ((47.5, 32.6), (35.1, 31.8))],
 'iran_qatar': [((52.2, 28.6), (51.315, 25.118)), ((53.4, 27.8), (51.31, 25.12)), ((51.6, 29.0), (51.32, 25.11))],
 'tomahawks': [((61.5, 22.2), (51.67, 32.65)), ((61.2, 22.5), (51.67, 32.66)), ((61.8, 22.0), (51.66, 32.64)), ((61.0, 22.7), (51.68, 32.65))],
 'bases4': [((51.5, 28.9), (51.315, 25.118)), ((49.3, 30.6), (47.52, 29.35)), ((55.0, 27.3), (54.55, 24.25)), ((51.0, 29.1), (50.6, 26.21))],
 'iran_kuwait': [((49.5, 30.9), (47.9, 29.1)), ((49.9, 30.5), (47.6, 29.3))],
 'retaliation_all': [((47.0, 34.2), (34.8, 32.1)), ((48.3, 33.2), (35.0, 32.8)), ((49.3, 30.6), (47.52, 29.35)), ((51.0, 29.1), (50.6, 26.21)),
                     ((51.5, 28.9), (51.315, 25.118)), ((55.0, 27.3), (54.55, 24.25)), ((50.0, 30.0), (46.7, 24.7)), ((46.0, 34.5), (36.78, 31.83)), ((46.5, 35.5), (44.0, 36.2))],
 'region_all': [((34.9, 31.9), (51.39, 35.69)), ((60.0, 22.0), (51.7, 33.7)), ((47.0, 34.2), (34.8, 32.1)), ((51.5, 28.9), (51.315, 25.118)), ((34.9, 31.6), (51.0, 34.9)), ((49.3, 30.6), (47.52, 29.35))],
}

def ships_def(kind):
    """list of (lon,lat,kind,extra)"""
    rng = np.random.default_rng(abs(hash(kind)) % 9999)
    out = []
    if kind in ('hormuz', 'attack8'):
        pts = [(56.0, 26.45), (56.45, 26.55), (56.75, 26.2), (56.2, 26.05), (55.6, 26.2), (57.0, 25.95), (55.3, 26.4), (56.9, 26.6)]
        for i, (x, y) in enumerate(pts): out.append((x, y, 'tanker', {'hit': 0.6 + i * 0.45, 'ang': -25}))
    elif kind in ('attack', 'attack2'):
        pts = [(56.1, 26.4), (56.7, 26.15), (55.6, 26.25)][:3 if kind == 'attack' else 2]
        for i, (x, y) in enumerate(pts): out.append((x, y, 'tanker', {'hit': 0.8 + i * 0.9, 'ang': -25}))
    elif kind == 'stalled':
        for i in range(34):
            out.append((rng.uniform(51.5, 55.6), rng.uniform(24.6, 26.3), 'tanker', {'ang': rng.uniform(-60, 60), 'gray': True}))
    elif kind == 'flowing':
        for i in range(12):
            out.append((0, 0, 'mover', {'ph': i / 12, 'dir': 1 if i % 2 else -1}))
    elif kind in ('blockade', 'warships'):
        for i, (x, y) in enumerate([(57.6, 24.9), (58.2, 25.1), (58.8, 24.75), (59.3, 24.3), (57.9, 24.3)]):
            out.append((x, y, 'warship', {'ang': 10 if kind == 'blockade' else -30}))
        if kind == 'blockade':
            out.append((0, 0, 'line', {'pts': [(57.0, 25.5), (58.0, 25.3), (59.0, 24.9), (59.8, 24.2)], 'label': 'US NAVAL BLOCKADE'}))
    elif kind == 'carriers':
        for (x, y) in [(61.5, 22.5), (63.5, 20.8), (59.8, 21.0)]: out.append((x, y, 'carrier', {}))
    elif kind == 'buildup':
        for (x0, y0, x1, y1) in [(68, 12, 61.0, 21.5), (24, 33.4, 32.5, 33.2), (70, 9, 63.0, 19.5)]:
            out.append((x0, y0, 'carrier', {'to': (x1, y1)}))
    return out

def hormuz_lane(ph, d):
    pts = [(54.6, 26.0), (55.6, 26.25), (56.3, 26.55), (56.75, 26.3), (57.2, 25.6), (57.8, 25.0)]
    if d < 0: pts = pts[::-1]
    k = ph * (len(pts) - 1); i = min(int(k), len(pts) - 2); f = k - i
    (x0, y0), (x1, y1) = pts[i], pts[i + 1]
    return x0 + (x1 - x0) * f, y0 + (y1 - y0) * f + (0.06 if d > 0 else -0.06), math.degrees(math.atan2(-(y1 - y0), x1 - x0))

def dest_point(lon, lat, brg, km):
    R_ = 6371.0; d = km / R_; b = math.radians(brg); p1 = math.radians(lat); l1 = math.radians(lon)
    p2 = math.asin(math.sin(p1) * math.cos(d) + math.cos(p1) * math.sin(d) * math.cos(b))
    l2 = l1 + math.atan2(math.sin(b) * math.sin(d) * math.cos(p1), math.cos(d) - math.sin(p1) * math.sin(p2))
    return math.degrees(l2), math.degrees(p2)

class Cam:
    def __init__(self, lon, lat, wdeg, z):
        self.cx, self.cy = lon, merc_y(lat); self.s = W / wdeg * z
    def p(self, lon, lat):
        return W / 2 + (lon - self.cx) * self.s, H / 2 - (merc_y(lat) - self.cy) * self.s

_BASE = {}
def base_img(view, hl, hlcol, wdeg_eff):
    key = (view, tuple(hl), hlcol)
    if key in _BASE: return _BASE[key]
    lon, lat, wdeg = VIEWS[view] if isinstance(view, str) else view
    SC = 1.3  # supersample
    BW, BH = int(W * SC), int(H * SC)
    surf = skia.Surface(BW, BH); c = surf.getCanvas()
    c.clear(C(OCEAN))
    # soft ocean gradient
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(BW * 0.5, BH * 0.45), BW * 0.75, [C('#1B3145'), C('#0F1C29')]))
    c.drawRect(skia.Rect.MakeWH(BW, BH), p)
    s = BW / wdeg; cx, cy = lon, merc_y(lat)
    res = '10m' if wdeg < 30 else '50m'
    cs = countries(res)
    # graticule
    step = 1 if wdeg < 8 else (5 if wdeg < 40 else 15)
    gp = paint('#22384C', 120, 'stroke', 1.2)
    for g in np.arange(-180 - 360, 540, step):
        x = BW / 2 + (g - cx) * s
        if -10 < x < BW + 10: c.drawLine(x, 0, x, BH, gp)
    for g in np.arange(-80, 81, step):
        y = BH / 2 - (merc_y(g) - cy) * s
        if -10 < y < BH + 10: c.drawLine(0, y, BW, y, gp)
    offs = [0]
    if lon - wdeg / 2 < -180: offs.append(-360)
    if lon + wdeg / 2 > 180: offs.append(360)
    for off in offs:
        c.save(); c.translate(BW / 2, BH / 2); c.scale(s, s); c.translate(-cx + off, cy)
        sw = 1.0 / s
        landp = paint(LAND); bp = paint(BORD, 255, 'stroke', 1.3 * sw)
        hp = paint({'orange': '#62401A', 'red': '#6E2620', 'cyan': '#1F5966'}.get(hlcol, '#62401A'), 245)
        for iso, path in cs.items():
            c.drawPath(path, hp if iso in hl else landp)
        for iso, path in cs.items():
            c.drawPath(path, bp)
        for iso in hl:
            if iso in cs:
                c.drawPath(cs[iso], paint(col(hlcol) if hlcol != 'orange' else '#D18E36', 255, 'stroke', 2.4 * sw))
        c.restore()
    img = surf.makeImageSnapshot()
    _BASE[key] = img
    if len(_BASE) > 6: _BASE.pop(next(iter(_BASE)))
    return img

def plane_icon(c, x, y, ang, sc=1.0, color='#FFFFFF', a=255):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(sc, sc)
    p = skia.Path(); p.moveTo(14, 0); p.lineTo(-10, -12); p.lineTo(-5, 0); p.lineTo(-10, 12); p.close()
    c.drawPath(p, paint('#000000', a * 0.5, blur=4)); c.drawPath(p, paint(color, a))
    c.restore()

def ship_icon(c, x, y, ang, kind, a=255, gray=False):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(1.5, 1.5)
    if kind == 'carrier':
        p = skia.Path(); p.moveTo(-26, -7); p.lineTo(22, -7); p.lineTo(28, 0); p.lineTo(22, 7); p.lineTo(-26, 7); p.close()
        c.drawPath(p, paint(CY, a)); c.drawRect(skia.Rect.MakeXYWH(4, -11, 8, 5), paint(CY, a))
    elif kind == 'warship':
        p = skia.Path(); p.moveTo(-15, -4); p.lineTo(12, -4); p.lineTo(18, 0); p.lineTo(12, 4); p.lineTo(-15, 4); p.close()
        c.drawPath(p, paint(CY, a))
    else:
        p = skia.Path(); p.moveTo(-12, -4.5); p.lineTo(9, -4.5); p.lineTo(14, 0); p.lineTo(9, 4.5); p.lineTo(-12, 4.5); p.close()
        c.drawPath(p, paint('#9AA6B2' if gray else '#E6ECF1', a * (0.75 if gray else 1)))
    c.restore()

def pin_draw(c, x, y, label, sub, t, t0, color=OR, side=1):
    if t < t0: return
    k = e_back(prog(t, t0, 0.35), 1.4); a = 255 * clamp((t - t0) / 0.25)
    pr = (t - t0) % 2.2 / 2.2
    c.drawCircle(x, y, 6 + 26 * pr, paint(color, 120 * (1 - pr) * a / 255, 'stroke', 2))
    c.drawCircle(x, y, 7 * k, paint(color, a))
    c.drawCircle(x, y, 3 * k, paint('#FFF4DF', a))
    f = osw(30, 600)
    tx = x + 16 if side > 0 else x - 16
    text(c, label, tx, y + 10, f, TXT, 'l' if side > 0 else 'r', a=a, shadow=(0, 2, 6, 200))
    if sub: tracked(c, sub, tx, y + 34, mono(14, 500), '#A9B3BC', a, 0.14, 'l' if side > 0 else 'r')

def bez(p0, p1, h, n=48):
    (x0, y0), (x1, y1) = p0, p1
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) + 1e-6
    qx, qy = mx - dy / L * h * L, my + dx / L * h * L
    if qy > my: qx, qy = mx + dy / L * h * L, my - dx / L * h * L   # bulge upward
    return [((1 - u) ** 2 * x0 + 2 * (1 - u) * u * qx + u * u * x1, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * qy + u * u * y1) for u in np.linspace(0, 1, n)]

def sc_mapv(c, t, d, sh, X):
    view = sh['view']
    lon, lat, wdeg = VIEWS[view]
    z0, z1 = sh.get('zoom', (1.0, 1.08))
    z = lerp(z0, z1, e_io(t / max(d, 0.1)) * 0.6 + 0.4 * (t / max(d, 0.1)))
    cam = Cam(lon, lat, wdeg, z)
    img = base_img(view, sh.get('hl', []), sh.get('hlcol', 'orange'), wdeg)
    # draw base scaled about centre
    bw, bh = W * z, H * z
    c.drawImageRect(img, skia.Rect.MakeXYWH(W / 2 - bw / 2, H / 2 - bh / 2, bw, bh), SAMP_FAST, skia.Paint())
    # rings
    for i, km in enumerate(sh.get('rings', [])):
        k = e_out(prog(t, 0.4 + i * 0.8, 1.4))
        if k <= 0: continue
        o = PINS['tehran']
        pts = [cam.p(*dest_point(o[0], o[1], b, km * k)) for b in range(0, 361, 3)]
        pth = skia.Path(); pth.moveTo(*pts[0]); [pth.lineTo(*q) for q in pts[1:]]
        c.drawPath(pth, paint(RD if i else OR, 22, blur=0))
        c.drawPath(pth, paint(RD if i else OR, 230, 'stroke', 2.5))
        lx, ly = cam.p(*dest_point(o[0], o[1], 315, km * k))
        tracked(c, f'{km:,} KM', lx + 10, ly - 8, mono(18, 600), RD if i else OR, 255 * k, 0.12)
    if sh.get('rings_at'):
        o = PINS[sh['rings_at']]
        for j in range(3):
            pr = ((t * 0.5 + j / 3) % 1)
            pts = [cam.p(*dest_point(o[0], o[1] - 0.4, b, 60 + 80 * pr)) for b in range(0, 361, 6)]
            pth = skia.Path(); pth.moveTo(*pts[0]); [pth.lineTo(*q) for q in pts[1:]]
            c.drawPath(pth, paint(RD, 200 * (1 - pr), 'stroke', 2))
    # slick
    if sh.get('slick'):
        k = e_out(prog(t, 0.5, 2.5))
        x, y = cam.p(56.6, 25.15)
        c.save(); c.translate(x, y); c.scale(k, k)
        p = skia.Path(); rng = np.random.default_rng(3)
        for i, ang in enumerate(np.linspace(0, 2 * math.pi, 24, endpoint=False)):
            r = 120 * (1 + 0.35 * math.sin(ang * 3 + 1) + 0.2 * rng.uniform(-1, 1))
            q = (r * math.cos(ang) * 1.5, r * math.sin(ang) * 0.8)
            p.moveTo(*q) if i == 0 else p.lineTo(*q)
        p.close(); c.drawPath(p, paint('#05080B', 210, blur=8)); c.drawPath(p, paint('#3B3226', 150, 'stroke', 2))
        c.restore()
    # mines
    if sh.get('mines'):
        rng = np.random.default_rng(11)
        for i in range(40):
            mx, my = rng.uniform(55.6, 57.2), rng.uniform(25.7, 26.7)
            x, y = cam.p(mx, my)
            if t < 0.3 + i * 0.05: continue
            a = 255 * clamp((t - 0.3 - i * 0.05) / 0.3)
            c.drawCircle(x, y, 5, paint(RD, a)); c.drawCircle(x, y, 10, paint(RD, a * 0.5, 'stroke', 1.5))
    # routes
    routes = R.get(sh.get('routes'), []) if isinstance(sh.get('routes'), str) else []
    for ri, rt in enumerate(routes):
        pts = [cam.p(*q) for q in rt]
        # densify
        dense = []
        for (a_, b_) in zip(pts[:-1], pts[1:]):
            for u in np.linspace(0, 1, 20, endpoint=False): dense.append((a_[0] + (b_[0] - a_[0]) * u, a_[1] + (b_[1] - a_[1]) * u))
        dense.append(pts[-1])
        seg = np.hypot(np.diff([q[0] for q in dense]), np.diff([q[1] for q in dense]))
        cum = np.concatenate([[0], np.cumsum(seg)]); Ltot = cum[-1]
        k = e_io(prog(t, 0.4 + ri * 0.35, max(1.5, d * 0.75)))
        lim = Ltot * k
        pth = skia.Path(); started = False
        for q, cl in zip(dense, cum):
            if cl > lim: break
            pth.lineTo(*q) if started else pth.moveTo(*q); started = True
        pp = paint(OR, 230, 'stroke', 3.2)
        pp.setPathEffect(skia.DashPathEffect.Make([14, 10], -t * 30))
        c.drawPath(pth, pp)
        if 0 < k:
            j = max(1, int(np.searchsorted(cum, lim)) - 1); j = min(j, len(dense) - 1)
            x0_, y0_ = dense[max(0, j - 1)]; x1_, y1_ = dense[j]
            ang = math.degrees(math.atan2(y1_ - y0_, x1_ - x0_))
            plane_icon(c, x1_, y1_, ang, 1.2)
        if ri == 0 and sh.get('route_start_label', True):
            x, y = pts[0]
            c.drawCircle(x, y, 7, paint(OR))
    # arcs
    arcs = AR.get(sh.get('arcs'), []) if isinstance(sh.get('arcs'), str) else []
    for ai, (o, dst) in enumerate(arcs):
        p0 = cam.p(*o); p1 = cam.p(*dst)
        period = 2.6; t0 = 0.3 + ai * 0.37
        if t < t0: continue
        cyc = (t - t0) % period; u = clamp(cyc / 1.5)
        pts = bez(p0, p1, 0.22)
        n = int(u * (len(pts) - 1))
        tail = 16
        for j in range(max(1, n - tail), n + 1):
            fa = (j - (n - tail)) / tail
            c.drawLine(*pts[j - 1], *pts[j], paint('#FF6A4F', 250 * fa * (1 - clamp((cyc - 1.5) / 0.8)), 'stroke', 4))
        # faint full trace
        pth = skia.Path(); pth.moveTo(*pts[0]); [pth.lineTo(*q) for q in pts[1:n + 1]]
        c.drawPath(pth, paint(RD, 95, 'stroke', 2))
        if u < 1:
            c.drawCircle(*pts[n], 5, paint('#FFD9C0', 255)); c.drawCircle(*pts[n], 12, paint(RD, 120, blur=6))
        else:
            q = clamp((cyc - 1.5) / 0.7)
            c.drawCircle(*p1, 8 + 40 * q, paint(OR, 220 * (1 - q), 'stroke', 3))
            c.drawCircle(*p1, 14 * (1 - q), paint('#FFE2B0', 230 * (1 - q), blur=4))
    # strikes
    for si, k_ in enumerate(sh.get('strikes', [])):
        x, y = cam.p(*PINS[k_][:2]); t0 = 0.4 + si * 0.45
        if t < t0: continue
        q = ((t - t0) % 1.6) / 1.6
        c.drawCircle(x, y, 10 + 46 * q, paint(RD, 230 * (1 - q), 'stroke', 3))
        c.drawCircle(x, y, 9, paint(RD, 255 * clamp((t - t0) / 0.2)))
        f = osw(26, 600); text(c, PINS[k_][2], x + 18, y + 9, f, TXT, 'l', a=255 * clamp((t - t0) / 0.3), shadow=(0, 2, 6, 200))
    # ships
    sk = sh.get('ships')
    if sk:
        for si, (x_, y_, kind, ex) in enumerate(ships_def(sk)):
            if kind == 'line':
                pts = [cam.p(*q) for q in ex['pts']]
                pth = skia.Path(); pth.moveTo(*pts[0]); [pth.lineTo(*q) for q in pts[1:]]
                pp = paint(CY, 220 * fade_in(t - 0.6, 0.6), 'stroke', 3); pp.setPathEffect(skia.DashPathEffect.Make([16, 10], -t * 20))
                c.drawPath(pth, pp)
                tracked(c, ex['label'], pts[-1][0] - 10, pts[-1][1] + 34, mono(17, 600), CY, 230 * fade_in(t - 0.8, 0.5), 0.14, 'r')
                continue
            if kind == 'mover':
                lx, ly, ang = hormuz_lane((ex['ph'] + t * 0.035) % 1, ex['dir'])
                x, y = cam.p(lx, ly); ship_icon(c, x, y, ang, 'tanker', 255 * fade_in(t, 0.5)); continue
            if 'to' in ex:
                u = e_io(prog(t, 0.3 + si * 0.3, max(2.0, d * 0.7)))
                x_ = lerp(x_, ex['to'][0], u); y_ = lerp(y_, ex['to'][1], u)
            x, y = cam.p(x_, y_)
            t0 = 0.15 + si * 0.06
            if t < t0: continue
            a = 255 * clamp((t - t0) / 0.3)
            ship_icon(c, x, y, ex.get('ang', 0), kind, a, ex.get('gray'))
            if 'hit' in ex and t > ex['hit']:
                q = clamp((t - ex['hit']) / 0.9)
                c.drawCircle(x, y, 8 + 44 * q, paint(RD, 230 * (1 - q), 'stroke', 3))
                c.drawCircle(x, y, 16, paint(RD, 150, blur=10))
                c.drawCircle(x, y, 5, paint('#FFC9A0', 220))
    # pins
    pins = list(sh.get('pins', [])) + VIEW_PINS.get(view, [])
    for pi, k_ in enumerate(pins):
        lon_, lat_, lab = PINS[k_]
        x, y = cam.p(lon_ + (360 if view == 'pacific' and lon_ < 0 else 0), lat_)
        side = -1 if x > W * 0.78 else 1
        pin_draw(c, x, y, lab, sh.get('pinsub', {}).get(k_), t, 0.35 + pi * 0.35, side=side)
    vignette(c, 0.9)
    hud(c, dict(sh, src_line='MAP · NATURAL EARTH'))
    if sh.get('tag'): tag_box(c, sh['tag'], t)
    caption(c, t, sh.get('caption'), sh.get('sub'))
