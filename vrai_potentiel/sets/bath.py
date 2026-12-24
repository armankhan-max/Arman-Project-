import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_a import *; from lib_a import _stack
import lib_a
T = f'{W}/build/la/'
reset(); OPT.update(('day', 'fronton')); X, YB, YF, H = 1.35, 2.0, -1.15, 2.45
world('#4a4c86', .30)
FY = -2.6
slab(-X, X, FY, YB, 0, tiles('#f0e6d0', '#2f5f68', .15, checker=True, grout='#7a7468', gw=.003, rough=.18, wear=.3))
tl = tiles('#8fc4bc', '#a2d0c4', .12, .12, grout='#e6e0cc', gw=.0028, plane='xz', rough=.12, wear=.22, bump=.4); up = plaster('#e2b48a', '#d29f74', dirt=0, bump=.2); bd = paint('#2f6f74', .2, coat=.6, var=.1)
wt = paint('#f4efe2', .16, coat=.8, var=.04, bump=.01); TH = 1.32
WX = .98     # small window on back wall right
def tiled(x0, x1):
    box(x1-x0, .02, TH, tl, (x0+x1)/2, -.01, 0, 0); box(x1-x0, .032, .05, bd, (x0+x1)/2, -.014, TH, .01); box(x1-x0, .03, .1, bd, (x0+x1)/2, -.014, 0, .008)
wall_hole(-X, X, H, [(WX, .46, 1.45, .62)], up, YB)
with At(0, YB): tiled(-X, X)
with At(-X, 0, 0, rz=pi/2): wall_hole(FY, YB, H, [], up, 0); tiled(FY, YB)
with At(X, 0, 0, rz=-pi/2): wall_hole(-YB, -FY, H, [], up, 0); tiled(-YB, -FY)
with At(0, FY, 0, rz=pi):
    wall_hole(-X, X, H, [], up, 0); tiled(-X, -.42); tiled(.62, X)
    with At(.1): door(.86, 2.02, '#3f7a78', knob=1)
    with At(-.88, 0, 1.75): frame(.3, .38, image(T+'art_sea.png'))
slab(-X, X, FY, YB, H+.05, plaster('#efe0c4', dirt=0))
# window
with At(WX, YB):
    window(.46, .62, [(T+'city_night.png', 1.3, 'night'), (T+'morning.png', 2.4, 'day')], 1.45, panes=(1, 2), fr=paint('#f4ead6', .45), vscale=3.4)
    with Tag('day'): box(.006, .30, .62, emit('#fff0d4', .75), .226, .13, 1.45, 0)
    with At(-.1, -.09, 1.42): plant(.16, '#d9a53a', 9, 3, r=.05, wide=.06)
    with At(.12, -.08, 1.42): lathe([(0, 0), (.028, 0), (.03, .09), (.012, .12), (.012, .15), (0, .15)], glass('#a8e0d0', .3))
# ---- sink + mirror  (mirror plane y = YM)
MX, MW, MZ0, MZ1 = 0.0, .74, 1.16, 1.98; YM = YB-.045
with At(0, YB):
    ringframe(MW+.1, MZ1-MZ0+.1, .07, MW, MZ1-MZ0, .035, .05, wood('#8a5526', '#c98d4c', 'x', coat=.3), MX, -.06, (MZ0+MZ1)/2)
    mt = lib_a.N('mirror'); g = mt.n('BsdfGlossy', {0: (.90, .94, .95, 1), 1: .0}); mt.t.links.new(g.outputs[0], mt.out.inputs[0])
    box(MW+.02, .01, MZ1-MZ0+.02, mt.m, MX, YM-YB+.005, MZ0-.01, 0)
    # lamp over the mirror
    box(.62, .05, .07, brass(), 0, -.03, 2.12, .015)
    for x in (-.22, 0, .22): cyl(.022, .05, brass(), x, -.07, 2.13, rot=RT); 
    with Tag('night'): [sph(.052, emit('#ffe2b0', 5.), x, -.135, 2.155) for x in (-.22, 0, .22)]
    with Tag('day'): [sph(.052, paint('#fff6e6', .15, coat=1.), x, -.135, 2.155) for x in (-.22, 0, .22)]
    # shelf + glass items
    box(.72, .13, .02, wt, 0, -.07, 1.06, .008); 
    with At(-.26, -.07, 1.08):
        lathe([(0, 0), (.034, 0), (.036, .095), (.032, .095), (.03, .008), (0, .008)], paint('#d9583a', .2, coat=.6))
        for a, c in ((.3, '#3f9ad0'), (2.6, '#f2b02e')):
            with At(rz=a, ry=.2): box(.009, .006, .16, paint(c, .3), 0, 0, .01, .002); box(.011, .016, .028, paint('#ffffff', .5), 0, -.005, .165, .003)
    with At(-.12, -.07, 1.08, rz=.3): soft(.035, .11, .03, paint('#f4f4ee', .3, coat=.4), 0, 0, 0, r=.6); 
    with At(.14, -.07, 1.08): lathe([(0, 0), (.03, 0), (.03, .1), (.012, .125), (.012, .15), (0, .15)], paint('#2f6f98', .2, coat=.6))
    with At(.24, -.07, 1.08): lathe([(0, 0), (.026, 0), (.028, .06), (.022, .075), (0, .075)], paint('#e8d8a8', .3, coat=.4)); cyl(.018, .02, brass(), z=.075)
    with At(.31, -.07, 1.08): cyl(.02, .085, chrome())
    # basin (pedestal)
    BZ = .86; oval = lambda k, z, dy=0: None
    b = lathe([(0, -.13), (.12, -.125), (.2, -.07), (.255, -.01), (.27, .0), (.275, .012), (.262, .02), (.235, .012), (.2, -.03), (.13, -.085), (0, -.1)], wt, 0, -.27, BZ); b.scale = (1.12, .86, 1)
    box(.56, .12, .05, wt, 0, -.07, BZ-.03, .02, seg=4); lathe([(.13, 0), (.12, .05), (.075, .2), (.07, .5), (.11, .72), (.14, .78)], wt, 0, -.2, 0)
    tube([(0, -.09, BZ+.01), (0, -.09, BZ+.13), (0, -.15, BZ+.17), (0, -.21, BZ+.12)], .014, chrome()); [(cyl(.014, .04, chrome(), s*.13, -.085, BZ+.01), box(.07, .014, .014, chrome(), s*.13, -.085, BZ+.05, .005), box(.014, .07, .014, chrome(), s*.13, -.085, BZ+.05, .005)) for s in (-1, 1)]; sph(.024, paint('#f0b8a0', .4, coat=.3), .2, -.16, BZ+.025, (1.4, 1, .6))
    # towel ring left with towel, cabinet right below window
    torus(.085, .007, brass(), -.72, -.05, 1.52, RT); curtain(.26, .62, fabric('#d9583a', '#f0dcae', stripes=.14, plane='zx', weave=160, sw=.14), -.72, -.055, .86, folds=2, amp=.018)
    with At(.98, 0): box(.5, .34, .62, paint('#e9d8b0', .4, scuff=.2), 0, -.18, .08, .012); box(.44, .02, .5, paint('#e9d8b0', .4), 0, -.355, .14, .01); sph(.015, brass(), -.17, -.375, .42); [soft(.4-.02*i, .28, .075, fabric(c, weave=150), .0, -.18, .70+i*.075, r=.6) for i, c in enumerate(('#f4ead6', '#3f8a94', '#e0a030'))]
# ---- toilet left, tub + shower curtain (behind the viewer / right-hand side)
with At(-X+.36, .95, 0, rz=pi/2): 
    pass
with At(-X, .75, 0, rz=pi/2):
    box(.42, .19, .38, wt, 0, -.12, .42, .04, seg=4); box(.45, .22, .035, wt, 0, -.12, .80, .015); lathe([(.13, 0), (.11, .08), (.12, .2), (.19, .36), (.2, .4), (0, .4)], wt, 0, -.42, 0).scale = (1, 1.25, 1); cyl(.205, .035, paint('#8a5526', .3, coat=.4), 0, -.42, .4, bev=.012).scale = (1, 1.22, 1); cyl(.03, .02, chrome(), .12, -.12, .835)
# tub along the right wall toward the front, visible in mirror/front view
TX, TY0, TY1 = X-.38, -2.55, -.95
box(.74, TY1-TY0, .56, wt, TX, (TY0+TY1)/2, 0, .05, seg=4); box(.56, TY1-TY0-.2, .02, paint('#cfd8d4', .3), TX, (TY0+TY1)/2, .55, .008); 
tube([(TX-.4, TY0+.02, 2.02), (TX-.4, TY1+.02, 2.02), (X-.02, TY1+.08, 2.02)], .011, chrome())
with At(TX-.4, (TY0+TY1)/2-.1, .3, rz=pi/2): curtain(1.5, 1.7, fabric('#f3e2c4', '#3f9a94', stripes=.0, weave=80, bump=.2), 0, 0, 0, folds=11, amp=.035) if 0 else sheet(lambda u, v: ((u-.5)*1.35, .035*math.sin(u*62)*(1.1-.4*v), v*1.7), 110, 8, fabric('#f3dcb8', '#d9704a', stripes=.17, sw=.25, plane='xz'), .004)
with At(-X, -1.35, 0, rz=pi/2):   # towel rail + laundry basket on the left wall near the door
    tube([(-.35, -.06, 1.35), (.35, -.06, 1.35)], .009, brass()); curtain(.42, .72, fabric('#3f8a94', '#f0dcae', stripes=.2, plane='zx', weave=150, sw=.12), -.05, -.068, .65, folds=3, amp=.015); 
    with At(.1, -.25): lathe([(0, 0), (.17, 0), (.2, .5), (.21, .52), (.19, .52), (.17, .03), (0, .03)], tiles('#c89a5a', '#a87a40', .03, .02, grout='#6a4420', plane='xz', offset=.5, rough=.7)); soft(.3, .3, .16, fabric('#e8dcc0'), 0, 0, .42, wr=.03)
    with At(-.62, -.02, 1.75): frame(.24, .3, image(T+'art_hills.png'), brass(), .02)
rug(.85, .55, '#d9704a', '#e8a05a', '#f4e4c0', 0, .95, oval=True)
# step stool for the kid
with At(.0, 1.38):
    m = paint('#e0a030', .4, scuff=.4); box(.42, .3, .035, m, 0, 0, .2, .012, seg=3); [box(.03, .27, .2, m, s*.17, 0, 0, .006, (0, s*.08, 0)) for s in (-1, 1)]
def tagall_stool(): pass
# ---- lights
for x in (-.22, 0, .22): light('POINT', (x, YB-.16, 2.13), 11, '#ffcf8a', .06, tag='night')
light('AREA', (0, .2, 2.4), 12, '#ffc98a', 1.4, (0, .2, 0), tag='night', spec=.2); light('AREA', (0, -.9, 2.38), 11, '#8f8ae8', 1.6, (0, -.6, 0), tag='night', spec=.2); light('AREA', (WX, YB-.12, 1.75), 5, '#7f90ff', .45, (0, .6, .8), sy=.6, tag='night')
light('SUN', (0, 6, 5), 7, '#ffdf9c', .02, tag='day').matrix_world = Matrix.Translation((0, 6, 5)) @ (Vector((-.75, -1.25, -.95))).to_track_quat('-Z', 'Y').to_matrix().to_4x4()
light('AREA', (WX, YB-.14, 1.76), 26, '#fff0cc', .5, (0, .5, .7), sy=.6, tag='day'); light('AREA', (0, .3, 2.4), 34, '#ffe6c0', 1.8, (0, .5, 0), tag='day', spec=.2); light('AREA', (0, -1.6, 1.9), 24, '#ffe0c4', 1.6, (0, 1.6, .9), tag='day', spec=.2)
nl = dict(dir=[0, -1], tint=[1.0, .92, .80], shade=[.46, .42, .62], rim=[.6, .62, 1.0], rim_side=0, ambient=.35)
dl = dict(dir=[.75, -.6], tint=[1.08, 1.0, .88], shade=[.8, .7, .68], rim=[1.0, .92, .65], rim_side=1, ambient=.7)
YOU = (.0, 1.08, 0); refl = (0.0, 2*YM-1.08, 0)
OPT.discard('fronton')
cam('mirror', (.40, -.02, 1.56), (.03, YB, 1.47), 38, light=nl, marks=dict(you_front=YOU, you_reflected=refl), hide=(),
    notes='true mirror: plate already shows the reflected room. Clip the mirrored YOU to polygon "mirror" (px TL,TR,BR,BL) at you_reflected (facing us, flipped); the back-of-shoulder YOU stands at you_front, drawn last.',
    extra=dict(mirror=lambda P: [[float(v) for v in proj(P, p)] for p in ((MX-MW/2, YM, MZ1), (MX+MW/2, YM, MZ1), (MX+MW/2, YM, MZ0), (MX-MW/2, YM, MZ0))]))
cam('front', (0, YB-.12, 1.5), (0.0, -1.0, 1.42), 32, .7, .95, ev=.45, light=nl, marks=dict(you=YOU, pop_door=(-.1, -2.0, 0)), notes='from the mirror looking back at the person; blurred. No fg.')
cam('kid', (-.60, -.95, 1.22), (.14, YB, .80), 28, light=dl, hide=('night',), only=('day',), marks=dict(kid=(.0, 1.38, .235), pop_right=(.72, 1.05, 0), kid_floor=(-.35, .75, 0)), notes='morning, warm. kid stands ON the yellow step stool (mark z=.235) at the sink; Pop at pop_right.')
for o in bpy.data.objects:
    if o.type == 'LIGHT': o.visible_glossy = False
if __name__ == '__main__': main('bath', exposure=.6)
