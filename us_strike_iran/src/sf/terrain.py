"""Wireframe 'ridgeline' terrain from Copernicus DEM GLO-30, with glowing illustrative tunnels."""
import skia, numpy as np, math, functools
from core import W, H, S, C, paint, clamp, lerp, e_out, e_io, prog, font, text, cap_height
from style import (ORANGE, RED, CYAN, TEAL, WHITE, GRAYT, F_title, F_mono, tracked, label, smooth, glow_line)

@functools.lru_cache(None)
def dem(name, crop=None, step=2):
    a = np.load(f'{S}/assets/dem/{name}.npy').astype(np.float32)
    ny0, nx0 = a.shape
    sp = {'pickaxe': (8000 / 311, 4500 / 146), 'fordow': (4000 / 114, 2250 / 73)}[name]
    xs = (np.arange(nx0) - (nx0 - 1) / 2) * sp[0]          # absolute metres from DEM centre
    ys = -(np.arange(ny0) - (ny0 - 1) / 2) * sp[1]         # row 0 = north
    if crop:
        r0, r1, c0, c1 = crop
        a = a[r0:r1, c0:c1]; xs = xs[c0:c1]; ys = ys[r0:r1]
    a = a[::step, :]; ys = ys[::step]
    return a, xs, ys

class Cam3:
    def __init__(self, target, az, el, dist, fov=34):
        T = np.array(target, np.float64)
        az, el = math.radians(az), math.radians(el)
        self.pos = T + dist * np.array([-math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)])
        f = T - self.pos; f /= np.linalg.norm(f)
        r = np.cross(f, [0, 0, 1.0]); r /= np.linalg.norm(r)
        u = np.cross(r, f)
        self.f, self.r, self.u = f, r, u
        self.focal = (W / 2) / math.tan(math.radians(fov) / 2)
    def proj(self, P):
        P = np.asarray(P, np.float64)
        d = P - self.pos
        z = d @ self.f
        z = np.maximum(z, 1.0)
        X = W / 2 + self.focal * (d @ self.r) / z
        Y = H / 2 - self.focal * (d @ self.u) / z
        return X, Y, z

def draw_terrain(c, name, cam, exag=1.7, crop=None, step=2, a=255, line=CYAN, fill='#061018', zbase_off=220,
                 floor=True, fog=(0.55, 1.0), lw=1.5, reveal=1.0):
    Z, xs, ys = dem(name, crop, step)
    zb = Z.min() - zbase_off / exag
    zz = (Z - zb) * exag
    base = 0.0
    if floor:
        pg = paint('#1E5566', a * 0.35, 'stroke', 1)
        ext = max(xs.max(), ys.max()) * 2.4
        for g in np.linspace(-ext, ext, 25):
            X1, Y1, _ = cam.proj(np.array([[g, -ext, base], [g, ext, base]]))
            c.drawLine(X1[0], Y1[0], X1[1], Y1[1], pg)
            X2, Y2, _ = cam.proj(np.array([[-ext, g, base], [ext, g, base]]))
            c.drawLine(X2[0], Y2[0], X2[1], Y2[1], pg)
    ny = len(ys)
    # back to front
    dists = [np.linalg.norm(np.array([0, y, zz.mean()]) - cam.pos) for y in ys]
    order = np.argsort(dists)[::-1]
    dmin, dmax = min(dists), max(dists)
    nshow = int(round(ny * clamp(reveal)))
    for j in order:
        if reveal < 1 and abs(j - ny / 2) > nshow / 2: continue
        P = np.stack([xs, np.full_like(xs, ys[j]), zz[j]], 1)
        X, Y, _ = cam.proj(P)
        Pb = np.stack([xs[::-1], np.full_like(xs, ys[j]), np.full_like(xs, base)], 1)
        Xb, Yb, _ = cam.proj(Pb)
        poly = skia.Path(); poly.moveTo(X[0], Y[0])
        for x, y in zip(X[1:], Y[1:]): poly.lineTo(x, y)
        for x, y in zip(Xb, Yb): poly.lineTo(x, y)
        poly.close()
        c.drawPath(poly, paint(fill, a * 0.93))
        k = (dists[j] - dmin) / max(1, dmax - dmin)
        al = a * lerp(fog[1], fog[0], k)
        pl = skia.Path(); pl.moveTo(X[0], Y[0])
        for x, y in zip(X[1:], Y[1:]): pl.lineTo(x, y)
        c.drawPath(pl, paint(line, al, 'stroke', lw))
    # side outline of the block (front + sides)
    return zb, exag

def world(name, x, y, depth_below_surface=None, z_abs=None, exag=1.7, crop=None, step=2, zbase_off=220):
    """convert local metres (x east, y north) to drawing coords; z from DEM surface minus depth"""
    Z, xs, ys = dem(name, crop, step)
    zb = Z.min() - zbase_off / exag
    i = int(np.clip(np.searchsorted(xs, x), 0, len(xs) - 1))
    j = int(np.clip(np.argmin(np.abs(ys - y)), 0, len(ys) - 1))
    zs = Z[j, i]
    if z_abs is not None: zs = z_abs
    if depth_below_surface is not None: zs = zs - depth_below_surface
    return np.array([x, y, (zs - zb) * exag])

def surface_max_along(name, pts, crop=None, step=2):
    Z, xs, ys = dem(name, crop, step)
    out = []
    for x, y in pts:
        i = int(np.clip(np.searchsorted(xs, x), 0, len(xs) - 1)); j = int(np.argmin(np.abs(ys - y)))
        out.append(Z[j, i])
    return max(out)

def tunnel(c, cam, pts3, k=1.0, a=255, width=5, color=WHITE, glow_color='#BFF4FF'):
    if k <= 0: return
    P = np.array(pts3)
    # partial reveal along polyline
    seg = np.linalg.norm(np.diff(P, axis=0), axis=1); L = seg.sum() * clamp(k)
    out = [P[0]]; acc = 0
    for p0, p1, s in zip(P[:-1], P[1:], seg):
        if acc + s >= L:
            r = (L - acc) / max(s, 1e-6); out.append(p0 + (p1 - p0) * r); break
        out.append(p1); acc += s
    X, Y, _ = cam.proj(np.array(out))
    glow_line(c, list(zip(X, Y)), color, width, a, 16, glow_color)

def profile(name, row_frac=0.5, crop=None):
    Z, xs, ys = dem(name, crop, 1)
    j = int(row_frac * (len(ys) - 1))
    return xs, Z[j]
