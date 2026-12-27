"""DL04, part e: somebody opens the parcel."""
from ddl04_base import *
from ddl04_a import C, riverview, under_, street
from ddl04_d import village
def s_recap(c, t, u, d):
    sheet(c, rgb('9DB7A8'), 'dots'); table(c, 800, WOOD)
    for i, (w, n) in enumerate((('floor', 'FLOOR'), ('river', 'RIVER'), ('barking', 'BARKING'), ('sea', 'SEA'))):
        q = since('end1', w) + .35
        if q > 0: k = out_cubic(q / .3); parcel(c, 330 + 420 * i, 880 - 900 * (1 - k), 1.05, t, stink=1); label(c, n, 330 + 420 * i, 770 - 900 * (1 - k), 64, CREAM, NAVY, -.03); postmark(c, 390 + 420 * i, 700, 54, 'NOT HERE', '', -.2, k=clamp((q - .45) / .12))
    chapter(c, t, 7, 'OPEN IT', 'TODAY') if False else None
def scissors(c, x, y, s, k, rot=0):
    with At(c, x, y, s, rot):
        for e in (-1, 1):
            with At(c, 0, 0, 1, e * .32 * k): strip(c, 0, 0, 0, -300, 40, SLATE, 10, sh=.8); strip(c, 0, 0, e * 40, 120, 26, IRON, sh=.6); c.new_path(); c.arc(e * 60, 170, 50, 0, 7); c.set_source_rgb(*POST); c.set_line_width(24); c.stroke()
        disc(c, 0, 0, 16, MUST, 10, sh=.3)
def s_thing(c, t, u, d): sheet(c, rgb('E3B9A0'), 'dots'); table(c, 830, WOOD); parcel(c, 960, 910, 2.1, t, stink=0); k = ease(ramp(t, .4, 1.2)); scissors(c, lerp(2100, 1240, k), 560, 1.3, .5 + .5 * sin(t * 5), -pi / 2 + .1); chapter(c, t, 7, 'OPEN IT', 'TODAY')
def s_open(c, t, u, d):
    sheet(c, rgb('F0CFA8'), 'dots'); k = out_back(ramp(t, .05, .4), 1.4); light(c, 960, 520, 760 * k, rgb('FFF6CC'), .9); [strip(c, 960, 560, 960 + 900 * cos(a), 560 + 900 * sin(a), 14, WHITE, 90, sh=0, edge=0) for a in [-pi + pi * i / 7 + .05 * sin(t) for i in range(8)]] if k > .5 else None; table(c, 830, WOOD); slab(c, 640, 480, 1280, 910, BOXP, sh=1.4, sd=1); flat(c, [(640, 480), (1280, 480), (1240, 520), (680, 520)], shade(BOXP, .4)); [cut(c, [(640 if e < 0 else 1280, 482), (960 + e * lerp(0, 60, k) if k < .3 else 640 + (640 if e > 0 else 0), 482), ((640 if e < 0 else 1280) + e * 190 * k, 482 - 170 * k), ((640 if e < 0 else 1280) + e * 210 * k, 482 - 60 * k)], shade(BOXP, -.2), sh=.9, sd=e + 3) for e in (-1, 1)]; [strip(c, 960 + e * 40, 905, 960 + e * 420, 880 + 20 * i, 12, TWINE, sh=.4) for i, e in enumerate((-1, 1))]
def tank(c, y0, y1, k, t):
    slab(c, 280, 330, 1640, 900, STONE3, sh=1.2, sd=1); slab(c, 330, 330, 1590, 850, mix(MUD2, rgb('9CC4C2'), k), sh=-.4, edge=0, sd=2); ridge(c, 350, mix(MUD, rgb('BBDAD6'), k), 6, 240, t * 2, bottom=390, sd=3, sh=0, x0=330, x1=1590); h = 130 * k; (cut(c, [(330, 850), (330, 850 - h * .8), (700, 850 - h), (1200, 850 - h * .9), (1590, 850 - h * .75), (1590, 850)], rgb('5B4A30'), sh=.3, sd=4) if k > .05 else None)
def s_settle(c, t, u, d): sky(c, 'blue', t); k = ease(ramp(t, .1, d - .1)); tank(c, 0, 0, k, t); r = random.Random(6); [box(c, r.uniform(370, 1550), min(850 - 60 * k, r.uniform(400, 700) + 420 * k), 26, 20, BROWN, r.random() * 3, sh=.3) for _ in range(30)]; label(c, 'LET IT SETTLE', 960, 190, 100, CREAM, NAVY, -.02)
def s_germs(c, t, u, d):
    sheet(c, rgb('7FB0AE')); [disc(c, 150 + 190 * i % 1900, (980 - t * 130 - 137 * i) % 1080, 14 + i % 3 * 8, rgb('A9D3CF'), 12, sh=.2) for i in range(18)]
    for i in range(9): x, y = 260 + 350 * (i % 5) + 90 * (i // 5), 280 + 320 * (i // 5) + 26 * sin(t * 2 + i); germ(c, x, y, 1.55, t, (TEAL, PLUM, rgb('E08A3C'), LEAF, POST)[i % 5], i); q = (t * .7 + i * .13) % 1; box(c, x, y - 130 + 150 * q, 34 * (1 - q) + 4, 26 * (1 - q) + 4, BROWN, q * 4, sh=.3)
    (label(c, "WE DON'T MIND", 960, 460, 110, CREAM, NAVY, -.02) if since('end2', 'mind') > -.1 else None)
def s_clear(c, t, u, d): sky(c, 'blue', t); slab(c, -60, 260, 900, 1140, STONE2, sh=1, sd=1); bricks(c, -60, 270, 900, 1000, STONE2, bw=150, bh=58, sd=3); disc(c, 700, 480, 130, SLATE, 24, sh=1); disc(c, 700, 480, 100, rgb('2C3A40'), 22, sh=-.3, edge=0); cut(c, [(640, 520), (790, 520), (960, 640), (1010, 900), (800, 900), (770, 700)], rgb('A9D9DE'), sh=.6, sd=2, smooth=False); [line(c, [(720 + 50 * i, 540 + (t * 300 + 60 * i) % 200), (760 + 60 * i, 620 + (t * 300 + 60 * i) % 200)], 8, WHITE, .8) for i in range(3)]; water(c, 820, t, 14, .8, (CLEAN, CLEAN2, CLEAN3)); (label(c, 'WATER', 1420, 420, 170, WHITE, TEAL, .02) if since('end2', 'water') > -.1 else None)
def s_1957(c, t, u, d):
    sky(c, 'grey', t); roofs(c, 520, GREYR, 13, h=(80, 180)); [strip(c, 260 + 520 * i, 520, 260 + 520 * i, 210, 50, BRICK2, 40, sh=.8) for i in range(3)]; water(c, 560, t, 9, .5, (rgb('6F7466'), rgb('5B6055'), rgb('484C44'))); cut(c, [(560, 660), (1500, 660), (1400, 780), (660, 780)], WHITE, sh=1.1, sd=1); hl, hr = who(c, 'sci', 940, 700, 500, legless=False, armR=(96, 10), look=(.7, .4), mouth='frown'); strip(c, hr[0] - 60, hr[1] + 20, hr[0] + 260, hr[1] - 40, 12, WOOD, sh=.6); X, Y = hr[0] + 290, hr[1] - 30; c.new_path(); c.arc(X, Y, 60, 0, 7); c.set_source_rgb(*IRON); c.set_line_width(9); c.stroke(); [line(c, [(X - 50 + 25 * i, Y), (X - 20 + 10 * i, Y + 150)], 4, CREAM) for i in range(5)]; ridge(c, 770, rgb('484C44'), 9, 260, t, sd=4)
    label(c, '1957', 330, 200, 120, CREAM, POST, -.03); (label(c, 'FISH: 0', 1530, 230, 120, CREAM, NAVY, .03) if since('end3', 'none') > -.1 else None)
GREYR = rgb('7E7C74')
def underw(c, t): sheet(c, CLEAN2); [flat(c, [(-10, 200 + 170 * i), (W + 10, 190 + 170 * i), (W + 10, H), (-10, H)], CLEAN3, .3) for i in range(5)]; ridge(c, 960, STONE3, 14, 500, 1, sd=2); [cut(c, [(x - 16, 980), (x - 30 + 14 * sin(t * 2 + x), 800), (x + 6 + 26 * sin(t * 2 + x), 660), (x + 24 + 12 * sin(t * 2 + x), 810), (x + 18, 980)], LEAF, sh=.5, sd=3) for x in (150, 420, 1500, 1790)]
def s_fish(c, t, u, d):
    underw(c, t); k = clamp((since('end3', 'now') + .2) / 1.5); r = random.Random(11); n = int(26 * k) + 1
    for i in range(n): v = r.uniform(60, 170); w = r.choice((-1, 1)); x = (r.uniform(0, 2200) + w * v * t) % 2200 - 140; fish(c, x, r.uniform(130, 900), r.uniform(.6, 1.3), t, (MUST, ROSE, WHITE, CORAL2, rgb('B9D3D8'), PLUM)[i % 6], i, w < 0)
    label(c, f'{int(125 * k)} KINDS', 960, 480, 170, CREAM, NAVY, -.02)
CORAL2 = rgb('EB6F4E')
def s_seal(c, t, u, d): sky(c, 'blue', t); parliament(c, 960, 620, .62); wall_(c, 616, STONE2, 46); water(c, 660, t, 12, .7, (CLEAN, CLEAN2, CLEAN2)); k = out_back(ramp(t, .1, .5), 1.5); seal(c, 960, 1000 - 170 * k + 8 * sin(t * 2.4), 1.7, t); ridge(c, 900, CLEAN3, 14, 280, t, sd=6)
def s_busy(c, t, u, d): tunnel(c, t, 960, 430, 350, 1.4, BRICK, (MUD2, MUD), level=.5); [parcel(c, 960 + (-1) ** i * 200 * z, 430 + 420 * z, .9 * z + .1, t, .1 * sin(t * 4 + i), stink=0) for i, z in enumerate(sorted([((t * .4 + j / 5) % 1) ** 1.8 for j in range(5)]))]; who(c, 'mod', 1480, 980, 620, armL=(92, 10), look=(-.7, .3), mouth='smile'); light(c, 1300, 520, 260, a=.4)
def s_spill(c, t, u, d):
    street(c, t); k = ease(ramp(since('end4', 'rained'), -.4, .6)); ridge(c, lerp(840, 690, k), MUD2, 9, 220, t * 3, bottom=876, sd=2, sh=0); [parcel(c, (i * 300 + 260 * t) % 2100 - 80, lerp(860, 744, k) + 6 * sin(t * 5 + i), .34, t, .1 * sin(t * 4 + i), stink=0) for i in range(7)]
    q = since('end4', 'spilled'); [cut(c, [(x - 40, 470), (x - 70, 330 + 20 * sin(t * 12)), (x - 24, 390), (x, 270 + 24 * sin(t * 11)), (x + 26, 390), (x + 74, 340 + 20 * sin(t * 13)), (x + 40, 470)], MUD, sh=.6, sd=2) for x in (420, 1460)] if q > -.2 else None
def s_new(c, t, u, d): tunnel(c, t * .6, 960, 470, 420, .5, rgb('A9B4B8'), (CLEAN2, CLEAN), level=.5, dark=.75); who(c, 'mod', 960, 900, 300, look=(0, -.8), mouth='gasp', armR=(30, 90), armL=(30, 90)); line(c, [(960 - 440, 230), (960 + 440, 230)], 8, MUST); [line(c, [(960 + e * 440, 200), (960 + e * 440, 260)], 8, MUST) for e in (-1, 1)]; label(c, '7 METRES', 960, 230, 90, CREAM, NAVY); (label(c, '2025', 330, 780, 110, MUST, NAVY, -.03) if since('end4', '2025') > -.1 else None)
def s_fell(c, t, u, d):
    sheet(c, rgb('BFD9DC'), 'grid'); slab(c, -60, 880, W + 60, H + 60, STONE3, sh=1, sd=1); k = ease(ramp(since('end4', 'fell'), -.2, .7))
    for j, x, n in ((0, 620, 7), (1, 1300, 1)):
        for i in range(7):
            gone = j == 1 and i >= n; y = 884 - 104 * i
            if gone: q = clamp(k * 6 - (6 - i) * .6); (parcel(c, x + 900 * q ** 2, y - 200 * q, .5, t, q * 3, stink=0) if q < 1 else None)
            else: parcel(c, x, y, .5, t, stink=0)
    label(c, 'BEFORE', 350, 800, 76, CREAM, NAVY); label(c, 'FIRST YEAR', 1640, 800, 76, MUST, NAVY); (label(c, 'ABOUT 86% LESS', 1420, 330, 100, CREAM, POST, .02) if k > .9 else None)
def s_wrong(c, t, u, d): sky(c, 'blue', t); parliament(c, 960, 600, .6); water(c, 640, t, 12, .7, (CLEAN, CLEAN2, CLEAN3)); slab(c, -60, 830, W + 60, H + 60, STONE, sh=1, sd=1); [who(c, n, 480 + 480 * i, 980, 660, mouth='smile', top=(None, POST, None)[i], armR=((140, 10) if i == 1 else (30, 20)), look=(0, 0)) for i, n in enumerate(('doc1', 'mp1', 'doc3'))]; (label(c, 'WRONG. AND SAVED.', 960, 160, 110, CREAM, NAVY, -.02) if since('end5', 'saved') > -.1 else None)
def s_nosmell(c, t, u, d):
    wallpaper(c, rgb('7C3B3E'), y=900); window(c, 960, 360, 560, 480, lambda q: (sky(q, 'blue', t), roofs(q, 700, STONE3, 3), water(q, 700, t, cols=(CLEAN, CLEAN2, CLEAN3))), curtain=rgb('4E7A54'), open_=1); r = random.Random(2); n = int(16 * clamp((t - .3) / 2.4)); [parcel(c, (170 + 240 * (i % 3)) if i % 2 else (1340 + 220 * (i % 3)), 960 - 118 * (i // 6), .62, t, .05 * (-1) ** i, stink=0, col=mix(BOXP, SLATE, .55)) for i in range(n)]; [who(c, m, x, 1120, 760, mouth='smile', look=(l, -.1), armL=(20, 20), armR=(20, 20)) for m, x, l in (('mp1', 800, .3), ('mp4', 1120, -.3))]
def s_window2(c, t, u, d):
    sky(c, 'dusk', t); ridge(c, 560, rgb('8E6A5E'), 26, 900, 1, sd=2); parliament(c, 420, 560, .34, lit=True); k = ease(ramp(t, .1, .7)); slab(c, -60, 800, W + 60, H + 60, rgb('6E5048'), sh=1, sd=1); slab(c, 1280, 520, 1560, 806, rgb('A9745A'), sh=1, sd=3); cut(c, [(1250, 526), (1420, 400), (1590, 526)], rgb('5C3B34'), sh=.8, sd=4); slab(c, 1340, 600, 1440, 700, LAMP, sh=-.2, edge=0, sd=5); face(c, 1390, 660, 34, SKINS[1], hair='bun', haircol=rgb('B9B2A6'), mouth='frown', brow=-1, look=(-.6, 0)); [parcel(c, 1130 + 190 * i, 930 - 40 * (i % 2), .72, t, .06 * (-1) ** i, stink=3) for i in range(4)]
def s_look(c, t, u, d):
    londonmap(c, t, river=(CLEAN, CLEAN2)); x, y = lerp(500, 1500, .5 + .5 * sin(t * 1.4)), 480 + 160 * sin(t * 2.3); strip(c, x + 90, y + 90, x + 300, y + 300, 50, BROWN, 66, sh=1.2); disc(c, x, y, 150, MUST, 28, sh=1.3); c.save(); c.new_path(); c.arc(x, y, 124, 0, 7); c.clip(); c.translate(x, y); c.scale(1.5, 1.5); c.translate(-x, -y); londonmap(c, t, river=(CLEAN, CLEAN2), names=False); c.restore(); c.new_path(); c.arc(x, y, 124, 0, 7); c.set_source_rgba(1, 1, 1, .18); c.fill(); (label(c, 'NO SUCH PLACE', 960, 180, 110, CREAM, POST, -.02) if since('end6', 'such') > -.1 else None)
def s_sign(c, t, u, d):
    """The last address."""
    village(c, t, 0); slab(c, -60, 830, W + 60, H + 60, shade(LEAF, .1), sh=1, sd=1); strip(c, 960, 1000, 960, 250, 40, WOOD2, sh=1); q = since('end6', 'next')
    k = out_back(ramp(t, .0, .3), 1.6)
    with At(c, 960, 330, 1, -.03): cut(c, [(-360 * k, -80), (300 * k, -80), (390 * k, 0), (300 * k, 80), (-360 * k, 80)], CREAM, sh=1.2, sd=2); (ink(c, 'AWAY', -20, 48, 130, NAVY) if k > .8 else None)
    if q > -.1: m = out_back(clamp((q + .1) / .28), 1.6); label(c, 'NEXT TO BARKING', 960, 500, 84 * max(.05, m), MUST, NAVY, .015)
    who(c, 'lady3', 420, 980, 640, armL=(40, 100), armR=(40, 100), look=(.4, .3) if t < 4 else (0, 0), mouth='flat', brow=.5); g = ease(ramp(q, .9, 2.0)); (parcel(c, lerp(2050, 1420, g), 980, .95, t, stink=2, legs=8 if g < 1 else 0, eyes=True) if q > .9 else None)
SHOTS_e = [(S0('end1') - .4, s_recap), (C('end1', 'and'), s_thing), (S0('end2') - .3, s_open), (C('end2', 'let'), s_settle), (C('end2', 'give'), s_germs), (C('end2', 'and'), s_clear), (S0('end3') - .3, s_1957), (C('end3', 'now'), s_fish), (C('end3', 'and', 3), s_seal), (S0('end4') - .3, s_busy), (C('end4', 'but'), s_spill), (C('end4', 'so'), s_new), (C('end4', 'in', 2), s_fell), (S0('end5') - .3, s_wrong), (C('end5', 'but'), s_nosmell), (C('end5', 'or'), s_window2), (S0('end6') - .3, s_look), (C('end6', 'theres', 2) - .1, s_sign)]
SLIDES_e = dict(s_recap=(1, 0), s_open=(0, 1), s_1957=(1, 0), s_busy=(0, 1), s_wrong=(1, 0), s_look=(0, -1))
