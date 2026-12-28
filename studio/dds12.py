"""Dusty Disasters DS12: the butter fire of Madison, Wisconsin, 1991. The butter goes downhill, from the freezer to the last place there is, and the question is who will ever eat it. A table is laid in the cold; the chair stays empty until the end.
python3 dds12.py sheet all | sheet 3,4 .2,.6 | render out.mp4 [t0 t1] | info"""
import sys
import dd_kit as K
from dd_kit import *
G = .06
PLAN = [('hook', 0, .24), ('gov', G, .22), ('fork', G, .24), ('fight', G, .24), ('down', G, .22), ('bear', G, .24), ('where', G, .22), ('plant', G, .24), ('end', G, .95)]
L, TOTAL = timeline('dds12', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, gov, fork, fight, down, bearl, where, plant, end = [L[k] for k, _, _ in PLAN]
def A(o, w, n=0): return [a for q, a, _ in o.words if q.lower().strip('.,!?') == w.lower()][n]
BUT, BUT2, BUT3, MELT, ICE, ICE2, ICE3, STEEL, STEEL2, BLUE, BLUE2, RED, EMBER, GOLD, SMOKE, SMOKE2, GRASS, GRASS2, DIRT, DIRT2, WATER, WATER2, COAL, TURN, TURN2, LIME, WOOD, WOOD2, PINK, TILE, DUSK, DUSK2, MINT, VIO, GREY = [rgb(x) for x in ('F7DC6B', 'E9BF45', 'FFEFA8', 'F2C53D', 'DDEEF3', 'B4D3DF', '86AFC2', 'C9CED2', '8D969E', '2F6DB5', '1F4A80', 'D2402F', 'F08A2C', 'FFC93C', '6A6570', '47434F', '86A95A', '5F8242', 'A87C50', '7C5836', '5AA6BE', '3A7F9A', '26262C', '3A3F4A', 'F4E04D', '9CC35A', 'B27B45', '74502D', 'EFA3A0', 'E7E2D3', 'E9A06C', '5B4A6B', '9AD1BE', '8C6FA8', 'A4A5A8')]
def popk(t, a, d=.22, k=1.8): return max(.06, out_back(clamp((t - a) / d), k)) if t >= a else 0
def dot(c, *a, **k): c.new_path(); K.dot(c, *a, **k)
def tag(c, s, x, y, size, k=1, paper=CREAM, col=NAVY, rot=0): label(c, s, x, y, size * k, paper, col, rot, 26, 1.4) if k else None
# ---------- butter ----------
def stick(c, x, y, s, rot=0, melt=0, wrap=True):
    """A stick of butter, a little from above."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); cut(c, [(-150, -40), (-110, -84), (190, -84), (150, -40)], BUT3, sh=1, sd=2); cut(c, [(150, -40), (190, -84), (190, 12), (150, 60)], BUT2, sh=.6, sd=3); slab(c, -150, -40, 150, 60, BUT, sh=.8, sd=4)
    if wrap: cut(c, [(20, -42), (40, -52), (60, -42), (80, -52), (100, -42), (124, -52), (152, -42), (152, 62), (20, 62)], CREAM, sh=.4, sd=5); [line(c, [(q, 34), (q, 58)], 4, BLUE) for q in (52, 84, 116)]; ink(c, 'BUTTER', 86, 18, 34, BLUE)
    if melt: cut(c, [(-190, 60), (-170, 44), (170, 44), (200, 62), (150, 62 + 60 * melt), (120, 62 + 20 * melt), (40, 62 + 74 * melt), (0, 62 + 24 * melt), (-90, 62 + 90 * melt), (-130, 62 + 20 * melt)], MELT, sh=.5, smooth=True, sd=6)
    c.restore()
def crate(c, x, y, s, k=0): c.save(); c.translate(x, y); c.scale(s, s); slab(c, -100, -110, 100, 0, (BUT, BUT3, BUT2)[k % 3], sh=.8, sd=k % 5); slab(c, -102, -66, 102, -44, BLUE, sh=0, sd=3) if k % 4 == 0 else None; ink(c, 'BUTTER', 0, -18 if k % 4 == 0 else -40, 40, BLUE2); c.restore()
def flow(c, pts, w, t, col=MELT, n=9, rate=.5):
    """A river of butter along any points, with shine that drifts down it and a few sticks. w: width at each point."""
    m = len(pts); nrm = []
    for i in range(m): a = pts[max(0, i - 1)]; b = pts[min(m - 1, i + 1)]; d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; nrm.append((-(b[1] - a[1]) / d, (b[0] - a[0]) / d))
    L_ = [(p[0] + n_[0] * q / 2, p[1] + n_[1] * q / 2) for p, n_, q in zip(pts, nrm, w)]; R_ = [(p[0] - n_[0] * q / 2, p[1] - n_[1] * q / 2) for p, n_, q in zip(pts, nrm, w)]
    cut(c, L_ + R_[::-1], shade(col, .22), sh=1, jit=3, sd=2); I = lambda f: [(p[0] + n_[0] * q * f, p[1] + n_[1] * q * f) for p, n_, q in zip(pts, nrm, w)]; cut(c, I(.42) + I(-.42)[::-1], col, sh=0, jit=2, sd=3)
    for i in range(n):
        u = (t * rate + i * .618) % 1 * (m - 1.001); j = int(u); f = u - j; p = [lerp(pts[j][z], pts[j + 1][z], f) for z in (0, 1)]; n_ = nrm[j]; q = lerp(w[j], w[j + 1], f); o = (((i * 7) % 5) / 5 - .4) * .7 * q; g = math.atan2(pts[j + 1][1] - pts[j][1], pts[j + 1][0] - pts[j][0]); x, y = p[0] + n_[0] * o, p[1] + n_[1] * o; s = q / 300; disc(c, x, y, 62 * s, BUT3, 13, ry=14 * s, rot=g, sh=0, edge=0, sd=i)
def pool(c, y, t, col=MELT, sh=1): ridge(c, y, shade(col, .2), 9, 330, t * 1.6, sd=3, sh=sh); ridge(c, y + 22, col, 9, 330, t * 1.6 + .4, sd=4, sh=0); [disc(c, (90 + 230 * i + 40 * t) % 1200 - 60, y + 90 + 70 * (i % 3), 74, BUT3, 14, ry=13, sh=0, edge=0, sd=i) for i in range(6)]
def flame(c, x, y, s, t, k=0, cols=(RED, EMBER, GOLD)):
    for i, (col, w) in enumerate(zip(cols, (1, .72, .42))): h = 280 * w * s * (1 + .13 * math.sin(t * 17 + k + i)); q = 84 * w * s; sw = 24 * s * math.sin(t * 11 + k * 2 + i); cut(c, [(x - q, y), (x - q * 1.1, y - h * .34), (x - q * .5, y - h * .55), (x + sw, y - h), (x + q * .45, y - h * .60), (x + q * .8, y - h * .72), (x + q * 1.1, y - h * .3), (x + q, y)], col, sh=.6, jit=2, sd=k * 5 + i)
def smoke(c, x, y, t, n=6, s=1, col=SMOKE):
    for i in range(n): z = (t * .35 + i / n) % 1; disc(c, x + 60 * math.sin(i * 2 + t) * s + 160 * z * s, y - 620 * z * s, (50 + 110 * z) * s, shade(col, -.10 * (i % 3)), 13, sh=.5 * (1 - z), sd=i)
# ---------- the bear of the sign ----------
def bear(c, x, y, s, mood='flat', look=(0, 0), scarf=BLUE, blink=False, arms=None):
    """A polar bear, sitting. x, y: the seat, s: 1 is about 420 high. Our own bear, not the one of the real sign."""
    c.save(); c.translate(x, y); c.scale(s, s); W_ = rgb('F6F7F2'); W2 = rgb('DCE3E2')
    [cut(c, [(a * 60, -40), (a * 170, -60), (a * 186, -10), (a * 60, 6)], W2, sh=.7, sd=2) for a in (-1, 1)]; [disc(c, a * 176, -34, 40, W_, 12, sh=.5) for a in (-1, 1)]; cut(c, [(-96, -240), (96, -240), (140, -120), (126, 0), (-126, 0), (-140, -120)], W_, sh=1, sd=3)
    for a in (-1, 1):
        ang = (arms or (20, 20))[a > 0]; q = math.radians(ang); hx, hy = a * (92 + 150 * math.sin(q)), -200 + 150 * math.cos(q); strip(c, a * 92, -200, hx, hy, 66, W2, 56, sh=.7, sd=4); disc(c, hx, hy, 34, W_, 11, sh=.4)
    [disc(c, a * 78, -404, 34, W2, 11, sh=.5) for a in (-1, 1)]; [disc(c, a * 78, -402, 17, PINK, 9, sh=0) for a in (-1, 1)]; cut(c, [(-108, -300), (-96, -386), (-44, -424), (44, -424), (96, -386), (108, -300), (70, -236), (-70, -236)], W_, sh=.9, sd=5); lx, ly = look[0] * 12, look[1] * 9; disc(c, lx * .7, -284 + ly * .5, 58, W2, 14, ry=44, sh=.4)
    disc(c, lx, -308 + ly, 22, COAL, 10, ry=15, sh=.2)
    for a in (-1, 1):
        if blink: line(c, [(a * 46 + lx - 12, -346 + ly), (a * 46 + lx + 12, -346 + ly)], 6, COAL)
        else: dot(c, a * 46 + lx, -346 + ly, 11, COAL)
        if mood == 'worried': line(c, [(a * 46 + lx - 16, -378 + ly + a * -6), (a * 46 + lx + 16, -378 + ly + a * 6)], 7, GREY)
    if mood == 'smile': c.new_path(); c.arc(lx, -288 + ly, 22, .4, math.pi - .4); c.set_source_rgb(*COAL); c.set_line_width(6); c.stroke()
    elif mood in ('worried', 'frown'): c.new_path(); c.arc(lx, -248 + ly, 18, math.pi + .5, 2 * math.pi - .5); c.set_source_rgb(*COAL); c.set_line_width(6); c.stroke()
    elif mood == 'o': disc(c, lx, -266 + ly, 12, COAL, 10, sh=0)
    else: line(c, [(lx - 14, -266 + ly), (lx + 14, -266 + ly)], 6, COAL)
    cut(c, [(-86, -250), (86, -250), (96, -212), (-96, -212)], scarf, sh=.6, sd=6); cut(c, [(30, -220), (70, -220), (78, -110), (36, -110)], scarf, sh=.6, sd=7); [line(c, [(q, -110), (q, -96)], 5, scarf) for q in (42, 56, 70)]; c.restore()
def depot(c, x, y, s, t=0, bearm='flat', look=(0, 0), hole=False, w=900, sign=True):
    """The cold store: a big blank box with ribs. x, y: the middle of its foot."""
    c.save(); c.translate(x, y); c.scale(s, s); slab(c, -w / 2, -430, w / 2, 0, STEEL, sh=1.6, sd=2, tex='lines'); slab(c, -w / 2 - 16, -462, w / 2 + 16, -424, BLUE, sh=.8, sd=3); [slab(c, q - 75, -210, q + 75, 0, STEEL2, sh=.3, sd=4) for q in (-w * .32, w * .32)]; [line(c, [(q - 70, -210 + 42 * j), (q + 70, -210 + 42 * j)], 4, STEEL) for q in (-w * .32, w * .32) for j in range(1, 5)]
    if hole: cut(c, [(-130, 0), (-150, -120), (-100, -250), (-40, -220), (10, -300), (80, -240), (140, -270), (150, -100), (170, 0)], COAL, sh=.1, sd=5)
    if sign: slab(c, -210, -560, 210, -440, CREAM, sh=1, sd=6); ink(c, 'COLD STORAGE', 0, -472, 72, BLUE2); bear(c, 0, -548, .62, bearm, look)
    c.restore()
# ---------- people ----------
def fire(c, x, y, s, k=0, legless=False, **f):
    """A firefighter: long coat with bright stripes, a helmet with a brim."""
    f.setdefault('mouth', 'flat'); h = doll(c, x, y, s, skin=SKINS[(0, 2, 4, 1)[k % 4]], coat=TURN, legs=TURN, shirt=TURN2, hair=('short', 'short', 'bun', 'rim')[k % 4], haircol=(BROWN, COAL, rgb('B9763A'), COAL)[k % 4], legless=legless, tash=k % 4 == 3, **f); q = s / 1000; c.save(); c.translate(x, y); c.rotate(f.get('lean', 0)); [slab(c, -a * q, b * q, a * q, (b + 32) * q, TURN2, sh=0, sd=3) for a, b in ((130, -470), (124, -350))]
    q *= 1.18; fy = -790 * s / 1000; cut(c, [(-94 * q, fy - 66 * q), (-84 * q, fy - 124 * q), (-36 * q, fy - 160 * q), (36 * q, fy - 160 * q), (84 * q, fy - 124 * q), (94 * q, fy - 66 * q)], RED, sh=.6, sd=4); cut(c, [(-134 * q, fy - 58 * q), (-90 * q, fy - 82 * q), (90 * q, fy - 82 * q), (134 * q, fy - 58 * q)], shade(RED, .2), sh=.6, sd=5); cut(c, [(-30 * q, fy - 84 * q), (-34 * q, fy - 142 * q), (0, fy - 158 * q), (34 * q, fy - 142 * q), (30 * q, fy - 84 * q)], GOLD, sh=.4, sd=6); c.restore(); return h
def bug(c, x, y, s, t, i=0, mood='smile', bib=False, belly=0, col=None, fork=False):
    """One of the bacteria: a soft bean with hairs and no manners. y: its foot."""
    col = col or (MINT, PINK, VIO, LIME, ICE3)[i % 5]; w, h = 92 + 60 * belly, 130 + 20 * belly; b = 6 * math.sin(t * 7 + i * 1.7); c.save(); c.translate(x, y); c.scale(s, s); r = random.Random(i)
    [line(c, [(w * .92 * math.cos(a), -h + h * .96 * math.sin(a) + b), ((w + 34) * math.cos(a + .1 * math.sin(t * 9 + z)), -h + (h + 32) * math.sin(a + .1 * math.sin(t * 9 + z)) + b)], 8, shade(col, .28)) for z in range(12) for a in (z * .5236 + .2,)]
    disc(c, 0, -h + b, w, col, 20, ry=h, sh=1, sd=i + 2); [disc(c, *p, 15, shade(col, .16), 9, sh=0, edge=0, sd=9) for p in ((-w * .5, -h * .55 + b), (w * .55, -h * .8 + b), (w * .3, -h * .3 + b))]; ey = -h * 1.36 + b
    for a in (-1, 1): dot(c, a * 32, ey, 22, WHITE); (line(c, [(a * 32 - 15, ey), (a * 32 + 15, ey)], 6, COAL) if mood == 'full' else dot(c, a * 32 + 4, ey + (8 if fork else 2), 11, COAL))
    my = ey + 48
    if mood == 'open': disc(c, 0, my + 6, 30, rgb('5A1F1A'), 13, ry=26 + 8 * math.sin(t * 14 + i), sh=0); box(c, 0, my - 12, 34, 10, WHITE, sh=0, edge=0, jit=0)
    elif mood == 'o': disc(c, 0, my + 4, 15, rgb('5A1F1A'), 11, sh=0)
    elif mood == 'full': c.new_path(); c.arc(0, my - 14, 24, .3, math.pi - .3); c.set_source_rgb(*COAL); c.set_line_width(7); c.stroke()
    else: c.new_path(); c.arc(0, my - 16, 26, .4, math.pi - .4); c.set_source_rgb(*COAL); c.set_line_width(7); c.stroke()
    if bib: cut(c, [(-50, my + 40), (50, my + 40), (34, my + 116), (0, my + 132), (-34, my + 116)], CREAM, sh=.5, sd=7); [line(c, [(q, my + 46), (q * .7, my + 108)], 5, RED) for q in (-28, 0, 28)]
    c.restore()
def plate(c, x, y, s, n=1, food='but'): disc(c, x, y, 120 * s, WHITE, 24, ry=34 * s, sh=1, sd=3); disc(c, x, y - 3 * s, 84 * s, TILE, 20, ry=20 * s, sh=0, sd=4); [stick(c, x - 6 * s + 8 * s * (j % 2), y - 34 * s - 76 * s * j, .62 * s, 0, wrap=False) for j in range(n)] if food == 'but' else [disc(c, x + a * s, y - 12 * s, 22 * s, col, 9, sh=.5) for a, col in ((-36, WOOD), (2, GRASS2), (36, DIRT2))]
def table(c, t, u=.4, who=None, cold=True, glass_=True):
    """Laid for one. The chair is empty, for now."""
    sheet(c, ICE2 if cold else MINT, 'dots'); [slab(c, 90 + 230 * i, -60, 130 + 230 * i, 1200, shade(ICE2, .10) if cold else shade(MINT, .10), sh=.2, sd=i) for i in range(5)]; slab(c, -60, 1160, W + 60, H + 60, ICE3 if cold else shade(MINT, .3), sh=.6, sd=2); slab(c, 390, 560, 690, 1120, WOOD2, sh=1, sd=3); slab(c, 424, 600, 656, 1100, WOOD, sh=.2, sd=4)
    if who is not None: bug(c, 540, 1130, 1.62, t, 0, who, bib=True, fork=False)
    slab(c, 90, 1090, 990, 1140, CREAM, sh=1.6, sd=5); cut(c, [(90, 1130), (990, 1130), (960, 1290), (850, 1250), (740, 1296), (620, 1250), (500, 1296), (380, 1250), (250, 1296), (130, 1256)], CREAM, sh=1, sd=6, tex='grid'); disc(c, 540, 1080, 190, WHITE, 26, ry=36, sh=1, sd=7); stick(c, 530, 1040, .86); [strip(c, x, 1096, x, 990, 14, STEEL2, sh=.6) for x in (300, 780)]; cut(c, [(284, 1000), (284, 940), (294, 976), (300, 936), (306, 976), (316, 940), (316, 1000)], STEEL2, sh=.5, sd=8); cut(c, [(772, 1000), (772, 930), (794, 950), (790, 1000)], STEEL2, sh=.5, sd=9)
    if glass_: hourglass(c, 900, 1010, .56, u, sand=BUT2)
# ---------- the frame: the paper of a stick of butter ----------
_stage = K.stage
def wrapper(c, **k):
    """Spoon marks down both sides, as on the paper of an American stick of butter."""
    _stage(c, **k)
    for i in range(1, 8):
        y = i * H / 8
        for a, b in ((0, 34), (W - 34, W)): line(c, [(a, y), (b, y)], 6, BLUE)
        c.save(); c.translate(27, y + H / 16 - 120 + 76); c.rotate(-math.pi / 2); ink(c, f'{i} TBSP', 0, 0, 25, BLUE, 'c'); c.restore(); c.save(); c.translate(W - 27, y + H / 16 - 44); c.rotate(math.pi / 2); ink(c, f'{i} TBSP', 0, 0, 25, BLUE, 'c'); c.restore()
K.stage = wrapper
# ---------- the shots ----------
def burning(c, t, k=1): [flame(c, x, 720 + 10 * (i % 2), (1.5 + .5 * (i % 2)) * k, t, i) for i, x in enumerate((130, 290, 800, 950))]
def s_fire(c, t, u, d):
    """A freezer on fire, and a river out of its side."""
    sheet(c, DUSK, 'dots'); smoke(c, 220, 640, t, 6, 1.0, SMOKE2); smoke(c, 860, 640, t + 1, 6, 1.0, SMOKE2); burning(c, t); depot(c, 540, 1110, 1.0, t, 'worried', (.6 * math.sin(t * 2.2), .4), hole=True); slab(c, -60, 1105, W + 60, H + 60, GRASS2, sh=.6, sd=3); flow(c, [(540, 1010), (540, 1130), (500, 1260), (600, 1450), (520, 1700), (560, 2000)], [200, 250, 340, 470, 700, 900], t, rate=.4); flame(c, 430, 1080, .8, t, 7); flame(c, 660, 1085, .7, t, 9)
def s_river(c, t, u, d):
    """Down the street it comes."""
    sheet(c, DUSK, 'dots'); [slab(c, x - w / 2, 840 - h, x + w / 2, 860, col, sh=1, sd=i) for i, (x, w, h, col) in enumerate(((120, 230, 250, WOOD), (330, 170, 170, TILE), (780, 190, 190, MINT), (980, 220, 280, STEEL)))]; [cut(c, [(x - w / 2 - 16, 844 - h), (x, 740 - h), (x + w / 2 + 16, 844 - h)], col, sh=.8, sd=i) for i, (x, w, h, col) in enumerate(((120, 230, 250, DIRT2), (330, 170, 170, RED), (780, 190, 190, BLUE2), (980, 220, 280, COAL)))]; slab(c, -60, 850, W + 60, H + 60, GRASS2, sh=.6, sd=6); flow(c, [(545, 850), (560, 960), (520, 1120), (560, 1350), (540, 1650), (540, 2000)], [90, 190, 380, 640, 960, 1300], t, n=12, rate=.45); [stick(c, 540 + a * (60 + 260 * z), 900 + 900 * z, .35 + 1.0 * z, .25 * math.sin(t * 5 + i), wrap=True) for i, a in enumerate((-.6, .7, .1)) for z in ((t * .4 + i * .31) % 1,) if z < .55]; k = popk(t, A(hook, 'butter') - T('s_river')); tag(c, 'THAT IS BUTTER', 540, 420, 138, k, CREAM, RED, -.03)
def s_stack(c, t, u, d):
    """The government's larder."""
    tt = t + T('s_stack'); sheet(c, ICE3, 'dots'); a = gov.t0 + .1
    for i in range(56): x, y = 130 + 137 * (i % 7) - 0, 1330 - 74 * (i // 7) * 1.0; k = popk(tt, a + .030 * i, .12); crate(c, x, y - 0, .66 * k, i * 3 + i // 7) if k else None
    slab(c, -60, 1326, W + 60, H + 60, ICE2, sh=.8, sd=2); k = popk(tt, A(gov, 'more') + .1); tag(c, '10,000,000+ POUNDS', 540, 450, 114, k, CREAM, NAVY, -.02); k = popk(tt, A(gov, 'government')); tag(c, 'U.S. GOVERNMENT', 540, 620, 92, k, BLUE, CREAM, .02)
def cow(c, x, y, s, t, flip=False, look=0):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); [strip(c, a, -110, a + 6 * math.sin(t * 3 + a), 0, 40, WHITE, 34, sh=.5, sd=2) for a in (-130, -70, 80, 140)]; disc(c, 30, -120, 60, PINK, 12, ry=44, sh=.4); cut(c, [(-190, -290), (170, -300), (196, -130), (-180, -110)], WHITE, sh=1.1, sd=3); [cut(c, p, COAL, sh=0, sd=4) for p in ([(-120, -290), (-20, -294), (-40, -200), (-110, -190)], [(60, -240), (150, -250), (140, -150), (70, -160)])]; line(c, [(190, -280), (224, -190), (216 + 14 * math.sin(t * 6), -120)], 12, WHITE)
    c.translate(-210, -310); c.rotate(.06 * math.sin(t * 5)); [cut(c, [(a * 50, -50), (a * 116, -74), (a * 104, -28), (a * 54, -16)], COAL if a > 0 else WHITE, sh=.5, sd=5) for a in (-1, 1)]; cut(c, [(-56, -80), (56, -80), (50, 40), (-50, 40)], WHITE, sh=.9, sd=6); cut(c, [(0, -80), (56, -80), (52, 10), (10, -10)], COAL, sh=0, sd=7); disc(c, 0, 40, 60, PINK, 13, ry=38, sh=.5); [dot(c, a * 20, 40, 7, WOOD2) for a in (-1, 1)]; [dot(c, a * 28, -26, 10, WHITE if a > 0 else COAL) for a in (-1, 1)]; [dot(c, 29, -25, 5, COAL)]; c.restore()
def s_cows(c, t, u, d):
    """Far too good at it."""
    tt = t + T('s_cows'); sheet(c, ICE, 'dots'); disc(c, 860, 360, 90, GOLD, 22, sh=.8); ridge(c, 900, GRASS, 30, 700, 1, sd=2); slab(c, 600, 640, 850, 900, RED, sh=1, sd=3, tex='lines'); cut(c, [(570, 646), (640, 530), (810, 530), (880, 646)], COAL, sh=.9, sd=4); slab(c, 680, 760, 770, 900, CREAM, sh=.3, sd=5); ridge(c, 940, GRASS2, 14, 500, 2, sd=6)
    for i in range(3): cow(c, 360 + 330 * i - 40 * t, 1130 + 90 * (i % 2), .82, t + i)
    for i in range(3): z = (t * .9 + i * .33) % 1; stick(c, 150 + 330 * i, 1300 - 60 * abs(math.sin(z * 3.14)), .62, .1 * math.sin(t * 7 + i))
def s_toast(c, t, u, d):
    """One slice, for everybody."""
    tt = t + T('s_toast'); sheet(c, BLUE, 'grid'); disc(c, 540, 1250, 430, WHITE, 32, ry=96, sh=1.6, sd=2); disc(c, 540, 1240, 330, TILE, 28, ry=62, sh=0, sd=3); cut(c, [(330, 1230), (320, 1130), (370, 1090), (710, 1090), (760, 1130), (750, 1230)], WOOD, sh=1.2, sd=4); cut(c, [(356, 1214), (350, 1140), (386, 1110), (694, 1110), (730, 1140), (724, 1214)], rgb('E8C48A'), sh=0, sd=5); n = 7
    for i in range(n): k = popk(t, .06 + .13 * i, .16); stick(c, 530 + 16 * math.sin(i * 2.3) + 6 * i * .5 * math.sin(t * 4), 1060 - 104 * i, (1.12 - .06 * i) * k, .04 * math.sin(i * 3 + t * 4), wrap=i % 2 == 0) if k else None
def s_wait(c, t, u, d):
    """Laid for one."""
    table(c, t, .30 + .15 * u); r = random.Random(4); [box(c, r.uniform(60, 1020), (r.uniform(-60, 1200) + 60 * t) % 1240, 10, 10, WHITE, i + t, sh=.2, jit=.3) for i in range(26)]
def s_fork(c, t, u, d):
    """Blue flames from the floor, the man said."""
    sheet(c, ICE3, 'lines'); [crate(c, 130 + 137 * i, 1060 - 84 * j, .70, i * 3 + j) for j in range(5) for i in range(7) if not (j > 2 and 2 < i < 5)]; slab(c, -60, 1200, W + 60, H + 60, STEEL2, sh=.7, sd=2); [flame(c, 420 + 90 * i, 1330, .7 + .35 * (i % 2) + .5 * u, t, i, (BLUE, rgb('6FA8E0'), ICE)) for i in range(4)]; j = 5 * math.sin(t * 40); c.save(); c.translate(560 + j, 1290); slab(c, -300, -560, -262, -10, STEEL2, sh=1, sd=3); [slab(c, -470, -60 - 300 * z, -280, -36 - 300 * z, STEEL, sh=.8, sd=4) for z in (ease(u),)]; [strip(c, x, -120, x + 20, -480, 22, COAL, sh=.7) for x in (-190, 150)]; slab(c, -200, -500, 190, -470, COAL, sh=.8, sd=5); cut(c, [(-240, -30), (-240, -170), (-100, -190), (-60, -110), (60, -110), (80, -260), (240, -250), (260, -30)], EMBER, sh=1.4, sd=6); label(c, 'OUT OF ORDER', 60, -70, 44, CREAM, RED, -.04, 12); [(disc(c, x, -6, 58, COAL, 16, sh=.8), disc(c, x, -6, 24, STEEL, 11, sh=.2)) for x in (-160, 170)]; c.restore(); r = random.Random(int(t * 12)); [line(c, [(620, 1080), (620 + r.uniform(-230, 230), 1080 - r.uniform(40, 260)), (620 + r.uniform(-300, 300), 1080 - r.uniform(100, 380))], 8, WHITE) for _ in range(3)]
def s_dread(c, t, u, d):
    """The enemy."""
    sheet(c, DUSK2, 'dots'); [flame(c, 100 + 180 * i, 1240, 1.3 + .4 * (i % 2), t, i) for i in range(6)]; slab(c, -60, 1230, W + 60, H + 60, COAL, sh=.6, sd=2); stick(c, 500, 720 + 14 * math.sin(t * 3), 2.5, .03 * math.sin(t * 4)); [(dot(c, x, 740 + 14 * math.sin(t * 3), 30, WHITE), dot(c, x + 4, 750 + 14 * math.sin(t * 3), 15, COAL)) for x in (270, 400)]; [line(c, [(x - 40, 690 + s * 14 + 14 * math.sin(t * 3)), (x + 40, 690 - s * 14 + 14 * math.sin(t * 3))], 14, COAL) for x, s in ((270, -1), (400, 1))]; line(c, [(290, 830 + 14 * math.sin(t * 3)), (390, 830 + 14 * math.sin(t * 3))], 13, COAL); fire(c, 330, 1530, 560, 0, look=(.3, -1), mouth='o', brow=-1, armR=(30, 40), armL=(30, 40)); fire(c, 720, 1530, 540, 1, look=(-.3, -1), mouth='o', brow=-1, armR=(24, 30), armL=(24, 30))
def s_hot(c, t, u, d):
    """Hot."""
    sheet(c, RED, 'dots'); [flame(c, 70 + 190 * i, 1130, 2.0 + .7 * (i % 2) + .5 * u, t, i) for i in range(6)]; pool(c, 1080, t); [flame(c, 220 + 300 * i, 1190 + 40 * (i % 2), .9, t, i + 11) for i in range(3)]; tag(c, 'HOT', 540, 470, 250, popk(t, .05), CREAM, RED, -.04)
def s_spray(c, t, u, d):
    """Cold."""
    tt = t + T('s_spray'); sheet(c, ICE3, 'dots'); [flame(c, 780 + 130 * i, 1130, 1.5 * (1 - .5 * u), t, i) for i in range(3)]; pool(c, 1120, t); h = fire(c, 250, 1420, 900, 2, look=(.8, .1), brow=1, mouth='flat', armR=(80, 6), armL=(60, -20)); hx, hy = h[1]; strip(c, hx - 190, hy + 60, hx + 60, hy - 16, 50, COAL, 40, sh=1.1); strip(c, hx + 50, hy - 14, hx + 110, hy - 30, 56, GOLD, 40, sh=.9); [disc(c, lerp(hx + 110, 960, z) + 0, hy - 30 - 300 * z * (1 - z) + 260 * z * z + 26 * math.sin(i * 2.1) * z, 16 + 16 * z, (WHITE, ICE, WATER)[i % 3], 9, sh=.4, sd=i) for i in range(26) for z in ((t * 1.5 + i / 26) % 1,)]; tag(c, 'COLD', 590, 440, 230, popk(tt, A(fight, 'cold') - .05), CREAM, BLUE, .03)
def s_sets(c, t, u, d):
    """And now it is a floor."""
    sheet(c, ICE2, 'dots'); slab(c, -60, 1040, W + 60, H + 60, BUT2, sh=.8, sd=2); slab(c, -60, 1062, W + 60, H + 60, BUT, sh=0, sd=3); [line(c, [(x, 1100 + 90 * (i % 3)), (x + 120, 1090 + 90 * (i % 3))], 8, BUT2) for i, x in enumerate(range(60, 1000, 170))]; pull = abs(math.sin(t * 6)); y = 1050 - 60 * pull; cut(c, [(300, 1090), (300, 760), (520, 760), (530, 960), (700, 1010), (740, 1090)], RED, sh=1.2, sd=4); slab(c, 290, 740, 530, 800, TURN2, sh=.6, sd=5); cut(c, [(240, 1078), (320, 1030), (420, 1060), (560, 1036), (700, 1062), (800, 1082), (800, 1130), (240, 1130)], BUT, sh=.2, sd=6); strip(c, 420, 700 - 70 * pull, 430, 300 - 70 * pull, 150, TURN, 180, sh=1.2); strip(c, 420, 740 - 70 * pull, 420, 620 - 70 * pull, 110, WHITE, 120, sh=.8); disc(c, 440, 750 - 70 * pull, 74, WHITE, 13, ry=48, sh=.8); disc(c, 500, 760 - 70 * pull, 24, SKINS[0], 9, sh=.3); tag(c, 'SET', 760, 560, 200, popk(t, .12), CREAM, NAVY, .05)
def s_waist(c, t, u, d):
    """Up to here."""
    tt = t + T('s_waist'); sheet(c, DUSK, 'dots'); smoke(c, 200, 700, t, 5, .9, SMOKE2); [flame(c, 840 + 120 * i, 830, 1.0, t, i) for i in range(2)]; slab(c, 700, 690, 1140, 880, STEEL2, sh=1, sd=2, tex='lines'); [fire(c, x, y, s, k, look=(lk, .4), mouth=m, brow=-1, armL=(74, 20), armR=(74, 20)) for x, y, s, k, lk, m in ((250, 1560, 800, 1, .5, 'flat'), (820, 1560, 800, 3, -.5, 'frown'), (540, 1690, 900, 0, 0, 'flat'))]; pool(c, 1210, t * .3); stick(c, 300, 1330, .5, .1); k = popk(tt, A(fight, 'waists') - .1); tag(c, 'WAIST DEEP', 540, 420, 160, k, CREAM, NAVY, -.03)
def hill(c, t, y0=0, prog=1.0, dams=0, rain=False, fish='worried'):
    """The whole way down: store, street, creek, lake."""
    sheet(c, DUSK if not rain else ICE3, 'dots'); cut(c, [(-60, 620), (330, 640), (520, 820), (700, 1030), (W + 60, 1100), (W + 60, H + 60), (-60, H + 60)], GRASS, sh=1, sd=2, tex='salt'); depot(c, 190, 640, .36, t, 'worried', (.8, .6), True); cut(c, [(560, H + 60), (590, 1290), (700, 1210), (W + 60, 1200), (W + 60, H + 60)], WATER, sh=.4, sd=3)
    P = [(190, 620), (300, 680), (380, 800), (520, 900), (600, 1040), (740, 1130), (800, 1185)]; W_ = [60, 80, 86, 92, 96, 104, 90]
    cut(c, [(540, 870), (600, 860), (690, 1030), (900, 1200), (800, 1230), (640, 1080), (560, 960)], WATER2, sh=.3, sd=4); n = max(2, int(2 + (len(P) - 2) * clamp(prog))); flow(c, P[:n], W_[:n], t, n=7, rate=.5)
    [disc(c, 720 + 130 * i, 1320 + 30 * math.sin(t * 2 + i), 60, WATER2, 12, ry=8, sh=0, edge=0) for i in range(3)]; fishy(c, 900, 1330 + 8 * math.sin(t * 3), .8, t, fish)
def fishy(c, x, y, s, t, mood='worried', col=EMBER):
    c.save(); c.translate(x, y); c.scale(s, s); w = 16 * math.sin(t * 9); cut(c, [(70, 0), (140, -50 + w), (126, 0 + w * .5), (140, 50 + w)], shade(col, .15), sh=.5, sd=2); cut(c, [(-100, 0), (-60, -50), (20, -58), (84, -8), (84, 8), (20, 58), (-60, 50)], col, sh=.8, sd=3); [line(c, [(q, -34), (q + 10, 0), (q, 34)], 6, CREAM) for q in (0, 30)]; dot(c, -52, -12, 15, WHITE); dot(c, -56, -14, 8, COAL); c.new_path(); (c.arc(-82, 28, 14, math.pi + .6, 2 * math.pi - .3) if mood == 'worried' else c.arc(-78, 8, 15, .3, math.pi - .8)); c.set_source_rgb(*COAL); c.set_line_width(6); c.stroke(); c.restore()
def s_hill(c, t, u, d):
    tt = t + T('s_hill'); hill(c, t, prog=u * 1.15); tag(c, 'CREEK', 330, 1080, 96, popk(tt, A(down, 'creek') - .05), CREAM, BLUE2, -.03); tag(c, 'LAKE', 840, 1040, 120, popk(tt, A(down, 'lake') - .05), CREAM, BLUE2, .03)
def digger(c, x, y, s, t):
    c.save(); c.translate(x, y + 3 * math.sin(t * 30)); c.scale(s, s); slab(c, -150, -120, 130, -40, GOLD, sh=1.2, sd=2); slab(c, -120, -250, 10, -110, GOLD, sh=1, sd=3); slab(c, -100, -230, -10, -140, ICE, sh=.2, sd=4); face(c, -55, -170, 34, SKINS[1], hat='hard', hatcol=RED, lamp=None, look=(.8, 0)); slab(c, 60, -190, 84, -115, COAL, sh=.6, sd=5); cut(c, [(-170, -50), (-140, -80), (140, -80), (170, -50), (140, 0), (-140, 0)], COAL, sh=1, sd=6); [disc(c, q, -38, 24, STEEL2, 11, sh=.3) for q in (-110, -36, 36, 110)]; strip(c, 120, -70, 220, -50, 22, GOLD, sh=.6); cut(c, [(210, -130), (250, -120), (236, -60), (262, 6), (220, 0)], STEEL, sh=1, sd=7); c.restore()
def dam(c, x, y, h, w=150): cut(c, [(x - w, y), (x - w * .55, y - h * .8), (x - w * .15, y - h), (x + w * .25, y - h * .96), (x + w * .6, y - h * .7), (x + w, y)], DIRT, sh=1.4, sd=int(x), tex='salt'); [disc(c, x + a * w, y - h * b, 13, DIRT2, 8, sh=.3) for a, b in ((-.4, .3), (.1, .6), (.4, .25), (-.1, .15))]
def s_dams(c, t, u, d):
    """Dirt against butter."""
    sheet(c, ICE, 'dots'); ridge(c, 900, GRASS, 24, 600, 1, sd=2); q = ease(clamp(t / 1.0)); cut(c, [(-60, 1010), (660, 1010 + 6 * math.sin(t * 5)), (680, H + 60), (-60, H + 60)], MELT, sh=.8, sd=3); [disc(c, 90 + 150 * i + 8 * math.sin(t * 3 + i), 1060 + 50 * (i % 3), 56, BUT3, 12, ry=11, sh=0, edge=0, sd=i) for i in range(4)]; slab(c, 700, 1130, W + 60, H + 60, WATER, sh=.6, sd=4); slab(c, -60, 1290, W + 60, H + 60, GRASS2, sh=.8, sd=5); dam(c, 690, 1300, 380 * max(.1, q), 210); digger(c, lerp(150, 360, q), 1300 - 0, .95, t); fishy(c, 960, 1210, .62, t)
def s_rain(c, t, u, d):
    """Higher."""
    tt = t + T('s_rain'); sheet(c, STEEL2, 'dots'); [cloud(c, x, y, s, SMOKE) for x, y, s in ((220, 420, 1.2), (600, 370, 1.4), (930, 450, 1.1))]; ridge(c, 900, GRASS2, 24, 600, 1, sd=2); y = lerp(1030, 930, ease(clamp(u * 1.6))); cut(c, [(-60, y), (430, y + 7 * math.sin(t * 5)), (450, H + 60), (-60, H + 60)], MELT, sh=.8, sd=3); slab(c, 430, 1130, W + 60, H + 60, WATER, sh=.6, sd=4); slab(c, -60, 1290, W + 60, H + 60, GRASS2, sh=.8, sd=5); a = A(down, 'two') - .1; [dam(c, x, 1300, h * k, 170) for i, (x, h) in enumerate(((410, 380), (690, 350), (930, 320))) for k in ((1,) if i == 0 else (popk(tt, a + .2 * (i - 1)),)) if k]; k = popk(tt, a + .1); tag(c, '+2 DAMS', 700, 750, 140, k, CREAM, NAVY, -.03); r = random.Random(3)
    for i in range(46): x, v = r.uniform(-60, 1140), r.uniform(1300, 1800); yy = (r.uniform(0, 1500) + v * t) % 1500 + 200; line(c, [(x, yy), (x - 10, yy + 54)], 5, ICE, .85)
def s_check(c, t, u, d):
    """From a daycare."""
    tt = t + T('s_check'); sheet(c, PINK, 'dots'); c.save(); c.translate(540, 800); c.rotate(-.04); q = out_cubic(clamp(t / .35)); c.translate(0, 700 * (1 - q)); slab(c, -430, -210, 430, 230, ICE, sh=1.8, sd=2, tex='lines'); slab(c, -430, -210, 430, -196, BLUE, sh=0, sd=3); ink(c, 'PAY TO:', -390, -110, 60, NAVY, 'l'); ink(c, 'THE BEAR', -180, -106, 84, RED, 'l'); line(c, [(-190, -86), (250, -86)], 4, NAVY); k = popk(tt, A(bearl, 'twenty') - .05); (slab(c, 180, -60, 400, 80, WHITE, sh=.6, sd=4), ink(c, '$20', 290, 54, 118 * k, NAVY)) if k else None; r = random.Random(3); pts = [(-380 + 14 * i, 150 + r.uniform(-26, 26)) for i in range(20)]; line(c, pts, 7, VIO); line(c, [(-390, 186), (-90, 186)], 3, NAVY)
    for x, y, col in ((-330, 10, EMBER), (-150, 0, GRASS2), (30, 30, VIO)): c.new_path(); c.arc(x, y, 40, 0, 7); c.set_source_rgb(*col); c.set_line_width(9); c.stroke(); [dot(c, x + a * 14, y - 8, 5, col) for a in (-1, 1)]; [line(c, [(x + a * 30, y - 34), (x + a * 42, y - 52)], 9, col) for a in (-1, 1)]; c.new_path(); c.arc(x, y + 4, 16, .3, 2.8); c.set_line_width(6); c.stroke()
    c.restore(); tag(c, 'FROM A DAYCARE', 540, 420, 110, popk(t, .35), CREAM, NAVY, .02); [strip(c, x, 1340, x + 70, 1180, 30, col, 12, sh=.9) for x, col in ((330, RED), (520, GRASS2), (720, BLUE))]
def s_kids(c, t, u, d):
    """And how is the bear?"""
    sheet(c, ICE, 'dots'); smoke(c, 820, 640, t, 5, .8, SMOKE); slab(c, 120, 800, 960, 940, CREAM, sh=1.5, sd=2); ink(c, 'COLD STORAGE', 540, 928, 104, BLUE2); [strip(c, x, 930, x, 1330, 34, STEEL2, sh=.7) for x in (230, 850)]; bear(c, 540, 806, 1.18, 'smile' if t > .8 else 'o', (0, .9), arms=(30, 150 + 14 * math.sin(t * 9)) if t > .8 else (24, 24)); slab(c, -60, 1300, W + 60, H + 60, GRASS, sh=.7, sd=3); [doll(c, 170 + 185 * i, 1590 + 20 * (i % 2), 480, skin=SKINS[(0, 2, 4, 1, 3)[i]], coat=(RED, GOLD, VIO, BLUE, EMBER)[i], legs=(NAVY, BLUE2, COAL, GRASS2, NAVY)[i], hair=('short', 'curls', 'long', 'bun', 'short')[i], haircol=(BROWN, COAL, WOOD, COAL, COAL)[i], back=True, armR=(150 + 14 * math.sin(t * 9 + i), 10), armL=(16, 10)) for i in range(5)]
def s_where(c, t, u, d):
    """A fair question."""
    sheet(c, STEEL, 'dots'); [doll(c, x, 1560, 860, skin=SKINS[k], coat=cc, legs=NAVY, hat='hard', hatcol=hc, lamp=None, hair='short', haircol=BROWN, look=(lk, .5), mouth='flat', brow=-1, armR=ar, armL=al) for x, k, cc, hc, lk, ar, al in ((260, 0, EMBER, WHITE, .5, (20, 142), (16, 20)), (820, 2, BLUE, GOLD, -.5, (16, 20), (20, 142)))]; pool(c, 1220, t); [stick(c, x, 1330, .5, .15 * math.sin(t * 3 + x)) for x in (330, 760)]; k = popk(t, .2); letters(c, '?', 540, 760 + 10 * math.sin(t * 4), 420 * k, RED) if k else None
def s_drain(c, t, u, d):
    """The oldest answer."""
    sheet(c, SMOKE2, 'dots'); [slab(c, -60, y, W + 60, y + 8, COAL, sh=0, edge=0, sd=3) for y in (330, 1290)]; disc(c, 540, 830, 430, MELT, 30, sh=1, sd=2)
    for i in range(5):
        for j in range(3): a = t * 5 + i * 1.257 - j * .55; r_ = 390 - 90 * j; disc(c, 540 + r_ * math.cos(a), 830 + r_ * math.sin(a), 74 - 14 * j, BUT3 if j % 2 else BUT2, 13, ry=17, rot=a + 1.75, sh=0, edge=0, sd=i)
    disc(c, 540, 830, 168, STEEL2, 26, sh=.8, sd=4); disc(c, 540, 830, 140, COAL, 24, sh=0, sd=5); [strip(c, 540 + x, 830 - math.sqrt(140 ** 2 - x * x), 540 + x, 830 + math.sqrt(140 ** 2 - x * x), 26, STEEL, sh=.6) for x in (-84, -28, 28, 84)]; [stick(c, 540 + r_ * math.cos(a), 830 + r_ * math.sin(a) * .95, .62 * r_ / 300, a) for i in range(3) for z in ((t * .5 + i / 3) % 1,) for r_ in (lerp(390, 175, z),) for a in (t * 4 + i * 2.1,)]; tag(c, 'CITY SEWER', 540, 340, 120, popk(t, .25), CREAM, NAVY, -.02)
def s_pump(c, t, u, d):
    """Under the town."""
    tt = t + T('s_pump'); sheet(c, DIRT, 'salt'); slab(c, -60, -60, W + 60, 520, ICE, sh=0, sd=2); [(slab(c, x - 80, 520 - h, x + 80, 540, col, sh=.8, sd=i), cut(c, [(x - 100, 526 - h), (x, 450 - h), (x + 100, 526 - h)], shade(col, .35), sh=.7, sd=i)) for i, (x, h, col) in enumerate(((160, 130, RED), (400, 170, MINT), (930, 150, VIO)))]; slab(c, -60, 520, W + 60, 566, GRASS, sh=.8, sd=3); slab(c, 610, 400, 770, 530, GOLD, sh=1, sd=4); ink(c, 'PUMP', 690, 486, 62, NAVY)
    P = [(690, 500), (690, 760), (300, 800), (300, 1060), (820, 1100), (820, 1420), (820, 2000)]
    for a, b in zip(P, P[1:]): strip(c, *a, *b, 150, STEEL2, sh=1, jit=1)
    [disc(c, *p, 76, STEEL2, 18, sh=0) for p in P[1:-1]]
    for a, b in zip(P, P[1:]): strip(c, *a, *b, 104, MELT, sh=0, jit=1, edge=0)
    [disc(c, *p, 52, MELT, 16, sh=0, edge=0) for p in P[1:-1]]; S_ = [math.dist(a, b) for a, b in zip(P, P[1:])]
    for i in range(12):
        q = (t * 900 + i * 230) % sum(S_)
        for (a, b), s_ in zip(zip(P, P[1:]), S_):
            if q < s_: disc(c, lerp(a[0], b[0], q / s_), lerp(a[1], b[1], q / s_), 38, BUT3, 11, ry=17, rot=math.atan2(b[1] - a[1], b[0] - a[0]), sh=0, edge=0, sd=i); break
            q -= s_
    n = int(14e6 * ease(clamp((tt - T('s_pump')) / (A(where, 'gallons') - T('s_pump'))))); slab(c, 90, 890, 990, 1040, CREAM, sh=1.6, sd=7); ink(c, f'{n:,}', 540, 1006, 128, NAVY); tag(c, 'GALLONS', 540, 1120, 84, 1, BLUE, CREAM, .02)
def s_plant(c, t, u, d):
    """Round tanks with an arm that goes round."""
    sheet(c, GRASS, 'salt')
    for i, (x, y, r) in enumerate(((290, 480, 190), (790, 560, 200), (300, 930, 200), (800, 1030, 190))): disc(c, x, y, r + 24, STEEL, 28, sh=1.4, sd=2); disc(c, x, y, r, (WATER, WATER, DIRT, MELT)[i], 28, sh=0, sd=3); a = t * 1.1 + i; strip(c, x - r * math.cos(a), y - r * math.sin(a), x + r * math.cos(a), y + r * math.sin(a), 20, STEEL2, sh=.7); disc(c, x, y, 30, STEEL2, 13, sh=.6); [disc(c, x + r * .6 * math.cos(a + 1 + k), y + r * .6 * math.sin(a + 1 + k), 26, WHITE, 10, ry=8, sh=0, edge=0) for k in (0, 2.2, 4)]
    tag(c, 'SEWAGE PLANT', 540, 760, 130, popk(t, .15), CREAM, NAVY, -.02)
def s_bugs(c, t, u, d):
    """The staff."""
    tt = t + T('s_bugs'); sheet(c, WATER2, 'dots'); [disc(c, 90 + 220 * i, (1100 - 200 * t - 170 * i) % 1300 + 40, 22, ICE, 11, sh=.4) for i in range(5)]; q = tt > A(plant, 'eat') - .1; [bug(c, x, y, s, t, i, 'open' if q else 'smile') for i, (x, y, s) in enumerate(((210, 900, .9), (540, 800, 1.0), (870, 910, .9)))]; [bug(c, x, y, s, t, i + 3, 'open' if q else 'smile', bib=True) for i, (x, y, s) in enumerate(((330, 1190, 1.15), (750, 1200, 1.15)))]; slab(c, -60, 1180, W + 60, 1230, CREAM, sh=1.4, sd=2); slab(c, -60, 1228, W + 60, H + 60, shade(CREAM, .12), sh=.3, sd=3, tex='grid'); [plate(c, x, 1190, 1.0, 0, 'rest') for x in (330, 750)]; tag(c, 'BACTERIA', 540, 420, 140, popk(tt, A(plant, 'bacteria') - .05), CREAM, NAVY, -.03)
def s_double(c, t, u, d):
    """Seconds."""
    tt = t + T('s_double'); sheet(c, WATER2, 'dots'); [bug(c, x, 1190, 1.35, t, i, 'open', bib=True) for i, x in enumerate((210, 540, 870))]; slab(c, -60, 1180, W + 60, 1230, CREAM, sh=1.4, sd=2); slab(c, -60, 1228, W + 60, H + 60, shade(CREAM, .12), sh=.3, sd=3, tex='grid'); a = A(plant, 'double') - .15; [plate(c, x, 1210, 1.05, 1 + (tt > a)) for x in (210, 540, 870)]; tag(c, '2 DAYS', 330, 480, 120, popk(tt, A(plant, 'two')), CREAM, NAVY, -.04); k = popk(tt, a); letters(c, 'x2', 780, 560, 250 * k, BUT, rot=.05) if k else None
def s_managed(c, t, u, d):
    """Very full."""
    sheet(c, WATER2, 'dots'); [bug(c, x, 1190, 1.35, t * .5, i, 'full', bib=True, belly=1) for i, x in enumerate((200, 540, 880))]; slab(c, -60, 1180, W + 60, 1230, CREAM, sh=1.4, sd=2); slab(c, -60, 1228, W + 60, H + 60, shade(CREAM, .12), sh=.3, sd=3, tex='grid'); [plate(c, x, 1210, 1.05, 0, 'but') for x in (200, 540, 880)]; tag(c, 'BURP', 540, 480, 150, popk(t, .35), CREAM, GRASS2, -.05)
def s_nobody(c, t, u, d):
    """Everybody is still here."""
    sheet(c, DUSK, 'dots'); disc(c, 540, 760, 230, GOLD, 28, sh=.4); slab(c, -60, 1200, W + 60, H + 60, GRASS2, sh=.6, sd=2); r = [(170, 1), (420, 0), (660, 2), (910, 3)]; [fire(c, x, 1560, 780, k, look=(0, 0), mouth='smile', armL=(20, 20), armR=(20, 20)) for x, k in r]; [cut(c, [(x - 60 + 30 * j, 1100 + 60 * (j % 2)), (x - 30 + 30 * j, 1080 + 60 * (j % 2)), (x - 10 + 30 * j, 1130 + 60 * (j % 2)), (x - 44 + 30 * j, 1140 + 60 * (j % 2))], MELT, sh=.2, sd=j) for x, _ in r for j in range(4)]
def s_lake(c, t, u, d):
    """The lake, and most of its fish."""
    sheet(c, ICE, 'dots'); disc(c, 830, 380, 90, GOLD, 22, sh=.8); cloud(c, 260 + 12 * t, 420, .9); ridge(c, 640, GRASS, 24, 500, 1, sd=2); [tree(c, x, 640, .9, kind=i % 2) for i, x in enumerate((90, 230, 720, 960))]; slab(c, -60, 660, W + 60, H + 60, WATER, sh=.5, sd=3); [disc(c, (160 * i + 30 * t) % 1200 - 60, 700 + 26 * (i % 3), 70, ICE, 12, ry=7, sh=0, edge=0, sd=i) for i in range(8)]; [fishy(c, 250 + 270 * i + 14 * math.sin(t * 2 + i) - 40 * t, 880 + 190 * (i % 2) + 10 * math.sin(t * 3 + i), 1.0, t + i, 'smile', col) for i, col in enumerate((EMBER, VIO, RED, GRASS2))]; fishy(c, 600 - 30 * t, 1250, 1.2, t + 5, 'smile', PINK)
def s_left(c, t, u, d): table(c, t, 1, None, False, False)
def s_guest(c, t, u, d):
    """At last."""
    tt = t + T('s_guest'); table(c, t, .97, 'open' if tt > A(end, 'hungry') - .05 else 'smile', False, False); k = popk(tt, A(end, 'hungry')); [line(c, [(540 + 330 * math.cos(a), 760 + 330 * math.sin(a)), (540 + 400 * math.cos(a), 760 + 400 * math.sin(a))], 14, BUT) for i in range(9) for a in (math.pi + i * math.pi / 8 + .06 * math.floor(t * 3 % 2),)] if k else None
SHOTS = [(0, s_fire), (A(hook, 'and') - .12, s_river), (gov.t0 - .06, s_stack), (A(gov, 'bought') - .10, s_cows), (A(gov, 'more', 1) - .12, s_toast), (A(gov, 'and') - .10, s_wait), (fork.t0 - .06, s_fork), (fight.t0 - .06, s_dread), (A(fight, 'hot') - .10, s_hot), (A(fight, 'so') - .10, s_spray), (A(fight, 'and') - .10, s_sets), (A(fight, 'in') - .10, s_waist), (down.t0 - .06, s_hill), (A(down, 'so') - .10, s_dams), (A(down, 'then') - .10, s_rain),
         (bearl.t0 - .06, s_check), (A(bearl, 'they') - .10, s_kids), (where.t0 - .06, s_where), (A(where, 'down') - .10, s_drain), (A(where, 'they') - .10, s_pump), (plant.t0 - .06, s_plant), (A(plant, 'bacteria') - .35, s_bugs), (A(plant, 'and') - .10, s_double), (end.t0 - .06, s_managed), (A(end, 'nobody') - .10, s_nobody), (A(end, 'the') - .10, s_lake), (A(end, 'and', 1) - .12, s_left), (A(end, 'had') - .12, s_guest)]
_T = {f.__name__: round(a * STEP) / STEP for a, f in SHOTS}
def T(n): return _T[n]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, slides=dict(s_stack=(1, 0), s_wait=(0, -1), s_dread=(1, 0), s_hill=(0, -1), s_check=(0, 1), s_where=(1, 0), s_plant=(0, -1), s_managed=(1, 0)), frame=dict(col=CREAM, inner=BUT2, kind='cut', w=42))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__':
    import os; os.makedirs('/tmp/s', exist_ok=True); m = sys.argv[1]
    if m == 'info': print('TOTAL', TOTAL); [print(f'{i:2d} {a:6.2f} {b - a:5.2f} {f.__name__}') for i, ((a, f), b) in enumerate(zip(SHOTS, STARTS[1:]))]
    if m == 'sheet': w = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [.75]; ids = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] != 'all' else range(len(SHOTS)); stills(draw, [STARTS[i] + (STARTS[i + 1] - STARTS[i]) * q for i in ids for q in w], '/tmp/s/dd12.jpg', 8 if len(ids) * len(w) > 8 else 4, .24 if len(ids) * len(w) > 8 else .42)
    if m == 'render': render(draw, TOTAL, sys.argv[2], *(float(x) for x in sys.argv[3:5]))
