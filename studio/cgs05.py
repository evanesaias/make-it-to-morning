"""Crooked Getaway CS05: Jack Sheppard goes back for his blanket. One building cut open from the cell to the roof: up through six doors, all the way down again, and up a second time. Only the blanket is red (and the line of his way).
python3 cgs05.py info | sheet all | sheet 3,4 .2,.6 | render out.mp4 [t0 t1]"""
import sys
from cg_kit import *
G = .07
PLAN = [('hook', 0, .18), ('who', G, .14), ('room', G, .14), ('nail', G, .14), ('doors', G, .20), ('roof', G, .20), ('back', G, .16), ('down', G, .26), ('after', G, .40), ('end', G, .30)]
L, TOTAL = timeline('cgs05', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, who, room, nail, doors, roof, back, down, after, end = [L[k] for k, _, _ in PLAN]
def T_(l, i, k0=None): return l.at(i) - (l.at(k0) if k0 is not None else l.t0) + .06
def pop(t, a, d=.2, k=2): return out_back(ramp(t, a - .05, a + d - .05), k)
STEEL = COAL
# ---------- things ----------
def links(c, pts, w=16, n=None, col=PAPER):
    """A chain along a line."""
    d = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])); n = n or max(2, int(d / (w * 1.5))); P = along(pts, n)
    for i, (a, b) in enumerate(zip(P, P[1:])):
        x, y, q = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, math.atan2(b[1] - a[1], b[0] - a[0]); c.save(); c.translate(x, y); c.rotate(q); c.scale(1, .62 if i % 2 == 0 else .28); c.new_path(); c.arc(0, 0, w, 0, 7); c.restore(); c.set_source_rgb(*INK); c.set_line_width(w * .85); c.stroke_preserve(); c.set_source_rgb(*col); c.set_line_width(w * .42); c.stroke()
def jack(c, x, y, s, irons=True, cape=0, swing=0, flip=False, **k):
    """White shirt, dark waistcoat, hair tied back, irons on his ankles. cape: he carries the blanket on his shoulders."""
    q = s / 1000; k.setdefault('eyes', 'dot'); k.setdefault('mouth', 'flat'); z = -1 if flip else 1
    if cape: ink(c, [(x - 130 * q, y - 740 * q), (x + 130 * q, y - 740 * q), (x + 230 * q + 30 * q * math.sin(swing), y - 240 * q), (x + 90 * q, y - 190 * q + 20 * q * math.sin(swing * 1.3)), (x - 60 * q, y - 230 * q), (x - 230 * q + 30 * q * math.sin(swing), y - 200 * q)], RED, d=(-12 * q, -8 * q), lw=max(3, 7 * q))
    if not k.get('lean') and not k.get('tilt'): ink(c, [(x + math.cos(math.pi + i * math.pi / 8) * 83 * q, y - 850 * q + math.sin(math.pi + i * math.pi / 8) * 92 * q) for i in range(9)], INK, d=None, rim=True, lw=max(3, 8 * q))
    h = person(c, x, y, s, coat=PAPER, legs=COAL, hat=None, hair_='x', belt=False, collar=False, long_=False, flip=flip, **k)
    if not k.get('back'): [ink(c, [(x + e * 24 * q, y - 712 * q), (x + e * 96 * q, y - 712 * q), (x + e * 112 * q, y - 560 * q), (x + e * 96 * q, y - 405 * q), (x + e * 30 * q, y - 390 * q)], INK, smooth=False, d=None, rim=True, lw=max(2.5, 5 * q)) for e in (-1, 1)]
    if cape: ink(c, [(x - 150 * q, y - 735 * q), (x, y - 690 * q), (x + 150 * q, y - 735 * q), (x + 60 * q, y - 640 * q), (x, y - 610 * q), (x - 60 * q, y - 640 * q)], RED, d=None, lw=max(3, 6 * q))
    if irons:
        w = k.get('walk', 0); fx = [x + z * e * (60 * q + w * 90 * q) for e in (-1, 1)]; [slab(c, f - 46 * q, y - 92 * q, f + 46 * q, y - 46 * q, PAPER, d=(-8 * q, -5 * q), lw=max(2.5, 5 * q)) for f in fx]; links(c, [(fx[0], y - 60 * q), (x, y - 6 * q), (fx[1], y - 60 * q)], max(5, 15 * q), 7)
    return h
def stones(c, x0, y0, x1, y1, col=PAPER, sd=3, k=.30, a=.6): bricks(c, x0, y0, x1, y1, col, sd, k, a)
def web(c, x, y, s, kx=1): [line(c, [(x, y), (x + kx * math.cos(a) * s, y + math.sin(a) * s)], 4, PAPER) for a in (.05, .5, 1.0, 1.5)]; [line(c, [(x + kx * math.cos(a) * s * r, y + math.sin(a) * s * r) for a in (.05, .5, 1.0, 1.5)], 3, PAPER) for r in (.35, .62, .9)]
def door5(c, x, y, s, n=None, broken=0, dusty=False, lock=True):
    """A heavy door in a stone arch, seen from the front. x, y: middle of the sill, s: height. broken 0..1: it hangs open."""
    q = s / 1000; c.save(); c.translate(x, y); c.scale(q, q); ink(c, [(-330, 0), (-330, -760), (-240, -960), (0, -1050), (240, -960), (330, -760), (330, 0)], PAPER, smooth=False, d=(-26, -14), lw=12); ink(c, [(-262, 0), (-262, -730), (-190, -890), (0, -965), (190, -890), (262, -730), (262, 0)], INK, smooth=False, d=None, rim=False, lw=10)
    c.save(); c.translate(-262, 0); c.transform(cairo.Matrix(1 - .62 * broken, -.16 * broken, 0, 1, 0, 0)); c.translate(262, 0); wood = [(-262, 0), (-262, -730), (-190, -890), (0, -965), (190, -890), (262, -730), (262, 0)]; ink(c, wood, COAL, smooth=False, d=(-18, -10), lw=10); [line(c, [(a, -b), (a, 0)], 7, PAPER, a=.8) for a, b in ((-130, 900), (0, 955), (130, 900))]; [slab(c, -258, -b - 32, 200, -b + 32, PAPER, d=(0, -8), lw=8) or [dot(c, a, -b, 11, INK) for a in (-220, -120, -20, 80, 160)] for b in (720, 210)]
    if lock:
        if broken < .5: slab(c, 90, -530, 236, -380, PAPER, d=(-12, -10), lw=9); dot(c, 163, -470, 17, INK); flat(c, [(153, -470), (173, -470), (182, -412), (144, -412)], INK)
        else: line(c, [(120, -500), (160, -440), (130, -400), (190, -360)], 16, PAPER)
    c.restore()
    if dusty: web(c, -262, -730, 250); web(c, 262, -730, 200, -1)
    if n: disc(c, 0, -1010, 105, RED, d=None, lw=10); put(c, str(n), 0, -950, 160, PAPER, font='Anton')
    c.restore()
def clockface(c, x, y, r, h, m=0.0, col=PAPER):
    disc(c, x, y, r * 1.16, COAL, n=24, d=(-r * .06, -r * .06), lw=9); disc(c, x, y, r, col, n=24, d=None, lw=9)
    for i in range(12): a = math.pi / 6 * i; line(c, [(x + math.sin(a) * r * .80, y - math.cos(a) * r * .80), (x + math.sin(a) * r * .92, y - math.cos(a) * r * .92)], r * (.075 if i % 3 == 0 else .04), INK)
    a = math.pi / 6 * (h + m); b = 2 * math.pi * m; line(c, [(x, y), (x + math.sin(b) * r * .74, y - math.cos(b) * r * .74)], r * .06, INK); line(c, [(x, y), (x + math.sin(a) * r * .5, y - math.cos(a) * r * .5)], r * .11, RED); dot(c, x, y, r * .09, INK)
def steeple(c, x, y, s, h, m=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); slab(c, -170, -760, 170, 700, COAL, d=(-20, -10), lw=10); [ink(c, [(k - 26, -760), (k, -960), (k + 26, -760)], COAL, smooth=False, d=(-6, 0), lw=8) for k in (-144, 144, -48, 48)]; clockface(c, 0, -470, 150, h, m); [slab(c, k - 30, -230, k + 30, -40, INK, d=None, rim=True, lw=7) for k in (-70, 70)]; c.restore()
def blanket(c, x, y, w, h, rot=0, sway=0):
    c.save(); c.translate(x, y); c.rotate(rot); n = 6; Lf = [(-w / 2 + sway * math.sin(i * 1.1) * 8, h * i / n) for i in range(n + 1)]; R = [(w / 2 + sway * math.sin(i * 1.1 + .5) * 8, h * i / n) for i in range(n + 1)]; ink(c, Lf + R[::-1], RED, smooth=False, d=(-10, -6), lw=8); [line(c, [(-w / 2 + 8, h * v), (w / 2 - 8, h * v)], 9, INK) for v in (.08, .92)]; [line(c, [(a, h * .12), (a + sway * 5, h * .88)], 4, INK, a=.5) for a in (-w * .2, w * .16)]; c.restore()
def folded(c, x, y, s):
    """The blanket, folded three times: round on the left where it is folded, loose ends with a fringe on the right."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(3):
        y1, y0, r = -56 * i, -56 * i - 54, 5 * i; [line(c, [(226 - r, yy), (262 - r, yy + 3)], 7, INK) or line(c, [(226 - r, yy), (260 - r, yy + 3)], 4, RED) for yy in range(y0 + 10, y1 - 4, 11)]
        ink(c, [(-200 + r, y1), (-228 + r, y1 - 10), (-240 + r, y1 - 27), (-228 + r, y0 + 10), (-200 + r, y0), (230 - r, y0), (230 - r, y1)], RED, smooth=False, d=(-10, -8), lw=8); [slab(c, a, y0 + 5, a + 26, y1 - 5, PAPER, d=None, lw=1, line=RED) for a in (-150, 150)]
    c.restore()
def ironbar(c, x, y, l, rot=0, w=30): c.save(); c.translate(x, y); c.rotate(rot); slab(c, -l / 2, -w / 2, l / 2, w / 2, PAPER, d=(0, -8), lw=7); c.restore()
# ---------- the building, cut open ----------
FY = [0, -1000, -1900, -2800, -3850, -4750]                     # the floors; the last one is the roof
WAY = [(400, 0), (840, 0), (840, -1000), (210, -1000), (210, -1900), (870, -1900), (870, -2800), (210, -2800), (210, -3850), (870, -3850), (870, -4750), (560, -4750)]
DOOR = {1: (520, 1), 2: (540, 2), 3: (690, 3), 4: (390, 3), 5: (400, 4), 6: (690, 4)}
_d = [0]; [_d.append(_d[-1] + math.hypot(b[0] - a[0], b[1] - a[1])) for a, b in zip(WAY, WAY[1:])]
def spot(p):
    """Where he is when he has done p of the way, and whether he climbs there."""
    at = _d[-1] * clamp(p); i = max(j for j in range(len(WAY) - 1) if _d[j] <= at + 1e-6); k = (at - _d[i]) / (_d[i + 1] - _d[i]); a, b = WAY[i], WAY[i + 1]; return lerp(a[0], b[0], k), lerp(a[1], b[1], k), abs(b[1] - a[1]) > 5, b[0] - a[0]
def when(n): x, f = DOOR[n]; return next((_d[i] + abs(x - WAY[i][0])) / _d[-1] for i in range(len(WAY) - 1) if WAY[i][1] == WAY[i + 1][1] == FY[f])
def tower(c, t, cam, z, p, open_=6, cape=0, trail=True, who_=True, cx=540, bed=True, s=430, numbers=True):
    """cam: the height in the building that lies in the middle of the picture, z: zoom, p: how far he has come."""
    c.save(); c.translate(540, 760); c.scale(z, z); c.translate(-cx, -cam); top, bot = cam - 800 / z, cam + 1250 / z; see = lambda a, b: a < bot and b > top
    if see(FY[5] - 1400, FY[5]): moon(c, 230, FY[5] - 760, 100)
    slab(c, -30, FY[5], 1110, 700, COAL, d=(-26, 0), lw=14)
    if top < FY[5] + 40: [slab(c, x, FY[5] - 110, x + 110, FY[5] + 20, COAL, d=(-10, -10), lw=10) for x in (-30, 170, 370, 890, 1000) if x != 890]
    for f in range(5):
        y0, y1 = FY[f + 1] + 60, FY[f]
        if not see(y0, y1): continue
        rect(c, 60, y0, 1020, y1, INK); c.save(); c.rectangle(60, y0, 960, y1 - y0); c.clip(); stones(c, 60, y0 + 20, 1020, y1, sd=f + 3, k=.13, a=.45)
        if f == 3: [ink(c, [(x - 60, y0 + 460), (x - 60, y0 + 190), (x, y0 + 90), (x + 60, y0 + 190), (x + 60, y0 + 460)], PAPER, smooth=False, d=(-10, -8), lw=9) or line(c, [(x, y0 + 100), (x, y0 + 460)], 8, INK) or line(c, [(x - 60, y0 + 280), (x + 60, y0 + 280)], 8, INK) for x in (540, 150, 930)]
        c.restore(); c.rectangle(60, y0, 960, y1 - y0); c.set_source_rgb(*PAPER); c.set_line_width(9); c.stroke()
    for f, x in ((1, 840), (2, 210), (3, 870), (4, 210), (5, 870)):                                    # the ways up: a hole and what one climbs on
        if not see(FY[f] - 100, FY[f - 1]): continue
        r = random.Random(f); ink(c, [(x - 115 + r.uniform(-14, 14), FY[f] - 4), (x + 115, FY[f] - 4), (x + 100 + r.uniform(-14, 14), FY[f] + 68), (x - 105, FY[f] + 68)], INK, smooth=False, d=None, rim=False, lw=4)
        if f == 1: slab(c, x - 150, FY[1] + 60, x - 104, 0, PAPER, d=(-10, 0), lw=8); slab(c, x + 104, FY[1] + 60, x + 150, 0, PAPER, d=(-10, 0), lw=8); [disc(c, x + a, -14 - b, 30, PAPER, 22, 7, lw=6) for a, b in ((-60, 0), (10, 4), (70, 0), (-20, 36))]
        else: [slab(c, x - 100, yy, x + 100, yy + 20, PAPER, d=(0, -6), lw=6) for yy in range(int(FY[f]) + 100, int(FY[f - 1]) - 40, 110)]
    for n, (x, f) in DOOR.items():
        if see(FY[f] - 700, FY[f]):
            done = n <= open_ or p > when(n) - .012; door5(c, x, FY[f] - 4, 560 if f != 3 else 540, n if numbers else None, 1 if done else 0, dusty=n == 1 and not done)
            if n == 2 and done: ink(c, [(x + 190, FY[f] - 330), (x + 250, FY[f] - 350), (x + 270, FY[f] - 270), (x + 205, FY[f] - 250)], INK, d=None, rim=True, lw=8)
    if bed and see(-200, 0): folded(c, 205, 0, .54)
    if see(-200, 60): slab(c, 600, -26, 690, 0, PAPER, lw=7); ring(c, 645, -40, 26, 12, PAPER)
    if trail: trace(c, WAY, p, 16, head=False)
    if who_:
        x, y, up, dx = spot(p); w = math.sin(t * 17)
        if up: jack(c, x, y, s, cape=cape, swing=t * 9, back=True, armL=(150 + 20 * w, 10), armR=(150 - 20 * w, 10))
        else: jack(c, x, y, s, cape=cape, swing=t * 9, walk=.6 * w, look=.8 if dx >= 0 else -.8, armL=(20 + 14 * w, 30), armR=(20 - 14 * w, 30))
    if open_ == 0 and p == 0: links(c, [(645, -44), (560, -8), (450, -20)], 13)
    c.restore()
# ---------- the shots ----------
def s_out(c, t, u, d):
    """A prison door in pieces, and he comes out of it."""
    rect(c, 0, 0, W, H, INK); stones(c, 0, 40, W, 1500, k=.35, a=.8); door5(c, 540, 1400, 1330, broken=1); k = out_cubic(ramp(t, 0, .9)); r = random.Random(2); jack(c, 560, lerp(1430, 1560, k), lerp(900, 1230, k), look=.3, mouth='smile', walk=.5 * math.sin(t * 9), armL=(50, 40), armR=(50, 40)); [box(c, 540 + math.cos(a) * 520 * (.4 + k), 760 + math.sin(a) * 620 * (.4 + k), 150, 30, PAPER, a * 2 + t, lw=6) for a in (.4, 2.4, 3.4, 5.3, 5.9, 1.9)]; rect(c, 0, 1640, W, H, COAL)
def s_in(c, t, u, d):
    """The same door, and he goes in again, on tiptoe."""
    rect(c, 0, 0, W, H, INK); stones(c, 0, 40, W, 1500, k=.35, a=.8); door5(c, 540, 1400, 1330, broken=1); k = ease(u); c.save(); c.rectangle(0, 0, W, 1400 + 400 * (1 - k)); c.clip(); jack(c, 560, lerp(1600, 1395, k), lerp(1120, 700, k), back=True, walk=.5 * math.sin(t * 12), armL=(34, 70), armR=(34, 70)); c.restore(); q = pop(t, T_(hook, 9, 6)); c.save(); c.translate(540, 250); c.scale(max(.01, q), max(.01, q)); ink(c, [(-270, -72), (90, -72), (90, -140), (270, 0), (90, 140), (90, 72), (-270, 72)], RED, smooth=False, d=None, lw=10); put(c, 'BACK IN', -70, 38, 104, PAPER, font='Anton'); c.restore()
def s_blanket(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); rays(c, 540, 760, 18, 0, 1700, INK, k=.26, turn=t * .1); k = out_cubic(ramp(t, 0, .25)); jack(c, 540, 1980, 1500, look=.1, mouth='smile', eyes='shut', armL=(16, -112), armR=(16, -112), irons=False); folded(c, 540, lerp(1700, 1310, k), 1.75); [finger(c, [(540 + s * (400 - 0 * i), 1090 + 52 * i), (540 + s * 300, 1086 + 52 * i)], 42) for s in (-1, 1) for i in range(4)]
def s_london(c, t, u, d):
    rect(c, 0, 0, W, H, INK); moon(c, 800, 330, 130); c.save(); c.translate(540, 950); ink(c, [(-150, 0), (-150, -170), (-120, -290), (0, -380), (120, -290), (150, -170), (150, 0)], COAL, d=(-16, -10), lw=9); slab(c, -26, -480, 26, -370, COAL, lw=8); line(c, [(0, -560), (0, -480)], 9, PAPER); line(c, [(-26, -530), (26, -530)], 9, PAPER); [slab(c, x - 14, -140, x + 14, 0, PAPER, d=None, lw=5) for x in (-120, -60, 0, 60, 120)]; c.restore(); roofs(c, 1120 - 30 * u, 6, lit_=.3, h=(90, 200)); roofs(c, 1420 - 60 * u, 9, lit_=.4, h=(120, 260)); label(c, 'LONDON, 1724', 420, 230, 92, rot=-.03, k=1) if False else label(c, 'LONDON, 1724', 420, 230, 92, rot=-.03)
def s_rob(c, t, u, d):
    """One hand mends the door, the other one takes the candlestick."""
    rect(c, 0, 0, W, H, PAPER); [line(c, [(x, 0), (x, 1330)], 5, INK, a=.25) for x in range(60, W, 120)]; rect(c, 0, 1330, W, H, INK); slab(c, 80, 260, 470, 1330, COAL, d=(-18, -12), lw=12, rim=False); [slab(c, 130, a, 420, b, INK, d=None, rim=True, lw=6) for a, b in ((330, 720), (800, 1250))]; w = abs(math.sin(t * 8)); k = ease(ramp(t, .5, 1.5))
    slab(c, 760, 860, 1060, 900, PAPER, d=(0, -8), lw=9); slab(c, 800, 900, 830, 1330, PAPER, d=(-8, 0), lw=8); slab(c, 990, 900, 1020, 1330, PAPER, d=(-8, 0), lw=8)
    h = jack(c, 610, 1500, 1060, irons=False, look=-.7, mouth='smile' if k > .5 else 'flat', armL=(96 + 20 * w, 20), armR=(lerp(60, 20, k), lerp(36, 100, k)))
    x, y = h[0]; c.save(); c.translate(x, y); c.rotate(-.9 + .5 * w); line(c, [(0, 50), (0, -140)], 30, INK); line(c, [(0, 50), (0, -140)], 16, PAPER); slab(c, -80, -190, 60, -130, COAL, d=(-8, -6), lw=8, rim=True); c.restore(); x, y = (h[1] if k > .02 else (900, 850)); c.save(); c.translate(x, y); c.rotate(.2 * k); ink(c, [(-60, 40), (60, 40), (30, 10), (16, -140), (46, -170), (-46, -170), (-16, -140), (-30, 10)], GOLD, smooth=False, d=(-10, -6), lw=8); slab(c, -18, -260, 18, -168, PAPER, d=(-6, 0), lw=7); c.restore()
def s_sentence(c, t, u, d):
    """Quiet: a judge in a big wig, and a sheet with a black seal."""
    rect(c, 0, 0, W, H, INK); pool(c, 540, 560, 800, core=.1, top=.6); person(c, 540, 1500, 1100, coat=RED, legs=RED, hat=None, belt=False, collar=False, eyes='slit', mouth='frown', armL=(20, -80), armR=(20, -80)); [disc(c, 540 + s * (112 + 12 * (i % 2)), 520 + 72 * i, 58, PAPER, d=(-10, -8), lw=7) for s in (-1, 1) for i in range(5)]; ink(c, [(420, 540), (430, 430), (540, 380), (650, 430), (660, 540), (600, 480), (480, 480)], PAPER, d=(-12, -10), lw=8); slab(c, -20, 1130, W + 20, 1500, COAL, d=(0, -14), lw=11); c.save(); c.translate(540, 1210); c.rotate(-.02); sheet(c, 0, 0, 520, 250); put(c, 'OLD BAILEY', 0, -50, 74, INK); typed_lines(c, -210, -20, 420, 3, 34, 8); disc(c, 190, 80, 48, INK, d=None); c.restore()
def s_three(c, t, u, d):
    rect(c, 0, 0, W, H, RED); halftone(c, 'fx', lambda X, Y: .5 * np.clip((Y - 500) / 1300, 0, 1), INK)
    for i, x in enumerate((200, 540, 880)):
        k = pop(t, .10 + .30 * i, .22); y = lerp(-300, 1230, clamp(k)); slab(c, x - 150, y - 820, x + 150, y, COAL, d=(-14, -12), lw=10); [line(c, [(x + a, y - 800), (x + a, y - 20)], 26, INK) or line(c, [(x + a, y - 800), (x + a, y - 20)], 14, PAPER) for a in (-100, -34, 34, 100)]; r = random.Random(i); ink(c, [(x + math.cos(a * .7) * r.uniform(80, 118), y - 370 + math.sin(a * .7) * r.uniform(130, 190)) for a in range(9)], INK, smooth=False, d=None, rim=True, lw=9); big(c, str(i + 1), x, y - 300, 190, PAPER, drop=RED)
def s_castle(c, t, u, d):
    """The strongest room, from the front."""
    tower(c, t, lerp(-560, -430, ease(u)), lerp(.80, 1.12, ease(u)), 0, open_=0, trail=False, numbers=False); links(c, [(540 + (300 - 540) * lerp(.8, 1.12, ease(u)), 1), (540, 1)], 1, 2) if False else None; label(c, 'THE CASTLE', 540, 230, 104, RED, rot=-.02) if t > T_(room, 4) else None
def s_irons(c, t, u, d):
    """Three things, one word each."""
    rect(c, 0, 0, W, H, INK); a = [T_(room, i, 8) for i in (8, 9, 13)]; Y = (80, 520, 960)
    for i in range(3):
        k = out_cubic(ramp(t, a[i] - .08, a[i] + .10))
        if k <= 0: continue
        c.save(); c.translate((1 - k) * W * (1 if i % 2 else -1), 0); slab(c, 60, Y[i], 1020, Y[i] + 400, (RED, PAPER, RED)[i], d=None, lw=9, rim=True); y = Y[i] + 200
        if i == 0: [ring(c, 540 + s * 190, y, 105, 60, INK) or ring(c, 540 + s * 190, y, 105, 40, PAPER) for s in (-1, 1)]; links(c, [(470, y), (610, y)], 26, 3)
        if i == 1: [slab(c, 540 + s * 270 - 100, y - 200, 540 + s * 270 + 100, y + 150, COAL, d=(-12, 0), lw=8) or slab(c, 540 + s * 270 - 130, y - 10, 540 + s * 270 + 130, y + 80, PAPER, d=(-10, -8), lw=10) for s in (-1, 1)]; links(c, [(400, y + 40), (540, y + 130), (680, y + 40)], 28, 7, RED)
        if i == 2: slab(c, 60, y + 110, 1020, y + 200, COAL, d=(0, -10), lw=8); ring(c, 540, y + 100, 84, 60, INK); ring(c, 540, y + 100, 84, 38, PAPER); slab(c, 430, y + 96, 650, y + 200, COAL, d=(0, -10), lw=8, rim=True); links(c, [(540, y + 20), (620, y - 60), (1010, y - 130)], 32)
        c.restore()
def s_nail(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 560, 1010, 620, core=.12, top=.9, squash=.6); [line(c, [(0, y), (W, y)], 5, PAPER, a=.5) for y in (820, 960, 1130, 1330)]; k = ease(ramp(t, T_(nail, 3), T_(nail, 6) + .3)); g = lerp(0, -160, k); c.save(); c.translate(560, 1060 + g); c.rotate(-.25 - .5 * k); c.scale(1.5, 1.7); ink(c, [(-150, -18), (150, -6), (190, 0), (150, 8), (-150, 18)], RED, smooth=False, d=(0, -7), lw=7); slab(c, -180, -44, -146, 44, RED, d=(-6, -6), lw=7); c.restore(); hand(c, 590, lerp(1500, 1090 + g, ease(ramp(t, .05, T_(nail, 3)))), 1.1, rot=-.15, pose='pinch', sleeve=PAPER, cuff=PAPER); [line(c, [(560 + math.cos(a) * 240, 1000 + g + math.sin(a) * 200), (560 + math.cos(a) * 320, 1000 + g + math.sin(a) * 280)], 12, RED) for a in (-2.6, -2.1, -1.57, -1.0, -.5)] if t > T_(nail, 3) else None; big(c, 'A NAIL', 540, 420, 230, k=pop(t, T_(nail, 3)), rot=-.04)
def s_chainoff(c, t, u, d):
    rect(c, 0, 0, W, H, RED); rays(c, 540, 700, 18, 0, 1700, INK, k=.3, turn=.1); k = out_cubic(ramp(t, .10, .5)); links(c, [(-40, 420 + 900 * k * k), (240, 560 + 800 * k), (470, 640 + 650 * k)], 50, 7); links(c, [(1120, 420 + 900 * k * k), (840, 560 + 800 * k), (610, 640 + 650 * k)], 50, 7); c.save(); c.translate(540, 700 + 420 * k * k); c.rotate(.5 * k); c.new_path(); c.arc(0, -110, 92, math.pi, 0); c.set_source_rgb(*INK); c.set_line_width(66); c.stroke(); c.new_path(); c.save(); c.translate(-92, -110); c.rotate(-.7 * k); c.translate(92, 0); c.arc(0, 0, 92, math.pi, 0); c.restore(); c.set_source_rgb(*PAPER); c.set_line_width(44); c.stroke(); slab(c, -160, -100, 160, 170, PAPER, d=(-18, -14), lw=12); dot(c, 0, 20, 34, INK); flat(c, [(-18, 20), (18, 20), (32, 110), (-32, 110)], INK); c.restore()
def s_chimney(c, t, u, d):
    """The chimney cut open. The bar is in the way until it is the best thing he has."""
    rect(c, 0, 0, W, H, COAL); stones(c, 0, 20, W, H, k=.5, a=.7, sd=8); rect(c, 290, 0, 790, H, INK); [line(c, [(x, 0), (x, H)], 11, PAPER) for x in (290, 790)]; fall(c, 200, 1500, top=.25); k = ease(ramp(t, T_(nail, 17, 11) - .1, T_(nail, 21, 11) + .1)); y = lerp(1570, 1490, ramp(t, 0, .5)) + 150 * k; w = math.sin(t * 9)
    jack(c, 540, y, 1040, back=False, look=0, eyes='wide' if k < .3 else 'dot', mouth='flat' if k < .6 else 'smile', armL=(164, 4), armR=(164, 4)); by = y - 1050; ironbar(c, 540, by, lerp(560, 430, k), rot=(.03 * w if t > .9 and k < .1 else 0) + .06 * math.sin(t * 5) * k, w=46); (label(c, 'IN THE WAY', 540, 230, 84, rot=-.03) if k < .3 else label(c, 'VERY USEFUL', 540, 230, 84, RED, rot=.03)) if t > .35 else None
def s_start(c, t, u, d):
    """He stands before the first of them."""
    rect(c, 0, 0, W, H, INK); stones(c, 0, 40, W, 1330, k=.3, a=.6); [door5(c, 540 + (1 - q) * 0, 1330 - 120 * (1 - q), 1130 * q, None, 0) for q in (1.0,)]; h = jack(c, 250, 1600, 900, back=True, armR=(60, 60), armL=(10, 10)); ironbar(c, h[1][0] + 10, h[1][1] - 60, 420, -1.2, 34); disc(c, h[1][0], h[1][1], 32, lw=6); rect(c, 0, 1640, W, H, COAL)
def s_seven(c, t, u, d):
    rect(c, 0, 0, W, H, INK); stones(c, 0, 40, W, 1330, k=.3, a=.6); k = 1 if t > T_(doors, 10) - .05 else 0; door5(c, 540, 1400, 1130, None, k, dusty=not k); [web(c, a, b, 260, kx) for a, b, kx in ((40, 60, 1), (1040, 60, -1))]; r = random.Random(4)
    if not k: label(c, '7 YEARS', 540, 790, 150, rot=-.04)
    else: q = t - T_(doors, 10); [disc(c, 540 + math.cos(i) * (200 + 700 * q), 900 + math.sin(i * 1.9) * (200 + 500 * q), r.uniform(20, 52) * (1 - .5 * min(1, q)), PAPER, 8, lw=5) for i in range(16)]; big(c, '7 MINUTES', 540, 860, 220, k=pop(t, T_(doors, 10)), rot=-.04)
def s_wall(c, t, u, d):
    """From the far side: a hand comes through the wall and helps itself."""
    rect(c, 0, 0, W, H, INK); stones(c, 0, 40, W, 1330, k=.45, a=.8, sd=5); door5(c, 390, 1400, 1080, None, 0, lock=False); k = ramp(t, T_(doors, 20, 12), T_(doors, 24, 12)); r = random.Random(7); bx = lerp(0, 200, ease(ramp(t, T_(doors, 24, 12) - .1, T_(doors, 24, 12) + .35))); slab(c, 430, 830, 640, 960, PAPER, d=(0, -10), lw=9); slab(c, 450 - bx, 868, 800 - bx, 922, RED, d=(0, -10), lw=9); slab(c, 740, 830, 800, 960, PAPER, d=(0, -10), lw=9)
    if k > 0:
        n = 11; R = 160 * out_back(min(1, k * 1.6)); ink(c, [(890 + math.cos(i * 2 * math.pi / n) * R * r.uniform(.8, 1.2), 890 + math.sin(i * 2 * math.pi / n) * R * r.uniform(.8, 1.2)) for i in range(n)], INK, smooth=False, d=None, rim=True, lw=12); q = t - T_(doors, 20, 12); [box(c, 890 + math.cos(i * 1.3) * 480 * q, 890 + math.sin(i * 1.3) * 300 * q + 700 * q * q, 70, 46, PAPER, i + 3 * q, lw=6) for i in range(9)]
        a = ease(ramp(k, .45, .8)); X = lerp(890, 800 - bx * .55, a); line(c, [(930, 900), (X, 895)], 96, INK) if a > 0 else None; (line(c, [(930, 900), (X + 40, 895)], 80, PAPER), [finger(c, [(X + 10, 860 + 26 * i), (X - 62, 866 + 22 * i)], 24) for i in range(4)]) if a > 0 else None
def s_half(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); [line(c, [(540 + math.cos(a) * 300, 700 + math.sin(a) * 300), (540 + math.cos(a) * 1500, 700 + math.sin(a) * 1500)], 6, INK, a=.3) for a in [i * math.pi / 12 for i in range(24)]]; rect(c, 0, 1400, W, H, INK); w = math.sin(t * 12); door5(c, 720, 1400, 1080, None, 0); h = jack(c, 330, 1580, 960, look=.9, mouth='frown', lean=.18 + .03 * w, armL=(-70, -20), armR=(76, 14 + 6 * w)); ironbar(c, h[1][0] + 90, h[1][1] - 70 + 8 * w, 480, -.62 + .05 * w, 38); disc(c, h[1][0], h[1][1], 34, lw=6)
    disc(c, 240, 330, 176, COAL, n=24, d=(-10, -10), lw=9); disc(c, 240, 330, 150, PAPER, n=24, d=None, lw=9); m = clamp(u * 1.3); flat(c, [(240, 330)] + [(240 + math.sin(math.pi * m * i / 20) * 128, 330 - math.cos(math.pi * m * i / 20) * 128) for i in range(21)], RED); line(c, [(240, 330), (240 + math.sin(math.pi * m) * 128, 330 - math.cos(math.pi * m) * 128)], 12, INK); dot(c, 240, 330, 14, INK)
def s_six(c, t, u, d):
    """Up the whole building."""
    p = lerp(when(1), .97, ease(u)); y = spot(p)[1]; tower(c, t, min(-700, y - 330), .70, p, open_=0)
def s_roof(c, t, u, d):
    rect(c, 0, 0, W, H, INK); moon(c, 850, 300, 110); steeple(c, 250, 960, 1.05, 8); roofs(c, 1230, 5, lit_=.3, h=(60, 130)); slab(c, -20, 1330, W + 20, H + 40, COAL, d=(0, -18), lw=12); [slab(c, x, 1220, x + 150, 1345, COAL, d=(-12, -12), lw=10) for x in (-40, 220, 930)]; k = ease(ramp(t, T_(roof, 2) - .2, T_(roof, 5))); jack(c, 660, lerp(1900, 1400, k), 760, look=-.3, mouth='smile' if k > .8 else 'flat', armL=(150 * k + 10, 10), armR=(150 * k + 10, 10)); (big(c, 'BONG', 640, 520, 170, k=pop(t, .12), rot=.05) if t < T_(roof, 2) + .1 else None)
def s_nobody(c, t, u, d):
    """Two keepers, two jugs, no idea."""
    rect(c, 0, 0, W, H, INK); pool(c, 540, 700, 760, core=.15, top=.85); [person(c, x, 1480, 1000, coat=COAL, legs=COAL, hat='top' if 0 else 'fedora', band=PAPER, belt=False, buttons=True, shadow=False, eyes='shut' if x < 500 else 'dot', mouth='o' if x < 500 else 'flat', look=.4 if x < 500 else -.4, lean=.1 if x < 500 else -.03, armL=(16, -70), armR=(16, -70)) for x in (270, 810)]; slab(c, 60, 1080, 1020, 1150, PAPER, d=(0, -12), lw=11); rect(c, 100, 1150, 980, 1500, INK); [slab(c, x, 1150, x + 50, 1500, PAPER, d=(-8, 0), lw=8) for x in (120, 910)]; [ink(c, [(x - 50, 1080), (x - 58, 980), (x + 58, 980), (x + 50, 1080)], PAPER, smooth=False, d=(-10, 0), lw=8) for x in (430, 600)]; [box(c, 520 + 60 * i, 1055 - 4 * i, 60, 84, PAPER, .3 * i - .2, d=None, lw=6) for i in range(0)]; [put(c, 'Z', 300 + 60 * i + 10 * math.sin(t * 4 + i), 420 - 70 * i, 90 + 26 * i, PAPER, font='Anton') for i in range(3)]
def s_far(c, t, u, d):
    """Straight down past his feet."""
    rect(c, 0, 0, W, H, INK); z = lerp(1.0, 1.12, ease(u)); vx, vy = 560, 700; c.save(); c.translate(vx, vy); c.scale(z, z); c.translate(-vx, -vy)
    for i in range(16): a = 2 * math.pi * i / 16 + .1; line(c, [(vx + math.cos(a) * 190, vy + math.sin(a) * 210), (vx + math.cos(a) * 1500, vy + math.sin(a) * 1700)], 6, PAPER, a=.6)
    for r in (1.45, 2.1, 3.0, 4.2): c.rectangle(vx - 150 * r, vy - 170 * r, 300 * r, 340 * r); c.set_source_rgba(*PAPER, .55); c.set_line_width(5); c.stroke()
    slab(c, vx - 150, vy - 170, vx + 150, vy + 170, PAPER, d=None, lw=8); line(c, [(vx - 150, vy), (vx + 150, vy)], 8, INK); [line(c, [(vx - 150, vy + y), (vx + 150, vy + y)], 3, INK, a=.7) for y in range(-150, 170, 30)]; slab(c, vx + 60, vy - 130, vx + 110, vy - 80, INK, d=None, rim=False); c.restore()
    slab(c, -20, 1290, W + 20, H + 20, COAL, d=(0, -16), lw=12); [ink(c, [(x - 95, 1420), (x - 100, 1260), (x - 60, 1120), (x + 40, 1110), (x + 92, 1250), (x + 95, 1420)], INK, d=(-14, -12), lw=9) or slab(c, x - 44, 1220, x + 44, 1262, PAPER, d=None, lw=7) for x in (390, 700)]; links(c, [(480, 1380), (545, 1405), (610, 1380)], 22, 5); label(c, 'NEIGHBOUR', 545, 470, 60, RED, rot=-.02)
def s_need(c, t, u, d):
    """What he has on him: nothing."""
    rect(c, 0, 0, W, H, INK); moon(c, 860, 330, 120); jack(c, 540, 1700, 1240, look=.2 * math.sin(t * 3), mouth='frown', armL=(64, 60), armR=(64, 60), irons=False); [line(c, [(540 + s * 330, 520), (540 + s * 380, 440)], 10, RED) for s in (-1, 1)]; big(c, '?', 540, 420, 260, col=RED, drop=None, edge=INK, k=pop(t, .1), rot=.08); slab(c, -20, 1640, W + 20, H + 20, COAL, d=(0, -14), lw=10)
def s_incell(c, t, u, d):
    """The one thing in colour in the whole prison."""
    rect(c, 0, 0, W, H, INK); stones(c, 0, 40, W, 1180, k=.3, a=.5, sd=12); beam(c, 860, 150, 2.05, .42, 1500, COAL); slab(c, 780, 90, 960, 330, PAPER, d=None, lw=10); [line(c, [(x, 90), (x, 330)], 20, INK) for x in (840, 900)]; rect(c, 0, 1180, W, H, COAL); line(c, [(0, 1180), (W, 1180)], 8, PAPER); folded(c, 470, 1310, lerp(1.0, 1.35, ease(u))); [line(c, [(470 + math.cos(a) * 400, 1190 + math.sin(a) * 260), (470 + math.cos(a) * 480, 1190 + math.sin(a) * 330)], 12, RED) for a in (-2.8, -2.2, -1.57, -.9, -.35)]
def s_goback(c, t, u, d):
    """Down through everything he has broken."""
    a = T_(back, 26, 12); got = t > a + .62; p = lerp(1, 0, ramp(t, .15, a + .35) ** 1.1); y = spot(p)[1]; z = .74; tower(c, t, min(-420, y - 300), z, p, open_=6, trail=False, cape=got, bed=not got); big(c, 'BACK', 800, 300, 170, k=pop(t, T_(back, 15, 12)) if t < 1.5 else 0, rot=.06)
def s_again(c, t, u, d):
    """The same way in one second, with a cape."""
    p = lerp(.04, 1, ramp(t, 0, d - .06)); y = spot(p)[1]; tower(c, t, min(-420, y - 300), .74, p, open_=6, cape=1, bed=False); [line(c, [(x, (y0 + t * 3800) % 1700), (x, (y0 + t * 3800) % 1700 + 200)], 7, PAPER, a=.6) for x, y0 in ((70, 100), (180, 800), (930, 400), (1010, 1200))]
def s_pin(c, t, u, d):
    rect(c, 0, 0, W, H, INK); steeple(c, 850, 980, .92, 9); moon(c, 180, 300, 90); slab(c, -20, 860, 640, H + 20, COAL, d=(-16, -16), lw=12); stones(c, 0, 880, 640, H, k=.35, a=.7); slab(c, -20, 770, 690, 870, COAL, d=(0, -14), lw=11); k = ramp(t, T_(down, 2), T_(down, 5)); blanket(c, 360, 960, 330, 700, sway=.6 * math.sin(t * 4)); w = abs(math.sin(t * 10)) * (1 - ramp(t, T_(down, 8), T_(down, 8) + .1)); [ink(c, [(x - 16, 960), (x + 16, 960), (x + 30, 905), (x - 30, 905)], PAPER, d=(-6, -4), lw=6) for x in (240, 480)]; jack(c, 330, 800, 560, look=.4, mouth='flat', armL=(30, 10), armR=(60 + 60 * w, 20)); (big(c, 'BONG', 760, 300, 150, k=pop(t, .1), rot=.05) if t < T_(down, 2) + .15 else None)
def s_slide(c, t, u, d):
    """The whole height of it, and the blanket is not even that long."""
    rect(c, 0, 0, W, H, INK); moon(c, 860, 300, 100); slab(c, -20, 220, 430, H + 20, COAL, d=(-20, -14), lw=12); stones(c, 0, 260, 430, H, k=.3, a=.6); [slab(c, x, 130, x + 110, 235, COAL, d=(-10, -10), lw=9) for x in (-30, 140, 310)]; [slab(c, 90, y, 200, y + 160, INK, d=None, rim=True, lw=8) or line(c, [(145, y), (145, y + 160)], 10, PAPER) for y in (400, 760, 1120)]; blanket(c, 500, 262, 120, 620, sway=1.0 * math.sin(t * 5)); k = ease(ramp(t, .05, T_(down, 14, 9))); y = lerp(560, 1185, k)
    ink(c, [(470, 1500), (470, 1330), (700, 1130), (1110, 1130), (1110, 1500)], PAPER, smooth=False, d=(-14, -16), lw=11) if False else None; slab(c, 440, 1185, 1120, H + 40, PAPER, d=(0, 0), lw=11); [line(c, [(440, yy), (1120, yy)], 5, INK, a=.6) for yy in range(1225, 1900, 44)]; slab(c, 420, 1165, 1120, 1200, PAPER, d=(0, -8), lw=9); slab(c, 800, 1010, 900, 1175, COAL, d=(-10, -8), lw=9); jack(c, 545, y, 470, back=k < .95, armL=(165, 5) if k < .95 else (30, 20), armR=(150, 5) if k < .95 else (30, 20), look=.5)
def s_nap(c, t, u, d):
    """After all that he lies down for two hours, in somebody else's attic."""
    rect(c, 0, 0, W, H, INK); flat(c, [(540, 120), (1120, 900), (1120, 1330), (-40, 1330), (-40, 900)], COAL); [line(c, [(540, 120), (540 + s * 620, 950)], 26, PAPER) for s in (-1, 1)]; [line(c, [(540 + s * 200 * i, 120 + 262 * i), (540 + s * 200 * i, 1330)], 7, PAPER, a=.4) for s in (-1, 1) for i in (1, 2)]; slab(c, 440, 420, 640, 640, PAPER, d=None, lw=10); line(c, [(540, 420), (540, 640)], 9, INK); line(c, [(440, 530), (640, 530)], 9, INK); rect(c, 0, 1250, W, H, INK); line(c, [(0, 1250), (W, 1250)], 9, PAPER); c.save(); c.translate(0, 1130); c.rotate(-math.pi / 2); jack(c, 0, 1000, 820, eyes='shut', mouth='smile', armL=(9, 5), armR=(8, 4)); c.restore(); [slab(c, x, 1090, x + 170, 1250, PAPER, d=(-10, -10), lw=9) for x in (30,)]; [put(c, 'Z', 300 + 90 * i, 960 - 90 * i + 10 * math.sin(t * 4 + i), 100 + 24 * i, PAPER, font='Anton') for i in range(3)]
def s_stairs(c, t, u, d):
    """On tiptoe past the bedroom. The question is on record."""
    rect(c, 0, 0, W, H, INK); [ink(c, [(-20, 700 + 105 * i), (150 + 125 * i, 700 + 105 * i), (150 + 125 * i, H + 40), (-20, H + 40)], COAL, smooth=False, d=(0, -10), lw=9) for i in range(6)]; [rect(c, -10, 700 + 105 * i + 6, 146 + 125 * i, H, COAL) for i in range(6)]; k = u * 3.2; i = int(k); f = ease(k - i); x = 120 + 125 * (i + f) + 40; y = 700 + 105 * (i + f) - 40 * math.sin(math.pi * f); jack(c, x, y, 560, look=.7, eyes='wide', mouth='flat', walk=.35 * math.sin(math.pi * k), armL=(50, 60), armR=(50, 60)); slab(c, 720, 300, 1000, 710, PAPER, d=(-12, -10), lw=10); slab(c, 755, 335, 965, 710, INK, d=None, rim=False, lw=8); slab(c, 660, 706, 1100, 732, PAPER, d=(0, -8), lw=8); [dot(c, 820 + 34 * j, 480, 13, PAPER) for j in range(2)]; [dot(c, 890 + 30 * j, 550, 12, PAPER) for j in range(2)]; label(c, '"WHAT NOISE IS THAT?"', 640, 200, 62, RED, rot=-.03) if t > .35 else None
def s_found(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 560, 640, 760, core=.12, top=.75); slab(c, 640, 120, 960, 330, RED, d=(-12, -10), lw=10); line(c, [(700, 60), (700, 120)], 10, PAPER); line(c, [(900, 60), (900, 120)], 10, PAPER); put(c, 'BRANDY', 800, 262, 100, PAPER, font='Anton'); jack(c, 500, 1560, 1060, irons=False, eyes='shut', mouth='o', tilt=.45, lean=.10, armL=(40, -100), armR=(50, -110)); slab(c, 40, 1130, 1040, 1210, PAPER, d=(0, -12), lw=11); rect(c, 40, 1216, 1040, H, INK); ink(c, [(760, 1130), (770, 960), (790, 900), (790, 840), (830, 840), (830, 900), (850, 960), (860, 1130)], COAL, smooth=False, d=(-10, 0), lw=9); [ink(c, [(x - 34, 1130), (x - 44, 1050), (x + 44, 1050), (x + 34, 1130)], PAPER, smooth=False, d=(-8, 0), lw=7) for x in (180, 290, 930)]; k = ease(ramp(t, .9, 1.5)); hand(c, 330 + 0 * k, lerp(-600, 720, k), .95, rot=math.pi + .1, pose='flat' if 0 else 'grip', sleeve=COAL, cuff=PAPER) if k > 0 else None
def s_quiet(c, t, u, d):
    """No joke here. A candle, a folded blanket, the years."""
    rect(c, 0, 0, W, H, INK); pool(c, 620, 1000, 430, core=.05, top=.55); slab(c, 140, 1140, 940, 1190, PAPER, d=(0, -10), lw=9); rect(c, 140, 1196, 940, 1400, INK); folded(c, 430, 1140, .95); slab(c, 730, 930, 790, 1140, PAPER, d=(-10, 0), lw=8); f = 6 * math.sin(t * 9); ink(c, [(760, 920), (738, 880), (756 + f, 810), (784, 880)], GOLD, d=None, lw=6); put(c, 'JOHN SHEPPARD', 540, 420, 84, PAPER); put(c, '1702 - 1724', 540, 530, 84, PAPER)
def s_open(c, t, u, d):
    """Every door he ever met."""
    rect(c, 0, 0, W, H, RED); halftone(c, 'fx', lambda X, Y: .5 * np.clip((Y - 500) / 1300, 0, 1), INK)
    for i in range(6): x, y = 200 + 340 * (i % 3), 690 + 650 * (i // 3); door5(c, x, y, 540, None, ease(ramp(t, .10 + .16 * i, .30 + .16 * i)))
def s_home(c, t, u, d):
    """The city by night, with its own arms open, and he walks in. The last picture runs into the first one."""
    rect(c, 0, 0, W, H, INK); moon(c, 540, 380, 190); roofs(c, 1010, 6, lit_=.5, h=(80, 190)); roofs(c, 1240, 9, lit_=.55, h=(90, 230)); flat(c, [(490, 1060), (590, 1060), (1000, H), (80, H)], PAPER); tint(c, [(490, 1060), (590, 1060), (1000, H), (80, H)], INK, k=.12, size=22); k = ease(u); jack(c, 540, lerp(1500, 1330, k), lerp(760, 480, k), back=True, irons=False, walk=.5 * math.sin(t * 10), armL=(26, 10), armR=(26, 10))
A = lambda l, i, b=.06: l.at(i) - b
S0 = lambda l: l.t0 - .06
SHOTS = [(0, s_out), (A(hook, 6), s_in), (A(hook, 11), s_blanket), (S0(who), s_london), (A(who, 2), s_rob), (A(who, 14), s_sentence), (A(who, 19), s_three), (S0(room), s_castle), (A(room, 8), s_irons), (S0(nail), s_nail), (A(nail, 7), s_chainoff), (A(nail, 11), s_chimney), (A(nail, 23), s_start),
         (S0(doors), s_seven), (A(doors, 12), s_wall), (A(doors, 25), s_half), (A(doors, 30), s_six), (S0(roof), s_roof), (A(roof, 6), s_nobody), (A(roof, 9), s_far), (S0(back), s_need), (A(back, 7), s_incell), (A(back, 12), s_goback), (A(back, 31), s_again),
         (S0(down), s_pin), (A(down, 9), s_slide), (A(down, 15), s_nap), (A(down, 21), s_stairs), (S0(after), s_found), (A(after, 11), s_quiet), (S0(end), s_open), (A(end, 8), s_home)]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, turns=dict(s_blanket='up', s_london='ink', s_rob='left', s_three='up', s_castle='ink', s_nail='up', s_chimney='down', s_seven='left', s_wall='left', s_half='right', s_roof='down', s_far='down', s_need='left', s_pin='ink', s_nap='left', s_found='ink', s_open='left'))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__': main(globals(), 'cgs05')
