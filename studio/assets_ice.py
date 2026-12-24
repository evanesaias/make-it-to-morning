"""Set pieces for a frozen lake: black ice at night and at dawn, the shore, a warning sign, a log cabin outside and inside, sled, cracks, splash,
the lake cut open (ice, hole, deep water), him in the water, on his belly, rolling and from above, a fish, a stove, a hot water bottle, a stopwatch."""
from assets import *

W0, W1, W2, W3 = rgb('04141C'), rgb('0A2E3C'), rgb('12566A'), rgb('2A8799')
ICE_L, ICE, ICE_M, ICE_D = rgb('E3FAFF'), rgb('A9DCEA'), rgb('5E9FBC'), rgb('1E4A66')
COLD = rgb('4FA3FF')
LAKE = {
 'night': dict(sky=('050A1E', '0A1A40', '12315C', '1B5670'), far=('12305A', '0E2347'), pine=('0D2140', '081630'), shore=('9CC4DC', '4A7FA3'), ice=('2F7488', '0D3444', '061C28', '030F17')),
 'dawn':  dict(sky=('4A5FA8', 'B77FB4', 'FFA27C', 'FFE0A0'), far=('A9749E', '86588C'), pine=('5B3F70', '3F2C58'), shore=('FFE9DA', 'E0A9B0'), ice=('FFD3AE', 'C98FA6', '6E6A94', '3A4468')),
}
_ice = {}

def lgrad(c, x0, y0, x1, y1, stops):
    """stops: (place, colour) or (place, colour, alpha)."""
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for q in stops: g.add_color_stop_rgba(q[0], *(rgb(q[1]) if isinstance(q[1], str) else q[1]), q[2] if len(q) > 2 else 1)
    c.set_source(g)
def soft(c, x, y, a, b, col, al, rot=0.0):
    """A soft oval of light or shadow."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(1, b / a); glow(c, 0, 0, a, col, al); c.restore()

# ---------- the lake, seen from the ice ----------
def lake(tod='night', w=1500, h=H, hz=790, seed=8):
    """Sky, far hills, pines, snowy shore and black ice. Blit it at x = -210. The shore line is at y = hz. Cached."""
    key = ('lake', tod, w, hz)
    if key in _ice: return _ice[key]
    P = LAKE[tod]; s, c = surface(w, h); R = random.Random(seed); n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz, w, h)
    if tod == 'night':
        for i in range(0, w, 5):      # aurora: a curtain with a bright hem
            u = i / w; hem = hz - 330 + 80 * math.sin(u * 7.0 + .6) + 34 * math.sin(u * 17 + 2); a = 1.5 * clamp(.5 + .5 * math.sin(u * 11 + 1.2) + .25 * math.sin(u * 29)); tall = 300 + 90 * math.sin(u * 9)
            lgrad(c, 0, hem - tall, 0, hem + 50, ((0, '6FE8B0', 0), (.55, '4FD9A8', .10 * a), (.86, '8CF5C0', .26 * a), (1, '8CF5C0', 0))); c.rectangle(i, hem - tall, 5.4, tall + 50); c.fill()
        for i in range(300): r = R.uniform(.9, 2.6); c.arc(R.uniform(0, w), hz * R.random() ** .8 * .93, r, 0, 2 * math.pi); fillc(c, (1, 1, 1), R.uniform(.25, .95))
        for i in range(12): x, y = R.uniform(0, w), R.uniform(120, hz - 330); glow(c, x, y, 22, rgb('CFE8FF'), .5); c.arc(x, y, 3.2, 0, 2 * math.pi); fillc(c, (1, 1, 1))
    for (col, base, amp, sd) in ((P['far'][0], hz - 66, 62, 1), (P['far'][1], hz - 30, 40, 5)):
        c.new_path(); c.move_to(-10, hz + 20); [c.line_to(x, base - amp * (.55 * math.sin(x / 210 + sd) + .45 * math.sin(x / 83 + sd * 2.3))) for x in range(-10, w + 31, 14)]; c.line_to(w + 20, hz + 20); c.close_path(); fillc(c, col)
    np_ = int(w / 22.8)
    for i in range(np_ + 2): x = i * w / np_ + R.uniform(-13, 13); pine(c, x, hz + 6, R.uniform(84, 176) * (1 + .5 * abs(x / w - .5)), mix(rgb(P['pine'][0]), rgb(P['far'][0]), R.uniform(0, .45)), i)
    top = [(x, hz - 9 + 7 * math.sin(x / 71) + 4 * math.sin(x / 23)) for x in range(-10, w + 31, 14)]
    c.new_path(); c.move_to(-10, hz + 24); [c.line_to(*p) for p in top]; c.line_to(w + 20, hz + 24); c.close_path(); lgrad(c, 0, hz - 16, 0, hz + 24, ((0, P['shore'][0]), (1, P['shore'][1]))); c.fill()
    # the ice: a dark mirror
    s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(h, s.get_stride() // 4, 4).copy(); y0 = hz + 16; lgrad(c, 0, y0, 0, h, [(q, col) for q, col in zip((0, .16, .48, 1), P['ice'])]); c.rectangle(0, y0, w, h - y0); c.fill(); s.flush()
    b = np.frombuffer(s.get_data(), np.uint8).reshape(h, s.get_stride() // 4, 4); m = min(h - y0, int(y0 / .82)); src = a[np.clip(y0 - 1 - (np.arange(m) * .82).astype(int), 0, h - 1)]; src = cv2.GaussianBlur(src, (3, 9), 0); k = (np.clip(1 - np.arange(m) / m, 0, 1) ** 1.1 * (.50 if tod == 'night' else .62))[:, None, None]
    out = b.copy(); out[y0:y0 + m] = (out[y0:y0 + m] * (1 - k) + src * k).astype(np.uint8); s2 = cairo.ImageSurface.create_for_data(bytearray(out.tobytes()), cairo.FORMAT_RGB24, w, h, s.get_stride()); s, c = surface(w, h); blit(c, s2)
    for i in range(9):      # wind-blown snow lying on the ice
        v = (i + .5) / 9; y = hz + 40 + (h - hz) * v ** 1.4; L_ = lerp(120, 560, v); x = R.uniform(-80, w - 60); soft(c, x, y, L_, lerp(6, 30, v), ICE_L if tod == 'night' else rgb('FFF3E6'), .20)
    for i in range(16): v = R.random(); y = hz + 26 + (h - hz) * v ** 1.6; x = R.uniform(-50, w); L_ = lerp(60, 420, v) * R.uniform(.5, 1); line(c, [(x, y), (x + L_, y + R.uniform(-6, 6))], 1.5 + 3 * v, (1, 1, 1), .10)
    for i in range(7):      # old healed cracks
        v = R.uniform(.05, .9); x, y = R.uniform(0, w), hz + 40 + (h - hz) * v; P_ = [(x, y)]
        for j in range(7): x += R.uniform(40, 120) * (1 if i % 2 else -1); y += R.uniform(-9, 14) * (1 + v); P_.append((x, y))
        line(c, P_, 1.6 + 2.6 * v, ICE_L, .20)
    for i in range(70): v = R.random(); y = hz + 60 + (h - hz) * v ** 1.2; oval(c, R.uniform(0, w), y, 2 + 9 * v * R.random(), 1 + 4 * v * R.random()); fillc(c, ICE_L, .16)
    _ice[key] = s; return s

def cracks(c, x, y, R0, k, seed=1, n=9, flat=.34, w=9.0, col=(1, 1, 1), a=1.0, hub=0.0, ink=True):
    """White cracks running out from x, y. R0: length; k: 0..1 how far they have run; flat: 1 seen from above, .3 lying on the ice in front of us; hub: radius they start at."""
    if k <= 0: return
    R = random.Random(seed); arms = []
    for i in range(n):
        an = 2 * math.pi * (i + R.uniform(-.28, .28)) / n; L_ = R0 * R.uniform(.55, 1.0); P = [(hub * math.cos(an), hub * math.sin(an))]; m = 7
        for j in range(1, m + 1): r = hub + L_ * j / m; q = an + R.uniform(-.16, .16); P.append((r * math.cos(q), r * math.sin(q)))
        arms.append((P, 1.0, 0)); j = R.choice((2, 3, 4)); b = an + R.choice((-1, 1)) * R.uniform(.5, .9); p0 = P[j]; Q = [p0]
        for q in range(1, 4): r = L_ * .13 * q; e = b + R.uniform(-.2, .2); Q.append((p0[0] + r * math.cos(e), p0[1] + r * math.sin(e)))
        arms.append((Q, .6, j))
    for ps in ((1, 0) if ink else (0,)):
        for P, t, j0 in arms:
            m = len(P) - 1; g = clamp(k * 1.15 if t == 1 else (k * 1.15 * 7 - j0) / 3.0) * m; Q = [P[0]]
            for j in range(m):
                if g >= j + 1: Q.append(P[j + 1])
                elif g > j: Q.append((lerp(P[j][0], P[j + 1][0], g - j), lerp(P[j][1], P[j + 1][1], g - j))); break
                else: break
            if len(Q) < 2: continue
            Z = [(x + p[0], y + p[1] * flat) for p in Q]; N = len(Z)
            for j in range(N - 1): ww = w * t * (1 - .72 * j / max(1, m)); line(c, [Z[j], Z[j + 1]], ww + (7 if ps else 0), (.01, .06, .10) if ps else col, (.55 if ps else 1) * a)

def shard(c, pts, thick=22, col=ICE, edge=ICE_M, lw=9, a=1.0):
    """A broken plate of ice: its top face, and the thickness below it."""
    c.set_line_join(cairo.LINE_JOIN_ROUND); q = [(x, y + thick) for x, y in pts]; poly(c, q); fill_stroke(c, edge, lw)
    for (p0, p1), (q0, q1) in zip(zip(pts, pts[1:] + pts[:1]), zip(q, q[1:] + q[:1])): poly(c, [p0, p1, q1, q0]); fillc(c, edge)
    poly(c, pts); g = cairo.LinearGradient(0, min(p[1] for p in pts), 0, max(p[1] for p in pts) + 1); g.add_color_stop_rgb(0, *ICE_L); g.add_color_stop_rgb(1, *col); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()

# ---------- things on the shore and on the ice ----------
RED, WOODC, WOODD = rgb('E23A46'), rgb('8A5A44'), rgb('5E3A34')
def lake_sign(c, x, y, s, t=0, lit=1.0, snowy=1.0, shake=0.0):
    """The warning sign. x, y: foot of the post; s: width of the board (height about 1.5 s)."""
    q = lambda v: mix((.03, .07, .14), rgb(v) if isinstance(v, str) else v, .30 + .70 * lit); c.save(); c.translate(x, y); c.rotate(shake); k = s / 1000; c.scale(k, k); lw = 26
    for dx in (-300, 300): rr(c, dx - 42, -1330, 84, 1350, 18); fill_stroke(c, q(WOODC), lw); line(c, [(dx - 10, -1240), (dx - 4, -40)], 12, q(WOODD), .7)
    rr(c, -430, -1390, 860, 210, 34); fill_stroke(c, q(rgb('2F6E8F')), lw); text(c, 'MIRROR LAKE', 0, -1244, 128, q(PAPER))
    rr(c, -500, -1140, 1000, 640, 44); fill_stroke(c, q('FBF6EE'), lw + 4); c.save(); rr(c, -484, -1124, 968, 608, 34); c.clip(); c.rectangle(-500, -1140, 1000, 316); c.set_source_rgb(*q(RED)); c.fill(); c.rectangle(-500, -834, 1000, 22); c.set_source_rgb(*q(INK)); c.fill(); c.restore()
    text(c, 'DANGER', 0, -896, 246, q('FFFFFF')); text(c, 'THIN ICE', 0, -580, 232, q(RED))
    for dx, dy in ((-440, -1085), (440, -1085), (-440, -555), (440, -555)): c.arc(dx, dy, 15, 0, 2 * math.pi); fillc(c, q('3A3F70'))
    if snowy > .02:
        c.new_path(); c.move_to(-452, -1376); c.curve_to(-456, -1440 * 1, -330, -1462, -240, -1440); c.curve_to(-120, -1486, 60, -1470, 150, -1446); c.curve_to(270, -1476, 440, -1456, 452, -1376); c.close_path(); fill_stroke(c, q('F4F9FF'), 20)
        for i, (dx, L_) in enumerate(((-380, 62), (-318, 104), (-256, 50), (250, 84), (318, 56), (392, 112))): poly(c, [(dx - 22, -496), (dx + 22, -496), (dx, -496 + L_)]); fill_stroke(c, q(ICE_L), 11)
    c.restore()

def cabin_out(c, x, y, s, t=0, lit=1.0, dark=.35, smoke=1.0, door=0.0, col='9A5A3E'):
    """Small log cabin by the lake. x, y: ground under the middle; s: width of the wall."""
    q = lambda v: mix(rgb(v) if isinstance(v, str) else v, rgb('0B1A38'), dark); c.save(); c.translate(x, y); c.scale(s / 1000, s / 1000); lw = 26
    if smoke > .02:
        for i in range(8): v = (t * .16 + i / 8) % 1; puff(c, 300 + 260 * v * v + 26 * math.sin(v * 9 + t), -1010 - 640 * v, 50 + 120 * v, mix(rgb('DCE8F4'), rgb('FFE3CC'), .4 * (1 - dark)), .50 * smoke * (1 - v) * clamp(v * 9))
    rr(c, 236, -1010, 128, 300, 12); fill_stroke(c, q('7C6A74'), lw); rr(c, 212, -1040, 176, 52, 14); fill_stroke(c, q('A08E96'), lw)
    rr(c, -500, -560, 1000, 570, 20); fill_stroke(c, q(col), lw)
    for i in range(6): yy = -555 + i * 95; line(c, [(-488, yy + 92), (488, yy + 92)], 13, INK, .55); line(c, [(-470, yy + 26), (470, yy + 26)], 10, (1, .85, .7), .14)
    for k in (-1, 1): [(c.arc(k * 500, -512 + i * 95, 47, 0, 2 * math.pi), fill_stroke(c, q('B8764E'), 18), c.arc(k * 500, -512 + i * 95, 19, 0, 2 * math.pi), c.set_source_rgba(*INK, .5), c.set_line_width(9), c.stroke()) for i in range(6)]
    W_ = mix(q('27345E'), rgb('FFC861'), lit)
    if lit > .02: glow(c, -210, -300, 560, SUN, .60 * lit)
    rr(c, -350, -420, 290, 250, 16); fill_stroke(c, W_, lw); line(c, [(-205, -415), (-205, -175)], 15, INK); line(c, [(-345, -295), (-65, -295)], 15, INK); c.new_path(); c.move_to(-372, -160); c.curve_to(-350, -206, -60, -206, -38, -160); c.close_path(); fill_stroke(c, q('EFF6FF'), 16)
    if door > .02: rr(c, 110, -460, 230, 470, 14); fill_stroke(c, rgb('FFD98A'), lw); glow(c, 225, -230, 520, SUN, .7 * door); poly(c, [(340, -460), (340 + 120 * door, -496), (340 + 120 * door, 44), (340, 10)]); fill_stroke(c, q('2F7F88'), lw)
    else: rr(c, 110, -460, 230, 470, 14); fill_stroke(c, q('2F7F88'), lw); c.arc(300, -220, 17, 0, 2 * math.pi); fill_stroke(c, SUN, 9)
    poly(c, [(-520, -540), (0, -905), (520, -540)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q(mix(rgb(col), INK, .28)), lw); [line(c, [(i * 88, -560), (i * 88, -880 + abs(i) * 62)], 10, INK, .45) for i in range(-4, 5)]; c.arc(0, -690, 46, 0, 2 * math.pi); fill_stroke(c, W_, 20)
    c.new_path(); c.move_to(-640, -500); c.line_to(-90, -900); c.curve_to(-40, -936, 40, -936, 90, -900); c.line_to(640, -500); c.curve_to(676, -470, 648, -430, 606, -446); c.line_to(0, -800); c.line_to(-606, -446); c.curve_to(-648, -430, -676, -470, -640, -500); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('6B4038'), lw)
    c.new_path(); c.move_to(-652, -506); c.line_to(-96, -912); c.curve_to(-40, -990, 40, -990, 96, -912); c.line_to(652, -506); c.curve_to(690, -560, 640, -610, 596, -632); c.line_to(130, -968); c.curve_to(60, -1040, -60, -1040, -130, -968); c.line_to(-596, -632); c.curve_to(-640, -610, -690, -560, -652, -506); c.close_path(); g = cairo.LinearGradient(0, -1030, 0, -500); g.add_color_stop_rgb(0, *q('FFFFFF')); g.add_color_stop_rgb(1, *q('B9D4EC')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    c.new_path(); c.move_to(-660, 26); c.curve_to(-560, -52, -360, -30, -240, -18); c.curve_to(0, 6, 120, -40, 320, -14); c.curve_to(480, -40, 600, -30, 670, 26); c.close_path(); fillc(c, q('EAF3FF')); c.restore()

def sled(c, x, y, s, t=0, wob=0.0, rope=None, lit=1.0):
    """Red sled with a bait bucket and a short fishing rod. x, y: ice under the middle; s: length. rope: where the rope ends."""
    q = lambda v: mix((.03, .08, .14), rgb(v) if isinstance(v, str) else v, .25 + .75 * lit)
    if rope: ax, ay = x + s * .50, y - s * .20; mx, my = (ax + rope[0]) / 2, max(ay, rope[1]) + s * .10; [(c.new_path(), c.move_to(ax, ay), c.curve_to(mx, my, mx, my, *rope), c.set_line_cap(cairo.LINE_CAP_ROUND), c.set_source_rgb(*col), c.set_line_width(w), c.stroke()) for w, col in ((13, INK), (5.5, q('F0D9B8')))]
    c.save(); c.translate(x, y); c.rotate(wob); c.scale(s / 1000, s / 1000); lw = 30
    c.save(); c.translate(-280, -260); c.rotate(-.42); line(c, [(0, 0), (0, -560)], 34, INK); line(c, [(0, 0), (0, -560)], 14, q('F6C23A')); line(c, [(0, 0), (0, -120)], 52, INK); line(c, [(0, 0), (0, -120)], 28, q(WOODC)); c.arc(20, -150, 34, 0, 2 * math.pi); fill_stroke(c, q('C9D0EE'), 14); c.restore()
    poly(c, [(-150, -640), (210, -640), (176, -210), (-116, -210)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('EDE6D6'), lw); oval(c, 30, -640, 182, 46); fill_stroke(c, q('CFC5B4'), lw * .8); c.new_path(); c.arc(30, -640, 178, math.pi * 1.04, math.pi * 1.96); c.set_source_rgb(*INK); c.set_line_width(17); c.stroke(); rr(c, -116, -520, 292, 176, 22); fill_stroke(c, q('2B8FA8'), 18); text(c, 'BAIT', 30, -388, 136, q(PAPER))
    c.new_path(); c.move_to(-520, -250); c.line_to(360, -250); c.curve_to(500, -250, 560, -340, 540, -430); c.curve_to(536, -470, 590, -470, 600, -430); c.curve_to(630, -270, 540, -120, 370, -120); c.line_to(-520, -120); c.curve_to(-600, -120, -600, -250, -520, -250); c.close_path(); fill_stroke(c, q(RED), lw); line(c, [(-500, -205), (380, -205)], 18, (1, 1, 1), .35 * lit)
    for dx in (-360, 220): line(c, [(dx, -130), (dx, -50)], 46, INK); line(c, [(dx, -130), (dx, -50)], 20, q('C9D0EE'))
    line(c, [(-520, -30), (440, -30), (560, -90)], 50, INK); line(c, [(-520, -30), (440, -30), (560, -90)], 24, q('C9D0EE')); c.restore()

# ---------- the lake cut open ----------
def water(c, t, yl=720, lx=590, la=1.0, tod='night', deepness=1.0):
    """Everything under the ice line: dark water, rays from the hole at lx, drifting specks."""
    top, mid = (W2, W1) if tod == 'night' else (rgb('E79C86'), rgb('6E5F92'))
    lgrad(c, 0, yl - 40, 0, H, ((0, mix(top, W3, .35 * la)), (.22, top), (.52, mid), (.80, W0), (1, mix(W0, (0, 0, 0), .5 * deepness)))); c.rectangle(-300, yl - 40, W + 600, H - yl + 400); c.fill()
    if la > .02:
        soft(c, lx, yl + 40, 620, 420, rgb('7FE3E8'), .34 * la)
        for i in range(7):
            a = -.52 + i * .172 + .03 * math.sin(t * .7 + i * 1.7); wd = 60 + 26 * math.sin(i * 2.3); L_ = 900 + 120 * math.sin(i * 1.3 + t * .4); x0 = lx + (i - 3) * 52; al = la * (.10 + .05 * math.sin(t * .9 + i * 2.1))
            lgrad(c, 0, yl, 0, yl + L_, ((0, 'BFF7F2', al), (1, 'BFF7F2', 0))); poly(c, [(x0 - 22, yl), (x0 + 22, yl), (x0 + math.sin(a) * L_ + wd, yl + L_), (x0 + math.sin(a) * L_ - wd, yl + L_)]); c.fill()
    specks(c, t, (-40, yl + 30, W + 40, H), 34, .5)
def specks(c, t, box_, n=30, a=.5, seed=6, dy=-9):
    R = random.Random(seed); x0, y0, x1, y1 = box_
    for i in range(n): x = x0 + (R.uniform(0, x1 - x0) + t * R.uniform(-14, 14)) % (x1 - x0); y = y0 + (R.uniform(0, y1 - y0) + t * dy * R.uniform(.4, 1.6)) % (y1 - y0); c.arc(x, y, R.uniform(1.4, 4.4), 0, 2 * math.pi); fillc(c, 'CFF6F4', a * R.uniform(.25, 1))
def slab(c, x, side, th, yl=720, t=0, seed=1, grow=0.0, crack=0.0, lit=1.0, snowy=1.0, tod='night'):
    """The ice in cross-section. x: the broken edge; side: -1 it runs off to the left, 1 to the right; th: thickness at the edge; grow: how much thicker it gets further out."""
    R = random.Random(seed); y0 = yl - 34; far = -330 if side < 0 else W + 330; n = 9; E = [(x + side * R.uniform(-4, 20) * (1 if i % 2 else .1), lerp(y0, y0 + th, i / 5)) for i in range(6)]; bot = []
    for i in range(1, n + 1): u = i / n; bot.append((lerp(x, far, u), y0 + th * (1 + grow * u) + R.uniform(-7, 7)))
    def path(): poly(c, E + bot + [(far, y0)])
    L_, M, D = (ICE_L, ICE, ICE_M) if tod == 'night' else (rgb('FFF6EC'), rgb('F3D3CE'), rgb('B79AB8')); path(); lgrad(c, 0, y0, 0, y0 + th * (1 + grow), ((0, L_), (.35, M), (1, D))); c.fill(); c.save(); path(); c.clip()
    for i in range(26): bx, by = lerp(x, far, R.random()), y0 + th * R.uniform(.25, 1.1); oval(c, bx, by, R.uniform(4, 13), R.uniform(3, 8)); fillc(c, (1, 1, 1), .5)
    for i in range(6): bx = lerp(x, far, R.random()); line(c, [(bx, y0 + 6), (bx + R.uniform(-20, 20), y0 + th * .5), (bx + R.uniform(-34, 34), y0 + th * 1.1)], 4, (1, 1, 1), .55)
    if crack > .02:
        for i, (fx, L2) in enumerate(((.10, 1.0), (.19, .8), (.30, .9), (.43, .6))): bx = x + side * fx * 560; P = [(bx, y0), (bx + 16, y0 + th * .3), (bx - 12, y0 + th * .6), (bx + 10, y0 + th * 1.1)]; k = clamp(crack * 1.6 - i * .2); m = int(1 + 3 * k * L2); line(c, P[:m + 1], 13, INK) if k > 0 else None
    c.restore(); path(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
    if snowy > .02: c.new_path(); c.move_to(x + side * 26, y0 + 2); m = 8; [c.curve_to(*(lambda a, b: (a, y0 - 15 - 7 * (i % 2), b, y0 - 15 - 7 * ((i + 1) % 2), b, y0 - 9))(lerp(x + side * 26, far, (i + .4) / m), lerp(x + side * 26, far, (i + 1) / m))) for i in range(m)]; c.line_to(far, y0 + 2); c.close_path(); fillc(c, 'FFFFFF' if tod == 'night' else 'FFF3E8', .95)
def surface_line(c, t, x0, x1, yl=720, amp=6.0, foam=1.0):
    """The top of the water inside the hole."""
    P = [(lerp(x0, x1, i / 22), yl + amp * math.sin(i * .9 + t * 5) + amp * .5 * math.sin(i * 1.7 - t * 7)) for i in range(23)]; line(c, P, 15, INK, .55); line(c, P, 8, rgb('D9FBFA'), foam)
def cut(c, t, yl=720, x0=330, x1=830, tl=110, tr=46, tod='night', body=None, over=None, sign_=True, cab=True, moon_=True, la=1.0, amp=6.0, growl=.35, crackr=0.0, crackl=0.0, sled_=None, ss=218, shy=112, on_ice=None, slabs=True):
    """The whole split-level picture. body(c): drawn in the water behind the ice front; over(c): drawn on top of everything; on_ice(c): stands on the ice."""
    dy = yl - shy - 790; blit(c, lake(tod), -210, dy); ys = yl - shy
    if moon_ and tod == 'night': moon(c, 868, max(372, dy + 520), 62)
    if sign_: lake_sign(c, 150, ys + 6, 232, t)
    if cab: cabin_out(c, 936, ys + 22, 168, t, lit=1.0 if tod == 'night' else .3, dark=.35 if tod == 'night' else .05)
    water(c, t, yl, (x0 + x1) / 2, la, tod); surface_line(c, t, x0 - 20, x1 + 20, yl, amp)
    if body: body(c); lgrad(c, 0, yl, 0, yl + 700, ((0, '2FA3AE', .26), (.5, W1, .30), (1, W0, .45))); c.rectangle(-300, yl, W + 600, H); c.fill(); surface_line(c, t + .4, x0 - 20, x1 + 20, yl + 5, amp)
    if slabs: slab(c, x0, -1, tl, yl, t, 3, growl, crackl, tod=tod); slab(c, x1, 1, tr, yl, t, 5, .10, crackr, tod=tod)
    if sled_ is not None: sled(c, sled_, yl - 36, ss, t)
    if on_ice: on_ice(c)
    if over: over(c)

# ---------- him, in a heavy coat ----------
COAT, COAT_D, COAT_L, PANTS = TEAL, mix(TEAL, INK, .24), mix(TEAL, (1, 1, 1), .22), rgb('3A3F70')
def bluepart(c, pts, k, w):
    """The outer part of an arm or leg turned blue by the cold. pts run from the body to the tip."""
    if k <= .01: return
    d = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]; need = sum(d) * clamp(k); P = [pts[-1]]
    for a, b, q in reversed(list(zip(pts, pts[1:], d))):
        if need <= 0: break
        u = min(1, need / max(1e-6, q)); P.append((lerp(b[0], a[0], u), lerp(b[1], a[1], u))); need -= q
    line(c, P, w, COLD); line(c, P, w * .40, rgb('BFE4FF'), .85)
def arm(c, a, h, r, bend=1, cold=0.0, col=COAT, mit=EMBER, e=None):
    e = e or joint(*a, *h, r * 1.15, r * 1.1, bend); line(c, [a, e, h], r * .62, INK); line(c, [a, e, h], r * .42, col); bluepart(c, [a, e, h], cold, r * .42); d = math.atan2(h[1] - e[1], h[0] - e[0]); m = mix(mit, COLD, clamp(cold * 5) * .85)
    c.save(); c.translate(*h); c.rotate(d); rr(c, -r * .30, -r * .29, r * .2, r * .58, r * .08); fill_stroke(c, PAPER, r * .09); c.arc(r * .16, -r * .20 * (1 if bend > 0 else -1), r * .13, 0, 2 * math.pi); fill_stroke(c, m, r * .09); c.save(); c.scale(1.12, 1); c.arc(r * .12, 0, r * .27, 0, 2 * math.pi); c.restore(); fill_stroke(c, m, r * .10); c.restore()
def leg(c, a, f, r, bend=1, cold=0.0, toe=0.0, k=None):
    k = k or joint(*a, *f, r * 1.0, r * 1.0, bend); line(c, [a, k, f], r * .70, INK); line(c, [a, k, f], r * .48, PANTS); bluepart(c, [a, k, f], cold, r * .48); c.save(); c.translate(*f); c.rotate(toe); rr(c, -r * .30, -r * .22, r * .74, r * .46, r * .18); fill_stroke(c, mix(EMBER, COLD, clamp(cold * 5) * .85), r * .10); c.restore()
def coat(c, x, y, r, puff_=0.0, hem=3.55, zip_=1.0, xray=0.0, t=0, lw=None):
    """Quilted coat hanging from the collar; x, y is the head. puff_: air in it."""
    lw = lw or r * .115; p = puff_; w1, w2 = r * (1.18 + .30 * p), r * (1.12 + .42 * p)
    def path(): c.new_path(); c.move_to(x - r * .50, y + r * .96); c.curve_to(x - r * 1.00, y + r * .98, x - w1 * 1.02, y + r * 1.22, x - w1 * 1.04, y + r * 1.85); c.curve_to(x - w1 * 1.10, y + r * 2.5, x - w2 * 1.06, y + r * 2.9, x - w2, y + r * (hem - .22)); c.curve_to(x - w2 * .98, y + r * (hem + .10), x - w2 * .80, y + r * (hem + .16), x - r * .55, y + r * (hem + .16)); c.line_to(x + r * .55, y + r * (hem + .16)); c.curve_to(x + w2 * .80, y + r * (hem + .16), x + w2 * .98, y + r * (hem + .10), x + w2, y + r * (hem - .22)); c.curve_to(x + w2 * 1.06, y + r * 2.9, x + w1 * 1.10, y + r * 2.5, x + w1 * 1.04, y + r * 1.85); c.curve_to(x + w1 * 1.02, y + r * 1.22, x + r * 1.00, y + r * .98, x + r * .50, y + r * .96); c.close_path()
    path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(COAT, rgb('9BEFE6'), .45 * xray), lw); c.save(); path(); c.clip(); oval(c, x + w1 * .85, y + r * 2.6, r * .55, r * 2.2); fillc(c, COAT_D, .55 * (1 - xray)); oval(c, x - w1 * .52, y + r * 1.8, r * .30, r * .75, .15); fillc(c, COAT_L, .55)
    for i in range(1, 4 + int((hem - 3.55) / .62)): yy = y + r * (1.35 + .62 * i); c.new_path(); c.move_to(x - w2 * 1.1, yy - r * .06); c.curve_to(x - r * .5, yy + r * .16, x + r * .5, yy + r * .16, x + w2 * 1.1, yy - r * .06); c.set_source_rgba(*INK, .42); c.set_line_width(r * .06); c.stroke()
    c.restore()
    if zip_ > .02: line(c, [(x, y + r * 1.25), (x, y + r * (hem + .12))], r * .15, INK); line(c, [(x, y + r * 1.25), (x, y + r * (hem + .10))], r * .065, SUN); rr(c, x - r * .07, y + r * 1.32, r * .14, r * .26, r * .05); fill_stroke(c, SUN, r * .06)
    rr(c, x - r * .64, y + r * .84, r * 1.28, r * .42, r * .2); fill_stroke(c, mix(COAT, INK, .22), lw * .9)
def drops(c, x, y, r, t, n=5, seed=3):
    """Water running off him."""
    R = random.Random(seed)
    for i in range(n): v = (t * R.uniform(.8, 1.4) + R.random()) % 1; px = x + R.uniform(-1, 1) * r * .95; py = y + r * (.2 + 1.1 * v * v); c.new_path(); c.move_to(px, py - r * .14); c.curve_to(px + r * .10, py, px + r * .06, py + r * .10, px, py + r * .10); c.curve_to(px - r * .06, py + r * .10, px - r * .10, py, px, py - r * .14); c.close_path(); fill_stroke(c, rgb('9FE3F2'), r * .035)
def floater(c, x, y, r, t=0, hands=((-2.05, 1.9), (2.05, 1.9)), bends=(-1, 1), kick=1.0, cold=0.0, puff_=.35, xray=0.0, front=(True, True), feet=None, zip_=1.0, legs=True, head_=True, coldl=None, inside=None, es=(None, None), **face):
    """Him hanging in the water, facing us. x, y: head; hands and feet: from the head, in r. cold: how far his arms (and legs, unless coldl says otherwise) have gone, 0..1; inside(c): drawn on the coat."""
    coldl = cold if coldl is None else coldl
    A = ((x - r * 1.00, y + r * 1.62), (x + r * 1.00, y + r * 1.62)); H_ = [(x + hx * r, y + hy * r) for hx, hy in hands]
    if legs:
        ft = feet or [(k * (.55 + .16 * math.sin(t * 6 + q)), 5.05 + .30 * kick * math.sin(t * 6 + q)) for k, q in ((-1, 0), (1, math.pi))]
        for k, f, q in ((-1, ft[0], 0), (1, ft[1], math.pi)): leg(c, (x + k * r * .48, y + r * 3.45), (x + f[0] * r, y + f[1] * r), r, k, coldl, .25 * k + .3 * kick * math.sin(t * 6 + q))
    for i in (0, 1):
        if not front[i]: arm(c, A[i], H_[i], r, bends[i], cold, e=es[i])
    coat(c, x, y, r, puff_, zip_=zip_, xray=xray, t=t); inside(c) if inside else None
    if head_: face.setdefault('halo', False); head(c, x, y, r, **face)
    for i in (0, 1):
        if front[i]: arm(c, A[i], H_[i], r, bends[i], cold, e=es[i])
def prone(c, x, y, r, t=0, tilt=0.0, kick=1.0, arms=((-2.1, .95), (-1.35, 1.2)), cold=0.0, legs=True, bend=(1, 1), spread=.32, flat=None, part='all', **face):
    """Him flat on his belly, head to the left and turned to us, body running off to the right. x, y: head; tilt: legs down in the water; flat: where the two mittens lie (on the screen); part='front': only arms and head, to lie over the ice."""
    if flat: arms = [((( p[0] - x) * math.cos(tilt) + (p[1] - y) * math.sin(tilt)) / r, (-(p[0] - x) * math.sin(tilt) + (p[1] - y) * math.cos(tilt)) / r) for p in flat]
    c.save(); c.translate(x, y); c.rotate(tilt); a = math.sin(t * 15)
    if legs and part == 'all':
        for i, k in enumerate((-1, 1)): leg(c, (r * 3.35, r * (.55 + .10 * i)), (r * 5.15, r * (.62 + .10 * i + spread * kick * (a if i else -a))), r, -1 if i else 1, cold, -.15 + 1.2)
    A = (r * .75, r * .80); arm(c, (A[0] + r * .3, A[1] - r * .10), (arms[1][0] * r, arms[1][1] * r - r * .16), r, bend[1], cold)
    if part == 'all':
        c.new_path(); c.move_to(r * .35, -r * .30); c.curve_to(r * 1.3, -r * .62, r * 2.7, -r * .42, r * 3.45, -r * .02); c.curve_to(r * 3.85, r * .28, r * 3.80, r * .95, r * 3.40, r * 1.05); c.curve_to(r * 2.4, r * 1.32, r * 1.2, r * 1.30, r * .35, r * 1.10); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, COAT, r * .115)
        for i in range(4): xx = r * (1.15 + .62 * i); c.new_path(); c.move_to(xx, -r * .46 + r * .10 * i); c.curve_to(xx + r * .20, r * .1, xx + r * .20, r * .7, xx - r * .02, r * 1.14); c.set_source_rgba(*INK, .42); c.set_line_width(r * .06); c.stroke()
        oval(c, r * 1.9, -r * .16, r * .9, r * .13, .10); fillc(c, COAT_L, .6)
    arm(c, A, (arms[0][0] * r, arms[0][1] * r), r, bend[0], cold); rr(c, -r * .30 + r * .55, -r * .02, r * .44, r * 1.05, r * .2); fill_stroke(c, mix(COAT, INK, .22), r * .10); c.restore(); face.setdefault('halo', False); head(c, x, y, r, **face)
def topdown(c, x, y, s, rot=0.0, t=0, reach=1.0, stroke_=0.0):
    """Him from straight above: cap, shoulders and arms. s: width of the shoulders; rot: where the brim points (0: right)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .034; w = .05 * math.sin(t * 7) * stroke_
    for k in (-1, 1): a, h = (-.04, k * .36), (.30 + .36 * reach, k * (.30 - .02 * reach) + w * k); e = (.16, k * .50); line(c, [a, e, h], .215, INK); line(c, [a, e, h], .145, COAT); c.arc(h[0] + .05, h[1], .098, 0, 2 * math.pi); fill_stroke(c, EMBER, lw)
    oval(c, -.06, 0, .27, .50); fill_stroke(c, COAT, lw); oval(c, -.12, 0, .16, .40); fillc(c, COAT_D, .45); c.arc(0, 0, .295, 0, 2 * math.pi); fill_stroke(c, mix(MOON, MOON_S, .4), lw)
    c.new_path(); c.move_to(.10, -.25); c.curve_to(.36, -.30, .56, -.20, .56, 0); c.curve_to(.56, .20, .36, .30, .10, .25); c.close_path(); fill_stroke(c, mix(EMBER, INK, .14), lw); c.arc(0, 0, .275, 0, 2 * math.pi); fill_stroke(c, EMBER, lw)
    for i in range(6): a = i * math.pi / 3 + .52; line(c, [(0, 0), (.27 * math.cos(a), .27 * math.sin(a))], .016, mix(EMBER, INK, .32))
    c.arc(0, 0, .042, 0, 2 * math.pi); fill_stroke(c, mix(EMBER, INK, .25), .02); oval(c, -.09, -.12, .08, .045, -.7); fillc(c, (1, 1, 1), .35); c.restore()
def roller(c, x, y, r, phi, wet=1.0, **face):
    """Him rolling over the ice like a log, seen from above, head up the screen. phi: 0 on his back, pi on his belly."""
    cs, sn = math.cos(phi), math.sin(phi); lw = r * .115; hw = r * 1.12
    for k in (-1, 1): xx = x + k * r * .46 * max(.35, abs(cs)); line(c, [(xx, y + r * 3.2), (xx, y + r * 5.0)], r * .74, INK); line(c, [(xx, y + r * 3.2), (xx, y + r * 5.0)], r * .50, PANTS); rr(c, xx - r * .27, y + r * 4.8, r * .54, r * .66, r * .2); fill_stroke(c, EMBER, r * .10)
    def path(): rr(c, x - hw, y + r * .95, hw * 2, r * 2.75, r * .85)
    path(); fill_stroke(c, COAT, lw); c.save(); path(); c.clip()
    for i in range(4): yy = y + r * (1.55 + .58 * i); line(c, [(x - hw, yy), (x + hw, yy)], r * .06, INK, .42)
    oval(c, x + hw * .95, y + r * 2.3, r * .5, r * 1.9); fillc(c, COAT_D, .6)
    if cs > -.15: zx = x - sn * hw; line(c, [(zx, y + r * 1.1), (zx, y + r * 3.9)], r * .15, INK); line(c, [(zx, y + r * 1.1), (zx, y + r * 3.9)], r * .065, SUN)
    c.restore(); path(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    if cs > .05:      # arms folded on his chest
        f = lambda dx: x + (dx * cs - sn * .9) * r
        for k in (-1, 1): P = [(f(k * 1.0), y + r * 1.75), (f(k * .95), y + r * (2.65 + .10 * k)), (f(-k * .42), y + r * (2.30 + .16 * k))]; line(c, P, r * .54, INK); line(c, P, r * .36, COAT_L); c.arc(P[2][0], P[2][1], r * .27, 0, 2 * math.pi); fill_stroke(c, EMBER, r * .09)
    face.setdefault('halo', False)
    if cs > -.12: face['look'] = (-sn * 2.6, .1); head(c, x, y, r, **face)
    else: head(c, x, y, r, face=False, halo=False)

# ---------- water things ----------
def bubble_(c, x, y, r, a=1.0): c.arc(x, y, r, 0, 2 * math.pi); fillc(c, 'BFF3F4', .22 * a); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(.86, 1, 1, .92 * a); c.set_line_width(max(2, r * .20)); c.stroke(); c.arc(x - r * .34, y - r * .36, r * .20, 0, 2 * math.pi); fillc(c, (1, 1, 1), a)
def bubbles(c, x, y, t, n=16, way=-1, tall=700, spread=60, size=15, seed=2, speed=.45, a=1.0, fan=.18, drift=0.0):
    """A stream of bubbles from x, y. way: -1 they rise, 1 they go down the screen."""
    R = random.Random(seed)
    for i in range(n): sp = speed * R.uniform(.7, 1.3); v = (t * sp + R.random()) % 1; q = R.uniform(-1, 1); px = x + drift * v ** .4 + q * (spread * .3 + tall * fan * v) + 16 * math.sin(v * 14 + i) * v ** .5; r = size * R.uniform(.35, 1.0) * (.6 + .6 * v); bubble_(c, px, y + way * tall * v, r, a * clamp((1 - v) * 4) * clamp(v * 12))
def splash(c, x, y, k, s=1.0, seed=4, n=7, col=ICE_L, dur=1.1, wide=1.0):
    """Water thrown up by something falling in: a flaring crown with a drop on every point, and loose drops. k: seconds since; y: the water line, everything stays above it."""
    if k <= 0 or k > dur: return
    R = random.Random(seed); u = k / dur; e = math.sin(math.pi * min(1, u ** .58)); lw = 12 * min(1, .30 + .75 * s) * (.45 + .55 * e); w = s * wide * (120 + 190 * out_cubic(u)); c.save(); c.rectangle(x - 1200, y - 1500, 2400, 1504); c.clip(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for q, W_, m, c1, c2 in ((1.0, w, n, mix(col, rgb('6FC3D8'), .25), rgb('4FA9C0')), (.62, w * 1.02, n - 1 if n > 3 else n, mix(col, (1, 1, 1), .6), rgb('9ADDE8'))):      # far wall, near wall
        hc = s * e * q * 215; P = [(-1 + 2 * i / m) for i in range(m + 1)]; rim = [(x + W_ * v * (1 + .10 * e), y + 8 - hc * (.62 + .38 * (1 - v * v) * (1 if q == 1 else .35)) * R.uniform(.86, 1.06)) for v in P]; tips = []
        c.new_path(); c.move_to(x - W_ * .62, y + 60); c.curve_to(x - W_ * .66, y - hc * .10, rim[0][0] + W_ * .16, rim[0][1] + hc * .30, *rim[0])
        for i in range(m):
            (ax, ay), (bx, by) = rim[i], rim[i + 1]; v = (P[i] + P[i + 1]) / 2; hf = s * e * q * R.uniform(80, 190) * (1 - .35 * abs(v)); tx, ty = (ax + bx) / 2 + v * (hf * .75 + 14 * s), min(ay, by) - hf; th = s * R.uniform(11, 17) * (.5 + .5 * e); tips.append((tx, ty, th)); mx = (ax + bx) / 2
            c.curve_to(ax + (mx - ax) * .8, ay + 10 * s, tx - th * .8 - v * hf * .25, ty + hf * .55, tx - th * .55, ty); c.line_to(tx + th * .55, ty); c.curve_to(tx + th * .8 - v * hf * .25, ty + hf * .55, bx - (bx - mx) * .8, by + 10 * s, bx, by)
        c.curve_to(rim[-1][0] - W_ * .16, rim[-1][1] + hc * .30, x + W_ * .66, y - hc * .10, x + W_ * .62, y + 60); c.close_path(); g = cairo.LinearGradient(0, y - hc * 1.6, 0, y); g.add_color_stop_rgb(0, *c1); g.add_color_stop_rgb(1, *c2); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
        for i, v in enumerate(P[1:-1]): (ax, ay) = rim[i + 1]; line(c, [(ax * .92 + x * .08, ay + hc * .20), (x + (ax - x) * .74, y - hc * .12)], 8 * s, (1, 1, 1), .40)
        for tx, ty, th in tips: c.arc(tx, ty - th * .5, th * 1.35, 0, 2 * math.pi); fill_stroke(c, mix(col, (1, 1, 1), .5), lw * .85); c.arc(tx - th * .4, ty - th * .9, th * .36, 0, 2 * math.pi); fillc(c, (1, 1, 1))
    for i in range(20):
        an = R.uniform(-2.80, -.34); v = R.uniform(720, 1420) * s; px = x + math.cos(an) * v * k; py = y + math.sin(an) * v * k + 1550 * s * k * k; q = R.uniform(9, 25) * s; oval(c, px, py, q * .8, q * 1.15, math.cos(an)); fill_stroke(c, mix(col, (1, 1, 1), .4), lw * .75)
    c.restore()
def ripples(c, x, y, t, r=300, n=3, flat=.26, a=.8, per=1.5, col=rgb('D9FBFA')):
    for i in range(n): v = (t / per + i / n) % 1; c.save(); c.translate(x, y); c.scale(1, flat); c.arc(0, 0, r * (.30 + .85 * v), 0, 2 * math.pi); c.restore(); c.set_source_rgba(*col, a * (1 - v) ** 1.2); c.set_line_width(9 * (1 - v) + 2); c.stroke()
def fish(c, x, y, s, t=0, face=-1, flip=1, look=0.0, mouth=0.0):
    """A small curious perch. face: -1 swims left, 1 right; flip: -1 upside down. s: length."""
    c.save(); c.translate(x, y); c.scale(-face * s, s * flip); c.rotate(.05 * math.sin(t * 3)); lw = .030; w = .10 * math.sin(t * 8); B, S_, F = rgb('FFBE55'), rgb('D8662E'), rgb('FF7A3D'); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.new_path(); c.move_to(.30, 0); c.curve_to(.44, -.06, .56 + w, -.26, .64 + w, -.24); c.curve_to(.60 + w, -.06, .60 + w, .08, .65 + w, .24); c.curve_to(.54 + w, .24, .42, .06, .30, .02); c.close_path(); fill_stroke(c, F, lw)
    c.new_path(); c.move_to(-.16, -.24); c.curve_to(-.06, -.46, .06, -.44, .12, -.40); c.curve_to(.16, -.34, .20, -.26, .24, -.14); c.close_path(); fill_stroke(c, F, lw); c.new_path(); c.move_to(.0, .22); c.curve_to(.04, .38, .14, .40, .20, .36); c.curve_to(.20, .28, .20, .20, .18, .14); c.close_path(); fill_stroke(c, F, lw)
    def body(): c.new_path(); c.move_to(-.50, .04); c.curve_to(-.44, -.20, -.20, -.30, .0, -.27); c.curve_to(.18, -.24, .30, -.10, .40, -.05); c.line_to(.40, .06); c.curve_to(.28, .10, .16, .25, -.04, .27); c.curve_to(-.24, .29, -.44, .22, -.50, .04); c.close_path()
    body(); g = cairo.LinearGradient(0, -.28, 0, .28); g.add_color_stop_rgb(0, *mix(B, S_, .45)); g.add_color_stop_rgb(.45, *B); g.add_color_stop_rgb(1, *rgb('FFF0C4')); c.set_source(g); c.fill(); c.save(); body(); c.clip(); [line(c, [(dx, -.32), (dx + .03, -.02 + .04 * (i % 2))], .062, S_, .9) for i, dx in enumerate((-.08, .05, .18, .30))]; c.restore(); body(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    c.new_path(); c.move_to(-.02, .06); c.curve_to(.08, .02 + w * .4, .18, .06 + w * .6, .20, .16 + w * .5); c.curve_to(.10, .20 + w * .3, .02, .16, -.02, .06); c.close_path(); fill_stroke(c, F, lw * .8); c.arc(-.27, -.055, .098, 0, 2 * math.pi); fill_stroke(c, (1, 1, 1), lw * .8); c.arc(-.285 + .03 * look, -.05, .052, 0, 2 * math.pi); fillc(c, INK); c.arc(-.300 + .03 * look, -.072, .018, 0, 2 * math.pi); fillc(c, (1, 1, 1))
    if mouth > .05: oval(c, -.475, .07, .020 + .02 * mouth, .026 + .03 * mouth); fillc(c, INK)
    else: c.new_path(); c.move_to(-.47, .09); c.curve_to(-.44, .12, -.40, .125, -.36, .11); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*INK); c.set_line_width(lw * .8); c.stroke()
    c.restore()

# ---------- looking up from the deep ----------
def deep(c, t, lx=600, ly=500, k=1.0, low=.35, z=1.0):
    """Far under the ice, looking up: the ice is a ceiling with one bright hole in it and the moon behind. k: how much light; low: the faint second light below (the way he fell in)."""
    key = ('deep', lx, ly)
    if key not in _ice:
        s, q = surface(W + 400, H + 400); q.translate(200, 200); g = cairo.RadialGradient(lx, ly, 20, lx, ly + 160, 1500)
        for p_, col in ((0, '7FE0E2'), (.10, '3FA6B4'), (.26, '17697C'), (.50, '0B3444'), (.78, '051A24'), (1, '020B11')): g.add_color_stop_rgb(p_, *rgb(col))
        q.set_source(g); q.paint(); R = random.Random(4)
        for i in range(26):      # plates of the ceiling, paler near the hole
            an = R.uniform(0, 6.28); r = R.uniform(.24, 1.0); px, py = lx + 900 * r * math.cos(an), ly - 40 + 360 * r * math.sin(an); P = [(px + R.uniform(90, 230) * math.cos(j * 1.05 + R.uniform(-.3, .3)), py + R.uniform(34, 84) * math.sin(j * 1.05)) for j in range(6)]; poly(q, P); fillc(q, ICE_L, .055 * (1 - r) + .012)
        for i in range(120):
            an = R.uniform(0, 6.28); r = R.uniform(.20, 1.0) ** .8; px, py = lx + 900 * r * math.cos(an), ly - 40 + 340 * r * math.sin(an); o = R.uniform(4, 17) * (1.1 - .6 * r); oval(q, px, py, o, o * .45); fillc(q, ICE_L, .30 * (1.05 - r))
        cracks(q, lx, ly, 860, 1.0, 11, 13, .38, 7.0, ICE_L, .42, 150, ink=False); lgrad(q, 0, ly + 60, 0, ly + 420, ((0, '05202B', 0), (1, '05202B', .60))); q.rectangle(-200, ly + 60, W + 400, H); q.fill(); _ice[key] = s
    blit(c, _ice[key], -200, -200)
    if low > .02: soft(c, 640, 1900, 560, 330, rgb('58C4CF'), low); soft(c, 640, 1910, 210, 90, rgb('D8FBFA'), low * .9)
    for i in range(11):      # rays
        a = -.62 + i * .124 + .035 * math.sin(t * .5 + i * 1.9); wd = 40 + 26 * math.sin(i * 2.1); L_ = 1150 + 150 * math.sin(i * 1.3 + t * .3); x0 = lx + (i - 5) * 26; al = k * (.085 + .055 * math.sin(t * .8 + i * 2.4))
        lgrad(c, 0, ly, 0, ly + L_, ((0, 'D6FFFB', al), (1, 'D6FFFB', 0))); poly(c, [(x0 - 14, ly), (x0 + 14, ly), (x0 + math.sin(a) * L_ + wd, ly + L_), (x0 + math.sin(a) * L_ - wd, ly + L_)]); c.fill()
    R = random.Random(9); m = 26; ring = [(1 + R.uniform(-.13, .13), 2 * math.pi * i / m) for i in range(m)]; hole = [(lx + 178 * r * math.cos(a), ly + 84 * r * math.sin(a)) for r, a in ring]     # the hole
    soft(c, lx, ly, 640, 360, rgb('BFFAF6'), .55 * k); poly(c, [(x, y + 10) for x, y in hole]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(ICE_M, W2, .3), 12); poly(c, hole); g = cairo.RadialGradient(lx, ly - 6, 8, lx, ly, 190); g.add_color_stop_rgb(0, *rgb('F4FFFE')); g.add_color_stop_rgb(.40, *rgb('A9ECEF')); g.add_color_stop_rgb(1, *rgb('3E93A8')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*ICE_L); c.set_line_width(9); c.stroke()
    c.save(); poly(c, hole); c.clip(); glow(c, lx, ly - 4, 130, (1, 1, 1), .8 * k); c.save(); c.translate(lx, ly - 4); c.scale(1, .62); c.arc(0, 0, 62, 0, 2 * math.pi); c.restore(); fillc(c, 'FFFFFF', .96); [(oval(c, lx + dx, ly - 4 + dy * .62, q, q * .62), fillc(c, 'C9D6F2')) for dx, dy, q in ((-20, -12, 12), (18, 14, 16), (12, -28, 8))]
    for i in range(4): v = (t * .5 + i / 4) % 1; oval(c, lx, ly, 178 * v, 84 * v); c.set_source_rgba(1, 1, 1, .35 * (1 - v)); c.set_line_width(5); c.stroke()
    c.restore(); specks(c, t, (-40, 420, W + 40, H), 46, .55)

# ---------- at the edge of the hole, eye to eye with him ----------
def hole_view(c, t, body=None, near=None, yh=560, near_y=1120, crack=0.0, far=(108, 972, 800), lit=1.0, sign_=True, crackx=540, tod='night'):
    """Water level: far shore, the hole with black water, him in it (body), and the near edge of the ice with whatever lies on it (near)."""
    blit(c, lake(tod), -210, yh - 790); moon(c, 868, max(380, yh - 230), 58) if tod == 'night' else None
    if sign_: lake_sign(c, 150, yh + 36, 226, t)
    cabin_out(c, 938, yh + 20, 160, t); R = random.Random(7); x0, x1, yf = far; ny = near_y
    P = [(x0 + (x1 - x0) * i / 7 + (R.uniform(-26, 26) if 0 < i < 7 else 0), yf + R.uniform(-20, 20) * (1 if i % 2 else -.6)) for i in range(8)]; RT = [(x1 + 34, yf + 58), (x1 + 76, yf + 92), (x1 + 88, yf + 176), (x1 + 170, yf + 236), (1230, ny + 70)]; LT = [(-150, ny + 70), (x0 - 176, yf + 214), (x0 - 104, yf + 164), (x0 - 92, yf + 88), (x0 - 30, yf + 62)]
    O = P + RT + LT; poly(c, O); lgrad(c, 0, yf, 0, yf + 260, ((0, ICE), (1, ICE_M))); c.fill(); c.save(); poly(c, O); c.clip(); w_ = [(x, y + 46) for x, y in O]; poly(c, w_); lgrad(c, 0, yf + 40, 0, ny + 60, ((0, '0F4656'), (.35, '072A37'), (1, '03141C'))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    ripples(c, 540, near_y - 110, t, 430, 3, .20, .55, 1.7); soft(c, 868, yf + 150, 80, 130, rgb('CFE4FF'), .30); c.restore(); poly(c, O); c.set_source_rgb(*INK); c.set_line_width(14); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    if body: body(c)
    R = random.Random(2); E = [(-60 + i * 1200 / 12, ny + (R.uniform(-16, 16) if i % 2 else R.uniform(-4, 22))) for i in range(13)]; F = [(x, y + 46) for x, y in E]
    poly(c, E + [(W + 80, H + 40), (-80, H + 40)]); lgrad(c, 0, ny - 10, 0, H, ((0, '8FC8DC'), (.16, '3F87A4'), (.5, '1C4E68'), (1, '0D2C3E'))); c.fill()
    poly(c, E + F[::-1]); lgrad(c, 0, ny - 10, 0, ny + 60, ((0, ICE_L), (1, ICE))); c.fill(); line(c, F, 5, (1, 1, 1), .55); line(c, E, 15, INK)
    for i in range(16): v = R.random(); oval(c, R.uniform(0, W), ny + 90 + 640 * v, 4 + 12 * v, 2 + 5 * v); fillc(c, (1, 1, 1), .22)
    if crack > .01: c.save(); poly(c, E + [(W + 80, H + 40), (-80, H + 40)]); c.clip(); cracks(c, crackx, ny + 26, 820, crack, 5, 11, .62, 13); c.restore()
    if near: near(c)
def in_water(c, x, y, r, t, wl, hands=None, bends=(-1, 1), puff_=.3, zip_=1.0, tint=.42, front=(True, True), cold=0.0, shiver=0.0, **face):
    """Head and shoulders above black water. wl: water line on the screen."""
    x += shiver * r * .022 * math.sin(t * 58); y += shiver * r * .012 * math.sin(t * 47 + 1); face.setdefault('halo', False); c.push_group(); coat(c, x, y, r, puff_, zip_=zip_, hem=4.2); g = c.pop_group(); c.save(); c.rectangle(-200, -200, W + 400, wl + 200); c.clip(); c.set_source(g); c.paint(); c.restore(); c.save(); c.rectangle(-200, wl, W + 400, H); c.clip(); m = cairo.LinearGradient(0, wl, 0, wl + r * 1.35); m.add_color_stop_rgba(0, 0, 0, 0, 1 - tint); m.add_color_stop_rgba(1, 0, 0, 0, .04); c.set_source(g); c.mask(m); c.restore()
    for i in range(3): v = (t / 1.6 + i / 3) % 1; c.save(); c.translate(x, wl + 4); c.scale(1, .17); c.arc(0, 0, r * (1.25 + 1.1 * v), 0, 2 * math.pi); c.restore(); c.set_source_rgba(.85, .98, 1, .75 * (1 - v)); c.set_line_width(8 * (1 - v) + 2); c.stroke()
    if y + r * .9 < wl: head(c, x, y, r, **face)
    else: c.push_group(); head(c, x, y, r, **face); g = c.pop_group(); c.save(); c.rectangle(-200, -200, W + 400, wl + 200); c.clip(); c.set_source(g); c.paint(); c.restore(); c.save(); c.rectangle(-200, wl, W + 400, H); c.clip(); m = cairo.LinearGradient(0, wl, 0, wl + r * 1.5); m.add_color_stop_rgba(0, 0, 0, 0, .50); m.add_color_stop_rgba(1, 0, 0, 0, .06); c.set_source(g); c.mask(m); c.restore()
    line(c, [(x - r * 1.34 + i * r * .1675, wl + r * .035 * math.sin(i * 1.3 + t * 6)) for i in range(17)], r * .055, rgb('D9FBFA'), .95)
    if hands: A = ((x - r * 1.0, y + r * 1.7), (x + r * 1.0, y + r * 1.7)); [arm(c, A[i], (x + h[0] * r, y + h[1] * r), r, bends[i], cold) for i, h in enumerate(hands) if h and front[i]]
def cross_(c, x, y, s, k, w=1.0):
    """The red cross stamps down. k: seconds since."""
    if k > 0: q = max(.02, out_back(k / .2, 2)); [line(c, [(x - s * q, y - s * q * m), (x + s * q, y + s * q * m)], wd * s * w, col) for wd, col in ((.62, INK), (.36, rgb('F0283C'))) for m in (1, -1)]
def tick_(c, x, y, s, k):
    if k > 0: q = max(.02, out_back(k / .22, 2)); c.arc(x, y, s * q, 0, 2 * math.pi); fill_stroke(c, rgb('39C46D'), s * .18); line(c, [(x - s * .45 * q, y + s * .04 * q), (x - s * .12 * q, y + s * .38 * q), (x + s * .48 * q, y - s * .36 * q)], s * .26 * q, PAPER)

# ---------- the clock that matters ----------
def mmss(v): v = max(0, int(v)); return f'{v // 60}:{v % 60:02d}'
def ringwatch(c, x, y, r, p, t, label=None, a=1.0):
    """Frosty stopwatch around something. p: 0..1 of the way round."""
    c.save(); c.translate(x, y); rr(c, -34, -r - 118, 68, 60, 14); fill_stroke(c, ICE, 13); rr(c, -58, -r - 142, 116, 44, 18); fill_stroke(c, ICE_L, 13)
    for w, col in ((86, INK), (58, ICE_D)): c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.set_line_width(w); c.stroke()
    c.arc(0, 0, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * max(.002, p)); g = cairo.LinearGradient(0, -r, 0, r); g.add_color_stop_rgb(0, *ICE_L); g.add_color_stop_rgb(1, *rgb('58C8E6')); c.set_source(g); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_line_width(54); c.stroke()
    for i in range(60): q = i * math.pi / 30; line(c, [(math.cos(q) * (r - 24), math.sin(q) * (r - 24)), (math.cos(q) * (r - (2 if i % 5 else -16)), math.sin(q) * (r - (2 if i % 5 else -16)))], 9 if i % 5 == 0 else 4, INK, .8)
    q = -math.pi / 2 + 2 * math.pi * p; c.arc(math.cos(q) * r, math.sin(q) * r, 34, 0, 2 * math.pi); fill_stroke(c, PAPER, 12); c.restore()
    if label: rr(c, x - 128, y + r - 50, 256, 100, 50); fill_stroke(c, INK, 6, ICE_L); text(c, label, x, y + r + 26, 72, PAPER)
def chip(c, sec, t, y=334, a=1.0, done=False, s=1.0):
    """Small countdown under the night clock: how long his arms and legs still work."""
    hot = clamp((150 - sec) / 120); p = .5 + .5 * math.sin(t * lerp(6, 15, hot)); z = s * (1 + .05 * hot * p)
    with Cam(c, z, CX, y): 
        rr(c, CX - 142, y - 45, 284, 90, 45); fill_stroke(c, mix(rgb('10294A'), rgb('8E1626'), hot * (.45 + .4 * p)) if not done else rgb('1E7A4C'), 7, mix(ICE, rgb('FF8A7A'), hot) if not done else rgb('BFF3CF')); x = CX - 88
        for i in range(3): q = i * math.pi / 3; line(c, [(x - 24 * math.cos(q), y - 24 * math.sin(q)), (x + 24 * math.cos(q), y + 24 * math.sin(q))], 7, ICE_L)
        text(c, mmss(sec), CX + 34, y + 23, 66, mix(PAPER, rgb('FFD3C9'), hot * p))

# ---------- inside the cabin ----------
def drying(c, x, y, s, t, kind, drip=1.0, swing=0.0, seed=1):
    """Wet things on the line, dripping. x, y: the clothes pegs."""
    c.save(); c.translate(x, y); c.rotate(.03 * math.sin(t * 1.7 + seed) + swing); c.scale(s, s); lw = .032; c.set_line_join(cairo.LINE_JOIN_ROUND)
    if kind == 'coat':
        for k in (-1, 1): line(c, [(k * .24, .10), (k * .46, .56)], .20, INK); line(c, [(k * .24, .10), (k * .46, .56)], .135, COAT_D); rr(c, k * .47 - .075, .55, .15, .06, .02); fill_stroke(c, PAPER, .022)
        c.new_path(); c.move_to(-.30, .02); c.curve_to(-.36, .30, -.36, .60, -.33, .84); c.curve_to(-.15, .90, .15, .90, .33, .84); c.curve_to(.36, .60, .36, .30, .30, .02); c.curve_to(.15, .08, -.15, .08, -.30, .02); c.close_path(); fill_stroke(c, COAT, lw); [(c.new_path(), c.move_to(-.33, .24 + .18 * i), c.curve_to(-.1, .30 + .18 * i, .1, .30 + .18 * i, .33, .24 + .18 * i), c.set_source_rgba(*INK, .42), c.set_line_width(.018), c.stroke()) for i in range(4)]; line(c, [(0, .08), (0, .86)], .045, INK); line(c, [(0, .08), (0, .86)], .018, SUN)
    else:
        c.new_path(); c.move_to(-.20, .02); c.line_to(.20, .02); c.line_to(.25, .82); c.line_to(.05, .84); c.line_to(0, .30); c.line_to(-.05, .84); c.line_to(-.25, .82); c.close_path(); fill_stroke(c, PANTS, lw)
    for k in (-1, 1): rr(c, k * (.24 if kind == 'coat' else .15) - .025, -.06, .05, .12, .015); fill_stroke(c, rgb('F0D9B8'), .020)
    c.restore()
    if drip > .02:
        R = random.Random(seed + 3)
        for i in range(5): v = (t * R.uniform(.7, 1.1) + R.random()) % 1; px = x + R.uniform(-.3, .3) * s; py = y + s * .88 + 300 * v * v; oval(c, px, py, 6, 10); fill_stroke(c, rgb('9FE3F2'), 4)
def stove(c, x, y, s, t, fire=1.0, kettle=True):
    """Round-bellied iron stove. x, y: floor under the middle; s: width."""
    c.save(); c.translate(x, y); c.scale(s / 1000, s / 1000); lw = 34; IR, IR2 = rgb('3B3F52'), rgb('262A3B'); f = .85 + .15 * noise(t * 1.6); rr(c, -120, -2700, 240, 1700, 20); fill_stroke(c, IR2, lw); line(c, [(-52, -2680), (-52, -1060)], 26, (1, 1, 1), .10); rr(c, -156, -1330, 312, 90, 24); fill_stroke(c, IR, lw)
    for k in (-1, 1): poly(c, [(k * 300, -150), (k * 400, -150), (k * 440, 0), (k * 360, 0)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, IR2, lw)
    c.new_path(); c.move_to(-360, -1010); c.curve_to(-540, -820, -540, -330, -360, -130); c.line_to(360, -130); c.curve_to(540, -330, 540, -820, 360, -1010); c.close_path(); g = cairo.RadialGradient(0, -520, 60, 0, -540, 620); g.add_color_stop_rgb(0, *mix(IR, EMBER, .35 * fire)); g.add_color_stop_rgb(1, *IR2); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke(); rr(c, -430, -1060, 860, 80, 34); fill_stroke(c, IR, lw)
    glow(c, 0, -540, 1300, EMBER, .55 * fire * f); rr(c, -250, -760, 500, 400, 90); fill_stroke(c, mix(rgb('2A0E12'), rgb('FF7A2E'), .55 * fire), lw); c.save(); rr(c, -236, -746, 472, 372, 78); c.clip()
    for i, (dx, h, w, col) in enumerate(((-120, 230, 110, EMBER), (110, 250, 120, EMBER), (0, 310, 150, rgb('FF9A3D')), (-60, 190, 80, SUN), (60, 210, 84, SUN), (0, 150, 60, SUN_L))): hh = h * fire * (.85 + .25 * math.sin(t * (9 + i) + i * 2)); c.new_path(); c.move_to(dx - w, -360); c.curve_to(dx - w, -360 - hh * .5, dx - w * .2, -360 - hh * .6, dx + 20 * math.sin(t * 7 + i), -370 - hh); c.curve_to(dx + w * .3, -360 - hh * .6, dx + w, -360 - hh * .5, dx + w, -360); c.close_path(); fillc(c, col)
    c.restore(); [line(c, [(dx, -752), (dx, -368)], 22, INK) for dx in (-120, 0, 120)]
    if kettle:
        c.save(); c.translate(20, -1060); [puff(c, 210 + 60 * math.sin(v * 6 + i) + 90 * v, -260 - 420 * v, 34 + 70 * v, (1, .95, .9), .34 * (1 - v)) for i in range(5) for v in ((t * .5 + i / 5) % 1,)]; c.new_path(); c.arc(0, -210, 130, math.pi, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(44); c.stroke(); poly(c, [(120, -150), (230, -250), (262, -226), (170, -60)]); fill_stroke(c, rgb('E8485A'), 28); c.new_path(); c.move_to(-170, 0); c.curve_to(-200, -120, -120, -220, 0, -220); c.curve_to(120, -220, 200, -120, 170, 0); c.close_path(); fill_stroke(c, rgb('E8485A'), 32); c.arc(0, -236, 26, 0, 2 * math.pi); fill_stroke(c, INK, 10); c.restore()
    c.restore()
def calendar(c, x, y, s, t=0):
    c.save(); c.translate(x, y); c.rotate(-.03); c.scale(s, s); rr(c, -.5, -.6, 1, 1.24, .05); fill_stroke(c, PAPER, .055); c.save(); rr(c, -.48, -.58, .96, .40, .04); c.clip(); c.rectangle(-.5, -.6, 1, .40); fillc(c, RED); c.restore(); text(c, 'DEC', 0, -.285, .34, PAPER)
    for i in range(5):
        for j in range(4): xx, yy = -.36 + .18 * i, -.04 + .17 * j; n = j * 5 + i; rr(c, xx - .06, yy - .055, .12, .11, .02); fillc(c, rgb('C9D0EE') if n < 17 else (SUN if n == 17 else rgb('E9E2F5')))
        [line(c, [(-.36 + .18 * i - .05, -.04 + .17 * j - .045), (-.36 + .18 * i + .05, -.04 + .17 * j + .045)], .022, RED, .9) for j in range(4) if j * 5 + i < 17]
    c.arc(0, -.62, .035, 0, 2 * math.pi); fill_stroke(c, SUN, .03); c.restore()
def wallclock(c, x, y, r, h, m, t=0):
    """Wall clock with four big numbers, so a reversed one is easy to see."""
    c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, WOODC, r * .14); c.arc(x, y, r * .82, 0, 2 * math.pi); fill_stroke(c, PAPER, r * .07)
    for lab, dx, dy in (('12', 0, -.50), ('3', .56, .02), ('6', 0, .58), ('9', -.56, .02)): text(c, lab, x + dx * r, y + dy * r + r * .10, r * .34, INK)
    for a, L_, w, col in (((h % 12 + m / 60) * math.pi / 6, .40, .11, INK), (m * math.pi / 30, .60, .075, INK), ((t % 60) * math.pi / 30 * 6, .64, .03, RED)): line(c, [(x, y), (x + math.sin(a) * L_ * r, y - math.cos(a) * L_ * r)], w * r, col)
    c.arc(x, y, r * .08, 0, 2 * math.pi); fillc(c, INK)
def hut(c, t, things=True, coat_=1.0, h=9, m=41, fire=1.0):
    """Inside the cabin: log wall, window, calendar and clock on the left, washing line and stove on the right. coat_: 0 nothing on the line yet."""
    if 'hut' not in _ice:
        s, q = surface(W + 200, H + 200); q.translate(100, 100)
        for i in range(-1, 15): y = i * 92 - 6; lgrad(q, 0, y, 0, y + 92, ((0, '7A4738'), (.35, 'A3664A'), (1, '5C342E'))); q.rectangle(-100, y, W + 200, 93); q.fill(); line(q, [(-100, y), (W + 100, y)], 9, INK, .75); R = random.Random(i); [line(q, [(xx, y + R.uniform(24, 70)), (xx + R.uniform(60, 190), y + R.uniform(24, 70))], 4, INK, .20) for xx in (R.uniform(-60, 300), R.uniform(300, 700), R.uniform(700, 1000))]; [(oval(q, xx, y + 46, 15, 9), q.set_source_rgba(*INK, .30), q.set_line_width(5), q.stroke()) for xx in (R.uniform(0, W),)]
        lgrad(q, 0, 1246, 0, H, ((0, '6E4038'), (1, '2C1A28'))); q.rectangle(-100, 1246, W + 200, H); q.fill(); line(q, [(-100, 1246), (W + 100, 1246)], 18, INK); [line(q, [(540 + (i - 5) * 150, 1250), (540 + (i - 5) * 330, H + 60)], 7, INK, .4) for i in range(11)]; _ice['hut'] = s
    blit(c, _ice['hut'], -100, -100); x, y, w, h_ = 60, 640, 250, 270; c.save(); rr(c, x, y, w, h_, 18); c.clip(); c.save(); c.translate(x - 380, y - 420); blit(c, lake('night'), 0, 0); c.restore(); snow(c, t, .3, .7, .9, (0,), .6); c.restore(); rr(c, x, y, w, h_, 18); c.set_source_rgb(*INK); c.set_line_width(40); c.stroke_preserve(); c.set_source_rgb(*rgb('C98A5E')); c.set_line_width(20); c.stroke(); line(c, [(x + w / 2, y), (x + w / 2, y + h_)], 26, INK); line(c, [(x, y + h_ / 2), (x + w, y + h_ / 2)], 26, INK); line(c, [(x + w / 2, y), (x + w / 2, y + h_)], 11, rgb('C98A5E')); line(c, [(x, y + h_ / 2), (x + w, y + h_ / 2)], 11, rgb('C98A5E')); frost(c, x + 6, y + 6, w - 12, h_ - 12, .22)
    if things: calendar(c, 150, 445, 210, t); wallclock(c, 380, 440, 92, h, m, t)
    stove(c, 868, 1262, 330, t, fire); c.new_path(); c.move_to(560, 330); c.curve_to(720, 372, 940, 372, 1120, 322); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke(); c.new_path(); c.move_to(560, 330); c.curve_to(720, 372, 940, 372, 1120, 322); c.set_source_rgb(*rgb('F0D9B8')); c.set_line_width(5); c.stroke()
    if coat_ > .02: drying(c, 700, 362, 250 * coat_, t, 'coat', coat_, .5 * (1 - coat_)); drying(c, 952, 360, 236 * coat_, t, 'pants', coat_, -.5 * (1 - coat_), 2)
    soft(c, 868, 1010, 900, 760, EMBER, .26 * fire); wash(c, (.10, .02, .10), .10)
QUILT = [rgb(q) for q in ('F2705A', 'FFC766', '3FA7A0', 'F7ECD9', '7C6BC9', 'F29BB2')]
def quilt(c, x, y, r, t=0, open_=0.0, k=1.0, floor=None):
    """Patchwork quilt round his shoulders. x, y: head; open_: how far it stands open in front (in r); k: 0..1 wrapping on."""
    b = floor or y + r * 9
    for sd in (-1, 1):
        def path(): c.new_path(); c.move_to(x + sd * r * open_ * .35, y + r * 1.02); c.curve_to(x + sd * r * .8, y + r * .84, x + sd * r * 1.45 * k, y + r * 1.15, x + sd * r * 1.62 * k, y + r * 1.9); c.curve_to(x + sd * r * 1.85 * k, y + r * 3.0, x + sd * r * 1.95 * k, y + r * 4.4, x + sd * r * 2.05 * k, b); c.line_to(x + sd * r * (open_ * .9), b); c.curve_to(x + sd * r * open_ * 1.05, y + r * 3.4, x + sd * r * open_ * 1.0, y + r * 2.0, x + sd * r * open_ * .35, y + r * 1.02); c.close_path()
        path(); fillc(c, QUILT[3]); c.save(); path(); c.clip(); q = r * .66
        for i in range(-4, 5):
            for j in range(int((b - y) / q) + 1): px, py = x + i * q + (q * .25 * math.sin(j * .5)), y + r * .8 + j * q; c.rectangle(px, py, q + 1, q + 1); fillc(c, QUILT[(i * 2 + j * 3 + 12) % 6]); c.rectangle(px + q * .10, py + q * .10, q * .80, q * .80); c.set_source_rgba(1, 1, 1, .60); c.set_line_width(r * .025); c.set_dash([r * .07, r * .06]); c.stroke(); c.set_dash([])
            line(c, [(x + i * q, y), (x + i * q, b)], r * .035, INK, .35)
        for j in range(int((b - y) / q) + 1): line(c, [(x - r * 3, y + r * .8 + j * q), (x + r * 3, y + r * .8 + j * q)], r * .035, INK, .35)
        oval(c, x + sd * r * 1.9, y + r * 3.2, r * .45, r * 3); fillc(c, INK, .20); c.restore(); path(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INK); c.set_line_width(r * .115); c.stroke()
        c.new_path(); c.move_to(x + sd * r * open_ * .35, y + r * 1.06); c.curve_to(x + sd * r * open_ * 1.0, y + r * 2.0, x + sd * r * open_ * 1.05, y + r * 3.4, x + sd * r * (open_ * .9), b); c.set_source_rgb(*INK); c.set_line_width(r * .20); c.stroke_preserve(); c.set_source_rgb(*PAPER); c.set_line_width(r * .09); c.stroke()
def longjohns(c, x, y, r):
    """What he wears under all that."""
    def path(): c.new_path(); c.move_to(x - r * .5, y + r * .95); c.curve_to(x - r * 1.0, y + r * 1.0, x - r * 1.05, y + r * 1.5, x - r * 1.02, y + r * 2.2); c.line_to(x - r * .98, y + r * 9); c.line_to(x + r * .98, y + r * 9); c.line_to(x + r * 1.02, y + r * 2.2); c.curve_to(x + r * 1.05, y + r * 1.5, x + r * 1.0, y + r * 1.0, x + r * .5, y + r * .95); c.close_path()
    path(); fill_stroke(c, rgb('F6EFE4'), r * .115); c.save(); path(); c.clip(); [line(c, [(x - r * 2, y + r * (1.2 + .42 * i)), (x + r * 2, y + r * (1.2 + .42 * i))], r * .17, RED, .92) for i in range(20)]; c.restore(); path(); c.set_source_rgb(*INK); c.set_line_width(r * .115); c.stroke(); [(c.arc(x, y + r * (1.45 + .5 * i), r * .07, 0, 2 * math.pi), fill_stroke(c, PAPER, r * .035)) for i in range(4)]
def hotbottle(c, x, y, s, t=0, heat=1.0):
    """Rubber hot water bottle. x, y: middle; s: height."""
    glow(c, x, y, s * 1.7, rgb('FF8A3D'), .75 * heat); c.save(); c.translate(x, y); c.scale(s, s); lw = .042; rr(c, -.10, -.50, .20, .20, .03); fill_stroke(c, rgb('E0486A'), lw); rr(c, -.14, -.58, .28, .11, .035); fill_stroke(c, rgb('3A3F70'), lw); rr(c, -.32, -.34, .64, .84, .16); fill_stroke(c, mix(rgb('E0486A'), rgb('FF9A5A'), .35 * heat), lw); [line(c, [(dx, -.20), (dx, .36)], .035, rgb('A82E4E'), .8) for dx in (-.19, -.065, .065, .19)]; oval(c, -.20, -.18, .05, .10, .5); fillc(c, (1, 1, 1), .5); c.restore()
def heat(c, x, y, t, a, s=1.0, n=13):
    if a > .02: c.new_path(); [c.line_to(x + 22 * s * math.sin(j * .55 - t * 5), y - j * 12 * s) for j in range(n)]; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, .70, .34, a); c.set_line_width(16 * s); c.stroke()

# ---------- sunrise, and both sides of the ice ----------
def rays(c, x, y, t, a, n=18, col=SUN_L, r1=1900):
    for i in range(n): q = i * 2 * math.pi / n + t * .06; poly(c, [(x, y), (x + r1 * math.cos(q), y + r1 * math.sin(q)), (x + r1 * math.cos(q + .16), y + r1 * math.sin(q + .16))]); fillc(c, col, a)
def sun_(c, x, y, r, t, k=1.0): glow(c, x, y, r * 8, rgb('FFE9A8'), .85 * k); glow(c, x, y, r * 3, (1, .97, .85), .8 * k); c.arc(x, y, r, 0, 2 * math.pi); fillc(c, 'FFF9E2', k)
def shore_at_dawn(c, t, sunk=1.0):
    """Everything above the ice at sunrise, drawn about the hole: x = 0 middle of the hole, y = 0 the ice. Wide enough to be turned round."""
    blit(c, lake('dawn', 2400, 1400, 1000), -1200, -1112); c.save(); c.rectangle(-1200, -1300, 2400, 1186); c.clip(); sun_(c, 262, -470, 74, t, sunk); rays(c, 262, -470, t, .10 * sunk); c.restore(); lake_sign(c, -372, -78, 300, t); cabin_out(c, 408, -92, 196, t, lit=.35, dark=.04)
def two_worlds(c, t, ang, him=None, gap=132, th=62):
    """The real lake above and the other one below, joined at the ice. ang: how the camera is turned; him(c): drawn on the ice of the other world, feet at y = 0."""
    c.save(); c.translate(CX, 960); c.rotate(ang)
    for sd in (1, -1):
        c.save(); c.scale(1, sd); c.rectangle(-1300, -1300, 2600, 1301); c.clip(); shore_at_dawn(c, t); c.restore()
    c.rectangle(-gap, -th / 2 + 6, gap * 2, th - 12); lgrad(c, 0, -th / 2, 0, th / 2, ((0, 'BFF3F0'), (.5, '4FA9B8'), (1, 'BFF3F0'))); c.fill(); R = random.Random(3)
    for sx in (-1, 1):
        E = [(sx * (gap + R.uniform(-9, 12)), -th / 2 + th * i / 4) for i in range(5)]; poly(c, E + [(sx * 1300, th / 2), (sx * 1300, -th / 2)]); lgrad(c, 0, -th / 2, 0, th / 2, ((0, 'FFFFFF'), (.5, 'B9DCEA'), (1, 'FFFFFF'))); c.set_line_join(cairo.LINE_JOIN_ROUND); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke()
        [(oval(c, sx * R.uniform(gap + 30, 1100), R.uniform(-th * .3, th * .3), R.uniform(5, 12), R.uniform(4, 8)), fillc(c, (1, 1, 1), .8)) for _ in range(24)]
    for i in range(3): v = (t * .6 + i / 3) % 1; [line(c, [(-gap * v, k * (th / 2 - 8)), (gap * v, k * (th / 2 - 8))], 5, (1, 1, 1), .6 * (1 - v)) for k in (-1, 1)]
    if him: c.save(); c.scale(1, -1); c.translate(0, -th / 2); him(c); c.restore()
    c.restore()

def stool(c, x, y, w):
    """Three-legged stool. x, y: middle of the seat."""
    for k in (-1, 1): line(c, [(x + k * w * .34, y), (x + k * w * .50, y + w * .95)], w * .17, INK); line(c, [(x + k * w * .34, y), (x + k * w * .50, y + w * .95)], w * .095, WOODC)
    oval(c, x, y, w * .60, w * .17); fill_stroke(c, mix(WOODC, (1, 1, 1), .18), w * .045)
def sitter(c, x, y, r, wet=1.0, knees=1.0, socks=TEAL):
    """Him from the neck down, sitting on a stool and facing us: soaked coat and pants, or striped long johns. x, y: head."""
    stool(c, x, y + r * 3.35, r * 2.5); leg_ = PANTS if wet > .5 else rgb('F6EFE4')
    for k in (-1, 1):
        P = [(x + k * r * .50, y + r * 3.25), (x + k * r * .86, y + r * 3.45), (x + k * r * .72, y + r * 5.0)]; line(c, P, r * .86, INK); line(c, P, r * .62, leg_)
        if wet <= .5: c.save(); c.set_line_cap(cairo.LINE_CAP_BUTT); [line(c, [(x + k * r * (.82 - .03 * i) - r * .29, y + r * (3.75 + .36 * i)), (x + k * r * (.82 - .03 * i) + r * .29, y + r * (3.75 + .36 * i))], r * .15, RED, .92) for i in range(4)]; c.restore()
        rr(c, x + k * r * .72 - r * .36, y + r * 4.86, r * .72, r * .52, r * .22); fill_stroke(c, EMBER if wet > .5 else socks, r * .10)
    if wet > .5: coat(c, x, y, r, .12, hem=3.45)
    else:
        def path(): c.new_path(); c.move_to(x - r * .5, y + r * .95); c.curve_to(x - r * 1.0, y + r * 1.0, x - r * 1.05, y + r * 1.5, x - r * 1.0, y + r * 2.2); c.curve_to(x - r * .98, y + r * 2.9, x - r * 1.02, y + r * 3.2, x - r * .92, y + r * 3.55); c.line_to(x + r * .92, y + r * 3.55); c.curve_to(x + r * 1.02, y + r * 3.2, x + r * .98, y + r * 2.9, x + r * 1.0, y + r * 2.2); c.curve_to(x + r * 1.05, y + r * 1.5, x + r * 1.0, y + r * 1.0, x + r * .5, y + r * .95); c.close_path()
        path(); fill_stroke(c, rgb('F6EFE4'), r * .115); c.save(); path(); c.clip(); [line(c, [(x - r * 2, y + r * (1.2 + .42 * i)), (x + r * 2, y + r * (1.2 + .42 * i))], r * .17, RED, .92) for i in range(7)]; c.restore(); path(); c.set_source_rgb(*INK); c.set_line_width(r * .115); c.stroke(); [(c.arc(x, y + r * (1.45 + .5 * i), r * .07, 0, 2 * math.pi), fill_stroke(c, PAPER, r * .035)) for i in range(4)]
def smear(c, x0, x1, y0, y1, t=0, seed=5, a=.6):
    """Wet track on the ice between x0 and x1."""
    if x1 - x0 < 20: return
    R = random.Random(seed); n = 18; top = [(lerp(x0, x1, i / n), y0 + R.uniform(-26, 26)) for i in range(n + 1)]; bot = [(lerp(x0, x1, i / n), y1 + R.uniform(-30, 30)) for i in range(n + 1)]; poly(c, top + bot[::-1]); lgrad(c, x0, 0, x1, 0, ((0, '2C6E8E', .10 * a), (.20, '2C6E8E', .7 * a), (1, '1E5672', a))); c.set_line_join(cairo.LINE_JOIN_ROUND); c.fill()
    for i in range(26): xx = lerp(x0, x1, R.random()); yy = R.uniform(y0 - 50, y1 + 50); oval(c, xx, yy, R.uniform(7, 24), R.uniform(5, 14)); fillc(c, 'DDF8FB', .75 * a)
    for i in range(5): yy = lerp(y0, y1, (i + .5) / 5); line(c, [(lerp(x0, x1, R.uniform(.1, .4)), yy), (lerp(x0, x1, R.uniform(.6, .95)), yy + R.uniform(-8, 8))], 7, (1, 1, 1), .22 * a)
