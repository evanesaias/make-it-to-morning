"""DL06, part d: the crash, the silence, and what came down."""
from ddl06_base import *
def s_caps(c, t, u, d):
    """Little explosive caps on the rail, close by."""
    sky(c, 'late', t); X = -t * 900; ridge(c, 420, tint('late', GRASS2), 12, 700, X / 200, sd=2); slab(c, -60, 760, W + 60, 830, STEEL, sh=1, sd=1); slab(c, -60, 748, W + 60, 772, shade(STEEL, -.4), sh=.3, sd=2); [slab(c, a, 830, a + 150, 900, WOOD3, sh=.6, sd=i) for i in range(9) for a in ((i * 260 + X) % 2340 - 200,)]; slab(c, -60, 890, W + 60, H + 60, EARTH, sh=.4, sd=3)
    for i in range(5):
        a = (i * 460 + X) % 2300 - 200; gone = a < 1000
        if not gone: disc(c, a, 744, 34, RED, 12, ry=16, sh=.6); disc(c, a, 738, 16, MUST, 9, ry=7, sh=0)
        else: q = (1000 - a) / 400; [strip(c, a + cos(b) * 60 * (1 + q), 720 + sin(b) * 60 * (1 + q), a + cos(b) * (90 + 200 * q), 720 + sin(b) * (90 + 200 * q), 16, (LEMON, RUST)[j % 2], 4, sh=.3) for j, b in enumerate([-pi * (.08 + .84 * k / 6) for k in range(7)])] if q < .5 else None
    wheel(c, 760, 460, 290, RED, t * 5, 12); wheel(c, 90, 460, 290, RED, t * 5 + .4, 12); strip(c, 90 + 130 * cos(t * 5), 460 + 130 * sin(t * 5), 760 + 130 * cos(t * 5), 460 + 130 * sin(t * 5), 44, STEEL, sh=1); tag(c, 'BANG', 1420, 330 + 6 * sin(t * 30), 190, LEMON, RED2, .06 * sin(t * 25), popin('cra1', 'gunfire', lead=.1))
def s_fifty(c, t, u, d):
    for j, (k, e) in enumerate((('g', 1), ('r', -1))):
        with Clip(c, 0, 540 * j, W, 540 * (j + 1)): c.save(); c.translate(0, 540 * j - 290); sky(c, 'late', t, clouds=False, sun=False); X = -e * t * 1100; [slab(c, a, 420, a + 260, 430 + 30 * (i % 2), tint('late', GRASS3), sh=.2, sd=i) for i in range(9) for a in ((i * 300 + X * .6) % 2700 - 300,)]; ridge(c, 560, tint('late', GRASS2), 8, 500, X / 90, sd=2); rail(c, 730, off=X); loco(c, 960 + e * 60, 730 + 2 * sin(t * 40), 1.02, k, t * 14 * 1, t, left=e < 0, cars=2, smoke=1, v=1); c.restore()
    slab(c, -60, 532, W + 60, 548, IRON, sh=1, sd=1); tag(c, '50 MPH', 330, 300, 120, CREAM, GREEN2, -.03, popin('cra1', 'fifty', lead=.2)); tag(c, '50 MPH', 1590, 800, 120, CREAM, RED2, .03, popin('cra1', 'fifty'))
def s_heads(c, t, u, d):
    sky(c, 'late', t); lk = lerp(1, .1, u); mass(c, 420, 600, 15, 26, 5, t, 14, .97); [crowd(c, 690, 58, 6, t, 21, x0=-20, x1=960, look=(-lk, .2), mouth='o'), crowd(c, 690, 58, 6, t, 22, x0=960, x1=1940, look=(lk, .2), mouth='o'), crowd(c, 880, 76, 4, t, 23, x0=-20, x1=960, look=(-lk, .2), mouth='flat'), crowd(c, 880, 76, 4, t, 25, x0=960, x1=1940, look=(lk, .2), mouth='o')]
def tele(c, x, y, s, q, t, smoke=1, cars=3, lift=1.0, ph=0):
    """The two engines pushed into each other by q (0 to 1)."""
    for k, e in (('r', -1), ('g', 1)):
        c.save(); c.new_path(); c.rectangle(*((-200, -200, x + 200 + 26 * q * s, H + 400) if e > 0 else (x - 26 * q * s, -200, W + 400, H + 400))); c.clip(); loco(c, x - e * (452 - 330 * q) * s, y - 26 * q * s * lift, s, k, ph, t, left=e < 0, smoke=smoke, v=0, rot=-e * .07 * q * lift, tender=False, num=False); c.restore()
        T_ = x - e * (452 - 330 * q + 440) * s
        with At(c, T_, y - 60 * q * s * lift, s, e * .20 * q * lift, e < 0): col = GREEN if k == 'g' else RED; [disc(c, a, -32, 32, INKY, 16, sh=.4) for a in (-107, -34, 46, 118)]; slab(c, -147, -205, 146, -62, col, sh=.9, sd=2); cut(c, [(-140, -205), (-60, -240), (40, -226), (140, -205)], INKY, sh=.4, sd=1)
        for i in range(cars):
            r = (-1) ** i * .24 * q * lift; X = x - e * (452 - 330 * q + 770 + (330 - 90 * q) * i) * s
            with At(c, X, y - 70 * q * s * lift * ((i + 1) % 2), s, e * r): wagon(c, 0, 0, ADS[i], ((GREEN if k == 'g' else RED), PLUM, MUST)[i % 3])
    if q > .1:
        for i, (a, b, z, r, col) in enumerate(((-40, -130, 1.3, .3, IRON), (44, -90, 1.4, -.7, RED2), (0, -200, 1.1, 1.0, GREEN2), (-20, -50, 1.2, .1, IRON2), (30, -260, .9, -.3, RED), (-70, -250, .8, .8, GREEN))): shard(c, x + a * s, y + b * s, z * s * min(1, q * 1.4), r, col, i + 11)
def s_hit(c, t, u, d):
    """The meeting."""
    a = NOW[0] - HIT; j = 16 * math.exp(-a * 4) * sin(a * 60) if a > 0 else 0; c.save(); c.translate(j, j * .6); valley(c, t, 'late', 760, .97, jump=0)
    if a < 0: X = 452 * .74 - a * 1150; [loco(c, 960 - e * X, 760, .74, k, a * 16, t, left=e < 0, cars=4, smoke=1, v=1) for k, e in (('g', 1), ('r', -1))]
    else:
        q = out_cubic(a / .55); tele(c, 960, 760, .74, q, t, smoke=.5)
        g = random.Random(5); [piece(c, i, 960 + cos(b) * v * min(a, 2) * 620, 560 + sin(b) * v * a * 700 + 620 * a * a, .5, a * 5 + i) for i in range(12) for b, v in ((-pi * g.uniform(.15, .85), g.uniform(.5, 1.1)),)] if a < 1.5 else None
        [disc(c, 960 + e * (60 + 420 * out_cubic(a / 1.3) * z), 740 - 60 * z * i % 90, 90 * z * (1 - .6 * ramp(a, .6, 2)), shade(SAND, .05 * i), 13, sh=.5, sd=i) for e in (-1, 1) for i, z in enumerate((.5, .8, 1.1))] if a < 2 else None
    c.restore()
    if 0 <= a < .12: c.set_source_rgba(1, .98, .9, .8); c.paint()
def rear_up(c, x, y, k, e, a, t):
    with At(c, x, y, .74, a * e, e < 0): c.save(); loco(c, 240, 0, 1, k, 0, t, smoke=0, tender=False, num=False); c.restore()
def s_rear(c, t, u, d):
    """What everybody expected."""
    sheet(c, rgb('EFE3C4'), 'grid'); a = ease((since('cra2', 'rear') + .3) / .6); rail(c, 806); [rear_up(c, 960 - e * lerp(560, 420, a), 806, k, e, -.92 * a, t) for k, e in (('g', 1), ('r', -1))]; tag(c, 'THE PLAN', 330, 170, 96, CREAM, NAVY, -.03, popin('cra2', 'expected')); tag(c, 'LIKE TWO HORSES', 1500, 170, 80, CREAM, NAVY, .02, popin('cra2', 'horses', lead=.3))
def s_tele(c, t, u, d):
    sheet(c, rgb('E2B98A'), 'lines'); q = ease((since('cra2', 'into') + .4) / 1.4); rail(c, 800); tele(c, 960, 800, .95, q, t, smoke=0, cars=2, lift=.4, ph=0); tag(c, 'NOT THE PLAN', 960, 190, 110, CREAM, RED2, -.02, popin('cra2', 'they', lead=.1) if since('cra2', 'they') > 0 else 0)
def s_man(c, t, u, d):
    sky(c, 'late', t); mass(c, 640, 860, 16, 28, 6, t, 17, .97); r = man(c, 'press', 960, 1230, 960, hat=SAND, look=(.5 * ease(ramp(t, .8, 1.2)), -.3), mouth='flat' if t < 1.4 else 'o', armL=(50, 95), armR=(30, 118)); box(c, 960 - 60, 770, 190, 130, CREAM, .08, sh=.9); [line(c, [(960 - 130, 740 + 24 * i), (960 - 130 + min(140, max(4, 90 * (t * 1.6 - i))), 744 + 24 * i)], 6, NAVY) for i in range(4) if t * 1.6 > i]; strip(c, 960 + 50, 700, 960 + 10 + 10 * sin(t * 20 if t < 1.6 else 0), 760, 12, RED, sh=.5)
def s_silence(c, t, u, d): valley(c, t * .2, 'late', 760, .97, clouds=True); tele(c, 960, 760, .74, 1, t * .3, smoke=0, cars=4); [disc(c, 960 + e * 150 + 12 * sin(t * 2 + i), 520 - 150 * q, 8 + 22 * q, WHITE, 10, sh=.3, sd=i) for e in (-1, 1) for i in range(3) for q in ((t * .35 + i / 3) % 1,)]
def s_gauge(c, t, u, d):
    sheet(c, IRON2); p = .72 + .28 * ramp(t, 0, d); [slab(c, -60, y, W + 60, y + 60, IRON, sh=.6, sd=i) for i, y in enumerate((120, 860))]; [dot(c, 40 + 74 * i, y + 30, 14, STEEL) for i in range(26) for y in (120, 860)]
    for x, col, e in ((560, GREEN, 1), (1360, RED, -1)):
        X = x + 5 * sin(t * 43 + x) * u; disc(c, X, 520, 300, col, 26, sh=1.4); disc(c, X, 520, 250, CREAM, 26, sh=0); [line(c, [(X + 190 * cos(a), 520 + 190 * sin(a)), (X + 230 * cos(a), 520 + 230 * sin(a))], 14, RED if i > 7 else NAVY) for i in range(11) for a in (pi * (.75 + 1.5 * i / 10),)]; a = pi * (.75 + 1.5 * min(1.08, p + .06 * u * abs(sin(t * 31)))); strip(c, X, 520, X + 190 * cos(a), 520 + 190 * sin(a), 24, RED2, 8, sh=.7); disc(c, X, 520, 28, NAVY, 12, sh=.4)
def s_boom(c, t, u, d):
    a = NOW[0] - BOOM; j = 26 * math.exp(-a * 2.4) * sin(a * 70); c.save(); c.translate(j, j * .7); sky(c, 'late', t * .2); ridge(c, 430, tint('late', SAGE), 34, 1100, .8, sd=2); ridge(c, 570, tint('late', GRASS2), 20, 1300, .3, sd=5); mass(c, 585, 700, 9, 14, 6, t, 3, .97); ridge(c, 720, tint('late', GRASS), 6, 900, 1, sd=4); rail(c, 760); wreck(c, 960, 760, 1.0, t, False)
    if a < 1.3: [cut(c, [(960 + cos(b - .10) * 90, 660 + sin(b - .10) * 90), (960 + cos(b) * 1500 * out_cubic(a / .5), 660 + sin(b) * 1500 * out_cubic(a / .5)), (960 + cos(b + .10) * 90, 660 + sin(b + .10) * 90)], (LEMON, RUST, CREAM)[i % 3], sh=.8, sd=i) for i, b in enumerate([2 * pi * k / 15 + .1 for k in range(15)])]
    steam(c, 960, 560, 130 + 420 * out_cubic(a / 1.0), t, 26, 8); iron(c, a, t, 40, 960, 640, 4, 1.2); c.restore()
    if a < .15: c.set_source_rgba(1, .99, .94, .95); c.paint()
def s_defeated(c, t, u, d):
    room(c, rgb('8E9C8B')); k = popin('cra3', 'defeated', .22, lead=.05); motion(c, 2, 960, 420, 1, 1, 1, -.05, strike=ease((since('cra3', 'defeated') + .1) / .3)); letters_(c, 'DEFEATED', 960, 715, 250, RED, k, -.06); slab(c, 60, 860, W - 60, H + 60, IRON, sh=1.4, sd=2)
# ---- what came down ----
def braid(c, x, y, s): [disc(c, x + e * 92 * s, y + 30 * s + 34 * s * i, 24 * s, rgb('9A5A2A'), 9, sh=.4) for e in (-1, 1) for i in range(4)]; [disc(c, x + e * 92 * s, y + 166 * s, 18 * s, LEMON, 8, sh=.4) for e in (-1, 1)]
def s_millie(c, t, u, d):
    sky(c, 'late', t); mass(c, 560, 800, 16, 28, 6, t, 19, .95); braid(c, 960, 1300 - .79 * 980, 1.16); man(c, 'millie', 960, 1300, 980, look=(.1, -1), mouth='o', brow=-.6, tilt=-.05); bonnet_ = None; tag(c, 'MILLIE NEMECEK, 11', 960, 880, 74, CREAM, NAVY, -.01, popin('aft1', 'millie'))
def s_83(c, t, u, d):
    sheet(c, rgb('D9A860')); [slab(c, 120 * i, 0, 120 * i + 60, 700, rgb('CF9A50'), sh=0, edge=0, sd=i) for i in range(17)]; slab(c, -60, 700, W + 60, H + 60, rgb('8A5A3A'), sh=1, sd=1); disc(c, 1500, 300, 110, CREAM, 22, sh=.8); man(c, 'old', 1230, 1180, 860, look=(-.7, 0), mouth='smile'); man(c, 'rep79', 560, 1200, 860, look=(.8, 0), armR=(70, 30), mouth='flat'); strip(c, 850, 760, 905, 660, 24, INKY, sh=.6); disc(c, 912, 640, 32, STEEL, 12, sh=.6); tag(c, '1979', 330, 170, 130, CREAM, RED2, -.04, popin('aft1', 'eighty'))
def s_air(c, t, u, d): sky(c, 'late', t * .3); iron(c, 0, t, 52, 960, 820, 11, 1.5, hang=True)
def s_down(c, t, u, d):
    """The pieces come down: a stamp, and half a wheel."""
    sky(c, 'late', t); ridge(c, 700, tint('late', GRASS), 10, 900, 1, sd=2); g = random.Random(3)
    for i in range(22): x = g.uniform(60, 1860); q = ((t * .55 + g.random()) % 1); y = lerp(-140, 900, q * q); piece(c, i * 6 + 2 + i % 4, x, y, .45, t * 3 + i) if not (since('aft2', 'postage') > -.3 and abs(x - 520) < 230) and not (since('aft2', 'half') > -.3 and abs(x - 1330) < 360) else None
    a = since('aft2', 'postage') + .1; b = since('aft2', 'half') + .1
    if a > 0: y = 500 + 14 * sin(t * 3) - 700 * (1 - ease(a / .35)); P = [(520 + 90 * cos(k), y + 112 * sin(k)) for k in (0,)]; box(c, 520, y, 210, 250, WHITE, .06 * sin(t * 2), sh=1.2); [disc(c, 520 - 105 + 26 * i, y + e * 125, 9, tint('late', SKY), 8, sh=0, edge=0) for i in range(9) for e in (-1, 1)]; box(c, 520, y, 170, 206, RED, .06 * sin(t * 2), sh=0); shard(c, 520, y - 20, 1.0, .4, IRON, 5); ink(c, 'THIS BIG', 520, y + 84, 40, CREAM)
    if b > 0: halfwheel(c, 1330, 560 + 40 * 0 - 900 * (1 - out_back(b / .4, 1) if b < .4 else 0), 2.9, .12 * sin(t * 2), RED)
def pieces_on(c, seed=6, n=26, lim=60):
    g = random.Random(seed)
    for i in range(n): x = 960 + g.gauss(0, 430); y = 800 - abs(g.gauss(0, 330)) - 30; piece(c, i, x, max(lim, y), .34, g.uniform(-3, 3)) if 40 < x < 1880 else None
YD = 5.0 * .5
def yards(n): return 820 - (820 - 300) * n / 200      # the plan: 200 yards is at y = 300, 100 yards at 560
def plan2(c, t, l100=1, l200=1, l300=0, zoom=1.0):
    sheet(c, tint('late', GRASS), 'lines'); f = lambda n: 860 - (860 - 380) * n / 200; slab(c, -60, 850, W + 60, 890, shade(EARTH, -.1), sh=.5, sd=2); [slab(c, 46 * i - 14, 844, 46 * i, 896, WOOD3, sh=.3, sd=i % 5) for i in range(44)]; return f
def s_300(c, t, u, d):
    f = plan2(c, t); g = random.Random(12); a = since('aft2', 'flew') + .5
    for n, k in ((100, 1), (200, 1), (300, ease((since('aft2', 'three') + .2) / .4))): (line(c, [(50, f(n)), (lerp(50, 1870, k), f(n))], 10, WHITE if n < 300 else RED, 1, [34, 24]), tag(c, f'{n}', 150, f(n), 70, CREAM if n < 300 else RED, NAVY if n < 300 else CREAM, 0, 1 if n < 300 else popin('aft2', 'three', lead=.15))) if k > .01 else None
    for i in range(30):
        n = min(300, abs(g.gauss(0, 150)) + 20) if i % 5 else g.uniform(255, 300); x = clamp(960 + g.gauss(0, 420), 260, 1860); q = out_cubic(clamp((a - .02 * i) / .7)); piece(c, i, lerp(960, x, q), lerp(870, f(n), q) - 120 * sin(pi * q), .42, i + 3 * q) if q > 0 else None
def s_200l(c, t, u, d):
    f = plan2(c, t); g = random.Random(12); a = 9
    for i in range(30): n = min(300, abs(g.gauss(0, 150)) + 20) if i % 5 else g.uniform(255, 300); x = clamp(960 + g.gauss(0, 420), 260, 1860); piece(c, i, x, f(n), .42, i + 3)
    line(c, [(50, f(200)), (1870, f(200))], 16, WHITE, 1, [40, 24]); tag(c, 'THE LINE', 960, f(200), 120, CREAM, NAVY, 0, popin('aft3', 'line'))
def s_tree(c, t, u, d):
    """No jokes here. A tree in the evening."""
    sky(c, 'dusk', t, clouds=False); ridge(c, 620, tint('dusk', SAGE), 30, 1100, 1, sd=2); ridge(c, 780, tint('dusk', GRASS), 14, 900, 2, sd=3); mesq(c, 1240, 850, 1.5, t, tint('dusk', rgb('6F8A55'))); k = ease((since('aft4', 'ernest') + .1) / .5); c.save(); c.push_group(); label(c, 'ERNEST DARNELL', 560, 330, 84, CREAM, NAVY, 0); c.pop_group_to_source(); c.paint_with_alpha(k); c.restore()
def flower(c, x, y, s, col=BLUE): strip(c, x, y, x, y - 90 * s, 8 * s, SAGE2, sh=.3); [disc(c, x + (12 if i % 2 else -12) * s * (1 - i / 9), y - (50 + 11 * i) * s, (15 - i) * s, shade(col, -.08 * (i % 3)), 9, sh=.3, sd=i) for i in range(8)]
def s_emma(c, t, u, d):
    sky(c, 'dusk', t, clouds=False); ridge(c, 560, tint('dusk', SAGE), 30, 1100, 2, sd=2); ridge(c, 700, tint('dusk', GRASS2), 24, 1300, .4, sd=3); line(c, [(60, 640), (1860, 640)], 5, WHITE, .5, [20, 18]); ridge(c, 830, tint('dusk', GRASS), 12, 900, 2, sd=4); [flower(c, 300 + 110 * i + 40 * sin(i * 3), 960 + 24 * sin(i * 2), 1.0 + .3 * sin(i * 1.3), tint('dusk', BLUE)) for i in range(13)]; k = ease((since('aft4', 'emma') + .1) / .5); c.push_group(); label(c, 'EMMA OVERSTREET', 960, 330, 84, CREAM, NAVY, 0); c.pop_group_to_source(); c.paint_with_alpha(k)
def s_lamps(c, t, u, d):
    """People with lamps, going back over the field."""
    sky(c, 'night', t, sun=False); ridge(c, 560, tint('night', SAGE), 30, 1100, 1, sd=2); ridge(c, 700, tint('night', GRASS), 14, 900, 2, sd=3)
    for i in range(6): x = 260 + 290 * i + 26 * sin(t * .8 + i) + 14 * t * (-1) ** i; y = 800 + 40 * sin(i * 2.3); light(c, x + 34, y - 60, 190, LEMON, .42); speck(c, x, y - 118, 25, i + 200, body=True); strip(c, x - 10, y - 50, x - 10, y, 12, INKY, sh=.2); strip(c, x + 10, y - 50, x + 10, y, 12, INKY, sh=.2); disc(c, x + 40, y - 56, 13, LEMON, 10, sh=.4)
def s_deane(c, t, u, d):
    valley(c, t, 'late', 700, .0, track=False); slab(c, -60, 850, W + 60, 890, WOOD, sh=1, sd=2); a = since('aft6', 'picture'); photo(c, 1080, 860, 1.35, t, cloth=True); man(c, 'deane', 560, 1010 - 150, 640, look=(.7, 0), armR=(74, 20), mouth='flat'); tag(c, 'JERVIS DEANE', 560, 150, 80, CREAM, NAVY, -.01, popin('aft6', 'jervis')); tag(c, '100 YARDS', 1480, 210, 90, CREAM, RED2, .02, popin('aft6', 'hundred')); (c.set_source_rgba(1, 1, .92, .8 * (1 - a / .3)), c.paint()) if 0 < a < .3 else None
def patch(c, x, y, r, left=True): e = 1; line(c, [(x - r * 1.0, y - r * .55), (x + r * .95, y - r * .25)], r * .10, INKY); disc(c, x + (-1 if left else 1) * r * .36, y - r * .04, r * .30, INKY, 10, sh=.3)
def s_brothers(c, t, u, d):
    sheet(c, rgb('6B3F36')); slab(c, -60, 800, W + 60, H + 60, WOOD3, sh=1, sd=1); line(c, [(80, 230), (1840, 210)], 8, CREAM); [(box(c, 330 + 420 * i, 330 + 6 * sin(t * 2 + i), 230, 180, INKY, .03 * sin(t * 2 + i), sh=.8), loco_mini(c, 330 + 420 * i, 372 + 6 * sin(t * 2 + i)), box(c, 330 + 420 * i, 226, 18, 40, WOOD, sh=.4)) for i in range(4)]
    man(c, 'deane', 960, 1200, 780, look=(-.4, 0), armL=(80, 20), armR=(80, 30 + 10 * sin(t * 6)), mouth=talkm(t)); patch(c, 960 - 4, 1200 - .79 * 780, 92); [man(c, n, x, 1200, 740, look=(e * .8, 0), armL=(30, 90) if e > 0 else (12, 0), armR=(30, 90) if e < 0 else (12, 0)) for n, x, e in (('bro1', 420, 1), ('bro2', 1500, -1))]
def loco_mini(c, x, y): [loco(c, x - e * 52, y, .12, k, 0, 0, left=e < 0, smoke=0, tender=False, num=False, plain=(STEEL, CREAM), trim=False) for k, e in (('g', 1), ('r', -1))]
def s_notice(c, t, u, d):
    sheet(c, rgb('B98F62'), 'lines'); box(c, 960, 510, 1360, 790, rgb('F3E8CD'), -.01, sh=1.5, sd=2); [line(c, [(330, y), (1590, y)], 5, NAVY) for y in (180, 198, 830)]; ink(c, 'NOTICE', 960, 318, 120, NAVY); T_ = [('HAVING GOTTEN ALL THE LOOSE SCREWS', 'having'), ('AND OTHER HARDWARE OUT OF MY HEAD,', 'and'), ('AM NOW READY FOR ALL', 'am'), ('PHOTOGRAPHIC BUSINESS.', 'photographic')]
    [ink(c, s, 960, 440 + 104 * i, 78, RED2 if i == 1 else NAVY) for i, (s, w) in enumerate(T_) if NOW[0] > A('dea1', w) - .15]
def s_him(c, t, u, d):
    sheet(c, TEAL); [strip(c, 960, 620, 960 + 1500 * cos(a), 620 + 1500 * sin(a), 24, shade(TEAL, -.13), 240, sh=0, edge=0) for a in [2 * pi * i / 12 + t * .12 for i in range(12)]]; man(c, 'deane', 960, 1290, 1080, mouth='smile', look=(.2, 0), tilt=.04); patch(c, 960 + 1080 * 0, 1290 - .79 * 1080, 127); [bolt(c, 960 + e * (330 + 40 * i), 380 + 120 * i + 10 * sin(t * 3 + i), .9, .5 * e + .2 * sin(t + i)) for e in (-1, 1) for i in range(3)]
def s_souv(c, t, u, d):
    valley(c, t, 'late', 760, .25); wreck(c, 1500, 780, .95, t); q = t * 330
    for i in range(11): x = -760 + 170 * i + q; y = 900 + 30 * sin(i * 2.1); s = .9 + .1 * sin(i); r = abs(sin(t * 9 + i)) ; speck(c, x, y - 120 - 16 * r, 36, i + 300, body=True); strip(c, x - 12, y - 30, x - 12 + 30 * sin(t * 9 + i), y + 30, 16, NAVY, sh=.3); strip(c, x + 12, y - 30, x + 12 - 30 * sin(t * 9 + i), y + 30, 16, BROWN, sh=.3); strip(c, x + 26, y - 70, x + 90, y - 100 - 20 * r, 14, SKINS[i % 5], sh=.3)
def s_hot(c, t, u, d):
    sheet(c, rgb('E7B27E'), 'dots'); a = since('aft9', 'fingers'); o = .0 if a < 0 else 1; y = 640 - 26 * abs(sin(t * 14)) * o; 
    with At(c, 760, 960 + 0, 2.4, .10): cut(c, [(-60, 20), (60, 20), (80, 500), (-80, 500)], PLUM, sh=1, sd=1); slab(c, -56, -14, 56, 30, WHITE, sh=.4, sd=2); palm(c, 0, -6, 1, SKINS[1], 0, False, 1.0 + .9 * o)
    yy = 560 - (0 if a < 0 else 330 * sin(min(pi, a * 2.6))); bolt(c, 790, yy + 90, 2.6, 1.3 + max(0, a) * 4); tag(c, 'OW.', 1430, 330, 230, LEMON, RED2, .05, popin('aft9', 'fingers', lead=0)); tag(c, 'STILL HOT', 1430, 640, 110, CREAM, RED2, -.02, popin('aft9', 'hot'))
def s_gone(c, t, u, d):
    valley(c, t, 'night', 800, 0, track=False); q = ease((since('aft9', 'town') + .1) / .9)
    if q < 1: c.save(); c.translate(0, 700 * q ** 2); station(c, 960, 880, 1.0); c.restore(); ridge(c, 890, tint('night', shade(GRASS, .1)), 8, 800, 2, sd=6)
    [disc(c, x, 866 + 14 * sin(i), 12, WHITE, 8, sh=.4) or slab(c, x + 24, 850, x + 44, 878, tint('night', LEMON), sh=.4, sd=i) for i, x in enumerate((330, 700, 1190, 1560))]
SHOTS_d = [(S0('cra1') - .06, s_caps), (A('cra1', 'each') - .06, s_fifty), (S1('cra1') + .12, s_heads), (HIT - .95, s_hit), (S0('cra2') - .06, s_rear), (A('cra2', 'they') - .06, s_tele), (A('cra2', 'and') - .06, s_man), (S0('dmn1') - .06, s_silence), (A('dmn1', 'and') - .06, s_gauge), (BOOM, s_boom), (S0('cra3') - .06, s_defeated),
 (S0('aft1') - .3, s_millie), (A('aft1', 'and') - .06, s_83), (S0('mil1') - .1, s_air), (S0('aft2') - .06, s_down), (A('aft2', 'and', 2) - .06, s_300), (S0('aft3') - .06, s_200l), (S0('aft4') - .2, s_tree), (A('aft4', 'emma') - .1, s_emma), (S0('aft5') - .06, s_lamps), (S0('aft6') - .06, s_deane), (A('aft6', 'he', 2) - .1, s_brothers), (S0('aft7') - .06, s_notice), (S0('aft8') - .06, s_him), (S0('aft9') - .06, s_souv), (A('aft9', 'a', 2) - .06, s_hot), (A('aft9', 'and', 2) - .06, s_gone)]
SLIDES_d = {'s_brothers': (1, 0), 's_notice': (0, 1)}
