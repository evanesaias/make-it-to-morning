"""DL06, part c: motion 4 (the line) and motion 5 (go)."""
from ddl06_base import *
from ddl06_a import mcard
def s_dawn(c, t, u, d):
    sky(c, 'dawn', t); ridge(c, 560, tint('dawn', SAGE), 26, 1000, 1, sd=2); ridge(c, 660, tint('dawn', GRASS2), 18, 1200, 2, sd=3); q = out_cubic(ramp(t, 0, d + .8)); x = lerp(-300, 1240, q); rail(c, 800); loco(c, x, 800, .9, 'g', x / 72, t, cars=4, smoke=.9, v=.4, num=False, plain=(IRON, MUST), ads=('',) * 4, light_=True, riders=0); ridge(c, 880, tint('dawn', GRASS), 8, 800, 1, sd=5); station(c, 420, 960, .55)
def s_roofs(c, t, u, d):
    sky(c, 'day', t); X = -t * 420; ridge(c, 520, SAGE, 22, 900, 1 + t * .3, sd=2); ridge(c, 640, GRASS2, 14, 800, t * .7, sd=3); rail(c, 820, off=X); [strip(c, a, 830, a, 420, 16, WOOD3, sh=.4) for i in range(4) for a in ((i * 620 + X) % 2480 - 200,)]
    [wagon(c, 1660 - 480 * i, 820 + 2 * sin(t * 14 + i), '', (PLUM, TEAL, RUST, BLUE)[i], w=440, people=7, t=t + i) for i in range(4)]; [[speck(c, 1660 - 480 * i + 62 * j, 716, 24, 40 + i * 9 + j) for j in range(-3, 4)] for i in range(4)]; [[strip(c, 1660 - 480 * i + 62 * j - 30, 760, 1660 - 480 * i + 62 * j - 30, 640, 9, INKY, sh=.2) for j in range(-3, 5)] for i in range(4)]; ridge(c, 900, GRASS, 8, 800, t, sd=5); tag(c, 'ONE EVERY 12 MINUTES', 960, 170, 100, CREAM, NAVY, -.015, popin('fou2', 'people', lead=0))
def s_count(c, t, u, d):
    a = since('fou2', 'three'); b = since('fou2', 'forty'); f = lerp(.25, .97, ease((a + .3) / 1.1)); sky(c, 'day', t); ridge(c, 330, GRASS3, 26, 1300, 1, sd=2); mass(c, 340, 800, 10, 34, 11, t, 9, f); ridge(c, 900, GRASS, 6, 800, 1, sd=5); k1, k2 = popin('fou2', 'ten', n=2, lead=.2), popin('fou2', 'forty', lead=.25); tag(c, '10 A.M.', 520, 160, 90, CREAM, NAVY, 0, popin('fou2', 'ten')) if a < -.15 else tag(c, '3 P.M.', 520, 160, 90, CREAM, NAVY, 0, popin('fou2', 'three', lead=.15)); tag(c, '10,000', 1160, 180, 150, CREAM, NAVY, -.02, k1) if b < -.25 else tag(c, '40,000', 1160, 180, 150, CREAM, RED2, -.02, k2)
def house(c, x, y, s, i): col = (CREAM, ROSE, SAND, TEAL, RUST, SAGE2, BLUE)[i % 7]; h = (170, 230, 140, 260, 190)[i % 5]; slab(c, x - 55 * s, y - h * s, x + 55 * s, y, col, sh=.6, sd=i); cut(c, [(x - 66 * s, y - h * s), (x, y - (h + 52) * s), (x + 66 * s, y - h * s)], shade(col, .35), sh=.6, sd=i + 1); [slab(c, x + a * s - 11 * s, y - b * s, x + a * s + 11 * s, y - (b - 32) * s, IRON, sh=-.2, edge=0, sd=2) for a in (-24, 24) for b in range(60, h - 10, 56)]
def s_census(c, t, u, d):
    sky(c, 'day', t); ridge(c, 520, SAGE, 20, 900, 1, sd=2); slab(c, -60, 800, W + 60, H + 60, SAND, sh=1, sd=3); [house(c, 140 + 126 * i, 700, .9, i * 3 + 1) for i in range(14)]; [house(c, 80 + 150 * i, 830, 1.15, i * 2 + 3) for i in range(13)]; tag(c, 'DALLAS', 960, 180, 150, CREAM, NAVY, -.02, popin('fou3', 'dallas')); tag(c, '38,000', 960, 380, 130, LEMON, RED2, .02, popin('fou3', 'thirty', lead=.2))
def s_field(c, t, u, d): valley(c, t, 'day', 800, .97, track=False); mass(c, 640, 860, 22, 32, 4, t, 12, .9); station(c, 960, 560, .8)
LINE200, LINE100 = 300, 520
def plan(c, t, crowd_=True, press=True, push=0.0, k100=1, k200=1):
    """The field from above: the track at the bottom, the two lines, the people as hats."""
    sheet(c, GRASS, 'lines'); slab(c, -60, 790, W + 60, 850, shade(EARTH, -.1), sh=.6, sd=2); [slab(c, 46 * i - 20, 782, 46 * i, 858, WOOD3, sh=.3, sd=i % 5) for i in range(44)]; [slab(c, -60, y, W + 60, y + 10, STEEL, sh=.5, sd=3) for y in (798, 832)]
    if crowd_:
        g = random.Random(8)
        for i in range(230): x, y = g.uniform(30, 1890), g.uniform(60, 286) + push * g.uniform(60, 200); r = 15; h = HATS[i % 6]; disc(c, x + 4 * sin(t * 2 + i), y, r * 1.35, h, 11, sh=.5, sd=i % 9); disc(c, x + 4 * sin(t * 2 + i), y - 2, r * .7, shade(h, .12), 9, sh=.2, sd=i % 5)
    if press: [disc(c, 760 + 70 * i, 498, 21, (SAND, BROWN, WHITE)[i % 3], 11, sh=.6) or disc(c, 760 + 70 * i, 496, 11, shade((SAND, BROWN, WHITE)[i % 3], .15), 9, sh=.2) for i in range(6)]
    [(line(c, [(60, y), (lerp(60, 1860, k), y)], 12, WHITE, 1, [34, 24])) for y, k in ((LINE200, k200), (LINE100, k100)) if k > .01]
def eng_above(c, x, y, s, col, tr, left=False):
    with At(c, x, y, s, 0, left): slab(c, -330, -36, -130, 36, col, sh=1, sd=1); slab(c, -310, -24, -150, 24, INKY, sh=0, edge=0, sd=2); slab(c, -120, -40, -10, 40, shade(col, .25), sh=1, sd=3); slab(c, -14, -28, 200, 28, col, sh=1, sd=4); disc(c, 170, 0, 20, INKY, 12, sh=.8); [disc(c, a, 0, 14, MUST, 10, sh=.6) for a in (30, 100)]; cut(c, [(200, -34), (252, 0), (200, 34)], tr, sh=.6, sd=5)
def s_line(c, t, u, d):
    plan(c, t, k200=ease((since('fou4', 'line') + .3) / .6), k100=0, press=False); eng_above(c, 500, 820, .8, GREEN, RED); eng_above(c, 1420, 820, .8, RED, GREEN, True); tag(c, '200 YARDS', 960, 420, 120, CREAM, NAVY, -.01, popin('fou4', 'two', lead=.2))
def s_press(c, t, u, d):
    valley(c, t, 'day', 800, 0, track=False); slab(c, 330, 720, 1590, 760, WOOD, sh=1.2, sd=1); [strip(c, a, 760, a, 930, 26, WOOD3, sh=.6) for a in (400, 740, 1180, 1520)]; [photo(c, x, 722, .72, t) for x in (520, 1330)]; man(c, 'deane', 770, 724, 460, look=(.6, 0), mouth='smile', armR=(60, 50)); man(c, 'press', 1040, 724, 460, hat=SAND, mouth='smile', armL=(20, 70), look=(.6, 0)); k = popin('fou4', 'hundred', n=2, lead=.2); tag(c, '100 YARDS', 960, 130, 100, CREAM, RED2, .015, k)
def s_numbers(c, t, u, d): sheet(c, NAVY, 'grid'); tag(c, '200', 620, 460, 330, CREAM, NAVY, -.04, popin('fou5', 'please')); tag(c, '100', 1300, 460, 330, CREAM, RED2, .04, popin('fou5', 'those')); tag(c, 'CROWD', 620, 760, 90, MUST, NAVY, 0, popin('fou5', 'two')); tag(c, 'CAMERAS', 1300, 760, 90, MUST, NAVY, 0, popin('fou5', 'numbers'))
def s_rope(c, t, u, d):
    sky(c, 'day', t); ridge(c, 420, GRASS2, 20, 1200, 1, sd=3); p = 26 * abs(sin(t * 2.6)); mass(c, 400, 560, 14, 26, 4, t, 6, .97, jump=.5); crowd(c, 640 + p * .6, 56, 11, t, 13, jump=.3, mouth='o'); bow = [(lerp(-20, 1940, i / 30), 800 + p * (.6 + .4 * sin(i * .7))) for i in range(31)]; line(c, bow, 20, shade(SAND, .35)); line(c, bow, 9, CREAM, .8, [16, 18]); [man(c, 'cop', 260 + 350 * i, 1120 + p * .5, 560, hat=SAND, back=False, lean=-.05 + .1 * (i % 2), armL=(150, 14), armR=(150, 14), mouth='o', brow=.6) for i in range(5)]
def s_late(c, t, u, d):
    sheet(c, rgb('D7B98A'), 'dots'); q = ease(ramp(t, .4, 1.8)); disc(c, 640, 480, 320, NAVY, 30, sh=1.4); disc(c, 640, 480, 286, CREAM, 30, sh=0); [line(c, [(640 + 244 * cos(a), 480 + 244 * sin(a)), (640 + 270 * cos(a), 480 + 270 * sin(a))], 12, NAVY) for a in [pi * i / 6 for i in range(12)]]; m, h = -pi / 2 + 2 * pi * q, -pi / 2 + (4 + q) * pi / 6; strip(c, 640, 480, 640 + 220 * cos(m), 480 + 220 * sin(m), 16, INKY, sh=.8); strip(c, 640, 480, 640 + 150 * cos(h), 480 + 150 * sin(h), 26, RED, sh=.8); disc(c, 640, 480, 22, MUST, 12, sh=.5); hourglass(c, 1330, 480, 2.0, .25 + .6 * q, sand=MUST)
def s_200(c, t, u, d): plan(c, t); tag(c, 'THE LINE', 960, 640, 150, CREAM, NAVY, -.02, popin('fou6', 'yards', lead=.3)); 
def s_feet(c, t, u, d):
    """Forty thousand people vote with their feet."""
    sheet(c, GRASS, 'lines'); a = since('fou6', 'forwards'); ln = 590; line(c, [(20, ln), (1900, ln)], 16, WHITE, 1, [40, 26]); fw = ease((a + .15) / .35)
    for j in range(2):
        for i in range(9):
            x = 110 + 215 * i + 100 * (j % 2); st = .5 + .5 * sin(t * 6 + i * 1.3 + j); y = 250 + 170 * j + 240 * fw * (.8 + .2 * ((i * 7) % 3) / 2) - 18 * st; col = (INKY, BROWN, WOOD2, RUST, NAVY, IRON)[(i + 2 * j) % 6]; leg = (NAVY, SAGE2, PLUM, TEAL, SAND, BROWN)[(i * 5 + j) % 6]
            for e in (-1, 1): X = x + e * 34; yy = y + (26 * st if e > 0 else 26 * (1 - st)); slab(c, X - 26, -60, X + 26, yy, leg, sh=.4, sd=i % 5); cut(c, [(X - 28, yy - 12), (X + 28, yy - 12), (X + 32, yy + 60), (X + 16, yy + 86), (X - 16, yy + 86), (X - 32, yy + 60)], col, sh=.8, sd=i % 7)
# ---- motion 5 ----
def s_nose(c, t, u, d):
    valley(c, t, 'late', 770, .95); q = out_cubic(ramp(t, 0, 3.6)); a = since('fiv2', 'picture'); X = lerp(1050, 296, q); [loco(c, 960 - e * X, 770, .66, k, -X / 53 * 1.0, t, left=e < 0, cars=3, smoke=.6, v=.3 * (1 - q)) for k, e in (('g', 1), ('r', -1))]; photo(c, 960, 1100, .62, t); (c.set_source_rgba(1, 1, .92, .85 * (1 - a / .35)), c.paint()) if 0 < a < .35 else None
def s_back(c, t, u, d):
    """Each of them goes back up its own hill."""
    sky(c, 'late', t); q = ease(ramp(t, 0, d + .6)); T_ = lambda k: tint('late', k); ridge(c, 520, T_(SAGE), 26, 1200, 1, sd=2); ridge(c, 610, T_(GRASS2), 10, 1000, 1, sd=3); mass(c, 530, 640, 9, 13, 5, t, 5, .95, x0=420, x1=1500); f = lambda x: 850 - 330 * (abs(x - 960) / 960) ** 1.6; P = [(x, f(x)) for x in range(-60, 1990, 40)]; cut(c, P + [(1990, 1140), (-60, 1140)], T_(GRASS), sh=1, sd=3); line(c, [(a, b - 4) for a, b in P], 14, WOOD3); line(c, [(a, b - 12) for a, b in P], 6, STEEL)
    for k, e in (('g', 1), ('r', -1)): x = 960 - e * lerp(190, 770, q); s = (f(x + 10) - f(x - 10)) / 20; loco(c, x, f(x) - 14, .40, k, -e * q * 20, t, left=e < 0, cars=0, smoke=.7, v=.1, rot=math.atan(s)); [wagon_on(c, x - e * (330 + 134 * i), f, ADS[i], e, i, k) for i in range(3)]
def wagon_on(c, x, f, ad, e, i, k): s = (f(x + 10) - f(x - 10)) / 20; c.save(); c.translate(x, f(x) - 14); c.rotate(math.atan(s)); c.scale(.40, .40); wagon(c, 0, 0, ad, ((GREEN if k == 'g' else RED), PLUM, MUST)[i], False); c.restore()
def s_ads(c, t, u, d):
    sky(c, 'late', t); ridge(c, 560, tint('late', GRASS3), 18, 900, 1, sd=2); X = -t * 190; rail(c, 800); a = since('fiv3', 'and'); [wagon(c, 560 + 760 * i + X + 380, 800, ('CIRCUS', 'HOTEL', 'STATE FAIR', 'CIRCUS')[i], (GREEN, PLUM, TEAL, RUST)[i], w=700) if False else At_wagon(c, 640 + 800 * i + X, 800, 2.35, ('A CIRCUS', 'A NICE HOTEL', 'STATE FAIR')[i % 3], (GREEN, PLUM, TEAL)[i % 3]) for i in range(4)]
def s_six(c, t, u, d):
    sky(c, 'late', t); ridge(c, 560, tint('late', SAGE), 22, 1000, 1, sd=2); ridge(c, 660, tint('late', GRASS2), 12, 800, 2, sd=3); rail(c, 800); loco(c, 1520 + 30 * u, 800, .60, 'g', t * 1.0, t, cars=6, smoke=.7, v=.2); [tag(c, str(i + 1), 1520 + 30 * u - (770 + 330 * i) * .6, 560, 80, CREAM, RED2, 0, popin('fiv3', 'six', lead=.5 - .12 * i)) for i in range(6)]
def At_wagon(c, x, y, s, ad, col):
    with At(c, x, y, s): wagon(c, 0, 0, ad, col)
def s_horse(c, t, u, d):
    valley(c, t, 'late', 640, .97, track=True); b = since('fiv4', 'black') > -.05 and since('fiv4', 'but') < -.05; x = lerp(200, 960, ease(ramp(t, 0, 2.2))); horse(c, x, 930, 1.12, t, INKY if b else WHITE, walk=1 - ease(ramp(t, 2.0, 2.5))); tag(c, 'OR BLACK', 1480, 250, 110, CREAM, NAVY, .03, popin('fiv4', 'black') if b else 0)
def s_hat(c, t, u, d):
    sky(c, 'late', t); mass(c, 640, 860, 16, 30, 6, t, 4, .97); up = ease((since('fiv4', 'held') + .3) / .4); f = max(0, since('fiv4', 'fall') + .05); hy = lerp(560, 330, up) + 620 * f * f; hx = 960 + 60 * sin(f * 5); rs = lerp(560, 330, up)
    with At(c, 760, rs + 90, 1.5, .10): cut(c, [(-60, 40), (60, 40), (90, 900), (-90, 900)], MUST, sh=1, sd=1); slab(c, -56, -4, 56, 50, WHITE, sh=.4, sd=2)
    with At(c, 760, rs + 90, 1.9, .5 if f <= 0 else .25): palm(c, 0, 0, 1, SKINS[0])
    stetson(c, hx, hy + 170, 170, WHITE, .10 + f * 1.6)
def s_cab(c, t, u, d):
    """In the cab: the throttle, and sixteen puffs."""
    sheet(c, rgb('3A3330')); slab(c, 1060, 90, 1760, 560, tint('late', SKY), sh=-.6, sd=1); [disc(c, 1700 - (t * 330 + i * 230) % 800, 180 + 40 * (i % 3), 60, SMOKE, 12, sh=.4, sd=i) for i in range(3)]; ridge(c, 480, tint('late', GRASS2), 10, 700, t * 2, bottom=560, x0=1060, x1=1760, sd=2); slab(c, 1040, 540, 1780, 580, IRON, sh=.8, sd=2); slab(c, 1040, 70, 1070, 580, IRON, sh=.6, sd=3); slab(c, 160, 150, 900, 860, IRON2, sh=1.2, sd=4); disc(c, 530, 640, 130, INKY, 20, sh=.6); disc(c, 530, 640, 100, rgb('F08A2C'), 18, sh=-.3); disc(c, 530, 660, 60, LEMON, 14, sh=0); [disc(c, x, 280, 56, MUST, 16, sh=.6) or disc(c, x, 280, 44, CREAM, 16, sh=0) or line(c, [(x, 280), (x + 32 * cos(a), 280 + 32 * sin(a))], 7, RED) for x, a in ((360, -1.0 + .1 * sin(t * 9)), (530, -.3 + .1 * sin(t * 7)), (700, -2 + .1 * sin(t * 8)))]
    k = ease((since('fiv5', 'open') + .1) / .4); strip(c, 640, 420, lerp(760, 960, k), lerp(330, 470, k), 26, STEEL, sh=.8); disc(c, lerp(760, 960, k), lerp(330, 470, k), 30, RED, 12, sh=.6); man(c, 'barnes', 1240, 1180, 860, look=(-.7, 0), armL=(lerp(110, 88, k), 6), mouth='flat'); a = since('fiv5', 'count') + .1
    if a > 0: n = min(16, 1 + int(a / .125)); tag(c, str(n), 1560, 330, 260, CREAM, RED2, .04 * (-1) ** n, 1); 
def s_jump(c, t, u, d):
    sky(c, 'late', t); ridge(c, 600, tint('late', GRASS2), 14, 900, t, sd=2); rail(c, 780, off=-t * 200); loco(c, 700 + 60 * t, 780, 1.25, 'g', t * 4, t, smoke=1, v=.4)
    for i, n in enumerate(('stan', 'barnes')): q = clamp((t - .15 - .4 * i) / .8); x = 440 + 60 * t - 150 * i - 90 * q; y = 620 - 260 * q * (1 - q) * 2 + 300 * q; man(c, n, x, y + 60, 380, lean=-.5 * q, armL=(140, 10), armR=(140, 10), mouth='gasp', walk=.8 * sin(q * 6)) if t > .1 + .4 * i else None
def s_without(c, t, u, d):
    valley(c, t, 'late', 740, .97, off=0); q = ramp(t, 0, d + .2); [loco(c, 960 - e * lerp(1050, 470, q), 740 + (0), .62, k, q * 14, t, left=e < 0, cars=4, smoke=1, v=.75) for k, e in (('g', 1), ('r', -1))]; tag(c, 'NOBODY IN IT', 460, 250, 90, CREAM, NAVY, -.03, popin('fiv6', 'without')); tag(c, 'NOBODY HERE EITHER', 1420, 250, 76, CREAM, NAVY, .03, popin('fiv6', 'them'))
def two(c, t, mood='late', **k): valley(c, t, mood, 560, .9); [man(c, n, x, 1160, 860, look=(e * .8, -.1), mouth='flat', brow=-.7, tilt=.03 * sin(t + i), **k) for i, (n, x, e) in enumerate((('stan', 660, 1), ('barnes', 1210, -1)))]
def s_barnes(c, t, u, d): two(c, t); tag(c, 'FRANK BARNES, FIREMAN', 1210, 180, 76, CREAM, NAVY, .01, popin('fiv6', 'barnes'))
def s_pray(c, t, u, d):
    sky(c, 'late', t); mass(c, 640, 860, 14, 26, 6, t, 7, .95); man(c, 'barnes', 960, 1300, 1080, brow=-1, look=(.5, -.1), mouth=talkm(t, 'flat', NOW[0] < S1('bar1')), armL=(16, -128), armR=(16, -128))
def s_twoagainst(c, t, u, d):
    room(c, SAGE); [man(c, n, x, 1230, 1000, brow=.3, **FOLD) for n, x in (('hanr', 640),)]; k = ease((since('fiv7', 'two') + .5) / .5); man(c, 'barnes', lerp(2300, 1280, k), 1230, 1000, look=(-.5, 0), **FOLD); tag(c, '1 AGAINST' if since('fiv7', 'two') < -.05 else '2 AGAINST?', 960, 180, 130, CREAM, RED2, -.02, 1)
SHOTS_c = [(S0('fou1') - .3, mcard(4, 'fou1', 'line')), (S0('fou2') - .06, s_dawn), (A('fou2', 'later') - .1, s_roofs), (A('fou2', 'by') - .06, s_count), (S0('fou3') - .06, s_census), (A('fou3', 'so') - .06, s_field), (S0('fou4') - .06, s_line), (A('fou4', 'the', 3) - .06, s_press), (S0('fou5') - .06, s_numbers), (A('fou5', 'the') - .1, s_rope), (A('fou5', 'the', 4) - .06, s_late), (S0('fou6') - .06, s_200), (A('fou6', 'forty') - .1, s_feet),
 (S0('fiv1') - .3, mcard(5, 'fiv1', 'go')), (S0('fiv2') - .06, s_nose), (A('fiv2', 'and', 2) - .1, s_back), (S0('fiv3') - .06, s_six), (A('fiv3', 'with') - .06, s_ads), (S0('fiv4') - .06, s_horse), (A('fiv4', 'he') - .1, s_hat), (S0('fiv5') - .06, s_cab), (A('fiv5', 'and') - .06, s_jump), (A('fiv6', 'and') - .06, s_without), (A('fiv6', 'and', 2) - .06, s_barnes), (S0('bar1') - .1, s_pray), (S0('fiv7') - .06, s_twoagainst)]
SLIDES_c = {'s_m4': (0, -1), 's_census': (1, 0), 's_line': (0, 1), 's_m5': (0, -1), 's_cab': (1, 0), 's_twoagainst': (0, -1)}
