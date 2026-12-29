"""DL06, part a: two trains and one vote; motion 1."""
from ddl06_base import *
def experts(c, t, y=700, names=('eng', 'boss', 'fit', 'eng2', 'eng3', 'eng4'), x0=260, x1=1660, s=760, mouth='flat', no=0, yes=0, hands=(20, 30), look=(0, 0), **k):
    """The people who know, behind the table."""
    for i, n in enumerate(names):
        x = lerp(x0, x1, i / max(1, len(names) - 1)); tl = no * .16 * sin(t * 9 + i) + yes * 0; man(c, n, x, y + 330 + yes * 10 * sin(t * 8 + i), s, legless=True, mouth=mouth, tilt=tl, look=(look[0] + no * .8 * sin(t * 9 + i), look[1] + yes * .7 * sin(t * 8 + i)), armL=hands, armR=hands, **k)
def s_two(c, t, u, d):
    valley(c, t, 'day', 760, .55); q = ramp(t, 0, d); [loco(c, x, 760, .72, k, e * (t * 1.2), t, left=l, cars=1, smoke=.6, v=.15) for k, x, l, e in (('g', 330 + 190 * q, False, 1), ('r', 1590 - 190 * q, True, 1))]; tag(c, 'TEXAS, 1896', 960, 190, 92, CREAM, NAVY, -.02, popin('open1', '1896'))
def hold(c, x, y, s, left, open_, skin, sleeve):
    """A big hand that holds an engine by its roof, like a toy."""
    with At(c, x, y - 240 * open_ ** 1.5, s, 0, left): cut(c, [(-70, -900), (70, -900), (56, -190), (-56, -190)], sleeve, sh=1.2, sd=1); slab(c, -60, -230, 60, -180, WHITE, sh=.5, sd=2); [strip(c, a, -110, a + b * (1 + 1.6 * open_), 40, 34, shade(skin, .06 if i % 2 else 0), 26, sh=.8, sd=i) for i, (a, b) in enumerate(((-46, -34), (-16, -10), (16, 12), (44, 36)))]; cut(c, [(-62, -190), (62, -190), (72, -100), (40, -70), (-40, -70), (-72, -100)], skin, sh=.7, sd=3)
def s_letgo(c, t, u, d):
    valley(c, t, 'day', 770, .55, clouds=False); a = max(0, since('open1', 'go') + .05); q = a * a * 300; o = ease(a / .3)
    for k, x, l, e in (('g', 470, False, 1), ('r', 1450, True, -1)): loco(c, x + e * q, 770, .92, k, a * a * 5, t, left=l, smoke=.4 + .5 * o, v=.3 * o); hold(c, x + e * -40, 430, 1.15, l, o, SKINS[0], MUST)
def s_tickets(c, t, u, d):
    sheet(c, rgb('E7C98F'), 'lines'); slab(c, 430, 90, 1490, 1100, GREEN2, sh=1.6, sd=1); slab(c, 560, 280, 1360, 860, IRON2, sh=-.6, sd=2); light(c, 960, 520, 480, a=.35)
    with Clip(c, 562, 282, 1358, 858): man(c, 'crush', 960, 1330, 960, hat=WHITE, mouth='grin', armR=(110, 40), armL=(30, 60))
    slab(c, 520, 838, 1400, 900, WOOD, sh=1.2, sd=3); label(c, 'TICKETS', 960, 186, 130, CREAM, NAVY); k = popin('open1', 'tickets', lead=.3); tag(c, '$2', 1290, 560, 150, LEMON, RED2, .10 + .03 * sin(t * 3), k)
def s_watch(c, t, u, d):
    sky(c, 'day', t); ridge(c, 430, tint('day', GRASS2), 24, 1200, 1, sd=3); mass(c, 420, 620, 11, 24, 6, t, 5, .97); crowd(c, 700, 46, 14, t, 3); crowd(c, 860, 64, 10, t + 1, 8); tag(c, '40,000', 960, 220, 190, CREAM, RED2, -.03, popin('open2', 'thousand', lead=.3))
def s_safe(c, t, u, d): room(c, SAGE); experts(c, t, yes=1 if since('open2', 'experts') > -.6 else .3, mouth='smile'); table(c, 700); tag(c, 'IT IS SAFE', 960, 180, 150, CREAM, GREEN2, -.02, popin('open2', 'safe') if since('open2', 'safe') > -.1 else popin('open2', 'because', lead=.5))
def s_no(c, t, u, d):
    room(c, SAGE); a = since('open3', 'no'); experts(c, t, no=1 if a > -.1 else 0, mouth='flat' if a < 0 else 'o'); table(c, 700)
    for i in range(6): k = out_back((a - .05 * i) / .25, 2) if a > .05 * i else 0; tag(c, 'NO', 260 + 280 * i, 250 + 26 * (i % 2), 84, CREAM, RED2, .08 * sin(i * 2), k)
def s_except(c, t, u, d):
    room(c, SAGE); x = lerp(1240, 960, ease(ramp(t, 0, .7))); man(c, 'hanr', x, 1230, 1050, brow=.6, **FOLD, look=(-.4, 0)); [man(c, n, x - 640 - 330 * i, 1230, 1000, look=(.8, 0), mouth='flat') for i, n in enumerate(('eng4', 'eng3'))]; table(c, 830, GREEN2)
def s_title(c, t, u, d):
    room(c, PLUM); a = since('open4', 'boiler'); [man(c, n, x, 1040, 760, legless=True, look=(e * (.9 if a > -.3 else 0), 0), mouth='flat' if a < 0 else 'o') for n, x, e in (('eng', 330, 1), ('boss', 620, 1), ('eng2', 1300, -1), ('eng3', 1590, -1))]; k = ease((a + .45) / .5); boiler(c, 960, lerp(1300, 706, k), .86, t, .30 + .25 * ramp(a, .5, 2), .2); table(c, 700, RED2); tag(c, 'BOILER', 960, 806, 74, CREAM, NAVY, 0, popin('open4', 'boiler', lead=0)); tag(c, 'ALL THOSE IN FAVOUR?', 960, 150, 104, CREAM, NAVY, -.01, popin('open4', 'vote'))
def mcard(n, key, word=None, k3='number'):
    def f(c, t, u, d):
        room(c, (SAGE, SAGE, SAGE2, ROSE, SAND, GRASS2, SAGE, SKY2)[n]); table(c, 800, (0, GREEN2, IRON, TEAL, PLUM, GREEN, RUST, NAVY)[n]); motion(c, n, 960, 420, 1, popin(key, 'number' if n < 9 else None, lead=.35), popin(key, word)); gavel(c, 1480, 800, .9, since(key, 'number') + .25); tag(c, 'A PROPER MEETING', 960, 400, 130, CREAM, NAVY, -.01, popin(key, 'like', lead=.2)) if n == 1 and since(key, 'number') < -.35 else None
    f.__name__ = f's_m{n}'; return f
def s_crush(c, t, u, d):
    sheet(c, TEAL); [strip(c, 960, 620, 960 + 1500 * cos(a), 620 + 1500 * sin(a), 24, shade(TEAL, -.13), 240, sh=0, edge=0) for a in [2 * pi * i / 12 + t * .12 for i in range(12)]]; b = since('one2', 'really') + .1; man(c, 'crush', 960, 1290, 1080, hat=WHITE, mouth='smile' if b < 0 else 'grin', armL=(30, 60), armR=(30, 60), look=(.3 * sin(t * 1.4), 0)); k = popin('one2', 'crush'); tag(c, 'MR CRUSH', 960, 800, 140, CREAM, RED2, -.02, k); tag(c, '(REALLY)', 1430, 330, 88, LEMON, NAVY, .10, popin('one2', 'really'))
def s_katy(c, t, u, d):
    sheet(c, rgb('D9C08C'), 'grid'); texas(c, 760, 560, 72); q = ease(ramp(t, .3, 2.6)); P = [tx(a, b, 760, 560, 72) for a, b in ((-95.6, 36.6), (-96.54, 33.76), (-96.8, 32.78), (-97.15, 31.55), (-95.37, 29.76))]; m = q * (len(P) - 1); Q = [P[0]] + [(lerp(P[i][0], P[i + 1][0], clamp(m - i)), lerp(P[i][1], P[i + 1][1], clamp(m - i))) for i in range(4) if m > i]; line(c, Q, 16, RED); line(c, Q, 6, CREAM, dash=[14, 16]); [disc(c, *P[i], 17, NAVY, 10, sh=.4) for i in range(5) if m >= i]; loco(c, *Q[-1], .22, 'g', t * 8, t, tender=True, smoke=.4, v=.6, left=False, num=False); tag(c, 'MISSOURI, KANSAS & TEXAS RAILWAY', 960, 110, 60, CREAM, NAVY, 0, popin('one2', 'missouri', lead=.2)); tag(c, 'THE KATY', 1500, 420, 130, RED, CREAM, -.05, popin('one2', 'katy', lead=.2)); [box(c, 1430 + 26 * i, 700 + 14 * i, 250, 120, (CREAM, LEMON, ROSE)[i], .1 * i - .1, sh=.8) or ink(c, 'TICKET', 1430 + 26 * i, 716 + 14 * i, 50, NAVY) for i in range(3)]
def s_quarter(c, t, u, d):
    sheet(c, rgb('C9B99A')); slab(c, -60, 800, W + 60, H + 60, EARTH, sh=1, sd=1); a = since('one3', 'quarter') - .1; b = since('one3', 'gone')
    for i in range(4):
        x = 310 + 415 * i; fall = ease(b / .5) if i == 2 else 0; rail(c, 800, x - 190, x + 190); c.save(); c.translate(x, 800); c.rotate(.62 * fall); c.translate(0, 26 * fall); loco(c, 0, 0, .62, 'g', 0, t, smoke=0 if i == 2 and fall > .3 else .35, tender=False, num=False, plain=((TEAL, MUST), (PLUM, MUST), (IRON, RUST), (BLUE, CREAM))[i]); c.restore()
    tag(c, '1 IN 4', 960, 230, 190, CREAM, RED2, -.03, popin('one3', 'quarter')); tag(c, 'BANKRUPT', 1190, 520, 80, RED, CREAM, -.10, popin('one3', 'gone', lead=-.1))
def s_old(c, t, u, d):
    sky(c, 'day', t); ridge(c, 560, GRASS2, 14, 900, 1, sd=2); rail(c, 700); rail(c, 860); a = ease(ramp(t, 1.4, 2.6)); [loco(c, x, 700, .60, k, 0, t, smoke=0, tender=False, num=False, plain=(rgb('7B6A5C'), rgb('8E7E6C'))) for k, x in (('g', 330), ('r', 660), ('g', 990))]; loco(c, lerp(2500, 1330, a), 860, 1.35, 'g', -a * 9, t, left=True, smoke=.8, v=.2, tender=True, num=False, plain=(NAVY, MUST)); tag(c, 'TO SPARE', 640, 300, 110, CREAM, NAVY, -.04, popin('one3', 'spare')); tag(c, 'NEW', 1420, 250, 120, LEMON, RED2, .05, popin('one3', 'bigger'))
def s_ohio(c, t, u, d):
    valley(c, t, 'day', 760, .8, jump=.7); a = since('one4', 'crashed') ; q = ease((a + 1.0) / 1.0); [loco(c, 960 - e * lerp(900, 215, q), 760, .55, 'g', q * 9 * e, t, left=e < 0, smoke=.7, v=.5, tender=True, num=False, rot=-e * .10 * ease(a / .3) if a > 0 else 0, plain=(BLUE, CREAM) if e > 0 else (PLUM, LEMON)) for e in (1, -1)]
    if a > 0: steam(c, 960, 640, 150 * out_cubic(a / .4), t); [shard(c, 960 + cos(q_) * 330 * out_cubic(a / .7), 600 + sin(q_) * 260 * out_cubic(a / .7) + 260 * a * a, .5, a * 4 + i, (BLUE, PLUM, IRON)[i % 3], i) for i, q_ in enumerate([-pi * (.1 + .8 * i / 9) for i in range(10)])] if a < 1.6 else None
    tag(c, 'OHIO', 330, 180, 130, CREAM, NAVY, -.04, popin('one4', 'ohio'))
def s_sum(c, t, u, d):
    sheet(c, rgb('2F4A41')); slab(c, 90, 90, 1830, 760, WOOD2, sh=1, sd=1); slab(c, 130, 130, 1790, 720, rgb('27392F'), sh=-.4, sd=2); man(c, 'crush', 1500, 1240, 1000, hat=WHITE, mouth='smile', armL=(118, 20), look=(-.8, -.2)); Z = [('2 TRAINS', 250), ('+ 1 CROWD', 400), ('= $ $ $', 600)]; [ink(c, s, 230, y, 120, CREAM if i < 2 else LEMON, 'l') for i, (s, y) in enumerate(Z) if t > .1 + .35 * i]; line(c, [(230, 450), (900, 450)], 8, CREAM)
def s_free(c, t, u, d):
    valley(c, t, 'day', 800, .3, front=True); a = popin('one5', 'crash', lead=.3); [strip(c, x, 860, x, 330, 22, WOOD3, sh=.7) for x in (600, 1320)]; tag(c, 'CRASH: FREE', 600, 340, 130, CREAM, GREEN2, -.03, a); tag(c, 'TRAIN: $2', 1320, 340, 130, CREAM, RED2, .03, popin('one5', 'pay')); man(c, 'crush', 960, 980, 620, hat=WHITE, mouth='smile', armL=(150, 10) if since('one5', 'pay') < 0 else (20, 40), armR=(20, 40) if since('one5', 'pay') < 0 else (150, 10))
def s_stopped(c, t, u, d):
    sky(c, 'day', t); ridge(c, 600, GRASS2, 14, 900, 1, sd=2); a = out_cubic(ramp(t, 0, 1.1)); slab(c, -60, 770, W + 60, 830, STEEL, sh=1, sd=3); loco(c, lerp(300, 1420, a), 790, .85, 'g', a * 14, t, cars=2, smoke=.6, v=.6 * (1 - a), plain=(IRON, MUST), num=False, ads=('', '')); slab(c, -60, 800, W + 60, H + 60, rgb('BFA67C'), sh=1.2, sd=4); [man(c, n, x, 960, 520, look=(.7, -.2), hat=h) for n, x, h in (('press', 330, SAND), ('lady', 620, None), ('man2', 900, BROWN))]; tag(c, 'THIS ONE STOPS', 960, 190, 110, CREAM, NAVY, -.02, popin('one5', 'stopped', lead=.3))
def s_two2(c, t, u, d):
    sheet(c, rgb('D9C08C'), 'grid'); texas(c, 860, 530, 74); X, Y = tx(-97.09, 31.73, 860, 530, 74); g = random.Random(4)
    for i, (a, b) in enumerate([tx(a, b, 860, 530, 74) for a, b in ((-101.83, 35.2), (-101.85, 33.58), (-106.45, 31.77), (-102.4, 31.85), (-100.44, 31.46), (-98.49, 29.42), (-97.4, 27.8), (-99.5, 27.55), (-94.8, 29.3), (-95.37, 29.76), (-94.05, 33.4), (-96.8, 32.78), (-98.5, 33.9), (-97.74, 30.27))]): k = ease((t - .05 * i) / .7); line(c, [(a, b), (lerp(a, X, k), lerp(b, Y, k))], 6, RED, 1, [18, 14]); disc(c, a, b, 13, NAVY, 9, sh=.4)
    disc(c, X, Y, 34, LEMON, 12, sh=.8); tag(c, '$2', 1610, 330, 210, CREAM, RED2, .05, popin('one6', 'dollars', lead=.35)); tag(c, 'THERE AND BACK', 1610, 540, 66, CREAM, NAVY, -.02, popin('one6', 'back'))
def s_v1(c, t, u, d): vote(c, t, 'one6', 11, bg=SAGE)
SHOTS_a = [(0, s_two), (A('open1', 'pointed') - .1, s_letgo), (A('open1', 'purpose') + .55, s_tickets), (S0('open2') - .06, s_watch), (A('open2', 'theyd') - .06, s_safe), (S0('open3') - .06, s_no), (A('open3', 'except') - .12, s_except), (S0('open4') - .06, s_title),
 (S0('one1') - .3, mcard(1, 'one1', 'wreck')), (S0('one2') - .06, s_crush), (A('one2', 'he') - .06, s_katy), (S0('one3') - .06, s_quarter), (A('one3', 'katy') - .3, s_old), (S0('one4') - .06, s_ohio), (A('one4', 'so') - .06, s_sum), (S0('one5') - .06, s_free), (A('one5', 'one') - .30, s_stopped), (S0('one6') - .06, s_two2), (A('one6', 'all') - .1, s_v1)]
SLIDES_a = {'s_tickets': (0, 1), 's_m1': (0, -1), 's_quarter': (1, 0), 's_ohio': (1, 0), 's_two2': (0, 1)}
