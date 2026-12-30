"""Long 12, shots of night six: the thumb, Ida, every word he knows."""
from L12_set import *
from L12_a import writing12
from L12_c import onsheet12, rowstrip12, sitting12
from pagekit import _hand, hw
FACTS = []; NOHUD = {'i_thumb', 'i_rock', 'i_print', 'i_torch', 'f_pen', 'f_wait'}
def n6_card(c, t, u, d): card12(c, u, t, 6)
def f_bottle(c, t, u, d):
    k = ease(clamp(u / 1.9)); g = t > A('f1', 7) - .2
    def front(c, e):
        if not g: oval(c, 1080, 896, 190, 20); fillc(c, (.4, .3, .25), .2); bottle12(c, 1080, 842, 270, 1.44)
        him12(c, lerp(-120, 760, k), 1005, 600, t, mood='tired', look=(.5, .3) if not g else (.2, .5), **(walkk(t, .8) if k < .98 else dict(hands=((-.15, .19), (.24, .12) if g else (.16, .18)), lean=0)))
        if g: bottle12(c, 760 + .27 * 600, 1005 - 600 * .47, 230, .3 + .04 * math.sin(t * 3)); [crab12(c, x, 1000, 170, t, i, -1, (-.6, -.5), blink=bl(t, i * .9)) for i, x in ((3, 1330), (7, 1560))]
    sea_side(c, t, 'gray12', (960, 570, lerp(1.04, 1.10, u / d)), front=front, y0=745, seed=9, palm=False)
def f_help(c, t, u, d):
    k = ease((t - A('f1', 17)) / .85); z = lerp(1.95, 2.10, ease(u / d)); cx, cy = lerp(520, 1096, k), lerp(505, 560, k); desk12(c, 'gray'); page12(c, 'w5', 960 - (cx - PW / 2) * z, 500 - (cy - PH / 2) * z, z, 0, rub=1.0)
    q = popt(t, T_PRINT + .05, .3)
    if q > .02: disc(c, 960, 508, 300 * min(1.05, q)); c.set_source_rgb(*rgb('E8404A')); c.set_line_width(17); c.stroke()
    vignette(c, .35)
def f_sea(c, t, u, d):
    """The page lies on the wet sand: the first wave takes words with it, the second one brings nothing."""
    a, b = S0('f2') + .10, A('f2', 6) - .05; w1, w2 = clamp((t - a) / 1.7), clamp((t - b) / 1.7); c.set_source_rgb(*rgb('E9C48E')); c.paint(); R = random.Random(6); [(disc(c, R.uniform(0, W), R.uniform(0, H), R.uniform(2, 6)), fillc(c, rgb('C99A5E'), .5)) for _ in range(260)]; page12(c, 'w1', 960, 420, .74, -.05, rub=1.0 if w1 > .5 else 0.0, print_a=0.0)
    wv = max(math.sin(math.pi * w1), math.sin(math.pi * w2)); y0 = 1010 - 900 * wv; E_ = [(x, y0 + 26 * math.sin(x / 130 + t * 2) + 12 * math.sin(x / 47 - t * 3)) for x in range(-40, W + 60, 30)]
    if w1 > .5 and w1 < 1 or (w1 >= 1 and w2 <= 0):      # they swim away
        v = clamp((t - a - .85) / 1.6)
        for i, (s, x0) in enumerate((("fine!", 520), ('trouble', 1180), ('nice', 860))): x, y = x0 + 40 * math.sin(t + i), 420 + 760 * v + 60 * i; c.save(); c.translate(x, y); c.rotate(.25 * math.sin(t * 2 + i)); _hand(c, s, -hw(s, 110) / 2, 0, INKW, 1 - ease((v - .6) / .4), 110); c.restore()
    poly(c, [(-40, H + 40)] + E_ + [(W + 60, H + 40)]); g = cairo.LinearGradient(0, y0, 0, y0 + 700); g.add_color_stop_rgba(0, *rgb('8FE6E0'), .72); g.add_color_stop_rgba(1, *rgb('2FA9BE'), .92); c.set_source(g); c.fill(); line(c, E_, 26, (1, 1, 1), .95)
    k = popt(t, A('f2', 7) - .05, .25)
    label12(c, 'OUT', 1640, 300, 96, popt(t, A('f2', 5) - .15, .25), PAPER, rgb('1F9A6E'), .04, rim=False) if t < b + .1 else label12(c, 'IN', 1640, 300, 96, 1 if t < A('f2', 6) else 1, PAPER, INK, .04, rim=False)
    if t > b + .1 and k > .02: line(c, [(1640 - 150 * k, 300 + 96 * k), (1640 + 150 * k, 300 - 96 * k)], 40, INK); line(c, [(1640 - 150 * k, 300 + 96 * k), (1640 + 150 * k, 300 - 96 * k)], 22, EMBER)
def f_none(c, t, u, d):
    sky12(c, 'morn12', 430, t, 5, 11); Sea12('morn12', 430).draw(c, t); k = popt(t, A('f2', 13) - .15, .28); text(c, 'THUMBS:', 780, 400, 190, PAPER, stroke=26); (text(c, '0', 1330, 420, 300 * k, SUN, stroke=36 * k) if k > .03 else None)
    crab12(c, 1560, 930, 330, t, 3, -1, (-.7, -.4), claw=.5 + .5 * math.sin(t * 5), blink=bl(t, .3))
def f_yours(c, t, u, d):
    sky12(c, 'morn12', 700, t, 4, 12); Sea12('morn12', 700).draw(c, t); k = popk(u + .02, .3, 1.2); w = .16 * math.sin(max(0, u - .9) * 11) * (u > .9)
    with At(c, 1200, 1130 - 560 * min(1.02, k), 1): c.save(); c.rotate(w * .3); mitten12(c, 0, 0, 440, .06, thumb=-1); c.restore()
    bust(c, 520, 620, 215, t, mood='calm', look=(1, -.2), pack=False, hands=((-1.0, 3.0), (1.0, 3.0)), blink=bl(t, .5))
def f_mittens(c, t, u, d):
    sky12(c, 'morn12', 700, t, 4, 12); Sea12('morn12', 700).draw(c, t); q = (t - A('f3', 6)); bust(c, 960, 560, 235, t, mood='shock' if q > -.1 else 'calm', look=(math.copysign(.9, math.sin(t * 5)) if q < .5 else 0, .1), pack=False, hands=((-1.75, .55), (1.75, .55)), bends=(-1, 1)); [boom12(c, 'WOOL', x, 300, 92, q - .1 * i, PAPER, r, 1.4) for i, (x, r) in enumerate(((480, -.1), (1450, .1)))]
def pages12(c, t, kind='gray', z=.515, hot=0.0, dark=0.0, prints=None, **k):
    """All four answers side by side. prints: fn(i) -> how strongly the thumbprint of page i is circled."""
    desk12(c, kind)
    for i, key in enumerate(('w1', 'w2', 'w3', 'w4')):
        x, y, rot = (510, 1410)[i % 2], (292, 806)[i // 2], (-.015, .012, .010, -.012)[i]; page12(c, key, x, y, z, rot, rub=1.0, dark=dark, **k); q = prints(i) if prints else 0
        if q > .02: px, py, ps, pa = PRINTS[key]; a, b = onpage12(x, y, z, rot, px, py); glow(c, a, b, 150, SUN_L, .7 * min(1, q)); print12(c, a, b, ps * z * (1 + .5 * min(1, q)), pa); disc(c, a, b, 74 * q); c.set_source_rgb(*rgb('E8404A')); c.set_line_width(12); c.stroke()
def f_look(c, t, u, d):
    q = ease((t - A('f4', 7) + .55) / .45)
    with At(c, 0, -96 * q, 1.0), Cam(c, lerp(1.0, 1.05, u / d), 960, 540): pages12(c, t, prints=lambda i: popt(t, A('f4', 8) - .12 + .20 * i, .22, 1.8))      # when he is gone the sheets move up: the lower thumbprints must not sit under the caption
    y = 1420 - 480 * popt(t, S0('f4') + .05, .35) + 520 * q; bust(c, 960 + 60 * math.sin(u * 1.6), y, 215, t, face=False, pack=False, tilt=.10 * math.sin(u * 1.6), hands=((-1.0, 3.0), (1.0, 3.0)))
def f_close(c, t, u, d):      # so close that one sees what kind of smear it is
    k = ease(u / d); z = lerp(1.9, 2.5, k); seg = layout12('w3')[0][0]; cx, cy = lerp(620, 700, k), seg[5] - 20; desk12(c, 'gray'); page12(c, 'w3', 960 - (cx - PW / 2) * z, 480 - (cy - PH / 2) * z, z, .02, rub=1.0)
    with onsheet12(c, 960 - (cx - PW / 2) * z, 480 - (cy - PH / 2) * z, z, .02): [print12(c, 420 + 118 * i, cy + 4 * math.sin(i * 2), 84, 1.35, .28) for i in range(8)]
    vignette(c, .45)
def f_rub(c, t, u, d):
    f = rubwin('w4', a=A('f5', 8) - .1, b=A('f5', 18) + .35)(t); z = lerp(1.08, 1.14, u / d); desk12(c, 'rock'); fn, (px, py) = f; page12(c, 'w4', 960, 530, z, 0, rubseg=fn, wet=.6); on = t > A('f5', 8) - .12; x, y = onpage12(960, 530, z, 0, px, py); dn = ease((t - A('f5', 18) - .45) / .5); j = math.sin(t * 34) * 13; y0 = 700 * (1 - ease((t - A('f5', 8) + .45) / .35)); thumb12(c, x + 14 + 60 * dn, y + 10 + j * (1 - dn) + 620 * dn + y0, 128, -.30); vignette(c, .4)
def f_pen(c, t, u, d):
    """Somebody. All that one knows about them is a thumb."""
    k = popk(u + .02, .3, 1.2); inkpaper12(c, 6); x, y = 960, 470 + 700 * (1 - min(1, k)); s = 330
    def dash(P, w=12): c.save(); c.set_dash([30, 24], -t * 30); poly(c, P, False); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INKW); c.set_line_width(w); c.stroke(); c.restore()
    P = [(x - 400, y + 640), (x - 390, y + 380), (x - 300, y + 268), (x - 130, y + 232)]; wash12(c, [(x - 400, y + 700)] + P[1:] + [(x + 130, y + 232), (x + 300, y + 268), (x + 390, y + 380), (x + 400, y + 700)], .13, t, 5, edge=0); wash12(c, circ12(x, y, 200), .13, t, 6, edge=0); dash(circ12(x, y, 200)); dash(P); dash([(2 * x - a, b) for a, b in P]); text(c, '?', x, y + 86, 240, INKW)
    q = popt(t, A('f5', 26) - .1, .3)      # empty hands
    for m in (-1, 1): hx, hy = x + m * 560, y + 330 - 190 * min(1, q); dash([(x + m * 300, y + 420), (x + m * 430, y + 520), (hx, hy + 60)]) if q > .1 else None; (line(c, [(hx - m * 40, hy - 20), (hx - m * 46, hy - 78)], 74, INKW), line(c, [(hx - m * 40, hy - 20), (hx - m * 46, hy - 78)], 52, INKW if m > 0 else PAPR), oval(c, hx, hy, 86 * min(1, q), 72 * min(1, q)), c.set_source_rgb(*PAPR), c.fill_preserve(), c.set_source_rgb(*INKW), c.set_line_width(11), c.stroke(), [curve(c, f'M{hx + m * 20} {hy - 34 + 26 * j} C{hx + m * 50} {hy - 40 + 26 * j} {hx + m * 70} {hy - 34 + 26 * j} {hx + m * 82} {hy - 26 + 24 * j}', 7, INKW) for j in (0, 1, 2)]) if q > .1 else None
    p = popt(t, A('f5', 28) - .15, .25); p2 = popt(t, A('f5', 29) + .02, .2, 2.2)
    if p > .02: pen12(c, 1340, 250, 420 * min(1.05, p), -.35)
    if p2 > .03: [(line(c, [(1535 - 150 * m * p2, 180 - 130 * p2), (1535 + 150 * m * p2, 180 + 130 * p2)], 50, INK), line(c, [(1535 - 150 * m * p2, 180 - 130 * p2), (1535 + 150 * m * p2, 180 + 130 * p2)], 29, EMBER)) for m in (-1, 1)]
def f_have(c, t, u, d):
    sky12(c, 'morn12', 700, t, 4, 12); Sea12('morn12', 700).draw(c, t); k = ease(u / .4); bust(c, 760, 560, 235, t, mood='calm' if u < .7 else 'shock', look=(1, -.1), pack=False, hands=((-1.0, 3.0), (1.95, .75)), bends=(1, 1), blink=bl(t, .9)); x, y = 760 + 1.95 * 235, 560 + .70 * 235; pen12(c, x - 60, y + 90, 560, -.62); mitten12(c, x + 34, y + 22, 118, .55, cuff=False, fist=True)
def f_say(c, t, u, d):
    desk12(c, 'gray'); a, b = A('f6', 3) - .2, A('f6', 9) + .1; v = clamp((t - a) / (b - a)); rows = ((1, 360), (2, 640)); seg = layout12('w2')[0]; tot = 0; T_ = None
    for r, y in rows:
        ks = [i for i, q in enumerate(seg) if q[0] == r and not q[4]]; L_ = sum(seg[i][2] - seg[i][1] for i in ks); fr = {}
        for i in ks: w = (seg[i][2] - seg[i][1]) / (L_ * 2); fr[i] = clamp((v - tot) / w); (T_ := (seg[i], fr[i], y)) if 0 < fr[i] < 1 or (T_ is None and v <= 0) else None; tot += w
        rowstrip12(c, 'w2', r, 960, y, 1780, 168, 1.22, 60, (-.008, .008)[r - 1], rubseg=lambda i, fr=fr: fr.get(i, 0.0), wet=.3)
    if T_: s_, f, y = T_; thumb12(c, 960 - 890 + (lerp(s_[1], s_[2], f) - 60) * 1.22 + 16, y + 14 + 12 * math.sin(t * 34), 136, -.30)
    vignette(c, .35)
def f_wait(c, t, u, d):
    def who(c):
        x, y = 1060, 742; c.save(); c.set_dash([18, 14], -t * 24); [(poly(c, P, False), c.set_source_rgb(*rgb('BFD0FF')), c.set_line_width(8), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for P in (circ12(x, y - 190, 62), [(x - 96, y), (x - 92, y - 74), (x - 60, y - 112), (x, y - 122), (x + 60, y - 112), (x + 92, y - 74), (x + 96, y)])]; c.restore(); text(c, '?', x, y - 162, 84, rgb('BFD0FF'))
    rock12(c, t, 'night12', (lerp(900, 960, ease(u / d)), 560, lerp(1.0, 1.12, ease(u / d))), who=who, bottles=1 + int(clamp((u - .6) / 2.4) * 4.99), th=th12(t, 1.0), boat=False, things=True); vignette(c, .35)
def f_crabs(c, t, u, d):
    k = t > S1('f6') - .15; sky12(c, 'morn12', 430, t, 4, 9); Sea12('morn12', 430).draw(c, t); c.rectangle(0, 560, W, 600); fillc(c, rgb('FFE7AE')); line(c, [(0, 560), (W, 560)], 9, INK, .5)
    with light12('morn12'):
        [crab12(c, 960 + (i - 4.5) * 200, 660 + 8 * math.sin(i * 2), 160, t, i, 1 if i < 5 else -1, ((.5, .1) if not k else (.0, .8)), mood='sad') for i in range(10) if not 3 < i < 6]
        him12(c, 960, 985, 560, t, mood='sad' if not k else 'smug' if False else 'sad', look=(0, .6), hands=((-.15, .19), (.15, .19))); [crab12(c, 960 + (i - 4) * 218 + (40 if i > 3 else -40), 985 + 6 * math.sin(i * 3), 190, t, i + 10, 1 if i < 4 else -1, ((.4, -.3) if not k else (0, .8)), mood='sad') for i in range(9) if i != 4]
# ================ the four answers again, and who gave them ================
def i_thumb(c, t, u, d):
    f = rubwin('w1', a=S0('i1') - .35, b=S1('i1') - .25)(t); z = lerp(1.10, 1.17, u / d); desk12(c, 'rock'); fn, (px, py) = f; page12(c, 'w1', 960, 540, z, .01, rubseg=fn, wet=.8, dark=.16, hot=hot12('i1', kept12('w1'), t)); x, y = onpage12(960, 540, z, .01, px, py); dn = ease((t - S1('i1') + .25) / .4); j = math.sin(t * 34) * 13; thumb12(c, x + 14, y + 12 + j * (1 - dn) + 560 * dn, 128, -.30); screen(c, 500, 200, 1100, rgb('FFE7A8'), .16); vignette(c, .5)
def i_rock(c, t, u, d):
    k = u / d; rock12(c, t, 'night12', (lerp(880, 940, k), lerp(600, 580, k), lerp(1.26, 1.36, k)), who=lambda c: sida12(c, 1060, 752, 300, t, back=True, hands=((-1.0, 1.7), (1.15, 1.5))), th=th12(t, 3.4), bottles=4); vignette(c, .35)
def i_print(c, t, u, d):
    """She signs it."""
    a = S1('i3') - .30; k = clamp((t - a + .28) / .28); up = ease((t - a - .16) / .3); px, py, ps, pa = PRINTS['w3']; z = 1.16; desk12(c, 'rock'); page12(c, 'w3', 930, 480, z, .01, rub=1.0, wet=.8, dark=.16, hot=hot12('i3', kept12('w3'), t), print_a=1.0 if t > a else 0.001); x, y = onpage12(930, 480, z, .01, px, py); dy = lerp(500, 0, ease(k)) + 520 * up; thumb12(c, x, y - 36 + dy, 150, -.12); screen(c, 500, 200, 1100, rgb('FFE7A8'), .16); vignette(c, .5)
def i_torch(c, t, u, d):
    """She waves her light at him, and his is a thousand times as bright."""
    a = S0('g4') if False else 0; w = .55 * math.sin((t - S0('i4')) * 5.2); th = math.pi / 2 + (t - S1('i4') + .35) * 1.35; q = max(0, math.cos(min(math.pi / 2, abs(th - math.pi / 2)))) ** 3
    rock12(c, t, 'night12', (lerp(800, 860, u / d), 590, lerp(1.42, 1.50, u / d)), who=lambda c: sida12(c, 1060, 752, 300, t, back=True, hands=((-1.0, 2.35), (1.2 + .5 * w, -.35)), torch=math.pi + .50 + .5 * w), th=th, bottles=4, fx=560); screen(c, 560, 420, 1900, rgb('FFF3C8'), .75 * q); vignette(c, .3)
# ================ every word he knows ================
def f_more(c, t, u, d):
    c.set_source_rgb(*rgb('4C8AE8')); c.paint(); [(poly(c, [(960, 620), (960 + 1700 * math.cos(a), 620 + 1700 * math.sin(a)), (960 + 1700 * math.cos(a + .13), 620 + 1700 * math.sin(a + .13))]), fillc(c, '6BA2F2')) for a in (i * math.pi / 12 + u * .12 for i in range(24))]; k = popt(t, A('f7', 4) - .1, .3)
    bust(c, 960, 560, 240, t, mood='cross', look=(0, .1), pack=False, hands=((-1.5, 1.9), (1.5, 1.9)), bends=(-1, 1))
    if k > .02: y = 1500 - 480 * min(1.04, k); [(rr(c, 960 - 330 + 10 * math.sin(i * 2.4), y - 26 * i, 660, 30, 5), fs(c, PAPR if i % 2 else 'EFE6D0', 7)) for i in range(10)]
def f_floor(c, t, u, d):
    k = ease(u / .9)
    def act(c):
        c.save(); c.new_path(); c.move_to(300 - 40 * k, 900); c.line_to(lerp(400, 1660, k), 900); c.line_to(lerp(400, 1760, k), 1090); c.line_to(200 - 40 * k, 1090); c.close_path(); fs(c, PAPR, 9); c.restore(); x = lerp(400, 1700, k); rr(c, x - 36, 880, 72, 220, 30); fs(c, 'EFE6D0', 9)
        him12(c, lerp(520, 1500, k), 930, 480, t, mood='happy' if False else 'cross', look=(.7, .5), crouch=.55, lean=.28, hands=((.06, .22), (.26, .22)), **({} if k > .97 else dict(feet=((.10 * math.sin(t * 18), 0), (-.10 * math.sin(t * 18), 0))))); [crab12(c, 330 + 90 * i, 1040, 150, t, i, 1, (.6, -.2), blink=bl(t, i * .5)) for i in range(2)]
    home12(c, t, 'night12', (980, 740, lerp(1.10, 1.18, u / d)), lamp_=1, dark=.35, table_=False, actors=act, rug=1 if False else 0, beam=1); vignette(c, .35)
F8W = ('yes', 'no', 'up', 'down', 'left', 'right', 'boat', 'rock', 'mother', 'Tuesday', 'sandwich')
def f_words(c, t, u, d):
    T = {w: (A('f8', i), max(.16, Z('f8', i) - A('f8', i))) for i, w in enumerate(F8W)}; new = lambda i, w, p: clamp((t - T[w][0] + .06) / T[w][1]) if p == -2 else 0.0; kz = ease((t - T['mother'][0] - .30) / .7); x, y, z = lerp(1090, 935, kz), lerp(400, 745, kz), 1.20; words12(c, x, y, z, new=new); W_ = {w: (a, b, s) for w, a, b, s in FIRST}; j = max([i for i in range(11) if t >= T[F8W[i]][0] - .10] or [0]); w = F8W[j]; a, b, s = W_[w]; q = clamp((t - T[w][0] + .06) / T[w][1]); ww = hw(w, s)
    if j > 0 and q <= .02: k = ease((t - T[w][0] + .16) / .12); pa, pb, ps = W_[F8W[j - 1]]; p0 = (pa + hw(F8W[j - 1], ps) / 2, pb); px, py = lerp(p0[0], a - ww / 2, k), lerp(p0[1], b, k)
    else: px, py = a - ww / 2 + ww * q, b - 14 * abs(math.sin(q * 9))
    hand12(c, 960 + (px - x) * z, 540 + (py - y) * z, 190, t, wob=1 if 0 < q < 1 else .2); vignette(c, .25)
def papers12(c, seed, n, x0, x1, y0, y1, s=150):
    R = random.Random(seed)
    for i in range(n):
        with At(c, R.uniform(x0, x1), R.uniform(y0, y1), s * R.uniform(.8, 1.2), R.uniform(-.25, .25)): rr(c, -.5, -.36, 1.0, .72, .02); fs(c, PAPR, .035); [line(c, [(-.40, -.22 + .15 * k), (R.uniform(.05, .40), -.22 + .15 * k)], .035, Q(INKW), .9) for k in range(4)]
def f_four(c, t, u, d):
    def act(c):
        papers12(c, 3, 34, 60, 1900, 60, 690); papers12(c, 5, 22, 40, 1900, 880, 1060, 170); him12(c, 1010, 1000, 560, t, mood='tired', look=(.7, -.3), lean=.06 * math.sin(t * 1.7), hands=((-.16, .19), (.30 + .02 * math.sin(t * 19), -.10 + .02 * math.cos(t * 19))), blink=1 if (t * .9) % 2 < .4 else 0); pen12(c, 1240 + 10 * math.sin(t * 19), 470 + 8 * math.cos(t * 19), 150, 2.55); [(crab12(c, x, 1030, 170, t, i, f, (.5, -.5), blink=1 if i % 2 else bl(t))) for i, x, f in ((2, 470, 1), (5, 1480, -1), (8, 1660, -1))]
    home12(c, t, 'night12', (1000, 640, lerp(1.08, 1.16, u / d)), lamp_=1, dark=.45, table_=False, map_=False, actors=act, beam=1); vignette(c, .45); r = popt(t, A('f9', 1) - .1, .25); label12(c, '4:00 AM', 1600, 230, 84, r, INK, SUN, .04, rim=False)
def f_all(c, t, u, d): k = ease(u / d); words12(c, lerp(1500, WW / 2, k), lerp(900, WH / 2, k), lerp(1.0, .3435, k)); vignette(c, .3)
def f_except(c, t, u, d):
    sky12(c, 'dusk12', 470, t, 4, 9); Sea12('dusk12', 470).draw(c, t); c.rectangle(0, 640, W, 500); fillc(c, rgb('E9A98C')); line(c, [(0, 640), (W, 640)], 9, INK, .5)
    with light12('dusk12'): him12(c, 430, 900, 470, t, mood='calm' if u < .9 else 'sad', look=(.9, .1), hands=((-.24, .04), (.24, .04)) if u > .9 else ((-.15, .19), (.15, .19))); crab12(c, 1080, 900, 640, t, 6, 1 if u < .75 else -1, (.0, .0) if u < .75 else (.5, -.4), mood='cross', blink=1 if .55 < u < .68 else 0)
SHOTS_D = [(CS[6], n6_card), (S0('f1') - .10, f_bottle), (A('f1', 12) - .10, f_help), (S0('f2') - .12, f_sea), (A('f2', 11) - .10, f_none), (S0('f3') - .12, f_yours), (A('f3', 4) - .10, f_mittens), (S0('f4') - .12, f_look), (S0('f5') - .12, f_close), (A('f5', 8) - .30, f_rub), (A('f5', 19) - .10, f_pen), (A('f5', 30) - .10, f_have), (S0('f6') - .12, f_say), (A('f6', 11) - .10, f_wait), (A('f6', 27) - .10, f_crabs), (S0('i1') - .40, i_thumb), (S0('i2') - .12, i_rock), (S0('i3') - .12, i_print), (S0('i4') - .12, i_torch), (S0('f7') - .12, f_more), (A('f7', 7) - .10, f_floor), (S0('f8') - .14, f_words), (S0('f9') - .12, f_four), (A('f9', 9) - .10, f_all), (A('f9', 14) - .12, f_except)]
