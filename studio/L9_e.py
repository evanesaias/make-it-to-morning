"""Long 9, part 5: the morning, the brass sign, and a hundred years later."""
from L9_d import *

# ---------------- morning ----------------
def blendtod9(c, k, a, b):
    """The same picture in two kinds of light. a, b: functions that draw it."""
    if k < .999: a()
    if k > .001: c.push_group(); b(); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(ease(k))
def longpier9(c, t, tod, x0, x1, y=640, wy=790, foot=1100):
    sea9(c, t, tod, 520, 5, x0=x0 - 1500, x1=x1 + 200); pierside9(c, y, t, tod, x0=x0, x1=x1, foot=foot, bench=False, step=170); sea9(c, t + 2, tod, wy, 8, x0=x0 - 1500, x1=x1 + 200)
def f_todd(c, t, u, d):
    """One mayor, forty people, one cow."""
    q = A('p0', 5) - .05; k = ease((t - q + .1) / (A('p0', 15) - .3 - q)); x = lerp(560, 5330, k); tod = 'pre9'; y = 640
    with light_(tod, .92), Look(c, x, 560, 1.08):
        c.save(); c.translate(x - 960, 0); farview9(c, t, tod, eye=(470 + 14 * k, -40, 48), to=(500 + 14 * k, 200, 40), level=36.9, church=False, hz=430, pier=False); c.restore(); longpier9(c, t, tod, 470, 6900, y)
        hero(c, 300, y + 230, 350, halo=True, hands=((-.20, .06), (.24, -.30)), feet=((-.12, -.05), (.09, -.02)), mood='laugh', look=(.5, -.5)); w = lambda i: 5 * math.sin(t * 9 + i)
        for i in range(39, -1, -1):
            xx = 850 + 114 * i
            if abs(xx - x) < 1150: zed(c, xx + w(i), y - 2 + 6 * (i % 2), 330 * (.96 + .05 * ((i * 7) % 3)), PEOPLE9[(31 + 5 * i) % 48], t, 0.0, look=(-.8, .2), face=-1, lean=.42, hands=((-.28, .14), (-.23, .19)), feet=((-.16, 0), (.06, 0)), mood=('shock', None, 'happy', 'sorry')[i % 4], seed=i)
        if x < 1900: chain_todd9(c, t, 470, y, 0, tod, happy=1.0, hand=(-86, 128)); disc(c, 384, y + 128, 24); fs(c, SKT, 9)
        cx = 850 + 114 * 40 + 330; cow9(c, cx, y + 2, 400, t, face=-1, look=(-.5, .1), grass=False, vests=4) if abs(cx - x) < 1400 else None
        for n in (10, 20, 30, 40): xx = 850 + 114 * (n - 1); (label9(c, str(n), xx, y - 420, 74 if n < 40 else 110, popt(t, q + .2 + (A('p0', 15) - .5 - q) * n / 47, .2), SUN) if abs(xx - x) < 1300 else None)
    vignette(c, .35)
def f_over(c, t, u, d):
    """Todd's overalls will never be the same."""
    q = A('p0', 17) - .1; tod = 'pre9'; y = 850; s = 560; b = .5 + .5 * math.sin(t * 3)
    with light_(tod, .96), Look(c, eas(u, d, 960, 990), 560, eas(u, d, 1.06, 1.14), box=(0, 0, W, H)):
        farview9(c, t, tod, eye=(470, -40, 48), to=(500, 200, 40), level=36.9, church=False, hz=430, pier=False); sea9(c, t, tod, 540, 5); c.rectangle(-60, 740, W + 120, 400); fs(c, 'B98A5C', 12); [line(c, [(x, 746), (960 + (x - 960) * 1.5, 1100)], 6, inkk(), .45) for x in range(-300, 2300, 120)]
        crowdline9(c, t, (110, 260, 1480, 1630, 1790), 762, 330, 31, tod, mood='happy'); X = 1080; sh = (X, y - s * .56)
        todd9(c, X, y + 40, s, t, hat=None, mood='uhoh' if u < 1.0 else 'happy', look=(-.3, .8) if u < 1.0 else (-.7, 0), hands=((-.17, .20), (.17, .20)), blink=bl(t)); [([line(c, sagline((X + k * 58, y - s * .50), (X + k * 190, y + 34), 150 + 12 * math.sin(t * 5 + k)), w_, q_) for w_, q_ in ((40, inkk()), (23, Q('4A78B8')))], disc(c, X + k * 190, y + 34, 17), fs(c, 'FFD35A', 7)) for k in (-1, 1)]
        hero(c, 700, y + 60, 430, halo=True, mood='happy', look=(.7, .3), blink=bl(t, 1)); mabel9(c, 1440, y + 70, 310, t, facing=-1, look=(-.8, .2), mood='laugh')
        k = popt(t, q, .22, 1.7); label9(c, 'IN THE OVERALLS', 860, 250, 86, k, PAPER); (disc(c, 1290, 250, 62 * min(1.1, popt(t, q + .35, .2, 2)) + .01), fill_stroke(c, rgb('E6F6EF'), 9, INK), tick9(c, 1286, 252, 66, 1)) if t > q + .36 else None
    vignette(c, .35)
def f_stop(c, t, u, d):
    """The water comes up to a line that somebody painted a hundred years ago."""
    q = A('p1', 4); q3 = A('p1', 6) - .1; w = lerp(716, 640, ease((t - S0('p1') + .2) / (q - S0('p1') + .3))); w += 5 * math.sin(t * 2.2) * (1 if t < q else math.exp(-(t - q) / .7)); tod = 'pre9'; k = clamp((t - q) / .3)
    with light_(tod, .96), Look(c, 960, 560, eas(u, d, 1.02, 1.12), box=(0, 0, W, H)):
        farview9(c, t, tod, eye=(470, -70, 40), to=(500, 200, 37), level=36.9, church=False, hz=470, pier=False); sea9(c, t, tod, 520, 4); ink = inkk()
        for x in (250, 960, 1670): line(c, [(x, 260), (x, 1100)], 150, ink); line(c, [(x, 260), (x, 1100)], 124, Q('7E5840')); [line(c, [(x + dx, 280), (x + dx + 5, 1080)], 5, ink, .28) for dx in (-34, -4, 30)]
        for x in (250, 960, 1670): c.rectangle(x - 66, 632, 132, 17); fillc(c, 'F6F1E8', .92); [line(c, [(x - 66, 632 + 17 * j), (x + 66, 632 + 17 * j)], 4, ink, .5) for j in (0, 1)]
        for i, (x, col, sk) in enumerate(((470, 'him', 0), (640, 'birdie', 0), (1290, 'todd', 0))):      # legs that hang down
            sw = .16 * math.sin(t * 1.8 + i)
            for dx in (-34, 34): kx, ky = x + dx + 120 * math.sin(sw), 250 + 120 * math.cos(sw); lc = {'him': INK, 'birdie': Q('E8C9A8'), 'todd': Q('4A78B8')}[col]; line(c, [(x + dx, 240), (kx, ky)], 52, ink); line(c, [(x + dx, 240), (kx, ky)], 30, lc if col != 'him' else ink); rr(c, kx - 30, ky - 16, 86, 46, 18); fs(c, {'him': EMBER, 'birdie': 'D9434A', 'todd': '6B4A3A'}[col], 10)
        c.rectangle(-60, 120, W + 120, 110); fs(c, 'B98A5C', 12); [line(c, [(x, 126), (x, 224)], 6, ink, .5) for x in range(60, 1960, 132)]; c.rectangle(-60, 222, W + 120, 44); fs(c, '8A5E40', 10); sea9(c, t, tod, w, 6 * (1 - .7 * k), a=.95)
        kk = popt(t, q3, .22); x = 1130
        if kk > .02: [line(c, P, w_, q_) for w_, q_ in ((28, INK), (12, SUN)) for P in ([(x, 276), (x, w - 10)], [(x - 36, 276), (x + 36, 276)], [(x - 36, w - 8), (x + 36, w - 8)])]; label9(c, '3 FEET', x + 210, 460, 100, kk, SUN)
        label9(c, 'STOP', 960, 800, 100, popt(t, q, .2, 2) * (1 - ease((t - q3 + .1) / .2)), PAPER) if False else None
    vignette(c, .38)
def f_tub(c, t, u, d):
    q = A('p2', 4) - .1; lv = lerp(.80, 1.0, ease(u / 1.5)); ov = ease((u - 1.35) / .4); x, y, s = 960, 760, 1160; hx, hy = x - .462 * s, y - .140 * s; k = ease((t - q) / .8)
    with Look(c, lerp(960, 640, k), lerp(560, 600, k), lerp(1.0, 1.6, k), box=(0, 0, W, H)): tub9(c, t, lv, 1.0, over=ov, bg=('B85A86', '4A2A5E')); kk = popt(t, q, .22, 1.7); label9(c, 'THE LITTLE HOLE', hx + 330, hy + 120, 46, kk, SUN); (line(c, [(hx + 130, hy + 100), (hx + 40, hy + 28)], 15, INK), line(c, [(hx + 130, hy + 100), (hx + 40, hy + 28)], 7, SUN)) if kk > .4 else None
    vignette(c, .3)
def f_rim(c, t, u, d):
    """The same thing, cut open: valley, rim, roofs, pier."""
    tod = 'pre9'; yl = 470; q1, q2 = A('p2', 18) - .1, A('p2', 23) - .1; P = OC[tod]
    with light_(tod, .98), Look(c, eas(u, d, 940, 990), 560, eas(u, d, 1.02, 1.09), box=(0, 0, W, H)):
        sky3(c, tod, 560, t, ((900, 230, 520, 80, 2, 6),)); c.new_path(); c.move_to(-40, 1100); c.line_to(-40, 640); c.line_to(180, 560); c.line_to(1980, 380); c.line_to(1980, 1100); c.close_path(); fillc(c, mix(rgb(P['hill'][0]), rgb(P['sky'][3]), .3))
        c.new_path(); c.move_to(214, yl); c.line_to(1800, yl); c.line_to(1800, 1000); c.line_to(214, 1000); c.close_path(); g = cairo.LinearGradient(0, yl, 0, 960); [g.add_color_stop_rgba(p, *rgb(q), .92) for p, q in ((0, 'F0A48C'), (.35, '9A6294'), (1, '3A2E6A'))]; c.set_source(g); c.fill()
        R = random.Random(8); fl = 930
        for i in range(9): x = 380 + 62 * i + R.uniform(-8, 8); flat_house9(c, x, fl, 64 + 10 * (i % 3), i, tod)
        for i, (n, dx) in enumerate(((1, 0), (2, 1), (3, 2), (5, 3), (6, 4), (8, 5))): x = 960 + 84 * dx; (c.rectangle(x + 9, yl + 10, 74, fl - yl - 10), fs(c, '9A4E3A', 5)) if n in (3, 6) else None; c.rectangle(x, yl + 10, 74, fl - yl - 10); fs(c, 'B5614C', 6); [(rr(c, x + 9 + 15 * a, yl + 46 + 130 * b, 10, 44, 2), fillc(c, '2A3566')) for a in range(4) for b in range(3)]
        x0 = 1500; [(line(c, [(x0 + 12 + 60 * i, yl - 24), (x0 + 12 + 60 * i, fl)], 18, inkk()), line(c, [(x0 + 12 + 60 * i, yl - 24), (x0 + 12 + 60 * i, fl)], 9, Q('7E5840'))) for i in range(5)]; rr(c, x0 - 8, yl - 46, 300, 26, 4); fs(c, 'B98A5C', 7); [folk9(c, x0 + 20 + 30 * i, yl - 44, 92, i * 3 + 1, t, tod, mood='happy') for i in range(8)]
        c.new_path(); c.move_to(-40, 1100); c.line_to(-40, 700); c.curve_to(60, 640, 110, 520, 190, yl + 2); c.curve_to(230, yl + 6, 250, 620, 330, fl); c.line_to(1760, fl); c.curve_to(1810, 800, 1830, 460, 1900, 330); c.line_to(1980, 300); c.line_to(1980, 1100); c.close_path(); fs(c, '6E5A4E', 12); c.save(); c.new_path(); c.move_to(-40, 700); c.curve_to(60, 640, 110, 520, 190, yl + 2); c.set_source_rgb(*Q('7A9A5A')); c.set_line_width(20); c.stroke(); c.restore()
        for i in range(10): v = (t * .9 + i / 10) % 1; xx = lerp(300, -30, v); yy = yl - 2 if xx > 190 else yl + (190 - xx) ** 1.25 * .52; disc(c, xx, yy - 6, 8 + 5 * (i % 3)); fillc(c, 'FFE4CC', .8)
        curve(c, f'M330 {yl - 4} C260 {yl - 6} 210 {yl - 6} 190 {yl - 4} C130 {yl + 40} 70 {yl + 130} -30 {yl + 190}', 22, 'FFC8A8', .85, k=1); line(c, [(300, yl), (1800, yl)], 6, rgb('FFE4CC'), .9)
        k = popt(t, q1 + .2, .22); label9(c, 'THE LITTLE HOLE', 420, 330, 54, k, SUN); (line(c, [(300, 376), (212, yl - 30)], 15, INK), line(c, [(300, 376), (212, yl - 30)], 7, SUN)) if k > .4 else None
        v = ease((t - q2) / .7)
        if v > .01: [line(c, [(200 + 44 * i, yl), (222 + 44 * i, yl)], 9, SUN) for i in range(int(36 * v))]; label9(c, 'THE PIER', 1640, 262, 60, popt(t, q2 + .3, .22), SUN)
    vignette(c, .32)
def row9(c, t, tod, gold, y=770):
    """Everybody at the end of the pier, with the sun in their faces."""
    farview9(c, t, tod, eye=(560, -30, 48), to=(400, 160, 40), level=37, church=False, hz=420, pier=False, stars_=0); sea9(c, t, tod, 520, 5); c.rectangle(-60, y - 40, W + 120, 500); fs(c, 'B98A5C', 12); [line(c, [(x, y - 34), (960 + (x - 960) * 1.6, 1100)], 6, inkk(), .45) for x in range(-400, 2400, 120)]
    m = 'happy' if gold > .4 else None; crowdline9(c, t, [40 + 124 * i for i in range(16)], y - 4, 320, 7, tod, mood=m); cow9(c, 1530, y + 110, 400, t, face=-1, look=(-.1, 0), lid=.46 + .3 * gold); todd9(c, 300, y + 130, 560, t, hat='fire', mood='happy' if gold > .5 else 'calm', look=(0, -.1)); mabel9(c, 1180, y + 150, 330, t, mood='laugh' if gold > .6 else 'wide', look=(0, -.1)); rocker9(c, 640, y + 150, 420, t, .03 * math.sin(t * 1.6), mood='calm' if gold < .5 else 'laugh', look=(0, -.1)); hero(c, 920, y + 160, 470, halo=True, mood='calm' if gold < .55 else 'happy', look=(0, -.1), blink=0)
def f_sun(c, t, u, d):
    """The sun. He turns to gold."""
    k = clamp((t - T_SUN + .1) / 1.7)
    with Look(c, eas(u, d, 940, 925), lerp(600, 560, ease(u / d)), eas(u, d, 1.12, 1.30), box=(0, 0, W, H)):
        def a():
            with light_('pre9', .94): row9(c, t, 'pre9', k)
        def b():
            with light_('sun9', 1.0): row9(c, t, 'sun9', k)
        blendtod9(c, k, a, b)
    c.save(); c.set_operator(cairo.OPERATOR_SCREEN); g = cairo.LinearGradient(0, H, 0, 200); g.add_color_stop_rgba(0, 1, .78, .36, .42 * ease(k)); g.add_color_stop_rgba(1, 1, .7, .3, 0); c.set_source(g); c.paint(); c.restore(); vignette(c, .35 * (1 - .5 * k))
def f_lake(c, t, u, d):
    """Lakeside's got a lake."""
    q = A('p3', 6) - .1; j = clamp((t - A('p3', 9) + .2) / 1.15); tod = 'sun9'; hz = 560
    with light_(tod), Look(c, 960, 560, eas(u, d, 1.0, 1.06), box=(0, 0, W, H)):
        sky3(c, tod, hz, t, ((160, 330, 560, 90, 2, 8), (1200, 250, 640, 100, 5, 6))); sun3(c, 930, hz - 70, 78); c.new_path(); c.move_to(-20, hz + 4); [c.line_to(X_, hz - 44 - 34 * math.sin(X_ / 210 + 1) - 22 * math.sin(X_ / 90)) for X_ in range(-20, 1960, 30)]; c.line_to(1960, hz + 4); c.close_path(); fillc(c, mix(rgb(OC[tod]['hill'][1]), rgb(OC[tod]['sky'][3]), .35)); sea9(c, t, tod, hz, 3); [line(c, [(930 - w, y), (930 + w, y)], 6, rgb('FFFBE4'), .75) for y, w in ((590, 70), (616, 44), (644, 80), (676, 50), (712, 84), (752, 48))]
        x0 = 1130; [(line(c, [(x0 + 36 + 110 * i, 520), (x0 + 36 + 110 * i, 640)], 20, inkk()), line(c, [(x0 + 36 + 110 * i, 520), (x0 + 36 + 110 * i, 640)], 10, Q('7E5840'))) for i in range(8)]; rr(c, x0, 500, 900, 24, 4); fs(c, 'B98A5C', 7); [folk9(c, x0 + 40 + 44 * i, 502, 112, i * 5 + 2, t, tod, mood='happy') for i in range(18)]; hero(c, x0 + 30, 502, 112)
        y = 800 + 8 * math.sin(t * 1.6); c.save(); c.translate(600 - 10 * u, y); c.rotate(-.07 + .02 * math.sin(t * 1.3)); welcome9(c, 0, -20); c.restore(); X, Y = lerp(180, 1050, j), 830 - 560 * 4 * j * (1 - j)
        if 0 < j < 1: trout9(c, X, Y, 270, t, tilt=lerp(-1.0, 1.0, j)); R = random.Random(2); [(disc(c, 180 + R.uniform(-60, 60), 830 - 500 * v_ * R.random() + 900 * v_ * v_, R.uniform(4, 11)), fillc(c, 'FFFBE8', .9)) for v_ in [j * 1.15] for _ in range(22)] if j < .5 else None
        sea9(c, t + 2, tod, 800, 8)
        if j >= 1: v = (t - A('p3', 9) + .2 - 1.15); [(c.new_path(), oval(c, 1050, 850, 60 + 260 * v * (1 - .2 * i), 12 + 44 * v * (1 - .2 * i)), c.set_source_rgba(1, .98, .9, max(0, .8 - v)), c.set_line_width(6), c.stroke()) for i in range(3)]
    vignette(c, .22)
def boat_(c, x, y, s, t, inside=None, n='1'):
    """A rescue boat from the next town."""
    with At(c, x, y + 6 * math.sin(t * 1.9 + x), s, .02 * math.sin(t * 1.6 + x)):
        (inside(c) if inside else None); sv(c, 'M-.62 -.06 C-.40 -.02 .40 -.02 .70 -.14 C.66 .06 .56 .18 .44 .22 L-.50 .22 C-.58 .16 -.62 .06 -.62 -.06 Z'); fs(c, 'FF7A2E', .020); sv(c, 'M-.61 .02 C-.40 .06 .40 .06 .66 -.02 L.62 .08 C.40 .13 -.40 .13 -.59 .10 Z'); fl8(c, 'FFF6E0'); (text(c, 'RESCUE ' + n, -.05, .098, .085, INK) if n else None); rr(c, -.72, -.14, .13, .26, .03); fs(c, '3A4468', .018)
def f_boats(c, t, u, d):
    """This is what it is for."""
    q = A('p4', 7) - .1; tod = 'sun9'; k = ease((t - S0('p4') - .2) / 2.0)
    with light_(tod), Look(c, eas(u, d, 900, 990), 560, eas(u, d, 1.10, 1.02), box=(0, 0, W, H)):
        sky3(c, tod, 520, t, ((160, 330, 560, 90, 2, 8), (1100, 280, 640, 100, 5, 6))); c.new_path(); c.move_to(-20, 524); [c.line_to(X_, 476 - 34 * math.sin(X_ / 210 + 1) - 22 * math.sin(X_ / 90)) for X_ in range(-20, 1960, 30)]; c.line_to(1960, 524); c.close_path(); fillc(c, mix(rgb(OC[tod]['hill'][1]), rgb(OC[tod]['sky'][3]), .35)); longpier9(c, t, tod, 860, 2100, 500, 690); [boat_(c, bx - 40 * u, 600, 190, t, lambda c: [folk9(c, -.3 + .2 * j, .0, .5, j * 3 + int(bx) % 7, t, tod) for j in range(4)], '3') for bx in (420,)]
        crowdline9(c, t, [1010 + 104 * i for i in range(9)], 500, 290, 9, tod, mood='happy'); hero(c, 930, 502, 300, mood='happy', look=(-.3, .8), hands=((-.24, .02), (.15, .19)))
        x1, x2 = lerp(-500, 470, k), lerp(-1300, 1360, ease((t - S0('p4') + .2) / 3.2)); boat_(c, x1, 770, 720, t, lambda c: (rocker9(c, -.10, .10, .50, t, .05 * math.sin(t * 2), mood='laugh', look=(.6, -.3), hands=((-.24, -.50), (.24, -.92 + .04 * math.sin(t * 8)))), folk9(c, .30, .10, .56, 12, t, tod, vest=True, mood='happy')), '1'); sea9(c, t + 2, tod, 850, 8)
        boat_(c, x2, 925, 700, t, lambda c: cow9(c, -.02, .14, .60, t, vests=4, look=(.1, 0)), None); sea9(c, t + 4, tod, 1010, 8)      # her boat has no name: it would sit behind the caption
    vignette(c, .25)
def f_lean(c, t, u, d):
    """He looks where nobody has looked."""
    k = ease((u - .5) / .8); y = 610; tod = 'sun9'; xe = 1090
    with light_(tod), Look(c, eas(u, d, 940, 1010), 560, eas(u, d, 1.04, 1.16), box=(0, 0, W, H)):
        sky3(c, tod, 560, t, ((160, 330, 560, 90, 2, 8), (1100, 280, 640, 100, 5, 6))); c.new_path(); c.move_to(-20, 564); [c.line_to(X_, 516 - 34 * math.sin(X_ / 210 + 1) - 22 * math.sin(X_ / 90)) for X_ in range(-20, 1960, 30)]; c.line_to(1960, 564); c.close_path(); fillc(c, mix(rgb(OC[tod]['hill'][1]), rgb(OC[tod]['sky'][3]), .35)); sea9(c, t, tod, 560, 4); sun3(c, 1610, 500, 70); pierside9(c, y, t, tod, x0=-60, x1=xe, foot=1100, bench=False, step=190); rr(c, xe - 4, y + 2, 13, 62, 4); fs(c, 'F2C14E', 6)
        rocker9(c, 330, y + 2, 380, t, .04 * math.sin(t * 1.6), look=(.8, .1), mood='calm', blink=bl(t)); mabel9(c, 560, y + 2, 300, t, look=(.8, .2), mood='calm'); X = lerp(700, 800, k)
        with At(c, X, y - 26 * k, 1, 1.72 * k): hero(c, 0, 0 + 40 * k, 400, pack=k < .3, mood='calm' if k < .9 else 'shock', look=(.5, .2), feet=((-.08, 0), (.08, 0)), hands=((-.14, .2 - .5 * k), (.14, .19 - .42 * k)))
        sea9(c, t + 2, tod, 960, 8)
    vignette(c, .25)
NAMES9 = ('ADA FINCH', 'TOM ALDER', 'RUTH OKAFOR', 'SAM PELL', 'INEZ MORA', 'JOE TODD', 'MAY LIND', 'HENRY WU', 'BESS (COW)')
def wood9(c, y0=0): c.rectangle(-60, -60, W + 120, H + 120); fl8(c, '9A6E48'); R = random.Random(6); [curve(c, f'M-60 {y} C{W * .3} {y + R.uniform(-22, 22):.0f} {W * .6} {y + R.uniform(-22, 22):.0f} {W + 60} {y + R.uniform(-10, 10):.0f}', R.uniform(3, 9), '6E4A3A', R.uniform(.25, .6)) for y in range(-20, 1120, 34)]; [oval(c, x, y, 34, 15) or fl8(c, '6E4A3A', .6) for x, y in ((210, 300), (1740, 760), (300, 900))]
def engrave9(c, s, x, y, size, a=1.0): 
    if a > .01: c.push_group(); text(c, s, x + 2, y + 4, size, rgb('FFF0B0')); text(c, s, x, y, size, rgb('5A3A14')); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def brass9(c, x, y, w, h, t, shine=0.0):
    rr(c, x - w / 2, y - h / 2, w, h, 22); g = cairo.LinearGradient(x - w / 2, y - h / 2, x + w / 2, y + h / 2); [g.add_color_stop_rgb(p, *Q(q)) for p, q in ((0, 'C8963A'), (.3, 'F2D07A'), (.5, 'D9A84A'), (.75, 'F6DC94'), (1, 'B5822E'))]; c.set_source(g); c.fill_preserve(); c.set_source_rgb(*inkk()); c.set_line_width(13); c.stroke(); rr(c, x - w / 2 + 24, y - h / 2 + 24, w - 48, h - 48, 12); c.set_source_rgb(*Q('8A5E20')); c.set_line_width(5); c.stroke(); [(disc(c, x + sx * (w / 2 - 44), y + sy * (h / 2 - 44), 12), fs(c, 'A87A30', 5)) for sx in (-1, 1) for sy in (-1, 1)]
    if shine > 0: c.save(); rr(c, x - w / 2 + 6, y - h / 2 + 6, w - 12, h - 12, 18); c.clip(); xx = lerp(x - w, x + w, shine); poly(c, [(xx - 60, y - h), (xx + 60, y - h), (xx - 140, y + h), (xx - 260, y + h)]); fillc(c, (1, 1, 1), .45); c.restore()
def f_plate(c, t, u, d):
    """Good. You remembered."""
    w0 = A('p5', 18) - .35; w1, w2 = S0('p6') - .16, A('p6', 1) - .12; z = eas(u, d, 1.0, 1.10); bx, by, bw, bh = 960, 600, 1240, 520; vis = [clamp((t - q) / .42) for q in (w0, w1, w2)]
    with light_('sun9', .98), Look(c, 960, 560, z):
        wood9(c); brass9(c, bx, by, bw, bh, t, clamp((t - w2 - .7) / .8) if t > w2 + .7 else 0); engrave9(c, 'GOOD.', bx, by - 60, 180, vis[1]); engrave9(c, 'YOU REMEMBERED.', bx, by + 110, 128, vis[2]); a = 1 - .55 * vis[0]
        def dirt(c):
            R = random.Random(5); [(oval(c, bx + R.uniform(-.52, .52) * bw, by + R.uniform(-.52, .52) * bh, R.uniform(40, 130), R.uniform(26, 70), R.uniform(-.4, .4)), fillc(c, ('5E6E4A', '6E5A40', '4E6A48', '7A6A50')[i % 4], .85)) for i in range(150)]
            c.set_operator(cairo.OPERATOR_DEST_OUT)
            for j, (v, yy, hh) in enumerate(((vis[0], by - 180, 110), (vis[1], by - 120, 190), (vis[2], by + 70, 330))):
                if v > 0: g = cairo.LinearGradient(bx - 700 + 1400 * v - 60, 0, bx - 700 + 1400 * v + 60, 0); g.add_color_stop_rgba(0, 0, 0, 0, 1); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); rr(c, bx - 760, yy - hh / 2, 1520, hh, hh / 2); c.fill()
            c.set_operator(cairo.OPERATOR_OVER)
        c.push_group(); dirt(c); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(.97)
        for v, yy in ((vis[0], by - 180), (vis[1], by - 110), (vis[2], by + 100)):
            if 0 < v < 1: xx = bx - 640 + 1300 * v; line(c, [(xx + 20, yy + 20), (xx + 330, -200)], 190, inkk()); line(c, [(xx + 20, yy + 20), (xx + 330, -200)], 158, Q(TEAL)); disc(c, xx, yy + 30, 92); fs(c, EMBER, 16); [(disc(c, xx + R_.uniform(-140, 60), yy + R_.uniform(-30, 130), R_.uniform(5, 14)), fillc(c, '6E6A4A', .7)) for R_ in [random.Random(int(v * 12))] for _ in range(12)]
        head(c, 960, 92 - 30 * (1 - ease(u / .5)), 210, mood='calm' if t < w1 else 'shock' if t < w2 + .5 else 'happy', look=(.1 * math.sin(t), -.6), tilt=math.pi + .03 * math.sin(t * 1.4), blink=bl(t))
    vignette(c, .35)
def f_names(c, t, u, d):
    """Nine names. The first one is her mama's."""
    q = A('p7', 7) - .2; k = ease((t - q) / .7); X = lambda i: 520 + 440 * (i % 3); Y = lambda i: 470 + 150 * (i // 3)
    with light_('sun9', .98), Look(c, lerp(960, 700, k), lerp(580, 520, k), lerp(1.04, 1.62, k), box=(0, 0, W, H)):
        wood9(c); brass9(c, 960, 560, 1500, 860, t); engrave9(c, 'YOU REMEMBERED.', 960, 300, 100); line(c, [(420, 350), (1500, 350)], 5, Q('8A5E20')); [engrave9(c, n, X(i), Y(i), 62, ease((u - .25 - .10 * i) / .25)) for i, n in enumerate(NAMES9)]
        if t > q: hx, hy = lerp(1100, X(0) + 150, k), lerp(1300, Y(0) + 40, k); line(c, [(hx + 60, hy + 70), (hx + 560, hy + 640)], 170, inkk()); line(c, [(hx + 60, hy + 70), (hx + 560, hy + 640)], 142, Q('9A86CE')); disc(c, hx + 30, hy + 44, 58); fs(c, SKB, 11); line(c, [(hx + 10, hy + 20), (hx - 40, hy - 12)], 44, inkk()); line(c, [(hx + 10, hy + 20), (hx - 40, hy - 12)], 26, Q(SKB)); [line(c, [(hx + 6 + 22 * i, hy + 6), (hx + 14 + 22 * i, hy + 26)], 5, Q('C98E78'), .7) for i in range(3)]
    vignette(c, .35)
def f_mama(c, t, u, d):
    """I told them, Mama."""
    q = A('b8', 3); q2 = A('b8', 4)
    with light_('sun9', 1.0), Look(c, 960, 560, eas(u, d, 1.0, 1.15)):
        sky3(c, 'sun9', 600, t, ((160, 330, 560, 90, 2, 8), (1200, 280, 640, 100, 5, 6))); sun3(c, 1560, 470, 84); sea9(c, t, 'sun9', 600, 4); [line(c, [(1560 - w, y), (1560 + w, y)], 6, rgb('FFFBE4'), .7) for y, w in ((632, 70), (660, 44), (694, 80), (736, 54), (786, 90))]
        bust(c, 500, 690, 150, t, halo=True, mood='calm' if t < q2 else 'happy', look=(.7, -.1), blink=bl(t)); bust9(c, 1420, 720, 128, 'mabel', t, mood='calm' if t < q2 else 'happy', look=(-.7, -.2)); bust9(c, 960, 500, 205, 'birdie', t, mood='tears' if t < S1('b8') + .25 else 'laugh', talk=talk('b8', t), look=(.1, .7) if t < q else (.25, -.5), blink=1.0 if S1('b8') + .1 < t < S1('b8') + .26 else 0, tilt=.02 * math.sin(t * 1.1))
        v = clamp((t - q2 - .2) / 1.6)
        if v > 0: x, y = 960 + 205 * .54 - 6, 500 + 205 * .30 + 130 * v; drop9(c, x, y, 26, 1)
    c.save(); c.set_operator(cairo.OPERATOR_SCREEN); g = cairo.LinearGradient(W, 0, 500, 600); g.add_color_stop_rgba(0, 1, .82, .42, .34); g.add_color_stop_rgba(1, 1, .7, .3, 0); c.set_source(g); c.paint(); c.restore(); vignette(c, .22); fade_out(c, u, d, .4, (1, .93, .78))

# ---------------- spring ----------------
def g_spring(c, t, u, d):
    """Then the plug lets go."""
    q = A('e1', 9) - .35; k = clamp((t - q) / 1.5); lv = 37 * (1 - ease(k)); tod = 'day9'
    with light_(tod): cam = mixcam(((-430, -640, 360), (40, 0, 20), 42), ((-360, -560, 290), (30, 0, 14), 42), ease(u / d)); town9(c, cam, lv, tod, t, church=False, hide=('home',) if lv > .3 else (), trees=True, clouds=((300, 60, 420, 80, 3, 20),), extras=[] if k > .55 else [(None, bx + 7 * u, by, lv, lambda c, x, y, q, j=j: (sv(c, f'M{x - 9 * q} {y - 3 * q} L{x + 9 * q} {y - 3 * q} L{x + 6 * q} {y + 1 * q} L{x - 7 * q} {y + 1 * q} Z'), fs(c, 'B9835A', 1.0 * q), poly(c, [(x + .5 * q, y - 4 * q), (x + .5 * q, y - 24 * q), (x + 9 * q, y - 6 * q)]), fs(c, ('FFFDF6', 'FF7A2E', 'F2C14E')[j], 1.0 * q), poly(c, [(x - 1 * q, y - 4 * q), (x - 1 * q, y - 19 * q), (x - 7 * q, y - 6 * q)]), fs(c, 'FFFDF6', 1.0 * q))) for j, (bx, by) in enumerate(((-190, -130), (-40, -230), (120, -120)))])
    if 0 < k < 1: 
        with At(c, 430, 380, 1): [(c.new_path(), c.arc(0, 0, 60 + 46 * i, t * 9 + i, t * 9 + i + 2.6), c.set_source_rgba(1, 1, 1, .75 * math.sin(math.pi * k)), c.set_line_width(13), c.stroke()) for i in range(5)]
        label9(c, 'GLUG GLUG GLUG', 430, 680, 62, popt(k, .02, .1) * (1 - ease((k - .8) / .2)), PAPER, rgb('2E6FC4'), rot=-.05)
    fade_in(c, u, .35, (1, .93, .78)); vignette(c, .2)
def g_fix(c, t, u, d):
    """Line four gets a road. Line five gets something new."""
    q4, q5 = A('e1', 16) - .1, A('e1', 22) - .15; k = ease((t - q5 + .35) / .7); X = lerp(960, 960 + 1060, k); s4 = clamp((t - q4 - .15) / 1.1); e4 = clamp((t - q4 + .55) / .5); e5 = clamp((t - q5 - .15) / .7)
    with light_('day9'):
        c.save(); c.translate(-((X - 960) % W), 0); asphalt9(c); c.translate(W, 0); asphalt9(c); c.restore()
        with Look(c, X, 540, 1.0):
            for x, n in ((960, '4'), (2020, '5')): dusty(c, lambda c: (chsign(c, n, x, 960, 190, CYEL), cl(c, [(x - 420, 90), (x + 420, 90), (x + 420, 780), (x - 420, 780), (x - 420, 90)], 12, CHALK)), 1, 4)
            def pic(f, x, a, s=1.0): (dusty(c, lambda c: (c.translate(x, 440), c.scale(270, 270), f(c, t if s >= 1 else 0, s, .056)), a, 4) if a > .01 else None)
            pic(ctoad, 960, 1 - e4 * .94); pic(cpier, 960, 1, s4) if s4 > 0 else None; pic(chome, 2020, 1 - e5 * .97)
            for v, x in ((e4, 960), (e5, 2020)):
                if 0 < v < 1: xx, yy = x + 260 * math.sin(v * 22), 230 + 480 * v; disc(c, xx, yy, 74); fs(c, SKM, 13); line(c, [(xx + 46, yy + 56), (xx + 420, yy + 760)], 160, INK); line(c, [(xx + 46, yy + 56), (xx + 420, yy + 760)], 128, Q('F6C93A')); rr(c, xx - 90, yy + 20, 170, 80, 26); fs(c, 'FFD35A', 11)
            if 0 < s4 < 1: xx, yy = lerp(720, 1190, (s4 * 3) % 1), lerp(430, 600, s4); line(c, [(xx, yy), (xx + 50, yy + 40)], 28, INK); line(c, [(xx, yy), (xx + 50, yy + 40)], 16, CHALK); disc(c, xx + 92, yy + 74, 62); fs(c, SKM, 13); line(c, [(xx + 130, yy + 120), (xx + 480, yy + 760)], 160, INK); line(c, [(xx + 130, yy + 120), (xx + 480, yy + 760)], 128, Q('F6C93A'))
    vignette(c, .2)
def g_moon(c, t, u, d):
    """The new line."""
    s = clamp((t - S0('k7') + .1) / 1.25); wk = max(0, t - S0('k7') - 1.2); x = 820 + 110 * wk
    with light_('day9'), Look(c, 960, 540, eas(u, d, 1.0, 1.05)):
        asphalt9(c); dusty(c, lambda c: (cl(c, [(140, 905), (1780, 905)], 12, CHALK, clamp(s * 1.4)), [chsign(c, '*', 260 + 280 * i, 250 + 90 * (i % 2), 130, CYEL) for i in range(6) if s > .2 + .12 * i]), 1, 5); dusty(c, lambda c: (c.translate(x, 560), c.scale(390, 390), cmoon(c, t if s >= 1 else 0, s, .055)), 1, 4)
        if s < 1: a = s * 9; xx, yy = 820 + 210 * math.cos(a) - 60, 520 + 230 * math.sin(a * 1.3); line(c, [(xx, yy), (xx + 50, yy + 40)], 28, INK); line(c, [(xx, yy), (xx + 50, yy + 40)], 16, CYEL); disc(c, xx + 92, yy + 74, 62); fs(c, SKM, 13); line(c, [(xx + 130, yy + 120), (xx + 480, yy + 760)], 160, INK); line(c, [(xx + 130, yy + 120), (xx + 480, yy + 760)], 128, Q('F6C93A'))
    vignette(c, .2)
def g_you(c, t, u, d):
    """He looks at it for a long time."""
    q = u > 1.1
    with light_('day9'), Look(c, 960, 560, eas(u, d, 1.06, 1.16), box=(0, 0, W, H)):
        street9(c, t, first=0, n=3, x0=-300); c.save(); c.translate(590, 862); c.scale(1, .34); dusty(c, lambda c: (c.scale(270, 270), cmoon(c, 0, 1, .066)), 1, 4); c.restore(); [kidhop9(c, 1180, 836, 110, (u / .5 + o) % 7.4, 260, k, t) for k, o in ((3, 0), (1, 3.4))]
        hero(c, 880, 900, 520, mood='happy' if q else 'calm', look=(-.6, .9) if not q else (.0, .1), hands=((-.10, .10), (.10, .10)) if q else None, tilt=.05 * math.sin(t * 2.2) if q else 0, blink=0); mabel9(c, 1150, 905, 320, t, facing=-1, look=(-.8, -.5), mood='laugh')
    vignette(c, .22)
def g_tell(c, t, u, d):
    """So we do. Every Sunday."""
    q = A('e2', 19) - .1; tod = 'gold9'
    with light_(tod), Look(c, eas(u, d, 940, 960), 560, eas(u, d, 1.0, 1.07), box=(0, 0, W, H)):
        porch9(c, t, tod, lit=1, mood='calm', talk=.6 * abs(math.sin(t * 6.3)) if t < q else 0, look=(.3, .3), hands=((-.24, -.50), (.26, -.74 + .05 * math.sin(t * 5)))); hero(c, 1180, 806, 400, facing=-1, mood='happy', look=(-.6, .3), hands=((-.24, -.16 + .04 * math.sin(t * 6)), (.12, .14)))
        k = popt(t, q, .24, 1.6)
        if k > .02: 
            with At(c, 1610, 330, k, .02 * math.sin(t * 2)): line(c, [(-120, -200), (-90, -84)], 9, INK); line(c, [(120, -200), (90, -84)], 9, INK); rr(c, -230, -90, 460, 200, 22); fs(c, 'FFF6E0', 11); text(c, 'EVERY', 0, -6, 84, INK); text(c, 'SUNDAY', 0, 82, 92, Q('D9434A'))
        for i, (x, kid) in enumerate(((760, 1), (930, 3), (1100, 0), (1290, 4), (1460, 2))): mabel9(c, x, 1010 + 6 * (i % 2), 300, t, kid=kid, crouch=.55, look=((900 - x) / 700, -.9), mood='laugh' if t > q else 'calm', up=.02 * abs(math.sin(t * 3 + i)))
        cow9(c, 1730, 1030, 380, t, face=-1, look=(-.7, -.3))
    screen(c, 880, 420, 700, 'FFC46A', .22); vignette(c, .28)

# ---------------- a hundred years later ----------------
FT = 'fut9'
def moonbase9(c, x, y, r, t):
    """The moon has got lights now."""
    glow(c, x, y, r * 2.4, rgb('FFE9C8'), .35); disc(c, x, y, r); fillc(c, 'FBF1E4', .96); [(disc(c, x + a * r, y + b * r, q * r), fillc(c, 'E2CDBE', .9)) for a, b, q in ((-.3, -.25, .2), (.35, .1, .16), (-.1, .45, .24), (.2, -.5, .1))]; R = random.Random(3); [(disc(c, x + R.uniform(-.62, .62) * r, y + R.uniform(-.55, .62) * r, 3.4), fillc(c, ('FF9A3C', '4FC0D8', 'FFFFFF')[i % 3], .55 + .45 * math.sin(t * R.uniform(1, 4) + i))) for i in range(26)]
def pod9(c, x, y, s, t):
    """A harvester that floats."""
    with At(c, x, y + 8 * math.sin(t * 1.6), s): soft(c, 0, .62, .6, .10, rgb('FFE9A8'), .5); rr(c, -.52, -.20, 1.04, .40, .20); fs(c, 'F2F6FA', .030); sv(c, 'M-.10 -.20 C-.06 -.48 .34 -.48 .40 -.18 Z'); fs(c, '7AD4E8', .030); rr(c, -.44, .16, .88, .10, .05); fs(c, '4FC0B0', .026); [(disc(c, -.32 + .21 * i, .21, .026), fillc(c, 'FFE9A8', .5 + .5 * math.sin(t * 6 + i))) for i in range(4)]
def g_corn(c, t, u, d):
    with light_(FT), Look(c, eas(u, d, 900, 1000), 560, eas(u, d, 1.04, 1.10), box=(0, 0, W, H)):
        sky3(c, FT, 700, t, ((100, 330, 520, 70, 2, 6), (1050, 420, 700, 70, 5, 5))); moonbase9(c, 1450, 250, 118, t); c.new_path(); c.move_to(-20, 720); [c.line_to(X_, 640 - 40 * math.sin(X_ / 260 + 1) - 24 * math.sin(X_ / 110)) for X_ in range(-20, 1960, 30)]; c.line_to(1960, 720); c.close_path(); fillc(c, OC[FT]['hill'][0]); c.rectangle(-40, 700, W + 80, 460); fillc(c, OC[FT]['corn2'])
        x0 = 560; [(line(c, [(x0 + 30 + 84 * i, 600), (x0 + 30 + 84 * i, 760)], 16, inkk()), line(c, [(x0 + 30 + 84 * i, 600), (x0 + 30 + 84 * i, 760)], 8, Q('6E4A3A'))) for i in range(10)]; rr(c, x0, 584, 850, 20, 4); fs(c, 'A67A52', 6); cornfield9(c, 800, t, FT, 2, 96, step=34); pod9(c, 340 + 46 * u, 700, 190, t); cornfield9(c, 930, t, FT, 5, 170); cornfield9(c, 1090, t, FT, 7, 270, step=60)
    k = popt(u, .30, .24, 1.6); label9(c, '100 YEARS LATER', 560, 240, 92, k * (1 - ease((u - 3.4) / .25)), SUN); fade_in(c, u, .3); vignette(c, .28)
def g_porch(c, t, u, d):
    with light_(FT), Look(c, eas(u, d, 900, 980), 540, 1.08, box=(-80, 0, 2000, H)):
        sky3(c, FT, 880, t, ((100, 300, 520, 70, 2, 5), (900, 200, 700, 70, 5, 4))); moonbase9(c, 380, 230, 92, t); c.rectangle(-100, 860, W + 200, 300); fillc(c, OC[FT]['corn2']); cornfield9(c, 940, t, FT, 2, 120); pierside9(c, 470, t, FT, x1=1560, foot=1060, bench=False); [seat9(c, k, x, 470, 300, 1, t=t, mood='laugh' if k == 6 else 'calm', look=(.4, -.1), blink=bl(t, x)) for x, k in ((1500, 5), (1330, 6), (1190, 7))]
        rr(c, 700, 250, 420, 130, 14); fs(c, 'F2F6FA', 10); text(c, 'OLD PORCH', 910, 312, 58, INK); text(c, 'NO HOUSE', 910, 362, 40, Q('D9434A')); [line(c, [(x, 380), (x, 474)], 18, inkk()) or line(c, [(x, 380), (x, 474)], 8, Q('A9B4C6')) for x in (780, 1040)]; cornfield9(c, 1080, t, FT, 3, 190)
    vignette(c, .28)
def spoon9(c, x, y, s, t, base=True):
    """A giant spoon in a honeycomb. Ten feet of it."""
    with At(c, x, y, s):
        rr(c, -.42, -.02, .84, .20, .02); fs(c, 'B9A89A', .020); rr(c, -.48, .14, .96, .08, .02); fs(c, 'A29286', .020)
        with At(c, .10, -.30, 1, .40): line(c, [(0, .10), (0, -.52)], .115, inkk()); line(c, [(0, .10), (0, -.52)], .078, Q('D3DCE8')); line(c, [(-.014, .06), (-.014, -.48)], .016, (1, 1, 1), .7); oval(c, 0, -.66, .150, .215); fs(c, 'D3DCE8', .022); oval(c, 0, -.655, .102, .158); fs(c, 'A9B4C6', .012); oval(c, -.045, -.70, .028, .070, .2); fillc(c, (1, 1, 1), .75)
        R_ = .155; H_ = [(0, -.20), (.268, -.20), (-.268, -.20), (.134, -.43), (-.134, -.43)]
        for i, (hx, hy) in enumerate(H_): poly(c, [(hx + R_ * math.cos(math.pi / 6 + j * math.pi / 3), hy + R_ * math.sin(math.pi / 6 + j * math.pi / 3)) for j in range(6)]); fs(c, 'F2A62E', .022); poly(c, [(hx + R_ * .68 * math.cos(math.pi / 6 + j * math.pi / 3), hy + R_ * .68 * math.sin(math.pi / 6 + j * math.pi / 3)) for j in range(6)]); fs(c, ('FFC83A', 'E88A1E', 'FFC83A', 'E88A1E', 'FFC83A')[i], .012)
        for dx, L_ in ((-.30, .10), (.12, .15), (.33, .07)): line(c, [(dx, -.09), (dx, -.09 + L_)], .046, inkk()); line(c, [(dx, -.09), (dx, -.09 + L_)], .026, Q('FFC83A'))
def futkid9(c, x, y, s, t, kid, **k): return mabel9(c, x, y, s, t, kid=kid, **k)
def g_spoon(c, t, u, d):
    q, r = A('e3', 30) - .1, A('e3', 33) - .1; z = 1.0 if t < q else 1.5 if t < r else 1.06; y = 540 if t < q else 520 if t < r else 560
    with light_(FT), Look(c, 960, y, z + .03 * u, box=(0, -200, W, H)):
        c.save(); c.translate(0, -200); vgrad(c, [(0, OC[FT]['sky'][0]), (1, OC[FT]['sky'][0])], 0, 220, W, 220); c.restore(); street9(c, t, FT, first=0, n=3, x0=-330); P = sagline((60, 120), (1860, 120), 60, 26); line(c, P, 5, INK); [(poly(c, [(a[0], a[1]), (b[0], b[1]), ((a[0] + b[0]) / 2, a[1] + 54)]), fs(c, ('F2C14E', 'D3DCE8', 'F2A62E')[i % 3], 5)) for i, (a, b) in enumerate(zip(P, P[1:]))]
        spoon9(c, 960, 850, 660, t); futkid9(c, 420, 935, 320, t, 5, look=(.8, -.8) if t < r else (.7, 0), mood='calm' if t < r else 'laugh', hands=None if t < r else ((-.24, .02), (.24, .02))); futkid9(c, 1300, 940, 300, t, 7, look=(-.7, -.8), facing=-1, mood='wide'); zed(c, 1530, 930, 390, PEOPLE9[17], t, 0.0, look=(-.7, -.2), hands=((-.24, .02), (.24, .02)) if t >= r else None, face=-1)
    vignette(c, .25)
def g_kids(c, t, u, d):
    with light_(FT), Look(c, 960, 560, eas(u, d, 1.04, 1.12), box=(0, 0, W, H)):
        street9(c, t, FT, first=0, n=3, x0=-300); flatcourt9(c, 250, 884, 200); p = u / .55 + 2.2; [kidhop9(c, 250, 896, 200, (p + o) % 8, 380, k, t) for k, o in ((5, 0), (6, 5.0), (7, 2.6))]; [futkid9(c, x, 960, 300, t, k, mood='laugh', look=(-.6, 0), facing=-1, hands=((-.08, -.02), (.08, -.02 + .10 * abs(math.sin(t * 5.4))))) for x, k in ((1850, 4),)]
    vignette(c, .25)
def g_lady(c, t, u, d):
    with light_(FT), Look(c, eas(u, d, 930, 905), eas(u, d, 560, 520), eas(u, d, 1.05, 1.42), box=(0, 0, W, H)): porch9(c, t, FT, who='mabel', mood='sing' if t < A('e4', 6) else 'calm', talk=.5 + .5 * math.sin(t * 9) if t < A('e4', 6) else 0, look=(.5, 0), blink=bl(t, .6), hands=((-.24, -.50), (.13 + .02 * math.sin(t * 5), -.58))); label9(c, '108', 1110, 300, 74, popt(t, A('e4', 10)), SUN)
    vignette(c, .22)
def g_wrong(c, t, u, d): a_wrong(c, t, u, d, 'mabel', 5, 'o1', 'y1', 'SPOON!', FT)
def g_drop(c, t, u, d):
    """The same drop."""
    w = ease((u - .5) / 1.3)
    with light_(FT, 1 - .30 * w), Look(c, 960, 540, eas(u, d, 1.0, 1.05)):
        asphalt9(c, wet=.8 * w); dusty(c, lambda c: (c.translate(960, 500), c.scale(330, 330), cspoon(c, 0, 1, .058)), 1 - .3 * w); R = random.Random(2)
        for i in range(44):
            a = .30 + 1.7 * R.random() ** .7
            if u > (a if i else .16): x, y = (1010, 330) if i == 0 else (R.uniform(0, W), R.uniform(0, H)); v = clamp((u - (a if i else .16)) / .12); r = R.uniform(16, 34) * (1.6 if i == 0 else 1); oval(c, x, y, r * v * 1.2, r * v); fillc(c, '2A3048', .55); [line(c, [(x + r * 1.3 * math.cos(b), y + r * 1.3 * math.sin(b)), (x + r * (1.4 + .5 * v) * math.cos(b), y + r * (1.4 + .5 * v) * math.sin(b))], 5, rgb('CFE4FF'), .8 * (1 - clamp((u - (a if i else .16)) / .3))) for b in [k * math.pi / 4 for k in range(8)]]
        raindots9(c, t, int(60 * w))
    vignette(c, .3 + .2 * w)
def g_up(c, t, u, d):
    """She looks up. She knows."""
    k = ease((u - .25) / .4)
    with light_(FT, .84), Look(c, 885, 460, eas(u, d, 1.55, 1.72), box=(0, 0, W, H)): porch9(c, t, FT, who='mabel', mood='calm' if u < .25 else 'gasp' if u < 1.0 else 'smug', look=(.5 * k, -1.0 * k), blink=0, rock=0)
    storm9(c, t, .34); vignette(c, .42)
MOO2 = S1('e5') + 2.35
def g_cow(c, t, u, d):
    """Somebody is already up there."""
    mo = math.sin(math.pi * clamp((t - MOO2) / .95)); q = MOO2 - .3; z = eas(u, d, 1.0, 1.12)
    with light_(FT, .86), Look(c, 960, 520, z, box=(0, 0, W, H)):
        sky3(c, FT, 760, t, ((100, 420, 620, 110, 2, 7), (980, 330, 800, 120, 5, 6))); moonbase9(c, 300, 250, 80, t); [flat_house9(c, x, 800, s, i, FT) for x, s, i in ((170, 260, 2), (1790, 280, 5), (430, 190, 7), (1560, 190, 4))]; c.rectangle(-40, 790, W + 80, 400); fillc(c, OC[FT]['floor']); gable9(c, t, FT, ay=520, k=.56); rr(c, 890, 860, 140, 200, 10); fs(c, '4C6A86', 11); [(rr(c, x, 800, 150, 130, 8), fs(c, 'FFD98A', 10), line(c, [(x + 75, 804), (x + 75, 926)], 7, inkk())) for x in (590, 1180)]; cow9(c, 960, 522, 360, t, look=(0, .15), blink=bl(t, 1), moo=mo, chew=1 - mo, legs=ridgelegs9(360, 2, .56))
        moo9(c, 1500, 236, popt(t, MOO2, .2, 2), .08)
    storm9(c, t, .42); vignette(c, .42); (c.set_source_rgb(.02, .02, .05), c.paint()) if t > TOTAL - .10 else None

NOHUD = {'f_plate', 'f_names', 'f_tub', 'f_rim', 'g_spring', 'g_fix', 'g_moon', 'g_you', 'g_tell', 'g_corn', 'g_porch', 'g_spoon', 'g_kids', 'g_lady', 'g_wrong', 'g_drop', 'g_up', 'g_cow'}
FACTS = [(A('p2', 17), S1('p2') + .4, 'U.S. Geological Survey')]
SHOTS_E = [(CS[5], f_todd), (A('p0', 15) - .12, f_over), (S0('p1') - .12, f_stop), (S0('p2') - .12, f_tub), (A('p2', 15) - .12, f_rim), (S0('p3') - .14, f_sun), (A('p3', 6) - .20, f_lake), (S0('p4') - .12, f_boats), (S0('p5') - .12, f_lean), (A('p5', 9) - .12, f_plate), (S0('p7') - .12, f_names), (S0('b8') - .14, f_mama),
           (CS[6], g_spring), (A('e1', 13) - .12, g_fix), (S0('k7') + .10, g_moon), (S0('e2') - .12, g_you), (A('e2', 7) - .12, g_tell), (CS[7], g_corn), (A('e3', 13) - .12, g_porch), (A('e3', 20) - .12, g_spoon), (S0('k8') + .06, g_kids), (S0('e4') - .10, g_lady), (S0('o1') + .12, g_wrong), (S0('e5') - .12, g_drop), (S1('e5') + .10, g_up), (S1('e5') + 1.35, g_cow)]
