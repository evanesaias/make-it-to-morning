"""DL01, part a: the opening, and chapter 1 (the measurements)."""
from ddl01_base import *
def men_row(c, t, y, s, n=11, run=0.0, x0=150, x1=1770, **k):
    for i in range(n): sailor(c, lerp(x0, x1, (i + .5) / n) + run, y + 10 * (i % 2), s * (1 + .05 * math.sin(i * 3)), i, **{**dict(look=(math.sin(t * 2 + i), 0)), **k})
def deck(c, y=760, col=OAK):
    slab(c, -60, y, W + 60, H + 60, col, sh=1, sd=3); [line(c, [(-20, y + 44 + 52 * i), (W + 20, y + 44 + 52 * i)], 3, shade(col, .28)) for i in range(7)]; [line(c, [(130 + 310 * i + 90 * (j % 2), y + 44 + 52 * j), (130 + 310 * i + 90 * (j % 2), y + 96 + 52 * j)], 3, shade(col, .28)) for i in range(6) for j in range(-1, 6)]
def rail(c, y): [strip(c, 60 + 150 * i, y + 90, 60 + 150 * i, y, 20, OAK3, sh=.4) for i in range(13)]; slab(c, -60, y - 14, W + 60, y + 14, OAK2, sh=.6, sd=2)
def s_line(c, t, u, d):
    sheet(c, SKY, 'dots'); city(c, 560, -120, .9); sea(c, t, 560, (W1, W2)); rail(c, 640); deck(c, 730); strip(c, 960, 760, 960, -40, 70, OAK2, sh=1)
    men_row(c, t, 850, 390, 10, x0=60, x1=1700, mouth='flat'); men_row(c, t, 930, 430, 10, brow=-.4, mouth='flat', blink=False); k = out_back(ramp(t, .35, .7), 2)
    if t > .35: label(c, 'STOCKHOLM, 1628', 960, 190, 96 * min(1.06, k), CREAM, NAVY, -.02, sh=1.3)
def s_dash(c, t, u, d):
    """All of them run from one side of the deck to the other, and the deck leans after them."""
    k = ease(t / max(.1, d)); 
    with Cam(c, 1.16, 960, 620, rot=-.05 + .13 * k):
        sheet(c, SKY, 'dots'); c.save(); c.translate(-140, 0); c.scale(1.15, 1); city(c, 560, -120, .8); c.restore(); sea(c, t, 560, (W1, W2)); rail(c, 640); deck(c, 730); strip(c, 1000, 760, 1000, -200, 70, OAK2, sh=1)
        for row, (y, s, n) in enumerate(((850, 390, 7), (950, 440, 7))):
            for i in range(n): x = lerp(-900, 700, k) + 215 * i + 60 * row + 24 * math.sin(i * 5); q = t * 15 + i * 1.7; sailor(c, x, y - 16 * abs(math.sin(q)), s, i + 3 * row, walk=math.sin(q) * 1.5, lean=.14, armL=(50 + 40 * math.sin(q), 50), armR=(50 - 40 * math.sin(q), 50), look=(1, 0), mouth=('o', 'grin', 'flat')[i % 3])
def s_power(c, t, u, d):
    sheet(c, SKY2); cloud(c, 330, 260, 1.0); cloud(c, 1620, 210, 1.2); z = 1 + .06 * u
    with Cam(c, z, 960, 700): sea(c, t, 690, (W1,)); ship(c, 900, 790, .82, t, .012 * math.sin(t * 1.6), sails=(0, (1, 0), (1, 0)), crew=6); sea(c, t + 2, 800, (W2, W3, W4))
def s_run(c, t, u, d):
    """The thirty run from side to side; the ship answers a little more every time."""
    sheet(c, rgb('E6D3A6')); cloud(c, 300, 200, .9); sea(c, t, 600, (W1,)); p = math.sin(t * 2.5); m = clamp(p * 1.7, -1, 1); amp = .07 + .05 * min(3, t / 1.4)
    end_on(c, 960, 600, 1.28, amp * math.sin(t * 2.5 - .7), t, men=m, mast=False); glass_sea(c, t, 600); a = 1 if math.cos(t * 2.5) > 0 else -1; arrow(c, 960 + 470 * a, 210, 230, 90, WAX, 0 if a > 0 else math.pi)
def s_question(c, t, u, d):
    sheet(c, PINE, 'grid'); ks = ((330, 0, 'NO'), (960, .30, 'A BIT'), (1590, 1.50, 'YES')); t0 = S0('open2')
    for i, (x, r, s) in enumerate(ks):
        k = out_back(ramp(since('open2', 'question') + .15, .12 + .26 * i, .42 + .26 * i), 1.8)
        if k > .01:
            with At(c, x, 520, max(.01, k)): slab(c, -255, -340, 255, 330, CREAM, sh=1.2, sd=i); slab(c, -225, 90, 225, 200, W2, sh=0, sd=3); c.save(); c.rectangle(-250, -335, 500, 660); c.clip(); end_on(c, 0, 60 if i < 2 else 86, .40, r + .03 * math.sin(t * 3 + i), t, men=None); c.restore(); slab(c, -225, 130, 225, 200, W3, sh=.4, sd=4); ink(c, s, 0, 302, 84, (PINE, OCH, WAX)[i])
def s_three(c, t, u, d):
    """One, two, three: how far she leans."""
    q = [since('open3', 'first'), since('open3', 'second'), since('open3', 'third')]; n = sum(a > -.1 for a in q); a = q[max(0, n - 1)]; h = (.10, .20, .34)[max(0, n - 1)] * ease(a / .8 + .1) * (-1 if n == 2 else 1)
    sheet(c, (rgb('E6D3A6'), rgb('E3BE8A'), rgb('D99A74'))[max(0, n - 1)]); sea(c, t, 640, (W1,)); end_on(c, 1080, 640, 1.30, h, t, men=(1 if h > 0 else -1) * ease(a / .5), mast=False); glass_sea(c, t, 640)
    if n: letters(c, str(n), 330, 640, 520 * min(1.05, max(.02, out_back((a + .1) / .3, 2))), WAX if n == 3 else CREAM, rot=-.06)
def s_stop(c, t, u, d):
    sheet(c, SKY, 'dots'); city(c, 600, -300, .9); rail(c, 660); deck(c, 750); k = popin('open3', 'stop', .25); [sailor(c, 1260 + 190 * i, 950 + 14 * (i % 2), 560, i + 3, mouth='o', lean=.10 - .1 * ease(t), armL=(40, 60), armR=(40, 60), look=(-1, 0)) for i in range(4)]
    who(c, 'fleming', 560, 1010, 900, armR=(lerp(70, 128, ease(t / .4)), 20), armL=(18, 10), look=(1, 0), mouth='talk' if since('open3', 'asks') > 0 and int(t * 7) % 2 else 'flat', brow=1)
    if k: label(c, 'STOP, PLEASE', 1190, 220, 110 * min(1.04, k), CREAM, WAX, .03, sh=1.3)
def s_yes(c, t, u, d):
    sheet(c, WAX, 'lines'); k = popin('open4', 'yes', .28); end_on(c, 1420, 700, .8, .30 + .03 * math.sin(t * 2), t, men=.95, mast=False)
    if k: letters(c, 'YES', 620, 760, 620 * min(1.05, k), CREAM, sh=1.4, rot=-.04)
def s_off(c, t, u, d):
    sheet(c, SKY, 'dots'); cloud(c, 1500, 230, 1.1); city(c, 640, -200 - 60 * u, .85); sea(c, t, 640, (W1, W2)); ship(c, 560 + 420 * ease(u), 780, .78, t, .02 * math.sin(t * 2), sails=((0, 0), (1, 0), (1, 1)), crew=5); sea(c, t + 1, 810, (W2, W3, W4))
def s_title(c, t, u, d):
    sheet(c, NAVY, 'dots'); [strip(c, 960 + 60 * math.cos(a), 1020 + 60 * math.sin(a), 960 + 1300 * math.cos(a), 1020 + 1300 * math.sin(a), 20, shade(NAVY, -.10), 150, sh=.3) for a in [math.pi + math.pi * (i + .5) / 11 for i in range(11)]]
    k = out_back(ramp(t, .05, .4), 1.5); letters(c, 'A TEST THAT', 960, 330 - 300 * (1 - k), 190, CREAM); 
    if t > .35: letters(c, 'WORKED', 960, 600, 300 * min(1.04, out_back((t - .35) / .3, 2)), MUST, sh=1.3)
    sea(c, t, 760, (W3, W4)); ship(c, 960, 856, .20, t, .05 * math.sin(t * 2.4), sails=(1, 1, 1)); sea(c, t + 4, 870, (W2, W4))
def desk(c, col=OAK2, y=None): sheet(c, col); [line(c, [(-20, 130 + 210 * i), (W + 20, 124 + 210 * i)], 4, shade(col, .22)) for i in range(5)]
def s_letter(c, t, u, d):
    desk(c); k = ease(ramp(t, 0, .4)); wr = since('open5', 'ship') + .1
    if wr < -.1: letter(c, 960, 480 + 700 * (1 - k), 940, -.03, front=True); 
    else: letter(c, 960, 480, 1060, -.02, 'THE SHIP FALLS OVER.', wr / 1.0); x = lerp(500, 1440, clamp(wr / 1.0)); quill(c, x, 500 + 8 * math.sin(t * 30) * (wr < 1), 1.1, .55)
    box(c, 210, 260, 150, 170, IRON, .05, sh=1); disc(c, 210, 190, 62, INKY, 14, ry=22, sh=.3); box(c, 1750, 820, 230, 90, WAX, -.5, sh=1)
def s_search(c, t, u, d):
    """Page after page of the record; no letter."""
    desk(c, WALL2); slab(c, 1230, 200, 1780, 860, rgb('B58B5A'), sh=1.3, sd=4); slab(c, 1262, 232, 1748, 828, rgb('7A5733'), sh=-.3, edge=0, sd=5); line(c, [(1330, 340), (1680, 340), (1680, 720), (1330, 720), (1330, 340)], 6, CREAM, .8, [22, 18]); ink(c, 'LETTER', 1505, 520, 74, CREAM); ink(c, 'TO THE KING', 1505, 600, 58, CREAM)
    n = int(t * 2.4)
    for i in range(max(0, n - 4), n + 1):
        f = clamp(t * 2.4 - i) if i == n else 1; k = out_cubic(f); record(c, lerp(-300, 600, k) + 14 * (i * 7 % 5), 480 + 9 * (i * 3 % 5), 620, 720, .10 * math.sin(i * 2.1) * k, 11, sd=i % 6)
    if since('open6', 'dont') > 0: q = popin('open6', 'dont'); label(c, 'NOT HERE', 1505, 160, 84 * min(1.03, q), CREAM, WAX, .03, sh=1.2)
# ---------- 1: the measurements ----------
SWE = [(420, 120), (640, 60), (820, 110), (850, 260), (930, 330), (900, 470), (820, 560), (800, 700), (690, 830), (600, 800), (560, 640), (470, 560), (400, 330)]
POL = [(1010, 1120), (1000, 860), (1110, 820), (1240, 850), (1400, 800), (1560, 860), (1990, 830), (1990, 1120)]
def baltic(c, t=0):
    sheet(c, W1, 'lines'); cut(c, [(1180, -40), (1200, 180), (1330, 260), (1290, 420), (1400, 560), (1380, 720), (1500, 800), (2000, 780), (2000, -40)], SAND, sh=1, sd=5); cut(c, SWE, MUST, sh=1.5, sd=1); cut(c, POL, ROSE, sh=1.5, sd=2)
def s_map(c, t, u, d):
    baltic(c); ink(c, 'SWEDEN', 640, 330, 76, BROWN); ink(c, 'POLAND', 1430, 960 - 40, 76, BROWN); disc(c, 850, 430, 18, WAX, 10, sh=.4); ink(c, 'STOCKHOLM', 1010, 442, 40, NAVY)
    k = out_back(ramp(t, 1.7, 2.1), 1.5); k2 = popin('ord1', 'cousin')
    if t > 1.7:
        with At(c, 260, 660, min(1.03, k)): disc(c, 0, 0, 185, CREAM, 18, sh=1.2); who_head(c, 'king', 0, 30, 95, mouth='frown', brow=1, look=(1, 0))
    if k2:
        with At(c, 1690, 560, min(1.03, k2)): disc(c, 0, 0, 185, CREAM, 18, sh=1.2); who_head(c, 'cousin', 0, 30, 95, mouth='frown', brow=1, look=(-1, 0))
        lx = 960 + 30 * math.sin(t * 6); cut(c, [(lx - 60, 520), (lx + 10, 520), (lx - 14, 590), (lx + 50, 590), (lx - 50, 720), (lx - 18, 624), (lx - 80, 624)], WAX, sh=1)
    chapter(c, t, 1, 'THE MEASUREMENTS')
def who_head(c, name, x, y, r, **k):
    o = {a: b for a, b in WHO[name].items() if a in ('hair', 'haircol', 'beard', 'tash')}; o.update(k); face(c, x, y, r, WHO[name]['skin'], **o); s = r / .118
    if name in HAT: broad(c, x, y + .79 * s, s, *HAT[name])
def s_wants(c, t, u, d):
    sheet(c, PLUM, 'dots'); slab(c, -60, 850, W + 60, H + 60, OAK3, sh=1, sd=2); who(c, 'king', 420, 1000, 860, armR=(90, 40), armL=(30, 70), look=(1, -.6), mouth='smile'); k = out_back(ramp(t, .15, .5), 1.4)
    for x, y, r in ((720, 480, 24), (800, 420, 38)): disc(c, x, y, r * min(1, k), CREAM, 10, sh=.5)
    with At(c, 1290, 400, min(1.02, k)): disc(c, 0, 0, 480, CREAM, 22, ry=310, sh=1.2); [ship(c, a, b + 6 * math.sin(t * 3 + i), .33 * z, t, sails=(1, 1, 1)) for i, (a, b, z) in enumerate(((-190, -30, 1), (190, -10, 1.05), (0, 190, .95)))]
def s_contract(c, t, u, d):
    sheet(c, WALL, 'lines'); box(c, 960, 300, 420, 330, SKY, sh=-.4); slab(c, 750, 292, 1170, 306, OAK3, sh=.3); slab(c, 953, 135, 967, 465, OAK3, sh=.3)
    who(c, 'king', 420, 1040, 860, armR=(40, 40), look=(1, .4), mouth='flat'); who(c, 'henrik', 1290, 1040, 820, armL=(40, 40), look=(-1, .4), mouth='smile'); who(c, 'arendt', 1640, 1040, 850, look=(-1, .3), mouth='smile'); slab(c, 640, 800, 1140, H + 60, OAK2, sh=1.2, sd=3); slab(c, 600, 770, 1180, 820, OAK3, sh=1, sd=4)
    record(c, 890, 730, 360, 130, .02, 5, sd=3); quill(c, lerp(780, 880, u), 730, .5, .9); label(c, 'JANUARY 1625', 960, 600, 60, CREAM, NAVY, .02)
def s_four(c, t, u, d):
    sheet(c, W1, 'lines'); q = since('ord2', 'four') + .05
    for i, (x, y, s) in enumerate(((450, 540, .62), (1390, 540, .62), (780, 870, .24), (1120, 870, .24))):
        k = out_back(ramp(q, .18 * i, .18 * i + .3), 1.6); 
        if k > .01: slab(c, x - 440 * s, y + 60 * s, x + 560 * s, y + 90 * s, W3, sh=.4, sd=i); ship(c, x, y, s * min(1.04, k), t, sails=(0, 0, 0) if i > 1 else (0, (1, 0), (1, 0)), ports=0 if i > 1 else 1, hull=HULL if i % 2 == 0 else OAK2)
    k = popin('ord2', 'vasa')
    if k: label(c, 'VASA', 400, 700, 92 * min(1.05, k), CREAM, WAX, -.03, sh=1.2)
    k = popin('ord2', 'remember')
    if k: label(c, 'REMEMBER ME', 1500, 700, 78 * min(1.05, k), MUST, BROWN, .03, sh=1.2)
def s_noblue(c, t, u, d):
    desk(c); k = ease(t / .4); q = popin('ord3', 'no')
    with At(c, 960, 470, 1, -.02): slab(c, -640, -330, 640, 330, BLUE, sh=1.4, sd=2, tex='grid'); ink(c, '?', 0, 130, 420, shade(BLUE, -.3))
    if q: strip(c, 420, 830, 1500, 110, 60 * min(1, q), WAX, sh=1); strip(c, 420, 110, 1500, 830, 60 * min(1, q), WAX, sh=1)
def s_approve(c, t, u, d):
    desk(c, PLUM); r = 1; slab(c, 520, 90, 1400, 900, rgb('F0DEB4'), sh=1.3, sd=3); ink(c, 'ONE LARGE SHIP', 960, 220, 92, NAVY)
    for i, s in enumerate(('LENGTH', 'WIDTH', 'DEPTH')): y = 360 + 130 * i; ink(c, s, 620, y, 74, BROWN, 'l'); line(c, [(880, y - 6), (1290, y - 6)], 4, BROWN, .6, [4, 14])
    y = lerp(-200, 800, ease(ramp(t, .5, .8))) if t < 1.0 else lerp(800, 300, ease(ramp(t, 1.1, 1.6)))
    if t > .8: seal(c, 1200, 780, 88)
    box(c, 1200, y - 170, 90, 200, OAK3, sh=1.2); box(c, 1200, y - 60, 190, 50, IRON, sh=1)
def s_rules(c, t, u, d):
    sheet(c, SAND); [cut(c, [(x - 150, 860), (x - 170, 560), (x - 120, 330), (x - 90, 340), (x - 135, 570), (x - 40, 800), (x + 40, 800), (x + 135, 570), (x + 90, 340), (x + 120, 330), (x + 170, 560), (x + 150, 860)], shade(OAK, .08 * i), sh=1, sd=i) for i, x in enumerate((1050, 1330, 1610))]; slab(c, -60, 850, W + 60, H + 60, OAK3, sh=1, sd=2)
    who(c, 'henrik', 420, 1010, 880, armR=(74 + 8 * math.sin(t * 3), 30), armL=(20, 50), look=(1, 0), mouth='smile'); a = .35 + .25 * math.sin(t * 2.5)
    with At(c, 820, 520, 1.1, .2): strip(c, 0, 0, -120 * math.sin(a), 210, 20, IRON, 8, sh=.8); strip(c, 0, 0, 120 * math.sin(a), 210, 20, IRON, 8, sh=.8); pin(c, 0, 0, 16)
def s_henrik(c, t, u, d):
    sheet(c, WALL, 'dots'); slab(c, 640, 640, 1850, 680, OAK3, sh=1, sd=3); slab(c, 640, 330, 1850, 370, OAK3, sh=1, sd=4)
    for i in range(6):
        k = out_back(ramp(t, .2 + .18 * i, .5 + .18 * i), 1.6); x, y = 790 + 420 * (i % 3), 300 if i < 3 else 610
        if k > .01: ship(c, x, y + 28, .20 * min(1.03, k), 0, sails=(1, 1, 1), ports=0, hull=(HULL, OAK2, PINE)[i % 3], flags=False)
    who(c, 'henrik', 330, 1030, 900, armR=(50, 60), look=(1, 0), mouth='smile', blink=1.6 < t < 1.75); label(c, 'HENRIK HYBERTSSON', 1230, 810, 88, CREAM, NAVY, -.01, sh=1)
def s_decks(c, t, u, d):
    sheet(c, SKY2, 'grid'); sea(c, t, 640, (W1,)); end_on(c, 520, 640, 1.0, .02 * math.sin(t * 2), t, deck2=False, mast=False, wide=.86); k = popin('ord4', 'this', .35)
    if k: end_on(c, 1370, 640, 1.28 * min(1.03, k), .05 * math.sin(t * 2.2), t, mast=False)
    glass_sea(c, t, 640); label(c, 'HIS OTHER SHIPS', 520, 180, 66, CREAM, NAVY, -.02)
    if k: label(c, 'THIS ONE', 1370, 130, 80, MUST, BROWN, .02)
def cannon(c, x, y, s, rot=0, way=1):
    with At(c, x, y, s, rot, s * way): box(c, -10, 26, 190, 46, OAK2, sh=.7); cut(c, [(-130, -36), (150, -24), (162, -30), (166, 24), (150, 18), (-130, 32), (-150, 0)], MUST, sh=1, sd=4); [box(c, a, -2, 10, 66 - 10 * i, shade(MUST, .25), sh=0) for i, a in enumerate((-100, -10, 90))]; disc(c, -160, -2, 16, shade(MUST, .2), 9, sh=.3); [disc(c, a, 58, 30, OAK3, 11, sh=.5) for a in (-70, 54)]
def s_guns(c, t, u, d):
    sheet(c, PINE, 'lines'); n = int(64 * clamp((since('ord5') + .1) / 3.0))
    for i in range(n): cannon(c, 212 + 100 * (i % 16), 190 + 130 * (i // 16), .28)
    k = popin('ord5', 'sixtyfour', .3)
    if k: letters(c, '64', 960, 890, 260 * min(1.05, k), MUST, sh=1.4)
def s_broad(c, t, u, d):
    sheet(c, SKY2); cloud(c, 1580, 210, 1.0); sea(c, t, 640, (W1,)); q = since('ord5', 'throw') + .15; f = {(r, i): (q - .07 * i - .22 * r) / 1.3 for r in range(2) for i in range(10)}
    ship(c, 760, 760, 1.05, t, -.02 * clamp(q * 4) * math.exp(-max(0, q)), sails=(0, 0, 0), fire=f); sea(c, t + 1, 800, (W2, W3)); k = popin('ord5', '250kilos')
    [disc(c, 1180 + 700 * ((q * 1.3 + i * .13) % 1), 640 - 200 * math.sin(math.pi * ((q * 1.3 + i * .13) % 1)) + 26 * (i % 5), 15, IRON, 9, sh=.6) for i in range(9) if q > 0]
    if k: label(c, '250 KILOS', 1480, 330, 120 * min(1.04, k), CREAM, WAX, -.03, sh=1.3)
def s_fourx(c, t, u, d):
    sheet(c, ROSE, 'dots'); slab(c, -60, 790, W + 60, H + 60, OAK3, sh=1, sd=2)
    def pile(x, n, t0):
        for i in range(n):
            f = ramp(t, t0 + .02 * i, t0 + .02 * i + .22); row = 0; j = i; m = 8 if n > 20 else 4
            while j >= m - (row % 2): j -= m - (row % 2); row += 1
            if f > 0: disc(c, x + (j - (m - 1 - (row % 2)) / 2) * 66, 756 - 58 * row - 500 * (1 - ease(f)), 33, IRON, 11, sh=.6); dot(c, x + (j - (m - 1 - (row % 2)) / 2) * 66 - 10, 744 - 58 * row - 500 * (1 - ease(f)), 6, STONE_)
    pile(480, 12, 0); pile(1340, 48, .35); label(c, 'NORMAL SHIP', 480, 868, 60, CREAM, NAVY); label(c, 'THE VASA', 1340, 868, 60, CREAM, WAX); letters(c, 'x4', 780, 470, 230 * min(1.04, max(.02, out_back((t - .9) / .3, 2))), MUST, sh=1.3) if t > .9 else None
def workshop(c, tone=0): sheet(c, mix(SAND, DUSK, tone)); box(c, 1480, 330, 420, 400, mix(SKY, DUSK, tone * .7), sh=-.4); slab(c, 1472, 130, 1488, 530, OAK3, sh=.3); slab(c, 1270, 322, 1690, 338, OAK3, sh=.3); [strip(c, 160 + 90 * i, 120, 160 + 90 * i, 330 + 40 * (i % 3), 26, (IRON, OAK2, OAK3)[i % 3], 18, sh=.6) for i in range(6)]; slab(c, 120, 110, 720, 134, OAK3, sh=.6); slab(c, -60, 850, W + 60, H + 60, OAK3, sh=1, sd=2)
def bench(c, x0, x1, y=690): slab(c, x0, y, x1, y + 46, OAK2, sh=1.1, sd=3); [slab(c, a, y + 46, a + 40, 960, OAK3, sh=.6, sd=5) for a in (x0 + 40, x1 - 80)]
def s_ill(c, t, u, d):
    workshop(c, .4); who(c, 'henrik', 860, 1000, 840, lean=.05, armL=(20, 80), armR=(16, 20), mouth='frown', brow=-1, blink=(t % 1.6) > 1.2, look=(0, 1)); bench(c, 980, 1760)
    record(c, 1330, 660, 300, 90, .02, 4, sd=2)
def s_chair(c, t, u, d):
    """He is gone: an apron on a hook, the ruler on the bench. Quiet."""
    workshop(c, .85); bench(c, 700, 1760); strip(c, 1000, 672, 1420, 660, 34, MUST, sh=.8); [line(c, [(1030 + 38 * i, 658), (1030 + 38 * i, 676)], 3, BROWN) for i in range(10)]; cut(c, [(330, 420), (470, 420), (520, 520), (530, 800), (270, 800), (280, 520)], shade(SAND, .12), sh=1); strip(c, 330, 420, 400, 340, 12, SAND, sh=.3); strip(c, 470, 420, 400, 340, 12, SAND, sh=.3); disc(c, 400, 336, 14, IRON, 9)
    light(c, 1480, 330, 700, rgb('FFD9A0'), .35); label(c, '1627', 1230, 480, 100, CREAM, NAVY, sh=1)
def margareta(c, x, y, s, **k):
    o = dict(coat=INKY, legs=INKY, hair='bun', haircol=rgb('8A5A34'), skin=SKINS[4]); o.update(k); q = s / 1000; cut(c, [(x - 110 * q, y - 420 * q), (x + 110 * q, y - 420 * q), (x + 230 * q, y), (x - 230 * q, y)], INKY, sh=.8, sd=4); r = doll(c, x, y, s, legless=True, **o); collar(c, x, y, s); return r
def s_widow(c, t, u, d):
    workshop(c, .2); [sailor(c, 1330 + 220 * i, 1000, 720, i + 2, armL=(70, 50 + 10 * math.sin(t * 5 + i)), look=(-1, 0), mouth='talk' if int(t * 6 + i) % 2 else 'o') for i in range(3)]; margareta(c, 640, 1000, 880, armL=(28, 110), armR=(28, 110), mouth='flat', brow=1, look=(1, 0)); record(c, 640, 620, 300, 220, -.04, 6, sd=5); seal(c, 720, 690, 34)
def s_hein(c, t, u, d):
    workshop(c); k = ease(ramp(t, .2, 1.0)); margareta(c, 470, 1000, 860, armR=(76, 10), look=(1, 0), mouth='smile'); who(c, 'hein', 1300, 1000, 860, armL=(70, 20), look=(-1, .3), mouth='smile' if t < 1.6 else 'flat', brow=0 if t < 1.6 else -1); record(c, lerp(760, 1010, k), 560, 230, 170, .05, 5, sd=5)
    if since('ord6', 'hein') > -.05: label(c, 'HEIN JACOBSSON', 1300, 120, 70, CREAM, NAVY, .02, sh=1)
def s_wider(c, t, u, d):
    """He pushes the ribs apart."""
    sheet(c, SKY2, 'grid'); slab(c, -60, 850, W + 60, H + 60, OAK3, sh=1, sd=2); k = ease(ramp(since('ord7', 'makes') + .1, 0, .9)); wd = 1 + .16 * k; X = lambda a: 960 + a * wd
    pts = [(-250, 200), (-300, 420), (-310, 560), (-200, 740), (-50, 840), (50, 840), (200, 740), (310, 560), (300, 420), (250, 200)]
    cut(c, [(X(a), b) for a, b in pts], HULL, sh=1.2, sd=3); cut(c, [(X(a * .86), 200 if b == 200 else b - 34) for a, b in pts], rgb('E3C48F'), sh=-.3, edge=0, sd=4); [strip(c, X(-265 + 0 * i), y, X(265), y, 24, OAK3, sh=.5) for i, y in enumerate((330, 520))]
    who(c, 'hein', 1560 + 50 * k, 1000, 760, armL=(88, 6), lean=-.10, look=(-1, 0), brow=1, mouth='o' if k < 1 else 'smile'); [arrow(c, X(s * 390) if s < 0 else X(s * 390) - 20, 300, 150, 80, WAX, 0 if s > 0 else math.pi) for s in (-1,)] if k > .05 else None
    q = popin('ord7', 'one')
    if q: label(c, '+ 1 FOOT 5 INCHES', 560, 130, 92 * min(1.04, q), MUST, BROWN, -.02, sh=1.3)
def s_feeling(c, t, u, d):
    z = 1 + .08 * u; sheet(c, OCH, 'dots'); [disc(c, 960, 560, 860 - 150 * i, shade(OCH, .05 * (i + 1)), 24, sh=.4, sd=i) for i in range(4)]
    with Cam(c, z, 960, 500): who(c, 'hein', 960, 1560, 1450, armL=(24, 130), armR=(18, 10), look=(math.sin(t * 1.4), .2), brow=-1, mouth='frown', blink=1.2 < t < 1.32)
def s_goodday(c, t, u, d):
    workshop(c); bench(c, 420, 1560); letter(c, 760, 580, 420, -.03); quill(c, 1080, 660, .8, 1.2); box(c, 1180, 640, 80, 100, IRON, sh=.8); who(c, 'hein', 1620, 1010, 860, armL=(14, 10), look=(lerp(-1, .8, ease(ramp(t, 1.4, 1.9))), .3), mouth='flat', brow=-1)
def s_approved(c, t, u, d):
    sheet(c, PLUM, 'lines'); slab(c, 640, 60, 1280, 860, GOLD, sh=1.4, sd=2); slab(c, 690, 110, 1230, 810, shade(PLUM, .3), sh=-.3, sd=3)
    c.save(); c.rectangle(690, 110, 540, 700); c.clip(); who(c, 'king', 960, 1160, 1000, mouth='flat', brow=1, look=(-.6, .3), armL=(30, 40), armR=(30, 40)); c.restore()
    k = ease(ramp(t, .6, 1.1)); letter(c, lerp(960, 330, k), lerp(1300, 700, k), 400, -.12 * k); who(c, 'hein', 1590, 1060, 760, armL=(10, 0), look=(-1, -.8), brow=-1, mouth='flat')
SHOTS_a = [(0, s_line), (A('open1', 'thirty') - .1, s_dash), (A('open1', 'most') - .1, s_power), (S0('open2') - .06, s_run), (A('open2', 'question') - .1, s_question), (S0('open3') - .06, s_three), (A('open3', 'admiral') - .1, s_stop), (S0('open4') - .06, s_yes), (A('open4', 'then') - .1, s_off), (S0('open5') - .06, s_title), (A('open5', 'letter') - .1, s_letter), (S0('open6') - .06, s_search),
 (S0('ord1') - .40, s_map), (A('ord1', 'wants') - .12, s_wants), (S0('ord2') - .06, s_contract), (A('ord2', 'four') - .1, s_four), (S0('ord3') - .06, s_noblue), (A('ord3', 'king') - .1, s_approve), (A('ord3', 'shipbuilder') - .1, s_rules), (S0('ord4') - .06, s_henrik), (A('ord4', 'just') - .1, s_decks), (S0('ord5') - .06, s_guns), (A('ord5', 'one') - .1, s_broad), (A('ord5', 'thats') - .1, s_fourx),
 (S0('ord6') - .06, s_ill), (A('ord6', 'in') - .1, s_chair), (A('ord6', 'his') - .1, s_widow), (A('ord6', 'and') - .1, s_hein), (S0('ord7') - .06, s_wider), (A('ord7', 'that') - .1, s_feeling), (S0('ord8') - .06, s_goodday), (A('ord8', 'but') - .1, s_approved)]
SLIDES_a = dict(s_question=(1, 0), s_yes=(0, -1), s_title=(0, 1), s_map=(1, 0), s_contract=(-1, 0), s_noblue=(0, 1), s_guns=(1, 0), s_fourx=(1, 0), s_wider=(-1, 0))
