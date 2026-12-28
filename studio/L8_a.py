"""Long 8, shots of the opening and of March: the job, the sunset, the voice, the trip straight down."""
from L8_set import *

# ---------------- the opening ----------------
def poleplain(c, t, tod, sun=None, hut=(1290, 800, 430), pole=(900, 820, 190), flags=True, mast=True, win=.4, ball=1.0, **k):
    plain8(c, tod, 640, t, sun, **k)
    with light_(tod):
        if mast: mast8(c, 250, 706, 330, t, .6 + .4 * math.sin(t * 3))
        if flags: [flag8(c, 360 + 130 * i, 724 + 20 * i, 70 + 18 * i, t, .8, seed=i) for i in range(4)]
        if pole: pole8(c, *pole, t, ball=ball)
        if hut: hut_out(c, *hut, 'him', t, win=win)
def polesign(c, x, y, s, words=('SOUTH', 'POLE')):
    with At(c, x, y, s): rr(c, -.035, -.72, .07, .74, .01); fs(c, 'C98A5B', .03); rr(c, -.42, -1.10, .84, .50, .05); fs(c, 'F2EADA', .035); text(c, words[0], 0, -.89, .19, INK); text(c, words[1], 0, -.69, .19, rgb('E23B3B'))
def o_job(c, t, u, d):
    z = lin(u, d, 1.0, 1.05)
    with Cam(c, z, 960, 640):
        S = (1560, 3.4, 78); plain8(c, 'high8', 640, t, S)
        with light_('high8'):
            mast8(c, 210, 706, 330, t, .5); [flag8(c, 330 + 120 * i, 724 + 18 * i, 70 + 16 * i, t, 1, seed=i) for i in range(4)]; [shadow8(c, x, y, L_, w, math.pi * .80, .26, tod='high8') for x, y, L_, w in ((1290, 800, 560, 150), (900, 836, 230, 14), (742, 930, 160, 40), (330, 960, 260, 150))]
            hut_out(c, 1330, 800, 450, 'him', t, win=0, snow_=.3); polesign(c, 985, 850, 210); pole8(c, 860, 842, 210, t); plane8(c, 360, 968, 700, t, spin=1.0)
            wv = .05 * math.sin(t * 11); hero(c, 742, 936, 300, hands=((-.17, .17), (.20, -.20 + wv)), mood='happy', look=(.2, 0))
    k = pop(t, A('h1', 8) - .05, .28)
    if k > .02: contract8(c, 1610, 470 + 6 * math.sin(t * 2), 470 * k, .09 + .02 * math.sin(t * 2.3), 1)
def o_leave(c, t, u, d):
    v = u / d; dn = at_(t, A('h2', 3) - .15, 1.25); up = lerp(3.4, -1.6, dn); X = lin(u, d, 1560, 1700)
    def a(c): plain8(c, 'high8', 640, t, (X, up, 78))
    def b(c): plain8(c, 'set8', 640, t, (X, up, 78))
    def e(c): plain8(c, 'night8', 640, t, turn=turn8(t))
    blend8(c, ramp(up, 2.6, .8) if False else clamp((2.8 - up) / 2.0), a, b); k = clamp((-.4 - up) / 1.0)
    if k > .01: c.push_group(); e(c); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(k)
    with light_('high8' if k < .5 else 'night8', lerp(1.0, .56, k)):
        mast8(c, 210, 706, 330, t, .5); [flag8(c, 330 + 120 * i, 724 + 18 * i, 70 + 16 * i, t, 1, seed=i) for i in range(4)]; hut_out(c, 1330, 800, 450, 'him', t, win=k, snow_=.3); polesign(c, 985, 850, 210); pole8(c, 860, 842, 210, t); q = clamp(u / 1.7); plane8(c, lerp(520, 1500, q ** 1.4), lerp(860, 150, q ** 1.7), lerp(560, 150, q), t, -.22 * min(1, q * 3)); hero(c, 742, 936, 300, hands=((-.17, .17), (.20, -.20 + .05 * math.sin(t * 11) * (1 - k))), mood='happy' if k < .4 else 'calm', look=(.8, -1) if k < .5 else (.6, 0))
def dinner8(c, x, y, w, i=0, rot=0.0):
    """A frozen dinner in its box."""
    h = w * .30
    with At(c, x, y, w, rot): rr(c, -.5, -.15, 1, .30, .02); fs(c, '3F7FD8', .026); rr(c, -.46, -.115, .44, .23, .015); fs(c, 'DCEBFA', .016); oval(c, -.33, .01, .075, .05); fl8(c, 'B9743C'); oval(c, -.20, .03, .06, .04); fl8(c, '6FBF58'); oval(c, -.12, -.03, .05, .035); fl8(c, 'FF9A3E'); text(c, 'DINNER', .23, .035, .100, PAPER)
def o_freezer(c, t, u, d):
    """Out of the freezer: the lid goes up, and he looks in."""
    with Look(c, 1530, 420, 1.35): walls8(c, 'him'); cal8(c, 1530, 330, 190, 'MAR', None, 21); lamp8(c, 1306, 150, 1.0, 1, 0, 0, t)
    night(c, .38, [(560, 160, 900, .9, .9)]); o = at_(t, A('h2', 9) + .12, .45); m = 'calm' if u < 1.45 else 'shock'; bust(c, 960, 380 + 60 * (1 - o), 215, t, hands=((-1.9, 1.72), (1.9, 1.72)), bends=(-1, 1), pack=False, mood=m, look=(0, .9), blink=bl(t, 1.2))
    c.save(); c.set_operator(cairo.OPERATOR_SCREEN); g = cairo.LinearGradient(0, H, 0, 260); g.add_color_stop_rgba(0, .62, .86, 1, .80 * o); g.add_color_stop_rgba(1, .4, .7, 1, 0); c.set_source(g); c.paint(); c.restore()
    with light_('day8'): [dinner8(c, 150 + 330 * (i % 6) + 60 * (i // 6), 968 + 88 * (i // 6), 330, i, .05 * math.sin(i * 2.7)) for i in range(12)]
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(-60, -60, W + 120, H + 120); rr(c, 96, 74, W - 192, H - 20, 70); fill_stroke(c, rgb('DCE8F6'), 16); c.set_fill_rule(cairo.FILL_RULE_WINDING); frostedge8(c, .9)
    for i in range(9): v = (u * .5 + i / 9) % 1; puff(c, 200 + 190 * i + 40 * math.sin(i + t), 960 - 300 * v, 70 + 90 * v, rgb('E9F6FF'), .30 * o * (1 - v))
    if o < .99: q = (1 - o); c.rectangle(-20, -20, W + 40, (H + 40) * q); c.set_source_rgb(*rgb('1B2444')); c.fill(); c.rectangle(-20, (H + 40) * q - 60, W + 40, 60); fill_stroke(c, rgb('F4F8FF'), 14)
def frostedge8(c, a=1.0, seed=6, col=(1, 1, 1)):
    R = random.Random(seed)
    for i in range(44):
        e = R.randrange(4); px, py = [(W * R.random(), 60), (W * R.random(), H + 6), (80, H * R.random()), (W - 80, H * R.random())][e]; b = math.atan2(H / 2 - py, W / 2 - px) + R.uniform(-.8, .8); L_ = R.uniform(40, 130); qx, qy = px + L_ * math.cos(b), py + L_ * math.sin(b); line(c, [(px, py), (qx, qy)], 5, col, .8 * a); [line(c, [(lerp(px, qx, v), lerp(py, qy, v)), (lerp(px, qx, v) + L_ * .24 * math.cos(b + s * .8), lerp(py, qy, v) + L_ * .24 * math.sin(b + s * .8))], 3.5, col, .7 * a) for v in (.45, .7) for s in (-1, 1)]
def _wall183(c):
    c.set_source_rgb(*rgb('3A2748')); c.paint(); R = random.Random(3); n = 0
    for j in range(14):
        for i in range(13): dinner8(c, 80 + 147 * i + R.uniform(-5, 5), 1056 - 80 * j, 140, n, R.uniform(-.02, .02)); n += 1
def o_dinners(c, t, u, d):
    """A hundred and eighty-two in the wall behind him, and one in his hands."""
    z = 1 + 2.4 * (1 - out_cubic(u / 1.15)); c.set_source_rgb(*rgb('3A2748')); c.paint()
    with Cam(c, z, 960, 800): blit(c, once('wall183', W, H, _wall183, False)); night(c, .34, [(960, 620, 900, .9, .9)]); hero(c, 960, 1010, 380, hands=((-.16, .06), (.16, .06)), pack=False, mood='shock', look=(0, -1)); dinner8(c, 960, 1010 - 380 * .56 + 24, 150)
    k = pop(t, A('h3', 3) - .02, .28); label8(c, '183', 960, 250, 210, k, SUN, rot=-.04)
def o_sept(c, t, u, d):
    dd = path8([(A('h4', 3) - .1, 0), (Z('h4', 6) - .1, 10), (A('h4', 8) + .1, 90), (A('h4', 11), 178), (Z('h4', 11), 183)])(t); sky8(c, 'night8', 420, t, turn=turn8(t)); nm = path8([(S0('h4') - .3, 0), (A('h4', 6), .12), (Z('h4', 6) + .5, .16), (A('h4', 11) - .15, .86), (A('h4', 11) + .2, 1.0)])(t); under8(c, t, dd, names=nm, y=430, h=366)
    with light_('night8', .8): hut_out(c, 960, 436, 250, 'him', t, win=1); hero(c, 1160, 432, 150, mood='calm' if dd < 100 else 'shock', look=(0, .6), pack=False)
def o_alone(c, t, u, d):
    k = lerp(1, .15, ease(u / (d - .5))); plain8(c, 'night8', 640, t, turn=turn8(t) * 2)
    with light_('night8', .62): hut_out(c, 960, 700 - 20 * k, 420 * k, 'him', t, win=1)
    a = pop(t, A('h5', 4) - .05, .25)
    if a > .02: [line(c, [(960 + s * 90, 716), (960 + s * lerp(100, 900, ease((t - A('h5', 4)) / .8)), 716)], 6, (1, 1, 1), .8) for s in (-1, 1)]; label8(c, '800 MILES', 960, 800, 78, a, PAPER)
def o_radio(c, t, u, d):
    on = ease((t - S0('j0') + .28) / .10); tk = talk('j0', t); sh = 6 * math.sin(t * 70) * tk
    with Look(c, 1000, 500 + sh * .3, 1.72): himroom(c, t, 0, .72 - .14 * on, radio_on=on, talk=tk, vol=.8, out=False, showbed=False, warm=.6)
    r = ease((t - S0('j0') - .12) / .22); bust(c, 360, lerp(1240, 560, out_back(r, 1.4)), 176, t, mood='shock', look=(1, -.1), hands=((-1.2, 2.6), (1.2, 2.4)), pack=False) if r > .01 else None
    if on > .1: [glow(c, 1180, 560, 700, rgb('FFB04A'), .28 * on)]; waves8(c, 1330, 640, t, tk)
def waves8(c, x, y, t, a, n=3, r=130, col=(1, .86, .55)):
    """Rings of sound from a speaker."""
    for i in range(n):
        v = (t * 1.6 + i / n) % 1; c.new_path(); c.arc(x, y, r * (1 + 2.0 * v), -.85, .85); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(13 * (1 - v) + 2); c.set_source_rgba(*col, .8 * (1 - v) * min(1, a * 1.6)); c.stroke()
def o_title(c, t, u, d):
    z = lin(u, d, 1.08, 1.0)
    with Cam(c, z, 960, 700):
        plain8(c, 'night8', 700, t, turn=t * .10, trails=1.0)
        with light_('night8', .60): hut_out(c, 960, 830, 250, 'him', t, win=1); pole8(c, 740, 830, 120, t)
    title8(c, u, 330)
def card1(c, t, u, d): card8(c, t, u, d, lambda c: plain8(c, 'set8', 640, t, (1500, 1.4, 90)), 'plain', 'MARCH')

# ---------------- March ----------------
def a_contract(c, t, u, d):
    c.set_source_rgb(*rgb('8A5636')); c.paint(); [line(c, [(0, y), (W, y + 8)], 7, rgb('6E4128')) for y in range(40, H, 170)]; glow(c, 760, 300, 1100, rgb('FFC67A'), .42); sg = ramp(t, A('n1a', 7) - .1, Z('n1a', 12) + .2); z = lin(u, d, 1.12, 1.2)
    with Cam(c, z, 960, 620):
        P = contract8(c, 960, 500, 740, -.035, sg, t); x, y = 960 + 740 * (P[0] * math.cos(-.035) - P[1] * math.sin(-.035)), 500 + 740 * (P[1] * math.cos(-.035) + P[0] * math.sin(-.035))
        if sg <= .01: x, y = 1300, 860
        line(c, [(x, y), (x + 86, y - 150)], 30, INK); line(c, [(x + 12, y - 20), (x + 86, y - 150)], 18, rgb('E23B3B')); mitt8(c, x + 118, y - 20, 150, -.45, thumb=-1)
def badge8(c, x, y, r, gold=1.0, t=0.0): moon_icon(c, x, y, r, gold=gold, t=t)
from longform import moon_icon
def a_good(c, t, u, d):
    plain8(c, 'high8', 700, t, (1480, 2.6, 90), dx=-60)
    with light_('high8'): hut_out(c, 1560, 850, 420, 'him', t, win=0, snow_=.3)
    x, y, r = 760, 400, 190; rub = .10 * math.sin(t * 13) if u > .5 else 0; bust(c, x, y, r, t, hands=((-1.15, 3.2), None), mood='smug', look=(.3, -.1), tilt=-.04, blink=bl(t, 2), pack=False)
    c.save(); c.new_path(); c.move_to(x - r * 1.18, y + r * 9); c.curve_to(x - r * 1.22, y + r * 1.9, x - r * 1.02, y + r * 1.16, x, y + r * 1.02); c.curve_to(x + r * 1.02, y + r * 1.16, x + r * 1.22, y + r * 1.9, x + r * 1.18, y + r * 9); c.close_path(); c.clip(); line(c, [(x + r * .95, y + r * .95), (x - r * 1.05, y + r * 3.65)], r * .78, INK); line(c, [(x + r * .95, y + r * .95), (x - r * 1.05, y + r * 3.65)], r * .62, rgb('8C3A5A')); [badge8(c, lerp(x + r * .78, x - r * .86, (i + .5) / 6), lerp(y + r * 1.18, y + r * 3.40, (i + .5) / 6), r * .155, 1, t) for i in range(6)]; c.restore()
    sleeve(c, (x + r * .86, y + r * 1.78), (x + r * (.30 + rub), y + r * (2.16 - rub)), r, -1)
    if u > .7 and int(u * 3) % 2 == 0: star8(c, x + r * .42, y + r * 1.62, 46)
def star8(c, x, y, s, col=(1, 1, .92)): c.new_path(); [c.line_to(x + math.sin(j * math.pi / 4) * (s if j % 2 == 0 else s * .24), y - math.cos(j * math.pi / 4) * (s if j % 2 == 0 else s * .24)) for j in range(8)]; c.close_path(); fillc(c, col)
def a_forty(c, t, u, d):
    with Look(c, 1200, 420, 1.2): walls8(c, 'him')
    night(c, .32, [(960, 420, 1000, .9, .95)])
    def bg_(c): c.save(); c.scale(.62, .62); c.translate(-960, -600); plain8(c, 'high8', 640, 3, (1500, 3.0, 80)); pole8(c, 1560, 900, 330, 3); c.restore()
    def one(c): bg_(c); crowd8(c, -30, 170, 900)
    def two(c): bg_(c); hero(c, -30, 262, 330, hands=((-.17, .17), (.22, -.17 + .03 * math.sin(t * 9))), mood='happy')
    photo8(c, 820, 440, 1000, 560, -.03, one, 'LAST WINTER', 1.0); k = at_(t, A('n1b', 7) - .1, .42)
    if k > .01: photo8(c, lerp(2500, 1080, out_back(k, 1.2)), 480, 1000, 560, .04, two, 'THIS WINTER', 1.0)
ROWS8 = ('MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV')
def a_board(c, t, u, d):
    plain8(c, 'set8', 760, t, (300, 1.8, 84))
    with light_('set8'):
        for x in (560, 1360): rr(c, x - 16, 700, 32, 300, 6); fs(c, '5B6688', 11)
        hero(c, 1660, 960, 380, hands=((-.17, .16), (.15, .17)), mood='sad' if t > A('n1b', 23) else 'calm', look=(-1, -.5)); rr(c, 1716, 872, 130, 96, 14); fs(c, 'B0774F', 10); ln(c, [(1756, 872), (1756, 852), (1806, 852), (1806, 872)], 10, INK, 1, 1); snowcap8(c, 380, 30, 1180, 60)
    rr(c, 400, 76, 1140, 690, 30); fill_stroke(c, rgb('1C2036'), 15); text(c, 'NEXT PLANE', 970, 146, 62, SUN, track=4)
    for i, m in enumerate(ROWS8):
        y = 178 + 64 * i; q = t - (S0('n1b') + 4.05 + .10 * i); f = clamp(q / .16); rr(c, 440, y, 200, 54, 8); fillc(c, rgb('2C3254')); text(c, m, 540, y + 44, 46, PAPER); rr(c, 660, y, 840, 54, 8); fillc(c, rgb('2C3254'))
        if f <= 0: continue
        word, col = ('TOO COLD', rgb('8FC4F0')) if i < 8 else ('ON TIME', rgb('6FE07A'))
        c.save(); c.rectangle(660, y, 840, 54); c.clip()
        with At(c, 1080, y + 27, 1, 0, 1, max(.03, f)): text(c, word, 0, 17, 46, col, track=3)
        c.restore(); line(c, [(660, y + 27), (1500, y + 27)], 3, rgb('1C2036'))
    f = popk(t - A('n1b', 18) + .02, .25)
    if f > .02: rr(c, 428, 178 + 64 * 8 - 8, 1084, 70, 14); c.set_source_rgb(*rgb('6FE07A')); c.set_line_width(8 * min(1, f)); c.stroke()

# the sun goes round. az: 0 behind the horizon in front of us, pi/2 right, pi behind us
SUNT0, SUNT1 = S0('n1c') - .1, S1('n1c') + .9
AZ = path8([(SUNT0, -1.2), (A('n1c', 11), .9), (A('n1c', 14), 6.6), (A('n1c', 21), 15.0), (A('n1c', 23), 18.6), (SUNT1, 25.8)])
SH8 = path8([(SUNT0, 2.3), (A('n1c', 14), 1.9), (Z('n1c', 21), 1.1), (SUNT1, .52)])
def swirl(c, t, tod, hz=640, things=(), r=86, dx=0.0):
    a = AZ(t); front = math.cos(a) > -.12; x = 960 + 1180 * math.sin(a); plain8(c, tod, hz, t, (x, SH8(t), r) if front else None, dx=dx)
    if not front: k = clamp((-.12 - math.cos(a)) * 3); wash(c, rgb('FF9A5E'), .10 * k)
    an = math.atan2(math.cos(a), -math.sin(a)); [shadow8(c, X, Y, L_, w, an, .40, tod=tod) for X, Y, L_, w in things]; return x, front
def chair8(c, x, y, s, lw=10):
    ink = inkk()
    for a, b in (((-.20, 0), (.18, -.42)), ((.22, 0), (-.20, -.42))): ln(c, [(x + a[0] * s, y + a[1] * s), (x + b[0] * s, y + b[1] * s)], s * .075, ink, 1, 1); ln(c, [(x + a[0] * s, y + a[1] * s), (x + b[0] * s, y + b[1] * s)], s * .035, 'C9D3EC')
    ln(c, [(x - .20 * s, y - .42 * s), (x - .30 * s, y - .98 * s)], s * .085, ink, 1, 1); ln(c, [(x - .20 * s, y - .42 * s), (x - .30 * s, y - .98 * s)], s * .045, 'C9D3EC'); rr(c, x - .26 * s, y - .47 * s, .50 * s, .09 * s, 6); fs(c, '4FA6E0', lw); sv(c, f'M{x - .235 * s:.1f} {y - .58 * s:.1f} L{x - .30 * s:.1f} {y - .98 * s:.1f} L{x - .22 * s:.1f} {y - .99 * s:.1f} L{x - .155 * s:.1f} {y - .58 * s:.1f} Z'); fs(c, '4FA6E0', lw)
def a_round(c, t, u, d):
    with Cam(c, lin(u, d, 1.0, 1.05), 960, 700):
        x, fr = swirl(c, t, 'set8', 640, ((1290, 800, 760, 150), (900, 820, 520, 14), (560, 905, 420, 44)))
        with light_('set8'): mast8(c, 210, 706, 330, t, .5); hut_out(c, 1290, 800, 430, 'him', t, win=.3); pole8(c, 900, 822, 200, t); chair8(c, 560, 908, 200); a = AZ(t); lk = math.sin(a) if fr else (1 if math.sin(a) > 0 else -1); seat8(c, 'him', 552, 824, 300, 1, look=(lk, -.2), mood='happy' if u < 3.4 else 'calm', hands=((.12, .16), (.20, .16)))
def a_lower(c, t, u, d):
    x, fr = swirl(c, t, 'set8' if u < d - 2.2 else 'set8', 700, r=110); wash(c, rgb('40224E'), .10); c1, c2 = A('n1c', 23), A('n1c', 25) - .10; q = t - c1; cl = 0 < q and t < c2 + .3; f = abs(math.sin(q * 11)) if cl and t < c2 else 0.0; hw = lerp(.18, 1.0, f) if cl else .95; m = 'happy' if cl else 'flat_' if t > c2 + .3 else 'calm'; mood = {'flat_': 'tired'}.get(m, m)
    with light_('set8'): bust(c, 960, 420, 200, t, hands=((-hw, 2.35 if cl else 3.0), (hw, 2.35 if cl else 3.0)), bends=(1, -1), mood=mood, look=(math.sin(AZ(t)) * (1 if fr else -.3), .0 if t < c2 else .2), blink=bl(t, .4))
    a = AZ(t); k = max(0, math.cos(a)); c.save(); c.set_operator(cairo.OPERATOR_SCREEN); glow(c, x, 640, 620, rgb('FF9A4A'), .45 * k); c.restore()
CLAPS = [A('n1c', 23) + math.pi / 11 * i for i in range(1, 6) if A('n1c', 23) + math.pi / 11 * i < A('n1c', 25) - .1]
def a_gone(c, t, u, d):
    v = clamp(u / 1.35); up = lerp(.62, -1.25, ease(v)); X = 700
    def a(c): plain8(c, 'set8', 640, t, (X, up, 100))
    def b(c): plain8(c, 'last8', 640, t, turn=turn8(t))
    k = clamp((-.3 - up) / .8); blend8(c, k, a, b); k2 = at_(t, S1('n1d') - .1, .8)
    if k2 > .01: c.push_group(); plain8(c, 'dusk8', 640, t, turn=turn8(t)); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(k2)
    with light_('last8', lerp(.92, .60, k2)): mast8(c, 210, 706, 330, t, .5); hut_out(c, 1290, 800, 430, 'him', t, win=max(.2, k2)); pole8(c, 900, 822, 200, t); chair8(c, 560, 908, 200); hero(c, 660, 912, 300, mood='calm', look=(.4, -.1), hands=((-.17, .17), (.20, -.18 + .04 * math.sin(t * 10) if .4 < u < 1.5 else .16)))
    f = math.exp(-((up + .72) / .16) ** 2)
    if f > .02: glow(c, X, hzy(X, 640), 260, rgb('7CFFB0'), .9 * f); star8(c, X, hzy(X, 640) - 4, 70 * f, rgb('C8FFD8'))
def a_voice(c, t, u, d):
    tk = talk('j1', t); a = S0('j1'); lk = -1 if t > a + .55 else .3; x = 1720
    with Look(c, 1170, 484, lin(u, d, 1.0, 1.06)): himroom(c, t, 1, .50, him=HB(x), talk=tk, clock_=420, front=lambda c: hero(c, x, FL8 + 6, HS, pack=False, facing=-1, mood='shock' if t > a + .25 else 'calm', look=(lk, 0), hands=((-.16, .18), (.16, .18)) if t < a + .2 else ((-.20, .02), (.20, .02))))
def talkshot(c, t, zoom=1.7, cx=1130, cy=470, lamp=1.0, dark=.50, **k):
    """The desk from near, as a background."""
    with Look(c, cx, cy, zoom): himroom(c, t, lamp, dark, out=False, showbed=False, mic=False, **k)
def a_say(c, t, u, d):
    talkshot(c, t, 1.62, 1010, 500); m1 = at_(t, A('n1e', 10), .35); lk = (-1, -.2) if t < A('n1e', 3) else (.6, .3) if m1 > .3 else (0, 0); r = 178; X, Y = 1420, 470; hx, hy = lerp(-1.1, -.62, m1), lerp(3.2, 1.35, m1); bust(c, X, Y, r, t, hands=((hx, hy), (1.1, 3.2)), bends=(1, -1), pack=False, mood='calm' if t < A('n1e', 3) else 'smug' if m1 > .5 else 'tired', look=lk, talk=.8 * abs(math.sin(t * 15)) if t > A('n1e', 16) - .1 else 0, blink=bl(t))
    if m1 > .3: mic8(c, X + hx * r, Y + hy * r - 46, 120, -.2, (980, 830), on=1.0)
def a_oh(c, t, u, d):
    tk = talk('j2', t); talkshot(c, t, 1.9, 1080, 520, talk=tk); waves8(c, 1270, 590, t, tk); near = at_(t, A('j2', 3), .5); bust(c, 330, lerp(700, 640, near), 190, t, hands=((-1.2, 3.0), (1.25, 1.95)), bends=(1, 1), pack=False, mood='shock' if u < 1.2 else 'calm', look=(1, -.2), tilt=.08 * near, blink=bl(t, .8)); mic8(c, 330 + 1.25 * 190, 640 + 1.95 * 190 - 60, 118, .15, (980, 960))
def a_globe(c, t, u, d):
    """The world rolls over: his hut on top, then hers."""
    v = at_(t, A('n1f', 7) - .10, 1.15); space8(c, t, turn8(t)); z = lerp(1.75, 1.55, v) + .25 * math.sin(math.pi * v) * -1; rot = math.pi * (1 - v); sun8(c, lerp(-200, 330, v), 230, 96, v); globe8(c, 960, 1080 + 250 * (z - 1), 640 * z / 1.55, t, spin=70 + 20 * v, sun=math.pi, lat=.36, rot=rot, huts=1.05, lit=(1, 0)); k = pop(t, A('n1f', 12) - .05, .25); label8(c, 'NORTH POLE', 1420, 300, 74, k, PAPER)
def a_sunset(c, t, u, d):
    """The light leaves one end and comes to the other."""
    v = path8([(S0('n1g'), 0), (A('n1g', 4), .15), (A('n1g', 9) + .1, 1)])(t); space8(c, t, turn8(t)); sy = lerp(700, 260, v); sun8(c, 250, sy, 104); la = lerp(-.36, .36, v); globe8(c, 1060, 476, 285, t, spin=70, sun=math.pi, lat=la, huts=1.35, lit=(v, 1 - v)); k0 = pop(t, A('n1g', 4) - .1); k1 = pop(t, A('n1g', 7)); label8(c, 'SUNSET', 1420, 800, 64, k0, rgb('B9C6F2')); label8(c, 'SUNRISE', 1420, 140, 64, k1, SUN)
def a_june(c, t, u, d):
    op = at_(t, S0('n1g') + 3.3, .5); s = .5 + .5 * math.sin(t * 2.2); y = u - 1.4; st = clamp(y / .35) * (1 - clamp((y - 1.0) / .3)); hands = ((-lerp(.17, .20, st), lerp(.17, -.26, st)), (lerp(.17, .20, st), lerp(.17, -.26, st)))
    with Look(c, 900, 500, lin(u, d, 1.12, 1.18)): juneroom(c, t, curtain=1 - op, leak=1 - op, dark=.42 * (1 - op), sunbeam=.95 * op, talk=0, front=lambda c: june8(c, 800, FL8 + 8, HS, t, hands=hands, mood='happy' if op > .5 else 'calm', look=(-.6, -.1)), view=lambda c: jview(c, t, 'nday8', bear=None))
def a_far(c, t, u, d):
    """Down: the picture opens downward, and there she is."""
    q = at_(t, S0('j3') - .05, .55); k = lerp(.93, .50, q); ln_ = lerp(990, 540, q); a = u * 2.0; lk = (math.sin(a) * 1.0, 0) if t < S0('j3') else (0, 1); tk = talk('j3', t)
    def top(c): himroom(c, t, 1, .46, him=HB(1200), talk=tk, mic=False, front=lambda c: hero(c, 1200, FL8 + 10, HS, pack=False, mood='calm' if t < S0('j3') + .4 else 'shock', look=lk, hands=((-.20, .06), (.20, .06)) if t < S0('j3') else ((-.17, .17), (.17, .17))))
    def bot(c): juneroom(c, t, mic=False, front=lambda c: june8(c, 1200, FL8 + 10, HS, t, mood='happy', look=(0, 1), talk=tk, hands=((-.17, .17), (.10, .24)), facing=1))
    twin8(c, t, top, bot, k, line_=ln_, band=34)
TRIP = path8([(S0('n1i') - .15, 0), (A('n1i', 2), .012), (A('n1i', 8) + .2, .075), (A('n1i', 10) + .1, .155), (A('n1i', 14), .30), (Z('n1i', 15) + .10, .455), (Z('n1i', 15) + .65, .54), (A('n1i', 17), .725), (A('n1i', 20), .80), (Z('n1i', 22), .925), (A('n1i', 26), .985), (S1('n1i') + .5, 1.0), (S1('n1i') + 2, 1.0)])
def a_trip(c, t, u, d):
    k = .9
    def him(c):
        with At(c, 960 - 1200 * k, -CUT8 * k, k): himroom(c, t, 1, .46, him=HB(1200), mic=False, front=lambda c: hero(c, 1200, FL8 + 10, HS, pack=False, look=(0, 1)))
    def her(c):
        wv = .05 * math.sin(t * 10)
        with At(c, 960 - 1200 * k, -CUT8 * k, k): juneroom(c, t, mic=False, front=lambda c: june8(c, 1200, FL8 + 10, HS, t, mood='happy', look=(0, 1), hands=((-.17, .17), (.20, .20 + wv))))
    trip8(c, t, TRIP(t), him, her)
def tally8(c, n, x0=640, y0=60, per=22, s=30, col='8A6A3A', a=1.0):
    """Days scratched into the wall, in fives."""
    i = 0
    for j in range(12):
        for q in range(per // 5):
            for z in range(5):
                if i >= n: return
                x, y = x0 + q * s * 4.6 + z * s * .62, y0 + j * s * 1.75
                if z < 4: ln(c, [(x, y), (x + 3, y + s)], 6, col, a)
                else: ln(c, [(x - s * 2.7, y + s * .8), (x + s * .1, y + s * .2)], 6, col, a)
                i += 1
def a_dark(c, t, u, d):
    n = int(lerp(0, 183, clamp(u / (d - .6)) ** 1.2))
    with Look(c, 760, 500, lin(u, d, 1.35, 1.25)): juneroom(c, t, tod='nnight8', dark=.80, tint=(.07, .045, .21), lamp=.0, view=lambda c: jview(c, t, 'nnight8', bear=None), clock_=-1, cal=None, curtain=0.0, wallextra=lambda c: tally8(c, n, 700, 90), radio_on=.9, holes=[hole(330, 640, 360, .62), hole(980, 330, 560, .34)], sleeper=lambda c: jlie8(c, 0, 0, 52, t, mood='flat' if u < 3.4 else 'sad', look=(.3, -.6), up=.05, blink=bl(t, 1)))
EVERY = [dict(mood='happy'), dict(mood='calm', hat=1), dict(mood='tired_', shades=1), dict(mood='cross'), dict(mood='sleepy', tilt=.35), dict(mood='laugh', shades=.5), dict(mood='flat'), dict(mood='sad', tilt=-.15)]
def a_every(c, t, u, d):
    """Every day the same two words, and nobody."""
    i = min(len(EVERY) - 1, int(u / d * len(EVERY))); q = dict(EVERY[i]); q['mood'] = {'tired_': 'smug'}.get(q['mood'], q['mood']); f = (u / d * len(EVERY)) % 1
    with Look(c, 1040, 470, 1.55): juneroom(c, t, out=False, tod='nnight8', dark=.78, tint=(.07, .045, .21), lamp=0, radio_on=1, clock_=-1, cal=None, holes=[hole(980, 330, 560, .30)], showbed=False, mic=False, view=lambda c: jview(c, t, 'nnight8', bear=None), wallextra=lambda c: tally8(c, 60 + 15 * i, 640, 60))
    X, Y, r = 760, 480 + 14 * (1 - ease(f * 5)), 170; jbust8(c, X, Y, r, t, hands=((-1.1, 3.0), (.85, 1.55)), bends=(1, 1), talk=.9 if f < .55 else 0, **q); mic8(c, X + .85 * r, Y + 1.55 * r - 52, 116, .25, (1090, 900)); label8(c, f'DAY {(3, 21, 48, 77, 102, 139, 164, 183)[i]}', 1500, 170, 66, 1, SUN)
def a_first(c, t, u, d):
    with Look(c, 1040, 470, 1.55): juneroom(c, t, out=False, showbed=False, mic=False, clock_=-1, wallextra=lambda c: tally8(c, 183, 640, 60), cal=None)
    X, Y, r = 760, 470, 180; jbust8(c, X, Y, r, t, hands=((-1.0, 1.75), (.85, 1.55)), bends=(-1, 1), mood='shock' if u < 1.0 else 'happy', look=(.6, .2)); mic8(c, X + .85 * r, Y + 1.55 * r - 52, 120, .25, (1090, 900)); star8(c, 1080, 240, 60 * pop(u, .1)) if u < .8 else None
def a_ask(c, t, u, d):
    talkshot(c, t, 1.62, 1010, 500); X, Y, r = 1420, 470, 178; bust(c, X, Y, r, t, hands=((-.62, 1.35), (1.1, 3.2)), pack=False, mood='calm', look=(-.5, .1), talk=.8 * abs(math.sin(t * 14)) if u < d - .4 else 0, tilt=-.07); mic8(c, X - .62 * r, Y + 1.35 * r - 46, 120, -.2, (980, 830), on=1.0); k = pop(t, A('n1k', 4)); text(c, '?', 1700, 330, 230 * k, SUN, stroke=22) if k > .02 else None
def notebook8(c, x, y, s, rot=0.0, open_=0.0, t=0.0, page=None):
    """June's notes: thick, with a hundred little flags in it."""
    with At(c, x, y, s, rot):
        if open_ < .5:
            R = random.Random(2); [(rr(c, .40, -.52 + .062 * i, .16 + .07 * R.random(), .045, .01), fs(c, ('FFC83A', 'FF6F96', '5CCBDD', '6FC48A', 'FF8A3C')[i % 5], .010)) for i in range(17)]
            rr(c, -.42, -.56, .90, 1.14, .03); fs(c, 'F4F0E6', .020); [ln(c, [(-.38, .50 + .018 * i), (.46, .50 + .018 * i)], .006, 'B9B2A0') for i in range(4)]; rr(c, -.48, -.60, .90, 1.12, .04); fs(c, '3A4A86', .022); rr(c, -.36, -.42, .66, .46, .03); fs(c, 'FFF6E4', .014); text(c, 'HOW TO MAKE', -.03, -.27, .088, INK); text(c, 'IT TO MORNING', -.03, -.16, .088, INK); text(c, 'BY JUNE', -.03, -.03, .070, rgb('E8506A')); rr(c, -.48, -.60, .09, 1.12, .03); fs(c, '27356F', .014)
        else:
            rr(c, -1.02, -.60, 2.04, 1.18, .04); fs(c, '3A4A86', .022); [(rr(c, k * .49 - .47, -.55, .94, 1.08, .02), fs(c, 'FFFBF0', .016)) for k in (-1, 1)]; [ln(c, [(k * .49 - .38, -.24 + .12 * i), (k * .49 + .38, -.24 + .12 * i)], .005, 'B9C6E0') for k in (-1, 1) for i in range(6)]; page(c) if page else None
def a_notes(c, t, u, d):
    th = A('j4', 1) + .35; f = clamp((t - th + .30) / .30); y = lerp(-420, 640, f * f) ; hit = t > th; k = shake(t, th, 14, 8, 44); tk = talk('j4', t)
    with Look(c, 1040, 470 + k, 1.55): juneroom(c, t, out=False, showbed=False, mic=False, clock_=-1, wallextra=lambda c: tally8(c, 183, 640, 60), cal=None)
    X, Y, r = 700, 430 + k, 180; jbust8(c, X, Y, r, t, hands=((-1.1, 3.0), (1.1, 3.0)) if not hit else ((-1.1, 3.0), (1.9, 1.75)), bends=(1, 1), mood='flat' if t < A('j4', 1) - .1 else 'smug', talk=tk, look=(0, 0) if t < A('j4', 1) else (.8, .1))
    c.rectangle(-20, 860 + k, W + 40, 300); fill_stroke(c, rgb('E9A978'), 14)
    if f > 0:
        notebook8(c, 1290, y + (0 if not hit else 0) + k, 560, .05 * (1 - f) - .03, 0, t)
        if hit and t - th < .7: v = (t - th) / .7; [puff(c, 1290 + s * (330 + 260 * v), 930 - 40 * v, 46 + 50 * v, rgb('FFF6E4'), .8 * (1 - v)) for s in (-1, 1)]
SHOTS_A = [(0, o_job), (S0('h2') - .12, o_leave), (A('h2', 7) - .08, o_freezer), (S0('h3') - .10, o_dinners), (S0('h4') - .30, o_sept), (S0('h5') - .22, o_alone), (S0('j0') - .34, o_radio), (S0('title') - .16, o_title), (CS[1], card1), (S0('n1a') - .05, a_contract), (A('n1a', 13) - .12, a_good), (S0('n1b') - .15, a_forty), (A('n1b', 12) - .10, a_board), (S0('n1c') - .10, a_round), (A('n1c', 14) - .08, a_lower), (S0('n1d') - .35, a_gone), (S0('j1') - .50, a_voice), (S0('n1e') - .10, a_say), (S0('j2') - .10, a_oh), (S0('n1f') - .12, a_globe), (S0('n1g') - .15, a_sunset), (A('n1g', 11) - .15, a_june), (S0('n1h') - .15, a_far), (S0('n1i') - .15, a_trip), (S0('n1j') - .15, a_dark), (A('n1j', 12) - .10, a_every), (A('n1j', 22) - .15, a_first), (S0('n1k') - .10, a_ask), (S0('j4') - .15, a_notes)]
