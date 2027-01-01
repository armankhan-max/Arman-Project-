from lib_b import *
# art room: easels, paint, one tall steel supply cabinet on its own layer
reset(); R = random.Random(5)
st = metal('#c3cbda', .36, na=.06); dkm = mat('#3a3a5c', .5); white = mat('#fbf6ea', .45); wal = mat('#fbe9cf', .8, '#f3dcba', ns=.7, bump=.12, bs=16, world=True); teal = mat('#5fb3ad', .55, coat=.2); oakw = wood('#c98a4a', '#9a5e2c', 'x'); oz = wood('#d8a060', '#a86a34', 'z')
PC = ['#e2574c', '#f2b33d', '#3fa9a0', '#4f86d8', '#9a6fd0', '#ee8fb0', '#7fb04a', '#f08a3c']
box((0, .4, -.05), (12, 7.6, .1), wood('#d9a566', '#bb8446', 'x', planks=(.16, 2.4), gap='#7a5030', rough=.35, coat=.35), 0)
q = random.Random(9)
for i in range(60): x, y = q.uniform(-4, 4), q.uniform(-1.6, 2.6); cyl((x, y, .001), q.uniform(.015, .055), .004, mat(q.choice(PC), .5), n=14)
box((0, 3.6, 1.7), (12, .2, 3.4), wal, 0); box((0, 3.48, .5), (12, .05, 1.0), teal, 0); box((0, 3.455, 1.03), (12, .09, .07), oakw, .01); box((0, 3.45, .06), (12, .08, .12), dkm, .01)
for s in (-1, 1): box((s*5.2, .5, 1.7), (.2, 7, 3.4), wal, 0); box((s*5.08, .5, .5), (.05, 7, 1.0), teal, 0); box((s*5.05, .5, 1.03), (.09, 7, .07), oakw, .01)
box((0, .4, 3.45), (12, 7.6, .1), mat('#fbf6ec', .9), 0); [box((x, .8, 3.36), (1.4, .5, .07), emit('#fff6e2', 4), .02) for x in (-3.4, 0, 3.4)]
# windows with autumn outside
for wx in (-2.9,): 
    box((wx, 3.5, 2.05), (2.3, .16, 1.5), white, .02); box((wx, 3.43, 2.05), (2.12, .03, 1.34), emit('#cfeaff', 2.2), 0); [sph((wx+a, 3.415, 1.42+b), rr, emit(cc, .75), scale=(1, .03, 1)) for a, b, rr, cc in ((-.72, .1, .28, '#f0a040'), (-.28, .06, .24, '#e2763a'), (.16, .12, .30, '#f4b848'), (.68, .07, .26, '#e2763a'))]; [box((wx+g*.53, 3.40, 2.05), (.05, .05, 1.36), white, .006) for g in (-1, 0, 1)]; box((wx, 3.40, 2.05), (2.15, .05, .05), white, .006); box((wx, 3.36, 1.30), (2.5, .28, .06), white, .01)
    [ (cyl((wx-.9+i*.3, 3.34, 1.33), .07, .15, mat(PC[(i*3) % 8], .4, coat=.4), z0=True), [tube([(wx-.9+i*.3, 3.34, 1.45), (wx-.9+i*.3+.05*(j-1), 3.34, 1.70+.03*j)], .010, oz) for j in range(3)]) for i in range(7)]
# children's paintings (abstract)
def art(x, z, w, h, k):
    r = random.Random(k); box((x, 3.485, z), (w+.08, .04, h+.08), oakw, .01); box((x, 3.46, z), (w, .02, h), mat(['#fff8ea', '#cfe8f8', '#ffe9a8', '#ffd3cc'][k % 4], .8), 0)
    for i in range(5): sph((x+r.uniform(-w*.36, w*.36), 3.45-.001*i, z+r.uniform(-h*.34, h*.34)), r.uniform(.07, .15), mat(r.choice(PC), .7), scale=(1, .03, 1))
art(-.95, 2.15, .8, .95, 1); art(-.05, 2.25, .66, .7, 2); art(3.0, 2.2, 1.0, .8, 3); art(4.1, 2.05, .7, .95, 4)
# counter with sink on the right, jars and rolls
box((3.7, 3.05, .46), (2.6, .7, .92), white, .02); box((3.7, 3.02, .95), (2.7, .8, .07), oakw, .015); [box((2.75+i*.64, 2.69, .48), (.58, .02, .74), mat('#7fc4bd', .4, coat=.3), .01) for i in range(4)]; [cyl((2.6+i*.21, 3.0, .985), .07, .16+.04*(i % 3), mat(PC[(i*5) % 8], .4, coat=.4), z0=True) for i in range(6)]; [cyl((4.3+i*.13, 3.15, 1.06), .055, .5+.1*(i % 2), mat(PC[(i*3+1) % 8], .7), z0=True) for i in range(4)]
# table left with papers
box((-3.7, 1.9, .74), (1.6, .9, .06), oakw, .02); [box((-3.7+a*.7, 1.9+b*.36, .36), (.07, .07, .72), dkm, .01) for a in (-1, 1) for b in (-1, 1)]; [box((-4.1+i*.38, 1.85+.08*(i % 2), .775), (.30, .4, .008), mat(['#fff8ea', '#ffe9a8', '#cfe8f8'][i % 3], .8), 0, rot=(0, 0, .2*(i-1))) for i in range(3)]; [cyl((-3.2+i*.11, 2.1, .77), .04, .12, mat(PC[i], .4), z0=True) for i in range(3)]
# easel in front of Maya (three legs, canvas seen from behind/side)
def easel(x, y, a):
    ca, sa = math.cos(a), math.sin(a); g = lambda u, v, z: (x+u*ca-v*sa, y+u*sa+v*ca, z)
    for u in (-.30, .30): tube([g(u, 0, 0), g(u*.25, .12, 1.72)], .022, oz)
    tube([g(0, .62, 0), g(0, .14, 1.6)], .022, oz); tube([g(-.36, -.02, .82), g(.36, -.02, .82)], .026, oz); box(g(0, .02, 1.22), (.74, .035, .80), white, .008, rot=(-.07, 0, a)); 
    for i, (u, z, r_) in enumerate(((-.16, 1.36, .13), (.12, 1.18, .16), (.2, 1.46, .08), (-.18, 1.02, .09), (0, 1.33, .07))): sph(g(u, -.01-.002*i, z), r_, mat(PC[(i*3+1) % 8], .6), scale=(1, .06, 1), rot=(0, 0, a))
easel(-1.75, 1.35, -.75)
# stool
cyl((-.72, 1.15, .60), .19, .05, oakw, bevel=.012); [tube([(-.72+.11*math.cos(k), 1.15+.11*math.sin(k), .59), (-.72+.20*math.cos(k), 1.15+.20*math.sin(k), 0)], .017, dkm) for k in np.arange(.4, 6.6, math.pi/2)]; tube([(-.72+.16*math.cos(k), 1.15+.16*math.sin(k), .24) for k in np.linspace(0, 6.1, 18)], .010, dkm, cyclic=True)
# the cabinet: x .80 .. 1.90
CX, CY, CW, CD, CH = 1.35, 2.35, 1.10, .50, 1.92
with into('CAB'):
    g1, g2 = mat('#8fa3c8', .34, coat=.5, na=.1), mat('#6f83ae', .4, coat=.3); ins = mat('#5a6a96', .6)
    box((CX, CY+CD/2-.02, CH/2+.03), (CW, .04, CH), ins, .005); [box((CX+s*(CW/2-.02), CY, CH/2+.03), (.04, CD, CH), g1, .008) for s in (-1, 1)]; box((CX, CY, CH+.01), (CW+.02, CD+.02, .06), g1, .012); box((CX, CY, .08), (CW, CD, .10), g2, .01); [box((CX+a*(CW/2-.06), CY+b*(CD/2-.06), .02), (.07, .07, .05), dkm, .005) for a in (-1, 1) for b in (-1, 1)]
    for j, z in enumerate((.13, .57, 1.01, 1.45)):
        if j: box((CX, CY, z-.02), (CW-.06, CD-.04, .03), g2, .005)
        for i in range(6):
            x = CX-.42+i*.168; c_ = PC[(i*3+j*5) % 8]; h = .20 if (i+j) % 3 else .27
            cyl((x, CY-.10, z), .066, h, mat('#eef6ff', .12, coat=1), z0=True); cyl((x, CY-.10, z+.01), .069, h*.72, mat(c_, .35, coat=.6), z0=True); cyl((x, CY-.10, z+h), .070, .035, mat(dark(c_, .8), .4), z0=True)
            if i % 2 == 0: cyl((x+.08, CY+.10, z), .06, .24, mat(PC[(i+j+2) % 8], .5), z0=True)
    # open double doors folded flat to the sides
    [box((CX+s*(CW/2+.015), CY-CD/2-.20, CH/2+.03), (.03, .42, CH-.08), g1, .008) for s in (-1, 1)]
sun((-.42, -.74, .66), '#fff0cf', 3.6, 1.2); [area((x, .6, 3.2), (x, .8, 0), '#fff4e2', 95, 2.6, 1.2, gloss=False) for x in (-3.4, 0, 3.4)]; area((0, -5.2, 2.6), (0, 2, .9), '#fff6ea', 190, 5.5, 2.6, gloss=False); area((-2.9, 3.2, 2.1), (-1, 0, .6), '#dff0ff', 60, 1.8, 1.2, gloss=False)
sky([(0, '#dff0ff'), (1, '#7fc0f4')], .55, 1.)
LOOK.update(exp=.80, sat=1.14, wb=(1.01, 1., .99), haze=(40, '#fff0d8', .10, .8), shadow=(.14, .10, .24), bloom=.12)
L = dict(dir=[-.5, -.82], tint=[1.0, 1., 1.0], shade=[.80, .78, .95], rim=[1, 1, 1], rim_side=0, ambient=.7); V = {'cab': ['CAB']}
cam('mid', (.05, -4.1, 1.42), (.05, 3, 1.16), 31, None, None, V, L, dict(maya=(-.72, 1.15, 0), tum=(.62, 1.30, 0), c=(.80, 2.10, 0)), 'the room')
cam('top', (.35, -1.35, 1.62), (.55, 3, 1.56), 31, None, None, V, L, dict(tum=(.62, 1.30, 0)), 'cabinet top')
go('art')
