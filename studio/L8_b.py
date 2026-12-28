"""Long 8, shots of April and May: the clock in him breaks, two people trade night for day, a knock on the floor, and something that is alive."""
from L8_a import *
from assets import car

def hlie8(c, x, y, s, t=0.0, quilt='2F6FD0', up=0.0, q2='FFF1DC', **face):
    """Him in bed, head on the pillow. up: how far he has come up."""
    br = 1 + .02 * math.sin(t * 1.8); face.setdefault('halo', False)
    with At(c, x, y, s):
        rr(c, -1.6, -.95, 2.6, 1.0, .40); fs(c, 'FFFFFF', .10); head(c, .15 + up * .3, -1.0 - up, 1.0, **face); sv(c, f'M.7 .05 C.8 {-1.5 * br:.3f} 2.0 {-1.75 * br:.3f} 3.4 {-1.35 * br:.3f} C5.4 {-1.0 * br:.3f} 7.2 -1.25 8.0 -1.0 C8.3 -.8 8.3 -.2 8.2 .05 Z'); fs(c, quilt, .11)
        for i in range(4): rr(c, 2.0 + i * 1.5, -.98 + .06 * (i % 2), .55, .55, .10); fl8(c, q2, .9)
def zzz8(c, x, y, t, s=1.0, n=3, col=PAPER):
    for i in range(n): v = (t * .45 + i / n) % 1; text(c, 'Z', x + 60 * s * v + 14 * math.sin(v * 7), y - 190 * s * v, (30 + 44 * v) * s, mix(col, INK, .0), stroke=5) if v < .92 else None
def card2(c, t, u, d): card8(c, t, u, d, lambda c: plain8(c, 'dusk8', 640, t, turn=turn8(t)), 'try', 'APRIL')
def b_stars(c, t, u, d):
    tr = ease(u / 1.6); plain8(c, 'night8', 760, t, turn=t * .05 + u * u * .16, trails=tr, piv=(960, 120))
    with light_('night8', .62): hut_out(c, 960, 900, 330, 'him', t, win=1); hero(c, 960 + 4, 900 - 330 * .955, 130, pack=False, mood='calm', look=(0, -1), feet=((-.07, 0), (.07, 0)))
def b_clock(c, t, u, d):
    """Not that one."""
    v = at_(t, A('n2b', 16) + .25, .55); cx = lerp(1094, 1700, v); m = t * 1.0
    with Look(c, cx, lerp(330, 420, v), lerp(3.2, 1.62, v)): himroom(c, t, 1, .40, out=False, showbed=False, clock_=420 + (t - S0('n2b')) * 1.2)
    if v < .5 and t > A('n2b', 16) - .05:      # the clock on the wall is fine
        with Look(c, cx, lerp(330, 420, v), lerp(3.2, 1.62, v)): k = pop(t, A('n2b', 16), .2); c.save(); c.translate(1150, 246); c.scale(k, k); disc(c, 0, 0, 22); fill_stroke(c, rgb('39C46D'), 6); line(c, [(-9, 1), (-2, 9), (11, -8)], 6, PAPER); c.restore()
    if v > .02:
        X = lerp(2500, 960, v); r = 190; bust(c, X, 330, r, t, hands=((-1.5, 2.5), (1.5, 2.5)), pack=False, mood='calm' if t < A('n2b', 20) else 'tired', look=(0, .9), blink=bl(t)); k = pop(t, A('n2b', 19) - .05, .3)
        if k > .02:
            y = 330 + r * 2.72; disc(c, X, y, 172 * k); fill_stroke(c, rgb('1C2246'), 14); w = t * 7; clock8(c, X, y, 146 * k, 420 + 40 * math.sin(t * 2.1) + (t - S0('n2b')) * 9); [line(c, [(X + s * 196, y - 30 * math.sin(w)), (X + s * 226, y - 44 * math.sin(w))], 9, SUN) for s in (-1, 1)]
MORN = [A('n2c', 6) - .1, A('n2c', 6) + .85, A('n2c', 6) + 1.75]      # the sun gives the hand a push
def b_slow(c, t, u, d):
    """A clock that is a little slow, and somebody who comes by every morning."""
    k = 0.0; lag = 0.0; t0 = S0('n2c') - .1; prev = t0
    for q in MORN:
        if t >= q: k = max(k, math.exp(-((t - q - .18) / .22) ** 2)); prev = q + .18
    lag = (t - prev) * (.30 if t < A('n2c', 13) else .42) if t > prev else 0; lag = min(1.5, lag); out = t > A('n2c', 13) - .1; day = k
    sky8(c, 'night8', 760, t, turn=turn8(t)); screen(c, 960, 640, 2600, 'FFB45E', .95 * day, .5); glow(c, 960, 440, 900, rgb('FFE9B0'), .5 * day)
    disc(c, 960, 430, 300); fill_stroke(c, rgb('1C2246'), 18); disc(c, 960, 430, 262); fill_stroke(c, rgb('FFF6E4'), 12)
    for i in range(12): a = i * math.pi / 6; line(c, [(960 + 226 * math.sin(a), 430 - 226 * math.cos(a)), (960 + 196 * math.sin(a), 430 - 196 * math.cos(a))], 15 if i % 3 == 0 else 9, INK)
    a7 = 7 * math.pi / 6; poly(c, [(960 + 262 * math.sin(a7), 430 - 262 * math.cos(a7)), (960 + 320 * math.sin(a7 - .07), 430 - 320 * math.cos(a7 - .07)), (960 + 320 * math.sin(a7 + .07), 430 - 320 * math.cos(a7 + .07))]); fill_stroke(c, EMBER, 8); a = a7 - lag; line(c, [(960, 430), (960 + 170 * math.sin(a), 430 - 170 * math.cos(a))], 30, INK); disc(c, 960, 430, 22); fillc(c, EMBER)
    if lag > .06:      # how late it is
        c.new_path(); c.arc(960, 430, 206, a - math.pi / 2, a7 - math.pi / 2); c.set_line_width(20); c.set_source_rgba(*rgb('4F8FE0'), .75); c.stroke()
    for q in MORN:
        v = (t - q) / .55
        if 0 <= v <= 1:
            p = math.sin(math.pi * v); x, y = lerp(-140, 560, p), lerp(900, 640, p); sun8(c, x, y, 92); h = (960 + 176 * math.sin(a) - 20, 430 - 176 * math.cos(a) + 10) if p > .6 else (x + 150, y - 40); line(c, [(x + 70, y - 20), h], 40, INK); line(c, [(x + 70, y - 20), h], 24, rgb('FFE9A0')); disc(c, *h, 30); fill_stroke(c, PAPER, 9)
    if out: kk = pop(t, A('n2c', 13)); label8(c, 'NEXT MORNING: SEPTEMBER', 960, 820, 56, kk, rgb('B9C6F2'))
WAKE = [(A('n2c', 23) - .05, 420), (A('n2c', 26) - .05, 540), (A('n2c', 29) - .05, 720)]
def b_late(c, t, u, d):
    i = max([j for j, (q, _) in enumerate(WAKE) if t >= q] or [0]); q, mi = WAKE[i]; before = t < WAKE[0][0]; v = clamp((t - q) / .22); up = 0 if before else .75 * out_back(v, 1.8) * (1 - .22 * i); md = 'asleep_' if before else ('happy', 'tired', 'woozy')[i]
    with Look(c, 660, 520, 1.42 + .05 * i): himroom(c, t, 1 if not before else 0, .46 if not before else .72, clock_=mi if not before else 418, sleeper=lambda c: hlie8(c, 0, 0, 56, t, up=up, mood='calm' if before else md, blink=1 if before else 0, look=(.6, 0)))
    k = pop(t, q, .2) if not before else 0; label8(c, ('7:00', '9:00', 'NOON')[i], 1270, 236, 92, k, SUN)
def bowl8(c, x, y, s, t=0.0):
    with At(c, x, y, s): oval(c, 0, -.40, .56, .13); fs(c, 'FFF6E4', .05); [(oval(c, dx, -.41 + dy, .09, .05), fs(c, 'E9B77F', .025)) for dx, dy in ((-.3, 0), (-.1, .03), (.12, -.02), (.32, .02), (.0, -.05))]; sv(c, 'M-.56 -.40 C-.52 -.02 -.28 .04 0 .04 C.28 .04 .52 -.02 .56 -.40 C.40 -.24 -.40 -.24 -.56 -.40 Z'); fs(c, '4FA6E0', .05); ln(c, [(-.50, -.22), (.50, -.22)], .03, 'FFFFFF', .7)
def b_break(c, t, u, d):
    with Look(c, 1000, 440, 1.75): himroom(c, t, 1, .44, out=False, showbed=False, mic=False, clock_=0)
    sp = .5 + .5 * math.sin(t * 5.2); X, Y, r = 700, 450, 185; bust(c, X, Y, r, t, hands=((-1.1, 3.1), (lerp(.95, .30, sp), lerp(2.35, .95, sp))), bends=(1, 1), pack=False, mood='smug' if t > A('n2c', 38) else 'calm', look=(.5, .3), blink=bl(t)); c.rectangle(-20, 890, W + 40, 260); fill_stroke(c, rgb('D99A5B'), 14); bowl8(c, X + 200, 930, 230, t); k = pop(t, A('n2c', 36) - .05); label8(c, '12:00 AM', 1480, 240, 92, k, SUN)
def page1(c, t):
    q1, q2, q3 = (pop(t, A('j5', i) - .05, .22) for i in (2, 9, 15)); text(c, 'PAGE 1', -.49, -.36, .15, rgb('E8506A'), font='Patrick Hand', bold=True)
    if q1 > .02: clock8(c, -.70, .06, .17 * q1, 420); line(c, [(-.42, .20), (-.42, -.06), (-.24, -.06)], .022, rgb('3A4A86')); line(c, [(-.36, -.12), (-.42, -.06), (-.36, 0)], .02, rgb('3A4A86')); text(c, 'UP!', -.26, .20, .15 * q1, rgb('3A4A86'), font='Patrick Hand', bold=True)
    if q2 > .02: text(c, 'EVERY DAY', -.49, .42, .13 * q2, rgb('3A4A86'), font='Patrick Hand', bold=True)
    if q3 > .02: glow(c, .49, .02, .55 * q3, rgb('FFD25A'), .9); lamp8(c, .49, -.02, .0036 * q3, 1); [line(c, [(.49 + .34 * math.cos(a), .10 + .34 * math.sin(a)), (.49 + .43 * math.cos(a), .10 + .43 * math.sin(a))], .02, rgb('FF8A3C')) for a in [math.pi * (.12 + .19 * i) for i in range(5)]]; text(c, 'LIGHT!', .49, -.36, .15 * q3, rgb('E8506A'), font='Patrick Hand', bold=True)
def b_page(c, t, u, d):
    with Look(c, 1040, 470, 1.5): juneroom(c, t, out=False, showbed=False, mic=False, clock_=-1, cal=None)
    tk = talk('j5', t); X, Y, r = 420, 400, 168; pt = A('j5', 9) < t < A('j5', 13); hx = (2.55 + .12 * math.sin(t * 9), 1.7) if t > A('j5', 2) else (1.7, 2.6); jbust8(c, X, Y, r, t, hands=((-1.0, 3.0), hx), bends=(1, 1), mood='smug' if t < A('j5', 2) else 'calm', talk=tk, look=(.8, .4) if t < A('j5', 2) else (.2, 0), blink=bl(t)); c.rectangle(-20, 870, W + 40, 300); fill_stroke(c, rgb('E9A978'), 14)
    notebook8(c, 1290, 560 + 6 * math.sin(t * 1.5), 520, .03, 1, t, page=lambda c: page1(c, t)); sleeve8 = None; jarm8(c, (X + r * .86, Y + r * 1.78), (X + hx[0] * r, Y + hx[1] * r), r, 1)
def b_lamp(c, t, u, d):
    on = 1.0 if t >= A('n2d', 3) + .05 else 0.0; tk = math.exp(-((t - A('n2d', 2) - .2) / .16) ** 2); v = clamp((t - A('n2d', 3) - .05) / .25); up = .85 * out_back(v, 1.9) if on else 0
    with Look(c, 700, 500, 1.30): himroom(c, t, on, .40 if on else .76, clock_=419.2 if t < S0('n2d') + .1 else 420, talk=tk, sleeper=lambda c: hlie8(c, 0, 0, 56, t, up=up, mood='happy' if t > A('n2d', 4) - .1 else 'shock' if on else 'calm', blink=0 if on else 1, look=(.8, 0)))
    if tk > .1: waves8(c, 1330, 640, t, tk)
    if on and v < 1: glow(c, 1500, 210, 1100, (1, .95, .75), .8 * (1 - v))
def b_awake(c, t, u, d):
    i = int(clamp((u - .9) / .8, 0, 3.99)) if u > .9 else 0; sx = lerp(300, 1500, (t * .22) % 1); mood = ('flat', 'cross', 'scared', 'flat')[i]
    with Look(c, 640, 540, lin(u, d, 1.42, 1.50)): juneroom(c, t, view=lambda c: jview(c, t, 'nday8', bear=None, sx=sx), curtain=0.0, sunx=lerp(-500, -300, (t * .22) % 1), clock_=180, sleeper=lambda c: jlie8(c, 0, 0, 56, t, mood=mood if i != 1 else 'cross', look=(0, 0), phones=0, up=.05 + .05 * math.sin(t * 30) * (i == 2), arms=None))
    if i == 1:      # the pillow goes over her head
        with Look(c, 640, 540, lin(u, d, 1.42, 1.50)): c.save(); c.translate(124, 700); c.rotate(-.1 + .05 * math.sin(t * 20)); rr(c, -78, -44, 156, 80, 34); fs(c, 'FFFFFF', 9); c.restore()
    label8(c, '3:00 AM', 1290, 196, 82, pop(t, S0('n2e') + .9), SUN)
def orb8(c, x, y, r, kind, t):
    if kind == 'day': sun8(c, x, y, r); [line(c, [(x + r * 1.25 * math.cos(a), y + r * 1.25 * math.sin(a)), (x + r * 1.6 * math.cos(a), y + r * 1.6 * math.sin(a))], r * .13, SUN) for a in [t * 1.2 + i * math.pi / 4 for i in range(8)]]
    else: glow(c, x, y, r * 2.0, rgb('4A5AC8'), .55); disc(c, x, y, r); fill_stroke(c, rgb('0B1034'), r * .09, rgb('8FA2FF')); R = random.Random(4); [(disc(c, x + r * .72 * q * math.cos(a), y + r * .72 * q * math.sin(a), r * .045), fillc(c, (1, 1, 1), .5 + .5 * math.sin(t * 4 + i))) for i, (q, a) in enumerate([(R.random() ** .5, R.uniform(0, 6.28)) for _ in range(14)])]
def b_trade(c, t, u, d):
    k1, k2 = pop(t, A('n2e', 12) - .1, .3), pop(t, A('n2e', 17) - .1, .3); v = at_(t, A('n2e', 22) - .05, 1.15); lamp = v
    def top(c): himroom(c, t, 0 if v < .5 else 1, lerp(.76, .42, v), him=HB(800), mic=False, bed=BEDL, front=lambda c: hero(c, 800, FL8 + 10, HS, pack=False, mood='sad' if v < .6 else 'happy', look=(.6, 0), hands=((-.17, .17), (.24, -.02))))
    def bot(c): juneroom(c, t, mic=False, curtain=ease((v - .5) * 2), leak=ease((v - .5) * 2) * .7, dark=.50 * ease((v - .5) * 2), tint=(.10, .10, .36), front=lambda c: june8(c, 800, FL8 + 10, HS, t, mood='sad' if v < .6 else 'happy', look=(.6, 0), hands=((-.17, .17), (.24, -.02))))
    twin8(c, t, top, bot, .5, band=30); s = .06 * math.sin(math.pi * v)
    if k1 > .02: orb8(c, 960 + 70 * math.sin(math.pi * v), lerp(790, 290, v), 84 * k1, 'day', t)
    if k2 > .02: orb8(c, 960 - 70 * math.sin(math.pi * v), lerp(290, 790, v), 84 * k2, 'night', t)
    label8(c, 'TOO MUCH DAY', 1520, 860, 50, k1 * (1 - v), INK, SUN); label8(c, 'TOO MUCH NIGHT', 1520, 180, 50, k2 * (1 - v), PAPER)
def b_give(c, t, u, d):
    """Her yellow comes out of the radio."""
    k = at_(t, S0('j6') - .3, .9); tk = talk('j6', t); key = pop(t, A('j6', 3)); sw = .5 + .5 * math.sin(t * 2.4)
    with Look(c, 940, 500, lin(u, d, 1.30, 1.40)): himroom(c, t, .0, .70 - .42 * k, talk=tk, radio_on=1, him=HB(700), mic=False, clock_=424, mid=lambda c: hero(c, 700, FL8 + 8, HS, pack=False, mood='happy' if k > .4 else 'tired', look=(1, -.1), hands=((-.17, .17), (.17, .16)))); c.save(); c.set_operator(cairo.OPERATOR_SCREEN); [(c.new_path(), c.move_to(1130, 560), c.line_to(1130 + 1500 * math.cos(a - .10), 560 + 1500 * math.sin(a - .10)), c.line_to(1130 + 1500 * math.cos(a + .10), 560 + 1500 * math.sin(a + .10)), c.close_path(), c.set_source_rgba(1, .80, .32, .17 * k), c.fill()) for a in [t * .12 + i * 2 * math.pi / 11 for i in range(11)]]; glow(c, 1130, 560, 900, rgb('FFC84A'), .60 * k); c.restore()
def b_bear(c, t, u, d):
    with Cam(c, lin(u, d, 1.0, 1.05), 960, 600):
        plain8(c, 'nday8', 560, t, (420, 3.3, 92), kind='n')
        with light_('nday8'):
            hut_out(c, 1450, 760, 560, 'june', t, win=0, snow_=0, inwin=lambda c: (c.set_source_rgb(*rgb('FFE39A')), c.paint(), jhead8(c, .1, .25, .72, mood='happy', look=(-1, .5), talk=talk('j6', t), blink=bl(t)))); bear8(c, 620, 940, 640, t, 'tan', shades=1, look=(0, 0)); disc(c, 990, 950, 0.01); rr(c, 960, 880, 66, 92, 14); fs(c, 'FF8A3C', 9); text(c, 'SPF', 993, 934, 26, PAPER)
def b_curtain(c, t, u, d):
    """She covers the window, and his night comes out of her radio."""
    q = at_(t, A('n2g', 3) - .25, .55); k = at_(t, A('n2g', 8), 1.2); R = random.Random(11)
    with Look(c, 760, 500, lin(u, d, 1.24, 1.32)):
        juneroom(c, t, curtain=q, leak=q * .55, dark=.80 * q, tint=(.055, .06, .27), sunbeam=.95 * (1 - q), radio_on=1, talk=.6 * k * abs(math.sin(t * 9)), clock_=1350, holes=[hole(330, 640, 330, .55)], mid=(lambda c: june8(c, 560, FL8 + 6, HS, t, mood='flat', look=(-1, -.2), hands=((-.24, -.22), (-.10, -.26)))) if q < .55 else None, sleeper=(lambda c: jlie8(c, 0, 0, 56, t, mood='happy' if k > .6 else 'calm', look=(.6, -.6), phones=0)) if q >= .55 else None)
        if k > .02:
            for i in range(46): x, y = R.uniform(150, 1500), R.uniform(40, 520); a = max(0, math.sin(t * R.uniform(1, 2.4) + i)) * k * clamp((k * 1500 - abs(x - 1130)) / 300 + .2); star8(c, x, y, R.uniform(7, 17), (1, 1, .95)) if a > .45 else (disc(c, x, y, 3), fillc(c, (1, 1, 1), a))
def b_tell(c, t, u, d):
    k = pop(t, A('n2g', 17) + .1, .35)
    with Look(c, 560, 470, 1.55): himroom(c, t, 0, .64, out=False, radio_on=.5, showbed=False, holes=[hole(560, 420, 620, .34)])
    X, Y, r = 520, 560, 180; g = t * 4.4; bust(c, X, Y, r, t, hands=((-1.35 + .15 * math.sin(g), 1.45 + .2 * math.cos(g)), (1.05, 1.7)), bends=(-1, 1), pack=False, mood='shock' if math.sin(t * 1.9) > .5 else 'calm', look=(.4, -.2), talk=.85 * abs(math.sin(t * 13))); mic8(c, X + 1.05 * r, Y + 1.7 * r - 52, 116, .2, (900, 1000), 1)
    if k > .02:
        with At(c, 1330, 400, k):      # what he tells: a car in a storm, and a light far away
            for dx, dy, q in ((-430, 250, 22), (-500, 300, 13)): disc(c, dx, dy, q); fill_stroke(c, PAPER, 8)
            rr(c, -470, -290, 940, 540, 90); fill_stroke(c, PAPER, 14); rr(c, -440, -262, 880, 484, 70); c.save(); c.clip(); c.save(); c.translate(-960, -560); plain8(c, 'night8', 640, t, turn=turn8(t)); c.restore(); far = 1; glow(c, 270, 40, 90, rgb('FFC23D'), .9); disc(c, 270, 40, 8); fillc(c, 'FFF3C9')
            car(c, -110, 190, 430, .3, .6, .7, .25, 0, 150, t, dict(mood='scared', look=(1, 0)), shade=.12); snow(c, t, 1.4, .8, .8, (0, 1), .8); c.restore(); rr(c, -440, -262, 880, 484, 70); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
def b_best(c, t, u, d):
    with Look(c, 560, 470, 1.55): himroom(c, t, 0, .62, out=False, radio_on=.5, showbed=False, holes=[hole(560, 420, 620, .34)])
    st = t > A('n2g', 32); X, Y, r = 640, 540, 195; bust(c, X, Y, r, t, hands=((-1.1, 3.1), (1.05, 1.7 if not st else 2.0)), bends=(1, 1), pack=False, mood='smug' if st else 'calm', look=(.2, 0) if st else (.5, -.2), talk=0 if st else .85 * abs(math.sin(t * 13)), blink=1 if st and u % 1.6 < .14 else 0); mic8(c, X + 1.05 * r, Y + (1.7 if not st else 2.0) * r - 52, 122, .2, (1100, 1000), 0 if st else 1); k = pop(t, A('n2g', 35) - .1); text(c, 'TO BE CONTINUED', 1370, 420, 88 * max(.01, k), PAPER, stroke=13) if k > .02 else None
def b_then(c, t, u, d):
    sl = t > S1('j7') - .1; tk = talk('j7', t)
    with Look(c, 420, 640, lin(u, d, 1.95, 2.10)): juneroom(c, t, curtain=1, leak=.5, dark=.76, tint=(.055, .06, .27), sunbeam=0, clock_=1380, radio_on=1, holes=[hole(210, 690, 360, .72)], sleeper=lambda c: jlie8(c, 0, 0, 56, t, mood='asleep' if sl else 'sleepy', look=(.3, -.3), talk=tk if not sl else .30 * max(0, math.sin(t * 2.6)), phones=0))
    if sl: zzz8(c, 760, 560, t, 1.3)
def kneel(c, who, x, t, s=HS, face=1, down=None, **k):
    """Down on the floor, one hand ready to knock."""
    h = knockhand(t, who) if down is None else down; q = dict(feet=((-.20, 0), (.10, 0)), crouch=1.0, lean=.55 * face if face > 0 else -.55, hands=((face * .02, .24), (face * .24, .315 - .085 * h)), facing=face, mood='calm', look=(.4 * face, .8)); q.update(k)
    if q['facing'] < 0: q['feet'] = ((.20, 0), (-.10, 0))
    hero(c, x, FL8 + 26, s, pack=False, **q) if who == 'him' else june8(c, x, FL8 + 26, s, t, **q)
KX = 1262      # where the hand meets the floor when somebody kneels at 1200
def knockpair(c, t, u, z=1.0, k=1.02, hear=True, him_kw={}, june_kw={}, line_=540, dk=.40, jd=dict(curtain=1, leak=.5, dark=.36, tint=(.08, .09, .34), sunbeam=0)):
    uh, uj = knocku(t, 'him'), knocku(t, 'june')
    def top(c): himroom(c, t, 0 if dk > .5 else 1, dk, him=(1290, 640), mic=False, bed=bedx8(t) if bedx8(t) < 700 else 1700, front=lambda c: (kneel(c, 'him', 1200, t, **him_kw), knock8(c, KX + 30, 934, 90, uh)))
    def bot(c): juneroom(c, t, mic=False, **{**jd, 'front': lambda c: (kneel(c, 'june', 1200, t, **june_kw), knock8(c, KX + 30, 934, 90, uj))})
    twin8(c, t, top, bot, k, x=1262, line_=line_, band=30, z=z)
def b_knock(c, t, u, d):
    knockpair(c, t, u, lin(u, d, 1.0, 1.06), him_kw=dict(mood='happy' if knocku(t, 'june') < 9 else 'calm'), june_kw=dict(mood='happy' if knocku(t, 'him') < 9 else 'sleepy'))
def b_anyway(c, t, u, d):
    space8(c, t, turn8(t)); v = ease(u / 1.4); z = lerp(1.25, 1.0, v); tt = (u - .2) % 2.0; a = tt if tt < 1 else 99; b = tt - 1.0 if tt >= 1.0 else 99
    globe8(c, 960, 470, 268 * z, t, spin=100, sun=math.pi, lat=.30, huts=1.45, lit=(1, 0)); c.set_dash([10, 16]); line(c, [(960, 470 - 262 * z), (960, 470 + 262 * z)], 7, PAPER, .8); c.set_dash([])
    with At(c, 960, 470 + 268 * z, 1, math.pi): knock8(c, 0, -10, 70, a)
    knock8(c, 960, 470 - 268 * z, 70, b); k = pop(t, A('n2h', 15) - .1); label8(c, '7,900 MILES', 1430, 470, 70, k, PAPER)
def b_alive(c, t, u, d):
    with Look(c, 1000, 470, 2.0): himroom(c, t, 1, .42, out=False, showbed=False, grow=0, mic=False)
    g = lerp(.02, .16, ease(u / 1.4)); flower8(c, 960, 880, 1050, g, .25 * math.sin(t * 1.2), t); X = 470; bust(c, X, 640 - 10 * ease(u / .8), 200, t, hands=((-1.0, 3.0), (1.6, 2.0)), pack=False, mood='shock' if u < 1.0 else 'happy', look=(1, .1), tilt=.06, blink=bl(t, 1)); c.rectangle(-20, 880, W + 40, 260); fill_stroke(c, rgb('D99A5B'), 14)
def b_can(c, t, u, d):
    """No dirt allowed."""
    with Look(c, 1000, 470, 2.0): himroom(c, t, 1, .42, out=False, showbed=False, grow=0, mic=False)
    c.rectangle(-20, 880, W + 40, 260); fill_stroke(c, rgb('D99A5B'), 14); g = lerp(.16, .34, ease((t - A('n2i', 17)) / 1.4)); flower8(c, 1310, 884, 1080, g, .3 * math.sin(t * 1.1), t); k = pop(t, A('n2i', 8) - .08, .28)
    if k > .02:
        with At(c, 620, 450, k, -.03): rr(c, -300, -330, 600, 640, 40); fill_stroke(c, PAPER, 15); rr(c, -272, -302, 544, 584, 26); c.set_source_rgb(*rgb('E23B3B')); c.set_line_width(12); c.stroke(); sv(c, 'M-190 60 C-160 -60 -90 -70 -50 -120 C-10 -180 60 -170 90 -110 C130 -90 180 -30 200 60 Z'); fill_stroke(c, rgb('7A4A30'), 14); [(disc(c, dx, dy, q), fillc(c, '5A3220')) for dx, dy, q in ((-70, 10, 14), (30, -50, 11), (90, 20, 16), (0, 30, 9))]; line(c, [(-20, -120), (-26, -190)], 12, rgb('4F9A48')); oval(c, 4, -196, 34, 15, -.4); fill_stroke(c, rgb('6FBF58'), 7); disc(c, 0, -55, 205); c.set_source_rgb(*rgb('E23B3B')); c.set_line_width(40); c.stroke(); line(c, [(-145, -200), (145, 90)], 40, rgb('E23B3B')); text(c, 'NO DIRT', 0, 245, 108, INK)
    if t > A('n2i', 17):
        for i in range(5):
            v = ((t - A('n2i', 17)) * 1.8 + i / 5) % 1
            if v < .95 and t < A('n2i', 17) + 1.5: sv(c, f'M{1310 + 10 * math.sin(i)} {330 + 300 * v} C{1322} {350 + 300 * v} {1326} {362 + 300 * v} {1312} {364 + 300 * v} C{1300} {362 + 300 * v} {1300} {350 + 300 * v} {1310 + 10 * math.sin(i)} {330 + 300 * v} Z'); fill_stroke(c, rgb('8FC4E8'), 5)
def b_field(c, t, u, d):
    """What sunflowers do at home."""
    v = clamp(u / d); x = lerp(150, 1770, ease(v)); y = 330 - 200 * math.sin(math.pi * v); c.set_source_rgb(*rgb('7CC8F0')); c.paint()
    for i, (r, col) in enumerate(((1100, '96D6F4'), (820, 'B4E2F4'), (560, 'D6EEF0'), (330, 'F6F2CC'))): disc(c, x, y, r); fillc(c, col)
    sun8(c, x, y, 88); c.new_path(); c.move_to(0, 700); c.curve_to(500, 610, 1300, 610, W, 700); c.line_to(W, H); c.line_to(0, H); c.close_path(); fillc(c, '8FCB5C'); c.new_path(); c.move_to(0, 830); c.curve_to(600, 760, 1400, 760, W, 830); c.line_to(W, H); c.line_to(0, H); c.close_path(); fillc(c, '6FB446')
    with light_('day8'):
        for row, (yy, s, n) in enumerate(((800, 420, 7), (1060, 680, 5))):
            for i in range(n): px = W * (i + .5) / n + (60 if row else 0) - 30; flower8(c, px, yy, s * (1 + .06 * math.sin(i * 2.3)), 1, clamp((x - px) / 520, -1, 1), t + i, can=False)
def b_follow(c, t, u, d):
    """There isn't one."""
    a = A('n2j', 11) - .15; w = path8([(a, 1560), (a + 1.0, 560), (a + 1.7, 560), (a + 2.75, 1560), (a + 9, 1560)])(t); wk = 0 < t - a < 1.0 or 1.7 < t - a < 2.75; f = clamp((w - 860) / 520, -1, 1) if t > a - .3 else 0; face = -1 if t - a < 1.0 else 1; ph = t * 11
    feet = ((.16 * math.cos(ph), -.05 * max(0, math.sin(ph))), (-.16 * math.cos(ph), -.05 * max(0, -math.sin(ph)))) if wk else ((-.08, 0), (.08, 0))
    with Look(c, 1080, 470, 1.18): himroom(c, t, 1, .44, him=HB(w), grow=.80, fd=f, clock_=600, front=lambda c: hero(c, w, FL8 + 10, HS, pack=False, facing=face, feet=feet, mood='calm' if t < a + 1.2 else 'shock' if t < a + 1.7 else 'happy', look=(-face * .9, -.2) if t > a + 1.0 and t < a + 1.7 else (face * .3, 0), hands=((-.17, .16), (.17, .16))))
def b_round(c, t, u, d):
    """You're not the sun."""
    with Look(c, 900, 420, 1.9): himroom(c, t, 1, .42, out=False, showbed=False, grow=0, mic=False)
    n = at_(t, A('n2k', 4), .5); lean = at_(t, A('n2k', 7), .5); flower8(c, 600, 1990, 1500, .86, .8, t, bloom=1.0); X = lerp(1390, 1310, n); glow(c, X, 470, 520, rgb('C9D6FF'), .25 + .25 * n); bust(c, X, 470, 235, t, hands=((-1.0, 3.0), (1.0, 3.0)), pack=False, mood='sad' if t < A('n2k', 4) else 'calm' if t < A('n2k', 7) else 'happy', look=(-1, -.1 if n < .5 else .0), tilt=-.10 * lean, blink=bl(t, .7))
def b_tie(c, t, u, d):
    """The last piece of ribbon goes round the volume knob, and nobody thinks anything of it."""
    a = A('n2l', 6) - .1; k = at_(t, a, .35); dr = lerp(1.0, 0.0, out_back(clamp((t - a) / .45), 1.6)) if t > a else min(1.0, .2 + ease(u / .8)); z = lin(u, d, 1.74, 1.82)
    with Look(c, 1040, 446, z):
        himroom(c, t, 1, .40, out=False, showbed=False, mic=False, grow=.97, fd=lerp(.55, -.6, at_(t, a + .7, 1.2)), droop=clamp(dr), tie=t > a, vol=vol8(t), clock_=610); lx, ly = 1392, DESK8 - 52; glow(c, lx, ly, 260, rgb('FFC25A'), .5); lantern(c, lx, ly, 150, 1); 
        if t < a - .25: bow(c, lx, ly - 84, 56, t, .2, 1)
        for s, px, py in ((-1, lerp(770, 872, k), lerp(760, 470, k)), (1, lerp(1240, 1010, k), lerp(790, 540, k))):
            q = 1 - at_(t, a + .55, .5)
            if q > .02 and t > a - .6: v = at_(t, a - .6, .5); mitt8(c, lerp(px, px, 1), lerp(980, py, v * q), 64, -.5 * s * -1, thumb=s)
SHOTS_B = [(CS[2], card2), (S0('n2b') - .15, b_stars), (A('n2b', 7) - .12, b_clock), (S0('n2c') - .15, b_slow), (A('n2c', 18) - .12, b_late), (A('n2c', 30) - .10, b_break), (S0('j5') - .20, b_page), (S0('n2d') - .15, b_lamp), (S0('n2e') - .15, b_awake), (A('n2e', 12) - .15, b_trade), (S0('n2f') - .15, b_give), (A('j6', 8) - .10, b_bear), (S0('n2g') - .15, b_curtain), (A('n2g', 15) - .12, b_tell), (A('n2g', 29) - .10, b_best), (S0('j7') - .15, b_then), (S0('n2h') - .12, b_knock), (A('n2h', 11) - .12, b_anyway), (S0('n2i') - .15, b_alive), (A('n2i', 8) - .12, b_can), (S0('n2j') - .15, b_field), (A('n2j', 8) - .12, b_follow), (S0('n2k') - .15, b_round), (S0('n2l') - .15, b_tie)]
NOHUD = {'b_slow', 'b_trade', 'b_anyway', 'b_field', 'b_knock'}
FACTS = [(A('n2c', 0) + .1, A('n2c', 12) + .5, 'National Institutes of Health'), (A('j5', 9), S1('j5') + .3, 'CDC'), (A('n2i', 8) + .3, A('n2i', 17) + .3, 'U.S. Antarctic Program'), (A('n2j', 1), A('n2j', 7) + .4, 'UC Davis')]
