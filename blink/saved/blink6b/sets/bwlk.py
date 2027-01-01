from lib_b import *
# city boardwalk by the sea, late golden afternoon. planks run to +y; fountain at (0, 8); sea and ferris wheel behind; stalls left and right; crowd drawn live
reset(); R = random.Random(21)
pl = wood('#d79a5c', '#a86a38', 'x', planks=(2.6, .24), rough=.5, coat=.3, world=True); wht = mat('#fff6ea', .4, coat=.5); gold = metal('#e6b650', .25); tq = mat('#3fb0b0', .35, '#349a9c', ns=2, coat=.6); red = mat('#ff5a4a', .35, coat=.6); blu = mat('#3f6fe0', .35, coat=.6); yel = mat('#ffbf3a', .35, coat=.6); dk = mat('#2a2f63', .4, coat=.5); st = mat('#ffe9d0', .55, '#f0d2b4', ns=1.5, coat=.2)
box((0, 2, -.1), (46, 30, .2), pl, 0)
# sea and beach
box((0, 20.5, -.55), (200, 8, .3), mat('#ffe0a8', .9, '#f0c888', ns=1.5), 0); box((0, 120, -.75), (600, 196, .3), mat('#2f9fc8', .10, '#237fb4', ns=.25, coat=1, bump=.5, bs=3, world=True), 0)
for i in range(4): V = [(-60+120*k/90, 24.2+i*1.3+.35*math.sin(k*.5+i*1.7), -.58) for k in range(91)]; tube(V, .09-.015*i, wht)
# rail at the sea side with lamps and bulbs
for x in np.arange(-22, 22.1, 2): cyl((x, 16.8, 0), .07, 1.1, wht, z0=True); sph((x, 16.8, 1.14), .10, gold)
for z in (.35, .7, 1.0): box((0, 16.8, z), (44, .05, .06), wht, .01)
def lamp(x, y):
    cyl((x, y, 0), .16, .4, dk, z0=True, r2=.09); cyl((x, y, .3), .06, 3.7, dk, z0=True); [tube([(x, y, 3.7), (x+s*.35, y, 4.0), (x+s*.55, y, 3.75)], .035, dk) for s in (-1, 1)]; [sph((x+s*.55, y, 3.5), .20, emit('#fff0c0', 2.4)) for s in (-1, 1)]; sph((x, y, 4.15), .1, gold)
for x, y in ((-5.2, 13.5), (5.2, 13.5), (-6.4, 4.5), (6.4, 4.5), (-7, -5), (7, -5)): lamp(x, y)
for s in (-1, 1):
    for y0, y1, x0, x1 in ((4.5, 13.5, 6.4, 5.2), (-5, 4.5, 7, 6.4)):
        P = [Vector((s*(x0+(x1-x0)*i/18), y0+(y1-y0)*i/18, 3.85-.7*math.sin(math.pi*i/18))) for i in range(19)]; tube(P, .012, dk); [sph((p.x, p.y, p.z-.07), .07, emit(('#ffd98a', '#ff9f8a', '#9fe0ff')[i % 3], 5), n=2) for i, p in enumerate(P[1:-1])]
# the fountain
with into('FNT'):
    lathe((0, 8, 0), [(0, 0), (2.35, 0), (2.4, .12), (2.25, .2), (2.25, .52), (2.42, .58), (2.42, .70), (2.1, .70), (2.1, .45), (0, .45)], st, n=64, sharp=50); cyl((0, 8, .50), 2.1, .06, mat('#6fd0ea', .05, '#4fb8dc', ns=2, coat=1, bump=.4, bs=8), bevel=0, n=64)
    lathe((0, 8, .4), [(.0, 0), (.42, 0), (.36, .25), (.18, .45), (.16, .85), (.28, 1.0), (1.05, 1.22), (1.1, 1.32), (1.0, 1.34), (0, 1.22)], st, n=48, sharp=50); lathe((0, 8, 1.6), [(0, 0), (.16, 0), (.11, .3), (.12, .55), (.5, .72), (.53, .80), (0, .76)], st, n=40, sharp=50); sph((0, 8, 2.55), .17, gold)
    wm = glass('#e8f8ff', .05, .42)
    for n, r0, z0, r1, z1, h in ((14, 1.02, 1.72, 1.75, .52, .12), (9, .5, 2.38, .86, 1.74, .10)):
        for k in range(n): a = k*math.tau/n; tube([((r0+(r1-r0)*u)*math.cos(a), 8+(r0+(r1-r0)*u)*math.sin(a), z0+(z1-z0)*u*u+h*4*u*(1-u)*.5) for u in np.linspace(0, 1, 7)], .035, wm)
    for k in range(6): a = k*math.tau/6; tube([(.05*math.cos(a), 8+.05*math.sin(a), 2.65), (.16*math.cos(a), 8+.16*math.sin(a), 3.15), (.34*math.cos(a), 8+.34*math.sin(a), 2.4)], .03, wm)
# ferris wheel on the pier
with into('FW'):
    C = Vector((-13.5, 34, 11.5)); RR = 9.6
    for dy in (-.7, .7): tube([(C.x+RR*math.cos(a), C.y+dy, C.z+RR*math.sin(a)) for a in np.linspace(0, math.tau, 65)[:-1]], .16, wht, cyclic=True); tube([(C.x+RR*.55*math.cos(a), C.y+dy, C.z+RR*.55*math.sin(a)) for a in np.linspace(0, math.tau, 49)[:-1]], .10, wht, cyclic=True); [between((C.x, C.y+dy, C.z), (C.x+RR*math.cos(a), C.y+dy, C.z+RR*math.sin(a)), .07, wht) for a in np.linspace(0, math.tau, 17)[:-1]]
    for k, a in enumerate(np.linspace(0, math.tau, 17)[:-1]): x, z = C.x+RR*math.cos(a), C.z+RR*math.sin(a); cyl((x, C.y, z-.95), .72, .9, (red, yel, tq, blu)[k % 4], bevel=.2); cyl((x, C.y, z-.25), .8, .18, wht, bevel=.06); sph((x, C.y-.8, z), .18, emit('#ffe6a0', 6), n=2)
    sph(C, 1.0, gold, (1, .9, 1)); [between((C.x+s*5.2, C.y+d, -.5), C+Vector((0, d, 0)), .26, tq) for s in (-1, 1) for d in (-1.2, 1.2)]; box((-13.5, 34, .1), (16, 9, .5), pl, .05); [cyl((-13.5+x, 30, -3), .3, 3.2, dk, z0=True) for x in (-7, -3.5, 0, 3.5, 7)]
# stalls
def stall(x, y, rz, c, c2, kind):
    with grab() as g:
        box((0, 0, .55), (2.8, 1.3, 1.1), wht, .04); box((0, -.68, .58), (2.5, .04, .8), mat(c, .4, coat=.5), .02); box((0, 0, 1.13), (3.0, 1.5, .08), wood('#c98a4a', '#9a5e2c', 'x', coat=.5), .02); [cyl((a*1.35, b*.6, 1.1), .045, 1.5, wht, z0=True) for a in (-1, 1) for b in (-1, 1)]
        for i in range(10): xx = -1.62+i*.36; m = mat(c if i % 2 else '#fff6ea', .6); mesh([(xx, -1.15, 2.38), (xx+.36, -1.15, 2.38), (xx+.36, .75, 3.02), (xx, .75, 3.02)], [(0, 1, 2, 3)], m); prism([(0, 0), (.36, 0), (.36, -.16), (.27, -.24), (.09, -.24), (0, -.16)], .02, m, (xx, -1.15, 2.38), (1.57, 0, 0), 0)
        box((0, .68, 1.9), (2.8, .05, 1.6), mat(c2, .7), 0); sph((0, -.2, 2.35), .09, emit('#ffe6b0', 6), n=2)
        for i in range(5):
            X = -1.0+i*.5
            if kind == 0: prism([(-.07, 0), (.07, 0), (.03, -.0), (0, -.22)], .07, mat('#e0a860', .7), (X, -.2, 1.42), (1.57, 0, 0), .01); sph((X, -.24, 1.48), .10, mat(('#ff9fb8', '#fff3e0', '#a8e0b0', '#ffd25a', '#b89fe8')[i], .5))
            elif kind == 1: sph((X, -.1, 1.34+.1*(i % 2)), .15, mat(('#ffb0d0', '#9fd8ff')[i % 2], .9), bump=.15, seed=i)
            else: cyl((X, -.2, 1.17), .07, .24, mat(('#ff6b5a', '#ffc93f', '#4fc0b8')[i % 3], .3, coat=.6), z0=True, r2=.09)
    g.move((x, y, 0), rz)
with into('ST'): stall(-9.6, 8.8, .75, '#ff6b5a', '#ffe0c0', 0); stall(9.6, 9.0, -.75, '#3fa9c8', '#fff0d0', 1); stall(-11.5, 2.0, 1.1, '#ffb52e', '#d8f0e8', 2); stall(11.4, 2.2, -1.1, '#8f6fe0', '#ffe0d0', 0); stall(-12.5, -5.5, 1.3, '#4fc0a8', '#fff0d0', 1); stall(12.5, -5.5, -1.3, '#ff7fa0', '#fff0d0', 2)
# bunting across
for y0, z0, x0 in ((11.5, 5.0, 9), (-1, 5.2, 11)):
    P = [Vector((-x0+2*x0*i/34, y0, z0-1.0*math.sin(math.pi*i/34))) for i in range(35)]; tube(P, .012, wht); [cyl((s*x0, y0, 0), .06, z0, wht, z0=True) for s in (-1, 1)]
    for i in range(1, 34): prism([(-.18, 0), (.18, 0), (0, -.36)], .015, mat(('#ff6b5a', '#ffc93f', '#3fb8b0', '#4f7ff0')[i % 4], .6), P[i], (1.57, 0, 0), 0)
# the giant party screen behind the fountain, high over the crowd
steel = mat('#b9c0d8', .35, '#9aa2c0', ns=3, coat=.4); pur = fabric('#5a4fd0', '#4038a8')
def truss(x, y, z0, z1):
    for a in (-1, 1):
        for b in (-1, 1): between((x+a*.2, y+b*.2, z0), (x+a*.2, y+b*.2, z1), .035, steel, 8)
    z = z0; k = 0
    while z < z1-.5: [between((x-.2*g, y-.2, z), (x+.2*g, y-.2, z+.5), .018, steel, 6) for g in ((1,) if k % 2 else (-1,))]; z += .5; k += 1
with into('SCRN'):
    for x in (-5.0, 5.0): truss(x, 15.4, 0, 11.2)
    box((0, 15.6, 7.7), (9.4, .5, 5.9), dk, .08); box((0, 15.32, 7.7), (8.9, .04, 5.4), mat('#0f1238', .25, coat=.6), .01); box((0, 15.4, 10.95), (10.6, .5, .4), steel, .04); [sph((-4.7+i*.78, 15.2, 11.0), .11, emit('#fff2c8', 9), n=2) for i in range(13)]; [sph((-4.7+i*.78, 15.2, 4.72), .09, emit('#fff2c8', 7), n=2) for i in range(13)]
    for s in (-1, 1): box((s*5.9, 15.6, 7.6), (1.1, .3, 5.0), (red, blu)[s > 0], .05); [sph((s*5.9, 15.42, 5.8+i*.9), .2, wht, (1, .1, 1)) for i in range(5)]
    V = [(-4.7+9.4*i/120, 15.5+.09*math.sin(i*.9), z) for z in (4.7, .05) for i in range(121)]; mesh(V, [(i, i+1, 122+i, 121+i) for i in range(120)], pur, smooth=True)
# the town behind the camera (for the reverse) 
C_ = [('#f2a98e', '#e08f78'), ('#9fc8dc', '#86b2ca'), ('#f6d9a0', '#e8c484'), ('#b9a4e0', '#a08acc'), ('#f4c0b0', '#e4a594'), ('#a8d8c0', '#8cc4aa')]
wg = mat('#8fd0f4', .1, '#6fb4e4', ns=.4, coat=1)
with into('CITY'):
    for i in range(8):
        x = -29+i*8.3; h = (9, 14, 11, 16, 10, 13, 17, 10)[i]; y = -21-(i % 2)*2.5; box((x, y, h/2), (7.8, 7, h), mat(C_[i % 6][0], .7, C_[i % 6][1], ns=.3, world=True), .06); box((x, y, h+.1), (8.1, 7.3, .3), wht, .03)
        for a in range(4):
            for k in range(int(h/2.3)): X = x-3.9+(a+.5)*1.95; box((X, y+3.52, 1.5+k*2.3), (1.15, .08, 1.45), wht, .01); box((X, y+3.56, 1.5+k*2.3), (.95, .06, 1.25), emit('#ffe2a8', 1.2) if R.random() < .2 else wg, 0)
    for x in (-15, -5, 6, 16): tree((x, -14.5, 0), 4.8, 1.6, int(x+20), '#8fc045', '#4f9a3a', dens=45)
sun((.62, .55, .40), '#ffc27a', 5.0, 1.2); area((0, -8, 10), (0, 8, 0), '#ffe2cc', 1300, 20, 8, gloss=False)
sky([(0, '#ffdca0'), (.12, '#ffcfa8'), (.34, '#a8d8f0'), (1, '#4f98e0')], 1.05, 1.2, (.62, .55, .22), '#ffe2a8', .5, 20, clouds=('#fff0dc', '#ffc8b0', .44, 1.1))
LOOK.update(exp=.86, sat=1.16, haze=(130, '#ffdcb0', .28, .9), shadow=(.16, .10, .26), bloom=.2)
L = dict(dir=[.45, -.85], tint=[1.06, .99, .92], shade=[.80, .66, .86], rim=[1, .88, .62], rim_side=1, ambient=.72); LR = dict(L, dir=[-.5, -.85], rim_side=-1)
mk = dict(you=(0, -1.2, .5), nad=(.55, -1.7, 0), dad=(0, 4.9, 0), c1=(-1.6, 4.7, 0), c2=(1.6, 4.7, 0), c3=(-2.6, 4.9, 0), c4=(2.6, 4.9, 0))
def hid(*h):
    def f():
        for k in ('FNT', 'FW', 'ST', 'CITY', 'SCRN'):
            for o in bpy.data.collections[k].objects: o.hide_render = k in h
    return f
cam('wide', (0, -7.2, 3.3), (-.2, 8, 2.5), 27, None, None, None, L, mk, 'the whole boardwalk', hid('CITY'))
cam('mid', (0, .3, 1.55), (0, 8, 1.75), 30, None, None, None, L, mk, 'dad and the banner at the fountain', hid('CITY'))
cam('cu', (.1, 2.9, 1.52), (0, 8, 1.55), 36, .9, 2.0, None, L, mk, 'single at the fountain', hid('CITY'))
cam('rev', (0, 2.4, 1.5), (0, -6, 1.5), 30, None, None, None, LR, mk, 'you in the chair, city behind', hid('FNT', 'FW', 'SCRN'))
cam('rcu', (0, .7, 1.3), (0, -6, 1.5), 36, .9, 1.9, None, LR, mk, 'single, city behind', hid('FNT', 'FW', 'SCRN'))
cam('scr', (0, 2.2, 1.5), (0, 15, 6.3), 27, None, None, None, L, mk, 'up at the giant screen over the fountain', hid('CITY'))
go('bwlk')
