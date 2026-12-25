"""CL01, first part: the opening, the bag, the billiard table."""
from cgl01_base import *
def x1(c, t, u, d):
    """A banker and a stone."""
    night(c, 1180, 420, 760, .8)
    with Cam(c, 1 + .06 * u, 1100, 420):
        bust(c, 'ralston', 700, 470, 170, look=.7, armR=(70, 88), armL=(10, 6)); hand(c, 1250, 420, 1.1, rot=-.10, pose='pinch', sleeve=COAL); gem(c, 1240, 380, 118, 'diamond', .12, shine=ramp(t, .5, .8) * (.6 + .4 * math.sin(t * 6)))
    if since('open1', 'banker') > 0: label(c, 'A BANKER', 1500, 200, 70, rot=.02)
def x2(c, t, u, d):
    night(c, 960, 380, 900, .7)
    bust(c, 'gen1', 560, 470, 150, look=.8); bust(c, 'gen2', 1370, 470, 150, look=-.8, beard=False); gem(c, 965, 560, 130, 'diamond', .1 * math.sin(t * 2), shine=.7 + .3 * math.sin(t * 7)); label(c, 'TWO GENERALS', 960, 170, 70, rot=-.02)
def x3(c, t, u, d):
    rect(c, 0, 0, W, H, INK); rays(c, 960, 480, 20, 0, 1500, RED, turn=t * .05)
    k = on('open1', 'look', n=1) if False else 1
    bust(c, 'tiff', 960, 430, 215, armL=(10, 6), armR=(10, 6))
    with At(c, 1000 + 210, 760, 1): hand(c, 0, 0, .95, rot=-.35, pose='pinch', sleeve=INK); gem(c, -8, -46, 78, 'diamond', .1, shine=.8)
    label(c, 'THE JEWELER', 400, 240, 70, rot=-.03)
    if since('open1', 'two', 2) > -.05: big(c, 'TWO DAYS', 420, 480, 170, rot=-.04, k=popin('open1', 'two', n=2))
def x4(c, t, u, d):
    night(c, 960, 460, 1000, 1.0, .25)
    z = 1 + .05 * u
    with Cam(c, z, 960, 460): gem(c, 960, 440, 330, 'diamond', 0, shine=.8 + .2 * math.sin(t * 5))
    if since('open2', 'real') > -.06: big(c, 'REAL', 960, 850, 260, col=RED, edge=PAPER, drop=INK, rot=-.05, k=popin('open2', 'real'))
def x5(c, t, u, d):
    """Down from the stones to the ground, which gives way."""
    k = ease((since('open3', 'fake') + .35) / .7)
    with Cam(c, 1, 960, 540, dy=-600 * k):
        night(c, 960, 430, 900, .8); rect(c, 0, 1070, W, 1700, INK); gem(c, 620, 470, 180, 'diamond', -.08, shine=.8); gem(c, 1300, 470, 175, 'ruby', .1, shine=.8 * on('open3', 'rubies'))
        if since('open3', 'real') > 0: big(c, 'REAL', 620, 830, 130, k=popin('open3', 'real'), rot=-.04)
        if since('open3', 'real', 2) > 0: big(c, 'REAL', 1300, 830, 130, k=popin('open3', 'real', n=2), rot=.03)
        ink(c, [(-60, 1800), (-60, 1110), (300, 1086), (800, 1108), (1300, 1084), (W + 60, 1106), (W + 60, 1800)], PAPER, smooth=False, d=(0, -22)); r = random.Random(4); [line(c, [(a, b), (a + r.uniform(40, 150), b + r.uniform(-8, 8))], 5, INK) for a, b in [(r.uniform(0, 1800), r.uniform(1150, 1640)) for _ in range(24)]]
        if since('open3', 'fake') > -.05: big(c, 'FAKE', 960, 1470, 330, col=RED, edge=INK, drop=None, k=popin('open3', 'fake'), rot=-.03)
def x6(c, t, u, d):
    """The hill, and people who pay for it."""
    mesa(c, 640, 'night'); n = on('open4', 'half', d=1.0)
    for i, nm in enumerate(('ralston', 'gen1', 'tiff', 'gen2', 'harp')): x = 250 + 350 * i; who(c, nm, x, 1010 + 10 * math.sin(t * 2.6 + i), 520, back=False, look=0, armR=(40 + 14 * math.sin(t * 5 + i), 60), eyes='dot')
    for i in range(14): q = (t * .55 + i / 14) % 1; x = 250 + 350 * (i % 5) + 60; coins(c, lerp(x, 1330, q), lerp(700, 420, q) - 190 * math.sin(math.pi * q), 1, 26)
    if since('open4', 'half') > -.1: big(c, money(500000 * n) + '+', 960, 230, 190, k=popin('open4', 'half'), rot=-.02)
def x7(c, t, u, d):
    """An empty chair in the light."""
    rect(c, 0, 0, W, H, INK); beam(c, 960, -60, math.pi / 2, .62, 1120, PAPER); tint(c, [(600, 940), (1320, 940), (1380, 1080), (540, 1080)], INK, k=.3)
    witness_chair(c, 960, 930); label(c, 'WITNESS', 960, 716, 56)
    if since('open4', 'asking') > .1: big(c, '?', 960, 420, 260, col=RED, drop=None, k=popin('open4', 'asking', lead=-.1))
def witness_chair(c, x, y):
    slab(c, x - 150, y - 470, x - 122, y, INK, d=(-6, 0)); slab(c, x + 122, y - 470, x + 150, y, INK, d=(-6, 0)); [slab(c, x - 130, y - 440 + 66 * i, x + 130, y - 410 + 66 * i, INK, d=(-6, -5), lw=5) for i in range(3)]; ink(c, [(x - 170, y - 210), (x + 170, y - 210), (x + 196, y - 160), (x - 196, y - 160)], COAL, smooth=False, d=(-9, -8)); [slab(c, x + k * 170 - 14, y - 160, x + k * 170 + 14, y + 10, INK, d=(-6, 0)) for k in (-1, 1)]
def x8(c, t, u, d):
    """The ant takes the chair."""
    rect(c, 0, 0, W, H, INK); beam(c, 960, -60, math.pi / 2, .62, 1120, PAPER); witness_chair(c, 960, 930); k = ease(ramp(t, .1, 1.25))
    q = min(1, k * 1.25)
    if t > 1.75:
        z = ease(ramp(t, 1.75, 2.15)); c.save(); c.set_source_rgba(*RED, 1); c.arc(960, 560, 1300 * z, 0, 7); c.clip(); rect(c, 0, 0, W, H, RED); rays(c, 960, 620, 22, 0, 1500, INK, turn=t * .06); dot(c, 960, 640, 440, INK); dot(c, 960, 640, 424, PAPER); ant(c, 960, 860, 1.75, t, 0, look=math.sin(t * 2)); big(c, 'THE WITNESS', 960, 236, 200, k=out_back(ramp(t, 2.0, 2.3), 2), rot=-.02); c.restore()
    else: ant(c, lerp(80, 968, k), 720 if k > .72 else lerp(930, 720, ease((k - .45) / .27)), .62, t, k < 1, rot=-.5 * math.sin(math.pi * clamp((k - .45) / .27)))
# ---- 1 the bag ----
def x9(c, t, u, d):
    """San Francisco at night, 1870."""
    rect(c, 0, 0, W, H, INK); moon(c, 1560, 210, 90); stars(c, 60, 400); halftone(c, 'bay', lambda X, Y: .5 * np.clip((Y - 420) / 300, 0, 1) * (Y < 760), PAPER)
    with Cam(c, 1.0 + .05 * u, 700, 700):
        for j, (y, h) in enumerate(((820, (90, 170)), (960, (130, 260)))):
            r = random.Random(20 + j); x = -40
            while x < W + 40:
                w = r.uniform(120, 200); yy = y - 170 * math.sin(clamp((x - 100) / 1100) * math.pi) * (1 - .3 * j); hh = r.uniform(*h); ink(c, [(x, H + 60), (x, yy - hh), (x + w / 2, yy - hh - 54), (x + w, yy - hh), (x + w, H + 60)], INK if j else COAL, smooth=False, d=(-9, -8), lw=4, tone=False); [rect(c, x + 26 + 46 * i, yy - hh + 34 + 74 * q, x + 48 + 46 * i, yy - hh + 78 + 74 * q, PAPER) for i in range(int((w - 40) // 46)) for q in range(4) if r.random() < .3]; x += w + 4
        for i, (x, h) in enumerate(((1430, 330), (1600, 270), (1760, 350))): line(c, [(x, 800), (x, 800 - h)], 10, PAPER); line(c, [(x - 70, 800 - h * .7), (x + 70, 800 - h * .7)], 6, PAPER); line(c, [(x - 52, 800 - h * .45), (x + 52, 800 - h * .45)], 6, PAPER)
    chapter(c, t, 1, 'THE BAG')
    if since('bag1', 'November') > -.05: label(c, 'NOVEMBER 1870', 960, 320, 80, rot=-.02)
def office(c, x=1330):
    night(c, 1330, 420, 800, .8); lamp(c, x); floor(c, 900); slab(c, 1640, 210, 1850, 900, COAL, d=(-12, -8)); [slab(c, 1662, 240 + 130 * i, 1828, 350 + 130 * i, INK, d=(-6, -6), lw=5) for i in range(5)]
def x10(c, t, u, d):
    office(c); slab(c, 70, 170, 400, 900, INK, d=(-12, -10)); k = ease(ramp(t, .2, 1.8))
    who(c, 'roberts', 1390, 990, 700, look=-1, armL=(26, 50)); table(c, 1330, 730, 620); rect(c, 0, 908, W, H, INK)
    who(c, 'slack', lerp(-200, 330, k), 1010, 730, look=1, walk=.6 * math.sin(t * 9) * (k < 1)); hl, hr = who(c, 'arnold', lerp(-40, 620, k), 1030, 760, look=1, walk=.6 * math.sin(t * 9 + 1) * (k < 1), armR=(18, 26)); bag(c, hr[0] + 12, hr[1] + 150, .58)
def x11(c, t, u, d):
    """The bag, close, and a hand that lies on it."""
    night(c, 960, 520, 800, .9, .2); slab(c, -20, 800, W + 20, H + 20, COAL, d=(0, -12)); bag(c, 960, 860, 1.9, rot=.02 * math.sin(t * 2)); k = ease(ramp(t, .5, .9)); hand(c, 1130, lerp(1500, 640, k), 1.2, rot=-.5, pose='flat' if False else 'grip', sleeve=COAL)
def x12(c, t, u, d):
    rect(c, 0, 0, W, H, INK); [flat(c, p, col) for p, col in (([(0, 0), (1010, 0), (910, H), (0, H)], RED),)]; rays(c, 460, 460, 16, 0, 1000, INK, .22, .1) if 0 else None
    halftone(c, 'cous', lambda X, Y: .6 * np.clip(1 - np.hypot(X - 1430, Y - 430) / 620, 0, 1), PAPER)
    s = .5 + .5 * math.sin(t * 9); sp = since('bag2', 'talking') > -1.1 and since('bag2', 'slack', 2) < 0
    bust(c, 'arnold', 470, 440, 170, look=.6, mouth='talk'); bust(c, 'slack', 1450, 440, 170, look=-.6)
    line(c, [(1010, 0), (910, H)], 14, PAPER)
    if since('bag2', 'Philip') > 0: label(c, 'PHILIP ARNOLD', 440, 860, 64, rot=-.02)
    if since('bag2', 'John') > 0: label(c, 'JOHN SLACK', 1480, 860, 64, rot=.02)
    if since('bag2', 'talking') > -.9: bubble(c, 760, 170, 250, 150, (640, 330)); [dot(c, 690 + 70 * i, 172 - 10 * abs(math.sin(t * 7 + i)), 16, INK) for i in range(3)]
    if since('bag2', 'silence') > -.9: big(c, '...', 1180, 190, 200, drop=None, k=popin('bag2', 'silence', lead=.8))
def x13(c, t, u, d):
    night(c, 960, 640, 900, .9, .1); slab(c, -20, 860, W + 20, H + 20, COAL, d=(0, -12)); k = since('bag3', 'rough')
    bag(c, 960, 900, 1.5 + (.06 * math.sin(k * 30) * math.exp(-k * 5) if k > 0 else 0), open_=k > -.05)
    if k > -.05: rays(c, 960, 460, 14, 260, 520, PAPER, turn=t * .1, k=.25); bubble(c, 960, 250, 1240, 230, (960, 470)); put(c, 'ROUGH DIAMONDS', 960, 320, 170, RED, font='Anton')
def x14(c, t, u, d):
    """A secret, and how long it lasts."""
    office(c, 1000); k = on('bag4', 'until', d=.5); o = on('bag4', 'left', d=.3)
    slab(c, 90, 150, 470, 900, INK, d=(-12, -10), lw=8); rect(c, 118, 178, 442, 900, PAPER if o < .9 else INK); x = lerp(620, 250, k)
    if o < .9: who(c, 'arnold', x, 960 - 40 * k, 660 - 60 * k, back=k > .2, walk=.6 * math.sin(t * 9) * (0 < k < 1))
    if o > .1: slab(c, 118, 178, lerp(118, 442, o), 900, COAL, d=(-10, -10)); dot(c, 118 + 290 * o, 560, 16, RED)
    rect(c, 0, 908, W, H, INK); r = since('bag4', 'room')
    if r < -.1: who(c, 'roberts', 1180, 1000, 740, look=-1, armL=(10, 6), mouth='flat'); label(c, 'NOT A WORD', 1440, 330, 50, rot=.03)
    else: g = clamp((r + .1) / .9); who(c, 'roberts', 1180 + 900 * ease(g), 1000 - 26 * abs(math.sin(t * 12)), 740, look=1, armL=(60, 70), armR=(76, 60), walk=math.sin(t * 13), mouth='talk', eyes='wide', lean=.12)
    if r > 0: big(c, 'WELL, UNTIL NOW', 960, 300, 150, k=popin('bag4', 'room'), rot=-.03)
def x15(c, t, u, d):
    night(c, 1300, 420, 800, .8); slab(c, 90, 250, 830, 930, COAL, d=(-14, -12), lw=8); ink(c, [(60, 250), (460, 110), (860, 250)], COAL, smooth=False, d=(-12, -10), lw=8); [slab(c, 130 + 176 * i, 340, 196 + 176 * i, 930, PAPER, d=(-14, 0), lw=6) for i in range(4)]; slab(c, 90, 262, 830, 336, INK, d=None); put(c, 'BANK OF CALIFORNIA', 460, 318, 54, PAPER); floor(c, 926)
    who(c, 'ralston', 1560, 1010, 760, look=-1, eyes='wide', armL=(36, 80)); who(c, 'roberts', 1130, 1010, 720, look=1, mouth='talk', armR=(74, 30 + 12 * math.sin(t * 8))); label(c, 'WILLIAM RALSTON', 1480, 170, 52, rot=.02)
def x16(c, t, u, d):
    """The secret crosses an ocean, and Harpending comes back along the same line."""
    rect(c, 0, 0, W, H, INK); [line(c, [(x, 0), (x + 60, H)], 2, PAPER, a=.13) for x in range(-60, W, 90)]; [line(c, [(0, y), (W, y)], 2, PAPER, a=.13) for y in range(0, H, 90)]
    ink(c, [(-60, 120), (300, 90), (620, 170), (760, 300), (640, 470), (560, 620), (380, 760), (240, 640), (120, 560), (-60, 400)], COAL, d=(-12, -12), lw=7); ink(c, [(1430, 190), (1500, 150), (1540, 260), (1600, 380), (1560, 450), (1420, 460), (1450, 340)], COAL, d=(-10, -10), lw=7); ink(c, [(1300, 280), (1370, 260), (1390, 360), (1320, 400)], COAL, d=(-8, -8), lw=6); ink(c, [(1600, 560), (1760, 470), (1990, 420), (1990, 900), (1640, 820)], COAL, d=(-10, -10), lw=7)
    a, b = (190, 470), (1545, 420); P = [(lerp(a[0], b[0], q / 20), lerp(a[1], b[1], q / 20) - 250 * math.sin(math.pi * q / 20)) for q in range(21)]; k = ease(ramp(t, .1, 1.5)); r = on('bag5', 'comes', d=1.6)
    trace(c, P, k, 14, dash=[22, 24]); pin(c, a, None); pin(c, b, None, k=k > .95); label(c, 'SAN FRANCISCO', 330, 560, 44); label(c, 'LONDON', 1660, 500, 44)
    if k > .95 and r <= 0: bust(c, 'harp', 1300, 640, 105, look=-.5, eyes='wide', mouth='o')
    if r > 0: p = along(P[::-1], 40)[int(39 * r)]; Q = [(lerp(b[0], a[0], q / 20), lerp(b[1], a[1], q / 20) + 270 * math.sin(math.pi * q / 20)) for q in range(21)]; e = trace(c, Q, r, 14); boat(c, e[0], e[1] + 14, .8)
    label(c, 'ASBURY HARPENDING', 1300, 860, 50) if k > .95 and r <= 0 else None
def boat(c, x, y, s): 
    with At(c, x, y, s): ink(c, [(-130, -50), (140, -50), (100, 10), (-100, 10)], INK, smooth=False, d=(-7, -7)); slab(c, -60, -84, 70, -50, PAPER, d=(-6, -6), lw=5); slab(c, -14, -150, 22, -84, RED, d=(-6, 0), lw=5); [line(c, [(k, -50), (k, -190)], 7, PAPER) for k in (-90, 96)]
N1 = [('ROBERTS', INK, 'bag4'), ('RALSTON', INK, 'bag5'), ('HARPENDING', INK, 'bag5')]
def x17(c, t, u, d):
    """Meet the scale."""
    night(c, 960, 480, 1000, .55); q = [('ROBERTS', COAL, ease((since('bag6', 'everybody') + .1) / .35)), ('RALSTON', COAL, ease((since('bag6', 'everybody') - .45) / .35)), ('HARPENDING', COAL, ease((since('bag6', 'everybody') - 1.0) / .35))]
    m = sum(1 for a in q if a[2] >= 1) / 3; tl = .42 * ease(ramp(sum(a[2] for a in q), .8, 3)); scale(c, tl, q, heads=since('bag6', 'scale') > 0)
    if since('bag6', 'side', 2) > -.2: arrow(c, 1385, 210 + 10 * math.sin(t * 6), 70)
def arrow(c, x, y, s, col=RED, rot=0):
    with At(c, x, y, s / 70, rot): ink(c, [(-24, -90), (24, -90), (24, 0), (62, 0), (0, 72), (-62, 0), (-24, 0)], col, smooth=False, d=None, lw=8)
def x18(c, t, u, d):
    """The other pan. Nothing in it."""
    night(c, 960, 480, 900, .8, .1); w = 620
    for q in (-1, 1): line(c, [(960, -120), (960 + q * w * .95, 660)], 11, PAPER)
    ink(c, [(960 - w, 660), (960 + w, 660), (960 + w * .74, 800), (960 - w * .74, 800)], COAL, smooth=False, d=(-12, -14), lw=10); label(c, 'WHAT WE KNOW', 960, 740, 62)
    if since('bag7', 'empty') > -.05: big(c, 'NOTHING', 960, 560, 210, col=PAPER, k=popin('bag7', 'empty'), rot=-.03)
def x19(c, t, u, d):
    """A bookkeeper at his desk."""
    rect(c, 0, 0, W, H, INK); pool(c, 700, 440, 720, core=.1, top=.8); lamp(c, 700, 0, 120); who(c, 'arnold', 700, 1120, 860, look=.3, hat=None, hair_='x', armL=(30, 74), armR=(34, 78), eyes='shut', shadow=False); slab(c, 160, 790, 1290, H + 20, COAL, d=(-14, -14), lw=8); ink(c, [(470, 760), (700, 780), (930, 760), (960, 820), (700, 838), (440, 820)], PAPER, smooth=False, d=None); line(c, [(700, 780), (700, 838)], 5, INK); [slab(c, 1000, 760 - 26 * i, 1190, 786 - 26 * i, (RED, PAPER, COAL)[i % 3], d=(-6, -5), lw=5) for i in range(4)]
    if since('bag8', 'at') > -.1:
        k = popin('bag8', 'at'); sw = .05 * math.sin(t * 4) * math.exp(-max(0, since('bag8', 'at')) * .8)
        with At(c, 1530, 0, 1, sw): [line(c, [(q * 220, 0), (q * 220, 220 * k)], 7, PAPER) for q in (-1, 1)]; slab(c, -290, 220 * k, 290, 220 * k + 330, PAPER, d=(-10, -10), lw=9); put(c, 'THE', 0, 220 * k + 66, 44); put(c, 'DIAMOND', 0, 220 * k + 174, 118, RED, font='Anton'); put(c, 'DRILL COMPANY', 0, 220 * k + 236, 52); gem(c, 0, 220 * k + 290, 26)
def drillbit(c, x, y): pass
def x19b(c, t, u, d):
    """Nobody finds that interesting."""
    night(c, 960, 420, 950, .75)
    for i, nm in enumerate(('roberts', 'ralston', 'harp')): q = ease(ramp(t, .25 + .22 * i, .55 + .22 * i)); who(c, nm, 420 + 540 * i, 1060, 780, look=(.4, 0, -.4)[i], armL=(lerp(8, 42, q), lerp(6, 88, q)), armR=(lerp(8, 42, q), lerp(6, 88, q)), eyes='dot', mouth='flat')
    if since('bag8', 'interesting') > -.3: label(c, 'HM? NO.', 960, 150, 76, rot=-.02)
# ---- 2 the billiard table ----
def x20(c, t, u, d):
    """Slack's share, in two halves."""
    night(c, 1200, 440, 900, .7); k1, k2 = on('tab1', 'half', d=.3), on('tab1', 'half', d=.3, n=2)
    who(c, 'slack', 400, 1040, 820, look=1, armR=(76, 10), armL=(10, 6)); chapter(c, t, 2, 'THE BILLIARD TABLE')
    if since('tab1', 'hundred') > -.1: big(c, '$100,000', 1240, 350, 190, k=popin('tab1', 'hundred'), rot=-.02)
    if k1 > 0: notes_(c, 990, lerp(1200, 720, k1), 300, 6); label(c, 'NOW', 1020, 850, 56)
    if k2 > 0:
        with At(c, 1500, lerp(1200, 690, k2)): c.set_line_width(7); c.set_dash([20, 16]); c.rectangle(-150, -66, 300, 132); c.set_source_rgb(*RED); c.stroke(); c.set_dash([])
        label(c, 'AFTER ONE MORE TRIP', 1500, 850, 50)
def x21(c, t, u, d):
    """The line does not go to the diamond field."""
    rect(c, 0, 0, W, H, INK); [line(c, [(x, 0), (x + 60, H)], 2, PAPER, a=.13) for x in range(-60, W, 90)]; [line(c, [(0, y), (W, y)], 2, PAPER, a=.13) for y in range(0, H, 90)]
    ink(c, [(-60, 120), (300, 90), (620, 170), (760, 300), (640, 470), (560, 620), (380, 760), (240, 640), (120, 560), (-60, 400)], COAL, d=(-12, -12), lw=7); ink(c, [(1430, 190), (1500, 150), (1540, 260), (1600, 380), (1560, 450), (1420, 460), (1450, 340)], COAL, d=(-10, -10), lw=7); ink(c, [(1300, 280), (1370, 260), (1390, 360), (1320, 400)], COAL, d=(-8, -8), lw=6)
    P = [(lerp(190, 1545, q / 20), lerp(470, 420, q / 20) + 210 * math.sin(math.pi * q / 20)) for q in range(21)]; k = ease(ramp(since('tab2', 'trip'), -.6, 1.1)); e = trace(c, P, k, 15); boat(c, e[0], e[1] + 10, .75) if .24 < k < 1 else None; pin(c, (190, 470), None)
    if since('tab2', 'london') > -.05: big(c, 'LONDON', 1500, 690, 190, k=popin('tab2', 'london'), rot=-.03)
    label(c, 'DIAMOND FIELD (THEY SAY)', 420, 240, 40, rot=-.03); arrow(c, 380, 320, 40, PAPER) if 0 else gem(c, 330, 330, 34)
def shop(c):
    night(c, 1240, 400, 800, .8); lamp(c, 1240, 0, 90); [(slab(c, 1000 + 0 * i, 300 + 150 * i, 1840, 316 + 150 * i, PAPER, d=None, lw=4), [slab(c, 1030 + 100 * j, 232 + 150 * i, 1100 + 100 * j, 300 + 150 * i, INK if (i + j) % 3 else RED, d=(-6, -5), lw=5) for j in range(8)]) for i in range(2)]
def x22(c, t, u, d):
    shop(c); who(c, 'keller', 1400, 1100, 800, look=-1, armL=(44, 60)); slab(c, 760, 760, W + 20, H + 20, COAL, d=(-14, -14), lw=8); heap(c, 1010, 760, 300, 30, 24, 3, .5); label(c, 'LEOPOLD KELLER', 1510, 860, 50) if since('tab3', 'leopold') > 0 else None
    k = ease(ramp(t, .1, 1.2)); who(c, 'slack', lerp(-300, 220, k), 1060, 800, look=1, walk=.5 * math.sin(t * 9) * (k < 1)); who(c, 'arnold', lerp(-100, 540, k), 1080, 830, look=1, walk=.5 * math.sin(t * 9 + 1) * (k < 1), armR=(50, 30)); label(c, 'LONDON, JULY 1871', 420, 150, 56, rot=-.02)
    if since('tab3', 'twenty') > -.1: big(c, '$20,000', 960, 380, 170, k=popin('tab3', 'twenty'), rot=-.04)
def x23(c, t, u, d):
    """Two visiting cards. The ink is not quite dry."""
    rect(c, 0, 0, W, H, RED); halftone(c, 'cards', lambda X, Y: .5 * np.clip((Y - 300) / 800, 0, 1), INK); k2 = on('tab3', 'burcham', d=.3); z = since('tab3', 'burcham') - .75
    for i, (a, b, x, y, rot, k) in enumerate((('AUNDEL', 'ARNOLD', 580, 400, -.05, on('tab3', 'call', d=.3)), ('BURCHAM', 'SLACK', 1320, 520, .04, k2))):
        if k <= 0: continue
        with At(c, x, lerp(-300, y, out_back(k, 1.4)), 1, rot):
            sheet(c, 0, 0, 660, 330); put(c, 'MR', 0, -70, 50)
            put(c, a, 0, 70, 128, INK, font='Anton')
            if z > .0: line(c, [(-250, 30), (-250 + 500 * ease(z / .25), 24)], 14, RED); put(c, b, 0, 140, 62, RED, font='Special Elite') if z > .3 else None
def x25(c, t, u, d):
    """A station, and one pack."""
    night(c, 700, 420, 900, .7); moon(c, 1640, 180, 70); rect(c, 0, 850, W, 858, PAPER); loco(c, lerp(1420, 1580, ease(u)), 850, .92, t * .3, 3); rect(c, 0, 870, W, H, INK); floor(c, 880)
    who(c, 'harp', 380, 1050, 640, look=1, armR=(50, 40)); hl, hr = who(c, 'arnold', 860, 1060, 680, look=-1, armL=(46, 30), mouth='talk'); bag(c, hl[0], hl[1] + 126, .5); who(c, 'slack', 1180, 1050, 650, look=-1, eyes='shut')
    if since('tab5', 'two') > -.05 and since('tab5', 'but') < -.1: bubble(c, 1000, 220, 400, 190, (900, 390)); [bag(c, 900 + 190 * i, 300, .52) for i in range(2)]
def x26(c, t, u, d):
    """What Arnold says happened."""
    rect(c, 0, 0, W, H, INK); stars(c, 40, 260); ink(c, [(-60, 420), (300, 300), (700, 400), (1200, 280), (1700, 380), (W + 60, 300), (W + 60, 600), (-60, 600)], COAL, smooth=False, d=(-10, -10))
    rect(c, 0, 560, W, H, INK); [line(c, [(x - 60 + 120 * q / 6 * 1 + ((t * 190 + j * 77) % 300) - 150, 610 + 84 * j + 14 * math.sin(q + t * 4 + j)) for q in range(0, 7)], 7, PAPER, smooth=True, a=.9) for j in range(6) for x in range(-100, W + 200, 300)]
    a = .20 + .10 * math.sin(t * 4)
    with At(c, 900, 700 + 12 * math.sin(t * 3), 1, a): [slab(c, -330, -24 + 0 * i, 330, 26, COAL, d=(-9, -8), lw=7) for i in (0,)]; [line(c, [(-320 + 128 * i, -22), (-320 + 128 * i, 24)], 6, PAPER) for i in range(6)]; bag(c, -120, -24, .62); who(c, 'arnold', 130, -16, 400, look=1, eyes='wide', armL=(100, 20), armR=(110, 10), mouth='o')
    k = ramp(since('tab5', 'lost'), -.1, 1.0); bag(c, 1180 + 260 * k, 640 + 330 * k * k - 160 * math.sin(math.pi * min(1, k * 1.4)) * (k < .72), .62, 2.2 * k) if k < 1 else [ring(c, 1440, 900, 40 + 50 * i + 80 * (since('tab5', 'lost') - 1), 6, PAPER) for i in range(2)]
    label(c, 'ACCORDING TO ARNOLD', 440, 170, 54, rot=-.02)
def x27(c, t, u, d):
    """Two ways to tell it."""
    rect(c, 0, 0, W, H, INK); flat(c, [(0, 0), (930, 0), (990, H), (0, H)], PAPER); line(c, [(930, 0), (990, H)], 14, INK); halftone(c, 'half', lambda X, Y: .7 * np.clip(1 - np.hypot(X - 1440, Y - 480) / 640, 0, 1) * (X > 990), PAPER)
    bag(c, 330, 640, 1.0); bag(c, 640, 640, 1.0); bag(c, 1290, 640, 1.0, open_=False)
    if since('tab6', 'lose') > -.1:
        c.set_line_width(8); c.set_dash([22, 16]); c.new_path(); curve(c, [(1480, 640), (1450, 550), (1504, 450), (1554, 414), (1646, 414), (1696, 450), (1750, 550), (1720, 640)]); c.set_source_rgb(*RED); c.stroke(); c.set_dash([]); big(c, 'LOST', 1600, 580, 100, col=RED, drop=None, k=popin('tab6', 'lose'))
    if since('tab6', 'story') > -.1: big(c, 'A STORY', 470, 850, 140, col=INK, edge=PAPER, drop=None, k=popin('tab6', 'story'), rot=-.03)
    if since('tab6', 'truth') > -.1: big(c, 'THE TRUTH', 1460, 850, 140, col=RED, edge=PAPER, drop=None, k=popin('tab6', 'truth'), rot=.03)
def billiard(c, sheet_=1.0):
    rect(c, 0, 0, W, H, INK); [line(c, [(0, y), (W, y)], 3, PAPER, a=.25) for y in range(40, H, 90)]; slab(c, 210, 110, 1710, 900, COAL, d=(-16, -16), lw=10); rect(c, 280, 180, 1640, 830, INK); tint(c, [(280, 180), (1640, 180), (1640, 830), (280, 830)], PAPER, 'hatch', .16, 14); [dot(c, x, y, 44, INK) or ring(c, x, y, 44, 7, PAPER) for x in (290, 960, 1630) for y in (190, 820)]
    if sheet_ > 0: k = sheet_; r = random.Random(8); P = [(360, 230), (700, 214), (1100, 240), (1560, 220), (1580, 500), (1556, 780), (1200, 800), (760, 780), (370, 796), (346, 520)]; c.save(); c.rectangle(0, 0, 200 + 1500 * k, H); c.clip(); ink(c, P, PAPER, d=(-14, -12), lw=7); [line(c, [(r.uniform(400, 1450), r.uniform(260, 740)), (r.uniform(400, 1500), r.uniform(260, 740))], 3, INK, a=.25) for _ in range(4)]; c.restore()
def spill(c, k, sd=2, n=90, x=960, y=510):
    r = random.Random(sd); kinds = ('diamond', 'ruby', 'diamond', 'garnet', 'sapphire', 'ruby', 'diamond')
    for i in range(n):
        a, q = r.uniform(0, 6.28), r.random() ** .6; dl = r.uniform(0, .5); p = out_cubic((k - dl) / .5)
        if k > dl: gem(c, x + math.cos(a) * 520 * q * p, y + math.sin(a) * 230 * q * p, r.uniform(15, 34), kinds[i % 7], r.uniform(0, 3) + 3 * (1 - p))
def x28(c, t, u, d):
    k = on('tab7', 'sheet', d=.6, lead=.2); b = ramp(since('tab7', 'tip'), -.1, 1.4); billiard(c, k)
    if b > 0: spill(c, b)
    for i, (x, y, rot) in enumerate(((120, 520, 1.57), (1800, 520, -1.57))): hand(c, x + (60 if i == 0 else -60), y, .8, rot=rot, pose='flat', sleeve=(INK, COAL)[i], flip=i == 1)
    if b > 0: bag(c, 960, 300 - 190 * ease((b - .5) * 2), 1.0, 2.7 + .1 * math.sin(t * 20), open_=False)
def x29(c, t, u, d):
    """What Harpending saw."""
    rect(c, 0, 0, W, H, INK); rays(c, 960, -120, 30, 0, 1600, PAPER, turn=.05 * t, k=.35); r = random.Random(5); kinds = ('diamond', 'ruby', 'spinel', 'sapphire', 'garnet', 'emerald')
    for i in range(46): x, v, s = r.uniform(40, W - 40), r.uniform(.45, .9), r.uniform(24, 84); y = ((t * v + r.random()) % 1.25 - .12) * (H + 200); gem(c, x, y, s, kinds[i % 6], r.uniform(0, 3) + t * r.uniform(-2, 2))
    label(c, 'ASBURY HARPENDING, 1913', 960, 850, 46)
def x30(c, t, u, d):
    night(c, 960, 520, 850, .9, .1); slab(c, -20, 830, W + 20, H + 20, COAL, d=(0, -14)); heap(c, 700, 840, 900, 110, 34, 9, .46)
    if since('tab8', 'price') > -.1:
        with At(c, 1440, 470, popin('tab8', 'price'), .06): sheet(c, 0, 0, 560, 330); put(c, 'PRICE IN LONDON', 0, -84, 50); line(c, [(-220, -50), (220, -50)], 5)
        if since('tab8', 'twenty') > -.1: big(c, '$20,000', 1440, 580, 170, col=RED, edge=PAPER, drop=None, k=popin('tab8', 'twenty'), rot=.06)
s = S0
SHOTS_a = [(0, x1), (A('open1', 'two') - .06, x2), (A('open1', 'the') - .06, x3), (s('open2') - .08, x4), (s('open3') - .1, x5), (s('open4') - .12, x6), (A('open4', 'and') - .08, x7), (s('open5') - .1, x8),
 (s('bag1') - .3, x9), (A('bag1', 'two') - .1, x10), (A('bag1', 'they') - .1, x11), (s('bag2') - .1, x12), (s('bag3') - .1, x13), (s('bag4') - .1, x14), (s('bag5') - .1, x15), (A('bag5', 'he', 2) - .08, x16), (s('bag6') - .1, x17), (s('bag7') - .12, x18), (s('bag8') - .12, x19), (A('bag8', 'i') - .1, x19b),
 (s('tab1') - .4, x20), (s('tab2') - .1, x21), (s('tab3') - .1, x22), (A('tab3', 'they') - .1, x23), (s('tab5') - .1, x25), (A('tab5', 'but') - .1, x26), (s('tab6') - .1, x27), (s('tab7') - .1, x28), (s('h1') - .06, x29), (s('tab8') - .1, x30)]
TURNS_a = dict(x2='left', x4='ink', x6='up', x8='ink', x9='ink', x12='left', x15='left', x17='up', x19='right', x20='ink', x22='left', x25='ink', x27='up', x30='down')
