from lib_b import *
# Girls' restroom. Mirror wall y=+2, stalls y=-1.6, entry door x=-3 (y=-.35), window on the right wall x=+3.1
reset(); R = random.Random(5)
brass = metal('#d9a441', .22, na=.1); chrome = metal('#c9d2e2', .22, na=.06); white = mat('#fdfaf4', .3, coat=.5); por = mat('#fdfdff', .12, na=.05, coat=.9); dk = mat('#3a3560', .5)
wall_c = mat('#f9dcd6', .8, '#f4cbc4', ns=.6, bump=.12, bs=14, world=True); coral = mat('#ee7d72', .35, '#e46f66', coat=.45); coral2 = mat('#d9635c', .4, coat=.3); teal = mat('#3fa6a3', .35, coat=.4)
XL, XR, YM, YS, YB = -3.0, 3.1, 2.0, -1.6, -3.2; H = 2.9
def tilew(axis, col='#8fd0cb', c2='#7cc4c0', w=.16, h=.16): return bricks(col, c2, '#f4f8f4', plane=axis, w=w, h=h, ms=.006, rough=.14, bump=.35, off=0, var=.5, glossy=.7, soot=0)
box((.05, -.6, -.05), (6.3, 5.4, .1), checker('#f7f4f0', '#b9c4ea', .26, rough=.13, coat=.7, grout='#9aa0c0', dirt=.05), 0)
# mirror wall
with into('MWALL'):
    box((.05, YM+.1, H/2), (6.3, .2, H), wall_c, 0); box((.05, YM-.01, .48), (6.3, .04, .96), tilew('xz'), 0); box((.05, YM-.02, .98), (6.3, .07, .04), white, .012); box((.05, YM-.02, .06), (6.3, .06, .12), teal, .01)
    # long mirror with round corners in a brass frame
MX0, MX1, MZ0, MZ1 = -2.05, 2.05, 1.07, 2.28; YP = YM-.05
import lib_b
m_, t_ = lib_b._new('mirror'); g_ = t_.n('ShaderNodeBsdfGlossy', {0: (.93, .95, .97, 1), 'Roughness': 0.0}); o_ = t_.n('ShaderNodeOutputMaterial'); t_.l.new(g_.outputs[0], o_.inputs[0])
with into('MWALL'):
    box(((MX0+MX1)/2, YP+.03, (MZ0+MZ1)/2), (MX1-MX0+.12, .05, MZ1-MZ0+.12), brass, .03); box(((MX0+MX1)/2, YP+.0025, (MZ0+MZ1)/2), (MX1-MX0, .005, MZ1-MZ0), m_, 0)
    for x in (-1.3, 0, 1.3): cyl((x, YP-.02, 2.50), .035, .10, brass, rot=(math.pi/2, 0, 0)); sph((x, YP-.13, 2.50), .10, emit('#fff1d2', 3.2)); 
def sink(x, coll, handle=True):
    with into(coll):
        # basin: rounded block with a hollow, brass legs
        y = 1.62
        b = lathe((x, y, .0), [(0, .70), (.10, .71), (.17, .74), (.215, .80), (.235, .865), (.25, .875), (.285, .872), (.295, .855), (.29, .80), (.24, .70), (.15, .645), (0, .64)], por, n=64, scale=(1.12, .92, 1))
        box((x, 1.875, .855), (.60, .16, .045), por, .02); cyl((x, y, .702), .03, .012, chrome); 
        for s in (-1, 1): tube([(x+s*.25, 1.45, .80), (x+s*.25, 1.45, .02)], .014, brass); tube([(x+s*.25, 1.86, .80), (x+s*.25, 1.86, .02)], .014, brass); tube([(x+s*.25, 1.45, .30), (x+s*.25, 1.86, .30)], .009, brass)
        tube([(x-.25, 1.45, .30), (x+.25, 1.45, .30)], .009, brass); tube([(x, y, .64), (x, y, .42), (x, y+.08, .36), (x, 1.95, .38)], .022, chrome)
        # faucet
        cyl((x, 1.86, .905), .036, .05, brass, bevel=.008); tube([(x, 1.86, .90), (x, 1.86, 1.09), (x, 1.82, 1.145), (x, 1.75, 1.155), (x, 1.69, 1.13), (x, 1.672, 1.085)], .019, brass); cyl((x, 1.672, 1.083), .024, .03, brass, bevel=.004)
        cyl((x+.13, 1.875, .905), .026, .05, brass, bevel=.006); cyl((x+.13, 1.875, .95), .012, .06, brass)
        box((x-.2, 1.88, .90), (.075, .05, .035), mat('#f4b6c8', .4, coat=.3), .016)
    with into('HND' if x == 0 else coll):
        if handle: cyl((x+.13, 1.875, .985), .02, .025, brass, bevel=.005); [box((x+.13, 1.875, .988), (.105, .018, .018) if a else (.018, .105, .018), brass, .008) for a in (0, 1)]; [sph((x+.13+a, 1.875+b, .988), .0135, brass) for a, b in ((.053, 0), (-.053, 0), (0, .053), (0, -.053))]
sink(-1.3, 'SKL'); sink(0, 'SK'); sink(1.3, 'SKR')
# stalls
def stallfront(x, k, open_=0, coll='STF'):
    with into(coll):
        w = .86; box((x, YS, 1.10), (w-.02, .04, 1.72), coral, .012); box((x, YS+.022, 1.10), (w-.16, .012, 1.56), coral2, .008); box((x, YS+.03, 1.10), (w-.20, .012, 1.52), coral, .008)
        cyl((x+.33, YS+.05, 1.08), .03, .02, chrome, rot=(math.pi/2, 0, 0)); sph((x+.33, YS+.065, 1.08), .017, emit('#6fe08a' if k else '#6fe08a', 1.2), scale=(1, .4, 1)); box((x+.24, YS+.06, 1.0), (.03, .03, .16), chrome, .01)
for i, x in enumerate((-1.3, 0, 1.3)): stallfront(x, i)
with into('STF'):
    for x in (-1.95, -.65, .65, 1.95): box((x, YS, 1.13), (.42, .05, 1.9), white, .012) if abs(x) < 1 else box((x, YS, 1.13), (.42, .05, 1.9), white, .012)
    for x in (-2.58, 2.63): box((x, YS, 1.13), (.86, .05, 1.9), white, .012)
    box((.05, YS, 2.13), (6.2, .07, .06), chrome, .015)
    for x in (-1.95, -.65, .65, 1.95): cyl((x, YS, .09), .02, .18, chrome)
for x in (-1.95, -.65, .65, 1.95): 
    with into('PART'): box((x, (YS+YB)/2, 1.13), (.035, YS-YB, 1.8), white, .01); cyl((x, YS-.5, .1), .018, .2, chrome); cyl((x, YB+.4, .1), .018, .2, chrome)
with into('BACK'): box((.05, YB-.1, H/2), (6.3, .2, H), wall_c, 0); box((.05, YB+.01, .6), (6.3, .04, 1.2), tilew('xz'), 0)
for x in (-1.3, 0, 1.3):
    with into('WC'): lathe((x, YB+.42, 0), [(.12, 0), (.10, .1), (.12, .2), (.19, .36), (.21, .40), (0, .40)], por, scale=(1, 1.25, 1)); cyl((x, YB+.42, .42), .215, .04, teal).scale = (1, 1.2, 1); box((x, YB+.12, .62), (.42, .18, .40), por, .04)
# inside face of the middle door (seen from the stall)
with into('INS'):
    cyl((-.33, YS-.04, 1.55), .012, .05, chrome, rot=(math.pi/2, 0, 0)); tube([(-.33, YS-.06, 1.55), (-.33, YS-.09, 1.52), (-.33, YS-.09, 1.56)], .008, chrome)
# left wall with the entry door
DY = -.35; DW = 1.0
with into('LW'):
    box((XL-.1, (YS-3+DY-DW/2)/2 if 0 else (YB+DY-DW/2)/2, H/2), (.2, DY-DW/2-YB, H), wall_c, 0); box((XL-.1, (DY+DW/2+YM)/2, H/2), (.2, YM-DY-DW/2, H), wall_c, 0); box((XL-.1, DY, (2.1+H)/2), (.2, DW, H-2.1), wall_c, 0)
    box((XL+.01, (YB+DY-DW/2)/2, .6), (.04, DY-DW/2-YB-.1, 1.2), tilew('yz'), 0); box((XL+.01, (DY+DW/2+YM)/2, .6), (.04, YM-DY-DW/2-.1, 1.2), tilew('yz'), 0); box((XL+.03, (DY+DW/2+YM)/2+.05, 1.215), (.06, YM-DY-DW/2-.1, .05), white, .012)
    for s in (-1, 1): box((XL-.08, DY+s*(DW/2+.05), 1.07), (.26, .1, 2.14), white, .015)
    box((XL-.08, DY, 2.16), (.26, DW+.2, .12), white, .015)
    # bin, hand dryer, poster (shapes only)
    cyl((XL+.33, 1.15, 0), .16, .52, mat('#59638f', .4, coat=.4), r2=.19, z0=True); cyl((XL+.33, 1.15, .52), .195, .03, chrome, z0=True); box((XL+.09, 1.15, 1.42), (.16, .26, .24), chrome, .05); box((XL+.12, 1.15, 1.28), (.09, .12, .05), dk, .01)
with into('ED'):
    box((XL-.10, DY, 1.05), (.055, DW-.01, 2.09), teal, .012); box((XL-.065, DY, 1.05), (.012, DW-.18, 1.9), mat('#4fb8b3', .35, coat=.4), .01); box((XL-.055, DY, 1.55), (.02, .44, .56), white, .012); box((XL-.042, DY, 1.55), (.01, .36, .48), emit('#dff0ff', 1.5), 0)
    box((XL-.05, DY+.36, 1.05), (.03, .10, .30), brass, .01); box((XL-.055, DY, .16), (.02, DW-.1, .22), brass, .006)
# hallway glimpse behind the door
with into('HALL'): box((XL-2.2, DY, 1.4), (.1, 5, 3.2), mat('#f7eddd', .8), 0); box((XL-2.12, DY, .5), (.06, 5, 1.0), mat('#7fb7a4', .5), 0); box((XL-1.2, DY, -.06), (2.2, 5, .1), mat('#e4ead8', .3), 0); [box((XL-1.95, DY-1.7+i*.43, 1.03), (.3, .41, 1.96), mat('#3f7fc4', .38, coat=.4), .015) for i in range(9)]; area((XL-1.0, DY, 2.9), (XL-1.6, DY, 0), '#fff4e2', 90, 1.4, gloss=False)
# right wall: frosted window, plant
with into('RW'):
    box((XR+.1, -.6, H/2), (.2, 5.4, H), wall_c, 0); box((XR-.01, -.6, .6), (.04, 5.4, 1.2), tilew('yz'), 0); box((XR-.03, .3, 1.85), (.1, 1.3, .95), white, .02); box((XR-.085, .3, 1.85), (.02, 1.14, .8), emit('#e6f4ff', 3.0), 0); box((XR-.1, .3, 1.85), (.03, .04, .8), white, .005)
# ceiling
with into('CEIL'):
    box((.05, -.6, H+.05), (6.3, 5.4, .1), mat('#fffaf2', .9), 0)
    for x in (-1.5, 1.5): box((x, .2, H-.02), (1.3, .5, .05), chrome, .02); box((x, .2, H-.05), (1.2, .4, .02), emit('#fff8ec', 4.), 0)
# plants / colour accents on a shelf
with into('LW'):
    box((XL+.2, 1.62, 1.62), (.3, .5, .035), white, .01); lathe((XL+.2, 1.7, 1.64), [(0, 0), (.07, 0), (.09, .13), (.08, .13), (0, .11)], mat('#f2b33d', .4, coat=.4)); [sph((XL+.2+R.uniform(-.09, .09), 1.7+R.uniform(-.09, .09), 1.84+R.uniform(0, .16)), .07, mat('#4f9d5a', .7), scale=(1, 1, 1.4)) for _ in range(9)]
sky([(0, '#eaf2ff'), (1, '#a8d0f4')], .45, 1.)
for x in (-1.6, 0, 1.6): area((x, .3, 2.75), (x, .3, 0), '#fff4e4', 34, 1.2, .7, gloss=False)
area((2.9, .3, 1.9), (0, -.2, .8), '#eaf4ff', 44, 1.2, .9, gloss=False); area((0, 1.2, 2.5), (0, -1.6, .9), '#fff2ee', 16, 2.4, .6, gloss=False); area((0, -2.4, 2.7), (0, -2.4, 0), '#fff2ee', 40, 1.8, .6, gloss=False); area((0, 0, 1.9), (0, 0, 3), '#fff4ee', 26, 4, 2, gloss=False)
LOOK.update(exp=.82, sat=1.16, wb=(1., 1., 1.), haze=(60, '#fff0ee', .08, .8), shadow=(.14, .10, .26), bloom=.13)
L = dict(dir=[-.42, -.86], tint=[1, 1, 1], shade=[.80, .78, .95], rim=[1, 1, 1], rim_side=0, ambient=.7)
def hide(*n):
    def f():
        for k in ('MWALL', 'SKL', 'SK', 'SKR', 'HND', 'STF', 'PART', 'BACK', 'WC', 'INS', 'LW', 'ED', 'HALL', 'RW', 'CEIL'):
            for o in bpy.data.collections[k].objects: o.hide_render = k in n
    return f
def ghost(*n):
    """gone from camera, still lights and mirrors nothing"""
    return hide(*n)
MQ = dict(mTL=(MX0, YP, MZ1), mTR=(MX1, YP, MZ1), mBR=(MX1, YP, MZ0), mBL=(MX0, YP, MZ0))
cam('mir', (1.0, -.62, 1.56), (.10, 2, 1.36), 33, None, None, None, L, dict(tum=(0, 1.12, 0), **MQ), 'over the shoulder, true mirror', pre=hide())
cam('mirw', (.95, -1.45, 1.60), (-.05, 2, 1.36), 30, None, None, None, L, dict(tum=(0, 1.12, 0), chloe=(-.55, 1.0, 0), sienna=(.45, .75, 0), g1=(1.2, .3, 0), **MQ), 'everybody in the mirror', pre=hide())
cam('front', (0, 4.0, 1.42), (0, -1.5, 1.10), 34, None, None, {'fg': ['SK', 'HND']}, L, dict(tum=(0, 1.12, 0), chloe=(.55, .95, 0), sienna=(-.45, .6, 0)), 'from the mirror wall', pre=hide('MWALL', 'SKL', 'SKR'))
cam('sidew', (6.0, .15, 1.30), (-3, .15, 1.02), 36, None, None, {'fg': ['SK']}, L, dict(tum=(0, 1.05, 0), chloe=(0, .3, 0), stall=(0, -1.45, 0), door=(-2.7, -.35, 0)), 'arena from the side', pre=hide('RW', 'SKR'))
cam('sidewo', (6.0, .15, 1.30), (-3, .15, 1.02), 36, None, None, {'fg': ['SK']}, L, dict(tum=(0, 1.05, 0)), 'arena, entry door open', pre=hide('RW', 'SKR', 'ED'))
cam('side', (3.0, 1.05, 1.22), (-3, 1.12, 1.08), 34, 5.6, 3.0, {'fg': ['SK']}, L, dict(tum=(0, 1.05, 0), chloe=(0, .3, 0)), 'profile at the sink', pre=hide('RW', 'SKR'))
cam('stall', (.02, -4.55, 1.42), (0, -1.6, 1.16), 37, None, None, None, L, dict(tum=(0, -1.95, 0)), 'inside the stall', look=dict(exp=1.25), pre=hide('BACK', 'WC', 'MWALL', 'SKL', 'SK', 'SKR', 'HND'))
cam('door', (2.3, .05, 1.32), (-3, -.22, 1.10), 33, None, None, None, L, dict(chloe=(-1.2, -.2, 0), sienna=(-1.7, .3, 0), g1=(-1.9, -.7, 0)), 'entry door closed', pre=hide('RW'))
cam('dooro', (2.3, .05, 1.32), (-3, -.22, 1.10), 33, None, None, None, L, dict(chloe=(-1.2, -.2, 0)), 'entry door open', pre=hide('RW', 'ED'))
cam('tap', (.40, 1.02, 1.36), (.045, 1.80, .955), 40, 4.0, .85, None, L, dict(), 'faucet close, without handle', pre=hide('HND'))
cam('floor', (0, -.75, 1.75), (0, .35, 0), 30, None, None, None, L, dict(), 'tiles', pre=hide())
go('rest')
