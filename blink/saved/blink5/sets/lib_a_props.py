# props for lib_a (exec'd in its namespace). Every prop stands at local origin, front faces -y.
RT = (pi/2, 0, 0)     # turn a z-up lathe/cyl so that its top faces -y
def clock_face(r, col='#f3e6c8', rim=None, hands=(10, 10), y=0, z=0):
    """disc facing -y centred at (0,y,z)"""
    with At(0, y, z, rx=pi/2):
        cyl(r, r*.18, rim or brass(), z=0, bev=.01); cyl(r*.86, r*.02, paint(col, .5, bump=0, var=.08), z=r*.18, bev=.001)
        torus(r*.92, r*.08, rim or brass(), z=r*.18)
        for i in range(12):
            a = i*pi/6; L = r*(.16 if i % 3 == 0 else .08)
            box(r*.045, L, r*.02, black(), math.sin(a)*(r*.76-L/2), math.cos(a)*(r*.76-L/2), r*.2, 0, (0, 0, -a))
        hh, mm = hands; am = mm/60*2*pi; ah = (hh+mm/60)/12*2*pi
        for a, L, w in ((ah, .42, .075), (am, .66, .05)):
            box(r*w, r*L, r*.02, black(), math.sin(a)*r*L*.42, math.cos(a)*r*L*.42, r*.23, 0, (0, 0, -a))
        cyl(r*.06, r*.05, rim or brass(), z=r*.22, bev=0)
def alarm_clock(c='#b8402e', r=.06, hands=(10, 10)):
    clock_face(r, rim=paint(c, .3, coat=.4, bump=0), hands=hands, y=.03, z=r*1.25)
    for s in (-1, 1):
        cyl(r*.09, r*.5, brass(), s*r*.6, .02, 0, rot=(0, -s*.35, 0)); sph(r*.42, brass(), s*r*.62, .03, r*2.2, (1, 1, .7), (0, s*.6, 0))
    tube([(-r*.3, .03, r*2.4), (0, .03, r*2.85), (r*.3, .03, r*2.4)], r*.05, brass())
def mantel_clock(hands=(4, 40), w=.26):
    pts = [(-w, 0), (w, 0), (w, .04), (w*.72, .06)]+[(w*.5*math.cos(a), .09+.17*math.sin(a)) for a in np.linspace(0, pi, 12)]+[(-w*.72, .06), (-w, .04)]
    prism(pts, .1, walnut(), y=-.05); clock_face(.075, hands=hands, y=-.05, z=.14)
def wall_clock(r=.15, c='#7a4524', hands=(8, 20), pend=False):
    clock_face(r, rim=wood('#3d1f10', '#7a4524', 'x'), hands=hands)
    if pend:
        box(r*1.2, .07, r*2.2, walnut('z'), 0, -.03, -r*3.0); box(r*.9, .01, r*1.8, black(), 0, -.07, -r*2.8, 0)
        cyl(.004, r*1.3, brass(), r*.12, -.08, -r*2.4, rot=(0, .1, 0)); cyl(r*.24, .01, brass(), r*.1, -.075, -r*2.4, rot=RT)
def radio_a(w=.34, h=.22, c='#8a3b2a', lit=False):
    box(w, .16, h, paint(c, .32, coat=.5, var=.1, bump=.02), bev=.035, seg=4); g = paint('#e2cfa4', .5)
    box(w*.52, .01, h*.72, g, -w*.18, -.08, h*.14, .02)
    for i in range(7): box(w*.46, .008, h*.03, paint('#5a3320', .6), -w*.18, -.087, h*(.2+.09*i), .001)
    cyl(h*.22, .012, emit('#ffc566', 3.) if lit else g, w*.3, -.078, h*.66, rot=RT); cyl(.004, h*.2, paint('#b8301e'), w*.3, -.093, h*.66, bev=0, rot=(0, .6, 0))
    for s in (-1, 1): cyl(h*.075, .025, brass(), w*.3+s*h*.14, -.08, h*.24, rot=RT)
    tube([(-w*.35, 0, h*.98), (-w*.3, 0, h*1.2), (w*.3, 0, h*1.2), (w*.35, 0, h*.98)], .008, chrome())
def radio_cathedral(lit=False, w=.17, mat=None):
    pts = [(-w, 0), (w, 0), (w, .16)]+[(w*math.cos(a), .16+.2*math.sin(a)) for a in np.linspace(0, pi, 18)]+[(-w, .16)]
    prism(pts, .18, mat or walnut('z'), y=-.09, bev=.012)
    p2 = [(-w*.68, .15), (w*.68, .15)]+[(w*.68*math.cos(a), .17+.13*math.sin(a)) for a in np.linspace(0, pi, 14)]
    prism(p2, .01, fabric('#d8b06a', weave=300, plane='xz'), y=-.098, bev=0)
    for x in (-.5, 0, .5): box(w*.09, .012, .15+.12*(1-abs(x)), walnut('z'), x*w*.8, -.1, .15, .003)
    box(w*.9, .01, .05, emit('#ffb347', 3.5) if lit else paint('#caa25a', .4), 0, -.09, .075, .01)
    for x in (-1, 0, 1): cyl(.015, .02, black(), x*w*.5, -.09, .035, rot=RT)
def radio_portable(c='#3f7f86'):
    box(.3, .09, .19, paint(c, .4, coat=.4, bump=.03), bev=.02, seg=3); box(.13, .01, .13, paint('#d9d4c4', .4), -.07, -.045, .03, .01)
    for i in range(5):
        for j in range(5): cyl(.005, .004, black(), -.115+i*.0225, -.05, .05+j*.0225, rot=RT, seg=10, bev=0)
    box(.11, .008, .03, paint('#f0e6cc', .4), .07, -.045, .13, .003); cyl(.028, .015, chrome(), .07, -.045, .07, rot=RT)
    cyl(.003, .32, chrome(), .13, .02, .18, rot=(0, .5, 0))
def toaster(c=None, w=.3, bread=False):
    m = c and paint(c, .25, coat=.6, var=.05, bump=0) or chrome()
    box(w, .17, .19, m, z=.02, bev=.055, seg=5); box(w*1.02, .175, .03, black(), z=.0, bev=.01)
    for y in (-.035, .035): box(w*.7, .025, .02, black(), 0, y, .193, .003)
    box(.03, .03, .015, black(), w/2+.01, 0, .13, .005); cyl(.018, .02, black(), 0, -.08, .06, rot=RT)
    if bread: soft(w*.5, .02, .12, paint('#c98a45', .8), 0, .035, .14)
def fan(c='#6fa39a', r=.14):
    m = paint(c, .3, coat=.5, bump=0); cyl(r*.6, .03, m, z=0, r2=r*.45, bev=.01); cyl(.015, r*1.2, m, z=.02)
    with At(0, 0, r*1.7):
        cyl(r*.25, .1, m, 0, .08, 0, rot=RT)
        for i in range(4):
            with At(ry=i*pi/2): soft(r*.45, .015, r*.75, brass(), 0, -.02, r*.12, (0, 0, .5))
        for k in (1, .7, .4): torus(r*k, .0035, chrome(), 0, -.05, 0, RT)
        torus(r, .005, chrome(), 0, .01, 0, RT)
        for i in range(12): a = i*pi/6; tube([(0, -.06, 0), (r*.7*math.cos(a), -.055, r*.7*math.sin(a)), (r*math.cos(a), 0, r*math.sin(a))], .0025, chrome())
def tv_small(c='#c9824a', w=.4, screen=True):
    box(w, .3, w*.78, paint(c, .4, coat=.3), z=.05, bev=.035, seg=4); box(w*.62, .02, w*.56, black(), -w*.12, -.15, w*.17, .04, seg=4)
    soft(w*.55, .05, w*.48, paint('#39443f', .12, coat=1., bump=0), -w*.12, -.145, w*.21, r=.5)
    for z in (.62, .42): cyl(w*.07, .03, brass(), w*.36, -.15, w*z, rot=RT)
    for s in (-1, 1): cyl(.004, .38, chrome(), s*.02, .0, w*.83, rot=(0, s*.55, 0)); cyl(.012, .06, black(), s*w*.3, 0, 0)
def gramophone():
    box(.32, .32, .16, walnut(), bev=.012); cyl(.14, .015, black(), z=.16)
    tube([(.1, .1, .16), (.12, .12, .3), (.05, .05, .36)], .014, brass())
    lathe([(.015, 0), (.03, .1), (.07, .2), (.15, .28), (.22, .31)], brass(), .05, .05, .34, (-.9, -.2, 0), solid=.004)
def typewriter(c='#3f6d5b'):
    m = paint(c, .35, coat=.4, bump=.03); prism([(0, 0), (.32, 0), (.32, .06), (.17, .14), (0, .14)], .34, m, .17, -.2, 0, (0, 0, pi/2), .015)
    cyl(.025, .4, black(), -.2, .1, .17, rot=(0, pi/2, 0))
    for r in range(3):
        for i in range(9): cyl(.011, .012, paint('#efe4cc', .4), -.13+i*.032+r*.01, -.15+r*.045, .075+r*.018, seg=14)
    box(.24, .002, .2, paint('#f4ecd8', .8), 0, .12, .18, 0, (-.2, 0, 0))
def jar(h=.12, r=.045, fill='#b9a27a', lid=True, seed=0):
    cyl(r, h, glass(), bev=.01); cyl(r*.9, h*.6, paint(fill, .5, var=.5, vs=60, bump=1., bs=120), z=.004)
    if lid: cyl(r*1.03, .018, brass(), z=h)
def carton(w=.3, d=.26, h=.2, c='#b5834f'):
    box(w, d, h, paint(c, .85, var=.15, bump=.2, rnd=.08), bev=.004); box(.045, d*1.003, h*1.003, paint('#d8b884', .5), bev=.004)
def toolcan(c='#a33d2c', seed=1):
    lathe([(.0, 0), (.045, 0), (.045, .11), (.041, .11), (.041, .02), (0, .02)], paint(c, .5, metal=.2, scuff=.5)); r = random.Random(seed)
    for i in range(6):
        a = r.uniform(0, 6.28); t = r.uniform(.1, .28); L = r.uniform(.15, .21)
        with At(.018*math.cos(a), .018*math.sin(a), .02, rz=a, ry=t): screwdriver(L, r.choice(['#d9a02a', '#c23b2b', '#2f7fa0', '#4f8f4a']), up=True)
def screwdriver(L=.2, c='#d9a02a', up=False):
    """along +z if up (handle on top) else lying along x"""
    with At(ry=0 if up else pi/2, z=0 if up else .012):
        cyl(.0035, L*.6, chrome()); cyl(.012, L*.42, paint(c, .25, coat=.6, bump=0), z=L*.58, r2=.0095, seg=10, bev=.004)
def mug(c='#3e7c8c', h=.095, r=.042):
    lathe([(0, 0), (r*.9, 0), (r, .01), (r, h), (r*.88, h), (r*.86, .012), (0, .012)], paint(c, .25, coat=.6, var=.06, bump=0)); torus(h*.3, .007, paint(c, .25, coat=.6, var=.06, bump=0), r+.012, 0, h*.52, RT, 24, 8)
    cyl(r*.86, .004, paint('#3a1d0e', .15), z=h*.8, bev=0)
def desklamp(c='#2f6d5e', reach=.34, h=.42, on=60, tilt=.35, spot=115, col='#ffb765'):
    """anglepoise; shade points down, head hangs at (-reach,..)"""
    m = paint(c, .3, coat=.5, bump=0, var=.05); cyl(.085, .025, m, bev=.01)
    e = (.1, 0, h*.62); hd = (-reach, -.02, h+.06)
    tube([(0, 0, .02), e], .009, brass(), False); tube([e, hd], .009, brass(), False); sph(.017, m, *e); sph(.015, m, *hd)
    with At(*hd, ry=tilt):
        lathe([(.02, .03), (.04, .025), (.055, -.01), (.105, -.12), (.112, -.125)], m, solid=.004); sph(.034, emit('#ffd9a0', 14), 0, 0, -.085)
        if on: light('SPOT', (0, 0, -.1), on, col, .04, (0, 0, -1), spot, .7)
def tablelamp(c='#c96b3a', shc='#ffcf8a', h=.3, r=.13, on=18, s=1.4, col='#ffb060'):
    lathe([(0, 0), (.06, 0), (.065, .015), (.03, .04), (.055, .1), (.05, .15), (.015, .2), (.012, h), (0, h)], paint(c, .25, coat=.6, var=.1, bump=0))
    lathe([(r, 0), (r*.62, r*1.35)], shade(shc, s), z=h-.03, solid=.003)
    for zz, k in ((0, 1), (r*1.35, .62)): torus(r*k, .004, brass(), z=h-.03+zz)
    if on: light('POINT', (0, 0, h+.06), on, col, .05)
def books(w, hmax=.24, d=.17, seed=0, pal=('#a33b2c', '#2f6f78', '#d79a35', '#4d6b3c', '#6a3d5e', '#e2d3ae', '#2b3a5e', '#c4693a'), lean=True):
    r = random.Random(seed); x = -w/2
    while x < w/2-.02:
        t = r.uniform(.018, .045); h = hmax*r.uniform(.68, 1); c = r.choice(pal)
        if x+t > w/2: break
        m = paint(c, .6, rnd=.12); an = 0
        if lean and x+t+.07 > w/2: an = -.22; x += .02
        box(t, d*r.uniform(.85, 1), h, m, x+t/2, 0, 0, .004, (0, an, 0))
        if r.random() < .6:
            for zz in (.15, .8): box(t*1.02, .004, h*.03, brass(), x+t/2+an*h*zz*-1*-1, -d*.5, h*zz, 0, (0, an, 0))
        x += t+.001
def frame(w, h, mat, fr=None, t=.03, mat2=None):
    """picture centred at origin on a wall behind (y=0)"""
    fr = fr or walnut(); box(w, .01, h, paint('#efe6d2', .8), 0, -.005, -h/2, 0)
    pic(w-.0*t, h-.0*t, mat, 0, -.012, 0)
    for s in (-1, 1): box(t, .03, h+2*t, fr, s*(w/2+t/2), -.015, -h/2-t, .005); box(w, .03, t, fr, 0, -.015, s*(h/2+t/2)-t/2, .005)
def plant(h=.5, pot='#c4693a', n=14, seed=0, leaf='#3f7a45', r=.12, wide=.18, L=None):
    rr = random.Random(seed); lathe([(0, 0), (r*.72, 0), (r, r*1.5), (r*1.1, r*1.5), (r*1.1, r*1.8), (r*.95, r*1.8), (r*.9, r*1.4), (0, r*1.4)], paint(pot, .6, var=.15)); cyl(r*.9, .01, paint('#2b1a12', .95, bump=1.), z=r*1.45, bev=0)
    for i in range(n):
        a = i*2.399+rr.uniform(-.3, .3); H = h*rr.uniform(.6, 1.05); o = wide*rr.uniform(.6, 1.3)*(1+.5*(i/n)); wd = H*rr.uniform(.16, .24)
        def fn(u, v, a=a, H=H, o=o, wd=wd):
            x = o*(v**1.7)*1.6; z = H*math.sin(min(v*1.75, pi*.62)); ww = wd*math.sin(pi*min(1, v*.94+.05))**.8*(u-.5); z -= abs(u-.5)*wd*.5
            return (x*math.cos(a)-ww*math.sin(a), x*math.sin(a)+ww*math.cos(a), r*1.4+z)
        sheet(fn, 4, 10, paint(leaf, .4, var=.25, vs=8, bump=.1, rnd=.25), sub=1)
def chair(c1='#8a4f28', c2='#bf7c42', seat=None, h=.45, back=.46, w=.42):
    """wooden chair; sitter faces -y, back at +y"""
    m = wood(c1, c2, 'z'); mx = wood(c1, c2, 'x')
    box(w, w, .035, seat or mx, z=h-.035, bev=.014, seg=3)
    if seat: soft(w*.94, w*.94, .05, seat, z=h-.01)
    for s in (-1, 1):
        cyl(.018, h-.03, m, s*w*.41, -w*.4, 0, r2=.02); box(.032, .032, h+back, m, s*w*.43, w*.44, 0, .01, (-.06, 0, 0))
        cyl(.01, w*.8, m, s*w*.41, w*.4, h*.42, rot=(pi/2, 0, 0))
    for zz, hh in ((.95, .09), (.55, .06), (.25, .045)): box(w*.84, .02, hh, mx, 0, w*.44+(h+back*zz)*.06, h+back*zz-hh/2, .008, (-.06, 0, 0))
    cyl(.01, w*.8, mx, -w*.4, -w*.4, h*.55, rot=(0, pi/2, 0))
def window(w, h, view, z=1.0, fr=None, em=1., panes=(2, 2), sill=True, depth=.14, curtains=None, vscale=1.25):
    """window in a wall whose room face is y=0; opening cut must be left by the wall (use wall_with_hole)."""
    fr = fr or paint('#e9dcc0', .5, scuff=.2); t = .05
    with At(0, 0, z+h/2):
        for s in (-1, 1): box(t, depth, h+2*t, fr, s*(w/2+t/2), depth/2-.03, -h/2-t, .006); box(w, depth, t, fr, 0, depth/2-.03, s*(h/2+t/2)-t/2, .006)
        for i in range(1, panes[0]): box(.03, .03, h, fr, -w/2+w*i/panes[0], .05, -h/2, .004)
        for j in range(1, panes[1]): box(w, .03, .03, fr, 0, .05, -h/2+h*j/panes[1]-.015, .004)
        box(w, .003, h, glass(a=.03), 0, .06, -h/2, 0)
        for vw in ([] if not view else [view] if isinstance(view, str) else view):   # path or [(path, em, tag), ...]
            vp, ve, vt = (vw, em, _tags[-1]) if isinstance(vw, str) else vw
            with Tag(vt): pic(w*vscale, h*vscale, image(vp, ve), 0, .3, 0).visible_shadow = False
        if sill: box(w+.24, .16, .035, fr, 0, -.06, -h/2-t-.02, .01)
        if curtains:
            for s in (-1, 1): curtain(.34*w, h+.32, curtains, s*(w/2+.03), -.09, -h/2-.18, seed=s)
            cyl(.012, w*1.75, brass(), -w*.875, -.09, h/2+.15, rot=(0, pi/2, 0))
            for s in (-1, 1): sph(.024, brass(), s*w*.875, -.09, h/2+.15)
def curtain(w, h, mat, x=0, y=0, z=0, folds=6, amp=.028, seed=0, rot=(0, 0, 0)):
    sheet(lambda u, v: ((u-.5)*w*(1-.10*math.sin(pi*v)), amp*math.sin(u*folds*6.28+seed+.6*nz(u*3, v*2, seed))*(1.1-.45*v)+.012*nz(u*9, v*3, seed), v*h), 72, 14, mat, .004, x, y, z, rot)
def wall_hole(x0, x1, h, holes, mat, y=0, t=.12, z0=0):
    """wall in the xz plane from x0..x1, room face at y=0, with rectangular holes (cx,w,z,h)"""
    xs = sorted({x0, x1, *[c-w/2 for c, w, _, _ in holes], *[c+w/2 for c, w, _, _ in holes]})
    for a, b in zip(xs, xs[1:]):
        m = (a+b)/2; zs = [(z0, h)]
        for c, w, z, hh in holes:
            if abs(m-c) < w/2: zs = [q for p in zs for q in ((p[0], min(p[1], z)), (max(p[0], z+hh), p[1])) if q[1]-q[0] > 1e-3]
        for p, q in zs: _wallseg(a, b, p, q, mat, y, t)
def _wallseg(a, b, p, q, mat, y, t):
    bm = bmesh.new(); v = [bm.verts.new(c) for c in [(a, y, p), (b, y, p), (b, y, q), (a, y, q), (a, y+t, p), (b, y+t, p), (b, y+t, q), (a, y+t, q)]]
    for f in ((0, 1, 2, 3), (5, 4, 7, 6), (4, 0, 3, 7), (1, 5, 6, 2), (3, 2, 6, 7), (4, 5, 1, 0)): bm.faces.new([v[i] for i in f])
    _obj(bm, mat, (0, 0, 0), (0, 0, 0), smooth=False)
def slab(x0, x1, y0, y1, z, mat, t=.05):
    bm = bmesh.new(); v = [bm.verts.new((x, y, zz)) for zz in (z-t, z) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
    for f in ((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)): bm.faces.new([v[i] for i in f])
    return _obj(bm, mat, (0, 0, 0), (0, 0, 0), smooth=False)
def door(w=.9, h=2.05, c='#3f6b5c', panel=4, knob=1, mat=None, frame_c='#e2d2b0', glass_top=None):
    """door leaf in a wall (y=0 is wall face)"""
    m = mat or paint(c, .4, scuff=.35, var=.1); f = paint(frame_c, .5, scuff=.3)
    for s in (-1, 1): box(.09, .05, h+.09, f, s*(w/2+.045), -.01, 0, .01)
    box(w+.24, .06, .1, f, 0, -.015, h, .012); box(w, .04, h, m, 0, .015, 0, .004)
    rows = [(0.12, .72), (.95, h-1.07)]
    for zz, hh in rows:
        if glass_top and zz > .5: box(w*.74, .02, hh, glass_top, 0, -.01, zz, .004); continue
        for s in (-1, 1): box(w*.33, .02, hh, m, s*w*.21, -.012, zz, .012, seg=3)
    sph(.03, brass(), knob*w*.42, -.05, .98); cyl(.03, .01, brass(), knob*w*.42, -.005, .98, rot=RT)
def skirting(x0, x1, mat, y=0, h=.12):
    box(x1-x0, .025, h, mat, (x0+x1)/2, y-.012, 0, .008); box(x1-x0, .035, .018, mat, (x0+x1)/2, y-.017, h-.01, .006)
def rug(w, d, c1, c2, c3='#e8d3a0', x=0, y=0, oval=False):
    if oval:
        for k, c in ((1, c1), (.86, c3), (.8, c2), (.5, c3), (.44, c1)): lathe([(0, .012), (w/2*k, .012), (w/2*k+.01, 0)], fabric(c, weave=90, bump=.8), x, y, (1-k)*.006).scale = (1, d/w, 1)
    else:
        box(w, d, .012, fabric(c1, weave=90, bump=.8), x, y, 0, .004)
        box(w*.9, d*.86, .002, fabric(c3, weave=90, bump=.8), x, y, .012, 0); box(w*.87, d*.82, .002, fabric(c2, c1, stripes=.16, weave=90, bump=.8), x, y, .0135, 0)
def pendant(z0, zc, c='#d98a2c', r=.2, on=60, col='#ffb765', bs=.5, beamz=.0, size=.07, lt=None):
    """hanging lamp at local xy origin: rim height z0, ceiling zc"""
    tube([(0, 0, zc), (0, 0, z0+r*.95)], .006, black(), False)
    lathe([(.02, r*1.0), (.045, r*.98), (.05, r*.8), (r*.55, r*.66), (r*.88, r*.32), (r, 0)], paint(c, .3, coat=.5, bump=0, var=.06), z=z0, solid=.006); torus(r, .006, brass(), z=z0)
    with Tag(lt or _tags[-1]): _pend_lit(z0, r, on, col, bs, beamz, size)
def _pend_lit(z0, r, on, col, bs, beamz, size):
    lathe([(.052, r*.76), (r*.53, r*.63), (r*.86, r*.3), (r*.975, .004)], emit('#ffd08a', 1.3), z=z0); sph(.05, emit('#ffe6bd', 12), z=z0+r*.28)
    light('POINT', (0, 0, z0+r*.18), on, col, size)
    if bs: lathe([(r*2.9, beamz), (r*.97, z0)], beam(col, bs, beamz, z0))
def _rr(w, h, r, k=8):
    r = min(r, w/2-1e-4, h/2-1e-4); p = []
    for cx, cy, a0 in ((w/2-r, h/2-r, 0), (-w/2+r, h/2-r, pi/2), (-w/2+r, -h/2+r, pi), (w/2-r, -h/2+r, 1.5*pi)):
        for i in range(k+1): a = a0+pi/2*i/k; p.append((cx+r*math.cos(a), cy+r*math.sin(a)))
    return p
def ringframe(w, h, r, w2, h2, r2, d, mat, x=0, y=0, z=0, ox=0, oz=0, bev=.006, rot=(0, 0, 0)):
    """rounded rectangular frame in xz plane, centre (x,y,z), thickness d toward +y, opening w2 x h2 offset (ox,oz)"""
    A = _rr(w, h, r); B = [(a+ox, b+oz) for a, b in _rr(w2, h2, r2)]; n = len(A); bm = bmesh.new()
    v = [[bm.verts.new((a, yy, b)) for a, b in P_] for P_ in (A, B) for yy in (0, d)]
    A0, A1, B0, B1 = v
    for i in range(n):
        j = (i+1) % n; bm.faces.new((A0[i], A0[j], B0[j], B0[i])); bm.faces.new((A1[j], A1[i], B1[i], B1[j])); bm.faces.new((A0[j], A0[i], A1[i], A1[j])); bm.faces.new((B0[i], B0[j], B1[j], B1[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return _obj(bm, mat, (x, y, z), rot, bev)
def panel_rr(w, h, r, d, mat, x=0, y=0, z=0, bev=.004): return prism(_rr(w, h, r), d, mat, x, y, z, bev=bev)

def cabinet(w, h, d, mat, x=0, z=0, doors=2, drawers=0, top=None, knob=None):
    """wall/base cabinet with back at y=0, fronts at y=-d"""
    with At(x, 0, z):
        box(w, d, h, mat, 0, -d/2, 0, .006); dh = .16 if drawers else 0
        for i in range(doors):
            cw = w/doors; cx = -w/2+cw*(i+.5)
            box(cw-.02, .022, h-dh-.03, mat, cx, -d-.008, .015, .01, seg=3)
            ringframe(cw-.03, h-dh-.04, .012, cw-.13, h-dh-.14, .012, .012, mat, cx, -d-.027, (h-dh)/2, bev=.004)
            sph(.016, knob or brass(), cx+(cw/2-.05)*(1 if i % 2 == 0 else -1), -d-.045, (h-dh)*(.85 if top else .15))
        for i in range(drawers):
            cw = w/drawers; cx = -w/2+cw*(i+.5); box(cw-.02, .022, dh-.02, mat, cx, -d-.008, h-dh+.005, .01, seg=3); sph(.016, knob or brass(), cx, -d-.035, h-dh/2)
        if top: box(w+.02, d+.06, .045, top, 0, -d/2-.02, h, .012, seg=3)
def pot(c='#d9582e', r=.13, h=.15, lid=True, ladle=True):
    m = paint(c, .22, coat=.8, var=.06, bump=0); lathe([(0, 0), (r*.96, 0), (r, .015), (r, h), (r*1.04, h+.006), (r*.95, h+.006), (r*.94, .012), (0, .012)], m)
    for s in (-1, 1): tube([(s*r, -.035, h*.75), (s*(r+.045), -.03, h*.78), (s*(r+.045), .03, h*.78), (s*r, .035, h*.75)], .009, m)
    if lid: 
        with At(.0, .03, h+.01, rx=.10): lathe([(r*1.03, 0), (r*.98, .012), (r*.5, .04), (.0, .048)], m); sph(.02, black(), 0, 0, .062)
    if ladle: tube([(-.03, -r*.6, h*.7), (-.07, -r*1.0, h+.07), (-.11, -r*1.3, h+.17)], .007, chrome())
def kettle(c='#3f8a84'):
    m = paint(c, .22, coat=.8, var=.05, bump=0); lathe([(0, 0), (.095, 0), (.1, .02), (.085, .09), (.045, .125), (.0, .13)], m); sph(.013, black(), 0, 0, .14); tube([(.08, 0, .05), (.13, 0, .08), (.15, 0, .125)], .013, m); tube([(-.06, 0, .11), (-.05, 0, .2), (.05, 0, .2), (.06, 0, .11)], .008, black())
def bowl(c='#e9e0cc', r=.085, soup='#d98a2f'):
    lathe([(0, 0), (r*.45, 0), (r*.5, .008), (r*.95, .055), (r, .06), (r*.93, .058), (r*.45, .014), (0, .012)], paint(c, .25, coat=.6, var=.05, bump=0)); lathe([(0, 0), (r*.83, 0)], paint(soup, .2, var=.4, vs=40), z=.045)
def balloon(c, r=.14, L=.9):
    m = paint(c, .18, coat=.8, var=.05, bump=0); lathe([(0, -r*1.25), (r*.12, -r*1.2), (r*.55, -r*.75), (r*.93, -r*.15), (r, r*.25), (r*.78, r*.8), (r*.35, r*1.08), (0, r*1.13)], m); tube([(0, 0, -r*1.22), (.03, 0, -L*.5), (0, .02, -L)], .0022, paint('#f0e8d8'))
def bunting(pts, cols, n=12, s=.13):
    P0 = [Vector(p) for p in pts]
    def at(t): a, b, c = P0; return a*(1-t)**2+b*2*t*(1-t)+c*t*t
    tube([tuple(at(i/12)) for i in range(13)], .004, paint('#f0e8d8'))
    for i in range(n):
        p = at((i+.5)/n); prism([(-s/2, 0), (s/2, 0), (0, -s*1.15)], .004, fabric(cols[i % len(cols)]), p.x, p.y-.002, p.z, bev=0)
def cake(lit=True):
    lathe([(0, 0), (.17, 0), (.175, .012), (0, .012)], paint('#f2ead8', .25, coat=.5)); lathe([(0, 0), (.125, 0), (.13, .01), (.13, .085), (.12, .1), (0, .1)], paint('#7a4326', .6, bump=.3), z=.012); lathe([(0, .012), (.118, .012), (.137, 0), (.138, -.03), (.13, -.04)], paint('#fbe6d8', .35, coat=.4), z=.112, solid=.006)
    for i in range(10): a = i*pi/5; sph(.016, paint('#d9352e', .25, coat=.6), .1*math.cos(a), .1*math.sin(a), .135)
    for i in range(3): cyl(.005, .07, paint(('#3f9ad0', '#f2b02e', '#e0588a')[i], .4), -.03+.03*i, (.02, -.02, .015)[i], .12); sph(.008, emit('#ffc04a', 18), -.03+.03*i, (.02, -.02, .015)[i], .205, (1, 1, 1.9))
