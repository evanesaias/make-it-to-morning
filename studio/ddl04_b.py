"""DL04, part b: the river, and the tide that brings it back."""
from ddl04_base import *
from ddl04_a import C, riverview, shelf, label
def outfall(c, x, y, r, t, k=1.0, wet=MUD2, flap=0.0):
    """The mouth of a sewer in the river wall."""
    disc(c, x, y, r + 26, BRICK2, 22, sh=.8); disc(c, x, y, r, rgb('2C2320'), 20, sh=-.4, edge=0); [line(c, [(x + (r + 3) * cos(a), y + (r + 3) * sin(a)), (x + (r + 23) * cos(a), y + (r + 23) * sin(a))], 4, shade(BRICK2, .3)) for a in [2 * pi * i / 16 for i in range(16)]]
    if k > 0: cut(c, [(x - r * .72, y + r * .4), (x + r * .72, y + r * .4), (x + r * .86, y + 260 * k), (x - r * .86, y + 260 * k)], wet, sh=.5, sd=2); [line(c, [(x - r * .5 + r * .33 * i, y + r * .5 + (t * 220 + 60 * i) % 90), (x - r * .5 + r * .33 * i, y + r * .5 + (t * 220 + 60 * i) % 90 + 60 * k)], 7, shade(wet, .2), .7) for i in range(4)]
def drop(c, x, y, t, every, s, i=0, to=300, **k):
    q = ((t + i * every * .37) % every) / every; (parcel(c, x + 120 * q * (1 if i % 2 else -1) * .5, y + to * q * q, s, t, q * 2.5 * (1 if i % 2 else -1), stink=0, **k) if q < .96 else None)
def s_tworiver(c, t, u, d): sky(c, 'pale', t); roofs(c, 470, STONE3, 4, h=(90, 230)); slab(c, -60, 460, W + 60, 830, STONE2, sh=1, sd=1); bricks(c, -60, 480, W + 60, 830, STONE2, bw=150, bh=58, sd=3); [outfall(c, x, 640, 84, t + i) or drop(c, x, 680, t, 1.2, .42, i, 180) for i, x in enumerate((420, 960, 1500))]; water(c, 820, t); [parcel(c, (210 + 420 * i + 46 * t) % 2000 - 40, 930 + 5 * sin(t * 2 + i), .42, t, .1 * sin(t * 2 + i), stink=1) for i in range(5)]; chapter(c, t, 1, 'THE RIVER', '1850')
def s_cubitt(c, t, u, d):
    wallpaper(c, rgb('5E7B6A'), y=880); bricks(c, 1330, 420, 1700, 880, BRICK, .15 + .85 * u); hl, hr = who(c, 'cub', 1010, 1000, 800, armR=(78, 26), armL=(26, 20), mouth=talkm(t), look=(-.5, .1)); cut(c, [(hr[0] - 8, hr[1] - 30), (hr[0] + 90, hr[1] - 50), (hr[0] + 60, hr[1] + 14)], SLATE, sh=.6, sd=1); heads(c, 830, 92, 5, t, 5, hats=0, x0=-60, x1=1100); label(c, '1840', 330, 210, 120, CREAM, POST, -.04)
def s_cubq(c, t, u, d):
    under_ = rgb('C49A6A'); sheet(c, under_, 'dots'); slab(c, 860, 90, 1840, 900, STONE3, sh=1.3, sd=1); slab(c, 900, 90, 1800, 860, rgb('4A3A2C'), sh=-.4, edge=0, sd=2)
    with Clip(c, 900, 130, 1800, 860): water(c, 430, t, 16); [parcel(c, 1000 + 180 * i, 560 + 90 * (i % 3) + 6 * sin(t * 2 + i), .5, t, .1 * sin(t * 2 + i), stink=1) for i in range(5)]; steamer(c, 1330 + 14 * t, 440, .52, t)
    slab(c, 830, 60, 1870, 130, WOOD, sh=1, sd=3); who(c, 'cub', 440, 1130, 960, mouth=saying('cub1'), look=(.7, 0), armR=(60, 40)); label(c, 'THOMAS CUBITT, BUILDER', 470, 150, 60, CREAM, NAVY, -.02)
def s_post(c, t, u, d):
    sheet(c, rgb('9DB7A8'), 'dots'); slab(c, 420, 120, 1500, 700, POST, sh=1.5, sd=1); slab(c, 380, 90, 1540, 170, shade(POST, .15), sh=.8, sd=2); slab(c, 560, 330, 1360, 440, INKY, sh=-.5, edge=0, sd=3); label(c, 'THAMES', 960, 560, 130, CREAM, NAVY); 
    for i in range(7): q = ((t * .8 + i * .143) % 1); (parcel(c, lerp(200 + 260 * i, 620 + 115 * i, q), lerp(880, 440, q ** .7), lerp(.6, .36, q), t, .5 * sin(t * 3 + i), stink=0) if q < .93 else None)
    heads(c, 800, 82, 9, t, 3, names=('mp1', 'mp2', 'mp4', 'gent', 'lady', 'lady2', 'night', 'nav2', 'lady3'), hats=.25); k = popin('two2', 'million'); (label(c, '2,500,000 PEOPLE', 960, 245, 92 * min(1.05, k), MUST, NAVY, -.01) if k > .02 else None)
def s_steam(c, t, u, d): sky(c, 'pale', t); roofs(c, 600, STONE3, 14, h=(70, 180)); dome(c, 1420, 500, 1.0); water(c, 620, t, 14); steamer(c, 560 + 90 * t, 720, 1.05, t); ridge(c, 820, MUD3, 16, 260, t, sd=7); (label(c, 'JULY 1855', 380, 190, 100, CREAM, NAVY, -.03) if t > .3 else None)
def cardp(c, x, y, s, rot, a=1.0): flat(c, [tuple((x + s * (p * cos(rot) - q * sin(rot)), y + s * (p * sin(rot) + q * cos(rot)))) for p, q in ((-46, -30), (40, -34), (48, 26), (-40, 32))], WHITE, a)
def s_cards(c, t, u, d):
    sky(c, 'pale', t); roofs(c, 330, STONE3, 14, h=(40, 120)); water(c, 330, t, 10); [strip(c, a, 480, a, 1100, 40, WOOD2, sh=.8) for a in (1500, 1760)]; slab(c, 1380, 430, W + 60, 500, WOOD, sh=1, sd=1); label(c, 'PIER', 1650, 380, 80, CREAM, NAVY, .02)
    slab(c, -60, 440, 760, 1140, NAVY, sh=1.4, sd=2); slab(c, -60, 410, 790, 462, MUST, sh=.8, sd=3); hl, hr = who(c, 'fara', 470, 1010, 780, armR=(84, 16), look=(.8, .7), top=PLUM, lean=.12)
    for i in range(6):
        q = (t * .8 + i / 6) % 1; y = lerp(hr[1] + 20, 860, q ** 1.6); (cardp(c, hr[0] + 30 + 190 * q + 26 * sin(q * 9 + i), y, .8, q * 5 + i, 1) if y < 846 else None)
def s_inch(c, t, u, d):
    sheet(c, rgb('E4D2A6')); sy = 330; slab(c, -60, sy, W + 60, H + 60, MUD2, sh=1, sd=1); [flat(c, [(-10, sy + 40 + 90 * i), (W + 10, sy + 34 + 90 * i), (W + 10, H), (-10, H)], MUD3, .22) for i in range(7)]; ridge(c, sy, MUD, 9, 300, t * 2, bottom=sy + 30, sd=2, sh=0)
    for i in range(3): q = ((t + .25 - .5 * i) / 1.6) % 1.25 if t + .25 > .5 * i else 0; y = lerp(-60, sy + 330, q); a = 1 - clamp((y - sy - 20) / 210); (cardp(c, 700 + 330 * i + 20 * sin(t * 4 + i), y, 2.6, .3 * sin(t * 3 + i), a) if a > .02 else None)
    rule(c, 330, sy, sy + 480, 60, {}, 130); label(c, '1 INCH', 330, sy + 240, 70, CREAM, POST); arrow(c, 480, sy + 240, 1, 1, POST) if False else None
def s_farq(c, t, u, d):
    sheet(c, MUD2, 'dots'); [ridge(c, 200 + 170 * i, (MUD, MUD2, MUD3, MUD2, MUD3)[i], 20, 420, t * .6 + i, sd=i) for i in range(5)]
    for i in range(12): a = i * 2.4 + t * .5; R = 60 + 34 * i; X, Y = 1330 + R * cos(a) * 1.15, 560 + R * sin(a) * .62; disc(c, X, Y, 92 + 26 * sin(t * 1.6 + i), (MUD, STINK2, MUD3)[i % 3], 13, sh=.7)
    slab(c, -60, 660, 900, 1140, NAVY, sh=1.4, sd=2); slab(c, -60, 630, 930, 684, MUST, sh=.8, sd=3); who(c, 'fara', 470, 1250, 1020, mouth=saying('far1'), look=(.8, .3), armR=(76, 20), top=PLUM); label(c, 'MICHAEL FARADAY', 1340, 160, 70, CREAM, NAVY, .02)
def s_fecul(c, t, u, d):
    sheet(c, TEAL, 'dots'); k = popin('two5', 'parcel')
    with At(c, 700 if k > .02 else 960, 470, 1, -.03): slab(c, -480, -250, 480, 250, CREAM, sh=1.4, sd=1); ink(c, 'FECULENCE', 0, 10, 176, NAVY); line(c, [(-380, 60), (380, 60)], 5, POST); ink(c, 'noun. See: PARCEL' if k > .02 else 'noun.', 0, 160, 74, BROWN)
    if k > .02: parcel(c, 1500, 800, 1.35 * min(1.05, k), t, .04, stink=3)
def paperp(c, x, y, s, rot=0, head='LETTERS TO THE EDITOR'):
    with At(c, x, y, s, rot): slab(c, -260, -330, 260, 330, rgb('F1EBDB'), sh=1, sd=1); ink(c, head, 0, -262, 50 if len(head) > 12 else 76, INKY); line(c, [(-230, -240), (230, -240)], 5, INKY); [line(c, [(a, b), (a + 130, b)], 5, INKY, .4) for a in (-230, -65, 100) for b in range(-200, 310, 30)]
def s_times(c, t, u, d):
    wallpaper(c, rgb('B58A5A'), y=900); shelf(c, 1420, 60, 420, 4, 7); hl, hr = who(c, 'fara', 700, 1180, 920, armR=(34, 44), armL=(30, 60), look=(.4, .7), brow=1, mouth='frown'); table(c, 800); sheetp(c, 960, 850, 420, 150, -.03, lines=4); x = 880 + 130 * abs((t * 1.4) % 2 - 1); strip(c, x, 830, x + 80, 690, 12, WHITE, 26, sh=.6); disc(c, x + 40, 760, 42, WHO['fara']['skin'], 10, sh=.5); disc(c, 1250, 838, 50, INKY, 12, ry=24, sh=.6)
def s_season(c, t, u, d): riverview(c, t, 0); [parcel(c, 260 + 340 * i, 840 + 40 * (i % 2) + 6 * sin(t * 2 + i), .7, t, .1 * sin(t * 2 + i), stink=int(1 + 2 * u), eyes=False) for i in range(5)]; dim(c, .10 + .10 * sin(t * 2) * 0, (1, .55, .1)); (label(c, 'HOW FOOLISH', 560, 250, 110, CREAM, POST, -.03) if since('two6', 'foolish') > -.1 else None)
def s_waited(c, t, u, d):
    sky(c, 'hot', t, sun=False); disc(c, 960, lerp(560, 330, u), lerp(180, 300, u), rgb('F08A2E'), 26, sh=1); water(c, 660, t); slab(c, -60, 700, W + 60, 780, STONE2, sh=1, sd=1); [strip(c, 60 + 120 * i, 780, 60 + 120 * i, 960, 44, STONE, sh=.6) for i in range(17)]; slab(c, -60, 930, W + 60, H + 60, STONE3, sh=.8, sd=2)
    for i, (n, x, b) in enumerate((('mp1', 300, POST), ('lady3', 640, None), ('mp3', 1290, TEAL), ('gent', 1640, MUST))): who(c, n, x, 960, 660, top=b, armL=(34, 96), armR=(34, 96), look=(0, .5)); paperp(c, x, 600, .48, .02 * (i % 2)); 
    (label(c, 'VERY GOOD LETTER', 960, 190, 92, CREAM, NAVY, -.02) if t < 2.4 else None)
# ---- return to sender ----
def s_tide(c, t, u, d):
    q = since('thr1', 'twice'); k = clamp((q + .1) / 1.2); londonmap(c, t, tide=k)
    if q > -.1: [arrow(c, *river_at(lerp(.93, .14, k * f)), 110, 60, CREAM, pi) for f in (1, .75, .5, .25)]
    label(c, 'THE SEA', 1740, 720, 60, CREAM, NAVY); chapter(c, t, 2, 'RETURN TO SENDER', '1858')
def s_letgo(c, t, u, d):
    sky(c, 'pale', t); slab(c, -60, 150, W + 60, 1140, STONE2, sh=1, sd=1); bricks(c, -60, 160, W + 60, 760, STONE2, bw=150, bh=58, sd=5); outfall(c, 960, 420, 190, t, 1); [drop(c, 960, 520, t, 1.0, .7, i, 380) for i in range(3)]; water(c, 840, t); label(c, 'LOW WATER', 400, 760, 80, CREAM, NAVY, -.02); line(c, [(180, 830), (660, 830)], 8, POST, dash=[24, 18])
def walkshot(c, t, way, hat=False):
    sky(c, 'blue', t); 
    r = random.Random(5); x = -80 - (t * 150 * (1 if way < 0 else -1)) % 330 + (330 if way > 0 else 0) * 0
    for i in range(8): X = x + 330 * i; house_(c, X, 660, i)
    water(c, 690, t, 14, 2.2, way=way); parcel(c, 960 + 12 * sin(t * 3), 900, .95, t, stink=2, legs=9, eyes=True); (tophat(c, 960 + 12 * sin(t * 3), 720, 58) if False else None)
def house_(c, x, y, i):
    col = (BRICK, STONE2, ROSE, LEAF, STONE3, TEAL)[i % 6]; slab(c, x, y - 400, x + 310, y + 60, col, sh=.8, sd=i); cut(c, [(x - 14, y - 396), (x + 155, y - 500), (x + 324, y - 396)], shade(col, .35), sh=.7, sd=i + 3); [slab(c, x + 40 + 130 * a, y - 350 + 180 * b, x + 140 + 130 * a, y - 230 + 180 * b, LAMP, sh=-.2, edge=0, sd=4) for a in (0, 1) for b in (0, 1)]
    n = ('lady2', 'mp2', 'lady', 'gent', 'lady3', 'mp4')[i % 6]; o = {k: v for k, v in WHO[n].items() if k in ('hair', 'haircol', 'beard', 'glasses', 'tash')}; 
    with Clip(c, x + 40, y - 350, x + 140, y - 230): face(c, x + 90, y - 280, 44, WHO[n]['skin'], mouth='frown', brow=-1, look=(0, .8), **o)
def s_up(c, t, u, d): walkshot(c, t, -1); arrow(c, 300, 180, 260, 130, CREAM, pi); label(c, 'TIDE IN', 560, 180, 84, CREAM, NAVY)
def s_down(c, t, u, d): walkshot(c, t, 1); arrow(c, 1620, 180, 260, 130, CREAM, 0); label(c, 'TIDE OUT', 1340, 180, 84, CREAM, NAVY)
def s_walks(c, t, u, d):
    sky(c, 'blue', t); ridge(c, 560, LEAF, 20, 800, 1, sd=2); slab(c, -60, 800, W + 60, H + 60, STONE, sh=1, sd=1); [tree(c, 200 + 500 * i, 800, 2.0, LEAF, WOOD2) for i in range(4)]; lamp_(c, 1480, 850, 1.3, False); x = 620 + 130 * t
    for i, (n, X) in enumerate((('mp1', x - 330), ('lady2', x + 380))): who(c, n, X, 930, 640, walk=.6 * sin(t * 6 + i), top=POST if i == 0 else None, look=(-.8 if i else .8, .4), lean=.1 * (1 if i else -1), mouth='gasp')
    parcel(c, x, 940, 1.0, t, stink=2, legs=7, eyes=True); y = 940 - 74 - 206 - 40 * .5; tophat(c, x, y + 70, 74); strip(c, x + 150, 760, x + 190, 940, 12, WOOD2, sh=.6)
def s_heat(c, t, u, d):
    sheet(c, HOT2, 'dots'); [strip(c, 960, 430, 960 + 1500 * cos(a), 430 + 1500 * sin(a), 60, HOT, 420, sh=0, edge=0) for a in [2 * pi * i / 14 + t * .1 for i in range(14)]]; disc(c, 960, 430, 330, rgb('F08A2E'), 28, sh=1.4); k = popin('thr3', 'ninety'); label(c, 'JUNE 16' if since('thr3', 'sixteenth') > -.1 else 'JUNE 1858', 960, 290, 110, CREAM, NAVY, -.02); (ink(c, 'OVER 90°F', 960, 590, 160, CREAM) if k > .02 else None)
def s_banks(c, t, u, d):
    sky(c, 'hot', t); roofs(c, 450, STONE3, 8, h=(60, 150)); k = ease(ramp(t, .1, 1.3)); y = lerp(560, 830, k); cut(c, [(-60, 450), (W + 60, 450), (W + 60, H + 60), (-60, H + 60)], rgb('8C7A4C'), sh=.8, sd=1); [line(c, [(a, 520 + 40 * (a % 7)), (a + 90, 512 + 40 * (a % 7))], 6, rgb('6B5C36'), .5) for a in range(0, 1900, 170)]
    P = ((240, 600, .62), (560, 690, .74), (880, 580, .55), (1230, 700, .78), (1660, 640, .66)); [parcel(c, x, max(yy, 0), s, t, .12 * (-1) ** i, stink=2 if yy < y - 30 else 0, fl=3 if yy < y - 60 else 0) for i, (x, yy, s) in enumerate(P)]; hourglass(c, 1450, 600, .62, .72, rot=.42); water(c, y, t, 10)
def s_why(c, t, u, d):
    wallpaper(c, rgb('56708A'), y=880); window(c, 1420, 380, 420, 480, lambda q: riverview(q, t, 0), curtain=ROSE); [wisp(c, 1330 + 90 * i, 640, 1.1, t, 300, i) for i in range(3)]; who(c, 'whym', 680, 1180, 920, armR=(36, 46), armL=(30, 60), look=(.4, .6)); table(c, 800); x = 850 + 90 * abs((t * 1.6) % 2 - 1); [cut(c, [(940 + e * 6, 800), (940 + e * 210, 786), (940 + e * 230, 890), (940 + e * 6, 904)], CREAM, sh=.7, sd=2) for e in (-1, 1)]; [line(c, [(740, 820 + 18 * i), (910, 818 + 18 * i)], 4, NAVY, .5) for i in range(4)]; strip(c, x, 850, x + 60, 720, 10, WHITE, 24, sh=.5); disc(c, x + 30, 786, 40, SKINS[0], 10, sh=.5); label(c, 'EDWARD WHYMPER', 400, 170, 66, CREAM, NAVY, -.03)
def s_whyq(c, t, u, d):
    with At(c, 0, 0): sheet(c, rgb('56708A'), 'lines'); [wisp(c, 1050 + 160 * i, 1020, 2.7, t, 380, i, w=34) for i in range(5)]; who(c, 'whym', 520, 1420, 1240, mouth=saying('why1', 'frown'), look=(.8, .1), hanky=False, armR=(150, 96) if False else (30, 30), brow=-1); sheetp(c, 1370, 330, 560, 300, .03, sh=1.2); ink(c, 'JUNE 27', 1370, 280, 84, POST); [line(c, [(1150, 340 + 44 * i), (1590 - 90 * (i == 2), 346 + 44 * i)], 6, NAVY, .5) for i in range(3)]
def s_palace(c, t, u, d): k = ease(ramp(t, 0, d)); sky(c, 'hot', t); c.save(); c.translate(-160 * k + 80, 0); parliament(c, 960, 690, .72 + .04 * k); c.restore(); wall_(c, 686, STONE2, 60); water(c, 750, t); [wisp(c, 160 + 260 * i, 880, 1.5, t, 300, i) for i in range(7)]; (label(c, 'PARLIAMENT', 960, 160, 110, CREAM, NAVY, -.02) if since('thr5', 'parliament') > -.1 else label(c, 'NEW', 960, 190, 100 * min(1.05, popin('thr5', 'new')), POST, CREAM, -.06) if popin('thr5', 'new') > .05 else None)
def s_shut(c, t, u, d):
    wallpaper(c, rgb('7C3B3E'), y=900); k = ease(ramp(since('thr6', 'shut'), -.05, .25)); hot = since('thr6', 'heatwave')
    window(c, 960, 390, 620, 580, lambda q: riverview(q, t, 6), curtain=rgb('4E7A54'), open_=1 - k); r = [who(c, n, x, 1130, 840, armL=a, armR=b, mouth='flat' if hot < 0 else 'gasp', look=(l, -.3 if hot < 0 else .2), skin=mix(WHO[n]['skin'], rgb('E0604A'), .35 * clamp(hot / .4)), brow=-1) for n, x, a, b, l in (('mp3', 360, (20, 10), (120, 10) if hot < 0 else (40, 100), .8), ('mp2', 1560, (120, 10) if hot < 0 else (40, 100), (20, 10), -.8))]
    if hot > 0: [cut(c, [(x - 90 + 340 * 0, 560 + 16 * sin(t * 14)), (x + 40, 520 + 16 * sin(t * 14)), (x + 60, 640 + 16 * sin(t * 14)), (x - 70, 680 + 16 * sin(t * 14))], CREAM, sh=.8, sd=2) for x in (560, 1390)]; [dot(c, x + a, 420 + (t * 90 + 30 * a) % 120, 7, SKYB) for x in (360, 1560) for a in (-70, 60)]
def s_lime(c, t, u, d):
    wallpaper(c, rgb('7C3B3E'), y=900); window(c, 1180, 400, 640, 600, lambda q: riverview(q, t, 6), curtain=rgb('4E7A54'), k=.35); q = .5 + .5 * sin(t * 7); hl, hr = who(c, 'night2', 560, 1010, 760, armR=(96 + 16 * sin(t * 7), 14), look=(.8, 0)); strip(c, hr[0], hr[1], hr[0] + 120, hr[1] - 20, 16, WOOD, sh=.6); box(c, hr[0] + 140, hr[1] - 22, 60, 110, CREAM, .1, sh=.7); bucket(c, 330, 1000, 1.7, SLATE, WHITE)
    r = random.Random(3); [disc(c, 860 + r.uniform(0, 130), 170 + r.uniform(0, 560), r.uniform(14, 34), WHITE, 10, sh=0, edge=0) for _ in range(int(22 * u) + 3)]; [disc(c, 1370 + r.uniform(0, 130), 170 + r.uniform(0, 560), r.uniform(14, 34), WHITE, 10, sh=0, edge=0) for _ in range(int(20 * u))]; label(c, 'CHLORIDE OF LIME', 400, 160, 70, CREAM, NAVY, -.03)
def s_both(c, t, u, d): sheet(c, rgb('C9A2A0'), 'dots'); [wisp(c, 150 + 150 * i, 1060, 2.6, t, 390, i) for i in range(4)]; [wisp(c, 1320 + 150 * i, 1060, 2.6, t, 390, i + 5, col=WHITE) for i in range(4)]; who(c, 'mp4', 960, 1290, 1120, mouth='gasp', look=(sin(t * 5), 0), top=ROSE, brow=-1); label(c, 'RIVER', 330, 250, 100, STINK, NAVY, -.04); label(c, 'BLEACH', 1590, 250, 100, WHITE, NAVY, .04)
def courtroom(c, t): sheet(c, rgb('6E4B36'), 'lines'); [slab(c, 60 + 460 * i, 60, 440 + 460 * i, 620, rgb('8A6146'), sh=.6, sd=i) for i in range(4)]; [wisp(c, 100 + 1700 * i, 900, 2.2, t, 360, i) for i in (0, 1)]
def s_court(c, t, u, d): courtroom(c, t); slab(c, 620, 420, 1300, 1000, WOOD2, sh=1.3, sd=2); who(c, 'warr', 960, 900, 700, legless=True, coat=POST, mouth='frown', look=(0, .3)); wig(c, 960, 347, 84); slab(c, 580, 560, 1340, 640, WOOD, sh=1, sd=3); slab(c, 620, 636, 1300, 1000, WOOD2, sh=.6, sd=4); heads(c, 830, 70, 11, t, 6, hats=0); label(c, 'LAW COURTS', 960, 140, 76, CREAM, NAVY)
def s_judge(c, t, u, d): courtroom(c, t); who(c, 'warr', 960, 1330, 1200, legless=True, coat=POST, mouth=saying('bar1', 'frown'), look=(0, .1), brow=-1, armR=(40, 110), armL=(30, 60), tie=CREAM); wig(c, 960, 382, 142); slab(c, -60, 880, W + 60, H + 60, WOOD, sh=1.2, sd=3); [wisp(c, 300 + 1320 * i, 1000, 2.6, t, 330, i) for i in (0, 1)]
def s_whose(c, t, u, d):
    sheet(c, rgb('3F6B4A'), 'lines'); label(c, 'WHOSE JOB?', 960, 170, 120, CREAM, POST, -.02); n = 5; q = (t * 1.5) % (n - 1); X = lambda i: 230 + 365 * i
    for i, m in enumerate(('mp1', 'mp3', 'mp2', 'mp4', 'gent')): near = abs(q - i) < .75; who(c, m, X(i), 1010, 700, armL=(60, 60) if near else (18, 10), armR=(60, 60) if near else (18, 10), look=(clamp((q - i) * .8, -1, 1), .3), mouth='gasp' if near else 'flat')
    f = q - int(q); parcel(c, X(q), 740 - 130 * sin(pi * f), .62, t, .3 * sin(pi * f), stink=2)
def s_jur(c, t, u, d):
    sheet(c, rgb('C7BFA2'), 'grid'); slab(c, -60, 900, W + 60, H + 60, WOOD2, sh=1, sd=1); k = ease(ramp(since('thr8', 'not'), -.3, .3)); line(c, [(960, 930), (960, lerp(930, 120, ease(ramp(t, .4, 1.3))))], 16, POST, dash=[46, 30]); label(c, 'MY JOB', 330, 190, 90, CREAM, NAVY, -.02); label(c, 'NOT MY JOB', 1430, 190, 90, CREAM, POST, .02); x = 700 - 130 * k; hl, hr = who(c, 'mp1', x, 980, 780, mouth=talkm(t), look=(.7, .3), armR=(lerp(20, 96, ease(ramp(since('thr8', 'river'), -.2, .1))), 4), top=TEAL); parcel(c, lerp(1080, 1400, k), 980, 1.1, t, .1 * k, stink=3, fl=3)
def s_gurney(c, t, u, d):
    wallpaper(c, rgb('56635E'), y=900); [strip(c, 1180 + 170 * i, 0, 1180 + 170 * i, 700, 80, MUST if i % 2 else rgb('B06A3A'), sh=1) for i in range(4)]; strip(c, 1100, 520, 1900, 520, 90, SLATE, sh=1); [disc(c, 1180 + 170 * i, 330, 56, CREAM, 18, sh=.8) or line(c, [(1180 + 170 * i, 330), (1180 + 170 * i + 40 * cos(3.6 + 2 * u + .3 * sin(t * 9 + i)), 330 + 40 * sin(3.6 + 2 * u + .3 * sin(t * 9 + i)))], 8, POST) for i in range(4)]; [wisp(c, 1180 + 170 * i, 700, 1.4, t, 300, i) for i in range(4) if t > .8]
    k = ease(ramp(since('thr9', 'no'), -.2, .2)); hl, hr = who(c, 'gurn', 620, 1040, 860, armR=(lerp(30, 80, k), lerp(100, 20, k)), mouth=talkm(t, 'frown'), brow=-1, look=(.5, .1)); sheetp(c, hr[0] + 30, hr[1] - 30, 230, 160, -.08, lines=4); label(c, 'MR GURNEY, AIR', 480, 170, 70, CREAM, NAVY, -.02)
def s_warren(c, t, u, d): benches(c, t, y=560, look=(0, .1)); k = out_back(ramp(t, .4, .8), 1.2); who(c, 'warr', 960, lerp(1500, 1180, k), 900, mouth='flat', armR=(40, 90)); slab(c, -60, 930, W + 60, H + 60, WOOD2, sh=1, sd=8)
def s_warq(c, t, u, d): benches(c, t, y=560, look=(0, .3), hanky=True); dim(c, .25); who(c, 'warr', 620, 1300, 1120, mouth=saying('war1'), look=(.4, 0), armR=(90 + 10 * sin(t * 4), 30), armL=(30, 80)); label(c, 'SAMUEL WARREN', 1400, 190, 76, CREAM, NAVY, .02); q = since('war1', 'noble'); (riverbox(c, 1420, 540, t) if q > -.15 else None)
def riverbox(c, x, y, t):
    slab(c, x - 360, y - 210, x + 360, y + 210, MUST, sh=1.4, sd=1)
    with Clip(c, x - 330, y - 180, x + 330, y + 180): c.translate(x - 330, y - 180); c.scale(.344, .344); riverview(c, t, 5)
def s_from(c, t, u, d):
    sheet(c, rgb('3F6B4A'), 'lines'); table(c, 830, WOOD2); parcel(c, 960, 900, 2.3, t, stink=3); k = abs(cos(pi * clamp((t - .15) / .4))); 
    with At(c, 1060, 720, 1, -.05): c.scale(max(.05, k), 1); slab(c, -430, -95, 430, 95, CREAM, sh=1.2, sd=3); ink(c, 'TO: PARLIAMENT' if t < .35 else 'FROM: PARLIAMENT', 0, 42, 116, NAVY if t < .35 else POST)
def s_limeboat(c, t, u, d):
    sky(c, 'hot', t); roofs(c, 520, STONE3, 17, h=(60, 150)); water(c, 640, t); steamer(c, 520, 760, 1.1, 0, smoke=False, deckh=False, col=STONE, hull=BRICK2); [who(c, n, x, 668, 330, armR=(100 + 20 * sin(t * 6 + i), 10), look=(.7, .5)) for i, (n, x) in enumerate((('night', 330), ('nav2', 640)))]
    cut(c, [(790, 610), (900, 600), (1010 + 10 * sin(t * 8), 860), (900, 880)], WHITE, sh=.8, sd=2); [disc(c, 900 + 60 * i + 12 * sin(t * 5 + i), 860 + 16 * cos(t * 4 + i), 52, WHITE, 11, sh=.5) for i in range(6)]
    a, b = popin('thr11', 'two'), popin('thr11', 'fifteen'); (label(c, '200+ TONS A DAY', 1380, 230, 96 * min(1.05, a), CREAM, NAVY, -.02) if a > .02 else None); (label(c, '£1,500 A WEEK', 1420, 400, 96 * min(1.05, b), MUST, NAVY, .02) if b > .02 else None)
def s_fresh(c, t, u, d):
    riverview(c, t, 7); water(c, 740, t); k = max(0, sin(t * 5)); hl, hr = who(c, 'mp1', 420, 1130, 900, armR=(88, 10), mouth='smile', look=(.8, 0), top=POST); x, y = hr[0] + 40, hr[1] - 20; slab(c, x - 44, y - 40, x + 60, y + 150, ROSE, sh=1, sd=2); box(c, x + 8, y - 66, 50, 46, MUST, sh=.5); disc(c, x - 70, y - 64, 40 - 9 * k, POST, 12, sh=.6); r = random.Random(4); [disc(c, x + 90 + 520 * q, y - 70 + r.uniform(-1, 1) * 170 * q, 9 + 24 * q, WHITE, 9, sh=.3) for q in [(r.random() + t * 1.1) % 1 for _ in range(26)]]
    (label(c, 'WITH A HINT OF LIME', 1370, 820, 78, CREAM, NAVY, -.02) if since('thr11', 'air') > -.1 else None)
SHOTS_b = [(S0('two1') - .4, s_tworiver), (C('two1', 'and'), s_cubitt), (S0('cub1') - .1, s_cubq), (S0('two2') - .3, s_post), (S0('two3') - .2, s_steam), (C('two3', 'at'), s_cards), (C('two3', 'before'), s_inch), (S0('far1') - .1, s_farq), (S0('two5') - .3, s_fecul), (S0('two6') - .3, s_times), (C('two6', 'one'), s_season), (C('two6', 'it', 2) , s_waited),
 (S0('thr1') - .4, s_tide), (S0('thr2') - .3, s_letgo), (C('thr2', 'then'), s_up), (C('thr2', 'then', 2), s_down), (C('thr2', 'it', 2), s_walks), (S0('thr3') - .3, s_heat), (C('thr3', 'the', 3), s_banks), (S0('thr4') - .3, s_why), (S0('why1') - .1, s_whyq), (S0('thr5') - .3, s_palace), (S0('thr6') - .3, s_shut), (C('thr6', 'they', 2), s_lime), (C('thr6', 'so'), s_both), (S0('thr7') - .3, s_court), (S0('bar1') - .1, s_judge),
 (S0('thr8') - .3, s_whose), (C('thr8', 'somebody'), s_jur), (S0('thr9') - .3, s_gurney), (S0('thr10') - .3, s_warren), (S0('war1') - .1, s_warq), (C('war1', 'and', 2), s_from), (S0('thr11') - .3, s_limeboat), (C('thr11', 'that'), s_fresh)]
SLIDES_b = dict(s_tworiver=(1, 0), s_post=(0, 1), s_fecul=(0, -1), s_tide=(-1, 0), s_heat=(0, -1), s_palace=(1, 0), s_court=(1, 0), s_whose=(0, 1), s_limeboat=(1, 0))
