"""DL01, part b: chapter 2 (the thirty men) and chapter 3 (thirteen hundred metres)."""
from ddl01_base import *
from ddl01_a import men_row, deck, rail, desk, workshop, bench
def s_heads(c, t, u, d):
    """The thirty, front row close up; they look at each other."""
    sheet(c, rgb('E3BE8A'), 'dots'); 
    for row, (y, r, n) in enumerate(((330, 62, 11), (500, 76, 10), (700, 94, 9))):
        for i in range(n): x = lerp(60, 1860, (i + .5) / n); head(c, x, y + 5 * math.sin(t * 4 + i * 2 + row), r, i + row * 5, look=(math.sin(t * 2.2 + i * 1.3 + row), 0), mouth=('flat', 'o', 'frown')[(i + row) % 3], brow=-1 if i % 2 else 0, hair=('short', 'side', 'curls', None, 'rim')[(i * 2 + row) % 5], hat='cap' if (i + row) % 4 == 1 else None, hatcol=WAX)
    chapter(c, t, 2, 'THIRTY MEN')
def side(c, x0=1180):
    """The side of the ship as a wall that goes out of the picture."""
    cut(c, [(x0, -40), (x0 - 60, 420), (x0 + 40, 1120), (2000, 1120), (2000, -40)], HULL, sh=1.6, sd=3); [line(c, [(x0 - 40, 170 * i + 60), (1990, 170 * i + 40)], 6, shade(HULL, .3)) for i in range(1, 6)]
    for i in range(3):
        for j in range(2): x, y = x0 + 190 + 250 * i, 270 + 330 * j; box(c, x, y, 130, 130, INKY, sh=0, sd=5); box(c, x, y - 118, 150, 92, WAX, sh=.8, sd=6); disc(c, x, y - 118, 28, GOLD, 10, sh=.3); strip(c, x, y + 8, x - 50, y + 60, 56, MUST, 66, sh=1); disc(c, x - 50, y + 60, 24, INKY, 11, sh=0)
def s_quayside(c, t, u, d):
    sheet(c, SKY, 'dots'); cloud(c, 300, 200, .9); city(c, 700, -900, .8); quay(c, 830); side(c); who(c, 'hansson', 420, 1000, 780, armR=(80, 20), look=(1, 0), mouth='talk' if int(t * 6) % 2 else 'smile'); k = ease(ramp(t, 1.2, 2.2)); who(c, 'fleming', lerp(1500, 900, 1) + 260 * (1 - k), 1000, 800, look=(-1, 0), armL=(16, 8), mouth='flat', walk=math.sin(t * 9) * (1 - k))
    if since('tst2', 'Söfring') > 0 or t > .9: label(c, 'THE CAPTAIN', 400, 130, 62, CREAM, WAX, -.02)
    if since('tst2', 'vice') > 0: label(c, 'THE ADMIRAL', 890, 130, 62 * min(1.04, popin('tst2', 'vice')), CREAM, NAVY, .02)
def s_look(c, t, u, d):
    """The two look up at the deck."""
    sheet(c, SKY); cloud(c, 420, 260, 1.2); cut(c, [(620, 1120), (720, 330), (2000, 250), (2000, 1120)], HULL, sh=1.5, sd=2); strip(c, 690, 330, 1990, 250, 30, GOLD, sh=.6); [box(c, 900 + 260 * i, 560 - 16 * i, 110, 110, INKY, sh=0) for i in range(4)]; [box(c, 900 + 260 * i, 462 - 16 * i, 126, 76, WAX, sh=.7) for i in range(4)]
    [head(c, 820 + 118 * i, 262 - 7 * i + 8 * math.sin(t * 8 + i), 46, i + 1, look=(-1, 1), hair=('short', 'side', 'curls', None)[i % 4], hat='cap' if i % 4 == 0 else None) for i in range(9)]
    who(c, 'hansson', 250, 1330, 900, back=True, hat=True); who(c, 'fleming', 580, 1360, 900, back=True)
def s_planks(c, t, u, d):
    """The quay wall with planks as a gauge; the rail of the ship comes down one, two, three."""
    q = [since('tst3', 'leans') + .1, since('tst3', 'two') + .1, since('tst3', 'three') + .1]; n = sum(a > 0 for a in q); a = q[max(0, n - 1)] if n else 0; h = (0, .09, -.18, .29)[n] * ease(a / .6); h0 = (0, 0, .09, -.18)[n]; h = h + h0 * (1 - ease(a / .45)) if n > 1 else h
    sheet(c, (SKY, SKY2, rgb('E3BE8A'), rgb('D99A74'))[n]); sea(c, t, 660, (W1,)); m = clamp(since('tst3', 'run') * 3 - 1, -1, 1) if n < 2 else (-1 if n == 2 else 1) * ease(a * 3 + .3)
    end_on(c, 700, 660, 1.20, h, t, men=m, mast=False); glass_sea(c, t, 660)
    for i in range(3): f = i < n; y = 640 - 130 * i; k = popin('tst3', ('leans', 'two', 'three')[i], .25) if f else 0; slab(c, 1290, y - 52, 1760, y + 52, shade(OAK, .25), sh=-.2, edge=0, sd=i); (slab(c, 1290, y - 52 , 1290 + 470 * min(1, k), y + 52, (MUST, OCH, WAX)[i], sh=1, sd=i, tex='lines'), ink(c, ('ONE PLANK', 'TWO PLANKS', 'THREE PLANKS')[i], 1525, y + 24, 66, BROWN if i < 2 else CREAM)) if f and k > .5 else None
def s_wobble(c, t, u, d):
    sheet(c, NAVY, 'grid'); k = ramp(t, .1, 1.5); k2 = ramp(since('tst4', 'wobble', 2), -.1, 1.1); f = lambda u_: 150 * math.sin(u_ * 26)
    for y, s, col, kk, g, x0 in ((290, 'THIS SHIP', WAX, k, lambda q: .15 + 1.0 * q, 300), (690, 'A WOBBLE', W1, k2, lambda q: 1.1 * (1 - q) ** 1.3, 300)):
        line(c, [(560, y), (1780, y)], 4, shade(NAVY, -.3), 1, [10, 16]); label(c, s, x0, y, 62, CREAM, NAVY, -.02)
        pts = [(570 + 1190 * q, y - f(q) * g(q)) for q in np.linspace(0, max(.002, kk), int(4 + 90 * kk))]; line(c, [(a + 5, b + 8) for a, b in pts], 18, INKY, .5); line(c, pts, 18, col)
        if kk > 0: disc(c, *pts[-1], 24, CREAM, 11, sh=.6)
def s_stop2(c, t, u, d):
    sheet(c, SKY2, 'dots'); rail(c, 600); deck(c, 720); [sailor(c, 250 + 210 * i, 960 + 16 * (i % 2), 560, i + 1, lean=.16 * (-1) ** i, armL=(30, 30), armR=(30, 30), mouth='o', brow=-1, look=(1, 0), blink=int(t * 3 + i) % 4 == 0) for i in range(5)]; who(c, 'fleming', 1540, 1000, 880, armL=(lerp(100, 78, u), 60), look=(-1, 0), mouth='talk' if int(t * 6) % 2 else 'flat', brow=1)
def courtroom(c, col=PLUM):
    sheet(c, col, 'lines'); [slab(c, a, 60, a + 90, 850, shade(col, .22), sh=.8, sd=a) for a in (150, 1690)]; box(c, 960, 260, 280, 330, SKY2, sh=-.4); slab(c, 954, 95, 966, 425, OAK3, sh=.3); slab(c, -60, 850, W + 60, H + 60, OAK3, sh=1, sd=2)
def s_repeat(c, t, u, d):
    courtroom(c); who(c, 'matsson', 620, 1010, 880, armR=(60 + 10 * math.sin(t * 4), 50), armL=(20, 20), look=(1, 0), mouth='talk' if int(t * 7) % 2 else 'flat'); slab(c, 1080, 700, 1800, H + 60, OAK2, sh=1.2, sd=3); sailor(c, 1430, 960, 620, 6, coat=INKY, legless=True, hair='rim', haircol=rgb('CFC8BA'), glasses=True, armL=(30, 60), armR=(30, 40), look=(-.3, 1), stripe=None); slab(c, 1050, 690, 1830, 740, OAK, sh=1, sd=4); record(c, 1330, 690, 300, 70, .01, 4); quill(c, 1330 + 60 * math.sin(t * 6), 680, .6, .5)
    if since('tst5', 'Jöran') > 0 or t > 2.0: label(c, 'THE SHIP\u2019S MASTER', 600, 130, 66, CREAM, PINE, -.02)
def hold(c, t, lit=True):
    """Down in the bottom of the ship."""
    sheet(c, rgb('4A3022')); [strip(c, a, -40, b, 1000, 60, rgb('5E3E2B'), 80, sh=1) for a, b in ((60, 260), (520, 620), (960, 960), (1400, 1300), (1860, 1660))]; slab(c, -60, -60, W + 60, 110, OAK3, sh=1.4, sd=2); r = random.Random(2)
    for row in range(5): [disc(c, 60 + 128 * i + 60 * (row % 2), 690 + 74 * row, r.uniform(62, 82), shade(STONE_, .08 * ((i + row) % 4)), 9, sh=.7, rot=i) for i in range(16)]
def s_stones(c, t, u, d):
    hold(c, t); light(c, 1130, 420, 620, a=.55); who(c, 'fleming', 820, 860, 760, armR=(100, 30), look=(.6, 1), mouth='o'); 
    with At(c, 1130, 330 + 6 * math.sin(t * 3), 1, .06 * math.sin(t * 3)): line(c, [(0, -60), (0, 0)], 5, INKY); box(c, 0, 50, 84, 110, IRON, sh=.9); box(c, 0, 50, 56, 78, rgb('FFE39A'), sh=0)
    label(c, 'BALLAST', 1530, 250, 96, CREAM, NAVY, .02, sh=1.2) if since('tst5', 'ballast') > -.05 else None
def bust(c, name, t, col, tex='dots', way=1, x=960, talk=True, key=None, **k):
    """Close up of somebody who speaks. What he says is in the record."""
    sheet(c, col, tex); disc(c, x, 520, 470, shade(col, -.12), 26, sh=.6, sd=1); o = dict(look=(.7 * way, 0), mouth=('talk' if talk and int(t * 7) % 2 else 'flat')); o.update(k)
    if key and NOW[0] > S1(key): o['mouth'] = k.get('after', 'flat')
    o.pop('after', None); who(c, name, x, 1500, 1400, **o)
def quoted(c, s, y=130, x=1560, rot=.03): label(c, s, x, y, 46, CREAM, NAVY, rot, sh=.9)
def s_f1(c, t, u, d): bust(c, 'fleming', t, SKY2, way=-1, x=1080, key='f1', armL=(40, 40), brow=.6, look=(-.7, .7)); quoted(c, 'FROM THE COURT RECORD, 1628', 120, 460, -.02)
def s_upright(c, t, u, d):
    k = ease(ramp(since('tst7', 'more') + .1, 0, 2.0)); k2 = ease(ramp(since('tst7', 'then') + .1, 0, .8)); y = 560; dy = 74 * k + 14 * k2
    sheet(c, SKY); cloud(c, 1600, 210, 1.1); sea(c, t, y, (W1,)); end_on(c, 820, y + dy, 1.42, .015 * math.sin(t * 2), t, stones=1 + 1.0 * k, mast=False); glass_sea(c, t, y, .5)
    [disc(c, 820 + 60 * math.sin(i * 3), lerp(-60, 560, (t * 1.1 + i * .37) % 1), 24, STONE_, 9, sh=.8) for i in range(3) if .02 < k < .95]
    if since('tst7', 'upright') < 1.6 and k < .02 and t > .8: label(c, 'STONES', 1480, 790, 84, CREAM, NAVY, .02); arrow(c, 1220, 790, 200, 70, MUST, math.pi)
    if k2 > .05: arrow(c, 1290 + 14 * math.sin(t * 8), y - 40, 240, 90, WAX, math.pi); label(c, 'WINDOWS', 1590, y - 150, 92, CREAM, WAX, .02)
def s_few(c, t, u, d):
    a = since('tst8', 'falls') + .5; b = since('tst8', 'many') + .15; c.save(); c.rectangle(0, 0, 960, H); c.clip(); sheet(c, SKY2); sea(c, t, 560, (W1,)); end_on(c, 480, 560, .98, 1.05 * ease(a / 1.0) + .03 * math.sin(t * 2), t, stones=.25, mast=False, water=.0); glass_sea(c, t, 560); c.restore()
    c.save(); c.rectangle(960, 0, 960, H); c.clip(); sheet(c, rgb('CFC4A0')); sea(c, t + 2, 560, (W1,)); q = ease((b - .2) / 1.4); end_on(c, 1440, 570 + 70 * ease(b * 3) + 170 * q, .98, 0, t, stones=2.0, mast=False, water=.75 * q); glass_sea(c, t, 560); c.restore(); slab(c, 948, -40, 972, H + 40, OAK3, sh=1)
    label(c, 'TOO FEW', 480, 150, 90, CREAM, NAVY, -.02); 
    if b > 0: label(c, 'TOO MANY', 1440, 150, 90 * min(1.04, popin('tst8', 'many')), CREAM, NAVY, .02)
def s_problem(c, t, u, d):
    k = popin('tst8', 'ship'); sheet(c, PINE, 'grid'); s = 1; cut(c, [(120, 820), (240, 690), (430, 620), (620, 690), (760, 820)], STONE_, sh=1, smooth=False); r = random.Random(3); [disc(c, 440 + (j - (5 - i) / 2) * 104, 780 - 84 * i, 56, shade(STONE_, .08 * (j % 3)), 9, sh=.7, rot=j) for i in range(5) for j in range(6 - i)]; end_on(c, 1360, 620, 1.18, .04 * math.sin(t * 2.4), t, mast=False)
    if t > .5: strip(c, 200, 850, 680, 390, 44 * min(1, (t - .5) * 5), WAX, sh=1)
    if k: arrow(c, 1000, 300, 260, 110, MUST, .35); label(c, 'THE PROBLEM', 780, 190, 90 * min(1.04, k), CREAM, WAX, -.03, sh=1.2)
def s_m1(c, t, u, d): bust(c, 'matsson', t, rgb('A9C3B4'), way=1, x=840, key='m1', armL=(30, 140), armR=(30, 140), brow=-1, look=(.3, -.9)); quoted(c, 'THE SHIP\u2019S MASTER', 130, 1530, .02)
def s_f2(c, t, u, d): bust(c, 'fleming', t, ROSE, way=1, x=1040, key='f2', armR=(60, 70 + 12 * math.sin(t * 5)), brow=0, after='smile'); quoted(c, 'THE ADMIRAL', 130, 380, -.02)
def s_dead(c, t, u, d):
    workshop(c, .85); bench(c, 700, 1760); strip(c, 1000, 672, 1420, 660, 34, MUST, sh=.8); [line(c, [(1030 + 38 * i, 658), (1030 + 38 * i, 676)], 3, BROWN) for i in range(10)]; ship(c, 850, 672, .12, 0, ports=0, flags=False, sails=(1, 1, 1)); cut(c, [(330, 420), (470, 420), (520, 520), (530, 800), (270, 800), (280, 520)], shade(SAND, .12), sh=1); strip(c, 330, 420, 400, 340, 12, SAND, sh=.3); strip(c, 470, 420, 400, 340, 12, SAND, sh=.3); disc(c, 400, 336, 14, IRON, 9)
    light(c, 1480, 330, 760, rgb('FFD9A0'), .4 + .05 * math.sin(t))
def s_file(c, t, u, d):
    """Closer and closer to one line of the page."""
    z = 1 + 1.1 * ease(ramp(t, .6, d)); desk(c, WALL2)
    with Cam(c, z, 960, 620, dy=-90 * (z - 1)): record(c, 960, 540, 1000, 900, .015, 12, mark=7 if t > .8 else None, sd=9)
def s_alone(c, t, u, d):
    """The admiral, small, on the quay. The sea is empty."""
    sheet(c, DUSK); disc(c, 1500, 420, 120, rgb('F6D9A0'), 20, sh=.4); ridge(c, 560, shade(DUSK, .22), 16, 900, 1, sd=4, sh=.4); sea(c, t, 590, (rgb('A89A8C'), rgb('7E8784'), rgb('57696D')), gap=70, amp=8); quay(c, 850, shade(STONE_, .25), 900); who(c, 'fleming', 560, 900, 520, back=True, armL=(10, 0), armR=(10, 0)); line(c, [(1500, 640), (1500, 640)], 3, WHITE)
def s_across(c, t, u, d):
    """Sweden, the sea, and far away the king."""
    sheet(c, W1, 'lines'); cut(c, [(-60, -60), (480, -60), (620, 240), (560, 480), (300, 760), (-60, 860)], MUST, sh=1.5, sd=1); cut(c, [(1150, 1120), (1180, 820), (1420, 700), (1990, 660), (1990, 1120)], ROSE, sh=1.5, sd=2); end_on(c, 640, 330, .26, 0, t, cutaway=False); [strip(c, a, 720 + b, a, 560 + b, 10, OAK3, sh=.4) or cut(c, [(a - 100, 720 + b), (a, 560 + b), (a + 100, 720 + b)], q, sh=1) for a, b, q in ((1790, 40, CREAM), (1370, 60, WAX))]
    who(c, 'king', 1590, 870, 520, look=(-1, -.2), armL=(50, 130), brow=1, mouth='flat'); k = ramp(since('tst12', 'waiting') + .4, 0, 2.2); [dot(c, lerp(1420, 760, i / 13), lerp(560, 340, i / 13) - 90 * math.sin(math.pi * i / 13), 9, CREAM) for i in range(14) if i / 13 < k]; ink(c, 'STOCKHOLM', 250, 200, 62, BROWN)
def s_nobody(c, t, u, d):
    """Three men, and nobody looks at the letter."""
    sheet(c, WALL, 'lines'); slab(c, -60, 850, W + 60, H + 60, OAK3, sh=1, sd=2); x = lerp(620, 1290, ease(ramp(t, .2, d))); [who(c, n, a, 1010, 850, armL=(30, 60), armR=(30, 60), look=(q, -.7), brow=-.5, mouth=m) for n, a, q, m in (('hansson', 380, -1, 'o'), ('fleming', 960, 1, 'flat'), ('matsson', 1540, 1, 'flat'))]; letter(c, x, 690, 260, .05 * math.sin(t * 5))
def s_drawer(c, t, u, d):
    """The blank letter goes into a drawer."""
    k = ease(ramp(since('tst12', 'letter') + .1, .5, 1.9)); sheet(c, OAK2); [line(c, [(-20, a), (W + 20, a)], 6, OAK3) for a in (150, 860)]; slab(c, 240, 230, 1680, 800, OAK3, sh=-.5, edge=0, sd=3); slab(c, 280, 260, 1640, 700, INKY, sh=0, sd=4); y = lerp(420, 640, k); letter(c, 960, y - 60 + 30 * k, 620, -.03); fy = lerp(790, 520, k)
    slab(c, 250, fy, 1670, fy + 290, OAK, sh=1.6, sd=5); disc(c, 960, fy + 140, 44, GOLD, 14, sh=1); disc(c, 960, fy + 140, 20, shade(GOLD, .3), 10, sh=0); slab(c, -60, 860, W + 60, H + 60, OAK2, sh=.6, sd=6)
# ---------- 3: less than a mile ----------
def s_sunday(c, t, u, d):
    sheet(c, SKY, 'dots'); disc(c, 1560, 230, 90, MUST, 18, sh=.6); cloud(c, 420 + 10 * t, 220, 1.0); city(c, 610, -60, 1.0); sea(c, t, 620, (W1, W2, W3, W4), amp=5, v=.6, gap=70); ship(c, 1180, 740, .42, t, sails=(0, 0, 0), crew=6); sea(c, t + 2, 760, (W2, W3, W4), amp=5, v=.6, gap=70); chapter(c, t, 3, 'LESS THAN A MILE')
def s_packed(c, t, u, d):
    sheet(c, SKY); side(c, 1420); quay(c, 700); crowd(c, 40, 1420, 420, 54, 11, t, 0, look=(1, -.3), mouth='smile'); crowd(c, -20, 1400, 590, 68, 9, t, 4, look=(1, -.3), mouth='grin'); crowd(c, 20, 1440, 790, 84, 8, t, 9, look=(1, -.4), mouth='smile'); [flag(c, 180 + 420 * i, 190 + 10 * math.sin(t * 6 + i), 130, t + i) or strip(c, 180 + 420 * i, 180, 190 + 420 * i, 420, 10, OAK3, sh=.3) for i in range(3)]
def s_family(c, t, u, d):
    sheet(c, SKY, 'dots'); city(c, 520 , -400 - 30 * t, .7); rail(c, 640); deck(c, 740); sailor(c, 430, 980, 720, 0, armR=(70, 60), look=(1, .2), mouth='smile'); margareta_like(c, 860, 980, 690, look=(-1, .2)); sailor(c, 1130, 980, 420, 2, coat=MUST, armR=(120, 20 + 25 * math.sin(t * 9)), mouth='grin', look=(1, 0)); sailor(c, 1510, 980, 740, 5, armL=(120, 20 + 20 * math.sin(t * 8)), mouth='smile', look=(-1, -.2))
def margareta_like(c, x, y, s, **k):
    q = s / 1000; cut(c, [(x - 110 * q, y - 420 * q), (x + 110 * q, y - 420 * q), (x + 230 * q, y), (x - 230 * q, y)], PINE, sh=.8, sd=4); doll(c, x, y, s, legless=True, coat=PINE, skin=SKINS[0], hair='long', haircol=rgb('C99A4B'), mouth='smile', apron=CREAM, **k)
ROUTE = [(330, 330), (430, 420), (560, 470), (700, 520), (850, 540), (980, 600)]
def chart(c):
    sheet(c, W1, 'lines'); cut(c, [(-60, -60), (560, -60), (520, 200), (330, 260), (200, 330), (-60, 380)], OCH, sh=1.3, sd=1); cut(c, [(-60, 560), (240, 520), (520, 640), (760, 700), (1000, 780), (1300, 760), (1560, 860), (1990, 800), (1990, 1140), (-60, 1140)], GREEN, sh=1.3, sd=2); cut(c, [(660, 180), (900, 150), (1010, 260), (960, 400), (760, 390), (640, 300)], SAND, sh=1.3, sd=3); cut(c, [(1200, -60), (1990, -60), (1990, 380), (1640, 420), (1320, 300)], GREEN, sh=1.3, sd=4); cut(c, [(1090, 470), (1230, 440), (1300, 540), (1200, 610), (1080, 570)], SAND, sh=1, sd=5)
def s_route(c, t, u, d):
    chart(c); castle(c, 210, 250, .34); pts = ROUTE + [(1000, 620), (1160, 680), (1380, 640), (1600, 560), (1780, 560)]; k = ramp(t, .1, d - .5); n = int(k * 40); 
    for i in range(n): q = i / 40 * (len(pts) - 1); j = int(q); f = q - j; dot(c, lerp(pts[j][0], pts[j + 1][0], f), lerp(pts[j][1], pts[j + 1][1], f), 9, CREAM)
    castle(c, 1780, 540, .36); label(c, 'VAXHOLM', 1700, 660, 62, CREAM, NAVY); label(c, 'STOCKHOLM', 260, 440, 56, CREAM, NAVY); ship(c, *ROUTE[1], .11, t, sails=(1, 1, 1))
def s_sails(c, t, u, d):
    q = since('sea3', 'captain'); f = lambda a: ease((q + .35 - a) / .5); sheet(c, SKY); cloud(c, 1650, 230, 1.0); city(c, 640, -300, .8); sea(c, t, 650, (W1, W2)); ship(c, 880, 790, .86, t, .008 * math.sin(t * 2), sails=((0, 0), (f(0), f(.2)), (f(.4), f(.6))), crew=6, ports=0); sea(c, t + 2, 820, (W2, W3, W4)); k = popin('sea3', 'four')
    if t > .5: label(c, '10 SAILS', 1610, 420, 70, CREAM, NAVY, .02)
    if k: label(c, '4 SET', 1610, 540, 90 * min(1.04, k), MUST, BROWN, -.02)
def s_salute(c, t, u, d):
    q = t; f = {(0, i): (q - .10 - .13 * i) / 2.4 for i in range(9)}; f.update({(1, i): (q - .5 - .13 * i) / 2.4 for i in range(9)}); sheet(c, SKY2); sea(c, t, 640, (W1,)); ship(c, 900, 830, 1.25, t, sails=(0, 0, 0), fire=f, masts=True); sea(c, t + 1, 870, (W2, W3))
def s_windows(c, t, u, d):
    """Close: two rows of open ports, and the water right below."""
    sheet(c, HULL); [slab(c, -60, 60 + 270 * i, W + 60, 96 + 270 * i, (GOLD, shade(HULL, .25), shade(HULL, .25))[i], sh=.4, sd=i) for i in range(3)]
    for j in range(2):
        for i in range(5): x, y = 190 + 390 * i + 60 * j, 250 + 300 * j; box(c, x, y, 176, 170, INKY, sh=0, edge=0); box(c, x, y - 142, 200, 110, WAX, sh=1.1, sd=6); disc(c, x, y - 142, 34, GOLD, 10, sh=.4); face(c, x, y - 142, 20, GOLD, cheeks=False, haircol=shade(GOLD, .5)); strip(c, x, y + 12, x - 36, y + 62, 70, MUST, 84, sh=1.1); disc(c, x - 36, y + 62, 30, INKY, 12, sh=0)
    sea(c, t, 760 + 8 * math.sin(t * 2), (W1, W2, W3), gap=60, amp=16)
def gust(c, t, y=300, a=1.0, n=5, col=WHITE):
    """Wind: curled strips of paper that run through."""
    for i in range(n):
        x = -500 + ((t * 1500 + i * 530) % 3000); yy = y + 92 * i - 40 * (i % 2)
        with Fade(c, a * .85): line(c, [(x + 24 * j, yy + 14 * math.sin(j * .5 + i)) for j in range(16)] + [(x + 384 + 34 * math.cos(q), yy - 30 + 34 * math.sin(q)) for q in np.linspace(1.4, -2.6, 9)], 12, col)
def s_gust1(c, t, u, d):
    q = since('sea4', 'gust') + .2; b = since('sea4', 'comes'); h = .42 * ease(q / 1.3) * (1 - ease((b + .1) / 1.0)) + .02 * math.sin(t * 2) - .10 * math.exp(-max(0, b - .9) * 2) * math.sin(max(0, b - .9) * 5); y = 700
    sheet(c, SKY if b > 0 else mix(SKY, DUSK, .3)); city(c, 640, -300, .55, far=False) if 0 else ridge(c, 640, PINE, 26, 700, 1, sd=6, sh=.7); sea(c, t, y, (W1,)); end_on(c, 960, y, .76, h, t, men=None, sail=1); glass_sea(c, t, y)
    if 0 < q < 2.4: gust(c, q, 170, min(1, (2.4 - q) * 2))
def s_breath(c, t, u, d):
    out = since('sea5', 'breathed') > -.2; sheet(c, SKY2); quay(c, 760); [crowd(c, 20, 1900, y + 16 * on('sea5', 'breathed', .5), r, n, t, s, look=(.5, -.2), mouth='smile' if out else 'gasp', brow=-1 if not out else 0) for y, r, n, s in ((330, 62, 12, 0), (510, 78, 10, 5), (730, 98, 9, 11))]
def s_gust2(c, t, u, d):
    q = since('sea6', 'gust') + .2; b = since('sea6', 'this') - .1; h = .46 * ease(q / 2.2) + .34 * ease(b / 1.4) + .015 * math.sin(t * 2); y = 690; k = ease(b / 1.6)
    sheet(c, mix(SKY, DUSK, .3 + .5 * k)); ridge(c, 630, PINE, 26, 700, 1, sd=6, sh=.7); sea(c, t, y, (W1,)); end_on(c, 860, y + 26 * k, 1.0, h, t, sail=1, water=.42 * k); glass_sea(c, t, y)
    if 0 < q < 3: gust(c, q * 1.1, 130, min(1, (3 - q) * 2), 6)
def s_inside(c, t, u, d):
    """The gun deck, leaning, with the sea coming in through the ports."""
    k = ease(ramp(t, .2, d)); tilt = .16 + .05 * k
    with Cam(c, 1.28, 960, 540, rot=tilt):
        sheet(c, rgb('6B4a30')); [strip(c, 80 + 340 * i, -300, 80 + 340 * i, 1300, 54, rgb('54381F'), sh=1) for i in range(7)]; slab(c, -300, -200, 2300, 130, OAK3, sh=1.4); slab(c, -300, 760, 2300, 1500, OAK2, sh=1, sd=2)
        for i in range(4): x = 260 + 460 * i; box(c, x, 420, 210, 190, W1, sh=-.3, edge=0); strip(c, x, 430, x + 26 * math.sin(t * 6 + i), 860, 150, W1, 260, sh=.8, sd=i); strip(c, x + 20, 430, x + 40 + 16 * math.sin(t * 7 + i), 860, 50, WHITE, 90, sh=0, sd=i + 4); cannon_(c, x + 210, 720)
    y = lerp(1010, 640, k); sea(c, t * 1.6, y, (W1, W2, W3), gap=70, amp=26)
def cannon_(c, x, y):
    with At(c, x, y, .9): box(c, -10, 26, 190, 46, OAK, sh=.7); cut(c, [(-130, -36), (150, -24), (166, 24), (-130, 32), (-150, 0)], MUST, sh=1, sd=4); [disc(c, a, 58, 30, OAK3, 11, sh=.5) for a in (-70, 54)]
def s_down(c, t, u, d):
    k = ease(ramp(t, .1, d + .8)); sheet(c, mix(SKY, DUSK, .55)); city(c, 610, -60, .85); sea(c, t, 620, (W1, W2)); ship(c, 980, 740 + 330 * k, .78, t, -.10 - .12 * k, sails=((0, 0), (1, .9), (1, .9))); sea(c, t + 2, 760, (W2, W3, W4), gap=60); [disc(c, 720 + 60 * i, 780 + 12 * math.sin(t * 5 + i), 12 + 10 * ((t * 1.3 + i * .37) % 1), W1, 9, sh=.2) for i in range(9)]
def s_flags(c, t, u, d):
    """Only sails and flags are left above the water."""
    k = ease(ramp(t, 0, d)); sheet(c, mix(SKY, DUSK, .7)); ridge(c, 640, PINE, 26, 700, 1, sd=6, sh=.7); sea(c, t, 660, (W1, W2), amp=8); ship(c, 960, 1150 + 210 * k, 1.0, t, -.16, sails=((0, 0), (1, .9), (1, .9))); sea(c, t + 2, 780, (W2, W3, W4), gap=60, amp=8)
def s_1300(c, t, u, d):
    chart(c); castle(c, 210, 250, .34); k = ramp(t, .1, 2.2); n = int(k * 30)
    for i in range(n): q = i / 30 * (len(ROUTE) - 1); j = int(q); f = q - j; dot(c, lerp(ROUTE[j][0], ROUTE[j + 1][0], f), lerp(ROUTE[j][1], ROUTE[j + 1][1], f), 10, CREAM)
    if k >= 1: x, y = ROUTE[-1]; q = min(1, out_back((t - 2.2) / .25, 2)); strip(c, x - 44 * q, y - 44 * q, x + 44 * q, y + 44 * q, 22, WAX, sh=.8); strip(c, x + 44 * q, y - 44 * q, x - 44 * q, y + 44 * q, 22, WAX, sh=.8)
    q = popin('sea9', 'thirteen')
    if q: label(c, '1,300 METRES', 960, 800, 120 * min(1.04, q), CREAM, WAX, -.02, sh=1.3)
def rowboat(c, x, y, s, t, i=0, n=2):
    with At(c, x, y + 5 * math.sin(t * 2 + i), s, .03 * math.sin(t * 1.7 + i)): [head(c, -60 + 120 * a / max(1, n - 1), -120, 34, a + i, look=(.5, .3), mouth='flat', brow=-1, hat=None) for a in range(n)]; strip(c, 40, -40, 210, 60, 12, OAK, sh=.4); cut(c, [(-190, -46), (190, -46), (140, 34), (-140, 34)], (OAK2, OAK, OAK3)[i % 3], sh=.9, sd=i)
def s_boats(c, t, u, d):
    """Quiet. Boats around the masts."""
    sheet(c, DUSK); ridge(c, 520, shade(DUSK, .25), 20, 800, 1, sd=6, sh=.4); sea(c, t, 560, (rgb('9FA79A'), rgb('75908A')), amp=6, v=.6, gap=70)
    for x, h, b in ((560, 250, .7), (930, 430, 1.0), (1270, 350, .85)):
        strip(c, x, 720, x + 50, 720 - h, 18, OAK2, 10, sh=.5); strip(c, x + 34 - 130 * b, 720 - h * .66 - 20, x + 34 + 130 * b, 720 - h * .66 + 20, 11, OAK3, sh=.4)
    if since('sea10', 'masts') > -1.6: [sailor(c, x, y, 210, i, legless=True, armL=(150, 10) if w < 0 else (30, 20), armR=(150, 10) if w > 0 else (30, 20), brow=-1, mouth='flat', hat=None, look=(w, 0)) for i, (x, y, w) in enumerate(((905, 745, 1), (1238, 765, 1), (640, 770, -1), (1030, 790, -1)))]
    sea(c, t + 2, 700, (rgb('75908A'), rgb('4F6F70'), rgb('34525A')), amp=6, v=.6, gap=80); rowboat(c, 380 + 12 * t, 800, 1.0, t, 0); rowboat(c, 1560 - 14 * t, 790, .95, t, 3); rowboat(c, 1010, 890, 1.1, t, 7) if u > 1 else None
def s_still(c, t, u, d):
    """Evening. Three masts, nothing else."""
    sheet(c, rgb('7C7F8C')); disc(c, 960, 470, 90, rgb('E9D7B0'), 20, sh=.2); light(c, 960, 470, 420, rgb('F2DDB0'), .35); ridge(c, 560, rgb('565A68'), 16, 900, 1, sd=6, sh=.4); sea(c, t, 600, (rgb('6B7480'), rgb('525E6C')), amp=4, v=.35, gap=80); [strip(c, x, 760, x + 40, 760 - h, 14, INKY, 8, sh=.3) for x, h in ((700, 170), (930, 330), (1150, 260))]; sea(c, t + 2, 740, (rgb('525E6C'), rgb('3E4957'), rgb('2D3744')), amp=4, v=.35, gap=90)
def s_small(c, t, u, d):
    """How little wind it was: one flag, half awake."""
    sheet(c, SKY2, 'dots'); strip(c, 760, 1100, 760, 120, 26, OAK2, 16, sh=.9); disc(c, 760, 108, 22, GOLD, 11, sh=.5)
    flag(c, 772, 170, 560 + 20 * math.sin(t * 1.5), t * .45)
    k = popin('sea11', 'small'); label(c, 'A SMALL GUST', 1300, 720, 110 * min(1.03, k), CREAM, NAVY, .02, sh=1.2) if k else None
SHOTS_b = [(S0('tst1') - .40, s_heads), (S0('tst2') - .06, s_quayside), (A('tst2', 'wants') - .25, s_look), (S0('tst3') - .06, s_planks), (S0('tst4') - .06, s_wobble), (S0('tst5') - .06, s_stop2), (A('tst5', 'we') - .1, s_repeat), (A('tst5', 'first') - .1, s_stones), (S0('f1') - .12, s_f1), (S0('tst7') - .06, s_upright), (S0('tst8') - .06, s_few), (A('tst8', 'there') - .1, s_problem),
 (S0('m1') - .10, s_m1), (S0('f2') - .10, s_f2), (S0('tst10') - .08, s_dead), (S0('tst11') - .06, s_file), (S0('f3') - .20, s_alone), (S0('tst12') - .06, s_across), (A('tst12', 'nobody') - .1, s_nobody), (A('tst12', 'letter') - .35, s_drawer),
 (S0('sea1') - .40, s_sunday), (A('sea1', 'quay') - .25, s_packed), (S0('sea2') - .06, s_family), (A('sea2', 'theyre') - .1, s_route), (S0('sea3') - .06, s_sails), (A('sea3', 'she') - .1, s_salute), (A('sea3', 'two') - .1, s_windows), (S0('sea4') - .10, s_gust1), (S0('sea5') - .08, s_breath), (S0('sea6') - .08, s_gust2), (S0('sea7') - .08, s_inside), (S0('sea8') - .08, s_down), (A('sea8', 'report') - .15, s_flags),
 (S0('sea9') - .06, s_1300), (S0('sea10') - .15, s_boats), (A('sea10', 'about') - .20, s_still), (S0('sea11') - .12, s_small)]
SLIDES_b = dict(s_heads=(0, 1), s_quayside=(1, 0), s_wobble=(1, 0), s_repeat=(-1, 0), s_few=(1, 0), s_across=(-1, 0), s_route=(1, 0), s_sunday=(1, 0), s_1300=(1, 0))
