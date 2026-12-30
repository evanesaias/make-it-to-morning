"""Long 10, part 2: February 29, which is closed until 2028, and February 30, which was open once, in Sweden, in 1712 (all of it an old engraving, only the train and who came with it have colours)."""
from L10_a import *
NOHUD = {'b_card', 's_card'}
def boxcard10(c, t, u, n, bg, nxt=None, prev=None, zoom=1.0, ink=None, white=False, train=True):
    """The next empty box, as big as the picture. Wren writes the number. bg(c): the world in it (1920 x 1080). prev: the one before, on the left."""
    k = ease(ramp(u, CARD + .15, CARD + 1.15)); z = lerp(.60, 1.0, k) if zoom else 1.0; cx = lerp(1060, 960, k); c.rectangle(0, 0, W, H); fillc(c, 'F4EAD4')
    with At(c, W / 2, H / 2, z):
        c.translate(-960 + (960 - cx) * .0, -540); m = lerp(26, 0, k); gutter = 26
        for off, f in ((-1, prev), (1, None)):
            X = off * (W + gutter); c.save(); c.rectangle(X, 0, W, H); c.clip(); c.translate(X, 0); (f(c) if f else (c.rectangle(0, 0, W, H), fillc(c, 'FBF3E2'))); c.restore(); c.rectangle(X, 0, W, H); c.set_source_rgb(*rgb('C9BBA6')); c.set_line_width(gutter); c.stroke()
        c.save(); c.rectangle(0, 0, W, H); c.clip(); a = ease(ramp(u, .30, .95)); c.rectangle(0, 0, W, H); fillc(c, 'FBF3E2'); c.push_group(); bg(c); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a); c.restore(); c.rectangle(0, 0, W, H); c.set_source_rgb(*rgb('C9BBA6')); c.set_line_width(gutter * (1 - k) + .01); c.stroke()
        show = ramp(u, .10, .85); col = rgb(ink or '4A4A72'); al = 1 - ramp(u, CARD + .75, CARD + 1.15); x0, y0, h = 150, 130, 420
        if al > .01: tip = num10(c, str(n), x0, y0, h, show, mix(col, rgb('FFF6E9'), a) if white else col, .13, al); (pencil10(c, tip[0], tip[1], 620, .5 + .04 * math.sin(t * 30)) if tip and show < 1 else pencil10(c, x0 + 700 + 1500 * ramp(u, .95, 1.3), y0 + 420 - 900 * ramp(u, .95, 1.3), 620, .5) if u < 1.3 else None)
def b_card(c, t, u, d):
    def bg(c):
        with light_('shut10', .94): shutland10(c, t, 0, lambda c: train10(c, 700 + 90 * u, 838, .8, t, 4))
    boxcard10(c, t, u, 29, bg, prev=lambda c: evening_small(c, t))
def evening_small(c, t):
    with light_('dep10', .94): evening10(c, t, None, sign=False, front=False)
def b_closed(c, t, u, d):
    with light_('shut10', .95), Look(c, eas(u, d, 960, 1000), 560, eas(u, d, 1.01, 1.07), box=(0, 0, W, H)):
        shutland10(c, t, 40, None, sun=False, items=False); [sheet10(c, x, 745, w, h, k, i, t, lw=8) for i, (x, w, h, k) in enumerate(((130, 240, 270, 'tree'), (1840, 250, 260, 'tree')))]
        rr(c, 500, 420, 900, 420, 10); fs(c, 'C9CEDD', 13); poly(c, [(430, 440), (950, 220), (1470, 440)]); fs(c, '8E96B4', 13); [(rr(c, x, 520, 170, 200, 8), fs(c, '6E7694', 10), [line(c, [(x + 8, 540 + 24 * j), (x + 162, 540 + 24 * j)], 6, inkk(), .5) for j in range(8)]) for x in (560, 1170)]; rr(c, 810, 500, 280, 340, 8); fs(c, '6E7694', 11); [line(c, [(818, 524 + 26 * j), (1082, 524 + 26 * j)], 6, inkk(), .5) for j in range(12)]
        clock_ = 372; clockface10(c, 950, 350, 56, clock_, lit=0); sheet10(c, 950, 420, 170, 150, 'post', 5, t, 'E6E9F2', 7) if u > 99 else None; c.rectangle(-60, 878, W + 120, 14); fl8(c, 'B4BACC')
        s = .05 * math.sin(t * 2.2) * (1 if u > .4 else 0); k = popt(t, A('n1a', 5) - .10, .28, 1.4)
        with At(c, 950, 470, max(.02, k), s): line(c, [(-170, 0), (0, -60), (170, 0)], 8, inkk()); rr(c, -290, 0, 580, 250, 20); fs(c, 'E8503A', 14); text(c, 'CLOSED', 0, 128, 136, Q('FFF6E9')); text(c, 'BACK IN 2028', 0, 212, 70, Q('FFD98A'))
def b_sheets(c, t, u, d):
    with light_('shut10', .95): dx = 520 * u / d * 1.6; shutland10(c, t, dx, lambda c: train10(c, 900 + 40 * u, 838, .74, t, 4), sun=False); [sheet10(c, x - dx * 1.5, 1040, w, h, k, i + 20, t) for i, (x, w, h, k) in enumerate(((420, 250, 210, 'post'), (1150, 430, 300, 'cow'), (2000, 260, 330, 'tree'), (2700, 420, 280, 'cow')))]
def b_sun(c, t, u, d):
    with light_('shut10', .97), Look(c, 960, eas(u, d, 500, 440), eas(u, d, 1.15, 1.40), box=(0, 0, W, H)): shutsky10(c, t, None); c.rectangle(-400, 760, 3000, 900); fl8(c, 'B4BACC'); hills10(c, 'shut10', 700, 44, 5, Q('9AA3BC'), -400, 2600); sunsheet10(c, 960, 400, 190, t); cloudbank(c, 340, 280, 330, 70, Q('C9CEDD'), 1.0, 2); cloudbank(c, 1260, 560, 360, 70, Q('C9CEDD'), 1.0, 4)
NIGHTBG = ((0, '241C52'), (1, '4A3A86'))
def pieclock10(c, x, y, r, q, t=0.0, lab=True, wob=0.0, col='FFC23D'):
    """A day as a round thing that is filled quarter by quarter. q: 0 to 4."""
    disc(c, x, y, r); fs(c, '2E2660', r * .06)
    for i in range(4):
        k = clamp(q - i)
        if k > 0: a = -math.pi / 2 + i * math.pi / 2; o = r * .5 * (1 - out_back(k, 1.2)); mx, my = math.cos(a + math.pi / 4) * o, math.sin(a + math.pi / 4) * o; c.new_path(); c.move_to(x + mx, y + my); c.arc(x + mx, y + my, r * .90, a, a + math.pi / 2); c.close_path(); fs(c, mix(rgb(col), rgb('FF9A5E'), i * .18), r * .035)
def b_hours(c, t, u, d):
    """A year, and what is left over."""
    vgrad(c, NIGHTBG); stars10(c, .35); q = A('n1c', 3); n0 = A('n1c', 8)
    with light_('car10'):
        x0, y, w = 150, 470, 1300; k = ease(ramp(u, .05, .6)); rr(c, x0, y - 70, w * k, 140, 20); fs(c, '6F8BE8', 13); [line(c, [(x0 + w * i / 12, y - 58), (x0 + w * i / 12, y + 58)], 6, inkk(), .5) for i in range(1, 12) if w * i / 12 < w * k]; (text(c, '365 DAYS', x0 + w / 2, y + 34, 92, Q('FFF6E9')) if k > .9 else None)
        v = popt(t, q - .05, .28, 2.0)
        if v > .02:
            fall = ease(ramp(t, n0 + .9, n0 + 1.5)); hop = math.sin((t - n0) * 7) * 10 if t > n0 else 0; px, py = x0 + w + 130 + 40 * fall, y + hop + 260 * fall
            with At(c, px, py, v, .35 * fall + (.05 * math.sin(t * 8) if t > n0 else 0)):
                rr(c, -64, -70, 128, 140, 20); fs(c, 'FFC23D', 13); face_(c, 0, 4, 44, t, 'sad' if t > n0 else 'calm')
            label10(c, 'ALMOST 6 HOURS', px - 40, y - 150, 60, popt(t, A('n1c', 4)), SUN)
        if t > n0: hero(c, 420, 1000, 330, mood='calm', look=(.8, -.3), hands=((-.20, -.05), (.24, -.08)), blink=bl(t)); text(c, '?', 540, 720, 120 * popt(t, n0 + .2), SUN, stroke=11)
def face_(c, x, y, r, t, mood='calm'):
    with At(c, x, y, r): [(oval(c, s * .42, -.18, .12, .20), fillc(c, inkk())) for s in (-1, 1)]; c.new_path(); (c.arc(0, .20, .34, .18 * math.pi, .82 * math.pi) if mood == 'calm' else c.arc(0, .62, .32, 1.2 * math.pi, 1.8 * math.pi)); c.set_source_rgb(*inkk()); c.set_line_width(.11); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def b_save(c, t, u, d):
    """Four rests make a day. This one has three."""
    vgrad(c, NIGHTBG); stars10(c, .35); a, b = A('n1c', 17), A('n1c', 21); q3 = A('n1c', 27)
    with light_('car10'):
        K = [lerp(a, b, i / 3) for i in range(4)]; q = sum(ease(ramp(t, k - .16, k + .22)) for k in K) if t < q3 - .1 else 4 - ease(ramp(t, q3 - .1, q3 + .2)); X, Y, R_ = 1180, 480, 300; pieclock10(c, X, Y, R_, q, t)
        for i, n in enumerate((2025, 2026, 2027, 2028)):
            on = t > K[i] - .2 and (i < 3 or t < q3); y = 210 + 176 * i; rr(c, 260, y - 62, 330, 124, 20); fs(c, ('FFF6E0' if on else '5A4E96'), 11); text(c, str(n), 425, y + 30, 84, Q('E8503A' if on else '8E84C4')); (line(c, [(620, y), (lerp(620, X - R_ - 40, ease(ramp(t, K[i] - .2, K[i] + .1))), lerp(y, Y, ease(ramp(t, K[i] - .2, K[i] + .1))))], 10, rgb('FFC23D'), .8 * (1 - ramp(t, K[i] + .25, K[i] + .6))) if t > K[i] - .2 else None)
        if t < q3 - .1 and q > 3.9: text(c, 'FEB 29', X, Y + 40, 130 * popt(t, K[3] + .15), Q('FFF6E9'), stroke=13)
        if t > q3: c.save(); c.translate(X, Y); a0 = -math.pi / 2 + 3 * math.pi / 2; c.new_path(); c.move_to(0, 0); c.arc(0, 0, R_ * .9, a0, a0 + math.pi / 2); c.close_path(); c.set_source_rgba(1, 1, 1, .55); c.set_line_width(8); c.set_dash([18, 14]); c.stroke(); c.restore(); label10(c, '3 / 4', X, Y + 390 - 20, 84, popt(t, A('n1c', 30)), SUN)
def b_stop(c, t, u, d):
    q = A('n1d', 7); v = 1 - ease(ramp(t, q - .1, q + .75)); x = 1190 - 150 * (1 - ease(ramp(u, 0, q + .75 - (t - u)))) ** 1.0
    with light_('shut10', .88), Look(c, 1000, 560, eas(u, d, 1.06, 1.01), box=(0, 0, W, H)): shutland10(c, t, 330 + 0 * v, lambda c: train10(c, x, 838, .86, t if v > .05 else 0, 5 * v), sun=True, quarter=1500); [spark10(c, x - 200 - 330 * i, 846, t, v) for i in range(5)] if q - .1 < t < q + .7 else None
def spark10(c, x, y, t, a): R = random.Random(int(t * 30) + int(x)); [line(c, [(x, y), (x - R.uniform(14, 60), y - R.uniform(4, 40))], 4, rgb('FFE08A'), .9 * a) for _ in range(6)]
def b_short(c, t, u, d):
    with light_('car10'), Look(c, 960, 560, eas(u, d, 1.0, 1.05)): lounge10(c, t, OUT(0, 'shut'), n=4, x0=-320); [b10(c, w, x, y, 118, t, mood=m, look=l, blink=bl(t, x), tilt=q, talk=.4 if w == 'dad' else 0) for w, x, y, m, l, q in (('dad', 330, 620, 'sleep', (0, 0), .2), ('man', 1600, 600, 'flat', (-.9, -.1), 0))]; b10(c, 'cond', 960, 430, 170, t, hands=((-1.2, .30), (1.1, 3.0)), bends=(-1, -1), mood='calm', talk=talk('c2', t), look=(0, 0), blink=bl(t))
def cardoor10(c, t, out, lit=1.0):
    """The end of the car with its open door on the right: outside at x 1090 to 1700."""
    c.rectangle(-60, -60, W + 120, H + 120); fl8(c, 'EBD9B4'); c.rectangle(-60, 620, W + 120, 500); fl8(c, 'A8583E'); [line(c, [(x, 630), (x, 1000)], 4, inkk(), .28) for x in range(0, 2000, 90)]; c.rectangle(-60, 1000, W + 120, 160); fl8(c, '7A3A4E'); line(c, [(-60, 1000), (W + 60, 1000)], 10, inkk()); c.rectangle(-60, 60, W + 120, 14); fl8(c, 'FFC23D')
    c.save(); rr(c, 1090, 130, 610, 870, 30); c.clip(); out(c); c.restore(); rr(c, 1090, 130, 610, 1000, 30); c.set_source_rgb(*inkk()); c.set_line_width(40); c.stroke_preserve(); c.set_source_rgb(*Q('C98A4E')); c.set_line_width(20); c.stroke(); line(c, [(1020, 420), (1020, 820)], 28, inkk()); line(c, [(1020, 420), (1020, 820)], 15, Q('D9A441')); rr(c, 180, 200, 330, 250, 24); fs(c, 'C98A4E', 11); rr(c, 200, 220, 290, 210, 16); c.set_source_rgb(*rgb('6A7490')); c.fill_preserve(); c.set_source_rgb(*inkk()); c.set_line_width(9); c.stroke()
def b_walk(c, t, u, d):
    q = A('n1e', 8); no = popt(t, A('n1e', 12) - .1, .22, 1.8)
    def out(c):
        with light_('shut10', .9): shutland10(c, t, 700, None, sun=False); [sheet10(c, 1300 + 260 * i, 800, 200, 230, 'tree', i, t) for i in range(2)]
    with light_('car10'), Look(c, eas(u, d, 940, 1010), 560, eas(u, d, 1.0, 1.05), box=(0, 0, W, H)):
        cardoor10(c, t, out); go = ease(ramp(t, t - u + .4, q)); x = lerp(620, 900, go); w = t * 7 * (1 if t < q else 0); r = p10(c, 'man', x, 1020, 620, t, feet=((.10 * math.cos(w), 0), (-.10 * math.cos(w), 0)) if t < q else ((-.08, 0), (.17, -.10)), hands=((-.16, .22), (.20, .22)), mood='flat' if t < q else 'shock', look=(.8, 0)); hx, hy = r['sh'][0] + .20 * 620, r['sh'][1] + .22 * 620; rr(c, hx - 90, hy + 6, 180, 130, 14); fs(c, '8A5A3C', 11); rr(c, hx - 36, hy - 18, 72, 26, 9); c.set_source_rgb(*inkk()); c.set_line_width(10); c.stroke()
        if t > q - .4: k = out_back(ramp(t, q - .4, q + .05), 1.2); p10(c, 'cond', lerp(1950, 1330, k), 1020, 640, t, facing=-1, hands=((-.30, -.02), (-.30, .12)), mood='strict', look=(-.9, 0), blink=bl(t))
        if no > .02: label10(c, 'NO.', 1330, 250, 120, no, PAPER, 'E8354A', -.05)
def b_rule(c, t, u, d):
    """Why: outside it is dark, and nothing out there can see you."""
    a, b = A('n1e', 22) - .1, A('n1e', 26) - .1
    vgrad(c, ((0, '0C1238'), (.75, '2A3070'), (1, '1A1F4C'))); stars10(c, .8)
    with light_('dep10', .95):
        c.rectangle(-60, 700, W + 120, 500); fl8(c, '232A5C'); track10(c, 640, t, 0, '4A4470', '8A88B0'); track10(c, 850, t, 0, '4A4470', '9A98C0'); q = ease(ramp(t, a + .1, b + .7)); X = lerp(-300, 3300, q); 
        if 0 < q < 1: [car10(c, 'bag', X - 560 * (i + 1), 640, .60, t, 0, roll=t * 9) for i in range(5)]; loco10(c, X, 640, .60, t, 1.0, 1, t * 9, '88')
        car10(c, 'coach', 420, 850, 1.45, t, who={i: shadowhead10(i) for i in range(7)}); glow(c, 1030, 640, 760, rgb('FFD98A'), .22 + .30 * ramp(t, b, b + .3))
        k = popt(t, b, .26, 2)
        if k > .02: disc(c, 1720, 500, 92 * k); fs(c, '39C46D', 13); c.new_path(); c.move_to(1720 - 42 * k, 502); c.line_to(1720 - 10 * k, 536); c.line_to(1720 + 46 * k, 464); c.set_source_rgb(*PAPER); c.set_line_width(24 * k); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
        him_ = ease(ramp(t, t - u, t - u + .3)) * (1 - ramp(t, b - .1, b + .1))
        if him_ > .02 and t < b + .1: p10(c, 'man', 230, 900, 300, t, mood='worry', look=(.8, -.2)); c.set_line_cap(cairo.LINE_CAP_ROUND); [line(c, [(230 - 90 * him_, 700 - 90 * m * him_), (230 + 90 * him_, 700 + 90 * m * him_)], w, col) for w, col in ((40, INK), (24, rgb('E8354A'))) for m in (-1, 1)]
def b_every(c, t, u, d):
    q = A('n1e', 36) - .1
    with light_('dep10', .97):
        vgrad(c, ((0, '141A48'), (1, '4A3E82')))
        if t < q: 
            with light_('car10'), Look(c, 960, 560, eas(u, d, 1.0, 1.05)): lounge10(c, t, OUT(0, 'shut'), n=4, x0=-320); b10(c, 'cond', 960, 420, 185, t, hands=((-1.0, 3.2), (1.15, .25)), bends=(1, 1), mood='calm', blink=bl(t)); 
        else:
            v = t - q
            for j, (y, sp, s, kinds, num) in enumerate(((250, 330, .50, ('coach', 'coach', 'coach'), '7'), (520, -260, .56, ('diner', 'sleep', 'coach'), '29'), (800, 300, .62, ('coach', 'bag', 'coach'), '112'))): c.rectangle(-60, y + 24, W + 120, 20); fl8(c, '262C5C'); track10(c, y, t, 0, '4A4470', '9A98C0'); X = 1500 + 40 * j + sp * v * .3; train10(c, X, y, s, t, 2, cars=kinds, num=num)
            [label10(c, 'STAY ON', 960, y - 100, 74, popt(t, q + .15 + .28 * j, .22, 2), PAPER, '2E9A5A', -.04 + .04 * j) for j, y in enumerate((250, 520, 800))]
def dinercar(c, t, who, view='shut', cake=None, lit=1.0, dark=0.0):
    lounge10(c, t, OUT(0, view), lit, 4, rackstuff=False, x0=-320, curtains=True); who(c); cloth(c, 770); (cake(c) if cake else None)
def crown10(c, x, y, r, tilt=0.0, col='FFD34E'):
    with At(c, x, y, r, tilt): sv(c, 'M-.62 .10 L-.70 -.46 L-.36 -.22 L-.18 -.62 L.02 -.24 L.22 -.62 L.40 -.22 L.72 -.44 L.64 .10 C.26 -.02 -.26 -.02 -.62 .10 Z'); fs(c, col, .10)
def b_cake(c, t, u, d):
    k = out_back(clamp((u - .2) / .8), 1.0)
    with light_('car10', .98), Look(c, eas(u, d, 980, 940), 560, eas(u, d, 1.0, 1.06)): dinercar(c, t, lambda c: (b10(c, 'man', 330, 470, 130, t, mood='flat' if t < A('n1f', 8) else 'calm', look=(.8, 0), blink=bl(t, 1)), b10(c, 'wren', 760, 520, 140, t, hands=((-1.6, .4), (1.6, .4)), bends=(-1, 1), mood='wide' if t > A('n1f', 5) else 'calm', look=(.7, 0)), b10(c, 'dad', 1600, 500, 130, t, tilt=.2, talk=.5)), cake=lambda c: (cake10(c, lerp(2300, 1190, k), 822, 430, t, 2), hero(c, lerp(2300, 1190, k) + 320, 1180, 560, facing=-1, hands=((-.36, .10), (-.30, .12)), mood='happy', look=(-.6, 0))))
def b_only(c, t, u, d):
    with light_('car10', .98), Look(c, 960, eas(u, d, 545, 530), eas(u, d, 1.05, 1.22)): dinercar(c, t, lambda c: (b10(c, 'cond', 560, 450, 125, t, mood='happy', look=(.7, 0)), b10(c, 'wren', 960, 420, 165, t, hands=((-1.7, 2.0), (1.7, 2.0)), mood='calm', look=(0, .5), blink=bl(t)), bust(c, 1380, 470, 125, t, mood='happy', look=(-.7, 0))), cake=lambda c: cake10(c, 960, 850, 420, t, 2))
def confetti10(c, t, t0, n=70, x0=0, x1=W, seed=2):
    R = random.Random(seed); u = t - t0
    if u < 0: return
    for i in range(n): x, v, w, p, col = R.uniform(x0, x1), R.uniform(180, 420), R.uniform(9, 19), R.uniform(0, 6.3), R.choice(('FFC23D', 'F2578A', '4FC0D8', '8DF59A', 'FFF6E9')); y = -40 - R.uniform(0, 300) + v * u; (c.save(), c.translate(x + 26 * math.sin(u * 3 + p), y), c.rotate(u * 4 + p), c.scale(1, abs(math.cos(u * 5 + p)) + .15), c.rectangle(-w / 2, -w / 2, w, w), fillc(c, col), c.restore())
def b_two(c, t, u, d):
    q = S0('w1') - .02; bl_ = ramp(t, q - .75, q - .25); lit = 1 - ramp(t, q - .25, q - .12); hop = abs(math.sin((t - q) * 7)) * 30 * (t > q) * math.exp(-max(0, t - q) / 1.2)
    with light_('car10', .98), Look(c, 960, 540, eas(u, d, 1.0, 1.05)):
        dinercar(c, t, lambda c: (b10(c, 'man', 300, 480, 120, t, mood='happy' if t > q else 'calm', look=(.7, 0)), b10(c, 'cond', 600, 440, 130, t, mood='laugh' if t > q else 'happy', look=(.7, 0), hands=((-1.3, .3), (1.3, .3)) if t > q else None, bends=(-1, 1)), b10(c, 'wren', 960, 440 - hop, 165, t, hands=((-1.5, -.6), (1.5, -.6)) if t > q else ((-1.7, 2.0), (1.7, 2.0)), bends=(-1, 1), mood='laugh' if t > q else 'cross' if bl_ > 0 else 'calm', talk=talk('w1', t) if t > q else .35 * (bl_ > 0), look=(0, .4 if t < q else 0)), bust(c, 1350, 470, 130, t, hands=((-1.2, .2), (1.2, .2)) if t > q else None, bends=(-1, 1), mood='happy', look=(-.6, 0)), b10(c, 'dad', 1690, 520, 125, t, tilt=.22, talk=.5)), cake=lambda c: cake10(c, 960, 860, 400, t, 2, lit=lit, blow=bl_ if lit > .05 else 1.0))
    crown10(c, 330, 330, 110, -.1) if t > q + .1 else None; crown10(c, 1350, 300, 115, .1, 'F2A0C0') if t > q + .1 else None; confetti10(c, t, q); fade_out(c, u, d, .22)
# ---------------- February 30 ----------------
def eng(c, draw, a=1.0): engrave10(c, draw, a)
def swedes(c, t, L_, mood='calm', y=1040, s=330, dance=0.0, look=(0, 0), freeze=False, talkers=()):
    """L_: (kind, x) or (kind, x, y, s)."""
    with light_('blue'):
        for i, q in enumerate(L_): k, x = q[:2]; yy, ss = (q[2], q[3]) if len(q) > 2 else (y, s); hop = dance * 16 * abs(math.sin(t * 5.6 + i * 1.3)); sw = dance * math.sin(t * 5.6 + i * 1.3); p10(c, 'swede', x + 14 * sw, yy - hop, ss, t, kind=k, mood=mood, look=look, facing=1 if i % 2 else -1, feet=((-.09 - .05 * sw, 0), (.09 + .05 * sw, 0)) if dance else None, hands=((-.22, -.05 - .10 * sw), (.22, -.05 + .10 * sw)) if dance else None, blink=0 if freeze else bl(t, i), talk=.6 * abs(math.sin(t * 9 + i)) if i in talkers else 0)
def s_card(c, t, u, d):
    def bg(c): eng(c, lambda c: (sverige10(c, t), flakes10(c, t)))
    boxcard10(c, t, u, 30, bg, prev=lambda c: shutprev(c, t), ink='4A2E1E')
def shutprev(c, t):
    with light_('shut10', .94): shutland10(c, 1.0, 300, None, sun=False, quarter=1500)
def s_arrive(c, t, u, d):
    eng(c, lambda c: (sverige10(c, t), swedes(c, t, ((1, 1560), (5, 1730), (2, 1860)), 'happy', 1010, 300), flakes10(c, t)))
    with light_('dawn10', .98): x = lerp(-60, 1360, out_cubic(u / d * .95)); train10(c, x, 838, .80, t, 6 * (1 - u / d))
    flakes10(c, t, 26, 9, .9, (5, 9), (1, .98, .92))
def s_swedish(c, t, u, d):
    q = A('n2a', 17)
    eng(c, lambda c: (sverige10(c, t, 260), swedes(c, t, ((0, 250, 1050, 520), (1, 560, 1050, 480), (4, 860, 1050, 520), (3, 1130, 1050, 480), (6, 1400, 1050, 510)), 'happy' if t > q - .1 else 'calm', look=(.6, 0), talkers=(0, 1, 2, 3, 4) if q < t < q + .9 else ()), flakes10(c, t)))
    with light_('dawn10', 1.0): himlan10(c, 1740, 1050, 480, t, face=-1, hand=(.22, -.18), mood='happy' if t > q else 'shock', look=(-.7, 0))
    if t > q - .05:
        for x, y, tx in ((330, 360, 280), (900, 300, 870), (1420, 380, 1400)): bubble10(c, x, y, 230, 130, (tx, 560), popt(t, q - .05 + .0002 * x), rgb('EADBB6')); text(c, 'HEJ!', x, y + 30, 82 * max(.01, popt(t, q + .0002 * x)), rgb('3B2618'))
def almanac10(c, t, u, line_=1.0, z=1.0):
    """The page of the almanac for 1712: the 30th stands there, 'added', and it says snow."""
    def pg(c):
        c.rectangle(0, 0, W, H); fillc(c, g10(.62)); [(rr(c, x, 60, 720, 1100, 6), gfs(c, .99, 8)) for x in (250, 980)]; c.set_source_rgb(.05, .05, .05)
        text(c, 'FEBRUARIUS', 610, 170, 78, g10(.05), font='Lilita One'); text(c, '1712', 1340, 170, 90, g10(.05))
        for i in range(6): text(c, str(25 + i if i < 6 else ''), 330, 270 + 116 * i, 76, g10(.05)); [line(c, [(430, 246 + 116 * i + 26 * j - 10), (430 + (430, 330)[j], 246 + 116 * i + 26 * j - 10)], 7, g10(.45)) for j in (0, 1)] if i < 5 else None
        for i in range(16): line(c, [(1050, 250 + 44 * i), (1630 - (i * 71) % 170, 250 + 44 * i)], 7, g10(.5))
        text(c, 'TILLÖKAD', 590, 850, 68, g10(.05)); text(c, 'SNÖÖ', 860, 850, 68, g10(.05))
    eng(c, pg)
def s_only(c, t, u, d):
    q = A('n2b', 5)
    with Look(c, eas(u, d, 900, 640), eas(u, d, 540, 760), eas(u, d, 1.0, 1.85), box=(0, 0, W, H)):
        almanac10(c, t, u); k = ease(ramp(t, q, q + .5)); c.save(); c.translate(600, 826); c.scale(1, .26); c.new_path(); c.arc(0, 0, 370, -2.6, -2.6 + 2 * math.pi * 1.04 * k); c.restore(); c.set_source_rgb(*rgb('E8354A')); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        if t > A('n2b', 12) - .3: label10(c, 'EXTRA', 590, 740, 40, popt(t, A('n2b', 9)), PAPER, 'E8354A'); label10(c, 'SNOW', 850, 740, 40, popt(t, A('n2b', 9) + .25), PAPER, 'E8354A')
def s_mixed(c, t, u, d):
    """How they lost count: a clerk with a pile of days."""
    a, b = A('n2b', 13), A('n2b', 20); ph = clamp((t - a) / (b - a)); put = ease(ramp(t, A('n2b', 23), A('n2b', 27)))
    def sc(c):
        c.rectangle(0, 0, W, H); fillc(c, g10(.80)); [line(c, [(x, 0), (x, 640)], 5, g10(.55)) for x in range(80, 1920, 150)]; rr(c, 1380, 90, 300, 330, 6); gfs(c, .96, 8); line(c, [(1530, 90), (1530, 420)], 6, g10(.1)); line(c, [(1380, 250), (1680, 250)], 6, g10(.1)); c.rectangle(0, 700, W, 400); gfs(c, .55, 9)
        with light_('blue'): w = 1.0 if ph < 1 else 0; b10(c, 'swede', 960, 400, 165, t, kind=2, mood='worry' if put < .9 else 'happy', look=(.8 * math.sin(t * 5) * w, .7), hands=((-1.5 + .5 * math.sin(t * 6) * w, 1.75), (1.5 - .5 * math.sin(t * 6 + 1) * w, 1.75)))
        c.rectangle(0, 760, W, 400); gfs(c, .60, 9)
        N = (26, 27, 28, 29)
        for i, n in enumerate(N):
            x = 420 + 230 * i; y = 850 + (26 * math.sin(t * 6 + i * 1.7) if ph < 1 else 0) * w; x += (60 * math.sin(t * 4.2 + i * 2.1)) * (1 - ph) * w; r = .16 * math.sin(t * 5 + i) * (1 - put); c.save(); c.translate(x, y); c.rotate(r); rr(c, -88, -88, 176, 176, 10); gfs(c, .98, 8); text(c, str(n), 0, 36, 104, g10(.08)); c.restore()
        if put > 0: c.save(); c.translate(420 + 230 * 4, 850 - 520 * (1 - put)); c.rotate(.3 * (1 - put)); rr(c, -88, -88, 176, 176, 10); gfs(c, .98, 8); text(c, '30', 0, 36, 104, g10(.08)); c.restore()
    with Look(c, 960, 560, eas(u, d, 1.0, 1.05), box=(0, 0, W, H)): eng(c, sc); (glow(c, 1340, 850, 260, SUN, .55 * ease(ramp(put, .9, 1))) if put > .9 else None)
def s_real(c, t, u, d):
    eng(c, lambda c: (sverige10(c, t, 500), swedes(c, t, ((0, 560, 1300, 900),), 'happy', look=(.4, 0)), flakes10(c, t)))
    with light_('dawn10', 1.0): bust(c, 1350, 560, 175, t, hands=((-1.0, 1.7), (1.2, 3.0)), look=(-.4, .6), mood='smug', blink=bl(t)); phone10(c, 1180, 800, 1.0, -.12)
def phone10(c, x, y, s, rot=0.0):
    with At(c, x, y, s, rot): rr(c, -92, -160, 184, 320, 30); fs(c, '2A2C4C', 11); rr(c, -76, -138, 152, 276, 16); fl8(c, 'BFE0EA'); text(c, 'FEB 30', 0, -60, 44, Q('3A3558')); text(c, '1712', 0, -8, 50, Q('E8503A')); disc(c, 0, 68, 40); fs(c, '39C46D', 7); c.new_path(); c.move_to(-18, 70); c.line_to(-4, 84); c.line_to(22, 52); c.set_source_rgb(*PAPER); c.set_line_width(10); c.stroke()
def s_wed(c, t, u, d):
    bk = ease(ramp(t, A('n2c', 11) - .2, A('n2c', 11) + .3))
    def sc(c):
        sverige10(c, t, -60, houses=False, church=False); kyrka10(c, 1180, 800, 780, t); swedes(c, t, ((3, 850, 1030, 420), (4, 1060, 1030, 450)), 'happy', look=(.2, 0)); swedes(c, t, ((6, 1290, 1030, 400), (1, 560, 1050, 370), (0, 340, 1050, 400), (5, 1560, 1050, 370), (2, 1760, 1050, 400)), 'laugh'); flakes10(c, t)
        with light_('blue'): line(c, [(945, 800), (975, 800)], 22, g10(.9))
        if bk > .01:
            c.save(); c.translate(1010, lerp(1500, 520, bk)); c.rotate(-.04); [(rr(c, x, -300, 470, 620, 6), gfs(c, .99, 9)) for x in (-475, 5)]; [line(c, [(-440, -230 + 46 * i), (-60 - (i * 53) % 110, -230 + 46 * i)], 6, g10(.55)) for i in range(12)]; [line(c, [(40, -230 + 46 * i), (420 - (i * 67) % 120, -230 + 46 * i)], 6, g10(.55)) for i in range(12) if i not in (4, 5, 6)]; text(c, '30 FEBRUARIJ', 240, 40, 62, g10(.05)); c.restore()
    with Look(c, 960, 560, eas(u, d, 1.0, 1.06), box=(0, 0, W, H)):
        eng(c, sc)
        if bk > .9: heart10(c, 1250, 640, 62 * popt(t, A('n2c', 14), .25, 2))
def heart10(c, x, y, s, col='E8354A'):
    if s > 1: c.save(); c.translate(x, y); c.scale(s, s); sv(c, 'M0 .80 C-1.1 .05 -.95 -.80 -.42 -.80 C-.15 -.80 0 -.60 0 -.42 C0 -.60 .15 -.80 .42 -.80 C.95 -.80 1.1 .05 0 .80 Z'); fill_stroke(c, rgb(col), .13); c.restore()
def s_anniv(c, t, u, d):
    """All their anniversaries at once."""
    q = A('n2c', 21) - .1; pan = 2600 * ease(ramp(t, q + .2, S1('n2c') + .85))
    def sc(c):
        c.rectangle(0, 0, W, H); fillc(c, g10(.90)); c.save(); c.translate(-pan * .25, 0); [(line(c, [(x, 0), (x, 640)], 14, g10(.4))) for x in range(-200, 3200, 420)]; [(sv(c, f'M{x} 120 C{x + 105} 200 {x + 315} 200 {x + 420} 120'), c.set_source_rgb(*g10(.2)), c.set_line_width(7), c.stroke(), [(poly(c, [(x + 50 + 80 * j, 150 + 26 * math.sin(math.pi * (j + .6) / 5)), (x + 90 + 80 * j, 152 + 26 * math.sin(math.pi * (j + 1.1) / 5)), (x + 70 + 80 * j, 214 + 26 * math.sin(math.pi * (j + .8) / 5))]), gfs(c, (.5, .9)[j % 2], 4)) for j in range(5)]) for x in range(-200, 3200, 420)]; c.restore()
        with light_('blue'): b10(c, 'swede', 720, 440, 150, t, kind=3, mood='laugh' if t > q else 'calm', look=(.5, .3)); b10(c, 'swede', 1130, 430, 155, t, kind=4, mood='laugh' if t > q else 'calm', look=(.3, .3))
        c.rectangle(0, 740, W, 400); gfs(c, .97, 9)
        if t > q:
            for i in range(24):
                x = 420 + 250 * i - pan; k = popt(t, q + .035 * i, .2)
                if -160 < x < 2080 and k > .02: c.save(); c.translate(x, 800); c.scale(k, k); rr(c, -78, -92, 156, 98, 10); gfs(c, .95, 6); sv(c, 'M-78 -70 C-60 -40 -40 -40 -26 -66 C-12 -40 12 -40 26 -66 C40 -40 60 -40 78 -70 L78 -94 L-78 -94 Z'); gfs(c, .55, 5); text(c, str(i + 1), 0, -8, 56, g10(.05)); rr(c, -5, -140, 10, 46, 3); gfs(c, .9, 4); sv(c, f'M0 -176 C13 -158 11 -144 0 -142 C-11 -144 -13 -158 0 -176 Z'); gfs(c, .98, 4); c.restore()
    eng(c, sc)
    if t > q:
        for i in range(24): x = 420 + 250 * i - pan; (glow(c, x, 640, 90, SUN, .75 * flick(t, i)) if -160 < x < 2080 and t > q + .035 * i + .15 else None)
def s_gifts(c, t, u, d):
    q = A('n2d', 7)
    eng(c, lambda c: (sverige10(c, t, 160, church=False), swedes(c, t, ((1, 330, 1030, 360), (5, 560, 1030, 340)), 'happy', look=(.8, 0)), (swedes(c, t, ((0, lerp(-300, 840, ease(ramp(t, q - .5, q + 1.2))), 1040, 420), (2, lerp(-520, 620, ease(ramp(t, q - .5, q + 1.2))), 1040, 400)), 'happy', look=(.8, 0)) if t > q - .5 else None), flakes10(c, t)))
    with light_('dawn10', 1.0):
        car10(c, 'coach', 980, 950, 1.9, t, open_=1.0, lit=1.0); X = 980 + 816 * 1.9
        for i, col in enumerate(('C93A4E', '3E8FC4', 'F2C14E', '5DAF7A', '9A6FC0')): k = clamp((u - .25 - .16 * i) / .5); (c.save(), c.translate(lerp(480, 1420, k), lerp(760, 900 - 34 * i, k) - 300 * 4 * k * (1 - k) * .5), c.rotate((1 - k) * 2), rr(c, -90, -20, 180, 40, 10), fs(c, col, 8), [line(c, [(-60 + 40 * j, -16), (-60 + 40 * j, 16)], 6, Q('FFF6E9')) for j in range(4)], c.restore()) if k > 0 else None
        if t > q - .5: r = ease(ramp(t, q - .5, q + 1.2)); x = lerp(-120, 1080, r); cheese10(c, x, 1030, 210, r * 6.2)
    flakes10(c, t, 20, 9, .9, (5, 9), (1, .98, .92))
def cheese10(c, x, y, r, rot=0.0):
    """A very big cheese, on its edge."""
    with At(c, x, y - r): disc(c, 0, 0, r); fs(c, 'FFD35A', 14); disc(c, 0, 0, r * .90); c.set_source_rgba(*Q('E8A83A'), .8); c.set_line_width(8); c.stroke(); c.save(); c.rotate(rot); [(oval(c, r * a * math.cos(b), r * a * math.sin(b), r * k, r * k * .8), fs(c, 'E8B23E', 7)) for a, b, k in ((.55, .3, .13), (.40, 2.0, .17), (.62, 3.4, .11), (.35, 4.7, .12), (.66, 5.4, .09), (0, 0, .08))]; c.restore()
def s_way(c, t, u, d):
    q = A('n2d', 18); k = popt(t, q - .05, .25, 1.8)
    eng(c, lambda c: (sverige10(c, t, 900, church=False), swedes(c, t, ((0, 430, 1050, 560), (3, 720, 1050, 500)), 'happy', look=(.9, -.2)), rr(c, 1270, 330, 34, 640, 4), gfs(c, .45, 8), poly(c, [(1090, 380), (1560, 380), (1660, 470), (1560, 560), (1090, 560)]), gfs(c, .96, 10), text(c, 'MARS', 1330, 512, 122, g10(.06)), (poly(c, [(1140, 600), (1470, 600), (1470, 700), (1140, 700)]), gfs(c, .96, 8), text(c, '1712', 1305, 684, 92, g10(.06))) if k > .3 else None, flakes10(c, t)))
    with light_('dawn10', 1.0): (bust(c, 1700, 700, 130, t, mood='shock' if t > q else 'happy', look=(-.8, -.4), hands=((-1.0, 3.2), (1.0, 3.2))))
def s_early(c, t, u, d):
    """He has a meeting at nine. He goes with them, and loses his colours on the way."""
    q = A('n2e', 8); go = clamp((t - q + .25) / 2.6); x = lerp(620, 1500, go) if t > q - .25 else 620; ph = t * 7.5; w = t > q - .25
    man = lambda c, light: p10(c, 'man', x, 1040, 540, t, feet=((.13 * math.cos(ph), -.05 * max(0, math.sin(ph))), (-.13 * math.cos(ph), -.05 * max(0, -math.sin(ph)))) if w else None, hands=((-.16, .22), (.17, .20)) if w or u > 2.2 else ((-.10, .02), (.17, .20)), mood='flat' if t < q - .4 else 'happy', look=(-.4, .5) if u < 1.6 else (.9, 0), blink=bl(t)); fade = ease(ramp(go, .12, .75))
    def bag(c): hx, hy = x + 540 * .15, 1040 - 540 * .36; rr(c, hx - 76, hy, 152, 110, 12); fs(c, '8A5A3C', 10); rr(c, hx - 30, hy - 22, 60, 24, 8); c.set_source_rgb(*inkk()); c.set_line_width(9); c.stroke()
    def sc(c):
        sverige10(c, t, 900, church=False); rr(c, 1640, 420, 30, 600, 4); gfs(c, .45, 8); poly(c, [(1470, 430), (1820, 430), (1900, 510), (1820, 590), (1470, 590)]); gfs(c, .96, 10); text(c, 'MARS 1712', 1650, 540, 70, g10(.06)); swedes(c, t, ((4, 1290, 1040, 480), (5, 1090, 1040, 420)), 'happy', look=(-.8, 0) if go < .3 else (.8, 0))
        if fade > 0:
            with light_('blue'): man(c, 0); bag(c)
        flakes10(c, t)
    eng(c, sc)
    with light_('dawn10', 1.0):
        car10(c, 'coach', -1340, 1000, 2.0, t, open_=1.0)
        if fade < 1: c.push_group(); man(c, 1); bag(c); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(1 - fade)
        if u < 1.7: label10(c, '9:00', x - 10, 380, 66, popt(u, .3) * (1 - ramp(u, 1.5, 1.7)))
def s_ask(c, t, u, d):
    q = A('n2f', 5)
    eng(c, lambda c: (sverige10(c, t, 60), swedes(c, t, ((3, 640, 1010, 400), (4, 830, 1010, 420), (1, 440, 1040, 400), (0, 1290, 1040, 440), (5, 1480, 1030, 380), (6, 250, 1030, 400)), 'happy', dance=1.0), fiddler(c, 1690, 1040, 450, t), flakes10(c, t)))
    with light_('dawn10', 1.0): himlan10(c, 1060, 1180, 480, t, mood='calm', look=(-.3, -.6))
    if t > q - .1: bubble10(c, 1300, 500, 250, 170, (1140, 780), popt(t, q - .1)); text(c, '31?', 1300, 538, 112 * max(.01, popt(t, q - .05)), rgb('E8354A'))
def fiddler(c, x, y, s, t, stop=False):
    with light_('blue'): b = 0 if stop else math.sin(t * 11.2); r = p10(c, 'swede', x, y, s, t, kind=2, mood='happy' if not stop else 'shock', facing=-1, hands=((-.26, -.04), (.02 + .10 * b, .02 - .03 * b)), look=(-.4, 0) if not stop else (-.9, .2)); sx, sy = r['sh']; c.save(); c.translate(sx - s * .10, sy + s * .01); c.rotate(-.18); oval(c, 0, 0, s * .135, s * .075); gfs(c, .97, 7); oval(c, s * .12, 0, s * .10, s * .062); gfs(c, .97, 7); line(c, [(-s * .05, -s * .03), (-s * .05, s * .03)], 4, g10(.1)); line(c, [(-s * .10, 0), (-s * .26, 0)], s * .024, g10(.08)); c.restore(); line(c, [(sx - s * .18 + s * .10 * b, sy - s * .16), (sx + s * .12 + s * .10 * b, sy + s * .14)], 13, g10(1)); line(c, [(sx - s * .18 + s * .10 * b, sy - s * .16), (sx + s * .12 + s * .10 * b, sy + s * .14)], 7, g10(.05))
def s_stops(c, t, u, d):
    """And the fiddle stops."""
    q = S1('n2f') - .10; look = (.15, .35)
    with Look(c, 1000, 560, eas(u, d, 1.0, 1.16), box=(0, 0, W, H)):
        eng(c, lambda c: (sverige10(c, 171.0, 60), swedes(c, 171.0 if t > q else t, ((3, 640, 1010, 400), (4, 830, 1010, 420), (1, 440, 1040, 400), (0, 1290, 1040, 440), (5, 1480, 1030, 380), (6, 250, 1030, 400)), 'happy' if t < q else 'shock', dance=1.0 if t < q else 0.0, look=(0, 0) if t < q else look, freeze=t > q), fiddler(c, 1690, 1040, 450, t if t < q else 171.0, t > q), flakes10(c, min(t, q))))
        with light_('dawn10', 1.0): himlan10(c, 1060, 1180, 480, t, mood='shock' if t > q + .3 else 'calm', look=(.7 * math.sin(max(0, t - q - .4) * 3), 0))
FACTS = [(A('n1c', 1), A('n1c', 13), 'NASA'), (A('n1e', 21), A('n1e', 35), 'MTA Railroads'), (A('n2b', 9), A('n2b', 19), 'Swedish almanac for 1712'), (A('n2c', 9), S1('n2c') - 2.6, 'Church book, Ystad, Sweden')]
SHOTS_B = [(CS[1], b_card), (A('n1a', 2) - .14, b_closed), (S0('n1b') - .14, b_sheets), (A('n1b', 10) - .14, b_sun), (S0('n1c') - .14, b_hours), (A('n1c', 14) - .14, b_save), (S0('n1d') - .14, b_stop), (S0('c2') - .14, b_short), (S0('n1e') - .12, b_walk), (A('n1e', 13) - .14, b_rule), (A('n1e', 28) - .14, b_every), (S0('n1f') - .14, b_cake), (A('n1f', 9) - .14, b_only), (A('n1f', 20) - .14, b_two),
           (CS[2], s_card), (A('n2a', 2) - .10, s_arrive), (A('n2a', 15) - .16, s_swedish), (S0('n2b') - .14, s_only), (A('n2b', 13) - .14, s_mixed), (A('n2b', 36) - .14, s_real), (S0('n2c') - .14, s_wed), (A('n2c', 16) - .14, s_anniv), (S0('n2d') - .14, s_gifts), (A('n2d', 11) - .14, s_way), (S0('n2e') - .14, s_early), (S0('n2f') - .14, s_ask), (A('n2f', 10) - .14, s_stops)]
