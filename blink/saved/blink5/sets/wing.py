from lib_b import *
# the art wing: double doors, painted lockers, a supply closet, a gym mat leaning on the plaster
reset(); R = random.Random(12)
st = metal('#c3cbda', .36, na=.06); dkm = mat('#3a3a5c', .5); white = mat('#fbf6ea', .45); plas = mat('#ffe6c9', .85, '#f6d3ad', ns=.8, bump=.22, bs=14, world=True); dado = mat('#7d6cc9', .5, '#7060ba', ns=1, coat=.25, world=True); oakw = wood('#c98a4a', '#9a5e2c', 'x'); oz = wood('#c98a4a', '#9a5e2c', 'z')
PC = ['#e2574c', '#f2b33d', '#3fa9a0', '#4f86d8', '#9a6fd0', '#ee8fb0', '#7fb04a', '#f08a3c']
OP = 'o' in sys.argv[2].replace('out','').replace('wide','')
FL = checker('#f3e4cf', '#cdbfe8', .5, rough=.18, coat=.6, grout='#9a8fb0', dirt=.12)
box((0, -1.2, -.05), (15, 7.8, .1), FL, 0)
def wall(x0, x1, z0=0, z1=3.3): box(((x0+x1)/2, 2.6, (z0+z1)/2), (x1-x0, .2, z1-z0), plas, 0)
DX, DW = -4.7, 2.0; CX, CW = 1.95, 1.05          # exit doors, closet opening
wall(-7.5, DX-DW/2); wall(DX+DW/2, CX-CW/2); wall(CX+CW/2, 7.5); wall(DX-DW/2, DX+DW/2, 2.25); wall(CX-CW/2, CX+CW/2, 2.15)
for a, b in ((-7.5, DX-DW/2-.1), (DX+DW/2+.1, CX-CW/2-.1), (CX+CW/2+.1, 7.5)): box(((a+b)/2, 2.48, .5), (b-a, .05, 1.0), dado, 0); box(((a+b)/2, 2.455, 1.03), (b-a, .09, .07), oakw, .01); box(((a+b)/2, 2.45, .06), (b-a, .08, .12), dkm, .01)
for s in (-1, 1): box((s*7.4, .2, 1.65), (.2, 5, 3.3), plas, 0); box((s*7.28, .2, .5), (.05, 5, 1.0), dado, 0)
box((0, .2, 3.35), (15, 5, .1), mat('#fbf6ec', .9), 0); [box((x, .2, 3.295), (.03, 5, .03), mat('#c9c2b4', .8), 0) for x in np.arange(-7, 7.5, 1.2)]
for x in (-4.6, -1.4, 1.8, 5.0): box((x, .2, 3.26), (1.4, .5, .07), st, .02); box((x, .2, 3.22), (1.3, .4, .02), emit('#fff6e2', 5), .005)
# exit double doors: frame, and either leaves or the bright hall outside
for s in (-1, 1): box((DX+s*(DW/2+.05), 2.47, 1.14), (.1, .16, 2.28), white, .012)
box((DX, 2.47, 2.31), (DW+.2, .16, .12), white, .012)
box((DX, 2.46, 2.62), (.5, .05, .22), emit('#58e08c', 2.2), .01)
with into('DS'):
    for t in (-1, 1): box((DX+t*.5, 2.50, 1.12), (.98, .06, 2.22), mat('#e2574c', .42, coat=.35), .012); box((DX+t*.5, 2.463, 1.55), (.52, .02, .72), white, .01); box((DX+t*.5, 2.45, 1.55), (.44, .01, .64), emit('#dff0ff', 1.6), 0); box((DX+t*.5, 2.44, 1.02), (.72, .05, .06), st, .015); box((DX+t*.5, 2.462, .22), (.86, .02, .30), st, .006)
box((DX, 5.2, 1.6), (6, .1, 3.2), mat('#bfe0d4', .8), 0); box((DX, 3.9, -.05), (4, 2.6, .1), checker('#efe6d6', '#a9cfc6', .5, rough=.2, coat=.5), 0); area((DX, 3.6, 2.9), (DX, 4.6, .4), '#fff8e8', 70, 1.8, gloss=False); [box((DX+k*.46-.7, 5.05, 1.0), (.44, .3, 1.96), mat('#3f7fc4', .4, coat=.4), .015) for k in range(4)]
# lockers, painted by the art kids
w = .44; n = 9; x0 = -3.15
LC = ['#f0a63c', '#ee7a5a', '#4fb3a6', '#8a78d8', '#ee8fb0']
for i in range(n):
    x = x0+(i+.5)*w; c = LC[i % 5]; y = 2.29; f = y-.215
    box((x, y, 1.03), (w-.015, .42, 1.96), mat(c, .38, coat=.4, na=.15), .015); box((x, f, 1.03), (w-.06, .02, 1.86), mat(dark(c, .94), .35, coat=.5), .012)
    for j in range(4): box((x, f-.014, 1.7+j*.05), (.2, .012, .014), dkm, .003); box((x, f-.014, .25+j*.05), (.2, .012, .014), dkm, .003)
    box((x+.13, f-.02, 1.05), (.035, .035, .13), st, .008)
    q = random.Random(i+3)
    for k in range(3): sph((x+q.uniform(-.13, .13), f-.012, q.uniform(.55, 1.5)), q.uniform(.03, .07), mat(q.choice(PC), .5), scale=(1, .12, 1))
box((x0+n*w/2, 2.29, 2.06), (n*w, .44, .1), mat('#6a5aa8', .5), .01); box((x0+n*w/2, 2.28, .03), (n*w, .38, .06), dkm, 0)
for i, (c, h) in enumerate((('#e2574c', .22), ('#f2b33d', .30), ('#4f86d8', .18), ('#3fa9a0', .26))): cyl((-2.7+i*.23, 2.28, 2.11), .08, h, mat(c, .4, coat=.4), z0=True)
[tube([(-1.2+i*.10, 2.28, 2.13), (-1.0+i*.10, 2.28, 2.13+.0)], .05, mat(PC[i*2], .8)) for i in range(4)]
# framed paintings
def art(x, z, w, h, k):
    r = random.Random(k); box((x, 2.485, z), (w+.08, .04, h+.08), oakw, .01); box((x, 2.46, z), (w, .02, h), mat(['#fff8ea', '#cfe8f8', '#ffe9a8', '#ffd3cc'][k % 4], .8), 0)
    for i in range(5): sph((x+r.uniform(-w*.36, w*.36), 2.45-.001*i, z+r.uniform(-h*.34, h*.34)), r.uniform(.07, .15), mat(r.choice(PC), .7), scale=(1, .03, 1))
art(-2.4, 2.72, .8, .46, 1); art(-1.2, 2.72, .9, .46, 2); art(0, 2.72, .8, .46, 3); art(-6.3, 1.85, .7, .9, 5); art(3.95, 2.62, 1.1, .62, 6); art(5.5, 1.95, .8, 1.0, 7)
# supply closet: a real little room with shelves
wd = mat('#8f7fb8', .8)
box((CX, 4.0, 1.1), (1.5, .08, 2.3), wd, 0); [box((CX+s*.74, 3.3, 1.1), (.06, 1.4, 2.3), wd, 0) for s in (-1, 1)]; box((CX, 3.3, 2.25), (1.5, 1.4, .06), wd, 0); box((CX, 3.3, -.04), (1.5, 1.5, .1), mat('#b9a4d6', .7), 0)
for j, z in enumerate((.95, 1.38, 1.8)):
    box((CX, 3.78, z), (1.42, .36, .04), oakw, .008)
    for i in range(7): cyl((CX-.58+i*.19, 3.72, z+.02), .07, .17+.05*((i+j) % 3), mat(PC[(i*3+j*2) % 8], .4, coat=.4), z0=True)
tube([(CX+.42, 3.55, .02), (CX+.55, 3.72, 1.25)], .018, oz); sph((CX+.41, 3.54, .07), .10, mat('#f2e2b0', .95), scale=(1, 1, .7), bump=.3); cyl((CX-.45, 3.6, 0), .15, .28, mat('#4f86d8', .4, coat=.3), r2=.18, z0=True)
point((CX, 3.25, 2.05), '#ffe2b0', 9, .12)
for s in (-1, 1): box((CX+s*(CW/2+.05), 2.47, 1.08), (.1, .16, 2.16), white, .012)
box((CX, 2.47, 2.2), (CW+.2, .16, .12), white, .012)
with into('CD'):
    box((CX, 2.50, 1.07), (CW-.02, .06, 2.12), mat('#3fa9a0', .42, coat=.35), .012); [box((CX, 2.465, z), (.74, .02, h), mat('#58bdb3', .42, coat=.35), .012) for z, h in ((1.55, .78), (.58, .72))]; sph((CX+.42, 2.42, 1.02), .04, metal('#d8a850')); box((CX+.42, 2.462, 1.02), (.07, .02, .16), metal('#d8a850'), .005)
# padded gym mat, leaning
mb = mat('#2f6fd0', .5, '#2a63bc', ns=2, coat=.2, bump=.1); mr = mat('#e2574c', .5, coat=.2)
A = math.radians(17); MX, MW, MH = 4.25, 2.25, 1.75
def onmat(u, v, d): return (MX+u, 1.72+v*math.sin(A)-d*math.cos(A), .02+v*math.cos(A)+d*math.sin(A)*-1+.05)
for i in range(3): box(onmat((i-1)*MW/3, MH/2, 0), (MW/3-.012, .15, MH), mb if i != 1 else mr, .055, rot=(-A, 0, 0), seg=4)
for u in (-MW/6, MW/6): box(onmat(u, MH/2, .0), (.02, .13, MH-.06), white, .004, rot=(-A, 0, 0))
[box(onmat(s*(MW/2-.35), MH*.86, .082), (.24, .02, .05), white, .006, rot=(-A, 0, 0)) for s in (-1, 1)]
# bench + easels on the far right, bin on the left
cyl((6.2, 1.9, 0), .2, .6, mat('#59638f', .4, coat=.3), r2=.24, z0=True); cyl((6.2, 1.9, .6), .245, .03, st, z0=True)
q = random.Random(8)
for i in range(46): x, y = q.uniform(-4, 4), q.uniform(-1.6, 1.9); cyl((x, y, .001), q.uniform(.012, .045), .004, mat(q.choice(PC), .5), n=14)
# the hall outside the art wing
HX = 40.; cream = mat('#f7eddd', .8, '#efe1c9', ns=.7, bump=.15, bs=16, world=True); mint = mat('#7fb7a4', .55, '#6fa795', ns=1, coat=.25, world=True)
box((HX, .2, -.05), (15, 5, .1), checker('#efe6d6', '#a9cfc6', .5, rough=.18, coat=.6, grout='#8f9a9a', dirt=.12), 0); box((HX, .2, 3.35), (15, 5, .1), mat('#fbf6ec', .9), 0); box((HX-2, .2, 3.22), (1.3, .4, .02), emit('#fff6e2', 5), .005); box((HX+2, .2, 3.22), (1.3, .4, .02), emit('#fff6e2', 5), .005)
for a, b, z0, z1 in ((-7.5, -1.0, 0, 3.3), (1.0, 7.5, 0, 3.3), (-1., 1., 2.25, 3.3)): box((HX+(a+b)/2, 2.6, (z0+z1)/2), (b-a, .2, z1-z0), cream, 0)
for a, b in ((-7.5, -1.1), (1.1, 7.5)): box((HX+(a+b)/2, 2.48, .5), (b-a, .05, 1.0), mint, 0); box((HX+(a+b)/2, 2.455, 1.03), (b-a, .09, .07), oakw, .01); box((HX+(a+b)/2, 2.45, .06), (b-a, .08, .12), dkm, .01)
for s in (-1, 1): box((HX+s*1.05, 2.47, 1.14), (.1, .16, 2.28), white, .012)
box((HX, 2.47, 2.31), (2.2, .16, .12), white, .012)
with into('DO'):
    for t in (-1, 1): box((HX+t*.5, 2.50, 1.12), (.98, .06, 2.22), mat('#e2574c', .42, coat=.35), .012); box((HX+t*.5, 2.463, 1.55), (.52, .02, .72), white, .01); box((HX+t*.5, 2.45, 1.55), (.44, .01, .64), emit('#ffeccc', 1.3), 0); box((HX+t*.5, 2.44, 1.02), (.72, .05, .06), st, .015); box((HX+t*.5, 2.462, .22), (.86, .02, .30), st, .006)
box((HX, 5.0, 1.6), (6, .1, 3.2), plas, .0); box((HX, 4.92, .5), (6, .05, 1), dado, 0); box((HX, 3.8, -.05), (4, 2.6, .1), FL, 0); [box((HX-.9+i*.44, 4.75, 1.0), (.42, .3, 1.96), mat(LC[i % 5], .4, coat=.4), .015) for i in range(5)]; area((HX, 3.6, 2.9), (HX, 4.6, .4), '#fff0d8', 70, 1.8, gloss=False)
box((HX-3.0, 2.0, .45), (1.9, .42, .07), oakw, .015); [box((HX-3.0+s*.75, 2.0, .22), (.07, .36, .44), dkm, .01) for s in (-1, 1)]
def art2(x, z, w, h, k):
    r = random.Random(k); box((x, 2.485, z), (w+.08, .04, h+.08), oakw, .01); box((x, 2.46, z), (w, .02, h), mat(['#fff8ea', '#cfe8f8', '#ffe9a8', '#ffd3cc'][k % 4], .8), 0)
    for i in range(5): sph((x+r.uniform(-w*.36, w*.36), 2.45-.001*i, z+r.uniform(-h*.34, h*.34)), r.uniform(.07, .15), mat(r.choice(PC), .7), scale=(1, .03, 1))
art2(HX-3.6, 1.95, .8, .9, 11); art2(HX-2.3, 2.0, .9, .7, 12); art2(HX+2.0, 1.95, .8, .9, 14); art2(HX+3.2, 2.0, 1.0, .72, 13)
for i in range(4): cyl((HX+2.7+i*.0, 1.9, 0), .24, .5, mat('#e08a3c', .6), r2=.30, z0=True) if i == 0 else None
bush((HX+2.7, 1.9, .95), .42, 3, '#5f9f4a', '#2f6e3a', leaf=.13, dens=150)
[area((HX+x, .1, 3.15), (HX+x, .3, 0), '#fff4e2', 88, 2.4, 1.2, gloss=False) for x in (-3, 0, 3)]; area((HX, -5.4, 2.4), (HX, 2, .9), '#fff6ea', 200, 6.5, 2.4, gloss=False)
sun((-.42, -.74, .66), '#fff0cf', 3.8, 1.2); [area((x, .1, 3.15), (x, .3, 0), '#fff4e2', 88, 2.4, 1.2, gloss=False) for x in (-4.6, -1.4, 1.8, 5.0)]; area((0, -5.4, 2.4), (0, 2, .9), '#fff6ea', 200, 6.5, 2.4, gloss=False)
sky([(0, '#dff0ff'), (1, '#7fc0f4')], .55, 1.)
LOOK.update(exp=.80, sat=1.14, wb=(1.01, 1., .99), haze=(40, '#fff0d8', .10, .8), shadow=(.14, .10, .24), bloom=.12)
L = dict(dir=[-.5, -.82], tint=[1.0, 1., 1.0], shade=[.80, .78, .95], rim=[1, 1, 1], rim_side=0, ambient=.7)
def sh(ds, cd):
    def f():
        for n_, v in (('DS', ds), ('CD', cd), ('DO', ds)):
            for o in bpy.data.collections[n_].objects: o.hide_render = not v
    return f
M = dict(maya=(-1.3, 1.35, 0), tum=(.2, .9, 0), closet=(CX, 2.4, 0), mat=(MX, 1.3, 0), door=(DX, 2.4, 0))
cam('wide', (.15, -7.3, 1.60), (.15, 2, 1.32), 27, None, None, None, L, M, 'whole room', pre=sh(1, 0))
cam('l', (-2.9, -3.7, 1.35), (-2.9, 2, 1.16), 30, None, None, None, L, M, 'doors and lockers', pre=sh(1, 0))
cam('lo', (-2.9, -3.7, 1.35), (-2.9, 2, 1.16), 30, None, None, None, L, M, 'doors open', pre=sh(0, 0))
cam('r', (2.9, -3.7, 1.35), (2.9, 2, 1.16), 30, None, None, None, L, M, 'closet and mat', pre=sh(1, 0))
cam('rc', (2.9, -3.7, 1.35), (2.9, 2, 1.16), 30, None, None, None, L, M, 'closet shut', pre=sh(1, 1))
cam('m', (4.2, -2.1, 1.30), (4.2, 2, 1.06), 32, None, None, None, L, M, 'the mat', pre=sh(1, 1))
cam('fl', (-1.2, -.9, 1.9), (-1.2, 1.0, 0), 32, None, None, None, L, M, 'the tiles', pre=sh(1, 0))
cam('out', (HX, -3.7, 1.35), (HX, 2, 1.16), 30, None, None, None, L, dict(maya=(HX+1.6, .9, 0), tum=(HX+.6, 1.2, 0)), 'outside', pre=sh(1, 0))
cam('outo', (HX, -3.7, 1.35), (HX, 2, 1.16), 30, None, None, None, L, dict(maya=(HX+1.6, .9, 0)), 'outside, open', pre=sh(0, 0))
go('wing')
