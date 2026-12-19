"""Props and TOI-style UI overlays: speech boxes, phone screens, papers, diary, clock, meters, stamps."""
import math

import skia

from core import (W, H, C, P, INK, clamp, lerp, mix, ease_out, back_out, prog, win, rrect, rect, circle, ellipse,
                  line, text, text_width, wrap, path_poly, shader_paint, linear, radial, glow, grad_rect, font)

HAND = "Kalam-Bold"
MARK = "PermanentMarker-Regular"


def pop_scale(t, t0, dur=0.3):
    return back_out(prog(t, t0, dur))


# ------------------------------------------------------------------ speech box (TOI translation-bubble look)
TAGS = {
    "MAMA": "#c0284a", "DU": "#17a394", "CHEF": "#2f4058", "OMA": "#8d6aa8", "FRAU BERGER": "#d9922e",
    "EMMA": "#f07a1e", "DU (IN MAMAS KÖRPER)": "#17a394", "MAMA (IN DEINEM KÖRPER)": "#c0284a",
}


def speech(c, t, t0, t1, label, s, x, y, tail=(-1, 1), maxw=620, size=40):
    a = win(t, t0, t1, 0.12)
    if a <= 0:
        return
    k = pop_scale(t, t0, 0.28)
    lines = wrap(s, size, maxw, "Inter-ExtraBold")
    lw = max(text_width(l, size, "Inter-ExtraBold") for l in lines)
    bw = max(lw, text_width(label, 24, "Inter-Black") + 70) + 56
    bh = 66 + len(lines) * size * 1.22 + 18
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    bx, by = -bw / 2, -bh
    # tail
    tx = bw * 0.25 * tail[0]
    tp = path_poly([(tx - 22, by + bh - 4), (tx + 22, by + bh - 4), (tx + tail[0] * 40, by + bh + 42)])
    c.drawPath(tp, P("#ffffff", a=a))
    c.drawPath(tp, P(INK, 5, a))
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(bx, by, bw, bh), 22, 22)
    c.drawRRect(rr, P("#000000", a=0.25 * a, blur=10))
    c.drawRRect(rr, P("#ffffff", a=a))
    c.drawRRect(rr, P(INK, 5, a))
    c.drawPath(path_poly([(tx - 20, by + bh - 6), (tx + 20, by + bh - 6), (tx, by + bh + 6)]), P("#ffffff", a=a))
    col = TAGS.get(label, "#5d6ee8")
    rrect(c, bx + 22, by + 18, 26, 18, 4, col, a)
    rect(c, bx + 26, by + 24, 18, 3, "#ffffff", a)
    text(c, label, bx + 60, by + 36, 22, col, "Inter-Black", "left", a)
    for i, l in enumerate(lines):
        text(c, l, bx + 28, by + 74 + (i + 0.75) * size * 1.18, size, "#1b1736", "Inter-ExtraBold", "left", a)
    c.restore()


# ------------------------------------------------------------------ titles / stamps
def slam(c, t, t0, s, x, y, size=150, color="#ffffff", bg=None, rot=-4, t1=None, face="Inter-Black", stroke=INK):
    if t < t0 or (t1 is not None and t > t1 + 0.2):
        return
    a = 1.0 if t1 is None else clamp((t1 + 0.2 - t) / 0.2)
    k = prog(t, t0, 0.22)
    sc = lerp(2.4, 1.0, ease_out(k))
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(sc, sc)
    if bg:
        w = text_width(s, size, face) + size * 0.6
        rrect(c, -w / 2, -size * 0.85, w, size * 1.15, size * 0.18, bg, a * k, stroke=INK, sw=8)
    text(c, s, 0, size * 0.1, size, color, face, "center", a * k, stroke=stroke, sw=size * 0.12, shadow=True)
    c.restore()


def kicker(c, t, t0, t1, s, y=140, size=58, color="#ffffff", bg="#1b1736"):
    a = win(t, t0, t1, 0.18)
    if a <= 0:
        return
    k = back_out(prog(t, t0, 0.3))
    w = text_width(s, size) + 70
    c.save()
    c.translate(W / 2, y)
    c.scale(k, k)
    rrect(c, -w / 2, -size * 0.95, w, size * 1.35, 16, bg, a * 0.92, stroke=None)
    text(c, s, 0, size * 0.12, size, color, "Inter-Black", "center", a)
    c.restore()


def stamp(c, t, t0, s, x, y, size=90, color="#d7263d", rot=-12):
    if t < t0:
        return
    k = prog(t, t0, 0.16)
    sc = lerp(2.2, 1.0, ease_out(k))
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(sc, sc)
    w = text_width(s, size, MARK) + 50
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -size * 0.85, w, size * 1.2), 12, 12)
    c.drawRRect(rr, P(color, 8, k))
    text(c, s, 0, size * 0.15, size, color, MARK, "center", k * 0.95)
    c.restore()


# ------------------------------------------------------------------ phone
def phone(c, x, y, s=1.0, rot=0.0, screen=None, t=0.0, cracked=False, a=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    w, h = 300, 600
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 44, 44)
    c.drawRRect(rr, P("#000000", a=0.3 * a, blur=16))
    c.drawRRect(rr, P("#1d1b2b", a=a))
    c.drawRRect(rr, P(INK, 6, a))
    sr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2 + 14, -h / 2 + 14, w - 28, h - 28), 32, 32)
    c.save()
    c.clipRRect(sr, doAntiAlias=True)
    if screen:
        screen(c, -w / 2 + 14, -h / 2 + 14, w - 28, h - 28, t)
    else:
        grad_rect(c, -w / 2, -h / 2, w, h, "#2b2950", "#101020")
    c.restore()
    rrect(c, -40, -h / 2 + 24, 80, 18, 9, "#000000", a)
    if cracked:
        for (x1, y1, x2, y2) in ((-20, -40, -120, -180), (-20, -40, 110, -150), (-20, -40, 90, 140),
                                 (-20, -40, -110, 200), (-20, -40, 20, 260), (-80, -110, -130, -60),
                                 (60, 50, 130, 30)):
            c.drawLine(x1, y1, x2, y2, P("#ffffff", 3, 0.85 * a))
        c.drawCircle(-20, -40, 16, P("#ffffff", 3, 0.8 * a))
    c.restore()


def scr_lock(c, x, y, w, h, t):
    """Lock screen: Lea + Emma at the lake."""
    grad_rect(c, x, y, w, h, "#7cc6ff", "#3c7fd1")
    ellipse(c, x + w / 2, y + h * 0.82, w * 0.9, h * 0.2, "#2e6fb5")
    for dx, hc, tc in ((-50, "#4b2a26", "#25b8a8"), (50, "#d9562a", "#f48a2e")):
        cx_ = x + w / 2 + dx
        rect(c, cx_ - 26, y + h * 0.6, 52, 120, tc)
        circle(c, cx_, y + h * 0.55, 34, "#ffffff", stroke=INK, sw=3)
        c.drawArc(skia.Rect.MakeLTRB(cx_ - 34, y + h * 0.55 - 34, cx_ + 34, y + h * 0.55 + 34), 180, 180, True, P(hc))
        c.drawArc(skia.Rect.MakeLTRB(cx_ - 12, y + h * 0.55 + 2, cx_ + 12, y + h * 0.55 + 18), 0, 180, False,
                  P(INK, 3))
    text(c, "06:58", x + w / 2, y + 120, 64, "#ffffff", "Inter-Bold")


def scr_messages(c, x, y, w, h, t, t0=0.0, n_badge=47):
    grad_rect(c, x, y, w, h, "#f4f6fb", "#e7ebf4")
    rect(c, x, y, w, 90, "#2f4058")
    text(c, "Krüger – Chef", x + w / 2, y + 62, 26, "#ffffff", "Inter-Bold")
    msgs = ["Wo ist die Präsentation?", "Sabine??", "SABINE", "Um 9 im Meetingraum.", "Sonst brauchst du gar",
            "nicht mehr zu kommen."]
    for i, m in enumerate(msgs):
        k = prog(t, t0 + i * 0.25, 0.25)
        if k <= 0:
            continue
        yy = y + 120 + i * 66
        bw = text_width(m, 19, "Inter-SemiBold") + 30
        c.save()
        c.translate(x + 18, yy)
        c.scale(back_out(k), back_out(k))
        rrect(c, 0, 0, bw, 50, 16, "#ffffff", stroke="#c9d1e0", sw=2)
        text(c, m, 15, 32, 19, "#1b1736", "Inter-SemiBold", "left")
        c.restore()
    k = pop_scale(t, t0, 0.3)
    c.save()
    c.translate(x + w - 50, y + 45)
    c.scale(k, k)
    circle(c, 0, 0, 30, "#ff3b4e")
    text(c, str(n_badge), 0, 10, 28, "#ffffff")
    c.restore()


def scr_bank(c, x, y, w, h, t, t0=0.0):
    grad_rect(c, x, y, w, h, "#0f2a4a", "#0a1a30")
    text(c, "MEINE BANK", x + w / 2, y + 80, 26, "#8fb3e0", "Inter-Bold")
    text(c, "Kontostand", x + w / 2, y + 200, 26, "#c9d6ea", "Inter-SemiBold")
    k = prog(t, t0, 1.2)
    v = int(lerp(0, 1240, ease_out(k)))
    col = "#ff4757" if v > 0 else "#ffffff"
    text(c, f"−{v:,} €".replace(",", "."), x + w / 2, y + 280, 54, col, "Inter-Black")
    for i in range(4):
        yy = y + 360 + i * 54
        rrect(c, x + 20, yy, w - 40, 42, 10, "#173a63")
        text(c, ["Miete", "Strom", "Kredit", "Kita"][i], x + 40, yy + 29, 20, "#c9d6ea", "Inter-SemiBold", "left")
        text(c, ["−890 €", "−124 €", "−310 €", "−95 €"][i], x + w - 40, yy + 29, 20, "#ff6b7a", "Inter-Bold",
             "right")


def scr_call(c, x, y, w, h, t, name="Oma", sub="ruft an …"):
    grad_rect(c, x, y, w, h, "#3a2b4f", "#1a1426")
    circle(c, x + w / 2, y + 200, 80, "#d4cfe0", stroke=INK, sw=4)
    text(c, name, x + w / 2, y + 340, 44, "#ffffff", "Inter-Black")
    text(c, sub, x + w / 2, y + 384, 24, "#c9bde0", "Inter-SemiBold")
    pul = 1 + 0.08 * math.sin(t * 10)
    circle(c, x + w * 0.27, y + h - 90, 38 * pul, "#ff3b4e")
    circle(c, x + w * 0.73, y + h - 90, 38 * pul, "#2ecc71")


# ------------------------------------------------------------------ papers
def math_test(c, x, y, s=1.0, rot=0.0, t=0.0, rip=0.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    w, h = 420, 560
    for half in (-1, 1):
        c.save()
        if rip > 0:
            c.translate(half * rip * 120, rip * 40 * (1 if half > 0 else 0.5))
            c.rotate(half * rip * 14)
        clip = skia.Path()
        pts = [(0, -h / 2 - 10)]
        for k in range(1, 12):
            pts.append(((-1) ** k * 10, -h / 2 + k * h / 11))
        if half < 0:
            poly = [(-w / 2 - 5, -h / 2 - 10)] + pts + [(-w / 2 - 5, h / 2 + 10)]
        else:
            poly = [(w / 2 + 5, -h / 2 - 10)] + pts + [(w / 2 + 5, h / 2 + 10)]
        c.clipPath(path_poly(poly), doAntiAlias=True)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 6, 6)
        c.drawRRect(rr, P("#000000", a=0.25 * a, blur=12))
        c.drawRRect(rr, P("#fffef7", a=a))
        for k in range(14):
            line(c, -w / 2 + 30, -h / 2 + 110 + k * 30, w / 2 - 30, -h / 2 + 110 + k * 30, "#a9c5e8", 2, a)
        text(c, "Mathearbeit", -w / 2 + 30, -h / 2 + 60, 34, "#2b2b4b", HAND, "left", a)
        text(c, "Lea M.  Kl. 8b", -w / 2 + 30, -h / 2 + 96, 22, "#2b2b4b", HAND, "left", a)
        for k in range(5):
            text(c, f"{k + 1})  x = {['3', '-2', '7', '?', '1,5'][k]}", -w / 2 + 40, -h / 2 + 160 + k * 60, 30,
                 "#2b3a7a", HAND, "left", a)
        circle(c, w / 2 - 90, -h / 2 + 90, 62, "#d7263d", a * 0.12)
        c.drawCircle(w / 2 - 90, -h / 2 + 90, 62, P("#d7263d", 6, a))
        text(c, "5", w / 2 - 90, -h / 2 + 122, 92, "#d7263d", MARK, "center", a)
        text(c, "mangelhaft!", w / 2 - 110, h / 2 - 50, 34, "#d7263d", MARK, "center", a)
        c.restore()
    c.restore()


def letter(c, x, y, s, t, t_stamp, rot=-3):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    w, h = 520, 680
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 6, 6)
    c.drawRRect(rr, P("#000000", a=0.3, blur=14))
    c.drawRRect(rr, P("#fffdf6"))
    text(c, "Hausverwaltung Becker", -w / 2 + 40, -h / 2 + 70, 26, "#333344", "Inter-Bold", "left")
    text(c, "Frau Sabine M.", -w / 2 + 40, -h / 2 + 120, 22, "#333344", "Inter-Medium", "left")
    for k in range(9):
        line(c, -w / 2 + 40, -h / 2 + 200 + k * 34, w / 2 - 40 - (k % 3) * 40, -h / 2 + 200 + k * 34, "#b8b8c8", 8)
    text(c, "Offener Betrag: 1.780,00 €", -w / 2 + 40, h / 2 - 90, 28, "#b0102a", "Inter-Black", "left")
    c.restore()
    stamp(c, t, t_stamp, "LETZTE MAHNUNG", x + 10 * s, y - 20 * s, 64 * s, "#d7263d", -14)


def diary(c, x, y, s, t, entries, t_starts, title="", kind="lea", a=1.0):
    """entries: list of strings, each typed in starting at t_starts[i]."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    w, h = 1300, 760
    cover = "#25b8a8" if kind == "lea" else "#c9a25e"
    rrect(c, -w / 2 - 24, -h / 2 - 20, w + 48, h + 40, 26, cover, a, stroke=INK, sw=6)
    for side in (-1, 1):
        px = -w / 2 if side < 0 else 6
        grad_rect(c, px, -h / 2, w / 2 - 6, h, "#fffaf0", "#f6ecd8", a)
        for k in range(16):
            line(c, px + 30, -h / 2 + 90 + k * 42, px + w / 2 - 40, -h / 2 + 90 + k * 42, "#cfd8ea", 2, a)
    c.drawLine(0, -h / 2, 0, h / 2, P("#c9b89a", 8, a))
    if kind == "lea":
        # doodles on the left page
        for k, (dx, dy) in enumerate(((-480, -250), (-200, 150), (-420, 220))):
            c.drawCircle(dx, dy, 26, P("#ff8fab", 4, 0.7 * a))
        text(c, "privat!!", -330, -260, 56, "#e94f64", HAND, "center", a)
        # a tiny drawing: big angry figure + small figure
        circle(c, -360, 0, 60, "#ffffff", a, stroke="#2b2b4b", sw=4)
        c.drawLine(-390, -20, -350, -10, P("#d7263d", 5, a))
        c.drawLine(-330, -20, -370, -10, P("#d7263d", 5, a))
        circle(c, -200, 60, 28, "#ffffff", a, stroke="#2b2b4b", sw=4)
        text(c, "Mama", -360, 110, 30, "#2b2b4b", HAND, "center", a)
        text(c, "ich", -200, 130, 30, "#2b2b4b", HAND, "center", a)
    else:
        text(c, title, -w / 4, -h / 2 + 70, 46, "#2b2b4b", HAND, "center", a)
    yy = -h / 2 + 120
    for i, (e, ts) in enumerate(zip(entries, t_starts)):
        if t < ts:
            continue
        n = int(len(e) * clamp((t - ts) / max(0.6, len(e) * 0.045)))
        lines = wrap(e[:n], 40, w / 2 - 110, HAND)
        for l in lines:
            text(c, l, 60, yy, 40, "#2b3a7a" if kind == "lea" else "#3a2b5a", HAND, "left", a)
            yy += 52
        yy += 30
    c.restore()


def spreadsheet(c, x, y, w, h, t, t_fix=None, t_chart=None):
    rect(c, x, y, w, h, "#ffffff")
    rect(c, x, y, w, 44, "#1f7a4c")
    text(c, "Präsentation_Q4_FINAL_v7.xlsx", x + 20, y + 30, 22, "#ffffff", "Inter-Bold", "left")
    cols, rows = 7, 13
    cw, ch = w / cols, (h - 60) / rows
    fix = 0.0 if t_fix is None else clamp((t - t_fix) / 2.0)
    for r_ in range(rows):
        for k in range(cols):
            cx_, cy_ = x + k * cw, y + 56 + r_ * ch
            c.drawRect(skia.Rect.MakeXYWH(cx_, cy_, cw, ch), P("#d5dbe3", 1.5))
            if r_ == 0:
                text(c, ["Region", "Jan", "Feb", "Mär", "Apr", "Mai", "Σ"][k], cx_ + cw / 2, cy_ + ch * 0.68, 18,
                     "#1f2a3a", "Inter-Bold")
                continue
            idx = r_ * cols + k
            fixed = (idx * 0.37 % 1.0) < fix
            if k == 0:
                text(c, f"Filiale {r_}", cx_ + 8, cy_ + ch * 0.68, 17, "#1f2a3a", "Inter-Medium", "left")
            elif fixed:
                text(c, f"{(idx * 7919) % 900 + 100}", cx_ + cw - 10, cy_ + ch * 0.68, 17, "#1f2a3a",
                     "Inter-Medium", "right")
            else:
                rect(c, cx_ + 2, cy_ + 2, cw - 4, ch - 4, "#ffe1e4")
                text(c, "#FEHLER", cx_ + cw / 2, cy_ + ch * 0.68, 16, "#d7263d", "Inter-Bold")
    if t_chart is not None and t >= t_chart:
        k = clamp((t - t_chart) / 1.6)
        bx, by, bw, bh = x + w * 0.52, y + h * 0.3, w * 0.44, h * 0.62
        rrect(c, bx, by, bw, bh, 10, "#ffffff", stroke="#1f7a4c", sw=4)
        vals = [0.4, 0.55, 0.5, 0.72, 0.8, 0.95]
        for i, v in enumerate(vals):
            kk = clamp(k * 1.6 - i * 0.12)
            hh = (bh - 60) * v * ease_out(kk)
            rect(c, bx + 30 + i * (bw - 60) / 6, by + bh - 20 - hh, (bw - 60) / 6 - 14, hh,
                 ["#25b8a8", "#5d6ee8", "#f4b942", "#e94f64", "#8d6aa8", "#2ecc71"][i])
        text(c, "Umsatz ↑ 38 %", bx + bw / 2, by + 40, 28, "#1f7a4c", "Inter-Black")


def alarm_clock(c, x, y, s, label="06:58", t=0.0, ring=0.0):
    c.save()
    c.translate(x + (math.sin(t * 60) * 6 * ring), y)
    c.scale(s, s)
    rrect(c, -230, -120, 460, 240, 50, "#2b2840", stroke=INK, sw=8)
    rrect(c, -190, -84, 380, 168, 24, "#0d0b18")
    text(c, label, 0, 50, 140, "#ff3b4e", "Inter-Black")
    glow(c, 0, 0, 220, "#ff3b4e", 0.18)
    c.restore()


def meter(c, x, y, h, frac, label, t, col="#ff3b4e"):
    rrect(c, x - 34, y - h, 68, h, 34, "#ffffff", 0.95, stroke=INK, sw=6)
    fh = (h - 16) * clamp(frac)
    c.save()
    c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 26, y - h + 8, 52, h - 16), 26, 26), doAntiAlias=True)
    grad_rect(c, x - 26, y - 8 - fh, 52, fh, "#ffb000", col)
    c.restore()
    circle(c, x, y + 26, 52, col, stroke=INK, sw=6)
    text(c, label, x, y + 110, 40, "#ffffff", "Inter-Black", stroke=INK, sw=8)


def footprints(c, t, steps, x0, y0, dx, size=1.0, color="#ffffff"):
    """steps: list of (time, fast_bool). Shoe prints in a row with big numbers."""
    for i, (ts, fast) in enumerate(steps):
        if t < ts:
            continue
        k = back_out(prog(t, ts, 0.2))
        x = x0 + i * dx * size * 1.6
        y = y0 + (26 if i % 2 else -26) * size
        c.save()
        c.translate(x, y)
        c.scale(k * size * 1.5, k * size * 1.5)
        c.rotate(-8 if i % 2 else 8)
        p = skia.Path()
        p.addOval(skia.Rect.MakeLTRB(-24, -48, 24, 18))
        c.drawPath(p, P(color, a=0.95))
        c.drawPath(p, P(INK, 4))
        ellipse(c, 0, 40, 18, 16, color, 0.95, stroke=INK, sw=4)
        c.restore()
        text(c, str(i + 1), x, y + 110 * size * 1.3, 70 * size * 1.3, "#ffd23f" if not fast else "#ff3b4e",
             "Inter-Black", stroke=INK, sw=10)


def helpline(c, t, t0):
    k = back_out(prog(t, t0, 0.5))
    if k <= 0:
        return
    c.save()
    c.translate(W / 2, H * 0.55)
    c.scale(k, k)
    rrect(c, -560, -190, 1120, 380, 40, "#ffffff", 0.97, stroke=INK, sw=8)
    text(c, "Du bist nicht allein.", 0, -90, 64, "#1b1736", "Inter-Black")
    text(c, "Nummer gegen Kummer", 0, -10, 46, "#17a394", "Inter-Black")
    text(c, "116 111", 0, 100, 110, "#e94f64", "Inter-Black")
    text(c, "kostenlos & anonym", 0, 160, 32, "#555070", "Inter-Bold")
    c.restore()


def soul(c, x, y, r, col, t, a=1.0):
    glow(c, x, y, r * 3.2, col, 0.55 * a)
    circle(c, x, y, r, mix(col, "#ffffff", 0.5), a)
    for k in range(6):
        ang = t * 4 + k * 1.047
        circle(c, x + math.cos(ang) * r * 1.6, y + math.sin(ang) * r * 1.6, r * 0.18, "#ffffff", 0.8 * a)


def milk_glass(c, x, y, s=1.0, rot=0.0, fill=0.8):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    p = path_poly([(-34, -90), (34, -90), (28, 0), (-28, 0)])
    c.drawPath(p, P("#e8f4ff", a=0.6))
    c.save()
    c.clipPath(p, doAntiAlias=True)
    rect(c, -40, -90 * fill, 80, 90 * fill, "#ffffff")
    c.restore()
    c.drawPath(p, P(INK, 4))
    c.restore()


def milk_puddle(c, x, y, k, t):
    if k <= 0:
        return
    rx, ry = 260 * k, 60 * k
    p = skia.Path()
    for i in range(24):
        a = i / 24 * 2 * math.pi
        rr = 1 + 0.12 * math.sin(a * 5 + 1) + 0.08 * math.sin(a * 3)
        px, py = x + math.cos(a) * rx * rr, y + math.sin(a) * ry * rr
        if i == 0:
            p.moveTo(px, py)
        else:
            p.lineTo(px, py)
    p.close()
    c.drawPath(p, P("#ffffff"))
    c.drawPath(p, P("#b8c4dc", 4))
    ellipse(c, x - rx * 0.3, y - ry * 0.2, rx * 0.2, ry * 0.2, "#eaf2ff")


def pancakes(c, x, y, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    ellipse(c, 0, 20, 140, 34, "#ffffff", stroke=INK, sw=5)
    for k in range(4):
        ellipse(c, 0, 4 - k * 22, 100, 26, "#e7a85a", stroke=INK, sw=4)
    ellipse(c, 0, -70, 30, 12, "#fff3b0")
    p = skia.Path()
    p.moveTo(-60, -66)
    p.quadTo(0, -90, 60, -66)
    p.quadTo(30, -40, 50, -20)
    c.drawPath(p, P("#a0522d", 10, 0.8))
    c.restore()


def box(c, x, y, s, label="Sabine, 1998", open_=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -220, -120, 440, 240, 10, "#c9a06a", stroke=INK, sw=6)
    c.drawLine(-220, -40, 220, -40, P("#a57f4e", 6))
    text(c, label, 0, 50, 46, "#3a2b1a", MARK)
    if open_ > 0:
        p = path_poly([(-220, -120), (220, -120), (240 - 60 * open_, -120 - 140 * open_),
                       (-240 + 60 * open_, -120 - 140 * open_)])
        c.drawPath(p, P("#d8b27c"))
        c.drawPath(p, P(INK, 6))
    c.restore()


def report_card(c, x, y, s, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    rrect(c, -200, -270, 400, 540, 6, "#fffbea", stroke=INK, sw=5)
    text(c, "ZEUGNIS 1998", 0, -200, 36, "#3a2b1a", "Inter-Black")
    for k, sub in enumerate(["Deutsch", "Mathe", "Englisch", "Bio", "Kunst"]):
        text(c, sub, -150, -110 + k * 70, 32, "#3a2b1a", HAND, "left")
        text(c, "1", 140, -110 + k * 70, 44, "#1f7a4c", MARK, "center")
    c.restore()


def laptop_screen_glow(c, x, y, a=0.5):
    glow(c, x, y, 260, "#7fd3ff", a)
