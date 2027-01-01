import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_a import *; from lib_a import _stack
T = f'{W}/build/la/'
reset(); OPT.update(('elopen', 'dopen')); X0, X1, YB, H = -4.0, 4.6, 4.6, 2.85
CX0, CX1, CY1 = 2.35, 4.6, 11.5          # corridor opening in the back wall
world('#7a86b0', .30)
slab(X0, X1, -3, CY1+3, 0, tiles('#c9c3a8', '#d8d2b8', .5, grout='#8a8674', gw=.004, rough=.14, var=.1, wear=.35, bump=.15))
for x0, x1, y in ((X0, CX0, 3.55), ): box(x1-x0, .12, .002, paint('#d9823a', .3, bump=0), (x0+x1)/2, y, .0, 0)
box(.12, 11, .002, paint('#3f8a8c', .3, bump=0), CX0+.35, 6.2, 0, 0); box(.12, 11, .002, paint('#d9823a', .3, bump=0), CX0+.52, 6.2, 0, 0)
up = plaster('#e6cf9a', '#d6b984', dirt=.25, bump=.15); lo = paint('#3f8f8c', .5, var=.08, bump=.08, scuff=.15); tm = wood('#8a5a34', '#c08a54', 'x', coat=.3)
wall_hole(X0, CX0, H, [(-1.35, 2.6, 1.32, 1.05)], up, YB); 
with At(X0, 0, 0, rz=pi/2): wall_hole(-3, YB, H, [(2.35, 1.16, 0, 2.16)], up, 0)
_ = 0 #     # corridor left wall (faces +x)
_ = 0
with At(CX0, 0, 0, rz=pi/2): wall_hole(YB+.03, CY1+3, H, [], up, 0, t=.1)
with At(X1, 0, 0, rz=-pi/2): wall_hole(-CY1-3, 3, H, [(-6.9, .95, 0, 2.1)], up, 0)
wall_hole(CX0, X1, H, [((CX0+X1)/2, 1.86, 0, 2.2)], up, CY1)
slab(X0, X1, -3, CY1+3, H+.05, tiles('#d8d6c4', '#e2e0d0', .6, grout='#9a9a8a', gw=.012, rough=.85, wear=.15))
def dado(x0, x1, y):
    box(x1-x0, .02, .95, lo, (x0+x1)/2, y-.01, 0, 0); box(x1-x0, .055, .13, tm, (x0+x1)/2, y-.035, .9, .02); skirting(x0, x1, paint('#2a5f60', .5), y-.01)
dado(X0, CX0, YB)
with At(X0, 0, 0, rz=pi/2): dado(-3, 2.35-.72, 0); dado(2.35+.72, YB, 0)
with At(CX0, 0, 0, rz=pi/2): dado(YB, CY1, .02)if 0 else None
def dado_r(y0, y1):   # right wall faces -x
    box(.02, y1-y0, .95, lo, X1-.01, (y0+y1)/2, 0, 0); box(.055, y1-y0, .13, wood('#8a5a34', '#c08a54', 'y', coat=.3), X1-.035, (y0+y1)/2, .9, .02); box(.03, y1-y0, .12, paint('#2a5f60', .5), X1-.02, (y0+y1)/2, 0, .008)
dado_r(-3, 6.3); dado_r(7.5, CY1)
box(.02, CY1-YB, .95, lo, CX0+.03, (YB+CY1)/2, 0, 0); box(.055, CY1-YB, .13, wood('#8a5a34', '#c08a54', 'y', coat=.3), CX0+.05, (YB+CY1)/2, .9, .02); box(.03, CY1-YB, .12, paint('#2a5f60', .5), CX0+.04, (YB+CY1)/2, 0, .008)
box(.14, .16, H, tm if 0 else paint('#e2dcc4', .5), CX0-.0, YB+.04, 0, .03); box(CX1-CX0, .14, .28, up, (CX0+CX1)/2, YB+.05, H-.28, .02)
# ceiling light panels
for x, y in ((-2.2, 1.0), (.4, 1.0), (-2.2, 3.1), (.4, 3.1), (3.45, 2.2), (3.45, 6.2), (3.45, 8.2), (3.45, 10.3)):
    box(1.2, .6, .03, paint('#c9c9ba', .5), x, y, H+.02, .005); on = (x, y) not in ((-2.2, 1.0), (3.45, 8.2)); box(1.1, .5, .01, emit('#eaf2ff', 1.5 if on else .25), x, y, H+.012, 0)
    if on: light('AREA', (x, y, H-.02), 9 if y < 5 else 12, '#dfe8ff', 1.1, (x, y, 0), sy=.5, spec=.4)
# window high strip: overcast afternoon city
with At(-1.35, YB): window(2.6, 1.05, T+'city_day.png', 1.32, em=1.15, panes=(4, 1), fr=paint('#e2dcc4', .4), vscale=1.25)
for i in range(16): 
    with At(-1.35, YB+.02, 1.32+1.05-.03-i*.03): box(2.58, .03, .004, paint('#efe6cc', .5), 0, 0, 0, .001, (.35, 0, 0))
light('AREA', (-1.35, YB-.2, 1.85), 62, '#bcd4ff', 2.4, (-1.0, 1.2, .2), sy=.9)
# ---- seats row (beam seating) x centres
SX = [-2.55, -1.95, -1.35, -.75, -.15]; SY = 3.95
sc1, sc2 = paint('#d9703a', .32, coat=.4, var=.06, bump=.03), paint('#2f7f8a', .32, coat=.4, var=.06, bump=.03)
def shell(m):
    def fn(u, v):
        t = v*1.0; x = (u-.5)*.48
        if t < .45: y = -.24+t/.45*.42; z = .02*math.cos((u-.5)*3)+.012*(1-t/.45)-.02
        elif t < .6: a = (t-.45)/.15*(pi/2-.2); y = .18+.09*math.sin(a); z = .02*math.cos((u-.5)*3)-.02+.09*(1-math.cos(a))
        else: q = (t-.6)/.4; y = .27+.09*q; z = .075+.43*q; x *= 1-.12*q**3
        return (x, y-.06*abs(u-.5)**2*4*(1 if t > .5 else 0), z+.05*abs(u-.5)**2*4*(1 if t <= .5 else 0))
    sheet(fn, 14, 26, m, .016, sub=1)
def seatrow(xs, y, rz=0):
    x0, x1 = min(xs)-.3, max(xs)+.3
    box(x1-x0, .06, .05, iron(), (x0+x1)/2, y+.05, .33, .01)
    for x in (x0+.15, (x0+x1)/2, x1-.15): box(.05, .06, .33, chrome(), x, y+.05, .02, .01); box(.05, .5, .03, chrome(), x, y+.02, 0, .012)
    for i, x in enumerate(xs):
        with At(x, y, .45): shell(sc1 if i % 2 == 0 else sc2)
    for i in range(len(xs)+1):
        x = xs[0]-.3+.6*i; tube([(x, y+.16, .36), (x, y+.16, .66), (x, y-.16, .66)], .013, chrome()); box(.045, .32, .03, black(), x, y, .665, .012)
seatrow(SX, SY)
with At(X1-.5, 1.35, 0, rz=-pi/2): seatrow([-.6, 0, .6], 0)
# low table with magazines (front left)
with At(-1.2, 2.55):
    box(1.0, .5, .035, wood('#8a5a34', '#c08a54', 'x', coat=.3), 0, 0, .38, .02); [cyl(.016, .39, chrome(), x, y, 0) for x in (-.42, .42) for y in (-.18, .18)]
    for i, (x, y, r, a, im) in enumerate(((-.25, .02, .2, 0, 'art_sea'), (.05, -.05, -.3, 0, 'po_wave'), (.09, -.02, .1, 0, 'art_meadow'))):
        box(.21, .28, .008, paint('#efe6d2', .5), x, y, .415+i*.009, .001, (0, 0, r)); pic(.2, .27, image(T+im+'.png', rough=.3), x, y, .4245+i*.009, (-pi/2, 0, r))
    with At(.36, .08, .415): lathe([(0, 0), (.028, 0), (.038, .1), (.035, .1), (.026, .005), (0, .005)], paint('#f0e8d8', .6))
# plants
with At(-3.45, YB-.5): plant(1.35, '#d9823a', 22, 2, r=.2, wide=.34)
with At(CX0-.28, YB-.32) if 0 else At(X1-.42, 3.55): plant(1.0, '#3f7f8a', 18, 5, r=.17, wide=.26)
# ---- vending machine
VX = 1.35
with At(VX, YB-.42):
    vm = paint('#c93a2e', .28, coat=.6, var=.06, bump=.02); box(1.0, .78, 1.88, vm, 0, 0, .06, .035, seg=4); box(.9, .7, .06, black(), 0, 0, 0, .005)
    pic(.62, 1.18, image(T+'vending.png', 1.0), -.13, -.392, 1.16); ringframe(.72, 1.28, .04, .61, 1.17, .02, .03, paint('#f0e4c8', .3, coat=.5), -.13, -.415, 1.16); box(.61, .004, 1.17, glass(a=.05), -.13, -.402, .575, 0)
    panel_rr(.2, .75, .02, .02, black(), .355, -.41, 1.3); box(.14, .01, .06, emit('#7fffd0', 2.2), .355, -.418, 1.55, .003)
    for r in range(4):
        for c in range(3): box(.035, .012, .03, paint('#e8e0cc', .4), .31+c*.045, -.42, 1.4-r*.045, .004)
    box(.11, .012, .02, emit('#7fc8ff', 2.5), .355, -.42, 1.17, .002); box(.13, .02, .05, chrome(), .355, -.42, 1.145, .004); cyl(.02, .02, chrome(), .355, -.41, 1.03, rot=RT)
    box(.6, .02, .2, black(), -.13, -.395, .24, .02); box(.56, .02, .15, iron(), -.13, -.41, .28, .01); box(.96, .03, .1, emit('#fff0c8', 1.7), 0, -.39, 1.8, .012)
light('AREA', (VX-.1, YB-.95, 1.2), 24, '#dff0ff', .7, (VX-.3, 1.5, .6), sy=1.2)
with At(CX0-.22, YB-.25): lathe([(0, 0), (.13, 0), (.15, .5), (.16, .5), (.16, .53), (.12, .58), (0, .6)], metal('#a9b4bc', .3))
# posters / clock / pictures on back wall
with At(.38, YB, 1.75): frame(.52, .7, image(T+'po_heart.png'), paint('#e2dcc4', .4))
with At(1.35, YB, 2.32): wall_clock(.17, hands=(2, 10))
with At(-3.35, YB, 1.85): frame(.62, .46, image(T+'art_hills.png'))
with At(CX0+.02, 7.4, 1.65, rz=pi/2): frame(.8, .56, image(T+'art_sea.png'))
with At(X1, 9.2, 1.65, rz=-pi/2): frame(.8, .56, image(T+'art_meadow.png'))
with At(X1, 6.9, 0, rz=-pi/2): door(.93, 2.08, mat=wood('#8a5a34', '#c08a54', 'z', coat=.3), frame_c='#e2dcc4')
with At(X1, 2.6, 1.7, rz=-pi/2): frame(1.0, .7, image(T+'po_wave.png'))
for y in (5.6, 8.6): 
    with At(X1-.0, y, .0, rz=-pi/2): box(.24, .12, .3, paint('#dfe6e0', .3), 0, -.06, 1.25, .03); box(.14, .02, .04, emit('#8fd8ff', 1.2), 0, -.125, 1.42, .004)
# gurney + wheelchair-ish cart in the corridor
with At(CX0+.5, 9.6, rz=pi/2):
    box(1.8, .6, .1, fabric('#dfe8f0'), 0, 0, .72, .04); box(1.85, .64, .05, chrome(), 0, 0, .66, .015); [cyl(.016, .6, chrome(), x, y, .08) for x in (-.7, .7) for y in (-.24, .24)]; [torus(.05, .02, black(), x, y, .07, RT) for x in (-.7, .7) for y in (-.24, .24)]; soft(.4, .5, .12, fabric('#f4f6f8'), -.65, 0, .82)
# ---- double swing doors at corridor end
DX = (CX0+X1)/2; DW = .93
dm = paint('#d9783a', .35, coat=.35, scuff=.2, var=.07)
def leaf(s, ang):
    with At(DX+s*DW, CY1+.05, 0, rz=s*ang):
        cx = -s*DW/2
        ringframe(DW-.01, 2.18, .01, .34, .78, .06, .05, dm, cx, -.025, 1.09, 0, .42, bev=.006); ringframe(.42, .86, .08, .33, .77, .055, .06, chrome(), cx, -.032, 1.51, bev=.004); box(.35, .006, .79, emit('#cfe6ff', .9, .95), cx, 0, 1.115, 0)
        box(DW-.02, .012, .28, metal('#c0c6cc', .3), cx, -.03, .03, .003); box(.09, .012, .38, metal('#c0c6cc', .3), cx-s*.34, -.032, .92, .003); tube([(cx-s*.34, -.035, 1.22), (cx-s*.34, -.09, 1.2), (cx-s*.34, -.09, 1.0), (cx-s*.34, -.035, .98)], .011, chrome())
with Tag('dclosed'): leaf(-1, 0); leaf(1, 0)
with Tag('dopen'): leaf(-1, 1.25); leaf(1, 1.25)
for s in (-1, 1): box(.12, .2, 2.195, chrome(), DX+s*(DW+.05), CY1-.02, 0, .015)
box(2*DW+.34, .2, .12, chrome(), DX, CY1-.02, 2.2, .015); box(.5, .1, .14, paint('#e8e0cc', .4), DX, CY1-.05, 2.45, .02); box(.42, .01, .07, emit('#ff6a4a', 3.), DX, CY1-.105, 2.485, .01)
light('POINT', (DX, CY1-.5, 2.35), 5, '#ff7a55', .1)
# behind the doors: bright cool room
slab(CX0, X1, CY1+.2, CY1+3, 0.002, tiles('#a9c6cc', '#b8d2d6', .4, grout='#7a9aa0', gw=.004, rough=.12)); box(4, .1, H, plaster('#a8ccd4', '#9cc0ca', dirt=.1), DX, CY1+3, 0, 0); light('AREA', (DX, CY1+1.6, H-.1), 90, '#cfe8ff', 1.6, (DX, CY1+1, 0)); box(1.3, .6, .02, emit('#eef6ff', 3.), DX, CY1+1.9, H-.01, 0)
with At(DX+.55, CY1+2.6): box(.7, .4, 1.1, paint('#dfe6ea', .3), bev=.02); 
light('AREA', (DX, CY1+.35, 1.6), 22, '#bfe0ff', 1.3, (DX, CY1-4, .2), sy=1.6, tag='dopen')
# ---- elevator on left wall (local x = world y; front faces +x)
st = metal('#c2b08a', .26, 'z'); st2 = metal('#aab0b8', .24, 'z')
EL = At(X0, 2.35, 0, rz=pi/2)
with EL:
    for s in (-1, 1): box(.14, .16, 2.155, st2, s*.65, .02, 0, .012)
    box(1.44, .16, .16, st2, 0, .02, 2.16, .012); box(.46, .03, .12, black(), 0, -.07, 2.42, .02); prism([(-.05, 0), (.05, 0), (0, .07)], .01, emit('#ffb84a', 7.), 0, -.09, 2.445, bev=0)
    panel_rr(.13, .3, .03, .015, st2, .95, -.012, 1.15); 
    for z, c in ((1.2, '#ffd08a'), (1.1, '#f0e8d8')): cyl(.024, .012, emit(c, 3. if z > 1.15 else .4), .95, -.014, z, rot=RT); torus(.028, .004, chrome(), .95, -.022, z, RT)
    with Tag('elclosed'):
        for s in (-1, 1): box(.575, .035, 2.16, st2, s*.29, .1, 0, .004); [box(.44, .01, .012, black(), s*.29, .078, z, .002) for z in (.35, 1.85)]
    with Tag('elopen'):
        for s in (-1, 1): box(.06, .035, 2.16, st2, s*.565, .1, 0, .004)
    # cabin
    cw = wood('#7a4524', '#b5713a', 'z', coat=.4); box(1.7, .04, 2.3, cw, 0, 1.6, 0, 0); 
    for s in (-1, 1): box(.04, 1.45, 2.3, cw, s*.82, .88, 0, 0); box(.03, 1.3, .06, brass(), s*.77, .88, .92, .012); 
    for x in (-.5, 0, .5): box(.03, .02, 2.2, brass(), x, 1.575, 0, .004)
    box(1.5, .04, .06, brass(), 0, 1.54, .92, .015); slab(-.85, .85, .12, 1.65, .003, rugm := tiles('#8a3a34', '#a04a3c', .22, checker=True, grout='#5a2a24', gw=.003, rough=.35)); slab(-.85, .85, .12, 1.65, 2.32, paint('#e8dcc0', .6)); cyl(.38, .02, emit('#ffe2b0', 5.), 0, .85, 2.25)
    light('POINT', (0, .85, 2.0), 62, '#ffca88', .3); 
    EM = _stack[-1].copy()
light('SPOT', tuple(EM @ Vector((0, .9, 1.9))), 90, '#ffc98a', .3, tuple(EM @ Vector((0, -1.6, 0))), 70, .6, tag='elopen')
light('AREA', (1.2, -2.6, 2.3), 55, '#8f9ae0', 3., (-.4, 3, .8), sy=1.8, spec=.2)
def E(x, y, z): return tuple(EM @ Vector((x, y, z)))
lt = dict(dir=[-.2, -1], tint=[.95, .97, 1.0], shade=[.58, .58, .76], rim=[.85, .93, 1.0], rim_side=0, ambient=.55)
mk = dict(seat1=(SX[1], SY-.02, .45), seat2=(SX[2], SY-.02, .45), seat3=(SX[3], SY-.02, .45), vend_front=(1.15, 3.3, 0), stand_mid=(.4, 2.4, 0), elev_out=(-2.9, 2.35, 0), corridor=(3.4, 5.2, 0))
cam('wide', (.95, -2.85, 1.62), (-.2, 4, 1.10), 24, hide=(), light=lt, marks=mk, notes='no fg. Seats on the back wall, vending machine, corridor with double doors on the right, elevator (closed) on the left wall.')
cam('seats', (-1.3, .75, 1.22), (-1.3, 4, .93), 33, light=lt, marks={k: mk[k] for k in ('seat1', 'seat2', 'seat3')}, notes='frontal on the seat row, no fg; seats 1-3 centred on x=-1.35 (seat2).')
cam('cu', (-1.25, 2.1, 1.25), (-1.35, 4, 1.16), 42, .38, 1.85, light=lt, marks=dict(you_seat=(SX[2], SY-.02, .45), nora_seat=(SX[3], SY-.02, .45)), notes='blurred single on seat2, no fg.')
el = dict(lens=33, light=dict(dir=[0, -1], tint=[1.0, .94, .84], shade=[.6, .52, .62], rim=[1.0, .82, .52], rim_side=0, ambient=.5), marks=dict(inside=E(0, .75, 0), door_line=E(0, -.15, 0), outside=E(0, -.85, 0)))
cam('elev', E(.12, -3.7, 1.35), E(0.05, .5, 1.12), hide=('elclosed',), only=('elopen',), notes='elevator open, warm cabin; character walks inside -> door_line -> outside (always drawn over bg). wait_elev_closed = same framing with doors shut.', **el)
cam('elev_closed', E(.12, -3.7, 1.35), E(0.05, .5, 1.12), notes='same framing as wait_elev, doors shut.', **el)
dd = dict(lens=38, light=lt, marks=dict(doors=(DX, CY1-.4, 0), mid=(DX, 7.6, 0), near=(DX+.1, 5.4, 0), beyond=(DX, CY1+1.0, 0)))
cam('doors', (DX-.12, 2.3, 1.42), (DX+.02, CY1, 1.18), notes='corridor toward the double doors (closed).', **dd)
cam('doors_open', (DX-.12, 2.3, 1.42), (DX+.02, CY1, 1.18), hide=('dclosed',), only=('dopen',), notes='same framing, leaves swung open away from us; character may stand at beyond/doors/mid/near.', **dd)
if __name__ == '__main__': main('wait', exposure=.45)
