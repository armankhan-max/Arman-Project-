from lib_b import *
reset(); R = random.Random(5)
st = metal('#8f96a8', .35); dk = mat('#33304a', .5); cream = mat('#f3dfb4', .8, '#e0c48c', ns=.7, bump=.25, bs=16, world=True); teal = mat('#2f8f8a', .55, '#24716f', ns=1, coat=.3, world=True); white = mat('#fff3df', .5)
wx = wood('#b9783f', '#7d4722', 'x'); PC = ['#e2604a', '#f0b545', '#3fa39a', '#5b7fc4', '#8a68b8', '#e98fa0', '#7aa04a']
# corridor along y: x -1.9..1.9, y -3..15 ; camera looks +y or at the left wall
box((0, 6, -.05), (4, 19, .1), checker('#efe2c6', '#7fa8a0', .5, rough=.22, coat=.5), 0)
box((-2.0, 6, 1.6), (.2, 19, 3.2), cream, 0); box((2.0, 6, 1.6), (.2, 19, 3.2), cream, 0); box((-1.88, 6, .55), (.06, 19, 1.1), teal, 0); box((1.88, 6, .55), (.06, 19, 1.1), teal, 0); [box((s*1.86, 6, 1.13), (.09, 19, .07), wood(axis='y'), .01) for s in (-1, 1)]
box((0, 6, 3.25), (4, 19, .1), mat('#efe4cc', .9), 0); [box((0, y, 3.18), (4, .14, .1), wx, .01) for y in np.arange(-2.5, 15, 2.4)]
for y in np.arange(-1.3, 15, 2.4): box((0, y, 3.17), (.5, 1.2, .06), st, .02); box((0, y, 3.13), (.4, 1.1, .02), emit('#fff0d0', 5), .005)
# lockers right wall
for k in range(26):
    y = -1.8+k*.42
    if 5.4 < y < 7.0: continue
    c = mat(('#c94f45', '#b8433f')[k % 2], .4, coat=.4, na=.2); box((1.68, y, 1.0), (.36, .4, 1.95), c, .02); box((1.49, y, 1.0), (.02, .35, 1.86), mat(dark(('#c94f45', '#b8433f')[k % 2], .93), .38, coat=.5), .012)
    [box((1.475, y, 1.62+j*.05), (.012, .2, .014), dk, .003) for j in range(4)]; box((1.465, y+.12, 1.02), (.03, .03, .12), st, .008)
[box((1.68, y, 2.03), (.4, .7, .1+.05*(i % 2)), mat(PC[i % 7]), .01) for i, y in enumerate((-.9, .6, 2.2, 4.1, 8.4))]
# classroom doors left wall. door 1 opening (y 2.0..3.0) is EMPTY: the door is in her hand
def frame(y, w=1.02, h=2.12):
    for s in (-1, 1): box((-1.84, y+s*(w/2+.05), h/2), (.2, .1, h), white, .012)
    box((-1.84, y, h+.05), (.2, w+.2, .12), white, .012)
def door(y, c, k):
    frame(y); box((-1.83, y, 1.05), (.06, 1.0, 2.1), mat(c, .5, dark(c, .8), coat=.3), .015); box((-1.79, y, 1.55), (.02, .5, .55), white, .008); box((-1.785, y, 1.55), (.02, .42, .47), emit('#ffe9b8', 1.5), 0); sph((-1.75, y+.38, 1.0), .035, metal('#d8a850')); box((-1.79, y, .35), (.012, .8, .3), st, .005)
frame(2.5); box((-1.885, 2.5, 1.06), (.1, 1.02, 2.12), mat('#2a2140', .9), 0); box((-1.84, 2.5, 1.06), (.02, 1.0, 2.1), mat('#3a3358', .95, '#2a2446', ns=1.5), 0)
[box((-1.8, 2.0, z), (.06, .03, .13), st, .006, rot=(.5*(1 if z > 1 else -1), 0, .4)) for z in (.4, 1.75)]
door(6.2, '#3f8f7d', 1); door(9.8, '#5b7fc4', 2); door(13.2, '#c9604a', 3)
# notice boards with child drawings (shapes only)
def board(y, k):
    box((-1.87, y, 1.85), (.05, 1.9, 1.0), wood(axis='y'), .015); box((-1.84, y, 1.85), (.03, 1.78, .88), mat('#4f7f5a', .95, '#3f6b4b', ns=20), 0); r = random.Random(k)
    for i in range(8):
        yy = y-.68+(i % 4)*.45; zz = 2.06-(i//4)*.42; box((-1.82, yy, zz), (.006, .34, .32), mat(r.choice(['#fff3df', '#cfe8f2', '#f7e2a4', '#f2cfc4']), .8), 0, rot=(r.uniform(-.08, .08), 0, 0)); sph((-1.815, yy+r.uniform(-.08, .08), zz), r.uniform(.05, .11), mat(PC[(i+k) % 7]), (.03, 1, 1)); sph((-1.8, yy, zz+.13), .012, mat(PC[i % 7], .3), n=2)
board(4.35, 1); board(8.0, 2); board(.6, 3)
# far end: big window
box((0, 15.1, 1.6), (4, .1, 3.2), cream, 0); box((0, 15.0, 1.75), (2.3, .06, 1.9), white, .02); box((0, 14.96, 1.75), (2.14, .03, 1.74), emit('#ffe6b0', 5.5), 0); [box((x, 14.93, 1.75), (.06, .04, 1.8), white, .005) for x in (-.55, 0, .55)]; box((0, 14.93, 1.75), (2.2, .04, .06), white, .005)
for x, y, k in ((-1.5, 14.2, 1), (1.5, 14.2, 2), (-1.5, 11.6, 3)): cyl((x, y, 0), .2, .42, mat(PC[k+1], .5, coat=.3), r2=.26, z0=True, bevel=.02); bush((x, y, .62), .42, k, leaf=.12, dens=420)
box((-1.55, 4.35, .42), (.5, 1.7, .07), wood(axis='y'), .02); [box((-1.55, 4.35+s*.7, .2), (.4, .07, .4), dk, .01) for s in (-1, 1)]
# lights
for y in (0, 3.6, 7.2, 10.8): area((0, y, 3.0), (0, y, 0), '#ffeccb', 95, 2.6, 1.2, gloss=False)
area((0, 14.4, 1.9), (0, 5, .6), '#ffd48a', 260, 1.8); area((-.4, -2.6, 2.3), (-.2, 3, 1.), '#fff0dc', 150, 2.2); area((-1.7, 2.5, 1.3), (1, 2.5, 1), '#ffc870', 30, .9)
sky([(0, '#ffe6c0'), (1, '#8fc4e8')], .4, 1.)
LOOK.update(exp=.74, sat=1.05, wb=(1.03, 1., .95), haze=(30, '#ffe3ae', .35, .8), shadow=(.16, .07, .18), bloom=.25)
L = dict(dir=[.55, -.8], tint=[1.04, 1., .93], shade=[.70, .60, .76], rim=[1, .88, .6], rim_side=1, ambient=.65)
cam('wide', (.35, -2.6, 1.35), (-.12, 6, 1.15), 27, 4, 4.6, None, L, dict(tum=(-1.0, 2.35, 0), rhea=(.5, 3.6, 0), f1=(.05, 4.5, 0), f2=(1.0, 4.6, 0), near=(.2, 1.2, 0)), 'corridor; empty door frame on the left')
cam('door', (1.25, .3, 1.35), (-1.75, 2.75, 1.12), 30, 3, 3.6, None, dict(L, dir=[.6, -.75]), dict(tum=(-.95, 2.35, 0), rhea=(-.2, 3.3, 0)), 'three quarter view of the empty door frame')
cam('cu', (-.9, -.2, 1.42), (1.6, 4.4, 1.38), 46, 1.0, 1.9, None, L, dict(tum=(.0, 1.7, 0)), 'soft lockers, for close ups')
go('hall')
