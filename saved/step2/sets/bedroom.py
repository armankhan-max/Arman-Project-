import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_a import *; from lib_a import _stack
T = f'{W}/build/la/'
reset(); X, YB, H = 2.3, 3.2, 2.5
world('#5a4c90', .28)
slab(-X, X, -3, YB, 0, planks('#7a4a28', '#b57a48', .12, 1.2, rough=.4))
wp = plaster('#3f5f94', '#36527f', dirt=.25, bump=.2)
WX = -1.0
wall_hole(-X, X, H, [(WX, 1.15, 1.12, 1.05)], wp, YB)
with At(-X, 0, 0, rz=pi/2): wall_hole(-3, YB, H, [], wp, 0)
with At(X, 0, 0, rz=-pi/2): wall_hole(-YB, 3, H, [], wp, 0)
slab(-X, X, -3, YB, H+.05, plaster('#d8ccd0', dirt=0)); tr = paint('#efe2cc', .45, scuff=.25)
box(2*X, .05, .07, tr, 0, YB-.02, H-.07, .015); skirting(-X, X, tr, YB)
for s in (-1, 1):
    with At(s*X, 0, 0, rz=-s*pi/2): box(7, .05, .07, tr, 0, -.02, H-.07, .015); skirting(-3.4, 3.4, tr, 0)
with At(WX, YB):
    window(1.15, 1.05, T+'city_dusk.png', 1.12, em=1.7, panes=(2, 2), fr=tr, vscale=1.6, curtains=fabric('#d98a3a', '#e8a85a', stripes=.1, sw=.4))
    with At(.4, -.08, 1.07): plant(.16, '#3f8a94', 9, 3, r=.05, wide=.06, leaf='#6a9a4a')
    with At(-.35, -.08, 1.07): alarm_clock('#d9402e', .05, (6, 40))
# bed against the back wall
bx0, bx1, by0, by1 = -2.15, -.12, 2.18, 3.12; wd = wood('#7a4524', '#b5713a', 'x', coat=.2)
cx, cy, bw, bd = (bx0+bx1)/2, (by0+by1)/2, bx1-bx0, by1-by0
box(bw, bd, .16, wd, cx, cy, .16, .015); [box(.07, .07, .17, wd, x, y, 0, .01) for x in (bx0+.08, bx1-.08) for y in (by0+.06, by1-.06)]
box(.05, bd+.04, .92, wood('#7a4524', '#b5713a', 'z', coat=.2), bx0-.0, cy, 0, .02); box(.05, bd+.04, .5, wood('#7a4524', '#b5713a', 'z', coat=.2), bx1+.02, cy, 0, .02)
box(bw-.06, bd-.02, .2, fabric('#e8e4ee', weave=300, bump=.2), cx, cy, .32, .06, seg=4)
soft(.42, .68, .16, fabric('#f4ead6', '#d9583a', stripes=.12, sw=.15, plane='yx'), bx0+.32, cy, .51, (0, -.35, 0), r=.75, puff=.03, wr=.01, n=14)
soft(.36, .36, .14, fabric('#e0a030'), bx0+.62, cy+.1, .53, (0, -.75, .2), r=.75, puff=.02, wr=.008)
qa = fabric('#3f8a94', '#4f9aa2', plaid=.26, weave=160, bump=.5)
def quilt(u, v):
    x = -1.42+u*1.34; t = v
    if t < .42: q = t/.42; y = by0-.045-.02*math.sin(x*17+nz(x*3)*3)*(1-q); z = .20+.33*q
    else: q = (t-.42)/.58; y = by0-.04+q*(bd+.02); z = .54+.028*nz(x*5, y*5, 2)+.02*abs(nz(x*3+y*4, y*3, 7))-.02*(1-min(1, q*9))**2
    return (x-.05*(1-v)*nz(x*4, 3), y, z)
sheet(quilt, 80, 60, qa, .03, sub=1)
sheet(lambda u, v: (lambda p: (p[0], p[1]-.012, p[2]+.02))(quilt(-.02+u*.13, .06+v*.94)), 10, 50, fabric('#f4ead6'), .025, sub=1)
# desk
D = 1.32; dw = wood('#8a5526', '#c98d4c', 'x', coat=.25, scuff=.15)
with At(D, YB):
    box(1.45, .62, .04, dw, 0, -.33, .72, .012, seg=3); [box(.05, .55, .72, dw, s*.68, -.33, 0, .008) for s in (-1, )]; cabinet(.42, .7, .54, dw, .5, .02, 1, 1); box(1.0, .02, .3, dw, -.1, -.06, .4, .005)
    with At(.52, -.24, .76): desklamp('#d9583a', on=30, reach=.3, h=.42)
    with At(-.12, -.3, .76, rz=.1): box(.4, .27, .018, paint('#c9cdd4', .3, metal=.5), 0, 0, 0, .006); box(.4, .016, .26, paint('#c9cdd4', .3, metal=.5), 0, .13, .012, .006, (-.25, 0, 0)); pic(.37, .225, image(T+'art_night.png', 1.0), 0, .108, .14, (-.25, 0, 0)); box(.34, .12, .002, black(), 0, .03, .018, 0)
    with At(-.55, -.18, .76): books(.24, .22, .16, 4)
    with At(.3, -.45, .76): mug('#e0a030')
    with At(-.5, -.45, .76, rz=.3): box(.2, .27, .02, paint('#a33b2c', .5), bev=.004); box(.18, .25, .018, paint('#f0e6cc', .7), .01, .01, .02, .003, (0, 0, .2))
    with At(.24, -.14, .76): toolcan('#3f8a94', 5)
    # shelf above the desk
    box(1.35, .24, .03, dw, 0, -.12, 1.62, .008); box(1.35, .24, .03, dw, 0, -.12, 2.02, .008); [box(.03, .22, .42, dw, s*.62, -.12, 1.62, .006) for s in (-1, 1)]
    with At(-.35, -.12, 1.65): books(.5, .27, .17, 12)
    with At(.12, -.12, 1.65): radio_portable('#d9583a')
    with At(.45, -.12, 1.65): plant(.2, '#e0a030', 10, 5, r=.055, wide=.08)
    with At(-.45, -.13, 2.05): lathe([(0, 0), (.05, 0), (.012, .03), (.012, .07), (.05, .1), (.062, .2), (.055, .2), (0, .11)], brass()); [tube([(s*.055, 0, .18), (s*.1, 0, .17), (s*.045, 0, .12)], .006, brass()) for s in (-1, 1)]
    with At(-.12, -.12, 2.05): box(.3, .2, .13, paint('#d9402e', .6), bev=.005); box(.31, .21, .03, paint('#f0e6cc', .6), 0, 0, .1, .005)
    with At(.3, -.12, 2.05): sph(.115, paint('#3f8ab0', .3, var=.5, vs=8), 0, 0, .15); torus(.125, .006, brass(), 0, 0, .15, (pi/2, .4, 0)); lathe([(0, 0), (.07, 0), (.02, .02), (0, .03)], brass())
with At(D-.12, YB-.98, 0, rz=pi-.5): chair('#7a4524', '#b5713a', fabric('#d9583a'))
# posters + photos
with At(.03, YB, 1.72): frame(.44, .62, image(T+'po_guitar.png'), black(), .015)
with At(-X, 2.35, 1.6, rz=pi/2): frame(.56, .78, image(T+'po_planet.png'), black(), .015)
with At(-X, 1.45, 1.62, rz=pi/2): frame(.5, .7, image(T+'po_wave.png'), black(), .015)
with At(X, 1.0, 0, rz=-pi/2): door(.88, 2.02, '#efe2cc', knob=-1)
for i, im_ in enumerate(('ph_two', 'ph_kid', 'art_hills')):
    with At(-.02+.0*i, YB-.004, 0): pass
with At(.45, YB, 1.22): frame(.13, .17, image(T+'ph_two.png'), brass(), .012)
with At(.26, YB, 1.18): frame(.13, .17, image(T+'ph_kid.png'), black(), .012)
# string lights
def sl(a, b, n, dip):
    P_ = [(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, a[2]+(b[2]-a[2])*t-dip*4*t*(1-t)) for t in np.linspace(0, 1, n)]
    tube(P_, .003, black())
    for i, p in enumerate(P_[1:-1]): sph(.019, emit('#ffcf7a', 14), p[0], p[1], p[2]-.024, (1, 1, 1.4))
sl((-X+.05, YB-.05, 2.38), (-.3, YB-.05, 2.4), 14, .1); sl((-.3, YB-.05, 2.4), (X-.05, YB-.05, 2.38), 16, .12); sl((-X+.05, .2, 2.38), (-X+.05, YB-.05, 2.38), 14, .1)
light('AREA', (0, YB-.12, 2.25), 9, '#ffb868', 4., (0, 2.0, .6), sy=.05); 
# bedside crate + lamp (left front of bed), guitar, skateboard, clothes, sneaker boxes
with At(-1.98, 1.78): 
    m = wood('#a8743c', '#dcab6b', 'x', scuff=.2); [box(.4, .34, .02, m, 0, 0, z, .004) for z in (.0, .24, .46)]; [box(.02, .34, .48, wood('#a8743c', '#dcab6b', 'z'), s*.2, 0, 0, .004) for s in (-1, 1)]
    with At(-.02, .02, .48): tablelamp('#3f8a94', '#ffcf8a', .28, .135, on=22, s=1.8)
    with At(0, 0, .02): books(.34, .19, .2, 21)
def guitar():
    pts = [(.17*math.cos(a)*(1.0 if math.sin(a) < 0 else .8), .2+.2*math.sin(a)) for a in np.linspace(0, 2*pi, 30, False)]
    g = wood('#a8541c', '#e08a3a', 'z', coat=.6)
    for r, z in ((.19, .2), (.145, .44)): cyl(r, .09, g, 0, .045, z, rot=RT, bev=.012)
    box(.2, .088, .14, g, 0, 0, .27, .02); cyl(.05, .005, black(), 0, -.046, .36, rot=RT); box(.05, .025, .52, black(), 0, -.05, .42, .005); box(.075, .025, .15, g, 0, -.05, .94, .008); box(.13, .02, .025, black(), 0, -.05, .16, .004)
    [box(.0025, .002, .76, chrome(), -.012+i*.008, -.066, .18, 0) for i in range(4)]
with At(.42, YB-.24, .02, rz=.12, rx=-.14): guitar()
with At(X-.14, 2.15, .0, rz=-pi/2, rx=-.12): box(.2, .02, .78, paint('#3f8a94', .4), 0, 0, .02, .06); [(cyl(.028, .05, paint('#f2b02e', .4), s*.07-.025, -.05, z, rot=(0, pi/2, 0))) for s in (-1, 1) for z in (.16, .62)]; [box(.12, .03, .03, chrome(), 0, -.03, z-.015, .004) for z in (.16, .62)]
with At(1.95, .15, rz=-.25):
    for i, c in enumerate(('#d9402e', '#e0a030', '#3f8a94')): box(.34, .24, .12, paint(c, .6), .0, 0, i*.125, .005, (0, 0, .12*(i-1))); box(.35, .25, .03, paint('#f0e6cc', .6), 0, 0, i*.125+.095, .005, (0, 0, .12*(i-1)))
soft(.5, .36, .16, fabric('#8a3a5a'), -.15, 1.55, 0, (0, 0, .5), r=.8, wr=.05, n=16) if 0 else None
with At(-1.95, .7): lathe([(0, 0), (.18, 0), (.21, .46), (.2, .46), (.17, .02), (0, .02)], tiles('#c89a5a', '#a87a40', .03, .02, grout='#6a4420', plane='xz', offset=.5, rough=.7)); soft(.36, .34, .2, fabric('#d9583a'), 0, 0, .36, r=.8, wr=.04, n=14); soft(.26, .3, .12, fabric('#3f5f9a'), .06, -.04, .48, (.2, .3, .4), r=.8, wr=.04, n=14, seed=4)
rug(2.1, 1.4, '#d98a3a', '#2f6f78', '#f0dcae', -.1, 1.15, oval=True)
# lights
light('AREA', (WX, YB-.2, 1.65), 24, '#c98af0', 1.1, (-.2, 1.0, .3), sy=.9)
light('AREA', (0, -2.4, 2.2), 38, '#8f86f0', 3., (0, 2.4, .8), sy=1.8, spec=.2); light('AREA', (0, 1.2, 2.44), 26, '#ffb884', 2.6, (0, 1.6, 0), sy=2., spec=.2)
lt = dict(dir=[-.7, -.5], tint=[1.0, .91, .84], shade=[.5, .44, .66], rim=[1.0, .7, .42], rim_side=1, ambient=.42)
mk = dict(seat_bed=(-.85, 2.22, .55), stand=(.15, 1.5, 0), front_l=(-1.1, .75, 0), door=(1.75, 1.0, 0), desk=(.75, 2.0, 0))
cam('wide', (.1, -1.9, 1.48), (-.05, 2.6, 1.10), 27, light=lt, marks=mk, notes='evening. No fg. seat_bed = sitting on the bed edge facing us; everyone is drawn over the bg.')
cam('cu', (-.55, .5, 1.28), (-.88, 2.22, 1.16), 45, .45, 1.75, light=lt, marks=dict(seat_bed=(-.85, 2.22, .55)), notes='blurred single of someone on the bed edge, window and string lights behind.')
if __name__ == '__main__': main('bedroom', exposure=.55)
