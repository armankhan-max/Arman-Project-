import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_a import *; from lib_a import _stack
T = f'{W}/build/la/'
reset(); OPT.add('day'); X, YB, H = 2.25, 3.4, 2.5
world('#54508a', .30)
slab(-X, X, -3, YB, 0, tiles('#f2dfb8', '#b9573a', .3, checker=True, grout='#5a3f34', gw=.005, rough=.22, var=.10, wear=.3))
wp = wallpaper('#4f8a8c', '#5b9896', .08, 'xz', '#f0dcae')
wall_hole(-X, X, H, [(-.35, 1.0, 1.16, .95)], wp, YB)
with At(-X, 0, 0, rz=pi/2): wall_hole(-3, YB, H, [], wp, 0)
with At(X, 0, 0, rz=-pi/2): wall_hole(-YB, 3, H, [], wp, 0)
slab(-X, X, -3, YB, H+.05, plaster('#efe0c2', dirt=0))
tr = paint('#f3e6c8', .45, scuff=.25)
for a in ((-X, X, 0, YB, 0),): box(2*X, .05, .07, tr, 0, YB-.02, H-.07, .015); skirting(-X, X, tr, YB)
for s in (-1, 1):
    with At(s*X, 0, 0, rz=-s*pi/2): box(7, .05, .07, tr, -s*0, -.02, H-.07, .015); skirting(-3.4, 3.4, tr, 0)
# window
with At(-.35, YB):
    window(1.0, .95, [(T+'city_night.png', 1.5, 'night'), (T+'morning.png', 2.2, 'day')], 1.16, panes=(2, 2), vscale=1.6, fr=tr)
    for s in (-1, 1): curtain(.24, 1.12, fabric('#f3dcc0', '#d9583a', stripes=.09, sw=.3), s*.52, -.1, 1.08, folds=4, seed=s)
    curtain(1.25, .24, fabric('#f3dcc0', '#d9583a', stripes=.09, sw=.3), 0, -.115, 2.02, folds=11, amp=.02); cyl(.012, 1.4, brass(), -.7, -.1, 2.25, rot=(0, pi/2, 0))
    with At(-.36, -.1, 1.13): plant(.17, '#e0b040', 9, 3, r=.055, wide=.07)
    with At(.33, -.09, 1.13): plant(.13, '#c4693a', 9, 6, r=.05, wide=.05, leaf='#6a9a4a')
    with At(.02, -.09, 1.13): alarm_clock('#b8402e', .045, (10, 20))
# cabinets
cb = paint('#d9704a', .38, scuff=.22, var=.1, coat=.2); ct = wood('#8a5526', '#c98d4c', 'x', coat=.3); wh = paint('#f4ead6', .22, coat=.7, var=.05, bump=.02)
with At(0, YB):
    cabinet(1.98, .84, .56, cb, -.37, .06, 4, 2, ct); box(1.98, .5, .06, black(), -.37, -.27, 0, .002)
    # sink + tap
    box(.62, .40, .012, chrome(), -.35, -.3, .94, .005); box(.52, .32, .02, iron(), -.35, -.31, .945, .03); tube([(-.35, -.1, .94), (-.35, -.1, 1.16), (-.35, -.2, 1.2), (-.35, -.27, 1.13)], .013, chrome()); [sph(.018, chrome(), -.35+s*.09, -.1, .97) for s in (-1, 1)]
    # backsplash
    tl = tiles('#f6ead0', '#e6d2ac', .1, grout='#a08a72', gw=.003, plane='xz', rough=.15, wear=.2); box(3.2, .015, .52, tl, .14, -.008, .94, 0) if 0 else None
    for x0, x1, zz, hh in ((-1.38, 1.45, .94, .15), (-1.38, -.93, 1.09, .47), (.23, 1.45, 1.09, .47)): box(x1-x0, .014, hh, tl, (x0+x1)/2, -.007, zz, 0)
    # upper cabinets
    cabinet(.6, .7, .32, cb, -1.2, 1.6, 2); cabinet(.42, .7, .32, cb, .43, 1.6, 1); box(.42, .32, .01, cb, .43, -.16, 1.59)
    light('AREA', (.45, -.2, 1.57), 3.2, '#ffb765', .3, (.45, -.25, 0), sy=.1, tag='night')
    # stove
    with At(1.02, 0):
        box(.68, .62, .86, wh, 0, -.32, .05, .02, seg=3); box(.7, .64, .03, black(), 0, -.32, .91, .008); box(.7, .05, .16, wh, 0, -.03, .94, .015)
        box(.58, .03, .5, wh, 0, -.64, .2, .015); box(.4, .012, .24, emit('#e0782a', .5, .35), 0, -.655, .32, .02); ringframe(.45, .29, .04, .37, .21, .03, .012, chrome(), 0, -.667, .44); cyl(.012, .5, chrome(), -.25, -.69, .64, rot=(0, pi/2, 0))
        for i in range(5): cyl(.024, .03, black() if i != 2 else chrome(), -.26+i*.13, -.63, .82, rot=RT)
        for x, y in ((-.17, -.17), (.17, -.17), (-.17, -.46), (.17, -.46)): torus(.075, .008, iron(), x, y, .955); [box(.2, .012, .012, iron(), x, y, .955, .002, (0, 0, a)) for a in (0, pi/2)]
        for i in range(10): a = i*pi/5; sph(.008, emit('#5a9aff', 7), .17+.06*math.cos(a), -.46+.06*math.sin(a), .963, (1, 1, 1.5))
        with At(.17, -.46, .97): pot('#d9a02a' if 0 else '#2f6f9a', .13, .17)
        with At(-.17, -.2, .97): kettle('#e0b040')
        # hood
        prism([(-.36, 0), (.36, 0), (.36, .06), (.16, .3), (-.16, .3), (-.36, .06)], .44, wh, 0, -.45, 1.66, bev=.012); box(.3, .28, .6, wh, 0, -.15, 1.95, .01); box(.74, .46, .025, brass(), 0, -.225, 1.655, .005)
        light('AREA', (0, -.3, 1.64), 4., '#ffb765', .3, (0, -.35, 0), sy=.2, tag='night')
    # counter things
    with At(-1.16, -.27, .945, rz=.2): radio_a(.3, .19, '#3f7f86', True)
    with At(-.82, -.16, .945): [(cyl(.05-.006*i, .12-.02*i, paint(c, .3, coat=.5, var=.05), x, 0, 0), cyl(.052-.006*i, .015, pine(), x, 0, .12-.02*i)) for i, (x, c) in enumerate(((-.05, '#e8dcc0'), (.05, '#e8dcc0')))]
    with At(.18, -.33, .945):
        for i in range(6): tube([(-.1+i*.04, -.12, .01), (-.1+i*.04, -.12, .09)], .003, chrome(), False); tube([(-.1+i*.04, .12, .01), (-.1+i*.04, .12, .09)], .003, chrome(), False)
        for s in (-1, 1): tube([(-.12, s*.12, .05), (.12, s*.12, .05)], .004, chrome(), False)
        for i, c in enumerate(('#f0e8d8', '#7ab0b0', '#f0e8d8')): cyl(.095, .01, paint(c, .2, coat=.6), -.08+i*.045, 0, .11, rot=(0, pi/2-.15, 0))
    with At(.48, -.2, .945, rz=-.15): toaster('#e0c070', .27)
    for i, c in enumerate(('#d9352e', '#3f8a5a', '#e0a030', '#f0e8d8')): cyl(.022, .07, paint(c, .3, coat=.4), .30+i*.055, -.08, .945); cyl(.016, .015, chrome(), .30+i*.055, -.08, 1.015)
    tube([(-.6, -.61, .8), (-.35, -.62, .8), (-.1, -.61, .8)], .008, chrome()); sheet(lambda u, v: (-.5+u*.2, -.632-.008*math.sin(u*14), .8-.34*v), 20, 4, fabric('#f4ead6', '#3f7f86', stripes=.05, sw=.3, plane='xz'), .003)
# fridge
with At(-1.82, YB-.36):
    fm = paint('#cfe0c8', .22, coat=.8, var=.05, bump=.015); box(.74, .64, 1.62, fm, 0, 0, .06, .07, seg=5); box(.76, .1, .46, fm, 0, -.34, 1.2, .05, seg=5); box(.76, .1, 1.08, fm, 0, -.34, .09, .05, seg=5)
    for z in (1.27, .85): box(.03, .04, .2, chrome(), .29, -.41, z, .012)
    with At(-.12, -.395, .8): pic(.24, .19, image(T+'art_meadow.png'), 0, 0, 0, (0, .06, 0)); sph(.016, paint('#d9352e', .3), 0, -.005, .085)
    with At(-.14, -.395, 1.45): pic(.15, .19, image(T+'ph_kid.png'), 0, 0, 0, (0, -.05, 0)); sph(.014, paint('#2f7fa0', .3), 0, -.005, .085)
    for x, z, c in ((.08, .98, '#e0a030'), (.1, .6, '#3f8a5a'), (.05, 1.5, '#d9583a')): sph(.017, paint(c, .3), x, -.392, z)
    with At(-.1, 0, 1.68): carton(.4, .3, .2, '#c08d58')
    with At(.2, -.05, 1.68): plant(.26, '#d9704a', 10, 9, r=.06, wide=.1)
# coat hooks + photos at right
with At(1.82, YB):
    box(.62, .025, .11, walnut(), 0, -.012, 1.62, .01)
    for x in (-.22, 0, .22): tube([(x, -.02, 1.66), (x, -.075, 1.64), (x, -.085, 1.69)], .008, brass()); sph(.012, brass(), x, -.085, 1.695)
    # flat cap, scarf, umbrella
    with At(.22, -.09, 1.6): sph(.12, fabric('#8a6a42'), 0, .03, .02, (1.0, .55, 1.05)); torus(.115, .012, fabric('#4a3422'), 0, -.0, -.03, (.25, 0, 0)); sph(.17, fabric('#7a5a38'), 0, -.02, -.05, (1.0, .22, .5))
    curtain(.13, .8, fabric('#b8402e', '#e8d0a0', stripes=.12, plane='zx', sw=.2), -.22, -.06, .86, folds=2, amp=.02); curtain(.1, .55, fabric('#b8402e', '#e8d0a0', stripes=.12, plane='zx', sw=.2), -.17, -.085, 1.1, folds=2, amp=.02, seed=3)
    with At(-.02, -.02, 2.02): frame(.24, .3, image(T+'ph_1971.png'))
    with At(.27, -.02, 1.98): frame(.15, .19, image(T+'ph_two.png'), brass(), .018)
    with At(0, -.2, 0): box(.6, .36, .42, walnut(), 0, .0, 0, .012); soft(.58, .36, .07, fabric('#d9a24a'), 0, 0, .42); [soft(.1, .25, .08, paint(c, .6), x, -.12, .0) for x, c in ((-.35, '#4a3020'),)] if 0 else None
with At(.83, YB, 2.14): pass
with At(0.43, YB-.2, 2.3): [jar(.12, .045, c) if 0 else None for c in ('#fff',)]
with At(-1.2, YB-.17, 2.3): pot('#b8402e', .1, .1, True, False)
with At(.43, YB-.17, 2.3): bowl(r=.11)
# left wall: shelf + art; right wall: door
with At(-X, 1.6, 0, rz=pi/2):
    with At(.35, 0, 1.65): frame(.5, .36, image(T+'art_sea.png'))
    with At(-.35, 0, 1.75): wall_clock(.13, hands=(9, 40))
    box(.8, .3, .8, walnut(), 0, -.17, 0, .012); [box(.36, .02, .32, walnut('x'), s*.19, -.33, .42, .01) for s in (-1, 1)]; [box(.36, .02, .32, walnut('x'), s*.19, -.33, .06, .01) for s in (-1, 1)]; [sph(.015, brass(), s*.19, -.35, z) for s in (-1, 1) for z in (.58, .22)]
    with At(-.2, -.17, .8): tablelamp('#3f7f86', '#ffcf8a', .26, .12, on=0, s=.2)
    with At(.18, -.17, .8): books(.36, .2, .15, 8)
with At(X, 1.75, 0, rz=-pi/2): door(.85, 2.0, '#e9d8b0', knob=-1)
with At(X, .75, 1.55, rz=-pi/2): frame(.36, .44, image(T+'art_hills.png'))
rug(2.1, 1.55, '#a8402e', '#c96a3a', '#f0dcae', 0, 1.7, oval=True)
# table (FG)
TY = 1.75
wt1 = wood('#8a4f28', '#c98a4c', 'x', coat=.35, scuff=.15); wtz = wood('#7a4524', '#b5713a', 'z', coat=.2)
with Tag('FG'):
    box(1.3, .84, .04, wt1, 0, TY, .71, .02, seg=4); ringframe(1.12, .1, .01, 1.08, .02, .005, .001, wt1, 0, TY, .5) if 0 else None
    for s in (-1, 1): box(1.1, .022, .08, wt1, 0, TY+s*.34, .63, .004); box(.022, .68, .08, wt1, s*.54, TY, .63, .004); [lathe([(.018, 0), (.03, .03), (.022, .08), (.034, .3), (.026, .52), (.038, .56), (.038, .71)], wtz, s*.53, TY+q*.33) for q in (-1, 1)]
    with Tag('FG'):
        sheet(lambda u, v: ((u-.5)*.42+.0*v, TY+(v-.5)*.88, .7535-.16*max(0, abs(v-.5)*2-.94)/.06*.9), 24, 60, fabric('#f3e6cc', '#c9442e', stripes=.14, sw=.12), .003)
        with At(.0, TY+.12, .755): lathe([(0, 0), (.035, 0), (.05, .05), (.03, .12), (.035, .14), (.03, .14), (.0, .02)], paint('#3f7f86', .25, coat=.6)); [(tube([(0, 0, .1), (.03*math.cos(a), .03*math.sin(a), .2), (.07*math.cos(a), .07*math.sin(a), .25)], .003, paint('#4f8a4a')), sph(.026, paint(c, .6), .07*math.cos(a), .07*math.sin(a), .255, (1, 1, .7))) for a, c in ((.5, '#e0a030'), (2.2, '#d9583a'), (3.9, '#f3e6cc'), (5.2, '#e0a030'))]
        with At(.16, TY-.12, .755): lathe([(0, 0), (.016, 0), (.013, .05), (0, .055)], paint('#f4ead6', .3)); 
        with At(.21, TY-.1, .755): lathe([(0, 0), (.016, 0), (.013, .05), (0, .055)], paint('#5a3020', .3))
with Tag('FGnight'):
    for s in (-1, 1):
        with At(s*.42, TY-.05, .752): bowl()
        tube([(s*.42-.13, TY-.13, .757), (s*.42-.12, TY-.02, .757)], .004, chrome()); sph(.014, chrome(), s*.42-.117, TY+.01, .757, (.8, 1.3, .4))
    with At(-.2, TY-.2, .752): mug('#d9704a')
with Tag('FGday'):
    with At(.0, TY-.14, .755): cake()
    for s in (-1, 1):
        with At(s*.42, TY-.08, .752): lathe([(0, 0), (.09, .004), (.1, .012), (0, .008)], paint('#f4ead6', .25, coat=.5))
    with At(.44, TY+.2, .752): mug('#3f7f86')
    with At(-.44, TY+.2, .752): lathe([(0, 0), (.03, 0), (.036, .11), (.033, .11), (.028, .005), (0, .005)], glass('#fff0d0', .2)); 
OPT.add('FGday')
ch = paint('#4f8a4a', .4)
for s in (-1, 1):
    with At(s*1.0, TY+.02, 0, rz=s*-pi/2+s*.12): chair('#7a4524', '#b5713a')
with Tag('night'):
    pass
with At(0, TY, 0): pendant(1.72, H, '#d9582e', .23, 62, beamz=.76, bs=.45, lt='night')
# day decorations
with Tag('party'):
    bunting([(-1.9, YB-.2, 2.42), (-.2, YB-.35, 2.12), (1.9, YB-.2, 2.42)], ['#d9352e', '#f2b02e', '#3f8a9a', '#f4ead6', '#5a9a4a'], 17, .15)
    for x, y, z, c in ((1.4, 2.4, 2.1, '#d9352e'), (1.62, 2.3, 1.92, '#f2b02e'), (1.25, 2.55, 1.88, '#3f8ab0'), (-1.5, 2.6, 2.05, '#5a9a4a'), (-1.75, 2.45, 1.95, '#e0588a')):
        with At(x, y, z): balloon(c, .14, 1.0)
light('SUN', (0, 6, 5), 6, '#ffe0a0', .02, (.55, 0, .4), tag='day'); light('AREA', (-.35, YB-.25, 1.65), 70, '#fff0d0', 1.0, (.2, 0, .5), tag='day'); light('AREA', (0, -2.4, 2.2), 120, '#ffe2c0', 3., (0, 2.4, .8), sy=1.8, spec=.2, tag='day'); light('AREA', (0, 1.4, 2.45), 45, '#ffe8c8', 2.5, (0, 1.4, 0), tag='day', spec=.2)
with At(-.35, YB-.1, 1.65, rx=.60, rz=.12): pass
# night lights
light('AREA', (0, -2.4, 2.2), 30, '#8f86f0', 3., (0, 2.4, .8), sy=1.8, spec=.2, tag='night'); light('AREA', (0, 1.6, 2.44), 20, '#ffae70', 2.6, (0, 1.9, 0), tag='night', spec=.2); light('AREA', (-.35, YB-.2, 1.65), 7, '#7f8cff', .9, (0, 1, .4), tag='night')
OPT.add('dayx'); OPT.add('party')
nl = dict(dir=[.1, -1], tint=[1.0, .9, .75], shade=[.5, .42, .58], rim=[.6, .62, 1.0], rim_side=0, ambient=.4)
dl = dict(dir=[-.2, -1], tint=[1.06, 1.0, .9], shade=[.78, .68, .7], rim=[1, .93, .7], rim_side=-1, ambient=.7)
FGn = ('FG', 'FGnight'); FGd = ('FG', 'FGday')
mk = dict(seat_l=(-.95, TY, .45), seat_r=(.95, TY, .45), stove=(1.0, 2.35, 0), sink=(-.35, 2.4, 0), stand_front=(-1.3, .75, 0), door=(1.75, 1.6, 0))
mk = dict(seat_l=(-.95, TY, .45), seat_r=(.95, TY, .45), stove=(1.0, 2.4, 0), sink=(-.35, 2.45, 0), front_l=(-1.25, .7, 0), front_r=(1.2, .7, 0))
W_ = dict(loc=(0, -1.95, 1.5), target=(0, 2.5, 1.12), lens=27)
cam('wide', **W_, fg=FGn, light=nl, marks=mk, notes='seat_l/seat_r sit between bg (chairs) and fg (table). front_* stand on camera side (after fg). stove/sink stand behind table (before fg).')
cam('table', (0, -.8, 1.36), (0, 1.8, 1.05), 34, fg=FGn, light=nl, marks={k: mk[k] for k in ('seat_l', 'seat_r', 'stove', 'sink')}, notes='two-shot over the table; table+bowls = fg.')
cam('cu_l', (.75, .7, 1.2), (-.95, 1.8, 1.12), 43, .45, 2.0, nocam=FGn, light=dict(nl, dir=[.6, -.8]), marks=dict(seat_l=(-.95, TY, .45)), notes='single of the left sitter, seen from the right end; blurred bg.')
cam('cu_r', (-.75, .7, 1.2), (.95, 1.8, 1.12), 43, .45, 2.0, nocam=FGn, light=dict(nl, dir=[-.6, -.8]), marks=dict(seat_r=(.95, TY, .45)), notes='single of the right sitter, seen from the left end; blurred bg.')
cam('floor', (.35, -.55, .30), (-.02, 1.9, .40), 30, 4., 1.6, light=dict(nl, ambient=.3), marks=dict(money_spot=(0, .65, 0), money2_spot=(-.6, 1.0, 0), money3_spot=(.6, .9, 0), feet_front=(-.55, .85, 0)), notes='low angle on tiles, table and chairs in bg (no fg); bills land around money_spot.')
cam('noon', **W_, fg=FGn, hide=('night',), only=('day',), light=dl, marks=mk, ev=-.3)
cam('noon_l', (.75, .7, 1.2), (-.95, 1.8, 1.12), 43, .45, 2.0, nocam=FGn, hide=('night',), only=('day',), light=dl, marks=dict(seat_l=(-.95, TY, .45)), ev=-.3)
cam('noon_r', (-.75, .7, 1.2), (.95, 1.8, 1.12), 43, .45, 2.0, nocam=FGn, hide=('night',), only=('day',), light=dl, marks=dict(seat_r=(.95, TY, .45)), ev=-.3)
cam('day_wide', **W_, fg=FGd, hide=('night', 'FGnight'), only=('day', 'FGday', 'party'), light=dl, marks=mk, notes='birthday morning: cake on the table (fg), bunting and balloons.', ev=-.3)
if __name__ == '__main__': main('kitchen', exposure=.45)
