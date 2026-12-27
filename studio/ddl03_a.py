"""DL03, part a: the opening, four miles an hour, a hundred and twenty."""
from ddl03_base import *
def s_storm(c, t, u, d): sky(c, 'storm', t); shore(c, 800); sea(c, 800, t, 26, 3); bridge(c, 330, 1590, 620, t, tw=230, ph=.16 + t / 5, scale=1.15, tower=380); gust(c, t, 90, 700, 10, 1300)
def s_dial(c, t, u, d):
    sky(c, 'storm', t); gust(c, t, 80, 960, 9, 1300, .5); k = on('open1', 'torn', .5, lead=.1); v = 120 * out_back(ramp(t, .05, .6), 1.3) if k <= 0 else lerp(120, 42, out_back(ramp(since('open1', 'torn'), 0, .7), 1.4)); gauge(c, 960, 480, 330, v, shake=1, t=t)
    if t > .3: label(c, 'BUILT FOR', 390, 330, 84, LEMON, NAVY, -.05); label(c, '120', 390, 500, 150, CREAM, NAVY, -.03)
    if k > .4: label(c, 'TORN APART BY', 1580, 330, 76, CORAL, CREAM, .04); label(c, '42', 1580, 500, 150, CREAM, RED, .03)
def umbrella(c, x, y, s, k, rot=0):
    """k: how far it has turned inside out."""
    with At(c, x, y, s, rot):
        strip(c, 0, -10, 0, 330, 14, WOOD2, sh=.6); f = lerp(1, -1, k); n = 6
        P = [(-300 * cos(a) * (1 - .15 * k), -170 * f * sin(a) - 40 * (1 - f)) for a in [pi * i / 12 for i in range(13)]]; Q = [(lerp(300, -300, i / n) * (1 - .15 * k), (0 if k < .5 else -40 * (1 - f)) + (34 * f if i % 2 else 0)) for i in range(n + 1)]
        cut(c, P + Q, CORAL, sh=1.2, sd=2); [line(c, [(0, -165 * f - 40 * (1 - f)), (lerp(-300, 300, i / n) * (1 - .15 * k), -40 * (1 - f))], 5, shade(CORAL, .25)) for i in range(1, n)]
def s_umb(c, t, u, d):
    sky(c, 'fog', t); grounds(c, 860); k = clamp(since('open2', 'inside') / .22 + .3); gust(c, t, 100, 800, 8, 1100, .9); leaves(c, t); hl, hr = who(c, 'coat', 860, 1010, 660, armR=(104, 34), lean=.05 + .03 * sin(t * 9), mouth='gasp' if k > .5 else 'flat', look=(.7, -.6), hat='bowler' if k < .5 else None); umbrella(c, hr[0] + 10, hr[1] - 190, .85, ease(k), .16 + .05 * sin(t * 11))
    if k > .5: q = since('open2', 'inside'); box(c, 1000 + 900 * q, 220 - 60 * q, 160, 90, rgb('6B5A4A'), q * 6)
def s_fifty(c, t, u, d): sky(c, 'storm', t); shore(c, 800); sea(c, 800, t, 30, 3); bridge(c, 330, 1590, 620, t, amp=36, scale=1.1, tower=370, hz=.5); gust(c, t, 80, 760, 12, 1700); leaves(c, t, 10, 1300); (gauge(c, 960, 250, 170, lerp(20, 52, on('open3', 'more', .9)), shake=1.5, t=t, k=popin('open3', 'that')) if since('open3', 'that') > -.08 else None)
def card(c, x, y, s, v, fine, t, rot=0, k=1.0):
    with At(c, x, y, s * min(1.06, k), rot):
        slab(c, -400, -330, 400, 330, CREAM, sh=1.5, sd=2); c.save(); c.rectangle(-364, -294, 728, 440); c.clip(); c.translate(-960 * .42, -540 * .42 - 74 + 20); c.scale(.42, .42); sky(c, 'fog' if fine else 'storm', 0); sea(c, 800, t, 14); bridge(c, 330, 1590, 620, 0, scale=1.5, tower=370, gone=0 if fine else .74, wire=True); c.restore(); ink(c, v, 0, 282, 130, PINE if fine else RED)
def s_sum(c, t, u, d): sheet(c, ROSE, 'dots'); strip(c, -40, 150, W + 40, 130, 9, WOOD2, sh=.5); card(c, 530, 500, .98, '50', True, t, -.03, popin('open4', 'fifty')); card(c, 1390, 500, .98, '42', False, t, .03, popin('open4', '42')); [box(c, a, b, 26, 90, WOOD, .04, sh=.6) for a, b, w in ((530, 158, 'fifty'), (1390, 150, '42')) if since('open4', w) > .1]
def s_kit(c, t, u, d):
    sheet(c, FOG2, 'dots'); desk(c, 780); f = lambda w: 1 - out_cubic((since('open5', dict(gauge='need').get(w, w)) + .12) / .3)
    gauge(c, 380, 470 - 700 * f('gauge'), 210, 18 + 6 * sin(t * 2)); strip(c, 380, 680 - 700 * f('gauge'), 380, 800 - 700 * f('gauge'), 60, IRON)
    if f('professor') < 1: who(c, 'prof', 960, 900 - 1000 * f('professor'), 760, armL=(20, 30), armR=(24, 30), mouth='smile', legless=False)
    if f('strip') < 1: ribbon(c, 1230, 640 - 800 * f('strip'), 470, t, 12, 70, LEMON, v=3)
def s_getit(c, t, u, d): sheet(c, LEMON, 'dots'); ribbon(c, 700, 440, 900, t, 95, 120, CREAM, v=8); fist(c, 640, 470, 1.5, sleeve=CORAL, rot=.5); (label(c, 'GO AND GET ONE', 1180, 760, 92, NAVY, LEMON, -.02) if since('open5', 'go') > -.1 else None)
def s_title(c, t, u, d):
    sky(c, 'storm', t); sea(c, 830, t, 26, 3); bridge(c, 330, 1590, 700, t, tw=170, ph=.1 + t / 5, scale=1.1, tower=330); gust(c, t, 90, 700, 7, 1200, .5); k = out_back(ramp(t, .05, .4), 1.6)
    if k > .02:
        with At(c, 960, 380, k, -.02): letters(c, '42', -330, 90, 400, LEMON, 1.4); label(c, 'MILES AN HOUR', 330, -100, 120, CREAM, NAVY); label(c, 'AND ONE BRIDGE', 330, 60, 88, CORAL, CREAM)
# ---- four miles an hour ----
def s_candle(c, t, u, d):
    sheet(c, rgb('39405C'), 'dots'); light(c, 1100, 420, 560, LAMP, .55); desk(c, 830, WOOD2); b = .5 + .5 * ease(ramp(t, .8, 1.4)); w = b * (70 + 26 * sin(t * 9)); disc(c, 1100, 836, 150, STEEL, 20, ry=34); slab(c, 1046, 500, 1154, 830, CREAM, sh=1, sd=2); cut(c, [(1046, 500), (1046, 560), (1070, 600), (1082, 520)], WHITE, sh=.3); line(c, [(1100, 500), (1104, 466)], 7, INKY); cut(c, [(1074, 470), (1062, 420), (1100 + w * .5, 350), (1100 + w * 1.7, 270), (1130 + w * .6, 390), (1136, 450), (1106, 486)], CORAL, sh=0, sd=1, smooth=True); cut(c, [(1086, 468), (1084, 430), (1104 + w * .5, 370), (1118, 440), (1106, 480)], LAMP, sh=0, sd=2, smooth=True); gust(c, t, 330, 560, 3, 420, .55); chapter(c, t, 4, 'THE RIDE')
def s_bother(c, t, u, d): sky(c, 'sun', t); shore(c, 800); sea(c, 800, t); bridge(c, 330, 1590, 620, t, amp=30 * ease(ramp(t, 0, .8)), scale=1.1, tower=370); gust(c, t, 260, 560, 2, 420, .8)
def flags(c, x0, x1, y, t, n=16):
    P = [(lerp(x0, x1, i / n), y + 60 * (1 - (2 * i / n - 1) ** 2)) for i in range(n + 1)]; line(c, P, 4, BROWN); [cut(c, [(a[0] + 6, a[1]), (b[0] - 6, b[1]), ((a[0] + b[0]) / 2 + 9 * sin(t * 6 + i), (a[1] + b[1]) / 2 + 66)], (CORAL, LEMON, PINE, CREAM)[i % 4], sh=.5, sd=i) for i, (a, b) in enumerate(zip(P, P[1:]))]
def heads(c, y, r, n, t, seed=1, x0=-30, x1=1950):
    q = random.Random(seed)
    for i in range(n): k = list(WHO)[q.randrange(len(WHO))]; o = {a: b for a, b in WHO[k].items() if a not in ('coat', 'legs', 'shirt', 'tie', 'stripe', 'skin')}; x = lerp(x0, x1, (i + .5) / n); yy = y + q.uniform(-16, 16) + 6 * sin(t * 5 + i); cut(c, [(x - r * 1.5, yy + r * 4), (x - r * 1.3, yy + r * 1.4), (x + r * 1.3, yy + r * 1.4), (x + r * 1.5, yy + r * 4)], WHO[k]['coat'], sh=.6, sd=i); face(c, x, yy, r, WHO[k]['skin'], back=True, **o)
def s_open(c, t, u, d): sky(c, 'sun', t); sea(c, 560, t); r = Road(t, hor=430); r.draw(c); flags(c, -20, 1940, 120, t); k = clamp((t - 1.0) / .3); x, y, h, a = r.put(3.4); [strip(c, x + e * 40 * k, y - 120 + 40 * k, x + e * 520, y - 120, 26, CORAL, sh=.8) for e in (-1, 1)]; heads(c, 760, 74, 9, t); (label(c, 'JULY 1, 1940', 960, 300, 100, CREAM, NAVY, -.02) if t > .5 else None)
def s_slim(c, t, u, d): sky(c, 'sun', t); shore(c, 800); sea(c, 800, t); k = ease(ramp(since('one2', 'rippled'), -.1, .4)); bridge(c, 330, 1590, 620, t, amp=34 * k, nodes=6, scale=1.0, tower=380); [car(c, 420 + 260 * i + t * 60, 620 + 30 * k * sin(t * 2 + i), .24, q, t=t) for i, q in enumerate((RED, PINE, NAVY))]
def s_waves(c, t, u, d):
    sky(c, 'fog', t); sea(c, 560, t); r = Road(t, gal=300, hz=.4); r.draw(c); k = on('one2', 'two', .4)
    if k > 0: rule(c, 330, lerp(1100, 300, k), 960, 74, {}, 110); [ink(c, f'{i} FT', 330, 860 - 210 * i, 50, BROWN) for i in (1, 2, 3)] if k > .95 else None
def lemon(c, x, y, r, rot=0, half=True):
    with At(c, x, y, r / 60, rot):
        cut(c, [(-86, 0), (-58, -36), (-10, -54), (40, -44), (74, -8), (92, 4), (70, 20), (30, 48), (-24, 50), (-62, 26)], LEMON, sh=.8, sd=1, smooth=True)
        if half: disc(c, 0, 0, 42, WHITE, 14, sh=0, edge=0); [cut(c, [(5 * cos(a), 5 * sin(a)), (34 * cos(a - .32), 34 * sin(a - .32)), (34 * cos(a + .32), 34 * sin(a + .32))], rgb('FBE98A'), sh=0, edge=0, jit=.4) for a in [pi / 3 * i for i in range(6)]]
def s_lemons(c, t, u, d):
    sky(c, 'fog', t); sea(c, 700, t, 20); a = .055 * sin(t * 2.2); on_ = since('one3', 'lemons') > -.12
    with At(c, 960, 800 + 16 * cos(t * 2.2), 1, a):
        wall(c, -1200, 1200, 0, 150); slab(c, -1200, -24, 1200, 6, ROAD, sh=.6)
        for i, (n, x) in enumerate((('work', -560), ('work2', 0), ('work', 540))): hl, hr = who(c, n, x, -20, 640, armR=((78, 150) if on_ else (20, 10)), armL=(24, 20), mouth='frown' if not on_ else 'o', brow=-1, skin=mix(WHO[n]['skin'], rgb('A9C48A'), .42), blink=on_ and int(t * 3 + i) % 3 == 0, hatcol=(CORAL, TWEED, LEMON)[i]); (lemon(c, hr[0] - 56, hr[1] - 14, 32, .3) if on_ else None)
def s_road(c, t, u, d):
    sheet(c, PINE, 'dots'); [lemon(c, 260 + 340 * (i % 5), 250 + 330 * (i // 5) + 10 * sin(t * 3 + i), 92, .5 * i, i % 2 == 0) for i in range(10)]
    if since('one3', 'work') > -.1: label(c, 'AT WORK.', 960, 360, 130, CREAM, NAVY, -.03)
    if since('one3', 'road') > -.1: label(c, 'ON A ROAD.', 960, 590, 130, CORAL, CREAM, .02)
def s_name(c, t, u, d):
    sky(c, 'sun', t); sea(c, 860, t); w = lambda x: 640 + 70 * sin(x / 1920 * 3.4 * pi - t * 3.2); cut(c, [(x, w(x)) for x in range(-60, 2000, 40)] + [(x, w(x) + 74) for x in range(1980, -61, -40)], BR, sh=1.2, jit=0, sd=1); n = 'GALLOPING GERTIE'; X = 960 - width(n, 190) / 2 - 60
    for i, q in enumerate(n):
        v = width(q, 190); x = X + v / 2; a = math.atan2(w(x + 20) - w(x - 20), 40)
        if q != ' ' and t > .05 * i: letters(c, q, x, w(x) - 8 - 60 * abs(sin(t * 3.2 + i * .4)) * .5, 190, (CORAL, NAVY)[i > 9], 1, a)
        X += v + 8
def s_sink(c, t, u, d):
    sky(c, 'fog', t); sea(c, 560, t); r = Road(t, gal=620, hz=.34, lamx=.75); z = 3.2; c.save(); r.draw(c); x, y, h, a = r.put(z, .42); q = r.g(z) / z; c.restore()
    k = clamp((q + 60) / 150); yy = lerp(260, 0, ease(k)); c.save(); c.rectangle(0, 0, W, y + 6); c.clip(); carback(c, x, y + yy, h / 560, CORAL, a, face_=True); c.restore()
    cut(c, [(-60, 1140), (-60, 900), (300, 850), (1620, 850), (1980, 900), (1980, 1140)], NAVY, sh=1.5, sd=2); c.new_path(); c.arc(560, 1120, 230, pi, 2 * pi); c.set_source_rgb(*INKY); c.set_line_width(34); c.stroke()
def s_ill(c, t, u, d):
    sheet(c, rgb('C7D6B4'), 'dots'); s = 40 * sin(t * 2.4)
    with At(c, 960, 520 + s * .6, 1, .05 * sin(t * 2.4)): cut(c, [(-620, 460), (-580, -120), (-420, -380), (420, -380), (580, -120), (620, 460)], SLATE, sh=1.5, sd=1); cut(c, [(-520, -60), (-380, -320), (380, -320), (520, -60), (520, 210), (-520, 210)], FOG, sh=-.4, edge=0, sd=2); face(c, -220, 40, 150, mix(SKINS[0], rgb('8DB56A'), .6), hair='curls', haircol=rgb('8A4B24'), mouth='frown', brow=-1, look=(.2, .8)); face(c, 230, 30, 150, mix(SKINS[1], rgb('8DB56A'), .5), hair='short', hat='bowler', hatcol=BROWN, mouth='o', brow=-1.2, look=(-.2, 1), blink=int(t * 3) % 3 == 0); slab(c, -620, 210, 620, 470, SLATE, sh=.8, sd=3); disc(c, 480, 330, 34, STEEL, sh=.4)
def s_ride(c, t, u, d):
    sky(c, 'sun', t); sea(c, 860, t); w = lambda x: 660 + 95 * sin(x / 1920 * 3 * pi - t * 2.6); cut(c, [(x, w(x)) for x in range(-60, 2000, 40)] + [(x, w(x) + 90) for x in range(1980, -61, -40)], BR, sh=1.2, jit=0, sd=1)
    for i, (x, q, n) in enumerate(((420, RED, 'lady'), (980, LEMON, 'gent'), (1540, PINE, 'brown'))): a = math.atan2(w(x + 60) - w(x - 60), 120); car(c, x, w(x) + 6, .92, q, a, t, n); hy = w(x) - 270 - 70 * abs(sin(t * 2.6 + i)); box(c, x + 10, hy, 110, 20, BROWN, .3 * sin(t * 5 + i)); box(c, x + 10, hy - 28, 66, 44, BROWN, .3 * sin(t * 5 + i))
    label(c, 'AGAIN!', 1450, 260, 100, CORAL, CREAM, .05) if t > 1.1 else None
def s_toll(c, t, u, d):
    sky(c, 'sun', t); grounds(c, 860); booth(c, 560, 900, 1.35, t=t, mouth='smile', armR=(100, 30)); k = clamp((since('one6', 'cut') + .1) / .22)
    with At(c, 1250, 420, 1, .03 + .02 * sin(t * 2)): line(c, [(-10, -360), (0, -200)], 5, BROWN); cut(c, [(-270, -110), (0, -210), (270, -110), (270, 0), (-270, 0)], LEMON, sh=1.2, sd=1); disc(c, 0, -150, 18, BROWN, sh=0)
    with At(c, 1250 + 40 * k, 420 + 380 * k * k, 1, .03 + .7 * k): cut(c, [(-270, 0), (270, 0), (270, 200), (-270, 200)], LEMON, sh=1.2, sd=2); ink(c, 'TOLL', 0, 150, 150, RED)
    if k < 1 and t > .5: q = ease(ramp(since('one6', 'cut'), -.6, 0)); [strip(c, lerp(1900, 1420, q), 420 + e * 44 * (1 - k), lerp(2300, 1820, q), 420 - e * 120 * (1 - k * .8), 26, STEEL, sh=.8) for e in (-1, 1)]
def s_queue(c, t, u, d):
    sheet(c, rgb('C9B08A'), 'lines'); slab(c, 700, 130, 1740, 660, CREAM, sh=.9, sd=1); c.save(); c.rectangle(724, 154, 992, 482); c.clip(); c.translate(724, 60); c.scale(.55, .62); sky(c, 'sun', t); shore(c, 740); sea(c, 740, t); bridge(c, 330, 1590, 560, t, amp=44, scale=1.2, tower=350); c.restore(); q = since('one6', 'queue') > -.5
    if q: x0 = lerp(1000, 0, out_cubic(ramp(since('one6', 'queue'), -.5, .3))); c.save(); c.rectangle(724, 154, 992, 482); c.clip(); [car(c, 770 + 128 * i + x0, 632, .24, (RED, LEMON, PINE, CORAL, NAVY)[i % 5], t=0) for i in range(8)]; c.restore()
    desk(c, 800, WOOD2); who(c, 'boss', 380, 1120, 860, armL=(30, 110), armR=(30, 120), brow=-1, mouth='frown', look=(.8, -.2)); [sheetp(c, 1000 + 130 * i, 820, 200, 30, .03 * i, sh=.5, sd=i) for i in range(3)]
# ---- a hundred and twenty ----
def s_120(c, t, u, d): sky(c, 'sun', t); shore(c, 800); sea(c, 800, t); bridge(c, 330, 1590, 620, 0, scale=1.25, tower=370); chapter(c, t, 120, 'THE DRAWING'); (label(c, 'BUILT FOR 120', 960, 470, 90, CREAM, NAVY, -.02, pins=True) if since('two1', 'built') > -.1 else None)
def s_table(c, t, u, d): desk(c, -60, WOOD); [blueprint(c, x + 900 * (1 - out_cubic((t - a) / .4)) * q, 470, 780, 560, r).restore() for x, a, q, r in ((500, .1, -1, -.05), (1420, .5, 1, .04)) if t > a]; [ink(c, n, x, 540, 240, CHALK) for n, x, a in (('1', 500, .5), ('2', 1420, .9)) if t > a]; [strip(c, 900 + 60 * i, 840, 1100 + 60 * i, 780, 16, (LEMON, CORAL)[i], 8, sh=.8) for i in (0, 1)]
def s_truss(c, t, u, d):
    sheet(c, BLUEP, 'grid'); slab(c, 120, 250, 1800, 290, ROAD, sh=1, sd=1); trussel(c, 140, 1520, 290, 400, k=ease(ramp(t, 1.7, 3.2))); who(c, 'eld', 1690, 1000, 640, armL=(96, 10), look=(-1, -.2), mouth='smile'); k = popin('two2', 'twentyfive') if any(norm(w) == 'twentyfive' for w, _, _ in L['two2'].words) else popin('two2', 'twenty')
    if k > .02: line(c, [(84, 290), (84, 690)], 8, LEMON); [line(c, [(60, y), (108, y)], 8, LEMON) for y in (290, 690)]; label(c, '25 FEET', 300, 490, 88 * min(1.05, k), LEMON, NAVY)
def s_cost(c, t, u, d): sky(c, 'sun', t); shore(c, 800); sea(c, 800, t); bridge(c, 330, 1590, 600, 0, scale=1.25, tower=350, truss=True); tag(c, '$11,000,000', 980, 300, 130, rot=-.03, k=popin('two2', 'eleven'))
def s_outside(c, t, u, d):
    sheet(c, rgb('7D9A8B'), 'lines'); slab(c, -60, 880, W + 60, H + 60, WOOD2, sh=1, sd=1); hl, hr = who(c, 'boss', 500, 1010, 800, armR=(96, 8), look=(1, 0), mouth=talkm(t)); who(c, 'eld', 1440, 1010, 800, look=(-1, 0), mouth='frown', brow=-1, armL=(30, 100), armR=(30, 100)); disc(c, hr[0] + 60, hr[1] + 30, 80, rgb('8B6A3E'), 12, sh=1); ink(c, '$', hr[0] + 60, hr[1] + 66, 100, LEMON); (label(c, 'SOMEBODY FROM OUTSIDE', 960, 200, 90, CREAM, NAVY, -.02) if since('two3', 'hire') > -.1 else None)
def s_mois(c, t, u, d):
    sky(c, 'dusk', t, False); r = random.Random(4); [slab(c, 60 + 130 * i, 420 - r.uniform(0, 260), 170 + 130 * i, 900, mix(rgb('B0707E'), INDIGO, .2 + .1 * (i % 3)), sh=.6, sd=i) for i in range(15)]; slab(c, -60, 850, W + 60, H + 60, WOOD, sh=1, sd=2); blueprint(c, 1180, 560, 900, 560, -.10); k = ease(ramp(t, .5, 2.4)); P = [(-380 + 760 * q / 30, -170 + 280 * (1 - (q / 15 - 1) ** 2)) for q in range(int(30 * k) + 1)]; (line(c, P, 9, CHALK) if len(P) > 1 else None); line(c, [(-380, 130), (-380 + 760 * k, 130)], 9, CHALK); c.restore(); hl, hr = who(c, 'mois', 480, 1080, 900, armR=(88, 14), look=(1, .1), mouth='smile'); strip(c, hr[0], hr[1], hr[0] + 90, hr[1] + 30, 16, CORAL, 5, sh=.7)
def s_walls(c, t, u, d):
    sheet(c, BLUEP, 'grid'); slab(c, 120, 250, 1800, 290, ROAD, sh=1, sd=1); k = out_cubic((since('two3', 'out') + .05) / .7); g = out_back(ramp(since('two3', 'in'), -.1, .45), 1.3)
    if k < 1: 
        with At(c, 0, 1000 * k, 1, .1 * k): trussel(c, 140, 1780, 290, 400)
    if g > 0: X = lerp(-1900, 0, g); wall(c, 140 + X, 1780 + X, 290, 128)
    if since('two3', 'eight') > -.08: line(c, [(84, 290), (84, 418)], 8, LEMON); [line(c, [(60, y), (108, y)], 8, LEMON) for y in (290, 418)]; label(c, '8 FEET', 320, 530, 88 * min(1.05, popin('two3', 'eight')), LEMON, NAVY)
    tag(c, '$6,400,000', 1060, 690, 130, CORAL, CREAM, -.03, popin('two3', '64'))
def s_thin(c, t, u, d): sky(c, 'dusk', t); shore(c, 820, mix(PINE, ROSE, .25)); sea(c, 820, t, 9, .5, (rgb('A8788A'), rgb('86667F'), rgb('66536F'))); disc(c, 1250, 380, 95, rgb('FFE3B0'), 26, sh=.3); bridge(c, 250, 1670, 600, 0, col=rgb('8C6B80'), scale=.7, deep=11, tower=400, foot=210)
def s_ruler(c, t, u, d):
    sheet(c, rgb('EAC8A0'), 'dots'); k = out_cubic(ramp(t, 0, .4)); fist(c, 260, 560, 1.7, sleeve=NAVY, rot=1.5)
    with At(c, lerp(-1500, 0, k), 0): slab(c, 300, 500, 1800, 521, LEMON, sh=1.1, jit=.3, sd=1); [line(c, [(300 + 125 * i, 500), (300 + 125 * i, 511)], 4, BROWN) for i in range(13)]
    if since('two4', 'foot') > -.1: line(c, [(300, 400), (1800, 400)], 7, NAVY); [line(c, [(x, 376), (x, 424)], 7, NAVY) for x in (300, 1800)]; label(c, '1 FOOT', 1050, 400, 84, CREAM, NAVY)
    if since('two4', 'sixth') > -.1: label(c, '1/6 INCH', 1500, 700, 100 * min(1.05, popin('two4', 'sixth')), CORAL, CREAM, .02); line(c, [(1500, 625), (1500, 535)], 8, CORAL)
def s_sails(c, t, u, d):
    sky(c, 'fog', t); sea(c, 830, t, 18); k = ease(ramp(since('two5', 'walls'), .1, 1.1)); gust(c, t, 200, 760, 5, 800, .9)
    slab(c, 380, 610, 1540, 640, ROAD2, sh=1, sd=1); 
    for x in (500, 1360): h = lerp(110, 420, k); b = 170 * k * (1 + .06 * sin(t * 8)); strip(c, x, 700, x, 700 - h - 30 - 60 * k, 20, WOOD2, sh=.6); cut(c, [(x, 680)] + [(x + 10 + b * sin(pi * i / 10), 680 - h * i / 10) for i in range(11)] + [(x - 16, 680 - h), (x - 16, 680)], mix(BR, CREAM, k * .7), sh=1.1, sd=2, jit=.5)
def s_unsound(c, t, u, d):
    sheet(c, rgb('B9C4AE'), 'lines'); desk(c, 840); [who(c, n, x, 1090, 820, armR=a, look=(.2, .6), mouth='frown', brow=-1) for n, x, a in (('eld', 330, (60, 40)), ('boss', 1600, (14, 0)))]; sheetp(c, 960, 470, 900, 560, -.02, sd=2, lines=3); label(c, 'FUNDAMENTALLY', 960, 480, 118, CREAM, RED, -.02, sh=0); label(c, 'UNSOUND', 960, 640, 150, CREAM, RED, -.02, sh=0)
def s_built(c, t, u, d): sky(c, 'sun', t); shore(c, 800); sea(c, 800, t); k = 1 - out_cubic(ramp(t, 0, .32)); c.save(); c.translate(0, -900 * k); bridge(c, 330, 1590, 620, 0, scale=1.2, tower=370); c.restore()
def s_sums(c, t, u, d):
    sheet(c, rgb('D8C9A8'), 'grid'); r = random.Random(6); 
    for i in range(9): k = out_cubic((t - .16 * i) / .3); (sheetp(c, 380 + 580 * (i % 3) + r.uniform(-50, 50), lerp(-500, 250 + 270 * (i // 3) + r.uniform(-30, 30), k), 500, 330, r.uniform(-.14, .14), (CREAM, WHITE, rgb('F3E3B8'))[i % 3], sd=i), [ink(c, f'{r.randrange(12, 99)} × {r.randrange(101, 999)}', 380 + 580 * (i % 3), lerp(-500, 220 + 270 * (i // 3) + 66 * j, k), 60, NAVY) for j in range(2)]) if k > 0 else None
def s_board(c, t, u, d):
    sheet(c, rgb('6E8791'), 'lines'); [who(c, 'boss', x, 1130, 800, coat=q, tie=v, hair=h, haircol=g, glasses=i != 1, tash=i == 2, look=(0, .7), armR=(40, 90), armL=(40, 90), skin=SKINS[(0, 4, 1)[i]]) for i, (x, q, v, h, g) in enumerate(((430, NAVY, LEMON, 'rim', rgb('B9B2A6')), (960, TWEED, RED, 'curls', rgb('8E8A84')), (1490, IRON, PINE, 'side', BROWN)))]; desk(c, 800); [sheetp(c, x, 810, 260, 40, 0, sh=.6) for x in (430, 960, 1490)]
def s_quote(c, t, u, d):
    sheet(c, rgb('E9DDBF'), 'lines'); sheetp(c, 960, 480, 1300, 720, .01, WHITE, 1.5); ink(c, 'THE NARROWS BRIDGE WAS', 960, 250, 92, NAVY) if since('brd1', 'narrows') > -.1 else ink(c, 'REPORT', 960, 250, 110, NAVY); line(c, [(420, 290), (1500, 290)], 6, NAVY)
    for i, (w, s, q) in enumerate((('designed', 'WELL DESIGNED', PINE), ('built', 'WELL BUILT', PINE), ('static', 'ALL STATIC FORCES', RED))):
        if since('brd1', w) > -.1: ink(c, s, 960, 430 + 145 * i, 120, q)
def s_static(c, t, u, d):
    sky(c, 'fog', t); sea(c, 830, t, 6, .2); wall(c, 160, 1760, 620, 110); slab(c, 140, 596, 1780, 624, ROAD, sh=.8)
    for i, (x, s) in enumerate(((430, '10 T'), (800, '20 T'), (1230, '50 T'))): k = out_cubic((t - .3 * i) / .25); (cut(c, [(x - 130 - 20 * i, lerp(-300, 598, k)), (x - 90 - 20 * i, lerp(-500, 598 - 190 - 50 * i, k)), (x + 90 + 20 * i, lerp(-500, 598 - 190 - 50 * i, k)), (x + 130 + 20 * i, lerp(-300, 598, k))], IRON, sh=1.1, sd=i), ink(c, s, x, lerp(-380, 560 - 14 * i, k), 80, CREAM)) if k > 0 else None
    who(c, 'gent', 1590, 598, 430, mouth='flat', blink=False)
def s_wind(c, t, u, d):
    k = ramp(since('two8', 'wind'), 0, 1.0); sky(c, 'storm', t); sea(c, 830, t, 30, 3); wall(c, 160, 1760, 620 + 20 * sin(t * 6), 110); slab(c, 140, 596 + 20 * sin(t * 6), 1780, 624 + 20 * sin(t * 6), ROAD, sh=.8); gust(c, t, 100, 820, 12, 1800, .95); leaves(c, t, 16, 1500); q = max(0, t - .1); box(c, 1500 + 700 * q, 260 - 90 * q, 170, 28, BROWN, q * 7); box(c, 1500 + 700 * q, 220 - 90 * q, 100, 70, BROWN, q * 7); who(c, 'gent', 1300, 598 + 20 * sin(t * 6), 430, hat=None, lean=.24, mouth='gasp', armL=(100, 20), armR=(110, 10))
SHOTS_a = [(0, s_storm), (A('open1', 'hundred') - .5, s_dial), (S0('open2') - .1, s_umb), (S0('open3') - .1, s_fifty), (S0('open4') - .1, s_sum), (S0('open5') - .1, s_kit), (A('open5', 'if') - .1, s_getit), (S1('open5') + .25, s_title),
 (S0('one1') - .4, s_candle), (A('one1', 'it') - .1, s_bother), (S0('one2') - .1, s_open), (A('one2', 'it', 2) - .1, s_slim), (A('one2', 'waves') - .1, s_waves), (S0('one3') - .1, s_lemons), (A('one3', 'at') - .1, s_road), (S0('one4') - .1, s_name), (S0('one5') - .1, s_sink), (A('one5', 'some') - .1, s_ill), (A('one5', 'some', 2) - .2, s_ride), (S0('one6') - .1, s_toll), (A('one6', 'imagine') - .1, s_queue),
 (S0('two1') - .4, s_120), (A('two1', 'and', 2) - .1, s_table), (S0('two2') - .1, s_truss), (A('two2', 'it') - .1, s_cost), (S0('two3') - .1, s_outside), (A('two3', 'so') - .1, s_mois), (A('two3', 'out') - .15, s_walls), (S0('two4') - .1, s_thin), (A('two4', 'if') - .1, s_ruler), (S0('two5') - .1, s_sails), (A('two5', 'they') - .1, s_unsound), (A('two5', 'plan', 2) - .3, s_built), (S0('two6') - .1, s_sums), (A('two6', 'afterwards') - .1, s_board), (S0('brd1') - .1, s_quote), (S0('two8') - .1, s_static), (A('two8', 'the') - .1, s_wind)]
SLIDES_a = dict(s_candle=(-1, 0), s_120=(-1, 0), s_table=(0, 1), s_ill=(1, 0), s_road=(0, -1), s_sums=(1, 0))
