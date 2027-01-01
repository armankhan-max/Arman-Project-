import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib_a
from lib_a import *; from lib_a import _stack
def _P2(c):      # camera with roll
    f = c['lens']*RW/36.
    M = Matrix.Translation(c['loc']) @ (Vector(c['target'])-Vector(c['loc'])).to_track_quat('-Z', 'Y').to_matrix().to_4x4() @ Matrix.Rotation(c['extra'].get('roll', 0), 4, 'Z')
    V = np.array(M.inverted()); K = np.array([[f, 0, -RW/2], [0, -f, -RH/2], [0, 0, -1.]]); return M, K @ V[:3]
lib_a._P = _P2
T = f'{W}/build/la/'
reset(); X, YB, H = 2.3, 3.2, 2.5
world('#9fb4e0', .45)
slab(-X, X+1.4, -3, YB, 0, planks('#9a6236', '#d09a5e', .12, 1.2, rough=.35))
wp = plaster('#5f8fc4', '#527fb4', dirt=.1, bump=.2)
WX = -.95
wall_hole(-X, X, H, [(WX, 1.25, 1.12, 1.05)], wp, YB)
with Tag('LW'):
    with At(-X, 0, 0, rz=pi/2): wall_hole(-3, YB, H, [], wp, 0)
DY = 1.0
with Tag('RW'):
    with At(X, 0, 0, rz=-pi/2): wall_hole(-YB, 3, H, [(-DY, .9, 0, 2.04)], wp, 0)
with Tag('CEIL'): slab(-X, X, -3, YB, H+.05, plaster('#f2eadf', '#e6dccc', dirt=0, bump=.25))
tr = paint('#fbf2e2', .45, scuff=.1)
with Tag('CEILT'):
    box(2*X, .05, .07, tr, 0, YB-.02, H-.07, .015)
    for s in (-1, 1):
        with At(s*X, 0, 0, rz=-s*pi/2): box(7, .05, .07, tr, 0, -.02, H-.07, .015)
    # ceiling lamp + paper stars on strings
    lathe([(0, 0), (.2, .0), (.24, .05), (.2, .09), (.06, .1)], paint('#fff6e6', .2, coat=.6), -.9, 2.0, H-.11); torus(.235, .012, brass(), -.9, 2.0, H-.055)
    q = random.Random(5)
    for i in range(30):
        x, y, r = q.uniform(-2.1, .7), q.uniform(.9, 3.05), q.uniform(.03, .065)
        if math.hypot(x+.9, y-2.0) < .34: continue
        pts = [(r*(1 if k % 2 == 0 else .45)*math.cos(k*pi/5+i), r*(1 if k % 2 == 0 else .45)*math.sin(k*pi/5+i)) for k in range(10)]
        prism(pts, .006, paint(q.choice(['#f2d86a', '#ffe9a0', '#f7c85a']), .4, bump=0), x, y, H-.002, rot=(-pi/2, 0, 0), bev=.002)
skirting(-X, X, tr, YB)
with Tag('LW'):
    with At(-X, 0, 0, rz=pi/2): skirting(-3, YB, tr, 0)
with Tag('RW'):
    with At(X, 0, 0, rz=-pi/2): skirting(-YB, -DY-.5, tr, 0); skirting(-DY+.5, 3, tr, 0)
with At(WX, YB):
    window(1.25, 1.05, T+'morning.png', 1.12, em=2.6, panes=(2, 2), fr=tr, vscale=1.9, curtains=fabric('#f0a04a', '#f7c07a', stripes=.1, sw=.4))
    with At(.45, -.08, 1.07): plant(.16, '#3f8a94', 9, 3, r=.05, wide=.06, leaf='#6a9a4a')
# ---- bed
bx0, bx1, by0, by1 = -2.15, -.02, 2.14, 3.12; wd = wood('#8a5028', '#cc8a4a', 'x', coat=.2); wz = wood('#8a5028', '#cc8a4a', 'z', coat=.2)
cx, cy, bw, bd = (bx0+bx1)/2, (by0+by1)/2, bx1-bx0, by1-by0
box(bw, bd, .16, wd, cx, cy, .16, .015); [box(.07, .07, .17, wd, x, y, 0, .01) for x in (bx0+.08, bx1-.08) for y in (by0+.06, by1-.06)]
with Tag('HB'): box(.05, bd+.04, .98, wz, bx0, cy, 0, .025, seg=4)
with Tag('FB'): box(.05, bd+.04, .5, wz, bx1+.02, cy, 0, .02)
box(bw-.06, bd-.02, .2, fabric('#f3eef4', weave=300, bump=.2), cx, cy, .32, .06, seg=4)
soft(.46, .76, .17, fabric('#fdf3e0', '#e8795a', stripes=.12, sw=.15, plane='yx'), bx0+.30, cy, .50, (0, -.28, 0), r=.75, puff=.05, wr=.012, n=14)
with Tag('SHEET'):     # rumpled sheet that stays when the blanket flies off
    sheet(lambda u, v: (-1.55+u*1.45, by0+.01+v*(bd-.02), .525+.016*nz(u*7, v*5, 3)+.014*abs(nz(u*4+v*3, v*3, 9))), 60, 40, fabric('#fbf4ea', weave=260, bump=.2), .012, sub=1)
qa = fabric('#3f9aa4', '#5fb0b6', plaid=.26, weave=160, bump=.5)
def quilt(u, v):
    x = -1.36+u*1.38; t = v
    bump = .15*math.exp(-((.5-max(0, (t-.34)/.66))/.27)**2)*min(1, .55+.6*min(1, u*5))*(1-.35*u)      # somebody is under it
    if t < .34: k = t/.34; y = by0-.05-.022*math.sin(x*17+nz(x*3)*3)*(1-k); z = .20+.34*k
    else: k = (t-.34)/.66; y = by0-.045+k*(bd+.03); z = .55+bump*(1 if k < .97 else .6)+.03*nz(x*5, y*5, 2)+.022*abs(nz(x*3+y*4, y*3, 7))-.02*(1-min(1, k*9))**2
    return (x-.05*(1-v)*nz(x*4, 3), y, z)
with Tag('QUILT'):
    sheet(quilt, 90, 70, qa, .03, sub=1)
    sheet(lambda u, v: (lambda p: (p[0], p[1]-.012, p[2]+.024))(quilt(-.03+u*.13, .06+v*.94)), 10, 60, fabric('#fdf3e0'), .028, sub=1)
# ---- bedside cabinet with lamp and clock; the phone is drawn live on it
with Tag('NS'):
    with At(-1.92, 1.76):
        m = wood('#b57c40', '#eabd7e', 'x', scuff=.1, coat=.25); [box(.52, .40, .024, m, 0, 0, z, .006) for z in (.02, .27, .52)]; [box(.024, .40, .54, wood('#b57c40', '#eabd7e', 'z'), s*.25, 0, 0, .005) for s in (-1, 1)]; box(.48, .015, .5, m, 0, .19, .02, 0)
        with At(-.15, .09, .544): tablelamp('#e8795a', '#ffe2b0', .25, .11, on=0, s=.35)
        with At(0, 0, .044): books(.42, .2, .22, 21)
        with At(.02, -.02, .294): box(.2, .15, .04, paint('#a33b2c', .5), bev=.004); box(.17, .13, .035, paint('#3f8a94', .5), .01, 0, .04, .004, (0, 0, .2))
# ---- desk corner
D = 1.28; dw = wood('#9a6230', '#dba45e', 'x', coat=.25, scuff=.1)
with At(D, YB):
    box(1.35, .58, .04, dw, 0, -.31, .72, .012, seg=3); box(.05, .52, .72, dw, -.63, -.31, 0, .008); cabinet(.42, .7, .52, dw, .44, .02, 1, 1); box(1.0, .02, .3, dw, -.1, -.06, .4, .005)
    with At(.48, -.22, .76): desklamp('#e8593a', on=0, reach=.3, h=.42)
    with At(-.12, -.3, .76, rz=.1): box(.4, .27, .018, paint('#d4d8df', .3, metal=.3), 0, 0, 0, .006); box(.4, .016, .26, paint('#d4d8df', .3, metal=.3), 0, .13, .012, .006, (-.25, 0, 0)); box(.37, .004, .225, paint('#2a3358', .15, coat=.6), 0, .118, .028, 0, (-.25, 0, 0))
    with At(-.5, -.18, .76): books(.22, .22, .16, 4)
    with At(.26, -.42, .76): mug('#e0a030')
    box(1.25, .24, .03, dw, 0, -.12, 1.62, .008); box(1.25, .24, .03, dw, 0, -.12, 2.02, .008); [box(.03, .22, .42, dw, s*.58, -.12, 1.62, .006) for s in (-1, 1)]
    with At(-.3, -.12, 1.65): books(.5, .27, .17, 12)
    with At(.15, -.12, 1.65): radio_portable('#e8593a')
    with At(.42, -.12, 1.65): plant(.2, '#e0a030', 10, 5, r=.055, wide=.08)
    with At(-.1, -.12, 2.05): box(.3, .2, .13, paint('#d9402e', .6), bev=.005); box(.31, .21, .03, paint('#f0e6cc', .6), 0, 0, .1, .005)
    with At(.3, -.12, 2.05): sph(.115, paint('#3f8ab0', .3, var=.5, vs=8), 0, 0, .15); torus(.125, .006, brass(), 0, 0, .15, (pi/2, .4, 0)); lathe([(0, 0), (.07, 0), (.02, .02), (0, .03)], brass())
with At(D-.12, YB-.94, 0, rz=pi-.5): chair('#8a5028', '#cc8a4a', fabric('#e8593a'))
with At(.16, YB, 1.72): frame(.40, .56, image(T+'po_guitar.png'), black(), .015)
with Tag('LW'):
    with At(-X, 2.62, 1.72, rz=pi/2): frame(.56, .74, image(T+'po_planet.png'), black(), .015)
    with At(-X, 1.75, 1.66, rz=pi/2): frame(.5, .7, image(T+'po_wave.png'), black(), .015)
# ---- right wall: open door, clock, tall mirror
with Tag('RW'):
    with At(X, DY, 0, rz=-pi/2):
        for s in (-1, 1): box(.09, .05, 2.13, tr, s*.495, -.01, 0, .01); box(.02, .14, 2.04, tr, s*.44, .06, 0, .004)
        box(1.14, .06, .1, tr, 0, -.015, 2.04, .012); box(.9, .14, .02, tr, 0, .06, 2.02, .004)
        with At(-.44, .12, 0, rz=1.35):
            m = paint('#f0e0c0', .4, scuff=.15); box(.86, .04, 2.0, m, .43, 0, .01, .006)
            for zz, hh in ((.12, .72), (.95, .93)):
                for s in (-1, 1): box(.3, .02, hh, m, .43+s*.19, -.025, zz, .012, seg=3)
            sph(.03, brass(), .8, -.05, .98)
    with At(X, 1.70, 1.72, rz=-pi/2):    # clock without hands (they are drawn live)
        r = .15
        with At(0, 0, 0, rx=pi/2):
            rim = paint('#e8593a', .25, coat=.6, bump=0); cyl(r, r*.22, rim, bev=.012); cyl(r*.86, r*.02, paint('#fffaf0', .5, bump=0, var=.03), z=r*.22, bev=.001); torus(r*.93, r*.09, rim, z=r*.22)
            for i in range(12):
                a = i*pi/6; L = r*(.17 if i % 3 == 0 else .09); box(r*.05, L, r*.02, black(), math.sin(a)*(r*.76-L/2), math.cos(a)*(r*.76-L/2), r*.24, 0, (0, 0, -a))
    MY, MW, MZ0, MZ1 = 2.24, .66, .34, 1.90; XM = X-.03
    with At(X, MY, 0, rz=-pi/2):
        ringframe(MW+.12, MZ1-MZ0+.12, .07, MW, MZ1-MZ0, .035, .05, wood('#b57c40', '#eabd7e', 'z', coat=.3), 0, -.05, (MZ0+MZ1)/2)
        mt = lib_a.N('mirror'); g = mt.n('BsdfGlossy', {0: (.93, .96, .97, 1), 1: .0}); mt.t.links.new(g.outputs[0], mt.out.inputs[0]); box(MW+.02, .01, MZ1-MZ0+.02, mt.m, 0, -.025, MZ0-.01, 0)
# hallway outside the door
with At(X+1.35, 0, 0, rz=-pi/2): wall_hole(-3.2, 3, H, [], plaster('#f0cf9a', '#e6bf86', dirt=.1), 0); skirting(-3.2, 3, tr, 0)
with At(X+1.34, 1.0, 1.5, rz=-pi/2): frame(.5, .4, image(T+'art_hills.png'), brass(), .02)
light('POINT', (X+.7, 1.2, 2.2), 60, '#ffdca0', .15)
with Tag('HAMPER'):
    with At(-1.9, .55): lathe([(0, 0), (.18, 0), (.21, .46), (.2, .46), (.17, .02), (0, .02)], tiles('#c89a5a', '#a87a40', .03, .02, grout='#6a4420', plane='xz', offset=.5, rough=.7)); soft(.36, .34, .2, fabric('#e8593a'), 0, 0, .36, r=.8, wr=.04, n=14); soft(.26, .3, .12, fabric('#3f5f9a'), .06, -.04, .48, (.2, .3, .4), r=.8, wr=.04, n=14, seed=4)
rug(2.1, 1.35, '#f0a04a', '#3f8a94', '#fbe8c0', .1, 1.05, oval=True)
with At(1.9, .0, rz=-.25):
    for i, c in enumerate(('#d9402e', '#e0a030', '#3f8a94')): box(.34, .24, .12, paint(c, .6), .0, 0, i*.125, .005, (0, 0, .12*(i-1))); box(.35, .25, .03, paint('#f0e6cc', .6), 0, 0, i*.125+.095, .005, (0, 0, .12*(i-1)))
# ---- morning light
S = light('SUN', (0, 0, 0), 16, '#ffd88c', .025); S.matrix_world = Matrix.Translation((0, 6, 5)) @ (Vector((-.50, -.62, -1.0))).to_track_quat('-Z', 'Y').to_matrix().to_4x4()
light('AREA', (WX, YB-.22, 1.68), 42, '#fff0cc', 1.2, (-.4, 1.0, .3), sy=1.0)
light('AREA', (0, -2.4, 2.2), 60, '#ffe6cc', 3., (0, 2.4, .8), sy=1.8, spec=.2); light('AREA', (0, 1.0, 2.44), 30, '#ffeed8', 2.8, (0, 1.4, 0), sy=2., spec=.2)
L0 = dict(tint=[1.05, 1.0, .93], shade=[.76, .68, .80], rim=[1.0, .92, .68], ambient=.7)
lt = dict(L0, dir=[-.25, -.95], rim_side=1)
BED = (-1.50, 2.62, .60); mk = dict(hip=BED, edge=(-.9, 2.0, 0), stand=(-.3, 1.3, 0), door=(2.15, 1.0, 0), phone=(-1.84, 1.68, .544), quilt=(-.95, 2.5, .72))
cam('wide', (.15, -1.75, 1.45), (.05, 2.6, 1.02), 27, fg=('QUILT',), light=lt, marks=mk, notes='morning; fg = blanket')
cam('wideb', (.15, -1.75, 1.45), (.05, 2.6, 1.02), 27, hide=('QUILT',), light=lt, marks=mk, notes='blanket gone')
cam('side', (-1.05, .15, 1.42), (-1.22, 2.65, .86), 32, fg=('QUILT',), hide=('HAMPER',), nocam=(), light=lt, marks=mk, notes='medium on the bed from the side')
cam('top', (-1.30, 2.40, 3.62), (-1.301, 2.40, 0), 40, fg=('QUILT',), hide=('CEIL', 'CEILT'), light=dict(L0, dir=[.35, -.95], rim_side=1), marks=mk, extra=dict(roll=float(os.environ.get('ROLL', pi))), notes='from the ceiling; head of the bed is left')
cam('night', (-1.52, .92, 1.00), (-1.80, 2.4, .66), 33, 2.8, .9, fg=('QUILT',), fg2=('NS',), hide=('HAMPER',), light=lt, marks=mk, notes='bedside cabinet in front, her head behind; fg2 = cabinet')
cam('ceil', (-1.5, 2.3, .9), (-1.15, 2.05, 2.5), 24, light=dict(L0, dir=[.5, -.8]), marks={}, notes='what she sees')
cam('front', (.75, 2.50, 1.30), (-2.0, 2.66, 1.05), 36, 1.6, 2.3, fg=('QUILT',), hide=('FB',), light=dict(L0, dir=[.8, -.6], rim_side=1), marks=dict(hip=BED), notes='from the foot of the bed, she faces us')
cam('wall', (-2.60, 2.74, 1.56), (2.3, 1.74, 1.16), 30, fg=('QUILT',), nocam=('LW', 'HB'), light=dict(L0, dir=[-.7, -.6], rim_side=-1), marks=dict(mk, clock=(X-.05, 1.70, 1.72)), notes='over her shoulder to the clock and the mirror')
cam('clock', (1.35, 1.66, 1.66), (2.3, 1.70, 1.72), 38, light=dict(L0, dir=[-.7, -.6]), marks=dict(clock=(X-.036, 1.70, 1.72)), notes='clock close; hands are drawn')
_mp = lambda P: [[float(v) for v in proj(P, p)] for p in ((XM, MY+MW/2, MZ1), (XM, MY-MW/2, MZ1), (XM, MY-MW/2, MZ0), (XM, MY+MW/2, MZ0))]
cam('mirr', (.25, 2.05, 1.45), (2.3, 2.235, 1.20), 36, hide=('FB',), light=dict(L0, dir=[-.7, -.6]), marks=dict(hip=(2*XM+1.5, 2.62, .60)), extra=dict(mirror=_mp), notes='the tall mirror; hip = reflected seat')
cam('lap', (-.55, 1.62, 1.55), (-.86, 2.56, .68), 36, light=dict(L0, dir=[.3, -.9]), marks=dict(phone=(-.86, 2.52, .70)), notes='down on the blanket')
for o in bpy.data.objects:
    if o.type == 'LIGHT': o.visible_glossy = False
if __name__ == '__main__': main('morn', exposure=.35)
