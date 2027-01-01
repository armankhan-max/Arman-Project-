import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# the same loft by night, lit from inside
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pent.py')).read(); i = src.index("# light: low sun"); s0 = src[:i]
s0 = s0.replace("def tower(", "NITE = 1\ndef tower(")
from lib_b import *
_bk = bricks
def bricks(c1, c2, mortar, **k):
    if k.get('w') != 2.3: return _bk(c1, c2, mortar, **k)
    def f(t):
        x, y, z = t.xyz(t.pos())[:3]; u = t.math('DIVIDE', x, 2.3); v = t.math('DIVIDE', z, 1.9); q = t.n('ShaderNodeTexWhiteNoise', {'Vector': t.vec(t.math('FLOOR', u), t.math('FLOOR', v), t.math('FLOOR', t.math('DIVIDE', y, 30)))}).outputs[0]
        a = t.math('MULTIPLY', t.math('GREATER_THAN', t.math('FRACT', u), .30), t.math('GREATER_THAN', t.math('FRACT', v), .38)); on = t.math('MULTIPLY', a, t.math('GREATER_THAN', q, .56))
        return dict(col='#2c2a6a', rough=.5, emit=t.mix(t.math('GREATER_THAN', q, .88), '#ffd68a', '#9fd0ff'), estr=t.math('MULTIPLY', on, 1.5))
    return custom(f)
exec(s0.replace('from lib_b import *', ''))
for m in bpy.data.materials: pass
area((0, 2.2, 3.1), (0, 2.4, 0), '#ffd9a8', 120, 6, 3, gloss=False); area((-1.5, -2.6, 2.4), (-.6, 3, .9), '#ffe0c0', 120, 4, 1.8, gloss=False); point((-2.45, 3.15, 1.8), '#ffc070', 35, .1); point((1.3, 2.0, 2.3), '#ffd090', 30, .2); area((0, 7, 3), (0, 30, -10), '#6f7fff', 2200, 20, 8, gloss=False)
sky([(0, '#5a4aa8'), (.12, '#3a3488'), (.4, '#1e1c58'), (1, '#0e0e36')], .35, 1.0, stars=1)
LOOK.update(exp=1.0, sat=1.15, haze=(190, '#4a48a8', .45, .7), shadow=(.10, .08, .26), bloom=.3)
L = dict(dir=[-.25, -.95], tint=[1.02, .95, .92], shade=[.66, .54, .80], rim=[.65, .72, 1.1], rim_side=1, ambient=.62)
mk = dict(seatL=(-1.55, 2.72, .46), seatR=(-.3, 2.72, .46), stand=(1.2, 2.3, 0))
cam('mid', (-.25, -.15, 1.35), (-.75, 3.4, 1.05), 30, None, None, None, L, mk, 'sofa by night')
cam('cu', (-.9, .9, 1.3), (-1.0, 3.3, 1.22), 34, .9, 1.9, None, L, mk, 'single')
go('pentn')
