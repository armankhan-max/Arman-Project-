"""Scene library for the 'Special File' style. Every scene: fn(c, t, d, sh, X)."""
import skia, numpy as np, math, random
from core import (W, H, FPS, S, C, font, paint, clamp, lerp, e_out, e_in, e_io, e_back, prog, text, cap_height, wrap,
                  load_img, draw_img, SAMP)
from style import *
import geo, terrain

def P(sh, k, dv=None): return sh.get(k, dv)

def cam_k(t, d, ease='lin'):
    k = clamp(t / max(d, 0.01))
    return smooth(k) * 0.35 + k * 0.65 if ease == 'lin' else smooth(k)

# ================================================================== satellite
def sc_sat(c, t, d, sh, X):
    img = graded(sh['img'], P(sh, 'grade', 'sat'))
    k = cam_k(t, d)
    z0, z1 = P(sh, 'z', (1.0, 1.12))
    c0 = P(sh, 'c0', (0.5, 0.5)); c1 = P(sh, 'c1', c0)
    cam = ImgCam(img, lerp(z0, z1, k), lerp(c0[0], c1[0], k), lerp(c0[1], c1[1], k), P(sh, 'rot', 0))
    cam.draw(c)
    if P(sh, 'dim'): c.drawRect(skia.Rect.MakeWH(W, H), paint('#000000', 255 * sh['dim']))
    sh_ = P(sh, 'shade')
    if sh_ == 'bottom' or P(sh, 'title'): bottom_shade(c)
    if sh_ == 'left': left_shade(c)
    for cr in P(sh, 'craters', []):
        kk = prog(t, cr['at'], 0.5)
        if kk <= 0: continue
        x, y = cam.to_screen(cr['u'], cr['v']); r = cr.get('r', 9) * cam.s / 0.6
        if kk < 1: c.drawCircle(x, y, r * 3 * (1 - kk) + r, paint('#FFE2B0', 200 * (1 - kk), blur=8))
        c.drawCircle(x, y, r * 1.8, paint('#9C9890', 120 * smooth(kk), blur=r))
        c.drawCircle(x, y, r, paint('#3A3734', 230 * smooth(kk)))
        c.drawCircle(x, y, r * 0.55, paint('#151413', 240 * smooth(kk)))
    for b in P(sh, 'boxes', []):
        kk = prog(t, b['at'], 0.6)
        x0, y0 = cam.to_screen(b['u0'], b['v0']); x1, y1 = cam.to_screen(b['u1'], b['v1'])
        box_mark(c, x0, y0, x1, y1, 255, b.get('color', RED), b.get('label'), e_out(kk))
    for lb in P(sh, 'labels', []):
        kk = prog(t, lb.get('at', 0.2), 0.4)
        if kk <= 0: continue
        x, y = cam.to_screen(lb['u'], lb['v'])
        label(c, x, y, lb['text'], lb.get('sub'), 255 * smooth(kk), lb.get('side', 'r'), lb.get('size', 30),
              lead=lb.get('lead'), dot=lb.get('dot', True))
    tl = P(sh, 'title')
    if tl:
        lower_title(c, t, tl.get('text', ''), tl.get('sub'), tl.get('at', 0.3), size=tl.get('size', 62),
                    lines=tl.get('lines'), color=tl.get('color', WHITE))
    yr = P(sh, 'year')
    if yr:
        kk = prog(t, yr.get('at', 0.1), 0.3)
        f = F_title(104, 500)
        tracked(c, yr['text'], W - 70, H - 70, f, WHITE, 255 * smooth(kk), 1.5, 'r', shadow=230)
    ct = P(sh, 'center')
    if ct:
        center_title(c, t, ct['rows'], ct.get('at', 0.3), sub=ct.get('sub'))

def sc_lapse(c, t, d, sh, X):
    frames = sh['frames']          # [(img, year, tag)]
    n = len(frames)
    seg = d / n
    i = min(n - 1, int(t / seg))
    k = cam_k(t, d)
    z0, z1 = P(sh, 'z', (1.05, 1.22))
    cc = P(sh, 'c0', (0.5, 0.5)); c1 = P(sh, 'c1', cc)
    def drawi(j, a):
        img = graded(frames[j][0], P(sh, 'grade', 'sat'))
        ImgCam(img, lerp(z0, z1, k), lerp(cc[0], c1[0], k), lerp(cc[1], c1[1], k)).draw(c, a)
    drawi(i, 255)
    tin = t - i * seg
    if i > 0 and tin < 0.22:
        drawi(i - 1, 255 * (1 - tin / 0.22))
    f = F_title(110, 500)
    tracked(c, frames[i][1], W - 70, H - 72, f, WHITE, 255, 1.5, 'r', shadow=230)
    tag_tl(c, frames[i][2])

# ================================================================== maps
def _traffic(c, v, t, sh, tr):
    rng = random.Random(tr.get('seed', 3))
    lon0, lat0, lon1, lat1 = tr['box']
    fb = tr.get('fade_box'); fat = tr.get('fade_at', 1e9)
    col = tr.get('color', '#C9D3DC')
    icon = geo.plane_path(tr.get('size', 7))
    for i in range(tr.get('n', 120)):
        lo = rng.uniform(lon0, lon1); la = rng.uniform(lat0, lat1)
        hd = rng.uniform(0, 360); sp = rng.uniform(0.25, 0.55) * tr.get('speed', 1.0)
        lo2 = lon0 + (lo - lon0 + math.sin(math.radians(hd)) * sp * t) % (lon1 - lon0)
        la2 = lat0 + (la - lat0 + math.cos(math.radians(hd)) * sp * t) % (lat1 - lat0)
        a = 200
        if fb and fb[0] < lo2 < fb[2] and fb[1] < la2 < fb[3]:
            a *= 1 - smooth((t - fat - rng.uniform(0, 1.2)) / 0.5)
        if a <= 2: continue
        x, y = v.xy(lo2, la2)
        geo.draw_icon(c, icon, x, y, hd, col, a, 1.0, glow=False)

def sc_map(c, t, d, sh, X):
    k = smooth(clamp((t - P(sh, 'zoom_at', 0)) / max(0.1, P(sh, 'zoom_dur', d))))
    v0 = sh['v0']; v1 = P(sh, 'v1', v0)
    v = geo.lerp_view(v0, v1, k)
    hl_a = 255 * smooth(prog(t, P(sh, 'hl_at', 0.0), 0.5))
    geo.draw_base(c, v, P(sh, 'hl', ()), hl_a, hl2=P(sh, 'hl2', ()))
    for rg in P(sh, 'rings', []):
        kk = prog(t, rg['at'], 0.9)
        if kk <= 0: continue
        x, y = v.xy(*rg['ll']); x2, _ = v.xy(rg['ll'][0] + rg['r_deg'], rg['ll'][1])
        r = abs(x2 - x) * e_out(kk)
        c.drawCircle(x, y, r, paint(rg.get('color', RED), 30 * smooth(kk)))
        pp = paint(rg.get('color', RED), 200 * smooth(kk), 'stroke', 2)
        pp.setPathEffect(skia.DashPathEffect.Make([12, 8], 0))
        c.drawCircle(x, y, r, pp)
    tr = P(sh, 'traffic')
    if tr: _traffic(c, v, t, sh, tr)
    for rt in P(sh, 'routes', []):
        kk = e_io(prog(t, rt['at'], rt.get('dur', 1.5)))
        icon = {'plane': lambda: geo.plane_path(rt.get('isz', 11)), 'b2': lambda: geo.b2_path(rt.get('isz', 18)),
                'ship': lambda: geo.ship_path(rt.get('isz', 20))}.get(rt.get('icon'), lambda: None)()
        geo.route(c, v, rt['a'], rt['b'], kk, rt.get('color', ORANGE), 255 * rt.get('alpha', 1), rt.get('curve', 0.18),
                  rt.get('dash', True), rt.get('w', 2.6), icon, 1.0, head=rt.get('head', True), trail=rt.get('trail'))
        if rt.get('label') and kk > 0.98:
            x, y = v.xy(*rt['b'])
    sw = P(sh, 'swarm')
    if sw:
        rng = random.Random(5)
        icon = geo.plane_path(sw.get('isz', 9))
        for i in range(sw['n']):
            a_ll = sw['srcs'][i % len(sw['srcs'])]; b_ll = sw['dsts'][i % len(sw['dsts'])]
            a_ll = (a_ll[0] + rng.uniform(-1.5, 1.5), a_ll[1] + rng.uniform(-1.2, 1.2))
            b_ll = (b_ll[0] + rng.uniform(-1.2, 1.2), b_ll[1] + rng.uniform(-1, 1))
            st = sw['at'] + i * sw.get('stagger', 0.08)
            kk = clamp((t - st) / sw.get('dur', 4.5))
            if kk <= 0: continue
            geo.route(c, v, a_ll, b_ll, kk, sw.get('color', ORANGE), 150, 0.12 + rng.uniform(-0.05, 0.05), False, 1.2,
                      icon if kk < 1 else None, 1.0, head=False, trail=0.22)
    for ar in P(sh, 'arcs', []):
        n = ar.get('n', 1)
        rng = random.Random(ar.get('seed', 1))
        for i in range(n):
            st = ar['at'] + i * ar.get('stagger', 0.07)
            dur = ar.get('dur', 1.6)
            kk = clamp((t - st) / dur)
            if kk <= 0: continue
            a_ll = (ar['a'][0] + rng.uniform(-0.6, 0.6), ar['a'][1] + rng.uniform(-0.6, 0.6))
            b_ll = (ar['b'][0] + rng.uniform(-0.15, 0.15), ar['b'][1] + rng.uniform(-0.15, 0.15))
            stop = 1.0
            icpt = i < ar.get('intercepted', 0)
            if icpt: stop = rng.uniform(0.72, 0.9)
            kd = min(kk / stop, 1.0) * stop
            if kk < stop:
                geo.route(c, v, a_ll, b_ll, kd, ar.get('color', RED), 255, ar.get('curve', -0.22), False, 2.2, None, trail=0.25)
            else:
                A = v.xy(*a_ll); B = v.xy(*b_ll)
                x, y = geo.bez(A, B, ar.get('curve', -0.22), stop)
                geo.burst(c, x, y, (kk - stop) / 0.25 if kk - stop < 0.25 else 1.0, '#FFE0A8' if icpt else '#FF8A5A')
    for s_ in P(sh, 'ships', []):
        kk = prog(t, s_['at'], 0.5)
        if kk <= 0: continue
        x, y = v.xy(*s_['ll'])
        y += (1 - e_out(kk)) * 30
        geo.draw_icon(c, geo.ship_path(s_.get('sz', 22)), x, y, s_.get('hd', 300), WHITE, 255 * smooth(kk), 1.0)
        if s_.get('text'):
            label(c, x, y, s_['text'], s_.get('sub'), 255 * smooth(kk), s_.get('side', 'r'), 26, dot=False, lead=s_.get('lead'))
    for pn in P(sh, 'pins', []):
        kk = prog(t, pn.get('at', 0.2), 0.4)
        if kk <= 0: continue
        x, y = v.xy(*pn['ll'])
        label(c, x, y, pn['text'], pn.get('sub'), 255 * smooth(kk), pn.get('side', 'r'), pn.get('size', 28),
              lead=pn.get('lead'), dotcolor=pn.get('color', ORANGE), dot=pn.get('dot', True))
    tl = P(sh, 'title')
    if tl:
        bottom_shade(c, 200)
        lower_title(c, t, tl.get('text', ''), tl.get('sub'), tl.get('at', 0.3), size=tl.get('size', 58), lines=tl.get('lines'))
    if P(sh, 'date'): tag_date(c, sh['date'], 255 * smooth(prog(t, 0.1, 0.3)))
    ct = P(sh, 'counter')
    if ct:
        kk = prog(t, ct['at'], ct.get('dur', 3))
        val = int(round(ct['n'] * e_io(kk)))
        f = F_title(96, 500)
        tracked(c, f"{ct.get('prefix', '')}{val}", W - 80, H - 120, f, ORANGE, 255 * smooth(prog(t, ct['at'], 0.3)), 1, 'r', shadow=200)
        tracked(c, ct['label'], W - 80, H - 78, F_mono(16, 500), '#D6DCE2', 255 * smooth(prog(t, ct['at'], 0.3)), 1.6, 'r')

# ================================================================== paper transcript card
def sc_quote(c, t, d, sh, X):
    if P(sh, 'bgimg'):
        img = graded(sh['bgimg'], 'blur')
        ImgCam(img, 1.1 + 0.04 * t / d, 0.5, 0.5).draw(c)
    else:
        dark_bg(c, t, grid=False, glow=(W * 0.4, H * 0.45, '#24313E', 900))
    k = prog(t, 0.0, 0.45)
    cw, chh = P(sh, 'w', 1120), P(sh, 'h', 330)
    cx, cy = P(sh, 'cx', W * 0.46), H / 2 + (1 - e_out(k)) * 40
    c.save(); c.translate(cx, cy); c.rotate(P(sh, 'rot', -1.2))
    al = 255 * smooth(k)
    c.drawRect(skia.Rect.MakeXYWH(-cw / 2 + 8, -chh / 2 + 22, cw, chh), paint('#000000', al * 0.6, blur=26))
    c.drawRect(skia.Rect.MakeXYWH(-cw / 2, -chh / 2, cw, chh), paint(CREAM, al))
    # paper texture speckle
    rng = np.random.default_rng(3)
    pk = paint('#B8AE98', al * 0.25)
    for i in range(140):
        c.drawCircle(-cw / 2 + rng.uniform(0, cw), -chh / 2 + rng.uniform(0, chh), rng.uniform(0.4, 1.3), pk)
    fm = F_mono(12, 500)
    x0 = -cw / 2 + 40
    tracked(c, P(sh, 'head_l', 'ON THE RECORD'), x0, -chh / 2 + 36, fm, '#7C756A', al, 1.4)
    tracked(c, P(sh, 'head_r', 'STATEMENT · TRANSCRIPT'), cw / 2 - 40, -chh / 2 + 36, fm, '#7C756A', al, 1.4, 'r')
    fq = F_cond(P(sh, 'size', 44), 500)
    q = sh['quote']
    lines = wrap(q, fq, cw - 90)
    total = len(q)
    t0 = P(sh, 'type_at', 0.45); t1 = P(sh, 'type_end', d * 0.8)
    nch = int(total * clamp((t - t0) / max(0.1, t1 - t0)))
    lh = P(sh, 'size', 44) * 1.2
    y = -chh / 2 + 100
    shown = 0
    hl = P(sh, 'hl')
    for ln in lines:
        rem = max(0, nch - shown)
        part = ln[:rem]
        text(c, part, x0, y, fq, INK, 'l', a=al)
        if hl and hl in ln and rem >= ln.index(hl) + len(hl):
            i0 = ln.index(hl)
            xa = x0 + fq.measureText(ln[:i0]); xb = x0 + fq.measureText(ln[:i0 + len(hl)])
            kk = clamp((t - (t0 + (shown + i0 + len(hl)) / total * (t1 - t0))) / 0.35)
            c.drawLine(xa, y + 9, xa + (xb - xa) * e_out(kk), y + 9, paint(RED, al, 'stroke', 4))
        if 0 < rem < len(ln) and int(t * 2.4) % 2 == 0:
            xc = x0 + fq.measureText(part) + 3
            c.drawRect(skia.Rect.MakeXYWH(xc, y - lh * 0.62, 3, lh * 0.7), paint(INK, al))
        shown += len(ln) + 1
        y += lh
    c.drawLine(x0, chh / 2 - 58, cw / 2 - 40, chh / 2 - 58, paint('#B0A794', al, 'stroke', 1.2))
    tracked(c, P(sh, 'src', ''), x0, chh / 2 - 30, fm, '#6E675C', al, 1.3)
    c.restore()

# ================================================================== text cards
def sc_text(c, t, d, sh, X):
    bg = P(sh, 'bg', 'dark')
    if bg == 'dark': dark_bg(c, t, grid=P(sh, 'grid', False), glow=P(sh, 'glow'))
    elif bg == 'black': c.clear(C('#050607'))
    else:
        img = graded(bg, P(sh, 'grade', 'satdark'))
        ImgCam(img, 1.08 + 0.05 * t / d, 0.5, 0.5).draw(c)
    if P(sh, 'lower'):
        lower_title(c, t, '', P(sh, 'sub'), P(sh, 'at', 0.2), size=P(sh, 'size', 64), lines=sh['lines'])
    else:
        center_title(c, t, sh['rows'], P(sh, 'at', 0.15), sub=P(sh, 'sub'), y=P(sh, 'y'))
    for ex in P(sh, 'extra', []):     # extra rows appearing later (lists)
        kk = prog(t, ex['at'], 0.35)
        if kk <= 0: continue
        f = F_title(ex.get('size', 44), 500)
        tracked(c, ex['text'], ex.get('x', 70), ex['y'] + (1 - e_out(kk)) * 14, f, ex.get('color', WHITE), 255 * smooth(kk), 0.8, ex.get('align', 'l'), shadow=200)
        if ex.get('sub'):
            tracked(c, ex['sub'], ex.get('x', 70), ex['y'] + 30, F_mono(15, 500), GRAYT, 255 * smooth(kk), 1.4, ex.get('align', 'l'))

def sc_stat(c, t, d, sh, X):
    bg = P(sh, 'bg')
    if bg:
        ImgCam(graded(bg, P(sh, 'grade', 'satdark')), 1.08 + 0.05 * t / d, 0.5, 0.5).draw(c)
    else:
        dark_bg(c, t, grid=False, glow=(W / 2, H / 2, '#2A2014', 700))
    k = prog(t, P(sh, 'at', 0.1), P(sh, 'count_dur', 1.2))
    v = sh['value']
    if P(sh, 'count', True) and isinstance(v, (int, float)):
        val = v * e_out(k)
        s = f"{val:,.0f}" if P(sh, 'fmt') is None else sh['fmt'].format(val)
    else:
        s = str(v)
    s = P(sh, 'prefix', '') + s + P(sh, 'suffix', '')
    a = 255 * smooth(prog(t, P(sh, 'at', 0.1), 0.3))
    f = F_title(P(sh, 'size', 190), 600)
    cx = P(sh, 'x', W / 2); al = P(sh, 'align', 'c')
    tracked(c, s, cx, H / 2 + 30, f, P(sh, 'color', ORANGE), a, 2, al, shadow=150)
    f2 = F_title(40, 500)
    kk = prog(t, P(sh, 'label_at', 0.4), 0.35)
    tracked(c, P(sh, 'label', '').upper(), cx, H / 2 + 100, f2, WHITE, 255 * smooth(kk), 1.2, al)
    if P(sh, 'sub'):
        tracked(c, sh['sub'].upper(), cx, H / 2 + 140, F_mono(15, 500), GRAYT, 255 * smooth(kk), 1.6, al)

def sc_chapter(c, t, d, sh, X):
    c.clear(C('#06080A'))
    k = prog(t, 0.05, 0.6)
    a = 255 * smooth(k) * clamp((d - t) / 0.25)
    x = 140; y = H / 2 + 10
    fm = F_mono(18, 500)
    tracked(c, sh['num'], x, y - 82, fm, ORANGE, a, 3)
    c.drawLine(x, y - 66, x + 90 + 400 * e_out(prog(t, 0.15, 0.8)), y - 66, paint(ORANGE, a * 0.8, 'stroke', 1.5))
    f = F_title(118, 500)
    s = sh['title']
    n = int(len(s) * clamp((t - 0.2) / 0.5)) if P(sh, 'typed', True) else len(s)
    tracked(c, s[:max(n, 1)], x - 4, y + 52, f, WHITE, a, 2, shadow=150)
    if P(sh, 'sub'):
        tracked(c, sh['sub'], x, y + 98, F_mono(16, 500), GRAYT, a * smooth(prog(t, 0.5, 0.4)), 1.6)

# ================================================================== bars / checklist / grid
def _hatch_rect(c, x, y, w, h, color, a):
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y, w, h))
    p = paint(color, a, 'stroke', 3)
    for xx in np.arange(x - h, x + w + h, 10):
        c.drawLine(xx, y + h, xx + h, y, p)
    c.restore()

def sc_bars(c, t, d, sh, X):
    dark_bg(c, t, grid=False)
    x0 = 140; y = P(sh, 'y0', 300)
    tracked(c, P(sh, 'head', ''), x0, y - 70, F_mono(16, 500), CYAN, 255 * smooth(prog(t, 0.05, 0.3)), 2)
    maxv = P(sh, 'max', 100); full = P(sh, 'full', 1300)
    for r in sh['rows']:
        kk = prog(t, r['at'], 0.8)
        a = 255 * smooth(prog(t, r['at'], 0.3))
        tracked(c, r['name'].upper(), x0, y, F_title(34, 500), WHITE, a, 1)
        bw = full * r['v'] / maxv * e_out(kk)
        solid = bw * r.get('solid', 1.0)
        c.drawRect(skia.Rect.MakeXYWH(x0, y + 18, solid, 34), paint(r['color'], a))
        if solid < bw: _hatch_rect(c, x0 + solid, y + 18, bw - solid, 34, r['color'], a)
        tracked(c, r['txt'], x0 + bw + 18, y + 48, F_title(32, 500), r['color'], a * smooth(prog(t, r['at'] + 0.5, 0.3)), 1)
        if r.get('note'):
            tracked(c, r['note'].upper(), x0, y + 78, F_mono(13, 500), GRAYT, a * 0.9, 1.4)
        y += P(sh, 'gap', 150)

def sc_checklist(c, t, d, sh, X):
    dark_bg(c, t, grid=False, glow=(W * 0.3, H * 0.4, '#1D2733', 900))
    x0, y = 180, P(sh, 'y0', 250)
    tracked(c, P(sh, 'head', 'INDICATORS · AS OF 14 DEC 2026'), x0, y - 80, F_mono(17, 500), ORANGE, 255 * smooth(prog(t, 0.05, 0.3)), 2.5)
    for r in sh['rows']:
        kk = prog(t, r['at'], 0.35)
        a = 255 * smooth(kk)
        if a <= 0: y += P(sh, 'gap', 92); continue
        dy = (1 - e_out(kk)) * 12
        tracked(c, r['text'].upper(), x0 + 64, y + dy, F_title(54, 500), WHITE, a, 1)
        ks = prog(t, r.get('st_at', r['at'] + 0.6), 0.3)
        st, col = r['status'], r['color']
        bx = x0; by = y - 36 + dy
        c.drawRect(skia.Rect.MakeXYWH(bx, by, 38, 38), paint('#9AA3AD', a * 0.8, 'stroke', 2))
        if ks > 0:
            if st.startswith('YES'):
                pth = skia.Path(); pth.moveTo(bx + 8, by + 20); pth.lineTo(bx + 16, by + 29); pth.lineTo(bx + 31, by + 9)
                c.drawPath(pth, paint(col, 255 * smooth(ks), 'stroke', 5))
            elif st == 'NO':
                c.drawLine(bx + 9, by + 9, bx + 29, by + 29, paint(col, 255 * smooth(ks), 'stroke', 4))
                c.drawLine(bx + 29, by + 9, bx + 9, by + 29, paint(col, 255 * smooth(ks), 'stroke', 4))
            else:
                c.drawLine(bx + 9, by + 19, bx + 29, by + 19, paint(col, 255 * smooth(ks), 'stroke', 4))
            f = F_mono(26, 600)
            tracked(c, st, W - 220, y + dy - 6, f, col, 255 * smooth(ks), 2.4, 'r')
        c.drawLine(x0, y + 26, W - 220, y + 26, paint('#2A3440', a, 'stroke', 1))
        y += P(sh, 'gap', 92)

def icon_bomb(c, x, y, s, color, a):
    p = skia.Path()
    p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - s * 0.18, y - s * 0.5, s * 0.36, s * 0.86), s * 0.18, s * 0.18))
    c.drawPath(p, paint(color, a))
    c.drawRect(skia.Rect.MakeXYWH(x - s * 0.26, y + s * 0.3, s * 0.52, s * 0.08), paint(color, a))

def icon_can(c, x, y, s, color, a):
    c.drawRoundRect(skia.Rect.MakeXYWH(x - s * 0.28, y - s * 0.42, s * 0.56, s * 0.84), 6, 6, paint(color, a))
    c.drawLine(x - s * 0.28, y - s * 0.12, x + s * 0.28, y - s * 0.12, paint('#0A0C10', a, 'stroke', 2))
    c.drawLine(x - s * 0.28, y + s * 0.16, x + s * 0.28, y + s * 0.16, paint('#0A0C10', a, 'stroke', 2))

def icon_missile(c, x, y, s, color, a):
    p = skia.Path(); p.moveTo(x, y - s * 0.5); p.lineTo(x + s * 0.1, y - s * 0.3); p.lineTo(x + s * 0.1, y + s * 0.35)
    p.lineTo(x + s * 0.22, y + s * 0.5); p.lineTo(x - s * 0.22, y + s * 0.5); p.lineTo(x - s * 0.1, y + s * 0.35); p.lineTo(x - s * 0.1, y - s * 0.3); p.close()
    c.drawPath(p, paint(color, a))

ICONS = {'bomb': icon_bomb, 'can': icon_can, 'missile': icon_missile}

def sc_grid(c, t, d, sh, X):
    dark_bg(c, t, grid=False, glow=(W / 2, H / 2, '#1B2530', 800))
    groups = sh['groups']   # [(n, color, at, label)]
    n = sum(g[0] for g in groups)
    cols = P(sh, 'cols', n); s = P(sh, 'size', 70); gap = P(sh, 'gap', 26)
    rows = math.ceil(n / cols)
    tw = cols * s + (cols - 1) * gap
    x0 = W / 2 - tw / 2 + s / 2; y0 = P(sh, 'y0', H / 2 - (rows - 1) * (s + gap) / 2 - 20)
    fn = ICONS[P(sh, 'icon', 'bomb')]
    i = 0
    for gi, (gn, col, at, lab) in enumerate(groups):
        for j in range(gn):
            kk = prog(t, at + j * P(sh, 'stagger', 0.06), 0.25)
            x = x0 + (i % cols) * (s + gap); y = y0 + (i // cols) * (s * 1.3 + gap)
            fn(c, x, y + (1 - e_out(kk)) * 16, s, '#2A3440', 255)
            if kk > 0: fn(c, x, y + (1 - e_out(kk)) * 16, s, col, 255 * smooth(kk))
            i += 1
    for (gn, col, at, lab), ly in zip(groups, P(sh, 'label_y', [])):
        if lab:
            kk = prog(t, at + 0.3, 0.3)
            tracked(c, lab, W / 2, ly, F_title(40, 500), col, 255 * smooth(kk), 1.2, 'c')
    if P(sh, 'head'):
        tracked(c, sh['head'], W / 2, 170, F_mono(17, 500), CYAN, 255 * smooth(prog(t, 0.05, 0.3)), 2.5, 'c')

# ================================================================== terrain
def sc_terrain(c, t, d, sh, X):
    c.clear(C('#04070A'))
    k = cam_k(t, d)
    name = sh['dem']; crop = P(sh, 'crop'); step = P(sh, 'step', 2); ex = P(sh, 'exag', 2.6)
    Z, xs, ys = terrain.dem(name, crop, step)
    zc = (Z.mean() - Z.min() + 220 / ex) * ex * 0.7
    tg = P(sh, 'target', (0, 0)); tg1 = P(sh, 'target1', tg)
    az = lerp(*P(sh, 'az', (-20, 10)), k); el = lerp(*P(sh, 'el', (30, 30)), k); dist = lerp(*P(sh, 'dist', (9000, 7600)), k)
    cam = terrain.Cam3((lerp(tg[0], tg1[0], k), lerp(tg[1], tg1[1], k), zc), az, el, dist, P(sh, 'fov', 34))
    terrain.draw_terrain(c, name, cam, ex, crop, step, reveal=clamp((t + 0.6) / 0.9) if P(sh, 'build') else 1.0)
    W3 = lambda x, y, dep=None, za=None: terrain.world(name, x, y, dep, za, ex, crop, step)
    for sf_ in P(sh, 'shafts', []):
        kk = prog(t, sf_['at'], 0.6)
        if kk <= 0: continue
        top = W3(sf_['x'], sf_['y'], 0); bot = W3(sf_['x'], sf_['y'], sf_['depth'])
        terrain.tunnel(c, cam, [top + [0, 0, 260], top, bot] if sf_.get('beam') else [top, bot], e_out(kk), 255, 4, '#FFD58A', '#FFB347')
    for tn in P(sh, 'tunnels', []):
        kk = prog(t, tn['at'], tn.get('dur', 1.2))
        pts = [W3(x, y, dep) if za is None else W3(x, y, None, za) for (x, y, dep, za) in [(p + (None,))[:4] for p in tn['pts']]]
        terrain.tunnel(c, cam, pts, e_io(kk), 255, tn.get('w', 5))
    for bm in P(sh, 'bombs', []):
        kk = prog(t, bm['at'], bm.get('dur', 0.9))
        if kk <= 0: continue
        top = W3(bm['x'], bm['y'], 0) + [0, 0, 1400]
        bot = W3(bm['x'], bm['y'], bm.get('depth', 60))
        if kk < 1:
            pnt = top + (bot - top) * e_in(kk)
            X1, Y1, _ = cam.proj(np.array([pnt, pnt + [0, 0, 180]]))
            glow_line(c, [(X1[1], Y1[1]), (X1[0], Y1[0])], '#FFF4D8', 3, 255, 10, '#FFB347')
        else:
            X1, Y1, _ = cam.proj(np.array([bot]))
            geo.burst(c, X1[0], Y1[0], clamp((t - bm['at'] - bm.get('dur', 0.9)) / 0.7), '#FFC47A', 255, 70)
    for lb in P(sh, 'labels', []):
        kk = prog(t, lb.get('at', 0.3), 0.4)
        if kk <= 0: continue
        p3 = W3(lb['x'], lb['y'], lb.get('depth', 0)) + [0, 0, lb.get('up', 0)]
        Xp, Yp, _ = cam.proj(np.array([p3]))
        label(c, Xp[0], Yp[0], lb['text'], lb.get('sub'), 255 * smooth(kk), lb.get('side', 'r'), lb.get('size', 26),
              lead=lb.get('lead'), dot=lb.get('dot', True))
    hd = P(sh, 'head')
    if hd:
        kk = prog(t, hd.get('at', 0.1), 0.4)
        if hd.get('tag'): tracked(c, hd['tag'], 52, 70, F_mono(13, 500), ORANGE, 255 * smooth(kk), 1.6)
        tracked(c, hd['text'], 50, 112, F_title(44, 500), WHITE, 255 * smooth(kk), 1, shadow=200)
    bt = P(sh, 'bottom')
    if bt:
        kk = prog(t, bt.get('at', 0.4), 0.4)
        tracked(c, bt['text'], W / 2, H - 120, F_title(54, 500), bt.get('color', ORANGE), 255 * smooth(kk), 1, 'c', shadow=230)
        if bt.get('sub'): tracked(c, bt['sub'], W / 2, H - 86, F_mono(14, 500), GRAYT, 255 * smooth(kk), 1.4, 'c')

def sc_profile(c, t, d, sh, X):
    c.clear(C('#05080B'))
    xs, zs = terrain.profile(sh['dem'], P(sh, 'row', 0.5), P(sh, 'crop'))
    x0, x1 = 140, W - 140
    zmin, zmax = P(sh, 'zr', (zs.min() - 200, zs.max() + 60))
    ys0, ys1 = H - 140, 250
    def sx(x): return x0 + (x - xs[0]) / (xs[-1] - xs[0]) * (x1 - x0)
    def sy(z): return ys0 + (z - zmin) / (zmax - zmin) * (ys1 - ys0)
    k = prog(t, 0.0, 0.8)
    n = max(2, int(len(xs) * e_out(k)))
    pth = skia.Path(); pth.moveTo(sx(xs[0]), sy(zs[0]))
    for x, z in zip(xs[1:n], zs[1:n]): pth.lineTo(sx(x), sy(z))
    fillp = skia.Path(pth); fillp.lineTo(sx(xs[n - 1]), ys0 + 40); fillp.lineTo(sx(xs[0]), ys0 + 40); fillp.close()
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 250), skia.Point(0, H)], [C('#5A3B1E', 200), C('#1B120A', 230)]))
    c.drawPath(fillp, p)
    c.drawPath(pth, paint(CYAN, 255, 'stroke', 3))
    tracked(c, P(sh, 'head', 'TERRAIN PROFILE · COPERNICUS DEM · VERTICAL SCALE EXAGGERATED'), 52, 70, F_mono(13, 500), GREEN, 220, 1.6)
    tracked(c, 'SCHEMATIC', W - 52, 70, F_mono(13, 500), ORANGE, 220, 1.6, 'r')
    ridge_i = int(np.argmax(zs)); rx, rz = xs[ridge_i], zs[ridge_i]
    for an in P(sh, 'ann', []):
        kk = prog(t, an['at'], 0.5)
        if kk <= 0: continue
        a = 255 * smooth(kk)
        if an['kind'] == 'ridge':
            pin(c, sx(rx), sy(rz), a)
            tracked(c, an['text'], sx(rx) + 14, sy(rz) - 10, F_title(28, 500), WHITE, a, 0.6, shadow=200)
        elif an['kind'] == 'depth':
            zz = rz - an['m']
            yy = sy(zz)
            xa, xb = sx(rx + an.get('x0', -900)), sx(rx + an.get('x1', 900))
            col = an.get('color', ORANGE)
            pp = paint(col, a, 'stroke', 2); pp.setPathEffect(skia.DashPathEffect.Make([9, 7], 0))
            c.drawLine(sx(rx), sy(rz), sx(rx), sy(rz) + (yy - sy(rz)) * e_out(kk), paint(col, a, 'stroke', 2))
            c.drawLine(xa, yy, xa + (xb - xa) * e_out(kk), yy, pp)
            tracked(c, an['text'], xb + 12, yy + 9, F_title(26, 500), col, a, 0.6, shadow=200)
            if an.get('sub'): tracked(c, an['sub'], xb + 12, yy + 32, F_mono(12, 500), GRAYT, a, 1.2)
        elif an['kind'] == 'hall':
            zz = rz - an['m']
            yy = sy(zz)
            xa, xb = sx(rx + an['x0']), sx(rx + an['x1'])
            glow_line(c, [(xa, yy), (xa + (xb - xa) * e_out(kk), yy)], WHITE, 5, a, 14, '#BFF4FF')
            if an.get('text'): tracked(c, an['text'], xa, yy + 34, F_mono(13, 500), '#D6DCE2', a, 1.4)
        elif an['kind'] == 'bomb':
            zz = rz - an['m'] * e_out(kk)
            xb = sx(rx + an.get('x', 0))
            icon_bomb(c, xb, sy(zz) - 30, 54, ORANGE, a)

# ================================================================== bomb
def draw_gbu(c, cx, cy, L, xray=0.0, a=255, rot=0):
    """side view of a large penetrator bomb; L = length px"""
    r = L * 0.055
    c.save(); c.translate(cx, cy); c.rotate(rot)
    body = skia.Path()
    xn, xt = L * 0.5, -L * 0.42
    body.moveTo(xt, -r); body.lineTo(xn - L * 0.16, -r)
    body.cubicTo(xn - L * 0.05, -r, xn, -r * 0.45, xn, 0)
    body.cubicTo(xn, r * 0.45, xn - L * 0.05, r, xn - L * 0.16, r)
    body.lineTo(xt, r); body.lineTo(xt - L * 0.06, r * 0.7); body.lineTo(xt - L * 0.06, -r * 0.7); body.close()
    sa = a * (1 - xray * 0.85)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -r), skia.Point(0, r)],
                [C('#4A4A44', int(sa)), C('#BDBAAE', int(sa)), C('#77756C', int(sa)), C('#2A2A27', int(sa))], [0, 0.32, 0.6, 1]))
    c.drawPath(body, p)
    c.drawPath(body, paint('#E8E2CF', a * (0.25 + 0.6 * xray), 'stroke', 1.6))
    # fins
    for sgn in (-1, 1):
        f = skia.Path(); f.moveTo(xt + L * 0.02, sgn * r); f.lineTo(xt - L * 0.07, sgn * r * 2.7); f.lineTo(xt - L * 0.12, sgn * r * 2.7)
        f.lineTo(xt - L * 0.06, sgn * r); f.close()
        c.drawPath(f, paint('#6E6C64', sa)); c.drawPath(f, paint('#E8E2CF', a * 0.35 * (0.5 + xray), 'stroke', 1.2))
    c.drawRect(skia.Rect.MakeXYWH(L * 0.12, -r, L * 0.035, 2 * r), paint('#D8A21E', sa))
    if xray > 0:
        ex = skia.Rect.MakeXYWH(-L * 0.18, -r * 0.42, L * 0.36, r * 0.84)
        c.drawRect(ex, paint('#FFB347', a * xray * 0.6, blur=14))
        c.drawRoundRect(ex, 6, 6, paint('#FFE2A8', a * xray))
        c.drawRect(skia.Rect.MakeXYWH(-L * 0.18, -r * 0.9, L * 0.62, r * 1.8), paint('#9AA3AD', a * xray * 0.6, 'stroke', 1.2))
    c.restore()

def sc_bomb(c, t, d, sh, X):
    dark_bg(c, t, grid=False, glow=(W * 0.42, H * 0.55, '#2A2A26', 800))
    k = cam_k(t, d)
    L = lerp(*P(sh, 'L', (1100, 1180)), k)
    xr = smooth(prog(t, P(sh, 'xray_at', 99), 0.6))
    draw_gbu(c, P(sh, 'cx', W * 0.42) + lerp(-20, 20, k), H * 0.52, L, xr, 255, P(sh, 'rot', 0))
    if P(sh, 'name'):
        kk = prog(t, 0.1, 0.4)
        tracked(c, sh['name'], 70, 110, F_title(64, 500), WHITE, 255 * smooth(kk), 1.5, shadow=200)
        tracked(c, P(sh, 'name_sub', ''), 72, 146, F_mono(14, 500), CYAN, 255 * smooth(kk), 2)
    y = P(sh, 'spec_y', 120)
    for sp in P(sh, 'specs', []):
        kk = prog(t, sp['at'], 0.35)
        a = 255 * smooth(kk)
        tracked(c, sp['k'], W - 520, y, F_mono(13, 500), GRAYT, a, 1.4)
        tracked(c, sp['v'], W - 90, y + 2, F_title(30, 500), sp.get('color', WHITE), a, 1, 'r')
        c.drawLine(W - 520, y + 16, W - 90, y + 16, paint('#2E3843', a, 'stroke', 1))
        y += 52
    bt = P(sh, 'bottom')
    if bt:
        kk = prog(t, bt.get('at', 0.4), 0.4)
        tracked(c, bt['text'], W / 2, H - 110, F_title(52, 500), bt.get('color', ORANGE), 255 * smooth(kk), 1, 'c')

def sc_layers(c, t, d, sh, X):
    c.clear(C('#05080B'))
    x0, x1 = 560, 1360
    y = 200
    ys = []
    for (nm, col, th) in sh['layers']:
        c.drawRect(skia.Rect.MakeXYWH(x0, y, x1 - x0, th), paint(col, 255))
        tracked(c, nm, x1 + 30, y + th / 2 + 6, F_mono(15, 500), '#C9D0D7', 230, 1.6)
        ys.append((y, th)); y += th
    k = prog(t, P(sh, 'drop_at', 0.5), P(sh, 'drop_dur', 1.4))
    stop = P(sh, 'stop_y', 640)
    by = lerp(60, stop, e_in(k) if k < 1 else 1)
    draw_gbu(c, (x0 + x1) / 2, by, 300, 0, 255, 90)
    if k >= 1:
        kk = clamp((t - P(sh, 'drop_at', 0.5) - P(sh, 'drop_dur', 1.4)) / 0.8)
        geo.burst(c, (x0 + x1) / 2, stop + 150, kk, '#FFC47A', 255, 110)
    tracked(c, P(sh, 'head', 'PENETRATION · SCHEMATIC'), 52, 70, F_mono(13, 500), GREEN, 220, 1.6)
    if P(sh, 'note'):
        tracked(c, sh['note'], 52, H - 60, F_mono(14, 500), GRAYT, 230, 1.4)

# ================================================================== sky / reconstruction
def _sky(c, mode, t):
    cols = {'dusk': ['#0B1022', '#1E2140', '#5A3346', '#B5603A'], 'night': ['#03050A', '#070B14', '#0D1422', '#1A2333'],
            'day': ['#3E5F86', '#6E8FB3', '#A9C0D6', '#D9C9B3'], 'dawn': ['#0F1A2E', '#2E3E5E', '#9A6B5E', '#E0A070']}[mode]
    p = skia.Paint()
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, H)], [C(x) for x in cols], [0, 0.45, 0.78, 1]))
    c.drawRect(skia.Rect.MakeWH(W, H), p)
    if mode in ('night', 'dusk'):
        rng = np.random.default_rng(11)
        for i in range(260):
            x, y = rng.uniform(0, W), rng.uniform(0, H * 0.6)
            tw = 0.6 + 0.4 * math.sin(t * rng.uniform(1, 3) + i)
            c.drawCircle(x, y, rng.uniform(0.5, 1.5), paint('#FFFFFF', 120 * tw * (1 - y / (H * 0.6))))

def _ridge_line(seed=4, base=H * 0.72, amp=110):
    rng = np.random.default_rng(seed)
    xs = np.linspace(-50, W + 50, 220)
    y = np.zeros_like(xs)
    for f, a in [(1.5, 1.0), (3.7, 0.45), (8.0, 0.2), (19, 0.08)]:
        y += a * np.sin(xs / W * f * math.pi + rng.uniform(0, 6))
    return xs, base - amp * (y - y.min()) / (y.max() - y.min())

def sc_recon(c, t, d, sh, X):
    mode = P(sh, 'sky', 'dusk')
    _sky(c, mode, t)
    for st in P(sh, 'streaks', []):          # missile launches rising
        kk = prog(t, st['at'], st.get('dur', 2.2))
        if kk <= 0: continue
        x0 = st['x']; y0 = H * 0.7
        x1 = x0 + st.get('dx', 120); y1 = -60
        hx = lerp(x0, x1, e_in(kk) * 0.9 + kk * 0.1); hy = lerp(y0, y1, e_in(kk) * 0.9 + kk * 0.1)
        glow_line(c, [(x0, y0), (hx, hy)], '#FFE2B0', 2.5, 255 * (1 - 0.6 * kk), 12, '#FF9A40')
        c.drawCircle(hx, hy, 6, paint('#FFFFFF', 255 * (1 - kk)))
        c.drawCircle(hx, hy, 26, paint('#FFB347', 160 * (1 - kk), blur=12))
    for fl in P(sh, 'flashes', []):
        kk = prog(t, fl['at'], 0.9)
        if 0 < kk < 1:
            p = skia.Paint()
            p.setShader(skia.GradientShader.MakeRadial(skia.Point(fl['x'], H * 0.72), 600, [C('#FFC47A', int(200 * (1 - kk))), C('#FFC47A', 0)]))
            c.drawRect(skia.Rect.MakeWH(W, H), p)
    for pl in P(sh, 'planes', []):
        kk = prog(t, pl.get('at', 0), d)
        x = lerp(pl['x0'], pl['x1'], kk); y = lerp(pl['y0'], pl['y1'], kk)
        c.save(); c.translate(x, y); c.scale(1, 0.32); c.rotate(pl.get('rot', 90))
        c.drawPath(geo.b2_path(pl.get('sz', 60)), paint('#05070A', 255))
        c.restore()
    xs, ys = _ridge_line(P(sh, 'seed', 4), H * P(sh, 'ridge_y', 0.74), P(sh, 'amp', 120))
    pth = skia.Path(); pth.moveTo(xs[0], H + 10)
    for x, y in zip(xs, ys): pth.lineTo(x, y)
    pth.lineTo(xs[-1], H + 10); pth.close()
    c.drawPath(pth, paint('#040507', 255))
    if P(sh, 'lights'):
        rng = np.random.default_rng(2)
        for i in range(18):
            x = rng.uniform(W * 0.3, W * 0.7); y = H * 0.86 + rng.uniform(-10, 30)
            c.drawCircle(x, y, 2, paint('#FFD9A0', 200)); c.drawCircle(x, y, 9, paint('#FFB347', 50, blur=6))
    lt = P(sh, 'title')
    if lt: lower_title(c, t, lt.get('text', ''), lt.get('sub'), lt.get('at', 0.3), size=lt.get('size', 60), lines=lt.get('lines'))
    ct = P(sh, 'center')
    if ct: center_title(c, t, ct['rows'], ct.get('at', 0.3), sub=ct.get('sub'))

def sc_b2(c, t, d, sh, X):
    mode = P(sh, 'sky', 'dusk')
    _sky(c, mode, t)
    k = clamp(t / d)
    pls = P(sh, 'planes', [dict(x0=W * 0.3, y0=H * 0.45, x1=W * 0.62, y1=H * 0.4, sz=70)])
    if mode == 'night':
        mx, my = W * 0.62, H * 0.3
        p = skia.Paint()
        p.setShader(skia.GradientShader.MakeRadial(skia.Point(mx, my), 900, [C('#3B4E6E', 150), C('#1A2538', 60), C('#000000', 0)], [0, 0.4, 1]))
        c.drawRect(skia.Rect.MakeWH(W, H), p)
        c.drawCircle(mx, my, 38, paint('#DDE6F2', 230)); c.drawCircle(mx, my, 70, paint('#AFC3DD', 60, blur=30))
    for i, pl in enumerate(pls):
        x = lerp(pl['x0'], pl['x1'], k); y = lerp(pl['y0'], pl['y1'], k)
        c.save(); c.translate(x, y); c.scale(1, pl.get('squash', 0.3)); c.rotate(pl.get('rot', 90))
        bp = geo.b2_path(pl.get('sz', 70))
        c.drawPath(bp, paint('#06080C', 255))
        if mode == 'night': c.drawPath(bp, paint('#6F86A6', 170, 'stroke', 2.2))
        c.restore()
    if P(sh, 'horizon', True):
        xs, ys = _ridge_line(9, H * 0.93, 40)
        pth = skia.Path(); pth.moveTo(xs[0], H + 10)
        for x, y in zip(xs, ys): pth.lineTo(x, y)
        pth.lineTo(xs[-1], H + 10); pth.close()
        c.drawPath(pth, paint('#05060A', 255))
    if P(sh, 'name'):
        kk = prog(t, 0.15, 0.4)
        tracked(c, sh['name'], 70, 110, F_title(64, 500), WHITE, 255 * smooth(kk), 1.5, shadow=200)
        tracked(c, P(sh, 'name_sub', ''), 72, 146, F_mono(14, 500), CYAN, 255 * smooth(kk), 2)
    lt = P(sh, 'title')
    if lt: lower_title(c, t, lt.get('text', ''), lt.get('sub'), lt.get('at', 0.3), size=lt.get('size', 58), lines=lt.get('lines'))

# ================================================================== title / outro
def sc_title(c, t, d, sh, X):
    img = graded(P(sh, 'img', 'natanz_2026'), 'satdark')
    ImgCam(img, 1.25 + 0.1 * t / d, 0.42, 0.45).draw(c)
    # scan line
    yy = (t * 260) % (H + 200) - 100
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, yy - 60), skia.Point(0, yy)], [C(CYAN, 0), C(CYAN, 40)]))
    c.drawRect(skia.Rect.MakeXYWH(0, yy - 60, W, 60), p)
    c.drawLine(0, yy, W, yy, paint(CYAN, 70, 'stroke', 1))
    k = prog(t, 0.2, 0.6)
    a = 255 * smooth(k)
    tracked(c, 'SPECIAL FILE · 14 DEC 2026', W / 2, H / 2 - 140, F_mono(18, 500), ORANGE, a, 4, 'c')
    f = F_title(112, 600)
    tracked(c, 'IS THE US ABOUT', W / 2, H / 2 - 30, f, WHITE, a, 3, 'c', shadow=200)
    tracked(c, 'TO STRIKE IRAN?', W / 2, H / 2 + 92, f, WHITE, a, 3, 'c', shadow=200)
    k2 = prog(t, 0.9, 0.5)
    c.drawLine(W / 2 - 330 * e_out(k2), H / 2 + 132, W / 2 + 330 * e_out(k2), H / 2 + 132, paint(ORANGE, 255, 'stroke', 2))
    tracked(c, "HERE'S WHAT YOU'D SEE", W / 2, H / 2 + 186, F_title(44, 500), ORANGE, 255 * smooth(k2), 4, 'c')

def sc_outro(c, t, d, sh, X):
    t2 = P(sh, 'end_at', d * 0.45)
    if t < t2:
        img = graded(P(sh, 'img', 'pickaxe_2026'), 'satdim')
        ImgCam(img, 1.2 + 0.06 * t / d, 0.5, 0.5).draw(c)
        bottom_shade(c)
        k = prog(t, 0.1, 0.5)
        tracked(c, "THAT'S THIS FILE.", 70, H - 170, F_title(62, 500), WHITE, 255 * smooth(k), 1, shadow=220)
        k2 = prog(t, P(sh, 'sub_at', 1.2), 0.4)
        tracked(c, 'SUBSCRIBE.', 70, H - 100, F_title(62, 500), ORANGE, 255 * smooth(k2), 1, shadow=220)
    else:
        tt = t - t2
        c.clear(C('#05070A'))
        a = 255 * smooth(prog(tt, 0.0, 0.5))
        tracked(c, 'END OF SPECIAL FILE', W / 2, 150, F_mono(18, 500), ORANGE, a, 5, 'c')
        bx, by, bw, bh = 260, 300, 760, 430
        tracked(c, 'NEXT FILE · COMING SOON', bx, by - 22, F_mono(15, 500), '#D6DCE2', a, 2)
        c.drawRect(skia.Rect.MakeXYWH(bx, by, bw, bh), paint(CYAN, a * 0.8, 'stroke', 2))
        cx, cy, r = 1440, by + bh / 2, 150
        kk = e_out(prog(tt, 0.3, 0.9))
        c.drawArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), -90, 360 * kk, False, paint(ORANGE, a, 'stroke', 3))
        tracked(c, 'SUBSCRIBE', cx, cy + r + 50, F_mono(16, 500), '#D6DCE2', a, 3, 'c')
