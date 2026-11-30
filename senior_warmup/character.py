"""Guide character: procedural, physically-motivated motion.

Each move produces *targets* (pelvis, torso angles, hand & foot positions,
camera offsets).  The targets are run through damped second-order springs
(per body part, with different stiffness / damping) which gives natural
follow-through, overlap and weight instead of robotic linear motion.  Legs
and arms are solved with two-bone IK so feet stay planted on the floor.
"""
import math
import numpy as np
import skia
from timeline import BEAT, WINDOWS, window_index_at_beat, TOTAL_TIME

CH = ['px', 'py', 'pz', 'pyaw', 'ptilt', 'lean', 'fwd', 'twist', 'hroll', 'hnod',
      'hLx', 'hLy', 'hLz', 'hRx', 'hRy', 'hRz',
      'fLx', 'fLy', 'fLz', 'fRx', 'fRy', 'fRz', 'fLp', 'fRp',
      'cx', 'cy', 'croll', 'cpitch']
IX = {c: i for i, c in enumerate(CH)}
NC = len(CH)

# (frequency Hz, damping ratio) per channel group
GROUPS = {
    'pel': (['px', 'py', 'pz', 'pyaw', 'ptilt'], 3.3, 0.85),
    'tor': (['lean', 'fwd', 'twist'], 2.7, 0.74),
    'head': (['hroll', 'hnod'], 2.1, 0.68),
    'hand': (['hLx', 'hLy', 'hLz', 'hRx', 'hRy', 'hRz'], 3.7, 0.60),
    'foot': (['fLx', 'fLy', 'fLz', 'fRx', 'fRy', 'fRz'], 6.5, 1.0),
    'fp': (['fLp', 'fRp'], 5.0, 0.9),
    'cam': (['cx', 'cy', 'croll', 'cpitch'], 2.2, 0.9),
}

SIM_HZ = 240


def s5(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * x * (x * (x * 6 - 15) + 10)


def env(x, a, b, c, d):
    """0 before a, ramps to 1 at b, holds, ramps back to 0 from c to d."""
    return s5((x - a) / (b - a)) * (1.0 - s5((x - c) / (d - c)))


def wrap(b, period, lo):
    return (b - lo) % period + lo


def gauss(x, w):
    return math.exp(-(x / w) ** 2)


def pgauss(b, period, center, w):
    """periodic gaussian bump."""
    d = (b - center + period / 2) % period - period / 2
    return math.exp(-(d / w) ** 2)


def bdip(b, lag=0.08):
    """1 right after every beat, 0 half-way between beats (knee bounce)."""
    return 0.5 + 0.5 * math.cos(2 * math.pi * (b - lag))


def neutral():
    return {
        'px': 0.0, 'py': 0.0, 'pz': 0.0, 'pyaw': 0.0, 'ptilt': 0.0,
        'lean': 0.0, 'fwd': 0.03, 'twist': 0.0, 'hroll': 0.0, 'hnod': 0.0,
        'hLx': -0.035, 'hLy': -0.52, 'hLz': 0.05, 'hRx': 0.035, 'hRy': -0.52, 'hRz': 0.05,
        'fLx': -0.12, 'fLy': 0.0, 'fLz': 0.0, 'fRx': 0.12, 'fRy': 0.0, 'fRz': 0.0,
        'fLp': 0.0, 'fRp': 0.0,
        'cx': 0.0, 'cy': 0.0, 'croll': 0.0, 'cpitch': 0.0,
    }


def set_hand(P, key, x, y, z):
    P['h%sx' % key] = x
    P['h%sy' % key] = y
    P['h%sz' % key] = z


def lerp3(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


# --------------------------------------------------------------------------
# Moves.  b = beat phase inside the move segment (continuous, may be < 0)
def m_idle(b):
    P = neutral()
    P['fLx'], P['fRx'] = -0.13, 0.13
    P['px'] = 0.018 * math.sin(math.pi * b / 2)
    P['py'] = -0.010 * bdip(b)
    P['twist'] = 0.03 * math.sin(math.pi * b / 4)
    P['lean'] = -0.012 * math.sin(math.pi * b / 2)
    sw = math.sin(math.pi * b / 2)
    set_hand(P, 'L', -0.04, -0.52, 0.05 + 0.03 * sw)
    set_hand(P, 'R', 0.04, -0.52, 0.05 - 0.03 * sw)
    P['hnod'] = 0.03 * bdip(b, 0.15)
    P['cy'] = -0.006 * bdip(b)
    return P


def m_march(b, k=1.0, arm=1.0):
    P = neutral()

    def lift(x):
        x = (x - 0.05) / 0.88
        return math.sin(math.pi * x) ** 1.2 if 0 < x < 1 else 0.0
    u = b % 2.0
    liftR, liftL = lift(u), lift(u - 1.0)
    h = 0.15 * k
    P['fRy'], P['fRz'], P['fRp'] = h * liftR, 0.07 * k * liftR, 0.45 * liftR
    P['fLy'], P['fLz'], P['fLp'] = h * liftL, 0.07 * k * liftL, 0.45 * liftL
    P['px'] = -0.03 * k * (liftR - liftL)
    P['py'] = -0.017 * k * (0.5 + 0.5 * math.cos(2 * math.pi * (b - 0.1)))
    P['ptilt'] = 0.035 * k * (liftR - liftL)
    a = math.sin(math.pi * (b - 0.06))
    P['twist'] = 0.07 * k * a * arm
    P['lean'] = -0.015 * (liftR - liftL)
    fL, fR = max(0.0, a), max(0.0, -a)
    set_hand(P, 'L', -0.04, -0.42 + 0.07 * fL * arm, 0.07 + 0.17 * a * arm)
    set_hand(P, 'R', 0.04, -0.42 + 0.07 * fR * arm, 0.07 - 0.17 * a * arm)
    P['hnod'] = 0.02 * math.cos(2 * math.pi * b)
    P['cy'] = 0.012 * math.cos(2 * math.pi * (b - 0.1))
    P['cx'] = 0.010 * math.sin(math.pi * b)
    return P


def m_slow_march(b):
    return m_march(b / 2.0, k=0.75, arm=0.7)


def arm_arc(side, th, plane=0.35, r=0.53):
    """hand position on an arc through the side (frontal/scapular plane)."""
    out = 0.04 + r * math.sin(th) * math.cos(plane)
    return (side * out, -r * math.cos(th), 0.05 + r * math.sin(th) * math.sin(plane))


def m_arm_raise(b):
    P = neutral()
    ph = wrap(b, 4, -0.6)
    r = env(ph, -0.35, 1.95, 2.3, 3.5)
    th = 2.72 * r
    set_hand(P, 'L', *arm_arc(-1, th))
    set_hand(P, 'R', *arm_arc(1, th))
    P['fLx'], P['fRx'] = -0.14, 0.14
    P['py'] = -0.014 * bdip(b) - 0.02 * (1 - r) * env(ph, -0.6, -0.3, 0.2, 0.9)
    P['fwd'] = 0.03 - 0.07 * r
    P['hnod'] = -0.16 * r
    P['cpitch'] = -0.05 * r
    P['cy'] = 0.02 * r
    P['px'] = 0.012 * math.sin(math.pi * b / 2)
    return P


def m_heel_dig(b):
    P = neutral()
    ph = wrap(b, 4, -0.6)
    eL = env(ph, -0.45, -0.03, 0.18, 0.75)
    eR = env(ph, 1.55, 1.97, 2.18, 2.75)
    for e, key, side in ((eL, 'L', -1), (eR, 'R', 1)):
        P['f%sx' % key] = side * 0.13
        P['f%sz' % key] = 0.30 * e
        P['f%sy' % key] = 0.03 * e + 0.05 * math.sin(math.pi * e) * (1 - e)
        P['f%sp' % key] = -0.55 * e
    e = eL + eR
    P['py'] = -0.04 * e - 0.01 * bdip(b)
    P['pz'] = -0.035 * e
    P['fwd'] = 0.03 + 0.06 * e
    P['px'] = 0.03 * (eL - eR)
    for key, side in (('L', -1), ('R', 1)):
        set_hand(P, key, side * (0.02 - 0.12 * e), -0.30 + 0.22 * e, 0.20 + 0.28 * e)
    P['cy'] = -0.03 * e
    return P


def punch_arms(P, eL, eR, cross=0.15):
    for e, key, side in ((eL, 'L', -1), (eR, 'R', 1)):
        set_hand(P, key, side * (0.01 - cross * e), -0.28 + 0.25 * e, 0.20 + 0.33 * e)
    P['twist'] = 0.20 * (eL - eR)
    P['pyaw'] = 0.07 * (eL - eR)


def m_punch_slow(b):
    P = neutral()
    ph = wrap(b, 4, -0.6)
    eL = env(ph, -0.27, 0.0, 0.12, 0.85)
    eR = env(ph, 1.73, 2.0, 2.12, 2.85)
    P['fLx'], P['fRx'] = -0.16, 0.16
    P['fLz'], P['fRz'] = 0.04, -0.03
    punch_arms(P, eL, eR)
    P['py'] = -0.018 * bdip(b)
    P['px'] = 0.012 * (eL - eR)
    P['cy'] = -0.008 * bdip(b)
    return P


def m_punch_fast(b):
    P = neutral()
    eL = env(wrap(b, 2, -0.6), -0.22, 0.0, 0.08, 0.6)
    eR = env(wrap(b - 1, 2, -0.6), -0.22, 0.0, 0.08, 0.6)
    P['fLx'], P['fRx'] = -0.16, 0.16
    P['fLz'], P['fRz'] = 0.04, -0.03
    punch_arms(P, eL, eR)
    P['py'] = -0.022 * bdip(b)
    P['px'] = 0.012 * (eL - eR)
    P['cy'] = -0.01 * bdip(b)
    P['cx'] = 0.01 * (eR - eL)
    return P


def m_punch_up(b):
    P = neutral()
    eL = env(wrap(b, 2, -0.6), -0.25, 0.0, 0.1, 0.62)
    eR = env(wrap(b - 1, 2, -0.6), -0.25, 0.0, 0.1, 0.62)
    P['fLx'], P['fRx'] = -0.15, 0.15
    for e, key, side in ((eL, 'L', -1), (eR, 'R', 1)):
        set_hand(P, key, side * (0.07 + 0.02 * e), -0.16 + 0.73 * e, 0.16 - 0.08 * e)
    P['lean'] = 0.06 * (eL - eR)
    P['px'] = -0.02 * (eL - eR)
    P['py'] = -0.022 * bdip(b) + 0.01 * (eL + eR)
    P['hnod'] = -0.06 * (eL + eR)
    P['cy'] = 0.01 * (eL + eR) - 0.01 * bdip(b)
    return P


def step_touch_legs(P, b):
    ph = b % 4.0
    xo, xt = 0.25, 0.07

    def track(segs, ph):
        # segs: list of (t0, t1, x0, x1) moving phases; positions constant between
        for t0, t1, x0, x1 in segs:
            if t0 <= ph < t1:
                s = (ph - t0) / (t1 - t0)
                return x0 + (x1 - x0) * s5(s), 0.07 * math.sin(math.pi * s) ** 1.3
        # stationary: find last segment end before ph (cyclic)
        best, bx = -1e9, None
        for t0, t1, x0, x1 in segs:
            d = (ph - t1) % 4.0
            if bx is None or d < best:
                best, bx = d, x1
        return bx, 0.0
    # R: out at 0, leaves 2.35, taps next to L at 3, leaves 3.2, lands out at 4
    rx, rl = track([(2.35, 3.0, xo, -xt), (3.2, 4.0, -xt, xo)], ph)
    lx, ll = track([(0.35, 1.0, -xo, xt), (1.2, 2.0, xt, -xo)], ph)
    P['fRx'], P['fRy'], P['fRp'] = rx, rl, 2.5 * rl
    P['fLx'], P['fLy'], P['fLp'] = lx, ll, 2.5 * ll
    p2 = wrap(b, 4, -0.45)
    A = s5((p2 + 0.45) / 0.8)
    B = s5((p2 - 1.55) / 0.8)
    P['px'] = 0.13 * (-1 + 2 * A - 2 * B)
    P['lean'] = -0.16 * P['px']
    P['py'] = -0.03 * (pgauss(b, 2, 0.08, 0.28)) - 0.012 * pgauss(b, 2, 1.08, 0.25)
    P['cx'] = 0.6 * P['px']
    P['cy'] = 0.5 * P['py']


def m_step_touch(b):
    P = neutral()
    step_touch_legs(P, b)
    clap = pgauss(b, 2, 1.0, 0.28)
    opn = pgauss(b, 2, 0.0, 0.32)
    for key, side in (('L', -1), ('R', 1)):
        base = (side * 0.05, -0.45, 0.12)
        op = (side * 0.30, -0.33, 0.10)
        cl = (side * -0.165, -0.10, 0.38)
        h = [base[i] + opn * (op[i] - base[i]) + clap * (cl[i] - base[i]) for i in range(3)]
        set_hand(P, key, *h)
    return P


def m_step_punch(b):
    P = neutral()
    step_touch_legs(P, b)
    ph = wrap(b, 4, -0.6)
    eR = env(ph, -0.27, 0.0, 0.15, 0.75)
    eL = env(ph, 1.73, 2.0, 2.15, 2.75)
    for e, key, side in ((eL, 'L', -1), (eR, 'R', 1)):
        set_hand(P, key, side * (0.01 + 0.02 * e), -0.28 + 0.25 * e, 0.20 + 0.33 * e)
    P['twist'] = 0.16 * (eL - eR)
    return P


def m_knee_lift(b):
    P = neutral()
    ph = wrap(b, 4, -0.6)
    eL = env(ph, -0.55, -0.05, 0.12, 0.85)
    eR = env(ph, 1.45, 1.95, 2.12, 2.85)
    for e, key, side in ((eL, 'L', -1), (eR, 'R', 1)):
        P['f%sx' % key] = side * 0.11
        P['f%sy' % key] = 0.29 * e
        P['f%sz' % key] = 0.14 * e
        P['f%sp' % key] = 0.55 * e
    P['px'] = 0.045 * (eL - eR)
    P['ptilt'] = 0.05 * (eR - eL)
    P['py'] = -0.015 * (eL + eR) - 0.012 * bdip(b)
    d = max(eL, eR)
    kx = (-0.11 * eL + 0.11 * eR) / (eL + eR + 1e-6)
    for key, side in (('L', -1), ('R', 1)):
        up = (side * 0.13, 0.50, 0.10)
        tx = kx + side * 0.05 - side * 0.18
        touch = (tx, -0.62, 0.36)
        set_hand(P, key, *lerp3(up, touch, d))
    P['fwd'] = 0.03 + 0.16 * d
    P['hnod'] = 0.10 * d
    P['cy'] = -0.04 * d
    return P


def m_squat(b):
    P = neutral()
    ph = wrap(b, 4, -0.6)
    s = env(ph, -0.35, 0.85, 1.3, 2.75)
    P['fLx'], P['fRx'] = -0.18, 0.18
    P['py'] = -0.21 * s
    P['pz'] = -0.12 * s
    P['fwd'] = 0.03 + 0.40 * s
    P['hnod'] = -0.28 * s
    for key, side in (('L', -1), ('R', 1)):
        set_hand(P, key, *lerp3((side * 0.035, -0.52, 0.05), (side * -0.04, 0.22, 0.47), s))
    P['cy'] = -0.42 * s
    P['cpitch'] = -0.03 * s
    return P


def lean_pose(P, l, direction, amt=0.30, cam=0.42):
    # direction -1 = lean to the left (screen-left), +1 = lean right
    P['lean'] = direction * amt * l
    P['px'] = -direction * 0.045 * l
    P['fLx'], P['fRx'] = -0.19, 0.19
    over = 'R' if direction < 0 else 'L'
    down = 'L' if direction < 0 else 'R'
    oside = 1 if over == 'R' else -1
    dside = -oside
    th = 3.35 * l
    set_hand(P, over, *arm_arc(oside, th, plane=0.15))
    set_hand(P, down, dside * 0.05, -0.52 - 0.07 * l, 0.04)
    P['hroll'] = direction * 0.08 * l
    P['cx'] = direction * cam * l
    P['croll'] = -direction * 0.12 * l
    P['cy'] = -0.06 * l


def m_lean(b, direction):
    P = neutral()
    ph = wrap(b, 4, -0.6)
    l = env(ph, -0.45, 0.7, 1.45, 2.6)
    lean_pose(P, l, direction)
    P['py'] = -0.012 * bdip(b)
    return P


def m_stretch(b, direction):
    P = neutral()
    ph = wrap(b, 8, -0.6)
    l = env(ph, -0.2, 2.6, 5.0, 7.3)
    lean_pose(P, l, direction, amt=0.27, cam=0.36)
    return P


def m_breathe(b):
    P = neutral()
    ph = wrap(b, 8, -0.6)
    r = env(ph, -0.2, 3.5, 4.6, 7.4)
    th = 2.75 * r
    set_hand(P, 'L', *arm_arc(-1, th, plane=0.5))
    set_hand(P, 'R', *arm_arc(1, th, plane=0.5))
    P['fLx'], P['fRx'] = -0.14, 0.14
    P['py'] = 0.008 * r
    P['fwd'] = 0.03 - 0.06 * r
    P['hnod'] = -0.18 * r
    P['cpitch'] = -0.06 * r
    P['cy'] = 0.02 * r
    return P


def m_wave(b):
    P = m_idle(b)
    w = math.sin(2 * math.pi * b * 0.9)
    set_hand(P, 'R', 0.30 + 0.09 * w, 0.40 + 0.03 * math.cos(4 * math.pi * b * 0.9), 0.10)
    P['lean'] = -0.035
    P['hroll'] = -0.05
    return P


def m_cheer(b):
    P = neutral()
    P['fLx'], P['fRx'] = -0.15, 0.15
    pump = bdip(b, 0.1)
    set_hand(P, 'L', -0.27, 0.40 + 0.07 * pump, 0.08)
    set_hand(P, 'R', 0.27, 0.40 + 0.07 * pump, 0.08)
    P['py'] = -0.03 * pump
    P['hnod'] = -0.08
    P['px'] = 0.015 * math.sin(math.pi * b / 2)
    return P


MOVE_FN = {
    'IDLE': m_idle, 'MARCH': m_march, 'SLOW_MARCH': m_slow_march, 'ARM_RAISE': m_arm_raise,
    'HEEL_DIG': m_heel_dig, 'PUNCH_SLOW': m_punch_slow, 'PUNCH_FAST': m_punch_fast,
    'PUNCH_UP': m_punch_up, 'STEP_TOUCH': m_step_touch, 'STEP_PUNCH': m_step_punch,
    'KNEE_LIFT': m_knee_lift, 'SQUAT': m_squat,
    'LEAN_L': lambda b: m_lean(b, -1), 'LEAN_R': lambda b: m_lean(b, 1),
    'STRETCH_L': lambda b: m_stretch(b, -1), 'STRETCH_R': lambda b: m_stretch(b, 1),
    'BREATHE': m_breathe, 'WAVE': m_wave, 'CHEER': m_cheer,
}

WIN_LEAD = 0.6     # a move "takes over" this many beats before its bar starts
BLEND = 0.4        # cross-fade length in beats


def move_pose(w, beat):
    b = beat - w['seg_start']
    return MOVE_FN[w['move']](b)


def target_pose(t):
    beat = t / BEAT
    i = window_index_at_beat(beat + WIN_LEAD)
    w = WINDOWS[i]
    P = move_pose(w, beat)
    # cross-fade from the previous segment during the first BLEND beats
    if i > 0 and w['seg'] != WINDOWS[i - 1]['seg']:
        into = beat + WIN_LEAD - w['start']
        if into < BLEND:
            a = s5(into / BLEND)
            Q = move_pose(WINDOWS[i - 1], beat)
            P = {k: Q[k] + (P[k] - Q[k]) * a for k in P}
    return P


def simulate(t_end=None):
    """Run the spring system over the whole timeline. Returns array [N, NC]."""
    t_end = t_end or (TOTAL_TIME + 2.0)
    n = int(t_end * SIM_HZ) + 1
    ts = np.arange(n) / SIM_HZ
    tgt = np.zeros((n, NC), np.float64)
    for i in range(n):
        P = target_pose(ts[i])
        tgt[i] = [P[c] for c in CH]
    w = np.zeros(NC)
    z = np.zeros(NC)
    for _, (chs, f, zeta) in GROUPS.items():
        for c in chs:
            w[IX[c]] = 2 * math.pi * f
            z[IX[c]] = zeta
    lead = 2 * z / w
    # phase-advance targets by each channel's spring lag
    adv = np.empty_like(tgt)
    for c in range(NC):
        adv[:, c] = np.interp(ts + lead[c], ts, tgt[:, c])
    x = adv[0].copy()
    v = np.zeros(NC)
    out = np.empty_like(tgt)
    dt = 1.0 / SIM_HZ
    w2 = w * w
    zw2 = 2 * z * w
    for i in range(n):
        v += (w2 * (adv[i] - x) - zw2 * v) * dt
        x += v * dt
        out[i] = x
    for c in ('fLy', 'fRy'):
        out[:, IX[c]] = np.maximum(out[:, IX[c]], 0.0)
    return out.astype(np.float32)


class PoseTrack:
    def __init__(self, arr):
        self.a = arr

    def at(self, t):
        f = t * SIM_HZ
        i = int(math.floor(f))
        i = max(0, min(i, len(self.a) - 2))
        fr = min(max(f - i, 0.0), 1.0)
        return self.a[i] * (1 - fr) + self.a[i + 1] * fr


# --------------------------------------------------------------------------
# Skeleton
ANK, SHIN, THIGH, HIPW = 0.075, 0.42, 0.43, 0.095
SPINE, SHW, UARM, FARM, NECK, HEADR = 0.50, 0.18, 0.28, 0.26, 0.075, 0.108
STAND_H = ANK + SHIN + THIGH


def Rx(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def Ry(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def Rz(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def ik2(a, c, l1, l2, pole):
    d = c - a
    L = np.linalg.norm(d)
    dn = d / max(L, 1e-6)
    L = min(max(L, 0.05), (l1 + l2) * 0.9995)
    cosA = (l1 * l1 + L * L - l2 * l2) / (2 * l1 * L)
    cosA = min(max(cosA, -1.0), 1.0)
    p = pole - a
    p = p - np.dot(p, dn) * dn
    pn = np.linalg.norm(p)
    p = p / pn if pn > 1e-6 else np.array([0.0, 0.0, 1.0])
    mid = a + dn * l1 * cosA + p * l1 * math.sqrt(max(0.0, 1 - cosA * cosA))
    end = a + dn * L
    return mid, end


def skeleton(v):
    g = lambda c: float(v[IX[c]])
    pel = np.array([g('px'), STAND_H - 0.015 + g('py'), g('pz')])
    Rp = Ry(g('pyaw')) @ Rz(g('ptilt'))
    feet = {}
    for k, side in (('L', -1), ('R', 1)):
        feet[k] = np.array([g('f%sx' % k), ANK + g('f%sy' % k), g('f%sz' % k)])
    # keep legs reachable: lower pelvis if needed
    Lmax = (THIGH + SHIN) * 0.995
    drop = 0.0
    for k, side in (('L', -1), ('R', 1)):
        hip = pel + Rp @ np.array([side * HIPW, 0, 0])
        d = feet[k] - hip
        hz2 = d[0] ** 2 + d[2] ** 2
        ymax = feet[k][1] + math.sqrt(max(Lmax * Lmax - hz2, 0.0))
        drop = max(drop, hip[1] - ymax)
    pel[1] -= drop
    J = {'pel': pel}
    Rt = Rz(-g('lean')) @ Rx(g('fwd')) @ Ry(g('pyaw') + g('twist'))
    up = Rt @ np.array([0, 1.0, 0])
    J['chest'] = pel + Rt @ np.array([0, SPINE * 0.55, 0.012])
    neck = pel + Rt @ np.array([0, SPINE, 0])
    J['neck'] = neck
    Rh = Rt @ Rz(-g('hroll')) @ Rx(g('hnod'))
    hb = neck + Rh @ np.array([0, NECK, 0])
    J['headbase'] = hb
    J['head'] = hb + Rh @ np.array([0, HEADR * 0.92, 0.012])
    J['Rh'] = Rh
    for k, side in (('L', -1), ('R', 1)):
        hip = pel + Rp @ np.array([side * HIPW, 0, 0])
        sh = neck + Rt @ np.array([side * SHW, -0.04, -0.01])
        hand_t = sh + Rt @ np.array([g('h%sx' % k), g('h%sy' % k), g('h%sz' % k)])
        pole = sh + Rt @ np.array([side * 0.30, -0.35, -0.30])
        el, wr = ik2(sh, hand_t, UARM, FARM, pole)
        fd = wr - el
        fd = fd / max(np.linalg.norm(fd), 1e-6)
        hand = wr + fd * 0.055
        kpole = hip + np.array([side * 0.10, -0.2, 0.7])
        kn, an = ik2(hip, feet[k], THIGH, SHIN, kpole)
        pitch = g('f%sp' % k)
        toe = an + Rx(pitch) @ np.array([0, -0.045, 0.15])
        if toe[1] < 0.012:
            toe[1] = 0.012
        heel = an + Rx(pitch) @ np.array([0, -0.055, -0.035])
        J['sh' + k], J['el' + k], J['wr' + k], J['hand' + k] = sh, el, wr, hand
        J['hip' + k], J['kn' + k], J['an' + k], J['toe' + k], J['heel' + k] = hip, kn, an, toe, heel
        J['waist' + k] = pel + Rt @ np.array([side * 0.112, SPINE * 0.40, 0.0])
        J['ts' + k] = neck + Rt @ np.array([side * (SHW + 0.035), -0.045, -0.005])
        J['th' + k] = pel + Rp @ np.array([side * (HIPW + 0.045), -0.03, 0.0])
    J['up'] = up
    return J


# --------------------------------------------------------------------------
# Drawing
class FigureView:
    def __init__(self, yaw=-0.40, pitch=0.12):
        self.R = Rx(pitch) @ Ry(yaw)

    def proj(self, p, cx, cy, scale):
        q = self.R @ p
        persp = 1.0 / (1.0 - q[2] * 0.12)
        return (cx + q[0] * scale * persp, cy - q[1] * scale * persp, q[2])


def _path(pts):
    p = skia.Path()
    p.moveTo(pts[0][0], pts[0][1])
    for q in pts[1:]:
        p.lineTo(q[0], q[1])
    return p


def draw_figure(canvas, v, cx, cy, height_px, glow_color=None, alpha=1.0,
                fill=(16, 17, 24), line=(245, 245, 250), view=None, hair=False):
    """Draw the outlined guide figure. (cx, cy) = point on the floor under the body."""
    view = view or FigureView()
    J = skeleton(v)
    scale = height_px / 1.78
    P = {k: view.proj(val, cx, cy, scale) for k, val in J.items() if isinstance(val, np.ndarray) and val.shape == (3,)}
    lw = 0.074 * scale
    ow = max(2.0, 0.016 * scale)
    a8 = int(255 * alpha)
    fillc = skia.Color(fill[0], fill[1], fill[2], a8)
    linec = skia.Color(line[0], line[1], line[2], a8)

    # ground shadow
    sp = skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, int(120 * alpha)),
                    MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.03 * scale))
    gx = (P['anL'][0] + P['anR'][0]) / 2
    lift = min(J['anL'][1], J['anR'][1]) - ANK
    sw = (abs(P['anL'][0] - P['anR'][0]) + 0.3 * scale) * (1 - min(lift, 0.3))
    canvas.drawOval(skia.Rect(gx - sw / 2, cy - 0.035 * scale, gx + sw / 2, cy + 0.035 * scale), sp)

    parts = []
    for k in ('L', 'R'):
        leg = [P['hip' + k], P['kn' + k], P['an' + k], P['toe' + k]]
        parts.append(((P['kn' + k][2] + P['an' + k][2]) / 2 - 0.01, 'limb', leg, lw * 1.12))
        arm = [P['sh' + k], P['el' + k], P['wr' + k], P['hand' + k]]
        parts.append(((P['el' + k][2] + P['wr' + k][2] + P['hand' + k][2]) / 3, 'limb', arm, lw * 0.92))
    parts.append(((P['pel'][2] + P['neck'][2]) / 2, 'torso', None, 0))
    parts.append((P['head'][2] + 0.02, 'head', None, 0))
    parts.sort(key=lambda p: p[0])

    if glow_color is not None:
        gp = skia.Paint(AntiAlias=True, Color=skia.Color(*glow_color, int(150 * alpha)),
                        Style=skia.Paint.kStroke_Style, StrokeWidth=lw * 1.9,
                        StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join,
                        MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.06 * scale))
        for _, kind, pts, w in parts:
            if kind == 'limb':
                canvas.drawPath(_path(pts), gp)
        canvas.drawCircle(P['head'][0], P['head'][1], HEADR * scale * 1.1, gp)

    def stroke_poly(pts, w):
        path = _path(pts)
        po = skia.Paint(AntiAlias=True, Color=linec, Style=skia.Paint.kStroke_Style,
                        StrokeWidth=w + 2 * ow, StrokeCap=skia.Paint.kRound_Cap,
                        StrokeJoin=skia.Paint.kRound_Join)
        canvas.drawPath(path, po)
        pf = skia.Paint(AntiAlias=True, Color=fillc, Style=skia.Paint.kStroke_Style,
                        StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap,
                        StrokeJoin=skia.Paint.kRound_Join)
        canvas.drawPath(path, pf)

    for _, kind, pts, w in parts:
        if kind == 'limb':
            stroke_poly(pts, w)
            # hand / fist
            if len(pts) == 4 and pts[0] is P['shL'] or pts[0] is P['shR']:
                pass
        elif kind == 'torso':
            stroke_poly([P['neck'], P['headbase']], lw * 0.72)
            path = skia.Path()
            tL, tR = P['tsL'], P['tsR']
            wL, wR = P['waistL'], P['waistR']
            hL, hR = P['thL'], P['thR']
            nk = P['neck']
            path.moveTo(tL[0], tL[1])
            path.quadTo(nk[0], nk[1] - 0.012 * scale, tR[0], tR[1])
            path.cubicTo(tR[0] + (wR[0] - tR[0]) * 0.2, tR[1] + (wR[1] - tR[1]) * 0.6, wR[0], wR[1] - 0.04 * scale, wR[0], wR[1])
            path.quadTo(wR[0] + (hR[0] - wR[0]) * 1.3, (wR[1] + hR[1]) / 2, hR[0], hR[1])
            path.quadTo((hR[0] + hL[0]) / 2, (hR[1] + hL[1]) / 2 + 0.03 * scale, hL[0], hL[1])
            path.quadTo(wL[0] + (hL[0] - wL[0]) * 1.3, (wL[1] + hL[1]) / 2, wL[0], wL[1])
            path.cubicTo(wL[0], wL[1] - 0.04 * scale, tL[0] + (wL[0] - tL[0]) * 0.2, tL[1] + (wL[1] - tL[1]) * 0.6, tL[0], tL[1])
            path.close()
            po = skia.Paint(AntiAlias=True, Color=linec, Style=skia.Paint.kStroke_Style,
                            StrokeWidth=2 * ow, StrokeJoin=skia.Paint.kRound_Join)
            pf = skia.Paint(AntiAlias=True, Color=fillc, Style=skia.Paint.kFill_Style)
            canvas.drawPath(path, pf)
            canvas.drawPath(path, po)
        elif kind == 'head':
            hx, hy = P['head'][0], P['head'][1]
            r = HEADR * scale
            canvas.drawCircle(hx, hy, r + ow, skia.Paint(AntiAlias=True, Color=linec))
            canvas.drawCircle(hx, hy, r, skia.Paint(AntiAlias=True, Color=fillc))
            if hair:
                # soft silver hair cap, follows head tilt
                upv = view.R @ (J['Rh'] @ np.array([0, 1.0, 0]))
                ang = math.degrees(math.atan2(-upv[1], upv[0]))
                canvas.save()
                clip = skia.Path()
                clip.addCircle(hx, hy, r - ow * 0.4)
                canvas.clipPath(clip, doAntiAlias=True)
                hp = skia.Paint(AntiAlias=True, Color=skia.Color(200, 204, 214, int(235 * alpha)))
                rect = skia.Rect(hx - r * 1.2, hy - r * 1.2, hx + r * 1.2, hy + r * 1.2)
                canvas.drawArc(rect, ang - 85, 170, False, hp)
                canvas.restore()
                canvas.drawCircle(hx, hy, r + ow * 0.5,
                                  skia.Paint(AntiAlias=True, Color=linec, Style=skia.Paint.kStroke_Style,
                                             StrokeWidth=ow * 1.6))
    # hands drawn on top of their own arm as small fists
    for _, kind, pts, w in parts:
        pass
    return P
