import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# the loft in clear morning light, plus the entrance wall with the front door and the streaming desk
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pent.py')).read(); i = src.index("# light: low sun"); exec(src[:i])
wz = wood('#c98a4a', '#9a5e2c', 'z', coat=.4); wx = wood('#d79a58', '#a86c34', 'x', coat=.4); teal = mat('#2f8f8a', .45, '#287c78', ns=1, coat=.3); WL = mat('#f6d9b0', .8, '#eecb9c', ns=.8, world=True)
# entrance wall y=-5.3, door opening x -2.55..-1.55
with into('WAL'):
    box((-3.9, -5.4, 1.6), (2.7, .2, 3.3), WL, 0); box((1.85, -5.4, 1.6), (6.8, .2, 3.3), WL, 0); box((-2.05, -5.4, 2.75), (1.0, .2, 1.1), WL, 0); box((0, -5.28, .08), (10.4, .04, .16), wx, .01) if 0 else None
    box((-3.9, -5.28, .08), (2.6, .04, .16), wx, .01); box((1.85, -5.28, .08), (6.8, .04, .16), wx, .01)
    for x in (-2.64, -1.46): box((x, -5.27, 1.1), (.12, .14, 2.24), wx, .015)
    box((-2.05, -5.27, 2.24), (1.32, .14, .13), wx, .015)
    # hallway behind
    box((-2.05, -7.5, 1.4), (4.5, .1, 3), mat('#8fb8c8', .8, '#7fa8b8', ns=1, world=True), 0); box((-2.05, -6.5, -.04), (4.5, 2.2, .08), fabric('#c8503f', '#a83e34'), 0); sph((-2.05, -7.42, 1.9), .13, emit('#ffe2b0', 6), (1, .5, 1)); point((-2.05, -6.5, 2.3), '#ffdcae', 40, .2)
    # pictures, shelf, plant on the wall behind the desk
    for x, z, w, h, c1, c2 in ((.55, 1.95, .8, 1.0, '#ff8f6a', '#ffd25a'), (1.6, 2.05, .9, .7, '#5fb8c8', '#fff3e4'), (2.75, 1.9, .7, .95, '#8a6fd8', '#ffb0c0')): box((x, -5.27, z), (w, .05, h), gold, .01); box((x, -5.24, z), (w-.1, .04, h-.1), mat('#fff6ea', .7), 0); sph((x-.08, -5.21, z+.06), w*.26, mat(c1, .6), scale=(1, .05, 1)); sph((x+.12, -5.20, z-.12), w*.18, mat(c2, .6), scale=(1, .05, 1))
    box((3.9, -5.1, 1.5), (1.1, .34, .05), wx, .01); box((3.9, -5.1, 2.0), (1.1, .34, .05), wx, .01); [box((3.5+i*.1, -5.1, 1.5+.03+(.13+.02*(i % 3))), (.07, .2, .26+.04*(i % 3)), mat(c, .6), .006) for i, c in enumerate(('#ff6b5a', '#ffc93f', '#3fb8b0', '#4f7ff0', '#b07ae0', '#ff8fa8'))]; lathe((4.2, -5.1, 2.03), [(0, 0), (.09, 0), (.11, .14), (0, .13)], white); bush((4.2, -5.1, 2.3), .17, 2, '#5fae5a', '#2a7a4a', leaf=.06, dens=600)
    for i, c in enumerate(('#ffb52e', '#4f7ff0')): cyl((-3.5+i*.35, -5.22, 1.75), .02, .12, gold, rot=(1.57, 0, 0)); cushion((-3.5+i*.35, -5.14, 1.32), (.34, .14, .86), fabric(c), puff=.25, seed=i)
    box((-3.55, -5.0, .24), (1.1, .42, .46), wx, .03); cushion((-3.55, -5.0, .52), (1.08, .42, .12), fabric('#ee6f8f'), puff=.2)
def door(n, a):
    with into(n):
        with grab() as g: box((.5, 0, 1.08), (1.0, .07, 2.14), teal, .015); [box((.5, .04, z), (.68, .03, h), mat('#37a09a', .45, coat=.3), .02) for z, h in ((1.55, .78), (.62, .74))]; sph((.90, .09, 1.02), .05, gold); cyl((.90, .05, 1.02), .065, .02, gold, rot=(1.57, 0, 0)); sph((.90, -.09, 1.02), .05, gold)
        g.move((-2.55, -5.34, 0), a)
door('DSH', 0); door('DOP', 1.75)
# the streaming desk in front of the wall. she sits behind it at y=-3.95, looking to +y
with into('DSK'):
    box((1.6, -3.1, .74), (1.9, .75, .05), wx, .012); [box((1.6+s*.85, -3.1, .36), (.06, .66, .72), white, .01) for s in (-1, 1)]; box((1.6, -3.38, .5), (1.7, .03, .4), white, .01)
    box((2.25, -2.98, 1.06), (.66, .05, .42), dk, .02); box((2.25, -2.98, .86), (.08, .06, .2), dk, .01); cyl((2.25, -2.98, .775), .14, .02, dk)
    cyl((.95, -2.9, .775), .09, .02, dk); cyl((.95, -2.9, .78), .012, .48, dk, z0=True); tube([(.95+.24*math.cos(a), -2.9, 1.46+.24*math.sin(a)) for a in np.linspace(0, math.tau, 33)], .022, emit('#fff4e0', 5), cyclic=True); box((.95, -2.9, 1.44), (.10, .02, .20), dk, .012)
    lathe((1.45, -2.95, .765), [(0, 0), (.04, 0), (.045, .09), (.037, .09), (.03, .02), (0, .02)], mat('#ff6b5a', .3, coat=.7))
so2 = (-2.05, -5.0)
# light: a clear morning
sun((.50, .72, .48), '#ffe2b8', 4.6, 1.2); area((0, 4.7, 2.4), (0, 0, .8), '#dfeaff', 230, 8, 2.4, gloss=False); area((0, 2.2, 3.0), (0, -5, 1.0), '#fff0dc', 150, 6, 2., gloss=False); area((0, -2.8, 2.9), (0, 3, .8), '#ffeede', 130, 5, 2., gloss=False); area((-1, -2.0, 3.1), (-1, -4.6, 0), '#ffe6c8', 80, 5, 2, gloss=False)
sky([(0, '#fff2dc'), (.16, '#cfeafc'), (.5, '#7fc0f4'), (1, '#4f9ae8')], 1.15, 1.3, clouds=('#ffffff', '#dfeafa', .42, 1.2))
LOOK.update(exp=.90, sat=1.15, haze=(190, '#dff0ff', .5, .9), shadow=(.16, .10, .26), bloom=.18)
L = dict(dir=[.40, -.88], tint=[1.03, 1.0, .96], shade=[.78, .70, .90], rim=[1, .95, .8], rim_side=1, ambient=.74); L2 = dict(L, dir=[-.2, -.95], rim_side=-1)
mk = dict(seatL=(-1.55, 2.72, .46), seatR=(-.3, 2.72, .46), stand=(1.2, 2.3, 0), door=(-2.05, -4.5, 0), seatD=(1.6, -3.95, .5))
def pre(door_, *h):
    def f():
        for k in ('WAL', 'DSH', 'DOP', 'DSK', 'SET'):
            for o in bpy.data.collections[k].objects: o.hide_render = k in h or k == ('DOP' if door_ == 0 else 'DSH')
    return f
cam('mid', (-.25, -.15, 1.35), (-.75, 3.4, 1.05), 30, None, None, None, L, mk, 'sofa in the morning', pre(0, 'WAL', 'DSH', 'DSK'))
cam('cu', (-.9, .9, 1.3), (-1.0, 3.3, 1.22), 34, .9, 1.9, None, L, mk, 'single', pre(0, 'WAL', 'DSH', 'DSK'))
cam('door', (-1.45, -.9, 1.45), (-1.9, -5.3, 1.16), 30, None, None, None, L2, mk, 'front door open', pre(1, 'DSK'))
cam('doors', (-1.45, -.9, 1.45), (-1.9, -5.3, 1.16), 30, None, None, None, L2, mk, 'front door shut', pre(0, 'DSK'))
cam('dwide', (-.3, .7, 1.55), (-.1, -4.6, 1.12), 27, None, None, {'fg': ['DSK']}, L2, mk, 'desk and door', pre(0))
cam('dwido', (-.3, .7, 1.55), (-.1, -4.6, 1.12), 27, None, None, {'fg': ['DSK']}, L2, mk, 'desk and open door', pre(1))
cam('dcu', (1.5, -2.2, 1.38), (1.6, -4.6, 1.28), 34, .9, 1.9, None, L2, mk, 'single at the desk', pre(0, 'DSK'))
go('pentd')
