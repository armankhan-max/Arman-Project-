from engine import *
NB, KN = 'bedroom_b', 'kitchen_night_w'
# ---------- reusable foregrounds
def inbed(who, emo, col='#d8533c', x=960, y=620, s=1.25, pw=560, look=None, talk=True, pose='sad', f=0.1, lid=None):
    """character lying in bed, seen from the foot of the bed"""
    def g(c, X):
        u = X.u; pillow(c, x, y - 70, pw, 330); a, b, k = seq(emo, u); y0 = y + headh(who) * s; char(c, who, x, y0, s, 'sad', emix(a, b, k), X.T, f, look=look, talk=talkof(who, X.T) if talk else None, legs=None if 0 else 'stand', noarms=True, shadow=False); blanket(c, x, y + 150 * s, 1240 * s / 1.25, 760, col, X.T)
    return g
def bagfx(x, y, k, lvl, gold=1): return lambda c, X: bag_at(c, x, y, k, lv(lvl, X.u), gold, X.T)
def bag_at(c, x, y, k, l, g, t):
    c.drawLine(x, y - 400, x, y - 20, P(INK, 16)); c.drawLine(x, y - 400, x, y - 20, P('#cfd6dc', 7)); c.save(); c.translate(x, y); bag(c, t, l, g, k); c.restore()
def crowd(c, X, n, s, y, emo='smile', x0=100, x1=1820, off=0, **k):
    for i in range(n): char(c, 'x%d' % ((i + off) % 24), lerp(x0, x1, i / max(1, n - 1)), y + (i % 2) * 24, s * (1 - .04 * (i % 2)), k.get('pose', 'idle'), emo, X.T, f=.4 * math.sin(i * 1.7) if 'f' not in k else k['f'], energy=.6)
def sci(a='#1a1448', b='#4a2a86', d='#8a7aff'): return lambda c, X: bokeh(c, X.T, a, b, d)
# ================= HOOK
S('000', 1, 'bedroom_w', cam=(1.0, 960, 540), cam1=(1.12, 700, 620), fin=1.2, fx=lambda c, X: (ringwaves(c, 960, 690, X.T) if X.T > 1.4 else None, glow(c, 960, 690, 200, '#8ad4ff', .6 + .3 * math.sin(X.T * 20))) and at_phone(c, 960, 700, .55, X.T))
def at_phone(c, x, y, k, t):
    c.save(); c.translate(x, y); phone(c, t, True, k=k * 1.6); c.restore()
S('000', 1.1, NB, inbed('gabpj', 'sleep>shock@.42', look=(.6, .1)), blur=6, cam=(1.0, 960, 540), cam1=(1.12, 960, 560), over=lambda c, X: glow(c, 1500, 900, 700, '#8ad4ff', .35 + .2 * math.sin(X.T * 18)))
S('001', 1, 'corridor_w', ch('diallo', 960, s=1.75, hy=430, pose='phone', emo='worry', f=.25), blur=9, cam1=(1.1, 960, 500))
S('001', 1, 'hospital_kid_b', inbed('lina', 'sleep', '#f2b04a', x=960, y=600, s=1.7, talk=False), blur=5, cam=(1.05, 960, 540), cam1=(1.2, 960, 560), fx=lambda c, X: monitorline(c, 1180, 250, 620, X.T))
S('001', .9, 'corridor_w', ch('diallo', 900, s=2.3, hy=470, pose='phone', emo='worry>serious@.5', f=.3), blur=14, cam1=(1.08, 930, 500))
S('002', 1, 'bedroom_w', ch('gabpj', 900, s=1.8, hy=440, pose='phone', emo='worry>confused@.4', f=-.3), blur=8, cam1=(1.08, 900, 470))
S('003', 1, 'corridor_w', ch('diallo', 960, s=2.5, hy=490, pose='phone', emo='serious>sad@.6', f=.2), blur=16, cam1=(1.12, 960, 500))
S('003', .8, 'bedroom_w', ch('gabpj', 960, s=2.7, hy=510, pose='phone', emo='shock>worry@.55', f=-.2), blur=16, cam1=(1.15, 960, 510))
S('004', 1, 'bedroom_w', ch('gabpj', 1080, y=985, s=1.1, pose='sad', emo='worry', f=-.4), cam=(1.35, 1080, 620), cam1=(1.0, 960, 540))
S('005', 1, 'street_w', lambda c, X: crowd(c, X, 9, .82, 930, 'neutral'), ch('gabriel', 960, y=1010, s=1.05, pose='idle>shrug@.4', emo='neutral>smile@.5', f=0), cam1=(1.12, 960, 560))
S('006', 1, lambda c, X: vessel(c, X.T, 18), cam1=(1.05, 960, 540))
S('006', 1.2, lambda c, X: vessel(c, X.T, 16, gold=1), cam1=(1.1, 960, 540), flash=.7, fx=lambda c, X: rbc(c, 960, 540, 190 * (1 + .1 * X.u), X.T * 12, gold=1, t=X.T))
S('007', 1, lambda c, X: (bokeh(c, X.T, '#1a1040', '#6a3a9a', '#ffcf6a'), rays(c, X.T, 960, 540, '#ffe08a', 16, 1300, .3)), ch('gabriel', 960, s=1.5, hy=430, pose='hips', emo='serious>smile@.5', f=0), lit='sci', cam1=(1.12, 960, 480), pre=lambda c, X: dna(c, 960, 600, 2200, 210, X.T, gold=(9, 17, 26, 35), ang=-10, a=.9))
S('008', 1, 'kitchen_s', ch('gabriel', 960, s=2.0, hy=430, pose='card', emo='smile', f=.2, hold=(lambda c, t: flame(c, 0, -8, .8, t), 'front')), blur=9)
S('009', 1, lambda c, X: bokeh(c, X.T, '#0e2040', '#2a5a8a', '#8ad4ff'), fx=lambda c, X: xray(c, 960, 540, 1.5, X.T, 1), cam=(1.0, 960, 540), cam1=(1.12, 960, 540))
S('010', 1, lambda c, X: bokeh(c, X.T, '#3a0e30', '#8a2a4a', '#ff8a8a'), fx=lambda c, X: heart(c, 960, 540, 1.9, X.T))
S('011', 1, 'bedroom_dawn_w', ch('gabpj', 960, y=1000, s=1.18, pose='up', emo='laugh', f=.1), fx=lambda c, X: clockface(c, 380, 300, .62, 4 + X.u * 0, 0), cam1=(1.08, 960, 560))
S('012', 1, 'garden_w', ch('gabriel', 900, s=1.9, hy=450, pose='hips', emo='smug>happy@.4', f=.3), blur=8)
S('013', 1.1, 'hospital_b', inbed('gab44pj', 'closed', '#4aa8c8', s=1.2, talk=False), blur=4, tint=('#1a0a4a', (.0, .25)), cam=(1.0, 960, 540), cam1=(1.18, 960, 580), fx=lambda c, X: monitorline(c, 1240, 240, 560, X.T, flat=smooth(X.u * 1.1)))
S('013', 1, 'surgery_w', ch('camille', 560, s=1.45, hy=470, pose='cover', emo='cry', f=.4), ch('diallo', 1340, s=1.45, hy=440, pose='talk2', emo='scared', f=-.4), blur=7, shake=.25, tint=('#a01030', (.05, .22)))
S('014', 1, 'bedroom_w', fx=lambda c, X: (None if X.u > .97 else clockface(c, 960, 520, 1.9, 3 - X.t * X.t * 5, None)), blur=14, cam=(1, 960, 540), cam1=(1.5, 960, 530), fout=.6, fcol='#fffbe8')
# ================= BIRTH
S('015', 1, 'maternity_w', ch('helene', 1380, y=985, s=1.05, pose='hug', emo='tender', f=-.4), ch('marcel', 520, y=985, s=1.05, pose='heart', emo='tender', f=.5), fin=1.0, fcol='#fffbe8', fx=lambda c, X: baby(c, 1180, 700, .62, 'closed', X.T), cam1=(1.12, 1000, 560))
S('016', 1, 'maternity_c', fx=lambda c, X: baby(c, 960, 480, 1.5, 'closed>neutral@.6'.split('>')[0] if X.u < .6 else 'neutral', X.T), blur=6, cam1=(1.12, 960, 520))
S('016', 1.1, 'maternity_w', ch('nurse', 700, s=1.6, hy=420, pose='give', emo='serious', f=.6, hold=(lambda c, t: (c.drawLine(10, 0, 88, 20, P(INK, 16)), c.drawLine(10, 0, 88, 20, P('#cfd6dc', 7))), 'behind')), blur=6, fx=lambda c, X: baby(c, 1290, 590, 1.15, 'neutral', X.T, look=(-.8, 0)), cam1=(1.1, 1050, 520))
S('016', 1, 'maternity_c', fx=lambda c, X: (baby(c, 960, 470, 1.9, 'neutral', X.T, look=(math.sin(X.T * 2), 0)), [ringwaves(c, 960, 470, X.T, '#ff9a8a')] if 0 else None), blur=12, cam1=(1.15, 960, 450))
S('017', 1, 'maternity_c', fx=lambda c, X: baby(c, 960, 480, 2.0, 'neutral', X.T, yawn=math.sin(math.pi * clamp((X.u - .45) / .42)), look=(-.4, 0)), blur=12, cam1=(1.1, 960, 480))
S('018', 1, 'maternity_w', ch('helene', 1060, s=1.9, hy=440, pose='talk2', emo='worry>shock@.5', f=-.4), blur=8, cam1=(1.08, 1000, 480))
S('019', 1, 'maternity_w', ch('marcel', 900, s=1.9, hy=450, pose='up>hips@.45', emo='laugh>smug@.5', f=.25), blur=8, cam1=(1.1, 920, 480), shake=.12, shd=3)
S('020', 1, 'maternity_w', ch('marcel', 960, s=2.4, hy=500, pose='heart', emo='tender>smile@.4', f=.2), blur=12, cam=(1.0, 960, 540), cam1=(1.18, 960, 500))
S('020', .9, 'maternity_w', ch('marcel', 860, s=1.7, hy=420, pose='hug', emo='tender', f=.35), blur=8, fx=lambda c, X: baby(c, 1130, 640, .95, 'closed' if X.u < .4 else 'smile', X.T), cam1=(1.12, 980, 500))
S('021', .8, 'maternity_c', fx=lambda c, X: baby(c, 960, 500, 1.6, 'closed', X.T), blur=8, cam=(1.0, 960, 540), cam1=(2.6, 960, 400), xf=.3)
S('021', 1.2, lambda c, X: (bokeh(c, X.T, '#14204a', '#2a5a8a', '#6ae0ff'), [rbc(c, 200 + i * 380, 240 + 560 * (i % 2) + 30 * math.sin(X.T + i), 150, i * 40, '#e87a9a') for i in range(5)]), fx=lambda c, X: (shape(c, ell(960, 540, 330, 310), '#8a6ad8', 14, sh=ell(1080, 700, 330, 220)), dna(c, 960, 540, 430, 90, X.T, turns=1.2, n=18, r=13)), cam=(1.0, 960, 540), cam1=(1.7, 960, 540), xf=.5)
S('022', 1, lambda c, X: bokeh(c, X.T), fx=lambda c, X: dna(c, 960, 540, 2500, 190, X.T, ang=-8), cam=(1.25, 760, 540), cam1=(1.05, 1100, 540), xf=.4)
S('022', 1.1, lambda c, X: (bokeh(c, X.T, '#1a1448', '#4a2a86', '#ffb08a'), dna(c, 960, 640, 2300, 150, X.T, ang=0, a=.75)), ch('helene', 480, s=1.45, hy=420, pose='heart', emo='smile', f=.4), ch('x4', 1440, s=1.5, hy=400, pose='hips', emo='smile', f=-.4), lit='sci', fx=lambda c, X: baby(c, 960, 560, .9, 'smile', X.T))
S('023', 1, sci('#1a1a50', '#3a3a9a', '#8ad4ff'), fx=lambda c, X: (beads(c, X.T, 330, seed=2), beads(c, X.T, 560, odd=(9, 12), seed=3, appear=smooth((X.u - .35) * 5)), beads(c, X.T, 790, seed=4, sp=48)), cam1=(1.1, 960, 560))
S('023', 1, sci('#1a1a50', '#3a3a9a', '#ffd86a'), fx=lambda c, X: beads(c, X.T, 540, odd=(4, 7, 10, 14, 18, 22), k=1.9, sp=90, seed=3), cam1=(1.08, 960, 540))
S('024', 1, lambda c, X: (bokeh(c, X.T, '#142a4a', '#2a6a8a', '#8affd8')), fx=lambda c, X: (dna(c, 960, 300, 1900, 90, X.T, ang=0, n=36), [miniface(c, 330 + i * 315, 720, 95, i + 1, X.T, 'smile') for i in range(5)]))
S('024', .8, 'hospital_w', ch('x7', 960, s=1.7, hy=430, pose='belly', emo='pain', f=.2), blur=9, tint=('#2a1a6a', .12))
S('025', 1, lambda c, X: (bokeh(c, X.T, '#241040', '#7a3a7a', '#ffd86a'), rays(c, X.T, 960, 540, '#ffd86a', 18, 1300, .28)), fx=lambda c, X: (dna(c, 960, 540, 2300, 200, X.T, gold=(21, 22) if X.u < .5 else (17, 19, 21, 23, 25), ang=-6)), cam=(1.0, 960, 540), cam1=(1.3, 960, 540), flash=.4)
S('026', 1, lambda c, X: (bokeh(c, X.T, '#241040', '#8a3a6a', '#ffd86a'), rays(c, X.T, 960, 500, '#ffd86a', 18, 1300, .35, 16)), fx=lambda c, X: (baby(c, 960, 470, 1.35, 'smile' if X.u < .5 else 'laugh', X.T), [shape(c, star(960 + math.cos(i * 1.257 - 1.57) * 560, 540 + math.sin(i * 1.257 - 1.57) * 380, 95 * pop(X.u, .12 + i * .14), X.T * .6 + i), '#ffd23f', 9, sh=ell(980 + math.cos(i * 1.257 - 1.57) * 560, 600 + math.sin(i * 1.257 - 1.57) * 380, 90, 50), shade='#f0a020') for i in range(5) if X.u > .12 + i * .14]))
P8 = [(2.35, 48.8), (-74, 40), (139, 35), (-46, -23), (31, 30), (77, 28), (151, -33), (-99, 19)]
S('027', 1, lambda c, X: (full(c, rad(960, 540, 1200, ['#2a2070', '#0a0828'])), stars(c, X.T)), fx=lambda c, X: globe(c, 960, 540, 390, -30 + X.t * 26, 16, True, [(a, b, '#ffd23f', 1.4) for a, b in P8], X.T), cam1=(1.1, 960, 540))
def eight(c, X):
    t = X.T
    for i in range(3): char(c, 'x%d' % (i + 2), 700 + i * 260, 900, .98, 'idle', ['smile', 'happy', 'laugh'][i], t, f=.3 * (1 - i), shadow=False)
    p = path(('M', 330, 830), ('L', 300, 1300), ('L', 1620, 1300), ('L', 1590, 830), close=True); shape(c, p, '#f0dcc8', 9, sh=ell(1500, 1100, 420, 400)); shape(c, ell(960, 830, 632, 116), '#fff2e0', 9)
    for a, b in ((620, 810), (900, 770), (1180, 790), (1370, 840), (760, 880)): shape(c, ell(a, b, 78, 20), '#ffffff', 6); shape(c, ell(a, b - 8, 40, 11), ['#e8593b', '#7ac85a', '#ffc04a', '#c86ad8', '#e8a04a'][int(a) % 5], 5)
    shape(c, rr(1010, 730, 26, 80, 8), '#ffffff', 6); flame(c, 1023, 728, .34, t); glow(c, 1023, 690, 260, '#ffd070', .5)
S('027', 1.4, 'restaurant_w', eight, front=lambda c, X: [char(c, w, x, y, s, p, e, X.T, f=f, shadow=False) for w, x, y, s, p, e, f in (('x9', 330, 1130, 1.15, 'talk2', 'happy', .5), ('x10', 1590, 1130, 1.15, 'hips', 'smile', -.5), ('x12', 90, 1300, 1.3, 'idle', 'laugh', .5), ('x15', 1830, 1300, 1.3, 'talk', 'happy', -.5))] and None, cam=(1.0, 960, 540), cam1=(1.1, 960, 560), fx=lambda c, X: char(c, 'gabriel', 960, 1430, 1.15, 'wave', 'happy', X.T, f=0, shadow=False), fout=.5)
# ================= PAIN
def smoke(c, x, y, t, n=9, col='#5a5070', a=.45):
    for i in range(n): ph = (t * .35 + i / n) % 1; c.drawCircle(x + 50 * math.sin(i * 2 + t) * ph, y - ph * 480, 26 + ph * 80, P(col, a=a * (1 - ph) * min(1, ph * 6)))
S('028', 1, 'kitchen_w', ch('helene', 1500, y=965, s=1.0, pose='hold', emo='smile', f=.4), ch('gabkid', 1020, y=985, s=1.2, pose='idle', emo='smile', f=.4), fin=.6, fx=lambda c, X: smoke(c, 1190, 560, X.T), cam1=(1.12, 1100, 570))
S('029', 1, 'kitchen_t', ch('helene', 960, s=1.95, hy=450, pose='talk>look@.55', emo='smile>worry@.35', f='.5>-.5@.4'), blur=8)
def handfire(c, t): flame(c, 0, -26, 1.0, t); glow(c, 0, -90, 260, '#ff9a3a', .6)
S('030', 1, 'kitchen_s', ch('gabkid', 820, s=2.1, hy=470, pose='give', emo='neutral>confused@.35', f=.4, look='.9,.4>.1,0@.45', hold=(handfire, 'front')), blur=8, fx=lambda c, X: smoke(c, 1190, 420, X.T, a=.3), cam1=(1.08, 940, 500))
S('031', 1, 'kitchen_t', ch('helene', 960, s=2.3, hy=480, pose='reach', emo='shock>scared@.4', f=.4), blur=12, shake=.5, shd=2, cam=(1.12, 960, 500), cam1=(1.2, 960, 490))
S('032', .55, 'kitchen_w', ch('gabkid', 1180, s=2.0, hy=600, pose='talk', emo='confused', f=-.5, look=(-.8, -.6)), ch('helene', 640, s=1.7, hy=440, pose='pray', emo='cry', f=.5, look=(.7, .5)), blur=8)
S('032', .6, 'kitchen_s', ch('gabkid', 960, s=2.7, hy=520, pose='shrug', emo='smile', f=-.3), blur=13)
S('033', 1, 'kitchen_w', ch('helene', 740, y=990, s=1.1, pose='hug', emo='cry', f=.5), ch('gabkid', 985, y=1000, s=1.2, pose='idle', emo='confused', f=-.4), cam=(1.3, 860, 650), cam1=(1.08, 900, 580), tint=('#2a1a6a', (0, .2)))
def sparkles(c, X, x, y, w, h, n=16, col='#ffe08a'):
    R = random.Random(12)
    for i in range(n): ph = (X.T * .4 + R.random()) % 1; px, py = x + R.uniform(-w, w), y + R.uniform(-h, h) - ph * 80; c.drawPath(star(px, py, 16 * math.sin(ph * math.pi), X.T, 4, .28), P(col, a=.95))
S('034', 1, 'scotland_w', ch('jo', 1100, y=990, s=1.1, pose='wave', emo='happy', f=-.2), cam=(1.0, 960, 540), cam1=(1.14, 1050, 600), xf=.4)
S('034', .9, 'scotland_w', ch('jo', 960, s=2.1, hy=460, pose='idle>shrug@.45', emo='smile>confused@.5', f=.2), blur=9)
S('035', 1, 'cabinet_w', ch('jo', 700, s=1.6, hy=440, pose='card', emo='smile', f=.4), ch('radio', 1300, s=1.65, hy=410, pose='think', emo='confused>shock@.5', f=-.5), blur=6, fx=lambda c, X: sparkles(c, X, 860, 420, 90, 90))
S('035', .8, 'scotland_w', ch('jo', 960, s=2.2, hy=470, pose='heart', emo='closed>smile@.5', f=.1), blur=9, fx=lambda c, X: sparkles(c, X, 960, 500, 600, 330))
S('036', 1, sci('#1a1448', '#4a2a86', '#ffb08a'), fx=lambda c, X: (dna(c, 960, 540, 2300, 190, X.T, ang=-6, gap=.5), glow(c, 960, 540, 260, '#ff8a6a', .3 + .2 * math.sin(X.T * 4))), cam=(1.0, 960, 540), cam1=(1.35, 960, 540))
S('036', 1.1, sci('#1a2448', '#2a4a86', '#8affc8'), fx=lambda c, X: knob(c, 960, 540, 1.7, lerp(.95, .06, smooth((X.u - .15) * 1.6)), X.T))
S('037', 1, 'garden_w', ch('marcel', 480, y=985, s=1.0, pose='up', emo='happy', f=.2), ch('gabkid', 960, y=985, s=1.2, pose='up', emo='laugh', f=0), ch('helene', 1420, y=985, s=1.0, pose='up', emo='happy', f=-.2), cam1=(1.1, 960, 580))
S('037', .8, 'cabinet_w', ch('radio', 1330, s=1.6, hy=430, pose='shrug', emo='confused', f=-.4), ch('gabkid', 700, s=2.0, hy=560, pose='hips', emo='smug', f=.4), blur=7)
S('038', .9, lambda c, X: bokeh(c, X.T, '#141448', '#3a3a7a', '#ff9a8a'), fx=lambda c, X: house(c, 960, 900, 1.65, X.T, alarm=0 if X.u < .3 else 1, fire=1), cam1=(1.06, 960, 560), shake=.1)
S('039', 1, lambda c, X: (bokeh(c, X.T, '#0c1038', '#2a2a6a', '#6a7ae0', 14), stars(c, X.T, 60)), fx=lambda c, X: (house(c, 960, 900, 1.65, X.T, dark=1, fire=X.u > .5), smoke(c, 1160, 560, X.T) if X.u > .5 else None), cam=(1.0, 960, 560), cam1=(1.15, 960, 620))
S('040', .9, 'salon_w', ch('marcel', 660, s=1.7, hy=420, pose='talk', emo='serious>tender@.5', f=.45), ch('gabkid', 1230, s=1.95, hy=590, pose='idle', emo='neutral', f=-.5, look=(-.8, -.6)), blur=6)
S('040', .8, 'salon_w', ch('marcel', 960, s=2.4, hy=500, pose='point>talk@.5', emo='serious', f=.35), blur=13)
S('041', .9, 'bathroom_w', ch('gabkid', 960, s=2.3, hy=500, pose='look', emo='serious>smile@.6', f=.05, look=(0, .9)), blur=6)
S('041', .9, 'salon_w', ch('marcel', 960, s=2.6, hy=510, pose='heart', emo='tender', f=.35), blur=14, cam1=(1.12, 960, 500))
S('042', 1, 'salon_w', ch('gabkid', 960, s=2.7, hy=520, pose='heart', emo='smile>happy@.4', f=-.35, look=(-.6, -.5)), blur=13)
S('043', 1, 'salon_w', ch('marcel', 860, y=1000, s=1.15, pose='hug', emo='tender', f=.4), ch('gabkid', 1085, y=1010, s=1.2, pose='hug', emo='smile', f=-.4), cam=(1.4, 960, 640), cam1=(1.0, 960, 540), tint=('#0a0a3a', (0, .45)), fout=.6)
# ================= BONES
S('044', .8, 'garden_t', ch('gabkid', 1030, y=640, s=1.15, pose='wave>up@.5', emo='laugh>shock@.55', f=.2, tilt=(0, 14)), cam=(1.05, 960, 520), cam1=(1.15, 1000, 480), fin=.4)
S('044', .8, 'garden_t', ch('gabkid', (1000, 900), y=(420, 1560), s=1.35, pose='up', emo='scared', f=.1, rot=(-20, 330), lin=1), bs=1.15, by=-60, shake=.4, fx=lambda c, X: [c.drawLine(200 + i * 137 % 1600, (i * 211 - X.t * 2600) % 1300 - 100, 200 + i * 137 % 1600, (i * 211 - X.t * 2600) % 1300 + 90, P('#ffffff', 7, .55)) for i in range(16)] and None)
S('045', 1, 'garden_w', ch('helene', 960, s=2.2, hy=480, pose='cover', emo='scared', f=.2), blur=11, shake=.9, shd=2.5, cam=(1.1, 960, 520), cam1=(1.25, 960, 500))
def dustcloud(c, X, x, y):
    for i in range(12): a = i * .52; r = 90 + 380 * (1 - math.exp(-X.t * 1.4)); c.drawCircle(x + math.cos(a) * r, y - abs(math.sin(a)) * r * .35, 95 * math.exp(-X.t * .7), P('#e8d8b8', a=.8 * math.exp(-X.t * .9)))
S('046', .7, 'garden_broken_b', ch('gabkid', 1000, y=930, s=1.75, pose='up', emo='laugh', f=.1), fx=lambda c, X: dustcloud(c, X, 1000, 930), cam1=(1.08, 980, 600))
S('046', .9, 'garden_broken_b', ch('gabkid', 960, s=2.5, hy=480, pose='shrug', emo='worry>smile@.6', f=-.3, look='-.6,.8>-.4,0@.4'), blur=6)
S('047', 1, 'cabinet_x', ch('radio', 560, s=1.5, hy=520, pose='think', emo='confused>shock@.55', f=.6), blur=2, pre=lambda c, X: xray(c, 1050, 400, .82, X.T, .3 + .7 * smooth(X.u * 2)))
S('047', .7, lambda c, X: bokeh(c, X.T, '#0e2040', '#2a5a8a', '#8ad4ff'), fx=lambda c, X: xray(c, 960, 560, 1.55, X.T, 1), cam=(1.1, 960, 540), cam1=(1.3, 1060, 540))
S('048', 1, 'cabinet_w', ch('radio', 1240, s=1.75, hy=430, pose='talk2', emo='shock>awe@.5', f=-.4), ch('helene', 560, s=1.65, hy=450, pose='cover', emo='shock', f=.5), blur=6)
S('048', .8, 'cabinet_w', ch('radio', 960, s=2.4, hy=490, pose='talk', emo='awe', f=-.3), blur=13)
S('049', 1, sci('#2a1a40', '#6a3a5a', '#ffb08a'), fx=lambda c, X: bonecut(c, 960, 540, 2.0, X.T, smooth(X.u * 1.15)), cam1=(1.08, 960, 540))
S('049', .8, sci('#1a1448', '#4a2a86', '#ffe0a0'), fx=lambda c, X: (dna(c, 960, 330, 2100, 120, X.T, ang=0, gold=(21,)), bonecut(c, 960, 790, .95, X.T, .9)))
S('050', 1, 'garden_w', ch('x9', 380, y=990, s=1.0, pose='hips', emo='smile', f=.3), ch('x5', 760, y=990, s=1.05, pose='wave', emo='happy', f=.2), ch('x14', 1150, y=990, s=1.0, pose='hips', emo='smug', f=-.2), ch('jo', 1530, y=990, s=1.0, pose='idle', emo='smile', f=-.3), cam1=(1.1, 960, 580))
S('051', .8, 'salon_day_w', ch('x16', 520, s=1.6, hy=440, pose='look', emo='worry', f=.5, look=(.8, .6)), blur=8, fx=lambda c, X: stairs(c, 1330, 960, .9, X.T, 0))
S('051', 1.1, 'salon_day_w', ch('gabriel', 430, s=1.55, hy=440, pose='hips', emo='smug', f=.6), blur=8, fx=lambda c, X: stairs(c, 1300, 980, 1.15, X.T, 1), cam1=(1.12, 1160, 640))
S('052', 1, 'pool_w', ch('gabswim', 1000, y=1000, s=1.35, pose='hips', emo='happy', f=-.2), ch('marcel', 1480, y=985, s=1.05, pose='wave', emo='smile', f=-.5), cam1=(1.1, 1080, 600))
S('053', .8, 'pool_w', ch('gabswim', 960, s=2.4, hy=480, pose='wave', emo='laugh', f=.3), blur=8)
def diver(c, X):
    u = X.u / .6; c.save(); c.clipRect(skia.Rect(-200, -400, W + 200, 830)); x = lerp(420, 1010, u); y = 700 - 420 * math.sin(math.pi * min(1, u * .8 + .12)) + 520 * max(0, u - .35)
    c.translate(x, y); c.rotate(lerp(30, 175, clamp(u))); char(c, 'gabswim', 0, 200, 1.15, 'dive', 'laugh', X.T, .3, shadow=False); c.restore(); splash(c, 1010, 830, X.t - X.d * .5)
S('053', .7, 'pool_w', diver)
def splash(c, x, y, t):
    if t < 0: return
    for i in range(22): a = -math.pi * (.08 + .84 * i / 21); v = 600 + (i * 37 % 5) * 140; px, py = x + math.cos(a) * v * t * .7, y + math.sin(a) * v * t + 900 * t * t; r = 24 * max(0, 1 - t * .8); c.drawCircle(px, py, r + 5, P(INK)); c.drawCircle(px, py, r, P('#bff0ff'))
def under(c, X): full(c, lin(0, 0, 0, H, [C('#8aeaff', .5), C('#1a5a9a', .1), C('#0a2a5a', .5)]))
S('054', 1, 'reef_w', ch('gabswim', 960, y=(560, 1010), s=1.7, pose='up>cross@.75', emo='shock>smug@.7', f=.1, shadow=False), fx=lambda c, X: (bubbles(c, X.T, 960, 560 + 300 * X.u), under(c, X)), cam1=(1.05, 960, 580))
S('055', 1, 'pool_w', ch('x4', 400, y=1010, s=.95, pose='idle', emo='worry', f=.3, a=0) if 0 else ch('gabswim', 520, y=1040, s=1.3, pose='shrug', emo='confused', f=.4), ch('x17', 960, y=1040, s=1.0, pose='shrug', emo='smile', f=0), ch('x3', 1400, y=1040, s=1.0, pose='shrug', emo='confused', f=-.4), cam1=(1.08, 960, 580))
S('056', .7, 'sea_w', ch('bajau', 960, y=1000, s=1.15, pose='hips', emo='smile', f=.3), cam1=(1.1, 960, 580), xf=.3)
S('056', 1, 'reef_w', ch('bajau', (380, 1420), y=(560, 830), s=1.15, pose='swim', emo='serious', f=.6, rot=(98, 112), lin=1, shadow=False, walk=1), fx=lambda c, X: (bubbles(c, X.T, lerp(560, 1600, X.u), 480, 8), under(c, X)))
def spleens(c, X):
    for x, k, col, l in ((620, 1.0, '#a8506a', 0), (1290, 1.5, '#d8406a', 1)):
        kk = k * (1.35 if l == 0 else 1.35 * smooth(X.u * 2.4 + .3)); glow(c, x, 540, 430 * k, '#ff8aa8', .5 * l + .2)
        with at(c, x, 540, kk * (1 + .02 * math.sin(X.T * 4)), 20): shape(c, path(('M', -60, -140), ('C', 90, -170, 120, 60, 40, 150), ('C', 0, 190, -70, 150, -50, 80), ('C', -20, 10, -40, -30, -80, -60), ('C', -110, -100, -90, -135, -60, -140), close=True), col, 9, sh=ell(60, 90, 80, 130), hi=ell(10, -90, 40, 18)); [c.drawCircle(math.cos(i * 2.4 + X.T) * 38 + 10, math.sin(i * 1.7) * 90, 11, P('#9ae8ff')) for i in range(4 if not l else 9)]
S('056', .9, sci('#0e2a4a', '#1a5a8a', '#8ae8ff'), fx=spleens)
S('057', 1, 'reef_w', ch('gabswim', 960, y=1010, s=1.9, pose='cross', emo='smug>deadpan@.9'.split('>')[0], f=.1, shadow=False), fx=lambda c, X: (bubbles(c, X.T, 960, 420, 10), under(c, X)), cam=(1.1, 960, 560), cam1=(1.0, 960, 540))
def towel(c, X): pass
S('058', 1, 'pool_w', ch('marcel', 760, s=1.75, hy=430, pose='think>talk@.45', emo='confused>smug@.5', f=.4), ch('gabswim', 1300, s=1.8, hy=640, pose='sad', emo='sad', f=-.4), blur=5, fx=lambda c, X: [drip(c, 1210 + i * 62, 760 + i * 13 % 50, 1040, X.T + i * .3, .8) for i in range(0)] and None, fout=.4)
# ================= BIKE
def cyc(who, x, y, k, emo='happy', v=1., col='#ffd23f'): return lambda c, X: cyclist(c, who, lv(x, X.u), lv(y, X.u), k, X.T, emo, v, col)
S('059', 1, 'mountain_w', cyc('gabteen', (300, 1250), 1000, 1.25), cam1=(1.05, 960, 560), fin=.3, bxv=-14)
S('060', 1, 'mountain_w', cyc('rival', (560, 420), 960, .92, 'pain', .4, '#8ad4ff'), cyc('rival2', (1500, 1160), 975, .95, 'pain', .45, '#ff8a6a'), cyc('gabteen', (-300, 1500), 1030, 1.2, 'happy', 1.3))
S('060', .9, 'mountain_w', cyc('gabteen', 900, 1330, 1.95, 'smug', 1.2), blur=7, bxv=-26, bs=1.12)
S('061', 1.1, lambda c, X: vessel(c, X.T, 18, o2=5, sp=1.5), cam1=(1.08, 960, 540))
S('061', .7, lambda c, X: bokeh(c, X.T, '#3a0e30', '#8a2a4a', '#8ae8ff'), fx=lambda c, X: (rbc(c, 960, 540, 260, 10 * math.sin(X.T), o2=9, t=X.T)))
S('062', 1, 'snow_w', lambda c, X: skier(c, lerp(300, 1250, X.u), 990, 1.2, X.T), fx=lambda c, X: snowfall(c, X.T), cam1=(1.06, 960, 560), xf=.35)
def medals7(c, X):
    for i in range(7):
        k = pop(X.u, .25 + i * .08, .1)
        if k > 0: c.save(); c.translate(300 + i * 220, 250 + 40 * math.sin(i * 1.05)); c.scale(1.35 * k, 1.35 * k); medal(c, X.T + i); c.restore()
S('062', 1, 'snow_w', ch('skieur', 960, y=1030, s=1.2, pose='up', emo='laugh', f=0), fx=lambda c, X: (medals7(c, X), snowfall(c, X.T, 50)), blur=5)
S('063', 1, 'snow_w', ch('skieur', 960, s=1.8, hy=450, pose='sad', emo='sad', f=-.2), blur=8, pre=lambda c, X: [char(c, w, x, 1010, 1.05, 'cover' if i % 2 else 'talk', e, X.T, f=f) for i, (w, x, e, f) in enumerate((('x5', 200, 'angry', .5), ('x7', 480, 'confused', .5), ('x11', 1440, 'angry', -.5), ('x13', 1720, 'smug', -.5)))] and None, fx=lambda c, X: snowfall(c, X.T, 40), tint=('#1a1a5a', .18))
def family(c, X):
    pts = [(960, 210)] + [(500 + i * 306, 480) for i in range(4)] + [(270 + i * 230, 800) for i in range(7)]
    for i, (x, y) in enumerate(pts[1:]): a = pts[0] if i < 4 else pts[1 + (i - 4) * 4 // 7]; c.drawPath(path(('M', a[0], a[1] + 60), ('C', a[0], a[1] + 170, x, y - 190, x, y - 70)), P('#ffe8c0', 8, .8))
    for i, (x, y) in enumerate(pts): lit = i in (0, 1, 3, 4, 5, 6, 9, 11) and X.u > .1 + i * .05; miniface(c, x, y, 78, i + 3, X.T, 'smile', .8 if lit else 0)
S('064', 1.1, sci('#1a1448', '#3a3a8a', '#ffe08a'), fx=family, cam1=(1.05, 960, 540))
S('064', .9, lambda c, X: vessel(c, X.T, 12, o2=4), fx=lambda c, X: (dna(c, 960, 540, 1500, 130, X.T, gold=(20, 22), n=34)))
S('065', 1, 'mountain_finish_w', cyc('gabteen', (420, 1120), 1010, 1.15, 'laugh', 1.4), fx=lambda c, X: confetti(c, X.T), cam1=(1.06, 960, 560))
S('065', .9, 'mountain_finish_w', ch('officiel', 1150, y=1000, s=1.25, pose='cross', emo='angry', f=-.5), cam=(1.05, 1000, 560), cam1=(1.35, 1150, 520), blur=3)
def confetti(c, t, n=70):
    R = random.Random(7)
    for i in range(n): 
        with at(c, (R.uniform(0, W) + 40 * math.sin(t * 2 + i)), (R.uniform(0, H) + t * R.uniform(120, 260)) % (H + 60) - 30, 1, t * 200 + i * 30, ky=abs(math.sin(t * 5 + i)) + .15): c.drawRect(skia.Rect(-10, -7, 10, 7), P(['#ffd23f', '#e8434f', '#4fc0b0', '#8a6ad8', '#ffffff'][i % 5]))
S('066', 1, 'locker_w', ch('officiel', 1330, s=1.65, hy=390, pose='hips>point@.45', emo='angry', f=-.5), ch('gabteen', 620, s=1.65, hy=480, pose='idle', emo='confused>worry@.5', f=.5), blur=4)
S('067', 1, 'locker_w', ch('gabteen', 960, s=2.4, hy=490, pose='shrug>heart@.5', emo='shock>worry@.45', f=.4, look=(.6, -.3)), blur=12)
S('068', .8, 'locker_w', ch('officiel', 960, s=2.4, hy=470, pose='idle>give@.5', emo='serious>angry@.5', f=-.4, look=(-.6, .4)), blur=12)
S('068', .9, 'locker_w', ch('gabteen', 960, s=2.1, hy=440, pose='card>sad@.72', emo='sad>tears@.8'.replace('tears', 'cry'), f=.2, look=(.1, .7), hold=(medal, 'front')), blur=9, tint=('#0a0a4a', (.0, .25)))
S('069', 1, 'locker_w', ch('gabteen', 960, y=900, s=1.15, pose='lap', emo='cry', f=.2, legs='sit', look=(0, .8)), cam=(1.0, 960, 540), cam1=(1.25, 960, 620), tint=('#0a0a3a', .3), fout=.4)
S('070', 1, 'salon_w', ch('gabteen', 900, s=1.9, hy=470, pose='heart', emo='cry', f=.4, look=(.6, 0)), blur=8, cam1=(1.1, 930, 490))
S('071', .6, 'salon_w', ch('marcel', 1010, s=2.2, hy=470, pose='heart', emo='tender', f=-.35), blur=11)
S('071', 1.1, 'salon_w', ch('marcel', 1190, s=1.6, hy=420, pose='hug>talk@.5', emo='tender>smile@.4', f=-.5), ch('gabteen', 740, s=1.6, hy=470, pose='sad', emo='tears', f=.5), blur=6)
S('072', 1, 'salon_w', ch('gabteen', 960, s=2.4, hy=500, pose='idle', emo='confused', f=.35), blur=12)
S('073', 1, 'salon_w', ch('marcel', 960, s=2.7, hy=510, pose='heart', emo='tender>smile@.5', f=-.2), blur=14, cam=(1.0, 960, 540), cam1=(1.22, 960, 500), fout=.7)
# ================= SLEEP
S('074', .8, 'bedroom_dawn_b', inbed('gabpj', 'sleep>happy@.6', '#4f8f9a'), blur=5, fin=.6)
S('074', .9, 'bedroom_dawn_w', ch('gabpj', 1000, y=1000, s=1.2, pose='up', emo='laugh', f=.2), cam1=(1.1, 1000, 580), fx=lambda c, X: (sparkles(c, X, 1000, 520, 500, 330), clockface(c, 330, 330, .62, 4, 0)))
S('075', 1, 'bedroom_dawn_w', ch('mereS', 700, y=1000, s=1.12, pose='up', emo='happy', f=.3), ch('filleS', 1160, y=1000, s=1.15, pose='up', emo='laugh', f=-.3), cam1=(1.08, 940, 580))
S('075', .9, 'lab_w', ch('cherch2', 660, s=1.55, hy=440, pose='talk', emo='awe', f=.5), ch('cherch', 1280, s=1.55, hy=430, pose='point', emo='happy', f=-.4, flip=False), blur=3)
def years(c, X):
    clockface(c, 960, 430, 1.35, X.t * 5)
    for i in range(5):
        k = pop(X.u, .42 + i * .08, .1)
        if k > 0:
            x = 420 + i * 270; c.save(); c.translate(x, 860); c.scale(k, k); glow(c, 0, 0, 210, '#ffd23f', .8); c.rotate(X.T * 22)
            for j in range(10): c.rotate(36); shape(c, poly([(-14, -72), (0, -108), (14, -72)]), '#ffb02a', 6)
            c.rotate(-X.T * 22); shape(c, ell(0, 0, 62), '#ffd23f', 8, sh=ell(22, 26, 56, 48), shade='#f0a020'); c.restore()
S('076', 1, sci('#1a1a50', '#5a4a9a', '#ffe08a'), fx=years)
S('077', .8, lambda c, X: (full(c, rad(960, 540, 1200, ['#1a2060', '#080620'])), stars(c, X.T)), fx=lambda c, X: globe(c, 960, 560, 360, 10 + X.t * 6, 30, True, [(2.35, 48.8, '#ffd23f', 1.6)], X.T), cam=(1.0, 960, 540), cam1=(1.4, 960, 440))
S('077', 1, KN, ch('gabriel', 960, y=1000, s=1.12, pose='card', emo='neutral>sad@.5', f=.2, hold=(lambda c, t: cup(c, t), 'front')), cam=(1.25, 960, 620), cam1=(1.0, 960, 540))
S('078', 1, KN, ch('gabriel', 760, y=1000, s=1.12, pose='card', emo='sad>shock@.55', f='.1>.6@.5', hold=(lambda c, t: cup(c, t), 'front')), ch('camille', (1900, 1330), y=1000, s=1.12, pose='idle', emo='sleepy>smile@.6', f=-.5, walk=(1, 0)), cam=(1.1, 900, 580), cam1=(1.1, 1020, 580))
S('079', 1, KN, ch('camille', 960, s=2.1, hy=460, pose='hips', emo='sleepy>smug@.5', f=-.4), blur=9)
S('080', 1, KN, ch('gabriel', 960, s=2.1, hy=460, pose='card', emo='smile>smug@.45', f=.4, hold=(lambda c, t: cup(c, t), 'front')), blur=9)
S('081', 1, KN, ch('camille', 1000, s=2.2, hy=470, pose='talk2', emo='shock>angry@.45', f=-.4), blur=10, shake=.2, shd=3)
S('082', 1, KN, ch('gabriel', 660, s=1.6, hy=440, pose='shrug', emo='laugh', f=.5), ch('camille', 1240, s=1.6, hy=440, pose='cross', emo='smug>laugh@.55', f=-.5), blur=5)
S('083', .7, KN, ch('camille', 1220, s=1.7, hy=440, pose='heart', emo='worry', f=-.5), ch('gabriel', 680, s=1.7, hy=440, pose='idle', emo='smile>sad@.4', f=.5), blur=6)
S('083', 1, KN, ch('camille', 960, s=2.5, hy=490, pose='pray', emo='sad>tender@.6', f=-.35), blur=13, cam1=(1.12, 960, 490), fout=.35)
# ================= HEART / BLOOD
S('084', 1, 'cabinet_w', ch('diallo', 1230, s=1.6, hy=410, pose='card', emo='serious', f=-.4, hold=(paper, 'behind')), ch('gabriel', 600, s=1.6, hy=440, pose='idle', emo='neutral>worry@.6', f=.5), blur=5, fin=.35)
S('085', 1, 'cabinet_w', ch('gabriel', 960, s=2.3, hy=480, pose='heart', emo='worry', f=.4), blur=12)
S('086', 1, 'cabinet_w', ch('diallo', 960, s=2.2, hy=470, pose='card', emo='awe>smile@.5', f=-.35, hold=(paper, 'behind')), blur=11)
S('087', 1, 'kitchen_w', ch('x16', 960, s=1.8, hy=440, pose='card', emo='scared', f=.2, look=(.8, .3), hold=(paper, 'behind')), blur=8)
S('087', .8, 'kitchen_w', ch('gab44', 960, s=1.8, hy=440, pose='card', emo='smug>laugh@.5', f=.2, hold=(paper, 'behind')), blur=8, fx=lambda c, X: sparkles(c, X, 960, 480, 500, 300, 12))
S('088', .9, sci('#3a0e30', '#7a2a4a', '#ffb08a'), fx=lambda c, X: artery(c, 540, X.T, .95 * (1 - smooth((X.u - .55) * 4))), cam=(1.1, 1000, 540), cam1=(1.0, 960, 540))
def hearts88(c, X):
    for i in range(8): k = i != 5; a = X.u > .25 + i * .06; heart(c, 390 + (i % 4) * 380, 330 + (i // 4) * 420, .95, X.T + i * .2, '#ff4a5a' if a and k else ('#6a6a90' if a else '#c85a7a'), 1 if a and k else .2, 1 if a and k else 0)
S('088', 1, sci('#1a1a50', '#3a3a8a', '#8affc8'), fx=hearts88)
S('089', .8, 'lab_w', ch('cherch', 560, s=1.5, hy=450, pose='think', emo='awe', f=.5), ch('cherch2', 1400, s=1.5, hy=450, pose='talk2', emo='happy', f=-.5), blur=4, fx=lambda c, X: (glow(c, 960, 470, 380, '#ffe08a', .7), pen(c, 960, 470, 1.25 * pop(X.u, .1, .25), -28)))
S('089', 1, lambda c, X: (full(c, rad(960, 540, 1200, ['#2a3a8a', '#0a0828'])), stars(c, X.T)), fx=lambda c, X: (globe(c, 960, 540, 330, -20 + X.t * 14, 14, False, (), X.T, '#ff9ab0'), [heart(c, 960 + math.cos(i * .785 + X.T * .3) * 610, 540 + math.sin(i * .785 + X.T * .3) * 390, .42, X.T + i) for i in range(8)]))
S('089', .7, 'salon_day_w', ch('jo', 740, y=1000, s=1.12, pose='heart', emo='tender', f=.5), ch('x20', 1130, y=1000, s=1.15, pose='heart', emo='smile', f=-.5), cam=(1.2, 940, 600), cam1=(1.35, 940, 560), fx=lambda c, X: heart(c, 935, 330, .5, X.T))
def ripple(c, X):
    for r in range(4):
        n = 1 if r == 0 else r * 8
        for i in range(n):
            a = i / n * 6.283 + r * .3; rr_ = r * 175; on = X.u * 4.6 > r; miniface(c, 960 + math.cos(a) * rr_ * 1.55, 540 + math.sin(a) * rr_, 66 if r else 92, i + r * 5, X.T, 'smile' if on else 'neutral', (.65 if on else 0), 0 if on else .35)
S('090', 1, sci('#241040', '#5a3a8a', '#ffe08a'), fx=ripple, cam=(1.5, 960, 540), cam1=(1.0, 960, 540))
S('091', .8, 'cabinet_w', ch('diallo', 1200, s=1.7, hy=420, pose='talk', emo='smile>serious@.45', f=-.4), ch('gabriel', 620, s=1.7, hy=440, pose='idle', emo='smile>confused@.6', f=.5), blur=6)
S('091', .7, 'cabinet_w', ch('diallo', 960, s=2.6, hy=490, pose='heart', emo='serious', f=-.3), blur=14, cam1=(1.12, 960, 490))
S('092', 1.2, sci('#3a0e30', '#7a2a4a', '#ffd08a'), fx=lambda c, X: (rbc(c, 600, 540, 215, 8 * math.sin(X.T), spikes=12, t=X.T), rbc(c, 1330, 540, 215, -8 * math.sin(X.T), t=X.T, gold=smooth((X.u - .45) * 3))), cam1=(1.05, 960, 540))
S('092', .7, 'cabinet_w', ch('gabriel', 960, s=2.4, hy=490, pose='idle>heart@.5', emo='confused>shock@.45', f=.35), blur=13)
S('093', .9, lambda c, X: vessel(c, X.T, 18, gold=1), cam1=(1.1, 960, 540), fx=lambda c, X: None, flash=.5)
def fifty(c, X):
    k = 0
    for r in range(6):
        for i in range(13): x, y = 96 + i * 144, 130 + r * 168; lit = (r * 13 + i) in (7, 22, 40, 51, 65); miniface(c, x, y, 50, r * 5 + i * 3, X.T, 'smile' if lit else 'neutral', .95 * smooth(X.u * 3) if lit else 0, 0 if lit else .55 * smooth(X.u * 3))
S('093', 1, sci('#14143a', '#2a2a6a', '#ffcf4a'), fx=fifty, cam1=(1.08, 960, 540))
S('094', .8, lambda c, X: (full(c, rad(960, 540, 1200, ['#2a3a8a', '#0a0828'])), stars(c, X.T)), fx=lambda c, X: globe(c, 960, 560, 400, -61 + 8 * (1 - X.u), 16, True, [(-61.5, 16.2, '#ffcf4a', 2.2)], X.T, '#ffcf6a'), cam=(1.0, 960, 540), cam1=(1.55, 960, 560))
S('094', 1, lambda c, X: (full(c, rad(960, 520, 900, ['#ffb86a', '#8a3a7a', '#1a0a3a'], [0, .45, 1])), rays(c, X.T, 960, 480, '#ffe8a0', 14, 1200, .25)), ch('guad', 960, s=1.7, hy=430, pose='heart', emo='tender', f=.1), lit='sci', cam1=(1.12, 960, 480), fx=lambda c, X: sparkles(c, X, 960, 500, 700, 360))
S('095', 1, 'cabinet_w', ch('gabriel', 960, s=2.2, hy=470, pose='heart>talk2@.4', emo='awe>happy@.55', f=.35), blur=10)
S('096', .5, 'cabinet_w', ch('diallo', 960, s=2.0, hy=450, pose='talk', emo='smile>serious@.5', f=-.35), blur=9)
S('096', 1.1, 'cabinet_w', ch('diallo', 960, s=2.6, hy=490, pose='heart', emo='sad', f=-.25), blur=15, cam1=(1.15, 960, 490), tint=('#1a1a5a', (0, .2)))
S('097', 1, 'cabinet_w', ch('gabriel', 960, s=2.3, hy=480, pose='sad', emo='worry>sad@.4', f=.1, look='.3,.0>0,.8@.5'), blur=12, tint=('#1a1a5a', .22))
S('097', 1.2, lambda c, X: (full(c, rad(960, 560, 1100, ['#2a2a78', '#0a0828'])), stars(c, X.T)), ch('gabriel', 960, y=880, s=.72, pose='sad', emo='sad', f=.1), lit='dark', cam=(1.5, 960, 640), cam1=(.92, 960, 540), pre=lambda c, X: glow(c, 960, 700, 460, '#ffcf4a', .35), fout=.6)
# ================= LINA
S('098', .9, NB, inbed('gabpj', 'sleep>shock@.35'), blur=6, fin=.4, over=lambda c, X: glow(c, 1500, 900, 700, '#8ad4ff', .35 + .2 * math.sin(X.T * 18)))
S('098', .9, 'hospital_kid_w', lambda c, X: None, cam=(1.0, 960, 540), cam1=(1.3, 640, 620), pre=lambda c, X: char(c, 'mere', 1110, 990, 1.08, 'pray', 'cry', X.T, -.5))
S('099', 1, 'hospital_kid_b', inbed('lina', 'sad>smile@.6', '#f2b04a', s=1.75, y=600), blur=6, cam1=(1.12, 960, 540))
S('099', .6, sci('#3a1a30', '#8a4a3a', '#ffcf6a'), fx=lambda c, X: (rbc(c, 640, 540, 210, 10, gold=1, t=X.T), rbc(c, 1280, 540, 170, -10, gold=1, t=X.T)))
S('100', 1, 'bedroom_w', ch('camille', 1220, s=1.7, hy=440, pose='talk>heart@.5', emo='serious>tender@.5', f=-.5), ch('gabriel', 690, s=1.7, hy=440, pose='idle', emo='worry>serious@.5', f=.5), blur=6)
S('101', 1, 'nightroad_w', lambda c, X: car(c, lerp(200, 1300, X.u), 925, .92, X.T, 'gabriel', 'serious'), bxv=-16, bs=1.1, cam1=(1.05, 960, 560))
S('101', .9, 'nightroad_w', ch('gabriel', 960, s=2.3, hy=470, pose='lap', emo='serious>smile@.6', f=.4), blur=14, bxv=-90, bs=1.35, bx=140, fx=lambda c, X: glow(c, (1900 - X.t * 900) % 2600 - 300, 300, 700, '#ffcf8a', .5))
S('102', 1, 'corridor_w', ch('mere', 1130, y=990, s=1.2, pose='reach>pray@.5', emo='cry>tears@.6', f=-.5), ch('gabriel', (420, 700), y=990, s=1.2, pose='idle', emo='worry>tender@.6', f=.5, walk=(1, 0)), cam=(1.1, 930, 580), cam1=(1.35, 930, 520))
S('103', 1, 'hospital_kid_b', inbed('lina', 'worry', '#f2b04a', s=1.9, y=590, look=(.7, -.3), f=.25), blur=8, cam1=(1.08, 960, 560))
S('104', .7, 'hospital_kid_w', ch('gabriel', 960, s=2.1, hy=460, pose='talk', emo='smile>tender@.5', f=-.35, look=(-.6, .4)), blur=9)
S('104', 1, 'hospital_kid_w', fx=lambda c, X: hands(c, 960, 560, 1.45, X.T, sq=1), blur=14, lit='hospital_kid', cam1=(1.12, 960, 560), over=lambda c, X: glow(c, 960, 540, 700, '#ffcf8a', .3))
S('104', .6, 'hospital_kid_b', inbed('lina', 'worry>tears@.3', '#f2b04a', s=1.9, y=590, look=(.6, -.3), f=.25), blur=8)
S('105', 1, 'hospital_kid_w', fx=lambda c, X: (bag_at(c, 960, 260, 2.1, lerp(.2, .85, X.u), 1, X.T), drip(c, 960, 690, 960, X.T)), blur=10, cam1=(1.08, 960, 560))
S('105', .9, 'hospital_kid_b', inbed('lina', 'sleep', '#f2b04a', s=1.45, y=620, talk=False), blur=5, fx=lambda c, X: (bag_at(c, 420, 210, 1.15, lerp(.95, .4, X.u), 1, X.T), tube(c, ((420, 430), (430, 760), (560, 900), (760, 860)), X.T, X.u * 1.6, '#ffb03a')), cam1=(1.08, 900, 560))
S('106', 1, 'hospital_dawn_b', inbed('lina', 'sleep>happy@.45', '#f2b04a', s=1.8, y=600), blur=6, cam1=(1.12, 960, 540), xf=.8, fx=lambda c, X: sparkles(c, X, 960, 480, 600, 300, 12))
S('107', 1, 'hospital_dawn_b', inbed('lina', 'smile', '#f2b04a', s=2.0, y=580, look=(.6, -.3), f=.25), blur=9, cam1=(1.08, 960, 540))
S('108', 1, 'hospital_dawn_w', ch('gabriel', 960, s=2.4, hy=490, pose='heart', emo='tears', f=-.3, look=(-.5, .4)), blur=13, cam1=(1.12, 960, 500), fout=.4)
S('109', .8, 'nightroad_w', lambda c, X: car(c, lerp(1500, 500, X.u) * 0 + lerp(300, 1500, X.u), 925, .92, X.T, 'gabriel', 'happy'), tint=('#ff9a5a', .22), bxv=-16, bs=1.1)
S('109', .8, 'garden_w', ch('gabriel', (-100, 1000), y=1000, s=1.12, pose='up', emo='laugh', f=.6, walk=1, lin=1), cam=(1.05, 900, 560), cam1=(1.12, 1000, 560))
# ================= PAPI
S('110', 1, 'salon_day_w', ch('gabriel', (300, 700), y=1000, s=1.15, pose='talk2', emo='laugh', f=.6, walk=(1, 0)), ch('marcelold', 1255, y=870, s=1.08, pose='lap', emo='lost', f=-.2, legs='sit', look=(-.2, .2)), cam=(1.05, 900, 560), cam1=(1.15, 980, 580))
S('111', 1, 'salon_day_c', ch('marcelold', 960, s=2.2, hy=490, pose='lap', emo='lost', f=-.25, look='0,.3>-.6,0@.25'), blur=7, cam1=(1.1, 960, 500))
S('111', 1.1, 'salon_day_w', ch('gabriel', 960, s=2.4, hy=490, pose='idle', emo='happy>shock@.25>tears@.7'.replace('tears', 'sad'), f=.35), blur=13, cam=(1.0, 960, 540), cam1=(1.2, 960, 500))
S('112', 1, 'salon_day_w', ch('gabriel', 760, y=1000, s=1.15, pose='sad', emo='sad', f=.5), ch('marcelold', 1255, y=870, s=1.08, pose='lap', emo='lost', f=.3, legs='sit', look=(.7, 0)), cam=(1.2, 1000, 620), cam1=(1.0, 960, 540), tint=('#1a1a5a', (0, .25)))
S('113', .9, lambda c, X: bokeh(c, X.T, '#1a1040', '#4a2a6a', '#ff9aa8'), fx=lambda c, X: (heart(c, 440, 520, 1.15, X.T, gl=.8), xray(c, 1370, 520, .85, X.T, 1)), pre=lambda c, X: None, cam1=(1.05, 960, 540))
S('113', 1.2, 'salon_day_w', fx=lambda c, X: photo(c, 960, 520, 2.0, (('marcel', 'happy'), ('gabkid', 'laugh')), X.T, fade=smooth(X.u * 1.1) * .93, rot=-2), blur=14, cam1=(1.12, 960, 520), tint=('#1a1a5a', .12))
S('113', .7, 'salon_day_w', ch('gabriel', 960, s=2.5, hy=500, pose='pray', emo='cry', f=.2), blur=14)
S('114', 1, 'colombia_w', ch('colombe', 960, y=1000, s=1.18, pose='hips', emo='smile', f=.1), cam=(1.0, 960, 540), cam1=(1.2, 960, 560), xf=.4)
S('115', .9, sci('#141438', '#3a2a6a', '#8a8ae0'), fx=lambda c, X: brain(c, 960, 520, 1.6, X.T, fade=smooth(X.u * 1.1)), cam1=(1.08, 960, 540))
S('115', 1, 'colombia_w', fx=lambda c, X: photo(c, 960, 520, 1.95, (('colombe', 'smile'), ('emma', 'happy'), ('filleS', 'smile')), X.T, fade=.75 * smooth(X.u), rot=2), blur=12)
S('116', 1, 'colombia_w', ch('filleS', 560, y=1000, s=1.1, pose='hug', emo='happy', f=.5), ch('colombe', 940, y=1000, s=1.18, pose='heart', emo='tender>happy@.4', f=0), ch('emma', 1290, y=1000, s=1.2, pose='up', emo='laugh', f=-.4), cam1=(1.12, 940, 580), fx=lambda c, X: sparkles(c, X, 940, 480, 600, 300, 12))
S('117', .9, sci('#241040', '#5a3a7a', '#ffd86a'), fx=lambda c, X: (brain(c, 960, 520, 1.5, X.T, 0, 1), dna(c, 960, 900, 2200, 60, X.T, ang=0, gold=(12, 20, 28), n=48, r=12)))
S('117', .8, 'lab_w', ch('cherch2', 620, s=1.6, hy=440, pose='think', emo='serious', f=.5), ch('cherch', 1300, s=1.6, hy=440, pose='hold', emo='serious>awe@.5', f=-.5), blur=4)
S('118', 1, 'salon_c', ch('marcelold', 960, s=2.0, hy=500, pose='lap', emo='lost', f=.35, look=(.8, 0)), blur=6, cam1=(1.12, 960, 520), tint=('#0a0a3a', .15), xf=.5)
S('119', 1, 'salon_w', ch('marcelold', 1200, s=1.65, hy=450, pose='hug', emo='lost>tender@.4', f=-.5, look=(-.6, .5)), ch('gabriel', 680, s=1.7, hy=430, pose='hug', emo='sad', f=.5), blur=6)
S('119', .8, 'salon_w', fx=lambda c, X: hands(c, 960, 560, 1.45, X.T, 'pale', 'pale', '#7f8fa8', '#f6ead2', 1), blur=14, over=lambda c, X: glow(c, 960, 540, 700, '#ffb86a', .3))
S('120', 1, 'salon_w', ch('gabriel', 960, s=2.4, hy=490, pose='heart', emo='tears', f=.35), blur=13, cam1=(1.08, 960, 500))
S('121', .7, 'salon_c', ch('marcelold', 960, s=2.2, hy=490, pose='heart', emo='tender', f=-.3), blur=9)
S('121', .9, 'salon_c', ch('marcelold', 960, s=2.8, hy=520, pose='heart', emo='smile>tears@.5', f=-.3), blur=16, cam1=(1.12, 960, 510))
S('121', .7, 'salon_w', ch('gabriel', 960, s=2.7, hy=510, pose='cover', emo='shock>cry@.3', f=.3), blur=15, cam1=(1.12, 960, 500))
S('122', 1, 'salon_w', ch('gabriel', 840, y=1000, s=1.2, pose='hug', emo='tears', f=.5), ch('marcelold', 1080, y=1000, s=1.18, pose='hug', emo='closed', f=-.5), cam=(1.5, 960, 560), cam1=(1.1, 960, 560))
S('123', .9, 'garden_spring_w', fx=lambda c, X: petals(c, X.T), cam=(1.0, 960, 540), cam1=(1.12, 1100, 560), xf=.8)
S('123', 1.2, 'garden_spring_b', ch('gabriel', 1090, y=905, s=1.1, pose='lap', emo='sad>tears@.5', f=-.3, legs='sit', look=(-.7, .2)), pre=lambda c, X: glow(c, 740, 650, 330, '#fff0c0', .35), fx=lambda c, X: (petals(c, X.T, 26), beret(c, 770, 792, .62)), cam=(1.15, 960, 620), cam1=(1.0, 960, 540), fout=1.0)
def beret(c, x, y, k):
    r = 108
    with at(c, x, y, k): c.drawPath(ell(0, 30, 130, 16), P('#1a1030', a=.35)); shape(c, path(('M', -r * .98, 20), ('C', -r * 1.4, -r * .5, -r * .5, -r * .8, r * .25, -r * .76), ('C', r * 1.2, -r * .7, r * 1.4, -r * .1, r * .95, 20), ('Q', 0, 34, -r * .98, 20), close=True), '#2f3f6a', 12, sh=ell(60, 10, 110, 40)); shape(c, path(('M', 8, -80), ('L', 14, -104), ('L', 28, -80), close=True), '#2f3f6a', 8)
# ================= FALL
S('124', 1, 'garden_w', ch('gab44', 900, y=1000, s=1.12, pose='hug', emo='happy', f=.3), ch('camille', 480, y=1000, s=1.1, pose='heart', emo='smile', f=.4), ch('emma', 1200, y=1000, s=1.2, pose='up', emo='laugh', f=-.3), fin=.8, cam1=(1.1, 880, 580))
S('124', .8, 'bathroom_w', ch('gab44', 960, s=2.2, hy=470, pose='think', emo='confused>smug@.6', f=.15, look='-.7,-.6>.2,0@.6'), blur=6)
S('125', 1, 'bathroom_w', ch('gab44pj', 960, s=2.0, hy=450, pose='idle>belly@.5', emo='sleepy', f=.1, look=(0, .3)), blur=7, tint=('#2a1a6a', .12))
S('126', .7, 'bathroom_late_w', ch('gab44pj', (900, 1500), y=1010, s=1.35, pose='idle', emo='sleepy', f=.6, walk=1, lin=1), cam=(1.05, 960, 560))
S('126', .8, 'bathroom_late_w', cam=(1.0, 960, 540), cam1=(1.1, 960, 540), tint=('#04041a', (.15, .75)))
S('127', 1, 'salon_w', ch('marcel', 760, s=1.7, hy=430, pose='heart', emo='tender>sad@.5', f=.45), ch('gabkid', 1240, s=1.9, hy=600, pose='heart', emo='smile', f=-.5), blur=6, tint=('#e8d8b0', .16), a=1, fx=lambda c, X: None, xf=.5, over=lambda c, X: c.drawRect(skia.Rect(0, 0, W, H), P('#0a0820', a=.75 * smooth((X.u - .55) * 2.4))))
def fever(c, X): bx, by = 960, 800; glow(c, bx, by, 330 + 60 * math.sin(X.T * 4), '#ff3a2a', .35 + .5 * X.u)
S('128', .8, 'bedroom_w', ch('x7', 960, s=1.7, hy=520, pose='belly', emo='pain', f=.1, tilt=8), blur=8, shake=.15, xf=.3)
S('128', 1.1, NB, inbed('gab44pj', 'sleep', talk=False), blur=6, fx=fever, cam1=(1.15, 960, 620))
S('128', .7, lambda c, X: (bokeh(c, X.T, '#0c1038', '#2a2a6a', '#6a7ae0', 14), stars(c, X.T, 60)), fx=lambda c, X: (house(c, 960, 900, 1.65, X.T, dark=1, fire=1), smoke(c, 760, 560, X.T), smoke(c, 1160, 560, X.T + 2)), cam=(1.0, 960, 560), cam1=(1.2, 960, 640))
S('129', .9, 'bedroom_w', ch('camille', 960, s=2.0, hy=450, pose='reach', emo='shock>scared@.3', f=-.3, look=(-.5, .7)), blur=9, shake=.35, cam1=(1.12, 960, 480))
S('129', .8, 'bedroom_w', ch('camille', 1240, y=1000, s=1.2, pose='up>pray@.5', emo='scared>cry@.4', f=-.4), front=lambda c, X: (c.save(), c.translate(960, 960), c.rotate(-90), char(c, 'gab44pj', 0, 0, 1.0, 'idle', 'closed', X.T, f=.2, shadow=False), c.restore()) and None, cam=(1.05, 900, 620), cam1=(1.22, 860, 680), shake=.3)
S('130', 1, 'corridor_w', ch('diallo', 1120, s=1.7, hy=420, pose='talk2', emo='scared>serious@.4', f=-.5), ch('camille', 620, s=1.7, hy=440, pose='pray', emo='cry', f=.5), blur=5, shake=.25)
S('131', 1, 'corridor_w', ch('camille', 960, s=2.4, hy=480, pose='talk2', emo='cry', f=.35), blur=12, shake=.35, cam1=(1.15, 960, 480))
S('132', 1, 'surgery_w', inbed('gabgown', 'closed', '#4aa8a8', s=1.35, y=560, talk=False), blur=7, cam1=(1.12, 960, 560), fx=lambda c, X: monitorline(c, 1240, 240, 600, X.T * .7, col='#ff8a6a'))
S('132', 1, lambda c, X: bokeh(c, X.T, '#14103a', '#3a1a5a', '#6a5ae0'), fx=lambda c, X: (dna(c, 960, 540, 2300, 200, X.T * .6, gold=(9, 17, 26, 35), ang=-8)), cam=(1.3, 960, 540), cam1=(1.05, 960, 540), tint=('#a01030', (.0, .28)))
S('133', 1, 'surgery_w', ch('diallo', 1260, s=1.75, hy=430, pose='point>talk2@.5', emo='angry>worry@.6', f=-.5), ch('radio', 480, s=1.6, hy=440, pose='hold', emo='scared', f=.5), blur=5, shake=.35)
S('134', 1, 'surgery_w', ch('radio', 960, s=2.3, hy=480, pose='heart', emo='worry>sad@.4', f=.35), blur=12)
S('134', .8, 'surgery_w', ch('diallo', 960, s=2.4, hy=490, pose='sad>cover@.45', emo='shock>sad@.5', f=-.2), blur=13, cam1=(1.12, 960, 490), tint=('#0a0a3a', (0, .25)))
def ringpanels(c, X):
    w = W / 3
    for i in range(3):
        a = smooth((X.u - .36 - i * .16) * 9)
        if a <= 0: continue
        c.save(); c.clipRect(skia.Rect(i * w, 0, (i + 1) * w, H)); c.translate(i * w, (1 - a) * H); skyline(c, i, w, H, X.T); bigphone(c, w / 2, H * .5, 1.35, X.T + i * .3); ringwaves(c, w / 2, H * .5, X.T + i * .2); c.restore()
    for i in (1, 2): c.drawRect(skia.Rect(i * w - 9, 0, i * w + 9, H), P(INK)) if X.u > .36 + i * .16 else None
S('135', 1, lambda c, X: (full(c, rad(960, 540, 1200, ['#1a2060', '#080620'])), stars(c, X.T)), fx=lambda c, X: globe(c, 960, 540, 390, 60 - X.t * 40, 16, True, [(a, b, '#ff6a5a', .9) for a, b in P8], X.T), over=ringpanels)
S('136', .8, 'bedroom_w', cam=(1.0, 960, 540), cam1=(1.1, 960, 600), fx=lambda c, X: (clockface(c, 960, 480, 1.35, 3, 0), ringwaves(c, 960, 480, X.T, '#8ad4ff')), blur=12)
def answer(c, X): hx = lerp(1700, 1120, smooth(X.u * 1.6)); limb(c, 2100, 1100, hx + 420, 860, hx + 60, 690, 150, '#8a5ac8', 10); hand(c, hx, 640, 60, 3.2, SK['olive'], 'hold', 1, 4)
S('136', .7, 'bedroom_dawn_w', fx=lambda c, X: (bigphone(c, 900, 560, 2.1, X.T, 1 if X.u < .6 else 0), answer(c, X)), blur=14)
S('137', 1, 'bedroom_dawn_w', ch('linaA', 960, s=1.9, hy=460, pose='phone', emo='sleepy>serious@.4', f=-.25), blur=8, cam1=(1.1, 960, 480))
S('138', 1, 'corridor_w', ch('diallo', 960, s=2.3, hy=480, pose='phone', emo='cry', f=.25), blur=13)
S('139', 1, 'bedroom_dawn_w', ch('linaA', 960, s=2.6, hy=500, pose='phone', emo='worry>shock@.5', f=-.2), blur=15, cam=(1.0, 960, 540), cam1=(1.2, 960, 500))
S('140', 1, 'corridor_w', ch('linaA', 960, y=(800, 1000), s=(.5, 1.2), pose='idle', emo='serious', f=0, walk=1, lin=1), pre=lambda c, X: glow(c, 960, 560, 700, '#fff2c0', .8 - .3 * X.u), cam=(1.15, 960, 560), cam1=(1.0, 960, 540), flash=.8)
S('141', 1, 'hospital_w', ch('linaA', 960, s=2.0, hy=450, pose='heart', emo='tears', f=-.35, look=(-.5, .6)), blur=8, cam1=(1.1, 960, 480))
S('141', .8, 'hospital_kid_w', fx=lambda c, X: hands(c, 960, 560, 1.45, X.T, sq=1), blur=14, tint=('#ffe8b0', .14), xf=.4, cam1=(1.1, 960, 560), over=lambda c, X: glow(c, 960, 540, 800, '#ffe0a0', .4))
S('142', 1, 'hospital_w', ch('linaA', 960, s=2.6, hy=500, pose='heart', emo='tears>serious@.5', f=-.25), blur=15, cam1=(1.12, 960, 500), xf=.3)
S('143', 1, 'hospital_w', fx=lambda c, X: (bag_at(c, 960, 250, 2.2, lerp(.15, .9, X.u), 1, X.T), drip(c, 960, 690, 980, X.T)), blur=12, cam1=(1.08, 960, 560))
S('143', 1.2, 'hospital_b', inbed('gabgown', 'closed', '#4aa8c8', s=1.15, x=1060, y=600, talk=False), ch('linaA', 430, y=1330, s=1.35, pose='hug', emo='tears', f=.5), blur=5, fx=lambda c, X: (bag_at(c, 760, 170, 1.0, .75, 1, X.T), tube(c, ((760, 375), (770, 640), (820, 800), (930, 830)), X.T, X.u * 1.5, '#ffb03a'), monitorline(c, 1330, 230, 500, X.T)), cam1=(1.08, 900, 560))
S('144', 1, 'hospital_dawn_b', inbed('gabgown', 'closed>tender@.5', '#4aa8c8', s=1.45, y=590, look=(-.5, 0), talk=False), blur=7, xf=.8, cam1=(1.1, 960, 550))
S('144', .8, 'hospital_dawn_w', fx=lambda c, X: hands(c, 960, 560, 1.45, X.T, 'olive', 'pale', '#8a5ac8', '#bfe0ea', 1), blur=14, over=lambda c, X: glow(c, 960, 540, 700, '#ffd89a', .35))
S('145', 1, 'hospital_dawn_b', inbed('gabgown', 'tender>tears@.5', '#4aa8c8', s=1.7, y=570, look=(-.6, -.2), f=-.2), blur=10, cam1=(1.08, 960, 540))
S('146', .8, 'hospital_dawn_w', ch('linaA', 960, s=2.6, hy=500, pose='heart', emo='tears>laugh@.6', f=.3), blur=15, cam1=(1.1, 960, 500))
S('146', 1, 'hospital_dawn_w', ch('camille', 1330, y=1000, s=1.12, pose='pray', emo='tears', f=-.5), ch('emma', 1080, y=1005, s=1.15, pose='heart', emo='happy', f=-.5), ch('linaA', 800, y=1000, s=1.12, pose='heart', emo='tears', f=-.5), cam=(1.2, 960, 600), cam1=(1.0, 960, 540), pre=lambda c, X: (c.save(), c.translate(345, 735), c.scale(.52, .52), pillow(c, 0, -60, 520, 300), char(c, 'gabgown', 0, headh('gabgown') * 1.1, 1.1, 'sad', 'happy', X.T, .3, noarms=True, shadow=False), blanket(c, 0, 170, 800, 420, '#4aa8c8', X.T), c.restore()) and None, fout=.45)
# ================= TRUTH
S('147', 1, lambda c, X: (bokeh(c, X.T, '#1a1040', '#6a3a9a', '#ffcf6a'), dna(c, 960, 540, 2300, 200, X.T, gold=(9, 17, 26, 35), ang=-8, a=.8)), ch('gabriel', 960, s=1.7, hy=440, pose='think', emo='confused', f=.1), lit='sci', fin=.8)
def pieces(c, X):
    W_ = (('jo', '#7a5aa8'), ('x14', '#4f9d94'), ('skieur', '#3a6ac8'), ('mereS', '#e8a03d'), ('guad', '#e8593b'), ('colombe', '#c8405a'))
    for i, (w, col) in enumerate(W_):
        k = pop(X.u, .08 + i * .12, .1)
        if k <= 0: continue
        x, y = 360 + (i % 3) * 600, 290 + (i // 3) * 500
        with at(c, x, y, k): glow(c, 0, 0, 320, '#ffe08a', .45); shape(c, rr(-250, -215, 500, 430, 40), col, 11); c.save(); c.clipPath(rr(-250, -215, 500, 430, 40), skia.ClipOp.kIntersect, True); c.drawCircle(0, 40, 260, P('#ffffff', a=.16)); char(c, w, 0, 10 + headh(w) * .98, .98, 'idle', 'smile', X.T, f=.2 - .2 * (i % 3), shadow=False); c.restore(); c.drawPath(rr(-250, -215, 500, 430, 40), P(INK, 11))
S('148', .7, 'street_w', ch('gabriel', 960, s=1.9, hy=450, pose='shrug', emo='smile', f=.1), blur=8)
S('148', 1.2, sci('#1a1a50', '#4a3a8a', '#ffe08a'), fx=pieces)
S('149', .9, lambda c, X: (bokeh(c, X.T, '#0c1038', '#2a2a6a', '#6a7ae0', 14)), fx=lambda c, X: house(c, 960, 900, 1.6, X.T, dark=1, fire=1), cam1=(1.06, 960, 560))
def clot(c, X): artery(c, 540, X.T, .75 * smooth(X.u * 1.6), sp=.7); [rbc(c, 820 + (i % 6) * 62, 470 + (i // 6) * 70 + (i % 2) * 24, 48, i * 40, '#b8203a') for i in range(int(18 * X.u))]
S('149', .8, sci('#3a0e30', '#7a2a4a', '#ff8a8a'), fx=clot)
S('149', .8, lambda c, X: (full(c, rad(960, 560, 1100, ['#2a2a78', '#0a0828'])), stars(c, X.T)), ch('gabriel', 960, y=880, s=.8, pose='sad', emo='sad', f=.1), lit='dark', pre=lambda c, X: glow(c, 960, 700, 420, '#ffcf4a', .4), cam=(1.3, 960, 620), cam1=(1.0, 960, 540))
def bal(c, X):
    tl = 11 * math.sin(X.T * 1.3); a, b = scale(c, 960, 1010, 1.35, tl, X.T); shape(c, star(a[0], a[1] - 80, 110, .1 * math.sin(X.T)), '#ffd23f', 10, sh=ell(a[0] + 30, a[1] - 40, 90, 50), shade='#f0a020'); shape(c, rr(b[0] - 80, b[1] - 120, 160, 140, 22), '#6a6a90', 10, sh=ell(b[0] + 50, b[1] - 20, 100, 60)); shape(c, path(('M', b[0] - 34, b[1] - 120), ('Q', b[0], b[1] - 190, b[0] + 34, b[1] - 120)), '#6a6a90', 0) if 0 else c.drawPath(path(('M', b[0] - 34, b[1] - 124), ('Q', b[0], b[1] - 190, b[0] + 34, b[1] - 124)), P(INK, 20))
S('150', 1, sci('#1a1a50', '#4a3a8a', '#ffe08a'), fx=bal)
S('151', 1, KN, ch('gab44', 960, s=2.1, hy=460, pose='card', emo='serious>smug@.5', f=.0, look=(0, 0), hold=(lambda c, t: cup(c, t), 'front')), blur=8, cam1=(1.12, 960, 480))
def sea_of(c, X, lit=False, only=False):
    L13 = {8, 19, 33, 41, 52, 60, 77, 85, 98, 104, 117, 126, 139}
    for r in range(9):
        for i in range(17):
            n = r * 17 + i; x, y = 40 + i * 116 + (r % 2) * 50, 70 + r * 126; on = n in L13 and lit; miniface(c, x, y, 40, n * 5 + r, X.T, 'smile' if on else 'neutral', smooth(X.t * 1.2) if on else 0, .72 * smooth(X.t) if lit and not on else 0)
S('152', 1, 'lab_w', ch('cherch', 580, s=1.6, hy=440, pose='point', emo='serious', f=.5), ch('cherch2', 1330, s=1.6, hy=440, pose='think', emo='confused', f=-.5), blur=3)
S('152', 1.1, sci('#14143a', '#2a2a6a', '#8ad4ff'), fx=lambda c, X: sea_of(c, X), cam=(2.2, 700, 420), cam1=(1.0, 960, 540))
S('153', 1, sci('#14143a', '#2a2a6a', '#ffcf4a'), fx=lambda c, X: sea_of(c, X, True), cam1=(1.05, 960, 540))
S('154', 1, 'lab_w', ch('cherch2', 960, s=2.0, hy=460, pose='phone>sad@.6', emo='worry>sad@.5', f=.2), blur=9)
S('155', .8, 'street_w', ch('x14', (1700, 1100), y=1000, s=1.1, pose='hold', emo='smile', f=-.5, walk=1, lin=1), ch('x5', (200, 640), y=985, s=1.05, pose='talk', emo='neutral', f=.5, walk=1, lin=1), pre=lambda c, X: glow(c, lerp(1700, 1100, X.u), 660, 420, '#ffd23f', .6))
def dog(c, x, y, k, t):
    with at(c, x, y, k):
        for q in (-60, -34, 34, 60): limb(c, q, -60, q + 10 * math.sin(t * 9 + q), -30, q + 16 * math.sin(t * 9 + q), -4, 24, '#c98a50', 7)
        c.drawPath(path(('M', -86, -96), ('Q', -130, -130, -120 + 14 * math.sin(t * 16), -170)), P(INK, 32)); c.drawPath(path(('M', -86, -96), ('Q', -130, -130, -120 + 14 * math.sin(t * 16), -170)), P('#c98a50', 18)); shape(c, ell(0, -86, 98, 50), '#c98a50', 8, sh=ell(20, -50, 90, 30)); shape(c, ell(104, -140, 58, 52), '#c98a50', 8); shape(c, ell(148, -122, 32, 24), '#f4dcb8', 7); c.drawCircle(170, -132, 11, P(INK)); c.drawCircle(112, -152, 9, P(INK)); c.drawCircle(115, -155, 3, P('#fff' * 1 + 'fff')); shape(c, ell(70, -138, 20, 42), '#8a5230', 7); shape(c, ell(152, -98, 11, 16), '#ff7a8a', 5)
S('155', .7, 'garden_w', ch('x9', (400, 760), y=1000, s=1.12, pose='give', emo='happy', f=.5, walk=1, lin=1), fx=lambda c, X: (c.drawLine(lerp(400, 760, X.u) + 240, 640, lerp(400, 760, X.u) + 400, 880, P('#e0483a', 7)), dog(c, lerp(400, 760, X.u) + 480, 1010, 1.0, X.T)), pre=lambda c, X: glow(c, lerp(400, 760, X.u), 660, 420, '#ffd23f', .6))
def rain(c, X):
    for i in range(90): x = (i * 173 + X.T * 260) % (W + 200) - 100; y = (i * 331 + X.T * 1700) % (H + 200) - 100; c.drawLine(x, y, x + 12, y + 74, P('#bfe0ff', 4, .55))
def umbrella(c, t): c.drawLine(0, 20, 0, -330, P(INK, 17)); c.drawLine(0, 20, 0, -330, P('#cfd6dc', 7)); shape(c, path(('M', -230, -300), ('C', -200, -500, 200, -500, 230, -300), ('Q', 170, -340, 115, -300), ('Q', 57, -340, 0, -300), ('Q', -57, -340, -115, -300), ('Q', -170, -340, -230, -300), close=True), '#e0483a', 9, sh=ell(140, -330, 130, 110))
S('155', .8, 'street_w', ch('x16', 960, y=1000, s=1.2, pose='card', emo='angry>sad@.6', f=.2, hold=(umbrella, 'behind')), fx=rain, tint=('#2a3a7a', .25), pre=lambda c, X: glow(c, 960, 640, 460, '#ffd23f', .5))
S('156', 1, lambda c, X: (bokeh(c, X.T, '#14103a', '#4a2a7a', '#ffcf6a'), rays(c, X.T, 960, 540, '#ffe08a', 16, 1300, .2 + .2 * X.u)), fx=lambda c, X: mirror(c, X), cam1=(1.18, 960, 520))
def mirror(c, X):
    glow(c, 960, 540, 760, '#ffd86a', .5); shape(c, ell(960, 530, 330, 430), '#c98a30', 14); shape(c, ell(960, 530, 280, 380), '#aee4f4', 8); c.save(); c.clipPath(ell(960, 530, 280, 380), skia.ClipOp.kIntersect, True); full(c, lin(700, 150, 1200, 900, ['#dff8ff', '#7ac0e0', '#4a7ab8'])); sx = -500 + (X.t * 520) % 1700; c.drawPath(poly([(700 + sx, 0), (820 + sx, 0), (640 + sx, 1080), (520 + sx, 1080)]), P('#ffffff', a=.5)); p = path(('M', 760, 1000), ('C', 760, 760, 860, 720, 960, 720), ('C', 1060, 720, 1160, 760, 1160, 1000), close=True); c.drawPath(p, P('#3a4a8a', a=.75)); c.drawCircle(960, 560, 145, P('#3a4a8a', a=.75)); c.drawPath(star(960, 850, 60 * (1 + .1 * math.sin(X.T * 4)), X.T * .5), P('#ffe08a')); glow(c, 960, 850, 220, '#ffe08a', .9); c.restore()
S('157', 1, sci('#1a1a50', '#3a3a9a', '#ffd86a'), fx=lambda c, X: beads(c, X.T, 540, odd=(3, 7, 10, 14, 18, 22), k=1.8, sp=80, seed=6))
S('157', .8, 'maternity_c', fx=lambda c, X: (baby(c, 960, 480, 1.7, 'smile', X.T), sparkles(c, X, 960, 480, 700, 360)), blur=9)
def eightb(c, X):
    globe(c, 960, 540, lerp(330, 300, X.u), 10 + X.t * 16, 16, False, (), X.T, '#ffe08a')
    for i in range(16): a = i / 16 * 6.283 + X.T * .12; miniface(c, 960 + math.cos(a) * 700, 540 + math.sin(a) * 420, 74, i, X.T, 'happy' if i % 2 else 'smile', .5)
S('158', 1, lambda c, X: (full(c, rad(960, 540, 1200, ['#3a3a9a', '#0e0a30'])), stars(c, X.T)), fx=eightb, cam=(1.15, 960, 540), cam1=(1.0, 960, 540))
def gift(c, x, y, k, t, op=0):
    with at(c, x, y, k):
        if op: glow(c, 0, -120, 560 * op, '#ffe08a', op); 
        shape(c, rr(-150, -150, 300, 250, 14), '#e0483a', 11, sh=ell(80, 60, 160, 120)); c.drawRect(skia.Rect(-28, -150, 28, 100), P('#ffd23f'))
        with at(c, 0, -150 - 190 * op, 1, -18 * op): shape(c, rr(-172, -52, 344, 70, 12), '#f05a4a', 11, sh=ell(90, 10, 170, 24)); c.drawRect(skia.Rect(-28, -50, 28, 16), P('#ffd23f')); [shape(c, ell(q * 52, -84, 50, 32), '#ffd23f', 9, sh=ell(q * 52 + 14, -72, 40, 20), shade='#f0a020') for q in (-1, 1)]; shape(c, ell(0, -74, 20), '#ffd23f', 8)
S('159', 1, lambda c, X: (bokeh(c, X.T, '#241040', '#7a3a7a', '#ffd86a'), rays(c, X.T, 960, 600, '#ffd86a', 18, 1300, .3)), fx=lambda c, X: (gift(c, 960, 700, 1.7, X.T, smooth((X.u - .45) * 3)), sparkles(c, X, 960, 420, 700, 330, 22)))
S('160', 1, 'garden_spring_b', ch('marcel', 1060, y=905, s=1.12, pose='lap', emo='tender>smile@.5', f=-.3, legs='sit'), ch('gabkid', 760, y=925, s=1.15, pose='lap', emo='smile', f=.4, legs='sit', look=(.8, -.4)), fx=lambda c, X: petals(c, X.T, 26), cam=(1.1, 930, 600), cam1=(1.3, 930, 580), xf=.6)
S('161', 1, 'garden_spring_b', ch('gab44', 1060, y=905, s=1.12, pose='heart', emo='tender>happy@.4', f=-.3, legs='sit'), ch('emma', 760, y=925, s=1.15, pose='lap', emo='happy', f=.4, legs='sit', look=(.8, -.4)), fx=lambda c, X: (petals(c, X.T, 26)), cam=(1.3, 930, 580), cam1=(1.12, 930, 580), xf=.6, dust=True)
def finale(c, X):
    for i, (w, p, e) in enumerate((('jo', 'wave', 'happy'), ('diallo', 'heart', 'smile'), ('camille', 'wave', 'happy'), ('gab44', 'wave', 'laugh'), ('linaA', 'wave', 'laugh'), ('marcel', 'wave', 'happy'), ('helene', 'wave', 'smile'))): char(c, w, 250 + i * 240, 990 + (i % 2) * 22, 1.02, p, e, X.T, f=.3 - i * .1)
    char(c, 'emma', 850, 1050, 1.1, 'up', 'laugh', X.T, .1); char(c, 'lina', 1330, 1050, 1.1, 'up', 'laugh', X.T, -.1)
S('162', 1, 'garden_spring_w', finale, fx=lambda c, X: (petals(c, X.T, 30), confetti(c, X.T, 24)), cam=(1.0, 960, 540), cam1=(1.12, 960, 600), fout=1.6, xf=.5)
