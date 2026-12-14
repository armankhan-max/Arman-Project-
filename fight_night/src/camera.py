"""Camera path for the Fight Night short: smooth push-ins that follow the action,
heartbeat-synced pulses, adrenaline tremor, dizzy sway before the faint and an
impact shake when he hits the mat. Applied on top of the original frames
(no new cuts: every original shot keeps its own boundaries)."""
import math
import numpy as np

W, H = 1080, 1920

# original shot boundaries (scene detection on the source)
CUTS = [0.0, 0.8667, 2.4, 14.5, 16.8, 19.45, 22.5833, 24.5, 26.6667, 29.75, 99.0]

# keyframes per shot: (t, scale, cx, cy, rot_deg, ease_into_this_key)
# cx, cy = point of the source (normalized) that sits at frame centre
KEYS = [
    # A  glove close-up
    [(0.00, 1.06, 0.50, 0.52, 0.0, 'io'), (0.87, 1.10, 0.47, 0.53, 0.0, 'io')],
    # B  wide sparring: drift toward the exchange
    [(0.87, 1.06, 0.50, 0.50, 0.0, 'io'), (2.40, 1.11, 0.53, 0.47, 0.0, 'io')],
    # C  push into his face -> brain -> signal down the spine -> kidneys -> gland
    [(2.40, 1.05, 0.50, 0.50, 0.0, 'io'),
     (4.30, 1.15, 0.52, 0.42, 0.0, 'io'),      # push into his face (adrenaline build)
     (5.40, 1.12, 0.50, 0.42, 0.0, 'io'),      # settle as the brain is revealed
     (7.00, 1.11, 0.50, 0.45, 0.0, 'io'),
     (9.00, 1.14, 0.50, 0.55, 0.0, 'io'),      # chase the signal down the spine
     (10.20, 1.06, 0.50, 0.52, 0.0, 'io'),     # open up to show both glands
     (12.00, 1.08, 0.48, 0.50, 0.0, 'io'),
     (14.50, 1.15, 0.43, 0.34, 0.0, 'in')],    # rush into the adrenal gland
    # D  bloodstream: forward drift with a slow roll
    [(14.50, 1.10, 0.50, 0.50, 0.0, 'io'), (16.80, 1.16, 0.50, 0.48, -1.5, 'io')],
    # E  receptors: follow the binding
    [(16.80, 1.06, 0.50, 0.42, 0.0, 'io'), (17.60, 1.10, 0.50, 0.40, 0.0, 'io'),
     (19.45, 1.14, 0.50, 0.50, 0.0, 'io')],
    # F  muscle fibres -> glove (tilt up with the arm)
    [(19.45, 1.07, 0.50, 0.52, 0.0, 'io'), (22.58, 1.13, 0.55, 0.42, 0.0, 'io')],
    # G  gloves up: push toward the shaking hands
    [(22.58, 1.07, 0.50, 0.47, 0.0, 'io'), (24.50, 1.16, 0.50, 0.45, 0.0, 'io')],
    # H  face close-up: slow intense push
    [(24.50, 1.07, 0.50, 0.42, 0.0, 'io'), (26.67, 1.17, 0.52, 0.38, 0.0, 'io')],
    # I  heart -> arteries -> brain: follow the blood upward, then dizziness
    [(26.67, 1.08, 0.50, 0.56, 0.0, 'io'), (28.20, 1.10, 0.50, 0.46, 0.0, 'io'),
     (29.75, 1.15, 0.50, 0.45, 0.0, 'io')],
    # J  the faint: follow the body down, dutch tilt into the fall
    [(29.75, 1.10, 0.45, 0.48, 0.0, 'io'), (31.00, 1.13, 0.50, 0.55, -2.0, 'io'),
     (31.96, 1.14, 0.50, 0.55, -2.0, 'io'), (33.20, 1.17, 0.50, 0.55, -1.5, 'io')],
]

# heartbeat thumps found in the original SFX bed (low band onsets) -> zoom pulses
BEATS = [0.02, 1.10, 2.12, 3.08, 4.14, 5.15, 6.14, 8.23, 9.20, 10.23, 11.29, 12.26,
         14.20, 14.68, 15.17, 15.65, 16.16, 18.45, 19.41, 20.42, 21.51, 22.38,
         22.94, 23.49, 24.06, 24.62, 25.10, 25.64, 26.19, 26.73, 27.22, 27.70,
         28.18, 28.86, 29.79]
IMPACT = 31.96   # body hits the mat


def ease(u, kind):
    u = min(max(u, 0.0), 1.0)
    sm = u * u * u * (u * (6 * u - 15) + 10)
    if kind == 'in':                      # gathers speed (rush into a cut)
        return 0.6 * u ** 2 + 0.4 * sm
    return 0.65 * u + 0.35 * sm           # near-constant cinematic push, soft ends


def shot_index(t):
    for i in range(len(CUTS) - 1):
        if CUTS[i] <= t < CUTS[i + 1]:
            return i
    return len(CUTS) - 2


from scipy.interpolate import PchipInterpolator
_SPL = {}


def base_pose(t):
    i = shot_index(t)
    keys = KEYS[i]
    t = min(max(t, keys[0][0]), keys[-1][0])
    if len(keys) == 2:
        a, b = keys
        e = ease((t - a[0]) / (b[0] - a[0]), b[5])
        return tuple(a[j] + (b[j] - a[j]) * e for j in (1, 2, 3, 4))
    if i not in _SPL:                       # smooth C1 path through all keys of the shot
        ts = [k[0] for k in keys]
        _SPL[i] = [PchipInterpolator(ts, [k[j] for k in keys]) for j in (1, 2, 3, 4)]
    return tuple(float(f(t)) for f in _SPL[i])


def beat_gain(t):
    """how strong the heartbeat pulse is at time t (builds with the adrenaline)"""
    if t < 14.0:
        return 0.006
    if t < 22.3:
        return 0.010
    if t < 28.5:
        return 0.016
    return 0.008


def pulse(t):
    p = 0.0
    for b in BEATS:
        d = t - b
        if -0.03 < d < 0.6:
            atk = min(1.0, (d + 0.03) / 0.06)
            p += beat_gain(b) * atk * math.exp(-max(d, 0) / 0.14)
    d = t - IMPACT
    if -0.02 < d < 0.8:
        p += 0.03 * min(1.0, (d + 0.02) / 0.03) * math.exp(-max(d, 0) / 0.18)
    return p


def tremor_amp(t):
    """adrenaline tremor in output pixels"""
    def ramp(a, b):
        return min(max((t - a) / (b - a), 0.0), 1.0)
    if 20.2 <= t < 22.5833:
        return 7.0 * ramp(20.2, 21.6)
    if 22.5833 <= t < 24.5:
        return 9.0
    if 24.5 <= t < 26.6667:
        return 4.5
    if 26.6667 <= t < 28.5:
        return 2.0
    return 0.0


_rng = np.random.default_rng(7)
TREM = [(f, _rng.uniform(0, 2 * math.pi), _rng.uniform(0, 2 * math.pi)) for f in (7.3, 8.9, 10.7, 12.1)]
HAND = [(f, _rng.uniform(0, 2 * math.pi), _rng.uniform(0, 2 * math.pi)) for f in (0.31, 0.53, 0.87)]


def osc(t, comps):
    x = sum(math.sin(2 * math.pi * f * t + p) for f, p, _ in comps) / len(comps)
    y = sum(math.sin(2 * math.pi * f * t + q) for f, _, q in comps) / len(comps)
    return x, y


def pose(t):
    s, cx, cy, rot = base_pose(t)
    s *= 1.0 + pulse(t)
    hx, hy = osc(t, HAND)
    dx, dy = 3.0 * hx, 3.0 * hy                       # gentle handheld float
    a = tremor_amp(t)
    if a:
        tx, ty = osc(t, TREM)
        dx += a * tx
        dy += a * ty
        rot += 0.03 * a * tx
    if 28.5 <= t < 29.75:                              # dizzy sway right before the faint
        k = (t - 28.5) / 1.25
        rot += 1.2 * k * math.sin(2 * math.pi * 0.7 * (t - 28.5))
        dx += 10 * k * math.sin(2 * math.pi * 0.7 * (t - 28.5) + 1.0)
    d = t - IMPACT
    if 0 <= d < 0.6:                                   # impact shake
        e = math.exp(-d / 0.16)
        dx += 16 * e * math.sin(2 * math.pi * 13 * d)
        dy += 22 * e * math.sin(2 * math.pi * 11 * d + 0.7)
        rot += 0.6 * e * math.sin(2 * math.pi * 9 * d)
    return s, cx, cy, rot, dx, dy


def matrix(t):
    s, cx, cy, rot, dx, dy = pose(t)
    th = math.radians(rot)
    c, si = abs(math.cos(th)), abs(math.sin(th))
    s_req = max(c + (H / W) * si, (W / H) * si + c) * 1.002
    s = max(s, s_req)
    ex = (W / 2 * c + H / 2 * si) / s
    ey = (W / 2 * si + H / 2 * c) / s
    sx = cx * W - dx / s
    sy = cy * H - dy / s
    sx = min(max(sx, ex), W - ex)
    sy = min(max(sy, ey), H - ey)
    ct, st = math.cos(th), math.sin(th)
    # out = s * R * (src - S) + C
    A = np.array([[s * ct, -s * st], [s * st, s * ct]])
    b = np.array([W / 2, H / 2]) - A @ np.array([sx, sy])
    return np.hstack([A, b[:, None]]).astype(np.float64)
