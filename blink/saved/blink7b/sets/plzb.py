import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# the same plaza with the courthouse across the street (golden tip on the roof), and new camera places
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'plaza.py')).read(); i = src.index("def hid(*h)")
s0 = src[:i].replace("enumerate((-20, -10, 0, 10, 20))", "enumerate((-29, -17.5, 17.5, 29))")
exec(s0)
TX_, TY_, TZ_ = 0, -33, 18.1
st = mat('#fff3df', .6, '#ecd9bf', ns=.6, world=True); st2 = mat('#f0dcc0', .6); cop = mat('#5fc0ae', .4, '#48a392', ns=.8, coat=.4); gld = mat('#ffc531', .16, metal=1, bump=0); gw = mat('#5f9fd0', .1, coat=1)
with into('CRT'):
    with grab() as g:
        box((0, 0, 3.6), (17, 9, 6.0), st, .06); [box((0, -6.0+.34*k, .11+.2*k), (13-.5*k, 2.6, .2), st2, .02) for k in range(5)]
        box((0, -5.0, 6.45), (13.2, 2.6, .9), st, .04); box((0, -5.05, 6.98), (13.7, 2.9, .2), gld, .03)
        prism([(-6.9, 0), (6.9, 0), (0, 2.5)], 2.5, st, (0, -3.75, 7.08), (1.57, 0, 0), .05); prism([(-5.3, .28), (5.3, .28), (0, 2.1)], .1, mat('#8fb8e0', .6), (0, -6.25, 7.08), (1.57, 0, 0), .02)
        cyl((0, -6.4, 7.95), .62, .12, gld, rot=(1.57, 0, 0), bevel=.03)
        for k in range(6):
            x = -5.5+k*2.2; cyl((x, -5.7, 1.1), .46, 4.7, st, z0=True, r2=.40, n=40); cyl((x, -5.7, 5.8), .62, .22, gld, z0=True, bevel=.04); box((x, -5.7, 1.05), (1.2, 1.2, .2), st2, .03)
        for x in (-4.4, 0, 4.4): box((x, -4.5, 2.7), (1.5, .1, 3.2), wood('#9a5a2c', '#6e3a1c', 'z'), .02); box((x, -4.56, 2.7), (.05, .05, 3.1), gld, 0)
        for x in (-7.4, 7.4): box((x, -4.52, 3.2), (1.1, .1, 2.6), gw, .02)
        box((0, 0, 6.85), (17.5, 9.5, .5), st2, .06); box((0, 0, 8.0), (7.4, 7.4, 2.0), st, .06); box((0, 0, 9.1), (7.9, 7.9, .28), gld, .04)
        cyl((0, 0, 9.2), 3.1, 2.3, st, z0=True, n=48); [cyl((3.2*math.cos(a), 3.2*math.sin(a), 9.2), .22, 2.2, st2, z0=True) for a in np.linspace(0, math.tau, 17)[:-1]]; [box((3.08*math.cos(a), 3.08*math.sin(a), 10.3), (.1, .55, 1.3), gw, .02, rot=(0, 0, a)) for a in np.linspace(0, math.tau, 17)[:-1]+.196]
        cyl((0, 0, 11.4), 3.55, .3, gld, z0=True, n=48, bevel=.04)
        lathe((0, 0, 11.7), [(3.25*math.cos(a), 3.1*math.sin(a)) for a in np.linspace(0, 1.40, 20)]+[(0, 3.1)], cop, n=48, sharp=60); [tube([(3.28*math.cos(a)*math.cos(b), 3.28*math.cos(a)*math.sin(b), 11.7+3.12*math.sin(a)) for a in np.linspace(0, 1.40, 12)], .06, gld) for b in np.linspace(0, math.tau, 13)[:-1]]
        cyl((0, 0, 14.7), .72, .9, st, z0=True); [box((.70*math.cos(a), .70*math.sin(a), 15.15), (.06, .22, .6), gw, .01, rot=(0, 0, a)) for a in np.linspace(0, math.tau, 9)[:-1]]; cyl((0, 0, 15.6), .9, .14, gld, z0=True, bevel=.03)
        lathe((0, 0, 15.74), [(.78, 0), (.70, .25), (.42, .52), (.16, .74), (.10, .95), (.22, 1.05), (.25, 1.18), (.16, 1.32), (.07, 1.42), (.05, 1.7), (.0, 2.36)], gld, n=40, sharp=70)
        for s in (-1, 1): bush((s*7.6, -7.2, .5), .9, 4+s, '#8fc045', '#4f9a3a', dens=90)
    g.move((0, -33, 0), math.pi)
mk = dict(you=(0, 10.3, 1.0), nad=(-1.5, 10.5, 1.0), host=(1.75, 10.1, 1.0), kid=(1.3, 6.9, 0), tip=(0, -33, 18.1))
def hid(*h):
    def f():
        for k in ('STG', 'SCR', 'VANS', 'VCU', 'BAR', 'CRT'):
            for o in bpy.data.collections[k].objects: o.hide_render = k in h
    return f
LR = dict(L, dir=[.5, -.85], rim_side=1); AIR = dict(haze=(120, '#ffe9cc', .20, .85))
cam('ots', (.95, 12.75, 2.75), (.1, -33, 6.2), 30, None, None, None, LR, mk, 'behind you over the crowd to the courthouse', hid('VCU', 'SCR', 'BAR'), AIR)
cam('crt', (0, 6, 2.8), (0, -33, 11.0), 56, None, None, None, LR, mk, 'the courthouse', hid('VCU', 'SCR', 'STG', 'BAR'), AIR)
cam('tip', (-2.5, 4, 3.4), (0, -33, 16.9), 290, None, None, None, LR, mk, 'the golden tip', hid('VCU', 'SCR', 'STG', 'BAR'), dict(haze=(200, '#ffe9cc', .1, .85)))
cam('kid', (1.0, 11.0, 2.0), (1.35, 6.8, .98), 30, None, None, {'fg': ['BAR']}, LR, mk, 'front row behind the barrier', hid('VCU', 'SCR', 'STG'))
cam('ncu', (-2.3, 8.3, 2.35), (-2.25, 11, 2.25), 36, .8, 1.9, None, L, mk, 'Nadia single', hid('VCU', 'BAR'))
cam('hcu', (2.55, 8.2, 2.35), (2.45, 11, 2.28), 36, .8, 1.9, None, L, mk, 'host single', hid('VCU', 'BAR'))
cam('side', (-2.6, 9.25, 2.3), (.2, 10.45, 2.28), 32, .9, 2.8, None, dict(L, dir=[-.3, -.9]), mk, 'profile of you', hid('VCU', 'BAR'))
cam('duo', (.55, 7.6, 2.2), (.75, 11, 2.0), 32, None, None, None, L, mk, 'you and the host', hid('VCU', 'BAR'))
go('plzb')
