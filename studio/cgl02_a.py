"""CL02, first part: the count, the guard, the crew, the wall."""
from cgl02_base import *
def bigcell(c, t, z=1.0, who=True, eyes='shut', roll=0, bars_=True, dark_=False):
    """The cell from outside, close: bunk, pillow, somebody under a blanket."""
    rect(c, 0, 0, W, H, INK); slab(c, 170, 60, 1750, 800, COAL, d=(-10, -10), lw=7); halftone(c, 'cellwall', lambda X, Y: .5 * np.clip(1 - np.hypot(X - 760, Y - 420) / 760, 0, 1) * (X > 176) * (X < 1744) * (Y > 66) * (Y < 794), PAPER); grille(c, 1530, 660, 210); slab(c, 1290, 220, 1660, 244, PAPER, d=None, lw=5); [slab(c, 1320 + 46 * i, 130 + 12 * (i % 3), 1356 + 46 * i, 220, (RED, PAPER, INK)[i % 3], d=(-6, 0), lw=5) for i in range(5)]
    [line(c, a, 6, PAPER) for a in ([(0, -40), (170, 60)], [(W, -40), (1750, 60)], [(0, 960), (170, 800)], [(W, 960), (1750, 800)])]; cot(c, 900, 1010, 1.75, False)
    if who: fake(c, 455, 325, 165, -1.15 + .5 * roll, eyes=eyes)
    if bars_: bars(c, -60, -20, W + 60, H, 9, 26, cross=())
def a1(c, t, u, d):
    with Cam(c, 1.0 + .10 * u, 560, 420): bigcell(c, t)
    k = popin('open1', 'june'); 
    if k: label(c, 'ALCATRAZ, JUNE 12, 1962', 1320, 130, 64, rot=-.015)
    if since('open1', 'quarter') > -.1: chip(c, '7:15 A.M.', 1560, 270, 92, k=popin('open1', 'quarter'))
def a2(c, t, u, d):
    """The row of cells, and the officer who comes for one of them."""
    rect(c, 0, 0, W, H, INK)
    for i in range(3): x = 40 + 630 * i; cell(c, x, 880, 580, 700, who=True if i == 1 else None); bars(c, x, 180, x + 580, 880, 7, 13)
    rect(c, 0, 880, W, 890, PAPER); x = lerp(1900, 1310, ease(ramp(t, 0, d * .8))); who(c, 'officer', x, 1000, 800, look=-1, walk=.7 * math.sin(t * 8) * (t < d * .8), armL=(26, 60)); beam(c, x - 210, 600, math.pi, .22, 260, PAPER, .9) if t > d * .8 else None
def a3(c, t, u, d):
    """The hand through the bars."""
    k = on('q1', 'reached', d=1.4); h = since('q1', 'hit', 1); hit = math.exp(-max(0, h) * 6) * math.sin(max(0, h) * 40) if h > 0 else 0
    with Cam(c, 1.22, 640, 400, dx=60):
        bigcell(c, t, bars_=False, roll=.06 * hit); bars(c, -60, -20, W + 60, H, 9, 26, cross=())
        x = lerp(1500, 690, k) - (28 if 0 < h < .12 else 0); hand(c, x, 330 + 10 * hit, 1.05, rot=-1.35, pose='flat', sleeve=COAL)
    if h > .05: rays(c, 700, 350, 11, 150, 150 + 160 * ease(h / .15), RED, k=.22) if h < .5 else None
    if since('q1', 'get') > -.05: bubble(c, 1490, 190, 640, 190, (1920, 420)); put(c, 'GET UP FOR COUNT!', 1490, 218, 74, RED, font='Anton')
def a4(c, t, u, d):
    """It rolls."""
    h = since('q2', 'floor') + .55; rect(c, 0, 0, W, H, INK); pool(c, 1000, 760, 800, top=.8, squash=.35); slab(c, -40, 640, W + 40, 652, PAPER, d=None); bars(c, -60, -20, W + 60, 640, 11, 24, cross=())
    k = clamp(t / max(.2, .75)); x = lerp(330, 620, k) if k < 1 else lerp(620, 1080, out_cubic((t - .75) / 1.6)); y = lerp(-80, 700, k * k) if k < 1 else 700 - 90 * abs(math.sin((t - .75) * 6)) * math.exp(-(t - .75) * 3); ro = -1 + 2.2 * k + (0 if k < 1 else (x - 620) / 150 * 1.02)
    flat(c, [(x + 170 * math.cos(q), 868 + 22 * math.sin(q)) for q in [i * .4 for i in range(16)]], INK); fake(c, x, y, 160, ro, crack=ramp(t, .75, .8))
    if t < .6: big(c, 'BAM!', 1240, 330, 330, rot=-.06, k=max(.01, out_back(t / .16, 2)))
def a5(c, t, u, d):
    rect(c, 0, 0, W, H, INK); rays(c, 960, 440, 18, 0, 1500, RED, turn=t * .05); fake(c, 960, 430, 330, .04 * math.sin(t), crack=1)
    saylabel(c, 'open2', 'painted', 'PAINTED SKIN', 390, 560, 66, rot=-.03); saylabel(c, 'open2', 'real', 'REAL HAIR', 1500, 200, 66, rot=.03)
def a6(c, t, u, d):
    """The count sheet of the night."""
    night(c, 960, 460, 900, .7)
    with At(c, 700, 440, 1, -.03):
        sheet(c, 0, 0, 760, 800); put(c, 'NIGHT COUNT', 0, -290, 100, RED, font='Anton'); rect(c, -330, -262, 330, -254, INK); n = clamp((since('open2', 'all') + .2) / 1.7) * 6
        for i in range(6): put(c, f'ROUND {i + 1}', -320, -180 + 92 * i, 54, INK, 'l'); (put(c, '1 MAN', 320, -180 + 92 * i, 64, INK, 'r', 'Anton') if n > i else None)
    fake(c, 1480, 420, 210, .05 * math.sin(t * 2)); saylabel(c, 'open2', 'man', 'PRESENT', 1480, 780, 80, rot=-.04, col=PAPER, paper=RED)
def a7(c, t, u, d):
    night(c, 960, 420, 1000, .75)
    for i in range(3): k = popin('open3', 'two' if i else 'there', lead=.1 - .16 * max(0, i - 1)); x = (960, 340, 1580)[i]; (cot(c, x, 840, .0 + .62 * k, True) if k else None)
    g = since('open3', 'three')
    if g > -.1: big(c, '3 GONE', 960, 330, 250, k=popin('open3', 'three'), rot=-.03)
def a8(c, t, u, d):
    rect(c, 0, 0, W, H, INK); stars(c)
    with Cam(c, 1 + .07 * u, 960, 640): island(c, 930, 690, 1.0, t); sea(c, 690, t)
def a9(c, t, u, d):
    """Three guards that lost."""
    for i, (w, key) in enumerate((('THE WALLS', 'walls'), ('THE BARS', 'bars'), ('THE GUARDS', 'guards'))):
        x0, x1 = 30 + 630 * i, 630 + 630 * i
        def fn(i=i, x0=x0, x1=x1, w=w, key=key):
            m = (x0 + x1) / 2; pool(c, m, 420, 420, top=.6)
            if i == 0: slab(c, x0 + 90, 160, x1 - 90, 700, COAL, d=(-14, -12), lw=8); bricks(c, x0 + 100, 190, x1 - 100, 690, k=.7); spoon(c, m + 30, 560, .9, .5)
            if i == 1: bars(c, x0 + 90, 120, x1 - 90, 740, 6, 24)
            if i == 2: who(c, 'officer', m, 1010, 820, armL=(16, 90), armR=(16, 90), eyes='dot')
            k = popin('open4', key)
            if k: [line(c, [(m - 210 * k, 420 - s * 210 * k), (m + 210 * k, 420 + s * 210 * k)], 46, INK) for s in (1, -1)]; [line(c, [(m - 210 * k, 420 - s * 210 * k), (m + 210 * k, 420 + s * 210 * k)], 32, RED) for s in (1, -1)]; label(c, w, m, 830, 60)
        panel(c, [(x0, 30), (x1 - 14, 30), (x1 - 14, H - 30), (x0, H - 30)], fn)
def a10(c, t, u, d):
    """Something in the dark opens its eyes."""
    rect(c, 0, 0, W, H, INK); stars(c, 40); sea(c, 640, t); k = ease((since('open4', 'one', 2) + .1) / .25); b = since('open4', 'slept'); bl = 1 - math.exp(-((t - d * .62) / .07) ** 2); rect(c, 0, 0, W, 600, INK) if False else None
    if k > 0: eyes_(c, 960, 480, 1.7, look=.8 * math.sin(t * .9), k=k * bl)
    for w, n, tx, x in (('slept', 1, 'NEVER SLEEPS', 330), ('looked', 1, 'NEVER LOOKS AWAY', 960), ('lost', 1, 'NEVER LOST', 1590)): saylabel(c, 'open4', w, tx, x, 200, 60, rot=.02 * (1 if x < 960 else -1))
def a11(c, t, u, d):
    rect(c, 0, 0, W, H, INK); stars(c); island(c, 330, 690, .42, t, light=False); water(c, 1150, 930, 1.02, t, rise=ease(t / .4), mouth='flat'); sea(c, 760, t, a=1) if False else sea_front(c, 800, t); saybig(c, 'open5', 'water', 'THE WATER', 470, 300, 170, rot=-.04)
def sea_front(c, y, t): rect(c, 0, y, W, H, INK); sea(c, y, t)
def a12(c, t, u, d):
    rect(c, 0, 0, W, H, INK); stars(c); k = on('open5', 'kept', d=.4, lead=.35)
    water(c, 600, 930, 1.02, t, look=.6, mouth='flat', arm=lambda c, x, y: table(c, x + 140, lerp(700, y + 40, k), .86, title='TIMETABLE', rows=QROWS) if k > 0 else None); sea_front(c, 800, t); saylabel(c, 'open5', 'weakness', '1 WEAKNESS', 1530, 480, 84, rot=.03)
# ---- 1 the best guard on the island ----
def b1(c, t, u, d):
    rect(c, 0, 0, W, H, INK); stars(c); island(c, 640, 690, .72, t); k = on('rock1', 'swim', d=1.2)
    with At(c, 1790, 690, 1): roofs_(c)
    sea_front(c, 690, t); chapter(c, t, 1, 'THE BEST GUARD ON THE ISLAND')
    if k > 0: trace(c, [(1010, 740), (1200, 756), (1400, 742), (1610, 748)], k, 12, dash=[26, 22]); saylabel(c, 'rock1', 'mile', '1 1/4 MILES, AT LEAST', 1290, 840, 58)
def roofs_(c):
    r = random.Random(4); x = -260
    while x < 200: w = r.uniform(50, 90); h = r.uniform(90, 260); slab(c, x, -h, x + w, 10, INK, d=(-6, -5), lw=4); [rect(c, x + 12 + 20 * i, -h + 16 + 34 * j, x + 22 + 20 * i, -h + 34 + 34 * j, PAPER) for i in range(int((w - 16) // 20)) for j in range(int(h // 40)) if r.random() < .5]; x += w + 3
def shark(c, x, y, s, t, sad=False, flip=False, col=COAL):
    with At(c, x, y, s, .03 * math.sin(t * 3), -s if flip else s):
        q = 22 * math.sin(t * 6); ink(c, [(-300, 0), (-420, -120 + q), (-380, 0), (-420, 90 + q), (-290, 20)], col, smooth=False, d=(-10, -8), lw=7); ink(c, [(-310, -6), (-120, -86), (100, -96), (270, -40), (320, 6), (240, 50), (40, 74), (-160, 48)], col, d=(-14, -14), lw=8); ink(c, [(-20, -90), (30, -200), (90, -92)], col, smooth=False, d=(-10, -6), lw=7); ink(c, [(40, 60), (0, 150), (100, 66)], col, smooth=False, d=(-8, -6), lw=6); dot(c, 226, -26, 13, PAPER)
        [line(c, [(130 + 18 * i, -30), (124 + 18 * i, 24)], 5, PAPER) for i in range(3)]
        if sad: line(c, [(216, 34), (246, 22), (280, 32)], 7, PAPER, smooth=True)
        else: flat(c, [(200, 20), (300, 10), (280, 44), (220, 46)], RED); [flat(c, [(208 + 18 * i, 20 - i), (222 + 18 * i, 18 - i), (215 + 18 * i, 34)], PAPER) for i in range(5)]
def b2(c, t, u, d):
    rect(c, 0, 0, W, H, INK); stars(c, 40); sea(c, 560, t); [ink(c, [(x - 90, 640), (x - 30, 520), (x + 26, 400), (x + 60, 520), (x + 96, 640)], INK, d=(-14, -10), lw=8) for x in (300 + 60 * t, 960 + 40 * t, 1560 - 50 * t)]; rect(c, 0, 640, W, H, INK); sea(c, 650, t, rows=5); saybig(c, 'rock2', 'maneating', 'MAN-EATERS!', 960, 330, 210, rot=-.03)
def b3(c, t, u, d):
    """Under water: the real ones."""
    rect(c, 0, 0, W, H, INK); wavy(c, 90, t, PAPER, 8, 12); halftone(c, 'under', lambda X, Y: .5 * np.clip(1 - Y / 620, 0, 1) * (Y > 100), PAPER); ink(c, [(-60, 860), (300, 830), (800, 860), (1300, 836), (W + 60, 850), (W + 60, H + 50), (-60, H + 50)], COAL, d=(0, -14), lw=8)
    [shark(c, x + 30 * math.sin(t + x), y, s, t + x, True, fl) for x, y, s, fl in ((560, 700, .62, False), (1080, 760, .46, True), (1480, 690, .52, False))]; [dot(c, 700 + 260 * i, 846, 9, PAPER) for i in range(5)]; r = random.Random(2); [ring(c, r.uniform(100, 1800), (r.uniform(0, 900) - t * 90) % 700 + 110, r.uniform(5, 14), 4, PAPER) for _ in range(16)]
    saylabel(c, 'rock2', 'small', 'ACTUAL SIZE OF THE PROBLEM', 960, 300, 60, rot=-.015)
def b4(c, t, u, d):
    rect(c, 0, 0, W, H, INK); stars(c); water(c, 640, 930, 1.02, t, look=.5, mouth='smile'); sea_front(c, 800, t)
    k = on('rock3', 'cold', d=.4)
    if k > 0:
        with At(c, 1370, 430, k, .02): slab(c, -46, -280, 46, 210, PAPER, d=(-8, 0), lw=8); disc(c, 0, 240, 84, RED, lw=9); rect(c, -20, 40, 20, 240, RED); [line(c, [(14, -230 + 44 * i), (44, -230 + 44 * i)], 5, INK) for i in range(9)]
        label(c, '50 TO 55 F', 1370, 850, 66) if since('rock3', 'cold') > .2 else None
def b5(c, t, u, d): bay(c, t, on('rock3', 'way', d=.4)); saylabel(c, 'rock3', 'golden', 'THE GOLDEN GATE', 640, 740, 54, rot=-.02)
def b6(c, t, u, d):
    """The breath: out, and in."""
    s = since('rock3', 'and', 4) if False else since('rock3', 'then'); o = on('rock3', 'out', n=2, d=.3); f = 1 if s < 0 else -ease(s / .4); bay(c, t, f, names=False); big(c, 'OUT', 330, 940 if False else 250, 230, col=RED, drop=INK, edge=PAPER, k=popin('rock3', 'out', n=2)) if s < 0 and o > 0 else None; big(c, 'IN', 330, 250, 230, k=popin('rock3', 'in', n=1)) if s > 0 and since('rock3', 'in', 1) > -.08 else None
def tally(c, i, col, k=1, mark=None):
    x, y = 210 + 88 * (i % 18), 250 + 270 * (i // 18)
    with At(c, x, y, k): dot(c, 0, -46, 25, col); ink(c, [(-34, 100), (-34, 0), (-18, -16), (18, -16), (34, 0), (34, 100)], col, smooth=False, d=None, lw=4, rim=True)
GR = [('caught', 23, COAL, 'CAUGHT'), ('shot', 6, INK, 'SHOT'), ('drowned', 2, INK, 'DROWNED'), ('missing', 5, RED, 'MISSING')]
def b7(c, t, u, d):
    night(c, 960, 400, 1000, .5); i = 0
    for j, (w, n, col, nm) in enumerate(GR):
        g = since('rock4', w) > -.35
        for _ in range(n): k = clamp((t - .02 * i) / .15); (tally(c, i, col if g else PAPER, out_back(k)) if k > 0 else None); (line(c, [(210 + 88 * (i % 18) - 36, 190 + 270 * (i // 18)), (210 + 88 * (i % 18) + 36, 350 + 270 * (i // 18))], 8, PAPER) if g and j == 1 else None); i += 1
        if g: label(c, f'{n} {nm}', (330, 760, 1130, 1530)[j], 770, 60, col=PAPER if j == 3 else INK, paper=RED if j == 3 else PAPER)
    if since('rock4', 'caught') < -.35: big(c, '36 MEN', 960, 860, 170, k=out_back(t / .3))
def b8(c, t, u, d):
    night(c, 960, 380, 800, .8); [shade(c, 380 + 290 * i, 1000 if i in (1, 2, 3) else 960, 760 if i in (1, 2, 3) else 660, look=0) if i not in (1, 2, 3) else person(c, 380 + 290 * i, 1000, 760, coat=(PAPER, COAL, RED)[i - 1], legs=COAL, hat=None, hair_='x', belt=False, long_=False, eyes='dot') for i in range(5)]; saylabel(c, 'rock4', 'ours', 'OURS', 960, 160, 96, rot=-.03, col=PAPER, paper=RED)
def b9(c, t, u, d):
    """Water, delivered over water."""
    rect(c, 0, 0, W, H, INK); stars(c); island(c, 1500, 690, .62, t, light=False); water(c, 420, 960, .85, t, look=.8, mouth='smile', eyes='open'); sea_front(c, 690, t); x = lerp(620, 1050, u)
    with At(c, x, 730 + 7 * math.sin(t * 2), 1): ink(c, [(-300, -50), (300, -50), (250, 40), (-250, 40)], COAL, smooth=False, d=(-8, -10), lw=8); ink(c, [(-230, -50), (-240, -150), (-200, -190), (200, -190), (240, -150), (230, -50)], PAPER, d=(-14, -14), lw=8); put(c, 'DRINKING WATER', 0, -100, 54, RED, font='Anton')
    saylabel(c, 'rock5', 'million', 'NEARLY 1,000,000 GALLONS', 1000, 240, 66, rot=-.015); saylabel(c, 'rock5', 'week', 'EVERY WEEK', 1000, 350, 66, rot=.02, col=PAPER, paper=RED)
def b10(c, t, u, d):
    """To be kept for later."""
    night(c, 960, 460, 900, .8); sw = .10 * math.sin(t * 3.2) * math.exp(-t * .9)
    with At(c, 960, -20, 2.35, sw): tag(c, 0, 30, ''); ink(c, [(0, 190), (44, 270), (30, 316), (0, 326), (-30, 316), (-44, 270)], RED, d=(-8, -6), lw=5)
    label(c, 'FOR LATER', 1500, 420, 80, rot=.04) if t > .5 else None
# ---- 2 the tablespoon trio ----
CREW = [('morris', 'frank', 'FRANK MORRIS'), ('john', 'john', 'JOHN ANGLIN'), ('clar_', 'clarence', 'CLARENCE ANGLIN'), ('west', 'allen', 'ALLEN WEST')]
def c1(c, t, u, d):
    night(c, 960, 420, 1050, .7)
    for i, (w, k, nm) in enumerate(CREW):
        x = 300 + 440 * i; q = on('men1', k, d=.25)
        if q <= 0: shade(c, x, 1040, 800)
        if q > 0: who(c, w, x, 1040 - 40 * math.sin(math.pi * q), 800, look=(.5, .3, -.3, -.5)[i]); label(c, nm, x, 868, 44) if q > .95 else None
    chapter(c, t, 2, 'THE TABLESPOON TRIO')
def c1b(c, t, u, d):
    """The habit."""
    day(c); rect(c, 0, 800, W, 808, INK); slab(c, 120, 200, 620, 800, INK, d=(-14, -12), lw=8); bars(c, 160, 240, 580, 800, 6, 18); k = u
    for i, w in enumerate(('morris', 'john', 'clar_', 'west')): x = lerp(500, 1000 + 250 * i, ease(clamp(k * 1.5 - .1 * (3 - i)))); who(c, w, x, 1010, 620, look=1, walk=math.sin(t * 9 + i), armR=(30, 40), armL=(30, 20))
    label(c, 'EXIT', 370, 150, 70, col=PAPER, paper=RED)
def section(c, t, vent=True, hole=0, man=None):
    """Cut through a cell, its back wall and the passage with the pipes."""
    rect(c, 0, 0, W, H, INK); slab(c, 60, 130, 1040, 860, COAL, d=(-8, -8), lw=7); r = random.Random(9)
    halftone(c, 'sect', lambda X, Y: .5 * np.clip(1 - np.hypot(X - 560, Y - 420) / 560, 0, 1) * (X > 66) * (X < 1034) * (Y > 136) * (Y < 854), PAPER)
    rect(c, 1240, 130, 1860, 860, INK); [slab(c, x, 60, x + w, 880, col, d=(-9, 0), lw=6) for x, w, col in ((1340, 60, PAPER), (1460, 90, COAL), (1620, 44, RED), (1720, 70, PAPER))]; [slab(c, 1250, y, 1850, y + 34, COAL, d=(0, -8), lw=5) for y in (250, 700)]; [disc(c, 1505, y, 58, RED, lw=7) for y in (460,)]
    y0, y1 = 600 - 60 * hole, 740 + 60 * hole
    for a, b in ((100, y0), (y1, 880)):
        slab(c, 1040, a, 1240, b, PAPER, d=(-14, 0), lw=8); [dot(c, r.uniform(1056, 1224), r.uniform(a + 14, b - 14), r.uniform(2, 7), INK) for _ in range(int((b - a) / 7))]
    if not hole: slab(c, 1026, 596, 1046, 744, PAPER, d=None, lw=5); [line(c, [(1040, 616 + 26 * i), (1240, 616 + 26 * i)], 5, PAPER) for i in range(5)]
    rect(c, 0, 868, W, 878, PAPER)
def c2(c, t, u, d):
    section(c, t); cot(c, 480, 860, .74, None); saylabel(c, 'men2', 'vent', 'VENT', 900, 540, 54, rot=-.03); saylabel(c, 'men2', 'passage', 'PIPES', 1540, 200, 58, rot=.02); saylabel(c, 'men2', 'wall', 'WALL', 1140, 340, 58, col=PAPER, paper=RED)
def c2b(c, t, u, d):
    """Fifty years of salt air."""
    rect(c, 0, 0, W, H, PAPER); r = random.Random(5); [dot(c, r.uniform(0, W), r.uniform(0, H), r.uniform(2, 9), INK) for _ in range(300)]
    for j in range(5): x, y = 200 + 380 * j, 80 + 90 * (j % 3); line(c, along([(x, y), (x + 60, y + 150), (x - 30, y + 290), (x + 70, y + 420), (x + 20, y + 560)][:2 + int(3.9 * clamp(u * 1.6 - .08 * j))], 9), 9, INK, smooth=True)
    [flat(c, [(a := r.uniform(100, 1800), b := (r.uniform(0, 900) + 420 * t) % 1000), (a + 22, b + 8), (a + 8, b + 24)], INK) for _ in range(16)]; saylabel(c, 'men2', 'fifty', '50 YEARS OF SALT AIR', 960, 460, 110, rot=-.02, col=PAPER, paper=RED)
def chips(c, x, y, t, n=9, col=PAPER, sd=1):
    r = random.Random(sd + int(t * 3)); u = (t * 3) % 1
    for _ in range(n): a = r.uniform(-2.8, -.4); v = r.uniform(120, 330); box(c, x + math.cos(a) * v * u, y + math.sin(a) * v * u + 420 * u * u, 20, 15, col, u * 6, d=None, lw=3)
def c3(c, t, u, d):
    rect(c, 0, 0, W, H, INK); r = random.Random(2); slab(c, -20, -20, 900, H + 20, PAPER, d=(-20, 0), lw=10); [dot(c, r.uniform(0, 860), r.uniform(0, H), r.uniform(3, 9), INK) for _ in range(160)]; k = abs(math.sin(t * 8)); ink(c, [(910, 330), (820, 380), (770, 480), (800, 590), (910, 640)], INK, smooth=True, d=None, rim=True, lw=7)
    spoon(c, 850 - 26 * k, 490, 1.5, 1.9); hand(c, 1300 - 26 * k, 640, 1.0, rot=-1.0, pose='grip', sleeve=COAL); chips(c, 850, 520, t, 9, PAPER); saybig(c, 'men3', 'spoons', 'SPOONS', 1370, 280, 240, rot=-.04)
def c4(c, t, u, d):
    night(c, 960, 460, 950, .7); k = ease(t / .3)
    with At(c, 960, 450, 1, lerp(.5, -.03, k)): sheet(c, 0, 0, 1150, 760); put(c, 'JUNE 1962', 0, -290, 50); rect(c, -520, -262, 520, -254, INK); put(c, 'THE TABLESPOON', 0, -90, 162, INK, font='Anton'); put(c, 'TRIO', 0, 100, 175, RED, font='Anton'); [typed_lines(c, -500 + 345 * i, 160, 310, 6, 32, 8, sd=i) for i in range(3)]
def c5(c, t, u, d):
    """Three spoons, and one more."""
    rect(c, 0, 0, W, H, INK); g = since('men3', 'four'); 
    for i in range(4):
        x = 390 + 380 * i
        if i < 3 or g > -.1: pool(c, x, 520, 230, top=.7, core=.2); k = popin('men3', 'four') if i == 3 else out_back((t - .1 * i) / .25); (spoon(c, x, 640, 1.25 * max(.01, k), .05 * math.sin(t * 2 + i), RED if i == 3 else PAPER), big(c, str(i + 1), x, 880, 130, drop=None if i < 3 else RED)) if k > 0 else None
def c6(c, t, u, d):
    night(c, 900, 480, 950, .75); 
    with At(c, 560, 640, 1): ink(c, [(-260, 90), (-280, -40), (-180, -150), (120, -160), (240, -60), (250, 90)], COAL, d=(-18, -16), lw=9); [disc(c, k * 180, 100, 46, INK, lw=8) for k in (-1, 1)]; line(c, [(230, -40), (380, -200), (300, -380), (420, -470)], 44, PAPER, smooth=True); line(c, [(230, -40), (380, -200), (300, -380), (420, -470)], 32, INK, smooth=True); [line(c, [(-150 + 60 * i, -90), (-150 + 60 * i, 0)], 8, PAPER) for i in range(5)]; label(c, 'BROKEN', -20, 60, 50, rot=-.1)
    k = on('men4', 'motor', d=.5); x = lerp(620, 1360, k); y = 470 - 200 * math.sin(k * math.pi); j = 7 * math.sin(t * 70) * (k >= 1)
    if k > 0:
        with At(c, x + j, y, 1, .0): slab(c, -170, -90, 110, 90, RED, d=(-16, -14), lw=9); [line(c, [(-130 + 36 * i, -60), (-130 + 36 * i, 60)], 8, INK) for i in range(6)]; slab(c, 110, -34, 170, 34, PAPER, d=(0, -8), lw=7); ink(c, [(170, -14), (380, -8), (410, 0), (380, 8), (170, 14)], PAPER, smooth=False, d=(0, -6), lw=5); [line(c, [(190 + 40 * i, -13), (214 + 40 * i, 13)], 5, INK) for i in range(5)]; line(c, [(-170, 0), (-280, 60), (-260, 190)], 12, PAPER, smooth=True)
    if since('men4', 'loud') > -.1: big(c, 'BRRRRR', 1290 + 6 * math.sin(t * 60), 800, 170, k=popin('men4', 'loud'))
def tier(c, t, play=True, dig=0, card=False, heads=()):
    """The four cells side by side in the evening."""
    rect(c, 0, 0, W, H, INK)
    for i in range(4):
        x = 34 + 465 * i; slab(c, x, 170, x + 440, 860, COAL, d=(-9, -9), lw=6); pool(c, x + 220, 420, 230, top=.7)
        grille(c, x + 330, 700, 110, open_=1 if dig else 0) if not card else grille(c, x + 330, 700, 110, card=True)
    rect(c, 0, 866, W, 876, PAPER)
def c7(c, t, u, d):
    """The music hour."""
    q = .5 + .5 * math.sin(t * 2 * math.pi / 1.12); rect(c, 0, 0, W, H, INK); pool(c, 960, 430, 900, top=.85); rays(c, 960, 470, 16, 300, 1400, RED, turn=t * .12, k=.35, a=.9)
    who(c, 'morris', 960, 1330, 1150, eyes='shut', mouth='smile', lean=.05 * math.sin(t * 2.8), armL=(38 + 16 * q, 30), armR=(38 + 16 * q, 30)); accordion(c, 960, 690, 1.12, .3 + .7 * q, t); [note(c, 300 + 330 * i + (900 if i > 1 else 0) * .5, 430 - ((t * 120 + 130 * i) % 380), 1.1, PAPER if i % 2 else RED, t * 3 + i) for i in range(4)]
    label(c, 'MUSIC HOUR', 960, 130, 76, rot=-.02)
def c8(c, t, u, d):
    """What it covers. He plays, three others dig."""
    tier(c, t, dig=1); q = .5 + .5 * math.sin(t * 2 * math.pi / 1.12)
    for i, (w, _, _) in enumerate(CREW):
        x = 34 + 465 * i + 200
        if i == 0: who(c, w, x, 1010, 660, eyes='shut', mouth='smile', armL=(38 + 14 * q, 30), armR=(38 + 14 * q, 30), lean=.05 * math.sin(t * 2.8)); accordion(c, x, 640, .52, .2 + .8 * q, t); [note(c, x - 120 + 110 * j, 340 - ((t * 110 + 120 * j) % 200), .8, RED if j % 2 else PAPER, t * 3 + j) for j in range(3)]
        else: k = math.sin(t * 9 + i * 1.3); who(c, w, x - 40, 1010, 640, look=.9, lean=.10, armR=(44 + 10 * k, 36), armL=(12, 10)); spoon(c, x + 120 + 10 * k, 700, .40, 2.2); chips(c, x + 130, 700, t + i * .3, 5, PAPER, i)
    bars(c, 0, 170, W, 866, 17, 9, cross=())
    s = since('men5') - (S1('men5') - S0('men5'))
    if s > .2: big(c, 'SCRATCH, SCRATCH', 1190 + 12 * math.sin(t * 9), 140, 84, k=out_back((s - .2) / .25), rot=-.03, col=PAPER); big(c, 'LA LA LA', 270, 140, 84, k=out_back((s - .9) / .25) if s > .9 else 0, rot=.03, col=RED, drop=None, edge=PAPER)
def c9(c, t, u, d):
    """Less wall, and then a picture of a vent."""
    night(c, 960, 460, 950, .5); slab(c, 260, 60, 1660, 880, PAPER, d=(-14, -12), lw=9); r = random.Random(8); [dot(c, r.uniform(290, 1630), r.uniform(90, 850), r.uniform(2, 7), INK) for _ in range(200)]; s = since('men6', 'less'); k = ease((s + .3) / .8) * .30 + .40
    with At(c, 960, 470, k): grille(c, 0, 0, 720, open_=1); [slab(c, x, -200, x + 30, 210, COAL, d=(-6, 0), lw=5) for x in (-60, 60)]
    q = on('men6', 'cardboard', d=.45, lead=.2)
    if q > 0: grille(c, lerp(2300, 960, q), 470 + 10 * (1 - q), 900, card=True, rot=.10 * (1 - q)); (hand(c, lerp(2300, 960, q) + 400, 660, .9, rot=-.5, pose='pinch', sleeve=PAPER) if since('men6', 'painted') < .6 else None)
    saylabel(c, 'men6', 'painted', 'CARDBOARD', 960, 820, 72, rot=-.02, col=PAPER, paper=RED)
q = A
SHOTS_a = [(0, a1), (q('open1', 'officer') - .35, a2), (S0('q1') - .08, a3), (S0('q2') - .06, a4), (S0('open2') - .06, a5), (q('open2', 'all') - .3, a6), (S0('open3') - .08, a7), (q('open3', 'from') - .1, a8), (S0('open4') - .08, a9), (q('open4', 'that') - .1, a10), (S0('open5') - .08, a11), (q('open5', 'and') - .15, a12),
 (S0('rock1') - .4, b1), (S0('rock2') - .08, b2), (q('rock2', 'isnt') + .35, b3), (S0('rock3') - .08, b4), (q('rock3', 'all') - .1, b5), (q('rock3', 'so') - .1, b6), (S0('rock4') - .08, b7), (q('rock4', 'three') - .1, b8), (S0('rock5') - .08, b9), (q('rock5', 'hold') - .1, b10),
 (S0('men1') - .4, c1), (q('men1', 'bank') - .1, c1b), (S0('men2') - .08, c2), (q('men2', 'that') - .1, c2b), (S0('men3') - .08, c3), (q('men3', 'time') - .1, c4), (q('men3', 'but') - .1, c5), (S0('men4') - .08, c6), (q('men4', 'but') - .1, c7), (S0('men5') - .08, c8), (S0('men6') + .05, c9)]
TURNS_a = dict(a5='ink', a7='left', a9='down', a11='ink', b1='ink', b3='up', b7='left', b9='left', c1='ink', c3='right', c6='left', c9='up')
BARE_a = ['a9']
