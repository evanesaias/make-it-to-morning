"""DL06, part b: motion 2 (the boilers) and motion 3 (a town for one day)."""
from ddl06_base import *
from ddl06_a import experts, mcard
def s_kettle(c, t, u, d):
    """The kettle that is an engine."""
    sheet(c, rgb('E9C9A0'), 'dots'); slab(c, -60, 800, W + 60, H + 60, WOOD, sh=1, sd=1, tex='lines'); b = since('two2', 'engine'); k = ease((b + .1) / .5); j = 3 * sin(t * 30) * ease((since('two2', 'bolted') + .2) / .3)
    with At(c, 960 + j, 800, .88):
        [(wheel(c, a, -62 * k + 40 * (1 - k), 62 * max(.02, k), RED, t * 2 * k, 10)) for a in (-180, 170)] if k > .05 else None
        q = -60 * k; cut(c, [(190, -270 + q), (330, -330 + q), (400, -470 + q), (440, -460 + q), (400, -270 + q), (240, -130 + q)], IRON, sh=.8, sd=2); cut(c, [(-250, 0 + q), (-290, -150 + q), (-240, -330 + q), (-130, -410 + q), (130, -410 + q), (240, -330 + q), (290, -150 + q), (250, 0 + q)], IRON, sh=1.3, sd=3); cut(c, [(-250, -100 + q), (-262, -170 + q), (-210, -320 + q), (-160, -360 + q), (-200, -180 + q)], shade(IRON, -.25), sh=0, edge=0, sd=4)
        c.new_path(); c.arc(0, -390 + q, 210, pi * 1.08, pi * 1.92); c.set_source_rgb(*WOOD3); c.set_line_width(30); c.stroke(); cut(c, [(-150, -404 + q), (-120, -446 + q), (120, -446 + q), (150, -404 + q)], shade(IRON, .2), sh=.7, sd=5); disc(c, 0, -462 + q, 24, MUST, 12, sh=.5)
        z = popin('two2', 'bolted', lead=.25); [box(c, a, -420 + q, 34 * z, 40 * z, STEEL, sh=.5, sd=6) for a in (-126, -76, 76, 126)] if z > .05 else None
        if k > .3: cut(c, [(300, -40), (430, 0), (300, 0)], MUST, sh=.6, sd=7)
        [disc(c, 430 + 90 * q2, -480 + q - 210 * q2, 14 + 46 * q2, WHITE, 11, sh=.4, sd=i) for i in range(5) for q2 in ((t * .8 + i / 5) % 1,)]
    [cut(c, [(x - 26, 806), (x, 806 - 60 - 20 * sin(t * 12 + i)), (x + 26, 806)], (RUST, MUST)[i % 2], sh=.3, sd=i) for i, x in enumerate(range(800, 1140, 48))] if k < .3 else None; tag(c, 'A VERY LARGE KETTLE', 960, 138, 92, CREAM, NAVY, -.02, popin('two2', 'very', lead=.15))
def cutaway(c, t, press=0.0):
    """The boiler cut open: water below, steam squeezed in above."""
    j = 3 * press * sin(t * 36); slab(c, 250 + j, 250, 1670 + j, 800, IRON, sh=1.5, sd=1); slab(c, 290 + j, 290, 1630 + j, 760, rgb('C9DDE0'), sh=-.6, sd=2); [dot(c, x + j, y, 9, STEEL) for x in range(280, 1660, 46) for y in (270, 780)]
    with Clip(c, 290, 290, 1630, 760):
        P = [(290 + 60 * i, 420 + 10 * sin(i * 1.1 + t * 7)) for i in range(24)]; cut(c, P + [(1670, 800), (250, 800)], BLUE, sh=.5, sd=3); [disc(c, 330 + (i * 173) % 1280, 760 - ((t * (150 + 13 * (i % 5)) + i * 71) % 330), 9 + 5 * (i % 4), shade(BLUE, -.5), 9, sh=.2, sd=i) for i in range(34)]
        [disc(c, 380 + 145 * i + 10 * sin(t * 9 + i), 350 + 10 * sin(t * 11 + i * 2), 70, WHITE, 13, ry=48, sh=.5, sd=i) for i in range(9)]
        [(dot(c, 380 + 145 * i + e * 18, 346, 6, INKY), line(c, [(380 + 145 * i - 12, 372), (380 + 145 * i, 366), (380 + 145 * i + 12, 372)], 5, INKY)) for i in range(9) for e in (-1, 1)]
def s_inside(c, t, u, d):
    sheet(c, rgb('D9A77A')); cutaway(c, t, ease(ramp(t, 1, 5))); a = popin('two2', 'hotter'); tag(c, 'HOTTER THAN BOILING', 960, 620, 90, RED, CREAM, -.01, a); tag(c, 'NO ROOM', 960, 160, 130, CREAM, NAVY, .02, popin('two2', 'room', lead=.3)); [cut(c, [(x - 60, 900), (x - 20, 860 - 30 * sin(t * 13 + i)), (x, 800), (x + 24, 856 - 26 * sin(t * 11 + i)), (x + 60, 900)], (RUST, MUST)[i % 2], sh=.3, sd=i) for i, x in enumerate(range(330, 1640, 96))]
def s_1700(c, t, u, d):
    sheet(c, TEAL, 'grid'); a = since('two3', 'once'); q = out_cubic((a - .1) / 1.3) if a > .1 else 0; steam(c, 960, 500, 30 + 800 * q, t, 46, 5) if q > 0 else None; box(c, 960, 640, 60, 60, BLUE, sh=.9, sd=1) if q < .3 else None; tag(c, 'WATER: 1', 960, 780, 84, CREAM, NAVY, 0, popin('two3', 'let', lead=.1) * (1 if q < .3 else 0)); tag(c, '1,700 TIMES THE SPACE', 960, 480, 130, CREAM, RED2, -.02, popin('two3', 'seventeen', lead=.2))
def s_aside(c, t, u, d):
    room(c, SAND); x = lerp(-700, 1000, ease(ramp(t, .1, d * .9))); push = max(0, x + 560 - 900); man(c, 'boss', 960 + push, 960, 760, lean=.22 * clamp(push / 150), mouth='gasp' if push > 0 else 'flat', armL=(80, 60) if push > 0 else (12, 0), armR=(120, 20) if push > 0 else (30, 100), look=(-.8, 0)); steam(c, x, 540, 520, t, 26, 6)
def s_ask(c, t, u, d):
    room(c, SAGE2); K_ = [('eng', 'engineers', 'FINE'), ('boss', 'bosses', 'FINE'), ('fit', 'fitters', 'FINE')]; X = [640, 1110, 1580]; now = sum(since('two4', w) > -.25 for _, w, _ in K_); xx = 210 if now == 0 else lerp(X[now - 1] - 400, X[now - 1] - 236, ease((since('two4', K_[now - 1][1]) + .25) / .3))
    for i, (n, w, s) in enumerate(K_): e = since('two4', w); man(c, n, X[i], 980, 740, look=(-.8 if now == i + 1 else 0, .5 * sin(t * 8) if e > 0 else 0), mouth='smile' if e > 0 else 'flat', armR=(60, 100) if e > .1 else (12, 0)); tag(c, s, X[i] + 20, 250, 100, CREAM, GREEN2, .05 * (-1) ** i, popin('two4', 'fine', lead=.3 - .1 * i))
    man(c, 'crush', xx, 1000, 640, hat=WHITE, look=(.8, 0), mouth=talkm(t, 'smile'), armR=(70, 40)); 
def s_hanra(c, t, u, d):
    sheet(c, rgb('5E5348')); [slab(c, 60 + 230 * i, 0, 80 + 230 * i, 800, rgb('4B4239'), sh=.5, sd=i) for i in range(9)]; slab(c, 1090, 140, 1700, 800, rgb('CFE3DC'), sh=-.8, sd=2); cut(c, [(1090, 140), (1395, 40), (1700, 140)], rgb('CFE3DC'), sh=-.6, sd=3); slab(c, -60, 800, W + 60, H + 60, rgb('8D7A60'), sh=1, sd=4); loco(c, 1560, 830, 1.0, 'g', 0, t, smoke=.5, tender=False, num=False); light(c, 1390, 480, 620, rgb('FFF1C4'), .35)
    b = since('two5', 'ireland'); man(c, 'hanr', 640, 1010, 800, armR=(96, 40) if since('two5', 'foreman') < 1.0 else (60, 60), armL=(20, 20), look=(.3, 0)); [strip(c, 640 + 330, 640, 640 + 330, 520, 20, STEEL, sh=.6), disc(c, 970, 505, 34, STEEL, 9, sh=.6), disc(c, 970, 492, 16, rgb('8D7A60'), 8, sh=0)] if False else None
    tag(c, 'THE FOREMAN', 420, 190, 100, CREAM, NAVY, -.03, popin('two5', 'foreman') * (1 if b < .8 else 0)); tag(c, 'HANRAHAN', 480, 190, 150, CREAM, RED2, -.03, popin('two5', 'hanrahan', lead=.12) if since('two5', 'hanrahan') > -.12 else 0)
def s_burst(c, t, u, d):
    sheet(c, RED2); [strip(c, 960, 600, 960 + 1500 * cos(a), 600 + 1500 * sin(a), 22, shade(RED2, .16), 230, sh=0, edge=0) for a in [2 * pi * i / 12 + t * .1 for i in range(12)]]; man(c, 'hanr', 640, 1330, 1120, brow=.5, mouth=talkm(t, 'flat', since('two5', 'burst') < .3), **FOLD); k = popin('two5', 'certainly'); tag(c, 'CERTAINLY', 1390, 380, 150, CREAM, RED2, -.03, k); tag(c, 'BURST.', 1390, 610, 210, LEMON, RED2, .02, popin('two5', 'burst'))
def s_sides(c, t, u, d):
    sky(c, 'day', t); ridge(c, 800, GRASS, 10, 900, 1, sd=2); a = since('two6', 'hanrahan'); q = ease((since('two6', 'other') + .2) / .6); r = lerp(.0, -.16, ease(ramp(t, .3, .8))) + .012 * sin(t * 3)
    with At(c, 960, 700, 1, r):
        strip(c, -800, 0, 800, 0, 36, WOOD2, sh=1); [man(c, n, -760 + 118 * i, -14, 430, mouth='smile', tilt=.05 * sin(t * 5 + i)) for i, n in enumerate(('eng4', 'eng', 'boss', 'fit', 'eng2', 'eng3'))]; man(c, 'hanr', 690, -14, 430, brow=.4, **FOLD) if q > .02 else None
    cut(c, [(900, 850), (960, 690), (1020, 850)], RED, sh=1, sd=4); tag(c, 'EVERYBODY', 420, 190, 110, CREAM, GREEN2, -.03, popin('two6', 'everybody', lead=.2)); tag(c, 'HANRAHAN', 1230, 200, 100, CREAM, RED2, .03, popin('two6', 'hanrahan', lead=.2))
def s_v2(c, t, u, d):
    def who(): man(c, 'hanr', 1500, 1270, 1000, brow=.5, look=(-.5, 0), **FOLD)
    room(c, SAGE); a = since('two6', 'favour') - .02
    for i in range(8): x = 150 + 130 * i; g = random.Random(i + 8); k = out_back((a - g.uniform(0, .34)) / .34, 1.2) if a - g.uniform(0, .34) > 0 else 0; arm(c, x, 590 + 50 * sin(i * 2.1) + 5 * sin(t * 4 + i), .86, max(0, k), i, rot=.05 * sin(i * 1.7 + t))
    who(); k = popin('two6', 'carried', .22); letters_(c, 'CARRIED', 620, 250, 230, CREAM, k, -.03); tag(c, '1 AGAINST', 1500, 200, 100, CREAM, RED2, .04, popin('two6', 'one', n=2, lead=.1))
def s_lemon(c, t, u, d):
    valley(c, t, 'day', 760, 0, track=False); stand(c, 1290, 930, 1.9, t); man(c, 'crush', 640, 980, 760, hat=WHITE, mouth='smile' if t < 1.4 else 'o', armR=(80, 60 + 22 * ease(ramp(t, 1.0, 1.4))), look=(.6, 0))
# ---- motion 3 ----
def s_theatre(c, t, u, d):
    """The valley as a theater: a curtain, hills like seats."""
    k = ease(ramp(t, .5, 1.6)); valley(c, t, 'day', 740, 0, track=since('thr2', 'laid') > 0); [[slab(c, 100 + 90 * i + 24 * (j % 2), 500 + 52 * j, 160 + 90 * i + 24 * (j % 2), 530 + 52 * j, shade(RED, .08 * j), sh=.4, sd=i % 5) for i in range(20)] for j in range(3)] if since('thr2', 'seats') > -.25 else None
    for e in (-1, 1): x = 960 + e * lerp(480, 1250, k); [cut(c, [(x - 480 + 160 * i, 0), (x - 330 + 160 * i, 0), (x - 320 + 160 * i + 8 * sin(t * 2 + i), 940), (x - 490 + 160 * i + 8 * sin(t * 2 + i), 940)], shade(RED2, .1 * (i % 2)), sh=.9, sd=i) for i in range(6)]
    [cut(c, [(60 + 200 * i, 30), (260 + 200 * i, 30), (160 + 200 * i, 150)], MUST if i % 2 else RED, sh=.8, sd=i) for i in range(9)]
def s_lay(c, t, u, d):
    valley(c, t, 'day', 760, 0, track=False); q = ease(ramp(t, .2, d * .72)); x = lerp(200, 1420, q); rail(c, 760, -60, x)
    for i in range(6): X = 180 + 230 * i; h = abs(sin(t * 5 + i * 1.1)); man(c, ('fit', 'man2', 'cop', 'stan', 'bro2', 'barnes')[i], X, 750, 380, armR=(60 + 90 * h, 10), armL=(20, 10), lean=.08, badge=None) if X < x + 130 else None; (strip(c, X + 110 + 20 * h, 590 - 130 * h, X + 190, 600 - 200 * h, 12, WOOD3, sh=.4), box(c, X + 190, 600 - 200 * h, 46, 34, IRON, sh=.4)) if X < x + 130 else None
    k = popin('thr2', 'go', lead=.35); [strip(c, a, 800, a, 560, 18, WOOD3, sh=.6) for a in (1530, 1770)] if k > .05 else None; tag(c, 'THE END', 1650, 560, 110, CREAM, RED2, .02, k); tag(c, '4 MILES', 520, 250, 140, CREAM, NAVY, -.03, popin('thr2', 'four'))
def s_plat(c, t, u, d):
    sky(c, 'day', t); X = -t * 330; ridge(c, 560, GRASS2, 16, 900, X / 300, sd=2); slab(c, -60, 640, W + 60, 760, WOOD, sh=1.3, sd=3, tex='lines'); slab(c, -60, 630, W + 60, 652, shade(WOOD, -.2), sh=.3, sd=4); [strip(c, a, 750, a, 860, 26, WOOD3, sh=.5) for i in range(9) for a in ((i * 260 + X) % 2340 - 200,)]; [(strip(c, a, 640, a, 440, 12, IRON, sh=.5), disc(c, a, 424, 24, LEMON, 10, sh=.5)) for i in range(4) for a in ((i * 640 + X) % 2560 - 200,)]; [man(c, n, (i * 853 + 330 + X) % 2560 - 200, 648, 330) for i, n in enumerate(('cop', 'press', 'lady'))]; ridge(c, 850, GRASS, 8, 700, X / 200, sd=5); tag(c, '2,100 FEET', 960, 210, 150, CREAM, NAVY, -.02, popin('thr3', 'twenty', lead=.2))
def s_build(c, t, u, d):
    valley(c, t, 'day', 800, 0, track=False); Z = [(wellp, 'wells', 250, 760, 1.0, 1), (wellp, 'wells', 470, 790, 1.0, 1), (grandstand, 'grandstand', 830, 780, .85, 1), (bandstand, 'bandstand', 1260, 800, 1.0, 1), (telegraph, 'offices', 1540, 770, .72, 1), (telegraph, 'offices', 1740, 850, .72, 1)]
    for i, (f, w, x, y, s, n) in enumerate(Z): k = popin('thr3', w, .32, lead=.40 - .12 * (i % 2)); (f(c, x, y, s * min(1.1, k), t, False) if f is grandstand else f(c, x, y, s * min(1.1, k))) if k > .05 else None
def s_tent(c, t, u, d):
    valley(c, t, 'day', 820, 0, track=False); tent(c, 960, 860, 1.15 * min(1.06, popin('thr3', 'borrowed', .4, lead=.2)), t); a = since('thr3', 'lunch')
    if a > -.5: k = ease((a + .5) / .5); x = lerp(2150, 1600, k); elephant(c, x, 930, .9, t, 1 - k)
    [(slab(c, x - 90, 900, x + 90, 916, WHITE, sh=.6, sd=1), strip(c, x, 916, x, 960, 14, WOOD3, sh=.4), disc(c, x - 30, 892, 24, STEEL, 10, ry=8, sh=.4), box(c, x + 34, 884, 20, 30, LEMON, sh=.4)) for x in (330, 600)] if a > -.6 else None
def elephant(c, x, y, s, t, walk=0):
    """He would like his tent back."""
    G_ = rgb('8E98A0'); 
    with At(c, x, y, s): [strip(c, a, -150, a + 16 * walk * sin(t * 8 + a), 0, 62, shade(G_, .14 if a in (-70, 90) else 0), 56, sh=.5) for a in (-70, 90, -110, 130)]; cut(c, [(-170, -160), (-150, -300), (-20, -350), (130, -330), (190, -220), (180, -120), (-140, -110)], G_, sh=1, sd=1, smooth=True); disc(c, -170, -290, 92, G_, 14, sh=.8); disc(c, -110, -290, 70, shade(G_, .12), 12, ry=88, sh=.7); P = [(-236, -270), (-292, -200), (-300, -110), (-270 + 10 * sin(t * 3), -50)]; [strip(c, *P[i], *P[i + 1], 46 - 9 * i, G_, 38 - 9 * i, sh=.4) for i in range(3)]; cut(c, [(-232, -226), (-300, -196), (-226, -200)], WHITE, sh=.3, sd=2); dot(c, -206, -304, 9, INKY); line(c, [(-224, -330), (-190, -322)], 6, shade(G_, .4)); line(c, [(186, -240), (220, -170 + 10 * sin(t * 4))], 9, G_)
def s_stands(c, t, u, d):
    valley(c, t, 'day', 700, 0, track=False); [stand(c, 190 + 300 * i + 50 * (j % 2), 560 + 175 * j, .62 + .16 * j, t, (LEMON, ROSE, WHITE)[(i + j) % 3], keeper=i + 5 * j) for j in range(2) for i in range(6)]; tag(c, '12 LEMONADE STANDS', 960, 160, 100, CREAM, NAVY, -.02, popin('thr4', 'dozen'))
def s_jail(c, t, u, d):
    valley(c, t, 'day', 760, 0, track=False); jail(c, 960, 860, 1.35, True, t); n = ease(ramp(since('thr4', 'came'), 0, 1.0)); [man(c, 'cop', x + (900 if x > 960 else -900) * (1 - n), 940 + 10 * (i % 2), 520, hat=SAND, look=(.5 if x < 960 else -.5, 0)) for i, x in enumerate((330, 480, 180, 1500, 1640, 1790))]; tag(c, '200 CONSTABLES', 960, 170, 100, CREAM, NAVY, .015, popin('thr4', '200' if False else 'hundred', lead=.2))
def s_sign(c, t, u, d): valley(c, t, 'day', 820, 0, clouds=True); a = since('thr5', 'crush'); station(c, 960, 880, 1.45, ease((since('thr5', 'sign') + .2) / .35), popin('thr5', 'crush', lead=.1)); [man(c, n, x, 960, 420, look=(e * .5, -.8)) for n, x, e in (('press', 330, 1), ('lady2', 1610, -1))]
def s_proud(c, t, u, d): valley(c, t, 'day', 900, 0, track=False); station(c, 960, 860, 1.35); man(c, 'crush', 960, 1290, 820, hat=WHITE, mouth='grin', armL=(50, 130), armR=(50, 130), look=(0, -.4 + .3 * sin(t * 2)))
def s_paint(c, t, u, d):
    red = since('thr6', 'other') > -.15; kk = 'r' if red else 'g'; x0 = since('thr6', 'other') + .15 if red else t; q = ease(ramp(x0, .1, 1.1)); sheet(c, rgb('CDBB97')); [slab(c, 40 + 260 * i, 0, 60 + 260 * i, 780, rgb('B9A57F'), sh=.4, sd=i) for i in range(8)]; rail(c, 800); G0 = (rgb('8E857A'), rgb('A79D8E')); X = lerp(200, 1750, q)
    with Clip(c, 0, 0, X, H): loco(c, 1080, 800, 1.45, kk, 0, t, smoke=0)
    with Clip(c, X, 0, W, H): loco(c, 1080, 800, 1.45, kk, 0, t, smoke=0, plain=G0, num=False)
    if q < .98: strip(c, X, 960, X + 10, 520, 18, WOOD2, sh=.6); box(c, X, 500, 70, 90, GREEN if not red else RED, sh=.8)
    tag(c, 'GREEN, WITH RED' if not red else 'RED, WITH GREEN', 960, 150, 110, CREAM, GREEN2 if not red else RED2, -.02, popin('thr6', 'red') if not red else popin('thr6', 'green', n=2, lead=.2))
def s_comm(c, t, u, d): room(c, SAGE); experts(c, t, yes=1, mouth='smile'); table(c, 700); [(slab(c, x - 60, 560, x + 60, 690, col, sh=.9, sd=i), slab(c, x - 66, 552, x + 66, 574, STEEL, sh=.4, sd=2)) for i, (x, col) in enumerate(((560, GREEN), (820, RED), (1100, RED), (1360, GREEN)))]
def s_tour(c, t, u, d):
    sky(c, 'day', t); X = -t * 260; ridge(c, 520, SAGE, 24, 900, 1 + t * .1, sd=2)
    for i in range(6):
        a = (i * 420 + X * .7) % 2520 - 280; col = (CREAM, ROSE, SAND, TEAL, RUST, WHITE)[i]; slab(c, a - 150, 330 + 40 * (i % 3), a + 150, 700, col, sh=1, sd=i, tex='lines'); slab(c, a - 170, 310 + 40 * (i % 3), a + 170, 350 + 40 * (i % 3), shade(col, .3), sh=.6, sd=i + 3); [slab(c, a + b - 28, 430, a + b + 28, 510, IRON, sh=-.2, edge=0, sd=2) for b in (-80, 0, 80)]
    mass(c, 610, 670, 17, 22, 2, t, 7, .95, jump=.6); ridge(c, 830, GRASS, 6, 800, 1, sd=5); rail(c, 800, off=X); loco(c, 700, 800, .95, 'g', t * 3.2, t, smoke=.8, v=.4, cars=1); loco(c, 1660, 800, .95, 'r', t * 3.2, t, smoke=.8, v=.4, cars=0); [cut(c, [(60 + 150 * i, 90 + 26 * sin(i * .9)), (180 + 150 * i, 90 + 26 * sin(i * .9 + .8)), (120 + 150 * i, 170 + 26 * sin(i * .9 + .4))], (RED, MUST, WHITE, TEAL)[i % 4], sh=.6, sd=i) for i in range(13)]
def s_v3(c, t, u, d): vote(c, t, 'thr7', 11, bg=ROSE)
SHOTS_b = [(S0('two1') - .3, mcard(2, 'two1', 'boilers')), (S0('two2') - .06, s_kettle), (A('two2', 'water') - .25, s_inside), (S0('two3') - .06, s_1700), (A('two3', 'and') - .15, s_aside), (S0('two4') - .06, s_ask), (S0('two5') - .06, s_hanra), (A('two5', 'and', 2) - .06, s_burst), (S0('two6') - .06, s_sides), (A('two6', 'all') - .1, s_v2), (S0('two7') - .06, s_lemon),
 (S0('thr1') - .3, mcard(3, 'thr1', 'town')), (S0('thr2') - .06, s_theatre), (A('thr2', 'five') - .1, s_lay), (S0('thr3') - .06, s_plat), (A('thr3', 'they', 2) - .06, s_build), (A('thr3', 'and', 3) - .06, s_tent), (S0('thr4') - .06, s_stands), (A('thr4', 'there', 2) - .06, s_jail), (S0('thr5') - .06, s_sign), (A('thr5', 'its') - .1, s_proud), (S0('thr6') - .06, s_paint), (A('thr6', 'i') - .12, s_comm), (S0('thr7') - .06, s_tour), (A('thr7', 'all') - .1, s_v3)]
SLIDES_b = {'s_m2': (0, -1), 's_ask': (1, 0), 's_sides': (0, 1), 's_m3': (0, -1), 's_plat': (1, 0), 's_stands': (1, 0), 's_paint': (0, 1)}
