"""Crooked Getaway CL01: the diamond hoax of 1872. Timeline, helpers and set pieces. A scale runs through the film: who believes it, against what anybody knows."""
import sys, re
import widescreen
from cg_kit import *
from cg_kit import _now
import cg_kit as K
G = .10
PLAN = [('open1', .10, .25), ('open2', G, .45), ('open3', G, .55), ('open4', G, .50), ('open5', G, 3.0),
 ('bag1', .35, .30), ('bag2', G, .30), ('bag3', G, .45), ('bag4', G, .50), ('bag5', G, .45), ('bag6', G, .30), ('bag7', G, .90), ('bag8', G, .85),
 ('tab1', .45, .30), ('tab2', G, .55), ('tab3', G, 1.4), ('tab5', G, .35), ('tab6', G, .45), ('tab7', G, .30), ('h1', .10, .40), ('tab8', G, .85),
 ('jew1', .45, .35), ('jew2', G, .20), ('t1', .10, .40), ('jew3', G, .45), ('jew4', G, .60), ('jew5', G, .90),
 ('eng1', .45, .35), ('eng2', G, .35), ('eng3', G, .60), ('eng4', G, .40), ('eng5', G, .40), ('eng6', G, .40), ('eng7', G, .50), ('eng8', G, 1.0),
 ('trn1', .45, .35), ('trn2', G, .50), ('trn3', G, .20), ('s1', .10, .50), ('trn4', G, .30), ('trn5', G, .50), ('trn6', G, .60), ('trn7', G, .40), ('trn8', G, .70),
 ('ant1', .45, .40), ('ant2', G, .40), ('ant3', G, .55), ('ant4', G, .45), ('ant5', G, .40), ('ant6', G, .55), ('ant7', G, 1.1), ('ant8', G, .20), ('s2', .10, .35), ('ant9', G, .55), ('ant10', G, 1.0), ('ant11', G, .50), ('ant12', G, .60), ('ant13', G, 1.1),
 ('hr1', .45, .15), ('b1', .10, .40), ('hr2', G, .30), ('hr3', G, .45), ('hr4', G, .20), ('k1', .10, .60), ('hr5', G, .50), ('hr6', G, .95),
 ('who1', .45, .45), ('who2', G, .20), ('a1', .10, .70), ('who3', G, .70), ('who4', G, .60), ('who5', G, .80),
 ('end1', .45, .55), ('end2', G, .55), ('end3', G, .70), ('end4', G, .75), ('end5', .15, 3.2)]
L, TOTAL = timeline('cgl01', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
def A(key, word, n=1):
    """When the n-th `word` of a line is spoken."""
    q = [a for w, a, _ in L[key].words if norm(w) == norm(word)]; assert len(q) >= n, (key, word); return q[n - 1]
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
NOW = [0.0]
def since(key, word=None, n=1): return NOW[0] - (A(key, word, n) if word else S0(key))
def on(key, word=None, d=.30, n=1, lead=.08): return ease((since(key, word, n) + lead) / d)
def popin(key, word=None, d=.28, n=1, lead=.08): s = since(key, word, n) + lead; return max(.001, out_back(s / d, 2)) if s > 0 else 0
OFFW = rgb('E9E3D6')

# ---------- small tools ----------
class At:
    def __init__(s, c, x, y, z=1.0, rot=0, sx=None): z = max(.01, z); s.a = (c, x, y, z, rot, sx)
    def __enter__(s): c, x, y, z, r, sx = s.a; c.save(); c.translate(x, y); c.rotate(r); c.scale(sx if sx else z, z); return c
    def __exit__(s, *a): s.a[0].restore()
class Clip:
    def __init__(s, c, pts, smooth=False): s.c, s.p, s.s = c, pts, smooth
    def __enter__(s): s.c.save(); s.c.new_path(); (curve if s.s else poly)(s.c, s.p); s.c.clip(); return s.c
    def __exit__(s, *a): s.c.restore()
def night(c, x=960, y=420, r=900, top=.6, core=.1): rect(c, 0, 0, W, H, INK); pool(c, x, y, r, core=core, top=top)
def day(c, sun=None, fade=True):
    rect(c, 0, 0, W, H, PAPER)
    if fade: halftone(c, 'daytop', lambda X, Y: .42 * np.clip(1 - Y / 480, 0, 1), INK)
    if sun: dot(c, *sun, 84, RED)
def floor(c, y, col=PAPER): rect(c, 0, y, W, y + 8, col)
def stars(c, n=70, y1=560, sd=5):
    r = random.Random(sd)
    for i in range(n): dot(c, r.uniform(0, W), r.uniform(0, y1), r.uniform(1.4, 3.6) * (1 + .3 * math.sin(NOW[0] * 3 + i)), PAPER)
def chapter(c, t, n, s):
    """The name of a chapter: a brass weight with a number, and a strip that slides out of it."""
    k = out_back(ramp(t, .15, .50), 1.6) - ease(ramp(t, 3.2, 3.6)) * 1.4
    if t < 3.65 and k > -.3:
        x = lerp(-700, 140, k); w = width(s, 64, 'Anton') + 120; slab(c, x, 86, x + w, 186, PAPER, d=None, lw=6); put(c, s, x + 78, 160, 64, INK, 'l', 'Anton'); weight(c, x, 196, .62, str(n), RED)
def money(v): return '$' + f'{int(round(v)):,}'

# ---------- stones ----------
GEMS = dict(diamond=(PAPER, [(0, -1), (.72, -.28), (.62, .42), (0, 1), (-.62, .42), (-.72, -.28)]), ruby=(RED, [(-.5, -.85), (.5, -.85), (.95, 0), (.5, .85), (-.5, .85), (-.95, 0)]),
            garnet=(RED, [(-.75, -.6), (0, -.95), (.75, -.6), (.75, .6), (0, .95), (-.75, .6)]), sapphire=(PAPER, [(-.42, -1), (.42, -1), (.6, 0), (.42, 1), (-.42, 1), (-.6, 0)]), spinel=(RED, [(0, -1), (.9, 0), (0, 1), (-.9, 0)]), emerald=(PAPER, [(-.55, -.95), (.55, -.95), (.55, .95), (-.55, .95)]), amethyst=(PAPER, [(0, -1.05), (.5, -.5), (.5, .9), (-.5, .9), (-.5, -.5)]))
def gem(c, x, y, r, kind='diamond', rot=0, shine=0):
    col, p = GEMS[kind]; c.save(); c.translate(x, y); c.rotate(rot); q = [(a * r, b * r) for a, b in p]; lw = max(2, r * .07)
    ink(c, q, col, smooth=False, d=(-min(26, r * .20), -min(20, r * .16)), lw=lw * 1.3, j=0, tone=r > 24)
    if r > 16:
        i = [(a * .46 - .06 * r, b * .46 - .06 * r) for a, b in q]; line(c, i + [i[0]], lw * .7, INK); [line(c, [a, b], lw * .6, INK) for a, b in list(zip(q, i))[::1 if r > 40 else 2]]
        flat(c, [(-r * .30, -r * .50), (-r * .08, -r * .56), (-r * .30, -r * .18)], PAPER if col == RED else OFFW)
    c.restore()
    if shine > 0: star(c, x + r * .5, y - r * .6, r * .9 * shine)
def star(c, x, y, r, col=PAPER): flat(c, [(x + (r if i % 2 == 0 else r * .13) * math.cos(i * math.pi / 4 - math.pi / 2), y + (r if i % 2 == 0 else r * .13) * math.sin(i * math.pi / 4 - math.pi / 2)) for i in range(8)], col)
def heap(c, x, y, w, n, r=20, sd=1, h=.42, kinds=('diamond', 'ruby', 'diamond', 'garnet', 'ruby', 'sapphire')):
    """A heap of stones that stands on y."""
    q = random.Random(sd); P = []
    for i in range(n): u = q.uniform(-1, 1); P.append((x + u * w / 2, y - q.random() ** 1.4 * w * h * (1 - abs(u)) - r * .5, q))
    for i, (a, b, _) in enumerate(sorted(P, key=lambda p: p[1])): gem(c, a, b, r * q.uniform(.75, 1.2), kinds[i % len(kinds)], q.uniform(0, 3))
def bag(c, x, y, s=1.0, rot=0, open_=0, col=COAL, slack_=1.0):
    """The leather bag. x, y: the middle of its bottom."""
    with At(c, x, y, s, rot):
        ink(c, [(-120, 0), (-150, -90 * slack_), (-96, -190 * slack_), (-46, -226 * slack_), (46, -226 * slack_), (96, -190 * slack_), (150, -90 * slack_), (120, 0), (0, 12)], col, d=(-20, -12), lw=7)
        y0 = -226 * slack_
        if open_: ink(c, [(-52, y0), (-88, y0 - 60), (-30, y0 - 46), (0, y0 - 66), (30, y0 - 46), (88, y0 - 60), (52, y0)], col, d=(-8, -6), lw=6); [gem(c, -34 + 34 * i, y0 - 40 - 12 * (i % 2), 22, ('diamond', 'ruby', 'diamond')[i], i) for i in range(3)]
        else: ink(c, [(-34, y0), (-70, y0 - 58), (-16, y0 - 44), (12, y0 - 62), (66, y0 - 52), (34, y0)], col, d=(-8, -6), lw=6)
        line(c, [(-52, y0 + 4), (0, y0 + 14), (52, y0 + 4)], 13, PAPER, smooth=True); line(c, [(-52, y0 + 4), (0, y0 + 14), (52, y0 + 4)], 7, RED, smooth=True); line(c, [(40, y0 + 8), (70, y0 + 50), (62, y0 + 92)], 7, RED, smooth=True)
def coins(c, x, y, n, r=40):
    for i in range(n): ink(c, [(x + math.cos(a) * r, y - i * r * .30 + math.sin(a) * r * .34) for a in [2 * math.pi * k / 12 for k in range(12)]], GOLD, d=(-8, -3), lw=4, j=.3)
def notes_(c, x, y, w=210, n=3, rot=0):
    for i in range(n):
        with At(c, x + 8 * i, y - 13 * i, 1, rot + .03 * (i % 3 - 1)): slab(c, -w / 2, -w * .22, w / 2, w * .22, PAPER, d=None, lw=5); slab(c, -w / 2 + 12, -w * .22 + 10, w / 2 - 12, w * .22 - 10, PAPER, d=None, lw=2); dot(c, 0, 0, w * .13, INK); put(c, '$', 0, w * .075, w * .2, PAPER, font='Anton')

# ---------- the scale ----------
def weight(c, x, y, s, name_, col=INK, sub=None):
    """A brass weight with a name. x, y: the middle of its foot."""
    w = max(130, width(name_, 58, 'Anton') + 56); o = INK if not dark(col) else PAPER
    with At(c, x, y, s):
        ink(c, [(-20, -128), (-34, -160), (0, -184), (34, -160), (20, -128)], col, d=(-6, -4), lw=6); ink(c, [(-w / 2, 0), (-w / 2 + 14, -118), (w / 2 - 14, -118), (w / 2, 0)], col, smooth=False, d=(-10, -8), lw=6, tone=False); put(c, name_, 0, -34, 58, PAPER if o == PAPER else PAPER, font='Anton')
    return w * s
PANS = dict(hl=430, y0=250, drop=330)
def scale(c, tilt, left, right=None, x=960, wob_=0, heads=True, s=1.0, k=1.0):
    """tilt 1: the left side is down, -1: the right side is down. left: [(name, colour, how far it has landed 0..1)]. right: fn(c, x, y) draws on the right pan."""
    a = -tilt * .20 + wob_; y0 = PANS['y0']; hl = PANS['hl']
    slab(c, x - 26, y0, x + 26, 930, COAL, d=(-9, 0), lw=7); ink(c, [(x - 210, 960), (x - 170, 905), (x + 170, 905), (x + 210, 960)], COAL, smooth=False, d=(-10, -8), lw=7)
    P = {}
    for sd in (-1, 1): P[sd] = (x + sd * hl * math.cos(a), y0 + sd * hl * math.sin(a))
    with At(c, x, y0, 1, a): ink(c, [(-hl - 26, -13), (0, -34), (hl + 26, -13), (hl + 26, 13), (0, 34), (-hl - 26, 13)], PAPER, smooth=False, d=(-6, -9), lw=7)
    disc(c, x, y0, 46, RED, lw=8); dot(c, x, y0, 14, PAPER)
    for sd in (-1, 1):
        px, py = P[sd]; by = py + PANS['drop']; w = 270
        for q in (-1, 1): line(c, [(px, py), (px + q * w * .92, by)], 5, PAPER)
        dot(c, px, py, 12, PAPER); ink(c, [(px - w, by), (px + w, by), (px + w * .72, by + 54), (px - w * .72, by + 54)], COAL, smooth=False, d=(-8, -8), lw=7)
        if sd == -1:
            rows = [left[i:i + 3] for i in range(0, len(left), 3)]; yy = by
            for r in rows:
                ws = [max(130, width(n, 58, 'Anton') + 56) * .62 for n, _, _ in r]; tot = sum(ws); xx = px - tot / 2; full = [lambda: 0]
                for (n, col, q), ww in zip(r, ws):
                    if q > 0: weight(c, xx + ww / 2, yy - (1 - min(1, q)) * 620, .60, n, col)
                    xx += ww
                yy -= 78 if all(q >= .99 for _, _, q in r) or len(r) == 3 else 78
        elif right: right(c, px, by)
    if heads: label(c, 'WHO BELIEVES IT', P[-1][0], P[-1][1] + PANS['drop'] + 104, 40); label(c, 'WHAT WE KNOW', P[1][0], P[1][1] + PANS['drop'] + 104, 40)
    return P

# ---------- the ant ----------
def ant(c, x, y, s=1.0, t=0, walk=1, flip=False, rot=0, carry=None, look=0, col=RED):
    """The witness. x, y: the ground under its middle. About 420 wide at s = 1."""
    with At(c, x, y, s, rot, (-s if flip else s)):
        def leg(i, far):
            ph = t * 13 * walk + i * 2.1 + (math.pi if far else 0); sw = math.sin(ph) * 26 * (walk > 0); lift = max(0, math.cos(ph)) * 22 * (walk > 0); bx = -28 + 32 * i; fx = bx + (-84, 0, 92)[i] + sw + (14 if far else 0); p = [(bx, -92), (bx + (-58, -6, 62)[i], -150 - (0 if far else 8)), (fx, -lift)]
            line(c, p, 17, INK if not far else INK); line(c, p, 9, col if not far else PAPER)
        [leg(i, True) for i in range(3)]
        ink(c, [(-70, -104), (-120, -152), (-190, -150), (-230, -104), (-196, -60), (-120, -58)], col, d=(-16, -12), lw=7); ink(c, [(-62, -100), (-40, -124), (30, -126), (54, -104), (30, -76), (-40, -76)], col, d=(-9, -8), lw=7)
        ink(c, [(58, -116), (80, -162), (130, -170), (168, -140), (164, -100), (120, -78), (78, -86)], col, d=(-12, -10), lw=7)
        dot(c, 128, -132, 17, PAPER); ring(c, 128, -132, 17, 4, INK); dot(c, 134 + look * 5, -132, 8, INK); line(c, [(150, -92), (178, -84), (172, -72)], 7, INK); q = math.sin(t * 5) * 8
        for k in (0, 1): p = [(116 + 22 * k, -166), (140 + 34 * k, -228 + q * (1 - 2 * k)), (196 + 34 * k, -236 + q)]; line(c, p, 14, INK, smooth=True); line(c, p, 6, col, smooth=True)
        [leg(i, False) for i in range(3)]
        if carry: carry(c, 200, -96)
def grain(c, x, y, r=26): ink(c, [(x - r, y - r * .5), (x, y - r), (x + r, y - r * .4), (x + r * .8, y + r * .7), (x - r * .7, y + r * .8)], PAPER, smooth=False, d=(-6, -5), lw=5)
def anthill(c, x, y, s=1.0, side=0, ruby=0, col=PAPER, sd=1, cut_=False):
    """An anthill on the ground y, 500 wide at s = 1. side: the second hole; ruby: a stone that looks out of it."""
    with At(c, x, y, s):
        r = random.Random(sd); ink(c, [(-270, 8), (-190, -70), (-96, -186), (-30, -226), (34, -224), (104, -180), (196, -66), (270, 8)], col, d=(-34, -16), lw=8); ink(c, [(-46, -216), (0, -236), (48, -214), (0, -198)], INK, d=None, rim=False, lw=4)
        for _ in range(34): u = r.uniform(-1, 1); v = r.uniform(0, 1); dot(c, u * (240 * v + 20), -200 * (1 - v) - 8 + 10 * v, r.uniform(2.5, 6), INK)
        if side: ink(c, [(64, -112), (96, -138), (134, -112), (126, -76), (84, -70)], INK, d=None, rim=False, lw=4); [line(c, [(98 + a * 40, -104 + b * 38), (98 + a * 66, -104 + b * 62)], 5, INK) for a, b in ((-1, -.4), (-.6, .9), (.9, .7), (1, -.5))]
        if ruby: gem(c, 100, -102, 27 * ruby, 'ruby', .4)
def prints(c, pts, s=1.0, col=INK, k=1.0):
    """A line of boot prints. pts: a polyline."""
    P = along(pts, max(2, int(sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])) / (74 * s))))
    for i, (p, q) in enumerate(zip(P, P[1:])):
        if i / len(P) > k: break
        an = math.atan2(q[1] - p[1], q[0] - p[0])
        with At(c, p[0], p[1], s, an): sy = 20 * (-1) ** i; ink(c, [(-6, sy - 11), (22, sy - 14), (34, sy), (22, sy + 14), (-6, sy + 11)], col, d=None, lw=2, rim=False, line=col); ink(c, [(-26, sy - 9), (-13, sy - 9), (-13, sy + 9), (-26, sy + 9)], col, d=None, lw=2, rim=False, line=col)

# ---------- the country ----------
def peak(c, x, y, s=1.0, col=INK, rim=PAPER): ink(c, [(x - 420 * s, y), (x - 170 * s, y - 190 * s), (x - 60 * s, y - 300 * s), (x + 50 * s, y - 296 * s), (x + 160 * s, y - 180 * s), (x + 420 * s, y)], col, smooth=False, d=(-22, -10), lw=6)
def mesa(c, y=700, sky='night', t=0, sd=3, bushes=True, top=None):
    """The empty hill: a flat top with a lone cone behind it."""
    if sky == 'night': rect(c, 0, 0, W, H, INK); halftone(c, ('mesasky', y), lambda X, Y: .55 * np.clip((Y - y + 420) / 460, 0, 1) * (Y < y + 60), PAPER); stars(c)
    else: day(c, (1530, 230))
    d_ = sky != 'night'; peak(c, 1330, y + 6, 1.0, COAL if d_ else INK); peak(c, 380, y + 6, .42, COAL if d_ else INK)
    ink(c, [(-60, H + 40), (-60, y + 10), (420, y - 6), (980, y + 8), (1500, y - 4), (W + 60, y + 8), (W + 60, H + 40)], PAPER if d_ else COAL, smooth=False, d=(-4, -16), lw=8); r = random.Random(sd); o = INK if d_ else PAPER
    for _ in range(26): a, b = r.uniform(0, W), r.uniform(y + 40, H); l = r.uniform(30, 120); line(c, [(a, b), (a + l, b + r.uniform(-5, 5))], 4, o, a=.8)
    if bushes: [bush(c, r.uniform(0, W), r.uniform(y + 60, H - 30), r.uniform(.6, 1.1), o) for _ in range(9)]
def bush(c, x, y, s, col): [line(c, [(x, y), (x + math.cos(a) * 44 * s, y + math.sin(a) * 40 * s)], 5 * s, col) for a in (-2.8, -2.3, -1.9, -1.5, -1.1, -.7, -.3)]
def horse(c, x, y, s=1.0, t=0, go=1.0, rider=None, col=COAL, icy=False, flip=False, low=False):
    """A horse with somebody on it, from the side, 420 wide. y: the ground."""
    with At(c, x, y - 7 * abs(math.sin(t * 7)) * go * s, s, 0, -s if flip else s):
        for i, bx in enumerate((-128, -96, 92, 122)):
            ph = t * 7 + (0, math.pi, math.pi * .5, math.pi * 1.5)[i]; sw = math.sin(ph) * 34 * go; kx = bx + sw * .6; ky = -92 - max(0, math.cos(ph)) * 16 * go; fx = bx + sw * 1.1 - max(0, math.cos(ph)) * 20 * go
            ink(c, [(bx - 24, -190), (bx + 24, -190), (kx + 15, ky), (fx + 13, -12), (fx - 13, -12), (kx - 15, ky)], INK if i % 2 else col, smooth=False, d=(-7, 0), lw=5); ink(c, [(fx - 15, 0), (fx - 13, -20), (fx + 13, -20), (fx + 24, 0)], INK, smooth=False, d=None, lw=4)
            if icy: [flat(c, [(fx - 18 + 12 * q, -96), (fx - 8 + 12 * q, -96), (fx - 13 + 12 * q, -40 - 14 * (q % 2))], PAPER) for q in range(3)]
        q = math.sin(t * 2.2 + 1) * 10; line(c, [(-176, -250), (-226, -210 + q), (-214, -110 + q)], 30, PAPER, smooth=True); line(c, [(-176, -250), (-226, -210 + q), (-214, -110 + q)], 20, INK, smooth=True)
        ink(c, [(-180, -250), (-120, -286), (0, -268), (100, -288), (160, -250), (150, -180), (60, -160), (-90, -164), (-168, -190)], col, d=(-16, -14), lw=7)
        n = math.sin(t * 7) * 6 * go + (60 if low else 0); ink(c, [(96, -276), (176, -372 + n), (206, -424 + n), (222, -390 + n), (290, -340 + n), (300, -306 + n), (262, -300 + n), (212, -322 + n), (172, -210)], col, d=(-14, -10), lw=7); dot(c, 226, -368 + n, 6, PAPER); line(c, [(108, -290), (168, -384 + n), (200, -418 + n)], 16, INK, smooth=True)
        line(c, [(276, -320 + n), (150, -300), (60, -330)], 5, RED)
        if rider: rider_(c, 0, -262, rider, t)
def rider_(c, x, y, who, t):
    o = dict(WHO[who]); coat = o.get('coat', INK); hd = {k: v for k, v in o.items() if k in ('hat', 'hatcol', 'band', 'tash', 'beard', 'specs', 'hair_', 'hair', 'eyes', 'shadow')}
    c.save(); c.translate(x, y); ink(c, [(-60, -10), (34, -14), (50, 70), (72, 120), (24, 132), (-10, 60)], coat if dark(coat) else INK, d=(-8, -6), lw=6); ink(c, [(-64, 0), (-74, -110), (-48, -186), (34, -186), (56, -110), (40, 0)], coat, d=(-13, -8), lw=6); head(c, -6, -262, 58, look=.8, **hd); limb(c, 24, -150, 24, 50, 62, 34, coat, 1, d=(-6, -5), lw=5); c.restore()

# ---------- people ----------
WHO = dict(arnold=dict(hat='fedora', band=RED, coat=COAL, beard=True, tash=True), slack=dict(hat='fedora', hatcol=PAPER, band=INK, coat=PAPER, beard=True, belt=False), roberts=dict(hat=None, coat=INK, tie=RED, tash=True, belt=False, hair_='x', eyes='dot'),
 ralston=dict(hat='bowler', band=RED, coat=COAL, tie=INK, beard=True, belt=False, eyes='dot'), harp=dict(hat='top', band=PAPER, coat=INK, tie=RED, tash=True, belt=False, eyes='dot', shadow=False), tiff=dict(hat=None, coat=INK, tie=INK, belt=False, hair_='x', specs=True, tash=True, eyes='dot'),
 gen1=dict(hat='kepi', band=RED, coat=COAL, buttons=True, belt=True, collar=False, tash=True, eyes='dot'), gen2=dict(hat='kepi', band=PAPER, coat=INK, buttons=True, belt=False, collar=False, tash=True, eyes='slit'), greeley=dict(hat='top', hatcol=PAPER, band=INK, coat=PAPER, belt=False, specs=True, eyes='dot', shadow=False, beard=True),
 janin=dict(hat='bowler', band=PAPER, coat=PAPER, tie=RED, belt=False, tash=True, eyes='dot'), rubery=dict(hat='cap', hatcol=PAPER, coat=INK, tie=RED, belt=False, eyes='dot'), king=dict(hat='fedora', hatcol=PAPER, band=RED, coat=PAPER, beard=True, belt=True, shadow=False, eyes='dot'), emmons=dict(hat='cap', coat=COAL, specs=True, tash=True, eyes='dot', belt=True),
 wilson=dict(hat='fedora', hatcol=COAL, band=PAPER, coat=INK, beard=True, eyes='slit'), berry=dict(hat='bowler', band=RED, coat=COAL, tie=PAPER, tash=True, belt=False, eyes='slit'), keller=dict(hat=None, coat=COAL, tie=RED, belt=False, specs=True, eyes='dot', hair_='x'), director=dict(hat='top', band=RED, coat=INK, tie=PAPER, belt=False, eyes='dot', shadow=False, tash=True))
def who(c, name, x, y, s, **k): o = dict(WHO[name]); o.update(k); return person(c, x, y, s, **o)
def bust(c, name, x, y, r, **k):
    """Head and shoulders, big. x, y: the middle of the face."""
    q = r / 96 * 1000 / 1000; return who(c, name, x, y + r / .096 * .838, r / .096, **k)
def bubble(c, x, y, w, h, tip, col=PAPER):
    ink(c, [(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], col, smooth=False, d=None, lw=8); m = clamp(tip[0], x - w / 2 + 60, x + w / 2 - 60); s = 1 if tip[1] > y else -1; flat(c, [(m - 34, y + s * (h / 2 - 5)), (m + 34, y + s * (h / 2 - 5)), tip], col); line(c, [(m - 34, y + s * h / 2), tip, (m + 34, y + s * h / 2)], 8, INK)
def lamp(c, x, y=0, l=170): line(c, [(x, y), (x, y + l)], 6, PAPER); ink(c, [(x - 90, y + l + 60), (x - 40, y + l), (x + 40, y + l), (x + 90, y + l + 60)], RED, smooth=False, d=(-10, -6)); dot(c, x, y + l + 70, 22, PAPER)
def table(c, x, y, w, h=170, col=COAL): slab(c, x - w / 2, y, x + w / 2, y + 40, col, d=(-10, -9), lw=7); [slab(c, x + k * w * .42 - 22, y + 40, x + k * w * .42 + 22, y + 40 + h, col, d=(-8, 0), lw=6) for k in (-1, 1)]
# ---------- maps ----------
USA = [(200, 250), (330, 215), (700, 225), (1010, 230), (1130, 300), (1250, 290), (1380, 350), (1500, 270), (1600, 215), (1660, 260), (1600, 350), (1560, 440), (1500, 540), (1480, 620), (1560, 780), (1510, 830), (1430, 700), (1290, 700), (1180, 730), (1080, 850), (960, 740), (800, 720), (620, 690), (440, 680), (330, 600), (240, 500), (180, 380)]
SF, NY, RAW, BRI, FIELD, KY, BOS, NM = (252, 505), (1548, 372), (762, 400), (640, 410), (700, 440), (1300, 520), (1615, 318), (700, 640)
def usa(c, col=COAL): rect(c, 0, 0, W, H, INK); [line(c, [(0, y), (W, y)], 2, PAPER, a=.13) for y in range(0, H, 60)]; [line(c, [(x, 0), (x, H)], 2, PAPER, a=.13) for x in range(0, W, 60)]; ink(c, USA, col, d=(-12, -12), lw=7, tone=False)
def pin(c, p, s, side=1, k=1, col=RED, dy=0): (dot(c, *p, 17 * k, INK), dot(c, *p, 12 * k, col), label(c, s, p[0] + side * (width(s, 38) / 2 + 50), p[1] + dy, 38) if s and k > .5 else None) if k > 0 else None
def loco(c, x, y, s=1.0, t=0, cars=3, flip=False):
    """A steam train from the side, moving to the right. y: the rails."""
    with At(c, x, y, s, 0, -s if flip else s):
        for i in range(cars):
            a = -560 - 430 * i; slab(c, a - 200, -210, a + 200, -40, COAL, d=(-9, -8), lw=6); slab(c, a - 212, -236, a + 212, -206, INK, d=(-6, -6), lw=5); [rect(c, a - 168 + 70 * k, -180, a - 124 + 70 * k, -112, PAPER) for k in range(5)]; [disc(c, a + k * 130, -26, 27, INK, lw=6) for k in (-1, 1)]; line(c, [(a + 200, -56), (a + 232, -56)], 10, PAPER)
        slab(c, -330, -230, -170, -44, COAL, d=(-9, -8), lw=6); slab(c, -350, -262, -150, -226, INK, d=(-6, -6), lw=5); rect(c, -290, -200, -220, -130, PAPER); slab(c, -180, -180, 130, -64, INK, d=(-9, -16), lw=6); slab(c, 60, -262, 96, -176, INK, d=(-7, 0), lw=5); ink(c, [(34, -306), (122, -306), (104, -258), (52, -258)], RED, smooth=False, d=(-7, -6), lw=5); disc(c, -40, -190, 28, COAL, lw=5); disc(c, 136, -122, 60, COAL, lw=6); dot(c, 170, -196, 18, GOLD); flat(c, [(150, -44), (236, 0), (150, 0)], PAPER)
        for wx, r in ((-250, 46), (-140, 46), (-30, 46), (80, 32)): disc(c, wx, -r + 2, r, INK, lw=7); [line(c, [(wx, -r + 2), (wx + math.cos(t * 9 + q * 1.57) * r * .8, -r + 2 + math.sin(t * 9 + q * 1.57) * r * .8)], 5, PAPER) for q in range(4)]
        q = math.sin(t * 9) * 26; line(c, [(-250 + math.cos(t * 9) * 26, -44 + q), (-30 + math.cos(t * 9) * 26, -44 + q)], 11, RED)
        for i in range(6): u = (t * .9 + i / 6) % 1; dot(c, 78 - 520 * u, -330 - 130 * u ** .7 + 14 * math.sin(i * 3 + t), 20 + 58 * u, PAPER, 1 - u * .1); dot(c, 86 - 520 * u, -322 - 130 * u ** .7 + 14 * math.sin(i * 3 + t), (20 + 58 * u) * .74, INK, 1)
def news(c, x, y, w, h, title, head_, rot=0, k=1.0):
    with At(c, x, y, k, rot): sheet(c, 0, 0, w, h); put(c, title, 0, -h / 2 + 62, 42); rect(c, -w / 2 + 30, -h / 2 + 80, w / 2 - 30, -h / 2 + 87, INK); sz = min(190, 190 * (w - 80) / width(head_, 190, 'Anton')); put(c, head_, 0, -h / 2 + 110 + sz * .95, sz, RED, font='Anton'); y0 = -h / 2 + 150 + sz; [typed_lines(c, -w / 2 + 34 + i * (w - 60) / 3, y0, (w - 60) / 3 - 24, int((h / 2 - 30 - y0) / 26), 26, 7, sd=i + 2) for i in range(3)]
