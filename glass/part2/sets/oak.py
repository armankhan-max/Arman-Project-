from lib_b import *
reset(); R = random.Random(8)
st = metal('#c3cbda', .36, na=.06); dkm = mat('#3a3a5c', .5); cream = mat('#f7eddd', .8, '#efe1c9', ns=.7, bump=.15, bs=16, world=True); mint = mat('#7fb7a4', .55, '#6fa795', ns=1, coat=.25, world=True); white = mat('#fbf6ea', .45)
PC = ['#e2574c', '#f2b33d', '#3fa9a0', '#4f86d8', '#9a6fd0', '#ee8fb0', '#7fb04a', '#f08a3c']; oakw = wood('#c98a4a', '#9a5e2c', 'x'); oy = wood('#c98a4a', '#9a5e2c', 'y'); oz = wood('#c98a4a', '#9a5e2c', 'z')
X0, X1 = -14, 16
box((1, -.1, -.05), (30, 4.6, .1), checker('#efe6d6', '#a9cfc6', .5, rough=.18, coat=.6, grout='#8f9a9a', dirt=.12), 0)
box((1, 2.1, 1.6), (30, .2, 3.2), cream, 0); box((1, 1.98, .5), (30, .06, 1.0), mint, 0); box((1, 1.955, 1.03), (30, .09, .07), oakw, .01); box((1, 1.95, .06), (30, .08, .12), dkm, .01)
# ceiling
box((1, -.1, 3.25), (30, 4.6, .1), mat('#fbf6ec', .9), 0)
for x in np.arange(-13, 16, 1.2): box((x, -.1, 3.195), (.03, 4.6, .03), mat('#c9c2b4', .8), 0)
for x in np.arange(-12.4, 16, 2.4): box((x, -.1, 3.16), (1.3, .5, .07), st, .02); box((x, -.1, 3.12), (1.2, .4, .02), emit('#fff6e2', 5), .005)
def lockers(xa, xb, yb, face, cols, w=.42):
    n = int((xb-xa)/w)
    for i in range(n):
        x = xa+(i+.5)*w; c = cols[(i//3) % len(cols)]; y = yb+face*.21
        box((x, y, 1.03), (w-.015, .42, 1.96), mat(c, .38, coat=.4, na=.15), .015); f = y+face*.215
        box((x, f, 1.03), (w-.06, .02, 1.86), mat(dark(c, .94), .35, coat=.5), .012)
        for j in range(4): box((x, f+face*.014, 1.7+j*.05), (.2, .012, .014), dkm, .003); box((x, f+face*.014, .25+j*.05), (.2, .012, .014), dkm, .003)
        box((x+.12, f+face*.02, 1.05), (.035, .035, .13), st, .008); box((x-.04, f+face*.014, 1.56), (.12, .01, .05), white, .003)
    box(((xa+xb)/2, yb+face*.21, 2.06), (n*w, .44, .1), mat(dark(cols[0], .8), .5), .01); box((xa+n*w/2, yb+face*.2, .03), (n*w, .38, .06), dkm, 0)
LC = ['#3f7fc4', '#3a74b6', '#4589cf']
lockers(-13.6, -6.4, 2.0, -1, LC); lockers(5.6, 14.6, 2.0, -1, LC)
def door(x, y, face, c, w=1.0):
    for s in (-1, 1): box((x+s*(w/2+.05), y+face*.02, 1.08), (.1, .16, 2.16), white, .012)
    box((x, y+face*.02, 2.2), (w+.2, .16, .12), white, .012); box((x, y, 1.05), (w, .08, 2.1), mat(c, .5, dark(c, .85), coat=.3), .015); box((x, y+face*.045, 1.5), (.46, .02, .7), white, .01); box((x, y+face*.057, 1.5), (.38, .01, .62), emit('#dff0ff', 1.3), 0); sph((x+w*.38, y+face*.09, 1.0), .035, metal('#d8a850'))
door(-5.5, 1.98, -1, '#e08a3c'); door(4.9, 1.98, -1, '#e08a3c', .9)
# drinking fountain
box((-3.7, 1.72, .78), (.62, .5, .42), st, .05); box((-3.7, 1.7, 1.0), (.66, .56, .05), metal('#cfd8e6', .2), .02); cyl((-3.7, 1.66, 1.02), .2, .03, mat('#7d8aa0', .3), bevel=.004); tube([(-3.88, 1.8, 1.02), (-3.88, 1.8, 1.16), (-3.8, 1.76, 1.2), (-3.74, 1.74, 1.17)], .018, st); cyl((-3.7, 1.44, .86), .05, .03, mat('#3f7fc4', .4), rot=(math.pi/2, 0, 0)); box((-3.7, 1.86, .35), (.2, .2, .7), st, .02)
# notice board (drawings only)
def board(x, y, face, w, k, z=1.78):
    box((x, y, z), (w+.1, .05, 1.0), oakw, .015); box((x, y+face*.03, z), (w, .03, .9), mat('#5fa07c', .95, '#4c8a68', ns=20), 0); r = random.Random(k); n = int(w/.42)
    for i in range(n*2):
        xx = x-w/2+(i % n+.5)*w/n; zz = z+.21-(i//n)*.43; box((xx, y+face*.05, zz), (.32, .006, .34), mat(r.choice(['#fff8ea', '#cfe8f8', '#ffe9a8', '#ffd3cc', '#dcd2fa']), .8), 0, rot=(0, r.uniform(-.09, .09), 0)); sph((xx+r.uniform(-.06, .06), y+face*.055, zz), r.uniform(.05, .1), mat(r.choice(PC), .7), scale=(1, .05, 1)); sph((xx, y+face*.06, zz+.14), .014, mat(r.choice(PC), .3))
board(-2.45, 1.97, -1, 1.35, 3)
# window above the radiator
wx = -.95
box((wx, 2.0, 1.95), (1.7, .16, 1.35), white, .02); box((wx, 1.93, 1.95), (1.52, .03, 1.18), emit('#cfeaff', 2.4), 0); [sph((wx+a, 1.915, 1.36+b), rr, emit(cc, .75), scale=(1, .03, 1)) for a, b, rr, cc in ((-.52, .1, .24, '#f0a040'), (-.2, .06, .2, '#e2763a'), (.12, .12, .25, '#f4b848'), (.48, .07, .22, '#e2763a'))]; box((wx, 1.9, 1.95), (.05, .05, 1.2), white, .006); box((wx, 1.9, 1.95), (1.55, .05, .05), white, .006); box((wx, 1.86, 1.27), (1.8, .22, .05), white, .012)
# radiator, open underneath
rw = mat('#f6f1e4', .35, coat=.4)
for i in range(13): box((wx-.66+i*.11, 1.8, .53), (.085, .16, .62), rw, .035)
for z in (.27, .8): box((wx, 1.8, z), (1.44, .07, .05), rw, .02)
[box((wx+s*.6, 1.8, .11), (.05, .12, .22), rw, .01) for s in (-1, 1)]; cyl((wx+.8, 1.8, .3), .035, .1, mat('#e2574c', .4), rot=(0, math.pi/2, 0))
# vending machines; the first one is its own layer so that it can rattle
def vend(x, c, k):
    w, d, h = 1.02, .84, 1.98; y = 1.94-d/2; f = y-d/2; r = random.Random(k); body = mat(c, .3, coat=.6, na=.1); stl = metal('#ccd4e2', .38, na=.05)
    box((x, y, h/2+.03), (w, d, h), stl, .035); box((x, f-.02, h/2+.03), (w+.01, .07, h), body, .03); box((x, f-.03, h-.1), (w-.08, .07, .17), emit(dark(c, 1.0) if k else '#ff6a5a', 1.6), .02); [sph((x-.3+i*.3, f-.07, h-.1), .05, emit('#fff3c8', 3), scale=(1, .3, 1)) for i in range(3)]
    gx = x-.13; gw = .66; box((gx, f-.045, 1.2), (gw+.06, .04, 1.2), dkm, .02); box((gx, f-.058, 1.2), (gw, .03, 1.12), mat('#2c3566', .6), .01); box((gx, f-.066, 1.735), (gw-.04, .02, .035), emit('#fff6e0', 9), .004)
    for j in range(5):
        z = .72+j*.215; box((gx, f-.085, z-.012), (gw-.02, .05, .018), st, .003)
        for i in range(5):
            xx = gx-gw/2+.08+i*.125; cc = r.choice(PC); hh = r.uniform(.12, .165); box((xx, f-.09, z+hh/2), (.1, .04, hh), mat(cc, .35, coat=.6), .016); sph((xx, f-.112, z+hh*.5), .03, mat('#fff8ea', .5), scale=(1, .15, 1)); tube([(xx-.045, f-.115, z+.012), (xx, f-.125, z+.02), (xx+.045, f-.115, z+.012)], .006, st)
    px = x+.36; box((px, f-.05, 1.2), (.2, .05, 1.12), mat(dark(c, .7), .4), .015); box((px, f-.08, 1.52), (.13, .02, .1), emit('#7ff0c0', 1.6), .004); [box((px-.045+i*.045, f-.08, 1.36-j*.05), (.034, .02, .036), white, .006) for i in range(3) for j in range(4)]; box((px, f-.08, 1.08), (.12, .02, .05), st, .006); box((px, f-.09, 1.08), (.07, .02, .01), dkm, 0)
    box((x-.05, f-.05, .36), (.66, .05, .22), dkm, .02); box((x-.05, f-.075, .38), (.6, .02, .16), mat('#59638f', .3, coat=.6), .012); [box((x+s*.42, y, .02), (.08, .5, .05), dkm, 0) for s in (-1, 1)]
with into('VM'): vend(1.42, '#e03b41', 1)
vend(2.6, '#2f6fd0', 2)
cyl((3.55, 1.65, 0), .2, .62, mat('#59638f', .4, coat=.3), r2=.24, z0=True); cyl((3.55, 1.65, .62), .245, .03, st, z0=True)
# end walls with double doors
for x, s in ((X1, -1), (X0, 1)):
    box((x, -.1, 1.6), (.2, 4.6, 3.2), cream, 0); box((x+s*.1, -.1, .5), (.05, 4.6, 1.0), mint, 0)
    box((x+s*.11, 0, 1.15), (.08, 2.2, 2.3), white, .02)
    for t in (-1, 1): box((x+s*.16, t*.5, 1.1), (.06, .97, 2.16), mat('#e2574c', .45, coat=.3), .012); box((x+s*.195, t*.5, 1.5), (.02, .5, .8), white, .01); box((x+s*.21, t*.5, 1.5), (.01, .42, .72), emit('#eaf6ff', 2.6), 0); box((x+s*.22, t*.5, 1.0), (.05, .7, .05), st, .015)
    box((x+s*.12, 0, 2.62), (.05, .5, .22), emit('#58e08c', 2.2), .01)
# front wall (behind the side camera)
mark_seen()
FY = -2.3
wins = [-9.5, -5.5, -1.5, 2.5, 6.5, 10.5]; W2 = 1.9; edges = [X0]+[v for w in wins for v in (w-W2/2, w+W2/2)]+[X1]
box((1, FY-.1, .55), (30, .2, 1.1), cream, 0); box((1, FY-.1, 2.95), (30, .2, .6), cream, 0); box((1, FY+.02, .5), (30, .05, 1.0), mint, 0); box((1, FY+.04, 1.03), (30, .08, .07), oakw, .01)
for a, b in zip(edges[::2], edges[1::2]): box(((a+b)/2, FY-.1, 1.85), (b-a, .2, 1.7), cream, 0)
for w in wins:
    for a in (-W2/2, 0, W2/2): box((w+a, FY, 1.87), (.07, .12, 1.65), white, .01)
    for z in (1.08, 1.87, 2.68): box((w, FY, z), (W2, .12, .06), white, .01)
hidefrom('wide,mid,midc,low,side,cu,floor,rdc,rdo')
# trees outside the windows
mark_seen()
for i, x in enumerate(np.arange(-12, 16, 3.4)): sph((x, -10.5, 1.2+.5*(i % 2)), 1.9, emit(['#f0a040', '#e2763a', '#f4b848'][i % 3], .8), bump=.3)
box((1, -9, -.6), (60, 12, .1), mat('#8fc05a', .95), 0); hidefrom('wide,mid,midc,low,side,cu,floor,rdc,rdo')
# light
sun((-.42, -.74, .66), '#fff0cf', 4.6, 1.2)
for x in np.arange(-11, 16, 3.6): area((x, -.2, 3.0), (x, 0, 0), '#fff4e2', 88, 2.6, 1.2, gloss=False)
area((1.2, -5.2, 2.4), (1.2, 2, .9), '#fff6ea', 170, 5.5, 2.4, gloss=False); area((.4, 1.0, 1.4), (1.2, 1.2, 1.1), '#ffffff', 5, .5, gloss=False)
sky([(0, '#dff0ff'), (1, '#7fc0f4')], .55, 1.)
LOOK.update(exp=.80, sat=1.12, wb=(1.0, 1., 1.0), haze=(40, '#fff0d8', .12, .8), shadow=(.14, .10, .24), bloom=.12)
L = dict(dir=[-.5, -.82], tint=[1.0, 1., 1.0], shade=[.80, .78, .95], rim=[1, 1, 1], rim_side=0, ambient=.7)
V = {'vm': ['VM']}
cam('wide', (.45, -6.6, 1.55), (.45, 2, 1.12), 33, None, None, V, L, dict(tum=(.1, .4, 0), chloe=(-.9, .4, 0), sienna=(-2.6, .6, 0), m=(1.42, .9, 0)), 'side view of the corridor')
cam('mid', (.75, -4.0, 1.25), (.85, 2, .98), 32, 5.6, 4.4, V, L, dict(tum=(.2, .4, 0), chloe=(-.7, .4, 0)), 'machines and radiator, full bodies')
cam('low', (.0, -2.7, .34), (.75, 1.6, .62), 30, 4, 3.0, V, L, dict(tum=(.3, .3, 0), chloe=(-.7, .5, 0)), 'camera on the floor')
cam('side', (-.75, -1.75, 1.12), (1.1, 1.55, .98), 32, 4, 3.0, V, L, dict(tum=(.55, 1.3, 0), chloe=(.05, .95, 0)), 'steel side of the machine')
cam('rev', (3.2, -.75, 1.42), (-5.5, .62, 1.08), 34, 4, 5.8, None, L, dict(sienna=(-2.1, .25, 0), g1=(-3.0, 1.0, 0), g2=(-3.3, .5, 0), chloe=(1.7, -.35, 0)), 'toward the fountain')
cam('long', (-2.6, -.35, 1.5), (15, -.05, 1.12), 28, None, None, V, L, dict(tum=(-.6, .1, 0), chloe=(.4, .1, 0), far=(9, 0, 0)), 'down the whole hallway')
cam('floor', (.0, -1.25, 1.75), (.0, .12, 0), 30, None, None, None, L, dict(a=(0, 0, 0)), 'looking down at the tiles')
cam('cu', (-1.2, -1.6, 1.45), (.4, 6, 1.42), 60, .9, 1.6, None, L, dict(tum=(-1.0, -.1, 0)), 'soft wall and window for close ups')
cam('up', (.4, .55, .42), (-1.3, .75, 2.5), 24, 2.8, 1.8, None, L, dict(chloe=(-.4, .7, 0)), 'from the floor up to the ceiling')
def vmoff():
    for o in bpy.data.collections['VM'].objects: o.hide_render = True
if 'midc' in sys.argv[2]: cam('midc', (.75, -4.0, 1.25), (.85, 2, .98), 32, 5.6, 4.4, None, L, dict(tum=(.2, .4, 0)), 'mid without the machine', pre=vmoff)

if 'rd' in sys.argv[2]:
    old=[o for o in bpy.data.objects if o.type=='MESH' and abs(o.location.x-4.9)<.46 and 1.7<o.location.y<2.1 and .9<o.location.z<1.6 and o.dimensions.x<1.0]
    print('door parts',len(old))
    with into('RD0'):
        box((4.9,1.915,1.05),(.9,.07,2.09),mat('#3fa6a3',.35,coat=.4),.012); box((4.9,1.878,1.05),(.74,.012,1.9),mat('#4fb8b3',.35,coat=.4),.01); box((4.9,1.868,.16),(.8,.02,.22),metal('#d9a441',.22),.006); box((5.24,1.862,1.05),(.09,.03,.30),metal('#d9a441',.22),.01)
        # pictogram: girl, no words
        cyl((4.9,1.868,1.52),.19,.02,white,rot=(math.pi/2,0,0)); pk=mat('#ee5f8a',.4); sph((4.9,1.856,1.615),.036,pk,scale=(1,.25,1)); prism([(-.03,.05),(.03,.05),(.085,-.09),(-.085,-.09)],.012,pk,loc=(4.9,1.856,1.515),rot=(math.pi/2,0,0)); [box((4.9+q*.025,1.856,1.395),(.022,.012,.07),pk,.004) for q in(-1,1)]
    with into('RD1'):
        box((4.9,1.90,1.36),(.9,.02,1.47),emit('#f6cfc8',.95),0); box((4.9,1.895,.42),(.9,.02,.56),emit('#7fcfc9',.8),0); [box((4.9-.45+i*.15,1.883,.42),(.008,.006,.56),emit('#f4fffc',.9),0) for i in range(7)]; [box((4.9,1.883,.16+j*.14),(.9,.006,.008),emit('#f4fffc',.9),0) for j in range(5)]; box((4.9,1.888,.07),(.9,.03,.14),emit('#dfe2f6',.85),0); box((4.72,1.885,1.2),(.36,.01,1.3),emit('#ee7d72',.9),0)
    def rd(k):
        def f():
            for o in old: o.hide_render=True
            for n in('RD0','RD1'):
                for o in bpy.data.collections[n].objects: o.hide_render=(n!=k)
        return f
    for nm,k in(('rdc','RD0'),('rdo','RD1')): cam(nm,(4.35,-3.7,1.36),(4.72,2,1.06),34,None,None,None,L,dict(tum=(4.9,1.2,0)),'restroom door',pre=rd(k))
go('oak')
