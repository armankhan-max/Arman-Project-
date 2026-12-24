import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_a import *; from lib_a import _stack
T = f'{W}/build/la/'
reset(); X0, X1, YB, H = -2.7, 2.9, 3.3, 2.7
world('#3a4a90', .22)
slab(X0, X1, -3, YB, 0, tiles('#6f93a4', '#7fa3b0', .45, grout='#4a6474', gw=.004, rough=.16, var=.1, wear=.35, bump=.15))
wl = plaster('#7fa8b4', '#6f9aaa', dirt=.3, bump=.15); lo = paint('#3f7f8e', .5, var=.08, bump=.08, scuff=.12)
WX, WW, WZ, WH = .55, 1.75, .95, 1.35
wall_hole(X0, X1, H, [(WX, WW, WZ, WH)], wl, YB)
with At(X0, 0, 0, rz=pi/2): wall_hole(-3, YB, H, [], wl, 0)
with At(X1, 0, 0, rz=-pi/2): wall_hole(-YB, 3, H, [], wl, 0)
slab(X0, X1, -3, YB, H+.05, tiles('#a8c0c8', '#b4cad0', .6, grout='#6a8490', gw=.012, rough=.8, wear=.1))
for a, b in ((X0, WX-WW/2-.05), (WX-WW/2-.05, WX+WW/2+.05), (WX+WW/2+.05, X1)): box(b-a, .02, .86 if a != WX-WW/2-.05 else .82, lo, (a+b)/2, YB-.01, 0, .0)
box(X1-X0, .05, .09, wood('#8a5a34', '#b98452', 'x', coat=.3), (X0+X1)/2, YB-.03, .84, .02); skirting(X0, X1, paint('#2f5a68', .5), YB-.01)
for s, xx in ((-1, X0), (1, X1)):
    with At(xx, 0, 0, rz=-s*pi/2): box(7, .02, .86, lo, 0, -.01, 0, 0); box(7, .05, .09, wood('#8a5a34', '#b98452', 'x', coat=.3), 0, -.03, .84, .02); skirting(-3.4, 3.4, paint('#2f5a68', .5), -.01)
# window + blinds + curtain
fr = paint('#c9d8dc', .4, scuff=.1)
with At(WX, YB):
    window(WW, WH, T+'city_night.png', WZ, em=1.9, panes=(3, 1), fr=fr, vscale=1.5)
    for i in range(7): box(WW-.02, .035, .004, paint('#dfe8ea', .5), 0, .02, WZ+WH-.05-i*.045, .001, (.5, 0, 0))
    for s in (-1, 1): curtain(.42, 1.9, fabric('#5f7fb0', '#7f9cc8', stripes=.07, sw=.4), s*(WW/2+.2), -.12, .55, folds=6, seed=s*2)
    cyl(.014, 2.75, chrome(), -1.375, -.12, 2.44, rot=(0, pi/2, 0))
    with At(-.55, -.07, WZ-.05): plant(.3, '#d9a53a', 11, 4, r=.07, wide=.1)
    with At(.5, -.06, WZ-.05): lathe([(0, 0), (.045, 0), (.05, .1), (.035, .14), (.04, .15), (.03, .15), (0, .02)], glass('#cfe8ff', .15)); [(tube([(.5, -.06, WZ), (.5+.06*math.cos(a), -.06+.04*math.sin(a), WZ+.2), (.5+.11*math.cos(a), -.06+.07*math.sin(a), WZ+.27)], .003, paint('#4f8a5a')), sph(.032, paint(c, .6, vs=20), .5+.11*math.cos(a), -.06+.07*math.sin(a), WZ+.28, (1, 1, .75))) for a, c in ((.3, '#f0c04a'), (1.7, '#e86a4a'), (2.9, '#f4ead6'), (4.2, '#f0c04a'), (5.3, '#e86a8a'))]
# headwall panel behind the bed's head (left wall side, on back wall at left)
hw = wood('#7a4e2c', '#b07a4a', 'x', coat=.2)
with At(-1.72, YB):
    box(1.55, .05, 1.0, hw, 0, -.03, .95, .012); box(1.5, .07, .12, fr, 0, -.07, 1.42, .015)
    for i, c in enumerate(('#3fa06a', '#e0b040', '#c9d8dc', '#c9d8dc', '#d9583a')): cyl(.024, .03, paint(c, .4), -.55+i*.16, -.105, 1.48, rot=RT)
    tube([(-.39, -.12, 1.47), (-.3, -.22, 1.2), (-.1, -.3, 1.02)], .008, paint('#8fd0c0', .4))
    box(1.3, .1, .07, fr, 0, -.09, 2.02, .02); box(1.2, .06, .01, emit('#bfd8ff', 1.2, 2.2), 0, -.1, 2.012, 0)
light('AREA', (-1.72, YB-.2, 1.98), 5, '#a8c4ff', 1.2, (-1.72, 2.6, 0), sy=.1)
# monitor on wall arm
with At(-.62, YB-.35, 1.72, rz=.0):
    box(.05, .3, .05, fr, 0, .2, .1, .01); box(.5, .09, .37, paint('#d9e2e2', .4), 0, 0, 0, .025, seg=3); box(.44, .01, .29, black(), 0, -.045, .05, .008); pic(.42, .27, image(T+'monitor.png', 2.6), 0, -.052, .195)
    for i in range(5): box(.03, .01, .015, paint(['#3fa06a', '#8aa0a8', '#8aa0a8', '#e0b040', '#d9583a'][i], .4), -.12+i*.06, -.048, .016, .003)
light('AREA', (-.62, YB-.46, 1.9), 2.6, '#7fffc8', .3, (-.7, 1.6, 1.0))
# IV stand
with At(.14, 2.95):
    cyl(.009, 2.0, chrome(), 0, 0, .06); [tube([(0, 0, .1), (.22*math.cos(a), .22*math.sin(a), .04)], .01, chrome(), False) for a in np.linspace(0, 2*pi, 5, False)]; [sph(.022, black(), .22*math.cos(a), .22*math.sin(a), .024) for a in np.linspace(0, 2*pi, 5, False)]
    tube([(-.13, 0, 2.05), (0, 0, 2.02), (.13, 0, 2.05)], .006, chrome()); soft(.12, .035, .2, glass('#cfe8f4', .25), -.12, 0, 1.8, r=.7); soft(.11, .035, .17, glass('#f4e0b0', .25), .12, 0, 1.83, r=.7)
    box(.12, .1, .2, fr, 0, -.05, 1.2, .015); box(.08, .01, .06, emit('#6fd4ff', 2.), 0, -.105, 1.31, .003); tube([(-.12, 0, 1.8), (-.14, -.05, 1.5), (-.05, -.06, 1.4)], .004, glass('#ddf4ff', .4)); tube([(-.03, -.06, 1.2), (-.15, -.2, .95), (-.4, -.5, .93)], .004, paint('#cfe0e8', .3))
# ---- BED : head at left, sitter faces right.  centre line y=BY
BY = 1.95; bw = .92; bx0, bx1 = -1.75, .42; mz = .56        # mattress underside .56, top .72
wht = paint('#dfe6ea', .35, coat=.3, var=.05); mat_sheet = fabric('#cfdcec', weave=500, bump=.2, sheen=.4); pl = fabric('#eef2f6', weave=500, bump=.15, sheen=.5)
hinge = -1.02; ang = math.radians(56)
def back(d, h):   # point along the raised back: d along it, h normal offset
    return (hinge-d*math.cos(ang)+h*math.sin(ang), d*math.sin(ang)+h*math.cos(ang)+.60)
box(bx1-bx0, bw-.1, .07, wht, (bx0+bx1)/2, BY, .36, .02); box(.5, .5, .18, paint('#5a7f90', .4), -.65, BY, .18, .03)
for x in (bx0+.18, bx1-.18):
    for y in (-.36, .36): cyl(.02, .3, chrome(), x, BY+y, .1); torus(.045, .02, black(), x, BY+y, .065, RT)
box(1.42, bw, .15, mat_sheet, (hinge+bx1)/2-.0, BY, .57, .05, seg=4); box(1.42, bw+.02, .05, wht, (hinge+bx1)/2, BY, .5, .015)
c_ = back(.44, 0); box(.92, bw, .15, mat_sheet, c_[0], BY, c_[2-1], .05, (0, ang, 0), seg=4, c=True); c_ = back(.44, -.1); box(.92, bw+.02, .05, wht, c_[0], BY, c_[1], .015, (0, ang, 0), c=True)
c_ = back(.60, .15); soft(.46, .74, .18, pl, c_[0]-.06, BY, c_[1]-.09, (0, ang, 0), r=.75, puff=.03, wr=.012, n=16) 
# head / foot boards
hb = wood('#8a5a34', '#c08a54', 'z', coat=.3)
box(.05, bw+.06, .95, hb, -1.86, BY, .35, .02, seg=3); box(.045, bw+.06, .42, hb, bx1+.04, BY, .36, .02, seg=3); tube([(bx1+.04, BY-.48, .8), (bx1+.04, BY-.48, .93), (bx1+.04, BY+.48, .93), (bx1+.04, BY+.48, .8)], .016, chrome(), False)
# far rail
def rail(y, x0, x1, z0=.62, z1=.93):
    for z in (z0, (z0+z1)/2, z1): tube([(x0, y, z), (x1, y, z)], .012 if z < z1 else .017, chrome(), False)
    for x in (x0, x0+.05, x1): tube([(x, y, .45), (x, y, z1)], .013, chrome(), False)
rail(BY+.5, -1.0, -.15)
# blanket FG : lies over the legs, x from -.80 to foot
bl = fabric('#5f9fc0', '#7fb8d0', stripes=.0, weave=160, bump=.6, sheen=.6); bl2 = fabric('#eaf0f4', weave=300, bump=.2, sheen=.4)
def legs(u, v, off=0.):
    x = -.80+u*1.22; t = (v-.5)*2; s = abs(t); half = .50
    ridge = math.exp(-((t+.30)/.24)**2)+math.exp(-((t-.30)/.24)**2)
    knee = .13*math.exp(-((x+.22)/.26)**2)+.10*max(0, min(1, (.36-x)/.3))*max(0, min(1, (x+.95)/.2)) + .09*math.exp(-((x-.30)/.07)**2)
    if s < .72: y = t/.72*half; z = .735+knee*ridge+.02
    else: q = (s-.72)/.28; y = math.copysign(half+.035*math.sin(q*1.5), t); z = .735-q*.30
    f = .018*nz(x*6, y*7, 3)+.012*nz(x*14, y*10, 9)+.022*abs(nz(x*3+t*2, y*4, 5))
    if s >= .72: y += math.copysign(.022*math.sin(x*19+2*nz(x*3, 0, 1)), t)*q*1.; z -= .03*nz(x*4, 7, 2)*q
    else: z += f
    return (x, BY+y+(f*.8 if s >= .72 else 0), z+off)
with Tag('FG'):
    sheet(lambda u, v: legs(u, v), 90, 80, bl, .012, sub=1)
    sheet(lambda u, v: legs(-.035+u*.16, v, .014+.006*math.sin(u*3.1)), 16, 80, bl2, .016, sub=1)
    rail(BY-.55, -.98, -.62) if 0 else None
# ---- bedside table + warm lamp, chair, side stuff
with At(-.66, 2.86):
    box(.5, .44, .62, hw, 0, 0, .06, .015); [box(.44, .02, .24, hw, 0, -.225, z, .01) for z in (.1, .38)]; [cyl(.012, .1, chrome(), -.05, -.255, z+.17, rot=(0, pi/2, 0)) for z in (.1, .38)]
    with At(-.08, .04, .68): tablelamp('#d9704a', '#ffce8c', .34, .155, on=34, s=2.2, col='#ffb060')
    with At(.13, -.1, .68): lathe([(0, 0), (.03, 0), (.034, .1), (.031, .1), (.027, .006), (0, .006)], glass('#ddf4ff', .3)); 
    with At(.16, .08, .68): [(sph(.034, paint(c, .35, coat=.3), x, y, z)) for x, y, z, c in ((-.0, 0, .034, '#e08a2a'), (.06, .02, .034, '#d9402e'), (.03, -.0, .085, '#e8b03a'))]
    with At(.02, -.16, .68): torus(.016, .0025, brass(), -.02, 0, .012, (1.3, 0, .2)); torus(.016, .0025, brass(), .022, 0, .012, (1.3, 0, -.1)); 
with At(-2.32, YB, 1.72): pass
# right side: curtain divider, armoire/door, visitor chair (FG2), second chair, rolling table
tube([(1.55, 3.25, 2.42), (1.9, 2.3, 2.42), (2.8, 2.1, 2.42)], .014, chrome())
sheet(lambda u, v: (1.62+u*1.2+.0*v, 2.55+.028*math.sin(u*62)-.28*u, .3+v*2.1), 110, 8, fabric('#7fb0a8', '#94c2b8', stripes=.16, sw=.3, plane='xz'), .004)
with At(X1, .75, 0, rz=-pi/2): door(.95, 2.08, '#b98452', mat=wood('#8a5a34', '#c08a54', 'z', coat=.3), frame_c='#c9d8dc', glass_top=emit('#ffdca0', 1.0, 1.4))
light('AREA', (X1-.15, .75, 1.6), 10, '#ffce8c', .5, (0, 1.2, .5))
with At(X0, 1.35, 1.65, rz=pi/2): frame(.5, .7, image(T+'po_heart.png'), paint('#c9d8dc', .4))
with At(1.62, YB, 1.72): pass
def vchair():
    m = fabric('#d98a4a', weave=200, bump=.4); w = wood('#7a4e2c', '#b07a4a', 'z')
    soft(.5, .5, .13, m, 0, 0, .36, r=.6, puff=.01); box(.5, .48, .04, w, 0, 0, .33, .01); soft(.48, .13, .5, m, 0, .27, .46, (-.16, 0, 0), r=.7, puff=.0)
    for s in (-1, 1): box(.045, .045, .62, w, s*.27, -.2, 0, .01); box(.045, .045, .85, w, s*.27, .27, 0, .01, (-.08, 0, 0)); box(.05, .54, .035, w, s*.27, .02, .6, .012)
CX, CY = 1.02, 1.45
with Tag('FG2'):
    with At(CX, CY, 0, rz=-pi/2-.22): vchair()
with At(-2.25, .5, rz=.9): vchair()
with At(-2.3, 2.75): plant(1.0, '#d9704a', 18, 2, r=.17, wide=.26)
# rolling tray table behind bed foot
with At(1.05, 2.55): box(.62, .36, .025, wht, 0, 0, .86, .01); cyl(.02, .8, chrome(), .24, .1, .07); box(.5, .05, .04, chrome(), .0, .1, .06, .01); [torus(.03, .014, black(), x, .1, .04, RT) for x in (-.22, .22)]; [None for _ in (0,)]
with At(1.0, 2.55, .885): lathe([(0, 0), (.09, 0), (.1, .02), (0, .01)], paint('#dfe6ea', .3)); lathe([(0, 0), (.035, 0), (.04, .07), (.0, .07)], paint('#f0b84a', .3, coat=.5), -.0, 0, .01); lathe([(0, 0), (.04, 0), (.055, .13), (.0, .13)], paint('#5fa8c0', .3), .2, .02, 0)
# ---- lights
light('AREA', (WX, YB-.25, 1.7), 34, '#6f8cff', 1.6, (-.3, .8, .3), sy=1.2)            # moon/city
light('AREA', (-.2, 1.2, 2.66), 14, '#8fb0ff', 2.6, (-.2, 1.4, 0), sy=1.8, spec=.3)
light('AREA', (.6, -2.6, 2.1), 34, '#7f92f0', 3., (-.2, 2.4, .7), sy=1.8, spec=.25)
light('SPOT', (-.75, 2.8, 1.5), 40, '#ffb060', .2, (-.9, 1.6, .6), 110, 1.)
lt = dict(dir=[.2, -.8], tint=[.80, .86, 1.04], shade=[.42, .46, .78], rim=[1.0, .74, .42], rim_side=1, ambient=.42)
pz = .74
mk = dict(pop_seat=(-.98, BY, pz), you_seat_front=(CX-.02, CY, .50), you_stand_front=(.75, 1.05, 0), doctor=(1.75, 1.7, 0), nurse_behind=(.55, 2.75, 0))
layer = 'Order: bg, POP (sits at pop_seat facing right, back on the raised pillow, legs along +x), _fg = blanket over his legs, _fg2 = visitor chair (faces left), then YOU at you_seat_front.'
cam('wide', (.25, -1.95, 1.5), (-.02, 2.2, 1.08), 27, fg=('FG',), fg2=('FG2',), light=lt, marks=mk, notes=layer)
cam('bed', (-.22, -.95, 1.28), (-.18, 2., 1.04), 29.5, fg=('FG',), fg2=('FG2',), light=lt, marks={k: mk[k] for k in ('pop_seat', 'you_seat_front', 'nurse_behind')}, notes=layer)
cam('cu_pop', (.42, .75, 1.32), (-1.02, 2.02, 1.24), 45, .5, 1.95, nocam=('FG', 'FG2'), light=dict(lt, dir=[-.5, -.7], tint=[.88, .88, .98]), marks=dict(pop_seat=(-.98, BY, pz)), notes='Pop against the pillow, 3/4 from the foot side; blurred.')
cam('cu_you', (-.55, .55, 1.2), (CX, CY, 1.16), 45, .5, 1.75, nocam=('FG', 'FG2'), light=dict(lt, dir=[-.7, -.5], tint=[.84, .86, 1.02]), marks=dict(you_seat=(CX, CY, .50)), notes='YOU in the visitor chair, seen from the head side of the bed; blurred divider curtain and lit door.')
def quad(P): return [[float(v) for v in proj(P, p)] for p in ((-.62, BY+.18, .86), (-.1, BY+.18, .92), (-.1, BY-.2, .92), (-.62, BY-.2, .86))]
cam('hands', (-.42, .98, 1.72), (-.36, 1.93, .80), 42, 2.8, 1.25, light=dict(lt, dir=[-.7, -.6], tint=[.9, .9, .98]), marks=dict(hands_spot=(-.36, 1.9, .88), pop_side_spot=(-.85, 1.95, .8), you_side_spot=(.1, 1.45, .8)), notes='down on the blanket (blanket is in the bg, no fg); Pop is to the left, visitor lower right.')
if __name__ == '__main__': main('hosp', exposure=.7)
