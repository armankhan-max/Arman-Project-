from lib_b import *
# late-night TV studio. desk at x .9, y 1.6; host behind it y 2.25; skyline wall y=4; cameras and audience in front
reset(); R = random.Random(9)
H = 4.2; flo = mat('#2a2f7a', .10, '#232766', ns=1, coat=1, bump=0); wd = wood('#c9824a', '#8a4f2c', 'x', coat=.6, rough=.25); wz = wood('#c9824a', '#8a4f2c', 'z', coat=.6, rough=.25); gold = metal('#f0bf58', .2); dk = mat('#20204a', .4, coat=.4); bl = mat('#3346b8', .5, '#2a3a9c', ns=1); cur = fabric('#c02f4c', '#96203a'); crm = mat('#fff2dc', .4, coat=.4)
box((0, .5, -.05), (16, 12, .1), flo, 0); box((.4, 1.9, .09), (6.4, 3.4, .18), wd, .03, seg=3); box((.4, .20, .09), (6.4, .03, .12), emit('#ffb84a', 3), .01)
# skyline behind window panels
box((0, 5.3, 2.4), (14, .05, 5), custom(lambda t: (lambda x, y, z: dict(col='#000000', emit=t.ramp(t.math('DIVIDE', z, 4.6), [(0, '#ff8a6a'), (.22, '#c45aa0'), (.5, '#5a3fb0'), (1, '#1a1a5a')]), estr=1.0))(*t.xyz(t.pos())[:3])), 0)
for i in range(46):
    x = -6.6+i*.29; w = R.uniform(.26, .5); h = R.uniform(.8, 2.6)*(1.1 if abs(x-1) > 1.6 else .8); y = 5.0+R.uniform(0, .2); box((x, y, h/2), (w, .08, h), mat(R.choice(['#1e1c52', '#28246a', '#332a78']), .8), 0)
    for k in range(int(h/.14)):
        for j in range(max(1, int(w/.1))):
            if R.random() < .45: box((x-w/2+.06+j*.1, y-.045, .1+k*.14), (.045, .01, .07), emit(R.choice(['#ffe08a', '#ffd070', '#9fd8ff', '#ffb070']), 2.4), 0)
cyl((2.9, 5.15, 3.35), .34, .02, emit('#fff2c8', 1.8), rot=(1.57, 0, 0), bevel=0)
for x in (-3.2, -1.6, 0, 1.6, 3.2, 4.8): box((x, 4.2, 2.05), (.12, .18, 4.0), wz, .02); box((x, 4.10, 2.05), (.03, .02, 3.9), emit('#ffcf7a', 3), 0)
for z in (.55, 2.35, 4.0): box((.8, 4.2, z), (8.2, .18, .12), wd, .02)
box((.8, 4.2, .28), (8.2, .2, .5), wd, .02)
for s, x0 in ((-1, -3.5), (1, 5.2)):
    V = [(x0+s*2.6*i/50, 3.9+.11*math.sin(i*1.15), z) for z in (H, 0) for i in range(51)]; mesh(V, [(i, i+1, 52+i, 51+i) for i in range(50)], cur, smooth=True)
# the desk
with into('DK'):
    box((1.05, 1.62, .18+.78), (2.3, .86, .07), wd, .03, seg=3); box((1.05, 1.36, .18+.38), (2.1, .10, .76), bl, .03, seg=3); box((1.05, 1.30, .18+.38), (1.9, .03, .50), mat('#4f66e0', .3, coat=.6), .03); box((1.05, 1.285, .18+.72), (2.1, .02, .03), emit('#ffcf7a', 3.4), 0); box((1.05, 1.285, .18+.05), (2.1, .02, .03), emit('#ffcf7a', 3.4), 0)
    cyl((1.05, 1.27, .18+.38), .19, .03, gold, rot=(1.57, 0, 0), bevel=.01); prism([(.13*math.cos(a+1.57)*(1 if k % 2 == 0 else .45), .13*math.sin(a+1.57)*(1 if k % 2 == 0 else .45)) for k, a in enumerate(np.arange(10)*math.pi/5)], .02, crm, (1.05, 1.255, .18+.38), (1.57, 0, 0), .004)
    lathe((.28, 1.55, .995), [(0, 0), (.05, 0), (.055, .11), (.047, .11), (.04, .02), (0, .02)], mat('#ff6b5a', .3, coat=.7)); cyl((1.78, 1.52, .995), .065, .02, dk, z0=True); cyl((1.78, 1.52, 1.01), .010, .17, gold, z0=True); cyl((1.78, 1.50, 1.25), .038, .16, metal('#d0d4e0', .3), bevel=.03); tube([(1.73, 1.5, 1.2), (1.78, 1.5, 1.155), (1.83, 1.5, 1.2)], .008, gold)
# guest sofa on the left
so = fabric('#f0a83a', '#d98a24'); box((-1.5, 2.3, .42), (1.7, .8, .26), so, .08, seg=4); cushion((-1.5, 2.25, .62), (1.5, .72, .20), so, puff=.15); cushion((-1.5, 2.66, .92), (1.6, .26, .62), so, (-.14, 0, 0), .2); [box((-1.5+s*.88, 2.3, .58), (.20, .84, .5), so, .08, seg=4) for s in (-1, 1)]; cushion((-1.95, 2.42, .9), (.4, .16, .4), fabric('#3f66d8'), (-.2, .1, .2), .45)
lathe((-.35, 2.9, .18), [(0, 0), (.16, 0), (.2, .32), (0, .3)], gold); bush((-.35, 2.9, .78), .32, 3, '#5fae5a', '#2a7a4a', leaf=.08, dens=600)
# studio cameras and lamps in front
def camrig(x, y, rz):
    with grab() as g:
        cyl((0, 0, .05), .32, .10, dk, bevel=.02); cyl((0, 0, .1), .06, 1.15, metal('#8f96b8', .3), z0=True); box((0, 0, 1.42), (.34, .62, .34), dk, .05, seg=3); cyl((0, .42, 1.42), .13, .26, dk, rot=(1.57, 0, 0), bevel=.02); cyl((0, .56, 1.42), .10, .02, mat('#5a78ff', .05, coat=1), rot=(1.57, 0, 0)); box((0, -.38, 1.50), (.30, .04, .22), emit('#8fb8ff', 1.2), .01); sph((.11, -.2, 1.63), .035, emit('#ff2f40', 12)); tube([(.2, -.3, 1.36), (.32, -.5, 1.24)], .018, dk); tube([(-.2, -.3, 1.36), (-.32, -.5, 1.24)], .018, dk)
    g.move((x, y, 0), rz)
with into('CAMS'): camrig(-1.35, -2.1, -.55); camrig(2.9, -2.0, .35)
for x in (-3.4, -1.2, 1.0, 3.2): cyl((x, .6, H-.05), .15, .3, dk, rot=(.5, 0, 0)); sph((x, .52, H-.2), .12, emit('#fff0d0', 14)); 
between((-5, .7, H+.05), (5, .7, H+.05), .035, metal('#8f96b8', .3))
for x, c in ((-2.6, '#ff8fd0'), (3.6, '#8fd0ff')): b_ = cone((x, 2.2, H+.1), (x*.55, 2.6, .2), c, .22, 4.4, 15, .07)
spot((-1.6, -2.6, 4.0), (1.05, 2.3, 1.2), '#fff0d8', 520, 34, .5, .25); spot((3.6, -2.2, 4.0), (1.0, 2.3, 1.2), '#ffd8c0', 300, 36, .5, .25); area((0, -3.5, 3.4), (.5, 2.5, 1), '#dfe4ff', 190, 6, 2, gloss=False); area((.4, 3.7, 3.9), (.4, 2.0, .5), '#a08fff', 130, 6, .5, gloss=False)
LOOK.update(exp=.92, sat=1.16, haze=(40, '#7a5fd0', .16, .6), bloom=.3, shadow=(.11, .07, .30))
L = dict(dir=[-.45, -.85], tint=[1.05, 1.0, .96], shade=[.68, .56, .86], rim=[.75, .70, 1.15], rim_side=1, ambient=.66)
mk = dict(host=(1.05, 2.28, .18), desk=(.95, 1.55, .995), side=(-.1, 2.0, .18))
def hid(*h):
    def f():
        for k in ('CAMS',):
            for o in bpy.data.collections[k].objects: o.hide_render = k in h
    return f
cam('wide', (.35, -4.6, 1.75), (.45, 2.4, 1.55), 28, None, None, {'fg': ['DK', 'CAMS']}, L, mk, 'the studio', hid())
cam('desk', (.80, -.55, 1.55), (1.02, 2.3, 1.42), 30, None, None, {'fg': ['DK']}, L, mk, 'host at the desk', hid('CAMS'))
cam('cu', (.95, .45, 1.62), (1.05, 2.4, 1.56), 34, .9, 1.9, None, L, mk, 'single', hid('CAMS', ))
cam('top', (.35, .62, 1.72), (.98, 1.62, .98), 34, None, None, None, L, mk, 'down on the desk', hid('CAMS'))
go('talk')
