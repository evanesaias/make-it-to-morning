"""DL04, part d: one corner of the East End, and the town called Away."""
from ddl04_base import *
from ddl04_a import C, riverview, shelf, under_
from ddl04_b import heads, cardp
from ddl04_c import pump
GREY = rgb('8C8F95')
def corner(c, k, t=0): cut(c, [(960, 330), (1160, 300), (1250, 400), (1200, 500), (1050, 520), (950, 440)], mix(rgb('E9D9A8'), PLUM, .75), sh=1.0 * k, sd=4) if k > 0 else None
def s_1866(c, t, u, d): londonmap(c, t, sew=1, river=(CLEAN, CLEAN2)); (corner(c, 1) if since('six1', 'one') > -.1 else None); (pinflag(c, 'EAST END', 1090, 400, 60, CREAM, k=popin('six1', 'east'), up=130)); chapter(c, t, 5, 'NOT CONNECTED', '1866')
def s_unfin(c, t, u, d):
    sky(c, 'grey', t); roofs(c, 520, STONE3, 19, x0=900, h=(60, 140)); under_2(c, 700); slab(c, 180, 330, 800, 704, BRICK, sh=1, sd=1); [slab(c, 230 + 140 * i, 450, 310 + 140 * i, 704, rgb('5D3A30'), sh=-.3, edge=0, sd=2) for i in range(4)]; [strip(c, a, 260, a, 704, 14, WOOD, sh=.6) for a in (150, 400, 620, 840)]; [strip(c, 130, b, 860, b, 14, WOOD, sh=.6) for b in (300, 440, 580)]; label(c, 'PUMPS: SOON', 490, 200, 80, CREAM, NAVY, -.02)
    slab(c, 700, 790, 1360, 900, BRICK2, sh=.8, sd=3); slab(c, 700, 812, 1360, 878, rgb('3A2A26'), sh=0, edge=0, sd=4); [cut(c, [(1360 + 14 * (i % 2), 790 + 22 * i), (1390 + 12 * (i % 3), 800 + 22 * i), (1360, 812 + 22 * i)], BRICK, sh=.4, sd=i) for i in range(5)]; [who(c, 'nav', 1580, 716, 380, armR=(30, 90), armL=(30, 90), mouth='flat', look=(-.6, .4))]; parcel(c, 1220 + 20 * sin(t * 2), 874, .28, t, 0, stink=1)
def under_2(c, y): cut(c, [(-60, y), (W + 60, y), (W + 60, H + 60), (-60, H + 60)], rgb('A07A4E'), sh=1, sd=1); [disc(c, 90 + 173 * i % 1900, y + 60 + (i * 97) % 280, 14 + i % 4 * 6, shade(rgb('A07A4E'), .12 - .2 * (i % 2)), 9, sh=.3) for i in range(20)]
def s_farr(c, t, u, d): wallpaper(c, rgb('7C8A78'), y=900); shelf(c, 1380, 60, 440, 4, 12); who(c, 'farr', 760, 1170, 900, armR=(34, 50), armL=(30, 60), look=(.3, .6)); table(c, 800); [slab(c, 260 - 8 * (i % 2), 772 - 34 * i, 520 + 8 * (i % 3), 804 - 34 * i, (POST, TEAL, PLUM, MUST, SLATE)[i], sh=.6, sd=i) for i in range(5)]; sheetp(c, 960, 850, 380, 130, -.02, lines=4); x = 900 + 110 * abs((t * 1.8) % 2 - 1); strip(c, x, 840, x + 70, 700, 12, WHITE, 26, sh=.6); label(c, 'WILLIAM FARR', 400, 190, 84, CREAM, NAVY, -.03)
def panel3(c, t, talk=None, stamp=0):
    wallpaper(c, rgb('6E5A74'), y=900); [who(c, n, x, 1150, 860, look=(0, .3 if stamp else 0), mouth=(talkm(t, 'flat') if talk == i else 'flat'), brow=.4, armL=(30, 90), armR=(30, 90)) for i, (n, x) in enumerate((('doc3', 420), ('farr', 960), ('doc2', 1500)))]; table(c, 800, rgb('4E3A5A'))
def s_panel(c, t, u, d):
    panel3(c, t); q = since('six2', 'john'); (sheetp(c, lerp(2200, 960, out_cubic(clamp((q + .1) / .35))), 870, 620, 150, -.02) if q > -.1 else None); (label(c, "DR SNOW: IT'S THE WATER", 960, 862, 56, CREAM, NAVY, -.02, sh=0) if q > .25 else None); label(c, '1854', 960, 170, 120, CREAM, POST, -.02); arrow(c, 960, 330 + 14 * sin(t * 6), 120, 80, MUST, pi / 2) if t > .4 else None
def s_frrq(c, t, u, d): 
    panel3(c, t, 1 if S0('frr1') < NOW[0] < S1('frr1') else None, 1); sheetp(c, 960, 870, 700, 170, 0, lines=3); glass(c, 420, 850, .7, rgb('B9DDE0')); q = since('frr1', 'reason'); 
    if q > -.1: postmark(c, 960, 860, 110, 'NO REASON', '1854', -.12, k=clamp((q + .1) / .15))
def s_pins(c, t, u, d):
    sheet(c, WOOD, 'lines'); slab(c, 200, 80, 1720, 900, CREAM, sh=1.2, sd=1); c.save(); c.rectangle(220, 100, 1480, 780); c.clip(); c.translate(-860, -330); c.scale(1.7, 1.7); londonmap(c, 0, river=(CLEAN, CLEAN2), names=False, sea=False); corner(c, 1); c.restore()
    r = random.Random(9); n = int(70 * u * 1.15)
    for i in range(min(70, n)):
        a, R = r.uniform(0, 6.28), r.uniform(0, 1) ** .6; X, Y = 1010 + 210 * R * cos(a), 385 + 130 * R * sin(a)
        if i % 14 == 9: X, Y = r.uniform(300, 1600), r.uniform(560, 860)
        dot(c, X + 4, Y + 6, 11, INKY, .25); dot(c, X, Y, 11, PLUM); dot(c, X - 3, Y - 4, 4, WHITE, .7)
    hx = 1010 + 180 * cos(t * 3); strip(c, 1700, 1100, hx + 60, 470 + 60 * sin(t * 4), 96, WHO['farr']['coat'], 76, sh=1.2); disc(c, hx + 44, 450 + 60 * sin(t * 4), 48, SKINS[4], 11, sh=.8)
def works(c, t): sky(c, 'blue', t); ridge(c, 520, LEAF, 18, 900, 1, sd=2); slab(c, -60, 700, W + 60, H + 60, STONE2, sh=1, sd=1); water(c, 740, t, 8, .3, (rgb('8FB6A8'), rgb('7BA396'), rgb('688F84'))); slab(c, 1300, 300, 1760, 706, BRICK, sh=1, sd=3); [cut(c, [(1350 + 130 * i, 690), (1350 + 130 * i, 520), (1395 + 130 * i, 470), (1440 + 130 * i, 520), (1440 + 130 * i, 690)], rgb('5D6B74'), sh=-.3, edge=0, sd=4) for i in range(3)]; slab(c, 1640, 100, 1710, 306, BRICK2, sh=.8, sd=5); label(c, 'WATER COMPANY', 1530, 390, 60, CREAM, NAVY)
def s_company(c, t, u, d): works(c, t); who(c, 'mp3', 700, 1130, 900, top=TEAL, mouth='smile', brow=-.4, armL=(40, 100), armR=(40, 100), look=(.1, -.2)); (label(c, 'QUITE SURE', 420, 200, 90, MUST, NAVY, -.03) if since('six3', 'sure') > -.2 else None)
def s_comq(c, t, u, d):
    works(c, t); q = since('com1', 'several'); (eel(c, 1990 - 330 * q, 850, 300, t, .8, dead=False) if q > 0 else None); hl, hr = who(c, 'mp3', 760, 1300, 1080, top=TEAL, mouth=saying('com1', 'smile'), armR=(84, 40), armL=(40, 100), look=(.3, 0)); glass(c, hr[0], hr[1] + 60, .72, rgb('CDE9EC'))
def s_pipe(c, t, u, d): wallpaper(c, rgb('C98E72'), y=900); slab(c, 960, 760, 1800, 900, STONE, sh=1, sd=1); strip(c, 1700, 0, 1700, 470, 80, SLATE, sh=1); strip(c, 1735, 450, 1230, 450, 90, SLATE, sh=1); disc(c, 1225, 450, 52, shade(SLATE, .2), 16, ry=60, sh=.5); disc(c, 1218, 450, 34, INKY, 14, ry=44, sh=0); who(c, 'gent', 800, 1110, 860, lean=.14, look=(1, .1), mouth='flat', armR=(60, 60)); [dot(c, 1218, 500 + (t * 500 + 90 * i) % 280, 9, rgb('A9D3DA')) for i in range(3)]
def s_eel(c, t, u, d):
    wallpaper(c, rgb('C98E72'), y=900); slab(c, 760, 800, 1900, 940, STONE, sh=1, sd=1); k = ease(ramp(since('six4', 'found'), -.1, .5)); 
    strip(c, 1960, 400, 1340, 400, 210, SLATE, sh=1); disc(c, 1335, 400, 88, shade(SLATE, .2), 20, ry=122, sh=.5); disc(c, 1322, 400, 60, INKY, 18, ry=94, sh=0); 
    with Clip(c, 0, 0, 1326, H): eel(c, lerp(1320, 640, k), 415 + 330 * max(0, k - .55) ** 2, 700, t, 1.5)
    who(c, 'gent', 320, 1150, 860, mouth='gasp' if k > .3 else 'flat', look=(1, .1), armR=(70, 60) if k > .3 else (30, 40), armL=(60, 60) if k > .3 else (20, 20), lean=-.06 * k); (label(c, 'NOT A DROP', 700, 190, 90, CREAM, POST, -.03) if k > .9 else None)
def s_candles(c, t, u, d):
    """Thousands of people. Small lights on the steps by the water, and nothing else."""
    sky(c, 'night', t); roofs(c, 470, rgb('39425F'), 23, h=(60, 170)); water(c, 470, t, 8, .3, (rgb('34405E'), rgb('2B3550'), rgb('232B42'))); [slab(c, -60, 700 + 70 * i, W + 60, H + 60, shade(rgb('555B70'), .06 * i), sh=.7, sd=i) for i in range(4)]; r = random.Random(5)
    for i in range(60):
        a = i / 60; q = clamp((u * 1.5 - a) / .08); x, y = r.uniform(80, 1840), 704 + 70 * (i % 4)
        if q > 0: light(c, x, y - 34, 60, a=.35 * q); slab(c, x - 7, y - 26, x + 7, y, CREAM, sh=.4, sd=1); cut(c, [(x - 6, y - 28), (x + 1.5 * sin(t * 9 + i), y - 50 - 5 * q), (x + 6, y - 28)], rgb('F39A3B'), sh=0, edge=0, jit=0)
def s_mind(c, t, u, d): wallpaper(c, rgb('7C8A78'), y=900); hl, hr = who(c, 'farr', 760, 1170, 940, armR=(84, 44), look=(.8, -.1), mouth='flat' if since('six5', 'it', 2) < 0 else talkm(t)); glass(c, hr[0], hr[1] + 60, .8, mix(rgb('B9DDE0'), MUD, .4)); (label(c, 'IT WAS THE WATER', 1390, 240, 96, CREAM, NAVY, .02) if since('six5', 'it', 2) > -.1 else None)
def s_chair2(c, t, u, d):
    from ddl04_c import s_chair
    s_chair(c, t, u, d); who(c, 'farr', 1420 + 60, 1010, 740, look=(-.8, .4), mouth='frown', armL=(24, 40), armR=(14, 10))
# ---- Barking ----
def village(c, t, pile=0, mood='blue'):
    sky(c, mood, t); ridge(c, 470, LEAF, 14, 900, 1, sd=2); [house2(c, 90 + 250 * i, 560, .62, i) for i in range(5)]; slab(c, 1420, 300, 1500, 560, STONE3, sh=.8, sd=1); cut(c, [(1400, 304), (1460, 190), (1520, 304)], SLATE, sh=.6, sd=2); slab(c, 1500, 420, 1700, 560, STONE3, sh=.8, sd=3); cut(c, [(-60, 550), (W + 60, 550), (W + 60, 660), (-60, 680)], shade(LEAF, .2), sh=.8, sd=4); cut(c, [(-60, 660), (W + 60, 640), (W + 60, 780), (-60, 800)], rgb('8C7A4C'), sh=.6, sd=5)
    r = random.Random(7); [parcel(c, r.uniform(60, 1860), r.uniform(690, 800), r.uniform(.34, .5), t, r.uniform(-.3, .3), stink=1 if i % 2 == 0 else 0) for i in range(pile)]; water(c, 790, t)
def house2(c, x, y, s, i): 
    with At(c, x, y, s): col = (WHITE, ROSE, STONE, SKYB, CREAM)[i % 5]; slab(c, -170, -270, 170, 0, col, sh=.9, sd=i); cut(c, [(-196, -262), (0, -400), (196, -262)], (BRICK, SLATE, BRICK2)[i % 3], sh=.8, sd=i + 2); slab(c, -40, -150, 40, 0, (TEAL, POST, NAVY)[i % 3], sh=.3, sd=3); [box(c, e * 105, -160, 60, 70, rgb('5D6B74'), sh=-.2, edge=0) for e in (-1, 1)]
def s_arrived(c, t, u, d): village(c, t, 0); [parcel(c, lerp(2100, 260 + 330 * i, out_cubic(clamp((t - .15 * i) / 1.2))), 900 + 5 * sin(t * 2 + i), .74, t, .08 * sin(t * 2 + i), stink=2, eyes=i == 2) for i in range(5)]; chapter(c, t, 6, 'BARKING', '1868')
def s_lives(c, t, u, d):
    village(c, t, 9)
    for i, (n, x, h) in enumerate((('lady3', 420, None), ('sail', 760, None), ('lady', 1100, None), ('nav2', 1440, None))): who(c, n, x, lerp(1700, 960, out_back(clamp((since('sev1', 'somebody') + .25 - .14 * i) / .35), 1.2)), 660, armL=(30, 100), armR=(30, 100), brow=1, mouth='frown', look=(.0, .1))
    (label(c, 'WELCOME TO BARKING', 960, 170, 96, CREAM, NAVY, -.01) if since('sev1', 'barking') > -.35 else None)
def s_petition(c, t, u, d):
    sheet(c, rgb('9DB7A8'), 'dots'); slab(c, 560, 60, 1360, 900, rgb('F4EFE2'), sh=1.4, sd=1); ink(c, 'TO THE GOVERNMENT', 960, 170, 84, NAVY); r = random.Random(4); n = int(26 * u * 1.2)
    for i in range(min(26, n)): x, y = 620 + 370 * (i % 2), 250 + 48 * (i // 2); line(c, [(x + 16 * j, y + r.uniform(-12, 12)) for j in range(r.randrange(9, 18))], 5, (NAVY, INKY, TEAL)[i % 3], .8)
    for j, (x, y, col, sk) in enumerate(((300, 1100, 'sail', 1), (1640, 1100, 'lady', 0), (1500, 1160, 'nav2', 2))): X, Y = 960 + (x - 960) * .55 + 60 * sin(t * 5 + j * 2), 560 + 70 * cos(t * 4 + j) + 70 * j; strip(c, x, y, X, Y, 92, WHO[col]['coat'], 72, sh=1); disc(c, X, Y, 46, SKINS[sk], 11, sh=.7); strip(c, X, Y, X - 40, Y - 80, 12, WHITE, 26, sh=.5)
def s_stuck(c, t, u, d):
    sky(c, 'pale', t); ridge(c, 470, LEAF, 14, 900, 1, sd=2); water(c, 560, t); cut(c, [(360, 860), (620, 730), (960, 690), (1340, 740), (1580, 870), (1580, 960), (360, 960)], rgb('7B6A40'), sh=1, sd=1); r = random.Random(3); [parcel(c, 520 + 118 * i, 830 - 60 * sin(pi * i / 8) + 10 * (i % 2), .46, t, .1 * (-1) ** i, stink=1 if i % 3 == 0 else 0) for i in range(9)]; steamer(c, 960, 700, 1.1, 0, smoke=True, rot=-.14 + .012 * sin(t * 3)); ridge(c, 880, MUD3, 14, 260, t, sd=5); (label(c, 'DANGEROUS', 420, 200, 100, CREAM, POST, -.04) if since('sev2', 'dangerous') > -.1 else None)
def s_passed(c, t, u, d):
    sheet(c, rgb('C7BFA2'), 'lines'); slab(c, -60, 900, W + 60, H + 60, WOOD2, sh=1, sd=1); q = max(0, since('sev2', 'replied') + .2); p = min(4.2, q * 1.9); X = lambda i: 260 + 420 * i
    for i, m in enumerate(('mp2', 'mp1', 'gurn', 'mp3', 'mp4')): near = abs(p - i) < .8; who(c, m, X(i), 970, 740, armL=(80, 10) if near and p > i - .4 and p <= i else (16, 10), armR=(80, 10) if near and p >= i else (16, 10), look=(clamp(p - i, -1, 1), .2), mouth='flat')
    sheetp(c, X(p) + 40, 540 - 70 * sin(pi * (p % 1)), 210, 150, .2 * sin(p * 6), lines=4)
def s_notours(c, t, u, d): sheet(c, rgb('5E7B8A'), 'lines'); slab(c, -60, 880, W + 60, H + 60, WOOD2, sh=1, sd=1); [who(c, n, x, 960, 780, top=b, armL=(40, 100 + 10 * sin(t * 4)), armR=(40, 100 + 10 * sin(t * 4)), mouth='flat', look=((-.7, .5), (.7, .5))[i], tilt=(.08, -.08)[i]) for i, (n, x, b) in enumerate((('mp3', 420, TEAL), ('gent', 1500, MUST)))]; cut(c, [(600, 930), (700, 800), (860, 740), (1060, 740), (1230, 810), (1320, 930)], rgb('7B6A40'), sh=1, sd=2); [parcel(c, 760 + 130 * i, 850 - 40 * (i == 1) - 20 * (i == 2), .6, t, .12 * (-1) ** i, stink=2) for i in range(4)]; (label(c, 'NEVER SEEN IT BEFORE', 960, 190, 100, CREAM, NAVY, -.01) if since('sev3', 'wasnt') > -.3 else None)
def dusk(c, t): sky(c, 'dusk', t, clouds=False); disc(c, 460, 430, 120, rgb('F3B27A'), 24, sh=0); ridge(c, 470, rgb('6E5364'), 12, 900, 1, sd=2); water(c, 500, t, 8, .35, (rgb('8E6A72'), rgb('6A5065'), rgb('4A3C54')), 240)
def s_alice(c, t, u, d): dusk(c, t); steamer(c, 760 + 46 * t, 640, 1.0, t, lights=True, dark=.45, smoke=True); ridge(c, 760, rgb('43364D'), 8, 260, t * .5, sd=6); (label(c, 'SEPTEMBER 1878', 1480, 200, 74, CREAM, NAVY) if t > .5 else None)
def s_still(c, t, u, d):
    """The river after it. No wreck, no people: only the water and the lamps on the shore."""
    k = clamp(u * 1.6); sky(c, 'night', t); ridge(c, 470, rgb('2B3048'), 12, 900, 1, sd=2); water(c, 500, t, 6, .25, (rgb('333E5C'), rgb('2A334D'), rgb('20283D')), 260)
    for i in range(11): x = 130 + 165 * i; q = clamp(k * 11 - i); (light(c, x, 440, 80, a=.5 * q), dot(c, x, 440, 9, LAMP, q), [line(c, [(x - 20 + 6 * sin(t * 2 + j), 560 + 46 * j), (x + 20 + 6 * sin(t * 2 + j), 560 + 46 * j)], 6, LAMP, .30 * q * (1 - j / 6)) for j in range(5)]) if q > 0 else None
def s_away2(c, t, u, d): s_still(c, t + 5, 1, d); q = since('sev4', 'harder'); (letters(c, 'AWAY', 960, 420, 230, mix(CREAM, NIGHT, .15 + .55 * clamp(q / 2.4)), .8) if q > -.2 else None)
def ship(c, x, y, s, t, k=1.0, lab=None):
    with At(c, x, y, s, .02 * sin(t * 1.5)): [disc(c, 330 + 60 * i, -330 - 40 * i + 6 * sin(t * 2 + i), 32 + 12 * i, rgb('A9A093'), 11, sh=.4) for i in range(3)]; strip(c, 320, -120, 310, -300, 56, IRON, 48, sh=.8); slab(c, 230, -210, 420, -90, CREAM, sh=.8, sd=1); [box(c, 265 + 45 * i, -160, 26, 28, SLATE, sh=0, edge=0) for i in range(4)]; [parcel(c, -330 + 120 * i, -92, .42, t, .05 * (-1) ** i, stink=1) for i in range(int(4 * k))]; cut(c, [(-470, -110), (470, -110), (420, 60), (-390, 60)], rgb('4A3A34'), sh=1.1, sd=2); line(c, [(-456, -84), (458, -84)], 8, POST)
def s_ships(c, t, u, d): sky(c, 'blue', t); ridge(c, 520, LEAF, 10, 900, 1, sd=2); water(c, 640, t, 16, 1, (CLEAN, CLEAN2, CLEAN3)); ship(c, 620 + 110 * t, 730, 1.0, t); ridge(c, 800, CLEAN3, 16, 280, t * 1.4, sd=5); label(c, '1887', 420, 200, 120, CREAM, POST, -.03)
def s_dropsea(c, t, u, d):
    sky(c, 'pale', t); water(c, 520, t, 18, 1, (CLEAN, CLEAN2, CLEAN3)); ship(c, 760, 590, .9, t, 0); ridge(c, 640, CLEAN2, 16, 300, t * 1.4, sd=5); slab(c, -60, 960, W + 60, H + 60, shade(CLEAN3, .4), sh=0, sd=3)
    for i in range(6): q = clamp((t - .28 * i) / 1.1); (parcel(c, 420 + 130 * i, lerp(600, 960 - 40 * (i % 3), q ** 1.4), .5, t, q * 1.5 * (-1) ** i, stink=0) if q > 0 else None)
    [fish(c, 1400 + 120 * i - 30 * t, 760 + 70 * i, .8, t, (MUST, ROSE, CORAL_)[i], i) for i in range(3)]
CORAL_ = rgb('EB6F4E')
def s_bovril(c, t, u, d):
    sky(c, 'blue', t); water(c, 760, t, 14, 1, (CLEAN, CLEAN2, CLEAN3)); slab(c, -60, 800, W + 60, H + 60, WOOD, sh=1, sd=1, tex='lines'); hl, hr = who(c, 'sail', 520, 1130, 900, armR=(92, 60), mouth='smile' if since('sev5', 'beef') < 0 else 'gasp', look=(.7, -.1)); X, Y = 1280, 860
    slab(c, X - 190, Y - 330, X + 190, Y, WHITE, sh=1.4, sd=2); c.new_path(); c.arc(X + 210, Y - 180, 90, -pi / 2, pi / 2); c.set_source_rgb(*WHITE); c.set_line_width(40); c.stroke(); disc(c, X, Y - 330, 190, shade(WHITE, .1), 26, ry=44, sh=0); disc(c, X, Y - 326, 166, rgb('4A2616'), 26, ry=34, sh=0, edge=0); [wisp(c, X - 90 + 90 * i, Y - 350, 1.0, t, 230, i, col=WHITE, a=.8) for i in range(3)]; label(c, 'BEEF DRINK', X, Y - 150, 64, BRICK2, CREAM)
    ship(c, 1730 - 50 * t * 0, 690, .26, t)
def s_guess(c, t, u, d):
    sky(c, 'pale', t); water(c, 700, t, 16, 1.4, (CLEAN, CLEAN2, CLEAN3)); w0 = S1('sev6') if False else A('sev6', '1998'); q = clamp((NOW[0] - S0('sev6') - .3) / (w0 - S0('sev6') - .35)); y = int(1887 + 111 * q ** 1.3); ship(c, (300 + 900 * t) % 2700 - 400, 780, .7, t); ridge(c, 860, CLEAN3, 14, 300, t * 2, sd=5); label(c, str(y), 960, 360, 330 if q >= 1 else 260, MUST if q >= 1 else CREAM, NAVY if q >= 1 else POST, -.02)
def s_net(c, t, u, d):
    wallpaper(c, rgb('8E7BA8'), y=900); table(c, 800, rgb('C9A66E')); BEI = rgb('DDD3BB'); slab(c, 620, 120, 1300, 660, BEI, sh=1.4, sd=1); slab(c, 680, 170, 1240, 580, rgb('2F7F7B'), sh=-.4, edge=0, sd=2); slab(c, 820, 656, 1100, 720, shade(BEI, .1), sh=.8, sd=3); slab(c, 520, 716, 1400, 830, BEI, sh=1, sd=4); [box(c, 1180, 760 + 24 * i, 180, 8, shade(BEI, .3), sh=0, edge=0) for i in range(2)]; slab(c, 640, 880, 1200, 950, BEI, sh=1, sd=5); [box(c, 680 + 40 * i, 900 + 22 * j, 30, 14, WHITE, sh=.2) for i in range(13) for j in range(2)]
    slab(c, 720, 210, 1200, 540, WHITE, sh=.4, edge=0, sd=6); slab(c, 720, 210, 1200, 246, NAVY, sh=0, edge=0, sd=7); ink(c, 'WHERE IS AWAY?', 960, 330, 56, NAVY); n = int(clamp((t - .5) / 1.6) * 10); [slab(c, 760 + 40 * i, 400, 792 + 40 * i, 440, POST, sh=0, edge=0, sd=8) for i in range(n)]; ink(c, 'LOADING', 960, 506, 40, BROWN); label(c, '1998', 330, 230, 110, CREAM, POST, -.04); who(c, 'sci', 1640, 1130, 800, look=(-.8, .2), mouth='flat', armL=(40, 40))
SHOTS_d = [(S0('six1') - .4, s_1866), (C('six1', 'the', 3), s_unfin), (S0('six2') - .3, s_farr), (C('six2', 'twelve'), s_panel), (S0('frr1') - .1, s_frrq), (S0('six3') - .3, s_pins), (C('six3', 'the', 3), s_company), (S0('com1') - .1, s_comq), (S0('six4') - .3, s_pipe), (C('six4', 'and', 2), s_eel), (S0('six5') - .4, s_candles), (C('six5', 'and'), s_mind), (C('six5', 'john'), s_chair2),
 (S0('sev1') - .4, s_arrived), (C('sev1', 'you'), s_lives), (S0('sev2') - .3, s_petition), (C('sev2', 'the', 3), s_stuck), (C('sev2', 'the', 4), s_passed), (S0('sev3') - .3, s_notours), (S0('sev4') - .5, s_alice), (C('sev4', 'about'), s_still), (C('sev4', 'i', 2) if False else C('sev4', 'only') - .2, s_away2), (S0('sev5') - .3, s_ships), (C('sev5', 'and'), s_dropsea), (C('sev5', 'sailors'), s_bovril), (S0('sev6') - .3, s_guess), (C('sev6', 'you', 2), s_net)]
SLIDES_d = dict(s_1866=(1, 0), s_pins=(0, 1), s_arrived=(-1, 0), s_petition=(0, -1), s_notours=(1, 0), s_ships=(1, 0), s_net=(0, 1))
