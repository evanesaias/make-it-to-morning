"""DL04, part a: the opening and the first address, under the floor."""
from ddl04_base import *
def riverview(c, t=0, st=5):
    sky(c, 'hot', t); roofs(c, 640, STONE3, 3, h=(60, 150)); dome(c, 1300, 520, .9); water(c, 640, t); [wisp(c, 200 + 380 * i, 760, 1.6, t, 360, i) for i in range(st)]
def s_window(c, t, u, d):
    wallpaper(c, rgb('7C3B3E'), y=900); window(c, 960, 400, 640, 600, lambda q: riverview(q, t, 0), curtain=rgb('4E7A54'), k=1, open_=1); k = ease(ramp(t, -.35, 1.5))
    for i in range(5): wisp(c, 800 + 80 * i, 690, .9 + 1.9 * k, t, 210 + 250 * k, i, w=34)
    for i, (n, x, b) in enumerate((('mp1', 300, POST), ('mp2', 1620, TEAL))): h = t > 1.0 + .35 * i; who(c, n, x + (-60 if i == 0 else 60) * ramp(t, 1.2, 2.2), 1130, 860, top=b, hanky=h, mouth='gasp', look=(.8 if i == 0 else -.8, -.1), armL=(20, 30), lean=(-.06 if i == 0 else .06) * ramp(t, 1.0, 1.4))
    if t > .5: label(c, 'JUNE 1858', 960, 850, 84, CREAM, NAVY, -.02)
def shelf(c, x, y, w, rows=4, seed=1):
    slab(c, x, y, x + w, y + 190 * rows + 20, WOOD2, sh=1, sd=1); r = random.Random(seed)
    for j in range(rows):
        slab(c, x + 16, y + 16 + 190 * j, x + w - 16, y + 186 + 190 * j, shade(WOOD2, .35), sh=0, edge=0, sd=2); X = x + 22
        while X < x + w - 50: q = r.uniform(20, 40); h = r.uniform(110, 158); slab(c, X, y + 186 + 190 * j - h, X + q, y + 186 + 190 * j, (POST, TEAL, MUST, PLUM, LEAF, SLATE)[r.randrange(6)], sh=.25, sd=3); X += q + 2
def s_flee(c, t, u, d):
    sheet(c, rgb('8A6A48'), 'lines'); [shelf(c, 40 + 480 * i, 40, 460, 4, i) for i in range(4)]; slab(c, -60, 850, W + 60, H + 60, rgb('8E2F34'), sh=1, sd=4); label(c, 'LIBRARY', 960, 120, 74, MUST, NAVY)
    for i in range(3): wisp(c, 60 + 210 * i + 200 * t, 900, 2.2, t, 420, i, w=36)
    for i, n in enumerate(('mp3', 'mp1', 'mp4', 'mp2')): x = 420 + 330 * i + (t * 330) - 330; who(c, n, x, 960 + 14 * abs(sin(t * 9 + i)), 720, top=(POST, TEAL, MUST, ROSE)[i], hanky=True, lean=.13, walk=.9 * sin(t * 9 + i), armL=(-60 + 20 * sin(t * 9 + i), 20), look=(-.8, 0))
def s_river(c, t, u, d): sky(c, 'hot', t); roofs(c, 610, STONE3, 5, h=(50, 120)); parliament(c, 1000, 640, .60); wall_(c, 636, STONE2, 54); water(c, 700, t); [wisp(c, 230 + 240 * i, 830, 1.5, t, 330, i) for i in range(7)]; [parcel(c, 300 + 560 * i + 30 * t, 880 + 26 * (i % 2) + 5 * sin(t * 2 + i), .34, t, .08 * sin(t * 2 + i), stink=0) for i in range(3) if since('open2', 'rather') > -.1]
def s_home(c, t, u, d):
    sheet(c, STONE, 'grid'); slab(c, 620, 40, 1300, 940, STONE2, sh=1, sd=1); cut(c, [(690, 940), (690, 330), (760, 200), (880, 120), (960, 92), (1040, 120), (1160, 200), (1230, 330), (1230, 940)], shade(WOOD2, .15), sh=.8, sd=2); k = ease(ramp(since('open2', 'coming'), -.2, .5)); slab(c, 690 + 250 * k * 0, 300, lerp(1230, 850, k), 940, WOOD2, sh=1, sd=3); [box(c, lerp(960, 770, k), a, lerp(420, 120, k), 14, IRON, sh=.4) for a in (420, 800)]
    slab(c, -60, 936, W + 60, H + 60, STONE3, sh=1, sd=4); label(c, 'PARLIAMENT', 960, 120, 70, CREAM, NAVY); x = lerp(300, 560, ease(ramp(t, 0, 1.6))) + 330 * k; y = 940
    wisp(c, x, y, 2.6, t, 260, 1, w=60); hx, hy = x + 2.6 * 56 * sin(18 * .62 - t * 2.6 + 2.1) * .9, y - 2.6 * 250; [dot(c, hx + e * 22, hy + 60, 12, WHITE) or dot(c, hx + e * 22 + 4, hy + 60, 6, INKY) for e in (-1, 1)]; tophat(c, hx, hy + 70, 62, .1 * sin(t * 2.6)); slab(c, x + 70, y - 200, x + 230, y - 90, BRICK2, sh=1, sd=6); box(c, x + 150, y - 210, 60, 20, BROWN, sh=.3); box(c, x + 150, y - 145, 164, 12, MUST, sh=0)
def s_word(c, t, u, d):
    sheet(c, TEAL, 'dots'); k = popin('open3', 'word'); q = since('open3', 'away'); 
    if q < -.06: slab(c, 460, 330, 1460, 690, CREAM, sh=1.4, sd=1); [line(c, [(560 + 210 * i, 610), (720 + 210 * i, 610)], 12, NAVY) for i in range(4)]; [label(c, w, x, y, 80 * min(1.05, k), col, NAVY, r) for w, x, y, col, r, k in ((w_, x_, y_, q_, r_, popin('open3', z_)) for w_, x_, y_, q_, r_, z_ in (('THROW IT ____', 480, 230, MUST, -.05, 'story'), ('SEND IT ____', 1450, 220, ROSE, .04, 'word'), ('WISH IT ____', 1420, 810, BOXP, -.03, 'use'), ('PUT IT ____', 500, 810, STINK, .04, 'day'))) if k > .02]
    else: letters(c, 'AWAY', 960, 660, 460 * min(1.05, out_back(clamp((q + .06) / .3), 2)), MUST, 1.6, -.02)
def loo(c, x, y, s, pull=0.0):
    """The marvellous new machine."""
    with At(c, x, y, s):
        strip(c, 120, -330, 120, -640, 26, MUST, sh=.6); slab(c, 20, -790, 240, -640, WOOD, sh=1, sd=1); slab(c, 10, -806, 250, -784, WOOD2, sh=.5, sd=2); cut(c, [(-150, -300), (170, -300), (120, -170), (70, -110), (80, 0), (-70, 0), (-60, -110), (-110, -180)], WHITE, sh=1.2, sd=3); [disc(c, a, b, 15, TEAL, 8, sh=0, edge=0) for a, b in ((-70, -230), (10, -210), (90, -240), (0, -60))]; slab(c, -170, -326, 190, -296, WOOD, sh=.7, sd=4)
        y1 = -500 + 70 * pull; line(c, [(20, -700), (-90, -690), (-90, y1)], 6, IRON); box(c, -90, y1 + 20, 34, 56, CREAM, sh=.5)
def s_handle(c, t, u, d):
    k = ease(ramp(since('open3', 'pull'), -.05, .2)); wallpaper(c, rgb('9CC0B4'), rgb('6B8A84'), 900); loo(c, 960, 930, 1.12, k); q = since('open3', 'goes'); strip(c, 640, 470 + 78 * k, 850, 415 + 78 * k, 66, POST, sh=1); disc(c, 860, 410 + 78 * k, 40, SKINS[0], 10, sh=.6)
    y = 560 + 300 * max(0, since('open3', 'pull')) ** 2 * 3
    if y < 900:
        with Clip(c, 0, 0, W, 596): parcel(c, 950, y, .62, t, .2 * t, stink=0)
    (label(c, 'AWAY', 1480, 480, 150, MUST, NAVY, .05) if q > -.05 else None)
def s_eat(c, t, u, d):
    wallpaper(c, rgb('D9A76B'), y=900); who(c, 'gent', 960, 1180, 900, armL=(38, 96), armR=(38, 100), mouth='gasp' if since('open4', 'eating') > .1 else talkm(t, 'smile'), look=(0, .5 if since('open4', 'eating') > .1 else -.1)); table(c, 800, rgb('E9E2D0')); disc(c, 960, 850, 210, WHITE, 24, ry=62, sh=.8); disc(c, 960, 842, 150, shade(WHITE, .06), 22, ry=42, sh=0); [disc(c, 900 + 60 * i, 826 - 8 * (i % 2), 38, (BRICK, LEAF, MUST)[i], 11, ry=26, sh=.4) for i in range(3)]; strip(c, 700, 880, 690, 770, 12, SLATE, sh=.4); strip(c, 1220, 880, 1230, 770, 12, SLATE, sh=.4)
def s_parcel(c, t, u, d):
    sheet(c, rgb('E3B9A0'), 'dots'); table(c, 790, WOOD); k = out_back(ramp(t, .0, .32), 1.3); parcel(c, 960, 860 - 760 * (1 - k), 2.0, t, stink=0); q = since('open4', 'string'); (label(c, 'BROWN PAPER', 420, 380, 78, BOXP, NAVY, -.05) if since('open4', 'brown') > -.1 else None); (label(c, 'STRING', 1500, 380, 78, CREAM, TWINE, .05) if q > -.1 else None)
def s_nobody(c, t, u, d):
    sheet(c, rgb('8FB3A6'), 'dots'); slab(c, -60, 900, W + 60, H + 60, STONE3, sh=1, sd=1); parcel(c, 960, 940, 1.25, t, stink=3, fl=3)
    for i, (n, x, f, b) in enumerate((('lady', 250, 1, None), ('mp3', 520, 1, MUST), ('mp4', 1400, -1, TEAL), ('lady2', 1680, -1, None))): who(c, n, x, 950, 700, top=b, lean=-.13 * f + .02 * sin(t * 3 + i), look=(f, .4), mouth='frown', brow=-1, armL=((104, -14) if f < 0 else (20, 10)), armR=((104, -14) if f > 0 else (20, 10)))
def s_title(c, t, u, d):
    sheet(c, MUD2, 'dots'); water(c, 700, t); [wisp(c, 130 + 280 * i, 760, 2.1, t, 380, i, a=.8) for i in range(7)]; k = out_back(ramp(t, .05, .4), 1.5)
    with At(c, 960, 470, k, -.02): slab(c, -720, -290, 720, 250, BOXP, sh=1.8, sd=1); strip(c, -480, -290, -476, 250, 14, TWINE, sh=.4); strip(c, -720, 176, 720, 180, 14, TWINE, sh=.4); slab(c, -640, -230, 640, 130, CREAM, sh=.6, sd=2); ink(c, 'TO:', -590, -150, 60, POST, 'l'); ink(c, 'THE GREAT STINK', 0, 50, 190, NAVY); ink(c, 'FROM: LONDON', 590, -150, 60, NAVY, 'r')
    postmark(c, 1440, 640, 150, 'LONDON', 'JUNE 1858', -.2, k=ramp(t, .75, .87))
# ---- under the floor ----
def house(c, x, y, s, k=.5, pit=True, rooms=2):
    """A house cut open: a room upstairs, one downstairs, a pit under the floor. k: how full the pit is."""
    with At(c, x, y, s):
        cut(c, [(-330, -640), (0, -800), (330, -640)], BRICK2, sh=1, sd=1); slab(c, -310, -650, 310, 0, BRICK, sh=1.2, sd=2); slab(c, -270, -620, 270, -340, rgb('E8C9A0'), sh=-.3, edge=0, sd=3); slab(c, -270, -310, 270, -16, rgb('A9C4B4'), sh=-.3, edge=0, sd=4); box(c, 230, -760, 60, 130, BRICK2, sh=.6)
        if pit: slab(c, -190, 16, 190, 330, STONE3, sh=1, sd=5); slab(c, -160, 30, 160, 304, rgb('4A3A2C'), sh=-.3, edge=0, sd=6); [parcel(c, a, b, .34, 0, .1 * (i % 3 - 1), stink=0, sh=.5) for i, (a, b) in enumerate(((-100, 300), (0, 300), (100, 300), (-52, 232), (56, 232), (0, 164), (-100, 160))) if i < k * 7]
def under_(c, y, col=rgb('A07A4E')): sheet(c, col); [disc(c, 90 + 173 * i % 1900, y + 60 + (i * 97) % 330, 16 + i % 4 * 7, shade(col, .12 - .2 * (i % 2)), 9, sh=.3) for i in range(26)]
def s_house(c, t, u, d):
    under_(c, 560); c.save(); c.rectangle(0, 0, W, 600); c.clip(); sky(c, 'blue', t); roofs(c, 600, STONE3, 9); c.restore(); slab(c, -60, 590, W + 60, 622, LEAF, sh=.6, sd=2); house(c, 1180, 606, 1.0, .35 + .3 * u); who(c, 'lady', 1180, 296, 236, armR=(80, 40), armL=(20, 20)); y = lerp(560, 900, clamp((since('one1', 'floor') + .3) / .4) ** 2); parcel(c, 1290, y if since('one1', 'floor') > -.3 else 560, .30, t, stink=0); chapter(c, t, 0, 'UNDER THE FLOOR', '1800')
def s_pit(c, t, u, d):
    under_(c, 200); slab(c, -60, 60, W + 60, 190, WOOD, sh=1, sd=1, tex='lines'); slab(c, 420, 190, 1500, 1120, STONE3, sh=1, sd=2); slab(c, 490, 190, 1430, 1120, rgb('4A3A2C'), sh=-.4, edge=0, sd=3)
    for i in range(12): q = clamp((t - .12 * i) / .3); (parcel(c, 620 + 226 * (i % 4) + 50 * (i // 4 % 2), 930 - 160 * (i // 4) - 700 * (1 - q) ** 2, .84, t, .06 * (i % 3 - 1), stink=0, sh=.7) if q > 0 else None)
    if since('one1', 'cesspool') > -.1: label(c, 'CESSPOOL', 960, 330, 130, CREAM, NAVY, -.03)
def s_night(c, t, u, d):
    sky(c, 'night', t); disc(c, 1560, 190, 80, LAMP, 20, sh=.5); roofs(c, 720, rgb('4A5470'), 6, h=(120, 300)); slab(c, -60, 716, W + 60, H + 60, rgb('3B435C'), sh=1, sd=1); lamp_(c, 1720, 900, 1.5)
    light(c, 1720, 390, 330, a=.4)
    for i, n in enumerate(('night', 'night2')): x = -200 + 560 * i + 300 * t; hl, hr = who(c, n, x, 930 + 8 * abs(sin(t * 6 + i)), 640, walk=.7 * sin(t * 6 + i), armL=(6, 0), armR=(30, 20), look=(.6, 0)); bucket(c, hr[0], hr[1] + 112, 1.0, SLATE, MUD3); parcel(c, hr[0], hr[1] + 20, .26, t, .1, stink=1); bucket(c, hl[0], hl[1] + 112, 1.0, WOOD)
def s_farm(c, t, u, d):
    sky(c, 'blue', t); ridge(c, 560, LEAF, 34, 900, 1, sd=2); ridge(c, 680, shade(LEAF, .15), 12, 700, 1, sd=4); [line(c, [(960 + (a - 960) * .3, 690), (a, 1080)], 16, rgb('6B4B2E'), .6) for a in range(-600, 2600, 260)]
    k = out_back(ramp(since('one1', 'sold'), .0, .5), 1.6)
    for i in range(5): z = .4 + .9 * k; X, Y = 900 + 200 * i, 930 - 60 * (i % 2); [disc(c, X + a * z, Y - b * z, 60 * z, shade(rgb('8FB45A'), q), 11, sh=.5) for a, b, q in ((-40, 20, .1), (40, 20, .15), (0, 50, -.05), (0, 16, -.2))]
    who(c, 'nav2', 520, 960, 700, armR=(70, 30), mouth='smile', look=(.6, .3), hat='flat', hatcol=MUST); parcel(c, 240, 960, .8, t, stink=1); [disc(c, 700 + 34 * i, 610 - 70 * abs(sin(t * 5 + i)), 20, MUST, 10, sh=.5) for i in range(3) if since('one1', 'sold') > 0]
def street(c, t, y=470, rain=True):
    """A street cut open: houses above, a brick drain below."""
    under_(c, y); c.save(); c.rectangle(0, 0, W, y); c.clip(); sky(c, 'grey', t); roofs(c, y + 4, BRICK, 4, h=(180, 300), sh=1); c.restore(); slab(c, -60, y - 4, W + 60, y + 44, STONE2, sh=.8, sd=2)
    slab(c, -60, y + 180, W + 60, y + 440, BRICK2, sh=.8, sd=3); slab(c, -60, y + 214, W + 60, y + 406, rgb('3A2A26'), sh=-.4, edge=0, sd=4)
    if rain: r = random.Random(2); [line(c, [(x, yy), (x - 12, yy + 44)], 5, rgb('6E94A8'), .8) for x, yy in ((r.uniform(0, W), (r.uniform(0, y) + t * 1100) % y) for _ in range(60))]
def grate(c, x, y): slab(c, x - 60, y - 8, x + 60, y + 190, BRICK2, sh=.5, sd=6); slab(c, x - 38, y, x + 38, y + 200, rgb('3A2A26'), sh=0, edge=0, sd=7); [strip(c, x - 34 + 17 * i, y - 8, x - 34 + 17 * i, y + 34, 7, IRON, sh=.2) for i in range(5)]
def s_rain(c, t, u, d): street(c, t); [grate(c, a, 470) for a in (420, 1460)]; ridge(c, 830, rgb('7FA6B4'), 9, 200, t * 3, bottom=876, sd=2, sh=0); [strip(c, a, 500, a, 830, 26, rgb('7FA6B4'), sh=0) for a in (420, 1460)]; (label(c, 'FOR RAIN', 940, 770, 110, CREAM, NAVY, -.02) if since('one2', 'rain') > -.1 else None)
def s_punish(c, t, u, d):
    street(c, t, rain=False); grate(c, 960, 470); k = ease(ramp(since('one2', 'punished'), -.7, -.3)); q = since('one2', 'parcel'); x, y = lerp(960, 1110, k), lerp(460, 330, k); who(c, 'gent', 700, 476, 400, armR=(96 if k < .5 else 30, 10), look=(1, .2), mouth='flat' if k < .5 else 'gasp'); parcel(c, x, y, .42, t, -.2 * k, stink=1)
    if k > 0: strip(c, 2000, 90, lerp(2000, 1230, k), lerp(90, 268, k), 130, NAVY, 100, sh=1.3); hx, hy = lerp(2000, 1200, k), lerp(90, 276, k); disc(c, hx, hy, 66, SKINS[1], 12, sh=.8); [strip(c, hx - 20, hy - 36 + 24 * i, hx - 96, hy - 30 + 24 * i, 23, shade(SKINS[1], .05 * (i % 2)), sh=.3) for i in range(4)]
    label(c, 'RAIN ONLY', 1450, 770, 100, CREAM, POST, .02); ink(c, 'UNTIL ABOUT 1815', 560, 806, 74, CREAM)
def s_double(c, t, u, d):
    sky(c, 'pale', t); k = since('one3', 'doubled') > -.1; dome(c, 960, 520, 1.1); roofs(c, 700, STONE3, 12, x0=520, x1=1400, h=(60, 150)); 
    if k: q = out_back(ramp(since('one3', 'doubled'), -.1, .3), 1.5); c.save(); c.translate(0, 420 * (1 - q)); roofs(c, 760, shade(BRICK, -.15), 21, h=(90, 200)); roofs(c, 900, BRICK, 33, h=(120, 240), sh=1); c.restore()
    slab(c, -60, 896, W + 60, H + 60, STONE2, sh=1, sd=2)
def s_loo(c, t, u, d):
    sheet(c, rgb('B9D3C4'), 'dots'); [strip(c, 960, 520, 960 + 1500 * cos(a), 520 + 1500 * sin(a), 30, rgb('CDE2D2'), 260, sh=0, edge=0) for a in [2 * pi * i / 12 + t * .12 for i in range(12)]]; slab(c, 640, 880, 1280, 980, PLUM, sh=1, sd=1); loo(c, 960, 884, .92); who(c, 'lady2', 420, 980, 720, armR=(100, 20), mouth='smile', look=(.8, -.1)); who(c, 'mp1', 1500, 980, 760, armL=(100, 20), mouth='smile', look=(-.8, -.1), top=MUST)
    if since('one3', 'flushing') > -.1: label(c, 'NEW!', 1310, 250, 130, POST, CREAM, .1)
def s_flush(c, t, u, d):
    tunnel(c, t * 1.4, 960, 440, 330, 2.2, BRICK, (rgb('8FB6BE'), WHITE), level=.5); q = ease(ramp(t, .1, d - .1)); z = lerp(.16, 1.5, q ** 2); yy = 440 + 460 * q; [disc(c, 960 + 300 * z * sin(i * 2.4 + t * 6), yy + 40 * z + 60 * z * cos(i * 1.7), 70 * z * (.6 + .4 * sin(i)), WHITE if i % 2 else rgb('BFE0E4'), 11, sh=.4) for i in range(9)]; parcel(c, 960 + 40 * sin(t * 6), yy, z, t, .22 * sin(t * 7), stink=0, eyes=True)
def s_rule(c, t, u, d):
    street(c, t, rain=False); k = ramp(since('one4', 'turned'), -.1, .5); sx = abs(cos(pi * k)); new = k > .5; line(c, [(960, 0), (960, 130)], 8, BROWN); c.save(); c.translate(960, 300); c.scale(max(.04, sx), 1); slab(c, -430, -170, 430, 170, CREAM if not new else MUST, sh=1.4, sd=1); ink(c, 'NOT IN HERE' if not new else 'ONLY IN HERE', 0, 44, 140, POST if not new else NAVY); c.restore(); arrow(c, 960, 590, 150, 90, POST if not new else NAVY, pi / 2)
def s_connect(c, t, u, d):
    street(c, t, rain=False); (label(c, '1847', 960, 158, 110, CREAM, NAVY, -.02) if since('one4', '1847') > -.1 else None)
    for i in range(6):
        x = 170 + 316 * i; k = ease(ramp(t, .25 + .22 * i, .55 + .22 * i))
        if k > 0: strip(c, x, 480, x, 480 + 210 * k, 78, SLATE, sh=.6)
        q = (t * .9 - .22 * i - .6)
        if k >= 1 and q > 0: y = 520 + 500 * (q % 1.1) ** 2; (parcel(c, x + (y > 690) * (y - 690) * .9, min(y, 868), .30, t, q * 3, stink=0) if y < 1000 else None)
    [parcel(c, (i * 330 + t * 260) % 2100 - 80, 868, .34, t, .1 * sin(t * 5 + i), stink=0) for i in range(5) if t > 1.8]
def s_30000(c, t, u, d):
    under_(c, 0); slab(c, -60, -60, W + 60, 250, LEAF, sh=1, sd=1); 
    for i in range(10): x, y = 210 + 375 * (i % 5), 470 + 300 * (i // 5); disc(c, x, y, 130, STONE3, 18, ry=92, sh=.6); disc(c, x, y, 106, rgb('3A2A26'), 18, ry=72, sh=-.3, edge=0); k = clamp((t - .16 * i) / .16); (disc(c, x, y - 300 * (1 - k), 118, WOOD, 18, ry=82, sh=.5 + 2 * (1 - k)) if k > 0 else None)
    n = int(30000 * ease(ramp(since('one4', 'thirty'), -.5, .7))); label(c, f'{n:,}', 960, 180, 170, CREAM, POST, -.01)
def s_lovely(c, t, u, d):
    wallpaper(c, rgb('E9B7AE'), rgb('A87546'), 900); [box(c, 380 + 580 * i, 300, 260, 320, MUST, sh=.8) or box(c, 380 + 580 * i, 300, 220, 280, (SKYB, LEAF, ROSE)[i], sh=0, edge=0) for i in range(3)]; who(c, 'lady', 620, 1000, 780, mouth='smile', armR=(80, 60), armL=(60, 20), lean=.04 * sin(t * 3)); who(c, 'mp4', 1000, 1000, 800, mouth='smile', armL=(70, 60), armR=(30, 20), lean=-.04 * sin(t * 3)); who(c, 'lady3', 1400, 1000, 760, mouth='smile', armL=(40, 100), armR=(40, 100)); [strip(c, 200 + 300 * i, 960, 230 + 300 * i, 930, 6, WHITE, sh=0) for i in range(6)]
def s_dinner(c, t, u, d):
    wallpaper(c, rgb('6D4A5E'), y=900); light(c, 960, 380, 620, a=.45); ask = since('one5', 'where') > -.1
    for i, (n, x) in enumerate((('mp2', 300), ('lady2', 660), ('mp3', 1040), ('lady3', 1400), ('mp1', 1700))): w = i == 1; who(c, n, x, 1180, 800, legless=True, armL=(30, 110), armR=((150, 10) if w and ask else (30, 110)), mouth=(saying('one5', 'flat') if w and ask else 'gasp' if ask and since('one5', 'go') > .1 else 'flat'), look=((.0, 0) if w else ((-.9 if i > 1 else .9), 0) if ask else (0, .5)))
    table(c, 830, rgb('EDE6D6')); [disc(c, 200 + 380 * i, 880, 120, WHITE, 18, ry=34, sh=.6) for i in range(5)]; [strip(c, 480 + 960 * i, 830, 480 + 960 * i, 700, 18, MUST, sh=.6) or cut(c, [(466 + 960 * i, 700), (480 + 960 * i, 640 + 8 * sin(t * 11 + i)), (494 + 960 * i, 700)], rgb('F39A3B'), sh=0) for i in range(2)]
C = lambda *a: A(*a) - .10
SHOTS_a = [(0, s_window), (C('open1', 'and'), s_flee), (S0('open2') - .3, s_river), (C('open2', 'so'), s_home), (S0('open3') - .3, s_word), (C('open3', 'you', 2), s_handle), (S0('open4') - .3, s_eat), (C('open4', 'so'), s_parcel), (C('open4', 'nobody'), s_nobody), (S0('open5') - .2, s_title),
 (S0('one1') - .4, s_house), (C('one1', 'called') - .5, s_pit), (C('one1', 'when'), s_night), (C('one1', 'took'), s_farm), (S0('one2') - .3, s_rain), (C('one2', 'until'), s_punish), (S0('one3') - .3, s_double), (C('one3', 'and'), s_loo), (C('one3', 'you'), s_flush), (S0('one4') - .3, s_rule), (C('one4', 'from'), s_connect), (C('one4', 'in'), s_30000), (S0('one5') - .3, s_lovely), (C('one5', 'there'), s_dinner)]
SLIDES_a = dict(s_flee=(1, 0), s_word=(0, -1), s_title=(0, 1), s_house=(1, 0), s_rain=(0, 1), s_double=(1, 0), s_30000=(0, -1))
