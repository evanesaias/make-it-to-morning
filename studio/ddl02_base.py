"""Dusty Disasters DL02: Skylab, told as five bets on a betting shop's board. Timeline, helpers and set pieces."""
import sys, re
import widescreen
from dd_kit import *
import dd_kit as K
import script_ddl02 as SCR
G = .10
HOLD = dict(open1=.45, open2=.50, open3=.40, open4=.30, open5=1.9, one1=.30, one2=.40, one3=.35, one4=.45, one5=.45, one6=.40, one7=1.0, two1=.55, two2=.35, two3=.45, two4=.10, sun1=.45, two6=.70, two7=.85, thr1=.35, thr2=.40, thr3=.35, thr4=.65, thr5=.40, thr6=.55, thr7=.40, thr8=.45, thr9=.85,
 fou1=.45, fou2=.40, fou3=.35, fou4=.50, fou5=.35, fou6=.35, fou7=.45, fou8=.35, fou9=.45, fiv1=.75, fiv2=.35, fiv3=.35, fiv4=.20, ctl1=.30, fiv5=.45, fiv6=.20, dir1=.55, fiv7=.55, fiv8=.95, six1=.20, ran1=.45, six2=.50, six3=.60, six4=.40, six5=.45, six6=.55, six7=.75, six8=1.15,
 sev1=.35, sev2=.40, sev3=.40, sev4=.35, sev5=.25, pm1=.55, sev6=.80, end1=.55, end2=.60, end3=.20, dir2=.75, end4=.70, end5=.35, end6=.45, end7=2.6)
GAP = dict(open1=.25, one1=.45, two1=.55, thr1=.55, fou1=.55, fiv1=.50, six1=.60, sev1=.60, end1=.55, ctl1=.15, dir1=.15, ran1=.15, pm1=.15, sun1=.15, dir2=.20, six7=.35)
PLAN = [(k, GAP.get(k, G), HOLD[k]) for k, _, _ in SCR.LINES]
L, TOTAL = timeline('ddl02', PLAN, .06); TOTAL = round(TOTAL * 12) / 12
norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
def A(key, word, n=1):
    """When the n-th `word` of a line is spoken."""
    q = [a for w, a, _ in L[key].words if norm(w) == norm(word)]; assert len(q) >= n, (key, word); return q[n - 1]
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
NOW = [0.0]
def since(key, word=None, n=1): return NOW[0] - (A(key, word, n) if word else S0(key))
def on(key, word=None, d=.30, n=1, lead=.08): return ease((since(key, word, n) + lead) / d)
def popin(key, word=None, d=.30, n=1, lead=.08): return max(0.001, out_back((since(key, word, n) + lead) / d, 2)) if since(key, word, n) + lead > 0 else 0

# ---------- small tools (from DL01) ----------
class At:
    def __init__(s, c, x, y, z=1.0, rot=0, sx=None): z = max(.01, z); s.a = (c, x, y, z, rot, sx)
    def __enter__(s): c, x, y, z, r, sx = s.a; c.save(); c.translate(x, y); c.rotate(r); c.scale(sx if sx else z, z); return c
    def __exit__(s, *a): s.a[0].restore()
class Fade:
    def __init__(s, c, a): s.c, s.a = c, a
    def __enter__(s): s.c.push_group()
    def __exit__(s, *q): s.c.pop_group_to_source(); s.c.paint_with_alpha(clamp(s.a))
def light(c, x, y, r, col=rgb('FFE9A8'), a=.6): g = cairo.RadialGradient(x, y, 4, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()
def dim(c, a, col=(.06, .05, .10)): c.set_source_rgba(*col, a); c.rectangle(0, 0, W, H); c.fill()

# ---------- colours ----------
NIGHT, NIGHT2, DUSK, SPACE = rgb('2B2452'), rgb('3D3270'), rgb('6A4A86'), rgb('191738'); RUST, EARTH, EARTH2, SANDY = rgb('E0592A'), rgb('B5532E'), rgb('8C3B22'), rgb('E3B27A')
TEAL, TEAL2, SEA, SEA2 = rgb('2E7F86'), rgb('1F5A63'), rgb('3C93A6'), rgb('2B6F86'); PINK, PEACH, SKY, GUM, LAND = rgb('E58C6B'), rgb('F3C08C'), rgb('A9D3D6'), rgb('6F8C5A'), rgb('8FA765')
SILV, SILV2, STEEL, GOLD, RED, GREEN, CHALK, BOARD = rgb('DDE0E2'), rgb('B4BAC2'), rgb('7D8794'), rgb('E9B23C'), rgb('C4322B'), rgb('4C8B5A'), rgb('F4F1E4'), rgb('24423C'); PANEL, WOOD, WOOD2, LAMP = rgb('2F4C9A'), rgb('9A6238'), rgb('6E4326'), rgb('FFE7A0')

def dot(c, x, y, r, col, a=1): c.new_path(); c.arc(x, y, max(.1, r), 0, 7); c.set_source_rgba(*col, a); c.fill()
K.dot = dot         # with a new path first: after printed letters the old one drew a hair-thin line to the first dot
_pin = K.pin
def pin(c, x, y, r=8): c.new_path(); _pin(c, x, y, r)
K.pin = pin
def flat(c, pts, col, a=1): c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source_rgba(*col, a); c.fill()
def stars(c, t=0, n=90, seed=3, y1=H, a=1.0):
    r = random.Random(seed)
    for i in range(n): x, y, q = r.uniform(0, W), r.uniform(0, y1), r.uniform(1.6, 4.4); dot(c, x, y, q * (1 + .25 * math.sin(t * 2.5 + i)), CREAM, a * r.uniform(.4, .95))
def space(c, t=0, col=SPACE, n=90, seed=3): sheet(c, col, 'dots'); stars(c, t, n, seed)
def chapter(c, t, n, s, col=RUST):
    """The chapter comes in on a torn-off betting slip, from the right."""
    k = out_back(ramp(t, .15, .55), 1.3) - ease(ramp(t, 3.3, 3.65)) * 1.3
    if .1 < t < 3.7 and k > -.2: w = width(s, 60) + 190; slip(c, W - 70 - w / 2 + (w + 200) * (1 - k), 140, w, 112, -.012, sd=n); x = W - 70 - w + (w + 200) * (1 - k); disc(c, x + 66, 140, 38, col, 12, sh=.4); ink(c, str(n), x + 66, 158, 48, CREAM); ink(c, s, x + 124, 162, 60, NAVY, 'l')
def perf(x0, y0, x1, y1, r=7, step=28):
    """A rectangle whose short sides are torn off a roll."""
    P = [(x0, y0), (x1, y0)]; n = max(2, int((y1 - y0) / step)); d = (y1 - y0) / n
    for i in range(n): P += [(x1, y0 + d * (i + .2)), (x1 - r, y0 + d * (i + .35)), (x1 - r, y0 + d * (i + .65)), (x1, y0 + d * (i + .8))]
    P += [(x1, y1), (x0, y1)]
    for i in range(n)[::-1]: P += [(x0, y0 + d * (i + .8)), (x0 + r, y0 + d * (i + .65)), (x0 + r, y0 + d * (i + .35)), (x0, y0 + d * (i + .2))]
    return P
def slip(c, x, y, w, h, rot=0, col=CREAM, sd=1, sh=1.2, **k):
    with At(c, x, y, 1, rot): cut(c, perf(-w / 2, -h / 2, w / 2, h / 2), col, sh=sh, jit=.8, sd=sd, **k)

# ---------- the ticket and the board ----------
def ticket(c, x, y, w, rot=0, off=1, fine=1, to=1, stamp=None, sk=1, sh=1.4):
    """The ticket. to, off, fine: how much of each line is written."""
    q = w / 900
    with At(c, x, y, q, rot):
        cut(c, perf(-450, -270, 450, 270, 9, 36), rgb('FFF1C2'), sh=sh / max(.5, q) ** .5, jit=1, sd=41); slab(c, -450, -270, 450, -168, RUST, sh=0, edge=0, jit=0); ink(c, 'TICKET', -410, -186, 78, CREAM, 'l'); ink(c, 'SHIRE OF ESPERANCE', 410, -196, 42, CREAM, 'r')
        for i, (a, b, k) in enumerate((('TO', 'NASA', to), ('OFFENCE', 'LITTERING', off), ('FINE', '$400', fine))):
            yy = -66 + 122 * i; ink(c, a, -410, yy, 40, BROWN, 'l'); line(c, [(-230, yy + 12), (410, yy + 12)], 3, BROWN, .45, [3, 9])
            if k > 0: c.save(); c.rectangle(-230, yy - 110, 660 * clamp(k), 150); c.clip(); ink(c, b, -215, yy, 92, NAVY, 'l'); c.restore()
        if stamp and sk > 0:
            with At(c, 210, 130, sk, -.16): v = width(stamp, 84); box(c, 0, 0, v + 60, 122, RED, sh=.6); box(c, 0, 0, v + 44, 106, rgb('FFF1C2'), sh=0); ink(c, stamp, 0, 31, 84, RED)
BETS = ('SOMETHING WILL TURN UP', 'IT STAYS UP UNTIL 1983', 'THE SHUTTLE WILL GET THERE', 'IT WON’T HURT ANYBODY', 'IT LANDS IN THE SEA')
def stampit(c, x, y, s, col, k, size=78, rot=-.07):
    if k > .02:
        with At(c, x, y, min(1.12, k), rot): v = width(s, size); box(c, 0, 0, v + 54, size * 1.42, col, sh=1); ink(c, s, 0, size * .40, size, CREAM)
def board(c, x, y, s=1.0, rows=(0, 0, 0, 0, 0), res=(None,) * 5, k=(1,) * 5, hot=None, rot=0):
    """The betting shop's board. rows: how much of each bet is chalked on (0..1). res: 'LOST', 'WON' or None, k: how far that stamp has landed."""
    with At(c, x, y, s, rot):
        slab(c, -640, -400, 640, 400, WOOD, sh=1.6, sd=2); slab(c, -606, -366, 606, 366, BOARD, sh=-.3, sd=3, edge=0); ink(c, 'TODAY’S BETS', 0, -270, 74, MUST); line(c, [(-560, -240), (560, -240)], 4, CHALK, .5)
        for i, b in enumerate(BETS):
            yy = -152 + 118 * i
            if hot == i: slab(c, -588, yy - 74, 588, yy + 30, rgb('35605A'), sh=0, edge=0, jit=0)
            if rows[i] > 0:
                c.save(); c.rectangle(-600, yy - 90, 1200 * clamp(rows[i]), 140); c.clip(); ink(c, str(i + 1), -540, yy, 72, MUST); ink(c, b, -480, yy, 62, CHALK if res[i] != 'LOST' or k[i] < .6 else rgb('8FA79D'), 'l'); c.restore()
                if res[i] == 'LOST' and k[i] > .6: line(c, [(-484, yy - 22), (-476 + width(b, 62), yy - 26)], 6, RED, .9)
            else: line(c, [(-540, yy), (300, yy)], 4, CHALK, .16, [6, 16])
            if res[i]: stampit(c, 480, yy - 24, res[i], RED if res[i] == 'LOST' else GOLD, k[i], 60 if res[i] == 'LOST' else 72)
def bookie(c, x, y, s, **k):
    o = dict(skin=SKINS[0], coat=TEAL, legs=IRONY, stripe='lines', shirt=WHITE, tie=RED, hair='rim', haircol=rgb('8A5A34'), tash=True, hat='flat', hatcol=rgb('8A6A3A')); o.update(k); return doll(c, x, y, s, **o)
IRONY = rgb('3A3A44')
def shop(c, t): sheet(c, rgb('C98B55'), 'lines'); slab(c, -60, 900, W + 60, H + 60, WOOD2, sh=1, sd=6); [slab(c, a, -60, a + 26, 900, rgb('B87944'), sh=.3, sd=7) for a in (20, 1874)]

# ---------- Skylab ----------
def panel(c, x0, y0, x1, y1, n=4, col=PANEL, sd=3, sh=.7):
    slab(c, x0, y0, x1, y1, col, sh=sh, sd=sd, jit=1); [line(c, [(lerp(x0, x1, i / n), y0 + 4), (lerp(x0, x1, i / n), y1 - 4)], 2.5, shade(col, -.35)) for i in range(1, n)]; line(c, [(x0 + 4, (y0 + y1) / 2), (x1 - 4, (y0 + y1) / 2)], 2.5, shade(col, -.35))
def skylab(c, x, y, s, t=0, rot=0, wing=1.0, other=False, para=1.0, shield=False, mill=1.0, hot=0.0, dark=0.0, lamp=0.0, hatch=0.0):
    """America's first space station from the side, about 900 s long; the big end is on the right. wing: how far the one wing is out. other: the wing that got lost. mill: the four paddles of the telescope. hot: how much it glows."""
    m = lambda q: mix(mix(q, rgb('FF7A2E'), hot * .62), SPACE, dark * .55)
    with At(c, x, y, s, rot):
        if wing > .02:                   # the wing hangs below
            L = 300 * wing; strip(c, 150, 90, 150, 90 + 60 + L, 26, m(SILV2), sh=.5)
            for i in range(3): a = 90 + 60 + (L + 10) * i / 3; b = a + max(8, L / 3 - 12); panel(c, -30, a, 330, b, 6, m(PANEL), sd=i + 2)
        else: strip(c, 150, 90, 230, 128, 30, m(SILV2), sh=.5)
        if other: strip(c, 150, -90, 150, -450, 26, m(SILV2), sh=.5); [panel(c, -30, -150 - 103 * i - 90, 330, -150 - 103 * i, 6, m(PANEL), sd=i + 5) for i in range(3)]
        elif not shield: strip(c, 160, -100, 176, -148, 14, m(STEEL), 5, sh=.3); strip(c, 176, -146, 200, -134, 7, m(STEEL), 3, sh=.2)
        cut(c, [(372, -84), (430, -58), (430, 58), (372, 84)], m(STEEL), sh=.8, sd=1); cut(c, [(-250, -52), (-150, -52), (-62, -106), (-62, 106), (-150, 52), (-250, 52)], m(SILV2), sh=.8, sd=2); slab(c, -372, -50, -250, 50, m(SILV), sh=.8, sd=3); box(c, -385, 0, 30, 60, m(STEEL), sh=.6)
        disc(c, -310, 4, 20, m(INKY), 11, sh=0); dot(c, -310, 4, 14, LAMP, lamp)
        slab(c, -62, -112, 372, 112, m(rgb('E8C67A') if not shield else SILV), sh=1.1, sd=4); slab(c, 300, -112, 330, 112, m(IRONY), sh=0, edge=0, sd=5); slab(c, -40, -112, -14, 112, m(IRONY), sh=0, edge=0, sd=6); [line(c, [(40 + 64 * i, -106), (40 + 64 * i, 106)], 3, m(rgb('C79A48') if not shield else SILV2)) for i in range(4)]; ink(c, 'SKYLAB', 142, 74, 72, m(RUST))
        if shield: slab(c, 0, -120, 286, 30, m(WHITE), sh=.5, sd=7); [line(c, [(0, -90 + 30 * i), (286, -90 + 30 * i)], 2, m(SILV2)) for i in range(4)]
        if para > .02 and not shield: strip(c, 140, -110, 140, -110 - 44 * para, 9, m(STEEL), sh=.3); w = 170 * para; cut(c, [(140 - w, -128 - 6 * para), (140, -128 - 44 * para), (140 + w, -128 - 6 * para), (140 + w * .94, -112), (140 - w * .94, -112)], m(rgb('F08A2C')), sh=.7, sd=8); line(c, [(140, -170 * para + 0), (140 - w * .5, -114)], 2.5, m(EARTH), .6)
        # the telescope with its windmill
        strip(c, -240, -52, -190, -150, 12, m(STEEL), sh=.3); strip(c, -120, -60, -180, -150, 12, m(STEEL), sh=.3)
        if mill > .02:
            for a in (45, 135, 225, 315):
                with At(c, -190, -196, 1, math.radians(a)): panel(c, 40, -36, 40 + 240 * mill, 36, 5, m(PANEL), sd=a)
        disc(c, -190, -196, 62, m(SILV), 14, sh=.7); disc(c, -190, -196, 38, m(GOLD), 12, sh=.2); dot(c, -190, -196, 22, m(INKY))
def flame(c, x, y, s, a, t=0, k=1.0, col=None):
    """A burning piece that flies in the direction a, with its tail behind it."""
    with At(c, x, y, s, a):
        f = 1 + .12 * math.sin(t * 23 + x); cut(c, [(20, -26), (-120 * k * f, -14), (-330 * k * f, 0), (-140 * k * f, 14), (20, 26)], RUST, sh=0, edge=0, jit=3); cut(c, [(22, -17), (-90 * k, -8), (-210 * k * f, 0), (-90 * k, 8), (22, 17)], MUST, sh=0, edge=0, jit=2); cut(c, [(30, 0), (12, -20), (-20, -15), (-26, 8), (4, 20)], col or CREAM, sh=0, jit=2)
SHOWER = [(random.Random(i * 7 + 1).uniform(-300, 2100), random.Random(i * 11 + 3).uniform(-700, 700), random.Random(i * 5 + 2).uniform(.25, .95)) for i in range(60)]
def shower(c, t, n=26, a=.42, v=260, y0=0, y1=760, s=1.0, seed=0):
    """Many burning pieces, all on the same way down."""
    for i in range(n):
        x, y, q = SHOWER[(i + seed) % 60]; L = 2600; d = (y + 700 + t * v * (.6 + .6 * q)) % L; X = x - 700 + d * math.cos(a) * 1.0; Y = y0 - 350 + (y * .55) + d * math.sin(a)
        if -300 < X < W + 300 and Y < y1: flame(c, X, Y, q * .55 * s, a, t + i, 1.1)
def globe(c, y, t=0, r=2300, col=SEA, x=960, air=0.0, land=True, night=False):
    """The top of the Earth, seen from low orbit. air: how far the atmosphere has swollen."""
    n = lambda q: mix(q, SPACE, .45) if night else q
    for i in range(4): rr = r + 26 + (40 + 105 * air) * (4 - i) * .5; c.new_path(); c.arc(x, y + r, rr, 0, 7); c.set_source_rgba(*n(rgb('8FD0E0')), .13 + .03 * i); c.fill()
    disc(c, x, y + r, r, n(col), 90, sh=.6, jit=0, sd=4); c.save(); c.new_path(); c.arc(x, y + r, r - 2, 0, 7); c.clip()
    if land:
        for i, (a, w, h, q) in enumerate(((-.52, 330, 130, LAND), (-.20, 420, 190, SANDY), (.13, 260, 110, LAND), (.42, 460, 170, SANDY), (.80, 300, 150, LAND))):
            b = ((a + t * .025 + .9) % 1.8) - .9; px, py = x + math.sin(b) * r, y + r - math.cos(b) * r * .985
            with At(c, px, py + 70, 1, b): cut(c, [(-w * .5, 10), (-w * .3, -h * .3), (0, -h * .22), (w * .26, -h * .4), (w * .5, 0), (w * .3, h * .5), (-w * .1, h * .66), (-w * .36, h * .4)], n(q), sh=.4, sd=i)
    c.restore()

# ---------- the map of the world ----------
WORLD = dict(na=[(-168, 66), (-140, 70), (-95, 72), (-80, 68), (-94, 58), (-80, 52), (-78, 62), (-62, 58), (-54, 48), (-66, 44), (-76, 36), (-81, 26), (-90, 30), (-97, 24), (-94, 17), (-84, 10), (-104, 20), (-114, 30), (-124, 42), (-134, 58), (-160, 58)], sa=[(-78, 8), (-60, 10), (-35, -6), (-40, -22), (-58, -38), (-68, -54), (-74, -46), (-70, -18), (-81, -4)], gr=[(-55, 82), (-22, 80), (-24, 70), (-44, 60), (-54, 70)],
 af=[(-16, 14), (-8, 34), (10, 37), (32, 31), (43, 12), (51, 11), (40, -6), (35, -24), (26, -34), (18, -34), (12, -16), (9, 4), (-8, 5)], eu=[(-9, 37), (-9, 43), (-2, 48), (8, 54), (6, 62), (24, 71), (60, 70), (100, 77), (140, 72), (178, 67), (160, 58), (140, 52), (128, 40), (121, 30), (108, 20), (103, 2), (98, 16), (88, 22), (79, 8), (72, 21), (58, 25), (56, 18), (44, 13), (36, 32), (27, 37), (14, 40)], au=[(114, -22), (122, -17), (130, -12), (137, -13), (142, -11), (146, -19), (153, -27), (150, -37), (140, -38), (131, -32), (123, -34), (115, -35)], md=[(44, -16), (50, -15), (47, -25), (44, -24)], uk=[(-5, 50), (1, 52), (-3, 58), (-6, 56)], jp=[(131, 32), (141, 37), (143, 43), (138, 36)], ind=[(96, 4), (106, -5), (120, -9), (118, 2), (108, 1)], ng=[(132, -2), (146, -5), (150, -10), (138, -8)], nz=[(167, -46), (174, -40), (178, -38), (172, -44)])
class Map:
    """x0, y0: where longitude 0 on the equator lies; z: pixels for a degree."""
    def __init__(s, x0=905, y0=500, z=5.1): s.x0, s.y0, s.z = x0, y0, z
    def __call__(s, lo, la): return s.x0 + lo * s.z, s.y0 - la * s.z * 1.12
    def draw(s, c, sea=SEA, land=SANDY, hot=(), hotcol=RUST):
        sheet(c, sea, 'lines')
        for i, (k, P) in enumerate(WORLD.items()): cut(c, [s(*p) for p in P], hotcol if k in hot else (land, LAND, PEACH)[i % 3] if land is SANDY else land, sh=1, sd=i, jit=2)
def track(lo): return -math.degrees(math.atan(1.19 * math.sin(math.radians((lo + 15.5) * 1.065))))       # the ground track of the last lap: Maine, Atlantic, south of Africa, Australia
def path(c, M, a, b, col=CREAM, w=7, dash=(20, 16)): n = max(2, int(abs(b - a) / 3)); line(c, [M(lerp(a, b, i / n), track(lerp(a, b, i / n))) for i in range(n + 1)], w, col, 1, list(dash) if dash else None)
def target(c, x, y, r, k=1.0):
    if k > .02: [disc(c, x, y, r * q * min(1.1, k), (RED, CREAM)[i % 2], 22, sh=.7 if i == 0 else 0, ry=r * q * min(1.1, k) * .72) for i, q in enumerate((1, .74, .48, .22))]

# ---------- people ----------
WHO = dict(ranger=dict(coat=rgb('8C7A45'), legs=rgb('6B5C34'), shirt=CREAM, hair='short', haircol=rgb('7A4A25'), tash=True, skin=SKINS[1]), nasa=dict(coat=NAVY, legs=NAVY, shirt=WHITE, tie=RED, hair='side', haircol=rgb('5A4030'), glasses=True, skin=SKINS[0]),
 boss=dict(coat=STEEL, legs=IRONY, shirt=WHITE, tie=TEAL, hair='rim', haircol=rgb('B9B2A6'), glasses=True, skin=SKINS[4]), sunman=dict(coat=rgb('9A6238'), legs=IRONY, shirt=PEACH, tie=EARTH2, hair='curls', haircol=rgb('4A2F20'), tash=True, skin=SKINS[0]), director=dict(coat=CREAM, legs=IRONY, shirt=CREAM, tie=RUST, hair='side', haircol=rgb('3A2A20'), skin=SKINS[0]),
 houston=dict(coat=PINK, legs=IRONY, shirt=CREAM, hair='long', haircol=rgb('6B3A22'), skin=SKINS[4]), chile=dict(coat=TEAL, legs=IRONY, shirt=CREAM, hair='short', haircol=INKY, tash=True, skin=SKINS[1]), rancher=dict(coat=rgb('C7D2DC'), legs=rgb('C7D2DC'), stripe='lines', hair='rim', haircol=rgb('9A8E80'), skin=SKINS[0]), wife=dict(coat=PINK, legs=PINK, hair='curls', haircol=rgb('B5762B'), skin=SKINS[4]),
 farmer=dict(coat=EARTH2, legs=rgb('4A5A78'), stripe='grid', hair='short', haircol=rgb('B5762B'), skin=SKINS[1]), teen=dict(coat=MUST, legs=rgb('4A5A78'), hair='long', haircol=rgb('C99A4B'), skin=SKINS[0]), premier=dict(coat=rgb('55606E'), legs=IRONY, shirt=WHITE, tie=NAVY, hair='side', haircol=rgb('6A5A4A'), skin=SKINS[0]), host=dict(coat=RUST, legs=IRONY, shirt=CREAM, hair='short', haircol=rgb('5A4030'), skin=SKINS[0]))
def brim(c, x, y, s, col=rgb('8A6A3A')):
    """An outback hat, put on a doll or a head."""
    q = s * .118 / 100
    with At(c, x, y - .79 * s, q): cut(c, [(-78, -78), (-70, -158), (-20, -172), (0, -160), (20, -172), (70, -158), (78, -78)], col, sh=.6); cut(c, [(-176, -96), (-90, -92), (90, -92), (176, -96), (120, -60), (-120, -60)], shade(col, .10), sh=.7); box(c, 0, -98, 158, 18, shade(col, .45), sh=0)
def who(c, name, x, y, s, hat=None, **k):
    o = dict(WHO[name]); o.update(k); r = doll(c, x, y, s, **o)
    if name in ('ranger', 'farmer') and hat is not False: brim(c, x, y, s)
    return r
def astro(c, x, y, s, rot=0, armL=(60, 20), armR=(60, 20), helmet=True, i=0, **k):
    with At(c, x, y, 1, rot):
        o = dict(skin=SKINS[(0, 4, 1)[i % 3]], coat=WHITE if helmet else rgb('C98B4B'), legs=WHITE if helmet else rgb('C98B4B'), hair=('short', 'side', 'curls')[i % 3], haircol=(BROWN, INKY, rgb('B5762B'))[i % 3]); o.update(k); r = doll(c, 0, 0, s, armL=armL, armR=armR, **o)
        if helmet: q = s * .118; c.new_path(); c.arc(0, -.79 * s, q * 1.5, 0, 7); c.set_source_rgba(*SKY, .30); c.fill(); c.new_path(); c.arc(0, -.79 * s, q * 1.5, 0, 7); c.set_source_rgb(*SILV); c.set_line_width(q * .16); c.stroke(); box(c, 0, -.47 * s, .13 * s, .10 * s, SILV2, sh=.3)
    return r
def headshot(c, x, y, r, i=0, **k):
    col = (RUST, TEAL, MUST, PINK, DUSK, GUM, rgb('4A5A78'))[(i * 4) % 7]; cut(c, [(x - r * 1.5, y + r * 3.4), (x - r * 1.4, y + r * 1.5), (x - r * .7, y + r * 1.1), (x + r * .7, y + r * 1.1), (x + r * 1.4, y + r * 1.5), (x + r * 1.5, y + r * 3.4)], col, sh=.5, sd=i)
    o = dict(hair=('short', 'long', 'side', 'bun', 'curls', None)[i % 6], haircol=(BROWN, rgb('C99A4B'), INKY, rgb('8F8A84'), rgb('B5562B'))[(i * 3) % 5], glasses=i % 5 == 3, tash=i % 6 == 2); o.update(k); face(c, x, y, r, SKINS[(i * 2) % 5], **o)
def crowd(c, x0, x1, y, r, n, t, start=0, **k):
    for i in range(n): headshot(c, lerp(x0, x1, (i + .5) / n), y + 14 * math.sin(i * 2.3) + 4 * math.sin(t * 4 + i * 1.7), r * (1 + .08 * math.sin(i * 5)), i + start, **k)
def mic(c, x, y, h, lab=None): strip(c, x, y, x, y - h, 9, IRONY, sh=.3); disc(c, x, y - h - 22, 24, STEEL, 11, sh=.5, ry=30); (label(c, lab, x, y - h * .5, 30, MUST, BROWN, sh=.3) if lab else None)

# ---------- places ----------
def gumtree(c, x, y, s, col=GUM):
    strip(c, x, y, x + 26 * s, y - 190 * s, 26 * s, rgb('E2D2B8'), 14 * s, sh=.5); strip(c, x + 14 * s, y - 110 * s, x - 50 * s, y - 200 * s, 13 * s, rgb('E2D2B8'), 7 * s, sh=.4); [disc(c, x + a * s, y - b * s, r * s, shade(col, .07 * i), 11, sh=.6, ry=r * s * .62) for i, (a, b, r) in enumerate(((-60, 214, 62), (40, 206, 74), (-6, 250, 70), (92, 236, 48)))]
def windmill(c, x, y, s, t=0, col=STEEL):
    for k in (-1, 1): strip(c, x + 46 * s * k, y, x + 8 * s * k, y - 330 * s, 10 * s, col, 6 * s, sh=.4)
    [line(c, [(x - (46 - 11 * i) * s, y - 90 * s * i), (x + (46 - 11 * i) * s, y - 90 * s * (i + .0))], 5 * s, col) for i in range(1, 4)]
    with At(c, x, y - 340 * s, s, t): [cut(c, [(8, -6), (86, -20), (86, 20), (8, 6)], shade(col, -.25), sh=0) if False else c.save() or c.rotate(i * math.pi / 5) or cut(c, [(10, -5), (90, -17), (92, 13), (10, 7)], shade(SILV2, .06 * (i % 2)), sh=.3, sd=i) or c.restore() for i in range(10)]; disc(c, 0, 0, 13, col, 9, sh=.4)
def homestead(c, x, y, s, lit=0.0, dark=0.0):
    m = lambda q: mix(q, NIGHT, dark)
    with At(c, x, y, s):
        slab(c, -230, -150, 230, 0, m(rgb('E9D8B4')), sh=1, sd=1); cut(c, [(-330, -140), (-200, -270), (200, -270), (330, -140)], m(rgb('B9482F')), sh=1, sd=2, tex='lines'); [strip(c, a, 0, a, -146, 12, m(WHITE), sh=.4) for a in (-310, -160, 160, 310)]; slab(c, -330, -8, 330, 14, m(WOOD), sh=.5, sd=3); box(c, 0, -62, 62, 124, m(WOOD2), sh=.3)
        for a in (-105, 105): box(c, a, -80, 70, 64, mix(m(rgb('5A6A88')), LAMP, lit), sh=.2); line(c, [(a, -112), (a, -48)], 4, m(WHITE)); line(c, [(a - 35, -80), (a + 35, -80)], 4, m(WHITE))
        box(c, 130, -290, 40, 70, m(EARTH2), sh=.5)
def outback(c, t=0, y=640, sky=NIGHT, g1=EARTH2, g2=rgb('5E2A24'), n=70, tex=None): sheet(c, sky, tex); (stars(c, t, n, 6, y - 60) if n else None); ridge(c, y, g1, 16, 700, 1, sd=3); ridge(c, y + 130, g2, 14, 500, 2, sd=5, sh=.7)
def cottage(c, x, y, w, h, i=0, lit=0.0, dark=.55):
    m = lambda q: mix(q, NIGHT, dark); slab(c, x, y - h, x + w, y + 8, m((CREAM, PEACH, SKY, rgb('D9C6A0'))[i % 4]), sh=.7, sd=i); cut(c, [(x - 18, y - h + 4), (x + w * .24, y - h - w * .24), (x + w * .76, y - h - w * .24), (x + w + 18, y - h + 4)], m((EARTH, TEAL, STEEL)[i % 3]), sh=.7, sd=i + 3)
    [box(c, x + w * q, y - h * .55, w * .2, h * .36, mix(m(rgb('5A6A88')), LAMP, lit), sh=.2) for q in (.27, .73)]; box(c, x + w * .5, y - h * .33, w * .16, h * .66, m(WOOD2), sh=.2)
def town(c, y, t=0, lit=(0,) * 9, dark=.55, x0=-20, s=1.0): [cottage(c, x0 + 222 * i * s, y + 12 * (i % 2), 180 * s, (112 + 22 * (i * 5 % 3)) * s, i, lit[i % len(lit)], dark) for i in range(int(2000 / 222 / s) + 1)]
def console(c, x, y, s, t=0, i=0, col=rgb('7C9A92')):
    with At(c, x, y, s):
        cut(c, [(-150, 0), (-150, -120), (-128, -260), (128, -260), (150, -120), (150, 0)], col, sh=1, sd=i); box(c, 0, -196, 200, 104, INKY, sh=.2); q = [(-92 + 9 * j, -196 + 26 * math.sin(j * .7 + t * 3 + i)) for j in range(21)]; line(c, q, 4, rgb('8DF5B0')); [dot(c, -110 + 32 * j, -92, 10, (RED, MUST, GREEN, CREAM)[(j * 3 + int(t * 3 + i)) % 4]) for j in range(8)]; slab(c, -140, -66, 140, -48, shade(col, .2), sh=.2)
def control(c, t, col=rgb('A8B8A6')): sheet(c, col, 'grid'); slab(c, -60, 830, W + 60, H + 60, shade(col, .4), sh=1, sd=3)
def phone(c, x, y, s, rot=0, col=RED): 
    with At(c, x, y, s, rot): strip(c, 0, -60, 0, 60, 30, col, sh=.6); box(c, 8, -62, 48, 38, shade(col, .1), sh=.4); box(c, 8, 62, 48, 38, shade(col, .1), sh=.4)
def shuttle(c, x, y, s, rot=0, col=WHITE, dashed=False):
    P = [(300, 10), (270, -36), (190, -62), (-170, -66), (-250, -190), (-310, -190), (-280, -60), (-300, 30), (-60, 40), (240, 40)]
    with At(c, x, y, s, rot):
        if dashed: line(c, P + [P[0]], 7, col, .9, [20, 16]); return
        cut(c, P, col, sh=1, sd=5); cut(c, [(-300, 30), (-40, 12), (150, 40), (-200, 66)], IRONY, sh=.7, sd=6); cut(c, [(250, -46), (222, -30), (196, -34), (204, -56)], INKY, sh=0, sd=7); cut(c, [(300, 10), (262, 40), (180, 40), (280, 4)], IRONY, sh=0, sd=8); box(c, -324, -10, 34, 60, STEEL, sh=.5); ink(c, 'USA', -60, -4, 52, NAVY); line(c, [(-160, -40), (160, -36)], 3, SILV2)
def tug(c, x, y, s, rot=0, jet=0.0, t=0, arms=1.0):
    with At(c, x, y, s, rot):
        if jet > .05: cut(c, [(70, -26), (70 + 190 * jet * (1 + .15 * math.sin(t * 25)), 0), (70, 26)], MUST, sh=0, edge=0)
        box(c, 0, 0, 130, 110, GOLD, sh=.9); [disc(c, 0, q, 30, SILV, 12, sh=.4) for q in (-26, 26)]; [strip(c, -60, q * 40, -128, q * lerp(70, 40, arms), 13, STEEL, 9, sh=.5) for q in (-1, 1)]; box(c, 74, 0, 24, 50, IRONY, sh=.4)
def paperpile(c, x, y, n, w=300, sd=0): r = random.Random(sd); [box(c, x + r.uniform(-16, 16), y - 15 * i, w, 14, shade(CREAM, .05 * (i % 3)), r.uniform(-.03, .03), sh=.3) for i in range(n)]
def oxtank(c, x, y, s, rot=0):
    """One of the big oxygen tanks, bent and burned."""
    with At(c, x, y, s, rot): cut(c, [(-190, -40), (-160, -92), (-60, -110), (60, -108), (160, -86), (196, -10), (170, 70), (60, 106), (-70, 104), (-172, 66)], rgb('A9927A'), sh=1.2, sd=9, tex='lines'); cut(c, [(-120, -40), (-60, -66), (0, -30), (-40, 20), (-110, 12)], rgb('5A4238'), sh=0, sd=10); disc(c, 188, -8, 30, rgb('5A4238'), 10, sh=.4); strip(c, 60, -106, 96, -150, 14, STEEL, 8, sh=.4)
def lump(c, x, y, r, i=0): q = random.Random(i + 5); cut(c, [(x + math.cos(a * .9) * r * q.uniform(.7, 1.1), y + math.sin(a * .9) * r * q.uniform(.6, .9)) for a in range(7)], rgb('2A2324'), sh=.8, sd=i); cut(c, [(x - r * .3, y - r * .3), (x + r * .2, y - r * .42), (x + r * .1, y - r * .1)], rgb('6B4A38'), sh=0, sd=i)
def horse(c, x, y, s, ph=0, flip=False, col=rgb('7A4A2C')):
    with At(c, x, y, s, 0, -s if flip else s):
        for i, a in enumerate((-90, -58, 70, 100)): q = math.sin(ph + (0, 2.6, 1.3, 3.9)[i]) * .7; kx, ky = a + math.sin(q) * 62, -62 + 8 * abs(q); strip(c, a, -120, kx, ky, 26, shade(col, .12 if i % 2 else 0), 20, sh=.4); strip(c, kx, ky, kx - 30 * max(0, math.sin(ph + i)) + 6, 0, 18, shade(col, .12 if i % 2 else 0), 13, sh=.3)
        cut(c, [(-120, -190), (-60, -206), (60, -196), (120, -204), (128, -140), (80, -104), (-80, -100), (-126, -130)], col, sh=.9, sd=1); cut(c, [(88, -196), (150, -300), (196, -290), (150, -170), (120, -140)], col, sh=.6, sd=2); cut(c, [(150, -312), (182, -318), (270, -262), (260, -234), (220, -238), (158, -262)], col, sh=.6, sd=3); cut(c, [(156, -310), (160, -346), (178, -316)], col, sh=.3); cut(c, [(84, -200), (140, -312), (160, -318), (120, -220), (100, -176)], INKY, sh=.3, sd=4); cut(c, [(-118, -186), (-170, -190 + 10 * math.sin(ph)), (-196, -110 + 16 * math.sin(ph)), (-160, -130), (-122, -156)], INKY, sh=.4, sd=5); dot(c, 200, -284, 9, WHITE); dot(c, 203, -283, 5, INKY)
def dog(c, x, y, s, t=0, flip=False, bark=0.0, col=rgb('C98A4B')):
    with At(c, x, y, s, -.10 * bark, -s if flip else s):
        [strip(c, a, -70, a + 8 * math.sin(t * 16 + i), 0, 15, shade(col, .1), 11, sh=.4) for i, a in enumerate((-60, -40, 46, 64))]; cut(c, [(-80, -112), (70, -122), (84, -70), (-76, -58)], col, sh=.7, sd=2); cut(c, [(-78, -108), (-128, -150 + 14 * math.sin(t * 18)), (-118, -160 + 14 * math.sin(t * 18)), (-66, -118)], col, sh=.3); cut(c, [(50, -110), (66, -178), (110, -190), (120, -130), (86, -96)], col, sh=.6, sd=3); cut(c, [(100, -172), (164, -158), (160, -140), (104, -136)], shade(col, .08), sh=.4); cut(c, [(100, -134), (150, -128 + 14 * bark), (146, -116 + 16 * bark), (98, -118)], shade(col, .2), sh=.2); cut(c, [(66, -178), (58, -220), (86, -190)], shade(col, .3), sh=.4); disc(c, 160, -152, 9, INKY, 8, sh=0); dot(c, 104, -160, 6, INKY)
def cow(c, x, y, s, t=0, col=rgb('8C4A2B')):
    with At(c, x, y, s):
        [strip(c, a, -90, a, 0, 28, shade(col, .15), 22, sh=.4) for a in (-110, -78, 84, 116)]; cut(c, [(-150, -220), (120, -226), (150, -160), (136, -84), (-140, -84), (-160, -150)], col, sh=1, sd=1); cut(c, [(-60, -216), (20, -220), (40, -160), (-30, -130), (-80, -160)], CREAM, sh=0, sd=2, edge=0); line(c, [(-152, -200), (-180, -120 + 8 * math.sin(t * 3)), (-176, -80)], 9, col)
        face_x = 178; cut(c, [(130, -250), (216, -254), (232, -190), (214, -120), (150, -118), (130, -180)], col, sh=.7, sd=3); cut(c, [(144, -156), (222, -156), (216, -112), (150, -110)], PINK, sh=.2); [dot(c, a, -200, 8, INKY) for a in (160, 204)]; [dot(c, a, -132, 6, EARTH2) for a in (166, 198)]; [cut(c, [(a, -246), (a + b * 40, -262), (a + b * 34, -230)], col, sh=.3) for a, b in ((134, -1), (212, 1))]; [cut(c, [(a, -252), (a + b * 22, -300), (a + b * 6, -254)], CREAM, sh=.3) for a, b in ((146, -1), (200, 1))]; line(c, [(168, -118 + 3 * math.sin(t * 6)), (200, -118 - 3 * math.sin(t * 6))], 4, EARTH2)
def dish(c, x, y, s, a=-.9):
    strip(c, x, y, x, y - 190 * s, 40 * s, STEEL, 26 * s, sh=.7)
    with At(c, x, y - 200 * s, s, a + math.pi / 2): cut(c, [(-170, -60), (-120, 10), (0, 40), (120, 10), (170, -60), (0, -34)], SILV, sh=1, sd=2); [strip(c, q, -40, 0, -150, 7, STEEL, sh=.3) for q in (-110, 110)]; disc(c, 0, -152, 15, RED, 9, sh=.4)
def waves(c, x, y, a, t, n=4, col=MUST, r0=60, gap=46, v=90):
    for i in range(n): r = r0 + (i * gap + t * v) % (n * gap); c.new_path(); c.arc(x, y, r, a - .42, a + .42); c.set_source_rgba(*col, clamp(1.2 - (r - r0) / (n * gap))); c.set_line_width(9); c.stroke()
def newspaper(c, x, y, w, head, sub=None, rot=0, name='THE DAILY PAPER', k=1.0):
    with At(c, x, y, w / 800 * min(1.05, k), rot):
        slab(c, -400, -300, 400, 300, rgb('F3EAD2'), sh=1.4, sd=8); ink(c, name, 0, -226, 58, INKY); line(c, [(-370, -204), (370, -204)], 4, INKY); z = min(104, 720 / width(head, 100) * 100); ink(c, head, 0, -92, z, INKY)
        if sub: ink(c, sub, 0, -26, min(50, 720 / width(sub, 100) * 100), RUST)
        [line(c, [(a, 20 + 26 * i), (a + 220 - 60 * (i == 9), 20 + 26 * i)], 5, INKY, .35) for a in (-370, -110, 150) for i in range(10)]
