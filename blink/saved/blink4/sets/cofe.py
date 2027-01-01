from lib_b import *
# small local cafe, friday evening. window wall y 2.4, table at the window, counter on the right
reset(); R = random.Random(4)
br = bricks('#c8654a', '#a84a3a', '#e0b89a', 'xz'); bry = bricks('#c8654a', '#a84a3a', '#e0b89a', 'yz'); wd = wood('#b9783f', '#7d4722', 'x', planks=(1.6, .16), rough=.35, coat=.4, world=True); wz = wood('#a8683a', '#6f3f26', 'z'); wx = wood('#c98a50', '#8f5531', 'x', coat=.3); dk = mat('#2a2448', .45, coat=.3); gold = metal('#e0a84a', .25); teal = mat('#2a7f80', .5, '#216a6e', ns=.8, world=True); cream = mat('#fff0d8', .5); red = mat('#e2574c', .4, coat=.3)
box((0, 0, -.05), (12, 9, .1), wd, 0); box((0, 0, 3.15), (12, 9, .1), mat('#4a3358', .9), 0)
WX0, WX1, WZ0, WZ1 = -2.7, 1.5, .78, 2.55
for a, b, z0, z1 in ((-6, WX0, 0, 3.1), (WX1, 6, 0, 3.1), (WX0, WX1, 0, WZ0), (WX0, WX1, WZ1, 3.1)): cbox((a, 2.4, z0), (b, 2.6, z1), br, 0)
box((-6.05, 0, 1.55), (.1, 9, 3.1), teal, 0); box((6.05, 0, 1.55), (.1, 9, 3.1), bry, 0); box((0, -4.55, 1.55), (12, .1, 3.1), teal, 0)
for k in range(4): box((WX0+(WX1-WX0)*k/3, 2.40, (WZ0+WZ1)/2), (.08, .22, WZ1-WZ0), dk, .012)
for z in (WZ0, 2.05, WZ1): box(((WX0+WX1)/2, 2.40, z), (WX1-WX0+.1, .22, .08), dk, .012)
box(((WX0+WX1)/2, 2.24, WZ0-.02), (WX1-WX0+.3, .36, .05), wx, .015)
for x, s, c in ((-2.45, 2, '#ffc23d'), (-1.95, 3, '#3fb8b0'), (1.15, 5, '#ff8f6b')): cyl((x, 2.22, WZ0+.01), .07, .13, mat(c, .4, coat=.5), r2=.09, z0=True, bevel=.01); bush((x, 2.22, WZ0+.26), .15, s, '#6fae4a', '#2f7a44', leaf=.06, dens=700)
# night street: shops, lamps, bokeh
box((0, 8, -.2), (40, 11, .1), mat('#4a4478', .35, coat=.6), 0)
for i, c in enumerate(('#4a3f86', '#5a3f7a', '#3a4a8a', '#6a4478', '#40407f', '#4f3f80')):
    x = -11+i*4.4; h = 6+(i*5 % 3); box((x, 13, h/2), (4.3, 1, h), mat(c, .8), .02); box((x, 12.45, 1.5), (3., .1, 1.9), emit(('#ffca7a', '#ff9f8a', '#9fe0ff')[i % 3], 1.5), .02); box((x, 12.1, 2.75), (3.6, .9, .1), mat(('#e2574c', '#2fa6a0', '#ffb02e')[i % 3], .6), .02, rot=(-.3, 0, 0))
    [box((x+q, 12.36, 1.5), (.07, .08, 1.95), dk, .01) for q in (-1.5, -.5, .5, 1.5)]; box((x, 12.36, 2.05), (3.0, .08, .06), dk, .01); [cyl((x-1.2+q*.42, 12.34, .58), .14, .34+.22*((q*3+i) % 4), mat(('#5a3f7a', '#8a4a5a', '#3a4a8a')[(q+i) % 3], .8), z0=True, r2=.10) for q in range(7)]; [sph((x-1.1+q*.55, 12.2, 2.3), .05, emit('#fff0c0', 8), n=2) for q in range(5)]
    for k in range(3):
        for z in (4., 5.6): (box((x-1.2+k*1.2, 12.45, z), (.6, .08, .9), emit('#ffd58a', 1.6) if (k+i+int(z)) % 2 else mat('#2f3470', .3), .01))
for x in (-4.6, 0.6, 5.2): cyl((x, 7.5, 0), .05, 3.4, dk, z0=True); sph((x, 7.5, 3.5), .2, emit('#ffe2a0', 12))
# string lights
def strg(y, z, n, amp, x0=-5.8, x1=5.8):
    f = lambda u: Vector((x0+(x1-x0)*u, y, z-amp*abs(math.sin(u*math.pi*3)))); tube([f(i/48) for i in range(49)], .007, dk, res=1, smooth=False)
    for i in range(n): p = f((i+.5)/n); sph(p-Vector((0, 0, .05)), .034, emit(('#ffd98a', '#ffc06a')[i % 2], 11), n=2)
strg(2.2, 2.98, 30, .18); strg(.4, 3.05, 30, .2)
# framed icons on the brick
for x, k in ((2.25, 0), (-3.35, 1), (-4.3, 2), (3.1, 3)):
    box((x, 2.37, 1.85), (.66, .05, .82), wz, .012); box((x, 2.34, 1.85), (.56, .02, .72), mat(('#ffe2b0', '#9fd8d0', '#ffb8a0', '#ffd060')[k], .8), .004)
    if k in (0, 3): cyl((x, 2.325, 1.78), .14, .012, cream, rot=(1.57, 0, 0)); box((x, 2.32, 1.80), (.24, .014, .18), mat('#e2574c', .7), .03); tube([(x+.12, 2.315, 1.86), (x+.2, 2.315, 1.83), (x+.12, 2.315, 1.74)], .016, mat('#e2574c', .7)); [tube([(x-.06+q*.06, 2.315, 1.94), (x-.045+q*.06, 2.315, 2.0), (x-.07+q*.06, 2.315, 2.06)], .009, mat('#8f5531')) for q in range(3)]
    else: sph((x, 2.33, 1.85), .17, mat('#8f5531', .6), (1, .05, .7)); tube([(x-.13, 2.315, 1.80), (x, 2.315, 1.87), (x+.13, 2.315, 1.90)], .010, cream)
# counter with the espresso machine
with into('BAR'):
    box((4.1, .9, .5), (1.0, 2.9, 1.0), teal, .03); box((4.05, .9, 1.03), (1.2, 3.0, .06), wx, .02); [box((3.575, -.3+k*.48, .5), (.03, .38, .7), mat('#3fa0a0', .5), .02) for k in range(6)]
    box((4.3, 1.5, 1.30), (.55, .9, .44), metal('#d8dce8', .18), .05, seg=4); box((4.3, 1.5, 1.55), (.6, .95, .06), red, .02); [cyl((4.0, 1.25+k*.5, 1.28), .04, .10, dk) for k in range(2)]; [cyl((4.2+.16*(k % 2), 1.2+.15*k, 1.585), .045, .07, cream, z0=True) for k in range(5)]
    lathe((4.1, .2, 1.06), [(0, 0), (.16, 0), (.17, .02), (.03, .04), (.03, .1), (.2, .11), (.21, .125), (0, .125)], cream); [sph((4.1+.1*math.cos(a), .2+.1*math.sin(a), 1.22), .055, mat(('#e8a04a', '#8a4a2a', '#ff9fb0')[int(a) % 3], .6), (1, 1, .7)) for a in (0, 1.1, 2.2, 3.3, 4.4, 5.5)]; lathe((4.1, .2, 1.18), [(.2, 0), (.2, .12), (.12, .2), (0, .22)], glass('#f4fbff', .03, .15))
for z in (1.75, 2.15): box((4.6, 2.24, z), (1.9, .28, .04), wx, .01); [cyl((3.85+k*.2, 2.22, z+.02), .055, .15+.04*(k % 2), mat(('#ffc23d', '#3fb8b0', '#fff0d8', '#e2574c')[(k*3+int(z*4)) % 4], .5, coat=.3), z0=True, bevel=.01) for k in range(8)]
# tables
def chair(x, y, rz, c):
    with grab() as g:
        cyl((0, 0, .45), .21, .04, mat(c, .5, coat=.3), bevel=.015); [between((a*.13, b*.13, .44), (a*.19, b*.19, 0), .016, dk) for a in (-1, 1) for b in (-1, 1)]
        tube([(-.19, .12, .45), (-.20, .2, .8), (-.12, .23, .92), (.12, .23, .92), (.20, .2, .8), (.19, .12, .45)], .018, dk); box((0, .225, .80), (.34, .03, .12), mat(c, .5, coat=.3), .02)
    g.move((x, y, 0), rz)
def tab(x, y): cyl((x, y, .74), .44, .035, wx, bevel=.014, n=48); cyl((x, y, .715), .45, .02, dk, n=48); cyl((x, y, 0), .03, .72, dk, z0=True); cyl((x, y, 0), .24, .03, dk, z0=True, bevel=.01)
with into('CH'): chair(-.80, 1.18, 1.0, '#ffc23d'); chair(.66, 1.18, -1.0, '#ff8f6b')
with into('FG'):
    tab(-.07, .92); cyl((-.07, 1.14, .76), .045, .10, glass('#ffe9c0', .05, .5), z0=True); cyl((-.07, 1.14, .765), .038, .05, emit('#ffb85a', 7), z0=True)
tab(-4.1, 1.1); chair(-4.75, 1.1, 1.3, '#3fb8b0'); chair(-3.45, 1.15, -1.2, '#ffc23d'); tab(2.5, -2.6); chair(3.1, -2.5, -1.2, '#3fb8b0'); cyl((-4.1, 1.05, .76), .05, .09, cream, z0=True); tab(-3.9, -2.6); chair(-4.5, -2.6, 1.3, '#ff8f6b')
# pendants
for x, y in ((-.07, .9), (-4.1, 1.1), (4., 1.6), (4., .3), (2.5, -2.6)):
    between((x, y, 2.35), (x, y, 3.1), .008, dk); lathe((x, y, 2.14), [(.2, 0), (.19, .05), (.10, .17), (.03, .21), (0, .22)], mat('#2a7f80' if x < 3 else '#e2574c', .35, coat=.6)); sph((x, y, 2.17), .06, emit('#ffdca0', 15)); spot((x, y, 2.12), (x, y, 0), '#ffc888', 120, 105, .8, .1)
cyl((-5.4, 2.0, 0), .22, .4, mat('#ffc23d', .5), r2=.27, z0=True, bevel=.03); bush((-5.4, 2., .95), .6, 7, '#5fa04a', '#2f6a44', leaf=.14, dens=260)
# door wall on the camera side, seen from the window
box((-1.5, -4.46, 1.1), (1.1, .08, 2.2), dk, .02); box((-1.5, -4.40, 1.3), (.8, .05, 1.5), emit('#6a7fd0', .7), .02)
for x in (.6, 2.6): box((x, -4.46, 1.6), (1.5, .07, 1.3), dk, .02); box((x, -4.42, 1.6), (1.36, .05, 1.16), emit('#7a80d8', .6), .01)
area((0, -3.2, 2.8), (0, 1, 1), '#ffd9a8', 105, 5, 1.6, gloss=False); area((0, .2, 3.0), (0, .4, 0), '#ffcf98', 100, 7, 4, gloss=False); area((-.5, 3.4, 1.8), (-.4, 0, 1), '#8f9cff', 50, 3.6, 1.6, gloss=False); area((4.2, -.8, 2.4), (4.4, 2, 1.2), '#ffd0a0', 40, 1.2, gloss=False)
sky([(0, '#5a4fa0'), (.5, '#3a3a8a'), (1, '#25255f')], .35, .9)
LOOK.update(exp=.95, sat=1.16, haze=(40, '#8a6ac0', .22, .6), bloom=.26, shadow=(.16, .08, .30))
L = dict(dir=[-.15, -1], tint=[1.06, .97, .86], shade=[.66, .54, .78], rim=[.72, .74, 1], rim_side=1, ambient=.62)
M = dict(you_seat=(-.80, 1.18, .47), nad_seat=(.66, 1.18, .47), t=(-.07, .92, .76))
cam('mid', (-.05, -1.75, 1.36), (-.07, 1.6, 1.10), 31, None, None, {'fg': ['FG']}, L, M, 'the window table')
cam('cu', (.35, -.45, 1.32), (-.82, 1.5, 1.14), 42, .9, 1.95, None, L, M, 'you single')
cam('ncu', (-.60, -.45, 1.32), (.72, 1.5, 1.14), 42, .9, 2.0, None, dict(L, rim_side=-1), M, 'nadia single')
cam('wide', (-1.9, -4.0, 1.7), (.45, 1.6, 1.15), 25, None, None, {'fg': ['FG']}, L, M, 'the cafe')
def hid(*h):
    def f():
        for k in ('FG', 'CH', 'BAR'):
            for o in bpy.data.collections[k].objects: o.hide_render = k in h
    return f
CAMS['mid']['pre'] = CAMS['wide']['pre'] = hid(); CAMS['cu']['pre'] = CAMS['ncu']['pre'] = hid('FG')
go('cofe')
