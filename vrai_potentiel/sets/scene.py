from lib_b import *
reset(); R = random.Random(8); NP = np.random.RandomState(8)
# concert: stage floor z=0 for y>0 (towards -y = audience). crowd at y<-3, z=-1.6
fl = mat('#2a2348', .22, '#3a2f60', ns=2, coat=.5, bump=.1, world=True); dk = mat('#171430', .7); st = metal('#8a8fb0', .3)
box((0, 5, -.1), (24, 12, .2), fl, .02); box((0, -1.02, -.85), (24, .1, 1.7), dk, 0); box((0, -1.05, -.06), (24, .06, .05), emit('#ffb44a', 6), 0)
box((0, 11, 4.5), (26, .2, 10), dk, 0); box((0, -30, -1.75), (90, 60, .1), dk, 0)
def truss(a, b):
    a, b = Vector(a), Vector(b); n = max(2, int((b-a).length/.6)); u = (b-a).normalized(); s = Vector((0, .18, 0)); w = Vector((0, 0, .18)) if abs(u.z) < .5 else Vector((.18, 0, 0))
    for p in (s+w, s-w, -s+w, -s-w): between(a+p, b+p, .025, st, 8)
    for i in range(n): p, q = a+(b-a)*(i/n), a+(b-a)*((i+1)/n); between(p+s+w, q-s-w, .014, st, 6); between(p-s+w, q+s-w, .014, st, 6)
truss((-8, 8, 0), (-8, 8, 7.2)); truss((8, 8, 0), (8, 8, 7.2)); truss((-8, 8, 7.2), (8, 8, 7.2)); truss((-8, 1, 7.2), (8, 1, 7.2)); truss((-8, 1, 7.2), (-8, 8, 7.2)); truss((8, 1, 7.2), (8, 8, 7.2))
C = ['#ffb84a', '#ff5fa8', '#5fd0ff', '#ffd98a', '#9a6aff']
for i in range(9):
    x = -7+i*1.75; cyl((x, 7.9, 6.85), .17, .34, dk, rot=(.5, 0, 0)); cyl((x, 7.8, 6.68), .15, .03, emit(C[i % 5], 26), rot=(.5, 0, 0)); cone((x, 7.75, 6.6), (x*.45, 3.2, 0), C[i % 5], .16, 7.5, 13)
for i in range(7): x = -6+i*2; cyl((x, .9, 6.9), .16, .3, dk, rot=(-.5, 0, 0)); cone((x, .8, 6.8), (x*1.5, -14, -1), C[(i+2) % 5], .10, 16, 10)
for x in (-6.2, 6.2):
    for k in range(4): box((x, 6.5, .55+k*1.05), (1.5, .9, 1.), mat('#24203f', .6), .04); [cyl((x+s*.36, 6.03, .55+k*1.05), .28, .05, mat('#3f3a5c', .4), rot=(1.57, 0, 0)) for s in (-1, 1)]
for k in range(13):   # big led wall: warm vertical strips
    box((-5.1+k*.85, 10.7, 3.5), (.5, .1, 2.+2.8*abs(math.sin(k*1.1+.6))), emit(C[k % 5] if k % 2 else '#ffc860', 2.2), .02)
with into('MIC'): between((0, .4, 0), (0, .4, 1.28), .016, st); cyl((0, .4, .01), .17, .03, dk); cyl((0, .33, 1.33), .022, .15, dk, rot=(1.1, 0, 0)); sph((0, .25, 1.37), .045, st)
hd = [mat(c, .8) for c in ('#1c1838', '#251f48', '#201a3e')]; with_l = emit('#fff0c0', 14)
protos = []
for j in range(6):
    with grab() as g:
        m = hd[j % 3]; h = 1.5; sph((0, 0, h), .2, m, n=2); cyl((0, 0, h-.62), .25, .8, m, r2=.18, bevel=0, n=10)
        if j in (1, 3, 5): between((.2, 0, h-.3), (.27, 0, h+.38), .05, m, 6)
        if j in (1, 3): box((.27, 0, h+.45), (.05, .02, .09), with_l, 0)
    g.hide(); protos.append(g)
for row in range(22):
    y = -3.4-row*.85-row*row*.03; w = 7+row*1.0; n = int(w*2/.8); z = -1.7+(0 if row < 6 else (row-6)*.14)
    for i in range(n): place(protos[R.randrange(6)], (-w+i*.8+R.uniform(-.2, .2)+(row % 2)*.4, y+R.uniform(-.2, .2), z+R.uniform(-.1, .12)), 0, 1.)
for s in (-1, 1): box((s*36, -26, 3), (1, 50, 11), dk, 0)
box((0, -52, 5), (90, 1, 15), mat('#1c1a44', .9), 0)
[sph((R.uniform(-32, 32), -51+R.uniform(0, 6), R.uniform(1.5, 8)), .07, with_l, n=1) for k in range(120)]
spot((0, -9, 8), (0, .8, 1), '#fff0d0', 2600, 20, .5); area((0, 1, 7), (0, 3, 0), '#ff9a6a', 500, 9); area((0, -6, 7), (0, -14, -1), '#6a5aff', 1500, 16); area((0, 9, 6), (0, -10, 0), '#ffb060', 900, 12, 3)
sky([(0, '#120d30'), (1, '#120d30')], .7)
LOOK.update(exp=1.15, sat=1.15, haze=(60, '#6a3ab0', .45, .6), bloom=.36, bth=.8, shadow=(.08, .03, .2))
Lf = dict(dir=[0, -1], tint=[1.05, .96, .92], shade=[.56, .42, .85], rim=[1, .75, .4], rim_side=1, ambient=.5); Lb = dict(dir=[.3, -.9], tint=[.86, .76, 1.], shade=[.4, .32, .74], rim=[1, .85, .5], rim_side=-1, ambient=.45)
def mc(h):
    def f():
        for o in bpy.data.collections['MIC'].objects: o.hide_render = h
    return f
cam('front', (0, -13.5, 1.6), (0, 4, 2.6), 27, None, None, None, Lf, dict(m=(0, .85, 0)), 'from the crowd to the stage', mc(False))
cam('mid', (.25, -3.2, .8), (0, 4, 1.7), 30, 4, 4.4, None, Lf, dict(m=(0, .85, 0)), 'singer', mc(False))
cam('back', (-.9, 4.6, 1.95), (.5, -14, .35), 27, None, None, None, Lb, dict(m=(0, .9, 0)), 'behind the singer towards the crowd', mc(True))
go('scene')
