"""Set pieces for Night 15: a cave that one only sees by its sounds. sonar() turns any scene into glowing outlines near a ring of sound, in the colour of whoever made it; the same scene can be lit for real once there is light.
Also: a passage that looks like nothing in particular, a chamber with a column in the middle and a pit in front, the pit from top to bottom, two people in trash bags, boots, a whistle, a brain that paints, a hand that is not there, the hill outside."""
import numpy as np, cv2
from assets import *
from assets_ice import lgrad, soft
from assets_sea import pill, cross_, tick_, shake
from assets_moose import path, flip_x, rrect_

HIS, HERS, ITS, DRIP = rgb('FFD166'), rgb('6FE7D8'), rgb('FF5C8A'), rgb('8FA8FF')      # whose sound it is
RA, RB, RC, RD, RP, RX = 'CB916D', 'A66E58', '7E5150', '573A4C', 'EEC79C', '241A33'

# ---------------- light made of sound ----------------
_so = {}
def _mask8(name):
    st = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_A8, W); buf = bytearray(st * H); return cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_A8, W, H, st), np.frombuffer(buf, np.uint8).reshape(H, st)
def ring(x, y, t0, col=DRIP, power=1.0, v=1150, life=1.7): return (x, y, t0, col, power, v, life)
def sonar(c, t, fn, rings, base=.09, fill=.20, basecol=rgb('7084EC'), eyes=None, front=True):
    """fn(c) paints the place as if the lamps were on, in light flat colours with ink outlines. Only outlines that a ring of sound has just reached can be seen. rings: ring(x, y, start, colour, power)."""
    if not _so: _so['s'] = surface(); _so['m'] = _mask8('m'); _so['b'] = _mask8('b'); g = np.arange(256) / 255.0; _so['lut'] = (np.clip((.235 - g) / .125, 0, 1) * 255).astype(np.uint8)
    s, k = _so['s']; k.save(); k.set_source_rgb(.80, .68, .58); k.paint(); fn(k); k.restore(); s.flush(); (M, m), (Bm, b) = _so['m'], _so['b']
    a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3]; q = cv2.LUT(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), _so['lut']); M.flush(); m[:, :W] = q; M.mark_dirty(); h = cv2.blur(cv2.resize(q, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (9, 9)); Bm.flush(); b[:, :W] = cv2.resize(h, (W, H), interpolation=cv2.INTER_LINEAR); Bm.mark_dirty()
    c.set_source_rgb(.016, .014, .040); c.paint()
    if base > .003: c.set_source_rgba(*basecol, min(1, base * 2.5)); c.mask_surface(M); c.set_source_rgba(*basecol, min(1, base * 1.0)); c.mask_surface(Bm)
    for x, y, t0, col, p, v, life in rings:
        u = t - t0
        if not 0 < u < life: continue
        R_ = v * u ** .86 + 8; fade = p * (1 - ramp(u, life * .45, life)) ** 1.2; tr = 860.0; g = cairo.RadialGradient(x, y, 0, x, y, R_)
        for i in range(9): w = i / 8; g.add_color_stop_rgba(w * .985, 0, 0, 0, min(1, 1.15 * fade) * max(.42 * math.exp(-u * .6), math.exp(-(1 - w) * R_ / tr)))
        g.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.push_group(); c.set_source_rgba(*mix(col, (1, 1, 1), .40), 1); c.mask_surface(M); c.set_source_rgba(*col, .95); c.mask_surface(Bm); gr = c.pop_group(); c.set_source(gr); c.mask(g)
        if fill > .01: c.set_source_surface(s); c.push_group(); c.set_source_surface(s); c.paint(); c.set_source_rgba(*mix(col, (.05, .03, .12), .45), .62); c.paint(); gr = c.pop_group(); c.set_source(gr); g2 = cairo.RadialGradient(x, y, 0, x, y, R_); [g2.add_color_stop_rgba(i / 8 * .985, 0, 0, 0, fill * fade * math.exp(-(1 - i / 8) * R_ / (tr * .8))) for i in range(9)]; g2.add_color_stop_rgba(1, 0, 0, 0, 0); c.mask(g2)
        if front: c.new_path(); c.arc(x, y, R_, 0, 2 * math.pi); c.set_source_rgba(*col, .30 * fade * (1 - u / life)); c.set_line_width(7); c.stroke()
def glow_eyes(c, x, y, r, look=(0, 0), blink=0.0, a=1.0, wide=1.0, brow=0.0, tilt=0.0, lid=0.0):
    """His eyes. They are open whether there is light or not."""
    c.save(); c.translate(x, y); c.rotate(tilt)
    for s_ in (-1, 1):
        px, py = s_ * r * .36 + look[0] * r * .10, r * .06 + look[1] * r * .08
        if blink > .5: line(c, [(px - r * .17, py + r * .03), (px + r * .17, py + r * .03)], r * .075, (.80, .84, .98), a)
        else:
            oval(c, px, py, r * .205 * wide, r * .245 * wide); fillc(c, (.97, .98, 1), a)
            if lid > .02: c.save(); oval(c, px, py, r * .215 * wide, r * .255 * wide); c.clip(); c.rectangle(px - r, py - r * .26 * wide, 2 * r, r * .52 * wide * lid); c.set_source_rgba(.016, .014, .040, a); c.fill(); c.restore()
            oval(c, px + look[0] * r * .085, py + look[1] * r * .10, r * .090, r * .115); fillc(c, (.03, .02, .06), a)
        if abs(brow) > .02: line(c, [(px - s_ * r * .17, py - r * (.36 + .10 * brow)), (px + s_ * r * .16, py - r * (.36 - .06 * brow))], r * .075, (.80, .84, .98), a * .8)
    c.restore()
def soundword(c, s, x, y, size, col, u, life=1.4, dx=0.0, dy=-40.0, rot=0.0, grow=.35, a=1.0, step_=.035):
    """A word on its way through the dark."""
    if not 0 < u < life: return
    al = a * (1 - ramp(u, life * .55, life)); z = 1 + grow * u / life; c.save(); c.translate(x + dx * out_cubic(u / life), y + dy * u / life); c.rotate(rot); c.scale(z, z); c.push_group(); w = [tw(ch, size) for ch in s]; xx = -sum(w) / 2
    for i, ch in enumerate(s):
        k = out_back((u - step_ * i) / .16, 2)
        if k > .03: c.save(); c.translate(xx + w[i] / 2, size * .34 - size * .06 * math.sin(i * 1.3 + u * 9)); c.scale(k, k); text(c, ch, 0, 0, size, col, stroke=size * .13); c.restore()
        xx += w[i]
    c.pop_group_to_source(); c.paint_with_alpha(al); c.restore()

# ---------------- rock ----------------
def stal(c, x, y, w, h, up=False, col=RA, seed=0, flat=False, drop=0.0, bend=0.0):
    """A stalactite that hangs from y, or with up=True a stalagmite that stands on y."""
    k = -1 if up else 1; R = random.Random(seed); b = bend * w; P = [('M', x - w / 2, y - k * 6), ('C', x - w * .40, y + k * h * .22, x - w * .20 + b * .4, y + k * h * .55, x - w * .10 + b, y + k * h * .93), ('C', x - w * .06 + b, y + k * h * 1.03, x + w * .06 + b, y + k * h * 1.03, x + w * .10 + b, y + k * h * .93), ('C', x + w * .20 + b * .4, y + k * h * .55, x + w * .40, y + k * h * .22, x + w / 2, y - k * 6), 'Z']
    path(c, *P); lgrad(c, x - w / 2, 0, x + w / 2, 0, ((0, mix(rgb(RP), rgb(col), .35), 1), (.4, col, 1), (1, mix(rgb(col), rgb(RD), .45 if not flat else .2), 1))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(max(5, min(12, w * .085))); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); c.save(); path(c, *P); c.clip()
    for i in range(2 + int(h / 90)): v = (i + .6) / (2.6 + int(h / 90)); yy = y + k * h * v; ww = w * (.50 - .40 * v ** .8); c.new_path(); c.move_to(x - ww + b * v, yy); c.curve_to(x - ww * .3 + b * v, yy + k * 9, x + ww * .3 + b * v, yy + k * 9, x + ww * R.uniform(.1, .8) + b * v, yy + k * R.uniform(0, 5)); c.set_source_rgba(*mix(rgb(RD), INK, .35 if not flat else 1), .75 if not flat else 1); c.set_line_width(max(3, w * .035)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()
    if drop > .02: c.new_path(); c.arc(x + b, y + h * 1.03 + 6, 9 * drop, 0, 2 * math.pi); fillc(c, 'BFE3FF')
def _blob(cx, cy, a, b, seed, amp=.10, n=64, p=1.0):
    R = random.Random(seed); f = [(R.choice((2, 3, 5, 7, 11)), R.uniform(0, 6.28), R.uniform(.3, 1)) for _ in range(5)]; tot = sum(q[2] for q in f); out = []
    for i in range(n): th = 2 * math.pi * i / n; e = 1 + amp * sum(g * math.sin(m * th + ph) for m, ph, g in f) / tot * 1.6; cs, sn = math.cos(th), math.sin(th); out.append((cx + a * e * math.copysign(abs(cs) ** p, cs), cy + b * e * math.copysign(abs(sn) ** p, sn)))
    return out
def smooth_poly(c, P):
    c.new_path(); n = len(P); m = [((P[i][0] + P[(i + 1) % n][0]) / 2, (P[i][1] + P[(i + 1) % n][1]) / 2) for i in range(n)]; c.move_to(*m[-1])
    for i in range(n): a, b = m[i - 1], P[i]; e = m[i]; c.curve_to(a[0] + (b[0] - a[0]) * 2 / 3, a[1] + (b[1] - a[1]) * 2 / 3, e[0] + (b[0] - e[0]) * 2 / 3, e[1] + (b[1] - e[1]) * 2 / 3, *e)
    c.close_path()
def passage(c, t=0.0, grin=0.0, flat=False, eye=0.0, x=540, y=880, s=1.0, frame=True, seed=3):
    """The way on. A low, wide hole with stone hanging from the top and standing on the floor, and two hollows in the wall above it. grin: 0 nothing in particular. 1 something in particular."""
    dk = rgb('9C86A6') if flat else rgb(RX); c.save(); c.translate(x, y); c.scale(s, s)
    if frame:
        c.rectangle(-900, -1200, 1800, 2600); lgrad(c, 0, -1000, 0, 1100, ((0, RC, 1), (.45, RA, 1), (1, RB, 1))); c.fill()
        for i, (a, b, col) in enumerate(((760, 1060, mix(rgb(RB), rgb(RC), .5)), (620, 800, rgb(RB)), (500, 590, mix(rgb(RB), rgb(RA), .6)), (410, 410, rgb(RA)))): smooth_poly(c, _blob(0, -60 + 24 * i, a, b, seed + i, .13)); fill_stroke(c, col, 11 - i, INK)
        R = random.Random(seed + 40)
        for i in range(30): th = R.uniform(0, 6.28); r0 = R.uniform(1.12, 1.9); px, py = 430 * r0 * math.cos(th), -40 + 420 * r0 * math.sin(th); L_ = R.uniform(40, 130); an = th + math.pi / 2 + R.uniform(-.3, .3); c.new_path(); c.move_to(px, py); c.curve_to(px + math.cos(an) * L_ * .3 + 8, py + math.sin(an) * L_ * .3 + 10, px + math.cos(an) * L_ * .7 - 6, py + math.sin(an) * L_ * .7 + 6, px + math.cos(an) * L_, py + math.sin(an) * L_); c.set_source_rgba(*INK, .85 if flat else .55); c.set_line_width(R.uniform(4, 8)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    A = 330; f = lambda u: grin * (-150 * abs(u) ** 1.9 + 46); nat = 1 - grin; up_ = lambda u: -168 * (1 - abs(u) ** 2.3) ** .62 * (1 + .06 * math.sin(u * 9 + 1) + nat * (.30 * math.sin(u * 2.4 + .5) + .10 * math.sin(u * 6.1))) + f(u) + nat * 14 * u; dn = lambda u: (150 + 34 * grin) * (1 - abs(u) ** 2.6) ** .60 * (1 + .05 * math.sin(u * 7) - nat * (.22 * math.sin(u * 3.1 - .4) - .08)) + f(u) + nat * 30 * u
    U = [i / 24 for i in range(-24, 25)]; P = [(A * u, up_(u)) for u in U] + [(A * u, dn(u)) for u in U[::-1]]
    poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND); (lgrad(c, 0, -160, 0, 170, ((0, dk, 1), (.5, mix(dk, (0, 0, 0), .35 if not flat else 0), 1), (1, dk, 1)))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(15); c.stroke(); c.save(); poly(c, P); c.clip()
    if not flat: soft(c, 0, 0, 260, 120, (0, 0, .02), .9)
    for i, (u, w, h) in enumerate(((-.80, 60, 74), (-.58, 74, 128), (-.33, 58, 104), (-.10, 84, 168), (.16, 62, 116), (.38, 80, 150), (.62, 60, 100), (.82, 54, 66))): stal(c, A * u, up_(u) - 6, w * (1 + nat * (.25 if i in (1, 5) else -.18)), h * (1 - .20 * grin) * (1 - nat * (.62, .05, .55, .30, .66, .0, .58, .5)[i]), False, RA, i, flat, bend=-.10 * u)
    for i, (u, w, h) in enumerate(((-.70, 66, 78), (-.45, 72, 112), (-.21, 60, 74), (.04, 86, 118), (.27, 62, 84), (.50, 76, 112), (.73, 60, 74))): stal(c, A * u, dn(u) + 6, w * (1 + nat * (.35 if i in (2, 5) else -.15)), h * (1 - .18 * grin) * (1 - nat * (.6, .35, .0, .7, .5, .1, .6)[i]), True, RB, i + 9, flat)
    c.restore()
    if frame:
        for sd, ex, ey, a, b in ((-1, -212, -372, 92, 62), (1, 232, -350, 76, 54)):      # two hollows
            c.save(); c.translate(ex, ey); c.rotate(-sd * .30 * eye); path(c, ('M', -a, 0), ('C', -a * .8, -b * (1.15 - .75 * eye), a * .7, -b * (1.25 - .75 * eye), a, -b * .05), ('C', a * .9, b * 1.1, -a * .7, b * 1.2, -a, 0), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, dk, 13, INK); c.new_path(); c.arc(-a * .05, b * .35, a * 1.12, 1.18 * math.pi, 1.80 * math.pi); c.set_source_rgba(*INK, 1 if flat else .5); c.set_line_width(7); c.stroke(); c.restore()
    c.restore()

# ---------------- the chamber: 2100 wide. 200: the way on, 800: he, 1050: the column, 1300: the other side ----------------
_ch = {}
FLOOR, HIM15, COL15, HER15 = 1330, 800, 1050, 1300
def _chamber(flat):
    w, h = 2100, 2200; s, c = surface(w, h); c.translate(0, 140); R = random.Random(12); ln = lambda P, lw, a=.55: line(c, P, lw, INK, 1 if flat else a)
    c.rectangle(0, -140, w, h); lgrad(c, 0, -100, 0, 1500, ((0, RD if not flat else RC, 1), (.35, RC if not flat else RB, 1), (.72, RB, 1), (1, RA, 1))); c.fill()
    for j in range(9):      # layers in the wall
        y0 = 330 + 112 * j; ph = R.uniform(0, 6); Q = [(x, y0 + 34 * math.sin(x / 290 + ph) + 15 * math.sin(x / 97 + ph * 2)) for x in range(-20, w + 41, 30)]
        poly(c, Q + [(w + 40, y0 + 130), (-20, y0 + 130)]); fillc(c, mix(rgb(RP), rgb(RB), .5 + .05 * j), .16); k = 0
        while k < len(Q) - 4: m = R.randint(5, 16); ln(Q[k:k + m], R.uniform(5, 9)); k += m + R.randint(1, 3)
    for i in range(26): x, y = R.uniform(30, w - 30), R.uniform(420, 1180); q = R.uniform(14, 40); c.new_path(); c.arc(x, y, q, R.uniform(2.6, 3.4), R.uniform(5.2, 6.2)); c.set_source_rgba(*INK, 1 if flat else .45); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    passage(c, 0, 0, flat, 0, 210, 905, .62, False)
    Q = [(x, 250 + 60 * math.sin(x / 210 + 1) + 34 * math.sin(x / 83)) for x in range(-20, w + 41, 20)]; top = lambda x: 250 + 60 * math.sin(x / 210 + 1) + 34 * math.sin(x / 83)
    # the crack where the day will come in
    path(c, ('M', 1530, 338), ('L', 1490, 420), ('L', 1516, 470), ('L', 1468, 556), ('L', 1488, 604), ('L', 1452, 676), ('L', 1438, 598), ('L', 1450, 548), ('L', 1428, 470), ('L', 1462, 408), ('L', 1470, 330), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('9C86A6') if flat else rgb(RX), 10, INK)
    # the roof
    for i in range(30): x = 20 + 72 * i + R.uniform(-22, 22); (stal(c, x, top(x) - 14, R.uniform(44, 96), R.uniform(80, 290) * (1 - .55 * math.exp(-((x - 1480) / 130) ** 2)), False, RB, i, flat, bend=R.uniform(-.1, .1)) if abs(x - COL15) > 130 else None)
    # the ledge they sit on, and the pit in front of it
    E = [(x, FLOOR + 96 + 16 * math.sin(x / 120) + 9 * math.sin(x / 47)) for x in range(-20, w + 41, 20)]; c.rectangle(0, FLOOR + 60, w, 1000); lgrad(c, 0, FLOOR + 90, 0, 1900, ((0, RD if not flat else 'A68FA8', 1), (.35, RX if not flat else '9C86A6', 1), (1, '0C0814' if not flat else '9C86A6', 1))); c.fill()
    for i in range(24): x = R.uniform(0, w); y = FLOOR + R.uniform(150, 520); ln([(x, y), (x + R.uniform(-14, 14), y + R.uniform(50, 150))], R.uniform(4, 8), .5)
    T_ = [(x, FLOOR - 46 + 12 * math.sin(x / 150 + 2) + 6 * math.sin(x / 41)) for x in range(-20, w + 41, 20)]; poly(c, T_ + E[::-1]); lgrad(c, 0, FLOOR - 50, 0, FLOOR + 110, ((0, RP, 1), (.35, RA, 1), (1, RC if not flat else RB, 1))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    for i in range(16): x = R.uniform(0, w); y = FLOOR + R.uniform(-14, 60); ln([(x, y), (x + R.uniform(50, 170), y + R.uniform(-5, 8))], R.uniform(4, 7), .45)
    for x, ww, hh in ((470, 74, 150), (560, 50, 84), (60, 90, 210), (1590, 80, 170), (1690, 54, 96), (1960, 96, 230)): stal(c, x, FLOOR - 26, ww, hh, True, RB, int(x), flat)
    # the column: a stalactite and a stalagmite that met a very long time ago
    P = [('M', COL15 - 190, top(COL15 - 190) - 40), ('C', COL15 - 120, 420, COL15 - 84, 560, COL15 - 74, 760), ('C', COL15 - 70, 960, COL15 - 92, 1180, COL15 - 150, FLOOR - 6), ('L', COL15 + 150, FLOOR - 6), ('C', COL15 + 92, 1180, COL15 + 70, 960, COL15 + 74, 760), ('C', COL15 + 84, 560, COL15 + 120, 420, COL15 + 190, top(COL15 + 190) - 40), 'Z']; path(c, *P); lgrad(c, COL15 - 130, 0, COL15 + 130, 0, ((0, RP, 1), (.4, RA, 1), (1, RC if not flat else RB, 1))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke(); c.save(); path(c, *P); c.clip()
    for i in range(15): yy = 330 + 68 * i + R.uniform(-10, 10); x0 = COL15 + R.uniform(-150, -40); c.new_path(); c.move_to(x0, yy); c.curve_to(COL15 - 40, yy + 26, COL15 + 40, yy + 26, COL15 + R.uniform(30, 150), yy + R.uniform(0, 10)); c.set_source_rgba(*INK, 1 if flat else .5); c.set_line_width(R.uniform(5, 9)); c.stroke()
    for d in (-46, 8, 44): ln([(COL15 + d + 8 * math.sin(q), 380 + 90 * q) for q in range(10)], 5, .35)
    c.restore()
    poly(c, [(-20, -300)] + Q + [(w + 40, -300)]); lgrad(c, 0, -140, 0, 330, ((0, RD if not flat else RC, 1), (1, RC if not flat else RB, 1))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke()
    _ch[flat] = s; return s
def chamber(c, cx=40.0, flat=False):
    """cx: where the left edge of the screen is in the cave."""
    s = _ch.get(flat) or _chamber(flat); c.set_source_surface(s, -cx, -140); p = c.get_source(); p.set_filter(cairo.FILTER_BILINEAR); p.set_extend(cairo.EXTEND_PAD); c.paint()
def pit(c, yy, flat=False, seed=5):
    """The hole in front of his boots. yy: how far down we are."""
    c.rectangle(-60, -60, W + 120, H + 120); c.set_source_rgb(*(rgb('B9A2B4') if flat else rgb(RX))); c.fill()
    for sd in (-1, 1):
        x_ = lambda y, k: (540 + sd * (k + 46 * math.sin(y / 170 + sd) + 26 * math.sin(y / 61 + 2 * sd) + 60 * math.sin(y / 700 + sd)))
        for k, col in ((300, RC), (400, RB), (490, RA)):
            P = [(x_(y + yy + 90 * (k == 300), k), y) for y in range(-60, H + 90, 24)]; poly(c, P + [(540 + sd * 900, H + 90), (540 + sd * 900, -60)]); fill_stroke(c, mix(rgb(col), rgb(RD), 0 if flat else .3), 11, INK)
        for i in range(int((yy - 200) // 150), int((yy + H + 200) // 150)): R = random.Random(i * 7 + sd); y = i * 150 + R.uniform(-30, 30) - yy; x0 = x_(y + yy, 300) + sd * 10; L_ = R.uniform(40, 120); c.new_path(); c.move_to(x0 + sd * R.uniform(0, 30), y); c.curve_to(x0 + sd * L_ * .4, y - 14, x0 + sd * L_ * .8, y + 10, x0 + sd * (L_ + 60), y - 4); c.set_source_rgb(*INK); c.set_line_width(R.uniform(5, 9)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

# ---------------- people ----------------
SKIN15, HAIR15, HELM15 = '96603F', '2E1C24', '8A5BE0'
def her_head(c, x, y, r, look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, mood='calm', t=0.0):
    """She has been down here just as long. The lamp on her helmet died too."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); lw = .115; fs = lambda col, k=1.0: fill_stroke(c, rgb(col) if isinstance(col, str) else col, lw * k, INK); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); lx, ly = look[0] * .13, look[1] * .10
    for k in (-1, 1): [(c.new_path(), c.arc(k * a, b, q, 0, 2 * math.pi), fs('5A3644', .9)) for a, b, q in ((1.02, .42, .30), (1.16, .80, .27), (.92, .94, .29), (.78, .62, .28))]
    c.new_path(); c.arc(0, 0, 1.0, 0, 2 * math.pi); fs(SKIN15); [(oval(c, k * .60 + lx * .5, .38, .15, .09), fillc(c, 'E8735A', .45)) for k in (-1, 1)]; [(c.new_path(), c.arc(k * (.42 + .11 * j) + lx * .6, .28 + .06 * (j % 2), .026, 0, 2 * math.pi), fillc(c, '5F3826')) for k in (-1, 1) for j in range(3)]
    for k in (-1, 1):
        px, py = k * .36 + lx, .05 + ly
        if mood == 'happy' or blink > .5: c.new_path(); c.arc(px, py + (.07 if mood == 'happy' else -.05), .14, (1.1 if mood == 'happy' else .1) * math.pi, (1.9 if mood == 'happy' else .9) * math.pi); c.set_source_rgb(*INK); c.set_line_width(.10); c.stroke()
        elif mood == 'shock': oval(c, px, py, .215, .255); fill_stroke(c, (1, 1, 1), .065, INK); c.new_path(); c.arc(px + lx * .7, py + ly * .7, .090, 0, 2 * math.pi); fillc(c, INK)
        else: oval(c, px, py, .115, .170); fillc(c, INK); c.new_path(); c.arc(px + .035, py - .07, .038, 0, 2 * math.pi); fillc(c, (1, 1, 1)); [line(c, [(px + k * .10, py - .10), (px + k * .20, py - .19)], .05, INK)]
        b = .10 if mood == 'shock' else 0; line(c, [(px - k * .15, py - .30 - b * 1.2), (px + k * .15, py - .28 + b * .1)], .085, rgb(HAIR15))
    c.new_path(); c.arc(lx * 1.3, .29 + ly, .075, .1 * math.pi, .9 * math.pi); c.set_source_rgb(*rgb('5F3826')); c.set_line_width(.065); c.stroke(); my = .56 + ly
    if talk > .08: oval(c, lx, my, .18, .05 + .15 * min(1, talk)); fs('5A1C2C', .6)
    elif mood == 'happy': path(c, ('M', lx - .28, my - .10), ('C', lx - .22, my + .24, lx + .22, my + .24, lx + .28, my - .10), 'Z'); fs('5A1C2C', .6); path(c, ('M', lx - .24, my - .08), ('L', lx + .24, my - .08), ('L', lx + .20, my), ('L', lx - .20, my), 'Z'); fillc(c, (1, 1, 1))
    elif mood == 'shock': oval(c, lx, my + .03, .10, .13); fillc(c, INK)
    else: c.new_path(); c.arc(lx, my - .14, .22, .2 * math.pi, .8 * math.pi); c.set_source_rgb(*INK); c.set_line_width(.085); c.stroke()
    path(c, ('M', -1.06, -.30), ('C', -1.12, -1.02, -.66, -1.42, 0, -1.42), ('C', .66, -1.42, 1.12, -1.02, 1.06, -.30), ('C', .5, -.46, -.5, -.46, -1.06, -.30), 'Z'); fs(HELM15); line(c, [(-.52, -1.22), (-.66, -.46)], .05, mix(rgb(HELM15), INK, .4)); line(c, [(.52, -1.22), (.66, -.46)], .05, mix(rgb(HELM15), INK, .4)); path(c, ('M', -1.16, -.28), ('C', -.6, -.52, .6, -.52, 1.16, -.28), ('L', 1.12, -.12), ('C', .6, -.34, -.6, -.34, -1.12, -.12), 'Z'); fs('6A43B8', .8)
    rr(c, -.26, -.96, .52, .42, .09); fs('4A5078', .8); c.new_path(); c.arc(0, -.75, .155, 0, 2 * math.pi); fs('8E97B4', .6); line(c, [(-.06, -.82), (.05, -.68)], .04, (1, 1, 1), .5); line(c, [(-1.0, -.1), (-.62, .94)], .055, INK); line(c, [(1.0, -.1), (.62, .94)], .055, INK); c.restore()
def boot15(c, x, y, s, col='FF6438', lace='FFF6E9', face=1, mud=1.0):
    """From the side, standing. x, y: the heel on the ground; s: its length."""
    c.save(); c.translate(x, y); c.scale(face * s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .045; q = rgb(col); P = [('M', .02, -.10), ('L', .02, -.74), ('C', .10, -.80, .34, -.80, .42, -.74), ('L', .44, -.46), ('C', .56, -.36, .82, -.38, .94, -.22), ('C', .98, -.16, .98, -.12, .97, -.10), 'Z']; path(c, *P); fill_stroke(c, q, lw, INK); c.save(); path(c, *P); c.clip(); path(c, ('M', .72, -.5), ('C', .66, -.3, .70, -.2, .74, 0), ('L', 1.1, 0), ('L', 1.1, -.5), 'Z'); fillc(c, mix(q, INK, .28)); c.rectangle(-.1, -.30, .22, .4); fillc(c, mix(q, INK, .28)); c.restore(); rr(c, -.02, -.84, .48, .14, .06); fill_stroke(c, mix(q, (1, 1, 1), .35), lw, INK)
    rr(c, -.02, -.12, 1.02, .13, .04); fill_stroke(c, rgb('4C5074'), lw, INK); [line(c, [(.08 + .13 * i, .005), (.08 + .13 * i, -.04)], .03, INK) for i in range(7)]
    for i in range(4): yy = -.66 + .10 * i; xx = .30 + .045 * i; line(c, [(xx - .07, yy + .02), (xx + .12, yy - .02)], .036, INK); line(c, [(xx - .07, yy + .02), (xx + .12, yy - .02)], .020, rgb(lace))
    c.new_path(); c.arc(.50, -.40, .06, 2.4, 5.6); c.set_source_rgb(*rgb(lace)); c.set_line_width(.026); c.stroke()
    if mud: [(oval(c, a, b, q_, q_ * .7), fillc(c, 'A66E58', .8)) for a, b, q_ in ((.16, -.17, .035), (.60, -.18, .045), (.84, -.17, .03))]
    c.restore()
def bagged(c, x, y, s, who='him', t=0.0, lean=0.0, crinkle=0.0, sh=0.0, boots=True, face=1, flat=False, col=None, look=(0, 0), **f):
    """Somebody in a trash bag, sitting. x, y: the ground; s: sitting height. face: which way the boots point."""
    r = s * .205; bc = rgb(col or ('6C76A8' if who == 'him' else '5FAE86')); j = crinkle * s * .012; sx = sh * s * .008 * math.sin(t * 55); c.save(); c.translate(x + sx, y); c.rotate(lean); c.set_line_join(cairo.LINE_JOIN_ROUND); nx, ny = 0, -s * .60; q = lambda a, i: a * s + j * math.sin(t * 31 + i * 1.7); kc = ('FF6438', 'FFF6E9') if who == 'him' else ('8A5BE0', 'FFD166')
    if boots: [boot15(c, face * s * (.20 + .17 * i), -.0 * s, s * .30, *kc, face=face) for i in (1, 0)]
    P = [('M', nx - s * .13, ny), ('C', q(-.26, 1), q(-.52, 2), q(-.40, 3), q(-.26, 4), q(-.36, 5), -s * .01), ('L', q(.34, 6), -s * .01), ('C', q(.40, 7), q(-.24, 8), q(.26, 9), q(-.50, 10), nx + s * .13, ny), 'Z']; path(c, *P); lgrad(c, -s * .4, 0, s * .4, 0, ((0, mix(bc, (1, 1, 1), .30), 1), (.45, bc, 1), (1, mix(bc, INK, .30 if not flat else .1), 1))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(s * .024); c.stroke(); c.save(); path(c, *P); c.clip()
    for i, (a, b, d, e) in enumerate(((-.08, -.56, -.24, -.22), (.04, -.58, .10, -.16), (.10, -.52, .28, -.26), (-.20, -.30, -.30, -.04), (.0, -.30, -.06, -.02), (.20, -.22, .18, -.02))): c.new_path(); c.move_to(q(a, i), q(b, i + 3)); c.curve_to(q((a + d) / 2 + .04, i + 1), q((b + e) / 2, i + 5), q((a + d) / 2 - .03, i + 7), q((b + e) / 2 + .05, i), q(d, i + 2), q(e, i + 4)); c.set_source_rgba(*INK, .75); c.set_line_width(s * .013); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    [line(c, [(q(a, 3), q(b, 5)), (q(a + .03, 2), q(b + .14, 6))], s * .018, (1, 1, 1), .5) for a, b in ((-.22, -.38), (.14, -.42), (-.12, -.20))]
    c.restore(); rr(c, nx - s * .155, ny - s * .035, s * .31, s * .065, s * .03); fill_stroke(c, rgb('F0283C'), s * .020, INK); line(c, [(nx + s * .10, ny + s * .01), (nx + s * .19, ny + s * .10)], s * .034, INK); line(c, [(nx + s * .10, ny + s * .01), (nx + s * .19, ny + s * .10)], s * .017, rgb('F0283C')); hx, hy = nx, ny - s * .185
    if who == 'him': f.setdefault('halo', False); head(c, hx, hy, r, look=look, tilt=f.pop('tilt', 0), **f)
    else: her_head(c, hx, hy, r, look=look, t=t, **f)
    p = c.user_to_device(hx, hy); c.restore(); return c.device_to_user(*p), r
def whistle15(c, x, y, s, rot=0.0, col='FF6438', cord=True):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if cord: c.new_path(); c.arc(-.62, -.20, .14, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(.13); c.stroke_preserve(); c.set_source_rgb(*rgb('B9C0DC')); c.set_line_width(.055); c.stroke()
    path(c, ('M', .98, -.36), ('L', -.10, -.36), ('C', -.42, -.40, -.62, -.14, -.58, .12), ('C', -.54, .44, -.22, .56, .06, .46), ('C', .30, .38, .36, .16, .34, .0), ('L', .98, .0), 'Z'); fill_stroke(c, rgb(col), .075, INK); c.new_path(); c.arc(-.12, .05, .25, 0, 2 * math.pi); fill_stroke(c, mix(rgb(col), INK, .30), .05, INK); path(c, ('M', .20, -.38), ('L', .44, -.38), ('L', .36, -.16), ('L', .20, -.20), 'Z'); fillc(c, INK); line(c, [(.55, -.18), (.92, -.18)], .05, (1, 1, 1), .5); c.restore()
def brain15(c, x, y, s, t=0.0, brush_=(0, 0), happy=1.0):
    """The one who paints his hand."""
    c.save(); c.translate(x, y + 6 * math.sin(t * 3)); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); pk, pd = rgb('FF9DB5'), rgb('E06A8C')
    B_ = [(math.cos(a) * (1 + .09 * abs(math.sin(a * 4.5))), math.sin(a) * .78 * (1 + .09 * abs(math.sin(a * 4.5)))) for a in [i * 2 * math.pi / 90 for i in range(90)]]; poly(c, B_); fill_stroke(c, pk, .085, INK)
    for P in (((-.72, -.18), (-.52, -.44), (-.30, -.30), (-.42, -.10)), ((-.10, -.66), (-.18, -.42), (.04, -.34), (-.02, -.14)), ((.28, -.58), (.22, -.36), (.48, -.30), (.42, -.10)), ((.70, -.30), (.60, -.10), (.80, .02), (.70, .16)), ((-.80, .12), (-.62, .22), (-.66, .40), (-.48, .46))): c.new_path(); c.move_to(*P[0]); c.curve_to(*P[1], *P[2], *P[3]); c.set_source_rgb(*pd); c.set_line_width(.075); c.stroke()
    for k in (-1, 1): oval(c, k * .26, .14, .115, .145); fill_stroke(c, (1, 1, 1), .045, INK); c.new_path(); c.arc(k * .26 + .04, .16, .060, 0, 2 * math.pi); fillc(c, INK)
    c.new_path(); c.arc(.02, .30, .16, .15 * math.pi, .85 * math.pi); c.set_source_rgb(*INK); c.set_line_width(.06); c.stroke(); c.save(); c.translate(-.16, -.74); c.rotate(-.16); oval(c, 0, 0, .50, .17); fill_stroke(c, rgb('3E6FD0'), .065, INK); line(c, [(0, -.15), (.05, -.27)], .06, INK); c.restore()
    bx, by = brush_; ex, ey = (bx - .90) / 2 - .02, (by + .16) / 2 + .30; line(c, [(-.90, .16), (ex, ey), (bx, by)], .17, INK); line(c, [(-.90, .16), (ex, ey), (bx, by)], .085, pk); c.new_path(); c.arc(bx, by, .12, 0, 2 * math.pi); fill_stroke(c, pk, .06, INK); c.restore()
def brush15(c, x, y, s, rot=0.0, col=HIS): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -.07, -1.3, .14, 1.0, .06); fill_stroke(c, rgb('D9935A'), .06, INK); rr(c, -.11, -.40, .22, .24, .03); fill_stroke(c, rgb('B9C0DC'), .06, INK); path(c, ('M', -.12, -.17), ('C', -.18, .06, -.05, .14, 0, .30), ('C', .05, .14, .18, .06, .12, -.17), 'Z'); fill_stroke(c, col, .06, INK); c.restore()
def mitt15(c, x, y, s, rot=0.0, style='solid', col=EMBER, t=0.0, a=1.0, arm=True, show=1.0, wave=0.0):
    """His open hand, seen by himself. style 'dots': only the idea of it."""
    c.save(); c.translate(x, y); c.rotate(rot + wave); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); M_ = [('M', -.42, .46), ('C', -.56, .10, -.54, -.46, -.28, -.70), ('C', -.10, -.86, .18, -.84, .32, -.66), ('C', .46, -.46, .46, -.20, .44, .0), ('C', .60, -.16, .82, -.14, .86, .02), ('C', .90, .22, .62, .40, .44, .54), 'Z']
    if style == 'solid':
        if arm: rr(c, -.34, .66, .74, 3.2, .1); fill_stroke(c, TEAL, .08, INK)
        path(c, *M_); fill_stroke(c, col, .085, INK); rr(c, -.44, .44, .92, .28, .12); fill_stroke(c, PAPER, .08, INK)
    else: path(c, *M_); c.set_dash([.10 * show + .001, .13], -t * .6); c.set_source_rgba(*mix(col, (1, 1, 1), .25), a); c.set_line_width(.075); c.stroke(); c.set_dash([])
    c.restore()
def hill15(c, t=0.0):
    """Outside it is a perfectly nice night."""
    lgrad(c, 0, 0, 0, 1200, ((0, '0A1030', 1), (.55, '223A78', 1), (1, '5B78B8', 1))); c.rectangle(-80, -80, W + 160, H + 160); c.fill(); R = random.Random(15); [(c.new_path(), c.arc(R.uniform(0, W), R.uniform(0, 980), R.uniform(1, 3), 0, 2 * math.pi), fillc(c, (1, 1, 1), R.uniform(.25, .95) * (.7 + .3 * math.sin(t * 2 + i)))) for i in range(190)]; moon(c, 846, 700, 70)
    path(c, ('M', -80, 1180), ('C', 120, 1040, 300, 980, 560, 1010), ('C', 800, 1040, 980, 1120, 1180, 1080), ('L', 1180, 2000), ('L', -80, 2000), 'Z'); lgrad(c, 0, 1000, 0, 1900, ((0, '2E5A66', 1), (1, '14293E', 1))); c.fill(); [pine(c, x, y, s_, mix(rgb('1B3C4C'), rgb('0F2233'), k), i) for i, (x, y, s_, k) in enumerate(((60, 1130, 300, .2), (180, 1080, 240, .3), (930, 1130, 280, .2), (1040, 1140, 340, .5), (820, 1080, 210, .1)))]
    path(c, ('M', 150, 1560), ('C', 190, 1290, 330, 1130, 540, 1130), ('C', 750, 1130, 880, 1290, 930, 1560), ('L', 930, 1990), ('L', 150, 1990), 'Z'); lgrad(c, 0, 1120, 0, 1900, ((0, 'A68A86', 1), (1, '5C4A5E', 1))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(15); c.stroke(); [line(c, P, 7, INK, .5) for P in (((250, 1420), (300, 1330), (380, 1290)), ((700, 1210), (770, 1290), (800, 1390)), ((210, 1600), (240, 1500)), ((860, 1620), (840, 1500), (800, 1440)))]
    path(c, ('M', 330, 1700), ('C', 320, 1470, 420, 1320, 540, 1320), ('C', 670, 1320, 760, 1470, 750, 1700), 'Z'); fill_stroke(c, rgb('0B0716'), 15, INK); [stal(c, x, y, w, h, False, 'A68A86', i) for i, (x, y, w, h) in enumerate(((430, 1398, 40, 74), (500, 1342, 46, 110), (578, 1340, 40, 76), (650, 1396, 44, 96)))]; c.rectangle(-80, 1690, W + 160, 400); lgrad(c, 0, 1690, 0, 1920, ((0, '3E6A5E', 1), (1, '1C3A44', 1))); c.fill()
def cavesign(c, x, y, s):
    c.save(); c.translate(x, y); c.rotate(-.04); c.scale(s, s); rrect_(c, -.07, -.1, .14, 1.5, .02, rgb('7A5238'), .05); rrect_(c, -.92, -1.0, 1.84, .98, .06, rgb('8A5E42'), .055); text(c, 'EVERY CAVER:', 0, -.64, .235, rgb('F2E2BE')); text(c, '3 LIGHTS', 0, -.20, .40, SUN); c.restore()

# ---------------- daylight, a little of it ----------------
def shaft_of(c, x0, y0, x1, y1, w0, w1, a=1.0, t=0.0, col=rgb('FFE3A0'), dust=26, floor=None):
    """A beam that comes in at x0, y0 and lands at x1, y1. floor: the height where it has to stop."""
    if a <= .01: return
    if floor: k_ = 1 + 420 / max(1, y1 - y0); x1, y1, w1 = x0 + (x1 - x0) * k_, y0 + (y1 - y0) * k_, w0 + (w1 - w0) * k_
    c.save(); (c.rectangle(-3000, -3000, 8000, 3000 + floor), c.clip()) if floor else None
    d = math.hypot(x1 - x0, y1 - y0); nx, ny = (y1 - y0) / d, -(x1 - x0) / d
    for k, al in ((1.5, .16), (1.0, .30), (.55, .26)): poly(c, [(x0 + nx * w0 * k / 2, y0 + ny * w0 * k / 2), (x1 + nx * w1 * k / 2, y1 + ny * w1 * k / 2), (x1 - nx * w1 * k / 2, y1 - ny * w1 * k / 2), (x0 - nx * w0 * k / 2, y0 - ny * w0 * k / 2)]); lgrad(c, x0, y0, x1, y1, ((0, col, al * a * 1.3), (1, col, al * a * .75))); c.fill()
    R = random.Random(8)
    for i in range(dust): u = (R.random() + t * R.uniform(.010, .035)) % 1; o = R.uniform(-.42, .42); w = lerp(w0, w1, u); px, py = lerp(x0, x1, u) + nx * w * o + 10 * math.sin(t + i), lerp(y0, y1, u) + ny * w * o + 8 * math.cos(t * .8 + i); c.new_path(); c.arc(px, py, R.uniform(1.6, 4.4), 0, 2 * math.pi); fillc(c, (1, .96, .80), a * R.uniform(.3, .9) * (.6 + .4 * math.sin(t * 2 + i)))
    c.restore()
def gloom(c, dark, holes, col=(.030, .018, .060)):
    """Darkness with places where there is light. holes: (x, y, rx, ry, how much, angle)."""
    c.push_group(); c.set_source_rgba(*col, dark); c.paint(); c.set_operator(cairo.OPERATOR_DEST_OUT)
    for x, y, a, b, k, an in holes:
        if k > .01: soft(c, x, y, a, b, (0, 0, 0), k, an); soft(c, x, y, a * .8, b * .8, (0, 0, 0), k * .8, an)
    c.set_operator(cairo.OPERATOR_OVER); g = c.pop_group(); c.set_source(g); c.paint()

# ---------------- close to the floor: his boots at 300, the foot of the column, her boots at 1900 ----------------
def floorclose(c, cx=0.0, flat=False, t=0.0, her=True):
    c.save(); c.translate(-cx, 0); c.rectangle(-200, -100, 3000, H + 200); lgrad(c, 0, 0, 0, 1200, ((0, RD if not flat else RB, 1), (1, RB if not flat else RA, 1))); c.fill(); R = random.Random(4)
    for j in range(7): y0 = 180 + 150 * j; Q = [(x, y0 + 40 * math.sin(x / 390 + j * 2) + 16 * math.sin(x / 120 + j)) for x in range(-60, 2560, 40)]; [line(c, Q[k:k + m], 8, INK, 1 if flat else .35) for k, m in ((0, 14), (17, 20), (40, 9), (51, 13))]
    path(c, ('M', 860, 1206), ('C', 980, 1000, 1000, 600, 990, -60), ('L', 1310, -60), ('C', 1300, 600, 1320, 1000, 1450, 1206), 'Z'); lgrad(c, 940, 0, 1380, 0, ((0, RP, 1), (.4, RA, 1), (1, RC if not flat else RB, 1))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke()
    for i in range(9): yy = 120 + 126 * i; c.new_path(); c.move_to(1000 - 4 * i, yy); c.curve_to(1080, yy + 40, 1220, yy + 40, 1300 + 5 * i, yy + 6); c.set_source_rgba(*INK, 1 if flat else .5); c.set_line_width(8); c.stroke()
    c.rectangle(-200, 1190, 3000, 900); lgrad(c, 0, 1190, 0, 1900, ((0, RP, 1), (.12, RA, 1), (.6, RB, 1), (1, RC, 1))); c.fill(); line(c, [(x, 1190 + 5 * math.sin(x / 70)) for x in range(-60, 2560, 30)], 12, INK)
    for i in range(30): x, y = R.uniform(-40, 2400), R.uniform(1230, 1880); L_ = R.uniform(60, 220); line(c, [(x, y), (x + L_, y + R.uniform(-8, 10))], R.uniform(5, 9), INK, 1 if flat else .35)
    for x, q in ((90, 26), (760, 20), (1560, 24), (2230, 30)): oval(c, x, 1200, q * 1.5, q); fill_stroke(c, rgb(RB), 8, INK)
    for who in ('him', 'her') if her else ('him',):
        k = 1 if who == 'him' else -1; X = 330 if who == 'him' else 1960; bc = rgb('6C76A8' if who == 'him' else '5FAE86'); path(c, *flip_x([('M', 330, -20), ('C', 300, -340, 420, -560, 640, -760), ('L', 1100, -760), ('L', 1100, -20), 'Z'], k)) if False else None
        c.save(); c.translate(X, 1204); path(c, *flip_x([('M', 190, 0), ('C', 150, -150, 210, -330, 300, -470), ('C', 360, -560, 420, -640, 470, -700), ('L', 620, -700), ('C', 600, -400, 600, -200, 600, 0), 'Z'], k)); lgrad(c, 180 * k, 0, 620 * k, 0, ((0, mix(bc, (1, 1, 1), .30), 1), (.5, bc, 1), (1, mix(bc, INK, .28 if not flat else .08), 1))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke(); [line(c, [(k * a, -b), (k * (a + 50), -b * .5), (k * (a + 20), -20)], 8, INK, .8) for a, b in ((260, 300), (350, 430), (440, 300))]; line(c, [(k * 262, -210), (k * 300, -330)], 14, (1, 1, 1), .5)
        for dx in (150, 0): boot15(c, k * (dx + 60), 0, 330, *(('FF6438', 'FFF6E9') if who == 'him' else ('8A5BE0', 'FFD166')), face=-k)
        c.restore()
    c.restore()
def edge15(c, flat=False):
    """The place where the floor stops."""
    c.rectangle(-80, -80, W + 160, H + 160); lgrad(c, 0, 0, 0, 1300, ((0, RC if not flat else RB, 1), (1, RB if not flat else RA, 1))); c.fill(); R = random.Random(21)
    for j in range(8): y0 = 260 + 120 * j; Q = [(x, y0 + 30 * math.sin(x / 260 + j * 2.2) + 12 * math.sin(x / 90 + j)) for x in range(-60, W + 80, 30)]; k = R.randint(0, 5); line(c, Q[k:k + R.randint(10, 22)], 8, INK, 1 if flat else .4); line(c, Q[k + 24:], 7, INK, 1 if flat else .4)
    for i in range(9): stal(c, 40 + 128 * i + R.uniform(-20, 20), 250 + 30 * math.sin(i * 1.7), R.uniform(60, 104), R.uniform(110, 260), False, RB, i + 60, flat)
    c.rectangle(-80, -80, W + 160, 344); fillc(c, RC); line(c, [(x, 262 + 22 * math.sin(x / 120)) for x in range(-60, W + 80, 30)], 14, INK)
    c.rectangle(640, 1120, 600, 1000); fillc(c, '9C86A6' if flat else RX); path(c, ('M', -90, 1196), ('C', 200, 1180, 420, 1206, 640, 1190), ('C', 668, 1230, 640, 1290, 664, 1360), ('C', 690, 1450, 640, 1560, 668, 1660), ('C', 690, 1760, 650, 1900, 670, 2040), ('L', -90, 2040), 'Z'); lgrad(c, 0, 1190, 0, 1900, ((0, RP, 1), (.08, RA, 1), (1, RC, 1))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(16); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); [line(c, [(x, y), (x + L_, y + 6)], 8, INK, 1 if flat else .4) for x, y, L_ in ((40, 1290, 210), (330, 1360, 240), (90, 1480, 160), (420, 1540, 180), (60, 1680, 260), (460, 1740, 130))]
def cutaway(c, t=0.0, eyes=0.0):
    """How deep. The hill from the side, sawn open. There is one more thing in it than he knows."""
    c.rectangle(-80, -80, W + 160, H + 160); fillc(c, RB); c.rectangle(-80, -80, W + 160, 480); fillc(c, '8FA8C8'); path(c, ('M', -80, 430), ('C', 160, 380, 340, 330, 560, 372), ('C', 800, 420, 960, 372, 1180, 400), ('L', 1180, 2060), ('L', -80, 2060), 'Z'); fill_stroke(c, rgb(RA), 14, INK)
    for x, s_ in ((90, 130), (190, 100), (760, 120), (900, 150), (1010, 110)): y = 410 - 20 * math.sin(x / 200); path(c, ('M', x, y - s_), ('L', x + s_ * .3, y - s_ * .36), ('L', x + s_ * .14, y - s_ * .36), ('L', x + s_ * .36, y), ('L', x - s_ * .36, y), ('L', x - s_ * .14, y - s_ * .36), ('L', x - s_ * .3, y - s_ * .36), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('7FAE8A'), 9, INK)
    T_ = [(430, 366), (470, 470), (700, 560), (860, 640), (800, 740), (520, 800), (300, 880), (330, 990), (560, 1060)]; P = [T_[0]]
    for a, b, e in zip(T_, T_[1:], T_[2:] + [T_[-1]]): m = ((b[0] + e[0]) / 2, (b[1] + e[1]) / 2); P += [((1 - u) ** 2 * P[-1][0] + 2 * u * (1 - u) * b[0] + u * u * m[0], (1 - u) ** 2 * P[-1][1] + 2 * u * (1 - u) * b[1] + u * u * m[1]) for u in (.25, .5, .75, 1)]
    for w, col in ((104, INK), (78, rgb('E9D2C0'))): line(c, P, w, col)
    for (x, y, a, b) in ((700, 1090, 250, 128), (240, 1560, 190, 96)): smooth_poly(c, _blob(x, y, a, b, int(x), .10)); c.set_source_rgb(*INK); c.set_line_width(28); c.stroke_preserve(); fillc(c, 'E9D2C0')
    for w, col in ((80, INK), (54, rgb('E9D2C0'))): line(c, [(520, 1130), (360, 1260), (430, 1390), (280, 1500)], w, col)
    for (x, y, a, b) in ((700, 1090, 240, 118), (240, 1560, 180, 86)): smooth_poly(c, _blob(x, y, a, b, int(x), .10)); fillc(c, 'E9D2C0')
    [stal(c, x, y, 26, h_, False, RB, i, True) for i, (x, y, h_) in enumerate(((560, 1000, 50), (640, 978, 70), (740, 974, 56), (830, 996, 48), (170, 1486, 46), (250, 1474, 60), (330, 1492, 40)))]
