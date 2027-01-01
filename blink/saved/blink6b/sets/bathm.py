import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_a import *; from lib_a import _stack
import lib_a
T = f'{W}/build/la/'
reset(); X, YB, H = 1.45, 2.0, 2.45; FY = -2.3
world('#b8c4e4', .4)
slab(-X, X, FY, YB, 0, tiles('#f6eedc', '#3f8a90', .15, checker=True, grout='#8a8478', gw=.003, rough=.16, wear=.15))
tl = tiles('#a5dcd2', '#b6e6dc', .12, .12, grout='#f2ecdc', gw=.0028, plane='xz', rough=.12, wear=.1, bump=.4); up = plaster('#f4d0aa', '#ecc298', dirt=0, bump=.2); bd = paint('#3f8a90', .2, coat=.6, var=.1)
wt = paint('#fbf7ee', .16, coat=.8, var=.03, bump=.01); TH = 1.32; WX = 1.08; tr = paint('#fbf2e2', .45, scuff=.1)
def tiled(x0, x1):
    box(x1-x0, .02, TH, tl, (x0+x1)/2, -.01, 0, 0); box(x1-x0, .032, .05, bd, (x0+x1)/2, -.014, TH, .01); box(x1-x0, .03, .1, bd, (x0+x1)/2, -.014, 0, .008)
def marble():
    t = N('marble'); t.avg = avgc('#f2eeea'); co = t.coord(rnd=False)
    n1 = t.noise(co, 2.2, 7, .62, 1.6); v = t.math('SUBTRACT', 1., t.ramp(t.math('ABSOLUTE', t.math('SUBTRACT', n1, .5)), .0, .045))
    n2 = t.noise(co, 6.5, 6, .6, 1.2); v2 = t.math('SUBTRACT', 1., t.ramp(t.math('ABSOLUTE', t.math('SUBTRACT', n2, .5)), .0, .03))
    col = t.mix(srgb('#fbf8f4'), srgb('#e9e4e6'), t.ramp(t.noise(co, 1.6, 4), .3, .7)); col = t.mix(col, srgb('#8f93a8'), t.math('MULTIPLY', v, .55)); col = t.mix(col, srgb('#c9a878'), t.math('MULTIPLY', v2, .28))
    t.bsdf(col, .1, None, Coat_Weight=.6); return t.m
mb = marble()
wall_hole(-X, X, H, [(WX, .46, 1.45, .62)], up, YB)
with At(0, YB): tiled(-X, X)
with At(-X, 0, 0, rz=pi/2): wall_hole(FY, YB, H, [], up, 0); tiled(FY, YB)
with At(X, 0, 0, rz=-pi/2): wall_hole(-YB, -FY, H, [], up, 0); tiled(-YB, -FY)
DX, DW = -.1, .86        # door to the hallway, open
with At(0, FY, 0, rz=pi):
    wall_hole(-X, X, H, [(-DX, DW, 0, 2.04)], up, 0); tiled(-X, -DX-DW/2-.07); tiled(-DX+DW/2+.07, X)
    for s in (-1, 1): box(.09, .05, 2.13, tr, -DX+s*(DW/2+.045), -.01, 0, .01); box(.02, .14, 2.04, tr, -DX+s*(DW/2+.005), .06, 0, .004)
    box(DW+.24, .06, .1, tr, -DX, -.015, 2.04, .012); box(DW, .14, .02, tr, -DX, .06, 2.02, .004)
    with At(.98, 0, 1.72): frame(.3, .38, image(T+'art_sea.png'))
leaf = paint('#3f8f8c', .35, scuff=.1)
with Tag('LEAF'):
    with At(DX-DW/2+.01, FY+.03, 0, rz=1.45):      # leaf swung into the bathroom, along the left
        box(DW-.02, .04, 2.02, leaf, (DW-.02)/2, 0, .01, .006)
        for zz, hh in ((.12, .72), (.95, .95)):
            for s in (-1, 1):
                for sd in (-1, 1): box(.3, .018, hh, leaf, DW/2+s*.19, sd*.024, zz, .012, seg=3)
        for sd in (-1, 1): sph(.03, brass(), DW-.08, sd*.05, .98)
slab(-X, X, FY, YB, H+.05, plaster('#f7ead2', dirt=0))
with At(WX, YB):
    window(.46, .62, T+'morning.png', 1.45, em=2.6, panes=(1, 2), fr=tr, vscale=3.4)
    with At(-.1, -.09, 1.42): plant(.16, '#e8b04a', 9, 3, r=.05, wide=.06)
    with At(.12, -.08, 1.42): lathe([(0, 0), (.028, 0), (.03, .09), (.012, .12), (.012, .15), (0, .15)], glass('#a8e0d0', .3))
# ---- big mirror
MX, MW, MZ0, MZ1 = -.14, 1.16, 1.08, 2.02; YM = YB-.045
with At(0, YB):
    ringframe(MW+.1, MZ1-MZ0+.1, .07, MW, MZ1-MZ0, .035, .05, wood('#b57c40', '#eabd7e', 'x', coat=.3), MX, -.06, (MZ0+MZ1)/2)
    mt = lib_a.N('mirror'); g = mt.n('BsdfGlossy', {0: (.93, .96, .97, 1), 1: .0}); mt.t.links.new(g.outputs[0], mt.out.inputs[0]); box(MW+.02, .01, MZ1-MZ0+.02, mt.m, MX, YM-YB+.005, MZ0-.01, 0)
    box(.9, .05, .07, brass(), MX, -.03, 2.16, .015)
    for x in (-.33, 0, .33): cyl(.022, .05, brass(), MX+x, -.07, 2.17, rot=RT); sph(.052, paint('#fff6e6', .15, coat=1.), MX+x, -.135, 2.195)
# ---- marble vanity
VX0, VX1, VZ, VD = -.90, .44, .86, .52; cab = paint('#3f8a90', .35, coat=.3, var=.08)
with At(0, YB):
    cabinet(VX1-VX0-.06, VZ-.05, VD-.06, cab, (VX0+VX1)/2, 0, 3, 0)
with Tag('TOP'):
    box(VX1-VX0, VD, .05, mb, (VX0+VX1)/2, YB-VD/2, VZ-.05, .012, seg=4); box(VX1-VX0, .025, .09, mb, (VX0+VX1)/2, YB-.014, VZ, .008)
    BX = -.34; b = lathe([(0, -.005), (.10, .0), (.17, .03), (.215, .085), (.222, .092), (.228, .085), (.19, .02), (.13, .0)], wt, BX, YB-.28, VZ+.0); b.scale = (1.05, .82, 1)
    cyl(.022, .004, chrome(), BX, YB-.28, VZ+.004)
    tube([(BX, YB-.06, VZ), (BX, YB-.06, VZ+.17), (BX, YB-.12, VZ+.21), (BX, YB-.18, VZ+.16)], .014, chrome())
    for s in (-1, 1): cyl(.016, .05, chrome(), BX+s*.12, YB-.07, VZ); box(.075, .015, .015, chrome(), BX+s*.12, YB-.07, VZ+.05, .005); box(.015, .075, .015, chrome(), BX+s*.12, YB-.07, VZ+.05, .005)
with Tag('ITEMS'):
    with At(-.76, YB-.13, VZ): lathe([(0, 0), (.034, 0), (.036, .1), (.012, .13), (.012, .155), (0, .155)], paint('#e8795a', .2, coat=.6)); cyl(.006, .04, chrome(), z=.15); box(.05, .012, .01, chrome(), .015, 0, .19, .004)
    with At(-.66, YB-.1, VZ): lathe([(0, 0), (.03, 0), (.032, .07), (.026, .085), (0, .085)], paint('#f2dcae', .3, coat=.4)); cyl(.02, .022, brass(), z=.085)
# ---- low white cabinet right of the vanity: the toothbrush cup stands here, lower than the marble
CZ, CUPX, CUPY = .66, .565, YB-.27
with At(0, YB):
    box(.72, .42, .58, paint('#f6e6c4', .4, scuff=.1), .86, -.22, .06, .012); box(.76, .46, .03, wood('#b57c40', '#eabd7e', 'x', coat=.3), .86, -.23, CZ-.03, .008)
    for s in (-1, 1): box(.33, .02, .50, paint('#f6e6c4', .4), .86+s*.172, -.435, .10, .01); sph(.015, brass(), .86+s*.03, -.455, .42)
    [soft(.36-.02*i, .28, .075, fabric(c, weave=150), 1.02, -.2, CZ+i*.075, r=.6) for i, c in enumerate(('#fbf4e6', '#3f9aa4', '#f0b04a'))]
with Tag('CUP'):
    with At(CUPX, CUPY, CZ): lathe([(0, 0), (.046, 0), (.053, .006), (.060, .125), (.0565, .125), (.050, .010), (0, .010)], paint('#e8593a', .2, coat=.7, bump=0)); torus(.0583, .004, paint('#ffffff', .2, coat=.7), CUPX, CUPY, CZ+.085)
with Tag('BRUSH'):
    with At(CUPX, CUPY, CZ+.012):
        for a, c, tl_ in ((2.5, '#3f9ad0', .30), (3.9, '#f2b02e', .24)):
            with At(.018*math.cos(a), .018*math.sin(a), 0, rz=a, ry=tl_): box(.011, .008, .19, paint(c, .3), 0, 0, 0, .003); box(.014, .02, .03, paint('#ffffff', .5), 0, -.008, .178, .004)
# towel ring, tub with curtain, basket
with At(0, YB):
    torus(.085, .007, brass(), -1.14, -.05, 1.66, RT); curtain(.26, .62, fabric('#e8593a', '#fbe8c0', stripes=.14, plane='zx', weave=160, sw=.14), -1.14, -.055, 1.0, folds=2, amp=.018)
TX, TY0, TY1 = X-.38, -2.2, -.55
box(.74, TY1-TY0, .56, wt, TX, (TY0+TY1)/2, 0, .05, seg=4); box(.56, TY1-TY0-.2, .02, paint('#cfd8d4', .3), TX, (TY0+TY1)/2, .55, .008)
tube([(TX-.4, TY0+.02, 2.02), (TX-.4, TY1+.02, 2.02), (X-.02, TY1+.08, 2.02)], .011, chrome())
with At(TX-.4, (TY0+TY1)/2-.35, .3, rz=pi/2): sheet(lambda u, v: ((u-.5)*.9, .035*math.sin(u*44)*(1.1-.4*v), v*1.7), 90, 8, fabric('#fbe8c6', '#f08a62', stripes=.17, sw=.25, plane='xz'), .004)
with At(-X, -.6, 0, rz=pi/2):
    tube([(-.35, -.06, 1.35), (.35, -.06, 1.35)], .009, brass()); curtain(.42, .72, fabric('#3f9aa4', '#fbe8c0', stripes=.2, plane='zx', weave=150, sw=.12), -.05, -.068, .65, folds=3, amp=.015)
    with At(.55, -.02, 1.75): frame(.24, .3, image(T+'art_hills.png'), brass(), .02)
with At(-1.15, .55): lathe([(0, 0), (.17, 0), (.2, .5), (.21, .52), (.19, .52), (.17, .03), (0, .03)], tiles('#c89a5a', '#a87a40', .03, .02, grout='#6a4420', plane='xz', offset=.5, rough=.7)); soft(.3, .3, .16, fabric('#f2e6ca'), -1.15, .55, .42, wr=.03)
rug(.95, .6, '#f08a62', '#f7bc70', '#fdf0d0', -.2, .85, oval=True)
# ---- hallway: runs along x outside the door, kitchen is at its right end
HX0, HX1, HY = -3.4, 4.4, FY-.12-1.25; hp = wallpaper('#eed6ae', '#e6c998', .11, c3='#fbeccb', dirt=.05); hl = planks('#9a6236', '#d09a5e', .12, 1.2, rough=.32)
slab(HX0, HX1, HY, FY, 0.001, hl); wn = paint('#fbf2e2', .4, scuff=.1)
with Tag('HFAR'):
    with At(0, HY, 0, rz=pi): wall_hole(-HX1, -HX0, H, [], hp, 0) if 0 else None
with At(0, HY): 
    with At(0, 0, 0, rz=pi): pass
bmz = [(HX0, HX1, HY)]
with Tag('HFAR'):
    with At(0, HY, 0, rz=pi): wall_hole(-HX1, -HX0, H, [], hp, 0); box(HX1-HX0, .03, .9, wn, -(HX0+HX1)/2, -.015, 0, .004); box(HX1-HX0, .05, .05, wn, -(HX0+HX1)/2, -.02, .9, .01)
    with At(-.1, HY, 1.5, rz=pi): frame(.5, .38, image(T+'art_meadow.png'), brass(), .02)
    with At(-1.3, HY, 1.5, rz=pi): frame(.3, .38, image(T+'ph_kid.png'), walnut(), .02)
    with At(1.2, HY, 1.5, rz=pi): frame(.3, .38, image(T+'ph_two.png'), walnut(), .02)
with At(0, FY-.12):     # hallway side of the bathroom wall
    wall_hole(HX0, HX1, H, [(DX, DW, 0, 2.04)], hp, -.004, t=.01)
    for a, b in ((HX0, DX-DW/2-.09), (DX+DW/2+.09, HX1)): box(b-a, .03, .9, wn, (a+b)/2, -.02, 0, .004); box(b-a, .05, .05, wn, (a+b)/2, -.025, .9, .01)
    for s in (-1, 1): box(.09, .05, 2.13, tr, DX+s*(DW/2+.045), -.02, 0, .01)
    box(DW+.24, .06, .1, tr, DX, -.025, 2.04, .012)
    for i, (x, im_) in enumerate(((1.0, 'art_hills'), (1.55, 'ph_1971'), (2.2, 'art_sea'))):
        with At(x, -.004, 1.52+.05*(i % 2)): frame(.34, .42 if i % 2 else .28, image(T+im_+'.png'), walnut() if i % 2 else brass(), .02)
with At(HX0, 0, 0, rz=pi/2): wall_hole(HY, FY, H, [], hp, 0)
with At(HX0, (HY+FY)/2-.05, 0, rz=pi/2): door(.84, 2.02, '#e8795a', knob=1)
slab(HX0, HX1, HY, FY, H+.05, plaster('#fbf0dc', dirt=0))
with At(-2.1, FY-.34): box(.7, .3, .04, wood('#9a6230', '#dba45e', 'x', coat=.2), 0, 0, .74, .01); [box(.04, .04, .74, wood('#9a6230', '#dba45e', 'z'), sx*.3, sy*.11, 0, .006) for sx in (-1, 1) for sy in (-1, 1)]
with At(-2.1, FY-.34, .78): plant(.34, '#3f8a94', 12, 4, r=.08, wide=.12)
box(3.2, .7, .012, fabric('#e8593a', '#f7bc70', stripes=.3, weave=90, bump=.8, sw=.2), .3, HY+.68, .002, .004)
# ---- light
S = light('SUN', (0, 0, 0), 14, '#ffd88c', .025); S.matrix_world = Matrix.Translation((0, 6, 5)) @ (Vector((-.95, -1.0, -.95))).to_track_quat('-Z', 'Y').to_matrix().to_4x4()
light('AREA', (WX, YB-.14, 1.76), 26, '#fff0cc', .5, (0, .5, .7), sy=.6); light('AREA', (0, .3, 2.4), 40, '#ffeed6', 1.8, (0, .5, 0), spec=.2); light('AREA', (0, -1.5, 2.2), 30, '#ffe8d0', 1.6, (0, 1.6, .9), spec=.2)
for hx in (-2.0, .6, 3.0): light('AREA', (hx, (HY+FY)/2, 2.4), 24, '#ffe2b0', .8, (hx, (HY+FY)/2, 0), sy=.6, spec=.2)
with At(.6, (HY+FY)/2): cyl(.16, .05, emit('#fff0cc', 2.4), z=H-.05)
light('AREA', (4.2, (HY+FY)/2, 1.5), 50, '#ffd890', 1.0, (0, (HY+FY)/2, 1.1), sy=1.8, spec=.2)
L0 = dict(tint=[1.05, 1.0, .94], shade=[.78, .71, .80], rim=[1.0, .94, .72], ambient=.7)
YOU = (-.14, 1.06, 0); mk = dict(you=YOU, mTL=(MX-MW/2, YM, MZ1), mTR=(MX+MW/2, YM, MZ1), mBR=(MX+MW/2, YM, MZ0), mBL=(MX-MW/2, YM, MZ0), edge=(VX1, CUPY, VZ), cup=(CUPX, CUPY, CZ), top=(.14, CUPY, VZ), floor_door=(DX, FY, 0))
FGI = ('TOP', 'ITEMS', 'CUP', 'BRUSH')
cam('mir', (.42, -.28, 1.60), (-.10, YB, 1.36), 36, fg=FGI, light=dict(L0, dir=[.75, -.6], rim_side=1), marks=mk, notes='over the shoulder; engine mirror')
cam('mirc', (.10, .62, 1.56), (-.12, YB, 1.50), 34, fg=FGI, light=dict(L0, dir=[.75, -.6], rim_side=1), marks=mk, notes='closer, for the face in the glass')
cam('front', (-.10, YB-.10, 1.48), (-.14, -1.2, 1.18), 29, 2.2, 1.1, nocam=('TOP', 'ITEMS'), light=dict(L0, dir=[-.6, -.7], rim_side=-1), marks=mk, notes='from the mirror back at the door and the hallway')
cam('sink', (.62, .78, 1.36), (.30, YB-.24, .84), 36, 5.6, 1.05, fg=('CUP',), light=dict(L0, dir=[.5, -.8]), marks=mk, notes='marble top, edge and the cup')
cam('cup', (.46, .98, .98), (.57, YB-.2, .80), 46, 3.2, .78, fg=('CUP',), light=dict(L0, dir=[.5, -.8]), marks=mk, notes='the cup, close')
cam('hall', (2.55, HY+.42, 1.45), (-.35, FY-.42, 1.18), 32, light=dict(L0, dir=[.5, -.85], rim_side=1), marks=dict(out=(.02, FY-.50, 0), run0=(-3.0, HY+.7, 0)), notes='hallway towards the bathroom door')
cam('hallcu', (1.30, HY+.30, 1.42), (-.1, FY-.35, 1.28), 36, 1.6, 1.55, light=dict(L0, dir=[.5, -.85], rim_side=1), marks=dict(out=(.02, FY-.50, 0)), notes='closer')
for o in bpy.data.objects:
    if o.type == 'LIGHT': o.visible_glossy = False
if __name__ == '__main__': main('bathm', exposure=.35)
